"""Génère la copie IA d'une épreuve : assemble les documents, appelle le modèle,
sépare l'audit de la copie et écrit les sorties.

L'artefact produit est une **copie IA** (la production de l'IA-candidate). Quand le rapport
du jury de l'épreuve est injecté, cette copie est un **corrigé** (référence calée sur les
attentes officielles) ; sinon elle reste une copie IA. La distinction est portée par les
métadonnées (`meta["type"]`), pas par un chemin de code ou un nom de fichier séparé.

Deux modes :
- normal : prompt système + documents composés (programmes, sujet, rapport, et tout
  document de contexte fourni par le harnais de benchmark) ;
- brut : aucun prompt système, sujet seul, consigne minimale (niveau touriste).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from .. import config, prompts
from ..corpus.index import slug as _slug
from ..llm import Document, get_provider
from ..provenance import (
    contributions_redaction,
    identite_historique,
    parametres,
    signer_latex,
    signer_markdown,
)
from .common import extract
from .meta import construire_meta

_ANALYSE = re.compile(r"<analyse_du_rapport>.*?(?:</analyse_du_rapport>|\Z)", re.DOTALL)


def copie_publiable(texte: str) -> str:
    """La copie à publier, jamais l'audit question→jury.

    Une sortie tronquée (balise <copie> ouverte, jamais fermée) ou un modèle
    qui oublie la balise ne doit pas publier `<analyse_du_rapport>` avec la copie.
    """
    copie = extract("copie", texte)
    if copie is not None:
        return copie
    debut = texte.find("<copie>")
    if debut >= 0:
        return texte[debut + len("<copie>") :].strip()
    return _ANALYSE.sub("", texte).strip()


def documents_programmes(programmes: list[Path]) -> list[Document]:
    """Documents des programmes officiels, point de cache posé après le dernier.

    Les programmes sont stables d'un sujet à l'autre : le point de cache évite de les
    repayer à chaque copie de la filière. Factorisation unique (copie, niveaux du
    benchmark, juges, génération de sujets).
    """
    return [
        Document(
            label=f"programme_{prog.stem}",
            source=f"Programme officiel — {prog.stem}",
            path=prog,
            cache_after=(n == len(programmes) - 1),
        )
        for n, prog in enumerate(programmes)
    ]


@dataclass
class ExamContext:
    """Une épreuve à traiter : ses métadonnées et ses documents."""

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
        docs = documents_programmes(self.programmes)
        ref = f"{self.concours} {self.matiere} {self.filiere} {self.annee}"
        docs.append(Document("sujet", f"Sujet — {ref}", self.sujet))
        if self.rapport is not None:
            docs.append(Document("rapport_jury", f"Rapport du jury — {ref}", self.rapport))
        return docs

    def slug(self) -> str:
        return _slug(self.concours, self.filiere, self.matiere, self.annee)


@dataclass
class GeneratedCopy:
    """Résultat d'une génération, en mémoire (sans aucune écriture disque).

    - copie       : la copie à publier (balise <copie>, ou le texte intégral en mode brut) ;
    - analyse     : l'audit question → rapport de jury (balise <analyse_du_rapport>), ou None ;
    - texte       : la réponse brute complète du modèle ;
    - meta        : métadonnées techniques du run (usage, coût, durée, questions, modèle) ;
    - est_corrige : True si le rapport du jury de l'épreuve a été injecté (⇒ c'est un corrigé).

    C'est le point d'entrée réutilisé par le SaaS (web/worker) : produire en mémoire,
    persister ensuite vers Postgres / object storage, sans toucher data/generated/.
    """

    copie: str
    analyse: str | None
    texte: str
    meta: dict
    est_corrige: bool = False


def _est_corrige(documents: list[Document]) -> bool:
    """Une copie est un corrigé ssi le rapport du jury de l'épreuve courante est injecté."""
    return any(getattr(d, "label", "") == "rapport_jury" for d in documents)


