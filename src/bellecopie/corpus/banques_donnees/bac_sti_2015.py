"""Sujets et corrigés officiels du bac STI vérifiés, session 2015.

Lien seulement : le fichier reste sur sti.eduscol.education.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Corrigé — Le sujet STI2D de Sept 2015 au format Pdf",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/6390/6390-sti2d-2015-sujet-chauffe-eau-corrige-21-01-15.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Le sujet STI2D de Polynésie Juin 2015 au format Pdf",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/6401/6401-sujet-sti2d-polynesie-juin-2015.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Le sujet STI2D de Sept 2015 au format Pdf",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/6390/6390-sti2d-2015-sujet-chauffe-eau-21-01-2015.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "STI2D",
        "Le sujet de Nouvelle Calédonie STI2D au format Pdf pour une lecture rapide",
        2015,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/7034/7034-sujet-et-sti2d-vf-20jan15.pdf",
        lien_seulement=True,
    ),
]
