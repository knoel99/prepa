"""Tests du nommage des épreuves 2026 et du choix de programme par filière — hors-ligne."""

from __future__ import annotations

import pytest

from bellecopie.corpus import millesime
from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import annales_anterieures, chemins_epreuve, slug
from bellecopie.corpus.urls import urls_epreuve


def test_francais_x_ens_commun_aux_quatre_filieres(tmp_path, monkeypatch):
    from bellecopie import config

    monkeypatch.setattr(config, "ANNALES_DIR", tmp_path)
    filieres = "MP-MPI-PC-PSI"
    source = chemins_epreuve("Français", 2026, "X-ENS", filieres)
    assert source.sujet == tmp_path / "x-ens_mp-mpi-pc-psi_francais_2026" / "sujet.pdf"
    source.sujet.parent.mkdir()
    source.sujet.touch()
    source.rapport.touch()
    urls = urls_epreuve("X-ENS", filieres, "Français", 2026)
    assert all(urls)
    for filiere in filieres.split("-"):
        assert chemins_epreuve("Français", 2026, "X-ENS", filiere) == source
        assert urls_epreuve("X-ENS", filiere, "Français", 2026) == urls
        assert annales_anterieures("Français", 2027, "X-ENS", filiere) == [source]
    assert urls_epreuve("X", "MP", "Français", 2026) == (None, None)
    assert urls_epreuve("X-ENS", "BCPST", "Français", 2026) == (None, None)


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


def test_banques_hors_x_resolues_au_dossier_telecharge():
    """Hors X, `chemins_epreuve` doit viser exactement le fichier que pose le manifeste
    des banques — sinon la génération ne trouve jamais le sujet téléchargé."""
    assert BANQUES_EXTERNES, "catalogue de banques vide"
    for ep in BANQUES_EXTERNES:
        ce = chemins_epreuve(ep.matiere, ep.annee, ep.concours, ep.filiere)
        extension = "txt" if ep.sujet_format == "html" else "pdf"
        assert ce.sujet.as_posix().endswith(f"{ep.dossier}/sujet.{extension}"), ep
        assert ce.rapport.as_posix().endswith(f"{ep.dossier}/rapport.pdf"), ep


