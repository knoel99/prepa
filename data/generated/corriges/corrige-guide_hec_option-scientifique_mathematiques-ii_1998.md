# HEC Option scientifique — Mathématiques II 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

**Quelle répartition du capital donne le rendement le moins variable ?** Le gestionnaire ne cherche pas le plus grand rendement moyen. Son critère est la variance de la somme pondérée des rendements ; ses contraintes sont la positivité des poids et l’investissement de tout le capital. Un poids nul est autorisé : un actif proposé peut donc être absent du portefeuille optimal.

- **Préliminaire** : programmer le calcul d’une variance et montrer que le problème possède une solution.
- **Partie 1** : optimiser un trinôme sur un segment, puis distinguer deux lois de rendement ayant pourtant mêmes moyennes et variances.
- **Partie 2** : minimiser une fonction de deux variables sur un triangle. La distinction entre intérieur et bord est décisive.
- **Partie 3** : exploiter la symétrie des covariances, puis calculer une probabilité discrète pour une somme de variables géométriques.
- **Partie 4** : interpréter la variance comme une forme quadratique et prouver l’unicité à l’aide d’un produit scalaire.

**Organisation des quatre heures, sans calculatrice.** On peut consacrer 20 minutes au préliminaire, 65 à la partie 1, 45 à chacune des trois autres parties, et garder 20 minutes de vérification. Les calculs de moments et la symétrie de la matrice de covariance sont abordables indépendamment de la convolution ou de la preuve finale. Les numéros en gras dans les solutions sont ceux du sujet.

## Préliminaire

On note $Q=(x_1,\ldots,x_n)$ le portefeuille et $R$ son rendement. Le même fait sert aux deux questions : quand les covariances des actifs sont connues, la variance de $R$ est un polynôme en les poids.

### Q1
> [!INDICATION]
> Développer la covariance du rendement avec lui-même. Comment parcourir les couples d’indices sans oublier la diagonale ?

#### Solution

**1)** La case `A[i,i]` contient $V(R_i)$. Si l’on parcourt seulement les cases `A[i,j]` avec $j>i$, il faut doubler leur contribution : dans le développement de la variance, les couples $(i,j)$ et $(j,i)$ donnent le même terme. Cela traduit la formule
$$V(R)=\sum_{i=1}^n x_i^2V(R_i)+2\sum_{1\leq i<j\leq n}x_ix_j\operatorname{cov}(R_i,R_j).$$

```pascal
function V(Q: Tub): real;
var
  i, j: integer;
  s: real;
begin
  s := 0.0;
  for i := 1 to n do
  begin
    s := s + Q[i] * Q[i] * A[i,i];
    for j := i + 1 to n do
      s := s + 2 * Q[i] * Q[j] * A[i,j]
  end;
  V := s
end;
```

Lorsque `i = n`, la boucle intérieure ne s’exécute pas. Une autre écriture consiste à parcourir toute la matrice et à ajouter `Q[i] * A[i,j] * Q[j]` sans facteur $2$.

> [!PIEGE]
> Le facteur $2$ et le parcours du carré entier sont deux manières différentes de prendre en compte la symétrie. Les utiliser ensemble double les covariances à tort.

### Q2
> [!INDICATION]
> Le sujet donne la fermeture de $H$. Quelle autre propriété de cet ensemble permet d’appliquer le théorème des bornes atteintes ?

#### Solution

