# HEC Option scientifique — Mathématiques II 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L’épreuve du 13 mai 2002 construit un outil d’analyse, la transformée de Laplace, puis l’applique à une file d’attente à un guichet. Les parties I et II portent sur les règles de calcul de la transformée ; la partie III établit son injectivité sur les fonctions continues bornées par un argument probabiliste. La partie IV détermine deux lois distinctes : celle de l’attente avant le service et celle de la durée totale de présence.

Les repères Q1 à Q36 distinguent les sous-questions. On note $\mathbb R_+=[0,+\infty[$ et on réserve souvent $p>0$ à la variable de la transformée.

## Partie I — Définition de l’application $L$

### Q1
#### Solution

**I.1.a)** La fonction nulle appartient à $E$. Pour $f,g\in E$ et $a,b\in\mathbb R$, la fonction $af+bg$ est continue sur $\mathbb R_+$. Pour tout $p>0$,
$$
e^{-pt}|af(t)+bg(t)|
\le |a|e^{-pt}|f(t)|+|b|e^{-pt}|g(t)|.
$$
Le majorant est intégrable sur $\mathbb R_+$. Ainsi **$E$ est un sous-espace vectoriel réel de l’espace des fonctions continues sur $\mathbb R_+$.**

### Q2
#### Solution

**I.1.b)** Si $f$ est continue et bornée en valeur absolue par $M$, alors, pour tout $p>0$,
$$
\int_0^\infty e^{-pt}|f(t)|\,dt\le \frac Mp.
$$
Ainsi **toute fonction continue bornée sur $\mathbb R_+$ appartient à $E$.**

### Q3
#### Solution

**I.2.a)** Pour $f\in E$, l’intégrale définissant $L(f)(p)$ est absolument convergente pour tout $p>0$ et définit donc un réel. Par linéarité de l’intégrale,
$$
\boxed{L(af+bg)=aL(f)+bL(g).}
$$
L’application $L$ est linéaire de $E$ dans l’espace des fonctions de $]0,+\infty[$ dans $\mathbb R$.

### Q4
#### Solution

**I.2.b)** Pour $\lambda\ge0$, la fonction $\varepsilon_\lambda:t\mapsto e^{-\lambda t}$ est continue, comprise entre $0$ et $1$, donc appartient à $E$. L’intégration de $e^{-(p+\lambda)t}$ donne
$$
\boxed{L(\varepsilon_\lambda)(p)=\frac1{p+\lambda}\qquad(p>0).}
$$

### Q5
#### Solution

**I.2.c)** Le produit $\varepsilon_\lambda f$ est continu. Pour $p>0$,
$$
\int_0^\infty e^{-pt}|\varepsilon_\lambda(t)f(t)|\,dt
=\int_0^\infty e^{-(p+\lambda)t}|f(t)|\,dt<\infty.
$$
Ainsi $\varepsilon_\lambda f\in E$ et, par la même identité sans valeurs absolues,
$$
\boxed{L(\varepsilon_\lambda f)(p)=L(f)(p+\lambda).}
$$

### Q6
#### Solution

**I.3)** Puisque $H$ est croissante et de classe $C^1$, sa dérivée est continue et positive ou nulle. Une intégration par parties donne
$$
\int_0^T e^{-pt}H'(t)\,dt
=e^{-pT}H(T)-H(0)+p\int_0^T e^{-pt}H(t)\,dt.
$$
Le premier terme tend vers zéro car $H$ est bornée ; la dernière intégrale converge car $H\in E$. L’intégrande de gauche étant positif ou nul, la convergence est absolue. Ainsi $H'\in E$ et
$$
\boxed{L(H')(p)=pL(H)(p)-H(0).}
$$

## Partie II — Dérivabilité de la fonction $L(f)$

### Q7
#### Solution

**II.1.a)** Fixons $x>0$ et prenons $0<|h|<x/2$. Pour $t>0$, la formule de Taylor à l’ordre un pour l’exponentielle donne
$$
0\le e^{-ht}-1+ht\le \frac{h^2t^2}{2}e^{|h|t}.
$$
Comme $x-|h|\ge x/2$, il vient
$$
\boxed{\left|\frac{e^{-(x+h)t}-e^{-xt}}h+te^{-xt}\right|
\le \frac{|h|}{2}t^2e^{-xt/2}.}
$$
Le théorème des accroissements finis donne également $\left|(e^{-(x+h)t}-e^{-xt})/h\right|\le te^{-xt/2}$.

### Q8
#### Solution

**II.1.b)** Pour $T>0$, en multipliant la majoration précédente par $|f(t)|$ et en intégrant,
$$
\left|\int_0^T\left(\frac{e^{-(x+h)t}-e^{-xt}}h+te^{-xt}\right)f(t)\,dt\right|
\le \frac{|h|}{2}\int_0^T t^2e^{-xt/2}|f(t)|\,dt.
$$
L’intégrale de droite reste bornée quand $T$ varie : $t^2e^{-xt/4}$ est bornée et $\int_0^\infty e^{-xt/4}|f(t)|\,dt$ est finie.

