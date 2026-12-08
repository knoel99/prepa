# HEC Option générale — Mathématiques II 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L'urne contient au départ autant de boules blanches que de noires. Une noire met fin aux tirages, tandis qu'une blanche est remise et entraîne l'ajout d'autres blanches. Deux questions doivent être distinguées : **finira-t-on par tirer une noire ?** Et, si oui presque sûrement, **combien de tirages faut-il en moyenne ?**

- **Partie I, Q1 à Q17.** L'ajout est constant. Le cas où l'ajout égale l'effectif noir se résout par télescopage et sert de référence. Le point central est ensuite la formule de l'espérance par les probabilités de queue. Elle permet de décider si le rang d'arrêt est intégrable sans calculer sa loi terme par terme.
- **Partie II, Q18 à Q26.** L'effectif blanc suit une suite croissante donnée. Le logarithme transforme la probabilité de poursuivre les tirages en une somme que l'on peut comparer à une série. Pour un renforcement géométrique, une majoration explicite de l'erreur permet d'arrêter un calcul en Pascal avec la précision voulue.

**Organisation du travail.** Les premiers produits de probabilités et les sommes télescopiques sont les questions les plus accessibles. Dans les quatre heures de l'épreuve, il vaut mieux réserver du temps à deux calculs d'indices : la somme des queues en I.4 et la sommation de la relation (2) en I.6. En II.2, écrire sur le brouillon ce que représentent les variables du programme avant d'écrire la boucle.

## Partie I

On convient que $A_0=\Omega$ et on note $A_n$ l'événement « les $n$ premiers tirages ont donné des blanches ». **Rappel de cours :** pour des événements emboîtés, $\mathbb P(A_{k+1})=\mathbb P(A_k)\mathbb P(A_{k+1}\mid A_k)$ si $\mathbb P(A_k)>0$. Ici, savoir que $A_k$ est réalisé fixe exactement la composition de l'urne au tirage suivant.

### Q1

**I.1.a) — Premier tirage noir lorsque $a=b$.**

> [!INDICATION]
> Dessiner seulement la branche de l'arbre qui mène à un arrêt au rang $n$. Quelle est la composition de l'urne juste avant chacun des tirages de cette branche ?

> [!INDICATION]
> Séparer la probabilité d'atteindre le dernier tirage de la probabilité d'y tirer une noire.

#### Solution

Avant le tirage de rang $j$, s'il a lieu, on a déjà tiré $j-1$ blanches. L'urne contient donc $b+(j-1)b=jb$ boules blanches, mais toujours $b$ noires. La probabilité d'une blanche à cette étape est $j/(j+1)$.

Pour atteindre le tirage $n$, il faut suivre $n-1$ fois la branche « blanche ». Il vient
$$\mathbb P(A_{n-1})=\prod_{j=1}^{n-1}\frac j{j+1}=\frac1n.$$
Une fois ce tirage atteint, la probabilité conditionnelle d'une noire est $1/(n+1)$. Ainsi, pour tout $n\ge1$,
$$\boxed{\mathbb P(X=n)=\frac1{n(n+1)}.}$$
Au premier tirage, la formule redonne bien $1/2$.

> [!PIEGE]
> $1/(n+1)$ n'est pas la probabilité de s'arrêter au rang $n$ : c'est la probabilité de s'y arrêter **sachant qu'on l'a atteint**.

### Q2

**I.1.b) — Décomposition de $p_n$.**

> [!INDICATION]
> Réduire les deux fractions proposées au même dénominateur, puis identifier le coefficient de $n$ et le terme constant du numérateur.

#### Solution

Le numérateur de $\alpha/n+\beta/(n+1)$ après réduction est $\alpha(n+1)+\beta n$. Pour qu'il soit égal à $1$ pour tous les entiers $n\ge1$, il faut et il suffit que $\alpha+\beta=0$ et $\alpha=1$. Ainsi $\beta=-1$ et
$$\boxed{p_n=\frac1n-\frac1{n+1}.}$$

### Q3

**I.1.c) — Somme des probabilités d'arrêt.**

> [!INDICATION]
> Écrire d'abord la somme jusqu'à un rang fini : quels termes subsistent après les simplifications ?

#### Solution

