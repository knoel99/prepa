"""Routes montées sous /api/catalog/depots/ (secret du front exigé)."""

from __future__ import annotations

from django.urls import path

from .views import DepotsView, DepotView

app_name = "depots"

urlpatterns = [
    path("", DepotsView.as_view(), name="liste"),
    path("<int:pk>/", DepotView.as_view(), name="detail"),
]
