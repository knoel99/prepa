# Concours X-ENS 2026 — Informatique B — Filière MP-PC-PSI

Corrigé rédigé : Cycles et unification

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

Thème et fil directeur. Le graphe orienté acyclique $G$ (codé par un dictionnaire d'adjacence) est
étudié sous trois angles. La Partie I exploite un parcours en profondeur et son temps de sortie pour
tester en pratique l'absence de cycle avant d'ajouter un arc, tout en maintenant trois invariants A2,
A3, A4. La Partie II définit la forme normale $fn(s)$ d'un sommet et le problème d'unification ; on y
voit l'intérêt du partage de structure (DAG) pour éviter l'explosion exponentielle, et on complète un
algorithme d'unification guidé par des équivalences admises. La Partie III traduit deux vérifications
dans une base relationnelle en SQL.

Carte stratégique. Aucun rapport de jury n'accompagne ce sujet : les indications de difficulté
ci-dessous sont internes. À rentabiliser vite : Q1, Q2, Q8, Q9, Q12 (lecture directe / mesures
évidentes). Cœur technique : Q3, Q4, Q11, Q13. Questions discriminantes : Q5, Q6, Q7
(préservation d'invariants) et Q14 (algorithme d'unification). Question terminale la plus difficile :
Q16. Dépendances : Q2 $\rightarrow$ Q3 ; Q3,Q4 $\rightarrow$ Q5,Q6 ; Q5,Q6 $\rightarrow$ Q7 ; Q9 $\rightarrow$ Q10,Q13 ; T1–T4 $\rightarrow$ Q14.

a e

0
1 b 0
0 1 W1

d c 0

0 1 Z
1 0

X Y

Figure 1: Le graphe de la figure 1 du sujet. Les étiquettes sont les indices dans les listes d'adjacence.
## Partie I. Détection de cycles

**Question 1**

**Stratégie.** On simule pas à pas l'appel `pp('a')` : la ligne `époque[s]=présent` marque un sommet,
et `sortie[s]=compteur` enregistre son ordre de fin de traitement (post-ordre).
**Rédaction.** Avec `présent` $= 1$ et `compteur` $= 0$, l'appel `pp('a')` explore $a \rightarrow c \rightarrow X$, puis $Y$ ,
revient sur $c$, puis descend sur $d$ (dont les deux cibles $Y,X$ ont déjà l'époque courante). On obtient,

dans l'ordre de fin de traitement : $X, Y, c, d, a$. Les sommets $b,e,W,Z$ ne sont pas visités et
conservent leurs valeurs initiales $0$.

$\frac{a b c d e W X Y Z}{époque 1 0 1 1 0 0 1 1 0}$

`sortie` $4 0 2 3 0 0 0 1 0$

Cela respecte l'indication `sortie['a']` $= 4$ et `sortie['X']` $= 0$. $\square$

**Commentaire du correcteur.** Piège : oublier que `sortie` est affecté après la boucle (postordre), ce qui donnerait un ordre inversé ; et penser que $d$ visite $Y$ et $X$ (ils portent déjà l'époque
$1$, la condition `if` les écarte).

**Question 2**

**Stratégie.** Utiliser l'invariant A2, valide juste avant l'incrémentation puisque l'on est hors de `pp`.
**Rédaction.** Notons $p$ la valeur de `présent` avant la ligne `présent += 1`. L'incrémentation
ayant lieu hors de `pp`, l'invariant A2 est vérifié à cet instant : `époque` $[t] \leq p$ pour tout sommet $t$.
Après exécution, `présent` $= p + 1$, donc

`époque` $[t] \leq p < p + 1 =$ `présent`$.$

En particulier `époque` $[t] /=$ `présent` pour tout sommet $t$. $\square$

**Commentaire du correcteur.** Piège : invoquer A2 pendant `pp` (où il peut être violé) ; ici
l'incrémentation est explicitement « à l'extérieur de `pp` ».

**Question 3**

**Stratégie.** Après Q2, aucun sommet ne porte l'époque `présent` avant l'appel. Comme `pp` n'affecte
l'époque `présent` qu'aux sommets visités, et qu'un parcours en profondeur depuis $s$ visite exactement
les sommets accessibles depuis $s$, on obtient l'équivalence par double implication.
**Rédaction.** Soit $p + 1$ la valeur de `présent` après `présent += 1`. D'après la question 2, avant
l'appel `pp(s)` on a `époque` $[x] /=$ `présent` pour tout sommet $x$. La fonction `pp` ne modifie jamais une
époque autrement qu'en lui donnant la valeur `présent` (ligne 16), et ne le fait que pour les sommets
qu'elle visite. On admet que `pp(s)` réalise un parcours en profondeur depuis $s$ : l'ensemble des
sommets visités est exactement l'ensemble des sommets accessibles depuis $s$. Soit $t /= s$.
( $\Rightarrow$) Si $s \rightsquigarrow t$, alors $t$ est accessible depuis $s$, donc visité, donc `époque` $[t] =$ `présent` après l'appel.

( $\Leftarrow$) Si `époque` $[t] =$ `présent` après l'appel : comme avant l'appel on avait `époque` $[t] /=$ `présent`
et que seule la visite de $t$ peut porter son époque à `présent`, $t$ a été visité, donc $t$ est accessible
depuis $s$, i.e. $s \rightsquigarrow t$.
D'où l'équivalence $s \rightsquigarrow t \Leftarrow\Rightarrow$ `époque` $[t] =$ `présent`. $\square$

**Commentaire du correcteur.** Piège : oublier de mobiliser Q2 (« aucune époque n'égale déjà
`présent` »), sans quoi la réciproque tombe.

**Question 4**

**Stratégie.** C'est la propriété fondamentale des temps de fin d'un DFS : pour tout arc $u \rightarrow v$ avec
$u$ visité, $u$ finit après $v$. L'acyclicité (A1) interdit qu'un arc pointe vers un ancêtre encore en cours.
**Rédaction.** Puisque $s \rightsquigarrow u$, le sommet $u$ est visité par `pp(s)` (Q3), donc `pp(u)` est appelé
exactement une fois et `sortie[u]` est affecté. L'arc $u \rightarrow v$ donne $s \rightsquigarrow v$, donc $v$ est aussi visité et
`sortie[v]` affecté. Plaçons-nous au moment où, dans `pp(u)`, la boucle examine `t = v`.

Cas 1 : `époque` $[v] /=$ `présent` à cet instant. Alors `pp(v)` est appelé récursivement ; il se termine
(affecte `sortie[v]` et incrémente `compteur`) avant que `pp(u)` n'affecte `sortie[u]` après la boucle.
Donc `sortie` $[v] <$ `sortie` $[u]$.
Cas 2 : `époque` $[v] =$ `présent` à cet instant. Alors $v$ a déjà été visité. S'il était encore « en
cours » (son `pp(v)` non terminé), $v$ serait un ancêtre de $u$ dans l'arbre du parcours, d'où un chemin
$v \rightsquigarrow u$ ; avec l'arc $u \rightarrow v$ cela formerait un cycle, contredisant A1. Donc `pp(v)` est déjà terminé et
`sortie[v]` a reçu une valeur strictement inférieure à la valeur de `compteur` au moment où $u$ finira.
Donc `sortie` $[v] <$ `sortie` $[u]$.
Dans les deux cas `sortie` $[u] >$ `sortie` $[v]$, a fortiori `sortie` $[u] \geq$ `sortie` $[v]$. $\square$

**Commentaire du correcteur.** Piège : oublier le Cas 2 et son argument d'acyclicité (absence
d'arc arrière), qui est le point-clé et le seul endroit où A1 sert.

**Question 5**

**Stratégie.** Le test préliminaire de `accessible` est un « raccourci » : il renvoie `False` sans parcours
quand les invariants A3/A4 garantissent déjà $s /\rightsquigarrow t$. On montre d'abord que si $s \rightsquigarrow t$ ce test est
faux (on ne renonce pas à tort), puis on conclut par Q3.
**Rédaction.** Cas $t = s$ : le test de la ligne 5 est faux (ni `époque` $[s] >$ `époque` $[s]$, ni `sortie` $[s] <$
`sortie` $[s]$), on exécute `pp(s)` qui pose `époque` $[s] =$ `présent`, et la ligne 12 renvoie `True` $= (s \rightsquigarrow s)$.
Correct.
Cas $t /= s$. Montrons d'abord : **si** $s \rightsquigarrow t$**, alors le test ligne 5 est faux.** Soit un chemin
$s = x_{0} \rightarrow x_{1} \rightarrow \cdot\cdot\cdot \rightarrow x_{k} = t$. Par A3, l'époque est croissante le long des arcs, donc `époque` $[s] \leq$
`époque` $[t]$ : le sous-test `époque` $[s] >$ `époque` $[t]$ est faux. Si de plus `époque` $[s] =$ `époque` $[t]$, la croissance
et l'égalité des extrémités forcent `époque` $[x_{i}]$ constante ; A4 s'applique alors à chaque arc du chemin et
donne `sortie` $[x_{0}] \geq \cdot\cdot\cdot \geq$ `sortie` $[x_{k}]$, soit `sortie` $[s] \geq$ `sortie` $[t]$ : le sous-test `sortie` $[s] <$ `sortie` $[t]$
est faux. Le test complet (une disjonction) est donc faux.
On en déduit les deux sens. ( $\Rightarrow$) Si $s \rightsquigarrow t$ : le test est faux, on exécute `présent += 1` puis `pp(s)`
; par Q2 et Q3, `époque` $[t] =$ `présent`, la ligne 12 renvoie `True`. ( $\Leftarrow$) Supposons $s /\rightsquigarrow t$. Ou bien le
test ligne 5 est vrai et la fonction renvoie `False` ; ou bien il est faux, on exécute `pp(s)`, et par Q3
`époque` $[t] /=$ `présent`, donc la ligne 12 renvoie `False`. Dans les deux cas la fonction renvoie `False`.
Ainsi `accessible(s,t)` renvoie `True` si et seulement si $s \rightsquigarrow t$. $\square$

**Commentaire du correcteur.** Piège : traiter le test préliminaire comme une simple
optimisation sans prouver qu'il ne renonce jamais à tort quand $s \rightsquigarrow t$ (c'est là que servent A3 puis
A4).

**Question 6**

**Stratégie.** `accessible` n'ajoute aucun arc ; elle ne modifie que `présent`, `compteur`, et via `pp` les
dictionnaires `époque`/ `sortie`. On vérifie A2, A3, A4 après exécution. Le fait-clé : les sommets
visités par `pp(s)` (ceux d'époque `présent`) forment exactement l'ensemble des sommets accessibles
depuis $s$, stable par les arcs.

**Rédaction.** Si le test ligne 5 est vrai, `pp` n'est pas appelée, `époque`/ `sortie` sont inchangés et
les invariants (supposés valides avant) le restent. Supposons donc `pp(s)` exécutée, et notons $p$ la
valeur de `présent` avant la ligne 9, $p + 1$ après. Un sommet $x$ est dit visité si `époque` $[x] = p + 1$
après l'appel ; par Q3 c'est équivalent à $s \rightsquigarrow x$. Fait important : si $x$ est visité et $x \rightarrow y$ est un arc,
alors $s \rightsquigarrow y$, donc $y$ est visité.

A2. Un sommet visité a `époque` $= p+1 =$ `présent`. Un sommet non visité conserve son ancienne
époque $\leq p$ (A2 avant appel) $< p + 1$. Donc `époque` $[x] \leq$ `présent` pour tout $x$.
A3. Soit un arc $x \rightarrow y$. Si $x$ est visité, $y$ l'est aussi (fait ci-dessus), donc `époque` $[x] =$ `époque` $[y] =$

$p+1$. Si $x$ n'est pas visité, `époque` $[x] \leq p$ ; et `époque` $[y] \geq$ `époque` $[x]$ car soit $y$ est visité ( `époque` $[y] =$
$p + 1 > p \geq$ `époque` $[x]$), soit $y$ non visité et l'ancien A3 (inchangé) donne `époque` $[x] \leq$ `époque` $[y]$.
Donc A3 tient.
A4. Soit un arc $x \rightarrow y$ avec `époque` $[x] =$ `époque` $[y]$ après appel. Un sommet visité et un sommet
non visité ont des époques distinctes ( $p + 1$ contre $\leq p$) ; donc $x,y$ sont tous deux visités ou tous
deux non visités. S'ils sont non visités, `sortie` est inchangé et l'ancien A4 conclut. S'ils sont visités,
alors $s \rightsquigarrow x$ et $x \rightarrow y$ ; la question 4 appliquée à l'appel `pp(s)` donne `sortie` $[x] \geq$ `sortie` $[y]$. Donc
A4 tient.
`accessible` préserve A2, A3, A4. $\square$

**Commentaire du correcteur.** Pièges : ne pas remarquer que « visité » est stable par arc
(indispensable pour A3), et ne pas voir que le cas d'égalité d'époques de A4 se réduit exactement à
la situation de Q4.

**Question 7**

**Stratégie.** `lier(u,s)` ajoute l'arc $u \rightarrow s$ seulement si `accessible(s,u)` est `False`, c'est-à-dire
(Q5) $s /\rightsquigarrow u$. On en tire A1, puis on montre que le nouvel arc respecte A3 et A4 selon la branche
empruntée par `accessible`.
**Rédaction.** A1. L'arc $u \rightarrow s$ n'est ajouté que si `accessible(s,u)` vaut `False`, donc (Q5)
$s /\rightsquigarrow u$. Tout cycle du nouveau graphe utiliserait l'arc $u \rightarrow s$ (l'ancien graphe est acyclique), donc
contiendrait un chemin $s \rightsquigarrow u$ ; comme $s /\rightsquigarrow u$, aucun cycle n'apparaît. A1 est préservé.

