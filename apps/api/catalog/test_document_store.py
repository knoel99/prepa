"""Store fichiers (local / R2 simulé) et vue de lecture. Aucun bucket réel."""

from __future__ import annotations

import io
import tempfile
import threading
import time
from pathlib import Path
from unittest.mock import MagicMock, patch
from urllib.parse import urlparse

from config.settings import resoudre_config_r2
from django.core.checks import run_checks
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import SimpleTestCase, TestCase, override_settings
from django.test.utils import captured_stdout

from catalog.client_front import AvecFront
from catalog.document_store import (
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    LocalDocumentStore,
    R2DocumentStore,
    client_r2,
    client_s3,
    exiger_cle_publiee,
    get_document_store,
    normaliser_cle,
    oublier_client_s3,
)
from catalog.models import ExamContext, GeneratedCopy


class NormalisationTests(SimpleTestCase):
    def test_cle_relative_acceptee(self):
        self.assertEqual(
            normaliser_cle("annales/x-ens_mp_maths-a_2022/sujet.PDF"),
            "annales/x-ens_mp_maths-a_2022/sujet.PDF",
        )
        self.assertEqual(normaliser_cle("copies/slug.markdown"), "copies/slug.markdown")

    def test_rejets(self):
        for cle in (
            "",
            "  ",
            "/etc/passwd.pdf",
            "C:/secret.pdf",
            "../secret.pdf",
            "annales/../../secret.pdf",
            "annales/../secret.pdf",
            "annales//sujet.pdf",
            "annales/./sujet.pdf",
            "annales/sujet.pdf\\..\\secret.pdf",
            "notes.txt",
            "annales/sujet.pdf\x00.md",
            "copies/a.md\n",
        ):
            with self.subTest(cle=cle), self.assertRaises(CleInvalide):
                normaliser_cle(cle)

    def test_arbre_publie(self):
        for cle in (
            "annales/x-ens_mp_maths-a_2022/sujet.PDF",
            "annales/x-ens/mp/maths-a/2022/rapport.md",
            "copies/x-ens_mp_maths-a_2022.md",
            "copies/x-ens/mp/maths-a/2022/opus-high.pdf",
            "programmes/programme_mp_maths_2021.markdown",
        ):
            with self.subTest(cle=cle):
                self.assertEqual(exiger_cle_publiee(cle), cle)

    def test_hors_arbre_publie(self):
        for cle in (
            "generated/evaluations/note.md",
            "sources/annales/x/sujet.pdf",
            "annales/a/b/sujet.pdf",
            "copies/a/b.md",
            "programmes/sous/nom.pdf",
            "backup/note.md",
        ):
            with self.subTest(cle=cle), self.assertRaises(CleInvalide):
                exiger_cle_publiee(cle)


class LocalStoreTests(SimpleTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name) / "docs"
        self.racine.mkdir()
        self.copie = self.racine / "copies"
        self.copie.mkdir()
        (self.copie / "x.md").write_text("# Titre\n\nDéjà vu.\n", encoding="utf-8")
        (self.racine / "sujet.pdf").write_bytes(b"%PDF-1.4\n")
        self.store = LocalDocumentStore(self.racine)

    def test_lit_markdown_et_pdf(self):
        self.assertEqual(self.store.lire_texte("copies/x.md"), "# Titre\n\nDéjà vu.\n")
        with self.store.ouvrir_binaire("sujet.pdf") as flux:
            self.assertEqual(flux.read(), b"%PDF-1.4\n")
        self.assertTrue(self.store.existe("copies/x.md"))
        self.assertIsNone(self.store.url_lecture("sujet.pdf"))

    def test_absent(self):
        self.assertFalse(self.store.existe("copies/manquant.md"))
        with self.assertRaises(DocumentIntrouvable):
            self.store.lire_texte("copies/manquant.md")

    def test_utf8_illisible(self):
        (self.copie / "binaire.md").write_bytes(b"\xff\xfe")
        with self.assertRaises(DocumentIllisible):
            self.store.lire_texte("copies/binaire.md")

    def test_lien_qui_sort_de_la_racine(self):
        dehors = Path(self.tmp.name) / "dehors"
        dehors.mkdir()
        (dehors / "secret.pdf").write_bytes(b"%PDF-secret")
        (self.racine / "lien").symlink_to(dehors, target_is_directory=True)
        with self.assertRaises(CleInvalide):
            self.store.ouvrir_binaire("lien/secret.pdf")
        with self.assertRaises(CleInvalide):
            self.store.existe("lien/secret.pdf")

    def test_lister_prefixe(self):
        (self.racine / "annales" / "x-ens_mp_maths-a_2024").mkdir(parents=True)
        (self.racine / "annales" / "x-ens_mp_maths-a_2024" / "sujet.md").write_text(
            "# Sujet\n", encoding="utf-8"
        )
        (self.racine / "annales" / "x-ens_mp_maths-a_2024" / "note.txt").write_text(
            "ignorer", encoding="utf-8"
        )
        (self.racine / "copies" / "x-ens_mp_maths-a_2024.md").write_text("# C\n", encoding="utf-8")
        self.assertEqual(
            self.store.lister("annales"),
            {"annales/x-ens_mp_maths-a_2024/sujet.md"},
        )
        self.assertEqual(
            self.store.lister("copies"),
            {"copies/x.md", "copies/x-ens_mp_maths-a_2024.md"},
        )
        self.assertEqual(self.store.lister("absent"), set())

    def test_remontee_lexicale(self):
        secret = Path(self.tmp.name) / "secret.md"
        secret.write_text("SECRET", encoding="utf-8")
        with self.assertRaises(CleInvalide):
            self.store.lire_texte("../secret.md")


