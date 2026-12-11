# Bac général Terminale — NSI (spécialité) — jour 2 2021 · Revue

## Périmètre

Les deux versions ont été rédigées à partir de la lecture intégrale de `sujet.txt`, annexe comprise. La relecture interne s’appuie sur cet énoncé et sur les pages correspondantes du `sujet.pdf` local, référence 21-NSIJ2ME2. Elle couvre les 22 questions numérotées des cinq exercices, soit 35 réponses en comptant séparément les sous-questions.

## Limites de l’extraction et traitement

| Repère | Élément perdu dans le texte | Traitement dans les corrigés |
|---|---|---|
| Exercice 1, p. 2 | Le schéma conserve les attributs mais perd le tracé des flèches et le soulignement des clés primaires. | Le texte précise le lien de `Emprunts.idEleve` vers `Eleves.idEleve`. Le PDF confirme les clés et la référence de `Emprunts.isbn` vers `Livres.isbn`. |
| Exercice 2, Q2.b, p. 4 et annexe p. 13 | Les libellés de la frise sont présents, avec des graduations détachées de leurs segments. | Le PDF confirme les segments donnés pour C₁ et C₂. Les autres états sont calculés à partir des temps d’exécution, des durées de blocage et de l’ordre de la file. La réponse indique les bornes à reporter sous forme de tableau. |
| Exercice 3, Q1 et Q2, p. 6 | Les clés restent disposées par niveau. Les traits reliant les nœuds ont disparu. | La taille se déduit du décompte et la hauteur du nombre de niveaux. La position des nœuds et l’ordre des clés permettent de retrouver les branches, vérifiées dans le PDF. |
| Exercice 3, Q6, p. 8 | L’exposant de la capacité maximale et la notation du seuil sont tronqués. | Le PDF restitue $2^h-1$ et $t_{\min}$. Le seuil est justifié en comparant la capacité à la hauteur immédiatement inférieure. |
| Exercice 4, Q3.b, p. 9 | La lettre qui désigne la longueur de la liste manque. | Le PDF confirme la notation $n$. La réponse compte les appels après l’appel initial, pour la liste non vide décrite dans la question. |
| Exercice 5, p. 11 et 12 | L’encadrement de la sous-séquence et des symboles de la récurrence sont perdus. | Les valeurs de la sous-séquence sont données en toutes lettres. Le PDF confirme les bornes d’indices 2 et 5, les notations $i$ et $S(i)$, et l’indentation du `return` dans `pgsp2`. |

## Points vérifiés

- **Exercice 1.** La mise à jour vise l’emprunt `640`. La requête de Q7 filtre par le titre demandé et couvre les éditions portant ce titre. `DISTINCT` s’applique au couple de champs affichés, comme en Q6.
- **Exercice 2.** La simulation compte les durées de blocage à partir des demandes d’écriture, ce qui fait se chevaucher les deux blocages. C₃ revient donc dans la file à 220 ms, avant C₁ à 240 ms. Le repère fourni pour C₂ concorde avec une exécution continue de 40 à 190 ms. La somme des segments « élu » restitue les quatre temps d’exécution donnés.
- **Exercice 3.** Les deux arbres proposés respectent l’ordre des clés. Le test de Q6 compare la taille au seuil inclusif qui rend nécessaire la hauteur observée.
- **Exercice 4.** L’échange d’indice 2 avec lui-même explique les deux affichages identiques. La boucle conserve l’affichage de l’appel terminal.
- **Exercice 5.** Les 55 comparaisons comptent les tests `s > somme_max`. Le coût cubique concerne le calcul exhaustif avec la somme recalculée pour chaque intervalle. Le maximum de la récurrence vaut 18, atteint à l’indice 5 par une sous-séquence qui commence à l’indice 2.
