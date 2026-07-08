"""Tests de l'authentification : inscription (dote le plan), connexion, profil.

Lancer depuis `apps/api/` : `python manage.py test accounts`
"""

from __future__ import annotations

from django.contrib.auth.models import User
from django.test import TestCase


class AuthTests(TestCase):
    def test_inscription_cree_profil_et_dote_les_jetons(self):
        r = self.client.post(
            "/api/auth/register/",
            {
                "username": "lea",
                "email": "lea@exemple.fr",
                "password": "motdepasse-solide-42",
                "filiere": "MP",
            },
        )
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.json()["filiere"], "MP")
        user = User.objects.get(username="lea")
        self.assertEqual(user.profile.filiere, "MP")
        self.assertIsNotNone(user.profile.rgpd_consent_at)
        self.assertEqual(user.abonnement.offre.code, "gratuit")
        self.assertEqual(user.portefeuille.solde, 20)
        # Inscription => session ouverte : /me répond.
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 200)

    def test_mot_de_passe_faible_refuse(self):
        r = self.client.post("/api/auth/register/", {"username": "bob", "password": "123"})
        self.assertEqual(r.status_code, 400)
        self.assertFalse(User.objects.filter(username="bob").exists())

    def test_connexion_deconnexion(self):
        User.objects.create_user("max", password="motdepasse-solide-42")
        self.assertEqual(
            self.client.post(
                "/api/auth/login/", {"username": "max", "password": "faux"}
            ).status_code,
            401,
        )
        r = self.client.post(
            "/api/auth/login/", {"username": "max", "password": "motdepasse-solide-42"}
        )
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 200)
        self.assertEqual(self.client.post("/api/auth/logout/").status_code, 204)
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 403)

    def test_me_exige_authentification(self):
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 403)
