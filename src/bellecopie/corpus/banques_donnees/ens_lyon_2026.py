"""Sujets de l’ENS de Lyon en lettres et sciences humaines pour 2026."""

from ..banques import EpreuveExterne

EPREUVES = []

_ORAL_SES = "https://www.ens-lyon.fr/sites/default/files/2026-11/Fascicule%20SES%202026.pdf"
_JURY_SES = "https://www.ens-lyon.fr/sites/default/files/2026-10/Fascicule%20SES%202026.pdf"
_MATHS_SES = "https://www.ens-lyon.fr/sites/default/files/2026-11/Math%C3%A9matiques%20-%20s%C3%A9rie%20Sciences%20%C3%89conomiques%20et%20Sociales%20session%202026.pdf"

for matiere, sujet, page, page_rapport in (
    ("Économie (oral)", _ORAL_SES, 2, 3),
    ("Sociologie (oral)", _ORAL_SES, 4, 6),
    ("Allemand (oral)", _ORAL_SES, 9, 16),
    ("Anglais (oral)", _ORAL_SES, 10, 19),
    ("Espagnol (oral)", _ORAL_SES, 13, 23),
    ("Russe (oral)", _ORAL_SES, 14, 24),
    ("Géographie (oral)", _ORAL_SES, 15, 9),
    ("Histoire contemporaine (oral)", _ORAL_SES, 16, 11),
    ("Mathématiques (oral)", _MATHS_SES, 2, 13),
):
    EPREUVES.append(
        EpreuveExterne(
            "ENS de Lyon",
            "Série SES (B/L)",
            matiere,
            2026,
            f"{sujet}#page={page}",
            f"{_JURY_SES}#page={page_rapport}",
            lien_seulement=True,
        )
    )