**2)** L’ensemble admissible est
$$H=\left\{(x_1,\ldots,x_n)\in[0,+\infty[^n:\ \sum_{i=1}^n x_i=1\right\}.$$
Il contient, par exemple, le portefeuille qui investit tout dans le premier actif. Pour chaque indice $i$, on a $1-x_i=\sum_{j\ne i}x_j\geq 0$. Ainsi tous les poids sont dans $[0,1]$ : $H$ est borné. Comme il est fermé dans l’espace de dimension finie $\mathbb R^n$, il est compact.

La fonction $F$ est continue sur $\mathbb R^n$ puisqu’elle est polynomiale. Le théorème des bornes atteintes assure **l’existence d’un portefeuille de variance minimale**. À ce stade, on ne connaît ni ses coordonnées ni son unicité.

## Partie 1

Avec deux actifs, fixer le premier poids $a$ fixe automatiquement le second, $1-a$. On optimise donc sur le segment $[0,1]$. Pour les calculs de loi qui suivent, il faudra en revanche préciser la distribution des rendements.

### Q3
> [!INDICATION]
> Exploiter le fait que la variance de toute combinaison linéaire de $X$ et $Y$ est positive ou nulle.
>
> Pour obtenir deux bornes, on peut choisir deux combinaisons dont les termes de covariance ont des signes opposés.

#### Solution

**1)** Ici $X$ et $2Y$ ont la même variance, puisque $4V(Y)=12$. Formons leur somme et leur différence :
$$\begin{aligned}
V(X+2Y)&=24+4c,\\
V(X-2Y)&=24-4c.
\end{aligned}$$
La première variance impose $c\geq-6$, la seconde $c\leq 6$. D’où
$$\boxed{|c|\leq 6}$$

C’est aussi l’inégalité générale $|\operatorname{cov}(X,Y)|\leq\sqrt{V(X)V(Y)}$. L’intérêt de la première preuve est qu’elle exhibe la combinaison dont la variance peut s’annuler dans les cas extrêmes.

### Q4
> [!INDICATION]
> Écrire séparément les deux termes de variance et le terme de covariance avant de développer en puissances de $a$.

#### Solution

**2 a)** Dans $aX+(1-a)Y$, le premier terme a pour variance $12a^2$, et le second $3(1-a)^2$. Leur covariance est $a(1-a)c$. En tenant compte des deux termes croisés,
$$\begin{aligned}
V(R)&=12a^2+3(1-a)^2+2ca(1-a)\\
&=(15-2c)a^2+2(c-3)a+3.
\end{aligned}$$
On retrouve bien $V(Y)=3$ en $a=0$ et $V(X)=12$ en $a=1$. Ces deux valeurs serviront de bornes au tableau de variation.

### Q5
> [!INDICATION]
> Localiser le sommet du trinôme sur la droite réelle, puis vérifier s’il appartient au segment autorisé.

> [!INDICATION]
> Le coefficient dominant a un signe connu grâce à la question 1). Examiner le signe de la dérivée à gauche du segment.

#### Solution

**2 b)** La borne $c\leq 6$ implique $15-2c\geq 3$. La parabole est donc tournée vers le haut, et la dérivée
$$h'(a)=2(15-2c)a+2(c-3)$$
est strictement croissante. Elle s’annule en
$$a_*=\frac{3-c}{15-2c}.$$

**Si $-6\leq c<3$**, le numérateur de $a_*$ est positif. Celui de $1-a_*$, une fois écrit avec le même dénominateur, est $12-c>0$. Le sommet est donc intérieur au segment. La fonction décroît strictement sur $[0,a_*]$ puis croît strictement sur $[a_*,1]$. En complétant le carré, sa valeur au sommet est
$$h(a_*)=3-\frac{(3-c)^2}{15-2c}=\frac{36-c^2}{15-2c}.$$
Le portefeuille correspondant est unique :
$$\boxed{Q_*=\left(\frac{3-c}{15-2c},\frac{12-c}{15-2c}\right)}$$

**Si $3\leq c\leq 6$**, le sommet est à gauche du segment ou en son extrémité gauche. La dérivée est strictement positive pour $a>0$. Même pour $c=3$, où $h'(0)=0$, la fonction est strictement croissante sur $[0,1]$, de $3$ à $12$. Le portefeuille unique est cette fois
$$\boxed{Q_*=(0,1),\qquad V_{\min}=3}$$

> [!METHODE]
> Pour un trinôme strictement convexe, le sommet donne le minimum sur la droite réelle. Sur un segment, si le sommet est extérieur, c’est l’extrémité la plus proche du sommet qui minimise le trinôme.

### Q6
> [!INDICATION]
> Reprendre la combinaison utilisée pour la borne inférieure de $c$. Que signifie une variance nulle pour la variable elle-même ?

#### Solution

**3 a)** Pour $c=-6$, la somme $X+2Y$ a une variance nulle. Pour en faire un rendement de portefeuille, il faut ramener la somme de ses coefficients à $1$, donc diviser par $3$. On trouve
$$\boxed{R=\frac{X+2Y}{3},\qquad Q_*=(1/3,\,2/3)}$$
La variance est **nulle**, valeur nécessairement minimale ; l’unicité a été démontrée au 2 b). Comme $E((R-E(R))^2)=0$ et que le carré est positif ou nul, $R=E(R)$ presque sûrement.

> [!PIEGE]
> Un rendement sans fluctuation n’est pas un rendement nul. Sa valeur constante dépend des moyennes de $X$ et de $Y$, non fournies dans cette question.

