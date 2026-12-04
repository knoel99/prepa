"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2018."""

from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = ecrits(
    2018,
    "https://www.banquept.fr/documents/livret/2018/Livret_PT_2018.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2018_pt.pdf",
            "rapport_math_a_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2018_pt.pdf",
            "rapport_math_c_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2018_pt.pdf",
            "rapport_phys_a_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2018_pt.pdf",
            "rapport_phys_b_ecrit_2018.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2018_pt.pdf",
            "rapport_phys_b_ecrit_2018.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2018_pt.pdf",
            "rapport_info_model_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2018_pt.pdf",
            "rapport_fra_a_ecrit_2018.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2018_pt.pdf",
            "rapport_fra_b_ecrit_2018.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2018_pt.pdf",
            "rapport_si_a_ecrit_2018.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2018_pt.pdf",
            "rapport_si_c_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2018_pt.pdf",
            "rapport_lv_a_ecrit_2018.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2018,
        "https://www.banquept.fr/documents/ecrit/rapport/2018/rapport_inter_math_oral_2018.pdf",
        2,
        "Les exemples de questions de cours portent notamment sur Cauchy–Schwarz et le "
        "produit scalaire.",
        "https://www.banquept.fr/documents/livret/2018/Livret_PT_2018.pdf#page=16",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2018,
        "https://www.banquept.fr/documents/ecrit/rapport/2018/rapport_lv_ang_oral_2018.pdf",
    )
)
