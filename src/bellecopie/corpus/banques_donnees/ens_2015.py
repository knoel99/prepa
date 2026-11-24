"""Épreuves écrites des ENS, session 2015."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/IMG/file/concours/2015"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2015,
        f"{_PSL}/MPI/sujets/sujet_mpi_mathc2015.pdf",
        f"{_PSL}/MPI/rapports/15_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2015,
        f"{_PSL}/MPI/sujets/sujet_mpi_mathd2015.pdf",
        f"{_PSL}/MPI/rapports/15_mp_rap_emathd.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2015, "Chimie B", "2015/05/15_pc_sujet_chib_u.pdf", "2015/07/15_pc_rap_echib.pdf"),
    ecrit_pc(2015, "Physique C", "2015/05/15_pc_sujet_phyc_u.pdf", "2015/07/15_pc_rap_ephyc.pdf"),
    ecrit_pc(2015, "Physique-chimie", "2015/05/15_pc_sujet_phychi_l_web.pdf"),
]
