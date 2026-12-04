"""Épreuves de mathématiques de l’École polytechnique en 1987."""

from ._x_options_historiques import composition, epreuve_ta

EPREUVES = [
    composition(1987, "M", 1, "1e53022cf87337a94d07"),
    composition(1987, "M-P", 2, "552210a87f999bf46b1e"),
    composition(1987, "P", 1, "20cd4cac870f6454738b"),
    epreuve_ta(1987, "1", "d05c8e57f22779798fce"),
    epreuve_ta(1987, "2", "0a94eca6e44a56de85b3"),
    epreuve_ta(1987, "p", "ecb11c92844c565b0509"),
]
