"""Compteur de vues : fenêtre de 30 min, HMAC, robots, route protégée, listes sans N+1."""

from __future__ import annotations

from datetime import timedelta
from unittest.mock import patch

from django.test import Client, TestCase, override_settings
from django.utils import timezone

from catalog import vues
from catalog.client_front import AvecFront
from catalog.models import ExamContext, GeneratedCopy, NatureCopie, VueEpreuve
from catalog.vues import (
    FENETRE_DEDUPLICATION,
    compter,
    empreinte_visiteur,
    enregistrer_vue,
    est_robot,
    identifiant_valide,
    purger_vues,
)

SLUG = "x-ens_mp_maths-a_2022"
VISITEUR = "0b7c3a52-5f1e-4c4e-9a4b-2f6f8d1e9c10"
AUTRE = "6f0e1d2c-3b4a-4958-8776-655443322110"
NAVIGATEUR = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/141.0.0.0 Safari/537.36"
)


def _epreuve(**champs) -> ExamContext:
    valeurs = {
        "concours": "X-ENS",
        "filiere": "MP",
        "matiere": "Maths A",
        "annee": 2022,
        "slug": SLUG,
        "has_sujet": True,
    }
    valeurs.update(champs)
    return ExamContext.objects.create(**valeurs)


class FenetreTests(TestCase):
    def setUp(self):
        self.ep = _epreuve()
        self.t0 = timezone.now()
        vues._derniere_purge = None

    def test_constante_unique_trente_minutes(self):
        self.assertEqual(FENETRE_DEDUPLICATION, timedelta(minutes=30))

    def test_premiere_vue_comptee(self):
        comptee, nb = enregistrer_vue(self.ep, VISITEUR, self.t0)
        self.assertTrue(comptee)
        self.assertEqual(nb, 1)

    def test_frontiere_exacte_non_comptee(self):
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        comptee, nb = enregistrer_vue(self.ep, VISITEUR, self.t0 + FENETRE_DEDUPLICATION)
        self.assertFalse(comptee)
        self.assertEqual(nb, 1)

    def test_juste_apres_la_frontiere_comptee(self):
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        apres = self.t0 + FENETRE_DEDUPLICATION + timedelta(seconds=1)
        comptee, nb = enregistrer_vue(self.ep, VISITEUR, apres)
        self.assertTrue(comptee)
        self.assertEqual(nb, 2)

    def test_fenetre_glissante(self):
        """Des passages toutes les 20 min ne recomptent jamais : la fenêtre glisse."""
        for minutes in (0, 20, 40, 60, 80):
            enregistrer_vue(self.ep, VISITEUR, self.t0 + timedelta(minutes=minutes))
        self.ep.refresh_from_db()
        self.assertEqual(self.ep.nb_vues, 1)

    def test_deux_visiteurs(self):
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        _, nb = enregistrer_vue(self.ep, AUTRE, self.t0)
        self.assertEqual(nb, 2)

    def test_deux_fiches_comptent_a_part(self):
        autre = _epreuve(matiere="Maths B", slug="x-ens_mp_maths-b_2022")
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        comptee, nb = enregistrer_vue(autre, VISITEUR, self.t0)
        self.assertTrue(comptee)
        self.assertEqual(nb, 1)

    def test_compter_pur(self):
        self.assertTrue(compter(None, self.t0))
        self.assertFalse(compter(self.t0, self.t0 + FENETRE_DEDUPLICATION))
        juste_apres = self.t0 + FENETRE_DEDUPLICATION + timedelta(microseconds=1)
        self.assertTrue(compter(self.t0, juste_apres))

    def test_purge_des_lignes_perimees(self):
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        enregistrer_vue(self.ep, AUTRE, self.t0 + timedelta(minutes=29))
        supprimees = purger_vues(self.t0 + FENETRE_DEDUPLICATION + timedelta(seconds=1))
        self.assertEqual(supprimees, 1)
        self.assertEqual(VueEpreuve.objects.count(), 1)
        # La purge ne change rien au compte.
        self.ep.refresh_from_db()
        self.assertEqual(self.ep.nb_vues, 2)

    def test_purge_au_fil_de_l_eau(self):
        enregistrer_vue(self.ep, VISITEUR, self.t0)
        tard = self.t0 + timedelta(hours=2)
        enregistrer_vue(self.ep, AUTRE, tard)
        # Le passage tardif a purgé la ligne du premier visiteur.
        self.assertEqual(
            list(VueEpreuve.objects.values_list("visiteur", flat=True)),
            [empreinte_visiteur(AUTRE)],
        )


