"""Inventorie le catalogue et prépare localement les vignettes dont les droits sont documentés."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from apercus_corriges import produire_corriges
from collecter_manifeste import Collecteur
from publier_sujets import (
    empreinte,
    fabriquer_apercu,
    lire_lot,
    lire_pdf,
    telecharger_pdf,
    valider_lot,
)

RACINE = Path(__file__).resolve().parent.parent
CHAMPS = (
    "slug",
    "concours",
    "filiere",
    "matiere",
    "annee",
    "sujet",
    "sujet_url",
    "sujet_pdf",
    "apercu_sujet",
    "apercu_corrige",
    "statut",
    "statut_corrige",
    "figures_corrige",
    "detail",
)


def lire_json(chemin: Path):
    return json.loads(chemin.read_text(encoding="utf-8"))


def lire_catalogue(chemin: Path) -> dict[str, dict]:
    catalogue = lire_json(chemin)
    if catalogue.get("version") != 1 or not isinstance(catalogue.get("fiches"), list):
        raise ValueError("inventaire du catalogue version 1 attendu")
    fiches = {fiche["slug"]: dict(fiche) for fiche in catalogue["fiches"]}
    if len(fiches) != len(catalogue["fiches"]):
        raise ValueError("l’inventaire contient des slugs en double")
    return fiches


def decisions_de_lots(dossier: Path) -> list[dict]:
    documents = [
        document
        for chemin in sorted(dossier.glob("*.json"))
        for document in lire_lot(chemin)
        if document.get("page_apercu")
    ]
    valider_lot(documents)
    return documents


def lire_decisions(chemin: Path, fiches: dict[str, dict]) -> list[dict]:
    decisions = []
    for entree in lire_json(chemin):
        if not entree.get("page_apercu"):
            raise ValueError("la décision doit indiquer la page à reproduire")
        slugs = entree["slugs"]
        if not slugs:
            raise ValueError("la décision doit indiquer les fiches concernées")
        for slug in slugs:
            if slug not in fiches:
                raise ValueError(f"épreuve absente du catalogue : {slug}")
            if not fiches[slug]["sujet"]:
                raise ValueError(f"aucun sujet référencé pour {slug}")
        urls = {fiches[slug]["sujet_url"] for slug in slugs}
        source = entree.get("source") or (urls.pop() if len(urls) == 1 else None)
        if not source:
            raise ValueError("indiquer la source du PDF dans la décision")
        decisions.append({**entree, "source": source, "archiver": False})
    valider_lot(decisions, verifier_empreinte=False)
    return decisions


def preparer_pdf(document: dict, collecteur: Collecteur) -> tuple[dict, bytes]:
    if document.get("sha256"):
        return document, lire_pdf(document, collecteur)

    import pymupdf

    contenu = telecharger_pdf(document["source"], collecteur)
    with pymupdf.open(stream=contenu, filetype="pdf") as pdf:
        notice = {
            **document,
            "sha256": empreinte(contenu),
            "pages": pdf.page_count,
            "recupere_le": datetime.now(UTC).isoformat(timespec="seconds"),
        }
    (collecteur.cache / f"{notice['sha256']}.pdf").write_bytes(contenu)
    return notice, contenu


def statut_initial(fiche: dict, slugs_approuves: set[str], reconstruire: bool) -> str:
    if not fiche["sujet"]:
        return "sans_sujet"
    if fiche["apercu_sujet"] and not (reconstruire and fiche["slug"] in slugs_approuves):
        return "deja_publiee"
    if fiche["slug"] in slugs_approuves:
        return "a_generer"
    if not (fiche["sujet_url"] or fiche["sujet_pdf"]):
        return "source_pdf_a_trouver"
    return "autorisation_a_verifier"


def produire_images(
    documents: list[dict], fiches: dict[str, dict], collecteur: Collecteur, sortie: Path
) -> list[dict]:
    dossier = sortie / "apercus" / "sujets"
    dossier.mkdir(parents=True, exist_ok=True)
    prets = []
    for document in documents:
        slugs = [
            slug
            for slug in document["slugs"]
            if slug in fiches and fiches[slug]["statut"] == "a_generer"
        ]
        if not slugs:
            continue
        try:
            notice, contenu = preparer_pdf(document, collecteur)
            image = fabriquer_apercu(contenu, notice)
            if not image:
                raise ValueError("aperçu absent")
            for slug in slugs:
                (dossier / f"{slug}.webp").write_bytes(image)
                fiches[slug]["statut"] = "generee"
        except (OSError, ValueError, RuntimeError) as erreur:
            for slug in slugs:
                if fiches[slug]["statut"] == "a_generer":
                    fiches[slug].update(statut="erreur", detail=str(erreur))
        reussis = [slug for slug in slugs if fiches[slug]["statut"] == "generee"]
        if reussis:
            prets.append({**notice, "slugs": reussis, "archiver": False})
    valider_lot(prets)
    return prets


def ecrire_resultats(
    sortie: Path,
    fiches: dict[str, dict],
    absents: list[str],
    prets: list[dict],
    corrige: list[dict],
) -> dict:
    sortie.mkdir(parents=True, exist_ok=True)
    with (sortie / "inventaire.tsv").open("w", encoding="utf-8", newline="") as flux:
        rapport = csv.DictWriter(flux, fieldnames=CHAMPS, delimiter="\t", extrasaction="ignore")
        rapport.writeheader()
        rapport.writerows(fiche for _, fiche in sorted(fiches.items()))
    statuts = Counter(fiche["statut"] for fiche in fiches.values())
    bilan = {
        "total": len(fiches),
        "statuts": dict(sorted(statuts.items())),
        "slugs_approuves_absents_du_catalogue": absents,
        "statuts_corriges": dict(
            sorted(
                Counter(
                    f["statut_corrige"] for f in fiches.values() if "statut_corrige" in f
                ).items()
            )
        ),
    }
    for nom, donnees in (
        ("bilan.json", bilan),
        ("lot-a-publier.json", prets),
        ("lot-corriges.json", corrige),
    ):
        (sortie / nom).write_text(json.dumps(donnees, ensure_ascii=False, indent=2) + "\n")
    return bilan


def main() -> int:
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--catalogue", type=Path, required=True, help="export Django JSON")
    options.add_argument("--sortie", type=Path, required=True)
    options.add_argument("--lots", type=Path, default=RACINE / "data/publication-sujets")
    options.add_argument("--cache", type=Path, help="active la génération locale et le cache PDF")
    options.add_argument("--decisions", type=Path, help="nouvelles autorisations par sujet en JSON")
    options.add_argument("--corriges", type=Path, help="répertoire du dépôt des corrigés")
    options.add_argument("--choix-corriges", type=Path, help="choix manuels des schémas, en JSON")
    options.add_argument(
        "--choisir-schemas", action="store_true", help="choisit une figure parmi plusieurs"
    )
    options.add_argument(
        "--reconstruire", action="store_true", help="inclut les images déjà publiées"
    )
    args = options.parse_args()
    if (args.choix_corriges or args.choisir_schemas) and not args.corriges:
        options.error("la sélection de schémas nécessite --corriges")

    fiches = lire_catalogue(args.catalogue)
    documents = decisions_de_lots(args.lots)
    if args.decisions:
        documents.extend(lire_decisions(args.decisions, fiches))
    valider_lot(documents, verifier_empreinte=False)
    slugs = {slug for doc in documents for slug in doc["slugs"]}
    for fiche in fiches.values():
        fiche["statut"] = statut_initial(fiche, slugs, args.reconstruire)
    prets = []
    if args.cache:
        prets = produire_images(documents, fiches, Collecteur(args.cache, 1, 30, 2), args.sortie)
    corrige = []
    if args.corriges:
        corrige = produire_corriges(
            fiches,
            args.corriges,
            lire_json(args.choix_corriges) if args.choix_corriges else {},
            args.sortie,
            generer=bool(args.cache),
            reconstruire=args.reconstruire,
            choix_automatique=args.choisir_schemas,
        )
    bilan = ecrire_resultats(args.sortie, fiches, sorted(slugs - fiches.keys()), prets, corrige)
    print(json.dumps(bilan, ensure_ascii=False))
    return int(any("erreur" in bilan[cle] for cle in ("statuts", "statuts_corriges")))


if __name__ == "__main__":
    raise SystemExit(main())
