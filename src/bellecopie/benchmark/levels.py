"""Échelle de préparation de l'« IA-candidat » pour le benchmark de génération de copies.

Quatre paliers **cumulatifs**, du candidat qui découvre le sujet le jour J à celui qui a
tout préparé. `composer()` produit, pour une épreuve cible, l'ExamContext et la liste de
Document à passer à generation.produce_copy ; le harnais décide *quoi* injecter,
generation décide *comment produire*.

| Code        | Connaissance injectée (cumulative)                                          |
|-------------|----------------------------------------------------------------------------|
| `touriste`  | le sujet seul, sans instruction (modèle nu) — découvre le sujet le jour J  |
| `programme` | a appris le programme (millésime cible), puis découvre le sujet            |
| `annales`   | + s'est entraîné sur les annales (sujets, rapports, copies IA passées)     |
| `jury`      | + a lu le rapport de jury de l'épreuve qu'il compose                        |

Programme : celui du millésime cible uniquement (les annales passées servent d'exemples).
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from .. import corpus
from ..corpus.banques import lien_seulement
from ..generation import ExamContext, documents_programmes, produce_copy
from ..llm import Document

LEVELS = ("touriste", "programme", "annales", "jury")

# Libellés courts, cumulatifs (légendes de graphiques, aide CLI). Le « + » rend visible
# que chaque palier reprend le précédent et ajoute un cran de préparation.
_LIBELLE = {
    "touriste": "L'IA touriste",
    "programme": "+ le programme",
    "annales": "+ les annales",
    "jury": "+ le rapport du jury",
}

# Descriptions cumulatives (phrase complète) pour la doc et l'aide détaillée.
DESCRIPTION = {
    "touriste": "Découvre le sujet le jour J, sans rien avoir préparé.",
    "programme": "A appris le programme, puis découvre le sujet.",
    "annales": "A appris le programme et s'est entraînée sur les annales "
    "(sujets, rapports et copies IA des années passées).",
    "jury": "A appris le programme, s'est entraînée sur les annales et a lu "
    "le rapport de jury de l'épreuve qu'elle compose.",
}


@dataclass
class Plan:
    """Plan d'injection d'un niveau : l'épreuve, ses documents et le mode brut."""

    epreuve: ExamContext
    documents: list[Document] | None  # None ⇒ epreuve.documents()
    brut: bool


def _annales_documents(concours, filiere, matiere, annee, programmes, sujet) -> list[Document]:
    """Socle cumulatif `annales` : programmes + annales antérieures (sujet, rapport,
    notre copie IA) + sujet cible. Partagé par les niveaux `annales` et `jury`.

    Deuxième point de cache posé après la dernière annale : ce bloc (le plus volumineux,
    plusieurs centaines de milliers de jetons au niveau `jury`) est stable d'un run à
    l'autre — il se relit en cache au lieu d'être repayé plein tarif.
    """
    docs = documents_programmes(programmes)
    n_socle = len(docs)
    for ante in corpus.annales_anterieures(matiere, annee, concours, filiere):
        ref = f"{matiere} {ante.annee}"
        docs.append(Document(f"sujet_{ante.annee}", f"Sujet antérieur — {ref}", ante.sujet))
        docs.append(Document(f"rapport_{ante.annee}", f"Rapport antérieur — {ref}", ante.rapport))
        corr = corpus.copie_existante(concours, filiere, matiere, ante.annee)
        if corr is not None:
            docs.append(Document(f"copie_{ante.annee}", f"Copie IA antérieure — {ref}", corr))
    if len(docs) > n_socle:
        docs[-1] = replace(docs[-1], cache_after=True)
    docs.append(Document("sujet", f"Sujet — {concours} {matiere} {filiere} {annee}", sujet))
    return docs


def composer(niveau: str, concours: str, filiere: str, matiere: str, annee: int) -> Plan:
    """Compose le plan d'injection pour un niveau et une épreuve cible."""
    if niveau not in LEVELS:
        raise ValueError(f"niveau inconnu : {niveau!r} (attendu : {', '.join(LEVELS)})")
    if lien_seulement(concours, filiere, matiere, annee):
        # ECRICOME : le PDF d'annales contient le corrigé officiel, qui ne doit jamais
        # atteindre le modèle. Découper d'abord (rôle `decoupeur-rapport`).
        raise ValueError(
            f"{concours} {filiere} {matiere} {annee} : banque « lien seulement », documents "
            "non injectables tels quels (découper sujet et rapport, sans le corrigé officiel)"
        )

    ce = corpus.chemins_epreuve(matiere, annee, concours, filiere)
    programmes = corpus.programme_pour_annee(annee, matiere, filiere, concours)

    # touriste : modèle nu, sujet seul.
    if niveau == "touriste":
        ep = ExamContext(concours, filiere, matiere, annee, sujet=ce.sujet)
        return Plan(ep, None, brut=True)

    # programme : programme + sujet (sans rapport) ; epreuve.documents() suffit.
    if niveau == "programme":
        ep = ExamContext(
            concours, filiere, matiere, annee, sujet=ce.sujet, rapport=None, programmes=programmes
        )
        return Plan(ep, None, brut=False)

    # annales : programme + annales antérieures + sujet cible, sans le rapport du sujet étudié.
    ep = ExamContext(
        concours, filiere, matiere, annee, sujet=ce.sujet, rapport=None, programmes=programmes
    )
    docs = _annales_documents(concours, filiere, matiere, annee, programmes, ce.sujet)
    if niveau == "annales":
        return Plan(ep, docs, brut=False)

    # jury : cumulatif — le socle annales + le rapport du jury de l'épreuve composée.
    ep = ExamContext(
        concours, filiere, matiere, annee, sujet=ce.sujet, rapport=ce.rapport, programmes=programmes
    )
    ref = f"{concours} {matiere} {filiere} {annee}"
    docs.append(Document("rapport_jury", f"Rapport du jury — {ref}", ce.rapport))
    return Plan(ep, docs, brut=False)


def produce_copy_at_level(
    niveau: str,
    concours: str,
    filiere: str,
    matiere: str,
    annee: int,
    provider_name: str = "opus",
    effort: str = "high",
    max_tokens: int = 64000,
    suffixe: str | None = None,
):
    """Compose le niveau et lance la génération de la copie (suffixe = _<niveau> par défaut)."""
    plan = composer(niveau, concours, filiere, matiere, annee)
    suf = f"_{niveau}" if suffixe is None else suffixe
    print(f"[niveau {niveau}] {_LIBELLE[niveau]} — {concours} {matiere} {filiere} {annee}")
    return produce_copy(
        plan.epreuve,
        provider_name=provider_name,
        max_tokens=max_tokens,
        effort=effort,
        suffixe=suf,
        documents=plan.documents,
        brut=plan.brut,
    )
