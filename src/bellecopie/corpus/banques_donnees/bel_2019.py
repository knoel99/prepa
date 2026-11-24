"""Sujets vérifiés de la Banque d’épreuves littéraires pour la session 2019."""

from ..banques import EpreuveExterne

_JURYS = "https://www.ens-lyon.fr/sites/default/files"

EPREUVES = []

_COMMENTAIRE = (
    "https://www.ens-lyon.fr/sites/default/files/2019-10/"
    "2019%20Commentaire%20et%20traduction%20en%20LVE.pdf"
)
for matiere, page, jury in (
    ("Allemand (commentaire et traduction)", 2, "2019-10/ALLEMAND_2019_0.pdf#page=1"),
    ("Anglais (commentaire et traduction)", 4, "2019-10/Anglais_2019.pdf#page=1"),
    ("Chinois (commentaire et traduction)", 6, None),
    ("Espagnol (commentaire et traduction)", 8, "2019-10/ESPAGNOL_2019_0.pdf#page=1"),
    (
        "Grec moderne (commentaire et traduction)",
        10,
        "2019-10/grec_moderne%202019%20internet.pdf#page=1",
    ),
    ("Italien (commentaire et traduction)", 12, "2019-10/ITALIEN_2019_0.pdf#page=1"),
    ("Portugais (commentaire et traduction)", 14, "2019-10/PORTUGAIS_2019%20internet.pdf#page=1"),
    ("Russe (commentaire et traduction)", 16, "2019-10/RUSSE_2019_0.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2019,
            f"{_COMMENTAIRE}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )

_SPECIALITES = (
    "https://www.ens-lyon.fr/sites/default/files/2019-10/"
    "2019%20Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf"
)
for matiere, page, jury in (
    ("Deuxième composition de philosophie (Lyon)", 2, "2019-11/PHILO_TC_SP_2019_0.pdf#page=9"),
    ("Version latine (Lyon)", 3, "2019-10/LATIN_2019%20internet.pdf#page=1"),
    ("Étude de texte français (Lyon)", 4, "2019-10/LETTRES_MODERNES_2019%20internet.pdf#page=1"),
    ("Explication de documents historiques (Lyon)", 6, "2019-10/HISTOIRE_2019.pdf#page=5"),
    ("Allemand (thème Lyon)", 8, "2019-10/ALLEMAND_2019_0.pdf#page=11"),
    ("Anglais (thème Lyon)", 9, "2019-10/Anglais_2019.pdf#page=15"),
    ("Chinois (thème Lyon)", 10, None),
    ("Espagnol (thème Lyon)", 11, "2019-10/ESPAGNOL_2019_0.pdf#page=6"),
    ("Italien (thème Lyon)", 12, "2019-10/ITALIEN_2019_0.pdf#page=5"),
    ("Russe (thème Lyon)", 13, "2019-10/RUSSE_2019_0.pdf#page=5"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2019,
            f"{_SPECIALITES}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )
