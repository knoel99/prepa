"""Sujets de la Banque PT vérifiés, session 2021.

Lien seulement : le fichier reste sur www.banquept.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2021,
        "https://www.banquept.fr/documents/2021/si_b_2021_pt.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles C",
        2021,
        "https://www.banquept.fr/documents/2021/si_c_2021_pt.zip",
        lien_seulement=True,
    ),
]
