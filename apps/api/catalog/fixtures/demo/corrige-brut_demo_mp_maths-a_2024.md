# Démo MP — Maths A 2024 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · standard | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Sol | high · ultrafast | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master) |

## Partie I — Propriétés générales

### Question 1

La symétrie vient de celle du produit scalaire : $\langle v_i, v_j \rangle = \langle v_j, v_i \rangle$. Pour $x \in \mathbb{R}^p$, par bilinéarité,

$$x^\top G x = \sum_{i,j} x_i x_j \langle v_i, v_j \rangle = \Big\lVert \sum_{i=1}^p x_i v_i \Big\rVert^2 \ge 0.$$

**$G$ est symétrique positive.**

### Question 2a

Soit $u : \mathbb{R}^p \to E$, $u(x) = \sum_i x_i v_i$, de sorte que $\operatorname{rg}(v_1, \dots, v_p) = \operatorname{rg} u$. Si $u(x) = 0$, alors $(Gx)_i = \langle v_i, u(x) \rangle = 0$ pour tout $i$. Si $Gx = 0$, alors $\lVert u(x) \rVert^2 = x^\top G x = 0$, donc $u(x) = 0$. Ainsi $\ker G = \ker u$ et, par le théorème du rang,

$$\boxed{\operatorname{rg} G = p - \dim \ker G = p - \dim \ker u = \operatorname{rg}(v_1, \dots, v_p).}$$

### Question 2b

$G$ est inversible si et seulement si $\operatorname{rg} G = p$, soit (2a) $\operatorname{rg}(v_1, \dots, v_p) = p$ : **$G$ est inversible si et seulement si la famille est libre.**

## Partie II — Distance à un sous-espace

### Question 3

$F$ est de dimension finie : le théorème de la projection orthogonale donne l'existence et l'unicité de $p_F(x) \in F$ tel que $x - p_F(x) \in F^\perp$. Comme $F = \operatorname{Vect}(v_1, \dots, v_p)$, c'est équivalent aux **équations normales** : $\langle x - p_F(x), v_j \rangle = 0$ pour tout $j$.

![Figure 1 — Projection orthogonale de x sur F : h = x − p(x) est orthogonal à v₁ et v₂](figures/demo_mp_maths-a_2024/q3-projection-orthogonale.svg)

### Question 4

Écrivons $p_F(x) = \sum_j a_j v_j$ et $h = x - p_F(x)$. Retranchons à la dernière colonne de $G(v_1, \dots, v_p, x)$ la combinaison $\sum_j a_j C_j$ (le déterminant ne change pas). Ses coefficients deviennent $\langle v_i, h \rangle = 0$ pour $i \le p$, et $\langle x, h \rangle = \lVert h \rVert^2$ en bas (car $\langle p_F(x), h \rangle = 0$). En développant selon cette colonne,

$$\boxed{d(x, F)^2 = \lVert h \rVert^2 = \frac{\det G(v_1, \dots, v_p, x)}{\det G(v_1, \dots, v_p)}}$$

le dénominateur étant non nul d'après 2b.

### Question 5

$G(v_1, v_2) = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, de déterminant $3$, et $\langle x, v_1 \rangle = 2$, $\langle x, v_2 \rangle = 0$, $\lVert x \rVert^2 = 3$, donc

$$\det G(v_1, v_2, x) = \det \begin{pmatrix} 2 & -1 & 2 \\ -1 & 2 & 0 \\ 2 & 0 & 3 \end{pmatrix} = 1,
\qquad \boxed{d(x, F) = \frac{1}{\sqrt{3}}.}$$
