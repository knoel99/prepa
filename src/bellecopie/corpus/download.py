"""Téléchargement reproductible du corpus (sujets, rapports, programmes).

Lit le manifeste `corpus.manifest.CORPUS` (chemins relatifs à data/sources/) et
télécharge les PDF et les sources HTML déclarées. Idempotent : ne re-télécharge pas
un fichier présent sauf --force.
"""

from __future__ import annotations

import argparse
import functools
import io
import os
import shutil
import struct
import urllib.parse
import urllib.request
import zipfile
import zlib

from .. import config
from ..llm.common import relancer_api
from .banques import BANQUES_EXTERNES
from .manifest import CORPUS
from .sources_texte import enregistrer_source_html, source_html_presente

# Certains hébergeurs du corpus refusent les requêtes sans User-Agent de navigateur.
_USER_AGENT = "Mozilla/5.0 (compatible; bellecopie-corpus/1.0)"
_TIMEOUT_S = 30


def _lire(url: str) -> bytes:
    """Corps d'une réponse HTTP (timeout, User-Agent, relance sur erreur transitoire)."""
    contenu: list[bytes] = []

    def _essai() -> None:
        req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
        with urllib.request.urlopen(req, timeout=_TIMEOUT_S) as reponse:
            contenu.append(reponse.read())

    relancer_api(_essai, nom="corpus")
    return contenu[-1]


@functools.lru_cache(maxsize=1)
def _archive(url: str) -> bytes:
    """Archive gardée en mémoire le temps de ses membres : le manifeste liste à la suite
    les sujets d'une même archive annuelle Mines-Ponts (jusqu'à 80 Mo), qu'on ne veut
    télécharger qu'une fois."""
    return _lire(url)


def _membre_par_signatures(data: bytes, membre: str) -> bytes:
    """Lit un membre d'un ZIP à répertoire central périmé, en parcourant les en-têtes locaux
    (signature `PK\\x03\\x04`). Seuls les modes stocké (0) et deflate (8) sont gérés ; la taille
    d'un membre « flux » (drapeau 3) est lue en inflatant jusqu'à la fin du flux.
    Lève KeyError si aucun en-tête local ne porte ce nom."""
    pos = data.find(b"PK\x03\x04")
    while pos != -1:
        _, drapeaux, mode, _, _, _, taille_comp, _, n_nom, n_extra = struct.unpack(
            "<HHHHHIIIHH", data[pos + 4 : pos + 30]
        )
        debut = pos + 30 + n_nom + n_extra
        brut = data[pos + 30 : pos + 30 + n_nom]
        nom = brut.decode("utf-8" if drapeaux & 0x800 else "cp437", errors="replace")
        if nom == membre:
            if mode == 0 and drapeaux & 0x8:
                # Taille dans le descripteur qui suit les données : l'en-tête local dit 0.
                raise KeyError(f"{membre} : membre stocké à taille différée non géré")
            if mode == 0:
                return data[debut : debut + taille_comp]
            if mode == 8:
                inflate = zlib.decompressobj(-15)
                return inflate.decompress(data[debut:]) + inflate.flush()
            raise KeyError(f"{membre} : méthode de compression {mode} non gérée")
        pos = data.find(b"PK\x03\x04", debut)
    raise KeyError(membre)


def _extraire_membre(data: bytes, membre: str) -> bytes:
    """Membre d'un ZIP ; repli sur les en-têtes locaux si le répertoire central est périmé
    (ENM 2025 : « Bad CRC-32 », « Bad magic number » ou membre absent du répertoire)."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            return archive.read(membre)
    except (zipfile.BadZipFile, KeyError):
        return _membre_par_signatures(data, membre)


def _telecharger(url: str, dest) -> None:
    """Télécharge `url` vers `dest`.

    Une URL de la forme `…/archive.zip#chemin/interne.pdf` télécharge l'archive et en
    extrait le seul membre voulu : le Concours Mines-Ponts ne publie ses annales qu'en
    `.zip` (sujets antérieurs à 2026 ; sciences industrielles, où l'énoncé voisine avec
    le document réponse). Le chemin du membre est percent-encodé (espaces, accents) ;
    `a.zip#b.zip#c.pdf` descend dans une archive imbriquée (Mines-Ponts SI 2019).
    """
    url, *membres = url.split("#")
    # Écriture dans un .part renommé à la fin : un Ctrl-C ne laisse pas de PDF tronqué
    # que la passe suivante croirait « déjà présent ».
    part = dest.with_name(dest.name + ".part")
    if not membres:

        def _essai() -> None:
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with (
                urllib.request.urlopen(req, timeout=_TIMEOUT_S) as reponse,
                part.open("wb") as f,
            ):
                shutil.copyfileobj(reponse, f)

        relancer_api(_essai, nom="corpus")
    else:
        data = _archive(url)
        for membre in membres:
            data = _extraire_membre(data, urllib.parse.unquote(membre))
        part.write_bytes(data)
    os.replace(part, dest)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="bellecopie corpus",
        description="Télécharge (ou vérifie) le corpus sous data/sources/ (PDF, texte officiel).",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="affiche ce qui serait fait sans télécharger"
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="affiche l'état local (présent / manquant / URL inconnue)",
    )
    parser.add_argument(
        "--force", action="store_true", help="re-télécharge même les fichiers déjà présents"
    )
    parser.add_argument(
        "--only",
        metavar="PREFIXE",
        help="ne traite que les chemins commençant par PREFIXE "
        "(ex. programmes, annales/x_mp_physique)",
    )
    args = parser.parse_args(argv)

    ok = skip = missing_url = errors = 0
    sources_html = {
        f"{ep.dossier}/sujet.txt"
        for ep in BANQUES_EXTERNES
        if ep.sujet_format == "html" and not ep.lien_seulement
    }

    corpus = CORPUS.items()
    if args.only:
        corpus = ((r, u) for r, u in corpus if r.startswith(args.only))

    for rel, url in corpus:
        dest = config.SOURCES_DIR / rel
        html = rel in sources_html
        present = source_html_presente(dest) if html else dest.exists()

        if args.status:
            if present:
                print(f"  ✅  {rel}")
            elif not url:
                print(f"  ❓  {rel}  (URL inconnue)")
            else:
                print(f"  ❌  {rel}")
            continue

        if not url:
            print(f"  [URL manquante]  {rel}")
            missing_url += 1
            continue

        if present and not args.force:
            print(f"  [déjà présent]   {rel}")
            skip += 1
            continue

        if args.dry_run:
            print(f"  [dl]  {rel}")
            print(f"        ← {url}")
            ok += 1
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"  [dl]  {rel} ...", end="", flush=True)
        try:
            if html:
                enregistrer_source_html(_lire(url), url, dest)
            else:
                _telecharger(url, dest)
            print(f"  OK ({dest.stat().st_size // 1024} ko)")
            ok += 1
        except Exception as exc:
            print(f"  ERREUR : {exc}")
            dest.unlink(missing_ok=True)
            errors += 1

    if not args.status:
        print()
        print(
            f"Résumé : {ok} téléchargé(s), {skip} déjà présent(s), "
            f"{missing_url} URL manquante(s), {errors} erreur(s)."
        )
        if missing_url:
            print("→ Renseigner les URLs dans src/bellecopie/corpus/manifest.py (dict CORPUS).")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
