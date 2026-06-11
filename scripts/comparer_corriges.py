"""Compare deux corrigés d'une même épreuve et juge la qualité des deux modèles.

Le prompt de juge est inspiré du prompt de génération (src/prepa/prompts.py) : il reprend
les mêmes exigences — exactitude mathématique absolue, fidélité au rapport du jury, respect
du périmètre des programmes, concision — mais en posture d'examinateur qui départage deux
corrigés concurrents.

Principes :
- les deux corrigés sont **anonymisés** (Corrigé A / Corrigé B) : le juge ignore quel modèle
  a produit lequel, pour neutraliser tout biais de marque ;
- la sortie est **structurée** (output_config JSON schema) : notes par dimension, erreurs
  critiques, comparaison sur les questions discriminantes, verdict global ;
- on **désanonymise** ensuite (A/B → noms de modèles) dans un rapport Markdown + un JSON.

Exemple :
    python scripts/comparer_corriges.py \\
        --sujet   rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \\
        --rapport rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \\
        --programme programmes/programme_mpsi_maths.md \\
        --programme programmes/programme_mp_maths.md \\
        --corrige fable=corriges/corrige_x-ens_mp_maths-a_2022_fable.md \\
        --corrige opus=corriges/corrige_x-ens_mp_maths-a_2022_opus.md \\
        --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \\
        --juge opus --effort high
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
from datetime import datetime
from pathlib import Path

import anthropic

from prepa import config

# --- Prompt système du juge (inspiré de src/prepa/prompts.py) -----------------------------

_JUGE_BODY = r"""<contexte>
On te soumet DEUX corrigés de référence concurrents de la même épreuve — Corrigé A et
Corrigé B — destinés à être publiés tels quels auprès d'élèves de classes préparatoires.
Leur valeur repose sur deux promesses : l'exactitude mathématique absolue et la fidélité au
rapport du jury fourni. Une erreur mathématique publiée ou une remarque de jury inventée
détruit cette confiance. Tu dois départager les deux corrigés de façon objective et
argumentée, à l'aune du sujet, du rapport du jury et des programmes officiels fournis. Tu
IGNORES quel auteur a produit A ou B : juge le contenu, pas la provenance.
</contexte>

<criteres>
Note chaque corrigé sur ces six dimensions, par un entier de 0 à 10 :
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
Compare les deux corrigés question par question, en concentrant l'analyse sur les questions
DISCRIMINANTES : celles que le rapport signale comme peu réussies, ou les plus techniques,
là où les deux corrigés peuvent diverger. Pour chaque erreur mathématique repérée, indique
le corrigé fautif (A ou B), la question, et la nature précise de l'erreur. Vérifie par
sondage que les affirmations attribuées au jury sont traçables dans le rapport. Sois
spécifique et cite les numéros de question. N'invente pas de défaut : si les deux corrigés
se valent sur un point, dis-le explicitement (gagnant « égalité »).
</methode>

