"""Réintègre les TSV d'une récupération manuelle dans un lot de collecte.

Remplace chaque ligne de même identification (lot, concours, voie, épreuve, session,
zone, type) encore ouverte, puis insère les pièces juste après leur ligne principale.
Un second passage ne change rien.

Vague 1 (education.gouv.fr, lignes encore ``bloque``) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --lot docs/couverture-nationale/collecte-masse/lot-A.tsv \
        --rendus docs/couverture-nationale/collecte-masse/recup-manuelle

Vague 2 (lots 18 à 25 et 31 à 35, colonne ``lot`` = lettre du fichier) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 2
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict, deque
from collections.abc import Callable
from pathlib import Path

COLONNES_ID = ("lot", "concours", "voie_filiere", "epreuve", "session", "zone", "type")
PAGE_EDUCATION = "https://www.education.gouv.fr/"
MARQUEUR_PIECE = "pièce supplémentaire"
MARQUEURS_PIECE = (MARQUEUR_PIECE, "pièce complémentaire")
STATUTS_REPRIS = frozenset({"bloque", "douteux", "incomplet"})
# Rendus de la vague 2. Les lots 01 à 17 sont déjà dans le lot A.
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


def lire(chemin: Path) -> tuple[list[str], list[dict[str, str]]]:
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE)
        colonnes = list(lecteur.fieldnames or [])
        return colonnes, list(lecteur)


def ecrire(chemin: Path, colonnes: list[str], lignes: list[dict[str, str]]) -> None:
    provisoire = chemin.with_name(chemin.name + ".partiel")
    with provisoire.open("w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(
            fichier,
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


def cle(ligne: dict[str, str]) -> tuple[str, ...]:
    return tuple(ligne[c] for c in COLONNES_ID)


def est_piece(ligne: dict[str, str]) -> bool:
    remarque = ligne.get("remarque") or ""
    return any(marqueur in remarque for marqueur in MARQUEURS_PIECE)


def remplacable_education(ligne: dict[str, str]) -> bool:
    """Vague 1 : ligne encore bloquée sur la page du ministère."""
    return ligne.get("page_consultee") == PAGE_EDUCATION and ligne.get("statut") == "bloque"


def remplacable_reprise(ligne: dict[str, str]) -> bool:
    """Vague 2 : ligne encore ouverte (bloquée, douteuse ou incomplète)."""
    return ligne.get("statut") in STATUTS_REPRIS


def ecrire_brut(chemin: Path, colonnes: list[str], lignes: list[dict[str, str]]) -> None:
    """Écrit le TSV tel que ``lire`` le relit, sans rééchapper les barres obliques.

    Le lecteur officiel ne consomme pas ``escapechar`` : une écriture csv qui
    échappe ``\\`` et ``"`` doublerait les séquences déjà présentes dans les lots.
    """
    blocs = ["\t".join(colonnes)]
    for ligne in lignes:
        champs = [ligne.get(colonne, "") for colonne in colonnes]
        for champ in champs:
            if "\t" in champ or "\n" in champ or "\r" in champ:
                raise ValueError("champ avec tabulation ou saut de ligne")
        blocs.append("\t".join(champs))
    provisoire = chemin.with_name(chemin.name + ".partiel")
    provisoire.write_text("\n".join(blocs) + "\n", encoding="utf-8")
    provisoire.replace(chemin)


def _empreinte(ligne: dict[str, str], colonnes: list[str]) -> tuple[str, ...]:
    return tuple(ligne.get(c, "") for c in colonnes)


def deja_reintegre(
    lot: list[dict[str, str]], rendus: list[dict[str, str]], colonnes: list[str]
) -> bool:
    """Vrai si les lignes rendues sont déjà dans le lot, pièces comprises."""
    cles = {cle(ligne) for ligne in rendus}
    presentes = Counter(_empreinte(ligne, colonnes) for ligne in lot if cle(ligne) in cles)
    attendues = Counter(_empreinte(ligne, colonnes) for ligne in rendus)
    return presentes == attendues


def reintegrer(
    lot: list[dict[str, str]],
    rendus: list[dict[str, str]],
    *,
    remplacable: Callable[[dict[str, str]], bool] = remplacable_education,
) -> tuple[list[dict[str, str]], int, int]:
    """Renvoie le lot réintégré, le nombre de remplacements et le nombre de pièces.

    Lève ``ValueError`` si une pièce n'a pas de ligne principale ou si les
    identifications ne tombent pas sur les lignes encore ouvertes.
    """
    slots = [{"ligne": dict(ligne), "pieces": []} for ligne in lot]
    files: dict[tuple[str, ...], deque[int]] = {}
    for index, slot in enumerate(slots):
        ligne = slot["ligne"]
        if remplacable(ligne):
            files.setdefault(cle(ligne), deque()).append(index)

    principales = [ligne for ligne in rendus if not est_piece(ligne)]
    besoin = Counter(cle(ligne) for ligne in principales)
    for identification, nombre in sorted(besoin.items()):
        if len(files.get(identification, ())) != nombre:
            raise ValueError(
                f"identification {identification!r} : {nombre} ligne(s) rendue(s), "
                f"{len(files.get(identification, ()))} ligne(s) à remplacer"
            )

    remplacees = 0
    pieces = 0
    derniere: dict[tuple[str, ...], int] = {}
    for ligne in rendus:
        identification = cle(ligne)
        if est_piece(ligne):
            if identification not in derniere:
                raise ValueError(f"pièce sans ligne principale : {identification!r}")
            slots[derniere[identification]]["pieces"].append(dict(ligne))
            pieces += 1
            continue
        index = files[identification].popleft()
        slots[index]["ligne"] = dict(ligne)
        derniere[identification] = index
        remplacees += 1

    sortie: list[dict[str, str]] = []
    for slot in slots:
        sortie.append(slot["ligne"])
        sortie.extend(slot["pieces"])
    return sortie, remplacees, pieces


def charger_rendus(dossier: Path) -> list[dict[str, str]]:
    rendus: list[dict[str, str]] = []
    for chemin in sorted(dossier.glob("lot-*.rendu.tsv")):
        _, lignes = lire(chemin)
        rendus.extend(lignes)
    if not rendus:
        raise ValueError(f"aucun lot-*.rendu.tsv dans {dossier}")
    return rendus


def charger_vague(
    dossier_rendus: Path, numeros: tuple[str, ...] | list[str]
) -> dict[str, list[dict[str, str]]]:
    """Lignes rendues, groupées par la lettre de la colonne ``lot``, dans l'ordre des fichiers."""
    par_lettre: dict[str, list[dict[str, str]]] = defaultdict(list)
    for numero in numeros:
        chemin = dossier_rendus / f"lot-{numero}.rendu.tsv"
        _, lignes = lire(chemin)
        for ligne in lignes:
            par_lettre[ligne["lot"]].append(ligne)
    return par_lettre


