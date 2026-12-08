# HEC Option scientifique — Mathématiques II 1998 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Le gestionnaire choisit des poids $x_i\geq 0$ de somme $1$ pour minimiser la variance du rendement $R=\sum_{i=1}^n x_iR_i$. Le préliminaire établit l’existence d’un optimum. Les parties 1 à 3 le déterminent pour deux ou trois actifs et calculent certaines probabilités de rendement. La partie 4 donne une condition générale d’unicité. Les repères en gras reprennent la numérotation du sujet.

## Préliminaire

### Q1
#### Solution

**1)** En notant $A[i,j]=\operatorname{cov}(R_i,R_j)$, la bilinéarité de la covariance donne
$$V(R)=\sum_{i=1}^n\sum_{j=1}^n Q_iQ_j A[i,j].$$

Avec les déclarations Pascal du sujet :

```pascal
function V(Q: Tub): real;
var
  i, j: integer;
  s: real;
begin
  s := 0.0;
  for i := 1 to n do
    for j := 1 to n do
      s := s + Q[i] * A[i,j] * Q[j];
  V := s
end;
```

### Q2
#### Solution

**2)** L’ensemble $H$ est non vide, car il contient $(1,0,\ldots,0)$. Tout élément de $H$ vérifie $0\leq x_i\leq 1$ pour chaque $i$, donc $H$ est borné. Étant fermé dans $\mathbb R^n$, il est compact. La fonction $F$, polynomiale en les $x_i$, est continue. **Elle atteint donc son minimum sur $H$.**

## Partie 1

### Q3
#### Solution

**1)** Pour tout réel $t$,
$$V(X+tY)=12+2ct+3t^2\geq 0.$$
Le discriminant de ce trinôme est négatif ou nul, soit $4c^2-144\leq 0$. Ainsi
$$\boxed{|c|\leq 6}$$

### Q4
#### Solution

**2 a)** Pour $R=aX+(1-a)Y$, la formule de la variance donne
$$V(R)=12a^2+3(1-a)^2+2ca(1-a).$$
Par développement,
$$\boxed{V(R)=(15-2c)a^2+2(c-3)a+3}$$

### Q5
#### Solution

**2 b)** Comme $15-2c\geq 3$, le trinôme $h$ est strictement convexe. Sa dérivée est
$$h'(a)=2(15-2c)a+2(c-3).$$

- Si $-6\leq c<3$, elle s’annule en $a_*=(3-c)/(15-2c)$. Ce réel est strictement compris entre $0$ et $1$, car $3-c>0$ et $15-2c-(3-c)=12-c>0$. La fonction $h$ décroît strictement de $h(0)=3$ à $h(a_*)$, puis croît strictement jusqu’à $h(1)=12$. L’unique portefeuille optimal est
$$\boxed{\left(\frac{3-c}{15-2c},\frac{12-c}{15-2c}\right)}$$
Sa variance vaut $3-(3-c)^2/(15-2c)$, soit $(36-c^2)/(15-2c)$.
- Si $3\leq c\leq 6$, la dérivée est positive sur $]0,1]$ et positive ou nulle en $0$. La fonction $h$ croît strictement de $3$ à $12$. L’unique portefeuille optimal est **$(0,1)$**, de variance **$3$**.

### Q6
#### Solution

**3 a)** Pour $c=-6$, on obtient $a_*=1/3$ et $h(a_*)=0$. Ainsi
$$\boxed{Q_*=(1/3,\,2/3)}$$
Le rendement $R=(X+2Y)/3$ est de **variance nulle**, donc presque sûrement constant, égal à $E(R)$. Sa valeur n’est pas déterminée par les seules variances et covariance.

### Q7
#### Solution

**3 b)** L’indépendance entraîne $c=0$. Le résultat du 2 b) donne
$$\boxed{Q_*=(1/5,\,4/5)}$$
Sa variance est $36/15=12/5$.

### Q8
#### Solution

