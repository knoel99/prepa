"""Récupère et vérifie les documents d'un manifeste TSV (collecte de masse).

Pour chaque ligne qui porte une URL : respect de robots.txt (RFC 9309), délai par hôte,
téléchargement identifié, détection d'un PDF, empreinte sha256, nombre de pages et début du
texte de la page de garde (colonne `preuve`). Les fichiers vont dans un cache **hors dépôt**,
nommé par empreinte ; rien n'est exécuté, et aucune protection d'accès n'est contournée : un
défi anti-robot, un 401/403 ou un refus de robots.txt donnent le statut `bloque`.

Le manifeste suit le format de docs/prompts/collecte-masse.md ; un TSV quelconque marche
aussi s'il a une colonne `url` (les colonnes manquantes sont ajoutées en fin de ligne).

    .venv/bin/python -I scripts/collecter_manifeste.py lot-A.tsv --sortie lot-A.tsv
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import random
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

AGENT = "bellecopie-collecte/1.0 (+https://sujet-corriges.ai)"
COLONNES_RESULTAT = ["statut", "pages", "sha256", "preuve", "remarque"]
STATUTS_FIGES = {"non_applicable", "oral_seulement", "non_publie", "lien_seulement"}
STATUTS_GARDES_SI_TROUVE = {"incomplet", "douteux"}
MARQUES_DEFI = ("just a moment", "cf-chl", "challenge-platform", "captcha", "cf-browser")
TAILLE_MAX = 200 * 1024 * 1024


@dataclass
class Resultat:
    statut: str
    pages: str = ""
    sha256: str = ""
    preuve: str = ""
    remarque: str = ""
    contenu: bytes = b""


def classer_reponse(code: int, type_contenu: str, corps: bytes) -> Resultat:
    """Classe une réponse HTTP, sans réseau (fonction pure, testée)."""
    debut = corps[:4096].decode("latin-1", "replace").lower()
    if code in (401, 403, 407, 429) or (
        "html" in type_contenu.lower() and any(m in debut for m in MARQUES_DEFI)
    ):
        return Resultat("bloque", remarque=f"HTTP {code}, accès refusé ou défi anti-robot")
    if code in (404, 410):
        return Resultat("absent", remarque=f"HTTP {code} sur l'URL déclarée")
    if code != 200:
        return Resultat("douteux", remarque=f"HTTP {code}")
    empreinte = hashlib.sha256(corps).hexdigest()
    if corps.startswith(b"%PDF"):
        pages, preuve, erreur = lire_pdf(corps)
        if erreur:
            return Resultat(
                "douteux", sha256=empreinte, remarque=f"PDF illisible : {erreur}", contenu=corps
            )
        return Resultat("trouve", pages=str(pages), sha256=empreinte, preuve=preuve, contenu=corps)
    if "html" in type_contenu.lower():
        return Resultat(
            "douteux",
            sha256=empreinte,
            remarque="page HTML et non PDF : énoncé en ligne ou page d'index ?",
            contenu=corps,
        )
    return Resultat(
        "douteux",
        sha256=empreinte,
        remarque=f"type inattendu {type_contenu or 'inconnu'}",
        contenu=corps,
    )


def lire_pdf(corps: bytes) -> tuple[int, str, str]:
    """Nombre de pages et début du texte de la page 1 ; message d'erreur sinon."""
    try:
        from pypdf import PdfReader

        lecteur = PdfReader(io.BytesIO(corps))
        pages = len(lecteur.pages)
        texte = (lecteur.pages[0].extract_text() or "") if pages else ""
    except Exception as exc:
        return 0, "", type(exc).__name__
    texte = " ".join(texte.split())[:240].replace("\t", " ")
    return pages, texte or "(page de garde sans texte extractible : scan ?)", ""


def fusionner(ligne: dict[str, str], res: Resultat) -> dict[str, str]:
    """Reporte le résultat dans la ligne sans effacer une remarque existante.

    Un PDF lisible ne lève pas une réserve déjà posée (``incomplet``, ``douteux``).
    La même mention ``script :`` n'est pas ajoutée une seconde fois.
    """
    nouvelle = dict(ligne)
    attendu = ligne.get("sha256", "").strip()
    if res.statut == "trouve" and attendu and attendu != res.sha256:
        res.statut = "douteux"
        res.remarque = f"sha256 différent de celui déclaré ({attendu[:12]}…)"
    if ligne.get("statut") in STATUTS_GARDES_SI_TROUVE and res.statut == "trouve":
        res.statut = ligne["statut"]
    nouvelle["statut"] = res.statut
    for col in ("pages", "sha256", "preuve"):
        if getattr(res, col):
            nouvelle[col] = getattr(res, col)
    if res.remarque:
        ancienne = ligne.get("remarque", "").strip()
        ajout = f"script : {res.remarque}"
        if ancienne == ajout or ancienne.endswith(f" ; {ajout}"):
            nouvelle["remarque"] = ancienne
        else:
            nouvelle["remarque"] = f"{ancienne} ; {ajout}" if ancienne else ajout
    return nouvelle


