"""Corps Markdown d'une fiche, lu depuis le chemin stocké sur l'épreuve.

Même résolution que le PDF du store : le fichier local si ce process le voit,
sinon l'objet R2. La lecture R2 reste ici (GetObject). Aucune URL pré-signée
n'est fabriquée. Un chemin vide ne cherche pas un `.md` voisin.
"""

from __future__ import annotations

from pathlib import Path

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from .cache_markdown import cache_markdown
from .document_store import (
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    LocalDocumentStore,
    R2DocumentStore,
    StockageIndisponible,
    normaliser_cle,
    variables_r2_manquantes,
)

_SUFFIXES_MD = {".md", ".markdown"}


def lire_markdown(chemin: str) -> str | None:
    """Texte UTF-8 du chemin, ou None si le chemin est vide, illisible ou absent.

    N'élève pas : une fiche sans fichier reste une fiche.
    """
    if not (chemin or "").strip():
        return None
    try:
        cle = normaliser_cle(chemin)
    except CleInvalide:
        return None
    if Path(cle).suffix.lower() not in _SUFFIXES_MD:
        return None
    texte = _lire_local(cle)
    if texte is None and not _local_present(cle):
        texte = _lire_r2(cle)
    if texte is None or not texte.strip():
        return None
    return texte


def _local_present(cle: str) -> bool:
    try:
        return LocalDocumentStore(settings.BELLECOPIE_DOCUMENTS_DIR).existe(cle)
    except (CleInvalide, OSError):
        return False


def _lire_local(cle: str) -> str | None:
    if not _local_present(cle):
        return None
    try:
        return LocalDocumentStore(settings.BELLECOPIE_DOCUMENTS_DIR).lire_texte(cle)
    except (CleInvalide, DocumentIllisible, DocumentIntrouvable, OSError):
        # Le fichier est là mais illisible : on ne le remplace pas par R2.
        return ""


def _lire_r2(cle: str) -> str | None:
    if variables_r2_manquantes():
        return None
    trouve = cache_markdown.lire(cle)
    if trouve is not None:
        return trouve
    try:
        store = R2DocumentStore(
            bucket=settings.R2_BUCKET,
            endpoint_url=settings.R2_ENDPOINT_URL,
            access_key_id=settings.R2_ACCESS_KEY_ID,
            secret_access_key=settings.R2_SECRET_ACCESS_KEY,
            presign_ttl=settings.R2_PRESIGN_TTL_SECONDS,
        )
        texte = store.lire_texte(cle)
    except (
        CleInvalide,
        DocumentIllisible,
        DocumentIntrouvable,
        ImproperlyConfigured,
        StockageIndisponible,
        OSError,
    ):
        return None
    if texte and texte.strip():
        cache_markdown.ecrire(cle, texte)
    return texte
