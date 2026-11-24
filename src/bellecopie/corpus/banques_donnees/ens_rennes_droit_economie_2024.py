"""Concours Droit-économie de l’ENS Rennes en 2024."""

from ..banques import EpreuveExterne

_RENNES = "https://www.ens-rennes.fr/medias/fichier/"

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        matiere,
        2024,
        _RENNES + sujet,
        _RENNES + rapport if rapport else None,
    )
    for matiere, sujet, rapport in (
        (
            "Composition d’ordre économique",
            "sujet-economie-d-e-2024_1729180713222-pdf",
            "rapport-de-jury-e-conomie-e-crit-d-e-2024_1730732760028-pdf",
        ),
        (
            "Droit civil",
            "sujet-droit-civil-d-e-2024_1729180725192-pdf",
            "rapport-de-jury-droit-civil-2024_1742461531899-pdf",
        ),
        (
            "Droit commercial",
            "sujet-epr-a-options-droit-com-droit-public-maths-d-e-2024_1729180742250-pdf#page=2",
            "rapport-de-jury-droit-commercial-d-e-2024_1742461518426-pdf",
        ),
        (
            "Droit public",
            "sujet-epr-a-options-droit-com-droit-public-maths-d-e-2024_1729180742250-pdf#page=5",
            "rapport-de-jury-droit-public-e-crit-d-e-2024_1734001947279-pdf",
        ),
        (
            "Mathématiques appliquées",
            "sujet-epr-a-options-droit-com-droit-public-maths-d-e-2024_1729180742250-pdf#page=8",
            "rapport-de-jury-math-d-e-2024_1729180817340-pdf",
        ),
        (
            "Allemand",
            "sujet-toutes-lve-e-crit-d-e-2024_1729180755099-pdf#page=2",
            "rapport-de-jury-lve-allemand-e-crit-d-e-2024_1729181005078-pdf",
        ),
        (
            "Anglais",
            "sujet-toutes-lve-e-crit-d-e-2024_1729180755099-pdf#page=5",
            "rapport-de-jury-lve-anglais-e-crit-d-e-2024_1729181148975-pdf",
        ),
        (
            "Espagnol",
            "sujet-toutes-lve-e-crit-d-e-2024_1729180755099-pdf#page=8",
            "rapport-de-jury-lve-espagnol-e-crit-d-e-2024_1729180936932-pdf",
        ),
        (
            "Italien",
            "sujet-toutes-lve-e-crit-d-e-2024_1729180755099-pdf#page=11",
            "rapport-de-jury-lve-italien-e-crit-d-e-2024_1729180829932-pdf",
        ),
        (
            "Droit (oral)",
            "sujets-droit-oral-d-e-2024_1731603639923-pdf",
            "rapport-de-jury-oral-droit-d-e-2024_1747059808329-pdf",
        ),
        (
            "Économie (oral)",
            "sujets-oral-e-co-d-e-2024_1731603660290-pdf",
            "rapport-de-jury-e-conomie-oral-d-e-2024_1730905818017-pdf",
        ),
        (
            "Entretien (oral)",
            "sujets-e-preuve-d-entretien-d-e-2024_1731603679306-pdf",
            "rapport-de-jury-oral-entretien-d-e-2024_1747059716339-pdf",
        ),
        (
            "Anglais (oral)",
            "sujets-oral-anglais-d-e-2024_1731603717655-pdf",
            "rapport-de-jury-lve-anglais-oral-d-e-2024_1731604878948-pdf",
        ),
        (
            "Allemand (oral)",
            "sujets-oral-allemand-d-e-2024_1731603701332-pdf",
            "rapport-de-jury-lve-allemand-oral-d-e-2024_1729181063177-pdf",
        ),
        (
            "Espagnol (oral)",
            "sujets-oral-espagnol-d-e-2024_1731603738587-pdf",
            "rapport-de-jury-lve-espagnol-oral-d-e-2024_1742461742900-pdf",
        ),
    )
]
