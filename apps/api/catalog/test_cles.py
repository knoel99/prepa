"""Clés hiérarchiques : correspondance des noms, et fiche qui liste sans choisir."""

from __future__ import annotations

import re
import tempfile
from pathlib import Path

from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings

from bellecopie.corpus.index import slug
from catalog.cles import (
    assembler,
    cle_pdf_fiche,
    correspondre,
    reecrire_cle_plate,
    segments_epreuve,
)
from catalog.client_front import AvecFront
from catalog.models import ExamContext, GeneratedCopy

SLUG_2022 = "x-ens_mp_maths-a_2022"
PHRASE_OPUS = "Variante opus 2022."
PHRASE_SONNET = "Variante sonnet 2022."
PHRASE_HAIKU = "Variante haiku 2022."
PHRASE_VOISINE = "Markdown voisin à ne pas lire."


class CorrespondanceTests(TestCase):
    def test_exemples_du_contrat(self):
        lignes = {
            ligne.ancien: ligne
            for ligne in correspondre(
                [
                    "corrige_x-ens_mp_maths-a_2022_opus_high.md",
                    "copie_centrale-supelec_mp-mpi_maths-1_2026_claude-code_latex.pdf",
                    "copies/x-ens_mp_maths-a_2022.md",
                ]
            )
        }
        self.assertEqual(
            lignes["corrige_x-ens_mp_maths-a_2022_opus_high.md"].cle,
            "copies/x-ens/mp/maths-a/2022/opus-high.md",
        )
        self.assertEqual(
            lignes["copie_centrale-supelec_mp-mpi_maths-1_2026_claude-code_latex.pdf"].cle,
            "copies/centrale-supelec/mp/maths-1/2026/claude-code.pdf",
        )
        # Même épreuve que la variante opus-high : la clé plate ne devient pas copie.md.
        plate = lignes["copies/x-ens_mp_maths-a_2022.md"]
        self.assertIsNone(plate.cle)
        self.assertIn("plusieurs", plate.motif)
        self.assertNotIn(
            "copies/centrale-supelec/mp/maths-1/2026/claude-code.md",
            [ligne.cle for ligne in lignes.values()],
        )
        self.assertNotIn(
            "copies/centrale-supelec/mp-mpi/maths-1/2026/claude-code.pdf",
            [ligne.cle for ligne in lignes.values()],
        )

    def test_cle_plate_seule_devient_copie(self):
        (ligne,) = correspondre(["copies/x-ens_mp_maths-a_2022.md"])
        self.assertEqual(ligne.cle, "copies/x-ens/mp/maths-a/2022/copie.md")
        self.assertEqual(ligne.motif, "copie unique")

    def test_pdf_et_md_du_meme_nom_ne_sont_pas_devines(self):
        lignes = correspondre(["data/generated/copies/copie_x-ens_mp_maths-a_2022_opus_latex.pdf"])
        self.assertEqual(
            [ligne.cle for ligne in lignes],
            ["copies/x-ens/mp/maths-a/2022/opus.pdf"],
        )

    def test_segments_suivent_le_slug(self):
        segments = segments_epreuve("X-ENS", "MP", "Maths A", 2022)
        self.assertEqual(segments, ("x-ens", "mp", "maths-a", "2022"))
        self.assertEqual("_".join(segments), slug("X-ENS", "MP", "Maths A", 2022))
        self.assertEqual(
            segments_epreuve("Centrale-Supélec", "MP-MPI", "Maths 1", 2026),
            ("centrale-supelec", "mp", "maths-1", "2026"),
        )

    def test_fixtures_demo_reellement_presentes(self):
        depot = Path(__file__).resolve().parents[3]
        demo = depot / "apps/api/catalog/fixtures/demo"
        trouves = sorted(
            chemin.relative_to(depot).as_posix()
            for chemin in demo.glob("copie_*")
            if chemin.is_file()
        )
        self.assertEqual(
            trouves,
            [
                "apps/api/catalog/fixtures/demo/copie_demo_mp_maths-a_2024_copie-ia.md",
                "apps/api/catalog/fixtures/demo/copie_demo_mp_maths-a_2024_corrige.md",
            ],
        )
        lignes = correspondre(trouves)
        self.assertEqual(
            [ligne.cle for ligne in lignes],
            [
                "copies/demo/mp/maths-a/2024/copie-ia.md",
                "copies/demo/mp/maths-a/2024/corrige.md",
            ],
        )
        self.assertTrue(all(ligne.motif == "variante" for ligne in lignes))
        self.assertNotIn("copies/demo/mp/maths-a/2024/copie.md", [ligne.cle for ligne in lignes])


