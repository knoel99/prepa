"""Sujets inédits : compte requis, hors annales, exemple hors-ligne sans clé.

SQLite, zéro réseau. Le secret du front est celui de `manage.py test`.
"""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from unittest import mock

from catalog.document_store import CleInvalide, exiger_cle_publiee
from comptes.postgres import SCHEMA_AUTH, schema_pour_table
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from entrainement.generateur import Demande, Production, produire
from entrainement.models import ETIQUETTE, MODE_HORS_LIGNE, MODE_MOTEUR, SujetInedit
from entrainement.stockage import CleIneditRefusee, cle_inedit, deposer_inedit

User = get_user_model()

BASE = "/api/catalog/entrainement/sujets/"
_SANS_MOTEUR = {
    "BELLECOPIE_GENERATEUR_SUJET": "",
    "ANTHROPIC_API_KEY": "",
    "OPENROUTER_API_KEY": "",
    "BELLECOPIE_OPENROUTER_MODELE": "",
    "BELLECOPIE_OPENROUTER_MODELE_SECOURS": "",
    "BELLECOPIE_OPENROUTER_URL": "",
}


class _Base(TestCase):
    def setUp(self):
        cache.clear()
        self._env = mock.patch.dict(os.environ, _SANS_MOTEUR)
        self._env.start()
        self.addCleanup(self._env.stop)
        self.client = APIClient()
        self.ada = User.objects.create_user("ada@example.com", "ada@example.com", "x" * 12)
        self.bob = User.objects.create_user("bob@example.com", "bob@example.com", "x" * 12)
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self._docs = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=Path(self._tmp.name),
        )
        self._docs.enable()
        self.addCleanup(self._docs.disable)

    def _entetes(self, user=None, *, secret=True) -> dict:
        entetes = {}
        if secret:
            entetes["HTTP_X_BELLECOPIE_FRONT"] = settings.BELLECOPIE_FRONT_SECRET
        if user is not None:
            entetes["HTTP_AUTHORIZATION"] = f"Bearer {AccessToken.for_user(user)}"
        return entetes

    def post(self, donnees, user=None, **kw):
        return self.client.post(BASE, donnees, format="json", **self._entetes(user, **kw))

    def get(self, chemin="", user=None, **kw):
        return self.client.get(f"{BASE}{chemin}", **self._entetes(user, **kw))


class GardeTests(_Base):
    def test_schema_auth_et_cle_hors_annales(self):
        self.assertEqual(SujetInedit._meta.db_table, "auth_sujet_inedit")
        self.assertEqual(schema_pour_table(SujetInedit._meta.db_table), SCHEMA_AUTH)
        cle = cle_inedit("a" * 32, "sujet")
        self.assertTrue(cle.startswith("inedits/"))
        self.assertNotIn("annales", cle.split("/"))
        with self.assertRaises(CleInvalide):
            exiger_cle_publiee(cle)
        with self.assertRaises(CleIneditRefusee):
            deposer_inedit("annales/x-ens/sujet.md", "piratage")

    def test_sans_secret_403_et_sans_jeton_401(self):
        corps = {"epreuve": "A", "annee": 2026}
        sans_secret = self.client.post(
            BASE,
            corps,
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(self.ada)}",
        )
        self.assertEqual(sans_secret.status_code, 403)
        sans_jeton = self.post(corps)
        self.assertEqual(sans_jeton.status_code, 401)

    def test_epreuve_inconnue_400(self):
        reponse = self.post({"epreuve": "Z", "annee": 2026}, self.ada)
        self.assertEqual(reponse.status_code, 400)
        self.assertEqual(SujetInedit.objects.count(), 0)


