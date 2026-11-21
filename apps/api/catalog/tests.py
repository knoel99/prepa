"""Tests du catalogue : modèles, API lecture seule, et le pont `ingest_catalog`.

Lancer depuis `apps/api/` : `python manage.py test catalog`
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from django.conf import settings
from django.core.management import call_command
from django.db import connection, models
from django.test import SimpleTestCase, TestCase

from catalog import models as catalog_models
from catalog.client_front import AvecFront
from catalog.models import ExamContext, GeneratedCopy


class PageSizeTests(TestCase):
    def test_page_size_aligne_avec_le_front(self):
        """Le catalogue suit les pages de l'API. Il n'embarque plus une taille locale."""
        racine = Path(__file__).resolve().parents[3]
        page_tsx = racine / "apps" / "web" / "src" / "app" / "epreuves" / "page.tsx"
        api_ts = racine / "apps" / "web" / "src" / "lib" / "api.ts"
        if not page_tsx.exists():  # API installée hors du monorepo : rien à vérifier
            self.skipTest("front absent")
        page = page_tsx.read_text(encoding="utf-8")
        api = api_ts.read_text(encoding="utf-8")
        self.assertIn("lirePageCatalogue", page)
        self.assertNotIn("listerCatalogueComplet", page)
        self.assertNotIn("listerCatalogueComplet", api)
        self.assertNotIn("listerEpreuvesToutes", api)
        self.assertNotIn("const PAGE_SIZE", page)
        self.assertEqual(settings.REST_FRAMEWORK["PAGE_SIZE"], 80)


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

    def test_une_ligne_par_epreuve(self):
        """`ingest_annales` et la synchro R2 font des update_or_create : la base refuse
        le doublon de slug comme le doublon (concours, filière, matière, année)."""
        from django.db import IntegrityError, transaction

        champs = {"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022}
        ExamContext.objects.create(**champs, slug="x-ens_mp_maths-a_2022")
        with self.assertRaises(IntegrityError), transaction.atomic():
            ExamContext.objects.create(**champs, slug="autre-slug")
        with self.assertRaises(IntegrityError), transaction.atomic():
            ExamContext.objects.create(
                **{**champs, "matiere": "Maths B"}, slug="x-ens_mp_maths-a_2022"
            )
        self.assertEqual(ExamContext.objects.count(), 1)


class ApiTests(AvecFront, TestCase):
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
        slugs = [e["slug"] for e in r.json()["results"]]
        self.assertEqual(slugs[0], "x-ens_mp_maths-a_2022")
        self.assertIn("ens_mp_maths-c_2020", slugs)

    def test_filtres(self):
        r = self.client.get("/api/catalog/epreuves/", {"filiere": "MP", "matiere": "Maths A"})
        results = r.json()["results"]
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["slug"], "x-ens_mp_maths-a_2022")
        # iexact sur concours, insensible à la casse.
        self.assertEqual(
            self.client.get("/api/catalog/epreuves/", {"concours": "x-ens"}).json()["count"], 1
        )

    def test_filtres_documents_et_compte_partagent_la_selection(self):
        GeneratedCopy.objects.create(epreuve=self.ep_a, provider="source", nature="corrige_brut")
        GeneratedCopy.objects.create(epreuve=self.ep_b, provider="source", nature="corrige_guide")
        self.ep_a.presence = {"rapport_pdf": True}
        self.ep_a.save(update_fields=["presence"])
        chemin = "/api/catalog/epreuves/"
        filtres = {"sujet": "1", "rapport": "1", "format_corrige": ["brut", "guide"]}
        self.assertEqual(self.client.get(chemin, filtres).json()["count"], 2)
        self.assertEqual(self.client.get(chemin, {**filtres, "compte": "1"}).json(), {"count": 2})
        guide = self.client.get(chemin, {**filtres, "format_corrige": "guide"}).json()
        self.assertEqual([ep["slug"] for ep in guide["results"]], [self.ep_b.slug])
        sans_rapport = ExamContext.objects.create(
            concours="BCE",
            filiere="ECG",
            matiere="Vérification",
            annee=2025,
            slug="bce_ecg_verification_2025",
            sujet_url="https://exemple.fr/sujet.pdf",
            presence={},
        )
        self.assertEqual(
            self.client.get(chemin, {"sujet": "1", "compte": "1"}).json(), {"count": 3}
        )
        self.assertNotIn(
            sans_rapport.slug,
            [ep["slug"] for ep in self.client.get(chemin, {"rapport": "1"}).json()["results"]],
        )

    def test_detail_ne_montre_que_les_copies_publiees(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertEqual(r.status_code, 200)
        copies = r.json()["copies"]
        self.assertEqual(len(copies), 1)
        self.assertEqual(copies[0]["provider"], "opus")
        self.assertNotIn("contenu", copies[0])
        self.assertNotIn("analyse", copies[0])
        self.assertTrue(copies[0]["a_texte"])
        self.assertNotIn("meta", copies[0])
        self.assertNotIn("# brouillon", r.content.decode())
        texte = self.client.get(
            f"/api/catalog/epreuves/x-ens_mp_maths-a_2022/texte/copie-{copies[0]['id']}"
        )
        self.assertEqual(texte.status_code, 200)
        self.assertEqual(texte.content.decode(), "# copie")

    def test_historique_public_sur_le_detail_seulement(self):
        GeneratedCopy.objects.create(
            epreuve=self.ep_a, provider="public", nature="corrige_brut", contenu="# Corrigé"
        )
        slug = self.ep_a.slug
        historique = {"dossier": f"2022/x-ens/{slug}", "date": "2026-11-21", "modele": "Codex"}
        with tempfile.TemporaryDirectory() as repertoire:
            fichier = Path(repertoire) / "corriges" / slug / "meta.json"
            fichier.parent.mkdir(parents=True)
            fichier.write_text(json.dumps({"historique": historique, "redaction": "privé"}))
            with self.settings(
                BELLECOPIE_DOCUMENTS_DIR=Path(repertoire),
                DOCUMENT_STORAGE="local",
                CACHES={"default": {"BACKEND": "django.core.cache.backends.dummy.DummyCache"}},
            ):
                detail = self.client.get(f"/api/catalog/epreuves/{slug}/").json()
                self.assertEqual(detail["historique_corrige"], historique)
                liste = self.client.get("/api/catalog/epreuves/").json()["results"]
                self.assertNotIn("historique_corrige", liste[0])
                self.assertEqual(
                    self.client.get(
                        f"/api/catalog/documents/corriges/{slug}/meta.json"
                    ).status_code,
                    404,
                )

    def test_detail_ne_publie_pas_la_meta_de_generation(self):
        copie = GeneratedCopy.objects.get(epreuve=self.ep_a, provider="opus")
        copie.meta = {
            "usage": {"input": 12},
            "stop_reason": "end_turn",
            "modele": {"effort": "high"},
        }
        copie.save(update_fields=["meta"])
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        corps = r.json()["copies"][0]
        self.assertNotIn("meta", corps)
        self.assertNotIn("contenu", corps)
        self.assertEqual(corps["provider"], "opus")

    def test_404(self):
        self.assertEqual(self.client.get("/api/catalog/epreuves/inexistant/").status_code, 404)

    def test_recherche_q(self):
        r = self.client.get("/api/catalog/epreuves/", {"q": "maths a"})
        self.assertEqual(r.json()["count"], 1)
        self.assertEqual(r.json()["results"][0]["slug"], "x-ens_mp_maths-a_2022")
        maths_c = self.client.get("/api/catalog/epreuves/", {"q": "maths c"})
        self.assertEqual(maths_c.json()["count"], 1)
        self.assertEqual(maths_c.json()["results"][0]["slug"], "ens_mp_maths-c_2020")
        # Une année en recherche libre matche aussi.
        r2022 = self.client.get("/api/catalog/epreuves/", {"q": "2022"})
        self.assertEqual(r2022.json()["count"], 1)
        self.assertEqual(self.client.get("/api/catalog/epreuves/", {"q": "zzz"}).json()["count"], 0)

    def test_recherche_ignore_accents(self):
        """francais, française et FRANÇAIS voient les mêmes épreuves."""
        ExamContext.objects.create(
            concours="CCINP",
            filiere="MP",
            matiere="composition-francaise",
            annee=2026,
            slug="ccinp_mp_composition-francaise_2026",
        )
        ExamContext.objects.create(
            concours="Agro-Véto",
            filiere="TB",
            matiere="Chimie",
            annee=2026,
            slug="agro-veto_tb_chimie_2026",
        )
        vus = []
        for q in ("francais", "française", "FRANÇAIS"):
            reponse = self.client.get("/api/catalog/epreuves/", {"q": q})
            self.assertEqual(reponse.status_code, 200)
            vus.append([ligne["slug"] for ligne in reponse.json()["results"]])
        self.assertGreater(len(vus[0]), 0)
        self.assertEqual(vus[0], vus[1])
        self.assertEqual(vus[1], vus[2])
        self.assertIn("ccinp_mp_composition-francaise_2026", vus[0])
        self.assertNotIn("agro-veto_tb_chimie_2026", vus[0])
        self.assertNotIn("x-ens_mp_maths-a_2022", vus[0])

    def test_banques_visibles_liste_detail_redirection(self):
        ExamContext.objects.create(
            concours="HEC",
            filiere="ECG",
            matiere="ESH",
            annee=2025,
            slug="hec_ecg_esh_2025",
            sujet_url="https://exemple.test/hec-sujet.pdf",
            has_sujet=True,
        )
        slugs = [e["slug"] for e in self.client.get("/api/catalog/epreuves/").json()["results"]]
        self.assertIn("hec_ecg_esh_2025", slugs)
        self.assertIn("ens_mp_maths-c_2020", slugs)
        hec = self.client.get("/api/catalog/epreuves/hec_ecg_esh_2025/")
        self.assertEqual(hec.status_code, 200)
        self.assertEqual(
            self.client.get("/api/catalog/epreuves/ens_mp_maths-c_2020/").status_code, 200
        )
        redir = self.client.get("/api/catalog/epreuves/hec_ecg_esh_2025/sujet")
        self.assertEqual(redir.status_code, 302)
        self.assertEqual(redir["Location"], "https://exemple.test/hec-sujet.pdf")
        filtre = self.client.get(
            "/api/catalog/epreuves/", {"concours": "hec", "filiere": "ECG", "annee": "2025"}
        )
        self.assertEqual(filtre.json()["count"], 1)
        self.assertEqual(filtre.json()["results"][0]["slug"], "hec_ecg_esh_2025")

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
        self.assertFalse(ligne["has_sujet_pdf"])
        self.assertFalse(ligne["has_rapport_pdf"])
        self.assertFalse(ligne["has_copie_markdown"])
        self.assertFalse(ligne["has_copie_pdf"])

    def test_markdown_absent_du_store(self):
        """Sans fichier dans le store, les drapeaux restent faux. Le corps en base est intact."""
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertFalse(detail.json()["has_sujet_markdown"])
        self.assertFalse(detail.json()["has_rapport_markdown"])
        self.assertTrue(detail.json()["copies"][0]["a_texte"])
        self.assertNotIn("contenu", detail.json()["copies"][0])

    def test_cache_control_public(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertIn("public", r.headers.get("Cache-Control", ""))


def _presence(**actifs: bool) -> dict[str, bool]:
    drapeaux = {
        "sujet_md": False,
        "sujet_pdf": False,
        "rapport_md": False,
        "rapport_pdf": False,
        "copie_md": False,
        "copie_pdf": False,
        "corrige_brut_pdf": False,
        "corrige_brut_tex": False,
        "corrige_guide_pdf": False,
        "corrige_guide_tex": False,
        "sujet_tex": False,
    }
    drapeaux.update(actifs)
    return drapeaux


class DrapeauxStoreTests(AvecFront, TestCase):
    """Les drapeaux lisent la colonne `presence`. Liste et détail ne listent pas R2."""

    def setUp(self):
        self.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug="x-ens_mp_maths-a_2024",
            sujet_url="https://banque.example/sujet-2024.pdf",
            rapport_url="https://banque.example/rapport-2024.pdf",
            presence=_presence(sujet_pdf=True, rapport_md=True, copie_md=True),
        )
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2025,
            slug="x-ens_mp_maths-a_2025",
            sujet_url="https://banque.example/sujet-2025.pdf",
            presence=_presence(sujet_md=True),
        )

    def test_fichiers_presents_levent_les_drapeaux_de_cette_epreuve(self):
        with (
            patch(
                "catalog.document_store.LocalDocumentStore.lister",
                side_effect=AssertionError("liste"),
            ),
            patch(
                "catalog.document_store.R2DocumentStore.lister",
                side_effect=AssertionError("liste R2"),
            ),
        ):
            detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/").json()
        self.assertFalse(detail["has_sujet_markdown"])
        self.assertTrue(detail["has_sujet_pdf"])
        self.assertTrue(detail["has_rapport_markdown"])
        self.assertFalse(detail["has_rapport_pdf"])
        self.assertTrue(detail["has_copie_markdown"])
        self.assertFalse(detail["has_copie_pdf"])
        self.assertEqual(detail["nb_copies"], 1)
        self.assertEqual(detail["copies"], [])
        self.assertEqual(detail["sujet_url"], "https://banque.example/sujet-2024.pdf")

        autre = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2025/").json()
        self.assertTrue(autre["has_sujet_markdown"])
        self.assertFalse(autre["has_sujet_pdf"])
        self.assertFalse(autre["has_rapport_markdown"])
        self.assertFalse(autre["has_copie_markdown"])
        self.assertEqual(autre["nb_copies"], 0)

    def test_copie_en_base_n_est_pas_comptee_deux_fois(self):
        self.ep.presence = _presence(copie_md=True, copie_pdf=True)
        self.ep.save(update_fields=["presence"])
        GeneratedCopy.objects.create(
            epreuve=self.ep, provider="opus", model="m", contenu="# en base"
        )
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/").json()
        self.assertEqual(detail["nb_copies"], 1)
        self.assertTrue(detail["copies"][0]["a_texte"])
        self.assertNotIn("contenu", detail["copies"][0])
        texte = self.client.get(
            f"/api/catalog/epreuves/x-ens_mp_maths-a_2024/texte/copie-{detail['copies'][0]['id']}"
        )
        self.assertEqual(texte.content.decode(), "# en base")
        self.assertTrue(detail["has_copie_markdown"])
        self.assertTrue(detail["has_copie_pdf"])

    def test_extension_markdown(self):
        self.ep.presence = _presence(sujet_md=True)
        self.ep.save(update_fields=["presence"])
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/").json()
        self.assertTrue(detail["has_sujet_markdown"])
        self.assertFalse(detail["has_sujet_pdf"])

    def test_liste_et_detail_ne_listent_pas_le_store(self):
        with (
            patch(
                "catalog.document_store.LocalDocumentStore.lister",
                side_effect=AssertionError("liste"),
            ),
            patch(
                "catalog.document_store.R2DocumentStore.lister",
                side_effect=AssertionError("liste R2"),
            ),
        ):
            liste = self.client.get("/api/catalog/epreuves/")
            detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/")
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(detail.status_code, 200)
        self.assertTrue(detail.json()["has_sujet_pdf"])
        self.assertFalse(detail.json()["has_sujet_markdown"])

    def test_presence_nulle_relit_le_store(self):
        """Avant la première synchro, un fichier du store n'est pas affiché absent."""
        from django.core.cache import cache
        from django.test import override_settings

        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        racine = Path(tmp.name)
        chemin = racine / "annales" / "x-ens_mp_maths-a_2024" / "sujet.pdf"
        chemin.parent.mkdir(parents=True)
        chemin.write_bytes(b"%PDF-1.4")
        (racine / "annales" / "x-ens_mp_maths-a_2024" / "rapport.md").write_text(
            "# Rapport\n", encoding="utf-8"
        )
        self.ep.presence = None
        self.ep.save(update_fields=["presence"])
        ctx = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine)
        ctx.enable()
        self.addCleanup(ctx.disable)
        cache.clear()
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/").json()
        self.assertTrue(detail["has_sujet_pdf"])
        self.assertTrue(detail["has_rapport_markdown"])
        self.assertFalse(detail["has_sujet_markdown"])
        resultats = self.client.get("/api/catalog/epreuves/").json()["results"]
        liste = {ligne["slug"]: ligne for ligne in resultats}
        self.assertTrue(liste["x-ens_mp_maths-a_2024"]["has_sujet_pdf"])
        self.assertTrue(liste["x-ens_mp_maths-a_2025"]["has_sujet_markdown"])

    def test_liste_ne_fait_pas_une_requete_sql_par_fichier(self):
        with self.assertNumQueries(2):
            r = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(r.status_code, 200)
        par_slug = {ligne["slug"]: ligne for ligne in r.json()["results"]}
        self.assertFalse(par_slug["x-ens_mp_maths-a_2024"]["has_sujet_markdown"])
        self.assertTrue(par_slug["x-ens_mp_maths-a_2024"]["has_sujet_pdf"])
        self.assertTrue(par_slug["x-ens_mp_maths-a_2025"]["has_sujet_markdown"])
        self.assertFalse(par_slug["x-ens_mp_maths-a_2025"]["has_sujet_pdf"])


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


