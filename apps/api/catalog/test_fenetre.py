from __future__ import annotations

import re
from pathlib import Path

from django.test import TestCase

from catalog.client_front import AvecFront
from catalog.fenetre import (
    _PLUS_LONG_TIRET_LIBELLE,
    Selection,
    normaliser_comparaison,
    queryset_catalogue,
)
from catalog.models import ExamContext, GeneratedCopy, NatureCopie


def _epreuve(**champs) -> ExamContext:
    return ExamContext.objects.create(has_sujet=True, **champs)


class NormeTests(TestCase):
    def test_le_sql_retrouve_la_forme_python(self):
        matieres = ("X", "physique-b", "Française", "physique-b---chimie", "Agro-Véto")
        for indice, matiere in enumerate(matieres):
            _epreuve(
                concours=matiere,
                filiere="MP",
                matiere=matiere,
                annee=2000 + indice,
                slug=f"norme_{indice}",
            )
        for indice, matiere in enumerate(matieres):
            with self.subTest(matiere=matiere):
                selection = Selection((), (), (normaliser_comparaison(matiere),), None, "", False)
                slugs = list(queryset_catalogue(selection).values_list("slug", flat=True))
                self.assertEqual(slugs, [f"norme_{indice}"])

    def test_le_plus_long_tiret_est_celui_des_libelles(self):
        racine = Path(__file__).resolve().parents[3]
        source = (racine / "apps/web/src/lib/libelleMatiere.ts").read_text(encoding="utf-8")
        cles = re.findall(r'"([^"\\]*)"\s*:', source)
        plus_long = max(len(tirets) for cle in cles for tirets in re.findall("-+", cle) or [""])
        self.assertEqual(plus_long, _PLUS_LONG_TIRET_LIBELLE)
        self.assertEqual(normaliser_comparaison("physique-b---chimie"), "physique b chimie")


