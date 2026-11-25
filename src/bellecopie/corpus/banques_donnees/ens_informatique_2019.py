"""Écrits d’informatique de Polytechnique et des ENS, session 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MP_sujet_InfoMath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/12/19_MP_rap_eInfoMath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Informatique B",
        2019,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/10/2019_MPPC_sujet_InfoB.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2019/11/19_PC_rap_eInfoB.pdf",
        sujet_provenance=("Composition commune de deux heures pour les filières MP, PC et PSI."),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (6 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2020/01/19_MP_rap_eInfoB.pdf",
            ),
        ),
    ),
]
