# HEC Générale, économique et technologique — Mathématiques II 1991 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Combien coûte l'attente du prochain pile ? Avec une mise d'un franc, son coût est simplement le nombre de jets nécessaires. Mais si la mise augmente à chaque jet, quelques parties très longues peuvent suffire à rendre le coût moyen infini. Cette différence explique pourquoi le sujet commence par de l'analyse.

- **Partie I.** On part d'une somme géométrique finie. Une soustraction de deux polynômes fournit, par récurrence, la somme d'une famille de séries à coefficients binomiaux.
- **Partie II.A et B.** Les jets sont indépendants. On compte d'abord les piles à temps fixé, puis les jets jusqu'à un succès de rang fixé. En B, il faut en plus s'assurer que l'autre issue n'a pas arrêté le jeu auparavant.
- **Partie II.C.** Le texte fournit une rédaction à mise fixe et une rédaction à mises géométriques. Les repères des deux rédactions sont conservés. La difficulté principale de la seconde est de décider si le **gain net** a une espérance, y compris lorsqu'il y a compensation entre un versement et des mises.

**Pour organiser les quatre heures.** Les sommes finies, la loi binomiale et le décompte du dernier jet sont les questions les plus accessibles. Dans la version à mises géométriques, on peut consacrer une première heure à I, une deuxième à II.A–B et garder l'essentiel du temps restant pour II.C. À la relecture, vérifier les indices du dernier jet et les conditions de convergence de chaque série.

On note $p=1-x$ la probabilité de pile ; celle de face est $x$, avec $0<x<1$. Dans tout le corrigé, « admettre une espérance » signifie être intégrable.

## Partie I — Sommes finies et limites

On travaille d'abord avec des polynômes : les décalages d'indice et les dérivations y sont exacts. Le passage à une série ne se fait qu'après l'étude du dernier terme du polynôme.

### Q1
> [!INDICATION]
> Écrire la somme sur une ligne et son produit par $x$ sur la ligne suivante. Quels termes ne figurent que sur l'une des deux lignes ?

#### Solution

**1.** La somme va du degré $0$ au degré $n$ inclus. En la multipliant par $x$, on obtient les mêmes monômes du degré $1$ au degré $n$, mais aussi un monôme de degré $n+1$. Par différence,
$$(1-x)s(n,0)=1-x^{n+1}.$$
Puisque $x\ne1$, on peut diviser :
$$\boxed{s(n,0)=\frac{1-x^{n+1}}{1-x}}$$
Le dénominateur ne dépend pas de $n$. Comme $x$ est strictement compris entre zéro et un, $x^{n+1}\to0$, d'où
$$\boxed{\lim_{n\to\infty}s(n,0)=\frac1{1-x}}$$

### Q2
> [!INDICATION]
> Le produit comporte un facteur qui croît et un autre qui décroît. Comparer leurs logarithmes plutôt que leurs valeurs.

#### Solution

**2. a)** Pour $n\ge1$, le produit est strictement positif. Son logarithme s'écrit
$$\ln(nx^n)=n\left(\ln x+\frac{\ln n}{n}\right).$$
Le terme entre parenthèses tend vers le nombre strictement négatif $\ln x$. Pour $n$ assez grand, il est donc inférieur à $\frac12\ln x$. Le logarithme du produit tend vers $-\infty$. En revenant au produit,
$$\boxed{nx^n\longrightarrow0}$$

> [!METHODE]
> Pour comparer un facteur polynomial et un facteur exponentiel, prendre le logarithme ramène la question à la comparaison de $\ln n$ et de $n$. Le même argument servira pour une puissance quelconque de $n$.

### Q3
> [!INDICATION]
> Reprendre la soustraction de Q1. Cette fois, les coefficients de deux monômes de même degré ne sont plus égaux : calculer leur différence.
  
> [!INDICATION]
> Examiner séparément le plus haut degré avant de passer à la limite.

#### Solution

**2. b)** Dans $s(n,1)$, le coefficient de $x^k$ est $k+1$. Dans $x s(n,1)$, celui de $x^k$ est $k$ pour $1\le k\le n$. Leur différence vaut donc $1$. Le terme constant est inchangé, alors que le terme $(n+1)x^{n+1}$ doit être soustrait en entier. D'où
$$\boxed{(1-x)s(n,1)=s(n,0)-(n+1)x^{n+1}}$$
Q2 s'applique avec l'indice $n+1$, si bien que le terme soustrait tend vers zéro. Le membre de droite a alors pour limite $1/(1-x)$, d'après Q1. Il reste à diviser par $1-x$ :
$$\boxed{\lim_{n\to\infty}s(n,1)=\frac1{(1-x)^2}}$$

### Q4
> [!INDICATION]
> De quel monôme $(k+1)x^k$ est-il la dérivée ? En déduire le degré du polynôme qu'il faut dériver.