def reintegrer_vague(
    dossier: Path,
    dossier_rendus: Path,
    numeros: tuple[str, ...] | list[str] = LOTS_VAGUE_2,
) -> list[tuple[str, int, int, int]]:
    """Réintègre chaque lettre de lot. Renvoie (lettre, lignes, remplacées, pièces)."""
    bilan: list[tuple[str, int, int, int]] = []
    for lettre, rendus in sorted(charger_vague(dossier_rendus, numeros).items()):
        chemin = dossier / f"lot-{lettre}.tsv"
        colonnes, lot = lire(chemin)
        if deja_reintegre(lot, rendus, colonnes):
            print(f"déjà réintégré : {chemin.name} ({len(lot)} lignes)")
            bilan.append((lettre, len(lot), 0, 0))
            continue
        sortie, remplacees, pieces = reintegrer(lot, rendus, remplacable=remplacable_reprise)
        ecrire_brut(chemin, colonnes, sortie)
        print(
            f"{remplacees} lignes remplacées, {pieces} pièces insérées, "
            f"{len(sortie)} lignes dans {chemin.name}"
        )
        bilan.append((lettre, len(sortie), remplacees, pieces))
    return bilan


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument("--lot", type=Path)
    analyseur.add_argument("--rendus", type=Path)
    analyseur.add_argument(
        "--dossier",
        type=Path,
        help="dossier des lot-<lettre>.tsv (vague 2, avec --vague 2)",
    )
    analyseur.add_argument("--vague", choices=("1", "2"))
    args = analyseur.parse_args(argv)

    if args.vague == "2":
        dossier = args.dossier or Path("docs/couverture-nationale/collecte-masse")
        rendus = args.rendus or (dossier / "recup-manuelle")
        try:
            reintegrer_vague(dossier, rendus)
        except ValueError as exc:
            print(exc, file=sys.stderr)
            return 1
        return 0

    if args.lot is None or args.rendus is None:
        analyseur.error("vague 1 : --lot et --rendus sont requis")
    colonnes, lot = lire(args.lot)
    rendus = charger_rendus(args.rendus)
    if deja_reintegre(lot, rendus, colonnes):
        print(f"déjà réintégré : {args.lot} ({len(lot)} lignes)")
        return 0
    try:
        sortie, remplacees, pieces = reintegrer(lot, rendus)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    ecrire(args.lot, colonnes, sortie)
    print(
        f"{remplacees} lignes remplacées, {pieces} pièces insérées, "
        f"{len(sortie)} lignes dans {args.lot.name}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
