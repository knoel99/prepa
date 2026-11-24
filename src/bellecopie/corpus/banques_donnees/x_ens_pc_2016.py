"""Écrits scientifiques de la filière PC, concours X et X-ENS 2016."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Maths PC",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_pc_sujet_maths.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/11/16_pc_rap_emath.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_pc_sujet_chimiea.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/11/16_pc_rap_echia.pdf",
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/05/16_pc_sujet_phys_a.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2018/02/16_PC_rapport_EphyA.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2016,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/04/16_pc_suj_phyb.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2016/11/16_pc_rap_ephyb.pdf",
    ),
]
