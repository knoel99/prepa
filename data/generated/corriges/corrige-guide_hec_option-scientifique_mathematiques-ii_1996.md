# HEC Option scientifique — Mathématiques II 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Un banquier doit accepter une offre sans connaître celles des jours suivants. Une offre refusée est perdue ; la dernière doit être acceptée. La quantité à optimiser est **l'espérance du prix effectivement obtenu**, et non l'espérance du maximum de toutes les offres.

- **Préliminaire, Q1 à Q8.** Une récurrence simple se programme en Pascal. La convergence se traite par monotonie, mais sa vitesse demande d'étudier l'inverse de l'écart à la limite.
- **Partie I, Q9 à Q15.** Sur une grille finie, trois règles sont comparées : accepter immédiatement, attendre une valeur d'au moins $1/2$, ou attendre la valeur $1$. Le calcul essentiel consiste à décrire l'événement « telle offre est payée ».
- **Partie II, Q16 à Q26.** Pour des offres uniformes sur $[0,1]$, la fonction de répartition remplace la liste des probabilités. La dernière stratégie fait varier le seuil avec le nombre de jours restants : c'est là que la suite du préliminaire réapparaît.

**Gestion des quatre heures.** Une répartition possible est de consacrer 40 minutes au préliminaire, 65 minutes à la partie I, 110 minutes à la partie II et 25 minutes aux vérifications. Les questions sur la vente immédiate et sur la loi uniforme restent accessibles indépendamment des calculs précédents. Deux contrôles sont particulièrement utiles : à $n=1$, aucun seuil n'intervient ; au dernier jour, on ne peut plus refuser une offre.

## Préliminaire

On itère $h(x)=(1+x^2)/2$ en partant de $u_1=1/2$. Pour situer les termes, on étudie l'image de l'intervalle ; pour savoir s'ils montent ou descendent, on compare $h(x)$ à $x$.

### Q1
> [!INDICATION]
> Préciser ce que contient la variable réelle au moment de l'affichage. Faut-il la mettre à jour avant d'afficher la première ligne ?

#### Solution

**1.a.** Il suffit de conserver le terme courant : pour calculer le suivant, on n'a pas besoin du tableau des valeurs déjà affichées. On peut traiter séparément le premier affichage.

```pascal
program CentTermes;
var
  k: integer;
  u: double;
begin
  u := 0.5;
  writeln(1:3, ' ', u:0:10);
  for k := 2 to 100 do
  begin
    u := (1.0 + sqr(u))/2.0;
    writeln(k:3, ' ', u:0:10)
  end
end.
```

Juste avant la mise à jour dans le tour d'indice `k`, la variable `u` contient $u_{k-1}$ ; la ligne écrite contient donc bien $u_k$.

### Q2
> [!INDICATION]
> Vérifier le rang sur le deuxième terme, puis itérer sans arrondir les valeurs intermédiaires.

#### Solution

**1.b.** On obtient d'abord $u_2=5/8$, puis $u_3=89/128$. Ces valeurs permettent de contrôler la saisie de la formule. Après 99 mises à jour, la valeur approchée est

$$\boxed{u_{100}\simeq 0{,}98120844}.$$

La précision d'affichage et la précision du calcul sont deux choses différentes : on conserve en mémoire la valeur non arrondie à chaque étape.

### Q3
> [!INDICATION]
> Étudier la dérivée et les valeurs aux bornes. Pour les questions suivantes, il sera aussi utile de situer le graphe par rapport à la droite $y=x$.

#### Solution

**2.a.** Sur $[0,1]$, $h'(x)=x$. La dérivée est positive sur $]0,1]$ : $h$ est donc strictement croissante, de $1/2$ à $1$. En particulier, elle envoie $[0,1]$ dans $[0,1]$, et un point strictement inférieur à $1$ a une image strictement inférieure à $1$.

La comparaison à la bissectrice se lit dans la factorisation

$$h(x)-x=\frac{x^2-2x+1}{2}=\frac{(1-x)^2}{2}.$$

**Le graphe est strictement au-dessus de $y=x$ avant $1$, et la rejoint en $1$.**

### Q4
> [!INDICATION]
> Vérifier d'abord que chaque terme reste dans l'intervalle où l'étude précédente s'applique. Chercher ensuite le signe d'un accroissement.

#### Solution

