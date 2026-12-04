"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2011."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2011,
    "https://www.banquept.fr/documents/livret/2011/Livret_PT_2011.pdf#page=13",
    (
        (
            "Maths A",
            "math_a_pt_2011.pdf",
            "rapport_math_a_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Maths C",
            "math_c_pt_2011.pdf",
            "rapport_math_c_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique A",
            "phys_a_pt_2011.pdf",
            "rapport_phys_a_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - chimie",
            "phys_c_pt_2011.zip",
            "rapport_phys_c_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Physique C - thermodynamique",
            "phys_c_pt_2011.zip",
            "rapport_phys_c_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Français A",
            "fr_a_pt_2011.pdf",
            "rapport_fra_a_ecrit_2011.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_pt_2011.pdf",
            "rapport_fra_b_ecrit_2011.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles A",
            "si_a_pt_2011.zip",
            "rapport_si_a_ecrit_2011.pdf",
            "l’ENS Cachan",
        ),
        (
            "Sciences industrielles C",
            "si_c_pt_2011.zip",
            "rapport_si_c_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
        (
            "Langue vivante A",
            "lv_a_pt_2011.pdf",
            "rapport_lv_a_ecrit_2011.pdf",
            "l’X et l’ENS Cachan",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2011,
        "https://www.banquept.fr/documents/oral/rapport/2011/rapport_math_i_oral_2011.pdf",
        2,
        "Le jury rapporte avoir demandé, en rattrapage, l’image par une rotation d’un "
        "vecteur orthogonal à son axe et la somme des premiers termes d’une suite "
        "géométrique.",
        "https://www.banquept.fr/documents/livret/2011/Livret_PT_2011.pdf#page=17",
    )
)
