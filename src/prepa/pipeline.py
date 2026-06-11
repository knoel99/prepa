"""Assemble les documents d'une épreuve, génère le corrigé, sépare audit et corrigé."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime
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
    rapport: Path | None = None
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
        if self.rapport is not None:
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
    suffixe: str = "",
) -> Path:
    """Génère le corrigé d'une épreuve. Écrit le corrigé et l'audit. Renvoie le corrigé.

    suffixe : ajouté aux noms de sortie (ex. "_medium") pour des runs parallèles sans
    collision ; non vide ⇒ on n'écrit pas dans le journal partagé runs.jsonl (append
    concurrent non sûr) — seul le .meta.json jumeau, unique, est écrit.
    """
    provider = get_provider(provider_name)
    system = prompts.system_prompt(epreuve.concours, epreuve.matiere, epreuve.filiere)
    instructions = prompts.user_instructions()

    nom = f"{provider.name}{suffixe}"
    print(f"[{nom}] modèle={provider.model} effort={effort} — {epreuve.slug()}…")
    res = provider.generate(system, instructions, epreuve.documents(), max_tokens, effort)
    texte = res.text

    analyse = _extract("analyse_du_rapport", texte)
    corrige = _extract("corrige", texte)

    config.CORRIGES_DIR.mkdir(parents=True, exist_ok=True)
    slug = epreuve.slug()
    sortie = config.CORRIGES_DIR / f"corrige_{slug}_{nom}.md"
    sortie.write_text(corrige or texte, encoding="utf-8")
    if not corrige:
        print(f"[{nom}] Balise <corrige> introuvable : réponse brute écrite.")

    audit = None
    if analyse:
        audit = config.CORRIGES_DIR / f"analyse_{slug}_{nom}.md"
        audit.write_text(analyse, encoding="utf-8")
        print(f"[{nom}] audit (rapport) : {audit}")

    _ecrire_meta(epreuve, nom, slug, res.meta, sortie, audit, len(corrige or texte),
                 ecrire_journal=not suffixe)
    print(f"[{nom}] corrigé : {sortie} ({len(corrige or texte)} caractères)")
    return sortie


def _ecrire_meta(
    epreuve: Epreuve,
    provider_name: str,
    slug: str,
    meta_run: dict,
    corrige: Path,
    audit: Path | None,
    corrige_caracteres: int,
    ecrire_journal: bool = True,
) -> None:
    """Écrit le .meta.json jumeau du corrigé et (si ecrire_journal) empile dans runs.jsonl."""
    meta = {
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "epreuve": {
            "concours": epreuve.concours,
            "filiere": epreuve.filiere,
            "matiere": epreuve.matiere,
            "annee": epreuve.annee,
        },
        **meta_run,
        "sorties": {
            "corrige": corrige.name,
            "audit": audit.name if audit else None,
            "corrige_caracteres": corrige_caracteres,
        },
    }
    jumeau = config.CORRIGES_DIR / f"corrige_{slug}_{provider_name}.meta.json"
    jumeau.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if ecrire_journal:
        journal = config.CORRIGES_DIR / "runs.jsonl"
        with journal.open("a", encoding="utf-8") as f:
            f.write(json.dumps(meta, ensure_ascii=False) + "\n")
    print(
        f"[{provider_name}] méta : {jumeau.name}  "
        f"(durée {meta_run['duree_hms']}, coût ≈ {meta_run['cout_usd']:.2f} $, "
        f"{meta_run['questions']['repondues']}/{meta_run['questions']['total']} questions)"
    )
