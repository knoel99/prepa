"""Passerelle IA : abstraction du fournisseur Anthropic (Claude)."""

from __future__ import annotations

from .anthropic_provider import AnthropicProvider
from .base import Document, GenerationResult, Provider


def get_provider(name: str) -> Provider:
    """Fabrique un fournisseur Anthropic par variante.

    Variantes : 'opus', 'opus-fast', 'fable' (génération de corrigés/catalogue),
    'sonnet' (génération personnalisée à la demande), 'haiku' (tuteur conversationnel).
    """
    name = name.lower()
    if name in ("opus", "opus-fast", "fable", "sonnet", "haiku", "anthropic", "claude"):
        return AnthropicProvider(variant=name)
    raise ValueError(
        f"Fournisseur inconnu : {name!r} "
        f"(attendu : opus, opus-fast, fable, sonnet ou haiku)."
    )


__all__ = ["AnthropicProvider", "Document", "GenerationResult", "Provider", "get_provider"]
