"""Instantané JSON du catalogue : contrat v1, ordre, drapeaux, une requête."""

from __future__ import annotations

from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import patch

from django.test import Client, SimpleTestCase, TestCase

from bellecopie.provenance import relecture_par_autre_ia
from catalog.client_front import AvecFront
from catalog.filieres import libelle_filiere
from catalog.instantane import construire_instantane, fiche_instantane
from catalog.matieres import libelle_matiere
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

_CLES_FICHE = {
    "slug",
    "concours",
    "filiere",
    "filiere_libelle",
    "matiere",
    "matiere_libelle",
    "disciplines",
    "annee",
    "ajoute_le",
    "sujet",
    "apercu_sujet",
    "apercu_corrige",
    "rapport",
    "corrige_brut",
    "corrige_guide",
    "corrige_relu",
    "copie_ia",
}

_AUTEUR = {"phase": "redaction", "modele": "gpt-6.2-astra", "session": "redaction-maths"}
_RELECTEUR = {"phase": "relecture_corrige", "modele": "GPT-6.2 Sol"}


def _ligne(**champs):
    """Fiche annotée minimale, sans base (même attributs que ``queryset_instantane``)."""
    valeurs = {
        "slug": "ccinp_mp_chimie-a_2025",
        "concours": "ccinp",
        "filiere": "mp",
        "matiere": "chimie-a",
        "annee": 2025,
        "created_at": datetime(2026, 11, 21, 10, 30, tzinfo=UTC),
        "has_sujet": False,
        "has_rapport": False,
        "sujet_url": "",
        "rapport_url": "",
        "cles_copies": [],
        "cles_annales": [],
        "presence": {},
        "has_corrige_brut_annote": False,
        "has_corrige_guide_annote": False,
        "metas_corriges": [],
        "nb_copies_annote": 0,
    }
    valeurs.update(champs)
    return SimpleNamespace(**valeurs)


class FicheInstantaneTests(SimpleTestCase):
    def setUp(self):
        sans_registre = patch("catalog.fiches.urls_epreuve", return_value=(None, None))
        sans_registre.start()
        self.addCleanup(sans_registre.stop)

    def test_identite_et_libelles(self):
        fiche = fiche_instantane(_ligne())
        self.assertEqual(set(fiche), _CLES_FICHE)
        self.assertEqual(fiche["concours"], "CCINP")
        self.assertEqual((fiche["filiere"], fiche["filiere_libelle"]), ("mp", "MP"))
        self.assertEqual((fiche["matiere"], fiche["matiere_libelle"]), ("chimie-a", "Chimie A"))
        self.assertEqual(fiche["annee"], 2025)
        self.assertEqual(fiche["ajoute_le"], "2026-11-21T10:30:00+00:00")
        self.assertFalse(any(fiche[c] for c in ("sujet", "rapport", "corrige_brut", "copie_ia")))

    def test_ajoute_le_suit_le_premier_corrige_publie(self):
        fiche = fiche_instantane(_ligne(premier_corrige=datetime(2026, 12, 12, 8, 0, tzinfo=UTC)))
        self.assertEqual(fiche["ajoute_le"], "2026-12-12T08:00:00+00:00")

    def test_sujet_et_rapport_suivent_le_filtre_documents(self):
        self.assertTrue(fiche_instantane(_ligne(has_sujet=True))["sujet"])
        self.assertTrue(fiche_instantane(_ligne(rapport_url="https://ex.org/r.pdf"))["rapport"])
        hebergee = fiche_instantane(_ligne(presence={"sujet_pdf": True, "rapport_md": True}))
        self.assertTrue(hebergee["sujet"] and hebergee["rapport"])

    def test_url_du_registre(self):
        with patch("catalog.fiches.urls_epreuve", return_value=("https://ex.org/s.pdf", None)):
            fiche = fiche_instantane(_ligne())
        self.assertEqual((fiche["sujet"], fiche["rapport"]), (True, False))

    def test_corriges_et_copie(self):
        fiche = fiche_instantane(_ligne(has_corrige_guide_annote=True))
        self.assertFalse(fiche["corrige_brut"])
        self.assertTrue(fiche["corrige_guide"])
        self.assertFalse(fiche["corrige_relu"])
        self.assertTrue(fiche_instantane(_ligne(nb_copies_annote=2))["copie_ia"])
        variante = _ligne(cles_copies=["copies/ccinp/mp/chimie-a/2025/opus.md"])
        self.assertTrue(fiche_instantane(variante)["copie_ia"])

    def test_presence_nulle_relit_l_inventaire(self):
        ligne = _ligne(presence=None)
        self.assertFalse(fiche_instantane(ligne)["sujet"])
        cles = frozenset({"annales/ccinp_mp_chimie-a_2025/sujet.pdf"})
        self.assertTrue(fiche_instantane(ligne, cles)["sujet"])

    def test_apercu_sujet_independant_du_pdf_heberge(self):
        self.assertFalse(fiche_instantane(_ligne(has_sujet=True))["apercu_sujet"])
        self.assertTrue(fiche_instantane(_ligne(presence={"apercu_sujet": True}))["apercu_sujet"])
        cles = frozenset({"apercus/sujets/ccinp_mp_chimie-a_2025.webp"})
        self.assertTrue(fiche_instantane(_ligne(presence=None), cles)["apercu_sujet"])

    def test_apercu_corrige_independant_de_la_vignette_sujet(self):
        cles = frozenset({"apercus/corriges/ccinp_mp_chimie-a_2025.webp"})
        fiche = fiche_instantane(_ligne(presence=None), cles)
        self.assertTrue(fiche["apercu_corrige"])
        self.assertFalse(fiche["apercu_sujet"])
        ancienne = fiche_instantane(_ligne(presence={"apercu_sujet": True}))
        self.assertFalse(ancienne["apercu_corrige"])

    def test_ordre_et_horodatage(self):
        lignes = [
            _ligne(slug="b", concours="X-ENS", annee=2024),
            _ligne(slug="c", concours="CCINP", matiere="maths", annee=2024),
            _ligne(slug="a", concours="CCINP", annee=2024),
            _ligne(slug="d", concours="CCINP", annee=2026),
        ]
        corps = construire_instantane(lignes, datetime(2026, 11, 21, 10, 30, tzinfo=UTC))
        self.assertEqual(corps["version"], 1)
        self.assertEqual(corps["genere_le"], "2026-11-21T10:30:00Z")
        self.assertEqual([f["slug"] for f in corps["fiches"]], ["d", "a", "c", "b"])


