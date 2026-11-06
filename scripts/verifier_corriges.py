#!/usr/bin/env python3
"""Contrôle de forme des corrigés brut/guidé (docs/CORRIGES.md), sans dépendance.

    python3 scripts/verifier_corriges.py                       # tout data/generated/corriges/
    python3 scripts/verifier_corriges.py ccinp_mp_maths-1_2026  # un ou plusieurs slugs

Code de sortie 1 si une erreur bloquante est trouvée. Ne juge pas le fond : il vérifie
la présence des fichiers, la méta, la structure imposée et les constructions que KaTeX
ne rend pas.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "data" / "generated" / "corriges"
AVERTISSEMENT = "Corrigé rédigé par IA"
INTERDITS = [
    r"\\begin\{tikzpicture\}",
    r"\\newcommand",
    r"\\usepackage",
    r"\\documentclass",
    r"\\begin\{align\*?\}",
    r"\\begin\{equation\*?\}",
    r"\\begin\{itemize\}",
    r"\\begin\{enumerate\}",
    r"\\section\{",
]
ENCADRE = re.compile(r"^> \[!(INDICATION|METHODE|PIEGE|JURY)\]", re.M)


def _sans_code(texte: str) -> str:
    return re.sub(r"```.*?```", "", texte, flags=re.S)


def _commun(nom: str, texte: str) -> list[str]:
    err = []
    lignes = texte.lstrip().splitlines()
    if not lignes or not lignes[0].startswith("# "):
        err.append(f"{nom} : la première ligne doit être un titre « # … »")
    if AVERTISSEMENT not in texte[:600]:
        err.append(f"{nom} : avertissement « {AVERTISSEMENT}… » absent de l'en-tête")
    corps = _sans_code(texte)
    if corps.count("$$") % 2:
        err.append(f"{nom} : nombre impair de $$ (bloc mathématique non fermé)")
    for motif in INTERDITS:
        if re.search(motif, corps):
            err.append(f"{nom} : construction non rendue par KaTeX/Markdown : {motif}")
    return err


def verifier(slug: str) -> tuple[list[str], list[str]]:
    erreurs: list[str] = []
    alertes: list[str] = []
    fichiers = {
        "meta": DOSSIER / f"corrige_{slug}.meta.json",
        "brut": DOSSIER / f"corrige-brut_{slug}.md",
        "guide": DOSSIER / f"corrige-guide_{slug}.md",
        "revue": DOSSIER / f"revue_{slug}.md",
    }
    for p in fichiers.values():
        if not p.exists():
            erreurs.append(f"fichier manquant : {p.name}")
    if erreurs:
        return erreurs, alertes

    try:
        meta = json.loads(fichiers["meta"].read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"méta illisible : {exc}"], alertes
    for cle in ("slug", "epreuve", "modele", "source", "sorties", "revue", "questions"):
        if cle not in meta:
            erreurs.append(f"méta : clé « {cle} » absente")
    if meta.get("slug") != slug:
        erreurs.append(f"méta : slug {meta.get('slug')!r} ≠ {slug!r}")
    ep = meta.get("epreuve", {})
    for cle in ("concours", "filiere", "matiere", "annee"):
        if cle not in ep:
            erreurs.append(f"méta : epreuve.{cle} absent")

    brut = fichiers["brut"].read_text(encoding="utf-8")
    guide = fichiers["guide"].read_text(encoding="utf-8")
    erreurs += _commun(fichiers["brut"].name, brut)
    erreurs += _commun(fichiers["guide"].name, guide)

    if ENCADRE.search(brut):
        erreurs.append("brut : encadrés pédagogiques ([!INDICATION]…) réservés au guidé")
    for titre in ("## Présentation du sujet", "## Bilan"):
        if titre not in guide:
            erreurs.append(f"guidé : section « {titre} » absente")
    n_ind = len(re.findall(r"^> \[!INDICATION\]", guide, re.M))
    n_sol = len(re.findall(r"^#### Solution", guide, re.M))
    n_q = int(meta.get("questions") or 0)
    if n_ind == 0:
        erreurs.append("guidé : aucune [!INDICATION]")
    if n_q and n_sol < 0.9 * n_q:
        alertes.append(f"guidé : {n_sol} « #### Solution » pour {n_q} questions annoncées")
    if len(guide) < 1.2 * len(brut):
        alertes.append(
            f"guidé ({len(guide)} c.) à peine plus long que le brut ({len(brut)} c.) : "
            "indications/méthodes trop maigres ?"
        )
    if len(brut) < 4000:
        alertes.append(f"brut très court ({len(brut)} c.)")
    return erreurs, alertes


def main(argv: list[str]) -> int:
    slugs = argv or sorted(
        p.name[len("corrige_") : -len(".meta.json")] for p in DOSSIER.glob("corrige_*.meta.json")
    )
    if not slugs:
        print(f"Aucun corrigé dans {DOSSIER}")
        return 0
    ko = 0
    for slug in slugs:
        erreurs, alertes = verifier(slug)
        etat = "KO" if erreurs else "ok"
        print(f"[{etat}] {slug}")
        for e in erreurs:
            print(f"   ✗ {e}")
        for a in alertes:
            print(f"   ! {a}")
        ko += bool(erreurs)
    print(f"{len(slugs) - ko}/{len(slugs)} corrigé(s) conformes.")
    return 1 if ko else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
