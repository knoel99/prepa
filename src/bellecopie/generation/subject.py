"""Génère un sujet d'entraînement inédit, sa copie IA de référence et sa notice.

Réunit le moteur de génération (assemblage des documents, appel modèle, découpage des
balises, écriture) et les spécifications par épreuve type X (Maths A / Maths B). Le
matériau de référence n'est plus restreint à l'X (pare-feu retiré) : toute banque passe.

Le programme injecté est celui du MILLÉSIME de l'année cible (corpus.millesime) : un sujet
2024 est calibré sur le programme 2021, un sujet 2020 sur le programme 2013.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from .. import config, prompts
from ..corpus import programme_pour_annee
from ..corpus.index import _slugify
from ..llm import Document, get_provider
from .common import extract
from .copy import documents_programmes

_RJ = config.ANNALES_DIR


@dataclass
class SubjectRequest:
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
        l'autre) et après le dernier document de référence (préfixe complet, utile à la
        boucle de continuation). Avec le prompt système : 3 breakpoints sur 4 autorisés.
        """
        docs = documents_programmes(self.programmes)
        for n, ref in enumerate(self.references):
            docs.append(
                Document(
                    label=f"sujet_reference_{ref.stem}",
                    source=f"Sujet de référence — {ref.stem}",
                    path=ref,
                    cache_after=(n == len(self.references) - 1 and not self.rapports_reference),
                )
            )
        for n, rap in enumerate(self.rapports_reference):
            docs.append(
                Document(
                    label=f"rapport_reference_{rap.stem}",
                    source=f"Rapport de référence — {rap.stem}",
                    path=rap,
                    cache_after=(n == len(self.rapports_reference) - 1),
                )
            )
        return docs

    def slug(self) -> str:
        parts = [self.concours, self.filiere, self.matiere, str(self.annee)]
        if self.themes:
            parts.append(self.themes[0])
        return "_".join(_slugify(p) for p in parts)


@dataclass
class SujetTexte:
    """Sujet, copie de référence et notice, avant l'écriture disque du CLI."""

    sujet: str | None
    copie: str | None
    notice: str | None
    brut: str
    meta: dict
    nom: str
    model: str


def generer_sujet_memoire(
    commande: SubjectRequest,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    suffixe: str = "",
    *,
    afficher: bool = False,
) -> SujetTexte:
    """Appelle le fournisseur et découpe les balises. N'écrit aucun fichier.

    C'est le cœur partagé par le CLI (`generate_subject`) et la surface
    « S'entraîner ». `afficher` reprend la ligne de progression du CLI.
    """
    provider = get_provider(provider_name)
    system = prompts.subject_system_prompt(commande.concours, commande.matiere, commande.filiere)
    instructions = prompts.subject_user_instructions(
        commande.themes, commande.niveau, commande.nb_questions, commande.consignes
    )
    nom = f"{provider.name}{suffixe}"
    if afficher:
        print(f"[{nom}] modèle={provider.model} effort={effort} — sujet {commande.slug()}…")
    res = provider.generate(system, instructions, commande.documents(), max_tokens, effort)
    texte = res.text
    if not texte.strip():
        raise RuntimeError(
            f"[{nom}] réponse vide (stop_reason={res.meta.get('stop_reason')}) : rien n'est écrit."
        )
    return SujetTexte(
        sujet=extract("sujet", texte),
        copie=extract("copie", texte),
        notice=extract("notice", texte),
        brut=texte,
        meta=dict(res.meta),
        nom=nom,
        model=provider.model,
    )


