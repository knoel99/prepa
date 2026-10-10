"""OpenRouter simulé : aucun appel vers openrouter.ai.

La clé de test est factice. Le transport est soit injecté, soit un serveur
sur 127.0.0.1.
"""

from __future__ import annotations

import gc
import json
import os
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from catalog.models import ExamContext, GeneratedCopy
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from ia_gratuite.aide import extrait
from ia_gratuite.client import (
    URL_DEFAUT,
    AppelInterrompu,
    CleAbsente,
    ModeleRefuse,
    QuotaGratuit,
    _dotenv,
    completer,
    disponible,
    modele_gratuit,
)
from ia_gratuite.sujet import decouper

User = get_user_model()

CLE_TEST = "sk-or-test-ne-pas-envoyer"
MODELE = "google/gemma-4-31b-it:free"
SECOURS = "nvidia/nemotron-3-super-120b-a12b:free"
_ENV_VIDE = {
    "OPENROUTER_API_KEY": "",
    "BELLECOPIE_OPENROUTER_MODELE": "",
    "BELLECOPIE_OPENROUTER_MODELE_SECOURS": "",
    "BELLECOPIE_OPENROUTER_URL": "",
    "BELLECOPIE_GENERATEUR_SUJET": "",
    "ANTHROPIC_API_KEY": "",
}


def _corps_modele(texte: str) -> bytes:
    return json.dumps(
        {"choices": [{"message": {"role": "assistant", "content": texte}}]},
        ensure_ascii=False,
    ).encode()


def rss_octets() -> int:
    for ligne in Path("/proc/self/status").read_text(encoding="utf-8").splitlines():
        if ligne.startswith("VmRSS:"):
            return int(ligne.split()[1]) * 1024
    raise AssertionError("VmRSS absente")


class ModeleTests(SimpleTestCase):
    def test_suffixe_free_seul_passe(self):
        self.assertEqual(modele_gratuit(f"  {MODELE}  "), MODELE)
        for refuse in (
            "openai/gpt-4o",
            "openrouter/free",
            "google/gemma-4-31b-it",
            ":free",
            "vendor/model:free:nitro",
            "vendor/model:free extra",
            "",
            "pas-de-slash:free",
        ):
            with self.assertRaises(ModeleRefuse):
                modele_gratuit(refuse)


class DecoupageTests(SimpleTestCase):
    def test_trois_blocs_ou_texte_nu(self):
        sujet, copie, notice = decouper(
            "préambule\n<<<SUJET>>>\nÉnoncé $A$.\n<<<COPIE>>>\nPiste.\n<<<NOTICE>>>\nPiège."
        )
        self.assertEqual(sujet, "Énoncé $A$.")
        self.assertEqual(copie, "Piste.")
        self.assertEqual(notice, "Piège.")
        self.assertEqual(decouper("sans balise"), ("sans balise", "", ""))


class ExtraitTests(SimpleTestCase):
    def test_isole_la_question_demandee(self):
        texte = (
            "**Question 1.** Marqueur alpha unique.\n\n"
            "suite alpha\n\n"
            "## Question 2a\n\n"
            "Marqueur beta unique.\n\n"
            "**Question 3.** Marqueur gamma.\n"
        )
        morceau = extrait(texte, "2a")
        self.assertIn("Marqueur beta unique.", morceau)
        self.assertNotIn("alpha unique", morceau)
        self.assertNotIn("gamma", morceau)
        self.assertIn("alpha unique", extrait(texte, ""))


class _Http:
    def __init__(self, reponses: list[tuple[int, str]]):
        self.reponses = reponses
        self.corps: list[bytes] = []
        self.urls: list[str] = []

    def __call__(self, url: str, corps: bytes, delai: float) -> tuple[int, bytes]:
        self.urls.append(url)
        self.corps.append(corps)
        indice = min(len(self.corps) - 1, len(self.reponses) - 1)
        statut, texte = self.reponses[indice]
        return statut, _corps_modele(texte) if statut != 429 else b'{"error":"rate"}'


