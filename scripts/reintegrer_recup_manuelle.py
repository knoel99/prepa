"""Réintègre les TSV d'une récupération manuelle dans un lot de collecte.

Remplace chaque ligne de même identification (lot, concours, voie, épreuve, session,
zone, type) encore ``bloque`` sur la page d'origine, puis insère les pièces
supplémentaires juste après leur ligne principale. Un second passage ne change rien.

    python3 scripts/reintegrer_recup_manuelle.py \
        --lot docs/couverture-nationale/collecte-masse/lot-A.tsv \
        --rendus docs/couverture-nationale/collecte-masse/recup-manuelle
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, deque
from pathlib import Path

COLONNES_ID = ("lot", "concours", "voie_filiere", "epreuve", "session", "zone", "type")
PAGE_EDUCATION = "https://www.education.gouv.fr/"
MARQUEUR_PIECE = "pièce supplémentaire"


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
    return MARQUEUR_PIECE in (ligne.get("remarque") or "")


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
    lot: list[dict[str, str]], rendus: list[dict[str, str]]
) -> tuple[list[dict[str, str]], int, int]:
    """Renvoie le lot réintégré, le nombre de remplacements et le nombre de pièces.

    Lève ``ValueError`` si une pièce n'a pas de ligne principale ou si les
    identifications ne tombent pas sur les lignes ``bloque`` de la page d'origine.
    """
    slots = [{"ligne": dict(ligne), "pieces": []} for ligne in lot]
    files: dict[tuple[str, ...], deque[int]] = {}
    for index, slot in enumerate(slots):
        ligne = slot["ligne"]
        if ligne.get("page_consultee") == PAGE_EDUCATION and ligne.get("statut") == "bloque":
            files.setdefault(cle(ligne), deque()).append(index)

    principales = [ligne for ligne in rendus if not est_piece(ligne)]
    besoin = Counter(cle(ligne) for ligne in principales)
    for identification, nombre in sorted(besoin.items()):
        if len(files.get(identification, ())) != nombre:
            raise ValueError(
                f"identification {identification!r} : {nombre} ligne(s) rendue(s), "
                f"{len(files.get(identification, ()))} ligne(s) bloque à remplacer"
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


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument("--lot", type=Path, required=True)
    analyseur.add_argument("--rendus", type=Path, required=True)
    args = analyseur.parse_args(argv)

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
