# Copie IA — Démo MP 2024, Mathématiques A (sans le rapport du jury)

> **Document de démonstration** : la même épreuve traitée **sans** le rapport du jury,
> pour illustrer la différence entre une « copie IA » et un « corrigé ». La copie est
> correcte mais ne connaît pas les attentes explicites du jury.

## Question 1

$G$ est symétrique car $\langle v_i, v_j \rangle = \langle v_j, v_i \rangle$. De plus,
pour $x \in \mathbb{R}^p$,
$x^\top G x = \lVert \sum_i x_i v_i \rVert^2 \ge 0$, donc $G$ est positive.

## Question 2a

L'application $u(x) = \sum_i x_i v_i$ vérifie $\ker G = \ker u$ : si $Gx = 0$ alors
$\lVert u(x) \rVert^2 = x^\top G x = 0$ donc $u(x) = 0$, et réciproquement. Le théorème
du rang donne $\operatorname{rg} G = \operatorname{rg} u = \operatorname{rg}(v_1, \dots, v_p)$.

## Question 2b

$G$ inversible $\iff \operatorname{rg} G = p \iff (v_1, \dots, v_p)$ libre, d'après 2a.

## Question 3

Par le théorème de projection orthogonale sur un sous-espace de dimension finie,
$p_F(x)$ existe et est unique, caractérisé par $x - p_F(x) \perp F$, soit
$\langle x - p_F(x), v_j \rangle = 0$ pour tout $j$.

## Question 4

En écrivant $x = p_F(x) + h$ avec $h \perp F$, la multilinéarité du déterminant réduit
$\det G(v_1, \dots, v_p, x)$ à $\lVert h \rVert^2 \det G(v_1, \dots, v_p)$, d'où la
formule puisque $\lVert h \rVert = d(x, F)$.

## Question 5

$\det G(v_1, v_2) = 3$ et $\det G(v_1, v_2, x) = 1$, donc
$d(x, F) = \sqrt{1/3} = \dfrac{1}{\sqrt{3}}$.
