"""Validation d'un corrigé : rôle vérifié, enregistrement, annulation, badge."""

from __future__ import annotations

from comptes.models import VerificationEmail
from comptes.postgres import SCHEMA_CATALOGUE, schema_pour_table
from comptes.role import ROLE_VERIFIE, role_de
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from catalog.models import ExamContext, GeneratedCopy, ValidationCorrige

User = get_user_model()
SLUG = "x-ens_mp_maths-a_2022"


class ValidationCorrigeTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug=SLUG,
        )
        self.corrige = GeneratedCopy.objects.create(
            epreuve=self.epreuve,
            provider="opus",
            model="demo",
            contenu="# corrigé",
            avec_rapport_jury=True,
        )
        self.copie = GeneratedCopy.objects.create(
            epreuve=self.epreuve,
            provider="haiku",
            model="demo",
            contenu="# copie",
            avec_rapport_jury=False,
        )
        self.verifie = User.objects.create_user("ada@ac-paris.fr", "ada@ac-paris.fr", "x" * 12)
        self.etudiant = User.objects.create_user("bob@example.com", "bob@example.com", "x" * 12)
        VerificationEmail.objects.create(
            user=self.verifie,
            email="ada@ac-paris.fr",
            confirmee_le=timezone.now(),
        )
        self.assertEqual(role_de(self.verifie), ROLE_VERIFIE)

    def _entetes(self, user=None) -> dict:
        entetes = {"HTTP_X_BELLECOPIE_FRONT": settings.BELLECOPIE_FRONT_SECRET}
        if user is not None:
            from rest_framework_simplejwt.tokens import AccessToken

            entetes["HTTP_AUTHORIZATION"] = f"Bearer {AccessToken.for_user(user)}"
        return entetes

    def _url(self, copie_id: int | None = None) -> str:
        if copie_id is None:
            return f"/api/catalog/epreuves/{SLUG}/validations/"
        return f"/api/catalog/epreuves/{SLUG}/copies/{copie_id}/validation/"

    def test_table_catalogue(self):
        self.assertEqual(schema_pour_table(ValidationCorrige._meta.db_table), SCHEMA_CATALOGUE)

    def test_etudiant_et_anonyme_ne_valent_pas(self):
        anonyme = self.client.post(self._url(self.corrige.pk), {}, format="json", **self._entetes())
        self.assertEqual(anonyme.status_code, 401)
        etudiant = self.client.post(
            self._url(self.corrige.pk),
            {},
            format="json",
            **self._entetes(self.etudiant),
        )
        self.assertEqual(etudiant.status_code, 403)
        self.assertIn("compte vérifié", etudiant.json()["detail"])
        self.assertFalse(ValidationCorrige.objects.exists())

    def test_copie_ia_refusee(self):
        reponse = self.client.post(
            self._url(self.copie.pk),
            {},
            format="json",
            **self._entetes(self.verifie),
        )
        self.assertEqual(reponse.status_code, 400, reponse.content)
        self.assertIn("corrigés", reponse.json()["detail"])
        self.assertFalse(ValidationCorrige.objects.exists())

    def test_validation_puis_annulation_retire_le_badge(self):
        avant = self.client.get(f"/api/catalog/epreuves/{SLUG}/", **self._entetes())
        copies = {ligne["provider"]: ligne for ligne in avant.json()["copies"]}
        self.assertIsNone(copies["opus"]["validation"])
        self.assertNotIn("enseignant", avant.content.decode())
        self.assertNotIn("relecteur", avant.content.decode())

        cree = self.client.post(
            self._url(self.corrige.pk),
            {},
            format="json",
            **self._entetes(self.verifie),
        )
        self.assertEqual(cree.status_code, 201, cree.content)
        self.assertEqual(cree.json()["copie_id"], self.corrige.pk)
        self.assertNotIn("validateur", cree.json())
        self.assertNotIn("ada@ac-paris.fr", cree.content.decode())
        ligne = ValidationCorrige.objects.get()
        self.assertEqual(ligne.validateur, self.verifie)
        self.assertIsNotNone(ligne.validee_le)
        self.assertIsNone(ligne.annulee_le)

        encore = self.client.post(
            self._url(self.corrige.pk),
            {},
            format="json",
            **self._entetes(self.verifie),
        )
        self.assertEqual(encore.status_code, 200, encore.content)
        self.assertEqual(ValidationCorrige.objects.count(), 1)

        liste = self.client.get(self._url(), **self._entetes())
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste["Cache-Control"], "no-store")
        self.assertEqual(liste.json()["copies"][0]["copie_id"], self.corrige.pk)
        self.assertNotIn("ada@ac-paris.fr", liste.content.decode())

        detail = self.client.get(f"/api/catalog/epreuves/{SLUG}/", **self._entetes())
        opus = next(ligne for ligne in detail.json()["copies"] if ligne["provider"] == "opus")
        self.assertEqual(opus["validation"]["validee_le"][:10], cree.json()["validee_le"][:10])
        self.assertNotIn("IA", str(opus["validation"]))

        annule = self.client.delete(self._url(self.corrige.pk), **self._entetes(self.verifie))
        self.assertEqual(annule.status_code, 204)
        ligne.refresh_from_db()
        self.assertIsNotNone(ligne.annulee_le)
        self.assertEqual(ligne.annulee_par, self.verifie)
        self.assertEqual(self.client.get(self._url(), **self._entetes()).json()["copies"], [])
        apres = self.client.get(f"/api/catalog/epreuves/{SLUG}/", **self._entetes())
        opus = next(ligne for ligne in apres.json()["copies"] if ligne["provider"] == "opus")
        self.assertIsNone(opus["validation"])

        vide = self.client.delete(self._url(self.corrige.pk), **self._entetes(self.verifie))
        self.assertEqual(vide.status_code, 404)

    def test_sans_secret_front(self):
        reponse = self.client.post(
            self._url(self.corrige.pk),
            {},
            format="json",
            HTTP_AUTHORIZATION="Bearer inutile",
        )
        self.assertEqual(reponse.status_code, 403)

    def _valider(self, copie_id: int):
        return self.client.post(
            self._url(copie_id), {}, format="json", **self._entetes(self.verifie)
        )

    def test_corrige_d_une_autre_epreuve_introuvable(self):
        autre = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths B",
            annee=2022,
            slug="x-ens_mp_maths-b_2022",
        )
        ailleurs = GeneratedCopy.objects.create(
            epreuve=autre, provider="opus", model="demo", contenu="#", avec_rapport_jury=True
        )
        # L'URL de SLUG ne valide pas le corrigé d'une autre fiche.
        self.assertEqual(self._valider(ailleurs.pk).status_code, 404)
        self.assertFalse(ValidationCorrige.objects.exists())

    def test_corrige_non_publie_introuvable(self):
        self.corrige.published = False
        self.corrige.save(update_fields=["published"])
        self.assertEqual(self._valider(self.corrige.pk).status_code, 404)
        self.assertFalse(ValidationCorrige.objects.exists())

    def test_compte_supprime_la_validation_reste_sans_nom(self):
        self.assertEqual(self._valider(self.corrige.pk).status_code, 201)
        self.verifie.delete()
        ligne = ValidationCorrige.objects.get()
        self.assertIsNone(ligne.validateur)
        liste = self.client.get(self._url(), **self._entetes()).json()["copies"]
        self.assertEqual([v["copie_id"] for v in liste], [self.corrige.pk])


class ValidationActiveUniqueTests(TestCase):
    """La base garantit une seule validation active par copie, même sans passer par la vue."""

    def setUp(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug=SLUG
        )
        self.copie = GeneratedCopy.objects.create(
            epreuve=epreuve, provider="opus", model="demo", contenu="#", avec_rapport_jury=True
        )

    def test_deux_validations_actives_refusees(self):
        from django.db import IntegrityError, transaction

        ValidationCorrige.objects.create(copie=self.copie, validee_le=timezone.now())
        with self.assertRaises(IntegrityError), transaction.atomic():
            ValidationCorrige.objects.create(copie=self.copie, validee_le=timezone.now())

    def test_nouvelle_validation_apres_annulation(self):
        maintenant = timezone.now()
        ValidationCorrige.objects.create(
            copie=self.copie, validee_le=maintenant, annulee_le=maintenant
        )
        ValidationCorrige.objects.create(copie=self.copie, validee_le=maintenant)
        self.assertEqual(self.copie.validations.filter(annulee_le__isnull=True).count(), 1)
