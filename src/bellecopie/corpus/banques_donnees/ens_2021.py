"""Épreuves écrites des ENS, session 2021."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2021,
        f"{_PSL}/2021_mp_sujet_mathc.pdf",
        f"{_PSL}/21_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2021,
        f"{_PSL}/21_mp_sujet_mathd.pdf",
        f"{_PSL}/21_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2021, "Chimie B", "2021/09/21_pc_sujet_chib.pdf", "2021/11/21_PC_rap_eChiB.pdf"),
    ecrit_pc(2021, "Physique C", "2021/09/21_pc_sujet_phyc.pdf", "2021/11/21_PC_rap_ePhysC.pdf"),
    ecrit_pc(
        2021, "Physique-chimie", "2021/05/21_pc_suj_phychi.pdf", "2021/06/21_pc_rap_ephychi.pdf"
    ),
]
