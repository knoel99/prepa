"""Sujets des concours de PsyEN vérifiés, session 2024.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474811",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/474811.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "PsyEN",
        "Troisième concours",
        "sujet de la deuxi me preuve crite du concours externe de psyen de l preuve "
        "crite du troisi me concours et du concours",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-de-la-deuxi-me-preuve-crite-du-concours-externe-de-psyen-de-l-preuve-cri"
        "te-du-troisi-me-concours-et-du-concours-interne-de-psyen-de-2024-474814.pdf",
        lien_seulement=True,
    ),
]
