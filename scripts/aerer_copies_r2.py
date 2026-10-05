"""Aère les Markdown ``copies/`` sur R2 (#144).

Sauvegarde chaque original sous ``backup/aeration-144/<clé>`` avant le premier
remplacement, puis réécrit la clé seulement si l'aération change les octets.
Relit ensuite et vérifie le MD5. N'écrit pas ``annales/`` et saute les clés
protégées. Sans ``--appliquer``, ne fait que compter.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import sys
from pathlib import Path

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

from bellecopie.conversion.aeration import (
    CLES_PROTEGEES,
    AerationIncoherente,
    aerer,
)

_PREFIXE_SAUVEGARDE = "backup/aeration-144/"
_JOURNAL = Path("data/generated/aeration-corriges")
_EXEMPLES = (
    "copies/x-ens/mp/maths-a/2026/opus.md",
    "copies/x-ens/pc/physique-b/2025/claude.md",
)


def _client():
    return boto3.client(
        "s3",
        endpoint_url=os.environ["R2_ENDPOINT_URL"],
        aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
        region_name="auto",
        config=Config(signature_version="s3v4", max_pool_connections=32),
    )


def _seau() -> str:
    return os.environ.get("R2_BUCKET") or os.environ["R2_BUCKET_NAME"]


def _md5(contenu: bytes) -> str:
    return hashlib.md5(contenu).hexdigest()


def _lister(client, seau: str) -> list[str]:
    cles: list[str] = []
    jeton = None
    while True:
        kwargs = {"Bucket": seau, "Prefix": "copies/", "MaxKeys": 1000}
        if jeton:
            kwargs["ContinuationToken"] = jeton
        reponse = client.list_objects_v2(**kwargs)
        for objet in reponse.get("Contents", []):
            cle = objet["Key"]
            if cle.endswith(".md") or cle.endswith(".markdown"):
                cles.append(cle)
        if not reponse.get("IsTruncated"):
            return cles
        jeton = reponse.get("NextContinuationToken")


def _absent(exc: ClientError) -> bool:
    code = str((exc.response.get("Error") or {}).get("Code", ""))
    statut = (exc.response.get("ResponseMetadata") or {}).get("HTTPStatusCode")
    return code in {"404", "NoSuchKey", "NotFound"} or statut == 404


def _sauvegarder(client, seau: str, cle: str, original: bytes) -> None:
    destination = _PREFIXE_SAUVEGARDE + cle
    try:
        client.head_object(Bucket=seau, Key=destination)
    except ClientError as exc:
        if not _absent(exc):
            raise
        client.put_object(
            Bucket=seau,
            Key=destination,
            Body=original,
            ContentType="text/markdown",
        )


def _verifier(client, seau: str, cle: str, attendu: bytes) -> str:
    relu = client.get_object(Bucket=seau, Key=cle)["Body"].read()
    if relu != attendu:
        raise RuntimeError("relecture différente des octets envoyés")
    etag = client.head_object(Bucket=seau, Key=cle)["ETag"].strip('"')
    if etag != _md5(attendu):
        raise RuntimeError(f"ETag {etag} ≠ MD5 {_md5(attendu)}")
    return etag


def traiter(appliquer: bool) -> dict:
    client = _client()
    seau = _seau()
    bilan = {
        "scannes": 0,
        "changes": 0,
        "inchanges": 0,
        "proteges": 0,
        "echecs": 0,
        "cles": [],
    }
    for cle in _lister(client, seau):
        bilan["scannes"] += 1
        if not cle.startswith("copies/") or cle.startswith("annales/"):
            bilan["echecs"] += 1
            bilan["cles"].append({"cle": cle, "statut": "echec", "raison": "hors copies"})
            continue
        if cle in CLES_PROTEGEES:
            bilan["proteges"] += 1
            bilan["cles"].append({"cle": cle, "statut": "protege"})
            continue
        try:
            original = client.get_object(Bucket=seau, Key=cle)["Body"].read()
            texte = original.decode("utf-8")
            nouveau = aerer(texte).encode("utf-8")
        except (UnicodeError, AerationIncoherente, ClientError) as exc:
            bilan["echecs"] += 1
            bilan["cles"].append({"cle": cle, "statut": "echec", "raison": str(exc)})
            continue
        empreinte_avant = _md5(original)
        if nouveau == original:
            bilan["inchanges"] += 1
            bilan["cles"].append({"cle": cle, "statut": "inchange", "md5": empreinte_avant})
            continue
        entree = {
            "cle": cle,
            "statut": "change",
            "md5_avant": empreinte_avant,
            "md5_apres": _md5(nouveau),
        }
        _noter_extrait(bilan, cle, texte, nouveau.decode("utf-8"))
        if not appliquer:
            bilan["changes"] += 1
            bilan["cles"].append(entree)
            continue
        try:
            _sauvegarder(client, seau, cle, original)
            client.put_object(Bucket=seau, Key=cle, Body=nouveau, ContentType="text/markdown")
            entree["etag"] = _verifier(client, seau, cle, nouveau)
        except (ClientError, RuntimeError) as exc:
            try:
                client.put_object(Bucket=seau, Key=cle, Body=original, ContentType="text/markdown")
            except ClientError:
                entree["restauration"] = "echouee"
            bilan["echecs"] += 1
            entree["statut"] = "echec"
            entree["raison"] = str(exc)
            bilan["cles"].append(entree)
            continue
        bilan["changes"] += 1
        bilan["cles"].append(entree)
        if bilan["changes"] % 20 == 0:
            print(f"[écrit] {bilan['changes']} {cle}", file=sys.stderr)
    return bilan


def _noter_extrait(bilan: dict, cle: str, avant: str, apres: str) -> None:
    extraits = bilan.setdefault("extraits", [])
    if any(extrait["cle"] == cle for extrait in extraits):
        return
    prioritaire = cle in _EXEMPLES
    if not prioritaire and len(extraits) >= 2:
        return
    diff = [
        ligne
        for ligne in difflib.unified_diff(avant.splitlines(), apres.splitlines(), lineterm="", n=1)
        if not ligne.startswith(("---", "+++"))
    ]
    extraits.append({"cle": cle, "diff": "\n".join(diff[:28])})
    if prioritaire:
        extraits.sort(
            key=lambda extrait: (
                _EXEMPLES.index(extrait["cle"]) if extrait["cle"] in _EXEMPLES else 9
            )
        )
        del extraits[2:]


def ecrire_journal(bilan: dict) -> None:
    _JOURNAL.mkdir(parents=True, exist_ok=True)
    (_JOURNAL / "journal.json").write_text(
        json.dumps(bilan, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    lignes = [
        "# Aération des corrigés (#144)",
        "",
        "Règle : une phrase qui contient au moins deux notations mathématiques",
        "reste sur **une seule ligne**, avec une ligne vide avant et après",
        "(issue #84 : une ligne non vide = un bloc). Pas de découpe interne.",
        "",
        f"- Scannés : {bilan['scannes']}",
        f"- Changés : {bilan['changes']}",
        f"- Inchangés : {bilan['inchanges']}",
        f"- Protégés (non réécrits) : {bilan['proteges']}",
        f"- Échecs : {bilan['echecs']}",
        "",
        "Sauvegarde : `backup/aeration-144/<clé>` (premier original, non écrasé).",
        "Le MD5 relu égale les octets envoyés, et l'ETag égale ce MD5.",
        "`annales/` n'est pas parcouru.",
        "",
        "## Clés protégées",
        "",
    ]
    for cle in sorted(CLES_PROTEGEES):
        lignes.append(f"- `{cle}`")
    lignes.append("")
    lignes.append("## Extraits")
    lignes.append("")
    for extrait in bilan.get("extraits", []):
        lignes.append(f"### `{extrait['cle']}`")
        lignes.append("")
        lignes.append("```diff")
        lignes.append(extrait["diff"])
        lignes.append("```")
        lignes.append("")
    (_JOURNAL / "JOURNAL.md").write_text("\n".join(lignes), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--appliquer",
        action="store_true",
        help="écrit sur R2 (sinon, compte seulement)",
    )
    args = ap.parse_args(argv)
    bilan = traiter(args.appliquer)
    ecrire_journal(bilan)
    print(
        f"scannés={bilan['scannes']} changés={bilan['changes']} "
        f"inchangés={bilan['inchanges']} protégés={bilan['proteges']} "
        f"échecs={bilan['echecs']}"
    )
    return 1 if bilan["echecs"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
