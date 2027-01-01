"""GET /api/catalog/documents/<clé> — contenu PDF, Markdown ou LaTeX (local ou R2).

Seules les clés de l'arbre publié (annales, copies, corrigés, programmes) sont lues.
Le PDF part en 302 vers une URL pré-signée (R2) ou en flux (disque), le Markdown en
``text/markdown``, la source LaTeX d'un corrigé en texte brut affiché en ligne.

GET /api/catalog/figures/corriges/<slug>/<nom>.svg — figure SVG d'un corrigé
(clé ``corriges/<slug>/figures/<nom>.svg``), même origine, en-têtes stricts.
"""

from __future__ import annotations

import logging
import re
from contextlib import closing
from pathlib import Path

from config.limitation import limiter_lecture
from django.core.exceptions import ImproperlyConfigured
from django.http import FileResponse, HttpResponse, HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.utils.cache import patch_cache_control
from django.views.decorators.http import require_safe

from bellecopie.corpus.index import RAPPORTS_MP_REATTRIBUES
from bellecopie.corpus.urls import urls_epreuve

from .cles import cle_plate_pdf, reecrire_cle_plate
from .corriges import cle_figure, nom_valide, slug_valide
from .document_store import (
    CLE_AUDIENCE,
    CLE_METRIQUES_HEBERGEMENT,
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    StockageIndisponible,
    content_type_pour,
    exiger_cle_publiee,
    get_document_store,
)

logger = logging.getLogger(__name__)

# Fraîcheur publique du Markdown (le contenu ne bouge qu'à la publication).
MAX_AGE_TEXTE = 60
# PDF et LaTeX servis depuis le disque : une heure.
MAX_AGE_FICHIER = 3600
APERCU_MAX_OCTETS = 512 * 1024


def _erreur(status: int, detail: str) -> JsonResponse:
    return JsonResponse(
        {"detail": detail}, status=status, json_dumps_params={"ensure_ascii": False}
    )


def _introuvable() -> JsonResponse:
    reponse = _erreur(404, "document introuvable")
    reponse["Cache-Control"] = "no-store"
    return reponse


def _hors_index(reponse):
    """Le PDF n'est pas une page du catalogue.

    En R2, la réponse est une redirection vers une URL pré-signée : les en-têtes
    de l'objet ne sont pas les nôtres. `X-Robots-Tag` porte sur cette réponse.
    """
    reponse["X-Robots-Tag"] = "noindex"
    return reponse


def _sans_cache(reponse):
    reponse["Cache-Control"] = "private, no-store"
    return _hors_index(reponse)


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


def _servir_pdf(store, cle: str):
    if store.mode == "r2":
        return _sans_cache(HttpResponseRedirect(store.url_lecture(cle)))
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
    patch_cache_control(reponse, public=True, max_age=MAX_AGE_FICHIER)
    return _hors_index(reponse)


def _servir_latex(store, cle: str):
    """Source LaTeX d'un corrigé : texte brut UTF-8, affiché dans l'onglet (inline)."""
    reponse = HttpResponse(store.lire_texte(cle), content_type="text/plain; charset=utf-8")
    reponse["Content-Disposition"] = f'inline; filename="{_nom_fichier(cle)}"'
    reponse["X-Content-Type-Options"] = "nosniff"
    patch_cache_control(reponse, public=True, max_age=MAX_AGE_FICHIER)
    return _hors_index(reponse)


def _servir_markdown(store, cle: str):
    reponse = HttpResponse(store.lire_texte(cle), content_type="text/markdown; charset=utf-8")
    patch_cache_control(reponse, public=True, max_age=MAX_AGE_TEXTE)
    return reponse


def _servir_apercu(store, cle: str):
    with closing(store.ouvrir_binaire(cle)) as flux:
        contenu = flux.read(APERCU_MAX_OCTETS + 1)
    if len(contenu) > APERCU_MAX_OCTETS:
        return _erreur(413, "aperçu trop lourd")
    if contenu[:4] != b"RIFF" or contenu[8:12] != b"WEBP":
        return _erreur(415, "aperçu illisible")
    reponse = HttpResponse(contenu, content_type="image/webp")
    reponse["X-Content-Type-Options"] = "nosniff"
    patch_cache_control(reponse, public=True, max_age=MAX_AGE_FICHIER)
    return _hors_index(reponse)


