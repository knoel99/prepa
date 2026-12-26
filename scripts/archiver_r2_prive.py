"""Archive dans le bucket R2 privé les PDF d'annales encore présents dans les tags
archive/*, plus les revues revue_*.md du répertoire de travail.

    python scripts/archiver_r2_prive.py --inventaire
    python scripts/archiver_r2_prive.py --archiver
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

PREFIXE_ANNALES = "data/sources/annales/"
PREFIXE_CLE_PDF = "archive-git-annales/"
PREFIXE_CLE_REVUE = "archive-git-revues/"
CLE_MANIFESTE = "archive-git-manifest.json"
MOTIF_COMPTE = re.compile(r"^[a-f0-9]{32}$")
VARIABLES_ENDPOINT = ("R2_ARCHIVES_ENDPOINT", "R2_ENDPOINT_URL", "R2_ENDPOINT")


@dataclass(frozen=True)
class PdfArchive:
    chemin: str
    blob_git: str
    sha256: str
    octets: int
    tags: tuple[str, ...]
    cle: str


@dataclass(frozen=True)
class RevueArchive:
    nom: str
    sha256: str
    octets: int
    cle: str


@dataclass(frozen=True)
class Inventaire:
    tags: tuple[str, ...]
    pdfs: tuple[PdfArchive, ...]
    revues: tuple[RevueArchive, ...]


@dataclass(frozen=True)
class ConfigR2:
    bucket: str
    endpoint_url: str
    access_key_id: str
    secret_access_key: str


@dataclass(frozen=True)
class RecuDepot:
    cle: str
    statut: int
    etag: str


@dataclass(frozen=True)
class Bilan:
    pdfs_attendus: int
    pdfs_presents: int
    revues_attendues: int
    revues_presentes: int
    manifeste_present: bool
    manquants: tuple[str, ...]
    mode_verification: str


def empreinte(contenu: bytes) -> str:
    return hashlib.sha256(contenu).hexdigest()


def executer_git(depot: Path, *arguments: str, binaire: bool = False) -> str | bytes:
    try:
        resultat = subprocess.run(
            ["git", *arguments],
            cwd=depot,
            check=True,
            capture_output=True,
            text=not binaire,
        )
    except FileNotFoundError as erreur:
        raise ValueError("git introuvable") from erreur
    except subprocess.CalledProcessError as erreur:
        raise ValueError("commande git en échec") from erreur
    return resultat.stdout


def valider_relatif(chemin: str) -> None:
    if not chemin or "\\" in chemin:
        raise ValueError(f"chemin invalide : {chemin}")
    posix = PurePosixPath(chemin)
    if posix.is_absolute() or chemin.startswith("/"):
        raise ValueError(f"chemin absolu refusé : {chemin}")
    if ".." in posix.parts:
        raise ValueError(f"traversée de chemin refusée : {chemin}")


def chemin_pdf_relatif(chemin_git: str) -> str | None:
    if not chemin_git.startswith(PREFIXE_ANNALES):
        return None
    relatif = chemin_git[len(PREFIXE_ANNALES) :]
    if not relatif.lower().endswith(".pdf"):
        return None
    valider_relatif(relatif)
    return relatif


def lister_tags_archive(depot: Path) -> tuple[str, ...]:
    sortie = executer_git(depot, "tag", "-l", "archive/*")
    assert isinstance(sortie, str)
    return tuple(sorted(tag for tag in sortie.splitlines() if tag))


def pdfs_du_tag(depot: Path, tag: str) -> list[tuple[str, str]]:
    sortie = executer_git(
        depot, "ls-tree", "-r", "-z", "-l", tag, "--", "data/sources/annales", binaire=True
    )
    assert isinstance(sortie, bytes)
    trouves: list[tuple[str, str]] = []
    for entree in sortie.split(b"\0"):
        if not entree:
            continue
        meta, chemin_brut = entree.split(b"\t", 1)
        parties = meta.split()
        if len(parties) < 3 or parties[1] != b"blob":
            continue
        chemin = chemin_pdf_relatif(chemin_brut.decode("utf-8"))
        if chemin is None:
            continue
        trouves.append((chemin, parties[2].decode("ascii")))
    return trouves


def lire_blob(depot: Path, blob: str) -> bytes:
    contenu = executer_git(depot, "cat-file", "blob", blob, binaire=True)
    assert isinstance(contenu, bytes)
    return contenu


def inventorier_pdfs(depot: Path, tags: tuple[str, ...]) -> tuple[PdfArchive, ...]:
    par_chemin: dict[str, tuple[str, set[str]]] = {}
    for tag in tags:
        for chemin, blob in pdfs_du_tag(depot, tag):
            connu = par_chemin.get(chemin)
            if connu is None:
                par_chemin[chemin] = (blob, {tag})
                continue
            blob_connu, tags_connus = connu
            if blob_connu != blob:
                raise ValueError(f"PDF {chemin} : blobs git distincts selon les tags archive/*")
            tags_connus.add(tag)
    cache: dict[str, tuple[str, int]] = {}
    pdfs: list[PdfArchive] = []
    for chemin in sorted(par_chemin):
        blob, tags_pdf = par_chemin[chemin]
        if blob not in cache:
            contenu = lire_blob(depot, blob)
            cache[blob] = (empreinte(contenu), len(contenu))
        sha256, octets = cache[blob]
        pdfs.append(
            PdfArchive(
                chemin=chemin,
                blob_git=blob,
                sha256=sha256,
                octets=octets,
                tags=tuple(sorted(tags_pdf)),
                cle=f"{PREFIXE_CLE_PDF}{chemin}",
            )
        )
    return tuple(pdfs)


def inventorier_revues(depot: Path) -> tuple[RevueArchive, ...]:
    dossier = depot / "data" / "generated" / "corriges"
    if not dossier.is_dir():
        return ()
    revues: list[RevueArchive] = []
    for fichier in sorted(dossier.glob("revue_*.md")):
        if not fichier.is_file() or fichier.parent != dossier:
            continue
        valider_relatif(fichier.name)
        contenu = fichier.read_bytes()
        revues.append(
            RevueArchive(
                nom=fichier.name,
                sha256=empreinte(contenu),
                octets=len(contenu),
                cle=f"{PREFIXE_CLE_REVUE}{fichier.name}",
            )
        )
    return tuple(revues)


def inventorier(depot: Path) -> Inventaire:
    tags = lister_tags_archive(depot)
    return Inventaire(
        tags=tags,
        pdfs=inventorier_pdfs(depot, tags),
        revues=inventorier_revues(depot),
    )


def comptes_inventaire(inventaire: Inventaire) -> dict[str, int]:
    return {
        "tags": len(inventaire.tags),
        "pdfs": len(inventaire.pdfs),
        "revues": len(inventaire.revues),
        "octets_pdfs": sum(pdf.octets for pdf in inventaire.pdfs),
        "octets_revues": sum(revue.octets for revue in inventaire.revues),
    }


def resoudre_endpoint(env: Mapping[str, str] | None = None) -> str:
    source = os.environ if env is None else env
    for nom in VARIABLES_ENDPOINT:
        valeur = (source.get(nom) or "").strip()
        if valeur:
            return valeur
    compte = (source.get("R2_ACCOUNT_ID") or "").strip()
    if MOTIF_COMPTE.fullmatch(compte):
        return f"https://{compte}.r2.cloudflarestorage.com"
    return ""


def lire_config_r2(env: Mapping[str, str] | None = None) -> ConfigR2:
    source = os.environ if env is None else env
    bucket = (source.get("R2_ARCHIVES_BUCKET") or "").strip()
    endpoint = resoudre_endpoint(source)
    identifiant = (source.get("R2_ARCHIVES_ACCESS_KEY_ID") or "").strip()
    secret = (source.get("R2_ARCHIVES_SECRET_ACCESS_KEY") or "").strip()
    manques = [
        nom
        for nom, valeur in (
            ("R2_ARCHIVES_BUCKET", bucket),
            ("endpoint R2", endpoint),
            ("R2_ARCHIVES_ACCESS_KEY_ID", identifiant),
            ("R2_ARCHIVES_SECRET_ACCESS_KEY", secret),
        )
        if not valeur
    ]
    if manques:
        raise ValueError("configuration R2 incomplète : " + ", ".join(manques))
    return ConfigR2(
        bucket=bucket,
        endpoint_url=endpoint,
        access_key_id=identifiant,
        secret_access_key=secret,
    )


def ouvrir_client(config: ConfigR2):
    import boto3
    from botocore.config import Config

    return boto3.client(
        "s3",
        endpoint_url=config.endpoint_url,
        region_name="auto",
        aws_access_key_id=config.access_key_id,
        aws_secret_access_key=config.secret_access_key,
        config=Config(
            signature_version="s3v4",
            request_checksum_calculation="when_required",
            response_checksum_validation="when_required",
        ),
    )


def reponse_s3(erreur: BaseException) -> dict | None:
    reponse = getattr(erreur, "response", None)
    return reponse if isinstance(reponse, dict) else None


def code_et_statut(erreur: BaseException) -> tuple[str, int | None]:
    reponse = reponse_s3(erreur) or {}
    code = str((reponse.get("Error") or {}).get("Code", ""))
    statut = (reponse.get("ResponseMetadata") or {}).get("HTTPStatusCode")
    return code, statut if isinstance(statut, int) else None


def objet_absent(erreur: BaseException) -> bool:
    code, statut = code_et_statut(erreur)
    return code in {"404", "NoSuchKey", "NotFound"} or statut == 404


def acces_interdit(erreur: BaseException) -> bool:
    code, statut = code_et_statut(erreur)
    return code in {"403", "AccessDenied", "Forbidden"} or statut == 403


def valeurs_sensibles(env: Mapping[str, str] | None = None) -> tuple[str, ...]:
    source = os.environ if env is None else env
    valeurs = []
    for nom in (
        "R2_ARCHIVES_SECRET_ACCESS_KEY",
        "R2_ARCHIVES_ACCESS_KEY_ID",
        "R2_ARCHIVES_ENDPOINT",
        "R2_ENDPOINT_URL",
        "R2_ENDPOINT",
        "R2_ACCOUNT_ID",
        "AWS_SECRET_ACCESS_KEY",
        "AWS_ACCESS_KEY_ID",
    ):
        valeur = (source.get(nom) or "").strip()
        if len(valeur) >= 4:
            valeurs.append(valeur)
    return tuple(sorted(set(valeurs), key=len, reverse=True))


def assainir(texte: str, env: Mapping[str, str] | None = None) -> str:
    propre = texte
    for valeur in valeurs_sensibles(env):
        propre = propre.replace(valeur, "[secret]")
    propre = re.sub(r"https?://[^\s]+", "[endpoint]", propre)
    propre = re.sub(r"\b[a-f0-9]{32}\b", "[secret]", propre)
    return propre


def journaliser_erreur_s3(operation: str, erreur: BaseException) -> None:
    reponse = reponse_s3(erreur) or {}
    details = reponse.get("Error") or {}
    code, statut = code_et_statut(erreur)
    message = assainir(str(details.get("Message") or ""))
    print(
        "erreur R2 : "
        f"operation={operation} "
        f"HTTPStatusCode={statut if statut is not None else ''} "
        f"Error.Code={code} "
        f"Error.Message={message}",
        file=sys.stderr,
    )


def appeler_s3(operation: str, appel):
    try:
        return appel()
    except Exception as erreur:
        if reponse_s3(erreur) is not None and not objet_absent(erreur):
            journaliser_erreur_s3(operation, erreur)
        raise


def tete_objet(client, bucket: str, cle: str) -> dict | None:
    try:
        return appeler_s3("head_object", lambda: client.head_object(Bucket=bucket, Key=cle))
    except Exception as erreur:
        if objet_absent(erreur):
            return None
        raise


def recu_depuis_put(cle: str, reponse: object) -> RecuDepot:
    if not isinstance(reponse, dict):
        raise ValueError(f"réponse put_object inattendue pour {cle}")
    statut = (reponse.get("ResponseMetadata") or {}).get("HTTPStatusCode")
    etag = str(reponse.get("ETag") or "").strip()
    if statut != 200 or not etag:
        raise ValueError(f"confirmation put_object incomplète pour {cle}")
    return RecuDepot(cle=cle, statut=statut, etag=etag)


def deposer(
    client, bucket: str, cle: str, contenu: bytes, type_contenu: str, sha256: str
) -> RecuDepot:
    reponse = appeler_s3(
        "put_object",
        lambda: client.put_object(
            Bucket=bucket,
            Key=cle,
            Body=contenu,
            ContentType=type_contenu,
            Metadata={"sha256": sha256},
        ),
    )
    return recu_depuis_put(cle, reponse)


def contenu_pdf(depot: Path, pdf: PdfArchive) -> bytes:
    contenu = lire_blob(depot, pdf.blob_git)
    if empreinte(contenu) != pdf.sha256 or len(contenu) != pdf.octets:
        raise ValueError(f"contenu inattendu pour {pdf.chemin}")
    return contenu


def contenu_revue(depot: Path, revue: RevueArchive) -> bytes:
    chemin = depot / "data" / "generated" / "corriges" / revue.nom
    contenu = chemin.read_bytes()
    if empreinte(contenu) != revue.sha256 or len(contenu) != revue.octets:
        raise ValueError(f"contenu inattendu pour {revue.nom}")
    return contenu


def horodatage_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def manifeste_json(inventaire: Inventaire, genere_le: str) -> bytes:
    payload = {
        "genere_le": genere_le,
        "tags": list(inventaire.tags),
        "pdfs": [
            {
                "chemin": pdf.chemin,
                "sha256": pdf.sha256,
                "octets": pdf.octets,
                "tags": list(pdf.tags),
                "cle": pdf.cle,
            }
            for pdf in inventaire.pdfs
        ],
        "revues": [
            {
                "nom": revue.nom,
                "sha256": revue.sha256,
                "octets": revue.octets,
                "cle": revue.cle,
            }
            for revue in inventaire.revues
        ],
    }
    return (json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def objet_inchange(client, bucket: str, cle: str, octets: int, sha256: str) -> bool:
    try:
        tete = tete_objet(client, bucket, cle)
    except Exception as erreur:
        if acces_interdit(erreur):
            return False
        raise
    if tete is None:
        return False
    meta = {
        str(cle_meta).lower(): valeur for cle_meta, valeur in (tete.get("Metadata") or {}).items()
    }
    return tete.get("ContentLength") == octets and meta.get("sha256") == sha256


def deposer_si_besoin(
    client,
    bucket: str,
    cle: str,
    contenu: bytes,
    type_contenu: str,
    sha256: str,
) -> RecuDepot | None:
    if objet_inchange(client, bucket, cle, len(contenu), sha256):
        return None
    return deposer(client, bucket, cle, contenu, type_contenu, sha256)


def archiver(depot: Path, inventaire: Inventaire, client, bucket: str) -> tuple[RecuDepot, ...]:
    recus: list[RecuDepot] = []
    for pdf in inventaire.pdfs:
        recu = deposer_si_besoin(
            client,
            bucket,
            pdf.cle,
            contenu_pdf(depot, pdf),
            "application/pdf",
            pdf.sha256,
        )
        if recu is not None:
            recus.append(recu)
    for revue in inventaire.revues:
        recu = deposer_si_besoin(
            client,
            bucket,
            revue.cle,
            contenu_revue(depot, revue),
            "text/markdown",
            revue.sha256,
        )
        if recu is not None:
            recus.append(recu)
    manifeste = manifeste_json(inventaire, horodatage_utc())
    recus.append(
        deposer(client, bucket, CLE_MANIFESTE, manifeste, "application/json", empreinte(manifeste))
    )
    return tuple(recus)


def lister_cles(client, bucket: str, prefixe: str) -> list[str]:
    cles: list[str] = []
    jeton: str | None = None
    while True:
        arguments: dict[str, str] = {"Bucket": bucket, "Prefix": prefixe}
        if jeton:
            arguments["ContinuationToken"] = jeton
        page = appeler_s3(
            "list_objects_v2",
            lambda args=arguments: client.list_objects_v2(**args),
        )
        for objet in page.get("Contents") or []:
            cles.append(objet["Key"])
        if not page.get("IsTruncated"):
            return cles
        jeton = page.get("NextContinuationToken")
        if not jeton:
            return cles


def cles_attendues(inventaire: Inventaire) -> tuple[set[str], set[str]]:
    return (
        {pdf.cle for pdf in inventaire.pdfs},
        {revue.cle for revue in inventaire.revues},
    )


def bilan_depuis_cles(
    inventaire: Inventaire,
    cles_pdf: set[str],
    cles_revue: set[str],
    manifeste_present: bool,
    mode: str,
) -> tuple[Bilan, tuple[str, ...]]:
    attendus_pdf, attendus_revue = cles_attendues(inventaire)
    manquants = tuple(sorted((attendus_pdf - cles_pdf) | (attendus_revue - cles_revue)))
    extras = tuple(sorted((cles_pdf - attendus_pdf) | (cles_revue - attendus_revue)))
    bilan = Bilan(
        pdfs_attendus=len(attendus_pdf),
        pdfs_presents=len(cles_pdf),
        revues_attendues=len(attendus_revue),
        revues_presentes=len(cles_revue),
        manifeste_present=manifeste_present,
        manquants=manquants,
        mode_verification=mode,
    )
    return bilan, extras


def manifeste_present_par_tete(client, bucket: str) -> bool | None:
    try:
        return tete_objet(client, bucket, CLE_MANIFESTE) is not None
    except Exception as erreur:
        if acces_interdit(erreur):
            return None
        raise


def verifier_par_liste(
    client, bucket: str, inventaire: Inventaire
) -> tuple[Bilan, tuple[str, ...]]:
    cles_pdf = set(lister_cles(client, bucket, PREFIXE_CLE_PDF))
    cles_revue = set(lister_cles(client, bucket, PREFIXE_CLE_REVUE))
    manifeste = manifeste_present_par_tete(client, bucket)
    if manifeste is None:
        manifeste = CLE_MANIFESTE in set(lister_cles(client, bucket, CLE_MANIFESTE))
        mode = "list_objects_v2"
    else:
        mode = "list_objects_v2 + head_object"
    return bilan_depuis_cles(inventaire, cles_pdf, cles_revue, manifeste, mode)


def verifier_par_tete(client, bucket: str, inventaire: Inventaire) -> tuple[Bilan, tuple[str, ...]]:
    attendus_pdf, attendus_revue = cles_attendues(inventaire)
    cles_pdf = {cle for cle in attendus_pdf if tete_objet(client, bucket, cle) is not None}
    cles_revue = {cle for cle in attendus_revue if tete_objet(client, bucket, cle) is not None}
    manifeste = tete_objet(client, bucket, CLE_MANIFESTE) is not None
    return bilan_depuis_cles(inventaire, cles_pdf, cles_revue, manifeste, "head_object")


def recu_confirme(recu: RecuDepot) -> bool:
    return recu.statut == 200 and bool(recu.etag)


def verifier_par_recus(
    inventaire: Inventaire, recus: tuple[RecuDepot, ...]
) -> tuple[Bilan, tuple[str, ...]]:
    confirmes = {recu.cle for recu in recus if recu_confirme(recu)}
    attendus_pdf, attendus_revue = cles_attendues(inventaire)
    return bilan_depuis_cles(
        inventaire,
        attendus_pdf & confirmes,
        attendus_revue & confirmes,
        CLE_MANIFESTE in confirmes,
        "reçus put_object",
    )


def verifier(
    client,
    bucket: str,
    inventaire: Inventaire,
    recus: tuple[RecuDepot, ...] = (),
) -> tuple[Bilan, tuple[str, ...]]:
    try:
        return verifier_par_liste(client, bucket, inventaire)
    except Exception as erreur:
        if not acces_interdit(erreur):
            raise
    try:
        return verifier_par_tete(client, bucket, inventaire)
    except Exception as erreur:
        if not acces_interdit(erreur):
            raise
    return verifier_par_recus(inventaire, recus)


def bilan_ok(bilan: Bilan, extras: tuple[str, ...]) -> bool:
    return (
        not bilan.manquants
        and not extras
        and bilan.manifeste_present
        and bilan.pdfs_presents == bilan.pdfs_attendus
        and bilan.revues_presentes == bilan.revues_attendues
    )


def texte_bilan(bilan: Bilan, extras: tuple[str, ...] = ()) -> str:
    lignes = [
        "## Archivage R2 privé",
        "",
        f"- PDF attendus : {bilan.pdfs_attendus}",
        f"- PDF présents : {bilan.pdfs_presents}",
        f"- Revues attendues : {bilan.revues_attendues}",
        f"- Revues présentes : {bilan.revues_presentes}",
        f"- Manifeste : {'présent' if bilan.manifeste_present else 'absent'}",
        f"- Vérification : {bilan.mode_verification}",
    ]
    if bilan.manquants:
        lignes.append("- Manquants :")
        lignes.extend(f"  - `{cle}`" for cle in bilan.manquants)
    else:
        lignes.append("- Manquants : aucun")
    if extras:
        lignes.append("- Objets en trop :")
        lignes.extend(f"  - `{cle}`" for cle in extras)
    lignes.append("")
    return "\n".join(lignes)


def publier_bilan(texte: str) -> None:
    texte = texte if texte.endswith("\n") else texte + "\n"
    print(texte, end="")
    chemin = os.environ.get("GITHUB_STEP_SUMMARY")
    if chemin:
        with Path(chemin).open("a", encoding="utf-8") as flux:
            flux.write(texte)


def construire_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    groupe = parser.add_mutually_exclusive_group(required=True)
    groupe.add_argument(
        "--inventaire",
        action="store_true",
        help="Affiche les comptes JSON, sans accès R2",
    )
    groupe.add_argument(
        "--archiver",
        action="store_true",
        help="Envoie les objets vers R2, écrit le manifeste et vérifie",
    )
    parser.add_argument(
        "--depot",
        type=Path,
        default=Path.cwd(),
        help="Racine du dépôt git (défaut : répertoire courant)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = construire_parser().parse_args(argv)
    depot = args.depot.resolve()
    if args.inventaire:
        try:
            inventaire = inventorier(depot)
        except (OSError, ValueError) as erreur:
            print(f"inventaire impossible : {erreur}", file=sys.stderr)
            return 1
        print(json.dumps(comptes_inventaire(inventaire), ensure_ascii=False))
        return 0
    try:
        config = lire_config_r2()
        inventaire = inventorier(depot)
        if not inventaire.tags or not inventaire.pdfs or not inventaire.revues:
            raise ValueError(
                "inventaire incomplet : tags archive/*, PDF d'annales et revues requis"
            )
        client = ouvrir_client(config)
        recus = archiver(depot, inventaire, client, config.bucket)
        bilan, extras = verifier(client, config.bucket, inventaire, recus)
    except (OSError, ValueError) as erreur:
        print(str(erreur), file=sys.stderr)
        return 1
    except Exception as erreur:
        if reponse_s3(erreur) is None:
            print(f"erreur R2 : {type(erreur).__name__}", file=sys.stderr)
        return 1
    publier_bilan(texte_bilan(bilan, extras))
    return 0 if bilan_ok(bilan, extras) else 1


if __name__ == "__main__":
    raise SystemExit(main())
