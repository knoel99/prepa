"""Échelle de connaissance injectée pour le benchmark de génération de corrigés.

Quatre niveaux, du modèle nu à la documentation complète. `composer()` produit, pour une
épreuve cible, l'Epreuve et la liste de Document à passer à generation.corriger ; le
harnais décide *quoi* injecter, generation décide *comment produire*.

| Niveau | Connaissance injectée                                                        |
|--------|------------------------------------------------------------------------------|
| N0     | le sujet seul, sans instruction (modèle nu)                                  |
| N1     | programme(millésime cible) + sujet                                           |
| N2     | N1 + pour chaque année < cible : sujet, rapport, et notre corrigé généré     |
| N3     | N2 + le rapport du jury du sujet étudié                                       |

Programme : celui du millésime cible uniquement (les annales passées servent d'exemples).
"""

from __future__ import annotations

from dataclasses import dataclass

from .. import corpus
from ..generation import Epreuve, corriger
from ..llm import Document

NIVEAUX = ("N0", "N1", "N2", "N3")

_LIBELLE = {
    "N0": "brut (sujet seul)",
    "N1": "programme + sujet",
    "N2": "programme + historique (annales + corrigés passés)",
    "N3": "documentation complète (+ rapport du sujet)",
}


@dataclass
class Plan:
    """Plan d'injection d'un niveau : l'épreuve, ses documents et le mode brut."""

    epreuve: Epreuve
    documents: list[Document] | None  # None ⇒ epreuve.documents()
    brut: bool


def _programmes_documents(programmes) -> list[Document]:
    docs = []
    for n, prog in enumerate(programmes):
        docs.append(Document(
            label=f"programme_{prog.stem}",
            source=f"Programme officiel — {prog.stem}",
            path=prog,
            cache_after=(n == len(programmes) - 1),
        ))
    return docs


def composer(niveau: str, concours: str, filiere: str, matiere: str, annee: int) -> Plan:
    """Compose le plan d'injection pour un niveau et une épreuve cible."""
    if niveau not in NIVEAUX:
        raise ValueError(f"niveau inconnu : {niveau!r} (attendu : {', '.join(NIVEAUX)})")

    ce = corpus.chemins_epreuve(matiere, annee)
    programmes = corpus.programme_pour_annee(annee, matiere, filiere)

    # N0 : modèle nu, sujet seul.
    if niveau == "N0":
        ep = Epreuve(concours, filiere, matiere, annee, sujet=ce.sujet)
        return Plan(ep, None, brut=True)

    # N1 : programme + sujet (sans rapport) ; epreuve.documents() suffit.
    if niveau == "N1":
        ep = Epreuve(concours, filiere, matiere, annee, sujet=ce.sujet,
                     rapport=None, programmes=programmes)
        return Plan(ep, None, brut=False)

    # N3 : programme + sujet + rapport du sujet étudié ; epreuve.documents() suffit.
    if niveau == "N3":
        ep = Epreuve(concours, filiere, matiere, annee, sujet=ce.sujet,
                     rapport=ce.rapport, programmes=programmes)
        return Plan(ep, None, brut=False)

    # N2 : programme + annales antérieures (sujet, rapport, notre corrigé) + sujet cible,
    # sans le rapport du sujet étudié.
    ep = Epreuve(concours, filiere, matiere, annee, sujet=ce.sujet,
                 rapport=None, programmes=programmes)
    docs = _programmes_documents(programmes)
    for ante in corpus.annales_anterieures(matiere, annee):
        ref = f"{matiere} {ante.annee}"
        docs.append(Document(f"sujet_{ante.annee}", f"Sujet antérieur — {ref}", ante.sujet))
        docs.append(Document(f"rapport_{ante.annee}", f"Rapport antérieur — {ref}", ante.rapport))
        corr = corpus.corrige_existant(concours, filiere, matiere, ante.annee)
        if corr is not None:
            docs.append(Document(f"corrige_{ante.annee}", f"Corrigé antérieur — {ref}", corr))
    docs.append(Document("sujet", f"Sujet — {concours} {matiere} {filiere} {annee}", ce.sujet))
    return Plan(ep, docs, brut=False)


def corriger_niveau(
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
    """Compose le niveau et lance la génération du corrigé (suffixe = _<niveau> par défaut)."""
    plan = composer(niveau, concours, filiere, matiere, annee)
    suf = f"_{niveau}" if suffixe is None else suffixe
    print(f"[niveau {niveau}] {_LIBELLE[niveau]} — {concours} {matiere} {filiere} {annee}")
    return corriger(
        plan.epreuve,
        provider_name=provider_name,
        max_tokens=max_tokens,
        effort=effort,
        suffixe=suf,
        documents=plan.documents,
        brut=plan.brut,
    )