class UrlsOfficiellesTests(AvecFront, TestCase):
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

    def test_drapeaux_suivent_l_url_du_registre(self):
        """Drapeaux faux et URL vides en base : l'API dit vrai dès que le registre a l'URL."""
        ExamContext.objects.filter(pk=self.ep.pk).update(has_sujet=False, has_rapport=False)
        ligne = self.client.get("/api/catalog/epreuves/", {"matiere": "Maths A"}).json()
        ligne = ligne["results"][0]
        self.assertTrue(ligne["has_sujet"])
        self.assertTrue(ligne["has_rapport"])
        fiche = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/").json()
        self.assertTrue(fiche["has_sujet"])
        self.assertTrue(fiche["has_rapport"])

    def test_drapeaux_faux_sans_url_ni_registre(self):
        ExamContext.objects.create(
            concours="Banque fictive",
            filiere="MP",
            matiere="Matière fictive",
            annee=2026,
            slug="banque-fictive_mp_matiere-fictive_2026",
        )
        r = self.client.get("/api/catalog/epreuves/banque-fictive_mp_matiere-fictive_2026/")
        self.assertEqual(r.status_code, 200)
        self.assertFalse(r.json()["has_sujet"])
        self.assertFalse(r.json()["has_rapport"])
        self.assertIsNone(r.json()["sujet_url"])

    def test_rapport_2026_redirige_vers_la_banque(self):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2026,
            slug="x-ens_mp_maths-a_2026",
            has_sujet=True,
        )
        # Rapport 2026 publié par l'X (relevé le 2026-11-10) : redirection comme le sujet.
        rapport = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2026/rapport")
        self.assertEqual(rapport.status_code, 302)
        self.assertIn("polytechnique.edu", rapport["Location"])
        sujet = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2026/sujet")
        self.assertEqual(sujet.status_code, 302)
        self.assertIn("polytechnique.edu", sujet["Location"])


