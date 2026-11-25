"""Sujets de BTS STI vérifiés, session 2022.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim mai — e51 2022 corrige",
        2022,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/15715/15715-bts-cim-e51-2022-corrige.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim mai — e51 2022 sujet",
        2022,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/15715/15715-bts-cim-e51-2022-sujet.pdf",
        lien_seulement=True,
    ),
]
