"""Concours Médecine-Humanités de l’ENS-PSL en 2023."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Les expériences de mort imminente",
        2023,
        "https://web.archive.org/web/20240329005700id_/https://medecine-humanites.ens.fr/wp-content/uploads/2023/06/Sujet-1-EMI-MH2023.pdf",
        "https://web.archive.org/web/20240331041515id_/https://medecine-humanites.ens.fr/wp-content/uploads/2023/06/Rapport-Jury-MH2023.pdf",
        sujet_provenance=(
            "Le jury a organisé deux séances écrites en raison des calendriers "
            "universitaires. Chaque séance portait sur un dossier différent. Fac-similé "
            "conservé dans les archives du Web."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Les déserts médicaux",
        2023,
        "https://web.archive.org/web/20250504030926id_/https://medecine-humanites.ens.fr/wp-content/uploads/2023/06/Sujet-2-deserts-med-MH2023.pdf",
        "https://web.archive.org/web/20240331041515id_/https://medecine-humanites.ens.fr/wp-content/uploads/2023/06/Rapport-Jury-MH2023.pdf",
        sujet_provenance=(
            "Le jury a organisé deux séances écrites en raison des calendriers "
            "universitaires. Chaque séance portait sur un dossier différent. Fac-similé "
            "conservé dans les archives du Web."
        ),
    ),
]
