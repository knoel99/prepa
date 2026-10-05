"""Aération des corrigés Markdown (#144), compatible avec les blocs (#84).

Une phrase qui contient au moins deux notations mathématiques déjà présentes
(``$…$``, ``$$…$$``, ``\\(…\\)``, ``\\[…\\]``) est séparée de ses voisines par
une ligne vide. La phrase elle-même reste **une seule ligne** : on ne la
découpe pas entre les formules, pour ne pas multiplier les blocs de
commentaire. Les titres (``#`` à ``####``), les clôtures, les tableaux et les
formules affichées (``$$``, ``\\[…\\]``, environnements) ne sont pas réécrits.

Aucune écriture R2. Les six clés de corrections ponctuelles (#123) sont
refusées à l'écriture.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

# Corrections ponctuelles déjà posées. Même liste que la mise en forme #123.
CLES_PROTEGEES = frozenset(
    {
        "copies/mines-ponts/pc/chimie/2026/claude-code.md",
        "copies/x-ens/mpi/informatique-c/2026/opus.md",
        "copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md",
        "copies/ccinp/mp/sciences-industrielles/2026/claude-code.md",
        "copies/x-ens/mp/maths-a/2022/sonnet-programme.md",
        "copies/x-ens/mp/maths-a/2022/haiku-annales.md",
    }
)

_FERMANTS = set("*_\"»”')]}>")
_OUVRANTS = set("«\"“'")
_BLANCS = set(" \t\n\u00a0\u202f")
_ABREV = frozenset(
    {
        "cf",
        "etc",
        "vol",
        "fig",
        "vs",
        "al",
        "env",
        "av",
        "dr",
        "pr",
        "mme",
        "mlle",
        "chap",
        "art",
        "resp",
        "approx",
        "nos",
        "eq",
        "th",
        "prop",
        "rem",
    }
)
# Pas les « 1. » : dans les corrigés ce sont des renvois (figure 1, question 1),
# pas des listes. Les traiter comme items insère une ligne vide au second passage.
_ITEM = re.compile(r"^[ \t]*[-*+•][ \t]+")
_TITRE = re.compile(r"^#{1,6}[ \t]")
_REGLE = re.compile(r"^(-{3,}|\*{3,}|_{3,})$")
_ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")


class CleProtegeeError(RuntimeError):
    """La clé fait partie des corrections ponctuelles : on n'écrit pas."""

    def __init__(self, cle: str):
        self.cle = cle
        super().__init__(f"Clé protégée, non réécrite : {cle}")


class AerationIncoherente(RuntimeError):
    """Le résultat ne se limite pas à des blancs, ou casse un bloc protégé."""

    def __init__(self, raisons: list[str]):
        self.raisons = raisons
        super().__init__("aération incohérente : " + ", ".join(raisons))


def refuser_cle(cle: str) -> None:
    """Lève si ``cle`` est une des six clés protégées."""
    if cle in CLES_PROTEGEES:
        raise CleProtegeeError(cle)


def compter_notations(texte: str) -> int:
    """Nombre de notations mathématiques dans ``texte`` (hors code en backticks)."""
    return sum(1 for genre, _a, _b in _plages(texte) if genre == "math")


def meme_contenu(avant: str, apres: str) -> bool:
    """Vrai si seuls les blancs diffèrent."""
    return re.sub(r"\s+", "", avant) == re.sub(r"\s+", "", apres)


def titres(texte: str) -> list[str]:
    """Lignes de titre ATX, dans l'ordre."""
    return [ligne for ligne in texte.splitlines() if _TITRE.match(ligne)]


