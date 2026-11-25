"""Sujets des personnels de direction vérifiés, session 2025.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "sujet de l preuve crite du concours interne de personnels de direction de 2025 474521",
        2025,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "sujet-de-l-preuve-crite-du-concours-interne-de-personnels-de-direction-de-2025"
        "-474521.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la deuxi me preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2025 474527",
        2025,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "-sujet-de-la-deuxi-me-preuve-crite-du-concours-de-type-troisi-me-voie-de-perso"
        "nnels-de-direction-de-2025-474527.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la premi re preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2025 474524",
        2025,
        "https://www.education.gouv.fr/sites/default/files/2025-11/"
        "-sujet-de-la-premi-re-preuve-crite-du-concours-de-type-troisi-me-voie-de-perso"
        "nnels-de-direction-de-2025-474524.pdf",
        lien_seulement=True,
    ),
]
