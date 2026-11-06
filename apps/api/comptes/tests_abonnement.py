"""Abonnement Stripe simulé : signature locale, aucun appel réseau.

Le SDK n'est pas importé au chargement de Django. Les tests du webhook
l'importent au moment de vérifier la signature, comme la vue.
"""

from __future__ import annotations

import ast
import hashlib
import hmac
import json
import sys
import time
import urllib.error
from datetime import datetime, timezone
from email.message import Message
from pathlib import Path
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.exceptions import ImproperlyConfigured
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.db.migrations.loader import MigrationLoader
from django.test import Client, TestCase, TransactionTestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from comptes import stripe_reglages
from comptes.abonnement import est_abonne, forfait_de
from comptes.models import Abonnement, AbonnementClos, EvenementStripe
from comptes.postgres import SCHEMA_AUTH, schema_pour_table
from comptes.stripe_reglages import journaliser_mode, paiement_ouvert, verifier_cle

if "stripe" in sys.modules:  # le chargement des tests suit celui de Django
    raise RuntimeError(
        "stripe est importé au démarrage. Le SDK ne doit entrer que dans comptes.stripe_vues._sdk."
    )

User = get_user_model()

SECRET = "whsec_test"
REGLAGES = {
    "STRIPE_SECRET_KEY": "sk_test_clef",
    "STRIPE_WEBHOOK_SECRET": SECRET,
    "STRIPE_PRICE_PRO": "price_pro",
    "STRIPE_PRICE_MAX": "price_max",
    "STRIPE_PRICE_ULTRA": "price_ultra",
    "BELLECOPIE_ORIGINE_PUBLIQUE": "http://127.0.0.1:3000",
}
FERME = {
    "STRIPE_SECRET_KEY": "",
    "STRIPE_WEBHOOK_SECRET": "",
    "STRIPE_PRICE_PRO": "",
    "STRIPE_PRICE_MAX": "",
    "STRIPE_PRICE_ULTRA": "",
}


def signer(payload: bytes, secret: str = SECRET, moment: int | None = None) -> str:
    horodatage = int(time.time()) if moment is None else moment
    mac = hmac.new(
        secret.encode(),
        f"{horodatage}.".encode() + payload,
        hashlib.sha256,
    ).hexdigest()
    return f"t={horodatage},v1={mac}"


def evenement(
    type_evt: str,
    objet: dict,
    identifiant: str = "evt_1",
    *,
    live: bool = False,
) -> dict:
    corps = {
        "id": identifiant,
        "object": "event",
        "type": type_evt,
        "livemode": live,
        "data": {"object": objet},
    }
    return corps


class _Session:
    def __init__(self, url: str):
        self.url = url


class _FauxStripe:
    api_key = None
    max_network_retries = 0
    checkout_params = None
    portail_params = None

    class checkout:
        class Session:
            @staticmethod
            def create(**kwargs):
                _FauxStripe.checkout_params = kwargs
                return _Session("https://checkout.stripe.com/c/pay/cs_test_abc")

    class billing_portal:
        class Session:
            @staticmethod
            def create(**kwargs):
                _FauxStripe.portail_params = kwargs
                return _Session("https://billing.stripe.com/p/session/test_abc")


def _sdk_faux():
    return _FauxStripe