### Q9
#### Solution

**II.1.c)** Plus généralement, $t\mapsto t^mf(t)$ appartient à $E$ pour tout entier $m\ge0$ : pour $p>0$, on utilise la borne de $t^me^{-pt/2}$ et l’intégrabilité de $e^{-pt/2}|f(t)|$. On peut donc faire tendre $T$ vers l’infini en Q8. Le majorant obtenu est une constante finie indépendante de $h$, multipliée par $|h|$. En faisant ensuite tendre $h$ vers zéro,
$$
\boxed{(L(f))'(x)=-\int_0^\infty te^{-xt}f(t)\,dt.}
$$

### Q10
#### Solution

**II.1.d)** La règle de Q9 s’applique à chaque fonction $t\mapsto(-t)^kf(t)$, qui appartient à $E$. Par récurrence, $L(f)$ est indéfiniment dérivable sur $]0,+\infty[$ et
$$
\boxed{(L(f))^{(k)}(x)=(-1)^k\int_0^\infty t^ke^{-xt}f(t)\,dt\qquad(k\ge0).}
$$

## Partie III — Injectivité de l’application $L:f\mapsto L(f)$

### Q11
#### Solution

**III.1.a)** Fixons $x>0$. La somme $S_n=X_1+\cdots+X_n$ de $n\ge1$ exponentielles indépendantes de paramètre $1/x$ a pour densité
$$
s_n(u)=\frac{u^{n-1}e^{-u/x}}{(n-1)!\,x^n}\qquad(u>0),
$$
nulle pour $u<0$, avec prolongement à droite en $0$. En effet, la formule est vraie pour $n=1$ ; la convolution avec la densité de $X_{n+1}$ ramène, pour $u>0$, le calcul de $s_{n+1}(u)$ à
$$
\frac{e^{-u/x}}{(n-1)!\,x^{n+1}}\int_0^u v^{n-1}\,dv
=\frac{u^ne^{-u/x}}{n!\,x^{n+1}}.
$$

### Q12
#### Solution

**III.1.b)** Posons $Y_n=S_n/n$. Sa fonction de répartition en $u$ est celle de $S_n$ en $nu$. Une densité est donc $g_n(u)=n s_n(nu)$, soit, sur $u>0$,
$$
\boxed{g_n(u)=\frac{(n/x)^n}{(n-1)!}\,u^{n-1}e^{-nu/x}.}
$$
On la prend nulle sur $]-\infty,0[$ et continue à droite en $0$.

### Q13
#### Solution

**III.2.a)** Par indépendance, $\mathbb E(Y_n)=x$ et $\operatorname{Var}(Y_n)=x^2/n$. Pour tout $\alpha>0$, l’inégalité de Bienaymé-Tchebychev donne
$$
\mathbb P(|Y_n-x|\ge\alpha)\le\frac{x^2}{n\alpha^2}\longrightarrow0.
$$
Ainsi **$S_n/n$ converge en probabilité vers $x$.**

### Q14
#### Solution

**III.2.b)** Par continuité de $f$ en $x$, pour tout $\varepsilon>0$, on peut choisir $\alpha>0$ tel que $|u-x|\le\alpha$ entraîne $|f(u)-f(x)|<\varepsilon$. Par contraposition,
$$
\mathbb P(|f(Y_n)-f(x)|\ge\varepsilon)
\le \mathbb P(|Y_n-x|>\alpha).
$$