class FicheVariantesTests(AvecFront, TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.ctx = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=self.racine,
        )
        self.ctx.enable()
        self.addCleanup(self.ctx.disable)
        cache.clear()
        self.avant_epreuves = ExamContext.objects.count()
        self.avant_copies = GeneratedCopy.objects.count()

    def _ecrire(self, relatif: str, contenu: str) -> None:
        chemin = self.racine / relatif
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(contenu, encoding="utf-8")

    def test_2022_liste_opus_sonnet_haiku_sans_en_choisir(self):
        cles = [f"copies/x-ens/mp/maths-a/2022/{nom}.md" for nom in ("opus", "sonnet", "haiku")]
        self._ecrire(cles[0], PHRASE_OPUS + "\n")
        self._ecrire(cles[1], PHRASE_SONNET + "\n")
        self._ecrire(cles[2], PHRASE_HAIKU + "\n")
        # Un PDF seul, et un Markdown voisin qui n'est pas dans la liste.
        self._ecrire("copies/x-ens/mp/maths-a/2022/opus-latex.pdf", "%PDF")
        self._ecrire("copies/x-ens/mp/maths-a/2022/opus-latex.md", PHRASE_VOISINE)
        self._ecrire(f"copies/{SLUG_2022}.md", PHRASE_VOISINE)
        cles.append("copies/x-ens/mp/maths-a/2022/opus-latex.pdf")
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug=SLUG_2022,
            cles_copies=cles,
            presence={"copie_md": True, "copie_pdf": True},
        )

        detail = self.client.get(f"/api/catalog/epreuves/{SLUG_2022}/").json()
        variantes = detail["copies_commentees"]
        self.assertEqual(
            [v["variante"] for v in variantes],
            ["haiku", "opus", "opus-latex", "sonnet"],
        )
        par_nom = {v["variante"]: v for v in variantes}
        self.assertNotIn("markdown", par_nom["opus"])
        self.assertNotIn(PHRASE_OPUS, str(detail))
        for nom, phrase in (
            ("opus", PHRASE_OPUS + "\n"),
            ("sonnet", PHRASE_SONNET + "\n"),
            ("haiku", PHRASE_HAIKU + "\n"),
        ):
            document = self.client.get(f"/api/catalog/documents/{par_nom[nom]['cle_md']}")
            self.assertEqual(document.status_code, 200)
            self.assertEqual(document.content.decode(), phrase)
        self.assertIsNone(par_nom["opus-latex"]["cle_md"])
        self.assertEqual(
            par_nom["opus-latex"]["cle_pdf"],
            "copies/x-ens/mp/maths-a/2022/opus-latex.pdf",
        )
        self.assertNotIn(PHRASE_VOISINE, str(variantes))
        self.assertNotIn("officielle", str(variantes))
        self.assertNotIn("copie IA", str(variantes))
        self.assertEqual(
            (self.racine / "copies" / f"{SLUG_2022}.md").read_text(encoding="utf-8"),
            PHRASE_VOISINE,
        )
        self.assertFalse((self.racine / "copies/x-ens/mp/maths-a/2022/copie.md").exists())

        liste = self.client.get("/api/catalog/epreuves/", {"annee": 2022}).json()
        ligne = liste["results"][0]
        self.assertEqual(
            [v["variante"] for v in ligne["copies_commentees"]],
            ["haiku", "opus", "opus-latex", "sonnet"],
        )
        self.assertNotIn("markdown", ligne["copies_commentees"][0])
        self.assertNotIn(PHRASE_OPUS, str(ligne))
        self.assertEqual(ligne["nb_copies"], 4)
        self.assertTrue(ligne["has_copie_markdown"])
        self.assertTrue(ligne["has_copie_pdf"])
        self.assertEqual(ExamContext.objects.count(), self.avant_epreuves + 1)
        self.assertEqual(GeneratedCopy.objects.count(), self.avant_copies)

    def test_une_seule_variante_reste_une_liste_de_un(self):
        cle = "copies/x-ens/mp/maths-a/2022/opus.md"
        self._ecrire(cle, PHRASE_OPUS)
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug=SLUG_2022,
            cles_copies=[cle],
        )
        detail = self.client.get(f"/api/catalog/epreuves/{SLUG_2022}/").json()
        self.assertEqual(len(detail["copies_commentees"]), 1)
        self.assertEqual(detail["copies_commentees"][0]["variante"], "opus")
        self.assertEqual(assembler([cle])[0]["cle_md"], cle)

    def test_annale_hierarchique_sans_deviner_le_markdown(self):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug="x-ens_mp_maths-a_2024",
            presence={"sujet_md": True, "sujet_pdf": True},
        )
        self._ecrire("annales/x-ens/mp/maths-a/2024/sujet.pdf", "%PDF")
        self._ecrire("annales/x-ens/mp/maths-a/2024/sujet.md", PHRASE_VOISINE)
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/").json()
        self.assertTrue(detail["has_sujet_pdf"])
        self.assertTrue(detail["has_sujet_markdown"])
        self.assertNotIn("sujet_markdown", detail)
        route = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2024/sujet/markdown")
        self.assertEqual(route.status_code, 404)
        self.assertNotIn(PHRASE_VOISINE, route.content.decode())
        self.assertEqual(detail["copies_commentees"], [])


