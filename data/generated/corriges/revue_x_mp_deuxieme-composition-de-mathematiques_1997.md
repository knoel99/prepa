# X MP — Deuxième composition de mathématiques 1997 · Revue

## Énoncé et limites de l'extraction

La relecture a porté sur l'intégralité de `sujet.txt` et sur les trois pages du `sujet.pdf` du même dossier d'annales. Les deux versions suivent les quatre parties et les treize questions du sujet.

- **Page 1.** L'extraction omet la formule qui définit $T_s$, la factorisation admise pour $n>2$ et la Q2. Le PDF rétablit ces éléments, en particulier l'ordre des facteurs $x_i-x_j$ pour $i<j$.
- **Page 2.** Le PDF permet de lire les indices des dérivées de la Q4, le déterminant de $P_f$ avec ses puissances décroissantes, le produit demandé à la Q5 et l'identité de fractions de la Q6.
- **Page 3.** Le PDF rétablit les quatre lignes du déterminant $D_f$ et l'identité de divisibilité de la Q13. Les indices des conditions d'interpolation de la Q12 y sont également lisibles.

Les formules omises ou dégradées sont toutes lisibles dans le PDF local. Les trois pages ne contiennent aucune figure et aucune réponse ne dépend d'une lecture graphique.

## Vérifications mathématiques

| Questions | Points vérifiés |
|---|---|
| Q1 à Q4 | Le quotient est unique, la permutation le transforme selon la signature et les dérivées partielles sont prises avant de spécialiser les variables. À trois nœuds coïncidents, la dérivée demandée vaut $-2Q_P(x,x,x)$. |
| Q5 à Q8 | L'ordre décroissant des colonnes donne le produit de Vandermonde avec les signes de l'énoncé. En Q6, les fractions s'évaluent sur les nœuds deux à deux distincts. L'unicité utilise un polynôme test choisi après fixation d'un tuple du domaine commun. Pour $n=1$, les produits vides et le déterminant d'ordre un donnent directement $Q_f(x_1)=f(x_1)$. |
| Q9 à Q11 | La formule de Lagrange et le coefficient $R_f$ s'appliquent aux fonctions quelconques aux nœuds distincts. La comparaison avec $Q_f$ requiert un $f$ polynomial. Le prolongement intégral sous l'hypothèse $C^{k+1}$ est de classe $C^k$ et vaut $f'(x)$ sur la diagonale. |
| Q12 | Les cinq sous-questions sont traitées. Les multiplicités totalisent $r+1$ dans le problème homogène. Les quatre cubiques ont les bonnes valeurs et dérivées aux deux nœuds, avec le facteur $a_2-a_1$ dans les deux polynômes associés à une dérivée prescrite. |
| Q13 | Les trois sous-questions sont traitées. Les dérivées en première variable d'ordre $0$ à $3$ s'annulent sur la diagonale, ce qui fournit le facteur d'ordre quatre. Avec $f(X)=X^3$, le déterminant vaut $(a_2-a_1)^4$ aux nœuds distincts. L'identification de $\Delta_f(a_1,a_2)$ au coefficient cubique se fait avec un facteur $+1$. |

La relecture a confirmé les signes et les domaines des formules. Les deux versions précisent la commutation des dérivées en Q4 et isolent le cas $n=1$ dans la deuxième partie. Le guidé détaille la densité du domaine commun utilisé pour l'unicité en Q6.
