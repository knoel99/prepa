"""Références des oraux d’espagnol A/L de l’ENS-PSL en 2026."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"
_COMMUN = _PSL + "2025_al_rapport_espagnol_oral_tronc_commun.pdf"
_OPTION = _PSL + "2026_al-rapport_oral_option_espagnol.pdf"

_TRONC_COMMUN = (
    "Le rapport confirme la session 2026 et recense 27 textes choisis. Certaines "
    "références ne précisent pas les bornes de l’extrait."
)
_OPTION_ESPAGNOL = (
    "Le jury donne page 1 les références des cinq passages, leurs premiers et "
    "derniers mots. L’épreuve comporte un commentaire de texte en espagnol."
)

EPREUVES = [
    EpreuveExterne(
        "BEL", "AL", matiere, 2026, rapport + "#page=1", rapport, sujet_provenance=precision
    )
    for matiere, rapport, precision in (
        ("Espagnol (oral tronc commun)", _COMMUN, _TRONC_COMMUN),
        ("Espagnol (oral option Calderón, vers 445 à 542)", _OPTION, _OPTION_ESPAGNOL),
        ("Espagnol (oral option Calderón, vers 782 à 921)", _OPTION, _OPTION_ESPAGNOL),
        ("Espagnol (oral option Saer, pages 64 à 69)", _OPTION, _OPTION_ESPAGNOL),
        ("Espagnol (oral option Saer, pages 71 à 74)", _OPTION, _OPTION_ESPAGNOL),
        ("Espagnol (oral option Saer, pages 156 à 159)", _OPTION, _OPTION_ESPAGNOL),
    )
]
