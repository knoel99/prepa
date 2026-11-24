"""Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session 2025.

Lien seulement : le fichier reste sur www.ens-lyon.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves optionnelles (écrit)",
        2025,
        "https://www.ens-lyon.fr/sites/default/files/2025-10/"
        "Sujets%20BLSES%20%C3%A9preuves%20optionnelles%202025.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "Série SES (B/L)",
        "Épreuves orales (oral)",
        2025,
        "https://www.ens-lyon.fr/sites/default/files/2025-10/Fascicule%20SES%202025%20OK.pdf",
        lien_seulement=True,
    ),
]

_ORAL_SES = "https://www.ens-lyon.fr/sites/default/files/2025-10/Fascicule%20SES%202025%20OK.pdf"
_JURY_SES = "https://www.ens-lyon.fr/sites/default/files/2025-11/Fascicule%20SES%202025%20relu%20EB%2B%20SLG.pdf"
_MATHS_SES = "https://www.ens-lyon.fr/sites/default/files/2025-10/Annexe%20Sujets%20Math%C3%A9matiques%20SES%20session%202025.pdf"

for matiere, sujet, page, page_rapport in (
    ("Économie (oral)", _ORAL_SES, 2, 3),
    ("Sociologie (oral)", _ORAL_SES, 4, 5),
    ("Allemand (oral)", _ORAL_SES, 9, 16),
    ("Anglais (oral)", _ORAL_SES, 10, 20),
    ("Espagnol (oral)", _ORAL_SES, 13, 25),
    ("Italien (oral)", _ORAL_SES, 14, 26),
    ("Russe (oral)", _ORAL_SES, 15, 27),
    ("Géographie (oral)", _ORAL_SES, 16, 7),
    ("Histoire contemporaine (oral)", _ORAL_SES, 17, 11),
    ("Mathématiques (oral)", _MATHS_SES, 2, 14),
):
    EPREUVES.append(
        EpreuveExterne(
            "ENS de Lyon",
            "Série SES (B/L)",
            matiere,
            2025,
            f"{sujet}#page={page}",
            f"{_JURY_SES}#page={page_rapport}",
            lien_seulement=True,
        )
    )
