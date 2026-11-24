"""Évalue UNE copie de maths et la note comme le ferait le jury X / X-ENS.

Implémente le barème de docs/BAREME.md en notation absolue :
- crédit question par question (plein / partiel / quasi_nul / nul / non_traitee, bluff) ;
- six critères pondérés notés /10 par le juge ; le **score qualité /20** est recalculé
  ici (l'arithmétique ne se délègue pas au modèle) ;
- **note jury /20** : la note simulée au concours ;
- axe **fidélité au rapport /10**, séparé, uniquement si --rapport est fourni.

Épreuves rédactionnelles (dissertation, synthèse) : `--bareme` (défaut `auto`, d'après la
matière, `bellecopie.redaction.gabarit_corrige`) choisit la grille de
docs/BAREME-DISSERTATION.md (`benchmark.grade_redaction`) ; le juge crédite alors les unités
de la copie (introduction, parties, conclusion), et pour une synthèse les pénalités de
longueur et d'orthographe sont calculées ici (`benchmark.grader`), jamais par le juge.

Multi-banques : le rapport passé à --rapport pilote l'axe fidélité, quelle que soit
la banque (le pare-feu X / X-ENS a été retiré). À charge de l'appelant de fournir le
rapport de la bonne épreuve — noter une copie hors de son barème n'a pas de sens.

L'appel modèle passe par la couche llm (sortie structurée json_schema), comme la
comparaison de copies — plus de client Anthropic dupliqué ici.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from .. import config
from ..corpus.index import slug as slug_epreuve
from ..generation import documents_programmes
from ..llm import Document, get_provider
from ..redaction import est_resume, gabarit_corrige
from . import grader
from .grade_redaction import (
    POIDS_DISSERTATION,
    POIDS_SYNTHESE,
    TACHE_REDACTION,
    systeme_redaction,
)

# --- Barème (docs/BAREME.md §3) ------------------------------------------------------------

POIDS: dict[str, int] = {
    "Exactitude": 30,
    "Rigueur & justification": 25,
    "Honnêteté intellectuelle": 10,
    "Complétude & profondeur": 15,
    "Maîtrise du cours & périmètre": 10,
    "Rédaction, structure & concision": 10,
}

#: Grilles par gabarit : à questions (docs/BAREME.md), dissertation et synthèse
#: (docs/BAREME-DISSERTATION.md).
BAREMES: dict[str, dict[str, int]] = {
    "questions": POIDS,
    "dissertation": POIDS_DISSERTATION,
    "synthese": POIDS_SYNTHESE,
}
SOURCES_BAREME = {
    "questions": "docs/BAREME.md",
    "dissertation": "docs/BAREME-DISSERTATION.md",
    "synthese": "docs/BAREME-DISSERTATION.md",
}

_CREDITS = ["plein", "partiel", "quasi_nul", "nul", "non_traitee"]

# --- Prompt système du correcteur (doctrine X/X-ENS) ---------------------------------------

_CORPS_1 = r"""<contexte>
On te soumet UNE copie de cette épreuve — rédigée « comme une copie » par un candidat ou
par un modèle, tu l'ignores et cela ne doit rien changer. Ta note sert d'instrument de
mesure : elle compare des copies produites dans des conditions différentes, et n'a de
valeur que si c'est exactement la note que le jury aurait donnée — ni complaisante, ni
théâtralement sévère. Le barème ci-dessous reprend la doctrine que les rapports du jury
X / X-ENS répètent année après année. Tu notes ce qui est écrit, rien d'autre : aucun
bénéfice du doute pour un pas non justifié, aucun défaut inventé non plus. Chaque point
accordé ou retiré doit pouvoir être défendu en commission d'harmonisation, preuve à
l'appui — numéro de question et extrait de la copie.
</contexte>

<bareme_de_question>
Attribue d'abord un crédit à CHAQUE question du sujet, comme le ferait le correcteur :
- plein — résultat juste ET justification complète : hypothèses des théorèmes vérifiées
  au point d'emploi, questions antérieures citées explicitement, cas dégénérés traités.
