"""Sujets du concours Design de l’ENS Paris-Saclay en 2026."""

from ..banques import EpreuveExterne

_PDF = "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/2026"

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Techno-design",
        2026,
        f"{_PDF}/2026_Sujet_1A_Design_Techno_design.pdf",
        sujet_provenance="Analyse et esquisse. Les six documents occupent les pages 3 à 8.",
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Design de produit",
        2026,
        f"{_PDF}/2026_sujet_1A_Design_produit.pdf",
        sujet_provenance=(
            "Édition de trois objets au moins dans cent plaques d’aluminium. Le sujet donne "
            "les contraintes et les rendus attendus."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Design d'espace",
        2026,
        f"{_PDF}/2026_sujet_1A_design_d_espace.pdf",
        sujet_provenance=(
            "Projet de haltes cyclistes le long du canal de Rennes à Brest. Le sujet précise "
            "le site et la demande."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        "Design graphique",
        2026,
        f"{_PDF}/2026_sujet_1A_design_graphique.pdf",
        sujet_provenance=(
            "Campagne de sensibilisation aux affections post-Covid. La page de garde "
            "affichée porte la session 2026 et le titre design graphique. Une ancienne "
            "couche texte de la garde porte le millésime 2025."
        ),
    ),
]
