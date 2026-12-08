# HEC Option scientifique — Mathématiques II 2000 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Le premier élément d’un tableau sert de **pivot**. On le compare à tous les autres, puis on recommence sur les éléments plus petits et sur les éléments plus grands. Même un tableau déjà trié doit subir les comparaisons prévues par cette procédure. La question de l’épreuve est donc : **comment l’ordre d’entrée détermine-t-il le coût, et que devient ce coût en moyenne ?**

- **Partie I, Q1 à Q10.** Une récurrence fait intervenir tous les termes antérieurs. La différence de deux relations consécutives la ramène à une somme que l’on sait évaluer.
- **Partie II, Q11 à Q21.** On conditionne par un rang uniforme. Il faut distinguer deux opérations : prendre une moyenne sur les rangs pour calculer l’espérance, et prendre un minimum sur les rangs pour étudier le meilleur cas.
- **Partie III, Q22 à Q32.** Un dénombrement explique pourquoi les appels récursifs ont bien les lois supposées dans la partie II. La trace en Pascal permet de vérifier ce qui est compté et ce qui ne l’est pas.

**Travail en quatre heures, sans calculatrice.** Une répartition possible est de consacrer 45 minutes à la partie I, 90 à la partie II, 85 à la partie III et 20 à la relecture. Les petites lois de Q12 à Q14 et la trace de Q27 peuvent se chercher même si la récurrence numérique a résisté. Les deux raisonnements à soigner sont la récurrence forte en Q21 et l’indépendance conditionnelle en Q29. Chaque solution indique entre caractères gras le repère de la question sur le sujet.

## Partie I — Étude d’une suite réelle

La donnée est $u_1$, quelconque ; la relation $u_n=n-1+\frac2n\sum_{i=1}^{n-1}u_i$ ne s’applique qu’à partir de $n=2$. Garder cette restriction jusqu’à la fin évite de perdre la constante qui dépend de $u_1$.

### Q1
> [!INDICATION]
> Écrire les termes qui figurent effectivement dans la somme pour $n=2$, puis pour $n=3$.

#### Solution

**I.1.a)** Pour $n=2$, la somme n’a qu’un terme et son coefficient est $2/2$. Ainsi $u_2=1+u_1$. Pour $n=3$, il faut réutiliser cette valeur :
$$\begin{aligned}
u_3&=2+\frac23(u_1+u_2)\\
&=2+\frac23(2u_1+1).
\end{aligned}$$
Les deux résultats sont
$$\boxed{(u_2,u_3)=\left(1+u_1,\frac{8+4u_1}{3}\right).}$$

### Q2
> [!INDICATION]
> Deux sommes partielles consécutives ne diffèrent que d’un terme. Avant de soustraire, rendre identiques leurs coefficients.

#### Solution

**I.1.b)** Multiplier par $n$ au rang $n$ fait disparaître le dénominateur ; au rang précédent, il faut donc multiplier par $n-1$ :
$$\begin{aligned}
nu_n&=n(n-1)+2\sum_{i=1}^{n-1}u_i,\\
(n-1)u_{n-1}&=(n-1)(n-2)+2\sum_{i=1}^{n-2}u_i.
\end{aligned}$$
La deuxième ligne n’est disponible que si $n-1\ge 2$. Dans la différence, les termes polynomiaux donnent $2(n-1)$ et les sommes donnent $2u_{n-1}$. En regroupant tous les termes en $u_{n-1}$ à gauche :
$$\boxed{nu_n-(n+1)u_{n-1}=2n-2\qquad(n\ge 3).}$$

> [!METHODE]
> Pour éliminer une somme partielle d’une récurrence, égaliser ses coefficients à deux rangs consécutifs, soustraire, puis noter le premier rang auquel les deux relations étaient valides.

### Q3
> [!INDICATION]
> Écrire séparément $v_n$ et $v_{n-1}$ avec leurs dénominateurs. Par quoi diviser la relation de Q2 ?

#### Solution

**I.2.a)** On a $v_n=u_n/(n+1)$, tandis que $v_{n-1}=u_{n-1}/n$. Il faut donc le dénominateur commun $n(n+1)$ :
$$v_n-v_{n-1}=\frac{nu_n-(n+1)u_{n-1}}{n(n+1)}.$$
Le numérateur est connu, d’où
$$\boxed{v_n-v_{n-1}=\frac{2(n-1)}{n(n+1)}\qquad(n\ge 3).}$$

### Q4
> [!INDICATION]
> Réduire au même dénominateur la somme des deux fractions recherchées. Comparer le terme constant et le coefficient de $x$.

#### Solution

**I.2.b)** Pour $x\notin\{-1,0\}$, on a
$$\frac{\alpha}{x}+\frac{\beta}{x+1}=\frac{(\alpha+\beta)x+\alpha}{x(x+1)}.$$
Le terme constant du numérateur doit être $-2$, donc $\alpha=-2$. Le coefficient de $x$ doit être $2$, donc $\alpha+\beta=2$. On trouve
$$\boxed{(\alpha,\beta)=(-2,4).}$$

### Q5
> [!INDICATION]
> Pour passer des différences aux termes, sommer les différences à partir de leur premier rang de validité.