### Q15
#### Solution

**III.2.c)** Le membre de droite de Q14 tend vers zéro par Q13. En particulier,
$$
\boxed{\lim_{n\to\infty}\mathbb P\bigl(|f(S_n/n)-f(x)|>\varepsilon\bigr)=0.}
$$

### Q16
#### Solution

**III.3.a)** Notons $D_n=|f(Y_n)-f(x)|$ et $A_n=\{D_n<\varepsilon\}$. Sur $A_n$, on a $D_n\le\varepsilon$ ; sur son complémentaire, $D_n\le2M$ puisque $|f|\le M$. Ainsi
$$
\boxed{D_n\le\varepsilon\mathbf 1_{A_n}+2M\mathbf 1_{A_n^c}.}
$$

### Q17
#### Solution

**III.3.b)** En prenant les espérances,
$$
\mathbb E(D_n)\le\varepsilon+2M\mathbb P(A_n^c).
$$
Par Q14, le second terme de droite tend vers zéro. La limite supérieure de $\mathbb E(D_n)$ est donc au plus $\varepsilon$ pour tout $\varepsilon>0$. Ainsi $\mathbb E(D_n)\to0$. Comme $|\mathbb E(f(Y_n))-f(x)|\le\mathbb E(D_n)$,
$$
\boxed{\lim_{n\to\infty}\mathbb E\bigl(f(S_n/n)\bigr)=f(x).}
$$

### Q18
#### Solution

**III.4.a)** Le transfert s’applique puisque $f$ est bornée et $g_n$ est une densité. Q12 et Q17 donnent
$$
f(x)=\lim_{n\to\infty}
\frac{(n/x)^n}{(n-1)!}\int_0^\infty u^{n-1}e^{-nu/x}f(u)\,du.
$$
En utilisant Q10 à l’ordre $n-1$ et au point $n/x$, on obtient
$$
\boxed{f(x)=\lim_{n\to\infty}
\frac{(-1)^{n-1}}{(n-1)!}\left(\frac nx\right)^n
(L(f))^{(n-1)}\!\left(\frac nx\right).}
$$

### Q19
#### Solution

**III.4.b)** Si $L(f)=L(g)$, leurs dérivées de tous ordres coïncident sur $]0,+\infty[$. La formule de Q18 entraîne $f(x)=g(x)$ pour chaque $x>0$, puis $f(0)=g(0)$ par continuité à droite. **$L$ est injective sur les fonctions continues bornées de $\mathbb R_+$.**

### Q20
#### Solution

**III.4.c)** Si les transformées coïncident sur $]a,+\infty[$, leurs dérivées y coïncident aussi. Pour tout $x>0$ fixé, $n/x>a$ à partir d’un certain rang. Les suites de Q18 pour $f$ et $g$ sont donc égales à partir de ce rang, et ont même limite. La continuité en zéro achève de nouveau la preuve : **$f=g$ sur $\mathbb R_+$.**

## Partie IV — Étude du régime permanent d’une file d’attente

On note $U_n$ l’attente avant service, $S_n$ la durée du service et $W_n=U_n+S_n$ le temps de présence du client $n$. Les fonctions de répartition de $U_n$ et de $W_n$ sont respectivement $F_n$ et $G_n$. Les taux d’arrivée et de service vérifient $0<\lambda<\mu$.

### Q21
#### Solution

**IV.1)** Le client précédent quitte la poste à $T_{n-1}+W_{n-1}$. Le client $n$ ne doit attendre que si cette date est postérieure à son arrivée $T_n$. Comme $A_n=T_n-T_{n-1}$,
$$
\boxed{U_n=\max(0,W_{n-1}-A_n).}
$$
L’attente est donc nulle si $W_{n-1}\le A_n$, et vaut $W_{n-1}-A_n$ sinon.

### Q22
#### Solution

**IV.2)** La récurrence de Q21 et l’égalité $W_j=U_j+S_j$ montrent que $W_{n-1}$ est déterminée par le passé de la file : pour un départ à vide, $W_1=S_1$, puis seuls les interarrivées et services d’indices au plus $n-1$ interviennent. Ces variables sont indépendantes de $A_n$. Ainsi **$W_{n-1}$ et $A_n$ sont indépendantes.**

