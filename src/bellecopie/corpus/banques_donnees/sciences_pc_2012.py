"""Écrits de mathématiques, physique et chimie en PC, session 2012."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie",
        2012,
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/pc2012_sujet_chimie%5B1%5D.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012PC%20rapportChimieXEULC.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Mathématiques",
        2012,
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/pc2012_sujet_mathematiques%5B1%5D.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/2012PC%20RapportMathXEULC.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2012,
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2012/PC_PHYSIQUE_X_1_2012.enonce.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2013/04/12_pc_rap_ecrit_phy_a_xe.pdf",
        sujet_provenance=(
            "La garde porte le code XE et indique une durée de 4 heures. Le fac-similé de "
            "l’énoncé est conservé par Doc Solus."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_physique_b.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2012/rap_pc2012_e_phy_b.pdf",
        sujet_provenance=(
            "La garde porte le code XELC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique C",
        2012,
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/pc2012_sujet_phy_c_u%5B1%5D.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/PC/rap_pc2012_ecrit_phy_u%5B1%5D.pdf",
        sujet_provenance=(
            "La garde porte le code U et indique une durée de 6 heures."
        ),
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "PC",
        "Physique-chimie",
        2012,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2012/pc2012_sujet_phy_chi_lyon.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2012/rap_pc2012_e_phychy_lyon.pdf",
        sujet_provenance=(
            "La garde porte le code L et indique une durée de 5 heures."
        ),
    ),
]
