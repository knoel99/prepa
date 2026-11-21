"""Casse canonique du concours.

Les clés R2 portent le segment (`x-ens`, `x`). Le catalogue affiche le libellé
(`X-ENS`, `X`, `Centrale-Supélec`). On ne réécrit que cette casse (et les accents) :
un libellé dont le slug diffère du segment (« CentraleSupélec » saisi à la main, slug
`centralesupelec`) reste tel qu'il a été saisi, pour ne pas changer l'adresse de la fiche.
"""

from __future__ import annotations

from bellecopie.corpus.index import _slugify

# Segment de concours → libellé affiché. Stable : on n'invente pas un nom de banque.
# Le slug du libellé redonne le jeton (« Centrale-Supélec » → `centrale-supelec`) : sinon
# la fiche prendrait un slug que le registre ne connaît pas, donc sans URL officielle.
LIBELLES_CONCOURS: dict[str, str] = {
    "x-ens": "X-ENS",
    "x": "X",
    "ccinp": "CCINP",
    "centrale-supelec": "Centrale-Supélec",
    "mines-ponts": "Mines-Ponts",
    "agro-veto": "Agro-Véto",
    "banque-pt": "Banque PT",
    "hec": "HEC",
    "bce": "BCE",
    "ecricome": "ECRICOME",
    "e3a-polytech": "e3a-Polytech",
    "ens": "ENS",
    "ats": "ATS",
    "g2e": "G2E",
    "centrale": "Centrale",
    "mines": "Mines",
    "agregation": "Agrégation",
    "capes": "CAPES",
    "insp": "INSP",
    "iep": "IEP",
    "bel": "BEL",
    "enm": "ENM",
    "geipi-polytech": "Geipi Polytech",
    "concours-general": "Concours général",
    "dnb": "DNB",
}


def concours_canonique(valeur: str) -> str:
    """Libellé de casse officielle, ou la valeur d'origine si elle n'est pas qu'une casse."""
    brut = (valeur or "").strip()
    if not brut:
        return brut
    jeton = _slugify(brut)
    libelle = LIBELLES_CONCOURS.get(jeton)
    if libelle is None or _slugify(libelle) != jeton:
        return brut
    return libelle


#: Segments dont le libellé ne change que la casse. La contrainte les refuse.
JETONS_INTERDITS = tuple(
    sorted(
        jeton
        for jeton, libelle in LIBELLES_CONCOURS.items()
        if _slugify(libelle) == jeton and jeton != libelle
    )
)
