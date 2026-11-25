"""Sujets des concours de CPE vérifiés, session 2020.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "CPE",
        "Externe",
        "Sujet de la deuxième épreuve écrite du concours externe de CPE de 2020-287457",
        2020,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "Sujet%20de%20la%20deuxi%C3%A8me%20%C3%A9preuve%20%C3%A9crite%20du%20concours%2"
        "0externe%20de%20CPE%20de%202020-287457.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CPE",
        "Externe",
        "Sujet de la première épreuve écrite du concours externe de CPE de 2020-287454",
        2020,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "Sujet%20de%20la%20premi%C3%A8re%20%C3%A9preuve%20%C3%A9crite%20du%20concours%2"
        "0externe%20de%20CPE%20de%202020-287454.pdf",
        lien_seulement=True,
    ),
]
