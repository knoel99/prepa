"""Découpage des rapports de jury communs (Mines-Ponts, ATS 2026) : fonctions pures."""

from __future__ import annotations

import pytest

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug
from bellecopie.corpus.rapports_communs import (
    AGREG_MATHS_2025,
    ATS_2026,
    INSP_2025,
    INSP_2026,
    MINES_PONTS_2026,
    Signet,
    pages_extrait,
    plage_section,
    trouver,
)

SIGNETS = [
    Signet(1, "Mot du directeur", 4),
    Signet(2, "Mathématiques", 6),
    Signet(3, "Remarques générales et conseils", 6),
    Signet(3, "Mathématiques 1 - filière PC", 8),
    Signet(3, "Mathématiques 2 - filière PC", 9),
    Signet(2, "Français", 12),
    Signet(2, "Annexes", 14),
    Signet(2, "Mathématiques 1 PC", 14),
    Signet(2, "Français", 16),
]


def test_ancre_distingue_le_corps_de_l_annexe():
    assert trouver(SIGNETS, "Français") == 5
    assert trouver(SIGNETS, "Annexes » Français") == 8
    assert trouver(SIGNETS, "Mathématiques » Remarques générales et conseils") == 2
    with pytest.raises(ValueError):
        trouver(SIGNETS, "Physique")


def test_fin_de_section_selon_la_position_du_titre_suivant():
    i = trouver(SIGNETS, "Mathématiques 1 - filière PC")
    # Titre suivant en haut de page : la section s'arrête à la page d'avant.
    assert plage_section(SIGNETS, i, 20, {4: True}) == (8, 8)
    # Titre suivant en milieu de page : la fin de la section est sur cette page.
    assert plage_section(SIGNETS, i, 20, {4: False}) == (8, 9)
    # Dernier signet : jusqu'à la fin du document.
    assert plage_section(SIGNETS, 8, 20, {}) == (16, 20)


def test_extrait_avec_page_de_garde_sans_doublon():
    pages = pages_extrait(
        SIGNETS,
        (
            "Mathématiques » Remarques générales et conseils",
            "Mathématiques 1 - filière PC",
            "Annexes » Mathématiques 1 PC",
        ),
        20,
        {},
    )
    assert pages == [1, 6, 7, 8, 14, 15]


def test_tables_couvrent_les_epreuves_du_registre():
    registre = {
        slug(e.concours, e.filiere, e.matiere, e.annee): e
        for e in BANQUES_EXTERNES
        if e.annee == 2026 and e.concours in ("Mines-Ponts", "ATS")
    }
    mines = {s for s, e in registre.items() if e.concours == "Mines-Ponts"}
    # Le Français Mines-Ponts a son propre rapport (pas d'extrait du rapport commun).
    assert set(MINES_PONTS_2026) == mines - {"mines-ponts_mp-mpi-pc-psi_francais_2026"}
    # Génie civil ATS : « Rapport non disponible pour la session 2026 ».
    ats = {s for s, e in registre.items() if e.concours == "ATS" and e.rapport_url}
    assert set(ATS_2026) == ats
    assert "ats_ats_genie-civil_2026" not in ats


@pytest.mark.parametrize("annee, table", [(2025, INSP_2025), (2026, INSP_2026)])
def test_insp_couvre_les_epreuves_externes_de_la_voie_generale(annee, table):
    registre = {
        slug(e.concours, e.filiere, e.matiere, e.annee)
        for e in BANQUES_EXTERNES
        if e.concours == "INSP" and e.filiere == "Externe" and e.annee == annee
    }
    assert set(table) == registre
    plages = [p for plages in table.values() for p in plages]
    assert all(debut <= fin for debut, fin in plages)
    assert sorted(plages) == plages  # épreuves dans l'ordre, sans chevauchement
    assert all(a[1] < b[0] for a, b in zip(plages, plages[1:], strict=False))


def test_agreg_maths_2025_couvre_les_epreuves_du_registre():
    epreuves = [
        e
        for e in BANQUES_EXTERNES
        if e.concours == "Agrégation" and e.annee == 2025 and e.filiere == "Maths"
    ]
    registre = {slug(e.concours, e.filiere, e.matiere, e.annee) for e in epreuves}
    assert set(AGREG_MATHS_2025) == registre
    # Un seul rapport commun aux deux épreuves écrites (160 p., à découper).
    assert len({e.rapport_url for e in epreuves}) == 1
    plages = [p for plages in AGREG_MATHS_2025.values() for p in plages]
    assert all(debut <= fin for debut, fin in plages)
    assert sorted(plages) == plages  # épreuves dans l'ordre, sans chevauchement
    assert all(a[1] < b[0] for a, b in zip(plages, plages[1:], strict=False))


# --- Sur un PDF synthétique (PyMuPDF, extra `ocr`) ---