### Q7
> [!INDICATION]
> Traduire l’indépendance en une information sur le moment mixte $E(XY)$, puis utiliser l’expression du poids optimal.

#### Solution

**3 b)** Par indépendance, $E(XY)=E(X)E(Y)$, donc $c=0$. Le sommet du trinôme est en $a_*=3/15$. Il faut donner les **deux** proportions :
$$\boxed{Q_*=(1/5,\,4/5)}$$
Le rendement associé est $(X+4Y)/5$. Sa variance est
$$V(R)=\frac{12}{25}+\frac{16\times 3}{25}=\frac{12}{5}.$$
Elle est inférieure à $3$ : bien que $X$ soit l’actif le plus variable, en inclure une petite proportion diminue ici la variance par rapport au placement intégral en $Y$.

### Q8
> [!INDICATION]
> Reconnaître la loi d’une combinaison linéaire de normales indépendantes. Pour utiliser la table, centrer le seuil puis diviser par l’écart-type, non par la variance.

#### Solution

**4)** Pour un premier poids $a$, le rendement gaussien a pour espérance $6a+3(1-a)$ et pour variance $12a^2+3(1-a)^2$. Au portefeuille $(1/5,4/5)$, cela donne
$$\begin{aligned}
E(R)&=18/5,\\
V(R)&=12/5.
\end{aligned}$$
La stabilité de la loi normale pour une somme de normales indépendantes permet alors de conclure :
$$\boxed{R\sim\mathcal N(18/5,\,12/5)}$$
La variable $(R-18/5)/\sqrt{12/5}$ suit la loi normale centrée réduite. Comme $4-18/5=2/5$, le seuil correspondant est $1/\sqrt{15}$. La table donne la probabilité à **gauche** de ce seuil ; on veut la probabilité à droite :
$$\boxed{P(R\geq 4)=1-\Phi(1/\sqrt{15})\simeq 0{,}40}$$
Le seuil $4$ étant supérieur à la moyenne, une réponse supérieure à $1/2$ aurait été incompatible avec la symétrie gaussienne.

### Q9
> [!INDICATION]
> Revoir les formules des deux premiers moments d’une variable uniforme sur un intervalle commençant en zéro.

#### Solution

**5 a)** Si $U$ est uniforme sur $[0,b]$, intégrer $u/b$ puis $u^2/b$ entre $0$ et $b$ donne $E(U)=b/2$ et $E(U^2)=b^2/3$. En retranchant le carré de la moyenne, on obtient $V(U)=b^2/12$. Les résultats sont donc :

| Variable | Espérance | Variance |
|---|---:|---:|
| $X$, uniforme sur $[0,12]$ | $6$ | $12$ |
| $Y$, uniforme sur $[0,6]$ | $3$ | $3$ |

Le changement de modèle par rapport à la question 4) n’a modifié ni ces moments ni l’indépendance. Il n’a donc pas modifié le portefeuille de variance minimale.

### Q10
> [!INDICATION]
> Commencer par le support et la densité de $4Y$. Pour la somme, écrire la convolution en intégrant par rapport à la valeur $u$ de $X$.

> [!INDICATION]
> L’intégrande est constant là où il est non nul. Il suffit de trouver pour quels $u$ les deux conditions sur $u$ et sur $s-u$ sont vérifiées à la fois.

#### Solution

**5 b)** Pour $0\leq t\leq 24$, on a $P(4Y\leq t)=P(Y\leq t/4)=t/24$. La fonction de répartition vaut $0$ à gauche de cet intervalle et $1$ à droite. Ainsi **$4Y$ est uniforme sur $[0,24]$**.

L’indépendance de $X$ et de $Y$ entraîne celle de $X$ et de $4Y$. Pour $S=X+4Y$, la convolution donne la densité
$$g(s)=\frac{1}{288}\int_{\mathbb R}\mathbf 1_{[0,12]}(u)\,\mathbf 1_{[0,24]}(s-u)\,du.$$
La deuxième indicatrice impose $s-24\leq u\leq s$. Il reste à mesurer le recouvrement de cet intervalle avec $[0,12]$ :

| Valeur de $s$ | Intervalle utile pour $u$ | Densité $g(s)$ |
|---|---|---|
| $s<0$ ou $s>36$ | vide | $0$ |
| $0\leq s\leq 12$ | $[0,s]$ | $s/288$ |
| $12\leq s\leq 24$ | $[0,12]$ | $1/24$ |
| $24\leq s\leq 36$ | $[s-24,12]$ | $(36-s)/288$ |

