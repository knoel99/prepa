"""Sujets des personnels de direction vérifiés, session 2023.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Personnels de direction",
        "Interne",
        "PerDir interne 2023 - sujet épreuve écrite-329922",
        2023,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "PerDir%20interne%202023%20-%20sujet%20%C3%A9preuve%20%C3%A9crite-329922.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Personnels de direction",
        "Troisième concours",
        "PerDir troisième concours 2023 - sujet 1ère épreuve-329916",
        2023,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "PerDir%20troisi%C3%A8me%20concours%202023%20-%20sujet%201%C3%A8re%20%C3%A9preu"
        "ve-329916.pdf",
        lien_seulement=True,
    ),
]
