"""Plafonds de lecture du catalogue : par visiteur, et un compteur commun au serveur Next.

Toutes les requêtes arrivent de l'IP du serveur Next ; son proxy joint celle du
visiteur (`X-Bellecopie-Client`).
"""

from __future__ import annotations

from unittest import mock

from config.limitation import LectureServeur, LectureVisiteur
from django.conf import settings
from django.core.cache import cache
from django.test import TestCase


def _nombre(portee: str) -> int:
    return int(settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"][portee].split("/")[0])


class LectureCatalogueTests(TestCase):
    def setUp(self):
        cache.clear()

    def _get(self, chemin: str, visiteur: str | None = "198.51.100.1"):
        entetes = {"HTTP_X_BELLECOPIE_CLIENT": visiteur} if visiteur else {}
        return self.client.get(
            chemin,
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            REMOTE_ADDR="10.0.0.5",
            **entetes,
        )

    def _liste(self, visiteur: str | None = "198.51.100.1"):
        return self._get("/api/catalog/instantane/", visiteur)

    def test_plafond_par_visiteur(self):
        with mock.patch.object(LectureVisiteur, "get_rate", return_value="2/min"):
            self.assertEqual(self._liste().status_code, 200)
            self.assertEqual(self._liste().status_code, 200)
            bloque = self._liste()
            self.assertEqual(bloque.status_code, 429, bloque.content)
            self.assertIn("ralentie", bloque.json()["detail"])
            self.assertRegex(bloque["Retry-After"], r"^[1-9][0-9]*$")
            # Même IP, autre visiteur : son propre compteur.
            self.assertEqual(self._liste("203.0.113.8").status_code, 200)
            # Rendu serveur Next (pas d'adresse jointe) : compteur à part.
            self.assertEqual(self._liste(None).status_code, 200)

    def test_serveur_next_partage_un_plafond_plus_haut(self):
        self.assertGreater(_nombre("anon_serveur"), _nombre("anon"))
        with mock.patch.object(LectureServeur, "get_rate", return_value="2/min"):
            self.assertEqual(self._liste(None).status_code, 200)
            self.assertEqual(self._liste(None).status_code, 200)
            self.assertEqual(self._liste(None).status_code, 429)
            self.assertEqual(self._liste().status_code, 200)

    def test_vue_fonction_partage_le_plafond(self):
        sujet = "/api/catalog/epreuves/personne/sujet/markdown"
        with mock.patch.object(LectureVisiteur, "get_rate", return_value="2/min"):
            self.assertEqual(self._get(sujet).status_code, 404)
            self.assertEqual(self._liste().status_code, 200)
            bloque = self._get(sujet)
            self.assertEqual(bloque.status_code, 429, bloque.content)
            self.assertIn("ralentie", bloque.json()["detail"])
            self.assertEqual(bloque["Cache-Control"], "no-store")
            self.assertIn("Retry-After", bloque)
