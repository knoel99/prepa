"""Écrits d’informatique de Polytechnique et des ENS, session 2015."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2015,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/07/15_mp_sujet_infomath.pdf",
        None,
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2015,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/09/15_mp-pc_sujet_infoB_xelcr.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/01/15_pc_rap_einfob.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (8 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2016/01/15_mp_rap_einfob.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PSI-PT",
        "Informatique",
        2015,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2015.pdf",
        None,
        sujet_provenance=(
            "La garde porte la mention École polytechnique et Écoles normales supérieures "
            "(XCR). Le cahier d’informatique pour les filières PSI et PT dure deux heures et "
            "porte sur le thème « Quand la taille n’est pas un problème »."
        ),
    ),
]
