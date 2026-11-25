"""Alignement du catalogue sur R2 : découpage, gardes, écritures, cron."""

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
from catalog.filieres import LIBELLES, decouper_liste
from catalog.management.commands.sync_catalog_from_r2 import Command
from catalog.models import ExamContext, GeneratedCopy
from catalog.sync_r2 import (
    Deplacement,
    ListeInutilisable,
    analyser_commune,
    appliquer_deplacements,
    decouper,
    lire_objets,
)

CHARGEMENT = "catalog.management.commands.sync_catalog_from_r2.charger_metadonnees"
DEPLACER = "catalog.management.commands.sync_catalog_from_r2.appliquer_deplacements"
CLIENT = "catalog.document_store.client_s3"
R2_FACTICE = {
    "R2_BUCKET": "seau",
    "R2_ENDPOINT_URL": "https://exemple.r2.cloudflarestorage.com",
    "R2_ACCESS_KEY_ID": "cle",
    "R2_SECRET_ACCESS_KEY": "secret",
}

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
SIGLES_CCINP = ("mp", "mpi", "pc", "psi", "tpc", "tsi")
CANON_CCINP_MD = "copies/ccinp/mp/francais-philosophie/2026/claude-code.md"
CANON_CCINP_PDF = "copies/ccinp/mp/francais-philosophie/2026/claude-code.pdf"
CANON_CCINP_SUJET = "annales/ccinp/mp/francais-philosophie/2026/sujet.pdf"
CLE_CCINP_SUJET = f"annales/ccinp/{FILIERE_CCINP}/francais-philosophie/2026/sujet.pdf"


def _slug_ccinp(sigle: str) -> str:
    return f"ccinp_{sigle}_francais-philosophie_2026"


def _inventaire(*listes) -> dict[str, tuple[str, str]]:
    return {cle: ("", "") for liste in listes for cle in liste}


def _commande(annales, copies, *, dry_run: bool = False) -> tuple[str, str]:
    sortie, erreur = StringIO(), StringIO()
    with (
        override_settings(**R2_FACTICE),
        patch(CLIENT, return_value=MagicMock()),
        patch(CHARGEMENT, return_value=_inventaire(annales, copies)),
        patch(DEPLACER) as deplacer,
    ):
        arguments = ["--dry-run"] if dry_run else []
        Command(stdout=sortie, stderr=erreur).handle(*arguments, dry_run=dry_run)
        _commande.deplacer = deplacer
    return sortie.getvalue(), erreur.getvalue()


def _ecritures(requetes) -> list[str]:
    return [
        requete["sql"]
        for requete in requetes.captured_queries
        if requete["sql"].lstrip()[:6].upper() in {"INSERT", "UPDATE", "DELETE"}
    ]


def _ecritures_du_plan(requetes) -> list[str]:
    """Écritures hors alignement de ``presence``, qui suit l'inventaire d'après déplacement."""
    return [sql for sql in _ecritures(requetes) if '"presence"' not in sql.split("WHERE")[0]]


def _refuser(effet) -> str:
    erreur = StringIO()
    with (
        override_settings(**R2_FACTICE),
        patch(CLIENT, return_value=MagicMock()),
        patch(CHARGEMENT, side_effect=effet),
    ):
        Command(stdout=StringIO(), stderr=erreur).handle(dry_run=False)
    return erreur.getvalue()


