#!/usr/bin/env python3
"""Prépare les seuls PDF d'un manifeste de données, contrôlés par le registre du code.

Le workflow exécute ce script depuis master et lit seulement
``data/generated/lots/annales.json`` dans la branche de données. Aucun secret,
code de cette branche, accès à la base ou envoi R2 n'est nécessaire ici.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug

# Emplacement constant du code API, jamais un chemin fourni par le manifeste.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apps/api"))
from catalog.cles import cle_annale, segments_epreuve  # noqa: E402

CHAMPS = {"slug", "role", "url", "sha256", "pages"}
CONCOURS_INTERDITS = {"Geipi Polytech", "Concours général", "ECRICOME"}
TAILLE_MAX = 32 * 1024 * 1024
MANIFESTE_MAX = 1024 * 1024


class Entree(NamedTuple):
    slug: str
    role: str
    url: str
    sha256: str
    pages: int
    cle: str

    @property
    def relatif(self) -> Path:
        return Path(*self.cle.split("/")[1:])


def verifier_url(url: str) -> None:
    """HTTPS public du registre, sans identifiants, fragment ou archive ZIP."""
    if not isinstance(url, str) or any(c.isspace() or ord(c) < 32 for c in url):
        raise ValueError("URL invalide")
    try:
        morceaux = urlsplit(url)
        port = morceaux.port
    except ValueError as exc:
        raise ValueError("URL invalide") from exc
    if (
        morceaux.scheme != "https"
        or not morceaux.hostname
        or morceaux.username is not None
        or morceaux.password is not None
        or port not in (None, 443)
        or morceaux.fragment
        or ".zip" in morceaux.path.lower()
        or ".zip" in morceaux.query.lower()
        or "\\" in url
    ):
        raise ValueError("URL : HTTPS sans identifiants, fragment ou ZIP exigé")


def _objet_unique(paires: list[tuple]) -> dict:
    objet = {}
    for cle, valeur in paires:
        if cle in objet:
            raise ValueError("Champ JSON dupliqué")
        objet[cle] = valeur
    return objet


def lire_manifest(chemin: Path) -> list[Entree]:
    """Résout les identités exactes et les seules URL officielles de leur rôle."""
    if chemin.is_symlink() or not chemin.is_file() or chemin.stat().st_size > MANIFESTE_MAX:
        raise ValueError("Manifeste absent, lié ou trop volumineux")
    donnees = json.loads(chemin.read_text(encoding="utf-8"), object_pairs_hook=_objet_unique)
    if not isinstance(donnees, list) or not donnees:
        raise ValueError("Le manifeste doit être une liste non vide")
    registre = {}
    for epreuve in BANQUES_EXTERNES:
        sg = slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee)
        registre.setdefault(sg, []).append(epreuve)
    entrees = []
    cles = set()
    for objet in donnees:
        if not isinstance(objet, dict) or set(objet) != CHAMPS:
            raise ValueError("Chaque entrée doit porter exactement slug, role, url, sha256, pages")
        sg, role = objet["slug"], objet["role"]
        if not isinstance(sg, str) or not isinstance(role, str) or role not in {"sujet", "rapport"}:
            raise ValueError("Slug ou rôle invalide")
        correspondances = registre.get(sg, [])
        if len(correspondances) != 1:
            raise ValueError(f"Slug inconnu ou ambigu dans le registre : {sg}")
        epreuve = correspondances[0]
        if epreuve.lien_seulement or epreuve.concours in CONCOURS_INTERDITS:
            raise ValueError(f"Épreuve en lien seulement ou concours interdit : {sg}")
        url = objet["url"]
        if not isinstance(url, str) or url != getattr(epreuve, f"{role}_url"):
            raise ValueError(f"URL différente de la source du registre pour ce rôle : {sg}/{role}")
        verifier_url(url)
        if role == "sujet" and getattr(epreuve, "sujet_format", None) is not None:
            raise ValueError(f"Source textuelle : seuls les PDF simples sont acceptés : {sg}")
        empreinte, pages = objet["sha256"], objet["pages"]
        if not isinstance(empreinte, str) or re.fullmatch(r"[0-9a-f]{64}", empreinte) is None:
            raise ValueError("SHA-256 attendu : 64 chiffres hexadécimaux minuscules")
        if type(pages) is not int or pages <= 0:
            raise ValueError("Le nombre de pages doit être un entier strictement positif")
        segments = segments_epreuve(
            epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee
        )
        if any(re.fullmatch(r"[a-z0-9][a-z0-9.-]*", s) is None for s in segments):
            raise ValueError("Segments de clé invalides")
        if re.fullmatch(r"\d{4}", segments[3]) is None:
            raise ValueError("Année de clé invalide")
        cle = cle_annale(segments, role, "pdf")
        if cle in cles:
            raise ValueError(f"Clé de publication dupliquée : {cle}")
        cles.add(cle)
        entrees.append(Entree(sg, role, url, empreinte, pages, cle))
    return entrees


class RedirectionOfficielle(HTTPRedirectHandler):
    """Valide chaque saut avant de le suivre, et conserve le même hôte officiel."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        verifier_url(newurl)
        if urlsplit(newurl).hostname != urlsplit(req.full_url).hostname:
            raise ValueError("Redirection hors de l'hôte officiel du registre")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def telecharger(url: str, destination: Path) -> None:
    verifier_url(url)
    requete = Request(url, headers={"User-Agent": "bellecopie-annales/1.0"})
    with build_opener(RedirectionOfficielle()).open(requete, timeout=45) as reponse:
        finale = reponse.geturl()
        verifier_url(finale)
        if urlsplit(finale).hostname != urlsplit(url).hostname:
            raise ValueError("Redirection hors de l'hôte officiel du registre")
        contenu = reponse.read(TAILLE_MAX + 1)
    if len(contenu) > TAILLE_MAX or not contenu.startswith(b"%PDF-"):
        raise ValueError("Source trop volumineuse ou dépourvue d'en-tête PDF")
    destination.write_bytes(contenu)