def action(ligne: dict[str, str], locaux: dict[str, Path], forcer: bool) -> str:
    """Décide quoi faire d'une ligne : ``local``, ``reseau`` ou ``ignorer``.

    Une empreinte présente dans ``locaux`` est vérifiée sans réseau, y compris pour
    une ligne déjà ``trouve``. Une reprise manuelle (``manuel :``) dont le fichier
    n'est pas là est retéléchargée. Les autres lignes ``trouve`` déjà empreintes
    restent en place, sauf ``--forcer``.
    """
    url = (ligne.get("url") or "").strip()
    statut = (ligne.get("statut") or "").strip()
    attendu = (ligne.get("sha256") or "").strip()
    remarque = ligne.get("remarque") or ""
    if attendu and attendu in locaux and statut not in STATUTS_FIGES:
        return "local"
    if not url.startswith(("http://", "https://")) or statut in STATUTS_FIGES:
        return "ignorer"
    if not forcer and statut == "trouve" and attendu and not remarque.startswith("manuel :"):
        return "ignorer"
    if (
        not forcer
        and statut in {"incomplet", "douteux", "bloque"}
        and remarque.startswith("manuel :")
    ):
        return "ignorer"
    if not forcer and statut == "douteux" and "script :" in remarque:
        return "ignorer"
    return "reseau"


class Collecteur:
    def __init__(self, cache: Path, delai: float, timeout: float, relances: int):
        import requests

        self.session = requests.Session()
        self.session.headers["User-Agent"] = AGENT
        self.cache, self.delai, self.timeout, self.relances = cache, delai, timeout, relances
        self.robots: dict[str, RobotFileParser | None] = {}
        self.dernier: dict[str, float] = {}
        cache.mkdir(parents=True, exist_ok=True)

    def _attendre(self, hote: str, delai_robots: int = 0) -> None:
        reste = self.dernier.get(hote, 0) + max(self.delai, delai_robots) - time.monotonic()
        if reste > 0:
            time.sleep(reste)
        self.dernier[hote] = time.monotonic()

    def autorise(self, url: str) -> bool:
        """robots.txt selon RFC 9309 : 4xx = tout permis, 5xx ou injoignable = rien."""
        parties = urlsplit(url)
        racine = f"{parties.scheme}://{parties.netloc}"
        if racine not in self.robots:
            self._attendre(parties.netloc)
            try:
                rep = self.session.get(racine + "/robots.txt", timeout=self.timeout)
                if rep.status_code >= 500:
                    self.robots[racine] = None
                elif rep.status_code >= 400:
                    self.robots[racine] = RobotFileParser()
                    self.robots[racine].parse([])
                else:
                    analyseur = RobotFileParser()
                    analyseur.parse(rep.text.splitlines())
                    self.robots[racine] = analyseur
            except Exception:
                self.robots[racine] = None
        analyseur = self.robots[racine]
        return analyseur is not None and analyseur.can_fetch(AGENT, url)

    def recuperer(self, url: str) -> Resultat:
        if not self.autorise(url):
            return Resultat("bloque", remarque="refusé par robots.txt ou robots injoignable")
        parties = urlsplit(url)
        hote = parties.netloc
        analyseur = self.robots.get(f"{parties.scheme}://{hote}")
        delai_robots = (analyseur.crawl_delay(AGENT) or 0) if analyseur else 0
        for essai in range(self.relances + 1):
            self._attendre(hote, delai_robots)
            try:
                rep = self.session.get(url, timeout=self.timeout, stream=True)
                corps = rep.raw.read(TAILLE_MAX + 1, decode_content=True)
            except Exception as exc:
                if essai == self.relances:
                    return Resultat("douteux", remarque=f"échec réseau : {type(exc).__name__}")
            else:
                if len(corps) > TAILLE_MAX:
                    return Resultat("douteux", remarque="document de plus de 200 Mo, ignoré")
                if rep.status_code < 500 or essai == self.relances:
                    return classer_reponse(
                        rep.status_code, rep.headers.get("Content-Type", ""), corps
                    )
            time.sleep(2**essai + random.random())
        raise AssertionError("inaccessible")

    def ranger(self, res: Resultat) -> None:
        if res.contenu and res.sha256:
            suffixe = ".pdf" if res.contenu.startswith(b"%PDF") else ".bin"
            cible = self.cache / f"{res.sha256}{suffixe}"
            if not cible.exists():
                cible.write_bytes(res.contenu)


