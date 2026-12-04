"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2014."""

from ._banque_pt_archives import ecrits, mathematiques_i

EPREUVES = ecrits(
    2014,
    "https://www.banquept.fr/documents/livret/2014/Livret_PT_2014.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2014_pt.pdf",
            "rapport_math_a_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Maths C",
            "math_c_2014_pt.pdf",
            "rapport_math_c_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2014_pt.pdf",
            "rapport_phys_a_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique C - chimie",
            "ph_c_2014_pt.zip",
            "rapport_phys_c_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique C - thermodynamique",
            "ph_c_2014_pt.zip",
            "rapport_phys_c_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Français A",
            "fr_a_2014_pt.pdf",
            "rapport_fra_a_ecrit_2014.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2014_pt.pdf",
            "rapport_fra_b_ecrit_2014.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2014_pt.pdf",
            "rapport_si_a_ecrit_2014.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2014_pt.pdf",
            "rapport_si_c_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2014_pt.pdf",
            "rapport_lv_a_ecrit_2014.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2014,
        "https://www.banquept.fr/documents/oral/rapport/2014/rapport_math_i_oral_2014.pdf",
        1,
        "Le jury cite la formule de Green-Riemann dans le plan et la formule de Taylor avec "
        "reste intégral parmi les questions de cours posées.",
        "https://www.banquept.fr/documents/livret/2014/Livret_PT_2014.pdf#page=16",
    )
)