_CLE_PLATE = re.compile(r"^annales/[^/]+/(sujet|rapport)\.pdf$")
_CLE_HIERARCHIQUE = re.compile(r"^annales/[^/]+/[^/]+/[^/]+/\d{4}/(sujet|rapport)\.pdf$")
_CLE_PARTAGEE = "annales/x-ens_mp-pc-psi_informatique-b_2024/sujet.pdf"
_CLE_CANON_PARTAGEE = "annales/x-ens/mp/informatique-b/2024/sujet.pdf"


class ConstructionClePdfTests(SimpleTestCase):
    def test_ccinp_physique_sans_cle_stockee(self):
        self.assertEqual(
            cle_pdf_fiche("CCINP", "MP", "Physique", 2026, [], "sujet"),
            "annales/ccinp/mp/physique/2026/sujet.pdf",
        )
        self.assertIsNone(reecrire_cle_plate("annales/pas-une-annee/sujet.pdf"))

    def test_cle_plate_reecrite_sous_la_premiere_filiere(self):
        self.assertEqual(reecrire_cle_plate(_CLE_PARTAGEE), _CLE_CANON_PARTAGEE)
        self.assertEqual(
            cle_pdf_fiche("X-ENS", "PC", "Informatique B", 2024, [_CLE_PARTAGEE], "sujet"),
            _CLE_CANON_PARTAGEE,
        )

    def test_cle_hierarchique_stockee_prime(self):
        cle = "annales/ccinp/mp/francais-philosophie/2026/sujet.pdf"
        self.assertEqual(
            cle_pdf_fiche("ccinp", "TSI", "français-philosophie", 2026, [cle], "sujet"),
            cle,
        )

    def test_matiere_accentuee(self):
        self.assertEqual(
            cle_pdf_fiche("Centrale-Supélec", "MP", "Chimie générale", 2025, None, "rapport"),
            "annales/centrale-supelec/mp/chimie-generale/2025/rapport.pdf",
        )


class CatalogueSansCheminPlatTests(AvecFront, TestCase):
    """Chaque fiche du catalogue publie un PDF d'annale à barres obliques."""

    @classmethod
    def setUpTestData(cls):
        ExamContext.objects.create(
            concours="CCINP",
            filiere="MP",
            matiere="Physique",
            annee=2026,
            slug="ccinp_mp_physique_2026",
        )
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug="x-ens_mp_maths-a_2024",
            cles_annales=["annales/x-ens/mp/maths-a/2024/sujet.pdf"],
        )
        ExamContext.objects.create(
            concours="ccinp",
            filiere="TSI",
            matiere="français-philosophie",
            annee=2026,
            slug="ccinp_tsi_francais-philosophie_2026",
            cles_annales=["annales/ccinp/mp/francais-philosophie/2026/sujet.pdf"],
        )
        ExamContext.objects.create(
            concours="Centrale-Supélec",
            filiere="MP",
            matiere="Chimie générale",
            annee=2025,
            slug="centrale-supelec_mp_chimie-generale_2025",
        )
        for filiere, slug_filiere in (("MP", "mp"), ("PC", "pc"), ("PSI", "psi")):
            ExamContext.objects.create(
                concours="X-ENS",
                filiere=filiere,
                matiere="Informatique B",
                annee=2024,
                slug=f"x-ens_{slug_filiere}_informatique-b_2024",
                cles_annales=[_CLE_PARTAGEE],
            )

    def test_construction_et_balayage_du_catalogue(self):
        attendus = {
            "ccinp_mp_physique_2026": "annales/ccinp/mp/physique/2026/sujet.pdf",
            "x-ens_mp_maths-a_2024": "annales/x-ens/mp/maths-a/2024/sujet.pdf",
            "ccinp_tsi_francais-philosophie_2026": (
                "annales/ccinp/mp/francais-philosophie/2026/sujet.pdf"
            ),
            "centrale-supelec_mp_chimie-generale_2025": (
                "annales/centrale-supelec/mp/chimie-generale/2025/sujet.pdf"
            ),
            "x-ens_mp_informatique-b_2024": _CLE_CANON_PARTAGEE,
            "x-ens_pc_informatique-b_2024": _CLE_CANON_PARTAGEE,
            "x-ens_psi_informatique-b_2024": _CLE_CANON_PARTAGEE,
        }
        epreuves = list(ExamContext.objects.all())
        self.assertEqual(len(epreuves), len(attendus))
        self.assertEqual({ep.slug for ep in epreuves}, set(attendus))
        for epreuve in epreuves:
            detail = self.client.get(f"/api/catalog/epreuves/{epreuve.slug}/")
            self.assertEqual(detail.status_code, 200, epreuve.slug)
            corps = detail.json()
            self.assertEqual(corps["cle_sujet_pdf"], attendus[epreuve.slug])
            for champ in ("cle_sujet_pdf", "cle_rapport_pdf"):
                cle = corps[champ]
                self.assertRegex(cle, _CLE_HIERARCHIQUE)
                self.assertNotRegex(cle, _CLE_PLATE)
                self.assertNotIn(f"annales/{epreuve.slug}/", cle)
