"""Écrits de mathématiques, physique et chimie en PC, session 2011."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie",
        2011,
        "https://www.ens.psl.eu/IMG/file/concours/2011/PC/pc2011_sujet_chimie.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rap_ecrit_chimie_xeulc_pc2011.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Mathématiques",
        2011,
        "https://www.ens.psl.eu/IMG/file/concours/2011/PC/pc2011_sujet_maths.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rap_ecrit_math_xeulc_pc2011.pdf",
        sujet_provenance=(
            "La garde porte le code XEULC et indique une durée de 4 heures. Le rapport de la "
            "banque PC commente les questions sur la fonction Gamma et les matrices. Le lien de "
            "l’index de l’ENS conduit à un autre problème sur la diffusion."
        ),
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2011,
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2011/PC_PHYSIQUE_X_1_2011.enonce.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2011/PC_PHYSIQUE_X_1_2011.rapport.pdf",
        sujet_provenance=(
            "La garde porte le code XE et indique une durée de 4 heures. Le fac-similé de "
            "l’énoncé est conservé par Doc Solus."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20PC%20SUJET%20ECRIT%20PHYSIQUE%20B%20-XELC.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rap_ecrit_physique_b_xelc_pc2011.pdf",
        sujet_provenance=(
            "La garde porte le code XELC et indique une durée de 4 heures."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "PC",
        "Physique C",
        2011,
        "https://www.ens.psl.eu/IMG/file/concours/2011/PC/pc2011_sujet_phys_pc1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2011/PC/pc2011_ecrit_phys_u.pdf",
        sujet_provenance=(
            "La garde porte le code U et indique une durée de 6 heures. L’index de l’ENS emploie "
            "aussi l’intitulé « Physique PC1 »."
        ),
    ),
    EpreuveExterne(
        "ENS de Lyon",
        "PC",
        "Physique-chimie",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/annales-de-la-banque-pc/session-2011/2011%20Physique_Chimie_PC.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rapport_ecrit_pc_lyon_pc2011.pdf",
        sujet_provenance=(
            "La garde porte le code L et indique une durée de 5 heures."
        ),
    ),
]
