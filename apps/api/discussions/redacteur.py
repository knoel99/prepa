"""Rédaction écrite d'un bloc (issue #87).

La personne demande par écrit. `rediger` renvoie le texte proposé pour
les blocs. Ce n'est pas l'agent oral, et le texte n'est pas une mention
publique : l'appelant le range dans le chat, pas sur la copie.

Sans fournisseur, la proposition est la demande (hors-ligne, zéro réseau).
`settings.REDACTEUR_IA`, appelable `(*, demande, origine) -> str`, remplace
cet appel — les tests en posent un. `BELLECOPIE_REDACTEUR_IA=anthropic`
avec `ANTHROPIC_API_KEY` appelle Claude ; la clé seule ne suffit pas.
"""

from __future__ import annotations

import os

from django.conf import settings

# Réponse courte : un ou plusieurs blocs, pas une copie entière.
_MAX_JETONS = 4096
_MODELE_DEFAUT = "claude-haiku-4-5"


class RedactionImpossible(Exception):
    """La rédaction écrite n'a pas produit de texte utilisable."""


def _proposition(*, demande: str, origine: str) -> str:
    """Proposition hors-ligne : le texte demandé, pas une copie de l'origine.

    L'origine est le contexte d'un fournisseur. Ici elle n'est pas recopiée :
    la copie source ne change pas, et le brouillon du chat est la demande.
    """
    _ = origine
    return demande.strip()


def _fournisseur_anthropic():
    mode = os.environ.get("BELLECOPIE_REDACTEUR_IA", "").strip().lower()
    cle = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if mode != "anthropic" or not cle:
        return None

    def appeler(*, demande: str, origine: str) -> str:
        return _anthropic(cle, demande=demande, origine=origine)

    return appeler


def _anthropic(cle: str, *, demande: str, origine: str) -> str:
    import anthropic

    client = anthropic.Anthropic(api_key=cle, timeout=25.0)
    modele = os.environ.get("BELLECOPIE_REDACTEUR_MODELE", "").strip() or _MODELE_DEFAUT
    contexte = ""
    if origine.strip():
        contexte = f"<bloc>\n{origine.strip()}\n</bloc>\n\n"
    try:
        message = client.messages.create(
            model=modele,
            max_tokens=_MAX_JETONS,
            system=(
                "Tu rédiges le texte d'un ou plusieurs blocs d'une copie de concours, "
                "à la place de la personne. Tu réponds uniquement par ce texte, "
                "en Markdown, formules en LaTeX. Pas de préambule, pas de commentaire, "
                "pas de mention d'IA."
            ),
            messages=[
                {"role": "user", "content": f"{contexte}Demande :\n{demande.strip()}"},
            ],
        )
    except (anthropic.APIError, anthropic.APIConnectionError) as exc:
        raise RedactionImpossible("La rédaction n'a pas abouti. Réessayez.") from exc
    morceaux = [bloc.text for bloc in message.content if getattr(bloc, "type", None) == "text"]
    return "\n".join(morceaux)


def rediger(*, demande: str, origine: str) -> str:
    """Texte proposé pour les blocs. Lève `RedactionImpossible` si rien d'utilisable."""
    fournisseur = getattr(settings, "REDACTEUR_IA", None)
    if not callable(fournisseur):
        fournisseur = _fournisseur_anthropic()
    if fournisseur is None:
        produit = _proposition(demande=demande, origine=origine)
    else:
        try:
            produit = fournisseur(demande=demande, origine=origine)
        except RedactionImpossible:
            raise
        except Exception as exc:
            raise RedactionImpossible("La rédaction n'a pas abouti. Réessayez.") from exc
    if not isinstance(produit, str) or not produit.strip():
        raise RedactionImpossible("La rédaction n'a pas abouti. Réessayez.")
    return produit.strip()
