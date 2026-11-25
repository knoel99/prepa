"""Écrits de modélisation et de sciences industrielles de la banque X–Cachan en 2009."""

from ._x_ens_psi import ecrit_psi

EPREUVES = [
    ecrit_psi(
        2009,
        "Modélisation",
        "https://cortial.net/fichiers/ecrits2009/X-ENS09psi-modelisation.pdf",
        provenance=(
            "Le cahier de 24 pages étudie les transferts thermiques et leur "
            "asservissement dans un four industriel."
        ),
    ),
    ecrit_psi(
        2009,
        "Sciences industrielles",
        "https://www.sujetsetcorriges.fr/dl/X/SciencesIndustrielles/PSI/sec-x-2009-si-PSI.pdf",
        provenance=(
            "Le sujet de 24 pages porte sur le projet astronomique Darwin de l’ESA. "
            "Les documents-réponses figurent à la fin du cahier."
        ),
    ),
]
