"""Plafonds des points publics encore ouverts, et message français du 429.

Le client de test a une seule adresse, comme le BFF. La connexion, l'inscription
et la réinitialisation se comptent donc sur l'e-mail : un étudiant n'épuise pas
le budget d'un autre.
"""

from __future__ import annotations

import time
from unittest import mock

from config.limitation import LectureAnonyme
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

User = get_user_model()
MOT_DE_PASSE = "phrase-de-passe-solide"

_TAUX = {
    "anon": "600/min",
    "auth": "30/min",
    "connexion": "10/min",
    "auth_anonyme": "300/min",
    "inscription": "10/min",
    "reinitialisation": "5/min",
    "rafraichissement": "30/min",
    "revocation": "30/min",
    "fournisseur": "120/min",
    "export": "10/min",
    "changement_mot_de_passe": "5/min",
    "verification_email": "5/min",
    "discussion": "20/min",
    "redaction_ia": "5/min",
    "entrainement": "5/min",
    "aide_ia": "5/min",
    "validation": "30/min",
    "depot": "10/min",
    # Checkout et portail Stripe (#254), même valeur que settings.
    "abonnement": "10/min",
}


def _nombre(portee: str) -> int:
    return int(settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"][portee].split("/")[0])


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ConnexionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _compte(self, email: str = "ada@example.com"):
        return User.objects.create_user(email, email, MOT_DE_PASSE)

    def _jeton(self, email: str = "ada@example.com", password: str = "pas-le-bon"):
        return self.client.post(
            "/api/auth/jeton/",
            {"email": email, "password": password},
            format="json",
        )

    def test_taux_documentes(self):
        self.assertEqual(settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"], _TAUX)

    def test_echecs_puis_retour_apres_la_fenetre(self):
        self._compte()
        self._compte("bob@example.com")
        nombre = _nombre("connexion")
        for _ in range(nombre):
            mauvais = self._jeton(email="Ada@example.com")
            self.assertEqual(mauvais.status_code, 401, mauvais.content)

        bloque = self._jeton()
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertEqual(
            bloque.json()["detail"],
            "Trop de tentatives de connexion. Réessayez dans un instant.",
        )
        self.assertRegex(bloque["Retry-After"], r"^[1-9][0-9]*$")
        self.assertEqual(len(cache.get("throttle_connexion_ada@example.com")), nombre)

        autre = self._jeton(email="bob@example.com")
        self.assertEqual(autre.status_code, 401, autre.content)
        ouvert = self._jeton(email="bob@example.com", password=MOT_DE_PASSE)
        self.assertEqual(ouvert.status_code, 200, ouvert.content)

        maintenant = time.time()
        cache.set("throttle_connexion_ada@example.com", [maintenant - 61] * nombre, 60)
        retabli = self._jeton()
        self.assertEqual(retabli.status_code, 401, retabli.content)

    def test_une_connexion_reussie_ne_compte_pas(self):
        self._compte()
        for _ in range(_nombre("connexion") + 2):
            self.assertEqual(self._jeton(password=MOT_DE_PASSE).status_code, 200)
        self.assertIsNone(cache.get("throttle_connexion_ada@example.com"))


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class InscriptionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _inscrire(self, email: str):
        return self.client.post(
            "/api/auth/inscription/",
            {"email": email, "password": MOT_DE_PASSE},
            format="json",
        )

    def test_plafond_par_adresse(self):
        nombre = _nombre("inscription")
        premiere = self._inscrire("ada@example.com")
        self.assertEqual(premiere.status_code, 201, premiere.content)
        for _ in range(nombre - 1):
            doublon = self._inscrire("Ada@example.com")
            self.assertEqual(doublon.status_code, 400, doublon.content)
        bloque = self._inscrire("ada@example.com")
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertIn("inscriptions", bloque.json()["detail"])
        self.assertIn("Retry-After", bloque)
        autre = self._inscrire("bob@example.com")
        self.assertEqual(autre.status_code, 201, autre.content)


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ReinitialisationTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _demander(self, email: str):
        return self.client.post(
            "/api/auth/mot-de-passe/oublie/",
            {"email": email},
            format="json",
        )

    def test_plafond_par_adresse_sans_bloquer_une_autre(self):
        nombre = _nombre("reinitialisation")
        for _ in range(nombre):
            ok = self._demander("ada@example.com")
            self.assertEqual(ok.status_code, 200, ok.content)
        bloque = self._demander("ada@example.com")
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertIn("réinitialisation", bloque.json()["detail"])
        self.assertRegex(bloque["Retry-After"], r"^[1-9][0-9]*$")
        autre = self._demander("bob@example.com")
        self.assertEqual(autre.status_code, 200, autre.content)


class LectureCatalogueTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.secret = settings.BELLECOPIE_FRONT_SECRET

    def _liste(self, adresse: str = "127.0.0.1"):
        return self.client.get(
            "/api/catalog/epreuves/",
            HTTP_X_BELLECOPIE_FRONT=self.secret,
            REMOTE_ADDR=adresse,
        )

    def _sujet(self, adresse: str = "127.0.0.1"):
        return self.client.get(
            "/api/catalog/epreuves/personne/sujet",
            HTTP_X_BELLECOPIE_FRONT=self.secret,
            REMOTE_ADDR=adresse,
        )

    def test_une_consultation_passe(self):
        self.assertEqual(self._liste().status_code, 200)

    def test_plafond_large_par_adresse(self):
        with mock.patch.object(LectureAnonyme, "get_rate", return_value="2/min"):
            cache.clear()
            self.assertEqual(self._liste().status_code, 200)
            self.assertEqual(self._liste().status_code, 200)
            bloque = self._liste()
            self.assertEqual(bloque.status_code, 429, bloque.content)
            self.assertEqual(
                bloque.json()["detail"],
                "Trop de consultations. Réessayez dans un instant.",
            )
            self.assertRegex(bloque["Retry-After"], r"^[1-9][0-9]*$")
            self.assertEqual(self._liste("203.0.113.8").status_code, 200)

    def test_redirection_sujet_partage_le_plafond_de_lecture(self):
        with mock.patch.object(LectureAnonyme, "get_rate", return_value="2/min"):
            cache.clear()
            self.assertEqual(self._sujet().status_code, 404)
            self.assertEqual(self._liste().status_code, 200)
            bloque = self._sujet()
            self.assertEqual(bloque.status_code, 429, bloque.content)
            self.assertIn("consultations", bloque.json()["detail"])
            self.assertIn("Retry-After", bloque)


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ExportTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.ada = User.objects.create_user("ada@example.com", "ada@example.com", MOT_DE_PASSE)
        self.bob = User.objects.create_user("bob@example.com", "bob@example.com", MOT_DE_PASSE)

    def _export(self, user):
        from rest_framework_simplejwt.tokens import AccessToken

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(user)}")
        return self.client.get("/api/auth/export/")

    def test_plafond_par_compte(self):
        from comptes.vues import ExportsCompte

        with mock.patch.object(ExportsCompte, "get_rate", return_value="2/min"):
            cache.clear()
            self.assertEqual(self._export(self.ada).status_code, 200)
            self.assertEqual(self._export(self.ada).status_code, 200)
            bloque = self._export(self.ada)
            self.assertEqual(bloque.status_code, 429, bloque.content)
            self.assertIn("exports", bloque.json()["detail"])
            self.assertIn("Retry-After", bloque)
            self.assertEqual(self._export(self.bob).status_code, 200)
