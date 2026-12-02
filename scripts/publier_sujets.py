"""Vérifie un lot approuvé de sujets, puis archive les originaux et publie les aperçus."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import zlib
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urldefrag, urlsplit
from zipfile import BadZipFile

from collecter_manifeste import TAILLE_MAX, Collecteur

MOTIF_SLUG = re.compile(r"[a-z0-9][a-z0-9_.-]{0,159}")
MOTIF_SHA = re.compile(r"[a-f0-9]{64}")


def empreinte(contenu: bytes) -> str:
    return hashlib.sha256(contenu).hexdigest()


def lire_lot(chemin: Path) -> list[dict]:
    lot = json.loads(chemin.read_text(encoding="utf-8"))
    valider_lot(lot)
    return lot


def valider_lot(lot: list[dict], *, verifier_empreinte: bool = True) -> None:
    slugs = set()
    for document in lot:
        url = urlsplit(document["source"])
        lien_licence = document.get("licence")
        licence = urlsplit(lien_licence or "")
        autorisation = document.get("autorisation", "").strip()
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError("source HTTPS officielle requise")
        if lien_licence and (licence.scheme != "https" or not licence.hostname):
            raise ValueError("lien de licence HTTPS requis")
        if not document["attribution"] or not (lien_licence or autorisation):
            raise ValueError("attribution et licence ou autorisation requises")
        empreinte_attendue = document.get("sha256")
        if (verifier_empreinte or empreinte_attendue is not None) and (
            not isinstance(empreinte_attendue, str) or not MOTIF_SHA.fullmatch(empreinte_attendue)
        ):
            raise ValueError("empreinte SHA-256 attendue")
        page = document.get("page_apercu")
        if type(document["archiver"]) is not bool or (
            page is not None and (type(page) is not int or page < 1)
        ):
            raise ValueError("archivage booléen et numéro de page positif attendus")
        if not document["archiver"] and not document.get("page_apercu"):
            raise ValueError("aucune opération autorisée pour ce document")
        if document.get("cadre") is not None and "/by-nc-nd/" in licence.path:
            raise ValueError("les aperçus CC BY-NC-ND doivent conserver la page entière")
        if not document["slugs"]:
            raise ValueError("au moins une fiche requise")
        for slug in document["slugs"]:
            if not MOTIF_SLUG.fullmatch(slug) or ".." in slug or slug in slugs:
                raise ValueError(f"slug invalide ou en double : {slug}")
            slugs.add(slug)


def telecharger_pdf(source: str, collecteur: Collecteur) -> bytes:
    url, membre = urldefrag(source)
    if membre:
        from bellecopie.corpus.download import _telecharger

        if not collecteur.autorise(url):
            raise ValueError("l’accès à l’archive est bloqué")
        with TemporaryDirectory(dir=collecteur.cache) as dossier:
            chemin = Path(dossier) / "sujet.pdf"
            try:
                _telecharger(source, chemin)
            except (BadZipFile, KeyError, zlib.error) as erreur:
                raise ValueError("PDF introuvable ou illisible dans l’archive") from erreur
            with chemin.open("rb") as flux:
                contenu = flux.read(TAILLE_MAX + 1)
    else:
        resultat = collecteur.recuperer(url)
        if resultat.statut != "trouve":
            raise ValueError(resultat.remarque or resultat.statut)
        contenu = resultat.contenu
    if len(contenu) > TAILLE_MAX or not contenu.startswith(b"%PDF"):
        raise ValueError("PDF trop grand ou invalide")
    return contenu


def lire_pdf(document: dict, collecteur: Collecteur) -> bytes:
    sha = document["sha256"]
    chemin = collecteur.cache / f"{sha}.pdf"
    existe = chemin.is_file()
    if existe:
        with chemin.open("rb") as flux:
            contenu = flux.read(TAILLE_MAX + 1)
    else:
        contenu = telecharger_pdf(document["source"], collecteur)
    if len(contenu) > TAILLE_MAX or not contenu.startswith(b"%PDF") or empreinte(contenu) != sha:
        raise ValueError("PDF trop grand, invalide ou différent du fichier approuvé")
    if not existe:
        chemin.write_bytes(contenu)
    return contenu


def vignette(document_pdf, numero: int, cadre: list[float] | None) -> bytes:
    import pymupdf
    from PIL import Image

    page = document_pdf[numero - 1]
    zone = page.rect
    if cadre is not None:
        gauche, haut, droite, bas = cadre
        if not (0 <= gauche < droite <= 1 and 0 <= haut < bas <= 1):
            raise ValueError("cadrage hors page")
        zone = pymupdf.Rect(
            zone.width * gauche, zone.height * haut, zone.width * droite, zone.height * bas
        )
    echelle = min(640 / zone.width, 360 / zone.height)
    pixels = page.get_pixmap(dpi=max(1, int(72 * echelle)), clip=zone, alpha=False)
    image = Image.frombytes("RGB", (pixels.width, pixels.height), pixels.samples)
    image.thumbnail((640, 360), Image.Resampling.LANCZOS)
    fond = Image.new("RGB", (640, 360), "white")
    fond.paste(image, ((640 - image.width) // 2, (360 - image.height) // 2))
    sortie = BytesIO()
    fond.save(sortie, "WEBP", lossless=True, method=6)
    return sortie.getvalue()


def seau(prefixe: str):
    import boto3
    from botocore.config import Config

    nom, endpoint, identifiant, cle = (
        os.environ.get(f"{prefixe}_{suffixe}")
        for suffixe in ("BUCKET", "ENDPOINT", "ACCESS_KEY_ID", "SECRET_ACCESS_KEY")
    )
    if not all((nom, endpoint, identifiant, cle)):
        raise ValueError(f"connexion {prefixe} incomplète")
    client = boto3.client(
        "s3",
        endpoint_url=endpoint,
        region_name="auto",
        aws_access_key_id=identifiant,
        aws_secret_access_key=cle,
        config=Config(
            signature_version="s3v4",
            request_checksum_calculation="when_required",
            response_checksum_validation="when_required",
        ),
    )
    return client, nom


def deposer(destination, cle: str, contenu: bytes, type_contenu: str, *, immutable: bool) -> None:
    from botocore.exceptions import ClientError

    client, nom = destination
    options = {"IfNoneMatch": "*"} if immutable else {}
    try:
        client.put_object(Bucket=nom, Key=cle, Body=contenu, ContentType=type_contenu, **options)
    except ClientError as erreur:
        if erreur.response["ResponseMetadata"]["HTTPStatusCode"] != 412 or not immutable:
            raise
    with client.get_object(Bucket=nom, Key=cle)["Body"] as objet:
        relu = objet.read(len(contenu) + 1)
    if empreinte(relu) != empreinte(contenu):
        raise ValueError(f"empreinte inattendue après relecture de {cle}")


def fabriquer_apercu(contenu: bytes, document: dict) -> bytes | None:
    import pymupdf

    with pymupdf.open(stream=contenu, filetype="pdf") as pdf:
        numero = document.get("page_apercu")
        if pdf.page_count != document["pages"]:
            raise ValueError("nombre de pages inattendu")
        if numero and not 1 <= numero <= pdf.page_count:
            raise ValueError("page d’aperçu hors du document")
        webp = vignette(pdf, numero, document.get("cadre")) if numero else None
    if webp and len(webp) > 512 * 1024:
        raise ValueError("aperçu trop lourd pour le catalogue")
    return webp


def main() -> int:
    from botocore.exceptions import BotoCoreError, ClientError

    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("lot", type=Path)
    options.add_argument("--cache", type=Path, required=True)
    options.add_argument("--vignettes", type=Path)
    options.add_argument("--publier", action="store_true")
    args = options.parse_args()
    lot = lire_lot(args.lot)
    collecteur = Collecteur(args.cache, 1.0, 30.0, 2)
    archives = seau("R2_ARCHIVES") if args.publier and any(d["archiver"] for d in lot) else None
    diffusion = (
        seau("R2_DIFFUSION") if args.publier and any(d.get("page_apercu") for d in lot) else None
    )
    if archives and diffusion and archives[1] == diffusion[1]:
        raise ValueError("les PDF et vignettes doivent cibler deux buckets distincts")
    bilan = {"pdf_archives": 0, "vignettes_publiees": 0, "sources_validees": 0, "erreurs": 0}
    for document in lot:
        try:
            contenu = lire_pdf(document, collecteur)
            webp = fabriquer_apercu(contenu, document)
            bilan["sources_validees"] += 1
            sha = document["sha256"]
            if archives and document["archiver"]:
                cle = f"archives/pdf/{sha}.pdf"
                deposer(archives, cle, contenu, "application/pdf", immutable=True)
                notice = json.dumps(
                    {**document, "cle_pdf": cle, "octets": len(contenu)},
                    ensure_ascii=False,
                    sort_keys=True,
                ).encode()
                deposer(
                    archives,
                    f"archives/provenance/{empreinte(notice)}.json",
                    notice,
                    "application/json",
                    immutable=True,
                )
                bilan["pdf_archives"] += 1
            for slug in document["slugs"]:
                if webp is None:
                    continue
                if args.vignettes:
                    dossier = args.vignettes / "apercus" / "sujets"
                    dossier.mkdir(parents=True, exist_ok=True)
                    (dossier / f"{slug}.webp").write_bytes(webp)
                if diffusion:
                    cle = f"apercus/sujets/{slug}.webp"
                    deposer(diffusion, cle, webp, "image/webp", immutable=False)
                    bilan["vignettes_publiees"] += 1
        except ClientError as erreur:
            code = erreur.response["Error"]["Code"]
            print(f"{document['slugs'][0]} : R2 {code}", file=sys.stderr)
            bilan["erreurs"] += 1
        except (BotoCoreError, OSError, ValueError, RuntimeError) as erreur:
            print(f"{document['slugs'][0]} : {type(erreur).__name__}", file=sys.stderr)
            bilan["erreurs"] += 1
    print(json.dumps(bilan, ensure_ascii=False))
    return int(bilan["erreurs"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