La fraction $-1/(k+1)$ de $p_k$ annule la première fraction de $p_{k+1}$. Il reste
$$\sum_{k=1}^{n}p_k=1-\frac1{n+1}.$$
Le dernier terme tend vers zéro. Par conséquent,
$$\boxed{\sum_{k=1}^{\infty}p_k=1.}$$
La loi autorisait une valeur supplémentaire, $X=0$, pour le cas où la suite des blanches ne s'interrompt jamais. Il ne reste aucune masse pour cette valeur : $\mathbb P(X=0)=0$.

### Q4

**I.1.d) — Espérance de $X$.**

> [!INDICATION]
> La série qui définit l'espérance ne somme pas les probabilités seules. Former son terme général avant de choisir une série de référence.

#### Solution

Une variable aléatoire à valeurs entières positives ou nulles a une espérance finie lorsque la série de terme général $n\mathbb P(X=n)$ converge. Ici,
$$n\mathbb P(X=n)=\frac1{n+1}.$$
La somme jusqu'au rang $N$ est une somme harmonique privée de son premier terme ; elle tend vers $+\infty$. **L'espérance de $X$ n'est pas finie.**

> [!METHODE]
> La somme des $p_n$ répond à la question de l'arrêt presque sûr. La somme des $np_n$ répond à celle du temps moyen. Cet exemple montre pourquoi la première réponse ne suffit pas à déterminer la seconde.

### Q5

**I.2) — Probabilité de $n$ blanches dans le cas général.**

> [!INDICATION]
> Après $k$ blanches, compter séparément les deux couleurs. Pour le premier facteur du produit, prendre $k=0$.

#### Solution

Après $k$ blanches, l'effectif blanc est passé de $b$ à $b+ka$, l'effectif noir restant égal à $b$. Conditionnellement à $A_k$, la probabilité de tirer une nouvelle blanche vaut donc $(b+ka)/(2b+ka)$. Puisque $A_{k+1}\subset A_k$,
$$\mathbb P(A_{k+1})=\mathbb P(A_k)\frac{b+ka}{2b+ka}.$$
En itérant à partir de $\mathbb P(A_0)=1$, on trouve
$$\boxed{\mathbb P(A_n)=\prod_{k=0}^{n-1}\frac{b+ka}{2b+ka}.}$$
Le facteur d'indice $0$ vaut $1/2$ ; celui d'indice $n-1$ correspond au $n$-ième tirage, et non au suivant. Aucune hypothèse d'indépendance n'intervient.

### Q6

**I.3.a) — Limite de la probabilité de poursuivre.**

> [!INDICATION]
> Dans le produit de facteurs $1+x_k$, regrouper les termes selon leur degré. Que peut-on supprimer pour obtenir un minorant ?

> [!INDICATION]
> Appliquer cette minoration à l'inverse de la probabilité. Comparer ensuite les dénominateurs $b+ka$ à un multiple de $k+1$.

#### Solution

Dans le développement de $\prod_{k=0}^{n-1}(1+x_k)$, le terme constant vaut $1$ et la somme des termes de degré un est $\sum_{k=0}^{n-1}x_k$. Pour $x_k\ge0$, les autres termes sont positifs ou nuls. Ainsi
$$\prod_{k=0}^{n-1}(1+x_k)\ge1+\sum_{k=0}^{n-1}x_k.$$

L'inverse de chaque facteur de Q5 s'écrit $1+b/(b+ka)$. On obtient donc
$$\frac1{\mathbb P(A_n)}\ge1+\sum_{k=0}^{n-1}\frac{b}{b+ka}.$$
Posons $C=\max(a,b)$. Comme $b+ka\le C(k+1)$, chaque terme de la somme est au moins égal à $b/[C(k+1)]$. La série harmonique diverge et $b/C>0$. L'inverse de la probabilité tend vers $+\infty$, d'où
$$\boxed{\mathbb P(A_n)\longrightarrow0.}$$

### Q7

**I.3.b) — Probabilité qu'une noire finisse par sortir.**

> [!INDICATION]
> Utiliser l'événement contraire à $A_n$. Le décomposer selon le rang de la première noire, en tenant compte du sens particulier de la valeur $0$.

#### Solution

Si $A_n$ n'est pas réalisé, une noire a été obtenue pour la première fois à l'un des rangs $1,\ldots,n$. Ces événements sont disjoints. Ainsi
$$\mathbb P(1\le X_a\le n)=1-\mathbb P(A_n).$$
La quantité de gauche est la somme des $\mathbb P(X_a=k)$ pour $1\le k\le n$. D'après Q6, le membre de droite tend vers $1$, donc
$$\boxed{\sum_{k=1}^{\infty}\mathbb P(X_a=k)=1.}$$

