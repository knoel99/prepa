"""Sujet des Olympiades de mathématiques vérifié, session 2026.

Lien seulement : le fichier reste sur mathematiques.ac-normandie.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Olympiades de mathématiques",
        "Première",
        "Exercices nationaux",
        2026,
        "https://mathematiques.ac-normandie.fr/IMG/pdf/oly26_eds_national.pdf",
        lien_seulement=True,
    ),
]
