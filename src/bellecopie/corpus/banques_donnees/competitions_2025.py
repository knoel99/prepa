"""Sujets et rapports officiels du lot competitions, session 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Olympiades nationales de mathématiques",
        "Première spécialité mathématiques",
        "Épreuve nationale",
        2025,
        "https://pedagogie.ac-montpellier.fr/sites/default/files/2025-03/Sujet%20national.pdf",
    ),
    EpreuveExterne(
        "Olympiades nationales de mathématiques",
        "Première hors spécialité mathématiques",
        "Épreuve nationale",
        2025,
        "https://pedagogie.ac-montpellier.fr/sites/default/files/2025-03/Sujet%20national.pdf",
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
]
