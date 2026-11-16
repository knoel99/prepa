"""Enseignement (agrégation et CAPES externes, maths et physique-chimie), session 2026.

Relevé du 2026-11-16 sur https://www.devenirenseignant.gouv.fr (pages « Sujets et rapports des
jurys »). Chaque PDF a été téléchargé et sa page de garde lue (session, section, option, épreuve).
Concours externes seulement, écrits seulement. Le format de l'épreuve (bac+5 ou bac+3, CAPES)
est porté par la matière ; la filière est la discipline (`Maths`, `Physique`, `Chimie`) ; pour
l'agrégation de physique-chimie, `Physique` et `Chimie` sont les deux options. Le rapport est
commun aux épreuves d'une même section ; celui de l'agrégation de mathématiques 2025 fait 160 pages
(au-delà des 100 pages de l'API PDF : à découper avant tout niveau `annales`/`jury`).
"""

from ..banques import EpreuveExterne

_DE = "https://www.devenirenseignant.gouv.fr/media/{}/download"

EPREUVES = [
    EpreuveExterne("Agrégation", "Maths", "Mathématiques générales", 2026, _DE.format(19225), None),
    EpreuveExterne("Agrégation", "Maths", "Analyse et probabilités", 2026, _DE.format(19228), None),
    EpreuveExterne(
        "Agrégation",
        "Physique",
        "Composition de physique",
        2026,
        _DE.format(19014),
        _DE.format(21021),
    ),
    EpreuveExterne(
        "Agrégation",
        "Physique",
        "Composition de chimie",
        2026,
        _DE.format(19017),
        _DE.format(21021),
    ),
    EpreuveExterne(
        "Agrégation", "Physique", "Problème de physique", 2026, _DE.format(19020), _DE.format(21021)
    ),
    EpreuveExterne(
        "Agrégation", "Chimie", "Composition de chimie", 2026, _DE.format(19005), _DE.format(20935)
    ),
    EpreuveExterne(
        "Agrégation",
        "Chimie",
        "Composition de physique",
        2026,
        _DE.format(19008),
        _DE.format(20935),
    ),
    EpreuveExterne(
        "Agrégation", "Chimie", "Problème de chimie", 2026, _DE.format(19011), _DE.format(20935)
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve disciplinaire (bac+5)",
        2026,
        _DE.format(19853),
        _DE.format(21037),
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve disciplinaire appliquée (bac+5)",
        2026,
        _DE.format(19856),
        _DE.format(21037),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve disciplinaire (bac+5)",
        2026,
        _DE.format(19871),
        _DE.format(21115),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve disciplinaire appliquée (bac+5)",
        2026,
        _DE.format(19874),
        _DE.format(21115),
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve d'admissibilité 1 (bac+3)",
        2026,
        _DE.format(19731),
        _DE.format(21133),
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve d'admissibilité 2 (bac+3)",
        2026,
        _DE.format(19734),
        _DE.format(21133),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve d'admissibilité 1 (bac+3)",
        2026,
        _DE.format(19755),
        _DE.format(20613),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve d'admissibilité 2 (bac+3)",
        2026,
        _DE.format(19758),
        _DE.format(20613),
    ),
]
