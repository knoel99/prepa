"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2022."""

from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = ecrits(
    2022,
    "https://www.banquept.fr/documents/livret/2022/Livret_PT_2022.pdf#page=13",
    (
        (
            "Maths A",
            "math_a_2022_pt.pdf",
            "rapport_math_a_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2022_pt.pdf",
            "rapport_math_c_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2022_pt.pdf",
            "rapport_phys_a_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2022_pt.pdf",
            "rapport_phys_b_ecrit_2022.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2022_pt.pdf",
            "rapport_phys_b_ecrit_2022.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2022_pt.pdf",
            "rapport_info_model_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2022_pt.pdf",
            "rapport_fra_a_ecrit_2022.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2022_pt.pdf",
            "rapport_fra_b_ecrit_2022.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2022_pt.pdf",
            "rapport_si_a_ecrit_2022.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2022_pt.pdf",
            "rapport_si_c_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2022_pt.pdf",
            "rapport_lv_a_ecrit_2022.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2022,
        "https://www.banquept.fr/documents/ecrit/rapport/2022/rapport_inter_math_oral_2022.pdf",
        3,
        "Les exemples de questions posées portent notamment sur les définitions de "
        "l’injectivité et de la surjectivité.",
        "https://www.banquept.fr/documents/livret/2022/Livret_PT_2022.pdf#page=17",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2022,
        "https://www.banquept.fr/documents/ecrit/rapport/2022/rapport_lv_ang_oral_2022.pdf",
    )
)
