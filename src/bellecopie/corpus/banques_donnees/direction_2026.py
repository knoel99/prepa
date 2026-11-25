"""Sujets des personnels de direction vérifiés, session 2026.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "sujet de l preuve crite du concours interne de personnels de direction de 2026 478844",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-de-l-preuve-crite-du-concours-interne-de-personnels-de-direction-de-2026"
        "-478844.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la deuxi me preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2026 478850",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "-sujet-de-la-deuxi-me-preuve-crite-du-concours-de-type-troisi-me-voie-de-perso"
        "nnels-de-direction-de-2026-478850.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "sujet de la premi re preuve crite du concours de type troisi me voie de "
        "personnels de direction de 2026 478847",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "-sujet-de-la-premi-re-preuve-crite-du-concours-de-type-troisi-me-voie-de-perso"
        "nnels-de-direction-de-2026-478847.pdf",
        lien_seulement=True,
    ),
]
