"""Sujets de l'ENAC vérifiés, session 2019. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales (toutes épreuves)",
        2019,
        "https://fr.calameo.com/read/0045461238094f68d731b",
        lien_seulement=True,
    ),
]
