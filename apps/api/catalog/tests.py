"""Tests du catalogue : modèles, API lecture seule, et le pont `ingest_catalog`.

Lancer depuis `apps/api/` : `python manage.py test catalog`
"""

from __future__ import annotations

import json
import re
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.db import connection, models
from django.test import TestCase

from catalog import models as catalog_models
from catalog.models import ExamContext, GeneratedCopy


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
        # ENS Maths C est hors corpus V1 (Maths A, X / X-ENS).
        self.assertEqual(r.json()["count"], 1)
        self.assertEqual(r.json()["results"][0]["slug"], "x-ens_mp_maths-a_2022")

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
        r = self.client.get("/api/catalog/epreuves/", {"q": "maths a"})
        self.assertEqual(r.json()["count"], 1)
        self.assertEqual(r.json()["results"][0]["slug"], "x-ens_mp_maths-a_2022")
        # Hors corpus : la recherche ne le fait pas réapparaître.
        hors = self.client.get("/api/catalog/epreuves/", {"q": "maths c"})
        self.assertEqual(hors.json()["count"], 0)
        # Une année en recherche libre matche aussi.
        r2022 = self.client.get("/api/catalog/epreuves/", {"q": "2022"})
        self.assertEqual(r2022.json()["count"], 1)
        self.assertEqual(self.client.get("/api/catalog/epreuves/", {"q": "zzz"}).json()["count"], 0)

    def test_hors_corpus_masque(self):
        ExamContext.objects.create(
            concours="HEC",
            filiere="ECG",
            matiere="ESH",
            annee=2025,
            slug="hec_ecg_esh_2025",
        )
        slugs = [e["slug"] for e in self.client.get("/api/catalog/epreuves/").json()["results"]]
        self.assertNotIn("hec_ecg_esh_2025", slugs)
        hec = self.client.get("/api/catalog/epreuves/hec_ecg_esh_2025/")
        ens = self.client.get("/api/catalog/epreuves/ens_mp_maths-c_2020/")
        self.assertEqual(hec.status_code, 404)
        self.assertEqual(ens.status_code, 404)

    def test_filtre_corrige(self):
        vide = self.client.get("/api/catalog/epreuves/", {"corrige": "1"})
        self.assertEqual(vide.json()["count"], 0)
        GeneratedCopy.objects.create(
            epreuve=self.ep_a,
            provider="sonnet",
            model="m",
            contenu="# corrigé",
            avec_rapport_jury=True,
        )
        r = self.client.get("/api/catalog/epreuves/", {"corrige": "1"})
        self.assertEqual(r.json()["count"], 1)
        self.assertTrue(r.json()["results"][0]["has_corrige"])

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
        self.assertFalse(ligne["has_rapport_markdown"])

    def test_markdown_officiel_toujours_absent(self):
        """Le Markdown sujet/rapport n'est plus un champ de base : les drapeaux restent faux."""
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertFalse(detail.json()["has_sujet_markdown"])
        self.assertFalse(detail.json()["has_rapport_markdown"])
        self.assertEqual(detail.json()["copies"][0]["contenu"], "# copie")

    def test_cache_control_public(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertIn("public", r.headers.get("Cache-Control", ""))


class SchemaSansDocumentTests(TestCase):
    """Le modèle Document (PDF BinaryField) ne fait plus partie du schéma."""

    def test_table_catalogue_document_absente(self):
        tables = set(connection.introspection.table_names())
        self.assertNotIn("catalogue_document", tables)
        self.assertIn("catalogue_epreuve", tables)
        self.assertIn("catalogue_copieia", tables)

    def test_aucun_binaryfield_ni_modele_document(self):
        self.assertFalse(hasattr(catalog_models, "Document"))
        for modele in (ExamContext, GeneratedCopy):
            for field in modele._meta.get_fields():
                self.assertNotIsInstance(field, models.BinaryField)


class UrlsOfficiellesTests(TestCase):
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

    def test_url_stockee_prime_sur_le_manifeste(self):
        self.ep.sujet_url = "https://exemple.test/sujet.pdf"
        self.ep.rapport_url = "https://exemple.test/rapport.pdf"
        self.ep.save(update_fields=["sujet_url", "rapport_url"])
        liste = self.client.get("/api/catalog/epreuves/", {"matiere": "Maths A"})
        ligne = liste.json()["results"][0]
        self.assertEqual(ligne["sujet_url"], "https://exemple.test/sujet.pdf")
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet")
        self.assertEqual(r.status_code, 302)
        self.assertEqual(r["Location"], "https://exemple.test/sujet.pdf")

    def test_rapport_2026_sans_url(self):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2026,
            slug="x-ens_mp_maths-a_2026",
            has_sujet=True,
        )
        self.assertEqual(
            self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2026/rapport").status_code,
            404,
        )
        sujet = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2026/sujet")
        self.assertEqual(sujet.status_code, 302)
        self.assertIn("polytechnique.edu", sujet["Location"])


