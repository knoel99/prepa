"""Publie au registre les sujets vérifiés de la récupération manuelle, vague 2.

Chaque ligne ``sujet`` / ``trouve`` devient une ``EpreuveExterne`` en lien seulement
(le PDF reste sur le site officiel). Les ``douteux`` n'y entrent pas. Une URL déjà
au registre n'est pas reprise. Plusieurs fichiers d'une même épreuve donnent des
fiches distinctes.

Les colonnes du TSV sont reprises telles quelles quand elles tiennent dans le
catalogue (concours 64, filière 128, matière 128, slug 160). ITRF, ENS de Lyon et
ENS Rennes sont raccourcis : leur libellé de lot dépasse le concours.

    python3 scripts/generer_registre_vague2.py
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

_ITRF = re.compile(r"^ITRF BAP ([A-Z]) - ([^-]+) - ([A-Z0-9]+) - (.*)$")
_LIEN = re.compile(r"lien « ([^»]+) »")
_IDENTIFIANT = re.compile(r"(\d{10,})")
_ANNEE = re.compile(r"^\d{4}$")

_CONCOURS_MAX = 64
_FILIERE_MAX = 128
_MATIERE_MAX = 128
_SLUG_MAX = 160
_MARQUEUR = "generer_registre_vague2.py"

_HOTES = {
    "itrf": "concours.univ-lyon1.fr",
    "ens_lyon": "www.ens-lyon.fr",
    "evc": "www.cng.sante.fr",
    "banque_pt": "www.banquept.fr",
    "enm": "www.enm.justice.fr",
    "ens_rennes": "www.ens-rennes.fr",
}
_INTRO = {
    "itrf": "Sujets ITRF vérifiés, session {annee}.",
    "ens_lyon": "Sujets de l'ENS de Lyon (lettres et sciences humaines) vérifiés, session {annee}.",
    "evc": "Sujets EVC (praticiens diplômés hors UE, CNG) vérifiés, session {annee}.",
    "banque_pt": "Sujets de la Banque PT vérifiés, session {annee}.",
    "enm": "Annales ENM (professionnel et complémentaire), session {annee}.",
    "ens_rennes": "Sujet de l'ENS Rennes (Droit-économie) vérifié, session {annee}.",
}

LOTS_VAGUE_2 = (
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "31",
    "32",
    "33",
    "34",
    "35",
)


@dataclass(frozen=True)
class Fiche:
    domaine: str
    concours: str
    filiere: str
    matiere: str
    annee: int
    url: str

    def tient(self) -> bool:
        return (
            len(self.concours) <= _CONCOURS_MAX
            and len(self.filiere) <= _FILIERE_MAX
            and len(self.matiere) <= _MATIERE_MAX
            and len(slug(self.concours, self.filiere, self.matiere, self.annee)) <= _SLUG_MAX
        )


def _couper(texte: str, plafond: int) -> str:
    texte = " ".join(texte.split())
    if len(texte) <= plafond:
        return texte
    coupe = texte.rfind(" ", 0, plafond)
    if coupe < plafond // 2:
        coupe = plafond
    return texte[:coupe].rstrip(" —-,")


def _sans_point(texte: str) -> str:
    """Retire les extensions et les points : un slug Django n'accepte pas « . »."""
    texte = re.sub(r"(?i)\.(pdf|zip|docx?|xlsx?)\b", "", texte)
    return " ".join(texte.replace(".", " ").split())


def _annee(session: str) -> int:
    annee = session.strip()
    if not _ANNEE.fullmatch(annee):
        raise ValueError(f"session non annuelle : {session!r}")
    return int(annee)