class CleEtImportTests(TestCase):
    def test_quatre_combinaisons_de_mode(self):
        combinaisons = (
            ("test", "sk_test_ne_pas_afficher", False),
            ("test", "  sk_live_ne_pas_afficher", True),
            ("live", "sk_live_ne_pas_afficher", False),
            ("live", "sk_test_ne_pas_afficher", True),
        )
        for mode, cle, refuse in combinaisons:
            with self.subTest(mode=mode, refuse=refuse):
                if refuse:
                    with self.assertRaises(ImproperlyConfigured) as capture:
                        verifier_cle(mode, cle)
                    message = str(capture.exception)
                    self.assertNotIn("ne_pas_afficher", message)
                    self.assertIn(f"STRIPE_MODE={mode}", message)
                else:
                    self.assertEqual(verifier_cle(mode, cle), mode)
                    with self.assertLogs("comptes.stripe_reglages", level="INFO") as journal:
                        journaliser_mode(mode)
                    rendu = "\n".join(journal.output)
                    self.assertIn(f"Stripe : mode {mode}.", rendu)
                    self.assertNotIn("ne_pas_afficher", rendu)
                    self.assertNotIn("sk_", rendu)
        self.assertEqual(verifier_cle("", ""), "test")
        self.assertEqual(verifier_cle(None, None), "test")
        with self.assertRaises(ImproperlyConfigured) as capture:
            verifier_cle("sk_live_ne_pas_afficher", "sk_live_ne_pas_afficher")
        self.assertNotIn("ne_pas_afficher", str(capture.exception))

    def test_paiement_ouvert_suit_les_quatre_combinaisons(self):
        def lire(_identifiant, cle):
            return {"livemode": str(cle).startswith("sk_live_")}

        complet_test = {**REGLAGES, "STRIPE_MODE": "test"}
        complet_live = {
            **REGLAGES,
            "STRIPE_MODE": "live",
            "STRIPE_SECRET_KEY": "sk_live_clef",
        }
        stripe_reglages._cache_prix.clear()
        stripe_reglages._echec_prix.clear()
        with patch("comptes.stripe_reglages._lire_prix", side_effect=lire):
            with override_settings(**complet_test):
                self.assertTrue(paiement_ouvert())
            with override_settings(**complet_live):
                self.assertTrue(paiement_ouvert())
            with override_settings(**{**REGLAGES, "STRIPE_MODE": "live"}):
                self.assertFalse(paiement_ouvert())
            croise = {**REGLAGES, "STRIPE_MODE": "test", "STRIPE_SECRET_KEY": "sk_live_clef"}
            with override_settings(**croise):
                self.assertFalse(paiement_ouvert())

    def test_controle_prix_absent_du_demarrage(self):
        racine = Path(__file__).resolve().parents[1]
        for relatif in ("config/settings.py", "config/wsgi.py", "comptes/apps.py"):
            texte = (racine / relatif).read_text()
            self.assertNotIn("api.stripe.com", texte, relatif)
            self.assertNotIn("_prix_conformes", texte, relatif)

    def test_sdk_absent_des_imports_de_module(self):
        racine = Path(__file__).resolve().parents[1]
        fichiers = [
            racine / "config" / "settings.py",
            racine / "config" / "urls.py",
            racine / "config" / "wsgi.py",
            racine / "comptes" / "models.py",
            racine / "comptes" / "abonnement.py",
            racine / "comptes" / "stripe_reglages.py",
            racine / "comptes" / "stripe_vues.py",
            racine / "comptes" / "accroche_openrouter.py",
        ]
        for chemin in fichiers:
            arbre = ast.parse(chemin.read_text())
            for noeud in arbre.body:
                if isinstance(noeud, ast.Import):
                    noms = [alias.name.split(".")[0] for alias in noeud.names]
                    self.assertNotIn("stripe", noms, chemin.name)
                if isinstance(noeud, ast.ImportFrom) and noeud.module:
                    self.assertNotEqual(noeud.module.split(".")[0], "stripe", chemin.name)

    def test_tables_dans_le_schema_auth(self):
        self.assertEqual(schema_pour_table("auth_abonnement"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_evenement_stripe"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_abonnement_clos"), SCHEMA_AUTH)
        self.assertEqual(Abonnement._meta.db_table, "auth_abonnement")
        self.assertEqual(EvenementStripe._meta.db_table, "auth_evenement_stripe")
        self.assertEqual(AbonnementClos._meta.db_table, "auth_abonnement_clos")

    def test_migration_reversible(self):
        for nom in ("0005_abonnement", "0006_abonnement_clos"):
            migration = MigrationLoader(connection).get_migration("comptes", nom)
            self.assertTrue(migration.operations)
            self.assertTrue(all(operation.reversible for operation in migration.operations))


class ReversibiliteMigrationTests(TransactionTestCase):
    def test_aller_retour(self):
        executor = MigrationExecutor(connection)
        try:
            executor.migrate([("comptes", "0004_jeton_reinitialisation")])
            executor.loader.build_graph()
            tables = set(connection.introspection.table_names())
            self.assertNotIn("auth_abonnement", tables)
            self.assertNotIn("auth_evenement_stripe", tables)
            executor = MigrationExecutor(connection)
            executor.migrate([("comptes", "0005_abonnement")])
            tables = set(connection.introspection.table_names())
            self.assertIn("auth_abonnement", tables)
            self.assertIn("auth_evenement_stripe", tables)
        finally:
            MigrationExecutor(connection).migrate([("comptes", "0006_abonnement_clos")])


class _ReponseHttp:
    def __init__(self, corps: bytes, status: int = 200):
        self.status = status
        self._corps = corps

    def read(self, _taille=-1):
        return self._corps

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False


def _http_404(url: str) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(url, 404, "Not Found", Message(), None)


