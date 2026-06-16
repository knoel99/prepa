# Comparaison des runs — X-ENS Maths A MP 2022

Données par run dans les `*.meta.json` jumeaux et dans `runs.jsonl` (bloc `raisonnement`).

## Synthèse

| run | effort | sortie (tok) | texte visible (tok) | thinking (tok) | % thinking | corrigé | questions | coût | durée |
|---|---|---|---|---|---|---|---|---|---|
| fable | **high** | 69 571 | 38 497 | 31 074 | **44,7 %** | 68 Ko | 33/33 | 5,20 $ | 11 min 28 s |
| opus  | **xhigh** | 96 012 | 34 957 | 61 055 | **63,6 %** | 55 Ko | 33/33 | 3,08 $* | 14 min 52 s |
| opus  | max | 128 000 (plafond) | ~27 233 | ~100 767 | **~78,7 %** | 42 Ko **tronqué** | ~14/33 | ~5–9 $ | 19 min 57 s |

\* coût Opus = estimation du script ; pour Fable le script tombe juste (5,20 $ = réel). Le run `opus max` a coûté plus que l'estimation du script (~5–9 $ réel vs 3,88 $ estimé).

## ⚠️ Mise en garde : ce n'est PAS à effort égal

Fable a tourné en **`high`**, Opus en **`xhigh`** — un cran au-dessus. Une partie de l'écart
de raisonnement (45 % vs 64 %) vient donc du **réglage**, pas seulement du modèle. Pour un
face-à-face propre il faut aligner l'effort (les deux en `high`, ou les deux en `xhigh`).

## Enseignements

1. **Le % de raisonnement monte avec l'effort** : 45 % (high) → 64 % (xhigh) → ~79 % (max).
2. **La troncature de `opus max` s'explique** : le thinking (~101k) a mangé le budget de
   sortie de 128k, ne laissant que ~27k pour le texte → corrigé coupé à Q14/33. `xhigh`
   ramène le thinking à 61k et libère assez de budget pour les 33 questions.
3. **Sur ce sujet, `xhigh` est le bon réglage Opus** ; `max` ne pense pas utilement plus,
   il dépasse juste le plafond et tronque.
4. **Estimation** : l'API ne sépare pas thinking/texte dans `usage`. On calcule
   `thinking ≈ output − count_tokens(analyse+corrige)` avec le tokenizer du modèle ;
   biais ~1-2 pts. La ligne `opus max` est doublement estimée (corrigé écrasé par xhigh).

## Méthode pour un corrigé long sans troncature

Voir la note de session : continuation sur `stop_reason == "max_tokens"` (sortie en
plusieurs parties recousues), ou découpage du corrigé par lots de questions.
