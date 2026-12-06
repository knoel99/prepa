from ._redacteur_territorial import session

EPREUVES = session(
    2019,
    "noteext.pdf",
    {
        "finances": "questionsfinances.pdf",
        "droit_public": "questiondp.pdf",
        "action_sociale": "questionsass.pdf",
        "droit_civil": "questionsdc.pdf",
    },
    {
        "finances": "notefinances.pdf",
        "droit_public": "notedp.pdf",
        "action_sociale": "noteass.pdf",
        "droit_civil": "notedc.pdf",
    },
)
