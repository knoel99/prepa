"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2015."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2015,
    "https://www.banquept.fr/documents/livret/2015/Livret_PT_2015.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2015_pt.pdf",
            "rapport_math_a_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Maths C",
            "math_c_2015_pt.pdf",
            "rapport_math_c_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2015_pt.pdf",
            "rapport_phys_a_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2015_pt.pdf",
            "rapport_phys_b_ecrit_2015.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2015_pt.pdf",
            "rapport_phys_b_ecrit_2015.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2015_pt.pdf",
            "rapport_info_model_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Français A",
            "fr_a_2015_pt.pdf",
            "rapport_fra_a_ecrit_2015.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2015_pt.pdf",
            "rapport_fra_b_ecrit_2015.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2015_pt.zip",
            "rapport_si_a_ecrit_2015.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2015_pt.pdf",
            "rapport_si_c_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2015_pt.pdf",
            "rapport_lv_a_ecrit_2015.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2015,
        "https://www.banquept.fr/documents/ecrit/rapport/2015/rapport_inter_math_oral_2015.pdf",
        2,
        "Le jury cite le produit scalaire, Cauchy–Schwarz et les formules de Taylor parmi "
        "les questions de cours posées.",
        "https://www.banquept.fr/documents/livret/2015/Livret_PT_2015.pdf#page=16",
    )
)
