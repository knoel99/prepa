# HEC Option générale — Mathématiques II 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Le problème étudie une promenade aléatoire sur quatre cases. Depuis $C_1$, le jeton choisit équiprobablement l'une des quatre cases ; depuis $C_i$, pour $i\ge 2$, il revient en un pas sur $C_{i-1}$. Il part de $C_1$ à l'instant zéro.

Les parties I et II traitent d'un système linéaire et d'une récurrence de moyenne. La partie III les utilise pour calculer les probabilités de présence et les nombres moyens de passages. La partie IV détermine les lois des premiers passages en $C_2$ et en $C_3$. Les repères Q1 à Q22 distinguent les sous-questions ; leur numérotation d'origine est rappelée dans chaque solution.

## Partie I — Système linéaire

### Q1
#### Solution
**I.1.** Pour fixer les signes de la matrice, dégradés dans l'extraction, on écrit le système sous la forme $BX=Y$, dans la convention $B=A-I_4$ de la partie III :
$$
B=\begin{pmatrix}
-3/4&1&0&0\\
1/4&-1&1&0\\
1/4&0&-1&1\\
1/4&0&0&-1
\end{pmatrix}.
$$
Ici $X$ et $Y$ sont les colonnes de composantes $x_i$ et $y_i$. La somme des quatre lignes est nulle. Il est donc nécessaire que $\sum_{i=1}^4y_i=0$.

Réciproquement, posons $t=x_1/4$. Les trois dernières lignes donnent successivement
$$
\begin{aligned}
x_4&=t-y_4,\\
x_3&=2t-y_3-y_4,\\
x_2&=3t-y_2-y_3-y_4.
\end{aligned}
$$
Le membre de gauche de la première ligne vaut alors $-y_2-y_3-y_4$. La condition nécessaire et suffisante est donc
$$
\boxed{y_1+y_2+y_3+y_4=0.}
$$

### Q2
#### Solution
**I.2.** La somme des inconnues vaut $10t-y_2-2y_3-3y_4$. La condition de somme $a$ impose donc
$$
t=\frac{a+y_2+2y_3+3y_4}{10}.
$$
L'unique solution cherchée est
$$
\boxed{(x_1,x_2,x_3,x_4)=(4t,\;3t-y_2-y_3-y_4,\;2t-y_3-y_4,\;t-y_4).}
$$
Pour l'écriture avec la matrice opposée $I_4-A$, il suffit de remplacer les $y_i$ de cette formule et de celle de $t$ par $-y_i$. Plus généralement, pour $cBX=Y$ avec $c\ne 0$, on y utilise $y_i/c$.

## Partie II — Une récurrence de moyenne

### Q3
#### Solution
**II.1.a.** Dans la fenêtre $p_n,p_{n+1},p_{n+2},p_{n+3}$, tous les termes appartiennent à $[m_n,M_n]$. Leur moyenne $p_{n+4}$ appartient aussi à cet intervalle. Il contient donc les quatre termes de la fenêtre suivante, d'où
$$
\boxed{m_{n+1}\ge m_n,\qquad M_{n+1}\le M_n.}
$$

### Q4
#### Solution
**II.1.b.** Par définition des extrêmes de la fenêtre, $m_n\le p_n\le M_n$. Les deux monotonies donnent alors, pour tout $n\ge 0$,
$$
\boxed{m_0\le m_n\le p_n\le M_n\le M_0.}
$$

### Q5
#### Solution
**II.1.c.** La suite $(m_n)$ est croissante et majorée par $M_0$ ; la suite $(M_n)$ est décroissante et minorée par $m_0$. Elles convergent donc vers des réels respectifs $m$ et $M$. En passant à la limite dans $m_n\le M_n$, on obtient $\boxed{m\le M}$.

