"""Écrits de mathématiques des ENS, session 2012."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2012,
        "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_math_c_ulc%5B1%5D.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_mathC_ulc_mpi2012%5B1%5D.pdf",
        sujet_provenance=(
            "La garde porte la mention ULC. L’épreuve de quatre heures est commune à Ulm, "
            "Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2012,
        "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/mp2012_sujet_math_d_6h_u%5B1%5D.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2012/MP%20I/rap_ecrit_mathD_u_mpi2012.pdf",
        sujet_provenance=(
            "Composition de mathématiques D de six heures propre à l’ENS de la rue d’Ulm, "
            "en filière MP. Le rapport provient de l’ENS. La banque MP renvoie deux fois "
            "au sujet."
        ),
    ),
]
