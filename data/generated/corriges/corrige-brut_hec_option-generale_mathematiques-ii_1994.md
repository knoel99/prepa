# HEC Option générale — Mathématiques II 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L'épreuve étudie le nombre moyen de tests nécessaires pour détecter des porteurs par groupes de prélèvements. La partie I (Q1 à Q8) porte sur la fonction
$$f_a(x)=\frac1x-e^{-ax},\qquad x>0,\quad a>0.$$
La partie II (Q9 à Q14, soit II.1 à II.6 du sujet) utilise son minimum pour choisir une taille de groupe entière.

## Partie I — Étude de $f_a$

### Q1
#### Solution

**I.1 a)** Pour $g(x)=\dfrac{\ln x}{x}$, on a
$$g'(x)=\frac{1-\ln x}{x^2}.$$
En $0^+$, $g$ tend vers $-\infty$ ; en $+\infty$, la croissance comparée du logarithme et de $x$ donne une limite nulle.

| $x$ | $0^+$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $1/e$ | $\searrow$ | $0$ |

La courbe passe par $(1,0)$, a une tangente horizontale en $(e,1/e)$ et admet pour asymptotes $x=0$ et, à droite, $y=0$. Tracé schématique :

```text
 y
 ^
 |                * (e,1/e)
 |            .-'   `-._
 |         .-'          `---..........
 +--------*--------------------------------> x
 |       / (1,0)
 |     .'
 |    /
 |   /
 |  :
```

**b)** Si $0<a<1/e$, la continuité et la stricte monotonie sur chacune des deux branches donnent un unique antécédent de $a$ dans $]1,e[$ et un unique antécédent dans $]e,+\infty[$. Comme $g\leq 0$ sur $]0,1]$, il n'y en a pas d'autre. Ainsi
$$\boxed{1<u(a)<e<v(a).}$$

**c)** Pour $a>0$, l'équation $g(x)=a$ admet **deux solutions** si $a<1/e$, **une seule**, $x=e$, si $a=1/e$, et **aucune** si $a>1/e$.

### Q2
#### Solution

**I.2 a)** La fonction $h_a(x)=2\ln x+\ln a-ax$ a pour dérivée
$$h_a'(x)=\frac2x-a.$$
Elle tend vers $-\infty$ en $0^+$ et en $+\infty$. Son maximum vaut
$$h_a(2/a)=\ln\!\left(\frac{4}{ae^2}\right).$$

| $x$ | $0^+$ | | $2/a$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h_a(x)$ | $-\infty$ | $\nearrow$ | $\ln(4/(ae^2))$ | $\searrow$ | $-\infty$ |

**b)** Si $0<a<4/e^2$, le maximum est strictement positif. Par continuité et stricte monotonie sur chaque branche, les deux zéros vérifient
$$\boxed{0<r(a)<\frac2a<s(a).}$$

**c)** Il y a donc **deux solutions** si $0<a<4/e^2$. Si $a=4/e^2$, le maximum est nul et **l'unique solution** est $2/a$. Si $a>4/e^2$, il n'y a **aucune solution**.

### Q3
#### Solution

**I.3** Pour $0<a<b$ et $x>0$, on a $0<e^{-bx}<e^{-ax}<1$. En retranchant ces quantités de $1/x$, on obtient
$$\boxed{\frac1x-1<f_a(x)<f_b(x)<\frac1x.}$$

### Q4
#### Solution

**I.4 a)** En $0^+$, $e^{-ax}\to 1$ tandis que $1/x\to+\infty$. Donc
$$\boxed{\lim_{x\to0^+}f_a(x)=+\infty.}$$

**b)** En $+\infty$, $xe^{-ax}\to0$, d'où
$$\boxed{\lim_{x\to+\infty}xf_a(x)=1.}$$
Ainsi $f_a(x)\sim 1/x$ et $f_a(x)\to0$ par valeurs positives.

### Q5
#### Solution

**I.5 a)** Le produit $xe^{ax}f_a(x)=e^{ax}-x$ a le signe de $ax-\ln x$, par stricte croissance du logarithme. Par conséquent,
$$\boxed{\operatorname{sgn} f_a(x)=\operatorname{sgn}(a-g(x)).}$$

**b)** Le tableau de Q1 donne les signes suivants, avec $u=u(a)$ et $v=v(a)$ lorsqu'ils existent.

| Paramètre | $f_a(x)>0$ | $f_a(x)=0$ | $f_a(x)<0$ |
|---|---|---|---|
| $0<a<1/e$ | $]0,u[\ \cup\ ]v,+\infty[$ | $\{u,v\}$ | $]u,v[$ |
| $a=1/e$ | $]0,e[\ \cup\ ]e,+\infty[$ | $\{e\}$ | $\varnothing$ |
| $a>1/e$ | $]0,+\infty[$ | $\varnothing$ | $\varnothing$ |

### Q6
#### Solution

**I.6 a)** En dérivant puis en multipliant par $x^2$, on trouve
$$x^2f_a'(x)=ax^2e^{-ax}-1=e^{h_a(x)}-1.$$
Ainsi **$f_a'(x)$ a le signe de $h_a(x)$**.

**b)** Si $a\geq 4/e^2$, $f_a$ est **strictement décroissante de $+\infty$ vers $0$**. Dans le cas d'égalité, la dérivée s'annule seulement en $2/a$, sans changer de signe.

Si $0<a<4/e^2$, posons $r=r(a)$ et $s=s(a)$. On obtient :

| $x$ | $0^+$ | | $r$ | | $s$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f_a'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f_a(x)$ | $+\infty$ | $\searrow$ | $f_a(r)$ | $\nearrow$ | $f_a(s)$ | $\searrow$ | $0$ |

### Q7
#### Solution

**I.7 a)** Supposons $0<a<1/e$. Comme $1/e<4/e^2$, les points $r,s$ existent. En un zéro $w$ de $f_a$, on a $e^{-aw}=1/w$ et $aw=\ln w$. D'où
$$f_a'(w)=\frac{\ln w-1}{w^2}.$$
Ainsi $f_a'(v)>0$, donc $r<v<s$. Comme $f_a'(u)<0$ et $u<v<s$, on a $u<r$. Finalement,
$$\boxed{u(a)<r(a)<v(a)<s(a).}$$
Sur $[u,v]$, $f_a$ décroît puis croît, avec $f_a(r)<0$. Ailleurs elle est positive ou nulle : **$r(a)$ réalise l'unique minimum global**.

**b)** La courbe descend de $+\infty$, traverse l'axe en $u$, atteint son minimum en $r$, remonte en traversant l'axe en $v$, puis atteint un maximum local positif en $s$. Elle redescend ensuite vers l'asymptote $y=0$.

```text
 y
 ^
 | :
 |  \
 |   \                          .--*--.
 |    \                      .-'   s   `---.......
 +-----*--------------------*-----------------------> x
 |      \ u                / v
 |       `-.            .-'
 |          `----*----'
 |               r
