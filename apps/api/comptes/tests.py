"""Comptes V1 : inscription, jetons révocables, export, suppression, schémas.

SQLite en CI : le SQL Postgres est no-op à la migration, et contrôlé ici en texte.
"""

from __future__ import annotations

from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from comptes.postgres import (
    INSTRUCTIONS_ROLES,
    ROLE_LECTURE,
    ROLE_RUNTIME,
    SCHEMA_AUTH,
    SCHEMA_CATALOGUE,
    schema_pour_table,
)
from comptes.role import ROLE_ETUDIANT

User = get_user_model()

MOT_DE_PASSE = "phrase-de-passe-solide"


class SchemaSqlTests(TestCase):
    def test_repartition_des_tables(self):
        self.assertEqual(schema_pour_table("catalogue_epreuve"), SCHEMA_CATALOGUE)
        self.assertEqual(schema_pour_table("catalogue_copieia"), SCHEMA_CATALOGUE)
        self.assertEqual(schema_pour_table("discussion_thread"), SCHEMA_CATALOGUE)
        self.assertEqual(schema_pour_table("discussion_message"), SCHEMA_CATALOGUE)
        self.assertEqual(schema_pour_table("auth_user"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_depot"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_identite_externe"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_sujet_inedit"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("django_migrations"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("django_session"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("token_blacklist_outstandingtoken"), SCHEMA_AUTH)
        self.assertIsNone(schema_pour_table("spatial_ref_sys"))

    def test_deux_roles_least_privilege(self):
        texte = "\n".join(INSTRUCTIONS_ROLES)
        self.assertIn(ROLE_RUNTIME, texte)
        self.assertIn(ROLE_LECTURE, texte)
        self.assertIn("NOSUPERUSER", texte)
        self.assertIn("NOBYPASSRLS", texte)
        self.assertIn("NOCREATEROLE", texte)
        self.assertIn(f"search_path TO {SCHEMA_AUTH}, {SCHEMA_CATALOGUE}, public", texte)
        self.assertIn(f"search_path TO {SCHEMA_CATALOGUE}", texte)
        compact = "".join(texte.split())
        self.assertIn("auth,catalogue,public", compact)
        self.assertNotIn("public,auth", compact)
        for sql in INSTRUCTIONS_ROLES:
            if ROLE_LECTURE not in sql or "GRANT" not in sql:
                continue
            self.assertNotIn("INSERT", sql)
            self.assertNotIn("UPDATE", sql)
            self.assertNotIn("DELETE", sql)
            self.assertNotIn(SCHEMA_AUTH, sql)

    def test_reglages_simplejwt(self):
        self.assertEqual(settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"], timedelta(minutes=5))
        self.assertEqual(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"], timedelta(days=1))
        self.assertTrue(settings.SIMPLE_JWT["ROTATE_REFRESH_TOKENS"])
        self.assertTrue(settings.SIMPLE_JWT["BLACKLIST_AFTER_ROTATION"])

    def test_commande_roles_exige_postgres(self):
        with self.assertRaises(CommandError):
            call_command("configurer_roles_db")


class AuthApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def _inscrire(self, email="ada@example.com", password=MOT_DE_PASSE):
        return self.client.post(
            "/api/auth/inscription/",
            {"email": email, "password": password},
            format="json",
        )

    def _jeton(self, email="ada@example.com", password=MOT_DE_PASSE):
        return self.client.post(
            "/api/auth/jeton/",
            {"email": email, "password": password},
            format="json",
        )

    def test_inscription_puis_jeton_sans_email_dans_le_claim(self):
        cree = self._inscrire()
        self.assertEqual(cree.status_code, 201)
        self.assertEqual(cree.json(), {"id": cree.json()["id"], "role": ROLE_ETUDIANT})
        self.assertNotIn("email", cree.json())
        user = User.objects.get(email="ada@example.com")
        self.assertFalse(user.is_superuser)
        self.assertFalse(user.is_staff)
        self.assertNotEqual(user.password, MOT_DE_PASSE)
        self.assertTrue(user.check_password(MOT_DE_PASSE))

        jeton = self._jeton()
        self.assertEqual(jeton.status_code, 200)
        access = AccessToken(jeton.json()["access"])
        self.assertEqual(int(access["user_id"]), user.pk)
        self.assertEqual(access["role"], ROLE_ETUDIANT)
        self.assertNotIn("email", access.payload)
        self.assertNotIn("password", access.payload)

    def test_email_en_doublon_et_mot_de_passe_faible(self):
        self.assertEqual(self._inscrire().status_code, 201)
        doublon = self._inscrire(email="Ada@example.com")
        self.assertEqual(doublon.status_code, 400)
        faible = self._inscrire(email="autre@example.com", password="123")
        self.assertEqual(faible.status_code, 400)

    def test_identifiants_invalides_et_compte_inactif(self):
        self._inscrire()
        mauvais = self._jeton(password="pas-le-bon-mot-de-passe")
        self.assertEqual(mauvais.status_code, 401)
        user = User.objects.get(email="ada@example.com")
        user.is_active = False
        user.save(update_fields=["is_active"])
        self.assertEqual(self._jeton().status_code, 401)

    def test_refresh_tourne_et_blacklist_lancien(self):
        self._inscrire()
        premier = self._jeton().json()
        tourne = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": premier["refresh"]},
            format="json",
        )
        self.assertEqual(tourne.status_code, 200)
        self.assertNotEqual(tourne.json()["refresh"], premier["refresh"])
        rejoue = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": premier["refresh"]},
            format="json",
        )
        self.assertEqual(rejoue.status_code, 401)

    def test_logout_revoque_le_refresh(self):
        self._inscrire()
        refresh = self._jeton().json()["refresh"]
        revoque = self.client.post(
            "/api/auth/jeton/revoquer/",
            {"refresh": refresh},
            format="json",
        )
        self.assertEqual(revoque.status_code, 204)
        rejoue = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": refresh},
            format="json",
        )
        self.assertEqual(rejoue.status_code, 401)
        # Deuxième révocation : toujours 204 (logout idempotent).
        encore = self.client.post(
            "/api/auth/jeton/revoquer/",
            {"refresh": refresh},
            format="json",
        )
        self.assertEqual(encore.status_code, 204)

    def test_moi_et_export_et_suppression(self):
        self._inscrire()
        jeton = self._jeton().json()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {jeton['access']}")
        moi = self.client.get("/api/auth/moi/")
        self.assertEqual(moi.status_code, 200)
        self.assertEqual(set(moi.json()), {"id", "role"})
        self.assertEqual(moi.json()["role"], ROLE_ETUDIANT)

        export = self.client.get("/api/auth/export/")
        self.assertEqual(export.status_code, 200)
        corps = export.json()
        self.assertEqual(corps["email"], "ada@example.com")
        self.assertEqual(corps["role"], ROLE_ETUDIANT)
        self.assertTrue(corps["actif"])
        self.assertIn("date_inscription", corps)
        self.assertEqual(corps["fournisseurs"], [])
        self.assertNotIn("password", corps)
        user = User.objects.get(email="ada@example.com")
        self.assertNotIn(user.password, str(corps))

        sans_mot = self.client.delete("/api/auth/compte/", {}, format="json")
        self.assertEqual(sans_mot.status_code, 400)
        self.assertTrue(User.objects.filter(email="ada@example.com").exists())

        supprime = self.client.delete(
            "/api/auth/compte/",
            {"password": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(supprime.status_code, 204)
        self.assertFalse(User.objects.filter(email="ada@example.com").exists())
        self.client.credentials()
        self.assertEqual(self._jeton().status_code, 401)

    def test_moi_anonyme_401_et_catalogue_sans_entete_front(self):
        self.assertEqual(self.client.get("/api/auth/moi/").status_code, 401)
        catalogue = self.client.get("/api/catalog/epreuves/")
        self.assertEqual(catalogue.status_code, 403)

    @override_settings(DEBUG=False)
    def test_url_publique_refusee(self):
        self._inscrire()
        r = self.client.post(
            "/api/auth/jeton/",
            {"email": "ada@example.com", "password": MOT_DE_PASSE},
            format="json",
            HTTP_X_FORWARDED_FOR="203.0.113.8",
        )
        self.assertEqual(r.status_code, 403)

    @override_settings(DEBUG=False)
    def test_url_publique_avec_secret_front_acceptee(self):
        """BFF qui hairpine encore via l'URL publique : le secret front ouvre la voie."""
        self._inscrire()
        secret = (settings.BELLECOPIE_FRONT_SECRET or "").strip()
        self.assertTrue(secret)
        r = self.client.post(
            "/api/auth/jeton/",
            {"email": "ada@example.com", "password": MOT_DE_PASSE},
            format="json",
            HTTP_X_FORWARDED_FOR="203.0.113.8",
            HTTP_X_BELLECOPIE_FRONT=secret,
        )
        self.assertEqual(r.status_code, 200)

    @override_settings(DEBUG=False)
    def test_reseau_prive_accepte(self):
        self._inscrire()
        r = self._jeton()
        self.assertEqual(r.status_code, 200)
