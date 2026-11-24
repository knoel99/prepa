"""Écrits du second concours scientifique de l’ENS de Lyon, session 2005."""

from ._second_concours_lyon import ecrit

_ARCHIVES = "data/filieres-universitaires/annales-du-second-concours/session-2005"

EPREUVES = [
    ecrit(
        2005,
        "Biologie-biochimie",
        f"{_ARCHIVES}/sujet-ecrit-2005-second.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2005/rapport-2005-second-concours_ecrit_biologie_biochimie.pdf",
    ),
    ecrit(
        2005,
        "Chimie",
        f"{_ARCHIVES}/sujet-ecrit-2005-second-conours_chimie.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2005/rapport-2005-second-concours_ecrit_chimie.pdf",
    ),
    ecrit(
        2005,
        "Géosciences",
        f"{_ARCHIVES}/sujet-ecrit-2005-second-concours_geosciences.pdf",
    ),
    ecrit(
        2005,
        "Informatique",
        f"{_ARCHIVES}/sujet-ecrit-2005-second-concours_informatique.pdf",
    ),
    ecrit(
        2005,
        "Mathématiques",
        f"{_ARCHIVES}/sujet-ecrit-2005-second-concours_mathematiques.pdf",
    ),
    ecrit(
        2005,
        "Physique",
        f"{_ARCHIVES}/sujet-ecrit-2005-second-concours_physique.pdf",
        "data/filieres-universitaires/rapports-des-jurys-du-second-concours/session-2005/rapport-2005-second-concours_ecrit_physique.pdf",
    ),
]
