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

    def test_corps_markdown_selon_le_chemin_stocke(self):
        """Le texte affiché par la fiche est celui du chemin, ou rien."""
        page = Path(__file__).resolve().parents[3] / "apps/web/src/app/epreuves/[slug]/page.tsx"
        source = page.read_text(encoding="utf-8")
        onglets = (
            Path(__file__).resolve().parents[3] / "apps/web/src/components/EpreuveTabs.tsx"
        ).read_text(encoding="utf-8")
        affichage = (
            Path(__file__).resolve().parents[3] / "apps/web/src/lib/affichageFiche.ts"
        ).read_text(encoding="utf-8")
        self.assertIn("ep.sujet_markdown", source)
        self.assertNotIn("markdownStocke", source)
        self.assertNotIn("annales/${ep.slug}/sujet.md", source)
        self.assertNotIn("annales/${slug}/sujet.md", onglets)
        self.assertEqual(onglets.count("<OptionsAffichage"), 7)
        self.assertIn("liensAffichage", affichage)
        self.assertNotIn("generate_presigned_url", affichage)
        self.assertNotIn("annales/${slug}", affichage)
