"""Sujets EVC (praticiens diplômés hors UE, CNG) vérifiés, session 2021.

Lien seulement : le fichier reste sur www.cng.sante.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Fondamentales + pratiques — sujets fondamentales",
        2021,
        "https://www.cng.sante.fr/sites/default/files/media/2023-03/"
        "EVC%202021%20Sujets%20fondamentales.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Fondamentales + pratiques — sujets pratiques",
        2021,
        "https://www.cng.sante.fr/sites/default/files/media/2023-03/"
        "EVC%202021%20sujets%20pratiques.zip",
        lien_seulement=True,
    ),
]
