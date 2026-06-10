"""Contrat commun aux fournisseurs d'IA."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class GenerationResult:
    """Sortie d'une génération : le texte brut + les métadonnées techniques du run."""

    text: str
    meta: dict


@dataclass(frozen=True)
class Document:
    """Un PDF à envoyer au modèle, balisé par une source lisible.

    cache_after marque un point de césure du cache de prompt juste après ce
    document : on le pose sur le dernier programme officiel (stable d'un sujet à
    l'autre), pour ne pas repayer les programmes à chaque corrigé de la filière.
    """

    label: str
    source: str
    path: Path
    cache_after: bool = False

    def read_bytes(self) -> bytes:
        return self.path.read_bytes()


class Provider(Protocol):
    """Un fournisseur sait générer un corrigé à partir de PDF + consignes."""

    name: str
    model: str

    def generate(
        self,
        system: str,
        instructions: str,
        documents: list[Document],
        max_tokens: int = 64000,
        effort: str = "high",
    ) -> GenerationResult:
        """Renvoie le texte brut (balises <analyse_du_rapport>/<corrige>) et les métadonnées."""
        ...
