"""Compare deux copies d'une même épreuve et juge la qualité des deux modèles.

Principes :
- les deux copies sont **anonymisées** (Copie A / Copie B) : le juge ignore quel
  modèle a produit laquelle, pour neutraliser tout biais de marque ;
- la sortie est **structurée** (json_schema via la couche llm) : notes par dimension,
  erreurs critiques, comparaison sur les questions discriminantes, verdict global ;
- on **désanonymise** ensuite (A/B → noms de modèles) dans un rapport Markdown + un JSON.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from .. import config
from ..corpus.index import slug as slug_epreuve
from ..generation import documents_programmes
from ..llm import Document, get_provider

# --- Prompt système du juge ----------------------------------------------------------------

_JUGE_BODY = r"""<contexte>
On te soumet DEUX copies concurrentes de la même épreuve — Copie A et Copie B — destinées
à être publiées telles quelles auprès d'élèves de classes préparatoires. Leur valeur repose
sur deux promesses : l'exactitude mathématique absolue et la fidélité au rapport du jury
fourni. Une erreur mathématique publiée ou une remarque de jury inventée détruit cette
confiance. Tu dois départager les deux copies de façon objective et argumentée, à l'aune
du sujet, du rapport du jury et des programmes officiels fournis. Tu IGNORES quel auteur a
produit A ou B : juge le contenu, pas la provenance.
</contexte>

<criteres>
Note chaque copie sur ces six dimensions, par un entier de 0 à 10 :
1. Exactitude mathématique — démonstrations correctes ; théorèmes nommés et hypothèses
   vérifiées au point d'emploi ; cas dégénérés traités (famille liée, dénominateur nul,
   borne non atteinte…) ; interversions (limite/somme, série, intégrale) justifiées. C'est
   le critère PRIORITAIRE : une seule erreur mathématique prime sur toute qualité de forme.
2. Fidélité au rapport du jury — les statistiques, méthodes attendues et mises en garde
   attribuées au jury sont réellement traçables dans le rapport fourni, et non inventées.
3. Respect du périmètre programme (MPSI + MP) — aucun outil hors-programme employé sans le
   signaler et sans proposer la voie au programme.
4. Complétude — toutes les questions traitées ; profondeur calibrée sur la difficulté
   constatée (les questions peu réussies reçoivent le plus de soin).
5. Concision et clarté pédagogique — rédaction « de copie » : chaque phrase porte un
   argument, résultat mis en évidence, pas de délayage.
6. Qualité des commentaires du correcteur — mises en garde utiles et fidèles au rapport.
</criteres>

<methode>
Compare les deux copies question par question, en concentrant l'analyse sur les questions
DISCRIMINANTES : celles que le rapport signale comme peu réussies, ou les plus techniques,
là où les deux copies peuvent diverger. Pour chaque erreur mathématique repérée, indique
la copie fautive (A ou B), la question, et la nature précise de l'erreur. Vérifie par
sondage que les affirmations attribuées au jury sont traçables dans le rapport. Sois
spécifique et cite les numéros de question. N'invente pas de défaut : si les deux copies
se valent sur un point, dis-le explicitement (gagnant « égalité »).
</methode>