class FenetreTests(AvecFront, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.x = _epreuve(
            concours="X",
            filiere="MP",
            matiere="physique-b",
            annee=2024,
            slug="x_mp_physique-b_2024",
        )
        cls.x_ens = _epreuve(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2022,
            slug="x-ens_mp_maths-a_2022",
        )
        cls.ens = _epreuve(
            concours="ENS",
            filiere="MP",
            matiere="Maths C",
            annee=2020,
            slug="ens_mp_maths-c_2020",
        )
        cls.mines = _epreuve(
            concours="Mines-Ponts",
            filiere="PC",
            matiere="Physique B",
            annee=2026,
            slug="mines-ponts_pc_physique-b_2026",
        )
        _epreuve(
            concours="X",
            filiere="mp-mpi",
            matiere="Maths A",
            annee=2019,
            slug="x_mp-mpi_maths-a_2019",
        )
        _epreuve(
            concours="X",
            filiere="mp-info",
            matiere="Info",
            annee=2019,
            slug="x_mp-info_info_2019",
        )
        GeneratedCopy.objects.create(
            epreuve=cls.x,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu="# brut",
        )

    def _slugs(self, **params) -> list[str]:
        reponse = self.client.get("/api/catalog/epreuves/", params)
        self.assertEqual(reponse.status_code, 200, reponse.content)
        return [ligne["slug"] for ligne in reponse.json()["results"]]

    def test_q_x_ens_retrouve_le_stocke_x(self):
        for requete in ("X-ENS", "x-ens"):
            slugs = self._slugs(q=requete)
            self.assertIn(self.x.slug, slugs)
            self.assertIn(self.x_ens.slug, slugs)
            self.assertNotIn(self.ens.slug, slugs)

    def test_q_physique_b_retrouve_le_slug_et_le_libelle(self):
        slugs = self._slugs(q="physique b")
        self.assertIn(self.x.slug, slugs)
        self.assertIn(self.mines.slug, slugs)
        self.assertNotIn(self.x_ens.slug, slugs)

    def test_cles_repetees_sont_une_union(self):
        slugs = self._slugs(concours=["ENS", "Mines-Ponts"])
        self.assertCountEqual(slugs, [self.ens.slug, self.mines.slug])
        croise = self._slugs(concours="ENS", annee=2020)
        self.assertEqual(croise, [self.ens.slug])
        self.assertEqual(self._slugs(concours="ENS", annee=2024), [])

    def test_annee_absente_ne_retient_pas_2026(self):
        slugs = self._slugs()
        self.assertIn(self.x.slug, slugs)
        self.assertIn(self.ens.slug, slugs)
        self.assertIn(self.mines.slug, slugs)
        self.assertEqual(self._slugs(annee="abcd"), [])

    def test_concours_x_ens_garde_x_et_ecartee_ens(self):
        slugs = self._slugs(concours="X-ENS")
        self.assertIn(self.x.slug, slugs)
        self.assertIn(self.x_ens.slug, slugs)
        self.assertNotIn(self.ens.slug, slugs)

    def test_filiere_mp_retient_la_liste_pas_le_morceau_inconnu(self):
        slugs = self._slugs(filiere="MP")
        self.assertIn("x_mp-mpi_maths-a_2019", slugs)
        self.assertNotIn("x_mp-info_info_2019", slugs)
        self.assertIn(self.x.slug, slugs)

    def test_matiere_slug_et_libelle(self):
        self.assertIn(self.x_ens.slug, self._slugs(matiere="maths-a"))
        self.assertIn(self.x_ens.slug, self._slugs(matiere="Maths A"))

    def test_facettes_ignorent_lannee_et_croisent_les_menus(self):
        tout = self.client.get("/api/catalog/epreuves/facettes/", {"annee": "2026"})
        self.assertEqual(tout.status_code, 200)
        self.assertEqual(tout["Cache-Control"], "public, max-age=60")
        corps = tout.json()
        self.assertNotIn("results", corps)
        self.assertNotIn("contenu", corps)
        self.assertIn(2024, corps["annees"])
        self.assertIn(2020, corps["annees"])
        self.assertTrue(corps["avec_corrige"])
        self.assertIn("X", corps["concours"])

        pc = self.client.get("/api/catalog/epreuves/facettes/", {"filiere": "PC"}).json()
        self.assertEqual(pc["concours"], ["Mines-Ponts"])
        self.assertIn(2024, pc["annees"])

        mines = self.client.get(
            "/api/catalog/epreuves/facettes/", {"concours": "Mines-Ponts"}
        ).json()
        self.assertEqual(mines["filieres"], ["PC"])
        self.assertEqual(mines["matieres"], ["Physique B"])

    def test_filieres_des_nouveaux_concours_et_matieres_croisees(self):
        for concours, filiere, matiere in (
            ("BEL", "AL", "Philosophie"),
            ("BEL", "BL", "Économie"),
            ("CAPES", "Maths", "Épreuve disciplinaire"),
            ("CAPES", "Physique", "Épreuve disciplinaire appliquée"),
            ("INSP", "Externe", "Droit public"),
            ("IEP", "1A", "Histoire"),
            ("ENM", "Auditeurs", "Note de synthèse"),
            ("Geipi Polytech", "Lycée", "Maths QCM"),
        ):
            _epreuve(
                concours=concours,
                filiere=filiere,
                matiere=matiere,
                annee=2026,
                slug=f"nouveau-{concours}-{filiere}",
            )
            slugs = self._slugs(concours=concours, filiere=filiere.lower())
            self.assertEqual(slugs, [f"nouveau-{concours}-{filiere}"])
        bel = self.client.get("/api/catalog/epreuves/facettes/", {"concours": "BEL"}).json()
        self.assertEqual(bel["filieres"], ["AL", "BL"])
        al = self.client.get(
            "/api/catalog/epreuves/facettes/", {"concours": "BEL", "filiere": "al"}
        ).json()
        self.assertEqual(al["matieres"], ["Philosophie"])

    def test_tri_des_filieres_ignore_la_casse_avant_la_matiere(self):
        for filiere, matiere in (("Physique", "A"), ("maths", "Z"), ("Chimie", "B")):
            _epreuve(
                concours="CAPES",
                filiere=filiere,
                matiere=matiere,
                annee=2026,
                slug=f"tri-{filiere}",
            )
        self.assertEqual(self._slugs(concours="CAPES"), ["tri-Chimie", "tri-maths", "tri-Physique"])

    def test_voisines_ne_melangent_pas_x_et_x_ens(self):
        _epreuve(
            concours="X",
            filiere="PC",
            matiere="Maths A",
            annee=2024,
            slug="x_pc_maths-a_2024",
        )
        _epreuve(
            concours="X",
            filiere="MP",
            matiere="Maths B",
            annee=2024,
            slug="x_mp_maths-b_2024",
        )
        _epreuve(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2025,
            slug="x-ens_mp_maths-a_2025",
        )
        reponse = self.client.get("/api/catalog/epreuves/x_mp_maths-b_2024/voisines/")
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse["Cache-Control"], "public, max-age=60")
        corps = reponse.json()
        self.assertEqual(corps["precedente"]["slug"], "x_pc_maths-a_2024")
        self.assertEqual(corps["suivante"]["slug"], "x_mp_physique-b_2024")
        self.assertNotIn("x-ens", corps["precedente"]["slug"])
        self.assertNotIn("x-ens", corps["suivante"]["slug"])
        seule = self.client.get("/api/catalog/epreuves/x-ens_mp_maths-a_2025/voisines/").json()
        self.assertIsNone(seule["precedente"])
        self.assertEqual(seule["suivante"]["slug"], self.x_ens.slug)
        self.assertEqual(
            self.client.get("/api/catalog/epreuves/absente/voisines/").status_code,
            404,
        )
