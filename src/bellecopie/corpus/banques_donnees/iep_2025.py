"""Concours commun du réseau ScPo (IEP), entrée en 1re année, session 2025.

Relevé du 2026-11-16 sur https://www.reseau-scpo.fr/annales-2025 et /rapports-de-jury. Histoire et
langues : PDF (« samedi 26 avril 2025 »). Questions contemporaines : énoncés en texte sur la page
d'annales, sans PDF (extraction textuelle dédiée). Rapport de jury de 6 pages commun aux trois
épreuves. Langues : sans programme à injecter.
"""

from ..banques import EpreuveExterne

_IMG = "https://www.reseau-scpo.fr/IMG/pdf"
_RAPPORT = f"{_IMG}/rapport_sur_le_concours_2025_vf.pdf"

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2025,
        "https://www.reseau-scpo.fr/annales-2025",
        _RAPPORT,
        sujet_format="html",
    ),
    EpreuveExterne("IEP", "1A", "Histoire", 2025, f"{_IMG}/hist_principal_cc.pdf", _RAPPORT),
    EpreuveExterne("IEP", "1A", "Anglais", 2025, f"{_IMG}/ang_principal_cc.pdf", _RAPPORT),
    EpreuveExterne("IEP", "1A", "Allemand", 2025, f"{_IMG}/all_principal_cc.pdf", _RAPPORT),
    EpreuveExterne("IEP", "1A", "Espagnol", 2025, f"{_IMG}/esp_principal_cc.pdf", _RAPPORT),
    EpreuveExterne("IEP", "1A", "Italien", 2025, f"{_IMG}/ita_principal_cc.pdf", _RAPPORT),
]
