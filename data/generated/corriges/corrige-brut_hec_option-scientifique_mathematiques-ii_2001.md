# HEC Option scientifique — Mathématiques II 2001 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L’épreuve du 9 mai 2001 étudie le risque de déficit d’une compagnie d’assurance. Les délais $A_i$ entre sinistres sont exponentiels d’espérance $1$, les coûts $C_i$ sont exponentiels d’espérance $c>0$, et toutes ces variables sont indépendantes. On pose $T_0=0$ et $T_n=\sum_{i=1}^n A_i$.

La partie I détermine la loi du nombre de sinistres à une date donnée. La partie II calcule le risque sur les deux premiers sinistres. Les parties III et IV étudient le risque sur un horizon illimité, selon la position de $c$ par rapport au taux de prime $r$. Les repères Q1 à Q38 détaillent les 19 questions principales en conservant leurs subdivisions.

## Partie I — Étude d’une variable aléatoire

### Q1
#### Solution

**I.1.** Chaque $A_i$ a pour espérance et variance $1$. Par linéarité de l’espérance et par indépendance pour la variance, on obtient, y compris pour $T_0=0$ :

$$\boxed{\bigl(\mathbb E(T_n),\operatorname{Var}(T_n)\bigr)=(n,n).}$$

### Q2
#### Solution

**I.2 a)** Si $T_n\le t<n$, alors $|T_n-n|=n-T_n\ge n-t$. Ainsi :

$$\boxed{\{T_n\le t\}\subseteq\{|T_n-n|\ge n-t\}.}$$

De même, $T_n<t$ entraîne $|T_n-n|>n-t$.

### Q3
#### Solution

**I.2 b)** Pour $n>t$, l’inégalité de Bienaymé-Tchebychev donne
$$0\le\mathbb P(T_n\le t)\le\frac{n}{(n-t)^2}.$$
À $t$ fixé, le majorant tend vers zéro. Donc $\boxed{\lim_{n\to\infty}\mathbb P(T_n\le t)=0}$.

### Q4
#### Solution

**I.2 c)** Comme les $T_n$ sont croissants, les événements $\{T_n\le t\}$ sont décroissants. Par continuité décroissante de la probabilité et d’après Q3 :
$$\boxed{\mathbb P\left(\bigcap_{n\ge1}\{T_n\le t\}\right)=0.}$$

### Q5
#### Solution

**I.3.** Notons $D_t=\bigcap_{n\ge1}\{T_n\le t\}$. Pour $k\ge1$,
$$\{N(t)=k\}=\{T_k\le t<T_{k+1}\}.$$
D’après la convention en cas d’infinité d’arrivées,
$$\{N(t)=0\}=\{T_1>t\}\cup D_t.$$
Ces événements sont mesurables. Comme $N(t)$ est à valeurs dans $\mathbb N$, c’est une variable aléatoire réelle. L’événement $D_t$ étant négligeable,
$$\boxed{\mathbb P(N(t)=0)=\mathbb P(T_1>t)=e^{-t}.}$$

### Q6
#### Solution

**I.4 a)** Somme de $n$ exponentielles indépendantes de taux $1$, **$T_n$ suit la loi gamma de forme $n$ et de taux $1$**. Une densité, nulle pour $s\le0$, est donnée pour $s>0$ par
$$p_n(s)=\frac{s^{n-1}}{(n-1)!}e^{-s}.$$

### Q7
#### Solution

**I.4 b)** La formule de Taylor avec reste intégral pour l’exponentielle entre $0$ et $t$, multipliée par $e^{-t}$, donne
$$1=e^{-t}\sum_{k=0}^n\frac{t^k}{k!}
   +e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du.$$
Par le changement de variable $s=t-u$, le dernier terme est l’intégrale de $p_{n+1}$ sur $[0,t]$, soit $\mathbb P(T_{n+1}\le t)$. Or, hors de $D_t$, avoir au plus $n$ arrivées signifie que $T_{n+1}>t$. Il vient
$$\boxed{\mathbb P(N(t)\le n)=e^{-t}\sum_{k=0}^n\frac{t^k}{k!}.}$$

### Q8
#### Solution

**I.4 c)** Pour $t>0$, en soustrayant deux valeurs successives de la fonction de répartition et en utilisant Q5 au rang zéro, on obtient
$$\mathbb P(N(t)=n)=e^{-t}\frac{t^n}{n!}\qquad(n\in\mathbb N).$$
Ainsi $\boxed{N(t)\sim\operatorname{Poisson}(t)}$. Pour $t=0$, $N(0)=0$ presque sûrement, ce qui est la loi de Poisson de paramètre nul par convention.

