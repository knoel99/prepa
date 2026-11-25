"""Deux écrits PSI de la banque commune École polytechnique–ENS de Cachan en 2012."""

from ._x_ens_psi import ecrit_psi

EPREUVES = [
    ecrit_psi(
        2012,
        "Modélisation",
        "https://cortial.net/fichiers/ecrits2012/X-ENS12modelisation-psi-off.pdf",
        provenance=(
            "Le fac-similé du fonds Cortial porte la garde CX2612 de la banque commune "
            "École polytechnique–ENS de Cachan. Les vingt pages portent sur l’asservissement "
            "d’un micro-actionneur magnétique bistable. La durée indiquée est de cinq heures."
        ),
    ),
    ecrit_psi(
        2012,
        "Sciences industrielles",
        "https://www.upsti.fr/fichiers/corrige/fichiers/0f2a3041-7660-4166-9271-8631cc0d3aae/"
        "XENS-PSI-2012-ChariotElevateurABateaux-Sujet.pdf",
        provenance=(
            "L’UPSTI conserve le sujet CX2614 sur le chariot élévateur à bateaux. La garde "
            "indique une durée de cinq heures et la banque commune École polytechnique–ENS "
            "de Cachan. Les quatre feuilles-réponses DR 1 à DR 4 occupent les pages 37 à 40."
        ),
    ),
]
