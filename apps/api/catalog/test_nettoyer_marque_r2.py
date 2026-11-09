"""Nettoyage de la marque dans les copies publiées sur R2 (sauvegarde, dry-run)."""

from __future__ import annotations

import io
import json
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.core.management.base import CommandError
from django.test import SimpleTestCase

from catalog.management.commands.nettoyer_marque_r2 import (
    Command,
    Remplacement,
    indexer_remplacements,
    remplacement_pour,
)

BASE = "catalog.management.commands.nettoyer_marque_r2"
PARAMS = {"bucket": "seau", "endpoint_url": "e", "access_key_id": "a", "secret_access_key": "s"}
MD = "copies/mines-ponts/mp/maths-2/2026/claude-code.md"
PDF = "copies/mines-ponts/mp/maths-2/2026/claude-code.pdf"
PROPRE = "copies/x-ens/mp/maths-a/2026/opus.md"


class FauxSeau:
    def __init__(self, objets: dict[str, bytes]):
        self.objets = dict(objets)
        self.ecritures: list[str] = []
        self.copies: list[tuple[str, str]] = []

    def list_objects_v2(self, **kwargs):
        cles = [{"Key": k} for k in sorted(self.objets) if k.startswith(kwargs["Prefix"])]
        return {"Contents": cles, "IsTruncated": False}

    def get_object(self, *, Bucket, Key):  # noqa: N803
        return {"Body": io.BytesIO(self.objets[Key]), "ContentType": "text/markdown"}

    def head_object(self, *, Bucket, Key):  # noqa: N803
        if Key not in self.objets:
            raise KeyError(Key)
        return {}

    def copy_object(self, *, Bucket, Key, CopySource):  # noqa: N803
        self.copies.append((CopySource["Key"], Key))
        self.objets[Key] = self.objets[CopySource["Key"]]

    def put_object(self, *, Bucket, Key, Body, ContentType):  # noqa: N803
        self.ecritures.append(Key)
        self.objets[Key] = Body


def _lancer(seau: FauxSeau, *args: str) -> str:
    sortie = StringIO()
    with (
        patch(f"{BASE}.parametres_r2", return_value=PARAMS),
        patch(f"{BASE}.client_s3", return_value=seau),
    ):
        commande = Command(stdout=sortie, stderr=StringIO())
        parser = commande.create_parser("manage.py", "nettoyer_marque_r2")
        options = vars(parser.parse_args(list(args)))
        commande.handle(**options)
    return sortie.getvalue()


class NettoyerMarqueR2Tests(SimpleTestCase):
    def setUp(self):
        self.seau = FauxSeau(
            {
                MD: "# Titre\n\nLa Belle Copie — copie IA\n\nCorps.\n".encode(),
                PROPRE: b"# Rien a changer\n\nUne belle copie de concours.\n",
            }
        )

    def test_dry_run_n_ecrit_rien(self):
        sortie = _lancer(self.seau, "--dry-run")
        self.assertIn(f"[dry] réécrire {MD}", sortie)
        self.assertEqual(self.seau.ecritures, [])
        self.assertEqual(self.seau.copies, [])
        self.assertNotIn("secret", sortie)

    def test_sauvegarde_puis_reecrit_seulement_les_objets_marques(self):
        _lancer(self.seau)
        self.assertEqual(self.seau.copies, [(MD, f"sauvegarde/2026-11-09/{MD}")])
        self.assertEqual(self.seau.ecritures, [MD])
        self.assertEqual(self.seau.objets[MD].decode(), "# Titre\n\nCopie IA\n\nCorps.\n")
        self.assertIn(b"La Belle Copie", self.seau.objets[f"sauvegarde/2026-11-09/{MD}"])

    def test_relance_idempotente_sans_ecraser_la_sauvegarde(self):
        _lancer(self.seau)
        sauvegarde = self.seau.objets[f"sauvegarde/2026-11-09/{MD}"]
        self.seau.ecritures.clear()
        _lancer(self.seau)
        self.assertEqual(self.seau.ecritures, [])
        self.assertEqual(self.seau.objets[f"sauvegarde/2026-11-09/{MD}"], sauvegarde)

    def test_pdf_marque_sans_remplacement_est_signale(self):
        self.seau.objets[PDF] = b"%PDF-1.5 /Author (La Belle Copie) %%EOF"
        with patch(f"{BASE}.texte_pdf", return_value=""):
            sortie = _lancer(self.seau)
        self.assertIn(f"à recompiler (aucun PDF propre fourni) : {PDF}", sortie)
        self.assertNotIn(PDF, self.seau.ecritures)

    def test_pdf_remplace_par_la_version_recompilee(self):
        self.seau.objets[PDF] = b"%PDF-1.5 /Author (La Belle Copie) %%EOF"
        with TemporaryDirectory() as d:
            dossier = Path(d)
            pdf = dossier / "copie_mines-ponts_mp_maths-2_2026_claude-code_latex.pdf"
            pdf.write_bytes(b"%PDF-1.5 propre %%EOF")
            pdf.with_suffix(".meta.json").write_text(
                json.dumps(
                    {
                        "epreuve": {
                            "concours": "Mines-Ponts",
                            "filiere": "MP",
                            "matiere": "Maths 2",
                            "annee": 2026,
                        },
                        "modele": {"provider": "claude-code"},
                    }
                )
            )
            with patch(f"{BASE}.texte_pdf", return_value=""):
                _lancer(self.seau, "--pdf-dir", str(dossier))
        self.assertIn(PDF, self.seau.ecritures)
        self.assertEqual(self.seau.objets[PDF], b"%PDF-1.5 propre %%EOF")
        self.assertIn(f"sauvegarde/2026-11-09/{PDF}", self.seau.objets)

    def test_marque_irreductible_fait_echouer_sans_ecrire(self):
        self.seau.objets[MD] = b"Belle Copie"
        with self.assertRaises(CommandError):
            _lancer(self.seau)
        self.assertEqual(self.seau.ecritures, [])


class CorrespondanceTests(SimpleTestCase):
    def test_epreuve_commune_et_cle_plate(self):
        r = Remplacement("mines-ponts_mp-mpi-pc-psi_francais_2026", "claude-code", Path("x.pdf"))
        cle = "copies/mines-ponts/mpi/francais/2026/claude-code.pdf"
        self.assertEqual(remplacement_pour(cle, [r]), r)
        self.assertIsNone(remplacement_pour("copies/mines-ponts/mpi/francais/2026/opus.pdf", [r]))
        plate = "copies/mines-ponts_mp-mpi-pc-psi_francais_2026.pdf"
        self.assertEqual(remplacement_pour(plate, [r]), r)

    def test_index_vide_sans_dossier(self):
        self.assertEqual(indexer_remplacements(None), [])
