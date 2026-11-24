"""Écrits de Polytechnique et des ENS pour la session 2024."""

from ..banques import EpreuveExterne

_X = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/"

EPREUVES = [
    EpreuveExterne(concours, filiere, matiere, 2024, _X + sujet, _X + rapport)
    for concours, filiere, matiere, sujet, rapport in (
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Français",
            "2024%20MP-MPI-PC%20SUJET%20FRANCAIS%20(XEULSR).pdf",
            "2024%20MP%2C%20MPI%2C%20PC%20RAPPORT%20ECRIT%20DE%20FRANCAIS%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Anglais",
            "2024%20MP-MPI-PC-PSI%20SUJET%20ANGLAIS%20(XEULSR).pdf",
            "2024%20MP-MPI-PC%20RAPPORT%20ECRIT%20ANGLAIS%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Allemand",
            "2024%20MP-MPI-PC-PSI%20SUJET%20ALLEMAND%20(XEULSR).pdf",
            "2024%20MP-MPI-PC%20RAPPORT%20ECRIT%20ALLEMAND%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Arabe",
            "2024%20MP-MPI-PC-PSI%20SUJET%20ARABE%20(XEULSR).pdf",
            "2024%20MP-MPI-PC%20RAPPORT%20ECRIT%20ARABE%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Espagnol",
            "2024%20MP-MPI-PC-PSI%20SUJET%20ESPAGNOL%20(XEULSR).pdf",
            "2024%20MP-MPI-PC%20RAPPORT%20ECRIT%20ESPAGNOL%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Informatique B",
            "2024%20MP-MPI-PC-PSI%20SUJET%20INFORMATIQUE%20B%20(XELSR).pdf",
            "2024%20MP%20RAPPORT%20ECRIT%20INFORMATIQUE%20B%20(XLSR)_0.pdf",
        ),
        (
            "X",
            "MP",
            "Physique et SI",
            "2024%20MP%20SUJET%20PHYSIQUE%20ET%20S.I.%20(X).pdf",
            "2024%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20ET%20S.I.%20(X).pdf",
        ),
        (
            "X-ENS",
            "MPI",
            "Informatique C",
            "2024%20MPI%20SUJET%20INFORMATIQUE%20C%20(XULSR).pdf",
            "2024%20MPI%20RAPPORT%20ECRIT%20INFORMATIQUE%20C%20(XULSR)_0.pdf",
        ),
        (
            "X",
            "MPI",
            "Physique MPI",
            "2024%20MPI%20SUJET%20PHYSIQUE%20MPI%20(X).pdf",
            "2024%20MPI%20RAPPORT%20ECRIT%20PHYSIQUE%20(X)_0.pdf",
        ),
    )
]
