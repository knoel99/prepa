"""Écrits d’informatique de Polytechnique et des ENS, session 2014."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mp_suj_infomath.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mpi_rap_ecrit_mathinfo.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_info_b.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_pc_rap_ecrit_info_b.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport du jury pour la filière MP (8 pages)",
                "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_rap_ecrit_info_b.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2014,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2014.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Tournois et "
            "Pronostics »."
        ),
    ),
]
