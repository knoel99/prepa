"""API du catalogue — lecture seule et publique (le catalogue est gratuit).

Aucun appel IA ici : tout est servi depuis Postgres. C'est aussi la surface indexable
par les moteurs de recherche (acquisition).

Performance : les listes/détails sont annotés (pas de N+1), les PDF sont servis avec
ETag + Cache-Control (revalidation 304), et les GET JSON publics portent un
Cache-Control court (le contenu ne change qu'à l'ingestion).
"""

from __future__ import annotations

from django.db.models import Count, Exists, OuterRef, Prefetch, Q
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import get_object_or_404
from rest_framework import generics

from .corpus_v1 import filtrer_v1, urls_officielles
from .models import Document, ExamContext, GeneratedCopy
from .serializers import ExamContextDetailSerializer, ExamContextListSerializer

# Filtres acceptés en query string sur la liste (clé publique -> champ modèle).
_FILTRES = {
    "concours": "concours__iexact",
    "filiere": "filiere__iexact",
    "matiere": "matiere__icontains",
    "annee": "annee",
}

# Durée de fraîcheur des réponses JSON publiques (le contenu ne bouge qu'à l'ingestion).
_MAX_AGE_JSON = 60


def _annoter(qs):
    """Annotations communes liste/détail : compte de copies et présence d'un corrigé."""
    publiees = Q(copies__published=True)
    return qs.annotate(
        nb_copies_annote=Count("copies", filter=publiees),
        has_corrige_annote=Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True).filter(
                avec_rapport_jury=True
            )
        ),
        has_sujet_markdown=Exists(
            Document.objects.filter(epreuve=OuterRef("pk"), type=Document.SUJET).exclude(
                contenu_markdown=""
            )
        ),
        has_rapport_markdown=Exists(
            Document.objects.filter(epreuve=OuterRef("pk"), type=Document.RAPPORT).exclude(
                contenu_markdown=""
            )
        ),
    )


class _CachePublicMixin:
    """Pose un Cache-Control public sur les GET réussis (proxy Next + navigateurs)."""

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        if request.method == "GET" and response.status_code == 200:
            response["Cache-Control"] = f"public, max-age={_MAX_AGE_JSON}"
        return response


class ExamContextListView(_CachePublicMixin, generics.ListAPIView):
    """Catalogue V1 : Maths A, X / X-ENS, filière MP.

    `?corrige=1` ne garde que les épreuves qui ont un corrigé publié.
    """

    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        qs = filtrer_v1(_annoter(ExamContext.objects.all()))
        if self.request.query_params.get("corrige") == "1":
            qs = qs.filter(has_corrige_annote=True)
        for param, lookup in _FILTRES.items():
            value = self.request.query_params.get(param)
            if value:
                qs = qs.filter(**{lookup: value})
        # Recherche plein-champ simple : matière, concours ou année.
        q = (self.request.query_params.get("q") or "").strip()
        if q:
            crit = Q(matiere__icontains=q) | Q(concours__icontains=q)
            if q.isdigit():
                crit |= Q(annee=int(q))
            qs = qs.filter(crit)
        # Le filtre sur l'annotation `has_corrige_annote` peut perdre le tri du modèle.
        return qs.order_by("-annee", "concours", "filiere", "matiere")


class ExamContextDetailView(_CachePublicMixin, generics.RetrieveAPIView):
    serializer_class = ExamContextDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        publiees = GeneratedCopy.objects.filter(published=True)
        return filtrer_v1(_annoter(ExamContext.objects.all())).prefetch_related(
            Prefetch("copies", queryset=publiees, to_attr="copies_publiees")
        )


def _url_officielle(ep: ExamContext, type_doc: str) -> str:
    """URL stockée sur l'épreuve, sinon repli manifeste."""
    stockee = ep.sujet_url if type_doc == Document.SUJET else ep.rapport_url
    if stockee:
        return stockee
    sujet_url, rapport_url = urls_officielles(ep.concours, ep.filiere, ep.matiere, ep.annee)
    return sujet_url if type_doc == Document.SUJET else rapport_url


def _rediriger_officiel(request, slug: str, type_doc: str):
    """Redirige vers le PDF officiel de la banque — le site n'héberge pas sujet/rapport."""
    ep = get_object_or_404(filtrer_v1(ExamContext.objects.all()), slug=slug)
    url = _url_officielle(ep, type_doc)
    if not url:
        raise Http404("document officiel indisponible")
    return HttpResponseRedirect(url)


def sujet_pdf(request, slug: str):
    """Redirection vers le PDF officiel du sujet (banque d'origine)."""
    return _rediriger_officiel(request, slug, Document.SUJET)


def rapport_pdf(request, slug: str):
    """Redirection vers le PDF officiel du rapport de jury."""
    return _rediriger_officiel(request, slug, Document.RAPPORT)


def sujet_markdown(request, slug: str):
    """Le sujet n'est pas rehébergé — lecture à la source officielle."""
    raise Http404("le sujet n'est pas hébergé sur ce site")


def rapport_markdown(request, slug: str):
    """Le rapport n'est pas rehébergé — lecture à la source officielle."""
    raise Http404("le rapport n'est pas hébergé sur ce site")