class R2StoreTests(SimpleTestCase):
    def _store(self, ttl=120):
        return R2DocumentStore(
            bucket="bucket",
            endpoint_url="https://example.r2.cloudflarestorage.com",
            access_key_id="id",
            secret_access_key="secret",
            presign_ttl=ttl,
        )

    def test_client_region_auto_signature_v4(self):
        oublier_client_s3()
        self.addCleanup(oublier_client_s3)
        with (
            override_settings(
                R2_BUCKET="bucket",
                R2_ENDPOINT_URL="https://example.r2.cloudflarestorage.com",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="secret",
            ),
            patch("boto3.client") as fabrique,
        ):
            client_r2()
        self.assertEqual(fabrique.call_args.args[0], "s3")
        kwargs = fabrique.call_args.kwargs
        self.assertEqual(kwargs["region_name"], "auto")
        self.assertEqual(kwargs["endpoint_url"], "https://example.r2.cloudflarestorage.com")
        self.assertEqual(kwargs["aws_access_key_id"], "id")
        self.assertEqual(kwargs["aws_secret_access_key"], "secret")
        self.assertEqual(kwargs["config"].signature_version, "s3v4")

    def test_url_presignee(self):
        client = MagicMock()
        client.head_object.return_value = {}
        client.generate_presigned_url.return_value = "https://signed.example/sujet.pdf"
        store = self._store()
        with patch.object(store, "_client", return_value=client):
            url = store.url_lecture("annales/x/sujet.pdf")
        self.assertEqual(url, "https://signed.example/sujet.pdf")
        client.head_object.assert_called_once_with(Bucket="bucket", Key="annales/x/sujet.pdf")
        client.generate_presigned_url.assert_called_once_with(
            "get_object",
            Params={"Bucket": "bucket", "Key": "annales/x/sujet.pdf"},
            ExpiresIn=120,
        )

    def test_absent_et_panne(self):
        from botocore.exceptions import ClientError

        def erreur(code, statut):
            return ClientError(
                {
                    "Error": {"Code": code, "Message": "x"},
                    "ResponseMetadata": {"HTTPStatusCode": statut},
                },
                "HeadObject",
            )

        store = self._store()
        client = MagicMock()
        client.head_object.side_effect = erreur("NoSuchKey", 404)
        with patch.object(store, "_client", return_value=client):
            self.assertFalse(store.existe("annales/x/sujet.pdf"))
            client.generate_presigned_url.assert_not_called()
        client.head_object.side_effect = erreur("InternalError", 500)
        with patch.object(store, "_client", return_value=client):
            from catalog.document_store import StockageIndisponible

            with self.assertRaises(StockageIndisponible):
                store.url_lecture("annales/x/sujet.pdf")

    def test_secrets_vides(self):
        with self.assertRaises(ImproperlyConfigured):
            R2DocumentStore(
                bucket="",
                endpoint_url="",
                access_key_id="",
                secret_access_key="",
            )

    def test_lister_ignore_les_cles_illicites(self):
        store = self._store()
        client = MagicMock()
        paginator = MagicMock()
        paginator.paginate.return_value = [
            {
                "Contents": [
                    {"Key": "annales/x-ens_mp_maths-a_2024/sujet.pdf"},
                    {"Key": "annales/notes.txt"},
                ]
            },
            {"Contents": [{"Key": "annales/x-ens_mp_maths-a_2024/sujet.md"}]},
        ]
        client.get_paginator.return_value = paginator
        with patch.object(store, "_client", return_value=client):
            cles = store.lister("annales")
        self.assertEqual(
            cles,
            {
                "annales/x-ens_mp_maths-a_2024/sujet.pdf",
                "annales/x-ens_mp_maths-a_2024/sujet.md",
            },
        )
        paginator.paginate.assert_called_once_with(Bucket="bucket", Prefix="annales/")

    def test_un_seul_client_reutilise_y_compris_entre_threads(self):
        """Deux lectures, huit fils : un seul appel à boto3, un seul objet."""
        oublier_client_s3()
        self.addCleanup(oublier_client_s3)
        arguments = {
            "endpoint_url": "https://example.r2.cloudflarestorage.com",
            "access_key_id": "id",
            "secret_access_key": "secret",
        }
        cree: list[MagicMock] = []

        def fabrique(*_args, **_kwargs):
            client = MagicMock()
            cree.append(client)
            time.sleep(0.02)
            return client

        resultats: list[MagicMock] = []
        garde = threading.Lock()

        def appel():
            client = client_s3(**arguments)
            with garde:
                resultats.append(client)

        with patch("boto3.client", side_effect=fabrique):
            fils = [threading.Thread(target=appel) for _ in range(8)]
            for fil in fils:
                fil.start()
            for fil in fils:
                fil.join(timeout=5)
            encore = client_s3(**arguments)
        self.assertTrue(all(not fil.is_alive() for fil in fils))
        self.assertEqual(len(cree), 1)
        self.assertEqual({id(client) for client in resultats}, {id(cree[0])})
        self.assertIs(encore, cree[0])

    def test_un_autre_secret_remplace_le_client_sans_en_garder_deux(self):
        oublier_client_s3()
        self.addCleanup(oublier_client_s3)
        premier, second = MagicMock(), MagicMock()
        with patch("boto3.client", side_effect=[premier, second]) as fabrique:
            ancien = client_s3(
                endpoint_url="https://example.r2.cloudflarestorage.com",
                access_key_id="id",
                secret_access_key="ancien",
            )
            nouveau = client_s3(
                endpoint_url="https://example.r2.cloudflarestorage.com",
                access_key_id="id",
                secret_access_key="nouveau",
            )
            encore = client_s3(
                endpoint_url="https://example.r2.cloudflarestorage.com",
                access_key_id="id",
                secret_access_key="nouveau",
            )
        self.assertIs(ancien, premier)
        self.assertIs(nouveau, second)
        self.assertIs(encore, second)
        self.assertEqual(fabrique.call_count, 2)

    def test_deux_stores_partagent_le_client(self):
        oublier_client_s3()
        self.addCleanup(oublier_client_s3)
        with patch("boto3.client", return_value=MagicMock()) as fabrique:
            gauche = self._store()._client()
            droite = self._store()._client()
        self.assertIs(gauche, droite)
        self.assertEqual(fabrique.call_count, 1)

    def test_cle_invalide_sans_reseau(self):
        store = self._store()
        with patch.object(store, "_client") as client, self.assertRaises(CleInvalide):
            store.existe("../secret.pdf")
        client.assert_not_called()


