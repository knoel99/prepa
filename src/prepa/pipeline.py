"""Assemble les documents d'une épreuve, génère le corrigé, sépare audit et corrigé."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import config, prompts
from .providers import Document, get_provider


def _slugify(part: str) -> str:
    """Minuscules ; espaces et caractères non sûrs pour un nom de fichier -> tirets."""
    return re.sub(r"[^\w.-]+", "-", part.lower()).strip("-")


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
        return "_".join(_slugify(p) for p in parts)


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


@dataclass
class Commande:
    """Paramètres de génération d'un sujet d'entraînement inédit."""

    concours: str
    filiere: str
    matiere: str
    annee: int
    programmes: list[Path] = field(default_factory=list)
    themes: list[str] = field(default_factory=list)
    niveau: str | None = None
    nb_questions: int | None = None
    references: list[Path] = field(default_factory=list)
    rapports_reference: list[Path] = field(default_factory=list)
    consignes: list[str] = field(default_factory=list)

    def documents(self) -> list[Document]:
        """Programmes, puis sujets de référence, puis rapports de référence.

        Deux points de cache : après le dernier programme (stable d'une épreuve à
        l'autre — un run A puis B repaye les programmes à 0,1× au lieu du plein tarif)
        et après le dernier document de référence (préfixe complet, utile à la boucle
        de continuation). Avec le prompt système : 3 breakpoints sur les 4 autorisés.
        """
        docs: list[Document] = []
        for n, prog in enumerate(self.programmes):
            docs.append(Document(
                label=f"programme_{prog.stem}",
                source=f"Programme officiel — {prog.stem}",
                path=prog,
                cache_after=(n == len(self.programmes) - 1),
            ))
        for n, ref in enumerate(self.references):
            docs.append(Document(
                label=f"sujet_reference_{ref.stem}",
                source=f"Sujet de référence — {ref.stem}",
                path=ref,
                cache_after=(n == len(self.references) - 1 and not self.rapports_reference),
            ))
        for n, rap in enumerate(self.rapports_reference):
            docs.append(Document(
                label=f"rapport_reference_{rap.stem}",
                source=f"Rapport de référence — {rap.stem}",
                path=rap,
                cache_after=(n == len(self.rapports_reference) - 1),
            ))
        return docs

    def slug(self) -> str:
        parts = [self.concours, self.filiere, self.matiere, str(self.annee)]
        if self.themes:
            parts.append(self.themes[0])
        return "_".join(_slugify(p) for p in parts)


def generer_sujet(
    commande: Commande,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    suffixe: str = "",
) -> Path:
    """Génère un sujet d'entraînement inédit avec son corrigé et sa notice."""
    provider = get_provider(provider_name)
    system = prompts.subject_system_prompt(commande.concours, commande.matiere, commande.filiere)
    instructions = prompts.subject_user_instructions(
        commande.themes, commande.niveau, commande.nb_questions, commande.consignes
    )

    nom = f"{provider.name}{suffixe}"
    print(f"[{nom}] modèle={provider.model} effort={effort} — sujet {commande.slug()}…")
    res = provider.generate(system, instructions, commande.documents(), max_tokens, effort)
    texte = res.text

    if not texte.strip():
        # Réponse vide (ex. stop_reason "refusal") : ne surtout pas écraser un run antérieur.
        raise RuntimeError(
            f"[{nom}] réponse vide (stop_reason={res.meta.get('stop_reason')}) : rien n'est écrit."
        )

    sujet_md = _extract("sujet", texte)
    corrige_md = _extract("corrige", texte)
    notice_md = _extract("notice", texte)

    config.SUJETS_DIR.mkdir(parents=True, exist_ok=True)
    slug = commande.slug()

    # Filet de sécurité : une balise manquante (troncature résiduelle, balise non fermée)
    # ne doit jamais coûter le run — la réponse brute intégrale est conservée à part.
    manquantes = [t for t, v in (("sujet", sujet_md), ("corrige", corrige_md),
                                 ("notice", notice_md)) if not v]
    if manquantes:
        secours = config.SUJETS_DIR / f"sujet_{slug}_{nom}_brut.md"
        secours.write_text(texte, encoding="utf-8")
        print(f"[{nom}] Balise(s) <{'>, <'.join(manquantes)}> introuvable(s) "
              f"(stop={res.meta.get('stop_reason')}) — réponse brute conservée : {secours.name}")

    sortie_sujet = config.SUJETS_DIR / f"sujet_{slug}_{nom}.md"
    if sortie_sujet.exists():
        print(f"[{nom}] {sortie_sujet.name} existe déjà : écrasement "
              f"(passez --suffixe pour conserver plusieurs runs).")
    sortie_sujet.write_text(sujet_md or texte, encoding="utf-8")
    if not sujet_md:
        print(f"[{nom}] Balise <sujet> introuvable : réponse brute écrite.")

    sortie_corrige = None
    if corrige_md:
        sortie_corrige = config.SUJETS_DIR / f"corrige_sujet_{slug}_{nom}.md"
        sortie_corrige.write_text(corrige_md, encoding="utf-8")
        print(f"[{nom}] corrigé : {sortie_corrige}")

    sortie_notice = None
    if notice_md:
        sortie_notice = config.SUJETS_DIR / f"notice_{slug}_{nom}.md"
        sortie_notice.write_text(notice_md, encoding="utf-8")
        print(f"[{nom}] notice : {sortie_notice}")

    _ecrire_meta_sujet(commande, nom, slug, res.meta, sortie_sujet, sortie_corrige,
                       sortie_notice, len(sujet_md or texte), ecrire_journal=not suffixe)
    print(f"[{nom}] sujet : {sortie_sujet} ({len(sujet_md or texte)} caractères)")
    return sortie_sujet


def _ecrire_meta_sujet(
    commande: Commande,
    provider_name: str,
    slug: str,
    meta_run: dict,
    sujet: Path,
    corrige: Path | None,
    notice: Path | None,
    sujet_caracteres: int,
    ecrire_journal: bool = True,
) -> None:
    # Le comptage de questions du provider est une heuristique du pipeline corrigé
    # (« ## Question », tableau d'audit) — non pertinent ici, on le neutralise.
    meta_run = dict(meta_run, questions=None)
    meta = {
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "commande": {
            "concours": commande.concours,
            "filiere": commande.filiere,
            "matiere": commande.matiere,
            "annee": commande.annee,
            "themes": commande.themes,
            "niveau": commande.niveau,
            "nb_questions": commande.nb_questions,
            "consignes": commande.consignes,
            "references": [str(p) for p in commande.references],
            "rapports_reference": [str(p) for p in commande.rapports_reference],
            "programmes": [str(p) for p in commande.programmes],
        },
        **meta_run,
        "sorties": {
            "sujet": sujet.name,
            "corrige": corrige.name if corrige else None,
            "notice": notice.name if notice else None,
            "sujet_caracteres": sujet_caracteres,
        },
    }
    jumeau = config.SUJETS_DIR / f"sujet_{slug}_{provider_name}.meta.json"
    jumeau.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if ecrire_journal:
        journal = config.SUJETS_DIR / "runs.jsonl"
        with journal.open("a", encoding="utf-8") as f:
            f.write(json.dumps(meta, ensure_ascii=False) + "\n")
    print(
        f"[{provider_name}] méta : {jumeau.name}  "
        f"(durée {meta_run['duree_hms']}, coût ≈ {meta_run['cout_usd']:.2f} $)"
    )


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
