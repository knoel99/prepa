"""Écrits de mathématiques des ENS, session 2007."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 1",
        2007,
        "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_math_mpi1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_ecrit_maths_1.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris, Lyon et Cachan, en "
            "filière MP. Le sommaire de l’ENS publie aussi un corrigé de référence de "
            "quatorze pages."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Corrigé de référence publié par l’ENS (14 pages)",
                "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_corrige_ecrit_maths_1.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques MPI 2",
        2007,
        "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_math_mpi2.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2007/MP/mp_ecrit_maths_2.pdf",
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris, Lyon et Cachan pour "
            "les groupes MP/MPI et I de la filière MP. La garde indique également une "
            "option commune à Paris et Lyon pour le groupe I des filières MP et PC."
        ),
    ),
]