def _domaine(ligne: dict[str, str]) -> str:
    concours = ligne["concours"]
    url = ligne.get("url") or ""
    if concours.startswith("ITRF"):
        return "itrf"
    if concours.startswith("ENS de Lyon") or "ens-lyon.fr" in url:
        return "ens_lyon"
    if concours.startswith("EVC") or "cng.sante.fr" in url:
        return "evc"
    if concours == "Banque PT" or "banquept.fr" in url:
        return "banque_pt"
    if concours.startswith("ENM"):
        return "enm"
    if concours.startswith("ENS Rennes") or "ens-rennes.fr" in url:
        return "ens_rennes"
    raise ValueError(f"domaine inconnu : {concours!r}")


def _concours(ligne: dict[str, str]) -> str:
    brut = " ".join(ligne["concours"].split())
    if brut.startswith("ITRF"):
        return "ITRF"
    if brut.startswith("ENS de Lyon"):
        return "ENS de Lyon"
    if brut.startswith("ENS Rennes"):
        return "ENS Rennes"
    if len(brut) > _CONCOURS_MAX:
        raise ValueError(f"concours trop long : {brut!r}")
    return brut


def _filiere(ligne: dict[str, str]) -> str:
    if ligne["concours"].startswith("ITRF"):
        lettre, grade, _code, _titre = _itrf(ligne["concours"])
        return f"BAP {lettre} — {grade}"
    voie = " ".join(ligne["voie_filiere"].split())
    if len(voie) > _FILIERE_MAX:
        raise ValueError(f"filière trop longue : {voie!r}")
    return voie


def _itrf(concours: str) -> tuple[str, str, str, str]:
    trouve = _ITRF.match(" ".join(concours.split()))
    if not trouve:
        raise ValueError(f"concours ITRF illisible : {concours!r}")
    return trouve.group(1), trouve.group(2).strip(), trouve.group(3), trouve.group(4).strip()


def _kind(epreuve: str) -> str:
    bas = epreuve.lower()
    if "admissibilit" in bas:
        return "admissibilité"
    if "admission" in bas:
        return "admission"
    return "épreuve"


def _lieu(texte: str, code: str) -> str:
    """Lieu ou annexe, une fois retirés l'année, le grade, le code et « ext »."""
    propre = texte.replace("_", " ").replace("-", " ")
    propre = " ".join(propre.split()).lstrip("+").strip()
    propre = re.sub(r"^\d{4}\s+", "", propre)
    propre = re.sub(r"(?i)^(tch|asi)\s+", "", propre)
    propre = re.sub(rf"(?i){re.escape(code)}\s+", "", propre)
    propre = re.sub(r"(?i)^ext\s+admiss\w*\s+", "", propre)
    return propre.strip(" —-,")


def _lieu_lien(ligne: dict[str, str], code: str) -> str:
    trouve = _LIEN.search(ligne.get("remarque") or "")
    texte = trouve.group(1) if trouve else (ligne.get("epreuve") or "")
    return _lieu(texte, code)


def _lieu_fichier(url: str, code: str) -> str:
    nom = unquote(Path(urlsplit(url).path).name)
    nom = re.sub(r"(?i)\.(pdf|docx?|xlsx?|zip)$", "", nom)
    nom = re.sub(r"(?i)-pdf$", "", nom)
    nom = re.sub(r"_\d{10,}.*$", "", nom)
    return _lieu(nom, code)


def _identifiant(url: str) -> str:
    trouve = _IDENTIFIANT.search(unquote(urlsplit(url).path))
    return trouve.group(1) if trouve else ""


def _lieux_uniques(lignes: list[dict[str, str]], code: str) -> list[str]:
    """Un lieu lisible par fichier, distinct à l'intérieur du groupe.

    Le libellé du lien prime. Le nom de fichier ne sert que s'il sépare des liens
    identiques (deux PDF du même intitulé, dont une annexe).
    """
    liens = [_lieu_lien(ligne, code) for ligne in lignes]
    fichiers = [_lieu_fichier(ligne["url"], code) for ligne in lignes]
    if len(set(liens)) == len(liens) and all(liens):
        return liens
    choisis = fichiers if len(set(fichiers)) == len(fichiers) and all(fichiers) else liens
    comptes = defaultdict(int)
    for lieu in choisis:
        comptes[lieu] += 1
    sortie = []
    for ligne, lieu in zip(lignes, choisis, strict=True):
        if comptes[lieu] > 1:
            identifiant = _identifiant(ligne["url"])
            lieu = f"{lieu} {identifiant}".strip() if identifiant else lieu
        sortie.append(lieu or _identifiant(ligne["url"]) or "fichier")
    return sortie


