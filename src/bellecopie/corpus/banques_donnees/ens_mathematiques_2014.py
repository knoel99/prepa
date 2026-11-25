"""Écrits de mathématiques des ENS, session 2014."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_mathC_MP.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mp_rap_ecrit_mathC.pdf",
        sujet_provenance=(
            "La garde porte la mention ULCR. L’épreuve de quatre heures est commune à "
            "Ulm, Lyon, Cachan et Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2014,
        "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_sujet_mathD_MP.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2014/MPI/14_mp_rap_ecrit_mathD.pdf",
        sujet_provenance=(
            "Composition de mathématiques D de six heures propre à l’ENS de la rue d’Ulm, "
            "en filière MP."
        ),
    ),
]
