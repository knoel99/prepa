"""Archives publiques du concours X, session 1858."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Composition mathématique",
        1858,
        "https://www.numdam.org/item/NAM_1858_1_17__349_1.pdf",
        None,
        sujet_provenance=(
            "Relevé contemporain dans les Nouvelles annales de mathématiques, 1re série, "
            "tome 17 (1858), p. 349. Numérisation Numdam. La composition mathématique est "
            "distincte du calcul trigonométrique et de l’épure."
        ),
    ),
]
