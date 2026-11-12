# Sous-agents du projet

Chaque fiche de ce dossier décrit un rôle récurrent du plan d'extension des banques
(`docs/PLAN-BANQUES.md`). Elle sert à **n'importe quel agent** (Claude Code, agents cloud Cursor,
Codex, Grok, Gemini…) : un en-tête neutre, puis des consignes en Markdown ordinaire.

Ces fiches sont la **seule source**. Les fichiers de `.claude/agents/` en sont générés pour
Claude Code par `python3 scripts/generer_agents.py`, et `pytest` (`tests/test_agents.py`) échoue
s'ils sont périmés. Modifier une fiche ici, puis relancer le script.

## Les fiches

| Fiche | Palier | Effort | Outils | Rôle |
|---|---|---|---|---|
| `collecteur-banque` | medium | high | lecture, shell, web | relever les sujets et rapports d'une banque pour une session |
| `classeur-pdf` | small | low | lecture, shell | classer en lot des PDF déjà listés |
| `verificateur-sources` | small | low | lecture, shell | contrôler que les URL déclarées répondent et pointent vers le bon document |
| `decoupeur-rapport` | medium | medium | lecture, shell | repérer les pages de chaque épreuve dans un rapport commun ou un PDF ECRICOME |
| `chercheur-programmes` | medium | medium | lecture, shell, web | trouver et déposer les programmes officiels manquants |
| `relecteur-corrige` | large | high | lecture, shell | relire une copie ou un corrigé contre sujet, rapport et programme |

## En-tête

```yaml
---
nom: collecteur-banque        # = nom du fichier
description: …                # quand utiliser ce rôle (une phrase ou deux)
outils: lecture, shell, web   # capacités abstraites, cf. ci-dessous
palier: medium                # small | medium | large
effort: high                  # low | medium | high | xhigh | max
---
```

**Outils.** `lecture` : lire et chercher dans le dépôt. `shell` : lancer des commandes (curl,
pypdf, tests). `web` : rechercher sur le web et récupérer une page. Aucune fiche ne demande le
droit d'éditer le code : les rôles rendent des tableaux et des propositions, que l'agent
principal relit avant de committer (seul `chercheur-programmes` dépose des PDF sous
`data/sources/programmes/`).

**Palier.** Même convention que le moteur (`llm/openai_compat.VARIANTES`) : `small` pour les
tâches mécaniques en volume, `medium` pour la recherche qui demande du jugement, `large` pour la
relecture où une erreur coûte cher. Correspondances indicatives, au 2026-11 :

| Fournisseur | small | medium | large |
|---|---|---|---|
| Claude (Anthropic) | haiku | sonnet | opus |
| OpenAI | gpt-5.4-nano | gpt-5.4-mini | gpt-5.5 |
| Gemini | gemini-3.1-flash-lite | gemini-3.5-flash | gemini-3.1-pro-preview |
| Mistral | mistral-small | mistral-medium | magistral-medium |
| DeepSeek | deepseek-v4-flash | deepseek-v4-pro (high) | deepseek-v4-pro (max) |
| Z.ai | glm-5-turbo | glm-5.1 | glm-5.2 |
| Kimi | kimi-k2.5 | kimi-k2.6 | kimi-k2.7-code |
| Autres (Grok…) | modèle rapide | modèle standard | modèle de raisonnement le plus capable |

Les noms exacts évoluent : ceux d'OpenAI à Kimi suivent le registre du moteur. Si votre outil
choisit le modèle lui-même (Cursor, par exemple), prenez au moins le palier indiqué.

**Effort.** Niveau de réflexion demandé. Il correspond à `effort` chez Claude et à
`reasoning_effort` chez OpenAI et Gemini, ramené au plafond du modèle. Un outil qui ne le règle
pas l'ignore.

## Utilisation selon l'outil

- **Claude Code** : les fichiers générés de `.claude/agents/` sont chargés automatiquement comme
  sous-agents.
- **Autres agents** : demandez à l'agent d'appliquer la fiche (« applique `agents/collecteur-banque.md`
  à Mines-Ponts 2025 »). S'il sait lancer des sous-tâches en parallèle, donnez-lui une fiche par
  sous-tâche ; sinon, il les applique l'une après l'autre. La doctrine du projet est dans
  `CLAUDE.md`, que `AGENTS.md` à la racine signale aux outils qui lisent ce fichier.
