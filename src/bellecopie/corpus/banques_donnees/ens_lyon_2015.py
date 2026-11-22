"""Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session 2015.

Lien seulement : le fichier reste sur www.ens-lyon.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS de Lyon",
        "Séries LA/LV/SH (A/L)",
        "Grec (oral)",
        2015,
        "https://www.ens-lyon.fr/sites/default/files/2024-07/grec_1442479739508.pdf",
        lien_seulement=True,
    ),
]