> [!INDICATION]
> Dans la décomposition de Q4, isoler un multiple de $1/(k+1)-1/k$. Celui-ci ne laissera que deux termes de bord.

#### Solution

**I.2.c)** Le terme de départ est $v_2=(1+u_1)/3$. La décomposition précédente donne
$$\begin{aligned}
v_k-v_{k-1}
&=-\frac2k+\frac4{k+1}\\
&=\frac2k+4\left(\frac1{k+1}-\frac1k\right).
\end{aligned}$$
Dans la somme de $k=3$ à $n$, le membre de gauche donne $v_n-v_2$. À droite, la parenthèse donne $1/(n+1)-1/3$. Ainsi
$$v_n=\frac{1+u_1}{3}+2\sum_{k=3}^n\frac1k+\frac4{n+1}-\frac43.$$
Pour démarrer la somme à $k=2$, il faut ajouter $2/2$ à la somme déjà multipliée par $2$, et le retrancher à l’extérieur. Finalement,
$$\boxed{v_n=2\sum_{k=2}^n\frac1k+\frac{u_1}{3}-2+\frac4{n+1}\qquad(n\ge 2).}$$
Pour $n=2$, le membre de droite redonne bien $(1+u_1)/3$.

> [!PIEGE]
> Sommer dès $k=2$ la relation des différences reviendrait à utiliser la récurrence initiale au rang 1. La valeur de $u_1$ est libre : rien ne justifie cette étape.

### Q6
> [!INDICATION]
> Identifier la somme qui vient d’être calculée et revenir de la suite normalisée à la suite initiale.

#### Solution

**I.3.a)** Le sujet note $h_n=\sum_{k=2}^n1/k$. Le membre de droite de Q5 est la valeur de $v_n$, non celle de $u_n$. En multipliant toute l’expression par $n+1$, le dernier terme devient simplement $4$ :
$$\boxed{u_n=(n+1)\left(2h_n+\frac{u_1}{3}-2\right)+4.}$$
En particulier, cette expression sépare la contribution harmonique et les termes qui sont au plus de l’ordre de $n$.

### Q7
> [!INDICATION]
> Écrire le logarithme du quotient qui définit $z_k$ comme une différence de deux logarithmes.

#### Solution

**I.3.b)** On a
$$z_k=\frac1k-\bigl(\ln k-\ln(k-1)\bigr).$$
Dans la somme de $2$ à $n$, les termes logarithmiques intermédiaires se compensent : la somme des différences vaut $\ln n-\ln 1=\ln n$. La somme des premiers termes vaut précisément $h_n$. En réorganisant :
$$\boxed{h_n=\ln n+\sum_{k=2}^n z_k.}$$

### Q8
> [!INDICATION]
> Interpréter $\ln n-\ln(n-1)$ comme l’aire sous $t\mapsto 1/t$ sur un intervalle de longueur 1. Comparer cette aire aux rectangles aux deux bornes.

#### Solution

**I.3.c)** Comme $t\mapsto1/t$ est décroissante,
$$\frac1n\le \int_{n-1}^n\frac{dt}{t}\le\frac1{n-1}.$$
Le terme $z_n$ est donc négatif et sa valeur absolue vérifie
$$0\le |z_n|\le \frac1{n-1}-\frac1n.$$
La somme des majorants, du rang $2$ au rang $N$, vaut $1-1/N$. Elle est bornée indépendamment de $N$. Par comparaison de séries à termes positifs, **$\sum_{n\ge 2}z_n$ converge absolument**.

> [!METHODE]
> Autre lecture : $z_n=1/n+\ln(1-1/n)$. Le développement limité du logarithme donne $z_n\sim-1/(2n^2)$. C’est une seconde preuve, mais la comparaison intégrale évite tout développement.

### Q9
> [!INDICATION]
> Savoir qu’une différence a une limite finie suffit pour trouver un équivalent lorsque le terme de référence tend vers l’infini.

#### Solution

**I.3.d)** Notons $L$ la somme de la série de Q8. Alors Q7 donne $h_n=\ln n+L+o(1)$. Comme $\ln n\to+\infty$, la division par $\ln n$ fait tendre le quotient vers $1$. Ainsi
$$\boxed{h_n\sim\ln n.}$$
Il n’est pas nécessaire de connaître la valeur de $L$.

### Q10
> [!INDICATION]
> Dans la formule exacte de Q6, comparer l’ordre de grandeur du terme contenant $h_n$ à celui des termes dépendant de la condition initiale.

#### Solution

**I.3.e)** La partie $2(n+1)h_n$ est équivalente à $2n\ln n$. Le reste, $(n+1)(u_1/3-2)+4$, est de l’ordre de $n$ au plus. Son quotient par $n\ln n$ tend vers zéro. Par conséquent,
$$\boxed{u_n\sim 2n\ln n.}$$
La condition initiale modifie la formule exacte, mais pas cet équivalent.

## Partie II — Étude d’une suite de variables aléatoires

Pour déterminer la loi de $X_n$, on connaît celle du coût **sachant le rang $I_n$**. La sous-partie A rappelle comment supprimer ce conditionnement pour calculer une espérance. La sous-partie B exploite aussi ce conditionnement pour borner les valeurs possibles, sans avoir à calculer la loi complète à chaque rang.

