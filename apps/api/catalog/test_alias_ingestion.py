"""Alias HEC → BCE appliqué par la pipeline locale, comme par la synchro R2.

`ingest_catalog` (méta d'un corrigé ou d'une copie dont `epreuve.concours` vaut « HEC »)
et `ingest_annales --dir` (dossier `hec_ecg_…_2025`) passent par
`alias_identite.libelles_canoniques` : ils nourrissent la fiche BCE et ne recréent pas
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


class IngestAnnalesDirAliasTests(TestCase):
    def test_dossier_hec_nourrit_la_fiche_bce(self):
        bce = ExamContext.objects.create(
            slug=SLUG_BCE,
            concours="BCE",
            filiere="ECG",
            matiere="Maths approfondies (ESSEC-HEC)",
            annee=2025,
        )
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp) / "hec_ecg_maths-approfondies_2025"
            dossier.mkdir()
            (dossier / "sujet.pdf").write_bytes(b"%PDF-1.4")
            call_command("ingest_annales", "--dir", tmp, stdout=StringIO())

        self.assertEqual(ExamContext.objects.count(), 1)
        _sans_hec(self)
        bce.refresh_from_db()
        self.assertEqual(bce.matiere, "Maths approfondies (ESSEC-HEC)")
        self.assertTrue(bce.has_sujet)

    def test_dossier_hec_management_va_en_ect(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "hec_ecg_management_2025").mkdir()
            call_command("ingest_annales", "--dir", tmp, stdout=StringIO())
        _sans_hec(self)
        fiche = ExamContext.objects.get()
        self.assertEqual(fiche.slug, "bce_ect_management-hec_2025")
        self.assertEqual((fiche.concours, fiche.filiere), ("BCE", "ECT"))
