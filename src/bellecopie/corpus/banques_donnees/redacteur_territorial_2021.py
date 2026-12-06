from ._redacteur_territorial import session

EPREUVES = session(
    2021,
    "cdg69-r-ext-2021-sujet-note.pdf",
    {
        "finances": "cdg69-r-ext-2021-sujet-questions-finances.pdf",
        "droit_public": "cdg69-r-ext-2021-sujet-questions-droitpublic.pdf",
        "action_sociale": "cdg69-r-ext-2021-sujet-questions-ass.pdf",
        "droit_civil": "cdg69-r-ext-2021-sujet-questions-droitcivil.pdf",
    },
    {
        "finances": "cdg69-r-int_3c-2021-sujet-note-finances.pdf",
        "droit_public": "cdg69-r-int_3c-2021-sujet-note-droitpublic.pdf",
        "action_sociale": "cdg69-r-int_3c-2021-sujet-note-ass.pdf",
        "droit_civil": "cdg69-r-int_3c-2021-sujet-note-droitcivil.pdf",
    },
)
