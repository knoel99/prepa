"""Archives publiques du concours X, session 1865."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Composition mathématique",
        1865,
        "https://www.numdam.org/item/NAM_1865_2_4__425_1.pdf",
        "https://www.numdam.org/item/NAM_1866_2_5__31_1.pdf",
        sujet_provenance=(
            "Nouvelles annales de mathématiques, 2e série, tome 4 (1865), page 425. Le "
            "lieu des centres de cercles passant par le foyer est la composition de "
            "mathématiques, donnée avant l’épreuve distincte de géométrie descriptive et "
            "le calcul trigonométrique."
        ),
    ),
]