### Q11
> [!INDICATION]
> Dans la moyenne pondérée des espérances conditionnelles, remplacer chaque probabilité conditionnelle par son quotient de probabilités.

> [!INDICATION]
> Une fois les sommes interverties, fixer une valeur $z_i$ et utiliser la partition de l’univers par les $A_j$.

#### Solution

**II.A.** Pour $P(A_j)>0$, la définition de l’espérance sous la probabilité conditionnelle donne
$$P(A_j)E(Z\mid A_j)=\sum_{i=1}^p z_iP(\{Z=z_i\}\cap A_j).$$
Sommons sur $j$. Les sommes sont finies, donc on peut d’abord sommer les probabilités sur $j$ pour chaque $i$. Les événements $\{Z=z_i\}\cap A_j$ partitionnent $\{Z=z_i\}$. On obtient
$$\begin{aligned}
\sum_{j=1}^qP(A_j)E(Z\mid A_j)
&=\sum_{i=1}^p z_i P(Z=z_i)\\
&=E(Z).
\end{aligned}$$
**L’espérance totale est donc une moyenne des espérances conditionnelles pondérée par les probabilités des cas.**

### Q12
> [!INDICATION]
> Pour $n=2$, existe-t-il un rang qui ne soit pas un rang extrême ?

#### Solution

**II.B.1.a)** $I_2$ prend les valeurs $1$ et $2$. Dans chacun de ces cas, $X_2$ a conditionnellement la même loi que $1+X_1$. Or $X_1$ est la constante zéro. La probabilité de $X_2=1$ vaut donc $1$ dans chacun des deux cas, puis aussi sans condition :
$$\boxed{X_2=1\text{ presque sûrement}.}$$

### Q13
> [!INDICATION]
> Dresser la liste des trois rangs possibles. Grouper ceux qui produisent la même loi conditionnelle, en gardant leur poids total.

#### Solution

**II.B.1.b)** Le coût de départ vaut $3-1=2$.

- Au rang $2$, on ajoute deux variables de loi $X_1$ ; la somme ajoutée est nulle.
- Au rang $1$ ou $3$, on ajoute une variable de loi $X_2$ ; la somme ajoutée vaut $1$ presque sûrement.

Un seul des trois rangs donne la valeur $2$, les deux autres donnent la valeur $3$. On a donc
$$P(X_3=2)=\frac13,\qquad P(X_3=3)=\frac23.$$
En pondérant chaque valeur par sa probabilité :
$$\boxed{U_3=\frac{2+2\cdot3}{3}=\frac83.}$$

### Q14
> [!INDICATION]
> Un rang intérieur laisse cette fois deux problèmes de tailles différentes. À un rang extrême, en revanche, le coût ajouté n’est plus constant.

#### Solution

**II.B.2)** Le coût de départ est $3$. Les quatre rangs se répartissent ainsi :

| Rangs de $I_4$ | Poids total | Loi conditionnelle du coût |
|---|---:|---|
| $1$ ou $4$ | $1/2$ | $3+X_3$ en loi |
| $2$ ou $3$ | $1/2$ | $3+0+1=4$ presque sûrement |

La première ligne produit $5$ avec probabilité conditionnelle $1/3$, et $6$ avec probabilité conditionnelle $2/3$. Il faut multiplier ces probabilités par le poids de la ligne pour obtenir les probabilités sans condition :

| $k$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|
| $P(X_4=k)$ | $1/2$ | $1/6$ | $1/3$ |

La somme de ces trois probabilités vaut bien $1$. La moyenne vaut
$$\boxed{U_4=\frac{12+5+12}{6}=\frac{29}{6}.}$$

> [!PIEGE]
> Les valeurs possibles de $X_4$ ne sont pas équiprobables. L’uniformité concerne $I_4$, pas le coût final.

### Q15
> [!INDICATION]
> Une récurrence sur la seule propriété au rang $n-1$ ne contrôle pas directement les rangs intérieurs. Supposer la propriété acquise à toutes les tailles strictement inférieures à $n$.

> [!INDICATION]
> Si les deux sous-problèmes ont pour tailles $p$ et $q$, développer la différence entre $(p+q)(p+q-1)/2$ et la somme des deux expressions correspondantes.

#### Solution

**II.B.3)** Notons $M_r=r(r-1)/2$. Nous montrons que $X_n$ est presque sûrement un entier entre $0$ et $M_n$. La propriété est vraie à la taille $1$ car $M_1=0$.

Supposons-la démontrée aux tailles $1,\ldots,n-1$. Sous une condition de rang extrême, $X_n$ a la loi de $n-1+X_{n-1}$. Cette variable est presque sûrement entière et non négative. Sa borne supérieure est
$$n-1+M_{n-1}=M_n.$$

