# HEC Option générale — Mathématiques II 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

On compte les coïncidences entre le numéro d'une boule et son rang de tirage. La partie I établit deux expressions de $e^{-1}$. La partie II étudie les tirages avec remise ; les parties III et IV traitent les tirages sans remise à l'aide des permutations et de leurs points fixes. La partie V permet de calculer la loi exacte sans énumérer les permutations. On convient que $0!=1$.

## Partie I

### Q1
#### Solution

**1. a)** La fonction $x\mapsto\ln(1-x)$ s'annule en $0$ et sa dérivée en $0$ vaut $-1$. Par définition de la dérivée,

$$\boxed{\lim_{x\to0^+}\frac{\ln(1-x)}{x}=-1.}$$

### Q2
#### Solution

**1. b)** En prenant $x=1/n$ pour $n\ge2$, on obtient $n\ln(1-1/n)\to-1$. Par continuité de l'exponentielle,

$$\boxed{\lim_{n\to\infty}\left(1-\frac1n\right)^n=e^{-1}.}$$

Un décalage entier fixe dans l'exposant ne change pas cette limite, puisque $(1-1/n)^h\to1$ pour tout entier $h$ fixé.

### Q3
#### Solution

**2. a)** Posons

$$R_n=\int_0^1\frac{(1-u)^n}{n!}e^{-u}\,du.$$

On a $R_0=1-e^{-1}$. Pour $n\ge1$, une intégration par parties donne

$$\begin{aligned}
R_n
&=\left[-\frac{(1-u)^n}{n!}e^{-u}\right]_0^1-R_{n-1}\\
&=\frac1{n!}-R_{n-1}.
\end{aligned}$$

L'identité $e^{-1}=1-R_0$ donne le rang initial. En y substituant successivement $R_{k-1}=1/k!-R_k$, on obtient, pour tout $n\ge0$,

$$\boxed{e^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}+(-1)^{n+1}\int_0^1\frac{(1-u)^n}{n!}e^{-u}\,du.}$$

### Q4
#### Solution

**2. b)** L'intégrande est strictement positif sur $]0,1[$. Sur cet intervalle, $e^{-u}<1$, tandis que l'intégrale de $(1-u)^n$ sur $[0,1]$ vaut $1/(n+1)$. Il vient

$$\boxed{0<R_n<\frac1{(n+1)!}\le\frac1{n!}.}$$

### Q5
#### Solution

**2. c)** Le majorant précédent tend vers zéro. Le reste signé dans la formule de la question 2. a) tend donc vers zéro, d'où

$$\boxed{\lim_{n\to\infty}\sum_{k=0}^n\frac{(-1)^k}{k!}=e^{-1}.}$$

## Partie II

### Q6
#### Solution

**1.** Au tirage de rang $i$, une seule des $N$ boules réalise $X_i=1$. L'indicatrice $X_i$ suit donc une loi de Bernoulli de paramètre $1/N$ :

$$\boxed{\mathbb E(X_i)=\frac1N.}$$

Par linéarité de l'espérance,

$$\boxed{\mathbb E(S_N)=\sum_{i=1}^N\mathbb E(X_i)=1.}$$

### Q7
#### Solution

**2. a)** Les tirages avec remise étant indépendants, les $X_i$, qui dépendent chacun d'un seul tirage, sont indépendants. Ainsi $S_N$ suit la loi binomiale de paramètres $N$ et $1/N$. Pour $0\le k\le N$,

$$\boxed{p(N,k)=\binom Nk\frac1{N^k}\left(1-\frac1N\right)^{N-k}.}$$

Pour $k>N$, **$p(N,k)=0$**. Lorsque $N=1$, $S_1=1$ certainement ; le facteur d'exposant nul dans la formule est un produit vide égal à $1$.

### Q8
#### Solution

**2. b)** Fixons $k$. Pour $N\ge k$,

$$\frac1{N^k}\binom Nk=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac jN\right).$$

Le produit, vide si $k=0$, tend vers $1$. Par I.1.b, $(1-1/N)^{N-k}$ tend vers $e^{-1}$. Ainsi

$$\boxed{\lim_{N\to\infty}p(N,k)=\frac{e^{-1}}{k!}.}$$

## Partie III

### Q9
#### Solution

