# Corrigé — Épreuve d'Algorithmique et Informatique

Banque « Agro-Véto », concours d'admission 2026 — filière TB

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le périmètre d'informatique attendu en filière TB tel qu'il
se déduit du sujet lui-même, et sur les pièges intrinsèques de la question — jamais sur une statistique
ou une remarque de jury.

**Thème et fil directeur.** Le sujet est une monographie sur la distance d'édition (ou distance de
Levenshtein) entre deux chaînes de caractères : le nombre minimal d'insertions, de suppressions
et de substitutions permettant de passer de la première à la seconde. L'épreuve dure 45 minutes
et se déroule en cinq temps qui forment un enchaînement pédagogique très net, chacun préparant
strictement le suivant.
La partie I est purement instrumentale : elle demande d'écrire, sur le modèle fourni de
`substitution`, les deux autres briques élémentaires `suppression` et `insertion` à l'aide du slicing
et de la concaténation — l'immutabilité des chaînes de caractères de Python interdisant toute
écriture en place. Ces trois fonctions sont ensuite réutilisées textuellement dans les parties II et V :
les rater, c'est compromettre un tiers du sujet.
La partie II construit l'algorithme naïf : on engendre par vagues successives l'ensemble des mots
à distance $1$, puis $2$, etc. de `mot1`, et l'on s'arrête à la première vague contenant `mot2`. C'est un
parcours en largeur de l'espace des chaînes. La question 4 fait mesurer, sur un exemple numérique
explicite, l'explosion combinatoire : le nombre d'appels croît d'un facteur voisin de $9n$ par vague.
C'est la seule question du sujet où l'on compte à la main, et c'est le cœur « raisonnement » de
l'épreuve.
La partie III installe la solution efficace, la programmation dynamique : la relation de récurrence sur $D(i,j)$, distance d'édition des préfixes mot1[:i] et mot2[:j], est entièrement fournie par
l'énoncé; il reste à la remplir dans un tableau $(n+1)\times(p+1)$. On y trouve un exercice de construction de matrice à la main (question 5), un exercice de lecture critique de code sur quatre variantes
d'initialisation (question 6, où se cache le piège classique de l'aliasing en Python), puis le remplissage
du squelette de `matrice_levenshtein` (question 7) et son exploitation (question 8).
La partie IV est une application immédiate : un correcteur orthographique qui renvoie tous les
mots du dictionnaire situés à distance minimale du mot saisi. Une seule question, mais qui teste la
maîtrise du schéma « recherche d'un minimum et de tous ses réalisateurs ».
La partie V ferme la boucle : la matrice $D$ ne donne pas seulement la valeur de la distance,
elle permet de reconstruire une suite d'opérations optimale, en remontant de $(n,p)$ à $(0,0)$. La
question 10 demande de faire cette remontée à la main sur l'exemple de la question 5 — et d'exhiber
toutes les suites minimales, donc de repérer les endroits où plusieurs remontées sont légitimes; la
question 11 code cette remontée, et réutilise les trois fonctions de la partie I.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit des
dépendances internes du sujet et du format court (45 minutes) :
— **Traiter la question 1 en premier, sans exception.** Elle coûte deux lignes et conditionne les
questions 3 et 11, où l'on doit appeler `suppression` et `insertion` avec les bons arguments. Un

candidat qui hésite sur la signature de ces fonctions perdra le fil partout ailleurs.
— **Les questions 2, 6, 7, 8 et 9 sont les plus rentables** : ce sont des complétions de code
guidées, sans calcul, où l'énoncé fournit tout le raisonnement. Elles représentent à elles seules la
moitié des points et se traitent en une quinzaine de minutes.
— **La question 4 est la plus coûteuse en temps de réflexion** par rapport à son poids apparent :
il faut lire l'indentation exacte du code de la question 3 pour compter correctement les `append`,
et ne pas oublier que la liste `Dict[d]` contient des doublons. La traiter après avoir répondu à la
question 3, jamais avant.
— **La question 5 (matrice** $6 \times 7$ **à remplir) doit être faite au brouillon**, puis recopiée :
c'est un calcul de $30$ cases où une erreur en haut à gauche se propage à tout le tableau, et la
question 10 s'appuie exactement sur ce tableau. Une matrice fausse en 5 entraîne mécaniquement
une question 10 fausse.
— **Les parties III, IV et V sont enchaînées** : `matrice_levenshtein` (Q7) sert dans `distance`
(Q8), qui sert dans `correcteur_orthographique` (Q9), et la matrice sert encore en Q10 et Q11.
En revanche les parties I et II peuvent être abandonnées sans bloquer III–V, sauf la question 1.
— **Ordre conseillé** : 1, 2, 3, 6, 7, 8, 5, 10, 11, 9, 4. On repousse en fin de copie les deux questions
« à la main » les plus chronophages (4 et 10), en ayant sécurisé d'abord tout le code.

**Conventions de rédaction.** Dans toute la copie, `mot1` est de longueur $n$, `mot2` de longueur $p$, et
l'on note $d(u,v)$ la distance d'édition entre deux chaînes $u$ et $v$. Tous les codes proposés sont écrits
en Python 3 et sont exécutables tels quels; l'annexe rassemble le programme complet.
## Partie I : Implémentation des opérations

L'énoncé rappelle le point technique décisif : **les chaînes de caractères de Python sont non**
**mutables**. L'instruction `mot[i] = c` lève une exception `TypeError: 'str' object does not support item assignment`.
On ne modifie donc jamais une chaîne : on en fabrique une nouvelle par découpage (slicing) et
concaténation. Les trois découpages utiles sont

`mot[:i]`$,$ `mot[i:]` $,$ `mot[i+1:]`$.$
$a\{_{0a1}\}_{\cdot\cdot}\{_{\cdot a_{i-}}\}_{1} a_{i}\{_{a_{i+}}\}_{1\cdot}\{_{\cdot\cdot an}\}_{-1} \{_{a_{i+1}}\}_{\cdot\cdot}\{_{\cdot an-1}\}$

Le schéma suivant résume la position du point de coupe pour chacune des trois opérations sur la
chaîne `agro` (donc $n = 4$).

$0 1 2 3 4$ indices d'insertion : $i \in \left[0,n\right]$

**mot a g r o**

$0 1 2 3$ indices de suppression / substitution : $i \in \left[0,n - 1\right]$

Les indices d'insertion pointent entre les caractères (il y en a $n+1$); les indices de suppression et de substitution
désignent un caractère (il y en a $n$).

**Question 1**

**Stratégie.** On calque la structure de la fonction `substitution` fournie : préfixe $+$ (éventuel
nouveau caractère) $+$ suffixe. Toute la difficulté tient au choix de l'indice de reprise du suffixe :
`mot[i+1:]` si l'on « consomme » le caractère d'indice $i$ (suppression, substitution), `mot[i:]` si on le
conserve (insertion).

**Rédaction.**

le paré)cSèduepperteslesisounffi. Sxuepqpuriimleesruliet,ceanrascatuèrteandt'ilnedcicaera $i$ c $\in$ tèr $\left[$ e $0,$ lu $n$ i-$-$ m $1$ ê $\right]$ mreev:ient à concaténer le préfixe qui

`def suppression(mot,i):`
`return mot[:i] + mot[i+1:]`

Vérification sur les trois exemples de l'énoncé avec `mot` $=$ `'agro'` :

$\frac{i mot[:i] + mot[i+1:] résultat}{0 '' + 'gro' 'gro'}$

$2$ `'ag' + 'o' 'ago'`
$3$ `'agr' + '' 'agr'`

Les trois valeurs coïncident avec celles annoncées par l'énoncé.
alondgobun)ecuIpnros $i$ eurerttiloolenn.gsuuIffineusxérer $n$ edr $+$ élbe $1$ u.ctaanratcàtèlr'eind `c` icàe l $i$'i:naduicceun $i$ c $\in$ ar $\left[$ a $0$ c$,$ t $n$ èr $\right]$ erdevei `m` en `o` t `t` àn'epsltacpeerrd `c` ue,nlatrechaleînperoéfibxteenudee

`def insertion(mot,i,c):`
`return mot[:i] + c + mot[i:]`

Vérification sur `mot` $=$ `'agro'` :

$\frac{i mot[:i] + c + mot[i:] résultat}{0 '' + '*' + 'agro' '*agro'}$

$2$ `'ag' + '*' + 'ro' 'ag*ro'`
$4$ `'agro' + '*' + '' 'agro*'`
```
suppression(mot,i) = mot[:i] + mot[i+1:]` $;$ `insertion(mot,i,c) = mot[:i] + c + mot[i:]
```
$\square$