@override_settings(IA_GRATUITE_HTTP=None)
class ClientTests(SimpleTestCase):
    def setUp(self):
        _dotenv.cache_clear()
        self._env = mock.patch.dict(os.environ, _ENV_VIDE)
        self._env.start()
        self.addCleanup(self._env.stop)

    def test_cle_absente_n_appelle_pas(self):
        def transport(url, corps, delai):
            raise AssertionError(url)

        with (
            override_settings(IA_GRATUITE_HTTP=transport),
            self.assertRaises(CleAbsente) as capture,
        ):
            completer(systeme="s", utilisateur="u")
        self.assertEqual(capture.exception.statut, 503)
        self.assertIn("absente", str(capture.exception))
        self.assertFalse(disponible())

    def test_modele_payant_refuse_avant_l_appel(self):
        os.environ["OPENROUTER_API_KEY"] = CLE_TEST
        os.environ["BELLECOPIE_OPENROUTER_MODELE"] = "openai/gpt-4o"

        def transport(url, corps, delai):
            raise AssertionError("appel")

        with override_settings(IA_GRATUITE_HTTP=transport), self.assertRaises(ModeleRefuse):
            completer(systeme="s", utilisateur="u")
        self.assertFalse(disponible())

    def test_repli_429_puis_message_si_les_deux_saturent(self):
        os.environ["OPENROUTER_API_KEY"] = CLE_TEST
        http = _Http([(429, ""), (200, "explication de secours")])
        with override_settings(IA_GRATUITE_HTTP=http):
            recu = completer(systeme="s", utilisateur="question élève")
        self.assertEqual(recu.texte, "explication de secours")
        self.assertEqual(recu.modele, SECOURS)
        self.assertTrue(recu.modele.endswith(":free"))
        modeles = [json.loads(corps)["model"] for corps in http.corps]
        self.assertEqual(modeles, [MODELE, SECOURS])
        self.assertNotIn(CLE_TEST.encode(), http.corps[0])
        self.assertEqual(http.urls, [URL_DEFAUT, URL_DEFAUT])

        http_plein = _Http([(429, ""), (429, "")])
        with (
            override_settings(IA_GRATUITE_HTTP=http_plein),
            self.assertRaises(QuotaGratuit) as capture,
        ):
            completer(systeme="s", utilisateur="u")
        self.assertEqual(capture.exception.statut, 429)
        self.assertIn("saturé", str(capture.exception))

    def test_erreur_http_reste_un_echec_clair(self):
        os.environ["OPENROUTER_API_KEY"] = CLE_TEST
        http = _Http([(500, "panne")])
        with (
            override_settings(IA_GRATUITE_HTTP=http),
            self.assertRaises(AppelInterrompu) as capture,
        ):
            completer(systeme="s", utilisateur="u")
        self.assertEqual(capture.exception.statut, 503)
        self.assertNotIn("panne", str(capture.exception))

    def test_url_hors_boucle_locale_n_envoie_pas_la_cle(self):
        os.environ["OPENROUTER_API_KEY"] = CLE_TEST
        os.environ["BELLECOPIE_OPENROUTER_URL"] = "https://evil.example/vol"

        def transport(url, corps, delai):
            raise AssertionError(url)

        with override_settings(IA_GRATUITE_HTTP=transport), self.assertRaises(AppelInterrompu):
            completer(systeme="s", utilisateur="u")


class _Serveur(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True)
        self.recu: list[tuple[str, bytes]] = []
        parent = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                longueur = int(self.headers.get("Content-Length", "0"))
                corps = self.rfile.read(longueur)
                parent.recu.append((self.headers.get("Authorization", ""), corps))
                reponse = _corps_modele("réponse locale")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(reponse)))
                self.end_headers()
                self.wfile.write(reponse)

            def log_message(self, fmt, *args):
                return

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.start()

    def run(self):
        self.httpd.serve_forever()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class TransportLocalTests(SimpleTestCase):
    def test_urllib_reste_sur_la_boucle_locale(self):
        _dotenv.cache_clear()
        serveur = _Serveur()
        self.addCleanup(serveur.close)
        hote, port = serveur.httpd.server_address
        url = f"http://{hote}:{port}/v1/chat/completions"
        with mock.patch.dict(
            os.environ,
            {
                "OPENROUTER_API_KEY": CLE_TEST,
                "BELLECOPIE_OPENROUTER_URL": url,
                "BELLECOPIE_OPENROUTER_MODELE": MODELE,
                "BELLECOPIE_OPENROUTER_MODELE_SECOURS": SECOURS,
            },
        ):
            recu = completer(systeme="systeme court", utilisateur="bonjour")
        self.assertEqual(recu.texte, "réponse locale")
        self.assertEqual(recu.modele, MODELE)
        self.assertEqual(len(serveur.recu), 1)
        autorisation, corps = serveur.recu[0]
        self.assertEqual(autorisation, f"Bearer {CLE_TEST}")
        self.assertEqual(json.loads(corps)["model"], MODELE)
        self.assertNotIn("openrouter.ai", url)


