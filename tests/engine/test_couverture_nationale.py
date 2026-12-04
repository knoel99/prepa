"""Une URL, un fichier local et une publication sont trois faits indépendants."""

import json

import pytest

from bellecopie.corpus.banques import EpreuveExterne
from bellecopie.corpus.couverture_nationale import (
    constituer_bilan,
    ecrire_bilan,
    format_declare,
    lignes_couverture,
    publications_locales,
)


def test_html_et_lien_seulement_ne_sont_pas_exclus_du_registre(tmp_path):
    ep = EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2025,
        "https://reseau-scpo.fr/annales-2025",
        sujet_format="html",
    )
    dossier = tmp_path / "iep_1a_questions-contemporaines_2025"
    dossier.mkdir()
    (dossier / "sujet.txt").write_text("Énoncé fidèle")
    lignes = lignes_couverture([ep], {}, tmp_path)
    assert len(lignes) == 1
    assert lignes[0]["format_declare"] == "html_explicite"
    assert lignes[0]["formats_locaux"] == ["txt"]
    assert lignes[0]["etat_corrige"] == "absent"
    seul_lien = EpreuveExterne(
        "ECRICOME",
        "ECG-ECT",
        "Culture générale",
        2026,
        "https://exemple.fr/annales.pdf",
        lien_seulement=True,
    )
    ligne = lignes_couverture([seul_lien], {}, tmp_path)[0]
    assert ligne["lien_seulement"]
    assert ligne["dans_perimetre_postbac"]
    assert ligne["formats_locaux"] == []


def test_sujet_commun_compte_une_fois_et_publication_partielle(tmp_path):
    ep = EpreuveExterne("CCINP", "MP-MPI-PC-PSI", "Anglais", 2026)
    sg = "ccinp_mp-mpi-pc-psi_anglais_2026"
    pub = {sg: {"epreuve": {"annee": 2026}, "brut": True, "guide": False}}
    lignes = lignes_couverture([ep], pub, tmp_path)
    bilan = constituer_bilan(lignes, pub, 2015, 2026)
    assert bilan["totaux"]["sujets_postbac_connus"] == 1
    assert bilan["totaux"]["paires_publiques_postbac"] == 0
    assert lignes[0]["etat_corrige"] == "partiel"
    assert bilan["couverture_nationale_exhaustive"] is False
    assert bilan["banques"][0]["annees_au_registre"] == [2026]


def test_publication_hors_registre_et_concours_de_lycee_distincts(tmp_path):
    ep = EpreuveExterne("Concours général", "Lycée", "Maths", 2025)
    pubs = {"autre_1a_histoire_2025": {"epreuve": {"annee": 2025}, "brut": True, "guide": True}}
    bilan = constituer_bilan(lignes_couverture([ep], pubs, tmp_path), pubs, 2015, 2026)
    assert bilan["totaux"]["sujets_sources_connus"] == 1
    assert bilan["totaux"]["sujets_postbac_connus"] == 0
    assert bilan["publications_non_rattachees"] == ["autre_1a_histoire_2025"]
    ecrire_bilan(bilan, tmp_path / "sortie")
    assert (
        json.loads((tmp_path / "sortie/couverture.json").read_text())["totaux"] == bilan["totaux"]
    )


def test_depot_vide_refuse_et_un_md_vide_ne_vaut_pas_publication(tmp_path):
    with pytest.raises(ValueError, match="Aucune métadonnée"):
        publications_locales(tmp_path)
    dossier = tmp_path / "2025/iep/iep_1a_histoire_2025"
    dossier.mkdir(parents=True)
    (dossier / "meta.json").write_text(
        json.dumps({"slug": dossier.name, "epreuve": {"annee": 2025}})
    )
    (dossier / "brut.md").write_text(" ")
    (dossier / "guide.md").write_text("# Guide")
    pub = publications_locales(tmp_path)[dossier.name]
    assert not pub["brut"] and pub["guide"]


def test_format_ne_prouve_pas_la_disponibilite_http():
    ep = EpreuveExterne("Test", "Voie", "Matière", 2025, "https://exemple.fr/absent.pdf")
    assert format_declare(ep) == "pdf_declare"
    archive = EpreuveExterne("Test", "Voie", "Matière", 2025, "https://exemple.fr/a.zip#b.pdf")
    assert format_declare(archive) == "pdf_dans_archive"


def test_documents_pdf_du_concours_2sep_de_rennes():
    from bellecopie.corpus.banques_donnees.ens_rennes_2026 import EPREUVES

    assert len(EPREUVES) == 6
    assert {e.matiere for e in EPREUVES if not e.rapport_url} == {"Anglais"}
    for e in EPREUVES:
        assert format_declare(e) == "pdf_declare"
        documents = {f"{e.dossier}/sujet.pdf": e.sujet_url}
        if e.rapport_url:
            documents[f"{e.dossier}/rapport.pdf"] = e.rapport_url
        assert e.telechargements() == documents


def test_les_publications_par_filiere_rejoignent_la_source_commune(tmp_path):
    ep = EpreuveExterne("BCE", "ECG-ECT", "Synthèse de textes", 2025)
    pubs = {
        f"bce_{f}_synthese-de-textes_2025": {
            "epreuve": {"annee": 2025},
            "brut": True,
            "guide": True,
        }
        for f in ("ecg", "ect")
    }
    lignes = lignes_couverture([ep], pubs, tmp_path)
    bilan = constituer_bilan(lignes, pubs, 2015, 2026)
    assert bilan["totaux"]["paires_publiques_postbac"] == 1
    assert bilan["publications_non_rattachees"] == []
    assert len(lignes[0]["variantes_completes"]) == 2
    pubs["bce_ecg_synthese-de-textes_2025"]["guide"] = False
    pubs["bce_ect_synthese-de-textes_2025"]["brut"] = False
    ligne = lignes_couverture([ep], pubs, tmp_path)[0]
    # Ne pas fabriquer une paire à partir de deux variantes incomplètes.
    assert ligne["etat_corrige"] == "partiel"


def test_mp_historique_reprend_le_manifeste_et_respecte_les_intitules_de_2010(monkeypatch):
    from bellecopie import config
    from bellecopie.corpus.banques import epreuves_x_historiques
    from bellecopie.corpus.index import chemins_historiques_x
    from bellecopie.corpus.manifest import CORPUS

    epreuves = epreuves_x_historiques(2009, 2026)
    assert len(epreuves) == 60
    assert all(2011 <= e.annee <= 2025 for e in epreuves)
    physique = chemins_historiques_x("Physique", 2021)
    cle = physique.sujet.relative_to(config.SOURCES_DIR).as_posix()
    assert (
        next(e.sujet_url for e in epreuves if e.matiere == "Physique" and e.annee == 2021)
        == CORPUS[cle]
    )
    monkeypatch.delitem(CORPUS, cle)
    assert all(e.matiere != "Physique" for e in epreuves_x_historiques(2021, 2021))
