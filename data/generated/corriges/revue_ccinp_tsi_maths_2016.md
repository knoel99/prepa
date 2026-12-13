# CCINP TSI — Maths 2016 · Revue du corrigé

## Résumé

Les deux corrigés ont été rédigés à partir de l’intégralité de `data/sources/annales/ccinp_tsi_maths_2016/sujet.txt`. Le PDF du même dossier a permis de contrôler les radicaux, les dérivées, les matrices et les exposants que l’extraction de texte sépare de leur ligne. Il s’agit d’une rédaction originale. Aucune copie antérieure n’a servi de base à la revue.

Les **22 questions numérotées** sont toutes traitées. Chaque sous-question lettrée dispose de sa propre solution et, dans le guide, d’au moins une indication. Les deux versions ont le même découpage en **43 solutions**.

- **Problème I.** I.1 correspond à Q1–Q4, I.2 à Q5–Q8 et I.3 à Q9–Q12.
- **Problème II.** L’intégrale (II.1–II.3) occupe Q13–Q17, le produit scalaire (II.4–II.5) Q18–Q19 et la base orthogonale (II.6–II.12) Q20–Q29.
- **Problème III.** Les quatre premières questions correspondent à Q30–Q33. III.5 correspond à Q34–Q36, III.6 à Q37–Q42 et III.7 à Q43.

## Points de vigilance et corrections retenues

La gravité indiquée porte sur le risque d’erreur mathématique si l’on suit littéralement le passage signalé.

| Repère du sujet | Difficulté constatée | Gravité | Traitement retenu |
|---|---|---|---|
| I.1 et I.2, Q1–Q8 | Le radical de la récurrence est détaché du polynôme dans le texte. | Majeure | Le PDF confirme que la racine porte sur tout le trinôme. La forme canonique fournit la borne utilisée pour majorer la valeur absolue de la dérivée. |
| II.10. c), Q26 | Le sujet indique une borne réelle quelconque alors que la fonction auxiliaire est définie sur la demi-droite positive. | Mineure | Prendre $A>0$ suffit pour le passage à la limite en $+\infty$. Les deux termes de bord sont évalués séparément. |
| III.1 à III.4, Q30–Q33 | Les trois états sont annoncés à tout instant et les conditionnements sont demandés dès le rang zéro. Or les deux ampoules sont initialement allumées avec certitude. | Majeure | Distinguer la règle de transition du conditionnement sur un événement de probabilité positive. Au rang zéro, seule la dernière colonne de la matrice intervient. |
| III.6. d), Q40 | Dans l’extraction, le dénominateur et l’exposant de la suite auxiliaire sont décalés. | Majeure | La page 6 confirme $u_n=1/2^{n-1}$. La substitution dans la récurrence et la valeur initiale $u_0=2$ confirment cette lecture. |

## Contrôles mathématiques

**I.2. c) et I.3.** Seule la construction graphique impose $u_0=1/4$. On retrouve les quatre premières images arrondies au dix-millième,

$$
(u_1,u_2,u_3,u_4)\approx(0{,}9014,\,0{,}9545,\,0{,}9781,\,0{,}9892).
$$

Les distances sur l’axe sont calculées avant arrondi à raison de 10 cm par unité. La preuve de convergence traite le cas général en conservant le facteur $\lvert1-u_0\rvert$.

**II.7 à II.12.** Les images des monômes donnent bien les quatre colonnes de la matrice annoncée. À titre de contrôle, on peut prolonger le calcul des trois polynômes demandés en II.9 avec

$$
P_3=X^3-9X^2+18X-6.
$$

La substitution donne $\Phi(P_3)=-3P_3$. Pour chacun des quatre polynômes, le coefficient dominant vaut $1$ et l’équation propre est vérifiée. Un second calcul, par développement des produits et intégration de chaque monôme avec $I_k=k!$, donne la matrice des produits scalaires dans l’ordre des indices croissants,

$$
G=\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&4&0\\
0&0&0&36
\end{pmatrix}.
$$

La famille est bien orthogonale. La démonstration des corrigés se sert uniquement de l’identité de II.10. d) et de la bilinéarité, sans invoquer de théorème sur les endomorphismes symétriques.

**III.4 à III.7.** Les coefficients de chaque colonne de la matrice de transition ont pour somme $1$. L’itération de cette matrice à partir de la loi initiale retrouve, pour les rangs 0 à 40, les trois expressions établies dans les solutions,

$$
\begin{aligned}
\mathbb E(X_n)&=2^{1-n},\\
\mathbb E(X_n^2)&=2^{1-n}+2\cdot4^{-n},\\
V(X_n)&=2^{1-n}(1-2^{-n}).
\end{aligned}
$$

Le contrôle au rang zéro donne une variance nulle et celui du premier pas donne $1/2$.

## Incertitudes et limites

Aucune question ne dépend d’une figure illisible. En I.2. c), le candidat doit produire le graphique. Le schéma en caractères agrandit verticalement la partie haute de la courbe pour distinguer les itérations. Sa taille à l’écran varie avec l’affichage. Les coordonnées, la tangente, la bissectrice et les distances fournies permettent le tracé à l’échelle demandée.

Les deux fichiers ont été contrôlés avec le moteur de rendu local du dépôt. Les 43 repères concordent et les 57 indications du guidé précèdent les solutions correspondantes. Aucune formule n’a provoqué d’erreur KaTeX.
