"""Archives publiques du concours X, session 1859."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Composition mathématique",
        1859,
        "https://www.numdam.org/item/NAM_1859_1_18__296_0.pdf",
        None,
        sujet_provenance=(
            "Relevé contemporain publié dans les Nouvelles annales de mathématiques, 1re "
            "série, tome 18 (1859), p. 296. L’article couvre plusieurs épreuves "
            "distinctes. Seule la rubrique Composition mathématique correspond à cette "
            "fiche. Numérisation Numdam."
        ),
    ),
]
