"""Benchmark de **capacité** : exactitude sur des problèmes à réponse fermée, correction
déterministe (façon Humanity's Last Exam), à l'opposé du juge-LLM de `comparer`/`evaluer`.

Principe :
1. chaque problème du jeu porte une **vérité-terrain** (`reponse`) et un `type` de grading
   (`numeric`/`expr`/`exact`/`choix`, cf. `grader.py`) ;
2. le modèle est interrogé **nu** (N0 : aucun prompt système, énoncé seul) et doit conclure
   par `\\boxed{...}` ;
3. la réponse extraite est confrontée à la vérité-terrain par une **fonction pure** — score
   reproductible, sans biais de juge ni d'effort.

Le format de jeu est un JSONL ; une ligne =
  {"id", "type", "enonce", "reponse", "tolerance"?, "points"?, "domaine"?, "source"?}

Sorties sous `data/generated/capacity/<jeu>/` :
  copies/<config>/<id>.txt   — la copie brute du modèle (rejouable hors-ligne)
  resultats.json             — score par config + détail par question
  RAPPORT_CAPACITE.md        — leaderboard + tableau par question

Usage :
  bellecopie capacite --jeu data/sources/capacity/echantillon.jsonl --provider opus --effort low
  bellecopie capacite --jeu …/echantillon.jsonl --plan        # liste sans exécuter
  bellecopie capacite --jeu …/echantillon.jsonl --regrade     # re-corrige les copies (zéro API)
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from .. import config
from . import grader

# Consigne « nue » (N0) : pas de prompt système, énoncé seul, format de réponse imposé.
_CONSIGNE = (
    "Résous le problème de mathématiques suivant. Tu peux raisonner librement, mais tu "
    "DOIS terminer par la réponse finale, seule, entre \\boxed{{...}} (et rien d'autre dans "
    "la boîte).\n\n<probleme>\n{enonce}\n</probleme>"
)


@dataclass
class Probleme:
    id: str
    type: str
    enonce: str
    reponse: str
    tolerance: float = 1e-6
    points: float = 1.0
    domaine: str = ""
    source: str = ""


def charger_jeu(chemin: Path) -> list[Probleme]:
    """Charge un JSONL de problèmes en validant les champs et types obligatoires."""
    problemes: list[Probleme] = []
    vus: set[str] = set()
    for n, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), start=1):
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#"):
            continue
        try:
            d = json.loads(ligne)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{chemin}:{n} JSON invalide : {exc}") from exc
        for champ in ("id", "type", "enonce", "reponse"):
            if champ not in d:
                raise ValueError(f"{chemin}:{n} champ obligatoire manquant : {champ!r}")
        if d["type"] not in grader.TYPES:
            raise ValueError(f"{chemin}:{n} type inconnu : {d['type']!r}")
        if d["id"] in vus:
            raise ValueError(f"{chemin}:{n} id en double : {d['id']!r}")
        vus.add(d["id"])
        problemes.append(
            Probleme(
                id=str(d["id"]),
                type=d["type"],
                enonce=d["enonce"],
                reponse=str(d["reponse"]),
                tolerance=float(d.get("tolerance", 1e-6)),
                points=float(d.get("points", 1.0)),
                domaine=d.get("domaine", ""),
                source=d.get("source", ""),
            )
        )
    if not problemes:
        raise ValueError(f"{chemin} : aucun problème chargé.")
    return problemes


def _config_label(provider: str, effort: str) -> str:
    return f"{provider}_{effort}"


def _copies_dir(base: Path, label: str) -> Path:
    return base / "copies" / label


# --- Résolution (appel modèle, N0 nu) ------------------------------------------------------


def resoudre(prob: Probleme, provider, effort: str, max_tokens: int) -> tuple[str, dict]:
    """Interroge le modèle nu (pas de système) sur un problème ; renvoie (copie, méta)."""
    res = provider.generate(
        system="",
        instructions=_CONSIGNE.format(enonce=prob.enonce),
        documents=[],
        max_tokens=max_tokens,
        effort=effort,
        output_schema=None,
    )
    return res.text, res.meta


def lancer_config(
    problemes: list[Probleme],
    base: Path,
    provider_name: str,
    effort: str,
    max_tokens: int,
    limit: int | None,
) -> None:
    """Résout tout le jeu pour une config (provider × effort) et sauvegarde les copies brutes."""
    from ..llm import get_provider

    provider = get_provider(provider_name)
    label = _config_label(provider_name, effort)
    dossier = _copies_dir(base, label)
    dossier.mkdir(parents=True, exist_ok=True)
    sous = problemes[:limit] if limit else problemes
    print(f"=== {label} — {len(sous)} problèmes (modèle {provider.model}) ===", flush=True)
    for i, prob in enumerate(sous, start=1):
        print(f"  ▶ [{i}/{len(sous)}] {prob.id} ({prob.type})", flush=True)
        copie, meta = resoudre(prob, provider, effort, max_tokens)
        (dossier / f"{prob.id}.txt").write_text(copie, encoding="utf-8")
        (dossier / f"{prob.id}.meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
        )


# --- Correction (déterministe, hors-ligne) -------------------------------------------------


def corriger_config(problemes: list[Probleme], base: Path, label: str) -> dict | None:
    """Corrige les copies déjà produites pour une config ; None si rien n'a été produit."""
    dossier = _copies_dir(base, label)
    if not dossier.exists():
        return None
    par_question = []
    cout = 0.0
    for prob in problemes:
        f = dossier / f"{prob.id}.txt"
        if not f.exists():
            continue
        copie = f.read_text(encoding="utf-8")
        corr = grader.corriger_copie(prob.type, copie, prob.reponse, prob.tolerance)
        meta_f = dossier / f"{prob.id}.meta.json"
        if meta_f.exists():
            cout += json.loads(meta_f.read_text(encoding="utf-8")).get("cout_usd", 0.0) or 0.0
        par_question.append(
            {
                "id": prob.id,
                "type": prob.type,
                "domaine": prob.domaine,
                "attendu": prob.reponse,
                "extrait": corr.extrait,
                "correct": corr.correct,
                "points": prob.points,
                "motif": corr.motif,
            }
        )
    if not par_question:
        return None
    obtenus = sum(q["points"] for q in par_question if q["correct"])
    total = sum(q["points"] for q in par_question)
    return {
        "config": label,
        "n": len(par_question),
        "corrects": sum(1 for q in par_question if q["correct"]),
        "points_obtenus": round(obtenus, 2),
        "points_total": round(total, 2),
        "score": round(100 * obtenus / total, 1) if total else 0.0,
        "cout_usd": round(cout, 4),
        "questions": par_question,
    }