def generate_subject(
    commande: SubjectRequest,
    provider_name: str = "opus",
    max_tokens: int = 64000,
    effort: str = "high",
    suffixe: str = "",
) -> Path:
    """Génère un sujet d'entraînement inédit avec sa copie IA de référence et sa notice."""
    produit = generer_sujet_memoire(
        commande,
        provider_name=provider_name,
        max_tokens=max_tokens,
        effort=effort,
        suffixe=suffixe,
        afficher=True,
    )
    texte = produit.brut
    sujet_md = produit.sujet
    copie_md = produit.copie
    notice_md = produit.notice
    nom = produit.nom

    config.SUBJECTS_DIR.mkdir(parents=True, exist_ok=True)
    slug = commande.slug()

    manquantes = [
        t for t, v in (("sujet", sujet_md), ("copie", copie_md), ("notice", notice_md)) if not v
    ]
    if manquantes:
        secours = config.SUBJECTS_DIR / f"sujet_{slug}_{nom}_brut.md"
        secours.write_text(texte, encoding="utf-8")
        print(
            f"[{nom}] Balise(s) <{'>, <'.join(manquantes)}> introuvable(s) "
            f"(stop={produit.meta.get('stop_reason')}) — réponse brute conservée : {secours.name}"
        )

    sortie_sujet = config.SUBJECTS_DIR / f"sujet_{slug}_{nom}.md"
    if sortie_sujet.exists():
        print(
            f"[{nom}] {sortie_sujet.name} existe déjà : écrasement "
            f"(passez --suffixe pour conserver plusieurs runs)."
        )
    sortie_sujet.write_text(sujet_md or texte, encoding="utf-8")
    if not sujet_md:
        print(f"[{nom}] Balise <sujet> introuvable : réponse brute écrite.")

    sortie_copie = None
    if copie_md:
        sortie_copie = config.SUBJECTS_DIR / f"copie_sujet_{slug}_{nom}.md"
        sortie_copie.write_text(copie_md, encoding="utf-8")
        print(f"[{nom}] copie IA de référence : {sortie_copie}")

    sortie_notice = None
    if notice_md:
        sortie_notice = config.SUBJECTS_DIR / f"notice_{slug}_{nom}.md"
        sortie_notice.write_text(notice_md, encoding="utf-8")
        print(f"[{nom}] notice : {sortie_notice}")

    _ecrire_meta_sujet(
        commande,
        nom,
        slug,
        produit.meta,
        sortie_sujet,
        sortie_copie,
        sortie_notice,
        len(sujet_md or texte),
        ecrire_journal=not suffixe,
    )
    print(f"[{nom}] sujet : {sortie_sujet} ({len(sujet_md or texte)} caractères)")
    return sortie_sujet


