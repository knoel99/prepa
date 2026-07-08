"""Graphiques récapitulatifs de la campagne (effort × documents × modèle).

Entièrement **piloté par les fichiers** : aucune donnée n'est codée en dur. On lit
  - `copies/copie_*.meta.json`         → un run par fichier (coût, durée, tokens, parties…)
  - `evaluations/evaluation_*.json`    → notation absolue (barème 6+1 de `bellecopie evaluer`) :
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

from .. import config
from .levels import _LIBELLE as LIB_NIVEAU
from .levels import LEVELS

RACINE = config.ROOT
COPIES = config.COPIES_DIR
COMPARAISONS = config.EVALUATIONS_DIR
SORTIE = config.CHARTS_DIR

# Préfixes des fichiers de copie : « copie_ » (courant) et « corrige_ » (legacy, lu pour
# rétro-compatibilité avec les données générées avant le renommage).
_PREFIXES = ("copie_", "corrige_")


def _metas():
    """Itère les .meta.json de copies, des deux préfixes, sans doublon de nom."""
    vus: set[str] = set()
    for pfx in _PREFIXES:
        for p in sorted(COPIES.glob(f"{pfx}*.meta.json")):
            if p.name not in vus:
                vus.add(p.name)
                yield p


def _tag_du_meta(name: str, slug: str) -> str | None:
    """Tag (modèle + suffixe) d'un meta de l'épreuve `slug`, quel que soit le préfixe."""
    for pfx in _PREFIXES:
        tete = f"{pfx}{slug}_"
        if name.startswith(tete):
            return name[len(tete) : -len(".meta.json")]
    return None


CACHE = SORTIE / ".thinking_cache.json"

# --- Dimensions : les six critères pondérés de `bellecopie evaluer` (libellé long = clé du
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
COULEUR_DIM = dict(zip(ORDRE_DIM, plt.cm.viridis([i / 5 for i in range(6)]), strict=False))

# Ordre canonique de l'effort (= profondeur de réflexion), pour relier les séries.
ORDRE_EFFORT = ["low", "medium", "high", "xhigh", "max"]


def _dim_court(nom: str) -> str | None:
    """Normalise un nom de dimension (gère 'périmètre (MPSI+MP)') vers son libellé court."""
    for long, court in DIMENSIONS:
        if nom.startswith(long.split(" (")[0]):
            return court
    return None


# --- Modèle de données ----------------------------------------------------------------------
@dataclass
class Run:
    tag: str  # identifiant fichier, ex. "opus_xhigh-sansrapport"
    modele: str  # "opus" | "fable"
    effort: str  # "low" | "medium" | "high" | "xhigh" | "max"
    sans_rapport: bool  # rapport non injecté (vrai aussi pour le brut)
    cout: float
    duree_s: float
    output: int
    parties: int
    stop: str
    pct_q: float
    brut: bool = False  # modèle nu : sujet seul, aucun document ni système
    thinking_pct: float | None = None
    notes: dict = field(default_factory=dict)  # libellé court -> note /10 (juge `evaluer`)
    score_q20: float | None = None  # score qualité /20 (pondéré, déterministe)
    note_jury: float | None = None  # note jury simulée /20
    fidelite: float | None = None  # fidélité au rapport /10 (axe séparé)
    niveau: str | None = None  # touriste..jury (sweep de connaissance) ; None = sweep d'effort

    @property
    def label_cmp(self) -> str:
        """Étiquette de config : 'opus-xhigh', 'fable-xhigh-sansrap', 'opus-brut', 'haiku-annales'…
        Le niveau prime (sweep de connaissance) pour ne pas entrer en collision avec les runs
        d'effort (p. ex. opus-touriste ≠ opus-brut, et haiku-programme/annales/jury
        distincts malgré le même effort)."""
        if self.niveau:
            return f"{self.modele}-{self.niveau}"
        if self.brut:
            return f"{self.modele}-brut"
        return f"{self.modele}-{self.effort}" + ("-sansrap" if self.sans_rapport else "")

    @property
    def label(self) -> str:
        if self.niveau:
            return f"{self.modele} {self.niveau}"
        if self.brut:
            return f"{self.modele} brut"
        return f"{self.modele} {self.effort}" + (" ∅rap" if self.sans_rapport else "")

    @property
    def label_complet(self) -> str:
        """Étiquette de point : nom commercial + **effort de réflexion** en parenthèses,
        ex. « Claude Opus 4.8 (max) », « Claude Sonnet 4.6 (high) ». Un suffixe disambigue
        les conditions qui coexistent sur un même nuage : « (xhigh, ∅rap) », « (max, brut) »."""
        nom = NOM_MODELE.get(self.modele, self.modele)
        qual = self.effort
        if self.niveau:  # sweep de niveau : effort fixe → niveau disambigue
            qual += f", {self.niveau}"
        elif self.brut:
            qual += ", brut"
        elif self.sans_rapport:
            qual += ", ∅rap"
        return f"{nom} ({qual})"

    @property
    def score(self) -> float | None:
        """Score qualité /20 (pondéré, calculé par `bellecopie evaluer`) ; None si non jugé."""
        return self.score_q20


COULEUR_MODELE = {"opus": "#1f77b4", "fable": "#d62728", "sonnet": "#2ca02c", "haiku": "#ff7f0e"}
# Orange officiel de la marque Anthropic (#d97757) : couleur unique des points des
# graphiques à points (la nature du modèle est portée par l'étiquette, plus par la couleur).
COULEUR_ANTHROPIC = "#d97757"
# Nom commercial complet du modèle producteur (étiquette des points, ex. « Claude Opus 4.8 »).
NOM_MODELE = {
    "opus": "Claude Opus 4.8",
    "opus-fast": "Claude Opus 4.8 fast",
    "fable": "Claude Fable 5",
    "sonnet": "Claude Sonnet 4.6",
    "haiku": "Claude Haiku 4.5",
}
# Niveaux de préparation de l'IA-candidat (benchmark.levels) : axe des figures « sweep de niveau ».
ORDRE_NIVEAU = list(LEVELS)

# Tokenizer à utiliser dans count_tokens selon le modèle producteur (pour thinking%).
# Fable partage le tokenizer Opus (API de génération coupée mais comptage commun).
_MODEL_TOKENIZER = {
    "opus": "claude-opus-4-8",
    "opus-fast": "claude-opus-4-8",
    "fable": "claude-opus-4-8",
    "sonnet": "claude-sonnet-4-6",
    "haiku": "claude-haiku-4-5",
}
MARQUEUR_RAP = {False: "o", True: "X"}  # rond = avec rapport, croix = sans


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
    """Slug de l'épreuve cible = celui porté par le PLUS de copies (les autres épreuves,
    p. ex. une copie isolée ENS Maths C, sont hors périmètre des graphes)."""
    from collections import Counter

    slugs: Counter[str] = Counter()
    for meta_p in _metas():
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        s = _slug(meta) if "epreuve" in meta else meta.get("slug")
        if s:
            slugs[s] += 1
    if not slugs:
        raise RuntimeError("Aucun meta avec 'epreuve' ni 'slug' dans copies/.")
    return slugs.most_common(1)[0][0]


def charger_runs() -> list[Run]:
    """Un Run par meta de copie. Dédoublonne par config en préférant un tag suffixé
    (run de campagne) à un tag nu (run manuel pré-campagne)."""
    slug = _slug_global()
    par_label: dict[str, Run] = {}
    for meta_p in _metas():
        tag = _tag_du_meta(meta_p.name, slug)
        if tag is None:
            continue  # autre épreuve : hors périmètre
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        mod = meta["modele"]
        brut = "brut" in tag or meta.get("mode") == "brut"
        m_niv = re.search(r"_(touriste|programme|annales|jury)$", tag)
        niveau = m_niv.group(1) if m_niv else None
        # Rapport injecté seulement au niveau 'jury' (et dans les runs d'effort
        # sans 'sansrap'/'brut').
        sans_rap = ("sansrap" in tag) or brut or (niveau is not None and niveau != "jury")
        run = Run(
            tag=tag,
            modele=mod["provider"],
            effort=mod["effort"],
            sans_rapport=sans_rap,
            niveau=niveau,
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
    """Remplit, depuis les `evaluation_*.json` de `bellecopie evaluer` (un fichier par copie
    notée) : run.notes (6 critères /10), run.score_q20, run.note_jury, run.fidelite.

    L'évaluation est posée avec `--label = tag de la copie`, donc on relie par le tag ;
    repli via le nom de la copie (`copie_<slug>_<tag>` ou legacy `corrige_…`)."""
    par_tag = {r.tag: r for r in runs}
    for ev_p in COMPARAISONS.glob("evaluation_*.json"):
        d = json.loads(ev_p.read_text(encoding="utf-8"))
        meta, verdict = d.get("meta", {}), d.get("verdict", {})
        run = par_tag.get(meta.get("label"))
        if run is None:
            stem = Path(meta.get("copie", "")).stem  # corrige_<slug>_<tag>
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
        corr = next(
            (
                c
                for c in (
                    COPIES / f"copie_{slug}_{r.tag}.md",
                    COPIES / f"corrige_{slug}_{r.tag}.md",
                )
                if c.exists()
            ),
            COPIES / f"copie_{slug}_{r.tag}.md",
        )
        ana = COPIES / f"analyse_{slug}_{r.tag}.md"
        textes = [p for p in (ana, corr) if p.exists()]
        if not textes or not r.output:
            continue
        taille = sum(p.stat().st_size for p in textes)
        cle = f"{r.modele}:{r.tag}:{taille}"  # modèle dans la clé : tokenizer propre au modèle
        if cle in cache:
            vis = cache[cle]
        elif use_api:
            try:
                import anthropic

                if client is None:
                    client = anthropic.Anthropic()
                # Tokenizer du modèle qui a produit la copie (sinon Haiku/Sonnet, comptés
                # avec le tokenizer Opus, donnent un thinking% faux, parfois négatif).
                m = _MODEL_TOKENIZER.get(r.modele, "claude-opus-4-8")
                txt = "\n".join(p.read_text(encoding="utf-8") for p in textes)
                vis = client.messages.count_tokens(
                    model=m, messages=[{"role": "user", "content": txt}]
                ).input_tokens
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
        idx = {
            (c["modele"], c["effort"], c.get("sans_rapport", False)): c.get("thinking_pct")
            for c in cj.get("runs", [])
        }
        for r in manquants:
            r.thinking_pct = idx.get((r.modele, r.effort, r.sans_rapport))


# --- Helpers de tracé -----------------------------------------------------------------------
def _annoter(ax, x, y, txt):
    ax.annotate(txt, (x, y), textcoords="offset points", xytext=(6, 4), fontsize=8, alpha=0.85)


def _placer_labels(ax, items, fontsize=8, couleur="#333333"):
    """Pose les étiquettes `items = [(x, y, texte), …]` (coordonnées de données) en évitant
    qu'elles se chevauchent quand les points sont proches.

    Stratégie gloutonne en pixels : on fige les transformations (`draw`), on réserve la
    place de chaque point, puis pour chaque étiquette on essaie une série de décalages
    croissants (droite/gauche, haut/bas, diagonales) et on retient le premier dont la
    boîte de texte ne recouvre ni un point ni une étiquette déjà posée. Un trait fin relie
    l'étiquette à son point lorsqu'elle a dû être éloignée."""
    if not items:
        return
    fig = ax.figure
    fig.canvas.draw()  # fige transData pour des positions fiables
    ppx = fig.dpi / 72.0  # pixels par point typographique
    centres = [ax.transData.transform((x, y)) for x, y, _ in items]
    occupes = [
        (px - 6 * ppx, py - 6 * ppx, px + 6 * ppx, py + 6 * ppx) for px, py in centres
    ]  # 1) réserve la pastille de chaque point

    def chevauche(b):
        ax0, ay0, ax1, ay1 = b
        return any(
            ax0 < bx1 and bx0 < ax1 and ay0 < by1 and by0 < ay1 for bx0, by0, bx1, by1 in occupes
        )

    # décalages candidats (dx, dy) en points typographiques : anneaux de rayon croissant,
    # plusieurs directions par anneau → on essaie le plus proche libre d'abord, puis on
    # s'éloigne (utile pour les clusters denses, ex. les configs saturées à ~20/20).
    import math

    candidats = []
    for rayon in (12, 20, 30, 42, 56, 72, 92, 116):
        for deg in (18, -18, 90, -90, 150, -150, 50, -50, 130, -130, 0, 180):
            candidats.append(
                (rayon * math.cos(math.radians(deg)), rayon * math.sin(math.radians(deg)))
            )
    for (px, py), (x, y, txt) in zip(centres, items, strict=False):
        w = len(txt) * fontsize * 0.6 * ppx
        h = fontsize * 1.3 * ppx
        dx, dy, ha = candidats[0][0], candidats[0][1], "left"
        for cdx, cdy in candidats:
            ha = "left" if cdx >= 0 else "right"
            ex, ey = px + cdx * ppx, py + cdy * ppx
            x0 = ex if cdx >= 0 else ex - w
            boite = (x0, ey - h / 2, x0 + w, ey + h / 2)
            if not chevauche(boite):
                dx, dy = cdx, cdy
                occupes.append(boite)
                break
        else:  # aucun décalage libre : on garde le premier
            ex = px + dx * ppx
            occupes.append((ex, py + dy * ppx - h / 2, ex + w, py + dy * ppx + h / 2))
        loin = abs(dx) > 12 or abs(dy) > 20
        ax.annotate(
            txt,
            (x, y),
            textcoords="offset points",
            xytext=(dx, dy),
            ha=ha,
            va="center",
            fontsize=fontsize,
            color=couleur,
            alpha=0.9,
            arrowprops=dict(arrowstyle="-", color=couleur, alpha=0.35, lw=0.6) if loin else None,
        )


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
        cy = y0
        ly = y0 + frac_y * (y1 - y0)
        ty, va = -0.085, "top"  # légende sous le coin bas-gauche
    else:  # haut-gauche
        cy = y1
        ly = y0 + (1 - frac_y) * (y1 - y0)
        ty, va = 1.02, "bottom"  # légende au-dessus du coin haut-gauche
    tri = plt.Polygon(
        [(x0, cy), (lx, cy), (x0, ly)],
        closed=True,
        facecolor="#2ca02c",
        alpha=0.10,
        edgecolor="#2ca02c",
        linestyle="--",
        linewidth=1.2,
        zorder=0,
    )
    ax.add_patch(tri)
    ax.text(
        0.0,
        ty,
        f"▰ zone optimale : {label}",
        transform=ax.transAxes,
        ha="left",
        va=va,
        fontsize=8,
        color="#1d7a1d",
        style="italic",
        clip_on=False,
    )
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)


def _scatter_vs(runs, xkey, xlabel, titre, fig_path, xfmt=None, zone_label="performant & pas cher"):
    """Nuage générique score (y) vs une grandeur x, points = configs jugées."""
    pts = [r for r in runs if r.score is not None and getattr(r, xkey) is not None]
    fig, ax = plt.subplots(figsize=(9, 6))
    # Relie les configs identiques SAUF l'effort/thinking (courbe d'effort par modèle ×
    # condition de rapport) : trait plein = avec rapport, tiret = sans rapport. Le `brut`,
    # config isolée (modèle nu), n'est pas relié.
    series: dict = {}
    for r in pts:
        if getattr(r, "brut", False) or getattr(r, "niveau", None):
            continue  # brut isolé ; runs de niveau = autre expérience
        series.setdefault((r.modele, r.sans_rapport), []).append(r)
    for (_mod, sr), grp in series.items():
        grp = sorted(
            [r for r in grp if r.effort in ORDRE_EFFORT], key=lambda r: ORDRE_EFFORT.index(r.effort)
        )
        if len(grp) >= 2:
            ax.plot(
                [getattr(r, xkey) for r in grp],
                [r.score for r in grp],
                ls="--" if sr else "-",
                color=COULEUR_ANTHROPIC,
                alpha=0.35,
                lw=1.3,
                zorder=2,
            )
    labels = []
    for r in pts:
        x = getattr(r, xkey)
        ax.scatter(
            x,
            r.score,
            s=130,
            c=COULEUR_ANTHROPIC,
            marker=_marqueur(r),
            edgecolors="black",
            linewidths=0.6,
            zorder=3,
        )
        labels.append((x, r.score, r.label_complet))
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Score qualité /20 (pondéré — 6 critères du barème de bellecopie evaluer)")
    ax.set_title(titre)
    ax.grid(True, alpha=0.3)
    if xfmt:
        ax.xaxis.set_major_formatter(xfmt)
    _zone_optimale(ax, coin="haut-gauche", label=zone_label)
    # Points tous à la couleur Anthropic : la légende ne code plus le modèle (porté par
    # l'étiquette) mais seulement la forme du marqueur (condition de rapport) et la ligne.
    leg = [
        plt.Line2D([], [], marker="o", color=COULEUR_ANTHROPIC, ls="", label="avec rapport"),
        plt.Line2D([], [], marker="X", color=COULEUR_ANTHROPIC, ls="", label="sans rapport"),
        plt.Line2D([], [], marker="P", color=COULEUR_ANTHROPIC, ls="", label="brut (modèle nu)"),
        plt.Line2D(
            [],
            [],
            color=COULEUR_ANTHROPIC,
            ls="-",
            alpha=0.5,
            label="ligne = effort croissant (low→max)",
        ),
    ]
    ax.legend(handles=leg, loc="best", frameon=False, fontsize=8)
    # Marge supplémentaire en haut/droite pour loger les étiquettes du cluster saturé (~20/20).
    y0, y1 = ax.get_ylim()
    ax.set_ylim(y0, y1 + 0.20 * (y1 - y0))
    x0, x1 = ax.get_xlim()
    ax.set_xlim(x0, x1 + 0.10 * (x1 - x0))
    _placer_labels(ax, labels)
    fig.tight_layout()
    fig.savefig(fig_path, dpi=140, bbox_inches="tight")
    plt.close(fig)


# --- Figures --------------------------------------------------------------------------------
def fig_score_cout(runs, p):
    from matplotlib.ticker import FuncFormatter

    _scatter_vs(
        runs,
        "cout",
        "Coût (USD)",
        "Qualité vs coût",
        p,
        xfmt=FuncFormatter(lambda v, _: f"${v:.2f}"),
        zone_label="performant & pas cher",
    )


def fig_score_temps(runs, p):
    from matplotlib.ticker import FuncFormatter

    for r in runs:
        r.duree_min = r.duree_s / 60 if r.duree_s else None
    _scatter_vs(
        runs,
        "duree_min",
        "Durée (min)",
        "Qualité vs temps",
        p,
        xfmt=FuncFormatter(lambda v, _: f"{v:.0f}"),
        zone_label="performant & rapide",
    )


def fig_score_thinking(runs, p):
    from matplotlib.ticker import FuncFormatter

    _scatter_vs(
        runs,
        "thinking_pct",
        "Réflexion (% des tokens de sortie)",
        "Qualité vs proportion de raisonnement",
        p,
        xfmt=FuncFormatter(lambda v, _: f"{v:.0f}%"),
        zone_label="performant & sobre en réflexion",
    )


def fig_dimensions_empilees(runs, p):
    """Les 6 critères empilés (somme /60) par config jugée ; la fidélité au rapport /10
    (axe séparé, hors score qualité) figure en segment hachuré au-dessus, si évaluée.
    Le chiffre au sommet = score qualité /20 (pondéré)."""
    notes_runs = sorted(
        [r for r in runs if r.notes],
        key=lambda r: (r.modele, r.sans_rapport, r.score or 0),
        reverse=False,
    )
    fig, ax = plt.subplots(figsize=(max(9, 1.1 * len(notes_runs)), 6.5))
    x = range(len(notes_runs))
    bas = [0.0] * len(notes_runs)
    for dim in ORDRE_DIM:
        vals = [r.notes.get(dim, 0) for r in notes_runs]
        for i, (v, b) in enumerate(zip(vals, bas, strict=False)):
            ax.bar(
                i,
                v,
                bottom=b,
                color=COULEUR_DIM[dim],
                edgecolor="white",
                linewidth=0.5,
                label=dim if i == 0 else None,
            )
        bas = [b + v for b, v in zip(bas, vals, strict=False)]
    # Fidélité au rapport /10 : segment hachuré au-dessus de la pile (hors score qualité).
    haut = list(bas)
    fid_lbl = True
    for i, r in enumerate(notes_runs):
        if r.fidelite is not None:
            ax.bar(
                i,
                r.fidelite,
                bottom=bas[i],
                color="#555555",
                edgecolor="white",
                linewidth=0.5,
                hatch="xx",
                alpha=0.45,
                label="Fidélité /10 (axe séparé, hors score)" if fid_lbl else None,
            )
            haut[i] = bas[i] + r.fidelite
            fid_lbl = False
    for i, r in enumerate(notes_runs):
        sc = f"{r.score:.1f}" if r.score is not None else "—"
        ax.text(i, haut[i] + 0.4, f"q {sc}", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels([r.label for r in notes_runs], rotation=35, ha="right", fontsize=8)
    ax.set_ylabel("Somme des 6 critères /10  (+ fidélité hachurée)")
    ax.set_title("Décomposition de la qualité par critère (barème 6+1)", pad=64)
    ax.text(
        0.5,
        -0.30,
        "Barres = 6 critères de qualité empilés (somme /60).  "
        "« q » au sommet = score qualité /20 (pondéré).  "
        "Segment hachuré = fidélité au rapport /10 (axe séparé, hors score ; absent "
        "pour brut/∅rap).",
        transform=ax.transAxes,
        ha="center",
        fontsize=7.5,
        style="italic",
        color="#444",
    )
    ax.legend(ncol=3, fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1.07), frameon=False)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)


def fig_cout_temps_bulles(runs, p):
    """Suggestion : front coût/temps, taille ∝ tokens de sortie, couleur = qualité."""
    pts = [r for r in runs if r.duree_s]
    fig, ax = plt.subplots(figsize=(9, 6))
    sc = None
    labels = []
    for r in pts:
        couleur = r.score if r.score is not None else None
        sc = ax.scatter(
            r.cout,
            r.duree_s / 60,
            s=r.output / 250,
            marker=_marqueur(r),
            c=[couleur] if couleur is not None else "lightgray",
            cmap="RdYlGn",
            vmin=10,
            vmax=20,
            edgecolors="black",
            linewidths=0.6,
            zorder=3,
        )
        labels.append((r.cout, r.duree_s / 60, r.label_complet))
    _placer_labels(ax, labels)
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
        série = sorted(
            [
                r
                for r in runs
                if r.modele == mod
                and not r.sans_rapport
                and r.effort in ordre
                and r.thinking_pct is not None
            ],
            key=lambda r: ordre.index(r.effort),
        )
        if not série:
            continue
        xs = [ordre.index(r.effort) for r in série]
        out_m = [r.output / 1e6 for r in série]
        think_m = [r.output * r.thinking_pct / 100 / 1e6 for r in série]
        coul = COULEUR_MODELE.get(mod, "gray")
        ax.fill_between(xs, 0, think_m, color=coul, alpha=0.18, label=f"{mod} — réflexion (Mtok)")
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
    ax.legend(fontsize=8, loc="upper left", frameon=False)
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
        avec = next(
            (
                r
                for r in runs
                if r.modele == mod and not r.sans_rapport and r.effort == "xhigh" and r.notes
            ),
            None,
        )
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
    ax.legend(loc="lower right", bbox_to_anchor=(1.25, -0.05), fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(p, dpi=140)
    plt.close(fig)
    return True


# --- Figures « sweep de niveau » (capacité de modèle × touriste..jury) ------------
def _series_niveau(runs):
    """Pour chaque modèle, la liste de ses runs touriste..jury triés par niveau (≥1 point)."""
    out = {}
    for mod in sorted({r.modele for r in runs if r.niveau}):
        série = sorted(
            [r for r in runs if r.modele == mod and r.niveau],
            key=lambda r: ORDRE_NIVEAU.index(r.niveau),
        )
        if série:
            out[mod] = série
    return out


def fig_niveaux_score(runs, p):
    """Score qualité /20 (trait plein) et note jury /20 (tiret) selon le niveau touriste→jury,
    une couleur par capacité de modèle (Haiku < Sonnet < Opus)."""
    séries = _series_niveau([r for r in runs if r.score is not None])
    if not séries:
        return False
    fig, ax = plt.subplots(figsize=(9, 6))
    for mod, série in séries.items():
        coul = COULEUR_MODELE.get(mod, "gray")
        xs = [ORDRE_NIVEAU.index(r.niveau) for r in série]
        nom = NOM_MODELE.get(mod, mod)
        ax.plot(xs, [r.score for r in série], "-o", color=coul, lw=2, label=f"{nom} — qualité /20")
        for r, x in zip(série, xs, strict=False):
            _annoter(ax, x, r.score, f"{r.score:.1f}")
        if all(r.note_jury is not None for r in série):
            ax.plot(
                xs,
                [r.note_jury for r in série],
                "--s",
                color=coul,
                alpha=0.5,
                lw=1.3,
                label=f"{nom} — jury /20",
            )
    ax.set_xticks(range(len(ORDRE_NIVEAU)))
    ax.set_xticklabels([LIB_NIVEAU[n] for n in ORDRE_NIVEAU])
    ax.set_xlabel("Niveau de préparation de l'IA-candidat")
    ax.set_ylabel("Note /20")
    ax.set_title("Qualité selon le niveau de préparation, par capacité de modèle")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8, loc="best", frameon=False)
    fig.tight_layout()
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


def fig_niveaux_cout(runs, p):
    """Coût de génération (USD) selon le niveau touriste→jury, une couleur par capacité de modèle.
    La taille du point ∝ tokens de sortie ; étiquette = score /20 si jugé."""
    séries = _series_niveau(runs)
    if not séries:
        return False
    fig, ax = plt.subplots(figsize=(9, 6))
    for mod, série in séries.items():
        coul = COULEUR_MODELE.get(mod, "gray")
        xs = [ORDRE_NIVEAU.index(r.niveau) for r in série]
        ax.plot(xs, [r.cout for r in série], "-o", color=coul, lw=2, label=NOM_MODELE.get(mod, mod))
        for r, x in zip(série, xs, strict=False):
            ax.scatter(
                x,
                r.cout,
                s=max(40, r.output / 200),
                color=coul,
                edgecolors="black",
                linewidths=0.5,
                zorder=3,
            )
            txt = f"{r.score:.1f}/20" if r.score is not None else ""
            if txt:
                _annoter(ax, x, r.cout, txt)
    ax.set_xticks(range(len(ORDRE_NIVEAU)))
    ax.set_xticklabels([LIB_NIVEAU[n] for n in ORDRE_NIVEAU])
    ax.set_xlabel("Niveau de préparation de l'IA-candidat")
    ax.set_ylabel("Coût de génération (USD)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:.2f}"))
    ax.set_title("Coût selon le niveau, par capacité de modèle  (taille ∝ tokens de sortie)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8, loc="best", frameon=False, title="capacité")
    fig.tight_layout()
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


# --- Figures « 4 cadrans » : un cadran par niveau de préparation ----------------------------
# Vue complémentaire du sweep de niveau : au lieu de mettre le niveau en abscisse et une
# courbe par modèle, on **sépare les données par niveau** — un sous-graphe (cadran) par
# palier (touriste/programme/annales/jury) — et on y place les modèles (haiku/sonnet/opus).
# On lit ainsi, à préparation *fixée*, comment les modèles se comparent, cadran après cadran.
# Titres complets, tels que présentés dans docs/BILAN.md (sections par niveau) : chaque
# cadran porte la phrase complète du palier, pas le libellé court des légendes.
_LIB_NIVEAU = {
    "touriste": "L'IA touriste : sujet seul (modèle nu, sans prompt système)",
    "programme": "+ le programme (millésime), puis le sujet",
    "annales": "+ les annales antérieures (ici ≡ programme, annales indisponibles)",
    "jury": "+ le rapport du jury de l'épreuve composée",
}


def _dedup_modele_effort(runs):
    """Un run par (modèle, effort) — les sweeps d'effort et de niveau se recoupent aux
    extrêmes (p. ex. `opus brut max` ≈ `opus touriste`). Garde le premier rencontré, en préférant
    un run de niveau explicite (jugé dans la même campagne) à un run d'effort."""
    vus, out = set(), []
    for r in sorted(runs, key=lambda r: 0 if r.niveau else 1):
        cle = (r.modele, r.effort)
        if cle in vus:
            continue
        vus.add(cle)
        out.append(r)
    return out


