"""Corrigés brut et guidé (docs/CORRIGES.md) : modèle, migration, ingestion, API, R2.

Aucun réseau : la démo versionnée (`fixtures/demo`) sert de fixture d'ingestion.
"""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import IntegrityError, connection, transaction
from django.db.migrations.executor import MigrationExecutor
from django.test import TestCase, TransactionTestCase
from django.test.utils import captured_stderr, captured_stdout

from catalog.client_front import AvecFront
from catalog.document_store import CleInvalide, exiger_cle_publiee
from catalog.models import ExamContext, GeneratedCopy, NatureCopie
from catalog.publication import plan_canonique

DEMO = Path(__file__).resolve().parent / "fixtures" / "demo"
SLUG_DEMO = "demo_mp_maths-a_2024"
FICHIERS_DEMO = (
    "corrige_demo_mp_maths-a_2024.meta.json",
    "corrige-brut_demo_mp_maths-a_2024.md",
    "corrige-guide_demo_mp_maths-a_2024.md",
    "revue_demo_mp_maths-a_2024.md",
)


def _copier_demo(cible: Path) -> Path:
    cible.mkdir(parents=True, exist_ok=True)
    for nom in FICHIERS_DEMO:
        shutil.copy(DEMO / nom, cible / nom)
    return cible


class MigrationNatureTests(TransactionTestCase):
    """0010 : les lignes existantes passent en `copie`, la provenance est conservée."""

    avant = [("catalog", "0009_verification_et_validation")]
    apres = [("catalog", "0010_generatedcopy_nature")]

    def tearDown(self):
        executor = MigrationExecutor(connection)
        executor.loader.build_graph()
        executor.migrate(executor.loader.graph.leaf_nodes())

    def test_reprise_des_lignes(self):
        executor = MigrationExecutor(connection)
        executor.migrate(self.avant)
        anciens = executor.loader.project_state(self.avant).apps
        Epreuve = anciens.get_model("catalog", "ExamContext")
        Copie = anciens.get_model("catalog", "GeneratedCopy")
        ep = Epreuve.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug="x"
        )
        Copie.objects.create(epreuve=ep, provider="opus", model="m", contenu="a")
        Copie.objects.create(
            epreuve=ep, provider="sonnet", model="m", contenu="b", avec_rapport_jury=True
        )

        executor = MigrationExecutor(connection)
        executor.loader.build_graph()
        executor.migrate(self.apres)
        nouveaux = executor.loader.project_state(self.apres).apps
        Copie = nouveaux.get_model("catalog", "GeneratedCopy")
        lignes = {c.provider: c for c in Copie.objects.all()}
        self.assertEqual({c.nature for c in lignes.values()}, {"copie"})
        self.assertFalse(lignes["opus"].avec_rapport_jury)
        self.assertTrue(lignes["sonnet"].avec_rapport_jury)


class NatureModeleTests(TestCase):
    def setUp(self):
        self.ep = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug="x"
        )

    def test_defaut_copie_et_type(self):
        copie = GeneratedCopy.objects.create(epreuve=self.ep, provider="opus", model="m")
        self.assertEqual(copie.nature, NatureCopie.COPIE)
        self.assertEqual(copie.type, "copie IA")
        brut = GeneratedCopy.objects.create(
            epreuve=self.ep, provider="opus", model="m", nature=NatureCopie.CORRIGE_BRUT
        )
        self.assertEqual(brut.type, "corrigé")

    def test_unicite_epreuve_provider_nature(self):
        for nature in NatureCopie.values:
            GeneratedCopy.objects.create(epreuve=self.ep, provider="opus", model="m", nature=nature)
        with self.assertRaises(IntegrityError), transaction.atomic():
            GeneratedCopy.objects.create(
                epreuve=self.ep, provider="opus", model="m", nature=NatureCopie.CORRIGE_GUIDE
            )


class IngestCorrigesTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.corriges = _copier_demo(self.racine / "corriges")

    def _ingerer(self, *args):
        with captured_stdout() as sortie, captured_stderr() as erreurs:
            call_command("ingest_catalog", "--corriges-dir", str(self.corriges), *args)
        return sortie.getvalue(), erreurs.getvalue()

    def test_deux_lignes_puis_idempotent(self):
        self._ingerer()
        ep = ExamContext.objects.get(slug=SLUG_DEMO)
        lignes = {c.nature: c for c in ep.copies.all()}
        self.assertEqual(set(lignes), {"corrige_brut", "corrige_guide"})
        self.assertIn("Corrigé brut", lignes["corrige_brut"].contenu)
        self.assertIn("[!INDICATION]", lignes["corrige_guide"].contenu)
        for ligne in lignes.values():
            self.assertEqual(ligne.provider, "demo")
            self.assertIn("Revue", ligne.analyse)
            self.assertFalse(ligne.avec_rapport_jury)
            self.assertEqual(ligne.meta["questions"], 6)

        # Réexécution : mise à jour en place, aucun doublon.
        (self.corriges / "corrige-brut_demo_mp_maths-a_2024.md").write_text(
            "# brut v2\n", encoding="utf-8"
        )
        self._ingerer()
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(ExamContext.objects.count(), 1)
        self.assertEqual(ep.copies.get(nature="corrige_brut").contenu, "# brut v2\n")

    def test_dry_run_n_ecrit_rien(self):
        sortie, _ = self._ingerer("--dry-run")
        self.assertIn("[corrige_brut]", sortie)
        self.assertIn("[corrige_guide]", sortie)
        self.assertEqual(GeneratedCopy.objects.count(), 0)
        self.assertEqual(ExamContext.objects.count(), 0)

    def test_slug_recalcule_depuis_epreuve(self):
        meta_path = self.corriges / FICHIERS_DEMO[0]
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["slug"] = "faux-slug"
        meta_path.write_text(json.dumps(meta), encoding="utf-8")
        _, erreurs = self._ingerer()
        self.assertIn("faux-slug", erreurs)
        self.assertTrue(ExamContext.objects.filter(slug=SLUG_DEMO).exists())
        self.assertFalse(ExamContext.objects.filter(slug="faux-slug").exists())

    def test_coexiste_avec_la_copie_du_meme_provider(self):
        ep = ExamContext.objects.create(
            concours="Démo", filiere="MP", matiere="Maths A", annee=2024, slug=SLUG_DEMO
        )
        GeneratedCopy.objects.create(epreuve=ep, provider="demo", model="m", contenu="copie")
        self._ingerer()
        self.assertEqual(
            sorted(ep.copies.values_list("nature", flat=True)),
            ["copie", "corrige_brut", "corrige_guide"],
        )
        self.assertEqual(ep.copies.get(nature="copie").contenu, "copie")

    def test_fichier_manquant_ignore_l_autre_passe(self):
        (self.corriges / "corrige-guide_demo_mp_maths-a_2024.md").unlink()
        _, erreurs = self._ingerer()
        self.assertIn("corrige_guide absent", erreurs)
        self.assertEqual(
            list(GeneratedCopy.objects.values_list("nature", flat=True)), ["corrige_brut"]
        )

    def test_copies_dir_ignore_un_corrige_mal_range(self):
        """Une méta de corrigé publiée dans copies/ n'est pas prise pour une vieille copie."""
        copies = _copier_demo(self.racine / "copies")
        with captured_stdout(), captured_stderr():
            call_command("ingest_catalog", "--dir", str(copies))
        self.assertEqual(GeneratedCopy.objects.count(), 0)

    def test_dossier_explicite_absent(self):
        with self.assertRaises(CommandError):
            call_command("ingest_catalog", "--corriges-dir", str(self.racine / "absent"))


