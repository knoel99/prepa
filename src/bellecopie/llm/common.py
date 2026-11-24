"""Logique partagée entre fournisseurs (Anthropic et compatibles OpenAI).

Regroupe ce qui était dupliqué dans chaque provider : repérage/comptage des questions,
construction des métadonnées de run, parsing de la sortie structurée, journal de fin,
et relance avec backoff des appels réseau transitoirement en échec (429, 5xx, coupures).
"""

from __future__ import annotations

import json
import random
import re
import sys
import time
import urllib.error
from collections.abc import Callable
from typing import TypeVar

# Repérage des questions : en-têtes de la copie et lignes du tableau d'audit.
# Deux formats de copie : Markdown (« ## Question 3 ») et LaTeX (« \subsection*{Question 3} »).
Q_COPIE = re.compile(r"(?:##\s*|\\(?:sub)*section\*?\{\s*)Question\s+([0-9]+[a-zA-Z]?)")
Q_AUDIT = re.compile(r"(?m)^\|\s*([0-9]+[a-zA-Z]?)\s*\|")

T = TypeVar("T")

# Statuts HTTP considérés transitoires : throttling, erreurs serveur, surcharge Anthropic.
_STATUTS_TRANSITOIRES = {408, 429, 500, 502, 503, 504, 529}
# Repli par nom de classe (agnostique SDK) pour les erreurs réseau sans status_code.
_NOMS_TRANSITOIRES = ("connection", "timeout", "overloaded", "ratelimit", "servererror")


def compter_questions(texte: str) -> tuple[int, int]:
    """(questions répondues, total annoncé) — d'après « ## Question X » et le tableau d'audit."""
    total = len(set(Q_AUDIT.findall(texte)))
    done = len(set(Q_COPIE.findall(texte)))
    return done, total


def identite_reponse(reponse: object) -> tuple[str | None, str | None]:
    """Champs déclarés par le SDK (Anthropic place le tier dans usage)."""

    def texte(objet: object, cle: str) -> str | None:
        valeur = getattr(objet, cle, None)
        return valeur.strip() if isinstance(valeur, str) and valeur.strip() else None

    return texte(reponse, "model"), texte(reponse, "service_tier") or texte(
        getattr(reponse, "usage", None), "service_tier"
    )


ParametresEffectifs = dict[str, str | None | list[dict[str, str | None]]]


def parametres_execution(
    provider: str,
    modele_demande: str,
    effort_envoye: str | None,
    reponses: list[tuple[str | None, str | None]],
) -> ParametresEffectifs:
    """Conserver les changements et les absences sur les continuations réussies."""

    def chronologie(valeurs: list[str | None]) -> str | None:
        if not any(valeurs):
            return None
        changements = [
            valeur or "non renseigné"
            for i, valeur in enumerate(valeurs)
            if i == 0 or valeurs[i - 1] != valeur
        ]
        return " → ".join(changements)

    parametres: ParametresEffectifs = {
        "provider": provider,
        "model": chronologie([modele or modele_demande for modele, _ in reponses])
        or modele_demande,
        "effort": effort_envoye,
        "service_tier": chronologie([tier for _, tier in reponses]),
    }
    if len(set(reponses)) > 1:
        # Une entrée par requête aboutie, même si deux requêtes voisines ont le même couple.
        parametres["continuations"] = [
            {"model": modele, "service_tier": tier} for modele, tier in reponses
        ]
    return parametres


def construire_meta(
    *,
    provider: str,
    model: str,
    speed: str,
    effort: str,
    max_tokens: int,
    parties: int,
    duree_s: float,
    usage: dict,
    cout_usd: float | None,
    stop_reason: str | None,
    texte: str,
    parametres_effectifs: ParametresEffectifs | None = None,
) -> dict:
    """Métadonnées techniques d'un run, au format commun aux deux familles de providers.

    `usage` attend les clés input/cache_creation/cache_read/output (0 si sans objet).
    """
    done, total = compter_questions(texte)
    mn, sec = divmod(int(duree_s), 60)
    return {
        "parametres_effectifs": parametres_effectifs
        or parametres_execution(provider, model, None, []),
        "modele": {
            "provider": provider,
            "model": model,
            "speed": speed,
            "effort": effort,
            "max_tokens": max_tokens,
        },
        "parties": parties,
        "duree_s": round(duree_s, 1),
        "duree_hms": f"{mn} min {sec:02d} s",
        "usage": {
            "input": usage.get("input", 0),
            "cache_creation": usage.get("cache_creation", 0),
            "cache_read": usage.get("cache_read", 0),
            "output": usage.get("output", 0),
        },
        "cout_usd": round(cout_usd, 4) if cout_usd is not None else None,
        "stop_reason": stop_reason,
        "questions": {
            "repondues": done,
            "total": total,
            "pourcentage": round(100 * done / total) if total else None,
        },
    }