## Partie II — Étude de la probabilité d’être en déficit après le premier ou le second sinistre

Posons $d=c+r$, $L_i=C_i-rA_i$, $S_0=0$ et $S_n=\sum_{i=1}^n L_i$. Les $L_i$ sont indépendantes et de même loi. Avec un capital initial $a$, on a $K(T_n)=a-S_n$.

### Q9
#### Solution

**II.1 a)** Pour $x<0$, $\mathbb P(-rA_1\le x)=\mathbb P(A_1\ge -x/r)=e^{x/r}$. Pour $x\ge0$, cette probabilité vaut $1$. Une densité est donc
$$\boxed{p_{-rA_1}(x)=\frac1r e^{x/r}\mathbf 1_{\{x<0\}}.}$$

### Q10
#### Solution

**II.1 b)** Par indépendance de $C_1$ et $-rA_1$, la convolution de leurs densités donne
$$f(x)=\frac{e^{x/r}}{cr}\int_{\max(0,x)}^\infty e^{-u(1/c+1/r)}\,du.$$
On obtient la densité continue demandée :
$$f(x)=\frac1d
\begin{cases}
e^{x/r},&x<0,\\
e^{-x/c},&x\ge0.
\end{cases}$$

### Q11
#### Solution

**II.1 c)** En intégrant $f$ à gauche pour $x<0$, et en calculant la queue à droite pour $x\ge0$, on trouve
$$F(x)=
\begin{cases}
\dfrac r d e^{x/r},&x<0,\\
1-\dfrac c d e^{-x/c},&x\ge0.
\end{cases}$$
Notons $\overline F=1-F$. Puisque $K(T_1)=a-L_1$, **la probabilité de déficit au premier sinistre** vaut
$$\mathbb P(K(T_1)<0)=\overline F(a)=
\begin{cases}
1-\dfrac r d e^{a/r},&a<0,\\
\dfrac c d e^{-a/c},&a\ge0.
\end{cases}$$

### Q12
#### Solution

**II.2 a)** Avec $g(x)=\mathbb P(L_1\le x,\ L_1+L_2\le a)$, l’accroissement $g(x+h)-g(x)$ est la probabilité de $\{x<L_1\le x+h,\ L_2\le a-L_1\}$. Sur cette tranche, $a-x-h\le a-L_1\le a-x$. En remplaçant le seuil de $L_2$ par ces deux bornes et en utilisant l’indépendance, on obtient, pour $\Delta F=F(x+h)-F(x)$ :
$$\boxed{\Delta F\,F(a-x-h)\le g(x+h)-g(x)\le\Delta F\,F(a-x).}$$

### Q13
#### Solution

**II.2 b)** Divisons l’encadrement par $h>0$. Comme $F'=f$ et que $F$ est continue, les deux bornes tendent vers $f(x)F(a-x)$ lorsque $h\downarrow0$. Ainsi
$$\boxed{g'_+(x)=f(x)F(a-x).}$$
L’énoncé admet que cette expression donne aussi $g'(x)$.

### Q14
#### Solution

**II.3 a)** Les événements $E_m=\{-m<L_1\le a,\ L_1+L_2\le a\}$ croissent avec $m$. Leur réunion est $E=\{L_1\le a,\ L_1+L_2\le a\}$ puisque $L_1$ est réelle. Par continuité croissante,
$$\boxed{\mathbb P(E)=\lim_{m\to\infty}\mathbb P(E_m).}$$

### Q15
#### Solution

**II.3 b)** Pour $-m<a$, on a $\mathbb P(E_m)=g(a)-g(-m)$. La dérivée admise en Q13 est continue, donc
$$g(a)-g(-m)=\int_{-m}^a f(x)F(a-x)\,dx.$$
L’intégrande est compris entre $0$ et $f(x)$. Par passage à la limite,
$$\boxed{\mathbb P(E)=\int_{-\infty}^a f(x)F(a-x)\,dx.}$$

### Q16
#### Solution

**II.3 c)** Notons $p_{12}(a)=\mathbb P(\{K(T_1)<0\}\cup\{K(T_2)<0\})$. L’événement complémentaire est $E$ : les deux pertes cumulées $L_1$ et $L_1+L_2$ sont au plus égales à $a$. Donc
$$\boxed{p_{12}(a)=1-\int_{-\infty}^a f(x)F(a-x)\,dx.}$$
En décomposant $1$ en $\overline F(a)+\int_{-\infty}^a f(x)\,dx$, il vient aussi
$$\boxed{p_{12}(a)=\overline F(a)+\int_{-\infty}^a f(x)\overline F(a-x)\,dx.}$$