En particulier, $\mathbb P(X_a=0)=0$. Pour la suite, remarquons que $A_n$ se décompose en deux événements disjoints : « la noire arrivera après $n$ » et « il n'y aura jamais de noire ». Seul le premier correspond à $X_a>n$. Le second étant de probabilité nulle, **$r_n(a)=\mathbb P(A_n)$**, y compris au rang $0$.

### Q8

**I.4.a) — Sommes partielles des probabilités de queue.**

> [!INDICATION]
> Fixer une valeur $j$ de $Y$. Parmi les indices $k$ de la somme, compter ceux pour lesquels $j>k$.

> [!INDICATION]
> Distinguer les valeurs de $j$ qui sont atteintes avant la fin de la somme et celles qui la dépassent.

#### Solution

Notons $p_j=\mathbb P(Y=j)$. Dans $\mathbb P(Y>k)$, le terme $p_j$ intervient si et seulement si $k<j$. Parmi les indices $0,\ldots,n$, cela fait $j$ occurrences si $j\le n$ et $n+1$ occurrences si $j\ge n+1$. Par conséquent,
$$\boxed{\sum_{k=0}^{n}\mathbb P(Y>k)=\sum_{j=1}^{n}j p_j+(n+1)\sum_{j=n+1}^{\infty}p_j.}$$

Cette somme $E_n$ est l'espérance de $\min(Y,n+1)$ : chaque valeur de $Y$ contribue à hauteur de sa valeur, plafonnée à $n+1$. Pour une troncature à l'indice $n-1$, le plafond est $n$ et l'identité devient
$$\sum_{k=0}^{n-1}\mathbb P(Y>k)=\sum_{j=1}^{n}j p_j+n\sum_{j=n+1}^{\infty}p_j.$$

> [!PIEGE]
> Pour une queue écrite avec le signe strict $>$, il faut commencer à $k=0$. Si $Y=1$, c'est précisément la queue d'indice $0$ qui compte cette valeur une fois.

### Q9

**I.4.b) — De l'existence de l'espérance à la convergence de $(E_n)$.**

> [!INDICATION]
> Pour la monotonie, regarder le terme ajouté ; pour la majoration, comparer le coefficient de chaque $p_j$ à $j$.

#### Solution

Le passage au rang suivant ajoute une probabilité. La suite $(E_n)$ est donc croissante au sens large. Si $\mathbb E(Y)$ est finie, les coefficients trouvés à la question précédente vérifient $\min(j,n+1)\le j$, ce qui donne
$$E_n\le\sum_{j=1}^{\infty}j p_j=\mathbb E(Y).$$
Une suite croissante et majorée converge. **La convergence de $(E_n)$ est donc nécessaire à l'existence d'une espérance finie.** L'inégalité est large : par exemple, si $Y$ vaut toujours $1$, toutes les sommes $E_n$ valent déjà $\mathbb E(Y)$.

### Q10

**I.4.c) — Réciproque.**

> [!INDICATION]
> Dans l'expression de Q8, ne conserver que les contributions des valeurs $1$ à $n$. Utiliser le critère de convergence d'une série à termes positifs.

#### Solution

Le terme de reste dans la formule de Q8 est positif ou nul, donc
$$p_1+2p_2+\cdots+np_n\le E_n.$$
Si $(E_n)$ converge, son supremum est fini. Les sommes partielles de la série $\sum_{j\ge1}j p_j$ sont donc majorées par ce supremum. Elles sont également croissantes ; leur limite est finie. Par définition, **$Y$ admet une espérance finie**.

### Q11

**I.4.d) — Valeur de la somme des queues.**

> [!INDICATION]
> Les deux questions précédentes fournissent un minorant et un majorant de $E_n$. Comparer leurs limites.

#### Solution

Les conditions de convergence sont maintenant équivalentes. Lorsqu'elles sont satisfaites, les résultats précédents donnent
$$\sum_{j=1}^{n}j p_j\le E_n\le\mathbb E(Y).$$
Le premier membre tend vers $\mathbb E(Y)$ par définition de l'espérance discrète. Le théorème d'encadrement livre donc la relation (1) :
$$\boxed{\mathbb E(Y)=\sum_{n=0}^{\infty}\mathbb P(Y>n).}$$

