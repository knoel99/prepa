# HEC Option scientifique — Mathématiques II 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Parmi $n$ offres indépendantes et de même loi, on accepte la première qui atteint le seuil fixé pour sa date. Si les $n-1$ premières sont refusées, la dernière est imposée. On compare les stratégies par l'espérance $g_n$ du gain $G_n$. Le préliminaire étudie une suite numérique ; la partie I traite des offres sur une grille discrète et la partie II des offres uniformes sur $[0,1]$.

## Préliminaire

### Q1
#### Solution

**1.a.** Le premier terme est $u_1=1/2$. On affiche ce terme avant d'appliquer la récurrence.

```pascal
program SuiteU;
var
  n: integer;
  u: double;
begin
  u := 0.5;
  for n := 1 to 100 do
  begin
    writeln(n:3, ' ', u:0:10);
    if n < 100 then
      u := (1.0 + u*u)/2.0
  end
end.
```

### Q2
#### Solution

**1.b.** Les 99 itérations à partir de $u_1$ donnent :

$$\boxed{u_{100}\simeq 0{,}98120844}$$

### Q3
#### Solution

**2.a.** La fonction $h:x\mapsto (1+x^2)/2$ a pour dérivée $h'(x)=x$. Elle est strictement croissante sur $[0,1]$, de $h(0)=1/2$ à $h(1)=1$. En outre,

$$h(x)-x=\frac{(1-x)^2}{2}.$$

Son graphe est au-dessus de la première bissectrice et ne la rencontre qu'en $x=1$.

### Q4
#### Solution

