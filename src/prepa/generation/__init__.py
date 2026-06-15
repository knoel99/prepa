"""Package generation : moteur de production (corrigés ET sujets).

Même métier — produire du texte via le LLM à partir de documents composés, avec le
programme du bon millésime. Le harnais de benchmark décide *quoi* injecter ; ici on
décide seulement *comment produire*.

- copie : Epreuve + produire_copie() (copie IA ; corrigé si le rapport du jury est injecté,
  ou mode brut touriste) ;
- sujet : Commande + generer_sujet() (sujet d'entraînement inédit type X).
"""

from __future__ import annotations

from .copie import CopieIA, Epreuve, generer_copie, produire_copie
from .sujet import Commande, generer_sujet

__all__ = [
    "Epreuve",
    "CopieIA",
    "produire_copie",
    "generer_copie",
    "Commande",
    "generer_sujet",
]
