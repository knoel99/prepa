"""Inventaire hors ligne du registre et des corrigés du dépôt public.

Une ligne représente un sujet source, même lorsqu'il est commun à plusieurs filières.
Le registre n'est pas un recensement exhaustif des concours français. Une URL déclarée
n'est pas une preuve HTTP ; deux Markdown présents ne prouvent ni relecture ni mise en ligne.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

from bellecopie import config
from bellecopie.corpus.index import chemins_epreuve, slug


def registre_connu(debut: int, fin: int) -> list:
    """Registre des banques et douze sujets X 2026 ; pas d'années extrapolées."""
    from bellecopie.corpus.banques import BANQUES_EXTERNES, EPREUVES_X_2026, EpreuveExterne
    from bellecopie.corpus.manifest import CORPUS

    entrees = [e for e in BANQUES_EXTERNES if debut <= e.annee <= fin]
    if debut <= 2026 <= fin:
        for concours, filiere, matiere in EPREUVES_X_2026:
            chemins = chemins_epreuve(matiere, 2026, concours, filiere)
            urls = [
                CORPUS.get(p.relative_to(config.SOURCES_DIR).as_posix())
                for p in (chemins.sujet, chemins.rapport)
            ]
            entrees.append(EpreuveExterne(concours, filiere, matiere, 2026, *urls))
    vues = {}
    for e in entrees:
        sg = slug(e.concours, e.filiere, e.matiere, e.annee)
        if sg in vues and vues[sg] != e:
            raise ValueError(f"Deux déclarations différentes pour {sg}")
        vues[sg] = e
    return list(vues.values())


def format_declare(epreuve) -> str:
    if getattr(epreuve, "sujet_format", None) == "html":
        return "html_explicite"
    url = epreuve.sujet_url or ""
    if not url:
        return "non_renseigne"
    if "#" in url and ".zip" in url.lower():
        return "pdf_dans_archive"
    from bellecopie.corpus.banques import est_pdf_rennes

    chemin = urlsplit(url).path.lower()
    if (
        est_pdf_rennes(url)
        or chemin.endswith(".pdf")
        or "/media/" in chemin
        and chemin.endswith("/download")
    ):
        return "pdf_declare"
    return "page_ou_autre_format_a_verifier"


def publications_locales(depot: Path) -> dict[str, dict]:
    if not depot.is_dir():
        raise ValueError(f"Dépôt public introuvable : {depot}")
    publications = {}
    for fichier in sorted(depot.glob("20*/*/*/meta.json")):
        meta = json.loads(fichier.read_text())
        sg = meta.get("slug")
        if not isinstance(sg, str) or sg != fichier.parent.name or sg in publications:
            raise ValueError(f"Identité publique ambiguë : {fichier}")
        ep = meta.get("epreuve") or {}
        publications[sg] = {
            "epreuve": ep,
            "brut": _non_vide(fichier.parent / "brut.md"),
            "guide": _non_vide(fichier.parent / "guide.md"),
        }
    if not publications:
        raise ValueError("Aucune métadonnée publique : refus d'un faux taux de couverture nul")
    return publications


def _non_vide(chemin: Path) -> bool:
    return chemin.is_file() and bool(chemin.read_text().strip())


def slugs_rattaches(epreuve) -> list[str]:
    """Source commune et publications par filière, sans créer plusieurs sujets."""
    sigles = {"mp", "mpi", "pc", "psi", "pt", "tsi", "tpc", "tb", "bcpst", "ats", "ecg", "ect"}
    identifiants = [slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee)]
    morceaux = epreuve.filiere.lower().split("-")
    if len(morceaux) > 1 and all(morceau in sigles for morceau in morceaux):
        identifiants.extend(
            slug(epreuve.concours, f, epreuve.matiere, epreuve.annee) for f in morceaux
        )
    return identifiants


def lignes_couverture(epreuves, publications: dict, sources: Path) -> list[dict]:
    lignes = []
    for e in epreuves:
        sg = slug(e.concours, e.filiere, e.matiere, e.annee)
        rattaches = [
            identifiant for identifiant in slugs_rattaches(e) if identifiant in publications
        ]
        variantes = [publications[identifiant] for identifiant in rattaches]
        completes = [
            identifiant
            for identifiant in rattaches
            if publications[identifiant].get("brut") and publications[identifiant].get("guide")
        ]
        attendu = chemins_epreuve(e.matiere, e.annee, e.concours, e.filiere)
        # La racine locale est paramétrable : un nouveau worktree peut utiliser le corpus existant.
        sujet = sources / attendu.sujet.relative_to(config.ANNALES_DIR)
        rapport = sources / attendu.rapport.relative_to(config.ANNALES_DIR)
        candidats = {sujet, *(sujet.with_suffix(ext) for ext in (".pdf", ".txt", ".html", ".md"))}
        locaux = sorted(
            p.suffix.removeprefix(".") for p in candidats if p.is_file() and p.stat().st_size
        )
        brut = any(p.get("brut") for p in variantes)
        guide = any(p.get("guide") for p in variantes)
        lignes.append(
            {
                "slug": sg,
                "concours": e.concours,
                "filiere": e.filiere,
                "matiere": e.matiere,
                "annee": e.annee,
                "dans_perimetre_postbac": e.concours != "Concours général",
                "sujet_url": e.sujet_url,
                "rapport_url": e.rapport_url,
                "format_declare": format_declare(e),
                "lien_seulement": e.lien_seulement,
                "formats_locaux": locaux,
                "rapport_local": rapport.is_file(),
                "brut_public": brut,
                "guide_public": guide,
                "publications_rattachees": rattaches,
                "variantes_completes": completes,
                "etat_corrige": "paire_presente"
                if completes
                else "partiel"
                if brut or guide
                else "absent",
            }
        )
    return sorted(lignes, key=lambda ligne: ligne["slug"])