def _effort_max_par_modele(runs):
    """Garde, par modèle, le seul run à l'effort de réflexion le plus élevé présent
    (les cadrans n'affichent que ce point, pas tout le sweep d'effort)."""
    best: dict = {}
    for r in runs:
        if r.effort not in ORDRE_EFFORT:
            continue
        cur = best.get(r.modele)
        if cur is None or ORDRE_EFFORT.index(r.effort) > ORDRE_EFFORT.index(cur.effort):
            best[r.modele] = r
    return list(best.values())


def _niveau_effectif(r) -> str:
    """Niveau de préparation *effectif* d'un run, qu'il vienne du sweep de niveau (palier
    explicite) ou du sweep d'effort, rangé d'après les documents réellement injectés :
      • `brut` (sujet seul)                         → touriste
      • `∅rap` (système + programmes, sans rapport)  → annales (≡ programme ici : pas d'annales)
      • avec rapport du jury                         → jury
    On peut ainsi placer, dans chaque cadran de niveau, *tous* les niveaux de réflexion
    (efforts low→max) du sweep d'effort, qui sinon n'existeraient qu'à contexte complet."""
    if r.niveau:
        return r.niveau
    if getattr(r, "brut", False):
        return "touriste"
    if r.sans_rapport:
        return "annales"
    return "jury"