class SelectionStoreTests(SimpleTestCase):
    def test_defaut_local(self):
        with override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR="/tmp/docs"):
            store = get_document_store()
        self.assertIsInstance(store, LocalDocumentStore)
        self.assertEqual(store.mode, "local")

    def test_r2(self):
        with override_settings(
            DOCUMENT_STORAGE="r2",
            R2_BUCKET="b",
            R2_ENDPOINT_URL="https://e.example",
            R2_ACCESS_KEY_ID="id",
            R2_SECRET_ACCESS_KEY="sec",
            R2_PRESIGN_TTL_SECONDS=90,
        ):
            store = get_document_store()
        self.assertIsInstance(store, R2DocumentStore)
        self.assertEqual(store.presign_ttl, 90)

    def test_alias_render(self):
        cfg = resoudre_config_r2(
            {
                "R2_BUCKET_NAME": "bellecopie-docs",
                "R2_ENDPOINT": "https://abc.r2.cloudflarestorage.com",
                "R2_ACCOUNT_ID": "abc",
                "R2_ACCESS_KEY_ID": "id",
                "R2_SECRET_ACCESS_KEY": "sec",
            }
        )
        self.assertEqual(cfg["bucket"], "bellecopie-docs")
        self.assertEqual(cfg["endpoint_url"], "https://abc.r2.cloudflarestorage.com")
        self.assertEqual(cfg["access_key_id"], "id")

    def test_account_id_fabrique_l_endpoint(self):
        cfg = resoudre_config_r2(
            {
                "R2_BUCKET_NAME": "b",
                "R2_ACCOUNT_ID": "abc123",
                "R2_ACCESS_KEY_ID": "id",
                "R2_SECRET_ACCESS_KEY": "sec",
            }
        )
        self.assertEqual(cfg["endpoint_url"], "https://abc123.r2.cloudflarestorage.com")
        douteux = resoudre_config_r2({"R2_ACCOUNT_ID": "https://evil.example"})
        self.assertEqual(douteux["endpoint_url"], "")

    def test_canonique_prime_sur_alias(self):
        cfg = resoudre_config_r2(
            {
                "R2_BUCKET": "canon",
                "R2_BUCKET_NAME": "alias",
                "R2_ENDPOINT_URL": "https://canon.example",
                "R2_ENDPOINT": "https://alias.example",
                "R2_ACCESS_KEY_ID": "id",
                "R2_SECRET_ACCESS_KEY": "sec",
            }
        )
        self.assertEqual(cfg["bucket"], "canon")
        self.assertEqual(cfg["endpoint_url"], "https://canon.example")

    def test_mode_inconnu(self):
        with override_settings(DOCUMENT_STORAGE="s3"), self.assertRaises(ImproperlyConfigured):
            get_document_store()

    def test_check_r2_incomplet(self):
        with override_settings(
            DOCUMENT_STORAGE="r2",
            R2_BUCKET="",
            R2_ENDPOINT_URL="",
            R2_ACCESS_KEY_ID="",
            R2_SECRET_ACCESS_KEY="",
        ):
            ids = [e.id for e in run_checks() if e.id == "catalog.E001"]
        self.assertEqual(ids, ["catalog.E001"])

    def test_check_local_silencieux(self):
        with override_settings(DOCUMENT_STORAGE="local"):
            ids = [e.id for e in run_checks() if e.id == "catalog.E001"]
        self.assertEqual(ids, [])


