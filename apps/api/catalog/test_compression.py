from __future__ import annotations

import gzip
import json

from django.http import HttpResponse, JsonResponse
from django.test import SimpleTestCase, override_settings
from django.urls import path


def vue_json(request):
    return JsonResponse({"texte": "a" * 800})


def vue_courte(request):
    return JsonResponse({"ok": True})


def vue_texte(request):
    return HttpResponse("b" * 800, content_type="text/plain; charset=utf-8")


urlpatterns = [
    path("volume-json/", vue_json),
    path("volume-court/", vue_courte),
    path("volume-texte/", vue_texte),
]


@override_settings(ROOT_URLCONF="catalog.test_compression")
class CompressionJsonTests(SimpleTestCase):
    def test_json_gzip_quand_le_client_accepte(self):
        reponse = self.client.get("/volume-json/", HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse.headers["Content-Encoding"], "gzip")
        corps = gzip.decompress(reponse.content)
        self.assertEqual(json.loads(corps)["texte"], "a" * 800)

    def test_json_court_reste_brut_meme_si_gzip_est_accepte(self):
        reponse = self.client.get("/volume-court/", HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(reponse.status_code, 200)
        self.assertNotIn("Content-Encoding", reponse.headers)
        self.assertEqual(reponse.json(), {"ok": True})

    def test_json_brut_sans_gzip(self):
        reponse = self.client.get("/volume-json/", HTTP_ACCEPT_ENCODING="identity")
        self.assertEqual(reponse.status_code, 200)
        self.assertNotIn("Content-Encoding", reponse.headers)
        self.assertEqual(reponse.json()["texte"], "a" * 800)

    def test_le_texte_n_est_pas_compresse(self):
        reponse = self.client.get("/volume-texte/", HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(reponse.status_code, 200)
        self.assertNotIn("Content-Encoding", reponse.headers)
        self.assertEqual(reponse.content, b"b" * 800)
