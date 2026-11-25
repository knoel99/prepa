"""Écrits de mathématiques des ENS, session 2009."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 1",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/2009_sujet_mp_math_mpi1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/mp2009_ecrit_Math1.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris, Lyon et Cachan, en filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 2",
        2009,
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/2009_sujet_mp_math_mpi2.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/mp2009_ecri_mathmpi2.pdf",
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris, Lyon et Cachan pour "
            "les groupes MP/MPI et I de la filière MP."
        ),
    ),
]