**2.b.** Comme $u_1\in[0,1[$ et que $h([0,1[)\subset[0,1[$, on a $u_n<1$ pour tout $n\ge1$. Ainsi,

$$u_{n+1}-u_n=\frac{(1-u_n)^2}{2}>0.$$

**La suite est strictement croissante.**

### Q5
#### Solution

**2.c.** Croissante et majorée par $1$, la suite converge vers un réel $\ell$. Par continuité de $h$, on a $\ell=h(\ell)$, soit $(1-\ell)^2=0$. Donc

$$\boxed{\lim_{n\to\infty}u_n=1}.$$

### Q6
#### Solution

**3.a.** Le nombre $v_n=1-u_n$ est strictement positif. La récurrence donne $v_{n+1}=v_n(1-v_n/2)$, d'où

$$\boxed{\frac1{v_{n+1}}-\frac1{v_n}=\frac1{2-v_n}}.$$

Le membre de droite est supérieur ou égal à $1/2$. En sommant de $1$ à $n-1$ et en utilisant $1/v_1=2$, on obtient

$$\boxed{\frac1{v_n}\ge\frac{n+3}{2}}.$$

### Q7
#### Solution

**3.b.** Pour $0\le x\le1$,

$$\frac{1+x}{2}-\frac1{2-x}=\frac{x(1-x)}{2(2-x)}\ge0.$$

L'inégalité est large, avec égalité en $0$ et en $1$. En prenant $x=v_n$ et en utilisant $v_n\le 2/(n+3)$, on trouve

$$\frac1{v_{n+1}}-\frac1{v_n}\le\frac12+\frac1{n+3}.$$

Pour tout entier $k\ge2$, la stricte décroissance de $x\mapsto 1/x$ donne $1/k<\int_{k-1}^k dx/x$. Par sommation,

$$\boxed{\sum_{k=2}^n\frac1k<\ln n\qquad(n\ge2)}.$$

La majoration des accroissements donne alors, pour $n\ge1$, avec la convention de la somme vide,

$$
\begin{aligned}
\frac1{v_n}
&\le \frac{n+3}{2}+\sum_{j=4}^{n+2}\frac1j\\
&<\frac{n+3}{2}+\ln(n+2)-\frac12-\frac13.
\end{aligned}
$$

En particulier,

$$\boxed{\frac1{v_n}<\frac{n+2}{2}+\ln(n+2)}.$$

### Q8
#### Solution

**3.c.** Les deux bornes obtenues pour $1/v_n$, divisées par $n$, tendent vers $1/2$. Par encadrement puis inversion,

$$\boxed{v_n\sim\frac2n}.$$

## Partie I — Exemples d'expériences aléatoires discrètes

On écrit $r=2m+1$. Pour tout seuil $s$, on note $D_k(s)=\bigcap_{i=1}^k\{X_i<s\}$, avec $D_0(s)=\Omega$.

### Q9
#### Solution

**1. Première stratégie.** La première offre est acceptée, donc $G_n=X_1$. Par équiprobabilité des $r+1$ valeurs,

$$g_n=\frac1{r(r+1)}\sum_{j=0}^r j.$$

Ainsi $\boxed{g_n=1/2}$ pour tout $n\ge1$.

### Q10
#### Solution

**2.a. Deuxième stratégie : seuil $1/2$.** Les indices $j$ tels que $j/r<1/2$ sont $0,\ldots,m$. Il y en a $m+1$ sur $2m+2$, donc

$$\boxed{\mathbb P(X_i<1/2)=\frac12}.$$

### Q11
#### Solution

**2.b.** Pour $0\le j\le m$, la valeur $j/r$ ne peut être payée qu'au dernier jour :

$$\{G_n=j/r\}=D_{n-1}(1/2)\cap\{X_n=j/r\}.$$

Par indépendance, sa probabilité vaut $2^{-(n-1)}/(r+1)$. Pour $m+1\le j\le r$, on a la réunion disjointe

$$\{G_n=j/r\}=\bigcup_{k=1}^n\bigl(D_{k-1}(1/2)\cap\{X_k=j/r\}\bigr).$$

La probabilité correspondante vaut $\frac1{r+1}\sum_{k=1}^n 2^{-(k-1)}$. La loi cherchée est donc

$$
\mathbb P(G_n=j/r)=
\begin{cases}
\dfrac{2}{r+1}\,2^{-n},&0\le j\le m,\\
\dfrac{2}{r+1}(1-2^{-n}),&m+1\le j\le r.
\end{cases}
$$

### Q12
#### Solution

**2.c.** Les deux moitiés de la grille reçoivent les probabilités totales $2^{-n}$ et $1-2^{-n}$. Dans chacune, les valeurs sont équiprobables. La moyenne de la moitié basse est $(r-1)/(4r)$ et celle de la moitié haute est $(3r+1)/(4r)$. Leur moyenne pondérée donne

$$\boxed{g_n=\frac{3r+1}{4r}-\frac{r+1}{2r}\,2^{-n}}.$$

La suite est strictement croissante. Pour $r$ fixé,

$$\boxed{\lim_{n\to\infty}g_n=\frac{3r+1}{4r}}.$$

On pouvait le prévoir : la probabilité de n'obtenir aucune valeur haute tend vers zéro, et la première valeur haute est uniforme sur la moitié haute. Pour $n$ fixé,

$$\boxed{\lim_{\substack{r\to\infty\\r\ \mathrm{impair}}}g_n=\frac34-\frac1{2^{n+1}}}.$$

### Q13
#### Solution

**3.a. Troisième stratégie : seuil $1$.** Posons $q=\mathbb P(X_i<1)=r/(r+1)$. Pour $0\le j<r$,

$$\{G_n=j/r\}=D_{n-1}(1)\cap\{X_n=j/r\}.$$

D'autre part, $G_n=1$ si et seulement si l'une au moins des $n$ offres vaut $1$. D'où la loi

$$
\mathbb P(G_n=j/r)=
\begin{cases}
\dfrac{q^{n-1}}{r+1},&0\le j<r,\\
1-q^n,&j=r.
\end{cases}
$$

### Q14
#### Solution

**3.b.** Si un $1$ survient avant le dernier jour, le gain vaut $1$. Sinon, événement de probabilité $q^{n-1}$, la dernière offre indépendante a pour espérance $1/2$. Il vient

$$\boxed{g_n=1-\frac12\left(\frac r{r+1}\right)^{n-1}}.$$

Comme $0<q<1$, la suite est strictement croissante. Pour $r$ fixé, **la limite vaut $1$** : la probabilité d'avoir rencontré le maximum tend vers $1$. Pour $n$ fixé, $q$ tend vers $1$ lorsque $r$ tend vers l'infini ; **la limite vaut $1/2$**.

### Q15
#### Solution

**4. Comparaison.** Dès que $n\ge2$, les seuils $1/2$ et $1$ améliorent tous deux l'espérance par rapport à la vente immédiate. Ils ne sont pas ordonnés uniformément. Notons $g_n^{(j)}$ l'espérance de la stratégie $j$. Pour deux offres,

$$g_2^{(2)}-g_2^{(3)}=\frac{(r-1)^2}{8r(r+1)}>0.$$

En revanche, pour $r$ fixé et $n$ assez grand, la troisième stratégie est meilleure : sa limite $1$ dépasse $(3r+1)/(4r)$. À horizon fixé $n\ge2$, une grille très fine favorise la deuxième stratégie, car obtenir exactement $1$ devient très improbable.

## Partie II — Exemples d'expériences aléatoires continues

Les $X_i$ sont maintenant indépendantes et de loi uniforme sur $[0,1]$. On conserve la notation $D_k(s)$ pour l'événement où les $k$ premières offres sont inférieures à $s$.

### Q16
#### Solution

**1.** Par intégration de la densité uniforme, la fonction de répartition de $X_1$ est

$$
F_1(t)=
\begin{cases}
0,&t<0,\\
t,&0\le t<1,\\
1,&t\ge1.
\end{cases}
$$

### Q17
#### Solution

**2. Première stratégie.** Le seuil initial étant nul, $G_n=X_1$. Ainsi,

$$\boxed{g_n=\int_0^1 t\,dt=\frac12}.$$

### Q18
#### Solution

**3.a. Deuxième stratégie : seuil constant $a\in[0,1[$.** Le gain est dans $[0,1]$, donc $F_n(t)=0$ pour $t<0$ et $F_n(t)=1$ pour $t\ge1$.

Pour $0\le t<a$, l'événement $\{G_n\le t\}$ est $D_{n-1}(a)\cap\{X_n\le t\}$. Sa probabilité vaut $a^{n-1}t$.

Pour $a\le t<1$, l'événement $\{G_n>t\}$ est la réunion disjointe, pour $1\le k\le n$, des événements $D_{k-1}(a)\cap\{X_k>t\}$. Par indépendance,

$$\mathbb P(G_n>t)=(1-t)\sum_{k=1}^n a^{k-1}.$$

Ainsi, sur $[0,1[$,

$$
F_n(t)=
\begin{cases}
a^{n-1}t,&0\le t<a,\\
1-(1-t)\dfrac{1-a^n}{1-a},&a\le t<1.
\end{cases}
$$

Les deux expressions se raccordent en $a$ à la valeur $a^n$. La fonction de répartition est continue et affine par morceaux ; une densité est

$$
f_n(t)=
\begin{cases}
a^{n-1},&0\le t<a,\\
\dfrac{1-a^n}{1-a},&a\le t\le1,\\
0,&\text{sinon}.
\end{cases}
$$

Pour $n=1$, la puissance $a^0$ désigne le produit vide, égal à $1$.

### Q19
#### Solution

**3.b.** En intégrant $t f_n(t)$ sur les deux intervalles,

$$
\begin{aligned}
g_n&=\frac{a^{n+1}}2+\frac{1-a^n}{1-a}\frac{1-a^2}{2}\\
&=\frac{1+a-a^n}{2}.
\end{aligned}
$$

La différence $g_{n+1}-g_n=(1-a)a^n/2$ est positive ou nulle, strictement positive si $a>0$. Comme $a<1$,

$$\boxed{\lim_{n\to\infty}g_n=\frac{1+a}{2}}.$$

C'est la moyenne de la loi uniforme sur $[a,1]$ : avec une probabilité tendant vers $1$, une offre acceptable se présente avant la vente imposée.

### Q20
#### Solution

**3.c.** Pour $n\ge2$ fixé, la dérivée de $g_n$ par rapport à $a$ vaut $(1-na^{n-1})/2$. Elle est positive puis négative, avec un unique zéro en

$$\boxed{a_n^*=n^{-1/(n-1)}}.$$

C'est donc l'unique seuil constant optimal. Comme $(a_n^*)^n=a_n^*/n$,

$$\max_{0\le a<1} g_n(a)=\frac12\left[1+\left(1-\frac1n\right)n^{-1/(n-1)}\right].$$

Si $n=1$, le gain ne dépend d'aucun seuil.

### Q21
#### Solution

**3.d.** Pour $a=0{,}5$, seuil de la comparaison avec I.2, on obtient

$$\boxed{g_n=\frac34-\frac1{2^{n+1}}}.$$

C'est exactement la limite trouvée en I.2.c lorsque la grille discrète s'affine à horizon fixé. Le chiffre du seuil est altéré dans l'extraction ; si l'on lit littéralement $0{,}3$, la formule de II.3.b donne plutôt $13/20-(3/10)^n/2$, qui n'est pas cette limite pour $n\ge2$.

### Q22
#### Solution

**4.a. Troisième stratégie : seuils dépendant du temps restant.** Notons $a_k$ le seuil employé lorsqu'il reste $k$ offres *après* l'offre courante. Avec une seule offre, $G_1=X_1$ a la densité $\mathbf 1_{[0,1]}$. Son espérance existe et $\boxed{g_1=1/2}$.

### Q23
#### Solution

**4.b.** Avec deux offres, il n'y a qu'un seuil, $a_1$. D'après II.3.a, une densité de $G_2$ vaut $a_1$ sur $[0,a_1[$, $1+a_1$ sur $[a_1,1]$ et $0$ ailleurs. Son espérance est

$$
\begin{aligned}
g_2&=\frac{1+a_1-a_1^2}{2}\\
&=\frac58-\frac12\left(a_1-\frac12\right)^2.
\end{aligned}
$$

Le maximum est donc $\boxed{g_2=5/8}$, uniquement pour $\boxed{a_1=1/2=g_1}$.

### Q24
#### Solution

**4.c.** Avec $n+1$ offres, le premier seuil est $a_n$. Le gain $Y$ de la stratégie de continuation appliquée à $X_2,\ldots,X_{n+1}$ est indépendant de $X_1$ et de même loi que $G_n$. Si $X_1<a_n$, le gain est $Y$ ; sinon, il est $X_1$. Par disjonction des cas,

$$
F_{n+1}(t)=
\begin{cases}
0,&t<0,\\
a_n F_n(t),&0\le t<a_n,\\
t-a_n+a_n F_n(t),&a_n\le t<1,\\
1,&t\ge1.
\end{cases}
$$

Cette fonction est l'intégrale depuis $-\infty$ de la densité

$$\boxed{f_{n+1}(t)=a_n f_n(t)+\mathbf 1_{[a_n,1]}(t)}.$$

L'espérance existe puisque le gain est borné. Elle vérifie

$$
\begin{aligned}
g_{n+1}
&=a_n g_n+\int_{a_n}^1 t\,dt\\
&=a_n g_n+\frac{1-a_n^2}{2}\\
&=\frac{1+g_n^2}{2}-\frac{(a_n-g_n)^2}{2}.
\end{aligned}
$$

L'unique seuil optimal est $\boxed{a_n=g_n}$, admissible puisque le gain, égal à l'une des offres, appartient presque sûrement à $]0,1[$. Pour ce choix,

$$\boxed{g_{n+1}=\frac{1+g_n^2}{2}\in[0,1[}.$$

Pour tout premier seuil fixé, l'espérance est croissante au sens large en la valeur de continuation. Optimiser d'abord la continuation puis le premier seuil réalise donc l'optimum à l'horizon $n+1$.

### Q25
#### Solution

**4.d.** La valeur initiale et la récurrence sont celles du préliminaire. Ainsi $g_n=u_n$ pour tout $n\ge1$ et

$$\boxed{\lim_{n\to\infty}g_n=1}.$$

Plus précisément, $1-g_n\sim 2/n$.

### Q26
#### Solution

**5. Comparaison.** La vente immédiate rapporte $1/2$ en moyenne. Pour $n\ge2$, un seuil constant $a\in]0,1[$ fait mieux puisque $g_n(a)-1/2=(a-a^n)/2>0$. Si $a$ reste fixé, son espérance limite $(1+a)/2$ est strictement inférieure à $1$.

**Les seuils de continuation donnent la meilleure espérance à chaque horizon.** À deux offres, le meilleur seuil constant coïncide avec la règle optimale. Dès $n=3$, les deux premiers seuils optimaux $u_{n-1}$ et $u_{n-2}$ sont distincts, et la deuxième décision est atteinte avec une probabilité positive. Par unicité des seuils optimaux, aucune règle à seuil constant ne peut alors égaler la troisième stratégie. Si l'on réoptimise le seuil constant pour chaque $n$, sa valeur $a_n^*$ tend vers $1$ et son gain moyen tend lui aussi vers $1$, sans annuler cette différence à horizon fini.

## Bilan

Dans le modèle uniforme, la règle optimale consiste à **accepter l'offre du jour si elle atteint l'espérance optimale des offres restantes**. Pour dix jours, les seuils successifs sont donc $u_9,u_8,\ldots,u_1$, puis la vente est imposée. L'horizon augmente la valeur du jeu, et le préliminaire chiffre l'écart au gain plafond : $1-g_n\sim 2/n$.
