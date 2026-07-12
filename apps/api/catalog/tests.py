"""Tests du catalogue : modèles, API lecture seule, et le pont `ingest_catalog`.

Lancer depuis `apps/api/` : `python manage.py test catalog`
"""

from __future__ import annotations

import hashlib
import json
import re
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase

from catalog.models import Document, ExamContext, GeneratedCopy


class PageSizeTests(TestCase):
    def test_page_size_aligne_avec_le_front(self):
        """PAGE_SIZE est recopié dans la pagination SSR du front : toute dérive casse ici."""
        page_tsx = Path(__file__).resolve().parents[3] / "apps" / "web" / "src" / "app" / "page.tsx"
        if not page_tsx.exists():  # API installée hors du monorepo : rien à vérifier
            self.skipTest("front absent")
        m = re.search(r"const PAGE_SIZE = (\d+);", page_tsx.read_text(encoding="utf-8"))
        self.assertIsNotNone(m, "PAGE_SIZE introuvable dans page.tsx")
        self.assertEqual(int(m.group(1)), settings.REST_FRAMEWORK["PAGE_SIZE"])


class ModelTests(TestCase):
    def test_type_derive_du_rapport_jury(self):
        """La doctrine « deux termes » : corrigé ssi rapport du jury injecté."""
        ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        copie = GeneratedCopy.objects.create(epreuve=ep, provider="opus", model="claude-opus-4-8")
        corrige = GeneratedCopy.objects.create(
            epreuve=ep,
            provider="sonnet",
            model="claude-sonnet-4-6",
            avec_rapport_jury=True,
        )
        self.assertEqual(copie.type, "copie IA")
        self.assertEqual(corrige.type, "corrigé")


class ApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ep_a = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            has_sujet=True,
        )
        cls.ep_b = ExamContext.objects.create(
            concours="ENS",
            filiere="MP",
            matiere="Maths C",
            annee=2020,
            slug="ens_mp_maths-c_2020",
            has_sujet=True,
            has_rapport=True,
        )
        GeneratedCopy.objects.create(
            epreuve=cls.ep_a, provider="opus", model="m", contenu="# copie"
        )
        # Copie non publiée : ne doit pas fuiter dans le détail.
        GeneratedCopy.objects.create(
            epreuve=cls.ep_a,
            provider="haiku",
            model="m",
            contenu="# brouillon",
            published=False,
        )

    def test_liste(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["count"], 2)

    def test_filtres(self):
        r = self.client.get("/api/catalog/epreuves/", {"filiere": "MP", "matiere": "Maths A"})
        results = r.json()["results"]
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["slug"], "x-ens_mp_maths-a_2022")
        # iexact sur concours, insensible à la casse.
        self.assertEqual(
            self.client.get("/api/catalog/epreuves/", {"concours": "x-ens"}).json()["count"], 1
        )

    def test_detail_ne_montre_que_les_copies_publiees(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertEqual(r.status_code, 200)
        copies = r.json()["copies"]
        self.assertEqual(len(copies), 1)
        self.assertEqual(copies[0]["provider"], "opus")
        self.assertEqual(copies[0]["contenu"], "# copie")

    def test_404(self):
        self.assertEqual(self.client.get("/api/catalog/epreuves/inexistant/").status_code, 404)

    def test_recherche_q(self):
        r = self.client.get("/api/catalog/epreuves/", {"q": "maths c"})
        self.assertEqual(r.json()["count"], 1)
        self.assertEqual(r.json()["results"][0]["slug"], "ens_mp_maths-c_2020")
        # Une année en recherche libre matche aussi.
        r2022 = self.client.get("/api/catalog/epreuves/", {"q": "2022"})
        self.assertEqual(r2022.json()["count"], 1)
        self.assertEqual(self.client.get("/api/catalog/epreuves/", {"q": "zzz"}).json()["count"], 0)

    def test_liste_sans_n_plus_1(self):
        """Le nombre de requêtes ne dépend pas du nombre d'épreuves (annotations)."""
        with self.assertNumQueries(2):  # 1 count (pagination) + 1 select annoté
            self.client.get("/api/catalog/epreuves/")

    def test_annotations_liste(self):
        r = self.client.get("/api/catalog/epreuves/", {"matiere": "Maths A"})
        ligne = r.json()["results"][0]
        self.assertEqual(ligne["nb_copies"], 1)  # la copie non publiée ne compte pas
        self.assertFalse(ligne["has_corrige"])
        self.assertFalse(ligne["has_sujet_markdown"])

    def test_cache_control_public(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertIn("public", r.headers.get("Cache-Control", ""))


class DocumentTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            has_sujet=True,
            has_rapport=True,
        )

    def test_pdf_redirige_vers_la_banque(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet")
        self.assertEqual(r.status_code, 302)
        self.assertIn("polytechnique.edu", r["Location"])

    def test_markdown_sujet_non_heberge(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet/markdown")
        self.assertEqual(r.status_code, 404)

    def test_urls_officielles_dans_la_liste(self):
        r = self.client.get("/api/catalog/epreuves/", {"matiere": "Maths A"})
        ligne = r.json()["results"][0]
        self.assertIn("polytechnique.edu", ligne["sujet_url"])
        self.assertIn("polytechnique.edu", ligne["rapport_url"])


class SeedDemoTests(TestCase):
    """Le contenu de démonstration versionné rend le site testable de bout en bout."""

    def test_seed_puis_reseed_idempotent(self):
        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(Document.objects.count(), 0)

        maths = ExamContext.objects.get(slug="demo_mp_maths-a_2024")
        types = {c.type for c in maths.copies.all()}
        self.assertEqual(types, {"corrigé", "copie IA"})

        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(Document.objects.count(), 0)

    def test_parcours_api_complet_sur_la_demo(self):
        call_command("seed_demo")
        detail = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/").json()
        self.assertTrue(detail["has_corrige"])
        self.assertEqual(len(detail["copies"]), 2)
        self.assertIsNone(detail.get("sujet_url"))


class IngestDocumentsTests(TestCase):
    """Sujets/rapports ne sont plus ingérés — seuls les corrigés le sont."""

    def test_ingest_documents_n_ajoute_rien(self):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        call_command("ingest_documents")
        self.assertEqual(Document.objects.count(), 0)

    def test_vider_documents_officiels(self):
        ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        Document.objects.create(
            epreuve=ep,
            type=Document.SUJET,
            nom="sujet.pdf",
            fichier_pdf=b"%PDF",
            contenu_markdown="# sujet",
            taille=4,
            sha256=hashlib.sha256(b"%PDF").hexdigest(),
        )
        call_command("vider_documents_officiels")
        self.assertEqual(Document.objects.count(), 0)


class IngestCommandTests(TestCase):
    """Le pont moteur → SaaS : lit les .meta.json et upsert sans doublon."""

    def _ecrire_copie(self, d: Path, *, type_: str):
        # Le format vient du contrat du moteur, pas d'un dict reconstruit à la main :
        # toute évolution de construire_meta est ainsi vue par les tests des deux côtés.
        from bellecopie.generation.meta import construire_meta

        (d / "copie_x.md").write_text("# copie IA", encoding="utf-8")
        (d / "analyse_x.md").write_text("audit", encoding="utf-8")
        meta = construire_meta(
            epreuve={"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022},
            meta_run={"modele": {"provider": "opus", "model": "claude-opus-4-8"}, "cout_usd": 1.5},
            copie_nom="copie_x.md",
            audit_nom="analyse_x.md",
            copie_caracteres=10,
            est_corrige=(type_ == "corrigé"),
        )
        (d / "copie_x.meta.json").write_text(json.dumps(meta), encoding="utf-8")

    def test_ingestion_puis_upsert_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self._ecrire_copie(d, type_="corrigé")

            call_command("ingest_catalog", "--dir", str(d))
            self.assertEqual(ExamContext.objects.count(), 1)
            self.assertEqual(GeneratedCopy.objects.count(), 1)
            copie = GeneratedCopy.objects.get()
            self.assertTrue(copie.avec_rapport_jury)  # type == "corrigé"
            self.assertEqual(copie.type, "corrigé")
            self.assertEqual(str(copie.cout_usd), "1.5000")
            self.assertEqual(copie.analyse, "audit")

            # Réexécution : mise à jour, pas de doublon.
            call_command("ingest_catalog", "--dir", str(d))
            self.assertEqual(GeneratedCopy.objects.count(), 1)

    def test_dry_run_n_ecrit_rien(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self._ecrire_copie(d, type_="copie IA")
            call_command("ingest_catalog", "--dir", str(d), "--dry-run")
            self.assertEqual(ExamContext.objects.count(), 0)