class DecoupageTests(TestCase):
    def test_decoupe_les_deux_formes(self):
        annale = decouper("annales/x-ens/mp/maths-a/2024/rapport.pdf")
        self.assertIsNotNone(annale)
        assert annale is not None
        self.assertEqual(annale.slug, "x-ens_mp_maths-a_2024")
        self.assertEqual((annale.nom, annale.ext), ("rapport", "pdf"))
        self.assertEqual(annale.filiere, "mp")

        # Une liste n'est pas une identité de catalogue : le fichier ira sous mp.
        liste = "copies/centrale-supelec/mp-mpi/maths-1/2026/claude-code.md"
        self.assertIsNone(decouper(liste))
        info = analyser_commune(liste)
        self.assertIsNotNone(info)
        assert info is not None
        parse, sigles = info
        self.assertEqual(parse.filiere, "mp-mpi")
        self.assertEqual(sigles, ("mp", "mpi"))
        self.assertEqual(parse.concours, "centrale-supelec")
        self.assertEqual(parse.matiere, "maths-1")
        self.assertEqual(parse.nom, "claude-code")

    def test_une_liste_n_est_pas_une_filiere_une_chaine_inconnue_reste_une(self):
        plafond = ExamContext._meta.get_field("filiere").max_length
        self.assertEqual(len(FILIERE_CCINP), 21)
        self.assertLessEqual(len(FILIERE_CCINP), plafond)
        self.assertIsNone(decouper(CLE_CCINP_MD))
        self.assertIsNone(decouper(CLE_CCINP_PDF))
        info = analyser_commune(CLE_CCINP_MD)
        self.assertIsNotNone(info)
        assert info is not None
        parse, sigles = info
        self.assertEqual(parse.filiere, FILIERE_CCINP)
        self.assertEqual(sigles, SIGLES_CCINP)
        self.assertEqual(parse.concours, "ccinp")
        self.assertEqual(parse.matiere, "francais-philosophie")
        self.assertEqual(parse.annee, 2026)
        self.assertEqual((parse.nom, parse.ext), ("claude-code", "md"))
        self.assertIsNone(decouper_liste("mp-info"))
        inconnu = decouper("copies/ccinp/mp-info/francais-philosophie/2026/claude-code.md")
        self.assertIsNotNone(inconnu)
        assert inconnu is not None
        self.assertEqual(inconnu.filiere, "mp-info")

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
        officiel = decouper("annales/ens-psl/lettres/parole-en-democratie/2019/sujet.pdf")
        self.assertIsNotNone(officiel)
        self.assertEqual(officiel.matiere, "parole-en-democratie")

    def test_pagination_coupee_ou_en_erreur(self):
        client = MagicMock()
        client.list_objects_v2.return_value = {
            "IsTruncated": True,
            "Contents": [{"Key": SUJET_PDF}],
        }
        with self.assertRaises(ListeInutilisable):
            set(lire_objets(client, "seau", "annales"))

        client.list_objects_v2.side_effect = RuntimeError("réseau")
        with self.assertRaises(ListeInutilisable):
            set(lire_objets(client, "seau", "copies"))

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
        self.assertEqual(set(lire_objets(client, "seau", "annales")), {SUJET_PDF, SUJET_MD})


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
        # Libellés du registre pour cette épreuve-là (Maths 1 MP-MPI), pas ceux de la voisine.
        self.assertEqual(creee.concours, "Centrale-Supélec")
        self.assertEqual(creee.filiere, "MP")
        self.assertEqual(creee.matiere, "Maths 1")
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

    def test_hors_registre_garde_les_segments_de_cle(self):
        # Le concours prend sa casse canonique (comme `x-ens` → X-ENS), le reste non.
        _commande({"annales/centrale-supelec/mp/maths-9/2026/sujet.pdf"}, set())
        creee = ExamContext.objects.get(slug="centrale-supelec_mp_maths-9_2026")
        self.assertEqual(
            (creee.concours, creee.filiere, creee.matiere), ("Centrale-Supélec", "mp", "maths-9")
        )

    def test_libelles_en_slug_corriges_sans_toucher_au_saisi(self):
        """Prod 2026-11 : fiches par filière créées avec les segments de clé R2."""
        en_slug = ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="informatique-b",
            annee=2026,
            slug="x-ens_pc_informatique-b_2026",
            has_sujet=True,
        )
        saisie = ExamContext.objects.create(
            concours="CentraleSupélec",
            filiere="MP",
            matiere="maths-1",
            annee=2026,
            slug="centrale-supelec_mp_maths-1_2026",
            has_sujet=True,
        )
        hors_registre = ExamContext.objects.create(
            concours="mines-ponts",
            filiere="mpi",
            matiere="informatique-commune",
            annee=2026,
            slug="mines-ponts_mpi_informatique-commune_2026",
            has_sujet=True,
        )
        annales = {
            "annales/x-ens/pc/informatique-b/2026/sujet.pdf",
            "annales/centrale-supelec/mp/maths-1/2026/sujet.pdf",
            "annales/mines-ponts/mpi/informatique-commune/2026/sujet.pdf",
        }
        sortie, _ = _commande(annales, set(), dry_run=True)
        self.assertIn("libellés « X-ENS / PC / Informatique B »", sortie)
        en_slug.refresh_from_db()
        self.assertEqual(en_slug.matiere, "informatique-b")  # dry-run : rien d'écrit

        _commande(annales, set())
        for fiche in (en_slug, saisie, hors_registre):
            fiche.refresh_from_db()
        self.assertEqual(
            (en_slug.concours, en_slug.filiere, en_slug.matiere), ("X-ENS", "PC", "Informatique B")
        )
        self.assertEqual(en_slug.slug, "x-ens_pc_informatique-b_2026")
        # Libellé saisi à la main conservé ; seul le champ resté en slug change.
        self.assertEqual((saisie.concours, saisie.matiere), ("CentraleSupélec", "Maths 1"))
        # Hors registre (l'informatique commune Mines-Ponts ne couvre pas la MPI) : inchangé.
        self.assertEqual(hors_registre.matiere, "informatique-commune")

        # Second passage : aligné, aucune écriture.
        sortie, _ = _commande(annales, set(), dry_run=True)
        self.assertNotIn("libellés", sortie)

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

    def test_nettoie_la_fiche_du_registre_devenue_vide(self):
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
        self.assertEqual(ExamContext.objects.get(slug=SLUG_MATHS_A).cles_copies, [])
        manifeste.refresh_from_db()
        self.assertEqual(manifeste.sujet_url, "https://banque.example/2022")
        self.assertTrue(manifeste.has_sujet)

    def test_segment_du_manifeste_conserve_sa_fiche(self):
        ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-a",
            annee=2019,
            slug="x-ens_mp_maths-a_2019",
        )
        self.assertEqual(
            ExamContext.objects.get(slug="x-ens_mp_maths-a_2019").concours,
            "X-ENS",
        )
        _commande({"annales/note.txt"}, set())
        self.assertTrue(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2019").exists())

    def test_libelle_affiche_sans_fichier_reste(self):
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2018,
            slug="x-ens_mp_maths-a_2018",
        )
        _commande({"annales/note.txt"}, set())
        self.assertTrue(ExamContext.objects.filter(slug="x-ens_mp_maths-a_2018").exists())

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
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            has_sujet=True,
            chemin_sujet_md=SUJET_MD,
            cles_copies=[COPIE_OPUS],
        )
        # Premier passage : seule la colonne presence s'aligne (sans toucher updated_at).
        _commande({SUJET_MD}, {COPIE_OPUS})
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

    def test_epreuve_commune_une_cle_une_ligne_par_filiere(self):
        voisine = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=SLUG_MATHS_A,
            has_sujet=True,
            chemin_sujet_md=SUJET_MD,
            cles_copies=[COPIE_OPUS],
        )
        avant = voisine.updated_at
        cles = sorted([CANON_CCINP_MD, CANON_CCINP_PDF])
        with tempfile.TemporaryDirectory() as racine:
            dossier = Path(racine)
            chemin = dossier / CANON_CCINP_MD
            chemin.parent.mkdir(parents=True)
            chemin.write_text(PHRASE_CCINP, encoding="utf-8")
            (dossier / CANON_CCINP_PDF).write_bytes(b"%PDF-1.4")
            with override_settings(DOCUMENT_STORAGE="local", BELLECOPIE_DOCUMENTS_DIR=racine):
                cache.clear()
                sortie, _erreur = _commande({SUJET_MD}, {COPIE_OPUS, CLE_CCINP_MD, CLE_CCINP_PDF})
                self.assertIn(f"déplacer {CLE_CCINP_MD} vers {CANON_CCINP_MD}", sortie)
                self.assertIn(f"déplacer {CLE_CCINP_PDF} vers {CANON_CCINP_PDF}", sortie)
                deplaces = _commande.deplacer.call_args[0][2]
                self.assertEqual(
                    {(move.source, move.destination) for move in deplaces},
                    {(CLE_CCINP_MD, CANON_CCINP_MD), (CLE_CCINP_PDF, CANON_CCINP_PDF)},
                )
                self.assertEqual(len(deplaces), 2)
                # Copies avant la base, suppressions des sources après.
                self.assertEqual(
                    [
                        appel.kwargs.get("supprimer_sources", True)
                        for appel in _commande.deplacer.call_args_list
                    ],
                    [False, True],
                )

                voisine.refresh_from_db()
                self.assertEqual(voisine.updated_at, avant)
                self.assertEqual(voisine.slug, SLUG_MATHS_A)
                self.assertEqual(voisine.concours, "X-ENS")
                self.assertEqual(voisine.filiere, "MP")
                self.assertEqual(voisine.chemin_sujet_md, SUJET_MD)
                self.assertEqual(list(voisine.cles_copies), [COPIE_OPUS])
                self.assertEqual(voisine.filieres_liees, [])

                self.assertFalse(ExamContext.objects.filter(slug=SLUG_CCINP).exists())
                self.assertFalse(ExamContext.objects.filter(filiere=FILIERE_CCINP).exists())
                lignes = list(
                    ExamContext.objects.filter(slug__in=[_slug_ccinp(s) for s in SIGLES_CCINP])
                )
                self.assertEqual(len(lignes), len(SIGLES_CCINP))
                self.assertEqual(
                    {ligne.filiere for ligne in lignes}, {LIBELLES[s] for s in SIGLES_CCINP}
                )
                self.assertEqual({ligne.matiere for ligne in lignes}, {"Français-philosophie"})
                self.assertEqual(
                    {ligne.slug for ligne in lignes},
                    {_slug_ccinp(s) for s in SIGLES_CCINP},
                )
                for ligne in lignes:
                    ligne.full_clean()
                    self.assertIsNone(decouper_liste(ligne.filiere))
                    self.assertEqual(list(ligne.cles_copies), cles)
                    self.assertEqual(ligne.filieres_liees, list(SIGLES_CCINP))
                    self.assertEqual(ligne.cles_annales, [])
                    self.assertEqual(ligne.chemin_copie_md, "")
                self.assertEqual(ExamContext.objects.count(), 1 + len(SIGLES_CCINP))

                cache.clear()
                detail = ClientFront().get(f"/api/catalog/epreuves/{SLUG_CCINP}/")
                self.assertEqual(detail.status_code, 200, detail.content)
                corps = detail.json()
                self.assertEqual(corps["slug"], _slug_ccinp("mp"))
                self.assertEqual(corps["filiere"], "MP")
                self.assertNotIn("markdown", corps["copies_commentees"][0])
                self.assertNotIn(PHRASE_CCINP, detail.content.decode())
                self.assertEqual(corps["copies_commentees"][0]["cle_md"], CANON_CCINP_MD)
                document = ClientFront().get(f"/api/catalog/documents/{CANON_CCINP_MD}")
                self.assertEqual(document.status_code, 200)
                self.assertEqual(document.content.decode(), PHRASE_CCINP)
                self.assertEqual(corps["copies_commentees"][0]["cle_pdf"], CANON_CCINP_PDF)
                mpi = ClientFront().get(f"/api/catalog/epreuves/{_slug_ccinp('mpi')}/")
                self.assertEqual(mpi.status_code, 200)
                self.assertEqual(mpi.json()["copies_commentees"][0]["cle_md"], CANON_CCINP_MD)

                fiches = ClientFront().get("/api/catalog/instantane/").json()["fiches"]
                slugs = [fiche["slug"] for fiche in fiches]
                self.assertIn(_slug_ccinp("mp"), slugs)
                self.assertIn(SLUG_MATHS_A, slugs)
                self.assertNotIn(SLUG_CCINP, slugs)
                self.assertTrue(all(decouper_liste(fiche["filiere"]) is None for fiche in fiches))

                canon = ExamContext.objects.get(slug=_slug_ccinp("mp"))
                avant_canon = canon.updated_at
                with CaptureQueriesContext(connection) as requetes:
                    suite, _erreur = _commande(
                        {SUJET_MD}, {COPIE_OPUS, CANON_CCINP_MD, CANON_CCINP_PDF}
                    )
                canon.refresh_from_db()
                voisine.refresh_from_db()
                self.assertEqual(canon.updated_at, avant_canon)
                self.assertEqual(voisine.updated_at, avant)
                self.assertEqual(voisine.slug, SLUG_MATHS_A)
                self.assertIn("aucun écart", suite)
                self.assertFalse(_commande.deplacer.called)
                self.assertEqual(_ecritures_du_plan(requetes), [])
                self.assertEqual(ExamContext.objects.count(), 1 + len(SIGLES_CCINP))

    def test_annale_commune_reste_un_seul_objet(self):
        sortie, _erreur = _commande({CLE_CCINP_SUJET}, set(), dry_run=True)
        self.assertIn(f"déplacer {CLE_CCINP_SUJET} vers {CANON_CCINP_SUJET}", sortie)
        self.assertIn(f"créer {_slug_ccinp('mp')}", sortie)
        self.assertIn(f"créer {_slug_ccinp('tsi')}", sortie)
        self.assertIn("Rien n'a été écrit", sortie)
        self.assertFalse(_commande.deplacer.called)
        self.assertEqual(ExamContext.objects.count(), 0)

        _commande({CLE_CCINP_SUJET}, set())
        deplaces = _commande.deplacer.call_args[0][2]
        self.assertEqual(deplaces, (Deplacement(CLE_CCINP_SUJET, CANON_CCINP_SUJET),))
        lignes = list(ExamContext.objects.all())
        self.assertEqual(len(lignes), len(SIGLES_CCINP))
        for ligne in lignes:
            self.assertEqual(list(ligne.cles_annales), [CANON_CCINP_SUJET])
            self.assertEqual(list(ligne.cles_copies), [])
            self.assertIsNone(decouper_liste(ligne.filiere))
            self.assertNotIn(FILIERE_CCINP, ligne.slug)
        self.assertFalse(ExamContext.objects.filter(filiere=FILIERE_CCINP).exists())

        with CaptureQueriesContext(connection) as requetes:
            suite, _erreur = _commande({CANON_CCINP_SUJET}, set())
        self.assertIn("aucun écart", suite)
        self.assertFalse(_commande.deplacer.called)
        self.assertEqual(_ecritures_du_plan(requetes), [])
        self.assertEqual(ExamContext.objects.count(), len(SIGLES_CCINP))

    def test_cle_plate_partagee_sans_deplacement(self):
        filiere = "mp-pc-psi"
        slug_liste = f"x-ens_{filiere}_informatique-b_2024"
        cle = f"annales/{slug_liste}/sujet.pdf"
        ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Informatique B",
            annee=2024,
            slug="x-ens_mp_informatique-b_2024",
        )
        ExamContext.objects.create(
            concours="X-ENS",
            filiere=filiere,
            matiere="Informatique B",
            annee=2024,
            slug=slug_liste,
            sujet_url="https://banque.example/info",
        )
        _commande({cle}, set())
        self.assertFalse(_commande.deplacer.called)
        self.assertFalse(ExamContext.objects.filter(slug=slug_liste).exists())
        self.assertFalse(ExamContext.objects.filter(filiere=filiere).exists())
        mp = ExamContext.objects.get(slug="x-ens_mp_informatique-b_2024")
        self.assertEqual(mp.filiere, "MP")
        self.assertEqual(mp.concours, "X-ENS")
        self.assertEqual(mp.matiere, "Informatique B")
        self.assertEqual(mp.sujet_url, "https://banque.example/info")
        self.assertEqual(list(mp.cles_annales), [cle])
        sigles = {"mp", "pc", "psi"}
        lignes = ExamContext.objects.filter(annee=2024)
        self.assertEqual(lignes.count(), 3)
        self.assertEqual({ligne.filiere.lower() for ligne in lignes}, sigles)
        for ligne in lignes:
            self.assertEqual(ligne.concours, "X-ENS")
            self.assertEqual(ligne.matiere, "Informatique B")
            self.assertEqual(list(ligne.cles_annales), [cle])
            self.assertEqual(ligne.filieres_liees, ["mp", "pc", "psi"])
        detail = ClientFront().get(f"/api/catalog/epreuves/{slug_liste}/")
        self.assertEqual(detail.status_code, 200, detail.content)
        self.assertEqual(detail.json()["slug"], "x-ens_mp_informatique-b_2024")
        self.assertEqual(
            detail.json()["cle_sujet_pdf"],
            "annales/x-ens/mp/informatique-b/2024/sujet.pdf",
        )

    def test_retire_la_ligne_liste_et_rattache_la_copie(self):
        source = ExamContext.objects.create(
            concours="ccinp",
            filiere=FILIERE_CCINP,
            matiere="francais-philosophie",
            annee=2026,
            slug=SLUG_CCINP,
            sujet_url="https://banque.example/ccinp",
        )
        GeneratedCopy.objects.create(
            epreuve=source,
            provider="opus",
            model="claude",
            contenu="texte de la copie",
            published=True,
        )
        _commande(set(), {CLE_CCINP_MD, CLE_CCINP_PDF})
        self.assertFalse(ExamContext.objects.filter(pk=source.pk).exists())
        self.assertFalse(ExamContext.objects.filter(filiere=FILIERE_CCINP).exists())
        cible = ExamContext.objects.get(slug=_slug_ccinp("mp"))
        self.assertEqual(cible.sujet_url, "https://banque.example/ccinp")
        self.assertEqual(list(cible.cles_copies), sorted([CANON_CCINP_MD, CANON_CCINP_PDF]))
        self.assertEqual(cible.copies.get().provider, "opus")
        self.assertEqual(GeneratedCopy.objects.count(), 1)
        for ligne in ExamContext.objects.exclude(pk=cible.pk):
            self.assertEqual(ligne.sujet_url, "https://banque.example/ccinp")
            self.assertEqual(ligne.copies.count(), 0)
        detail = ClientFront().get(f"/api/catalog/epreuves/{SLUG_CCINP}/")
        self.assertEqual(detail.json()["sujet_url"], "https://banque.example/ccinp")

    def test_rattache_copie_et_corriges_du_meme_fournisseur(self):
        """L'unicité est (épreuve, provider, nature) : un corrigé ne doit pas
        partir avec la fiche liste parce que la copie du même fournisseur est
        déjà rattachée."""
        source = ExamContext.objects.create(
            concours="ccinp",
            filiere=FILIERE_CCINP,
            matiere="francais-philosophie",
            annee=2026,
            slug=SLUG_CCINP,
            sujet_url="https://banque.example/ccinp",
        )
        for nature in ("copie", "corrige_brut", "corrige_guide"):
            GeneratedCopy.objects.create(
                epreuve=source,
                provider="claude-code",
                nature=nature,
                model="claude",
                contenu=f"texte {nature}",
                published=True,
            )
        _commande(set(), {CLE_CCINP_MD, CLE_CCINP_PDF})
        cible = ExamContext.objects.get(slug=_slug_ccinp("mp"))
        self.assertEqual(
            sorted(cible.copies.values_list("nature", flat=True)),
            ["copie", "corrige_brut", "corrige_guide"],
        )
        self.assertEqual(GeneratedCopy.objects.count(), 3)

    def test_ne_reecrit_pas_une_filiere_deja_simple(self):
        existante = ExamContext.objects.create(
            concours="ccinp",
            filiere="MP",
            matiere="francais-philosophie",
            annee=2026,
            slug=_slug_ccinp("mp"),
        )
        _commande(set(), {CLE_CCINP_MD})
        existante.refresh_from_db()
        self.assertEqual(existante.slug, _slug_ccinp("mp"))
        self.assertEqual(existante.filiere, "MP")
        # Les segments restés en slug prennent les libellés du registre.
        self.assertEqual(existante.concours, "CCINP")
        self.assertEqual(existante.matiere, "Français-philosophie")
        self.assertEqual(
            ExamContext.objects.filter(slug=_slug_ccinp("mp")).count(),
            1,
        )
        self.assertEqual(ExamContext.objects.count(), len(SIGLES_CCINP))

    def test_deplacement_copie_une_fois_puis_retire_la_source(self):
        from botocore.exceptions import ClientError

        absent = ClientError(
            {"Error": {"Code": "404"}, "ResponseMetadata": {"HTTPStatusCode": 404}},
            "HeadObject",
        )

        def tete(etat):
            def head(Bucket, Key):
                if Key not in etat:
                    raise absent
                return etat[Key]

            return head

        client = MagicMock()
        etat = {CLE_CCINP_MD: {"ETag": '"a"', "ContentLength": 12}}
        client.head_object.side_effect = tete(etat)
        appliquer_deplacements(client, "seau", (Deplacement(CLE_CCINP_MD, CANON_CCINP_MD),))
        client.copy_object.assert_called_once_with(
            Bucket="seau",
            Key=CANON_CCINP_MD,
            CopySource={"Bucket": "seau", "Key": CLE_CCINP_MD},
        )
        client.delete_object.assert_called_once_with(Bucket="seau", Key=CLE_CCINP_MD)

        client = MagicMock()
        etat = {
            CLE_CCINP_PDF: {"ETag": '"b"', "ContentLength": 4},
            CANON_CCINP_PDF: {"ETag": '"b"', "ContentLength": 4},
        }
        client.head_object.side_effect = tete(etat)
        appliquer_deplacements(client, "seau", (Deplacement(CLE_CCINP_PDF, CANON_CCINP_PDF),))
        client.copy_object.assert_not_called()
        client.delete_object.assert_called_once_with(Bucket="seau", Key=CLE_CCINP_PDF)

        client = MagicMock()
        etat = {
            CLE_CCINP_SUJET: {"ETag": '"a"', "ContentLength": 1},
            CANON_CCINP_SUJET: {"ETag": '"z"', "ContentLength": 9},
        }
        client.head_object.side_effect = tete(etat)
        appliquer_deplacements(client, "seau", (Deplacement(CLE_CCINP_SUJET, CANON_CCINP_SUJET),))
        client.copy_object.assert_not_called()
        client.delete_object.assert_not_called()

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


