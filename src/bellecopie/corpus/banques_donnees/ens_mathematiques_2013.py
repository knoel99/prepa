"""Écrits de mathématiques des ENS, session 2013."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2013,
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_math_c_ulc.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_emathc.pdf",
        sujet_provenance=(
            "La garde porte la mention ULC. L’épreuve de quatre heures est commune à Ulm, "
            "Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2013,
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mp_math_d_u.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2013/MPI/13_mpi_rap_emathd.pdf",
        sujet_provenance=(
            "Composition de mathématiques D de six heures propre à l’ENS de la rue d’Ulm, "
            "en filière MP."
        ),
    ),
]
