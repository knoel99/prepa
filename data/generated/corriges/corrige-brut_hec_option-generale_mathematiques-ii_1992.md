# HEC Option générale — Mathématiques II 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Une urne contient initialement $b$ boules blanches et $b$ boules noires. On s'arrête à la première noire ; après chaque blanche, on la remet et on ajoute des blanches. La partie I étudie un ajout constant de $a$ boules et détermine l'espérance du rang d'arrêt. La partie II traite un renforcement variable, puis calcule numériquement la probabilité de ne jamais s'arrêter dans le cas géométrique. Les repères Q1 à Q26 suivent les sous-questions du sujet.

## Partie I

On note $A_n$ l'événement « les $n$ premiers tirages donnent des blanches », avec $A_0=\Omega$.

### Q1
#### Solution

**I.1.a)** Si $a=b$, au rang $j$, à condition que ce tirage ait lieu, l'urne contient $jb$ blanches et $b$ noires. Pour s'arrêter au rang $n$, il faut $n-1$ blanches puis une noire. Par produit des probabilités conditionnelles,
$$p_n=\left(\prod_{j=1}^{n-1}\frac{j}{j+1}\right)\frac1{n+1}.$$
Le produit vaut $1/n$, y compris pour $n=1$ par convention du produit vide. Ainsi
$$\boxed{p_n=\frac1{n(n+1)}.}$$

### Q2
#### Solution

**I.1.b)** L'égalité $1/[n(n+1)]=\alpha/n+\beta/(n+1)$ équivaut à $1=(\alpha+\beta)n+\alpha$ pour tout $n\ge1$. Ainsi $\alpha=1$ et $\beta=-1$ :
$$\boxed{\frac1{n(n+1)}=\frac1n-\frac1{n+1}.}$$

### Q3
#### Solution

**I.1.c)** Par télescopage,
$$\sum_{k=1}^{n}p_k=1-\frac1{n+1}.$$
En faisant tendre $n$ vers l'infini,
$$\boxed{\sum_{k=1}^{\infty}p_k=1.}$$
L'événement $X=0$ a donc une probabilité nulle.

### Q4
#### Solution

**I.1.d)** On a $np_n=1/(n+1)$. La série harmonique diverge, donc **$X$ n'admet pas d'espérance finie**, bien que l'arrêt ait lieu presque sûrement.

### Q5
#### Solution

**I.2)** Sur $A_k$, l'urne contient $b+ka$ blanches et $b$ noires avant le tirage suivant. Ainsi
$$\mathbb P(A_{k+1}\mid A_k)=\frac{b+ka}{2b+ka}.$$
Les événements étant emboîtés, on obtient
$$\boxed{\mathbb P(A_n)=\prod_{k=0}^{n-1}\frac{b+ka}{2b+ka}.}$$

### Q6
#### Solution

**I.3.a)** Pour des $x_k\ge0$, le développement de $\prod_{k=0}^{n-1}(1+x_k)$ contient $1$, tous les $x_k$ et des termes supplémentaires positifs ou nuls. D'où
$$\prod_{k=0}^{n-1}(1+x_k)\ge1+\sum_{k=0}^{n-1}x_k.$$
En prenant $x_k=b/(b+ka)$,
$$\frac1{\mathbb P(A_n)}\ge1+\sum_{k=0}^{n-1}\frac{b}{b+ka}.$$
Comme $b+ka\le\max(a,b)(k+1)$, la somme minore une constante strictement positive fois une somme harmonique. L'inverse de $\mathbb P(A_n)$ tend donc vers $+\infty$, et
$$\boxed{\lim_{n\to\infty}\mathbb P(A_n)=0.}$$

### Q7
#### Solution

**I.3.b)** L'obtention d'une noire au cours des $n$ premiers tirages est l'événement contraire de $A_n$. Les rangs d'arrêt étant incompatibles,
$$\sum_{k=1}^{n}\mathbb P(X_a=k)=1-\mathbb P(A_n).$$
Par Q6,
$$\boxed{\sum_{k=1}^{\infty}\mathbb P(X_a=k)=1.}$$
Il en résulte que $\mathbb P(X_a=0)=0$. En particulier, pour tout $n\ge0$, $r_n(a)=\mathbb P(X_a>n)=\mathbb P(A_n)$ : les deux événements ne diffèrent que par l'éventualité de n'obtenir aucune noire.

