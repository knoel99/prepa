"""Accueil : épreuves et épreuves corrigées par concours, en une requête."""

from __future__ import annotations

from django.test import Client, TestCase

from catalog.client_front import AvecFront
from catalog.models import ExamContext, GeneratedCopy, NatureCopie


def _epreuve(**champs) -> ExamContext:
    valeurs = {"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022}
    valeurs.update(champs)
    return ExamContext.objects.create(**valeurs)


class AccueilTests(AvecFront, TestCase):
    @classmethod
    def setUpTestData(cls):
        x = _epreuve(slug="x-ens_mp_maths-a_2022")
        _epreuve(matiere="Maths B", slug="x-ens_mp_maths-b_2022")
        _epreuve(concours="Mines-Ponts", matiere="Maths 1", annee=2024, slug="mp_1_2024")
        _epreuve(concours="Mines-Ponts", matiere="Maths 2", annee=2024, slug="mp_2_2024")
        _epreuve(concours="Mines-Ponts", matiere="Maths 2", annee=2025, slug="mp_2_2025")
        _epreuve(concours="CCINP", matiere="Maths 1", annee=2025, slug="ccinp_mp_maths-1_2025")
        # Deux corrigés sur la même fiche : elle ne compte qu'une fois.
        for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE):
            GeneratedCopy.objects.create(
                epreuve=x, provider="claude-code", model="m", contenu="#", nature=nature
            )

    def test_concours_les_plus_fournis_d_abord(self):
        corps = self.client.get("/api/catalog/accueil/").json()
        self.assertEqual(
            corps,
            {
                "concours": [
                    {"concours": "Mines-Ponts", "nb_epreuves": 3, "nb_corrigees": 0},
                    {"concours": "X-ENS", "nb_epreuves": 2, "nb_corrigees": 1},
                    {"concours": "CCINP", "nb_epreuves": 1, "nb_corrigees": 0},
                ],
                # Le front en ligne exige la liste, même vide.
                "plus_vues": [],
            },
        )

    def test_une_requete(self):
        with self.assertNumQueries(1):
            self.client.get("/api/catalog/accueil/")

    def test_accueil_protege(self):
        self.assertEqual(Client().get("/api/catalog/accueil/").status_code, 403)
