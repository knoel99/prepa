"""URLs officielles des sujets et rapports — pointent vers la banque, jamais rehébergées."""

from __future__ import annotations

from .. import config
from .banques import BANQUES_EXTERNES
from .index import chemins_epreuve
from .index import slug as canonical_slug
from .manifest import CORPUS


def _url_manifest(chemin_relatif: str) -> str | None:
    url = CORPUS.get(chemin_relatif, "")
    return url or None


def urls_epreuve(
    concours: str, filiere: str, matiere: str, annee: int
) -> tuple[str | None, str | None]:
    """Renvoie (url_sujet, url_rapport) officielles pour une épreuve, ou (None, None)."""
    sg = canonical_slug(concours, filiere, matiere, annee)
    for ep in BANQUES_EXTERNES:
        if canonical_slug(ep.concours, ep.filiere, ep.matiere, ep.annee) == sg:
            return ep.sujet_url, ep.rapport_url

    if concours not in ("X-ENS", "X"):
        return None, None

    try:
        chemins = chemins_epreuve(matiere, annee)
    except ValueError:
        return None, None

    base = config.SOURCES_DIR.as_posix()
    sujet_rel = chemins.sujet.as_posix().removeprefix(f"{base}/")
    rapport_rel = chemins.rapport.as_posix().removeprefix(f"{base}/")
    return _url_manifest(sujet_rel), _url_manifest(rapport_rel)
