"""Sujet de l'ENS Rennes (Droit-économie) vérifié, session 2021.

Lien seulement : le fichier reste sur www.ens-rennes.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Annales Oral entretien D-E 2021 (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/"
        "annales-oral-entretien-d-e-2021_1652428552354-zip",
        lien_seulement=True,
    ),
]
