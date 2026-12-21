"""Rafraîchissement du Markdown des corrigés depuis R2 (comparaison d'ETag)."""

from __future__ import annotations

import io
from io import StringIO
from unittest.mock import patch

from django.db import connection
from django.test import TestCase, override_settings
from django.test.utils import CaptureQueriesContext

from catalog.management.commands.sync_catalog_from_r2 import Command
from catalog.models import ExamContext, GeneratedCopy, NatureCopie
from catalog.sync_corriges import (
    cle_corrige,
    creer_corriges_absents,
    etags_corriges,
    etags_metas,
    rafraichir_contributions,
    rafraichir_corriges,
)
from catalog.sync_r2 import ListeInutilisable, lire_objets

EPREUVE = {"concours": "Mines-Ponts", "filiere": "MP", "matiere": "Maths 2", "annee": 2026}
SLUG = "mines-ponts_mp_maths-2_2026"
CLE_BRUT = f"corriges/{SLUG}/brut.md"
CLE_GUIDE = f"corriges/{SLUG}/guide.md"
ANCIEN = "# T\n\n*Corrigé rédigé par IA (La Belle Copie), non officiel.*\n"
NOUVEAU = "# T\n\n*Corrigé rédigé par IA, non officiel.*\n\n![Figure 1](figures/{s}/schema.svg)\n"


def _etags(client) -> dict[str, str]:
    """ETag des corrigés, comme la commande les tire de son inventaire."""
    return etags_corriges(lire_objets(client, "seau", "corriges"))


def _rafraichir(client, **options):
    return rafraichir_corriges(client, "seau", _etags(client), **options)


def _creer(client, **options):
    return creer_corriges_absents(client, "seau", _etags(client), **options)


class FauxClient:
    """Client S3 minimal : objets en mémoire, pages de liste configurables."""

    def __init__(self, objets: dict[str, tuple[str, str]], *, tronque: bool = False):
        self.objets = objets  # clé -> (etag, texte)
        self.tronque = tronque
        self.lectures: list[str] = []

    def list_objects_v2(self, **kwargs):
        contenus = [
            {"Key": cle, "ETag": f'"{etag}"'}
            for cle, (etag, _) in sorted(self.objets.items())
            if cle.startswith(kwargs["Prefix"])
        ]
        if self.tronque:
            return {"Contents": contenus, "IsTruncated": True}
        return {"Contents": contenus, "IsTruncated": False}

    def get_object(self, *, Bucket, Key):  # noqa: N803 (signature boto3)
        self.lectures.append(Key)
        return {"Body": io.BytesIO(self.objets[Key][1].encode("utf-8"))}


JOURNAL = [
    {"phase": "redaction", "modele": "gpt-6.2-astra"},
    {"phase": "relecture_corrige", "modele": "claude-sonnet-5-5"},
]


class RafraichirContributionsTests(TestCase):
    """La ✓✓ du catalogue suit le journal publié que la fiche affiche en signatures."""

    def setUp(self):
        self.ep = ExamContext.objects.create(slug=SLUG, **EPREUVE)
        self.guide = GeneratedCopy.objects.create(
            epreuve=self.ep,
            provider="claude-code",
            model="",
            nature=NatureCopie.CORRIGE_GUIDE,
            contenu=ANCIEN,
            meta={"epreuve": EPREUVE, "slug": SLUG, "contributions": JOURNAL[:1]},
        )

    def _passer(self, client, **options):
        return rafraichir_contributions(
            client, "seau", etags_metas(lire_objets(client, "seau", "corriges")), **options
        )

    def test_recopie_le_journal_publie_une_seule_fois(self):
        import json

        from catalog.instantane import construire_instantane, queryset_instantane

        publie = json.dumps({"contributions": JOURNAL})
        client = FauxClient({f"corriges/{SLUG}/meta.json": ("m1", publie)})
        bilan = self._passer(client)
        self.guide.refresh_from_db()
        self.assertEqual(self.guide.meta["contributions"], JOURNAL)
        self.assertEqual(self.guide.meta["r2_meta_etag"], "m1")
        self.assertEqual(len(bilan.mis_a_jour), 1)
        fiches = construire_instantane(queryset_instantane(), self.guide.created_at)["fiches"]
        self.assertTrue(fiches[0]["corrige_relu"])
        # Même ETag : rien n'est relu.
        client.lectures.clear()
        self.assertEqual(self._passer(client).lus, [])
        self.assertEqual(client.lectures, [])

    def test_dry_run_et_meta_illisible_n_ecrivent_rien(self):
        cle = f"corriges/{SLUG}/meta.json"
        self._passer(FauxClient({cle: ("m1", '{"contributions": []}')}), dry_run=True)
        bilan = self._passer(FauxClient({cle: ("m2", "pas du json")}))
        self.guide.refresh_from_db()
        self.assertEqual(self.guide.meta["contributions"], JOURNAL[:1])
        self.assertNotIn("r2_meta_etag", self.guide.meta)
        self.assertEqual(len(bilan.erreurs), 1)


