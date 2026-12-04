"""Banques des écoles de commerce (BCE, ECRICOME), sessions 2025 et 2026.

Registre (fichiers `banques_donnees/{bce,ecricome}_<année>.py`), drapeau « lien seulement »
d'ECRICOME, et programmes ECG / ECT, lus dans le vrai `data/sources/programmes/`.
"""

from __future__ import annotations

import warnings

import pytest

from bellecopie.benchmark import levels
from bellecopie.corpus import banques, millesime
from bellecopie.corpus.banques_donnees import bce_2025, bce_2026, ecricome_2025, ecricome_2026
from bellecopie.corpus.index import slug

COMMERCE = [e for e in banques.BANQUES_EXTERNES if e.concours in {"BCE", "ECRICOME"}]

# Anciennes fiches « HEC » 2025 → fiche BCE (une par filière pour la synthèse commune).
ANCIENS_HEC = {
    "hec_ecg_maths-approfondies_2025": "bce_ecg_maths-approfondies-essec-hec_2025",
    "hec_ecg_maths-2-approfondies_2025": "bce_ecg_maths-2-approfondies-escp-hec_2025",
    "hec_ecg_maths-appliquees_2025": "bce_ecg_maths-appliquees-essec-hec_2025",
    "hec_ecg_maths-2-appliquees_2025": "bce_ecg_maths-2-appliquees-essec_2025",
    "hec_ecg_culture-generale_2025": "bce_ecg_culture-generale-emlyon-hec_2025",
    "hec_ecg_esh_2025": "bce_ecg_esh-essec-hec_2025",
    "hec_ecg_hggmc_2025": "bce_ecg_hggmc-essec_2025",
    "hec_ecg_synthese-de-textes_2025": "bce_ecg_synthese-de-textes-escp-hec_2025",
    "hec_ecg_management_2025": "bce_ect_management-hec_2025",
}


def _slugs_par_filiere(e) -> list[str]:
    return [slug(e.concours, f, e.matiere, e.annee) for f in e.filiere.split("-")]


def test_les_neuf_anciennes_fiches_hec_sont_bce():
    assert not [
        e
        for e in banques.BANQUES_EXTERNES
        if slug(e.concours, e.filiere, e.matiere, e.annee) in ANCIENS_HEC
    ]
    slugs = {s for e in banques.BANQUES_EXTERNES for s in _slugs_par_filiere(e)}
    assert set(ANCIENS_HEC.values()) <= slugs


def test_listes_par_session():
    assert {(e.concours, e.annee) for e in COMMERCE if e.annee >= 2025} == {
        ("BCE", 2025),
        ("BCE", 2026),
        ("ECRICOME", 2025),
        ("ECRICOME", 2026),
    }
    assert len(bce_2025.EPREUVES) == len(bce_2026.EPREUVES) == 24
    assert len(ecricome_2025.EPREUVES) == len(ecricome_2026.EPREUVES) == 9
    slugs = [slug(e.concours, e.filiere, e.matiere, e.annee) for e in COMMERCE]
    assert len(slugs) == len(set(slugs)), "slug en double"


def test_urls_bce_et_ecricome_viennent_des_sites_officiels():
    for e in bce_2025.EPREUVES + bce_2026.EPREUVES:
        assert e.sujet_url.startswith("https://www.concours-bce.com/sites/default/files/")
        assert e.rapport_url is None or e.rapport_url.startswith(
            "https://www.concours-bce.com/sites/default/files/"
        )
        assert not e.lien_seulement
    for e in ecricome_2025.EPREUVES + ecricome_2026.EPREUVES:
        for url in (e.sujet_url, e.rapport_url):
            assert url is None or url.startswith("https://www.ecricome.org/wp-content/uploads/")


def test_ecricome_jamais_telecharge():
    for e in ecricome_2025.EPREUVES + ecricome_2026.EPREUVES:
        assert e.lien_seulement
        assert e.telechargements() == {}
    assert not [u for u in banques.telechargements().values() if "ecricome" in u]
    # La BCE autorise le téléchargement local (fabrique de corrigés).
    assert bce_2026.EPREUVES[0].telechargements()


