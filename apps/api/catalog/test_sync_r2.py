"""Alignement du catalogue sur R2 : découpage, gardes, écritures, fil web."""

from __future__ import annotations

import tempfile
from io import StringIO
from pathlib import Path
from unittest.mock import MagicMock, patch

from django.core.cache import cache
from django.db import connection
from django.test import TestCase, override_settings
from django.test.utils import CaptureQueriesContext

from catalog.client_front import ClientFront
from catalog.management.commands.sync_catalog_from_r2 import Command
from catalog.models import ExamContext
from catalog.sync_periodique import (
    INTERVALLE_SECONDES,
    _prendre_verrou,
    est_processus_web,
    passer_une_fois,
)
from catalog.sync_r2 import ListeInutilisable, decouper, lire_prefixe

CHARGEMENT = "catalog.management.commands.sync_catalog_from_r2.charger_listes"

SUJET_PDF = "annales/centrale-supelec/mp/maths-1/2026/sujet.pdf"
SUJET_MD = "annales/x-ens/mp/maths-a/2024/sujet.md"
SUJET_PDF_A = "annales/x-ens/mp/maths-a/2024/sujet.pdf"
COPIE_OPUS = "copies/x-ens/mp/maths-a/2024/opus.md"
COPIE_OPUS_PDF = "copies/x-ens/mp/maths-a/2024/opus.pdf"
COPIE_SONNET = "copies/x-ens/mp/maths-a/2024/sonnet.md"
PLATE = "copies/x-ens_mp_maths-a_2024.md"
SLUG_MATHS_A = "x-ens_mp_maths-a_2024"
FILIERE_CCINP = "mp-mpi-pc-psi-tpc-tsi"
CLE_CCINP_MD = f"copies/ccinp/{FILIERE_CCINP}/francais-philosophie/2026/claude-code.md"
CLE_CCINP_PDF = f"copies/ccinp/{FILIERE_CCINP}/francais-philosophie/2026/claude-code.pdf"
SLUG_CCINP = f"ccinp_{FILIERE_CCINP}_francais-philosophie_2026"
PHRASE_CCINP = "La dissertation de français-philosophie commence ici."


def _commande(annales, copies, *, dry_run: bool = False) -> tuple[str, str]:
    sortie, erreur = StringIO(), StringIO()
    with patch(CHARGEMENT, return_value=(set(annales), set(copies))):
        arguments = ["--dry-run"] if dry_run else []
        Command(stdout=sortie, stderr=erreur).handle(*arguments, dry_run=dry_run)
    return sortie.getvalue(), erreur.getvalue()


def _refuser(effet) -> str:
    erreur = StringIO()
    with patch(CHARGEMENT, side_effect=effet):
        Command(stdout=StringIO(), stderr=erreur).handle(dry_run=False)
    return erreur.getvalue()


