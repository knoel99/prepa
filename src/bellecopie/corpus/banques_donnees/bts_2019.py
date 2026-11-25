"""Sujets de BTS STI vérifiés, session 2019.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim juin — e4 corrige 2019",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11190/11190-bts-cim-e4-corrige-2019.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e4 bts cim juin — sujet e4 2019",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11190/11190-bts-cim-sujet-e4-2019.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — e51 corrige 2019",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11195/11195-bts-cim-e51-corrige-2019.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — e51 dt 2019",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11195/11195-bts-cim-e51-dt-2019.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — e51 td 2019",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11195/11195-bts-cim-e51-td-2019.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e41 bts environnement nucleaire juin",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12770/12770-bts19-ene4mod-u41-sujet.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e42 bts environnement nucleaire juin",
        2019,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/12771/12771-bts19-ene4jct-u42-sujet.pdf",
        lien_seulement=True,
    ),
]
