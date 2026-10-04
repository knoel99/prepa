"""Lecture locale des PDF de copies : glyphes, structure, refus d'écraser.

Aucun PDF ni aucun appel réseau. Les fonctions pures suffisent.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from bellecopie.conversion.copies_pdf import (
    Atome,
    _concours,
    _tex_concat,
    controler_structure,
    convertir_fichier,
    latex_glyphe,
    t1_unicode,
)


def test_t1_ligatures_et_tiret():
    assert t1_unicode(28) == "fi"
    assert t1_unicode(30) == "ffi"
    assert t1_unicode(22) == "\u2014"
    assert t1_unicode(0xE9) == "é"
    assert t1_unicode(32) == " "


def test_glyphes_maths():
    assert latex_glyphe("CMEX", "integraltext") == r"\int"
    assert latex_glyphe("MSBM", "R") == r"\mathbb{R}"
    assert latex_glyphe("CMSY", "A") == r"\mathcal{A}"
    assert latex_glyphe("MSBM", "emptyset") == r"\varnothing"
    assert latex_glyphe("CMSY", "emptyset") == r"\emptyset"
    assert latex_glyphe("CMR", "inconnu") == r"\?inconnu"


def test_espace_apres_commande():
    assert _tex_concat(r"\pi", "e", False) == r"\pi e"
    assert _tex_concat(r"\lambda", "t", False) == r"\lambda t"
    assert _tex_concat(r"\sum", "_{n}", False) == r"\sum_{n}"
    assert _tex_concat("x", "y", True) == "x y"


def test_controle_structure():
    md = "# Titre\n\n$\\int_{\\mathbb{R}} f$\n"
    rapport = controler_structure(md)
    assert rapport["titres"] == 1
    assert rapport["formules"] == 1
    assert rapport["ok"] is True


def test_concours_depuis_le_nom():
    nom = "copie_centrale-supelec_pc_physique-1_2026_claude-code_latex.pdf"
    assert _concours(nom) == "centrale-supelec"
    assert _concours("copie_ccinp_mp_maths-1_2026_claude-code_latex.pdf") == "ccinp"


def test_fraction_sur_une_barre():
    """Le numérateur est au-dessus de la barre, le dénominateur en dessous."""
    from bellecopie.conversion.copies_pdf import _barres_et_operateurs

    x = Atome(10, 8, 16, 16, 14, 8, "x", "maths", "x")
    den = Atome(8, 20, 18, 28, 26, 8, "y", "maths", "y")
    hors = Atome(12, 40, 18, 48, 46, 8, "2", "maths", "two")
    produit = _barres_et_operateurs([x, den, hors], [(8, 18, 18)])
    textes = [a.texte for a in produit]
    assert r"\frac{x}{y}" in textes
    assert "2" in textes


def test_ne_pas_ecraser(tmp_path: Path):
    pdf = tmp_path / "copie_x.pdf"
    pdf.write_bytes(b"%PDF")
    dest = tmp_path / "copie_x.md"
    dest.write_text("déjà là\n", encoding="utf-8")
    with pytest.raises(FileExistsError):
        convertir_fichier(pdf, dest)
    assert dest.read_text(encoding="utf-8") == "déjà là\n"
