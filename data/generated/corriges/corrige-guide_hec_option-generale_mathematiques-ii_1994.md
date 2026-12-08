# HEC Option générale — Mathématiques II 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Pourquoi ne pas faire un seul test pour plusieurs individus ? Un résultat négatif règle le cas du groupe entier, mais un résultat positif oblige à tester chacun de ses membres. Pour choisir la taille du groupe, il faut donc comparer deux nombres : les tests économisés en regroupant les prélèvements et les tests individuels à faire ensuite.

La **partie I** (Q1 à Q8) prépare cette comparaison par l'étude de $f_a(x)=1/x-e^{-ax}$. Deux fonctions auxiliaires jouent des rôles différents : l'une localise les zéros de $f_a$, l'autre ses extremums. La **partie II** (Q9 à Q14, soit II.1 à II.6) explique le sens de $f_a$ dans le problème de détection. La loi binomiale donne le coût moyen ; la difficulté est de passer du minimum sur les réels au minimum sur les entiers.

**Organisation sur quatre heures.** Les tableaux de variations et la loi du nombre de groupes positifs sont des points d'entrée accessibles. On peut consacrer environ une heure trois quarts à l'analyse, autant à la modélisation et à la recherche de l'optimum, et garder une demi-heure pour les calculs numériques et la relecture. Si la fin de la partie I résiste, traiter tout de même II.1 : il suffit d'y compter des tests.

## Partie I — Étude de $f_a$

On travaille sur $]0,+\infty[$, à paramètre $a>0$ fixé. **Rappel de cours :** sur un intervalle, une fonction continue et strictement monotone prend exactement une fois chaque valeur comprise entre ses valeurs aux extrémités, avec exclusion des limites non atteintes.

### Q1
> [!INDICATION]
> Étudier le numérateur de la dérivée du quotient. Pour construire la courbe, ajouter aux variations les limites aux deux bornes et l'intersection avec l'axe horizontal.

> [!INDICATION]
> Pour compter les solutions, déplacer la droite horizontale de hauteur $a$. Regarder séparément les deux côtés du maximum.

#### Solution

**I.1 a)** En dérivant $g(x)=(\ln x)/x$, on obtient
$$g'(x)=\frac{1-\ln x}{x^2}.$$
Le dénominateur est strictement positif. Le numérateur est positif avant $e$, nul en $e$ puis négatif. En $0^+$, le numérateur de $g$ tend vers $-\infty$ et son dénominateur vers $0^+$ : $g(x)\to-\infty$. À l'autre extrémité, $\ln x=o(x)$, donc $g(x)\to0$. Voici le tableau avec le point où la courbe coupe l'axe :

| $x$ | $0^+$ | | $1$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $+$ | $+$ | $0$ | $-$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $1/e$ | $\searrow$ | $0$ |

Pour le tracé, le point le plus haut est $(e,1/e)$, non $(1,0)$. La branche de droite se rapproche de l'axe sans le recouper.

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

**b)** Si $0<a<1/e$, le segment de courbe entre les abscisses $1$ et $e$ rencontre la droite $y=a$ exactement une fois. Sur $]e,+\infty[$, la fonction décroît de $1/e$ vers $0$ : il y a aussi une et une seule rencontre. Enfin, avant $1$, $g$ est négative. Les deux solutions sont donc situées par
$$\boxed{1<u(a)<e<v(a).}$$

**c)** Au niveau $a=1/e$, les deux branches se rejoignent et on ne compte le point d'abscisse $e$ qu'une fois. Au-dessus, il n'y a plus d'intersection. Le nombre de solutions est donc **$2$, $1$ ou $0$ selon que $a$ est inférieur, égal ou supérieur à $1/e$**, dans le domaine $a>0$ de l'énoncé.

### Q2
> [!INDICATION]
> Chercher d'abord où $h_a$ est maximale pour un paramètre fixé. C'est la valeur de ce maximum, et non son abscisse, qu'il faut comparer à zéro.

#### Solution

