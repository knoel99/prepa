#!/usr/bin/env python3
"""`git add -f` des corrigés nouveaux ou modifiés, malgré le `.gitignore` (branches de données).

    python3 scripts/ajouter_donnees.py              # ajoute tout ce qui est nouveau ou modifié
    python3 scripts/ajouter_donnees.py --dry-run    # affiche seulement ce qui serait ajouté
    python3 scripts/ajouter_donnees.py <slug> …     # restreint à quelques épreuves
    make donnees-add [ARGS=--dry-run]

Le bloc « Repli legacy » du `.gitignore` ignore `data/generated/corriges/*.md|*.pdf|*.json` :
sur une branche `donnees/*`, un nouveau fichier y est ignoré en silence par `git add`
(docs/PIPELINE.md, « Piège du .gitignore »). Ce script ajoute, dans `data/generated/corriges/` :
corrigés brut/guidé (`.md`, `.tex`, `.pdf`), méta (`.meta.json`), revues (`revue*_<slug>.md`),
`BILAN-*`, `MANIFESTE-*`, et `figures/` ; plus les sources `data/sources/annales/<slug>/` des
épreuves concernées. Jamais `.construction/` ni les sous-produits LaTeX (`.aux`, `.log`…).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verifier_corriges as vc  # noqa: E402

#: Extensions publiables ; tout le reste (`.aux`, `.log`, `.out`, `.synctex.gz`…) est écarté.
EXTENSIONS_CORRIGES = {".md", ".tex", ".pdf", ".json", ".tsv", ".svg"}
EXTENSIONS_SOURCES = {".pdf", ".md"}
#: `corrige-brut_<slug>.md`, `corrige_<slug>.meta.json`, `revue-jury_<slug>.md`, …
FICHIER_SLUG = re.compile(
    r"^(?:corrige|corrige-brut|corrige-guide|revue|revue-jury|revue-programme)_"
    r"(?P<slug>[a-z0-9][a-z0-9_-]*?)(?:\.meta\.json|\.md|\.tex|\.pdf)$"
)


def slug_de(chemin: Path, dossier: Path) -> str | None:
    """Slug de l'épreuve d'un fichier de corrigé (`figures/<slug>/…` compris), sinon None."""
    rel = chemin.relative_to(dossier)
    if len(rel.parts) >= 3 and rel.parts[0] == "figures":
        return rel.parts[1]
    m = FICHIER_SLUG.match(rel.name) if len(rel.parts) == 1 else None
    return m.group("slug") if m else None


def _modifies_ou_nouveaux(dossier: Path) -> list[Path]:
    """Suivis modifiés, et non suivis NON ignorés (ex. `figures/<slug>/*.svg`)."""
    chemins: list[Path] = []
    for args in (["--modified"], ["--others", "--exclude-standard"]):
        sortie = vc._git(["ls-files", *args, "-z", "--", "."], dossier) or ""
        chemins += [dossier / r for r in filter(None, sortie.split("\0"))]
    return chemins


def _candidats(dossier: Path, extensions: set[str]) -> list[Path]:
    """Nouveaux (ignorés ou non) et modifiés de `dossier`, hors `.construction/`."""
    if not dossier.is_dir():
        return []
    vus = (vc.fichiers_ignores(dossier) or []) + _modifies_ou_nouveaux(dossier)
    garde = []
    for p in vus:
        if vc.HORS_DONNEES & set(p.relative_to(dossier).parts):
            continue
        if p.suffix.lower() in extensions and p.is_file():
            garde.append(p)
    return sorted(set(garde))


def fichiers_a_ajouter(corriges: Path, annales: Path, slugs: set[str] | None = None) -> list[Path]:
    """Fichiers à `git add -f` : corrigés nouveaux/modifiés + sources des épreuves concernées."""
    retenus: list[Path] = []
    concernes: set[str] = set()
    for p in _candidats(corriges, EXTENSIONS_CORRIGES):
        slug = slug_de(p, corriges)
        if slugs and slug not in slugs:
            continue
        retenus.append(p)
        if slug:
            concernes.add(slug)
    for slug in sorted(concernes | (slugs or set())):
        retenus += _candidats(annales / slug, EXTENSIONS_SOURCES)
    return retenus


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slugs", nargs="*", help="restreindre à ces épreuves")
    ap.add_argument("--dry-run", action="store_true", help="afficher sans rien ajouter")
    args = ap.parse_args(argv)

    if not vc.DOSSIER.is_dir():
        print(f"{vc.DOSSIER} absent : rien à faire.")
        return 0
    if vc.fichiers_ignores(vc.DOSSIER) is None:
        print(f"{vc.DOSSIER} n'est pas dans un dépôt git : rien à faire.")
        return 0
    annales = vc.RACINE / "data" / "sources" / "annales"
    fichiers = fichiers_a_ajouter(vc.DOSSIER, annales, set(args.slugs) or None)
    if not fichiers:
        print("Aucun fichier de corrigé nouveau ou modifié.")
        return 0
    for p in fichiers:
        print(("  (dry-run) " if args.dry_run else "  + ") + str(p.relative_to(vc.RACINE)))
    if args.dry_run:
        print(f"{len(fichiers)} fichier(s) seraient ajoutés (git add -f).")
        return 0
    rels = [str(p.relative_to(vc.RACINE)) for p in fichiers]
    for i in range(0, len(rels), 200):  # borne la longueur de la ligne de commande
        subprocess.run(["git", "add", "-f", "--", *rels[i : i + 200]], cwd=vc.RACINE, check=True)
    print(f"{len(fichiers)} fichier(s) ajoutés (git add -f). Vérifie avec : git status")
    branche = vc.branche_courante(vc.RACINE) or ""
    if not branche.startswith(vc.PREFIXE_BRANCHE_DONNEES):
        print(f"! branche « {branche or 'HEAD détachée'} » : les corrigés vivent sur donnees/*.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
