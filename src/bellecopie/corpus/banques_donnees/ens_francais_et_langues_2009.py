"""Français et langues des ENS, écrits communs aux filières MP et PC en 2009."""

from ..banques import EpreuveExterne

_ARCHIVE = "https://www.ens.psl.eu/IMG/file/concours/2009/"
EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2009,
        _ARCHIVE + "MP/2009_sujet_mp_pc_francais.pdf",
        _ARCHIVE + "PC/pc2009_ecri_francais.pdf",
        sujet_provenance=(
            "La garde 91.08M-P attribue la dissertation de quatre heures aux ENS de Paris, "
            "Lyon et Cachan. Le sujet associe Yourcenar à saint Augustin, Musset et Leiris."
        ),
    ),
]

for langue, option, page, rapport in (
    ("Allemand", "LV1", 2, "PC/pc2009_ecri_allemand_lv1.pdf"),
    ("Anglais", "LV1", 3, "MP/mppc_ecritlv1_anglais.pdf"),
    ("Espagnol", "LV1", 4, None),
    ("Italien", "LV1", 5, None),
    ("Russe", "LV1", 6, None),
    ("Allemand", "LE2", 2, "PC/pc2009_ecri_allemand_le2.pdf"),
    ("Anglais", "LE2", 3, "MP/mppc_ecrit_anglais_le2.pdf"),
    ("Arabe", "LE2", 4, None),
    ("Chinois", "LE2", 5, "MP/mppc2009_ecrit_chinois_le2.pdf"),
    ("Espagnol", "LE2", 6, None),
    ("Italien", "LE2", 7, None),
    ("Japonais", "LE2", 8, None),
    ("Portugais", "LE2", 9, "MP/mppc2009_ecrit_portugais_le2.pdf"),
    ("Russe", "LE2", 10, None),
    ("Grec ancien", "LE2", 11, "MP/mppc2009_le2grec.pdf"),
    ("Latin", "LE2", 12, None),
):
    ecoles = "Paris, Lyon et Cachan" if option == "LV1" else "Paris et Cachan"
    EPREUVES.append(
        EpreuveExterne(
            "ENS",
            "MP-PC",
            f"{langue} ({option})",
            2009,
            _ARCHIVE + f"MP/2009_sujet_mp_pc_{option.lower()}.pdf#page={page}",
            _ARCHIVE + rapport if rapport else None,
            sujet_provenance=(
                f"La garde du fascicule attribue cette épreuve de deux heures aux ENS de {ecoles}. "
                f"Le sujet de {langue.lower()} figure page {page}."
            ),
        )
    )
