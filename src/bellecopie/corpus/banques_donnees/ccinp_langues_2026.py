"""Options de LVA de l’écrit commun CCINP 2026 utilisé par les ENS en TSI."""

from ..banques import EpreuveExterne

_ARCHIVE = "https://www.concours-commun-inp.fr/_resource/annales%20%C3%A9crits/2026/Ep%20communes"

EPREUVES = [
    EpreuveExterne(
        "CCINP",
        "MP-MPI-PC-PSI-TPC-TSI",
        langue,
        2026,
        f"{_ARCHIVE}/{fascicule}.pdf#page={page}",
        f"{_ARCHIVE}/LV_ECRIT_2026_05.10.pdf#page={jury}",
    )
    for langue, fascicule, page, jury in (
        ("Allemand", "2026_LVA6AllArabe", 2, 3),
        ("Arabe", "2026_LVA6AllArabe", 5, 15),
        ("Espagnol", "2026_LVA6AU", 2, 19),
        ("Italien", "2026_LVA6AU", 6, 23),
        ("Portugais", "2026_LVA6AU", 10, 26),
        ("Russe", "2026_LVA6AU", 14, 28),
    )
]