> [!METHODE]
> Pour un temps d'attente, « ne pas s'être arrêté après $n$ étapes » est souvent plus facile à décrire que « s'arrêter exactement à l'étape $n$ ». La formule (1) exploite directement la première description.

### Q12

**I.5.a) — Comparaison de deux renforcements.**

> [!INDICATION]
> Comparer d'abord un seul facteur de $r_n$ pour deux valeurs de $a$. Il est plus simple de comparer les probabilités conditionnelles de noire.

> [!INDICATION]
> Choisir ensuite comme référence la valeur de l'ajout déjà étudiée en I.1.

#### Solution

On fixe $b$ et on fait varier $a$. Au tirage suivant $k$ blanches, la probabilité d'une noire est $b/(2b+ka)$. Elle diminue au sens large quand $a$ augmente. La probabilité d'une blanche, son complément, augmente donc au sens large. Les facteurs de $r_n(a)$ étant positifs, leur produit vérifie
$$r_n(a_1)\le r_n(a_2)\qquad(a_1\le a_2).$$
Cette comparaison inclut le cas $n=0$, où les deux membres valent $1$.

Pour $a=b$, les facteurs successifs se simplifient et $r_n(b)=1/(n+1)$. Pour tout $a\ge b$, on a donc
$$r_n(a)\ge\frac1{n+1}.$$
Ce minorant harmonique établit que **$\sum r_n(a)$ diverge pour $a\ge b$**. Il n'est pas nécessaire de disposer d'une formule simplifiée pour le produit lorsque $a>b$.

### Q13

**I.5.b) — Conséquence pour le rang d'arrêt.**

> [!INDICATION]
> Appliquer l'équivalence de I.4, et non la seule conclusion de I.3 sur l'arrêt presque sûr.

#### Solution

La valeur $0$ de $X_a$ est de probabilité nulle. On peut donc modifier $X_a$ sur cet événement pour appliquer, sans changer sa loi, le résultat établi pour les variables à valeurs dans $\mathbb N^*$. La série des probabilités de queue diverge par Q12. **Pour $a\ge b$, l'arrêt reste presque sûr, mais le rang d'arrêt n'a pas d'espérance finie.**

### Q14

**I.6.a) — Étude de $nr_n(a)$ lorsque $a<b$.**

> [!INDICATION]
> Pour comparer deux produits consécutifs, isoler leur dernier facteur.

> [!INDICATION]
> Former la différence de deux termes consécutifs de la suite demandée ; il suffit d'en déterminer le signe pour les grands indices.

#### Solution

Écrivons $r_n=r_n(a)$. Le produit de $n+1$ facteurs diffère de celui de $n$ facteurs par la probabilité d'une blanche après $n$ blanches. Ainsi
$$\boxed{r_{n+1}=\frac{an+b}{an+2b}\,r_n.}$$
Après mise au même dénominateur,
$$\begin{aligned}
(n+1)r_{n+1}-nr_n
&=r_n\frac{(n+1)(an+b)-n(an+2b)}{an+2b}\\
&=r_n\frac{b+n(a-b)}{an+2b}.
\end{aligned}$$
Le dénominateur et $r_n$ sont strictement positifs. Puisque $a-b<0$, le numérateur est strictement négatif dès que $n>b/(b-a)$. Il n'est pas nécessaire que la suite décroisse dès son premier terme. Sa décroissance à partir de ce seuil et sa minoration par $0$ suffisent : **$nr_n\to\ell$ pour un réel $\ell\ge0$.**

### Q15

**I.6.b) — Conséquence d'une limite non nulle.**

> [!INDICATION]
> De quel côté de sa limite se trouve une suite strictement décroissante ? Diviser ensuite par $n$.

#### Solution

Si $\ell\ne0$, alors $\ell>0$, puisque les termes de la suite sont positifs pour $n\ge1$. À partir du seuil de décroissance stricte, $nr_n>\ell$. Il en résulte
$$r_n>\frac{\ell}{n}.$$
La somme des termes de droite diverge. La série des $r_n$ diverge donc elle aussi, et I.4 exclut une espérance finie. On a prouvé l'implication **$\ell\ne0$ entraîne la non-intégrabilité de $X_a$**. À ce stade, on n'a pas encore décidé si cette hypothèse est réalisée.

