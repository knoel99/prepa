# Bac général Terminale — Mathématiques (spécialité) (mars) — Asie sujet 2, jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont indépendants et obligatoires. La calculatrice est autorisée en mode examen, ou sans mémoire.

- L’exercice 1 utilise le repérage dans l’espace pour calculer le volume d’un tétraèdre, puis pour obtenir l’aire d’une autre de ses faces à l’aide d’un projeté orthogonal.
- L’exercice 2 part de trois conjectures graphiques. La partie A étudie l’argument du logarithme, la partie B établit les propriétés de la fonction et la partie C tranche les conjectures.
- L’exercice 3 modélise une évolution quotidienne par une suite définie par récurrence. Il faut prouver sa convergence, obtenir une expression explicite, déterminer un seuil et compléter un programme Python.
- L’exercice 4 est un QCM à réponse unique sur une suite arithmétique, l’équiprobabilité, les probabilités conditionnelles et les tirages avec remise.

Les premières questions de chaque exercice sont accessibles avec les formules usuelles. La fin de l’exercice 1 et les exercices 2 et 3 demandent surtout d’enchaîner les résultats. En cas de blocage, les premières questions d’un autre exercice et le QCM restent abordables séparément. Une relecture peut cibler les signes d’inégalité et les indices, qui déterminent plusieurs réponses.

## Exercice 1 (5 points)

Le repère a pour origine $A$ et pour vecteurs de base $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$. Les arêtes du cube ont donc pour longueur une unité. La formule du volume relie l’aire d’une face à la hauteur issue du sommet opposé. On l’utilise deux fois, avec deux faces différentes.

### Q1

> [!INDICATION]
> Choisir une face du tétraèdre dont deux côtés sont portés par des arêtes du cube. Vérifier l’angle formé par ces deux côtés.

> [!INDICATION]
> Avec $FIG$ pour base, chercher le pied de la hauteur issue de $B$ sur le plan de la face supérieure du cube.

#### Solution

Le triangle $FIG$ est rectangle en $F$ parce que $I$ se situe sur l’arête $[EF]$ et que les arêtes $[EF]$ et $[FG]$ sont perpendiculaires. Le segment $[FI]$ mesure la moitié de l’arête $[EF]$ et $FG=1$. L’aire de la base est

$$
\mathcal A(FIG)=\frac{FI\times FG}{2}
$$

$$
\mathcal A(FIG)=\frac14
$$

La droite $(BF)$ est perpendiculaire au plan de la face $EFGH$. Dans le repère donné, ce plan a pour équation $z=1$ et la droite $(BF)$ est parallèle à l’axe de la troisième coordonnée. Le projeté de $B$ sur ce plan est donc $F$. La hauteur est $BF=1$ et le volume vaut

$$
V_{FIGB}=\frac13\,\mathcal A(FIG)\times BF
$$

$$
\boxed{V_{FIGB}=\frac{1}{12}\ \text{d’unité de volume}}
$$

### Q2

> [!INDICATION]
> Repérer les coordonnées des deux extrémités de l’arête $[EF]$ et appliquer la formule du milieu à chaque coordonnée.

#### Solution

Le point $E$ est l’extrémité du vecteur $\overrightarrow{AE}$ de la base du repère, donc $E(0\,;0\,;1)$. L’énoncé donne $F(1\,;0\,;1)$. Pour obtenir les coordonnées du milieu, on calcule la moyenne des deux abscisses, celle des deux ordonnées et celle des deux cotes. Seule l’abscisse change entre $E$ et $F$.

$$
\boxed{I\left(\frac12\,;0\,;1\right)}
$$

### Q3

> [!INDICATION]
> Utiliser deux vecteurs du plan issus de $B$. Leurs directions doivent être distinctes.

> [!INDICATION]
> Calculer les coordonnées de chaque vecteur en soustrayant les coordonnées du point de départ à celles du point d’arrivée. Examiner ensuite les deux produits scalaires avec $\overrightarrow{DJ}$.

#### Solution

Pour établir qu’un vecteur non nul est normal à un plan, il suffit de montrer qu’il est orthogonal à deux vecteurs non colinéaires de ce plan.

Le repère donne $B(1\,;0\,;0)$ et $D(0\,;1\,;0)$. On en déduit les coordonnées suivantes.

| Vecteur | Coordonnées |
| --- | --- |
| $\overrightarrow{DJ}$ | $(2\,;-1\,;1)$ |
| $\overrightarrow{BI}$ | $\left(-\frac12\,;0\,;1\right)$ |
| $\overrightarrow{BG}$ | $(0\,;1\,;1)$ |

Les vecteurs $\overrightarrow{BI}$ et $\overrightarrow{BG}$ sont non colinéaires. Le premier a une abscisse non nulle. Le second a une abscisse nulle et une ordonnée égale à $1$. Ils donnent donc deux directions du plan $(BIG)$.

Dans un repère orthonormé, le produit scalaire s’obtient en additionnant les produits des composantes correspondantes.

$$
\overrightarrow{DJ}\cdot\overrightarrow{BI}=2\left(-\frac12\right)+(-1)\times 0+1\times 1
$$

$$
\overrightarrow{DJ}\cdot\overrightarrow{BG}=2\times 0+(-1)\times 1+1\times 1
$$

Les deux sommes valent zéro et $\overrightarrow{DJ}$ est non nul. **Ce vecteur est donc normal au plan $(BIG)$.**

### Q4

> [!INDICATION]
> Les composantes du vecteur normal donnent les coefficients de $x$, $y$ et $z$. Utiliser un point connu du plan pour déterminer la constante.

#### Solution

Un plan de vecteur normal de coordonnées $(a\,;b\,;c)$ a une équation de la forme $ax+by+cz+k=0$. Avec $\overrightarrow{DJ}$ comme normale, on cherche donc une équation de la forme

$$
2x-y+z+k=0
$$

Le point $B(1\,;0\,;0)$ appartient au plan. Ses coordonnées vérifient l’équation, donc $2+k=0$. Ainsi $k=-2$ et une équation de $(BIG)$ est

$$
\boxed{2x-y+z-2=0}
$$

### Q5

> [!INDICATION]
> Construire un point quelconque de la droite en partant de $F$ et en ajoutant un multiple d’un vecteur directeur. Quel vecteur des questions précédentes donne la direction cherchée ?

#### Solution

La droite $d$ est perpendiculaire au plan $(BIG)$. On peut donc prendre son vecteur directeur égal à $\overrightarrow{DJ}$. Un point $P$ de $d$ est caractérisé par

$$
\overrightarrow{FP}=t\overrightarrow{DJ}
$$

En utilisant les coordonnées de $F$ et de $\overrightarrow{DJ}$, on obtient la représentation suivante, où $t$ parcourt $\mathbb R$.

$$
\boxed{\begin{cases}
x=1+2t\\
y=-t\\
z=1+t
\end{cases}}
$$

### Q6

> [!INDICATION]
> **(a)** Le point recherché appartient à la droite et au plan. Substituer les trois expressions en $t$ dans l’équation cartésienne du plan.

> [!INDICATION]
> **(b)** La représentation paramétrique donne le déplacement de $F$ jusqu’à $L$ comme multiple d’un vecteur connu. Utiliser sa norme et la valeur absolue du paramètre.

> [!INDICATION]
> **(c)** Reprendre le volume de la question 1 en choisissant cette fois le triangle $IGB$ comme base. Relier la hauteur à la longueur calculée en (b).

#### Solution

**(a)** Dans cette question, $L$ désigne le projeté orthogonal de $F$ sur $(BIG)$. Puisque $L$ est sur $d$, ses coordonnées ont la forme donnée en Q5. Puisque $L$ est aussi dans le plan, ces coordonnées vérifient l’équation de Q4. On obtient

$$
2(1+2t)+t+(1+t)-2=0
$$

$$
6t+1=0
$$

L’unique valeur de $t$ est $-\frac16$. Le remplacement dans les trois coordonnées donne

$$
\boxed{L\left(\frac23\,;\frac16\,;\frac56\right)}
$$

**(b)** Le déplacement de $F$ vers $L$ est donné par

$$
\overrightarrow{FL}=-\frac16\,\overrightarrow{DJ}
$$

La norme d’un vecteur multiplié par un réel est multipliée par la valeur absolue de ce réel. Dans le repère orthonormé,