**Commentaire du correcteur.** L'erreur quasi mécanique consiste à écrire `mot[:i] + c + mot[i+1:]`
pour l'insertion : c'est exactement la fonction `substitution` donnée en exemple juste au-dessus,
et le candidat ne s'en aperçoit pas parce que le code tourne sans erreur. Il faut se raccrocher aux
longueurs : une insertion allonge la chaîne d'un caractère, une substitution la laisse inchangée, une
suppression la raccourcit d'un caractère. Deuxième point de vigilance, plus subtil : les tranches de
Python ne lèvent jamais d'exception, même hors bornes (`'agro'[:12]` vaut `'agro'`, `'agro'[12:]`
vda'eurtre`'` u`'` r):. cU'enst ipnrdéicciesémerernontépopurroqduuoiitledsondcomuaninreéssu $\left[0$ lt$,$ a $n$ t $\right]$ spioleunrcli'eiunsseemrteionnt eftau $\left[$ x $0,$, $n$ ja$-$ m $1$ a $\right]$ ispouunr mlesesdseaugxe

autres sont énoncés explicitement. Enfin, on ne demandait pas de traiter le cas d'un `c` de longueur
$/= 1$; ajouter une vérification n'est pas pénalisant, mais fait perdre du temps sur une épreuve de 45
minutes.
## Partie II : Résolution naïve par force brute

**Question 2**

**Stratégie.** Il s'agit d'un parcours de la chaîne caractère par caractère, en n'ajoutant à la liste
résultat que les caractères pas encore rencontrés : le test d'appartenance `not in` sur la liste `L` en
construction suffit.
**Rédaction.** On complète les lignes 4 et 5 :

`def lettres(mot):`
`L = []`
`for car in mot:`
`if car not in L: # ligne 4`
`L.append(car) # ligne 5`
`return L`

Justification. À chaque tour de boucle, l'invariant est : « `L` contient, sans répétition et dans l'ordre
de première apparition, exactement les caractères déjà parcourus de `mot` ». Il est vrai avant la boucle
( `L` vide, aucun caractère parcouru). S'il est vrai avant de traiter `car` : soit `car` est déjà dans `L` et on
ne fait rien — il était déjà présent une fois exactement — soit il n'y est pas et on l'ajoute en queue,
donc une seule fois et après tous ses prédécesseurs. En sortie de boucle, tous les caractères ont été
parcourus : `L` est bien la liste demandée.
Vérification sur l'exemple. Pour `'concours'`, les caractères sont successivement `c`, `o`, `n`, `c`, `o`, `u`,
`r`, `s`; les deuxièmes occurrences de `c` et `o` sont écartées et l'on obtient
```
lettres('concours') = ['c','o','n','u','r','s']
```
conforme à l'énoncé. $\square$

**Commentaire du correcteur.** Trois réflexes sont testés ici. Premièrement, l'opérateur `in` s'applique aussi bien à une chaîne qu'à une liste; écrire if car not in mot au lieu de if car not in L
est l'erreur d'étourderie la plus fréquente et rend le test toujours faux, donc la liste pleine de doublons. Deuxièmement, la tentation d'écrire return list(set(mot)) : le résultat est correct comme
ensemble mais l'ordre n'est pas garanti, alors que l'énoncé impose par son exemple l'ordre de première
apparition — et cet ordre est ensuite utilisé pour engendrer les mots de `Dict[d]`. Troisièmement, le
cleoûntom: lberteesdte `c` c `a` a `r` ra `n` c `o` tè `t` re `i` s `n` di `L` steinstctlsin. éSauirreuennalalpthaaiblleetdde'A `L`,DdNon(c $k$ la $\leq$ fo $4$ n)cotuionuneestlaenng $O$ ue $(\vert$ `m` n `o` a `t` tu $\vert\times$ rel $k$ le$)$ o( $k$ ù $\leq k$ e $4$ s $0$ t

environ), c'est parfaitement négligeable : il n'y avait pas lieu d'optimiser.

**Question 3**

**Stratégie.** Il faut d'abord lire l'indentation du squelette fourni pour savoir à quel niveau se situe
chaque `append`, puis attribuer à chacun l'opération qui lui revient, de sorte que les trois opérations
soient toutes engendrées, et à tous les indices licites.
**Rédaction.** Le squelette a la structure d'imbrication suivante :

ligne niveau instruction rôle

98 `fwohrilemot ffoorr imoitnirnanDgiec(tl[edn-(1m]o:t)):` o $i$ ndépcarritco $\left[$ u $0$ r$,$ t $n$ l$-$ es $1$ m $\right]$ ots de la vague précédente

10 `for i Dict[d].append(...)` sans `car` : suppression
11 `for i for car in lettres_mot2:`
12 `for car Dict[d].append(...)` substitution à l'indice $i$
13 `for car Dict[d].append(...)` insertion à l'indice $i$
14 `for mot for car in lettres_mot2:` hors boucle sur $i$
15 `for car Dict[d].append(...)` insertion à l'indice $n$ (dernière position)

lL'eextpéoriineturd $\left[$ édceis $\right]$ liaf ebsotuqculeesluarli $i$ g.nCeo1m4meest $i$ innedednétcéreitaquume ê $\left[0$ m$,$ e $n$ n$-$ iv $1$ e $\right]$ aualoqruseqluaelilg'innese9rti:oenlleademstetdo $n$ n $+$ c à $1$

positions $0,n$ , cette dernière boucle est là pour traiter la position manquante $i = n$, c'est-à-dire
l'ajout en fin de chaîne. Le code complété est donc :

`def force_brute(mot1,mot2):`

`Dict = {0:[mot1]}`
`d = 0`
`lettres_mot2 = lettres(mot2)`
`while True:`
`d += 1`
`Dict[d] = []`
`for mot in Dict[d-1]:`
`for i in range(len(mot)):`
```
Dict[d].append(suppression(mot,i)) # ligne 10
for car in lettres_mot2:
Dict[d].append(substitution(mot,i,car)) # ligne 12
Dict[d].append(insertion(mot,i,car)) # ligne 13
for car in lettres_mot2:
Dict[d].append(insertion(mot,len(mot),car)) # ligne 15
if mot2 in Dict[d]:
return d
```
`L10 : suppression(mot,i)`
`L12 : substitution(mot,i,car)`
`L13 : insertion(mot,i,car)`
```
L15 : insertion(mot,len(mot),car)
```
$\square$

Correction de l'algorithme. Notons $E_{d}$ l'ensemble des chaînes apparaissant dans la liste `Dict[d]`.
Le code garantit que $E_{d}$ est exactement l'ensemble des chaînes obtenues à partir d'un élément de
$E_{d-1}$ par une opération élémentaire dont les caractères insérés ou substitués appartiennent à `mot2`.
On montre par récurrence que $E_{d} \supseteq \{u : d($ `mot1`$,u) = d$ et $u$ atteignable de façon optimale $\}$; en
particulier `mot2` $\in E_{d}$ pour $d = d($ `mot1`$,$ `mot2`$)$ et pour aucun $d$ plus petit. La boucle `while True`
s'arrête donc, et renvoie bien la distance.
**Commentaire du correcteur.** Cette question est une question de lecture avant d'être une
question de code : tout est dans l'indentation. Trois erreurs typiques. (i) Placer l'insertion à la ligne 12
et la substitution à la ligne 13 : c'est sans conséquence, les deux appels étant dans la même boucle,
et cette permutation ne peut pas être pénalisée. (ii) Écrire à la ligne 15 `insertion(mot,i,car)` :
la variable `i` existe encore après la boucle (elle vaut $n - 1$ en Python), le code tourne, mais on
engendre deux fois les insertions en position $n - 1$ et jamais celles en position $n$ — donc on ne
peut jamais allonger un mot par la droite, et l'algorithme boucle indéfiniment sur certains couples.
C'est l'erreur qui coûte le plus cher, car elle contamine aussi la question 4. (iii) Restreindre les
insertions et substitutions aux caractères de `mot2` est une optimisation fournie par l'énoncé, pas une
approximation : on ne pénalise pas un candidat qui la justifie, mais il ne fallait pas la remettre en
cause. Enfin, remarquons qu'aucune déduplication n'est faite : `Dict[d]` est une liste qui contient des
doublons — notamment `mot` lui-même, obtenu en le substituant par son propre caractère. Ce point
est ce qui fait la difficulté de la question suivante.

**Question 4**

**Stratégie.** On compte les `append` exécutés, et non les chaînes distinctes produites : l'énoncé
demande le « nombre d'éléments de la liste », or `append` ajoute inconditionnellement. On établit
d'abord une formule générale donnant le nombre d'appels engendrés par un mot de longueur $m$, puis
on l'applique deux fois.
**Rédaction.** Ici `mot1` $=$ `'ACG'` et `mot2` $=$ `'AGCTT'`, donc

`lettres_mot2` $=$ `lettres('AGCTT')` $= [$`'A'`$,$`'G'`$,$`'C'`$,$`'T'`$], k := \vert$ `lettres_mot2` $\vert = 4.$