Sous la condition $I_n=i$ pour un rang intérieur, les deux tailles sont $p=i-1$ et $q=n-i$. L’hypothèse de récurrence s’applique à chacune. La somme des coûts est entière et le coût total est au plus $n-1+M_p+M_q$. Or
$$M_{p+q}-M_p-M_q=pq.$$
Puisque $p+q=n-1$, le majorant est $M_n-pq$, qui ne dépasse pas $M_n$. On a ainsi une probabilité conditionnelle égale à $1$ pour la propriété, quel que soit le rang. La formule des probabilités totales achève la récurrence :
$$\boxed{X_n\in\{0,1,\ldots,M_n\}\text{ presque sûrement}.}$$

> [!METHODE]
> Une borne presque sûre reste vraie après mélange de lois si elle est vraie dans chacun des cas conditionnels. Il n’est pas nécessaire de prouver que toutes les valeurs entre les bornes sont accessibles.

### Q16
> [!INDICATION]
> Calculer d’abord l’espérance pour un rang fixé. Une convention sur le coût d’un problème de taille zéro permet d’inclure les rangs extrêmes dans la même formule.

> [!INDICATION]
> Quand $i$ va de $1$ à $n$, comparer la liste des indices $i-1$ avec celle des indices $n-i$.

#### Solution

**II.B.4.a)** L’existence de $U_n=E(X_n)$ est assurée par Q15. Posons $U_0=0$ pour représenter une contribution absente. Pour $I_n=i$, la partie imposée vaut $n-1$ et les espérances des parties ajoutées sont $U_{i-1}$ et $U_{n-i}$. La linéarité de l’espérance donne
$$E(X_n\mid I_n=i)=n-1+U_{i-1}+U_{n-i}.$$
Cette formule se réduit bien à $n-1+U_{n-1}$ à chacun des deux rangs extrêmes.

Appliquons Q11 avec $A_i=\{I_n=i\}$, de probabilité $1/n$. Dans la somme des espérances, chaque indice de $0$ à $n-1$ intervient une fois par la gauche et une fois par la droite. Il reste
$$\boxed{U_n=n-1+\frac2n\sum_{j=1}^{n-1}U_j\qquad(n\ge 2).}$$

> [!PIEGE]
> L’indépendance des deux coûts conditionnels est une hypothèse plus forte que nécessaire ici. La linéarité suffit pour sommer leurs espérances ; il n’en serait pas de même pour multiplier leurs probabilités.

### Q17
> [!INDICATION]
> Identifier à la fois la récurrence et la condition initiale de la partie I. Pour simplifier la réponse, distinguer la somme harmonique qui commence à $1$ de celle qui commence à $2$.

#### Solution

**II.B.4.b)** $U_1=0$, puisque $X_1=0$. La formule exacte de Q6 s’applique donc sans le terme en $u_1$. En notant $H_n=\sum_{k=1}^n1/k$, on obtient pour $n\ge 2$
$$\begin{aligned}
U_n&=(n+1)\bigl(2(H_n-1)-2\bigr)+4\\
&=2(n+1)H_n-4n.
\end{aligned}$$
Cette expression donne aussi $0$ pour $n=1$. Par Q10, les conclusions sont
$$\boxed{U_n=2(n+1)H_n-4n,}$$
$$\boxed{U_n\sim 2n\ln n.}$$
Contrôle à la taille $3$ : $H_3=11/6$ et la formule redonne $8/3$, la moyenne de Q13.

### Q18
> [!INDICATION]
> Pour qu’une somme de termes non négatifs soit nulle, que doit-il se passer pour chacun des termes de coefficient strictement positif ?

> [!INDICATION]
> Pour minorer le premier coût possible, regarder le plus petit coût possible dans chaque cas, puis comparer ces cas entre eux.

#### Solution

**II.B.5.a)** À la différence de Q16, c’est la probabilité d’une **valeur particulière** que l’on conditionne. Les deux rangs extrêmes ont la même loi conditionnelle, d’où
$$P(X_n=k)=\frac2nP(n-1+X_{n-1}=k)+\sum_{i=2}^{n-1}\frac1nP(n-1+Z_{n,i}+T_{n,i}=k).$$
Tous les poids sont strictement positifs. Si une des probabilités à droite est non nulle, elle donne une contribution strictement positive à gauche. Réciproquement, si elles sont toutes nulles, leur somme est nulle. Cela démontre l’équivalence.

Le support des valeurs de probabilité non nulle est fini d’après Q15 ; il possède donc un minimum $a_n$. Le rang extrême ne permet pas de descendre en dessous de $n-1+a_{n-1}$. Le rang intérieur $i$ ne permet pas de descendre en dessous de $n-1+a_{i-1}+a_{n-i}$. En posant $a_0=0$, ces énoncés se résument en
$$\boxed{a_n\ge n-1+\min_{1\le i\le n}(a_{i-1}+a_{n-i}).}$$

**Complément.** Ici, chaque candidat est effectivement réalisable dans le cas correspondant. Pour un rang intérieur, la probabilité de réaliser les deux minimums à la fois est le produit de deux probabilités non nulles, par indépendance. Le rang lui-même a une probabilité $1/n$. On pourrait donc écrire une égalité ; la suite du sujet n’utilise que la minoration.

### Q19
> [!INDICATION]
> Dériver en revenant au logarithme népérien. Pour l’inégalité à deux termes, repérer le milieu des deux arguments.