class SeedDemoTests(AvecFront, TestCase):
    """Le contenu de démonstration versionné rend le site testable de bout en bout."""

    def test_seed_puis_reseed_idempotent(self):
        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 4)

        maths = ExamContext.objects.get(slug="demo_mp_maths-a_2024")
        types = {c.type for c in maths.copies.all()}
        self.assertEqual(types, {"corrigé", "copie IA"})
        natures = sorted(maths.copies.values_list("nature", flat=True))
        self.assertEqual(natures, ["copie", "copie", "corrige_brut", "corrige_guide"])
        guide = maths.copies.get(nature="corrige_guide")
        for marque in ("[!INDICATION]", "#### Solution", "[!METHODE]", "[!PIEGE]"):
            self.assertIn(marque, guide.contenu)
        self.assertIn("Revue", guide.analyse)

        call_command("seed_demo")
        self.assertEqual(ExamContext.objects.count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 4)

    def test_demo_lisible(self):
        """Le semis de démo est consultable : c'est le catalogue local du front."""
        call_command("seed_demo")
        liste = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(liste.json()["count"], 2)
        detail = self.client.get("/api/catalog/epreuves/demo_mp_maths-a_2024/")
        self.assertEqual(detail.status_code, 200)
        corps = detail.json()
        self.assertTrue(corps["has_corrige"])
        self.assertTrue(corps["has_corrige_brut"])
        self.assertTrue(corps["has_corrige_guide"])
        self.assertEqual(corps["nb_copies"], 2)
        self.assertEqual(len(corps["copies"]), 4)
        self.assertEqual(
            sorted(c["nature"] for c in corps["copies"]),
            ["copie", "copie", "corrige_brut", "corrige_guide"],
        )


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


