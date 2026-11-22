"""Casse canonique du concours : ingestion, contrainte, concours sans doublon."""

from __future__ import annotations

from django.db import IntegrityError
from django.test import TestCase

from catalog.concours import JETONS_INTERDITS, concours_canonique
from catalog.models import ExamContext


class ConcoursCanoniqueTests(TestCase):
    def test_casse_x_et_x_ens(self):
        self.assertEqual(concours_canonique("x-ens"), "X-ENS")
        self.assertEqual(concours_canonique("X-ENS"), "X-ENS")
        self.assertEqual(concours_canonique("x"), "X")
        self.assertEqual(concours_canonique("X"), "X")
        self.assertEqual(concours_canonique("mines-ponts"), "Mines-Ponts")
        self.assertEqual(concours_canonique("centrale-supelec"), "Centrale-Supélec")
        self.assertEqual(concours_canonique("CentraleSupélec"), "CentraleSupélec")
        self.assertIn("centrale-supelec", JETONS_INTERDITS)
        self.assertIn("x-ens", JETONS_INTERDITS)
        self.assertIn("x", JETONS_INTERDITS)
        self.assertNotIn("X-ENS", JETONS_INTERDITS)

    def test_creation_normalise_et_les_concours_ne_doublent_pas(self):
        for indice, brut in enumerate(("x", "X", "x-ens", "X-ENS")):
            ExamContext.objects.create(
                concours=brut,
                filiere="MP",
                matiere="Maths A",
                annee=2010 + indice,
                slug=f"e{indice}",
            )
        self.assertEqual(
            sorted(ExamContext.objects.values_list("concours", flat=True)),
            ["X", "X", "X-ENS", "X-ENS"],
        )
        self.assertEqual(
            list(
                ExamContext.objects.order_by("concours")
                .values_list("concours", flat=True)
                .distinct()
            ),
            ["X", "X-ENS"],
        )

    def test_la_contrainte_refuse_le_segment(self):
        with self.assertRaises(IntegrityError):
            ExamContext.objects.bulk_create(
                [
                    ExamContext(
                        concours="x-ens",
                        filiere="MP",
                        matiere="Maths A",
                        annee=1999,
                        slug="segment",
                    )
                ]
            )
