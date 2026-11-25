"""Écrits de mathématiques des ENS, session 2008."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 1",
        2008,
        "https://www.ens.psl.eu/IMG/file/concours/2008/MP/mp_sujet_maths_mpi1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2008/MP/mp_ecrit_maths_mpi1.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris, Lyon et Cachan, en filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques MPI 2",
        2008,
        "https://www.ens.psl.eu/IMG/file/concours/2008/MP/mp_sujet_maths_mpi2.pdf",
        None,
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris, Lyon et Cachan pour "
            "les groupes MP/MPI et I de la filière MP. La garde indique également une "
            "option commune à Paris et Lyon pour le groupe I des filières MP et PC."
        ),
    ),
]