class HmacTests(TestCase):
    def test_identifiant_jamais_stocke(self):
        ep = _epreuve()
        enregistrer_vue(ep, VISITEUR)
        ligne = VueEpreuve.objects.get()
        self.assertNotIn(VISITEUR, ligne.visiteur)
        self.assertEqual(len(ligne.visiteur), 64)
        self.assertEqual(ligne.visiteur, empreinte_visiteur(VISITEUR))

    def test_cle_dediee_puis_secret_key(self):
        with override_settings(BELLECOPIE_VUES_CLE="", SECRET_KEY="a" * 50):
            sans = empreinte_visiteur(VISITEUR)
        with override_settings(BELLECOPIE_VUES_CLE="", SECRET_KEY="b" * 50):
            autre_secret = empreinte_visiteur(VISITEUR)
        with override_settings(BELLECOPIE_VUES_CLE="cle-dediee", SECRET_KEY="a" * 50):
            dediee = empreinte_visiteur(VISITEUR)
        self.assertNotEqual(sans, autre_secret)
        self.assertNotEqual(sans, dediee)

    def test_identifiants_valides(self):
        self.assertTrue(identifiant_valide(VISITEUR))
        self.assertTrue(identifiant_valide("A" * 22))
        for mauvais in ("", "court", "x" * 65, "a b c d e f g h i j", None, 12, "é" * 20):
            self.assertFalse(identifiant_valide(mauvais), mauvais)


class RobotsTests(TestCase):
    def test_robots(self):
        for ua in (
            "",
            None,
            "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
            "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
            "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2)",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 HeadlessChrome/141.0 Safari/537.36",
            "curl/8.5.0",
            "python-requests/2.32",
            "facebookexternalhit/1.1",
        ):
            self.assertTrue(est_robot(ua), ua)

    def test_navigateurs(self):
        for ua in (
            NAVIGATEUR,
            "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 "
            "(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1",
            "Mozilla/5.0 (Linux; Android 14; CUBOT X30) AppleWebKit/537.36 Chrome/141 Mobile",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:144.0) Gecko/20100101 Firefox/144.0",
        ):
            self.assertFalse(est_robot(ua), ua)


