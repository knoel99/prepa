"""GET /api/catalog/documents/<clé> — contenu PDF ou Markdown (local ou R2).

Ne remplace pas les routes d'épreuve : sujet/rapport restent des redirections
vers la banque, et le Markdown des copies publiées reste `GeneratedCopy.contenu`.
Seules les clés de l'arbre publié (annales, copies, programmes) sont lues.
"""

from __future__ import annotations

import logging

from config.limitation import limiter_lecture
from django.core.exceptions import ImproperlyConfigured
from django.http import FileResponse, HttpResponse, HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.views.decorators.http import require_GET

from .cles import reecrire_cle_plate
from .document_store import (
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    StockageIndisponible,
    content_type_pour,
    exiger_cle_publiee,
    get_document_store,
)

logger = logging.getLogger(__name__)

_FORMATS = {"", "json", "text", "url", "stream"}


def _json(payload: dict, status: int = 200) -> JsonResponse:
    return JsonResponse(payload, status=status, json_dumps_params={"ensure_ascii": False})


def _introuvable() -> JsonResponse:
    reponse = _json({"detail": "document introuvable"}, status=404)
    reponse["Cache-Control"] = "no-store"
    return reponse


def _erreur(status: int, detail: str) -> JsonResponse:
    return _json({"detail": detail}, status=status)


def _hors_index(reponse):
    """Le PDF n'est pas une page du catalogue.

    En R2, la réponse par défaut est une redirection vers une URL pré-signée :
    les en-têtes de l'objet ne sont pas les nôtres. `X-Robots-Tag` porte sur
    cette réponse (302 ou flux), sans changer le stockage.
    """
    reponse["X-Robots-Tag"] = "noindex"
    return reponse


def _nom_fichier(cle: str) -> str:
    nom = cle.rsplit("/", 1)[-1]
    propre = "".join(caractere for caractere in nom if caractere not in '"\r\n\\')
    return propre or "document"


def _veut_json(request, fmt: str) -> bool:
    if fmt == "json":
        return True
    if fmt:
        return False
    return "application/json" in request.META.get("HTTP_ACCEPT", "")


def _url_flux(request, cle: str) -> str:
    return request.build_absolute_uri(reverse("catalog:document", kwargs={"cle": cle}))


def _servir_pdf(request, store, cle: str, fmt: str):
    if fmt == "text":
        return _erreur(400, "format non applicable")
    if fmt in ("url", "json"):
        url = store.url_lecture(cle)
        if url is None:
            url = _url_flux(request, cle)
        reponse = _json({"cle": cle, "content_type": "application/pdf", "url": url})
        reponse["Cache-Control"] = (
            "private, no-store" if store.mode == "r2" else "public, max-age=60"
        )
        return reponse
    if fmt == "" and store.mode == "r2":
        redirection = HttpResponseRedirect(store.url_lecture(cle))
        redirection["Cache-Control"] = "private, no-store"
        return _hors_index(redirection)
    flux = store.ouvrir_binaire(cle)
    try:
        reponse = FileResponse(
            flux,
            content_type="application/pdf",
            as_attachment=False,
            filename=_nom_fichier(cle),
        )
    except Exception:
        flux.close()
        raise
    taille = getattr(flux, "taille", None)
    if taille is not None:
        reponse["Content-Length"] = str(taille)
    reponse["Cache-Control"] = "public, max-age=3600"
    return _hors_index(reponse)


def _servir_markdown(request, store, cle: str, fmt: str):
    if fmt in ("url", "stream"):
        return _erreur(400, "format non applicable")
    texte = store.lire_texte(cle)
    if _veut_json(request, fmt):
        reponse = _json({"cle": cle, "content_type": "text/markdown", "contenu": texte})
    else:
        reponse = HttpResponse(texte, content_type="text/markdown; charset=utf-8")
    reponse["Cache-Control"] = "public, max-age=60"
    return reponse


def _rediriger_cle_plate(request, store, cle: str):
    """Ancien ``annales/<slug>/sujet.pdf`` absent : vers la clé à barres, si elle existe.

    L'objet encore rangé sous l'ancienne clé continue d'être servi tel quel.
    """
    canonique = reecrire_cle_plate(cle)
    if not canonique or canonique == cle:
        return None
    if store.existe(cle) or not store.existe(canonique):
        return None
    cible = reverse("catalog:document", kwargs={"cle": canonique})
    query = request.META.get("QUERY_STRING", "")
    if query:
        cible = f"{cible}?{query}"
    redirection = HttpResponseRedirect(cible)
    redirection["Cache-Control"] = "private, no-store"
    return _hors_index(redirection)


@require_GET
@limiter_lecture
def document_contenu(request, cle: str):
    """Sert une clé de l'arbre publié. 404 unique pour clé interdite et objet absent."""
    fmt = (request.GET.get("format") or "").strip().lower()
    if fmt not in _FORMATS:
        return _erreur(400, "format inconnu")
    try:
        cle_ok = exiger_cle_publiee(cle)
        store = get_document_store()
        alias = _rediriger_cle_plate(request, store, cle_ok)
        if alias is not None:
            return alias
        if content_type_pour(cle_ok) == "application/pdf":
            return _servir_pdf(request, store, cle_ok, fmt)
        return _servir_markdown(request, store, cle_ok, fmt)
    except CleInvalide:
        return _introuvable()
    except DocumentIntrouvable:
        return _introuvable()
    except DocumentIllisible:
        return _erreur(415, "document illisible")
    except ImproperlyConfigured:
        logger.warning("stockage documents non configuré")
        return _erreur(503, "stockage non configuré")
    except StockageIndisponible as exc:
        cause = type(exc.__cause__).__name__ if exc.__cause__ else type(exc).__name__
        logger.warning("lecture document impossible (%s)", cause)
        return _erreur(502, "stockage indisponible")