**4)** Le rendement $R=(X+4Y)/5$ est gaussien, comme combinaison linéaire de gaussiennes indépendantes. Sa moyenne est $(6+4\times 3)/5$ et sa variance est $(12+16\times 3)/25$. Ainsi, avec la variance en second paramètre,
$$\boxed{R\sim\mathcal N(18/5,\,12/5)}$$
Le seuil centré réduit est $(4-18/5)/\sqrt{12/5}=1/\sqrt{15}$. Avec la valeur de la fonction de répartition normale donnée dans le sujet,
$$\boxed{P(R\geq 4)=1-\Phi(1/\sqrt{15})\simeq 0{,}40}$$

### Q9
#### Solution

**5 a)** La loi uniforme sur $[0,b]$ a pour moyenne $b/2$ et pour variance $b^2/12$. Pour $b=12$ puis $b=6$, il vient
$$\boxed{(E(X),V(X))=(6,12)}$$
$$\boxed{(E(Y),V(Y))=(3,3)}$$

### Q10
#### Solution

**5 b)** Par changement d’échelle, **$4Y$ suit la loi uniforme sur $[0,24]$**. Les variables $X$ et $4Y$ sont indépendantes. Une densité $g$ de $S=X+4Y$ est donc le produit de convolution de leurs densités. En $s$, sa valeur est la longueur de $[0,12]\cap[s-24,s]$ divisée par $12\times 24$. Ainsi
$$g(s)=
\begin{cases}
0 & s<0,\\
s/288 & 0\leq s\leq 12,\\
1/24 & 12<s\leq 24,\\
(36-s)/288 & 24<s\leq 36,\\
0 & s>36.
\end{cases}$$

Le graphe relie par des segments les points $(0,0)$, $(12,1/24)$, $(24,1/24)$ et $(36,0)$ ; il coïncide ailleurs avec l’axe des abscisses.

```text
g(s)
1/24 |           +-----------+
     |       /                   \
     |   /                           \
   0 +-----------+-----------+-----------+---- s
     0          12          24          36
```

### Q11
#### Solution

**5 c)** Comme $R=S/5$, le seuil pour $S$ est $20$. L’aire sous la densité à droite de $20$ est la somme d’un rectangle et d’un triangle :
$$P(R\geq 4)=\frac{24-20}{24}+\frac{(36-24)}{2\times 24}.$$
D’où
$$\boxed{P(R\geq 4)=\frac{5}{12}}$$

## Partie 2

### Q12
#### Solution

**1)** La variance de $R=xX+yY+zZ$ vaut
$$V(R)=2x^2+6y^2+6z^2-2xy+4xz+2yz.$$
La contrainte de budget impose $z=1-x-y$. Après substitution,
$$V(R)=4x^2+10y^2+4xy-8x-10y+6=f(x,y).$$
Les portefeuilles sont en bijection avec les points de
$$\boxed{K=\{(x,y):x\geq 0,\ y\geq 0,\ x+y\leq 1\}}$$
Il s’agit donc de minimiser $f$ sur le triangle plein de sommets $(0,0)$, $(1,0)$ et $(0,1)$, bords compris.

```text
y
1 +
  |\
  |:\
  |::\
0 +---+---- x
  0   1
```

### Q13
#### Solution

**2 a)** L’annulation des deux dérivées partielles équivaut au système
$$\begin{cases}
8x+4y-8=0,\\
4x+20y-10=0.
\end{cases}$$
Son unique solution est $(5/6,1/3)$. De plus,
$$f(x,y)=1+(2x+y-2)^2+9(y-1/3)^2.$$
Les deux carrés ne s’annulent simultanément qu’au point trouvé. Le minimum y est donc strict, même sur $\mathbb R^2$ :
$$\boxed{(x_0,y_0)=(5/6,\,1/3),\qquad f(x_0,y_0)=1}$$

### Q14
#### Solution

**2 b)** Un minimum sur l’ouvert $K_0$ serait un point critique de $f$. Or l’unique point critique vérifie $x_0+y_0=7/6>1$. Il n’appartient pas à $K_0$. **La fonction $f$ n’a pas de minimum sur $K_0$.**