### Q8
#### Solution

**I.4.a)** Posons $p_j=\mathbb P(Y=j)$. Dans la somme des queues d'indice $0$ à $n$, $p_j$ est compté pour les indices $k<j$, donc $\min(j,n+1)$ fois. Ainsi
$$\boxed{E_n=\sum_{k=0}^{n}\mathbb P(Y>k)=\sum_{j=1}^{n}j p_j+(n+1)\sum_{j=n+1}^{\infty}p_j.}$$
Avec une borne supérieure $n-1$, la même identité décalée donne $\sum_{j=1}^{n}j p_j+n\sum_{j=n+1}^{\infty}p_j$.

### Q9
#### Solution

**I.4.b)** Chaque nouveau terme de la somme des queues est positif ou nul. La suite $(E_n)$ est donc croissante. Si $Y$ admet une espérance, $\min(j,n+1)\le j$ donne
$$E_n\le\sum_{j=1}^{\infty}j p_j=\mathbb E(Y).$$
**La suite $(E_n)$ converge**, étant croissante et majorée.

### Q10
#### Solution

**I.4.c)** Tous les termes étant positifs ou nuls, Q8 donne
$$\boxed{\sum_{j=1}^{n}j p_j\le E_n.}$$
Si $(E_n)$ converge, elle est bornée. Les sommes partielles de $\sum j p_j$ sont alors croissantes et bornées : **$Y$ admet une espérance finie**.

### Q11
#### Solution

**I.4.d)** Sous l'une des deux hypothèses équivalentes, $\sum_{j=1}^{n}j p_j\le E_n\le\mathbb E(Y)$. Le minorant tend vers $\mathbb E(Y)$. On obtient la relation (1) :
$$\boxed{\mathbb E(Y)=\sum_{n=0}^{\infty}\mathbb P(Y>n).}$$

### Q12
#### Solution

**I.5.a)** Pour tout $k\ge0$, le facteur
$$\frac{b+ka}{2b+ka}=1-\frac{b}{2b+ka}$$
est positif et croissant au sens large en $a$. En multipliant ces comparaisons, on obtient $r_n(a_1)\le r_n(a_2)$ si $a_1\le a_2$, également pour $n=0$ puisque $r_0=1$. En particulier, pour $a\ge b$,
$$r_n(a)\ge r_n(b)=\frac1{n+1}.$$
Par comparaison, **la série $\sum_{n\ge0}r_n(a)$ diverge pour $a\ge b$**.

### Q13
#### Solution

**I.5.b)** La valeur $0$ n'étant prise par $X_a$ qu'avec probabilité nulle, le critère de I.4 s'applique. D'après Q12, **$X_a$ n'admet pas d'espérance finie pour $a\ge b$**.

### Q14
#### Solution

**I.6.a)** Supposons $1\le a<b$ et écrivons $r_n=r_n(a)$. Par Q5 et Q7,
$$\boxed{r_{n+1}=\frac{an+b}{an+2b}\,r_n,\qquad r_0=1.}$$
On en tire
$$(n+1)r_{n+1}-nr_n=\frac{b-n(b-a)}{an+2b}\,r_n.$$
Cette différence est strictement négative pour $n>b/(b-a)$. Positive ou nulle et décroissante à partir de ce rang, **la suite $(nr_n)$ converge vers un réel $\ell\ge0$**.

### Q15
#### Solution

**I.6.b)** Si $\ell\ne0$, alors $\ell>0$. La décroissance stricte vers $\ell$ donne, à partir d'un certain rang, $nr_n>\ell$, donc $r_n>\ell/n$. La série des $r_n$ divergerait par comparaison avec la série harmonique. **Si $\ell\ne0$, $X_a$ n'a donc pas d'espérance finie.**

### Q16
#### Solution