**1. a)** Seule l'identité fixe tous les éléments de $E_N$. Si une permutation en fixe déjà $N-1$, la seule image disponible pour le dernier élément est lui-même. Ainsi

$$\boxed{F(N,N)=1,\qquad F(N,N-1)=0.}$$

### Q10
#### Solution

**1. b)** Les permutations ayant exactement $k$ points fixes, pour $k$ de $0$ à $N$, forment une partition des $N!$ permutations de $E_N$. Donc

$$\boxed{\sum_{k=0}^N F(N,k)=N!.}$$

### Q11
#### Solution

**2. a)** Notons $\alpha_m=F(m,0)$, avec $\alpha_0=1$. On choisit l'ensemble des $k$ points fixes de $\binom Nk$ façons. La permutation doit ensuite envoyer le complémentaire sur lui-même, sans y fixer aucun point : il y a $\alpha_{N-k}$ choix. Réciproquement, ces deux choix définissent une seule permutation, d'où

$$\boxed{F(N,k)=\binom Nk\alpha_{N-k}\qquad(0\le k\le N).}$$

### Q12
#### Solution

**2. b)** En substituant ce dénombrement dans la somme de la question 1. b), puis en divisant par $N!$, on trouve

$$\boxed{\sum_{k=0}^N\frac{\alpha_{N-k}}{k!(N-k)!}=1.}$$

### Q13
#### Solution

**2. c)** Posons $b_m=\alpha_m/m!$ et $v_m=\sum_{j=0}^m(-1)^j/j!$. La question précédente donne, pour $N\ge1$,

$$b_N=1-\sum_{k=1}^N\frac{b_{N-k}}{k!}.$$

Or, en regroupant les termes selon $s=j+k$,

$$\begin{aligned}
\sum_{k=0}^N\frac{v_{N-k}}{k!}
&=\sum_{k=0}^N\sum_{j=0}^{N-k}\frac{(-1)^j}{j!\,k!}\\
&=\sum_{s=0}^N\frac1{s!}\sum_{j=0}^s\binom sj(-1)^j.
\end{aligned}$$

La somme intérieure vaut $1$ pour $s=0$ et $(1-1)^s=0$ pour $s\ge1$. Les $v_N$ vérifient donc la même récurrence que les $b_N$. Au rang zéro, $b_0=v_0=1$. Si l'égalité est établie aux rangs strictement inférieurs à $N$, les seconds membres de la récurrence coïncident au rang $N$, donc $b_N=v_N$. Par récurrence forte,

$$\boxed{\frac{\alpha_N}{N!}=\sum_{k=0}^N\frac{(-1)^k}{k!}.}$$

### Q14
#### Solution

**2. d)** En appliquant I.2.c à l'expression précédente, on obtient

$$\boxed{\lim_{N\to\infty}\frac{\alpha_N}{N!}=e^{-1}.}$$

## Partie IV

### Q15
#### Solution

**1. a)** Sans remise, les $N!$ ordres des boules sont équiprobables. Si l'on impose $B_i$ au rang $i$, il reste $(N-1)!$ ordres. Par conséquent,

$$\boxed{\mathbb E(Y_i)=\mathbb P(Y_i=1)=\frac1N.}$$

Pour $1\le i<j\le N$, le produit $Y_iY_j$ indique que les deux rangs sont corrects. Il reste alors $(N-2)!$ ordres, donc

$$\boxed{\mathbb E(Y_iY_j)=\frac1{N(N-1)}.}$$

### Q16
#### Solution

**1. b)** En retranchant à l'espérance du produit le produit des espérances, on obtient

$$\boxed{\operatorname{Cov}(Y_i,Y_j)=\frac1{N(N-1)}-\frac1{N^2}=\frac1{N^2(N-1)}.}$$

### Q17
#### Solution

**1. c)** Cette covariance étant strictement positive, **$Y_i$ et $Y_j$ ne sont pas indépendantes** pour $i\ne j$.

### Q18
#### Solution

**2.** La linéarité de l'espérance donne

$$\boxed{\mathbb E(T_N)=N\cdot\frac1N=1.}$$

Chaque $Y_i$ a pour variance $(1/N)(1-1/N)$. En comptant les $\binom N2$ paires d'indices distincts,

