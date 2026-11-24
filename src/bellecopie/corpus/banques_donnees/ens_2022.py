"""Épreuves écrites des ENS, session 2022."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2022,
        f"{_BANQUE}/2022/09/22_mp_sujet_MathC.pdf",
        f"{_PSL}/22_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2022,
        f"{_PSL}/22_mp_sujet_mathd.pdf",
        f"{_PSL}/22_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2022, "Chimie B", "2022/09/22_pc_sujet_ChiB.pdf", "2022/11/22_PC_rapport_eChi_U.pdf"),
    ecrit_pc(2022, "Physique C", "2022/09/22_pc_sujet_PhyC.pdf", "2022/08/22_pc_rap_ePhy_U.pdf"),
    ecrit_pc(
        2022,
        "Physique-chimie",
        "2022/05/22_pc_sujet_phychi.pdf",
        "2022/07/22_pc_rap_phychi_lyon.pdf",
    ),
]
