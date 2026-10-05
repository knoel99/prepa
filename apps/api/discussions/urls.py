"""Routes montées sous /api/catalog/discussions/ (secret du front exigé).

Pas de slash final sur les routes de contenu du catalogue, mais celles-ci sont
des routes JSON appelées par le serveur Next, comme `epreuves/<slug>/` : on
garde le slash final.
"""

from __future__ import annotations

from django.urls import path

from .views import (
    CompteursView,
    FilsEpreuveView,
    FilView,
    MessagesFilView,
    MessagesSignalesView,
    MessageView,
    ModificationsEpreuveView,
    RedactionIaContenuView,
    RedactionIaMessagesView,
    RedactionsIaEpreuveView,
)

app_name = "discussions"

urlpatterns = [
    path("compteurs/", CompteursView.as_view(), name="compteurs"),
    path("epreuves/<slug:slug>/", FilsEpreuveView.as_view(), name="fils-epreuve"),
    path(
        "epreuves/<slug:slug>/modifications/",
        ModificationsEpreuveView.as_view(),
        name="modifications-epreuve",
    ),
    path(
        "epreuves/<slug:slug>/redactions-ia/",
        RedactionsIaEpreuveView.as_view(),
        name="redactions-ia-epreuve",
    ),
    path(
        "epreuves/<slug:slug>/redactions-ia/<int:pk>/messages/",
        RedactionIaMessagesView.as_view(),
        name="redaction-ia-messages",
    ),
    path(
        "epreuves/<slug:slug>/redactions-ia/<int:pk>/contenu/",
        RedactionIaContenuView.as_view(),
        name="redaction-ia-contenu",
    ),
    path("fils/<int:pk>/", FilView.as_view(), name="fil"),
    path("fils/<int:pk>/messages/", MessagesFilView.as_view(), name="fil-messages"),
    path("messages/signales/", MessagesSignalesView.as_view(), name="messages-signales"),
    path("messages/<int:pk>/", MessageView.as_view(), name="message"),
]
