"""Lecture de documents hors base : disque local ou Cloudflare R2.

Les clés sont des chemins relatifs POSIX sous la racine configurée
(`BELLECOPIE_DOCUMENTS_DIR`). Le contrat HTTP est décrit dans
`docs/LOCAL-DOCS-R2.md`. Le modèle `Document` (PDF en base) a été retiré.
"""

from __future__ import annotations

import os
import re
import threading
from dataclasses import dataclass
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, SuspiciousFileOperation
from django.utils._os import safe_join

# Extensions servies. La casse du suffixe est ignorée ; le reste de la clé est conservé.
_EXTENSIONS = {
    ".pdf": "application/pdf",
    ".md": "text/markdown",
    ".markdown": "text/markdown",
    # Figures des corrigés (corriges/<slug>/figures/<nom>.svg) : servies par
    # GET /api/catalog/figures/corriges/…, jamais par la vue documents.
    ".svg": "image/svg+xml",
    # Source LaTeX des corrigés (corriges/<slug>/{brut,guide}.tex), servie en texte.
    ".tex": "text/x-tex; charset=utf-8",
}

# Plafond R2 (1024 octets UTF-8).
_CLE_MAX_OCTETS = 1024

# Formes servies par GET /api/catalog/documents/<clé> (docs/LOCAL-DOCS-R2.md).
# Le store lui-même accepte tout relatif normalisé ; la vue publique, non.
_SEGMENT = r"[A-Za-z0-9][A-Za-z0-9_.-]*"
_EXT_PUBLIEE = r"(?:pdf|md|markdown)"
_ROLE_ANNALE = r"(?:sujet|rapport)"
_ANNEE = r"\d{4}"
_CLE_PUBLIEE = re.compile(
    rf"(?:annales/{_SEGMENT}/{_ROLE_ANNALE}\.{_EXT_PUBLIEE}"
    rf"|annales/{_SEGMENT}/{_SEGMENT}/{_SEGMENT}/{_ANNEE}/{_ROLE_ANNALE}\.{_EXT_PUBLIEE}"
    rf"|copies/{_SEGMENT}\.{_EXT_PUBLIEE}"
    rf"|copies/{_SEGMENT}/{_SEGMENT}/{_SEGMENT}/{_ANNEE}/{_SEGMENT}\.{_EXT_PUBLIEE}"
    rf"|corriges/{_SEGMENT}/(?:brut|guide)\.(?:md|markdown|pdf|tex)"
    # Sujet transcrit en LaTeX (campagne 2026) : source et PDF recompilé, à côté du PDF officiel.
    rf"|annales/{_SEGMENT}/sujet\.tex|annales/{_SEGMENT}/sujet-latex\.pdf"
    rf"|programmes/{_SEGMENT}\.{_EXT_PUBLIEE})\Z",
    re.IGNORECASE,
)


class CleInvalide(ValueError):
    """Clé refusée : traversée, extension, ou forme illisible."""


class DocumentIntrouvable(FileNotFoundError):
    """Aucun fichier pour cette clé."""


class DocumentIllisible(ValueError):
    """Contenu Markdown qui n'est pas de l'UTF-8."""


class StockageIndisponible(RuntimeError):
    """Backend injoignable, ou erreur autre qu'un objet absent."""


def normaliser_cle(cle: str) -> str:
    """Valide une clé et la renvoie inchangée si elle est servable.

    Lève `CleInvalide` pour tout chemin absolu, segment `.` / `..`, séparateur
    anti-slash, ou extension hors PDF / Markdown / SVG / LaTeX. Une clé interdite et une clé
    absente produisent le même 404 côté HTTP.
    """
    if not isinstance(cle, str) or not cle or cle.strip() != cle:
        raise CleInvalide("clé vide")
    if len(cle.encode("utf-8")) > _CLE_MAX_OCTETS:
        raise CleInvalide("clé trop longue")
    if any(caractere in cle for caractere in "\x00\n\r\t\\"):
        raise CleInvalide("clé invalide")
    if cle.startswith("/") or (len(cle) >= 2 and cle[1] == ":"):
        raise CleInvalide("clé absolue")
    morceaux = cle.split("/")
    if any(morceau in ("", ".", "..") for morceau in morceaux):
        raise CleInvalide("segment interdit")
    if Path(morceaux[-1]).suffix.lower() not in _EXTENSIONS:
        raise CleInvalide("extension refusée")
    return "/".join(morceaux)