Les expressions coïncident aux jonctions. Le graphe est un trapèze dont le plateau va de $12$ à $24$ à la hauteur $1/24$ ; les parties à gauche de $0$ et à droite de $36$ sont sur l’axe horizontal.

```text
g(s)
1/24 |           +-----------+
     |       /                   \
     |   /                           \
   0 +-----------+-----------+-----------+---- s
     0          12          24          36
```

> [!METHODE]
> La somme de deux uniformes indépendantes n’a pas nécessairement une densité triangulaire. Quand les intervalles ont des longueurs différentes, le plus petit reste un temps entièrement recouvert : c’est l’origine du plateau.

### Q11
> [!INDICATION]
> La densité tracée n’est pas celle de $R$. Transformer d’abord le seuil, puis lire une aire sur le trapèze.

#### Solution

**5 c)** La relation $R=S/5$ donne
$$\{R\geq 4\}=\{S\geq 20\}.$$
De $20$ à $24$, le rectangle a pour aire $4/24$. De $24$ à $36$, le triangle a pour aire la moitié de $12/24$. Leur somme vaut
$$\boxed{P(R\geq 4)=\frac16+\frac14=\frac5{12}}$$
Cette probabilité est proche de la réponse gaussienne, mais ne lui est pas égale : une probabilité de dépassement ne se déduit généralement pas des seuls moyenne et écart-type.

## Partie 2

Trois poids de somme $1$ ne donnent que deux paramètres libres. Le problème est de conserver, lors de l’élimination du troisième poids, **toutes** les contraintes de positivité.

### Q12
> [!INDICATION]
> Développer d’abord la variance en gardant les trois poids. N’en éliminer un qu’ensuite, en traduisant aussi l’inégalité qu’il doit vérifier.

#### Solution

**1)** Les trois termes de variance font intervenir les carrés des poids ; chaque paire d’actifs fournit deux fois sa covariance multipliée par le produit de ses poids. Cela donne
$$V(R)=2x^2+6y^2+6z^2-2xy+4xz+2yz.$$
En remplaçant $z$ par $1-x-y$ et en regroupant les termes,
$$V(R)=4x^2+10y^2+4xy-8x-10y+6=f(x,y).$$

Le point $(x,y)$ représente un portefeuille si et seulement si $x\geq 0$, $y\geq 0$ et $1-x-y\geq 0$. Le domaine $K$ est donc la partie du premier quadrant située **sous la droite $x+y=1$, bords compris**. Chacun de ses points donne un seul portefeuille, $(x,y,1-x-y)$.

```text
y
1 +
  |\
  |:\
  |::\
0 +---+---- x
  0   1
```

Les trois sommets représentent les placements dans un seul actif. Sur chaque côté, un poids est nul. Minimiser $f$ sur ce triangle est donc exactement le problème du gestionnaire.

### Q13
> [!INDICATION]
> Chercher le point critique sur le plan entier. Il reste ensuite à vérifier la nature de ce point, par la hessienne ou par une somme de carrés.

#### Solution

**2 a)** Le gradient et la hessienne sont
$$\nabla f(x,y)=\begin{pmatrix}8x+4y-8\\4x+20y-10\end{pmatrix},$$
$$\nabla^2 f(x,y)=\begin{pmatrix}8&4\\4&20\end{pmatrix}.$$
Le système du gradient nul se simplifie en $2x+y=2$ et $2x+10y=5$. La soustraction donne $9y=3$, puis $x=5/6$. Au point obtenu, la hessienne a un premier coefficient diagonal positif et un déterminant $8\times20-4^2=144>0$. Le point critique est donc un minimum local strict.

Ici on peut même certifier la valeur et le caractère global du minimum, sans autre théorème :
$$f(x,y)=1+(2x+y-2)^2+9(y-1/3)^2.$$
Les deux carrés sont simultanément nuls au seul point critique. Ainsi
$$\boxed{(x_0,y_0)=(5/6,\,1/3),\qquad f(x_0,y_0)=1}$$

### Q14
> [!INDICATION]
> Sur un ouvert, quelle condition nécessaire doit satisfaire un point de minimum ? Vérifier cette condition avant de chercher une valeur minimale.

#### Solution

