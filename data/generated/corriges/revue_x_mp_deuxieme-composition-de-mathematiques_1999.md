# X MP — Deuxième composition de mathématiques 1999 · Revue du corrigé

## Périmètre

La rédaction originale et la relecture portent sur les cinq parties, les 14 questions et toutes leurs sous-questions. La source principale est le fichier `sujet.txt`, lu en entier. Certains passages ont été recoupés avec la couche texte du PDF local de la même épreuve. Les preuves s’appuient sur l’énoncé et des outils élémentaires d’algèbre et d’analyse.

## Incompatibilité de l’énoncé en Q14

**Gravité majeure pour le domaine de validité.** La troisième partie impose $u_0\in\mathbb N$, alors que Q14 porte sur un irrationnel réel quelconque. Les deux formulations figurent également dans la couche texte du PDF local. Q10c montre que toute limite obtenue avec la condition de la troisième partie a une partie entière égale à $u_0$. Les irrationnels négatifs sont donc exclus.

Les deux corrigés démontrent l’existence et l’unicité pour les irrationnels positifs dans le cadre donné. Ils établissent ensuite l’extension à tous les irrationnels en autorisant $u_0\in\mathbb Z$. La justification est une translation entière du premier terme, qui agit sur le numérateur de chaque réduite et préserve son dénominateur.

## Vérifications mathématiques

| Questions | Points vérifiés |
| --- | --- |
| Q1 à Q3 | Les formes explicites satisfont la récurrence et les données initiales. La racine dominante est strictement supérieure à $1$. Pour $\alpha$ entier, une racine rationnelle de l’équation caractéristique serait entière et diviserait $1$. |
| Q4 à Q6 | La division euclidienne donne la propriété de divisibilité du polynôme minimal. Chaque homographie est définie et bijective sur $E$. Le noyau de l’action est $\{I_2,-I_2\}$. Le polynôme obtenu après substitution est non nul et l’inverse fournit l’autre inégalité de degrés. |
| Q7 | La rationalisation du dénominateur donne un entier non nul $D$. La preuve utilise les deux divisibilités $D^2\mid m$ et $D\mid d$ pour conclure. Les deux valeurs $\pm\sqrt m$ sont réalisées, y compris lorsque $m$ possède un facteur carré. |
| Q8 à Q10 | Le déterminant a le signe attendu dès le rang $1$. L’encadrement strict sépare la limite de chaque réduite et couvre aussi le cas $u_1=1$ pour la partie entière. |
| Q11 et Q12 | La descente du dénominateur vaut aussi pour un rationnel négatif. L’équation du point fixe a un terme quadratique non nul, y compris pour une période de longueur un. L’invariance du degré traite une période précédée de termes quelconques admissibles. |
| Q13 et Q14 | Le signe provient de chaque différence d’inverses. Le facteur terminal est borné par la partie entière commune et le produit décroît uniformément lorsqu’on regroupe ses termes par paires. Pour l’existence, Q13 détermine le nombre à partir des coefficients, tandis que Q10c et Q12b imposent tous les coefficients d’une représentation. |

## Limites de l’extraction et contrôle éditorial

L’extraction contient des caractères parasites dans les délimiteurs des matrices et les primes de Q12. La disposition du produit de Q13a y est fragmentée. Les matrices, les primes et les bornes du produit ont été rétablies dans les deux versions. En Q13a, la différence de deux inverses justifie directement la formule transcrite. Aucune question ne dépend d’une figure ou d’une lecture graphique.

Les deux versions conservent les intitulés des cinq parties et l’ordre des questions. Chaque solution du guidé est précédée d’indications qui orientent la recherche, avec des rappels de cours en début de partie. Le guidé représente près de 1,9 fois la taille du brut en nombre de caractères.
