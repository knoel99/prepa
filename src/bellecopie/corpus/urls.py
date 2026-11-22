"""URLs officielles des sujets et rapports — pointent vers la banque, jamais rehébergées."""

from __future__ import annotations

from .. import config
from .banques import BANQUES_EXTERNES
from .index import chemins_historiques_x
from .index import slug as canonical_slug
from .manifest import CORPUS


def _url_manifest(chemin_relatif: str) -> str | None:
    url = CORPUS.get(chemin_relatif, "")
    return url or None


_Urls = tuple[str | None, str | None]

# Index du registre, construit une fois par liste (`BANQUES_EXTERNES` compte des milliers
# d'épreuves : un parcours par fiche et par champ coûterait chaque page du catalogue).
# La liste elle-même sert de clé : un test qui la remplace reconstruit l'index.
_INDEX: tuple[object, dict[str, _Urls], dict[str, _Urls]] | None = None


def _index_registre() -> tuple[dict[str, _Urls], dict[str, _Urls]]:
    """``(slug exact → URL, slug par filière d'une épreuve commune → URL)``.

    Première occurrence retenue, comme l'ancien parcours linéaire.
    """
    global _INDEX
    registre = BANQUES_EXTERNES
    if _INDEX is not None and _INDEX[0] is registre:
        return _INDEX[1], _INDEX[2]
    exacts: dict[str, _Urls] = {}
    communes: dict[str, _Urls] = {}
    for ep in registre:
        urls = (ep.sujet_url, ep.rapport_url)
        exacts.setdefault(canonical_slug(ep.concours, ep.filiere, ep.matiere, ep.annee), urls)
        filieres = ep.filiere.split("-")
        if len(filieres) > 1:
            for f in filieres:
                communes.setdefault(canonical_slug(ep.concours, f, ep.matiere, ep.annee), urls)
    _INDEX = (registre, exacts, communes)
    return exacts, communes


def urls_epreuve(
    concours: str, filiere: str, matiere: str, annee: int
) -> tuple[str | None, str | None]:
    """Renvoie (url_sujet, url_rapport) officielles pour une épreuve, ou (None, None)."""
    sg = canonical_slug(concours, filiere, matiere, annee)
    exacts, communes = _index_registre()
    if sg in exacts:
        return exacts[sg]
    # Épreuve commune (filière composée « MP-MPI-PC-PSI ») : en production, la fiche
    # composite est remplacée par une fiche par filière (`ingest_catalog
    # --fiches-par-filiere`). La fiche `…_mp_…` reprend les URL de l'épreuve commune.
    if sg in communes:
        return communes[sg]

    if concours.upper() not in ("X-ENS", "X"):
        return None, None

    # Une fiche créée par `sync_catalog_from_r2` porte les segments de la clé R2
    # (`x-ens`, `informatique-b`) au lieu des libellés (`X-ENS`, `Informatique B`).
    for candidat in dict.fromkeys((matiere, matiere.replace("-", " "))):
        try:
            chemins = chemins_historiques_x(candidat, annee)
            break
        except ValueError:
            continue
    else:
        return None, None

    base = config.SOURCES_DIR.as_posix()
    sujet_rel = chemins.sujet.as_posix().removeprefix(f"{base}/")
    rapport_rel = chemins.rapport.as_posix().removeprefix(f"{base}/")
    return _url_manifest(sujet_rel), _url_manifest(rapport_rel)
