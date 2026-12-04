"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2009."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2009,
    "https://www.banquept.fr/documents/livret/2009/Livret_PT_2009.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2009.pdf",
            "rapport_math_a_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Maths C",
            "math_c_2009.pdf",
            "rapport_math_c_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique A",
            "phys_a_2009.pdf",
            "rapport_phys_a_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - chimie",
            "phys_c_2009.zip",
            "rapport_phys_c_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - thermodynamique",
            "phys_c_2009.zip",
            "rapport_phys_c_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Français A",
            "francais_a_2009.pdf",
            "rapport_fra_a_ecrit_2009.pdf",
            "l’X",
        ),
        (
            "Français B",
            "francais_b_2009.pdf",
            "rapport_fra_b_ecrit_2009.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles A",
            "si_a_2009.zip",
            "rapport_si_a_ecrit_2009.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles C",
            "si_c_2009.zip",
            "rapport_si_c_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Langue vivante A",
            "lv_a_2009.pdf",
            "rapport_lv_a_ecrit_2009.pdf",
            "l’X et l’ENS Cachan",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2009,
        "https://www.banquept.fr/documents/oral/rapport/2009/rapport_math_i_oral_2009.pdf",
        1,
        "Le jury mentionne des questions de cours sur la trace d’un projecteur, les formules "
        "de Frenet et les suites adjacentes.",
        "https://www.banquept.fr/documents/livret/2009/Livret_PT_2009.pdf#page=16",
    )
)
