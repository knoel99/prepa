"""Questions contemporaines du Réseau ScPo, entrée en 1re année, session 2016.

Sources officielles relevées le 17 novembre 2026 ; sujet intégral contrôlé.
Date : 2016-05-28, 08:30–11:30 ; dissertation de 3 h, coefficient 3.
Un seul sujet au choix parmi deux. Rapport pédagogique de la même session.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2016,
        "https://reseau-scpo.fr/IMG/pdf/cc1a-qc_principal_definitif_2016.pdf",
        "https://reseau-scpo.fr/IMG/pdf/cc_rapport_jury.pdf",
    ),
]
