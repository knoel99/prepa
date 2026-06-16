from __future__ import annotations

from django.urls import path

from .views import ConversationDetailView, ConversationListCreateView, envoyer_message

app_name = "tutor"

urlpatterns = [
    path("conversations/", ConversationListCreateView.as_view(), name="conversation-list"),
    path("conversations/<int:pk>/", ConversationDetailView.as_view(), name="conversation-detail"),
    path("conversations/<int:pk>/messages/", envoyer_message, name="message-envoyer"),
]
