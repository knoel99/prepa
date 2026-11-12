# AGENTS.md

Consignes pour les agents de code (Cursor, Codex, Grok, Gemini, Claude Code…).

- **Doctrine, architecture et commandes** : lire `CLAUDE.md`. Ses règles valent pour tous les
  agents, pas seulement Claude. Le front a ses propres consignes : `apps/web/AGENTS.md`.
- **Langue** : le code, les commentaires, les commits et la documentation sont en français.
- **Rôles récurrents** (collecte des banques, vérification des URL, programmes, relecture des
  corrigés) : fiches neutres dans `agents/`, avec le palier de modèle et l'effort conseillés
  (`agents/README.md`).
- **Qualité** : `make ci`, ou au minimum `make lint`, `.venv/bin/pytest` et `make test-api`,
  avant toute PR. Installation : `make setup`.
- **Interdits sans demande explicite** : générer des copies par l'API d'un modèle, pousser vers
  R2, réhéberger des documents de banque, renommer un identifiant technique (`bellecopie`,
  `BELLECOPIE_*`, schémas, clés R2, cookies).
