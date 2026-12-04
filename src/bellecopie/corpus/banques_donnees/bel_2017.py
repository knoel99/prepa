"""Sujets vérifiés de la Banque d’épreuves littéraires pour la session 2017."""

from ..banques import EpreuveExterne

_JURYS = "https://www.ens-lyon.fr/sites/default/files"

EPREUVES = []

_COMMUNES = (
    "https://www.ens-lyon.fr/sites/default/files/2017-11/"
    "2017-ecrits-communs-ses_1506586985330_0.pdf"
)
for matiere, page in (
    ("Philosophie", 1),
    ("Histoire contemporaine", 2),
    ("Mathématiques", 3),
    ("Sciences sociales", 10),
    ("Composition française", 21),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "BL",
            matiere,
            2017,
            f"{_COMMUNES}#page={page}",
            rapport_url=(
                "https://www.ens.psl.eu/sites/default/files/17_maths_com_ecrit.pdf"
                if matiere == "Mathématiques"
                else None
            ),
            lien_seulement=True,
        )
    )

_COMMENTAIRE = (
    "https://www.ens-lyon.fr/sites/default/files/2017-11/"
    "17-bel-commentaire-et-traduction-lve_1506586192589_0.pdf"
)
for matiere, page, jury in (
    ("Allemand (commentaire et traduction)", 2, "2018-03/ALLEMAND_2017.pdf#page=1"),
    ("Anglais (commentaire et traduction)", 4, "2018-03/ANGLAIS_2017%20.pdf#page=1"),
    ("Arabe (commentaire et traduction)", 6, "2018-03/ARABE_2017.pdf#page=1"),
    ("Chinois (commentaire et traduction)", 8, "2018-03/CHINOIS_2017.pdf#page=1"),
    ("Espagnol (commentaire et traduction)", 10, "2018-03/ESPAGNOL_2017.pdf#page=1"),
    ("Grec moderne (commentaire et traduction)", 12, "2018-03/grec_moderne%202017.pdf#page=1"),
    ("Italien (commentaire et traduction)", 14, "2018-03/ITALIEN_2017.pdf#page=1"),
    ("Polonais (commentaire et traduction)", 16, "2018-03/POLONAIS_2017.pdf#page=1"),
    ("Portugais (commentaire et traduction)", 18, "2018-03/PORTUGAIS_2017.pdf#page=1"),
    ("Russe (commentaire et traduction)", 20, "2018-03/RUSSE_2017.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2017,
            f"{_COMMENTAIRE}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )

_SPECIALITES = (
    "https://www.ens-lyon.fr/sites/default/files/2017-11/"
    "17-bel-epreuves-de-specailite-lyon_1506586608686_0.pdf"
)
for matiere, page, jury in (
    ("Deuxième composition de philosophie (Lyon)", 2, "2018-03/PHILO_TC_SP_2017.pdf#page=5"),
    ("Version latine (Lyon)", 3, "2018-03/LATIN_2017.pdf#page=1"),
    ("Étude de texte français (Lyon)", 4, "2018-03/LETTRES_MODERNES_2017.pdf#page=1"),
    ("Explication de documents historiques (Lyon)", 6, "2018-03/HISTOIRE_2017.pdf#page=4"),
    ("Allemand (thème Lyon)", 8, "2018-03/ALLEMAND_2017.pdf#page=8"),
    ("Anglais (thème Lyon)", 9, "2018-03/ANGLAIS_2017%20.pdf#page=11"),
    ("Chinois (thème Lyon)", 10, "2018-03/CHINOIS_2017.pdf#page=2"),
    ("Espagnol (thème Lyon)", 11, "2018-03/ESPAGNOL_2017.pdf#page=11"),
    ("Italien (thème Lyon)", 12, "2018-03/ITALIEN_2017.pdf#page=3"),
    ("Portugais (thème Lyon)", 13, "2018-03/PORTUGAIS_2017.pdf#page=4"),
    ("Russe (thème Lyon)", 14, "2018-03/RUSSE_2017.pdf#page=4"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2017,
            f"{_SPECIALITES}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )

_ARTS = (
    "https://www.ens-lyon.fr/sites/default/files/2017-11/"
    "17-bel-epreuves-en-arts_1506586794135_0.pdf"
)
for matiere, page, jury in (
    ("Études cinématographiques", 2, "2018-03/Etudes%20cin%C3%A9matographiques_2017.pdf#page=1"),
    ("Études théâtrales", 3, "2018-03/Etudes%20th%C3%A9%C3%A2trales_2017.pdf#page=1"),
    (
        "Histoire et théorie des arts",
        4,
        "2018-03/Histoire%20et%20th%C3%A9orie%20des%20arts_2017.pdf#page=1",
    ),
    ("Histoire de la musique", 5, "2018-03/Musique_2017.pdf#page=1"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2017,
            f"{_ARTS}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )

_OPTIONS_BL = "https://www.ens-lyon.fr/sites/default/files/2017-11/ecrits-communs-optionnels-ses-2017_1506587060551.pdf"
_PSL = "https://www.ens.psl.eu/sites/default/files"

for matiere, page, rapport in (
    ("Géographie", 1, None),
    ("Version latine", 4, "17_latin_opt_ecrit.pdf"),
    ("Version grecque", 5, None),
    ("Allemand", 7, "17_allemand_opt_ecrit.pdf"),
    ("Anglais", 13, "17_BL_anglais_opt_ecrit.pdf"),
    ("Arabe", 20, None),
    ("Espagnol", 24, "17_BL_espagnol_opt_ecrit.pdf"),
    ("Italien", 30, "17_BL_italien_opt_ecrit.pdf"),
    ("Russe", 36, "17_russe_opt_ecrit.pdf"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "BL",
            matiere,
            2017,
            f"{_OPTIONS_BL}#page={page}",
            f"{_PSL}/{rapport}" if rapport else None,
            lien_seulement=True,
        )
    )