def aerer(markdown: str) -> str:
    """Insère des lignes vides autour des phrases denses. Ne réécrit pas le fond."""
    if markdown == "":
        return ""
    segments = _segmenter(markdown)
    if "".join(morceau for _genre, morceau in segments) != markdown:
        raise AerationIncoherente(["segmentation"])
    rendus: list[str] = []
    metas: list[tuple[bool, bool] | None] = []
    for genre, morceau in segments:
        if genre == "prose":
            rendu, avant, apres = _aerer_prose(morceau)
        elif genre == "quote":
            rendu, avant, apres = _aerer_citation(morceau)
        else:
            rendu, avant, apres = morceau, False, False
        rendus.append(rendu)
        metas.append((avant, apres) if genre in {"prose", "quote"} else None)

    pieces: list[str] = []
    for indice, morceau in enumerate(rendus):
        if pieces and _jonction_a_aerer(metas, indice):
            deja = _nouvelles_lignes_en_queue(pieces, morceau)
            if deja < 2:
                pieces[-1] = pieces[-1] + ("\n" * (2 - deja))
        pieces.append(morceau)
    resultat = "".join(pieces)
    raisons = _problemes(markdown, resultat)
    if raisons:
        raise AerationIncoherente(raisons)
    return resultat


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="bellecopie aerer",
        description=(
            "Aère un corrigé Markdown : ligne vide autour d'une phrase qui "
            "contient au moins deux notations mathématiques. N'envoie rien vers R2 "
            "et refuse les clés de corrections ponctuelles."
        ),
    )
    ap.add_argument("sources", nargs="+", type=Path, help="fichiers Markdown")
    ap.add_argument("--sortie", type=Path, help="fichier .md (une source) ou dossier")
    ap.add_argument(
        "--cle",
        action="append",
        default=[],
        help="clé R2 copies/… à refuser si elle est protégée (répétable, dans l'ordre)",
    )
    args = ap.parse_args(argv)
    if args.sortie and len(args.sources) != 1 and args.sortie.suffix == ".md":
        ap.error("--sortie fichier.md exige une seule source.")
    if args.cle and len(args.cle) not in {1, len(args.sources)}:
        ap.error("--cle : une clé pour toutes les sources, ou une par source.")

    erreurs = 0
    for indice, source in enumerate(args.sources):
        cle = _cle_de(args.cle, indice, len(args.sources))
        if cle:
            try:
                refuser_cle(cle)
            except CleProtegeeError as exc:
                print(exc, file=sys.stderr)
                erreurs += 1
                continue
        if not source.is_file():
            print(f"introuvable : {source}", file=sys.stderr)
            erreurs += 1
            continue
        try:
            resultat = aerer(source.read_text(encoding="utf-8"))
        except (UnicodeError, AerationIncoherente) as exc:
            print(f"{source} : {exc}", file=sys.stderr)
            erreurs += 1
            continue
        destination = _destination(source, args.sortie)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(resultat, encoding="utf-8")
        print(f"[écrit] {destination}")
    return 1 if erreurs else 0


def _cle_de(cles: list[str], indice: int, nombre: int) -> str | None:
    if not cles:
        return None
    if len(cles) == 1:
        return cles[0]
    return cles[indice] if nombre else None


def _destination(source: Path, sortie: Path | None) -> Path:
    if sortie is None or sortie.suffix == ".md":
        return source if sortie is None else sortie
    return sortie / source.name


def _jonction_a_aerer(metas: list[tuple[bool, bool] | None], indice: int) -> bool:
    precedent = metas[indice - 1]
    courant = metas[indice]
    apres = bool(precedent and precedent[1])
    avant = bool(courant and courant[0])
    return apres or avant


def _nouvelles_lignes_en_queue(pieces: list[str], suivant: str) -> int:
    """Sauts de ligne déjà présents entre le dernier texte et ``suivant``."""
    nombre = 0
    for morceau in reversed(pieces):
        indice = len(morceau) - 1
        while indice >= 0 and morceau[indice] == "\n":
            nombre += 1
            indice -= 1
        if indice >= 0:
            break
    indice = 0
    while indice < len(suivant) and suivant[indice] == "\n":
        nombre += 1
        indice += 1
    return nombre


def _problemes(avant: str, apres: str) -> list[str]:
    soucis: list[str] = []
    if not meme_contenu(avant, apres):
        soucis.append("contenu")
    if titres(avant) != titres(apres):
        soucis.append("titres")
    return soucis