**I.2 a)** Pour $h_a(x)=2\ln x+\ln a-ax$, la dérivée est
$$h_a'(x)=\frac{2-ax}{x}.$$
Elle est positive, puis négative, de part et d'autre de $2/a$. En $0^+$, le terme $2\ln x$ entraîne la limite $-\infty$. En $+\infty$, le terme $-ax$ l'emporte sur le logarithme et donne la même limite. Il reste à calculer l'ordonnée du sommet :
$$\begin{aligned}
h_a(2/a)&=2\ln(2/a)+\ln a-2\\
&=\ln\!\left(\frac4{ae^2}\right).
\end{aligned}$$

| $x$ | $0^+$ | | $2/a$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h_a'(x)$ | | $+$ | $0$ | $-$ | |
| $h_a(x)$ | $-\infty$ | $\nearrow$ | $\ln(4/(ae^2))$ | $\searrow$ | $-\infty$ |

**b)** Pour $0<a<4/e^2$, le maximum est positif. La première branche, continue et strictement croissante, coupe l'axe avant d'atteindre ce maximum ; la seconde, strictement décroissante, le recoupe. Cela donne
$$\boxed{0<r(a)<2/a<s(a).}$$

**c)** Pour $a=4/e^2$, $h_a(x)\leq0$ et ne s'annule qu'en $2/a$. Pour $a>4/e^2$, même le maximum est strictement négatif. On a **deux zéros** dans le cas b), **un** dans le cas d'égalité et **aucun** dans le dernier cas.

> [!METHODE]
> Garder les deux seuils distincts : $1/e$ est la hauteur maximale de $g$, tandis que $4/e^2$ est la valeur du paramètre qui rend nul le maximum de $h_a$.

### Q3
> [!INDICATION]
> À abscisse fixée, classer les deux exponentielles entre $0$ et $1$ avant de les retrancher de $1/x$.

#### Solution

**I.3** De $0<a<b$ et $x>0$, on tire $-bx<-ax<0$. L'exponentielle étant strictement croissante,
$$0<e^{-bx}<e^{-ax}<1.$$
La soustraction renverse l'ordre, d'où
$$\boxed{\frac1x-1<f_a(x)<f_b(x)<\frac1x.}$$

Il s'agit d'une comparaison **en fonction du paramètre**, à $x$ fixé : augmenter $a$ élève la courbe. Elle ne dit pas que $x\mapsto f_a(x)$ est croissante.

### Q4
> [!INDICATION]
> À gauche, repérer lequel des deux termes n'est pas borné. À droite, multiplier par $x$ pour faire apparaître une comparaison entre puissance et exponentielle.

#### Solution

**I.4 a)** Quand $x\to0^+$, $e^{-ax}\to1$ : ainsi $f_a(x)=1/x-1+o(1)$. En particulier,
$$\boxed{f_a(x)\longrightarrow+\infty.}$$
L'axe des ordonnées est une asymptote verticale.

**b)** Quand $x\to+\infty$, on part du produit exact
$$xf_a(x)=1-xe^{-ax}.$$
Comme $a>0$, $xe^{-ax}\to0$. On obtient donc
$$\boxed{xf_a(x)\longrightarrow1.}$$
Cela précise la limite de la fonction elle-même : $f_a(x)\sim1/x$, donc elle tend vers $0$ et est positive pour $x$ assez grand. La courbe arrive **au-dessus** de l'asymptote horizontale $y=0$, tout en restant **au-dessous** de la courbe $y=1/x$ par Q3.

### Q5
> [!INDICATION]
> Pour comparer deux termes positifs, il est permis de comparer leurs logarithmes. Appliquer cette idée aux termes de la différence, pas à la différence elle-même.

#### Solution

**I.5 a)** Écrire que $f_a(x)>0$ revient à comparer $1/x$ et $e^{-ax}$. La stricte croissance de $\ln$ donne
$$\begin{aligned}
f_a(x)>0&\iff -\ln x>-ax\\
&\iff a>\frac{\ln x}{x}.
\end{aligned}$$
La même comparaison vaut avec $=$ ou $<$. Donc **$f_a(x)$ a le signe de $a-g(x)$**.

