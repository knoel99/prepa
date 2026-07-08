"""Campagne de benchmark : matrice modèle × niveau de connaissance × effort.

Pour une épreuve cible, génère une copie IA par configuration (via `bellecopie copie
--niveau`), puis compare les niveaux entre eux (juge anonymisé) et agrège un rapport.

Les générations indépendantes tournent en parallèle (vagues bornées par MAXPAR ; le SDK
retente les 429). Barrière entre génération et comparaison (les comparaisons lisent les
copies produites).

Usage :
  python -m bellecopie.benchmark.campaign          # lance la campagne (défaut : X-ENS Maths A 2022)
  python -m bellecopie.benchmark.campaign --plan     # affiche la matrice sans rien exécuter
  python -m bellecopie.benchmark.campaign --rapport-seul   # ré-agrège depuis les fichiers produits
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .. import config, corpus
from .levels import LEVELS

PY = sys.executable

# Épreuve cible par défaut (modifiable en CLI).
CONCOURS, FILIERE, MATIERE, ANNEE = "X-ENS", "MP", "Maths A", 2022

# Fable écarté : son API de génération n'est plus disponible (cf. docs/BILAN.md) —
# les campagnes par défaut comparent Opus et Sonnet, tous deux générables.
MODELES = ("opus", "sonnet")
EFFORTS_DEFAUT = ("medium", "high")
MAXPAR_GEN = 5
MAXPAR_CMP = 6


def _slug() -> str:
    return corpus.slug(CONCOURS, FILIERE, MATIERE, ANNEE)


def _suffixe(niveau: str, effort: str) -> str:
    return f"_{niveau}_{effort}"


def _copie(modele: str, niveau: str, effort: str) -> Path:
    return config.COPIES_DIR / f"copie_{_slug()}_{modele}{_suffixe(niveau, effort)}.md"


def generations(efforts) -> list[dict]:
    return [
        {"modele": m, "niveau": n, "effort": e} for m in MODELES for n in LEVELS for e in efforts
    ]


def comparaisons(efforts) -> list[dict]:
    """Par modèle : chaque niveau < jury vs jury (gain de préparation) ; à effort max."""
    eff = efforts[-1]
    c = []
    for m in MODELES:
        for n in LEVELS[:-1]:
            c.append(
                {
                    "type": "niveau",
                    "juge": "opus",
                    "effort_cmp": eff,
                    "A": (f"{m}-{n}", _copie(m, n, eff)),
                    "B": (f"{m}-jury", _copie(m, "jury", eff)),
                }
            )
    # croisé inter-modèles au niveau de préparation complet (jury).
    c.append(
        {
            "type": "croise",
            "juge": "opus",
            "effort_cmp": eff,
            "A": (f"{MODELES[0]}-jury", _copie(MODELES[0], "jury", eff)),
            "B": (f"{MODELES[1]}-jury", _copie(MODELES[1], "jury", eff)),
        }
    )
    return c


# --- Exécution -----------------------------------------------------------------------------


def _run(cmd: list[str], etiquette: str) -> dict:
    print(f"  ▶ {etiquette}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok = r.returncode == 0
    if not ok:
        print(f"  ✖ {etiquette} (code {r.returncode})\n{r.stderr[-800:]}", flush=True)
    else:
        tail = [line for line in r.stderr.replace("\r", "\n").splitlines() if line.strip()][-1:]
        print(f"  ✓ {etiquette}  {tail[0] if tail else ''}", flush=True)
    return {"ok": ok, "etiquette": etiquette}


def lancer_generation(spec: dict) -> dict:
    suf = _suffixe(spec["niveau"], spec["effort"])
    etq = f"gen {spec['modele']}{suf}"
    cmd = [
        PY,
        "-m",
        "bellecopie.cli",
        "copie",
        "--niveau",
        spec["niveau"],
        "--concours",
        CONCOURS,
        "--filiere",
        FILIERE,
        "--matiere",
        MATIERE,
        "--annee",
        str(ANNEE),
        "--provider",
        spec["modele"],
        "--effort",
        spec["effort"],
        "--max-tokens",
        "128000",
        "--suffixe",
        suf,
    ]
    return _run(cmd, etq)


def lancer_comparaison(spec: dict) -> dict:
    (la, fa), (lb, fb) = spec["A"], spec["B"]
    etq = f"cmp [{spec['type']}] {la} vs {lb} (juge {spec['juge']})"
    if not fa.exists() or not fb.exists():
        print(f"  ✖ {etq} — copie manquante, sautée", flush=True)
        return {"ok": False, "etiquette": etq}
    ce = corpus.chemins_epreuve(MATIERE, ANNEE)
    progs = corpus.programme_pour_annee(ANNEE, MATIERE, FILIERE)
    cmd = [
        PY,
        "-m",
        "bellecopie.cli",
        "comparer",
        "--sujet",
        str(ce.sujet),
        "--rapport",
        str(ce.rapport),
        *sum((["--programme", str(p)] for p in progs), []),
        "--concours",
        CONCOURS,
        "--filiere",
        FILIERE,
        "--matiere",
        MATIERE,
        "--annee",
        str(ANNEE),
        "--copie",
        f"{la}={fa}",
        "--copie",
        f"{lb}={fb}",
        "--juge",
        spec["juge"],
        "--effort",
        "high",
    ]
    return _run(cmd, etq)


def _parallele(fn, items: list[dict], maxpar: int) -> None:
    with ThreadPoolExecutor(max_workers=maxpar) as ex:
        futs = [ex.submit(fn, it) for it in items]
        for f in as_completed(futs):
            f.result()


# --- Agrégation ----------------------------------------------------------------------------


def agreger(efforts) -> dict:
    runs = []
    for spec in generations(efforts):
        suf = _suffixe(spec["niveau"], spec["effort"])
        meta_p = config.COPIES_DIR / f"copie_{_slug()}_{spec['modele']}{suf}.meta.json"
        if not meta_p.exists():
            runs.append({**spec, "statut": "manquant"})
            continue
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        runs.append(
            {
                "modele": spec["modele"],
                "niveau": spec["niveau"],
                "effort": spec["effort"],
                "statut": "ok",
                "output": meta.get("usage", {}).get("output", 0),
                "cout": meta.get("cout_usd"),
                "duree": meta.get("duree_hms"),
                "parties": meta.get("parties"),
                "stop": meta.get("stop_reason"),
                "questions": meta.get("questions", {}),
            }
        )

    notes: dict[str, list[int]] = {}
    verdicts = []
    for jf in sorted(config.EVALUATIONS_DIR.glob(f"comparaison_{_slug()}_*.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        v, mp = d["verdict"], d["meta"]["anonymisation"]
        dims = v["dimensions"]
        for dim in dims:
            notes.setdefault(mp["A"], []).append(dim["note_A"])
            notes.setdefault(mp["B"], []).append(dim["note_B"])
        dmA = round(sum(x["note_A"] for x in dims) / len(dims), 1)
        dmB = round(sum(x["note_B"] for x in dims) / len(dims), 1)
        verdicts.append(
            {
                "A": mp["A"],
                "B": mp["B"],
                "gagnant": mp.get(v["synthese"]["gagnant_global"], v["synthese"]["gagnant_global"]),
                "moy_A": dmA,
                "moy_B": dmB,
                "erreurs": len(v.get("erreurs_critiques", [])),
                "resume": v["synthese"].get("resume", ""),
            }
        )
    qualite = {k: round(sum(x) / len(x), 1) for k, x in notes.items()}
    cout_gen = sum(r["cout"] for r in runs if r.get("cout"))
    return {
        "runs": runs,
        "verdicts": verdicts,
        "qualite": qualite,
        "cout_generation": round(cout_gen, 2),
    }


def ecrire_rapport(agg: dict) -> Path:
    config.EVALUATIONS_DIR.mkdir(parents=True, exist_ok=True)
    q = agg["qualite"]
    L = [
        f"# Rapport de campagne — {CONCOURS} {MATIERE} {FILIERE} {ANNEE}",
        "",
        f"*Coût de génération ≈ **${agg['cout_generation']}**. "
        "Échelle de préparation : touriste (sujet seul) → jury (documentation complète).*",
        "",
        "## Tableau de bord (générations)",
        "",
        "| modèle | niveau | effort | sortie (tok) | parties | stop "
        "| Q | coût | durée | qualité /10 |",
        "|---|---|---|--:|:--:|---|:--:|--:|--:|:--:|",
    ]
    for r in agg["runs"]:
        if r["statut"] != "ok":
            L.append(
                f"| {r['modele']} | {r['niveau']} | {r['effort']} "
                f"| — | — | — | **manquant** | — | — | — |"
            )
            continue
        etq = f"{r['modele']}-{r['niveau']}"
        qa = q.get(etq, "—")
        qq = r["questions"]
        L.append(
            f"| {r['modele']} | {r['niveau']} | {r['effort']} | {r['output']} "
            f"| {r.get('parties', '—')} | {r['stop']} "
            f"| {qq.get('repondues', '?')}/{qq.get('total', '?')} "
            f"| ${r['cout']} | {r['duree']} | {qa} |"
        )

    L += [
        "",
        "## Verdicts des comparaisons",
        "",
        "*Notes = moyenne des 6 dimensions /10. « gagnant » = verdict global du juge.*",
        "",
        "| A | B | gagnant | moy A /10 | moy B /10 | err. crit. |",
        "|---|---|---|:--:|:--:|:--:|",
    ]
    for v in agg["verdicts"]:
        L.append(
            f"| {v['A']} | {v['B']} | **{v['gagnant']}** "
            f"| {v['moy_A']} | {v['moy_B']} | {v['erreurs']} |"
        )

    p = config.EVALUATIONS_DIR / "RAPPORT_CAMPAGNE.md"
    p.write_text("\n".join(L), encoding="utf-8")
    (config.EVALUATIONS_DIR / "campagne.json").write_text(
        json.dumps(agg, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return p


# --- Point d'entrée ------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="bellecopie campagne", description="Benchmark modèle × niveau × effort."
    )
    p.add_argument("--plan", action="store_true", help="affiche la matrice sans exécuter")
    p.add_argument(
        "--rapport-seul",
        action="store_true",
        help="ré-agrège le rapport depuis les fichiers déjà produits",
    )
    p.add_argument(
        "--effort",
        action="append",
        default=[],
        dest="efforts",
        help="effort à balayer (répétable ; défaut : medium puis high)",
    )
    args = p.parse_args(argv)
    efforts = tuple(args.efforts) if args.efforts else EFFORTS_DEFAUT

    gens, cmps = generations(efforts), comparaisons(efforts)

    if args.plan:
        print(f"PLAN — {len(gens)} générations, {len(cmps)} comparaisons\n")
        print("Générations :")
        for g in gens:
            print(f"  {g['modele']:6} niveau={g['niveau']:9} effort={g['effort']}")
        print("\nComparaisons :")
        for c in cmps:
            print(f"  [{c['type']:7}] {c['A'][0]:16} vs {c['B'][0]:16} juge={c['juge']}")
        return 0

    if args.rapport_seul:
        print(ecrire_rapport(agreger(efforts)))
        return 0

    config.require_env("ANTHROPIC_API_KEY")
    print(f"=== PHASE 1 : {len(gens)} générations (≤{MAXPAR_GEN} en parallèle) ===", flush=True)
    _parallele(lancer_generation, gens, MAXPAR_GEN)
    print(f"\n=== PHASE 2 : {len(cmps)} comparaisons (≤{MAXPAR_CMP} en parallèle) ===", flush=True)
    _parallele(lancer_comparaison, cmps, MAXPAR_CMP)
    print("\n=== PHASE 3 : agrégation ===", flush=True)
    chemin = ecrire_rapport(agreger(efforts))
    print(f"\n✅ Campagne terminée — rapport : {chemin}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
