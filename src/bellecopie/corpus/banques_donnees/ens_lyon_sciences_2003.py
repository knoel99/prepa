"""Écrits du second concours scientifique de l’ENS de Lyon, session 2003."""

from ._second_concours_lyon import ecrit

_ARCHIVES = "data/filieres-universitaires/annales-du-second-concours/session-2003"

EPREUVES = [
    ecrit(
        2003,
        "Biologie-biochimie",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_biologie_biochimie.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_biologie_biochimie.pdf",
    ),
    ecrit(
        2003,
        "Chimie",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_chimie.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_chimie.pdf",
    ),
    ecrit(
        2003,
        "Géosciences",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_geosciences.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_geosciences.pdf",
    ),
    ecrit(
        2003,
        "Informatique",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_informatique.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_informatique.pdf",
    ),
    ecrit(
        2003,
        "Mathématiques",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_mathematiques.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_mathematiques.pdf",
    ),
    ecrit(
        2003,
        "Physique",
        f"{_ARCHIVES}/sujet-ecrit-2003-second-concours_physique.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2003/rapport-2003-second-concours_ecrit_physique.pdf",
    ),
]