def _servir(store, cle: str):
    type_contenu = content_type_pour(cle)
    if type_contenu == "application/pdf":
        return _servir_pdf(store, cle)
    if type_contenu.startswith("text/x-tex"):
        return _servir_latex(store, cle)
    if type_contenu == "image/webp":
        return _servir_apercu(store, cle)
    return _servir_markdown(store, cle)


def _alias_annale(store, cle: str):
    """Annale absente : redirection vers l'adresse équivalente, plate ou hiérarchique.

    Appelée seulement quand la clé demandée manque, ce qui empêche une boucle entre
    les deux formes. Le repli hiérarchique vers plat est limité aux PDF de sujet et de
    rapport.
    """
    equivalente = reecrire_cle_plate(cle) or cle_plate_pdf(cle)
    if not equivalente or equivalente == cle or not store.existe(equivalente):
        return None
    return _sans_cache(
        HttpResponseRedirect(reverse("catalog:document", kwargs={"cle": equivalente}))
    )


@require_safe
@limiter_lecture
def document_contenu(request, cle: str):
    """Sert une clé de l'arbre publié. 404 unique pour clé interdite et objet absent.

    Le cas courant ne fait qu'une lecture du store ; l'équivalent plat ou hiérarchique
    n'est cherché que si la clé demandée manque.
    """
    try:
        cle_ok = exiger_cle_publiee(cle)
        # Même un ancien favori (clé plate ou hiérarchique) doit ouvrir le bon jury.
        hierarchique = reecrire_cle_plate(cle_ok) or cle_ok
        morceaux = hierarchique.split("/")
        if len(morceaux) == 6 and morceaux[0] == "annales":
            _, concours, filiere, matiere, annee, fichier = morceaux
            identifiant = "_".join(morceaux[1:5])
            if identifiant in RAPPORTS_MP_REATTRIBUES and fichier.startswith("rapport."):
                _, rapport = urls_epreuve(concours, filiere, matiere, int(annee))
                if fichier == "rapport.pdf" and rapport:
                    return _sans_cache(HttpResponseRedirect(rapport))
                return _introuvable()
        store = get_document_store()
        try:
            return _servir(store, cle_ok)
        except DocumentIntrouvable:
            alias = _alias_annale(store, cle_ok)
            if alias is None:
                raise
            return alias
    except (CleInvalide, DocumentIntrouvable):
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


# --- Statistiques d'audience ----------------------------------------------------------


@require_safe
@limiter_lecture
def audience(request):
    """GET /api/catalog/audience/ — tables de la page Statistiques (docs/AUDIENCE.md).

    Agrégats quotidiens sans IP ni navigateur, tirés des journaux Render par le workflow
    nocturne ``audience.yml`` et déposés sous ``audience/tableau.json``.
    """
    try:
        contenu = get_document_store().lire_texte(CLE_AUDIENCE)
    except DocumentIntrouvable:
        return _introuvable()
    except ImproperlyConfigured:
        logger.warning("stockage documents non configuré")
        return _erreur(503, "stockage non configuré")
    except (StockageIndisponible, DocumentIllisible) as exc:
        logger.warning("lecture audience impossible (%s)", type(exc).__name__)
        return _erreur(502, "stockage indisponible")
    reponse = HttpResponse(contenu, content_type="application/json")
    reponse["Cache-Control"] = "public, max-age=600"
    return reponse


@require_safe
@limiter_lecture
def hebergement(request):
    """GET /api/catalog/hebergement/ — séries temporelles Render (docs/AUDIENCE.md).

    Mesures matérielles (CPU, RAM, RSS, disque, connexions, HTTP, latence) collectées
    toutes les heures par ``metriques-render.yml`` et déposées sous ``audience/metriques.json``.
    """
    try:
        contenu = get_document_store().lire_texte(CLE_METRIQUES_HEBERGEMENT)
    except DocumentIntrouvable:
        return _introuvable()
    except ImproperlyConfigured:
        logger.warning("stockage documents non configuré")
        return _erreur(503, "stockage non configuré")
    except (StockageIndisponible, DocumentIllisible) as exc:
        logger.warning("lecture métriques hébergement impossible (%s)", type(exc).__name__)
        return _erreur(502, "stockage indisponible")
    reponse = HttpResponse(contenu, content_type="application/json")
    reponse["Cache-Control"] = "public, max-age=300"
    reponse["X-Content-Type-Options"] = "nosniff"
    return _hors_index(reponse)