def _accuracy_par_type(questions: list[dict]) -> dict[str, str]:
    agg: dict[str, list[int]] = defaultdict(list)
    for q in questions:
        agg[q["type"]].append(1 if q["correct"] else 0)
    return {t: f"{sum(v)}/{len(v)}" for t, v in sorted(agg.items())}


# --- Rapport -------------------------------------------------------------------------------


def ecrire_rapport(base: Path, jeu: Path, resultats: list[dict]) -> Path:
    base.mkdir(parents=True, exist_ok=True)
    resultats = sorted(resultats, key=lambda r: r["score"], reverse=True)
    L = [
        f"# Benchmark de capacité — `{jeu.name}`",
        "",
        "*Correction **déterministe** (réponses fermées, vérité-terrain) — aucun juge-LLM. "
        "Modèles interrogés **nus** (N0 : énoncé seul, sans programme ni rapport).*",
        "",
        "## Leaderboard",
        "",
        "| # | config | score | corrects | points | coût |",
        "|:--:|---|:--:|:--:|:--:|--:|",
    ]
    medaille = {0: "🥇", 1: "🥈", 2: "🥉"}
    for i, r in enumerate(resultats):
        L.append(
            f"| {medaille.get(i, str(i + 1))} | {r['config']} | **{r['score']}%** "
            f"| {r['corrects']}/{r['n']} | {r['points_obtenus']}/{r['points_total']} "
            f"| ${r['cout_usd']} |"
        )

    L += [
        "",
        "## Exactitude par type de réponse",
        "",
        "| config | " + " | ".join(grader.TYPES) + " |",
        "|---|" + "|".join([":--:"] * len(grader.TYPES)) + "|",
    ]
    for r in resultats:
        pt = _accuracy_par_type(r["questions"])
        L.append(f"| {r['config']} | " + " | ".join(pt.get(t, "—") for t in grader.TYPES) + " |")

    for r in resultats:
        L += [
            "",
            f"## Détail — {r['config']}",
            "",
            "| id | type | attendu | extrait | ✓ | motif |",
            "|---|---|---|---|:--:|---|",
        ]
        for q in r["questions"]:
            coche = "✅" if q["correct"] else "❌"
            extrait = (q["extrait"] or "—").replace("|", "\\|")
            attendu = q["attendu"].replace("|", "\\|")
            L.append(
                f"| {q['id']} | {q['type']} | {attendu} | {extrait} | {coche} | {q['motif']} |"
            )

    L += [
        "",
        "---",
        "",
        "*Grader : `src/bellecopie/benchmark/grader.py` (fonctions pures, testées). "
        "Limites : (1) extraction stricte sur `\\boxed{}` — une réponse non balisée compte "
        "comme absente ; (2) `expr`/`numeric` dépendent du parsing sympy (sous-ensemble "
        "LaTeX) ; (3) jeu d'exemple réduit — élargir avant toute conclusion.*",
        "",
    ]
    chemin = base / "RAPPORT_CAPACITE.md"
    chemin.write_text("\n".join(L), encoding="utf-8")
    (base / "resultats.json").write_text(
        json.dumps({"jeu": str(jeu), "resultats": resultats}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return chemin


# --- Point d'entrée ------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="bellecopie capacite",
        description="Benchmark de capacité à réponse fermée, correction déterministe (N0 nu).",
    )
    p.add_argument("--jeu", type=Path, required=True, help="JSONL de problèmes (cf. format)")
    p.add_argument(
        "--provider",
        action="append",
        default=[],
        dest="providers",
        choices=["opus", "opus-fast", "fable"],
        help="modèle à évaluer (répétable ; défaut : opus)",
    )
    p.add_argument(
        "--effort",
        action="append",
        default=[],
        dest="efforts",
        choices=["low", "medium", "high", "xhigh", "max"],
        help="effort à balayer (répétable ; défaut : low)",
    )
    p.add_argument("--max-tokens", type=int, default=16000)
    p.add_argument("--limit", type=int, default=None, help="ne traiter que les N premiers")
    p.add_argument("--plan", action="store_true", help="affiche le plan sans rien exécuter")
    p.add_argument(
        "--regrade",
        action="store_true",
        help="re-corrige les copies déjà produites (aucun appel API)",
    )
    args = p.parse_args(argv)

    if not args.jeu.exists():
        p.error(f"Jeu introuvable : {args.jeu}")
    providers = args.providers or ["opus"]
    efforts = args.efforts or ["low"]
    problemes = charger_jeu(args.jeu)
    base = config.CAPACITY_RESULTS_DIR / args.jeu.stem
    configs = [(pr, ef) for pr in providers for ef in efforts]

    if args.plan:
        n = len(problemes if not args.limit else problemes[: args.limit])
        print(
            f"PLAN — jeu {args.jeu.name} : {len(problemes)} problèmes, "
            f"{len(configs)} config(s) × {n} = {len(configs) * n} appels modèle\n"
        )
        for pr, ef in configs:
            print(f"  {pr:9} effort={ef}")
        print("\nProblèmes :")
        for prob in problemes:
            print(f"  {prob.id:8} [{prob.type:7}] {prob.enonce[:60]!r}")
        return 0

    if args.regrade:
        resultats = [
            r
            for pr, ef in configs
            if (r := corriger_config(problemes, base, _config_label(pr, ef)))
        ]
        if not resultats:
            print("Aucune copie à re-corriger (lance d'abord sans --regrade).", file=sys.stderr)
            return 1
        print(ecrire_rapport(base, args.jeu, resultats))
        return 0

    config.require_env("ANTHROPIC_API_KEY")
    for pr, ef in configs:
        lancer_config(problemes, base, pr, ef, args.max_tokens, args.limit)
    resultats = [
        r for pr, ef in configs if (r := corriger_config(problemes, base, _config_label(pr, ef)))
    ]
    chemin = ecrire_rapport(base, args.jeu, resultats)
    print(f"\n✅ Benchmark terminé — rapport : {chemin}", flush=True)
    for r in sorted(resultats, key=lambda x: x["score"], reverse=True):
        print(f"   {r['config']:16} {r['score']:5}%  ({r['corrects']}/{r['n']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
