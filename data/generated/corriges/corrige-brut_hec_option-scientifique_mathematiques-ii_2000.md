# HEC Option scientifique — Mathématiques II 2000 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · gpt-6.2-astra max · vitesse non renseignée

## Présentation du sujet

L’épreuve du 16 mai 2000 étudie le nombre de comparaisons d’un tri rapide dont le pivot est le premier élément du tableau. La partie I résout une récurrence numérique. La partie II retrouve cette récurrence pour une espérance et minore le coût minimal. La partie III justifie le modèle probabiliste lorsque les permutations d’entrée sont équiprobables. Les 32 questions ci-dessous portent aussi leur repère d’origine.

## Partie I — Étude d’une suite réelle

Pour $n\ge 2$, la relation de départ est
$$u_n=n-1+\frac{2}{n}\sum_{i=1}^{n-1}u_i.$$

### Q1
#### Solution

**I.1.a)** Au rang 2, on obtient $u_2=1+u_1$. Au rang 3, on a $u_3=2+\frac23(u_1+u_2)$. Ainsi :
$$\boxed{(u_2,u_3)=\left(1+u_1,\frac{8+4u_1}{3}\right).}$$

### Q2
#### Solution

**I.1.b)** Pour $n\ge 3$, multiplions les relations aux rangs $n$ et $n-1$ par leurs rangs respectifs, puis soustrayons :
$$\begin{aligned}
nu_n-(n-1)u_{n-1}
&=n(n-1)-(n-1)(n-2)+2u_{n-1}\\
&=2(n-1)+2u_{n-1}.
\end{aligned}$$
Par conséquent,
$$\boxed{nu_n-(n+1)u_{n-1}=2n-2.}$$

### Q3
#### Solution

**I.2.a)** Posons $v_k=u_k/(k+1)$. La division de la relation précédente par $n(n+1)$ donne, pour $n\ge 3$,
$$\boxed{v_n-v_{n-1}=\frac{2n-2}{n(n+1)}.}$$

### Q4
#### Solution

**I.2.b)** Le numérateur de $\alpha/x+\beta/(x+1)$, au dénominateur $x(x+1)$, est $(\alpha+\beta)x+\alpha$. Par identification avec $2x-2$,
$$\boxed{(\alpha,\beta)=(-2,4).}$$

### Q5
#### Solution

**I.2.c)** On a $v_2=(1+u_1)/3$. Pour $k\ge 3$, la différence trouvée en Q3 s’écrit
$$v_k-v_{k-1}=\frac2k+4\left(\frac1{k+1}-\frac1k\right).$$
En sommant de $3$ à $n$, il vient
$$v_n=v_2+2\sum_{k=3}^n\frac1k+4\left(\frac1{n+1}-\frac13\right).$$
Ainsi, pour tout $n\ge 2$ (somme vide si $n=2$),
$$\boxed{v_n=2\sum_{k=2}^n\frac1k+\frac{u_1}{3}-2+\frac4{n+1}.}$$

### Q6
#### Solution

**I.3.a)** Avec $h_n=\sum_{k=2}^n1/k$, on multiplie l’expression de $v_n$ par $n+1$ :
$$\boxed{u_n=(n+1)\left(2h_n+\frac{u_1}{3}-2\right)+4.}$$

### Q7
#### Solution

**I.3.b)** Par définition, $z_k=1/k-\ln(k/(k-1))$. La somme des logarithmes vaut $\ln n$ puisque le produit des $k/(k-1)$, de $k=2$ à $n$, vaut $n$. Il vient
$$\boxed{h_n=\sum_{k=2}^n z_k+\ln n.}$$

### Q8
#### Solution

**I.3.c)** En intégrant $1/t$ sur $[n-1,n]$ et en utilisant sa décroissance, on obtient
$$0\le -z_n\le \frac1{n-1}-\frac1n.$$
Le majorant a une série télescopique convergente. **La série de terme général $z_n$ converge absolument.**