### Q17
#### Solution

**II.4.** Si $a\ge0$ et $x\le a$, alors $\overline F(a-x)=(c/d)e^{-(a-x)/c}$. Après factorisation de $(c/d)e^{-a/c}$ dans la seconde formule de Q16, l’intégrale à calculer est
$$\begin{aligned}
\int_{-\infty}^a f(x)e^{x/c}\,dx
&=\frac1d\int_{-\infty}^0 e^{(1/r+1/c)x}\,dx+\frac1d\int_0^a dx\\
&=\frac{cr}{d^2}+\frac a d.
\end{aligned}$$
Par conséquent,
$$\boxed{p_{12}(a)=\frac{c}{c+r}\left(1+\frac{a}{c+r}+\frac{cr}{(c+r)^2}\right)e^{-a/c}.}$$

## Partie III — Étude de la probabilité d’être en déficit au cours du temps : deux premiers cas

La probabilité $\Pi(a)$ concerne la réunion des déficits aux rangs $n\ge0$, le rang zéro correspondant au capital initial. Ainsi $\Pi(a)=1$ si $a<0$.

### Q18
#### Solution

**III.1.** Si $a\le b$, alors $K_b(T_n)=K_a(T_n)+b-a$ pour tout $n$. Un déficit à partir de $b$ implique donc un déficit au même rang à partir de $a$. Par inclusion, $\Pi(b)\le\Pi(a)$ : **$\Pi$ est décroissante au sens large.**

### Q19
#### Solution

**III.2.** Pour tout réel $a$, les événements de déficit au premier sinistre, puis à l’un des deux premiers, puis à un rang quelconque sont emboîtés. Ainsi
$$\boxed{\Pi(a)\ge p_{12}(a)\ge\overline F(a),}$$
où Q16 donne $p_{12}(a)$ pour tout $a$. Pour $a\ge0$, la borne la plus forte ainsi obtenue est
$$\Pi(a)\ge\frac c d e^{-a/c}\left(1+\frac a d+\frac{cr}{d^2}\right).$$
Pour $a<0$, le déficit initial donne déjà la valeur exacte $1$.

### Q20
#### Solution

**III.3.** Pour $a\ge0$, une première perte nette $L_1>a$ cause immédiatement le déficit. Pour une première perte de valeur $x\le a$, le capital devient $a-x$ ; les couples $(A_i,C_i)$ suivants, indépendants du premier et de même loi, décrivent une nouvelle évolution à partir de ce capital. La probabilité de déficit ultérieur est donc $\Pi(a-x)$. Cette décomposition explique l’équation admise
$$\boxed{\Pi(a)=\overline F(a)+\int_{-\infty}^a f(x)\Pi(a-x)\,dx.}$$

### Q21
#### Solution

**III.4 a)** Comme $\mathbb E(L_i)=c-r$, on a
$$\boxed{\mathbb E(K_a(T_n))=a+n(r-c).}$$
La limite est $-\infty$ si $c>r$, $a$ si $c=r$ et $+\infty$ si $c<r$.

### Q22
#### Solution

**III.4 b)** L’indépendance donne $\operatorname{Var}(L_i)=c^2+r^2$. Les $L_i$ étant elles-mêmes indépendantes et $a$ étant constant,
$$\boxed{\operatorname{Var}(K_a(T_n))=n(c^2+r^2).}$$

### Q23
#### Solution

**III.5 a)** Supposons $c>r$ et $n>a/(c-r)$. La moyenne $m_n=a+n(r-c)$ est strictement négative. Si $K_a(T_n)\ge0$, alors $|K_a(T_n)-m_n|\ge -m_n$. En appliquant Bienaymé-Tchebychev, puis en passant au complémentaire, on obtient
$$\boxed{\mathbb P(K_a(T_n)<0)\ge1-\frac{n(c^2+r^2)}{(a+nr-nc)^2}.}$$

### Q24
#### Solution

**III.5 b)** Le terme soustrait à $1$ dans Q23 tend vers zéro. Or $\Pi(a)\ge\mathbb P(K_a(T_n)<0)$ pour chaque $n$. On en déduit $\boxed{\Pi(a)=1}$.

### Q25
#### Solution

