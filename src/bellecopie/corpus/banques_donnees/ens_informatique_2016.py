"""Écrits d’informatique de Polytechnique et des ENS, session 2016."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_mpi_sujet_infomath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/07/16_info_rap_einfomath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_mppc_sujet_Info_2h.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2017/03/16_MP_rap_EinfoB.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures. Le sujet porte sur des groupes de personnes dans un réseau et sur "
            "des requêtes en base de données."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PSI-PT",
        "Informatique",
        2016,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2016.pdf",
        None,
        sujet_provenance=(
            "La garde porte la mention École polytechnique et Écoles normales supérieures "
            "(XCR). Le cahier d’informatique pour les filières PSI et PT dure deux heures et "
            "porte sur le thème « Détection de collisions entre particules »."
        ),
    ),
]