class DecoupageTests(TestCase):
    def test_decoupe_les_deux_formes(self):
        annale = decouper("annales/x-ens/mp/maths-a/2024/rapport.pdf")
        copie = decouper("copies/centrale-supelec/mp-mpi/maths-1/2026/claude-code.md")
        self.assertIsNotNone(annale)
        self.assertIsNotNone(copie)
        assert annale is not None and copie is not None
        self.assertEqual(annale.slug, "x-ens_mp_maths-a_2024")
        self.assertEqual((annale.nom, annale.ext), ("rapport", "pdf"))
        self.assertEqual(copie.slug, "centrale-supelec_mp-mpi_maths-1_2026")
        self.assertEqual(copie.nom, "claude-code")
        self.assertEqual(copie.concours, "centrale-supelec")
        self.assertEqual(copie.filiere, "mp-mpi")
        self.assertEqual(copie.matiere, "maths-1")

    def test_accepte_la_filiere_composee_et_refuse_au_dela_de_la_colonne(self):
        plafond = ExamContext._meta.get_field("filiere").max_length
        self.assertEqual(len(FILIERE_CCINP), 21)
        self.assertLessEqual(len(FILIERE_CCINP), plafond)

        parse = decouper(CLE_CCINP_MD)
        jumeau = decouper(CLE_CCINP_PDF)
        self.assertIsNotNone(parse)
        self.assertIsNotNone(jumeau)
        assert parse is not None and jumeau is not None
        self.assertEqual(parse.filiere, FILIERE_CCINP)
        self.assertEqual(parse.slug, SLUG_CCINP)
        self.assertEqual(parse.concours, "ccinp")
        self.assertEqual(parse.matiere, "francais-philosophie")
        self.assertEqual(parse.annee, 2026)
        self.assertEqual((parse.nom, parse.ext), ("claude-code", "md"))
        self.assertEqual(jumeau.slug, parse.slug)
        self.assertEqual(jumeau.ext, "pdf")

        pile = "m" * plafond
        tenu = decouper(f"copies/ccinp/{pile}/francais-philosophie/2026/claude-code.md")
        self.assertIsNotNone(tenu)
        assert tenu is not None
        self.assertEqual(tenu.filiere, pile)

        trop = "m" * (plafond + 1)
        self.assertIsNone(decouper(f"copies/ccinp/{trop}/francais-philosophie/2026/claude-code.md"))

    def test_ignore_plat_programmes_demo_et_suffixes(self):
        ignores = [
            "copies/x-ens_mp_maths-a_2024.md",
            "copies/x-ens_mp_maths-a_2024.pdf",
            "annales/x-ens_mp_maths-a_2024/sujet.pdf",
            "programmes/programme_mp_maths_2021.md",
            "copies/demo/mp/maths-a/2024/corrige.md",
            "annales/x-ens/mp/demo-maths/2024/sujet.pdf",
            "copies/x-ens/mp/maths-a/2024/opus.tex",
            "copies/x-ens/mp/maths-a/2024/opus.meta",
            "copies/x-ens/mp/maths-a/2024/opus.aux",
            "copies/x-ens/mp/maths-a/2024/opus.log",
            "annales/x-ens/mp/maths-a/2024/sujet.tex",
        ]
        self.assertTrue(all(decouper(cle) is None for cle in ignores))

    def test_pagination_coupee_ou_en_erreur(self):
        client = MagicMock()
        client.list_objects_v2.return_value = {
            "IsTruncated": True,
            "Contents": [{"Key": SUJET_PDF}],
        }
        with self.assertRaises(ListeInutilisable):
            lire_prefixe(client, "seau", "annales")

        client.list_objects_v2.side_effect = RuntimeError("réseau")
        with self.assertRaises(ListeInutilisable):
            lire_prefixe(client, "seau", "copies")

    def test_pagination_suivie_jusqu_au_bout(self):
        client = MagicMock()
        client.list_objects_v2.side_effect = [
            {
                "IsTruncated": True,
                "NextContinuationToken": "suite",
                "Contents": [{"Key": SUJET_PDF}],
            },
            {
                "IsTruncated": False,
                "Contents": [{"Key": SUJET_MD}],
            },
        ]
        self.assertEqual(lire_prefixe(client, "seau", "annales"), {SUJET_PDF, SUJET_MD})