### Q15
#### Solution

**3 a)** Sur chacun des trois côtés, le paramètre varie dans $[0,1]$. La mise sous forme canonique donne :

| Côté | Restriction de $f$ | Point de minimum | Minimum |
|---|---|---|---|
| $K_1$ : $x=0$ | $10(y-1/2)^2+7/2$ | $(0,1/2)$ | $7/2$ |
| $K_2$ : $y=0$ | $4(x-1)^2+2$ | $(1,0)$ | $2$ |
| $K_3$ : $y=1-x$ | $10(x-7/10)^2+11/10$ | $(7/10,3/10)$ | $11/10$ |

Les trois points indiqués sont admissibles et, sur chaque côté, le minimum est unique.

### Q16
#### Solution

**3 b)** Le minimum sur $K$ existe et n’est pas atteint dans $K_0$. Sur le bord, la plus petite des trois valeurs est $11/10$, strictement inférieure à $2$ et à $7/2$. Seul le point $(7/10,3/10)$ la réalise. En rétablissant $z$,
$$\boxed{Q_*=(7/10,\,3/10,\,0),\qquad V_{\min}=11/10}$$

## Partie 3

### Q17
#### Solution

**1 a)** Les trois variances valent $1$ et les trois covariances entre variables distinctes valent $c$. D’où
$$\boxed{V(X+Y+Z)=3+6c}$$
Cette variance est positive ou nulle, donc $c\geq -1/2$. Par ailleurs $V(X-Y)=2-2c\geq 0$, donc $c\leq 1$. Finalement,
$$\boxed{-1/2\leq c\leq 1}$$

### Q18
#### Solution

**1 b)** En utilisant $(x+y+z)^2=1$, on obtient
$$V(R)=c+(1-c)(x^2+y^2+z^2).$$
Or la somme des carrés des écarts des trois poids à $1/3$ vaut $x^2+y^2+z^2-1/3$. Ainsi
$$\boxed{V(R)=\frac{1+2c}{3}+(1-c)\left[(x-1/3)^2+(y-1/3)^2+(z-1/3)^2\right]}$$
Comme $c\neq 1$ et $c\leq 1$, le coefficient des carrés est strictement positif. Le portefeuille **$(1/3,1/3,1/3)$** est l’unique minimiseur, de variance **$(1+2c)/3$**.

### Q19
#### Solution

**2 a)** Chacune des variables géométriques $A,B,C$, de paramètre $1/2$ sur $\mathbb N^*$, a pour espérance $2$ et pour variance $2$. Par linéarité de l’espérance,
$$\boxed{(E(X),E(Y),E(Z))=(4,5,6)}$$
Chaque rendement est, à une constante près, la somme de deux variables indépendantes de variance $2$. Sa variance vaut donc $4$. Les termes communs aux couples $(X,Y)$, $(X,Z)$ et $(Y,Z)$ sont respectivement $C$, $B$ et $A$. Eux seuls contribuent aux covariances, qui valent toutes $2$. La matrice de covariance est donc
$$\begin{pmatrix}
4&2&2\\
2&4&2\\
2&2&4
\end{pmatrix}.$$

### Q20
#### Solution

**2 b)** Pour ces variances et covariances,
$$V(R)=2+2(x^2+y^2+z^2).$$
Sous la contrainte $x+y+z=1$, la somme des carrés vaut au moins $1/3$, avec égalité seulement si $x=y=z=1/3$, d’après le 1 b). Ainsi
$$\boxed{Q_*=(1/3,\,1/3,\,1/3),\qquad V_{\min}=8/3}$$

### Q21
#### Solution

**2 c)** Posons $S=A+B+C$. Pour $k\geq 3$, il y a $\binom{k-1}{2}$ triplets d’entiers strictement positifs de somme $k$ : on choisit deux séparations parmi les $k-1$ intervalles entre $k$ unités. Par indépendance, chaque triplet a pour probabilité $2^{-k}$. Ainsi
$$\boxed{P(S=k)=\binom{k-1}{2}2^{-k}\quad(k\geq 3)}$$
La probabilité est nulle hors des entiers $k\geq 3$. Au portefeuille optimal, $R=(2S+3)/3$, donc $R\geq 5$ équivaut à $S\geq 6$. Par complément,
$$\boxed{P(R\geq 5)=1-\left(\frac18+\frac3{16}+\frac6{32}\right)=\frac12}$$

