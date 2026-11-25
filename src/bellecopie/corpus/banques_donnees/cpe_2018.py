"""Sujets des concours de CPE vérifiés, session 2018.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "CPE",
        "Externe",
        "Sujet de la deuxième épreuve écrite du concours externe de Cpe de 2018-266574",
        2018,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "Sujet%20de%20la%20deuxi%C3%A8me%20%C3%A9preuve%20%C3%A9crite%20du%20concours%2"
        "0externe%20de%20Cpe%20de%202018-266574.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CPE",
        "Externe",
        "Sujet de la première épreuve écrite du concours externe de Cpe de 2018-266571",
        2018,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "Sujet%20de%20la%20premi%C3%A8re%20%C3%A9preuve%20%C3%A9crite%20du%20concours%2"
        "0externe%20de%20Cpe%20de%202018-266571.pdf",
        lien_seulement=True,
    ),
]
