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


def test_lignes_ne_fusionnent_pas_avec_vert_ni_left():
    """Deux lignes corps (~13,5 pt) restent séparées malgré \\vert / \\left.

    Reproduit le bug qui produisait ``lpuoilyanpopmliqiaulev`` à partir de
    ``lui applique`` + ``polynomial``.
    """
    from bellecopie.conversion.copies_pdf import _attacher, _lignes, _rendre_ligne

    def ligne(y: float, texte: str, *, nom: str = "texte") -> list[Atome]:
        x = 62.4
        out = []
        for ch in texte:
            w = 5.5
            out.append(Atome(x, y - 8, x + w, y + 2, y, 10.9, ch, "texte", nom))
            x += w
        return out

    # Ligne 1 : « lui applique » + barre de norme ; ligne 2 : « polynomial »
    haut = ligne(316.8, "lui applique")
    haut.append(Atome(200, 308, 206, 320, 316.8, 10.9, r"\vert", "maths", "vert"))
    haut.append(Atome(220, 308, 230, 320, 316.8, 10.9, r"\left(", "maths", "left"))
    haut.append(Atome(240, 308, 246, 320, 316.8, 10.9, "(", "maths", "parenleft"))
    bas = ligne(330.4, "polynomial")
    groupes = _lignes(haut + bas)
    assert len(groupes) == 2, f"attendu 2 lignes, obtenu {len(groupes)}"
    rendu1, _ = _rendre_ligne(_attacher(sorted(groupes[0], key=lambda a: a.x0)))
    rendu2, _ = _rendre_ligne(_attacher(sorted(groupes[1], key=lambda a: a.x0)))
    joint = rendu1 + rendu2
    assert "lpuoily" not in joint
    assert "lui" in rendu1 and "applique" in rendu1
    assert "polynomial" in rendu2


def _mot(x: float, base: float, texte: str, taille: float, genre: str = "texte") -> list[Atome]:
    out = []
    for ch in texte:
        largeur = 0.5 * taille
        haut, bas = base - 0.7 * taille, base + 0.2 * taille
        out.append(Atome(x, haut, x + largeur, bas, base, taille, ch, genre, ch))
        x += largeur
    return out


def test_petit_texte_de_figure_ne_s_entrelace_pas():
    """Deux lignes d'étiquette TikZ (6 pt, 7 pt d'écart) restent deux lignes.

    Reproduit « éAleRcNtroapffihonrsèpseur » (Agro-Véto TB biotechnologies, fig. 8) :
    la tolérance des indices (7 pt) les fusionnait, puis le tri par x mêlait les lettres.
    """
    from bellecopie.conversion.copies_pdf import _attacher, _lignes, _rendre_ligne

    corps = _mot(60, 100, "Texte courant de la page qui fixe le corps.", 10.9)
    haut = _mot(200, 263.5, "ARN affins purifiés", 6.0, "gras")
    bas = _mot(195, 270.5, "électrophorèse (doc. 7)", 6.0, "gras")
    groupes = _lignes(corps + haut + bas)
    rendus = [_rendre_ligne(_attacher(sorted(g, key=lambda a: a.x0)))[0] for g in groupes]
    assert len(groupes) == 3, rendus
    assert "ARN" in rendus[1] and "électrophorèse" in rendus[2]


def test_petit_texte_decale_de_deux_encadres():
    """Deux encadrés côte à côte, lignes décalées de 3,3 pt : une ligne par base."""
    from bellecopie.conversion.copies_pdf import _lignes

    corps = _mot(60, 100, "Texte courant de la page qui fixe le corps, assez long.", 10.9)
    gauche = _mot(100, 276.1, "cytoplasme de l'ovocyte", 5.6)
    droite = _mot(300, 279.4, "chez des genres libres", 5.6)
    groupes = _lignes(corps + gauche + droite)
    textes = sorted("".join(a.texte for a in sorted(g, key=lambda a: a.x0)) for g in groupes)
    assert "cytoplasmedel'ovocyte" in [t.replace(" ", "") for t in textes]
    assert "chezdesgenreslibres" in [t.replace(" ", "") for t in textes]


