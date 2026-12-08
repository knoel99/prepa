# HEC Générale, économique et technologique — Mathématiques II 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L'épreuve de quatre heures relie des sommes de coefficients binomiaux à deux temps d'arrêt d'un jeu de pile ou face. On suppose $0<x<1$ et on note $p=1-x$ la probabilité de pile. Les deux rédactions de la partie II.C présentes dans le sujet sont traitées : mise fixe, puis mises géométriques. Par existence d'une espérance, on entend son existence comme nombre réel fini.

## Partie I — Sommes finies et limites

### Q1
#### Solution

**1.** La différence entre $s(n,0)$ et $x s(n,0)$ vaut $1-x^{n+1}$. Ainsi,
$$\boxed{s(n,0)=\frac{1-x^{n+1}}{1-x}}$$
Comme $x^{n+1}$ tend vers zéro,
$$\boxed{\lim_{n\to\infty}s(n,0)=\frac1{1-x}}$$

### Q2
#### Solution

**2. a)** Pour $n\ge1$, le logarithme de $nx^n$ vaut $n(\ln x+\ln(n)/n)$. La parenthèse tend vers $\ln x<0$, donc ce logarithme tend vers $-\infty$. Ainsi,
$$\boxed{\lim_{n\to\infty}nx^n=0}$$

### Q3
#### Solution

**2. b)** Dans la différence $s(n,1)-x s(n,1)$, le coefficient de $x^k$ vaut $1$ pour $0\le k\le n$. Le dernier terme de la somme décalée donne donc
$$\boxed{(1-x)s(n,1)=s(n,0)-(n+1)x^{n+1}}$$
Par les deux questions précédentes et puisque $1-x\ne0$,
$$\boxed{\lim_{n\to\infty}s(n,1)=\frac1{(1-x)^2}}$$

### Q4
#### Solution

**2. c)** Le polynôme $\sum_{j=0}^{n+1}x^j$ a pour dérivée $s(n,1)$. En dérivant son expression comme quotient, on obtient
$$s(n,1)=\frac{1-(n+2)x^{n+1}+(n+1)x^{n+2}}{(1-x)^2}.$$
Les deux termes du numérateur contenant une puissance de $x$ tendent vers zéro. On retrouve **la limite $(1-x)^{-2}$**.

### Q5
#### Solution

**3. a)** On écrit $s(n,r)=\sum_{k=0}^n\binom{k+r}{r}x^k$. Pour $k,r\ge1$, les expressions factorielles donnent
$$\begin{aligned}
\binom{k+r}{r}-\binom{k+r-1}{r}
&=\left(\frac{k+r}{r}-\frac{k}{r}\right)\binom{k+r-1}{r-1}\\
&=\binom{k+r-1}{r-1}.
\end{aligned}$$
Dans $(1-x)s(n,r)$, c'est le coefficient de $x^k$ pour $1\le k\le n$. Le terme constant vaut $1$ et le terme de degré $n+1$ provient uniquement de $-x s(n,r)$. Ainsi,
$$\boxed{(1-x)s(n,r)=s(n,r-1)-\binom{n+r}{r}x^{n+1}}$$

### Q6
#### Solution

**3. b)** Pour $r$ fixé, $r\ln n+n\ln x$ tend vers $-\infty$, donc **$n^r x^n\to0$**. De plus, $\binom{n+r}{r}\sim n^r/r!$, par le produit des $r$ facteurs du numérateur. Par conséquent,
$$\boxed{\lim_{n\to\infty}\binom{n+r}{r}x^n=0}$$
Le cas $r=0$ a été traité en Q1. Si $s(n,r-1)$ tend vers $(1-x)^{-r}$, la relation de Q5, dont le terme de bord tend vers zéro, donne la limite au rang $r$. Par récurrence,
$$\boxed{s(r)=\lim_{n\to\infty}s(n,r)=\frac1{(1-x)^{r+1}}}$$

### Q7
#### Solution

**3. c)** Si $0<y<1$, la série converge par Q6, avec
$$\boxed{\sum_{k=0}^{\infty}\binom{k+r}{r}y^k=\frac1{(1-y)^{r+1}}}$$
Si $y\ge1$, le terme général est supérieur ou égal à $1$. **La série diverge alors vers $+\infty$.**

## Partie II — A) Nombre de piles et rang du succès

### Q8
#### Solution

