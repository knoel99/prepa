"""Dossiers d'annales locaux → identité de catalogue.

Un dossier conforme s'appelle ``<concours>_<filiere>_<matiere>_<YYYY>``
(jetons en minuscules, tirets internes autorisés). Les noms qui commencent
par ``_`` ou ``.``, et ceux qui ne suivent pas ce motif (``x-ens_inter-ens``,
``x_mp_info``, ``README.md``), sont ignorés.

Le papier Maths A déjà au catalogue (X / X-ENS, MP) vit dans
``x-ens_mp_maths_<année>`` (jeton ``maths``, pas ``maths-a``). Il réutilise
le slug canonique ``x-ens_mp_maths-a_<année>`` et le libellé « Maths A »,
pour ne pas créer une seconde ligne par année.

Aucune lecture réseau. Les drapeaux sujet / rapport décrivent les fichiers
présents dans le dossier, pas une URL de banque.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from bellecopie.corpus.index import slug as slug_canonique
from catalog.alias_identite import libelles_canoniques
from catalog.filieres import LIBELLES, decouper_liste

# Jeton de dossier → libellé affiché. Stable : on n'invente pas un nom de banque.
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

_DOSSIER = re.compile(
    r"^(?P<concours>[a-z0-9]+(?:-[a-z0-9]+)*)"
    r"_(?P<filiere>[a-z0-9]+(?:-+[a-z0-9]+)*)"
    r"_(?P<matiere>[a-z0-9]+(?:-+[a-z0-9]+)*)"
    r"_(?P<annee>(?:19|20)\d{2})$"
)
_SUFFIXES_DOC = {".pdf", ".md", ".markdown"}
_README = {"readme.md", "readme.markdown"}
_SUJET = re.compile(r"sujet", re.IGNORECASE)
_RAPPORT = re.compile(r"rapport", re.IGNORECASE)


@dataclass(frozen=True)
class EpreuveDossier:
    """Une épreuve lue dans l'arbre, prête pour ``update_or_create``."""

    dossiers: tuple[str, ...]
    concours: str
    filiere: str
    matiere: str
    annee: int
    slug: str
    has_sujet: bool
    has_rapport: bool


def libelle_concours(jeton: str) -> str:
    """Libellé affiché. Les banques connues sont explicites ; le repli ne traduit pas."""
    if jeton in LIBELLES_CONCOURS:
        return LIBELLES_CONCOURS[jeton]
    return "-".join(_capitaliser(morceau) for morceau in jeton.split("-") if morceau)


def libelle_matiere(jeton: str) -> str:
    """Libellé lisible tiré du jeton (``physique`` → Physique, ``maths-1`` → Maths 1)."""
    return " ".join(_mot_matiere(morceau) for morceau in jeton.split("-") if morceau)


def analyser_nom(nom: str) -> tuple[str, str, str, int, str] | None:
    """``(concours, filiere, matiere, annee, slug)`` ou ``None`` si le nom est hors motif."""
    if nom.startswith((".", "_")):
        return None
    correspondance = _DOSSIER.fullmatch(nom.lower())
    if correspondance is None:
        return None
    concours_j = correspondance.group("concours")
    filiere_j = correspondance.group("filiere")
    matiere_j = correspondance.group("matiere")
    annee = int(correspondance.group("annee"))
    if concours_j == "x-ens" and filiere_j == "mp" and matiere_j == "maths":
        concours, filiere, matiere = "X-ENS", "MP", "Maths A"
    else:
        concours = libelle_concours(concours_j)
        filiere = filiere_j.upper()
        matiere = libelle_matiere(matiere_j)
        officiels = _libelles_registre(concours_j, filiere_j, matiere_j, annee)
        if officiels is not None:
            # Libellés du registre (accents, casse : « Rédaction », « Physique-chimie 1 »)
            # pour la même épreuve ; la filière (simple ou liste) reste celle du dossier.
            concours, filiere_simple, matiere = officiels
            if not decouper_liste(filiere_j):
                filiere = filiere_simple
    # Même alias que la synchro R2 : un dossier `hec_ecg_…_2025` nourrit la fiche BCE.
    concours, filiere, matiere = libelles_canoniques(concours, filiere, matiere, annee)
    return concours, filiere, matiere, annee, slug_canonique(concours, filiere, matiere, annee)


