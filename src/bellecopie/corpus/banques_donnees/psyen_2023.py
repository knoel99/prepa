"""Sujets des concours de PsyEN vérifiés, session 2023.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474823",
        2023,
        "https://www.education.gouv.fr/sites/default/files/document/474823.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474826",
        2023,
        "https://www.education.gouv.fr/sites/default/files/document/474826.pdf",
        lien_seulement=True,
    ),
]
