"""Épreuves écrites des ENS, session 2016."""

from ..banques import EpreuveExterne
from ._ens_pc import ecrit_pc

_PSL = "https://www.ens.psl.eu/IMG/file/concours/2016"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2016,
        f"{_PSL}/sujets/MPI/16_sujet_mpi_mathc.pdf",
        f"{_PSL}/rapports/mpi-i/16_mp_rap_math_c.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2016,
        f"{_PSL}/sujets/MPI/16_sujet_mpi_mathd.pdf",
        f"{_PSL}/rapports/mpi-i/16_mp_rap_emath_d.pdf",
    ),
]

EPREUVES += [
    ecrit_pc(2016, "Chimie B", "2016/05/16_pc_sujet_chib.pdf", "2016/10/16_pc_rap_echib.pdf"),
    ecrit_pc(2016, "Physique C", "2016/05/16_pc_sujet_phyc.pdf", "2016/09/16_pc_rap_ephyc.pdf"),
    ecrit_pc(
        2016, "Physique-chimie", "2016/04/16_pc_suj_phychi.pdf", "2016/10/16_pc_rap_phychi_lyon.pdf"
    ),
]
