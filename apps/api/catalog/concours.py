"""Casse canonique du concours.

Les clés R2 portent le segment (`x-ens`, `x`). Le catalogue affiche le libellé
(`X-ENS`, `X`, `Centrale-Supélec`). On ne réécrit que cette casse (et les accents) :
un libellé dont le slug diffère du segment (« CentraleSupélec » saisi à la main, slug
`centralesupelec`) reste tel qu'il a été saisi, pour ne pas changer l'adresse de la fiche.
"""

from __future__ import annotations

from bellecopie.corpus.index import _slugify
from catalog.annales_dossiers import LIBELLES_CONCOURS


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


def facettes_concours() -> list[str]:
    """Concours distincts, dans l'ordre d'affichage alphabétique du libellé stocké."""
    from catalog.models import ExamContext

    return list(
        ExamContext.objects.order_by("concours").values_list("concours", flat=True).distinct()
    )