#### Solution

**II.B.5.b.i)** Pour $x>0$,
$$\begin{aligned}
g(x)&=x\log_2 x-2x+2,\\
g'(x)&=\log_2 x+\frac1{\ln 2}-2,\\
g''(x)&=\frac1{x\ln 2}.
\end{aligned}$$
La dérivée seconde est strictement positive. La convexité dit que la valeur en un milieu ne dépasse pas la moyenne des valeurs aux extrémités. Les extrémités $i$ et $n+1-i$ ont un milieu indépendant de $i$, d’où
$$\boxed{g(i)+g(n+1-i)\ge 2g\left(\frac{n+1}{2}\right).}$$
La stricte convexité montre qu’il y a égalité lorsque les deux arguments sont égaux, et seulement dans ce cas.

### Q20
> [!INDICATION]
> Comparer l’accroissement de $g$ sur $[n,n+1]$ à sa dérivée en utilisant le théorème des accroissements finis. Le signe de $1/\ln 2-2$ intervient.

> [!INDICATION]
> Pour la comparaison avec $n-1$, passer à des puissances de $2$. Ne pas remplacer les vérifications aux petits rangs par un argument asymptotique.

#### Solution

**II.B.5.b.ii)** On a $\ln 2>1/2$ en intégrant $1/t$ sur $[1,2]$, donc $1/\ln 2-2<0$. Il existe $\xi\in(n,n+1)$ tel que
$$g(n+1)-g(n)=g'(\xi)=\log_2\xi+\frac1{\ln 2}-2.$$
Cette quantité est strictement inférieure à $\log_2(n+1)$, ce qui prouve la première inégalité.

Pour $n\ge 3$, montrons $n+1\le 2^{n-1}$. Au rang $3$, les deux membres valent $4$. Si la propriété est vraie au rang $n$, alors $2^n\ge 2(n+1)\ge n+2$, ce qui traite le rang suivant. La croissance de $\log_2$ donne alors $\log_2(n+1)\le n-1$.

Il reste deux calculs :

- $n=1$ : $g(1)=g(2)=0$, donc l’accroissement est égal à $n-1$.
- $n=2$ : $g(3)-g(2)=\log_2(27)-4<1$, car $27<2^5$.

En conclusion,
$$\boxed{g(n+1)-g(n)\le n-1\qquad(n\ge 1).}$$
L’inégalité est stricte à partir de $n=2$, pas au rang $1$.

### Q21
> [!INDICATION]
> Dans la minoration de Q18, il faut contrôler **chaque** candidat au minimum. Séparer les rangs extrêmes des rangs intérieurs.

> [!INDICATION]
> Pour les rangs intérieurs, appliquer la convexité après l’hypothèse de récurrence. Développer ensuite le logarithme de $(n+1)/2$.

#### Solution

**II.B.6)** La propriété à démontrer est $a_n\ge g(n+1)$. On dispose de $a_1=0=g(2)$ et de $a_2=1>g(3)$ par les petits cas de Q20. Prenons $n\ge 3$ et supposons la propriété vraie à toutes les tailles de $1$ à $n-1$.

**Rang extrême.** On dispose de $a_{n-1}\ge g(n)$. La deuxième inégalité de Q20 a précisément pour effet de donner
$$n-1+a_{n-1}\ge n-1+g(n)\ge g(n+1).$$

**Rang intérieur.** Les deux tailles sont $i-1$ et $n-i$, donc les arguments de $g$ après récurrence sont $i$ et $n+1-i$. Par Q19,
$$a_{i-1}+a_{n-i}\ge 2g\left(\frac{n+1}{2}\right).$$
Pour calculer le coût après ajout des $n-1$ comparaisons, posons $s=n+1$. L’identité qui explique le choix de $g$ est
$$\begin{aligned}
2g(s/2)&=s(\log_2 s-1)-2s+4\\
&=g(s)-(s-2).
\end{aligned}$$
Comme $s-2=n-1$, on obtient de nouveau la borne $g(n+1)$. Tous les candidats vérifient cette borne, donc leur minimum aussi. Par Q18 et récurrence forte,
$$\boxed{a_n\ge g(n+1)=(n+1)\log_2(n+1)-2n.}$$

> [!METHODE]
> Pour minorer le meilleur cas, une partition équilibrée ne suffit pas comme exemple : cela montrerait seulement qu’un certain coût est réalisable. La convexité sert ici à contrôler toutes les partitions. L’exemple réalisant l’égalité viendra en Q32.

## Partie III — Étude d’un algorithme de tri

On passe du modèle à l’algorithme. La propriété importante de `Placer` n’est pas seulement de séparer les petites et les grandes valeurs : **elle conserve l’ordre d’apparition à l’intérieur de chaque groupe**. Le dénombrement de la sous-partie A s’applique ainsi aux listes que recevront les appels récursifs.

### Q22
> [!INDICATION]
> Fixer la première valeur d’une permutation, puis compter les façons de remplir les places restantes.

#### Solution

