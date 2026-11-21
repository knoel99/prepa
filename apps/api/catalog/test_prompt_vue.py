"""GET /api/catalog/epreuves/<slug>/prompt/ : onglet « Prompt » d'une fiche."""

from __future__ import annotations

import tempfile
from pathlib import Path
from unittest.mock import patch

from django.conf import settings
from django.test import TestCase, override_settings

from bellecopie.corpus.urls import urls_epreuve
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

SLUG = "mines-ponts_mp_maths-2_2026"
EPREUVE = {"concours": "Mines-Ponts", "filiere": "MP", "matiere": "Maths 2", "annee": 2026}


class PromptVueTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ep = ExamContext.objects.create(slug=SLUG, has_sujet=True, **EPREUVE)
        GeneratedCopy.objects.create(
            epreuve=cls.ep,
            provider="claude-code",
            model="claude-opus-5",
            nature=NatureCopie.COPIE,
            contenu="copie",
            meta={
                "niveau": "programme",
                "modele": {"provider": "claude-code", "model": "claude-opus-5", "effort": "high"},
                "sorties": {"copie": "copie_x.tex"},
            },
        )
        GeneratedCopy.objects.create(
            epreuve=cls.ep,
            provider="claude-code",
            model="claude-opus-5-5",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu="# brut",
            meta={
                "epreuve": EPREUVE,
                "modele": {"provider": "claude-code", "model": "claude-opus-5-5"},
                "source": {"copie": "copie_x.tex", "rapport_reference": None},
                "figures": [{"fichier": "figures/a.svg"}, {"fichier": "figures/b.svg"}],
            },
        )
        ExamContext.objects.create(
            slug="x-ens_mp_maths-a_2024",
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            sujet_url="https://banque.example/sujet.pdf",
            rapport_url="https://banque.example/rapport.pdf",
        )

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        racine = Path(tmp.name)
        dossier = racine / "annales" / "mines-ponts" / "mp" / "maths-2" / "2026"
        dossier.mkdir(parents=True)
        (dossier / "sujet.pdf").write_bytes(b"%PDF-1.4\n")
        ctx = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine)
        ctx.enable()
        self.addCleanup(ctx.disable)

    def _get(self, slug: str, **extra):
        return self.client.get(
            f"/api/catalog/epreuves/{slug}/prompt/",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            **extra,
        )

    def test_sans_entete_refuse(self):
        r = self.client.get(f"/api/catalog/epreuves/{SLUG}/prompt/")
        self.assertEqual(r.status_code, 403)

    def test_prompt_d_une_fiche_avec_corrige(self):
        r = self._get(SLUG)
        self.assertEqual(r.status_code, 200)
        self.assertIn("public", r.headers["Cache-Control"])
        corps = r.json()
        self.assertEqual(corps["slug"], SLUG)
        types = [d["type"] for d in corps["documents"]]
        self.assertEqual(types[:2], ["sujet", "rapport"])
        # L'URL officielle du registre (`corpus/banques.py`) prime sur le PDF hébergé.
        sujet_officiel, rapport_officiel = urls_epreuve("Mines-Ponts", "MP", "Maths 2", 2026)
        self.assertTrue(sujet_officiel and rapport_officiel)
        self.assertEqual(corps["documents"][0]["url"], sujet_officiel)
        self.assertEqual(corps["documents"][1]["url"], rapport_officiel)
        self.assertIn("Corrigé brut", corps["prompts"]["brut"])
        self.assertIn("Corrigé guidé", corps["prompts"]["guide"])
        production = " ".join(corps["production"])
        self.assertIn("Claude Opus 5, ", production)
        self.assertIn("Claude Opus 5.5", production)
        self.assertIn("2 schémas", production)
        self.assertTrue(corps["conseils"])
        texte = r.content.decode()
        for interdit in ("claude-code", "Belle Copie", "data/generated", "manifeste"):
            self.assertNotIn(interdit, texte)

    def test_fiche_sans_corrige_a_quand_meme_son_prompt(self):
        corps = self._get("x-ens_mp_maths-a_2024").json()
        self.assertEqual(corps["documents"][0]["url"], "https://banque.example/sujet.pdf")
        self.assertEqual(corps["documents"][1]["url"], "https://banque.example/rapport.pdf")
        self.assertIn("<fidelite_au_rapport>", corps["prompts"]["brut"])
        self.assertIn("Aucun corrigé", corps["production"][0])

    def test_rapport_de_la_session_precedente(self):
        ExamContext.objects.create(
            slug="mines-ponts_mp_maths-2_2025",
            concours="Mines-Ponts",
            filiere="MP",
            matiere="Maths 2",
            annee=2025,
            rapport_url="https://banque.example/rapport-2025.pdf",
        )
        # Registre sans rapport 2026 pour cette épreuve (cas des banques pas encore parues).
        sujet_officiel, _ = urls_epreuve("Mines-Ponts", "MP", "Maths 2", 2026)
        with patch("catalog.fiches.urls_epreuve", return_value=(sujet_officiel, None)):
            rapport = self._get(SLUG).json()["documents"][1]
        self.assertEqual(rapport["type"], "rapport_anterieur")
        self.assertEqual(rapport["url"], "https://banque.example/rapport-2025.pdf")

    def test_ecricome_rapport_avec_avertissement_corrige_officiel(self):
        """ECRICOME (lien seulement) : le « rapport » du registre est le PDF d'annales, qui
        contient le corrigé officiel. La pièce le dit ; le prompt n'annonce que les pages du
        rapport, extraites sans le corrigé."""
        ExamContext.objects.create(
            slug="ecricome_ecg_maths-approfondies_2026",
            concours="ECRICOME",
            filiere="ECG",
            matiere="Maths approfondies",
            annee=2026,
            has_sujet=True,
        )
        corps = self._get("ecricome_ecg_maths-approfondies_2026").json()
        _, annales = urls_epreuve("ECRICOME", "ECG", "Maths approfondies", 2026)
        rapport = corps["documents"][1]
        self.assertEqual(rapport["url"], annales)
        self.assertIn("corrigé officiel", rapport["libelle"])
        self.assertIn("Ne le joignez pas tel quel", rapport["note"])
        for prompt in corps["prompts"].values():
            self.assertIn("sans le corrigé officiel", prompt)
            self.assertIn("Aucun corrigé officiel n'est joint", prompt)

    def test_slug_inconnu(self):
        self.assertEqual(self._get("inconnue_mp_maths_2026").status_code, 404)

    def test_sujet_iep_html_ouvre_la_banque_sans_pdf_fictif(self):
        for annee in (2025, 2026):
            with self.subTest(annee=annee):
                slug = f"iep_1a_questions-contemporaines_{annee}"
                ExamContext.objects.create(
                    slug=slug,
                    concours="IEP",
                    filiere="1A",
                    matiere="Questions contemporaines",
                    annee=annee,
                )
                officiel, _ = urls_epreuve("IEP", "1A", "Questions contemporaines", annee)
                entetes = {"HTTP_X_BELLECOPIE_FRONT": settings.BELLECOPIE_FRONT_SECRET}
                fiche = self.client.get(f"/api/catalog/epreuves/{slug}/", **entetes).json()
                self.assertTrue(fiche["has_sujet"])
                self.assertFalse(fiche["has_sujet_pdf"])
                self.assertEqual(fiche["sujet_url"], officiel)
                sujet = self._get(slug).json()["documents"][0]
                self.assertEqual(sujet["url"], officiel)
                self.assertEqual(sujet["libelle"], "Sujet officiel (page HTML)")


class LienDocumentTests(TestCase):
    def test_officiel_puis_pdf_heberge(self):
        from catalog.presence import PresenceDocuments
        from catalog.prompt_vue import _lien

        ep = ExamContext(
            concours="Mines-Ponts", filiere="MP", matiere="Maths 2", annee=2026, slug="m_2026"
        )
        avec_pdf = PresenceDocuments(sujet_pdf=True)
        with patch("catalog.fiches.urls_epreuve", return_value=(None, None)):
            self.assertEqual(
                _lien(ep, avec_pdf, "sujet"),
                "/api/catalog/documents/annales/mines-ponts/mp/maths-2/2026/sujet.pdf",
            )
            self.assertIsNone(_lien(ep, PresenceDocuments(), "sujet"))
        ep.sujet_url = "https://banque.example/s.pdf"
        self.assertEqual(_lien(ep, avec_pdf, "sujet"), "https://banque.example/s.pdf")
