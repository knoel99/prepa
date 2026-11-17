"""Questions contemporaines du Réseau ScPo, entrée en 1re année, session 2015.

Sources officielles relevées le 17 novembre 2026 ; sujet intégral contrôlé.
Date : 2015-05-30, 08:30–11:30 ; dissertation de 3 h, coefficient 3.
Un seul sujet au choix parmi deux. Rapport pédagogique de la même session.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "IEP",
        "1A",
        "Questions contemporaines",
        2015,
        "https://reseau-scpo.fr/IMG/pdf/sujet-principal-qc-cc1a-2015.pdf",
        "https://reseau-scpo.fr/IMG/pdf/rapport_jury_cc1a_2015-2.pdf",
    ),
]