@override_settings(**REGLAGES, STRIPE_MODE="test")
class PrixHttpTests(TestCase):
    def setUp(self):
        stripe_reglages._cache_prix.clear()
        stripe_reglages._echec_prix.clear()
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="ada@example.com",
            email="ada@example.com",
            password="phrase-de-passe-solide",
        )
        jeton = AccessToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {jeton}")

    def test_trois_prix_du_mode_puis_cache(self):
        appels = []

        def ouvrir(requete, timeout):
            appels.append((requete.full_url, requete.get_header("Authorization"), timeout))
            return _ReponseHttp(b'{"id":"price_x","livemode":false}')

        with patch.object(stripe_reglages._ouvreur, "open", ouvrir):
            self.assertTrue(paiement_ouvert())
            self.assertEqual(self.client.get("/api/stripe/disponibilite/").json(), {"actif": True})
            self.assertTrue(paiement_ouvert())
        self.assertEqual(
            [url for url, _auth, _delai in appels],
            [
                "https://api.stripe.com/v1/prices/price_pro",
                "https://api.stripe.com/v1/prices/price_max",
                "https://api.stripe.com/v1/prices/price_ultra",
            ],
        )
        self.assertTrue(all(auth == "Bearer sk_test_clef" for _url, auth, _delai in appels))
        delais = [delai for _url, _auth, delai in appels]
        self.assertEqual(delais, [stripe_reglages._DELAI_PRIX_SECONDES] * 3)

    def test_prix_live_en_mode_test_ferme_sans_500(self):
        def ouvrir(requete, timeout):
            del timeout
            if requete.full_url.endswith("price_pro"):
                return _ReponseHttp(b'{"livemode":true,"secret":"sk_test_clef"}')
            return _ReponseHttp(b'{"livemode":false}')

        with patch.object(stripe_reglages._ouvreur, "open", ouvrir):
            with self.assertLogs("comptes.stripe_reglages", level="ERROR") as journal:
                self.assertFalse(paiement_ouvert())
            drapeau = self.client.get("/api/stripe/disponibilite/")
            with patch("comptes.stripe_vues._sdk") as sdk:
                checkout = self.client.post(
                    "/api/auth/abonnement/checkout/",
                    {"forfait": "pro"},
                    format="json",
                )
        self.assertEqual(drapeau.status_code, 200)
        self.assertEqual(drapeau.json(), {"actif": False})
        self.assertEqual(checkout.status_code, 503)
        sdk.assert_not_called()
        texte = "\n".join(journal.output)
        self.assertIn("STRIPE_PRICE_PRO", texte)
        self.assertIn("mode test", texte)
        self.assertNotIn("sk_test_clef", texte)
        self.assertNotIn("price_pro", texte)

    def test_prix_introuvable_nomme_la_variable(self):
        def ouvrir(requete, timeout):
            del timeout
            if requete.full_url.endswith("price_max"):
                raise _http_404(requete.full_url)
            return _ReponseHttp(b'{"livemode":false}')

        with (
            patch.object(stripe_reglages._ouvreur, "open", ouvrir),
            self.assertLogs("comptes.stripe_reglages", level="ERROR") as journal,
        ):
            self.assertFalse(paiement_ouvert())
            self.assertFalse(paiement_ouvert())
        texte = "\n".join(journal.output)
        self.assertIn("STRIPE_PRICE_MAX", texte)
        self.assertIn("introuvable", texte)
        self.assertNotIn("sk_test_clef", texte)
        self.assertEqual(texte.count("introuvable"), 1)
        self.assertEqual(stripe_reglages._cache_prix, set())

    def test_echec_retente_apres_une_minute_puis_succes_en_cache(self):
        horloge = {"t": 1_000.0}
        appels = []

        def ouvrir(requete, timeout):
            del timeout
            appels.append(requete.full_url)
            if len(appels) == 1:
                raise TimeoutError
            return _ReponseHttp(b'{"livemode":false}')

        with (
            patch.object(stripe_reglages._ouvreur, "open", ouvrir),
            patch("comptes.stripe_reglages.time.monotonic", lambda: horloge["t"]),
            self.assertLogs("comptes.stripe_reglages", level="ERROR") as journal,
        ):
            self.assertFalse(paiement_ouvert())
            self.assertFalse(paiement_ouvert())
            self.assertEqual(len(appels), 1)
            horloge["t"] += stripe_reglages._REPRISE_PRIX_SECONDES - 1
            self.assertFalse(paiement_ouvert())
            self.assertEqual(len(appels), 1)
            horloge["t"] += 1
            self.assertTrue(paiement_ouvert())
            self.assertTrue(paiement_ouvert())
        self.assertEqual(len(appels), 4)
        self.assertEqual(len(stripe_reglages._cache_prix), 1)
        self.assertEqual(stripe_reglages._echec_prix, {})
        self.assertNotIn("sk_", "\n".join(journal.output))

    def test_delai_depasse_ferme_sans_500(self):
        def ouvrir(_requete, _timeout):
            raise TimeoutError

        with patch.object(stripe_reglages._ouvreur, "open", ouvrir):
            with self.assertLogs("comptes.stripe_reglages", level="ERROR") as journal:
                self.assertFalse(paiement_ouvert())
            drapeau = self.client.get("/api/stripe/disponibilite/")
        self.assertEqual(drapeau.status_code, 200)
        self.assertEqual(drapeau.json(), {"actif": False})
        texte = "\n".join(journal.output)
        self.assertIn("STRIPE_PRICE_PRO", texte)
        self.assertIn("impossible", texte)
        self.assertNotIn("sk_", texte)

    def test_mode_live_exige_livemode(self):
        appels = []

        def ouvrir(requete, timeout):
            del timeout
            appels.append(requete.get_header("Authorization"))
            return _ReponseHttp(b'{"livemode":true}')

        live = {**REGLAGES, "STRIPE_MODE": "live", "STRIPE_SECRET_KEY": "sk_live_clef"}
        with (
            override_settings(**live),
            patch.object(stripe_reglages._ouvreur, "open", ouvrir),
        ):
            self.assertTrue(paiement_ouvert())
        self.assertEqual(appels, ["Bearer sk_live_clef"] * 3)

    def test_identifiant_illisible_sans_reseau(self):
        with (
            patch.object(stripe_reglages._ouvreur, "open") as ouvrir,
            override_settings(STRIPE_PRICE_PRO="sk_test_clef"),
            self.assertLogs("comptes.stripe_reglages", level="ERROR") as journal,
        ):
            self.assertFalse(paiement_ouvert())
        ouvrir.assert_not_called()
        texte = "\n".join(journal.output)
        self.assertIn("STRIPE_PRICE_PRO", texte)
        self.assertNotIn("sk_test_clef", texte)

    def test_redirection_non_suivie(self):
        gestionnaire = stripe_reglages._SansRedirection()
        self.assertIsNone(
            gestionnaire.redirect_request(None, None, 302, "", None, "https://ailleurs")
        )