Formule générale. Soit `mot` une chaîne de longueur $m$ traitée dans le corps de la boucle de la
ligne 8. Les `append` exécutés sont :
— lliognngeue1u0r: $m$ un$-$ e $1$ su;ppression pour chaque $i \in \left[0,m - 1\right]$, soit $m$ appels, produisant des chaînes de

— ligne 12 : une substitution pour chaque couple $(i,$ `car`$)$, soit $k m$ appels, produisant des chaînes
— ldliogennlgeoune1gu3ure: $m$ uur $+$ n $m$ e $1$;i;nsertion pour chaque couple $(i,$ `car`$)$ avec $i \in \left[0,m - 1\right]$, soit $k m$ appels, de

— ligne 15 : une insertion en position $m$ pour chaque `car`, soit $k$ appels, de longueur $m + 1$.
Au total, un mot de longueur $m$ engendre

$N(m) = m + km + km + k = (2k + 1)m + k k=_{=4} 9m + 4$

éléments, répartis en $m$ chaînes de longueur $m-1$, $km$ de longueur $m$ et $k(m+1)$ de longueur $m+1$.
a) Nombre d'éléments de **Dict[1]**. La liste `Dict[0]` ne contient que `mot1` $=$ `'ACG'`, de longueur
$m = 3$. Donc $\vert$ `Dict[1]` $\vert = N(3) = 9 \times 3 + 4 = 27 + 4 = 31.$

$\vert$ `Dict[1]` $\vert = 31$

b) Répartition par longueur. D'après le décompte ci-dessus, avec $m = 3$ et $k = 4$ :

longueur $2$ (suppressions) $3$ (substitutions) $4$ (insertions)

nombre $m = 3 km = 4 \times 3 = 12 k(m + 1) = 4 \times 4 = 16$

et l'on retrouve bien $3 + 12 + 16 = 31$.

$3$ chaînes de longueur $2, 12$ de longueur $3, 16$ de longueur $4$

c) Nombre d'éléments de **Dict[2]**. La liste `Dict[2]` est obtenue en appliquant le même traitement
à chacun des $31$ éléments de `Dict[1]`, doublons compris. Par additivité,

$\vert$ `Dict[2]` $\vert = \sum_{mot\in Dict[1]}N(\vert$ `mot` $\vert) = 3N(2) + 12N(3) + 16N(4).$

Or $N(2) = 9 \times 2 + 4 = 22$, $N(3) = 31$ et $N(4) = 9 \times 4 + 4 = 40$. Donc

$\vert$ `Dict[2]` $\vert = 3 \times 22 + 12 \times 31 + 16 \times 40 = 66 + 372 + 640 = 1078.$

$\vert$ `Dict[2]` $\vert = 1078$
$\square$

$12 \times$ Co $3$ n $+$ trô $1$ l $6$ e. $\times$ O $4$ n $=$ pe $6$ ut $+$ vé $3$ r $6$ ifi $+$ er $6$ a $4$ u $=$ tre $1$ m $0$ e $6$ n,td:'o $\sum$ ù $N9 \times(\vert$ `m` $1$ `o` $0$ `t` $6\vert)+=1924\sum=\vert$ `m` $9$ `o` $5$ `t` $4\vert ++41\times243=1$, a $1$ v $0$ e $7$ c $8$. $\sum$ Le $\vert$ `m` s `o` d `t` e $\vert$ u $=$ x $3$ ca $\times$ lc $2$ u $+$ ls

concordent.
vaguOerdsreeuldeemgernatnqdueeur`'`. `A` E `G` n `CT` p `T` o`'` uarspupiavraanîtt,:olna tdriosutavnercaeitd' $\vert$ é `D` d `i` i `c` t `t` io `[` n `3]` d $\vert$ e $=$`'A` $4$ `C` $2$ `G` $5$`'` $62$ à, `'` e `A` t `G` c `C`'e `T` s `T` t`'` àvaceutttedotnrocis $3$ iè.mLee

graphique ci-dessous met en évidence la croissance géométrique, de raison voisine de $9m$ :

) $t_{aille} d_{e} l_{a} l_{iste} D_{ict[d]}$
g
ol $6$
el $10$
le
hcé $4$
$\vert$ (**]** $10$

**d** $2$
**[t** $10$
**c**
**i**
$\vert$ **D** $10^{0} 0 1 2 3 4$

vague $d$

Croissance de la vague $d$ pour **mot1** =**'ACG'** et $k = 4$ caractères; les valeurs $d \geq 4$ sont des ordres de grandeur
obtenus en itérant $N(m) = 9m + 4$. L'alignement quasi parfait sur une droite en échelle logarithmique signe
une croissance exponentielle.

**Commentaire du correcteur.** C'est la question qui discrimine le plus. Quatre pièges, par ordre
de gravité décroissante. (i) **Compter des chaînes distinctes.** On serait tenté de dire « il y a $3$
suppressions possibles, $3\times3 = 9$ substitutions réellement modifiantes (on exclut la substitution d'un
caractère par lui-même)...». C'est répondre à une autre question : **Dict[1]** est une liste construite
par **append**, elle contient les doublons. Ainsi **'ACG'** y figure trois fois (substitution de **'A'** par **'A'**, de
**'C'** par **'C'**, de **'G'** par **'G'**), et l'on ne compte que $26$ chaînes distinctes pour $31$ éléments. Le mot
« éléments de la liste » de l'énoncé tranche : la réponse est $31$. (ii) **Oublier la ligne 15**, c'est-à-dire
compter $4\times3 = 12$ insertions au lieu de $16$ : on obtient $27$ au lieu de $31$, puis un résultat faux en c).
L'indication de l'énoncé (« les chaînes de **Dict[1]** ne peuvent être que de longueurs 2, 3 ou 4 »)
est justement là pour inviter à trier par longueur et à repérer les $n + 1$ positions d'insertion. (iii)
**O** flaer **u** qa **b** iut **l** e **i** ss **e** it **r** itoo **q** nu **u** sb **e**)le $N$—s m **d** co **é**'te **p** ss **e** td **n** pe **d** r **D** é **id** ci **ce** s **t** é **l[** m **a1** e**]l** n **o** ta **n** vl **g** a'a **u** ier **e** nt **u** itc **r** ulaleatltoiénocngruirbee)u $\rightarrow\vert$ r **D** d **i** c **c**)e **t** v **m[** o **o2** u **t]** l **1** $\vert$ u. $=$ eIlp $3$ faa $1$ ru $\times$ lt' $3$ épn $1$ oon $=$ ndc $9$ éér $6$.e $1$ (ri:vpc)a're **C** slta **o** l **n** reé **f** c **o** pa **n** alrc **d** tu **r** itl **e** iqo $k$ un'od **e** ne **t**

**la longueur de mot2**. Ici **mot2 = 'AGCTT'** est de longueur $5$ mais ne contient que $k = 4$ caractères
dquisetsinticotns 2(lees**'** t **T** l**'** à pesoturdoçuab. lé); utiliser $5$ donne $31 \rightarrow 3 + 15 + 20 = 38$. La fonction **lettres** de la

Une réponse complète explicite la formule $N(m) = (2k + 1)m + k$, la répartition par longueur,
et signale que le comptage inclut les doublons : c'est ce qui distingue une copie qui a compris
l'algorithme d'une copie qui a compté au hasard.
## Partie III : Résolution par programmation dynamique

PouRr a $i$ p $\in$ pe $\left[$ l $0$ o$,$ n $n$ s $\right]$ leat r $j$ el $\in$ at $\left[$ i $0$ o$,$ n $p\right]$ d,e récurrence donnée par l'énoncé, qui sera utilisée dans toute la suite.

$\left\{\right\}j$ si $i = 0,$

