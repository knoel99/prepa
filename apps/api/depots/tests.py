"""Dépôt d'une copie : compte, épreuve, barème placeholder, file.

SQLite, zéro réseau. Le secret du front est celui de `manage.py test`.
"""

from __future__ import annotations

from io import BytesIO
from unittest import mock

from catalog.models import ExamContext
from comptes.postgres import SCHEMA_AUTH, schema_pour_table
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from depots.models import STATUT_COURS, STATUT_FILE, Depot
from depots.notation import (
    MOTEUR_PLACEHOLDER,
    POIDS,
    normaliser_verdict,
    notation_placeholder,
    score_qualite,
)
from depots.pdf_texte import PdfIllisible, extraire_texte_pdf
from depots.views import EcritureDepot

User = get_user_model()

SLUG = "x-ens_mp_maths-a_2022"
BASE = "/api/catalog/depots"
TEXTE = (
    "Question 1. On a donc $x = 1$.\n\nQuestion 2. Ainsi la suite converge car elle est croissante."
)


def _pdf_texte(texte: str) -> bytes:
    """PDF d'une ligne, police standard. Sert à vérifier l'extraction réelle."""
    from pypdf import PdfWriter
    from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

    echappe = texte.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    flux = f"BT /F1 12 Tf 72 720 Td ({echappe}) Tj ET".encode("latin-1")
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    page = writer.pages[0]
    stream = DecodedStreamObject()
    stream.set_data(flux)
    page[NameObject("/Contents")] = writer._add_object(stream)
    police = DictionaryObject(
        {
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        }
    )
    ressources = DictionaryObject(
        {NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(police)})}
    )
    page[NameObject("/Resources")] = ressources
    tampon = BytesIO()
    writer.write(tampon)
    return tampon.getvalue()


def _pdf_pages(nb: int) -> bytes:
    from pypdf import PdfWriter

    writer = PdfWriter()
    for _ in range(nb):
        writer.add_blank_page(width=72, height=72)
    tampon = BytesIO()
    writer.write(tampon)
    return tampon.getvalue()


class _Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug=SLUG
        )
        cls.ada = User.objects.create_user("ada@example.com", "ada@example.com", "x" * 12)
        cls.bob = User.objects.create_user("bob@example.com", "bob@example.com", "x" * 12)

    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def _entetes(self, user=None, *, secret=True) -> dict:
        entetes = {}
        if secret:
            entetes["HTTP_X_BELLECOPIE_FRONT"] = settings.BELLECOPIE_FRONT_SECRET
        if user is not None:
            entetes["HTTP_AUTHORIZATION"] = f"Bearer {AccessToken.for_user(user)}"
        return entetes

    def get(self, chemin, user=None, **kw):
        return self.client.get(chemin, **self._entetes(user, **kw))

    def post(self, chemin, donnees, user=None, **kw):
        return self.client.post(chemin, donnees, format="json", **self._entetes(user, **kw))

    def deposer(self, user=None, **extra):
        corps = {"epreuve_slug": SLUG, "voie": "ia", "contenu": TEXTE, **extra}
        return self.post(f"{BASE}/", corps, user or self.ada)


class NotationPlaceholderTests(TestCase):
    def test_poids_alignes_sur_le_moteur(self):
        from bellecopie.benchmark.grade import POIDS as poids_moteur
        from bellecopie.benchmark.grade import score_qualite as score_moteur

        self.assertEqual(POIDS, poids_moteur)
        criteres = [{"nom": nom, "note": 7} for nom in POIDS]
        self.assertEqual(score_qualite({nom: 7 for nom in POIDS}), score_moteur(criteres))

    def test_signaux_de_forme_geles(self):
        verdict = normaliser_verdict(notation_placeholder("x" * 100, epreuve_slug=SLUG))
        notes = {c["nom"]: c["note"] for c in verdict["criteres"]}
        self.assertEqual(
            notes,
            {
                "Exactitude": 3,
                "Rigueur & justification": 2,
                "Honnêteté intellectuelle": 5,
                "Complétude & profondeur": 2,
                "Maîtrise du cours & périmètre": 5,
                "Rédaction, structure & concision": 3,
            },
        )
        self.assertEqual(verdict["score_qualite_20"], 6.0)
        self.assertEqual(score_qualite(notes), 6.0)
        self.assertTrue(verdict["indicatif"])
        self.assertEqual(verdict["moteur"], MOTEUR_PLACEHOLDER)
        self.assertIsNone(verdict["note_jury"])
        self.assertIsNone(verdict["fidelite"])
        self.assertIn("pas une note de jury", verdict["synthese"])


