"""Épreuves écrites des ENS, session 2023."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2023,
        f"{_BANQUE}/2023/10/23_mp_sujet_MathC.pdf",
        f"{_PSL}/23_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2023,
        f"{_BANQUE}/2023/09/23_mp_sujet_MathD.pdf",
        f"{_PSL}/23_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2023, "Chimie B", "2023/09/23_pc_sujet_ChiB.pdf", "2023/10/23_pc_rap_eChimieB.pdf"),
    ecrit_pc(2023, "Physique C", "2023/09/23_pc_sujet_PhyC.pdf", "2023/11/23_pc_rap_ePhyC.pdf"),
    ecrit_pc(
        2023,
        "Physique-chimie",
        "2023/05/23_pc_sujet_phychi.pdf",
        "2023/07/23_pc_rap_phychi_lyon.pdf",
    ),
]
