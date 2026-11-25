"""Écrits d’informatique de Polytechnique et des ENS, session 2017."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2017,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/07/2017_MPI_sujet_InfoMath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/12/17_MP_rap_eInfoMath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC-PSI",
        "Informatique B",
        2017,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/07/2017_MPPC_sujet_infoB.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/11/17_PC_rap_eInfoB.pdf",
        sujet_provenance=("Composition commune de deux heures pour les filières MP, PC et PSI."),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (5 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2017/11/17_MP_rap_eInfoB.pdf",
            ),
        ),
    ),
]
