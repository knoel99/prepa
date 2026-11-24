"""Épreuves écrites des ENS, session 2017."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2017,
        f"{_BANQUE}/2017/07/2017_MP_sujet_MathC.pdf",
        f"{_PSL}/17_MP_rap_eMathC.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2017,
        f"{_PSL}/2017_MP_sujet_mathD.pdf",
        f"{_PSL}/17_MP_rap_eMathD.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2017, "Chimie B", "2017/05/17_pc_sujet_chiB.pdf", "2017/11/2017_PC_rap_echiB.pdf"),
    ecrit_pc(2017, "Physique C", "2017/05/17_pc_sujet_phyC.pdf", "2017/11/2017_PC_rap_ephyC.pdf"),
    ecrit_pc(
        2017,
        "Physique-chimie",
        "2017/04/17_pc_suj_phychi.pdf",
        "2017/09/17_pc_rap_e_phychi_lyon.pdf",
    ),
]
