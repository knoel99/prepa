"""Sujets des concours de PsyEN vérifiés, session 2021.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474847",
        2021,
        "https://www.education.gouv.fr/sites/default/files/document/474847.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474850",
        2021,
        "https://www.education.gouv.fr/sites/default/files/document/474850.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474853",
        2021,
        "https://www.education.gouv.fr/sites/default/files/document/474853.pdf",
        lien_seulement=True,
    ),
]
