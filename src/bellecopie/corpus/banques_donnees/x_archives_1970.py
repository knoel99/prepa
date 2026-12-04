"""Archives publiques du concours X, session 1970."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Mathématiques 1",
        1970,
        "https://1970.polytechnique.org/x/Concours/Maths_1.pdf",
        None,
        sujet_provenance=(
            "Fac-similé conservé sur le site de la promotion X 1970. L’en-tête du sujet "
            "indique École polytechnique, concours 1970, première composition de "
            "mathématiques et durée de 4 heures. Aucun rapport spécifique ni copie "
            "individuelle identifié sur la page du concours."
        ),
    ),
]
