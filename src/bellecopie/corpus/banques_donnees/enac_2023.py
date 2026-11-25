"""Sujets de l'ENAC vérifiés, session 2023. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Anglais",
        2023,
        "https://www.calameo.com/read/004546123a95404adbc38",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Maths",
        2023,
        "https://www.calameo.com/read/0045461236ff3d78d64e2",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Physique",
        2023,
        "https://www.calameo.com/read/004546123e115ba3426bf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Anglais",
        2023,
        "https://www.calameo.com/read/00454612339115c276898",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Français",
        2023,
        "https://www.calameo.com/read/0045461232a13f6ff35ef",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Maths",
        2023,
        "https://www.calameo.com/read/004546123c8180f099ad0",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Physique",
        2023,
        "https://www.calameo.com/read/0045461230aff3e84bbc0",
        lien_seulement=True,
    ),
]
