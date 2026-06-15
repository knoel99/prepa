"""Passerelle IA : fournisseurs Anthropic (Claude) et compatibles OpenAI.

- variantes Claude : opus, opus-fast, fable, sonnet, haiku (`AnthropicProvider`) ;
- variantes compatibles OpenAI : openai, gemini, mistral, deepseek, zai, nvidia, kimi
  (`OpenAICompatibleProvider`, cf. openai_compat.py).
"""

from __future__ import annotations

from .anthropic_provider import AnthropicProvider
from .base import Document, GenerationResult, Provider
from .openai_compat import OpenAICompatibleProvider, resoudre, variantes_cli

# Variantes Claude servies par AnthropicProvider.
_ANTHROPIC = {"opus", "opus-fast", "fable", "sonnet", "haiku", "anthropic", "claude"}


def get_provider(name: str) -> Provider:
    """Fabrique le fournisseur correspondant à `name`.

    Claude : opus, opus-fast, fable, sonnet, haiku. Compatibles OpenAI : openai,
    gemini, mistral, deepseek, zai, nvidia, kimi (et leurs alias, cf. openai_compat).
    """
    name = name.lower()
    if name in _ANTHROPIC:
        return AnthropicProvider(variant=name)
    if resoudre(name) is not None:
        return OpenAICompatibleProvider(name)
    raise ValueError(
        f"Fournisseur inconnu : {name!r} (Claude : opus, opus-fast, fable, sonnet, "
        f"haiku ; compatibles OpenAI : {', '.join(variantes_cli())})."
    )


# Choix exposés en CLI : variantes Claude génératives + variantes compatibles OpenAI.
PROVIDERS_CLI = ["opus", "opus-fast", "fable", "sonnet", "haiku", *variantes_cli()]


__all__ = [
    "AnthropicProvider",
    "OpenAICompatibleProvider",
    "Document",
    "GenerationResult",
    "Provider",
    "get_provider",
    "PROVIDERS_CLI",
]
