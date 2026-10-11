"""Comptes V1 : inscription, jetons révocables, export, suppression, schémas.

SQLite en CI : le SQL Postgres est no-op à la migration, et contrôlé ici en texte.
"""

from __future__ import annotations

from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from django.utils import timezone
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
        self.assertEqual(schema_pour_table("auth_ia_gratuite_jour"), SCHEMA_AUTH)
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
        cache.clear()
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

    def test_inscription_sans_confirmation_garde_la_longueur_minimale(self):
        # Le champ confirmation n'existe plus : une valeur divergente est ignorée.
        # Un mot de passe trop court reste refusé par le validateur Django.
        different = self.client.post(
            "/api/auth/inscription/",
            {
                "email": "ada@example.com",
                "password": MOT_DE_PASSE,
                "confirmation": "pas-le-meme-mot-de-passe",
            },
            format="json",
        )
        self.assertEqual(different.status_code, 201)
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))
        court = self._inscrire(email="court@example.com", password="court")
        self.assertEqual(court.status_code, 400)
        self.assertIn("password", court.json())
        self.assertNotIn("confirmation", court.json())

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
        self.assertEqual(corps["sujets_entrainement"], [])
        self.assertEqual(corps["depots"], [])
        self.assertEqual(corps["discussions"], [])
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


