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


# --------------------------------------------------------------------------- registre réel


def _epreuves_du_registre() -> list[tuple[str, str, int]]:
    from bellecopie.corpus.banques import BANQUES_EXTERNES, EPREUVES_X_2026

    vus = {(e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES}
    vus |= {(f, m, 2026) for _, f, m in EPREUVES_X_2026}
    return sorted(vus)


@pytest.mark.filterwarnings("ignore::UserWarning")
@pytest.mark.parametrize(("filiere", "matiere", "annee"), _epreuves_du_registre())
def test_registre_sans_erreur_ni_programme_mp_hors_mp(filiere, matiere, annee):
    """Toute épreuve du registre (corpus réel versionné) : aucune ValueError, et aucun
    `programme_mp*` / `programme_mpsi*` pour une filière dont MP n'est pas une composante."""
    from bellecopie.generation.prompt_public import programmes

    chemins = millesime.programme_pour_annee(annee, matiere, filiere)
    liens = programmes(filiere, matiere, annee)
    if "MP" not in filiere.upper().split("-"):
        assert not [
            c.name for c in chemins if c.name.startswith(("programme_mp_", "programme_mpsi_"))
        ]
        assert not [
            lien.libelle for lien in liens if " MP — " in lien.libelle or "MPSI" in lien.libelle
        ]


@pytest.mark.parametrize(
    ("filiere", "matiere", "attendus"),
    [
        ("ATS", "Génie civil", ["programme_ats-gc_si_2021"]),
        ("ATS", "Sciences industrielles", ["programme_ats-ii_si_2021"]),
        ("BCPST", "Biologie", ["programme_bcpst1_svt_2021"]),
        ("BCPST", "Géologie", ["programme_bcpst1_svt_2021"]),
        ("BCPST", "Sciences de la Terre", ["programme_bcpst1_svt_2021"]),
        ("BCPST", "Humanités", []),
        ("BCPST", "Composition française", []),
        ("TB", "Composition française", []),
        ("TB", "Algorithmique et informatique", ["programme_tb1_info_2021"]),
        (
            "TB",
            "Méthodes de calcul et raisonnement",
            ["programme_tb1_maths_2021", "programme_tb2_maths_2021"],
        ),
        (
            "BCPST",
            "Modélisation mathématique et informatique",
            [
                "programme_bcpst1_maths_2021",
                "programme_bcpst2_maths_2021",
                "programme_bcpst1_info_2021",
            ],
        ),
        ("MP-MPI", "Maths 1", ["programme_mpsi_maths_2021", "programme_mp_maths_2021"]),
        ("MP-MPI", "Maths C", ["programme_mpsi_maths_2021", "programme_mp_maths_2021"]),
        (
            "MP-MPI",
            "Informatique fondamentale",
            ["programme_mpsi_info_2021", "programme_mp_info_2021"],
        ),
        # SII MPSI-MP : un seul document officiel déposé sous deux noms.
        (
            "MP",
            "Physique et SI",
            [
                "programme_mpsi_physique_2021",
                "programme_mp_physique_2021",
                "programme_mpsi_si_2021",
            ],
        ),
    ],
)
def test_trous_du_controle_l0_combles(filiere, matiere, attendus):
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # SVT et info BCPST : seule la première année existe
        noms = [p.stem for p in millesime.programme_pour_annee(2026, matiere, filiere)]
    assert noms == attendus


@pytest.mark.parametrize(
    ("filiere", "matiere"),
    [
        ("MP", "Chimie"),
        ("PSI", "Chimie"),
        ("PC", "Informatique"),
        ("PSI", "Informatique"),
        ("MP", "Physique et SI"),
        ("BCPST", "Modélisation mathématique et informatique"),
        ("ATS", "Génie civil"),
        ("MP-MPI", "Maths 2"),
    ],
)
def test_prompt_public_suit_le_moteur(filiere, matiere):
    """Le prompt public lie exactement les programmes que le moteur injecte (même résolution,
    `millesime.selection`), là où le manifeste a une URL publique."""
    import warnings

    from bellecopie.corpus.manifest import CORPUS
    from bellecopie.generation.prompt_public import programmes

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        moteur = [p.stem for p in millesime.programme_pour_annee(2026, matiere, filiere)]
    urls = [CORPUS[f"programmes/{nom}.pdf"] for nom in moteur if f"programmes/{nom}.pdf" in CORPUS]
    liens = [lien.url for lien in programmes(filiere, matiere, 2026) if lien.url]
    assert liens and liens == urls


@pytest.mark.parametrize(
    "concours, filiere, matiere, attendu",
    [
        ("Agrégation", "Maths", "Analyse et probabilités", "programme_agreg_maths_2026"),
        ("Agrégation", "Chimie", "Problème de chimie", "programme_agreg_chimie_2026"),
        ("CAPES", "Physique", "Épreuve disciplinaire (bac+5)", "programme_capes_physique_2026"),
        ("CAPES", "Maths", "Épreuve disciplinaire (bac+3)", "programme_capes-bac3_maths_2026"),
    ],
)
def test_enseignement_choisit_le_niveau_par_le_concours(
    corpus, concours, filiere, matiere, attendu
):
    _programmes(
        corpus,
        "programme_agreg_maths_2026",
        "programme_agreg_chimie_2026",
        "programme_capes_physique_2026",
        "programme_capes-bac3_maths_2026",
        "programme_mpsi_maths_2021",
    )
    noms = [p.stem for p in millesime.programme_pour_annee(2025, matiere, filiere, concours)]
    assert noms == [attendu]


def test_enseignement_sans_concours_reste_sans_programme(corpus):
    assert millesime.programme_pour_annee(2026, "Analyse", "Maths") == []
