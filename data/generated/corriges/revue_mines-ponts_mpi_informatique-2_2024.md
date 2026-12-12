# Revue — Mines-Ponts MPI — Informatique 2 2024

Les 36 questions sont traitées dans les deux versions. Le texte fourni contient les lignes utiles de l’algorithme de Heap et les règles de déduction naturelle. Aucune réponse ne dépend d’une figure manquante ; le schéma mémoire de Q1 est à construire, et non à relever sur une figure. Aucun rapport de jury ni aucune copie IA antérieure distincte n’ont été fournis.

| Questions | Point de vigilance et traitement |
|---|---|
| Q1–Q4 | Distinction entre blocs de données, placement statique éventuel d’une constante et pile des appels. La suite de tous les naturels suppose l’abstraction usuelle des limites de `int`. |
| Q6, Q17 | On distingue une suite mathématique d’un générateur OCaml. La réduction de Q17 porte sur un filtre total, même avec un prédicat total ; elle peut se formuler par simulation pas à pas sans compteur machine illimité. |
| Q12, Q14 | La convention pour zéro colonne est explicitée. Le produit énumère exactement une fois chaque couple de **positions**, ce qui n’exclut pas la répétition des valeurs. |
| Q18–Q22 | La plage extraite sous la forme « 262 » se lit $2^{62}$, en cohérence avec les 62 bits et la convention $\varrho(0)=63$. Les propriétés statistiques du hachage sont celles supposées par l’énoncé. |
| Q19 | `Hashtbl.add` puis `Hashtbl.length` compte les occurrences, pas les clés distinctes. Les coûts du code imprimé et de la variante ensembliste sont distingués. Le décalage entier de la ligne 33 peut aussi déborder avant conversion. |
| Q20–Q23 | La moyenne harmonique est définie pour un tableau non vide de valeurs strictement positives. Les classes HyperLogLog vides gardent le registre initial 0. L’indexation $n\le t$ est inclusive dans les ensembles du sujet, tandis que `iter` prend un **nombre** de termes ; la mise à jour donnée est celle d’une insertion. `Int.max_int` est un budget très grand mais fini. |
| Q29 | Le dernier exposant de registre est répété dans l’extraction. La reconstitution est valide pour les $k$ registres attendus comme pour une répétition littérale, dès lors que Bob reproduit le masque utilisé par Alice. |
| Q32–Q36 | Les preuves de Heap portent sur $k\ge1$ et sur des permutations de positions. À taille nulle, le pseudo-code n’affiche rien alors qu’il existe une permutation vide ; les deux conventions de sortie sont précisées en Q36. |

Les compteurs ci-dessous portent sur le corrigé produit, non sur les particularités de l’énoncé signalées dans le tableau.

```text
erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0
```
