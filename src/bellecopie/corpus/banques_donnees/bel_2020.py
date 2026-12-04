"""Écrits de langues A/L de la Banque d’épreuves littéraires, session 2020."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"

_COMMENTAIRE = (
    f"{_LYON}/2020-09/2020%20Commentaire%20d%27un%20texte%20en%20LVE%20et%20traduction.pdf"
)

EPREUVES = []

for langue, page, rapport in (
    ("Allemand", 2, "2020-10/ALLEMAND_2020%20internet.pdf#page=1"),
    ("Anglais", 4, "2020-10/Anglais_2020%20internet.pdf#page=1"),
    ("Arabe", 6, "2021-05/ARABE_2020%20internet.pdf#page=1"),
    ("Chinois", 7, "2020-10/CHINOIS_2020%20internet.pdf#page=1"),
    ("Espagnol", 8, "2020-11/ESPAGNOL_2020%20internet.pdf#page=1"),
    ("Grec moderne", 10, "2020-10/grec_moderne%202020%20internet.pdf#page=1"),
    ("Italien", 12, "2020-10/ITALIEN_2020%20internet.pdf#page=1"),
    ("Polonais", 14, "2020-11/POLONAIS_2020%20internet.pdf#page=1"),
    ("Portugais", 16, "2020-10/PORTUGAIS_2020%20internet.pdf#page=1"),
    ("Russe", 18, "2020-11/RUSSE_2020%20internet.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (commentaire et traduction)",
            2020,
            f"{_COMMENTAIRE}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )

_THEME = f"{_LYON}/2020-09/2020%20Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf"

for langue, page, rapport in (
    ("Allemand", 7, "2020-10/ALLEMAND_2020%20internet.pdf#page=11"),
    ("Anglais", 8, "2020-10/Anglais_2020%20internet.pdf#page=14"),
    ("Chinois", 9, "2020-10/CHINOIS_2020%20internet.pdf#page=2"),
    ("Espagnol", 10, "2020-11/ESPAGNOL_2020%20internet.pdf#page=8"),
    ("Italien", 11, "2020-10/ITALIEN_2020%20internet.pdf#page=5"),
    ("Russe", 12, "2020-11/RUSSE_2020%20internet.pdf#page=6"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (thème Lyon)",
            2020,
            f"{_THEME}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )
