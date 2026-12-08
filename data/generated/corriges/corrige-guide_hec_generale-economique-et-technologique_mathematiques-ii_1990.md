# HEC Générale, économique et technologique — Mathématiques II 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

Une évaluation de $\varphi$ répond à une question de position : puisque $\varphi$ est strictement croissante et s'annule en $w$, un résultat négatif en $x$ signifie $x<w$, tandis qu'un résultat positif ou nul signifie $w\le x$. La continuité et les signes opposés en $a$ et $b$ garantissent l'existence du zéro ; la stricte croissance garantit son unicité.

**Quel est le bon critère pour comparer deux recherches de zéro ?** Le sujet en distingue deux. En partie III, on exige une longueur finale donnée et on compte les évaluations. En partie IV, on paie d'avance $N$ évaluations et on mesure la longueur obtenue. Pour calculer des moyennes, on modélise la position initiale de $w$ par une loi uniforme.

- **Partie I, Q1–Q12.** Une étude de fonction permet de comparer des coefficients de coût. Le point délicat est $x=1$, où l'expression du quotient n'est pas définie mais où la fonction est dérivable.
- **Partie II, Q13–Q15.** Une expérience de recherche dans des boîtes donne le coût d'une étape de la partie III. Ces questions sont abordables indépendamment de la partie I.
- **Partie III, Q16–Q22.** On combine un nombre déterministe d'étapes et un coût aléatoire par étape. La page 5/5, traitée en Q33–Q44, reprend ce calcul avec une précision $1/m$ et étudie l'effet des arrondis.
- **Partie IV, Q23–Q32.** Cette partie est indépendante. L'outil décisif est l'uniformité de $w$ **conditionnellement à l'intervalle déjà retenu**.

**Gestion des quatre heures.** Si la factorisation de I.3 retarde la progression, la recherche dans les boîtes et les calculs de longueurs permettent d'avancer. En revanche, il vaut la peine de rédiger soigneusement IV.3.a : c'est cette justification qui autorise la loi binomiale et le calcul des moments qui suivent.

## Partie I — Étude d'une fonction

Le but final est discret : comparer $c_2,c_3,\ldots$ Pour y parvenir, on étudie une fonction $f$ sur tous les réels positifs. Il suffira que sa dernière branche croissante commence avant $2$.

### Q1
> [!INDICATION]
> Distinguer les points où le quotient est directement défini du point où l'énoncé attribue une valeur à la fonction.

> [!INDICATION]
> Près de $1$, reconnaître dans $\ln x/(x-1)$ un taux d'accroissement.

#### Solution
**I.1.a.** Pour $x>0$ et $x\ne1$, le dénominateur $x\ln x$ n'est pas nul. Les opérations sur les fonctions continues donnent donc la continuité de $f$ en un tel point. Au voisinage de $1$, écrivons
$$f(x)=\frac{x+2}{x}\,\frac{x-1}{\ln x}.$$
Le second facteur tend vers $1$ puisque le logarithme est dérivable en $1$, de dérivée $1$. Le premier tend vers $3$. La limite vaut donc $3$, précisément la valeur choisie pour $f(1)$. **Il y a continuité en tout point du domaine.**

### Q2
> [!INDICATION]
> Étudier séparément la limite du numérateur et le côté par lequel le dénominateur tend vers zéro.

#### Solution
**I.1.b.** Lorsque $x\to0^+$, le numérateur $(x+2)(x-1)$ tend vers $-2$. Au dénominateur, la croissance comparée donne $x\ln x\to0$ ; ce produit est négatif pour $0<x<1$. On obtient donc
$$\boxed{\lim_{x\to0^+}f(x)=+\infty}$$
La courbe aura une asymptote verticale en $0$, même si elle n'a aucune singularité au point $1$.

### Q3
> [!INDICATION]
> Remplacer le polynôme du numérateur par son terme dominant, puis comparer les croissances de $x$ et de $\ln x$.

#### Solution
**I.1.c.** On a $(x+2)(x-1)=x^2+x-2\sim x^2$ à l'infini, donc
$$f(x)\sim\frac{x}{\ln x}.$$
Comme $\ln x/x\to0^+$, **$f(x)\to+\infty$**. Cet équivalent servira aussi à décrire la direction de la branche infinie.

### Q4
> [!INDICATION]
> La limite du quotient donne la continuité, pas la pente. Chercher le terme d'ordre un de $f(1+s)-f(1)$.

> [!INDICATION]
> Le facteur $s$ au numérateur se simplifie avec le premier terme du logarithme. Développer donc $\ln(1+s)$ jusqu'à l'ordre deux avant de simplifier.

#### Solution
**I.2.** Le développement $\ln(1+s)=s-s^2/2+o(s^2)$ donne
$$\begin{aligned}
(1+s)\frac{\ln(1+s)}{s}
&=(1+s)\bigl(1-s/2+o(s)\bigr)\\
&=1+s/2+o(s).
\end{aligned}$$
Pour obtenir $f(1+s)$, il reste à diviser $3+s$ par cette expression. Son inverse vaut $1-s/2+o(s)$, d'où
$$\begin{aligned}
f(1+s)&=(3+s)\bigl(1-s/2+o(s)\bigr)\\
&=3-s/2+o(s).
\end{aligned}$$
Le rapport $(f(1+s)-f(1))/s$ admet donc pour limite **$f'(1)=-1/2$**.

> [!PIEGE]
> Le seul équivalent $\ln(1+s)\sim s$ efface précisément l'information nécessaire au calcul de la pente.

### Q5
> [!INDICATION]
> Simplifier le numérateur par $x$ avant d'appliquer la règle de dérivation d'un quotient.