class ExportDepotDiscussionTests(TestCase):
    """Portabilité : dépôts et discussions du compte, rien d'un autre."""

    SLUG = "x-ens_mp_maths-a_2022"

    def setUp(self):
        self.client = APIClient()
        self.ada = User.objects.create_user("ada@example.com", "ada@example.com", MOT_DE_PASSE)
        self.bob = User.objects.create_user("bob@example.com", "bob@example.com", MOT_DE_PASSE)

    def _export(self, user):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(user)}")
        reponse = self.client.get("/api/auth/export/")
        self.assertEqual(reponse.status_code, 200)
        return reponse.json()

    def test_depot_et_discussion_du_compte_seulement(self):
        from depots.models import Depot
        from discussions.models import DiscussionMessage, DiscussionThread

        maintenant = timezone.now()
        texte = "Question 1. On montre que la suite converge, donc elle a une limite."
        depot = Depot.objects.create(
            auteur=self.ada,
            epreuve_slug=self.SLUG,
            voie="ia",
            format_source="markdown",
            nom_fichier="copie.md",
            contenu=texte,
            statut="note",
            moteur="placeholder",
            verdict={"indicatif": True, "note_jury": None, "score_qualite_20": 6.0},
            score_qualite_20=Decimal("6.0"),
            note_jury_20=Decimal("12.0"),
            synthese="Retour indicatif, pas une note de jury.",
            cree_le=maintenant,
            note_le=maintenant,
        )
        enorme = "A" * 100_000 + "QUEUE-SECRETE-ADA"
        depot_enorme = Depot.objects.create(
            auteur=self.ada,
            epreuve_slug=self.SLUG,
            voie="ia",
            format_source="markdown",
            contenu=enorme,
            statut="en_file",
        )
        depot_bob = Depot.objects.create(
            auteur=self.bob,
            epreuve_slug=self.SLUG,
            voie="ia",
            format_source="markdown",
            contenu="COPIE-PRIVEE-BOB " + ("x" * 40),
            statut="en_file",
        )

        fil_ada = DiscussionThread.objects.create(
            epreuve_slug=self.SLUG,
            titre="Convergence de la suite",
            ancre_question="question-1",
            blocs="l12 l15-18",
            auteur=self.ada,
            cree_a=maintenant,
            dernier_message_a=maintenant,
        )
        msg_ada = DiscussionMessage.objects.create(
            thread=fil_ada,
            auteur=self.ada,
            corps="Pourquoi la monotonie suffit-elle ?",
            cree_a=maintenant,
        )
        DiscussionMessage.objects.create(
            thread=fil_ada,
            auteur=self.bob,
            corps="REPONSE-PRIVEE-BOB",
            cree_a=maintenant,
        )
        fil_bob = DiscussionThread.objects.create(
            epreuve_slug=self.SLUG,
            titre="Fil de Bob",
            auteur=self.bob,
            cree_a=maintenant,
            dernier_message_a=maintenant,
        )
        DiscussionMessage.objects.create(
            thread=fil_bob, auteur=self.bob, corps="Ouverture de Bob", cree_a=maintenant
        )
        msg_rejointe = DiscussionMessage.objects.create(
            thread=fil_bob,
            auteur=self.ada,
            corps="Je rejoins ce fil.",
            cree_a=maintenant,
            soft_deleted=True,
        )
        fil_seul = DiscussionThread.objects.create(
            epreuve_slug=self.SLUG,
            titre="FIL-SEUL-BOB",
            auteur=self.bob,
        )
        DiscussionMessage.objects.create(
            thread=fil_seul, auteur=self.bob, corps="MESSAGE-SEUL-BOB", cree_a=maintenant
        )

        ada = self._export(self.ada)
        self.assertEqual(ada["email"], "ada@example.com")
        self.assertNotIn(self.ada.password, str(ada))
        self.assertNotIn("COPIE-PRIVEE-BOB", str(ada))
        self.assertNotIn("REPONSE-PRIVEE-BOB", str(ada))
        self.assertNotIn("FIL-SEUL-BOB", str(ada))
        self.assertNotIn("MESSAGE-SEUL-BOB", str(ada))
        self.assertNotIn("QUEUE-SECRETE-ADA", str(ada))
        self.assertNotIn("signale", str(ada))

        self.assertEqual([ligne["id"] for ligne in ada["depots"]], [depot.pk, depot_enorme.pk])
        complet = ada["depots"][0]
        self.assertEqual(complet["epreuve_slug"], self.SLUG)
        self.assertEqual(complet["voie"], "ia")
        self.assertEqual(complet["format_source"], "markdown")
        self.assertEqual(complet["nom_fichier"], "copie.md")
        self.assertEqual(complet["statut"], "note")
        self.assertEqual(complet["moteur"], "placeholder")
        self.assertEqual(complet["score_qualite_20"], 6.0)
        self.assertEqual(complet["note_jury_20"], 12.0)
        self.assertEqual(complet["synthese"], "Retour indicatif, pas une note de jury.")
        self.assertEqual(complet["verdict"]["indicatif"], True)
        self.assertEqual(complet["contenu"], texte)
        self.assertTrue(complet["contenu_complet"])
        self.assertEqual(complet["lien"], f"/compte/depots/{depot.pk}")
        self.assertIn("cree_le", complet)
        self.assertIn("note_le", complet)

        tronque = ada["depots"][1]
        self.assertFalse(tronque["contenu_complet"])
        self.assertNotIn("contenu", tronque)
        self.assertEqual(tronque["contenu_longueur"], len(enorme))
        self.assertEqual(tronque["contenu_extrait"], "A" * 2_000)
        self.assertEqual(tronque["reference"], f"depot:{tronque['id']}")
        self.assertEqual(tronque["lien"], f"/compte/depots/{tronque['id']}")

        self.assertEqual([fil["id"] for fil in ada["discussions"]], [fil_ada.pk, fil_bob.pk])
        propre = ada["discussions"][0]
        self.assertEqual(propre["epreuve_slug"], self.SLUG)
        self.assertEqual(propre["titre"], "Convergence de la suite")
        self.assertEqual(propre["ancre_question"], "question-1")
        self.assertEqual(propre["blocs"], ["l12", "l15-18"])
        self.assertEqual(propre["auteur_id"], self.ada.pk)
        self.assertFalse(propre["soft_deleted"])
        self.assertEqual(len(propre["messages"]), 1)
        message = propre["messages"][0]
        self.assertEqual(message["id"], msg_ada.pk)
        self.assertEqual(message["auteur_id"], self.ada.pk)
        self.assertEqual(message["corps"], "Pourquoi la monotonie suffit-elle ?")
        self.assertFalse(message["soft_deleted"])
        self.assertTrue(message["cree_a"])
        rejointe = ada["discussions"][1]
        self.assertEqual(rejointe["titre"], "Fil de Bob")
        self.assertEqual(rejointe["auteur_id"], self.bob.pk)
        self.assertEqual(len(rejointe["messages"]), 1)
        self.assertEqual(rejointe["messages"][0]["id"], msg_rejointe.pk)
        self.assertEqual(rejointe["messages"][0]["corps"], "Je rejoins ce fil.")
        self.assertTrue(rejointe["messages"][0]["soft_deleted"])

        bob = self._export(self.bob)
        self.assertEqual([ligne["id"] for ligne in bob["depots"]], [depot_bob.pk])
        self.assertIn("COPIE-PRIVEE-BOB", bob["depots"][0]["contenu"])
        self.assertNotIn(texte, str(bob["depots"]))
        titres = [fil["titre"] for fil in bob["discussions"]]
        self.assertEqual(titres, ["Convergence de la suite", "Fil de Bob", "FIL-SEUL-BOB"])
        self.assertEqual(
            [message["corps"] for fil in bob["discussions"] for message in fil["messages"]],
            ["REPONSE-PRIVEE-BOB", "Ouverture de Bob", "MESSAGE-SEUL-BOB"],
        )
        self.assertNotIn("Pourquoi la monotonie suffit-elle ?", str(bob))
        self.assertNotIn("Je rejoins ce fil.", str(bob))

        self.client.credentials()
        self.assertEqual(self.client.get("/api/auth/export/").status_code, 401)
