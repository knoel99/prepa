# X P prime — Première composition de mathématiques 1994 · Revue du corrigé

## Lecture de la source

Le fichier `sujet.txt` a été lu en entier. Les trois pages de `sujet.pdf`, dans le même répertoire, ont servi à restituer les formules perdues ou déformées à l'extraction. Le fac-similé est lisible et l'énoncé ne dépend d'aucune figure.

| Passage | Écart du texte extrait | Restitution utilisée |
|---|---|---|
| Introduction et Q1 | Norme absente et inégalité (1) déformée | Norme uniforme sur $\mathbb R$ et majoration de $\|\varphi'\|$ par $C_1\|\varphi\|+C_2\|\varphi^{(N+1)}\|$. |
| Q2 à Q9 | Indices et exposants altérés, coefficients de $T_N(x)$ coupés | Reprise des puissances de $x$, de la diagonale de $J_N$, des coefficients de $A_N$ et de l'identité de réciprocité. |
| Définition de $E_N$ et Q10 à Q12 | Formule par morceaux absente et arguments des matrices déformés | Polynômes sans terme constant sur les intervalles centrés aux entiers, demi-intervalle initial et raccord entre les abscisses locales $1/2$ et $-1/2$. La régularité demandée est $C^{N-1}$. |
| Q13 et Q14 | Intégrale et identité à démontrer absentes, indice final tronqué | Rétablissement de l'intégrale de $\varphi^{(4)}f$ sur $\mathbb R$, de la série indexée par $k\geq 0$ et de l'autorisation d'admettre $w_2\neq 0$. |

## Vérifications mathématiques

- **Q1 à Q4.** Le reste de Taylor se majore pour les deux signes du pas. Dans le produit de Q4, le signe négatif provient du facteur scalaire de $T(-x)$ et explique le signe positif à l'intérieur du déterminant demandé.
- **Q5 à Q9.** Les déterminants de tailles deux et trois correspondent au produit général des factorielles. L'inverse demandé en Q9 est vérifié par multiplication. La trace vaut $-23$, ce qui fixe le coefficient de degré deux de $P_3$. La réciprocité fixe les deux autres coefficients et la factorisation isole la racine de module strictement inférieur à un.
- **Q10 à Q12.** Le raccord porte sur les ordres zéro à $N-1$. Pour inclure $N=1$, la convention naturelle est de prolonger la définition de $T_N$ à la matrice scalaire de coefficient $x$. En Q12, l'implication de la convergence de la fonction vers celle des coefficients est justifiée par des évaluations en trois points distincts et non nuls de chaque morceau.
- **Q13.** La contribution de chaque raccord est le terme de bord à gauche moins celui à droite. Le saut de la dérivée troisième donne $\mu=6(\alpha-1)w_3$. La borne basse en zéro donne $\lambda=-4w_2$. L'intégrale et la série convergent absolument, et le terme à la borne entière tend vers zéro.
- **Q14.** Les raccords des dérivées seconde et première établissent la non-nullité de $w_2$ et de $w_3$. L'application de l'identité à toutes les translatées donne une borne uniforme avec deux constantes strictement positives.

Les deux versions couvrent Q1 à Q14, y compris Q9 a) et Q9 b). Les vérifications s'appuient sur l'énoncé et sur les calculs du corrigé.
