"""Sujets et rapports officiels du lot examens scolaires, session 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac professionnel",
        "Toutes spécialités",
        "Français",
        2025,
        "https://www.education.gouv.fr/sites/default/files/2025-05/"
        "baccalaur-at-professionnel-2025-fran-ais-440073.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CAP",
        "Groupement 1",
        "Mathématiques, physique-chimie",
        2025,
        "https://www.education.gouv.fr/sites/default/files/2025-06/"
        "certificat-d-aptitude-professionnelle-2025-math-matiques-physique-chimie---group"
        "ement-1-440592.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS",
        "Toutes spécialités",
        "Culture générale et expression",
        2025,
        "https://sites.ac-corse.fr/lettres/wp-content/uploads/sites/20/2026/07/BTS2025.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BP",
        "Toutes spécialités",
        "Expression et connaissance du monde, français",
        2025,
        "https://lettres-histoire-geographie.enseigne.ac-lyon.fr/spip/IMG/pdf/"
        "25-bp-p-ecm-fr-me1.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTSA",
        "Toutes options",
        "Traitement de données",
        2025,
        "https://chlorofil.fr/fileadmin/user_upload/sujets-examens/2025/"
        "2025-BTS103-NOR-ME-RE-MA.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "CS",
        "Technicien en énergies renouvelables",
        "Préparation d’une intervention",
        2025,
        "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"
        "concours-examens/18599/18599-1-sujet-renovation-villa-bella-v1.pdf",
        lien_seulement=True,
    ),
]