**III.A.1)** Il y a $n!$ permutations équiprobables de $E$. Si la première image est imposée égale à $e_i$, les autres images forment une liste quelconque des $n-1$ éléments restants. Cela donne $(n-1)!$ possibilités, indépendamment de $i$. Par conséquent
$$\boxed{P(T_1=e_i)=\frac{(n-1)!}{n!}=\frac1n.}$$
Il s’agit d’une **loi uniforme sur les valeurs de $E$**, même si les réels $e_i$ ne sont pas régulièrement espacés.

### Q23
> [!INDICATION]
> Une fois les positions choisies, reste-t-il plusieurs façons de les lister en ordre strictement croissant ?

#### Solution

**III.A.2.a)** On choisit $k$ positions parmi les $n-1$ positions $2,\ldots,n$. Une partie de taille $k$ donne une et une seule liste croissante, et toute liste demandée est obtenue ainsi. Il y en a donc
$$\boxed{\binom{n-1}{k}.}$$
Le facteur $k!$ n’intervient pas : il compterait des ordres que la condition de croissance interdit.

### Q24
> [!INDICATION]
> Pour compter l’événement conjoint, fixer la première valeur, puis les positions des éléments plus petits. Qu’est-ce qui reste libre ?

#### Solution

**III.A.2.b)** On demande simultanément que le pivot soit $e_{k+1}$ et que la sous-liste des éléments plus petits soit $(\alpha_1,\ldots,\alpha_k)$ dans cet ordre.

Pour des positions petites $i_1<\cdots<i_k$ fixées, il faut placer $\alpha_j$ en position $i_j$. La première case étant déjà occupée par le pivot, il reste $n-1-k$ cases pour les $n-1-k$ grandes valeurs ; elles peuvent être remplies de $(n-1-k)!$ façons. Les différents choix des positions petites sont incompatibles, donc leurs effectifs s’additionnent. En divisant par l’effectif total :
$$\begin{aligned}
P\left(\{T_1=e_{k+1}\}\cap\bigcap_{j=1}^k\{T'_j=\alpha_j\}\right)
&=\frac{\binom{n-1}{k}(n-1-k)!}{n!}\\
&=\frac1{n\,k!}.
\end{aligned}$$
Pour $k=n-1$, il ne reste aucune grande valeur : la formule est encore correcte avec $0!=1$.

### Q25
> [!INDICATION]
> Le dénombrement précédent porte sur un événement conjoint. Identifier la probabilité par laquelle diviser pour obtenir la loi demandée.

#### Solution

**III.A.2.c)** Sachant $T_1=e_{k+1}$, il y a exactement $k$ valeurs plus petites. Les variables $T'_1,\ldots,T'_k$ décrivent donc leur ordre sans avoir recours à la valeur de remplissage prévue par l’énoncé. La probabilité de la condition est $1/n$, d’où
$$\boxed{P\left(\bigcap_{j=1}^k\{T'_j=\alpha_j\}\,\middle|\,T_1=e_{k+1}\right)=\frac{1/(n\,k!)}{1/n}=\frac1{k!}.}$$
Chacun des $k!$ ordres possibles est aussi probable que les autres.

> [!PIEGE]
> Un ordre uniforme n’est pas une suite de tirages indépendants : la même valeur ne peut apparaître deux fois. En Q29, l’indépendance à établir concernera les **deux ordres**, celui du groupe de gauche et celui du groupe de droite.

### Q26
> [!INDICATION]
> Lire le premier test de `Tri` avant de chercher la valeur du pivot.

#### Solution

**III.B.1.a)** Pour `Tri(T,i,i)`, `fin` et `deb` sont égaux. Le test strict `fin > deb` échoue, donc le bloc qui contient `Placer` et les appels récursifs est ignoré. **L’instruction retourne sans changer `T` et sans comparaison d’éléments.** Cela ne demande même pas de lire la valeur de `T[i]`.

### Q27
> [!INDICATION]
> À chaque `Placer`, recopier dans leur ordre les valeurs inférieures au pivot, écrire le pivot, puis recopier dans leur ordre les valeurs supérieures. Ne changer que le segment courant.

> [!INDICATION]
> Suivre d’abord l’appel de gauche jusqu’à son retour. Un appel sur un singleton est exécuté même s’il n’a aucun effet.

#### Solution

**III.B.1.b)** Le premier pivot est $2$. Seul $1$ passe à sa gauche. Les valeurs à sa droite ne sont pas triées par `Placer` : elles restent dans l’ordre $9,6,5$. Le pivot $2$ occupe alors la case $2$, ce qui déclenche les appels sur $[1,1]$ puis $[3,5]$. Dans ce dernier segment, le pivot est $9$, non $6$.

Voici la trace. `T` est transmis par référence et la colonne `pl` désigne la variable de l’appel courant de `Tri`.

| Étape | Instruction appelée | `pl` à cette étape | `T` à l’entrée de `Tri` ou à la sortie de `Placer` |
|---:|---|---|---|
| 1 | `Tri(T,1,5)` | pas d’affectation | `[2,9,6,1,5]` |
| 2 | `Placer(T,1,5,pl)` | `2` | `[1,2,9,6,5]` |
| 3 | `Tri(T,1,1)` | pas d’affectation | `[1,2,9,6,5]` |
| 4 | `Tri(T,3,5)` | pas d’affectation à l’entrée | `[1,2,9,6,5]` |
| 5 | `Placer(T,3,5,pl)` | `5` | `[1,2,6,5,9]` |
| 6 | `Tri(T,3,4)` | pas d’affectation à l’entrée | `[1,2,6,5,9]` |
| 7 | `Placer(T,3,4,pl)` | `4` | `[1,2,5,6,9]` |
| 8 | `Tri(T,3,3)` | pas d’affectation | `[1,2,5,6,9]` |

Les appels se terminent ensuite sans changement. **Le résultat est `[1,2,5,6,9]`.** Contrôle : les trois placements ont travaillé sur des segments de longueurs $5$, $3$ et $2$, soit $4+2+1=7$ comparaisons d’éléments.

> [!PIEGE]
> `pl` contient un indice dans le tableau entier. Lorsque le pivot $9$ arrive au bout du segment $[3,5]$, `pl` vaut $5$ et non $3$, sa position relative dans le segment.

### Q28
> [!INDICATION]
> Distinguer deux affirmations : les appels finissent, et leur retour donne un segment trié. Chercher une même grandeur entière sur laquelle raisonner pour les deux preuves.

#### Solution

**III.B.1.c)** La grandeur utile est la **longueur du segment**. Un segment de longueur un ne fait rien ; plus généralement le code ne lance aucun placement si `fin <= deb`. Sur un segment plus long, `Placer` positionne définitivement le pivot dans ce segment. Les appels qui suivent excluent sa case : chacun porte sur un segment strictement plus court. Les longueurs ne peuvent décroître indéfiniment. Comme il y a au plus deux appels fils à chaque étape, **la procédure termine**.

Pour la correction du tri, procédons par récurrence sur la longueur. Le singleton est déjà trié. Sur un segment plus long, tous les éléments à gauche du pivot sont plus petits que lui, et tous ceux de droite plus grands. Par hypothèse de récurrence, les appels sur ces deux blocs les trient. Ils ne déplacent rien en dehors de leurs blocs, donc ne peuvent pas défaire la séparation obtenue. La liste « bloc gauche trié, pivot, bloc droit trié » est croissante. **Le segment demandé est trié et les cases extérieures sont conservées.**

### Q29
> [!INDICATION]
> Conditionner par le rang du premier élément. Pour deux ordres imposés, un à gauche et un à droite, combien de listes initiales réalisent simultanément ces deux ordres ?

> [!INDICATION]
> Comparer la probabilité obtenue au produit des probabilités uniformes sur les deux groupes. Expliquer ensuite pourquoi le coût d’un appel ne dépend que de l’ordre relatif de ses éléments.

#### Solution

**III.B.2.a)** Il suffit de coder chaque $e_j$ par le rang entier $j$ : toutes les comparaisons ont les mêmes résultats avant et après ce codage. Notons $I_n$ le rang du premier élément. Q22 montre que sa loi est uniforme sur $\{1,\ldots,n\}$.

