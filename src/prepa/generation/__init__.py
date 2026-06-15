"""Package generation : moteur de production (corrigés ET sujets).

Même métier — produire du texte via le LLM à partir de documents composés, avec le
programme du bon millésime. Le harnais de benchmark décide *quoi* injecter ; ici on
décide seulement *comment produire*.

- corrige : Epreuve + corriger() (corrigé ancré sur le rapport, ou mode brut touriste) ;
- sujet   : Commande + generer_sujet() (sujet d'entraînement inédit type X).
"""

from __future__ import annotations

from .corrige import CorrigeGenere, Epreuve, corriger, generer_corrige
from .sujet import Commande, generer_sujet

__all__ = [
    "Epreuve",
    "CorrigeGenere",
    "corriger",
    "generer_corrige",
    "Commande",
    "generer_sujet",
]
