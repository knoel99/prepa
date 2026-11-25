"""Écrits scientifiques des ENS en PC et physique MPI, session 2009."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique PC1",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/2009_sujet_pc_physique_1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/pc2009_ecri_physique1_U.pdf",
        sujet_provenance=(
            "La garde 92.11P attribue cette composition de 6 heures à l’ENS de Paris."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Physique PC2",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/2009_sujet_pc_physique2.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/pc_ecrit_pc2_lc2009.pdf",
        sujet_provenance=(
            "La garde 92.14P attribue cette composition de 5 heures à deux écoles, les ENS de "
            "Lyon et de Cachan."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Mathématiques",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/2009_sujet_pc_maths.pdf",
        None,
        sujet_provenance=(
            "La garde 92.13P attribue cette composition de 4 heures à trois écoles, les ENS "
            "de Paris, Lyon et Cachan. La ligne de l’épreuve dans l’index PC ne contient "
            "aucun lien vers un rapport écrit."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "PC",
        "Chimie",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/2009_sujet_pc_chimie.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/PC/pc2009_ecri_chimie_ulc.pdf",
        sujet_provenance=(
            "La garde 92.12P attribue cette composition de 5 heures à trois écoles, les ENS "
            "de Paris, Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Physique MPI",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/2009_sujet_mp_physique.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/mp2009_ecrit_phys.pdf",
        sujet_provenance=(
            "La garde 90.02M attribue cette composition de 5 heures à trois écoles, les ENS "
            "de Paris, Lyon et Cachan. L’index INFO associe la même pièce à Paris et Lyon "
            "pour cette voie."
        ),
    ),
]