Fixons $I_n=i$. Le groupe de gauche doit contenir les $p=i-1$ petites valeurs ; le groupe de droite contient les $q=n-i$ grandes valeurs. Il y a $(n-1)!$ ordres équiprobables pour la liste qui suit le pivot. Si l’on prescrit un ordre de chaque groupe, le seul choix qui subsiste est celui des $p$ positions du premier groupe parmi les $n-1$ positions. La probabilité conditionnelle de ce **couple** d’ordres vaut donc
$$\frac{\binom{n-1}{p}}{(n-1)!}=\frac1{p!}\,\frac1{q!}.$$
En sommant sur les $q!$ ordres de droite, on trouve $1/p!$ pour l’ordre de gauche ; de même, la probabilité de l’ordre de droite est $1/q!$. La formule conjointe est bien le produit des marginales. Elle démontre l’indépendance **sachant le rang du pivot**, et pas seulement l’uniformité des deux listes.

`Placer` conserve ces ordres. Comme le coût d’un tri est une fonction de l’ordre relatif de la liste triée, les deux coûts sont conditionnellement indépendants et ont les lois des coûts sur des listes uniformes des tailles correspondantes. On retrouve toutes les hypothèses de II.B :

- si $n=1$, aucun placement, donc $X_1=0$ ;
- si $i=1$ ou $i=n$, après les $n-1$ comparaisons du premier placement, le seul bloc non vide a un coût de loi $X_{n-1}$ ;
- si $2\le i\le n-1$, on ajoute aux $n-1$ comparaisons deux coûts indépendants de lois celles de $X_{i-1}$ et $X_{n-i}$.