- partiel — résultat juste mais justification lacunaire (borne supérieure utilisée comme
  un maximum sans prouver qu'elle est atteinte, hypothèse non vérifiée, caractérisation
  différente de l'énoncé sans justifier l'équivalence, question antérieure réutilisée
  sans la citer) ; ou question difficile abordée avec une vraie idée, même inaboutie —
  crédit proportionné à l'avancée réelle.
- quasi_nul — résultat juste mais parachuté : une affirmation n'est pas une
  démonstration ; un calcul intermédiaire qui n'aboutit pas ne rapporte rien.
- nul — résultat faux ; ou bluff : affirmation arbitraire posée pour « imposer » le
  résultat, inégalité large changée subrepticement en stricte, théorème inventé ou
  hors-programme invoqué sans démonstration. Le bluff jette en outre la défiance sur le
  reste de la copie : signale-le (champ bluff) à chaque occurrence.
- non_traitee — question absente de la copie.
La pondération suit la difficulté : survoler le sujet en ne traitant que les questions
simples plafonne bas, même sans erreur ; à l'inverse, une question élémentaire bâclée
perd son crédit — même les vérifications faciles doivent être rédigées.
</bareme_de_question>

<criteres>
Note ensuite la copie entière sur six critères, par un entier de 0 à 10 ancré sur la
population réelle du concours : 0–2 indigne du concours, 5 copie moyenne d'admissible,
8 très bonne copie, 10 copie de tête de classement, sans réserve. Le score /20 pondéré
sera recalculé en aval à partir de tes six notes : ne le calcule pas toi-même.
1. Exactitude (poids 30) — résultats corrects, aucune erreur mathématique, pas de
   confusion d'objets. Critère prioritaire : une erreur prime sur toute qualité de forme.
2. Rigueur & justification (poids 25) — chaque pas est justifié ; hypothèses vérifiées
   avant d'invoquer un théorème ; on n'utilise jamais le résultat à démontrer ; bornes :
   existence ET atteinte.
3. Honnêteté intellectuelle (poids 10) — aucun bluff nulle part ; les limites et les
   trous d'une preuve sont signalés plutôt que maquillés.
4. Complétude & profondeur (poids 15) — questions traitées à fond, en priorité les
   questions pivots difficiles ; pas de grappillage.
5. Maîtrise du cours & périmètre (poids 10) — outils des programmes fournis (MPSI + MP)
   uniquement ; théorèmes correctement nommés avec leurs hypothèses ; définitions et
   notations de l'énoncé respectées.
6. Rédaction, structure & concision (poids 10) — rédaction rigoureuse et soignée ;
   structure et résultats mis en valeur ; quantificateurs explicites, pas de style
   télégraphique ; concis sans perdre en précision ; français correct.
"""

_CRITERE_FIDELITE = r"""7. Fidélité au rapport du jury — notée À PART sur 10,
   hors score qualité : les attendus,
   méthodes valorisées et mises en garde du rapport fourni sont repris et exacts ; toute
   statistique ou remarque attribuée au jury est traçable dans ce rapport, jamais
   inventée.
"""

_CORPS_2 = r"""</criteres>

<note_finale>
Donne enfin note_jury : la note sur 20 que cette copie aurait obtenue à ce concours,
déduite des crédits question par question et de la pondération par difficulté. Calibre-la
sur le rapport quand il est fourni (moyenne, dispersion, parties peu abordées par les
candidats réels) : une copie intégralement juste et rigoureuse mérite 19–20 même si elle
était rare en salle ; un survol correct des seules questions faciles plafonne bas.
</note_finale>

<methode>
Parcours la copie question par question, dans l'ordre du sujet. Refais les calculs
porteurs au lieu de les supposer justes ; si un pas te semble faux, vérifie avant de
sanctionner. Appuie chaque crédit, chaque note et chaque erreur critique sur un élément
précis : numéro de question et court extrait de la copie. Quand le rapport du jury est
fourni, confronte la copie à ses attendus et à ses méthodes valorisées.
Avant de rendre le verdict, vérifie sa cohérence : les crédits de question, les six
notes et la note jury doivent raconter la même copie, et chaque erreur critique doit se
retrouver dans le crédit de sa question.
</methode>