**III.6 a)** Supposons $c=r$. Les variables $-L_i$ sont indépendantes, de même loi, centrées et de variance $\sigma^2=2r^2$. Le théorème central limite donne la convergence en loi de $(K_a(T_n)-a)/(\sigma\sqrt n)$ vers la loi normale centrée réduite. Sa fonction de répartition $\Phi$ étant continue, pour tout $y\in\mathbb R$ :
$$\boxed{\lim_{n\to\infty}\mathbb P(K_a(T_n)\le a+y\sqrt n)=\Phi\left(\frac{y}{r\sqrt2}\right).}$$

### Q26
#### Solution

**III.6 b)** Pour $y>0$ et $n>(a/y)^2$, on a $a-y\sqrt n<0<a+y\sqrt n$. Les inclusions entre événements donnent
$$\mathbb P(K_a(T_n)\le a-y\sqrt n)
\le\mathbb P(K_a(T_n)<0)
\le\mathbb P(K_a(T_n)\le a+y\sqrt n).$$
Les choix de bornes strictes ou larges aux seuils extérieurs ne changent pas ces probabilités : $K_a(T_n)$ a une densité pour $n\ge1$.

### Q27
#### Solution

**III.6 c)** D’après Q25 et Q26, la limite inférieure des probabilités de déficit au rang $n$ est au moins $\Phi(-y/\sigma)$, et leur limite supérieure au plus $\Phi(y/\sigma)$. Faisons tendre $y$ vers $0$ :
$$\boxed{\lim_{n\to\infty}\mathbb P(K_a(T_n)<0)=\tfrac12.}$$
Par inclusion, **$\Pi(a)\ge1/2$ pour tout $a\ge0$**. On a même une inégalité stricte : en reportant cette minoration dans Q20, on trouve $\Pi(a)\ge \overline F(a)+F(a)/2>1/2$.

## Partie IV — Étude de la probabilité d’être en déficit au cours du temps : le dernier cas

On suppose désormais $c<r$ et l’on étudie $\Pi$ sur $[0,+\infty[$.

### Q28
#### Solution

**IV.1 a)** Au rang $n=0$, la minoration est $\Pi(a)\ge(c/d)e^{-a/c}$, établie en Q19. Supposons la minoration demandée vraie au rang $n$ pour tout capital positif ou nul. Dans Q20, conservons seulement l’intégrale sur $[0,a]$ et appliquons l’hypothèse à $a-x$. Il vient
$$\Pi(a)\ge\frac c d e^{-a/c}\left(1+\frac1d\sum_{k=0}^n
\int_0^a\frac{(a-x)^k}{k!d^k}\,dx\right).$$
L’intégrale de $(a-x)^k$ vaut $a^{k+1}/(k+1)$. La somme obtenue porte donc sur les rangs $1$ à $n+1$, auxquels s’ajoute le terme constant. La récurrence établit
$$\boxed{\Pi(a)\ge\frac c d e^{-a/c}\sum_{k=0}^n\frac{a^k}{k!d^k}\qquad(n\ge0).}$$

### Q29
#### Solution

**IV.1 b)** À $a$ fixé, la somme tend vers $e^{a/d}$. Puisque $1/c-1/d=r/(cd)$,
$$\boxed{\Pi(a)\ge\frac{c}{c+r}\exp\left(-\frac{ar}{c(c+r)}\right).}$$

### Q30
#### Solution

**IV.2 a)** Pour $0\le\lambda<1/c$, l’intégration des densités exponentielles donne
$$\begin{aligned}
\mathbb E(e^{\lambda C_1})&=\frac1c\int_0^\infty e^{-(1/c-\lambda)u}\,du=\frac1{1-c\lambda},\\
\mathbb E(e^{-\lambda rA_1})&=\int_0^\infty e^{-(1+r\lambda)u}\,du=\frac1{1+r\lambda}.
\end{aligned}$$
Ces intégrales sont finies. Par indépendance,
$$\boxed{\mathbb E(e^{\lambda L_1})=\frac1{(1+r\lambda)(1-c\lambda)}.}$$

### Q31
#### Solution

**IV.2 b)** Comme $e^{\lambda S_n}=\prod_{k=1}^n e^{\lambda L_k}$ est un produit de variables indépendantes de même espérance finie,
$$\boxed{\mathbb E(e^{\lambda S_n})=\frac1{(1+r\lambda)^n(1-c\lambda)^n}.}$$

### Q32
#### Solution

**IV.3 a)** Pour $0<\lambda<1/c$, la croissance de l’exponentielle puis l’inégalité de Markov donnent
$$\boxed{\mathbb P(S_n>a)\le e^{-\lambda a}\mathbb E(e^{\lambda S_n}).}$$
Pour $\lambda=0$, la majoration est simplement $\mathbb P(S_n>a)\le1$.

### Q33
#### Solution