def _cadrans_scatter(runs, xkey, xlabel, titre, fig_path, xfmt=None):
    """Grille 2×2 : un cadran par niveau d'information touriste..jury (`_niveau_effectif`). Dans
    chacun, score /20 (y) vs `xkey` (x) pour le seul **effort de réflexion maximal** de chaque
    modèle (un point par modèle). Axes partagés pour comparer les cadrans.
    False si rien à tracer."""
    pts = [r for r in runs if r.score is not None and getattr(r, xkey, None) is not None]
    if not pts:
        return False
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharex=True, sharey=True)
    for ax, niv in zip(axes.flat, ORDRE_NIVEAU, strict=False):
        sub = _effort_max_par_modele(
            _dedup_modele_effort([r for r in pts if _niveau_effectif(r) == niv])
        )
        # Relie les points du cadran, triés par abscisse (front coût/temps/réflexion).
        ordonnes = sorted(sub, key=lambda r: getattr(r, xkey))
        if len(ordonnes) >= 2:
            ax.plot(
                [getattr(r, xkey) for r in ordonnes],
                [r.score for r in ordonnes],
                color=COULEUR_ANTHROPIC,
                alpha=0.35,
                lw=1.2,
                zorder=2,
            )
        labels = []
        for r in sub:
            x = getattr(r, xkey)
            ax.scatter(x, r.score, s=60, c=COULEUR_ANTHROPIC, marker=".", zorder=3)
            labels.append((x, r.score, r.label_complet))
        ax.set_title(_LIB_NIVEAU.get(niv, niv), fontsize=10, fontweight="bold")
        ax.grid(True, alpha=0.3)
        # Titres + graduations chiffrées sur les 4 cadrans (sharex/sharey les masque sinon).
        ax.set_xlabel(xlabel)
        ax.set_ylabel("Score qualité /20")
        ax.tick_params(labelbottom=True, labelleft=True)
        if xfmt:
            ax.xaxis.set_major_formatter(xfmt)
        if not sub:
            ax.text(
                0.5,
                0.5,
                "aucune donnée",
                transform=ax.transAxes,
                ha="center",
                va="center",
                color="gray",
                style="italic",
            )
        _placer_labels(ax, labels, fontsize=7)
    # Un seul point par modèle (effort maximal), tous à la couleur Claude : aucune légende
    # nécessaire (le modèle et l'effort sont portés par l'étiquette de chaque point).
    fig.suptitle(titre, fontsize=13, fontweight="bold", y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(fig_path, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


def fig_cadrans_score_cout(runs, p):
    from matplotlib.ticker import FuncFormatter

    return _cadrans_scatter(
        runs,
        "cout",
        "Coût (USD)",
        "Qualité vs coût — un cadran par niveau de préparation",
        p,
        xfmt=FuncFormatter(lambda v, _: f"${v:.2f}"),
    )


def fig_cadrans_score_temps(runs, p):
    from matplotlib.ticker import FuncFormatter

    for r in runs:
        r.duree_min = r.duree_s / 60 if r.duree_s else None
    return _cadrans_scatter(
        runs,
        "duree_min",
        "Durée (min)",
        "Qualité vs temps — un cadran par niveau de préparation",
        p,
        xfmt=FuncFormatter(lambda v, _: f"{v:.0f}"),
    )


def fig_cadrans_score_thinking(runs, p):
    from matplotlib.ticker import FuncFormatter

    return _cadrans_scatter(
        runs,
        "thinking_pct",
        "Réflexion (% des tokens de sortie)",
        "Qualité vs réflexion — un cadran par niveau de préparation",
        p,
        xfmt=FuncFormatter(lambda v, _: f"{v:.0f}%"),
    )


def fig_cadrans_cout_temps(runs, p):
    """Grille 2×2 : un cadran par niveau ; coût (x) vs temps (y), taille ∝ tokens de sortie,
    couleur = score /20. Vue « front coût/temps » déclinée à connaissance fixée."""
    from matplotlib.ticker import FuncFormatter

    pts = [r for r in runs if r.duree_s]
    if not pts:
        return False
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharex=True, sharey=True)
    sc = None
    for ax, niv in zip(axes.flat, ORDRE_NIVEAU, strict=False):
        sub = _effort_max_par_modele(
            _dedup_modele_effort([r for r in pts if _niveau_effectif(r) == niv])
        )
        labels = []
        for r in sub:
            couleur = r.score if r.score is not None else None
            sc = ax.scatter(
                r.cout,
                r.duree_s / 60,
                s=max(40, r.output / 250),
                c=[couleur] if couleur is not None else "lightgray",
                cmap="RdYlGn",
                vmin=10,
                vmax=20,
                edgecolors="black",
                linewidths=0.6,
                zorder=3,
            )
            labels.append((r.cout, r.duree_s / 60, r.label_complet))
        _placer_labels(ax, labels, fontsize=7)
        ax.set_title(_LIB_NIVEAU.get(niv, niv), fontsize=10, fontweight="bold")
        ax.grid(True, alpha=0.3)
        # Titres + graduations chiffrées sur les 4 cadrans (sharex/sharey les masque sinon).
        ax.set_xlabel("Coût (USD)")
        ax.set_ylabel("Durée (min)")
        ax.tick_params(labelbottom=True, labelleft=True)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:.2f}"))
        if not sub:
            ax.text(
                0.5,
                0.5,
                "aucune donnée",
                transform=ax.transAxes,
                ha="center",
                va="center",
                color="gray",
                style="italic",
            )
    if sc is not None:
        fig.colorbar(sc, ax=axes.ravel().tolist(), label="Score qualité /20", shrink=0.6)
    fig.suptitle(
        "Coût vs temps — un cadran par niveau  (taille ∝ tokens, couleur = qualité)",
        fontsize=13,
        fontweight="bold",
    )
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


