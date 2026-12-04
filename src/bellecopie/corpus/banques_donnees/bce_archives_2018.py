"""Annales HEC de la Banque commune d’épreuves, session 2018."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BCE",
        "B/L",
        "Dissertation philosophique (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/260_2018_Sujet.pdf",
        "https://www.concours-bce.com/sites/default/files/importcsv/260_2018_Rapport.pdf",
    ),
    EpreuveExterne(
        "BCE",
        "BEL",
        "Dissertation philosophique (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/263_2018_Sujet.pdf",
        None,
    ),
    EpreuveExterne(
        "BCE",
        "ECE",
        "ESH (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/268_2018_Sujet.pdf",
        None,
    ),
    EpreuveExterne(
        "BCE",
        "ECS",
        "Mathématiques S (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/280_2018_Sujet.pdf",
        None,
    ),
    EpreuveExterne(
        "BCE",
        "ECE",
        "Mathématiques E (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/289_2018_Sujet.pdf",
        "https://www.concours-bce.com/sites/default/files/2019-11/289_2018_Rapport_et_corrig%C3%A9.pdf",
    ),
    EpreuveExterne(
        "BCE",
        "ECT",
        "Management (HEC)",
        2018,
        "https://www.concours-bce.com/sites/default/files/importcsv/299_2018_Sujet.pdf",
        None,
    ),
]
