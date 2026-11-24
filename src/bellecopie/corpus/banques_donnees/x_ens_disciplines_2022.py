"""Écrits de Polytechnique et des ENS pour la session 2022."""

from ..banques import EpreuveExterne

_X = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/"

EPREUVES = [
    EpreuveExterne(concours, filiere, matiere, 2022, _X + sujet, _X + rapport)
    for concours, filiere, matiere, sujet, rapport in (
        (
            "X-ENS",
            "MP-PC-PSI",
            "Français",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20DE%20FRANCAIS%20(XEULSR).pdf",
            "2022%20MP-PC-PSI%20RAPPORT%20ECRIT%20FRANCAIS%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Anglais",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20D'ANGLAIS%20(XEULSR).pdf",
            "2022%20MP-PC%20RAPPORT%20ECRIT%20ANGLAIS%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Allemand",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20D'ALLEMAND%20(XEULSR)_0.pdf",
            "2022%20MP-PC%20RAPPORT%20ECRIT%20ALLEMAND%20(XEULSR)_0.pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Arabe",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20D'ARABE%20(XEULSR).pdf",
            "2022%20MP-PC%20RAPPORT%20ECRIT%20ARABE%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Espagnol",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20D'ESPAGNOL%20(XEULSR).pdf",
            "2022%20MP-PC%20RAPPORT%20ECRIT%20ESPAGNOL%20(XEULSR).pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Informatique B",
            "2022%20MP-PC-PSI%20SUJET%20ECRIT%20D'%20INFORMATIQUE%20B%20(XELSR)_0.pdf",
            "2022%20RAPPORT%20ECRIT%20INFORMATIQUE%20B%20-2h%20(XLSR)_0.pdf",
        ),
        (
            "X",
            "MP",
            "Physique et SI",
            "2022%20MP%20SUJET%20ECRIT%20DE%20PHYSIQUE%20ET%20S.I.%20(X).pdf",
            "2022%20MP%20RAPPORT%20ECRIT%20PHYSIQUE%20ET%20SCIENCES%20DE%20L'INGENIEUR%20(X).pdf",
        ),
    )
]
