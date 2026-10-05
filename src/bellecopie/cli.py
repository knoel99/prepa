"""Interface en ligne de commande — un dispatcher vers les 4 packages fonctionnels.

Sous-commandes :
  bellecopie corpus        — télécharge / vérifie le corpus (corpus.download)
  bellecopie convert       — OCR PDF → Markdown (conversion.ocr)
  bellecopie convertir-copies — lit un PDF de copie LaTeX, sans API (conversion.copies_pdf)
  bellecopie mettre-en-forme — titres, résultat encadré, d romain, SI (conversion.mise_en_forme)
  bellecopie copie         — génère une copie IA (corrigé si rapport du jury injecté)
  bellecopie generer-sujet — génère un sujet d'entraînement inédit (generation.subject)
  bellecopie comparer      — juge et compare deux copies (benchmark.compare)
  bellecopie evaluer       — note une copie sur le barème X (benchmark.grade)
  bellecopie campagne      — benchmark modèle × niveau × effort (benchmark.campaign)
  bellecopie capacite      — benchmark capacité, réponses fermées (benchmark.capacity)
  bellecopie graphiques    — figures de campagne (benchmark.charts)

Exemples :

    bellecopie corpus --status
    bellecopie copie --niveau jury --concours X-ENS --filiere MP --matiere "Maths A" \\
        --annee 2022 --provider opus --effort medium
    bellecopie evaluer --sujet … --rapport …x-ens… --copie … --concours X-ENS …
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def _copie(argv: list[str]) -> int:
    """Génère une copie IA : par niveau de préparation (touriste..jury) ou documents explicites."""
    from . import corpus
    from .benchmark.levels import LEVELS, composer
    from .generation import ExamContext, produce_copy

    p = argparse.ArgumentParser(
        prog="bellecopie copie",
        description="Génère une copie IA (corrigé si le rapport du jury est injecté), "
        "ancrée sur les programmes.",
    )
    p.add_argument(
        "--niveau",
        choices=list(LEVELS),
        help="niveau de préparation de l'IA-candidat (touriste → programme → "
        "annales → jury, cumulatif) ; résout sujet/rapport/programmes via le corpus",
    )
    p.add_argument(
        "--sujet", type=Path, default=None, help="PDF du sujet (défaut : résolu via le corpus)"
    )
    p.add_argument(
        "--rapport",
        type=Path,
        default=None,
        help="PDF du rapport de jury (défaut : résolu via le corpus)",
    )
    p.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="programme officiel (répétable ; défaut : millésime de l'année)",
    )
    p.add_argument("--concours", required=True)
    p.add_argument("--filiere", required=True)
    p.add_argument("--matiere", required=True, help='ex. "Maths A"')
    p.add_argument("--annee", type=int, required=True)
    from .llm import PROVIDERS_CLI

    p.add_argument("--provider", default="opus", choices=PROVIDERS_CLI)
    p.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=128_000)
    p.add_argument("--suffixe", default="")
    p.add_argument(
        "--style",
        default="concours",
        choices=["concours", "cours"],
        help="concours = corrigé style copie de concours (défaut) ; "
        "cours = corrigé de cours détaillé et didactique",
    )
    p.add_argument(
        "--format",
        default="md",
        choices=["md", "latex"],
        help="md = Markdown (défaut) ; latex = document LaTeX complet avec schémas TikZ, "
        "compilé en PDF dans la foulée",
    )
    args = p.parse_args(argv)
    # Le style « cours » écrit dans des fichiers distincts (suffixe _cours) pour ne pas
    # écraser la version concours de la même épreuve.
    style_suf = "_cours" if args.style == "cours" else ""

    # Mode niveau : tout est résolu via le corpus (échelle de connaissance du benchmark).
    if args.niveau:
        plan = composer(args.niveau, args.concours, args.filiere, args.matiere, args.annee)
        ep = plan.epreuve
        if not ep.sujet.exists():
            print(f"  [skip] sujet manquant : {ep.sujet}")
            return 0
        if args.niveau == "jury" and (ep.rapport is None or not ep.rapport.exists()):
            print(f"  [skip] rapport manquant pour le niveau « jury » : {ep.rapport}")
            return 0
        suf = (args.suffixe or f"_{args.niveau}") + style_suf
        produce_copy(
            ep,
            provider_name=args.provider,
            max_tokens=args.max_tokens,
            effort=args.effort,
            suffixe=suf,
            documents=plan.documents,
            brut=plan.brut,
            style=args.style,
            format=args.format,
        )
        return 0

    # Mode documents : explicites, ou résolus via le corpus (programme du millésime).
    sujet = args.sujet
    rapport = args.rapport
    if sujet is None:
        ce = corpus.chemins_epreuve(args.matiere, args.annee)
        sujet = ce.sujet
        if rapport is None:
            rapport = ce.rapport if ce.rapport.exists() else None
    programmes = args.programmes or corpus.programme_pour_annee(
        args.annee, args.matiere, args.filiere
    )

    for chemin in [sujet, *programmes] + ([rapport] if rapport else []):
        if not chemin.exists():
            p.error(f"Fichier introuvable : {chemin}")

    epreuve = ExamContext(
        concours=args.concours,
        filiere=args.filiere,
        matiere=args.matiere,
        annee=args.annee,
        sujet=sujet,
        rapport=rapport,
        programmes=programmes,
    )
    produce_copy(
        epreuve,
        provider_name=args.provider,
        max_tokens=args.max_tokens,
        effort=args.effort,
        suffixe=args.suffixe + style_suf,
        style=args.style,
        format=args.format,
    )
    return 0


_USAGE = (
    "bellecopie <commande> [options]\n\n"
    "Commandes :\n"
    "  corpus         télécharge / vérifie le corpus PDF\n"
    "  convert        OCR PDF → Markdown\n"
    "  convertir-copies  lit des PDF de copies LaTeX → Markdown, sans API\n"
    "  mettre-en-forme  titres, \\boxed, d romain et SI sur un corrigé Markdown\n"
    "  copie          génère une copie IA (--niveau touriste..jury ou documents)\n"
    "  generer-sujet  génère un sujet d'entraînement inédit\n"
    "  comparer       juge et compare deux copies\n"
    "  evaluer        note une copie sur le barème X\n"
    "  campagne       benchmark modèle × niveau × effort\n"
    "  capacite       benchmark capacité (réponses fermées, correction déterministe)\n"
    "  graphiques     figures de campagne\n"
)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(_USAGE)
        return 0

    cmd, rest = argv[0], argv[1:]

    if cmd == "corpus":
        from .corpus import download

        return download.main(rest)
    if cmd == "convert":
        from .conversion import ocr

        return ocr.main(rest)
    if cmd == "convertir-copies":
        from .conversion import copies_pdf

        return copies_pdf.main(rest)
    if cmd == "mettre-en-forme":
        from .conversion.mise_en_forme import main as mettre_en_forme

        return mettre_en_forme(rest)
    if cmd == "copie":
        return _copie(rest)
    if cmd == "generer-sujet":
        from .generation import subject

        return subject.main(rest)
    if cmd == "comparer":
        from .benchmark import compare

        return compare.main(rest)
    if cmd == "evaluer":
        from .benchmark import grade

        return grade.main(rest)
    if cmd == "campagne":
        from .benchmark import campaign

        return campaign.main(rest)
    if cmd == "capacite":
        from .benchmark import capacity

        return capacity.main(rest)
    if cmd == "graphiques":
        from .benchmark import charts

        return charts.main(rest)

    print(f"Commande inconnue : {cmd!r}\n\n{_USAGE}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
