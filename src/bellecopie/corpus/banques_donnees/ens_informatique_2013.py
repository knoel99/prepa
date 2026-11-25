"""Écrits d’informatique de Polytechnique et des ENS, session 2013."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mp_infomath_ulc.pdf",
        None,
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_mppc_info_b_xec.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2013/MP_INFO_X_2_2013.rapport.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2013,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2013.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Poteaux "
            "télégraphiques »."
        ),
    ),
]