#### Solution

**2. c)** Choisissons un argument variable $u$ et posons $P(u)=\sum_{j=0}^{n+1}u^j$. Le terme constant a une dérivée nulle ; les autres donnent exactement $P'(x)=s(n,1)$. Or, pour $u\ne1$,
$$P(u)=\frac{1-u^{n+2}}{1-u}.$$
La dérivation du quotient donne
$$\begin{aligned}
P'(x)
&=\frac{-(n+2)x^{n+1}(1-x)+1-x^{n+2}}{(1-x)^2}\\
&=\frac{1-(n+2)x^{n+1}+(n+1)x^{n+2}}{(1-x)^2}.
\end{aligned}$$
Par Q2, les termes en $x^{n+1}$ et $x^{n+2}$ tendent vers zéro, même avec leurs coefficients. On retrouve **$s(n,1)\to(1-x)^{-2}$**.

> [!PIEGE]
> La dérivée d'une limite n'est pas automatiquement la limite des dérivées. Ici on dérive une *égalité de polynômes ou de fonctions rationnelles à $n$ fixé*, puis on étudie la limite de l'expression obtenue.

### Q5
> [!INDICATION]
> Chercher la différence des deux coefficients de même degré, comme en Q3. Reconnaître la relation de Pascal.
  
> [!INDICATION]
> Pour identifier une somme complète, contrôler ses deux extrémités : terme constant et terme de degré $n+1$.

#### Solution

**3. a)** Le coefficient de $x^k$ dans $s(n,r)$ est $\binom{k+r}{r}$. Pour $1\le k\le n$, celui du même monôme dans $x s(n,r)$ provient de l'indice $k-1$. Pour calculer leur différence, exprimons les deux coefficients à partir d'un même troisième :
$$\begin{aligned}
\binom{k+r}{r}&=\frac{k+r}{r}\binom{k+r-1}{r-1},\\
\binom{k+r-1}{r}&=\frac{k}{r}\binom{k+r-1}{r-1}.
\end{aligned}$$
Ces égalités résultent des factorielles, pour $k,r\ge1$. En soustrayant, le facteur restant est $(k+r-k)/r$, donc
$$\binom{k+r}{r}-\binom{k+r-1}{r}=\binom{k+r-1}{r-1}.$$
À droite, on reconnaît le coefficient de $x^k$ dans $s(n,r-1)$. Le terme constant des deux polynômes comparés, $(1-x)s(n,r)$ et $s(n,r-1)$, vaut $1$. Seul le premier a un terme de degré $n+1$. Finalement,
$$\boxed{(1-x)s(n,r)=s(n,r-1)-\binom{n+r}{r}x^{n+1}}$$

### Q6
> [!INDICATION]
> Quel est l'ordre de grandeur de $\binom{n+r}{r}$ quand $r$ est fixé ? Compter les facteurs dépendant de $n$ dans son numérateur.

> [!INDICATION]
> Une fois le terme de bord contrôlé, utiliser Q5 en faisant une récurrence sur le paramètre qui ne tend pas vers l'infini.

#### Solution

**3. b)** Dans cette question $r$ reste fixe. On a
$$\ln(n^r x^n)=n\left(\ln x+r\frac{\ln n}{n}\right).$$
Comme en Q2, ce logarithme tend vers $-\infty$, donc **$n^r x^n\to0$**. Pour $r\ge1$, la formule
$$\binom{n+r}{r}=\frac{(n+1)\cdots(n+r)}{r!}$$
montre que ce coefficient est équivalent à $n^r/r!$. Ainsi **$\binom{n+r}{r}x^n\to0$** ; pour $r=0$, il s'agit simplement de $x^n$.

Il reste à prouver l'existence de la limite de $s(n,r)$. Q1 l'établit pour $r=0$. Supposons la limite acquise au rang $r-1$, égale à $(1-x)^{-r}$. Dans Q5, le terme de bord est le produit de $x$ par une suite qui tend vers zéro. Le membre de droite a donc une limite. Puisque le facteur $1-x$ est constant et non nul, le membre de gauche donne bien une limite pour $s(n,r)$, égale à
$$\boxed{s(r)=\frac1{(1-x)^{r+1}}}$$
La récurrence est établie.

> [!METHODE]
> Le rôle des deux indices est différent : la limite est prise en $n$, mais la formule de cette limite est prouvée par récurrence en $r$. L'argument ne fournit pas une estimation pour $r$ variant avec $n$.

### Q7
> [!INDICATION]
> Vérifier d'abord si le terme général peut tendre vers zéro. Quand Q6 s'applique, relire ce résultat comme une limite de sommes partielles.

#### Solution

