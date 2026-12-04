"""Écrits communs de français et de langue vivante en MP, PC et PSI en 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Français",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MPPC_sujet_Fr.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/12/21_MPPC_rapport_eFra.pdf",
        sujet_provenance=(
            "Garde p. 1. Hans Blumenberg, Description de l’homme, édition française de 2011."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Allemand",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MPPC_sujet_All.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_MPPC_rapport_eAll.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Télétravail et transformations du travail. Le BO du 4 "
            "juillet 2019 fixe quatre langues à compter de 2020. L’index ENS de PC mentionne "
            "aussi le chinois sans pièce jointe."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Anglais",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MPPC_sujet_Ang.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_MPPC_rapport_eAng.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Effets environnementaux de l’intelligence artificielle. Le "
            "BO du 4 juillet 2019 fixe quatre langues à compter de 2020. L’index ENS de PC "
            "mentionne aussi le chinois sans pièce jointe."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Arabe",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MPPC_sujet_Arabe.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_MPPC_rapport_eArabe.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. Histoire des épidémies et réponses arabes à la pandémie. "
            "Le BO du 4 juillet 2019 fixe quatre langues à compter de 2020. L’index ENS de PC "
            "mentionne aussi le chinois sans pièce jointe."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Espagnol",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_MPPC_sujet_Esp.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_MPPC_rapport_eEsp.pdf",
        sujet_provenance=(
            "Garde et consignes p. 1. La monarchie espagnole et le débat sur la République. Le "
            "BO du 4 juillet 2019 fixe quatre langues à compter de 2020. L’index ENS de PC "
            "mentionne aussi le chinois sans pièce jointe."
        ),
    ),
]
