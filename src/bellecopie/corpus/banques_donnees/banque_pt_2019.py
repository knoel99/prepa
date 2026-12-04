"""Épreuves de la Banque PT en 2019 et coefficients retenus par l’X ou les ENS."""

from ..banques import EpreuveExterne
from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = [
    EpreuveExterne(
        "Banque PT",
        "PT",
        "Sciences industrielles B",
        2019,
        "https://www.banquept.fr/documents/2019/si_b_2019_pt.zip",
        lien_seulement=True,
    ),
]

EPREUVES += ecrits(
    2019,
    "https://www.banquept.fr/documents/livret/2019/Livret_PT_2019.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2019_pt.pdf",
            "rapport_math_a_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Maths C",
            "math_c_2019_pt.pdf",
            "rapport_math_c_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2019_pt.pdf",
            "rapport_phys_a_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2019_pt.pdf",
            "rapport_phys_b_ecrit_2019.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2019_pt.pdf",
            "rapport_phys_b_ecrit_2019.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2019_pt.pdf",
            "rapport_info_model_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Français A",
            "fr_a_2019_pt.pdf",
            "rapport_fra_a_ecrit_2019.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2019_pt.pdf",
            "rapport_fra_b_ecrit_2019.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2019_pt.pdf",
            "rapport_si_a_ecrit_2019.pdf",
            "les ENS Paris-Saclay et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2019_pt.pdf",
            "rapport_si_c_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2019_pt.pdf",
            "rapport_lv_a_ecrit_2019.pdf",
            "l’X et les ENS Paris-Saclay et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2019,
        "https://www.banquept.fr/documents/ecrit/rapport/2019/rapport_inter_math_oral_2019.pdf",
        3,
        "Le jury décrit un échange sur la formule des probabilités totales.",
        "https://www.banquept.fr/documents/livret/2019/Livret_PT_2019.pdf#page=16",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2019,
        "https://www.banquept.fr/documents/ecrit/rapport/2019/rapport_lv_ang_oral_2019.pdf",
    )
)
