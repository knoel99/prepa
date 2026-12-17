# Démo MP — Maths A 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · standard | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Sol | high · ultrafast | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master) |

## Présentation du sujet

Sujet court d'algèbre bilinéaire autour des **matrices de Gram**. La partie I relie la matrice de Gram au rang de la famille ; la partie II en tire la formule de la distance à un sous-espace, puis un calcul. Notions : produit scalaire, théorème du rang, projection orthogonale, déterminant. Les questions 1, 2b et 5 sont abordables et ne doivent pas être laissées de côté.

## Partie I — Propriétés générales

On traduit tout en termes de l'application $u : x \mapsto \sum_i x_i v_i$.

### Question 1

> [!INDICATION]
> Écrire $x^\top G x$ comme une double somme.

> [!INDICATION]
> Reconnaître le produit scalaire d'un vecteur avec lui-même.

#### Solution

La symétrie vient de celle du produit scalaire. Par bilinéarité,

$$x^\top G x = \sum_{i,j} x_i x_j \langle v_i, v_j \rangle = \Big\lVert \sum_{i=1}^p x_i v_i \Big\rVert^2 \ge 0.$$

> [!METHODE]
> Une forme quadratique écrite avec des produits scalaires se lit souvent comme une norme au carré.

### Question 2a

> [!INDICATION]
> Comparer deux noyaux plutôt que deux rangs.

> [!INDICATION]
> Pour l'inclusion difficile, utiliser le calcul de la question 1 avec $Gx = 0$.

#### Solution

Avec $u(x) = \sum_i x_i v_i$ : si $u(x) = 0$ alors $Gx = 0$ ; si $Gx = 0$ alors $\lVert u(x) \rVert^2 = x^\top G x = 0$. Donc $\ker G = \ker u$ et, par le théorème du rang,

$$\boxed{\operatorname{rg} G = \operatorname{rg}(v_1, \dots, v_p).}$$

> [!PIEGE]
> Le caractère **défini** du produit scalaire sert ici ($\lVert y \rVert = 0 \Rightarrow y = 0$) : il faut le citer au moment où on l'utilise.

### Question 2b

> [!INDICATION]
> Une matrice carrée de taille $p$ est inversible si et seulement si son rang vaut $p$.

#### Solution

D'après 2a, $G$ est inversible si et seulement si $\operatorname{rg}(v_1, \dots, v_p) = p$, c'est-à-dire si et seulement si la famille est libre.

## Partie II — Distance à un sous-espace

On ramène la distance au déterminant par des opérations sur les colonnes.

### Question 3

> [!INDICATION]
> Quel théorème du cours donne le projeté sur un sous-espace de dimension finie ?

#### Solution

Le théorème de la projection orthogonale donne un unique $p_F(x) \in F$ avec $x - p_F(x) \in F^\perp$, soit les **équations normales** $\langle x - p_F(x), v_j \rangle = 0$ pour tout $j$.

![Figure 1 — Projection orthogonale de x sur F : h = x − p(x) est orthogonal à v₁ et v₂](figures/demo_mp_maths-a_2024/q3-projection-orthogonale.svg)

> [!JURY]
> Les équations normales sont attendues explicitement : une simple mention de « projeté orthogonal » ne suffit pas à obtenir les points de la question.

### Question 4

> [!INDICATION]
> Écrire $p_F(x)$ comme combinaison des $v_j$.

> [!INDICATION]
> Une opération sur la dernière colonne ne change pas le déterminant et peut faire apparaître des zéros.

#### Solution

Avec $p_F(x) = \sum_j a_j v_j$ et $h = x - p_F(x)$, on retranche $\sum_j a_j C_j$ à la dernière colonne : elle devient $(\langle v_1, h \rangle, \dots, \langle v_p, h \rangle, \langle x, h \rangle) = (0, \dots, 0, \lVert h \rVert^2)$. En développant,

$$\boxed{d(x, F)^2 = \frac{\det G(v_1, \dots, v_p, x)}{\det G(v_1, \dots, v_p)}.}$$

> [!METHODE]
> Les opérations élémentaires sur les colonnes sont le bon outil pour faire « disparaître » une composante dans un déterminant.

### Question 5

> [!INDICATION]
> Appliquer la formule de la question 4 : il suffit de calculer deux déterminants.

#### Solution

$\det G(v_1, v_2) = 3$ et $\det G(v_1, v_2, x) = 1$, donc $d(x, F) = \dfrac{1}{\sqrt{3}}$.

> [!PIEGE]
> Ne pas oublier la racine carrée : la formule donne $d(x, F)^2$.

## Bilan

- Lire une forme quadratique comme une norme au carré.
- Comparer des noyaux pour comparer des rangs.
- Formule de Gram : à savoir redémontrer, elle revient dans de nombreux sujets d'algèbre euclidienne.