@override_settings(**FERME)
class PaiementFermeTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="ada@example.com",
            email="ada@example.com",
            password="phrase-de-passe-solide",
        )
        jeton = AccessToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {jeton}")

    def test_disponibilite_et_checkout_sans_cles(self):
        self.assertFalse(paiement_ouvert())
        drapeau = self.client.get("/api/stripe/disponibilite/")
        self.assertEqual(drapeau.status_code, 200)
        self.assertEqual(drapeau.json(), {"actif": False})
        self.assertEqual(drapeau["Cache-Control"], "no-store")
        with patch("comptes.stripe_vues._sdk") as sdk:
            checkout = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "pro"},
                format="json",
            )
        self.assertEqual(checkout.status_code, 503)
        sdk.assert_not_called()

    def test_webhook_sans_secret_rejete_avant_le_sdk(self):
        with patch("comptes.stripe_vues._sdk") as sdk:
            reponse = self.client.generic(
                "POST",
                "/api/stripe/webhook/",
                data=b"{}",
                content_type="application/json",
                HTTP_STRIPE_SIGNATURE="t=1,v1=non",
            )
        self.assertEqual(reponse.status_code, 400)
        sdk.assert_not_called()

    def test_jeu_incomplet(self):
        reglage = override_settings(STRIPE_SECRET_KEY="sk_test_clef", STRIPE_PRICE_PRO="price_pro")
        with patch("comptes.stripe_reglages._ouvreur.open") as ouvrir, reglage:
            self.assertFalse(paiement_ouvert())
        ouvrir.assert_not_called()


