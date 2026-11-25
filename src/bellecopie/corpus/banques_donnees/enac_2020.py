"""Sujets de l'ENAC vérifiés, session 2020. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales (toutes épreuves)",
        2020,
        "https://fr.calameo.com/read/004546123d2f8cd9d6005",
        lien_seulement=True,
    ),
]