class CatalogueVideTests(AvecFront, TestCase):
    def test_liste_vide(self):
        r = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["count"], 0)
        self.assertEqual(r.json()["results"], [])


class AnnalesDossiersTests(SimpleTestCase):
    def test_libelles_stables(self):
        from catalog.annales_dossiers import analyser_nom

        attendu = {
            "x-ens_mp_maths_2022": ("X-ENS", "MP", "Maths A", 2022, "x-ens_mp_maths-a_2022"),
            "x-ens_mp_maths-a_2022": ("X-ENS", "MP", "Maths A", 2022, "x-ens_mp_maths-a_2022"),
            "x_mp_physique_2018": ("X", "MP", "Physique", 2018, "x_mp_physique_2018"),
            "ccinp_bcpst_physique_2019": (
                "CCINP",
                "BCPST",
                "Physique",
                2019,
                "ccinp_bcpst_physique_2019",
            ),
            "centrale-supelec_mp_maths-1_2023": (
                "Centrale-Supélec",
                "MP",
                "Maths 1",
                2023,
                "centrale-supelec_mp_maths-1_2023",
            ),
            "mines-ponts_pc_maths_2021": (
                "Mines-Ponts",
                "PC",
                "Maths",
                2021,
                "mines-ponts_pc_maths_2021",
            ),
            "agro-veto_bcpst_physique_2016": (
                "Agro-Véto",
                "BCPST",
                "Physique",
                2016,
                "agro-veto_bcpst_physique_2016",
            ),
            "banque-pt_pt_maths_2020": (
                "Banque PT",
                "PT",
                "Maths",
                2020,
                "banque-pt_pt_maths_2020",
            ),
            "e3a-polytech_mp_info-a_2024": (
                "e3a-Polytech",
                "MP",
                "Info A",
                2024,
                "e3a-polytech_mp_info-a_2024",
            ),
            "ats_ats_maths_2014": ("ATS", "ATS", "Maths", 2014, "ats_ats_maths_2014"),
            "g2e_bcpst_maths_2017": ("G2E", "BCPST", "Maths", 2017, "g2e_bcpst_maths_2017"),
            "centrale_mp_maths-1_2022": (
                "Centrale",
                "MP",
                "Maths 1",
                2022,
                "centrale_mp_maths-1_2022",
            ),
            "mines_tb_physique_2015": ("Mines", "TB", "Physique", 2015, "mines_tb_physique_2015"),
        }
        for nom, identite in attendu.items():
            self.assertEqual(analyser_nom(nom), identite, nom)

    def test_noms_hors_motif(self):
        from catalog.annales_dossiers import analyser_nom

        hors = (
            "_autres-banques",
            "x-ens_inter-ens",
            "x_mp_info",
            "README.md",
            "x-ens_mp_maths",
        )
        for nom in hors:
            self.assertIsNone(analyser_nom(nom), nom)

    def test_deux_orthographes_maths_a_une_seule_ligne(self):
        from catalog.annales_dossiers import planifier

        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            brut = racine / "x-ens_mp_maths_2022"
            canon = racine / "x-ens_mp_maths-a_2022"
            brut.mkdir()
            canon.mkdir()
            (brut / "sujet.pdf").write_bytes(b"")
            (canon / "rapport.md").write_bytes(b"")
            lignes, ignores = planifier(racine)
            self.assertEqual(ignores, [])
            self.assertEqual(len(lignes), 1)
            self.assertEqual(lignes[0].slug, "x-ens_mp_maths-a_2022")
            self.assertEqual(lignes[0].matiere, "Maths A")
            self.assertTrue(lignes[0].has_sujet)
            self.assertTrue(lignes[0].has_rapport)

    def test_epreuve_commune_une_ligne_par_filiere(self):
        """Dossier d'épreuve commune (filière composée du registre) : une fiche par filière,
        jamais de fiche composite ; un dossier par filière déjà présent s'y cumule."""
        from catalog.annales_dossiers import planifier

        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            commune = racine / "mines-ponts_mp-pc-psi_informatique-commune_2024"
            propre = racine / "mines-ponts_pc_informatique-commune_2024"
            commune.mkdir()
            propre.mkdir()
            (commune / "sujet.pdf").write_bytes(b"")
            (propre / "rapport.pdf").write_bytes(b"")
            lignes, _ = planifier(racine)
            self.assertEqual(
                [(ligne.slug, ligne.filiere) for ligne in lignes],
                [
                    ("mines-ponts_mp_informatique-commune_2024", "MP"),
                    ("mines-ponts_pc_informatique-commune_2024", "PC"),
                    ("mines-ponts_psi_informatique-commune_2024", "PSI"),
                ],
            )
            pc = lignes[1]
            self.assertTrue(pc.has_sujet and pc.has_rapport)
            self.assertEqual(len(pc.dossiers), 2)
            self.assertFalse(lignes[0].has_rapport)


