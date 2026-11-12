"""Bascule de millésime des programmes (réforme 2021) aux bornes de `MILLESIME_BASCULE`.

Programme 2013 jusqu'à la session 2022 incluse, 2021 au-delà, repli 2013 si le 2021 manque.
Corpus factice dans tmp_path : aucun réseau, aucune conversion OCR.
"""

from __future__ import annotations

import pytest

from bellecopie import config
from bellecopie.corpus import millesime


def _programmes(dossier, *noms):
    for nom in noms:
        (dossier / f"{nom}.md").write_text(nom, encoding="utf-8")


@pytest.fixture
def corpus(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "PROGRAMMES_DIR", tmp_path)
    monkeypatch.setattr(config, "MILLESIME_BASCULE", 2022)
    return tmp_path


@pytest.mark.parametrize(
    "annee, suffixe",
    [(2021, ""), (2022, ""), (2023, "_2021"), (2026, "_2021")],
)
def test_bascule_a_la_session_2023(corpus, annee, suffixe):
    _programmes(
        corpus,
        "programme_mpsi_maths",
        "programme_mp_maths",
        "programme_mpsi_maths_2021",
        "programme_mp_maths_2021",
    )
    noms = [p.stem for p in millesime.programme_pour_annee(annee, "Maths A", "MP")]
    assert noms == [f"programme_mpsi_maths{suffixe}", f"programme_mp_maths{suffixe}"]


def test_repli_2013_quand_le_2021_manque(corpus):
    _programmes(corpus, "programme_mpsi_maths", "programme_mp_maths", "programme_mp_maths_2021")
    noms = [p.stem for p in millesime.programme_pour_annee(2024, "Maths A", "MP")]
    # MPSI 2021 absent : repli 2013 pour ce niveau seulement, le MP 2021 reste servi.
    assert noms == ["programme_mpsi_maths", "programme_mp_maths_2021"]


def test_jamais_de_programme_2021_avant_la_bascule(corpus):
    _programmes(corpus, "programme_mpsi_maths_2021", "programme_mp_maths_2021")
    # Session 2022 : le programme 2021 n'existe pas encore pour les candidats.
    with pytest.warns(UserWarning, match="pas de repli"):
        assert millesime.programme_pour_annee(2022, "Maths A", "MP") == []


@pytest.mark.parametrize("filiere", ["PSI", "PT", "TSI", "ECG", "ATS", "BCPST", "TB", "ECT"])
def test_filiere_sans_ses_fichiers_ne_recoit_pas_le_programme_mp(corpus, filiere):
    """Le corpus ne contient que les maths MP : ces filières reçoivent une liste vide."""
    _programmes(corpus, "programme_mpsi_maths_2021", "programme_mp_maths_2021")
    with pytest.warns(UserWarning, match="pas de repli"):
        chemins = millesime.programme_pour_annee(2026, "Maths", filiere)
    assert chemins == []
    assert all("programme_mp" not in chemin.name for chemin in chemins)


def test_chimie_mp_prend_la_physique_du_meme_niveau(corpus):
    _programmes(
        corpus,
        "programme_mpsi_physique_2021",
        "programme_mp_physique_2021",
        "programme_pc_chimie_2021",
    )
    noms = [p.stem for p in millesime.programme_pour_annee(2026, "Chimie", "MP")]
    assert noms == ["programme_mpsi_physique_2021", "programme_mp_physique_2021"]


def test_psi_et_ecg_recoivent_leurs_propres_fichiers(corpus):
    _programmes(
        corpus,
        "programme_mpsi_maths_2021",
        "programme_mp_maths_2021",
        "programme_pcsi_maths_2021",
        "programme_psi_maths_2021",
        "programme_ecg1_maths-approfondies_2021",
        "programme_ecg2_maths-approfondies_2021",
    )
    psi = [p.stem for p in millesime.programme_pour_annee(2026, "Maths", "PSI")]
    ecg = [p.stem for p in millesime.programme_pour_annee(2026, "Maths 2 approfondies", "ECG")]
    assert psi == ["programme_pcsi_maths_2021", "programme_psi_maths_2021"]
    assert ecg == [
        "programme_ecg1_maths-approfondies_2021",
        "programme_ecg2_maths-approfondies_2021",
    ]


def test_document_deux_annees_injecte_une_seule_fois(corpus):
    """SII PTSI-PT : même PDF sous deux noms, deux .md d'OCR légèrement différents."""
    _programmes(corpus, "programme_ptsi_si_2021", "programme_pt_si_2021")
    for nom in ("programme_ptsi_si_2021", "programme_pt_si_2021"):
        (corpus / f"{nom}.pdf").write_bytes(b"%PDF-1.7 SII PTSI-PT")
    si = [p.stem for p in millesime.programme_pour_annee(2026, "Sciences industrielles", "PT")]
    assert si == ["programme_ptsi_si_2021"]


def test_documents_distincts_conserves(corpus):
    _programmes(corpus, "programme_ptsi_si_2021", "programme_pt_si_2021")
    (corpus / "programme_ptsi_si_2021.pdf").write_bytes(b"%PDF-1.7 PTSI")
    (corpus / "programme_pt_si_2021.pdf").write_bytes(b"%PDF-1.7 PT")
    si = [p.stem for p in millesime.programme_pour_annee(2026, "Sciences industrielles", "PT")]
    assert si == ["programme_ptsi_si_2021", "programme_pt_si_2021"]
