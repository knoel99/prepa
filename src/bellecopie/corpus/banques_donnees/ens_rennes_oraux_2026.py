"""Fascicules d’admission au concours Droit-économie de l’ENS Rennes en 2026."""

from ..banques import EpreuveExterne

_RENNES = "https://www.ens-rennes.fr/medias/fichier"

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        matiere,
        2026,
        f"{_RENNES}/{sujet}",
        f"{_RENNES}/{rapport}" if rapport else None,
    )
    for matiere, sujet, rapport in (
        (
            "Allemand (oral)",
            "sujets-oraux-allemand-d-e-2026_1793377249028-pdf",
            "rapport-de-jury-lve-allemand-oral-2026_1793640932357-pdf",
        ),
        (
            "Anglais (oral)",
            "sujets-oraux-anglais-d-e-2026_1793377266315-pdf",
            "rapport-de-jury-lve-anglais-oral-2026_1793640944998-pdf",
        ),
        ("Droit (oral)", "sujets-oraux-de-droit-d-e-2026_1790958475414-pdf", None),
        ("Économie (oral)", "sujets-oraux-d-e-conomie-d-e-2026_1790958162018-pdf", None),
        (
            "Entretien (oral)",
            "sujets-entretien-d-e-2026_1790958443479-pdf",
            "rapport-de-jury-entretien-d-e-2026_1793640904419-pdf",
        ),
        ("Espagnol (oral)", "sujets-oraux-espagnol-d-e-2026_1793377280812-pdf", None),
    )
]
