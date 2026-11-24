"""Écrits d’informatique de Polytechnique et des ENS, session 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Informatique fondamentale",
        2025,
        "https://www.wikiprepa.fr/concours/data/ens_maths-info_mp-mpi_2025.pdf",
        None,
        sujet_provenance=(
            "Fac-similé de la composition commune des quatre ENS sur WikiPrépa. La garde "
            "indique MP et MPI, vendredi 18 avril 2025, de 14 à 18 heures."
        ),
    ),
]
