"""Écrits de la banque X/inter-ENS en PSI, session 2014."""

from ._x_ens_psi import ecrit_psi

EPREUVES = [
    ecrit_psi(
        2014,
        "Modélisation",
        "https://fichiers.wikiprepa.fr/data/x-ens_modelisation_psi_2014.pdf",
        provenance=(
            "Le cahier CX4612 de la banque commune porte sur la régulation du niveau "
            "d’acier en coulée continue. La garde indique une épreuve de cinq heures."
        ),
    ),
    ecrit_psi(
        2014,
        "Sciences industrielles",
        "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/si/sujet-polytechnique-ens-si-psi-2014.pdf",
        provenance=(
            "Le cahier CX4614 porte le titre « Étude du Système de Pose Rapide de Travures "
            "(SPRAT) ». La garde indique une épreuve de cinq heures."
        ),
    ),
]
