from __future__ import annotations

from django.urls import path

from .views import ExamContextDetailView, ExamContextListView

app_name = "catalogue"

urlpatterns = [
    path("epreuves/", ExamContextListView.as_view(), name="epreuve-list"),
    path("epreuves/<slug:slug>/", ExamContextDetailView.as_view(), name="epreuve-detail"),
]