$D(i,j) = \left\{i$ si $j = 0,$

$\right\}D(i - 1,j - 1)$ si $i > 0, j > 0$ et **mot1[i-1]** $=$ **mot2[j-1]**$,$
$\left\{1 + min\bigl(D(i,j - 1), D(i - 1,j), D(i - 1,j - 1)\bigr)$ si $i > 0, j > 0$ et **mot1[i-1]** $/=$ **mot2[j-1]**$.$

Les trois termes du minimum correspondent respectivement à une insertion (on vient de la gauche),
à une suppression (on vient du haut) et à une substitution (on vient de la diagonale) :

s si **mot1[i-1]** $=$ **mot2[j-1]** :
$D(i - 1,j -u_{bs}1_{t}) D(i - 1,j)$ recopie directe $D(i,j) = D(i - 1,j - 1)$,
ituti sans coût.
on( suppression ( $+1$)
$+1$)

$D(i,j -_{in}1_{s})_{ertion} (_{+1}D_{)}(i,j)$

Les trois provenances possibles d'une case du tableau, et leur coût.

**Question 5**

**Stratégie.** On dresse le tableau à $n+1 = 6$ lignes (indexées par les préfixes de `mot1` $=$ `'ACTCT'`)
et $p + 1 = 7$ colonnes (préfixes de `mot2` $=$ `'AGTCAG'`), on remplit la première ligne par $0,1,...,6$ et
la première colonne par $0,1,...,5$, puis on parcourt ligne par ligne en appliquant la récurrence.
**Rédaction.** On note `mot1` $= a_{0}a_{1}a_{2}a_{3}a_{4} =$ `ACTCT` et `mot2` $= b_{0}b_{1}b_{2}b_{3}b_{4}b_{5} =$ `AGTCAG`.
Ligne $i = 1$ (caractère $a_{0} =$ A).

— $j = 1$ : $b_{0} =$ `A` $= a_{0}$, donc $D(1,1) = D(0,0) = 0$.
— $j = 2$ : $b_{1} =$ `G` $/=$ `A`, donc $D(1,2) = 1 + min(D(1,1),D(0,2),D(0,1)) = 1 + min(0,2,1) = 1$.
—— $jj == 34$ :: $bb_{3}^{2} ==$ `TC` $/=/=$ `AA`,, $DD\left(11,,34\right) == 11 ++ mmiinn\left(12,,34,,23\right) == 23$..

— $j = 5$ : $b_{4} =$ `A` $= a_{0}$, donc $D(1,5) = D(0,4) = 4$.
— $j = 6$ : $b_{5} =$ `G` $/=$ `A`, $D(1,6) = 1 + min(4,6,5) = 5$.
Ligne $i = 2$ (caractère $a_{1} =$ C). $D(2,1) = 1+min(D(2,0),D(1,1),D(1,0)) = 1+min(2,0,1) = 1$;
$D(2,2) = 1+min(1,1,0) = 1$; $D(2,3) = 1+min(1,2,1) = 2$; $b_{3} =$ `C` $= a_{1}$ donc $D(2,4) = D(1,3) =$
$2$; $D(2,5) = 1 + min(2,4,3) = 3$; $D(2,6) = 1 + min(3,5,4) = 4$.
Ligne $i = 3$ (caractère $a_{2} =$ T). $D(3,1) = 1 + min(3,1,2) = 2$; $D(3,2) = 1 + min(2,1,1) = 2$;
$b_{2} =$ `T` $= a_{2}$ donc $D(3,3) = D(2,2) = 1$; $D(3,4) = 1+min(1,2,2) = 2$; $D(3,5) = 1+min(2,3,2) =$
$3$; $D(3,6) = 1 + min(3,4,3) = 4$.
Ligne $i = 4$ (caractère $a_{3} =$ C). $D(4,1) = 1 + min(4,2,3) = 3$; $D(4,2) = 1 + min(3,2,2) = 3$;
$D(4,3) = 1+min(3,1,2) = 2$; $b_{3} =$ `C` $= a_{3}$ donc $D(4,4) = D(3,3) = 1$; $D(4,5) = 1+min(1,3,2) =$
$2$; $D(4,6) = 1 + min(2,4,3) = 3$.
Ligne $i = 5$ (caractère $a_{4} =$ T). $D(5,1) = 1 + min(5,3,4) = 4$; $D(5,2) = 1 + min(4,3,3) = 4$;
$b_{2} =$ `T` $= a_{4}$ donc $D(5,3) = D(4,2) = 3$; $D(5,4) = 1+min(3,1,2) = 2$; $D(5,5) = 1+min(2,2,1) =$
$2$; $D(5,6) = 1 + min(2,3,2) = 3$.
D'où la matrice complète :

`A G T C A G`
$\frac{j 0 1 2 3 4 5 6}{0 0 1 2 3 4 5 6}$

`A` $1 1 0 1 2 3 4 5$
`C` $2 2 1 1 2 2 3 4$
`T` $3 3 2 2 1 2 3 4$
`C` $4 4 3 3 2 1 2 3$
`T` $5 5 4 4 3 2 2 3$

La case en bas à droite donne la distance cherchée :

$d($`'ACTCT'`$,$`'AGTCAG'`$) = D(5,6) = 3$

$\square$

Contrôle de vraisemblance. Trois opérations suffisent effectivement :

substitution substitution insertion
`ACTCT` $--_{C}-_{\rightarrow}-_{G}-_{e}-_{n}-_{1}\rightarrow$ `AGTCT` $--_{T}-_{\rightarrow}-_{A}-_{e}-_{n}-_{4}\rightarrow$ `AGTCA` $--_{G}-_{e}-_{n}-_{5}\rightarrow$ `AGTCAG`$,$

et l'on ne peut pas faire moins : les longueurs diffèrent de $1$, donc au moins une insertion est
nécessaire, et `ACTCT` et `AGTCAG` diffèrent trop pour que deux opérations suffisent (ce que le tableau
démontre proprement).
**Commentaire du correcteur.** Le remplissage est mécanique, mais trois précautions évitent
l'accident. (i) **Le décalage d'indice** : la case $(i,j)$ compare `mot1[i-1]` et `mot2[j-1]`, pas `mot1[i]`
et `mot2[j]`. Écrire les caractères en marge du tableau, décalés d'une case comme dans l'exemple de
l'énoncé, supprime le risque. (ii) **Le cas d'égalité n'ajoute rien** : $D(i,j) = D(i-1,j-1)$ sans le $+1$.
L'erreur consistant à écrire $1+D(i-1,j-1)$ quand les caractères sont égaux donne ici $D(5,6) = 5$ ou $6$
et se repère à l'absence totale de « creux » diagonaux dans le tableau. (iii) **Le minimum porte sur**
**trois cases**, pas deux : oublier $D(i-1,j -1)$ dans le minimum revient à interdire les substitutions,
ce qui majore la distance. Deux vérifications gratuites en fin de calcul : chaque case diffère de ses
$\vert$ v $5$ oi$-$ sin $6$ e $\vert$ s $=$ im $1$ m $\leq$ éd $3$ ia $\leq$ tes $6$.dE'anufinp,lulsa $1$ q,ueetstliaonca1s0e r $($ é $i,$ u $j$ t$)$ ilivséarnitfiecetotuajboluerasu, $\vert i$ u$-$ ne $j\vert$ e $\leq$ rre $D$ ur $(i$ i$,$ c $j$ i$)$ se $\leq$ p $m$ ay $a$ e $x($ d $i$ e$,$ u $j)$ x—foisic:i

mieux vaut consacrer une minute au contrôle.

**Question 6**

**Stratégie.** On teste chaque candidate sur les deux critères : les dimensions $(n + 1) \times (p + 1)$ (et
non $(p + 1) \times (n + 1)$), et l'indépendance des lignes, indispensable puisqu'on va modifier les cases
une par une.
**Rédaction.** Examinons les quatre fonctions.

— `matrice_nulle_1` : `[[0]*(p+1) for k in range(n+1)]`. La compréhension de liste évalue l'expression [0](p+1) à chaque tour, donc crée $n+1$ listes distinctes de $p+1$ zéros. Dimensions et
indépendance : correctes. **Convient.**
— `matrice_nulle_2` : `[[0]*(p+1)] * (n+1)`. L'expression `[0]*(p+1)` est évaluée une seule fois ;
l'opérateur `*` sur une liste recopie les références, pas les objets. Les $n+1$ lignes sont donc un seul
et même objet. L'affectation `M[0][0] = 7` rend alors `M[i][0]` égal à $7$ pour tout $i$ : la matrice
est inutilisable. **Ne convient pas.**
— `matrice_nulle_3` : la boucle extérieure est `for i in range(p+1)` et la boucle intérieure
`for j in range(n+1)`. On construit donc $p+1$ lignes de $n+1$ zéros : c'est la matrice transposée
de celle demandée. Les lignes sont bien indépendantes, mais les dimensions sont inversées; dès
que $n /= p$ (c'est le cas ici, $n = 5$, $p = 6$), l'accès `D[n][p]` lève une `IndexError`. **Ne convient**
**pas.**
— `matrice_nulle_4` : boucle extérieure sur `range(n+1)`, intérieure sur `range(p+1)`, avec création
d'une nouvelle liste `L` à chaque tour extérieur : $n+1$ lignes indépendantes de $p+1$ zéros. **Convient.**

Seules `matrice_nulle_1` et `matrice_nulle_4` conviennent.
$\square$

Le schéma suivant illustre la différence entre `matrice_nulle_1` et `matrice_nulle_2` en mémoire :

`matrice_nulle_1` **(correct)** `matrice_nulle_2` **(piège)**

M[0] $0 0 0$ M[0]

M[1] $0 0 0$ M[1] $0 0 0$

M[2] $0 0 0$ M[2] $l_{igne réelle}^{une seule}$

À gauche, trois listes distinctes; à droite, trois références vers la **même** liste : modifier une case en modifie
trois.

**Commentaire du correcteur.** L'énoncé précise « on ne demande pas de justifier les réponses
», ce qui signifie que le barème porte sur la liste exacte des fonctions retenues : répondre « 1 et 4 »
suffit, répondre « 1, 2 et 4 » ou « 1 et 3 » est faux. Les deux pièges sont indépendants et méritent
d'être connus séparément. Le piège de l'opérateur \* sur les listes (fonction 2) est le classique absolu
de Python : il faut retenir que `[[0]*3]*4` crée quatre alias de la même ligne, alors que `[0]*3`
est parfaitement sûr parce que l'entier $0$ est immuable — la multiplication n'est dangereuse que
si l'élément répété est mutable. Un candidat qui n'a pas ce réflexe peut le retrouver en simulant
`M[0][0] = 1` sur un cas minuscule. Le piège de l'inversion des dimensions (fonction 3) demande de
lire les bornes des deux `range` et non le nom des variables de boucle : ici l'auteur a bien nommé les
compteurs `i` et `j` dans l'ordre habituel, mais leur a donné les mauvaises bornes. Comme $n /= p$ dans
tous les exemples du sujet, l'erreur est fatale; on notera toutefois qu'elle serait invisible sur deux
mots de même longueur, ce qui en fait un bug particulièrement vicieux. Enfin, il aurait été correct
— mais inutilement long — de proposer une cinquième version : on ne demandait que de trier les
quatre fournies.

**Question 7**

**Stratégie.** Chaque ligne à compléter correspond à une clause de la relation de récurrence rappelée
en tête de partie : initialisation de la matrice, condition au bord $i = 0$, condition au bord $j = 0$, cas
d'égalité des derniers caractères, cas de différence.

**Rédaction.**
```
def matrice_levenshtein(mot1,mot2):
n, p = len(mot1), len(mot2)
D = matrice_nulle(n,p) # ligne 3
for j in range(p+1):
D[0][j] = j # ligne 5
for i in range(n+1):
D[i][0] = i # ligne 7
for i in range(1,n+1):
for j in range(1,p+1):
if mot1[i-1] == mot2[j-1]:
D[i][j] = D[i-1][j-1] # ligne 11
else:
D[i][j] = 1 + min(D[i][j-1], D[i-1][j], D[i-1][j-1]) # ligne 13
return D
```

`L3 : D = matrice_nulle(n,p)`
`L5 : D[0][j] = j`
`L7 : D[i][0] = i`
`L11 : D[i][j] = D[i-1][j-1]`
```
L13 : D[i][j] = 1 + min(D[i][j-1], D[i-1][j], D[i-1][j-1])
```
$\square$

Terminaison et correction. Les deux boucles imbriquées des lignes 8–9 sont finies : la fonction
termine, en effectuant exactement $np$ tours. Pour la correction, on montre par récurrence forte sur
$i+j$ que `D[i][j]` vaut $D(i,j)$ : les lignes 4–7 traitent le cas $i = 0$ ou $j = 0$; pour $i,j \geq 1$, l'ordre de
parcours (lignes croissantes, puis colonnes croissantes) garantit que les trois cases $(i,j -1)$, $(i-1,j)$
et $(i - 1,j - 1)$ sont déjà calculées au moment où l'on calcule $(i,j)$ — c'est tout le principe de la
programmation dynamique, et c'est ce qui justifie l'ordre de remplissage imposé par l'énoncé.
Complexité. La fonction effectue $\Theta(np)$ opérations élémentaires et occupe $\Theta(np)$ cases mémoire
— à comparer à la croissance exponentielle de `force_brute` :

$\frac{force_brute matrice_levenshtein}{temps exponentiel, \approx (9n)^{d} \Theta np}$ m $n$ é $=$ m $p$ oi $=$ re $10$, $d = 5$ exponen $\sim$ tie $1$ l $0$ l $e_{9}$ (otpouértaetsiolenssvagues) $100$ o $\Theta$ p $\left($ é $n$ r $p$ a $\right)$ tions

**Commentaire du correcteur.** Les erreurs se concentrent sur trois lignes. Ligne 3 : il fallait
appeler `matrice_nulle(n,p)` — dans cet ordre, ligne d'abord — et non `matrice_nulle(p,n)`;
l'énoncé a pris soin de préciser juste avant que « une telle fonction sera appelée `matrice_nulle` », ce
qui indique clairement le nom à employer. Lignes 5 et 7 : la symétrie `D[0][j] = j` / `D[i][0] = i`
est facile à intervertir; le contrôle est immédiat sur l'exemple de l'énoncé, où la première ligne de la
matrice de `'ACT'` vers `'AGTC'` va de $0$ à $4$ (quatre colonnes, donc la longueur de `mot2`) et la première
colonne de $0$ à $3$. Ligne 13 : il faut les trois arguments du `min`, et le $+1$ à l'extérieur du minimum,
pas à l'intérieur d'un seul terme. Notons enfin que les lignes 4–5 et 6–7 auraient pu être fondues en
une seule double boucle, et que l'initialisation par `matrice_nulle` rend même la ligne `D[0][0] = 0`
redondante : ces micro-optimisations n'apportent rien et le squelette imposé était le bon guide. Une
copie qui, en plus du code, énonce la complexité $\Theta(np)$ et justifie l'ordre de parcours se distingue
nettement.

**Question 8**

**Stratégie.** Toute la difficulté est déjà résolue : la distance d'édition est, par définition posée en
tête de partie III, la case $(n,p)$ de la matrice. Il suffit d'appeler la fonction précédente et de lire la
bonne case.

**Rédaction.**

`def distance(mot1,mot2):`
```
D = matrice_levenshtein(mot1,mot2)
return D[len(mot1)][len(mot2)]
```
On peut aussi éviter le double appel à `len` :

`def distance(mot1,mot2):`
`n, p = len(mot1), len(mot2)`
```
return matrice_levenshtein(mot1,mot2)[n][p]
```

```
distance(mot1,mot2) = matrice_levenshtein(mot1,mot2)[len(mot1)][len(mot2)]
```
$\square$

Vérifications. Sur l'exemple de l'énoncé, `distance('ACT','AGTC')` renvoie $2$ (case en bas à droite
du tableau fourni); sur la question 5, `distance('ACTCT','AGTCAG')` renvoie $3$; et sur l'exemple
de l'introduction, `distance('CAGTA','AGGTC')` renvoie $3$, ce qui démontre enfin l'affirmation que
l'introduction laissait en suspens (« on pourrait se convaincre qu'elle est égale à $3$ »). Cas limites :
`distance('','abc')` $= 3$ et `distance(u,u)` $= 0$ pour toute chaîne $u$, conformément aux lignes 4–7
de la question précédente.
**Commentaire du correcteur.** Question de deux lignes, mais deux fautes possibles. (i) Renvoyer D[-1][-1] : c'est correct en Python (dernier élément de la dernière ligne) et parfaitement
acceptable, mais un candidat qui l'écrit doit être sûr de la convention des indices négatifs; `D[n][p]`
est plus explicite et se relie directement à l'énoncé (« la distance d'édition de `mot1` à `mot2` est $D(n,p)$
»). (ii) Confondre les indices et écrire `D[len(mot2)][len(mot1)]` : sur les exemples du sujet, où
$n /= p$, cela lève une `IndexError` ou renvoie une valeur fausse. Il ne fallait pas recopier ici le corps
de `matrice_levenshtein` : l'énoncé dit « en déduire », donc réutiliser. Réécrire l'algorithme perd
du temps sur une épreuve de 45 minutes et multiplie les risques d'erreur. On notera que la distance
d'édition est bien une distance au sens mathématique (symétrie, séparation, inégalité triangulaire),
ce que le sujet suggère par son nom mais ne demande pas de prouver.
## Partie IV : Application — correcteur orthographique

