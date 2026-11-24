"""Écrits des concours X et ENS en PSI, session 2017."""

from ._x_ens_psi import SACLAY, ULM, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2017,
        "Maths PSI",
        f"{ULM}/2017_PSI_sujet_math.pdf",
    ),
    ecrit_psi(
        2017,
        "Modélisation",
        f"{ULM}/2017_PSI_sujet_modelisation.pdf",
    ),
    # Le PDF est rangé avec les annales de deuxième concours. Sa garde porte CX7613, PSI 2017.
    ecrit_psi(
        2017,
        "Physique PSI",
        f"{SACLAY}/ANNALES_2C/2C_Physique/2017_Sujet_PSI_Physique.pdf",
    ),
    ecrit_psi(
        2017,
        "Physique U",
        f"{ULM}/2017_PSI_sujet_phyU.pdf",
        f"{ULM}/2017_PSI_rap_ephyU.pdf",
    ),
    ecrit_psi(
        2017,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_2C/2C_Physique/2017_Sujet_PSI_SI.pdf",
        provenance=(
            "Original de l’ENS Paris-Saclay. Le cahier de 40 pages porte sur le robot ROBOVOLC."
        ),
    ),
]
