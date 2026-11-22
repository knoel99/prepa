"""Compositions communes de français et de langues de l'X, de l'ESPCI et des ENS."""

from ..banques import EpreuveExterne

_X = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content"

EPREUVES = [
    EpreuveExterne("X-ENS", "MP-MPI-PC-PSI", matiere, 2026, f"{_X}/{sujet}", f"{_X}/{rapport}")
    for matiere, sujet, rapport in (
        ("Français", "Fran%C3%A7ais.pdf", "All%20Filieres_Fran%C3%A7ais%20OK.pdf"),
        ("Anglais", "LVE%20Anglais.pdf", "All%20filieres_Anglais%20OK.pdf"),
        ("Allemand", "LVE%20Allemand.pdf", "All%20Fili%C3%A8res_Allemand%20OK.pdf"),
        ("Arabe", "LVE%20Arabe.pdf", "All%20filieres_Arabe%20OK.pdf"),
        ("Espagnol", "LVE%20Espagnol.pdf", "All%20filieres_Espagnol%20OK.pdf"),
    )
]
