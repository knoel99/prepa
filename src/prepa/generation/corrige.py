"""Génère le corrigé d'une épreuve : assemble les documents, appelle le modèle,
sépare l'audit du corrigé et écrit les sorties.

Deux modes :
- normal : prompt système + documents composés (programmes, sujet, rapport, et tout
  document de contexte fourni par le harnais de benchmark) ;
- brut : aucun prompt système, sujet seul, consigne minimale (niveau touriste).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from .. import config, prompts
from ..corpus.index import slug as _slug
from ..llm import Document, get_provider
from .common import extract


@dataclass
class Epreuve:
    """Une épreuve à corriger : ses métadonnées et ses documents."""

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
        return _slug(self.concours, self.filiere, self.matiere, self.annee)


@dataclass
class CorrigeGenere:
    """Résultat d'une génération de corrigé, en mémoire (sans aucune écriture disque).

    - corrige : le corrigé à publier (balise <corrige>, ou le texte intégral en mode brut) ;
    - analyse : l'audit question → rapport de jury (balise <analyse_du_rapport>), ou None ;
    - texte   : la réponse brute complète du modèle ;
    - meta    : métadonnées techniques du run (usage, coût, durée, questions, modèle).

    C'est le point d'entrée réutilisé par le SaaS (web/worker) : produire en mémoire,
    persister ensuite vers Postgres / object storage, sans toucher data/generated/.
    """

    corrige: str
    analyse: str | None
    texte: str
    meta: dict


def generer_corrige(
    epreuve: Epreuve,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    documents: list[Document] | None = None,
    brut: bool = False,
) -> CorrigeGenere:
    """Génère un corrigé et le renvoie en mémoire — sans écrire le moindre fichier.

    Fonction pure (hors appel réseau au modèle) : assemble les documents, appelle le
    provider, sépare l'audit du corrigé. `corriger()` l'enveloppe pour la persistance CLI.

    documents : liste de Document déjà composée (le harnais de benchmark décide *quoi*
    injecter selon le niveau de connaissance) ; à défaut, epreuve.documents().
    brut : mode « modèle nu » (niveau touriste) — pas de prompt système, sujet seul.
    """
    provider = get_provider(provider_name)

    if brut:
        system = ""
        instructions = prompts.BRUT_PROMPT
        docs = [Document("sujet", f"Sujet — {epreuve.matiere} {epreuve.annee}", epreuve.sujet)]
    else:
        system = prompts.system_prompt(epreuve.concours, epreuve.matiere, epreuve.filiere)
        instructions = prompts.user_instructions()
        docs = documents if documents is not None else epreuve.documents()

    print(f"[{provider.name}] modèle={provider.model} effort={effort} — {epreuve.slug()}…")
    res = provider.generate(system, instructions, docs, max_tokens, effort)
    texte = res.text
    analyse = extract("analyse_du_rapport", texte)
    corrige = extract("corrige", texte)
    return CorrigeGenere(corrige=corrige or texte, analyse=analyse, texte=texte, meta=res.meta)


def corriger(
    epreuve: Epreuve,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    suffixe: str = "",
    documents: list[Document] | None = None,
    brut: bool = False,
) -> Path:
    """Génère le corrigé d'une épreuve. Écrit le corrigé et l'audit. Renvoie le corrigé.

    Enveloppe de persistance CLI autour de `generer_corrige()` : la génération en mémoire
    est faite par cette dernière, on n'ajoute ici que l'écriture des fichiers et du journal.

    documents : liste de Document déjà composée (le harnais de benchmark décide *quoi*
    injecter selon le niveau de connaissance) ; à défaut, epreuve.documents().
    brut : mode « modèle nu » (niveau touriste) — pas de prompt système, sujet seul.
    suffixe : ajouté aux noms de sortie (ex. "_annales") pour des runs disjoints ; non vide
    ⇒ on n'écrit pas dans le journal partagé runs.jsonl (append concurrent non sûr).
    """
    gen = generer_corrige(
        epreuve, provider_name=provider_name, max_tokens=max_tokens,
        effort=effort, documents=documents, brut=brut,
    )
    texte = gen.texte
    analyse = gen.analyse
    # `corrige` vaut None ici (et non le texte intégral) pour préserver le message
    # d'avertissement « balise <corrige> introuvable » du comportement CLI historique.
    corrige = extract("corrige", texte)

    # Nom du run = nom canonique du provider (résolu dans la meta) + suffixe éventuel.
    nom = f"{gen.meta['modele']['provider']}{suffixe}"

    config.CORRIGES_DIR.mkdir(parents=True, exist_ok=True)
    slug = epreuve.slug()
    sortie = config.CORRIGES_DIR / f"corrige_{slug}_{nom}.md"
    sortie.write_text(corrige or texte, encoding="utf-8")
    if not corrige:
        # En mode brut, le modèle ne pose pas de balises : le texte intégral EST le corrigé.
        if not brut:
            print(f"[{nom}] Balise <corrige> introuvable : réponse brute écrite.")

    audit = None
    if analyse:
        audit = config.CORRIGES_DIR / f"analyse_{slug}_{nom}.md"
        audit.write_text(analyse, encoding="utf-8")
        print(f"[{nom}] audit (rapport) : {audit}")

    _ecrire_meta(epreuve, nom, slug, gen.meta, sortie, audit, len(corrige or texte),
                 ecrire_journal=not suffixe, brut=brut)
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
    brut: bool = False,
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
        "mode": "brut" if brut else "complet",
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
    q = meta_run.get("questions") or {}
    cout = meta_run.get("cout_usd")
    cout_txt = f"{cout:.2f} $" if isinstance(cout, (int, float)) else "n/d"
    print(
        f"[{provider_name}] méta : {jumeau.name}  "
        f"(durée {meta_run['duree_hms']}, coût ≈ {cout_txt}, "
        f"{q.get('repondues', '?')}/{q.get('total', '?')} questions)"
    )
