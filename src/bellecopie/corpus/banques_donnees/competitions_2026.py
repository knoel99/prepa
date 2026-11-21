"""Sujets et rapports officiels du lot competitions, session 2026."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Concours général",
        "Lycée",
        "Maths",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26cglmathpdf-126959.pdf",
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "rapport-de-jury-cgl-math-2026-130485.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général",
        "Terminale ST2S",
        "Sciences et techniques sanitaires et sociales",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/26cglstsspdf-126992.pdf",
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "rapport-de-jury-cglstss2026-130183.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général des métiers",
        "Cuisine et commercialisation et services en restauration",
        "Culture professionnelle - admissibilité",
        2026,
        "https://eduscol.education.gouv.fr/sites/default/files/document/"
        "26-cgm-cuicsr-e2-sujet-129367.pdf",
        lien_seulement=True,
    ),
]
