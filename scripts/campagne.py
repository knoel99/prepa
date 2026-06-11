"""Orchestrateur de la campagne de test : effort × documents × modèle, puis rapport.

Matrice générée (10 corrigés) :
  - {opus, fable} × {low, medium, high, xhigh}  avec documents complets
  - {opus, fable} × {xhigh}                       SANS rapport (ablation)

Comparaisons (14, via scripts/comparer_corriges.py, juge toujours docs complets) :
  - plateau d'effort intra-modèle : {low, medium, high} vs xhigh           (juge opus)
  - ablation à xhigh : avec rapport vs sans rapport                        (juge opus)
  - face-à-face inter-modèles à effort égal : {medium, high, xhigh}        (double juge)

Tout ce qui est indépendant tourne EN PARALLÈLE (vagues bornées par MAXPAR pour ne pas
saturer les rate limits ; le SDK retente les 429 tout seul). Les générations utilisent
--suffixe → noms de sortie disjoints, donc parallélisables sans collision. Barrière entre
la phase génération et la phase comparaison (les comparaisons lisent les corrigés produits).

Sortie : comparaisons/RAPPORT_CAMPAGNE.md (tableau de bord + verdicts) et campagne.json.

Usage :
  python scripts/campagne.py            # lance la campagne
  python scripts/campagne.py --plan     # affiche la matrice sans rien exécuter
  python scripts/campagne.py --rapport-seul   # ré-agrège depuis les fichiers déjà produits
"""

from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from prepa import config

PY = sys.executable
SLUG = "x-ens_mp_maths-a_2022"
CD = config.CORRIGES_DIR
COMP = config.ROOT / "comparaisons"

SUJET = "rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf"
RAP = "rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf"
P1 = "programmes/programme_mpsi_maths.md"
P2 = "programmes/programme_mp_maths.md"
META = ["--concours", "X-ENS", "--filiere", "MP", "--matiere", "Maths A", "--annee", "2022"]
DOCS = ["--sujet", SUJET, "--rapport", RAP, "--programme", P1, "--programme", P2]
DOCS_NORAP = ["--sujet", SUJET, "--programme", P1, "--programme", P2]

MODELES = ("opus", "fable")
EFFORTS = ("low", "medium", "high", "xhigh")
MAXPAR_GEN = 5      # générations concurrentes (lourdes) — bornées pour les rate limits
MAXPAR_CMP = 6      # comparaisons concurrentes


# --- Spécifications -----------------------------------------------------------------------

def _suffixe(effort: str, sans_rapport: bool) -> str:
    return f"_{effort}-sansrapport" if sans_rapport else f"_{effort}"


def _corrige(modele: str, effort: str, sans_rapport: bool = False) -> Path:
    return CD / f"corrige_{SLUG}_{modele}{_suffixe(effort, sans_rapport)}.md"


def generations() -> list[dict]:
    g = []
    for modele in MODELES:
        for effort in EFFORTS:
            g.append({"modele": modele, "effort": effort, "sans_rapport": False})
        g.append({"modele": modele, "effort": "xhigh", "sans_rapport": True})
    return g


def comparaisons() -> list[dict]:
    c = []
    # plateau d'effort intra-modèle (vs xhigh)
    for modele in MODELES:
        for effort in ("low", "medium", "high"):
            c.append({"type": "plateau", "juge": "opus",
                      "A": (f"{modele}-{effort}", _corrige(modele, effort)),
                      "B": (f"{modele}-xhigh", _corrige(modele, "xhigh"))})
    # ablation à xhigh
    for modele in MODELES:
        c.append({"type": "ablation", "juge": "opus",
                  "A": (f"{modele}-xhigh", _corrige(modele, "xhigh")),
                  "B": (f"{modele}-xhigh-sansrap", _corrige(modele, "xhigh", True))})
    # face-à-face inter-modèles à effort égal, double juge
    for effort in ("medium", "high", "xhigh"):
        for juge in ("opus", "fable"):
            c.append({"type": "croise", "juge": juge,
                      "A": (f"opus-{effort}", _corrige("opus", effort)),
                      "B": (f"fable-{effort}", _corrige("fable", effort))})
    return c


# --- Exécution ----------------------------------------------------------------------------

