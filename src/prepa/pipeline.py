"""Assemble les documents d'une épreuve, génère le corrigé, sépare audit et corrigé."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import config, prompts
from .providers import Document, get_provider


@dataclass
class Epreuve:
    """Une épreuve à corriger : ses métadonnées et ses PDF."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    sujet: Path
    rapport: Path
    programmes: list[Path] = field(default_factory=list)

    def documents(self) -> list[Document]:
        """Ordre recommandé : programmes (stables) d'abord, puis sujet, puis rapport.

        Le point de cache est posé après le dernier programme.
        """
        docs: list[Document] = []
        for n, prog in enumerate(self.programmes):
            docs.append(
                Document(
                    label=f"programme_{prog.stem}",
                    source=f"Programme officiel — {prog.stem}",
                    path=prog,
                    cache_after=(n == len(self.programmes) - 1),
                )
            )
        ref = f"{self.concours} {self.matiere} {self.filiere} {self.annee}"
        docs.append(Document("sujet", f"Sujet — {ref}", self.sujet))
        docs.append(Document("rapport_jury", f"Rapport du jury — {ref}", self.rapport))
        return docs

    def slug(self) -> str:
        parts = [self.concours, self.filiere, self.matiere, str(self.annee)]
        return "_".join(p.lower().replace(" ", "-") for p in parts)


def _extract(tag: str, text: str) -> str | None:
    """Récupère le contenu d'une balise <tag>...</tag> (None si absente)."""
    m = re.search(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL)
    return m.group(1).strip() if m else None


def corriger(
    epreuve: Epreuve,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
) -> Path:
    """Génère le corrigé d'une épreuve. Écrit le corrigé et l'audit. Renvoie le corrigé."""
    provider = get_provider(provider_name)
    system = prompts.system_prompt(epreuve.concours, epreuve.matiere, epreuve.filiere)
    instructions = prompts.user_instructions()

    print(f"[{provider.name}] modèle={provider.model} effort={effort} — {epreuve.slug()}…")
    texte = provider.generate(system, instructions, epreuve.documents(), max_tokens, effort)

    analyse = _extract("analyse_du_rapport", texte)
    corrige = _extract("corrige", texte)

    config.CORRIGES_DIR.mkdir(parents=True, exist_ok=True)
    sortie = config.CORRIGES_DIR / f"corrige_{epreuve.slug()}_{provider.name}.md"
    sortie.write_text(corrige or texte, encoding="utf-8")
    if not corrige:
        print(f"[{provider.name}] Balise <corrige> introuvable : réponse brute écrite.")

    if analyse:
        audit = config.CORRIGES_DIR / f"analyse_{epreuve.slug()}_{provider.name}.md"
        audit.write_text(analyse, encoding="utf-8")
        print(f"[{provider.name}] audit (rapport) : {audit}")

    print(f"[{provider.name}] corrigé : {sortie} ({len(corrige or texte)} caractères)")
    return sortie
