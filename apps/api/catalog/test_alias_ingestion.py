"""Alias HEC → BCE appliqué par la pipeline locale, comme par la synchro R2.

`ingest_catalog` (méta d'un corrigé ou d'une copie dont `epreuve.concours` vaut « HEC »)
passe par `alias_identite.libelles_canoniques` : il nourrit la fiche BCE et ne recrée pas
une fiche HEC supprimée par la migration 0014.
"""

from __future__ import annotations

import json
import tempfile
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from catalog.alias_identite import libelles_canoniques
from catalog.models import ExamContext, GeneratedCopy

SLUG_BCE = "bce_ecg_maths-approfondies-essec-hec_2025"
EPREUVE_HEC = {
    "concours": "HEC",
    "filiere": "ECG",
    "matiere": "Maths approfondies",
    "annee": 2025,
}


def _sans_hec(test: TestCase) -> None:
    test.assertFalse(ExamContext.objects.filter(concours__iexact="hec").exists())
    test.assertFalse(ExamContext.objects.filter(slug__startswith="hec_").exists())


class LibellesCanoniquesTests(TestCase):
    def test_hec_vers_bce_avec_libelles_du_registre(self):
        self.assertEqual(
            libelles_canoniques("HEC", "ECG", "Maths approfondies", 2025),
            ("BCE", "ECG", "Maths approfondies (ESSEC-HEC)"),
        )
        self.assertEqual(
            libelles_canoniques("HEC", "ECG", "Management", 2025),
            ("BCE", "ECT", "Management (HEC)"),
        )

    def test_informatique_2010_conserve_les_deux_concours(self):
        from catalog.fiches import epreuve_par_slug
        from catalog.sync_r2 import appliquer_alias_identite, decouper

        for concours, matiere, identifiant in (
            ("ENS", "Informatique", "ens_mp_informatique_2010"),
            ("X", "Informatique (option)", "x_mp_informatique-option_2010"),
            ("X-ENS", "Informatique A", "x-ens_mp_informatique-a_2010"),
        ):
            ExamContext.objects.create(
                concours=concours, matiere=matiere, filiere="MP", annee=2010, slug=identifiant
            )
        for annee, cible in (
            (2010, "ens_mp_informatique_2010"),
            (2011, "x-ens_mp_informatique-a_2011"),
        ):
            cle = f"annales/x-ens/mp/informatique-a/{annee}/sujet.pdf"
            canon = appliquer_alias_identite(decouper(cle))
            self.assertEqual((canon.slug, canon.cle), (cible, cle))
        self.assertEqual(
            libelles_canoniques("X-ENS", "MP", "Informatique A", 2010),
            ("ENS", "MP", "Informatique"),
        )
        fiches = ExamContext.objects.all()
        self.assertEqual(
            epreuve_par_slug(fiches, "x-ens_mp_informatique-a_2010").slug,
            "ens_mp_informatique_2010",
        )
        self.assertEqual(epreuve_par_slug(fiches, "x_mp_informatique-option_2010").concours, "X")

    def test_physique_2010_distingue_les_deux_ecoles(self):
        from catalog.fiches import epreuve_par_slug, url_officielle

        for concours, matiere, segment in (
            ("ENS", "Physique MPI", "ens_mp_physique-mpi_2010"),
            ("X", "Composition de physique", "x_mp_composition-de-physique_2010"),
        ):
            ExamContext.objects.create(
                concours=concours, filiere="MP", matiere=matiere, annee=2010, slug=segment
            )
        fiches = ExamContext.objects.all()
        ens = epreuve_par_slug(fiches, "x-ens_mp_physique_2010")
        polytechnique = epreuve_par_slug(fiches, "x_mp_composition-de-physique_2010")
        self.assertEqual((ens.concours, polytechnique.concours), ("ENS", "X"))
        self.assertIn("mp-sujet-physique.pdf", url_officielle(ens, "sujet"))
        self.assertIn("MP_PHYSIQUE_X_1_2010", url_officielle(polytechnique, "sujet"))
        self.assertEqual(
            libelles_canoniques("X-ENS", "MP", "Physique", 2011), ("X-ENS", "MP", "Physique")
        )

    def test_les_deux_compositions_de_polytechnique_en_2010(self):
        from bellecopie.corpus.index import slug
        from catalog.fiches import epreuve_par_slug, url_officielle

        for ordre, lettre in (("Première", "a"), ("Deuxième", "b")):
            matiere = f"{ordre} composition de mathématiques"
            fiche = ExamContext.objects.create(
                concours="X",
                filiere="MP",
                matiere=matiere,
                annee=2010,
                slug=slug("X", "MP", matiere, 2010),
                rapport_url="https://example.invalid/ancien-rapport-ens.pdf",
            )
            for banque in ("x-ens",) if lettre == "a" else ("x-ens", "x"):
                alias = f"{banque}_mp_maths-{lettre}_2010"
                self.assertEqual(epreuve_par_slug(ExamContext.objects.all(), alias), fiche)
            self.assertIn("doc-solus.fr", url_officielle(fiche, "rapport"))
        self.assertEqual(
            libelles_canoniques("X-ENS", "MP", "Maths A", 2011), ("X-ENS", "MP", "Maths A")
        )

    def test_hors_alias_inchange(self):
        self.assertEqual(
            libelles_canoniques("X-ENS", "MP", "Maths A", 2022), ("X-ENS", "MP", "Maths A")
        )


class IngestCatalogAliasTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)

    def _fiche_bce(self) -> ExamContext:
        return ExamContext.objects.create(
            slug=SLUG_BCE,
            concours="BCE",
            filiere="ECG",
            matiere="Maths approfondies (ESSEC-HEC)",
            annee=2025,
        )

    def test_corrige_hec_rattache_a_la_fiche_bce(self):
        bce = self._fiche_bce()
        d = self.racine / "corriges"
        d.mkdir()
        sg = "hec_ecg_maths-approfondies_2025"
        (d / f"corrige_brut_{sg}.md").write_text("# Corrigé brut", encoding="utf-8")
        (d / f"corrige_guide_{sg}.md").write_text("# Corrigé guidé", encoding="utf-8")
        meta = {
            "slug": sg,
            "epreuve": EPREUVE_HEC,
            "modele": {"provider": "claude-code"},
            "sorties": {
                "corrige_brut": f"corrige_brut_{sg}.md",
                "corrige_guide": f"corrige_guide_{sg}.md",
            },
        }
        (d / f"corrige_{sg}.meta.json").write_text(json.dumps(meta), encoding="utf-8")

        call_command("ingest_catalog", "--corriges-dir", str(d), stdout=StringIO())

        self.assertEqual(ExamContext.objects.count(), 1)
        _sans_hec(self)
        bce.refresh_from_db()
        self.assertEqual(bce.concours, "BCE")
        self.assertEqual(bce.matiere, "Maths approfondies (ESSEC-HEC)")
        self.assertEqual(
            set(bce.copies.values_list("nature", flat=True)), {"corrige_brut", "corrige_guide"}
        )

    def test_copie_hec_rattachee_a_la_fiche_bce(self):
        from bellecopie.generation.meta import construire_meta

        bce = self._fiche_bce()
        d = self.racine / "copies"
        d.mkdir()
        (d / "copie_hec.md").write_text("# copie IA", encoding="utf-8")
        meta = construire_meta(
            epreuve=EPREUVE_HEC,
            meta_run={"modele": {"provider": "opus", "model": "m"}},
            copie_nom="copie_hec.md",
            audit_nom=None,
            copie_caracteres=10,
            est_corrige=False,
        )
        (d / "copie_hec.meta.json").write_text(json.dumps(meta), encoding="utf-8")

        call_command("ingest_catalog", "--dir", str(d), stdout=StringIO())

        self.assertEqual(ExamContext.objects.count(), 1)
        _sans_hec(self)
        self.assertEqual(GeneratedCopy.objects.get().epreuve_id, bce.pk)

    def test_sans_fiche_bce_cree_la_fiche_bce(self):
        d = self.racine / "copies"
        d.mkdir()
        (d / "copie_hec.md").write_text("# copie IA", encoding="utf-8")
        from bellecopie.generation.meta import construire_meta

        meta = construire_meta(
            epreuve=EPREUVE_HEC,
            meta_run={"modele": {"provider": "opus", "model": "m"}},
            copie_nom="copie_hec.md",
            audit_nom=None,
            copie_caracteres=10,
            est_corrige=False,
        )
        (d / "copie_hec.meta.json").write_text(json.dumps(meta), encoding="utf-8")

        call_command("ingest_catalog", "--dir", str(d), stdout=StringIO())

        _sans_hec(self)
        self.assertEqual(ExamContext.objects.get().slug, SLUG_BCE)
