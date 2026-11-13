"""Création, par ``sync_catalog_from_r2``, des corrigés publiés sur R2 sans ligne en base."""

from __future__ import annotations

from io import StringIO
from unittest.mock import patch

from django.test import TestCase, override_settings

from catalog.management.commands.sync_catalog_from_r2 import Command
from catalog.models import EmpreinteR2, ExamContext, GeneratedCopy, NatureCopie
from catalog.sync_corriges import (
    VALEURS_PAR_DEFAUT,
    cle_corrige,
    creer_corriges_absents,
    identite_depuis_slug,
    rafraichir_corriges,
)
from catalog.sync_r2 import ListeInutilisable, empreinte_objets, lire_objets
from catalog.test_sync_corriges import FauxClient

SIMPLE = "ats_ats_anglais_2026"
COMMUNE = "ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026"
FILIERES_COMMUNE = ("mp", "mpi", "pc", "psi", "tpc", "tsi")
TEXTE = (
    "# ATS Anglais 2026 · Corrigé brut\n\n*Corrigé rédigé par IA, non officiel.*\n\n"
    "![Figure 1 — schéma](figures/{s}/q1-schema.svg)\n"
)
R2 = dict(
    R2_BUCKET="seau",
    R2_ENDPOINT_URL="https://r2.example",
    R2_ACCESS_KEY_ID="id",
    R2_SECRET_ACCESS_KEY="secret",
)


def _objets(*slugs: str, etag: str = "e1") -> dict[str, tuple[str, str]]:
    objets = {}
    for sg in slugs:
        for fichier in ("brut.md", "guide.md"):
            objets[f"corriges/{sg}/{fichier}"] = (etag, TEXTE.format(s=sg))
        # Les exports et figures du même préfixe ne créent rien.
        objets[f"corriges/{sg}/brut.pdf"] = (etag, "%PDF")
        objets[f"corriges/{sg}/figures/q1-schema.svg"] = (etag, "<svg/>")
    return objets


def _fiche(slug: str, concours: str, filiere: str, matiere: str) -> ExamContext:
    return ExamContext.objects.create(
        slug=slug, concours=concours, filiere=filiere, matiere=matiere, annee=2026
    )


class IdentiteTests(TestCase):
    def test_slug_simple(self):
        identite = identite_depuis_slug(SIMPLE)
        self.assertEqual(
            identite.epreuve,
            {"concours": "ATS", "filiere": "ATS", "matiere": "Anglais", "annee": 2026},
        )
        self.assertEqual([s for s, _ in identite.fiches], [SIMPLE])

    def test_slug_commun_donne_une_fiche_par_filiere(self):
        identite = identite_depuis_slug(COMMUNE)
        self.assertEqual(identite.epreuve["filiere"], "MP-MPI-PC-PSI-TPC-TSI")
        self.assertEqual(
            [s for s, _ in identite.fiches],
            [f"ccinp_{f}_anglais_2026" for f in FILIERES_COMMUNE],
        )
        self.assertEqual(identite.fiches[0][1], ("CCINP", "MP", "Anglais"))

    def test_slug_hors_contrat(self):
        for slug in ("pas-un-slug", "a_b_c", "a_b_c_20x6", "demo_mp_maths-a_2024", "A_B_C_2026"):
            self.assertIsNone(identite_depuis_slug(slug), slug)