**1.** $S_n$ est la somme des indicatrices de pile aux $n$ premiers jets, indépendantes et de loi de Bernoulli de paramètre $p$. Donc $S_n$ suit **la loi binomiale $\mathcal B(n,p)$** :
$$\mathbb P(S_n=j)=\binom nj p^j x^{n-j}\qquad(0\le j\le n).$$
Par addition des espérances et, grâce à l'indépendance, des variances,
$$\boxed{\mathbb E(S_n)=np}$$
$$\boxed{\operatorname{Var}(S_n)=npx}$$

### Q9
#### Solution

**2.** Pour $t\ge1$, il faut $t-1$ faces puis pile. Ainsi, $T_1$ suit **la loi géométrique de paramètre $p$ sur $\mathbb N^*$** :
$$\mathbb P(T_1=t)=p x^{t-1}.$$
Par la partie I, $\mathbb E(T_1)=p s(1)$. De même, comme $(k+1)(k+2)=2\binom{k+2}{2}$, on a $\mathbb E[T_1(T_1+1)]=2p s(2)=2/p^2$. Il vient
$$\boxed{\mathbb E(T_1)=\frac1p}$$
$$\boxed{\operatorname{Var}(T_1)=\frac{x}{p^2}}$$

### Q10
#### Solution

**3. a)** Posons $S_0=0$. Avoir $T_r=k+r$ équivaut à avoir $r-1$ piles parmi les $k+r-1$ premiers jets et pile au jet suivant : c'est précisément alors que le compteur atteint $r$. Les deux événements étant indépendants,
$$\boxed{\mathbb P(T_r=k+r)=\binom{k+r-1}{r-1}p^r x^k\qquad(k\ge0)}$$
Les autres valeurs ont une probabilité nulle. La somme des probabilités affichées vaut $p^r s(r-1)=1$. En particulier, **$T_r$ est fini presque sûrement**.

### Q11
#### Solution

**3. b)** L'identité $(k+r)\binom{k+r-1}{r-1}=r\binom{k+r}{r}$ donne
$$\begin{aligned}
\mathbb E(T_r)
&=r p^r\sum_{k=0}^{\infty}\binom{k+r}{r}x^k\\
&=r p^r s(r).
\end{aligned}$$
Ainsi,
$$\boxed{\mathbb E(T_r)=\frac r p}$$

### Q12
#### Solution

**3. c)** En multipliant l'identité précédente par $k+r+1$, on obtient
$$(k+r+1)(k+r)\binom{k+r-1}{r-1}=r(r+1)\binom{k+r+1}{r+1}.$$
La série correspondante converge et donne
$$\mathbb E(T_r^2)+\mathbb E(T_r)=r(r+1)p^r s(r+1).$$
Le membre de droite vaut $r(r+1)/p^2$. En retranchant $\mathbb E(T_r)$, puis $\mathbb E(T_r)^2$, on trouve respectivement
$$\mathbb E(T_r^2)=\frac{r(r+x)}{p^2},$$
$$\boxed{\operatorname{Var}(T_r)=\frac{rx}{p^2}}$$

## Partie II — B) Arrêt dès le $N$-ième pile ou le $N$-ième face

### Q13
#### Solution

**1.** Il faut au moins $N$ jets. Après $2N-1$ jets, l'une des deux issues est nécessairement apparue au moins $N$ fois. Pour $0\le k<N$, la suite formée de $k$ faces suivis de $N$ piles réalise l'arrêt au jet $N+k$ avec une probabilité strictement positive. Le support de $Z$ est donc
$$\boxed{\{N,N+1,\ldots,2N-1\}}$$

### Q14
#### Solution

**2.** Pour $0\le k<N$, l'arrêt au jet $N+k$ par pile exige pile au dernier jet et exactement $N-1$ piles parmi les $N+k-1$ précédents. Les $k$ faces n'ont pas pu provoquer l'arrêt. La probabilité cherchée est donc
$$\boxed{\binom{N+k-1}{k}p^N x^k\qquad(0\le k<N)}$$
**Elle est nulle pour $k\ge N$**, car le seuil des faces aurait déjà été atteint.

### Q15
#### Solution

**3.** Les arrêts par pile et par face sont disjoints. La seconde probabilité se déduit de la première par échange de $p$ et $x$. Ainsi,
$$\boxed{\mathbb P(Z=N+k)=\binom{N+k-1}{k}\bigl(p^N x^k+x^N p^k\bigr)\qquad(0\le k<N)}$$
La probabilité est nulle hors du support de Q13.

