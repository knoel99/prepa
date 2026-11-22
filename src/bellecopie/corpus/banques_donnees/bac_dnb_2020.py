"""Sujets officiels du bac et du DNB vérifiés, session 2020.

Lien seulement : le fichier reste sur le site du ministère. Produit par
``scripts/generer_registre_scolaire.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20genmatnc1pdf-94269.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre) — Amérique du Nord",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20genmatan1pdf-97995.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre) — Centres étrangers",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20genmatg11pdf-98016.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Générale",
        "Mathématiques (septembre) — Métropole — La Réunion",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20genmatmeag1pdf-94161.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (décembre)",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20promatnc1pdf-94290.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "DNB",
        "Professionnelle",
        "Mathématiques (septembre)",
        2020,
        "https://eduscol.education.gouv.fr/sites/default/files/document/20promatmeag1pdf-94164.pdf",
        lien_seulement=True,
    ),
]
