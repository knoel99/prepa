"""Sujets de la Banque PT vérifiés, session 2019.

Lien seulement : le fichier reste sur www.banquept.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2019,
        "https://www.banquept.fr/documents/2019/si_b_2019_pt.zip",
        lien_seulement=True,
    ),
]
