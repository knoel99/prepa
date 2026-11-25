"""Sujets de SAENES vérifiés, session 2025.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet saenes externe 2025 cas pratique 475974",
        2025,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-saenes-externe-2025-cas-pratique.pdf-475974.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet saenes externe 2025 qrc 475977",
        2025,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-saenes-externe-2025-qrc.pdf-475977.pdf",
        lien_seulement=True,
    ),
]
