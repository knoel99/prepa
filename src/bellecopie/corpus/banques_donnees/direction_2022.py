"""Sujets des personnels de direction vérifiés, session 2022.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "sujet de l preuve crite du concours interne de personnels de direction de 2022 474536",
        2022,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-l-preuve-crite-du-concours-interne-de-personnels-de-direction-de-2022"
        "-474536.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la deuxi me preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2022 474542",
        2022,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-la-deuxi-me-preuve-crite-du-concours-de-type-troisi-me-voie-de-person"
        "nels-de-direction-de-2022-474542.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la premi re preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2022 474539",
        2022,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-la-premi-re-preuve-crite-du-concours-de-type-troisi-me-voie-de-person"
        "nels-de-direction-de-2022-474539.pdf",
        lien_seulement=True,
    ),
]