class CreerCorrigesTests(TestCase):
    def setUp(self):
        self.ats = _fiche(SIMPLE, "ATS", "ATS", "Anglais")

    def test_cree_brut_et_guide_avec_les_champs_d_ingest_catalog(self):
        client = FauxClient(_objets(SIMPLE))
        bilan = creer_corriges_absents(client, "seau")
        self.assertEqual(len(bilan.lignes_creees), 2)
        self.assertEqual(bilan.fiches_creees, [])  # la fiche existait
        lignes = {c.nature: c for c in GeneratedCopy.objects.filter(epreuve=self.ats)}
        self.assertEqual(set(lignes), {NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE})
        brut = lignes[NatureCopie.CORRIGE_BRUT]
        self.assertEqual(brut.provider, VALEURS_PAR_DEFAUT["provider"])
        self.assertEqual(brut.provider, "claude-code")
        self.assertEqual(brut.model, "")
        self.assertFalse(brut.avec_rapport_jury)
        self.assertIsNone(brut.cout_usd)
        self.assertEqual(brut.analyse, "")  # la revue n'est pas sur R2
        self.assertTrue(brut.published)
        self.assertIn(f"](/figures/corriges/{SIMPLE}/q1-schema.svg)", brut.contenu)
        self.assertEqual(brut.meta["r2_etag"], "e1")
        self.assertEqual(brut.meta["slug_source"], SIMPLE)
        self.assertEqual(brut.meta["origine"], "sync_catalog_from_r2")
        self.assertEqual(brut.meta["figures"], [])
        # Le rafraichissement par ETag retrouve la même clé.
        self.assertEqual(cle_corrige(brut), f"corriges/{SIMPLE}/brut.md")
        self.assertEqual(
            cle_corrige(lignes[NatureCopie.CORRIGE_GUIDE]), f"corriges/{SIMPLE}/guide.md"
        )

    def test_idempotent(self):
        creer_corriges_absents(FauxClient(_objets(SIMPLE)), "seau")
        client = FauxClient(_objets(SIMPLE))
        bilan = creer_corriges_absents(client, "seau")
        self.assertEqual(bilan.lignes_creees, [])
        self.assertEqual(client.lectures, [])  # rien de relu
        self.assertEqual(GeneratedCopy.objects.count(), 2)

    def test_ligne_existante_d_un_autre_provider_n_est_pas_doublee(self):
        GeneratedCopy.objects.create(
            epreuve=self.ats,
            provider="opus",
            model="m",
            nature=NatureCopie.CORRIGE_BRUT,
            contenu="ancien",
            meta={},
        )
        bilan = creer_corriges_absents(FauxClient(_objets(SIMPLE)), "seau")
        self.assertEqual([n for _, n, _ in bilan.lignes_creees], [NatureCopie.CORRIGE_GUIDE])
        self.assertEqual(
            GeneratedCopy.objects.get(nature=NatureCopie.CORRIGE_BRUT).contenu, "ancien"
        )

    def test_epreuve_commune_rattachee_a_chaque_fiche_par_filiere(self):
        _fiche("ccinp_mp_anglais_2026", "CCINP", "MP", "Anglais")
        bilan = creer_corriges_absents(FauxClient(_objets(COMMUNE)), "seau")
        attendues = [f"ccinp_{f}_anglais_2026" for f in FILIERES_COMMUNE]
        self.assertEqual(len(bilan.lignes_creees), 2 * len(attendues))
        # La fiche mp existait ; les cinq autres sont créées avec les libellés du registre.
        self.assertEqual(bilan.fiches_creees, attendues[1:])
        self.assertFalse(ExamContext.objects.filter(slug=COMMUNE).exists())
        tsi = ExamContext.objects.get(slug="ccinp_tsi_anglais_2026")
        self.assertEqual((tsi.concours, tsi.filiere, tsi.matiere), ("CCINP", "TSI", "Anglais"))
        # Aucune URL ni drapeau figé en base : l'API lit le registre (PIPELINE, garde-fous).
        self.assertEqual((tsi.sujet_url, tsi.rapport_url), ("", ""))
        self.assertFalse(tsi.has_sujet or tsi.has_rapport)
        from catalog.corpus_v1 import urls_officielles
        from catalog.serializers import ExamContextListSerializer

        sujet_officiel, _ = urls_officielles("CCINP", "TSI", "Anglais", 2026)
        self.assertTrue(sujet_officiel)
        self.assertEqual(ExamContextListSerializer(tsi).data["sujet_url"], sujet_officiel)
        for slug in attendues:
            lignes = GeneratedCopy.objects.filter(epreuve__slug=slug)
            self.assertEqual(lignes.count(), 2, slug)
            for ligne in lignes:
                # Figures sous le slug source, quelle que soit la fiche.
                self.assertIn(f"/figures/corriges/{COMMUNE}/q1-schema.svg", ligne.contenu)
                self.assertEqual(ligne.meta["epreuve"]["filiere"], "MP-MPI-PC-PSI-TPC-TSI")
                self.assertEqual(cle_corrige(ligne).split("/")[1], COMMUNE)

    def test_dry_run_decrit_sans_lire_ni_ecrire(self):
        client = FauxClient(_objets(SIMPLE, COMMUNE))
        bilan = creer_corriges_absents(client, "seau", dry_run=True)
        self.assertEqual(len(bilan.lignes_creees), 2 + 12)
        self.assertEqual(len(bilan.fiches_creees), 6)
        self.assertEqual(client.lectures, [])
        self.assertEqual(GeneratedCopy.objects.count(), 0)
        self.assertEqual(ExamContext.objects.count(), 1)

    def test_lecture_en_erreur_ou_vide_ne_cree_rien(self):
        objets = _objets(COMMUNE)
        objets[f"corriges/{COMMUNE}/brut.md"] = ("e1", "   ")
        del objets[f"corriges/{COMMUNE}/guide.md"]
        client = FauxClient(objets)
        etags = {f"corriges/{COMMUNE}/brut.md": "e1", f"corriges/{COMMUNE}/guide.md": "e1"}
        bilan = creer_corriges_absents(client, "seau", etags=etags)
        self.assertEqual(bilan.lignes_creees, [])
        self.assertEqual(len(bilan.erreurs), 2)
        self.assertEqual(GeneratedCopy.objects.count(), 0)
        self.assertEqual(ExamContext.objects.count(), 1)  # aucune fiche vide créée

    def test_liste_tronquee_n_ecrit_rien(self):
        with self.assertRaises(ListeInutilisable):
            creer_corriges_absents(FauxClient(_objets(SIMPLE), tronque=True), "seau")
        self.assertEqual(GeneratedCopy.objects.count(), 0)

    def test_republication_rafraichit_la_ligne_creee(self):
        creer_corriges_absents(FauxClient(_objets(SIMPLE)), "seau")
        objets = _objets(SIMPLE, etag="e2")
        objets[f"corriges/{SIMPLE}/brut.md"] = ("e2", "# Nouveau\n\nCorrigé rédigé par IA.\n")
        bilan = rafraichir_corriges(FauxClient(objets), "seau")
        self.assertEqual(len(bilan.mis_a_jour), 1)
        brut = GeneratedCopy.objects.get(nature=NatureCopie.CORRIGE_BRUT)
        self.assertTrue(brut.contenu.startswith("# Nouveau"))
        self.assertEqual(brut.meta["r2_etag"], "e2")


