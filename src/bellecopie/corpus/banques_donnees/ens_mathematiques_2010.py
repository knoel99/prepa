"""Écrits de mathématiques des ENS, session 2010."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 1",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-maths1.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-maths1.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris, Lyon et Cachan, en filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 2",
        2010,
        "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-sujet-maths2.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2010/MPI/mp-ecrit-maths2.pdf",
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris, Lyon et Cachan pour "
            "les groupes MP/MPI et I de la filière MP."
        ),
    ),
]
