"""Archives publiques du concours ENS RENNES, session 2025."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS RENNES",
        "2SEP",
        "Biomécanique (SVSAPS 1)",
        2025,
        "https://www.ens-rennes.fr/medias/fichier/sujet-2sep-svsaps-1-biome-canique-2025_1764946749396-pdf",
        None,
    ),
    EpreuveExterne(
        "ENS RENNES",
        "2SEP",
        "Physiologie (SVSAPS 2)",
        2025,
        "https://www.ens-rennes.fr/medias/fichier/sujet-2sep-svsaps-2-physio-2025_1764946756151-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-svsaps-2-physio-2025_1764947048778-pdf",
    ),
]
