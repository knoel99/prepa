"""Épreuves écrites des ENS, session 2020."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2020,
        f"{_PSL}/20_mp_mathc_sujet.pdf",
        f"{_PSL}/20_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2020,
        f"{_PSL}/20_mp_mathd_sujet.pdf",
        f"{_PSL}/20_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2020, "Chimie B", "2020/11/2020_PC_sujet_ChiB.pdf", "2020/11/20_PC_rap_eChiB.pdf"),
    ecrit_pc(2020, "Physique C", "2020/11/2020_PC_sujet_PhyC.pdf", "2020/11/20_PC_rap_ePhyC.pdf"),
    ecrit_pc(2020, "Physique-chimie", "2020/07/20_pc_ephychi.pdf", "2020/09/20_pc_rap_ephychi.pdf"),
]