def _segmenter(texte: str) -> list[tuple[str, str]]:
    """Morceaux ``prose``, ``quote`` ou ``fixe`` dont la concaténation vaut ``texte``."""
    lignes = texte.splitlines(keepends=True)
    if not lignes:
        return [("fixe", texte)] if texte else []
    morceaux: list[tuple[str, str]] = []
    tampon: list[str] = []

    def vider() -> None:
        if tampon:
            morceaux.append(("prose", "".join(tampon)))
            tampon.clear()

    indice = 0
    total = len(lignes)
    while indice < total:
        ligne = lignes[indice]
        nu = ligne.rstrip("\r\n")
        if nu.strip() == "":
            vider()
            morceaux.append(("fixe", ligne))
            indice += 1
            continue
        if nu.lstrip().startswith("```"):
            vider()
            fin = indice + 1
            while fin < total and not lignes[fin].lstrip().startswith("```"):
                fin += 1
            if fin < total:
                fin += 1
            morceaux.append(("fixe", "".join(lignes[indice:fin])))
            indice = fin
            continue
        if _ouvre_affichage(nu):
            vider()
            fin = _fermer_affichage(lignes, indice)
            morceaux.append(("fixe", "".join(lignes[indice:fin])))
            indice = fin
            continue
        if _ouvre_environnement(nu):
            vider()
            fin = _fermer_environnement(lignes, indice)
            morceaux.append(("fixe", "".join(lignes[indice:fin])))
            indice = fin
            continue
        if nu.lstrip().startswith("|"):
            vider()
            fin = indice
            while fin < total and lignes[fin].lstrip().startswith("|"):
                fin += 1
            morceaux.append(("fixe", "".join(lignes[indice:fin])))
            indice = fin
            continue
        if _TITRE.match(nu) or _REGLE.fullmatch(nu.strip()):
            vider()
            morceaux.append(("fixe", ligne))
            indice += 1
            continue
        if nu.lstrip().startswith(">"):
            fin = indice
            while fin < total and lignes[fin].lstrip().startswith(">"):
                fin += 1
            if fin - indice >= 2:
                vider()
                morceaux.append(("quote", "".join(lignes[indice:fin])))
                indice = fin
                continue
        tampon.append(ligne)
        indice += 1
    vider()
    return morceaux


def _nb_dollars_doubles(ligne: str) -> int:
    nombre = 0
    indice = 0
    while True:
        trouve = ligne.find("$$", indice)
        if trouve < 0:
            return nombre
        if trouve > 0 and ligne[trouve - 1] == "\\":
            indice = trouve + 2
            continue
        nombre += 1
        indice = trouve + 2


def _ouvre_affichage(nu: str) -> bool:
    if _nb_dollars_doubles(nu) % 2 == 1:
        return True
    debut = nu.lstrip()
    return debut.startswith("\\[") and not debut.startswith("\\\\[") and "\\]" not in debut


def _ferme_crochet(ligne: str) -> bool:
    indice = 0
    while True:
        trouve = ligne.find("\\]", indice)
        if trouve < 0:
            return False
        if trouve == 0 or ligne[trouve - 1] != "\\":
            return True
        indice = trouve + 2


def _fermer_affichage(lignes: list[str], debut: int) -> int:
    nu = lignes[debut].rstrip("\r\n")
    if _nb_dollars_doubles(nu) % 2 == 1:
        total = 0
        indice = debut
        while indice < len(lignes):
            total += _nb_dollars_doubles(lignes[indice].rstrip("\r\n"))
            indice += 1
            if total % 2 == 0:
                return indice
        return indice
    indice = debut + 1
    while indice < len(lignes):
        if _ferme_crochet(lignes[indice]):
            return indice + 1
        indice += 1
    return indice


def _balance_environnement(ligne: str) -> int:
    pile: list[str] = []
    for motif in _ENV.finditer(ligne):
        if motif.group(1) == "begin":
            pile.append(motif.group(2))
        elif pile and pile[-1] == motif.group(2):
            pile.pop()
    return len(pile)


def _ouvre_environnement(nu: str) -> bool:
    return "\\begin{" in nu and _balance_environnement(nu) > 0


def _fermer_environnement(lignes: list[str], debut: int) -> int:
    pile: list[str] = []
    indice = debut
    while indice < len(lignes):
        for motif in _ENV.finditer(lignes[indice]):
            if motif.group(1) == "begin":
                pile.append(motif.group(2))
            elif pile and pile[-1] == motif.group(2):
                pile.pop()
        indice += 1
        if not pile:
            return indice
    return indice


