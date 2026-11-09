"""Retire la marque des objets publiés sur R2 (copies IA), avec sauvegarde.

Pour chaque objet du préfixe (``copies/`` par défaut) :

- texte (``.md``, ``.markdown``, ``.tex``) qui contient la marque : réécrit par
  ``bellecopie.export.sans_marque.retirer_marque`` ;
- PDF dont le texte ou les métadonnées contiennent la marque : remplacé par le PDF
  recompilé de ``--pdf-dir`` (``copie_<slug>_<variante>_latex.pdf`` et sa méta),
  s'il existe. Sinon l'objet est signalé « à recompiler » et laissé tel quel.

Avant toute réécriture, l'original est copié sous ``<sauvegarde>/<clé>`` (jamais
écrasé si une sauvegarde existe déjà). Seuls les objets qui portent la marque sont
touchés. Aucun secret n'est affiché. ``--dry-run`` liste le plan sans rien écrire.

    python manage.py nettoyer_marque_r2 --dry-run
    python manage.py nettoyer_marque_r2 --pdf-dir data/generated/copies
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from bellecopie.export.sans_marque import contient_marque, retirer_marque
from catalog.document_store import client_s3, parametres_r2
from catalog.sync_r2 import ListeInutilisable, lire_prefixe

SAUVEGARDE = "sauvegarde/2026-11-09"
_TEXTE = {".md": "text/markdown; charset=utf-8", ".markdown": "text/markdown; charset=utf-8"}
_TEXTE[".tex"] = "text/plain; charset=utf-8"
_MARQUE_BINAIRE = re.compile(rb"Belle\s*Copie|labellecopie")


@dataclass(frozen=True)
class Remplacement:
    """PDF recompilé disponible localement pour une épreuve et une variante."""

    slug: str
    variante: str
    chemin: Path


def texte_pdf(donnees: bytes) -> str:
    """Texte et métadonnées d'un PDF (pdftotext, pdfinfo). Vide si les outils manquent."""
    morceaux: list[str] = []
    with tempfile.TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "doc.pdf"
        chemin.write_bytes(donnees)
        for outil, args in (("pdftotext", [str(chemin), "-"]), ("pdfinfo", [str(chemin)])):
            if shutil.which(outil) is None:
                continue
            res = subprocess.run(
                [outil, *args], capture_output=True, text=True, timeout=120, check=False
            )
            morceaux.append(res.stdout)
    return "\n".join(morceaux)


def pdf_contient_marque(donnees: bytes) -> bool:
    if _MARQUE_BINAIRE.search(donnees):
        return True
    return contient_marque(texte_pdf(donnees))


def indexer_remplacements(dossier: Path | None) -> list[Remplacement]:
    """PDF recompilés de ``dossier`` (méta jumelle ``.meta.json`` obligatoire)."""
    from bellecopie.corpus.index import slug as slug_canonique

    if dossier is None or not dossier.is_dir():
        return []
    trouves = []
    for pdf in sorted(dossier.glob("copie_*.pdf")):
        meta_path = pdf.with_suffix(".meta.json")
        if not meta_path.is_file():
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            ep = meta["epreuve"]
            sg = slug_canonique(ep["concours"], ep["filiere"], ep["matiere"], int(ep["annee"]))
            variante = str((meta.get("modele") or {}).get("provider") or "")
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            continue
        trouves.append(Remplacement(slug=sg, variante=variante, chemin=pdf))
    return trouves


def remplacement_pour(cle: str, remplacements: list[Remplacement]) -> Remplacement | None:
    """Le PDF recompilé qui correspond à la clé ``copies/…``, ou None.

    Clé hiérarchique ``copies/<concours>/<filière>/<matière>/<année>/<variante>.pdf`` :
    même concours, matière, année et variante ; la filière de la clé est celle de
    l'épreuve ou l'une des filières d'une épreuve commune (``mp-mpi-pc-psi``).
    Clé plate ``copies/<slug>.pdf`` : même slug.
    """
    morceaux = cle.removesuffix(".pdf").split("/")
    if len(morceaux) == 2:
        return next((r for r in remplacements if r.slug == morceaux[1]), None)
    if len(morceaux) != 6:
        return None
    _, concours, filiere, matiere, annee, variante = morceaux
    for r in remplacements:
        parts = r.slug.split("_")
        if len(parts) != 4 or r.variante != variante:
            continue
        c, f, m, a = parts
        if (c, m, a) == (concours, matiere, annee) and (f == filiere or filiere in f.split("-")):
            return r
    return None


