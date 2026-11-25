"""Écrits d’informatique de Polytechnique et des ENS, session 2012."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2012/mp2012_sujet_infomath_ulc.pdf",
        None,
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_informatique_b.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/12_pc_rap_ecrit_info_2h_xec.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (9 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/12_mp_rap_ecrit_info_2h_xc.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2012,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2012.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Couverture optimale "
            "»."
        ),
    ),
]