@override_settings(**R2)
class CommandeTests(TestCase):
    base = "catalog.management.commands.sync_catalog_from_r2"

    def _lancer(self, client, **options):
        sortie = StringIO()
        with (
            patch(f"{self.base}.client_s3", return_value=client),
            patch(f"{self.base}.vider_cache_markdown"),
        ):
            Command(stdout=sortie, stderr=StringIO()).handle(dry_run=False, **options)
        return sortie.getvalue()

    def test_deploiement_cree_les_corriges(self):
        _fiche(SIMPLE, "ATS", "ATS", "Anglais")
        sortie = self._lancer(FauxClient(_objets(SIMPLE)))
        self.assertEqual(GeneratedCopy.objects.filter(epreuve__slug=SIMPLE).count(), 2)
        self.assertIn(f"corrigé créé : {SIMPLE} [corrige_brut]", sortie)

    def test_empreinte_inchangee_cree_quand_meme(self):
        """L'inventaire R2 n'a pas bougé depuis le dernier déploiement : on crée quand même."""
        _fiche(SIMPLE, "ATS", "ATS", "Anglais")
        client = FauxClient(_objets(SIMPLE))
        inventaire = {}
        for prefixe in ("annales", "copies", "corriges"):
            inventaire.update(lire_objets(client, "seau", prefixe))
        EmpreinteR2.objects.create(empreinte=empreinte_objets(inventaire))
        sortie = self._lancer(client)
        self.assertEqual(GeneratedCopy.objects.filter(epreuve__slug=SIMPLE).count(), 2)
        self.assertIn("corrigé créé", sortie)
        # Second passage : rien de plus, rien de relu.
        client.lectures.clear()
        self._lancer(client)
        self.assertEqual(GeneratedCopy.objects.count(), 2)
        self.assertEqual(client.lectures, [])

    def test_dry_run_de_la_commande(self):
        sortie = StringIO()
        with patch(f"{self.base}.client_s3", return_value=FauxClient(_objets(COMMUNE))):
            Command(stdout=sortie, stderr=StringIO()).handle(dry_run=True)
        self.assertIn("créer la fiche ccinp_tsi_anglais_2026", sortie.getvalue())
        self.assertIn("créer le corrigé ccinp_pc_anglais_2026 [corrige_guide]", sortie.getvalue())
        self.assertEqual(GeneratedCopy.objects.count(), 0)
        self.assertEqual(ExamContext.objects.count(), 0)


