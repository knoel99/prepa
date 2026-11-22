"""Publie au registre les sujets bac et DNB vérifiés d'un lot de collecte.

Chaque ligne ``sujet`` / ``trouve`` devient une ``EpreuveExterne`` en lien seulement
(le PDF reste sur le site du ministère). Une URL déjà au registre n'est pas reprise.
Plusieurs PDF d'une même épreuve donnent des fiches distinctes.

    .venv/bin/python scripts/generer_registre_scolaire.py \
        docs/couverture-nationale/collecte-masse/lot-A.tsv
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug

MOIS = {
    "sept": "septembre",
    "mars": "mars",
    "oct": "octobre",
    "nov": "novembre",
    "dec": "décembre",
}
_JOUR = re.compile(r"jour\s*(\d+)", re.IGNORECASE)
_CODE = re.compile(r"code\s+([0-9]{2}-[A-Z0-9]+)")
_IDENTIFIANT = re.compile(r"(\d{5,})")
_ZONE_COUPE = re.compile(
    r"\s+(?:\d{1,2}\s+\S+\s+\d{4}|\d{4}\b|Physique|Mathématiques|Français|Histoire|"
    r"Sciences|Philosophie|Chimie|Biologie|Économie|Ingénierie|Culture)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Fiche:
    concours: str
    filiere: str
    matiere: str
    annee: int
    url: str


def annee_et_mois(session: str) -> tuple[int, str]:
    annee, _, reste = session.partition("-")
    return int(annee), MOIS.get(reste, reste)


def zone_courte(zone: str) -> str:
    """Lieu de la zone, sans la matière ni la date recopiées dans la cellule."""
    texte = " ".join((zone or "").split())
    if not texte or texte.lower() == "toutes zones":
        return ""
    coupe = _ZONE_COUPE.search(texte)
    court = texte[: coupe.start()] if coupe else texte
    court = court.strip(" —,-")[:60]
    sujet = re.search(r"sujet\s*\d+", texte, re.IGNORECASE)
    if sujet and sujet.group(0).lower() not in court.lower():
        court = f"{court} {sujet.group(0)}".strip()
    return court


def discriminant(ligne: dict[str, str]) -> str:
    """Libellé court qui distingue deux PDF de la même épreuve."""
    texte = " ".join(
        (ligne.get("remarque") or "", ligne.get("preuve") or "", ligne.get("url") or "")
    )
    morceaux: list[str] = []
    zone = zone_courte(ligne.get("zone") or "")
    if zone:
        morceaux.append(zone)
    jour = _JOUR.search(texte)
    if jour:
        morceaux.append(f"jour {jour.group(1)}")
    if morceaux:
        return ", ".join(morceaux)
    code = _CODE.search(texte)
    if code:
        return code.group(1)
    return _token_fichier(ligne.get("url") or "")


def _token_fichier(url: str) -> str:
    """Code ou intitulé lisible tiré du nom de fichier, plutôt que l'identifiant d'upload."""
    nom = unquote(Path(urlsplit(url).path).name)
    nom = re.sub(r"\.pdf$", "", nom, flags=re.IGNORECASE)
    identifiant = _IDENTIFIANT.search(nom)
    racine = nom[: identifiant.start()] if identifiant else nom
    racine = racine.strip("-")
    racine = re.sub(r"pdf$", "", racine, flags=re.IGNORECASE).strip("-")
    racine = re.sub(r"-preuve-du-.*$", "", racine, flags=re.IGNORECASE)
    if re.fullmatch(r"\d{2}-[a-z0-9-]+", racine, flags=re.IGNORECASE):
        return racine
    racine = re.sub(
        r"^(?:baccalaur\w*-technologique|baccalaureat-technologique)-\d{4}-",
        "",
        racine,
        flags=re.IGNORECASE,
    )
    mots = racine.replace("-", " ").strip()
    if mots:
        return mots[:50]
    return identifiant.group(1) if identifiant else nom


def matiere_de(ligne: dict[str, str], plusieurs: bool) -> str:
    _, mois = annee_et_mois(ligne["session"])
    base = ligne["epreuve"]
    if mois:
        base = f"{base} ({mois})"
    if plusieurs:
        return f"{base} — {discriminant(ligne)}"
    return base


def fiches_depuis(
    lignes: list[dict[str, str]], urls_deja: set[str], slugs_deja: set[str]
) -> list[Fiche]:
    """Une fiche par URL de sujet vérifié qui n'est pas déjà au registre."""
    vues: set[str] = set()
    retenues: list[dict[str, str]] = []
    for ligne in lignes:
        if ligne.get("type") != "sujet" or ligne.get("statut") != "trouve":
            continue
        url = (ligne.get("url") or "").strip()
        if not url.startswith("https://") or url in urls_deja or url in vues:
            continue
        vues.add(url)
        retenue = dict(ligne)
        retenue["url"] = url
        retenues.append(retenue)

    groupes: dict[tuple, list[dict[str, str]]] = defaultdict(list)
    for ligne in retenues:
        annee, mois = annee_et_mois(ligne["session"])
        groupes[(ligne["concours"], ligne["voie_filiere"], ligne["epreuve"], annee, mois)].append(
            ligne
        )

    occupes = set(slugs_deja)
    sortie: list[Fiche] = []
    for ligne in retenues:
        annee, _mois = annee_et_mois(ligne["session"])
        cle = (ligne["concours"], ligne["voie_filiere"], ligne["epreuve"], annee, _mois)
        matiere = matiere_de(ligne, len(groupes[cle]) > 1)
        if slug(ligne["concours"], ligne["voie_filiere"], matiere, annee) in occupes:
            distinguee = matiere_de(ligne, True)
            if distinguee != matiere:
                matiere = distinguee
        base = matiere
        numero = 2
        while slug(ligne["concours"], ligne["voie_filiere"], matiere, annee) in occupes:
            matiere = f"{base} ({numero})"
            numero += 1
        occupes.add(slug(ligne["concours"], ligne["voie_filiere"], matiere, annee))
        sortie.append(Fiche(ligne["concours"], ligne["voie_filiere"], matiere, annee, ligne["url"]))
    return sortie