**b)** Pour lire le signe sur le tracé de Q1, regarder si la droite $y=a$ est **au-dessus** de la courbe de $g$. Par exemple, si elle se trouve sous le sommet et si $u<x<v$, c'est la courbe qui est au-dessus : $f_a(x)$ est alors négatif.

| Paramètre | Signe positif | Zéros | Signe négatif |
|---|---|---|---|
| $0<a<1/e$ | $]0,u[\ \cup\ ]v,+\infty[$ | $u(a),v(a)$ | $]u,v[$ |
| $a=1/e$ | $]0,e[\ \cup\ ]e,+\infty[$ | $e$ | nulle part |
| $a>1/e$ | $]0,+\infty[$ | aucun | nulle part |

> [!PIEGE]
> Lorsque $a=1/e$, il y a un zéro mais pas de changement de signe. La droite de niveau touche la courbe de $g$ au sommet.

### Q6
> [!INDICATION]
> Multiplier la dérivée par un facteur strictement positif qui supprime son dénominateur. Comparer alors un produit à $1$ à l'aide de son logarithme.

#### Solution

**I.6 a)** La dérivée de $-e^{-ax}$ est **positive**. On trouve
$$f_a'(x)=-\frac1{x^2}+ae^{-ax}.$$
Le produit $ax^2e^{-ax}$ est strictement positif et son logarithme vaut $h_a(x)$. Ainsi,
$$x^2f_a'(x)=e^{h_a(x)}-1.$$
Puisque $e^t-1$ a le signe de $t$, **$f_a'$ a le signe de $h_a$**.

**b)** Reprenons le maximum calculé en Q2.

- Si $a>4/e^2$, $h_a$ est strictement négative : $f_a$ décroît de $+\infty$ vers $0$.
- Si $a=4/e^2$, la dérivée est négative sauf en $2/a$, où elle est nulle. La fonction est encore **strictement décroissante**, car elle l'est de part et d'autre de ce point.
- Si $0<a<4/e^2$, $h_a$ est strictement positive seulement entre ses deux racines $r$ et $s$. Les limites de Q4 complètent alors le tableau :

| $x$ | $0^+$ | | $r$ | | $s$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f_a'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f_a(x)$ | $+\infty$ | $\searrow$ | $f_a(r)$ | $\nearrow$ | $f_a(s)$ | $\searrow$ | $0$ |

À ce stade, un minimum **local** est établi en $r$. La branche qui redescend vers $0$ explique pourquoi le caractère global du minimum mérite une justification.

### Q7
> [!INDICATION]
> Évaluer la dérivée aux deux zéros de la fonction. En un tel point, la relation d'annulation permet d'éliminer l'exponentielle.

> [!INDICATION]
> Combiner le signe de ces deux pentes avec le tableau de Q6. Pour conclure sur le minimum global, utiliser aussi la zone de signe négatif de Q5.

#### Solution

**I.7 a)** On se place dans le cas $0<a<1/e$. Les deux zéros $u,v$ de $f_a$ et les deux zéros $r,s$ de $f_a'$ existent, puisque $1/e<4/e^2$.

Soit $w$ égal à $u$ ou à $v$. Comme $e^{-aw}=1/w$, on a $aw=\ln w$. On remplace **dans la formule de la dérivée déjà calculée** :
$$\begin{aligned}
f_a'(w)&=-\frac1{w^2}+\frac a w\\
&=\frac{\ln w-1}{w^2}.
\end{aligned}$$
Or $u<e<v$. La pente est donc positive en $v$, ce qui place $v$ dans $]r,s[$, le seul intervalle de croissance. Elle est négative en $u$, qui ne peut pas se situer après $s$ puisqu'il précède $v$. Il vient
$$\boxed{u<r<v<s.}$$

Entre $u$ et $v$, $f_a$ est négative et prend sa plus petite valeur en $r$, car elle décroît jusque-là puis croît. Les points extérieurs à cet intervalle ne peuvent donner une valeur plus petite : $f_a$ y est positive ou nulle. **Le minimum global est atteint en $r$ seulement.**

**b)** Sur un croquis, placer d'abord les zéros $u,v$ sur l'axe et les extremums de part et d'autre de cet axe : $f_a(r)<0$, $f_a(s)>0$. Relier en respectant les sens de variation ; les tangentes sont horizontales aux deux extremums.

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

