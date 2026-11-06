"""Sujets transcrits en LaTeX : clés R2, présence et service de la source."""

from __future__ import annotations

import tempfile
from pathlib import Path

from django.test import SimpleTestCase

from catalog.document_store import CleInvalide, exiger_cle_publiee
from catalog.presence import presence_pour
from catalog.publication import plan_canonique

SIMPLE = "ccinp_pc_physique_2026"
COMMUN = "centrale-supelec_mp-mpi_maths-1_2026"


def _sujet(racine: Path, slug: str) -> None:
    dossier = racine / slug
    (dossier / "figures").mkdir(parents=True)
    (dossier / "sujet.tex").write_text("\\documentclass{article} é\n", encoding="utf-8")
    (dossier / "sujet.pdf").write_bytes(b"%PDF-1.5 sujet")
    (dossier / "figures" / "fig-1.pdf").write_bytes(b"%PDF-1.5 fig")


class PlanSujetsLatexTests(SimpleTestCase):
    def _plan(self, racine: Path) -> tuple[dict[str, str], list[str]]:
        envois, ignores = plan_canonique(
            annales_dir=None, copies_dir=None, programmes_dir=None, sujets_latex_dir=racine
        )
        return {envoi.cle: envoi.chemin.name for envoi in envois}, ignores

    def test_tex_et_pdf_recompile_sans_ecraser_le_sujet_officiel(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            _sujet(racine, SIMPLE)
            (racine / "preambule.tex").write_text("% commun\n", encoding="utf-8")
            plan, ignores = self._plan(racine)
        self.assertEqual(ignores, [])
        self.assertEqual(
            plan,
            {
                f"annales/{SIMPLE}/sujet.tex": "sujet.tex",
                f"annales/{SIMPLE}/sujet-latex.pdf": "sujet.pdf",
            },
        )

    def test_epreuve_commune_sous_chaque_fiche_par_filiere(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            _sujet(racine, COMMUN)
            plan, _ = self._plan(racine)
        for sg in (COMMUN, "centrale-supelec_mp_maths-1_2026", "centrale-supelec_mpi_maths-1_2026"):
            self.assertIn(f"annales/{sg}/sujet.tex", plan)
            self.assertIn(f"annales/{sg}/sujet-latex.pdf", plan)

    def test_dossier_hors_forme_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            _sujet(racine, "brouillon")
            plan, ignores = self._plan(racine)
        self.assertEqual(plan, {})
        self.assertEqual(len(ignores), 1)


class ClesSujetsLatexTests(SimpleTestCase):
    def test_cles_servables(self):
        for cle in (f"annales/{SIMPLE}/sujet.tex", f"annales/{SIMPLE}/sujet-latex.pdf"):
            self.assertEqual(exiger_cle_publiee(cle), cle)

    def test_autres_formes_refusees(self):
        for cle in (f"annales/{SIMPLE}/rapport.tex", f"annales/{SIMPLE}/figures/fig-1.pdf"):
            with self.assertRaises(CleInvalide):
                exiger_cle_publiee(cle)

    def test_presence_par_cle_exacte(self):
        cles = frozenset({f"annales/{SIMPLE}/sujet.tex"})
        self.assertTrue(presence_pour(SIMPLE, cles).sujet_tex)
        self.assertFalse(presence_pour("ccinp_psi_physique_2026", cles).sujet_tex)