def _morceaux(texte: str, largeur: int = 78) -> list[str]:
    if len(texte) <= largeur:
        return [texte]
    coupe = max(texte.rfind("/", 0, largeur + 1), texte.rfind(" ", 0, largeur + 1))
    if coupe < 8:
        coupe = largeur
    else:
        coupe += 1
    return [texte[:coupe], *_morceaux(texte[coupe:], largeur)]


def _lignes_chaine(texte: str) -> str:
    morceaux = _morceaux(texte)
    return "\n".join(
        f"        {morceau!r}{',' if i == len(morceaux) - 1 else ''}"
        for i, morceau in enumerate(morceaux)
    )


def rendre_module(annee: int, fiches: list[Fiche]) -> str:
    blocs = []
    for fiche in sorted(fiches, key=lambda f: (f.concours, f.filiere, f.matiere, f.url)):
        blocs.append(
            "\n".join(
                [
                    "    EpreuveExterne(",
                    _lignes_chaine(fiche.concours),
                    _lignes_chaine(fiche.filiere),
                    _lignes_chaine(fiche.matiere),
                    f"        {fiche.annee},",
                    _lignes_chaine(fiche.url),
                    "        lien_seulement=True,",
                    "    ),",
                ]
            )
        )
    corps = "\n".join(blocs)
    return (
        f'"""Sujets officiels du bac et du DNB vérifiés, session {annee}.\n'
        "\n"
        "Lien seulement : le fichier reste sur le site du ministère. Produit par\n"
        "``scripts/generer_registre_scolaire.py``.\n"
        '"""\n'
        "\n"
        "from ..banques import EpreuveExterne\n"
        "\n"
        "EPREUVES = [\n"
        f"{corps}\n"
        "]\n"
    )


def ecrire_modules(fiches: list[Fiche], dossier: Path) -> list[Path]:
    par_annee: dict[int, list[Fiche]] = defaultdict(list)
    for fiche in fiches:
        par_annee[fiche.annee].append(fiche)
    ecrits = []
    for annee in sorted(par_annee):
        chemin = dossier / f"bac_dnb_{annee}.py"
        chemin.write_text(rendre_module(annee, par_annee[annee]), encoding="utf-8")
        ecrits.append(chemin)
    for chemin in dossier.glob("bac_dnb_*.py"):
        annee = int(chemin.stem.rsplit("_", 1)[1])
        if annee not in par_annee:
            chemin.unlink()
    return ecrits


def _lire(chemin: Path) -> list[dict[str, str]]:
    with chemin.open(encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE))


def identites_occupees() -> tuple[set[str], set[str]]:
    """URL et slugs du registre, hors fichiers ``bac_dnb_*`` que cette commande réécrit."""
    import importlib
    import pkgutil

    from bellecopie.corpus import banques_donnees

    urls = {e.sujet_url for e in BANQUES_EXTERNES if e.sujet_url}
    slugs = {slug(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES}
    for module in pkgutil.iter_modules(banques_donnees.__path__):
        if not module.name.startswith("bac_dnb_"):
            continue
        nom = f"{banques_donnees.__name__}.{module.name}"
        for epreuve in importlib.import_module(nom).EPREUVES:
            if epreuve.sujet_url:
                urls.discard(epreuve.sujet_url)
            slugs.discard(slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee))
    return urls, slugs


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument("lot", type=Path)
    analyseur.add_argument(
        "--dossier",
        type=Path,
        default=Path("src/bellecopie/corpus/banques_donnees"),
    )
    args = analyseur.parse_args(argv)
    urls, slugs = identites_occupees()
    lignes = [
        ligne for ligne in _lire(args.lot) if (ligne.get("remarque") or "").startswith("manuel :")
    ]
    fiches = fiches_depuis(lignes, urls, slugs)
    ecrits = ecrire_modules(fiches, args.dossier)
    if ecrits:
        subprocess.run([sys.executable, "-m", "ruff", "format", *map(str, ecrits)], check=False)
    print(f"{len(fiches)} fiches, {len(ecrits)} fichiers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