def generate_copy(
    epreuve: ExamContext,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    documents: list[Document] | None = None,
    brut: bool = False,
    style: str = "concours",
    format: str = "md",
) -> GeneratedCopy:
    """Génère une copie IA et la renvoie en mémoire — sans écrire le moindre fichier.

    Fonction pure (hors appel réseau au modèle) : assemble les documents, appelle le
    provider, sépare l'audit de la copie. `produce_copy()` l'enveloppe pour la
    persistance CLI.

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
        system = prompts.system_prompt(
            epreuve.concours, epreuve.matiere, epreuve.filiere, style=style, format=format
        )
        instructions = prompts.user_instructions(style=style)
        docs = documents if documents is not None else epreuve.documents()

    print(f"[{provider.name}] modèle={provider.model} effort={effort} — {epreuve.slug()}…")
    res = provider.generate(system, instructions, docs, max_tokens, effort)
    texte = res.text
    effectifs = res.meta.get("parametres_effectifs")
    redaction = (
        parametres(effectifs)
        if effectifs is not None
        else identite_historique(res.meta.get("modele"))
    )
    contributions = contributions_redaction(
        redaction,
        (effectifs or {}).get("continuations", []),
        datetime.now().astimezone().isoformat(timespec="seconds"),
        modele_demande=provider.model,
    )
    est_corrige = _est_corrige(docs)
    copie = copie_publiable(texte)
    if est_corrige:
        signer = signer_latex if format == "latex" else signer_markdown
        copie = signer(copie, contributions)
    analyse = extract("analyse_du_rapport", texte)
    return GeneratedCopy(
        copie=copie,
        analyse=analyse,
        texte=texte,
        meta={**res.meta, "contributions": contributions, "provenance": {"redaction": redaction}},
        est_corrige=est_corrige,
    )


def produce_copy(
    epreuve: ExamContext,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    suffixe: str = "",
    documents: list[Document] | None = None,
    brut: bool = False,
    style: str = "concours",
    format: str = "md",
) -> Path:
    """Génère la copie IA d'une épreuve. Écrit la copie et l'audit. Renvoie la copie.

    Enveloppe de persistance CLI autour de `generate_copy()` : la génération en mémoire
    est faite par cette dernière, on n'ajoute ici que l'écriture des fichiers et du journal.

    documents : liste de Document déjà composée (le harnais de benchmark décide *quoi*
    injecter selon le niveau de connaissance) ; à défaut, epreuve.documents().
    brut : mode « modèle nu » (niveau touriste) — pas de prompt système, sujet seul.
    suffixe : ajouté aux noms de sortie (ex. "_annales") pour des runs disjoints ; non vide
    ⇒ on n'écrit pas dans le journal partagé runs.jsonl (append concurrent non sûr).
    """
    gen = generate_copy(
        epreuve,
        provider_name=provider_name,
        max_tokens=max_tokens,
        effort=effort,
        documents=documents,
        brut=brut,
        style=style,
        format=format,
    )
    texte = gen.texte
    analyse = gen.analyse
    # `copie` vaut None ici (et non le texte intégral) pour préserver le message
    # d'avertissement « balise <copie> introuvable » du comportement CLI historique.
    copie = extract("copie", texte)

    # Nom du run = nom canonique du provider (résolu dans la meta) + suffixe éventuel.
    nom = f"{gen.meta['modele']['provider']}{suffixe}"

    config.COPIES_DIR.mkdir(parents=True, exist_ok=True)
    slug = epreuve.slug()
    if format == "latex":
        from .latex import compiler, document_complet

        sortie = config.COPIES_DIR / f"copie_{slug}_{nom}.tex"
        sortie.write_text(document_complet(gen.copie), encoding="utf-8")
        pdf = compiler(sortie)
        if pdf is not None:
            print(f"[{nom}] PDF : {pdf}")
    else:
        sortie = config.COPIES_DIR / f"copie_{slug}_{nom}.md"
        sortie.write_text(gen.copie, encoding="utf-8")
    # En mode brut, le modèle ne pose pas de balises : le texte intégral EST la copie.
    if not copie and not brut:
        print(f"[{nom}] Balise <copie> introuvable : réponse brute écrite.")

    audit = None
    if analyse:
        audit = config.COPIES_DIR / f"analyse_{slug}_{nom}.md"
        audit.write_text(analyse, encoding="utf-8")
        print(f"[{nom}] audit (rapport) : {audit}")

    _ecrire_meta(
        epreuve,
        nom,
        slug,
        gen.meta,
        sortie,
        audit,
        len(gen.copie),
        ecrire_journal=not suffixe,
        brut=brut,
        est_corrige=gen.est_corrige,
    )
    libelle = "corrigé" if gen.est_corrige else "copie IA"
    print(f"[{nom}] {libelle} : {sortie} ({len(gen.copie)} caractères)")
    return sortie


def _ecrire_meta(
    epreuve: ExamContext,
    provider_name: str,
    slug: str,
    meta_run: dict,
    copie: Path,
    audit: Path | None,
    copie_caracteres: int,
    ecrire_journal: bool = True,
    brut: bool = False,
    est_corrige: bool = False,
) -> None:
    """Écrit le .meta.json jumeau de la copie et (si ecrire_journal) empile dans runs.jsonl."""
    meta = construire_meta(
        epreuve={
            "concours": epreuve.concours,
            "filiere": epreuve.filiere,
            "matiere": epreuve.matiere,
            "annee": epreuve.annee,
        },
        meta_run=meta_run,
        copie_nom=copie.name,
        audit_nom=audit.name if audit else None,
        copie_caracteres=copie_caracteres,
        brut=brut,
        est_corrige=est_corrige,
    )
    jumeau = config.COPIES_DIR / f"copie_{slug}_{provider_name}.meta.json"
    jumeau.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if ecrire_journal:
        journal = config.COPIES_DIR / "runs.jsonl"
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
