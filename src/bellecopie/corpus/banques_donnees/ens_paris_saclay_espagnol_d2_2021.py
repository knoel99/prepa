"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2021,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2021_rapport_oral_D2_lv_espagnol.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2021_rapport_oral_D2_lv_espagnol.pdf",
        sujet_provenance=(
            "Le jury énumère sept titres ou mots clés des enregistrements de RNE, COPE et "
            "Cadena SER. Les extraits duraient de 4 min 30 s à 5 min. Le rapport reproduit "
            "les références. Les durées et les bornes individuelles des extraits utilisés "
            "restent à vérifier."
        ),
    ),
]
