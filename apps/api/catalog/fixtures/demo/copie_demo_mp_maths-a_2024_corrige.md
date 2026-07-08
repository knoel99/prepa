# Corrigé — Démo MP 2024, Mathématiques A

> **Document de démonstration**, généré dans le format des corrigés du site : la copie
> suit la numérotation du sujet et signale les attentes du jury.

## Question 1

Soit $x = (x_1, \dots, x_p) \in \mathbb{R}^p$. La symétrie de $G$ vient de celle du
produit scalaire : $\langle v_i, v_j \rangle = \langle v_j, v_i \rangle$.

Pour la positivité, on développe — c'est le point que le jury demande de **démontrer** :

$$x^\top G x = \sum_{i=1}^p \sum_{j=1}^p x_i x_j \langle v_i, v_j \rangle
= \Big\langle \sum_{i=1}^p x_i v_i, \; \sum_{j=1}^p x_j v_j \Big\rangle
= \Big\lVert \sum_{i=1}^p x_i v_i \Big\rVert^2 \ge 0.$$

La bilinéarité du produit scalaire justifie l'interversion des sommes. $G$ est donc
symétrique positive. $\blacksquare$

## Question 2a

Posons $u : \mathbb{R}^p \to E$, $u(x) = \sum_i x_i v_i$, de sorte que
$\operatorname{rg}(v_1, \dots, v_p) = \operatorname{rg} u$. Montrons
$\ker G = \ker u$ :

- si $u(x) = 0$, alors pour tout $i$, $(Gx)_i = \langle v_i, u(x) \rangle = 0$, donc
  $Gx = 0$ ;
- réciproquement, si $Gx = 0$, alors $x^\top G x = \lVert u(x) \rVert^2 = 0$ (calcul de
  la question 1), donc $u(x) = 0$ — le caractère **défini** du produit scalaire est
  utilisé ici, au point d'emploi.

Par le théorème du rang appliqué aux deux applications de même espace de départ :
$\operatorname{rg} G = p - \dim \ker G = p - \dim \ker u = \operatorname{rg} u$. $\blacksquare$

## Question 2b

$G \in \mathcal{M}_p(\mathbb{R})$ est inversible si et seulement si
$\operatorname{rg} G = p$, c'est-à-dire (question 2a)
$\operatorname{rg}(v_1, \dots, v_p) = p$, c'est-à-dire si et seulement si la famille est
libre. $\blacksquare$

## Question 3

$F$ est un sous-espace de dimension finie de l'espace euclidien $E$ : le théorème de la
projection orthogonale s'applique et donne l'existence et l'unicité de $p_F(x) \in F$
tel que $x - p_F(x) \in F^\perp$.

Comme $F = \operatorname{Vect}(v_1, \dots, v_p)$, cette condition équivaut aux
**équations normales**, attendues explicitement par le jury :

$$\forall j \in \{1, \dots, p\}, \quad \langle x - p_F(x), \, v_j \rangle = 0.$$

## Question 4

Décomposons $x = p_F(x) + h$ avec $h = x - p_F(x) \in F^\perp$ et
$\lVert h \rVert = d(x, F)$. Dans la dernière ligne et la dernière colonne de
$G(v_1, \dots, v_p, x)$, remplaçons $x$ par $p_F(x) + h$ ; par multilinéarité du
déterminant en ses colonnes (puis en ses lignes), et parce que $p_F(x)$ est combinaison
linéaire des $v_i$ (colonnes déjà présentes), il reste

$$\det G(v_1, \dots, v_p, x) = \det \begin{pmatrix} G(v_1, \dots, v_p) & 0 \\ 0 & \lVert h \rVert^2 \end{pmatrix}
= \lVert h \rVert^2 \, \det G(v_1, \dots, v_p),$$

les termes croisés $\langle v_i, h \rangle$ étant nuls puisque $h \in F^\perp$. La
famille étant libre, $\det G(v_1, \dots, v_p) \neq 0$ (question 2b), d'où

$$d(x, F)^2 = \frac{\det G(v_1, \dots, v_p, x)}{\det G(v_1, \dots, v_p)}. \qquad \blacksquare$$

## Question 5

Calculons les produits scalaires : $\langle v_1, v_1 \rangle = 2$,
$\langle v_2, v_2 \rangle = 2$, $\langle v_1, v_2 \rangle = -1$,
$\langle v_1, x \rangle = 2$, $\langle v_2, x \rangle = 0$,
$\langle x, x \rangle = 3$. Donc

$$\det G(v_1, v_2) = \begin{vmatrix} 2 & -1 \\ -1 & 2 \end{vmatrix} = 3, \qquad
\det G(v_1, v_2, x) = \begin{vmatrix} 2 & -1 & 2 \\ -1 & 2 & 0 \\ 2 & 0 & 3 \end{vmatrix} = 1.$$

(Développement selon la première ligne : $2 \times 6 - (-1) \times (-3) + 2 \times (-4) = 1$.)

Par la formule de Gram :

$$d(x, F)^2 = \frac{1}{3}, \qquad \boxed{d(x, F) = \frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3}.}$$

Conforme à la valeur attendue par le rapport du jury.