### Q16

**I.6.c) — Préparation d'un télescopage.**

> [!INDICATION]
> Dans la récurrence de Q14, éliminer le dénominateur. Faire ensuite apparaître le coefficient $a(k+1)$ devant $r_{k+1}$.

#### Solution

La récurrence pour $r_{k+1}$ s'écrit
$$(ak+2b)r_{k+1}=(ak+b)r_k.$$
La différence entre le coefficient voulu $a(k+1)$ et le coefficient disponible $ak+2b$ vaut $a-2b$. En ajoutant $(a-2b)r_{k+1}$ puis en retranchant $ak r_k$, on trouve bien
$$\boxed{a(k+1)r_{k+1}-ak r_k=(a-2b)r_{k+1}+b r_k.}$$
L'intérêt de la relation (2) est que son membre de gauche est la différence de deux termes consécutifs de la suite $(ak r_k)$.

### Q17

**I.6.d) — Existence puis calcul de l'espérance.**

> [!INDICATION]
> Sommer d'abord jusqu'à un rang fini. Dans la somme décalée des $r_{k+1}$, repérer le terme perdu et le terme gagné.

> [!INDICATION]
> Garder $\ell$ comme inconnue lors du premier passage à la limite. Une fois la convergence de la série prouvée, revenir à Q15.

#### Solution

Posons $S_n=r_0+\cdots+r_n$. À gauche de (2), la sommation laisse $a(n+1)r_{n+1}$ ; le terme de bord inférieur vaut zéro. À droite, la somme portant sur $r_{k+1}$ vaut $S_n-r_0+r_{n+1}$. Comme $r_0=1$,
$$a(n+1)r_{n+1}=(a-2b)(S_n-1+r_{n+1})+bS_n.$$
En isolant la somme cherchée, on obtient
$$(b-a)S_n=2b-a-(an+2b)r_{n+1}.$$

D'après Q6, $r_{n+1}\to0$. Par Q14, $(n+1)r_{n+1}\to\ell$. Comme $an+2b=a(n+1)+(2b-a)$, le dernier terme de la formule tend vers $a\ell$. Ainsi $S_n$ a une limite finie : le diviseur $b-a$ est strictement positif. La relation (1) établit l'existence de l'espérance de $X_a$.

La contraposée de Q15 donne alors $\ell=0$. Une seconde lecture de la limite fournit la valeur cherchée :
$$\boxed{\mathbb E(X_a)=\frac{2b-a}{b-a}\quad(1\le a<b).}$$

**Vérification.** Pour $b=2$ et $a=1$, le produit de Q5 donne $r_n=6/[(n+2)(n+3)]$. Sa somme à partir de $n=0$ vaut $3$ par télescopage, en accord avec la formule.

> [!PIEGE]
> On ne peut pas poser $\ell=0$ au seul motif que $r_n\to0$ : la limite porte sur $nr_n$. C'est la convergence de la somme des queues, établie sans cette hypothèse, qui permet de conclure.

## Partie II

L'effectif noir reste fixé à $b$, mais le nombre de blanches après $n$ blanches est désormais $u_n$. Le calcul conditionnel de la partie I reste valable. En revanche, on ne sait plus d'avance si la probabilité d'une suite infinie de blanches est nulle.

### Q18

**II.1.a) — Expression de $q_n$.**

> [!INDICATION]
> Identifier l'effectif blanc **avant** le tirage de rang $k+1$. Reprendre le raisonnement par conditionnement de I.2.

#### Solution

Avant le tirage $k+1$, lorsque les $k$ précédents ont donné des blanches, il y a $u_k$ blanches et $b$ noires. La probabilité de poursuivre par une blanche est $u_k/(u_k+b)$. En partant de $q_0=1$, on en déduit
$$\boxed{q_n=\prod_{k=0}^{n-1}\frac{u_k}{u_k+b}.}$$
Le premier facteur vaut $1/2$, car $u_0=b$. L'effectif $u_n$ n'entre pas dans $q_n$ : il servira seulement au calcul de $q_{n+1}$.

### Q19

**II.1.b) — Existence de la limite $L$.**

> [!INDICATION]
> Comparer deux produits consécutifs, puis chercher une borne valable indépendamment de $n$.

#### Solution