def verifier_pdf(chemin: Path, entree: Entree) -> None:
    import pymupdf

    if chemin.stat().st_size > TAILLE_MAX:
        raise ValueError(f"Source trop volumineuse : {entree.slug}")
    contenu = chemin.read_bytes()
    if not contenu.startswith(b"%PDF-"):
        raise ValueError(f"Source dépourvue d'en-tête PDF : {entree.slug}")
    if hashlib.sha256(contenu).hexdigest() != entree.sha256:
        raise ValueError(f"SHA-256 différent du manifeste : {entree.slug}/{entree.role}")
    try:
        with pymupdf.open(chemin) as document:
            if (
                not document.is_pdf
                or document.is_encrypted
                or document.needs_pass
                or document.page_count != entree.pages
            ):
                raise ValueError(f"PDF ou nombre de pages inattendu : {entree.slug}/{entree.role}")
    except RuntimeError as exc:
        raise ValueError(f"PDF illisible : {entree.slug}/{entree.role}") from exc


def verifier_staging(destination: Path, entrees: list[Entree]) -> None:
    """Aucun fichier étranger ni lien ; les octets restent ceux du manifeste."""
    if destination.is_symlink() or not destination.is_dir():
        raise ValueError("Le dossier de publication est absent ou lié")
    chemins = list(destination.rglob("*"))
    if any(p.is_symlink() or (not p.is_file() and not p.is_dir()) for p in chemins):
        raise ValueError("Lien ou fichier spécial interdit dans le staging")
    observes = {p.relative_to(destination) for p in chemins if p.is_file()}
    if observes != {e.relatif for e in entrees}:
        raise ValueError("Le staging contient des fichiers manquants ou étrangers au manifeste")
    for entree in entrees:
        verifier_pdf(destination / entree.relatif, entree)


def preparer(manifest: Path, destination: Path) -> None:
    entrees = lire_manifest(manifest)
    if destination.is_symlink() or (
        destination.exists() and (not destination.is_dir() or any(destination.iterdir()))
    ):
        raise ValueError("Le dossier d'annales de publication doit être vide et sans lien")
    with tempfile.TemporaryDirectory(prefix="lot-annales-") as temporaire:
        sortie = Path(temporaire) / "annales"
        sortie.mkdir()
        for entree in entrees:
            cible = sortie / entree.relatif
            cible.parent.mkdir(parents=True, exist_ok=True)
            telecharger(entree.url, cible)
            verifier_pdf(cible, entree)
        verifier_staging(sortie, entrees)
        # Aucun fichier n'atteint le staging avant validation de l'ensemble du lot.
        shutil.copytree(sortie, destination, dirs_exist_ok=True)
    print(f"Lot vérifié : {len(entrees)} PDF, {sum(e.pages for e in entrees)} pages")


def verifier_plan(manifest: Path, destination: Path, chemin: Path) -> None:
    entrees = lire_manifest(manifest)
    verifier_staging(destination, entrees)
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    if not lignes or lignes[0] != f"dry-run : {len(entrees)} fichier(s), 0 ignoré(s).":
        raise ValueError("Le dry-run doit contenir exactement le lot, sans fichier ignoré")
    # Le mode miroir imprime uniquement les clés, contrairement au mode canonique.
    cles = lignes[1:]
    if len(cles) != len(entrees) or set(cles) != {e.cle for e in entrees}:
        raise ValueError("Le plan R2 contient des clés manquantes, doublonnées ou étrangères")
    print(f"Plan vérifié : {len(cles)} clés, exactement celles du manifeste")


def main() -> None:
    analyseur = argparse.ArgumentParser(description=__doc__)
    analyseur.add_argument("--manifest", required=True, type=Path)
    analyseur.add_argument("--destination", required=True, type=Path)
    analyseur.add_argument("--verifier-plan", type=Path)
    arguments = analyseur.parse_args()
    if arguments.verifier_plan:
        verifier_plan(arguments.manifest, arguments.destination, arguments.verifier_plan)
    else:
        preparer(arguments.manifest, arguments.destination)


if __name__ == "__main__":
    main()
