"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2012."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2012,
    "https://www.banquept.fr/documents/livret/2012/Livret_PT_2012.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_pt_2012.pdf",
            "rapport_math_a_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Maths C",
            "math_c_pt_2012.pdf",
            "rapport_math_c_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique A",
            "phys_a_pt_2012.zip",
            "rapport_phys_a_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - chimie",
            "phys_c_pt_2012.zip",
            "rapport_phys_c_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - thermodynamique",
            "phys_c_pt_2012.zip",
            "rapport_phys_c_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Français A",
            "fr_a_pt_2012.pdf",
            "rapport_fra_a_ecrit_2012.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_pt_2012.pdf",
            "rapport_fra_b_ecrit_2012.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles A",
            "si_a_pt_2012.zip",
            "rapport_si_a_ecrit_2012.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles C",
            "si_c_pt_2012.zip",
            "rapport_si_c_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Langue vivante A",
            "lv_a_pt_2012.pdf",
            "rapport_lv_a_ecrit_2012.pdf",
            "l’X et l’ENS Cachan",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2012,
        "https://www.banquept.fr/documents/oral/rapport/2012/rapport_math_i_oral_2012.pdf",
        1,
        "Le jury indique que des questions de cours ont porté sur les séries alternées, avec "
        "encadrement de la somme et majoration du reste. Il date de cette session le passage "
        "à l’interrogation sans préparation.",
        "https://www.banquept.fr/documents/livret/2012/Livret_PT_2012.pdf#page=16",
    )
)
