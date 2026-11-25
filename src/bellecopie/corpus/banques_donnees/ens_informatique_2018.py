"""Écrits d’informatique de Polytechnique et des ENS, session 2018."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_INFO_sujet_InfoMath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_info_rap_eInfoMath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Informatique B",
        2018,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/05/2018_MPPC_sujet_InfoB.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/11/18_PC_rap_eInfoB.pdf",
        sujet_provenance=("Composition commune de deux heures pour les filières MP, PC et PSI."),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (9 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2018/10/18_MP_rap_eInfoB.pdf",
            ),
        ),
    ),
]