Le facteur supplémentaire $u_n/(u_n+b)$ est strictement positif et strictement inférieur à $1$. On a donc $0<q_{n+1}<q_n$ pour tout $n$. La suite est décroissante et minorée par $0$ : elle converge. Pour $n\ge1$, elle est majorée par $q_1=1/2$, d'où
$$\boxed{0\le L\le\frac12.}$$
En fait, $L\le q_2<1/2$. L'encadrement ne décide pas si $L=0$ : une suite de termes tous strictement positifs peut avoir une limite nulle.

### Q20

**II.1.c) — De la probabilité de poursuite à la probabilité d'arrêt.**

> [!INDICATION]
> Décrire l'arrêt au rang $k$ à l'aide des deux événements emboîtés $A_{k-1}$ et $A_k$.

#### Solution

Pour qu'une noire sorte au rang $k$, il faut atteindre le rang $k$ sans avoir tiré de noire et ne pas obtenir une blanche de plus. L'événement d'arrêt est donc $A_{k-1}\setminus A_k$. Sa probabilité est
$$p_k=q_{k-1}-q_k.$$
En sommant de $1$ à $n$, les termes intérieurs s'annulent et il reste $q_0-q_n=1-q_n$. À la limite,
$$\boxed{\sum_{k=1}^{\infty}p_k=1-L.}$$
Le membre de gauche est la probabilité d'obtenir une noire à un rang fini. La probabilité complémentaire $L$ est celle de n'en obtenir aucune.

### Q21

**II.1.d) — Critère portant sur la série des $1/u_k$.**

> [!INDICATION]
> Écrire l'inverse de $q_n$ comme un produit de facteurs supérieurs à $1$. Quel outil le transforme en somme ?

> [!INDICATION]
> Pour comparer les termes de cette somme, chercher un encadrement de $\ln(1+x)$ valable sur tout l'intervalle parcouru par $b/u_k$.

#### Solution

Le logarithme de l'inverse du produit vaut
$$\ln(1/q_n)=\sum_{k=0}^{n-1}\ln\left(1+\frac{b}{u_k}\right).$$
La croissance de $(u_k)$ et la condition $u_0=b$ assurent que $0<b/u_k\le1$. Sur $[0,1]$, la dérivée de $x\mapsto\ln(1+x)$ est comprise entre $1/2$ et $1$. En intégrant de $0$ à $x$, on obtient
$$\frac{x}{2}\le\ln(1+x)\le x.$$
Ainsi
$$\frac b2\sum_{k=0}^{n-1}\frac1{u_k}
\le\ln(1/q_n)
\le b\sum_{k=0}^{n-1}\frac1{u_k}.$$

Si la série des $1/u_k$ converge, la suite croissante des logarithmes est majorée. Elle a une limite finie $s$, et $q_n$ tend vers $e^{-s}>0$. Si la série diverge, le minorant tend vers $+\infty$ ; alors $q_n$ tend vers $0$. On a donc le critère
$$\boxed{\mathbb P(\text{ne jamais tirer de noire})=0\ \Longleftrightarrow\ \sum_{k=0}^{\infty}\frac1{u_k}\text{ diverge}.}$$

> [!PIEGE]
> Écrire d'emblée $\ln(1+b/u_k)\sim b/u_k$ supposerait que $u_k$ tend vers l'infini. La seule croissance au sens large ne le garantit pas. L'encadrement sur $[0,1]$ évite cette hypothèse.

### Q22

**II.1.e) — Deux modes de renforcement.**

> [!INDICATION]
> Pour décrire physiquement chaque tirage, calculer l'ajout $u_k-u_{k-1}$. Pour décider de l'arrêt, examiner plutôt $1/u_k$.

#### Solution

**Renforcement arithmétique.** Pour $u_k=b+ka$, la différence $u_k-u_{k-1}$ vaut $a$. Chaque blanche tirée est remise avec $a$ blanches supplémentaires. On a $1/(b+ka)\sim1/(ak)$, donc la série des inverses diverge. Une suite de tirages tous blancs a une probabilité nulle : **l'arrêt est presque sûr**.

