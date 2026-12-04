"""Archives publiques du concours BEL, session 2026."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "AL",
        "Français — oral, Rimbaud, Conte",
        2026,
        "https://www.ens.psl.eu/sites/default/files/sujet_francais_tronc_commun_oraux_al.pdf",
        "https://www.ens.psl.eu/sites/default/files/2026_al_rapport_oral_francais_tc.pdf",
        sujet_provenance=(
            "Premier des onze choix de texte cités par le relevé A/L, 18 juin 2026. Poème "
            "entier dans l’édition Poésie/Gallimard, p. 211–212. La paire traite "
            "intégralement ce choix individuel."
        ),
    ),
]
