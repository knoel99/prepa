"""Épreuves écrites du concours Sciences du sport et éducation physique (2SEP).

Index des sujets et rapports : https://www.ens-rennes.fr/admission/concours1a/2sep/concours-2sep-2026
"""

from ..banques import EpreuveExterne

_RENNES = "https://www.ens-rennes.fr/medias/fichier"

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "2SEP",
        matiere,
        2026,
        f"{_RENNES}/{sujet}",
        f"{_RENNES}/{rapport}" if rapport else None,
    )
    for matiere, sujet, rapport in (
        (
            # CGAPS : culture générale liée aux activités physiques et sportives.
            "Culture générale",
            "sujet-cgaps-2sep-2026_1791303234845-pdf",
            "rapport-de-jury-2sep-cgaps-2026_1791304664652-pdf",
        ),
        (
            "Biomécanique (SVSAPS 1)",
            "sujet-svsaps-1-biome-canique-2sep-2026_1791303250777-pdf",
            "rapport-de-jury-2sep-svsaps-1-biome-ca-2026_1791532873688-pdf",
        ),
        (
            "Physiologie (SVSAPS 2)",
            "sujet-svsaps-2-physio-2sep-2026_1791303263430-pdf",
            "rapport-de-jury-2sep-svsaps-2-physio-2026_1792574760808-pdf",
        ),
        (
            "Sciences humaines (SHSAPS 1)",
            "sujet-shsaps-1-sciences-humaines-2sep-2026_1791303304026-pdf",
            "rapport-de-jury-2sep-shsaps-1-sh-2026_1795712438197-pdf",
        ),
        (
            "Sciences sociales (SHSAPS 2)",
            "sujet-shsaps-2-sciences-sociales-2sep-2026_1791303280103-pdf",
            "rapport-de-jury-2sep-shsaps-2-ss-2026_1791304672348-pdf",
        ),
        ("Anglais", "sujet-anglais-e-crit-2sep-2026_1791303325200-pdf", None),
    )
]
