"""Écrits scientifiques de la filière PC, concours X et X-ENS 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Maths PC",
        2025,
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Maths%20PC%20sujet.pdf",
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_PC_Maths%20OK.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Chimie A",
        2025,
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Chimie%20A%20PC%20sujet.pdf",
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_PC_Chimie%20A.pdf",
    ),
    EpreuveExterne(
        "X-ENS",
        "PC",
        "Physique B",
        2025,
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20B%20PC.pdf",
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Ecrits_PC_Physique_B%20OK.pdf",
    ),
    # Sujet de l’X et reproduction du rapport sur les miroirs à retournement temporel.
    EpreuveExterne(
        "X",
        "PC",
        "Physique A",
        2025,
        "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Physique%20A%20PC%20sujet.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2025/PC_PHYSIQUE_X_1_2025.rapport.pdf",
    ),
]