$$
\|\overrightarrow{DJ}\|=\sqrt{2^2+(-1)^2+1^2}
$$

On en déduit

$$
\boxed{FL=\frac{\sqrt6}{6}\ \text{d’unité de longueur}}
$$

**(c)** Avec $IGB$ pour base, le sommet opposé est $F$. Comme $(FL)$ est perpendiculaire au plan de $IGB$, la hauteur correspondante est $FL$. On isole l’aire dans la formule du volume.

$$
\mathcal A(IGB)=\frac{3V_{FIGB}}{FL}
$$

$$
\mathcal A(IGB)=\frac{3\times \frac{1}{12}}{\frac{\sqrt6}{6}}
$$

En simplifiant, on obtient

$$
\boxed{\mathcal A(IGB)=\frac{\sqrt6}{4}\ \text{d’unité d’aire}}
$$

> [!METHODE]
> Pour obtenir l’aire d’une face d’un tétraèdre, calculer le volume à l’aide d’une base simple, puis exprimer ce même volume avec la face recherchée et la hauteur qui lui correspond.

## Exercice 2 (6 points) — Partie A — Étude d’une fonction auxiliaire

Les limites et les variations de $g$ permettent de trouver son minimum. Sa positivité donnera le domaine de définition de $f$ et permettra de comparer les signes de $f'$ et $g'$.

### Q1

> [!INDICATION]
> Partir de la limite de l’exponentielle en $-\infty$. Examiner aussi la limite de $2x$ lorsque $x$ tend vers $-\infty$.

#### Solution

Quand $x$ tend vers $-\infty$, $2x$ tend aussi vers $-\infty$. La limite de $e^x$ et celle de $e^{2x}$ valent donc toutes deux zéro. Le seul terme constant dans $g(x)$ est $1$, d’où

$$
\boxed{\lim_{x\to-\infty}g(x)=1}
$$

### Q2

> [!INDICATION]
> Écrire les deux premiers termes de $g(x)$ en mettant $e^x$ en facteur. Examiner séparément les limites des deux facteurs.

#### Solution

À partir de $e^{2x}=(e^x)^2$, on obtient

$$
g(x)=e^x(e^x-1)+1
$$

En $+\infty$, le premier facteur $e^x$ tend vers $+\infty$. Le second facteur $e^x-1$ tend lui aussi vers $+\infty$ et est positif pour $x>0$. Le produit tend donc vers $+\infty$. L’ajout de $1$ conserve cette limite.

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

### Q3

> [!INDICATION]
> Appliquer la règle de dérivation de l’exponentielle composée au terme $e^{2x}$. Factoriser ensuite les termes de la dérivée.

#### Solution

Pour une fonction dérivable $u$, la dérivée de $e^u$ est $u'e^u$. Avec $u(x)=2x$, le facteur $u'(x)$ vaut $2$. La dérivée du terme constant vaut zéro.

$$
g'(x)=2e^{2x}-e^x
$$

Pour tout réel $x$, on peut donc factoriser par $e^x$.