**Question 9**

**Stratégie.** C'est le schéma classique « minimum et liste de tous les arguments réalisant ce
minimum », en un seul parcours : on maintient à la fois la meilleure distance rencontrée `dmin` et la
liste `M` des mots l'atteignant. Quand on trouve strictement mieux, on repart d'une liste réduite au
nouveau champion; quand on égale, on ajoute.
**Rédaction.** Le code complété est :
```
def correcteur_orthographique(mot):
n = len(mot)
dmin = n+1
M = []
for chaine in Mots_Francais:
d = distance(mot,chaine) # ligne 6
if d < dmin:
dmin = d
M = [chaine] # ligne 9
elif d == dmin:
M.append(chaine) # ligne 11
return M
```
`L6 : d = distance(mot,chaine)`
`L9 : M = [chaine]`
`L11 : M.append(chaine)`

$\square$

Justification de l'initialisation. On initialise `dmin` à $n + 1$; il faut s'assurer qu'au moins un mot
de la liste passera le test `d < dmin`, faute de quoi la fonction renverrait la liste vide. Or, pour toute
chaîne $v$ de longueur $q$,
$d($ `mot`$,v) \leq max(n,q),$

$\vert$ p $n$ ui$-$ sq $q$ u $\vert$'orenstpaenutts.tEounjopuarrstiscuublisetri,tulaerlisletse $m$ `Mo` $i$ `t` $n$ `s` $(n$ `_F`$,q$ `r`$)$ `an` p `c` r `a` e `i` m `s` iecrosnctaiernatctlèeremsoptu`'` i `a` s`'` in(sdéerelronoguuesuurpp $1$ ri $\leq$ me $n$ rdleèss

