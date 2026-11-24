"""Concours Droit-économie de l’ENS Rennes en 2025."""

from ..banques import EpreuveExterne

_RENNES = "https://www.ens-rennes.fr/medias/fichier/"

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        matiere,
        2025,
        _RENNES + sujet,
        _RENNES + rapport if rapport else None,
    )
    for matiere, sujet, rapport in (
        (
            "Composition d’ordre économique",
            "sujet-economie-d-e-2025_1760692386039-pdf",
            "rapport-de-jury-economie-e-crit-d-e-2025_1768897848087-pdf",
        ),
        (
            "Droit civil",
            "sujet-droit-civil-d-e-2025_1760692414631-pdf",
            "rapport-de-jury-droit-civil-d-e-2025_1768897861553-pdf",
        ),
        (
            "Droit commercial",
            "sujets-epreuve-a-options-d-e-2025_1760692424609-pdf#page=3",
            "rapport-de-jury-droit-commercial-d-e-2025_1768897872505-pdf",
        ),
        (
            "Droit public",
            "sujets-epreuve-a-options-d-e-2025_1760692424609-pdf#page=7",
            "rapport-de-jury-droit-public-d-e-2025_1768897882955-pdf",
        ),
        (
            "Mathématiques appliquées",
            "sujets-epreuve-a-options-d-e-2025_1760692424609-pdf#page=11",
            "rapport-de-jury-math-d-e-2025_1768897897384-pdf",
        ),
        (
            "Allemand",
            "sujets-lve-d-e-2025_1760692435843-pdf#page=2",
            "rapport-de-jury-lve-allemand-e-crit-d-e-2025_1768897920021-pdf",
        ),
        (
            "Anglais",
            "sujets-lve-d-e-2025_1760692435843-pdf#page=5",
            "rapport-de-jury-lve-anglais-e-crit-d-e-2025_1768897929224-pdf",
        ),
        (
            "Espagnol",
            "sujets-lve-d-e-2025_1760692435843-pdf#page=8",
            "rapport-de-jury-lve-espagnol-e-crit-d-e-2025-2_1768897939753-pdf",
        ),
        (
            "Italien",
            "sujets-lve-d-e-2025_1760692435843-pdf#page=11",
            "rapport-de-jury-lve-italien-e-crit-d-e-2025_1768986719926-pdf",
        ),
        (
            "Droit (oral)",
            "sujets-oral-droit-d-e-2025_1760692460803-pdf",
            "rapport-de-jury-droit-oral-d-e-2025_1768897959663-pdf",
        ),
        (
            "Économie (oral)",
            "sujets-oral-economie-d-e-2025_1760693892070-pdf",
            None,
        ),
        (
            "Entretien (oral)",
            "sujets-e-preuve-orale-d-entretien-d-e-2025_1760692485867-pdf",
            "rapport-de-jury-entretien-2025_1768897967984-pdf",
        ),
        (
            "Anglais (oral)",
            "sujets-anglais-oral-lve-d-e-2025_1761034065026-pdf",
            "rapport-de-jury-lve-anglais-oral-d-e-2025_1768897991410-pdf",
        ),
    )
]