**I.6.c)** La récurrence de Q14 donne $(ak+2b)r_{k+1}=(ak+b)r_k$. En retranchant $ak r_k$ et en ajustant le coefficient de $r_{k+1}$, on obtient (2) :
$$\boxed{a(k+1)r_{k+1}-ak r_k=(a-2b)r_{k+1}+b r_k.}$$

### Q17
#### Solution

**I.6.d)** Notons $S_n=\sum_{k=0}^{n}r_k$. En sommant (2) pour $0\le k\le n$, le membre de gauche se télescope. Comme $\sum_{k=0}^{n}r_{k+1}=S_n-1+r_{n+1}$, il vient
$$a(n+1)r_{n+1}=(a-2b)(S_n-1+r_{n+1})+bS_n.$$
Ainsi
$$(b-a)S_n=2b-a-(an+2b)r_{n+1}.$$
Or $r_{n+1}\to0$ et $(n+1)r_{n+1}\to\ell$. Le membre de droite tend vers $2b-a-a\ell$. Comme $b-a>0$, $S_n$ a une limite finie : par (1), $X_a$ admet une espérance. Q15 impose alors $\ell=0$. Finalement,
$$\boxed{\mathbb E(X_a)=\frac{2b-a}{b-a}\quad\text{pour }1\le a<b.}$$

## Partie II

On conserve $b$ boules noires. Après $k$ tirages blancs, il y a désormais $u_k$ boules blanches, où $u_0=b$ et $(u_k)$ est croissante.

### Q18
#### Solution

**II.1.a)** Posons $q_0=1$. Au tirage suivant $k$ blanches, la probabilité conditionnelle d'une blanche est $u_k/(b+u_k)$. Ainsi
$$\boxed{q_n=\mathbb P(A_n)=\prod_{k=0}^{n-1}\frac{u_k}{b+u_k}.}$$
En particulier, $q_1=1/2$.

### Q19
#### Solution

**II.1.b)** Le rapport $q_{n+1}/q_n=u_n/(b+u_n)$ est strictement compris entre $0$ et $1$. La suite $(q_n)$ est strictement décroissante et minorée par $0$, donc **convergente vers un réel $L\in[0,1/2]$**. On a même $L\le q_2<1/2$.

### Q20
#### Solution

**II.1.c)** L'arrêt au rang $k$ est l'événement $A_{k-1}\setminus A_k$, donc $p_k=q_{k-1}-q_k$. Par sommation,
$$\sum_{k=1}^{n}p_k=1-q_n.$$
Par passage à la limite,
$$\boxed{\sum_{k=1}^{\infty}p_k=1-L.}$$
Ainsi $L$ est la probabilité de ne jamais obtenir de noire.

### Q21
#### Solution

**II.1.d)** En prenant le logarithme de l'inverse du produit,
$$\ln(1/q_n)=\sum_{k=0}^{n-1}\ln(1+b/u_k).$$
Puisque $u_k\ge b$, on a $0<b/u_k\le1$. Pour $0\le x\le1$, l'intégration de $1/2\le 1/(1+t)\le1$ entre $0$ et $x$ donne $x/2\le\ln(1+x)\le x$. Ainsi
$$\frac b2\sum_{k=0}^{n-1}\frac1{u_k}\le\ln(1/q_n)\le b\sum_{k=0}^{n-1}\frac1{u_k}.$$
La suite $\bigl(\ln(1/q_n)\bigr)$ converge si la série $\sum 1/u_k$ converge, et tend vers $+\infty$ si cette série diverge. Par exponentiation,
$$\boxed{L=0\ \Longleftrightarrow\ \sum_{k=0}^{\infty}\frac1{u_k}\text{ diverge}.}$$

### Q22
#### Solution

**II.1.e)** Si $u_k=b+ka$, on ajoute $a$ blanches après chaque blanche. Comme $1/u_k\sim1/(ak)$, la série diverge : **une noire apparaît presque sûrement**.

Si $u_k=ba^k$ avec $a\ge2$, on ajoute $b(a-1)a^{k-1}$ blanches après la $k$-ième blanche : l'effectif blanc est multiplié par $a$. La série $\sum 1/u_k$ est géométrique de raison $1/a<1$. **La probabilité de ne jamais obtenir de noire est strictement positive.**

