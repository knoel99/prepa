"""Écrits de Polytechnique et des ENS pour la session 2023."""

from ..banques import EpreuveExterne

_X = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/"

EPREUVES = [
    EpreuveExterne(concours, filiere, matiere, 2023, _X + sujet, _X + rapport)
    for concours, filiere, matiere, sujet, rapport in (
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Français",
            "2023%20MP-MPI-PC%20SUJET%20DE%20FRANCAIS%20(XEULSR).pdf",
            "2023%20MP-MPI-PC-PSI%20RAPPORT%20ECRIT%20FRANCAIS.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Anglais",
            "2023%20MP-MPI-PC%20SUJET%20D'ANGLAIS%20(XEULSR).pdf",
            "2023%20MP-MPI-PC-PSI%20RAPPORT%20ECRIT%20ANGLAIS%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Allemand",
            "2023%20MP-MPI-PC%20SUJET%20D'ALLEMAND%20(XEULSR).pdf",
            "2023%20MP-MPI-PC%20RAPPORT%20ECRIT%20ALLEMAND%20(XEULSR)_0.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Arabe",
            "2023%20MP-MPI-PC%20SUJET%20D'ARABE%20(XEULSR).pdf",
            "2023%20MP-MPI-PC%20RAPPORT%20ECRIT%20ARABE%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Espagnol",
            "2023%20MP-MPI-PC%20SUJET%20D'ESPAGNOL%20(XEULSR).pdf",
            "2023%20MP-PC%20RAPPORT%20ECRIT%20ESPAGNOL%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Informatique B",
            "2023%20MP-PC%20SUJET%20INFORMATIQUE%20B%20(XELSR).pdf",
            "2023%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20B%202h%20(XLSR)_0.pdf",
        ),
        (
            "X",
            "MP",
            "Physique et SI",
            "2023%20MP%20SUJET%20DE%20PHYSIQUE%20ET%20S.I.%20(X).pdf",
            "2023%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20ET%20S.I.%20(X).pdf",
        ),
        (
            "X-ENS",
            "MPI",
            "Informatique C",
            "2023%20MPI%20SUJET%20INFORMATIQUE%20C%20(XULSR).pdf",
            "2023%20MPI%20RAPPORT%20ECRIT%20INFORMATIQUE%20C%20(XULSR).pdf",
        ),
        (
            "X",
            "MPI",
            "Physique MPI",
            "2023%20MPI%20SUJET%20PHYSIQUE%20MPI%20(X).pdf",
            "2023%20MPI%20RAPPORT%20ECRIT%20PHYSIQUE%20(X).pdf",
        ),
    )
]
