"""Tests du catalogue : modèles, API lecture seule, et le pont `ingest_catalog`.

Lancer depuis `apps/api/` : `python manage.py test catalog`
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from catalog.models import Document, ExamContext, GeneratedCopy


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
    PDF = b"%PDF-1.4 contenu de test"

    @classmethod
    def setUpTestData(cls):
        cls.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            has_sujet=True,
        )
        cls.doc = Document.objects.create(
            epreuve=cls.ep,
            type=Document.SUJET,
            nom="2022_MP_SUJET_MATHS_A_X.pdf",
            fichier_pdf=cls.PDF,
            contenu_markdown="# Sujet\n\nSoit $f$ continue…",
            taille=len(cls.PDF),
            sha256=hashlib.sha256(cls.PDF).hexdigest(),
        )

    def test_pdf_servi_depuis_la_base(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertEqual(r.content, self.PDF)
        self.assertIn("public", r["Cache-Control"])
        self.assertEqual(r["ETag"], f'"{self.doc.sha256}"')

    def test_pdf_304_si_etag_inchange(self):
        etag = f'"{self.doc.sha256}"'
        r = self.client.get(
            "/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet", HTTP_IF_NONE_MATCH=etag
        )
        self.assertEqual(r.status_code, 304)

    def test_pdf_manquant_404(self):
        # Pas de Document rapport ni de fichier sur disque → 404 propre.
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/rapport")
        self.assertEqual(r.status_code, 404)

    def test_markdown_du_sujet(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet/markdown")
        self.assertEqual(r.status_code, 200)
        corps = r.json()
        self.assertIn("Soit $f$", corps["contenu"])
        self.assertEqual(corps["type"], "sujet")

    def test_markdown_manquant_404(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/rapport/markdown")
        self.assertEqual(r.status_code, 404)

    def test_annotation_has_sujet_markdown(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertTrue(r.json()["has_sujet_markdown"])
        self.assertFalse(r.json()["has_rapport_markdown"])


class SeedDemoTests(TestCase):
    """Le contenu de démonstration versionné rend le site testable de bout en bout."""

    def test_seed_puis_reseed_idempotent(self):
        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(Document.objects.count(), 3)  # 2 sujets + 1 rapport

        maths = ExamContext.objects.get(slug="demo_mp_maths-a_2024")
        self.assertTrue(maths.has_sujet and maths.has_rapport)
        types = {c.type for c in maths.copies.all()}
        self.assertEqual(types, {"corrigé", "copie IA"})

        # Réexécution : aucune duplication.
        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(Document.objects.count(), 3)

    def test_parcours_api_complet_sur_la_demo(self):
        call_command("seed_demo")
        detail = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/").json()
        self.assertTrue(detail["has_corrige"])
        self.assertTrue(detail["has_sujet_markdown"])
        self.assertEqual(len(detail["copies"]), 2)

        md = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/sujet/markdown")
        self.assertIn("matrice de Gram", md.json()["contenu"])

        pdf = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/sujet")
        self.assertEqual(pdf["Content-Type"], "application/pdf")
        self.assertTrue(pdf.content.startswith(b"%PDF"))


class IngestDocumentsTests(TestCase):
    """Ingestion des PDF/MD du corpus filesystem vers la base (pipeline indépendante)."""

    def _corpus_factice(self, d: Path, *, taille_pdf: int = 100) -> None:
        dossier = d / "x-ens_mp_maths_2022"
        dossier.mkdir(parents=True)
        (dossier / "2022_MP_SUJET_MATHS_A_X.pdf").write_bytes(b"%PDF-1.4 " + b"s" * taille_pdf)
        (dossier / "2022_MP_SUJET_MATHS_A_X.md").write_text("# Sujet 2022", encoding="utf-8")
        (dossier / "2022_MP_RAPPORT_MATHS_A_X.pdf").write_bytes(b"%PDF-1.4 rapport")

    def test_ingestion_pdf_et_markdown(self):
        from unittest.mock import patch

        ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        with tempfile.TemporaryDirectory() as tmp:
            self._corpus_factice(Path(tmp))
            with patch("bellecopie.config.ANNALES_DIR", Path(tmp)):
                call_command("ingest_documents")

        docs = {doc.type: doc for doc in ep.documents.all()}
        self.assertEqual(set(docs), {Document.SUJET, Document.RAPPORT})
        self.assertEqual(docs[Document.SUJET].contenu_markdown, "# Sujet 2022")
        self.assertTrue(bytes(docs[Document.SUJET].fichier_pdf).startswith(b"%PDF"))
        self.assertEqual(len(docs[Document.SUJET].sha256), 64)
        ep.refresh_from_db()
        self.assertTrue(ep.has_sujet and ep.has_rapport)

        # Réexécution : mise à jour, pas de doublon.
        with tempfile.TemporaryDirectory() as tmp:
            self._corpus_factice(Path(tmp))
            with patch("bellecopie.config.ANNALES_DIR", Path(tmp)):
                call_command("ingest_documents")
        self.assertEqual(ep.documents.count(), 2)

    def test_refuse_les_pdf_trop_gros(self):
        from unittest.mock import patch

        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        with tempfile.TemporaryDirectory() as tmp:
            self._corpus_factice(Path(tmp), taille_pdf=11 * 1024 * 1024)
            with patch("bellecopie.config.ANNALES_DIR", Path(tmp)):
                call_command("ingest_documents")
        # Le sujet (11 Mo) est refusé ; le rapport (petit) passe.
        self.assertEqual(set(Document.objects.values_list("type", flat=True)), {Document.RAPPORT})


class IngestCommandTests(TestCase):
    """Le pont moteur → SaaS : lit les .meta.json et upsert sans doublon."""

    def _ecrire_copie(self, d: Path, *, type_: str):
        (d / "copie_x.md").write_text("# copie IA", encoding="utf-8")
        (d / "analyse_x.md").write_text("audit", encoding="utf-8")
        meta = {
            "epreuve": {"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022},
            "sorties": {"copie": "copie_x.md", "audit": "analyse_x.md"},
            "modele": {"provider": "opus", "model": "claude-opus-4-8"},
            "type": type_,
            "cout_usd": 1.5,
        }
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
