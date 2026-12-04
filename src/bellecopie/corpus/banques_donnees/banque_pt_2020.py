"""Écrits de la Banque PT de 2020 et coefficients des épreuves retenues par l’X ou les ENS."""

from ..banques import EpreuveExterne
from ._banque_pt_archives import ecrits

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2020,
        "https://www.banquept.fr/documents/2020/si_b_2020_pt.zip",
        lien_seulement=True,
    ),
]

EPREUVES += ecrits(
    2020,
    "https://www.banquept.fr/documents/2020/Coefficients.pdf#page=1",
    (
        (
            "Maths A",
            "math_a_2020_pt.pdf",
            "rapport_math_a_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2020_pt.pdf",
            "rapport_math_c_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2020_pt.pdf",
            "rapport_phys_a_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2020_pt.pdf",
            "rapport_phys_b_ecrit_2020.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2020_pt.zip",
            "rapport_phys_b_ecrit_2020.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2020_pt.pdf",
            "rapport_info_model_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2020_pt.pdf",
            "rapport_fra_a_ecrit_2020.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2020_pt.pdf",
            "rapport_fra_b_ecrit_2020.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2020_pt.zip",
            "rapport_si_a_ecrit_2020.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2020_pt.zip",
            "rapport_si_c_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2020_pt.pdf",
            "rapport_lv_a_ecrit_2020.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)