class RelectureCorrigeTests(SimpleTestCase):
    def test_autre_modele_ou_autre_session_identifiee(self):
        self.assertTrue(relecture_par_autre_ia([_AUTEUR, _RELECTEUR]))
        self.assertTrue(
            relecture_par_autre_ia(
                [_AUTEUR, {**_AUTEUR, "phase": "revision", "session": "relecture-maths"}]
            )
        )

    def test_l_orthographe_du_modele_ne_suffit_pas(self):
        self.assertFalse(
            relecture_par_autre_ia([_AUTEUR, {**_RELECTEUR, "modele": "GPT-6.2 Astra"}])
        )

    def test_relecteur_deja_auteur(self):
        self.assertFalse(
            relecture_par_autre_ia([_AUTEUR, {**_RELECTEUR, "phase": "redaction"}, _RELECTEUR])
        )

    def test_une_retouche_ou_un_autocontrole_ne_suffit_pas(self):
        for phase in ("retouches", "autocontrole", "verification_gel"):
            with self.subTest(phase=phase):
                self.assertFalse(relecture_par_autre_ia([_AUTEUR, {**_RELECTEUR, "phase": phase}]))

    def test_identite_indeterminee_ou_journal_incomplet(self):
        for journal in (
            None,
            {"contributions": []},
            [_RELECTEUR],
            [_AUTEUR, None, {"phase": "relecture"}],
            [{"phase": "redaction", "famille_modele": "GPT-6"}, _RELECTEUR],
        ):
            with self.subTest(journal=journal):
                self.assertFalse(relecture_par_autre_ia(journal))


class LibellesTests(SimpleTestCase):
    def test_filiere(self):
        self.assertEqual(libelle_filiere("mp-mpi"), "MP-MPI")
        self.assertEqual(libelle_filiere("TA"), "T.A.")
        self.assertEqual(libelle_filiere("lv1"), "LV1")
        self.assertEqual(libelle_filiere("Inspecteur externe"), "Inspecteur externe")
        self.assertEqual(libelle_filiere("inspecteur"), "inspecteur")

    def test_matiere(self):
        self.assertEqual(libelle_matiere("maths-pc"), "Maths PC")
        self.assertEqual(libelle_matiere("physique-b---chimie"), "Physique B – Chimie")
        self.assertEqual(libelle_matiere("Maths A"), "Maths A")