### Q6
#### Solution
**II.2.a.** L'un des quatre termes dont $p_{n+4}$ est la moyenne vaut $m_n$, et les trois autres sont majorés par $M_n$. Comme $m_n\le m$,
$$
p_{n+4}\le \frac{3M_n+m_n}{4}\le \frac{3M_n+m}{4}.
$$
Pour $j\in\{0,1,2,3\}$, la même inégalité au rang $n+j$ et la décroissance de $(M_n)$ donnent
$$
p_{n+j+4}\le \frac{3M_{n+j}+m}{4}\le\frac{3M_n+m}{4}.
$$
Le maximum des quatre membres de gauche est $M_{n+4}$. Ainsi
$$
\boxed{M_{n+4}\le \frac34 M_n+\frac14 m.}
$$

### Q7
#### Solution
**II.2.b.** En passant à la limite, il vient $M\le (3M+m)/4$, soit $M\le m$. L'inégalité de II.1.c donne alors $\boxed{M=m}$.

### Q8
#### Solution
**II.2.c.** Puisque $m_n\le p_n\le M_n$ et que les deux bornes tendent vers le même réel, le théorème d'encadrement donne
$$
\boxed{\lim_{n\to\infty}p_n=m=M.}
$$

### Q9
#### Solution
**II.3.a.** Les valeurs initiales sont $p_0=1$, $p_1=1/4$, $p_2=5/16$ et $p_3=25/64$. Algorithme en français :

```text
Lire l'entier naturel N.
Préparer un tableau p indexé de 0 au plus grand des entiers 3 et N.
Affecter aux cases 0, 1, 2 et 3 les valeurs 1, 1/4, 5/16 et 25/64.
Pour k allant de 4 à N :
    Affecter à p[k] la moyenne de p[k-4], p[k-3], p[k-2] et p[k-1].
Pour k allant de 0 à N :
    Afficher k et p[k].
```

### Q10
#### Solution
**II.3.b.** L'itération donne les écritures décimales suivantes, ici exactes :

| $n$ | $p_n$ |
|---:|---:|
| 0 | 1 |
| 1 | 0,25 |
| 2 | 0,3125 |
| 3 | 0,390625 |
| 4 | 0,48828125 |
| 5 | 0,3603515625 |
| 6 | 0,387939453125 |
| 7 | 0,40679931640625 |
| 8 | 0,4108428955078125 |
| 9 | 0,391483306884765625 |
| 10 | 0,39926624298095703125 |

Dans la fenêtre des rangs 7 à 10, le minimum est $p_9$ et le maximum est $p_8$. Toute la suite ultérieure reste entre ces deux valeurs, d'où
$$
\boxed{\frac{102625}{262144}\le \lim_{n\to\infty}p_n\le \frac{26925}{65536}.}
$$

## Partie III — Positions et nombres moyens de passages

### Q11
#### Solution
**III.1.a.** Soit $Q_n$ la colonne des $q(n,i)$ dans l'ordre des cases. La colonne $j$ de $A$ est la loi de la prochaine position sachant que le jeton occupe $C_j$. Les probabilités totales donnent
$$
Q_{n+1}=A Q_n,\qquad
A=\begin{pmatrix}
1/4&1&0&0\\
1/4&0&1&0\\
1/4&0&0&1\\
1/4&0&0&0
\end{pmatrix}.
$$
La condition initiale est $Q_0=(1,0,0,0)^{\mathsf T}$.

### Q12
#### Solution
**III.1.b.** La dernière ligne donne $q(n+1,4)=q(n,1)/4$. Dans chacune des trois autres lignes, $q(n+1,i)=q(n,1)/4+q(n,i+1)$. En substituant successivement depuis la dernière ligne, on obtient
$$
\begin{aligned}
q(n+1,4)&=\tfrac14 q(n,1),\\
q(n+2,3)&=\tfrac14\bigl(q(n,1)+q(n+1,1)\bigr),\\
q(n+3,2)&=\tfrac14\bigl(q(n,1)+q(n+1,1)+q(n+2,1)\bigr),\\
q(n+4,1)&=\tfrac14\sum_{j=0}^{3}q(n+j,1).
\end{aligned}
$$
Les quatre premières valeurs de $q(n,1)$, obtenues à partir de $Q_0$, sont $1,1/4,5/16,25/64$. Ainsi $q(n,1)=p_n$. Si $\ell$ est sa limite, les trois premières relations donnent pour les cases 2, 3 et 4 les limites $3\ell/4$, $\ell/2$ et $\ell/4$. Leur somme avec $\ell$ vaut 1. Par suite,
$$
\boxed{\ell=\frac25,\qquad \lim_{n\to\infty}Q_n=\frac1{10}(4,3,2,1)^{\mathsf T}.}
$$