class RafraichirCorrigesTests(TestCase):
    def setUp(self):
        self.ep = ExamContext.objects.create(slug=SLUG, **EPREUVE)
        meta = {"epreuve": EPREUVE, "slug": SLUG}
        self.brut = GeneratedCopy.objects.create(
            epreuve=self.ep,
            provider="claude-code",
            model="m",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu=ANCIEN,
            analyse="revue",
            meta=meta,
        )
        self.guide = GeneratedCopy.objects.create(
            epreuve=self.ep,
            provider="claude-code",
            model="m",
            nature=NatureCopie.CORRIGE_GUIDE,
            contenu=ANCIEN,
            meta=meta,
        )

    def _client(self, etag="e1", texte=None):
        texte = texte if texte is not None else NOUVEAU.format(s=SLUG)
        return FauxClient({CLE_BRUT: (etag, texte), CLE_GUIDE: (etag, texte)})

    def test_cle_recalculee_depuis_l_epreuve(self):
        self.assertEqual(cle_corrige(self.brut), CLE_BRUT)
        self.assertEqual(cle_corrige(self.guide), CLE_GUIDE)

    def test_parcours_differe_met_a_jour_les_memes_lignes(self):
        with CaptureQueriesContext(connection) as ctx:
            bilan = _rafraichir(self._client())
        self.brut.refresh_from_db()
        self.guide.refresh_from_db()
        self.assertEqual(len(bilan.mis_a_jour), 2)
        self.assertNotIn("Belle Copie", self.brut.contenu)
        self.assertIn(f"](/figures/corriges/{SLUG}/schema.svg)", self.brut.contenu)
        self.assertEqual(self.brut.meta["r2_etag"], "e1")
        self.assertNotIn("Belle Copie", self.guide.contenu)
        self.assertEqual(self.guide.meta["r2_etag"], "e1")
        self.assertEqual(self.brut.analyse, "revue")
        parcours = [
            q["sql"]
            for q in ctx.captured_queries
            if "catalogue_copieia" in q["sql"] and "contenu" not in q["sql"].lower()
        ]
        self.assertTrue(parcours, [q["sql"] for q in ctx.captured_queries])

    def test_met_a_jour_le_contenu_quand_l_etag_change(self):
        client = self._client()
        bilan = _rafraichir(client)
        self.brut.refresh_from_db()
        self.guide.refresh_from_db()
        self.assertNotIn("Belle Copie", self.brut.contenu)
        # Liens de figures réécrits comme à l'ingestion.
        self.assertIn(f"](/figures/corriges/{SLUG}/schema.svg)", self.brut.contenu)
        self.assertEqual(self.brut.meta["r2_etag"], "e1")
        self.assertEqual(self.brut.analyse, "revue")
        self.assertEqual(len(bilan.mis_a_jour), 2)

    def test_meme_etag_ne_relit_pas(self):
        _rafraichir(self._client())
        client = self._client()
        bilan = _rafraichir(client)
        self.assertEqual(client.lectures, [])
        self.assertEqual(bilan.mis_a_jour, [])

    def test_nouvel_envoi_est_relu(self):
        _rafraichir(self._client())
        client = self._client(etag="e2", texte="# T\n\nVersion 2.\n")
        _rafraichir(client)
        self.brut.refresh_from_db()
        self.assertEqual(self.brut.contenu, "# T\n\nVersion 2.\n")
        self.assertEqual(self.brut.meta["r2_etag"], "e2")

    def test_dry_run_n_ecrit_rien(self):
        bilan = _rafraichir(self._client(), dry_run=True)
        self.brut.refresh_from_db()
        self.assertEqual(self.brut.contenu, ANCIEN)
        self.assertNotIn("r2_etag", self.brut.meta)
        self.assertEqual(len(bilan.mis_a_jour), 2)

    def test_objet_absent_ou_vide_ne_retire_rien(self):
        _rafraichir(FauxClient({}))
        _rafraichir(FauxClient({CLE_BRUT: ("e1", "  ")}))
        self.brut.refresh_from_db()
        self.assertEqual(self.brut.contenu, ANCIEN)

    def test_liste_tronquee_leve(self):
        client = FauxClient({CLE_BRUT: ("e1", "x")}, tronque=True)
        with self.assertRaises(ListeInutilisable):
            _etags(client)
        self.brut.refresh_from_db()
        self.assertEqual(self.brut.contenu, ANCIEN)

    def test_ne_touche_pas_aux_copies(self):
        copie = GeneratedCopy.objects.create(
            epreuve=self.ep, provider="opus", model="m", contenu=ANCIEN, meta={"epreuve": EPREUVE}
        )
        _rafraichir(self._client())
        copie.refresh_from_db()
        self.assertEqual(copie.contenu, ANCIEN)

    @override_settings(
        R2_BUCKET="seau",
        R2_ENDPOINT_URL="https://r2.example",
        R2_ACCESS_KEY_ID="id",
        R2_SECRET_ACCESS_KEY="secret",
    )
    def test_commande_periodique_rafraichit(self):
        client = self._client()
        sortie = StringIO()
        base = "catalog.management.commands.sync_catalog_from_r2"
        with (
            patch("catalog.document_store.client_s3", return_value=client),
            patch(f"{base}.vider_cache_markdown") as vider,
        ):
            Command(stdout=sortie, stderr=StringIO()).handle(dry_run=False)
        self.brut.refresh_from_db()
        self.assertNotIn("Belle Copie", self.brut.contenu)
        self.assertIn("corrigé mis à jour", sortie.getvalue())
        vider.assert_called()
