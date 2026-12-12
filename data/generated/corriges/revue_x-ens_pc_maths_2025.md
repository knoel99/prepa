# X-ENS PC — Maths 2025 · Revue

## Périmètre

Les deux corrigés ont été rédigés directement à partir de l’intégralité de `data/sources/annales/x-ens_pc_maths_2025/sujet.txt`. La revue porte sur cette rédaction originale. Aucune copie antérieure ni aucun rapport de jury n’a servi de référence.

Les cinq parties et les 27 questions sont traitées dans chaque version. Les subdivisions de Q5, Q15, Q16, Q18 et Q19 sont conservées. **Aucune question ne dépend d’une figure illisible.** En Q7, la lecture de la page 4 du PDF local a confirmé la position des blocs du facteur central et le signe du dernier facteur.

## Relecture et corrections

Aucune erreur mathématique majeure n’a été relevée. Les retouches portent sur la précision des notations, le sens d’une limite et la présentation.

| Question | Nature et gravité | Correction retenue |
|---|---|---|
| Q3 | Vocabulaire, mineure | La colonne est repérée par son indice, pour éviter la confusion avec le rang de la matrice. |
| Q18 et Q19 | Notation, mineure | La définition de l’ensemble $J$ est rappelée pour le distinguer de la matrice de Q2. La somme définissant $f$ précède le calcul de sa dérivée. |
| Q19(b) | Sens de la limite, mineure | Sur le dernier intervalle, on précise que $x$ tend vers $\lambda_n$ par valeurs supérieures. La limite de $f$ est alors $+\infty$. |
| Q1, Q2, Q5, Q6, Q16 à Q20 et Q27 | Lisibilité, mineure | Les phrases les plus chargées ont été scindées. Les inégalités de l’entrelacement sont écrites séparément. |

## Vérifications mathématiques

- **Q1 à Q6.** Le rang est exactement un grâce à l’existence d’une image non nulle. En Q5(c), la trace nulle impose un carré nul. La contradiction utilise aussi le fait que la matrice n’est pas nulle.
- **Q7 à Q12.** Le produit par blocs conserve le déterminant du facteur central. La vérification de l’inverse par multiplication dans le brut concorde avec la résolution du système dans le guide. Pour Q12, le contre-exemple reste valable en dimension un.
- **Q13 à Q19.** La restriction de la forme linéaire de Q16 peut être nulle sur tout le sous-espace propre. La minoration de dimension couvre ce cas. En Q18(c), la liste donnée conserve les multiplicités. En Q19, les racines trouvées hors des pôles épuisent le degré du polynôme.
- **Q20 à Q23.** La base du tirage peut différer de la base propre. La moyenne finie est un polynôme unitaire et permet l’évaluation aux valeurs propres sans division par zéro. Prenons par exemple $A=cI_n$ avec $n\ge 2$. La perturbation conserve la valeur propre $c$ avec multiplicité $n-1$. L’espérance en $c$ et la dérivée de $\chi_A$ en $c$ sont bien toutes deux nulles.
- **Q24 à Q27.** Seul l’entrelacement large admis dans la cinquième partie est utilisé. La preuve par l’absurde du brut et l’identification d’un terme positif dans le guide restent valables pour $m=1$ et pour $m=n-1$.

## Contrôle en dimension deux

Prenons pour matrice initiale et pour vecteur unitaire

$$A=\begin{pmatrix}0&0\\0&2\end{pmatrix},$$

$$\mathbf{u}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}.$$

Un calcul direct donne

$$B=\frac12\begin{pmatrix}1&1\\1&5\end{pmatrix}.$$

Son polynôme caractéristique est

$$\chi_B(x)=x^2-3x+1.$$

Dans l’expérience de la quatrième partie avec tirage dans la base canonique, les deux polynômes possibles sont $(x-1)(x-2)$ et $x(x-3)$. Leur moyenne redonne ici $x^2-3x+1$, en accord avec Q21.

Revenons au vecteur fixé et prenons $\varepsilon=1/4$. Les deux valeurs propres de $B$ sont $(3-\sqrt 5)/2$ et $(3+\sqrt 5)/2$. Elles vérifient l’entrelacement strict de Q19. Pour $R=(A-\varepsilon I_2)^{-1}$, le calcul donne

$$\langle \mathbf{u},R\mathbf{u}\rangle=-\frac{12}{7}.$$

L’hypothèse de Q25 est donc satisfaite. On trouve directement

$$
\begin{aligned}
\operatorname{Tr}(R)&=-\frac{24}{7},\\
\operatorname{Tr}\bigl((B-\varepsilon I_2)^{-1}\bigr)&=8.
\end{aligned}
$$

La trace augmente bien et la plus petite valeur propre de $B$ dépasse $1/4$, comme le prévoient Q26 et Q27.

## Contrôle de forme

Chaque corrigé comporte 27 rubriques de solution. Les 45 indications du guide précèdent les solutions correspondantes. Le guide représente environ 2,44 fois la longueur du brut en caractères. Les formules des deux versions ont été vérifiées avec KaTeX en local.