### Q13
#### Solution
**III.2.a.** À chaque instant $k$, exactement une des quatre indicatrices $Z(k,i)$ vaut 1. En sommant pour $k$ de 0 à $n$,
$$
\boxed{\sum_{i=1}^4Y(n,i)=n+1.}
$$

### Q14
#### Solution
**III.2.b.** L'espérance d'une indicatrice est la probabilité de son événement : $\mathbb E[Z(n,i)]=q(n,i)$. Par linéarité, $\mathbb E[Y(n,i)]=\sum_{k=0}^n q(k,i)$. La colonne $E_n$ de ces espérances vérifie donc
$$
\boxed{E_n=\sum_{k=0}^n Q_k.}
$$

### Q15
#### Solution
**III.2.c.** En appliquant $A-I_4$ à la somme précédente, on obtient par télescopage
$$
(A-I_4)E_n=\sum_{k=0}^n(Q_{k+1}-Q_k)=Q_{n+1}-Q_0.
$$
D'après III.2.a, la somme des composantes de $E_n$ vaut $n+1$. Notons $s_j=q(n+1,j)$ pour $j=2,3,4$. Ce sont les trois dernières composantes de $Q_{n+1}-Q_0$, dont la somme de toutes les composantes est nulle. La partie I s'applique avec $a=n+1$. Posons
$$
T_n=\frac{n+1+s_2+2s_3+3s_4}{10}.
$$
On trouve
$$
\begin{aligned}
\mathbb E[Y(n,1)]&=4T_n,\\
\mathbb E[Y(n,2)]&=3T_n-s_2-s_3-s_4,\\
\mathbb E[Y(n,3)]&=2T_n-s_3-s_4,\\
\mathbb E[Y(n,4)]&=T_n-s_4.
\end{aligned}
$$

### Q16
#### Solution
**III.2.d.** Le triplet $(s_2,s_3,s_4)$ tend vers $(3,2,1)/10$. En particulier, $s_2+2s_3+3s_4\to 1$, donc $T_n=(n+2)/10+o(1)$. En substituant dans les expressions de III.2.c, on obtient $\mathbb E[Y(n,i)]=f_i n+g_i+o(1)$ avec :

| $i$ | $f_i$ | $g_i$ |
|---:|---:|---:|
| 1 | $2/5$ | $4/5$ |
| 2 | $3/10$ | $0$ |
| 3 | $1/5$ | $1/10$ |
| 4 | $1/10$ | $1/10$ |

## Partie IV — Premiers passages

### Q17
#### Solution
**IV.1.a.** Pour atteindre $C_2$ pour la première fois, le jeton reste d'abord en $C_1$, puis en sort vers une case $C_j$, avec $j=2,3,4$. Si la sortie se produit à l'instant $k$, cet événement a probabilité $4^{-k}$ pour chaque $j$ fixé. Le premier passage en $C_2$ se produit à l'instant $k+j-2$.

Ainsi $\mathbb P(U=1)=1/4$. Pour $U=2$, on peut sortir vers $C_2$ à l'instant 2 ou vers $C_3$ à l'instant 1, d'où $\mathbb P(U=2)=5/16$. Pour $n\ge 3$, les trois cas sont possibles et disjoints :
$$
\boxed{\mathbb P(U=n)=4^{-n}+4^{-(n-1)}+4^{-(n-2)}=\frac{21}{4^n}.}
$$