def _libelles_registre(concours: str, filiere: str, matiere: str, annee: int):
    """Libellés du registre pour cette identité de dossier, sinon ``None``.

    Une liste de filières se cherche par sa première filière simple. Le slug des
    libellés rendus redonne les jetons du dossier (``libelles_officiels`` le garantit).
    """
    from catalog.filieres import decouper_liste
    from catalog.libelles_registre import libelles_officiels

    simple = (decouper_liste(filiere) or (filiere,))[0]
    return libelles_officiels(concours, simple, matiere, annee)


def planifier(racine: Path) -> tuple[list[EpreuveDossier], list[str]]:
    """Épreuves à écrire, et noms ignorés (fichiers, ``_…``, motif non conforme).

    Deux dossiers qui résolvent le même slug (``x-ens_mp_maths_2022`` et
    ``x-ens_mp_maths-a_2022``) n'en font qu'une ligne : les drapeaux se cumulent.
    """
    par_slug: dict[str, EpreuveDossier] = {}
    ignores: list[str] = []
    for enfant in sorted(racine.iterdir(), key=lambda chemin: chemin.name):
        nom = enfant.name
        if nom.startswith(".") or not enfant.is_dir() or enfant.is_symlink() or nom.startswith("_"):
            ignores.append(nom)
            continue
        identite = analyser_nom(nom)
        if identite is None:
            ignores.append(nom)
            continue
        has_sujet, has_rapport = _presence(enfant)
        for concours, filiere, matiere, annee, slug_ep in _par_filiere(identite):
            deja = par_slug.get(slug_ep)
            if deja is None:
                par_slug[slug_ep] = EpreuveDossier(
                    dossiers=(nom,),
                    concours=concours,
                    filiere=filiere,
                    matiere=matiere,
                    annee=annee,
                    slug=slug_ep,
                    has_sujet=has_sujet,
                    has_rapport=has_rapport,
                )
                continue
            par_slug[slug_ep] = EpreuveDossier(
                dossiers=tuple(sorted((*deja.dossiers, nom))),
                concours=deja.concours,
                filiere=deja.filiere,
                matiere=deja.matiere,
                annee=deja.annee,
                slug=deja.slug,
                has_sujet=deja.has_sujet or has_sujet,
                has_rapport=deja.has_rapport or has_rapport,
            )
    lignes = [par_slug[cle] for cle in sorted(par_slug)]
    return lignes, ignores


def _par_filiere(identite: tuple[str, str, str, int, str]) -> list[tuple[str, str, str, int, str]]:
    """Une épreuve commune (``mines-ponts_mp-pc-psi_…``) donne une fiche par filière, comme
    la synchro R2 et ``ingest_catalog --fiches-par-filiere`` : jamais de fiche composite."""
    concours, filiere, matiere, annee, slug_ep = identite
    liste = decouper_liste(filiere.lower())
    if not liste:
        return [identite]
    return [
        (
            concours,
            LIBELLES[f],
            matiere,
            annee,
            slug_canonique(concours, LIBELLES[f], matiere, annee),
        )
        for f in liste
    ]


def _capitaliser(morceau: str) -> str:
    if not morceau:
        return morceau
    return morceau[0].upper() + morceau[1:]


def _mot_matiere(morceau: str) -> str:
    if len(morceau) == 1 and morceau.isalpha():
        return morceau.upper()
    if morceau.isdigit():
        return morceau
    return _capitaliser(morceau)


def _presence(dossier: Path) -> tuple[bool, bool]:
    """``(has_sujet, has_rapport)`` d'après les fichiers directement dans le dossier."""
    has_sujet = has_rapport = False
    for enfant in dossier.iterdir():
        if not enfant.is_file() or enfant.is_symlink():
            continue
        nom = enfant.name
        if nom.startswith(".") or nom.lower() in _README:
            continue
        if enfant.suffix.lower() not in _SUFFIXES_DOC:
            continue
        if _SUJET.search(nom):
            has_sujet = True
        if _RAPPORT.search(nom):
            has_rapport = True
    return has_sujet, has_rapport