**Renforcement géométrique.** Pour $u_k=ba^k$, la $k$-ième blanche est remise et l'on ajoute
$$u_k-u_{k-1}=b(a-1)a^{k-1}.$$
Autrement dit, l'ensemble de l'effectif blanc est multiplié par $a$, tandis que les $b$ noires restent dans l'urne. Cette fois,
$$\sum_{k=0}^{\infty}\frac1{u_k}=\frac{a}{b(a-1)}.$$
La série converge pour $a\ge2$. Par Q21, **il existe une probabilité strictement positive de ne jamais obtenir de noire**. La présence permanente de noires dans l'urne n'est donc pas suffisante pour assurer l'arrêt presque sûr.

### Q23

**II.2.a) — Produit dans le cas géométrique.**

> [!INDICATION]
> Remplacer l'effectif blanc dans le produit général. Diviser ensuite le numérateur et le dénominateur de chaque facteur par cet effectif.

#### Solution

Après $k$ blanches, la proportion de blanches est $ba^k/(b+ba^k)$. Cette proportion est indépendante de $b$, puisque les deux effectifs ont $b$ comme facteur commun. On trouve
$$\boxed{q_n(a)=\prod_{k=0}^{n-1}\frac1{1+a^{-k}}.}$$
Sa limite $L(a)$ est strictement positive par Q22. Pour la calculer numériquement, on utilisera les produits finis ; il reste à savoir à quel rang s'arrêter pour atteindre une précision donnée.

### Q24

**II.2.b) — Contrôle de l'écart à la limite.**

> [!INDICATION]
> Former le rapport dans lequel les $n$ premiers facteurs s'annulent. Pour majorer le produit restant, remplacer chaque facteur par une exponentielle.

> [!INDICATION]
> Après passage à la limite en $p$, il faut passer d'une borne sur un rapport à une borne sur une différence. Utiliser à cet endroit la majoration connue de $L(a)$.

#### Solution

**Somme géométrique.** Pour $n,p\ge1$, le premier terme est $a^{-n}$, la raison est $1/a$ et il y a $p$ termes. Par conséquent,
$$\sum_{k=n}^{n+p-1}a^{-k}=\frac{1-a^{-p}}{(a-1)a^{n-1}}.$$
La somme est majorée par $h_n=1/[(a-1)a^{n-1}]$. Comme $a\ge2$ et $n\ge1$, ce majorant est au plus égal à $1$.

**Inégalité pour l'exponentielle.** Le graphe d'une fonction convexe est au-dessus de ses tangentes et au-dessous de ses cordes entre leurs extrémités. La tangente à l'exponentielle en $0$ donne $1+x\le e^x$. La corde joignant les abscisses $0$ et $1$ donne $e^x\le1+(e-1)x$ sur $[0,1]$. Comme $e-1<2$, on a bien
$$1+x\le e^x\le1+2x\qquad(0\le x\le1).$$

**Produit restant.** D'après Q23,
$$\frac{q_n(a)}{q_{n+p}(a)}=\prod_{k=n}^{n+p-1}(1+a^{-k}).$$
Chaque facteur est compris entre $1$ et $\exp(a^{-k})$. En multipliant, puis en appliquant la majoration de la somme géométrique, on trouve
$$1\le\frac{q_n(a)}{q_{n+p}(a)}\le\exp(h_n).$$
Fixons $n$ et faisons tendre $p$ vers l'infini. Comme $L(a)>0$, le rapport tend vers $q_n(a)/L(a)$. Puisque $h_n\le1$, on obtient $q_n(a)\le L(a)(1+2h_n)$. Or $2L(a)\le1$. Enfin, pour tout rang fini, $q_n(a)>q_{n+1}(a)\ge L(a)$. Il en résulte l'estimation (3) :
$$\boxed{0<q_n(a)-L(a)\le h_n=\frac1{(a-1)a^{n-1}}.}$$

> [!METHODE]
> Cette estimation a un sens numérique précis : $q_n$ approche la limite **par excès**, et $q_n-h_n$ en est un minorant. Les deux bornes se calculent sans connaître $L(a)$.

### Q25

**II.2.c) — Algorithme en Pascal et application à $a=2$.**

> [!INDICATION]
> Conserver le produit courant, la puissance négative utile au prochain facteur et la borne d'erreur courante. Aucune puissance n'a besoin d'être recalculée depuis le début.

> [!INDICATION]
> Choisir le test de boucle d'après l'erreur certifiée, et non d'après le nombre de décimales qui semblent se stabiliser.

#### Solution