def _epreuve(slug: str, **extra) -> ExamContext:
    valeurs = {
        "concours": "Démo",
        "filiere": "MP",
        "matiere": "Maths A",
        "annee": 2024,
    }
    valeurs.update(extra)
    epreuve, _ = ExamContext.objects.update_or_create(slug=slug, defaults=valeurs)
    return epreuve


class _Api(TestCase):
    def setUp(self):
        cache.clear()
        _dotenv.cache_clear()
        self._env = mock.patch.dict(os.environ, {**_ENV_VIDE, "OPENROUTER_API_KEY": CLE_TEST})
        self._env.start()
        self.addCleanup(self._env.stop)
        self.client = APIClient()
        self.ada = User.objects.create_user("ada-ia@example.com", "ada-ia@example.com", "x" * 12)
        self.bob = User.objects.create_user("bob-ia@example.com", "bob-ia@example.com", "x" * 12)
        self.http = _Http([(200, "Le point de cours est la symétrie.")])

    def _entetes(self, user=None, *, secret=True) -> dict:
        entetes = {}
        if secret:
            entetes["HTTP_X_BELLECOPIE_FRONT"] = settings.BELLECOPIE_FRONT_SECRET
        if user is not None:
            entetes["HTTP_AUTHORIZATION"] = f"Bearer {AccessToken.for_user(user)}"
        return entetes


@override_settings(IA_GRATUITE_HTTP=None)
class DisponibiliteTests(_Api):
    def test_active_selon_la_cle_et_le_suffixe(self):
        oui = self.client.get(
            "/api/catalog/ia/disponibilite/",
            **self._entetes(),
        )
        self.assertEqual(oui.status_code, 200)
        self.assertEqual(oui.json(), {"active": True})
        self.assertNotIn(CLE_TEST, oui.content.decode())
        self.assertEqual(oui["Cache-Control"], "no-store")

        os.environ["BELLECOPIE_OPENROUTER_MODELE"] = "openai/gpt-4o"
        non = self.client.get("/api/catalog/ia/disponibilite/", **self._entetes())
        self.assertEqual(non.json(), {"active": False})

        os.environ["OPENROUTER_API_KEY"] = ""
        os.environ["BELLECOPIE_OPENROUTER_MODELE"] = ""
        eteint = self.client.get("/api/catalog/ia/disponibilite/", **self._entetes())
        self.assertEqual(eteint.json(), {"active": False})

        sans_secret = self.client.get(
            "/api/catalog/ia/disponibilite/",
            HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(self.ada)}",
        )
        self.assertEqual(sans_secret.status_code, 403)


