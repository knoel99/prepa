"""Écrits du second concours scientifique de l’ENS de Lyon, session 2004."""

from ._second_concours_lyon import ecrit

_ARCHIVES = "data/filieres-universitaires/annales-du-second-concours/session-2004"

EPREUVES = [
    ecrit(
        2004,
        "Biologie-biochimie",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_biologie_biochimie.pdf",
    ),
    ecrit(
        2004,
        "Chimie",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_chimie.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2004/rapport-2004-second-concours_ecrit_chimie.pdf",
    ),
    ecrit(
        2004,
        "Géosciences",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_geosciences.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2004/rapport-2004-second-concours_ecrit_geosciences.pdf",
    ),
    ecrit(
        2004,
        "Informatique",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_informatique.pdf",
    ),
    ecrit(
        2004,
        "Mathématiques",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_mathematiques.pdf",
    ),
    ecrit(
        2004,
        "Physique",
        f"{_ARCHIVES}/sujet-ecrit-2004-second-concours_physique.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2004/rapport-2004-second-concours_ecrit_physique.pdf",
    ),
]