def _pdf_synthetique(chemin):
    """5 pages A4 (842 pt). Titres : Alpha p2 y=70 (haut), Beta p3 y=300 (milieu), Gamma p4
    y=112 (sous le seuil de haut de page), Delta p5 y=60 mais signet pointé par erreur p4."""
    fitz = pytest.importorskip("fitz")
    doc = fitz.open()
    titres = {
        1: [],
        2: [(70, "Section Alpha")],
        3: [(300, "Section Beta")],
        4: [(112, "Section Gamma")],
        5: [(60, "Section Delta")],
    }
    for n in range(1, 6):
        page = doc.new_page(width=595, height=842)
        page.insert_text((60, 52), f"texte courant page {n}", fontsize=9)
        for y, t in titres[n]:
            page.insert_text((60, y), t, fontsize=14)
    doc.set_toc(
        [
            [1, "Section Alpha", 2],
            [1, "Section Beta", 3],
            [1, "Section Gamma", 4],
            [1, "Section Delta", 4],  # signet erroné : le titre est p.5
        ]
    )
    doc.save(chemin)
    doc.close()
    return chemin


def test_titre_a_112_pt_n_est_pas_un_haut_de_page(tmp_path):
    fitz = pytest.importorskip("fitz")
    from bellecopie.corpus.rapports_communs import _signets_et_positions

    with fitz.open(_pdf_synthetique(tmp_path / "s.pdf")) as doc:
        signets, en_haut = _signets_et_positions(doc)
    assert [s.page for s in signets] == [2, 3, 4, 5]  # Delta corrigé de p.4 à p.5
    assert en_haut == {0: True, 1: False, 2: False, 3: True}
    # Beta commence en milieu de p.3 : Alpha déborde sur p.3. Gamma (y=112) n'est pas en
    # haut de page : Beta déborde sur p.4.
    assert pages_extrait(signets, ("Section Alpha",), 5, en_haut) == [1, 2, 3]
    assert pages_extrait(signets, ("Section Beta",), 5, en_haut) == [1, 3, 4]
    # Delta en haut de p.5 : Gamma s'arrête p.4 (le signet erroné p.4 n'ajoute rien).
    assert pages_extrait(signets, ("Section Gamma",), 5, en_haut) == [1, 4]


def test_signet_decale_cherche_sur_les_pages_voisines_sinon_avertit(tmp_path):
    fitz = pytest.importorskip("fitz")
    from bellecopie.corpus.rapports_communs import _signets_et_positions

    chemin = _pdf_synthetique(tmp_path / "s.pdf")
    with fitz.open(chemin) as doc:
        doc.set_toc([[1, "Section Delta", 3], [1, "Titre fantôme", 3]])
        with pytest.warns(UserWarning, match="Titre fantôme"):
            signets, en_haut = _signets_et_positions(doc)
    assert signets[0].page == 5 and signets[0].y is not None  # trouvé deux pages plus loin
    assert signets[1].page == 3 and en_haut[1] is False


def test_rognage_de_la_premiere_et_de_la_derniere_page(tmp_path):
    fitz = pytest.importorskip("fitz")
    from bellecopie.corpus.rapports_communs import (
        _signets_et_positions,
        extraire,
        rognages_extrait,
    )

    source = _pdf_synthetique(tmp_path / "s.pdf")
    with fitz.open(source) as doc:
        signets, en_haut = _signets_et_positions(doc)
    rg = rognages_extrait(signets, ("Section Beta",), 5, en_haut)
    # Début p.3 à partir du titre (y=300), fin p.4 juste avant Gamma (y=112).
    assert set(rg) == {3, 4}
    assert 280 < rg[3][0] < 300 and rg[3][1] is None
    assert rg[4][0] is None and 90 < rg[4][1] < 112

    sortie = tmp_path / "extrait.pdf"
    extraire(source, [1, 3, 4], sortie, rg)
    with fitz.open(sortie) as ex:
        assert ex.page_count == 3
        assert ex[0].rect.height == pytest.approx(842)  # page de garde intacte
        assert ex[1].rect.height == pytest.approx(842 - rg[3][0])
        assert ex[2].rect.height == pytest.approx(rg[4][1])


def test_page_commune_jamais_rognee():
    from bellecopie.corpus.rapports_communs import rognages_extrait

    signets = [
        Signet(2, "Physique", 6, 65),
        Signet(3, "Remarques générales", 6, 104),
        Signet(3, "Physique 1 - filière X", 7, 300),
        Signet(3, "Physique 2 - filière X", 8, 400),
    ]
    en_haut = {0: True, 1: False, 2: False, 3: False}
    rg = rognages_extrait(
        signets, ("Physique » Remarques générales", "Physique 1 - filière X"), 20, en_haut
    )
    # Remarques p.6-7 (communes, entières) ; Physique 1 p.7-8 : p.7 reste entière.
    assert 6 not in rg and 7 not in rg
    assert rg[8] == (None, pytest.approx(396))