def fig_cadrans_dimensions(runs, p):
    """Grille 2×2 : un cadran par niveau ; dans chacun, les 6 critères /10 empilés (somme /60),
    une barre par modèle. « q » au sommet = score qualité /20."""
    notes_runs = [r for r in runs if r.notes]
    if not notes_runs:
        return False
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharey=True)
    for ax, niv in zip(axes.flat, ORDRE_NIVEAU, strict=False):
        sub = sorted(
            _effort_max_par_modele(
                _dedup_modele_effort([r for r in notes_runs if _niveau_effectif(r) == niv])
            ),
            key=lambda r: (
                list(COULEUR_MODELE).index(r.modele) if r.modele in COULEUR_MODELE else 99,
                ORDRE_EFFORT.index(r.effort) if r.effort in ORDRE_EFFORT else 9,
            ),
        )
        bas = [0.0] * len(sub)
        for _di, dim in enumerate(ORDRE_DIM):
            vals = [r.notes.get(dim, 0) for r in sub]
            for i, (v, b) in enumerate(zip(vals, bas, strict=False)):
                ax.bar(
                    i,
                    v,
                    bottom=b,
                    color=COULEUR_DIM[dim],
                    edgecolor="white",
                    linewidth=0.5,
                    label=dim if (i == 0 and ax is axes.flat[0]) else None,
                )
            bas = [b + v for b, v in zip(bas, vals, strict=False)]
        for i, r in enumerate(sub):
            sc = f"{r.score:.1f}" if r.score is not None else "—"
            ax.text(i, bas[i] + 0.5, f"q {sc}", ha="center", fontsize=8, fontweight="bold")
        ax.set_xticks(range(len(sub)))
        ax.set_xticklabels([f"{r.modele}\n{r.effort}" for r in sub], fontsize=8)
        ax.set_title(_LIB_NIVEAU.get(niv, niv), fontsize=10, fontweight="bold")
        ax.grid(True, axis="y", alpha=0.3)
        # Titre d'axe + graduations chiffrées sur les 4 cadrans (sharey les masque sinon).
        ax.set_ylabel("Somme des 6 critères /10")
        ax.tick_params(labelleft=True)
        if not sub:
            ax.text(
                0.5,
                0.5,
                "aucune donnée",
                transform=ax.transAxes,
                ha="center",
                va="center",
                color="gray",
                style="italic",
            )
    fig.legend(loc="upper right", fontsize=8, ncol=2, frameon=False, title="critères")
    fig.suptitle(
        "Décomposition de la qualité par critère — un cadran par niveau",
        fontsize=13,
        fontweight="bold",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


def fig_cadrans_effort_score(runs, p):
    """Grille 2×2 : un cadran par configuration de contexte (touriste..jury). Dans chacun,
    **l'effort de réflexion en abscisse** (low→max) et le score /20 en ordonnée — une **courbe
    par modèle** reliant ses efforts. Taille du point ∝ coût (l'effort grossit le point) ;
    le `thinking %` est annoté quand connu. Lecture : à contexte fixé, on voit *l'effet de
    l'effort* — typiquement un plateau de qualité (sature ~20/20) alors que coût et réflexion
    enflent. Complète les cadrans 11–15, qui n'affichent que l'effort maximal.

    Contraste avec `_effort_max_par_modele` : on garde **tous** les efforts. On se restreint à
    l'**expérience d'effort** (`niveau is None`) : les runs du sweep de niveau ont un effort
    *fixe* (abscisse arbitraire) et fausseraient un axe censé dire « effort varié, reste
    constant ». Un contexte sans sweep (p. ex. `programme`, ou `touriste` réduit au `brut`)
    apparaît donc vide ou en marqueur isolé — c'est honnête : le sweep n'a tourné qu'avec
    rapport (jury) et sans rapport (annales)."""
    pts = [r for r in runs if r.score is not None and r.effort in ORDRE_EFFORT and r.niveau is None]
    if not pts:
        return False
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharex=True, sharey=True)
    cmax = max((r.cout for r in pts if r.cout), default=1.0) or 1.0
    présents: set[int] = set()
    for ax, niv in zip(axes.flat, ORDRE_NIVEAU, strict=False):
        sub = _dedup_modele_effort([r for r in pts if _niveau_effectif(r) == niv])
        for mod in sorted({r.modele for r in sub}):
            série = sorted(
                [r for r in sub if r.modele == mod], key=lambda r: ORDRE_EFFORT.index(r.effort)
            )
            coul = COULEUR_MODELE.get(mod, "gray")
            xs = [ORDRE_EFFORT.index(r.effort) for r in série]
            présents.update(xs)
            if len(série) >= 2:  # vrai sweep d'effort → courbe
                ax.plot(
                    xs,
                    [r.score for r in série],
                    "-",
                    color=coul,
                    lw=1.6,
                    alpha=0.8,
                    zorder=2,
                    label=NOM_MODELE.get(mod, mod),
                )
            for r, x in zip(série, xs, strict=False):
                ax.scatter(
                    x,
                    r.score,
                    s=max(60, 900 * r.cout / cmax),
                    color=coul,
                    edgecolors="black",
                    linewidths=0.6,
                    alpha=0.85,
                    zorder=3,
                )
                if r.thinking_pct is not None:
                    _annoter(ax, x, r.score, f"{r.thinking_pct:.0f}%")
        ax.set_title(_LIB_NIVEAU.get(niv, niv), fontsize=10, fontweight="bold")
        ax.grid(True, alpha=0.3)
        ax.set_xlabel("Effort de réflexion")
        ax.set_ylabel("Score qualité /20")
        ax.tick_params(labelbottom=True, labelleft=True)
        if not sub:
            ax.text(
                0.5,
                0.5,
                "aucune donnée",
                transform=ax.transAxes,
                ha="center",
                va="center",
                color="gray",
                style="italic",
            )
    # Échelle y fixe et large : sans elle, l'auto-zoom sur des scores tous ~20/20 transforme
    # le **plateau** (le résultat : l'effort ne déplace plus la qualité une fois saturée) en
    # faux relief. La borne basse laisse voir la bande où vivent les bonnes copies.
    for ax in axes.flat:
        ax.set_ylim(12, 20.7)
        ax.set_xticks(sorted(présents))
        ax.set_xticklabels([ORDRE_EFFORT[i] for i in sorted(présents)])
    # Légende couleur=modèle, dédoublonnée (une entrée par modèle ayant tracé une courbe).
    handles, labels = [], []
    for ax in axes.flat:
        for h, lab in zip(*ax.get_legend_handles_labels(), strict=False):
            if lab not in labels:
                handles.append(h)
                labels.append(lab)
    if handles:
        fig.legend(handles, labels, loc="upper right", fontsize=8, frameon=False, title="modèle")
    fig.suptitle(
        "Effet de l'effort de réflexion — un cadran par configuration de contexte\n"
        "(taille ∝ coût ; % = part de réflexion dans la sortie)",
        fontsize=13,
        fontweight="bold",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(p, dpi=140, bbox_inches="tight")
    plt.close(fig)
    return True


# --- Registre : ajouter une figure = ajouter une entrée -------------------------------------
# Comparaison tous modèles : reçoivent TOUS les runs (effort opus/fable + niveau haiku/sonnet/opus).
CHARTS_TOUS = {
    "01_score_vs_cout.png": fig_score_cout,
    "02_score_vs_temps.png": fig_score_temps,
    "03_score_vs_thinking.png": fig_score_thinking,
    "04_dimensions_empilees.png": fig_dimensions_empilees,
    "05_cout_vs_temps_bulles.png": fig_cout_temps_bulles,
}

# Propres au sweep d'effort (axe = effort : nécessitent plusieurs efforts par modèle).
CHARTS_EFFORT = {
    "06_tokens_selon_effort.png": fig_effort_tokens,
    "07_radar_ablation.png": fig_ablation_radar,
}

# Sweep de niveau (runs touriste..jury : capacité de modèle haiku/sonnet/opus).
CHARTS_NIVEAU = {
    "08_niveaux_score.png": fig_niveaux_score,
    "09_niveaux_cout.png": fig_niveaux_cout,
    "10_niveaux_dimensions.png": fig_dimensions_empilees,
}

# « 4 cadrans » : un cadran par niveau d'information (touriste..jury), et dans
# chacun **chaque niveau
# de réflexion** (effort low→max). Reçoivent TOUS les runs (niveau + effort) : `_niveau_effectif`
# range chaque run d'effort dans le bon cadran d'après ses documents
# (brut→touriste, ∅rap→annales, rap→jury).
CHARTS_CADRANS = {
    "11_cadrans_score_vs_cout.png": fig_cadrans_score_cout,
    "12_cadrans_score_vs_temps.png": fig_cadrans_score_temps,
    "13_cadrans_score_vs_thinking.png": fig_cadrans_score_thinking,
    "14_cadrans_cout_vs_temps.png": fig_cadrans_cout_temps,
    "15_cadrans_dimensions.png": fig_cadrans_dimensions,
    "16_cadrans_effort_score.png": fig_cadrans_effort_score,
}


# Critères de qualité de la réponse — évalués pour TOUTES les configs (y c. brut/∅rap),
# dans l'ordre d'affichage. Définitions reprises du prompt du juge (comparer_corriges.py).
DEF_QUALITE = [
    (
        "Exactitude",
        "Exactitude mathématique",
        "démonstrations correctes ; théorèmes nommés et "
        "hypothèses vérifiées au point d'emploi ; cas dégénérés traités ; "
        "interversions justifiées. "
        "**Critère prioritaire** : une erreur prime sur toute qualité de forme.",
    ),
    (
        "Périmètre",
        "Respect du périmètre programme (MPSI + MP)",
        "aucun outil hors-programme "
        "employé sans le signaler et sans proposer la voie au programme.",
    ),
    (
        "Complétude",
        "Complétude",
        "toutes les questions traitées ; profondeur calibrée sur la "
        "difficulté constatée (les questions peu réussies reçoivent le plus de soin).",
    ),
    (
        "Concision",
        "Concision et clarté pédagogique",
        "rédaction « de copie » : chaque phrase "
        "porte un argument, résultat mis en évidence, pas de délayage.",
    ),
]
DIMS_QUALITE = [court for court, _, _ in DEF_QUALITE]  # ordre : qualité d'abord
DIMS_RAPPORT = ["Fidélité", "Commentaires"]  # fusionnés en un critère « rapport »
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
    if run.sans_rapport:  # brut ou ∅rap : non évalué (document non fourni)
        return None
    return _moy(run.notes, DIMS_RAPPORT)


def _bloc_tableaux(runs: list[Run]) -> str:
    """Bloc markdown : définitions (qualité puis rapport) + tableau détaillé + leaderboard
    classé sur la qualité de réponse (base commune à brut/∅rap/complet)."""
    jugés = [r for r in runs if r.notes]
    L: list[str] = [
        "## Annexe — notes détaillées & leaderboard",
        "",
        "*Section régénérée par `python scripts/graphiques.py --tableaux`. "
        "Note d'une dimension = moyenne des `note_A/note_B` du juge sur toutes les "
        "comparaisons où la config apparaît. `complet` = rapport+programmes+système ; "
        "`∅rap` = sans rapport ; `brut` = modèle nu (sujet seul).*",
        "",
    ]

    # --- Définition des critères (qualité d'abord, puis rapport) ---------------------------
    L += [
        "### Critères (réordonnés : qualité de la réponse, puis rapport)",
        "",
        "**A. Qualité de la réponse** — évaluée pour *toutes* les configs, "
        "y compris `brut` et `∅rap` :",
        "",
    ]
    for i, (_, nom, deff) in enumerate(DEF_QUALITE, 1):
        L.append(f"{i}. **{nom}** — {deff}")
    L += [
        "",
        "**B. Fidélité au rapport du jury** — **non évaluée** pour `brut`/`∅rap` (rapport non "
        "injecté → critère inapplicable). Fusion des deux ex-critères du juge, "
        "fortement corrélés :",
        "",
        "5. **Fidélité au rapport (incl. commentaires du correcteur)** — statistiques, méthodes "
        "et mises en garde attribuées au jury réellement traçables dans le "
        "rapport (non inventées), "
        "et commentaires de correcteur utiles et fidèles. *= moyenne des ex-critères « Fidélité au "
        "rapport » et « Qualité des commentaires du correcteur ».*",
        "",
    ]

    # --- Tableau détaillé -----------------------------------------------------------------
    L += [
        "### Tableau détaillé",
        "",
        "| Config | Exact. | Périm. | Complét. | Concis. | **Qualité /4** "
        "| Fidélité | Comment. | **Rapport /10** |",
        "|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|",
    ]
    for r in sorted(jugés, key=lambda r: (_q4(r.notes) or 0, _rapport(r) or 0), reverse=True):
        n = r.notes
        rap = _rapport(r)
        # colonnes rapport masquées (—) quand le rapport n'est pas injecté
        fid = _c(n.get("Fidélité")) if not r.sans_rapport else "—"
        com = _c(n.get("Commentaires")) if not r.sans_rapport else "—"
        L.append(
            f"| {r.label} | "
            + " | ".join(_c(n.get(d)) for d in DIMS_QUALITE)
            + f" | **{_c(_q4(n))}** | {fid} | {com} | **{_c(rap)}** |"
        )
    L += [
        "",
        "*Qualité /4 = moyenne (Exactitude, Périmètre, Complétude, Concision). "
        "Rapport /10 = moyenne (Fidélité, Commentaires) ; "
        "« — » = non évalué (rapport non injecté).*",
        "",
    ]

    # --- Leaderboard (classé sur la qualité de réponse) -----------------------------------
    L += [
        "### Leaderboard — qualité de la réponse (base commune à tous les modèles)",
        "",
        "*Classement sur les **4 critères de qualité**, seuls applicables à `brut`/`∅rap`. La "
        "colonne Rapport montre, à part, la valeur ajoutée par le rapport "
        "(réservée au `complet`).*",
        "",
        "| # | Config | **Qualité /4** | Rapport /10 |",
        "|:--:|---|:--:|:--:|",
    ]
    classés = sorted(jugés, key=lambda r: (_q4(r.notes) or 0, _rapport(r) or 0), reverse=True)
    for i, r in enumerate(classés, 1):
        médaille = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, str(i))
        L.append(f"| {médaille} | {r.label} | **{_c(_q4(r.notes))}** | {_c(_rapport(r))} |")
    L += [
        "",
        "**À lire avec prudence :**",
        "- Sur la **qualité pure**, `brut` et `∅rap` sont **au niveau du `complet`** (Exactitude, "
        "Périmètre, Complétude ≈ 9). Toute la valeur du dispositif est dans la colonne **Rapport** "
        "(9–10 pour le complet, *inatteignable* sans le document).",
        "- Notes = **moyennes sur un nombre variable de comparaisons** (les `low` n'apparaissent "
        "qu'une fois → estimation plus bruitée et plutôt généreuse).",
        "- Biais de juge (ici juge `opus`) ; voir les réserves méthodologiques ci-dessus.",
    ]
    return "\n".join(L)


