"""Sujets du département des sciences de l’Antiquité au CNEL 2022."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"
_RAPPORT = _PSL + "dsa-rapport-cnel2022.pdf"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "CNEL Lettres",
        matiere,
        2022,
        _PSL + fichier,
        _RAPPORT,
        sujet_provenance=precision,
    )
    for matiere, fichier, precision in (
        (
            "Tite-Live — les Bacchanales",
            "dsa-cnel2022-1.pdf",
            "Dossier 1.",
        ),
        (
            "Virgile — la langue poétique des Géorgiques",
            "dsa-cnel2022-2.pdf",
            "Les numéros 2 et 8 donnent les mêmes consignes et le même dossier. Une "
            "épreuve est comptée.",
        ),
        (
            "Quintus de Smyrne — la Suite d’Homère",
            "dsa-cnel2022-3.pdf",
            "Dossier 3.",
        ),
        (
            "Lucain — la mort de Pompée",
            "dsa-cnel2022-4.pdf",
            "Dossier 4.",
        ),
        (
            "Apollonios de Rhodes — les Argonautiques",
            "dsa-cnel2022-5.pdf",
            "Les numéros 5, 10 et 11 donnent les mêmes consignes et le même dossier. Une"
            " épreuve est comptée.",
        ),
        (
            "Thucydide — les vestiges et la puissance des cités",
            "dsa-cnel2022-6.pdf",
            "Les numéros 6 et 7 donnent les mêmes consignes et le même dossier. Une "
            "épreuve est comptée.",
        ),
        (
            "Sénèque — la Lettre 54",
            "dsa-cnel2022-9.pdf",
            "Dossier 9.",
        ),
        (
            "Orose — les Histoires contre les païens",
            "dsa-cnel2022-12.pdf",
            "Dossier 12.",
        ),
        (
            "Procope — la prise d’Antioche",
            "dsa-cnel2022-13.pdf",
            "Dossier 13.",
        ),
        (
            "Jérôme — la vie d’Asella",
            "dsa-cnel2022-14.pdf",
            "Dossier 14.",
        ),
        (
            "Tacite — les peuples de Germanie",
            "dsa-cnel2022-15.pdf",
            "Dossier 15.",
        ),
    )
]
