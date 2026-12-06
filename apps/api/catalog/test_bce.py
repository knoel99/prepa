"""Renommage HEC → BCE (2025) et nouvelles banques de commerce (BCE, ECRICOME).

Les objets R2 `annales/hec/ecg/<matière>/2025/…` ne bougent pas : l'alias d'identité
les rattache à la fiche BCE, la synchro vide la fiche HEC (la migration 0014 la
supprime, `test_suppression_hec`) et son slug répond par la fiche BCE. Le front redirige
l'ancienne adresse en 308 (`lib/redirections.ts`).
"""

from __future__ import annotations

import re
from pathlib import Path

from django.test import TestCase

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug
from catalog.alias_identite import ALIAS_IDENTITE
from catalog.client_front import AvecFront
from catalog.filieres import libelle_filiere
from catalog.libelles_registre import libelles_officiels
from catalog.models import ExamContext
from catalog.test_doublons_corriges import alias_doublons
from catalog.test_sync_r2 import _commande

REDIRECTIONS_TS = Path(__file__).resolve().parents[2] / "web" / "src" / "lib" / "redirections.ts"

SUJET_HEC = "annales/hec/ecg/maths-approfondies/2025/sujet.pdf"
RAPPORT_HEC_MD = "annales/hec/ecg/maths-approfondies/2025/rapport.md"
SLUG_HEC = "hec_ecg_maths-approfondies_2025"
SLUG_BCE = "bce_ecg_maths-approfondies-essec-hec_2025"


def _alias_hec() -> dict[str, str]:
    return {
        f"{c}_{f}_{m}_2025": "_".join((*cible, "2025"))
        for (c, f, m), cible in ALIAS_IDENTITE.items()
        if c == "hec"
    }


class RegistreBceTests(TestCase):
    def test_chaque_alias_hec_vise_une_fiche_bce_du_registre(self):
        slugs = {
            slug(e.concours, f, e.matiere, e.annee)
            for e in BANQUES_EXTERNES
            for f in e.filiere.split("-")
        }
        alias = _alias_hec()
        self.assertEqual(len(alias), 9)
        for ancien, nouveau in alias.items():
            with self.subTest(ancien=ancien):
                self.assertIn(nouveau, slugs)
                self.assertNotIn(ancien, slugs)

    def test_redirections_du_front_reprennent_la_table_d_alias(self):
        texte = REDIRECTIONS_TS.read_text(encoding="utf-8")
        bloc = texte.split("SLUGS_RENOMMES", 1)[1].split("};", 1)[0]
        paires = dict(re.findall(r'"?([a-z0-9_-]+)"?:\s*"([a-z0-9_-]+)"', bloc))
        # HEC 2025 → BCE, puis les fiches en double des corrigés (`test_doublons_corriges`).
        self.assertEqual(paires, {**_alias_hec(), **alias_doublons()})

    def test_libelles_officiels_bce_et_ecricome(self):
        self.assertEqual(
            libelles_officiels("bce", "ecg", "maths-approfondies-essec-hec", 2025),
            ("BCE", "ECG", "Maths approfondies (ESSEC-HEC)"),
        )
        # Épreuve commune ECG-ECT : chaque filière reçoit les libellés.
        self.assertEqual(
            libelles_officiels("bce", "ect", "synthese-de-textes-escp-hec", 2026),
            ("BCE", "ECT", "Synthèse de textes (ESCP-HEC)"),
        )
        self.assertEqual(
            libelles_officiels("ecricome", "ect", "culture-generale", 2026),
            ("ECRICOME", "ECT", "Culture générale"),
        )

    def test_filiere_ect_est_un_sigle_du_catalogue(self):
        self.assertEqual(libelle_filiere("ect"), "ECT")
        self.assertEqual(libelle_filiere("ecg-ect"), "ECG-ECT")


class SyncR2HecVersBceTests(TestCase):
    def test_cles_hec_nourrissent_la_fiche_bce_sans_supprimer_l_ancienne(self):
        ancienne = ExamContext.objects.create(
            concours="HEC",
            filiere="ECG",
            matiere="Maths approfondies",
            annee=2025,
            slug=SLUG_HEC,
            has_sujet=True,
            has_rapport=True,
            chemin_rapport_md=RAPPORT_HEC_MD,
        )
        _commande({SUJET_HEC, RAPPORT_HEC_MD}, set())
        bce = ExamContext.objects.get(slug=SLUG_BCE)
        self.assertEqual(
            (bce.concours, bce.filiere, bce.matiere),
            ("BCE", "ECG", "Maths approfondies (ESSEC-HEC)"),
        )
        self.assertEqual(bce.chemin_rapport_md, RAPPORT_HEC_MD)
        ancienne.refresh_from_db()
        self.assertEqual(ancienne.chemin_rapport_md, "")
        self.assertTrue(ExamContext.objects.filter(slug=SLUG_HEC).exists())
        self.assertEqual(ExamContext.objects.filter(annee=2025).count(), 2)

    def test_deuxieme_passage_idempotent(self):
        _commande({SUJET_HEC, RAPPORT_HEC_MD}, set())
        avant = list(ExamContext.objects.order_by("slug").values_list("slug", "chemin_rapport_md"))
        _commande({SUJET_HEC, RAPPORT_HEC_MD}, set())
        apres = list(ExamContext.objects.order_by("slug").values_list("slug", "chemin_rapport_md"))
        self.assertEqual(avant, apres)
        self.assertEqual([s for s, _ in apres], [SLUG_BCE])


class AncienSlugHecTests(AvecFront, TestCase):
    def setUp(self):
        ExamContext.objects.create(
            concours="BCE",
            filiere="ECT",
            matiere="Management (HEC)",
            annee=2025,
            slug="bce_ect_management-hec_2025",
            has_sujet=True,
        )
        ExamContext.objects.create(
            concours="HEC",
            filiere="ECG",
            matiere="Management",
            annee=2025,
            slug="hec_ecg_management_2025",
        )

    def test_ancien_slug_renvoie_la_fiche_bce(self):
        r = self.client.get("/api/catalog/epreuves/hec_ecg_management_2025/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["slug"], "bce_ect_management-hec_2025")

    def test_sujet_de_l_ancien_slug_est_celui_de_la_bce(self):
        r = self.client.get("/api/catalog/epreuves/hec_ecg_management_2025/")
        self.assertEqual(
            r.json()["sujet_url"],
            "https://www.concours-bce.com/sites/default/files/2025-04/299.pdf",
        )