def _run(cmd: list[str], etiquette: str) -> dict:
    print(f"  ▶ {etiquette}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok = r.returncode == 0
    if not ok:
        print(f"  ✖ {etiquette} (code {r.returncode})\n{r.stderr[-800:]}", flush=True)
    else:
        # dernière ligne utile du log (coût/stop/gagnant)
        tail = [l for l in r.stderr.replace("\r", "\n").splitlines() if l.strip()][-1:]
        print(f"  ✓ {etiquette}  {tail[0] if tail else ''}", flush=True)
    return {"ok": ok, "etiquette": etiquette}


def lancer_generation(spec: dict) -> dict:
    docs = DOCS_NORAP if spec["sans_rapport"] else DOCS
    suf = _suffixe(spec["effort"], spec["sans_rapport"])
    etq = f"gen {spec['modele']}{suf}"
    cmd = [PY, "-m", "prepa.cli", *docs, *META, "--provider", spec["modele"],
           "--effort", spec["effort"], "--max-tokens", "128000", "--suffixe", suf]
    return _run(cmd, etq)


def lancer_comparaison(spec: dict) -> dict:
    (la, fa), (lb, fb) = spec["A"], spec["B"]
    etq = f"cmp [{spec['type']}] {la} vs {lb} (juge {spec['juge']})"
    if not fa.exists() or not fb.exists():
        print(f"  ✖ {etq} — corrigé manquant, sauté", flush=True)
        return {"ok": False, "etiquette": etq}
    cmd = [PY, "scripts/comparer_corriges.py", *DOCS, *META,
           "--corrige", f"{la}={fa}", "--corrige", f"{lb}={fb}",
           "--juge", spec["juge"], "--effort", "high"]
    return _run(cmd, etq)


def _parallele(fn, items: list[dict], maxpar: int) -> None:
    with ThreadPoolExecutor(max_workers=maxpar) as ex:
        futs = [ex.submit(fn, it) for it in items]
        for f in as_completed(futs):
            f.result()


# --- Agrégation ---------------------------------------------------------------------------

def _compter_visibles(modele: str, *paths: Path) -> int | None:
    """Tokens du texte visible (analyse+corrigé) avec le tokenizer du modèle."""
    try:
        import anthropic
        txt = "\n".join(p.read_text(encoding="utf-8") for p in paths if p.exists())
        if not txt:
            return None
        m = "claude-fable-5" if modele == "fable" else config.ANTHROPIC_MODEL
        return anthropic.Anthropic().messages.count_tokens(
            model=m, messages=[{"role": "user", "content": txt}]).input_tokens
    except Exception:
        return None


def agreger() -> dict:
    runs = []
    for spec in generations():
        modele, effort, sr = spec["modele"], spec["effort"], spec["sans_rapport"]
        suf = _suffixe(effort, sr)
        meta_p = CD / f"corrige_{SLUG}_{modele}{suf}.meta.json"
        if not meta_p.exists():
            runs.append({**spec, "statut": "manquant"})
            continue
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        out = meta.get("usage", {}).get("output", 0)
        vis = _compter_visibles(modele, CD / f"analyse_{SLUG}_{modele}{suf}.md",
                                CD / f"corrige_{SLUG}_{modele}{suf}.md")
        think_pct = round(100 * (out - vis) / out, 1) if (vis and out) else None
        runs.append({
            "modele": modele, "effort": effort, "sans_rapport": sr, "statut": "ok",
            "thinking_pct": think_pct, "output": out,
            "cout": meta.get("cout_usd"), "duree": meta.get("duree_hms"),
            "parties": meta.get("parties"), "stop": meta.get("stop_reason"),
            "questions": meta.get("questions", {}),
        })

    # Verdicts : scores par étiquette + détail par comparaison
    # Fiabilité : on agrège les NOTES PAR DIMENSION (cohérentes sur /10), pas le score de
    # synthèse (échelle instable d'une comparaison à l'autre). La qualité d'une config = la
    # moyenne de toutes ses notes de dimension, sur toutes les comparaisons où elle apparaît.
    notes: dict[str, list[int]] = {}
    verdicts = []
    cout_juges = 0.0
    for jf in sorted(COMP.glob(f"comparaison_{SLUG}_*.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        v, mp = d["verdict"], d["meta"]["anonymisation"]
        dims = v["dimensions"]
        for dim in dims:
            notes.setdefault(mp["A"], []).append(dim["note_A"])
            notes.setdefault(mp["B"], []).append(dim["note_B"])
        dmA = round(sum(x["note_A"] for x in dims) / len(dims), 1)
        dmB = round(sum(x["note_B"] for x in dims) / len(dims), 1)
        ma, mb = mp["A"].split("-")[0], mp["B"].split("-")[0]
        typ = ("croisé" if ma != mb
               else "ablation" if ("sansrap" in mp["A"] or "sansrap" in mp["B"])
               else "plateau")
        juge_nom = "fable" if "fable" in d["meta"].get("juge", "") else "opus"
        u = d["meta"].get("usage", {})
        pin, pout = (10.0, 50.0) if juge_nom == "fable" else (5.0, 25.0)
        cout_juges += (u.get("input", 0) * pin + u.get("output", 0) * pout) / 1e6
        verdicts.append({
            "type": typ, "juge": juge_nom, "A": mp["A"], "B": mp["B"],
            "gagnant": mp.get(v["synthese"]["gagnant_global"], v["synthese"]["gagnant_global"]),
            "moy_A": dmA, "moy_B": dmB,
            "erreurs": len(v.get("erreurs_critiques", [])),
            "resume": v["synthese"].get("resume", ""),
        })
    qualite = {k: round(sum(x) / len(x), 1) for k, x in notes.items()}
    cout_gen = sum(r["cout"] for r in runs if r.get("cout"))
    return {"runs": runs, "verdicts": verdicts, "qualite": qualite,
            "cout_generation": round(cout_gen, 2), "cout_juges": round(cout_juges, 2),
            "cout_total": round(cout_gen + cout_juges, 2)}


def ecrire_rapport(agg: dict) -> Path:
    COMP.mkdir(parents=True, exist_ok=True)
    q = agg["qualite"]
    L = ["# Rapport de campagne — X-ENS Maths A MP 2022", "",
         f"*Coût total ≈ **${agg['cout_total']}** (génération ${agg['cout_generation']} "
         f"+ juges ${agg['cout_juges']}).*", "",
         "## Tableau de bord (générations)", "",
         "| modèle | docs | effort | thinking % | sortie (tok) | parties | stop | Q | coût | durée | qualité /10 |",
         "|---|---|---|:--:|--:|:--:|---|:--:|--:|--:|:--:|"]
    for r in agg["runs"]:
        if r["statut"] != "ok":
            L.append(f"| {r['modele']} | {'sans rapport' if r['sans_rapport'] else 'complets'} "
                     f"| {r['effort']} | — | — | — | **manquant** | — | — | — | — |")
            continue
        etq = f"{r['modele']}-{r['effort']}" + ("-sansrap" if r["sans_rapport"] else "")
        qa = q.get(etq, "—")
        qq = r["questions"]
        L.append(f"| {r['modele']} | {'sans rapport' if r['sans_rapport'] else 'complets'} "
                 f"| {r['effort']} | {r['thinking_pct'] if r['thinking_pct'] is not None else '—'} "
                 f"| {r['output']} | {r.get('parties','—')} | {r['stop']} "
                 f"| {qq.get('repondues','?')}/{qq.get('total','?')} "
                 f"| ${r['cout']} | {r['duree']} | {qa} |")

    L += ["", "## Verdicts des comparaisons", "",
          "*Notes = moyenne des 6 dimensions /10 (fiables) ; le « gagnant » est le verdict "
          "global du juge. err. crit. = nb d'erreurs mathématiques critiques relevées.*", "",
          "| type | juge | A | B | gagnant | moy A /10 | moy B /10 | err. crit. |",
          "|---|---|---|---|---|:--:|:--:|:--:|"]
    for v in agg["verdicts"]:
        L.append(f"| {v['type']} | {v['juge']} | {v['A']} | {v['B']} | **{v['gagnant']}** "
                 f"| {v['moy_A']} | {v['moy_B']} | {v['erreurs']} |")

    L += ["", "## Synthèses (résumés du juge)", ""]
    for v in agg["verdicts"]:
        L.append(f"- **{v['A']} vs {v['B']}** (juge {v['juge']}) — "
                 f"gagnant {v['gagnant']} : {v['resume']}")
    L += ["", "---", "*Données brutes : `corriges/corrige_*_<tag>.meta.json` et "
          "`comparaisons/comparaison_*_juge-*.json`. Conclusion interprétée à rédiger à la "
          "lecture de ce tableau.*", ""]

    p = COMP / "RAPPORT_CAMPAGNE.md"
    p.write_text("\n".join(L), encoding="utf-8")
    (COMP / "campagne.json").write_text(json.dumps(agg, ensure_ascii=False, indent=2),
                                        encoding="utf-8")
    return p


# --- Point d'entrée -----------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    gens, cmps = generations(), comparaisons()

    if "--plan" in argv:
        print(f"PLAN — {len(gens)} générations, {len(cmps)} comparaisons\n")
        print("Générations :")
        for g in gens:
            print(f"  {g['modele']:6} effort={g['effort']:6} "
                  f"docs={'sans rapport' if g['sans_rapport'] else 'complets'}")
        print("\nComparaisons :")
        for c in cmps:
            print(f"  [{c['type']:8}] {c['A'][0]:22} vs {c['B'][0]:22} juge={c['juge']}")
        return 0

    if "--rapport-seul" in argv:
        print(ecrire_rapport(agreger()))
        return 0

    config.require_env("ANTHROPIC_API_KEY")
    print(f"=== PHASE 1 : {len(gens)} générations (≤{MAXPAR_GEN} en parallèle) ===", flush=True)
    _parallele(lancer_generation, gens, MAXPAR_GEN)
    print(f"\n=== PHASE 2 : {len(cmps)} comparaisons (≤{MAXPAR_CMP} en parallèle) ===", flush=True)
    _parallele(lancer_comparaison, cmps, MAXPAR_CMP)
    print("\n=== PHASE 3 : agrégation ===", flush=True)
    p = ecrire_rapport(agreger())
    print(f"\n✅ Campagne terminée — rapport : {p}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