<sortie>
Réponds UNIQUEMENT via le format JSON imposé par la requête (output_config), sans aucun
texte avant ni après. Notes entières de 0 à 10. Champ « gagnant » ∈ {A, B, égalité}.
</sortie>"""


def juge_system_prompt(concours: str, matiere: str, filiere: str) -> str:
    entete = (
        f"Tu es examinateur-correcteur au concours {concours}, épreuve de {matiere}, "
        f"filière {filiere}, chargé d'évaluer et de départager deux corrigés de référence "
        f"concurrents de la même épreuve.\n\n"
    )
    return entete + _JUGE_BODY


_TACHE = """<tache>
Évalue les deux corrigés ci-dessus (Corrigé A et Corrigé B) selon les critères et la méthode
du système, en t'appuyant sur le sujet, le rapport du jury et les programmes fournis. Produis
le verdict structuré : note de chaque dimension pour A et pour B, erreurs critiques repérées,
comparaison sur les questions discriminantes, puis synthèse globale avec un gagnant.
</tache>"""

# --- Schéma de sortie structurée ----------------------------------------------------------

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
                "required": ["corrige", "question", "description"],
                "properties": {
                    "corrige": {"type": "string", "enum": ["A", "B"]},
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

# --- Assemblage de la requête -------------------------------------------------------------


def _pdf_block(path: Path) -> dict:
    return {
        "type": "document",
        "source": {
            "type": "base64",
            "media_type": "application/pdf",
            "data": base64.standard_b64encode(path.read_bytes()).decode(),
        },
    }


def _doc_block(path: Path) -> dict:
    """PDF -> bloc document ; autre (.md/.txt) -> bloc texte."""
    if path.suffix.lower() == ".pdf":
        return _pdf_block(path)
    return {"type": "text", "text": path.read_text(encoding="utf-8", errors="replace")}


def _construire_contenu(
    programmes: list[Path], sujet: Path, rapport: Path, corrige_A: Path, corrige_B: Path
) -> list[dict]:
    content: list[dict] = [{"type": "text", "text": "<documents>\n"}]

    # Programmes (stables) -> point de cache après le dernier.
    for i, prog in enumerate(programmes, start=1):
        content.append({"type": "text", "text": f'<programme index="{i}">\n'})
        content.append(_doc_block(prog))
        close = {"type": "text", "text": "\n</programme>\n"}
        if i == len(programmes):
            close["cache_control"] = {"type": "ephemeral"}
        content.append(close)

    content.append({"type": "text", "text": "<sujet>\n"})
    content.append(_doc_block(sujet))
    content.append({"type": "text", "text": "\n</sujet>\n<rapport_jury>\n"})
    content.append(_doc_block(rapport))
    content.append({"type": "text", "text": "\n</rapport_jury>\n</documents>\n\n"})

    # Corrigés anonymisés A / B.
    content.append({"type": "text", "text": "<corrige_A>\n"})
    content.append(_doc_block(corrige_A))
    content.append({"type": "text", "text": "\n</corrige_A>\n\n<corrige_B>\n"})
    content.append(_doc_block(corrige_B))
    content.append({"type": "text", "text": "\n</corrige_B>\n\n" + _TACHE})
    return content


def _suivre(stream, label: str) -> None:
    """Affiche la progression (réflexion puis rédaction du JSON) sur stderr."""
    pensee = 0
    phase = None
    for event in stream:
        if event.type == "content_block_start":
            t = event.content_block.type
            if t in ("thinking", "text") and t != phase:
                phase = t
                mot = "réflexion" if t == "thinking" else "verdict"
                print(f"\n[{label}] {mot}…", end="", file=sys.stderr, flush=True)
        elif event.type == "content_block_delta":
            d = event.delta
            if d.type == "thinking_delta":
                pensee += len(d.thinking)
                print(f"\r[{label}] réflexion… {pensee} c.   ",
                      end="", file=sys.stderr, flush=True)
    print(file=sys.stderr)


# --- Rendu Markdown (désanonymisé) --------------------------------------------------------


def _nom(ab: str, mapping: dict[str, str]) -> str:
    """A/B -> nom de modèle ; 'égalité' inchangé."""
    return mapping.get(ab, ab)


def _rapport_markdown(verdict: dict, mapping: dict[str, str], meta: dict) -> str:
    nA, nB = mapping["A"], mapping["B"]
    s = verdict["synthese"]
    lignes = [
        f"# Comparaison de corrigés — {meta['epreuve']}",
        "",
        f"*Juge : {meta['juge']} (effort {meta['effort']}) — {meta['horodatage']}*  ",
        f"*Corrigé A = **{nA}**, Corrigé B = **{nB}** (anonymisés pour le juge)*",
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
            lignes.append(f"- **{_nom(e['corrige'], mapping)}**, Q{e['question']} — {e['description']}")
    else:
        lignes.append("- *Aucune erreur critique signalée par le juge.*")

    lignes += ["", "## Questions discriminantes", ""]
    for q in verdict["questions_discriminantes"]:
        lignes.append(f"- **Q{q['question']}** → {_nom(q['meilleur'], mapping)} : {q['pourquoi']}")

    lignes += ["", "---", "", "*Avertissements : (1) le juge est lui-même un des modèles "
               "comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser "
               "un biais de position, relancer en inversant les deux corrigés.*", ""]
    return "\n".join(lignes)


# --- Point d'entrée -----------------------------------------------------------------------


def _parse_corrige(valeur: str) -> tuple[str, Path]:
    if "=" not in valeur:
        raise argparse.ArgumentTypeError("format attendu : label=chemin (ex. fable=corriges/...md)")
    label, chemin = valeur.split("=", 1)
    return label.strip(), Path(chemin.strip())


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="comparer_corriges",
        description="Juge et compare deux corrigés d'une même épreuve (qualité des modèles).",
    )
    p.add_argument("--sujet", type=Path, required=True)
    p.add_argument("--rapport", type=Path, required=True)
    p.add_argument("--programme", type=Path, action="append", default=[], dest="programmes",
                   help="programme officiel (répétable : MPSI puis MP)")
    p.add_argument("--corrige", type=_parse_corrige, action="append", default=[], dest="corriges",
                   metavar="LABEL=CHEMIN", help="corrigé à comparer (exactement deux fois)")
    p.add_argument("--concours", required=True)
    p.add_argument("--filiere", required=True)
    p.add_argument("--matiere", required=True)
    p.add_argument("--annee", type=int, required=True)
    p.add_argument("--juge", default="opus", choices=["opus", "fable"],
                   help="modèle juge (défaut : opus)")
    p.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=32000)
    args = p.parse_args(argv)

    if len(args.corriges) != 2:
        p.error("il faut exactement deux --corrige LABEL=CHEMIN")
    for chemin in [args.sujet, args.rapport, *args.programmes, args.corriges[0][1], args.corriges[1][1]]:
        if not chemin.exists():
            p.error(f"Fichier introuvable : {chemin}")

    config.require_env("ANTHROPIC_API_KEY")
    (labelA, cheminA), (labelB, cheminB) = args.corriges
    mapping = {"A": labelA, "B": labelB}
    if args.juge in (labelA, labelB):
        print(f"[avertissement] le juge ({args.juge}) est l'un des corrigés comparés — "
              f"biais de préférence possible.", file=sys.stderr)

    model = config.FABLE_MODEL if args.juge == "fable" else config.ANTHROPIC_MODEL
    system = juge_system_prompt(args.concours, args.matiere, args.filiere)
    content = _construire_contenu(args.programmes, args.sujet, args.rapport, cheminA, cheminB)

    print(f"[{args.juge}] juge={model} effort={args.effort} — {labelA} (A) vs {labelB} (B)…",
          file=sys.stderr)
    client = anthropic.Anthropic()
    with client.messages.stream(
        model=model,
        max_tokens=args.max_tokens,
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        thinking={"type": "adaptive", "display": "summarized"},
        output_config={"effort": args.effort, "format": {"type": "json_schema", "schema": COMPARAISON_SCHEMA}},
        messages=[{"role": "user", "content": content}],
    ) as stream:
        _suivre(stream, args.juge)
        message = stream.get_final_message()

    texte = "".join(b.text for b in message.content if b.type == "text")
    try:
        verdict = json.loads(texte)
    except json.JSONDecodeError as e:
        print(f"[erreur] sortie non-JSON ({e}). Réponse brute :\n{texte[:2000]}", file=sys.stderr)
        return 1

    slug = "_".join(s.lower().replace(" ", "-")
                    for s in [args.concours, args.filiere, args.matiere, str(args.annee)])
    meta = {
        "epreuve": f"{args.concours} {args.matiere} {args.filiere} {args.annee}",
        "juge": model,
        "effort": args.effort,
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "anonymisation": mapping,
        "usage": {
            "input": getattr(message.usage, "input_tokens", 0) or 0,
            "output": getattr(message.usage, "output_tokens", 0) or 0,
        },
    }

    sortie_dir = config.ROOT / "comparaisons"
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
    print(f"[{args.juge}] gagnant : {_nom(s['gagnant_global'], mapping)} "
          f"({mapping['A']} {s['score_A']} / {mapping['B']} {s['score_B']})", file=sys.stderr)
    print(f"[{args.juge}] rapport : {sortie_dir / (base + '.md')}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
