"""Sujets de BTS STI vérifiés, session 2021.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim juin",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13512/13512-bts-cim-corrige-e4-2021.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — corrige e51 2021",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13513/13513-bts-cim-corrige-e51-2021.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — sujet e51 2021",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13513/13513-bts-cim-sujet-e51-2021.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CRSA",
        "bts crsa",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13615/13615-modeles-sw-e51-52-2021.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CRSA",
        "e4 bts crsa juin sujet 1",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13616/13616-epreuve-e4-bts-crsa-2021-sujet-1.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CRSA",
        "e4 bts crsa juin sujet 2",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13617/"
        "13617-epreuve-e4-bts-crsa-2021-elements-de-correction-2_0.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CRSA",
        "e51 bts crsa juin — 2021 sujet 2",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13618/13618-epreuve-e51-bts-crsa-2021-sujet-2.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CRSA",
        "e51 bts crsa juin — elements de correction",
        2021,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/13618/"
        "13618-epreuve-e51-bts-crsa-2021-elements-de-correction.pdf",
        lien_seulement=True,
    ),
]