class InstantaneVueTests(AvecFront, TestCase):
    URL = "/api/catalog/instantane/"

    @classmethod
    def setUpTestData(cls):
        a = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
            presence={},
        )
        for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.COPIE):
            GeneratedCopy.objects.create(
                epreuve=a, provider=nature, model="m", contenu="#", nature=nature
            )
        for annee in (2023, 2024, 2025):
            ExamContext.objects.create(
                concours="CCINP",
                filiere="mp",
                matiere="chimie",
                annee=annee,
                slug=f"ccinp_mp_chimie_{annee}",
                presence={},
            )

    def test_contrat(self):
        reponse = self.client.get(self.URL)
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse["Cache-Control"], "public, max-age=60")
        corps = reponse.json()
        self.assertEqual(set(corps), {"version", "genere_le", "fiches"})
        self.assertTrue(corps["genere_le"].endswith("Z"))
        self.assertEqual(
            [f["slug"] for f in corps["fiches"]],
            [
                "ccinp_mp_chimie_2025",
                "ccinp_mp_chimie_2024",
                "ccinp_mp_chimie_2023",
                "x-ens_mp_maths-a_2022",
            ],
        )
        x = corps["fiches"][-1]
        self.assertEqual(set(x), _CLES_FICHE)
        self.assertEqual(
            (x["corrige_brut"], x["corrige_guide"], x["corrige_relu"], x["copie_ia"]),
            (True, False, False, True),
        )

    def test_relecture_attestee_sur_le_brut_ou_le_guide_publie(self):
        for slug, nature in (
            ("x-ens_mp_maths-a_2022", NatureCopie.CORRIGE_BRUT),
            ("ccinp_mp_chimie_2025", NatureCopie.CORRIGE_GUIDE),
        ):
            GeneratedCopy.objects.create(
                epreuve=ExamContext.objects.get(slug=slug),
                nature=nature,
                provider="publication",
                contenu="#",
                meta={"contributions": [_AUTEUR, _RELECTEUR]},
            )
        with self.assertNumQueries(1):
            reponse = self.client.get(self.URL)
        fiches = {f["slug"]: f for f in reponse.json()["fiches"]}
        self.assertTrue(fiches["x-ens_mp_maths-a_2022"]["corrige_relu"])
        self.assertTrue(fiches["ccinp_mp_chimie_2025"]["corrige_relu"])
        self.assertFalse(fiches["ccinp_mp_chimie_2024"]["corrige_relu"])
        self.assertNotContains(reponse, "redaction-maths")

    def test_seul_le_journal_d_un_corrige_publie_fait_foi(self):
        epreuve = ExamContext.objects.get(slug="x-ens_mp_maths-a_2022")
        for nature, publie in ((NatureCopie.CORRIGE_GUIDE, False), (NatureCopie.COPIE, True)):
            GeneratedCopy.objects.create(
                epreuve=epreuve,
                nature=nature,
                provider="historique",
                contenu="#",
                published=publie,
                meta={"contributions": [_AUTEUR, _RELECTEUR]},
            )
        GeneratedCopy.objects.filter(epreuve=epreuve, nature=NatureCopie.CORRIGE_BRUT).update(
            analyse="Rapport de relecture", meta={"contributions": "journal illisible"}
        )
        fiche = self.client.get(self.URL).json()["fiches"][-1]
        self.assertFalse(fiche["corrige_relu"])

    def test_une_requete_quel_que_soit_le_nombre_de_fiches(self):
        with self.assertNumQueries(1):
            self.client.get(self.URL)

    def test_compresse(self):
        reponse = self.client.get(self.URL, HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(reponse["Content-Encoding"], "gzip")

    def test_protege(self):
        self.assertEqual(Client().get(self.URL).status_code, 403)

    def test_etag_et_304(self):
        premiere = self.client.get(self.URL)
        self.assertEqual(premiere.status_code, 200)
        etag = premiere["ETag"]
        self.assertTrue(etag.startswith('"v1-') and etag.endswith('"'))

        # Même contenu : 304 Not Modified, corps vide, y compris avec l'ETag faible de gzip.
        revalidation = self.client.get(self.URL, HTTP_IF_NONE_MATCH=etag)
        self.assertEqual(revalidation.status_code, 304)
        self.assertEqual(revalidation.content, b"")
        self.assertEqual(revalidation["ETag"], etag)
        self.assertEqual(revalidation["Cache-Control"], "public, max-age=60")

        compresse = self.client.get(self.URL, HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(compresse.status_code, 200)
        revalidation_faible = self.client.get(
            self.URL, HTTP_IF_NONE_MATCH=compresse["ETag"], HTTP_ACCEPT_ENCODING="gzip"
        )
        self.assertEqual(revalidation_faible.status_code, 304)

        # Ajout d'une épreuve : l'ETag change et la vue renvoie 200.
        ExamContext.objects.create(
            concours="CCINP",
            filiere="mp",
            matiere="physique",
            annee=2026,
            slug="ccinp_mp_physique_2026",
            presence={},
        )
        nouvelle = self.client.get(self.URL, HTTP_IF_NONE_MATCH=etag)
        self.assertEqual(nouvelle.status_code, 200)
        self.assertNotEqual(nouvelle["ETag"], etag)


class DetailLibellesTests(AvecFront, TestCase):
    def test_libelles_dans_le_detail(self):
        ExamContext.objects.create(
            concours="CCINP", filiere="mp", matiere="chimie-a", annee=2025, slug="c_mp_c_2025"
        )
        corps = self.client.get("/api/catalog/epreuves/c_mp_c_2025/").json()
        self.assertEqual((corps["filiere_libelle"], corps["matiere_libelle"]), ("MP", "Chimie A"))
