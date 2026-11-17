"""Concours commun du réseau ScPo (IEP), entrée en 1re année, session 2026 (25 avril 2026).

Relevé du 2026-11-16 sur https://www.reseau-scpo.fr/annales-2026. Rapport de jury 2026 non publié
(seul le rapport public Parcoursup, statistiques, figure sur /rapports-de-jury) : à relever à sa
parution. Les noms de fichiers 2026 sont génériques (sans année) et seront sans doute écrasés.
"""

from ..banques import EpreuveExterne

_IMG = "https://www.reseau-scpo.fr/IMG/pdf"

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2026,
        "https://www.reseau-scpo.fr/annales-2026",
        sujet_format="html",
    ),
    EpreuveExterne("IEP", "1A", "Histoire", 2026, f"{_IMG}/his_sujet_principal.pdf"),
    EpreuveExterne("IEP", "1A", "Anglais", 2026, f"{_IMG}/ang_sujet_principal_2026.pdf"),
    EpreuveExterne("IEP", "1A", "Allemand", 2026, f"{_IMG}/all_sujet_principal.pdf"),
    EpreuveExterne("IEP", "1A", "Espagnol", 2026, f"{_IMG}/esp_sujet_principal.pdf"),
    EpreuveExterne("IEP", "1A", "Italien", 2026, f"{_IMG}/ita_sujet_principal.pdf"),
]
