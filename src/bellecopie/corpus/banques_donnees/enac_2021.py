"""Sujets de l'ENAC vérifiés, session 2021. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales (toutes épreuves)",
        2021,
        "https://www.calameo.com/read/0045461231d9b2cd9f23c",
        lien_seulement=True,
    ),
]