**IV.3 b)** Posons $\rho=1/c-1/r>0$. Si $0<\lambda<\rho$, alors
$$(1+r\lambda)(1-c\lambda)=1+cr\lambda(\rho-\lambda)>1.$$
Les espérances de Q31 forment donc une suite géométrique de raison strictement inférieure à $1$. La sous-additivité de la probabilité et Q32 donnent
$$\begin{aligned}
\mathbb P\left(\bigcup_{n\ge1}\{S_n>a\}\right)
&\le e^{-\lambda a}\sum_{n=1}^\infty\frac1{(1+r\lambda)^n(1-c\lambda)^n}\\
&=\frac{e^{-\lambda a}}{cr\lambda(\rho-\lambda)}.
\end{aligned}$$

### Q34
#### Solution

**IV.4 i)** Pour $a\ge0$, le capital initial n’est pas déficitaire et $K_a(T_n)<0$ équivaut à $S_n>a$. Le membre de gauche de Q33 est donc $\Pi(a)$. Fixons $\lambda\in]0,\rho[$ : le majorant tend vers zéro lorsque $a$ tend vers $+\infty$. Ainsi $\boxed{\lim_{a\to+\infty}\Pi(a)=0}$.

### Q35
#### Solution

**IV.4 ii)** Pour $0<\lambda<\rho$, choisissons $\mu\in]\lambda,\rho[$. Appliquée à $\mu$, la borne de Q33 donne
$$0\le e^{\lambda a}\Pi(a)\le\frac{e^{-(\mu-\lambda)a}}{cr\mu(\rho-\mu)}.$$
Le dernier terme tend vers zéro ; en particulier $\boxed{\Pi(a)<e^{-\lambda a}}$ pour tout $a$ assez grand.

### Q36
#### Solution

**IV.5 a)** Si $\psi$ est identiquement nulle, le résultat est immédiat. Sinon, choisissons $b\ge0$ tel que $|\psi(b)|>0$. Comme $\psi$ tend vers zéro, il existe $B>b$ tel que $|\psi(t)|<|\psi(b)|$ pour $t\ge B$. Sur le segment $[0,B]$, la fonction continue $|\psi|$ atteint son maximum, au moins égal à $|\psi(b)|$. **Ce maximum est global.**

### Q37
#### Solution

**IV.5 b)** La différence $u=\Pi_1-\Pi_2$ est continue, de limite nulle en $+\infty$, et vérifie
$$u(a)=\int_{-\infty}^a f(x)u(a-x)\,dx.$$
D’après Q36, il existe $b\ge0$ tel que $M=\max_{a\ge0}|u(a)|=|u(b)|$. En évaluant l’équation en $b$ et en prenant les valeurs absolues, on a $M\le M F(b)$. Or $\overline F(b)=(c/d)e^{-b/c}>0$, donc $F(b)<1$. Il faut que $M=0$ : $\boxed{\Pi_1=\Pi_2\text{ sur }\mathbb R_+.}$

### Q38
#### Solution

**IV.5 c)** Vérifions l’équation de Q20 pour $h(a)=k e^{-\rho a}$. Comme $\rho+1/r=1/c$ et $\rho-1/c=-1/r$, pour $a\ge0$ on a
$$\begin{aligned}
\int_{-\infty}^a f(x)e^{\rho x}\,dx
&=\frac1d\int_{-\infty}^0 e^{x/c}\,dx+\frac1d\int_0^a e^{-x/r}\,dx\\
&=1-\frac r d e^{-a/r}.
\end{aligned}$$
Le membre de droite de l’équation, avec $h$ à la place de $\Pi$, vaut donc
$$k e^{-\rho a}+\frac{c-kr}{d}e^{-a/c}.$$
Pour $k=c/r$, il est égal à $h(a)$. Cette solution est continue et de limite nulle, propriétés également vérifiées par $\Pi$ d’après l’énoncé et Q34. L’unicité de Q37 donne
$$\boxed{\Pi(a)=\frac c r\exp\left[-a\left(\frac1c-\frac1r\right)\right]\qquad(c<r,\ a\ge0).}$$

## Bilan

La loi du comptage est une loi de Poisson, mais c’est le franchissement du seuil $a$ par les pertes cumulées $S_n$ qui décide du déficit. Pour $a\ge0$, la ruine est certaine si $c>r$. Si $c=r$, la probabilité de déficit **au rang $n$** tend vers $1/2$, d’où la minoration demandée pour la probabilité de ruine. Si $c<r$, cette dernière est donnée exactement par Q38. Pour $a<0$, elle vaut toujours $1$ à cause du rang zéro.