class SyncHorsWorkerTests(TestCase):
    def test_wsgi_ne_demarre_pas_de_fil(self):
        import threading

        texte = (Path(__file__).resolve().parents[1] / "config" / "wsgi.py").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("sync_periodique", texte)
        self.assertNotIn("Thread", texte)
        self.assertFalse(any(fil.name == "sync-catalogue-r2" for fil in threading.enumerate()))

    def test_render_sync_au_deploiement_sans_cron(self):
        texte = (Path(__file__).resolve().parents[3] / "render.yaml").read_text(encoding="utf-8")
        self.assertNotIn("type: cron", texte)
        self.assertNotIn("bellecopie-sync-r2", texte)
        self.assertIn(
            'preDeployCommand: "cd apps/api && python manage.py sync_catalog_from_r2"',
            texte,
        )
        self.assertIn("gunicorn -c config/gunicorn_conf.py", texte)
        self.assertNotIn("demarrer_sync_periodique", texte)


class AliasIdentiteTests(TestCase):
    """Voie 2 : copies sous x-ens mal préfixées → fiche canonique, 0 delete."""

    COPIE_MATHS_B = "copies/x-ens/mp/maths-b/2025/claude.md"
    COPIE_MATHS_B_COURS = "copies/x-ens/mp/maths-b/2025/claude-cours.md"
    ANNALE_MATHS_B = "annales/x/mp/maths-b/2025/sujet.pdf"
    ANNALE_MATHS_B_MD = "annales/x/mp/maths-b/2025/sujet.md"
    SLUG_CANON = "x_mp_maths-b_2025"
    SLUG_ANCIEN = "x-ens_mp_maths-b_2025"

    COPIE_MATHS_PC = "copies/x-ens/pc/maths/2025/claude.md"
    ANNALE_MATHS_PC = "annales/x-ens/pc/maths-pc/2025/sujet.pdf"
    SLUG_MATHS_PC = "x-ens_pc_maths-pc_2025"
    SLUG_MATHS_ANCIEN = "x-ens_pc_maths_2025"

    COPIE_PHYSA = "copies/x-ens/pc/physique-a/2025/claude.md"
    ANNALE_PHYSA = "annales/x/pc/physique-a/2025/sujet.pdf"
    SLUG_PHYSA = "x_pc_physique-a_2025"
    SLUG_PHYSA_ANCIEN = "x-ens_pc_physique-a_2025"

    def test_appliquer_alias_reecrit_l_identite_sans_toucher_la_cle(self):
        from catalog.sync_r2 import appliquer_alias_identite, decouper

        parse = decouper(self.COPIE_MATHS_B)
        assert parse is not None
        canon = appliquer_alias_identite(parse)
        self.assertEqual(canon.cle, self.COPIE_MATHS_B)
        self.assertEqual((canon.concours, canon.filiere, canon.matiere), ("x", "mp", "maths-b"))
        self.assertEqual(canon.slug, self.SLUG_CANON)

    def test_copies_x_ens_s_attachent_a_la_fiche_x_sans_recreer_l_ancienne(self):
        ExamContext.objects.create(
            concours="x",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug=self.SLUG_CANON,
            chemin_sujet_md=self.ANNALE_MATHS_B_MD,
        )
        ancien = ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug=self.SLUG_ANCIEN,
            cles_copies=[self.COPIE_MATHS_B, self.COPIE_MATHS_B_COURS],
        )
        _commande(
            {self.ANNALE_MATHS_B, self.ANNALE_MATHS_B_MD},
            {self.COPIE_MATHS_B, self.COPIE_MATHS_B_COURS},
        )
        self.assertEqual(ExamContext.objects.filter(slug=self.SLUG_ANCIEN).count(), 1)
        canon = ExamContext.objects.get(slug=self.SLUG_CANON)
        self.assertEqual(
            sorted(canon.cles_copies),
            sorted([self.COPIE_MATHS_B, self.COPIE_MATHS_B_COURS]),
        )
        ancien.refresh_from_db()
        self.assertEqual(ancien.cles_copies, [])
        self.assertEqual(ancien.chemin_sujet_md, "")

    def test_ne_supprime_pas_l_ancienne_fiche_alias(self):
        ExamContext.objects.create(
            concours="x",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug=self.SLUG_CANON,
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="mp",
            matiere="maths-b",
            annee=2025,
            slug=self.SLUG_ANCIEN,
            cles_copies=[self.COPIE_MATHS_B],
        )
        _commande({self.ANNALE_MATHS_B}, {self.COPIE_MATHS_B})
        self.assertTrue(ExamContext.objects.filter(slug=self.SLUG_ANCIEN).exists())
        self.assertTrue(ExamContext.objects.filter(slug=self.SLUG_CANON).exists())

    def test_les_trois_alias_maths_pc_et_physique_a(self):
        ExamContext.objects.create(
            concours="x-ens", filiere="pc", matiere="maths-pc", annee=2025, slug=self.SLUG_MATHS_PC
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="maths",
            annee=2025,
            slug=self.SLUG_MATHS_ANCIEN,
            cles_copies=[self.COPIE_MATHS_PC],
        )
        ExamContext.objects.create(
            concours="x", filiere="pc", matiere="physique-a", annee=2025, slug=self.SLUG_PHYSA
        )
        ExamContext.objects.create(
            concours="x-ens",
            filiere="pc",
            matiere="physique-a",
            annee=2025,
            slug=self.SLUG_PHYSA_ANCIEN,
            cles_copies=[self.COPIE_PHYSA],
        )
        _commande(
            {self.ANNALE_MATHS_PC, self.ANNALE_PHYSA},
            {self.COPIE_MATHS_PC, self.COPIE_PHYSA},
        )
        self.assertEqual(
            sorted(ExamContext.objects.get(slug=self.SLUG_MATHS_PC).cles_copies),
            [self.COPIE_MATHS_PC],
        )
        self.assertEqual(
            sorted(ExamContext.objects.get(slug=self.SLUG_PHYSA).cles_copies),
            [self.COPIE_PHYSA],
        )
        self.assertEqual(ExamContext.objects.get(slug=self.SLUG_MATHS_ANCIEN).cles_copies, [])
        self.assertEqual(ExamContext.objects.get(slug=self.SLUG_PHYSA_ANCIEN).cles_copies, [])
        self.assertTrue(ExamContext.objects.filter(slug=self.SLUG_MATHS_ANCIEN).exists())
        self.assertTrue(ExamContext.objects.filter(slug=self.SLUG_PHYSA_ANCIEN).exists())


