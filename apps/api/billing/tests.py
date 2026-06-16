"""Tests de la facturation : jetons (consommation/recharge/audit), application d'offre,
effet métier du webhook (sans SDK Stripe) et API publique/privée.

Lancer depuis `apps/api/` : `python manage.py test billing`
"""

from __future__ import annotations

from datetime import datetime, timezone

from django.contrib.auth.models import User
from django.test import TestCase

from . import services, stripe_service
from .models import Abonnement, Mouvement, Offre, Portefeuille
from .services import JetonsInsuffisants


class JetonsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("elodie", password="x")
        services.provisionner(self.user)

    def test_provision_dote_offre_gratuite_et_jetons(self):
        ab = self.user.abonnement
        self.assertEqual(ab.offre.code, "gratuit")
        self.assertEqual(self.user.portefeuille.solde, 20)   # cf. seed
        # Un mouvement de crédit initial est journalisé.
        self.assertEqual(Mouvement.objects.filter(delta=20).count(), 1)

    def test_provision_idempotente(self):
        services.provisionner(self.user)   # 2e appel : ne recharge pas
        self.assertEqual(self.user.portefeuille.solde, 20)
        self.assertEqual(Portefeuille.objects.count(), 1)

    def test_consommer_debite_et_journalise(self):
        solde = services.consommer(self.user, 5, motif="tuteur_message")
        self.assertEqual(solde, 15)
        self.user.portefeuille.refresh_from_db()
        self.assertEqual(self.user.portefeuille.solde, 15)
        m = Mouvement.objects.latest("created_at")
        self.assertEqual((m.delta, m.motif, m.solde_apres), (-5, "tuteur_message", 15))

    def test_consommer_insuffisant_ne_debite_rien(self):
        with self.assertRaises(JetonsInsuffisants):
            services.consommer(self.user, 999, motif="tuteur_message")
        self.user.portefeuille.refresh_from_db()
        self.assertEqual(self.user.portefeuille.solde, 20)

    def test_appliquer_offre_reinitialise_le_solde_non_cumulable(self):
        services.consommer(self.user, 5, motif="tuteur_message")   # 15
        pro = Offre.objects.get(code="pro")
        services.appliquer_offre(self.user, pro)
        self.user.portefeuille.refresh_from_db()
        self.assertEqual(self.user.portefeuille.solde, pro.jetons_mensuels)   # 300, pas 315
        ab = Abonnement.objects.get(user=self.user)   # lecture fraîche (cache OneToOne périmé)
        self.assertEqual(ab.offre.code, "pro")
        self.assertEqual(ab.statut, Abonnement.ACTIF)


class WebhookEffetTests(TestCase):
    """Effet métier du webhook, testé sur la couche pure (sans appel réseau Stripe)."""

    def setUp(self):
        self.user = User.objects.create_user("hugo", password="x")
        services.provisionner(self.user)
        self.user.abonnement.stripe_customer_id = "cus_42"
        self.user.abonnement.save()
        self.pro = Offre.objects.get(code="pro")
        self.pro.stripe_price_id = "price_pro"
        self.pro.save()

    def _sub(self, **extra):
        sub = {
            "id": "sub_1",
            "customer": "cus_42",
            "current_period_end": int(datetime(2030, 1, 1, tzinfo=timezone.utc).timestamp()),
            "items": {"data": [{"price": {"id": "price_pro"}}]},
        }
        sub.update(extra)
        return sub

    def test_appliquer_subscription_active_le_palier_et_recharge(self):
        stripe_service._appliquer_subscription(
            self._sub(), statut=Abonnement.ACTIF, recharger=True
        )
        self.user.abonnement.refresh_from_db()
        self.user.portefeuille.refresh_from_db()
        self.assertEqual(self.user.abonnement.offre.code, "pro")
        self.assertEqual(self.user.abonnement.stripe_subscription_id, "sub_1")
        self.assertEqual(self.user.portefeuille.solde, 300)
        self.assertIsNotNone(self.user.abonnement.periode_fin)

    def test_resilier_revient_au_gratuit(self):
        stripe_service._appliquer_subscription(
            self._sub(), statut=Abonnement.ACTIF, recharger=True
        )
        stripe_service._resilier(self._sub())
        self.user.abonnement.refresh_from_db()
        self.assertEqual(self.user.abonnement.offre.code, "gratuit")
        self.assertEqual(self.user.abonnement.statut, Abonnement.ANNULE)


class ApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("nina", password="motdepasse42")
        services.provisionner(self.user)

    def test_offres_publiques(self):
        r = self.client.get("/api/billing/offres/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.json()), 3)

    def test_mon_plan_exige_authentification(self):
        self.assertEqual(self.client.get("/api/billing/mon-plan/").status_code, 403)

    def test_mon_plan_connecte(self):
        self.client.force_login(self.user)
        r = self.client.get("/api/billing/mon-plan/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["offre"]["code"], "gratuit")
        self.assertEqual(r.json()["jetons"], 20)

    def test_checkout_503_si_stripe_non_configure(self):
        # Prix Stripe renseigné mais STRIPE_SECRET_KEY absente (défaut en test) → 503.
        Offre.objects.filter(code="pro").update(stripe_price_id="price_test")
        self.client.force_login(self.user)
        r = self.client.post("/api/billing/checkout/", {"offre": "pro"})
        self.assertEqual(r.status_code, 503)

    def test_checkout_400_offre_inconnue(self):
        self.client.force_login(self.user)
        r = self.client.post("/api/billing/checkout/", {"offre": "diamant"})
        self.assertEqual(r.status_code, 400)