class CreationTests(_Base):
    def test_exemple_hors_ligne_persiste_et_reste_prive(self):
        racine = Path(self._tmp.name)
        authentique = racine / "annales" / "x-ens_mp_maths-a_2022" / "sujet.md"
        authentique.parent.mkdir(parents=True)
        authentique.write_text("annale officielle", encoding="utf-8")
        cree = self.post(
            {"epreuve": "A", "annee": 2026, "theme": "réduction | endomorphismes"},
            self.ada,
        )
        self.assertEqual(cree.status_code, 201, cree.content)
        self.assertEqual(cree["Cache-Control"], "no-store")
        corps = cree.json()
        self.assertEqual(corps["mode"], MODE_HORS_LIGNE)
        self.assertEqual(corps["etiquette"], ETIQUETTE)
        self.assertEqual(corps["concours"], "X-ENS")
        self.assertEqual(corps["filiere"], "MP")
        self.assertEqual(corps["matiere"], "Maths A")
        self.assertEqual(corps["annee"], 2026)
        self.assertEqual(corps["theme"], "réduction | endomorphismes")
        self.assertIn("non officiel", corps["contenu"])
        self.assertIn("réduction ∣ endomorphismes", corps["contenu"])
        self.assertTrue(corps["cle_sujet"].startswith("inedits/"))
        self.assertNotIn("annales", corps["cle_sujet"].split("/"))
        self.assertEqual(authentique.read_text(encoding="utf-8"), "annale officielle")
        fichier = racine / corps["cle_sujet"]
        self.assertEqual(fichier.read_text(encoding="utf-8"), corps["contenu"])

        liste = self.get(user=self.ada)
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste.json()["count"], 1)
        self.assertNotIn("contenu", liste.json()["results"][0])

        detail = self.get(f"{corps['slug']}/", user=self.ada)
        self.assertEqual(detail.status_code, 200)
        self.assertIn("pas une annale", detail.json()["contenu"])

        autre = self.get(f"{corps['slug']}/", user=self.bob)
        self.assertEqual(autre.status_code, 404)
        self.assertEqual(self.get(user=self.bob).json()["count"], 0)

        sujet = SujetInedit.objects.get(slug=corps["slug"])
        self.assertEqual(sujet.meta["fichier"], "disque")
        self.assertIn("ANTHROPIC_API_KEY", sujet.meta["secrets_manquants"])
        self.assertNotIn("sk-", str(sujet.meta))

    def test_r2_necrit_pas_et_la_base_suffit(self):
        with override_settings(DOCUMENT_STORAGE="r2"):
            cree = self.post({"epreuve": "B", "annee": 2024}, self.ada)
        self.assertEqual(cree.status_code, 201, cree.content)
        corps = cree.json()
        self.assertEqual(corps["concours"], "X")
        self.assertEqual(corps["matiere"], "Maths B")
        sujet = SujetInedit.objects.get(slug=corps["slug"])
        self.assertEqual(sujet.meta["fichier"], "base")
        self.assertTrue(sujet.cle_sujet.startswith("inedits/"))

    def test_injection_du_moteur_et_echec_sans_enregistrement(self):
        def faux(demande: Demande) -> Production:
            return Production(
                contenu="# Sujet du moteur\n\nInédit.",
                copie="copie",
                notice="notice",
                mode=MODE_MOTEUR,
                meta={"injecte": True},
                concours="X-ENS",
                filiere="MP",
                matiere="Maths A",
            )

        with override_settings(GENERATEUR_SUJET=faux):
            cree = self.post({"epreuve": "A", "annee": 2022, "theme": "séries"}, self.ada)
        self.assertEqual(cree.status_code, 201, cree.content)
        self.assertEqual(cree.json()["mode"], MODE_MOTEUR)
        self.assertIn("moteur", cree.json()["contenu"])

        def vide(_demande: Demande) -> Production:
            return Production(
                contenu="  ",
                copie="",
                notice="",
                mode=MODE_MOTEUR,
                meta={},
                concours="X-ENS",
                filiere="MP",
                matiere="Maths A",
            )

        with override_settings(GENERATEUR_SUJET=vide):
            refuse = self.post({"epreuve": "A", "annee": 2022}, self.ada)
        self.assertEqual(refuse.status_code, 503)
        self.assertEqual(SujetInedit.objects.filter(mode=MODE_MOTEUR, contenu="  ").count(), 0)

    def test_drapeau_moteur_sans_cle_reste_hors_ligne(self):
        with (
            mock.patch.dict(
                os.environ,
                {"BELLECOPIE_GENERATEUR_SUJET": "moteur", "ANTHROPIC_API_KEY": ""},
            ),
            mock.patch("entrainement.generateur._appeler_moteur") as appel,
        ):
            produit = produire(Demande(epreuve="A", annee=2026, theme=""))
        appel.assert_not_called()
        self.assertEqual(produit.mode, MODE_HORS_LIGNE)
        self.assertEqual(produit.meta["secrets_manquants"], ["ANTHROPIC_API_KEY"])

    def test_suppression_du_compte_emporte_les_sujets_et_lexport(self):
        cree = self.post({"epreuve": "A", "annee": 2020}, self.ada)
        slug = cree.json()["slug"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(self.ada)}")
        export = self.client.get("/api/auth/export/")
        self.assertEqual(export.status_code, 200)
        self.assertEqual(export.json()["sujets_entrainement"][0]["slug"], slug)
        self.ada.delete()
        self.assertFalse(SujetInedit.objects.filter(slug=slug).exists())