class SyncCatalogTests(TestCase):
    def test_refuse_liste_vide_erreur_ou_tronquee(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            cles_copies=[COPIE_OPUS],
            chemin_sujet_md=SUJET_MD,
        )
        avant = epreuve.updated_at

        # Copies vides alors que la fiche a encore une clé copies/.
        _, erreur_copies = _commande({"annales/autre.txt"}, set())
        # Annales vides alors que la fiche a encore un sujet.
        _, erreur_annales = _commande(set(), {COPIE_OPUS})
        erreur_reseau = _refuser(ListeInutilisable("erreur réseau"))
        erreur_coupee = _refuser(ListeInutilisable("annales/ pagination coupée"))

        epreuve.refresh_from_db()
        self.assertEqual(epreuve.cles_copies, [COPIE_OPUS])
        self.assertEqual(epreuve.chemin_sujet_md, SUJET_MD)
        self.assertEqual(epreuve.updated_at, avant)
        self.assertEqual(ExamContext.objects.count(), 1)
        for message in (erreur_copies, erreur_annales, erreur_reseau, erreur_coupee):
            self.assertIn("inutilisable", message)

    def test_cree_depuis_une_annale_sans_libelle_invente(self):
        voisine = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2026,
            slug="x-ens_mp_maths-a_2026",
            sujet_url="https://banque.example/sujet",
        )
        annales = {
            SUJET_PDF,
            "annales/centrale-supelec/mp/maths-1/2026/sujet.tex",
            "copies/demo/mp/maths-1/2026/opus.md",
        }
        copies = {"copies/centrale-supelec_mp_maths-1_2026.md"}
        _commande(annales, copies)

        creee = ExamContext.objects.get(slug="centrale-supelec_mp_maths-1_2026")
        self.assertEqual(creee.concours, "centrale-supelec")
        self.assertEqual(creee.filiere, "mp")
        self.assertEqual(creee.matiere, "maths-1")
        self.assertEqual(creee.annee, 2026)
        self.assertNotEqual(creee.matiere, voisine.matiere)
        self.assertNotEqual(creee.concours, voisine.concours)
        self.assertEqual(creee.chemin_sujet_md, "")
        self.assertEqual(creee.chemin_rapport_md, "")
        self.assertEqual(list(creee.cles_copies), [])
        self.assertTrue(creee.has_sujet)
        self.assertFalse(creee.has_rapport)
        voisine.refresh_from_db()
        self.assertEqual(voisine.concours, "X-ENS")
        self.assertEqual(voisine.sujet_url, "https://banque.example/sujet")
        self.assertEqual(ExamContext.objects.count(), 2)

    def test_met_a_jour_sans_ecraser_la_cle_plate(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            sujet_url="https://banque.example/a",
            rapport_url="https://banque.example/b",
            has_sujet=True,
            cles_copies=[PLATE],
        )
        _commande(
            {SUJET_PDF_A, SUJET_MD},
            {PLATE, COPIE_OPUS, COPIE_OPUS_PDF},
        )
        epreuve.refresh_from_db()
        self.assertEqual(epreuve.concours, "X-ENS")
        self.assertEqual(epreuve.filiere, "MP")
        self.assertEqual(epreuve.matiere, "Maths A")
        self.assertEqual(epreuve.sujet_url, "https://banque.example/a")
        self.assertEqual(epreuve.chemin_sujet_md, SUJET_MD)
        self.assertEqual(epreuve.chemin_rapport_md, "")
        self.assertEqual(
            list(epreuve.cles_copies),
            sorted([PLATE, COPIE_OPUS, COPIE_OPUS_PDF]),
        )
        self.assertNotIn("copies/x-ens/mp/maths-a/2024/opus-voisin.md", epreuve.cles_copies)

    def test_retire_la_cle_absente(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            cles_copies=[COPIE_OPUS, COPIE_SONNET],
        )
        _commande({SUJET_PDF_A}, {COPIE_SONNET})
        epreuve.refresh_from_db()
        self.assertEqual(list(epreuve.cles_copies), [COPIE_SONNET])
        self.assertNotIn(COPIE_OPUS, epreuve.cles_copies)

    def test_garde_la_cle_plate_encore_listee(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            cles_copies=[PLATE],
            chemin_copie_md=PLATE,
        )
        _commande({SUJET_PDF_A}, {PLATE})
        epreuve.refresh_from_db()
        self.assertEqual(list(epreuve.cles_copies), [PLATE])
        self.assertEqual(epreuve.chemin_copie_md, PLATE)
        self.assertEqual(epreuve.chemin_sujet_md, "")

    def test_supprime_la_ligne_devenue_vide(self):
        manifeste = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            has_sujet=True,
            sujet_url="https://banque.example/2022",
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-a",
            annee=2024,
            slug=SLUG_MATHS_A,
            cles_copies=[COPIE_OPUS],
        )
        _commande({"annales/note.txt"}, {"copies/x-ens_mp_maths-a_2024.tex"})
        self.assertFalse(ExamContext.objects.filter(slug=SLUG_MATHS_A).exists())
        manifeste.refresh_from_db()
        self.assertEqual(manifeste.sujet_url, "https://banque.example/2022")
        self.assertTrue(manifeste.has_sujet)

    def test_pdf_seul_ne_cree_pas_de_markdown_et_reste(self):
        _commande({SUJET_PDF}, set())
        fiche = ExamContext.objects.get(slug="centrale-supelec_mp_maths-1_2026")
        avant = fiche.updated_at
        self.assertEqual(fiche.chemin_sujet_md, "")
        with CaptureQueriesContext(connection) as requetes:
            _commande({SUJET_PDF}, set())
        fiche.refresh_from_db()
        self.assertEqual(fiche.updated_at, avant)
        self.assertEqual(fiche.chemin_sujet_md, "")
        ecritures = [
            requete["sql"]
            for requete in requetes.captured_queries
            if requete["sql"].lstrip()[:6].upper() in {"INSERT", "UPDATE", "DELETE"}
        ]
        self.assertEqual(ecritures, [])

    def test_dry_run_n_ecrit_rien(self):
        sortie, _erreur = _commande({SUJET_PDF}, set(), dry_run=True)
        self.assertIn("centrale-supelec_mp_maths-1_2026", sortie)
        self.assertIn("Rien n'a été écrit", sortie)
        self.assertEqual(ExamContext.objects.count(), 0)

    def test_sans_ecart_aucune_ecriture(self):
        epreuve = ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-a",
            annee=2024,
            slug=SLUG_MATHS_A,
            has_sujet=True,
            chemin_sujet_md=SUJET_MD,
            cles_copies=[COPIE_OPUS],
        )
        avant = epreuve.updated_at
        with CaptureQueriesContext(connection) as requetes:
            sortie, _erreur = _commande({SUJET_MD}, {COPIE_OPUS})
        epreuve.refresh_from_db()
        self.assertEqual(epreuve.updated_at, avant)
        self.assertEqual(epreuve.chemin_sujet_md, SUJET_MD)
        self.assertIn("aucun écart", sortie)
        ecritures = [
            requete["sql"]
            for requete in requetes.captured_queries
            if requete["sql"].lstrip()[:6].upper() in {"INSERT", "UPDATE", "DELETE"}
        ]
        self.assertEqual(ecritures, [])

    def test_cree_la_filiere_composee_sans_toucher_le_reste(self):
        voisine = ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-a",
            annee=2024,
            slug=SLUG_MATHS_A,
            has_sujet=True,
            chemin_sujet_md=SUJET_MD,
            cles_copies=[COPIE_OPUS],
        )
        avant = voisine.updated_at
        with tempfile.TemporaryDirectory() as racine:
            dossier = Path(racine)
            chemin = dossier / CLE_CCINP_MD
            chemin.parent.mkdir(parents=True)
            chemin.write_text(PHRASE_CCINP, encoding="utf-8")
            (dossier / CLE_CCINP_PDF).write_bytes(b"%PDF-1.4")
            with override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine):
                cache.clear()
                _commande({SUJET_MD}, {COPIE_OPUS, CLE_CCINP_MD, CLE_CCINP_PDF})

                voisine.refresh_from_db()
                self.assertEqual(voisine.updated_at, avant)
                self.assertEqual(voisine.concours, "x-ens")
                self.assertEqual(voisine.filiere, "mp")
                self.assertEqual(voisine.chemin_sujet_md, SUJET_MD)
                self.assertEqual(list(voisine.cles_copies), [COPIE_OPUS])

                creee = ExamContext.objects.get(slug=SLUG_CCINP)
                creee.full_clean()
                self.assertEqual(creee.concours, "ccinp")
                self.assertEqual(creee.filiere, FILIERE_CCINP)
                self.assertEqual(creee.matiere, "francais-philosophie")
                self.assertEqual(creee.annee, 2026)
                self.assertEqual(list(creee.cles_copies), sorted([CLE_CCINP_MD, CLE_CCINP_PDF]))
                self.assertEqual(creee.chemin_copie_md, "")
                self.assertEqual(ExamContext.objects.count(), 2)
                self.assertEqual(chemin.read_text(encoding="utf-8"), PHRASE_CCINP)
                self.assertEqual((dossier / CLE_CCINP_PDF).read_bytes(), b"%PDF-1.4")

                cache.clear()
                detail = ClientFront().get(f"/api/catalog/epreuves/{SLUG_CCINP}/")
                self.assertEqual(detail.status_code, 200, detail.content)
                corps = detail.json()
                self.assertEqual(len(corps["copies_commentees"]), 1)
                self.assertEqual(corps["copies_commentees"][0]["variante"], "claude-code")
                self.assertEqual(corps["copies_commentees"][0]["markdown"], PHRASE_CCINP)
                self.assertEqual(corps["copies_commentees"][0]["cle_md"], CLE_CCINP_MD)
                self.assertEqual(corps["copies_commentees"][0]["cle_pdf"], CLE_CCINP_PDF)
                self.assertTrue(corps["has_copie_markdown"])
                self.assertTrue(corps["has_copie_pdf"])

                avant_creee = creee.updated_at
                with CaptureQueriesContext(connection) as requetes:
                    sortie, _erreur = _commande(
                        {SUJET_MD}, {COPIE_OPUS, CLE_CCINP_MD, CLE_CCINP_PDF}
                    )
                creee.refresh_from_db()
                voisine.refresh_from_db()
                self.assertEqual(creee.updated_at, avant_creee)
                self.assertEqual(voisine.updated_at, avant)
                self.assertIn("aucun écart", sortie)
                ecritures = [
                    requete["sql"]
                    for requete in requetes.captured_queries
                    if requete["sql"].lstrip()[:6].upper() in {"INSERT", "UPDATE", "DELETE"}
                ]
                self.assertEqual(ecritures, [])

    def test_ecriture_en_echec_annule_le_passage(self):
        appels = {"n": 0}
        original = ExamContext.save

        def save(fiche, *args, **kwargs):
            appels["n"] += 1
            if appels["n"] > 1:
                raise RuntimeError("écriture interrompue")
            return original(fiche, *args, **kwargs)

        annales = {
            SUJET_PDF,
            "annales/x-ens/mp/physique/2024/sujet.pdf",
        }
        with patch.object(ExamContext, "save", save), self.assertRaises(RuntimeError):
            _commande(annales, set())
        self.assertEqual(ExamContext.objects.count(), 0)


