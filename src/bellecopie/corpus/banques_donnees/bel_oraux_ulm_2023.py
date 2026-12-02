"""Oral de mathématiques B/L, feuillets et rapport de l’ENS Paris en 2023."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques (oral, tronc commun) — 16 juin",
        2023,
        f"{_PSL}/2023_bl_sujets_mathematiques_oral_16_juin.pdf",
        f"{_PSL}/2023_bl_rapport_oral_mathematiques.pdf",
        sujet_provenance=(
            "Le calendrier de l’ENS et le rapport du jury, page 6, "
            "identifient la planche unique du 16 juin."
        ),
    ),
]