@override_settings(IA_GRATUITE_HTTP=None)
class AideTests(_Api):
    def setUp(self):
        super().setUp()
        self.epreuve = _epreuve("demo-aide-maths")
        GeneratedCopy.objects.create(
            epreuve=self.epreuve,
            provider="demo",
            model="demo",
            contenu="## Question 1\n\nSymétrie du produit scalaire, marqueur corrigé.\n",
            avec_rapport_jury=True,
            published=True,
        )
        voisin = _epreuve("demo-aide-voisin", matiere="Physique", annee=2023)
        GeneratedCopy.objects.create(
            epreuve=voisin,
            provider="demo",
            model="demo",
            contenu="MARQUEUR_VOISIN " + ("x" * 2_000_000),
            avec_rapport_jury=True,
            published=True,
        )

    def post(self, donnees, user=None, **kw):
        with override_settings(IA_GRATUITE_HTTP=self.http):
            return self.client.post(
                "/api/catalog/ia/aide/",
                donnees,
                format="json",
                **self._entetes(user, **kw),
            )

    def test_explication_du_corrige_sans_charger_le_voisin(self):
        gc.collect()
        avant = rss_octets()
        recu = self.post(
            {
                "epreuve_slug": self.epreuve.slug,
                "cible": "corrige",
                "ancre": "1",
                "demande": "Pourquoi la symétrie ?",
            },
            self.ada,
        )
        gc.collect()
        apres = rss_octets()
        self.assertEqual(recu.status_code, 200, recu.content)
        self.assertEqual(recu["Cache-Control"], "no-store")
        corps = recu.json()
        self.assertEqual(corps["reponse"], "Le point de cours est la symétrie.")
        self.assertEqual(corps["modele"], MODELE)
        self.assertNotIn(CLE_TEST, recu.content.decode())
        envoye = self.http.corps[0].decode()
        self.assertIn("marqueur corrigé", envoye)
        self.assertNotIn("MARQUEUR_VOISIN", envoye)
        self.assertLess(len(self.http.corps[0]), 20_000)
        delta = apres - avant
        self.assertLess(delta, 1_500_000, f"RSS {avant} → {apres} (delta {delta})")

    def test_question_du_sujet_et_repli_429(self):
        with tempfile.TemporaryDirectory() as tmp:
            self._question_sur_disque(Path(tmp))

    def _question_sur_disque(self, racine: Path):
        relatif = "annales/demo-aide-maths/sujet.md"
        fichier = racine / relatif
        fichier.parent.mkdir(parents=True)
        fichier.write_text(
            "**Question 1.** Marqueur alpha du sujet.\n\n**Question 2.** Marqueur beta du sujet.\n",
            encoding="utf-8",
        )
        self.epreuve.chemin_sujet_md = relatif
        self.epreuve.save(update_fields=["chemin_sujet_md"])
        self.http.reponses = [(429, ""), (200, "Regarde le rang de la matrice de Gram.")]
        with override_settings(BELLECOPIE_DOCUMENTS_DIR=racine):
            recu = self.post(
                {
                    "epreuve_slug": self.epreuve.slug,
                    "cible": "question",
                    "ancre": "2",
                    "demande": "Je bloque sur le rang.",
                },
                self.ada,
            )
        self.assertEqual(recu.status_code, 200, recu.content)
        self.assertEqual(recu.json()["modele"], SECOURS)
        self.assertEqual(recu.json()["reponse"], "Regarde le rang de la matrice de Gram.")
        envoye = self.http.corps[-1].decode()
        self.assertIn("Marqueur beta du sujet.", envoye)
        self.assertNotIn("alpha du sujet", envoye)

    def test_cles_absente_et_deux_429_ne_sont_pas_des_500(self):
        os.environ["OPENROUTER_API_KEY"] = ""
        eteint = self.post(
            {
                "epreuve_slug": self.epreuve.slug,
                "cible": "corrige",
                "demande": "Pourquoi ?",
            },
            self.ada,
        )
        self.assertEqual(eteint.status_code, 503)
        self.assertIn("absente", eteint.json()["detail"])
        self.assertEqual(self.http.corps, [])

        os.environ["OPENROUTER_API_KEY"] = CLE_TEST
        self.http.reponses = [(429, ""), (429, "")]
        sature = self.post(
            {
                "epreuve_slug": self.epreuve.slug,
                "cible": "corrige",
                "demande": "Pourquoi ?",
            },
            self.ada,
        )
        self.assertEqual(sature.status_code, 429)
        self.assertIn("saturé", sature.json()["detail"])

    def test_garde_compte_epreuve_et_plafond(self):
        sans_jeton = self.post(
            {"epreuve_slug": self.epreuve.slug, "cible": "corrige", "demande": "Pourquoi ?"}
        )
        self.assertEqual(sans_jeton.status_code, 401)
        inconnu = self.post(
            {"epreuve_slug": "personne", "cible": "corrige", "demande": "Pourquoi ?"},
            self.ada,
        )
        self.assertEqual(inconnu.status_code, 404)
        sans_sujet = self.post(
            {"epreuve_slug": self.epreuve.slug, "cible": "question", "demande": "Pourquoi ?"},
            self.ada,
        )
        self.assertEqual(sans_sujet.status_code, 404)
        self.assertIn("texte", sans_sujet.json()["detail"])

        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["aide_ia"]
        self.assertEqual(taux, "5/min")
        nombre = int(taux.split("/")[0])
        cache.clear()
        for _ in range(nombre):
            ok = self.post(
                {
                    "epreuve_slug": self.epreuve.slug,
                    "cible": "corrige",
                    "demande": "Pourquoi ?",
                },
                self.ada,
            )
            self.assertEqual(ok.status_code, 200, ok.content)
        bloque = self.post(
            {"epreuve_slug": self.epreuve.slug, "cible": "corrige", "demande": "Encore."},
            self.ada,
        )
        self.assertEqual(bloque.status_code, 429)
        self.assertIn("Trop de demandes", bloque.json()["detail"])
        autre = self.post(
            {"epreuve_slug": self.epreuve.slug, "cible": "corrige", "demande": "Et Bob ?"},
            self.bob,
        )
        self.assertEqual(autre.status_code, 200, autre.content)