class ApiCorrigesTests(AvecFront, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ep = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug="x-ens_mp_a_2022"
        )
        cls.autre = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths B", annee=2022, slug="x_mp_b_2022"
        )
        GeneratedCopy.objects.create(epreuve=cls.ep, provider="opus", model="m", contenu="c")
        GeneratedCopy.objects.create(
            epreuve=cls.ep,
            provider="claude-code",
            model="m",
            contenu="b",
            nature=NatureCopie.CORRIGE_BRUT,
        )
        GeneratedCopy.objects.create(
            epreuve=cls.ep,
            provider="claude-code",
            model="m",
            contenu="g",
            nature=NatureCopie.CORRIGE_GUIDE,
        )
        GeneratedCopy.objects.create(epreuve=cls.autre, provider="opus", model="m", contenu="c")

    def test_instantane_annotations_et_requetes(self):
        with self.assertNumQueries(1):  # un select annoté, quel que soit le nombre de lignes
            r = self.client.get("/api/catalog/instantane/")
        lignes = {ligne["slug"]: ligne for ligne in r.json()["fiches"]}
        a, b = lignes["x-ens_mp_a_2022"], lignes["x_mp_b_2022"]
        self.assertTrue(a["corrige_brut"])
        self.assertTrue(a["corrige_guide"])
        self.assertTrue(a["copie_ia"])
        self.assertFalse(b["corrige_brut"])
        self.assertFalse(b["corrige_guide"])
        self.assertTrue(b["copie_ia"])

    def test_detail_annotations(self):
        a = self.client.get("/api/catalog/epreuves/x-ens_mp_a_2022/").json()
        self.assertTrue(a["has_corrige"])
        self.assertTrue(a["has_corrige_brut"])
        self.assertTrue(a["has_corrige_guide"])
        self.assertEqual(a["nb_copies"], 1)  # les corrigés publiés ne sont pas des copies
        b = self.client.get("/api/catalog/epreuves/x_mp_b_2022/").json()
        self.assertFalse(b["has_corrige"])
        self.assertFalse(b["has_corrige_brut"])
        self.assertFalse(b["has_corrige_guide"])

    def test_detail_expose_nature(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_a_2022/")
        natures = {c["nature"]: c["type"] for c in r.json()["copies"]}
        self.assertEqual(
            natures,
            {"copie": "copie IA", "corrige_brut": "corrigé", "corrige_guide": "corrigé"},
        )


class R2CorrigesTests(TestCase):
    def test_plan_canonique_cles_corriges(self):
        with tempfile.TemporaryDirectory() as tmp:
            corriges = _copier_demo(Path(tmp) / "corriges")
            envois, ignores = plan_canonique(
                annales_dir=None, copies_dir=None, programmes_dir=None, corriges_dir=corriges
            )
        cles = {envoi.cle: envoi.chemin.name for envoi in envois}
        self.assertEqual(
            cles,
            {
                f"corriges/{SLUG_DEMO}/brut.md": "corrige-brut_demo_mp_maths-a_2024.md",
                f"corriges/{SLUG_DEMO}/guide.md": "corrige-guide_demo_mp_maths-a_2024.md",
            },
        )
        self.assertEqual(ignores, [])

    def test_sync_dry_run_liste_les_corriges(self):
        with tempfile.TemporaryDirectory() as tmp:
            corriges = _copier_demo(Path(tmp) / "corriges")
            vide = Path(tmp) / "vide"
            vide.mkdir()
            with captured_stdout() as sortie:
                call_command(
                    "sync_docs_to_r2",
                    "--canonique",
                    "--annales-dir",
                    str(vide),
                    "--copies-dir",
                    str(vide),
                    "--programmes-dir",
                    str(vide),
                    "--corriges-dir",
                    str(corriges),
                    "--dry-run",
                )
        self.assertIn(f"corriges/{SLUG_DEMO}/brut.md", sortie.getvalue())
        self.assertIn(f"corriges/{SLUG_DEMO}/guide.md", sortie.getvalue())

    def test_cle_publique(self):
        self.assertEqual(
            exiger_cle_publiee(f"corriges/{SLUG_DEMO}/guide.md"), f"corriges/{SLUG_DEMO}/guide.md"
        )
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee(f"corriges/{SLUG_DEMO}/revue.md")
