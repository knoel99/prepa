"""Téléchargement reproductible du corpus (sujets, rapports, programmes).

Lit le manifeste `corpus.manifest.CORPUS` (chemins relatifs à data/sources/) et
télécharge les PDF manquants. Idempotent : ne re-télécharge pas un fichier présent
sauf --force.
"""

from __future__ import annotations

import argparse
import functools
import io
import shutil
import urllib.parse
import urllib.request
import zipfile

from .. import config
from ..llm.common import relancer_api
from .manifest import CORPUS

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


def _telecharger(url: str, dest) -> None:
    """Télécharge `url` vers `dest`.

    Une URL de la forme `…/archive.zip#chemin/interne.pdf` télécharge l'archive et en
    extrait le seul membre voulu : le Concours Mines-Ponts ne publie ses annales qu'en
    `.zip` (sujets antérieurs à 2026 ; sciences industrielles, où l'énoncé voisine avec
    le document réponse). Le chemin du membre est percent-encodé (espaces, accents) ;
    `a.zip#b.zip#c.pdf` descend dans une archive imbriquée (Mines-Ponts SI 2019).
    """
    url, *membres = url.split("#")
    if not membres:

        def _essai() -> None:
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with (
                urllib.request.urlopen(req, timeout=_TIMEOUT_S) as reponse,
                dest.open("wb") as f,
            ):
                shutil.copyfileobj(reponse, f)

        relancer_api(_essai, nom="corpus")
        return
    data = _archive(url)
    for membre in membres:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            data = archive.read(urllib.parse.unquote(membre))
    dest.write_bytes(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="bellecopie corpus",
        description="Télécharge (ou vérifie) le corpus PDF sous data/sources/.",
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

    corpus = CORPUS.items()
    if args.only:
        corpus = ((r, u) for r, u in corpus if r.startswith(args.only))

    for rel, url in corpus:
        dest = config.SOURCES_DIR / rel
        present = dest.exists()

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