def constituer_bilan(lignes: list[dict], publications: dict, debut: int, fin: int) -> dict:
    groupes = defaultdict(list)
    for ligne in lignes:
        groupes[ligne["concours"]].append(ligne)
    banques = [
        {
            "concours": nom,
            "annees_au_registre": sorted({ligne["annee"] for ligne in lot}),
            "sujets_sources": len(lot),
            "paires_publiques": sum(ligne["etat_corrige"] == "paire_presente" for ligne in lot),
            "liens_seulement": sum(ligne["lien_seulement"] for ligne in lot),
            "sources_locales": sum(bool(ligne["formats_locaux"]) for ligne in lot),
        }
        for nom, lot in sorted(groupes.items())
    ]
    connus = {sg for ligne in lignes for sg in (ligne["slug"], *ligne["publications_rattachees"])}
    autres = [
        sg
        for sg, p in publications.items()
        if debut <= p["epreuve"].get("annee", 0) <= fin and sg not in connus
    ]
    perimetre = [ligne for ligne in lignes if ligne["dans_perimetre_postbac"]]
    return {
        "date_releve_utc": datetime.now(timezone.utc).isoformat(),
        "annee_debut": debut,
        "annee_fin": fin,
        "unite": "sujet_source_sans_duplication_des_filieres",
        "couverture_nationale_exhaustive": False,
        "limites": [
            "Le registre connu ne recense pas tous les concours français.",
            "Les archives X antérieures à 2026 du manifeste restent à qualifier séparément.",
            "Les années non inscrites ne sont pas déclarées manquantes : existence à vérifier.",
            "URL, présence locale, paire publique et contrôle en production restent distincts.",
        ],
        "totaux": {
            "sujets_sources_connus": len(lignes),
            "sujets_postbac_connus": len(perimetre),
            "paires_publiques_postbac": sum(
                ligne["etat_corrige"] == "paire_presente" for ligne in perimetre
            ),
            "publications_non_rattachees": len(autres),
        },
        "banques": banques,
        "publications_non_rattachees": sorted(autres),
        "epreuves": lignes,
    }


def ecrire_bilan(bilan: dict, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "couverture.json").write_text(
        json.dumps(bilan, ensure_ascii=False, indent=2) + "\n"
    )
    lignes = bilan["epreuves"]
    with (destination / "couverture.tsv").open("w") as sortie:
        champs = list(lignes[0]) if lignes else ["slug"]
        writer = csv.DictWriter(sortie, fieldnames=champs, delimiter="\t")
        writer.writeheader()
        writer.writerows(lignes)
    texte = [
        "# Couverture du registre connu",
        "",
        "Unité : sujet source, sans duplication des filières.",
        "Ce relevé hors ligne ne mesure pas l'exhaustivité nationale ni la disponibilité HTTP.",
        "",
        "| Banque | Années inscrites | Sujets | Paires publiques | Sources locales |",
        "|---|---|---:|---:|---:|",
    ]
    for banque in bilan["banques"]:
        annees = ", ".join(map(str, banque["annees_au_registre"]))
        texte.append(
            f"| {banque['concours']} | {annees} | {banque['sujets_sources']} | "
            f"{banque['paires_publiques']} | {banque['sources_locales']} |"
        )
    texte += ["", *[f"- {limite}" for limite in bilan["limites"]]]
    (destination / "couverture.md").write_text("\n".join(texte) + "\n")


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depot-public", required=True, type=Path)
    parser.add_argument("--sources-dir", type=Path, default=config.ANNALES_DIR)
    parser.add_argument("--debut", type=int, default=2015)
    parser.add_argument("--fin", type=int, default=2026)
    parser.add_argument("--sortie", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.debut > args.fin:
        parser.error("La première année doit précéder la dernière")
    pubs = publications_locales(args.depot_public)
    lignes = lignes_couverture(registre_connu(args.debut, args.fin), pubs, args.sources_dir)
    bilan = constituer_bilan(lignes, pubs, args.debut, args.fin)
    ecrire_bilan(bilan, args.sortie)
    print(json.dumps(bilan["totaux"], ensure_ascii=False))


if __name__ == "__main__":
    main()
