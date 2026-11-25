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

Vague 3 (lots 26 à 30 : devenirenseignant et sti.eduscol) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 3

Vague 4 (lots 36 et 37, mêmes hôtes) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 4

Vague 5 (lots 38 à 42 : concours général des métiers, gendarmerie, police,
sécurité civile, pages sans annale) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 5

Vague 6 (lots 43 à 48 : ENAC, finances, inspection, douanes, ZIP du
concours général des métiers, BTS STI) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 6

Vague 7 (lots 49 à 51 : douanes CTL24/CTL25, dernier passage, pages
education.gouv.fr) :

    python3 scripts/reintegrer_recup_manuelle.py \
        --dossier docs/couverture-nationale/collecte-masse --vague 7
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
# Devenirenseignant (26 à 29) et sti.eduscol (30).
LOTS_VAGUE_3 = ("26", "27", "28", "29", "30")
LOTS_VAGUE_4 = ("36", "37")
LOTS_VAGUE_5 = ("38", "39", "40", "41", "42")
LOTS_VAGUE_6 = ("43", "44", "45", "46", "47", "48")
LOTS_VAGUE_7 = ("49", "50", "51")
# Pièces ajoutées à un bloc déjà écrit, que le rendu ne doit pas remplacer.
MARQUEUR_COMPLEMENT = "sans réécrire"


def _dequoter_champ(champ: str) -> str:
    """Retire les guillemets qui enveloppe un champ et replie les ``""``.

    Les intitulés qui contiennent déjà des barres obliques ne sont pas réécrits
    ici : ``aligner_url`` reprend l'épreuve du lot, et ``csv`` les couperait.
    """
    if len(champ) < 2 or champ[0] != '"' or champ[-1] != '"':
        return champ
    return champ[1:-1].replace('""', '"')


def lire(chemin: Path, *, dequoter: bool = False) -> tuple[list[str], list[dict[str, str]]]:
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE)
        colonnes = list(lecteur.fieldnames or [])
        lignes = list(lecteur)
    if dequoter:
        lignes = [
            {colonne: _dequoter_champ(valeur) for colonne, valeur in ligne.items()}
            for ligne in lignes
        ]
    return colonnes, lignes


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


def est_complement(ligne: dict[str, str]) -> bool:
    """Pièce à ajouter après un groupe déjà récupéré, sans remplacer sa principale."""
    return MARQUEUR_COMPLEMENT in (ligne.get("remarque") or "")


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
    # Une identification peut déjà exister en double dans le lot (ligne historique
    # « trouve » à côté de la ligne encore ouverte). On exige que chaque ligne
    # rendue soit présente, pas que le lot n'ait rien d'autre sous cette clé.
    presentes = Counter(_empreinte(ligne, colonnes) for ligne in lot)
    attendues = Counter(_empreinte(ligne, colonnes) for ligne in rendus)
    return all(presentes[empreinte] >= nombre for empreinte, nombre in attendues.items())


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
    dernier_index: int | None = None
    for ligne in rendus:
        identification = cle(ligne)
        if est_piece(ligne):
            # Même identification : la pièce suit sa principale (vague 2).
            # Identification différente (corrigé officiel à côté de son sujet) :
            # elle suit la principale qui la précède dans le rendu.
            index = derniere.get(identification, dernier_index)
            if index is None:
                raise ValueError(f"pièce sans ligne principale : {identification!r}")
            slots[index]["pieces"].append(dict(ligne))
            pieces += 1
            continue
        index = files[identification].popleft()
        slots[index]["ligne"] = dict(ligne)
        derniere[identification] = index
        dernier_index = index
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
    dossier_rendus: Path,
    numeros: tuple[str, ...] | list[str],
    *,
    dequoter: bool = False,
) -> dict[str, list[dict[str, str]]]:
    """Lignes rendues, groupées par la lettre de la colonne ``lot``, dans l'ordre des fichiers."""
    par_lettre: dict[str, list[dict[str, str]]] = defaultdict(list)
    for numero in numeros:
        chemin = dossier_rendus / f"lot-{numero}.rendu.tsv"
        _, lignes = lire(chemin, dequoter=dequoter)
        for ligne in lignes:
            par_lettre[ligne["lot"]].append(ligne)
    return par_lettre


def aligner_guillemet(
    rendus: list[dict[str, str]],
    lot: list[dict[str, str]],
    remplacable: Callable[[dict[str, str]], bool],
) -> list[dict[str, str]]:
    """Reprend l'épreuve du lot quand le rendu n'ajoute qu'un guillemet fermant.

    Certains intitulés du lot sont déjà cités (``\\"…``) et n'ont pas de
    guillemet fermant. Le rendu CSV en ajoute un : sans cet alignement,
    l'identification ne tombe plus sur la ligne ouverte.
    """
    cles = {cle(ligne) for ligne in lot if remplacable(ligne)}
    alignees = []
    for ligne in rendus:
        if cle(ligne) not in cles and (ligne.get("epreuve") or "").endswith('"'):
            autre = dict(ligne)
            autre["epreuve"] = ligne["epreuve"][:-1]
            if cle(autre) in cles:
                ligne = autre
        alignees.append(ligne)
    return alignees


