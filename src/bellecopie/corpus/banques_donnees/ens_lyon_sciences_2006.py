"""Écrits du second concours scientifique de l’ENS de Lyon, session 2006."""

from ._second_concours_lyon import ecrit

_ARCHIVES = "data/filieres-universitaires/annales-du-second-concours/session-2006"

EPREUVES = [
    ecrit(
        2006,
        "Biologie-biochimie",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_biologie_biochimie.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2006/rapport-2006-second-concours_ecrit_biologie_biochimie.pdf",
    ),
    ecrit(
        2006,
        "Chimie",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_chimie.pdf",
    ),
    ecrit(
        2006,
        "Géosciences",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_geoscience.pdf",
    ),
    ecrit(
        2006,
        "Informatique",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_informatique.pdf",
    ),
    ecrit(
        2006,
        "Mathématiques",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_mathematiques.pdf",
    ),
    ecrit(
        2006,
        "Physique",
        f"{_ARCHIVES}/sujet-ecrit-2006-second-concours_physique.pdf",
    ),
]
