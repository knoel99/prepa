"""Package benchmark : harnais de mesure des modèles sur la génération de corrigés.

S'appuie sur generation. Compose les entrées selon l'échelle de connaissance (niveaux),
génère, puis mesure (comparaison anonymisée, évaluation /20, campagne, figures).

- niveaux : échelle touriste..jury + corriger_niveau() ;
- comparer : juge anonymisé A/B ;
- evaluer  : note /20 d'une copie sur le barème ;
- campagne : matrice modèle × niveau × effort + rapport ;
- graphiques : figures de campagne.
"""

from __future__ import annotations

from .niveaux import NIVEAUX, composer, corriger_niveau

__all__ = ["NIVEAUX", "composer", "corriger_niveau"]
