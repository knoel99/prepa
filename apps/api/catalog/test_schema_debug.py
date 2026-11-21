"""Le schéma OpenAPI et Swagger UI ne sont servis qu'en DEBUG.

La CI, le build du front et les tests ne téléchargent pas ce document.
Les types TypeScript du front sont écrits à la main.
"""

from __future__ import annotations

from django.test import SimpleTestCase, override_settings

# Présents dans le document quand il est servi, absents de la 404.
_MARQUEURS = (b"/api/catalog/epreuves/", b"/api/catalog/accueil/")


class SchemaDebugTests(SimpleTestCase):
    @override_settings(DEBUG=True)
    def test_schema_et_docs_ouverts_en_debug(self):
        schema = self.client.get("/api/schema/")
        self.assertEqual(schema.status_code, 200)
        self.assertIn(b"openapi", schema.content)
        for marqueur in _MARQUEURS:
            self.assertIn(marqueur, schema.content)

        docs = self.client.get("/api/docs/")
        self.assertEqual(docs.status_code, 200)
        self.assertIn(b"swagger", docs.content.lower())
        self.assertIn(b"/api/schema/", docs.content)

    @override_settings(DEBUG=False)
    def test_schema_et_docs_absents_hors_debug(self):
        for chemin in ("/api/schema/", "/api/docs/"):
            with self.subTest(chemin=chemin):
                nu = self.client.get(chemin)
                self.assertEqual(nu.status_code, 404)
                for marqueur in _MARQUEURS:
                    self.assertNotIn(marqueur, nu.content)
                avec_secret = self.client.get(
                    chemin,
                    HTTP_X_BELLECOPIE_FRONT="secret-qui-ne-doit-rien-ouvrir",
                )
                self.assertEqual(avec_secret.status_code, 404)
                for marqueur in _MARQUEURS:
                    self.assertNotIn(marqueur, avec_secret.content)