**2 b)** Si $f$ atteignait un minimum sur $K_0$, elle aurait un minimum local du plan en ce point : l’ouverture de $K_0$ garantit qu’un petit disque autour du point reste admissible. Ses dérivées partielles y seraient donc nulles. Or l’unique point de gradient nul vérifie
$$x_0+y_0=\frac56+\frac13=\frac76>1.$$
Il correspondrait à un troisième poids $-1/6$, interdit. **Il n’y a donc aucun minimum sur $K_0$.**

> [!PIEGE]
> Cela n’exclut pas le minimum sur $K$ : au bord, on ne peut plus se déplacer dans toutes les directions. L’argument du gradient nul n’y est plus nécessaire.

### Q15
> [!INDICATION]
> Paramétrer chacun des trois côtés par un poids compris entre $0$ et $1$. Sur le côté oblique, il est possible de revenir directement à une variance à deux actifs.

#### Solution

**3 a)** Sur **$K_1$**, on annule $x$. Il reste
$$f(0,y)=10y^2-10y+6=10(y-1/2)^2+7/2.$$
Le minimum est **$7/2$ en $(0,1/2)$**.

Sur **$K_2$**, on annule $y$, d’où
$$f(x,0)=4x^2-8x+6=4(x-1)^2+2.$$
Le minimum est **$2$ en $(1,0)$**. Le fait qu’il s’agisse d’une extrémité ne pose pas de difficulté : le côté est fermé.

Sur **$K_3$**, le troisième actif disparaît, car $z=0$. Avec $y=1-x$ et $\operatorname{cov}(X,Y)=-1$, on obtient
$$\begin{aligned}
f(x,1-x)&=2x^2+6(1-x)^2-2x(1-x)\\
&=10x^2-14x+6\\
&=10(x-7/10)^2+11/10.
\end{aligned}$$
Le minimum est **$11/10$ en $(7/10,3/10)$**. Dans chacun des trois calculs, le carré affecté d’un coefficient strictement positif ne s’annule qu’en un paramètre de $[0,1]$ : chaque minimum annoncé est unique sur son côté.

### Q16
> [!INDICATION]
> Où le minimum dont l’existence est acquise peut-il encore se trouver ? Comparer des valeurs de $f$, puis restituer un triplet de poids.

#### Solution

**3 b)** Le triangle est la réunion de $K_0$ et de ses trois côtés. Aucun minimum n’est intérieur ; la comparaison à faire est donc
$$\frac{11}{10}<2<\frac72.$$
Seul le côté $K_3$ réalise la plus petite valeur, et il la réalise en un seul point. À ce point $x+y=1$, d’où $z=0$. La réponse dans les variables du gestionnaire est
$$\boxed{Q_*=(7/10,\,3/10,\,0),\qquad V(R_*)=11/10}$$

> [!METHODE]
> Sur un polygone fermé, chercher les points critiques intérieurs, puis minimiser sur chaque segment du bord, extrémités incluses. Comparer enfin tous les candidats admissibles, et non toutes les valeurs obtenues sur le plan entier.

## Partie 3

Lorsque les variances sont égales et les covariances entre actifs distincts également, le calcul peut être mené sans dérivée. Le bon repère consiste à mesurer l’écart de chacun des trois poids au partage égal du capital.

### Q17
> [!INDICATION]
> La variance de la somme des trois rendements fait apparaître toutes les covariances. Pour obtenir l’autre borne, essayer une différence de deux rendements.

#### Solution

**1 a)** Dans la variance de $X+Y+Z$, on compte trois variances égales à $1$ et trois paires non ordonnées d’actifs, chacune comptée deux fois. Ainsi
$$\boxed{V(X+Y+Z)=3+6c}$$
Le résultat doit être positif ou nul : c’est la borne $c\geq-1/2$. De même, $V(X-Y)=1+1-2c$ doit être positive ou nulle ; on obtient $c\leq 1$. Finalement,
$$\boxed{c\in[-1/2,1]}$$

La borne sur $|c|$ que l’on obtiendrait en examinant un seul couple ne suffirait pas pour la borne inférieure demandée : ici, le même $c$ doit convenir aux trois couples à la fois.

### Q18
> [!INDICATION]
> Partir de la variance et développer aussi $(x+y+z)^2$. On dispose ainsi de deux expressions faisant intervenir les mêmes produits croisés.

> [!INDICATION]
> Pour établir l’unicité, chercher un reste qui soit une somme de carrés des écarts au partage égal.

#### Solution

