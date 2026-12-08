# HEC Générale, économique et technologique — Mathématiques II 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Soit $\varphi$ continue et strictement croissante sur $[a,b]$, avec $\varphi(a)<0<\varphi(b)$. Elle admet un unique zéro $w\in]a,b[$, et le signe de $\varphi(x)$ indique de quel côté de $x$ se trouve $w$.

L'épreuve compare deux façons de resserrer son encadrement : à **précision imposée** (algorithmes $A_p$), puis à **nombre d'évaluations imposé** (algorithmes $B_q$). Les parties I et II préparent le calcul du coût des $A_p$. La dernière page reprend la partie III avec une précision paramétrée par un entier $m$ ; cette variante est traitée après la partie IV, dans l'ordre du document.

## Partie I — Étude d'une fonction

### Q1
#### Solution
**I.1.a — Continuité.** Sur $]0,+\infty[\setminus\{1\}$, la fonction
$$f(x)=\frac{(x+2)(x-1)}{x\ln x}$$
est continue comme quotient de fonctions continues à dénominateur non nul. En $1$, puisque $\ln x\sim x-1$,
$$\lim_{x\to1}f(x)=3=f(1).$$
Ainsi **$f$ est continue sur $]0,+\infty[$**.

### Q2
#### Solution
**I.1.b — Limite en zéro.** Le numérateur tend vers $-2$ et $x\ln x$ tend vers $0$ par valeurs négatives. Donc
$$\boxed{\lim_{x\to0^+}f(x)=+\infty}$$

### Q3
#### Solution
**I.1.c — Limite à l'infini.** Le numérateur est équivalent à $x^2$, donc $f(x)\sim x/\ln x$. Par croissance comparée,
$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q4
#### Solution
**I.2 — Dérivabilité en $1$.** Pour $s\to0$, $s\ne0$, on a
$$\begin{aligned}
f(1+s)&=\frac{3+s}{(1+s)\ln(1+s)/s}\\
&=\frac{3+s}{1+s/2+o(s)}\\
&=3-\frac{s}{2}+o(s).
\end{aligned}$$
Il en résulte que $f$ est dérivable en $1$ et que
$$\boxed{f'(1)=-\tfrac12}$$

### Q5
#### Solution
**I.3.a — Dérivée de $f$.** Pour $x>0$, $x\ne1$, on dérive $f(x)=(x+1-2/x)/\ln x$ :
$$f'(x)=\frac{(x^2+2)\ln x-(x^2+x-2)}{x^2(\ln x)^2}.$$
Le facteur $(x^2+2)/(x^2(\ln x)^2)$ étant strictement positif, **$f'(x)$ a le signe de**
$$\boxed{g(x)=\ln x-\frac{x^2+x-2}{x^2+2}}$$

### Q6
#### Solution
**I.3.b — Dérivée de $g$.** Pour $x>0$,
$$\begin{aligned}
g'(x)&=\frac1x-\frac{-x^2+8x+2}{(x^2+2)^2}\\
&=\frac{x^4+x^3-4x^2-2x+4}{x(x^2+2)^2}.
\end{aligned}$$
Le dénominateur est positif ; **$g'(x)$ a le signe de $h(x)=x^4+x^3-4x^2-2x+4$**.

### Q7
#### Solution
**I.3.c — Factorisation.** Les racines $1$ et $-2$ donnent le facteur $(x-1)(x+2)=x^2+x-2$. La division de $h$ par ce polynôme a pour quotient $x^2-2$ et pour reste zéro. Ainsi
$$\boxed{h(x)=(x-1)(x+2)(x-\sqrt2)(x+\sqrt2)}$$

### Q8
#### Solution
**I.4.a — Variations de $g$.** Sur $]0,+\infty[$, le signe de $g'$ est celui de $(x-1)(x-\sqrt2)$. La fraction soustraite à $\ln x$ dans $g$ tend vers $-1$ en zéro et vers $1$ à l'infini. On obtient :

| $x$ | $0^+$ | | $1$ | | $\sqrt2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\searrow$ | $\frac12\ln 2-\frac{\sqrt2}{4}$ | $\nearrow$ | $+\infty$ |

### Q9
#### Solution
**I.4.b — Zéros de $g$.** Le tableau donne $g(x)<0$ sur $]0,1[\cup]1,\sqrt2]$. Sur $[\sqrt2,+\infty[$, $g$ croît strictement d'une valeur négative à $+\infty$ : elle y admet un unique zéro $t$.

Pour le situer, posons $d(x)=\ln x-2(x-1)/(x+1)$. On a $d(1)=0$ et
$$d'(x)=\frac{(x-1)^2}{x(x+1)^2}>0\qquad(x>1).$$
Ainsi $g(2)=\ln 2-2/3=d(2)>0$. Les zéros de $g$ sont donc **$1$ et $t$**, avec
$$\boxed{\sqrt2<t<2}$$

### Q10
#### Solution
**I.5.a — Variations de $f$.** Hors de $1$, le signe de $f'$ est celui de $g$ ; en $1$, $f'(1)=-1/2$. La relation $g(t)=0$ donne $f(t)=(t^2+2)/t$. D'où :

| $x$ | $0^+$ | | $1$ | | $t$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-1/2$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $3$ | $\searrow$ | $t+2/t$ | $\nearrow$ | $+\infty$ |

**Le minimum est atteint uniquement en $t$.**

### Q11
#### Solution
**I.5.b — Allure de la courbe.** La courbe admet l'asymptote verticale $x=0$. Elle descend, passe par $(1,3)$ avec pour tangente $y=3-(x-1)/2$, puis présente une tangente horizontale au point $(t,t+2/t)$. Elle remonte ensuite vers $+\infty$, en passant par $(2,2/\ln 2)$. Puisque $f(x)/x\to0$, la branche infinie à droite a pour direction l'axe des abscisses, sans asymptote horizontale.

### Q12
#### Solution
**I.6 — Application.** On a $c_p=f(p)$. Comme $t<2$, tous les entiers $p\ge2$ appartiennent à l'intervalle de stricte croissance de $f$. Par conséquent,
$$\boxed{c_{p+1}>c_p\quad(p\ge2)}$$

## Partie II — Étude d'une variable aléatoire

### Q13
#### Solution
**II.1.a — Espérance de $Z$.** Les valeurs de $1$ à $p-2$ ont chacune la probabilité $1/p$ ; la valeur $p-1$ a la probabilité $2/p$. Ainsi
$$\begin{aligned}
\mathbb E(Z)&=\frac1p\left(\sum_{j=1}^{p-1}j+(p-1)\right)\\
&=\frac{(p-1)(p+2)}{2p}.
\end{aligned}$$
On notera cette moyenne **$\mu_p=(p+1)/2-1/p$**.

### Q14
#### Solution
**II.1.b — Variance de $Z$.** De même,
$$\begin{aligned}
\mathbb E(Z^2)&=\frac1p\left(\frac{(p-1)p(2p-1)}6+(p-1)^2\right)\\
&=\frac{(p-1)(2p^2+5p-6)}{6p}.
\end{aligned}$$
En retranchant $\mu_p^2$ et en factorisant :
$$\boxed{\operatorname{Var}(Z)=\frac{(p-1)(p-2)(p^2+3p-6)}{12p^2}}$$
Pour $p=2$, on retrouve $\mathbb E(Z)=1$ et $\operatorname{Var}(Z)=0$, puisque $Z=1$ sûrement.

### Q15
#### Solution
**II.2 — Recherche dans les boîtes.** Si $J$ est le numéro de la boîte contenant l'objet, alors $J$ est uniforme sur $\{1,\ldots,p\}$ et $Y=\min(J,p-1)$. En effet, l'objet dans la dernière boîte est localisé sans l'ouvrir. Les rangs $p-1$ et $p$ donnent donc tous deux $Y=p-1$ ; les autres rangs donnent $Y=J$. Ainsi **$Y$ a la loi de $Z$** et le nombre moyen de boîtes ouvertes est
$$\boxed{\mathbb E(Y)=\mu_p=\frac{(p-1)(p+2)}{2p}}$$

## Partie III — Étude d'un premier type d'algorithme

### Q16
#### Solution
**III.1 — Algorithme $A_p$.** Posons $\Delta=(v-u)/p$ et $x_j=u+j\Delta$ pour $0\le j\le p$. Si l'algorithme s'arrête au test $k$ avec $\varphi(x_k)\ge0$, alors $w\le x_k$. Les tests précédents, ou la borne initiale si $k=1$, assurent $x_{k-1}\le w$. On conserve $[x_{k-1},x_k]$.

Si le dernier test, en $x_{p-1}$, est négatif, alors $x_{p-1}<w\le v$ ; on conserve $[x_{p-1},x_p]$. Dans les deux cas,
$$\boxed{u\le u'\le w\le v'\le v}$$
$$\boxed{v'-u'=\frac{v-u}{p}}$$

### Q17
#### Solution
**III.2.a — Longueur après $i$ applications.** Chaque application divise la longueur par $p$. Par récurrence à partir de $b_0-a_0=b-a$,
$$\boxed{b_i-a_i=\frac{b-a}{p^i}}$$

### Q18
#### Solution
**III.2.b — Nombre d'applications.** Le rang d'arrêt est le premier entier $n$ tel que $p^{-n}<\varepsilon$, soit $n>-\ln\varepsilon/\ln p$. Donc
$$\boxed{n=\left\lfloor-\frac{\ln\varepsilon}{\ln p}\right\rfloor+1
=\left\lfloor1-\frac{\ln\varepsilon}{\ln p}\right\rfloor}$$

### Q19
#### Solution
**III.3.a — Loi du coût d'une application.** Conditionnellement au choix de l'intervalle courant, $w$ est uniforme sur cet intervalle : les décisions précédentes ont exactement restreint $w$ à cet intervalle, à des bornes de probabilité nulle près. Les $p$ sous-intervalles de même longueur ont donc chacun la probabilité conditionnelle $1/p$. Si le rang du sous-intervalle retenu est $j$, le coût est $\min(j,p-1)$. La loi conditionnelle de $Y_i$ est celle de $Y$, indépendamment de l'intervalle courant ; **sa loi non conditionnelle est donc aussi celle de $Y$**.

### Q20
#### Solution
**III.3.b — Coût total moyen.** Notons $V_p(\varepsilon)=\sum_{i=1}^nY_i$ le coût et $\overline V_p(\varepsilon)$ son espérance. Le nombre $n$ est déterministe. Par linéarité de l'espérance,
$$\boxed{\overline V_p(\varepsilon)=\frac{(p-1)(p+2)}{2p}
\left(1+\left\lfloor\frac{\ln(1/\varepsilon)}{\ln p}\right\rfloor\right)}$$

### Q21
#### Solution
**III.3.c — Équivalent à précision élevée.** À $p$ fixé, $n$ diffère de $\ln(1/\varepsilon)/\ln p$ d'une quantité dans $]0,1]$. Comme $\mu_p/\ln p=c_p/2$,
$$\boxed{\overline V_p(\varepsilon)\sim\frac{c_p}{2}\ln(1/\varepsilon)
\qquad(\varepsilon\to0^+)}$$

### Q22
#### Solution
**III.3.d — Choix de $p$.** Dans cette approximation, il faut minimiser $c_p$. D'après I.6, son minimum pour $p$ entier supérieur ou égal à $2$ est atteint uniquement en **$p=2$**. Il s'agit de la dichotomie ; son coût moyen équivalent est $\ln(1/\varepsilon)/\ln 2$.

## Partie IV — Étude d'un second type d'algorithme

### Q23
#### Solution
**IV.1 — Algorithme $B_q$.** Écrivons $L=\beta-\alpha>0$ et $\gamma=\alpha+qL$, où $0<q<1$.

- Si $\varphi(\gamma)\ge0$, alors $w\le\gamma$. On garde $[\alpha,\gamma]$, de longueur $qL$.
- Si $\varphi(\gamma)<0$, alors $w>\gamma$. On garde $[\gamma,\beta]$, de longueur $(1-q)L$.

L'intervalle obtenu contient $w$ et est inclus dans $[\alpha,\beta]$. Sa longueur vérifie
$$\boxed{\beta'-\alpha'\le(\beta-\alpha)\max(q,1-q)}$$
Si $\alpha<w$ initialement, alors $\alpha'<w$ dans les deux cas. Avec la seule hypothèse $\alpha\le w$, on peut toujours affirmer $\alpha'\le w$, mais non l'inégalité stricte si $\alpha=w$.

### Q24
#### Solution
**IV.2.a — Valeurs de $R_q$.** Les deux choix sont possibles puisque $\gamma$ est intérieur à $[\alpha,\beta]$. L'ensemble des longueurs est
$$\boxed{\{qL,(1-q)L\}}$$
Il est réduit à $\{L/2\}$ si $q=1/2$.

### Q25
#### Solution
**IV.2.b — Loi de $R_q$.** Par uniformité de $w$, $\mathbb P(w\le\gamma)=q$. Pour $q\ne1/2$, on a donc
$$\begin{aligned}
\mathbb P(R_q=qL)&=q,\\
\mathbb P(R_q=(1-q)L)&=1-q.
\end{aligned}$$
Pour $q=1/2$, **$\mathbb P(R_q=L/2)=1$**.

### Q26
#### Solution
**IV.2.c — Espérance.** En pondérant chaque longueur par la probabilité du côté correspondant, on obtient, pour tout $q\in]0,1[$,
$$\boxed{\mathbb E(R_q)=L\bigl(q^2+(1-q)^2\bigr)=(2q^2-2q+1)L}$$

### Q27
#### Solution
**IV.2.d — Variance.** Si $q\ne1/2$, $R_q=(1-q)L+(2q-1)L\,\mathbf1_{\{w\le\gamma\}}$. L'indicatrice est de variance $q(1-q)$, d'où
$$\boxed{\operatorname{Var}(R_q)=L^2q(1-q)(2q-1)^2}$$
Si $q=1/2$, la longueur est constante et sa variance est nulle, en accord avec la formule.

### Q28
#### Solution
**IV.3.a — Loi des $X_i$.** Fixons un historique des $i-1$ premières décisions. Il correspond à un intervalle déterminé sur lequel $w$ est conditionnellement uniforme. La partie gauche en occupe la fraction $q$. Ainsi, sachant tout historique,
$$\mathbb P(X_i=1\mid\text{historique})=q.$$
Il s'ensuit que **chaque $X_i$ suit la loi de Bernoulli de paramètre $q$**. De plus, la formule des probabilités composées donne, pour toute suite de $N$ décisions dont $k$ choix à gauche, la probabilité $q^k(1-q)^{N-k}$. Les $X_i$ sont donc mutuellement indépendantes.

### Q29
#### Solution
**IV.3.b — Loi de la somme.** La somme $S_N$ de $N$ variables de Bernoulli indépendantes de paramètre $q$ suit la loi
$$\boxed{S_N\sim\mathcal B(N,q)}$$

### Q30
#### Solution
**IV.3.c — Loi de la longueur finale.** Posons $L_0=b-a$. Chacun des $k$ choix à gauche multiplie la longueur par $q$, chacun des $N-k$ choix à droite par $1-q$. Ainsi, sur $\{S_N=k\}$,
$$\boxed{T_q=L_0q^k(1-q)^{N-k}}$$
Lorsque $q\ne1/2$, les $N+1$ valeurs ainsi obtenues pour $0\le k\le N$ sont distinctes, car le rapport de deux valeurs consécutives est $q/(1-q)\ne1$. Elles constituent le support de $T_q$, avec
$$\boxed{\mathbb P\bigl(T_q=L_0q^k(1-q)^{N-k}\bigr)=\binom Nk q^k(1-q)^{N-k}}$$
Lorsque $q=1/2$, l'unique valeur est **$L_0/2^N$**, de probabilité $1$.

### Q31
#### Solution
**IV.3.d — Espérance et variance de $T_q$.** Pour $q\ne1/2$ et $r\in\{1,2\}$, la formule du binôme donne
$$\begin{aligned}
\mathbb E(T_q^r)&=L_0^r\sum_{k=0}^N\binom Nk(q^{r+1})^k\bigl((1-q)^{r+1}\bigr)^{N-k}\\
&=L_0^r\bigl(q^{r+1}+(1-q)^{r+1}\bigr)^N .
\end{aligned}$$
D'où
$$\boxed{\mathbb E(T_q)=L_0\bigl(q^2+(1-q)^2\bigr)^N}$$
$$\boxed{\operatorname{Var}(T_q)=L_0^2\left[\bigl(q^3+(1-q)^3\bigr)^N-\bigl(q^2+(1-q)^2\bigr)^{2N}\right]}$$
Pour $q=1/2$, ces expressions donnent bien $L_0/2^N$ et $0$.

### Q32
#### Solution
**IV.4 — Comparaison des $B_q$.** Puisque
$$q^2+(1-q)^2=\tfrac12+2(q-\tfrac12)^2,$$
cette quantité, et donc sa puissance $N$, est minimale uniquement pour **$q=1/2$**. La dichotomie minimise la longueur moyenne après $N$ évaluations parmi les $B_q$. La longueur optimale, $(b-a)/2^N$, est de plus obtenue **pour toute position de $w$**.

## Reprise de la partie III — Précision $(b-a)/m$ (page 5/5)

### Q33
#### Solution
**2.a — Longueur après $i$ applications.** Pour $m$ entier, $m\ge2$, le seuil d'arrêt change, mais non l'algorithme $A_p$. La division par $p$ à chaque étape donne
$$\boxed{b_i-a_i=(b-a)p^{-i}}$$

### Q34
#### Solution
**2.b — Rang d'arrêt.** La longueur doit être strictement inférieure à $(b-a)/m$, soit $p^n>m$. Le premier tel entier est
$$\boxed{n=1+\left\lfloor\frac{\ln m}{\ln p}\right\rfloor}$$

### Q35
#### Solution
**3.a — Loi de $Y_i$.** Sachant l'intervalle obtenu avant l'étape $i$, ses $p$ enfants de longueurs égales sont équiprobables. Leur rang $J$ est uniforme et $Y_i=\min(J,p-1)$, aux bornes de probabilité nulle près. Ainsi **$Y_i$ suit la loi de $Y$ de II.2**.

### Q36
#### Solution
**3.b — Coût moyen.** En notant ici $\overline V_p(m)$ l'espérance du coût pour le seuil $(b-a)/m$, on a, par linéarité,
$$\boxed{\overline V_p(m)=\mu_p\left(1+\left\lfloor\frac{\ln m}{\ln p}\right\rfloor\right)}$$

### Q37
#### Solution
**3.c — Cas $p\ge m+1$.** Une seule application suffit puisque $p>m$. Il en résulte
$$\boxed{\overline V_p(m)=\frac{p+1}{2}-\frac1p}$$
En particulier,
$$\overline V_{p+1}(m)-\overline V_p(m)=\frac12+\frac1{p(p+1)}>0.$$
Sur cette plage, $\overline V_p(m)\ge\overline V_{m+1}(m)$, avec égalité uniquement pour $p=m+1$.

### Q38
#### Solution
**3.d — Localisation de l'optimum.** Aucun $p>m+1$ n'améliore le choix $m+1$. Le minimum est donc atteint et **tout minimiseur appartient à $\{2,\ldots,m+1\}$**.

### Q39
#### Solution
**4.a — Les deux choix extrêmes.** Pour $p=2$, chaque étape coûte une évaluation. Pour $p=m+1$, il n'y a qu'une étape. Par conséquent,
$$\boxed{\overline V_2(m)=1+\left\lfloor\frac{\ln m}{\ln2}\right\rfloor}$$
$$\boxed{\overline V_{m+1}(m)=\frac{m(m+3)}{2(m+1)}}$$

### Q40
#### Solution
**4.b — Comparaison pour $2\le m\le6$.** La substitution dans les deux expressions donne :

| $m$ | $\overline V_2(m)$ | $\overline V_{m+1}(m)$ | $\overline V_2(m)-\overline V_{m+1}(m)$ | Signe |
|---|---:|---:|---:|:---:|
| $2$ | $2$ | $5/3$ | $1/3$ | $+$ |
| $3$ | $2$ | $9/4$ | $-1/4$ | $-$ |
| $4$ | $3$ | $14/5$ | $1/5$ | $+$ |
| $5$ | $3$ | $10/3$ | $-1/3$ | $-$ |
| $6$ | $3$ | $27/7$ | $-6/7$ | $-$ |

### Q41
#### Solution
**4.c — Comparaison pour $m$ grand.** On a $\overline V_2(m)\sim\ln m/\ln 2$ et $\overline V_{m+1}(m)\sim m/2$. Le rapport du premier coût au second tend vers zéro ; ainsi **$\overline V_2(m)<\overline V_{m+1}(m)$ pour $m$ suffisamment grand**.

### Q42
#### Solution
**5.a — Partie entière.** Pour $x>0$, on a $x-1<\lfloor x\rfloor\le x$. En divisant par $x$ puis en passant à la limite,
$$\boxed{\lim_{x\to+\infty}\frac{\lfloor x\rfloor}{x}=1}$$

### Q43
#### Solution
**5.b — Coefficient asymptotique.** À $p$ fixé, $\ln m/\ln p\to+\infty$. Le résultat précédent appliqué à la formule de 3.b donne
$$\boxed{\lim_{m\to+\infty}\frac{\overline V_p(m)}{\ln m}
=\frac{\mu_p}{\ln p}=\frac{c_p}{2}}$$

### Q44
#### Solution
**5.c — Comparaison des $A_p$.** Pour tout $p\ge3$ fixé, la différence $(\overline V_p(m)-\overline V_2(m))/\ln m$ tend vers $(c_p-c_2)/2>0$ d'après I.6. On peut même choisir le seuil en $m$ indépendamment de $p\ge3$. En effet, la formule exacte de 3.b donne
$$\begin{aligned}
\overline V_p(m)&>\tfrac12c_3\ln m &&(p\ge3),\\
\overline V_2(m)&\le1+\tfrac12c_2\ln m .
\end{aligned}$$
Dès que $(c_3-c_2)\ln m>2$, **$A_2$ est donc strictement meilleur en moyenne que tout $A_p$ avec $p\ge3$**.

## Bilan

Pour $A_p$, le nombre d'étapes est fixé par la précision, mais leur coût est aléatoire. La constante à minimiser est le **coût moyen d'une étape divisé par $\ln p$**, soit $c_p/2$ ; son minimum correspond à $p=2$. Les parties entières peuvent modifier le classement à précision modeste.

Pour $B_q$, chaque étape coûte exactement une évaluation, mais la longueur conservée est en général aléatoire. Son espérance après $N$ étapes est minimale en $q=1/2$. Les deux critères conduisent ainsi à la **dichotomie**, dans leurs familles respectives.