def _flux(reponse) -> bytes:
    """Corps d'une `FileResponse` (pas d'attribut `content` à partir de Django 6)."""
    return b"".join(reponse.streaming_content)


def _arbre(racine: Path) -> None:
    (racine / "annales" / "x-ens_mp_maths-a_2022").mkdir(parents=True)
    (racine / "copies").mkdir()
    (racine / "annales" / "x-ens_mp_maths-a_2022" / "sujet.pdf").write_bytes(b"%PDF-1.4 local")
    (racine / "annales" / "x-ens_mp_maths-a_2022" / "sujet.md").write_text(
        "# Sujet\n\nÉpreuve.\n", encoding="utf-8"
    )
    (racine / "copies" / "x-ens_mp_maths-a_2022.md").write_text("# fichier\n", encoding="utf-8")
    (racine / "notes.txt").write_text("ignorer", encoding="utf-8")


class VueDocumentsTests(AvecFront, SimpleTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        _arbre(self.racine)
        self.ctx = override_settings(
            DOCUMENT_STORAGE="local",
            BELLECOPIE_DOCUMENTS_DIR=self.racine,
        )
        self.ctx.enable()
        self.addCleanup(self.ctx.disable)

    def test_markdown_texte_et_json(self):
        url = "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.md"
        texte = self.client.get(url)
        self.assertEqual(texte.status_code, 200)
        self.assertTrue(texte["Content-Type"].startswith("text/markdown"))
        self.assertIn("Épreuve", texte.content.decode())
        self.assertIn("public", texte["Cache-Control"])

        brut = self.client.get(url + "?format=json")
        self.assertEqual(brut.status_code, 200)
        self.assertEqual(brut.json()["cle"], "annales/x-ens_mp_maths-a_2022/sujet.md")
        self.assertEqual(brut.json()["contenu"], "# Sujet\n\nÉpreuve.\n")
        self.assertIn("Épreuve", brut.content.decode())

        via_accept = self.client.get(url, HTTP_ACCEPT="application/json")
        self.assertEqual(via_accept.json()["contenu"], "# Sujet\n\nÉpreuve.\n")
        # Même URL, deux corps selon Accept : un cache partagé doit les distinguer.
        vary = {nom.strip().lower() for nom in via_accept["Vary"].split(",")}
        self.assertLessEqual({"accept", "x-bellecopie-front"}, vary)
        force_texte = self.client.get(url + "?format=text", HTTP_ACCEPT="application/json")
        self.assertTrue(force_texte["Content-Type"].startswith("text/markdown"))

    def test_pdf_local_flux_et_url(self):
        url = "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf"
        flux = self.client.get(url)
        self.assertEqual(flux.status_code, 200)
        self.assertEqual(flux["Content-Type"], "application/pdf")
        self.assertEqual(flux["X-Robots-Tag"], "noindex")
        self.assertIn("inline", flux["Content-Disposition"])
        self.assertIn("sujet.pdf", flux["Content-Disposition"])
        self.assertNotIn(str(self.racine), flux["Content-Disposition"])
        self.assertEqual(_flux(flux), b"%PDF-1.4 local")

        meta = self.client.get(url + "?format=url")
        self.assertEqual(meta.status_code, 200)
        self.assertEqual(meta.json()["content_type"], "application/pdf")
        chemin = urlparse(meta.json()["url"]).path
        self.assertEqual(_flux(self.client.get(chemin)), b"%PDF-1.4 local")

    def test_chemin_plat_absent_renvoie_vers_la_cle_hierarchique(self):
        dossier = self.racine / "annales" / "ccinp" / "mp" / "physique" / "2026"
        dossier.mkdir(parents=True)
        (dossier / "sujet.pdf").write_bytes(b"%PDF-1.4 canon")
        ancien = self.client.get("/api/catalog/documents/annales/ccinp_mp_physique_2026/sujet.pdf")
        self.assertEqual(ancien.status_code, 302)
        self.assertEqual(
            urlparse(ancien["Location"]).path,
            "/api/catalog/documents/annales/ccinp/mp/physique/2026/sujet.pdf",
        )
        self.assertIn("no-store", ancien["Cache-Control"])
        suivi = self.client.get(urlparse(ancien["Location"]).path)
        self.assertEqual(suivi.status_code, 200)
        self.assertEqual(_flux(suivi), b"%PDF-1.4 canon")

        introuvable = self.client.get(
            "/api/catalog/documents/annales/ccinp_mp_physique_2099/sujet.pdf"
        )
        self.assertEqual(introuvable.status_code, 404)
        self.assertEqual(introuvable.json()["detail"], "document introuvable")

    def test_pdf_annale_priorite_demandee_et_repli_dans_les_deux_sens(self):
        for role in ("sujet", "rapport"):
            plate = f"annales/enm_auditeurs_cas-pratique-de-droit-civil_2025/{role}.pdf"
            canonique = f"annales/enm/auditeurs/cas-pratique-de-droit-civil/2025/{role}.pdf"
            for present_plat, present_canon in (
                (False, False),
                (True, False),
                (False, True),
                (True, True),
            ):
                with self.subTest(role=role, plat=present_plat, canonique=present_canon):
                    for cle, present, corps in (
                        (plate, present_plat, b"%PDF-1.4 plat"),
                        (canonique, present_canon, b"%PDF-1.4 canonique"),
                    ):
                        chemin = self.racine / cle
                        chemin.parent.mkdir(parents=True, exist_ok=True)
                        chemin.unlink(missing_ok=True)
                        if present:
                            chemin.write_bytes(corps)
                    for cle, presente, autre, autre_presente, corps in (
                        (plate, present_plat, canonique, present_canon, b"%PDF-1.4 plat"),
                        (canonique, present_canon, plate, present_plat, b"%PDF-1.4 canonique"),
                    ):
                        url = f"/api/catalog/documents/{cle}"
                        reponse = self.client.get(url, follow=True)
                        if presente:
                            self.assertEqual(reponse.redirect_chain, [])
                            self.assertEqual(_flux(reponse), corps)
                        elif autre_presente:
                            self.assertEqual(
                                reponse.redirect_chain, [(f"/api/catalog/documents/{autre}", 302)]
                            )
                            self.assertEqual(reponse.status_code, 200)
                            self.assertTrue(_flux(reponse).startswith(b"%PDF-1.4 "))
                        else:
                            self.assertEqual(reponse.status_code, 404)
                            self.assertEqual(reponse.redirect_chain, [])

    def test_repli_pdf_annale_conserve_query_et_entetes(self):
        plate = "annales/enm_auditeurs_note-de-synthese_2025/sujet.pdf"
        canonique = "annales/enm/auditeurs/note-de-synthese/2025/sujet.pdf"
        chemin = self.racine / plate
        chemin.parent.mkdir(parents=True)
        chemin.write_bytes(b"%PDF-1.4 synthese")
        for fmt in ("stream", "json", "url"):
            with self.subTest(format=fmt):
                query = f"format={fmt}&x=a%2Bb"
                reponse = self.client.get(f"/api/catalog/documents/{canonique}?{query}")
                self.assertEqual(reponse.status_code, 302)
                self.assertEqual(reponse["Location"], f"/api/catalog/documents/{plate}?{query}")
                self.assertEqual(reponse["Cache-Control"], "private, no-store")
                self.assertEqual(reponse["X-Robots-Tag"], "noindex")
                suivi = self.client.get(reponse["Location"])
                self.assertEqual(suivi.status_code, 200)
                if fmt == "stream":
                    self.assertEqual(_flux(suivi), b"%PDF-1.4 synthese")
                else:
                    self.assertEqual(suivi.json()["cle"], plate)

    def test_aucun_repli_hors_pdf_annales_ou_vers_identite_voisine(self):
        for demandee, autre in (
            (
                "annales/enm/auditeurs/droit-civil/2025/sujet.md",
                "annales/enm_auditeurs_droit-civil_2025/sujet.md",
            ),
            (
                "annales/enm/au_diteurs/droit-civil/2025/sujet.pdf",
                "annales/enm_au_diteurs_droit-civil_2025/sujet.pdf",
            ),
            (
                "annales/enm/auditeurs/droit-civil/2025/sujet.pdf",
                "annales/enm_auditeurs_droit-civil_2026/sujet.pdf",
            ),
            (
                "annales/enm/auditeurs/droit-civil/2025/rapport.pdf",
                "annales/enm_auditeurs_droit-civil_2025/sujet.pdf",
            ),
            (
                "copies/enm/auditeurs/droit-civil/2025/opus.pdf",
                "copies/enm_auditeurs_droit-civil_2025.pdf",
            ),
            (
                "corriges/enm_auditeurs_droit-civil_2025/brut.pdf",
                "corriges/enm_auditeurs_droit-civil_2025/guide.pdf",
            ),
            ("programmes/enm_2025.pdf", "programmes/enm_2026.pdf"),
        ):
            with self.subTest(cle=demandee):
                chemin = self.racine / autre
                chemin.parent.mkdir(parents=True, exist_ok=True)
                chemin.write_bytes(b"%PDF-1.4 autre")
                reponse = self.client.get(f"/api/catalog/documents/{demandee}", follow=True)
                self.assertEqual(reponse.status_code, 404)
                self.assertEqual(reponse.redirect_chain, [])

    def test_404_absent_invalide_et_methode(self):
        absent = self.client.get("/api/catalog/documents/copies/personne.md")
        self.assertEqual(absent.status_code, 404)
        self.assertEqual(absent.json()["detail"], "document introuvable")
        self.assertIn("no-store", absent["Cache-Control"])

        for cle in (
            "annales/%2e%2e/secret.md",
            "notes.txt",
            "annales/%5Csecret.pdf",
        ):
            with self.subTest(cle=cle):
                r = self.client.get(f"/api/catalog/documents/{cle}")
                self.assertEqual(r.status_code, 404)
                self.assertNotIn(b"SECRET", r.content)

        self.assertEqual(
            self.client.post("/api/catalog/documents/copies/x-ens_mp_maths-a_2022.md").status_code,
            405,
        )
        inconnu = self.client.get(
            "/api/catalog/documents/copies/x-ens_mp_maths-a_2022.md?format=xml"
        )
        self.assertEqual(inconnu.status_code, 400)
        self.assertEqual(inconnu.json()["detail"], "format inconnu")
        texte_pdf = self.client.get(
            "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf?format=text"
        )
        self.assertEqual(texte_pdf.status_code, 400)

    def test_fichier_hors_arbre_reste_introuvable(self):
        dossier = self.racine / "generated" / "evaluations"
        dossier.mkdir(parents=True)
        (dossier / "note.md").write_text("HORS-ARBRE", encoding="utf-8")
        r = self.client.get("/api/catalog/documents/generated/evaluations/note.md")
        self.assertEqual(r.status_code, 404)
        self.assertEqual(r.json()["detail"], "document introuvable")
        self.assertNotIn(b"HORS-ARBRE", r.content)

        (self.racine / "programmes").mkdir()
        (self.racine / "programmes" / "programme_mp_maths.md").write_text(
            "# Prog\n", encoding="utf-8"
        )
        prog = self.client.get("/api/catalog/documents/programmes/programme_mp_maths.md")
        self.assertEqual(prog.status_code, 200)
        self.assertIn("Prog", prog.content.decode())

    def test_markdown_illisible(self):
        (self.racine / "copies" / "binaire.md").write_bytes(b"\xff")
        r = self.client.get("/api/catalog/documents/copies/binaire.md")
        self.assertEqual(r.status_code, 415)
        self.assertEqual(r.json()["detail"], "document illisible")

    def test_r2_redirige_et_streame(self):
        from botocore.exceptions import ClientError

        client = MagicMock()
        client.head_object.return_value = {}
        client.generate_presigned_url.return_value = "https://signed.example/sujet.pdf?X-Amz=1"
        client.get_object.return_value = {
            "Body": io.BytesIO(b"%PDF-stream"),
            "ContentLength": 12,
        }
        with (
            override_settings(
                DOCUMENT_STORAGE="r2",
                R2_BUCKET="b",
                R2_ENDPOINT_URL="https://e.example",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="sec",
                R2_PRESIGN_TTL_SECONDS=90,
            ),
            patch("catalog.document_store.client_s3", return_value=client),
        ):
            redirection = self.client.get(
                "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf"
            )
            self.assertEqual(redirection.status_code, 302)
            self.assertEqual(redirection["Location"], "https://signed.example/sujet.pdf?X-Amz=1")
            self.assertIn("no-store", redirection["Cache-Control"])
            self.assertEqual(redirection["X-Robots-Tag"], "noindex")
            self.assertEqual(
                client.generate_presigned_url.call_args.kwargs["ExpiresIn"],
                90,
            )

            flux = self.client.get(
                "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf?format=stream"
            )
            self.assertEqual(flux.status_code, 200)
            self.assertEqual(_flux(flux), b"%PDF-stream")
            self.assertEqual(flux["Content-Length"], "12")
            self.assertEqual(flux["X-Robots-Tag"], "noindex")

            url = self.client.get(
                "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf?format=json"
            )
            self.assertEqual(url.status_code, 200)
            self.assertEqual(url.json()["url"], "https://signed.example/sujet.pdf?X-Amz=1")
            self.assertIsNone(url.get("X-Robots-Tag"))

            client.get_object.return_value = {
                "Body": io.BytesIO(b"# depuis R2\n"),
                "ContentLength": 12,
            }
            md = self.client.get("/api/catalog/documents/copies/x-ens_mp_maths-a_2022.md")
            self.assertEqual(md.status_code, 200)
            self.assertIn("depuis R2", md.content.decode())

            client.get_object.side_effect = ClientError(
                {
                    "Error": {"Code": "NoSuchKey", "Message": "no"},
                    "ResponseMetadata": {"HTTPStatusCode": 404},
                },
                "GetObject",
            )
            manquant = self.client.get("/api/catalog/documents/copies/absent.md")
            self.assertEqual(manquant.status_code, 404)

            client.get_object.side_effect = None
            client.head_object.side_effect = ClientError(
                {
                    "Error": {"Code": "InternalError", "Message": "boom"},
                    "ResponseMetadata": {"HTTPStatusCode": 500},
                },
                "HeadObject",
            )
            panne = self.client.get(
                "/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf"
            )
            self.assertEqual(panne.status_code, 502)
            self.assertEqual(panne.json()["detail"], "stockage indisponible")
            self.assertNotIn(b"boom", panne.content)

    def test_r2_sans_secrets(self):
        with override_settings(
            DOCUMENT_STORAGE="r2",
            R2_BUCKET="",
            R2_ENDPOINT_URL="",
            R2_ACCESS_KEY_ID="",
            R2_SECRET_ACCESS_KEY="",
        ):
            r = self.client.get("/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf")
        self.assertEqual(r.status_code, 503)
        self.assertEqual(r.json()["detail"], "stockage non configuré")


class CoexistenceCatalogueTests(AvecFront, TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        _arbre(self.racine)
        ctx = override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=self.racine)
        ctx.enable()
        self.addCleanup(ctx.disable)
        self.ep = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            has_sujet=True,
            has_rapport=True,
        )
        GeneratedCopy.objects.create(
            epreuve=self.ep,
            provider="opus",
            model="m",
            contenu="# base",
            avec_rapport_jury=True,
        )

    def test_banque_et_copie_en_base_restent_en_place(self):
        detail = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/")
        self.assertEqual(detail.status_code, 200)
        copie = detail.json()["copies"][0]
        self.assertNotIn("contenu", copie)
        self.assertTrue(copie["a_texte"])
        texte = self.client.get(
            f"/api/catalog/epreuves/x-ens_mp_maths-a_2022/texte/copie-{copie['id']}"
        )
        self.assertEqual(texte.content.decode(), "# base")
        self.assertIn("polytechnique.edu", detail.json()["sujet_url"])

        banque = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet")
        self.assertEqual(banque.status_code, 302)
        self.assertIn("polytechnique.edu", banque["Location"])
        self.assertEqual(
            self.client.get(
                "/api/catalog/epreuves/x-ens_mp_maths-a_2022/sujet/markdown"
            ).status_code,
            404,
        )

        pdf = self.client.get("/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf")
        self.assertEqual(_flux(pdf), b"%PDF-1.4 local")
        copie = self.client.get("/api/catalog/documents/copies/x-ens_mp_maths-a_2022.md")
        self.assertEqual(copie.content.decode(), "# fichier\n")