def _base_autre(ligne: dict[str, str]) -> str:
    # Le libellé de lot « Annales (note de synthese…) » ferait prendre l'archive
    # entière pour une synthèse. Le concours mélange plusieurs épreuves écrites.
    if ligne["concours"].startswith("ENM"):
        return "Annales écrites"
    epreuve = " ".join(ligne["epreuve"].split())
    if " — " in epreuve:
        epreuve = epreuve.split(" — ", 1)[0].strip()
    return epreuve


def _libelle_lien(ligne: dict[str, str]) -> str:
    trouve = _LIEN.search(ligne.get("remarque") or "")
    if trouve:
        return " ".join(trouve.group(1).split())
    return _identifiant(ligne.get("url") or "") or "fichier"


def _matiere_itrf(code: str, kind: str, titre: str, lieu: str, plusieurs: bool) -> str:
    if not plusieurs:
        texte = f"{code} — {kind}"
        if titre:
            texte = f"{texte} — {titre}"
        return _couper(texte, 120)
    texte = f"{code} — {kind} — {lieu}" if lieu else f"{code} — {kind}"
    if titre and len(texte) + 3 + len(titre) <= 120:
        texte = f"{texte} — {titre}"
    return _couper(texte, 120)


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

    itrf: dict[tuple, list[dict[str, str]]] = defaultdict(list)
    autres: dict[tuple, list[dict[str, str]]] = defaultdict(list)
    for ligne in retenues:
        if ligne["concours"].startswith("ITRF"):
            _lettre, _grade, code, _titre = _itrf(ligne["concours"])
            itrf[(code, _kind(ligne["epreuve"]), _annee(ligne["session"]))].append(ligne)
        else:
            autres[
                (_concours(ligne), _filiere(ligne), _base_autre(ligne), _annee(ligne["session"]))
            ].append(ligne)

    prepares: list[tuple[dict[str, str], str]] = []
    for (code, kind, _annee_groupe), membres in itrf.items():
        lieux = _lieux_uniques(membres, code) if len(membres) > 1 else [""] * len(membres)
        for ligne, lieu in zip(membres, lieux, strict=True):
            _lettre, _grade, _code, titre = _itrf(ligne["concours"])
            matiere = _matiere_itrf(code, kind, titre, lieu, len(membres) > 1)
            prepares.append((ligne, matiere))
    for _cle, membres in autres.items():
        for ligne in membres:
            matiere = _base_autre(ligne)
            if len(membres) > 1:
                matiere = _couper(f"{matiere} — {_libelle_lien(ligne)}", 120)
            prepares.append((ligne, matiere))

    occupes = set(slugs_deja)
    sortie: list[Fiche] = []
    for ligne, matiere in prepares:
        concours = _concours(ligne)
        filiere = _filiere(ligne)
        annee = _annee(ligne["session"])
        matiere = _sans_point(_couper(matiere, _MATIERE_MAX))
        base = matiere
        numero = 2
        while slug(concours, filiere, matiere, annee) in occupes:
            matiere = _couper(f"{base} ({numero})", _MATIERE_MAX)
            numero += 1
            if numero > 20:
                raise ValueError(f"slug saturé : {base!r}")
        while len(slug(concours, filiere, matiere, annee)) > _SLUG_MAX and len(matiere) > 24:
            matiere = _couper(matiere, len(matiere) - 8)
        fiche = Fiche(_domaine(ligne), concours, filiere, matiere, annee, ligne["url"])
        if not fiche.tient():
            raise ValueError(f"fiche hors catalogue : {fiche}")
        occupes.add(slug(concours, filiere, matiere, annee))
        sortie.append(fiche)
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


