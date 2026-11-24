"""Écrits du second concours scientifique de l’ENS de Lyon, session 2023."""

from ._second_concours_lyon import ecrit

EPREUVES = [
    ecrit(
        2023,
        "Biologie-biochimie",
        "uploads/2023/10/2c2023_bio.pdf",
        "uploads/2023/08/23_2CC_rap_eBio.pdf",
    ),
    # La garde indique 2022. Le rapport 2023 identifie les quatre parties sur le thiophène.
    ecrit(
        2023,
        "Chimie",
        "uploads/2023/10/2c2023_chimie.pdf",
        "uploads/2023/11/23_2CC_rap_eChi.pdf",
    ),
    ecrit(
        2023,
        "Géosciences",
        "uploads/2023/10/2c2023_ST.pdf",
        "uploads/2023/10/23_2CC_rap_eST.pdf",
    ),
    ecrit(
        2023,
        "Informatique",
        "uploads/2023/10/2c2023_info.pdf",
        "uploads/2023/10/23_2CC_rap_eInfo.pdf",
    ),
    ecrit(
        2023,
        "Mathématiques",
        "uploads/2023/10/2c2023_math_V2.pdf",
        "uploads/2023/08/23_2CC_rap_eMath.pdf",
    ),
    ecrit(
        2023,
        "Physique",
        "uploads/2023/06/23_2c_sujet_physique.pdf",
        "uploads/2023/10/23_2CC_rap_ePhy.pdf",
    ),
]
