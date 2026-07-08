"""Tests du tuteur : conversations (auth) et endpoint SSE (débit, persistance, garde-fous).

Le provider Claude est remplacé par un faux générateur — aucun appel réseau.
Lancer depuis `apps/api/` : `python manage.py test tutor`
"""

from __future__ import annotations

import json
from unittest.mock import patch

from billing import services
from catalog.models import ExamContext
from django.contrib.auth.models import User
from django.test import TestCase

from .models import Conversation, Message


class FauxProvider:
    """Imite `AnthropicProvider` : diffuse deux morceaux de texte, sans réseau ni clé."""

    def __init__(self, *args, **kwargs):
        pass

    def stream_chat(self, historique, system="", effort="medium"):
        yield "Commençons par "
        yield "la définition."


def _msg_url(conv):
    return f"/api/tutor/conversations/{conv.pk}/messages/"


class ConversationApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ines", password="x")
        services.provisionner(self.user)
        self.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )

    def test_creation_exige_authentification(self):
        self.assertEqual(self.client.post("/api/tutor/conversations/").status_code, 403)

    def test_creation_avec_epreuve(self):
        self.client.force_login(self.user)
        r = self.client.post(
            "/api/tutor/conversations/",
            {
                "titre": "Réduction",
                "epreuve": self.ep.slug,
            },
        )
        self.assertEqual(r.status_code, 201)
        conv = Conversation.objects.get()
        self.assertEqual(conv.user, self.user)
        self.assertEqual(conv.epreuve, self.ep)


class MessageSseTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("yann", password="x")
        services.provisionner(self.user)
        self.conv = Conversation.objects.create(user=self.user, titre="Q1")

    def test_non_connecte_401(self):
        r = self.client.post(
            _msg_url(self.conv),
            data=json.dumps({"contenu": "salut"}),
            content_type="application/json",
        )
        self.assertEqual(r.status_code, 401)

    def test_conversation_tierce_404(self):
        autre = User.objects.create_user("zoe", password="x")
        services.provisionner(autre)
        self.client.force_login(autre)
        r = self.client.post(
            _msg_url(self.conv),
            data=json.dumps({"contenu": "salut"}),
            content_type="application/json",
        )
        self.assertEqual(r.status_code, 404)

    @patch("tutor.views.AnthropicProvider", FauxProvider)
    def test_jetons_insuffisants_402(self):
        services.consommer(self.user, 20, motif="vidage")  # solde → 0
        self.client.force_login(self.user)
        r = self.client.post(
            _msg_url(self.conv),
            data=json.dumps({"contenu": "salut"}),
            content_type="application/json",
        )
        self.assertEqual(r.status_code, 402)

    @patch("tutor.views.AnthropicProvider", FauxProvider)
    def test_flux_sse_persiste_et_debite(self):
        self.client.force_login(self.user)
        r = self.client.post(
            _msg_url(self.conv),
            data=json.dumps({"contenu": "Explique Q1"}),
            content_type="application/json",
        )
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "text/event-stream")
        corps = b"".join(
            r.streaming_content
        ).decode()  # consomme le flux (déclenche la persistance)
        self.assertIn("définition", corps)
        # Un message élève + une réponse tuteur persistés.
        self.assertEqual(self.conv.messages.filter(role=Message.ELEVE).count(), 1)
        tuteur = self.conv.messages.get(role=Message.TUTEUR)
        self.assertEqual(tuteur.contenu, "Commençons par la définition.")
        self.assertEqual(tuteur.jetons, 1)
        # 1 jeton débité (20 → 19).
        self.user.portefeuille.refresh_from_db()
        self.assertEqual(self.user.portefeuille.solde, 19)

    @patch("tutor.views.AnthropicProvider", FauxProvider)
    def test_message_vide_400(self):
        self.client.force_login(self.user)
        r = self.client.post(
            _msg_url(self.conv), data=json.dumps({"contenu": "  "}), content_type="application/json"
        )
        self.assertEqual(r.status_code, 400)