## Partie II — C) Mise fixe d'un franc

On note $\lambda>1$ le versement reçu sur pile. La mise est perdue à chaque jet, y compris sur pile.

### Q16
#### Solution

**1.** Jusqu'au premier succès inclus, le joueur a payé $T_1$ francs et a reçu une fois $\lambda$ francs. Ainsi,
$$\boxed{G_1=\lambda-T_1}$$
$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

### Q17
#### Solution

**2.** Au rang $T_r$, les $r$ versements totalisent $r\lambda$ francs et les mises totalisent $T_r$ francs. D'après Q11,
$$\boxed{G_r=r\lambda-T_r}$$
$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q18
#### Solution

**3.** L'espérance est linéaire en $r$. Sa limite est
$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
+\infty & \text{si }\lambda p>1,\\
0 & \text{si }\lambda p=1,\\
-\infty & \text{si }\lambda p<1.
\end{cases}$$
**À l'égalité, l'espérance est nulle pour tout $r$.**

## Partie II — C) Mises géométriques

Au jet $n$, la mise vaut $a^{n-1}$ franc(s), avec $a>0$. Sur pile, le versement brut est $\lambda a^{n-1}$ francs.

### Q19
#### Solution

**1. a)** Pour $a=1$, chaque mise vaut un franc. Le versement unique au premier succès et le coût des $T_1$ jets donnent **$G_1=\lambda-T_1$**, d'où
$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

### Q20
#### Solution

**1. b)** Pour $a=1$, le bilan des $r$ versements et des $T_r$ mises donne **$G_r=r\lambda-T_r$**. Par Q11,
$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q21
#### Solution

**2. a)** Supposons $a>1$. La somme misée jusqu'au jet $T_1$ inclus est $(a^{T_1}-1)/(a-1)$. En posant $c=1/(a-1)$ et $b=\lambda/a-c$, on obtient
$$\boxed{G_1=c+b\,a^{T_1}}$$
Comme $T_1$ peut prendre toute valeur entière strictement positive, le gain est constant si et seulement si $b=0$, soit
$$\boxed{a=a_*=\frac{\lambda}{\lambda-1}}$$
Alors **$G_1=c=\lambda-1$**.

La loi géométrique donne $\mathbb E(a^{T_1})=ap\sum_{k\ge0}(ax)^k$, au sens des sommes positives. Cette espérance est finie si et seulement si $ax<1$, auquel cas on pose
$$\boxed{\rho=\mathbb E(a^{T_1})=\frac{ap}{1-ax}}$$
En simplifiant $c+b\rho$, on obtient
$$\boxed{\mathbb E(G_1)=\frac{\lambda p-1}{1-ax}\qquad(ax<1)}$$
Si $ax\ge1$ et $b\ne0$, la valeur absolue de $c+b a^t$ est équivalente à $|b|a^t$ lorsque $t\to\infty$ : $G_1$ n'a pas d'espérance finie. **Si $a=a_*$, son espérance vaut $\lambda-1$ même lorsque $ax\ge1$.**

### Q22
#### Solution

**2. b)** Les deux versements se font aux jets $T_1$ et $T_2$, les mises sont payées jusqu'à $T_2$. Ainsi,
$$\boxed{G_2=c+\frac{\lambda}{a}a^{T_1}+b\,a^{T_2}}$$
Si $ax<1$, Q10 et Q7 donnent $\mathbb E(a^{T_2})=a^2p^2\sum_{k\ge0}(k+1)(ax)^k=\rho^2$. En prenant l'espérance et en simplifiant,
$$\boxed{\mathbb E(G_2)=\frac{\lambda p-1}{1-ax}(1+\rho)}$$
Si $ax\ge1$ et $b=0$, le terme positif en $a^{T_1}$ n'est pas intégrable. Si $b\ne0$, sur les événements $\{T_1=1,T_2=1+t\}$, de probabilités $p^2x^{t-1}$ pour $t\ge1$, le gain vaut $c+\lambda+b a^{1+t}$. Sa valeur absolue est équivalente à $|b|a^{1+t}$, ce qui donne une sous-série divergente dans $\mathbb E|G_2|$. **L'espérance de $G_2$ est donc finie exactement lorsque $ax<1$.**

### Q23
#### Solution

