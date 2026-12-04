"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2013."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2013,
    "https://www.banquept.fr/documents/livret/2013/Livret_PT_2013.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2013_pt.pdf",
            "rapport_math_a_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Maths C",
            "math_c_2013_pt.pdf",
            "rapport_math_c_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique A",
            "ph_a_2013_pt.pdf",
            "rapport_phys_a_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - chimie",
            "ph_c_ch_2013_pt.pdf",
            "rapport_phys_c_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - thermodynamique",
            "ph_c_th_2013_pt.pdf",
            "rapport_phys_c_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Français A",
            "fr_a_2013_pt.pdf",
            "rapport_fra_a_ecrit_2013.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2013_pt.pdf",
            "rapport_fra_b_ecrit_2013.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles A",
            "si_a_2013_pt.pdf",
            "rapport_si_a_ecrit_2013.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles C",
            "si_c_2013_pt.pdf",
            "rapport_si_c_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Langue vivante A",
            "lv_a_2013_pt.pdf",
            "rapport_lv_a_ecrit_2013.pdf",
            "l’X et l’ENS Cachan",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2013,
        "https://www.banquept.fr/documents/oral/rapport/2013/rapport_math_i_oral_2013.pdf",
        1,
        "Le jury cite la classification des quadriques, les développements en série entière "
        "usuels et la classification des isométries vectorielles du plan parmi les questions "
        "de cours posées.",
        "https://www.banquept.fr/documents/livret/2013/Livret_PT_2013.pdf#page=16",
    )
)