class SeedDemoTests(TestCase):
    """Le contenu de démonstration versionné rend le site testable de bout en bout."""

    def test_seed_puis_reseed_idempotent(self):
        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)

        maths = ExamContext.objects.get(slug="demo_mp_maths-a_2024")
        types = {c.type for c in maths.copies.all()}
        self.assertEqual(types, {"corrigé", "copie IA"})

        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)

    def test_demo_lisible(self):
        """Le semis de démo est consultable : c'est le catalogue local du front."""
        call_command("seed_demo")
        liste = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(liste.json()["count"], 2)
        detail = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/")
        self.assertEqual(detail.status_code, 200)
        corps = detail.json()
        self.assertTrue(corps["has_corrige"])
        self.assertEqual(len(corps["copies"]), 2)


class IngestDocumentsTests(TestCase):
    """Les commandes PDF historiques sont des no-op : elles ne touchent pas le catalogue."""

    def test_ingest_documents_n_ajoute_rien(self):
        call_command("ingest_documents")
        call_command("ingest_documents", "--dry-run")
        self.assertEqual(ExamContext.objects.count(), 0)
        self.assertEqual(GeneratedCopy.objects.count(), 0)

    def test_vider_documents_officiels_preserve_copies_et_urls(self):
        ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            sujet_url="https://exemple.test/sujet.pdf",
            rapport_url="https://exemple.test/rapport.pdf",
        )
        GeneratedCopy.objects.create(
            epreuve=ep, provider="opus", model="m", contenu="# copie", avec_rapport_jury=True
        )
        call_command("vider_documents_officiels")
        call_command("vider_documents_officiels", "--dry-run")
        self.assertEqual(ExamContext.objects.count(), 1)
        copie = GeneratedCopy.objects.get()
        self.assertEqual(copie.contenu, "# copie")
        self.assertTrue(copie.avec_rapport_jury)
        ep.refresh_from_db()
        self.assertEqual(ep.sujet_url, "https://exemple.test/sujet.pdf")
        self.assertEqual(ep.rapport_url, "https://exemple.test/rapport.pdf")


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

    def test_ingestion_enregistre_les_urls_du_manifeste(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self._ecrire_copie(d, type_="corrigé")
            call_command("ingest_catalog", "--dir", str(d))
            ep = ExamContext.objects.get()
            self.assertIn("polytechnique.edu", ep.sujet_url)
            self.assertIn("polytechnique.edu", ep.rapport_url)
            self.assertTrue(ep.has_sujet)
            self.assertTrue(ep.has_rapport)


class IngestAnnalesV1Tests(TestCase):
    def test_uniquement_maths_a_x_ens(self):
        call_command("ingest_annales")
        self.assertGreater(ExamContext.objects.count(), 0)
        self.assertFalse(ExamContext.objects.exclude(matiere="Maths A").exists())
        self.assertFalse(ExamContext.objects.exclude(concours="X-ENS").exists())
        self.assertFalse(ExamContext.objects.exclude(filiere="MP").exists())

        y2022 = ExamContext.objects.get(slug="x-ens_mp_maths-a_2022")
        self.assertTrue(y2022.has_sujet)
        self.assertTrue(y2022.has_rapport)
        self.assertIn("polytechnique.edu", y2022.sujet_url)
        self.assertIn("polytechnique.edu", y2022.rapport_url)

        y2026 = ExamContext.objects.get(slug="x-ens_mp_maths-a_2026")
        self.assertTrue(y2026.has_sujet)
        self.assertFalse(y2026.has_rapport)
        self.assertEqual(y2026.rapport_url, "")

        # Idempotent, et la lecture API sert l'URL stockée.
        call_command("ingest_annales")
        self.assertEqual(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2022").count(), 1)
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("polytechnique.edu", r.json()["sujet_url"])
        self.assertEqual(r.json()["copies"], [])

    def test_dry_run_n_ecrit_rien(self):
        call_command("ingest_annales", "--dry-run")
        self.assertEqual(ExamContext.objects.count(), 0)

    def test_couverture_v1_affiche_le_releve(self):
        from io import StringIO

        out = StringIO()
        call_command("couverture_v1", stdout=out)
        texte = out.getvalue()
        self.assertIn("x-ens_mp_maths-a_2022", texte)
        self.assertIn("x-ens_mp_maths-a_2026", texte)
        self.assertIn("polytechnique.edu", texte)