class Command(BaseCommand):
    help = "Retire la marque des copies publiées sur R2 (sauvegarde puis réécriture)."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--prefixe", default="copies/", help="préfixe à parcourir")
        parser.add_argument("--sauvegarde", default=SAUVEGARDE, help="préfixe des sauvegardes")
        parser.add_argument("--pdf-dir", type=Path, default=None, help="PDF recompilés")
        parser.add_argument("--dry-run", action="store_true", help="affiche le plan sans écrire")

    def handle(self, *args, **options) -> None:
        prefixe = options["prefixe"].strip("/") + "/"
        sauvegarde = options["sauvegarde"].strip("/")
        if not sauvegarde or prefixe.startswith(sauvegarde + "/"):
            raise CommandError("préfixe de sauvegarde invalide")
        params = parametres_r2()
        client = client_s3(
            endpoint_url=params["endpoint_url"],
            access_key_id=params["access_key_id"],
            secret_access_key=params["secret_access_key"],
        )
        bucket = params["bucket"]
        try:
            cles = sorted(lire_prefixe(client, bucket, prefixe.rstrip("/")))
        except ListeInutilisable as exc:
            raise CommandError(f"liste inutilisable ({exc}) : rien n'est écrit") from exc
        remplacements = indexer_remplacements(options["pdf_dir"])
        dry = options["dry_run"]
        compte = {"examinés": 0, "réécrits": 0, "à recompiler": 0, "restes": 0}

        for cle in cles:
            ext = Path(cle).suffix.lower()
            if ext not in _TEXTE and ext != ".pdf":
                continue
            compte["examinés"] += 1
            objet = client.get_object(Bucket=bucket, Key=cle)
            donnees = objet["Body"].read()
            type_contenu = objet.get("ContentType") or _TEXTE.get(ext, "application/pdf")
            if ext in _TEXTE:
                texte = donnees.decode("utf-8", errors="replace")
                if not contient_marque(texte):
                    continue
                propre = retirer_marque(texte)
                if contient_marque(propre):
                    compte["restes"] += 1
                    self.stdout.write(f"marque restante après nettoyage, non écrit : {cle}")
                    continue
                nouveau = propre.encode("utf-8")
            else:
                if not pdf_contient_marque(donnees):
                    continue
                r = remplacement_pour(cle, remplacements)
                if r is None:
                    compte["à recompiler"] += 1
                    self.stdout.write(f"à recompiler (aucun PDF propre fourni) : {cle}")
                    continue
                nouveau = r.chemin.read_bytes()
                if pdf_contient_marque(nouveau):
                    compte["restes"] += 1
                    self.stdout.write(f"PDF de remplacement encore marqué, non écrit : {cle}")
                    continue
            cible_sauvegarde = f"{sauvegarde}/{cle}"
            self.stdout.write(
                f"{'[dry] ' if dry else ''}réécrire {cle} ({len(donnees)} → {len(nouveau)} o), "
                f"sauvegarde {cible_sauvegarde}"
            )
            compte["réécrits"] += 1
            if dry:
                continue
            if not self._existe(client, bucket, cible_sauvegarde):
                client.copy_object(
                    Bucket=bucket,
                    Key=cible_sauvegarde,
                    CopySource={"Bucket": bucket, "Key": cle},
                )
            client.put_object(Bucket=bucket, Key=cle, Body=nouveau, ContentType=type_contenu)

        bilan = ", ".join(f"{k} {v}" for k, v in compte.items())
        self.stdout.write(f"{'Dry-run' if dry else 'Terminé'} : {bilan}.")
        if compte["restes"]:
            raise CommandError("des objets portent encore la marque (voir ci-dessus)")

    @staticmethod
    def _existe(client, bucket: str, cle: str) -> bool:
        try:
            client.head_object(Bucket=bucket, Key=cle)
        except Exception:
            return False
        return True