#### Solution
**I.3.a.** Pour $x\ne1$, posons $u(x)=x+1-2/x$, de sorte que $f=u/\ln$. On a $u'(x)=1+2/x^2$. La règle du quotient donne
$$\begin{aligned}
f'(x)&=\frac{(1+2/x^2)\ln x-(x+1-2/x)/x}{(\ln x)^2}\\
&=\frac{x^2+2}{x^2(\ln x)^2}
\left(\ln x-\frac{x^2+x-2}{x^2+2}\right).
\end{aligned}$$
Le premier facteur est positif. En définissant
$$g(x)=\ln x-\frac{x^2+x-2}{x^2+2},$$
on a donc **le même signe pour $f'(x)$ et $g(x)$ si $x\ne1$**. La fonction $g$, elle, est bien définie aussi en $1$.

### Q6
> [!INDICATION]
> Dans la dérivée de la fraction rationnelle de $g$, développer d'abord le numérateur seul. Mettre ensuite au même dénominateur avec $1/x$.

#### Solution
**I.3.b.** Pour la fraction soustraite au logarithme, le numérateur de la dérivée vaut
$$\begin{aligned}
(2x+1)(x^2+2)-2x(x^2+x-2)&=-x^2+8x+2.
\end{aligned}$$
Il vient alors
$$\begin{aligned}
g'(x)&=\frac{(x^2+2)^2-x(-x^2+8x+2)}{x(x^2+2)^2}\\
&=\frac{x^4+x^3-4x^2-2x+4}{x(x^2+2)^2}.
\end{aligned}$$
Ainsi **le signe de $g'$ est celui du polynôme $h(x)=x^4+x^3-4x^2-2x+4$**, puisque $x>0$.

### Q7
> [!INDICATION]
> Utiliser ensemble les deux racines fournies. Après division par les deux facteurs correspondants, reconnaître une différence de carrés.

#### Solution
**I.3.c.** On vérifie $h(1)=h(-2)=0$. Il est donc possible d'extraire le facteur $(x-1)(x+2)$. On vérifie par développement que
$$h(x)=(x^2+x-2)(x^2-2).$$
La décomposition en facteurs de degré un est
$$\boxed{h(x)=(x-1)(x+2)(x-\sqrt2)(x+\sqrt2)}$$

### Q8
> [!INDICATION]
> Écarter les racines du polynôme qui sont hors du domaine. Pour compléter les flèches du tableau, calculer aussi les limites de la fraction rationnelle dans $g$.

#### Solution
**I.4.a.** Les facteurs $x+2$ et $x+\sqrt2$ sont positifs sur le domaine. Avant $1$, les deux autres facteurs sont négatifs ; entre $1$ et $\sqrt2$, ils sont de signes contraires ; après $\sqrt2$, ils sont positifs.

La fraction $(x^2+x-2)/(x^2+2)$ a une limite finie aux deux extrémités : $-1$ en zéro et $1$ à l'infini. Les limites infinies de $g$ y sont donc celles du logarithme. En substituant aux points critiques :

| $x$ | $0^+$ | | $1$ | | $\sqrt2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| signe de $g'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| variations de $g$ | $-\infty$ | $\nearrow$ | $0$ | $\searrow$ | $\frac12\ln 2-\frac{\sqrt2}{4}$ | $\nearrow$ | $+\infty$ |

En particulier, **$g(\sqrt2)<0$** : la stricte décroissance depuis $g(1)=0$ suffit à l'établir, sans évaluation numérique.

### Q9
> [!INDICATION]
> Chercher un zéro sur chaque intervalle de monotonie. Pour obtenir la borne supérieure demandée, il reste à décider du signe de $g(2)$.

> [!INDICATION]
> Pour justifier une inégalité entre $\ln 2$ et un rationnel, comparer sur $[1,2]$ les fonctions $\ln x$ et $2(x-1)/(x+1)$, qui coïncident en $1$.

