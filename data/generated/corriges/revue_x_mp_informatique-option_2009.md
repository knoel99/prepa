# X MP — Informatique (option) 2009 · Revue

## Périmètre

Rédaction originale à partir des huit pages de l'énoncé, lues jusqu'à la Q24. La revue porte sur les deux corrigés. Le dossier local de l'épreuve contient le sujet en texte et en PDF. L'extraction texte concorde avec celle du PDF local. Aucune question ne dépend d'une figure ou d'une lecture graphique. Le polynôme de degré 6 de l'introduction présente le problème général, puis les questions portent sur la méthode et les exemples explicitement indiqués.

## Points vérifiés

| Questions | Vérification |
|---|---|
| Q1 à Q5 | Le zéro est la liste vide et les zéros de poids fort disparaissent lors de la reconstruction. Les retenues et les emprunts sont bornés. Le parcours de la division par 2 traite d'abord les poids forts, et le quotient et le reste sont distincts. |
| Q6 à Q12 | Les deux signes possibles du zéro sont pris en compte. La décomposition en puissance de deux porte sur une valeur non nulle. L'addition des dyadiques aligne les exposants, puis la mantisse est normalisée si elle est non nulle. |
| Q13 à Q18 | L'ordre logique est préservé lors du rééquilibrage. Le cas où la gauche est vide et la droite contient un singleton est traité. L'invariant est testé par division entière, ce qui évite un produit de longueurs susceptible de déborder. |
| Q19 | Les tailles de rééquilibrage suivent la récurrence issue du partage choisi en Q16. Le coût total inclut les insertions effectuées après le dernier rééquilibrage. |
| Q20 à Q23 | Le signe des coefficients fournit un certificat suffisant. Les changements de variable couvrent les deux demi-intervalles. Le test accepte un certificat au dernier niveau et sa correction est démontrée. L'injectivité utilisée pour l'homogénéité vaut à taille fixée. |
| Q24 | Le polynôme proposé est un carré. Le coefficient médian reste négatif aux profondeurs paires et impaires sur la branche alternée, ce qui couvre tout choix de profondeur maximale. |

## Choix et limites de vérification

Les deux textes utilisent la syntaxe OCaml pour le Caml proposé dans l'énoncé. Les exemples fixent la base à 10 000 et la constante d'équilibre à 3. Le test de Q22 utilise 12 niveaux de subdivision au maximum et appelle les deux fonctions de raffinement admises par l'énoncé. Les extraits Caml ont été relus statiquement. Le dépôt et l'environnement de travail ne fournissent pas de compilateur Caml disponible pour les exécuter.

Les deux versions suivent les 24 numéros et les quatre parties de l'épreuve. Le guidé propose des indications avant chaque solution, des rappels de cours et des commentaires de méthode.