class RouteVueTests(AvecFront, TestCase):
    def setUp(self):
        self.ep = _epreuve()
        vues._derniere_purge = None

    def _poster(self, slug=SLUG, visiteur=VISITEUR, ua=NAVIGATEUR, client=None):
        return (client or self.client).post(
            f"/api/catalog/epreuves/{slug}/vue/",
            {"visiteur": visiteur},
            content_type="application/json",
            HTTP_USER_AGENT=ua,
        )

    def test_compte_puis_reste(self):
        r = self._poster()
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"nb_vues": 1, "comptee": True})
        self.assertEqual(r["Cache-Control"], "no-store")
        r = self._poster()
        self.assertEqual(r.json(), {"nb_vues": 1, "comptee": False})

    def test_robot_ne_compte_pas(self):
        r = self._poster(ua="Mozilla/5.0 (compatible; Googlebot/2.1)")
        self.assertEqual(r.json(), {"nb_vues": 0, "comptee": False})
        self.assertFalse(VueEpreuve.objects.exists())

    def test_identifiant_invalide(self):
        r = self._poster(visiteur="court")
        self.assertEqual(r.json(), {"nb_vues": 0, "comptee": False})

    def test_fiche_inconnue(self):
        self.assertEqual(self._poster(slug="inconnu_mp_maths_2000").status_code, 404)

    def test_get_refuse(self):
        self.assertEqual(self.client.get(f"/api/catalog/epreuves/{SLUG}/vue/").status_code, 405)

    def test_sans_entete_front_refuse(self):
        r = self._poster(client=Client())
        self.assertEqual(r.status_code, 403)
        self.assertFalse(VueEpreuve.objects.exists())
        self.ep.refresh_from_db()
        self.assertEqual(self.ep.nb_vues, 0)

    def test_mauvais_entete_refuse(self):
        r = Client().post(
            f"/api/catalog/epreuves/{SLUG}/vue/",
            {"visiteur": VISITEUR},
            content_type="application/json",
            HTTP_USER_AGENT=NAVIGATEUR,
            HTTP_X_BELLECOPIE_FRONT="pas-le-secret",
        )
        self.assertEqual(r.status_code, 403)

    def test_compteur_dans_fiche_et_liste(self):
        self._poster()
        self._poster(visiteur=AUTRE)
        fiche = self.client.get(f"/api/catalog/epreuves/{SLUG}/").json()
        self.assertEqual(fiche["nb_vues"], 2)
        liste = self.client.get("/api/catalog/epreuves/").json()["results"]
        self.assertEqual(liste[0]["nb_vues"], 2)


class AccueilTests(AvecFront, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.x = _epreuve(nb_vues=5)
        cls.x2 = _epreuve(matiere="Maths B", slug="x-ens_mp_maths-b_2022", nb_vues=1)
        cls.mp = _epreuve(
            concours="Mines-Ponts",
            matiere="Maths 1",
            annee=2024,
            slug="mines-ponts_mp_maths-1_2024",
            nb_vues=7,
        )
        cls.cc = _epreuve(
            concours="CCINP", matiere="Maths 1", annee=2025, slug="ccinp_mp_maths-1_2025"
        )
        # Deux copies sur la même fiche : la somme des vues ne doit pas doubler.
        for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE):
            GeneratedCopy.objects.create(
                epreuve=cls.x, provider="claude-code", model="m", contenu="#", nature=nature
            )

    def test_agregat_par_concours(self):
        corps = self.client.get("/api/catalog/accueil/").json()
        par = {ligne["concours"]: ligne for ligne in corps["concours"]}
        self.assertEqual(
            par["X-ENS"], {"concours": "X-ENS", "nb_epreuves": 2, "nb_corrigees": 1, "nb_vues": 6}
        )
        self.assertEqual(par["Mines-Ponts"]["nb_vues"], 7)
        self.assertEqual(par["CCINP"]["nb_vues"], 0)

    def test_plus_vues(self):
        corps = self.client.get("/api/catalog/accueil/").json()
        self.assertEqual(
            [ep["slug"] for ep in corps["plus_vues"]],
            ["mines-ponts_mp_maths-1_2024", SLUG, "x-ens_mp_maths-b_2022"],
        )
        self.assertEqual(corps["plus_vues"][0]["nb_vues"], 7)

    def test_sans_n_plus_1(self):
        with patch("catalog.serializers.cles_publiees", return_value=frozenset()):
            with self.assertNumQueries(2):
                self.client.get("/api/catalog/accueil/")
            for i in range(5):
                _epreuve(matiere=f"Physique {i}", slug=f"x-ens_mp_physique-{i}_2022", nb_vues=i + 1)
            with self.assertNumQueries(2):
                self.client.get("/api/catalog/accueil/")

    def test_liste_toujours_sans_n_plus_1(self):
        with self.assertNumQueries(2):
            self.client.get("/api/catalog/epreuves/")

    def test_accueil_protege(self):
        self.assertEqual(Client().get("/api/catalog/accueil/").status_code, 403)
