"""Concours Médecine-Humanités de l’ENS-PSL en 2022."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Le suicide assisté",
        2022,
        "https://www.ens.psl.eu/sites/default/files/sujet-a-mh2022.pdf",
        "https://www.ens.psl.eu/sites/default/files/rapport-jury-mh2022docx.pdf",
        sujet_provenance=(
            "Le jury a organisé deux séances écrites, avec un dossier différent pour chacune."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Guerre et humanité",
        2022,
        "https://web.archive.org/web/20240216135532id_/https://www.ens.psl.eu/sites/default/files/sujet-b-mh2022.pdf",
        "https://www.ens.psl.eu/sites/default/files/rapport-jury-mh2022docx.pdf",
        sujet_provenance=(
            "Le jury a organisé deux séances écrites, avec un dossier différent pour chacune. "
            "Fac-similé conservé dans les archives du Web."
        ),
    ),
]
