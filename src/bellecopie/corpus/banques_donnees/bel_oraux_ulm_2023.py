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
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques (oral, tronc commun) — 17 juin, planche 1",
        2023,
        f"{_PSL}/2023_bl_sujets_mathematiques_1_oral_17_juin.pdf",
        f"{_PSL}/2023_bl_rapport_oral_mathematiques.pdf",
        sujet_provenance="Première des deux planches du 17 juin, identifiée par le rapport page 6.",
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques (oral, tronc commun) — 17 juin, planche 2",
        2023,
        f"{_PSL}/2023_bl_sujets_mathematiques_2_oral_17_juin.pdf",
        f"{_PSL}/2023_bl_rapport_oral_mathematiques.pdf",
    ),
]
