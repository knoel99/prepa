"""Écrits scientifiques de la filière PC, concours X et X-ENS 2020."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Maths PC",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_PC_sujet_Math.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_PC_rap_eMath.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_PC_sujet_ChiA.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_PC_rap_eChiA.pdf",
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_PC_sujet_PhyA.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_PC_rap_ePhyA.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/07/20_pc_ephy_b.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/20_PC_rap_ePhyB.pdf",
    ),
]
