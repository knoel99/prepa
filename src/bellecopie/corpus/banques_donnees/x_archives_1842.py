"""Archives publiques du concours X, session 1842."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Questions écrites Paris",
        1842,
        "https://www.numdam.org/item/NAM_1842_1_1__385_0.pdf",
        None,
        sujet_provenance=(
            "Nouvelles annales de mathématiques, 1re série, tome 1 (1842), page 385. "
            "Relevé contemporain numérisé par Numdam. L’observation sur le grand concours "
            "et les questions d’examen des pages suivantes sont des rubriques distinctes."
        ),
    ),
]
