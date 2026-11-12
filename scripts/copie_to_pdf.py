"""Convertit une copie IA Markdown en PDF en préservant les équations.

Pas besoin de réécrire quoi que ce soit en LaTeX : les copies sont déjà du Markdown
avec les maths en LaTeX ($...$ et $$...$$). Pandoc lit le Markdown tel quel et confie
les formules à un moteur LaTeX qui les typographie. La prose reste du Markdown ; seules
les équations passent par LaTeX.

Le script essaie les moteurs dans l'ordre et bascule sur le premier qui fonctionne
(lualatex/xelatex offrent un meilleur Unicode ; pdflatex est le plus largement compatible).

Usage :
    python scripts/copie_to_pdf.py data/generated/copies/copie_x-ens_mp_maths-a_2022_fable.md
    python scripts/copie_to_pdf.py            # toutes les data/generated/copies/copie_*.md
    # options : --engine pdflatex|lualatex|xelatex   --out chemin.pdf (une seule source)

Prérequis : pandoc + un moteur LaTeX (pdflatex suffit ; texlive-latex-extra recommandé).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

# Ordre d'essai par défaut (Unicode d'abord, repli pdflatex).
ENGINES = ["lualatex", "xelatex", "pdflatex"]


def header_for(engine: str) -> str:
    """En-tête LaTeX : packages maths ; lmodern seulement sous pdflatex (Type1)."""
    lignes = [r"\usepackage{amsmath,amssymb}", r"\setlength{\emergencystretch}{3em}"]
    if engine == "pdflatex":
        lignes.insert(1, r"\usepackage{lmodern}")
    return "\n".join(lignes) + "\n"


def run_pandoc(md: Path, pdf: Path, engine: str) -> tuple[bool, str]:
    header = pdf.with_suffix(".header.tex")
    header.write_text(header_for(engine), encoding="utf-8")
    titre = md.stem.replace("copie_", "").replace("corrige_", "").replace("_", " ")
    cmd = [
        "pandoc",
        str(md),
        "-o",
        str(pdf),
        f"--pdf-engine={engine}",
        "--include-in-header",
        str(header),
        "-V",
        "geometry:margin=2.2cm",
        "-V",
        "colorlinks=true",
        "-V",
        "linkcolor=black",
        "-M",
        f"title={titre}",
        "--highlight-style=tango",
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
        return r.returncode == 0, r.stderr
    finally:
        header.unlink(missing_ok=True)


def convertir(md: Path, pdf: Path, engines: list[str]) -> bool:
    derniere_err = ""
    for engine in engines:
        if not shutil.which(engine):
            continue
        ok, err = run_pandoc(md, pdf, engine)
        if ok:
            print(f"  {md.name} -> {pdf.name}  ({engine})")
            return True
        derniere_err = err
    print(f"  ÉCHEC {md.name} :\n{derniere_err.strip()[-600:]}", file=sys.stderr)
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description="Copie IA Markdown -> PDF (équations préservées).")
    ap.add_argument(
        "sources",
        nargs="*",
        type=Path,
        help="fichiers .md (défaut : data/generated/copies/copie_*.md + legacy corrige_*.md)",
    )
    ap.add_argument("--engine", choices=ENGINES, help="forcer un moteur (défaut : auto)")
    ap.add_argument("--out", type=Path, help="PDF de sortie (si une seule source)")
    args = ap.parse_args()

    if not shutil.which("pandoc"):
        raise SystemExit("pandoc introuvable. Installez-le : sudo apt install pandoc")

    if args.sources:
        sources = args.sources
    else:
        # Copies courantes (copie_*) + héritées (corrige_*), hors fichiers d'audit (analyse_*).
        from bellecopie.config import COPIES_DIR

        d = COPIES_DIR
        sources = sorted(p for pfx in ("copie_", "corrige_") for p in d.glob(f"{pfx}*.md"))
    if not sources:
        raise SystemExit("Aucune copie .md à convertir.")
    if args.out and len(sources) != 1:
        raise SystemExit("--out exige exactement une source.")

    engines = [args.engine] if args.engine else ENGINES
    if not any(shutil.which(e) for e in engines):
        raise SystemExit(
            "Aucun moteur LaTeX trouvé. Installez par ex. : "
            "sudo apt install texlive-latex-base texlive-latex-extra"
        )

    print(f"Moteurs essayés : {', '.join(e for e in engines if shutil.which(e))}")
    n_ok = 0
    for md in sources:
        if not md.exists():
            print(f"  ignoré (introuvable) : {md}", file=sys.stderr)
            continue
        pdf = args.out if args.out else md.with_suffix(".pdf")
        n_ok += convertir(md, pdf, engines)
    print(f"{n_ok}/{len(sources)} converti(s).")
    return 0 if n_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
