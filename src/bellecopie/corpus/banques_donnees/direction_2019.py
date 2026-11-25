"""Sujets des personnels de direction vérifiés, session 2019.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "sujet de l preuve crite du concours interne de personnels de direction de 2019 474563",
        2019,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-l-preuve-crite-du-concours-interne-de-personnels-de-direction-de-2019"
        "-474563.pdf",
        lien_seulement=True,
    ),
]
