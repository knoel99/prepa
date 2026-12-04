"""Exports PDF et LaTeX des corrigés publiés : clés R2, service, drapeaux du catalogue."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings

from catalog.client_front import AvecFront
from catalog.document_store import CleInvalide, exiger_cle_publiee
from catalog.models import ExamContext, GeneratedCopy, NatureCopie
from catalog.publication import plan_canonique
from catalog.sync_corriges import creer_corriges_absents, etags_corriges, rafraichir_corriges
from catalog.sync_r2 import lire_objets
from catalog.test_corriges import SLUG_DEMO, _copier_demo
from catalog.test_sync_corriges import FauxClient

COMMUN = "centrale-supelec_mp-mpi_maths-1_2026"


def _flux(reponse) -> bytes:
    return b"".join(reponse.streaming_content)


def _exports(dossier: Path, slug: str) -> None:
    for nature in ("brut", "guide"):
        (dossier / f"corrige-{nature}_{slug}.pdf").write_bytes(b"%PDF-1.5 " + nature.encode())
        (dossier / f"corrige-{nature}_{slug}.tex").write_text(
            f"\\documentclass{{article}} % {nature} é\n", encoding="utf-8"
        )


def _corrige_commun(dossier: Path) -> None:
    meta = {
        "slug": COMMUN,
        "epreuve": {
            "concours": "Centrale-Supélec",
            "filiere": "MP-MPI",
            "matiere": "Maths 1",
            "annee": 2026,
        },
        "sorties": {
            "corrige_brut": f"corrige-brut_{COMMUN}.md",
            "corrige_guide": f"corrige-guide_{COMMUN}.md",
        },
    }
    (dossier / f"corrige_{COMMUN}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
    for nature in ("brut", "guide"):
        (dossier / f"corrige-{nature}_{COMMUN}.md").write_text("# c\n", encoding="utf-8")


class PublicationExportsTests(SimpleTestCase):
    def _plan(self, corriges: Path) -> dict[str, str]:
        envois, ignores = plan_canonique(
            annales_dir=None, copies_dir=None, programmes_dir=None, corriges_dir=corriges
        )
        self.assertEqual(ignores, [])
        return {envoi.cle: envoi.chemin.name for envoi in envois}

    def test_pdf_et_tex_a_cote_du_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            corriges = _copier_demo(Path(tmp) / "corriges")
            _exports(corriges, SLUG_DEMO)
            cles = self._plan(corriges)
        for nature in ("brut", "guide"):
            for ext in ("md", "pdf", "tex"):
                self.assertEqual(
                    cles[f"corriges/{SLUG_DEMO}/{nature}.{ext}"],
                    f"corrige-{nature}_{SLUG_DEMO}.{ext}",
                )

    def test_sans_export_rien_de_plus(self):
        with tempfile.TemporaryDirectory() as tmp:
            corriges = _copier_demo(Path(tmp) / "corriges")
            cles = self._plan(corriges)
        self.assertFalse([cle for cle in cles if cle.endswith((".pdf", ".tex"))])

    def test_epreuve_commune_suit_les_fiches_par_filiere(self):
        with tempfile.TemporaryDirectory() as tmp:
            corriges = Path(tmp)
            _corrige_commun(corriges)
            _exports(corriges, COMMUN)
            cles = self._plan(corriges)
        for sg in (COMMUN, "centrale-supelec_mp_maths-1_2026", "centrale-supelec_mpi_maths-1_2026"):
            self.assertEqual(cles[f"corriges/{sg}/guide.pdf"], f"corrige-guide_{COMMUN}.pdf")
            self.assertEqual(cles[f"corriges/{sg}/brut.tex"], f"corrige-brut_{COMMUN}.tex")
        # Le Markdown reste sous le slug composite (les fiches le lisent en base).
        self.assertNotIn("corriges/centrale-supelec_mp_maths-1_2026/brut.md", cles)

    def test_cles_publiees(self):
        for ext in ("pdf", "tex", "md"):
            self.assertEqual(
                exiger_cle_publiee(f"corriges/{SLUG_DEMO}/brut.{ext}"),
                f"corriges/{SLUG_DEMO}/brut.{ext}",
            )
        for interdite in (
            f"corriges/{SLUG_DEMO}/revue.pdf",
            f"corriges/{SLUG_DEMO}/brut.log",
            f"corriges/{SLUG_DEMO}/figures/a.pdf",
        ):
            with self.assertRaises(CleInvalide):
                exiger_cle_publiee(interdite)


class PublicationEtendueTests(TestCase):
    def test_informatique_a_garde_la_meme_edition_sur_mp_et_mpi(self):
        historique = "x-ens_mp_informatique-a_2026"
        commune = "x-ens_mp-mpi_informatique-a_2026"
        mpi = "x-ens_mpi_informatique-a_2026"
        ep = {"concours": "X-ENS", "filiere": "MP", "matiere": "Informatique A", "annee": 2026}
        fiche = ExamContext.objects.create(slug=historique, **ep)
        for mode in ("brut", "guide"):
            GeneratedCopy.objects.create(
                epreuve=fiche,
                nature=f"corrige_{mode}",
                provider="claude-code",
                contenu="Ancienne édition MP",
                meta={"epreuve": ep, "slug": historique, "r2_etag": "ancien"},
            )

        with tempfile.TemporaryDirectory() as tmp:
            racine = Path(tmp)
            dossier = racine / "public" / "2026" / "x-ens" / historique
            (dossier / "figures").mkdir(parents=True)
            (dossier / "figures/schema.svg").write_text("<svg/>")
            (dossier / "meta.json").write_text(
                json.dumps({"slug": historique, "epreuve": dict(ep, filiere="MP-MPI")})
            )
            for mode in ("brut", "guide"):
                (dossier / f"{mode}.md").write_text(
                    f"# Nouvelle édition {mode}\n"
                    "![Figure](figures/schema.svg)\n[Original](figures/schema.svg)"
                )
                (dossier / f"{mode}.pdf").write_bytes(b"%PDF-1.5")
                (dossier / f"{mode}.tex").write_text(mode)
            convertisseur = (
                Path(__file__).resolve().parents[3] / "outils/depot-public/vers_publication.py"
            )
            plat = racine / "plat"
            subprocess.run(
                [sys.executable, "-I", convertisseur, racine / "public", plat],
                check=True,
                capture_output=True,
            )
            envois, ignores = plan_canonique(
                annales_dir=None, copies_dir=None, programmes_dir=None, corriges_dir=plat
            )
            self.assertEqual(ignores, [])
            cles = {e.cle: e.chemin for e in envois}
            for mode in ("brut", "guide"):
                for ext in ("pdf", "tex"):
                    self.assertEqual(
                        cles[f"corriges/{historique}/{mode}.{ext}"],
                        cles[f"corriges/{mpi}/{mode}.{ext}"],
                    )
                self.assertEqual(
                    cles[f"corriges/{historique}/{mode}.md"], cles[f"corriges/{commune}/{mode}.md"]
                )
                self.assertNotIn(f"corriges/{mpi}/{mode}.md", cles)
            self.assertIn(f"corriges/{historique}/figures/schema.svg", cles)
            client = FauxClient(
                {k: ("nouveau", p.read_text()) for k, p in cles.items() if k.endswith(".md")}
            )
            etags = etags_corriges(lire_objets(client, "seau", "corriges"))
            rafraichir_corriges(client, "seau", etags)
            creer_corriges_absents(client, "seau", etags)
            for slug in (historique, mpi):
                for mode in ("brut", "guide"):
                    ligne = GeneratedCopy.objects.get(epreuve__slug=slug, nature=f"corrige_{mode}")
                    self.assertEqual(
                        ligne.contenu,
                        f"# Nouvelle édition {mode}\n"
                        f"![Figure](/figures/corriges/{historique}/schema.svg)\n"
                        f"[Original](/figures/corriges/{historique}/schema.svg)",
                    )
            client.lectures.clear()
            rafraichir_corriges(client, "seau", etags)
            creer_corriges_absents(client, "seau", etags)
            self.assertEqual(client.lectures, [])


class VueExportsTests(AvecFront, SimpleTestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        racine = Path(tmp.name)
        dossier = racine / "corriges" / SLUG_DEMO
        dossier.mkdir(parents=True)
        (dossier / "brut.pdf").write_bytes(b"%PDF-1.5 brut")
        (dossier / "guide.tex").write_text("\\section{Présentation}\n", encoding="utf-8")
        ctx = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine)
        ctx.enable()
        self.addCleanup(ctx.disable)

    def test_pdf_en_ligne_nomme(self):
        r = self.client.get(f"/api/catalog/documents/corriges/{SLUG_DEMO}/brut.pdf")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertIn("inline", r["Content-Disposition"])
        self.assertIn(f"corrige-brut_{SLUG_DEMO}.pdf", r["Content-Disposition"])
        self.assertEqual(r["X-Robots-Tag"], "noindex")
        self.assertEqual(_flux(r), b"%PDF-1.5 brut")

    def test_source_latex_en_texte(self):
        r = self.client.get(f"/api/catalog/documents/corriges/{SLUG_DEMO}/guide.tex")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "text/plain; charset=utf-8")
        self.assertEqual(
            r["Content-Disposition"], f'inline; filename="corrige-guide_{SLUG_DEMO}.tex"'
        )
        self.assertEqual(r["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r.content.decode(), "\\section{Présentation}\n")

    def test_absent_404(self):
        r = self.client.get(f"/api/catalog/documents/corriges/{SLUG_DEMO}/guide.pdf")
        self.assertEqual(r.status_code, 404)


class DrapeauxExportsTests(AvecFront, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_a_2022",
            presence={
                "corrige_brut_pdf": True,
                "corrige_brut_tex": True,
                "corrige_guide_pdf": True,
                "corrige_guide_tex": False,
            },
        )
        cls.autre = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths B", annee=2022, slug="x_mp_b_2022"
        )
        for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE):
            GeneratedCopy.objects.create(
                epreuve=cls.ep, provider="claude-code", model="m", contenu="c", nature=nature
            )

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        racine = Path(tmp.name)
        dossier = racine / "corriges" / "x-ens_mp_a_2022"
        dossier.mkdir(parents=True)
        for nom in ("brut.pdf", "brut.tex", "guide.pdf"):
            (dossier / nom).write_bytes(b"x")
        ctx = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine)
        ctx.enable()
        self.addCleanup(ctx.disable)
        cache.clear()
        self.addCleanup(cache.clear)

    def test_drapeaux_d_export_par_fiche(self):
        a, b = (
            self.client.get(f"/api/catalog/epreuves/{slug}/").json()
            for slug in ("x-ens_mp_a_2022", "x_mp_b_2022")
        )
        self.assertTrue(a["has_corrige_brut_pdf"])
        self.assertTrue(a["has_corrige_brut_tex"])
        self.assertTrue(a["has_corrige_guide_pdf"])
        self.assertFalse(a["has_corrige_guide_tex"])
        for champ in (
            "has_corrige_brut_pdf",
            "has_corrige_brut_tex",
            "has_corrige_guide_pdf",
            "has_corrige_guide_tex",
        ):
            self.assertFalse(b[champ])

    def test_detail(self):
        r = self.client.get("/api/catalog/epreuves/x-ens_mp_a_2022/")
        self.assertTrue(r.json()["has_corrige_guide_pdf"])
        self.assertFalse(r.json()["has_corrige_guide_tex"])
