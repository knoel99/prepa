"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2024."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2024,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2024_Rapport%20LV%20Espagnol_EcoG1_Oral.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2024_Rapport%20LV%20Espagnol_EcoG1_Oral.pdf",
        sujet_provenance=(
            "Le jury cite trois émissions de DW Español. Pour l’inflation en Argentine et "
            "la semaine "
            "de 40 heures au Mexique, la plateforme indique la veille de la date imprimée dans le "
            "rapport. Les bornes et la durée des extraits écoutés restent inconnues."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "DW Español — Protestas en España contra el turismo de masas",
                "https://www.youtube.com/watch?v=ziUpMflrhes",
            ),
            DocumentComplementaire(
                "sujet",
                "DW Español — Milei baja la inflación en Argentina a costa de una severa recesión",
                "https://www.youtube.com/watch?v=2cj4Izh0Gho",
            ),
            DocumentComplementaire(
                "sujet",
                "DW Español — México se encamina a aprobar la jornada laboral de 40 horas "
                "semanales",
                "https://www.youtube.com/watch?v=iX6jsJAbIoY",
            ),
        ),
    ),
]
