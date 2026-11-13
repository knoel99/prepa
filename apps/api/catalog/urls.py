from __future__ import annotations

from django.urls import path

from .document_views import document_contenu, figure_corrige
from .prompt_vue import PromptEpreuveView
from .validation_vues import ValidationCopieView, ValidationsEpreuveView
from .views import (
    ExamContextDetailView,
    ExamContextListView,
    FacettesCatalogueView,
    VoisinesEpreuveView,
    copie_markdown,
    rapport_markdown,
    rapport_pdf,
    sujet_markdown,
    sujet_pdf,
    texte_epreuve,
)
from .vues_api import AccueilCatalogueView, VueEpreuveView

app_name = "catalog"

urlpatterns = [
    # Avant `<slug>` : « facettes » n'est pas une épreuve.
    path("epreuves/facettes/", FacettesCatalogueView.as_view(), name="epreuve-facettes"),
    path("accueil/", AccueilCatalogueView.as_view(), name="accueil"),
    path("epreuves/", ExamContextListView.as_view(), name="epreuve-list"),
    path("epreuves/<slug:slug>/", ExamContextDetailView.as_view(), name="epreuve-detail"),
    path(
        "epreuves/<slug:slug>/voisines/",
        VoisinesEpreuveView.as_view(),
        name="epreuve-voisines",
    ),
    # Compteur de vues : relayé par la route Next `/vues/<slug>`, jamais par le proxy /api.
    path("epreuves/<slug:slug>/vue/", VueEpreuveView.as_view(), name="epreuve-vue"),
    # Onglet « Prompt » : documents à joindre et prompts pour reproduire le corrigé.
    path("epreuves/<slug:slug>/prompt/", PromptEpreuveView.as_view(), name="epreuve-prompt"),
    path(
        "epreuves/<slug:slug>/validations/",
        ValidationsEpreuveView.as_view(),
        name="epreuve-validations",
    ),
    path(
        "epreuves/<slug:slug>/copies/<int:copie_id>/validation/",
        ValidationCopieView.as_view(),
        name="copie-validation",
    ),
    # Sans slash final : évite la boucle de redirection Next (retire le /) ↔ Django
    # (APPEND_SLASH le rajoute) pour une navigation navigateur via le proxy /api.
    path("epreuves/<slug:slug>/sujet", sujet_pdf, name="epreuve-sujet"),
    path("epreuves/<slug:slug>/rapport", rapport_pdf, name="epreuve-rapport"),
    path("epreuves/<slug:slug>/sujet/markdown", sujet_markdown, name="epreuve-sujet-md"),
    path("epreuves/<slug:slug>/rapport/markdown", rapport_markdown, name="epreuve-rapport-md"),
    path("epreuves/<slug:slug>/copie/markdown", copie_markdown, name="epreuve-copie-md"),
    # Corps d'une copie en base. Pas de slash final : même raison que le Markdown fichier.
    path("epreuves/<slug:slug>/texte/<str:adresse>", texte_epreuve, name="epreuve-texte"),
    # Contenu fichier (PDF stream ou redirect R2, Markdown texte/JSON). Pas de slash
    # final : même raison que sujet/rapport (proxy Next qui retire le /).
    path("documents/<path:cle>", document_contenu, name="document"),
    # Figures SVG des corrigés : slug et nom validés dans la vue (404 sinon).
    path(
        "figures/corriges/<str:slug>/<str:fichier>",
        figure_corrige,
        name="figure-corrige",
    ),
]
