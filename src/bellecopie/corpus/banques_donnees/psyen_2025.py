"""Sujets des concours de PsyEN vérifiés, session 2025.

Lien seulement : le fichier reste sur www.education.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "PsyEN",
        "Concours",
        "Sujet 474802",
        2025,
        "https://www.education.gouv.fr/sites/default/files/document/474802.pdf",
        lien_seulement=True,
    ),
]
