"""Fiche : le corps Markdown suit le chemin stocké, en local ou sur R2.

Trois cas. Un chemin vers un `.md` local montre le texte. Un chemin vers un
`.md` sur R2 montre le texte. Une ligne sans chemin Markdown n'a pas de bloc
et ne tombe pas en erreur, même si un `.md` est posé à côté du PDF.
"""

from __future__ import annotations

import tempfile
from io import BytesIO
from pathlib import Path
from unittest.mock import MagicMock, patch

from botocore.exceptions import ClientError
from django.core.cache import cache
from django.test import TestCase, override_settings

from catalog.cache_markdown import vider_cache_markdown
from catalog.client_front import AvecFront
from catalog.models import ExamContext

SECRET = "SECRET_R2_NE_DOIT_PAS_FUITER"
PHRASE_LOCALE = "Phrase locale du sujet."
PHRASE_R2 = "Phrase distante du sujet."
PHRASE_VOISINE = "Phrase voisine a ne pas montrer."


class FicheMarkdownTests(AvecFront, TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.ctx = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=self.racine,
            R2_BUCKET="bucket-test",
            R2_ENDPOINT_URL="https://example.r2.cloudflarestorage.com",
            R2_ACCESS_KEY_ID="cle-acces",
            R2_SECRET_ACCESS_KEY=SECRET,
            R2_PRESIGN_TTL_SECONDS=60,
        )
        self.ctx.enable()
        self.addCleanup(self.ctx.disable)
        cache.clear()
        vider_cache_markdown()
        self.addCleanup(vider_cache_markdown)

    def _ecrire(self, relatif: str, contenu: str) -> None:
        chemin = self.racine / relatif
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(contenu, encoding="utf-8")

    def _epreuve(self, slug: str, annee: int, **chemins: str) -> ExamContext:
        return ExamContext.objects.create(
            concours="Fiche",
            filiere="MP",
            matiere="Maths",
            annee=annee,
            slug=slug,
            has_sujet=True,
            presence={"sujet_pdf": True},
            **chemins,
        )

    def _detail(self, slug: str) -> tuple[object, dict]:
        cache.clear()
        reponse = self.client.get(f"/api/catalog/epreuves/{slug}/")
        self.assertEqual(reponse.status_code, 200, reponse.content)
        self.assertNotIn(SECRET.encode(), reponse.content)
        self.assertNotIn(b"X-Amz-", reponse.content)
        self.assertNotIn(b"signed.example", reponse.content)
        return reponse, reponse.json()

    def _markdown(self, slug: str, role: str):
        return self.client.get(f"/api/catalog/epreuves/{slug}/{role}/markdown")

    def _assert_corps_hors_detail(self, slug: str, role: str, texte: str, detail: dict) -> None:
        for champ in ("sujet_markdown", "rapport_markdown", "copie_markdown"):
            self.assertNotIn(champ, detail)
        route = self._markdown(slug, role)
        self.assertEqual(route.status_code, 200, route.content)
        self.assertEqual(route["Content-Type"], "text/markdown; charset=utf-8")
        self.assertEqual(route.content.decode(), texte)
        self.assertNotIn(SECRET.encode(), route.content)

    def test_corps_markdown_selon_le_chemin_stocke(self):
        """Le texte affiché par la fiche est celui du chemin, ou rien."""
        page = Path(__file__).resolve().parents[3] / "apps/web/src/app/epreuves/[slug]/page.tsx"
        source = page.read_text(encoding="utf-8")
        onglets = (
            Path(__file__).resolve().parents[3] / "apps/web/src/components/EpreuveTabs.tsx"
        ).read_text(encoding="utf-8")
        panneau = (
            Path(__file__).resolve().parents[3] / "apps/web/src/components/DocumentPanneau.tsx"
        ).read_text(encoding="utf-8")
        affichage = (
            Path(__file__).resolve().parents[3] / "apps/web/src/lib/affichageFiche.ts"
        ).read_text(encoding="utf-8")
        self.assertIn("lireTexte", source)
        self.assertNotIn("copie.contenu", onglets)
        self.assertNotIn(".markdown", onglets)
        self.assertNotIn("ep.sujet_markdown", source)
        self.assertNotIn("markdownStocke", source)
        self.assertNotIn("annales/${ep.slug}/sujet.md", source)
        self.assertNotIn("annales/${slug}/sujet.md", onglets)
        # Chaque section passe par DocumentOuPdf, qui pose OptionsAffichage avec ou sans texte.
        # Sections historiques (6) et le corrigé brut | guidé (1).
        self.assertEqual(onglets.count("<DocumentOuPdf"), 7)
        self.assertEqual(panneau.count("<OptionsAffichage"), 2)
        self.assertIn("liensAffichage", affichage)
        self.assertNotIn("generate_presigned_url", affichage)
        self.assertNotIn("annales/${slug}", affichage)

        with self.subTest("local"):
            slug = "fiche-md-local"
            self._ecrire(f"annales/{slug}/sujet.pdf", "%PDF-1.4")
            self._ecrire(f"annales/{slug}/sujet.md", PHRASE_VOISINE)
            self._ecrire(f"annales/{slug}/enonce.md", PHRASE_LOCALE + "\n")
            self._epreuve(slug, 2091, chemin_sujet_md=f"annales/{slug}/enonce.md")
            with patch("catalog.document_store.client_s3") as fabrique:
                _reponse, detail = self._detail(slug)
            fabrique.assert_not_called()
            self._assert_corps_hors_detail(slug, "sujet", PHRASE_LOCALE + "\n", detail)
            self.assertNotIn(PHRASE_VOISINE.encode(), self._markdown(slug, "sujet").content)
            self.assertTrue(detail["has_sujet_pdf"])
            self.assertEqual(self._markdown(slug, "rapport").status_code, 404)
            self.assertEqual(self._markdown(slug, "copie").status_code, 404)

        with self.subTest("r2"):
            slug = "fiche-md-r2"
            cle = f"annales/{slug}/enonce.md"
            self._ecrire(f"annales/{slug}/sujet.pdf", "%PDF-1.4")
            self._ecrire(f"annales/{slug}/sujet.md", PHRASE_VOISINE)
            self._epreuve(slug, 2092, chemin_sujet_md=cle)
            client = MagicMock()
            client.generate_presigned_url.return_value = "https://signed.example/enonce.md"

            def get_object(Bucket, Key):
                self.assertEqual(Bucket, "bucket-test")
                self.assertEqual(Key, cle)
                return {"Body": BytesIO(f"{PHRASE_R2}\n".encode())}

            client.get_object.side_effect = get_object
            with patch("catalog.document_store.client_s3", return_value=client):
                _reponse, detail = self._detail(slug)
                self._assert_corps_hors_detail(slug, "sujet", PHRASE_R2 + "\n", detail)
                self.assertNotIn(PHRASE_VOISINE.encode(), self._markdown(slug, "sujet").content)
            client.generate_presigned_url.assert_not_called()
            self.assertTrue(detail["has_sujet_pdf"])

        with self.subTest("sans chemin"):
            slug = "fiche-md-vide"
            self._ecrire(f"annales/{slug}/sujet.pdf", "%PDF-1.4")
            self._ecrire(f"annales/{slug}/sujet.md", PHRASE_VOISINE)
            self._ecrire(f"annales/{slug}/rapport.md", PHRASE_VOISINE)
            self._ecrire(f"copies/{slug}.md", PHRASE_VOISINE)
            self._epreuve(slug, 2093)
            with patch("catalog.document_store.client_s3") as fabrique:
                reponse, detail = self._detail(slug)
            fabrique.assert_not_called()
            self.assertNotIn("sujet_markdown", detail)
            self.assertNotIn("rapport_markdown", detail)
            self.assertNotIn("copie_markdown", detail)
            self.assertEqual(self._markdown(slug, "sujet").status_code, 404)
            self.assertEqual(self._markdown(slug, "rapport").status_code, 404)
            self.assertEqual(self._markdown(slug, "copie").status_code, 404)
            self.assertNotIn(PHRASE_VOISINE, reponse.content.decode())
            self.assertTrue(detail["has_sujet_pdf"])
            self.assertEqual(reponse.status_code, 200)
            liste = self.client.get("/api/catalog/epreuves/")
            self.assertEqual(liste.status_code, 200)
            self.assertTrue(liste.json()["results"])
            self.assertNotIn("sujet_markdown", liste.json()["results"][0])

        with self.subTest("fichier absent"):
            slug = "fiche-md-absent"
            cle = f"annales/{slug}/enonce.md"
            self._ecrire(f"annales/{slug}/sujet.pdf", "%PDF-1.4")
            self._epreuve(slug, 2094, chemin_sujet_md=cle)
            client = MagicMock()
            client.generate_presigned_url.return_value = "https://signed.example/enonce.md"
            client.get_object.side_effect = ClientError(
                {
                    "Error": {"Code": "NoSuchKey", "Message": "absent"},
                    "ResponseMetadata": {"HTTPStatusCode": 404},
                },
                "GetObject",
            )
            with patch("catalog.document_store.client_s3", return_value=client):
                reponse, detail = self._detail(slug)
                route = self._markdown(slug, "sujet")
            client.generate_presigned_url.assert_not_called()
            self.assertEqual(reponse.status_code, 200)
            self.assertNotIn("sujet_markdown", detail)
            self.assertEqual(route.status_code, 404)
            self.assertTrue(detail["has_sujet_pdf"])

        with self.subTest("fichier illisible"):
            slug = "fiche-md-illisible"
            cle = f"annales/{slug}/enonce.md"
            self._ecrire(f"annales/{slug}/sujet.pdf", "%PDF-1.4")
            (self.racine / "annales" / slug).mkdir(parents=True, exist_ok=True)
            (self.racine / cle).write_bytes(b"\xff\xfe pas utf-8")
            self._epreuve(slug, 2095, chemin_sujet_md=cle)
            with patch("catalog.document_store.client_s3") as fabrique:
                reponse, detail = self._detail(slug)
            fabrique.assert_not_called()
            self.assertEqual(reponse.status_code, 200)
            self.assertNotIn("sujet_markdown", detail)
            self.assertEqual(self._markdown(slug, "sujet").status_code, 404)
            self.assertTrue(detail["has_sujet_pdf"])
            self.assertNotIn(b"\xff\xfe", reponse.content)