que `mot` est non vide), et $d($ `mot`$,$`'a'`$) \leq n < n + 1$ : le premier test réussit. L'initialisation est donc
correcte, et `M` n'est jamais renvoyée vide.
Invariant de boucle. Avant chaque tour, `dmin` est la plus petite distance de `mot` aux mots déjà
examinés (ou $n + 1$ si aucun n'a encore été examiné), et `M` est la liste, dans l'ordre du dictionnaire, de tous les mots déjà examinés réalisant cette distance. Les trois lignes complétées préservent
exactement cet invariant : la ligne 9 écrase `M` parce que tous les anciens champions viennent d'être
détrônés, la ligne 11 complète `M` parce que l'on vient d'égaler le record. En sortie, tous les mots ont
été examinés : `M` est la réponse cherchée.
Vérification sur l'exemple. Pour `mot = 'mason'` ( $n = 5$, `dmin` initialisé à $6$), les mots `'macon'`,
`'maçon'`, `'maton'` sont à distance $1$ (une substitution) et `'maison'` aussi (une insertion du `'i'` en
position $2$). Aucun mot français n'est à distance $0$ puisque `'mason'` n'est pas un mot français. La
fonction renvoie donc bien `['macon','maçon','maison','maton']`, dans l'ordre alphabétique du
dictionnaire.
Coût. Si $N$ désigne le nombre de mots du dictionnaire (de l'ordre de plusieurs centaines de milliers
pour le français) et $\ell$ leur longueur moyenne, l'appel coûte $\Theta(N n\ell)$ : chaque appel à `distance`
reconstruit une matrice complète. Deux accélérations classiques, non demandées ici :
— t **fi** e **l** l **tr** q **a** u **g** e **e** $\vert n$ **p**$-$ **ar** $\vert v$ **l** $\vert$ **o** $\vert$ **n** $>$ **g** `d` **u** `m` **e** `i` **u** `n` **r**;: comme $d($ `mot`$,v) \geq \vert n - \vert v\vert\vert$, on peut écarter sans calcul tout mot $v$

— **abandon anticipé** : si toute une ligne de la matrice dépasse déjà `dmin`, la distance finale la
dépassera aussi (les valeurs croissent le long d'une colonne d'au plus $1$ mais ne peuvent redescendre
en dessous du minimum de la ligne), et l'on peut interrompre le calcul.
**Commentaire du correcteur.** Le piège central est à la ligne 9 : écrire `M.append(chaine)` au
lieu de `M = [chaine]`. Le code tourne, ne lève aucune erreur, et renvoie tous les mots ayant été
un jour un record — pour `'mason'` on obtiendrait une liste commençant par `'a'` (distance $4$), puis
`'abaissa'`... et ainsi de suite. C'est l'erreur qui coûte le plus cher, parce qu'elle est invisible à la
lecture rapide : il faut avoir compris que découvrir un strictement meilleur candidat invalide tous les
précédents. Deuxième point : l'ordre des tests. Le `elif` de la ligne 10 s'exécute après la mise à jour
de `dmin` de la ligne 8; si l'on inversait les deux branches, ou si l'on remplaçait `elif` par un second
`if`, le mot qui vient d'établir le record serait ajouté deux fois. Troisième point : à la ligne 6, il fallait
appeler la fonction `distance` de la question 8 — pas `force_brute`, qui serait ici astronomiquement
lente, ni `matrice_levenshtein`, qui renvoie une matrice et non un entier. Enfin, mentionner que
la validité de l'initialisation `dmin = n+1` repose sur l'existence d'un mot à distance $\leq n$ n'était pas
exigé, mais c'est typiquement le genre de remarque qui signale une copie qui a réfléchi.
## Partie V : Obtention d'une suite d'opérations minimale

**Question 10**

**Stratégie.** On part de la case $(5,6)$ et l'on remonte vers $(0,0)$ en appliquant les règles de l'énoncé.
À chaque case où `mot1[i-1]` $/=$ `mot2[j-1]`, on recense toutes les provenances $(i-1,j -1)$, $(i,j -1)$
et $(i - 1,j)$ dont la valeur vaut $D(i,j) - 1$ : chacune ouvre une branche. On explore l'arbre des
branches en entier.
**Rédaction.** On reprend la matrice de la question 5, avec `mot1` $=$ `ACTCT` ( $n = 5$) et `mot2` $=$ `AGTCAG`
( $p = 6$).

Un invariant utile. La chaîne attachée à la case $(i,j)$ par la construction de l'énoncé est

`mot` $(i,j) =$ `mot2[:j]` $+$ `mot1[i:]`$,$

c'est-à-dire : les $j$ premiers caractères sont déjà ceux de la cible, la fin est encore celle de la source.
On le vérifie aux extrémités : `mot` $(n,p) =$ `mot2` (départ de la remontée) et `mot` $(0,0) =$ `mot1` (arrivée).
Cet invariant permet de lire directement la chaîne de chaque case sans dérouler les opérations, et
sert de garde-fou tout au long de la remontée.
Case $(5,6)$, $D = 3$, chaîne AGTCAG. On compare `mot1[4]` $=$ `T` et `mot2[5]` $=$ `G` : ils diffèrent. On
teste les trois provenances :
— diagonale $(4,5)$ : $D(4,5) = 2 = D(5,6)-1$ **convient** $\Rightarrow$ substitution, dans `AGTCAG`, du caractère
d'indice $j - 1 = 5$ par `mot1[4]` $=$ `T`, d'où `mot` $(4,5) =$ `AGTCAT`;
— gauche $(5,5)$ : $D(5,5) = 2 = D(5,6) - 1$ **convient** $\Rightarrow$ suppression, dans `AGTCAG`, du caractère
d'indice $5$, d'où `mot` $(5,5) =$ `AGTCA`;
— haut $(4,6)$ : $D(4,6) = 3 /= 2$, ne convient pas.

Deux branches s'ouvrent donc. Traitons-les séparément.

Branche 1 : par $(4,5)$, chaîne AGTCAT.

— $(4,5)$, $D = 2$ : `mot1[3]` $=$ `C` $/=$ `mot2[4]` $=$ `A`. Diagonale $(3,4)$ : $D = 2 /= 1$, non; gauche $(4,4)$ :
$D = 1 = 2 - 1$, **oui**; haut $(3,5)$ : $D = 3 /= 1$, non. Une seule provenance : suppression de l'indice
$j - 1 = 4$ dans `AGTCAT` $\Rightarrow$ `mot` $(4,4) =$ `AGTCT`.
— $(4,4)$, $D = 1$ : `mot1[3]` $=$ `C` $=$ `mot2[3]`. Les caractères coïncident : on remonte obligatoirement
en diagonale, sans opération, vers $(3,3)$, chaîne inchangée `AGTCT`.
— $(3,3)$, $D = 1$ : `mot1[2]` $=$ `T` $=$ `mot2[2]`, remontée en diagonale sans opération vers $(2,2)$, chaîne
`AGTCT`.
— $(2,2)$, $D = 1$ : `mot1[1]` $=$ `C` $/=$ `mot2[1]` $=$ `G`. Diagonale $(1,1)$ : $D = 0 = 1-1$, **oui**; gauche $(2,1)$ :
$D = 1 /= 0$, non; haut $(1,2)$ : $D = 1 /= 0$, non. Substitution de l'indice $j - 1 = 1$ de `AGTCT` par
`mot1[1]` $=$ `C` $\Rightarrow$ `mot` $(1,1) =$ `ACTCT`.
— $(1,1)$, $D = 0$ : `mot1[0]` $=$ `A` $=$ `mot2[0]`, diagonale sans opération vers $(0,0)$. Arrivée.

Branche 2 : par $(5,5)$, chaîne AGTCA.

— $(5,5)$, $D = 2$ : `mot1[4]` $=$ `T` $/=$ `mot2[4]` $=$ `A`. Diagonale $(4,4)$ : $D = 1 = 2-1$, **oui**; gauche $(5,4)$ :
$D = 2 /= 1$, non; haut $(4,5)$ : $D = 2 /= 1$, non. Substitution de l'indice $j - 1 = 4$ de `AGTCA` par
`mot1[4]` $=$ `T` $\Rightarrow$ `mot` $(4,4) =$ `AGTCT`.
— $(4,4)$ : on retombe sur la case déjà étudiée, avec la même chaîne `AGTCT`. La suite de la remontée
est donc identique à celle de la branche 1 : $(3,3)$, $(2,2)$ avec substitution donnant `ACTCT`, puis
$(1,1)$ et $(0,0)$.

Aucune autre bifurcation n'apparaît : les seules cases où plusieurs provenances étaient possibles
sont $(5,6)$ (deux choix); partout ailleurs, soit les caractères coïncident et la remontée est forcée
en diagonale, soit une seule des trois valeurs vaut $D(i,j) - 1$. Il y a donc exactement **deux** suites
minimales, que l'on lit en parcourant les chaînes rencontrées de $(0,0)$ vers $(n,p)$ :
```
ACTCT` $-\rightarrow$ `AGTCT` $-\rightarrow$ `AGTCAT` $-\rightarrow$ `AGTCAG
ACTCT` $-\rightarrow$ `AGTCT` $-\rightarrow$ `AGTCA` $-\rightarrow$ `AGTCAG
```
$\square$

En détaillant les opérations, la première suite est

substitution insertion substitution
```
ACTCT` $--_{C}-_{\rightarrow}-_{G}-_{e}-_{n}-_{1}\rightarrow$ `AGTCT` $--_{A}-_{e}-_{n}-_{4}\rightarrow$ `AGTCAT` $--_{T}-_{\rightarrow}-_{G}-_{e}-_{n}-_{5}\rightarrow$ `AGTCAG
```
et la seconde $s_{ubstitution} s_{ubstitution} i_{nsertion}$
`ACTCT` $--_{C}-_{\rightarrow}-_{G}-_{e}-_{n}-_{1}\rightarrow$ `AGTCT` $--_{T}-_{\rightarrow}-_{A}-_{e}-_{n}-_{4}\rightarrow$ `AGTCA` $--_{G}-_{e}-_{n}-_{5}\rightarrow$ `AGTCAG`$.$

Les deux comportent bien $3$ opérations, en accord avec $D(5,6) = 3$ : elles ne diffèrent que par l'ordre
dans lequel on effectue la dernière substitution et l'insertion finale.
Le tableau ci-dessous représente la matrice et les deux chemins de remontée : les flèches pleines
sont communes aux deux branches, les flèches en tirets marquent la bifurcation.

$i\backslash j$ `A G T C A G`

$0 1 2 3 4 5 6$

**tronc commun**
`A` $1 0 1 2 3 4 5 b_{ranche}$ **1 :** $A_{GTCAT}$

**branche 2 :** AGTCA
`C` $2 1 1 2 2 3 4$

`T` $3 2 2 1 2 3 4$

`C` $4 3 3 2 1 2 3$

`T` $5 4 4 3 2 2 3$

Les deux chemins optimaux dans la matrice $D$, orientés du départ $(0,0)$ vers l'arrivée $(5,6)$ (la remontée
décrite par l'énoncé les parcourt en sens inverse). Un déplacement diagonal est une substitution — ou une
recopie gratuite si les caractères coïncident —, un déplacement horizontal une insertion, un déplacement
vertical une suppression.

**Commentaire du correcteur.** La question demande toutes les suites minimales : s'arrêter à une
seule, si correcte soit-elle, ne répond qu'à la moitié de la question. La méthode sûre consiste à traiter
systématiquement les trois tests à chaque case, même quand une provenance « saute aux yeux ».
Quatre pièges. (i) **Le cas d'égalité des caractères est prioritaire et exclusif** : l'énoncé impose,
lorsque `mot1[i-1]` $=$ `mot2[j-1]`, de remonter en diagonale sans opération, sans examiner les autres
provenances. On n'a donc pas à ouvrir de branche en $(1,1)$, $(3,3)$ ou $(4,4)$ même si d'autres chemins
de même coût existent mathématiquement. Un candidat qui les explorerait quand même trouverait
des suites de $3$ opérations supplémentaires, mais sortirait du cadre de « cette méthode » exigé par
l'énoncé. (ii) **Le sens de l'opération.** On remonte de `mot2` vers `mot1`, donc l'opération lue pendant
la remontée est l'inverse de celle qui figure dans la suite finale : quand la remontée « supprime » le
caractère d'indice $j - 1$, la suite lue à l'endroit insère ce caractère. La confusion est la faute la plus
répandue et produit des suites qui partent de `mot2`. (iii) **L'indice de l'opération est** $j - 1$ **(ou**
$j$**), pas** $i-1$**.** Les chaînes intermédiaires sont indexées par la position dans la cible en construction;
l'invariant `mot` $(i,j) =$ `mot2[:j]` $+$ `mot1[i:]` rappelé plus haut donne l'indice sans hésitation. (iv)
**Compter les branches.** Il faut vérifier que les branches n'engendrent pas de doublons : ici elles se
rejoignent en $(4,4)$ avec la même chaîne `AGTCT`, donc les deux suites partagent leurs deux premiers
termes et restent bien distinctes. Une copie complète présente le tableau annoté (comme ci-dessus)
et conclut explicitement « il y a exactement deux suites minimales ».

**Question 11**

**Stratégie.** Chaque branche du `if/elif` correspond à l'une des règles de remontée; on y applique
à la chaîne courante l'opération inverse décrite par l'énoncé, à l'aide des fonctions de la partie I.
L'invariant `mot` $=$ `mot2[:j]` $+$ `mot1[i:]` dicte les indices.
**Rédaction.** Le code complété est :
```
def suite_operations(mot1,mot2):
```

```
D = matrice_levenshtein(mot1,mot2) # ligne 2
Suite_chgt = [mot2]
mot = mot2
i, j = len(mot1), len(mot2)
while i > 0 or j > 0:
if i>0 and j>0 and mot1[i-1] == mot2[j-1]:
i, j = i-1, j-1
elif i>0 and j>0 and D[i-1][j-1] == D[i][j]-1:
mot = substitution(mot,j-1,mot1[i-1]) # ligne 10
i, j = i-1, j-1
Suite_chgt = [mot] + Suite_chgt
elif j > 0 and D[i][j-1] == D[i][j] -1:
mot = suppression(mot,j-1) # ligne 14
j = j-1
Suite_chgt = [mot] + Suite_chgt
elif i > 0 and D[i-1][j] == D[i][j]-1:
mot = insertion(mot,j,mot1[i-1]) # ligne 18
Suite_chgt = [mot] + Suite_chgt
i = i-1
return Suite_chgt
```
```
L2 : D = matrice_levenshtein(mot1,mot2)
L10 : mot = substitution(mot,j-1,mot1[i-1])
L14 : mot = suppression(mot,j-1)
L18 : mot = insertion(mot,j,mot1[i-1])
```
$\square$

Justification des trois indices par l'invariant. Posons, pour la case courante $(i,j)$, `mot` $=$
`mot2[:j]` $+$ `mot1[i:]`. Cet invariant est vrai initialement : pour $(i,j) = (n,p)$ il donne
`mot2` $+$ `”` $=$ `mot2`, ce qu'affecte la ligne 4. Vérifions qu'il est préservé par chacune des quatre
branches.
— Caractères égaux (lignes 7–8). On veut passer à `mot2[:j-1]` $+$ `mot1[i-1:]` $=$ `mot2[:j-1]` $+$
`mot1[i-1]` $+$ `mot1[i:]`. Comme `mot1[i-1]` $=$ `mot2[j-1]`, cette chaîne vaut `mot2[:j]` $+$ `mot1[i:]`,
c'est-à-dire `mot` inchangée : aucune opération, d'où l'absence de ligne à compléter et l'absence
d'ajout à `Suite_chgt`.
— Substitution (ligne 10). On veut `mot2[:j-1]` $+$ `mot1[i-1:]`. En partant de `mot2[:j-1]` $+$
`mot2[j-1]` $+$ `mot1[i:]`, il suffit de remplacer le caractère d'indice $j - 1$ (qui vaut `mot2[j-1]`)
par `mot1[i-1]` : d'où `substitution(mot,j-1,mot1[i-1])`.
— Suppression (ligne 14). On veut `mot2[:j-1]` $+$ `mot1[i:]` : il suffit d'ôter le caractère d'indice
$j - 1$ de `mot`, d'où `suppression(mot,j-1)`.
— Insertion (ligne 18). On veut `mot2[:j]` $+$ `mot1[i-1:]` $=$ `mot2[:j]` $+$ `mot1[i-1]` $+$
`mot1[i:]` : il suffit d'insérer `mot1[i-1]` à l'indice $j$ (juste après le préfixe `mot2[:j]`),
d'où `insertion(mot,j,mot1[i-1])`.
En $(0,0)$, l'invariant donne `mot` $=$ `mot1` : la liste `Suite_chgt` commence donc bien par `mot1` et se
termine par `mot2`.
Terminaison. Chaque tour de boucle décrémente $i$, ou $j$, ou les deux; la quantité $i + j$, entière
et positive, décroît donc strictement. La boucle s'arrête en un nombre fini d'étapes, au plus $n + p$.
Correction du choix des branches. La boucle ne peut pas se bloquer : si $i > 0$ et $j > 0$ et que
les caractères diffèrent, la relation $D(i,j) = 1 + min(D(i,j - 1),D(i - 1,j),D(i - 1,j - 1))$ garantit
qu'au moins l'un des trois tests réussit; si $i = 0$ et $j > 0$, alors $D(0,j) = j = D(0,j - 1) + 1$ et

la branche de la ligne 13 s'applique; symétriquement si $j = 0$ et $i > 0$, la branche de la ligne 17
s'applique puisque $D(i,0) = i = D(i - 1,0) + 1$. Le nombre de chaînes ajoutées à `Suite_chgt` est
exactement le nombre de tours où l'on n'est pas passé par la première branche, c'est-à-dire $D(n,p)$ :
la suite renvoyée est bien minimale.
Exécution sur l'exemple de la question 10. Avec `mot1='ACTCT'` et `mot2='AGTCAG'`, le déroulement
est le suivant :

$(i,j) D(i,j)$ branche empruntée opération sur `mot mot` obtenu

$\left(54,,65\right) 32$ lliiggnnee 913(s(usubpstpirteustsioionn)) iinnddiiccee $54$, caractère `T AAGGTTCCATT`

$\left(43,,43\right) 11$ lliiggnnee 77 ((ééggaalliittéé `CT`)) —— `AAGGTTCCTT`

$\left(21,,21\right) 10$ lliiggnnee 97 ((séugablsittiétu `A` t)ion) i—ndice $1$, caractère `C AACCTTCCTT`

$(0,0) 0$ sortie de boucle — —

La fonction renvoie donc `['ACTCT','AGTCT','AGTCAT','AGTCAG']`, c'est-à-dire la première des deux
suites minimales trouvées à la question 10.
**Commentaire du correcteur.** Quatre remarques. (i) **Ligne 2** : il fallait construire la matrice,
donc appeler `matrice_levenshtein(mot1,mot2)` — et non `distance(mot1,mot2)`, qui ne renvoie
qu'un entier, alors que les lignes 9, 13 et 17 lisent `D[i-1][j-1]`, `D[i][j-1]` et `D[i-1][j]`. C'est le
point le plus simple et pourtant celui où l'on perd des points par lecture trop rapide. (ii) **Les indices**
**sont pilotés par** $j$**, pas par** $i$, sauf pour le caractère inséré ou substitué qui, lui, vient de `mot1[i-1]`.
Une copie qui écrit `substitution(mot,i-1,mot1[i-1])` tombe juste tant que $i = j$ et faux dès que
les chemins s'écartent de la diagonale; c'est pourquoi l'invariant `mot` $=$ `mot2[:j]` $+$ `mot1[i:]`, même
énoncé sans démonstration, vaut cher. (iii) **Insertion à l'indice** $j$**, pas** $j - 1$. Contrairement aux
deux autres opérations, l'insertion vise une position entre deux caractères : elle doit se faire juste
après le préfixe `mot2[:j]` déjà en place, donc à l'indice $j$. C'est la traduction directe de la remarque
de la partie I sur les $n+1$ positions d'insertion. (iv) **Le code ne renvoie qu'une suite**, à cause de
la cascade de `elif` qui retient la première provenance valide dans l'ordre substitution, suppression,
insertion. Il n'y avait rien à changer — l'énoncé demande « une suite minimale » — mais signaler
que l'ordre des `elif` détermine laquelle des deux suites de la question 10 sort est la remarque qui
achève une excellente copie. Enfin, on notera l'ordre des instructions dans la dernière branche (ajout
à `Suite_chgt` avant la décrémentation de `i`) : il est sans importance ici, puisque `mot` a déjà été mis
à jour.
## Annexe : programme complet