class IngestAnnalesDossiersTests(AvecFront, TestCase):
    def _poser(self, racine: Path) -> None:
        maths = racine / "x-ens_mp_maths_2022"
        maths.mkdir()
        (maths / "README.md").write_text("pas un sujet", encoding="utf-8")
        (maths / "2022_MP_SUJET_MATHS_A_X.pdf").write_bytes(b"")
        ccinp = racine / "ccinp_mp_physique_2019"
        ccinp.mkdir()
        (ccinp / "rapport.pdf").write_bytes(b"")
        (racine / "_autres-banques").mkdir()
        (racine / "x-ens_inter-ens").mkdir()
        (racine / "x_mp_info").mkdir()
        (racine / "README.md").write_text("index", encoding="utf-8")

    def test_dry_run_affiche_le_plan_sans_ecrire(self):
        from io import StringIO

        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            self._poser(racine)
            out = StringIO()
            call_command("ingest_annales", "--dir", str(racine), "--dry-run", stdout=out)
            texte = out.getvalue()
            self.assertIn("x-ens_mp_maths-a_2022", texte)
            self.assertIn("X-ENS MP Maths A 2022", texte)
            self.assertIn("ccinp_mp_physique_2019", texte)
            self.assertIn("CCINP MP Physique 2019", texte)
            self.assertIn("[skip] x-ens_inter-ens", texte)
            self.assertIn("[skip] _autres-banques", texte)
            self.assertIn("Rien n'a été écrit.", texte)
            self.assertEqual(ExamContext.objects.count(), 0)

    def test_upsert_maths_a_et_ccinp_dans_la_liste(self):

        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            self._poser(racine)
            ExamContext.objects.create(
                concours="X-ENS",
                filiere="MP",
                matiere="Maths A",
                annee=2022,
                slug="x-ens_mp_maths-a_2022",
                sujet_url="https://exemple.test/sujet.pdf",
                rapport_url="https://exemple.test/rapport.pdf",
                has_sujet=True,
                has_rapport=True,
            )
            call_command("ingest_annales", "--dir", str(racine))
            self.assertEqual(ExamContext.objects.filter(annee=2022).count(), 1)
            maths = ExamContext.objects.get(slug="x-ens_mp_maths-a_2022")
            self.assertEqual(maths.concours, "X-ENS")
            self.assertEqual(maths.filiere, "MP")
            self.assertEqual(maths.matiere, "Maths A")
            self.assertTrue(maths.has_sujet)
            self.assertFalse(maths.has_rapport)
            self.assertEqual(maths.sujet_url, "https://exemple.test/sujet.pdf")
            self.assertEqual(maths.rapport_url, "https://exemple.test/rapport.pdf")
            self.assertFalse(ExamContext.objects.filter(slug="x-ens_mp_maths_2022").exists())

            ccinp = ExamContext.objects.get(slug="ccinp_mp_physique_2019")
            self.assertEqual(ccinp.concours, "CCINP")
            self.assertEqual(ccinp.filiere, "MP")
            self.assertEqual(ccinp.matiere, "Physique")
            self.assertFalse(ccinp.has_sujet)
            self.assertTrue(ccinp.has_rapport)
            self.assertEqual(ccinp.sujet_url, "")

            call_command("ingest_annales", "--dir", str(racine))
            self.assertEqual(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2022").count(), 1)
            self.assertEqual(ExamContext.objects.filter(slug="ccinp_mp_physique_2019").count(), 1)

            slugs = set(ExamContext.objects.all().values_list("slug", flat=True))
            self.assertIn("ccinp_mp_physique_2019", slugs)
            liste = self.client.get(
                "/api/catalog/epreuves/",
                {"concours": "ccinp", "filiere": "MP", "matiere": "Physique", "annee": "2019"},
            )
            self.assertEqual(liste.json()["count"], 1)
            self.assertEqual(liste.json()["results"][0]["slug"], "ccinp_mp_physique_2019")
            detail = self.client.get("/api/catalog/epreuves/ccinp_mp_physique_2019/")
            self.assertEqual(detail.status_code, 200)
            self.assertEqual(detail.json()["concours"], "CCINP")

    def test_repertoire_absent(self):
        from django.core.management.base import CommandError

        with self.assertRaises(CommandError):
            call_command("ingest_annales", "--dir", "/tmp/bellecopie-annales-absentes")


class IngestAnnalesV1Tests(AvecFront, TestCase):
    def test_uniquement_maths_a_x_ens(self):
        call_command("ingest_annales", "--sans-registre")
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
        self.assertTrue(y2026.has_rapport)
        self.assertIn("polytechnique.edu", y2026.rapport_url)

        # Idempotent, et la lecture API sert l'URL stockée.
        call_command("ingest_annales", "--sans-registre")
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


class AliasSlugEpreuveTests(AvecFront, TestCase):
    """Résolution des anciens slugs X/X-ENS vers la fiche canonique."""

    def setUp(self):
        self.maths_b = ExamContext.objects.create(
            concours="x",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug="x_mp_maths-b_2025",
            has_sujet=True,
        )
        # Orpheline encore en base (CdC : pas de delete avant redirects testés).
        ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug="x-ens_mp_maths-b_2025",
        )
        self.maths_pc = ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="maths-pc",
            annee=2025,
            slug="x-ens_pc_maths-pc_2025",
            has_sujet=True,
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="maths",
            annee=2025,
            slug="x-ens_pc_maths_2025",
        )
        self.phys_a = ExamContext.objects.create(
            concours="x",
            filiere="pc",
            matiere="physique-a",
            annee=2025,
            slug="x_pc_physique-a_2025",
            has_sujet=True,
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="physique-a",
            annee=2025,
            slug="x-ens_pc_physique-a_2025",
        )

    def test_anciens_slugs_renvoient_la_fiche_canonique(self):
        cas = [
            ("x-ens_mp_maths-b_2025", "x_mp_maths-b_2025"),
            ("x-ens_pc_maths_2025", "x-ens_pc_maths-pc_2025"),
            ("x-ens_pc_physique-a_2025", "x_pc_physique-a_2025"),
        ]
        for ancien, canon in cas:
            with self.subTest(ancien=ancien):
                r = self.client.get(f"/api/catalog/epreuves/{ancien}/")
                self.assertEqual(r.status_code, 200)
                self.assertEqual(r.json()["slug"], canon)

    def test_slug_canonique_reste_direct(self):
        r = self.client.get("/api/catalog/epreuves/x_mp_maths-b_2025/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["slug"], "x_mp_maths-b_2025")

    def test_epreuve_par_slug_resout_avant_la_ligne_orpheline(self):
        from catalog.views import epreuve_par_slug

        qs = ExamContext.objects.all()
        self.assertEqual(epreuve_par_slug(qs, "x-ens_mp_maths-b_2025").slug, "x_mp_maths-b_2025")
        self.assertEqual(epreuve_par_slug(qs, "x-ens_pc_maths_2025").slug, "x-ens_pc_maths-pc_2025")
        self.assertEqual(
            epreuve_par_slug(qs, "x-ens_pc_physique-a_2025").slug, "x_pc_physique-a_2025"
        )
        self.assertEqual(epreuve_par_slug(qs, "x_mp_maths-b_2025").slug, "x_mp_maths-b_2025")
