"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2010."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2010,
    "https://www.banquept.fr/documents/livret/2010/Livret_PT_2010.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_pt_2010.pdf",
            "rapport_math_a_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Maths C",
            "math_c_pt_2010.pdf",
            "rapport_math_c_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique A",
            "phys_a_pt_2010.pdf",
            "rapport_phys_a_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - chimie",
            "phys_c_pt_2010.zip",
            "rapport_phys_c_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - thermodynamique",
            "phys_c_pt_2010.zip",
            "rapport_phys_c_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Français A",
            "fr_a_pt_2010.pdf",
            "rapport_fra_a_ecrit_2010.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_pt_2010.pdf",
            "rapport_fra_b_ecrit_2010.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles A",
            "si_a_pt_2010.zip",
            "rapport_si_a_ecrit_2010.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles C",
            "si_c_pt_2010.zip",
            "rapport_si_c_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Langue vivante A",
            "lv_a_pt_2010.pdf",
            "rapport_lv_a_ecrit_2010.pdf",
            "l’X et l’ENS Cachan",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2010,
        "https://www.banquept.fr/documents/oral/rapport/2010/rapport_math_i_oral_2010.pdf",
        1,
        "Le jury cite la formule de Taylor-Young à l’ordre deux pour une fonction de deux "
        "variables et la caractérisation des projecteurs parmi les questions de cours "
        "posées.",
        "https://www.banquept.fr/documents/livret/2010/Livret_PT_2010.pdf#page=16",
    )
)
