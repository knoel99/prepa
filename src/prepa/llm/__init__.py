"""Passerelle IA : abstraction du fournisseur Anthropic (Claude)."""

from __future__ import annotations

from .anthropic_provider import AnthropicProvider
from .base import Document, GenerationResult, Provider


def get_provider(name: str) -> Provider:
    """Fabrique un fournisseur Anthropic par variante : 'opus', 'opus-fast' ou 'fable'."""
    name = name.lower()
    if name in ("opus", "opus-fast", "fable", "anthropic", "claude"):
        return AnthropicProvider(variant=name)
    raise ValueError(f"Fournisseur inconnu : {name!r} (attendu : opus, opus-fast ou fable).")


__all__ = ["AnthropicProvider", "Document", "GenerationResult", "Provider", "get_provider"]
