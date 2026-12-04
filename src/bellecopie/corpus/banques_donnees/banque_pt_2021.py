"""Épreuves de la Banque PT en 2021 et coefficients retenus par l’X ou les ENS."""

from ..banques import EpreuveExterne
from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2021,
        "https://www.banquept.fr/documents/2021/si_b_2021_pt.zip",
        lien_seulement=True,
    ),
]

EPREUVES += ecrits(
    2021,
    "https://www.banquept.fr/documents/livret/2021/Livret_PT_2021.pdf#page=13",
    (
        (
            "Maths A",
            "math_a_2021_pt.pdf",
            "rapport_math_a_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2021_pt.pdf",
            "rapport_math_c_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2021_pt.pdf",
            "rapport_phys_a_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2021_pt.pdf",
            "rapport_phys_b_ecrit_2021.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2021_pt.pdf",
            "rapport_phys_b_ecrit_2021.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2021_pt.pdf",
            "rapport_info_model_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2021_pt.pdf",
            "rapport_fra_a_ecrit_2021.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2021_pt.pdf",
            "rapport_fra_b_ecrit_2021.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2021_pt.pdf",
            "rapport_si_a_ecrit_2021.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2021_pt.zip",
            "rapport_si_c_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2021_pt.pdf",
            "rapport_lv_a_ecrit_2021.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2021,
        "https://www.banquept.fr/documents/ecrit/rapport/2021/rapport_inter_math_oral_2021.pdf",
        4,
        "Les exemples de questions de cours portent notamment sur les inégalités de Markov "
        "et de Bienaymé–Tchebychev et la loi faible des grands nombres.",
        "https://www.banquept.fr/documents/livret/2021/Livret_PT_2021.pdf#page=17",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2021,
        "https://www.banquept.fr/documents/ecrit/rapport/2021/rapport_lv_ang_oral_2021.pdf",
    )
)
