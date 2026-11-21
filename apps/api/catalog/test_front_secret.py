"""Le catalogue ne répond qu'au serveur Next.

Le secret est celui de l'environnement de test (``manage.py test`` le pose s'il
manque). Aucune valeur de production n'est écrite ici.
"""

from __future__ import annotations

import tempfile
from pathlib import Path
from unittest.mock import patch

from config.middleware import ReseauPriveMiddleware
from django.conf import settings
from django.db.utils import OperationalError
from django.http import HttpResponse
from django.middleware.security import SecurityMiddleware
from django.test import RequestFactory, SimpleTestCase, TestCase, override_settings

from catalog.models import ExamContext

SLUG = "x-ens_mp_maths-a_2022"


class FrontSecretTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug=SLUG,
            has_sujet=True,
            has_rapport=True,
            sujet_url="https://banque.example/sujet.pdf",
            rapport_url="https://banque.example/rapport.pdf",
        )

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        dossier = self.racine / "annales" / SLUG
        dossier.mkdir(parents=True)
        (dossier / "sujet.md").write_text("# Sujet\n", encoding="utf-8")
        (dossier / "sujet.pdf").write_bytes(b"%PDF-1.4\n")
        self.ctx = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=self.racine,
        )
        self.ctx.enable()
        self.addCleanup(self.ctx.disable)

    def _ok(self, chemin: str, **extra):
        return self.client.get(
            chemin,
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            **extra,
        )

    def _corps_sans_secret(self, reponse):
        if getattr(reponse, "streaming", False):
            corps = b"".join(reponse.streaming_content)
        else:
            corps = reponse.content
        self.assertNotIn(settings.BELLECOPIE_FRONT_SECRET.encode(), corps)
        self.assertFalse(reponse.headers.get("X-Bellecopie-Front"))

    def test_liste_sans_entete_refusee(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(r.status_code, 403)
        self.assertEqual(r.json()["detail"], "accès refusé")
        self.assertIn("no-store", r.headers["Cache-Control"])
        self._corps_sans_secret(r)

    def test_liste_entete_incorrect_refusee(self):
        r = self.client.get(
            "/api/catalog/epreuves/",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET + "x",
        )
        self.assertEqual(r.status_code, 403)

    @override_settings(BELLECOPIE_FRONT_SECRET="")
    def test_variable_absente_refuse_meme_avec_entete(self):
        r = self.client.get(
            "/api/catalog/epreuves/",
            HTTP_X_BELLECOPIE_FRONT="present",
        )
        self.assertEqual(r.status_code, 403)
        self.assertIn("no-store", r.headers["Cache-Control"])

    def test_liste_et_detail_avec_entete(self):
        liste = self._ok("/api/catalog/epreuves/")
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste.json()["count"], 1)
        self.assertEqual(liste.headers["Cache-Control"], "public, max-age=60")
        self.assertIn("x-bellecopie-front", liste.headers["Vary"].lower())
        self._corps_sans_secret(liste)

        detail = self._ok(f"/api/catalog/epreuves/{SLUG}/")
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.json()["slug"], SLUG)
        self.assertEqual(detail.headers["Cache-Control"], "public, max-age=60")
        self.assertIn("x-bellecopie-front", detail.headers["Vary"].lower())

    def test_redirections_sujet_et_rapport(self):
        for chemin, cible in (
            (f"/api/catalog/epreuves/{SLUG}/sujet", "https://banque.example/sujet.pdf"),
            (f"/api/catalog/epreuves/{SLUG}/rapport", "https://banque.example/rapport.pdf"),
        ):
            with self.subTest(chemin=chemin):
                refuse = self.client.get(chemin)
                self.assertEqual(refuse.status_code, 403)
                self.assertNotIn("Location", refuse.headers)
                ok = self._ok(chemin)
                self.assertEqual(ok.status_code, 302)
                self.assertEqual(ok.headers["Location"], cible)
                self.assertIn("x-bellecopie-front", ok.headers["Vary"].lower())

    def test_document_sans_entete_refuse(self):
        r = self.client.get(f"/api/catalog/documents/annales/{SLUG}/sujet.md")
        self.assertEqual(r.status_code, 403)
        self.assertEqual(r.json()["detail"], "accès refusé")
        self.assertNotEqual(r.json()["detail"], "document introuvable")

    def test_document_avec_entete_inchange(self):
        md = self._ok(f"/api/catalog/documents/annales/{SLUG}/sujet.md")
        self.assertEqual(md.status_code, 200)
        self.assertEqual(md.content.decode(), "# Sujet\n")
        self.assertEqual(md.headers["Cache-Control"], "public, max-age=60")
        self.assertIn("x-bellecopie-front", md.headers["Vary"].lower())
        self._corps_sans_secret(md)

        pdf = self._ok(f"/api/catalog/documents/annales/{SLUG}/sujet.pdf")
        self.assertEqual(pdf.status_code, 200)
        self.assertEqual(pdf.headers["Content-Type"], "application/pdf")
        self.assertEqual(pdf.headers["Cache-Control"], "public, max-age=3600")
        self._corps_sans_secret(pdf)

    def test_healthz_ouvert(self):
        r = self.client.get("/healthz")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"status": "ok"})

    def test_healthz_503_sans_detail_si_base_coupee(self):
        with (
            patch("config.urls.connection.cursor", side_effect=OperationalError("base coupée")),
            self.assertLogs("config.urls", level="WARNING"),
        ):
            r = self.client.get("/healthz")
        self.assertEqual(r.status_code, 503)
        self.assertEqual(r.json(), {"status": "indisponible"})
        self.assertNotIn("coupée", r.content.decode())

    def test_healthz_echappe_a_la_redirection_tls(self):
        # Construit ici : le middleware lit l'exemption à l'initialisation.
        # Un 301 compterait comme sonde réussie sans SELECT 1.
        with override_settings(SECURE_SSL_REDIRECT=True, SECURE_REDIRECT_EXEMPT=[r"^healthz$"]):
            sonde = SecurityMiddleware(lambda _requete: HttpResponse("ok"))
            reponse = sonde(RequestFactory().get("/healthz"))
            self.assertEqual(reponse.status_code, 200)
            autre = SecurityMiddleware(lambda _requete: HttpResponse("ok"))
            redirection = autre(RequestFactory().get("/compte"))
        self.assertEqual(redirection.status_code, 301)


class ReseauPriveTests(SimpleTestCase):
    """Le serveur Next parle au nom interne : l'hôte public le remplace hors DEBUG."""

    def _hote(self, **meta) -> tuple[str, str]:
        vu = {}

        def vue(requete):
            vu["hote"] = requete.META["HTTP_HOST"]
            vu["proto"] = requete.META.get("HTTP_X_FORWARDED_PROTO", "")
            return HttpResponse("ok")

        ReseauPriveMiddleware(vue)(RequestFactory().get("/", HTTP_HOST="api-interne:10000", **meta))
        return vu["hote"], vu["proto"]

    @override_settings(DEBUG=False)
    def test_reseau_prive_prend_l_hote_public(self):
        with patch.dict("os.environ", {"RENDER_EXTERNAL_HOSTNAME": "bellecopie-web.onrender.com"}):
            self.assertEqual(self._hote(), ("bellecopie-web.onrender.com", "https"))
            # Passé par le proxy public : rien n'est réécrit.
            self.assertEqual(
                self._hote(HTTP_X_FORWARDED_FOR="203.0.113.8"), ("api-interne:10000", "")
            )
