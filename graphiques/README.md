# Graphiques récapitulatifs

Générés par `scripts/graphiques.py` à partir des fichiers de la campagne — **rien n'est codé
en dur**. Ajoutez une génération (`corriges/corrige_*.meta.json`) ou une comparaison
(`comparaisons/comparaison_*.json`), relancez, les figures se mettent à jour toutes seules.

```bash
python scripts/graphiques.py            # (re)génère toutes les figures ici
python scripts/graphiques.py --list     # tableau texte des runs détectés
python scripts/graphiques.py --no-api    # sans count_tokens (cache / campagne.json)
```

## Figures

| Fichier | Contenu |
|---|---|
| `01_score_vs_cout.png` | Qualité /10 vs coût $ — le front « qualité par dollar » (opus en haut à gauche). |
| `02_score_vs_temps.png` | Qualité vs durée (min). |
| `03_score_vs_thinking.png` | Qualité vs part de raisonnement (% des tokens de sortie). |
| `04_dimensions_empilees.png` | **Les 6 notes empilées** par config — montre *où* la qualité se gagne/perd (la bande Fidélité s'effondre sans rapport). |
| `05_cout_vs_temps_bulles.png` | *Suggestion :* coût vs temps, taille ∝ tokens de sortie, couleur = qualité. |
| `06_tokens_selon_effort.png` | *Suggestion :* croissance des tokens de sortie et du thinking % selon l'effort. |
| `07_radar_ablation.png` | *Suggestion :* radar des 6 dimensions, avec vs sans rapport — l'ablation creuse la seule Fidélité. |

## Conventions

- **Couleur** = modèle (bleu opus, rouge fable) ; **marqueur** rond = avec rapport, **croix** = sans rapport.
- **Qualité globale** = moyenne des 6 dimensions /10, chaque dimension = moyenne des `note_A/note_B`
  sur toutes les comparaisons où la config apparaît (juges opus + fable confondus).
- **thinking %** = `(tokens_sortie − tokens_texte_visible) / tokens_sortie`, le texte visible étant
  recompté avec le tokenizer du modèle. Mémorisé dans `.thinking_cache.json` (hors-ligne ensuite).

## Ajouter une nouvelle figure

Écrire `fig_xxx(runs, chemin)` dans `scripts/graphiques.py` (un `run` expose `.score`, `.cout`,
`.duree_s`, `.output`, `.thinking_pct`, `.notes`, `.modele`, `.effort`, `.sans_rapport`…) puis
l'ajouter au dict `CHARTS`. Retourner `False` désactive proprement la figure si les données manquent.