La branche de gauche est asymptote à $x=0$ ; celle qui suit le maximum local d'abscisse $s$ est asymptote à $y=0$. Le dessin n'impose aucun rapport d'échelle entre les quatre abscisses.

### Q8
> [!INDICATION]
> Utiliser l'équation vérifiée par $r$ plutôt que chercher une formule explicite en fonction de $a$ seul.

> [!INDICATION]
> Pour évaluer l'exponentielle qui intervient, commencer par borner $ar$ à l'aide de Q2. Pour le dernier équivalent, regrouper les termes de façon à obtenir une somme de quantités positives.

#### Solution

**I.8 a)** On a $h_a(r)=0$, soit $\ln(ar^2)=ar$. Après exponentiation et prise de la racine positive :
$$\boxed{\sqrt a\,r=e^{ar/2},\qquad r=\frac{e^{ar/2}}{\sqrt a}.}$$

**b)** Il serait prématuré de remplacer $e^{ar/2}$ par $1$ : $a$ tend vers $0$, mais $r$ dépend de $a$. On sait en revanche que $r<2/a$, d'où $ar/2<1$. La relation précédente donne alors
$$0<ar=\sqrt a\,e^{ar/2}<e\sqrt a.$$
Par encadrement, $ar\to0$. Cette fois, la continuité de l'exponentielle permet de conclure :
$$\boxed{\sqrt a\,r(a)\to1,\qquad r(a)\sim\frac1{\sqrt a}.}$$

**c)** Dans $m(a)=1/r-e^{-ar}$, le premier terme tend vers $0$ puisque $r\to+\infty$. L'exponentielle tend vers $1$ puisque $ar\to0$. Ainsi **$m(a)\to-1$**.

**d)** Pour connaître la vitesse de cette convergence, écrire
$$m(a)+1=\frac1r+\bigl(1-e^{-ar}\bigr).$$
D'une part, $1/r\sim\sqrt a$. D'autre part, $1-e^{-t}\sim t$ en $0$, et $ar\sim\sqrt a$. Les deux contributions ont donc le même ordre et le même signe :
$$\boxed{m(a)+1\sim2\sqrt a.}$$

> [!METHODE]
> Dans une équation implicite, un premier encadrement assez grossier peut suffire à obtenir une limite ; on reporte ensuite cette limite dans l'équation pour obtenir l'équivalent précis.

## Partie II — Étude du poolage

Les $N=n\ell$ individus sont indépendants ; le test d'un groupe est parfait. Le coût que l'on optimise est une **espérance**, non le plus grand nombre de tests possible. On considère les tailles entières positives comme dans la propriété (MIN) ; l'effectif testé doit être un multiple de la taille retenue.

### Q9
> [!INDICATION]
> Distinguer les tests effectués dans tous les cas des tests supplémentaires. L'unité à compter pour la seconde étape est le groupe positif, pas l'individu porteur.

> [!INDICATION]
> Pour identifier la loi de $X$, traduire « groupe négatif » en événements individuels, puis examiner l'indépendance d'un groupe à l'autre.

#### Solution

**II.1 a)** Le test initial est toujours réalisé pour chacun des $n$ groupes. Ensuite, pour chaque groupe positif, les $\ell$ prélèvements sont testés individuellement, quel que soit le nombre de porteurs du groupe. On obtient donc
$$\boxed{T=n+\ell X.}$$

**b)** Chaque individu est non porteur avec probabilité $1-p$. Il faut que **tous** les individus de $G_i$ soient non porteurs pour que $H_i$ soit négatif. Par indépendance,
$$\boxed{\mathbb P(H_i\text{ négatif})=(1-p)^\ell.}$$

**c)** Soit $I_i$ l'indicatrice de positivité du groupe $i$. Elle suit une loi de Bernoulli de paramètre $\theta=1-(1-p)^\ell$. Deux groupes distincts ne mobilisent aucun individu en commun ; plus généralement, les $n$ indicatrices sont mutuellement indépendantes. Leur somme est $X$, d'où
$$\boxed{X\sim\mathcal B(n,\theta).}$$
En particulier, pour $k$ entier compris entre $0$ et $n$,
$$\mathbb P(X=k)=\binom nk\theta^k(1-\theta)^{n-k}.$$
L'espérance est $\mathbb E(X)=n\theta$.

