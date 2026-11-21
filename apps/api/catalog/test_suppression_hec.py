"""Anciennes fiches « HEC » 2025, renommées BCE et supprimées par la migration 0014."""

from __future__ import annotations

import importlib

from django.test import TestCase

from catalog.client_front import AvecFront
from catalog.fiches_registre import creer_fiches_registre
from catalog.models import ExamContext
from catalog.test_bce import _alias_hec
from catalog.test_sync_r2 import _commande

migration = importlib.import_module("catalog.migrations.0014_suppression_fiches_hec")
ANCIENS = migration.ANCIENS_SLUGS_HEC

ANCIEN = "hec_ecg_esh_2025"
NOUVEAU = "bce_ecg_esh-essec-hec_2025"


class ListeFigeeTests(TestCase):
    def test_liste_de_la_migration_est_la_partie_hec_des_alias(self):
        self.assertEqual(ANCIENS, _alias_hec())
        self.assertEqual(len(ANCIENS), 9)


class ApresSuppressionTests(AvecFront, TestCase):
    """Le déploiement suivant (registre puis synchro R2) ne recrée pas les fiches HEC."""

    def _deployer(self):
        cles = {
            f"annales/hec/ecg/{ancien.split('_')[2]}/2025/{nom}"
            for ancien in ANCIENS
            for nom in ("sujet.pdf", "rapport.md")
        }
        creer_fiches_registre()
        _commande(cles, set())

    def test_deploiement_ne_recree_pas_les_fiches(self):
        self._deployer()
        self._deployer()
        slugs = set(ExamContext.objects.values_list("slug", flat=True))
        self.assertFalse(slugs & set(ANCIENS))
        self.assertLessEqual(set(ANCIENS.values()), slugs)
        self.assertFalse(ExamContext.objects.filter(concours__iexact="hec").exists())

    def test_listes_et_ancien_slug(self):
        self._deployer()
        liste = self.client.get("/api/catalog/epreuves/?q=hec").json()["results"]
        self.assertFalse({e["slug"] for e in liste} & set(ANCIENS))
        facettes = self.client.get("/api/catalog/epreuves/facettes/").json()
        self.assertNotIn("HEC", facettes["concours"])
        accueil = self.client.get("/api/catalog/accueil/").json()
        self.assertNotIn("HEC", {ligne["concours"] for ligne in accueil["concours"]})
        # L'ancien slug répond toujours par la fiche BCE (alias), sans ligne HEC.
        r = self.client.get(f"/api/catalog/epreuves/{ANCIEN}/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["slug"], NOUVEAU)
