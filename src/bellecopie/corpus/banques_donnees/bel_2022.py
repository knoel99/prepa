"""Sujets vérifiés de la Banque d’épreuves littéraires pour la session 2022."""

from ..banques import EpreuveExterne

_JURYS = "https://www.ens-lyon.fr/sites/default/files"

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques",
        2022,
        f"{_PSL}/bl_22_mathematiques.pdf",
        f"{_PSL}/2022_bl_rapport_ecrit_mathematiques.pdf",
    ),
]

_COMMENTAIRE = (
    "https://www.ens-lyon.fr/sites/default/files/2022-11/"
    "Session-2022_BEL_Commentaire%20et%20traduction.pdf"
)
for matiere, page, jury in (
    ("Allemand (commentaire et traduction)", 2, "2022-11/Allemand%202022_0.pdf#page=2"),
    ("Anglais (commentaire et traduction)", 4, "2022-11/Anglais%202022.pdf#page=2"),
    ("Arabe (commentaire et traduction)", 6, None),
    ("Chinois (commentaire et traduction)", 8, "2022-11/Chinois%202022.pdf#page=2"),
    ("Espagnol (commentaire et traduction)", 10, "2022-11/Espagnol%202022.pdf#page=2"),
    ("Italien (commentaire et traduction)", 12, "2022-11/Italien%202022_0.pdf#page=2"),
    ("Japonais (commentaire et traduction)", 14, "2022-11/Japonais%202022.pdf#page=2"),
    ("Polonais (commentaire et traduction)", 16, None),
    ("Portugais (commentaire et traduction)", 18, "2022-11/Portugais%202022.pdf#page=2"),
    ("Russe (commentaire et traduction)", 20, "2022-11/Russe%202022.pdf#page=2"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2022,
            f"{_COMMENTAIRE}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )

_SPECIALITES = (
    "https://www.ens-lyon.fr/sites/default/files/2022-11/"
    "Session-2022_BEL_Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf"
)
for matiere, page, jury in (
    ("Deuxième composition de philosophie (Lyon)", 2, "2022-11/Philosophie%202022.pdf#page=10"),
    ("Version latine (Lyon)", 3, "2022-11/Latin%202022.pdf#page=2"),
    ("Étude de texte français (Lyon)", 4, "2022-11/Lettres%20modernes%202022.pdf#page=2"),
    ("Explication de documents historiques (Lyon)", 6, "2022-11/Histoire%202022.pdf#page=22"),
    ("Allemand (thème Lyon)", 8, "2022-11/Allemand%202022_0.pdf#page=13"),
    ("Anglais (thème Lyon)", 9, "2022-11/Anglais%202022.pdf#page=20"),
    ("Arabe (thème Lyon)", 10, None),
    ("Chinois (thème Lyon)", 11, "2022-11/Chinois%202022.pdf#page=5"),
    ("Espagnol (thème Lyon)", 12, "2022-11/Espagnol%202022.pdf#page=11"),
    ("Italien (thème Lyon)", 13, "2022-11/Italien%202022_0.pdf#page=8"),
    ("Portugais (thème Lyon)", 14, "2022-11/Portugais%202022.pdf#page=7"),
    ("Russe (thème Lyon)", 15, "2022-11/Russe%202022.pdf#page=11"),
):
    EPREUVES.append(
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            2022,
            f"{_SPECIALITES}#page={page}",
            f"{_JURYS}/{jury}" if jury else None,
            lien_seulement=True,
        )
    )
