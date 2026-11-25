"""Écrits PSI de la banque commune École polytechnique et ENS de Cachan en 2013."""

from ._x_ens_psi import ecrit_psi

EPREUVES = [
    ecrit_psi(
        2013,
        "Sciences industrielles",
        "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/si/sujet-polytechnique-ens-si-psi-2013.pdf",
        provenance=(
            "Le cahier CX3614 de la banque commune École polytechnique et ENS de Cachan "
            "porte sur l’attraction « La Tour de la Terreur ». La garde indique une durée "
            "de cinq heures."
        ),
    ),
    ecrit_psi(
        2013,
        "Modélisation",
        "https://prepahelp.com/docs/annales/x-ens/psi/prepahelp-x-ens-2013-psi-modelisation-sujet.pdf",
        provenance=(
            "La reproduction de Prépa Help ajoute une couverture éditoriale avant la garde "
            "du cahier CX3612. Le sujet présente un mini-quadrirotor de loisir."
        ),
    ),
]
