"""Écrits d’informatique de Polytechnique et des ENS, session 2022."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2022,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2022/09/22_mp_sujet_InfoMath.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2022/12/22_mp_rap_eInfoMath.pdf",
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
]
