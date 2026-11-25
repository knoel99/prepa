"""Compositions de mathématiques propres à l’École polytechnique en 2003."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Première composition de mathématiques",
        2003,
        "https://www.wikiprepa.fr/concours/data/x_maths-1_mp_2003.pdf",
        "https://www.wikiprepa.fr/concours/data/x_maths-1_mp_2003_rapport_jury.pdf",
        sujet_provenance=(
            "Première composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par WikiPrépa. Le "
            "sujet porte sur le comportement asymptotique des solutions d’une équation "
            "différentielle."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Deuxième composition de mathématiques",
        2003,
        "https://www.wikiprepa.fr/concours/data/x_maths-2_mp_2003.pdf",
        "https://www.wikiprepa.fr/concours/data/x_maths-2_mp_2003_rapport_jury.pdf",
        sujet_provenance=(
            "Deuxième composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par WikiPrépa. Le "
            "sujet porte sur la trigonalisation simultanée d’endomorphismes unipotents."
        ),
    ),
]