**3. c)** Lorsque $0<y<1$, la somme des $n+1$ premiers termes est exactement $s(n,r)$ avec $y$ à la place de $x$. Ainsi,
$$\boxed{\sum_{k=0}^{\infty}\binom{k+r}{r}y^k=(1-y)^{-r-1}\qquad(0<y<1)}$$
Pour $y=1$, le coefficient binomial vaut au moins $1$, même si $r=0$. Pour $y>1$, le terme général est au moins égal à $y^k$. Dans les deux cas les sommes partielles tendent vers $+\infty$ : **la série converge exactement pour $0<y<1$ parmi les valeurs proposées**.

## Partie II — A) Nombre de piles et rang du succès

Un comptage à l'instant $n$ et le rang du $r$-ième succès ne sont pas la même variable. La partie A traduit les événements portant sur la seconde en événements portant sur le premier.

### Q8
> [!INDICATION]
> Décrire chaque jet par une variable prenant deux valeurs, puis exprimer le nombre de piles comme une somme.

#### Solution

**1.** Notons $I_i$ la variable valant $1$ quand pile sort au jet $i$ et $0$ sinon. Elle suit la loi de Bernoulli de paramètre $p$. Les jets étant indépendants, les $I_i$ le sont, et
$$S_n=\sum_{i=1}^n I_i.$$
Pour obtenir $j$ piles, il faut choisir leurs $j$ positions. Chacun des choix a une probabilité $p^jx^{n-j}$. On a donc **$S_n\sim\mathcal B(n,p)$** et
$$\mathbb P(S_n=j)=\binom nj p^j x^{n-j}\qquad(0\le j\le n).$$
L'espérance d'une indicatrice vaut $p$ et sa variance vaut $p(1-p)$. L'espérance est additive, et ici la variance l'est aussi du fait de l'indépendance. Par conséquent,
$$\boxed{\mathbb E(S_n)=np}$$
$$\boxed{\operatorname{Var}(S_n)=npx}$$

### Q9
> [!INDICATION]
> Si le premier pile sort au rang $t$, reste-t-il un choix pour les $t-1$ premières issues ?
  
> [!INDICATION]
> Pour retrouver la variance par la partie I, il est plus commode de calculer le moment de $T_1(T_1+1)$ que de commencer par celui de $T_1^2$.

#### Solution

**2.** Les $t-1$ premiers jets doivent tous donner face, et le $t$-ième doit donner pile. Le produit des probabilités vaut
$$\boxed{\mathbb P(T_1=t)=p x^{t-1}\qquad(t\ge1)}$$
Il s'agit de la loi géométrique sur les entiers à partir de $1$, et sa masse totale vaut $p/(1-x)=1$.

En posant $k=t-1$, on reconnaît la somme étudiée en Q3 :
$$\mathbb E(T_1)=p\sum_{k=0}^{\infty}(k+1)x^k.$$
Elle vaut $p/(1-x)^2$, donc **$\mathbb E(T_1)=1/p$**. Pour le second moment, on utilise $(k+1)(k+2)=2\binom{k+2}{2}$. Ainsi,
$$\mathbb E[T_1(T_1+1)]=2p\,s(2)=\frac{2}{p^2}.$$
Pour obtenir la variance, on soustrait d'abord l'espérance de $T_1$, puis son carré :
$$\boxed{\operatorname{Var}(T_1)=\frac{2}{p^2}-\frac1p-\frac1{p^2}=\frac{x}{p^2}}$$

> [!PIEGE]
> Le nombre de faces *avant* le premier pile peut être nul. Le *numéro* du premier pile ne le peut pas. Les deux variables diffèrent d'une unité.

### Q10
> [!INDICATION]
> Réserver le dernier jet. Combien de piles doivent déjà être sortis juste avant lui ?
  
> [!INDICATION]
> Pour vérifier que la loi a une masse totale égale à un, repérer le paramètre de la somme de I.3 correspondant au nombre de piles déjà sortis.

#### Solution

**3. a)** Que signifie « le $r$-ième pile sort au jet $k+r$ » ? Il faut qu'il manque encore un pile à l'issue du jet précédent, puis que le dernier jet le fournisse. Réciproquement, ces deux conditions suffisent. En convenant que $S_0=0$, l'équivalence s'écrit
$$\{T_r=k+r\}=\{S_{k+r-1}=r-1\}\cap\{I_{k+r}=1\}.$$
Le premier événement ne porte que sur les jets antérieurs au dernier. On peut donc multiplier sa probabilité binomiale par $p$. Il y avait $r-1$ piles et $k$ faces ; on obtient
$$\boxed{\mathbb P(T_r=k+r)=\binom{k+r-1}{r-1}p^r x^k\qquad(k\ge0)}$$
Aucune valeur inférieure à $r$ n'est possible. Par Q6, la somme des probabilités pour les autres rangs vaut
$$p^r\sum_{k=0}^{\infty}\binom{k+r-1}{r-1}x^k=p^r(1-x)^{-r}.$$
Elle est égale à $1$ : il n'y a pas de probabilité résiduelle que le joueur attende éternellement son $r$-ième pile.