## Partie 4

### Q22
#### Solution

**1)** Pour toute colonne réelle $U$ de coordonnées $x_i$, le développement de la variance de $T=\sum_i x_iR_i$ donne
$$V(T)=\sum_{i=1}^n\sum_{j=1}^n x_iM_{ij}x_j.$$
C’est précisément le produit matriciel
$$\boxed{V(T)=U^\top M U}$$

### Q23
#### Solution

**2 a)** La covariance est symétrique, donc $M$ est une matrice réelle symétrique. D’après le théorème spectral, **$M$ est diagonalisable dans une base orthonormée**.

### Q24
#### Solution

**2 b)** Soit $U\neq 0$ un vecteur propre associé à $\lambda$. Le 1) donne
$$\lambda U^\top U=U^\top M U\geq 0.$$
Comme $U^\top U>0$, **toute valeur propre de $M$ est positive ou nulle**.

### Q25
#### Solution

**3 a)** Si $M$ est inversible, toutes ses valeurs propres $\lambda_i$ sont strictement positives. Dans une base orthonormée de vecteurs propres, en notant $u_i$ les coordonnées de $U$, on a
$$U^\top M U=\sum_{i=1}^n\lambda_i u_i^2.$$
La somme ne peut être nulle que si chaque $u_i$ est nul. Ainsi
$$\boxed{U^\top M U=0\ \Longrightarrow\ U=0}$$

### Q26
#### Solution

**3 b)** L’application $\varphi(U,V)=U^\top M V$ est bilinéaire par distributivité des produits matriciels, et symétrique car $M^\top=M$. La forme quadratique associée est positive d’après le 1) et définie d’après le 3 a). **$\varphi$ est donc un produit scalaire**, de norme associée
$$\boxed{N(U)=\sqrt{U^\top M U}}$$

### Q27
#### Solution

**3 c)** Le libellé de cet intermédiaire est absent de l’extrait. Pour la déduction du d), la bilinéarité du produit scalaire donne l’identité du milieu :
$$\boxed{N\left(\frac{U+V}{2}\right)^2=\frac{N(U)^2+N(V)^2}{2}-\frac14 N(U-V)^2}$$
En effet, les développements de $N(U+V)^2$ et $N(U-V)^2$ contiennent les termes opposés $2\varphi(U,V)$ et $-2\varphi(U,V)$. Si $U\neq V$, le carré de la norme au milieu est donc strictement inférieur à la moyenne des carrés des normes. De plus, deux portefeuilles distincts ne sont pas proportionnels, leurs poids étant de somme $1$ ; l’inégalité stricte de Cauchy-Schwarz donne aussi $N(U+V)<N(U)+N(V)$ dans ce cas.

### Q28
#### Solution

**3 d)** Supposons que deux portefeuilles distincts $U,V$ aient la même variance minimale $m$. Leur milieu est encore un portefeuille. Sa variance est, par l’identité précédente,
$$N\left(\frac{U+V}{2}\right)^2=m-\frac14 N(U-V)^2<m.$$
C’est impossible. Avec l’existence établie au préliminaire, on conclut : **si $M$ est inversible, il existe un unique portefeuille de variance minimale.**

## Bilan

L’existence résulte de la compacité de l’ensemble des portefeuilles ; l’unicité dans le cas inversible résulte de la positivité stricte de la forme de variance. Un poids optimal peut être nul, comme dans la partie 2. Enfin, si les moments d’ordre deux suffisent pour choisir le portefeuille, ils ne suffisent pas pour calculer une probabilité de dépassement : en partie 1, le même portefeuille donne environ $0{,}40$ dans le modèle gaussien et exactement $5/12$ dans le modèle uniforme.