class PdfTexteTests(TestCase):
    def test_extrait_le_texte(self):
        phrase = "Question 1. On montre que la suite converge donc."
        self.assertIn("converge", extraire_texte_pdf(_pdf_texte(phrase)))

    def test_refuse_un_scan_vide(self):
        with self.assertRaises(PdfIllisible) as ctx:
            extraire_texte_pdf(_pdf_pages(1))
        self.assertIn("Markdown", ctx.exception.message)

    def test_refuse_trop_de_pages(self):
        with self.assertRaises(PdfIllisible) as ctx:
            extraire_texte_pdf(_pdf_pages(31))
        self.assertIn("30", ctx.exception.message)

    def test_refuse_un_pdf_protege(self):
        from pypdf import PdfWriter

        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        writer.encrypt("secret")
        tampon = BytesIO()
        writer.write(tampon)
        with self.assertRaises(PdfIllisible) as ctx:
            extraire_texte_pdf(tampon.getvalue())
        self.assertIn("protégé", ctx.exception.message)


class DepotApiTests(_Base):
    def test_coller_une_copie_note_le_bareme(self):
        reponse = self.deposer()
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse["Cache-Control"], "no-store")
        corps = reponse.json()
        self.assertEqual(corps["epreuve_slug"], SLUG)
        self.assertEqual(corps["voie"], "ia")
        self.assertEqual(corps["statut"], "note")
        self.assertEqual(corps["format_source"], "markdown")
        self.assertEqual(corps["moteur"], MOTEUR_PLACEHOLDER)
        self.assertTrue(corps["verdict"]["indicatif"])
        self.assertIsNone(corps["verdict"]["note_jury"])
        self.assertIsNone(corps["verdict"]["fidelite"])
        self.assertEqual(corps["note_jury_20"], None)
        notes = {c["nom"]: c["note"] for c in corps["verdict"]["criteres"]}
        self.assertEqual(set(notes), set(POIDS))
        self.assertEqual(corps["score_qualite_20"], score_qualite(notes))
        self.assertEqual(corps["verdict"]["score_qualite_20"], corps["score_qualite_20"])
        self.assertIn("XYZZY", self.deposer(contenu=TEXTE + "\nXYZZY-COPIE").json()["contenu"])

        liste = self.get(f"{BASE}/", self.ada)
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste["Cache-Control"], "no-store")
        self.assertEqual(liste.json()["count"], 2)
        self.assertNotIn(b"XYZZY", liste.content)
        self.assertNotIn("contenu", liste.json()["results"][0])

        detail = self.get(f"{BASE}/{corps['id']}/", self.ada)
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.json()["contenu"], TEXTE)

    def test_un_autre_compte_ne_voit_pas_le_depot(self):
        depot = self.deposer().json()
        self.assertEqual(self.get(f"{BASE}/{depot['id']}/", self.bob).status_code, 404)
        self.assertEqual(self.get(f"{BASE}/", self.bob).json()["count"], 0)

    def test_sans_compte(self):
        self.assertEqual(self.get(f"{BASE}/").status_code, 401)
        anonyme = self.post(f"{BASE}/", {"epreuve_slug": SLUG, "voie": "ia", "contenu": TEXTE})
        self.assertEqual(anonyme.status_code, 401)
        self.assertFalse(Depot.objects.exists())

    def test_jeton_invalide(self):
        reponse = self.client.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "contenu": TEXTE},
            format="json",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION="Bearer pas-un-jeton",
        )
        self.assertEqual(reponse.status_code, 401)

    def test_compte_inactif(self):
        jeton = AccessToken.for_user(self.bob)
        User.objects.filter(pk=self.bob.pk).update(is_active=False)
        reponse = self.client.get(
            f"{BASE}/",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION=f"Bearer {jeton}",
        )
        self.assertEqual(reponse.status_code, 401)

    def test_secret_du_front_exige(self):
        self.assertEqual(self.get(f"{BASE}/", self.ada, secret=False).status_code, 403)
        ecrit = self.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "contenu": TEXTE},
            self.ada,
            secret=False,
        )
        self.assertEqual(ecrit.status_code, 403)
        self.assertFalse(Depot.objects.exists())

    def test_epreuve_inconnue(self):
        reponse = self.deposer(epreuve_slug="x-ens_mp_maths-a_1900")
        self.assertEqual(reponse.status_code, 404)
        self.assertFalse(Depot.objects.exists())

    def test_texte_trop_court(self):
        reponse = self.deposer(contenu="trop court")
        self.assertEqual(reponse.status_code, 400)
        self.assertFalse(Depot.objects.exists())

    def test_voie_expert_refusee(self):
        reponse = self.deposer(voie="expert")
        self.assertEqual(reponse.status_code, 400, reponse.content)
        detail = reponse.json()["voie"]
        message = detail if isinstance(detail, str) else detail[0]
        self.assertIn("bientôt", message)
        self.assertFalse(Depot.objects.exists())

    def test_fichier_markdown(self):
        fichier = SimpleUploadedFile("copie.md", TEXTE.encode(), content_type="text/markdown")
        reponse = self.client.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "fichier": fichier},
            format="multipart",
            **self._entetes(self.ada),
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        corps = reponse.json()
        self.assertEqual(corps["format_source"], "markdown")
        self.assertEqual(corps["nom_fichier"], "copie.md")
        self.assertEqual(corps["contenu"], TEXTE)
        self.assertEqual(corps["statut"], "note")

    def test_fichier_pdf(self):
        phrase = "Question 1. On montre que la suite converge donc et ainsi."
        fichier = SimpleUploadedFile(
            "copie.pdf", _pdf_texte(phrase), content_type="application/pdf"
        )
        reponse = self.client.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "fichier": fichier},
            format="multipart",
            **self._entetes(self.ada),
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        corps = reponse.json()
        self.assertEqual(corps["format_source"], "pdf")
        self.assertIn("converge", corps["contenu"])
        self.assertEqual(corps["nom_fichier"], "copie.pdf")

    def test_pdf_sans_texte(self):
        fichier = SimpleUploadedFile("scan.pdf", _pdf_pages(1), content_type="application/pdf")
        reponse = self.client.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "fichier": fichier},
            format="multipart",
            **self._entetes(self.ada),
        )
        self.assertEqual(reponse.status_code, 400, reponse.content)
        self.assertFalse(Depot.objects.exists())

    def test_texte_et_fichier_ensemble(self):
        fichier = SimpleUploadedFile("copie.md", TEXTE.encode(), content_type="text/markdown")
        reponse = self.client.post(
            f"{BASE}/",
            {"epreuve_slug": SLUG, "voie": "ia", "contenu": TEXTE, "fichier": fichier},
            format="multipart",
            **self._entetes(self.ada),
        )
        self.assertEqual(reponse.status_code, 400)
        self.assertFalse(Depot.objects.exists())

    def test_schema_auth_et_suppression_du_compte(self):
        self.assertEqual(schema_pour_table(Depot._meta.db_table), SCHEMA_AUTH)
        self.assertEqual(Depot._meta.db_table, "auth_depot")
        self.deposer()
        self.ada.delete()
        self.assertFalse(Depot.objects.exists())

    def test_plafond_par_compte(self):
        self.assertEqual(EcritureDepot.scope, "depot")
        self.assertEqual(settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["depot"], "10/min")
        with mock.patch.object(EcritureDepot, "get_rate", return_value="2/min"):
            self.assertEqual(self.deposer().status_code, 201)
            self.assertEqual(self.deposer().status_code, 201)
            bloque = self.deposer()
            self.assertEqual(bloque.status_code, 429)
            self.assertIn("dépôts", bloque.json()["detail"])
            self.assertNotIn("Requête ralentie", bloque.json()["detail"])
            self.assertRegex(bloque["Retry-After"], r"^[1-9][0-9]*$")
        self.assertEqual(Depot.objects.filter(auteur=self.ada).count(), 2)

    @override_settings(DEPOT_PLANIFICATION="file")
    def test_mode_file_puis_commande(self):
        reponse = self.deposer()
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["statut"], "en_file")
        self.assertIsNone(reponse.json()["verdict"])
        call_command("noter_depots")
        detail = self.get(f"{BASE}/{reponse.json()['id']}/", self.ada)
        self.assertEqual(detail.json()["statut"], "note")
        self.assertEqual(detail.json()["moteur"], MOTEUR_PLACEHOLDER)

    @override_settings(DEPOT_PLANIFICATION="file")
    def test_debloquer_un_en_cours(self):
        reponse = self.deposer()
        Depot.objects.filter(pk=reponse.json()["id"]).update(statut=STATUT_COURS)
        call_command("noter_depots", "--debloquer")
        self.assertEqual(
            self.get(f"{BASE}/{reponse.json()['id']}/", self.ada).json()["statut"], "note"
        )

    @override_settings(DEPOT_PLANIFICATION="file")
    def test_relancer_un_echec(self):
        reponse = self.deposer()
        Depot.objects.filter(pk=reponse.json()["id"]).update(statut="echec", erreur="x")
        call_command("noter_depots")
        self.assertEqual(
            self.get(f"{BASE}/{reponse.json()['id']}/", self.ada).json()["statut"], "echec"
        )
        call_command("noter_depots", "--relancer")
        detail = self.get(f"{BASE}/{reponse.json()['id']}/", self.ada).json()
        self.assertEqual(detail["statut"], "note")
        self.assertEqual(detail["erreur"], "")

    def test_notateur_branche_recalcule_le_score(self):
        def juge(contenu, *, epreuve_slug):
            self.assertIn("Question 1", contenu)
            self.assertEqual(epreuve_slug, SLUG)
            return {
                "moteur": "juge-test",
                "indicatif": False,
                "criteres": [{"nom": nom, "note": 8, "commentaire": "relu"} for nom in POIDS],
                "note_jury": 14,
                "fidelite": None,
                "synthese": "Verdict de test.",
                "score_qualite_20": 0,
            }

        with override_settings(NOTATEUR_DEPOT=juge):
            corps = self.deposer().json()
        self.assertEqual(corps["moteur"], "juge-test")
        self.assertFalse(corps["verdict"]["indicatif"])
        self.assertEqual(corps["score_qualite_20"], 16.0)
        self.assertEqual(corps["note_jury_20"], 14.0)
        self.assertNotEqual(corps["verdict"]["score_qualite_20"], 0)

    def test_notateur_en_erreur_laisse_un_echec_sans_fuite(self):
        def boom(contenu, *, epreuve_slug):
            raise RuntimeError("secret-interne-du-modele")

        with override_settings(NOTATEUR_DEPOT=boom):
            corps = self.deposer().json()
        self.assertEqual(corps["statut"], "echec")
        self.assertNotIn("secret-interne", corps["erreur"])
        self.assertIn("pas abouti", corps["erreur"])
        self.assertIsNone(corps["verdict"])

    def test_la_commande_ignore_une_ligne_deja_notee(self):
        identifiant = self.deposer().json()["id"]
        self.assertEqual(Depot.objects.get(pk=identifiant).statut, "note")
        call_command("noter_depots")
        self.assertEqual(Depot.objects.get(pk=identifiant).statut, "note")
        self.assertEqual(Depot.objects.filter(statut=STATUT_FILE).count(), 0)
