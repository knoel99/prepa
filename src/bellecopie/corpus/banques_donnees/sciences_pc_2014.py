"""Écrits de mathématiques, physique et chimie en PC, session 2014."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_sujet_chimieA_PC.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_pc_rap_ecrit_chi_A.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures. Les index nomment "
            "cette composition « Chimie A ». La garde indique « Chimie »."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Chimie B",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_sujet_chiB_PC.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_pc_rap_ecrit_chi_B_u.pdf",
        sujet_provenance=(
            "La garde porte le code U et indique une durée de 6 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Mathématiques",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_sujet_math_PC.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_pc_rap_ecrit_math.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_pc_suj_phy_a.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_pc_rap_ecrit_physique_a.pdf",
        sujet_provenance=(
            "La garde porte le code XE et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_sujet_phyB_PC.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_pc_rap_ecrit_phy_B.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures. Le sujet porte XEULC. "
            "Le rapport sur les instruments de musique porte XELC. Les deux documents traitent du "
            "même problème."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique C",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_sujet_phyC_PC.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/PC/14_pc_rap_ecrit_phy_C_u.pdf",
        sujet_provenance=(
            "La garde porte le code U et indique une durée de 6 heures."
        ),
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "PC",
        "Physique-chimie",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/11/14_pc_suj_phychi_lyon.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/11/14_pc_rap_phychi_lyon.pdf",
        sujet_provenance=(
            "La garde porte le code L et indique une durée de 5 heures."
        ),
    ),
]
