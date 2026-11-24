"""Écrits scientifiques de la filière PC, concours X et X-ENS 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Maths PC",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_PC_sujet_Math.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_PC_rap_eMath.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_PC_sujet_ChiA.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_PC_rap_eChiA_v2.pdf",
    ),
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_PC_sujet_PhyA.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_PC_rap_ePhysA.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2021,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/07/2021_PC_sujet_PhyB.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2021/10/21_PC_rap_ePhysB.pdf",
    ),
]
