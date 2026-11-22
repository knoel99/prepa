"""Consolide les TSV de la collecte de masse (docs/prompts/collecte-masse.md).

Lit docs/couverture-nationale/collecte-masse/lot-*.tsv, contrôle leur forme et écrit :
- manquants-2015-2026.tsv : les documents attendus qui manquent au site (sujets, rapports de
  jury et corrigés absents, bloqués, incomplets, douteux ou trouvés mais pas encore au site) ;
- corriges-existants.tsv : les corrigés officiels ou tiers repérés, complets ou partiels ;
- a-recuperer-manuellement.tsv : les documents bloqués, incomplets ou douteux, triés par page
  officielle, pour une récupération manuelle (docs/prompts/recuperation-manuelle.md) ;
- synthese.md : comptes par lot, type et statut.

Aucun accès réseau. Les lignes invalides sont signalées, pas corrigées.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

COLONNES = [
    "lot",
    "famille",
    "concours",
    "organisateur",
    "voie_filiere",
    "epreuve",
    "session",
    "zone",
    "type",
    "statut",
    "completude",
    "url",
    "page_consultee",
    "pages",
    "sha256",
    "preuve",
    "licence_diffusion",
    "mode_admission",
    "deja_sur_site",
    "remarque",
]
TYPES = {"sujet", "rapport_jury", "corrige_officiel", "corrige_tiers"}
STATUTS = {
    "trouve",
    "trouve_non_verifie",
    "incomplet",
    "absent",
    "non_publie",
    "bloque",
    "lien_seulement",
    "non_applicable",
    "oral_seulement",
    "douteux",
}
# Statuts qui ne sont pas un manque : rien à collecter.
SANS_OBJET = {"non_applicable", "oral_seulement", "non_publie"}
CORRIGES = {"corrige_officiel", "corrige_tiers"}


def lire_lot(chemin: Path) -> tuple[list[dict[str, str]], list[str]]:
    """Renvoie les lignes valides d'un TSV de lot et la liste des erreurs."""
    lignes: list[dict[str, str]] = []
    erreurs: list[str] = []
    with chemin.open(encoding="utf-8", newline="") as f:
        lecteur = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        entete = next(lecteur, None)
        if entete != COLONNES:
            return [], [f"{chemin.name}: en-tête inattendu"]
        for n, champs in enumerate(lecteur, start=2):
            if not any(champs):
                continue
            if len(champs) != len(COLONNES):
                erreurs.append(f"{chemin.name}:{n}: {len(champs)} colonnes")
                continue
            ligne = dict(zip(COLONNES, champs, strict=True))
            if ligne["type"] not in TYPES:
                erreurs.append(f"{chemin.name}:{n}: type {ligne['type']!r}")
                continue
            if ligne["statut"] not in STATUTS:
                erreurs.append(f"{chemin.name}:{n}: statut {ligne['statut']!r}")
                continue
            lignes.append(ligne)
    return lignes, erreurs


def est_manquant(ligne: dict[str, str]) -> bool:
    """Un document attendu manque au site s'il n'y est pas et n'est pas sans objet."""
    if ligne["statut"] in SANS_OBJET or ligne["deja_sur_site"] == "oui":
        return False
    # Un corrigé existant est une ressource, pas un manque ; un corrigé absent n'est pas
    # un document que le site doit avoir (il le rédige lui-même).
    return ligne["type"] not in CORRIGES


def ecrire(chemin: Path, lignes: list[dict[str, str]]) -> None:
    with chemin.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.writer(
            f, delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\", lineterminator="\n"
        )
        ecrivain.writerow(COLONNES)
        for ligne in lignes:
            ecrivain.writerow([ligne[c] for c in COLONNES])


def cle_tri(ligne: dict[str, str]) -> tuple:
    return (
        ligne["lot"],
        ligne["famille"],
        ligne["concours"],
        ligne["voie_filiere"],
        ligne["epreuve"],
        ligne["session"],
        ligne["type"],
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dossier", type=Path, default=Path("docs/couverture-nationale/collecte-masse")
    )
    args = parser.parse_args(argv)

    toutes: list[dict[str, str]] = []
    erreurs: list[str] = []
    for chemin in sorted(args.dossier.glob("lot-*.tsv")):
        lignes, err = lire_lot(chemin)
        toutes += lignes
        erreurs += err

    manquants = sorted((x for x in toutes if est_manquant(x)), key=cle_tri)
    corriges = sorted(
        (
            x
            for x in toutes
            if x["type"] in CORRIGES
            and x["statut"] in {"trouve", "trouve_non_verifie", "incomplet"}
        ),
        key=cle_tri,
    )
    ecrire(args.dossier / "manquants-2015-2026.tsv", manquants)
    ecrire(args.dossier / "corriges-existants.tsv", corriges)
    manuels = sorted(
        (
            x
            for x in toutes
            if x["statut"] in {"bloque", "incomplet", "douteux"} and x["deja_sur_site"] != "oui"
        ),
        key=lambda x: (x["page_consultee"], *cle_tri(x)),
    )
    ecrire(args.dossier / "a-recuperer-manuellement.tsv", manuels)

    par_lot = Counter((x["lot"], x["type"], x["statut"]) for x in toutes)
    lots = sorted({x["lot"] for x in toutes})
    md = [
        "# Synthèse de la collecte de masse 2015–2026",
        "",
        f"{len(toutes)} documents attendus recensés, {len(manquants)} sujets ou rapports "
        f"manquants au site, {len(corriges)} corrigés existants repérés.",
        "",
        "Un statut `absent` signifie « cherché sur la page notée, non trouvé », pas "
        "« inexistant ». Ces comptes ne valent pas couverture exhaustive.",
        "",
        "| Lot | Type | Statut | Nombre |",
        "|---|---|---|---:|",
    ]
    for (lot, typ, statut), n in sorted(par_lot.items()):
        md.append(f"| {lot} | {typ} | {statut} | {n} |")
    if erreurs:
        md += ["", "## Lignes rejetées", ""] + [f"- {e}" for e in erreurs]
    (args.dossier / "synthese.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(
        f"{len(lots)} lots, {len(toutes)} lignes, {len(manquants)} manquants, "
        f"{len(corriges)} corrigés, {len(erreurs)} erreurs"
    )
    for e in erreurs[:20]:
        print("  ", e, file=sys.stderr)
    return 1 if erreurs else 0


if __name__ == "__main__":
    raise SystemExit(main())
