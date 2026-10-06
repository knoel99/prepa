"""Package generation : moteur de production (corrigés ET sujets).

Même métier — produire du texte via le LLM à partir de documents composés, avec le
programme du bon millésime. Le harnais de benchmark décide *quoi* injecter ; ici on
décide seulement *comment produire*.

- copy : ExamContext + produce_copy() (copie IA ; corrigé si le rapport du jury est injecté,
  ou mode brut touriste) ;
- subject : SubjectRequest + generate_subject() (sujet d'entraînement inédit type X).
  generer_sujet_memoire() est le même appel sans écriture disque.
"""

from __future__ import annotations

from .copy import ExamContext, GeneratedCopy, documents_programmes, generate_copy, produce_copy
from .subject import SubjectRequest, commande_pour_epreuve, generate_subject, generer_sujet_memoire

__all__ = [
    "ExamContext",
    "GeneratedCopy",
    "documents_programmes",
    "produce_copy",
    "generate_copy",
    "SubjectRequest",
    "commande_pour_epreuve",
    "generate_subject",
    "generer_sujet_memoire",
]
