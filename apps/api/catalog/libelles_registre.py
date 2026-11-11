"""Libellés officiels d'une épreuve, retrouvés par l'identité de sa clé R2.

Une fiche créée par ``sync_catalog_from_r2`` ne connaît que les segments de la clé
(``ccinp`` / ``mp`` / ``francais-philosophie``). Le registre des épreuves
(``corpus.banques`` : banques hors X et ``EPREUVES_X_2026``) porte les libellés
officiels de **la même** épreuve. On ne les reprend qu'à identité exacte (concours,
filière simple, matière, année, comparés en slug) : jamais le libellé d'une voisine.
Une épreuve commune (filière composée) prête ses libellés à chacune de ses filières.
"""

from __future__ import annotations

from functools import cache

from bellecopie.corpus.banques import BANQUES_EXTERNES, EPREUVES_X_2026
from bellecopie.corpus.index import _slugify
from bellecopie.corpus.index import slug as slug_epreuve
from catalog.filieres import LIBELLES, decouper_liste

#: Session des épreuves X du registre (`EPREUVES_X_2026` ne porte pas l'année).
_ANNEE_X = 2026


@cache
def _index() -> dict[tuple[str, str, str, int], tuple[str, str]]:
    entrees = [(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES]
    entrees += [(c, f, m, _ANNEE_X) for c, f, m in EPREUVES_X_2026]
    index: dict[tuple[str, str, str, int], tuple[str, str]] = {}
    for concours, filiere, matiere, annee in entrees:
        segment = _slugify(filiere)
        for simple in decouper_liste(segment) or (segment,):
            cle = (_slugify(concours), simple, _slugify(matiere), int(annee))
            index.setdefault(cle, (concours, matiere))
    return index


def libelles_officiels(concours: str, filiere: str, matiere: str, annee: int):
    """``(concours, filière, matière)`` officiels, ou ``None`` hors registre.

    Le slug des libellés rendus est celui de l'identité reçue : la fiche ne change
    jamais d'adresse.
    """
    segment = _slugify(filiere)
    libelle_filiere = LIBELLES.get(segment)
    trouve = _index().get((_slugify(concours), segment, _slugify(matiere), int(annee)))
    if trouve is None or libelle_filiere is None:
        return None
    libelles = (trouve[0], libelle_filiere, trouve[1])
    if slug_epreuve(*libelles, int(annee)) != slug_epreuve(concours, filiere, matiere, int(annee)):
        return None
    return libelles


def est_segment(valeur: str) -> bool:
    """Valeur restée au format de la clé R2 (``informatique-b``, ``x-ens``, ``mp``)."""
    valeur = valeur or ""
    return bool(valeur) and valeur == _slugify(valeur)


def libelles_a_corriger(epreuve) -> tuple[str, str, str]:
    """Libellés à poser sur une fiche existante, ou ``()`` s'il n'y a rien à faire.

    Seuls les champs encore au format segment sont remplacés : un libellé saisi à la
    main (« CentraleSupélec ») reste tel quel.
    """
    actuels = (epreuve.concours or "", epreuve.filiere or "", epreuve.matiere or "")
    if not any(est_segment(valeur) for valeur in actuels):
        return ()
    # L'identité se lit dans le slug (adresse stable) : un libellé saisi qui ne s'y
    # réduit pas (« CentraleSupélec » → `centralesupelec`) n'empêche pas la recherche.
    morceaux = (epreuve.slug or "").split("_")
    identite = morceaux[:3] if len(morceaux) == 4 else list(actuels)
    officiels = libelles_officiels(*identite, epreuve.annee)
    if officiels is None or slug_epreuve(*officiels, int(epreuve.annee)) != epreuve.slug:
        return ()
    poses = tuple(
        officiel if est_segment(actuel) else actuel
        for actuel, officiel in zip(actuels, officiels, strict=True)
    )
    return poses if poses != actuels else ()
