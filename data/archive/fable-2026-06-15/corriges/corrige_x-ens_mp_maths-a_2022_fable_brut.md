# Solution du sujet X–ENS 2022 — MP — Mathématiques A (XLSR)

**Préliminaires utilisés à plusieurs reprises.**

* (P1) Dans un espace vectoriel normé de dimension finie, toute partie fermée bornée est compacte, et tout sous-espace vectoriel est fermé.
* (P2) L'application $(a,a')\mapsto\langle a,a'\rangle$ est continue sur $E\times E$ : par Cauchy–Schwarz,
$|\langle a,a'\rangle-\langle b,b'\rangle|\le\|a-b\|\,\|a'\|+\|b\|\,\|a'-b'\|$.
* (P3) Si $\|x\|=\|y\|=1$, alors $\|x-y\|^2=2-2\langle x,y\rangle$ ; donc $\langle x,y\rangle\le 1$, avec égalité si et seulement si $x=y$.

---

## Partie I

### Question 1

**(a)** Posons $S=\{(a,a')\in V\times V':\|a\|=\|a'\|=1\}=S_V\times S_{V'}$ (produit des sphères unités de $V$ et $V'$). Comme $\dim V=\dim V'=p\ge1$, $S\ne\varnothing$. $S$ est fermée (image réciproque de $\{(1,1)\}$ par $(a,a')\mapsto(\|a\|,\|a'\|)$, continue, restreinte au fermé $V\times V'$) et bornée dans $E\times E$ de dimension finie : $S$ est **compacte** (P1). Par (P2), $\Phi:(a,a')\mapsto\langle a,a'\rangle$ est continue ; elle atteint donc sa borne supérieure sur $S$ : il existe $(u_1,u_1')\in S$ tel que
$$\langle u_1,u_1'\rangle=\sup\{\langle a,a'\rangle\mid (a,a')\in V\times V',\ \|a\|=\|a'\|=1\}.\qquad\blacksquare$$

**(b)** On construit par récurrence sur $k\in[\![1,p]\!]$ des vecteurs $u_1,\dots,u_k\in V$ et $u_1',\dots,u_k'\in V'$ tels que les familles partielles soient orthonormées et que (i)–(ii) soient vérifiées jusqu'au rang $k$.

*Initialisation :* c'est (a). *Hérédité :* supposons la construction faite jusqu'au rang $k-1$ ($2\le k\le p$). Posons $F=\mathrm{Vect}(u_1,\dots,u_{k-1})\subseteq V$ et $V_k=V\cap F^{\perp}$ : comme $V=F\oplus^{\perp}V_k$ (orthogonal de $F$ **dans** $V$), $\dim V_k=p-(k-1)\ge1$ ; de même $\dim V_k'\ge1$ avec $V_k'=V'\cap\mathrm{Vect}(u_1',\dots,u_{k-1}')^\perp$. L'ensemble admissible du problème (ii) au rang $k$ est exactement
$$S_k=\{(a,a')\in V_k\times V_k':\|a\|=\|a'\|=1\}=S_{V_k}\times S_{V_k'},$$
non vide et compact comme en (a). Donc $\Phi$ y atteint son sup en un couple noté $(u_k,u_k')$. Par construction $u_k$ est unitaire, dans $V$, orthogonal à $u_1,\dots,u_{k-1}$ : $(u_1,\dots,u_k)$ est orthonormée ; de même côté $V'$, et (ii) est vérifiée au rang $k$. $\blacksquare$

> **Remarque S (symétrie).** Comme $\langle a,a'\rangle=\langle a',a\rangle$, les familles $(u',u)$ vérifient les conditions (i)–(ii) relativement au couple $(V',V)$. **Tout résultat des questions 2 à 4 vaut donc aussi après échange simultané $V\leftrightarrow V'$, $u\leftrightarrow u'$.**

### Question 2

Notons $m=\dim(V\cap V')\ge1$. Montrons par récurrence sur $k\in[\![1,m]\!]$ que $u_k=u_k'\in V\cap V'$.

* $k=1$ : soit $a\in V\cap V'$ unitaire. Le couple $(a,a)$ est admissible, donc $\langle u_1,u_1'\rangle\ge\langle a,a\rangle=1$ ; et $\langle u_1,u_1'\rangle\le1$ par (P3). Donc $\langle u_1,u_1'\rangle=1$ et $u_1=u_1'$ par (P3) ; ce vecteur est dans $V\cap V'$.
* Soit $2\le k\le m$, supposons $u_l=u_l'\in V\cap V'$ pour $l<k$. Le sous-espace $G=(V\cap V')\cap\mathrm{Vect}(u_1,\dots,u_{k-1})^{\perp}$ est l'orthogonal **dans** $V\cap V'$ du sous-espace engendré par les $k-1$ vecteurs orthonormés $u_1,\dots,u_{k-1}$ de $V\cap V'$ : $\dim G=m-(k-1)\ge1$. Soit $a\in G$ unitaire : comme $u_l'=u_l$, le couple $(a,a)$ est admissible au rang $k$, donc $\langle u_k,u_k'\rangle\ge1$, d'où $=1$ et $u_k=u_k'\in V\cap V'$ comme ci-dessus. $\blacksquare$

### Question 3

**(a)** $u$ est orthonormée donc libre, et formée de $p=\dim V$ vecteurs de $V$ : c'est une **base orthonormée de $V$**. (Par la Remarque S, $u'$ est une base orthonormée de $V'$.)

**(b)** Soient $k\in[\![1,p-1]\!]$ et $l\in[\![k+1,p]\!]$. Comme $u_k\perp u_l$ sont unitaires, $\|u_k+tu_l\|^2=1+t^2>0$ ; posons $u_k(t)=\dfrac{u_k+tu_l}{\sqrt{1+t^2}}\in V$, unitaire, et pour $j<k$ : $\langle u_k(t),u_j\rangle=0$. Le couple $(u_k(t),u_k')$ est donc admissible au rang $k$, d'où, pour tout $t\in\mathbb R$ :
$$\varphi(t):=\langle u_k(t),u_k'\rangle=\frac{\langle u_k,u_k'\rangle+t\langle u_l,u_k'\rangle}{\sqrt{1+t^2}}\ \le\ \varphi(0)=\langle u_k,u_k'\rangle.$$
$\varphi$ est dérivable sur $\mathbb R$ et admet un maximum global au point intérieur $0$, donc $\varphi'(0)=0$. Or
$\varphi'(t)=\dfrac{\langle u_l,u_k'\rangle-t\langle u_k,u_k'\rangle}{(1+t^2)^{3/2}}$, donc $\varphi'(0)=\langle u_l,u_k'\rangle=0$.

Ainsi $u_k'\perp u_l$ pour tout $l\in[\![k+1,p]\!]$ : $\boxed{u_k'\in\mathrm{Vect}(u_{k+1},\dots,u_p)^{\perp}}$.

Par la Remarque S, on a de même :
$$(\diamond)\qquad u_k\in\mathrm{Vect}(u_{k+1}',\dots,u_p')^{\perp},\quad\text{i.e. }\langle u_k,u_l'\rangle=0\ \text{pour }l>k.$$

**(c)** Soit $k\in[\![1,p-1]\!]$ et $j\le k$. D'une part $\langle u_{k+1},u_j\rangle=0$ ($u$ orthonormée). D'autre part, (b) appliqué au rang $j$ donne $u_j'\perp u_l$ pour $l\ge j+1$ ; en particulier ($l=k+1\ge j+1$) : $\langle u_{k+1},u_j'\rangle=0$. Donc $u_{k+1}$ est orthogonal à tous les générateurs de $\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u_1',\dots,u_k')$, donc à ce sous-espace. $\blacksquare$

**(d)** Soient $1\le j<k\le p$. Alors :
$\langle u_j,u_k\rangle=0$ et $\langle u_j',u_k'\rangle=0$ (familles orthonormées) ; $\langle u_j',u_k\rangle=0$ par (b) (rang $j$, $l=k$) ; $\langle u_j,u_k'\rangle=0$ par $(\diamond)$ (rang $j$, $l=k$). Chaque générateur de $W_j$ est orthogonal à chaque générateur de $W_k$ : **$W_j\perp W_k$**. $\blacksquare$

### Question 4

**(a)** Le couple $(u_k,-u_k')$ est admissible au rang $k$, donc $\langle u_k,u_k'\rangle\ge\langle u_k,-u_k'\rangle=-\langle u_k,u_k'\rangle$, d'où $\langle u_k,u_k'\rangle\ge0$ ; et $\le1$ par (P3). Comme $\cos$ est une bijection décroissante de $[0,\pi/2]$ sur $[0,1]$, il existe un unique $\theta_k\in[0,\pi/2]$ avec $\cos\theta_k=\langle u_k,u_k'\rangle$. Enfin, l'ensemble admissible au rang $k+1$ est inclus dans celui du rang $k$ (contraintes supplémentaires), donc $\cos\theta_{k+1}=\langle u_{k+1},u_{k+1}'\rangle\le\langle u_k,u_k'\rangle=\cos\theta_k$, i.e. $\theta_k\le\theta_{k+1}$. D'où $0\le\theta_1\le\cdots\le\theta_p\le\pi/2$. $\blacksquare$

**(b)** Pour $i\ne j$ : $u_i\in W_i$, $u_j'\in W_j$ et $W_i\perp W_j$ (3d), donc $\mathrm{Gram}(u,u')_{ij}=\langle u_i,u_j'\rangle=0$. La matrice est **diagonale** de coefficients $\cos\theta_k$ :
$$\det(\mathrm{Gram}(u,u'))=\prod_{k=1}^{p}\cos\theta_k.$$

**(c)** Chaque facteur est dans $[0,1]$, donc $\det(\mathrm{Gram}(u,u'))\le1$. **Cas d'égalité :** il faut $\cos\theta_k=1$ pour tout $k$, i.e. $\langle u_k,u_k'\rangle=1$, i.e. $u_k=u_k'$ (P3) pour tout $k$, et alors $V=\mathrm{Vect}(u)=\mathrm{Vect}(u')=V'$. Réciproquement si $V=V'$, la question 2 donne $u_k=u_k'$ pour tout $k\le p$ et le déterminant vaut $1$. **L'égalité a lieu si et seulement si $V=V'$.** $\blacksquare$

---

## Partie II

### Question 5

**(a)** Notons $\Delta(x_1,\dots,x_p)=\sum_{\sigma\in\mathfrak S_p}\epsilon(\sigma)\prod_{i=1}^px_{\sigma(i),i}$.

*Multilinéarité :* fixons $j$ et les $x_i$, $i\ne j$. Chaque terme $\epsilon(\sigma)\,y_{\sigma(j)}\prod_{i\ne j}x_{\sigma(i),i}$ est linéaire en $y\in\mathbb R^p$ (multiple d'une forme coordonnée) ; une somme finie d'applications linéaires est linéaire.

*Caractère alterné :* soit $\sigma\in\mathfrak S_p$ et $y=x\cdot\sigma$, i.e. $y_i=x_{\sigma(i)}$, donc $y_{k,i}=x_{k,\sigma(i)}$. Alors
$$\Delta(y)=\sum_{\tau}\epsilon(\tau)\prod_{i=1}^px_{\tau(i),\sigma(i)}
=\sum_{\tau}\epsilon(\tau)\prod_{j=1}^px_{\tau\sigma^{-1}(j),j}
=\sum_{\rho}\epsilon(\rho\sigma)\prod_{j=1}^px_{\rho(j),j}=\epsilon(\sigma)\Delta(x),$$
où l'on a réindexé $j=\sigma(i)$ puis posé $\rho=\tau\sigma^{-1}$ (bijection de $\mathfrak S_p$), avec $\epsilon(\rho\sigma)=\epsilon(\rho)\epsilon(\sigma)$. Donc $[\,\cdot\,]\in\mathscr A_p(\mathbb R^p,\mathbb R)$. $\blacksquare$

**(b)** Pour $j$ fixé, $y\mapsto g(u_1,\dots,y,\dots,u_p)=[f(u_1),\dots,f(y),\dots,f(u_p)]$ est composée de $f$ (linéaire) et d'une application partielle de $[\,\cdot\,]$ (linéaire par (a)) : linéaire. Pour $\sigma\in\mathfrak S_p$, en posant $v=(f(u_1),\dots,f(u_p))$ : $g(u\cdot\sigma)=[v\cdot\sigma]=\epsilon(\sigma)[v]=\epsilon(\sigma)g(u)$ par (a). Donc $g\in\mathscr A_p(F,\mathbb R)$. $\blacksquare$

### Question 6

**(a)** Soit $f_e:E\to\mathbb R^p$, $y\mapsto(\langle e_1,y\rangle,\dots,\langle e_p,y\rangle)$ : linéaire. La $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_i=f_e(u_j)$, donc
$$\Omega_p(e)(u)=\det\big(f_e(u_1)|\cdots|f_e(u_p)\big)=[f_e(u_1),\dots,f_e(u_p)].$$
Par (5b), $\Omega_p(e)\in\mathscr A_p(E,\mathbb R)$. $\blacksquare$

**(b)** $\mathrm{Gram}(u,e)_{ij}=\langle u_i,e_j\rangle=\mathrm{Gram}(e,u)_{ji}$, donc $\mathrm{Gram}(u,e)={}^t\mathrm{Gram}(e,u)$ et $\Omega_p(u)(e)=\Omega_p(e)(u)$ (invariance du déterminant par transposition). $\blacksquare$

**(c)** D'abord $\mathscr A_p(E,\mathbb R)$ est un sous-espace vectoriel de $\mathcal F(E^p,\mathbb R)$ : il contient $0$ et si $f,g\in\mathscr A_p$, $\lambda\in\mathbb R$, $\lambda f+g$ est $p$-linéaire et $(\lambda f+g)(u\cdot\sigma)=\epsilon(\sigma)(\lambda f+g)(u)$. Par (a), $\Omega_p$ est bien à valeurs dans cet espace.

*Linéarité partielle :* fixons $i$ et $e_j$ ($j\ne i$) ; pour $y,y'\in E$, $\lambda\in\mathbb R$ et **tout** $u\in E^p$, en utilisant (b) puis la linéarité partielle de $\Omega_p(u)\in\mathscr A_p(E,\mathbb R)$ :
$$\Omega_p(\dots,\lambda y+y',\dots)(u)=\Omega_p(u)(\dots,\lambda y+y',\dots)=\lambda\,\Omega_p(u)(\dots,y,\dots)+\Omega_p(u)(\dots,y',\dots)
=\big(\lambda\,\Omega_p(\dots,y,\dots)+\Omega_p(\dots,y',\dots)\big)(u).$$

*Caractère alterné :* pour tout $u$ : $\Omega_p(e\cdot\sigma)(u)=\Omega_p(u)(e\cdot\sigma)=\epsilon(\sigma)\Omega_p(u)(e)=\epsilon(\sigma)\Omega_p(e)(u)$, donc $\Omega_p(e\cdot\sigma)=\epsilon(\sigma)\Omega_p(e)$.

Donc $\Omega_p\in\mathscr A_p\big(E,\mathscr A_p(E,\mathbb R)\big)$. $\blacksquare$

### Question 7

**(a)** Pour tout $u\in E^p$ :
$\mathrm{Gram}(e',u)_{ij}=\langle e_i',u_j\rangle=\sum_kM_{ik}\langle e_k,u_j\rangle=(M\,\mathrm{Gram}(e,u))_{ij}$,
donc $\Omega_p(e')(u)=\det(M)\,\Omega_p(e)(u)$ pour tout $u$, i.e. $\Omega_p(e')=\det(M)\,\Omega_p(e)$. $\blacksquare$

**(b)** *Si $e$ est liée :* soit $(\lambda_i)\ne0$ avec $\sum_i\lambda_ie_i=0$. Pour tout $u$, les lignes $L_i=(\langle e_i,u_j\rangle)_j$ de $\mathrm{Gram}(e,u)$ vérifient $\sum_i\lambda_iL_i=0$, donc $\det=0$ : $\Omega_p(e)=0$.

*Si $e$ est libre :* $W=\mathrm{Vect}(e)$ est de dimension $p$ ; soit $b$ une base orthonormée de $W$ (Gram–Schmidt) et $P\in M_p(\mathbb R)$ définie par $e_j=\sum_iP_{ij}b_i$ ($P$ inversible : matrice d'une base dans une base). Alors $\langle e_i,e_j\rangle=\sum_kP_{ki}P_{kj}$, soit
$$\mathrm{Gram}(e,e)={}^tP\,P,\qquad\text{donc}\qquad \Omega_p(e)(e)=\det(P)^2>0,$$
en particulier $\Omega_p(e)\ne0$. D'où l'équivalence. $\blacksquare$

**(c)** Si $e$ libre, $\Omega_p(e)(e)=\det(P)^2>0$ ; si $e$ liée, $\Omega_p(e)=0$ donc $\Omega_p(e)(e)=0$. Dans tous les cas $\Omega_p(e)(e)\ge0$. $\blacksquare$

### Question 8

**(a)** $\mathrm{Gram}(b,b)=I_p$ donc $\mathrm{vol}_p(b)=1$.

**(b)** Notons $G=\mathrm{Vect}(e_2,\dots,e_p)$ ($\mathrm{pr}$ = projection orthogonale sur $G^{\perp}$). Comme $e_1-\mathrm{pr}(e_1)\in G$ et que $(e_2,\dots,e_p)$ engendre $G$, écrivons $e_1-\mathrm{pr}(e_1)=\sum_{j\ge2}\lambda_je_j$. Posons $e'=(\mathrm{pr}(e_1),e_2,\dots,e_p)$ : alors $e_i'=\sum_jM_{ij}e_j$ avec $M$ triangulaire supérieure de diagonale $(1,\dots,1)$ (première ligne $(1,-\lambda_2,\dots,-\lambda_p)$), donc $\det M=1$. Or
$$\mathrm{Gram}(e',e')=M\,\mathrm{Gram}(e,e)\,{}^tM\quad\Longrightarrow\quad\det\mathrm{Gram}(e',e')=\det\mathrm{Gram}(e,e).$$
Par ailleurs $\mathrm{pr}(e_1)\perp e_j$ pour $j\ge2$, donc
$$\mathrm{Gram}(e',e')=\begin{pmatrix}\|\mathrm{pr}(e_1)\|^2&0\\0&\mathrm{Gram}(e_2^p,e_2^p)\end{pmatrix},\qquad
\det\mathrm{Gram}(e',e')=\|\mathrm{pr}(e_1)\|^2\,\mathrm{vol}_{p-1}(e_2^p)^2.$$
D'où $\mathrm{vol}_p(e)^2=\|\mathrm{pr}(e_1)\|^2\,\mathrm{vol}_{p-1}(e_2^p)^2$ et, par positivité, $\boxed{\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p)}$. $\blacksquare$

**(c)** (Inégalité de Hadamard.) Récurrence sur $p$. Pour $p=1$ : $\mathrm{vol}_1(e_1)=\|e_1\|$, égalité toujours (condition vide). Soit $p\ge2$ et $e$ libre. Alors $e_2^p$ est libre, $\mathrm{vol}_{p-1}(e_2^p)>0$, et $\mathrm{pr}(e_1)\ne0$ (sinon $e_1\in G$). En écrivant $e_1=\mathrm{pr}(e_1)+w$, $w\in G$, Pythagore donne $\|\mathrm{pr}(e_1)\|\le\|e_1\|$. Avec (b) et l'hypothèse de récurrence :
$$\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p)\le\|e_1\|\prod_{i=2}^p\|e_i\|=\prod_{i=1}^p\|e_i\|.$$
*Égalité :* tous les facteurs étant $>0$, elle équivaut à $\|\mathrm{pr}(e_1)\|=\|e_1\|$ **et** $\mathrm{vol}_{p-1}(e_2^p)=\prod_{i\ge2}\|e_i\|$. La première condition équivaut (Pythagore) à $w=0$, i.e. $e_1\perp e_j$ pour $j\ge2$ ; la seconde, par récurrence, à l'orthogonalité deux à deux de $(e_2,\dots,e_p)$. La conjonction équivaut à l'orthogonalité deux à deux de $e$. $\blacksquare$

### Question 9

**(a)** Comme en (7b) : $\langle e_i,e_j\rangle=\big({}^tP^e_b\,P^e_b\big)_{ij}$, donc $\det\mathrm{Gram}(e,e)=\det(P^e_b)^2$ et
$\mathrm{vol}_p(e)=|\det(P^e_b)|$. $\blacksquare$

**(b)** *Cas où $e$ ou $e'$ est liée :* alors $\Omega_p(e)=0$ ou $\Omega_p(e')=0$ (7b), et dans le second cas $\Omega_p(e)(e')=\Omega_p(e')(e)=0$ (6b). Le membre de gauche est nul et celui de droite $\ge0$ : l'inégalité est vraie.

*Cas où $e,e'$ sont libres :* posons $V=\mathrm{Vect}(e)$, $V'=\mathrm{Vect}(e')$, de dimension $p$, et soient $u,u'$ des familles données par la Partie I pour $(V,V')$ : $u$ est une b.o.n. de $V$, $u'$ une b.o.n. de $V'$ (3a + Remarque S). Soient $M,N\in GL_p(\mathbb R)$ telles que $e_i=\sum_jM_{ij}u_j$ et $e_i'=\sum_jN_{ij}u_j'$. Alors
$$\mathrm{Gram}(e,e')_{ij}=\Big\langle\sum_kM_{ik}u_k,\ \sum_lN_{jl}u_l'\Big\rangle=\big(M\,\mathrm{Gram}(u,u')\,{}^tN\big)_{ij},$$
d'où, en utilisant (4b)–(4c) ($\det\mathrm{Gram}(u,u')=\prod_k\cos\theta_k\in[0,1]$) :
$$|\Omega_p(e)(e')|=|\det M|\,|\det N|\,\prod_{k=1}^p\cos\theta_k\ \le\ |\det M|\,|\det N|.$$
Or $P^e_u={}^tM$, donc (9a) donne $\mathrm{vol}_p(e)=|\det M|$, et de même $\mathrm{vol}_p(e')=|\det N|$. D'où
$$|\Omega_p(e)(e')|\le\mathrm{vol}_p(e)\,\mathrm{vol}_p(e').\qquad\blacksquare$$

---

## Partie III

### Question 10

**(a)** Trois observations.

*(i)* Toute $\omega\in\mathscr A_p(E,\mathbb R)$ s'annule sur une famille ayant deux termes égaux : si $u_i=u_j$ ($i\ne j$), la transposition $\sigma=(i\ j)$ vérifie $u\cdot\sigma=u$, donc $\omega(u)=-\omega(u)=0$.

*(ii)* Pour $\alpha,\beta\in\mathcal I_p$ : $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$. En effet $\mathrm{Gram}(e_\alpha,e_\beta)_{kl}=\delta_{i_k,j_l}$. Si $\alpha=\beta$, cette matrice est $I_p$ ($\alpha$ injective). Si $\alpha\ne\beta$, il existe $k$ avec $i_k\notin\{j_1,\dots,j_p\}$ (tuples croissants distincts) : la $k$-ème ligne est nulle, le déterminant aussi.

*(iii)* Si $\omega\in\mathscr A_p(E,\mathbb R)$ s'annule sur tous les $e_\beta$, $\beta\in\mathcal I_p$, alors $\omega=0$. En effet pour $u\in E^p$, $u_j=\sum_ix_{ij}e_i$, la $p$-linéarité donne
$$\omega(u)=\sum_{(j_1,\dots,j_p)\in[\![1,d]\!]^p}x_{j_1,1}\cdots x_{j_p,p}\ \omega(e_{j_1},\dots,e_{j_p}).$$
Les termes à indices répétés sont nuls par (i) ; sinon, si $\beta=(m_1<\dots<m_p)$ est le réarrangement croissant et $\sigma\in\mathfrak S_p$ l'unique permutation avec $j_k=m_{\sigma(k)}$, alors $(e_{j_1},\dots,e_{j_p})=e_\beta\cdot\sigma$ et $\omega(e_{j_1},\dots,e_{j_p})=\epsilon(\sigma)\omega(e_\beta)=0$.

**Conclusion.** Soit $\omega'=\sum_{\alpha}\omega(e_\alpha)\Omega_p(e_\alpha)\in\mathscr A_p(E,\mathbb R)$. Par (ii), $\omega'(e_\beta)=\omega(e_\beta)$ pour tout $\beta\in\mathcal I_p$ ; (iii) appliqué à $\omega-\omega'$ donne $\omega=\omega'$. $\blacksquare$

**(b)** La formule (1) définit une forme **bilinéaire symétrique** (somme finie de produits des formes linéaires $\omega\mapsto\omega(e_\alpha)$), avec $\langle\omega,\omega\rangle=\sum_\alpha\omega(e_\alpha)^2\ge0$, nulle ssi $\omega(e_\alpha)=0$ pour tout $\alpha$, c'est-à-dire ssi $\omega=0$ par (a) : c'est un **produit scalaire**.

La famille $(\Omega_p(e_\alpha))_{\alpha}$ est génératrice par (a), libre (si $\sum c_\alpha\Omega_p(e_\alpha)=0$, l'évaluation en $e_\beta$ donne $c_\beta=0$ par (ii)), et orthonormée :
$\langle\Omega_p(e_\alpha),\Omega_p(e_{\alpha'})\rangle=\sum_\beta\delta_{\alpha\beta}\delta_{\alpha'\beta}=\delta_{\alpha\alpha'}$. C'est donc une **base orthonormée**, et
$$\dim\mathscr A_p(E,\mathbb R)=\#\mathcal I_p=\binom dp.\qquad\blacksquare$$

**(c)** Ici $p=d-1$ (donc $d\ge2$) et $\dim\mathscr A_{d-1}(E,\mathbb R)=\binom d{d-1}=d=\dim E$. Pour $v\in E^d$, notons $\det_e(v)$ le déterminant des coordonnées de $v$ dans la b.o.n. $e$ ; cette matrice de coordonnées est exactement $\mathrm{Gram}(e,v)$, donc $\det_e=\Omega_d(e)\in\mathscr A_d(E,\mathbb R)$ (6a appliqué avec l'entier $d$). Définissons
$$\varphi:E\to\mathscr A_{d-1}(E,\mathbb R),\qquad \varphi(x)(u_1,\dots,u_{d-1})=\det{}_e(u_1,\dots,u_{d-1},x).$$

* $\varphi(x)\in\mathscr A_{d-1}(E,\mathbb R)$ : les applications partielles de $\det_e$ sont linéaires ; pour $\sigma\in\mathfrak S_{d-1}$ et $\hat\sigma\in\mathfrak S_d$ son prolongement fixant $d$, on a $(u\cdot\sigma,x)=(u,x)\cdot\hat\sigma$ et $\epsilon_d(\hat\sigma)=\epsilon_{d-1}(\sigma)$ (le morphisme $\sigma\mapsto\epsilon_d(\hat\sigma)$ vaut $-1$ sur les transpositions, donc coïncide avec $\epsilon_{d-1}$ par unicité), d'où le caractère alterné.
* $\varphi$ est linéaire (dernière application partielle de $\det_e$).
* Les éléments de $\mathcal I_{d-1}$ sont les $\hat l=(1,\dots,l-1,l+1,\dots,d)$. Or $\varphi(e_k)(e_{\hat l})=\det_e(e_1,\dots,\widehat{e_l},\dots,e_d,e_k)$ vaut $0$ si $k\ne l$ (argument répété, cf. 10a(i)), et $(-1)^{d-k}$ si $k=l$ (le réarrangement est le cycle $(k\ k{+}1\cdots d)$, de signature $(-1)^{d-k}$, et $\det_e(e)=1$). Par (10a) :
$$\varphi(e_k)=(-1)^{d-k}\,\Omega_{d-1}(e_{\hat k}).$$

La famille $(\varphi(e_k))_{1\le k\le d}$ est donc **orthonormée** (10b), de cardinal $d=\dim\mathscr A_{d-1}(E,\mathbb R)$ : c'est une b.o.n. Ainsi $\varphi$ est linéaire, envoie une b.o.n. de $E$ sur une b.o.n. de $\mathscr A_{d-1}(E,\mathbb R)$ : pour $x=\sum x_ke_k$, $y=\sum y_ke_k$, $\langle\varphi(x),\varphi(y)\rangle=\sum_kx_ky_k=\langle x,y\rangle$. **$\varphi$ est une isométrie (linéaire bijective) de $E$ sur $\mathscr A_{d-1}(E,\mathbb R)$.** $\blacksquare$

### Question 11

Par (10a) appliqué à $\omega=\Omega_p(u)$, puis évaluation en $v$ et (6b) :
$$\Omega_p(u)(v)=\sum_{\alpha\in\mathcal I_p}\Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha)(v)
=\sum_{\alpha\in\mathcal I_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha)
=\big\langle\Omega_p(u),\Omega_p(v)\big\rangle.\qquad\blacksquare$$

*(C'est la formule de Cauchy–Binet ; elle redonne 7c et 9b par Cauchy–Schwarz.)*

### Question 12

Soit $f$ une autre b.o.n. de $E$ et $\langle\cdot,\cdot\rangle_f$ le produit associé par (1). Les preuves de (10a) et (11) n'utilisent que l'orthonormalité de la base ; donc pour **tous** $u,v\in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e=\Omega_p(u)(v)=\det\mathrm{Gram}(u,v)=\langle\Omega_p(u),\Omega_p(v)\rangle_f.$$
La forme bilinéaire $B=\langle\cdot,\cdot\rangle_e-\langle\cdot,\cdot\rangle_f$ s'annule donc sur tous les couples $(\Omega_p(u),\Omega_p(v))$ ; or $\{\Omega_p(u):u\in E^p\}$ contient la base $(\Omega_p(e_\alpha))_\alpha$, donc engendre $\mathscr A_p(E,\mathbb R)$. Par bilinéarité, $B=0$ : $\langle\cdot,\cdot\rangle_e=\langle\cdot,\cdot\rangle_f$, et la valeur commune sur les générateurs, $\det\mathrm{Gram}(u,v)$, ne fait intervenir que le produit scalaire de $E$. $\blacksquare$

---

## Partie IV

### Question 13

**(a)** $(\Leftarrow)$ Si $\mathrm{Vect}(e)=\mathrm{Vect}(e')=:V$, alors $e,e'$ sont deux bases de $V$ et il existe $M\in GL_p(\mathbb R)$ avec $e_i'=\sum_jM_{ij}e_j$ ; (7a) donne $\Omega_p(e')=\det(M)\Omega_p(e)$ : colinéaires.

$(\Rightarrow)$ Pour $\omega\in\mathscr A_p(E,\mathbb R)$, posons
$$N(\omega)=\{x\in E\ :\ \forall (u_2,\dots,u_p)\in E^{p-1},\ \omega(x,u_2,\dots,u_p)=0\}$$
(pour $p=1$ : $N(\omega)=\ker\omega$). C'est un sous-espace de $E$ et $N(\lambda\omega)=N(\omega)$ si $\lambda\ne0$.

**Lemme :** si $e$ est libre, $N(\Omega_p(e))=\mathrm{Vect}(e)^{\perp}$. Soit $V=\mathrm{Vect}(e)$ et $\pi$ la projection orthogonale sur $V$.
— Si $x\in V^{\perp}$ : la première colonne de $\mathrm{Gram}(e,(x,u_2,\dots,u_p))$ est nulle, donc $x\in N(\Omega_p(e))$.
— Si $x\notin V^{\perp}$ : $\pi(x)\ne0$ ; on complète en une base $v=(\pi(x),v_2,\dots,v_p)$ de $V$. Comme $\langle e_i,x\rangle=\langle e_i,\pi(x)\rangle$ ($e_i\in V$),
$$\Omega_p(e)(x,v_2,\dots,v_p)=\Omega_p(e)(v)\overset{(6b)}{=}\Omega_p(v)(e)\overset{(7a)}{=}\det(M)\,\Omega_p(e)(e)=\det(M)\,\mathrm{vol}_p(e)^2\ne0,$$
($v_i=\sum_jM_{ij}e_j$, $M$ inversible), donc $x\notin N(\Omega_p(e))$. ∎

Si $\Omega_p(e)$ et $\Omega_p(e')$ sont colinéaires, elles sont non nulles (7b), donc $\Omega_p(e')=\lambda\Omega_p(e)$ avec $\lambda\ne0$, d'où $\mathrm{Vect}(e')^{\perp}=N(\Omega_p(e'))=N(\Omega_p(e))=\mathrm{Vect}(e)^{\perp}$, et en prenant l'orthogonal : $\mathrm{Vect}(e)=\mathrm{Vect}(e')$. $\blacksquare$

**(b)** *Existence.* Soit $e^0\in C$. Le procédé de Gram–Schmidt fournit une b.o.n. $b$ de $V$ telle que $P^{e^0}_b$ soit triangulaire supérieure à diagonale $>0$ ; donc $\det_b(e^0)>0$ et $b\in C$. Posons $\Psi(V,C)=\Omega_p(b)$. Soit $e\in C$ quelconque et $M$ telle que $e_i=\sum_jM_{ij}b_j$ (donc $P^e_b={}^tM$). Alors :
* (7a) : $\Omega_p(e)=\det(M)\,\Omega_p(b)$ ;
* $e$ et $b$ sont dans la même classe : $\det_b(e)=\det(P^e_b)=\det M>0$ ;
* (9a) : $\mathrm{vol}_p(e)=|\det P^e_b|=\det M$.

D'où $\Omega_p(e)=\mathrm{vol}_p(e)\,\Psi(V,C)$ pour tout $e\in C$.

*Unicité.* Si $\Psi_1,\Psi_2$ conviennent, prendre $e=b\in C$ : $\Omega_p(b)=\mathrm{vol}_p(b)\Psi_i=\Psi_i$ pour $i=1,2$, donc $\Psi_1=\Psi_2$. $\blacksquare$

### Question 14

**(a)** *Norme 1.* Avec $b$ b.o.n. de $V$ dans $C$ : $\Psi(V,C)=\Omega_p(b)$ et, par (11),
$$\|\Omega_p(b)\|^2=\langle\Omega_p(b),\Omega_p(b)\rangle=\Omega_p(b)(b)=\det I_p=1.$$

*Injectivité.* Si $\Psi(V,C)=\Psi(V',C')$, prenons $b\in C$, $b'\in C'$ des b.o.n. comme ci-dessus : $\Omega_p(b)=\Omega_p(b')\ne0$. Par (13a), $V=\mathrm{Vect}(b)=\mathrm{Vect}(b')=V'$. Si $b_i'=\sum_jM_{ij}b_j$, (7a) donne $\det M=1>0$, donc $\det_b(b')=\det({}^tM)=1>0$ : $b$ et $b'$ sont dans la même classe d'orientation de $V$, i.e. $C=C'$. Donc $(V,C)=(V',C')$. $\blacksquare$

**(b)** Posons $K=\{b\in E^p:\langle b_i,b_j\rangle=\delta_{ij}\ \forall i,j\}$ (familles orthonormées).

* $K$ est **compact** : fermé (image réciproque d'un point par $b\mapsto(\langle b_i,b_j\rangle)_{i,j}$, continue) et borné ($\|b_i\|=1$) dans $E^p$ de dimension finie.
* $\Omega_p:E^p\to\mathscr A_p(E,\mathbb R)$ est **continue** : dans la b.o.n. $(\Omega_p(e_\alpha))_\alpha$ (10b), les coordonnées de $\Omega_p(u)$ sont $\langle\Omega_p(u),\Omega_p(e_\alpha)\rangle\overset{(11)}{=}\det\mathrm{Gram}(u,e_\alpha)$, fonctions polynomiales des $\langle u_i,e_j\rangle$, continues en $u$.
* **$\Omega_p(K)=\Psi(\widetilde{\mathrm{Gr}}(p,E))$** : si $b\in K$, $V=\mathrm{Vect}(b)$ est de dimension $p$ et, $C$ désignant la classe de $b$, la propriété (13b) appliquée à $e=b$ donne $\Psi(V,C)=\Omega_p(b)$ ; réciproquement tout $\Psi(V,C)$ est un $\Omega_p(b)$, $b\in K$ (13b).

Donc $\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(K)$ est **compacte** (image continue d'un compact). $\blacksquare$

### Question 15

Notons $X=\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(K)$.

**Cas $p=d$ : $X$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, qui a exactement deux orientations : $\widetilde{\mathrm{Gr}}(d,E)$ a deux éléments. Si $b$ est une b.o.n. de $E$ dans la classe $C$, alors $\tilde b=(-b_1,b_2,\dots,b_d)$ est une b.o.n. de la classe opposée ($\det_b(\tilde b)=-1$) et $\Omega_d(\tilde b)=-\Omega_d(b)$ (linéarité partielle). Donc $X=\{\omega_0,-\omega_0\}$ avec $\|\omega_0\|=1$. Si $\gamma:[0,1]\to X$ était un chemin continu de $\omega_0$ à $-\omega_0$, alors $t\mapsto\langle\gamma(t),\omega_0\rangle$ serait continue, à valeurs dans $\{\pm1\}$, passant de $1$ à $-1$ : contradiction avec le théorème des valeurs intermédiaires.

**Cas $p\le d-1$ : $X$ est connexe par arcs.** Tout chemin continu $t\mapsto b(t)\in K$ fournit un chemin continu $t\mapsto\Omega_p(b(t))$ **dans $X$** (continuité de $\Omega_p$, et $\Omega_p(K)=X$).

*Étape 1 (renversement d'orientation).* Soit $V$ de dimension $p$, d'orientations $C$ et $\bar C$, et $b\in C$ une b.o.n. de $V$. Comme $\dim V^{\perp}=d-p\ge1$, soit $n\in V^{\perp}$ unitaire. Pour $t\in[0,1]$ :
$$b(t)=\big(\cos(\pi t)\,b_1+\sin(\pi t)\,n,\ b_2,\dots,b_p\big)\in K$$
(car $b_1\perp n$ unitaires, et $n,b_1\perp b_j$ pour $j\ge2$). On a $b(0)=b$ et $b(1)=(-b_1,b_2,\dots,b_p)=:\tilde b$, b.o.n. de $V$ avec $\det_b(\tilde b)=-1<0$, donc $\tilde b\in\bar C$. Le chemin $t\mapsto\Omega_p(b(t))$ relie dans $X$ : $\Psi(V,C)=\Omega_p(b)$ à $\Psi(V,\bar C)=\Omega_p(\tilde b)$.

*Étape 2 (entre deux sous-espaces, via 3d).* Soient $V,V'$ de dimension $p$ et $u,u'$ les familles de la Partie I : $u$ (resp. $u'$) est une b.o.n. de $V$ (resp. $V'$), les $W_k=\mathrm{Vect}(u_k,u_k')$ sont deux à deux orthogonaux (3d) et $\langle u_k,u_k'\rangle=\cos\theta_k$, $\theta_k\in[0,\pi/2]$ (4a). Pour chaque $k$ :
* si $\theta_k=0$, alors $u_k'=u_k$ (P3) et on pose $u_k(t)=u_k$ ;
* sinon $\sin\theta_k>0$ ; $w_k=\dfrac{u_k'-\cos\theta_k\,u_k}{\sin\theta_k}\in W_k$ est unitaire et orthogonal à $u_k$ (calcul direct : $\|u_k'-\cos\theta_ku_k\|^2=\sin^2\theta_k$), et on pose
$$u_k(t)=\cos(t\theta_k)\,u_k+\sin(t\theta_k)\,w_k\in W_k,\qquad u_k(0)=u_k,\quad u_k(1)=u_k'.$$

Pour tout $t$, $u(t)=(u_1(t),\dots,u_p(t))$ est **orthonormée** : chaque $u_k(t)$ est unitaire dans $W_k$, et $W_k\perp W_l$ pour $k\ne l$ donne $\langle u_k(t),u_l(t)\rangle=0$. Donc $t\mapsto\Omega_p(u(t))$ est un chemin de $X$ reliant $\Omega_p(u)$ à $\Omega_p(u')$.

*Conclusion.* Soient $(V,C),(V',C')\in\widetilde{\mathrm{Gr}}(p,E)$, et $C_u$, $C_{u'}$ les classes de $u$, $u'$. On relie dans $X$ :
$$\Psi(V,C)\ \xrightarrow{\ \text{Étape 1 (ou chemin constant si }C=C_u)\ }\ \Psi(V,C_u)=\Omega_p(u)\ \xrightarrow{\ \text{Étape 2}\ }\ \Omega_p(u')=\Psi(V',C_{u'})\ \xrightarrow{\ \text{Étape 1 ou constant}\ }\ \Psi(V',C'),$$
en utilisant qu'il n'y a que deux orientations (si $C\ne C_u$ alors $C_u=\bar C$). La concaténation de ces chemins continus est un chemin continu de $X$.

**Bilan : $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est connexe par arcs si et seulement si $p\le d-1$.** $\blacksquare$

---

*Remarque finale.* Les questions 13–15 construisent le **plongement de Plücker** de la grassmannienne orientée $\widetilde{\mathrm{Gr}}(p,E)$ dans la sphère unité de $\mathscr A_p(E,\mathbb R)\simeq\Lambda^p E^*$, et montrent que son image est compacte, connexe par arcs si $p<d$, et réduite à deux points antipodaux si $p=d$.