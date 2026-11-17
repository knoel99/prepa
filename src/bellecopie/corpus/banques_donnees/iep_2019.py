"""Questions contemporaines du Réseau ScPo, entrée en 1re année, session 2019.

Sources officielles relevées le 17 novembre 2026 ; sujet intégral contrôlé.
Date : 2019-05-25, 08:30–11:30 ; dissertation de 3 h, coefficient 3.
Un seul sujet au choix parmi deux. Rapport pédagogique de la même session.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2019,
        "https://reseau-scpo.fr/IMG/pdf/qc-sujet-principal.pdf",
        "https://reseau-scpo.fr/IMG/pdf/191219_rapport_du_jury_2019.pdf",
    ),
]
