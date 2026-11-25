"""Sujets de BTS STI vérifiés, session 2015.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — complet e51 2015",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/5905/"
        "5905-sujet-complet-e51-2015.pdf?dialogFeatures=protocol=http",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — e51 2015 docx",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/5905/5905-sources-sujet-e51-2015-docx.zip",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Environnement nucléaire",
        "sous e42 bts environnement nucleaire juin",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/9148/9148-bts15-ene4jct-u42.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "STI",
        "sous e41 etudes techniques et economiques — u41 2015 corrige",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11690/11690-bts-af-u41-2015-corrige.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "STI",
        "sous e41 etudes techniques et economiques — u41 2015 sujet",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11690/11690-bts-af-u41-2015-sujet.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "STI",
        "sous e51 notice de calculs sujet 2 — u51 2015 corrige",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11695/11695-bts-af-u51-2015-corrige.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "STI",
        "sous e51 notice de calculs sujet 2 — u51 2015 sujet",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11695/11695-bts-af-u51-2015-sujet.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "STI",
        "sous e52 recherche de solutions constructives sujet 1",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/11752/11752-bts-af-u52-2015-sujet1.pdf",
        lien_seulement=True,
    ),
]