def normaliser_prefixe(prefix: str) -> str:
    """Préfixe de sync (`backup/2026`), sans extension. Chaîne vide autorisée."""
    if not prefix:
        return ""
    prefix = prefix.strip().strip("/")
    if not prefix:
        return ""
    if any(caractere in prefix for caractere in "\x00\n\r\t\\"):
        raise CleInvalide("préfixe invalide")
    if prefix.startswith("/") or (len(prefix) >= 2 and prefix[1] == ":"):
        raise CleInvalide("préfixe invalide")
    morceaux = prefix.split("/")
    if any(morceau in ("", ".", "..") for morceau in morceaux):
        raise CleInvalide("préfixe invalide")
    return "/".join(morceaux)


def exiger_cle_publiee(cle: str) -> str:
    """Clé normalisée limitée à l'arbre publié (annales, copies, corriges, programmes).

    Une clé hors de ces formes lève `CleInvalide`, comme une traversée : la
    vue HTTP répond alors 404, sans ouvrir le stockage.
    """
    cle_ok = normaliser_cle(cle)
    if _CLE_PUBLIEE.fullmatch(cle_ok) is None:
        raise CleInvalide("clé hors arbre publié")
    return cle_ok


def content_type_pour(cle: str) -> str:
    cle_ok = normaliser_cle(cle)
    return _EXTENSIONS[Path(cle_ok).suffix.lower()]


def variables_r2_manquantes() -> list[str]:
    """Libellés des réglages R2 encore vides (hors TTL). Les alias Render comptent."""
    attendues = (
        ("R2_BUCKET ou R2_BUCKET_NAME", settings.R2_BUCKET),
        ("R2_ENDPOINT_URL ou R2_ENDPOINT ou R2_ACCOUNT_ID", settings.R2_ENDPOINT_URL),
        ("R2_ACCESS_KEY_ID", settings.R2_ACCESS_KEY_ID),
        ("R2_SECRET_ACCESS_KEY", settings.R2_SECRET_ACCESS_KEY),
    )
    return [nom for nom, valeur in attendues if not (valeur or "").strip()]


def parametres_r2() -> dict[str, str]:
    """Paramètres R2 lus dans les settings. Lève si la config est incomplète."""
    manquants = variables_r2_manquantes()
    if manquants:
        raise ImproperlyConfigured(
            "Stockage R2 incomplet, variables manquantes : " + ", ".join(manquants)
        )
    return {
        "bucket": settings.R2_BUCKET,
        "endpoint_url": settings.R2_ENDPOINT_URL,
        "access_key_id": settings.R2_ACCESS_KEY_ID,
        "secret_access_key": settings.R2_SECRET_ACCESS_KEY,
    }


# Un seul client par process. Le créer à chaque lecture (fiche Markdown)
# laisse des pools urllib3 que glibc ne rend pas : la RSS monte jusqu'au
# SIGKILL. Le client boto3 est thread-safe ; la création, non, d'où le verrou.
_client_s3 = None
_client_s3_identite: tuple[str, str, str] | None = None
_verrou_client_s3 = threading.Lock()


def client_s3(*, endpoint_url: str, access_key_id: str, secret_access_key: str):
    """Client boto3 partagé, pointé sur un endpoint S3 compatible (R2 : région `auto`).

    Même triplet (endpoint, clé, secret) : le même objet. Un autre triplet
    remplace le précédent. Il n'y en a donc jamais plus d'un dans le process.
    """
    global _client_s3, _client_s3_identite
    identite = (endpoint_url, access_key_id, secret_access_key)
    with _verrou_client_s3:
        if _client_s3 is not None and _client_s3_identite == identite:
            return _client_s3
        client = _creer_client_s3(
            endpoint_url=endpoint_url,
            access_key_id=access_key_id,
            secret_access_key=secret_access_key,
        )
        _client_s3 = client
        _client_s3_identite = identite
        return client


def oublier_client_s3() -> None:
    """Oublie le client partagé. Les tests s'en servent pour isoler un appel."""
    global _client_s3, _client_s3_identite
    with _verrou_client_s3:
        _client_s3 = None
        _client_s3_identite = None


def _creer_client_s3(*, endpoint_url: str, access_key_id: str, secret_access_key: str):
    import boto3
    from botocore.config import Config

    return boto3.client(
        "s3",
        endpoint_url=endpoint_url,
        aws_access_key_id=access_key_id,
        aws_secret_access_key=secret_access_key,
        region_name="auto",
        config=Config(signature_version="s3v4"),
    )


def client_r2():
    """Client R2 construit depuis les settings. N'est pas appelé en mode local."""
    params = parametres_r2()
    return client_s3(
        endpoint_url=params["endpoint_url"],
        access_key_id=params["access_key_id"],
        secret_access_key=params["secret_access_key"],
    )


def _est_absent(exc: BaseException) -> bool:
    reponse = getattr(exc, "response", None) or {}
    erreur = reponse.get("Error") or {}
    code = str(erreur.get("Code", ""))
    statut = (reponse.get("ResponseMetadata") or {}).get("HTTPStatusCode")
    return code in {"404", "NoSuchKey", "NotFound"} or statut == 404


