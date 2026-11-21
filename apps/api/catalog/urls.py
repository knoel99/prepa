from __future__ import annotations

from django.urls import path

from .document_views import document_contenu, figure_corrige
from .prompt_vue import PromptEpreuveView
from .views import (
    AccueilCatalogueView,
    ExamContextDetailView,
    ExamContextListView,
    FacettesCatalogueView,
    InstantaneCatalogueView,
    VoisinesEpreuveView,
    rapport_markdown,
    sujet_markdown,
    texte_epreuve,
)

app_name = "catalog"

urlpatterns = [
    # Avant `<slug>` : « facettes » n'est pas une épreuve.
    path("epreuves/facettes/", FacettesCatalogueView.as_view(), name="epreuve-facettes"),
    path("accueil/", AccueilCatalogueView.as_view(), name="accueil"),
    path("instantane/", InstantaneCatalogueView.as_view(), name="instantane"),
    path("epreuves/", ExamContextListView.as_view(), name="epreuve-list"),
    path("epreuves/<slug:slug>/", ExamContextDetailView.as_view(), name="epreuve-detail"),
    path(
        "epreuves/<slug:slug>/voisines/",
        VoisinesEpreuveView.as_view(),
        name="epreuve-voisines",
    ),
    # Onglet « Prompt » : documents à joindre et prompts pour reproduire le corrigé.
    path("epreuves/<slug:slug>/prompt/", PromptEpreuveView.as_view(), name="epreuve-prompt"),
    # Sans slash final : évite la boucle de redirection Next (retire le /) ↔ Django
    # (APPEND_SLASH le rajoute) pour une navigation navigateur via le proxy /api.
    path("epreuves/<slug:slug>/sujet/markdown", sujet_markdown, name="epreuve-sujet-md"),
    path("epreuves/<slug:slug>/rapport/markdown", rapport_markdown, name="epreuve-rapport-md"),
    # Corps d'une copie en base, sans slash final (même raison).
    path("epreuves/<slug:slug>/texte/<str:adresse>", texte_epreuve, name="epreuve-texte"),
    # Fichier du store (PDF en flux ou redirection R2, Markdown, LaTeX), sans slash final.
    path("documents/<path:cle>", document_contenu, name="document"),
    # Figures SVG des corrigés : slug et nom validés dans la vue (404 sinon).
    path(
        "figures/corriges/<str:slug>/<str:fichier>",
        figure_corrige,
        name="figure-corrige",
    ),
]
