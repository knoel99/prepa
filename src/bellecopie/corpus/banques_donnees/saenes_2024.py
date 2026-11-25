"""Sujets de SAENES vérifiés, session 2024.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet saenes externe 2024 cas pratique 475980",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-saenes-externe-2024-cas-pratique.pdf-475980.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet saenes externe 2024 qrc 475983",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-saenes-externe-2024-qrc.pdf-475983.pdf",
        lien_seulement=True,
    ),
]
