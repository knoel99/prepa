"""Sujets de BTS STI vérifiés, session 2018.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BTS",
        "Audiovisuel",
        "e3 bts mav metier du montage et de la postproduction",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/9927/9927-bts-ma-mmp-ptes-sujet-2018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — dossier reponses 2018",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/10024/10024-u51-dossier-reponses-2018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — dossier technique 2018",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/10024/10024-u51-dossier-technique-2018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — garde u51 2018",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/10024/10024-page-de-garde-u51-2018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — travail demande 2018",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/10024/10024-u51-dossier-travail-demande-2018.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "CIM",
        "e51 bts cim juin — u51 corrige 2018",
        2018,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/10024/10024-u51-corrige-2018.pdf",
        lien_seulement=True,
    ),
]
