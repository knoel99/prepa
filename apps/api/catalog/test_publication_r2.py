"""Projection du corpus moteur vers les clés R2. Aucun bucket réel."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from django.test.utils import captured_stdout

from bellecopie import config
from bellecopie.corpus.index import chemins_epreuve
from bellecopie.generation.meta import construire_meta
from catalog.document_store import FichierLocal
from catalog.models import ExamContext, GeneratedCopy
from catalog.publication import plan_canonique


def _poser_annale(racine: Path, matiere: str, annee: int, *, sujet=True, rapport=False, md=False):
    chemins = chemins_epreuve(matiere, annee)
    ecrits = []
    for inclure, pdf_config, contenu in (
        (sujet, chemins.sujet, b"%PDF sujet"),
        (rapport, chemins.rapport, b"%PDF rapport"),
    ):
        if not inclure:
            continue
        pdf = racine / pdf_config.relative_to(config.ANNALES_DIR)
        pdf.parent.mkdir(parents=True, exist_ok=True)
        pdf.write_bytes(contenu)
        ecrits.append(pdf)
        if md:
            jumeau = pdf.with_suffix(".md")
            jumeau.write_text(f"# {pdf.stem}\n", encoding="utf-8")
            ecrits.append(jumeau)
    return ecrits


def _meta(copies: Path, nom: str, *, provider: str, corrige: bool, annee: int = 2022):
    (copies / nom).write_text("# copie\n", encoding="utf-8")
    meta = construire_meta(
        epreuve={"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": annee},
        meta_run={"modele": {"provider": provider, "model": "m"}},
        copie_nom=nom,
        audit_nom=None,
        copie_caracteres=8,
        est_corrige=corrige,
    )
    (copies / f"{Path(nom).stem}.meta.json").write_text(json.dumps(meta), encoding="utf-8")


class PlanCanoniqueTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.annales = self.racine / "annales"
        self.copies = self.racine / "copies"
        self.programmes = self.racine / "programmes"
        self.annales.mkdir()
        self.copies.mkdir()
        self.programmes.mkdir()

    def _plan(self, **kwargs):
        params = dict(
            annales_dir=self.annales,
            copies_dir=self.copies,
            programmes_dir=self.programmes,
            annee_min=2022,
            annee_max=2022,
        )
        params.update(kwargs)
        return plan_canonique(**params)

    def test_maths_a_vers_slug_catalogue(self):
        _poser_annale(self.annales, "Maths A", 2022, sujet=True, rapport=True, md=True)
        envois, _ignores = self._plan()
        cles = {envoi.cle: envoi.chemin.name for envoi in envois}
        self.assertEqual(
            cles["annales/x-ens_mp_maths-a_2022/sujet.pdf"],
            "2022_MP_SUJET_MATHS_A_X.pdf",
        )
        self.assertEqual(
            cles["annales/x-ens_mp_maths-a_2022/sujet.md"],
            "2022_MP_SUJET_MATHS_A_X.md",
        )
        self.assertIn("annales/x-ens_mp_maths-a_2022/rapport.pdf", cles)
        self.assertIn("annales/x-ens_mp_maths-a_2022/rapport.md", cles)
        self.assertNotIn("annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf", cles)

    def test_maths_b_concours_x(self):
        _poser_annale(self.annales, "Maths B", 2022, sujet=True)
        envois, _ = self._plan()
        self.assertIn("annales/x_mp_maths-b_2022/sujet.pdf", {e.cle for e in envois})

    def test_fichier_deja_canonique_et_conflit(self):
        _poser_annale(self.annales, "Maths A", 2022, sujet=True)
        deja = self.annales / "x-ens_mp_maths-a_2022" / "sujet.pdf"
        deja.parent.mkdir()
        deja.write_bytes(b"%PDF deja")
        externe = self.annales / "hec_ecg_maths-approfondies_2025"
        externe.mkdir()
        (externe / "sujet.pdf").write_bytes(b"%PDF hec")
        (externe / "README.md").write_text("note", encoding="utf-8")
        envois, ignores = self._plan()
        cles = {envoi.cle: envoi.chemin for envoi in envois}
        self.assertEqual(
            cles["annales/x-ens_mp_maths-a_2022/sujet.pdf"].name,
            "2022_MP_SUJET_MATHS_A_X.pdf",
        )
        self.assertEqual(
            cles["annales/hec_ecg_maths-approfondies_2025/sujet.pdf"],
            externe / "sujet.pdf",
        )
        self.assertTrue(any("déjà retenue" in note for note in ignores))
        self.assertNotIn("README.md", " ".join(cles))

    def test_lien_symbolique_ignore(self):
        dossier = self.annales / "x-ens_mp_maths-a_2022"
        dossier.mkdir()
        cible = self.racine / "ailleurs.pdf"
        cible.write_bytes(b"%PDF")
        (dossier / "sujet.pdf").symlink_to(cible)
        envois, _ = self._plan()
        self.assertNotIn("annales/x-ens_mp_maths-a_2022/sujet.pdf", {e.cle for e in envois})

    def test_copie_prefere_corrige_opus(self):
        _meta(
            self.copies,
            "copie_x-ens_mp_maths-a_2022_sonnet.md",
            provider="sonnet",
            corrige=False,
        )
        _meta(self.copies, "copie_x-ens_mp_maths-a_2022_haiku.md", provider="haiku", corrige=True)
        _meta(self.copies, "copie_x-ens_mp_maths-a_2022_opus.md", provider="opus", corrige=True)
        (self.copies / "copie_x-ens_mp_maths-a_2022_opus.pdf").write_bytes(b"%PDF copie")
        (self.copies / "analyse_x.md").write_text("audit", encoding="utf-8")
        envois, ignores = self._plan()
        par_cle = {envoi.cle: envoi.chemin.name for envoi in envois}
        self.assertEqual(
            par_cle["copies/x-ens_mp_maths-a_2022.md"],
            "copie_x-ens_mp_maths-a_2022_opus.md",
        )
        self.assertEqual(
            par_cle["copies/x-ens_mp_maths-a_2022.pdf"],
            "copie_x-ens_mp_maths-a_2022_opus.pdf",
        )
        self.assertTrue(any("non retenu" in note for note in ignores))
        self.assertNotIn("analyse_x.md", " ".join(par_cle))

    def test_tex_sans_markdown_publie_le_pdf(self):
        tex = self.copies / "copie_x-ens_mp_maths-a_2022_opus_latex.tex"
        tex.write_text("\\documentclass{article}", encoding="utf-8")
        (self.copies / "copie_x-ens_mp_maths-a_2022_opus_latex.pdf").write_bytes(b"%PDF")
        meta = construire_meta(
            epreuve={"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022},
            meta_run={"modele": {"provider": "opus", "model": "m"}},
            copie_nom=tex.name,
            audit_nom=None,
            copie_caracteres=10,
            est_corrige=False,
        )
        (self.copies / f"{tex.stem}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
        envois, _ = self._plan()
        cles = {envoi.cle for envoi in envois}
        self.assertIn("copies/x-ens_mp_maths-a_2022.pdf", cles)
        self.assertFalse(any(cle.endswith(".tex") for cle in cles))

    def test_programmes_sans_readme(self):
        (self.programmes / "programme_mp_maths_2021.md").write_text("# p", encoding="utf-8")
        (self.programmes / "programme_mp_maths_2021.pdf").write_bytes(b"%PDF")
        (self.programmes / "README.md").write_text("doc", encoding="utf-8")
        (self.programmes / "notes.txt").write_text("x", encoding="utf-8")
        envois, _ = self._plan(annales_dir=None, copies_dir=None)
        cles = {envoi.cle for envoi in envois}
        self.assertEqual(
            cles,
            {
                "programmes/programme_mp_maths_2021.md",
                "programmes/programme_mp_maths_2021.pdf",
            },
        )

    def test_dossier_absent_donne_un_plan_vide(self):
        envois, ignores = plan_canonique(
            annales_dir=self.racine / "absent",
            copies_dir=None,
            programmes_dir=None,
        )
        self.assertEqual(envois, [])
        self.assertEqual(ignores, [])


class SyncCanoniqueTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.annales = self.racine / "annales"
        self.copies = self.racine / "copies"
        self.programmes = self.racine / "programmes"
        for dossier in (self.annales, self.copies, self.programmes):
            dossier.mkdir()
        _poser_annale(self.annales, "Maths A", 2022, sujet=True, md=True)
        _meta(self.copies, "copie_x-ens_mp_maths-a_2022_opus.md", provider="opus", corrige=True)

    def _args(self):
        return [
            "--canonique",
            "--annales-dir",
            str(self.annales),
            "--copies-dir",
            str(self.copies),
            "--programmes-dir",
            str(self.programmes),
        ]

    def test_dry_run_sans_secrets(self):
        with (
            override_settings(
                R2_BUCKET="",
                R2_ENDPOINT_URL="",
                R2_ACCESS_KEY_ID="",
                R2_SECRET_ACCESS_KEY="",
            ),
            patch("catalog.management.commands.sync_docs_to_r2.client_s3") as fabrique,
            captured_stdout() as sortie,
        ):
            call_command("sync_docs_to_r2", *self._args(), "--dry-run")
        fabrique.assert_not_called()
        texte = sortie.getvalue()
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.pdf", texte)
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.md", texte)
        self.assertIn("copies/x-ens_mp_maths-a_2022.md", texte)
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.pdf\t", texte)
        self.assertIn("2022_MP_SUJET_MATHS_A_X.pdf", texte)

    def test_envoi_vers_cles_canoniques(self):
        client = MagicMock()
        with (
            override_settings(
                R2_BUCKET="bucket-test",
                R2_ENDPOINT_URL="https://e.example",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="sec",
                DOCUMENT_STORAGE="local",
            ),
            patch("catalog.management.commands.sync_docs_to_r2.client_s3", return_value=client),
        ):
            call_command("sync_docs_to_r2", *self._args(), "--prefix", "backup")
        cles = [appel.args[2] for appel in client.upload_file.call_args_list]
        self.assertIn("backup/annales/x-ens_mp_maths-a_2022/sujet.pdf", cles)
        self.assertIn("backup/copies/x-ens_mp_maths-a_2022.md", cles)
        buckets = {appel.args[1] for appel in client.upload_file.call_args_list}
        self.assertEqual(buckets, {"bucket-test"})
        pdf = next(a for a in client.upload_file.call_args_list if a.args[2].endswith(".pdf"))
        self.assertEqual(pdf.kwargs["ExtraArgs"]["ContentType"], "application/pdf")
        self.assertEqual(ExamContext.objects.count(), 0)

    def test_envoi_sans_secrets(self):
        with (
            override_settings(
                R2_BUCKET="",
                R2_ENDPOINT_URL="",
                R2_ACCESS_KEY_ID="",
                R2_SECRET_ACCESS_KEY="",
            ),
            self.assertRaises(CommandError),
        ):
            call_command("sync_docs_to_r2", *self._args())

    def test_canonique_et_dir_s_excluent(self):
        with self.assertRaises(CommandError):
            call_command("sync_docs_to_r2", "--canonique", "--dir", str(self.racine), "--dry-run")

    def test_dossier_explicite_absent(self):
        with self.assertRaises(CommandError):
            call_command(
                "sync_docs_to_r2",
                "--canonique",
                "--annales-dir",
                str(self.racine / "absent"),
                "--dry-run",
            )


class IngestDocumentsR2Tests(TestCase):
    def test_sans_r2_n_ecrit_ni_base_ni_store(self):
        with patch("catalog.management.commands.sync_docs_to_r2.client_s3") as fabrique:
            call_command("ingest_documents")
            call_command("ingest_documents", "--dry-run")
        fabrique.assert_not_called()
        self.assertEqual(ExamContext.objects.count(), 0)
        self.assertEqual(GeneratedCopy.objects.count(), 0)

    def test_r2_dry_run_delegue_sans_ecrire_la_base(self):
        with (
            patch("catalog.management.commands.sync_docs_to_r2.client_s3") as fabrique,
            patch(
                "catalog.management.commands.sync_docs_to_r2.plan_canonique",
                return_value=([FichierLocal("copies/x.md", Path("/tmp/x.md"))], []),
            ),
            captured_stdout() as sortie,
        ):
            call_command("ingest_documents", "--r2", "--dry-run")
        fabrique.assert_not_called()
        self.assertIn("copies/x.md", sortie.getvalue())
        self.assertEqual(ExamContext.objects.count(), 0)
        self.assertEqual(GeneratedCopy.objects.count(), 0)
