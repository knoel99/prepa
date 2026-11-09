"""Fournisseurs : sujet vérifié, pas de rattachement, identifiants absents fermés."""

from __future__ import annotations

import builtins
import json
import os
import time
from contextlib import contextmanager
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase
from jwt.algorithms import ECAlgorithm
from rest_framework.test import APIClient

from comptes.identite import RattachementNonImplemente, resoudre_compte
from comptes.models import IdentiteExterne
from comptes.verification import reinitialiser_decouverte

User = get_user_model()

MOT_DE_PASSE = "phrase-de-passe-solide"
CLES_ENV = (
    "GOOGLE_CLIENT_ID",
    "APPLE_CLIENT_ID",
    "APPLE_TEAM_ID",
    "APPLE_KEY_ID",
    "APPLE_PRIVATE_KEY",
    "GITHUB_CLIENT_ID",
    "GITHUB_CLIENT_SECRET",
    "OPENAI_CLIENT_ID",
    "OPENAI_CLIENT_SECRET",
)
ETAT = "etat-de-test-assez-long"
NONCE = "nonce-de-test-assez-long"
DEFI = "a" * 43
REDIRECT_GITHUB = "http://127.0.0.1:3000/compte/oauth/github/retour"
REDIRECT_APPLE = "https://sujet-corriges.ai/compte/oauth/apple/retour"
REDIRECT_OPENAI = "https://sujet-corriges.ai/compte/oauth/openai/retour"


def _paire_ec():
    cle = ec.generate_private_key(ec.SECP256R1())
    pem = cle.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ).decode()
    jwk = json.loads(ECAlgorithm.to_jwk(cle.public_key()))
    jwk["kid"] = "cle-test"
    jwk["alg"] = "ES256"
    return pem, {"keys": [jwk]}


def _jeton(pem: str, claims: dict) -> str:
    return jwt.encode(claims, pem, algorithm="ES256", headers={"kid": "cle-test", "alg": "ES256"})


@contextmanager
def _import_transport_google_absent(message="No module named 'requests'"):
    """Simule l'ImportError de google.auth.transport.requests, paquet installé ou non."""
    original = builtins.__import__

    def importe(nom, *args, **kwargs):
        depuis = kwargs.get("fromlist")
        if depuis is None and len(args) >= 3:
            depuis = args[2]
        if nom == "google.auth.transport" and depuis and "requests" in depuis:
            raise ImportError(message)
        return original(nom, *args, **kwargs)

    with patch("builtins.__import__", side_effect=importe):
        yield


class HttpFaux:
    def __init__(self):
        self.requetes: list[dict] = []
        self.routes: dict[str, dict | callable] = {}

    def envoyer(self, url, *, methode="GET", corps=None, entetes=None):
        self.requetes.append(
            {"url": url, "methode": methode, "corps": corps, "entetes": entetes or {}}
        )
        for prefixe, reponse in self.routes.items():
            if url.startswith(prefixe):
                if callable(reponse):
                    return reponse(url, methode, corps, entetes)
                return reponse
        raise AssertionError(url)


class ResolutionTests(TestCase):
    def test_sujet_connu_roulevre_sans_creer(self):
        user = resoudre_compte(
            fournisseur="google",
            emetteur="https://accounts.google.com",
            identifiant_client="client-test",
            sujet="sujet-1",
            email="ada@example.com",
        )
        encore = resoudre_compte(
            fournisseur="google",
            emetteur="https://accounts.google.com",
            identifiant_client="client-test",
            sujet="sujet-1",
            email=None,
        )
        self.assertEqual(user.pk, encore.pk)
        self.assertEqual(User.objects.count(), 1)
        self.assertFalse(user.has_usable_password())

    def test_email_deja_connu_ne_rattache_pas(self):
        User.objects.create_user("ada@example.com", "ada@example.com", MOT_DE_PASSE)
        with self.assertRaises(RattachementNonImplemente):
            resoudre_compte(
                fournisseur="google",
                emetteur="https://accounts.google.com",
                identifiant_client="client-test",
                sujet="autre-sujet",
                email="Ada@example.com",
            )
        self.assertEqual(IdentiteExterne.objects.count(), 0)
        self.assertEqual(User.objects.count(), 1)
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))


class FournisseursApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self._vider_env()
        reinitialiser_decouverte()

    def tearDown(self):
        self._vider_env()
        reinitialiser_decouverte()

    def _vider_env(self):
        for cle in CLES_ENV:
            os.environ.pop(cle, None)

    def _poser(self, **valeurs):
        os.environ.update(valeurs)

    def test_sans_identifiant_le_mot_de_passe_tient(self):
        config = self.client.get("/api/auth/fournisseurs/")
        self.assertEqual(config.status_code, 200)
        self.assertEqual(
            config.json(),
            {"google": None, "apple": None, "github": False, "openai": False},
        )
        inscrit = self.client.post(
            "/api/auth/inscription/",
            {"email": "ada@example.com", "password": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(inscrit.status_code, 201)
        google = self.client.post(
            "/api/auth/google/",
            {"credential": "a.b.c"},
            format="json",
        )
        self.assertEqual(google.status_code, 503)
        jeton = self.client.post(
            "/api/auth/jeton/",
            {"email": "ada@example.com", "password": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(jeton.status_code, 200)
        self.assertEqual(
            self.client.get(
                "/api/catalog/epreuves/",
                HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            ).status_code,
            200,
        )

    def test_configuration_ne_renvoie_pas_le_secret(self):
        self._poser(
            GITHUB_CLIENT_ID="id-github",
            GITHUB_CLIENT_SECRET="secret-github-ne-pas-fuir",
            APPLE_CLIENT_ID="com.exemple",
            OPENAI_CLIENT_ID="oaiapp_exemple",
            OPENAI_CLIENT_SECRET="secret-openai-ne-pas-fuir",
        )
        corps = self.client.get("/api/auth/fournisseurs/").json()
        texte = json.dumps(corps)
        self.assertNotIn("secret-github-ne-pas-fuir", texte)
        self.assertNotIn("secret-openai-ne-pas-fuir", texte)
        self.assertTrue(corps["github"])
        self.assertTrue(corps["openai"])
        self.assertIsNone(corps["apple"])

    def test_google_cree_puis_refuse_un_email_connu(self):
        self._poser(GOOGLE_CLIENT_ID="client-google.apps.googleusercontent.com")

        def faux_jeton(credential, client_id):
            self.assertEqual(client_id, "client-google.apps.googleusercontent.com")
            self.assertEqual(credential, "entete.corps.signature")
            return {
                "iss": "https://accounts.google.com",
                "sub": "sujet-google",
                "email": "ada@example.com",
                "aud": client_id,
            }

        with patch("comptes.verification._verifier_jeton_google", side_effect=faux_jeton):
            cree = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(cree.status_code, 200)
        self.assertFalse(cree.json()["mot_de_passe"])
        user = User.objects.get(email="ada@example.com")
        self.assertFalse(user.has_usable_password())
        self.assertFalse(user.is_staff)

        with patch(
            "comptes.verification._verifier_jeton_google",
            return_value={
                "iss": "https://accounts.google.com",
                "sub": "autre",
                "email": "ada@example.com",
            },
        ):
            conflit = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(conflit.status_code, 409)
        self.assertEqual(conflit.json()["code"], "rattachement_non_implemente")
        self.assertEqual(IdentiteExterne.objects.count(), 1)
        self.assertIn("n'est pas implémenté", conflit.json()["detail"])

        with patch(
            "comptes.verification._verifier_jeton_google",
            return_value={"iss": "https://mauvais.example", "sub": "x", "email": "x@example.com"},
        ):
            mauvais = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(mauvais.status_code, 400)
        self.assertEqual(User.objects.count(), 1)
        jeton = self.client.post(
            "/api/auth/jeton/",
            {"email": "ada@example.com", "password": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(jeton.status_code, 401)

    def test_google_jeton_invalide_echoue_la_verification(self):
        self._poser(GOOGLE_CLIENT_ID="client-google.apps.googleusercontent.com")
        with patch(
            "google.oauth2.id_token.verify_oauth2_token",
            side_effect=ValueError("Wrong number of segments in token"),
        ) as verifie:
            reponse = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 400)
        self.assertEqual(reponse.json()["code"], "verification")
        verifie.assert_called_once()
        self.assertEqual(verifie.call_args.args[0], "entete.corps.signature")
        self.assertEqual(verifie.call_args.args[2], "client-google.apps.googleusercontent.com")

    def test_google_jeton_valide_ouvre_une_session(self):
        self._poser(GOOGLE_CLIENT_ID="client-google.apps.googleusercontent.com")
        claims = {
            "iss": "https://accounts.google.com",
            "sub": "sujet-reel",
            "email": "ada@example.com",
            "aud": "client-google.apps.googleusercontent.com",
        }
        with patch("google.oauth2.id_token.verify_oauth2_token", return_value=claims) as verifie:
            reponse = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 200, reponse.content)
        verifie.assert_called_once()
        self.assertFalse(reponse.json()["mot_de_passe"])
        self.assertEqual(User.objects.get().email, "ada@example.com")

    def test_google_import_absent_journalise_sans_fuir(self):
        self._poser(GOOGLE_CLIENT_ID="client-google.apps.googleusercontent.com")
        message = "The requests library is not installed"
        with (
            _import_transport_google_absent(message),
            self.assertLogs("comptes.verification", level="ERROR") as journal,
        ):
            reponse = self.client.post(
                "/api/auth/google/",
                {"credential": "entete.corps.signature"},
                format="json",
            )
        self.assertEqual(reponse.status_code, 503)
        corps = reponse.json()
        self.assertEqual(corps["code"], "fournisseur_absent")
        self.assertEqual(corps["detail"], "Ce fournisseur n'est pas configuré.")
        self.assertNotIn(message, reponse.content.decode())
        self.assertNotIn("ImportError", reponse.content.decode())
        texte = "\n".join(journal.output)
        self.assertIn("ImportError", texte)
        self.assertIn(message, texte)

    def test_github_echange_et_profil_sans_autre_url(self):
        self._poser(GITHUB_CLIENT_ID="id-github", GITHUB_CLIENT_SECRET="secret-github")
        faux = HttpFaux()
        with patch("comptes.verification.http_defaut", faux):
            autorise = self.client.post(
                "/api/auth/github/autoriser/",
                {
                    "state": ETAT,
                    "code_challenge": DEFI,
                    "redirect_uri": REDIRECT_GITHUB,
                },
                format="json",
            )
        self.assertEqual(autorise.status_code, 200)
        morceaux = urlsplit(autorise.json()["url"])
        self.assertEqual(
            f"{morceaux.scheme}://{morceaux.netloc}{morceaux.path}",
            "https://github.com/login/oauth/authorize",
        )
        requete = parse_qs(morceaux.query)
        self.assertEqual(requete["code_challenge_method"], ["S256"])
        self.assertEqual(requete["scope"], ["user"])
        self.assertEqual(requete["state"], [ETAT])
        self.assertNotIn("client_secret", requete)

        faux.routes["https://github.com/login/oauth/access_token"] = {
            "access_token": "gho_test",
            "token_type": "bearer",
            "scope": "user",
        }
        faux.routes["https://api.github.com/user"] = {
            "id": 42,
            "login": "ada",
            "email": "ada@example.com",
        }
        with patch("comptes.verification.http_defaut", faux):
            fini = self.client.post(
                "/api/auth/github/",
                {
                    "code": "code-test",
                    "redirect_uri": REDIRECT_GITHUB,
                    "code_verifier": "verificateur-test",
                },
                format="json",
            )
        self.assertEqual(fini.status_code, 200)
        self.assertFalse(fini.json()["mot_de_passe"])
        urls = [appel["url"] for appel in faux.requetes]
        self.assertIn("https://github.com/login/oauth/access_token", urls)
        self.assertIn("https://api.github.com/user", urls)
        self.assertFalse(any("/user/emails" in url for url in urls))
        echange = next(appel for appel in faux.requetes if "access_token" in appel["url"])
        self.assertIn("code_verifier=verificateur-test", echange["corps"])
        self.assertIn("client_secret=secret-github", echange["corps"])

        faux.routes["https://api.github.com/user"] = {"id": 7, "login": "sans-mail", "email": None}
        with patch("comptes.verification.http_defaut", faux):
            sans_mail = self.client.post(
                "/api/auth/github/",
                {
                    "code": "code-test",
                    "redirect_uri": REDIRECT_GITHUB,
                    "code_verifier": "verificateur-test",
                },
                format="json",
            )
        self.assertEqual(sans_mail.status_code, 400)
        self.assertEqual(sans_mail.json()["code"], "email_absent")
        self.assertEqual(User.objects.count(), 1)

        jeton = fini.json()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {jeton['access']}")
        export = self.client.get("/api/auth/export/")
        self.assertEqual(export.json()["fournisseurs"], ["github"])
        refuse = self.client.delete("/api/auth/compte/", {"password": MOT_DE_PASSE}, format="json")
        self.assertEqual(refuse.status_code, 400)
        self.assertTrue(User.objects.filter(email="ada@example.com").exists())
        supprime = self.client.delete(
            "/api/auth/compte/",
            {"confirmation": "supprimer"},
            format="json",
        )
        self.assertEqual(supprime.status_code, 204)
        self.assertFalse(User.objects.exists())

    def test_apple_echange_le_code_puis_verifie_le_jeton(self):
        pem, cles = _paire_ec()
        maintenant = int(time.time())
        self._poser(
            APPLE_CLIENT_ID="com.exemple.web",
            APPLE_TEAM_ID="TEAMID1234",
            APPLE_KEY_ID="KEYID12345",
            APPLE_PRIVATE_KEY=pem,
        )
        jeton = _jeton(
            pem,
            {
                "iss": "https://appleid.apple.com",
                "sub": "sujet.apple",
                "aud": "com.exemple.web",
                "iat": maintenant,
                "exp": maintenant + 300,
                "nonce": NONCE,
                "email": "ada@example.com",
            },
        )
        faux = HttpFaux()
        faux.routes["https://appleid.apple.com/auth/token"] = {
            "access_token": "at",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "rt",
            "id_token": jeton,
        }
        faux.routes["https://appleid.apple.com/auth/keys"] = cles
        with patch("comptes.verification.http_defaut", faux):
            cree = self.client.post(
                "/api/auth/apple/",
                {"code": "code-apple", "redirect_uri": REDIRECT_APPLE, "nonce": NONCE},
                format="json",
            )
        self.assertEqual(cree.status_code, 200, cree.content)
        self.assertEqual(User.objects.get().email, "ada@example.com")
        echange = faux.requetes[0]
        self.assertEqual(echange["url"], "https://appleid.apple.com/auth/token")
        self.assertIn("grant_type=authorization_code", echange["corps"])
        self.assertIn("client_id=com.exemple.web", echange["corps"])
        self.assertNotIn(pem, echange["corps"])

        with patch("comptes.verification.http_defaut", faux):
            mauvais = self.client.post(
                "/api/auth/apple/",
                {
                    "code": "code-apple",
                    "redirect_uri": REDIRECT_APPLE,
                    "nonce": "autre-nonce-assez-long",
                },
                format="json",
            )
        self.assertEqual(mauvais.status_code, 400)
        self.assertEqual(User.objects.count(), 1)

    def test_openai_public_et_confidentiel(self):
        pem, cles = _paire_ec()
        maintenant = int(time.time())
        self._poser(OPENAI_CLIENT_ID="oaiapp_exemple")
        jeton = _jeton(
            pem,
            {
                "iss": "https://auth.openai.com",
                "sub": "sujet-openai",
                "aud": "oaiapp_exemple",
                "iat": maintenant,
                "exp": maintenant + 300,
                "nonce": NONCE,
                "email": "ada@example.com",
            },
        )
        faux = HttpFaux()
        faux.routes["https://auth.openai.com/.well-known/openid-configuration"] = {
            "issuer": "https://auth.openai.com",
            "authorization_endpoint": "https://auth.openai.com/api/accounts/authorize",
            "token_endpoint": "https://auth.openai.com/api/accounts/oauth/token",
            "jwks_uri": "https://auth.openai.com/.well-known/jwks.json",
        }
        faux.routes["https://auth.openai.com/api/accounts/oauth/token"] = {"id_token": jeton}
        faux.routes["https://auth.openai.com/.well-known/jwks.json"] = cles
        with patch("comptes.verification.http_defaut", faux):
            autorise = self.client.post(
                "/api/auth/openai/autoriser/",
                {
                    "state": ETAT,
                    "code_challenge": DEFI,
                    "nonce": NONCE,
                    "redirect_uri": REDIRECT_OPENAI,
                },
                format="json",
            )
            self.assertEqual(autorise.status_code, 200, autorise.content)
            morceaux = urlsplit(autorise.json()["url"])
            self.assertEqual(morceaux.path, "/api/accounts/authorize")
            self.assertEqual(parse_qs(morceaux.query)["scope"], ["openid profile email"])
            self.assertEqual(parse_qs(morceaux.query)["code_challenge_method"], ["S256"])
            fini = self.client.post(
                "/api/auth/openai/",
                {
                    "code": "code-openai",
                    "redirect_uri": REDIRECT_OPENAI,
                    "code_verifier": "verificateur",
                    "nonce": NONCE,
                },
                format="json",
            )
        self.assertEqual(fini.status_code, 200, fini.content)
        echange = next(appel for appel in faux.requetes if appel["url"].endswith("/oauth/token"))
        self.assertNotIn("Authorization", echange["entetes"])
        self.assertNotIn("client_secret", echange["corps"])

        self._poser(OPENAI_CLIENT_SECRET="secret ouvert/avec+signe")
        reinitialiser_decouverte()
        faux.requetes.clear()
        with patch("comptes.verification.http_defaut", faux):
            self.client.post(
                "/api/auth/openai/",
                {
                    "code": "code-openai",
                    "redirect_uri": REDIRECT_OPENAI,
                    "code_verifier": "verificateur",
                    "nonce": NONCE,
                },
                format="json",
            )
        echange = next(appel for appel in faux.requetes if appel["url"].endswith("/oauth/token"))
        self.assertTrue(echange["entetes"]["Authorization"].startswith("Basic "))
        self.assertNotIn("secret ouvert", echange["corps"])
        self.assertNotIn("client_secret", echange["corps"])