def aligner_url(
    rendus: list[dict[str, str]],
    lot: list[dict[str, str]],
    remplacable: Callable[[dict[str, str]], bool],
) -> list[dict[str, str]]:
    """Reprend l'identité du lot quand l'URL désigne une seule ligne encore ouverte.

    Sept intitulés d'agrégation citent déjà un guillemet. Le rendu en ajoute un
    autre au milieu du titre : l'épreuve du lot reste la clé, le reste vient du rendu.
    """
    cles = {cle(ligne) for ligne in lot if remplacable(ligne)}
    # Toutes les lignes, y compris celles déjà réintégrées : au second passage
    # elles ne sont plus « ouvertes », mais leur URL reste la clé d'identité.
    par_url: dict[str, list[dict[str, str]]] = {}
    for ligne in lot:
        if ligne.get("url"):
            par_url.setdefault(ligne["url"], []).append(ligne)
    sortie = []
    for ligne in rendus:
        if est_piece(ligne) or cle(ligne) in cles:
            sortie.append(ligne)
            continue
        candidats = [
            candidat
            for candidat in par_url.get(ligne.get("url") or "", [])
            if candidat["type"] == ligne["type"]
            and candidat["session"] == ligne["session"]
            and candidat["concours"] == ligne["concours"]
        ]
        if len(candidats) != 1:
            sortie.append(ligne)
            continue
        alignee = dict(ligne)
        for colonne in COLONNES_ID:
            alignee[colonne] = candidats[0][colonne]
        sortie.append(alignee)
    return sortie


def inserer_pieces_apres(
    lot: list[dict[str, str]], pieces: list[dict[str, str]]
) -> tuple[list[dict[str, str]], int]:
    """Ajoute des pièces après le groupe déjà écrit de la même identification.

    Le lot 47 ne remplace rien : ses archives complètent les sessions 2025 et
    2026 du concours général des métiers, réintégrées avec le lot 38.
    """
    groupes: dict[tuple[str, ...], list[dict[str, str]]] = defaultdict(list)
    for piece in pieces:
        groupes[cle(piece)].append(dict(piece))
    dernier: dict[tuple[str, ...], int] = {}
    for index, ligne in enumerate(lot):
        identification = cle(ligne)
        if identification in groupes:
            dernier[identification] = index
    manquantes = [identification for identification in groupes if identification not in dernier]
    if manquantes:
        raise ValueError(f"pièce sans groupe déjà écrit : {manquantes[0]!r}")
    sortie = list(lot)
    for identification in sorted(
        groupes, key=lambda identification: dernier[identification], reverse=True
    ):
        index = dernier[identification]
        sortie[index + 1 : index + 1] = groupes[identification]
    return sortie, len(pieces)


def reintegrer_vague(
    dossier: Path,
    dossier_rendus: Path,
    numeros: tuple[str, ...] | list[str] = LOTS_VAGUE_2,
    *,
    dequoter: bool = False,
) -> list[tuple[str, int, int, int]]:
    """Réintègre chaque lettre de lot. Renvoie (lettre, lignes, remplacées, pièces)."""
    bilan: list[tuple[str, int, int, int]] = []
    for lettre, rendus in sorted(charger_vague(dossier_rendus, numeros, dequoter=dequoter).items()):
        chemin = dossier / f"lot-{lettre}.tsv"
        colonnes, lot = lire(chemin)
        rendus = aligner_guillemet(rendus, lot, remplacable_reprise)
        rendus = aligner_url(rendus, lot, remplacable_reprise)
        if deja_reintegre(lot, rendus, colonnes):
            print(f"déjà réintégré : {chemin.name} ({len(lot)} lignes)")
            bilan.append((lettre, len(lot), 0, 0))
            continue
        complements = [ligne for ligne in rendus if est_complement(ligne)]
        ordinaires = [ligne for ligne in rendus if not est_complement(ligne)]
        remplacees = 0
        pieces = 0
        sortie = lot
        if ordinaires and all(est_piece(ligne) for ligne in ordinaires):
            sortie, pieces = inserer_pieces_apres(sortie, ordinaires)
        elif ordinaires:
            sortie, remplacees, pieces = reintegrer(
                sortie, ordinaires, remplacable=remplacable_reprise
            )
        if complements:
            sortie, ajoutes = inserer_pieces_apres(sortie, complements)
            pieces += ajoutes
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
    analyseur.add_argument("--vague", choices=("1", "2", "3", "4", "5", "6", "7"))
    args = analyseur.parse_args(argv)

    if args.vague in {"2", "3", "4", "5", "6", "7"}:
        dossier = args.dossier or Path("docs/couverture-nationale/collecte-masse")
        rendus = args.rendus or (dossier / "recup-manuelle")
        numeros = {
            "2": LOTS_VAGUE_2,
            "3": LOTS_VAGUE_3,
            "4": LOTS_VAGUE_4,
            "5": LOTS_VAGUE_5,
            "6": LOTS_VAGUE_6,
            "7": LOTS_VAGUE_7,
        }[args.vague]
        try:
            reintegrer_vague(
                dossier, rendus, numeros, dequoter=args.vague in {"3", "4", "5", "6", "7"}
            )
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
