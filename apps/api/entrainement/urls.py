"""Routes montées sous /api/catalog/entrainement/ (secret du front exigé)."""

from __future__ import annotations

from django.urls import path

from .views import SujetDetailView, SujetsView

app_name = "entrainement"

urlpatterns = [
    path("sujets/", SujetsView.as_view(), name="sujets"),
    path("sujets/<slug:slug>/", SujetDetailView.as_view(), name="sujet"),
]