**d)** En prenant l'espérance du décompte de a) puis en divisant par $N$, on fait apparaître un coût par personne :
$$\begin{aligned}
\frac{\mathbb E(T)}N
&=\frac{n}{N}+\frac{\ell n}{N}\bigl[1-(1-p)^\ell\bigr]\\
&=\frac1\ell+1-(1-p)^\ell.
\end{aligned}$$
Poser $a=-\ln(1-p)$ transforme la puissance en $e^{-a\ell}$. On retrouve exactement la fonction de la première partie :
$$\boxed{\mathbb E(T)=N(1+f_a(\ell)).}$$

> [!METHODE]
> Le terme $1/\ell$ est le coût du test de groupe rapporté à une personne. Le terme $1-(1-p)^\ell$ est la probabilité qu'il faille en plus tester cette personne individuellement. Cette lecture servira à la dernière question.

### Q10
> [!INDICATION]
> Réécrire l'hypothèse sur $p$ sous la forme d'une inégalité concernant trois individus non porteurs. Pour situer $a$, utiliser ensuite la courbe de $g$.

#### Solution

**II.2 a)** On suppose $p<1-3^{-1/3}$ : la probabilité individuelle $1-p$ est donc supérieure à $3^{-1/3}$. En élevant au cube,
$$(1-p)^3>\frac13.$$
Ainsi $f_a(3)=1/3-(1-p)^3<0$. D'après Q9, **$\mathbb E(T)<N$ pour des groupes de trois**. Les deux méthodes identifient tous les porteurs ; le poolage est plus économique en moyenne.

**b)** L'inégalité précédente s'écrit aussi $3\ln(1-p)>-\ln3$. En changeant de signe et en divisant par trois, on obtient $a<(\ln3)/3$. Or cette borne est $g(3)$. Le maximum de $g$ étant atteint seulement en $e\ne3$, on conclut :
$$\boxed{0<a<g(3)<g(e)=1/e.}$$
Toutes les informations de Q7 sur le minimum s'appliquent donc pour la suite.

> [!PIEGE]
> Le gain n'est pas assuré lors de chaque réalisation. Par exemple, si tous les groupes sont positifs, on aura effectué les $N$ tests individuels **et** les $n$ tests de groupe.

### Q11
> [!INDICATION]
> Un entier témoin donne déjà une valeur strictement négative de $f_a$. S'en servir pour éliminer toute la branche de droite qui redescend vers zéro.

> [!INDICATION]
> Parmi les entiers encore en compétition, déplacer d'une unité vers le minimum réel tout entier qui en est trop éloigné. Pour examiner les très petites tailles, poser $q=1-p$ et comparer les coûts par différence.

#### Solution

**II.3 a)** Une fonction sur les entiers positifs n'atteint pas nécessairement son infimum : il faut ici prouver l'existence d'un minimum. Or $f_a(3)<0$, tandis que $f_a$ est négative **seulement** entre $u$ et $v$. Les entiers de $]u,v[$ forment un ensemble fini contenant $3$. Le plus petit coût sur cet ensemble est strictement négatif et bat tous les coûts à l'extérieur. Il y a donc au moins un entier vérifiant (MIN).

Notons $j=\lfloor r(a)\rfloor$. Il est positif puisque $r>u>1$.

- Si $k<j$, alors $k<k+1\leq r$. La fonction décroît strictement jusqu'à $r$ : passer à $k+1$ améliore le coût.
- Si $k>j+1$ est un entier de $]u,v[$, alors $r<k-1<k<v<s$. La fonction croît strictement sur cet intervalle : passer à $k-1$ améliore le coût.

Il ne reste que **$j$ et $j+1$**. Si $r$ est entier, il réalise déjà l'unique minimum sur les réels. Sinon, on compare les deux coûts ; la convention de l'énoncé donne
$$\ell_0=
\begin{cases}
j & \text{si } f_a(j)\leq f_a(j+1),\\
j+1 & \text{si } f_a(j)> f_a(j+1).
\end{cases}$$

**b)** Le point témoin $3$ donne $f_a(\ell_0)\leq f_a(3)<0$. À la taille $1$, le protocole commence par un test individuel puis le répète s'il est positif : on retrouve bien $f_a(1)=p>0$. La taille $1$ est exclue, soit $\ell_0\geq2$.

