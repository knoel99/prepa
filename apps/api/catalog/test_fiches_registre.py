"""Une fiche par épreuve du registre (`catalog.fiches_registre`, `ingest_annales --registre`)."""

from __future__ import annotations

from io import StringIO
from unittest.mock import patch

from django.core.management import CommandError, call_command
from django.db import connection
from django.test import SimpleTestCase, TestCase
from django.test.utils import CaptureQueriesContext

from bellecopie.corpus import urls
from bellecopie.corpus.banques import BANQUES_EXTERNES, EpreuveExterne
from bellecopie.corpus.index import slug as slug_epreuve
from catalog.annales_dossiers import analyser_nom
from catalog.client_front import AvecFront
from catalog.fiches_registre import (
    creer_fiches_registre,
    fiches_absentes,
    fiches_du_registre,
    slugs_registre,
)
from catalog.filieres import decouper_liste
from catalog.models import ExamContext, GeneratedCopy
from catalog.test_sync_r2 import _commande, _ecritures

MATHS_1_MP = "centrale-supelec_mp_maths-1_2026"
MATHS_1_MPI = "centrale-supelec_mpi_maths-1_2026"
MATHS_1_COMPOSITE = "centrale-supelec_mp-mpi_maths-1_2026"


class RegistreTests(SimpleTestCase):
    def test_une_fiche_par_filiere_jamais_composite(self):
        fiches = fiches_du_registre()
        self.assertTrue(fiches)
        slugs = [fiche.slug for fiche in fiches]
        self.assertEqual(len(slugs), len(set(slugs)))
        for fiche in fiches:
            self.assertIsNone(decouper_liste(fiche.slug.split("_")[1]), fiche.slug)
            self.assertEqual(
                slug_epreuve(fiche.concours, fiche.filiere, fiche.matiere, fiche.annee), fiche.slug
            )
        self.assertIn(MATHS_1_MP, slugs)
        self.assertIn(MATHS_1_MPI, slugs)
        self.assertNotIn(MATHS_1_COMPOSITE, slugs)

    def test_chaque_epreuve_du_registre_a_ses_fiches(self):
        """Toute épreuve de ``BANQUES_EXTERNES`` (filière simple ou chacune de sa liste)."""
        slugs = slugs_registre()
        for ep in BANQUES_EXTERNES:
            segment = ep.dossier.split("/")[1].split("_")[1]
            for filiere in decouper_liste(segment) or (ep.filiere,):
                attendu = slug_epreuve(ep.concours, filiere, ep.matiere, ep.annee)
                self.assertIn(attendu, slugs, ep)

    def test_chaque_fiche_a_une_url_de_sujet_ou_de_rapport_servie_par_le_registre(self):
        for fiche in fiches_du_registre():
            sujet, rapport = urls.urls_epreuve(
                fiche.concours, fiche.filiere, fiche.matiere, fiche.annee
            )
            self.assertTrue(sujet or rapport, fiche.slug)


class DossiersSlugRegistreTests(SimpleTestCase):
    """``ingest_annales --dir`` : le nom de dossier du registre redonne son slug et ses
    libellés (bogue « CentraleSupélec » → ``centralesupelec_…`` sans URL)."""

    def test_slug_recalcule_egal_au_slug_du_registre_pour_toutes_les_epreuves(self):
        for ep in BANQUES_EXTERNES:
            nom = ep.dossier.removeprefix("annales/")
            identite = analyser_nom(nom)
            self.assertIsNotNone(identite, nom)
            concours, _filiere, matiere, annee, sg = identite
            self.assertEqual(sg, nom, ep)
            self.assertEqual(annee, ep.annee)
            self.assertEqual(concours, ep.concours, nom)
            self.assertEqual(matiere, ep.matiere, nom)

    def test_centrale_supelec(self):
        identite = analyser_nom("centrale-supelec_mp_maths-1_2023")
        self.assertEqual(identite[0], "Centrale-Supélec")
        self.assertEqual(identite[4], "centrale-supelec_mp_maths-1_2023")
        identite = analyser_nom("centrale-supelec_mp-mpi-pc-psi_redaction_2026")
        self.assertEqual(identite[:3], ("Centrale-Supélec", "MP-MPI-PC-PSI", "Rédaction"))


