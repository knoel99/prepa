"""Sujets de SAENES vérifiés, session 2026.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet sacn cas pratique session 2026 518801",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-sacn-cas-pratique-session-2026-518801.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "SAENES",
        "Externe",
        "sujet sacn qrc session 2026 518804",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "sujet-sacn-qrc-session-2026-518804.pdf",
        lien_seulement=True,
    ),
]