class SansDoublonAvecIngestCatalogTests(TestCase):
    """``ingest_catalog --fiches-par-filiere`` (poste) et la sync (déploiement), dans les
    deux ordres : jamais deux lignes de même fiche et même nature."""

    def _ingerer(self, dossier):
        import json

        from django.core.management import call_command

        dossier.mkdir(parents=True, exist_ok=True)
        meta = {
            "slug": COMMUNE,
            "epreuve": {
                "concours": "CCINP",
                "filiere": "MP-MPI-PC-PSI-TPC-TSI",
                "matiere": "Anglais",
                "annee": 2026,
            },
            "modele": {"provider": "claude-code", "model": "claude-opus-5-5"},
            "sorties": {
                "corrige_brut": f"corrige-brut_{COMMUNE}.md",
                "corrige_guide": f"corrige-guide_{COMMUNE}.md",
                "revue": f"revue_{COMMUNE}.md",
            },
        }
        (dossier / f"corrige_{COMMUNE}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
        for nom in ("brut", "guide"):
            (dossier / f"corrige-{nom}_{COMMUNE}.md").write_text(
                TEXTE.format(s=COMMUNE) + "\nversion poste\n", encoding="utf-8"
            )
        (dossier / f"revue_{COMMUNE}.md").write_text("revue du poste", encoding="utf-8")
        call_command(
            "ingest_catalog", corriges_dir=dossier, fiches_par_filiere=True, stdout=StringIO()
        )

    def setUp(self):
        for f in FILIERES_COMMUNE:
            _fiche(f"ccinp_{f}_anglais_2026", "CCINP", f.upper(), "Anglais")

    def _verifier_sans_doublon(self):
        for f in FILIERES_COMMUNE:
            for nature in (NatureCopie.CORRIGE_BRUT, NatureCopie.CORRIGE_GUIDE):
                lignes = GeneratedCopy.objects.filter(
                    epreuve__slug=f"ccinp_{f}_anglais_2026", nature=nature
                )
                self.assertEqual(lignes.count(), 1, (f, nature))
                self.assertEqual(lignes.get().provider, "claude-code")

    def test_ingest_catalog_puis_sync(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as tmp:
            self._ingerer(Path(tmp))
        client = FauxClient(_objets(COMMUNE))
        bilan = creer_corriges_absents(client, "seau")
        self.assertEqual(bilan.lignes_creees, [])
        self.assertEqual(client.lectures, [])
        self._verifier_sans_doublon()
        # La revue du poste est conservée.
        self.assertTrue(all(c.analyse == "revue du poste" for c in GeneratedCopy.objects.all()))

    def test_sync_puis_ingest_catalog_met_a_jour_les_memes_lignes(self):
        import tempfile
        from pathlib import Path

        creer_corriges_absents(FauxClient(_objets(COMMUNE)), "seau")
        ids = set(GeneratedCopy.objects.values_list("id", flat=True))
        with tempfile.TemporaryDirectory() as tmp:
            self._ingerer(Path(tmp))
        self._verifier_sans_doublon()
        # Mêmes lignes sur les fiches par filière (ingest_catalog pose en plus, comme
        # toujours, ses deux lignes sur la fiche composite : hors du sujet de ce test).
        par_filiere = GeneratedCopy.objects.exclude(epreuve__slug=COMMUNE)
        self.assertEqual(set(par_filiere.values_list("id", flat=True)), ids)
        ligne = par_filiere.first()
        self.assertEqual(ligne.analyse, "revue du poste")
        self.assertEqual(ligne.model, "claude-opus-5-5")
