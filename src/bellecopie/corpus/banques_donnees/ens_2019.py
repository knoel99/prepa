"""Épreuves écrites des ENS, session 2019."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2019,
        f"{_PSL}/19_mpi_mathc_sujet.pdf",
        f"{_BANQUE}/2019/10/19_MP_rap_eMathC.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2019,
        f"{_PSL}/19_mpi_mathd_sujet.pdf",
        f"{_PSL}/19_mp_rap_emathd_u.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2019, "Chimie B", "2019/05/19_pc_chiB_sujet.pdf", "2019/09/19_pc_rap_echib.pdf"),
    ecrit_pc(2019, "Physique C", "2019/11/2019_PC_sujet_PhyC.pdf", "2019/11/19_PC_rap_ePhyC.pdf"),
    ecrit_pc(
        2019,
        "Physique-chimie",
        "2019/05/19_pc_phychi_lyon_sujet.pdf",
        "2019/06/19_pc_rap_ephychi_lyon.pdf",
    ),
]
