"""Mot de passe oublié et changement connecté.

Le backend d'e-mail est locmem : aucun envoi réel. La réponse de demande est
la même que le compte existe ou non.
"""

from __future__ import annotations

import time
from datetime import timedelta
from unittest.mock import patch
from urllib.parse import unquote

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from comptes.identite import emettre_jetons
from comptes.jeton_mdp import JetonInvalide, appliquer, emettre_jeton
from comptes.models import JetonReinitialisation
from comptes.postgres import SCHEMA_AUTH, schema_pour_table

User = get_user_model()
MOT_DE_PASSE = "phrase-de-passe-solide"
NOUVEAU = "autre-phrase-solide"
DETAIL_NEUTRE = (
    "Si un compte avec mot de passe correspond à cette adresse, "
    "un lien de réinitialisation a été envoyé."
)


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class MotDePasseApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _compte(self, email: str = "ada@example.com"):
        return User.objects.create_user(email, email, MOT_DE_PASSE)

    def _demander(self, email: str):
        return self.client.post(
            "/api/auth/mot-de-passe/oublie/",
            {"email": email},
            format="json",
        )

    def _jeton(self, email: str = "ada@example.com", password: str = MOT_DE_PASSE):
        return self.client.post(
            "/api/auth/jeton/",
            {"email": email, "password": password},
            format="json",
        )

    def _lien(self) -> str:
        self.assertEqual(len(mail.outbox), 1)
        corps = mail.outbox[0].body
        self.assertIn("/compte/reinitialisation?jeton=", corps)
        debut = corps.index("jeton=") + len("jeton=")
        return unquote(corps[debut:].split()[0])

    def _reinitialiser(self, jeton: str, password: str = NOUVEAU, confirmation: str | None = None):
        return self.client.post(
            "/api/auth/mot-de-passe/reinitialiser/",
            {
                "jeton": jeton,
                "password": password,
                "confirmation": password if confirmation is None else confirmation,
            },
            format="json",
        )

    def test_table_dans_le_schema_auth(self):
        self.assertEqual(schema_pour_table("auth_jeton_reinitialisation"), SCHEMA_AUTH)
        self.assertEqual(JetonReinitialisation._meta.db_table, "auth_jeton_reinitialisation")

    def test_reponse_neutre_sans_reveler_le_compte(self):
        absent = self._demander("personne@example.com")
        self._compte()
        inactif = self._compte("inactif@example.com")
        inactif.is_active = False
        inactif.save(update_fields=["is_active"])
        oauth = self._compte("oauth@example.com")
        oauth.set_unusable_password()
        oauth.save(update_fields=["password"])

        present = self._demander("Ada@example.com")
        sans_mot = self._demander("oauth@example.com")
        ferme = self._demander("inactif@example.com")

        self.assertEqual(absent.status_code, 200, absent.content)
        self.assertEqual(absent.json(), {"detail": DETAIL_NEUTRE})
        self.assertEqual(present.json(), absent.json())
        self.assertEqual(sans_mot.json(), absent.json())
        self.assertEqual(ferme.json(), absent.json())
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["ada@example.com"])
        self.assertNotIn("ada@example.com", present.json()["detail"])

    def test_email_mal_forme_ne_envoie_rien(self):
        self._compte()
        reponse = self._demander("pas-une-adresse")
        self.assertEqual(reponse.status_code, 400)
        self.assertEqual(mail.outbox, [])

    def test_echec_smtp_est_une_erreur_et_invalide_le_lien(self):
        self._compte()
        capte: list[str] = []

        def boom(*args, **kwargs):
            message = kwargs.get("message")
            if not isinstance(message, str):
                message = args[1] if len(args) > 1 else ""
            capte.append(message)
            raise OSError("smtp")

        with patch("comptes.courriel.send_mail", side_effect=boom):
            reponse = self._demander("ada@example.com")
        self.assertEqual(reponse.status_code, 503, reponse.content)
        self.assertEqual(reponse.json()["code"], "envoi_echoue")
        self.assertNotEqual(reponse.json()["detail"], DETAIL_NEUTRE)
        self.assertEqual(mail.outbox, [])
        self.assertIsNotNone(JetonReinitialisation.objects.get().utilise_le)
        debut = capte[0].index("jeton=") + len("jeton=")
        with self.assertRaises(JetonInvalide):
            appliquer(unquote(capte[0][debut:].split()[0]), NOUVEAU)

        suite = self._demander("ada@example.com")
        self.assertEqual(suite.status_code, 200, suite.content)
        self.assertEqual(suite.json()["detail"], DETAIL_NEUTRE)
        self.assertEqual(len(mail.outbox), 1)

    def test_succes_usage_unique_et_revocation(self):
        self._compte()
        emis = self._jeton()
        self.assertEqual(emis.status_code, 200, emis.content)
        self.assertEqual(self._demander("ada@example.com").status_code, 200)
        jeton = self._lien()
        ligne = JetonReinitialisation.objects.get()
        self.assertNotIn(jeton, ligne.empreinte)

        fait = self._reinitialiser(jeton)
        self.assertEqual(fait.status_code, 200, fait.content)
        self.assertEqual(fait.json()["detail"], "Mot de passe mis à jour.")
        self.assertEqual(fait.json()["id"], User.objects.get(email="ada@example.com").pk)
        self.assertNotIn("access", fait.json())
        user = User.objects.get(email="ada@example.com")
        self.assertTrue(user.check_password(NOUVEAU))
        self.assertFalse(user.check_password(MOT_DE_PASSE))

        rejoue = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": emis.json()["refresh"]},
            format="json",
        )
        self.assertEqual(rejoue.status_code, 401)
        self.assertEqual(self._jeton().status_code, 401)
        self.assertEqual(self._jeton(password=NOUVEAU).status_code, 200)

        second = self._reinitialiser(jeton)
        self.assertEqual(second.status_code, 400)
        self.assertEqual(second.json()["code"], "jeton_invalide")

    def test_jeton_invalide_expire_et_lien_precedent(self):
        user = self._compte()
        self.assertEqual(self._demander("ada@example.com").status_code, 200)
        premier = self._lien()
        mail.outbox.clear()
        self.assertEqual(self._demander("ada@example.com").status_code, 200)
        perime = self._reinitialiser(premier)
        self.assertEqual(perime.status_code, 400)
        self.assertEqual(perime.json()["code"], "jeton_invalide")
        self.assertTrue(user.check_password(MOT_DE_PASSE))

        frais = self._lien()
        ligne = JetonReinitialisation.objects.get(utilise_le__isnull=True)
        ligne.expire_le = timezone.now() - timedelta(seconds=5)
        ligne.save(update_fields=["expire_le"])
        expire = self._reinitialiser(frais)
        self.assertEqual(expire.status_code, 400)
        self.assertEqual(expire.json()["code"], "jeton_invalide")
        self.assertTrue(User.objects.get(pk=user.pk).check_password(MOT_DE_PASSE))

        inconnu = self._reinitialiser("pas-un-jeton")
        self.assertEqual(inconnu.status_code, 400)
        self.assertEqual(inconnu.json()["code"], "jeton_invalide")

    def test_signature_expiree(self):
        user = self._compte()
        passe = time.time() - 200_000
        with patch("django.core.signing.time.time", return_value=passe):
            jeton = emettre_jeton(user)
        with self.assertRaises(JetonInvalide):
            appliquer(jeton, NOUVEAU)
        self.assertTrue(user.check_password(MOT_DE_PASSE))

    def test_mot_de_passe_trop_court_ou_different_ne_consomme_pas_le_lien(self):
        self._compte()
        jeton = emettre_jeton(User.objects.get(email="ada@example.com"))
        court = self._reinitialiser(jeton, "court")
        self.assertEqual(court.status_code, 400, court.content)
        self.assertIn("password", court.json())
        different = self._reinitialiser(jeton, NOUVEAU, confirmation="pas-le-meme-mot")
        self.assertEqual(different.status_code, 400, different.content)
        self.assertIn("confirmation", different.json())
        self.assertIsNone(JetonReinitialisation.objects.get().utilise_le)
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))
        fait = self._reinitialiser(jeton)
        self.assertEqual(fait.status_code, 200, fait.content)

    def test_changement_connecte(self):
        self._compte()
        emis = self._jeton()
        anonyme = self.client.post("/api/auth/mot-de-passe/", {}, format="json")
        self.assertEqual(anonyme.status_code, 401)

        access = emis.json()["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        mauvais = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": "pas-le-bon", "nouveau": NOUVEAU, "confirmation": NOUVEAU},
            format="json",
        )
        self.assertEqual(mauvais.status_code, 400)
        self.assertEqual(mauvais.json()["detail"], "Mot de passe actuel incorrect.")
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))

        court = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": MOT_DE_PASSE, "nouveau": "court", "confirmation": "court"},
            format="json",
        )
        self.assertEqual(court.status_code, 400, court.content)
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))

        identique = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": MOT_DE_PASSE, "nouveau": MOT_DE_PASSE, "confirmation": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(identique.status_code, 400, identique.content)

        different = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": MOT_DE_PASSE, "nouveau": NOUVEAU, "confirmation": "autre-chose-solide"},
            format="json",
        )
        self.assertEqual(different.status_code, 400, different.content)
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(MOT_DE_PASSE))

        fait = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": MOT_DE_PASSE, "nouveau": NOUVEAU, "confirmation": NOUVEAU},
            format="json",
        )
        self.assertEqual(fait.status_code, 200, fait.content)
        self.assertEqual(fait.json()["detail"], "Mot de passe mis à jour.")
        self.assertTrue(fait.json()["mot_de_passe"])
        self.assertIn("access", fait.json())
        self.assertTrue(User.objects.get(email="ada@example.com").check_password(NOUVEAU))

        self.client.credentials()
        rejoue = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": emis.json()["refresh"]},
            format="json",
        )
        self.assertEqual(rejoue.status_code, 401)
        tourne = self.client.post(
            "/api/auth/jeton/rafraichir/",
            {"refresh": fait.json()["refresh"]},
            format="json",
        )
        self.assertEqual(tourne.status_code, 200, tourne.content)
        self.assertEqual(self._jeton().status_code, 401)
        self.assertEqual(self._jeton(password=NOUVEAU).status_code, 200)

    def test_compte_sans_mot_de_passe_refuse_le_changement(self):
        user = self._compte("oauth@example.com")
        user.set_unusable_password()
        user.save(update_fields=["password"])
        emis = emettre_jetons(user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {emis['access']}")
        reponse = self.client.post(
            "/api/auth/mot-de-passe/",
            {"password": MOT_DE_PASSE, "nouveau": NOUVEAU, "confirmation": NOUVEAU},
            format="json",
        )
        self.assertEqual(reponse.status_code, 400, reponse.content)
        self.assertEqual(reponse.json()["code"], "sans_mot_de_passe")
        self.assertIn("fournisseur", reponse.json()["detail"])
        self.assertFalse(User.objects.get(pk=user.pk).has_usable_password())

    def _changer(self, access: str, password: str, *, confirmation: str | None = None):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        return self.client.post(
            "/api/auth/mot-de-passe/",
            {
                "password": password,
                "nouveau": NOUVEAU,
                "confirmation": NOUVEAU if confirmation is None else confirmation,
            },
            format="json",
        )

    def test_essais_faux_du_mot_de_passe_actuel_plafonnes_par_compte(self):
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["changement_mot_de_passe"]
        self.assertEqual(taux, "5/min")
        nombre = int(taux.split("/")[0])
        ada = self._compte()
        self._compte("bob@example.com")
        acces_ada = self._jeton().json()["access"]
        acces_bob = self._jeton(email="bob@example.com").json()["access"]
        cle_ada = f"throttle_changement_mot_de_passe_{ada.pk}"

        # Mot de passe actuel juste, refusé plus loin : ne consomme pas le plafond.
        validation = self._changer(acces_ada, MOT_DE_PASSE, confirmation="pas-le-meme-mot")
        self.assertEqual(validation.status_code, 400, validation.content)
        self.assertIsNone(cache.get(cle_ada))

        for _ in range(nombre):
            mauvais = self._changer(acces_ada, "pas-le-bon")
            self.assertEqual(mauvais.status_code, 400, mauvais.content)
            self.assertEqual(mauvais.json()["detail"], "Mot de passe actuel incorrect.")

        bloque = self._changer(acces_ada, "encore-faux")
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertEqual(len(cache.get(cle_ada)), nombre)
        self.assertTrue(User.objects.get(pk=ada.pk).check_password(MOT_DE_PASSE))

        # Même adresse (le client de test, comme le BFF) : l'autre compte n'est pas touché.
        autre = self._changer(acces_bob, "pas-le-bon")
        self.assertEqual(autre.status_code, 400, autre.content)
        self.assertEqual(autre.json()["detail"], "Mot de passe actuel incorrect.")
        self.assertEqual(len(cache.get(cle_ada)), nombre)

    def test_compte_sans_mot_de_passe_ignore_le_plafond_des_essais(self):
        user = self._compte("oauth@example.com")
        user.set_unusable_password()
        user.save(update_fields=["password"])
        emis = emettre_jetons(user)
        for _ in range(6):
            reponse = self._changer(emis["access"], MOT_DE_PASSE)
            self.assertEqual(reponse.status_code, 400, reponse.content)
            self.assertEqual(reponse.json()["code"], "sans_mot_de_passe")
        self.assertIsNone(cache.get(f"throttle_changement_mot_de_passe_{user.pk}"))
        self.assertFalse(User.objects.get(pk=user.pk).has_usable_password())

    def _supprimer(
        self,
        access: str,
        password: str | None = None,
        *,
        confirmation: str | None = None,
    ):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        corps: dict = {}
        if password is not None:
            corps["password"] = password
        if confirmation is not None:
            corps["confirmation"] = confirmation
        return self.client.delete("/api/auth/compte/", corps, format="json")

    def test_essais_faux_a_la_suppression_plafonnes_par_compte(self):
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["changement_mot_de_passe"]
        self.assertEqual(taux, "5/min")
        nombre = int(taux.split("/")[0])
        ada = self._compte()
        self._compte("bob@example.com")
        acces_ada = self._jeton().json()["access"]
        acces_bob = self._jeton(email="bob@example.com").json()["access"]
        cle_ada = f"throttle_changement_mot_de_passe_{ada.pk}"

        for _ in range(nombre):
            mauvais = self._supprimer(acces_ada, "pas-le-bon")
            self.assertEqual(mauvais.status_code, 400, mauvais.content)
            self.assertEqual(mauvais.json()["detail"], "Mot de passe incorrect.")

        bloque = self._supprimer(acces_ada, "encore-faux")
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertEqual(len(cache.get(cle_ada)), nombre)
        self.assertTrue(User.objects.filter(pk=ada.pk).exists())
        self.assertTrue(User.objects.get(pk=ada.pk).check_password(MOT_DE_PASSE))

        # Même adresse (le client de test, comme le BFF) : l'autre compte n'est pas touché.
        autre = self._supprimer(acces_bob, "pas-le-bon")
        self.assertEqual(autre.status_code, 400, autre.content)
        self.assertEqual(autre.json()["detail"], "Mot de passe incorrect.")
        self.assertEqual(len(cache.get(cle_ada)), nombre)
        self.assertTrue(User.objects.filter(pk=ada.pk).exists())

    def test_budget_partage_entre_changement_et_suppression(self):
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["changement_mot_de_passe"]
        nombre = int(taux.split("/")[0])
        ada = self._compte()
        acces = self._jeton().json()["access"]
        cle = f"throttle_changement_mot_de_passe_{ada.pk}"

        for _ in range(nombre - 1):
            changement = self._changer(acces, "pas-le-bon")
            self.assertEqual(changement.status_code, 400, changement.content)
            self.assertEqual(changement.json()["detail"], "Mot de passe actuel incorrect.")

        suppression = self._supprimer(acces, "encore-faux")
        self.assertEqual(suppression.status_code, 400, suppression.content)
        self.assertEqual(suppression.json()["detail"], "Mot de passe incorrect.")
        self.assertEqual(len(cache.get(cle)), nombre)

        bloque_suppression = self._supprimer(acces, "encore-faux")
        self.assertEqual(bloque_suppression.status_code, 429, bloque_suppression.content)
        bloque_changement = self._changer(acces, "encore-faux")
        self.assertEqual(bloque_changement.status_code, 429, bloque_changement.content)
        self.assertEqual(len(cache.get(cle)), nombre)
        self.assertTrue(User.objects.get(pk=ada.pk).check_password(MOT_DE_PASSE))

    def test_compte_sans_mot_de_passe_ignore_le_plafond_a_la_suppression(self):
        user = self._compte("oauth@example.com")
        user.set_unusable_password()
        user.save(update_fields=["password"])
        emis = emettre_jetons(user)
        for _ in range(6):
            reponse = self._supprimer(emis["access"], confirmation="autre")
            self.assertEqual(reponse.status_code, 400, reponse.content)
            self.assertEqual(reponse.json()["detail"], "Confirmez la suppression du compte.")
        cle = f"throttle_changement_mot_de_passe_{user.pk}"
        self.assertIsNone(cache.get(cle))
        self.assertTrue(User.objects.filter(pk=user.pk).exists())
        supprime = self._supprimer(emis["access"], confirmation="supprimer")
        self.assertEqual(supprime.status_code, 204, supprime.content)
        self.assertIsNone(cache.get(cle))
        self.assertFalse(User.objects.filter(pk=user.pk).exists())

    def test_suppression_reussie_apres_essais_faux_sous_le_plafond(self):
        user = self._compte()
        acces = self._jeton().json()["access"]
        cle = f"throttle_changement_mot_de_passe_{user.pk}"
        for _ in range(4):
            mauvais = self._supprimer(acces, "pas-le-bon")
            self.assertEqual(mauvais.status_code, 400, mauvais.content)
            self.assertEqual(mauvais.json()["detail"], "Mot de passe incorrect.")
        self.assertEqual(len(cache.get(cle)), 4)
        supprime = self._supprimer(acces, MOT_DE_PASSE)
        self.assertEqual(supprime.status_code, 204, supprime.content)
        self.assertEqual(len(cache.get(cle)), 4)
        self.assertFalse(User.objects.filter(pk=user.pk).exists())
