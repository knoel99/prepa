"""Sujets du département des sciences de l’Antiquité au CNEL 2021."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL", "CNEL Lettres", matiere, 2021, _PSL + fichier, sujet_provenance=precision
    )
    for matiere, fichier, precision in (
        (
            "Justin de Néapolis — l’Apologie",
            "dsa-1-sujet_epreuve_ecrite.pdf",
            "Les numéros 1 et 9 donnent les mêmes consignes et le même dossier. Une "
            "épreuve est comptée.",
        ),
        (
            "Thucydide — les origines de l’histoire grecque",
            "dsa-2-sujet_epreuve_ecrite.pdf",
            "Les numéros 2, 4, 6 et 13 donnent les mêmes consignes et le même dossier. "
            "Une épreuve est comptée.",
        ),
        (
            "Quintilien — latin et langues étrangères",
            "dsa-3-sujet_epreuve_ecrite.pdf",
            "Les numéros 3 et 10 donnent les mêmes consignes et le même dossier. Une "
            "épreuve est comptée.",
        ),
        (
            "Homère — le songe de Télémaque",
            "dsa-5-sujet_epreuve_ecrite.pdf",
            "Dossier 5.",
        ),
        (
            "Stace — le tombeau de Priscilla",
            "dsa-7-sujet_epreuve_ecrite.pdf",
            "Les numéros 7 et 11 donnent les mêmes consignes et le même dossier. Une "
            "épreuve est comptée.",
        ),
    )
]