<sortie>
Réponds UNIQUEMENT via le format JSON imposé par la requête (output_config), sans aucun
texte avant ni après. Notes entières de 0 à 10. Champ « gagnant » ∈ {A, B, égalité}.
</sortie>"""


def juge_system_prompt(concours: str, matiere: str, filiere: str) -> str:
    entete = (
        f"Tu es examinateur-correcteur au concours {concours}, épreuve de {matiere}, "
        f"filière {filiere}, chargé d'évaluer et de départager deux copies concurrentes "
        f"de la même épreuve.\n\n"
    )
    return entete + _JUGE_BODY


_TACHE = """<tache>
Évalue les deux copies ci-dessus (Copie A et Copie B) selon les critères et la méthode
du système, en t'appuyant sur le sujet, le rapport du jury et les programmes fournis. Produis
le verdict structuré : note de chaque dimension pour A et pour B, erreurs critiques repérées,
comparaison sur les questions discriminantes, puis synthèse globale avec un gagnant.
</tache>"""

# --- Schéma de sortie structurée -----------------------------------------------------------

_AB = {"type": "string", "enum": ["A", "B", "égalité"]}

COMPARAISON_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["dimensions", "erreurs_critiques", "questions_discriminantes", "synthese"],
    "properties": {
        "dimensions": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["nom", "note_A", "note_B", "gagnant", "justification"],
                "properties": {
                    "nom": {"type": "string"},
                    "note_A": {"type": "integer"},
                    "note_B": {"type": "integer"},
                    "gagnant": _AB,
                    "justification": {"type": "string"},
                },
            },
        },
        "erreurs_critiques": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["copie", "question", "description"],
                "properties": {
                    "copie": {"type": "string", "enum": ["A", "B"]},
                    "question": {"type": "string"},
                    "description": {"type": "string"},
                },
            },
        },
        "questions_discriminantes": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["question", "meilleur", "pourquoi"],
                "properties": {
                    "question": {"type": "string"},
                    "meilleur": _AB,
                    "pourquoi": {"type": "string"},
                },
            },
        },
        "synthese": {
            "type": "object",
            "additionalProperties": False,
            "required": ["gagnant_global", "score_A", "score_B", "resume"],
            "properties": {
                "gagnant_global": _AB,
                "score_A": {"type": "integer"},
                "score_B": {"type": "integer"},
                "resume": {"type": "string"},
            },
        },
    },
}

# --- Assemblage des documents --------------------------------------------------------------


def _documents(
    programmes: list[Path], sujet: Path, rapport: Path, copie_A: Path, copie_B: Path
) -> list[Document]:
    docs = documents_programmes(programmes)
    docs.append(Document("sujet", "Sujet de l'épreuve", sujet))
    docs.append(Document("rapport_jury", "Rapport du jury de l'épreuve", rapport))
    docs.append(Document("copie_A", "Copie A (anonymisée)", copie_A))
    docs.append(Document("copie_B", "Copie B (anonymisée)", copie_B))
    return docs


# --- Rendu Markdown (désanonymisé) ---------------------------------------------------------


def _nom(ab: str, mapping: dict[str, str]) -> str:
    return mapping.get(ab, ab)


def _rapport_markdown(verdict: dict, mapping: dict[str, str], meta: dict) -> str:
    nA, nB = mapping["A"], mapping["B"]
    s = verdict["synthese"]
    lignes = [
        f"# Comparaison de copies — {meta['epreuve']}",
        "",
        f"*Juge : {meta['juge']} (effort {meta['effort']}) — {meta['horodatage']}*  ",
        f"*Copie A = **{nA}**, Copie B = **{nB}** (anonymisées pour le juge)*",
        "",
        "## Verdict global",
        "",
        f"- **Gagnant : {_nom(s['gagnant_global'], mapping)}**  ",
        f"- Score {nA} : **{s['score_A']}** / Score {nB} : **{s['score_B']}**",
        "",
        f"> {s['resume']}",
        "",
        "## Notes par dimension",
        "",
        f"| Dimension | {nA} | {nB} | Gagnant |",
        "|---|:--:|:--:|---|",
    ]
    for d in verdict["dimensions"]:
        lignes.append(
            f"| {d['nom']} | {d['note_A']} | {d['note_B']} | {_nom(d['gagnant'], mapping)} |"
        )
    lignes += ["", "### Justifications par dimension", ""]
    for d in verdict["dimensions"]:
        lignes.append(f"- **{d['nom']}** ({_nom(d['gagnant'], mapping)}) — {d['justification']}")

    lignes += ["", "## Erreurs critiques repérées", ""]
    if verdict["erreurs_critiques"]:
        for e in verdict["erreurs_critiques"]:
            lignes.append(
                f"- **{_nom(e['copie'], mapping)}**, Q{e['question']} — {e['description']}"
            )
    else:
        lignes.append("- *Aucune erreur critique signalée par le juge.*")

    lignes += ["", "## Questions discriminantes", ""]
    for q in verdict["questions_discriminantes"]:
        lignes.append(f"- **Q{q['question']}** → {_nom(q['meilleur'], mapping)} : {q['pourquoi']}")

    lignes += [
        "",
        "---",
        "",
        "*Avertissements : (1) le juge est lui-même un des modèles "
        "comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser "
        "un biais de position, relancer en inversant les deux copies.*",
        "",
    ]
    return "\n".join(lignes)


# --- Point d'entrée ------------------------------------------------------------------------


def _parse_copie(valeur: str) -> tuple[str, Path]:
    if "=" not in valeur:
        raise argparse.ArgumentTypeError("format attendu : label=chemin (ex. fable=...md)")
    label, chemin = valeur.split("=", 1)
    return label.strip(), Path(chemin.strip())


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="bellecopie comparer",
        description="Juge et compare deux copies d'une même épreuve (qualité des modèles).",
    )
    p.add_argument("--sujet", type=Path, required=True)
    p.add_argument("--rapport", type=Path, required=True)
    p.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="programme officiel (répétable : MPSI puis MP)",
    )
    # « --corrige » : alias rétro-compatible de « --copie ».
    p.add_argument(
        "--copie",
        "--corrige",
        type=_parse_copie,
        action="append",
        default=[],
        dest="copies",
        metavar="LABEL=CHEMIN",
        help="copie à comparer (exactement deux fois)",
    )
    p.add_argument("--concours", required=True)
    p.add_argument("--filiere", required=True)
    p.add_argument("--matiere", required=True)
    p.add_argument("--annee", type=int, required=True)
    p.add_argument(
        "--juge", default="opus", choices=["opus", "fable"], help="modèle juge (défaut : opus)"
    )
    p.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=32000)
    args = p.parse_args(argv)

    if len(args.copies) != 2:
        p.error("il faut exactement deux --copie LABEL=CHEMIN")
    for chemin in [
        args.sujet,
        args.rapport,
        *args.programmes,
        args.copies[0][1],
        args.copies[1][1],
    ]:
        if not chemin.exists():
            p.error(f"Fichier introuvable : {chemin}")

    (labelA, cheminA), (labelB, cheminB) = args.copies
    mapping = {"A": labelA, "B": labelB}
    if args.juge in (labelA, labelB):
        print(
            f"[avertissement] le juge ({args.juge}) est l'une des copies comparées — "
            f"biais de préférence possible.",
            file=sys.stderr,
        )

    system = juge_system_prompt(args.concours, args.matiere, args.filiere)
    docs = _documents(args.programmes, args.sujet, args.rapport, cheminA, cheminB)

    provider = get_provider(args.juge)
    print(
        f"[{args.juge}] juge={provider.model} effort={args.effort} — {labelA} (A) vs {labelB} (B)…",
        file=sys.stderr,
    )
    res = provider.generate(
        system,
        _TACHE,
        docs,
        max_tokens=args.max_tokens,
        effort=args.effort,
        output_schema=COMPARAISON_SCHEMA,
    )
    slug = slug_epreuve(args.concours, args.filiere, args.matiere, args.annee)
    verdict = res.data
    if verdict is None:
        # Sortie payée : on la garde pour la reprendre à la main plutôt que la perdre.
        config.EVALUATIONS_DIR.mkdir(parents=True, exist_ok=True)
        brut = config.EVALUATIONS_DIR / (
            f"comparaison_{slug}_{labelA}_vs_{labelB}_juge-{args.juge}"
            f"_brut_{datetime.now():%Y%m%d-%H%M%S}.txt"
        )
        brut.write_text(res.text, encoding="utf-8")
        print(f"[erreur] sortie non-JSON, réponse brute sauvée : {brut}", file=sys.stderr)
        return 1

    usage = res.meta.get("usage", {})
    meta = {
        "epreuve": f"{args.concours} {args.matiere} {args.filiere} {args.annee}",
        "juge": provider.model,
        "effort": args.effort,
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "anonymisation": mapping,
        "usage": {"input": usage.get("input", 0), "output": usage.get("output", 0)},
    }

    sortie_dir = config.EVALUATIONS_DIR
    sortie_dir.mkdir(parents=True, exist_ok=True)
    base = f"comparaison_{slug}_{labelA}_vs_{labelB}_juge-{args.juge}"
    (sortie_dir / f"{base}.json").write_text(
        json.dumps({"meta": meta, "verdict": verdict}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (sortie_dir / f"{base}.md").write_text(
        _rapport_markdown(verdict, mapping, meta), encoding="utf-8"
    )

    s = verdict["synthese"]
    print(
        f"[{args.juge}] gagnant : {_nom(s['gagnant_global'], mapping)} "
        f"({mapping['A']} {s['score_A']} / {mapping['B']} {s['score_B']})",
        file=sys.stderr,
    )
    print(f"[{args.juge}] rapport : {sortie_dir / (base + '.md')}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
