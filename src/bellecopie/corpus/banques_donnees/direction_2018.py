"""Sujets des personnels de direction vérifiés, session 2018.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "sujet de l preuve crite du concours interne de personnels de direction de 2018 474569",
        2018,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-l-preuve-crite-du-concours-interne-de-personnels-de-direction-de-2018"
        "-474569.pdf",
        lien_seulement=True,
    ),
]
