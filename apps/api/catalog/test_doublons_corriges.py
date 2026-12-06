"""Fiches en double des corrigés publiés sous d'autres libellés que le registre.

La migration 0019 les supprime, l'alias (``ALIAS_DOUBLONS_CORRIGES``) rattache leurs
anciennes clés R2 à la fiche du registre et le front redirige leurs adresses.
"""

from __future__ import annotations

import importlib

from discussions.models import DiscussionThread, ModificationHumaine
from django.apps import apps
from django.test import TestCase
from django.utils import timezone

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug
from catalog.alias_identite import ALIAS_DOUBLONS_CORRIGES
from catalog.client_front import AvecFront
from catalog.libelles_registre import libelles_officiels
from catalog.models import ExamContext, GeneratedCopy, ValidationCorrige
from catalog.sync_corriges import cle_corrige
from catalog.test_creation_corriges import _objets
from catalog.test_sync_corriges import FauxClient, _creer

migration = importlib.import_module("catalog.migrations.0019_suppression_doublons_corriges")
DOUBLONS = migration.DOUBLONS

# L'ancien slug précède le nouveau dans l'ordre alphabétique (« - » avant « _ ») : sans
# tri des alias en dernier, la ligne naîtrait de l'ancienne clé.
ANCIEN = "agro-veto_bcpst_svt-sur-documents_2016"
NOUVEAU = "agro-veto_bcpst_svt_2016"
NATURES = ("corrige_brut", "corrige_guide")


def alias_doublons() -> dict[str, str]:
    """Ancien slug → slug de la fiche du registre, d'après la table d'alias."""
    return {
        f"{c}_{f}_{m}_{a}": "_".join((*cible, str(a)))
        for (c, f, m, a), cible in ALIAS_DOUBLONS_CORRIGES.items()
    }


def _fiche_registre(sg: str) -> ExamContext:
    c, f, m, a = sg.split("_")
    concours, filiere, matiere = libelles_officiels(c, f, m, int(a))
    return ExamContext.objects.create(
        slug=sg, concours=concours, filiere=filiere, matiere=matiere, annee=int(a), has_sujet=True
    )


def _lignes(fiche: ExamContext, natures=NATURES) -> None:
    for nature in natures:
        GeneratedCopy.objects.create(
            epreuve=fiche, provider="claude-code", model="", nature=nature, contenu="# Corrigé"
        )


class ListeFigeeTests(TestCase):
    def test_liste_de_la_migration_est_la_table_d_alias(self):
        self.assertEqual(DOUBLONS, alias_doublons())
        self.assertEqual(len(DOUBLONS), 25)

    def test_chaque_cible_est_une_fiche_du_registre_et_aucune_source(self):
        registre = {
            slug(e.concours, f, e.matiere, e.annee)
            for e in BANQUES_EXTERNES
            for f in e.filiere.split("-")
        }
        self.assertLessEqual(set(DOUBLONS.values()), registre)
        self.assertFalse(set(DOUBLONS) & registre)

    def test_libelles_du_registre_redonnent_le_slug(self):
        # La publication recalcule la clé R2 depuis ces libellés (méta du dépôt public).
        for cible in DOUBLONS.values():
            c, f, m, a = cible.split("_")
            self.assertEqual(slug(*libelles_officiels(c, f, m, int(a)), int(a)), cible)


