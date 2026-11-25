"""Sujets de l'inspection du travail vérifiés, session 2025.

Lien seulement : le fichier reste sur travail-emploi.gouv.fr. Produit par
``scripts/generer_registre_vague3.py``.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Droit privé",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N3_EXTERNE%20INTERNE%20DROIT%20PRIVE.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Droit public",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N3_EXTERNE%20INTERNE%20DROIT%20PUBLIC.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Epreuve 1 : composition",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/EPREUVE_N1_EXTERNE.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Epreuve 2 : cas pratiques droit du travail et droit social européen",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N2_EXTERNE%20INTERNE%203C.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Epreuve sur dossier",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N1_INTERNE%203C.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Santé et sécurité au travail, ergonomie et organisation du travail",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N3_EXTERNE%20INTERNE%20SST.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Inspection du travail",
        "Inspecteur",
        "Économie de l'entreprise, politiques de l'emploi et politiques sociales",
        2025,
        "https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-06/"
        "EPREUVE_N3_EXTERNE%20INTERNE%20ECONOMIE.pdf",
        lien_seulement=True,
    ),
]
