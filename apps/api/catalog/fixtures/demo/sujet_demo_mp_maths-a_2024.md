# Épreuve de Mathématiques A — Démo MP 2024

> **Document de démonstration.** Ce sujet illustre le fonctionnement du site (rendu
> LaTeX, copie de la source, tuteur de lecture). Il est rédigé dans l'esprit d'une
> épreuve de type X / X-ENS, en beaucoup plus court.

**Durée : 4 heures.** L'usage de la calculatrice est interdit. Toute affirmation doit
être justifiée.

## Notations

Dans tout le problème, $n$ désigne un entier naturel non nul et $E = \mathbb{R}^n$ est
muni de son produit scalaire canonique $\langle \cdot, \cdot \rangle$. Pour une famille
$(v_1, \dots, v_p)$ de vecteurs de $E$, on appelle **matrice de Gram** la matrice

$$G(v_1, \dots, v_p) = \big( \langle v_i, v_j \rangle \big)_{1 \le i, j \le p} \in \mathcal{M}_p(\mathbb{R}).$$

## Partie I — Propriétés générales

**Question 1.** Montrer que $G = G(v_1, \dots, v_p)$ est symétrique et positive,
c'est-à-dire que pour tout $x \in \mathbb{R}^p$, $x^\top G x \ge 0$.

**Question 2a.** Montrer que $\operatorname{rg} G(v_1, \dots, v_p) = \operatorname{rg}(v_1, \dots, v_p)$.

**Question 2b.** En déduire que $G$ est inversible si et seulement si la famille
$(v_1, \dots, v_p)$ est libre.

## Partie II — Distance à un sous-espace

Soit $F = \operatorname{Vect}(v_1, \dots, v_p)$ avec $(v_1, \dots, v_p)$ libre, et
$x \in E$. On note $d(x, F)$ la distance de $x$ à $F$.

**Question 3.** Justifier l'existence et l'unicité du projeté orthogonal $p_F(x)$ et
rappeler la caractérisation de $p_F(x)$ par les équations normales.

**Question 4.** Établir la formule de Gram :

$$d(x, F)^2 = \frac{\det G(v_1, \dots, v_p, x)}{\det G(v_1, \dots, v_p)}.$$

**Question 5.** Application : dans $\mathbb{R}^3$, calculer la distance de
$x = (1, 1, 1)$ au plan engendré par $v_1 = (1, 0, 1)$ et $v_2 = (0, 1, -1)$.
