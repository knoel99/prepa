"""API du catalogue — lecture seule et publique (le catalogue est gratuit).

Aucun appel IA ici : tout est servi depuis Postgres. C'est aussi la surface indexable
par les moteurs de recherche (acquisition).
"""

from __future__ import annotations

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
