"""Mathématiques C (inter-ENS) et D (Ulm), session 2016, filière MP."""

from ..banques import EpreuveExterne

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
