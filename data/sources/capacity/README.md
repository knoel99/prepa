# Jeux de problèmes — benchmark de capacité

Entrées de `bellecopie capacite` : des problèmes de maths **à réponse fermée**, corrigés de façon
**déterministe** (vérité-terrain comparée par `src/bellecopie/benchmark/grader.py`, sans juge-LLM).
C'est l'orientation « capacité du modèle » (façon *Humanity's Last Exam*), distincte de la
« qualité de génération de corrigés » mesurée par `bellecopie campagne` (juge-LLM).

## Format (JSONL)

Une ligne = un problème JSON. Les lignes vides ou commençant par `#` sont ignorées.

| champ       | obligatoire | description                                                        |
|-------------|:-----------:|--------------------------------------------------------------------|
| `id`        | ✅          | identifiant unique dans le jeu                                     |
| `type`      | ✅          | `numeric` \| `expr` \| `exact` \| `choix` (règle de correction)    |
| `enonce`    | ✅          | l'énoncé envoyé au modèle (nu, sans contexte)                     |
| `reponse`   | ✅          | la vérité-terrain                                                  |
| `tolerance` | —           | écart numérique **absolu** toléré (`numeric`, défaut `1e-6`)      |
| `points`    | —           | poids de la question (défaut `1`)                                 |
| `domaine`   | —           | étiquette libre (analyse, algèbre…)                              |
| `source`    | —           | provenance (mettre `exemple` pour les problèmes de démonstration) |

### Types de correction

- **`numeric`** — réponse ramenée à un flottant (sympy : fractions, `\frac`, `\sqrt`, `pi`…),
  juste si l'écart **absolu** à la vérité-terrain est ≤ `tolerance` (à régler selon l'échelle :
  `0.5` pour un entier, `1e-6` pour un réel).
- **`expr`** — équivalence **symbolique** (`simplify(pred − gold) == 0`) : `2x+1` ≡ `1+2x`.
- **`exact`** — égalité de chaînes **normalisées** (delimiteurs LaTeX, espaces, casse).
- **`choix`** — même lettre de QCM (A–E).

Le modèle est invité à conclure par `\boxed{...}` ; une réponse non balisée compte comme
**absente** (donc fausse) — on ne devine pas dans du texte libre.

## Précautions

- **Droits** : n'y mettez pas d'énoncés de concours sous droits. `echantillon.jsonl` ne
  contient que des problèmes neutres rédigés pour la démonstration (`source: "exemple"`).
- **Contamination** : pour mesurer une vraie capacité, privilégiez des énoncés inédits ou
  reformulés — les annales publiques peuvent figurer dans les données d'entraînement.

## Lancer

```bash
bellecopie capacite --jeu data/sources/capacity/echantillon.jsonl --plan          # plan, sans API
bellecopie capacite --jeu data/sources/capacity/echantillon.jsonl \
  --provider opus --provider fable --effort low                              # exécute (API)
bellecopie capacite --jeu data/sources/capacity/echantillon.jsonl --regrade       # re-corrige, 0 API
```

Sorties sous `data/generated/capacity/<jeu>/` : `RAPPORT_CAPACITE.md` (leaderboard +
exactitude par type + détail par question), `resultats.json`, et les copies brutes
rejouables sous `copies/<provider>_<effort>/`.