**1 b)** Posons $s_2=x^2+y^2+z^2$. L’identité $(x+y+z)^2=1$ donne $2(xy+xz+yz)=1-s_2$. En revenant à la variance,
$$V(R)=s_2+c(1-s_2).$$
Par ailleurs, le développement des trois carrés centrés et la contrainte de somme donnent
$$(x-1/3)^2+(y-1/3)^2+(z-1/3)^2=s_2-1/3.$$
On en déduit l’expression demandée :
$$\boxed{V(R)=\frac{1+2c}{3}+(1-c)\left[(x-1/3)^2+(y-1/3)^2+(z-1/3)^2\right]}$$

On sait que $c\leq 1$ et l’hypothèse exclut $c=1$. Le reste est donc positif, sauf si les trois écarts sont nuls. Le minimum **$(1+2c)/3$** est atteint uniquement pour le portefeuille **$(1/3,1/3,1/3)$**.

Le cas exclu explique pourquoi la symétrie seule n’aurait pas constitué une preuve d’unicité : si $c=1$, la variance est la même pour *tous* les portefeuilles.

### Q19
> [!INDICATION]
> Identifier le support de la géométrique utilisée. Pour les covariances, repérer la variable commune à chacune des paires de sommes.

#### Solution

**2 a)** La géométrique de paramètre $p$ sur $\{1,2,\ldots\}$ a pour moyenne $1/p$ et pour variance $(1-p)/p^2$. Ici $p=1/2$, donc $A,B,C$ ont chacune pour moyenne et pour variance $2$.

À partir de $X=B+C$, $Y=A+C+1$ et $Z=A+B+2$, on obtient :

| Rendement | Calcul de l’espérance | Espérance | Variance |
|---|---|---:|---:|
| $X$ | $2+2$ | $4$ | $4$ |
| $Y$ | $2+2+1$ | $5$ | $4$ |
| $Z$ | $2+2+2$ | $6$ | $4$ |

En effet, dans chaque somme les deux variables sont indépendantes et les constantes ne changent pas la variance. En revanche, les rendements ne sont pas indépendants. Par exemple,
$$\begin{aligned}
\operatorname{cov}(X,Y)
&=\operatorname{cov}(B+C,A+C)\\
&=\operatorname{cov}(B,A)+\operatorname{cov}(B,C)+\operatorname{cov}(C,A)+V(C)\\
&=2.
\end{aligned}$$
Pour $(X,Z)$, le terme qui subsiste est $V(B)$ et, pour $(Y,Z)$, c’est $V(A)$. **Les trois covariances entre rendements distincts valent donc $2$.**

### Q20
> [!INDICATION]
> Comment ramener les trois variances à celles du 1 b) sans changer le portefeuille qui minimise le risque ?

#### Solution

**2 b)** Divisons $X,Y,Z$ par $2$. Les nouvelles variances valent $4/4=1$ et les covariances entre variables distinctes valent $2/4=1/2$. Ce modèle relève du 1 b), avec $c=1/2$. Pour les mêmes poids, son rendement est $R/2$ ; minimiser $V(R/2)$ ou $V(R)$ revient au même, le facteur étant constant et strictement positif.

On retrouve **le partage égal**, qui est unique. En revenant à l’échelle initiale,
$$\boxed{Q_*=(1/3,\,1/3,\,1/3),\qquad V(R_*)=4\,\frac{1+2(1/2)}{3}=\frac83}$$
Les moyennes des trois actifs sont différentes mais n’interviennent pas dans ce choix : le critère fixé est exclusivement la variance.

### Q21
> [!INDICATION]
> Pour une somme géométrique fixée, tous les triplets ordonnés qui donnent cette somme ont la même probabilité. Reste à les compter.

> [!INDICATION]
> Écrire le rendement du portefeuille égalitaire en fonction de la somme $A+B+C$. Choisir entre sommer la queue de la loi et prendre un complément fini.

#### Solution

**2 c)** Notons $S=A+B+C$. La plus petite valeur possible est $3$. Pour des entiers strictement positifs $i,j,\ell$ de somme $k$, l’indépendance donne
$$P(A=i,B=j,C=\ell)=2^{-i}2^{-j}2^{-\ell}=2^{-k}.$$
Pour compter ces triplets, alignons $k$ unités. Deux coupures dans deux des $k-1$ espaces intérieurs déterminent trois blocs non vides, et leurs longueurs donnent le triplet dans l’ordre. Ainsi, pour tout entier $k\geq 3$,
$$\boxed{P(S=k)=\binom{k-1}{2}\,2^{-k}}$$
Toutes les autres valeurs ont une probabilité nulle.

