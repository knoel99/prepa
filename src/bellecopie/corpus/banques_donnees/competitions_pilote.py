"""Écrits scolaires identifiés sur les sites des organisateurs et des académies.

Éduscol répertorie séparément les disciplines, les voies et les phases du concours
général. La culture professionnelle est une seule épreuve commune à deux spécialités.
Les olympiades de géosciences de 2022 étaient écrites ; le format actuel est un projet.
"""

from ..banques import EpreuveExterne

_EDUSCOL = "https://eduscol.education.gouv.fr/sites/default/files/document/"
_MATHS_2025 = "https://pedagogie.ac-montpellier.fr/sites/default/files/2025-03/Sujet%20national.pdf"

EPREUVES = [
    EpreuveExterne(
        "Concours général",
        "Lycée",
        "Maths",
        2026,
        _EDUSCOL + "26cglmathpdf-126959.pdf",
        _EDUSCOL + "rapport-de-jury-cgl-math-2026-130485.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général",
        "Terminale ST2S",
        "Sciences et techniques sanitaires et sociales",
        2026,
        _EDUSCOL + "26cglstsspdf-126992.pdf",
        _EDUSCOL + "rapport-de-jury-cglstss2026-130183.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Concours général des métiers",
        "Cuisine et commercialisation et services en restauration",
        "Culture professionnelle - admissibilité",
        2026,
        _EDUSCOL + "26-cgm-cuicsr-e2-sujet-129367.pdf",
        lien_seulement=True,
    ),
    *(
        EpreuveExterne(
            "Olympiades nationales de mathématiques", voie, "Épreuve nationale", 2025, _MATHS_2025
        )
        for voie in ("Première spécialité mathématiques", "Première hors spécialité mathématiques")
    ),
    EpreuveExterne(
        "Olympiades internationales de mathématiques",
        "Lycée",
        "Mathématiques",
        1959,
        "https://www.imo-official.org/assets/documents/problems/1959/1959_eng.pdf",
    ),
    EpreuveExterne(
        "Olympiades internationales de mathématiques",
        "Lycée",
        "Mathématiques",
        2025,
        "https://www.imo-official.org/assets/documents/problems/2025/2025_fre.pdf",
    ),
    EpreuveExterne(
        "Olympiades nationales de la chimie",
        "Lycée",
        "Épreuve collaborative",
        2025,
        "https://www.olympiades-chimie.fr/app/uploads/2025/07/"
        "epreuve-collaborative-2025-sujet-06.05.25.pdf",
    ),
    EpreuveExterne(
        "Olympiades nationales de géosciences",
        "Lycée",
        "La Réunion Mayotte Métropole",
        2022,
        "https://pedagogie.ac-toulouse.fr/daac/system/files/2022-11/"
        "Sujet%20OAG%202022%20Mayotte%20Metropole_compressed.pdf",
    ),
    # L'archive de France-ioi conserve, par défi, la question, les choix et les figures.
    # Un défi est autonome ; ces quatre fiches ne prétendent pas couvrir une édition.
    *(
        EpreuveExterne(
            "Castor informatique",
            "Défi individuel",
            titre,
            annee,
            f"https://github.com/France-ioi/bebras-tasks/blob/master/bebras/{annee}/{code}/index.html",
        )
        for annee, code, titre in (
            (2011, "2011-FR-01", "Fenêtre d’impression"),
            (2012, "2012-FR-02b", "Ranger ses photos"),
            (2012, "2012-FR-09", "Découpe"),
            (2012, "2012-FR-10", "La chute"),
        )
    ),
]
