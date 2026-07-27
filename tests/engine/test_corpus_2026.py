"""Tests du nommage des épreuves 2026 et du choix de programme par filière — hors-ligne."""

from __future__ import annotations

from bellecopie.corpus import millesime
from bellecopie.corpus.index import chemins_epreuve


def test_nommage_des_epreuves_hors_mp_historique():
    """Chaque nouvelle épreuve 2026 doit viser le fichier réellement téléchargé."""
    attendus = {
        "Maths A": "x-ens_mp_maths_2026/2026_MP-MPI_SUJET_MATHS_A_X.pdf",
        "Physique et SI": "x_mp_phys-si/2026_MP_SUJET_PHYS_SI_X.pdf",
        "Informatique B": "x_info-b/2026_MP-PC-PSI_SUJET_INFO_B_X.pdf",
        "Informatique C": "x_mpi_info/2026_MPI_SUJET_INFO_C_X.pdf",
        "Physique MPI": "x_mpi_physique/2026_MPI_SUJET_PHYSIQUE_X.pdf",
        "Maths PC": "x-ens_pc_maths_2026/2026_PC_SUJET_MATHS_X.pdf",
        # Codes déjà lettrés (PHYSIQUE_A) : pas de suffixe « _X ».
        "Physique A": "x-ens_pc_physique_2026/2026_PC_SUJET_PHYSIQUE_A.pdf",
        "Chimie A": "x-ens_pc_chimie_2026/2026_PC_SUJET_CHIMIE_A.pdf",
    }
    for matiere, fin in attendus.items():
        assert chemins_epreuve(matiere, 2026).sujet.as_posix().endswith(fin), matiere


def test_programme_suit_la_filiere(monkeypatch):
    """PC tire (pcsi, pc), MPI tire (mp2i, mpi) ; une filière inconnue retombe sur MP."""
    # Tout niveau demandé est réputé disponible : aucun repli ne se déclenche, la liste
    # renvoyée est donc exactement le couple (sup, spé) de la filière.
    monkeypatch.setattr(millesime, "_resoudre", lambda level, code, y: f"{level}_{code}")

    assert millesime.programme_pour_annee(2026, "Maths PC", "PC") == ["pcsi_maths", "pc_maths"]
    assert millesime.programme_pour_annee(2026, "Informatique C", "MPI") == [
        "mp2i_info",
        "mpi_info",
    ]
    assert millesime.programme_pour_annee(2026, "Maths A", "XYZ") == ["mpsi_maths", "mp_maths"]


def test_info_b_prend_le_tronc_commun():
    """Info B est l'épreuve commune MP-PC-PSI : programme de tronc commun, pas l'option MP."""
    assert millesime._normaliser_matiere("Informatique B") == "info-tc"
    assert millesime._normaliser_matiere("Informatique A") == "info"


def test_repli_filiere_quand_le_niveau_manque(monkeypatch):
    """Faute de programme PCSI de physique, la sup retombe sur la MPSI ; la spé reste PC."""
    connus = {"pc_physique", "mpsi_physique"}
    monkeypatch.setattr(
        millesime,
        "_resoudre",
        lambda level, code, y: f"{level}_{code}" if f"{level}_{code}" in connus else None,
    )
    assert millesime.programme_pour_annee(2026, "Physique A", "PC") == [
        "mpsi_physique",
        "pc_physique",
    ]
