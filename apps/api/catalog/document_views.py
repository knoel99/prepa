"""GET /api/catalog/documents/<clé> — contenu PDF, Markdown ou LaTeX (local ou R2).

Ne remplace pas les routes d'épreuve. `sujet` et `rapport` redirigent vers la
banque. Le Markdown du chemin stocké est servi par `…/markdown`. Le Markdown
des copies publiées reste `GeneratedCopy.contenu`.
Seules les clés de l'arbre publié (annales, copies, corrigés, programmes) sont lues.
Les exports d'un corrigé (``corriges/<slug>/{brut,guide}.{pdf,tex}``) suivent le même
chemin : le PDF comme les autres PDF, la source LaTeX en texte brut affiché en ligne.

GET /api/catalog/figures/corriges/<slug>/<nom>.svg — figure SVG d'un corrigé
(clé ``corriges/<slug>/figures/<nom>.svg``), même origine, en-têtes stricts.
"""

from __future__ import annotations

import logging
import re
from pathlib import Path

from config.limitation import limiter_lecture
from django.core.exceptions import ImproperlyConfigured
from django.http import FileResponse, HttpResponse, HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.utils.cache import patch_vary_headers
from django.views.decorators.http import require_GET, require_safe

from .cles import cle_plate_pdf, reecrire_cle_plate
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


_EXPORT_CORRIGE = re.compile(r"corriges/([^/]+)/(brut|guide)\.(pdf|tex)\Z")


def _nom_fichier(cle: str) -> str:
    # `corriges/<slug>/brut.pdf` s'enregistre sous `corrige-brut_<slug>.pdf`.
    export = _EXPORT_CORRIGE.match(cle)
    nom = (
        f"corrige-{export.group(2)}_{export.group(1)}.{export.group(3)}"
        if export
        else cle.rsplit("/", 1)[-1]
    )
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
    # JSON ou texte selon Accept : un cache partagé ne doit pas servir l'un pour l'autre.
    patch_vary_headers(reponse, ["Accept"])
    return reponse


def _servir_latex(request, store, cle: str, fmt: str):
    """Source LaTeX d'un corrigé : texte brut UTF-8, affiché dans l'onglet (inline)."""
    if fmt in ("url", "stream"):
        return _erreur(400, "format non applicable")
    texte = store.lire_texte(cle)
    if _veut_json(request, fmt):
        reponse = _json({"cle": cle, "content_type": "text/x-tex", "contenu": texte})
    else:
        reponse = HttpResponse(texte, content_type="text/plain; charset=utf-8")
        reponse["Content-Disposition"] = f'inline; filename="{_nom_fichier(cle)}"'
        reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Cache-Control"] = "public, max-age=3600"
    patch_vary_headers(reponse, ["Accept"])
    return _hors_index(reponse)


def _rediriger_cle_annale(request, store, cle: str):
    """Annale absente : vers l'adresse équivalente existante, plate ou hiérarchique.

    La clé demandée prime toujours, ce qui empêche une boucle entre les deux formes.
    Le repli hiérarchique vers plat est limité aux PDF de sujet et de rapport.
    """
    equivalente = reecrire_cle_plate(cle) or cle_plate_pdf(cle)
    if not equivalente or equivalente == cle:
        return None
    if store.existe(cle) or not store.existe(equivalente):
        return None
    cible = reverse("catalog:document", kwargs={"cle": equivalente})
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
        alias = _rediriger_cle_annale(request, store, cle_ok)
        if alias is not None:
            return alias
        type_contenu = content_type_pour(cle_ok)
        if type_contenu == "application/pdf":
            return _servir_pdf(request, store, cle_ok, fmt)
        if type_contenu.startswith("text/x-tex"):
            return _servir_latex(request, store, cle_ok, fmt)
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


# --- Figures des corrigés -------------------------------------------------------------

# Un SVG ouvert directement dans un onglet ne doit rien exécuter ni charger.
CSP_FIGURE = "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:"
# Une journée en cache partagé, une semaine de service périmé pendant la revalidation.
CACHE_FIGURE = "public, max-age=86400, stale-while-revalidate=604800"
# Plafond de lecture : le contrôle de forme alerte dès 400 Ko.
FIGURE_MAX_OCTETS = 2 * 1024 * 1024
_DEMO_FIGURES = Path(__file__).resolve().parent / "fixtures" / "demo" / "figures"


def _lire_figure(store, slug: str, nom: str) -> bytes:
    from .corriges import cle_figure

    try:
        flux = store.ouvrir_binaire(cle_figure(slug, nom))
    except DocumentIntrouvable:
        # Démo versionnée (seed_demo, `make dev`) : servie sans passer par le store.
        demo = _DEMO_FIGURES / slug / f"{nom}.svg"
        if slug.startswith("demo_") and demo.is_file() and not demo.is_symlink():
            return demo.read_bytes()[: FIGURE_MAX_OCTETS + 1]
        raise
    try:
        return flux.read(FIGURE_MAX_OCTETS + 1)
    finally:
        flux.close()


def _figure_introuvable() -> HttpResponse:
    reponse = HttpResponse(
        "figure introuvable", status=404, content_type="text/plain; charset=utf-8"
    )
    reponse["Cache-Control"] = "no-store"
    reponse["X-Content-Type-Options"] = "nosniff"
    return reponse


@require_safe
@limiter_lecture
def figure_corrige(request, slug: str, fichier: str):
    """GET /api/catalog/figures/corriges/<slug>/<nom>.svg — SVG d'un corrigé publié.

    Slug et nom validés par regex stricte (``catalog.corriges``) : tout autre chemin
    répond 404 sans ouvrir le stockage. Lit la clé ``corriges/<slug>/figures/<nom>.svg``
    du store (disque local ou R2) et la renvoie telle quelle, même origine que le site.
    """
    from .corriges import nom_valide, slug_valide

    nom = fichier[: -len(".svg")] if fichier.endswith(".svg") else ""
    if not slug_valide(slug) or not nom_valide(nom):
        return _figure_introuvable()
    try:
        contenu = _lire_figure(get_document_store(), slug, nom)
    except (CleInvalide, DocumentIntrouvable):
        return _figure_introuvable()
    except ImproperlyConfigured:
        logger.warning("stockage documents non configuré")
        return _erreur(503, "stockage non configuré")
    except StockageIndisponible as exc:
        cause = type(exc.__cause__).__name__ if exc.__cause__ else type(exc).__name__
        logger.warning("lecture figure impossible (%s)", cause)
        return _erreur(502, "stockage indisponible")
    if len(contenu) > FIGURE_MAX_OCTETS:
        logger.warning("figure trop lourde : %s/%s", slug, nom)
        return _erreur(413, "figure trop lourde")
    reponse = HttpResponse(contenu, content_type="image/svg+xml")
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = CSP_FIGURE
    reponse["Cache-Control"] = CACHE_FIGURE
    reponse["Content-Length"] = str(len(contenu))
    return _hors_index(reponse)
