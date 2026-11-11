"""Découpage des rapports de jury communs (Mines-Ponts, ATS 2026) : fonctions pures."""

from __future__ import annotations

import pytest

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug
from bellecopie.corpus.rapports_communs import (
    ATS_2026,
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