### Q9
#### Solution

**I.3.d)** D’après Q7 et Q8, $h_n-\ln n$ a une limite finie alors que $\ln n$ tend vers $+\infty$. Donc
$$\boxed{h_n\sim\ln n.}$$

### Q10
#### Solution

**I.3.e)** La formule de Q6 donne $u_n=2(n+1)h_n+O(n)$, pour $u_1$ fixé. Par Q9,
$$\boxed{u_n\sim 2n\ln n.}$$

## Partie II — Étude d’une suite de variables aléatoires

### Q11
#### Solution

**II.A.** Les événements $A_j$ forment une partition et ont des probabilités non nulles. Pour la variable $Z$ de valeurs possibles $z_1,\ldots,z_p$, on obtient, par interversion de deux sommes finies,
$$\begin{aligned}
\sum_{j=1}^q P(A_j)E(Z\mid A_j)
&=\sum_{i=1}^p z_i\sum_{j=1}^q P(\{Z=z_i\}\cap A_j)\\
&=\sum_{i=1}^p z_iP(Z=z_i).
\end{aligned}$$
C’est la **formule de l’espérance totale** :
$$\boxed{E(Z)=\sum_{j=1}^qP(A_j)E(Z\mid A_j).}$$

### Q12
#### Solution

**II.B.1.a)** Pour chacune des deux valeurs de $I_2$, la loi conditionnelle de $X_2$ est celle de $1+X_1$. Or $X_1=0$. Par les probabilités totales,
$$\boxed{P(X_2=1)=1.}$$

### Q13
#### Solution

**II.B.1.b)** Pour $I_3=1$ ou $3$, le coût a la loi de $2+X_2$, donc vaut $3$ presque sûrement. Pour $I_3=2$, les deux variables ajoutées à $2$ ont la loi de $X_1$ et valent zéro. Les trois rangs étant équiprobables :
$$P(X_3=2)=\frac13,\qquad P(X_3=3)=\frac23.$$
Ainsi
$$\boxed{U_3=2\cdot\frac13+3\cdot\frac23=\frac83.}$$

### Q14
#### Solution

**II.B.2)** Pour les deux rangs extrêmes de $I_4$, de probabilité totale $1/2$, la loi est celle de $3+X_3$. Pour les rangs $2$ et $3$, les deux termes ajoutés à $3$ valent $0$ et $1$ dans un ordre ou dans l’autre. D’où la loi complète :

| $k$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|
| $P(X_4=k)$ | $1/2$ | $1/6$ | $1/3$ |

Il en résulte
$$\boxed{U_4=4\cdot\frac12+5\cdot\frac16+6\cdot\frac13=\frac{29}{6}.}$$

### Q15
#### Solution

**II.B.3)** Posons $M_r=r(r-1)/2$ pour $r\ge 0$. Montrons par récurrence forte que $X_n$ est presque sûrement un entier de $[0,M_n]$. C’est vrai pour $n=1$. Supposons le résultat acquis jusqu’à $n-1$.

Pour un rang extrême, le coût est en loi $n-1+X_{n-1}$, donc entier et compris entre $0$ et $n-1+M_{n-1}=M_n$. Pour un rang intérieur $i$, posons $p=i-1$ et $q=n-i$. Les deux coûts ajoutés sont entiers et majorés presque sûrement par $M_p$ et $M_q$. Comme $p+q=n-1$,
$$n-1+M_p+M_q=M_n-pq\le M_n.$$
Tous les coûts sont non négatifs. La propriété vaut conditionnellement à chaque rang, donc presque sûrement sans condition. Ainsi
$$\boxed{P\bigl(X_n\in\{0,\ldots,n(n-1)/2\}\bigr)=1.}$$

### Q16
#### Solution