def _erreurs_boto():
    from botocore.exceptions import BotoCoreError, ClientError

    return BotoCoreError, ClientError


class LocalDocumentStore:
    """Fichiers sous une racine. `url_lecture` vaut None : le PDF est streamé."""

    mode = "local"

    def __init__(self, racine: Path | str):
        self.racine = Path(racine)

    def _chemin(self, cle: str) -> Path:
        cle_ok = normaliser_cle(cle)
        racine = self.racine.resolve()
        try:
            # safe_join refuse un chemin qui remonte lexicalement au-dessus de la racine.
            lexical = Path(safe_join(str(racine), *cle_ok.split("/")))
        except SuspiciousFileOperation as exc:
            raise CleInvalide(cle) from exc
        # Un lien qui sort de la racine survit à safe_join : on résout puis on revérifie.
        resolu = lexical.resolve()
        if not resolu.is_relative_to(racine):
            raise CleInvalide(cle)
        return resolu

    def existe(self, cle: str) -> bool:
        return self._chemin(cle).is_file()

    def lire_texte(self, cle: str) -> str:
        chemin = self._chemin(cle)
        if not chemin.is_file():
            raise DocumentIntrouvable(cle)
        try:
            return chemin.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise DocumentIllisible(cle) from exc

    def ouvrir_binaire(self, cle: str):
        chemin = self._chemin(cle)
        if not chemin.is_file():
            raise DocumentIntrouvable(cle)
        # FileResponse ferme le fichier. Pas de context manager ici : l'appelant possède le flux.
        return chemin.open("rb")  # noqa: SIM115

    def url_lecture(self, cle: str) -> str | None:
        if not self._chemin(cle).is_file():
            raise DocumentIntrouvable(cle)
        return None

    def lister(self, prefix: str = "") -> set[str]:
        """Clés servables sous `prefix`. Un dossier absent donne un ensemble vide."""
        prefix_ok = normaliser_prefixe(prefix)
        racine = self.racine.resolve()
        base = racine if not prefix_ok else racine.joinpath(*prefix_ok.split("/"))
        if base.is_symlink() or not base.is_dir():
            return set()
        if not base.resolve().is_relative_to(racine):
            return set()
        acceptes, _ignores = parcourir(base, prefix_ok)
        return {fichier.cle for fichier in acceptes}


class _CorpsDistant:
    """Flux R2 sans `seek` : FileResponse ne doit pas relire l'objet pour mesurer."""

    def __init__(self, brut, taille: int | None):
        self._brut = brut
        self.taille = taille

    def read(self, size: int = -1) -> bytes:
        if size is None or size < 0:
            return self._brut.read()
        return self._brut.read(size)

    def close(self) -> None:
        fermer = getattr(self._brut, "close", None)
        if callable(fermer):
            fermer()