class CreationFichesRegistreTests(AvecFront, TestCase):
    def test_base_vide_cree_toutes_les_fiches_en_lot(self):
        attendues = fiches_du_registre()
        with CaptureQueriesContext(connection) as requetes:
            bilan = creer_fiches_registre()
        self.assertEqual(len(bilan.creees), len(attendues))
        self.assertEqual(ExamContext.objects.count(), len(attendues))
        # Une lecture, puis des INSERT par lots de 500 : pas une requête par fiche.
        inserts = [q for q in _ecritures(requetes) if q.lstrip().upper().startswith("INSERT")]
        self.assertLessEqual(len(inserts), len(attendues) // 500 + 1)
        self.assertLess(len(requetes.captured_queries), 10)

        fiche = ExamContext.objects.get(slug=MATHS_1_MPI)
        self.assertEqual(
            (fiche.concours, fiche.filiere, fiche.matiere, fiche.annee),
            ("Centrale-Supélec", "MPI", "Maths 1", 2026),
        )
        # Garde-fous : URL lues dans le registre, pas figées en base ; présence à aligner.
        self.assertFalse(ExamContext.objects.exclude(sujet_url="").exists())
        self.assertFalse(ExamContext.objects.exclude(rapport_url="").exists())
        self.assertFalse(ExamContext.objects.filter(presence__isnull=False).exists())
        self.assertFalse(ExamContext.objects.filter(slug=MATHS_1_COMPOSITE).exists())

    def test_idempotent_sans_ecriture_au_second_passage(self):
        creer_fiches_registre()
        avant = ExamContext.objects.count()
        with CaptureQueriesContext(connection) as requetes:
            bilan = creer_fiches_registre()
        self.assertEqual(bilan.creees, [])
        self.assertEqual(bilan.existantes, avant)
        self.assertEqual(ExamContext.objects.count(), avant)
        self.assertEqual(_ecritures(requetes), [])
        self.assertEqual(len(requetes.captured_queries), 1)

    def test_n_ecrase_ni_ne_duplique_une_fiche_existante(self):
        tenue = ExamContext.objects.create(
            slug=MATHS_1_MP,
            concours="Centrale-Supélec",
            filiere="MP",
            matiere="Maths 1",
            annee=2026,
            sujet_url="https://banque.example/saisie.pdf",
            has_sujet=True,
            chemin_sujet_md="annales/centrale-supelec/mp/maths-1/2026/sujet.md",
        )
        copie = GeneratedCopy.objects.create(
            epreuve=tenue, provider="claude-code", nature="corrige_brut", contenu="corps"
        )
        # Même identité, autre slug (libellé saisi) : pas de seconde fiche.
        ExamContext.objects.create(
            slug="ccinp-ancien_mp_maths-1_2026",
            concours="ccinp",
            filiere="mp",
            matiere="maths-1",
            annee=2026,
        )
        bilan = creer_fiches_registre()
        self.assertNotIn(MATHS_1_MP, bilan.creees)
        self.assertNotIn("ccinp_mp_maths-1_2026", bilan.creees)
        self.assertFalse(ExamContext.objects.filter(slug="ccinp_mp_maths-1_2026").exists())
        tenue.refresh_from_db()
        self.assertEqual(tenue.sujet_url, "https://banque.example/saisie.pdf")
        self.assertEqual(tenue.chemin_sujet_md, "annales/centrale-supelec/mp/maths-1/2026/sujet.md")
        self.assertTrue(GeneratedCopy.objects.filter(pk=copie.pk, epreuve=tenue).exists())
        self.assertIn(MATHS_1_MPI, bilan.creees)

    def test_epreuve_lien_seulement_sans_pdf(self):
        """Épreuve dont la banque n'autorise que le lien (ECRICOME) : la fiche existe, le
        lien de la banque est servi par l'API, aucun PDF ni URL en base."""
        lien = EpreuveExterne(
            "Banque Lien",
            "ECG",
            "Maths approfondies",
            2026,
            None,
            "https://banque.example/annales-2026.pdf",
        )
        registre = [*BANQUES_EXTERNES, lien]
        with (
            patch("bellecopie.corpus.banques.BANQUES_EXTERNES", registre),
            patch.object(urls, "BANQUES_EXTERNES", registre),
        ):
            creer_fiches_registre()
            sg = "banque-lien_ecg_maths-approfondies_2026"
            fiche = ExamContext.objects.get(slug=sg)
            self.assertEqual((fiche.sujet_url, fiche.rapport_url), ("", ""))
            corps = self.client.get(f"/api/catalog/epreuves/{sg}/").json()
        self.assertIsNone(corps["sujet_url"])
        self.assertEqual(corps["rapport_url"], "https://banque.example/annales-2026.pdf")
        self.assertTrue(corps["has_rapport"])
        self.assertFalse(corps["has_sujet"])

    def test_api_sert_les_url_du_registre_sans_n_plus_un(self):
        creer_fiches_registre()
        attendu = urls.urls_epreuve("Centrale-Supélec", "MP-MPI", "Maths 1", 2026)
        self.assertTrue(attendu[0])
        corps = self.client.get(f"/api/catalog/epreuves/{MATHS_1_MPI}/").json()
        self.assertEqual(corps["sujet_url"], attendu[0])
        self.assertTrue(corps["has_sujet"])

        with CaptureQueriesContext(connection) as petite:
            self.client.get("/api/catalog/epreuves/", {"concours": "Banque PT"})
        with CaptureQueriesContext(connection) as grande:
            liste = self.client.get("/api/catalog/epreuves/").json()
        self.assertEqual(len(liste["results"]), 80)
        self.assertEqual(liste["count"], ExamContext.objects.count())
        # Requêtes de la page en nombre constant (annotées), quel que soit le nombre de fiches.
        self.assertLessEqual(len(grande.captured_queries), len(petite.captured_queries) + 1)
        self.assertLess(len(grande.captured_queries), 6)


class IngestAnnalesRegistreTests(AvecFront, TestCase):
    def test_commande_sur_base_vide_puis_idempotente(self):
        sortie = StringIO()
        call_command("ingest_annales", "--registre", stdout=sortie)
        self.assertIn("Registre :", sortie.getvalue())
        # Manifeste Maths A, plus le registre (Maths A 2026 en commun).
        self.assertTrue(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2022").exists())
        self.assertTrue(ExamContext.objects.filter(slug=MATHS_1_MPI).exists())
        self.assertEqual(fiches_absentes(), [])
        total = ExamContext.objects.count()
        call_command("ingest_annales", "--registre", stdout=StringIO())
        self.assertEqual(ExamContext.objects.count(), total)

    def test_dry_run_n_ecrit_rien(self):
        sortie = StringIO()
        call_command("ingest_annales", "--registre", "--dry-run", stdout=sortie)
        self.assertEqual(ExamContext.objects.count(), 0)
        self.assertIn(f"[dry] créer {MATHS_1_MPI}", sortie.getvalue())

    def test_registre_par_defaut_sans_option(self):
        """Sans option (ancien `buildCommand` d'un Blueprint non resynchronisé), les fiches
        du registre sont créées : elles ne dépendent plus de `render.yaml`."""
        sortie = StringIO()
        call_command("ingest_annales", stdout=sortie)
        self.assertIn("Registre :", sortie.getvalue())
        self.assertTrue(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2022").exists())
        self.assertTrue(ExamContext.objects.filter(slug=MATHS_1_MPI).exists())
        self.assertEqual(fiches_absentes(), [])
        total = ExamContext.objects.count()
        call_command("ingest_annales", "--registre", stdout=StringIO())  # no-op compatible
        self.assertEqual(ExamContext.objects.count(), total)

    def test_sans_registre_manifeste_seul(self):
        call_command("ingest_annales", "--sans-registre", stdout=StringIO())
        self.assertTrue(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2022").exists())
        self.assertFalse(ExamContext.objects.filter(slug=MATHS_1_MPI).exists())
        with self.assertRaises(CommandError):
            call_command("ingest_annales", "--registre", "--sans-registre", stdout=StringIO())

    def test_refuse_avec_dir(self):
        with self.assertRaises(CommandError):
            call_command("ingest_annales", "--registre", "--dir", ".", stdout=StringIO())


class SyncNeSupprimePasLeRegistreTests(TestCase):
    def test_fiches_du_registre_sans_objet_r2_restent(self):
        creer_fiches_registre()
        avant = set(ExamContext.objects.values_list("slug", flat=True))
        with CaptureQueriesContext(connection) as requetes:
            sortie, _ = _commande({"annales/note.txt"}, {"copies/note.txt"})
        self.assertEqual(set(ExamContext.objects.values_list("slug", flat=True)), avant)
        self.assertNotIn("supprimer", sortie)
        # Pas de `copies.exists()` par fiche du registre.
        self.assertLess(len(requetes.captured_queries), 40)

    def test_fiche_du_registre_garde_sa_ligne_quand_ses_cles_partent(self):
        """Une fiche du registre dont l'objet R2 disparaît reste (vidée), au lieu de
        partir comme une fiche née d'une clé."""
        ExamContext.objects.create(
            slug="ccinp_mp_physique_2026",
            concours="CCINP",
            filiere="MP",
            matiere="Physique",
            annee=2026,
            chemin_sujet_md="annales/ccinp/mp/physique/2026/sujet.md",
        )
        self.assertIn("ccinp_mp_physique_2026", slugs_registre())
        _commande({"annales/note.txt"}, set())
        fiche = ExamContext.objects.get(slug="ccinp_mp_physique_2026")
        self.assertEqual(fiche.chemin_sujet_md, "")

    def test_cle_r2_rattachee_a_la_fiche_du_registre(self):
        creer_fiches_registre()
        total = ExamContext.objects.count()
        _commande({"annales/centrale-supelec/mp/maths-1/2026/sujet.md"}, set())
        self.assertEqual(ExamContext.objects.count(), total)
        fiche = ExamContext.objects.get(slug=MATHS_1_MP)
        self.assertEqual(fiche.chemin_sujet_md, "annales/centrale-supelec/mp/maths-1/2026/sujet.md")

    def test_hors_registre_toujours_supprimee(self):
        ExamContext.objects.create(
            slug="x-ens_mp_maths-a_2019",
            concours="x-ens",
            filiere="mp",
            matiere="maths-a",
            annee=2019,
        )
        self.assertNotIn("x-ens_mp_maths-a_2019", slugs_registre())
        _commande({"annales/note.txt"}, set())
        self.assertFalse(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2019").exists())
