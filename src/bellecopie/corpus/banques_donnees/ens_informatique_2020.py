"""Écrits d’informatique de Polytechnique et des ENS, session 2020."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2020,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/11/2020_MP_sujet_InfoMath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2020/12/20_MP_rap_eInfoMath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
]
