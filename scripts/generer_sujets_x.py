"""Génère des sujets d'entraînement inédits type X — Maths A, Maths B, ou les deux.

Orchestrateur au-dessus du pipeline `prepa generer-sujet` (src/prepa/pipeline.py) : il
fixe, pour chaque épreuve, les documents à injecter et les consignes spécifiques, puis
enchaîne les générations (A, B, ou les deux).

Choix d'injection (le « quoi injecter » est raisonné ici une fois pour toutes) :
- **Programmes MPSI + MP en entier** (.md → blocs texte, mis en cache) : c'est la
  contrainte dure de résolubilité — chaque question doit se traiter avec ces outils-là,
  et le concepteur doit pouvoir vérifier le périmètre, pas le deviner.
- **LE sujet réel de la même épreuve** (PDF) : l'ancre de style — structure en parties,
  tournures des questions, en-tête officiel, usage des résultats admis. Sans lui, le
  sujet généré serait un sujet de concours générique, pas un sujet de l'X.
- **Les rapports du jury de la même épreuve** : pas pour le style de l'énoncé, mais pour
  la doctrine de CONCEPTION (progression voulue, barème anti-grappillage, calibration
  sur 4 h) et pour connaître les thèmes récents à ne pas réutiliser.
- **Rien d'autre.** Pas d'autres banques (pare-feu : voir
  rapports-jury/_autres-banques/README.md) ; pas d'épreuves ENS C/D (style différent,
  elles brouilleraient l'imitation de Maths A/B).

Exemples :
    python scripts/generer_sujets_x.py                       # Maths A et Maths B
    python scripts/generer_sujets_x.py --epreuve B --annee 2026 --provider opus
    python scripts/generer_sujets_x.py --epreuve A --theme "polynômes orthogonaux" \\
        --eviter "grassmanniennes" --effort xhigh
    python scripts/generer_sujets_x.py --dry-run             # montre l'injection, sans API
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from prepa import config, prompts  # noqa: E402
from prepa.pipeline import Commande, generer_sujet  # noqa: E402

_RJ = config.RAPPORTS_DIR

# Documents et consignes par épreuve. Les références viennent exclusivement de
# rapports-jury/x-ens_* (pare-feu : on n'imite l'X qu'avec du X).
EPREUVES: dict[str, dict] = {
    "A": {
        "concours": "X-ENS",
        "filiere": "MP",
        "matiere": "Maths A",
        "consignes": [
            "Épreuve cible : Mathématiques A (épreuve n° 1, commune X-ENS, filière MP), "
            "4 heures, calculatrice interdite. Signature de l'épreuve : un objet unique, "
            "souvent à vocation géométrique, dont la difficulté tient à l'abstraction "
            "structurelle et à l'assimilation cumulative des notations ; elle doit "
            "discriminer jusqu'aux candidats des ENS.",
            # Seul le rapport A 2022 est disponible localement : on délègue au modèle
            # l'évitement des sujets A plus récents qu'il connaîtrait.
            "Évite aussi tout thème que tu sais avoir été posé à une épreuve de "
            "Mathématiques A du concours X-ENS ces dernières années.",
        ],
        "reference": _RJ / "x-ens_mp_maths_2022" / "2022_MP_SUJET_MATHS_A_X.pdf",
        "rapports": [
            _RJ / "x-ens_mp_maths_2022" / "2022_MP_RAPPORT_MATHS_A_X.pdf",
        ],
    },
    "B": {
        # Depuis 2023, Maths B est l'épreuve propre à l'X, ouverte aux filières MP-MPI.
        "concours": "X",
        "filiere": "MP-MPI",
        "matiere": "Maths B",
        "consignes": [
            "Épreuve cible : Mathématiques B (épreuve n° 3, propre à l'École "
            "polytechnique, filières MP-MPI), 4 heures, calculatrice interdite — la "
            "page de garde est au format X seul, comme les sessions 2023 et suivantes. "
            "Signature de l'épreuve : ancrée sur des points importants du programme, "
            "elle balaye 3 à 4 chapitres distincts via deux piliers développés en "
            "parallèle qui fusionnent dans la partie finale ; difficulté plus technique "
            "que conceptuelle.",
        ],
        "reference": _RJ / "x-ens_mp_maths_2022" / "2022_MP_SUJET_MATHS_B_X.pdf",
        "rapports": [
            _RJ / "x-ens_mp_maths_2022" / "2022_MP_RAPPORT_MATHS_B_X.pdf",
            _RJ / "x-ens_mp_maths_2023" / "2023_MP-MPI_RAPPORT_MATHS_B_X.pdf",
            _RJ / "x-ens_mp_maths_2024" / "2024_MP-MPI_RAPPORT_MATHS_B_X.pdf",
        ],
    },
}

_PROGRAMMES_DEFAUT = [
    config.PROGRAMMES_DIR / "programme_mpsi_maths.md",
    config.PROGRAMMES_DIR / "programme_mp_maths.md",
]


def _construire_commande(epreuve: str, args: argparse.Namespace) -> Commande:
    spec = EPREUVES[epreuve]
    reference = args.reference or spec["reference"]
    rapports = [] if args.sans_rapports else (args.rapports_reference or spec["rapports"])

    consignes = list(spec["consignes"])
    if rapports:
        consignes.append(
            "Le thème du sujet ne doit reprendre ni celui du sujet de référence fourni, "
            "ni ceux des sujets décrits dans les rapports de jury fournis."
        )
    else:
        consignes.append(
            "Le thème du sujet ne doit pas reprendre celui du sujet de référence fourni."
        )
    if args.eviter:
        consignes.append("Thèmes à éviter en outre : " + ", ".join(args.eviter) + ".")

    return Commande(
        concours=spec["concours"],
        filiere=spec["filiere"],
        matiere=spec["matiere"],
        annee=args.annee,
        programmes=args.programmes or list(_PROGRAMMES_DEFAUT),
        themes=args.themes,
        niveau=args.niveau,
        nb_questions=args.nb_questions,
        references=[reference],
        rapports_reference=rapports,
        consignes=consignes,
    )


def _verifier(commande: Commande, parser: argparse.ArgumentParser) -> None:
    for chemin in [*commande.programmes, *commande.references, *commande.rapports_reference]:
        if not chemin.exists():
            parser.error(f"Fichier introuvable : {chemin}")
    # Pare-feu : un sujet de l'X s'imite uniquement sur du matériau X / X-ENS.
    for ref in [*commande.references, *commande.rapports_reference]:
        if "x-ens" not in ref.as_posix().lower():
            parser.error(
                f"pare-feu : un sujet de l'X se calibre uniquement sur rapports-jury/"
                f"x-ens_*, reçu : {ref} — voir rapports-jury/_autres-banques/README.md"
            )


def _dry_run(commande: Commande) -> None:
    """Montre ce qui serait injecté (documents, consignes, tâche) sans appeler l'API."""
    print(f"=== {commande.matiere} {commande.annee} — injection ===")
    for doc in commande.documents():
        taille = doc.path.stat().st_size
        cache = "  [point de cache]" if doc.cache_after else ""
        print(f"  {doc.source}  ({taille / 1024:.0f} Ko){cache}")
    system = prompts.subject_system_prompt(commande.concours, commande.matiere, commande.filiere)
    tache = prompts.subject_user_instructions(
        commande.themes, commande.niveau, commande.nb_questions, commande.consignes
    )
    print(f"  prompt système : {len(system)} caractères")
    print("--- tâche ---")
    print(tache)
    print()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="generer_sujets_x",
        description="Génère des sujets d'entraînement type X (Maths A, Maths B, ou les deux).",
    )
    p.add_argument("--epreuve", default="AB", choices=["A", "B", "AB"],
                   help="épreuve(s) à générer : A, B, ou AB pour les deux (défaut : AB)")
    p.add_argument("--annee", type=int, default=2026, help="session cible fictive (défaut : 2026)")
    p.add_argument("--theme", action="append", default=[], dest="themes",
                   help="thème imposé (répétable ; défaut : le modèle choisit un thème inédit)")
    p.add_argument("--eviter", action="append", default=[],
                   help="thème à éviter (répétable), en plus des thèmes des annales injectées")
    p.add_argument("--niveau", default=None, help="difficulté cible (défaut : niveau X réel)")
    p.add_argument("--nb-questions", type=int, default=None, dest="nb_questions")
    p.add_argument("--programme", type=Path, action="append", default=[], dest="programmes",
                   help="programme officiel (répétable ; défaut : MPSI puis MP en .md)")
    p.add_argument("--reference", type=Path, default=None,
                   help="sujet X de référence (défaut : le sujet 2022 de l'épreuve)")
    p.add_argument("--rapport-reference", type=Path, action="append", default=[],
                   dest="rapports_reference",
                   help="rapport X de référence (répétable ; défaut : rapports de l'épreuve)")
    p.add_argument("--sans-rapports", action="store_true",
                   help="n'injecte aucun rapport de jury (ablation)")
    p.add_argument("--provider", default="opus", choices=["opus", "opus-fast", "fable"])
    p.add_argument("--effort", default="high",
                   choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=128_000)
    p.add_argument("--suffixe", default="",
                   help="suffixe des noms de sortie (désactive runs.jsonl, cf. pipeline)")
    p.add_argument("--dry-run", action="store_true",
                   help="affiche les documents injectés et la tâche, sans appel API")
    args = p.parse_args(argv)

    epreuves = list(args.epreuve)  # "AB" -> ["A", "B"]
    if len(epreuves) > 1 and (args.reference or args.rapports_reference):
        p.error("--reference / --rapport-reference ne s'appliquent qu'à une seule "
                "épreuve : précisez --epreuve A ou --epreuve B")
    if args.sans_rapports and args.rapports_reference:
        p.error("--sans-rapports et --rapport-reference sont incompatibles")

    commandes = []
    for ep in epreuves:
        commande = _construire_commande(ep, args)
        _verifier(commande, p)
        commandes.append(commande)

    for commande in commandes:
        if args.dry_run:
            _dry_run(commande)
            continue
        generer_sujet(
            commande,
            provider_name=args.provider,
            max_tokens=args.max_tokens,
            effort=args.effort,
            suffixe=args.suffixe,
        )
    if args.dry_run:
        print("(dry-run : aucun appel API)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