A2. Ajouter un arc ne modifie ni `époque` ni `présent` ; par Q6 A2 est valide après `accessible`,
il l'est donc encore après l'ajout.
A3 et A4. Par Q6, A3 et A4 valent après `accessible` pour tous les arcs existants, et l'ajout ne
change pas `époque`/ `sortie` : il suffit de vérifier A3 et A4 pour le nouvel arc $u \rightarrow s$. Deux branches
ont pu conduire à `accessible(s,u)` $=$ `False`.
(a) Le test ligne 5 est vrai. Alors `époque` $[s] >$ `époque` $[u]$, ou bien `époque` $[s] =$ `époque` $[u]$
et `sortie` $[s] <$ `sortie` $[u]$. Dans le premier cas `époque` $[u] <$ `époque` $[s]$ (A3 pour $u \rightarrow s$) et A4
est vide. Dans le second cas `époque` $[u] =$ `époque` $[s]$ (A3 tient) et `sortie` $[u] >$ `sortie` $[s]$, i.e.
`sortie` $[u] \geq$ `sortie` $[s]$ (A4 tient).
(b) Le test est faux et **pp(s)** a été exécutée. La valeur de retour `False` signifie `époque` $[u] /=$
`présent` : $u$ n'a pas été visité. Or $s$ l'est (ligne 16 de `pp` pose `époque` $[s] =$ `présent`). Donc
`époque` $[u] <$ `présent` $=$ `époque` $[s]$ : A3 tient pour $u \rightarrow s$, et A4 est vide (époques distinctes).
Dans tous les cas A1, A2, A3, A4 sont préservés par `lier`. $\square$

**Commentaire du correcteur.** Piège majeur : oublier de distinguer les deux branches de
`accessible` — l'arc ajouté vérifie A3/A4 pour des raisons différentes selon que le test-raccourci a
servi ou non.
## Partie II. Unification

X $0_{1} s_{1} 0_{1} s_{2} 0_{1} s_{3}$

Figure 2: Famille de graphes pour la Q10 : chaque $s_{i}$ pointe deux fois vers $s_{i-1}$. Le nombre d'appels
de `fn` double à chaque étage.

**Question 8**

**Stratégie.** Lire les degrés sortants dans la représentation Python.
**Rédaction.** Degrés sortants : $a,b,c,d,e$ ont deux arcs ; $W$ en a un ; $X,Y,Z$ n'en ont aucun.
Donc : sommets **internes** : $a,b,c,d,e$ ; sommet **lié** : $W$ ; sommets **libres** : $X,Y,Z$. $\square$

**Commentaire du correcteur.** Lecture directe.

**Question 9**

**Stratégie.** Fournir une mesure entière $N(s)$ strictement décroissante à chaque appel récursif. La
longueur du plus long chemin issu de $s$ convient, car $G$ est fini et acyclique (A1) : cette longueur
est finie et diminue strictement le long de tout arc.
**Rédaction.** $G$ étant fini et acyclique (A1), la longueur du plus long chemin issu de $s$ est un
entier naturel bien défini ; notons-le $N(s)$. Par définition, pour tout arc $s \rightarrow t$, on a $N(s) \geq 1+N(t)$,
donc $N(s) > N(t)$. Or les appels récursifs de `fn(s)` sont :

$s$ lié : $fn(s^{\ast})$ (arc $s \rightarrow s^{\ast}$)$, s$ interne : $fn(s_{0}), fn(s_{1})$ (arcs $s \rightarrow s_{0}$, $s \rightarrow s_{1}$)$.$

Dans chaque cas la cible est atteinte par un arc issu de $s$, donc $N$ décroît strictement : $N(s) >$
$N(s^{\ast})$, $N(s) > N(s_{0})$, $N(s) > N(s_{1})$. Une suite d'entiers naturels ne peut décroître strictement
indéfiniment : la récursion se termine (et pour $s$ libre, aucun appel n'est fait). $\square$

**Commentaire du correcteur.** Piège : proposer « le nombre de sommets restants » ou « la
profondeur » sans justifier que la mesure est bien définie et décroît le long de chaque arc ; l'acyclicité
A1 est essentielle.

**Question 10**

**Stratégie.** Exhiber une famille de graphes à $n$ sommets où `fn` engendre $2^{\Theta(n)}$ appels. Une chaîne
de sommets internes pointant chacun deux fois vers le suivant double le nombre d'appels à chaque
étage.
**Rédaction.** Pour $m \geq 1$, considérons le graphe (figure 2) à $n = m+1$ sommets : un sommet libre
$X$ et des sommets internes $s_{1},...,s_{m}$ définis par $s_{10} = s_{11} = X$ et, pour $2 \leq i \leq m$, $s_{i0} = s_{i1} = s_{i-1}$.
Il est acyclique et de degré sortant $\leq 2$ (A1, A5).

Soit $a_{i}$ le nombre total d'appels à `fn` déclenchés par `fn` $(s_{i})$ (lui-même compris), et $a_{0}$ celui de
`fn` $(X)$. Alors $a_{0} = 1$, et pour $i \geq 1$, comme $s_{i}$ est interne pointant deux fois vers $s_{i-1}$,

$a_{i} = 1 + 2a_{i-1}.$

En posant $b_{i} = a_{i} + 1$, on a $b_{i} = 2b_{i-1}$ et $b_{0} = 2$, d'où $b_{i} = 2^{i+1}$ et $a_{i} = 2^{i+1} - 1$. Ainsi `fn` $(s_{m})$
effectue $a_{m} = 2^{m+1} - 1 = 2^{n} - 1$ appels. Chaque appel coûtant au moins une opération, le nombre
d'opérations est au moins $2^{n} - 1$ : la complexité dans le cas le pire est au moins exponentielle en le
nombre $n$ de sommets de $G$. $\square$

**Commentaire du correcteur.** Piège : construire un graphe dont la taille de la sortie est
exponentielle sans compter proprement le nombre d'appels ; la relation $a_{i} = 1 + 2a_{i-1}$ (et sa
résolution) doit être écrite.

**Question 11**

**Stratégie.** On mémorise `fn` par sommet dans un dictionnaire. Chaque sommet n'est calculé
qu'une fois, et la construction du couple $(fn(s_{0}),fn(s_{1}))$ ne fait que référencer les sous-structures

déjà calculées (partage : le résultat est un DAG). On obtient $O(1)$ opérations par sommet, soit $O(n)$
au total.
**Rédaction.**

`def fn_efficace(s):`
`memo = {}`
`def aux(x):`
`if x in memo:`
`return memo[x]`
`if len(G[x]) == 0:`
`r = x`
`elif len(G[x]) == 1:`
`r = aux(G[x][0])`
`else:`
```
r = (aux(G[x][0]), aux(G[x][1]))
memo[x] = r
return r
return aux(s)
```
Correction. `aux` suit la même définition récursive que `fn` ; le renvoi de `memo[x]` donne le même
objet (structurellement égal). La terminaison est celle de Q9.
Complexité. Grâce à `memo`, `aux(x)` n'effectue son corps qu'une fois par sommet $x$ atteint, au
plus $n$ fois. Hors appels récursifs, chaque exécution du corps est en $O(1)$ (tests, accès dictionnaire,
création d'un couple de deux références). Le nombre total d'exécutions du corps est donc $O(n)$, d'où
une complexité $O(n)$ (linéaire en le nombre de sommets). $\square$

**Commentaire du correcteur.** Piège conceptuel : croire qu'une sortie exponentielle empêche
un temps linéaire ; c'est le partage (les tuples immuables sont partagés par référence) qui représente
la forme normale comme un DAG et rend $O(n)$ possible.

**Question 12**

**Stratégie.** Traduire directement la récurrence $T($ libre$) = 1$, $T($ lié$) = T(s^{\ast})$, $T($ interne$) = T(s_{0}) +$
$T(s_{1})$, calquée sur la définition de $fn$.

**Rédaction.**

`def taille(s):`
`if len(G[s]) == 0:`
`return 1`
`elif len(G[s]) == 1:`
`return taille(G[s][0])`
`else:`
```
return taille(G[s][0]) + taille(G[s][1])
```
Justification. Un chemin partant d'un sommet libre et aboutissant à un libre est le chemin vide :
$T = 1$. D'un sommet lié, tout tel chemin passe par $s^{\ast}$ : $T(s) = T(s^{\ast})$. D'un interne, un chemin part
par l'arc $0$ ou par l'arc $1$, et ces deux ensembles sont disjoints : $T(s\right) = T(s_{0})+T(s_{1})$. La terminaison
est celle de Q9. On vérifie $T(a) = T(c) + T(d) = (1 + 1) + (1 + 1 = 4$ et $T(W) = T(Z) = 1$. $\square$

**Commentaire du correcteur.** Piège : renvoyer $0$ pour un sommet libre (il faut $1$, le chemin
vide) ; on peut mémoïser pour obtenir $O(n)$, non exigé ici.

**Question 13**

**Stratégie.** Montrer que $fn(c)$ est toujours un couple dont $fn(X)$ serait la première composante, et
qu'un arbre fini ne peut égaler l'un de ses sous-arbres stricts (argument de taille).
**Rédaction.** Soit $H$ une extension quelconque de $G$. Une extension n'ajoute des arcs qu'à des
sommets libres ; le sommet $c$, interne dans $G$, reste interne dans $H$ avec $c_{0} = X$, $c_{1} = Y$ . Donc,
dans $H$,
$fn_{H}(c) = \bigl(fn_{H}(X), fn_{H}(Y )\bigr).$

Notons $\vert\tau\vert$ le nombre de nœuds de l'arbre fini $\tau$ produit par $fn$ (fini par Q9). Par construction

$\vert fn_{H}(c)\vert = 1 + \vert fn_{H}(X)\vert + \vert fn_{H}(Y )\vert \geq 1 + \vert fn_{H}(X)\vert > \vert fn_{H}(X)\vert.$

Si $H$ était solution de $\{(c,X)\}$, on aurait $fn_{H}(c) = fn_{H}(X)$, donc $\vert fn_{H}(c)\vert = \vert fn_{H}(X)\vert$, en
contradiction avec l'inégalité stricte ci-dessus. Aucune extension n'est solution : le problème
$\{(c,X)\}$ n'a pas de solution. $\square$

**Commentaire du correcteur.** Piège : raisonner sur le seul $G$ sans considérer toutes les
extensions ( $X$ pourrait devenir lié) ; l'argument de taille sur l'arbre fini tranche uniformément.
C'est l'analogue de « un terme ne s'unifie pas avec un terme dont il est sous-terme strict ».

**Question 14**

**Stratégie.** La branche `elif len(G[s]) == 0` n'est atteinte que lorsque $s$ est libre et $t$ n'est pas lié
(les cas « $t$ lié » et « les deux internes » ont été traités avant, et la branche `else` renvoie le cas «
$s$ interne, $t$ libre » vers cette branche par échange). On applique alors l'équivalence T4 : si de plus
$s /= t$, on doit ajouter l'arc $s \rightarrow t$ ; sinon la paire est trivialement satisfaite.

**Rédaction.** Compléter la ligne 17 par :

`elif len(G[s]) == 0:`
`if s != t and not lier(s, t):`
`return False`

Justification. Quand cette branche s'exécute, $s$ est libre ( $deg = 0$) et $t$ n'est pas lié ( `len(G[t])` $/=$
$1$, écarté plus haut) ; $t$ est donc libre ou interne.
• Si $s = t$ : la paire $(s,s)$ est satisfaite dans toute extension ( $fn(s) = fn(s)$) ; on ne fait rien
et la boucle poursuit avec $P^{\prime} = P$ privé de cette paire. (Le garde `s != t` est indispensable :
`lier(s,s)` renverrait `False` car $s \rightsquigarrow s$, ce qui provoquerait un renvoi erroné de `False`.)
• Si $s /= t$ : on est exactement dans les hypothèses de T4 ( $s$ libre, $t$ non lié, $s /= t$). D'après
T4, $P$ a une solution si et seulement si $P^{\prime}$ a une solution contenant l'arc $s \rightarrow t$. L'ajout de
cet arc à une extension est possible sans créer de cycle si et seulement si `lier(s,t)` l'ajoute
et renvoie `True` (résultat de la partie I). Or $t$ peut lui aussi être libre — l'exemple de l'énoncé,
`unif([('X','Y')])`, le montre : il admet aussi bien $X \rightarrow Y$ que $Y \rightarrow X$. Ce n'est donc pas
l'unicité du sommet libre qui justifie le choix, mais T4 lui-même, qui garantit que l'orientation
$s \rightarrow t$ ne perd aucune solution : si `lier(s,t)` échoue (cycle), aucune extension acyclique ne
contient $s \rightarrow t$, donc $P$ n'a pas de solution et l'on renvoie `False`. Sinon l'arc est ajouté à $G$ et
l'on poursuit avec $P^{\prime}$, conformément à T4.
$\square$

**Commentaire du correcteur.** Pièges : (i) oublier le garde $s /= t$, qui casse l'algorithme ; (ii)
appeler `lier(t,s)` au lieu de `lier(s,t)` : c'est bien le sommet libre $s$ qui doit recevoir l'arc sortant
; (iii) ne pas voir que la branche `else` sert uniquement à ramener le cas « interne, libre » à « libre,
interne ».

## Partie III. Représentation relationnelle

**sommets** $s_{ource}$ **arcs**
id étiquette
degré source $\rightarrow$ sommets(id)
sortie $c_{ible}$ cible $\rightarrow$ sommets(id)
époque

Figure 3: Schéma relationnel : `source` et `cible` sont des clés étrangères vers `sommets.id`.

**Question 15**

**Stratégie.** Rendre la vérification opérationnelle : renvoyer les arcs qui violent A3 ou A4. Un
résultat vide signifie que les deux invariants sont satisfaits. On joint chaque arc à la source et à la
cible pour comparer leurs colonnes `époque` et `sortie`.
**Rédaction.** La violation de A3 est `époque` $[$ source$] >$ `époque` $[$ cible$]$ ; celle de A4 est
`époque` $[$ source$] =$ `époque` $[$ cible$]$ et `sortie` $[$ source$] <$ `sortie` $[$ cible$]$.

`SELECT a.source, a.cible`
`FROM arcs AS a`
```
JOIN sommets AS ss ON a.source = ss.id
JOIN sommets AS sc ON a.cible = sc.id
WHERE ss.époque > sc.époque
OR (ss.époque = sc.époque AND ss.sortie < sc.sortie);
```
Si cette requête ne renvoie aucune ligne, A3 et A4 sont vérifiés ; sinon les lignes renvoyées sont les
arcs fautifs. $\square$

**Commentaire du correcteur.** Pièges : oublier la double jointure (il faut les colonnes de la
source et de la cible), et mal traduire A4 (le cas d'égalité d'époques est une condition, pas une
implication à écrire telle quelle : on cherche les contre-exemples).

**Question 16**

**Stratégie.** Un sommet dénote un arbre binaire dont les feuilles sont des sommets libres. Un tel
arbre est entièrement déterminé par l'ensemble des couples $($ mot$,$ feuille$)$ où le mot est la suite des
étiquettes $0/1$ lues le long d'une branche maximale. On calcule donc, par une récursion linéaire, la
table de tous les chemins étiquetés partant de chaque sommet, on en extrait ceux qui aboutissent à
un sommet libre, et l'on compare les ensembles obtenus deux à deux par double inclusion.
Remarque de périmètre. Le §3.1 du programme énumère limitativement les constructions SQL
exigibles ; `WITH RECURSIVE` et l'opérateur de concaténation `||` n'y figurent pas. Aucune requête de
profondeur de jointure bornée ne peut répondre à la question, la forme normale étant de profondeur
non bornée : je les emploie donc, en les signalant, et j'indique ci-dessous précisément ce qu'ils
calculent. On notera qu'il n'y a en revanche pas besoin de `CAST`.
**Rédaction.**
```
WITH RECURSIVE chemins(départ, mot, courant) AS (
– amorce : le chemin vide depuis chaque sommet
SELECT id, ”, id FROM sommets
UNION ALL
– un sommet lié est transparent : on avance sans allonger le mot
SELECT c.départ, c.mot, a.cible
```

`FROM chemins AS c`
```
JOIN sommets AS s ON s.id = c.courant AND s.degré = 1
JOIN arcs AS a ON a.source = c.courant
UNION ALL
– un sommet interne allonge le mot de son étiquette
SELECT c.départ, c.mot || a.étiquette, a.cible
FROM chemins AS c
JOIN sommets AS s ON s.id = c.courant AND s.degré = 2
JOIN arcs AS a ON a.source = c.courant
),
feuilles(départ, mot, feuille) AS (
SELECT c.départ, c.mot, c.courant
FROM chemins AS c
JOIN sommets AS f ON f.id = c.courant AND f.degré = 0
)
SELECT s.id, t.id
FROM sommets AS s JOIN sommets AS t ON s.id < t.id
WHERE NOT EXISTS (
SELECT mot, feuille FROM feuilles WHERE départ = s.id
EXCEPT
SELECT mot, feuille FROM feuilles WHERE départ = t.id)
AND NOT EXISTS (
SELECT mot, feuille FROM feuilles WHERE départ = t.id
EXCEPT
SELECT mot, feuille FROM feuilles WHERE départ = s.id)
LIMIT 1;
```
Récursion linéaire. Chacun des deux termes récursifs ne référence `chemins` qu'une seule fois.
C'est une contrainte des moteurs SQL, non un détail de style : une formulation qui joindrait deux
copies de la table récursive (pour recoller les deux cibles d'un sommet interne en une seule ligne) est
rejetée à l'analyse — « multiple references to recursive table » sous SQLite comme sous PostgreSQL
— et ne calculerait de toute façon rien, la sémantique de la working table ne rendant disponible à
chaque itération que les lignes produites au tour précédent.
Invariant d'itération. Notons $\mathcal{T}_{i}$ le contenu de `chemins` après $i$ itérations. On montre par
récurrence sur $i$ que

$\mathcal{T}_{i} = \bigl\{(s,w,u) : u$ est atteint depuis $s$ en $i$ arcs, en lisant le mot $w\bigr\}.$

$\mathcal{T}_{0}$ est l'ensemble des triplets $(s,\epsilon,s)$, conforme. L'hérédité est exactement la lecture des deux termes
récursifs : depuis un sommet lié on suit l'unique arc sans allonger $w$, depuis un sommet interne on
suit chacun des deux arcs en concaténant son étiquette. Comme $G$ est fini et acyclique (A1), aucun
chemin ne dépasse la longueur $\vert S\vert$ : $\mathcal{T}_{i} = \emptyset$ pour $i > \vert S\vert$ et l'itération atteint son point fixe, donc la
requête termine.
Correction. Par l'invariant, `feuilles` contient exactement les couples $(w,\ell)$ tels que la branche
$w$ issue de $s$ aboutisse au sommet libre $\ell$ : c'est l'ensemble $R(s)$ des branches maximales de $fn(s)$.
Un arbre binaire fini dont chaque nœud interne a exactement les deux fils $0$ et $1$ est déterminé par
$R$ : deux arbres distincts diffèrent soit par l'ensemble des mots (l'un a une branche que l'autre n'a
pas), soit par la feuille au bout d'un mot commun. Donc

$fn(s) = fn(t) \Leftarrow\Rightarrow R(s) = R(t) \Leftarrow\Rightarrow R(s) \backslash R(t) = \emptyset$ et $R(t) \backslash R(s) = \emptyset,$

ce que traduisent littéralement les deux `NOT EXISTS ( ... EXCEPT ...)`. La condition `s.id` $<$ `t.id`
assure $s /= t$ et évite les doublons ; `LIMIT 1` en renvoie une paire s'il en existe. $\square$

**Commentaire du correcteur.** C'est la question terminale, la plus difficile. Pièges : croire
qu'une jointure de profondeur fixe suffit (la forme normale est de profondeur non bornée) ; oublier
que les chaînes canoniques peuvent être de taille exponentielle (correct mais coûteux — c'est le
pendant SQL de la Q10, à contraster avec le partage de la Q11) ; ne pas garantir $s /= t$ (le **id** $<$ **id**
assure la distinction et évite les doublons).