> [!PIEGE]
> Choisir $r$ positions parmi $k+r$ compterait aussi des suites où le dernier pile est sorti avant le jet $k+r$. La position du dernier succès n'est pas à choisir.

### Q11
> [!INDICATION]
> Écrire l'espérance à partir de la loi de Q10. Absorber le facteur $k+r$ dans la factorielle du numérateur.

#### Solution

**3. b)** Dans la formule de l'espérance, la valeur de la variable est $k+r$, et non $k$. D'après les factorielles,
$$(k+r)\binom{k+r-1}{r-1}=r\binom{k+r}{r}.$$
Ainsi,
$$\begin{aligned}
\mathbb E(T_r)
&=r p^r\sum_{k=0}^{\infty}\binom{k+r}{r}x^k\\
&=r p^r(1-x)^{-r-1}.
\end{aligned}$$
La convergence de la série est garantie par Q6. En remplaçant $1-x$ par $p$,
$$\boxed{\mathbb E(T_r)=\frac r p}$$
On retrouve bien l'espérance du premier rang de succès quand $r=1$.

### Q12
> [!INDICATION]
> La combinaison de moments demandée est l'espérance d'un produit de deux entiers consécutifs. Utiliser deux fois le mécanisme de Q11.

#### Solution

**3. c)** Les valeurs de $T_r(T_r+1)$ sont $(k+r)(k+r+1)$. Le premier facteur a déjà été absorbé en Q11 ; le second élève de nouveau les indices du coefficient binomial :
$$(k+r+1)(k+r)\binom{k+r-1}{r-1}=r(r+1)\binom{k+r+1}{r+1}.$$
L'espérance du produit est donc $r(r+1)p^r s(r+1)$, finie d'après I.3. Il vient
$$\boxed{\mathbb E(T_r^2)+\mathbb E(T_r)=\frac{r(r+1)}{p^2}}$$
En retranchant $r/p$, on trouve $\mathbb E(T_r^2)=r(r+x)/p^2$. En retranchant encore $(r/p)^2$, on obtient
$$\boxed{\operatorname{Var}(T_r)=\frac{rx}{p^2}}$$

> [!METHODE]
> En présence de coefficients binomiaux, remplacer le carré $t^2$ par $t(t+1)-t$ permet de réutiliser deux sommes connues, sans calculer une nouvelle série.

## Partie II — B) Arrêt dès le $N$-ième pile ou le $N$-ième face

Cette fois, deux compteurs sont en compétition. Lequel a atteint $N$ au dernier jet ? La réponse sépare la loi de la durée en deux contributions disjointes.

### Q13
> [!INDICATION]
> Pour retarder l'arrêt autant que possible, combien de piles et combien de faces peut-on accumuler sans avoir encore atteint le seuil ?

#### Solution

**1.** L'arrêt le plus précoce s'obtient avec $N$ résultats identiques et consécutifs dès le début. À l'autre extrême, tant que la partie continue, il y a au plus $N-1$ piles et au plus $N-1$ faces, donc au plus $2N-2$ jets déjà effectués. Le jet suivant provoque nécessairement l'arrêt.

Ces bornes ne suffisent pas, à elles seules, à montrer que tous les entiers intermédiaires sont possibles. Pour $0\le k<N$, prenons $k$ faces, puis $N$ piles : aucun arrêt par face n'a eu lieu et le dernier pile termine la partie au jet $N+k$. Cette suite a une probabilité non nulle. D'où
$$\boxed{Z\text{ prend les valeurs }N,N+1,\ldots,2N-1}$$

### Q14
> [!INDICATION]
> Refaire le décompte de Q10 pour une fin par pile. Ajouter la contrainte qui interdit une victoire antérieure de face.

#### Solution

**2.** Si le jet $N+k$ termine la partie en donnant pile, les $N+k-1$ jets précédents comprennent exactement $N-1$ piles et $k$ faces. Pour $k<N$, tous les arrangements de ces jets sont admissibles : aucun préfixe ne peut contenir $N$ exemplaires de l'une des issues. Choisir les positions des $k$ faces suffit à déterminer un arrangement. Le dernier jet, lui, est imposé.

Pour chaque arrangement complété du dernier pile, la probabilité est $p^N x^k$. La probabilité **conjointe** cherchée est donc
$$\boxed{\binom{N+k-1}{k}p^N x^k\qquad(0\le k<N)}$$
Pour $k\ge N$, il y aurait eu au moins $N$ faces avant le dernier pile : **la réponse est zéro**.

### Q15
> [!INDICATION]
> Échanger les noms des deux issues dans Q14. Peut-on avoir les deux types de fin au même jet ?

