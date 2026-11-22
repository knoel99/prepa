"""Sujets EVC (praticiens diplômés hors UE, CNG) vérifiés, session 2015.

Lien seulement : le fichier reste sur www.cng.sante.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Pratiques (+ fondamentales en ZIP séparé) — Session 2015",
        2015,
        "https://www.cng.sante.fr/sites/default/files/media/2022-06/"
        "sujets_evc_pratiques_2015_0.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "EVC praticiens diplômés hors UE",
        "Multispécialités",
        "Pratiques (+ fondamentales en ZIP séparé) — Session 2015 (sujets fondamentales)",
        2015,
        "https://www.cng.sante.fr/sites/default/files/media/2022-06/evcf_2015.zip",
        lien_seulement=True,
    ),
]
