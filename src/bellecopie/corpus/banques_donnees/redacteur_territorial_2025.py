from ._redacteur_territorial import session

# La série de questions de finances 2025 est déjà dans recrutements_2025.
EPREUVES = session(
    2025,
    "2025_r_ext_sujet_note.pdf",
    {
        "droit_public": "2025_r_ext_sujet_questions_dp.pdf",
        "action_sociale": "2025_r_ext_sujet_questions_ass.pdf",
        "droit_civil": "2025_r_ext_sujet_questions_dc.pdf",
    },
    {
        "finances": "2025_r_int_3c_sujet_note_finances.pdf",
        "droit_public": "2025_r_int_3c_sujet_note_dp.pdf",
        "action_sociale": "2025_r_int_3c_sujet_note_ass.pdf",
        "droit_civil": "2025_r_int_3c_sujet_note_dc.pdf",
    },
)
