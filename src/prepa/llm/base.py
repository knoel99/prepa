"""Contrat commun aux fournisseurs d'IA."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class GenerationResult:
    """Sortie d'une génération : le texte brut + les métadonnées techniques du run.

    `data` porte le JSON déjà parsé quand la génération a été lancée avec un
    `output_schema` (sortie structurée) ; il vaut None en mode texte libre.
    """

    text: str
    meta: dict
    data: dict | None = None


@dataclass(frozen=True)
class Document:
    """Un document (PDF ou texte) à envoyer au modèle, balisé par une source lisible.

    cache_after marque un point de césure du cache de prompt juste après ce
    document : on le pose sur le dernier programme officiel (stable d'un sujet à
    l'autre), pour ne pas repayer les programmes à chaque copie de la filière.
    Un .pdf part en bloc document (compte dans le plafond de 100 pages) ; tout
    autre format (.md/.txt) part en bloc texte, hors plafond et bien moins cher.
    """

    label: str
    source: str
    path: Path
    cache_after: bool = False


# Constantes partagées pour la boucle de continuation sur troncature (max_tokens / length).
# Évite la duplication entre providers Anthropic et OpenAI-compatible.
_MAX_PARTIES = 6
_RELANCE = (
    "Continue ta réponse exactement là où elle s'est arrêtée — au milieu d'une phrase ou "
    "d'une formule si besoin — sans répéter ni reformuler ce qui précède, jusqu'à la fin "
    "de toutes les balises demandées."
)


class Provider(Protocol):
    """Un fournisseur sait générer une copie à partir de documents + consignes."""

    name: str
    model: str

    def generate(
        self,
        system: str,
        instructions: str,
        documents: list[Document],
        max_tokens: int = 64000,
        effort: str = "high",
        output_schema: dict | None = None,
    ) -> GenerationResult:
        """Renvoie le texte brut (et, si output_schema, le JSON parsé) + les métadonnées."""
        ...