def test_indices_restent_sur_leur_ligne():
    """Une ligne de taille courante garde ses indices et exposants (7 pt d'écart)."""
    from bellecopie.conversion.copies_pdf import _lignes

    ligne = _mot(60, 200, "Soit x tel que", 10.9)
    exposant = _mot(140, 195.5, "2", 7.6, "maths")
    indice = _mot(150, 203, "max", 7.6)
    assert len(_lignes(ligne + exposant + indice)) == 1


def test_accent_large_coiffe_la_lettre_au_dessus_de_sa_base():
    """``\\widehat`` CMEX : sa base PDF est ~0,8 em sous la lettre qu'il coiffe.

    Mesuré sur Mines-Ponts PC physique 2 : chapeau base 188,4, ``e`` base 179,4,
    ligne suivante (« origine ») base 192,9. L'ancienne règle coiffait ``gi``.
    """
    from bellecopie.conversion.copies_pdf import _accents

    chapeau = Atome(273.4, 178.7, 279.5, 189.6, 188.4, 10.9, r"\widehat", "maths", "hatwide")
    e = Atome(273.3, 170.8, 278.4, 181.8, 179.4, 10.9, "e", "maths", "e")
    indice = Atome(278.4, 174.8, 282.3, 182.7, 181.0, 8.0, "z", "maths", "z")
    g = Atome(273.6, 184.4, 279.0, 195.3, 192.9, 10.9, "g", "texte", "g")
    i = Atome(279.0, 184.4, 282.0, 195.3, 192.9, 10.9, "i", "texte", "i")
    sortie = _accents([chapeau, e, indice, g, i])
    textes = sorted(a.texte for a in sortie)
    assert r"\widehat{e}" in textes
    assert "g" in textes and "i" in textes and "z" in textes


def test_point_sur_la_ligne_de_base_de_sa_lettre():
    """``\\dot{r}`` : l'accent partage la ligne de base de ``r`` (lettre sans hampe).

    Avant, le point restait seul après sa lettre : ``r\\dot \\vec{e}_{r}``.
    """
    from bellecopie.conversion.copies_pdf import _accents

    r = Atome(100.0, 92.0, 104.6, 101.0, 100.0, 10.9, "r", "maths", "r")
    point = Atome(101.0, 91.0, 104.0, 101.0, 100.0, 10.9, r"\dot", "maths", "dotaccent")
    voisin = Atome(106.0, 92.0, 111.0, 101.0, 100.0, 10.9, "e", "maths", "e")
    textes = sorted(a.texte for a in _accents([r, point, voisin]))
    assert textes == [r"\dot{r}", "e"]


def test_fleche_de_vecteur_sur_une_majuscule():
    """``\\vec{E}`` : sur une lettre haute, la flèche est remontée de ~2,8 pt.

    Mesuré sur Mines-Ponts PC physique 2. Avant : ``E\\vec(M)``, que KaTeX rend
    avec la flèche sur la parenthèse.
    """
    from bellecopie.conversion.copies_pdf import _accents

    e = Atome(100.0, 90.0, 107.0, 101.0, 100.0, 10.9, "E", "maths", "E")
    fleche = Atome(101.5, 88.0, 107.0, 97.0, 97.2, 10.9, r"\vec", "maths", "vector")
    parenthese = Atome(108.0, 90.0, 112.0, 103.0, 100.0, 10.9, "(", "maths", "parenleft")
    textes = sorted(a.texte for a in _accents([e, fleche, parenthese]))
    assert textes == ["(", r"\vec{E}"]


def test_vecteur_sur_une_lettre_deja_pointee():
    """``\\vec{\\dot{v}}`` : la flèche trouve la lettre déjà coiffée du point.

    Avant : ``m\\vec\\dot{v}``, refusé par KaTeX (``\\vec`` sans argument).
    """
    from bellecopie.conversion.copies_pdf import _accents

    v = Atome(100.0, 92.0, 105.0, 101.0, 100.0, 10.9, "v", "maths", "v")
    point = Atome(101.0, 91.0, 104.0, 101.0, 100.0, 10.9, r"\dot", "maths", "dotaccent")
    fleche = Atome(100.0, 88.0, 105.5, 97.0, 99.0, 10.9, r"\vec", "maths", "vector")
    textes = [a.texte for a in _accents([fleche, point, v])]
    assert textes in ([r"\vec{\dot{v}}"], [r"\dot{\vec{v}}"])
