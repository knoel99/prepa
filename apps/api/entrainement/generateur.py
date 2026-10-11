"""Produit le Markdown d'un sujet d'entraînement.

Sans `BELLECOPIE_GENERATEUR_SUJET=moteur` et `ANTHROPIC_API_KEY`, le texte est
un exemple hors-ligne : la page reste utilisable, aucun appel n'est facturé.
La clé Anthropic seule ne suffit pas, comme pour le rédacteur des discussions.

Si `OPENROUTER_API_KEY` est posée (et que le drapeau moteur n'est pas armé),
le sujet est rédigé par un modèle OpenRouter ``:free``. Pas de programme chargé.

Le process Django ne charge pas le `.env` du CLI. Si la variable n'est pas
dans l'environnement, elle est lue dans le `.env` de la racine du dépôt
(sans écraser une variable déjà posée, même vide).

Quand le moteur est demandé, l'appel est `generer_sujet_memoire` (le même
cœur que `bellecopie generer-sujet`). Le fournisseur HTTP par défaut est
`haiku` (`BELLECOPIE_GENERATEUR_SUJET_PROVIDER`) : une requête synchrone.
Le CLI reste sur opus. Les programmes et le sujet de référence doivent être
sur le disque ; sinon l'enregistrement est refusé.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from django.conf import settings

from .models import ETIQUETTE, MODE_HORS_LIGNE, MODE_MOTEUR, MODE_OPENROUTER

_DRAPEAU = "BELLECOPIE_GENERATEUR_SUJET"
_CLE = "ANTHROPIC_API_KEY"
_FOURNISSEUR = "BELLECOPIE_GENERATEUR_SUJET_PROVIDER"
_EFFORT = "BELLECOPIE_GENERATEUR_SUJET_EFFORT"
_JETONS = "BELLECOPIE_GENERATEUR_SUJET_MAX_TOKENS"


class GenerationImpossible(Exception):
    """La génération demandée n'a pas produit de sujet enregistrable."""

    def __init__(self, message: str, *, statut: int = 503) -> None:
        super().__init__(message)
        self.statut = statut


@dataclass(frozen=True)
class Demande:
    epreuve: str
    annee: int
    theme: str


@dataclass(frozen=True)
class Production:
    contenu: str
    copie: str
    notice: str
    mode: str
    meta: dict
    concours: str
    filiere: str
    matiere: str


def _cellule(valeur: str) -> str:
    return " ".join(valeur.replace("|", "∣").split())


@lru_cache(maxsize=1)
def _dotenv() -> dict[str, str | None]:
    try:
        from dotenv import dotenv_values
    except ImportError:
        return {}
    chemin = Path(settings.BASE_DIR).parent.parent / ".env"
    if not chemin.is_file():
        return {}
    return dict(dotenv_values(chemin))


def _reglage(nom: str) -> str:
    if nom in os.environ:
        return os.environ[nom].strip()
    brut = _dotenv().get(nom)
    return brut.strip() if isinstance(brut, str) else ""


def _spec(epreuve: str) -> dict:
    from bellecopie.generation.subject import EPREUVES

    if epreuve not in EPREUVES:
        raise GenerationImpossible("Cette épreuve n'est pas proposée.")
    return EPREUVES[epreuve]


def _exemple(demande: Demande, secrets: list[str]) -> Production:
    spec = _spec(demande.epreuve)
    theme = _cellule(demande.theme) or "laissé au choix du moteur"
    concours = spec["concours"]
    filiere = spec["filiere"]
    matiere = spec["matiere"]
    contenu = (
        f"# {ETIQUETTE}\n\n"
        "Ce document est un **sujet d'entraînement inédit**. "
        "Ce n'est pas une annale officielle du concours.\n\n"
        f"| | |\n| --- | --- |\n"
        f"| Concours | {concours} |\n"
        f"| Filière | {filiere} |\n"
        f"| Matière | {matiere} |\n"
        f"| Session de style | {demande.annee} |\n"
        f"| Thème demandé | {theme} |\n\n"
        "> Exemple hors-ligne. Le moteur `bellecopie generer-sujet` n'a pas été appelé.\n\n"
        "## Première partie\n\n"
        "1. Soit $A = \\begin{pmatrix} 1 & 1 \\\\ 0 & 1 \\end{pmatrix}$. "
        "Montrer que $A$ n'est pas diagonalisable.\n\n"
        "⋆ ⋆ ⋆\n"
    )
    copie = (
        "# Copie de référence — sujet d'entraînement inédit\n\n"
        "Cette copie commente un **sujet d'entraînement**, pas une annale officielle.\n\n"
        "1. Le polynôme caractéristique de $A$ est $(X-1)^2$. "
        "$A - I_2$ n'est pas la matrice nulle, donc $A$ n'est pas diagonalisable.\n"
    )
    notice = (
        "# Notice — sujet d'entraînement inédit\n\n"
        f"Thème demandé : {theme}.\n\n"
        "Question 1 : ouverture sur un bloc de Jordan. "
        "Exemple hors-ligne, pas un sujet de concours complet.\n"
    )
    return Production(
        contenu=contenu,
        copie=copie,
        notice=notice,
        mode=MODE_HORS_LIGNE,
        meta={
            "moteur": "bellecopie generer-sujet",
            "secrets_manquants": secrets,
            "epreuve": demande.epreuve,
        },
        concours=concours,
        filiere=filiere,
        matiere=matiere,
    )


