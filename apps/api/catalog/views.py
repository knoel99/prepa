"""API du catalogue — lecture seule et publique (le catalogue est gratuit).

Aucun appel IA ici : tout est servi depuis Postgres. C'est aussi la surface indexable
par les moteurs de recherche (acquisition).

Performance : les listes/détails sont annotés (pas de N+1), les PDF sont servis avec
ETag + Cache-Control (revalidation 304), et les GET JSON publics portent un
Cache-Control court (le contenu ne change qu'à l'ingestion).
"""

from __future__ import annotations

from django.db.models import Count, Exists, OuterRef, Prefetch, Q
from django.http import FileResponse, Http404, HttpResponse, HttpResponseNotModified
from django.shortcuts import get_object_or_404
from rest_framework import generics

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
_MAX_AGE_PDF = 86_400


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
    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        qs = _annoter(ExamContext.objects.all())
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
        return qs


class ExamContextDetailView(_CachePublicMixin, generics.RetrieveAPIView):
    serializer_class = ExamContextDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        publiees = GeneratedCopy.objects.filter(published=True)
        return _annoter(ExamContext.objects.all()).prefetch_related(
            Prefetch("copies", queryset=publiees, to_attr="copies_publiees")
        )


def _servir_pdf(request, slug: str, type_doc: str, libelle: str):
    """Sert le PDF d'une épreuve : depuis la base d'abord, sinon repli filesystem.

    Réponse avec ETag (sha256) + Cache-Control ; renvoie 304 si l'ETag du client
    correspond — le PDF n'est alors même pas lu depuis la base.
    """
    ep = get_object_or_404(ExamContext, slug=slug)

    doc = (
        Document.objects.filter(epreuve=ep, type=type_doc)
        .exclude(fichier_pdf__isnull=True)
        .only("id", "sha256", "taille")
        .first()
    )
    if doc is not None:
        etag = f'"{doc.sha256}"' if doc.sha256 else None
        if etag and request.headers.get("If-None-Match") == etag:
            reponse = HttpResponseNotModified()
        else:
            contenu = Document.objects.values_list("fichier_pdf", flat=True).get(pk=doc.pk)
            reponse = HttpResponse(bytes(contenu), content_type="application/pdf")
            reponse["Content-Disposition"] = f'inline; filename="{slug}_{libelle}.pdf"'
        if etag:
            reponse["ETag"] = etag
        reponse["Cache-Control"] = f"public, max-age={_MAX_AGE_PDF}"
        return reponse

    # Repli filesystem (dev local avec corpus sur disque) — résolu par l'index du moteur
    # à partir de matière+année stockées en base, jamais depuis l'entrée utilisateur.
    from bellecopie.corpus.index import chemins_epreuve

    try:
        chemins = chemins_epreuve(ep.matiere, ep.annee)
    except ValueError:
        raise Http404("matière hors index du corpus") from None
    pdf = getattr(chemins, "sujet" if type_doc == Document.SUJET else "rapport")
    if not pdf.exists():
        raise Http404(f"{libelle} indisponible")
    return FileResponse(
        pdf.open("rb"),
        content_type="application/pdf",
        filename=f"{slug}_{libelle}.pdf",
    )


def sujet_pdf(request, slug: str):
    """PDF du sujet de l'épreuve, en ligne (visionneuse du navigateur)."""
    return _servir_pdf(request, slug, Document.SUJET, "sujet")


def rapport_pdf(request, slug: str):
    """PDF du rapport de jury de l'épreuve, en ligne."""
    return _servir_pdf(request, slug, Document.RAPPORT, "rapport")


def _servir_markdown(request, slug: str, type_doc: str):
    """Source Markdown/LaTeX d'un document, pour la lecture dans la page et la copie."""
    from django.http import JsonResponse

    ep = get_object_or_404(ExamContext, slug=slug)
    doc = (
        Document.objects.filter(epreuve=ep, type=type_doc)
        .exclude(contenu_markdown="")
        .defer("fichier_pdf")
        .first()
    )
    if doc is None:
        raise Http404("version Markdown indisponible")
    reponse = JsonResponse({"nom": doc.nom, "type": doc.type, "contenu": doc.contenu_markdown})
    reponse["Cache-Control"] = f"public, max-age={_MAX_AGE_JSON}"
    return reponse


def sujet_markdown(request, slug: str):
    """Markdown du sujet (rendu LaTeX dans la page + copie presse-papiers)."""
    return _servir_markdown(request, slug, Document.SUJET)


def rapport_markdown(request, slug: str):
    """Markdown du rapport de jury."""
    return _servir_markdown(request, slug, Document.RAPPORT)
