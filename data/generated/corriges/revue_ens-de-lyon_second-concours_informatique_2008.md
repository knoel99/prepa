# ENS de Lyon Second concours — Informatique 2008 · Revue

## Source et lisibilité

Le fichier `sujet.txt` a été lu en entier. Il contient uniquement cinq caractères de saut de page. La rédaction s’appuie sur la lecture intégrale du scan `sujet.pdf` du même dossier, de la couverture à la page numérotée 4. Les deux tableaux numériques et les deux algorithmes sont lisibles dans le PDF. Leurs données ont été relevées directement sur les pages.

| Élément du sujet | Données contrôlées sur le scan |
| --- | --- |
| Q1.2, page 1 | Temps $(2,3,5)$ en $A_1$, temps $(6,2,2)$ en $A_2$ et coût de transfert de 2 dans chaque sens |
| Algorithme 1, page 3 | Parcours dans l’ordre des éléments triés par poids décroissant et ajout sous condition d’indépendance |
| Q3.2, page 3 | Dates limites $(4,2,4,3,1,4,6)$ et pénalités $(7,6,5,4,3,2,1)$ |
| Algorithme 2, page 4 | Parcours par pénalités croissantes, insertion par date limite dans $A$ et ajout des tâches refusées à la fin de $B$ |

## Points relevés dans l’énoncé

- **Q3.5 — Erreur majeure de sens de tri.** L’algorithme 2 indique explicitement « croissants ». L’exécution littérale de Q3.2 donne une pénalité de 13. L’ordre $(2,4,1,3,7,5,6)$ atteint le minimum de 5. Les deux corrigés donnent la trace littérale, établissent ce contre-exemple et démontrent l’optimalité avec le tri par pénalités décroissantes. Pour fixer la trace, une tâche est insérée après les tâches de même date limite déjà présentes.
- **Q3.3 — Domaine des dates limites.** Le test (b) tel qu’écrit utilise les instants entiers de $1$ à $n$. La preuve énonce la convention de dates limites entières strictement positives. Pour des dates quelconques, les corrigés donnent aussi le test avec dates effectives entières ramenées entre $0$ et $n$, en incluant l’instant $0$.
- **Q2.3 — Axiome implicite.** Une famille vide vérifierait par vacuité les deux axiomes imprimés, alors que le glouton doit partir d’un indépendant vide. Les corrigés appliquent la convention usuelle selon laquelle l’ensemble vide appartient à la famille des indépendants.
- **Introduction — Décompte des parties.** L’introduction annonce trois parties. Le livret en comporte quatre, pour un total de seize questions. Les deux versions suivent le découpage en parties et la numérotation des questions du sujet.

## Vérifications

Les huit chemins de Q1.2 et les sept itérations de Q3.2 ont été recalculés puis comparés aux tableaux des deux corrigés. L’énumération des 5 040 ordres possibles confirme la pénalité minimale de 5 sur l’exemple.

Des vérifications sur de petites instances ont également confronté la programmation dynamique à l’énumération des chemins, le critère de dates effectives à l’existence d’un ordre admissible, et le calcul des dates au plus tôt à l’énumération des chemins de dépendances.

Le contrôle local a vérifié les en-têtes, la présence et l’ordre des seize solutions, les indications avant chaque solution du guide, l’encodage et la séparation des relations en bloc. Le guide représente environ 1,84 fois la longueur du brut en caractères. Les formules en ligne et en bloc ont été analysées par KaTeX.
