#!/usr/bin/env python3
"""Génère les sous-agents Claude Code (`.claude/agents/`) depuis les fiches neutres `agents/`.

    python3 scripts/generer_agents.py              # écrit .claude/agents/<nom>.md
    python3 scripts/generer_agents.py --verifier   # code 1 si un fichier généré est périmé

Les fiches `agents/*.md` sont la seule source : un en-tête neutre (`nom`, `description`,
`outils`, `palier`, `effort`) et des consignes en Markdown, lisibles par n'importe quel
agent (Cursor, Codex, Grok, Gemini…). Ce script les traduit au format Claude Code :
palier → modèle, outils abstraits → outils Claude. Les fichiers de `.claude/agents/` qui ne
viennent pas d'une fiche (Explore, log-reader) ne sont pas touchés. Sans dépendance.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "agents"
CIBLE = RACINE / ".claude" / "agents"

# Même convention de paliers que le registre `llm/openai_compat.VARIANTES`.
PALIER_CLAUDE = {"small": "haiku", "medium": "sonnet", "large": "opus"}
OUTILS_CLAUDE = {
    "lecture": ["Read", "Grep", "Glob"],
    "shell": ["Bash"],
    "web": ["WebFetch", "WebSearch"],
}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
CHAMPS = ("nom", "description", "outils", "palier", "effort")
EN_TETE = re.compile(r"\A---\n(?P<champs>.*?)\n---\n(?P<corps>.*)\Z", re.S)
MARQUE = "<!-- Généré par scripts/generer_agents.py depuis agents/{nom}.md : ne pas modifier. -->"


def lire_fiche(chemin: Path) -> tuple[dict[str, str], str]:
    """En-tête et corps d'une fiche ; lève ValueError si l'en-tête est invalide."""
    m = EN_TETE.match(chemin.read_text(encoding="utf-8"))
    if not m:
        raise ValueError(f"{chemin.name} : en-tête `---` absent")
    champs: dict[str, str] = {}
    for ligne in m["champs"].splitlines():
        cle, sep, valeur = ligne.partition(":")
        if not sep:
            raise ValueError(f"{chemin.name} : ligne d'en-tête illisible : {ligne!r}")
        champs[cle.strip()] = valeur.strip()
    manquants = [c for c in CHAMPS if c not in champs]
    if manquants:
        raise ValueError(f"{chemin.name} : champs manquants : {', '.join(manquants)}")
    if champs["nom"] != chemin.stem:
        raise ValueError(f"{chemin.name} : `nom` doit valoir {chemin.stem!r}")
    if champs["palier"] not in PALIER_CLAUDE:
        raise ValueError(f"{chemin.name} : palier inconnu {champs['palier']!r}")
    if champs["effort"] not in EFFORTS:
        raise ValueError(f"{chemin.name} : effort inconnu {champs['effort']!r}")
    for outil in _outils(champs):
        if outil not in OUTILS_CLAUDE:
            raise ValueError(f"{chemin.name} : outil inconnu {outil!r}")
    return champs, m["corps"]


def _outils(champs: dict[str, str]) -> list[str]:
    return [o.strip() for o in champs["outils"].split(",") if o.strip()]


def rendre_claude(champs: dict[str, str], corps: str) -> str:
    """Fichier `.claude/agents/<nom>.md` correspondant à une fiche."""
    outils = [o for abstrait in _outils(champs) for o in OUTILS_CLAUDE[abstrait]]
    return (
        "---\n"
        f"name: {champs['nom']}\n"
        f"description: {champs['description']}\n"
        f"tools: {', '.join(outils)}\n"
        f"model: {PALIER_CLAUDE[champs['palier']]}\n"
        f"effort: {champs['effort']}\n"
        "---\n\n"
        f"{MARQUE.format(nom=champs['nom'])}\n"
        f"{corps}"
    )


def attendus() -> dict[Path, str]:
    """{chemin cible: contenu} pour toutes les fiches de `agents/` (hors README)."""
    out: dict[Path, str] = {}
    for fiche in sorted(SOURCES.glob("*.md")):
        if fiche.name == "README.md":
            continue
        champs, corps = lire_fiche(fiche)
        out[CIBLE / fiche.name] = rendre_claude(champs, corps)
    return out


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    verifier = "--verifier" in argv
    perimes = []
    for chemin, contenu in attendus().items():
        actuel = chemin.read_text(encoding="utf-8") if chemin.exists() else None
        if actuel == contenu:
            continue
        if verifier:
            perimes.append(chemin.relative_to(RACINE))
        else:
            chemin.parent.mkdir(parents=True, exist_ok=True)
            chemin.write_text(contenu, encoding="utf-8")
            print(f"écrit {chemin.relative_to(RACINE)}")
    if perimes:
        print("Sous-agents périmés, lancez `python3 scripts/generer_agents.py` :")
        for p in perimes:
            print(f"  {p}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
