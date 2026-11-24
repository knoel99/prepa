"""Mathématiques C (inter-ENS) et D (Ulm), session 2015, filière MP."""

from ..banques import EpreuveExterne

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