@override_settings(IA_GRATUITE_HTTP=None)
class SujetGratuitTests(_Api):
    def post(self, donnees, user=None):
        with override_settings(IA_GRATUITE_HTTP=self.http):
            return self.client.post(
                "/api/catalog/entrainement/sujets/",
                donnees,
                format="json",
                **self._entetes(user),
            )

    def test_sujet_enregistre_sans_cle_dans_la_reponse(self):
        from entrainement.models import MODE_OPENROUTER, SujetInedit

        self.http.reponses = [
            (
                200,
                "<<<SUJET>>>\n# Sujet inédit\n\n1. Montrer que $A$ n'est pas diagonalisable.\n"
                "<<<COPIE>>>\nPiste : polynôme $(X-1)^2$.\n"
                "<<<NOTICE>>>\nThème : Jordan.\n",
            )
        ]
        avant = SujetInedit.objects.count()
        recu = self.post({"epreuve": "A", "annee": 2026, "theme": "réduction"}, self.ada)
        self.assertEqual(recu.status_code, 201, recu.content)
        corps = recu.json()
        self.assertEqual(corps["mode"], MODE_OPENROUTER)
        self.assertEqual(corps["concours"], "X-ENS")
        self.assertEqual(corps["matiere"], "Maths A")
        self.assertIn("diagonalisable", corps["contenu"])
        self.assertIn("Jordan", corps["notice"])
        self.assertNotIn("<<<SUJET>>>", corps["contenu"])
        self.assertNotIn(CLE_TEST, recu.content.decode())
        sujet = SujetInedit.objects.get(slug=corps["slug"])
        self.assertEqual(sujet.meta["model"], MODELE)
        self.assertNotIn(CLE_TEST, json.dumps(sujet.meta))
        self.assertEqual(SujetInedit.objects.count(), avant + 1)
        envoye = self.http.corps[0].decode()
        self.assertIn("X-ENS", envoye)
        self.assertNotIn("MARQUEUR", envoye)
        self.assertLess(len(self.http.corps[0]), 8_000)

    def test_quota_et_modele_refuse_n_enregistrent_rien(self):
        from entrainement.models import SujetInedit

        self.http.reponses = [(429, ""), (429, "")]
        sature = self.post({"epreuve": "B", "annee": 2024}, self.ada)
        self.assertEqual(sature.status_code, 429, sature.content)
        self.assertIn("saturé", sature.json()["detail"])
        self.assertEqual(SujetInedit.objects.count(), 0)

        os.environ["BELLECOPIE_OPENROUTER_MODELE"] = "claude-opus-4-8"
        refuse = self.post({"epreuve": "A", "annee": 2026}, self.ada)
        self.assertEqual(refuse.status_code, 503, refuse.content)
        self.assertIn(":free", refuse.json()["detail"])
        self.assertEqual(SujetInedit.objects.count(), 0)
        self.assertEqual(len(self.http.corps), 2)

    def test_plafond_par_compte_sur_l_exemple_hors_ligne(self):
        os.environ["OPENROUTER_API_KEY"] = ""
        taux = settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["entrainement"]
        nombre = int(taux.split("/")[0])
        for _ in range(nombre):
            ok = self.post({"epreuve": "A", "annee": 2022}, self.ada)
            self.assertEqual(ok.status_code, 201, ok.content)
            self.assertEqual(ok.json()["mode"], "hors-ligne")
        bloque = self.post({"epreuve": "A", "annee": 2022}, self.ada)
        self.assertEqual(bloque.status_code, 429)
        self.assertIn("Trop de sujets", bloque.json()["detail"])
        autre = self.post({"epreuve": "B", "annee": 2020}, self.bob)
        self.assertEqual(autre.status_code, 201, autre.content)