#### Solution

**3.** Si la fin a lieu par face, l'argument précédent donne $\binom{N+k-1}{k}x^N p^k$, sur la même plage d'indices. Comme le dernier jet ne peut être à la fois pile et face, les deux probabilités s'additionnent :
$$\boxed{\mathbb P(Z=N+k)=\binom{N+k-1}{k}\bigl(p^N x^k+x^N p^k\bigr)\qquad(0\le k<N)}$$
Ailleurs la probabilité est nulle. La normalisation résulte de Q13 : toute partie s'arrête et possède exactement un de ces types de fin. Pour $N=1$, la formule donne bien $p+x=1$ pour un arrêt dès le premier jet.

## Partie II — C) Mise fixe d'un franc

On ne s'arrête plus parce que face aurait atteint un seuil. On tient les comptes jusqu'au succès demandé, c'est-à-dire jusqu'au jet $T_r$. Le versement brut sur pile est noté $\lambda>1$, en francs pour un franc misé.

### Q16
> [!INDICATION]
> Faire deux colonnes : mises payées, versements reçus. Dans quelle colonne figure la mise du jet gagnant ?

#### Solution

**1.** Si le premier succès survient au jet $t$, le joueur a payé un franc lors de chacun des $t$ jets. Il reçoit $\lambda$ francs au dernier et rien aux autres. Le bénéfice net vaut donc $\lambda-t$. Cette identité pour chaque valeur $t$ donne l'identité de variables
$$\boxed{G_1=\lambda-T_1}$$
$T_1$ a une espérance finie par Q9 ; on peut donc prendre l'espérance des deux côtés :
$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

### Q17
> [!INDICATION]
> Au moment considéré, lequel des deux nombres est fixé à l'avance : le nombre de jets ou le nombre de versements ?

#### Solution

**2.** Le rang d'arrêt est $T_r$. Il est aléatoire, mais le nombre de versements est exactement $r$. Le montant reçu est donc $r\lambda$ et la dépense totale vaut $T_r$, en francs :
$$\boxed{G_r=r\lambda-T_r}$$
La variable $T_r$ étant intégrable, Q11 et la linéarité donnent
$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$
Autrement dit, au versement par succès il faut comparer non pas un franc, mais le **coût moyen de l'attente** d'un succès.

### Q18
> [!INDICATION]
> Séparer le facteur dépendant de $r$ du coefficient qui détermine le signe. Ne pas perdre le cas d'égalité.

#### Solution

**3.** Le coefficient de $r$ dans l'espérance est $\lambda-1/p$. Son signe est celui de $\lambda p-1$, car $p$ est strictement positif. Par conséquent,
$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
+\infty & \text{si }\lambda p>1,\\
0 & \text{si }\lambda p=1,\\
-\infty & \text{si }\lambda p<1.
\end{cases}$$
Dans le cas central, **chaque espérance est nulle** : il ne s'agit pas seulement d'une compensation qui apparaîtrait à la limite.

## Partie II — C) Mises géométriques

Dans cette rédaction, la première mise vaut $1$, la deuxième $a$, la troisième $a^2$, et ainsi de suite. Deux sommes seront nécessaires : celle des mises, payées à **tous** les jets, et celle des versements, reçus seulement aux jets $T_1,\ldots,T_r$.

### Q19
> [!INDICATION]
> Remplacer $a$ par sa valeur dans la mise avant d'écrire une formule de somme géométrique.

#### Solution

**1. a)** Si $a=1$, les $T_1$ mises sont toutes de un franc et le premier pile rapporte un versement brut de $\lambda$ francs. C'est exactement le premier cas de la rédaction à mise fixe :
$$G_1=\lambda-T_1.$$
En utilisant la loi géométrique du temps d'attente,
$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

### Q20
> [!INDICATION]
> Pour le même $a$, dresser le bilan au rang $T_r$. Utiliser le moment de la partie A plutôt que de recalculer la loi du gain.

#### Solution

**1. b)** La mise ne dépendant pas du rang, le total payé est $T_r$. Le versement ne dépendant pas non plus du rang, le total reçu est $r\lambda$. D'où **$G_r=r\lambda-T_r$** et
$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$
Ce cas fournira un contrôle du calcul avec $a>1$ : il faudra le retrouver en faisant tendre $a$ vers $1$, mais non en divisant directement par $a-1$ au point $1$.

### Q21
> [!INDICATION]
> Fixer d'abord une valeur $t$ du rang du premier succès. Écrire le versement final et la somme de toutes les mises, puis regrouper les termes en $a^t$.
  
> [!INDICATION]
> Étudier séparément le cas où le coefficient de $a^t$ s'annule. Dans les autres cas, identifier la raison de la série qui donne le moment de $a^{T_1}$.

#### Solution

