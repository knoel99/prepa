"""Sujets EVC (praticiens diplômés hors UE, CNG) vérifiés, session 2025.

Lien seulement : le fichier reste sur www.cng.sante.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Sujets fondamentales + pratiques",
        2025,
        "https://www.cng.sante.fr/documents/evc-2025-sujets-fondamentales-pratiques-qmc",
        lien_seulement=True,
    ),
]