### Q23
#### Solution

**II.2.a)** Pour $u_k=ba^k$, le paramètre $b$ se simplifie dans chaque facteur :
$$\boxed{q_n(a)=\prod_{k=0}^{n-1}\frac1{1+a^{-k}}.}$$
La suite décroît vers $L(a)>0$.

### Q24
#### Solution

**II.2.b)** Pour $n,p\ge1$, la somme géométrique vérifie
$$\sum_{k=n}^{n+p-1}a^{-k}=\frac{1-a^{-p}}{(a-1)a^{n-1}}\le\frac1{(a-1)a^{n-1}}.$$
Notons $h_n=1/[(a-1)a^{n-1}]$. Sur $[0,1]$, la convexité de l'exponentielle donne la minoration par sa tangente en $0$ et la majoration par la corde entre $0$ et $1$. Comme $e-1<2$,
$$1+x\le e^x\le1+2x\qquad(0\le x\le1).$$
Or $q_n(a)/q_{n+p}(a)=\prod_{k=n}^{n+p-1}(1+a^{-k})$. Par multiplication des majorations $1+a^{-k}\le\exp(a^{-k})$,
$$1\le\frac{q_n(a)}{q_{n+p}(a)}\le\exp(h_n).$$
En faisant tendre $p$ vers l'infini, puis en utilisant $0<h_n\le1$, il vient $q_n(a)-L(a)\le 2L(a)h_n$. Enfin $L(a)\le1/2$ et $q_n(a)>q_{n+1}(a)\ge L(a)$. D'où (3) :
$$\boxed{0<q_n(a)-L(a)\le\frac1{(a-1)a^{n-1}}.}$$

### Q25
#### Solution

**II.2.c)** On part de $q_1=1/2$. Le passage de $q_n$ à $q_{n+1}$ consiste à diviser par $1+a^{-n}$ ; la borne $h_n$ est divisée par $a$ à chaque pas.

```pascal
program LimiteUrne;
var
  a, n: integer;
  eps, q, t, borne: real;
begin
  readln(a, eps);
  n := 1;
  q := 0.5;
  t := 1.0 / a;
  borne := 1.0 / (a - 1);
  while borne >= eps do
  begin
    writeln(n, ' ', q:0:9);
    q := q / (1.0 + t);
    t := t / a;
    borne := borne / a;
    n := n + 1
  end;
  writeln(n, ' ', q:0:9)
end.
```

Pour $a=2$ et $\varepsilon=10^{-4}$, le premier rang tel que $2^{1-n}<\varepsilon$ est $n=15$. Le produit donne $q_{15}(2)\simeq0{,}20972402$ et la borne vaut $2^{-14}$. Ainsi $0{,}2096629<L(2)<0{,}2097241$, d'où
$$\boxed{L(2)\simeq0{,}2097\quad\text{à }10^{-4}\text{ près}.}$$

### Q26
#### Solution

**II.2.d)** Si $a_1\le a_2$, alors $ba_1^k\le ba_2^k$ et $1/(1+a_1^{-k})\le1/(1+a_2^{-k})$ pour tout $k\ge0$. Le produit donne $q_n(a_1)\le q_n(a_2)$, puis le passage à la limite donne $L(a_1)\le L(a_2)$. **La suite $(L(a))_{a\ge2}$ est croissante.**

En prenant $n=1$ dans (3) et en utilisant $q_1(a)=1/2$,
$$0<\frac12-L(a)\le\frac1{a-1}.$$
Par encadrement,
$$\boxed{\lim_{a\to\infty}L(a)=\frac12.}$$

## Bilan

Avec un ajout constant, la première noire apparaît presque sûrement pour tout $a$, mais son rang n'a une espérance finie que pour $a<b$. Avec un effectif blanc $u_n$ après $n$ blanches, c'est la divergence de $\sum 1/u_n$ qui caractérise l'arrêt presque sûr. Un renforcement géométrique laisse donc une probabilité positive de tirages tous blancs.
