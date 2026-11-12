"""Le JSON d'une fiche ne grossit pas avec le corps des copies."""

from __future__ import annotations

import resource
import sys
from unittest import skipUnless

from django.test import TestCase

from catalog.client_front import AvecFront
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

_SLUG = "taille_mp_maths-a_2024"
_OCTETS = 1_080_000
_PLAFOND_JSON = 30_000


def _cles(valeur, trouvees: set[str]) -> None:
    if isinstance(valeur, dict):
        trouvees.update(valeur)
        for enfant in valeur.values():
            _cles(enfant, trouvees)
    elif isinstance(valeur, list):
        for enfant in valeur:
            _cles(enfant, trouvees)


class TailleDetailTests(AvecFront, TestCase):
    def test_le_json_ignore_les_corps_et_le_brut_reste_lisible(self):
        part = _OCTETS // 3
        brut = "B" * part
        guide = "G" * part
        origine = "C" * (_OCTETS - 2 * part)
        self.assertEqual(len(brut) + len(guide) + len(origine), _OCTETS)
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths A",
            annee=2024,
            slug=_SLUG,
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu=brut,
            analyse="A" * part,
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_GUIDE,
            contenu=guide,
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.COPIE,
            contenu=origine,
            avec_rapport_jury=True,
        )

        detail = self.client.get(f"/api/catalog/epreuves/{_SLUG}/")
        self.assertEqual(detail.status_code, 200)
        self.assertLessEqual(len(detail.content), _PLAFOND_JSON)
        self.assertNotIn(b"B" * 80, detail.content)
        self.assertNotIn(b"A" * 80, detail.content)
        trouvees: set[str] = set()
        _cles(detail.json(), trouvees)
        self.assertFalse({"contenu", "analyse", "markdown"} & trouvees)
        copies = detail.json()["copies"]
        self.assertTrue(all(copie["a_texte"] for copie in copies))

        route = self.client.get(f"/api/catalog/epreuves/{_SLUG}/texte/brut")
        self.assertEqual(route.status_code, 200)
        self.assertEqual(route["Content-Type"], "text/markdown; charset=utf-8")
        self.assertEqual(route["Cache-Control"], "public, max-age=60")
        self.assertEqual(route.content.decode(), brut)

        brut_id = next(copie["id"] for copie in copies if copie["nature"] == "corrige_brut")
        refuse = self.client.get(f"/api/catalog/epreuves/{_SLUG}/texte/copie-{brut_id}")
        self.assertEqual(refuse.status_code, 404)
        self.assertEqual(
            self.client.get(f"/api/catalog/epreuves/{_SLUG}/texte/sujet").status_code,
            404,
        )

    def test_sans_brut_le_guide_reprend_la_copie_avec_rapport(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths B",
            annee=2024,
            slug="taille_mp_maths-b_2024",
        )
        guide = GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_GUIDE,
            contenu="# guide\n",
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.COPIE,
            contenu="# origine\n",
            avec_rapport_jury=True,
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="sonnet",
            model="m",
            nature=NatureCopie.COPIE,
            contenu="   ",
            avec_rapport_jury=True,
        )

        detail = self.client.get(f"/api/catalog/epreuves/{epreuve.slug}/").json()
        self.assertTrue(
            all(copie["a_texte"] for copie in detail["copies"] if copie["provider"] == "opus")
        )
        self.assertEqual(
            [copie["a_texte"] for copie in detail["copies"] if copie["provider"] == "sonnet"],
            [False],
        )

        brut = self.client.get(f"/api/catalog/epreuves/{epreuve.slug}/texte/brut")
        self.assertEqual(brut.status_code, 200)
        self.assertEqual(brut.content.decode(), "# origine\n")
        guide_route = self.client.get(f"/api/catalog/epreuves/{epreuve.slug}/texte/guide")
        self.assertEqual(guide_route.content.decode(), "# guide\n")
        self.assertEqual(
            self.client.get(
                f"/api/catalog/epreuves/{epreuve.slug}/texte/copie-{guide.id}"
            ).status_code,
            404,
        )


class RssDetailTests(AvecFront, TestCase):
    @skipUnless(sys.platform == "linux", "ru_maxrss n'est comparable que sous Linux")
    def test_huit_details_ne_gardent_pas_le_corps(self):
        epreuve = ExamContext.objects.create(
            concours="X-ENS",
            filiere="MP",
            matiere="Maths C",
            annee=2024,
            slug="rss_mp_maths-c_2024",
        )
        GeneratedCopy.objects.create(
            epreuve=epreuve,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu="R" * (2 * 1024 * 1024),
            analyse="A" * (2 * 1024 * 1024),
        )
        url = f"/api/catalog/epreuves/{epreuve.slug}/"

        def lire() -> None:
            reponse = self.client.get(url)
            self.assertEqual(reponse.status_code, 200)
            reponse.close()

        lire()
        avant = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        for _ in range(8):
            lire()
        delta = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss - avant
        self.assertLess(delta, 8192)