Dans $X+Y+Z$, chacune des variables $A,B,C$ figure deux fois et les constantes totalisent $3$. Par conséquent $R=1+2S/3$. Dépasser ou atteindre $5$ signifie $S\geq 6$. Les seules valeurs à retrancher sont $3$, $4$ et $5$ :
$$\begin{aligned}
P(S=3)&=1/8,\\
P(S=4)&=3/16,\\
P(S=5)&=6/32.
\end{aligned}$$
Leur somme est $1/2$, d’où **$P(R\geq 5)=1/2$**.

> [!PIEGE]
> La loi est ici discrète : les rendements égaux à $5$ doivent être comptés. La moyenne du portefeuille vaut aussi $5$, mais cela ne suffit pas à établir la probabilité obtenue.

## Partie 4

On quitte les exemples numériques pour un nombre quelconque d’actifs. Il faut distinguer trois propriétés : la symétrie de la matrice de covariance, la positivité de sa forme quadratique, puis la positivité **stricte** lorsque la matrice est inversible.

### Q22
> [!INDICATION]
> Identifier le coefficient de chaque produit $x_ix_j$ dans la covariance de $T$ avec lui-même et dans le produit matriciel proposé.

#### Solution

**1)** Soit $U$ la colonne des coefficients $x_i$. Par bilinéarité,
$$\begin{aligned}
V(T)&=\operatorname{cov}\left(\sum_{i=1}^n x_iR_i,\sum_{j=1}^n x_jR_j\right)\\
&=\sum_{i=1}^n x_i\left(\sum_{j=1}^n M_{ij}x_j\right).
\end{aligned}$$
La parenthèse est la coordonnée d’indice $i$ de $MU$. La multiplication à gauche par $U^\top$ donne donc
$$\boxed{V(T)=U^\top M U}$$

Ce calcul est valable pour **toute** colonne réelle : les $x_i$ n’ont ici ni à être positifs ni à avoir pour somme $1$. Cette remarque permet d’appliquer l’identité à un vecteur propre quelconque.

### Q23
> [!INDICATION]
> Quel théorème de réduction utilise une symétrie et ne demande pas de calculer un polynôme caractéristique ?

#### Solution

**2 a)** Comme $\operatorname{cov}(R_i,R_j)=\operatorname{cov}(R_j,R_i)$, on a $M_{ij}=M_{ji}$ pour chaque paire. La matrice réelle $M$ est donc symétrique. Le théorème spectral assure l’existence d’une matrice orthogonale $P$ et d’une matrice diagonale réelle $D$ telles que
$$\boxed{M=PDP^\top}$$
Les colonnes de $P$ forment une base orthonormée de vecteurs propres. Cette conclusion ne requiert pas l’inversibilité de $M$.

### Q24
> [!INDICATION]
> Appliquer la formule de variance à un vecteur propre non nul. Quel facteur a un signe déjà connu ?

#### Solution

**2 b)** Soit $\lambda$ une valeur propre de $M$, et $U\ne 0$ un vecteur associé. En multipliant $MU=\lambda U$ à gauche par $U^\top$, on trouve
$$U^\top M U=\lambda U^\top U.$$
Le membre de gauche est une variance. Le facteur $U^\top U$ est la somme des carrés des coordonnées d’un vecteur non nul et est donc strictement positif. En divisant on obtient **$\lambda\geq 0$**.

> [!PIEGE]
> La positivité des valeurs propres ne signifie pas que toutes les entrées de $M$ sont positives. Une covariance hors de la diagonale peut très bien être négative.

### Q25
> [!INDICATION]
> Utiliser les coordonnées de $U$ dans la base orthonormée du 2 a). Qu’ajoute l’hypothèse d’inversibilité au résultat du 2 b) ?

#### Solution

**3 a)** L’inversibilité exclut la valeur propre $0$. Toutes les valeurs propres $\lambda_i$ sont donc strictement positives. Écrivons $W=P^\top U$ et notons $w_i$ ses coordonnées. On obtient
$$\begin{aligned}
U^\top M U&=W^\top D W\\
&=\sum_{i=1}^n\lambda_i w_i^2.
\end{aligned}$$
Si cette somme est nulle, chacun de ses termes, positif ou nul, est nul. Pour chaque $i$, la stricte positivité de $\lambda_i$ donne $w_i=0$. Il s’ensuit $W=0$, puis $U=PW=0$. Ainsi **la forme de variance est définie positive**.