```

### Q8
#### Solution

**I.8 a)** L'équation $h_a(r)=0$ donne $ar^2=e^{ar}$. Comme $r>0$,
$$\boxed{r(a)=\frac{e^{ar(a)/2}}{\sqrt a}.}$$

**b)** D'après Q2, $ar<2$. L'identité $ar=\sqrt a\,e^{ar/2}$ entraîne $0<ar<e\sqrt a$, donc $ar\to0$ lorsque $a\to0^+$. En revenant à la formule précédente,
$$\boxed{\lim_{a\to0^+}\sqrt a\,r(a)=1.}$$

**c)** Comme $r(a)\to+\infty$ et $ar(a)\to0$, on obtient pour $m(a)=f_a(r(a))$ :
$$\boxed{\lim_{a\to0^+}m(a)=-1.}$$

**d)** On a $1/r\sim\sqrt a$ et $1-e^{-ar}\sim ar\sim\sqrt a$. En additionnant ces deux termes positifs,
$$\boxed{m(a)+1=\frac1r+1-e^{-ar}\sim 2\sqrt a.}$$

## Partie II — Étude du poolage

### Q9
#### Solution

**II.1 a)** Il y a un test initial pour chacun des $n$ groupes, puis $\ell$ tests individuels pour chacun des $X$ groupes positifs. Ainsi
$$\boxed{T=n+\ell X.}$$

**b)** Un groupe est négatif si et seulement si aucun de ses $\ell$ individus n'est porteur. Par indépendance,
$$\boxed{\mathbb P(H_i\text{ négatif})=(1-p)^\ell.}$$

**c)** Les groupes sont disjoints et les statuts individuels indépendants. Les indicatrices de positivité des groupes sont donc indépendantes, de même paramètre $\theta=1-(1-p)^\ell$. Leur somme $X$ suit la loi $\mathcal B(n,\theta)$ :
$$\mathbb P(X=k)=\binom nk\theta^k(1-\theta)^{n-k},\qquad 0\leq k\leq n.$$
En particulier, $\boxed{\mathbb E(X)=n[1-(1-p)^\ell]}$.

**d)** Avec $a=-\ln(1-p)$, on a $(1-p)^\ell=e^{-a\ell}$. Puisque $N=n\ell$,
$$\boxed{\mathbb E(T)=N\left(1+\frac1\ell-e^{-a\ell}\right)=N(1+f_a(\ell)).}$$

### Q10
#### Solution

**II.2 a)** L'hypothèse $0<p<1-3^{-1/3}$ donne $(1-p)^3>1/3$, donc
$$f_a(3)=\frac13-(1-p)^3<0.$$
**Pour $\ell=3$, le poolage utilise en moyenne strictement moins de tests que les $N$ tests individuels**, pour la même détection certaine.

**b)** En prenant les logarithmes, on obtient $a<(\ln 3)/3=g(3)$. Comme $3>e$ et que $g$ décroît strictement après $e$,
$$\boxed{0<a<g(3)<\frac1e.}$$

### Q11
#### Solution

**II.3 a)** Puisque $f_a(3)<0$, il suffit de minimiser sur les entiers de $]u,v[$ : ils forment un ensemble fini non vide, et, hors de cet intervalle, $f_a\geq0$. Le minimum entier est donc atteint.

Posons $j=\lfloor r(a)\rfloor$, avec $j\geq1$. Un entier $k<j$ ne minimise pas $f_a$, car $f_a(k+1)<f_a(k)$ sur cette branche décroissante. Un entier $k>j+1$ de $]u,v[$ ne minimise pas non plus : $r<k-1<k<v<s$ et $f_a(k-1)<f_a(k)$. Par suite,
$$\boxed{\ell\text{ vérifie (MIN)}\ \Longrightarrow\ \ell\in\{j,j+1\}.}$$
On compare les deux valeurs et, en cas d'égalité, on prend $j$ pour $\ell_0$.

**b)** On a $f_a(\ell_0)\leq f_a(3)<0$. Comme $f_a(1)=p>0$, on obtient déjà $\ell_0\geq2$ ; la comparaison suivante exclut aussi $2$.

**c)** Posons $q=1-p$. Alors
$$f_a(3)-f_a(2)=q^2(1-q)-\frac16<0,$$
car $q^2(1-q)$ a pour maximum $4/27<1/6$ sur $[0,1]$ (sa dérivée vaut $q(2-3q)$). La comparaison avec la taille $4$ donne également
$$f_a(4)-f_a(2)=-\left(q^2-\frac12\right)^2\leq0,$$
avec égalité seulement si $f_a(2)=0$, qui n'est pas le minimum. Ainsi
$$\boxed{\ell_0>2.}$$

### Q12
#### Solution

**II.4** On part de $k=3$ et on passe à $k+1$ tant que le coût diminue strictement. En effet,
$$f_a(k+1)-f_a(k)=p(1-p)^k-\frac1{k(k+1)}.$$

```pascal
program Poolage;
var
  k: longint;
  p, q, y: real;
