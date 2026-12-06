from ._redacteur_territorial import session

EPREUVES = session(
    2023,
    "2023_c_red_ext_note_metropole.pdf",
    {
        "finances": "2023_c_red_q_fi.pdf",
        "droit_public": "2023_c_red_ext_q_dp.pdf",
        "action_sociale": "2023_c_red_ext_q_ass_bat.pdf",
        "droit_civil": "2023_c_red_ext_q_dc.pdf",
    },
    {
        "finances": "2023_c_red_note_fi_int-3c.pdf",
        "droit_public": "2023_c_red_int_note_dp.pdf",
        "action_sociale": "2023_c_red_int_note_ass_bat.pdf",
        "droit_civil": "2023_c_red_int_note_dc.pdf",
    },
)