$$
\boxed{g'(x)=e^x(2e^x-1)}
$$

### Q4

> [!INDICATION]
> Repérer le facteur qui fixe le signe de la dérivée. Comparer $e^x$ au nombre pour lequel ce facteur s’annule.

> [!INDICATION]
> Pour calculer la valeur au point critique, utiliser directement la valeur de $e^x$ à ce point. Reporter aussi les deux limites dans le tableau.

#### Solution

Le facteur $e^x$ est strictement positif. Le signe de $g'(x)$ est donc celui de $2e^x-1$. Ce second facteur s’annule lorsque

$$
e^x=\frac12
$$

Le logarithme donne $x=-\ln 2$. L’exponentielle est strictement croissante, donc $g'(x)$ est négative avant $-\ln 2$ et positive après. La fonction $g$ est strictement décroissante sur $]-\infty\,;-\ln 2]$, puis strictement croissante sur $[-\ln 2\,;+\infty[$.

À l’abscisse $-\ln 2$, le terme $e^x$ vaut $\frac12$ et le terme $e^{2x}$ vaut $\frac14$. Ainsi,

$$
g(-\ln 2)=\frac14-\frac12+1
$$

| $x$ | $-\infty$ | | $-\ln 2$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $g'(x)$ | | $-$ | $0$ | $+$ | |
| Variations de $g$ | $1$ | $\searrow$ | $\frac34$ | $\nearrow$ | $+\infty$ |

**Le minimum de $g$ est $\frac34$, atteint en $-\ln 2$.**

### Q5

> [!INDICATION]
> Relever la plus petite valeur de $g$ dans le tableau et la comparer à zéro.

#### Solution

Le tableau donne une borne valable pour toutes les valeurs de $x$.

$$
g(x)\geq\frac34
$$

Comme cette borne est strictement positive, **$g(x)>0$ pour tout réel $x$**.

### Q6

> [!INDICATION]
> Avec $X=e^x$, reconnaître un polynôme du second degré. Faire apparaître le carré d’une expression du premier degré.

#### Solution

En posant $X=e^x$, on peut écrire $g(x)=X^2-X+1$. Pour mettre ce polynôme sous forme canonique, on choisit le carré $(X-\frac12)^2$, dont le développement donne le terme linéaire $-X$. Il reste à ajuster le terme constant.

$$
X^2-X+1=\left(X-\frac12\right)^2+\frac34
$$

Le carré est positif ou nul et la constante est strictement positive. Cela vaut en particulier pour tout $X=e^x$. **On retrouve la stricte positivité de $g$ sur $\mathbb R$.**

## Exercice 2 — Partie B

Le logarithme est défini et dérivable sur les réels strictement positifs. Sa dérivée en $t$ vaut $1/t$. La partie A permet donc de l’appliquer à $g$ en tout point du domaine.

### Q1

> [!INDICATION]
> Identifier l’argument du logarithme et vérifier qu’il satisfait la condition de définition en tout réel $x$.

#### Solution

On a $f(x)=\ln(g(x))$. Cette expression a un sens dès que $g(x)>0$. La partie A établit cette inégalité pour tout réel $x$. **Le domaine de définition de $f$ est donc $\mathbb R$.**

### Q2

> [!INDICATION]
> Dans la règle de dérivation d’une composée, repérer la fonction intérieure et évaluer la dérivée du logarithme en sa valeur.

#### Solution

La fonction intérieure $g$ est dérivable sur $\mathbb R$ et prend ses valeurs dans $]0\,;+\infty[$. La règle de dérivation de la composée donne

$$
f'(x)=(\ln)'(g(x))\,g'(x)
$$

Puisque la dérivée du logarithme en un réel strictement positif $t$ vaut $1/t$, on obtient, pour tout réel $x$,

$$
\boxed{f'(x)=\frac{g'(x)}{g(x)}}
$$

### Q3

> [!INDICATION]
> Pour écrire la tangente, calculer l’ordonnée du point de contact et le nombre dérivé à son abscisse.

#### Solution

Au point d’abscisse $a$, l’équation de la tangente est

$$
y=f(a)+f'(a)(x-a)
$$

Ici $g(0)=1$ et $g'(0)=1$, par les expressions de $g$ et $g'$. Ainsi $f(0)=\ln(1)$, qui vaut zéro. Le quotient $g'(0)/g(0)$ donne $f'(0)=1$. L’équation de la tangente est donc

$$
\boxed{y=x}
$$

### Q4

> [!INDICATION]
> Examiner le signe du dénominateur dans l’expression de $f'$, puis reprendre le tableau de signes de $g'$.

#### Solution

Puisque $g$ est strictement positive, $f'$ a en chaque point le signe de son numérateur $g'$. La dérivée $f'$ s’annule en $-\ln 2$ et elle est strictement positive pour $x>-\ln 2$. **Par le lien entre le signe de la dérivée et les variations, $f$ est strictement croissante sur $[-\ln 2\,;+\infty[$.** La continuité à la borne permet d’inclure $-\ln 2$ dans cet intervalle.

### Q5

> [!INDICATION]
> Pour établir l’existence, comparer $2$ à la valeur de $f$ à la borne gauche puis à sa limite à droite. Repérer ensuite la propriété qui garantit l’unicité.

> [!INDICATION]
> Pour le calcul numérique, l’équation peut d’abord être écrite sans logarithme. Réutiliser la forme canonique de la partie A pour isoler l’exponentielle.

