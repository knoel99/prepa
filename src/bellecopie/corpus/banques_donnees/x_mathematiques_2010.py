"""Compositions de mathématiques propres à l’École polytechnique en 2010."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Première composition de mathématiques",
        2010,
        "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M1_enonce.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_MATHS_X_1_2010.rapport.pdf",
        sujet_provenance=(
            "Première composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par VMaths. Le "
            "rapport des correcteurs porte la désignation « Mathématiques 1 »."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Deuxième composition de mathématiques",
        2010,
        "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2010_MP_M2_enonce.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_MATHS_X_2_2010.rapport.pdf",
        sujet_provenance=(
            "Deuxième composition de mathématiques de quatre heures de l’École "
            "polytechnique, en filière MP. Fac-similé du cahier conservé par VMaths. Le "
            "rapport des correcteurs porte la désignation « Mathématiques 2 »."
        ),
    ),
]
