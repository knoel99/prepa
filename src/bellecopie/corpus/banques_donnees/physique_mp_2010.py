"""Trois écrits de physique de la filière MP, session 2010."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Physique MPI",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-physique.pdf",
        None,
        sujet_provenance=(
            "La garde 10.02M attribue le sujet de cinq heures aux ENS de Paris, Lyon et "
            "Cachan. Il porte sur un microrésonateur optomécanique."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Composition de physique",
        2010,
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2010/MP_PHYSIQUE_X_1_2010.enonce.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_PHYSIQUE_X_1_2010.rapport.pdf",
        sujet_provenance=(
            "Le sujet de quatre heures de l’École polytechnique porte sur la "
            "caractérisation de particules et de pores à l’échelle nanométrique."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Composition de physique et sciences de l’ingénieur",
        2010,
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2010/MP_PHYSIQUE_X_2_2010.enonce.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_PHYSIQUE_X_2_2010.rapport.pdf",
        sujet_provenance=(
            "L’École polytechnique consacre cette composition de quatre heures à la lecture "
            "des disques optiques."
        ),
    ),
]
