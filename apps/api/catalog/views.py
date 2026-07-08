"""API du catalogue — lecture seule et publique (le catalogue est gratuit).

Aucun appel IA ici : tout est servi depuis Postgres. C'est aussi la surface indexable
par les moteurs de recherche (acquisition).
"""

from __future__ import annotations

from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from rest_framework import generics

from .models import ExamContext
from .serializers import ExamContextDetailSerializer, ExamContextListSerializer

# Filtres acceptés en query string sur la liste (clé publique -> champ modèle).
_FILTRES = {
    "concours": "concours__iexact",
    "filiere": "filiere__iexact",
    "matiere": "matiere__icontains",
    "annee": "annee",
}


class ExamContextListView(generics.ListAPIView):
    serializer_class = ExamContextListSerializer

    def get_queryset(self):
        qs = ExamContext.objects.all()
        for param, lookup in _FILTRES.items():
            value = self.request.query_params.get(param)
            if value:
                qs = qs.filter(**{lookup: value})
        return qs


class ExamContextDetailView(generics.RetrieveAPIView):
    queryset = ExamContext.objects.all()
    serializer_class = ExamContextDetailSerializer
    lookup_field = "slug"


def _servir_pdf(slug: str, attribut: str, libelle: str):
    """Sert un PDF du corpus (sujet ou rapport) affiché en ligne.

    Le chemin est résolu par l'index du moteur à partir de matière+année stockées en
    base — jamais depuis l'entrée utilisateur — donc pas de traversée de répertoire.
    """
    ep = get_object_or_404(ExamContext, slug=slug)
    from prepa.corpus.index import chemins_epreuve

    try:
        chemins = chemins_epreuve(ep.matiere, ep.annee)
    except ValueError:
        raise Http404("matière hors index du corpus") from None
    pdf = getattr(chemins, attribut)
    if not pdf.exists():
        raise Http404(f"{libelle} indisponible")
    return FileResponse(
        pdf.open("rb"),
        content_type="application/pdf",
        filename=f"{slug}_{libelle}.pdf",
    )


def sujet_pdf(request, slug: str):
    """PDF du sujet de l'épreuve, en ligne (visionneuse du navigateur)."""
    return _servir_pdf(slug, "sujet", "sujet")


def rapport_pdf(request, slug: str):
    """PDF du rapport de jury de l'épreuve, en ligne."""
    return _servir_pdf(slug, "rapport", "rapport")