**2. c)** La somme des versements moins la somme des mises donne
$$G_r=\frac{\lambda}{a}\sum_{j=1}^r a^{T_j}-\frac{a^{T_r}-1}{a-1}.$$
Pour $ax<1$, la loi de $T_j$ et Q7 donnent
$$\begin{aligned}
\mathbb E(a^{T_j})
&=(ap)^j\sum_{k=0}^{\infty}\binom{k+j-1}{j-1}(ax)^k\\
&=\rho^j.
\end{aligned}$$
Ainsi $G_r$ est intégrable. En sommant les $\rho^j$ et en utilisant $\rho-1=(a-1)/(1-ax)$, on trouve
$$\begin{aligned}
\mathbb E(G_r)
&=(\rho^r-1)\left(\frac{\lambda}{a}\frac{\rho}{\rho-1}-\frac1{a-1}\right)\\
&=\frac{\lambda p-1}{a-1}(\rho^r-1).
\end{aligned}$$
C'est la formule demandée :
$$\boxed{\mathbb E(G_r)=\frac{1-\lambda(1-x)}{a-1}\left[1-\frac{a^r(1-x)^r}{(1-ax)^r}\right]}$$

Pour $ax\ge1$ et $r\ge2$, le coefficient de $a^{T_r}$ dans le gain regroupé est $b$. Si $b\ne0$, imposons pile aux $r-1$ premiers jets, puis $t-1$ faces et pile. Le gain est une constante indépendante de $t$ plus $b a^{r-1+t}$, pour une probabilité $p^r x^{t-1}$. Comme en Q22, $\mathbb E|G_r|$ diverge. Si $b=0$, le gain est $c+(\lambda/a)\sum_{j<r,\ j\ge1}a^{T_j}$, qui domine $(\lambda/a)a^{T_1}$. **Pour $r\ge2$, la condition $ax<1$ est nécessaire et suffisante.** Pour $r=1$, subsiste l'exception $a=a_*$ de Q21 ; au point $ax=1$ de cette exception, c'est la valeur constante du gain qui s'applique, et non le quotient affiché.

### Q24
#### Solution

**2. d)** Pour $a>1$ et $ax<1$, on a $\rho>1$. La formule de Q23 donne
$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
+\infty & \text{si }\lambda p>1,\\
0 & \text{si }\lambda p=1,\\
-\infty & \text{si }\lambda p<1.
\end{cases}$$
Si $ax\ge1$, il n'y a pas de suite d'espérances finies pour $r\ge2$.

À $r$ fixé, $ax<1$ pour $a$ assez proche de $1$ par valeurs supérieures. Or
$$\frac{\rho^r-1}{a-1}=\frac{1+\rho+\cdots+\rho^{r-1}}{1-ax}.$$
Comme $\rho\to1$, on retrouve
$$\boxed{\lim_{a\downarrow1}\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q25
#### Solution

**3. a)** Si $0<a<1$, alors $ax<1$ et $a^{T_j}$ est bornée par $1$. Le calcul de Q23 reste valable, car $a\ne1$. Cette fois, $\rho-1=(a-1)/(1-ax)<0$, donc $0<\rho<1$. Ainsi,
$$\boxed{\lim_{r\to\infty}\mathbb E(G_r)=\frac{\lambda p-1}{1-a}}$$

### Q26
#### Solution

**3. b)** Soit $I_k$ l'indicatrice de pile au jet $k$, de loi de Bernoulli de paramètre $p$. La mise est certaine, le versement est multiplié par $I_k$. D'où
$$\boxed{g_k=a^{k-1}(\lambda I_k-1)}$$

### Q27
#### Solution

**3. c)** Puisque $H_m=\sum_{k=1}^m g_k$ et que $\mathbb E(I_k)=p$, la linéarité de l'espérance donne
$$\boxed{\mathbb E(H_m)=(\lambda p-1)\frac{1-a^m}{1-a}}$$
Comme $0<a<1$,
$$\boxed{\lim_{m\to\infty}\mathbb E(H_m)=\frac{\lambda p-1}{1-a}}$$

## Bilan

Le dernier jet imposé explique le coefficient $\binom{k+r-1}{r-1}$ dans la loi de $T_r$. Pour les mises géométriques, c'est la série évaluée en $ax$, et non en $x$, qui décide de l'intégrabilité. Une fois celle-ci établie, le signe du gain moyen dépend du gain moyen par franc misé, $\lambda(1-x)-1$.
