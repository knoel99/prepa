"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2024."""

from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = ecrits(
    2024,
    "https://www.banquept.fr/documents/livret/2024/Livret_PT_2024.pdf#page=13",
    (
        (
            "Maths A",
            "math_a_2024_pt.pdf",
            "rapport_math_a_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2024_pt.pdf",
            "rapport_math_c_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2024_pt.pdf",
            "rapport_phys_a_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2024_pt.pdf",
            "rapport_phys_b_ecrit_2024.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2024_pt.pdf",
            "rapport_phys_b_ecrit_2024.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2024_pt.pdf",
            "rapport_info_model_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2024_pt.pdf",
            "rapport_fra_a_ecrit_2024.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2024_pt.pdf",
            "rapport_fra_b_ecrit_2024.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2024_pt.pdf",
            "rapport_si_a_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles B",
            "si_b_2024_pt.pdf",
            "rapport_si_b_ecrit_2024.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2024_pt.pdf",
            "rapport_si_c_ecrit_2024.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2024_pt.pdf",
            "rapport_lv_a_ecrit_2024.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2024,
        "https://www.banquept.fr/documents/ecrit/rapport/2024/rapport_inter_math_oral_2024.pdf",
        3,
        "Le jury donne des exemples de questions de définition sur l’injectivité, les "
        "événements et les séries convergentes.",
        "https://www.banquept.fr/documents/livret/2024/Livret_PT_2024.pdf#page=18",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2024,
        "https://www.banquept.fr/documents/ecrit/rapport/2024/rapport_lv_ang_oral_2024.pdf",
    )
)