@override_settings(**REGLAGES)
class WebhookTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="ada@example.com",
            email="ada@example.com",
            password="phrase-de-passe-solide",
        )

    def _session(self, subscription: str, identifiant: str, forfait: str = "pro") -> dict:
        return evenement(
            "checkout.session.completed",
            {
                "mode": "subscription",
                "payment_status": "paid",
                "client_reference_id": str(self.user.pk),
                "customer": "cus_test_1",
                "subscription": subscription,
                "metadata": {"user_id": str(self.user.pk), "forfait": forfait},
            },
            identifiant=identifiant,
        )

    def _maj(self, subscription: str, identifiant: str, statut: str, prix: str) -> dict:
        return evenement(
            "customer.subscription.updated",
            {
                "id": subscription,
                "customer": "cus_test_1",
                "status": statut,
                "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                "items": {"data": [{"price": {"id": prix}}]},
            },
            identifiant=identifiant,
        )

    def _facture(
        self,
        subscription: str,
        identifiant: str,
        raison: str = "subscription_cycle",
        prix: str = "price_pro",
    ) -> dict:
        return evenement(
            "invoice.paid",
            {
                "billing_reason": raison,
                "customer": "cus_test_1",
                "subscription": subscription,
                "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                "lines": {"data": [{"price": {"id": prix}}]},
            },
            identifiant=identifiant,
        )

    def _suppression(self, subscription: str, identifiant: str) -> dict:
        return evenement(
            "customer.subscription.deleted",
            {
                "id": subscription,
                "customer": "cus_test_1",
                "status": "canceled",
                "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
            },
            identifiant=identifiant,
        )

    def _poster(self, corps: dict, *, signature: str | None = None, **extra):
        payload = json.dumps(corps, separators=(",", ":")).encode()
        entete = signer(payload) if signature is None else signature
        return self.client.generic(
            "POST",
            "/api/stripe/webhook/",
            data=payload,
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE=entete,
            **extra,
        )

    def test_signature_invalide(self):
        corps = evenement("checkout.session.completed", {"mode": "subscription"})
        payload = json.dumps(corps, separators=(",", ":")).encode()
        reponse = self._poster(corps, signature="t=1,v1=deadbeef")
        self.assertEqual(reponse.status_code, 400)
        ancien = self._poster(
            corps,
            signature=signer(payload, moment=int(time.time()) - 1000),
        )
        self.assertEqual(ancien.status_code, 400)
        self.assertFalse(Abonnement.objects.filter(user=self.user).exists())
        manque = self.client.generic(
            "POST",
            "/api/stripe/webhook/",
            data=payload,
            content_type="application/json",
        )
        self.assertEqual(manque.status_code, 400)

    def test_creation_renouvellement_changement_resiliation(self):
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            creation = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "paid",
                    "client_reference_id": str(self.user.pk),
                    "customer": "cus_test_1",
                    "subscription": "sub_test_1",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                },
                identifiant="evt_creation",
            )
            self.assertEqual(self._poster(creation).status_code, 200)
            self.assertEqual(forfait_de(self.user), "pro")
            self.assertTrue(est_abonne(self.user))
            ligne = Abonnement.objects.get(user=self.user)
            self.assertEqual(ligne.statut, "actif")
            self.assertEqual(ligne.stripe_customer_id, "cus_test_1")
            self.assertEqual(ligne.stripe_subscription_id, "sub_test_1")
            accroche.assert_called_once_with(
                utilisateur_id=self.user.pk,
                forfait="pro",
                evenement="creation",
            )

            self.assertEqual(self._poster(creation).status_code, 200)
            self.assertEqual(accroche.call_count, 1)

            facture = evenement(
                "invoice.paid",
                {
                    "billing_reason": "subscription_cycle",
                    "customer": "cus_test_1",
                    "subscription": "sub_test_1",
                    "lines": {"data": [{"price": {"id": "price_pro"}}]},
                },
                identifiant="evt_cycle",
            )
            self.assertEqual(self._poster(facture).status_code, 200)
            self.assertEqual(forfait_de(self.user), "pro")
            accroche.assert_called_with(
                utilisateur_id=self.user.pk,
                forfait="pro",
                evenement="renouvellement",
            )

            changement = evenement(
                "customer.subscription.updated",
                {
                    "id": "sub_test_1",
                    "customer": "cus_test_1",
                    "status": "active",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                    "items": {"data": [{"price": {"id": "price_max"}}]},
                },
                identifiant="evt_change",
            )
            self.assertEqual(self._poster(changement).status_code, 200)
            self.assertEqual(forfait_de(self.user), "max")
            accroche.assert_called_with(
                utilisateur_id=self.user.pk,
                forfait="max",
                evenement="changement",
            )

            impaye = evenement(
                "customer.subscription.updated",
                {
                    "id": "sub_test_1",
                    "customer": "cus_test_1",
                    "status": "past_due",
                    "metadata": {"user_id": str(self.user.pk)},
                    "items": {"data": [{"price": {"id": "price_max"}}]},
                },
                identifiant="evt_du",
            )
            self.assertEqual(self._poster(impaye).status_code, 200)
            self.assertEqual(Abonnement.objects.get(user=self.user).statut, "impaye")
            self.assertTrue(est_abonne(self.user))
            self.assertEqual(accroche.call_count, 3)

            suppression = evenement(
                "customer.subscription.deleted",
                {
                    "id": "sub_test_1",
                    "customer": "cus_test_1",
                    "status": "canceled",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "max"},
                },
                identifiant="evt_fin",
            )
            self.assertEqual(self._poster(suppression).status_code, 200)
            ligne = Abonnement.objects.get(user=self.user)
            self.assertEqual(ligne.forfait, "gratuit")
            self.assertEqual(ligne.statut, "resilie")
            self.assertEqual(ligne.stripe_subscription_id, "")
            self.assertEqual(ligne.stripe_customer_id, "cus_test_1")
            self.assertFalse(est_abonne(self.user))
            self.assertEqual(accroche.call_count, 3)

    def test_ancien_code_dans_les_metadonnees(self):
        # Abonnement ouvert avant le renommage : metadata.forfait vaut encore « max5 ».
        with patch("comptes.abonnement.a_la_confirmation_du_paiement"):
            ancien = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "paid",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "max5"},
                    "customer": "cus_ancien",
                    "subscription": "sub_ancien",
                },
                identifiant="evt_ancien_code",
            )
            self.assertEqual(self._poster(ancien).status_code, 200)
        self.assertEqual(forfait_de(self.user), "max")
        self.assertTrue(est_abonne(self.user))

    def test_paiement_non_confirme_et_live_ignores(self):
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            attente = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "unpaid",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                },
                identifiant="evt_unpaid",
            )
            self.assertEqual(self._poster(attente).status_code, 200)
            self.assertEqual(forfait_de(self.user), "gratuit")
            live = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "paid",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "ultra"},
                },
                identifiant="evt_live",
                live=True,
            )
            self.assertEqual(self._poster(live).status_code, 200)
            self.assertEqual(forfait_de(self.user), "gratuit")
            accroche.assert_not_called()

    @override_settings(STRIPE_MODE="live", STRIPE_SECRET_KEY="sk_live_clef")
    def test_mode_live_applique_levenement_live(self):
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            live = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "paid",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                    "customer": "cus_live_1",
                    "subscription": "sub_live_1",
                },
                identifiant="evt_live_ok",
                live=True,
            )
            self.assertEqual(self._poster(live).status_code, 200)
            self.assertEqual(forfait_de(self.user), "pro")
            accroche.assert_called_once()
            essai = evenement(
                "checkout.session.completed",
                {
                    "mode": "subscription",
                    "payment_status": "paid",
                    "metadata": {"user_id": str(self.user.pk), "forfait": "ultra"},
                    "customer": "cus_test_1",
                    "subscription": "sub_test_1",
                },
                identifiant="evt_test_ignore",
            )
            self.assertEqual(self._poster(essai).status_code, 200)
            self.assertEqual(forfait_de(self.user), "pro")
            self.assertEqual(accroche.call_count, 1)

    def test_facture_nouvelle_forme(self):
        Abonnement.objects.create(
            user=self.user,
            forfait="pro",
            statut="actif",
            stripe_customer_id="cus_test_1",
            stripe_subscription_id="sub_test_1",
        )
        corps = evenement(
            "invoice.paid",
            {
                "billing_reason": "subscription_cycle",
                "customer": "cus_test_1",
                "parent": {"subscription_details": {"subscription": "sub_test_1"}},
                "lines": {"data": [{"pricing": {"price_details": {"price": "price_pro"}}}]},
            },
            identifiant="evt_parent",
        )
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            self.assertEqual(self._poster(corps).status_code, 200)
        accroche.assert_called_once_with(
            utilisateur_id=self.user.pk,
            forfait="pro",
            evenement="renouvellement",
        )

    def test_evenement_perime_apres_resiliation_ne_rouvre_pas(self):
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            creation = self._poster(self._session("sub_test_1", "evt_creation"))
            self.assertEqual(creation.status_code, 200)
            fin = self._poster(self._suppression("sub_test_1", "evt_fin"))
            self.assertEqual(fin.status_code, 200)
            self.assertEqual(accroche.call_count, 1)
            facture_sans_id = self._facture("sub_test_1", "evt_paid_sans_id")
            facture_sans_id["data"]["object"].pop("subscription")
            perimes = (
                self._maj("sub_test_1", "evt_actif_tardif", "active", "price_pro"),
                self._maj("sub_test_1", "evt_impaye_tardif", "past_due", "price_pro"),
                self._facture("sub_test_1", "evt_paid_tardif"),
                self._facture("sub_test_1", "evt_paid_creation", "subscription_create"),
                facture_sans_id,
                self._session("sub_test_1", "evt_checkout_tardif"),
            )
            for corps in perimes:
                self.assertEqual(self._poster(corps).status_code, 200)
                ligne = Abonnement.objects.get(user=self.user)
                self.assertEqual(ligne.forfait, "gratuit")
                self.assertEqual(ligne.statut, "resilie")
                self.assertEqual(ligne.stripe_subscription_id, "")
                self.assertEqual(ligne.stripe_customer_id, "cus_test_1")
                self.assertFalse(est_abonne(self.user))
                self.assertEqual(accroche.call_count, 1)
            self.assertTrue(
                AbonnementClos.objects.filter(stripe_subscription_id="sub_test_1").exists()
            )

    def test_reabonnement_apres_resiliation(self):
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            creation = self._poster(self._session("sub_test_1", "evt_creation"))
            self.assertEqual(creation.status_code, 200)
            fin = self._poster(self._suppression("sub_test_1", "evt_fin"))
            self.assertEqual(fin.status_code, 200)
            # created antérieur à l'écriture locale de la résiliation : le
            # webhook de clôture peut être traité après le nouvel achat.
            reprise = self._session("sub_test_2", "evt_reprise", "max")
            reprise["created"] = int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp())
            self.assertEqual(self._poster(reprise).status_code, 200)
            ligne = Abonnement.objects.get(user=self.user)
            self.assertEqual(ligne.forfait, "max")
            self.assertEqual(ligne.statut, "actif")
            self.assertEqual(ligne.stripe_subscription_id, "sub_test_2")
            self.assertEqual(ligne.stripe_customer_id, "cus_test_1")
            self.assertTrue(est_abonne(self.user))
            accroche.assert_called_with(
                utilisateur_id=self.user.pk,
                forfait="max",
                evenement="creation",
            )
            self.assertEqual(accroche.call_count, 2)

            for corps in (
                self._maj("sub_test_1", "evt_actif_tardif", "active", "price_pro"),
                self._facture("sub_test_1", "evt_paid_tardif"),
                self._maj("sub_test_1", "evt_annule_tardif", "canceled", "price_pro"),
            ):
                self.assertEqual(self._poster(corps).status_code, 200)
                ligne = Abonnement.objects.get(user=self.user)
                self.assertEqual(ligne.forfait, "max")
                self.assertEqual(ligne.statut, "actif")
                self.assertEqual(ligne.stripe_subscription_id, "sub_test_2")
                self.assertTrue(est_abonne(self.user))
                self.assertEqual(accroche.call_count, 2)

            cycle = self._facture("sub_test_2", "evt_cycle_2", prix="price_max")
            self.assertEqual(self._poster(cycle).status_code, 200)
            ligne = Abonnement.objects.get(user=self.user)
            self.assertEqual(ligne.stripe_subscription_id, "sub_test_2")
            self.assertEqual(ligne.forfait, "max")
            accroche.assert_called_with(
                utilisateur_id=self.user.pk,
                forfait="max",
                evenement="renouvellement",
            )
            self.assertFalse(
                AbonnementClos.objects.filter(stripe_subscription_id="sub_test_2").exists()
            )

    def test_resiliation_anterieure_au_registre_ignore_le_perime(self):
        """Résiliation déjà écrite sans identifiant : seul ``created`` départage.

        Avant le registre, la ligne effaçait ``stripe_subscription_id``. Un
        événement plus vieux que cette écriture ne rouvre pas. Un checkout
        plus récent, autre identifiant, reste un réabonnement.
        """
        ligne = Abonnement.objects.create(
            user=self.user,
            forfait="gratuit",
            statut="resilie",
            stripe_customer_id="cus_test_1",
            stripe_subscription_id="",
        )
        resilie_le = datetime(2024, 6, 1, tzinfo=timezone.utc)
        Abonnement.objects.filter(pk=ligne.pk).update(mis_a_jour_le=resilie_le)
        ancien = int(datetime(2024, 5, 1, tzinfo=timezone.utc).timestamp())
        recent = int(datetime(2024, 7, 1, tzinfo=timezone.utc).timestamp())
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            actif = self._maj("sub_test_1", "evt_actif_ancien", "active", "price_pro")
            actif["created"] = ancien
            paye = self._facture("sub_test_1", "evt_paid_ancien")
            paye["created"] = ancien
            self.assertEqual(self._poster(actif).status_code, 200)
            self.assertEqual(self._poster(paye).status_code, 200)
            self.assertEqual(Abonnement.objects.get(user=self.user).statut, "resilie")
            self.assertFalse(est_abonne(self.user))
            accroche.assert_not_called()

            reprise = self._session("sub_test_2", "evt_reprise", "max")
            reprise["created"] = recent
            self.assertEqual(self._poster(reprise).status_code, 200)
        ligne = Abonnement.objects.get(user=self.user)
        self.assertEqual(ligne.forfait, "max")
        self.assertEqual(ligne.statut, "actif")
        self.assertEqual(ligne.stripe_subscription_id, "sub_test_2")
        accroche.assert_called_once_with(
            utilisateur_id=self.user.pk,
            forfait="max",
            evenement="creation",
        )

    def test_facture_ancienne_sur_abonnement_ouvert_confirme_le_renouvellement(self):
        """Une facture plus ancienne qu'une mise à jour reste un paiement.

        Comparer seulement ``created`` ferait sauter ce renouvellement : Stripe
        émet souvent la facture avant ``customer.subscription.updated``.
        """
        with patch("comptes.abonnement.a_la_confirmation_du_paiement") as accroche:
            creation = self._poster(self._session("sub_test_1", "evt_creation"))
            self.assertEqual(creation.status_code, 200)
            maj = self._maj("sub_test_1", "evt_periode", "active", "price_pro")
            maj["created"] = 1_700_000_100
            facture = self._facture("sub_test_1", "evt_cycle")
            facture["created"] = 1_700_000_000
            self.assertEqual(self._poster(maj).status_code, 200)
            self.assertEqual(self._poster(facture).status_code, 200)
        self.assertEqual(forfait_de(self.user), "pro")
        self.assertEqual(Abonnement.objects.get(user=self.user).statut, "actif")
        accroche.assert_called_with(
            utilisateur_id=self.user.pk,
            forfait="pro",
            evenement="renouvellement",
        )

    def test_webhook_public_derriere_un_proxy(self):
        corps = evenement(
            "checkout.session.completed",
            {
                "mode": "subscription",
                "payment_status": "paid",
                "metadata": {"user_id": str(self.user.pk), "forfait": "pro"},
                "customer": "cus_proxy",
                "subscription": "sub_proxy",
            },
            identifiant="evt_proxy",
        )
        payload = json.dumps(corps, separators=(",", ":")).encode()
        client = Client(enforce_csrf_checks=True)
        with override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"]):
            reponse = client.generic(
                "POST",
                "/api/stripe/webhook/",
                data=payload,
                content_type="application/json",
                HTTP_STRIPE_SIGNATURE=signer(payload),
                HTTP_X_FORWARDED_FOR="203.0.113.4",
            )
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(forfait_de(self.user), "pro")


