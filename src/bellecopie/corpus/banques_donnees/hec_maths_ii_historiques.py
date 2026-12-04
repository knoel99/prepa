"""Fac-similés de mathématiques II HEC, avant les gardes BCE du recueil."""

from ..banques import EpreuveExterne

_RECUEIL = "https://baptiste-gorin.fr/AnnalesEC/HEC2_1978-2023.pdf"
_GARDES = [
    (1978, 1, "Concours d’admission"),
    (1979, 3, "Concours d’admission"),
    (1980, 5, "Concours d’admission"),
    (1981, 7, "Concours d’admission"),
    (1982, 9, "Toutes options"),
    (1983, 11, "Toutes options"),
    (1984, 12, "Toutes options"),
    (1985, 13, "Toutes options"),
    (1986, 16, "Générale, économique et technologique"),
    (1987, 18, "Générale, économique et technologique"),
    (1988, 20, "Option générale"),
    (1989, 23, "Option générale"),
    (1990, 26, "Générale, économique et technologique"),
    (1991, 31, "Générale, économique et technologique"),
    (1992, 34, "Option générale"),
    (1993, 38, "Option générale"),
    (1994, 42, "Option générale"),
    (1995, 46, "Option générale"),
    (1996, 52, "Option scientifique"),
    (1997, 56, "Option scientifique"),
    (1998, 60, "Option scientifique"),
    (1999, 64, "Option scientifique"),
    (2000, 68, "Option scientifique"),
    (2001, 72, "Option scientifique"),
    (2002, 76, "Option scientifique"),
    (2003, 80, "Option scientifique"),
]

EPREUVES = [
    EpreuveExterne(
        "HEC",
        filiere,
        "Mathématiques II",
        annee,
        f"{_RECUEIL}#page={page}",
        sujet_provenance="Fac-similé du sujet, dans le recueil de Baptiste Gorin.",
    )
    for annee, page, filiere in _GARDES
]