def test_lien_seulement_par_slug_et_par_filiere():
    assert banques.lien_seulement("ECRICOME", "ECG", "Maths approfondies", 2026)
    # Culture générale ECRICOME : épreuve commune ECG-ECT, chaque fiche est concernée.
    assert banques.lien_seulement("ECRICOME", "ECT", "Culture générale", 2025)
    assert banques.lien_seulement("ecricome", "ecg", "culture-generale", 2025)
    assert not banques.lien_seulement("BCE", "ECG", "Maths approfondies (EDHEC)", 2026)
    assert not banques.lien_seulement("X-ENS", "MP", "Maths A", 2026)


@pytest.mark.parametrize("niveau", levels.LEVELS)
def test_composer_refuse_une_epreuve_lien_seulement(niveau):
    with pytest.raises(ValueError, match="lien seulement"):
        levels.composer(niveau, "ECRICOME", "ECG", "Maths appliquées", 2026)


# --- Programmes ECG / ECT (fichiers réels du dépôt) ---------------------------------


def _programmes(e, filiere: str | None = None) -> list[str]:
    with warnings.catch_warnings():
        warnings.simplefilter("error")  # aucun trou de programme attendu
        chemins = millesime.programme_pour_annee(e.annee, e.matiere, filiere or e.filiere)
    return [p.name for p in chemins]


ATTENDUS = {
    "maths-approfondies": [
        "programme_ecg1_maths-approfondies_2021.md",
        "programme_ecg2_maths-approfondies_2021.md",
    ],
    "maths-appliquees": [
        "programme_ecg1_maths-appliquees_2021.md",
        "programme_ecg2_maths-appliquees_2021.md",
    ],
    "maths": ["programme_ect1_maths_2021.md", "programme_ect2_maths_2021.md"],
    "esh": ["programme_ecg1_esh_2021.md"],
    "hggmc": ["programme_ecg1_hggmc_2021.md"],
    "eco-droit": ["programme_ect1_eco-droit_2021.md"],
    "management": ["programme_ect1_management_2021.md"],
    "": [],
}


@pytest.mark.parametrize(
    "epreuve",
    bce_2025.EPREUVES + bce_2026.EPREUVES + ecricome_2025.EPREUVES + ecricome_2026.EPREUVES,
    ids=lambda e: slug(e.concours, e.filiere, e.matiere, e.annee),
)
def test_chaque_epreuve_commerce_recoit_son_programme_jamais_celui_de_mp(epreuve):
    code = millesime._normaliser_matiere(epreuve.matiere)
    for filiere in epreuve.filiere.split("-"):
        noms = _programmes(epreuve, filiere)
        assert not [n for n in noms if n.startswith(("programme_mp", "programme_mpsi"))]
        assert noms == ATTENDUS[code], (epreuve.matiere, filiere, noms)


@pytest.mark.parametrize("annee", [2025, 2026])
def test_maths_approfondies_appliquees_et_ect(annee):
    prog = millesime.programme_pour_annee
    assert [p.name for p in prog(annee, "Maths 2 approfondies (ESCP-HEC)", "ECG")] == ATTENDUS[
        "maths-approfondies"
    ]
    assert [p.name for p in prog(annee, "Maths appliquées (emlyon)", "ECG")] == ATTENDUS[
        "maths-appliquees"
    ]
    assert [p.name for p in prog(annee, "Maths T (BSB)", "ECT")] == ATTENDUS["maths"]
    assert [p.name for p in prog(annee, "Maths technologiques", "ECT")] == ATTENDUS["maths"]


@pytest.mark.parametrize(
    "matiere",
    ["Culture générale", "Synthèse de textes (ESCP-HEC)", "Résumé de texte (ICN-ISC)"],
)
def test_epreuves_sans_programme_renvoient_une_liste_vide(matiere):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert millesime.programme_pour_annee(2026, matiere, "ECG") == []
        assert millesime.programme_pour_annee(2026, matiere, "ECT") == []