def test_catalogue_sans_collision_de_slug():
    """Deux épreuves de même slug écriraient dans le même fichier : la seconde écraserait
    la première au téléchargement, en silence."""
    slugs = [slug(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES]
    doublons = {s for s in slugs if slugs.count(s) > 1}
    assert not doublons, doublons


def test_modelisation_ccinp_selon_la_filiere():
    """« Modélisation » est de l'ingénierie numérique en PSI/TSI mais de la physique-chimie
    en PC/TPC : l'intitulé long doit gagner sur le préfixe court."""
    assert millesime._normaliser_matiere("Modélisation") == "si"
    assert millesime._normaliser_matiere("Modélisation et ingénierie numérique") == "si"
    assert (
        millesime._normaliser_matiere("Modélisation de systèmes physiques ou chimiques")
        == "physique"
    )


def test_epreuves_sans_programme_officiel():
    """Français / langues : pas de programme injectable, mais pas d'exception non plus."""
    assert millesime.programme_pour_annee(2026, "Français", "MP") == []
    assert millesime.programme_pour_annee(2026, "LV1 Anglais", "PSI") == []


def test_programme_suit_la_filiere(monkeypatch):
    """PC tire (pcsi, pc), MPI tire (mp2i, mpi). Une filière inconnue n'hérite pas de MP."""
    # Tout niveau demandé est réputé disponible : aucun repli ne se déclenche, la liste
    # renvoyée est donc exactement le couple (sup, spé) de la filière.
    monkeypatch.setattr(millesime, "_resoudre", lambda level, code, y: f"{level}_{code}")

    assert millesime.programme_pour_annee(2026, "Maths PC", "PC") == ["pcsi_maths", "pc_maths"]
    assert millesime.programme_pour_annee(2026, "Informatique C", "MPI") == [
        "mp2i_info",
        "mpi_info",
    ]
    with pytest.warns(UserWarning, match="XYZ"):
        assert millesime.programme_pour_annee(2026, "Maths A", "XYZ") == []


def test_codes_matiere_ecg_ect_et_svt():
    assert millesime._normaliser_matiere("Maths approfondies") == "maths-approfondies"
    assert millesime._normaliser_matiere("Maths 2 approfondies") == "maths-approfondies"
    assert millesime._normaliser_matiere("Maths appliquées") == "maths-appliquees"
    assert millesime._normaliser_matiere("ESH") == "esh"
    assert millesime._normaliser_matiere("HGGMC") == "hggmc"
    assert millesime._normaliser_matiere("Management et sciences de gestion") == "management"
    assert millesime._normaliser_matiere("Économie-droit") == "eco-droit"
    assert millesime._normaliser_matiere("SVT") == "svt"
    assert millesime._normaliser_matiere("Biotechnologies") == "biotech"


def test_info_b_prend_le_tronc_commun():
    """Info B est l'épreuve commune MP-PC-PSI : programme de tronc commun, pas l'option MP."""
    assert millesime._normaliser_matiere("Informatique B") == "info-tc"
    assert millesime._normaliser_matiere("Informatique A") == "info"


def test_niveau_manquant_ne_reprend_pas_la_mpsi(monkeypatch):
    """Faute de programme PCSI de physique, on garde la PC et on n'injecte pas la MPSI."""
    connus = {"pc_physique", "mpsi_physique"}
    monkeypatch.setattr(
        millesime,
        "_resoudre",
        lambda level, code, y: f"{level}_{code}" if f"{level}_{code}" in connus else None,
    )
    with pytest.warns(UserWarning, match="pcsi"):
        assert millesime.programme_pour_annee(2026, "Physique A", "PC") == ["pc_physique"]


def test_archives_pc_conservent_les_pdf_historiques_jusqu_au_telechargement(tmp_path, monkeypatch):
    from bellecopie import config
    from bellecopie.corpus.index import chemins_historiques_x

    monkeypatch.setattr(config, "ANNALES_DIR", tmp_path)
    historique = chemins_historiques_x("Maths PC", 2015)
    historique.sujet.parent.mkdir(parents=True)
    historique.sujet.touch()
    chemins = chemins_epreuve("Maths PC", 2015, "X-ENS", "PC")
    assert chemins.sujet == historique.sujet
    courant = tmp_path / "x-ens_pc_maths-pc_2015"
    assert chemins.rapport == courant / "rapport.pdf"
    courant.mkdir()
    (courant / "sujet.pdf").touch()
    assert chemins_epreuve("Maths PC", 2015, "X-ENS", "PC").sujet == courant / "sujet.pdf"


def test_informatique_b_2025_partage_les_documents_entre_trois_filieres(tmp_path, monkeypatch):
    from bellecopie import config
    from bellecopie.corpus.index import chemins_historiques_x

    monkeypatch.setattr(config, "ANNALES_DIR", tmp_path)
    collectif = "MP-PC-PSI"
    cible = tmp_path / "x-ens_mp-pc-psi_informatique-b_2025"
    cible.mkdir()
    (cible / "sujet.pdf").touch()
    ancien = chemins_historiques_x("Informatique B", 2025)
    ancien.rapport.parent.mkdir(parents=True)
    ancien.rapport.touch()
    for voie in (collectif, *collectif.split("-")):
        chemins = chemins_epreuve("Informatique B", 2025, "X-ENS", voie)
        assert chemins.sujet == cible / "sujet.pdf"
        assert chemins.rapport == ancien.rapport
        assert urls_epreuve("X-ENS", voie, "Informatique B", 2025) == urls_epreuve(
            "X-ENS", collectif, "Informatique B", 2025
        )
