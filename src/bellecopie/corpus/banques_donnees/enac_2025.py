"""Sujets de l'ENAC vérifiés, session 2025. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Anglais",
        2025,
        "https://www.calameo.com/read/0045461234ca9c3d864ea",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Maths",
        2025,
        "https://www.calameo.com/read/004546123a226112feb73",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC EPL",
        "EPL externe",
        "Annales Physique",
        2025,
        "https://www.calameo.com/read/004546123a45aee874bb4",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Anglais",
        2025,
        "https://www.calameo.com/read/004546123e947e37003de",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Français",
        2025,
        "https://www.calameo.com/read/004546123f10f1457f556",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Maths",
        2025,
        "https://www.calameo.com/read/00454612317951407f889",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Physique",
        2025,
        "https://www.calameo.com/read/00454612360621517ab29",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC IESSA",
        "IESSA - CPGE",
        "Annales (sujets) CPGE",
        2025,
        "https://www.calameo.com/read/004546123ef81ca99fc91",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC IESSA",
        "IESSA - GEII",
        "Annales (sujets) GEII",
        2025,
        "https://www.calameo.com/read/004546123b90205227d1a",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC TSEEAC",
        "TSEEAC externe",
        "Annales",
        2025,
        "https://www.calameo.com/read/004546123894cc0ebb11a",
        lien_seulement=True,
    ),
]
