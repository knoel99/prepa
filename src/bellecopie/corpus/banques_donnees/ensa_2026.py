"""Sujet d'admission de l'ENSA Bourges vérifié, session 2026.

Lien seulement : le fichier reste sur ensa-bourges.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENSA Bourges",
        "1re année",
        "Questionnaire d'admission",
        2026,
        "https://ensa-bourges.fr/wp-content/uploads/2026/01/Questionnaire_admissions_2026.pdf",
        lien_seulement=True,
    ),
]