#### Solution

La fonction $f$ est continue sur $[-\ln 2\,;+\infty[$. À gauche, on a

$$
f(-\ln 2)=\ln\left(\frac34\right)
$$

Cette valeur est négative. À droite, puisque $g(x)$ tend vers $+\infty$ et que le logarithme tend vers $+\infty$ en $+\infty$, on obtient

$$
\lim_{x\to+\infty} f(x)=+\infty
$$

Il existe un réel $b>-\ln 2$ pour lequel $f(b)>2$. Le théorème des valeurs intermédiaires sur le segment $[-\ln 2\,;b]$ donne l’existence d’une solution. La stricte croissance de $f$ assure que cette solution, notée $\alpha$, est unique sur $[-\ln 2\,;+\infty[$.

Pour la calculer, on applique l’exponentielle à l’équation $f(\alpha)=2$. La forme canonique trouvée en partie A donne

$$
\left(e^\alpha-\frac12\right)^2=e^2-\frac34
$$

Comme $\alpha\geq-\ln 2$, on sait que $e^\alpha-\frac12\geq 0$. On prend la racine carrée positive avant d’appliquer le logarithme.

$$
\alpha=\ln\left(\frac12+\sqrt{e^2-\frac34}\right)
$$

La calculatrice donne environ $1{,}12384$. À $10^{-2}$ près,

$$
\boxed{\alpha\approx 1{,}12}
$$

> [!METHODE]
> Pour une équation de la forme $f(x)=k$, la continuité et un encadrement de $k$ donnent l’existence par le théorème des valeurs intermédiaires. La stricte monotonie assure qu’il y a au plus une solution sur l’intervalle considéré.

## Exercice 2 — Partie C

Les repères de cette partie correspondent aux trois conjectures de l’élève. Chacune se vérifie avec les résultats de la partie B.

### Q1

> [!INDICATION]
> Distinguer ce que l’élève affirme sur l’existence d’une solution et ce que la partie B établit sur un intervalle précis.

#### Solution

**La conjecture 1 est vraie.** La partie B montre que $f(x)=2$ a une solution sur $[-\ln 2\,;+\infty[$. L’existence de cette solution suffit à établir qu’il y en a au moins une sur $\mathbb R$.

### Q2

> [!INDICATION]
> Comparer la borne proposée avec celle trouvée dans l’étude du signe de la dérivée. Examiner jusqu’où on peut étendre l’intervalle vers la gauche.

#### Solution

**La conjecture 2 est fausse.** À gauche de $-\ln 2$, la dérivée est strictement négative, car $g'$ est négative et $g$ positive. La fonction y est strictement décroissante. En partie B, on a établi que $f$ est strictement croissante sur $[-\ln 2\,;+\infty[$. C’est donc le plus grand intervalle de croissance.

$$
-\ln 2\approx -0{,}693
$$

Cette abscisse est inférieure à $-0{,}5$. L’intervalle proposé se prolonge donc vers la gauche jusqu’à $-\ln 2$.

### Q3

> [!INDICATION]
> Comparer le coefficient directeur proposé avec le nombre dérivé calculé en zéro.

#### Solution

**La conjecture 3 est fausse.** La tangente passe par l’origine et son coefficient directeur vaut $f'(0)=1$. Son équation exacte est $y=x$.

## Exercice 3 (4 points)

Le nombre $v_n$ correspond au relevé à la fin du jour $n$, après l’ajout, et $v_0$ au relevé initial. La variation quotidienne combine une perte proportionnelle et un ajout constant. La récurrence, puis la formule explicite, donnent deux façons de calculer les relevés.

### Q1

> [!INDICATION]
> Convertir les masses initiale et ajoutée en nombres de noyaux. Entre deux relevés, déterminer la proportion de noyaux qui subsiste avant l’ajout.

#### Solution

**(a)** Le nombre initial s’obtient en multipliant la masse de l’échantillon par le nombre de noyaux par gramme.

$$
v_0=2\times 3\times10^{21}
$$

$$
\boxed{v_0=6\times10^{21}\ \text{noyaux}}
$$

**(b)** Entre les relevés $n$ et $n+1$, une proportion de $0{,}5\,\%$ disparaît, soit $0{,}005$ des noyaux du relevé $n$. La proportion restante est $0{,}995$. Le nombre qui subsiste est donc $0{,}995\,v_n$. L’ajout quotidien de $0{,}005$ gramme apporte

$$
0{,}005\times 3\times10^{21}=1{,}5\times10^{19}\ \text{noyaux}
$$

Le relevé suivant additionne ces deux contributions. Pour tout $n\in\mathbb N$,

$$
\boxed{v_{n+1}=0{,}995\,v_n+1{,}5\times10^{19}}
$$

### Q2

> [!INDICATION]
> **(a)** Vérifier la propriété en comparant $v_1$ et $v_0$. Pour l’hérédité, étudier comment la fonction qui donne un terme à partir du précédent agit sur un ordre entre deux termes.

> [!INDICATION]
> **(b)** Traduire chacune des deux inégalités en une propriété de la suite. Identifier le théorème qui les utilise ensemble.

#### Solution

**(a)** On veut démontrer $0\leq v_{n+1}\leq v_n$ pour tout $n\in\mathbb N$. Pour initialiser la récurrence, on calcule le premier relevé après celui du jour zéro.

$$
v_1=0{,}995\times 6\times10^{21}+1{,}5\times10^{19}
$$

$$
v_1=5{,}985\times10^{21}
$$

Cette valeur est positive et inférieure à $v_0$. Pour l’hérédité, supposons maintenant que $0\leq v_{n+1}\leq v_n$ pour un entier naturel $n$. On pose

$$
T(x)=0{,}995x+1{,}5\times10^{19}
$$

La fonction $T$ est croissante, car son coefficient directeur est positif. En appliquant $T$ à la comparaison entre $0$ et $v_{n+1}$, on obtient

$$
v_{n+2}\geq T(0)
$$

Or $T(0)>0$. En appliquant $T$ à la comparaison entre $v_{n+1}$ et $v_n$, on obtient

$$
v_{n+2}\leq v_{n+1}
$$

La propriété est héréditaire. **Par récurrence, $0\leq v_{n+1}\leq v_n$ pour tout $n\in\mathbb N$.**

**(b)** La comparaison de deux termes consécutifs prouve que la suite est décroissante. Tous les termes sont positifs ou nuls, y compris le terme initial, donc zéro est un minorant. Toute suite décroissante et minorée converge. **La suite $(v_n)$ est convergente.**

### Q3

> [!INDICATION]
> **(a)** Vérifier ce que devient $3\times10^{21}$ quand on lui applique la même relation que pour passer d’un relevé au suivant. Comparer ensuite les deux écarts successifs à cette valeur.

> [!INDICATION]
> **(b)** Calculer le terme initial de la suite géométrique, puis exprimer au rang $n$ le terme de la suite demandée.

> [!INDICATION]
> **(c)** Appliquer le résultat de cours sur la limite des puissances d’un réel strictement compris entre zéro et un. Interpréter la limite pour les relevés quotidiens.

#### Solution

**(a)** On note $s=3\times10^{21}$ et on reprend la fonction $T$ de la question précédente. Le nombre $s$ est un point fixe de $T$, car l’ajout quotidien vaut exactement $0{,}005s$.

$$
T(s)=s
$$

Pour tout entier naturel $n$, l’écart au relevé suivant est donc

$$
u_{n+1}=T(v_n)-T(s)
$$

Le terme constant de $T$ s’annule dans la différence. Il reste

$$
u_{n+1}=0{,}995(v_n-s)
$$

Ainsi $u_{n+1}=0{,}995\,u_n$ et **$(u_n)$ est géométrique de raison $0{,}995$**.

**(b)** Le premier terme vaut

$$
u_0=6\times10^{21}-3\times10^{21}
$$

Une suite géométrique de raison $q$ de premier terme $u_0$ vérifie $u_n=u_0q^n$. Ici,

$$
u_n=3\times10^{21}(0{,}995)^n
$$

En rétablissant la valeur de référence $s$, on obtient

$$
\boxed{v_n=3\times10^{21}\bigl((0{,}995)^n+1\bigr)}
$$

**(c)** Comme $0{,}995$ est strictement compris entre zéro et un, $(0{,}995)^n$ tend vers zéro. Il vient

$$
\boxed{\lim_{n\to+\infty}v_n=3\times10^{21}}
$$

**Au fil des jours, le nombre de noyaux mesuré après l’ajout se rapproche de $3\times10^{21}$.** Cette valeur correspond au nombre de noyaux présents dans un gramme de polonium selon les données de l’exercice.

### Q4

> [!INDICATION]
> Partir de l’expression explicite de $v_n$ et isoler la puissance. Appliquer ensuite le logarithme.

> [!INDICATION]
> Regarder le signe du coefficient de $n$ avant de diviser. Choisir ensuite le premier entier qui satisfait l’inégalité stricte.

#### Solution

On cherche le premier entier $n$ tel que $v_n<4{,}5\times10^{21}$. En divisant par $3\times10^{21}$ puis en soustrayant $1$, on obtient la condition équivalente

$$
(0{,}995)^n<\frac12
$$

Le logarithme est strictement croissant. Son application aux deux membres donne

$$
n\ln(0{,}995)<\ln\left(\frac12\right)
$$

Puisque $0{,}995\in]0\,;1[$, son logarithme est négatif. La division renverse le sens de l’inégalité.

$$
n>\frac{\ln(\frac12)}{\ln(0{,}995)}
$$

Le quotient vaut environ $138{,}28257$. Le plus petit entier qui lui est strictement supérieur est $139$. À titre de vérification, on trouve $v_{138}\approx 4{,}5021\times10^{21}$ et $v_{139}\approx 4{,}4946\times10^{21}$. **Le premier relevé sous le seuil a lieu au bout de 139 jours.**

### Q5

> [!INDICATION]
> **(a)** Repérer ce que contient `V` à l’entrée du tour d’indice `k`. Écrire le terme suivant à l’aide de la récurrence puis à l’aide de la formule explicite.

> [!INDICATION]
> **(b)** Indiquer l’indice du dernier relevé figurant dans la liste renvoyée. Convertir la durée d’étude en jours.

#### Solution

**(a)** La liste contient déjà $v_0$ au moment où la boucle commence. À l’entrée du tour d’indice `k`, `V` contient $v_k$. La ligne 5 affecte à `V` la valeur $v_{k+1}$, et la ligne 6 ajoute cette valeur à la liste. En utilisant la récurrence, la ligne 5 s’écrit

```python
V = 0.995 * V + 1.5 * 10**19
```

En utilisant la formule explicite au rang $k+1$, elle s’écrit

```python
V = 3 * 10**21 * (0.995 ** (k + 1) + 1)
```

**(b)** La boucle ajoute un relevé par jour, pour un total de $n$ ajouts. La liste contient donc $n+1$ valeurs, du relevé initial $v_0$ au relevé $v_n$. La durée étudiée vaut

$$
52\times 7=364\ \text{jours}
$$

**La commande est `noyaux(364)`.** La liste contient $365$ valeurs en comptant la valeur initiale.

## Exercice 4 (5 points)

Sur la copie, le QCM demande une seule réponse par question. Pour vérifier les choix, on peut compter les termes concernés. Dans un tirage uniforme, chaque terme a la même probabilité et le nombre d’issues favorables se rapporte à la taille de la liste.

### Q1

> [!INDICATION]
> Calculer le nombre de pas de longueur $3$ entre le premier et le dernier terme. Relier ce nombre au nombre de termes.

#### Solution

En partant de l’indice zéro, le terme d’indice $k$ est $7+3k$. L’indice $k$ du dernier terme vérifie

$$
7+3k=2023
$$

On obtient $k=672$. Il y a donc $672$ pas et $673$ termes, car la liste compte aussi le terme d’indice zéro. **Réponse B, $673$.**

### Q2

> [!INDICATION]
> Observer ce que l’ajout de $3$ fait à la parité. Examiner le dernier terme avant de diviser le nombre d’issues favorables par le nombre total.

#### Solution

Le premier terme, $7$, est impair. Chaque pas ajoute un nombre impair et inverse la parité. Les $672$ premiers termes forment donc $336$ paires successives, avec un nombre pair dans chaque paire. Le dernier terme, $2023$, est impair. Il y a $336$ nombres pairs sur $673$ termes. **Réponse C, $\frac{336}{673}$.**

### Q3

> [!INDICATION]
> Traduire « multiple de $4$ ayant $6$ comme chiffre des unités » en combinant les deux événements définis par l’énoncé.

#### Solution

Les deux critères doivent être satisfaits par le même nombre. L’événement est donc $A\cap B$. L’énoncé fournit directement sa probabilité. **Réponse B, $\frac{34}{673}$.**

### Q4

> [!INDICATION]
> Dans $P_B(A)$, l’événement écrit en indice détermine l’ensemble dans lequel on compte. Identifier le numérateur et le dénominateur de la probabilité conditionnelle.

> [!INDICATION]
> Repérer le premier terme dont le chiffre des unités est $6$. Deux tels termes diffèrent à la fois d’un multiple de $10$ et d’un multiple de $3$.

#### Solution

Puisqu’on conditionne par $B$, on se restreint aux nombres qui se terminent par $6$. Le premier est $16$. L’écart positif minimal entre deux de ces termes est $30$, le plus petit nombre positif à la fois multiple de $3$ et de $10$. Le dernier est $1996$, car $2026$ dépasse la borne de la liste.

$$
\frac{1996-16}{30}+1=67
$$

On a donc $P(B)=\frac{67}{673}$. L’arbre du sujet permet aussi de vérifier ce total. Il donne $P(A)=\frac{168}{673}$, donc la branche vers $\overline A$ a pour poids $\frac{505}{673}$. La branche de $\overline A$ vers $B$ a pour poids $\frac{33}{505}$. Leur produit vaut $\frac{33}{673}$ et représente $P(\overline A\cap B)$. En ajoutant le poids de $A\cap B$, on retrouve $P(B)=\frac{67}{673}$.

Par définition de la probabilité conditionnelle,

$$
P_B(A)=\frac{P(A\cap B)}{P(B)}
$$

$$
P_B(A)=\frac{\frac{34}{673}}{\frac{67}{673}}
$$

**Réponse D, $\frac{34}{67}$.**

### Q5

> [!INDICATION]
> Reformuler « aucun » en précisant l’événement à réaliser à chacun des dix tirages. Utiliser ensuite l’effet de la remise sur les probabilités.

#### Solution

À chaque tirage, l’événement favorable est $\overline A$. Les multiples de $4$ de la liste commencent à $16$. Deux tels termes diffèrent d’un multiple de $3$ et de $4$. Le plus petit écart positif possible est $12$, et le dernier terme correspondant est $2020$. On compte

$$
\frac{2020-16}{12}+1=168
$$

La probabilité de $\overline A$ pour un tirage est donc

$$
P(\overline A)=\frac{673-168}{673}
$$

Comme chaque tirage est effectué avec remise, les dix tirages sont indépendants et la probabilité de $\overline A$ est la même à chaque fois. La probabilité de réaliser $\overline A$ dix fois est **la réponse A**.

$$
\boxed{\left(\frac{505}{673}\right)^{10}}
$$

> [!METHODE]
> Dans un calcul sur des tirages indépendants, « aucun succès » demande un échec à chaque tirage. Pour « au moins un succès », on prend le complément de l’événement « aucun succès ».

## Bilan

- **Géométrie dans l’espace.** Justifier une normale avec deux produits scalaires et la non-colinéarité. Pour obtenir un projeté orthogonal, combiner une équation de plan et la représentation de sa perpendiculaire.
- **Analyse.** Vérifier le domaine du logarithme avant de dériver. Utiliser la continuité pour l’existence d’une solution et la stricte monotonie pour l’unicité. Pour juger un intervalle de variations, contrôler aussi les variations au-delà de sa borne.
- **Suites.** Dans une relation affine, l’écart à un point fixe suit une relation géométrique. Pour déterminer un seuil entier, surveiller le signe du logarithme par lequel on divise. Dans une boucle, préciser l’indice stocké avant et après chaque mise à jour.
- **Probabilités.** Pour compter les termes d’une progression, inclure le premier terme en plus des pas. Dans une probabilité conditionnelle, identifier la population imposée par la condition avant de compter les issues favorables.