**II.B.4.a)** Les espérances existent d’après Q15. Avec la convention $U_0=0$, les hypothèses donnent pour tout rang $i$
$$E(X_n\mid I_n=i)=n-1+U_{i-1}+U_{n-i}.$$
En appliquant Q11 et en utilisant l’uniformité du rang, on trouve
$$\begin{aligned}
U_n&=n-1+\frac1n\sum_{i=1}^n(U_{i-1}+U_{n-i})\\
&=n-1+\frac2n\sum_{j=0}^{n-1}U_j.
\end{aligned}$$
Ainsi,
$$\boxed{U_n=n-1+\frac2n\sum_{j=1}^{n-1}U_j.}$$

### Q17
#### Solution

**II.B.4.b)** C’est la récurrence de la partie I avec $u_1=0$. Écrivons $H_n=\sum_{k=1}^n1/k$ ; pour $n\ge 2$, on a $h_n=H_n-1$. La formule de Q6 se simplifie en
$$\boxed{U_n=2(n+1)H_n-4n.}$$
Elle reste vraie pour $n=1$. D’après Q10,
$$\boxed{U_n\sim 2n\ln n.}$$

### Q18
#### Solution

**II.B.5.a)** Pour $n\ge 3$, la formule des probabilités totales donne
$$P(X_n=k)=\frac2nP(n-1+X_{n-1}=k)+\frac1n\sum_{i=2}^{n-1}P(n-1+Z_{n,i}+T_{n,i}=k).$$
Tous les coefficients sont strictement positifs et tous les termes sont non négatifs. **La somme est donc nulle si et seulement si chacune des probabilités du membre de droite est nulle.**

Avec la convention $a_0=0$, le coût au rang $i$ est au moins $n-1+a_{i-1}+a_{n-i}$ presque sûrement. En particulier,
$$\boxed{a_n\ge n-1+\min_{1\le i\le n}(a_{i-1}+a_{n-i}).}$$
Il y a même égalité : pour un rang intérieur, les deux minimums sont réalisés simultanément avec une probabilité strictement positive par indépendance ; pour un rang extrême, seul le minimum $a_{n-1}$ est à réaliser.

### Q19
#### Solution

**II.B.5.b.i)** Pour $g(x)=x\log_2 x-2x+2$, on a
$$g''(x)=\frac1{x\ln 2}>0\qquad(x>0).$$
La fonction est strictement convexe. L’inégalité de convexité au milieu de $i$ et $n+1-i$ donne
$$\boxed{g(i)+g(n+1-i)\ge 2g\left(\frac{n+1}{2}\right).}$$

### Q20
#### Solution

**II.B.5.b.ii)** On calcule
$$g(n+1)-g(n)=\log_2(n+1)+n\log_2(1+1/n)-2.$$
Or $\ln(1+1/n)<1/n$ et $\ln 2=\int_1^2dt/t>1/2$. Ainsi $n\log_2(1+1/n)<2$, d’où
$$\boxed{g(n+1)-g(n)<\log_2(n+1).}$$

Pour $n\ge 3$, on a $2^{n-1}\ge n+1$ par récurrence à partir de $n=3$ : doubler $n+1$ donne au moins $n+2$. Donc la différence est strictement inférieure à $n-1$. Pour $n=2$, elle vaut $\log_2 27-4<1$, puisque $27<32$. Pour $n=1$, elle vaut $g(2)-g(1)=0$. La conclusion valable pour tout $n\ge 1$ est donc
$$\boxed{g(n+1)-g(n)\le n-1,}$$
avec égalité uniquement pour $n=1$.

### Q21
#### Solution

**II.B.6)** On a $a_1=0=g(2)$ et $a_2=1>g(3)$ d’après Q20. Supposons $a_j\ge g(j+1)$ pour tout $1\le j<n$, avec $n\ge 3$.

Pour un rang extrême, $n-1+a_{n-1}\ge n-1+g(n)\ge g(n+1)$ par Q20. Pour un rang intérieur, Q19 donne
$$\begin{aligned}
n-1+a_{i-1}+a_{n-i}
&\ge n-1+g(i)+g(n+1-i)\\
&\ge n-1+2g\left(\frac{n+1}{2}\right)\\
&=g(n+1),
\end{aligned}$$
la dernière égalité résultant de $\log_2((n+1)/2)=\log_2(n+1)-1$. Tous les candidats au minimum de Q18 ont la borne voulue. La récurrence donne
$$\boxed{a_n\ge (n+1)\log_2(n+1)-2n.}$$

## Partie III — Étude d’un algorithme de tri

### Q22
#### Solution

**III.A.1)** Sur les $n!$ permutations équiprobables, $(n-1)!$ commencent par un élément $e_i$ fixé. Donc **$T_1$ est uniforme sur $E$** :
$$\boxed{P(T_1=e_i)=\frac1n\quad(1\le i\le n).}$$

### Q23
#### Solution

**III.A.2.a)** Toute liste strictement croissante de $k$ indices dans $\{2,\ldots,n\}$ est déterminée par l’ensemble de ses indices. Leur nombre est
$$\boxed{\binom{n-1}{k}.}$$

### Q24
#### Solution

**III.A.2.b)** Fixons $T_1=e_{k+1}$ et un ordre $(\alpha_1,\ldots,\alpha_k)$ des $k$ éléments plus petits. On choisit leurs positions de $\binom{n-1}{k}$ façons. Pour chaque choix, ces positions sont remplies dans l’ordre imposé ; il reste $(n-1-k)!$ ordres pour les éléments plus grands. Sur les $n!$ permutations, cela donne
$$\boxed{P\left(\{T_1=e_{k+1}\}\cap\bigcap_{j=1}^k\{T'_j=\alpha_j\}\right)=\frac{\binom{n-1}{k}(n-1-k)!}{n!}=\frac1{n\,k!}.}$$

### Q25
#### Solution

**III.A.2.c)** En divisant la probabilité de Q24 par $P(T_1=e_{k+1})=1/n$, on obtient
$$\boxed{P\left(\bigcap_{j=1}^k\{T'_j=\alpha_j\}\,\middle|\,T_1=e_{k+1}\right)=\frac1{k!}.}$$
L’ordre des $k$ éléments inférieurs au pivot est donc conditionnellement uniforme.

### Q26
#### Solution

**III.B.1.a)** Dans `Tri(T,i,i)`, la condition `fin > deb` est fausse. **Le tableau reste inchangé** ; il n’y a ni appel à `Placer` ni appel récursif.

### Q27
#### Solution

**III.B.1.b)** Voici les appels dans l’ordre d’exécution. À une entrée dans `Tri`, on indique le tableau à cet instant ; à un appel de `Placer`, on indique ses sorties. Chaque appel de `Tri` a sa variable locale `pl`.

| Étape | Appel | Affectation de `pl` | Tableau `T` |
|---:|---|---|---|
| 1 | `Tri(T,1,5)` | aucune à l’entrée | `[2,9,6,1,5]` |
| 2 | `Placer(T,1,5,pl)` | `pl := 2` | `[1,2,9,6,5]` |
| 3 | `Tri(T,1,1)` | aucune | `[1,2,9,6,5]` |
| 4 | `Tri(T,3,5)` | aucune à l’entrée | `[1,2,9,6,5]` |
| 5 | `Placer(T,3,5,pl)` | `pl := 5` | `[1,2,6,5,9]` |
| 6 | `Tri(T,3,4)` | aucune à l’entrée | `[1,2,6,5,9]` |
| 7 | `Placer(T,3,4,pl)` | `pl := 4` | `[1,2,5,6,9]` |
| 8 | `Tri(T,3,3)` | aucune | `[1,2,5,6,9]` |

**Tableau final : `[1,2,5,6,9]`.**

### Q28
#### Solution

**III.B.1.c)** Sur un segment de longueur au moins deux, `Placer` met le premier élément à son rang définitif dans ce segment. À gauche ne restent que des éléments plus petits, à droite que des éléments plus grands. Les appels récursifs éventuels portent sur ces segments, sans le pivot, donc sur des longueurs strictement plus petites. **La procédure termine** puisque les longueurs sont entières et qu’un singleton ne provoque aucun appel.

Par récurrence sur la longueur, les deux segments sont triés au retour des appels. Leur concaténation de part et d’autre du pivot est triée. **`Tri(T,deb,fin)` trie le segment indiqué, sans modifier le reste du tableau.**

### Q29
#### Solution

**III.B.2.a)** Seuls les rangs des éléments interviennent dans les comparaisons. Soit $I_n$ le rang du premier élément. Il est uniforme sur $\{1,\ldots,n\}$ par Q22. Conditionnellement à $I_n=i$, les longueurs gauche et droite sont $p=i-1$ et $q=n-i$.

Fixons un ordre à gauche et un ordre à droite. Il y a $\binom{n-1}{p}$ manières de les entrelacer après le pivot, sur $(n-1)!$ listes conditionnelles équiprobables. La probabilité du couple d’ordres est donc
$$\frac{\binom{n-1}{p}}{(n-1)!}=\frac1{p!\,q!}.$$
C’est le produit des deux probabilités uniformes : **les ordres sont conditionnellement indépendants et uniformes**. `Placer` les conserve. Les deux coûts récursifs sont donc indépendants sous cette condition, de lois respectives celles de $X_p$ et $X_q$, avec la convention du coût nul pour un segment vide.

On a $X_1=0$. Pour $n\ge 2$, le premier placement coûte $n-1$ comparaisons. À un rang extrême s’ajoute un seul coût de loi $X_{n-1}$ ; à un rang intérieur s’ajoutent les deux coûts précédents. Ce sont précisément les lois conditionnelles de II.B. D’après Q17,
$$\boxed{E(X_n)\sim 2n\ln n.}$$

### Q30
#### Solution

**III.B.2.b)** Prenons **`[1,2,…,n]`**. Le pivot est toujours le minimum et le segment droit reste croissant. Les placements portent sur des tailles successives $n,n-1,\ldots,2$. Le nombre de comparaisons est
$$\boxed{\sum_{j=1}^{n-1}j=\frac{n(n-1)}2.}$$