$$\begin{aligned}
\operatorname{Var}(T_N)
&=\sum_{i=1}^N\operatorname{Var}(Y_i)+2\sum_{i<j}\operatorname{Cov}(Y_i,Y_j)\\
&=1-\frac1N+2\binom N2\frac1{N^2(N-1)}.
\end{aligned}$$

Le dernier terme vaut $1/N$. Ainsi, pour $N\ge2$,

$$\boxed{\operatorname{Var}(T_N)=1.}$$

### Q19
#### Solution

**3. a)** À l'ordre de tirage correspond la permutation qui associe à chaque rang le numéro de la boule tirée. Ses points fixes sont exactement les rangs comptés par $T_N$. Il en résulte que $q(N,k)=F(N,k)/N!$ pour $0\le k\le N$. Par III.2.a,

$$\boxed{q(N,k)=\frac{\alpha_{N-k}}{k!(N-k)!}\qquad(0\le k\le N).}$$

Pour $k>N$, **$q(N,k)=0$**.

### Q20
#### Solution

**3. b)** Pour $k$ fixé, $N-k$ tend vers l'infini. Par III.2.d,

$$\boxed{\lim_{N\to\infty}q(N,k)=\frac{e^{-1}}{k!}.}$$

C'est la même limite qu'en II.2.b : **les deux nombres de coïncidences convergent en loi vers une loi de Poisson de paramètre $1$**.

## Partie V

### Q21
#### Solution

**1.** La différence entre les sommes de III.2.c aux rangs $n$ et $n-1$, multipliée par $n!$, donne

$$\alpha_n=n\alpha_{n-1}+(-1)^n.$$

Pour $n\ge2$, la même identité au rang $n-1$ donne $(-1)^n=(n-1)\alpha_{n-2}-\alpha_{n-1}$. En substituant,

$$\boxed{\alpha_n=(n-1)(\alpha_{n-1}+\alpha_{n-2})\qquad(n\ge2).}$$

### Q22
#### Solution

**2. a)** Notons $Q(N,k)=q(N,N-k)$. D'après IV.3.a,

$$Q(N,k)=\frac{\alpha_k}{k!(N-k)!}.$$

Comme $\alpha_0=1$ et $\alpha_1=0$,

$$\boxed{Q(N,0)=\frac1{N!},\qquad Q(N,1)=0.}$$

### Q23
#### Solution

**2. b)** Pour $2\le k\le N$, divisons l'identité de V.1 au rang $k$ par $k!(N-k)!$. Le coefficient de $Q(N,k-1)$ est $(k-1)(N-k+1)/k$ ; celui de $Q(N,k-2)$ est $(N-k+1)(N-k+2)/k$. Ainsi

$$\boxed{Q(N,k)=\frac{N-k+1}{k}\Big((k-1)Q(N,k-1)+(N-k+2)Q(N,k-2)\Big).}$$

### Q24
#### Solution

**3.** Pour calculer la liste exacte, on travaille avec les entiers $c_k=N!Q(N,k)$. Ils vérifient la même récurrence, avec $c_0=1$ et $c_1=0$. La division par $k$ y est exacte puisque $c_k$ est un nombre de permutations.

```python
from fractions import Fraction

def valeurs(N):
    c = [0] * (N + 1)
    c[0] = 1
    d = 1
    for k in range(2, N + 1):
        r = N - k + 1
        c[k] = r * ((k - 1) * c[k-1] + (r + 1) * c[k-2]) // k
        d *= k
    for k in range(N + 1):
        c[k] = Fraction(c[k], d)
    return c
```

À la fin de la première boucle, $d=N!$. La liste renvoyée est celle des $Q(N,k)$ dans l'ordre croissant de $k$ ; la lire en sens inverse donne les $q(N,k)$ dans l'ordre croissant du nombre de points fixes. Le calcul des numérateurs et du dénominateur commun demande **$O(N)$ opérations arithmétiques**, sans recalcul de factorielle.

## Bilan

Avec remise, le nombre de coïncidences est binomial. Sans remise, sa loi exacte dépend des nombres de dérangements $\alpha_k$, et deux coïncidences à des rangs distincts sont positivement corrélées. Dans les deux cas, l'espérance vaut $1$ et la probabilité d'exactement $k$ coïncidences tend, à $k$ fixé, vers $e^{-1}/k!$.
