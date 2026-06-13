"""Graphiques récapitulatifs de la campagne (effort × documents × modèle).

Entièrement **piloté par les fichiers** : aucune donnée n'est codée en dur. On lit
  - `corriges/corrige_*.meta.json`     → un run par fichier (coût, durée, tokens, parties…)
  - `evaluations/evaluation_*.json`    → notation absolue (barème 6+1 de `prepa evaluer`) :
       six critères /10, score qualité /20, note jury /20, fidélité au rapport /10.
Ajouter une génération (un nouveau .meta.json) ou une évaluation (un nouveau .json)
suffit : les points/barres correspondants apparaissent automatiquement au prochain run.

Chaque figure est une fonction enregistrée dans CHARTS ; en ajouter une = écrire une
fonction `fig_xxx(runs, fig_path)` et l'ajouter au registre en bas.

Le `thinking %` = (tokens de sortie − tokens du texte visible) / sortie, le texte visible
étant recompté avec le tokenizer du modèle (count_tokens). Résultat mémorisé dans
`graphiques/.thinking_cache.json` (clé = tag + taille du fichier) pour rester hors-ligne
aux exécutions suivantes ; à défaut d'accès API on retombe sur `comparaisons/campagne.json`.

Usage :
  python scripts/graphiques.py              # (re)génère toutes les figures dans graphiques/
  python scripts/graphiques.py --no-api     # n'appelle jamais count_tokens (cache/campagne seuls)
  python scripts/graphiques.py --list       # liste les runs détectés et sort
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from .. import config

RACINE = config.ROOT
CORRIGES = config.CORRIGES_DIR
COMPARAISONS = config.EVALUATIONS_DIR
SORTIE = config.GRAPHIQUES_DIR
CACHE = SORTIE / ".thinking_cache.json"

# --- Dimensions : les six critères pondérés de `prepa evaluer` (libellé long = clé du
# barème dans evaluer.py ; libellé court = affichage) ---------------------------------------
DIMENSIONS = [
    ("Exactitude", "Exactitude"),
    ("Rigueur & justification", "Rigueur"),
    ("Honnêteté intellectuelle", "Honnêteté"),
    ("Complétude & profondeur", "Complétude"),
    ("Maîtrise du cours & périmètre", "Maîtrise"),
    ("Rédaction, structure & concision", "Rédaction"),
]
COURT = {long: court for long, court in DIMENSIONS}
ORDRE_DIM = [court for _, court in DIMENSIONS]
COULEUR_DIM = dict(zip(ORDRE_DIM, plt.cm.viridis([i / 5 for i in range(6)])))

# Les six critères de qualité sont notés pour TOUTES les configs (même sans rapport). Seule
# la *fidélité au rapport du jury* (axe séparé /10) dépend du rapport injecté : elle n'entre
# ni dans les six critères ni dans le score qualité, et reste affichée à part.
DIM_RAPPORT: set[str] = set()

# Ordre canonique de l'effort (= profondeur de réflexion), pour relier les séries.
ORDRE_EFFORT = ["low", "medium", "high", "xhigh", "max"]


def dims_applicables(sans_rapport: bool) -> list[str]:
    return [d for d in ORDRE_DIM if not (sans_rapport and d in DIM_RAPPORT)]


def _dim_court(nom: str) -> str | None:
    """Normalise un nom de dimension (gère 'périmètre (MPSI+MP)') vers son libellé court."""
    for long, court in DIMENSIONS:
        if nom.startswith(long.split(" (")[0]):
            return court
    return None


# --- Modèle de données ----------------------------------------------------------------------
@dataclass
class Run:
    tag: str                       # identifiant fichier, ex. "opus_xhigh-sansrapport"
    modele: str                    # "opus" | "fable"
    effort: str                    # "low" | "medium" | "high" | "xhigh" | "max"
    sans_rapport: bool             # rapport non injecté (vrai aussi pour le brut)
    cout: float
    duree_s: float
    output: int
    parties: int
    stop: str
    pct_q: float
    brut: bool = False             # modèle nu : sujet seul, aucun document ni système
    thinking_pct: float | None = None
    notes: dict = field(default_factory=dict)   # libellé court -> note /10 (juge `evaluer`)
    score_q20: float | None = None              # score qualité /20 (pondéré, déterministe)
    note_jury: float | None = None              # note jury simulée /20
    fidelite: float | None = None               # fidélité au rapport /10 (axe séparé)

    @property
    def label_cmp(self) -> str:
        """Étiquette utilisée dans les comparaisons : 'opus-xhigh', 'fable-xhigh-sansrap', 'opus-brut'…"""
        if self.brut:
            return f"{self.modele}-brut"
        return f"{self.modele}-{self.effort}" + ("-sansrap" if self.sans_rapport else "")

    @property
    def label(self) -> str:
        if self.brut:
            return f"{self.modele} brut"
        return f"{self.modele} {self.effort}" + (" ∅rap" if self.sans_rapport else "")

    @property
    def score(self) -> float | None:
        """Score qualité /20 (pondéré, calculé par `prepa evaluer`) ; None si non jugé."""
        return self.score_q20


COULEUR_MODELE = {"opus": "#1f77b4", "fable": "#d62728"}
MARQUEUR_RAP = {False: "o", True: "X"}   # rond = avec rapport, croix = sans


def _marqueur(r) -> str:
    """Rond = avec rapport ; croix = sans rapport (programmes seuls) ; plus = brut (modèle nu)."""
    if getattr(r, "brut", False):
        return "P"
    return MARQUEUR_RAP[r.sans_rapport]


# --- Chargement -----------------------------------------------------------------------------
def _slug(meta: dict) -> str:
    e = meta["epreuve"]
    parts = [e["concours"], e["filiere"], e["matiere"], str(e["annee"])]
    return "_".join(p.lower().replace(" ", "-") for p in parts)


def _duree_s(meta: dict) -> float:
    if isinstance(meta.get("duree_s"), (int, float)):
        return float(meta["duree_s"])
    m = re.match(r"(?:(\d+)\s*min)?\s*(\d+)\s*s", meta.get("duree_hms", ""))
    return (int(m.group(1) or 0) * 60 + int(m.group(2))) if m else 0.0


def _slug_global() -> str:
    """Slug de l'épreuve cible = celui porté par le PLUS de corrigés (les autres épreuves,
    p. ex. un corrigé isolé ENS Maths C, sont hors périmètre des graphes)."""
    from collections import Counter
    slugs: Counter[str] = Counter()
    for meta_p in sorted(CORRIGES.glob("corrige_*.meta.json")):
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        s = _slug(meta) if "epreuve" in meta else meta.get("slug")
        if s:
            slugs[s] += 1
    if not slugs:
        raise RuntimeError("Aucun meta avec 'epreuve' ni 'slug' dans corriges/.")
    return slugs.most_common(1)[0][0]


def charger_runs() -> list[Run]:
    """Un Run par corrige_*.meta.json. Dédoublonne par config en préférant un tag suffixé
    (run de campagne) à un tag nu (run manuel pré-campagne)."""
    slug = _slug_global()
    par_label: dict[str, Run] = {}
    for meta_p in sorted(CORRIGES.glob("corrige_*.meta.json")):
        if not meta_p.name.startswith(f"corrige_{slug}_"):
            continue                                  # autre épreuve : hors périmètre
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        tag = meta_p.name[len(f"corrige_{slug}_"):-len(".meta.json")]
        mod = meta["modele"]
        brut = "brut" in tag or meta.get("mode") == "brut"
        run = Run(
            tag=tag,
            modele=mod["provider"],
            effort=mod["effort"],
            sans_rapport=("sansrap" in tag) or brut,   # rapport non injecté
            brut=brut,
            cout=float(meta.get("cout_usd") or 0),
            duree_s=_duree_s(meta),
            output=int(meta.get("usage", {}).get("output", 0)),
            parties=int(meta.get("parties", 1)),
            stop=meta.get("stop_reason", ""),
            pct_q=float(meta.get("questions", {}).get("pourcentage") or 0),
        )
        cle = run.label_cmp
        # un tag suffixé (contient '_') l'emporte sur le tag nu de même config
        if cle not in par_label or "_" in tag:
            par_label[cle] = run
    return list(par_label.values())


def charger_evaluations(runs: list[Run]) -> None:
    """Remplit, depuis les `evaluation_*.json` de `prepa evaluer` (un fichier par copie
    notée) : run.notes (6 critères /10), run.score_q20, run.note_jury, run.fidelite.

    L'évaluation est posée avec `--label = tag du corrigé`, donc on relie par le tag ;
    repli via le nom de la copie (`corrige_<slug>_<tag>`)."""
    par_tag = {r.tag: r for r in runs}
    for ev_p in COMPARAISONS.glob("evaluation_*.json"):
        d = json.loads(ev_p.read_text(encoding="utf-8"))
        meta, verdict = d.get("meta", {}), d.get("verdict", {})
        run = par_tag.get(meta.get("label"))
        if run is None:
            stem = Path(meta.get("copie", "")).stem            # corrige_<slug>_<tag>
            run = next((r for t, r in par_tag.items() if stem.endswith(f"_{t}")), None)
        if run is None:
            continue
        run.notes = {}
        for c in verdict.get("criteres", []):
            court = _dim_court(c.get("nom", ""))
            if court is not None and c.get("note") is not None:
                run.notes[court] = float(c["note"])
        run.score_q20 = meta.get("score_qualite_20")
        run.note_jury = (verdict.get("note_jury") or {}).get("note_20")
        fid = verdict.get("fidelite_rapport")
        run.fidelite = fid.get("note") if isinstance(fid, dict) else None


def enrichir_thinking(runs: list[Run], use_api: bool) -> None:
    """Calcule thinking_pct via count_tokens (avec cache disque), sinon via campagne.json."""
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    slug = _slug_global()
    client = None
    for r in runs:
        corr = CORRIGES / f"corrige_{slug}_{r.tag}.md"
        ana = CORRIGES / f"analyse_{slug}_{r.tag}.md"
        textes = [p for p in (ana, corr) if p.exists()]
        if not textes or not r.output:
            continue
        taille = sum(p.stat().st_size for p in textes)
        cle = f"{r.tag}:{taille}"
        if cle in cache:
            vis = cache[cle]
        elif use_api:
            try:
                import anthropic
                if client is None:
                    client = anthropic.Anthropic()
                m = "claude-opus-4-8"   # tokenizer commun (l'API de génération Fable est coupée)
                txt = "\n".join(p.read_text(encoding="utf-8") for p in textes)
                vis = client.messages.count_tokens(
                    model=m, messages=[{"role": "user", "content": txt}]).input_tokens
                cache[cle] = vis
            except Exception as e:
                print(f"  count_tokens indisponible ({e}); repli campagne.json")
                vis = None
        else:
            vis = None
        if vis:
            r.thinking_pct = round(100 * (r.output - vis) / r.output, 1)
    SORTIE.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1))

    # repli : campagne.json pour les runs sans valeur
    manquants = [r for r in runs if r.thinking_pct is None]
    camp = COMPARAISONS / "campagne.json"
    if manquants and camp.exists():
        cj = json.loads(camp.read_text())
        idx = {(c["modele"], c["effort"], c.get("sans_rapport", False)): c.get("thinking_pct")
               for c in cj.get("runs", [])}
        for r in manquants:
            r.thinking_pct = idx.get((r.modele, r.effort, r.sans_rapport))


# --- Helpers de tracé -----------------------------------------------------------------------
def _annoter(ax, x, y, txt):
    ax.annotate(txt, (x, y), textcoords="offset points", xytext=(6, 4),
                fontsize=8, alpha=0.85)


def _zone_optimale(ax, coin="haut-gauche", label="performant & pas cher", frac_x=0.45, frac_y=0.55):
    """Trace un triangle rectangle translucide marquant la zone « idéale » (arbitraire),
    avec sa légende écrite *hors* du graphe, dans le même coin.

    coin : où se loge l'angle droit. 'haut-gauche' = y haut + x bas (cas score↔coût/temps) ;
    'bas-gauche' = x bas + y bas (cas coût↔temps). frac_x/frac_y = étendue de la zone (0–1).
    label : adapté aux axes du graphe (ex. « performant & pas cher », « rapide & pas cher »).
    """
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    lx = x0 + frac_x * (x1 - x0)
    if coin == "bas-gauche":
        cy = y0; ly = y0 + frac_y * (y1 - y0)
        ty, va = -0.085, "top"        # légende sous le coin bas-gauche
    else:  # haut-gauche
        cy = y1; ly = y0 + (1 - frac_y) * (y1 - y0)
        ty, va = 1.02, "bottom"       # légende au-dessus du coin haut-gauche
    tri = plt.Polygon([(x0, cy), (lx, cy), (x0, ly)], closed=True,
                      facecolor="#2ca02c", alpha=0.10, edgecolor="#2ca02c",
                      linestyle="--", linewidth=1.2, zorder=0)
    ax.add_patch(tri)
    ax.text(0.0, ty, f"▰ zone optimale : {label}", transform=ax.transAxes,
            ha="left", va=va, fontsize=8, color="#1d7a1d", style="italic", clip_on=False)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)


def _scatter_vs(runs, xkey, xlabel, titre, fig_path, xfmt=None, zone_label="performant & pas cher"):
    """Nuage générique score (y) vs une grandeur x, points = configs jugées."""
    pts = [r for r in runs if r.score is not None and getattr(r, xkey) is not None]
    fig, ax = plt.subplots(figsize=(9, 6))
    # Relie les configs identiques SAUF l'effort/thinking (courbe d'effort par modèle ×
    # condition de rapport) : trait plein = avec rapport, tiret = sans rapport. Le `brut`,
    # config isolée (modèle nu), n'est pas relié.
    series: dict = {}
    for r in pts:
        if getattr(r, "brut", False):
            continue
        series.setdefault((r.modele, r.sans_rapport), []).append(r)
    for (mod, sr), grp in series.items():
        grp = sorted([r for r in grp if r.effort in ORDRE_EFFORT],
                     key=lambda r: ORDRE_EFFORT.index(r.effort))
        if len(grp) >= 2:
            ax.plot([getattr(r, xkey) for r in grp], [r.score for r in grp],
                    ls="--" if sr else "-", color=COULEUR_MODELE.get(mod, "gray"),
                    alpha=0.4, lw=1.3, zorder=2)
    for r in pts:
        x = getattr(r, xkey)
        ax.scatter(x, r.score, s=130, c=COULEUR_MODELE.get(r.modele, "gray"),
                   marker=_marqueur(r), edgecolors="black",
                   linewidths=0.6, zorder=3)
        _annoter(ax, x, r.score, r.label)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Score qualité /20 (pondéré — 6 critères du barème de prepa evaluer)")
    ax.set_title(titre)
    ax.grid(True, alpha=0.3)
    if xfmt:
        ax.xaxis.set_major_formatter(xfmt)
    _zone_optimale(ax, coin="haut-gauche", label=zone_label)
    leg = [Patch(color=COULEUR_MODELE["opus"], label="opus"),
           Patch(color=COULEUR_MODELE["fable"], label="fable"),
           plt.Line2D([], [], marker="o", color="gray", ls="", label="avec rapport"),
           plt.Line2D([], [], marker="X", color="gray", ls="", label="sans rapport"),
           plt.Line2D([], [], marker="P", color="gray", ls="", label="brut (modèle nu)"),
           plt.Line2D([], [], color="gray", ls="-", alpha=0.5,
                      label="ligne = effort croissant (low→max)")]
    ax.legend(handles=leg, loc="best", framealpha=0.9)
    fig.tight_layout()
    fig.savefig(fig_path, dpi=140, bbox_inches="tight")
    plt.close(fig)


# --- Figures --------------------------------------------------------------------------------
def fig_score_cout(runs, p):
    from matplotlib.ticker import FuncFormatter
    _scatter_vs(runs, "cout", "Coût (USD)", "Qualité vs coût", p,
                xfmt=FuncFormatter(lambda v, _: f"${v:.2f}"),
                zone_label="performant & pas cher")


def fig_score_temps(runs, p):
    from matplotlib.ticker import FuncFormatter
    for r in runs:
        r.duree_min = r.duree_s / 60 if r.duree_s else None
    _scatter_vs(runs, "duree_min", "Durée (min)", "Qualité vs temps", p,
                xfmt=FuncFormatter(lambda v, _: f"{v:.0f}"),
                zone_label="performant & rapide")


def fig_score_thinking(runs, p):
    from matplotlib.ticker import FuncFormatter
    _scatter_vs(runs, "thinking_pct", "Réflexion (% des tokens de sortie)",
                "Qualité vs proportion de raisonnement", p,
                xfmt=FuncFormatter(lambda v, _: f"{v:.0f}%"),
                zone_label="performant & sobre en réflexion")


def fig_dimensions_empilees(runs, p):
    """Les 6 critères empilés (somme /60) par config jugée ; la fidélité au rapport /10
    (axe séparé, hors score qualité) figure en segment hachuré au-dessus, si évaluée.
    Le chiffre au sommet = score qualité /20 (pondéré)."""
    notes_runs = sorted([r for r in runs if r.notes],
                        key=lambda r: (r.modele, r.sans_rapport, r.score or 0), reverse=False)
    fig, ax = plt.subplots(figsize=(max(9, 1.1 * len(notes_runs)), 6.5))
    x = range(len(notes_runs))
    bas = [0.0] * len(notes_runs)
    for dim in ORDRE_DIM:
        vals = [r.notes.get(dim, 0) for r in notes_runs]
        for i, (v, b) in enumerate(zip(vals, bas)):
            ax.bar(i, v, bottom=b, color=COULEUR_DIM[dim], edgecolor="white",
                   linewidth=0.5, label=dim if i == 0 else None)
        bas = [b + v for b, v in zip(bas, vals)]
    # Fidélité au rapport /10 : segment hachuré au-dessus de la pile (hors score qualité).
    haut = list(bas)
    fid_lbl = True
    for i, r in enumerate(notes_runs):
        if r.fidelite is not None:
            ax.bar(i, r.fidelite, bottom=bas[i], color="#555555", edgecolor="white",
                   linewidth=0.5, hatch="xx", alpha=0.45,
                   label="Fidélité /10 (axe séparé, hors score)" if fid_lbl else None)
            haut[i] = bas[i] + r.fidelite
            fid_lbl = False
    for i, r in enumerate(notes_runs):
        sc = f"{r.score:.1f}" if r.score is not None else "—"
        ax.text(i, haut[i] + 0.4, f"q {sc}", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels([r.label for r in notes_runs], rotation=35, ha="right", fontsize=8)
    ax.set_ylabel("Somme des 6 critères /10  (+ fidélité hachurée)")
    ax.set_title("Décomposition de la qualité par critère (barème 6+1)", pad=64)
    ax.text(0.5, -0.30, "Barres = 6 critères de qualité empilés (somme /60).  "
            "« q » au sommet = score qualité /20 (pondéré).  "
            "Segment hachuré = fidélité au rapport /10 (axe séparé, hors score ; absent "
            "pour brut/∅rap).", transform=ax.transAxes, ha="center", fontsize=7.5,
            style="italic", color="#444")
    ax.legend(ncol=3, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1.07))
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)


def fig_cout_temps_bulles(runs, p):
    """Suggestion : front coût/temps, taille ∝ tokens de sortie, couleur = qualité."""
    pts = [r for r in runs if r.duree_s]
    fig, ax = plt.subplots(figsize=(9, 6))
    sc = None
    for r in pts:
        couleur = r.score if r.score is not None else None
        sc = ax.scatter(r.cout, r.duree_s / 60, s=r.output / 250, marker=_marqueur(r),
                        c=[couleur] if couleur is not None else "lightgray",
                        cmap="RdYlGn", vmin=10, vmax=20, edgecolors="black",
                        linewidths=0.6, zorder=3)
        _annoter(ax, r.cout, r.duree_s / 60, r.label)
    ax.set_xlabel("Coût (USD)")
    ax.set_ylabel("Durée (min)")
    ax.set_title("Coût vs temps  (taille ∝ tokens de sortie, couleur = qualité)")
    ax.grid(True, alpha=0.3)
    _zone_optimale(ax, coin="bas-gauche", label="rapide & pas cher")
    if sc is not None and any(r.score is not None for r in pts):
        fig.colorbar(sc, ax=ax, label="Score qualité /20")
    fig.tight_layout()
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)


def fig_effort_tokens(runs, p):
    """Sortie totale (ligne) et réflexion en valeur absolue (aire colorée), même échelle Mtok.

    La réflexion est tracée en tokens absolus (= sortie × thinking%), pas en pourcentage :
    l'aire colorée sous la courbe = part de raisonnement ; l'écart à la ligne = texte visible.
    """
    ordre = ["low", "medium", "high", "xhigh", "max"]
    fig, ax = plt.subplots(figsize=(9, 6))
    présents = set()
    for mod in sorted({r.modele for r in runs}):
        série = sorted([r for r in runs if r.modele == mod and not r.sans_rapport
                        and r.effort in ordre and r.thinking_pct is not None],
                       key=lambda r: ordre.index(r.effort))
        if not série:
            continue
        xs = [ordre.index(r.effort) for r in série]
        out_m = [r.output / 1e6 for r in série]
        think_m = [r.output * r.thinking_pct / 100 / 1e6 for r in série]
        coul = COULEUR_MODELE.get(mod, "gray")
        ax.fill_between(xs, 0, think_m, color=coul, alpha=0.18,
                        label=f"{mod} — réflexion (Mtok)")
        ax.plot(xs, out_m, "-o", color=coul, label=f"{mod} — sortie totale (Mtok)")
        ax.plot(xs, think_m, "--", color=coul, alpha=0.7, linewidth=1)
        présents.update(xs)
    ax.set_xticks(sorted(présents))
    ax.set_xticklabels([ordre[i] for i in sorted(présents)])
    ax.set_xlabel("Effort")
    ax.set_ylabel("Tokens (Mtok)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.2f}"))
    ax.set_title("Sortie totale & réflexion (valeur absolue) selon l'effort — avec rapport")
    ax.grid(True, alpha=0.3)
    ax.set_ylim(bottom=0)
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(p, dpi=140)
    plt.close(fig)


def fig_ablation_radar(runs, p):
    """Suggestion : radar des 6 dimensions, avec rapport vs sans rapport (effet ablation)."""
    import numpy as np
    cibles = [r for r in runs if r.notes and (r.sans_rapport or r.effort in ("xhigh", "max"))]
    # garde, par modèle, la paire xhigh avec/sans rapport si dispo
    sel = []
    for mod in sorted({r.modele for r in cibles}):
        avec = next((r for r in runs if r.modele == mod and not r.sans_rapport
                     and r.effort == "xhigh" and r.notes), None)
        sans = next((r for r in runs if r.modele == mod and r.sans_rapport and r.notes), None)
        sel += [r for r in (avec, sans) if r]
    if not sel:
        return False
    angles = np.linspace(0, 2 * np.pi, len(ORDRE_DIM), endpoint=False).tolist()
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    for r in sel:
        vals = [r.notes.get(d, 0) for d in ORDRE_DIM]
        vals += vals[:1]
        style = "--" if r.sans_rapport else "-"
        ax.plot(angles, vals, style, color=COULEUR_MODELE.get(r.modele, "gray"), label=r.label)
        ax.fill(angles, vals, color=COULEUR_MODELE.get(r.modele, "gray"), alpha=0.08)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(ORDRE_DIM, fontsize=8)
    ax.set_ylim(0, 10)
    ax.set_title("Profil par dimension — effet de l'ablation du rapport", pad=20)
    ax.legend(loc="lower right", bbox_to_anchor=(1.25, -0.05), fontsize=8)
    fig.tight_layout()
    fig.savefig(p, dpi=140)
    plt.close(fig)
    return True


# --- Registre : ajouter une figure = ajouter une entrée -------------------------------------
CHARTS = {
    "01_score_vs_cout.png": fig_score_cout,
    "02_score_vs_temps.png": fig_score_temps,
    "03_score_vs_thinking.png": fig_score_thinking,
    "04_dimensions_empilees.png": fig_dimensions_empilees,
    "05_cout_vs_temps_bulles.png": fig_cout_temps_bulles,
    "06_tokens_selon_effort.png": fig_effort_tokens,
    "07_radar_ablation.png": fig_ablation_radar,
}


# Critère exclu du leaderboard 5-critères : le seul strictement impossible sans le rapport
# (les commentaires du correcteur, eux, restent évaluables même nus → gardés).
CRITERE_RAPPORT = "Fidélité"

# Critères de qualité de la réponse — évalués pour TOUTES les configs (y c. brut/∅rap),
# dans l'ordre d'affichage. Définitions reprises du prompt du juge (comparer_corriges.py).
DEF_QUALITE = [
    ("Exactitude", "Exactitude mathématique", "démonstrations correctes ; théorèmes nommés et "
     "hypothèses vérifiées au point d'emploi ; cas dégénérés traités ; interversions justifiées. "
     "**Critère prioritaire** : une erreur prime sur toute qualité de forme."),
    ("Périmètre", "Respect du périmètre programme (MPSI + MP)", "aucun outil hors-programme "
     "employé sans le signaler et sans proposer la voie au programme."),
    ("Complétude", "Complétude", "toutes les questions traitées ; profondeur calibrée sur la "
     "difficulté constatée (les questions peu réussies reçoivent le plus de soin)."),
    ("Concision", "Concision et clarté pédagogique", "rédaction « de copie » : chaque phrase "
     "porte un argument, résultat mis en évidence, pas de délayage."),
]
DIMS_QUALITE = [court for court, _, _ in DEF_QUALITE]   # ordre : qualité d'abord
DIMS_RAPPORT = ["Fidélité", "Commentaires"]              # fusionnés en un critère « rapport »
MARQUEUR_DEBUT, MARQUEUR_FIN = "<!-- TABLEAUX:START -->", "<!-- TABLEAUX:END -->"


def _moy(notes: dict, dims: list[str]) -> float | None:
    vals = [notes[d] for d in dims if d in notes]
    return sum(vals) / len(vals) if vals else None


def _c(v) -> str:
    return f"{v:.1f}" if isinstance(v, (int, float)) else "—"


def _q4(notes: dict) -> float | None:
    """Note de qualité de la réponse = moyenne des 4 critères hors-rapport."""
    return _moy(notes, DIMS_QUALITE)


def _rapport(run: Run) -> float | None:
    """Critère rapport fusionné = moyenne(Fidélité, Commentaires) ; None si rapport non injecté."""
    if run.sans_rapport:          # brut ou ∅rap : non évalué (document non fourni)
        return None
    return _moy(run.notes, DIMS_RAPPORT)


def _bloc_tableaux(runs: list[Run]) -> str:
    """Bloc markdown : définitions (qualité puis rapport) + tableau détaillé + leaderboard
    classé sur la qualité de réponse (base commune à brut/∅rap/complet)."""
    jugés = [r for r in runs if r.notes]
    L: list[str] = ["## Annexe — notes détaillées & leaderboard",
                    "", "*Section régénérée par `python scripts/graphiques.py --tableaux`. "
                    "Note d'une dimension = moyenne des `note_A/note_B` du juge sur toutes les "
                    "comparaisons où la config apparaît. `complet` = rapport+programmes+système ; "
                    "`∅rap` = sans rapport ; `brut` = modèle nu (sujet seul).*", ""]

    # --- Définition des critères (qualité d'abord, puis rapport) ---------------------------
    L += ["### Critères (réordonnés : qualité de la réponse, puis rapport)", "",
          "**A. Qualité de la réponse** — évaluée pour *toutes* les configs, y compris `brut` et `∅rap` :", ""]
    for i, (_, nom, deff) in enumerate(DEF_QUALITE, 1):
        L.append(f"{i}. **{nom}** — {deff}")
    L += ["",
          "**B. Fidélité au rapport du jury** — **non évaluée** pour `brut`/`∅rap` (rapport non "
          "injecté → critère inapplicable). Fusion des deux ex-critères du juge, fortement corrélés :", "",
          "5. **Fidélité au rapport (incl. commentaires du correcteur)** — statistiques, méthodes "
          "et mises en garde attribuées au jury réellement traçables dans le rapport (non inventées), "
          "et commentaires de correcteur utiles et fidèles. *= moyenne des ex-critères « Fidélité au "
          "rapport » et « Qualité des commentaires du correcteur ».*", ""]

    # --- Tableau détaillé -----------------------------------------------------------------
    L += ["### Tableau détaillé", "",
          "| Config | Exact. | Périm. | Complét. | Concis. | **Qualité /4** | Fidélité | Comment. | **Rapport /10** |",
          "|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|"]
    for r in sorted(jugés, key=lambda r: (_q4(r.notes) or 0, _rapport(r) or 0), reverse=True):
        n = r.notes
        rap = _rapport(r)
        # colonnes rapport masquées (—) quand le rapport n'est pas injecté
        fid = _c(n.get("Fidélité")) if not r.sans_rapport else "—"
        com = _c(n.get("Commentaires")) if not r.sans_rapport else "—"
        L.append(f"| {r.label} | " + " | ".join(_c(n.get(d)) for d in DIMS_QUALITE)
                 + f" | **{_c(_q4(n))}** | {fid} | {com} | **{_c(rap)}** |")
    L += ["", "*Qualité /4 = moyenne (Exactitude, Périmètre, Complétude, Concision). "
          "Rapport /10 = moyenne (Fidélité, Commentaires) ; « — » = non évalué (rapport non injecté).*", ""]

    # --- Leaderboard (classé sur la qualité de réponse) -----------------------------------
    L += ["### Leaderboard — qualité de la réponse (base commune à tous les modèles)", "",
          "*Classement sur les **4 critères de qualité**, seuls applicables à `brut`/`∅rap`. La "
          "colonne Rapport montre, à part, la valeur ajoutée par le rapport (réservée au `complet`).*", "",
          "| # | Config | **Qualité /4** | Rapport /10 |",
          "|:--:|---|:--:|:--:|"]
    classés = sorted(jugés, key=lambda r: (_q4(r.notes) or 0, _rapport(r) or 0), reverse=True)
    for i, r in enumerate(classés, 1):
        médaille = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, str(i))
        L.append(f"| {médaille} | {r.label} | **{_c(_q4(r.notes))}** | {_c(_rapport(r))} |")
    L += ["", "**À lire avec prudence :**",
          "- Sur la **qualité pure**, `brut` et `∅rap` sont **au niveau du `complet`** (Exactitude, "
          "Périmètre, Complétude ≈ 9). Toute la valeur du dispositif est dans la colonne **Rapport** "
          "(9–10 pour le complet, *inatteignable* sans le document).",
          "- Notes = **moyennes sur un nombre variable de comparaisons** (les `low` n'apparaissent "
          "qu'une fois → estimation plus bruitée et plutôt généreuse).",
          "- Biais de juge (ici juge `opus`) ; voir les réserves méthodologiques ci-dessus."]
    return "\n".join(L)


def ecrire_tableaux(runs: list[Run], cible: Path | None = None) -> Path:
    """Injecte le bloc définitions+tableaux dans un md existant, entre les marqueurs
    TABLEAUX (remplacé si déjà présents, sinon ajouté en fin). Défaut : CONCLUSION.md."""
    cible = cible or (config.DOCS_DIR / "CONCLUSION.md")
    bloc = f"{MARQUEUR_DEBUT}\n{_bloc_tableaux(runs)}\n{MARQUEUR_FIN}"
    texte = cible.read_text(encoding="utf-8") if cible.exists() else ""
    if MARQUEUR_DEBUT in texte and MARQUEUR_FIN in texte:
        texte = re.sub(re.escape(MARQUEUR_DEBUT) + ".*?" + re.escape(MARQUEUR_FIN),
                       lambda _: bloc, texte, flags=re.DOTALL)
    else:
        texte = texte.rstrip() + "\n\n" + bloc + "\n"
    cible.write_text(texte, encoding="utf-8")
    return cible


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    use_api = "--no-api" not in argv
    runs = charger_runs()
    charger_evaluations(runs)
    enrichir_thinking(runs, use_api)

    if "--tableaux" in argv:
        print(_bloc_tableaux(runs))
        cible = ecrire_tableaux(runs)
        print(f"\n→ injecté (entre marqueurs TABLEAUX) dans : {cible.relative_to(RACINE)}")
        return 0

    if "--list" in argv:
        for r in sorted(runs, key=lambda r: (r.modele, r.effort, r.sans_rapport)):
            s = f"{r.score:.2f}" if r.score is not None else "—"
            tp = f"{r.thinking_pct}%" if r.thinking_pct is not None else "—"
            print(f"{r.label_cmp:24} score={s:>5}  coût=${r.cout:>5.2f}  "
                  f"{r.duree_s/60:>5.1f}min  out={r.output:>6}  think={tp:>5}  notes={len(r.notes)}/6")
        return 0

    SORTIE.mkdir(parents=True, exist_ok=True)
    for nom, fn in CHARTS.items():
        chemin = SORTIE / nom
        res = fn(runs, chemin)
        état = "—" if res is False else "✓"
        print(f"{état} {chemin.relative_to(RACINE)}")
    print(f"\n{len([r for r in runs if r.notes])} configs jugées / {len(runs)} runs — "
          f"figures dans {SORTIE.relative_to(RACINE)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