class MigrationTests(TestCase):
    def setUp(self):
        self.doublon = ExamContext.objects.create(
            slug=ANCIEN,
            concours="Agro-Véto",
            filiere="BCPST",
            matiere="SVT sur documents",
            annee=2016,
        )
        _lignes(self.doublon)

    def _migrer(self) -> list[str]:
        sortie: list[str] = []
        migration.supprimer_doublons(apps, None, ecrire=sortie.append)
        return sortie

    def test_supprime_le_doublon_quand_la_fiche_du_registre_a_le_corrige(self):
        registre = _fiche_registre(NOUVEAU)
        _lignes(registre)
        sortie = self._migrer()
        self.assertFalse(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertEqual(GeneratedCopy.objects.filter(epreuve=registre).count(), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(
            sortie, [f"  fiche {ANCIEN} supprimée (2 ligne(s) en double de {NOUVEAU})"]
        )
        # Idempotente : un second passage ne trouve plus rien.
        self.assertEqual(self._migrer(), [])

    def test_garde_le_doublon_si_la_fiche_du_registre_manque(self):
        sortie = self._migrer()
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertEqual(sortie, [f"  fiche {ANCIEN} gardée : fiche {NOUVEAU} absente"])

    def test_garde_le_doublon_si_une_nature_manque_au_registre(self):
        _lignes(_fiche_registre(NOUVEAU), natures=("corrige_brut",))
        sortie = self._migrer()
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertEqual(sortie, [f"  fiche {ANCIEN} gardée : corrige_guide absent de {NOUVEAU}"])

    def test_garde_le_doublon_qui_porte_une_validation(self):
        _lignes(_fiche_registre(NOUVEAU))
        ValidationCorrige.objects.create(
            copie=self.doublon.copies.first(), validee_le=timezone.now()
        )
        self.assertEqual(self._migrer(), [f"  fiche {ANCIEN} gardée : validations rattachées"])
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())

    def test_garde_le_doublon_qui_porte_une_discussion(self):
        _lignes(_fiche_registre(NOUVEAU))
        DiscussionThread.objects.create(epreuve_slug=ANCIEN, titre="Question 3")
        self.assertEqual(self._migrer(), [f"  fiche {ANCIEN} gardée : discussions rattachées"])
        DiscussionThread.objects.all().delete()
        ModificationHumaine.objects.create(epreuve_slug=ANCIEN, blocs="1", contenu="texte")
        self.assertEqual(self._migrer(), [f"  fiche {ANCIEN} gardée : discussions rattachées"])
        self.assertTrue(ExamContext.objects.filter(slug=ANCIEN).exists())


class DeploiementTests(AvecFront, TestCase):
    """Anciennes et nouvelles clés sur R2 : une seule fiche par épreuve, celle du registre."""

    def test_les_deux_cles_nourrissent_la_fiche_du_registre_depuis_la_cle_canonique(self):
        for cible in DOUBLONS.values():
            _fiche_registre(cible)
        client = FauxClient(_objets(*DOUBLONS, *DOUBLONS.values()))
        bilan = _creer(client)
        self.assertEqual(bilan.erreurs, [])
        self.assertEqual(bilan.fiches_creees, [])
        self.assertFalse(
            ExamContext.objects.filter(slug__in=list(DOUBLONS)).exists(),
            "aucune fiche en double recréée",
        )
        for cible in DOUBLONS.values():
            lignes = list(GeneratedCopy.objects.filter(epreuve__slug=cible))
            self.assertEqual(sorted(ligne.nature for ligne in lignes), list(NATURES), cible)
            for ligne in lignes:
                # La ligne suit l'objet que la publication met à jour.
                self.assertEqual(ligne.meta["slug_source"], cible)
                self.assertTrue(cle_corrige(ligne).startswith(f"corriges/{cible}/"), cible)
        self.assertEqual(_creer(client).lignes_creees, [])

    def test_ancienne_cle_seule_nourrit_la_fiche_du_registre(self):
        _fiche_registre(NOUVEAU)
        bilan = _creer(FauxClient(_objets(ANCIEN)))
        self.assertEqual(bilan.fiches_creees, [])
        self.assertFalse(ExamContext.objects.filter(slug=ANCIEN).exists())
        self.assertEqual(GeneratedCopy.objects.filter(epreuve__slug=NOUVEAU).count(), 2)

    def test_ancienne_adresse_donne_la_fiche_du_registre(self):
        nouveau = DOUBLONS["centralesupelec_pc_physique-2_2025"]
        _fiche_registre(nouveau)
        r = self.client.get("/api/catalog/epreuves/centralesupelec_pc_physique-2_2025/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["slug"], nouveau)