def _aerer_prose(morceau: str) -> tuple[str, bool, bool]:
    if not morceau.strip():
        return morceau, False, False
    fin = morceau.endswith("\n")
    corps = morceau[:-1] if fin else morceau
    lignes = corps.split("\n")
    nouvelles, avant, apres = _aerer_lignes(lignes)
    if nouvelles == lignes:
        return morceau, avant, apres
    texte = "\n".join(nouvelles)
    if fin:
        texte += "\n"
    return texte, avant, apres


def _aerer_citation(morceau: str) -> tuple[str, bool, bool]:
    fin = morceau.endswith("\n")
    corps = morceau[:-1] if fin else morceau
    lignes = corps.split("\n")
    internes: list[str] = []
    for ligne in lignes:
        if ligne.startswith("> "):
            internes.append(ligne[2:])
        elif ligne.startswith(">"):
            internes.append(ligne[1:])
        else:
            return morceau, False, False
    nouvelles, avant, apres = _aerer_lignes(internes)
    if nouvelles == internes:
        return morceau, avant, apres
    rendu = []
    for ligne in nouvelles:
        rendu.append("" if ligne == "" else "> " + ligne)
    texte = "\n".join(rendu)
    if fin:
        texte += "\n"
    return texte, avant, apres


def _aerer_lignes(lignes: list[str]) -> tuple[list[str], bool, bool]:
    unites = _decouper_items(lignes)
    sortie: list[str] = []
    premier: bool | None = None
    dernier = False
    for unite in unites:
        lignes_unite, avant, apres = _aerer_unite(unite)
        if sortie and (dernier or avant):
            sortie.append("")
        sortie.extend(lignes_unite)
        if premier is None:
            premier = avant
        dernier = apres
    return sortie, bool(premier), dernier


def _decouper_items(lignes: list[str]) -> list[list[str]]:
    unites: list[list[str]] = []
    courante: list[str] = []
    for ligne in lignes:
        if courante and _ITEM.match(ligne):
            unites.append(courante)
            courante = [ligne]
        else:
            courante.append(ligne)
    if courante:
        unites.append(courante)
    return unites


def _aerer_unite(lignes: list[str]) -> tuple[list[str], bool, bool]:
    texte = "\n".join(lignes)
    phrases = _phrases(texte)
    if not phrases or not any(phrase.dense for phrase in phrases):
        return lignes, False, False
    morceaux: list[str] = []
    indice = 0
    while indice < len(phrases):
        phrase = phrases[indice]
        if phrase.dense:
            morceaux.append(_une_ligne(texte[phrase.debut : phrase.fin]))
            indice += 1
            continue
        fin = indice
        while fin < len(phrases) and not phrases[fin].dense:
            fin += 1
        morceaux.append(texte[phrases[indice].debut : phrases[fin - 1].fin])
        indice = fin
    lignes_out: list[str] = []
    for rang, morceau in enumerate(morceaux):
        if rang:
            lignes_out.append("")
        lignes_out.extend(morceau.split("\n"))
    return lignes_out, phrases[0].dense, phrases[-1].dense


def _continuation(ligne: str) -> bool:
    """Vrai si la ligne prolonge la phrase, pas si elle ouvre un nouveau bloc."""
    if not ligne or _ITEM.match(ligne):
        return False
    premier = ligne[0]
    if premier.islower() or premier in "$\\([,;:":
        return True
    return premier in "«\"“'" and len(ligne) > 1 and ligne[1].islower()


def _une_ligne(fragment: str) -> str:
    """Recolle les retours à la ligne internes, sans fusionner deux amorces."""
    lignes = [partie.strip() for partie in fragment.split("\n") if partie.strip()]
    if not lignes:
        return ""
    acc = [lignes[0]]
    for ligne in lignes[1:]:
        if _continuation(ligne):
            if acc[-1].endswith("-"):
                acc[-1] = acc[-1] + ligne
            else:
                acc[-1] = f"{acc[-1]} {ligne}"
        else:
            acc.append(ligne)
    return "\n".join(acc)


@dataclass
class _Phrase:
    debut: int
    fin: int
    dense: bool