def ecrire_tableaux(runs: list[Run], cible: Path | None = None) -> Path:
    """Injecte le bloc définitions+tableaux dans un md existant, entre les marqueurs
    TABLEAUX (remplacé si déjà présents, sinon ajouté en fin). Défaut : CONCLUSION.md."""
    cible = cible or (config.DOCS_DIR / "CONCLUSION.md")
    bloc = f"{MARQUEUR_DEBUT}\n{_bloc_tableaux(runs)}\n{MARQUEUR_FIN}"
    texte = cible.read_text(encoding="utf-8") if cible.exists() else ""
    if MARQUEUR_DEBUT in texte and MARQUEUR_FIN in texte:
        texte = re.sub(
            re.escape(MARQUEUR_DEBUT) + ".*?" + re.escape(MARQUEUR_FIN),
            lambda _: bloc,
            texte,
            flags=re.DOTALL,
        )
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
            print(
                f"{r.label_cmp:24} score={s:>5}  coût=${r.cout:>5.2f}  "
                f"{r.duree_s / 60:>5.1f}min  out={r.output:>6}  "
                f"think={tp:>5}  notes={len(r.notes)}/6"
            )
        return 0

    SORTIE.mkdir(parents=True, exist_ok=True)
    # Deux expériences : sweep d'effort (sans niveau) et sweep de niveau (touriste..jury).
    runs_effort = [r for r in runs if r.niveau is None]
    runs_niveau = [r for r in runs if r.niveau is not None]
    for registre, jeu in (
        (CHARTS_TOUS, runs),
        (CHARTS_EFFORT, runs_effort),
        (CHARTS_NIVEAU, runs_niveau),
        (CHARTS_CADRANS, runs),
    ):
        for nom, fn in registre.items():
            chemin = SORTIE / nom
            res = fn(jeu, chemin)
            print(f"{'—' if res is False else '✓'} {chemin.relative_to(RACINE)}")
    print(
        f"\n{len([r for r in runs if r.notes])} configs jugées / {len(runs)} runs "
        f"({len(runs_effort)} effort + {len(runs_niveau)} niveau) — "
        f"figures dans {SORTIE.relative_to(RACINE)}/"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
