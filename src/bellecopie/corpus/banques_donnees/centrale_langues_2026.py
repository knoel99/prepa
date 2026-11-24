"""Options de langue écrite communes aux filières de Centrale-Supélec en 2026."""

from ..banques import EpreuveExterne

_FASCICULE = "https://www.concours-centrale-supelec.fr/sites/default/files/documents/G078-LV009.pdf"

EPREUVES = [
    EpreuveExterne(
        "Centrale-Supélec", "MP-MPI-PC-PSI-TSI", langue, 2026, f"{_FASCICULE}#page={page}"
    )
    for langue, page in (
        ("Allemand", 6),
        ("Arabe", 10),
        ("Chinois", 30),
        ("Espagnol", 13),
        ("Italien", 17),
        ("Portugais", 21),
        ("Russe", 26),
    )
]