**2. a)** Supposons $a>1$. Sur l'événement $\{T_1=t\}$, le joueur reçoit $\lambda a^{t-1}$ et a payé $1+a+\cdots+a^{t-1}$. En remplaçant la somme par son expression et en regroupant, on obtient
$$G_1=\frac1{a-1}+\left(\frac{\lambda}{a}-\frac1{a-1}\right)a^{T_1}.$$
Pour la suite, notons $c=1/(a-1)$ et $b=\lambda/a-c$. Comme $a^t$ varie strictement avec $t$ et que toutes les valeurs $t\ge1$ sont possibles, **$G_1$ est constant exactement si $b=0$**. Cette équation s'écrit $\lambda(a-1)=a$, d'où
$$\boxed{a_*=\frac{\lambda}{\lambda-1}}$$
Ce choix est bien supérieur à $1$. Le gain vaut alors $c$, soit **$\lambda-1$ francs**, quel que soit le rang du premier pile.

Étudions maintenant les espérances. La série du moment positif est
$$\sum_{t=1}^{\infty}a^t p x^{t-1}=ap\sum_{k=0}^{\infty}(ax)^k.$$
La condition de convergence est **$ax<1$**, stricte. Si elle est satisfaite, posons
$$\rho=\mathbb E(a^{T_1})=\frac{ap}{1-ax}.$$
On a alors
$$\begin{aligned}
\mathbb E(G_1)
&=\frac{1-\rho}{a-1}+\frac{\lambda}{a}\rho\\
&=\frac{\lambda p-1}{1-ax}.
\end{aligned}$$
La simplification utilise $\rho-1=(a-1)/(1-ax)$.

Si $ax\ge1$, le moment de $a^{T_1}$ est infini. Lorsque $b\ne0$, pour $t$ assez grand, $|c+b a^t|\ge |b|a^t/2$ ; le gain n'est donc pas intégrable. Mais lorsque $b=0$, **le gain constant conserve son espérance $\lambda-1$**, sans condition sur $ax$.

> [!PIEGE]
> Il faut regrouper les termes *avant* de prendre leur espérance. Par exemple, pour $\lambda=a=2$ et $x=1/2$, la dépense et le versement ont chacun une moyenne infinie, mais leur différence au premier succès vaut toujours un franc.

### Q22
> [!INDICATION]
> Les versements sont au nombre de deux, mais les dépenses forment une seule somme allant du premier jet jusqu'au deuxième succès.
  
> [!INDICATION]
> En cas de série divergente, ne pas conclure à partir d'une différence d'espérances infinies. Tester le gain sur les parties où le premier jet donne pile et où la deuxième attente est longue.

#### Solution

**2. b)** Le premier versement vaut $\lambda a^{T_1-1}$, le deuxième $\lambda a^{T_2-1}$. Les mises payées totalisent $(a^{T_2}-1)/(a-1)$. Avec les notations de Q21,
$$\boxed{G_2=c+\frac{\lambda}{a}a^{T_1}+b\,a^{T_2}}$$
Pour $ax<1$, la loi de $T_2$ se somme à l'aide de Q7 :
$$\begin{aligned}
\mathbb E(a^{T_2})
&=(ap)^2\sum_{k=0}^{\infty}(k+1)(ax)^k\\
&=\rho^2.
\end{aligned}$$
Les deux termes aléatoires du gain sont intégrables. Son espérance vaut $c+(\lambda/a)\rho+b\rho^2$. Pour simplifier, on peut aussi décomposer le gain en $G_1$ et le gain du deuxième bloc d'attente : après le jet $T_1$, la première mise du nouveau bloc est multipliée par $a^{T_1}$. Algébriquement, $c+(\lambda/a)\rho+b\rho^2=(c+b\rho)(1+\rho)$ puisque $b+c=\lambda/a$. Ainsi,
$$\boxed{\mathbb E(G_2)=\frac{\lambda p-1}{1-ax}(1+\rho)}$$

Pour $ax\ge1$, deux cas sont à distinguer.

- Si $b=0$, le gain vaut $c+(\lambda/a)a^{T_1}$ : c'est une variable positive d'espérance infinie.
- Si $b\ne0$, considérons les suites commençant par pile, puis $t-1$ faces, puis pile. Pour chaque $t\ge1$, leur probabilité est $p^2 x^{t-1}$ et le gain vaut $c+\lambda+b a^{1+t}$. Sa valeur absolue est équivalente à $|b|a^{1+t}$. Les contributions de ces événements disjoints à $\mathbb E|G_2|$ forment déjà une série divergente.

Ainsi **le cas de compensation totale du premier succès ne se prolonge pas au deuxième : $G_2$ est intégrable si et seulement si $ax<1$**.

### Q23
> [!INDICATION]
> Écrire une somme indexée par les succès pour les versements, et une somme indexée par les jets pour les dépenses. Seule la seconde est immédiatement géométrique.
  