#### Solution
**I.4.b.** Sur $]0,1[$, $g$ croît vers zéro sans l'atteindre. Sur $]1,\sqrt2]$, elle est négative. Sur $[\sqrt2,+\infty[$, elle est continue, strictement croissante, de limite $+\infty$. Le théorème des valeurs intermédiaires et la stricte monotonie donnent donc exactement un autre zéro $t$, supérieur à $\sqrt2$.

Il reste à comparer $t$ à $2$. On calcule $g(2)=\ln 2-2/3$. Pour $d(x)=\ln x-2(x-1)/(x+1)$,
$$\begin{aligned}
d'(x)&=\frac1x-\frac4{(x+1)^2}\\
&=\frac{(x-1)^2}{x(x+1)^2}.
\end{aligned}$$
Cette dérivée est strictement positive pour $x>1$. Ainsi $d(2)>d(1)=0$, ce qui donne $g(2)>0$. La racine de la branche croissante est donc bien située **entre $\sqrt2$ et $2$, strictement**.

> [!METHODE]
> Le tableau de variation donne ici l'unicité et la première borne. Une seule évaluation supplémentaire, en un point bien choisi, fournit la seconde borne.

### Q10
> [!INDICATION]
> Traduire le signe de $g$ en signe de $f'$ partout où la formule de I.3.a est valable. Au point exclu par cette formule, reprendre I.2.

#### Solution
**I.5.a.** On a $g(x)<0$ avant $t$, sauf en $1$, et $g(x)>0$ après $t$. En $1$, la pente calculée directement est négative. La fonction $f$ est donc strictement décroissante jusqu'à $t$, puis strictement croissante. Pour déterminer la hauteur du minimum, utilisons
$$\ln t=\frac{(t+2)(t-1)}{t^2+2}.$$
La substitution dans $f(t)$ simplifie tout le numérateur et donne $f(t)=(t^2+2)/t$. Le tableau complet est :

| $x$ | $0^+$ | | $1$ | | $t$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-1/2$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $3$ | $\searrow$ | $t+2/t$ | $\nearrow$ | $+\infty$ |

> [!PIEGE]
> $g(1)=0$ ne donne pas $f'(1)=0$. Le facteur par lequel on a multiplié $g$ dans la formule de $f'$ n'est pas défini en $1$.

### Q11
> [!INDICATION]
> Placer d'abord le point d'abscisse $1$ et le minimum. Pour dessiner la branche de droite, distinguer la limite de $f(x)$ de celle du rapport $f(x)/x$.

#### Solution
**I.5.b.** À gauche, la branche monte vers $+\infty$ au voisinage de l'axe vertical $x=0$, qui est asymptote. En allant de gauche à droite, on descend jusqu'au point $(1,3)$ avec une pente $-1/2$, puis jusqu'au minimum d'abscisse $t\in]\sqrt2,2[$. La tangente y est horizontale. La branche remonte ensuite, en passant par $(2,2/\ln 2)$. Voici l'allure, sans échelle :

```text
 y
 ↑  ╲
 │   ╲                                      ...
 │    ╲                              _.----´
3│     ●                       _.---´
 │      `-.              _.--´
 │         `----●------´
 └─────┬────────┬────────────────────────────→ x
 0     1        t
```

À droite, $f(x)\sim x/\ln x$ implique à la fois $f(x)\to+\infty$ et $f(x)/x\to0$ : **la direction de la branche infinie est horizontale, mais sa hauteur n'est pas bornée**.

### Q12
> [!INDICATION]
> Replacer les abscisses entières qui définissent la suite dans le tableau de variation de $f$.

#### Solution
**I.6.** Par définition, $c_p=f(p)$. Le minimum continu a son abscisse strictement avant $2$ ; ainsi $p$ et $p+1$ sont sur la branche strictement croissante pour tout $p\ge2$. Par suite **$c_{p+1}>c_p$**. Ce résultat permettra de minimiser un coût sans avoir à comparer directement des quotients de logarithmes.

## Partie II — Étude d'une variable aléatoire

Dans une recherche séquentielle, localiser un objet ne signifie pas nécessairement le voir. Cette distinction explique la probabilité particulière de la dernière valeur du coût.

### Q13
> [!INDICATION]
> Faire une première somme où chaque valeur porte le poids $1/p$, puis corriger le poids de la dernière valeur.

#### Solution
**II.1.a.** Le support est $\{1,\ldots,p-1\}$, mais la loi n'y est pas uniforme pour $p>2$. Dans la somme donnant l'espérance, il faut compter le dernier entier deux fois :
$$\begin{aligned}
\mathbb E(Z)&=\frac1p\left(\sum_{j=1}^{p-1}j+(p-1)\right)\\
&=\frac1p\left(\frac{p(p-1)}2+p-1\right)\\
&=\frac{(p-1)(p+2)}{2p}.
\end{aligned}$$
Nous utiliserons aussi la forme
$$\boxed{\mu_p=\mathbb E(Z)=\frac{p+1}{2}-\frac1p}$$

### Q14
> [!INDICATION]
> Refaire le même décompte en pondérant les carrés des valeurs. Ne retrancher le carré de l'espérance qu'à la fin.

#### Solution
**II.1.b.** La formule $\sum_{j=1}^r j^2=r(r+1)(2r+1)/6$ donne
$$\begin{aligned}
\mathbb E(Z^2)&=\frac1p\left(\sum_{j=1}^{p-1}j^2+(p-1)^2\right)\\
&=\frac{(p-1)(2p^2+5p-6)}{6p}.
\end{aligned}$$
Par la relation entre variance et moments,
$$\begin{aligned}
\operatorname{Var}(Z)&=\frac{(p-1)(2p^2+5p-6)}{6p}-\frac{(p-1)^2(p+2)^2}{4p^2}\\
&=\frac{p^2-1}{12}-\frac{(p-1)^2}{p^2}\\
&=\frac{(p-1)(p-2)(p^2+3p-6)}{12p^2}.
\end{aligned}$$
Le **facteur $p-2$** donne le contrôle demandé : pour deux boîtes possibles, la variable de l'énoncé est certaine, égale à $1$, donc de variance nulle.

### Q15
> [!INDICATION]
> Séparer le numéro de la cachette et le nombre de boîtes effectivement ouvertes. Que sait-on lorsque toutes les boîtes sauf une ont été ouvertes ?

#### Solution
**II.2.** Notons $J$ le numéro de la cachette. Si $J\le p-1$, on ouvre exactement $J$ boîtes. Si $J=p$, les $p-1$ premiers échecs identifient la dernière boîte sans l'ouvrir. Autrement dit,
$$Y=\min(J,p-1).$$
Comme $J$ est uniforme, chaque coût $j\le p-2$ provient d'une seule cachette et a probabilité $1/p$. Le coût $p-1$ provient de deux cachettes et a probabilité $2/p$. **$Y$ et $Z$ ont la même loi**, donc le même coût moyen $\mu_p=(p-1)(p+2)/(2p)$.

> [!METHODE]
> Quand plusieurs issues équiprobables produisent la même valeur d'une variable, compter les issues, non les seules valeurs. Ici, la moyenne est plus petite que le rang moyen de la cachette : on économise exactement une ouverture dans le cas $J=p$, de probabilité $1/p$.

## Partie III — Étude d'un premier type d'algorithme

Une étape de $A_p$ découpe l'intervalle en $p$ morceaux **égaux**, mais teste leurs frontières **l'une après l'autre**. Le gain de précision est ainsi prévisible avant l'étape, contrairement au coût pour l'obtenir.

### Q16
> [!INDICATION]
> Numéroter toutes les bornes du découpage, y compris les deux bornes initiales. Localiser $w$ d'après les résultats des tests, non d'après les valeurs absolues de $\varphi$.

> [!INDICATION]
> Isoler le cas où tous les tests intérieurs sont négatifs : il n'y a alors pas besoin de tester l'extrémité droite.

#### Solution
**III.1.** Soient $\Delta=(v-u)/p$ et $x_j=u+j\Delta$. Les deux extrémités sont $x_0=u$ et $x_p=v$. À l'arrêt en $k$ avec $\varphi(x_k)\ge0$, la croissance de $\varphi$ assure $w\le x_k$. Pour la borne gauche, on sait déjà que $u\le w$ si $k=1$ ; sinon, le test précédent assure $x_{k-1}\le w$. Les bornes $u'=x_{k-1}$ et $v'=x_k$ conviennent donc.

À l'arrêt en $k=p-1$ avec $\varphi(x_{p-1})<0$, on sait que $w>x_{p-1}$. On conserve le dernier morceau, entre $x_{p-1}$ et $v$. Dans chaque cas le nouveau segment est inclus dans le précédent, contient $w$ et joint deux bornes consécutives :
$$\boxed{u\le u'\le w\le v'\le v}$$
$$\boxed{v'-u'=(v-u)/p}$$

Si un point de subdivision est le zéro lui-même, il appartient aux deux morceaux adjacents ; la convention qui le place en borne droite en cas de test nul donne bien l'encadrement annoncé.

### Q17
> [!INDICATION]
> Écrire la relation de passage entre deux longueurs consécutives avant de chercher une formule en $i$.

#### Solution
**III.2.a.** Posons $L_i=b_i-a_i$. La propriété démontrée en III.1 s'applique quelle que soit la place du morceau conservé. Elle donne $L_i=L_{i-1}/p$. La suite des longueurs est donc géométrique de premier terme $L_0=b-a$, d'où
$$\boxed{L_i=(b-a)p^{-i}}$$
Ce résultat n'est pas une moyenne : il est valable pour chaque $w$.

### Q18
> [!INDICATION]
> Traduire l'arrêt en une inégalité sur l'exposant. Cherche-t-on le premier entier supérieur ou égal à une borne, ou le premier entier strictement supérieur ?

#### Solution
**III.2.b.** On veut $L_n<\varepsilon L_0$. Après simplification par $L_0>0$, cela revient à demander $p^n>1/\varepsilon$. Comme $\ln p>0$, il faut
$$n>\frac{\ln(1/\varepsilon)}{\ln p}.$$
Pour tout réel $s$, le premier entier strictement supérieur à $s$ est $\lfloor s\rfloor+1$. Ici, $s$ est positif puisque $\varepsilon<1$. On obtient exactement
$$\boxed{n=\left\lfloor1-\frac{\ln\varepsilon}{\ln p}\right\rfloor}$$

> [!PIEGE]
> Prendre le plafond sans examiner l'égalité échoue pour $\varepsilon=p^{-k}$. Après $k$ étapes, la longueur est **égale** au seuil : il en faut une de plus.

### Q19
> [!INDICATION]
> Fixer un historique de la recherche. Sachant cet historique, quelle est la loi de la position de $w$ dans l'intervalle restant ?

> [!INDICATION]
> Associer les morceaux de l'intervalle aux boîtes de II.2. Vérifier en particulier le coût du tout dernier morceau.

#### Solution
**III.3.a.** Un historique fixe les bornes d'un certain intervalle $I$. Suivre cet historique revient, à ses extrémités près, à avoir $w\in I$. Pour tout sous-intervalle $J$ de $I$, l'uniformité initiale donne
$$\mathbb P(w\in J\mid w\in I)=\frac{\operatorname{longueur}(J)}{\operatorname{longueur}(I)}.$$
Ainsi $w$ est encore uniforme **dans** $I$. Chaque morceau ayant une longueur égale au $p$-ième de celle de $I$, son rang est uniforme entre $1$ et $p$.

Le test qui identifie le morceau de rang $j$ est le $j$-ième, sauf pour le dernier morceau, identifié après $p-1$ tests négatifs. Le coût est donc le rang plafonné à $p-1$. Sa loi, conditionnellement à l'historique, est celle de $Y$ en II.2. Comme cette loi est la même pour tous les historiques, la formule des probabilités totales donne **la même loi pour $Y_i$ sans conditionnement**.

### Q20
> [!INDICATION]
> Le nombre de termes du coût total est-il aléatoire ? Pour calculer l'espérance d'une somme finie, vérifier quelles hypothèses sont réellement nécessaires.

#### Solution
**III.3.b.** C'est la valeur des $Y_i$ qui dépend de $w$, et non le nombre $n$ d'étapes : les longueurs de III.2.a sont déterministes. Chaque espérance vaut $\mu_p$. On calcule ainsi
$$\begin{aligned}
\overline V_p(\varepsilon)&=\mathbb E\left(\sum_{i=1}^n Y_i\right)\\
&=n\mu_p\\
&=\frac{(p-1)(p+2)}{2p}
\left(1+\left\lfloor\frac{\ln(1/\varepsilon)}{\ln p}\right\rfloor\right).
\end{aligned}$$

> [!METHODE]
> La linéarité de l'espérance ne suppose pas l'indépendance. En partie IV, il faudra en revanche justifier l'indépendance avant de reconnaître une loi binomiale.

### Q21
> [!INDICATION]
> Encadrer l'effet de la partie entière par une constante. Quelle quantité tend vers l'infini lorsque $\varepsilon$ tend vers zéro ?

#### Solution
**III.3.c.** Posons $s=\ln(1/\varepsilon)/\ln p$. L'encadrement $s<n\le s+1$ donne
$$0<\overline V_p(\varepsilon)-\frac{\mu_p}{\ln p}\ln(1/\varepsilon)\le\mu_p.$$
À $p$ fixé, le majorant est constant, tandis que $\ln(1/\varepsilon)$ tend vers $+\infty$. L'erreur relative tend donc vers zéro. Or
$$\frac{\mu_p}{\ln p}=\frac{(p-1)(p+2)}{2p\ln p}=\frac{c_p}{2}.$$
Ainsi **$\overline V_p(\varepsilon)\sim(c_p/2)(-\ln\varepsilon)$**.

### Q22
> [!INDICATION]
> Dans l'équivalent obtenu, isoler la seule quantité qui dépend du choix du découpage. Revenir alors à la conclusion de la partie I.

#### Solution
**III.3.d.** Le facteur $\ln(1/\varepsilon)/2$ est positif et commun à tous les choix. Il reste à minimiser $c_p$ sur les entiers $p\ge2$. Cette suite étant strictement croissante, **le choix optimal dans l'approximation est $p=2$**.

La raison n'est pas que deux morceaux assurent la réduction de longueur la plus forte en une étape : ce serait faux. Ils assurent ici le meilleur rapport entre **nombre moyen d'évaluations** et **gain en logarithme de la longueur**. Pour une précision finie donnée, le coût exact contient une partie entière qu'il ne faut pas systématiquement négliger.

## Partie IV — Étude d'un second type d'algorithme

On ne teste maintenant qu'un point par étape. Ce point peut ne pas être le milieu : gagner beaucoup en précision d'un côté oblige alors à gagner moins de l'autre, et ces deux côtés ne sont pas équiprobables.

### Q23
> [!INDICATION]
> Réécrire le point de coupure comme l'extrémité gauche plus un déplacement. Les longueurs cherchées sont les distances du point de coupure aux deux extrémités.

#### Solution
**IV.1.** Avec $L=\beta-\alpha$, on a $\gamma=\alpha+qL$, strictement intérieur au segment. La monotonie de $\varphi$ donne deux cas :

| Résultat | Position du zéro | Intervalle retenu | Longueur |
|---|---|---|---|
| $\varphi(\gamma)\ge0$ | $w\le\gamma$ | $[\alpha,\gamma]$ | $qL$ |
| $\varphi(\gamma)<0$ | $\gamma<w$ | $[\gamma,\beta]$ | $(1-q)L$ |

Chaque nouvel intervalle est inclus dans l'ancien et contient le zéro. **Sa longueur est au plus $L\max(q,1-q)$.** L'inégalité $\alpha'<w$ est conservée si $\alpha<w$, ce qui est le cas au départ puisque $\varphi(a)<0$. Si l'on part d'un encadrement seulement large, le cas $\alpha=w$ impose d'écrire $\alpha'\le w$.

### Q24
> [!INDICATION]
> Recenser les longueurs possibles dans le tableau précédent, puis chercher quand deux issues de la décision donnent une même longueur.

#### Solution
**IV.2.a.** Le segment de gauche et celui de droite ont tous deux une longueur positive. Le support de $R_q$ est donc l'ensemble $\{qL,(1-q)L\}$. Les deux nombres sont distincts sauf si $q=1-q$, soit $q=1/2$. **Pour la coupure au milieu, $R_q=L/2$ quel que soit le résultat du test.**

### Q25
> [!INDICATION]
> Sous la loi uniforme, convertir les longueurs des deux segments en probabilités. Si des valeurs coïncident, regrouper leurs masses.

#### Solution
**IV.2.b.** L'événement qui conduit à retenir la gauche est $\{w\le\gamma\}$. Sa probabilité vaut $(\gamma-\alpha)/L=q$. La probabilité de retenir la droite est donc $1-q$. Pour $q\ne1/2$, la loi s'écrit :

| Valeur de $R_q$ | $qL$ | $(1-q)L$ |
|---|---:|---:|
| Probabilité | $q$ | $1-q$ |

Si $q=1/2$, les **décisions** restent au nombre de deux, mais il n'y a qu'une **valeur de la longueur**, de probabilité $1$.

### Q26
> [!INDICATION]
> Dans l'espérance, chaque longueur doit être multipliée par la probabilité de conserver le segment correspondant.

#### Solution
**IV.2.c.** En raisonnant sur les deux décisions, même si elles conduisent à la même valeur,
$$\begin{aligned}
\mathbb E(R_q)&=q(qL)+(1-q)((1-q)L)\\
&=\bigl(q^2+(1-q)^2\bigr)L\\
&=(2q^2-2q+1)(\beta-\alpha).
\end{aligned}$$
Les carrés ont une signification : un premier facteur est une probabilité, le second une proportion de longueur. Par exemple, pour $q=1/4$, c'est le segment de longueur $3L/4$ qui est le plus souvent conservé ; la longueur moyenne est $5L/8$, et non $L/2$.

### Q27
> [!INDICATION]
> Une variable à deux valeurs s'écrit comme une constante plus un multiple de l'indicatrice de l'une des issues.

#### Solution
**IV.2.d.** Pour $q\ne1/2$, prenons comme valeur de référence $(1-q)L$. Lorsqu'on garde la gauche, il faut lui ajouter $qL-(1-q)L$. Ainsi
$$R_q=(1-q)L+(2q-1)L\,\mathbf1_{\{w\le\gamma\}}.$$
La variance d'une indicatrice d'événement de probabilité $q$ est $q(1-q)$. La constante additive ne contribue pas à la variance et le facteur multiplicatif intervient au carré :
$$\boxed{\operatorname{Var}(R_q)=(\beta-\alpha)^2(2q-1)^2q(1-q)}$$
Pour $q=1/2$, la loi est certaine et la variance vaut zéro ; c'est aussi la valeur donnée par cette expression.

### Q28
> [!INDICATION]
> Les points de coupure changent avec les réponses précédentes. Fixer toutes ces réponses avant de calculer la probabilité du prochain choix à gauche.

> [!INDICATION]
> Pour tester l'indépendance, examiner la probabilité d'une suite prescrite de décisions, pas seulement la loi de chaque décision isolée.

#### Solution
**IV.3.a.** Fixons $X_1=x_1,\ldots,X_{i-1}=x_{i-1}$. Cet événement localise $w$ dans un intervalle $I$ de longueur positive. Par restriction de la loi uniforme, la position de $w$ est uniforme dans $I$ ; les conventions sur les extrémités sont sans incidence sur les probabilités.

Le choix $X_i=1$ désigne le segment à gauche de la coupure, qui occupe la fraction $q$ de $I$. Sa probabilité conditionnelle vaut donc $q$ **pour tout historique**. Par probabilités totales, $\mathbb P(X_i=1)=q$ et **$X_i$ suit la loi de Bernoulli de paramètre $q$**.

Plus précisément, pour une suite prescrite de $N$ décisions contenant $k$ fois la valeur $1$, les probabilités composées donnent le produit de $k$ facteurs $q$ et de $N-k$ facteurs $1-q$. C'est le produit des probabilités marginales des décisions prescrites : les $X_i$ sont **mutuellement indépendantes**.

> [!PIEGE]
> On ne tire pas un nouveau zéro à chaque étape. C'est le même $w$ depuis le début. L'indépendance des choix vient de la proportion constante conservée à chaque embranchement, non d'une hypothèse de tirages successifs indépendants.

### Q29
> [!INDICATION]
> Une valeur de la somme fixe le nombre de choix à gauche, mais pas leurs emplacements. Compter les emplacements possibles.

#### Solution
**IV.3.b.** La somme $S_N=X_1+\cdots+X_N$ compte les choix à gauche. Pour en obtenir $k$, il existe $\binom Nk$ suites de décisions, et chacune a la probabilité $q^k(1-q)^{N-k}$ d'après IV.3.a. On a ainsi
$$\mathbb P(S_N=k)=\binom Nk q^k(1-q)^{N-k}\qquad(0\le k\le N).$$
C'est **la loi binomiale $\mathcal B(N,q)$**.

### Q30
> [!INDICATION]
> Suivre la longueur tout au long d'un chemin de décisions. Est-ce l'ordre des décisions ou leur nombre de chaque type qui intervient dans le produit ?

> [!INDICATION]
> Avant de transférer la loi de $S_N$ à la longueur, vérifier si deux nombres de choix à gauche peuvent donner la même longueur.

#### Solution
**IV.3.c.** Posons $L_0=b-a$. Un choix gauche multiplie la longueur courante par $q$ ; un choix droit la multiplie par $1-q$. L'ordre des facteurs n'importe pas. Lorsque $S_N=k$, le résultat est donc
$$L_k^*=L_0q^k(1-q)^{N-k}.$$
Pour $q\ne1/2$, le rapport $L_{k+1}^*/L_k^*=q/(1-q)$ est constant et différent de $1$. Les longueurs forment une suite strictement monotone, donc sont toutes distinctes. Puisque chaque $k$ de $0$ à $N$ a une probabilité positive, le support de $T_q$ est exactement $\{L_0^*,\ldots,L_N^*\}$. L'événement $\{T_q=L_k^*\}$ est alors le même que $\{S_N=k\}$, d'où
$$\boxed{\mathbb P(T_q=L_k^*)=\binom Nk q^k(1-q)^{N-k}}$$

Si $q=1/2$, tous les produits coïncident, bien que $S_N$ soit encore aléatoire. Le support est le singleton **$\{(b-a)/2^N\}$**, de masse totale $1$.

### Q31
> [!INDICATION]
> Traiter ensemble le premier et le deuxième moment : multiplier la puissance de la longueur sur chaque chemin par la probabilité du chemin. Reconnaître ensuite un binôme.

#### Solution
**IV.3.d.** Pour $q\ne1/2$, élevons la longueur $L_k^*$ à une puissance $r$, où $r=1$ ou $r=2$. Le facteur $q^{rk}$ dû à la longueur est multiplié par le facteur $q^k$ dû à la probabilité ; on raisonne de même pour $1-q$. On obtient
$$\begin{aligned}
\mathbb E(T_q^r)
&=L_0^r\sum_{k=0}^N\binom Nk(q^{r+1})^k\bigl((1-q)^{r+1}\bigr)^{N-k}\\
&=L_0^r\bigl(q^{r+1}+(1-q)^{r+1}\bigr)^N.
\end{aligned}$$
En choisissant $r=1$, il vient
$$\boxed{\mathbb E(T_q)=(b-a)\bigl(q^2+(1-q)^2\bigr)^N}$$
Avec $r=2$, on obtient le deuxième moment. Il faut en retrancher **le carré de l'espérance de la longueur finale**, soit
$$\boxed{\operatorname{Var}(T_q)=(b-a)^2\left[\bigl(q^3+(1-q)^3\bigr)^N-\bigl(q^2+(1-q)^2\bigr)^{2N}\right]}$$
À $q=1/2$, la somme des carrés vaut $1/2$ et la somme des cubes $1/4$. Les deux expressions donnent $(b-a)/2^N$ et $0$, comme le prévoit la longueur déterministe.

> [!METHODE]
> Pour un produit de facteurs indépendants, on peut aussi multiplier les moments des facteurs : ici chaque facteur vaut $q$ ou $1-q$ suivant la décision. En revanche, la variance d'un produit n'est pas le produit des variances.

### Q32
> [!INDICATION]
> Comme le budget $N$ est fixé, il suffit d'optimiser la base positive de la puissance. Mettre le trinôme en forme canonique.

#### Solution
**IV.4.** La fonction $x\mapsto x^N$ est strictement croissante pour $x>0$. Dans l'expression de la moyenne, il suffit donc de minimiser
$$q^2+(1-q)^2=\frac12+2\left(q-\frac12\right)^2.$$
Le carré est nul uniquement pour $q=1/2$. **La coupure au milieu est l'unique choix optimal parmi les $B_q$.** Elle présente ici un avantage supplémentaire : à l'optimum, la longueur $(b-a)/2^N$ n'est pas seulement une moyenne, c'est une garantie exacte indépendante de la position de $w$.

## Reprise de la partie III — Précision $(b-a)/m$ (page 5/5)

Dans cette formulation, $m\ge2$ est entier et joue le rôle de $1/\varepsilon$. On retrouve le même coût moyen, mais l'étude de quelques petites valeurs de $m$ permet de voir exactement ce que l'équivalent logarithmique laisse de côté.

### Q33
> [!INDICATION]
> Le paramètre $m$ change la règle d'arrêt. Examiner s'il change aussi la règle de mise à jour des bornes.

#### Solution
**2.a.** La mise à jour reste celle de $A_p$ : parmi $p$ sous-intervalles égaux, un seul est conservé. Ainsi $b_i-a_i=(b_{i-1}-a_{i-1})/p$. En itérant à partir de $[a,b]$,
$$\boxed{b_i-a_i=\frac{b-a}{p^i}}$$
Le paramètre $m$ n'intervient pas dans cette longueur, mais détermine jusqu'à quel rang on la calcule.

### Q34
> [!INDICATION]
> Comparer $p^i$ et $m$. Examiner la situation où $m$ est lui-même une puissance de $p$.

#### Solution
**2.b.** L'inégalité $(b-a)/p^i<(b-a)/m$ équivaut à $p^i>m$, les deux dénominateurs étant positifs. Si $s=\ln m/\ln p$, le premier entier $i$ admissible est donc
$$\boxed{n=\lfloor s\rfloor+1=\left\lfloor1+\frac{\ln m}{\ln p}\right\rfloor}$$
En particulier, pour $m=p^k$, on a $n=k+1$. Ce cas apparaît dans la comparaison numérique demandée plus bas.

### Q35
> [!INDICATION]
> Fixer une étape qui aura lieu avant l'arrêt. La valeur de la précision demandée peut-elle favoriser un morceau de l'intervalle par rapport à un autre ?

#### Solution
**3.a.** L'étape $i$ a lieu pour tout $w$ quand $1\le i\le n$ : le nombre d'étapes vient d'être calculé sans connaître $w$. Conditionnellement aux bornes courantes, la position du zéro est uniforme dans l'intervalle. Le rang $j$ du morceau qui le contient est donc uniforme parmi $p$ rangs. Pour les $p-2$ premiers, le nombre d'évaluations est $j$ ; pour les deux derniers, il est $p-1$. Ainsi **la loi de $Y_i$ est celle de $Y$ de II.2**, avec le même regroupement des deux derniers rangs.

### Q36
> [!INDICATION]
> Réunir le nombre exact d'applications et la moyenne du coût d'une application. Ne pas remplacer encore la partie entière par son argument.

#### Solution
**3.b.** Notons $V_p(m)$ le coût total pour le seuil $(b-a)/m$, et $\overline V_p(m)$ sa moyenne. C'est la somme de $n$ coûts ayant chacun pour espérance $\mu_p$. On obtient la formule exacte
$$\boxed{\overline V_p(m)=\left(\frac{p+1}{2}-\frac1p\right)
\left(1+\left\lfloor\frac{\ln m}{\ln p}\right\rfloor\right)}$$
Le premier facteur rend les grandes valeurs de $p$ coûteuses ; le second diminue par paliers lorsque $p$ augmente. C'est ce qui rend utile une comparaison exacte en plus de l'étude asymptotique.

### Q37
> [!INDICATION]
> Si $p$ dépasse $m$, comparer directement la longueur après la première application à la longueur cible. Puis étudier le coût restant comme fonction de $p$.

#### Solution
**3.c.** Pour $p\ge m+1$, on a $(b-a)/p<(b-a)/m$. On s'arrête donc dès la première application, et
$$\overline V_p(m)=\mu_p=\frac{p+1}{2}-\frac1p.$$
Augmenter encore $p$ ne fait plus gagner d'étape. En revanche, le surcoût moyen est strictement positif :
$$\overline V_{p+1}(m)-\overline V_p(m)=\frac12+\frac1{p(p+1)}.$$
En particulier la comparaison avec la première valeur de cette plage s'écrit exactement
$$\overline V_p(m)-\overline V_{m+1}(m)
=(p-m-1)\left(\frac12+\frac1{p(m+1)}\right).$$
La différence est nulle en $p=m+1$ et positive au-delà.

### Q38
> [!INDICATION]
> Éliminer les choix qui sont strictement moins bons qu'un choix admissible déjà identifié. Vérifier ensuite que le minimum est atteint.

#### Solution
**3.d.** Tout choix $p>m+1$ est dominé par $p=m+1$ d'après 3.c. Comme les choix permis commencent à $2$, il reste l'ensemble fini non vide $\{2,\ldots,m+1\}$ ; la moyenne y atteint son minimum. **Il suffit donc de chercher les minimiseurs entre $2$ et $m+1$, bornes incluses.** Rien ne dit encore que le minimum sera nécessairement à l'une des bornes.

### Q39
> [!INDICATION]
> Dans un des choix extrêmes, regarder le coût de chaque étape ; dans l'autre, regarder le nombre d'étapes.

#### Solution
**4.a.** Avec deux morceaux, le test au milieu identifie toujours le bon morceau en une évaluation. Ainsi $\mu_2=1$ et
$$\boxed{\overline V_2(m)=1+\left\lfloor\frac{\ln m}{\ln 2}\right\rfloor}$$
Avec $m+1$ morceaux, on n'effectue qu'une étape, mais pas nécessairement qu'un test. On trouve
$$\begin{aligned}
\overline V_{m+1}(m)&=\frac{m+2}{2}-\frac1{m+1}\\
&=\frac{m(m+3)}{2(m+1)}.
\end{aligned}$$

### Q40
> [!INDICATION]
> Pour évaluer la partie entière en base deux, situer $m$ entre deux puissances consécutives de $2$ plutôt que de calculer des logarithmes approchés.

#### Solution
**4.b.** Pour $m=2,3$, la partie entière de $\ln m/\ln 2$ vaut $1$ ; pour $m=4,5,6$, elle vaut $2$. La soustraction dans l'ordre demandé donne :

| $m$ | $\overline V_2(m)$ | $\overline V_{m+1}(m)$ | Différence | Signe |
|---|---:|---:|---:|:---:|
| $2$ | $2$ | $5/3$ | $1/3$ | $+$ |
| $3$ | $2$ | $9/4$ | $-1/4$ | $-$ |
| $4$ | $3$ | $14/5$ | $1/5$ | $+$ |
| $5$ | $3$ | $10/3$ | $-1/3$ | $-$ |
| $6$ | $3$ | $27/7$ | $-6/7$ | $-$ |

Le cas $m=4$ illustre le changement de classement : deux dichotomies donnent exactement un quart de la longueur initiale, ce qui ne satisfait pas l'inégalité stricte. Une troisième est nécessaire, alors que le découpage en cinq a pour coût moyen $14/5<3$.

### Q41
> [!INDICATION]
> Comparer les ordres de croissance des deux expressions exactes. Un quotient est plus simple à étudier qu'une différence de parties entières.

#### Solution
**4.c.** La différence entre $\overline V_2(m)$ et $\ln m/\ln2$ est bornée par $1$. En revanche, la formule rationnelle de $\overline V_{m+1}(m)$ a pour équivalent $m/2$. Ainsi
$$\frac{\overline V_2(m)}{\overline V_{m+1}(m)}
\sim\frac{2\ln m}{m\ln2}\longrightarrow0.$$
Le quotient est donc strictement inférieur à $1$ à partir d'un certain rang : **la dichotomie devient moins coûteuse que le choix $m+1$.**

### Q42
> [!INDICATION]
> Partir de la définition de la partie entière pour encadrer l'erreur absolue. La limite demandée porte sur l'erreur relative.

#### Solution
**5.a.** Pour $x>0$, la définition donne $\lfloor x\rfloor\le x<\lfloor x\rfloor+1$. On en déduit
$$1-\frac1x<\frac{\lfloor x\rfloor}{x}\le1.$$
Les deux bornes tendent vers $1$ lorsque $x\to+\infty$. D'où **$\lfloor x\rfloor/x\to1$**.

### Q43
> [!INDICATION]
> Pour utiliser le résultat sur la partie entière, préciser d'abord quel paramètre est fixé. Réécrire le rapport demandé en faisant apparaître l'argument de la partie entière.

#### Solution
**5.b.** Posons $s_m=\ln m/\ln p$. À $p$ fixé, $s_m\to+\infty$ et
$$\frac{\overline V_p(m)}{\ln m}
=\frac{\mu_p}{\ln p}\,\frac{1+\lfloor s_m\rfloor}{s_m}.$$
Le dernier facteur tend vers $1$ : le terme dû à l'addition de $1$ est $1/s_m$, qui tend vers zéro. Il reste
$$\boxed{\lim_{m\to+\infty}\frac{\overline V_p(m)}{\ln m}
=\frac{(p-1)(p+2)}{2p\ln p}=\frac{c_p}{2}}$$

### Q44
> [!INDICATION]
> Comparer les limites des coûts divisés par $\ln m$. Pour savoir si le seuil peut être choisi commun à tous les concurrents de la dichotomie, revenir ensuite aux bornes sur la partie entière.

#### Solution
**5.c.** Pour chaque $p\ge3$ fixé, la partie I donne $c_p>c_2$, d'où
$$\lim_{m\to+\infty}\frac{\overline V_p(m)-\overline V_2(m)}{\ln m}
=\frac{c_p-c_2}{2}>0.$$
Comme $\ln m>0$, la différence est donc positive pour $m$ assez grand.

On peut préciser la portée de ce résultat. En utilisant $1+\lfloor s\rfloor>s$ dans le coût d'un concurrent et $1+\lfloor s\rfloor\le1+s$ dans celui de la dichotomie, on trouve
$$\begin{aligned}
\overline V_p(m)&>\frac{c_p}{2}\ln m\ \ge\ \frac{c_3}{2}\ln m &&(p\ge3),\\
\overline V_2(m)&\le1+\frac{c_2}{2}\ln m .
\end{aligned}$$
L'écart $(c_3-c_2)\ln m/2$ finit par dépasser $1$. **Il existe donc un seuil commun au-delà duquel $p=2$ est l'unique minimiseur**, même si l'on autorise le concurrent à choisir $p$ en fonction de $m$.

> [!METHODE]
> Des équivalents établis à paramètre fixé ne fournissent pas à eux seuls un seuil uniforme. Ici, une minoration commune de tous les concurrents et une majoration du seul candidat optimal suffisent.

## Bilan

- **Prolongement et dérivée.** À un point où une formule devient indéterminée, l'équivalent du premier ordre peut donner la valeur mais pas la pente. Pour $f$ en $1$, c'est le terme quadratique du logarithme qui détermine cette pente.
- **Coût exact et coût asymptotique.** Pour $A_p$, le coût exact est la moyenne d'une recherche séquentielle multipliée par un nombre entier d'étapes. L'inégalité stricte explique le $1+\lfloor\,\cdot\,\rfloor$. Son effet peut être décisif à faible précision, même s'il disparaît dans l'équivalent.
- **Conditionnement.** À chaque étape, fixer l'intervalle déjà obtenu permet de revenir à la loi uniforme sur un intervalle déterminé. Pour $B_q$, la probabilité conditionnelle d'aller à gauche est toujours la même : on peut alors, et alors seulement, employer la loi binomiale.
- **Portée de l'optimum.** À précision imposée, la dichotomie minimise le coût dominant des $A_p$ ; à budget imposé, elle minimise exactement la longueur moyenne parmi les $B_q$, et rend cette longueur non aléatoire.