### Q23
#### Solution

**IV.3.a)** Fixons $z\ge0$, $h>0$, et posons $B=\{U_n\le z\}$. Par Q21, $B=\{W_{n-1}\le z+A_n\}$. Notons $I_k=\{kh\le A_n<(k+1)h\}$ et $p_k=\mathbb P(I_k)=e^{-\lambda kh}(1-e^{-\lambda h})$. Sur $I_k$, l’événement $B$ impose $W_{n-1}\le z+(k+1)h$. Par indépendance,
$$
\mathbb P(B\cap I_k)\le p_kG_{n-1}(z+(k+1)h).
$$
Pour $0\le a<b\le+\infty$, notons
$$
J_z(a,b)=\int_a^b\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.
$$
Sur la tranche suivante, $G_{n-1}(z+s)\ge G_{n-1}(z+(k+1)h)$. Comme $p_k=e^{\lambda h}p_{k+1}$,
$$
\boxed{\mathbb P(B\cap I_k)\le e^{\lambda h}J_z((k+1)h,(k+2)h).}
$$

### Q24
#### Solution

**IV.3.b)** Sur $I_k$, la condition $W_{n-1}\le z+kh$ suffit pour que $B$ soit réalisé. Ainsi $\mathbb P(B\cap I_k)\ge p_kG_{n-1}(z+kh)$. Pour $k\ge1$, sur la tranche précédente, $G_{n-1}(z+s)\le G_{n-1}(z+kh)$. L’égalité $p_k=e^{-\lambda h}p_{k-1}$ donne donc
$$
\boxed{\mathbb P(B\cap I_k)\ge e^{-\lambda h}J_z((k-1)h,kh).}
$$

### Q25
#### Solution

**IV.3.c)** Les $I_k$, $k\ge0$, partitionnent les valeurs possibles de $A_n$. On somme les majorations à partir de $k=0$ et les minorations à partir de $k=1$, en omettant dans la minoration un terme positif ou nul. Il vient
$$
\boxed{e^{-\lambda h}J_z(0,+\infty)\le F_n(z)\le e^{\lambda h}J_z(h,+\infty).}
$$

### Q26
#### Solution

**IV.4)** Comme $0\le G_{n-1}\le1$, on a $0\le J_z(0,h)\le1-e^{-\lambda h}$. Lorsque $h\downarrow0$, les deux bornes de Q25 tendent donc vers $J_z(0,+\infty)$. Ainsi
$$
\boxed{F_n(z)=\int_0^\infty \lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.}
$$
Pour la relation de service, $U_n$ est indépendante du service $S_n$ du même client. De $W_n=U_n+S_n$ on tire
$$
G_n(z)=\int_0^z \mu e^{-\mu s} F_n(z-s)\,ds.
$$
C’est cette relation, avec $F_n=F$ et $G_n=G$, qui intervient en régime permanent.

### Q27
#### Solution

**IV.5.a)** Désormais les lois ne dépendent plus de $n$. Dans Q26, le changement de variable $t=z+s$ donne
$$
\boxed{F(z)=\lambda e^{\lambda z}
\left(\int_0^\infty e^{-\lambda t}G(t)\,dt-\int_0^z e^{-\lambda t}G(t)\,dt\right).}
$$

### Q28
#### Solution

**IV.5.b)** En $z=0$, Q27 donne $F(0)=\lambda L(G)(\lambda)$. Par remplacement dans la même identité,
$$
\boxed{e^{-\lambda z}F(z)=F(0)-\lambda\int_0^z e^{-\lambda t}G(t)\,dt.}
$$

### Q29
#### Solution

**IV.6.a)** Posons $H(z)=\int_0^z e^{-\lambda t}G(t)\,dt$. Son intégrande est continu et positif ou nul sur $\mathbb R_+$. Ainsi $H$ est de classe $C^1$, croissante, et $0\le H(z)\le1/\lambda$. Comme $H(0)=0$ et $H'=\varepsilon_\lambda G$, Q5 et Q6 donnent
$$
\boxed{pL(H)(p)=L(G)(p+\lambda)\qquad(p>0).}
$$

### Q30
#### Solution

