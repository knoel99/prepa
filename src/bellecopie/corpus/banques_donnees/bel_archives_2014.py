"""Archives publiques du concours BEL, session 2014."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Histoire contemporaine",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/BL/14_BLSES_histoire.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/BL/histoire%20commun%20%C3%A9crit.pdf",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Meilleure copie publiée",
                "https://www.ens.psl.eu/IMG/file/concours/2014/BL/copie_histoire_BL_2014_web.pdf",
            ),
        ),
    ),
]
