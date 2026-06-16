"""Package benchmark : harnais de mesure des modèles sur la génération de copies.

S'appuie sur generation. Compose les entrées selon l'échelle de connaissance (levels),
génère, puis mesure (comparaison anonymisée, évaluation /20, campagne, figures).

- levels   : échelle touriste..jury + produce_copy_at_level() ;
- compare  : juge anonymisé A/B ;
- grade    : note /20 d'une copie sur le barème ;
- campaign : matrice modèle × niveau × effort + rapport ;
- charts   : figures de campagne.
"""

from __future__ import annotations

from .levels import LEVELS, composer, produce_copy_at_level

__all__ = ["LEVELS", "composer", "produce_copy_at_level"]
