"""Enseignement (agrégation et CAPES externes, maths et physique-chimie), session 2025.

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
    EpreuveExterne(
        "Agrégation", "Maths", "Mathématiques générales", 2025, _DE.format(15404), _DE.format(18738)
    ),
    EpreuveExterne(
        "Agrégation", "Maths", "Analyse et probabilités", 2025, _DE.format(15407), _DE.format(18738)
    ),
    EpreuveExterne(
        "Agrégation",
        "Physique",
        "Composition de physique",
        2025,
        _DE.format(15917),
        _DE.format(17576),
    ),
    EpreuveExterne(
        "Agrégation",
        "Physique",
        "Composition de chimie",
        2025,
        _DE.format(15920),
        _DE.format(17576),
    ),
    EpreuveExterne(
        "Agrégation", "Physique", "Problème de physique", 2025, _DE.format(15923), _DE.format(17576)
    ),
    EpreuveExterne(
        "Agrégation", "Chimie", "Composition de chimie", 2025, _DE.format(15908), _DE.format(17573)
    ),
    EpreuveExterne(
        "Agrégation",
        "Chimie",
        "Composition de physique",
        2025,
        _DE.format(15911),
        _DE.format(17573),
    ),
    EpreuveExterne(
        "Agrégation", "Chimie", "Problème de chimie", 2025, _DE.format(16584), _DE.format(17573)
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve disciplinaire (bac+5)",
        2025,
        _DE.format(16306),
        _DE.format(17472),
    ),
    EpreuveExterne(
        "CAPES",
        "Maths",
        "Épreuve disciplinaire appliquée (bac+5)",
        2025,
        _DE.format(16315),
        _DE.format(17472),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve disciplinaire (bac+5)",
        2025,
        _DE.format(16240),
        _DE.format(17911),
    ),
    EpreuveExterne(
        "CAPES",
        "Physique",
        "Épreuve disciplinaire appliquée (bac+5)",
        2025,
        _DE.format(16243),
        _DE.format(17911),
    ),
]
