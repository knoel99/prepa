from __future__ import annotations

from django.urls import path

from .document_views import audience, document_contenu, figure_corrige, hebergement
from .prompt_vue import PromptEpreuveView
from .views import (
    ExamContextDetailView,
    InstantaneCatalogueView,
    rapport_markdown,
    sujet_markdown,
    texte_epreuve,
)

app_name = "catalog"

urlpatterns = [
    # Tout le catalogue en un JSON : seule source des listes du front.
    path("instantane/", InstantaneCatalogueView.as_view(), name="instantane"),
    path("epreuves/<slug:slug>/", ExamContextDetailView.as_view(), name="epreuve-detail"),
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
    # Statistiques d'audience (page /statistiques du front).
    path("audience/", audience, name="audience"),
    # Séries temporelles matérielles Render (page /statistiques du front).
    path("hebergement/", hebergement, name="hebergement"),
    # Figures SVG des corrigés : slug et nom validés dans la vue (404 sinon).
    path(
        "figures/corriges/<str:slug>/<str:fichier>",
        figure_corrige,
        name="figure-corrige",
    ),
]
