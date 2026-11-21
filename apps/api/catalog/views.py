"""API du catalogue — lecture seule, réservée au serveur Next.

Les métadonnées et les copies publiées viennent de Postgres ; les fichiers du store
(disque ou R2) partent sur ``documents/<clé>`` (``document_views``). Les GET JSON
réussis portent un ``Cache-Control`` public court ; le middleware ajoute
``Vary: X-Bellecopie-Front``. Les listes sont annotées (``fiches.annoter``, pas de N+1).
"""

from __future__ import annotations

from dataclasses import asdict

from config.limitation import limiter_lecture
from django.db.models import Count, Exists, OuterRef, Q
from django.http import Http404, HttpResponse
from django.utils.cache import patch_cache_control
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .fenetre import facettes_catalogue, lire_selection, queryset_catalogue, voisines_epreuve
from .fiches import epreuve_par_slug, queryset_fiche
from .instantane import lire_instantane
from .markdown_fiche import lire_markdown
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy
from .serializers import ExamContextDetailSerializer, ExamContextListSerializer
from .texte import lire_texte, parser_adresse

# Fraîcheur des réponses publiques (le contenu ne bouge qu'à l'ingestion).
MAX_AGE_PUBLIC = 60


class _CachePublicMixin:
    """``Cache-Control`` public court sur les GET réussis (proxy Next + navigateurs)."""

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        if request.method == "GET" and response.status_code == 200:
            patch_cache_control(response, public=True, max_age=MAX_AGE_PUBLIC)
        return response


class ExamContextListView(_CachePublicMixin, generics.ListAPIView):
    """Catalogue publié, filtré en SQL (``fenetre.lire_selection``).

    Une clé répétée est une union ; ``compte=1`` ne renvoie que le nombre de lignes.
    """

    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        return queryset_catalogue(lire_selection(self.request.query_params))

    def list(self, request, *args, **kwargs):
        if request.query_params.get("compte") == "1":
            return Response({"count": self.get_queryset().count()})
        return super().list(request, *args, **kwargs)


class FacettesCatalogueView(_CachePublicMixin, APIView):
    def get(self, request):
        selection = lire_selection(request.query_params)
        return Response(asdict(facettes_catalogue(selection.concours, selection.filieres)))


class AccueilCatalogueView(_CachePublicMixin, APIView):
    """Tuiles de l'accueil : épreuves et épreuves corrigées par concours, en une requête."""

    def get(self, request):
        # Même définition que `has_corrige` des listes, sans la jointure de `annoter`.
        corrigee = Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True).filter(
                Q(nature__in=NATURES_CORRIGE) | Q(avec_rapport_jury=True)
            )
        )
        lignes = (
            ExamContext.objects.annotate(corrigee=corrigee)
            .order_by()
            .values("concours")
            .annotate(
                nb_epreuves=Count("pk"),
                nb_corrigees=Count("pk", filter=Q(corrigee=True)),
            )
            .order_by("-nb_epreuves", "concours")
        )
        # ponytail : clé vide gardée pour le front en ligne, qui exige une liste `plus_vues`
        # sinon n'affiche aucune tuile — la retirer une fois le lot front déployé.
        return Response({"concours": list(lignes), "plus_vues": []})


class InstantaneCatalogueView(_CachePublicMixin, APIView):
    """Instantané JSON de tout le catalogue (contrat dans ``catalog.instantane``)."""

    def get(self, request):
        return Response(lire_instantane())


class VoisinesEpreuveView(_CachePublicMixin, APIView):
    def get(self, request, slug: str):
        precedente, suivante = voisines_epreuve(slug)
        return Response(
            {
                "precedente": asdict(precedente) if precedente else None,
                "suivante": asdict(suivante) if suivante else None,
            }
        )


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