begin
  readln(p);
  q := 1.0 - p;
  k := 3;
  y := q*q*q;
  while p*y < 1.0/k/(k+1.0) do
  begin
    k := k+1;
    y := y*q
  end;
  writeln(k)
end.
```

Les valeurs visitées restent négatives ; la boucle s'arrête donc puisque $f_a\geq0$ à partir de $v$. À l'arrêt, $k+1>r$, sinon le coût aurait encore diminué. Les entiers ultérieurs inférieurs à $v$ sont sur la branche croissante, et ceux à partir de $v$ ont un coût $f_a$ non négatif. Le test strict conserve le premier entier en cas d'égalité : **la sortie est $\ell_0$**.

### Q13
#### Solution

**II.5 a)** Pour $p=0{,}01$, on a $a=-\ln(0{,}99)$. Pour localiser $r$, on évalue $e^{h_a(k)}=ak^2(0{,}99)^k$ : à $k=10$ on trouve environ $0{,}909$, et à $k=11$ environ $1{,}089$. Ainsi $10<r<11$. Les deux valeurs à comparer sont
$$\begin{aligned}
f_a(10)&=1/10-0{,}99^{10}\simeq-0{,}80438208,\\
f_a(11)&=1/11-0{,}99^{11}\simeq-0{,}80442916.
\end{aligned}$$
Donc $\boxed{\ell_0=11}$.

**b)** Pour cette taille,
$$\boxed{\frac{\mathbb E(T)}N=1+\frac1{11}-0{,}99^{11}\simeq0{,}195571.}$$
Le nombre moyen de tests représente environ **$19{,}56\,\%$** du nombre de tests individuels.

### Q14
#### Solution

**II.6 a)** Puisque $|\ell_0-r(a)|\leq1$ et que $r(a)\sim1/\sqrt a\to+\infty$, on a $\ell_0\sim r(a)$. Or $a=-\ln(1-p)\sim p$. Donc
$$\boxed{\ell_0\sim\frac1{\sqrt p}\qquad(p\to0^+).}$$

**b)** Notons $\rho(p)$ le rapport optimal $\mathbb E(T)/N$. Le produit $a\ell_0$ est équivalent à $\sqrt p$ et tend donc vers $0$. Dans l'expression
$$\rho(p)=\frac1{\ell_0}+1-e^{-a\ell_0},$$
le premier terme est équivalent à $\sqrt p$ et le second à $a\ell_0\sim\sqrt p$. Ainsi
$$\boxed{\rho(p)\sim2\sqrt p.}$$

**c)** Pour $p=0{,}01$, l'équivalent donne $0{,}20$, contre $0{,}19557$ au calcul exact arrondi. **Les deux résultats sont cohérents.**

## Bilan

Le seuil $1/e$ commande l'existence d'un intervalle où $f_a<0$ ; le seuil $4/e^2$ commande l'existence de deux points critiques. Pour le poolage, la taille optimale est l'un des deux entiers indiqués par le minimum réel, à départager par leur coût. Lorsque $p$ tend vers zéro, il faut des groupes d'environ $1/\sqrt p$ individus pour ramener le nombre moyen de tests à une fraction équivalente à $2\sqrt p$ du nombre initial. Comme dans l'énoncé, la mise en œuvre d'une taille $\ell$ suppose $N$ multiple de $\ell$.
