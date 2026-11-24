"""La table des disciplines couvre tout le registre, avec les identifiants du front."""

from __future__ import annotations

import re
from pathlib import Path

from django.test import SimpleTestCase

from bellecopie.corpus.disciplines import (
    DISCIPLINES,
    PAR_CODE_ITRF,
    PAR_EPREUVE,
    PAR_MATIERE,
    disciplines,
)
from catalog.fiches_registre import fiches_du_registre

FRONT = Path(__file__).resolve().parents[3] / "apps" / "web" / "src" / "lib" / "recherche.ts"


class TableDisciplinesTests(SimpleTestCase):
    def test_toute_epreuve_du_registre_est_classee(self):
        from bellecopie.corpus.v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE

        epreuves = [(f.concours, f.filiere, f.matiere) for f in fiches_du_registre()]
        epreuves.append((CONCOURS_CANONIQUE, FILIERE, MATIERE))
        manquantes = sorted({e for e in epreuves if disciplines(*e) is None})
        self.assertEqual(
            manquantes,
            [],
            "Épreuves sans discipline : ajoutez-les à bellecopie/corpus/disciplines.py "
            "(PAR_MATIERE par slug de matière, PAR_CODE_ITRF par code, PAR_EPREUVE si le "
            "concours ou la filière change le sens ; « autres » est un choix explicite) :\n"
            + "\n".join(f"  {e}" for e in manquantes),
        )

    def test_identifiants_connus(self):
        for table in (PAR_CODE_ITRF, PAR_EPREUVE, PAR_MATIERE):
            for cle, valeurs in table.items():
                self.assertTrue(valeurs, cle)
                self.assertLessEqual(set(valeurs), set(DISCIPLINES), cle)

    def test_memes_identifiants_et_libelles_que_le_front(self):
        source = FRONT.read_text(encoding="utf-8")
        bloc = source[source.index("export const DISCIPLINES = [") : source.index("] as const;")]
        front = dict(re.findall(r'id: "([a-z]+)",\s*libelle: "([^"]+)"', bloc))
        self.assertEqual(front, DISCIPLINES)

    def test_contexte_et_itrf(self):
        self.assertEqual(
            disciplines("DNB", "Générale", "Sciences"),
            ("physique", "chimie", "biologie", "ingenieur"),
        )
        self.assertEqual(
            disciplines("ENS Louis-Lumière", "Master Photographie", "Sciences"), ("physique",)
        )
        self.assertEqual(
            disciplines("CAPES", "Physique", "Épreuve disciplinaire (bac+5)"),
            ("physique", "chimie"),
        )
        # ITRF : le code décide, l'établissement nommé dans l'intitulé ne compte pas.
        annexe = "G4A46 — admissibilité — annexe 1 univ Savoie Mont Blanc"
        self.assertEqual(disciplines("ITRF", "BAP G — Technicien", annexe), ("ingenieur",))
        self.assertIsNone(disciplines("Nouveau concours", "X", "Épreuve inconnue"))
