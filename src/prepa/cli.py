"""Interface en ligne de commande.

Sous-commandes :
  prepa corriger     — génère un corrigé ancré sur le rapport du jury et les programmes.
  prepa generer-sujet — génère un sujet d'entraînement inédit avec corrigé et notice.

Exemples :

    prepa corriger \\
        --sujet   rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \\
        --rapport rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \\
        --programme programmes/programme_mpsi_maths.md \\
        --programme programmes/programme_mp_maths.md \\
        --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \\
        --provider opus

    prepa generer-sujet \\
        --programme programmes/programme_mpsi_maths.md \\
        --programme programmes/programme_mp_maths.md \\
        --concours X-ENS --filiere MP --matiere Maths --annee 2024 \\
        --theme "réduction des endomorphismes" --niveau "intermédiaire" \\
        --provider opus --effort high
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import Commande, Epreuve, corriger, generer_sujet


def _add_provider_args(parser: argparse.ArgumentParser) -> None:
    """Ajoute les arguments communs provider / effort / max-tokens / suffixe."""
    parser.add_argument(
        "--provider",
        default="opus",
        choices=["opus", "opus-fast", "fable"],
        help="modèle Anthropic (défaut : opus ; opus-fast = Opus 4.8 en mode priorité)",
    )
    parser.add_argument(
        "--effort",
        default="high",
        choices=["low", "medium", "high", "xhigh", "max"],
        help="profondeur de réflexion (défaut : high ; max pour les sujets durs)",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=128_000,
        help="jetons de sortie (streamé) ; montez vers 128000 si la sortie est tronquée",
    )
    parser.add_argument(
        "--suffixe",
        default="",
        help="suffixe ajouté aux noms de sortie (ex. _medium) — évite les collisions en "
             "runs parallèles et désactive l'écriture dans runs.jsonl",
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prepa",
        description="Pipeline de corrigés et de sujets d'entraînement pour les concours de prépa.",
    )
    subparsers = parser.add_subparsers(dest="commande", metavar="COMMANDE")

    # ── corriger ─────────────────────────────────────────────────────────────
    p_corriger = subparsers.add_parser(
        "corriger",
        help="génère un corrigé ancré sur le rapport du jury",
        description="Génère un corrigé détaillé ancré sur le rapport de jury et les programmes.",
    )
    p_corriger.add_argument("--sujet", type=Path, required=True, help="PDF du sujet")
    p_corriger.add_argument(
        "--rapport", type=Path, default=None,
        help="PDF du rapport de jury (optionnel : ablation sans rapport)",
    )
    p_corriger.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="PDF ou .md d'un programme officiel (répétable : MPSI puis MP)",
    )
    p_corriger.add_argument("--concours", required=True, help="ex. X-ENS")
    p_corriger.add_argument("--filiere", required=True, help="ex. MP")
    p_corriger.add_argument("--matiere", required=True, help='ex. "Maths A"')
    p_corriger.add_argument("--annee", type=int, required=True, help="ex. 2022")
    _add_provider_args(p_corriger)

    # ── generer-sujet ────────────────────────────────────────────────────────
    p_sujet = subparsers.add_parser(
        "generer-sujet",
        help="génère un sujet d'entraînement inédit avec son corrigé et sa notice",
        description="Génère un sujet d'entraînement inédit, son corrigé et sa notice pédagogique.",
    )
    p_sujet.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="PDF ou .md d'un programme officiel (répétable : MPSI puis MP)",
    )
    p_sujet.add_argument("--concours", required=True, help="ex. X-ENS")
    p_sujet.add_argument("--filiere", required=True, help="ex. MP")
    p_sujet.add_argument("--matiere", required=True, help='ex. Maths')
    p_sujet.add_argument(
        "--annee", type=int, required=True,
        help="année de session fictive affichée sur le sujet (les programmes restent "
             "ceux passés via --programme)",
    )
    p_sujet.add_argument(
        "--theme",
        action="append",
        default=[],
        dest="themes",
        metavar="THEME",
        help="thème à couvrir (répétable, ex. --theme 'séries de Fourier')",
    )
    p_sujet.add_argument(
        "--niveau",
        default=None,
        help="niveau de difficulté cible (ex. 'intermédiaire', 'difficile')",
    )
    p_sujet.add_argument(
        "--nb-questions",
        type=int,
        default=None,
        dest="nb_questions",
        help="nombre approximatif de questions",
    )
    p_sujet.add_argument(
        "--reference",
        type=Path,
        action="append",
        default=[],
        dest="references",
        metavar="PDF",
        help="sujet de référence pour calibrer le style (répétable)",
    )
    p_sujet.add_argument(
        "--rapport-reference",
        type=Path,
        action="append",
        default=[],
        dest="rapports_reference",
        metavar="PDF",
        help="rapport de jury de référence pour calibrer le niveau (répétable)",
    )
    p_sujet.add_argument(
        "--consigne",
        action="append",
        default=[],
        dest="consignes",
        metavar="TEXTE",
        help="consigne spécifique ajoutée à la tâche (répétable, ex. thème à éviter)",
    )
    _add_provider_args(p_sujet)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.commande is None:
        parser.print_help()
        return 1

    if args.commande == "corriger":
        fichiers = [args.sujet, *args.programmes] + ([args.rapport] if args.rapport else [])
        for chemin in fichiers:
            if not chemin.exists():
                parser.error(f"Fichier introuvable : {chemin}")
        epreuve = Epreuve(
            concours=args.concours,
            filiere=args.filiere,
            matiere=args.matiere,
            annee=args.annee,
            sujet=args.sujet,
            rapport=args.rapport,
            programmes=args.programmes,
        )
        corriger(
            epreuve,
            provider_name=args.provider,
            max_tokens=args.max_tokens,
            effort=args.effort,
            suffixe=args.suffixe,
        )

    elif args.commande == "generer-sujet":
        fichiers = [*args.programmes, *args.references, *args.rapports_reference]
        for chemin in fichiers:
            if not chemin.exists():
                parser.error(f"Fichier introuvable : {chemin}")
        commande = Commande(
            concours=args.concours,
            filiere=args.filiere,
            matiere=args.matiere,
            annee=args.annee,
            programmes=args.programmes,
            themes=args.themes,
            niveau=args.niveau,
            nb_questions=args.nb_questions,
            references=args.references,
            rapports_reference=args.rapports_reference,
            consignes=args.consignes,
        )
        generer_sujet(
            commande,
            provider_name=args.provider,
            max_tokens=args.max_tokens,
            effort=args.effort,
            suffixe=args.suffixe,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
