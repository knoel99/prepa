"""API du catalogue — lecture seule, réservée au serveur Next.

Les métadonnées et les copies publiées viennent de Postgres ; les fichiers du store
(disque ou R2) partent sur ``documents/<clé>`` (``document_views``). Les GET JSON
réussis portent un ``Cache-Control`` public court ; le middleware ajoute
``Vary: X-Bellecopie-Front``. Les listes du front viennent toutes de l'instantané
(``instantane/``) ; la fiche est annotée (``fiches.annoter``, pas de N+1).
"""

from __future__ import annotations

from config.limitation import limiter_lecture
from django.http import Http404, HttpResponse, HttpResponseNotModified
from django.utils.cache import patch_cache_control
from rest_framework import generics
from rest_framework.views import APIView

from bellecopie.corpus.index import RAPPORTS_MP_REATTRIBUES

from .fiches import epreuve_par_slug, queryset_fiche
from .instantane import etag_correspond, lire_instantane, serialiser_instantane
from .markdown_fiche import lire_markdown
from .models import ExamContext
from .serializers import ExamContextDetailSerializer
from .texte import lire_texte, parser_adresse

# Fraîcheur des réponses publiques (le contenu ne bouge qu'à l'ingestion).
MAX_AGE_PUBLIC = 60


class _CachePublicMixin:
    """``Cache-Control`` public court sur les GET réussis (proxy front + navigateurs)."""

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        if request.method == "GET" and response.status_code in (200, 304):
            patch_cache_control(response, public=True, max_age=MAX_AGE_PUBLIC)
        return response


class InstantaneCatalogueView(_CachePublicMixin, APIView):
    """Instantané JSON de tout le catalogue (contrat dans ``catalog.instantane``)."""

    def get(self, request):
        corps, etag = serialiser_instantane(lire_instantane())
        if etag_correspond(request.headers.get("If-None-Match", ""), etag):
            reponse = HttpResponseNotModified()
            reponse["ETag"] = etag
            return reponse
        reponse = HttpResponse(corps, content_type="application/json")
        reponse["ETag"] = etag
        return reponse


class ExamContextDetailView(_CachePublicMixin, generics.RetrieveAPIView):
    serializer_class = ExamContextDetailSerializer

    def get_object(self):
        epreuve = epreuve_par_slug(queryset_fiche(), self.kwargs["slug"])
        if epreuve is None:
            raise Http404
        return epreuve


def _texte(corps: str) -> HttpResponse:
    reponse = HttpResponse(corps, content_type="text/markdown; charset=utf-8")
    patch_cache_control(reponse, public=True, max_age=MAX_AGE_PUBLIC)
    return reponse


def _markdown_stocke(slug: str, champ: str) -> HttpResponse:
    ep = epreuve_par_slug(ExamContext.objects.all(), slug)
    if ep is None:
        raise Http404
    if champ == "chemin_rapport_md" and ep.slug in RAPPORTS_MP_REATTRIBUES:
        raise Http404
    texte = lire_markdown(getattr(ep, champ) or "")
    if not texte:
        raise Http404
    return _texte(texte)


@limiter_lecture
def sujet_markdown(request, slug: str):
    return _markdown_stocke(slug, "chemin_sujet_md")


@limiter_lecture
def rapport_markdown(request, slug: str):
    return _markdown_stocke(slug, "chemin_rapport_md")


@limiter_lecture
def texte_epreuve(request, slug: str, adresse: str) -> HttpResponse:
    """Corps d'une copie publiée. ``brut``, ``guide`` ou ``copie-<id>``."""
    return _texte(lire_texte(slug, parser_adresse(adresse)))