**2.b.** Le premier terme est dans $[0,1[$. Si un terme est dans cet intervalle, son image par $h$ l'est aussi d'après Q3. Par récurrence, $0\le u_n<1$ pour tout $n$. On peut donc utiliser la comparaison précédente au point $u_n$ :

$$u_{n+1}-u_n=h(u_n)-u_n=\frac{(1-u_n)^2}{2}.$$

Le carré n'est jamais nul à rang fini. **La croissance est stricte.**

> [!PIEGE]
> Le fait que $h$ soit croissante ne suffit pas, à lui seul, à affirmer que toute suite de ses itérés est croissante. C'est ici le signe de $h(u_n)-u_n$ qui donne le sens de variation.

### Q5
> [!INDICATION]
> Séparer l'existence de la limite du calcul de sa valeur. À quelle étape a-t-on besoin de la continuité ?

#### Solution

**2.c.** La suite est croissante par Q4 et majorée par $1$ par stabilité de l'intervalle. Le théorème de convergence monotone assure l'existence d'une limite $\ell\in[1/2,1]$. Alors seulement, on passe à la limite dans $u_{n+1}=h(u_n)$ : le membre de gauche tend vers $\ell$ et le membre de droite vers $h(\ell)$ par continuité. Le seul zéro de $h(x)-x$ est $1$. Donc

$$\boxed{u_n\longrightarrow1}.$$

### Q6
> [!INDICATION]
> Remplacer $u_n$ par $1-v_n$ dans la récurrence. Factoriser avant de passer aux inverses.

> [!INDICATION]
> Une minoration de chaque accroissement fournit une minoration de la suite par sommation. Ne pas oublier la valeur initiale.

#### Solution

**3.a.** Comme $u_n<1$, tous les $v_n$ sont strictement positifs. Le calcul de leur récurrence donne

$$
\begin{aligned}
v_{n+1}
&=1-\frac{1+(1-v_n)^2}{2}\\
&=v_n-\frac{v_n^2}{2}.
\end{aligned}
$$

Ainsi $v_{n+1}=v_n(2-v_n)/2$. En mettant les deux fractions au même dénominateur,

$$
\begin{aligned}
\frac1{v_{n+1}}-\frac1{v_n}
&=\frac{2-(2-v_n)}{v_n(2-v_n)}\\
&=\frac1{2-v_n}.
\end{aligned}
$$

Comme $0<v_n\le1/2$, l'accroissement est au moins $1/2$. Pour passer de $1/v_1$ à $1/v_n$, il y a $n-1$ accroissements, et $1/v_1=2$. Par conséquent,

$$\boxed{\frac1{v_n}\ge\frac{n+3}{2}}.$$

> [!METHODE]
> Ici $v_n$ tend vers zéro, mais les accroissements de $1/v_n$ tendent vers un nombre non nul. Le passage à l'inverse rend visible l'échelle de convergence.

### Q7
> [!INDICATION]
> Mettre la différence des deux fonctions de $x$ au même dénominateur. Dans la majoration obtenue, remplacer ensuite $v_n$ par la borne issue de Q6.

> [!INDICATION]
> Pour majorer $1/k$ par une intégrale, choisir un intervalle de longueur $1$ sur lequel la fonction $x\mapsto1/x$ est plus grande que sa valeur en $k$.

#### Solution

**3.b.** Pour $x\in[0,1]$, le dénominateur $2-x$ est positif et

$$\frac12+\frac x2-\frac1{2-x}=\frac{x(1-x)}{2(2-x)}.$$

Le numérateur est positif ou nul. Cela prouve la majoration demandée, avec égalité aux deux extrémités. En l'appliquant à $v_n$ et en inversant la borne positive de Q6, on obtient

$$
\begin{aligned}
\frac1{v_{n+1}}-\frac1{v_n}
&\le\frac12+\frac{v_n}{2}\\
&\le\frac12+\frac1{n+3}.
\end{aligned}
$$

Sur $[k-1,k[$, pour $k\ge2$, on a $1/x>1/k$. En intégrant puis en additionnant les intégrales sur les intervalles adjacents,

$$\sum_{k=2}^n\frac1k<\int_1^n\frac{dx}{x}=\ln n.$$

Revenons à $1/v_n$. Les contributions constantes des accroissements, ajoutées à $1/v_1$, donnent $(n+3)/2$. Les contributions restantes valent au plus $\sum_{k=1}^{n-1}1/(k+3)$. Après le changement d'indice $j=k+3$,

$$
\begin{aligned}
\frac1{v_n}
&\le\frac{n+3}{2}+\sum_{j=4}^{n+2}\frac1j\\
&<\frac{n+3}{2}+\ln(n+2)-\frac12-\frac13\\
&=\frac{n+2}{2}+\ln(n+2)-\frac13.
\end{aligned}
$$

En abandonnant le dernier terme négatif, on a bien $\boxed{1/v_n<(n+2)/2+\ln(n+2)}$. Le calcul inclut $n=1$ : la somme commençant à $j=4$ est alors vide.

### Q8
> [!INDICATION]
> Dans les deux bornes de $1/v_n$, distinguer le terme d'ordre $n$ du terme logarithmique. Normaliser avant de prendre les inverses.

#### Solution

**3.c.** On dispose de l'encadrement

$$\frac{n+3}{2n}\le\frac{1}{n v_n}<\frac{n+2}{2n}+\frac{\ln(n+2)}{n}.$$

Les deux extrémités tendent vers $1/2$. Comme cette limite est non nulle, on peut inverser : $nv_n$ tend vers $2$. Ainsi,

$$\boxed{1-u_n=v_n\sim\frac2n}.$$

C'est un renseignement plus précis que la seule convergence de $u_n$ : doubler un grand horizon divise approximativement l'écart à $1$ par deux.

## Partie I — Exemples d'expériences aléatoires discrètes

On tire indépendamment sur la grille $\{0,1/r,\ldots,1\}$, où $r$ est impair et au moins égal à $3$. Pour un seuil $s$, écrivons $D_k(s)$ pour l'événement « les $k$ premières offres sont toutes strictement inférieures à $s$ », et $D_0(s)=\Omega$. L'indépendance donne $\mathbb P(D_k(s))=\mathbb P(X_1<s)^k$ ; elle permet aussi de multiplier cette probabilité par celle d'une condition sur $X_{k+1}$.

### Q9
> [!INDICATION]
> Examiner le tout premier jour, puis utiliser la moyenne d'une progression arithmétique.

#### Solution

**1. Première stratégie.** Toutes les valeurs de la grille sont positives ou nulles. Le premier jour suffit donc à atteindre le seuil $0$ ; pour $n=1$, on prend également $X_1$ par définition. Ainsi,

$$
\begin{aligned}
g_n
&=\sum_{j=0}^r\frac jr\frac1{r+1}\\
&=\frac{r(r+1)}{2r(r+1)}\\
&=\frac12.
\end{aligned}
$$

La symétrie de la grille autour de $1/2$ permet de retrouver cette réponse.

### Q10
> [!INDICATION]
> Écrire l'entier impair $r$ sous la forme $2m+1$. Compter les indices en incluant celui correspondant à l'offre nulle.

#### Solution

**2.a. Deuxième stratégie.** Si $r=2m+1$, la condition $j/r<1/2$ équivaut à $j\le m$. Le seuil $1/2$ n'est pas lui-même un point de la grille. Les $m+1$ valeurs d'indices $0,\ldots,m$ forment exactement la moitié des $2m+2$ issues. Donc

$$\boxed{\mathbb P(X_i<1/2)=\frac12}.$$

### Q11
> [!INDICATION]
> Une offre inférieure au seuil peut-elle être payée avant le dernier jour ?

> [!INDICATION]
> Pour une offre acceptable, séparer les événements selon le jour où elle est payée. Vérifier que deux jours différents ne peuvent pas contribuer sur la même réalisation.

#### Solution

**2.b.** Appelons *basses* les valeurs d'indices $0,\ldots,m$ et *hautes* celles d'indices $m+1,\ldots,r$.

- Si $j/r$ est basse, il faut avoir refusé les $n-1$ premières offres et observer exactement $j/r$ en dernier. L'événement est $D_{n-1}(1/2)\cap\{X_n=j/r\}$. Sa probabilité est $2^{-(n-1)}/(r+1)$.
- Si $j/r$ est haute, elle peut être payée à n'importe quelle date $k$, y compris à la date $n$. Pour être payé à la date $k$, il faut et il suffit que $D_{k-1}(1/2)$ se réalise et que $X_k=j/r$. Le refus aux dates précédentes rend les différents cas disjoints.

Ainsi, dans le deuxième cas,

$$
\begin{aligned}
\mathbb P(G_n=j/r)
&=\sum_{k=1}^n\mathbb P\bigl(D_{k-1}(1/2)\cap\{X_k=j/r\}\bigr)\\
&=\frac1{r+1}\sum_{k=0}^{n-1}2^{-k}.
\end{aligned}
$$

La somme géométrique conduit à la loi complète :

$$
\mathbb P(G_n=j/r)=
\begin{cases}
\dfrac{2}{r+1}\,2^{-n},&0\le j\le m,\\
\dfrac{2}{r+1}(1-2^{-n}),&m+1\le j\le r.
\end{cases}
$$

**Contrôle.** Il y a $(r+1)/2$ valeurs sur chaque ligne. Les masses des deux lignes valent respectivement $2^{-n}$ et $1-2^{-n}$, donc leur somme est bien $1$.

### Q12
> [!INDICATION]
> Plutôt que de sommer séparément les $r+1$ profits, calculer le prix moyen dans chaque moitié de la grille. Avec quels poids faut-il combiner ces deux prix ?

#### Solution

**2.c.** Conditionnellement au fait que le gain est bas, sa loi est uniforme entre les points d'indices $0$ et $m$. Sa moyenne $\mu_-$ est la demi-somme des deux prix extrêmes, soit $(r-1)/(4r)$. Pour les valeurs hautes, les extrêmes sont $(r+1)/(2r)$ et $1$, d'où la moyenne $\mu_+=(3r+1)/(4r)$.

Avec les masses calculées en Q11,

$$
\begin{aligned}
g_n
&=2^{-n}\mu_-+(1-2^{-n})\mu_+\\
&=\mu_+-(\mu_+-\mu_-)2^{-n}\\
&=\frac{3r+1}{4r}-\frac{r+1}{2r}\,2^{-n}.
\end{aligned}
$$

La quantité retranchée est strictement décroissante en $n$. Ainsi $g_n$ croît strictement et, à grille fixée,

$$\boxed{g_n\longrightarrow\frac{3r+1}{4r}}.$$

Cette limite est prévisible : la probabilité que toutes les offres soient basses disparaît. Mais, parmi les valeurs hautes, la règle n'avantage pas la plus grande ; elle prend la *première* qui arrive, ce qui explique la moyenne $\mu_+$ plutôt que le maximum $1$.

À présent, gardons le nombre de jours $n$ fixé et affinons la grille. Les coefficients $(3r+1)/(4r)$ et $(r+1)/(2r)$ tendent respectivement vers $3/4$ et $1/2$. On obtient

$$\boxed{\lim_{\substack{r\to\infty\\r\ \mathrm{impair}}}g_n=\frac34-2^{-(n+1)}}.$$

### Q13
> [!INDICATION]
> Caractériser d'abord l'événement où le gain est strictement inférieur à $1$. Pour la masse en $1$, raisonner par l'événement contraire.

#### Solution

**3.a. Troisième stratégie.** Le seuil est maintenant le maximum $1$. La probabilité qu'un tirage le manque est $q=r/(r+1)$. Pour tout $j<r$, obtenir $G_n=j/r$ exige à la fois $D_{n-1}(1)$ et $X_n=j/r$. Cela donne une probabilité $q^{n-1}/(r+1)$ pour chacun des $r$ indices $j=0,\ldots,r-1$.

L'événement $\{G_n=1\}$ signifie qu'un $1$ est apparu au moins une fois, **dernier jour compris**. Son contraire est $D_n(1)$. La loi est donc

$$
\mathbb P(G_n=j/r)=
\begin{cases}
q^{n-1}/(r+1),&0\le j<r,\\
1-q^n,&j=r.
\end{cases}
$$

> [!PIEGE]
> « Atteindre le dernier jour » et « terminer avec un gain inférieur à $1$ » ne sont pas synonymes. Le premier événement ne dépend que des $n-1$ premières offres ; le second dépend aussi de la dernière.

### Q14
> [!INDICATION]
> Conditionner selon que la vente a eu lieu ou non avant le dernier jour. Si elle n'a pas eu lieu, quelle est la loi de l'offre qui reste ?

#### Solution

**3.b.** Avec probabilité $1-q^{n-1}$, un $1$ a été trouvé avant la date imposée et rapporte exactement $1$. Sur $D_{n-1}(1)$, on prend $X_n$. Cet événement est indépendant de $X_n$, donc il ne modifie pas l'espérance $1/2$ de la dernière offre. Par conséquent,

$$
\begin{aligned}
g_n
&=(1-q^{n-1})+\frac12q^{n-1}\\
&=1-\frac12\left(\frac r{r+1}\right)^{n-1}.
\end{aligned}
$$

Deux expériences limites sont à distinguer :

- **Grille fixée.** On a $q<1$. La suite $g_n$ est strictement croissante et tend vers $1$. En disposant de suffisamment de jours, on finit avec une probabilité arbitrairement proche de $1$ par rencontrer le maximum.
- **Horizon fixé.** Quand $r$ tend vers l'infini, $q^{n-1}$ tend vers $1$. L'espérance tend vers $1/2$ : la probabilité de gagner le droit de vendre *avant* l'échéance tend vers zéro.

Le second résultat n'est pas contradictoire avec le premier : raffiner la grille rend précisément le prix recherché plus rare.

### Q15
> [!INDICATION]
> Pour savoir si une stratégie domine toujours l'autre, comparer le cas de deux offres à celui d'un grand nombre d'offres pour une grille fixée.

#### Solution

**4. Comparaison.** La stratégie 1 conserve l'espérance $1/2$. Les stratégies 2 et 3 commencent à cette même valeur pour $n=1$, puis leurs espérances augmentent strictement. Toutes deux améliorent donc la première dès qu'il existe une possibilité d'attendre.

Pour départager les deux seuils, prenons d'abord $n=2$. L'amélioration sur $1/2$ vaut $(r+1)/(8r)$ pour le seuil $1/2$ et $1/[2(r+1)]$ pour le seuil $1$. La différence en faveur du seuil $1/2$ est

$$\frac{r+1}{8r}-\frac1{2(r+1)}=\frac{(r-1)^2}{8r(r+1)}>0.$$

À grille fixée, la stratégie 3 finit au contraire par l'emporter : sa limite est $1$, tandis que celle de la stratégie 2 est la moyenne des valeurs hautes, strictement inférieure à $1$. **Un seuil plus exigeant ne donne donc pas toujours un meilleur gain moyen** : il faut tenir compte de la probabilité d'être renvoyé à la vente imposée.

## Partie II — Exemples d'expériences aléatoires continues

Sur $[0,1]$, une offre a une probabilité nulle d'être exactement égale à un nombre prescrit. Pour calculer une loi, on travaille donc avec $\{G_n\le t\}$ ou son complément. La fonction de répartition permettra ensuite de trouver la densité et l'espérance.

### Q16
> [!INDICATION]
> Calculer la longueur de l'intersection de $]-\infty,t]$ avec le support de la loi.

#### Solution

**1.** La densité de $X_1$ vaut $1$ sur $[0,1]$ et $0$ ailleurs. Avant $0$, aucune masse n'est accumulée ; entre $0$ et $1$, l'intégrale de la densité vaut $t$ ; à partir de $1$, elle vaut $1$. Donc

$$
F_1(t)=
\begin{cases}
0,&t<0,\\
t,&0\le t<1,\\
1,&t\ge1.
\end{cases}
$$

En particulier, pour $0\le s\le1$, on peut utiliser indifféremment $\mathbb P(X_i<s)=s$ ou $\mathbb P(X_i\le s)=s$.

### Q17
> [!INDICATION]
> Changer de loi pour les offres modifie-t-il le jour de vente lorsque le premier seuil est nul ?

#### Solution

**2. Première stratégie.** Comme en partie I, l'offre $X_1$ atteint toujours le seuil $0$ ; elle est donc le gain. Son espérance se calcule à présent par intégration :

$$\boxed{g_n=\int_0^1 t\,dt=\frac12}.$$

Le nombre d'offres ultérieures ne joue aucun rôle puisqu'on ne les utilise pas.

### Q18
> [!INDICATION]
> Si $t<a$, chercher comment le gain peut être au plus $t$. Si $t\ge a$, il est plus simple de chercher comment le gain peut dépasser $t$.

> [!INDICATION]
> Dans ce dernier cas, classer les réalisations selon le jour du paiement. Vérifier le raccordement des deux expressions de la fonction de répartition avant de dériver.

#### Solution

**3.a. Deuxième stratégie.** Le même seuil $a\in[0,1[$ s'applique à toutes les offres sauf la dernière. Comme le gain est une offre, il est dans $[0,1]$. On connaît donc déjà $F_n$ hors de $[0,1[$ : elle y vaut $0$ à gauche et $1$ à droite.

**Sous le seuil : $0\le t<a$.** Si le banquier a accepté une offre avant le dernier jour, le gain est au moins $a$, donc supérieur à $t$. Il faut et il suffit que les $n-1$ premières offres soient refusées et que la dernière soit au plus $t$. Par indépendance,

$$F_n(t)=\mathbb P\bigl(D_{n-1}(a)\cap\{X_n\le t\}\bigr)=a^{n-1}t.$$

**Au-dessus du seuil : $a\le t<1$.** Pour vendre à un prix supérieur à $t$ à la date $k$, il faut avoir refusé les $k-1$ offres précédentes et obtenir $X_k>t$. C'est également vrai pour $k=n$ : à cette date l'offre est imposée, mais elle doit quand même dépasser $t$ pour contribuer à l'événement étudié. Les événements ainsi obtenus sont disjoints, d'où

$$
\begin{aligned}
1-F_n(t)
&=\sum_{k=1}^n a^{k-1}(1-t)\\
&=(1-t)\frac{1-a^n}{1-a}.
\end{aligned}
$$

On a ainsi $F_n(t)=1-(1-t)(1-a^n)/(1-a)$ sur $[a,1[$. En $a$, les deux expressions donnent $a^n$ ; aux bornes $0$ et $1$, elles se raccordent aussi aux valeurs extérieures. Cette fonction continue et affine par morceaux est l'intégrale de la densité suivante :

$$
f_n(t)=
\begin{cases}
a^{n-1},&0\le t<a,\\
\dfrac{1-a^n}{1-a},&a\le t\le1,\\
0,&\text{sinon}.
\end{cases}
$$

Pour $n=1$, on interprète $a^0$ comme $1$. Si $a=0$, l'intervalle bas est vide et l'on retrouve la densité uniforme.

> [!METHODE]
> Une densité peut changer de valeur au seuil sans qu'il y ait une masse ponctuelle au seuil. C'est un **saut de la fonction de répartition**, non de la densité, qui signalerait une telle masse.

### Q19
> [!INDICATION]
> Sur chaque intervalle, la densité est constante. Après avoir calculé l'espérance, comparer deux horizons successifs en gardant le même $a$.

#### Solution

**3.b.** L'espérance existe parce que $G_n$ est borné. On coupe son intégrale au point $a$ :

$$
\begin{aligned}
g_n(a)
&=a^{n-1}\int_0^a t\,dt+\frac{1-a^n}{1-a}\int_a^1 t\,dt\\
&=\frac12\left[a^{n+1}+(1+a)(1-a^n)\right]\\
&=\frac{1+a-a^n}{2}.
\end{aligned}
$$

Pour un jour supplémentaire, l'accroissement est

$$g_{n+1}(a)-g_n(a)=\frac{(1-a)a^n}{2}.$$

La suite est donc croissante, strictement pour $0<a<1$ ; elle est constante pour $a=0$. Puisque $a^n$ tend vers zéro,

$$\boxed{\lim_{n\to\infty}g_n(a)=\frac{1+a}{2}}.$$

**Interprétation.** La probabilité de devoir prendre une offre basse est $a^n$. Dès qu'on reçoit une offre acceptable, la règle ne trie plus à l'intérieur de la zone $[a,1]$ : la première offre acceptable y est uniforme. Lorsque la vente forcée d'une offre basse devient négligeable, c'est donc la moyenne de cet intervalle que l'on attend.

### Q20
> [!INDICATION]
> Cette fois, garder l'horizon fixé et faire varier le seuil. Examiner le signe de la dérivée sur tout l'intervalle admissible.

#### Solution

**3.c.** Pour $n\ge2$, la fonction à maximiser est le polynôme $a\mapsto(1+a-a^n)/2$ restreint à $[0,1[$. Sa dérivée $(1-na^{n-1})/2$ est positive en $0$ et devient négative avant $1$. Elle ne s'annule qu'une fois, puisque $a\mapsto a^{n-1}$ est strictement croissante sur l'intervalle. L'unique maximum est atteint pour

$$\boxed{a_n^*=n^{-1/(n-1)}}.$$

À ce point, la relation $n(a_n^*)^{n-1}=1$ donne $(a_n^*)^n=a_n^*/n$. L'espérance maximale parmi les stratégies à seuil constant est donc

$$g_n(a_n^*)=\frac12\left[1+\left(1-\frac1n\right)n^{-1/(n-1)}\right].$$

Pour $n=2$, on obtient un seuil $1/2$. Le cas $n=1$ doit être séparé : toutes les valeurs de $a$ donnent la même espérance puisqu'aucun seuil n'est utilisé.

> [!PIEGE]
> « Seuil constant » signifie identique **à toutes les dates d'une même partie**. Le meilleur de ces seuils peut dépendre du nombre total $n$ de jours annoncé au départ.

### Q21
> [!INDICATION]
> Reprendre le seuil de I.2. Comparer le résultat continu non seulement à la limite discrète, mais aussi au terme qui dépend encore du pas de la grille.

#### Solution

**3.d.** Pour le seuil $a=1/2$ de I.2, la formule de Q19 donne

$$\boxed{g_n(1/2)=\frac34-\frac1{2^{n+1}}}.$$

À $r$ fini, le résultat de I.2.c dépasse cette expression de

$$\frac{1-2^{1-n}}{4r}.$$

L'écart disparaît quand $r$ tend vers l'infini : **le résultat continu est exactement la limite à horizon fixé du résultat discret**.

Le chiffre du seuil est brouillé dans le texte extrait. Si l'on retient la lecture $a=0{,}3$ plutôt que le seuil de la comparaison, on obtient $g_n(0{,}3)=13/20-(3/10)^n/2$. Pour $n\ge2$, cette valeur est strictement inférieure à $g_n(1/2)$ : la dérivée de Q20 est strictement positive sur $[0,1/2[$, car $n\le 2^{n-1}$.

### Q22
> [!INDICATION]
> Initialiser la nouvelle stratégie à un horizon où il n'y a aucune décision intermédiaire.

#### Solution

**4.a. Troisième stratégie.** Le seuil $a_k$ est désormais indexé par le nombre $k$ d'offres qui resteront si l'on refuse l'offre courante. Ainsi, à la date $i<n$, on compare $X_i$ à $a_{n-i}$.

Lorsqu'il n'y a qu'un jour, la liste des seuils est vide. On prend $G_1=X_1$, de densité $\mathbf 1_{[0,1]}$ et d'espérance

$$\boxed{g_1=1/2}.$$

C'est la première *valeur de continuation* disponible : elle indique ce qu'on peut attendre, en moyenne, si l'on se réserve une dernière offre.

### Q23
> [!INDICATION]
> Avec deux offres, combien de seuils sont effectivement utilisés ? Reprendre le calcul à seuil constant pour cet horizon, puis mettre l'espérance sous forme canonique.

#### Solution

**4.b.** L'unique décision consiste à accepter ou non $X_1$ au seuil $a_1$. Les formules de II.3 s'appliquent pour $n=2$. La densité de $G_2$ vaut $a_1$ sur $[0,a_1[$, puis $(1-a_1^2)/(1-a_1)=1+a_1$ sur $[a_1,1]$, et s'annule hors de $[0,1]$. Le gain est borné et

$$
\begin{aligned}
g_2
&=\frac{1+a_1-a_1^2}{2}\\
&=\frac58-\frac12(a_1-1/2)^2.
\end{aligned}
$$

Le maximum vaut $\boxed{5/8}$ et il est obtenu uniquement pour $\boxed{a_1=1/2}$. Cette dernière valeur est précisément $g_1$. Une fois la première offre connue, on compare donc un prix certain à ce que rapporte en moyenne l'unique offre inconnue.

### Q24
> [!INDICATION]
> Isoler la toute première décision. Si on refuse, sur quelles variables est construit le gain futur, et quelle loi a-t-il ?

> [!INDICATION]
> Dans la fonction de répartition, distinguer la contribution « refus puis gain futur au plus $t$ » de la contribution « acceptation immédiate à un prix au plus $t$ ». Pour l'optimisation, traiter le premier seuil comme la seule inconnue.

#### Solution

**4.c.** À l'horizon $n+1$, on compare $X_1$ à $a_n$. En cas de refus, les seuils suivants sont ceux du jeu à $n$ offres, mais appliqués à $X_2,\ldots,X_{n+1}$. Appelons $Y$ le gain ainsi construit. Il est de même loi que $G_n$, car les offres sont identiquement distribuées ; il est indépendant de $X_1$, car il n'en dépend pas et que toutes les offres sont indépendantes.

**Fonction de répartition.** Si $0\le t<a_n$, une acceptation immédiate rendrait le prix trop élevé pour l'événement $\{G_{n+1}\le t\}$. Il reste seulement $\{X_1<a_n,\ Y\le t\}$, de probabilité $a_nF_n(t)$. Si $a_n\le t<1$, s'y ajoute l'événement disjoint $\{a_n\le X_1\le t\}$, de probabilité $t-a_n$. Au total,

$$
F_{n+1}(t)=
\begin{cases}
0,&t<0,\\
a_nF_n(t),&0\le t<a_n,\\
t-a_n+a_nF_n(t),&a_n\le t<1,\\
1,&t\ge1.
\end{cases}
$$

**Densité.** Le terme $a_nF_n(t)$ provient de la densité $a_n f_n$. L'acceptation immédiate apporte la densité uniforme de l'offre restreinte à $[a_n,1]$, sans renormalisation. Ainsi,

$$\boxed{f_{n+1}(t)=a_n f_n(t)+\mathbf 1_{[a_n,1]}(t)}.$$

Cette fonction est positive ou nulle ; sa première contribution a pour masse $a_n$, la seconde $1-a_n$. Son intégrale jusqu'à $t$ redonne bien $F_{n+1}(t)$.

**Espérance et optimisation.** Tous les gains sont dans $[0,1]$, donc intégrables. En intégrant $t f_{n+1}(t)$,

$$
\begin{aligned}
g_{n+1}
&=a_n g_n+\int_{a_n}^1 t\,dt\\
&=a_n g_n+\frac{1-a_n^2}{2}\\
&=\frac{1+g_n^2}{2}-\frac{(a_n-g_n)^2}{2}.
\end{aligned}
$$

La perte par rapport au sommet de la parabole est exactement $(a_n-g_n)^2/2$. L'unique choix optimal est donc **$a_n=g_n$**. Il est admissible : les offres, et donc l'offre sélectionnée, sont presque sûrement strictement comprises entre $0$ et $1$. Pour ce choix,

$$\boxed{g_{n+1}=\frac{1+g_n^2}{2}}.$$

Cette nouvelle valeur est au moins $1/2$ et strictement inférieure à $1$, ce qui permet de poursuivre la récurrence.

> [!PIEGE]
> Le gain $G_n$ construit sur $X_1,\ldots,X_n$ n'est pas en général indépendant de $X_1$. C'est la **copie de même loi** construite sur les dates suivantes, ici $Y$, qui est indépendante de la décision du premier jour.

### Q25
> [!INDICATION]
> Comparer à la fois la valeur initiale et la relation de récurrence à celles du préliminaire.

#### Solution

**4.d.** On a $g_1=1/2=u_1$. Si $g_n=u_n$, la récurrence optimale de Q24 donne $g_{n+1}=h(u_n)=u_{n+1}$. Par récurrence, les deux suites coïncident à tous les rangs. On peut reprendre non seulement la limite de Q5, mais aussi l'équivalent de Q8 :

$$\boxed{\lim_{n\to\infty}g_n=1}.$$

L'écart $1-g_n$ est équivalent à $2/n$. Aucun gain n'a besoin d'être exactement égal à $1$ pour que les espérances s'en rapprochent ainsi.

### Q26
> [!INDICATION]
> Comparer les règles au même horizon. Pour comprendre si un seul seuil peut être optimal à toutes les dates, examiner les deux premières décisions d'un jeu à au moins trois offres.

#### Solution

**5. Comparaison.** La première stratégie donne toujours $1/2$. La deuxième donne $(1+a-a^n)/2$ : pour $0<a<1$ et $n\ge2$, son avantage sur la première est $(a-a^n)/2>0$. À seuil fixé une fois pour toutes, elle plafonne toutefois à $(1+a)/2<1$.

La troisième stratégie **maximise l'espérance à tout horizon**. En effet, pour un premier seuil donné $s$, la contribution de la continuation à l'espérance totale est $s$ fois l'espérance de cette continuation. On ne perd donc rien à optimiser d'abord les jours suivants. Une fois leur espérance optimale connue, Q24 optimise le premier seuil. Cet argument, initialisé à une offre, justifie l'optimisation de toute la liste des seuils.

- À un jour, toutes les règles coïncident.
- À deux jours, il n'y a qu'un seuil à choisir : le seuil constant optimal $1/2$ est aussi celui de la troisième stratégie.
- À partir de trois jours, les deux premiers seuils optimaux sont *différents* : $u_{n-1}>u_{n-2}$. Le premier refus a une probabilité positive. Égaler l'optimum exigerait donc de choisir l'unique bon seuil à chacune de ces deux dates, ce qui est impossible avec un seuil constant.

**Application au banquier.** Dans le modèle uniforme à dix jours, il compare l'offre du premier jour à $u_9$, celle du deuxième à $u_8$, et ainsi de suite jusqu'à $u_1=1/2$ au neuvième jour. Le dixième jour, il vend sans condition. Le gain espéré de cette politique est $u_{10}\simeq0{,}8611$.

**Complément sur les limites.** Il faut distinguer un seuil fixé une fois pour toutes d'un seuil constant *réoptimisé pour chaque horizon*. Dans ce dernier cas, $a_n^*=\exp(-\ln(n)/(n-1))$ tend vers $1$ et l'espérance optimale à seuil constant tend aussi vers $1$. Sa convergence est cependant moins rapide. En effet,

$$1-g_n(a_n^*)=\frac12\left(1-a_n^*+\frac{a_n^*}{n}\right).$$

Comme $1-a_n^*\sim\ln(n)/(n-1)$, ce déficit est équivalent à $\ln(n)/(2n)$, contre $2/n$ pour les seuils de continuation.

## Bilan

Trois méthodes permettent de refaire le sujet sans mémoriser les lois obtenues :

1. **Classer selon la date du premier succès.** Le produit « échecs précédents × offre du jour » s'applique aux dates ordinaires ; à la dernière date, la condition d'acceptation disparaît.
2. **Choisir entre répartition et probabilité complémentaire.** Sous un seuil, un gain faible impose de parvenir à l'échéance. Au-dessus du seuil, dépasser un niveau se décompose simplement selon la date du paiement.
3. **Optimiser en partant de la fin.** Ce qu'on abandonne en vendant aujourd'hui est la possibilité de jouer le jeu restant. Son espérance optimale est le prix de référence pour la décision du jour.

Le résultat à savoir reconstruire est la relation de Q24 : le gain moyen se partage entre la continuation, de poids $a_n$, et les offres immédiatement acceptées, dont la contribution est $\int_{a_n}^1 t\,dt$. Toute la stratégie optimale découle de cette décomposition.
