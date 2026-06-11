"""Interface en ligne de commande.

Exemple (épreuve X-ENS Maths A MP 2022 déjà présente dans rapports-jury/) :

    prepa \\
        --sujet   rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf \\
        --rapport rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf \\
        --programme programmes/programme_mpsi_maths.md \\
        --programme programmes/programme_mp_maths.md \\
        --concours X-ENS --filiere MP --matiere "Maths A" --annee 2022 \\
        --provider opus
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import Epreuve, corriger


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="prepa",
        description="Génère un corrigé détaillé ancré sur le rapport de jury et les programmes.",
    )
    parser.add_argument("--sujet", type=Path, required=True, help="PDF du sujet")
    parser.add_argument("--rapport", type=Path, default=None,
                        help="PDF du rapport de jury (optionnel : ablation sans rapport)")
    parser.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="PDF d'un programme officiel (répétable : MPSI puis MP)",
    )
    parser.add_argument("--concours", required=True, help="ex. X-ENS")
    parser.add_argument("--filiere", required=True, help="ex. MP")
    parser.add_argument("--matiere", required=True, help='ex. "Maths A"')
    parser.add_argument("--annee", type=int, required=True, help="ex. 2022")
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
        help="jetons de sortie (streamé) ; montez vers 128000 si le corrigé est tronqué",
    )
    parser.add_argument(
        "--suffixe",
        default="",
        help="suffixe ajouté au nom de sortie (ex. _medium) — permet des runs parallèles "
             "sans collision ; désactive l'écriture dans runs.jsonl",
    )
    args = parser.parse_args(argv)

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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
