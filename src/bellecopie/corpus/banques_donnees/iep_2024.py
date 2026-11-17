"""Questions contemporaines du Réseau ScPo, entrée en 1re année, session 2024.

Sources officielles relevées le 17 novembre 2026 ; sujet intégral contrôlé.
Date : 2024-04-20, 09:00–12:00 ; dissertation de 3 h, coefficient 3.
Un seul sujet au choix parmi deux. Aucun rapport pédagogique de correction observé.
Les attendus pré-examen et rapports administratifs ne sont pas un jury de correction.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2024,
        "https://reseau-scpo.fr/concours-commun-2024-les-sujets",
        None,
        sujet_format="html",
    ),
]