@override_settings(**REGLAGES)
class CheckoutTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="ada@example.com",
            email="ada@example.com",
            password="phrase-de-passe-solide",
        )
        jeton = AccessToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {jeton}")
        _FauxStripe.checkout_params = None
        _FauxStripe.portail_params = None
        stripe_reglages._cache_prix.clear()
        stripe_reglages._echec_prix.clear()
        lecture = patch("comptes.stripe_reglages._lire_prix", return_value={"livemode": False})
        lecture.start()
        self.addCleanup(lecture.stop)

    def test_checkout_abonnement_puis_portail(self):
        self.assertTrue(paiement_ouvert())
        self.assertEqual(self.client.get("/api/stripe/disponibilite/").json(), {"actif": True})
        with patch("comptes.stripe_vues._sdk", _sdk_faux):
            reponse = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "pro"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse.json()["url"], "https://checkout.stripe.com/c/pay/cs_test_abc")
        params = _FauxStripe.checkout_params
        self.assertEqual(params["mode"], "subscription")
        self.assertEqual(params["line_items"], [{"price": "price_pro", "quantity": 1}])
        self.assertEqual(params["client_reference_id"], str(self.user.pk))
        self.assertEqual(params["customer_email"], "ada@example.com")
        self.assertNotIn("customer", params)
        self.assertEqual(
            params["success_url"],
            "http://127.0.0.1:3000/abonnement/merci?session_id={CHECKOUT_SESSION_ID}",
        )
        self.assertEqual(params["cancel_url"], "http://127.0.0.1:3000/abonnement/annule")
        self.assertEqual(params["metadata"]["forfait"], "pro")
        self.assertEqual(params["subscription_data"]["metadata"]["user_id"], str(self.user.pk))

        lecture = self.client.get("/api/auth/abonnement/")
        self.assertEqual(
            lecture.json(),
            {"forfait": "gratuit", "statut": "aucun", "portail": False},
        )
        Abonnement.objects.create(
            user=self.user,
            forfait="pro",
            statut="actif",
            stripe_customer_id="cus_ada",
            stripe_subscription_id="sub_ada",
        )
        with patch("comptes.stripe_vues._sdk", _sdk_faux):
            conflit = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "ultra"},
                format="json",
            )
            portail = self.client.post("/api/auth/abonnement/portail/", {}, format="json")
        self.assertEqual(conflit.status_code, 409)
        self.assertEqual(portail.status_code, 200)
        self.assertTrue(portail.json()["url"].startswith("https://billing.stripe.com/"))
        self.assertEqual(_FauxStripe.portail_params["customer"], "cus_ada")
        self.assertEqual(_FauxStripe.portail_params["return_url"], "http://127.0.0.1:3000/compte")
        etat = self.client.get("/api/auth/abonnement/").json()
        self.assertEqual(etat["forfait"], "pro")
        self.assertTrue(etat["portail"])

    def test_reprise_apres_resiliation_reutilise_le_client(self):
        Abonnement.objects.create(
            user=self.user,
            forfait="gratuit",
            statut="resilie",
            stripe_customer_id="cus_ada",
            stripe_subscription_id="",
        )
        with patch("comptes.stripe_vues._sdk", _sdk_faux):
            reponse = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "ultra"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(_FauxStripe.checkout_params["customer"], "cus_ada")
        self.assertNotIn("customer_email", _FauxStripe.checkout_params)
        self.assertEqual(
            _FauxStripe.checkout_params["line_items"],
            [{"price": "price_ultra", "quantity": 1}],
        )

    def test_checkout_accepte_lancien_code(self):
        with patch("comptes.stripe_vues._sdk", _sdk_faux):
            reponse = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "max20"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(
            _FauxStripe.checkout_params["line_items"],
            [{"price": "price_ultra", "quantity": 1}],
        )

    def test_export_porte_le_forfait_pas_les_identifiants_stripe(self):
        export = self.client.get("/api/auth/export/")
        self.assertEqual(export.json()["abonnement"], {"forfait": "gratuit", "statut": "aucun"})
        self.assertNotIn("cus_", str(export.json()["abonnement"]))

    def test_forfait_inconnu_et_anonyme(self):
        with patch("comptes.stripe_vues._sdk", _sdk_faux):
            inconnu = self.client.post(
                "/api/auth/abonnement/checkout/",
                {"forfait": "etoile"},
                format="json",
            )
        self.assertEqual(inconnu.status_code, 400)
        self.client.credentials()
        anonyme = self.client.post(
            "/api/auth/abonnement/checkout/",
            {"forfait": "pro"},
            format="json",
        )
        self.assertEqual(anonyme.status_code, 401)
