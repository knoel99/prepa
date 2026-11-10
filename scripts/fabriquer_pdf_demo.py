#!/usr/bin/env python3
"""Fabrique les petits PDF de démonstration versionnés (fixtures du catalogue).

Écrivain PDF minimal en pure stdlib (pas de reportlab) : une page A4, texte Helvetica
en WinAnsi (accents français OK). Ces PDF ne servent qu'à démontrer le parcours
« consulter le PDF » du site — le contenu réel de démo vit dans les .md jumeaux.

    python scripts/fabriquer_pdf_demo.py    # (ré)écrit les .pdf dans les fixtures
"""

from __future__ import annotations

from pathlib import Path

FIXTURES = Path(__file__).resolve().parent.parent / "apps/api/catalog/fixtures/demo"


def _echapper(texte: str) -> bytes:
    """Texte d'un opérateur Tj : WinAnsi (latin-1) avec parenthèses/backslash échappés."""
    brut = texte.encode("latin-1", errors="replace")
    return brut.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


def fabriquer_pdf(lignes: list[str]) -> bytes:
    """Un PDF A4 d'une page listant `lignes` (la 1re en gros corps, le reste en texte)."""
    contenu = [b"BT /F1 18 Tf 72 770 Td"]
    contenu.append(b"(" + _echapper(lignes[0]) + b") Tj")
    contenu.append(b"/F1 11 Tf 0 -30 Td")
    for ligne in lignes[1:]:
        contenu.append(b"(" + _echapper(ligne) + b") Tj 0 -16 Td")
    contenu.append(b"ET")
    flux = b"\n".join(contenu)

    objets = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        b"<< /Length " + str(len(flux)).encode() + b" >>\nstream\n" + flux + b"\nendstream",
    ]

    corps = [b"%PDF-1.4\n"]
    positions = []
    for n, obj in enumerate(objets, start=1):
        positions.append(sum(len(p) for p in corps))
        corps.append(str(n).encode() + b" 0 obj\n" + obj + b"\nendobj\n")
    xref_pos = sum(len(p) for p in corps)

    xref = [b"xref\n0 " + str(len(objets) + 1).encode() + b"\n0000000000 65535 f \n"]
    for pos in positions:
        xref.append(f"{pos:010d} 00000 n \n".encode())
    fin = (
        b"trailer\n<< /Size "
        + str(len(objets) + 1).encode()
        + b" /Root 1 0 R >>\nstartxref\n"
        + str(xref_pos).encode()
        + b"\n%%EOF\n"
    )
    return b"".join(corps) + b"".join(xref) + fin


PDFS = {
    "sujet_demo_mp_maths-a_2024.pdf": [
        "Épreuve de Mathématiques A - Démo MP 2024",
        "",
        "Ce PDF est un document de DÉMONSTRATION du site Sujets et corrigés.ai.",
        "Il illustre le parcours « consulter le sujet en PDF ».",
        "",
        "Le sujet complet (avec les formules rendues en LaTeX) est",
        "disponible dans l'onglet Sujet de la page de l'épreuve.",
        "",
        "Problème : autour des matrices de Gram et des projections",
        "orthogonales dans un espace euclidien.",
    ],
    "rapport_demo_mp_maths-a_2024.pdf": [
        "Rapport du jury - Démo MP 2024 (Maths A)",
        "",
        "Ce PDF est un document de DÉMONSTRATION du site Sujets et corrigés.ai.",
        "",
        "Le rapport complet est disponible dans l'onglet Rapport",
        "de la page de l'épreuve, en version texte copiable.",
    ],
    "sujet_demo_mp_physique_2023.pdf": [
        "Épreuve de Physique - Démo MP 2023",
        "",
        "Ce PDF est un document de DÉMONSTRATION du site Sujets et corrigés.ai.",
        "",
        "Problème : oscillateurs couplés et modes propres,",
        "puis analogie électrique (circuits LC couplés).",
    ],
}


def main() -> int:
    FIXTURES.mkdir(parents=True, exist_ok=True)
    for nom, lignes in PDFS.items():
        chemin = FIXTURES / nom
        chemin.write_bytes(fabriquer_pdf(lignes))
        print(f"  ✓ {chemin.relative_to(FIXTURES.parent.parent)} ({chemin.stat().st_size} o)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
