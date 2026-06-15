"""Prompts du projet, regroupés par usage.

- prompts.copie : copie IA (corrigé si le rapport du jury est fourni) + consigne brute
  du niveau touriste ;
- prompts.sujet : génération d'un sujet d'entraînement inédit ;
- prompts.tuteur : tuteur conversationnel (plan payant du SaaS).

Les symboles principaux sont ré-exportés ici pour un accès direct
(`from prepa import prompts; prompts.system_prompt(...)`).
"""

from __future__ import annotations

from .copie import BRUT_PROMPT, system_prompt, user_instructions
from .sujet import subject_system_prompt, subject_user_instructions
from .tuteur import tuteur_system_prompt

__all__ = [
    "BRUT_PROMPT",
    "system_prompt",
    "user_instructions",
    "subject_system_prompt",
    "subject_user_instructions",
    "tuteur_system_prompt",
]
