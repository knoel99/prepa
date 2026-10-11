"""Routes montées sous /api/catalog/ia/ (secret du front exigé)."""

from __future__ import annotations

from django.urls import path

from .vues import AideView, DisponibiliteView

app_name = "ia_gratuite"

urlpatterns = [
    path("disponibilite/", DisponibiliteView.as_view(), name="disponibilite"),
    path("aide/", AideView.as_view(), name="aide"),
]
