"""Sujets de l'ENAC vérifiés, session 2026. Le lien ouvre le lecteur Calameo.

Lien seulement : le fichier reste sur calameo.com. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Anglais",
        2026,
        "https://www.calameo.com/read/0045461234e09ebaaf989",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Français",
        2026,
        "https://www.calameo.com/read/004546123832fb5248ebe",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Maths",
        2026,
        "https://www.calameo.com/read/0045461238de60e153b68",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC ICNA interne",
        "ICNA/IEEAC concours interne",
        "Sujet Physique",
        2026,
        "https://www.calameo.com/read/00454612312cb983bfd73",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC IESSA",
        "IESSA - CPGE",
        "Annales (sujets) CPGE",
        2026,
        "https://www.calameo.com/read/00454612350e53a86240e",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC IESSA",
        "IESSA - GEII",
        "Annales (sujets) GEII",
        2026,
        "https://www.calameo.com/read/004546123327ab16d57cf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC IESSA",
        "IESSA - Réseaux et Télécom",
        "Annales (sujets) Réseaux et Télécom",
        2026,
        "https://www.calameo.com/read/004546123d9248d62368a",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "ENAC TSEEAC",
        "TSEEAC externe",
        "Annales",
        2026,
        "https://www.calameo.com/read/0045461232db4bb6f7b15",
        lien_seulement=True,
    ),
]
