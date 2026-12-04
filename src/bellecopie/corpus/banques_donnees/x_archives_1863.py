"""Archives publiques du concours X, session 1863."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Composition mathématique",
        1863,
        "https://www.numdam.org/item/NAM_1863_2_2__413_1.pdf",
        "https://www.numdam.org/item/NAM_1864_2_3__277_0.pdf",
        sujet_provenance=(
            "Nouvelles annales de mathématiques, 2e série, tome 2 (1863), page imprimée "
            "413. Le problème des deux cercles correspond à la composition mathématique "
            "ordinaire. Le problème de remplacement publié page 551 est distinct."
        ),
    ),
]
