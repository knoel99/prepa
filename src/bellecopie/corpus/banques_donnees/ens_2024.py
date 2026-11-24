"""Épreuves écrites des ENS, session 2024."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2024,
        f"{_PSL}/24_mp_sujet_mathc.pdf",
        f"{_PSL}/24_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2024,
        f"{_PSL}/24_mp_sujet_mathd.pdf",
        f"{_PSL}/24_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2024, "Chimie B", "2024/08/24_pc_sujet_ChiB.pdf", "2024/08/24_pc_rap_eChiB.pdf"),
    ecrit_pc(2024, "Physique C", "2024/08/24_pc_sujet_PhyC.pdf", "2024/10/24_pc_rap_ePhyC.pdf"),
    ecrit_pc(
        2024,
        "Physique-chimie",
        "2024/07/24_pc_sujet_phychi.pdf",
        "2024/07/24_pc_rap_phychi_lyon.pdf",
    ),
]
