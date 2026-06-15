from __future__ import annotations

from django.urls import path

from .views import EpreuveDetailView, EpreuveListView

app_name = "catalogue"

urlpatterns = [
    path("epreuves/", EpreuveListView.as_view(), name="epreuve-list"),
    path("epreuves/<slug:slug>/", EpreuveDetailView.as_view(), name="epreuve-detail"),
]
