"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2025."""

from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = ecrits(
    2025,
    "https://www.banquept.fr/documents/livret/2025/Livret_PT_2025.pdf#page=13",
    (
        (
            "Maths A",
            "math_a_2025_pt.pdf",
            "rapport_math_a_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2025_pt.pdf",
            "rapport_math_c_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2025_pt.pdf",
            "rapport_phys_a_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2025_pt.pdf",
            "rapport_phys_b_ecrit_2025.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2025_pt.pdf",
            "rapport_phys_b_ecrit_2025.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2025_pt.pdf",
            "rapport_info_model_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2025_pt.pdf",
            "rapport_fra_a_ecrit_2025.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2025_pt.pdf",
            "rapport_fra_b_ecrit_2025.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2025_pt.pdf",
            "rapport_si_a_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles B",
            "si_b_2025_pt.pdf",
            "rapport_si_b_ecrit_2025.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2025_pt.pdf",
            "rapport_si_c_ecrit_2025.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2025_pt.pdf",
            "rapport_lv_a_ecrit_2025.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2025,
        "https://www.banquept.fr/documents/ecrit/rapport/2025/rapport_inter_math_oral_2025.pdf",
        3,
        "Le jury signale des questions régulièrement posées sur l’injectivité, la "
        "surjectivité et la bijectivité.",
        "https://www.banquept.fr/documents/livret/2025/Livret_PT_2025.pdf#page=18",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2025,
        "https://www.banquept.fr/documents/ecrit/rapport/2025/rapport_lv_ang_oral_2025.pdf",
    )
)
