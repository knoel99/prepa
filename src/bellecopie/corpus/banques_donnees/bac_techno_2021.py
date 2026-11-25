"""Sujets du bac technologique vérifiés, session 2021.

Lien seulement : le fichier reste sur eduscol.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac technologique",
        "S2TMD",
        "Culture et sciences chorégraphiques",
        2021,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "cult-sc-choregraphiqueszip-91308.zip",
        lien_seulement=True,
    ),
]
