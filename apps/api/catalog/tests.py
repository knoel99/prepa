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