def _max_tokens() -> int:
    brut = _reglage(_JETONS)
    if not brut:
        return 64_000
    try:
        valeur = int(brut)
    except ValueError:
        return 64_000
    return max(1024, min(valeur, 128_000))


def _appeler_moteur(demande: Demande) -> Production:
    from bellecopie.generation.subject import commande_pour_epreuve, generer_sujet_memoire

    spec = _spec(demande.epreuve)
    try:
        commande = commande_pour_epreuve(
            demande.epreuve,
            demande.annee,
            themes=[demande.theme] if demande.theme else None,
        )
    except ValueError as exc:
        raise GenerationImpossible("Cette épreuve n'est pas proposée.") from exc
    manquants = [
        chemin
        for chemin in (
            *commande.programmes,
            *commande.references,
            *commande.rapports_reference,
        )
        if not chemin.exists()
    ]
    if not commande.programmes or manquants:
        raise GenerationImpossible(
            "Le moteur est activé, mais les programmes ou les annales de référence "
            "manquent sur ce serveur. Le sujet n'a pas été enregistré."
        )
    provider = _reglage(_FOURNISSEUR) or "haiku"
    effort = _reglage(_EFFORT) or "high"
    try:
        produit = generer_sujet_memoire(
            commande,
            provider_name=provider,
            max_tokens=_max_tokens(),
            effort=effort,
            afficher=False,
        )
    except Exception as exc:
        raise GenerationImpossible("Le moteur n'a pas abouti. Réessayez.") from exc
    if not (produit.sujet or "").strip():
        raise GenerationImpossible("Le moteur n'a pas renvoyé de sujet.")
    meta_run = produit.meta if isinstance(produit.meta, dict) else {}
    return Production(
        contenu=produit.sujet or "",
        copie=produit.copie or "",
        notice=produit.notice or "",
        mode=MODE_MOTEUR,
        meta={
            "moteur": "bellecopie generer-sujet",
            "provider": produit.nom,
            "model": produit.model,
            "stop_reason": meta_run.get("stop_reason"),
            "epreuve": demande.epreuve,
        },
        concours=spec["concours"],
        filiere=spec["filiere"],
        matiere=spec["matiere"],
    )


def _appeler_openrouter(demande: Demande, compte: str) -> Production:
    """Sujet court via OpenRouter. N'ouvre pas le moteur ni le catalogue."""
    from ia_gratuite.client import IaGratuiteErreur
    from ia_gratuite.sujet import STYLES, rediger_sujet

    spec = STYLES.get(demande.epreuve)
    if spec is None:
        raise GenerationImpossible("Cette épreuve n'est pas proposée.")
    try:
        reponse, sujet, copie, notice = rediger_sujet(
            epreuve=demande.epreuve,
            annee=demande.annee,
            theme=demande.theme,
            compte=compte,
        )
    except IaGratuiteErreur as exc:
        raise GenerationImpossible(str(exc), statut=exc.statut) from exc
    if not sujet.strip():
        raise GenerationImpossible("Le modèle gratuit n'a pas renvoyé de sujet.")
    return Production(
        contenu=sujet,
        copie=copie,
        notice=notice,
        mode=MODE_OPENROUTER,
        meta={
            "moteur": "openrouter",
            "model": reponse.modele,
            "epreuve": demande.epreuve,
        },
        concours=spec["concours"],
        filiere=spec["filiere"],
        matiere=spec["matiere"],
    )


def produire(demande: Demande, *, compte: str = "") -> Production:
    """Sujet Markdown. Lève `GenerationImpossible` si le moteur demandé échoue.

    ``compte`` sert au quota journalier de la voie OpenRouter.
    """
    injecte = getattr(settings, "GENERATEUR_SUJET", None)
    if callable(injecte):
        produit = injecte(demande)
        if not isinstance(produit, Production) or not produit.contenu.strip():
            raise GenerationImpossible("Le moteur n'a pas renvoyé de sujet.")
        return produit
    if _reglage(_DRAPEAU).lower() == "moteur":
        if not _reglage(_CLE):
            return _exemple(demande, [_CLE])
        return _appeler_moteur(demande)
    if _reglage("OPENROUTER_API_KEY"):
        return _appeler_openrouter(demande, compte)
    secrets = [_DRAPEAU + "=moteur"]
    if not _reglage(_CLE):
        secrets.append(_CLE)
    return _exemple(demande, secrets)