**c)** À la taille $2$, le coût peut être négatif ; son signe ne suffit donc pas. Posons $q=1-p$. La comparaison avec la taille $3$ donne
$$f_a(3)-f_a(2)=-\frac16+q^2(1-q).$$
Le polynôme $q^2(1-q)$ a pour dérivée $q(2-3q)$. Son maximum sur $[0,1]$, atteint en $2/3$, vaut $4/27<1/6$. Ainsi **$f_a(3)<f_a(2)$**.

On peut également comparer les tailles $4$ et $2$ directement :
$$\begin{aligned}
f_a(4)-f_a(2)&=-\frac14+q^2-q^4\\
&=-\left(q^2-\frac12\right)^2.
\end{aligned}$$
La taille $4$ fait donc au moins aussi bien que $2$, strictement mieux si $f_a(2)\ne0$. Et si $f_a(2)=0$, la taille $3$ fait strictement mieux. Dans tous les cas,
$$\boxed{\ell_0\geq3.}$$

> [!PIEGE]
> Ce n'est pas une règle d'arrondi au plus proche. Les variations garantissent deux candidats, mais ne disent pas de quel côté de $r$ la perte due à l'arrondi est la plus petite.

### Q12
> [!INDICATION]
> Plutôt que calculer $r$ par une résolution approchée, comparer deux tailles successives. Que doit faire le programme en cas d'égalité ?

> [!INDICATION]
> Dans la différence des coûts, une seule puissance de $1-p$ est nécessaire. Elle peut être mise à jour par une multiplication à chaque passage dans la boucle.

#### Solution

**II.4** Commençons à $3$ puisque les tailles $1$ et $2$ sont éliminées. Pour décider si l'on doit avancer, calculons
$$\begin{aligned}
f_a(k+1)-f_a(k)
&=\frac1{k+1}-\frac1k+(1-p)^k-(1-p)^{k+1}\\
&=-\frac1{k(k+1)}+p(1-p)^k.
\end{aligned}$$
La variable `y` ci-dessous vaut $(1-p)^k$ à l'entrée de chaque test de boucle. La comparaison est stricte pour obtenir **le plus petit** minimiseur.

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

**Pourquoi la boucle termine-t-elle ?** Chaque nouvelle valeur de $f_a(k)$ est strictement inférieure à la précédente et la première est déjà négative. Or seuls les entiers de l'intervalle borné $]u,v[$ donnent des valeurs négatives. Il est impossible d'avancer indéfiniment.

**Pourquoi ne manque-t-on pas une meilleure taille après l'arrêt ?** À l'arrêt, $f_a(k+1)\geq f_a(k)$. Si $k+1\leq r$, ces deux points appartiendraient à la branche strictement décroissante, ce qui est impossible. Donc $k+1>r$. À partir de $k+1$, les entiers encore inférieurs à $v$ sont sur la branche croissante ; tous ceux supérieurs ou égaux à $v$ ont $f_a\geq0$. Aucun ne bat la valeur négative conservée. Le programme fournit bien **$\ell_0$**, sans recherche de racine réelle.

### Q13
> [!INDICATION]
> Identifier les deux candidats par le signe de $h_a$ ou exécuter la boucle précédente. Ne pas arrondir les coûts trop tôt : ils peuvent être voisins alors que les tailles sont distinctes.

#### Solution

**II.5 a)** Pour $p=0{,}01$, on a $q=0{,}99$ et $a=-\ln(0{,}99)\simeq0{,}01005034$. Pour situer $r$, il est commode de comparer $ak^2q^k$ à $1$, car c'est l'exponentielle de $h_a(k)$. On trouve :

