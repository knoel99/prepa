"""Relevé de couverture V1 : Maths A, X / X-ENS.

Lit le manifeste versionné, les PDF déjà présents sur le disque et les copies
générées (`.meta.json`). Aucun téléchargement.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from .. import config
from ..generation.meta import PREFIXES, lire_meta
from .index import ANNEE_MIN, chemins_epreuve, slug
from .urls import urls_epreuve
from .v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE


@dataclass(frozen=True)
class LigneCouverture:
    annee: int
    slug: str
    concours: str
    filiere: str
    matiere: str
    sujet_url: str | None
    rapport_url: str | None
    sujet_local: bool
    rapport_local: bool
    corriges: tuple[str, ...]
    copies_ia: tuple[str, ...]


def lignes_maths_a(
    *,
    annee_min: int = ANNEE_MIN,
    annee_max: int | None = None,
    copies_dir: Path | None = None,
) -> list[LigneCouverture]:
    """Une ligne par session Maths A, de `annee_min` à `annee_max` inclus."""
    if annee_max is None:
        annee_max = config.ANNEE_MAX
    if copies_dir is None:
        copies_dir = config.COPIES_DIR

    lignes: list[LigneCouverture] = []
    for annee in range(annee_min, annee_max + 1):
        sg = slug(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
        sujet_url, rapport_url = urls_epreuve(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
        chemins = chemins_epreuve(MATIERE, annee)
        corriges, copies_ia = _classer_copies(copies_dir, sg)
        lignes.append(
            LigneCouverture(
                annee=annee,
                slug=sg,
                concours=CONCOURS_CANONIQUE,
                filiere=FILIERE,
                matiere=MATIERE,
                sujet_url=sujet_url,
                rapport_url=rapport_url,
                sujet_local=chemins.sujet.is_file(),
                rapport_local=chemins.rapport.is_file(),
                corriges=corriges,
                copies_ia=copies_ia,
            )
        )
    return lignes


def _provider(meta: dict, meta_path: Path, sg: str) -> str:
    modele = meta.get("modele") or {}
    if modele.get("provider"):
        return str(modele["provider"])
    nom = meta_path.name
    for pfx in PREFIXES:
        prefixe = f"{pfx}{sg}_"
        if nom.startswith(prefixe) and nom.endswith(".meta.json"):
            return nom[len(prefixe) : -len(".meta.json")]
    return meta_path.stem


def _classer_copies(copies_dir: Path, sg: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Providers dont le `.meta.json` est un corrigé, puis ceux d'une copie IA."""
    if not copies_dir.is_dir():
        return (), ()
    corriges: list[str] = []
    copies_ia: list[str] = []
    vus: set[str] = set()
    for pfx in PREFIXES:
        for meta_path in sorted(copies_dir.glob(f"{pfx}{sg}_*.meta.json")):
            if meta_path.name in vus:
                continue
            vus.add(meta_path.name)
            try:
                meta = lire_meta(meta_path)
            except (json.JSONDecodeError, KeyError, OSError):
                continue
            provider = _provider(meta, meta_path, sg)
            if meta.get("est_corrige"):
                corriges.append(provider)
            else:
                copies_ia.append(provider)
    return tuple(corriges), tuple(copies_ia)


def _hote(url: str | None) -> str:
    if not url:
        return "—"
    parts = url.split("/")
    return parts[2] if len(parts) > 2 else url


def _liste(noms: tuple[str, ...]) -> str:
    return ", ".join(noms) if noms else "—"


def markdown_couverture(lignes: list[LigneCouverture]) -> str:
    """Relevé Markdown déterministe (même entrée → même texte)."""
    n = len(lignes)
    n_sujet = sum(1 for ligne in lignes if ligne.sujet_url)
    n_rapport = sum(1 for ligne in lignes if ligne.rapport_url)
    n_pdf_s = sum(1 for ligne in lignes if ligne.sujet_local)
    n_pdf_r = sum(1 for ligne in lignes if ligne.rapport_local)
    n_corr = sum(1 for ligne in lignes if ligne.corriges)
    sans_rapport = [
        str(ligne.annee) for ligne in lignes if ligne.sujet_url and not ligne.rapport_url
    ]
    sans_sujet = [str(ligne.annee) for ligne in lignes if not ligne.sujet_url]

    entete = (
        "# Couverture V1 — Maths A, X / X-ENS\n"
        "\n"
        "Relevé reproductible : `python manage.py couverture_v1` "
        "(depuis `apps/api/`). Il lit le manifeste versionné "
        "(`src/bellecopie/corpus/manifest.py`), les PDF déjà sur le disque et les "
        "`.meta.json` de `data/generated/copies/`. Il ne télécharge rien.\n"
        "\n"
        "Maths A est l'épreuve commune X + ENS, filière MP. Le catalogue la range "
        "sous le concours `X-ENS`. Il n'y a pas de Maths A réservée à l'X "
        "(Maths B est l'épreuve X seule, hors V1).\n"
        "\n"
        "## Synthèse\n"
        "\n"
        f"- Sessions : **{n}** ({lignes[0].annee}–{lignes[-1].annee}).\n"
        f"- Sujet connu au manifeste : **{n_sujet}/{n}**.\n"
        f"- Rapport de jury connu au manifeste : **{n_rapport}/{n}**.\n"
        f"- PDF sujet présents sur ce disque : **{n_pdf_s}/{n}**.\n"
        f"- PDF rapport présents sur ce disque : **{n_pdf_r}/{n}**.\n"
        f"- Sessions avec un corrigé généré (`.meta.json`) : **{n_corr}/{n}**.\n"
    )
    if sans_sujet:
        entete += f"- Années sans URL de sujet : {', '.join(sans_sujet)}.\n"
    if sans_rapport:
        entete += (
            f"- Années avec sujet et sans URL de rapport : {', '.join(sans_rapport)} "
            "(rapport non publié au manifeste).\n"
        )

    entete += (
        "\n"
        "Les énoncés et les copies générées ne sont pas versionnés (`.gitignore`, "
        "droit d'auteur des banques). Sur un checkout public, les colonnes PDF et "
        "corrigés valent donc « — ». Un poste qui a déjà le corpus les voit ici "
        "sans nouvelle collecte.\n"
        "\n"
        "Les runs historiques Maths A 2022 (opus, sonnet, haiku) sont décrits dans "
        "`docs/BILAN.md` et `INVENTAIRE.md`. La session 2026 documentée dans "
        "`INVENTAIRE.md` est une copie au niveau programme, produite avant la parution "
        "du rapport 2026 (relevé le 2026-11-10) : ce n'est pas un corrigé. Ces fichiers "
        "ne sont pas dans le dépôt.\n"
        "\n"
        "## Détail\n"
        "\n"
        "| Année | Slug | Sujet | Rapport | PDF sujet | PDF rapport | Corrigés | Copies IA |\n"
        "|------:|------|-------|---------|:---------:|:-----------:|----------|-----------|\n"
    )
    lignes_md = []
    for ligne in lignes:
        lignes_md.append(
            "| {annee} | `{slug}` | {sujet} | {rapport} | {ps} | {pr} | {corr} | {copie} |".format(
                annee=ligne.annee,
                slug=ligne.slug,
                sujet=_hote(ligne.sujet_url),
                rapport=_hote(ligne.rapport_url),
                ps="oui" if ligne.sujet_local else "—",
                pr="oui" if ligne.rapport_local else "—",
                corr=_liste(ligne.corriges),
                copie=_liste(ligne.copies_ia),
            )
        )
    return entete + "\n".join(lignes_md) + "\n"
