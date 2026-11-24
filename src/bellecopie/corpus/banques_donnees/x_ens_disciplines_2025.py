"""Sujets communs de langues et de français, informatique, physique et SI en 2025."""

from ..banques import EpreuveExterne

_X = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/"

EPREUVES = [
    EpreuveExterne(concours, filiere, matiere, 2025, _X + sujet, _X + rapport)
    for concours, filiere, matiere, sujet, rapport in (
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Français",
            "Fran%C3%A7ais%20MP%20MPI%20PC%20sujet.pdf",
            "Ecrits_MP%2C%20MPI%20et%20PC_fran%C3%A7ais%20OK.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Anglais",
            "Anglais%20sujet.pdf",
            "Ecrits_MP%2C%20MPI%2C%20PC%20et%20PSI_anglais%20OK.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Allemand",
            "Allemand%20sujet.pdf",
            "Ecrits_MP%2C%20MPI%2C%20PC%20et%20PSI_allemand%20OK.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Arabe",
            "Arabe%20sujet.pdf",
            "Ecrits_MP%2C%20MPI%2C%20PC%20et%20PSI_arabe%20OK.pdf",
        ),
        (
            "X-ENS",
            "MP-MPI-PC-PSI",
            "Espagnol",
            "Espagnol%20sujet.pdf",
            "Ecrits_MP%2C%20MPI%20et%20PC_espagnol%20OK_0.pdf",
        ),
        (
            "X-ENS",
            "MP-PC-PSI",
            "Informatique B",
            "Info%20B%20MP%20PC.pdf",
            "Ecrits_MP%20et%20PC_info%20B%20OK.pdf",
        ),
        (
            "X-ENS",
            "MPI",
            "Informatique C",
            "Info%20C%20MPI.pdf",
            "Ecrits_MPI_Info%20C.pdf",
        ),
        (
            "X-ENS",
            "MPI",
            "Physique MPI",
            "Physique%20MPI.pdf",
            "Ecrits_MPI_Physique%20OK.pdf",
        ),
        (
            "X",
            "MP",
            "Physique et SI",
            "Physique%20et%20SI%20MP%20sujet.pdf",
            "Ecrits_MP_Physique%20et%20SI%20OK.pdf",
        ),
    )
]
