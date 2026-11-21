"""Mathématiques au DNB 2026, deux séries avec le sujet du ministère."""

from ..banques import EpreuveExterne

_MINISTERE = "https://www.education.gouv.fr/sites/default/files/document/"

EPREUVES = [
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques",
        2026,
        _MINISTERE + "diplome-national-du-brevet-2026-mathematiques-serie-generale-518657.pdf",
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques",
        2026,
        _MINISTERE
        + "diplome-national-du-brevet-2026-mathematiques-serie-professionnelle-518630.pdf",
    ),
]
