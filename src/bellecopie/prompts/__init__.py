"""Prompts du projet, regroupés par usage.

- prompts.copy   : copie IA (corrigé si le rapport du jury est fourni) + consigne brute
  du niveau touriste ;
- prompts.subject : génération d'un sujet d'entraînement inédit ;
- prompts.tutor  : tuteur conversationnel (plan payant du SaaS).

Les symboles principaux sont ré-exportés ici pour un accès direct
(`from bellecopie import prompts; prompts.system_prompt(...)`).
"""

from __future__ import annotations

from .copy import BRUT_PROMPT, system_prompt, user_instructions
from .subject import subject_system_prompt, subject_user_instructions
from .tutor import tutor_system_prompt

__all__ = [
    "BRUT_PROMPT",
    "system_prompt",
    "user_instructions",
    "subject_system_prompt",
    "subject_user_instructions",
    "tutor_system_prompt",
]
