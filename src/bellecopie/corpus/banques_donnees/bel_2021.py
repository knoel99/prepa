"""Écrits de langues A/L de la Banque d’épreuves littéraires, session 2021."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"

_COMMENTAIRE = f"{_LYON}/2021-10/Commentaire-et-traduction-en-LVE.pdf"

EPREUVES = []

for langue, page, rapport in (
    ("Allemand", 2, "2021-11/ALLEMAND_2021.pdf#page=1"),
    ("Anglais", 4, "2021-11/ANGLAIS_2021.pdf#page=1"),
    ("Arabe", 6, "2021-11/Arabe_2021.pdf#page=1"),
    ("Chinois", 8, "2021-11/CHINOIS_2021_0.pdf#page=1"),
    ("Espagnol", 10, "2021-11/ESPAGNOL_2021.pdf#page=1"),
    ("Italien", 12, "2021-11/ITALIEN_2021.pdf#page=1"),
    ("Polonais", 14, "2021-12/POLONAIS_2021.pdf#page=1"),
    ("Portugais", 16, "2021-11/PORTUGAIS_2021.pdf#page=1"),
    ("Russe", 18, "2021-11/RUSSE_2021.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (commentaire et traduction)",
            2021,
            f"{_COMMENTAIRE}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )

_THEME = f"{_LYON}/2021-10/Epreuves-de-Specialite.pdf"

for langue, page, rapport in (
    ("Allemand", 8, "2021-11/ALLEMAND_2021.pdf#page=8"),
    ("Anglais", 9, "2021-11/ANGLAIS_2021.pdf#page=13"),
    ("Chinois", 10, "2021-11/CHINOIS_2021_0.pdf#page=2"),
    ("Espagnol", 11, "2021-11/ESPAGNOL_2021.pdf#page=5"),
    ("Italien", 12, "2021-11/ITALIEN_2021.pdf#page=4"),
    ("Russe", 13, "2021-11/RUSSE_2021.pdf#page=7"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (thème Lyon)",
            2021,
            f"{_THEME}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )
