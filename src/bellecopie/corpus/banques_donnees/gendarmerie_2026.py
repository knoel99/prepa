"""Sujets de la gendarmerie vérifiés, session 2026.

Lien seulement : le fichier reste sur www.gendarmerie.interieur.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Gendarmerie",
        "Officier",
        "Culture générale",
        2026,
        "https://www.gendarmerie.interieur.gouv.fr/recrutement/content/download/59324/"
        "file/1_CG%2026%20VF.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Gendarmerie",
        "Officier",
        "Option droit public",
        2026,
        "https://www.gendarmerie.interieur.gouv.fr/recrutement/content/download/59316/"
        "file/3_2EO_DPUB.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Gendarmerie",
        "Officier",
        "Option droit pénal",
        2026,
        "https://www.gendarmerie.interieur.gouv.fr/recrutement/content/download/59323/"
        "file/3_1EO_DP.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Gendarmerie",
        "Officier",
        "Option finances publiques",
        2026,
        "https://www.gendarmerie.interieur.gouv.fr/recrutement/content/download/59314/"
        "file/3_3EO_FP.pdf",
        lien_seulement=True,
    ),
]
