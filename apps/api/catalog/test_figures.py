"""Figures SVG des corrigés (docs/CORRIGES.md, « Figures ») : réécriture, route, R2.

Aucun réseau : la démo versionnée (`fixtures/demo`) fournit un corrigé avec figure.
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

from django.core.management import call_command
from django.test import TestCase, override_settings
from django.test.utils import captured_stderr, captured_stdout

from catalog.client_front import AvecFront
from catalog.corriges import (
    cle_figure,
    figures_meta,
    nom_valide,
    reecrire_figures,
    slug_source,
    slug_valide,
    url_figure,
)
from catalog.document_store import CleInvalide, exiger_cle_publiee
from catalog.models import ExamContext, GeneratedCopy, NatureCopie
from catalog.publication import plan_canonique
from catalog.sync_r2 import decouper

DEMO = Path(__file__).resolve().parent / "fixtures" / "demo"
SLUG_DEMO = "demo_mp_maths-a_2024"
NOM_DEMO = "q3-projection-orthogonale"
COMPOSITE = "centrale-supelec_mp-mpi_maths-1_2026"
SVG = (
    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
    b'<rect width="10" height="10"/></svg>'
)


class ReecritureTests(TestCase):
    def test_relatif_devient_public_et_idempotent(self):
        md = f"Avant.\n\n![Figure 1 — Circuit](figures/{COMPOSITE}/q12-circuit-rlc.svg)\n\nAprès."
        une = reecrire_figures(md, COMPOSITE)
        self.assertIn(f"](/figures/corriges/{COMPOSITE}/q12-circuit-rlc.svg)", une.contenu)
        self.assertEqual(une.figures, ("q12-circuit-rlc",))
        self.assertEqual(une.refusees, ())
        deux = reecrire_figures(une.contenu, COMPOSITE)
        self.assertEqual(deux.contenu, une.contenu)
        self.assertEqual(deux.figures, ("q12-circuit-rlc",))

    def test_slug_composite_ne_depend_pas_de_la_fiche(self):
        # La même ligne, rattachée à la fiche MP ou MPI, garde l'URL du slug source.
        md = f"![F](figures/{COMPOSITE}/a.svg)"
        self.assertEqual(
            reecrire_figures(md, COMPOSITE).contenu,
            f"![F](/figures/corriges/{COMPOSITE}/a.svg)",
        )

    def test_titre_et_alt_conserves(self):
        md = f'![Figure 2 — a \\] b](figures/{SLUG_DEMO}/b.svg "titre")'
        self.assertEqual(
            reecrire_figures(md, SLUG_DEMO).contenu,
            f'![Figure 2 — a \\] b](/figures/corriges/{SLUG_DEMO}/b.svg "titre")',
        )

    def test_hors_contrat_laisse_et_signale(self):
        cibles = [
            "figures/autre_slug_2026/a.svg",  # autre slug
            f"/figures/{SLUG_DEMO}/a.svg",  # absolu
            "data:image/svg+xml;base64,AAAA",
            f"figures/{SLUG_DEMO}/a.png",
            f"figures/{SLUG_DEMO}/A_B.svg",
            f"figures/{SLUG_DEMO}/src/a/a.svg",
            "https://exemple.org/a.svg",
            f"../figures/{SLUG_DEMO}/a.svg",
        ]
        md = "\n\n".join(f"![x]({c})" for c in cibles)
        messages: list[str] = []
        r = reecrire_figures(md, SLUG_DEMO, avertir=messages.append)
        self.assertEqual(r.contenu, md)
        self.assertEqual(r.refusees, tuple(cibles))
        self.assertEqual(len(messages), len(cibles))

    def test_lien_vers_la_planche_et_image_conservent_le_meme_original(self):
        nom = "q3-1-assemblage-vertebre-a3"
        relatif = f"figures/{COMPOSITE}/{nom}.svg"
        public = url_figure(COMPOSITE, nom)
        markdown = f'![Coupe sur [0,1)]({relatif})\n\n[Ouvrir la planche A3]({relatif} "Original")'
        sortie = reecrire_figures(markdown, COMPOSITE)
        self.assertEqual(sortie.contenu, markdown.replace(relatif, public))
        self.assertEqual(reecrire_figures(sortie.contenu, COMPOSITE), sortie)

    def test_liens_ordinaires_et_exemples_de_markdown_restent_intacts(self):
        cible = f"figures/{COMPOSITE}/planche.svg"
        exemples = [
            "[Source GitHub](https://github.com/a/b/figures/planche.svg)",
            "[Autre filière](figures/autre/planche.svg)",
            f"[Document](figures/{COMPOSITE}/planche.pdf)",
            f"[Fragment]({cible}#detail)",
            f"``[code]({cible})``",
            f"```markdown\n[exemple]({cible})\n```",
            f"    [exemple indenté]({cible})",
            rf"\[texte entre crochets]({cible})",
        ]
        markdown = "\n\n".join(exemples)
        messages = []
        sortie = reecrire_figures(markdown, COMPOSITE, avertir=messages.append)
        self.assertEqual(sortie.contenu, markdown)
        self.assertEqual((sortie.figures, sortie.refusees, messages), ((), (), []))

    def test_slug_source_invalide_refuse(self):
        with self.assertRaises(ValueError):
            reecrire_figures("x", "../etc")

    def test_validateurs_et_cles(self):
        for ok in (
            SLUG_DEMO,
            COMPOSITE,
            "x-ens_mp_maths-a_2024",
            "banque-pt_pt_physique-b---chimie_2026",
        ):
            self.assertTrue(slug_valide(ok), ok)
        limite = ExamContext._meta.get_field("slug").max_length
        self.assertTrue(slug_valide("a" * limite))
        for ko in ("", "A_b", "a..b", "a__b", "-a", "a-", "a/b", "a_", "é", "a" * (limite + 1)):
            self.assertFalse(slug_valide(ko), ko)
        for ok in ("q12-circuit-rlc", "a", "fig1"):
            self.assertTrue(nom_valide(ok), ok)
        for ko in ("Q1", "q_1", "q1.svg", "-q", "q--1", "", "a" * 81):
            self.assertFalse(nom_valide(ko), ko)
        self.assertEqual(cle_figure(SLUG_DEMO, "a"), f"corriges/{SLUG_DEMO}/figures/a.svg")
        self.assertEqual(url_figure(SLUG_DEMO, "a"), f"/figures/corriges/{SLUG_DEMO}/a.svg")
        with self.assertRaises(ValueError):
            cle_figure(SLUG_DEMO, "../a")

    def test_figures_meta_et_slug_source(self):
        meta = {
            "slug": COMPOSITE,
            "figures": [{"fichier": "figures/x/a.svg", "question": 3}, "bruit", {"fichier": ""}],
        }
        self.assertEqual(
            figures_meta(meta), [{"fichier": "figures/x/a.svg", "question": "3", "legende": ""}]
        )
        self.assertEqual(slug_source(meta, "autre"), COMPOSITE)
        self.assertEqual(slug_source({"slug": "../x"}, "autre"), "autre")
        self.assertEqual(slug_source({}, "autre"), "autre")


class RouteFigureTests(AvecFront, TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        dossier = self.racine / "corriges" / COMPOSITE / "figures"
        dossier.mkdir(parents=True)
        (dossier / "q12-circuit-rlc.svg").write_bytes(SVG)
        reglages = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=self.racine)
        reglages.enable()
        self.addCleanup(reglages.disable)

    def _url(self, slug: str, fichier: str) -> str:
        return f"/api/catalog/figures/corriges/{slug}/{fichier}"

    def test_200_et_entetes(self):
        r = self.client.get(self._url(COMPOSITE, "q12-circuit-rlc.svg"))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.content, SVG)
        self.assertEqual(r["Content-Type"], "image/svg+xml")
        self.assertEqual(r["X-Content-Type-Options"], "nosniff")
        self.assertEqual(
            r["Content-Security-Policy"],
            "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:",
        )
        self.assertIn("public", r["Cache-Control"])
        self.assertIn("max-age=86400", r["Cache-Control"])
        self.assertIn("stale-while-revalidate", r["Cache-Control"])
        self.assertEqual(r["Content-Length"], str(len(SVG)))

    def test_head(self):
        r = self.client.head(self._url(COMPOSITE, "q12-circuit-rlc.svg"))
        self.assertEqual(r.status_code, 200)

    def test_404_nom_ou_slug_invalide_ou_absent(self):
        for slug, fichier in (
            (COMPOSITE, "Q12.svg"),
            (COMPOSITE, "q12-circuit-rlc.SVG"),
            (COMPOSITE, "q12-circuit-rlc.png"),
            (COMPOSITE, "q12-circuit-rlc"),
            (COMPOSITE, "q12_circuit.svg"),
            (COMPOSITE, "..svg"),
            ("A_B", "q12-circuit-rlc.svg"),
            ("a..b", "q12-circuit-rlc.svg"),
            (COMPOSITE, "absente.svg"),
        ):
            r = self.client.get(self._url(slug, fichier))
            self.assertEqual(r.status_code, 404, (slug, fichier))
            self.assertEqual(r["Cache-Control"], "no-store")

    def test_traversee_404(self):
        r = self.client.get("/api/catalog/figures/corriges/../../settings.py")
        self.assertEqual(r.status_code, 404)
        r = self.client.get(f"/api/catalog/figures/corriges/{COMPOSITE}/src/a/a.svg")
        self.assertEqual(r.status_code, 404)

    def test_sans_secret_refuse(self):
        r = self.client.get(
            self._url(COMPOSITE, "q12-circuit-rlc.svg"), HTTP_X_BELLECOPIE_FRONT="faux"
        )
        # Refus explicite, avant toute lecture : ni 404 (qui sonderait l'existence), ni SVG.
        self.assertEqual(r.status_code, 403)
        self.assertNotIn(b"<svg", r.content)

    def test_figure_de_demo_sans_store(self):
        r = self.client.get(self._url(SLUG_DEMO, f"{NOM_DEMO}.svg"))
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.content.startswith(b"<svg"))

    def test_trop_lourde(self):
        with patch("catalog.document_views.FIGURE_MAX_OCTETS", 10):
            r = self.client.get(self._url(COMPOSITE, "q12-circuit-rlc.svg"))
        self.assertEqual(r.status_code, 413)

    def test_vue_documents_ne_sert_pas_le_svg(self):
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee(f"corriges/{COMPOSITE}/figures/q12-circuit-rlc.svg")
        r = self.client.get(
            f"/api/catalog/documents/corriges/{COMPOSITE}/figures/q12-circuit-rlc.svg"
        )
        self.assertEqual(r.status_code, 404)

    def test_r2_lit_la_cle_canonique(self):
        store = MagicMock()
        corps = MagicMock()
        corps.read.return_value = SVG
        store.ouvrir_binaire.return_value = corps
        with patch("catalog.document_views.get_document_store", return_value=store):
            r = self.client.get(self._url(COMPOSITE, "q12-circuit-rlc.svg"))
        self.assertEqual(r.status_code, 200)
        store.ouvrir_binaire.assert_called_once_with(
            f"corriges/{COMPOSITE}/figures/q12-circuit-rlc.svg"
        )
        corps.close.assert_called_once()


def _corrige_avec_figure(racine: Path, slug: str, epreuve: dict) -> Path:
    racine.mkdir(parents=True, exist_ok=True)
    figure = f"![Figure 1 — Circuit](figures/{slug}/q1-circuit.svg)"
    (racine / f"corrige-brut_{slug}.md").write_text(f"# B\n\n{figure}\n", encoding="utf-8")
    (racine / f"corrige-guide_{slug}.md").write_text(
        f"# G\n\n### Question 1\n\n#### Solution\n\n{figure}\n", encoding="utf-8"
    )
    (racine / f"revue_{slug}.md").write_text("revue", encoding="utf-8")
    meta = {
        "slug": slug,
        "epreuve": epreuve,
        "modele": {"provider": "claude-code", "model": "m"},
        "sorties": {
            "corrige_brut": f"corrige-brut_{slug}.md",
            "corrige_guide": f"corrige-guide_{slug}.md",
            "revue": f"revue_{slug}.md",
        },
        "figures": [
            {"fichier": f"figures/{slug}/q1-circuit.svg", "question": "1", "legende": "Circuit"}
        ],
    }
    (racine / f"corrige_{slug}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
    figures = racine / "figures" / slug
    (figures / "src" / "q1-circuit").mkdir(parents=True)
    (figures / "q1-circuit.svg").write_bytes(SVG)
    (figures / "src" / "q1-circuit" / "figure.js").write_text("//", encoding="utf-8")
    (figures / "src" / "q1-circuit" / "brouillon.svg").write_bytes(SVG)
    (figures / "Mauvais_Nom.svg").write_bytes(SVG)
    return racine


EPREUVE_COMMUNE = {
    "concours": "Centrale-Supélec",
    "filiere": "MP-MPI",
    "matiere": "Maths 1",
    "annee": 2026,
}


class IngestFiguresTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.corriges = _corrige_avec_figure(
            Path(self.tmp.name) / "corriges", COMPOSITE, EPREUVE_COMMUNE
        )

    def _ingerer(self, *args):
        with captured_stdout(), captured_stderr() as err:
            call_command("ingest_catalog", "--corriges-dir", str(self.corriges), *args)
        return err.getvalue()

    def test_reecrit_brut_et_guide_et_recopie_figures(self):
        self._ingerer()
        lignes = GeneratedCopy.objects.filter(epreuve__slug=COMPOSITE)
        self.assertEqual(lignes.count(), 2)
        for ligne in lignes:
            self.assertIn(f"](/figures/corriges/{COMPOSITE}/q1-circuit.svg)", ligne.contenu)
            self.assertNotIn(f"](figures/{COMPOSITE}/", ligne.contenu)
            self.assertEqual(
                ligne.meta["figures"][0]["fichier"], f"figures/{COMPOSITE}/q1-circuit.svg"
            )
            self.assertEqual(ligne.meta["slug_source"], COMPOSITE)
        # Relancer ne change rien (idempotent, pas de doublon).
        avant = {c.pk: c.contenu for c in lignes}
        self._ingerer()
        apres = {c.pk: c.contenu for c in GeneratedCopy.objects.filter(epreuve__slug=COMPOSITE)}
        self.assertEqual(avant, apres)

    def test_fiches_par_filiere(self):
        for filiere in ("MP", "MPI"):
            ExamContext.objects.create(
                slug=f"centrale-supelec_{filiere.lower()}_maths-1_2026",
                concours="Centrale-Supélec",
                filiere=filiere,
                matiere="Maths 1",
                annee=2026,
            )
        self._ingerer("--fiches-par-filiere")
        for filiere in ("mp", "mpi"):
            lignes = GeneratedCopy.objects.filter(
                epreuve__slug=f"centrale-supelec_{filiere}_maths-1_2026"
            )
            self.assertEqual(
                set(lignes.values_list("nature", flat=True)),
                {NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE},
            )
            for ligne in lignes:
                # L'URL reste celle du slug source, pas celle de la fiche.
                self.assertIn(f"/figures/corriges/{COMPOSITE}/q1-circuit.svg", ligne.contenu)
        self._ingerer("--fiches-par-filiere")
        self.assertEqual(GeneratedCopy.objects.count(), 6)

    def test_fiche_par_filiere_absente_signalee(self):
        err = self._ingerer("--fiches-par-filiere")
        self.assertIn("centrale-supelec_mp_maths-1_2026 absente", err)
        self.assertEqual(GeneratedCopy.objects.count(), 2)

    def test_image_hors_contrat_signalee(self):
        brut = self.corriges / f"corrige-brut_{COMPOSITE}.md"
        brut.write_text("# B\n\n![x](data:image/png;base64,AAAA)\n", encoding="utf-8")
        err = self._ingerer()
        self.assertIn("image hors contrat", err)

    def test_seed_demo_reecrit_la_figure(self):
        with captured_stdout():
            call_command("seed_demo")
        for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE):
            ligne = GeneratedCopy.objects.get(epreuve__slug=SLUG_DEMO, nature=nature)
            self.assertIn(f"](/figures/corriges/{SLUG_DEMO}/{NOM_DEMO}.svg)", ligne.contenu)
        self.assertTrue((DEMO / "figures" / SLUG_DEMO / f"{NOM_DEMO}.svg").is_file())


class R2FiguresTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.corriges = _corrige_avec_figure(
            Path(self.tmp.name) / "corriges", COMPOSITE, EPREUVE_COMMUNE
        )

    def test_plan_canonique_figures_sans_src(self):
        fichiers, ignores = plan_canonique(
            annales_dir=None, copies_dir=None, programmes_dir=None, corriges_dir=self.corriges
        )
        cles = {f.cle for f in fichiers}
        self.assertIn(f"corriges/{COMPOSITE}/figures/q1-circuit.svg", cles)
        self.assertIn(f"corriges/{COMPOSITE}/brut.md", cles)
        self.assertFalse(any("/src/" in c or "brouillon" in c for c in cles))
        self.assertFalse(any("Mauvais_Nom" in c for c in cles))
        self.assertTrue(any("Mauvais_Nom" in note for note in ignores))

    def test_envoi_r2_cles_et_type(self):
        client = MagicMock()
        args = ["sync_docs_to_r2", "--canonique", "--corriges-dir", str(self.corriges)]
        vide = Path(self.tmp.name) / "vide"
        vide.mkdir()
        for option in ("--annales-dir", "--copies-dir", "--programmes-dir"):
            args += [option, str(vide)]
        with (
            override_settings(
                R2_BUCKET="b",
                R2_ENDPOINT_URL="https://e.example",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="sec",
            ),
            patch("catalog.document_store.client_s3", return_value=client),
            captured_stdout(),
        ):
            call_command(*args)
            call_command(*args)  # idempotent : mêmes clés, simple écrasement
        appels = client.upload_file.call_args_list
        svg = [a for a in appels if a.args[2].endswith(".svg")]
        self.assertEqual(
            [a.args[2] for a in svg], [f"corriges/{COMPOSITE}/figures/q1-circuit.svg"] * 2
        )
        self.assertEqual(svg[0].kwargs["ExtraArgs"]["ContentType"], "image/svg+xml")

    def test_une_figure_n_est_pas_une_fiche(self):
        # Une clé de figure, même passée par erreur, n'est pas une fiche.
        self.assertIsNone(decouper(f"corriges/{COMPOSITE}/figures/q1-circuit.svg"))
        self.assertIsNone(decouper(f"corriges/{COMPOSITE}/brut.md"))