Les onze questions du sujet assemblées forment un programme autonome, directement exécutable.
On l'écrit ici d'un seul tenant, avec le jeu d'essais correspondant aux exemples de l'énoncé.
```
# --- Partie I : les trois opérations élémentaires -------------------------
```
`def substitution(mot,i,c):`
`return mot[:i] + c + mot[i+1:]`

`def suppression(mot,i):`
`return mot[:i] + mot[i+1:]`

`def insertion(mot,i,c):`

`return mot[:i] + c + mot[i:]`
```
# --- Partie II : résolution naïve ----------------------------------------
```
`def lettres(mot):`
`L = []`
`for car in mot:`
`if car not in L:`
`L.append(car)`
`return L`

`def force_brute(mot1,mot2):`
`Dict = {0:[mot1]}`
`d = 0`
`lettres_mot2 = lettres(mot2)`
`while True:`
`d += 1`
`Dict[d] = []`
`for mot in Dict[d-1]:`
`for i in range(len(mot)):`
```
Dict[d].append(suppression(mot,i))
for car in lettres_mot2:
Dict[d].append(substitution(mot,i,car))
Dict[d].append(insertion(mot,i,car))
for car in lettres_mot2:
Dict[d].append(insertion(mot,len(mot),car))
if mot2 in Dict[d]:
return d
```
```
# --- Partie III : programmation dynamique --------------------------------
```
`def matrice_nulle(n,p):`
```
return [[0]*(p+1) for k in range(n+1)]
```
```
def matrice_levenshtein(mot1,mot2):
n, p = len(mot1), len(mot2)
D = matrice_nulle(n,p)
for j in range(p+1):
D[0][j] = j
for i in range(n+1):
D[i][0] = i
for i in range(1,n+1):
for j in range(1,p+1):
if mot1[i-1] == mot2[j-1]:
D[i][j] = D[i-1][j-1]
else:
D[i][j] = 1 + min(D[i][j-1], D[i-1][j], D[i-1][j-1])
return D
```
`def distance(mot1,mot2):`
```
D = matrice_levenshtein(mot1,mot2)
return D[len(mot1)][len(mot2)]
```