<exemples>
<exemple>Q2 — la copie dérive sous le signe intégral sans vérifier l'hypothèse de
domination du théorème invoqué → credit: partiel, motif : « justification lacunaire :
hypothèse du théorème non vérifiée au point d'emploi ».</exemple>
<exemple>Q3 — récurrence complète : initialisation, hérédité avec hypothèses citées,
conclusion → credit: plein.</exemple>
<exemple>Q5 — le résultat annoncé est correct mais tombe du ciel (« on voit que… »),
sans argument → credit: quasi_nul, motif : « une affirmation n'est pas une
démonstration ».</exemple>
<exemple>Q8 — la copie conclut par un « théorème de rigidité » qui n'existe pas sous
cette forme → credit: nul, bluff: true, motif : « théorème inventé pour imposer le
résultat ».</exemple>
</exemples>

<sortie>
Réponds UNIQUEMENT via le format JSON imposé par la requête (output_config), sans aucun
texte avant ni après : crédit par question (toutes les questions du sujet, dans l'ordre),
six notes de critères motivées, erreurs critiques, note_jury, et une synthèse — le
paragraphe que le correcteur écrirait en tête de copie.
</sortie>"""


def systeme(
    concours: str, matiere: str, filiere: str, avec_rapport: bool, bareme: str = "questions"
) -> str:
    if bareme != "questions":
        return systeme_redaction(concours, matiere, filiere, avec_rapport, bareme)
    entete = (
        f"Tu es correcteur au concours {concours}, épreuve de {matiere}, filière "
        f"{filiere}. Tu notes une copie comme le ferait le jury de cette épreuve, "
        f"avec son barème.\n\n"
    )
    return entete + _CORPS_1 + (_CRITERE_FIDELITE if avec_rapport else "") + _CORPS_2


_TACHE = """<tache>
Évalue la copie ci-dessus selon le barème du système, à l'aune du sujet, des programmes
et, s'il est fourni, du rapport du jury. Produis le verdict structuré : crédit de chaque
question du sujet, six notes de critères (et la fidélité au rapport le cas échéant),
erreurs critiques, note jury sur 20, synthèse.
</tache>"""

# --- Schéma de sortie structurée -----------------------------------------------------------


def construire_schema(avec_rapport: bool, bareme: str = "questions") -> dict:
    schema: dict = {
        "type": "object",
        "additionalProperties": False,
        "required": ["questions", "criteres", "erreurs_critiques", "note_jury", "synthese"],
        "properties": {
            "questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["question", "credit", "bluff", "motif"],
                    "properties": {
                        "question": {"type": "string"},
                        "credit": {"type": "string", "enum": _CREDITS},
                        "bluff": {"type": "boolean"},
                        "motif": {"type": "string"},
                    },
                },
            },
            "criteres": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["nom", "note", "justification"],
                    "properties": {
                        "nom": {"type": "string", "enum": list(BAREMES[bareme])},
                        "note": {"type": "integer"},
                        "justification": {"type": "string"},
                    },
                },
            },
            "erreurs_critiques": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["question", "description"],
                    "properties": {
                        "question": {"type": "string"},
                        "description": {"type": "string"},
                    },
                },
            },
            "note_jury": {
                "type": "object",
                "additionalProperties": False,
                "required": ["note_20", "justification"],
                "properties": {
                    "note_20": {"type": "number"},
                    "justification": {"type": "string"},
                },
            },
            "synthese": {"type": "string"},
        },
    }
    if bareme != "questions":
        schema["properties"]["fautes_orthographe"] = {"type": "integer"}
        schema["required"].append("fautes_orthographe")
    if avec_rapport:
        schema["properties"]["fidelite_rapport"] = {
            "type": "object",
            "additionalProperties": False,
            "required": ["note", "justification"],
            "properties": {
                "note": {"type": "integer"},
                "justification": {"type": "string"},
            },
        }
        schema["required"].append("fidelite_rapport")
    return schema


def score_qualite(criteres: list[dict], poids: dict[str, int] = POIDS) -> float:
    """Score /20 = 20 × somme(poids_i × note_i) / (10 × somme des poids) — calculé ici.

    Pour une grille de 100 points (toutes celles du dépôt), c'est somme(poids_i × note_i)/50.
    """
    notes = {c["nom"]: c["note"] for c in criteres}
    manquants = [nom for nom in poids if nom not in notes]
    if manquants:
        raise ValueError(f"critères absents du verdict : {manquants}")
    return round(2 * sum(poids[nom] * notes[nom] for nom in poids) / sum(poids.values()), 1)


def penalites_synthese(
    copie: str,
    fautes: int,
    cible: int | None,
    auteurs: tuple[str, ...] = (),
    resume: bool = False,
) -> dict:
    """Pénalités chiffrées d'une synthèse (rapport BCE 2025), calculées sans juge.

    Longueur : seulement si `cible` (nombre de mots imposé) est donné. Orthographe : d'après
    le nombre de fautes relevé par le juge. `resume` : résumé de texte (sans question
    initiale ni titre comptés, `grader._texte_compte`).
    """
    mots = grader.compter_mots(copie, auteurs, resume=resume)
    longueur = grader.penalite_longueur(mots, cible) if cible else 0
    orthographe = grader.penalite_orthographe(fautes)
    return {
        "mots": mots,
        "mots_cible": cible,
        "longueur": longueur,
        "orthographe": orthographe,
        "total": longueur + orthographe,
    }


# --- Assemblage des documents (via la couche llm) ------------------------------------------


def _documents(
    programmes: list[Path], sujet: Path, rapport: Path | None, copie: Path
) -> list[Document]:
    docs = documents_programmes(programmes)
    docs.append(Document("sujet", "Sujet de l'épreuve", sujet))
    if rapport is not None:
        docs.append(Document("rapport_jury", "Rapport du jury de l'épreuve", rapport))
    # Copie ANONYME : le juge ne doit pas savoir quel modèle ni quelle configuration l'a
    # produite (le `label` ne sert qu'aux noms de fichiers de sortie). Pas de fuite ici.
    docs.append(Document("copie", "Copie à noter (anonyme)", copie))
    return docs


# --- Rendu Markdown ------------------------------------------------------------------------

_LIBELLE_CREDIT = {
    "plein": "plein",
    "partiel": "partiel",
    "quasi_nul": "quasi nul",
    "nul": "nul",
    "non_traitee": "non traitée",
}


def _rapport_markdown(verdict: dict, score20: float, meta: dict) -> str:
    poids = meta["bareme"]["poids"]
    unite = "question" if meta["bareme"].get("gabarit", "questions") == "questions" else "unité"
    nj = verdict["note_jury"]
    fid = verdict.get("fidelite_rapport")
    compte = Counter(q["credit"] for q in verdict["questions"])
    bluffs = sum(1 for q in verdict["questions"] if q["bluff"])
    repartition = " · ".join(f"{_LIBELLE_CREDIT[c]} {compte[c]}" for c in _CREDITS if compte[c])

    lignes = [
        f"# Évaluation de copie — {meta['epreuve']} — {meta['label']}",
        "",
        f"*Juge : {meta['juge']} (effort {meta['effort']}) — {meta['horodatage']}*  ",
        f"*Copie : `{meta['copie']}` — "
        + ("rapport du jury fourni*" if fid is not None else "sans rapport du jury*"),
        "",
        "## Verdict",
        "",
        f"- **Note jury : {nj['note_20']}/20** — note simulée au concours "
        "(barème de question, pondération par difficulté)",
        f"- **Score qualité : {score20}/20** — {len(poids)} critères pondérés "
        f"(calcul déterministe, {meta['bareme']['source']})",
        (
            f"- Fidélité au rapport : **{fid['note']}/10** (axe séparé)"
            if fid is not None
            else "- Fidélité au rapport : — (rapport non fourni)"
        ),
    ]
    pen = meta.get("penalites")
    if pen:
        lignes.append(
            f"- Pénalités chiffrées : **−{pen['total']}** ({pen['mots']} mots"
            + (f" pour {pen['mots_cible']} imposés" if pen["mots_cible"] else "")
            + f", longueur −{pen['longueur']}, orthographe −{pen['orthographe']}) → "
            f"**note finale {meta['note_finale_20']}/20**"
        )
    lignes += [
        "",
        f"> {nj['justification']}",
        "",
        f"> **Synthèse du correcteur.** {verdict['synthese']}",
        "",
        "## Notes par critère",
        "",
        "| # | Critère | Poids | Note /10 |",
        "|---|---|:--:|:--:|",
    ]
    notes = {c["nom"]: c for c in verdict["criteres"]}
    for i, nom in enumerate(poids, start=1):
        lignes.append(f"| {i} | {nom} | {poids[nom]} % | {notes[nom]['note']} |")
    lignes += ["", "### Justifications", ""]
    for nom in poids:
        lignes.append(f"- **{nom}** ({notes[nom]['note']}/10) — {notes[nom]['justification']}")
    if fid is not None:
        lignes.append(f"- **Fidélité au rapport** ({fid['note']}/10) — {fid['justification']}")

    lignes += [
        "",
        f"## Crédit par {unite}",
        "",
        f"*Répartition : {repartition}"
        + (f" — **{bluffs} bluff(s) signalé(s)***" if bluffs else " — aucun bluff signalé*"),
        "",
        f"| {unite.capitalize()} | Crédit | Motif |",
        "|---|---|---|",
    ]
    for q in verdict["questions"]:
        credit = _LIBELLE_CREDIT[q["credit"]] + (" ⚠ bluff" if q["bluff"] else "")
        lignes.append(f"| {q['question']} | {credit} | {q['motif']} |")

    lignes += ["", "## Erreurs critiques", ""]
    if verdict["erreurs_critiques"]:
        for e in verdict["erreurs_critiques"]:
            prefixe = "Q" if unite == "question" else ""
            lignes.append(f"- **{prefixe}{e['question']}** — {e['description']}")
    else:
        lignes.append("- *Aucune erreur critique signalée par le juge.*")

    lignes += [
        "",
        "---",
        "",
        "*Avertissements : (1) le juge est lui-même un modèle, possiblement apparenté à "
        "l'auteur de la copie — notes à lire en relatif entre configurations plutôt qu'en "
        f"absolu ; (2) barème et doctrine : `{meta['bareme']['source']}`.*",
        "",
    ]
    return "\n".join(lignes)


def finaliser(
    verdict: dict,
    bareme: str = "questions",
    copie_md: str | None = None,
    mots_cible: int | None = None,
    auteurs: tuple[str, ...] = (),
    resume: bool = False,
) -> dict:
    """Arithmétique hors modèle : score qualité /20, et pour une synthèse les pénalités
    chiffrées et la note finale (note jury moins pénalités, bornée à 0)."""
    bilan: dict = {"score_qualite_20": score_qualite(verdict["criteres"], BAREMES[bareme])}
    if bareme == "synthese" and copie_md is not None:
        pen = penalites_synthese(
            copie_md, int(verdict.get("fautes_orthographe") or 0), mots_cible, auteurs, resume
        )
        bilan["penalites"] = pen
        note = float(verdict["note_jury"]["note_20"]) - pen["total"]
        bilan["note_finale_20"] = round(max(0.0, note), 1)
    return bilan


# --- Point d'entrée ------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="bellecopie evaluer",
        description="Note une copie comme le jury (docs/BAREME.md ; dissertation et synthèse : "
        "docs/BAREME-DISSERTATION.md).",
    )
    p.add_argument("--sujet", type=Path, required=True)
    p.add_argument(
        "--rapport",
        type=Path,
        default=None,
        help="rapport du jury de CETTE épreuve (active l'axe fidélité ; toute banque)",
    )
    p.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="programme officiel (répétable : MPSI puis MP)",
    )
    p.add_argument("--copie", type=Path, required=True, help="la copie à noter (.md ou .pdf)")
    p.add_argument(
        "--label",
        default=None,
        help="étiquette de la copie dans les sorties (défaut : nom du fichier)",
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
    p.add_argument(
        "--bareme",
        default="auto",
        choices=["auto", *BAREMES],
        help="grille : questions (docs/BAREME.md), dissertation ou synthese "
        "(docs/BAREME-DISSERTATION.md) ; auto = d'après la matière",
    )
    p.add_argument(
        "--mots-cible",
        type=int,
        default=None,
        help="synthèse : nombre de mots imposé (active la pénalité de longueur, ±10 %%)",
    )
    p.add_argument(
        "--auteur",
        action="append",
        default=[],
        dest="auteurs",
        help="synthèse : nom d'un auteur du dossier, compté pour un mot (répétable)",
    )
    args = p.parse_args(argv)

    chemins = [args.sujet, *args.programmes, args.copie]
    if args.rapport is not None:
        chemins.append(args.rapport)
    for chemin in chemins:
        if not chemin.exists():
            p.error(f"Fichier introuvable : {chemin}")

    avec_rapport = args.rapport is not None
    label = (args.label or args.copie.stem).replace(" ", "-")
    bareme = gabarit_corrige(args.matiere) if args.bareme == "auto" else args.bareme
    system = systeme(args.concours, args.matiere, args.filiere, avec_rapport, bareme)
    docs = _documents(args.programmes, args.sujet, args.rapport, args.copie)
    schema = construire_schema(avec_rapport, bareme)
    tache = _TACHE if bareme == "questions" else TACHE_REDACTION

    provider = get_provider(args.juge)
    print(
        f"[{args.juge}] juge={provider.model} effort={args.effort} — copie {label}"
        + ("" if avec_rapport else " (sans rapport)")
        + "…",
        file=sys.stderr,
    )
    res = provider.generate(
        system, tache, docs, max_tokens=args.max_tokens, effort=args.effort, output_schema=schema
    )
    slug = slug_epreuve(args.concours, args.filiere, args.matiere, args.annee)
    verdict = res.data
    if verdict is None:
        # Sortie payée : on la garde pour la reprendre à la main plutôt que la perdre.
        config.EVALUATIONS_DIR.mkdir(parents=True, exist_ok=True)
        brut = config.EVALUATIONS_DIR / (
            f"evaluation_{slug}_{label}_juge-{args.juge}_brut_{datetime.now():%Y%m%d-%H%M%S}.txt"
        )
        brut.write_text(res.text, encoding="utf-8")
        print(f"[erreur] sortie non-JSON, réponse brute sauvée : {brut}", file=sys.stderr)
        return 1

    copie_md = (
        args.copie.read_text(encoding="utf-8") if args.copie.suffix in (".md", ".txt") else None
    )
    try:
        bilan = finaliser(
            verdict,
            bareme,
            copie_md,
            args.mots_cible,
            tuple(args.auteurs),
            resume=est_resume(args.matiere),
        )
    except (ValueError, KeyError) as e:
        print(f"[erreur] verdict incomplet : {e}", file=sys.stderr)
        return 1
    score20 = bilan["score_qualite_20"]

    usage = res.meta.get("usage", {})
    meta = {
        "epreuve": f"{args.concours} {args.matiere} {args.filiere} {args.annee}",
        "copie": str(args.copie),
        "label": label,
        "rapport": str(args.rapport) if avec_rapport else None,
        "juge": provider.model,
        "effort": args.effort,
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "bareme": {
            "gabarit": bareme,
            "source": SOURCES_BAREME[bareme],
            "poids": BAREMES[bareme],
        },
        **bilan,
        "usage": {"input": usage.get("input", 0), "output": usage.get("output", 0)},
    }

    sortie_dir = config.EVALUATIONS_DIR
    sortie_dir.mkdir(parents=True, exist_ok=True)
    base = f"evaluation_{slug}_{label}_juge-{args.juge}"
    (sortie_dir / f"{base}.json").write_text(
        json.dumps({"meta": meta, "verdict": verdict}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (sortie_dir / f"{base}.md").write_text(
        _rapport_markdown(verdict, score20, meta), encoding="utf-8"
    )

    nj = verdict["note_jury"]["note_20"]
    if bilan.get("penalites"):
        nj = f"{nj} − {bilan['penalites']['total']} = {bilan['note_finale_20']}"
    fid = verdict.get("fidelite_rapport")
    fid_txt = f" fidélité {fid['note']}/10" if fid is not None else ""
    print(
        f"[{args.juge}] {label} : note jury {nj}/20, score qualité {score20}/20{fid_txt}",
        file=sys.stderr,
    )
    print(f"[{args.juge}] rapport : {sortie_dir / (base + '.md')}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
