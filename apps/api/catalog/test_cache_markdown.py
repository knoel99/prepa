"""Cache des Markdown de fiche : TTL, plafond, et vidage à la sync."""

from __future__ import annotations

import tempfile
import threading
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import MagicMock, patch

from django.test import TestCase, override_settings

from catalog.cache_markdown import (
    MAX_ENTREES,
    MAX_OCTETS,
    TTL_SECONDES,
    CacheMarkdown,
    cache_markdown,
    vider_cache_markdown,
)
from catalog.client_front import ClientFront
from catalog.management.commands.sync_catalog_from_r2 import Command
from catalog.markdown_fiche import lire_markdown
from catalog.models import ExamContext

SECRET = "SECRET_CACHE_NE_DOIT_PAS_FUITER"
CLE = "annales/cache/mp/maths/2090/sujet.md"
PHRASE = "Corps mis en cache."

CHARGEMENT = "catalog.management.commands.sync_catalog_from_r2.charger_listes"
DEPLACER = "catalog.management.commands.sync_catalog_from_r2.deplacer_objets"
SUJET_MD = "annales/x-ens/mp/maths-a/2024/sujet.md"
COPIE_OPUS = "copies/x-ens/mp/maths-a/2024/opus.md"


def _commande(annales, copies, *, dry_run: bool = False) -> None:
    with (
        patch(CHARGEMENT, return_value=(set(annales), set(copies))),
        patch(DEPLACER),
    ):
        arguments = ["--dry-run"] if dry_run else []
        Command(stdout=StringIO(), stderr=StringIO()).handle(*arguments, dry_run=dry_run)


class CacheMarkdownTests(TestCase):
    def setUp(self):
        vider_cache_markdown()
        self.addCleanup(vider_cache_markdown)

    def test_budget_memoire_du_cache_de_production(self):
        # Un worker gunicorn par instance Render : le cache reste sous 16 Mo.
        self.assertEqual(cache_markdown.ttl, TTL_SECONDES)
        self.assertLessEqual(MAX_OCTETS, 16 * 1024 * 1024)
        self.assertGreaterEqual(MAX_ENTREES, 1)

    def test_seconde_lecture_sans_relire_la_source(self):
        cache = CacheMarkdown(ttl=60, max_octets=1000, max_entrees=4)
        cache.ecrire(CLE, PHRASE)
        self.assertEqual(cache.lire(CLE), PHRASE)
        self.assertEqual(cache.taille, 1)

    def test_expiration(self):
        cache = CacheMarkdown(ttl=60, max_octets=1000, max_entrees=4)
        with patch("catalog.cache_markdown._maintenant", side_effect=[0, 0, 61]):
            cache.ecrire(CLE, PHRASE)
            self.assertEqual(cache.lire(CLE), PHRASE)
            self.assertIsNone(cache.lire(CLE))
        self.assertEqual(cache.taille, 0)
        self.assertEqual(cache.octets, 0)

    def test_plafond_doctets_et_eviction_de_la_plus_ancienne(self):
        cache = CacheMarkdown(ttl=60, max_octets=10, max_entrees=4)
        cache.ecrire("annales/a.md", "aaaa")  # 4
        cache.ecrire("annales/b.md", "bbbb")  # 4, total 8
        cache.lire("annales/a.md")  # a devient la plus récente
        cache.ecrire("annales/c.md", "cccc")  # b saute, a+c = 8
        self.assertEqual(cache.lire("annales/a.md"), "aaaa")
        self.assertIsNone(cache.lire("annales/b.md"))
        self.assertEqual(cache.lire("annales/c.md"), "cccc")
        self.assertLessEqual(cache.octets, 10)
        cache.ecrire("annales/enorme.md", "x" * 11)
        self.assertIsNone(cache.lire("annales/enorme.md"))
        self.assertEqual(cache.lire("annales/a.md"), "aaaa")

    def test_plafond_dentrees(self):
        cache = CacheMarkdown(ttl=60, max_octets=1000, max_entrees=2)
        cache.ecrire("annales/a.md", "a")
        cache.ecrire("annales/b.md", "b")
        cache.ecrire("annales/c.md", "c")
        self.assertIsNone(cache.lire("annales/a.md"))
        self.assertEqual(cache.taille, 2)
        self.assertLessEqual(cache.octets, 1000)

    def test_plafond_respecte_par_plusieurs_fils(self):
        cache = CacheMarkdown(ttl=60, max_octets=200, max_entrees=10)

        def ecrire(indice: int) -> None:
            cache.ecrire(f"annales/k{indice}.md", "x" * 50)

        fils = [threading.Thread(target=ecrire, args=(indice,)) for indice in range(20)]
        for fil in fils:
            fil.start()
        for fil in fils:
            fil.join(timeout=5)
        self.assertTrue(all(not fil.is_alive() for fil in fils))
        self.assertLessEqual(cache.octets, 200)
        self.assertLessEqual(cache.taille, 10)

    def test_vider_oublie_tout(self):
        cache_markdown.ecrire(CLE, PHRASE)
        vider_cache_markdown()
        self.assertIsNone(cache_markdown.lire(CLE))
        self.assertEqual(cache_markdown.octets, 0)