class _ListeR2:
    def __init__(self, objets: dict[str, tuple[str, str]]):
        self.objets = objets

    def list_objects_v2(self, **kwargs):
        prefixe = kwargs["Prefix"]
        return {
            "IsTruncated": False,
            "Contents": [
                {"Key": cle, "ETag": f'"{etag}"', "LastModified": modifie}
                for cle, (etag, modifie) in sorted(self.objets.items())
                if cle.startswith(prefixe)
            ],
        }


class SyncIncrementaleTests(TestCase):
    REGLAGES = {
        "R2_BUCKET": "seau",
        "R2_ENDPOINT_URL": "https://exemple.r2.cloudflarestorage.com",
        "R2_ACCESS_KEY_ID": "cle",
        "R2_SECRET_ACCESS_KEY": "secret",
    }
    CLE = "annales/x-ens/mp/maths-a/2024/sujet.md"

    def _lancer(self, client) -> tuple[str, str]:
        sortie, erreur = StringIO(), StringIO()
        with (
            override_settings(**self.REGLAGES),
            patch(CLIENT, return_value=client),
        ):
            Command(stdout=sortie, stderr=erreur).handle(dry_run=False)
        return sortie.getvalue(), erreur.getvalue()

    def _epreuve(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug="x-ens_mp_maths-a_2024",
            chemin_sujet_md=self.CLE,
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            contenu="c",
            nature="corrige_brut",
            meta={
                "epreuve": {
                    "concours": "X-ENS",
                    "filiere": "MP",
                    "matiere": "Maths A",
                    "annee": 2024,
                }
            },
        )
        return epreuve

    def test_second_passage_necrit_rien(self):
        self._epreuve()
        client = _ListeR2({self.CLE: ("e1", "2026-01-01T00:00:00")})
        self._lancer(client)
        epreuve = ExamContext.objects.get(slug="x-ens_mp_maths-a_2024")
        self.assertTrue(epreuve.presence["sujet_md"])
        self.assertFalse(epreuve.presence["sujet_pdf"])
        avant = epreuve.updated_at
        with (
            CaptureQueriesContext(connection) as ctx,
            patch.object(ExamContext.objects, "all", side_effect=AssertionError("all")),
        ):
            sortie, erreur = self._lancer(client)
        self.assertEqual(erreur, "")
        self.assertEqual(_ecritures(ctx), [])
        self.assertIn("corrigé absent de R2", sortie)
        self.assertIn("[corrige_brut]", sortie)
        epreuve.refresh_from_db()
        self.assertEqual(epreuve.updated_at, avant)
