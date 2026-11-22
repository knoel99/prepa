"""Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session 2025.

Lien seulement : le fichier reste sur www.ens-lyon.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves optionnelles (écrit)",
        2025,
        "https://www.ens-lyon.fr/sites/default/files/2025-10/"
        "Sujets%20BLSES%20%C3%A9preuves%20optionnelles%202025.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves orales (oral)",
        2025,
        "https://www.ens-lyon.fr/sites/default/files/2025-10/Fascicule%20SES%202025%20OK.pdf",
        lien_seulement=True,
    ),
]
