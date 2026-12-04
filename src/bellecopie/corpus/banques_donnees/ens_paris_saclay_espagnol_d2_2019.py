"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2019."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2019,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2019_Rapport_Oraux_D2_Espagnol.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2019_Rapport_Oraux_D2_Espagnol.pdf",
        sujet_provenance=(
            "Le jury donne cinq titres ou mots clés de Radio 5, RNE et COPE. Les extraits "
            "duraient de 4 min 30 s à 5 min. Le rapport reproduit les références. Les durées "
            "et les bornes individuelles des extraits utilisés restent à vérifier."
        ),
    ),
]