Si l’on veut réaliser les lois de toutes les tailles sur un espace commun, on peut coder les $r!$ permutations par $r!$ intervalles de même longueur dans $[0,1[$ muni de la loi uniforme, pour chaque taille $r$. Les couples indépendants d’ordres se codent de même par $p!q!$ intervalles. Aucune indépendance entre les $X_n$ de tailles successives n’est exigée.

On peut maintenant appliquer Q17. Pour $H_n=\sum_{k=1}^n1/k$, on retrouve la formule exacte $E(X_n)=2(n+1)H_n-4n$, et en particulier
$$\boxed{E(X_n)\sim 2n\ln n.}$$

> [!METHODE]
> Pour prouver l’indépendance de deux ordres dans une permutation, fixer les deux ordres à la fois et compter les entrelacements. Démontrer séparément que chacun est uniforme ne suffit pas à prouver l’indépendance.

### Q30
> [!INDICATION]
> Pour que le coût reste grand, chercher un ordre où le pivot ne retire qu’un élément du problème qui reste à trier.

#### Solution

**III.B.2.b)** Le tableau **`[1,2,…,n]`** convient. Le pivot $1$ n’a aucun élément à sa gauche et la liste de droite est `[2,…,n]`, encore croissante. À l’étape suivante, le même phénomène se reproduit avec $2$, et ainsi de suite. Un segment de taille $r$ entraîne $r-1$ comparaisons dans `Placer`, donc le coût total est
$$\boxed{(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2.}$$
C’est bien le maximum d’après Q15. Le fait que les valeurs soient déjà en place n’économise pas les comparaisons imposées par `Placer`.

### Q31
> [!INDICATION]
> Sur sept valeurs, la première partition a un coût fixé. Chercher un premier pivot qui laisse deux petits problèmes de même taille, puis choisir le premier élément de chacun.

#### Solution

**III.B.2.c)** Plaçons $4$ en premier. Il reste deux groupes de trois valeurs, et l’on souhaite qu’en tête de chacun se trouve sa propre médiane. On peut donc choisir
$$\boxed{[4,2,1,3,6,5,7].}$$
La première partition coûte $6$ et transmet les listes `[2,1,3]` et `[6,5,7]`. Chacune coûte $2$ pour placer son pivot. Les quatre blocs obtenus sont des singletons, sans comparaison supplémentaire. Le total est **$6+2+2=10$**. Comme $g(8)=10$, cet exemple atteint la borne inférieure de Q21.

### Q32
> [!INDICATION]
> Reproduire la construction de Q31 à toutes les profondeurs. Si deux blocs fils ont chacun $s$ éléments, quelle doit être la taille du bloc père ?

> [!INDICATION]
> Écrire la récurrence du coût sur ces tailles, puis la comparer à l’identité de Q21 sur $g$ lorsque son argument est doublé.

#### Solution

**III.B.2.d)** Deux blocs de même taille $s$, séparés par un pivot, donnent une liste de taille $2s+1$. En partant de la taille $1$, on obtient $1,3,7,15,\ldots$, soit **$n_m=2^m-1$ pour $m\ge 1$**.

Il faut encore exhiber des ordres qui réalisent les partitions. Partons de $L_1=[1]$. Pour construire $L_m$, concaténons :

1. le pivot $2^{m-1}$ ;
2. la liste $L_{m-1}$ ;
3. la liste obtenue en ajoutant $2^{m-1}$ à chaque valeur de $L_{m-1}$.

Les valeurs de la deuxième liste sont toutes inférieures au pivot, celles de la troisième toutes supérieures. On utilise chaque entier de $1$ à $2^m-1$ une fois. Après le premier placement, chaque bloc a l’ordre relatif de $L_{m-1}$, ce qui assure que l’équilibre se poursuit récursivement.

Notons $C_m$ le coût. Le premier placement coûte $2^m-2$ et les deux appels coûtent $C_{m-1}$ chacun :
$$C_m=2^m-2+2C_{m-1},\qquad C_1=0.$$
Or $g(2)=0$, et l’identité $g(2x)=2g(x)+2x-2$, appliquée à $x=2^{m-1}$, donne exactement la même récurrence pour $g(2^m)$. Ainsi
$$\boxed{C_m=g(2^m)=2^m m-2^{m+1}+2=g(n_m+1).}$$

> [!METHODE]
> Choisir seulement la médiane pour le premier pivot ne garantit pas le meilleur coût. La construction impose aussi, à l’intérieur de chaque moitié, l’ordre qui rendra les partitions suivantes équilibrées.

## Bilan

Trois raisonnements résument l’épreuve :

1. **Résoudre une récurrence à somme.** Éliminer la somme entre deux rangs consécutifs et normaliser par $n+1$ fait apparaître les termes harmoniques. Le rang de départ de la sommation fixe la constante de la formule exacte.
2. **Passer du tri à un modèle aléatoire.** Le rang du pivot détermine les tailles. Le comptage des entrelacements détermine, lui, la loi conjointe des deux ordres. C’est ce second fait qui autorise l’usage de deux coûts conditionnellement indépendants.
3. **Distinguer moyenne et extrêmes.** Sur une permutation uniforme, la moyenne est équivalente à $2n\ln n$. Des pivots toujours extrêmes produisent $n(n-1)/2$ comparaisons. À l’opposé, la convexité minore tout coût par $(n+1)\log_2(n+1)-2n$, borne atteinte sur les tailles $2^m-1$ grâce à des pivots médians à chaque niveau.

Pour revoir le sujet, deux vérifications courtes sont particulièrement utiles : retrouver $29/6$ à la fois par la loi de $X_4$ et par la formule harmonique ; expliquer pourquoi, en Q29, la probabilité d’un *couple* d’ordres se factorise.
