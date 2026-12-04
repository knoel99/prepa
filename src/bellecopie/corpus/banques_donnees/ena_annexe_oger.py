"""Énoncés de culture générale de l’ENA publiés dans l’annexe de Claire Oger."""

from ..banques import EpreuveExterne

_ANNEXE = (
    "https://www.pressesdesciencespo.fr/resources/titles/27246100260440/"
    "extras/AnnexesenLigne_Oger.pdf"
)

_PAGES = {
    1949: 5,
    1950: 5,
    1951: 5,
    1952: 5,
    1953: 5,
    1954: 6,
    1955: 6,
    1956: 6,
    1957: 6,
    1958: 6,
    1959: 6,
    1960: 6,
    1961: 6,
    1962: 6,
    1963: 6,
    1964: 6,
    1965: 7,
    1966: 7,
    1967: 7,
    1968: 7,
    1969: 7,
    1970: 7,
    1971: 7,
    1972: 7,
    1973: 8,
    1974: 8,
    1975: 8,
    1976: 8,
    1977: 8,
    1978: 8,
    1979: 9,
    1980: 9,
    1981: 9,
    1982: 10,
    1983: 10,
    1984: 10,
    1985: 10,
    1986: 10,
    1987: 10,
    1988: 11,
    1989: 11,
    1990: 11,
    1991: 11,
    1992: 11,
    1993: 11,
    1994: 12,
    1995: 12,
    1996: 12,
    1997: 12,
    1998: 13,
    1999: 13,
    2000: 13,
}

EPREUVES = [
    EpreuveExterne(
        "ENA",
        "Archives des concours",
        "Culture générale",
        annee,
        f"{_ANNEXE}#page={page}",
        sujet_provenance=(
            "Énoncés transcrits par Claire Oger dans Le Façonnage des élites de la République, "
            "Presses de Sciences Po, annexe 2. La page regroupe les sujets de la session."
        ),
    )
    for annee, page in _PAGES.items()
]
