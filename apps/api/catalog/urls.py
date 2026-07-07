from __future__ import annotations

from django.urls import path

from .views import ExamContextDetailView, ExamContextListView, rapport_pdf, sujet_pdf

app_name = "catalog"

urlpatterns = [
    path("epreuves/", ExamContextListView.as_view(), name="epreuve-list"),
    path("epreuves/<slug:slug>/", ExamContextDetailView.as_view(), name="epreuve-detail"),
    # Sans slash final : évite la boucle de redirection Next (retire le /) ↔ Django
    # (APPEND_SLASH le rajoute) pour une navigation navigateur via le proxy /api.
    path("epreuves/<slug:slug>/sujet", sujet_pdf, name="epreuve-sujet"),
    path("epreuves/<slug:slug>/rapport", rapport_pdf, name="epreuve-rapport"),
]