```
# --- Partie IV : correcteur orthographique -------------------------------
```
```
def correcteur_orthographique(mot):
n = len(mot)
dmin = n+1
M = []
for chaine in Mots_Francais:
d = distance(mot,chaine)
if d < dmin:
dmin = d
M = [chaine]
elif d == dmin:
M.append(chaine)
return M
```
```
# --- Partie V : reconstruction d'une suite minimale ----------------------
```
```
def suite_operations(mot1,mot2):
D = matrice_levenshtein(mot1,mot2)
Suite_chgt = [mot2]
mot = mot2
i, j = len(mot1), len(mot2)
while i > 0 or j > 0:
if i>0 and j>0 and mot1[i-1] == mot2[j-1]:
i, j = i-1, j-1
elif i>0 and j>0 and D[i-1][j-1] == D[i][j]-1:
mot = substitution(mot,j-1,mot1[i-1])
i, j = i-1, j-1
Suite_chgt = [mot] + Suite_chgt
elif j > 0 and D[i][j-1] == D[i][j] -1:
mot = suppression(mot,j-1)
j = j-1
Suite_chgt = [mot] + Suite_chgt
elif i > 0 and D[i-1][j] == D[i][j]-1:
mot = insertion(mot,j,mot1[i-1])
Suite_chgt = [mot] + Suite_chgt
i = i-1
return Suite_chgt
```
```
# --- Jeu d'essais --------------------------------------------------------
```
`if __name__ == "__main__":`
```
assert suppression('agro',2) == 'ago'
assert insertion('agro',4,'*') == 'agro*'
assert lettres('concours') == ['c','o','n','u','r','s']
assert distance('CAGTA','AGGTC') == 3 # exemple de l'introduction
assert distance('ACT','AGTC') == 2 # exemple de la partie III
assert distance('ACTCT','AGTCAG') == 3 # question 5
assert distance('ACG','AGCTT') == 3 # question 4
assert force_brute('ACG','AGCTT') == 3 # cohérence des deux méthodes
```
`assert suite_operations('ACTCT','AGTCAG') ==` $\$
```
['ACTCT','AGTCT','AGTCAT','AGTCAG'] # question 10, branche 1
print("Tous les tests passent.")
```

Synthèse des résultats numériques du sujet.

Question Grandeur demandée Valeur

44 ba)) nréopmabrtrietidon'élpéamrelnotnsgdueeu `D` r `ic` $2$ `t`/ `[1` $3$`]`/p $4$ our `'ACG'` $\rightarrow$`'AGCTT'` $3$ / $1321$/ $16$

4 c) nombre d'éléments de `Dict[2]` $1078$
1560 n $D$ foon $($ m $5$ c$,$ tbi $6$ ro$)$ enpsdoedu'sriun`'` iitt `A` ei `C` as `T` lim `C` sa `T` int`'` ii $\rightarrow$ omn`'` av `A` lea `G` sl `T` id `C` e `A` s `G' matrice_nulle_1`, $23$ `matrice_nulle_4`
