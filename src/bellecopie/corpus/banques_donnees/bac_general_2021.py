"""Sujets du bac général vérifiés, session 2021.

Lien seulement : le fichier reste sur eduscol.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Arts plastiques 2021 Centres étrangers G1",
        2021,
        "https://eduscol.education.gouv.fr/sites/default/files/document/21-aapg1pdf-91374.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Cinéma-audiovisuel 2021 Amérique du Nord",
        2021,
        "https://eduscol.education.gouv.fr/sites/default/files/document/cinemazip-91509.zip",
        lien_seulement=True,
    ),
]