class SyncR2Tests(SimpleTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        _arbre(self.racine)
        (self.racine / "lien.md").symlink_to(self.racine / "copies" / "x-ens_mp_maths-a_2022.md")

    def test_dry_run_sans_secrets(self):
        with (
            override_settings(
                R2_BUCKET="",
                R2_ENDPOINT_URL="",
                R2_ACCESS_KEY_ID="",
                R2_SECRET_ACCESS_KEY="",
            ),
            patch("catalog.management.commands.sync_docs_to_r2.client_s3") as fabrique,
            captured_stdout() as sortie,
        ):
            call_command("sync_docs_to_r2", "--dir", str(self.racine), "--dry-run")
        fabrique.assert_not_called()
        texte = sortie.getvalue()
        self.assertIn("copies/x-ens_mp_maths-a_2022.md", texte)
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.pdf", texte)
        self.assertNotIn("notes.txt", texte)
        self.assertNotIn("lien.md", texte)
        self.assertIn("ignoré", texte)

    def test_prefixe_et_envoi(self):
        client = MagicMock()
        with (
            override_settings(
                R2_BUCKET="bucket-test",
                R2_ENDPOINT_URL="https://e.example",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="sec",
            ),
            patch("catalog.management.commands.sync_docs_to_r2.client_s3", return_value=client),
            captured_stdout() as sortie,
        ):
            call_command(
                "sync_docs_to_r2",
                "--dir",
                str(self.racine),
                "--prefix",
                "backup",
            )
        self.assertIn("envoyé", sortie.getvalue())
        cles = [appel.args[2] for appel in client.upload_file.call_args_list]
        self.assertIn("backup/copies/x-ens_mp_maths-a_2022.md", cles)
        self.assertNotIn("notes.txt", " ".join(cles))
        md = next(a for a in client.upload_file.call_args_list if a.args[2].endswith(".md"))
        pdf = next(a for a in client.upload_file.call_args_list if a.args[2].endswith(".pdf"))
        self.assertEqual(md.kwargs["ExtraArgs"]["ContentType"], "text/markdown")
        self.assertEqual(pdf.kwargs["ExtraArgs"]["ContentType"], "application/pdf")
        self.assertEqual(pdf.args[1], "bucket-test")

    def _envoyer(self, client, *options: str) -> tuple[list[str], str]:
        with (
            override_settings(
                R2_BUCKET="bucket-test",
                R2_ENDPOINT_URL="https://e.example",
                R2_ACCESS_KEY_ID="id",
                R2_SECRET_ACCESS_KEY="sec",
            ),
            patch("catalog.management.commands.sync_docs_to_r2.client_s3", return_value=client),
            captured_stdout() as sortie,
        ):
            call_command("sync_docs_to_r2", "--dir", str(self.racine), *options)
        return [appel.args[2] for appel in client.upload_file.call_args_list], sortie.getvalue()

    def _client_avec(self, etags: dict[str, str]) -> MagicMock:
        client = MagicMock()

        def lister(Bucket, Prefix, **_):
            contenu = [
                {"Key": c, "ETag": f'"{e}"'} for c, e in etags.items() if c.startswith(Prefix)
            ]
            return {"Contents": contenu, "IsTruncated": False}

        client.list_objects_v2.side_effect = lister
        return client

    def test_envoi_incremental_saute_les_fichiers_identiques(self):
        import hashlib

        md = self.racine / "copies" / "x-ens_mp_maths-a_2022.md"
        client = self._client_avec(
            {
                "copies/x-ens_mp_maths-a_2022.md": hashlib.md5(md.read_bytes()).hexdigest(),
                "annales/x-ens_mp_maths-a_2022/sujet.pdf": "0" * 32,  # contenu différent
            }
        )
        cles, sortie = self._envoyer(client)
        self.assertNotIn("copies/x-ens_mp_maths-a_2022.md", cles)
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.pdf", cles)  # ETag différent
        self.assertIn("annales/x-ens_mp_maths-a_2022/sujet.md", cles)  # absent de R2
        self.assertIn("1 déjà à jour", sortie)

        client = self._client_avec(
            {"copies/x-ens_mp_maths-a_2022.md": hashlib.md5(md.read_bytes()).hexdigest()}
        )
        cles, _ = self._envoyer(client, "--forcer")
        self.assertIn("copies/x-ens_mp_maths-a_2022.md", cles)
        client.list_objects_v2.assert_not_called()

    def test_liste_illisible_renvoie_tout(self):
        client = MagicMock()
        client.list_objects_v2.side_effect = RuntimeError("panne")
        cles, sortie = self._envoyer(client)
        self.assertEqual(len(cles), 3)
        self.assertIn("illisible", sortie)

    def test_etag_multipart(self):
        import hashlib

        from catalog.management.commands import sync_docs_to_r2 as commande

        fichier = self.racine / "gros.bin"
        fichier.write_bytes(b"a" * 10 + b"b" * 5)
        with patch.object(commande, "TAILLE_PARTIE", 10):
            attendu = hashlib.md5(
                hashlib.md5(b"a" * 10).digest() + hashlib.md5(b"b" * 5).digest()
            ).hexdigest()
            self.assertEqual(commande.etag_local(fichier, "x-2"), f"{attendu}-2")
        self.assertEqual(
            commande.etag_local(fichier, "simple"), hashlib.md5(fichier.read_bytes()).hexdigest()
        )

    def test_dossier_absent_et_prefixe_interdit(self):
        with self.assertRaises(CommandError):
            call_command("sync_docs_to_r2", "--dir", str(self.racine / "absent"), "--dry-run")
        with self.assertRaises(CommandError):
            call_command(
                "sync_docs_to_r2",
                "--dir",
                str(self.racine),
                "--prefix",
                "..",
                "--dry-run",
            )

    def test_envoi_sans_secrets(self):
        with (
            override_settings(
                R2_BUCKET="",
                R2_ENDPOINT_URL="",
                R2_ACCESS_KEY_ID="",
                R2_SECRET_ACCESS_KEY="",
            ),
            self.assertRaises(CommandError),
        ):
            call_command("sync_docs_to_r2", "--dir", str(self.racine))