Au début de l'itération de rang $n$, on veut disposer de trois valeurs : `q` représente $q_n(a)$, `t` représente $a^{-n}$ et `borne` représente $h_n$. Le rang initial est $1$ ; le facteur d'indice $0$ est donc déjà inclus dans `q`.

Pour passer au rang suivant, il faut diviser `q` par $1+\texttt{t}$ **avant** de diviser `t` par $a$. La borne est également divisée par $a$. Voici un programme qui affiche les valeurs successives et conserve la première dont l'erreur est certifiée inférieure à `eps`.

```pascal
program ApproximationL;
var
  a, n: integer;
  eps, q, t, borne: real;
begin
  readln(a, eps);
  n := 1;
  q := 0.5;
  t := 1.0 / a;
  borne := 1.0 / (a - 1);
  writeln(n, ' ', q:0:9);
  while borne >= eps do
  begin
    q := q / (1.0 + t);
    t := t / a;
    borne := borne / a;
    n := n + 1;
    writeln(n, ' ', q:0:9)
  end
end.
```

La boucle se termine car $h_n\to0$ et $\varepsilon>0$. Pour $a=2$, la borne est $2^{1-n}$. À $n=14$, elle vaut $1/8192$, encore supérieure à $10^{-4}$ ; à $n=15$, elle vaut $1/16384$, inférieure à $10^{-4}$. Le calcul du produit fournit
$$q_{15}(2)=\prod_{k=0}^{14}\frac1{1+2^{-k}}\simeq0{,}20972402.$$
En retranchant $1/16384$ pour la borne inférieure et en arrondissant les deux bornes vers l'extérieur, on obtient
$$0{,}2096629<L(2)<0{,}2097241.$$
Tout cet intervalle justifie la réponse
$$\boxed{L(2)\simeq0{,}2097\quad\text{à }10^{-4}\text{ près}.}$$

> [!PIEGE]
> Deux produits consécutifs peuvent être très proches alors qu'il reste encore plusieurs facteurs dont les effets s'additionnent. C'est la borne sur **tout** le produit restant qui certifie la précision.

### Q26

**II.2.d) — Variation de $L(a)$ et limite en $a$.**

> [!INDICATION]
> Comparer d'abord les produits à rang fixé. Pour la limite en $a$, choisir dans (3) un rang où le produit se calcule indépendamment de $a$.

#### Solution

Soient $a_1\le a_2$. Pour tout $k\ge0$, on a $ba_1^k\le ba_2^k$. Le facteur de poursuite est donc plus grand au sens large pour $a_2$ : en effet, $a_2^{-k}\le a_1^{-k}$ et
$$\frac1{1+a_1^{-k}}\le\frac1{1+a_2^{-k}}.$$
En multipliant les comparaisons, on obtient $q_n(a_1)\le q_n(a_2)$. Le passage à la limite à $a_1,a_2$ fixés conserve l'inégalité : **$L(a_1)\le L(a_2)$**.

Pour déterminer la limite lorsque $a$ grandit, aucun échange de deux limites n'est nécessaire. Au rang $1$, $q_1(a)=1/2$ pour tout $a$. La borne (3) donne alors
$$0<\frac12-L(a)\le\frac1{a-1}.$$
Le membre de droite tend vers zéro, donc
$$\boxed{\lim_{a\to\infty}L(a)=\frac12.}$$

Cette valeur s'interprète dès le premier tirage. Une noire sort d'emblée avec probabilité $1/2$, quel que soit $a$. L'écart $1/2-L(a)$ est exactement la probabilité de tirer d'abord une blanche, puis de finir malgré tout par tirer une noire ; cet écart tend vers zéro.

## Bilan

Trois méthodes se dégagent du problème :

1. **Conditionner sur la poursuite.** Après $n$ blanches, la composition de l'urne n'est plus aléatoire. La probabilité de poursuivre s'écrit donc en produit ; une différence de deux produits successifs donne la probabilité d'arrêt à un rang précis.
2. **Sommer les queues pour étudier une attente.** La quantité décisive n'est pas seulement la limite de $r_n$, mais la nature de $\sum r_n$. Le cas $a=b$ fournit un exemple explicite d'arrêt presque sûr sans espérance finie.
3. **Transformer un produit et contrôler son reste.** Le logarithme décide si la limite du produit est nulle ; dans le cas géométrique, une estimation du produit des facteurs restants fournit en outre un critère d'arrêt numérique garanti.
