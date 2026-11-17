#!/usr/bin/env python3
"""Prépare seulement les douze rapports INSP 2025/2026 et agrégation maths 2025.

Télécharge les trois PDF officiels dans un dossier temporaire, puis réutilise
les découpages du corpus. Aucun secret, envoi R2 ou accès à la base ici.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug
from bellecopie.corpus.rapports_communs import (
    AGREG_MATHS_2025,
    INSP_2025,
    INSP_2026,
    extraire,
    plan,
)

# Aucune sélection ouverte à une autre banque ou à un autre millésime.
SOURCES = (
    ("source_insp_2025", INSP_2025, 143),
    ("source_insp_2026", INSP_2026, 163),
    ("source_agreg_maths_2025", AGREG_MATHS_2025, 160),
)
HOTES = {"www.insp.gouv.fr", "www.devenirenseignant.gouv.fr"}
TAILLE_MAX = 32 * 1024 * 1024


def chemin_rapport(sg: str) -> Path:
    concours, filiere, matiere, annee = sg.split("_")
    return Path(concours, filiere, matiere, annee, "rapport.pdf")


def cles_attendues() -> set[str]:
    cles = {f"annales/{chemin_rapport(sg).as_posix()}" for _, table, _ in SOURCES for sg in table}
    if len(cles) != 12:
        raise ValueError("Le périmètre doit rester limité aux douze rapports prévus")
    return cles


def telecharger(url: str, destination: Path) -> None:
    def officiel(lien):
        morceaux = urlsplit(lien)
        return morceaux.scheme == "https" and morceaux.netloc in HOTES

    if not officiel(url):
        raise ValueError(f"URL hors des deux sites officiels autorisés : {url}")
    requete = Request(url, headers={"User-Agent": "bellecopie-rapports/1.0"})
    with urlopen(requete, timeout=45) as reponse:
        if not officiel(reponse.geturl()):
            raise ValueError("Redirection hors des sites officiels autorisés")
        contenu = reponse.read(TAILLE_MAX + 1)
    if len(contenu) > TAILLE_MAX or not contenu.startswith(b"%PDF-"):
        raise ValueError("Source trop volumineuse ou dépourvue d'en-tête PDF")
    destination.write_bytes(contenu)


def preparer(destination: Path) -> None:
    import pymupdf

    attendues = cles_attendues()
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        raise ValueError("Le dossier d'annales de publication doit être vide")
    registre = {slug(e.concours, e.filiere, e.matiere, e.annee): e for e in BANQUES_EXTERNES}
    with tempfile.TemporaryDirectory(prefix="rapports-communs-") as temporaire:
        racine = Path(temporaire)
        sources = {}
        for nom, table, nb_pages in SOURCES:
            urls = {registre[sg].rapport_url for sg in table}
            if len(urls) != 1 or None in urls or "" in urls:
                raise ValueError(f"Le registre ne fournit pas une source commune unique : {nom}")
            url = urls.pop()
            chemin = racine / f"{nom}.pdf"
            telecharger(url, chemin)
            with pymupdf.open(chemin) as document:
                if document.is_encrypted or document.page_count != nb_pages:
                    raise ValueError(f"PDF complet inattendu : {nom}, {document.page_count} pages")
            sources[nom] = chemin
            empreinte = hashlib.sha256(chemin.read_bytes()).hexdigest()
            print(f"Source : {url}\t{nb_pages} pages\tsha256={empreinte}")
        extraits = plan(None, None, **sources)
        if {f"annales/{chemin_rapport(sg).as_posix()}" for sg in extraits} != attendues:
            raise ValueError("Le plan d'extraction sort des douze rapports prévus")
        sortie = racine / "annales"
        for nom, table, _ in SOURCES:
            for sg in table:
                pages = extraits[sg]
                if pages[0] != 1 or len(pages) != len(set(pages)):
                    raise ValueError(f"Pages de garde ou doublons incorrects : {sg}")
                relatif = chemin_rapport(sg)
                cible = sortie / relatif
                extraire(sources[nom], pages, cible)
                with pymupdf.open(cible) as document:
                    if document.page_count != len(pages):
                        raise ValueError(f"Extrait incomplet : {sg}")
                print(f"annales/{relatif.as_posix()}\t{len(pages)} pages")
        # Aucun fichier n'est copié dans le staging avant validation des douze extraits.
        shutil.copytree(sortie, destination, dirs_exist_ok=True)


def verifier_plan(chemin: Path) -> None:
    lignes = chemin.read_text().splitlines()
    if not lignes or lignes[0] != "dry-run : 12 fichier(s), 0 ignoré(s).":
        raise ValueError("Le dry-run doit contenir exactement douze fichiers, sans ignoré")
    cles = [ligne.split("\t")[0] for ligne in lignes[1:]]
    if len(cles) != 12 or set(cles) != cles_attendues():
        raise ValueError("Le plan R2 contient des clés manquantes, doublonnées ou étrangères")


def main() -> None:
    analyseur = argparse.ArgumentParser(description=__doc__)
    choix = analyseur.add_mutually_exclusive_group(required=True)
    choix.add_argument("--destination", type=Path)
    choix.add_argument("--verifier-plan", type=Path)
    arguments = analyseur.parse_args()
    if arguments.verifier_plan:
        verifier_plan(arguments.verifier_plan)
    else:
        preparer(arguments.destination)


if __name__ == "__main__":
    main()