class SyncPeriodiqueTests(TestCase):
    def test_intervalle_et_pas_de_fil_hors_gunicorn(self):
        self.assertEqual(INTERVALLE_SECONDES, 15 * 60)
        self.assertFalse(est_processus_web())
        self.assertFalse(_prendre_verrou())

    def test_verrou_libre_lance_la_commande_puis_le_relache(self):
        with (
            patch("catalog.sync_periodique._prendre_verrou", return_value=True),
            patch("catalog.sync_periodique._relacher_verrou") as relacher,
            patch("catalog.sync_periodique.call_command") as commande,
        ):
            passer_une_fois()
        commande.assert_called_once_with("sync_catalog_from_r2")
        relacher.assert_called_once()

    def test_verrou_tenu_ne_lance_pas(self):
        with (
            patch("catalog.sync_periodique._prendre_verrou", return_value=False),
            patch("catalog.sync_periodique._relacher_verrou") as relacher,
            patch("catalog.sync_periodique.call_command") as commande,
        ):
            passer_une_fois()
        commande.assert_not_called()
        relacher.assert_not_called()

    def test_echec_de_commande_relache_le_verrou(self):
        with (
            patch("catalog.sync_periodique._prendre_verrou", return_value=True),
            patch("catalog.sync_periodique._relacher_verrou") as relacher,
            patch("catalog.sync_periodique.call_command", side_effect=RuntimeError("panne")),
        ):
            passer_une_fois()
        relacher.assert_called_once()
