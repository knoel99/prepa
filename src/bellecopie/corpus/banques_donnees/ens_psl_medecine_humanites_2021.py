"""Concours Médecine-Humanités de l’ENS-PSL en 2021."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Maladies d’amour, maladies de la jeunesse",
        2021,
        "https://web.archive.org/web/20251114081746id_/https://www.ens.psl.eu/sites/default/files/sujet-mh-2021.pdf",
        None,
        sujet_provenance=(
            "Le sujet annonce trois heures de composition. Les consignes de la session sont "
            "également conservées. Fac-similé conservé dans les archives du Web."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Consignes de l’ENS pour l’écrit 2021",
                "https://www.ens.psl.eu/sites/default/files/consignes-mh-2021.pdf",
            ),
        ),
    ),
]
