"""Sujets des personnels de direction vérifiés, session 2024.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "PerDir interne 2024 - Sujet de l'épreuve écrite-367401",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "PerDir%20interne%202024%20-%20Sujet%20de%20l%26%23039%3B%C3%A9preuve%20%C3%A9c"
        "rite-367401.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "PerDir troisième concours 2024 - Sujet de la deuxième épreuve écrite-367407",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "PerDir%20troisi%C3%A8me%20concours%202024%20-%20Sujet%20de%20la%20deuxi%C3%A8m"
        "e%20%C3%A9preuve%20%C3%A9crite-367407.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "PerDir troisième concours 2024 - Sujet de la première épreuve écrite-367404",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "PerDir%20troisi%C3%A8me%20concours%202024%20-%20Sujet%20de%20la%20premi%C3%A8r"
        "e%20%C3%A9preuve%20%C3%A9crite-367404.pdf",
        lien_seulement=True,
    ),
]