def parser_sortie_structuree(texte: str, output_schema: dict | None, nom: str) -> dict | None:
    """JSON parsé d'une génération structurée, ou None (mode texte libre ou JSON invalide)."""
    if output_schema is None:
        return None
    try:
        return json.loads(texte)
    except json.JSONDecodeError as exc:
        print(f"[{nom}] sortie structurée non-JSON ({exc}) : data=None.", file=sys.stderr)
        return None


def journal_fin(
    nom: str,
    *,
    stop: str | None,
    parties: int,
    entree_txt: str,
    sortie: int,
    duree_s: float,
    cout_usd: float | None,
    tronque: bool,
    max_parties: int,
) -> None:
    """Journal stdout de fin de génération (stop, volumes, durée, coût)."""
    mn, sec = divmod(int(duree_s), 60)
    cout_txt = f"{cout_usd:.2f} $" if cout_usd is not None else "n/d"
    print(
        f"[{nom}] stop={stop} | {parties} partie(s) | entrée {entree_txt}, sortie {sortie} jetons"
    )
    print(f"[{nom}] durée {mn} min {sec:02d} s — coût ≈ {cout_txt}")
    if tronque:
        print(
            f"[{nom}] Attention : toujours tronqué après {parties} parties "
            f"(garde-fou _MAX_PARTIES={max_parties})."
        )


def est_transitoire(exc: Exception) -> bool:
    """Vrai si l'erreur mérite une relance : 429/5xx/529 ou coupure réseau/timeout."""
    # SDK : `status_code` ; urllib.error.HTTPError : `code`.
    statut = getattr(exc, "status_code", None) or getattr(exc, "code", None)
    if statut in _STATUTS_TRANSITOIRES:
        return True
    # URLError hors HTTPError = échec réseau (refus de connexion, DNS, timeout).
    if isinstance(exc, urllib.error.URLError) and not isinstance(exc, urllib.error.HTTPError):
        return True
    nom = type(exc).__name__.lower()
    return any(motif in nom for motif in _NOMS_TRANSITOIRES)


# Une partie rejouée a pu être facturée avant la coupure : le coût affiché en fin de run
# ne compte que la tentative réussie.
COUT_SOUS_ESTIME = " Coût affiché sous-estimé (jetons de la tentative coupée non comptés)."


def relancer_api(
    fn: Callable[[], T],
    *,
    tentatives: int = 3,
    base: float = 2.0,
    nom: str = "",
    avertissement: str = "",
) -> T:
    """Exécute `fn` en relançant les échecs transitoires (backoff exponentiel + jitter).

    À poser autour de l'ouverture d'un appel/flux — pas au milieu d'un flux entamé :
    une coupure en cours de flux relance la partie entière, ce qui reste correct
    (la boucle de continuation recoud à partir du texte effectivement reçu).
    `avertissement` est ajouté au message de chaque relance.
    """
    derniere: Exception | None = None
    for essai in range(1, tentatives + 1):
        try:
            return fn()
        except Exception as exc:
            if not est_transitoire(exc) or essai == tentatives:
                raise
            derniere = exc
            attente = base * (2 ** (essai - 1)) * (1 + random.random() * 0.25)
            print(
                f"[{nom or 'llm'}] erreur transitoire ({type(exc).__name__}), "
                f"relance {essai}/{tentatives - 1} dans {attente:.1f} s…{avertissement}",
                file=sys.stderr,
                flush=True,
            )
            time.sleep(attente)
    raise derniere  # pragma: no cover - inatteignable (raise dans la boucle)