def rendre_module(domaine: str, annee: int, fiches: list[Fiche]) -> str:
    hote = _HOTES[domaine]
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
    intro = _INTRO[domaine].format(annee=annee)
    return (
        f'"""{intro}\n'
        "\n"
        f"Lien seulement : le fichier reste sur {hote}. Produit par\n"
        f"``scripts/{_MARQUEUR}``.\n"
        '"""\n'
        "\n"
        "from ..banques import EpreuveExterne\n"
        "\n"
        "EPREUVES = [\n"
        f"{corps}\n"
        "]\n"
    )


def ecrire_modules(fiches: list[Fiche], dossier: Path) -> list[Path]:
    par_fichier: dict[tuple[str, int], list[Fiche]] = defaultdict(list)
    for fiche in fiches:
        par_fichier[(fiche.domaine, fiche.annee)].append(fiche)
    ecrits = []
    for domaine, annee in sorted(par_fichier):
        chemin = dossier / f"{domaine}_{annee}.py"
        chemin.write_text(
            rendre_module(domaine, annee, par_fichier[(domaine, annee)]), encoding="utf-8"
        )
        ecrits.append(chemin)
    attendus = {chemin.name for chemin in ecrits}
    for chemin in dossier.glob("*.py"):
        if chemin.name.startswith("_") or chemin.name in attendus:
            continue
        if _MARQUEUR in chemin.read_text(encoding="utf-8")[:800]:
            chemin.unlink()
    return ecrits


def lire_rendus(dossier: Path, numeros: tuple[str, ...] = LOTS_VAGUE_2) -> list[dict[str, str]]:
    lignes: list[dict[str, str]] = []
    for numero in numeros:
        chemin = dossier / f"lot-{numero}.rendu.tsv"
        with chemin.open(encoding="utf-8", newline="") as fichier:
            lignes.extend(csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE))
    return lignes


def identites_occupees(dossier: Path) -> tuple[set[str], set[str]]:
    """URL et slugs du registre, hors fichiers que cette commande réécrit."""
    urls = {e.sujet_url for e in BANQUES_EXTERNES if e.sujet_url}
    slugs = {slug(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES}
    for chemin in dossier.glob("*.py"):
        if _MARQUEUR not in chemin.read_text(encoding="utf-8")[:800]:
            continue
        nom = f"bellecopie.corpus.banques_donnees.{chemin.stem}"
        import importlib

        for epreuve in importlib.import_module(nom).EPREUVES:
            if epreuve.sujet_url:
                urls.discard(epreuve.sujet_url)
            slugs.discard(slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee))
    return urls, slugs


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument(
        "--rendus",
        type=Path,
        default=Path("docs/couverture-nationale/collecte-masse/recup-manuelle"),
    )
    analyseur.add_argument(
        "--dossier",
        type=Path,
        default=Path("src/bellecopie/corpus/banques_donnees"),
    )
    args = analyseur.parse_args(argv)
    urls, slugs = identites_occupees(args.dossier)
    fiches = fiches_depuis(lire_rendus(args.rendus), urls, slugs)
    ecrits = ecrire_modules(fiches, args.dossier)
    if ecrits:
        subprocess.run([sys.executable, "-m", "ruff", "format", *map(str, ecrits)], check=False)
    par_domaine: dict[str, int] = defaultdict(int)
    for fiche in fiches:
        par_domaine[fiche.domaine] += 1
    detail = ", ".join(f"{domaine} {nombre}" for domaine, nombre in sorted(par_domaine.items()))
    print(f"{len(fiches)} fiches ({detail}), {len(ecrits)} fichiers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
