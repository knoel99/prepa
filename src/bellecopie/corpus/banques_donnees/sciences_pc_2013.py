"""Écrits de mathématiques, physique et chimie en PC, session 2013."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie",
        2013,
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_chi_xeulc.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_rap_echi.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Mathématiques",
        2013,
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_math_xeulc.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_rap_emath.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_pc_phy_a_xe.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2013/PC_PHYSIQUE_X_1_2013.rapport.pdf",
        sujet_provenance=(
            "La garde porte le code XE et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_pc_phy_b_xelc.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2013/PC_PHYSIQUE_X_2_2013.rapport.pdf",
        sujet_provenance=(
            "La garde porte le code XELC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique C",
        2013,
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_phy_c_u.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/PC/13_pc_rap_ephyc.pdf",
        sujet_provenance=(
            "La garde porte le code U et indique une durée de 6 heures."
        ),
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "PC",
        "Physique-chimie",
        2013,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/13_pc_phychi_lyon.pdf",
        None,
        sujet_provenance=(
            "La garde porte le code L et indique une durée de 5 heures. Le rapport propre à cet "
            "écrit reste à retrouver."
        ),
    ),
]
