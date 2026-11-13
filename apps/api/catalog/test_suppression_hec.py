"""Migration 0014 : suppression des 9 anciennes fiches « HEC » 2025 (renommées BCE)."""

from __future__ import annotations

import importlib

from django.apps import apps as registre_apps
from django.test import TestCase
from django.utils import timezone

from catalog.client_front import AvecFront
from catalog.fiches_registre import creer_fiches_registre
from catalog.models import ExamContext, GeneratedCopy, VueEpreuve
from catalog.test_bce import _alias_hec
from catalog.test_sync_r2 import _commande
from discussions.models import DiscussionThread, ModificationHumaine

migration = importlib.import_module("catalog.migrations.0014_suppression_fiches_hec")
ANCIENS = migration.ANCIENS_SLUGS_HEC

ANCIEN = "hec_ecg_esh_2025"
NOUVEAU = "bce_ecg_esh-essec-hec_2025"


def _migrer() -> list[str]:
    lignes: list[str] = []
    migration.supprimer_fiches_hec(registre_apps, None, ecrire=lignes.append)
    return lignes


def _fiche(slug: str, **champs) -> ExamContext:
    concours, filiere, matiere, annee = slug.split("_")
    return ExamContext.objects.create(
        concours=concours.upper(),
        filiere=filiere.upper(),
        matiere=matiere,
        annee=int(annee),
        slug=slug,
        **champs,
    )


class ListeFigeeTests(TestCase):
    def test_liste_de_la_migration_est_la_partie_hec_des_alias(self):
        self.assertEqual(ANCIENS, _alias_hec())
        self.assertEqual(len(ANCIENS), 9)


class SuppressionTests(TestCase):
    def test_fiches_vides_supprimees_et_vues_reportees(self):
        for ancien in ANCIENS:
            _fiche(ancien)
        _fiche(NOUVEAU, nb_vues=4)
        ExamContext.objects.filter(slug=ANCIEN).update(nb_vues=3)
        VueEpreuve.objects.create(
            epreuve=ExamContext.objects.get(slug=ANCIEN),
            visiteur="v" * 64,
            derniere_vue=timezone.now(),
        )
        lignes = _migrer()
        self.assertFalse(ExamContext.objects.filter(slug__in=ANCIENS).exists())
        self.assertEqual(ExamContext.objects.get(slug=NOUVEAU).nb_vues, 7)
        self.assertFalse(VueEpreuve.objects.exists())
        self.assertEqual(len(lignes), 9)
        # Deuxième passage : rien à faire, rien d'écrit.
        self.assertEqual(_migrer(), [])
        self.assertEqual(ExamContext.objects.get(slug=NOUVEAU).nb_vues, 7)

    def test_fiche_avec_copie_gardee(self):
        fiche = _fiche(ANCIEN)
        GeneratedCopy.objects.create(epreuve=fiche, provider="opus", model="m", contenu="#")
        lignes = _migrer()
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertEqual(lignes, [f"  fiche {ANCIEN} gardée : copies rattachées"])

    def test_fiche_avec_fil_ou_modification_gardee(self):
        _fiche(ANCIEN)
        _fiche("hec_ecg_hggmc_2025")
        DiscussionThread.objects.create(epreuve_slug=ANCIEN, titre="t", soft_deleted=True)
        ModificationHumaine.objects.create(
            epreuve_slug="hec_ecg_hggmc_2025", blocs="l1", contenu="x"
        )
        _migrer()
        self.assertEqual(
            set(ExamContext.objects.values_list("slug", flat=True)),
            {ANCIEN, "hec_ecg_hggmc_2025"},
        )

    def test_vues_sans_fiche_bce_gardee(self):
        _fiche(ANCIEN, nb_vues=2)
        _fiche("hec_ecg_hggmc_2025")
        lignes = _migrer()
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertFalse(ExamContext.objects.filter(slug="hec_ecg_hggmc_2025").exists())
        self.assertIn(f"  fiche {ANCIEN} gardée : 2 vue(s) sans fiche {NOUVEAU}", lignes)

    def test_autres_fiches_intactes(self):
        _fiche("hec_ecg_esh_2026")
        _fiche(NOUVEAU)
        _migrer()
        self.assertEqual(ExamContext.objects.count(), 2)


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
        for ancien in ANCIENS:
            _fiche(ancien)
        self._deployer()
        _migrer()
        self._deployer()
        slugs = set(ExamContext.objects.values_list("slug", flat=True))
        self.assertFalse(slugs & set(ANCIENS))
        self.assertLessEqual(set(ANCIENS.values()), slugs)
        self.assertFalse(ExamContext.objects.filter(concours__iexact="hec").exists())

    def test_listes_et_ancien_slug(self):
        for ancien in ANCIENS:
            _fiche(ancien)
        self._deployer()
        _migrer()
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
