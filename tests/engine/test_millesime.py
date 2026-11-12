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
    assert millesime.programme_pour_annee(2022, "Maths A", "MP") == []
