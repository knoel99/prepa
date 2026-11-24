"""Écrits scientifiques de la filière PC, concours X et X-ENS 2015."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Maths PC",
        2015,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/09/15_pc_sujet_maths_xeulc.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/01/15_pc_rap_emath.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2015,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/09/15_pc_sujet_chimieA_xeulc.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/12/15_pc_rap_echia.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2015,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/09/15_pc_sujet_physiqueB_xeulc.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/01/15_pc_rap_ephyb.pdf",
    ),
    # Les deux fac-similés concordent sur la télémétrie laser Terre–Lune.
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2015,
        "https://wikiprepa.fr/concours/data/x_physique-a_pc_2015.pdf",
        "https://wikiprepa.fr/concours/data/x_physique-a_pc_2015_rapport_jury.pdf",
        sujet_provenance="Sujet reproduit par WikiPrépa",
    ),
]