def _ecrire_meta_sujet(
    commande: SubjectRequest,
    provider_name: str,
    slug: str,
    meta_run: dict,
    sujet: Path,
    copie: Path | None,
    notice: Path | None,
    sujet_caracteres: int,
    ecrire_journal: bool = True,
) -> None:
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
            "copie": copie.name if copie else None,
            "notice": notice.name if notice else None,
            "sujet_caracteres": sujet_caracteres,
        },
    }
    jumeau = config.SUBJECTS_DIR / f"sujet_{slug}_{provider_name}.meta.json"
    jumeau.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if ecrire_journal:
        journal = config.SUBJECTS_DIR / "runs.jsonl"
        with journal.open("a", encoding="utf-8") as f:
            f.write(json.dumps(meta, ensure_ascii=False) + "\n")
    cout = meta_run.get("cout_usd")
    cout_txt = f"{cout:.2f} $" if isinstance(cout, (int, float)) else "n/d"
    print(
        f"[{provider_name}] méta : {jumeau.name}  "
        f"(durée {meta_run['duree_hms']}, coût ≈ {cout_txt})"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Spécifications par épreuve type X (Maths A / Maths B) + pare-feu X / X-ENS.
# Les références viennent exclusivement de data/sources/annales/x-ens_* .
# ─────────────────────────────────────────────────────────────────────────────

EPREUVES: dict[str, dict] = {
    "A": {
        "concours": "X-ENS",
        "filiere": "MP",
        "matiere": "Maths A",
        "consignes": [
            "Épreuve cible : Mathématiques A (épreuve n° 1, commune X-ENS, filière MP), "
            "4 heures, calculatrice interdite. Signature de l'épreuve : un objet unique, "
            "souvent à vocation géométrique, dont la difficulté tient à l'abstraction "
            "structurelle et à l'assimilation cumulative des notations ; elle doit "
            "discriminer jusqu'aux candidats des ENS.",
            "Évite aussi tout thème que tu sais avoir été posé à une épreuve de "
            "Mathématiques A du concours X-ENS ces dernières années.",
        ],
        "reference": _RJ / "x-ens_mp_maths_2022" / "2022_MP_SUJET_MATHS_A_X.pdf",
        "rapports": [
            _RJ / "x-ens_mp_maths_2022" / "2022_MP_RAPPORT_MATHS_A_X.pdf",
        ],
    },
    "B": {
        "concours": "X",
        "filiere": "MP-MPI",
        "matiere": "Maths B",
        "consignes": [
            "Épreuve cible : Mathématiques B (épreuve n° 3, propre à l'École "
            "polytechnique, filières MP-MPI), 4 heures, calculatrice interdite — la "
            "page de garde est au format X seul, comme les sessions 2023 et suivantes. "
            "Signature de l'épreuve : ancrée sur des points importants du programme, "
            "elle balaye 3 à 4 chapitres distincts via deux piliers développés en "
            "parallèle qui fusionnent dans la partie finale ; difficulté plus technique "
            "que conceptuelle.",
        ],
        "reference": _RJ / "x-ens_mp_maths_2022" / "2022_MP_SUJET_MATHS_B_X.pdf",
        "rapports": [
            _RJ / "x-ens_mp_maths_2022" / "2022_MP_RAPPORT_MATHS_B_X.pdf",
            _RJ / "x-ens_mp_maths_2023" / "2023_MP-MPI_RAPPORT_MATHS_B_X.pdf",
            _RJ / "x-ens_mp_maths_2024" / "2024_MP-MPI_RAPPORT_MATHS_B_X.pdf",
        ],
    },
}


def commande_pour_epreuve(
    epreuve: str,
    annee: int,
    *,
    themes: list[str] | None = None,
    eviter: list[str] | None = None,
    niveau: str | None = None,
    nb_questions: int | None = None,
    programmes: list[Path] | None = None,
    reference: Path | None = None,
    rapports_reference: list[Path] | None = None,
    sans_rapports: bool = False,
) -> SubjectRequest:
    """Assemble la commande du moteur pour une épreuve connue (`A` ou `B`)."""
    if epreuve not in EPREUVES:
        raise ValueError(f"épreuve inconnue : {epreuve!r}")
    spec = EPREUVES[epreuve]
    reference = reference or spec["reference"]
    rapports = [] if sans_rapports else (rapports_reference or spec["rapports"])
    themes = list(themes or [])
    eviter = list(eviter or [])

    consignes = list(spec["consignes"])
    if rapports:
        consignes.append(
            "Le thème du sujet ne doit reprendre ni celui du sujet de référence fourni, "
            "ni ceux des sujets décrits dans les rapports de jury fournis."
        )
    else:
        consignes.append(
            "Le thème du sujet ne doit pas reprendre celui du sujet de référence fourni."
        )
    if eviter:
        consignes.append("Thèmes à éviter en outre : " + ", ".join(eviter) + ".")

    # Programme du millésime cible (réforme 2021 appliquée dès la session 2023).
    programmes = programmes or programme_pour_annee(
        annee, spec["matiere"], spec["filiere"], spec["concours"]
    )

    return SubjectRequest(
        concours=spec["concours"],
        filiere=spec["filiere"],
        matiere=spec["matiere"],
        annee=annee,
        programmes=programmes,
        themes=themes,
        niveau=niveau,
        nb_questions=nb_questions,
        references=[reference],
        rapports_reference=rapports,
        consignes=consignes,
    )


def _construire_commande(epreuve: str, args: argparse.Namespace) -> SubjectRequest:
    return commande_pour_epreuve(
        epreuve,
        args.annee,
        themes=args.themes,
        eviter=args.eviter,
        niveau=args.niveau,
        nb_questions=args.nb_questions,
        programmes=args.programmes or None,
        reference=args.reference,
        rapports_reference=args.rapports_reference or None,
        sans_rapports=args.sans_rapports,
    )


def _verifier(commande: SubjectRequest, parser: argparse.ArgumentParser) -> None:
    for chemin in [*commande.programmes, *commande.references, *commande.rapports_reference]:
        if not chemin.exists():
            parser.error(f"Fichier introuvable : {chemin}")


def _dry_run(commande: SubjectRequest) -> None:
    print(f"=== {commande.matiere} {commande.annee} — injection ===")
    for doc in commande.documents():
        taille = doc.path.stat().st_size if doc.path.exists() else 0
        cache = "  [point de cache]" if doc.cache_after else ""
        print(f"  {doc.source}  ({taille / 1024:.0f} Ko){cache}")
    system = prompts.subject_system_prompt(commande.concours, commande.matiere, commande.filiere)
    tache = prompts.subject_user_instructions(
        commande.themes, commande.niveau, commande.nb_questions, commande.consignes
    )
    print(f"  prompt système : {len(system)} caractères")
    print("--- tâche ---")
    print(tache)
    print()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="bellecopie generer-sujet",
        description="Génère des sujets d'entraînement type X (Maths A, Maths B, ou les deux).",
    )
    p.add_argument(
        "--epreuve",
        default="AB",
        choices=["A", "B", "AB"],
        help="épreuve(s) à générer : A, B, ou AB pour les deux (défaut : AB)",
    )
    p.add_argument("--annee", type=int, default=2026, help="session cible fictive (défaut : 2026)")
    p.add_argument(
        "--theme",
        action="append",
        default=[],
        dest="themes",
        help="thème imposé (répétable ; défaut : le modèle choisit un thème inédit)",
    )
    p.add_argument(
        "--eviter",
        action="append",
        default=[],
        help="thème à éviter (répétable), en plus des thèmes des annales injectées",
    )
    p.add_argument("--niveau", default=None, help="difficulté cible (défaut : niveau X réel)")
    p.add_argument("--nb-questions", type=int, default=None, dest="nb_questions")
    p.add_argument(
        "--programme",
        type=Path,
        action="append",
        default=[],
        dest="programmes",
        help="programme officiel (répétable ; défaut : millésime de l'année cible)",
    )
    p.add_argument(
        "--reference",
        type=Path,
        default=None,
        help="sujet X de référence (défaut : le sujet 2022 de l'épreuve)",
    )
    p.add_argument(
        "--rapport-reference",
        type=Path,
        action="append",
        default=[],
        dest="rapports_reference",
        help="rapport X de référence (répétable ; défaut : rapports de l'épreuve)",
    )
    p.add_argument(
        "--sans-rapports", action="store_true", help="n'injecte aucun rapport de jury (ablation)"
    )
    from ..llm import PROVIDERS_CLI

    p.add_argument("--provider", default="opus", choices=PROVIDERS_CLI)
    p.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=128_000)
    p.add_argument(
        "--suffixe", default="", help="suffixe des noms de sortie (désactive runs.jsonl)"
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="affiche les documents injectés et la tâche, sans appel API",
    )
    args = p.parse_args(argv)

    epreuves = list(args.epreuve)  # "AB" -> ["A", "B"]
    if len(epreuves) > 1 and (args.reference or args.rapports_reference):
        p.error(
            "--reference / --rapport-reference ne s'appliquent qu'à une seule "
            "épreuve : précisez --epreuve A ou --epreuve B"
        )
    if args.sans_rapports and args.rapports_reference:
        p.error("--sans-rapports et --rapport-reference sont incompatibles")

    commandes = []
    for ep in epreuves:
        commande = _construire_commande(ep, args)
        _verifier(commande, p)
        commandes.append(commande)

    for commande in commandes:
        if args.dry_run:
            _dry_run(commande)
            continue
        generate_subject(
            commande,
            provider_name=args.provider,
            max_tokens=args.max_tokens,
            effort=args.effort,
            suffixe=args.suffixe,
        )
    if args.dry_run:
        print("(dry-run : aucun appel API)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