### Q18
#### Solution
**IV.1.b.** En sommant la partie géométrique de la loi,
$$
\begin{aligned}
\sum_{n=1}^{\infty}\mathbb P(U=n)
&=\frac14+\frac5{16}+21\frac{4^{-3}}{1-1/4}\\
&=\frac{9}{16}+\frac{7}{16}=1.
\end{aligned}
$$
Le premier passage en $C_2$ est donc presque sûrement fini.

### Q19
#### Solution
**IV.1.c.** La série de l'espérance converge, et $\sum_{n\ge1}n4^{-n}=4/9$ par la formule de la série géométrique dérivée. D'où
$$
\begin{aligned}
\mathbb E(U)
&=\frac14+2\frac5{16}
  +21\left(\frac49-\frac14-\frac2{16}\right)\\
&=\boxed{\frac73}.
\end{aligned}
$$

### Q20
#### Solution
**IV.2.a.** Posons $h_n=r(n,1)$, probabilité d'être en $C_1$ à l'instant $n$ sans avoir visité $C_3$. On a $h_0=1$ et $h_1=1/4$. Pour $n\ge2$, on arrive en $C_1$ soit depuis $C_1$, soit depuis $C_2$. Dans ce dernier cas, en l'absence de visite de $C_3$, on venait nécessairement de $C_1$ à l'instant $n-2$. Ainsi
$$
h_n=\frac{h_{n-1}+h_{n-2}}4.
$$
L'équation caractéristique $4z^2-z-1=0$ a pour racines $\alpha=(1+\sqrt{17})/8$ et $\beta=(1-\sqrt{17})/8$. Puisque $\alpha+\beta=1/4$, la combinaison suivante satisfait les deux conditions initiales, donc donne toute la suite :
$$
\boxed{r(n,1)=h_n=\frac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta}\quad(n\ge0).}
$$

### Q21
#### Solution
**IV.2.b.** Sans passage par $C_3$, les arrivées en $C_2$ et en $C_4$ ne peuvent se faire que depuis $C_1$, avec probabilité $1/4$ chacune. À l'instant zéro, $r(0,2)=r(0,4)=0$. Pour $n\ge1$,
$$
\boxed{r(n,2)=r(n,4)=\frac{h_{n-1}}4
=\frac{\alpha^n-\beta^n}{4(\alpha-\beta)}.}
$$

### Q22
#### Solution
**IV.2.c.** Pour un premier passage en $C_3$ à l'instant $n$, le jeton vient de $C_1$ ou de $C_4$ sans visite antérieure de $C_3$. D'où $\mathbb P(V=n)=h_{n-1}/4+r(n-1,4)$. Pour $n=1$, cette probabilité vaut $1/4=h_1$ ; pour $n\ge2$, elle vaut $(h_{n-1}+h_{n-2})/4=h_n$. Ainsi
$$
\boxed{\mathbb P(V=n)=\frac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta}\quad(n\ge1).}
$$
Pour $n\ge1$, $\mathbb P(V>n)=h_n+h_{n-1}/2$ tend vers zéro car $|\alpha|,|\beta|<1$. Ces bornes assurent aussi la convergence de la série de l'espérance. En sommant $n h_n$ par la formule de la série géométrique dérivée, on obtient
$$
\begin{aligned}
\mathbb E(V)
&=\frac1{\alpha-\beta}\left(\frac{\alpha^2}{(1-\alpha)^2}
                       -\frac{\beta^2}{(1-\beta)^2}\right)\\
&=\frac{\alpha+\beta-2\alpha\beta}{\bigl((1-\alpha)(1-\beta)\bigr)^2}.
\end{aligned}
$$
Le numérateur vaut $3/4$ et $(1-\alpha)(1-\beta)=1/2$, car $\alpha\beta=-1/4$. Par conséquent $\boxed{\mathbb E(V)=3}$.

## Bilan

La moyenne de quatre termes consécutifs impose la convergence des probabilités de présence. Leur normalisation donne la répartition limite $(4,3,2,1)/10$. Le système linéaire fournit de plus le terme constant des nombres moyens de passages. Les temps de première visite, distincts des nombres de passages, ont pour moyennes **$7/3$ pas vers $C_2$** et **$3$ pas vers $C_3$**.