> [!INDICATION]
> Dans le calcul de $\mathbb E(a^{T_j})$, remplacer $T_j$ par $k+j$ et utiliser la loi de II.A. Pour la nécessité de la condition d'intégrabilité, isoler la dernière attente.

#### Solution

**2. c)** Au temps $T_r$, le gain est exactement
$$G_r=\frac{\lambda}{a}\sum_{j=1}^r a^{T_j}-\frac{a^{T_r}-1}{a-1}.$$
Les temps $T_1,\ldots,T_r$ ne sont pas indépendants. Ce n'est pas nécessaire : on veut additionner des espérances, non en prendre le produit.

**Calcul dans le domaine de convergence.** Le moment de chaque terme positif se lit sur la loi du rang :
$$\begin{aligned}
\mathbb E(a^{T_j})
&=\sum_{k=0}^{\infty}a^{k+j}\binom{k+j-1}{j-1}p^j x^k\\
&=(ap)^j\sum_{k=0}^{\infty}\binom{k+j-1}{j-1}(ax)^k.
\end{aligned}$$
Q7 s'applique avec l'argument $ax$ et l'indice $j-1$. Pour $ax<1$, elle donne **$\mathbb E(a^{T_j})=\rho^j$**. Ce résultat établit aussi l'intégrabilité du gain, combinaison finie de variables intégrables.

Pour sommer les espérances, on utilise $\rho-1=(a-1)/(1-ax)$, non nul ici :
$$\begin{aligned}
\mathbb E(G_r)
&=\frac{\lambda}{a}\sum_{j=1}^r \rho^j-\frac{\rho^r-1}{a-1}\\
&=(\rho^r-1)\left(\frac{\lambda}{a}\frac{\rho}{\rho-1}-\frac1{a-1}\right)\\
&=\frac{\lambda p-1}{a-1}(\rho^r-1).
\end{aligned}$$
Avec les lettres du sujet, cela donne
$$\boxed{\mathbb E(G_r)=\frac{1-\lambda(1-x)}{a-1}\left[1-\frac{a^r(1-x)^r}{(1-ax)^r}\right]}$$

**Nécessité pour $r\ge2$.** Si $ax\ge1$, réorganisons le gain *sur chaque partie* :
$$G_r=c+\frac{\lambda}{a}\sum_{j=1}^{r-1}a^{T_j}+b\,a^{T_r}.$$
Lorsque $b=0$, tous les termes restants sont positifs et, dès $r=2$, le terme en $a^{T_1}$ suffit à faire diverger l'espérance. Lorsque $b\ne0$, fixons les $r-1$ premiers jets à pile. Si la dernière attente dure $t$ jets, les temps antérieurs sont fixés mais $T_r=r-1+t$. Le gain a alors la forme $K+b a^{r-1+t}$ avec $K$ indépendant de $t$. La probabilité de ce début de partie est $p^r x^{t-1}$. Pour $t$ assez grand, la contribution à l'espérance absolue est minorée par une constante strictement positive fois $(ax)^{t-1}$. Sa somme diverge, y compris si $ax=1$.

**Conclusion.** Pour $r\ge2$, la condition est exactement **$ax<1$**. Pour $r=1$, Q21 ajoute le cas $a=a_*$ : l'espérance vaut alors $\lambda-1$. Si $ax\ne1$, cette valeur s'obtient aussi par simplification de l'expression rationnelle au rang $1$ ; si $ax=1$, seul le calcul direct sur le gain est valable.

### Q24
> [!INDICATION]
> Pour la limite en $r$, comparer $\rho$ à $1$. Pour la limite en $a$, factoriser la différence de deux puissances avant de remplacer $a$ par sa limite.

#### Solution

**2. d) À $a$ fixé.** Si $a>1$ et $ax<1$, la différence $\rho-1=(a-1)/(1-ax)$ est strictement positive. La puissance $\rho^r$ tend donc vers $+\infty$. Dans la formule de Q23, le signe du facteur restant est celui de $\lambda p-1$. Il en résulte
$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
+\infty & \text{si }\lambda p>1,\\
0 & \text{si }\lambda p=1,\\
-\infty & \text{si }\lambda p<1.
\end{cases}$$
Au milieu, la moyenne vaut zéro à tout rang. Si $ax\ge1$, les espérances ne sont pas finies pour $r\ge2$ : le seul gain éventuellement constant au premier succès ne donne pas une limite de telles espérances.