class LectureR2CacheeTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ctx = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=Path(self.tmp.name),
            R2_BUCKET="bucket-test",
            R2_ENDPOINT_URL="https://example.r2.cloudflarestorage.com",
            R2_ACCESS_KEY_ID="cle-acces",
            R2_SECRET_ACCESS_KEY=SECRET,
            R2_PRESIGN_TTL_SECONDS=60,
            BELLECOPIE_FRONT_SECRET="front-cache",
        )
        self.ctx.enable()
        self.addCleanup(self.ctx.disable)
        vider_cache_markdown()
        self.addCleanup(vider_cache_markdown)
        ExamContext.objects.create(
            concours="Cache",
            filiere="MP",
            matiere="Maths",
            annee=2090,
            slug="cache-md",
            has_sujet=True,
            chemin_sujet_md=CLE,
        )

    def _client_r2(self, corps: bytes = f"{PHRASE}\n".encode()):
        client = MagicMock()

        def get_object(Bucket, Key):
            self.assertEqual(Bucket, "bucket-test")
            self.assertEqual(Key, CLE)
            return {"Body": BytesIO(corps)}

        client.get_object.side_effect = get_object
        return client

    def test_deux_fiches_ne_lisent_r2_qu_une_fois(self):
        client = self._client_r2()
        http = ClientFront()
        with patch("catalog.document_store.client_s3", return_value=client):
            premiere = http.get("/api/catalog/epreuves/cache-md/sujet/markdown")
            seconde = http.get("/api/catalog/epreuves/cache-md/sujet/markdown")
            detail = http.get("/api/catalog/epreuves/cache-md/")
        self.assertEqual(premiere.status_code, 200)
        self.assertEqual(seconde.status_code, 200)
        self.assertEqual(premiere.content.decode(), PHRASE + "\n")
        self.assertEqual(seconde.content.decode(), PHRASE + "\n")
        self.assertNotIn("sujet_markdown", detail.json())
        self.assertEqual(client.get_object.call_count, 1)
        self.assertNotIn(SECRET.encode(), premiere.content)

    def test_echec_et_corps_vide_ne_sont_pas_mis_en_cache(self):
        client = MagicMock()
        client.get_object.side_effect = OSError("coupure")
        with patch("catalog.document_store.client_s3", return_value=client):
            self.assertIsNone(lire_markdown(CLE))
            self.assertIsNone(lire_markdown(CLE))
        self.assertEqual(client.get_object.call_count, 2)
        self.assertEqual(cache_markdown.taille, 0)

        client = self._client_r2(b"   \n")
        with patch("catalog.document_store.client_s3", return_value=client):
            self.assertIsNone(lire_markdown(CLE))
            self.assertIsNone(lire_markdown(CLE))
        self.assertEqual(client.get_object.call_count, 2)

    def test_apres_le_delai_r2_est_relu(self):
        client = self._client_r2()
        horloge = {"t": 0.0}

        def maintenant():
            return horloge["t"]

        with (
            patch("catalog.document_store.client_s3", return_value=client),
            patch("catalog.cache_markdown._maintenant", side_effect=maintenant),
        ):
            self.assertEqual(lire_markdown(CLE), PHRASE + "\n")
            horloge["t"] = TTL_SECONDES + 1
            self.assertEqual(lire_markdown(CLE), PHRASE + "\n")
        self.assertEqual(client.get_object.call_count, 2)


class InvalidationSyncTests(TestCase):
    def setUp(self):
        vider_cache_markdown()
        self.addCleanup(vider_cache_markdown)

    def test_une_ecriture_vide_le_cache_un_dry_run_et_un_sans_ecart_le_gardent(self):
        cache_markdown.ecrire(SUJET_MD, "ancien corps")
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug="x-ens_mp_maths-a_2024",
            chemin_sujet_md=SUJET_MD,
            cles_copies=[COPIE_OPUS],
        )
        _commande({SUJET_MD}, {COPIE_OPUS}, dry_run=True)
        self.assertEqual(cache_markdown.lire(SUJET_MD), "ancien corps")

        _commande({SUJET_MD}, {COPIE_OPUS})
        self.assertEqual(cache_markdown.lire(SUJET_MD), "ancien corps")

        _commande(
            {SUJET_MD, "annales/centrale-supelec/mp/maths-1/2026/sujet.pdf"},
            {COPIE_OPUS},
        )
        self.assertIsNone(cache_markdown.lire(SUJET_MD))
        self.assertTrue(
            ExamContext.objects.filter(slug="centrale-supelec_mp_maths-1_2026").exists()
        )