| $k$ | $ak^2q^k$ (arrondi) | Signe de $h_a(k)$ |
|---|---|---|
| $10$ | $0{,}909$ | négatif |
| $11$ | $1{,}089$ | positif |

Le changement de signe de négatif à positif correspond à la **première** racine, donc $10<r<11$. Comparons sans soustraire des valeurs déjà arrondies :
$$f_a(11)-f_a(10)=0{,}01\times0{,}99^{10}-\frac1{110}\simeq-0{,}00004709.$$
La différence est petite mais strictement négative. **La meilleure taille est $\ell_0=11$.**

**b)** Il faut fournir le rapport des nombres de tests et non $f_a(11)$ seul. Le test collectif coûte $1/11$ test par personne ; la probabilité de devoir tester individuellement le groupe vaut $1-0{,}99^{11}$. D'où
$$\boxed{\frac{\mathbb E(T)}N=\frac1{11}+1-0{,}99^{11}\simeq0{,}195571.}$$
Cela représente **environ $19{,}56\,\%$ des tests initiaux**, soit une économie moyenne d'environ $80{,}44\,\%$.

### Q14
> [!INDICATION]
> Comparer la distance entre la taille entière et la taille réelle à l'ordre de grandeur de cette dernière. Passer ensuite du paramètre $a$ à la proportion $p$.

> [!INDICATION]
> Pour le rapport optimal, reprendre les deux contributions au coût par personne. Chercher l'équivalent de chacune avant de les additionner.

#### Solution

**II.6 a)** D'après Q11, l'écart entre $\ell_0$ et $r(a)$ est au plus égal à $1$. Or $r(a)\to+\infty$ lorsque $a\to0^+$. En divisant l'écart par $r(a)$, on voit que $\ell_0/r(a)\to1$. Par ailleurs, le développement du logarithme en $1$ donne $-\ln(1-p)\sim p$. Avec Q8, il vient
$$\boxed{\ell_0\sim\frac1{\sqrt p}\qquad(p\to0^+).}$$

**b)** Notons $\rho(p)$ le coût moyen par personne pour cette taille. On a $\ell_0\sim1/\sqrt a$, de sorte que $a\ell_0\sim\sqrt a\sim\sqrt p$. En particulier, **$a\ell_0$ tend vers zéro**, ce qui autorise l'équivalent de $1-e^{-t}$ :
$$\begin{aligned}
\frac1{\ell_0}&\sim\sqrt p,\\
1-e^{-a\ell_0}&\sim a\ell_0\sim\sqrt p.
\end{aligned}$$
Les deux termes s'additionnent sans compensation :
$$\boxed{\rho(p)=\frac1{\ell_0}+1-e^{-a\ell_0}\sim2\sqrt p.}$$

**c)** Pour $p=0{,}01$, $2\sqrt p=0{,}20$. Le rapport calculé à la taille optimale vaut environ $0{,}19557$, soit $0{,}978$ fois cette approximation. L'écart est d'environ $0{,}44$ point de pourcentage du nombre initial de tests : **l'exemple numérique est conforme à l'équivalent**.

> [!PIEGE]
> Savoir seulement que $f_a(\ell_0)\to-1$ ne donnerait pas d'équivalent de $1+f_a(\ell_0)$ : la constante disparaît dans la somme. La décomposition en deux coûts positifs évite précisément cette perte d'information.

## Bilan

- **Étudier une famille de fonctions.** Un tableau auxiliaire peut servir à compter des zéros, un autre à localiser des extremums. Pour les placer sur le même axe, évaluer la dérivée en un zéro s'est révélé plus utile que chercher à résoudre explicitement les équations.
- **Passer des réels aux entiers.** Un point témoin de valeur négative élimine ici une branche entière de la courbe, même si elle est décroissante. C'est après cette élimination que la comparaison de deux entiers voisins suffit.
- **Interpréter le résultat probabiliste.** Pour des porteurs rares, la taille optimale équilibre deux coûts : le test de groupe par personne et les reprises individuelles. Chacun contribue pour environ $\sqrt p$ test par personne. Cela explique le facteur $2$ du coût optimal, que le seul ordre de grandeur de la taille des groupes ne donnait pas.
