"""Sujets de BTS STI vérifiés, session 2016.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim juin",
        2016,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/7407/7407-sujet-complet-e4-2016.pdf",
        lien_seulement=True,
    ),
]
