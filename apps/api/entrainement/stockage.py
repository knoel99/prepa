"""Dépôt fichier des sujets inédits, sous le préfixe `inedits/` seulement.

Le corps servi à l'élève est celui de la base. Le fichier est un double local
quand `DOCUMENT_STORAGE=local`. En mode R2, rien n'est envoyé : les secrets du
seau ne sont pas touchés, et une clé `annales/` n'est jamais écrite.
"""

from __future__ import annotations

import re

from catalog.document_store import LocalDocumentStore, get_document_store
from django.conf import settings

PREFIXE = "inedits/"
_SLUG = re.compile(r"[a-f0-9]{32}\Z")
_ROLES = frozenset({"sujet", "copie", "notice"})


class CleIneditRefusee(ValueError):
    """Clé hors de `inedits/<slug>/<rôle>.md`."""


def cle_inedit(slug: str, role: str) -> str:
    """Clé relative. Refuse tout ce qui n'est pas un sujet inédit."""
    if role not in _ROLES or _SLUG.fullmatch(slug) is None:
        raise CleIneditRefusee("clé hors inedits/")
    cle = f"{PREFIXE}{slug}/{role}.md"
    _exiger(cle)
    return cle


def _exiger(cle: str) -> None:
    if not cle.startswith(PREFIXE):
        raise CleIneditRefusee("clé hors inedits/")
    morceaux = cle.split("/")
    if "annales" in morceaux or any(morceau in ("", ".", "..") for morceau in morceaux):
        raise CleIneditRefusee("clé hors inedits/")
    if not cle.endswith(".md"):
        raise CleIneditRefusee("clé hors inedits/")


def deposer_inedit(cle: str, texte: str) -> bool:
    """Écrit le Markdown sous la racine locale. Faux si le disque n'est pas le store.

    Lève `CleIneditRefusee` avant d'ouvrir le stockage si la clé n'est pas un inédit.
    """
    _exiger(cle)
    if settings.DOCUMENT_STORAGE != "local":
        return False
    store = get_document_store()
    if not isinstance(store, LocalDocumentStore):
        return False
    chemin = store._chemin(cle)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")
    return True
