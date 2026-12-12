# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole jour 2 10 septembre juin, jour 2 2025 · Revue

## Périmètre

Les sept pages du fichier `sujet.txt` de l’épreuve `25-MATJ2ME3` ont été lues. Le PDF du dépôt a servi à contrôler les éléments visuels. Les deux corrigés ont été relus dans l’ordre du sujet. Chacun reprend les 28 numéros du sujet et donne 38 réponses en comptant les sous-questions lettrées.

## Limites de l’extraction texte

| Emplacement | Élément absent du texte | Traitement dans le corrigé |
| --- | --- | --- |
| Exercice 1, partie B, Q1, page 3 | Arbre pondéré à compléter | L’arbre a été vérifié dans le PDF. Un tableau restitue ses six branches et les poids se déduisent du modèle et des probabilités complémentaires. |
| Exercice 3, partie B, page 5 | Courbe et schéma du rectangle | Le PDF confirme la disposition de $O$, $N$, $M$ et $P$. Les coordonnées, la formule d’aire et la position du maximum se déduisent du texte et de la définition de $f$. |
| Exercice 3, partie C, Q1 à Q3, page 6 | Fragment Python et numéros de lignes | Le PDF permet de lire l’initialisation à `3.5`, le pas `0.1` et les deux blancs. Les lignes 8 et 10 complétées sont vérifiées par exécution locale. |

## Vérifications mathématiques

- **Exercice 1.** Les probabilités binomiales ont été recalculées. La valeur exacte pour deux années est $0{,}120932352$ et le cumul jusqu’à deux est $0{,}1672897536$. La relation de récurrence et sa formule explicite concordent à partir de $p_0=0$. La preuve de croissance utilise une majoration stricte par $\frac38$.
- **Exercice 2.** Le dénombrement donne $4\,095$ groupes. Les calculs de dérivées confirment l’équation de la tangente et réfutent les affirmations sur la primitive et la première équation différentielle.
- **Exercice 3.** Le maximum correspond à $x=3{,}5$. Les aires en $4{,}5$ et $4{,}6$ encadrent le seuil $30$. Au seuil $35$, la boucle s’arrête dès son premier test et renvoie $3{,}5$.
- **Exercice 4.** La substitution des coordonnées exactes de $H$ donne respectivement $10$, $10$ et $-15$ dans les membres de gauche des équations des trois plans. Les quatre carrés de distances à $H$ ont aussi été vérifiés en arithmétique exacte. Les coordonnées sont données pour compléter l’objectif annoncé en tête de l’exercice.

## Précisions sur l’énoncé

**Exercice 1, partie B, Q3.** Au rang zéro, la branche qui passe par $E_0$ a une probabilité nulle. La justification par les chemins traite ce cas sans conditionner sur un événement de probabilité nulle.

**Exercice 2, affirmation 5.** La convexité est établie sous l’hypothèse de positivité de l’énoncé. Cette hypothèse est en fait impossible à satisfaire sur $\mathbb R$ entière. Pour toute solution $y$, la fonction $v$ définie par $v(x)=y(x)+5e^{0{,}4x}$ vérifie $v'=v$. Il existe donc une constante réelle $C$ telle que

$$
\frac{y(x)}{e^{0{,}4x}}=Ce^{0{,}6x}-5
$$

Ce quotient tend vers $-5$ quand $x$ tend vers $-\infty$. Toute solution est donc négative pour $x$ suffisamment petit. L’affirmation reste vraie au sens conditionnel.

**Exercice 3, partie C.** La justification de la recherche s’appuie sur la grille exacte des dixièmes. L’addition répétée de `0.1` en Python peut produire des écarts d’arrondi. L’exécution donne `4.599999999999998` pour $k=30$, soit $4{,}6$ au dixième. Pour un seuil très proche de zéro, la même boucle peut dépasser la borne $8$, comme dans l’essai avec $k=10^{-14}$. Les résultats demandés aux seuils $30$ et $35$ ont été vérifiés.

## Contrôles de forme

Les deux versions contiennent les sections « Présentation du sujet » et « Bilan » ainsi qu’une solution par numéro. Les 39 indications du guide précèdent les solutions auxquelles elles se rapportent. Le guide fait environ 2,14 fois la taille du brut en caractères. Les délimiteurs des blocs mathématiques sont appariés, avec une relation par bloc, et les trois fichiers sont encodés en UTF-8.