class R2DocumentStore:
    """Objets R2. Le PDF par défaut est une redirection pré-signée, pas un blob."""

    mode = "r2"

    def __init__(
        self,
        *,
        bucket: str,
        endpoint_url: str,
        access_key_id: str,
        secret_access_key: str,
        presign_ttl: int = 3600,
    ):
        manquants = [
            nom
            for nom, valeur in (
                ("R2_BUCKET", bucket),
                ("R2_ENDPOINT_URL", endpoint_url),
                ("R2_ACCESS_KEY_ID", access_key_id),
                ("R2_SECRET_ACCESS_KEY", secret_access_key),
            )
            if not (valeur or "").strip()
        ]
        if manquants:
            raise ImproperlyConfigured(
                "Stockage R2 incomplet, variables manquantes : " + ", ".join(manquants)
            )
        if presign_ttl < 1:
            raise ImproperlyConfigured("R2_PRESIGN_TTL_SECONDS doit être un entier positif.")
        self.bucket = bucket
        self.endpoint_url = endpoint_url
        self.access_key_id = access_key_id
        self.secret_access_key = secret_access_key
        self.presign_ttl = presign_ttl
        self._client_obj = None

    def _client(self):
        if self._client_obj is None:
            self._client_obj = client_s3(
                endpoint_url=self.endpoint_url,
                access_key_id=self.access_key_id,
                secret_access_key=self.secret_access_key,
            )
        return self._client_obj

    def _appeler(self, operation: str, cle_ok: str):
        boto_core, client_error = _erreurs_boto()
        try:
            if operation == "head":
                return self._client().head_object(Bucket=self.bucket, Key=cle_ok)
            return self._client().get_object(Bucket=self.bucket, Key=cle_ok)
        except client_error as exc:
            if _est_absent(exc):
                raise DocumentIntrouvable(cle_ok) from exc
            raise StockageIndisponible(cle_ok) from exc
        except boto_core as exc:
            raise StockageIndisponible(cle_ok) from exc

    def existe(self, cle: str) -> bool:
        cle_ok = normaliser_cle(cle)
        try:
            self._appeler("head", cle_ok)
        except DocumentIntrouvable:
            return False
        return True

    def lire_texte(self, cle: str) -> str:
        cle_ok = normaliser_cle(cle)
        objet = self._appeler("get", cle_ok)
        try:
            return objet["Body"].read().decode("utf-8")
        except UnicodeDecodeError as exc:
            raise DocumentIllisible(cle_ok) from exc

    def ouvrir_binaire(self, cle: str):
        cle_ok = normaliser_cle(cle)
        objet = self._appeler("get", cle_ok)
        return _CorpsDistant(objet["Body"], objet.get("ContentLength"))

    def url_lecture(self, cle: str) -> str | None:
        cle_ok = normaliser_cle(cle)
        self._appeler("head", cle_ok)
        return self._client().generate_presigned_url(
            "get_object",
            Params={"Bucket": self.bucket, "Key": cle_ok},
            ExpiresIn=self.presign_ttl,
        )

    def lister(self, prefix: str = "") -> set[str]:
        """Clés servables sous `prefix` (pagination S3). Une clé illisible est ignorée."""
        prefix_ok = normaliser_prefixe(prefix)
        prefix_s3 = f"{prefix_ok}/" if prefix_ok else ""
        boto_core, client_error = _erreurs_boto()
        try:
            pages = (
                self._client()
                .get_paginator("list_objects_v2")
                .paginate(Bucket=self.bucket, Prefix=prefix_s3)
            )
            cles: set[str] = set()
            for page in pages:
                for objet in page.get("Contents") or []:
                    cle = objet.get("Key") or ""
                    try:
                        cles.add(normaliser_cle(cle))
                    except CleInvalide:
                        continue
            return cles
        except (client_error, boto_core) as exc:
            raise StockageIndisponible(prefix_ok or "/") from exc


def get_document_store() -> LocalDocumentStore | R2DocumentStore:
    """Store de lecture selon `DOCUMENT_STORAGE` (défaut `local`)."""
    mode = settings.DOCUMENT_STORAGE
    if mode == "local":
        return LocalDocumentStore(settings.BELLECOPIE_DOCUMENTS_DIR)
    if mode == "r2":
        return R2DocumentStore(
            bucket=settings.R2_BUCKET,
            endpoint_url=settings.R2_ENDPOINT_URL,
            access_key_id=settings.R2_ACCESS_KEY_ID,
            secret_access_key=settings.R2_SECRET_ACCESS_KEY,
            presign_ttl=settings.R2_PRESIGN_TTL_SECONDS,
        )
    raise ImproperlyConfigured("DOCUMENT_STORAGE doit valoir « local » ou « r2 ».")


@dataclass(frozen=True)
class FichierLocal:
    cle: str
    chemin: Path


def parcourir(racine: Path | str, prefix: str = "") -> tuple[list[FichierLocal], list[Path]]:
    """Liste les PDF/Markdown d'un arbre. Le second élément est les fichiers ignorés.

    Les liens symboliques et les extensions refusées ne sont pas envoyés.
    """
    racine = Path(racine)
    if not racine.is_dir():
        raise FileNotFoundError(racine)
    prefix_ok = normaliser_prefixe(prefix)
    acceptes: list[FichierLocal] = []
    ignores: list[Path] = []
    for dossier, sous_dossiers, noms in os.walk(racine, followlinks=False):
        sous_dossiers[:] = sorted(
            nom for nom in sous_dossiers if not nom.startswith(".") and nom != "__pycache__"
        )
        for nom in sorted(noms):
            chemin = Path(dossier) / nom
            if nom.startswith(".") or chemin.is_symlink() or not chemin.is_file():
                ignores.append(chemin)
                continue
            relatif = chemin.relative_to(racine).as_posix()
            cle = f"{prefix_ok}/{relatif}" if prefix_ok else relatif
            try:
                cle_ok = normaliser_cle(cle)
            except CleInvalide:
                ignores.append(chemin)
                continue
            acceptes.append(FichierLocal(cle_ok, chemin))
    return acceptes, ignores


def envoyer_arbre(racine: Path | str, *, client, bucket: str, prefix: str = "") -> list[str]:
    """Upload des clés acceptées. Écrase une clé déjà présente (put)."""
    acceptes, _ignores = parcourir(racine, prefix)
    cles: list[str] = []
    for fichier in acceptes:
        client.upload_file(
            str(fichier.chemin),
            bucket,
            fichier.cle,
            ExtraArgs={"ContentType": content_type_pour(fichier.cle)},
        )
        cles.append(fichier.cle)
    return cles
