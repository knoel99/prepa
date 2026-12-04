"""Annales HEC de la Banque commune d’épreuves, session 2017."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BCE",
        "ECE",
        "ESH (HEC)",
        2017,
        "https://www.concours-bce.com/sites/default/files/importcsv/268_2017_Sujet.pdf",
        None,
    ),
    EpreuveExterne(
        "BCE",
        "ECS",
        "Mathématiques S (HEC)",
        2017,
        "https://www.concours-bce.com/sites/default/files/importcsv/280_2017_Sujet.pdf",
        "https://www.concours-bce.com/sites/default/files/2019-11/280_2017_Rapport_et_corrige.pdf",
    ),
    EpreuveExterne(
        "BCE",
        "ECT",
        "Management (HEC)",
        2017,
        "https://www.concours-bce.com/sites/default/files/importcsv/299_2017_Sujet.pdf",
        None,
    ),
]
