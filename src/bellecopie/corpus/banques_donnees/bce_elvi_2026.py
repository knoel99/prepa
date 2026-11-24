"""Options de langues ELVi de la voie ECG pour les écrits BCE 2026."""

from ._commerce import bce

_FASCICULES = {
    "75-GB": ("2026-04/75%20GB%20-%20LANGUE_VIVANTE_A_ELVI_ALLEMAND_ANGLAIS_ESPAGNOL.pdf"),
    "75-AR": ("2026-04/75%20AR%20-%20LANGUE_VIVANTE_A_ELVI_ARABE_ITALIEN_PORTUGAIS_RUSSE.pdf"),
    "76-GB": ("2026-04/76%20GB%20-%20LANGUE_VIVANTE_B_ELVI_ALLEMAND_ANGLAIS_ESPAGNOL.pdf"),
    "76-AR": ("2026-04/76%20AR%20-%20LANGUE_VIVANTE_B_ELVI_ARABE_ITALIEN_PORTUGAIS_RUSSE.pdf"),
    "76-CH": ("2026-04/76%20CH%20-%20LANGUE_VIVANTE_B_ELVI_CHINOIS_HEBREU_JAPONAIS_POLONAIS.pdf"),
}

EPREUVES = [
    bce(2026, "ECG", matiere, int(code[:2]), f"{_FASCICULES[code]}#page={page}", rapport)
    for matiere, code, page, rapport in (
        (
            "Allemand LVA (ELVi)",
            "75-GB",
            2,
            "2026-11/75%20-%20Allemand%20LVA%20ELVi%202026.pdf",
        ),
        (
            "Anglais LVA (ELVi)",
            "75-GB",
            8,
            "2026-10/75%20-%20Anglais%20LVA%20ELVi%202026.pdf",
        ),
        (
            "Espagnol LVA (ELVi)",
            "75-GB",
            14,
            "2026-10/75%20-%20Espagnol%20LVA%20Elvi%202026.pdf",
        ),
        ("Arabe littéral LVA (ELVi)", "75-AR", 2, None),
        (
            "Italien LVA (ELVi)",
            "75-AR",
            8,
            "2026-11/75%20-%20Italien%20LVA%20ELVi%202026.pdf",
        ),
        (
            "Portugais LVA (ELVi)",
            "75-AR",
            13,
            "2026-09/75%20-%20Portugais%20LVA%20Elvi%202026.pdf",
        ),
        (
            "Russe LVA (ELVi)",
            "75-AR",
            18,
            "2026-09/75%20%20-%20Russe%20LVA%20Elvi%202026.pdf",
        ),
        (
            "Allemand LVB (ELVi)",
            "76-GB",
            2,
            "2026-11/76%20-%20Allemand%20LVB%20Elvi%202026.pdf",
        ),
        (
            "Anglais LVB (ELVi)",
            "76-GB",
            7,
            "2026-10/76%20-%20Anglais%20LVB%20Elvi%202026.pdf",
        ),
        (
            "Espagnol LVB (ELVi)",
            "76-GB",
            12,
            "2026-11/76%20-%20Espagnol%20LVB%20Elvi%202026.pdf",
        ),
        ("Arabe littéral LVB (ELVi)", "76-AR", 2, None),
        (
            "Italien LVB (ELVi)",
            "76-AR",
            8,
            "2026-11/76%20-%20Italien%20LVB%20Elvi%202026.pdf",
        ),
        (
            "Portugais LVB (ELVi)",
            "76-AR",
            12,
            "2026-09/76%20-%20Portugais%20LVB%20Elvi%202026_0.pdf",
        ),
        (
            "Russe LVB (ELVi)",
            "76-AR",
            17,
            "2026-09/76%20%20-%20Russe%20LVB%20Elvi%202026.pdf",
        ),
        (
            "Chinois LVB (ELVi)",
            "76-CH",
            2,
            "2026-10/76%20-%20Chinois%20LVB%20ELVi%202026.pdf",
        ),
        ("Hébreu LVB (ELVi)", "76-CH", 8, None),
        (
            "Japonais LVB (ELVi)",
            "76-CH",
            16,
            "2026-09/76%20%20-%20Japonais%20LVB%20Elvi%202026.pdf",
        ),
        ("Polonais LVB (ELVi)", "76-CH", 20, None),
    )
]