**IV.6.b)** En prenant la transformée de Q28 au point $q>0$, on obtient
$$
L(F)(q+\lambda)=\frac{F(0)}q-\lambda L(H)(q).
$$
On applique Q29 et on pose $p=q+\lambda$ :
$$
\boxed{L(F)(p)=\frac{F(0)}{p-\lambda}-\frac{\lambda}{p-\lambda}L(G)(p)\qquad(p>\lambda).}
$$

### Q31
#### Solution

**IV.7)** La relation de service de Q26 se récrit
$$
G(z)=\mu e^{-\mu z}\int_0^z e^{\mu t}F(t)\,dt.
$$
Par continuité de $F$ sur $\mathbb R_+$, $G$ est de classe $C^1$ sur cette demi-droite, avec dérivée à droite en zéro. Elle est croissante et bornée en tant que fonction de répartition. On a $G(0)=0$ et, par dérivation,
$$
\boxed{G'(z)=-\mu G(z)+\mu F(z).}
$$
En appliquant Q6 et en isolant la transformée de $G$,
$$
\boxed{L(G)(p)=\frac{\mu}{p+\mu}L(F)(p)\qquad(p>0).}
$$

### Q32
#### Solution

**IV.8.a)** Pour $p>\lambda$, la substitution de Q31 dans Q30 donne
$$
\left(p-\lambda+\frac{\lambda\mu}{p+\mu}\right)L(F)(p)=F(0).
$$
Posons $\delta=\mu-\lambda>0$. La parenthèse vaut $p(p+\delta)/(p+\mu)$. Après décomposition en éléments simples,
$$
\boxed{L(F)(p)=\frac{F(0)}{\delta}
\left(\frac{\mu}{p}-\frac{\lambda}{p+\delta}\right).}
$$

### Q33
#### Solution

**IV.8.b)** Par Q4, le membre de droite de Q32 est la transformée de la fonction continue bornée $z\mapsto F(0)(\mu-\lambda e^{-\delta z})/\delta$. La fonction $F$ est elle aussi continue et bornée sur $\mathbb R_+$. L’égalité des transformées pour $p>\lambda$ suffit par Q20 :
$$
\boxed{F(z)=\frac{F(0)}{\delta}\bigl(\mu-\lambda e^{-\delta z}\bigr)\qquad(z\ge0).}
$$

### Q34
#### Solution

**IV.8.c)** La fonction de répartition d’une variable réelle tend vers $1$ en $+\infty$. Comme $\delta>0$, Q33 donne $F(0)\mu/\delta=1$. Ainsi
$$
\boxed{F(z)=1-\frac{\lambda}{\mu}e^{-(\mu-\lambda)z}\qquad(z\ge0).}
$$
Pour $z<0$, $F(z)=0$. En particulier, **la probabilité de ne pas attendre est $F(0)=1-\lambda/\mu$.**

### Q35
#### Solution

**IV.9.a)** En substituant la transformée de $F$ dans Q31 et en utilisant $F(0)=\delta/\mu$, on obtient pour $p>\lambda$
$$
L(G)(p)=\frac{\delta}{p(p+\delta)}
=\frac1p-\frac1{p+\delta}.
$$
Par Q20, $G(z)=1-e^{-\delta z}$ pour $z\ge0$, et $G$ est nulle pour $z<0$. Ainsi, pour la durée totale de présence,
$$
\boxed{W\ \text{suit la loi exponentielle de paramètre }\mu-\lambda.}
$$

### Q36
#### Solution

**IV.9.b)** Les nouveaux paramètres valent $2\lambda$ et $2\mu$. Leur différence double et leur rapport est inchangé. Par Q35, le temps moyen passé dans la poste, initialement $1/(\mu-\lambda)$, devient
$$
\boxed{\mathbb E(W_{\mathrm{nouveau}})=\frac{1}{2(\mu-\lambda)}.}
$$
Il est divisé par deux. Par Q34, **la probabilité d’être servi tout de suite reste égale à $1-\lambda/\mu$.**

## Bilan

La concentration des moyennes d’exponentielles fournit une formule de reconstruction de $f$ à partir de $L(f)$. Dans la file, elle justifie l’identification des lois après résolution des équations transformées. En régime permanent, l’attente avant service possède une masse $1-\lambda/\mu$ en zéro, tandis que la durée totale de présence a une loi exponentielle sans atome.