def _phrases(texte: str) -> list[_Phrase]:
    if not texte.strip():
        return []
    plages = _plages(texte)
    coupures: list[int] = []
    indice = 0
    taille = len(texte)
    while indice < taille:
        saute = _sauter(plages, indice)
        if saute > indice:
            indice = saute
            continue
        if _est_fin_de_phrase(texte, indice):
            coupures.append(_fin_apres_ponctuation(texte, indice))
            indice = coupures[-1]
            continue
        indice += 1

    zones: list[tuple[int, int]] = []
    debut = 0
    for fin in coupures:
        zones.append((debut, fin))
        debut = fin
    if debut < taille:
        zones.append((debut, taille))

    phrases: list[_Phrase] = []
    for debut_zone, fin_zone in zones:
        segment = texte[debut_zone:fin_zone]
        gauche = len(segment) - len(segment.lstrip())
        droite = len(segment) - len(segment.rstrip())
        debut_phrase = debut_zone + gauche
        fin_phrase = fin_zone - droite
        if debut_phrase >= fin_phrase:
            continue
        contenu = texte[debut_phrase:fin_phrase]
        phrases.append(_Phrase(debut_phrase, fin_phrase, compter_notations(contenu) >= 2))
    return phrases


def _fin_apres_ponctuation(texte: str, indice: int) -> int:
    if texte.startswith("...", indice):
        fin = indice + 3
    elif texte[indice] == "…":
        fin = indice + 1
    else:
        fin = indice + 1
    while fin < len(texte) and texte[fin] in _FERMANTS:
        fin += 1
    return fin


def _est_fin_de_phrase(texte: str, indice: int) -> bool:
    caractere = texte[indice]
    if caractere not in ".!?…":
        return False
    if caractere == "." and indice + 1 < len(texte) and texte[indice + 1] == ".":
        return False
    if caractere == "." and _est_abreviation(texte, indice):
        return False
    fin = _fin_apres_ponctuation(texte, indice)
    if fin >= len(texte):
        return True
    if texte[fin] not in _BLANCS:
        return False
    curseur = fin
    while curseur < len(texte) and texte[curseur] in _BLANCS:
        curseur += 1
    while curseur < len(texte) and texte[curseur] in _OUVRANTS:
        curseur += 1
    while curseur < len(texte) and texte[curseur] in "*_":
        curseur += 1
    if curseur >= len(texte):
        return True
    return texte[curseur].isupper()


def _est_abreviation(texte: str, indice: int) -> bool:
    curseur = indice - 1
    while curseur >= 0 and texte[curseur] in "*_":
        curseur -= 1
    if curseur < 0 or not texte[curseur].isalpha():
        return False
    fin = curseur + 1
    while curseur >= 0 and texte[curseur].isalpha():
        curseur -= 1
    mot = texte[curseur + 1 : fin]
    if len(mot) == 1:
        return True
    return mot.casefold() in _ABREV


def _plages(texte: str) -> list[tuple[str, int, int]]:
    plages: list[tuple[str, int, int]] = []
    indice = 0
    taille = len(texte)
    while indice < taille:
        if texte.startswith("\\$", indice):
            indice += 2
            continue
        if texte[indice] == "`":
            fin = texte.find("`", indice + 1)
            if fin < 0:
                break
            plages.append(("code", indice, fin + 1))
            indice = fin + 1
            continue
        if texte.startswith("$$", indice):
            fin = texte.find("$$", indice + 2)
            if fin < 0:
                break
            plages.append(("math", indice, fin + 2))
            indice = fin + 2
            continue
        if texte[indice] == "$":
            fin = texte.find("$", indice + 1)
            if fin < 0 or "\n" in texte[indice + 1 : fin]:
                indice += 1
                continue
            plages.append(("math", indice, fin + 1))
            indice = fin + 1
            continue
        if texte.startswith("\\(", indice):
            fin = texte.find("\\)", indice + 2)
            if fin < 0 or "\n" in texte[indice + 2 : fin]:
                indice += 2
                continue
            plages.append(("math", indice, fin + 2))
            indice = fin + 2
            continue
        if texte.startswith("\\[", indice) and (indice == 0 or texte[indice - 1] != "\\"):
            fin = texte.find("\\]", indice + 2)
            if fin < 0:
                indice += 2
                continue
            plages.append(("math", indice, fin + 2))
            indice = fin + 2
            continue
        indice += 1
    return plages


def _sauter(plages: list[tuple[str, int, int]], indice: int) -> int:
    for _genre, debut, fin in plages:
        if indice < debut:
            return indice
        if debut <= indice < fin:
            return fin
    return indice
