"""Sujets de la Banque PT vérifiés, session 2020.

Lien seulement : le fichier reste sur www.banquept.fr. Produit par
``scripts/generer_registre_vague2.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Physique B - thermodynamique",
        2020,
        "https://www.banquept.fr/documents/2020/ph_b_th_2020_pt.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles A",
        2020,
        "https://www.banquept.fr/documents/2020/si_a_2020_pt.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2020,
        "https://www.banquept.fr/documents/2020/si_b_2020_pt.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles C",
        2020,
        "https://www.banquept.fr/documents/2020/si_c_2020_pt.zip",
        lien_seulement=True,
    ),
]
