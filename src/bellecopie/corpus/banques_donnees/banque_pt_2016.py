"""Écrits et oraux de la Banque PT retenus par l’X ou les ENS en 2016."""

from ._banque_pt_archives import anglais_obligatoire, ecrits, mathematiques_i

EPREUVES = ecrits(
    2016,
    "https://www.banquept.fr/documents/livret/2016/Livret_PT_2016.pdf#page=12",
    (
        (
            "Maths A",
            "math_a_2016_pt.pdf",
            "rapport_math_a_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Maths C",
            "math_c_2016_pt.pdf",
            "rapport_math_c_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique A",
            "ph_a_2016_pt.pdf",
            "rapport_phys_a_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Physique B - chimie",
            "ph_b_ch_2016_pt.pdf",
            "rapport_phys_b_ecrit_2016.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Physique B - thermodynamique",
            "ph_b_th_2016_pt.pdf",
            "rapport_phys_b_ecrit_2016.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Informatique et modélisation",
            "info_mod_2016_pt.pdf",
            "rapport_info_model_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Français A",
            "fr_a_2016_pt.pdf",
            "rapport_fra_a_ecrit_2016.pdf",
            "l’X",
        ),
        (
            "Français B",
            "fr_b_2016_pt.pdf",
            "rapport_fra_b_ecrit_2016.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles A",
            "si_a_2016_pt.pdf",
            "rapport_si_a_ecrit_2016.pdf",
            "les ENS Cachan et Rennes",
        ),
        (
            "Sciences industrielles C",
            "si_c_2016_pt.pdf",
            "rapport_si_c_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
        (
            "Langue vivante A",
            "lv_a_2016_pt.pdf",
            "rapport_lv_a_ecrit_2016.pdf",
            "l’X et les ENS Cachan et Rennes",
        ),
    ),
)

EPREUVES.append(
    mathematiques_i(
        2016,
        "https://www.banquept.fr/documents/ecrit/rapport/2016/rapport_inter_math_oral_2016.pdf",
        2,
        "Le jury cite Cauchy–Schwarz, les formules de Taylor et le théorème des "
        "accroissements finis parmi les questions de cours posées.",
        "https://www.banquept.fr/documents/livret/2016/Livret_PT_2016.pdf#page=16",
    )
)

EPREUVES.extend(
    anglais_obligatoire(
        2016,
        "https://www.banquept.fr/documents/ecrit/rapport/2016/rapport_lv_ang_oral_2016.pdf",
    )
)
