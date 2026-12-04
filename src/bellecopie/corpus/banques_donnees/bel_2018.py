"""Écrits de langues A/L de la Banque d’épreuves littéraires, session 2018."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"

_COMMENTAIRE = f"{_LYON}/2018-10/2018%20commentaire%20et%20traduction%20en%20LVE.pdf"

EPREUVES = []

# L’intercalaire italien occupe la page PDF 16. Le texte rectifié commence page 17,
# le portugais page 19 et le russe page 21.
for langue, page, rapport in (
    ("Allemand", 2, "2018-11/Fascicule%20ALLEMAND_2018.pdf#page=1"),
    ("Anglais", 4, "2018-11/Fascicule%20Anglais_2018.pdf#page=1"),
    ("Arabe", 6, "2018-11/Fascicule%20ARABE_2018.pdf#page=1"),
    ("Chinois", 8, "2018-11/Fascicule%20CHINOIS_2018.pdf#page=1"),
    ("Espagnol", 10, "2018-11/Fascicule%20ESPAGNOL_2018.pdf#page=1"),
    ("Grec moderne", 12, "2018-11/Fascicule%20grec_moderne%202018.pdf#page=1"),
    ("Hébreu", 14, "2018-11/Fascicule%20HEBREU_2018.pdf#page=1"),
    ("Italien", 17, "2018-11/Fascicule%20ITALIEN_2018.pdf#page=1"),
    ("Portugais", 19, "2018-11/Fascicule%20PORTUGAIS_2018.pdf#page=1"),
    ("Russe", 21, "2018-11/Fascicule%20RUSSE_2018.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (commentaire et traduction)",
            2018,
            f"{_COMMENTAIRE}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )

_THEME = f"{_LYON}/2018-10/2018%20%C3%A9preuves%20de%20sp%C3%A9cialit%C3%A9.pdf"

for langue, page, rapport in (
    ("Allemand", 8, "2018-11/Fascicule%20ALLEMAND_2018.pdf#page=8"),
    ("Anglais", 9, "2018-11/Fascicule%20Anglais_2018.pdf#page=14"),
    ("Chinois", 10, "2018-11/Fascicule%20CHINOIS_2018.pdf#page=2"),
    ("Espagnol", 11, "2018-11/Fascicule%20ESPAGNOL_2018.pdf#page=10"),
    ("Italien", 12, "2018-11/Fascicule%20ITALIEN_2018.pdf#page=4"),
    ("Russe", 13, "2018-11/Fascicule%20RUSSE_2018.pdf#page=4"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            f"{langue} (thème Lyon)",
            2018,
            f"{_THEME}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
        )
    )
