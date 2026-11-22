"""Sujets EVC (praticiens diplômés hors UE, CNG) vérifiés, session 2017.

Lien seulement : le fichier reste sur www.cng.sante.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Pratiques (+ fondamentales en ZIP séparé) — 02 à 29",
        2017,
        "https://www.cng.sante.fr/sites/default/files/media/2022-03/"
        "EVCP__2017%20-%2002%20%C3%A0%2029.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Pratiques (+ fondamentales en ZIP séparé) — 30 à 76 (sujets pratiques)",
        2017,
        "https://www.cng.sante.fr/sites/default/files/media/2022-03/"
        "EVCP__2017%20-%2030%20%C3%A0%2076.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Pratiques (+ fondamentales en ZIP séparé) — Session 2017 (sujets fondamentales)",
        2017,
        "https://www.cng.sante.fr/sites/default/files/media/2022-06/EVCF_2017.zip",
        lien_seulement=True,
    ),
]
