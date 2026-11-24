"""Épreuves écrites des ENS, session 2018."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2018,
        f"{_PSL}/2018_mpi_sujet_mathc.pdf",
        f"{_PSL}/18_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2018,
        f"{_BANQUE}/2018/05/2018_MPI_sujet_MathD.pdf",
        f"{_PSL}/18_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2018, "Chimie B", "2018/05/2018_PC_sujet_ChiB.pdf", "2018/10/18_pc_rap_eChiB.pdf"),
    ecrit_pc(2018, "Physique C", "2018/05/2018_PC_sujet_PhyC.pdf", "2018/09/18_pc_rap_ePhyC.pdf"),
    ecrit_pc(
        2018,
        "Physique-chimie",
        "2018/05/18_pc_suj_phychi_lyon.pdf",
        "2018/06/18_pc_rap_ephychi_lyon.pdf",
    ),
]