### Q31
#### Solution

**III.B.2.c)** Prenons **`[4,2,1,3,6,5,7]`**. Le pivot $4$ coûte six comparaisons et laisse les listes `[2,1,3]` et `[6,5,7]`. Leurs pivots $2$ et $6$ coûtent deux comparaisons chacun et ne laissent que des singletons. **Le coût est $6+2+2=10$ comparaisons.**

### Q32
#### Solution

**III.B.2.d)** Prenons $n_m=2^m-1$ pour $m\ge 1$. Partons de la liste $L_1=[1]$. Pour $m\ge 2$, formons $L_m$ en concaténant le pivot $2^{m-1}$, la liste $L_{m-1}$, puis cette même liste dont chaque élément a été augmenté de $2^{m-1}$. C’est une permutation de $\{1,\ldots,n_m\}$. Les deux segments issus du pivot sont de taille $2^{m-1}-1$ et ont le même ordre relatif que $L_{m-1}$.

Le coût $C_m$ vérifie $C_1=0$ et $C_m=2C_{m-1}+2^m-2$. Or $g(2)=0$ et $g(2x)-2g(x)=2x-2$. Par récurrence,
$$\boxed{C_m=g(2^m)=(m-2)2^m+2=g(n_m+1).}$$
La minoration de Q21 est donc atteinte pour toutes ces tailles.

## Bilan

Pour une permutation uniforme de taille $n$, le nombre moyen de comparaisons est $2(n+1)H_n-4n$, équivalent à $2n\ln n$. Le maximum vaut $n(n-1)/2$ et est atteint sur un tableau déjà croissant. Le coût minimal est au moins $(n+1)\log_2(n+1)-2n$ ; les partitions récursives en deux blocs égaux atteignent cette borne pour $n=2^m-1$.
