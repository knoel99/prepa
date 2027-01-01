"""Route des statistiques d'audience (`audience/tableau.json` du store)."""

from __future__ import annotations

import tempfile
from pathlib import Path

from django.test import TestCase, override_settings

from catalog.client_front import AvecFront
from catalog.document_store import CleInvalide, exiger_cle_publiee


class RouteAudienceTests(AvecFront, TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.racine = Path(tmp.name)
        reglages = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=self.racine)
        reglages.enable()
        self.addCleanup(reglages.disable)

    def test_sert_le_tableau(self):
        (self.racine / "audience").mkdir()
        (self.racine / "audience" / "tableau.json").write_text('{"jours": []}')
        r = self.client.get("/api/catalog/audience/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"jours": []})
        self.assertIn("max-age=600", r["Cache-Control"])

    def test_404_sans_tableau(self):
        self.assertEqual(self.client.get("/api/catalog/audience/").status_code, 404)

    def test_pas_servi_par_la_route_documents(self):
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee("audience/tableau.json")
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee("audience/metriques.json")
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee("audience/autre.json")

    def test_sert_les_metriques_hebergement(self):
        (self.racine / "audience").mkdir()
        (self.racine / "audience" / "metriques.json").write_text('{"version": 1, "services": {}}')
        r = self.client.get("/api/catalog/hebergement/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"version": 1, "services": {}})
        self.assertIn("max-age=300", r["Cache-Control"])
        self.assertEqual(r["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r["X-Robots-Tag"], "noindex")

    def test_404_sans_metriques_hebergement(self):
        self.assertEqual(self.client.get("/api/catalog/hebergement/").status_code, 404)