**À $r$ fixé.** Comme $x<1$, l'intervalle $1<a<1/x$ permet bien d'approcher $1$ par la droite tout en conservant l'intégrabilité. Lorsque $a\downarrow1$, $\rho\to1$. Le quotient qui semble indéterminé s'écrit
$$\begin{aligned}
\frac{\rho^r-1}{a-1}
&=(1+\rho+\cdots+\rho^{r-1})\frac{\rho-1}{a-1}\\
&=\frac{1+\rho+\cdots+\rho^{r-1}}{1-ax}.
\end{aligned}$$
Le numérateur tend vers $r$, le dénominateur vers $p$. Après multiplication par $\lambda p-1$, on obtient
$$\boxed{\lim_{a\downarrow1}\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$
C'est précisément le résultat à mise fixe de Q20.

### Q25
> [!INDICATION]
> La démonstration de Q23 utilisait deux conditions distinctes : l'une pour sommer une série, l'autre pour diviser par $a-1$. Examiner chacune pour une mise décroissante.

#### Solution

**3. a)** Avec $0<a<1$, le produit $ax$ est strictement inférieur à $1$. Les moments de $a^{T_j}$ existent ; on peut même l'affirmer avant tout calcul puisque $0<a^{T_j}\le1$. La somme des mises s'écrit toujours $(a^{T_r}-1)/(a-1)$ et les calculs algébriques de Q23 n'ont pas changé. **La formule de Q23 reste donc valable.**

Ce qui change est le comportement de $\rho^r$. Comme $a-1<0$ et $1-ax>0$, la relation pour $\rho-1$ montre que $0<\rho<1$. On obtient, pour tout signe du gain par franc,
$$\boxed{\lim_{r\to\infty}\mathbb E(G_r)=\frac{\lambda p-1}{1-a}}$$

> [!METHODE]
> Un contrôle d'ordre de grandeur est possible avant même de chercher la limite : avec des mises décroissantes, la somme de toutes les mises possibles est finie. Un gain cumulé ne peut donc pas avoir ici d'espérance qui croisse sans borne.

### Q26
> [!INDICATION]
> Séparer ce qui est payé dans tous les cas de ce qui n'est reçu que sur pile. Une indicatrice permet d'activer le seul terme conditionnel.

#### Solution

**3. b)** Reprenons $I_k$, l'indicatrice de pile au jet $k$. C'est une variable de Bernoulli de paramètre $p$. Le joueur paie $a^{k-1}$ francs dans tous les cas et reçoit $\lambda a^{k-1}I_k$. Ainsi,
$$\boxed{g_k=a^{k-1}(\lambda I_k-1)}$$
Pour $I_k=0$, la perte est bien la mise entière. Pour $I_k=1$, le bénéfice est $(\lambda-1)a^{k-1}$, et non $\lambda a^{k-1}$, qui n'est que le versement brut.

### Q27
> [!INDICATION]
> Cette fois l'horizon est un nombre de jets fixé à l'avance. Prendre l'espérance jet par jet avant de sommer.

#### Solution

**3. c)** Au jet $k$, la mise est déterministe, donc
$$\mathbb E(g_k)=a^{k-1}(\lambda p-1).$$
L'addition des $m$ gains et la linéarité de l'espérance donnent
$$\begin{aligned}
\mathbb E(H_m)
&=(\lambda p-1)\sum_{k=1}^m a^{k-1}\\
&=(\lambda p-1)\frac{1-a^m}{1-a}.
\end{aligned}$$
Comme $a^m\to0$, la limite est
$$\boxed{\lim_{m\to\infty}\mathbb E(H_m)=\frac{\lambda p-1}{1-a}}$$

**Pourquoi retrouve-t-on la limite de Q25 ?** Les horizons $r$ jets et $r$ succès sont différents, mais $T_r\ge r$. En notant $L=\max(1,\lambda-1)$, la valeur absolue du gain d'un jet est au plus $L$ fois sa mise. Sur chaque partie où $T_r$ est fini,
$$|G_r-H_r|\le L\sum_{k=r+1}^{\infty}a^{k-1}=\frac{L a^r}{1-a}.$$
La borne tend vers zéro indépendamment des résultats des jets. Cela explique l'égalité des deux limites sans supposer que les durées de jeu sont proches.

## Bilan

Trois gestes permettent de refaire l'essentiel du problème :

1. **Pour sommer, décaler puis soustraire.** Dans un polynôme, examiner le terme constant et celui de plus haut degré. Le second fournit souvent le reste dont il faudra prouver la convergence vers zéro.
2. **Pour décrire un rang d'arrêt, fixer le dernier jet.** Compter seulement les issues encore libres avant lui. Si deux seuils sont en compétition, vérifier aussi que le seuil concurrent n'a pas déjà été franchi.
3. **Pour prendre l'espérance d'un gain, établir d'abord le bilan sur une partie.** C'est ce qui distingue la condition $ax<1$ pour les moments exponentiels de l'exception du gain constant au premier succès. Une différence parfaitement définie sur chaque partie ne se calcule pas comme une différence de deux moyennes infinies.