def ecrire_manifeste(chemin: Path, colonnes: list[str], lignes: list[dict[str, str]]) -> None:
    """Écrit le manifeste de façon atomique (fichier temporaire puis renommage)."""
    provisoire = chemin.with_name(chemin.name + ".partiel")
    with provisoire.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(
            f,
            fieldnames=colonnes,
            delimiter="\t",
            restval="",
            quoting=csv.QUOTE_NONE,
            escapechar="\\",
            lineterminator="\n",
            extrasaction="ignore",
        )
        ecrivain.writeheader()
        ecrivain.writerows(lignes)
    provisoire.replace(chemin)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("manifeste", type=Path, help="relancer sur la sortie pour reprendre")
    parser.add_argument("--sortie", type=Path, help="défaut : réécrit le manifeste")
    parser.add_argument(
        "--cache", type=Path, default=Path.home() / ".cache" / "bellecopie" / "collecte"
    )
    parser.add_argument(
        "--delai",
        type=float,
        default=1.0,
        help="secondes entre deux requêtes au même hôte (minimum 1)",
    )
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--relances", type=int, default=3)
    parser.add_argument(
        "--forcer", action="store_true", help="revérifie aussi les lignes déjà `trouve` avec sha256"
    )
    parser.add_argument(
        "--sans-stockage",
        action="store_true",
        help="vérifie sans garder les fichiers (gros lots, disque limité)",
    )
    parser.add_argument(
        "--dossier-local",
        type=Path,
        help="fichiers récupérés à la main : une ligne dont le sha256 correspond, "
        "y compris `trouve`, est vérifiée en local sans réseau",
    )
    parser.add_argument("--limite", type=int, default=0, help="n'en traite que N (essai)")
    args = parser.parse_args(argv)
    if args.cache.resolve().is_relative_to(Path.cwd().resolve()):
        parser.error("le cache doit être hors du dépôt")

    with args.manifeste.open(encoding="utf-8", newline="") as f:
        lecteur = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        colonnes = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if "url" not in colonnes:
        parser.error("le manifeste n'a pas de colonne url")
    colonnes += [c for c in COLONNES_RESULTAT if c not in colonnes]

    locaux: dict[str, Path] = {}
    if args.dossier_local:
        for fichier in sorted(args.dossier_local.rglob("*")):
            if fichier.is_file():
                locaux[hashlib.sha256(fichier.read_bytes()).hexdigest()] = fichier
    sortie = args.sortie or args.manifeste
    collecteur: Collecteur | None = None
    traites = 0
    comptes: dict[str, int] = {}
    for i, ligne in enumerate(lignes):
        url = (ligne.get("url") or "").strip()
        choix = action(ligne, locaux, args.forcer)
        if choix == "ignorer":
            continue
        if args.limite and traites >= args.limite:
            break
        if choix == "local":
            attendu = (ligne.get("sha256") or "").strip()
            res = classer_reponse(200, "", locaux[attendu].read_bytes())
            if res.statut == "trouve":
                res.remarque = "vérifié sur fichier récupéré manuellement"
        else:
            if collecteur is None:
                collecteur = Collecteur(
                    args.cache, max(args.delai, 1.0), args.timeout, args.relances
                )
            res = collecteur.recuperer(url)
        if not args.sans_stockage:
            if collecteur is None:
                collecteur = Collecteur(
                    args.cache, max(args.delai, 1.0), args.timeout, args.relances
                )
            collecteur.ranger(res)
        res.contenu = b""
        lignes[i] = fusionner(ligne, res)
        comptes[lignes[i]["statut"]] = comptes.get(lignes[i]["statut"], 0) + 1
        traites += 1
        print(f"[{lignes[i]['statut']}] {url}", file=sys.stderr)
        if traites % 100 == 0:
            ecrire_manifeste(sortie, colonnes, lignes)

    ecrire_manifeste(sortie, colonnes, lignes)
    print(
        f"{traites} URL traitées : "
        + ", ".join(f"{k}={v}" for k, v in sorted(comptes.items()))
        + f" ; cache {args.cache}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
