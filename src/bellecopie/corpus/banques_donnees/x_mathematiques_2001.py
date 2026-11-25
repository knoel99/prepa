"""Compositions de mathématiques propres à l’École polytechnique en 2001."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Première composition de mathématiques",
        2001,
        "https://www.wikiprepa.fr/concours/data/x_maths-1_mp_2001.pdf",
        None,
        sujet_provenance=(
            "Première composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par WikiPrépa."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Deuxième composition de mathématiques",
        2001,
        "https://www.wikiprepa.fr/concours/data/x_maths-2_mp_2001.pdf",
        None,
        sujet_provenance=(
            "Deuxième composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par WikiPrépa."
        ),
    ),
]