### Q26
> [!INDICATION]
> Vérifier successivement les propriétés algébriques, puis la condition sur la valeur de la forme quand ses deux arguments sont égaux.

#### Solution

**3 b)** L’expression $\varphi(U,V)=U^\top M V$ est linéaire en $U$ à $V$ fixé et en $V$ à $U$ fixé. Elle est symétrique : le scalaire $U^\top M V$ est égal à sa transposée, soit $V^\top M^\top U$, et $M^\top=M$.

Enfin $\varphi(U,U)\geq 0$ puisque c’est une variance, et le 3 a) assure que l’égalité n’est possible que pour $U=0$. Les conditions d’un **produit scalaire réel** sont réunies. Sa norme est
$$\boxed{N(U)=\sqrt{\varphi(U,U)}=\sqrt{U^\top M U}}$$
Pour un portefeuille, la norme mesure donc l’écart-type du rendement, tandis que son carré mesure la variance.

### Q27
> [!INDICATION]
> Pour préparer l’unicité, comparer deux portefeuilles et leur milieu. Développer le carré de la norme du milieu : on cherche le terme qui rend l’inégalité stricte lorsque les vecteurs diffèrent.

#### Solution

**3 c)** Le texte exact du c) ne figure pas dans l’extraction. On peut établir la propriété intermédiaire utile au d) sans supposer d’autre donnée. Pour deux vecteurs $U,V$, le développement des carrés donne
$$\begin{aligned}
N(U+V)^2&=N(U)^2+2\varphi(U,V)+N(V)^2,\\
N(U-V)^2&=N(U)^2-2\varphi(U,V)+N(V)^2.
\end{aligned}$$
Additionnons ces relations, puis utilisons $N((U+V)/2)^2=N(U+V)^2/4$. Il vient
$$\boxed{N\left(\frac{U+V}{2}\right)^2=\frac{N(U)^2+N(V)^2}{2}-\frac{N(U-V)^2}{4}}$$

Pour $U\ne V$, on soustrait une quantité **strictement positive**. En particulier, si deux vecteurs distincts ont même norme, leur milieu a une norme strictement plus petite.

Une autre formulation utilise l’inégalité triangulaire stricte. Deux portefeuilles distincts ne peuvent pas être proportionnels : en sommant les coordonnées de $V=tU$, on trouverait $1=t$. Pour de tels vecteurs, Cauchy-Schwarz donne $\varphi(U,V)<N(U)N(V)$ ; la première des deux relations ci-dessus entraîne alors $N(U+V)<N(U)+N(V)$.

### Q28
> [!INDICATION]
> Si deux minima existaient, leur milieu serait-il autorisé ? Comparer sa variance à la valeur minimale supposée.

#### Solution

**3 d)** L’ensemble $H$ est convexe : les coordonnées de la moyenne de deux portefeuilles sont positives ou nulles, et leur somme vaut encore $1$. Supposons que $U,V\in H$ soient distincts et atteignent la même variance minimale $m$. Le milieu est admissible, mais l’identité précédente donne
$$N\left(\frac{U+V}{2}\right)^2=m-\frac14 N(U-V)^2<m.$$
Ce serait un portefeuille de variance strictement inférieure au minimum. Il ne peut donc y avoir deux minimiseurs distincts. Comme le préliminaire apporte l’existence, **le portefeuille optimal existe et est unique si $M$ est inversible**.

> [!METHODE]
> Dans une preuve d’unicité par le milieu, vérifier deux faits distincts : le milieu reste dans le domaine, et le critère y est strictement inférieur à la moyenne des deux valeurs. La convexité du domaine ne suffit pas à elle seule.

## Bilan

- **Pour déterminer les poids**, écrire d’abord la variance complète, puis éliminer un poids en conservant son inégalité de positivité. En partie 2, cette seule contrainte écarte le minimum du plan et impose l’étude du bord.
- **Pour déterminer une loi ou une probabilité**, identifier ce qu’apportent les hypothèses supplémentaires : stabilité pour les normales indépendantes, convolution pour les uniformes indépendantes, dénombrement pour la somme géométrique. Transformer le seuil dans la variable dont on connaît la loi.
- **Pour prouver l’existence**, utiliser la continuité sur un compact non vide. **Pour prouver l’unicité**, chercher une inégalité stricte : ici, l’écart entre la variance moyenne de deux portefeuilles et celle de leur milieu vaut exactement le quart de la forme de variance appliquée à leur différence.
