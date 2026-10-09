"""Confirmation d'adresse : jeton à usage unique, domaines, rôle vérifié.

Le backend d'e-mail est locmem : aucun envoi réel.
"""

from __future__ import annotations

import time
from datetime import timedelta
from unittest.mock import patch
from urllib.parse import unquote

from config.settings import _liste_domaines
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from comptes.domaines import correspond, email_autorise
from comptes.jeton_email import JetonInvalide, consommer_jeton, emettre_jeton
from comptes.models import JetonVerificationEmail, VerificationEmail
from comptes.postgres import SCHEMA_AUTH, schema_pour_table
from comptes.role import ROLE_ETUDIANT, ROLE_VERIFIE, role_de

User = get_user_model()
MOT_DE_PASSE = "phrase-de-passe-solide"
MOTIFS = (
    "ac-*.fr",
    "education.gouv.fr",
    "enseignementsup-recherche.gouv.fr",
    "cnrs.fr",
    "inria.fr",
    "inserm.fr",
    "cea.fr",
)


class DomainesTests(TestCase):
    def test_liste_par_defaut_et_completion(self):
        self.assertEqual(
            _liste_domaines(""),
            [
                "ac-*.fr",
                "education.gouv.fr",
                "enseignementsup-recherche.gouv.fr",
                "cnrs.fr",
                "inria.fr",
                "inserm.fr",
                "cea.fr",
            ],
        )
        complete = _liste_domaines("+ens.psl.eu, polytechnique.edu")
        self.assertEqual(complete[-2:], ["ens.psl.eu", "polytechnique.edu"])
        self.assertIn("cnrs.fr", complete)
        self.assertEqual(_liste_domaines("exemple.fr, ac-*.fr"), ["exemple.fr", "ac-*.fr"])

    def test_joker_academie_sous_domaines_et_faux_positifs(self):
        acceptes = [
            "ada@ac-paris.fr",
            "Ada@AC-Paris.FR",
            "ada@lycee.ac-paris.fr",
            "ada@www.ac-aix-marseille.fr",
            "ada@ac-rennes.fr",
            "ada@education.gouv.fr",
            "ada@mail.education.gouv.fr",
            "ada@enseignementsup-recherche.gouv.fr",
            "ada@cnrs.fr",
            "ada@lab.cnrs.fr",
            "ada@inria.fr",
            "ada@ens.inserm.fr",
            "ada@www.cea.fr",
        ]
        refuses = [
            "ada@gmail.com",
            "ada@evilcnrs.fr",
            "ada@cnrs.fr.evil.com",
            "ada@notcnrs.fr",
            "ada@xac-paris.fr",
            "ada@ac-.fr",
            "ada@ac-paris.com",
            "ada@ac-paris.fr.evil.com",
            "ada@noteducation.gouv.fr",
            "ada@education.gouv.fr.evil.net",
            "ada@gouv.fr",
            "ada@example.com",
            "pas-une-adresse",
            "ada@ac-paris.fr@cnrs.fr",
        ]
        for adresse in acceptes:
            self.assertTrue(email_autorise(adresse, MOTIFS), adresse)
        for adresse in refuses:
            self.assertFalse(email_autorise(adresse, MOTIFS), adresse)
        self.assertTrue(correspond("lab.cnrs.fr", "cnrs.fr"))
        self.assertFalse(correspond("evilcnrs.fr", "cnrs.fr"))
        self.assertFalse(correspond("cnrs.fr.evil.com", "cnrs.fr"))

    def test_tables_dans_le_schema_auth(self):
        self.assertEqual(schema_pour_table("auth_jeton_verification_email"), SCHEMA_AUTH)
        self.assertEqual(schema_pour_table("auth_verification_email"), SCHEMA_AUTH)
        self.assertEqual(JetonVerificationEmail._meta.db_table, "auth_jeton_verification_email")
        self.assertEqual(VerificationEmail._meta.db_table, "auth_verification_email")


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class VerificationEmailApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _compte(self, email: str):
        return User.objects.create_user(email, email, MOT_DE_PASSE)

    def _jeton_acces(self, email: str) -> str:
        reponse = self.client.post(
            "/api/auth/jeton/",
            {"email": email, "password": MOT_DE_PASSE},
            format="json",
        )
        self.assertEqual(reponse.status_code, 200, reponse.content)
        return reponse.json()["access"]

    def _demander(self, email: str):
        access = self._jeton_acces(email)
        return self.client.post(
            "/api/auth/verification-email/",
            {},
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {access}",
        )

    def _lien(self) -> str:
        self.assertEqual(len(mail.outbox), 1)
        corps = mail.outbox[0].body
        debut = corps.index("jeton=") + len("jeton=")
        return unquote(corps[debut:].split()[0])

    def test_domaine_hors_liste_refuse_sans_envoi_ni_role(self):
        self._compte("ada@gmail.com")
        reponse = self._demander("ada@gmail.com")
        self.assertEqual(reponse.status_code, 400, reponse.content)
        self.assertEqual(reponse.json()["code"], "domaine_refuse")
        self.assertIn("gmail.com", reponse.json()["detail"])
        self.assertIn("rôle vérifié", reponse.json()["detail"])
        self.assertEqual(mail.outbox, [])
        self.assertEqual(role_de(User.objects.get(email="ada@gmail.com")), ROLE_ETUDIANT)
        self.assertFalse(VerificationEmail.objects.exists())

    def test_evilcnrs_refuse_et_sous_domaine_cnrs_accepte(self):
        self._compte("ada@evilcnrs.fr")
        refuse = self._demander("ada@evilcnrs.fr")
        self.assertEqual(refuse.status_code, 400)
        self.assertEqual(mail.outbox, [])
        self._compte("ada@lab.cnrs.fr")
        accepte = self._demander("ada@lab.cnrs.fr")
        self.assertEqual(accepte.status_code, 200, accepte.content)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("/compte/verification?jeton=", mail.outbox[0].body)

    def test_joker_academie_puis_clic_attribue_le_role(self):
        user = self._compte("ada@lycee.ac-paris.fr")
        demande = self._demander("ada@lycee.ac-paris.fr")
        self.assertEqual(demande.status_code, 200, demande.content)
        self.assertEqual(role_de(user), ROLE_ETUDIANT)
        self.assertEqual(
            AccessToken(self._jeton_acces("ada@lycee.ac-paris.fr"))["role"], ROLE_ETUDIANT
        )
        jeton = self._lien()
        ligne = JetonVerificationEmail.objects.get()
        self.assertNotIn(jeton, ligne.empreinte)
        self.assertNotEqual(ligne.empreinte, jeton)

        access = self._jeton_acces("ada@lycee.ac-paris.fr")
        confirme = self.client.post(
            "/api/auth/verification-email/confirmer/",
            {"jeton": jeton},
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {access}",
        )
        self.assertEqual(confirme.status_code, 200, confirme.content)
        self.assertEqual(confirme.json()["role"], ROLE_VERIFIE)
        self.assertIn("access", confirme.json())
        self.assertEqual(AccessToken(confirme.json()["access"])["role"], ROLE_VERIFIE)
        user.refresh_from_db()
        self.assertEqual(role_de(user), ROLE_VERIFIE)
        self.assertIsNotNone(VerificationEmail.objects.get(user=user).confirmee_le)

        second = self.client.post(
            "/api/auth/verification-email/confirmer/",
            {"jeton": jeton},
            format="json",
        )
        self.assertEqual(second.status_code, 400)
        self.assertEqual(second.json()["code"], "jeton_invalide")

    def test_lien_expire_et_lien_precedent_invalide(self):
        user = self._compte("ada@cnrs.fr")
        self.assertEqual(self._demander("ada@cnrs.fr").status_code, 200)
        premier = self._lien()
        mail.outbox.clear()
        self.assertEqual(self._demander("ada@cnrs.fr").status_code, 200)
        with self.assertRaises(JetonInvalide):
            consommer_jeton(premier)
        frais = self._lien()
        ligne = JetonVerificationEmail.objects.get(utilise_le__isnull=True)
        ligne.expire_le = timezone.now() - timedelta(seconds=5)
        ligne.save(update_fields=["expire_le"])
        with self.assertRaises(JetonInvalide):
            consommer_jeton(frais)
        self.assertEqual(role_de(user), ROLE_ETUDIANT)

    def test_signature_expiree(self):
        user = self._compte("ada@inria.fr")
        passe = time.time() - 200_000
        with patch("django.core.signing.time.time", return_value=passe):
            jeton = emettre_jeton(user)
        with self.assertRaises(JetonInvalide):
            consommer_jeton(jeton)
        self.assertEqual(role_de(user), ROLE_ETUDIANT)

    def test_domaine_retire_entre_envoi_et_clic(self):
        user = self._compte("ada@cea.fr")
        jeton = emettre_jeton(user)
        with override_settings(DOMAINES_EMAIL_VERIFIE=["cnrs.fr"]):
            reponse = self.client.post(
                "/api/auth/verification-email/confirmer/",
                {"jeton": jeton},
                format="json",
            )
        self.assertEqual(reponse.status_code, 400)
        self.assertEqual(reponse.json()["code"], "domaine_refuse")
        self.assertIn("cea.fr", reponse.json()["detail"])
        self.assertIsNone(JetonVerificationEmail.objects.get().utilise_le)
        self.assertEqual(role_de(user), ROLE_ETUDIANT)

    def test_deja_confirme_n_envoie_pas_un_second_lien(self):
        user = self._compte("ada@inserm.fr")
        consommer_jeton(emettre_jeton(user))
        mail.outbox.clear()
        reponse = self._demander("ada@inserm.fr")
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse.json()["role"], ROLE_VERIFIE)
        self.assertEqual(mail.outbox, [])

    def _demander_avec(self, access: str):
        return self.client.post(
            "/api/auth/verification-email/",
            {},
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {access}",
        )

    def test_demandes_de_confirmation_plafonnees_par_compte(self):
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["verification_email"]
        self.assertEqual(taux, "5/min")
        nombre = int(taux.split("/")[0])
        ada = self._compte("ada@cnrs.fr")
        bob = self._compte("bob@inria.fr")
        acces_ada = self._jeton_acces("ada@cnrs.fr")
        acces_bob = self._jeton_acces("bob@inria.fr")
        cle_ada = f"throttle_verification_email_{ada.pk}"
        mail.outbox.clear()

        for _ in range(nombre):
            envoi = self._demander_avec(acces_ada)
            self.assertEqual(envoi.status_code, 200, envoi.content)
            self.assertIn("envoyé", envoi.json()["detail"])

        bloque = self._demander_avec(acces_ada)
        self.assertEqual(bloque.status_code, 429, bloque.content)
        self.assertEqual(len(cache.get(cle_ada)), nombre)
        self.assertEqual(len(mail.outbox), nombre)

        # Même adresse (le client de test, comme le BFF) : l'autre compte n'est pas touché.
        autre = self._demander_avec(acces_bob)
        self.assertEqual(autre.status_code, 200, autre.content)
        self.assertEqual(len(mail.outbox), nombre + 1)
        self.assertEqual(len(cache.get(cle_ada)), nombre)
        self.assertEqual(len(cache.get(f"throttle_verification_email_{bob.pk}")), 1)

    def test_echec_smtp_consomme_aussi_le_plafond(self):
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["verification_email"]
        nombre = int(taux.split("/")[0])
        ada = self._compte("ada@cea.fr")
        acces = self._jeton_acces("ada@cea.fr")
        cle = f"throttle_verification_email_{ada.pk}"

        with patch("comptes.vues.envoyer_lien_confirmation", side_effect=OSError("smtp")):
            for _ in range(nombre):
                echec = self._demander_avec(acces)
                self.assertEqual(echec.status_code, 503, echec.content)
                self.assertEqual(echec.json()["code"], "envoi_echoue")
            bloque = self._demander_avec(acces)
            self.assertEqual(bloque.status_code, 429, bloque.content)

        self.assertEqual(mail.outbox, [])
        self.assertEqual(len(cache.get(cle)), nombre)
        self.assertFalse(
            JetonVerificationEmail.objects.filter(user=ada, utilise_le__isnull=True).exists()
        )
