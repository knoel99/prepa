# Copie — Épreuve spécifique d'informatique

CCINP, session 2026 — filière TSI (sujet TSI5IN), durée 3 heures
Autour de jeux : le problème des $n$ reines, puis la base de données d'un serveur de jeu

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié. Ce document a
donc été rédigé à partir du seul énoncé et du programme officiel d'informatique de tronc commun
de la filière TSI (arrêté 2021) : c'est une copie, pas un corrigé officiel. Les blocs « Commentaire du
correcteur » ne rapportent aucune statistique ni aucune remarque de jury : ils signalent les pièges
intrinsèques de chaque question et les exigences du programme.

**Note sur le Document Réponse.** L'énoncé renvoie au **DR** pour les questions **Q2**, **Q5**, **Q12**,
**Q16**, **Q22** et **Q23** : la **Q2** s'y répond directement, les cinq autres portent sur un code à trous
imprimé sur le document à rendre. Ce document n'est pas joint au sujet; pour ces cinq questions,
la fonction est donc écrite en entier, ce qui contient nécessairement ce qu'il y avait à compléter. Le
nom des fonctions, leurs paramètres et leur valeur de retour sont ceux imposés par l'énoncé.

**Thème et fil directeur.** Le sujet est bâti sur un unique problème combinatoire — placer $n$ reines
sur un échiquier $n \times n$ sans qu'aucune n'en contrôle une autre — et le résout trois fois, par des
méthodes de coût très différents : tirage aléatoire de permutations (I.4), énumération exhaustive de
toutes les permutations (I.5), puis parcours récursif avec élagage du graphe des placements partiels
(I.7). Entre les deux, la sous-partie I.6 quotiente les solutions par les symétries du carré. La partie
II, indépendante, est un exercice de langage SQL sur une base à quatre tables.
Le fil directeur est le coût : on passe de $n!$ configurations testées à l'aveugle à un parcours
qui abandonne une branche dès qu'elle est invalide, et c'est ce seul changement qui fait passer la
taille traitable de $n = 10$ à $n = 26$. Toute la partie I prépare cet élagage : la caractérisation des
configurations valides (I.3) en est le test, et la fonction `est_possible` de la **Q10** — que l'énoncé
autorise à admettre pour aborder I.7 — en est l'outil.

**Carte stratégique (fondée sur la structure du sujet).** Vingt-sept questions en trois heures,
dont quatre seulement pour la partie II. L'énoncé organise lui-même l'indépendance : les sous-parties
de la partie I sont « très largement indépendantes », et il suffit d'admettre **Q11** pour traiter I.4 et
I.5, **Q17** pour I.6, **Q10** pour I.7. Trois remarques d'organisation :
— La partie II est isolée et courte : la traiter tôt évite de la sacrifier au temps.
— Le noyau technique de la partie I tient dans quatre fonctions courtes ( `tous_distincts`,
`est_possible`, `insertion`, `permutations`) qui sont réutilisées partout ensuite; une erreur sur
l'une d'elles se propage à toute la suite. Elles méritent d'être testées à la main sur les exemples
que l'énoncé fournit — il en donne pour presque chaque fonction.
— Les questions **Q9**, **Q15** et **Q21** ne demandent pas d'écrire du code mais d'en analyser : elles se
traitent en français, avec des références aux numéros de lignes, et non en récrivant le code.

**Conventions et périmètre.** Tout le code est écrit dans le sous-ensemble de Python listé limitativement par l'annexe A du programme TSI : listes (création par [e]n ou par append successifs,
`len`, accès par indice, `pop` en dernière position), dictionnaires (création, accès, insertion), boucles
`for` sur `range` et sur une liste, boucle `while`, `if`, `return`, `def`, fonctions récursives, `print`. Les coûts
des opérations élémentaires sont ceux de l' **annexe 2** de l'énoncé. Les trois interdictions explicites du
sujet sont respectées : pas de `numpy` (Q3), aucune fonction d'insertion toute faite (Q14), ni `reverse`,

ni **reversed**, ni **L[::-1]** (Q19). Lorsqu'un code de l'énoncé est analysé, on conserve sa numérotation
de lignes; les fonctions Python que l'on écrit sont numérotées de la même façon, à partir de $0$.
## Partie I — Des algorithmes pour résoudre le problème des $n$ reines

**I.1 — Introduction**

**Question 1**

**Stratégie.** Une configuration est invalide dès qu'une des quatre familles d'alignements (ligne,
colonne, diagonale montante, diagonale descendante) porte deux reines. On relève les quatre positions
de la configuration perdante, puis on teste les familles une à une : il suffit d'exhiber un couple fautif,
et il faut le désigner nommément.
**Rédaction.** Sur la configuration perdante de la figure 4, les reines occupent les cases

$(0,0), (1,2), (2,3), (3,1),$

où $(i,j)$ désigne la case de la ligne $i$ et de la colonne $j$.
Lignes : les quatre indices de ligne $0,1,2,3$ sont distincts, il y a bien une seule reine par ligne.
Colonnes : les indices $0,2,3,1$ sont distincts, il y a bien une seule reine par colonne. Diagonales
montantes : deux cases sont sur une même diagonale montante si et seulement si $i + j$ est le même;
ici $i + j$ vaut $0,3,5,4$, valeurs distinctes. Diagonales descendantes : deux cases sont sur une même
diagonale descendante si et seulement si $i-j$ est le même; ici $i-j$ vaut $0,-1,-1,2$ et la valeur $-1$
est atteinte deux fois, par $(1,2)$ et par $(2,3)$.
Les reines des lignes 1 et 2 sont donc sur la même diagonale descendante — elles sont même
diagonalement adjacentes. Chacune contrôle la case de l'autre :

la configuration perdante place deux reines sur une même
diagonale descendante, $i - j = -1 :$ les cases $(1,2)$ et $(2,3).$

C'est la seule violation : lignes, colonnes et diagonales montantes sont, elles, correctes. $\square$

0 1 2 3
Ligne 0 **Q**

Ligne 1 **Q**

Ligne 2 **Q**

Ligne 3 **Q** $i - j = -1$

**Figure 1** – Configuration perdante de la figure 4 : les reines $(1,2)$ et $(2,3)$ partagent la diagonale
descendante $i-j = -1$ (trait rouge). Lignes, colonnes et diagonales montantes sont pourtant toutes
correctes.

**Commentaire du correcteur.** Le piège de cette question d'ouverture est de ne vérifier que
lignes et colonnes : les deux grilles de la figure 4 ne diffèrent que par les diagonales, c'est précisément
ce que la question teste. Répondre « deux reines se contrôlent » sans dire lesquelles ni sur quelle
diagonale ne répond pas à la question posée, qui est un « expliquer pourquoi ». Enfin, la case $(1,2)$
se lit ligne 1, colonne 2 : l'inversion ligne/colonne est l'erreur qui coûtera aussi la Q2.

**Question 2**

**Stratégie.** Le codage est fixé par l'énoncé : `L[i]` est le numéro de colonne de la reine de la ligne
$i$. On parcourt donc les lignes de haut en bas et on relève la colonne, dans cet ordre. L'exemple de
la figure 5 sert de contrôle.
**Rédaction.** Contrôle du codage sur la figure 5 : les reines y occupent $(0,2)$, $(1,4)$, $(2,1)$, $(3,3)$,
$(4,0)$, ce qui donne bien $L = [2,4,1,3,0]$, la liste annoncée par l'énoncé.
Sur la figure 4, la configuration gagnante place les reines en $(0,2)$, $(1,0)$, $(2,3)$, $(3,1)$ et la
configuration perdante en $(0,0)$, $(1,2)$, $(2,3)$, $(3,1)$ (Q1). D'où

$L_{gagnante} = [2, 0, 3, 1]$ et $L_{perdante} = [0, 2, 3, 1]$

Vérification sur la liste gagnante : les `L[i]` valent $2,0,3,1$ (distincts), les `L[i]+i` valent $2,1,5,4$
(distincts), les `L[i]-i` valent $2,-1,1,-2$ (distincts) : la configuration est bien valide. Sur la liste
perdante, les `L[i]-i` valent $0,1,1,-2$ : la répétition du $1$ retrouve exactement le conflit de la Q1. $\square$

**Commentaire du correcteur.** Deux fautes de lecture sont possibles et se neutralisent mal :
coder la ligne de la reine de la colonne $j$ (c'est-à-dire écrire la liste réciproque), ou numéroter à
partir de 1. La liste réciproque de $[2,0,3,1]$ est $[1,3,0,2]$ : elle est ici aussi une configuration valide,
ce qui empêche de repérer l'erreur par un test de validité. Le seul garde-fou est l'exemple fourni par
l'énoncé : si son codage ne redonne pas $[2,4,1,3,0]$ sur la figure 5, c'est la convention qui est fausse.

**I.2 — Mise en place d'un affichage**

**Question 3**

**Stratégie.** L'annexe A du programme autorise explicitement la construction d'une liste par
`[e] * n`. Comme $0$ est un entier, donc un objet immuable, la duplication de références est ici sans
conséquence : les $n$ cases contiennent le même entier $0$ et aucune ne pourra être modifiée « à travers
» une autre.

**Rédaction.**

`0 def ligne(n):`
```
1 """Renvoie une liste de n zeros."""
2 return [0] * n
```
Vérification : `ligne(5)` renvoie `[0, 0, 0, 0, 0]` et `ligne(0)` renvoie `[]`. Le coût est celui de
l'écriture de $n$ cases, soit $\Theta(n)$.
Une variante n'utilisant que `append`, tout aussi acceptable :

`0 def ligne(n):`
`1 L = []`
`2 for k in range(n):`
`3 L.append(0)`
`4 return L`

$\square$

**Commentaire du correcteur.** L'énoncé interdit `numpy` : `np.zeros(n)` est hors sujet, et renverrait d'ailleurs un tableau de flottants, pas une liste d'entiers. Attention également à ne pas confondre
`[0] * n` (une liste de $n$ zéros) et `[0 * n]` (une liste à un seul élément).

**Question 4**

**Stratégie.** L'énoncé insiste sur un mot : « $n$ listes distinctes ». C'est l'avertissement contre
`[ligne(n)] * n`, qui construit $n$ références vers la même liste. On construit donc les lignes une à
une, par $n$ appels séparés à `ligne`, chacun créant une liste neuve.

**Rédaction.**

`0 def grille(n):`
```
1 """Renvoie une liste de n listes distinctes, chacune formee de n zeros."""
2 G = []
3 for i in range(n):
4 G.append(ligne(n))
5 return G
```
Chaque tour de boucle appelle `ligne(n)` (Q3), qui crée une nouvelle liste : les $n$ lignes de `G` sont
donc deux à deux distinctes en mémoire. Vérification : `grille(3)` renvoie `[[0, 0, 0], [0, 0, 0],`
```
[0, 0, 0]]`, et après `G = grille(3)` puis `G[0][0] = 1` on obtient bien `[[1, 0, 0], [0, 0, 0],
```
`[0, 0, 0]]`. Coût : $n$ appels en $\Theta(n)$, soit $\Theta(n^{2})$, ce qui est optimal puisqu'il y a $n^{2}$ cases à écrire.
$\square$

**Commentaire du correcteur.** C'est la question piège de la sous-partie. Le code `G =`
```
[ligne(n)] * n` (ou `[[0]*n]*n`) passe le test d'affichage — il semble correct — mais `G[0][0] = 1
```
y modifie simultanément les $n$ lignes, et la fonction `remplir` de la question suivante devient fausse.
La copie de listes est de toute façon superficielle (le programme le signale explicitement) : dupliquer
une liste de listes ne duplique pas les sous-listes.

**Question 5**

**Stratégie.** La condition « $G[i][j]$ vaut $1$ lorsque $L[i] = j$ » désigne, pour chaque ligne $i$, une seule
case : celle de colonne $L[i]$. Il est donc inutile de balayer les $n^{2}$ couples $(i,j)$ pour tester $L[i] = j$ :
on écrit directement dans la case d'indice $L[i]$. C'est cette écriture directe que l'énoncé valorise.

**Rédaction.**

`0 def remplir(L):`
```
1 """L est une configuration ; renvoie la grille n x n associee."""
2 n = len(L)
3 G = grille(n)
4 for i in range(n):
5 G[i][L[i]] = 1
6 return G
```
La boucle des lignes 4–5 effectue exactement $n =$ `len(L)` affectations, chacune à coût constant (accès
par indice valide) : la phase de remplissage est linéaire en **len(L)**, comme demandé, au lieu des $n^{2}$
tests `if L[i] == j` de la version naïve à double boucle.
Vérification sur l'exemple de l'énoncé, `remplir([1, 3, 0, 2])` : la ligne 0 reçoit un 1 en colonne
1, la ligne 1 en colonne 3, la ligne 2 en colonne 0, la ligne 3 en colonne 2, d'où

`[[0, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0]]`$,$

ce qui est bien la sortie annoncée. $\square$

**Remarque.** Le coût total de la fonction reste $\Theta(n^{2})$, puisque la ligne 3 doit écrire les $n^{2}$ zéros de la
grille avant qu'on n'y place les reines : aucune fonction renvoyant une grille $n\times n$ ne peut faire moins.
La linéarité demandée porte sur la boucle de placement, seule partie où le choix de l'algorithme se
joue.

**Commentaire du correcteur.** Deux erreurs classiques : écrire `G[L[i]][i] = 1` (transposée
de la grille attendue — l'exemple de l'énoncé permet de s'en apercevoir immédiatement), et oublier
le `return` final, la fonction renvoyant alors `None` alors que l'énoncé demande explicitement qu'elle
renvoie la grille.

**Question 6**

**Stratégie.** « Ne renvoie rien mais affiche » : la fonction ne comporte pas de `return` et se
contente d'un `print` par ligne, l'affichage d'une liste par `print` produisant exactement la mise en
forme montrée par l'énoncé.

**Rédaction.**

`0 def affiche(G):`
```
1 """Affiche la grille G, une ligne par ligne d'ecran ; ne renvoie rien."""
2 for ligne_courante in G:
3 print(ligne_courante)
```
Sur l'exemple de l'énoncé, `affiche(remplir([1, 3, 0, 2]))` produit bien les quatre lignes

`[0, 1, 0, 0]`
`[0, 0, 0, 1]`
`[1, 0, 0, 0]`
`[0, 0, 1, 0]`

$\square$

**Commentaire du correcteur.** Le nom de la variable de boucle ne doit pas masquer la fonction
`ligne` de la Q3 : écrire `for ligne in G` rendrait `ligne(n)` inutilisable dans la suite du même espace
de noms si l'on prenait l'habitude de ce nom au niveau global. À l'intérieur d'une fonction, la portée
est locale et le risque est nul, mais l'énoncé demande de la clarté. Second point : un unique `print(G)`
ne convient pas, il réafficherait la liste de listes sur une seule ligne, c'est-à-dire exactement ce que la
question cherche à éviter.

**I.3 — Tester si une configuration est valide**

**Question 7**

**Stratégie.** Le codage impose déjà « au plus une reine par ligne » : la liste $L$ donne une position
par ligne. Restent les trois autres familles d'alignements. On caractérise chaque famille par une
quantité constante le long de ses éléments, puis on traduit « pas deux reines alignées » par « ces
quantités sont deux à deux distinctes ».
**Rédaction.** Le codage de la Q2 associe à la ligne $i$ l'unique case occupée $(i,L[i])$, pour $0 \leq i \leq$
$n - 1$ : chaque ligne porte exactement une reine, aucune condition n'est à écrire pour les lignes.
Condition (a) : les **L[i]** distincts. Deux reines des lignes $i /= k$ occupent la même colonne si et
seulement si $L[i] = L[k]$. Donc

(a) $\Leftarrow\Rightarrow$ il y a au plus une reine par colonne.

Conditions (b) et (c) : les diagonales. Une diagonale montante (figure 1, grille de gauche) est
parcourue en montant d'une ligne et en avançant d'une colonne : passer de $(i,j)$ à $(i - 1,j + 1)$
laisse la somme $i + j$ inchangée. Deux cases sont donc sur une même diagonale montante si et

seulement si elles ont la même somme $i+j$. De même, une diagonale descendante est parcourue par
$(i,j) \mapsto (i + 1,j + 1)$, qui laisse la différence $i - j$ inchangée. Avec $j = L[i]$ :

(b) $\Leftarrow\Rightarrow$ il y a au plus une reine par diagonale montante,

(c) $\Leftarrow\Rightarrow$ il y a au plus une reine par diagonale descendante.

(La condition (b) porte sur les $L[i] + i$, qui sont exactement les sommes $i + L[i]$; la condition (c)
porte sur les $L[i] - i$, qui sont les opposés des différences $i - L[i]$ : « toutes distinctes » a donc bien
le même sens pour l'une ou l'autre écriture.)
Ainsi (a), (b) et (c) expriment exactement l'absence de deux reines sur une même colonne, sur
une même diagonale montante, et sur une même diagonale descendante; jointes à l'unicité par ligne,
déjà assurée par le codage, elles disent que deux reines ne se contrôlent jamais. $\square$

**0 1 2 3 4**
**0 Q montante :** $i + j = 4$

**1 Q**

**2 Q**

**3 Q**

**4 Q descendante :** $i - j = 0$

**Figure 2** – Configuration $L = [2,4,1,3,0]$ (figure 5 de l'énoncé). Une diagonale montante est
l'ensemble des cases de somme $i + j$ constante (en bleu, $i + j = 4$), une diagonale descendante celui
des cases de différence $i - j$ constante (en orange, $i - j = 0$); chacune des deux ne porte ici qu'une
seule reine, respectivement $(4,0)$ et $(3,3)$. Les cinq sommes $i + L[i]$ valent $2,5,3,6,4$ et les cinq
différences $L[i] - i$ valent $2,3,-1,0,-4$ : toutes distinctes, la configuration est valide.

**Commentaire du correcteur.** La question demande d'expliquer, pas de recopier l'énoncé : il
faut nommer la quantité conservée le long de chaque famille de diagonales ( $i+j$ pour les montantes,
$i - j$ pour les descendantes) et dire pourquoi. L'erreur de fond consiste à échanger (b) et (c); le
contrôle est immédiat sur la figure 1 de l'énoncé. Il est également attendu qu'on signale que l'unicité
par ligne est gratuite : c'est une conséquence du codage, pas une des quatre conditions.

**Question 8**

**Stratégie.** L'énoncé impose la méthode : un dictionnaire des éléments déjà rencontrés. Son
intérêt est le coût donné par l'annexe 2 — le test d'appartenance `x in dico` et l'insertion sont à
coût constant, alors que `x in L` coûte $O($ `len(L)`$)$. On sort dès le premier doublon.

**Rédaction.**

`0 def tous_distincts(L):`
```
1 """Renvoie True si les elements de L sont deux a deux distincts."""
2 presents = dict()
3 for x in L:
4 if x in presents:
5 return False
6 presents[x] = True
7 return True
```
Correction. Notons $x_{0},...,x_{n-1}$ les éléments de $L$. Invariant : au début du tour d'indice $k$ de la
boucle 3, les clés de `presents` sont exactement $\{x_{0},...,x_{k-1}\}$ et ces $k$ éléments sont deux à deux

distincts. L'invariant est vrai pour $k = 0$ (dictionnaire vide); s'il vaut au rang $k$, ou bien $x_{k}$ est déjà
une clé, et alors $x_{k}$ est égal à l'un des précédents, la fonction renvoie `False` à juste titre (ligne 5), ou
bien il ne l'est pas et l'insertion de la ligne 6 rétablit l'invariant au rang $k+1$. Si la boucle se termine
sans sortie, l'invariant au rang $n$ donne exactement « les $n$ éléments sont deux à deux distincts », et
la ligne 7 renvoie `True`.
Coût. Au plus $n$ tours, chacun en $O(1)$ d'après l'annexe 2 : la fonction est en $O(n)$ dans le pire
des cas, au prix de $O(n)$ cases mémoire. $\square$

**Commentaire du correcteur.** La faute qui annule le bénéfice de la méthode consiste à remplacer le dictionnaire par une liste et à tester x in presents sur cette liste : le test devient linéaire et la
fonction quadratique, c'est-à-dire exactement ce que la Q9 va reprocher à l'autre version. L'annexe
2 est là pour ça — elle donne les deux coûts côte à côte.

**Question 9**

**Stratégie.** On lit le code fourni ligne à ligne pour localiser les fautes, on les corrige toutes deux,
puis on compte les opérations élémentaires dans le pire des cas pour chacune des deux versions, en
s'appuyant sur les coûts de l'annexe 2.
**Rédaction — analyse du code proposé.** Le code de l'énoncé

`0 def tous_distincts2(L):`
`1 n = len(L)`
`2 for i in range(n):`
`3 for j in range(i,n):`
`4 if L[i] == L[j]:`
`5 return True`
`6 return False`

comporte deux erreurs indépendantes.
— Ligne 3 : la boucle interne commence à $j = i$. Le couple $(i,i)$ vérifie toujours `L[i] == L[j]` :
pour toute liste non vide, la ligne 5 est atteinte dès le premier tour. Il faut comparer chaque
élément à ceux qui le suivent, donc partir de $j = i + 1$.
— Lignes 5 et 6 : les deux valeurs de retour sont échangées par rapport à la spécification. Trouver
deux éléments égaux prouve que la liste n'a pas tous ses éléments distincts : il faut renvoyer
`False`. Terminer la double boucle sans égalité prouve au contraire qu'ils sont tous distincts : il
faut renvoyer `True`.
(Telle qu'écrite, la fonction renvoie donc `True` pour toute liste non vide, quelle qu'elle soit.)

**Rédaction — version corrigée.**

`0 def tous_distincts2(L):`
`1 n = len(L)`
`2 for i in range(n):`
`3 for j in range(i+1, n):`
`4 if L[i] == L[j]:`
`5 return False`
`6 return True`

Elle examine exactement les couples $(i,j)$ avec $i < j$, c'est-à-dire toutes les paires d'éléments : elle
renvoie `False` si et seulement si l'une d'elles est formée de deux éléments égaux.
**Rédaction — comparaison des complexités, pire cas, liste de taille** $n$**.**
Version `tous_distincts` (Q8). Le corps de la boucle est formé d'un test d'appartenance à un
dictionnaire et d'une insertion, tous deux en $O(1)$ (annexe 2). Le pire des cas est celui où aucune

sortie anticipée n'a lieu, c'est-à-dire une liste sans doublon : la boucle fait $n$ tours. Le coût est

$C_{1}(n) = O(n)$ (complexité linéaire).

Version `tous_distincts2` corrigée. Le corps de la double boucle est une comparaison, en $O(1)$.
Sans sortie anticipée — de nouveau, une liste sans doublon —, le nombre de comparaisons vaut

$\sum_{i=0}^{n-1}\bigl(n - 1 - i\bigr) = \frac{n(n - 1)}{2},$

d'où
$C_{2}(n) = O(n^{2})$ (complexité quadratique).

Conclusion. Les deux fonctions calculent la même chose, mais la première est linéaire et la seconde
quadratique : pour $n = 1000$, environ $10^{3}$ opérations contre environ $5\cdot10^{5}$. Le gain vient uniquement
du dictionnaire, qui remplace la recherche d'un doublon parmi les éléments déjà vus (coût $O(n)$ par
élément si on la fait à la main) par un test à coût constant. En contrepartie, `tous_distincts`
occupe $O(n)$ cases mémoire supplémentaires, contre $O(1)$ pour `tous_distincts2` : c'est un échange
classique entre temps et espace. $\square$

sn $C_{1}(n) = n$ (dictionnaire)
oit $1,500 C_{2}(n) = n(n - 1)/2$ (double boucle)
aré
po $1,000$
'
d
erb $500$
m
o
n $0$
$0 10 20 30 40 50 60$
taille $n$ de la liste

**Figure 3** – Pire des cas (liste sans doublon) : nombre d'opérations élémentaires des deux versions.
L'écart n'est pas un facteur constant, c'est un changement d'ordre de grandeur.

**Commentaire du correcteur.** Trois exigences se cumulent ici. D'abord corriger les deux erreurs : beaucoup ne voient que l'inversion des booléens, ou que l'indice de départ. Ensuite, préciser
quel est le pire des cas — pour ces deux fonctions, la liste sans doublon, car un doublon précoce
provoque une sortie immédiate; annoncer $O(n)$ et $O(n^{2})$ sans le dire laisse le raisonnement incomplet. Enfin, justifier le coût constant du dictionnaire par l'annexe 2, comme l'énoncé le demande
explicitement : c'est ce qui distingue les deux versions, puisque le nombre de tours de boucle, lui, ne
se discute pas.

**Question 10**

**Stratégie.** D'après la Q7, il suffit d'appliquer le test de la Q8 à trois listes : $L$ elle-même, la liste
des $L[i] + i$ et celle des $L[i] - i$. On les construit par `append` en un seul parcours, puis on renvoie la
conjonction des trois tests.

**Rédaction.**

`0 def est_possible(L):`
```
1 """True si L verifie simultanement (a), (b) et (c)."""
2 n = len(L)
```

`3 montantes = []`
`4 descendantes = []`
`5 for i in range(n):`
`6 montantes.append(L[i] + i)`
```
7 descendantes.append(L[i] - i)
8 return (tous_distincts(L) and tous_distincts(montantes)
9 and tous_distincts(descendantes))
```
Les lignes 5–7 construisent en $\Theta(n)$ les deux listes auxiliaires; la ligne 8 enchaîne trois appels en
$O(n)$ (Q8). Le coût total est $O(n)$. Le `and` de Python étant paresseux, les deux derniers appels ne
sont pas évalués si le premier échoue.
Vérification sur les exemples de l'énoncé. Pour $L = [2,4,1,7,0,6,3,5]$ : les `L[i]` sont distincts; les
`L[i]+i` valent $2,5,3,10,4,11,9,12$, distincts; les `L[i]-i` valent $2,3,-1,4,-4,1,-3,-2$, distincts.
La fonction renvoie `True`. Pour $L = [3,4,1,7,0,6,2,5]$ : les `L[i]+i` valent $3,5,3,10,4,11,8,12$ — la
valeur $3$ apparaît deux fois ( $i = 0$ et $i = 2$), la condition (b) est en défaut (les reines $(0,3)$ et $(2,1)$
sont sur la même diagonale montante) et la fonction renvoie `False`. $\square$

**Commentaire du correcteur.** La fonction doit accepter une liste partielle (de longueur $k < n$) :
c'est ce qui la rend utilisable comme test d'élagage en I.7, où on l'applique à des configurations
incomplètes. Rien dans le code ci-dessus ne suppose `len(L) = n`, et c'est volontaire — d'où la
séparation avec la Q11. Erreur à éviter : tester la distinction des `i+L[i]` en réutilisant la liste $L$
modifiée en place, ce qui détruirait $L$ pour l'appel suivant.

**Question 11**

**Stratégie.** La condition (d) est une simple comparaison de longueur; on la place en premier
pour bénéficier de la paresse du `and` et éviter un travail inutile sur une liste de mauvaise taille.

**Rédaction.**

`0 def est_solution(L, n):`
```
1 """True si L verifie (a), (b), (c) et (d)."""
2 return len(L) == n and est_possible(L)
```
D'après l'énoncé, les éléments de $L$ sont dans $\{0,...,n - 1\}$ : il est inutile de le vérifier. La
conjonction des quatre conditions (a)–(d) équivaut alors, d'après la Q7, à : $L$ décrit $n$ reines,
une par ligne, sans deux d'entre elles sur une même colonne ni sur une même diagonale. Vérification : est_solution([2,0,3,1], 4) renvoie True (configuration gagnante de la Q2) et
`est_solution([0,2,3,1], 4)` renvoie `False` (configuration perdante). $\square$

**Commentaire du correcteur.** Le paramètre $n$ n'est pas redondant avec `len(L)` : c'est justement leur égalité qui est testée. Une fonction qui poserait n = len(L) rendrait la condition (d)
toujours vraie et accepterait, par exemple, `[0, 2]` comme « solution » d'un problème $5 \times 5$.

**I.4 — Une première approche par recherche aléatoire**

**Question 12**

**Stratégie.** L'annexe A du programme liste trois formes d'importation : `import module`, `import`
`module as alias` et `from module import f`. Elles se distinguent par la façon d'appeler ensuite
la fonction. L'énoncé lève l'ambiguïté en précisant que la méthode 2 permet d'écrire directement
`sample(L, len(L))` : la méthode 2 est donc l'importation par `from`.

**Rédaction.** Méthode 1 — on importe le module entier; l'appel est qualifié par le nom du module :

`import random`
`...`
`P = random.sample(L, len(L))`

Méthode 2 — on importe la seule fonction utile; l'appel est direct :

`from random import sample`
`...`
`P = sample(L, len(L))`

Une troisième forme, également au programme, consiste à importer le module sous un alias : `import`
`random as rd`, l'appel s'écrivant alors `rd.sample(L, len(L))`. Conformément à l'énoncé, on utilise
la méthode 2 dans toute la suite. $\square$

**Commentaire du correcteur.** La faute classique consiste à mélanger les deux formes : `from`
`random import sample` suivi de `random.sample(...)` déclenche une erreur, le nom `random` n'étant
alors pas défini. Noter aussi que `sample` prend deux arguments : pour obtenir une permutation
complète, le second doit valoir `len(L)` et non, par exemple, `len(L)-1`.

**Question 13**

**Stratégie.** La fonction enchaîne trois blocs : construire la liste $[0,1,...,n - 1]$, puis répéter au
plus $N$ fois « tirer une permutation, la tester », enfin renvoyer `[]` si aucune n'a convenu. Le test est
celui de la Q11, avec le même $n$.

**Rédaction.**
```
0 def recherche_aleatoire(n, N):
1 """Cherche une solution en tirant au plus N permutations aleatoires."""
2 L = []
3 for i in range(n):
4 L.append(i)
5 for essai in range(N):
6 P = sample(L, len(L))
7 if est_solution(P, n):
8 return P
9 return []
```
Les lignes 2–4 construisent $L = [0,1,...,n - 1]$. La boucle 5–8 effectue au plus $N$ tirages : chaque
`sample` renvoie une permutation de $L$, donc une liste de $n$ entiers deux à deux distincts de $\{0,...,n-$
$1\}$; la condition (a) et la condition (d) sont automatiquement satisfaites, et le test de la ligne 7 se
joue en pratique sur les diagonales. Dès qu'une permutation convient, elle est renvoyée (ligne 8) — la
boucle s'arrête donc au premier succès, comme demandé. Si les $N$ essais échouent, la ligne 9 renvoie
la liste vide. Coût : $O(nN)$ dans le pire des cas. $\square$

**Commentaire du correcteur.** Deux pièges de rédaction. Le premier : appeler `sample(L, n)`
avant d'avoir construit $L$, ou tirer la permutation en dehors de la boucle — on testerait alors $N$
fois la même liste. Le second : renvoyer `False` ou `-1` en cas d'échec, alors que l'énoncé impose la
liste vide `[]`; la valeur de retour fait partie de la spécification. Sur le fond, cette méthode ne prouve
rien : un échec après $N$ essais ne signifie pas qu'il n'y a pas de solution. Elle reste pourtant efficace
pour $n$ modeste — pour $n = 8$, il y a 92 solutions parmi les $8! = 40320$ permutations, soit une
chance sur 438 environ à chaque tirage : la probabilité d'échouer $100000$ fois de suite est de l'ordre
de $(1 - 1/438)^{100000}$, totalement négligeable.

**I.5 — Déterminer toutes les permutations de L = [0, 1, ..., n-1]**

**Question 14**

**Stratégie.** L'insertion se décompose exactement comme l'énoncé la décrit : on recopie le début,
on ajoute $x$, on recopie la fin. On construit donc une liste neuve par `append` successifs, sans jamais
modifier $L$ — l'énoncé demande une nouvelle liste, et la fonction sera appelée plusieurs fois sur la
même liste d'origine en Q16.

**Rédaction.**

`0 def insertion(x, L, i):`
```
1 """Nouvelle liste obtenue en inserant x a l'indice i dans L."""
2 M = []
3 for k in range(i):
4 M.append(L[k])
5 M.append(x)
6 for k in range(i, len(L)):
7 M.append(L[k])
8 return M
```
La boucle 3–4 recopie $L[0],...,L[i - 1]$, la ligne 5 place $x$ à l'indice $i$ (il y a alors $i$ éléments avant
lui), la boucle 6–7 recopie $L[i],...,L[$ `len(L)` $- 1]$. La liste renvoyée a bien `len(L)` $+ 1$ éléments, et
$L$ est inchangée. Coût : $\Theta($ `len(L)`$)$.
Vérifications : `insertion(5, [2, 3, 6, 4], 1)` donne `[2, 5, 3, 6, 4]` et `insertion(5, [2,`
`3, 6, 4], 4)` donne `[2, 3, 6, 4, 5]`, conformément à l'énoncé. $\square$

**Commentaire du correcteur.** L'usage de la méthode `insert` est interdit par l'énoncé — elle
n'est d'ailleurs pas dans la liste close de l'annexe A du programme. Deux erreurs d'indice sont
fréquentes : faire commencer la seconde boucle à `i+1` (on perd l'élément $L[i]$), ou écrire `range(i-1)`
dans la première (on perd $L[i - 1]$). Le cas $i =$ `len(L)` doit fonctionner : la seconde boucle est alors
vide et $x$ est ajouté en dernier, c'est le second exemple de l'énoncé.

**Question 15**

**Stratégie.** On déroule le code à la main. La boucle externe (ligne 3) parcourt les deux listes
de `L`, la boucle interne (ligne 4) les $v + 1 = 3$ positions d'insertion possibles; il suffit d'appliquer
trois fois la fonction de la Q14, dans l'ordre des indices croissants, et de ne rien réordonner puisque
`P.append` conserve l'ordre.
pleasssi **R** nasg **é** ee **d** r,t **a** i **c** o **t** n **i** s **on** de**.** A $v$ u $=$ p $2$ redmoinenrepnatsssuagcceedsseivleambeonutcl $[$ e $2,$ e $0$ x$,$ t $1$ e$]$ r,n $[$ e $0$,$,2l^{1},1=]$, $\left[00,,11],2$ e$]$ t. $i$ Dpornecn,dàlel'sisvsauleeudrus p $0$ r,e $1$ m, i $2$ er;

$\frac{P = [[2,0,1], [0,2,1], [0,1,2]]}{onne de même [2,1,0], [1,2,0], [}$

Au second passage, $l_{1} = [1,0]$ d $1,0,2]$, qui s'ajoutent à la suite.
Après exécution complète :

$P = [[2,0,1], [0,2,1], [0,1,2], [2,1,0], [1,2,0], [1,0,2]]$

Ce que fait ce code. `L` contient les deux permutations de $\{0,1\}$. Pour chacune d'elles, le code
insère la nouvelle valeur $v = 2$ à chacune des $v+1 = 3$ positions possibles (avant le premier élément,
entre les deux, après le dernier) et empile le résultat dans `P`. Il construit donc toutes les permutations
de $\{0,1,2\}$ à partir de toutes les permutations de $\{0,1\}$. Le procédé est exhaustif et sans répétition :
toute permutation de $\{0,1,2\}$ s'obtient d'une unique façon en supprimant le $2$ (ce qui donne une

permutation de $\{0,1\}$, c'est-à-dire un $l_{1}$) et en notant la position qu'il occupait (ce qui donne $i$). On
obtient bien $2 \times 3 = 6 = 3!$ listes deux à deux différentes. $\square$

$[2,0,1] [2,1,0]$
$i=0 i=0$
$i = 1 i = 1$
$[0,1] [0,2,1] [1,0] [1,2,0]$

$i=2 i=2$
$[0,1,2] [1,0,2]$

**Figure 4** – Question 15 : chaque permutation de $\{0,1\}$ engendre trois permutations de $\{0,1,2\}$
par insertion de $v = 2$ aux positions $i = 0,1,2$. Les six listes sont empilées dans `P` dans cet ordre de
lecture.

**Commentaire du correcteur.** L'énoncé demande de respecter l'ordre : il faut suivre l'ordre
des `append`, donc lire d'abord tout le premier passage, puis le second. « Expliquez exactement ce
que fait ce code » attend une phrase de synthèse — « il construit toutes les permutations de $\{0,1,2\}$
à partir de celles de $\{0,1\}$ » — et non une paraphrase ligne à ligne. Justifier qu'il n'y a ni oubli ni
doublon est ce qui prépare la Q16.

**Question 16**

**Stratégie.** Le code de la Q15 fait passer des permutations de $\{0,1\}$ à celles de $\{0,1,2\}$. Il suffit
de le répéter pour $v = 2,3,...,n - 1$, en repartant à chaque étape de la liste obtenue à l'étape
précédente. On part de la liste des deux permutations de $\{0,1\}$, ce qui explique la condition $n \geq 2$
de l'énoncé.

**Rédaction.**

`0 def permutations(n):`
```
1 """Liste de toutes les permutations des entiers de 0 a n-1 (n >= 2)."""
2 P = [[0, 1], [1, 0]]
3 for v in range(2, n):
4 Q = []
5 for l1 in P:
6 for i in range(v+1):
7 Q.append(insertion(v, l1, i))
8 P = Q
9 return P
```
Correction. Montrons par récurrence sur $v$ que, juste avant le tour de boucle d'indice $v$ (ligne 3), `P`
contient exactement, sans répétition, les $v!$ permutations de $\{0,...,v - 1\}$.
Initialisation ( $v = 2$) : la ligne 2 donne les $2! = 2$ permutations de $\{0,1\}$.

Hérédité : supposons la propriété vraie pour $v$. Les lignes 4–7 forment la liste de toutes les listes
obtenues en insérant $v$ à l'une des $v + 1$ positions d'une permutation de $\{0,...,v - 1\}$; ce sont
des permutations de $\{0,...,v\}$. Toute permutation $p$ de $\{0,...,v\}$ est obtenue, et une seule fois :
en supprimant $v$ de $p$ on obtient une permutation $l_{1}$ de $\{0,...,v - 1\}$ (présente une fois dans `P`
par hypothèse de récurrence) et la position $i$ qu'occupait $v$ est déterminée par $p$; réciproquement, le
couple $(l_{1},i)$ reconstruit $p$. La ligne 8 place cette liste dans `P`, qui contient alors les $(v+1)\times v! = (v+1)!$
permutations de $\{0,...,v\}$, sans répétition.
À la sortie de la boucle, $v$ a pris toutes les valeurs jusqu'à $n - 1$ : `P` contient les $n!$ permutations
de $\{0,...,n - 1\}$. Pour $n = 2$, la boucle 3 est vide et la fonction renvoie `[[0, 1], [1, 0]]`, ce qui
est correct.

Vérification. `permutations(3)` renvoie `[[2,0,1], [0,2,1], [0,1,2], [2,1,0], [1,2,0],`
`[1,0,2]]` : ce sont bien les six listes annoncées par l'énoncé, dans un ordre différent — ce que
l'énoncé autorise expressément. `permutations(4)` en renvoie $24$.
Coût. La construction de la dernière étape à elle seule recopie $n!$ listes de longueur $n$ : le coût
est $\Theta(n \cdot n!)$, et l'occupation mémoire $\Theta(n \cdot n!)$ également. $\square$

**Commentaire du correcteur.** Le point délicat est la ligne 8. Modifier `P` pendant qu'on le
parcourt (en écrivant directement `P.append(...)` dans la boucle de la ligne 5) mélangerait les
générations et produirait des listes de longueurs différentes : il faut une liste auxiliaire `Q`. Une version
récursive est tout aussi recevable — `permutations(n)` appelant `permutations(n-1)` et insérant $n-1$
partout — à condition d'écrire son cas de base ( $n = 2$, ou $n = 1$ avec `[[0]]`). Enfin, la croissance en
$n!$ mérite d'être signalée : $10! \approx 3,6\cdot10^{6}$ mais $13! > 6\cdot10^{9}$, ce qui justifie le changement de méthode
de la sous-partie I.7.

**Question 17**

**Stratégie.** « En déduire » : on énumère les permutations avec la Q16 et on retient celles qui
passent le test de la Q11. Comme toutes les listes produites sont de longueur $n$ et à éléments distincts,
les conditions (a) et (d) sont acquises; le filtrage porte de fait sur les diagonales, mais on applique
`est_solution` qui les teste toutes.

**Rédaction.**

`0 def configurations(n):`
```
1 """Liste de toutes les configurations valides pour une grille n x n."""
2 C = []
3 for p in permutations(n):
4 if est_solution(p, n):
5 C.append(p)
6 return C
```
Exhaustivité. Toute solution du problème est une liste de $n$ entiers deux à deux distincts de $\{0,...,n-$
$1\}$ (condition (a) et condition (d)), c'est-à-dire une permutation de $\{0,...,n - 1\}$ : elle figure donc
dans la liste renvoyée par la Q16, et passe le test de la ligne 4. Réciproquement, toute liste retenue
vérifie (a), (b), (c) et (d) : c'est une solution. La fonction renvoie donc exactement l'ensemble des
solutions.
Vérification. `len(configurations(5))` vaut $10$ et `len(configurations(8))` vaut $92$ : ce sont
les deux valeurs annoncées par l'énoncé.
Coût. $n!$ appels à `est_solution`, chacun en $O(n)$, après une énumération en $\Theta(n \cdot n!)$ : au total
$\Theta(n \cdot n!)$. C'est praticable jusqu'à $n = 10$ environ, comme le signale l'énoncé au début de I.7. $\square$

**Commentaire du correcteur.** La fonction n'est définie que pour $n \geq 2$, puisque `permutations`
l'exige. Écrire `if est_possible(p)` au lieu de `est_solution(p, n)` donne ici le même résultat (les
permutations ont bien la bonne longueur), mais c'est `est_solution` qui exprime la spécification
demandée : « les conditions imposées par le jeu » sont les quatre.

I.6 — Classer les configurations similaires

**Question 18**

**Stratégie.** On lit la figure 6 case par case pour obtenir les deux listes, puis on dégage la règle
générale de la symétrie. Pour la rotation, l'énoncé donne lui-même la transformation des positions
en Q20 : chaque reine de la case $(i,L[i])$ va en $(L[i], n - 1 - i)$; on en déduit $L_{2}$ en écrivant que la
reine de la ligne $L[i]$ est en colonne $n - 1 - i$.

**Rédaction.** On part de $L = [2,4,1,3,0]$ et $n = 5$.
Symétrie horizontale. L'axe est horizontal (la médiane horizontale de la grille) : la ligne $i$ vient
en position $n - 1 - i$ et les colonnes ne changent pas. La reine qui était en ligne $i$, colonne $L[i]$, se
retrouve donc en ligne $n-1-i$, colonne $L[i]$; autrement dit la nouvelle liste vaut $L_{1}[i] = L[n-1-i]$ :

$L_{1} = [L[4],L[3],L[2],L[1],L[0]] = [0, 3, 1, 4, 2]$

qui est bien la deuxième grille de la figure 6.

Règle générale.

$L_{1}$ s'obtient en lisant $L$ à l'envers : $L_{1}[i] = L[n - 1 - i]$ pour $0 \leq i \leq n - 1.$

Rotation d'un quart de tour vers la droite. La reine de la case $(i,L[i])$ arrive en $(L[i], n-1-i)$ : la
ligne $L[i]$ de la grille tournée porte donc sa reine en colonne $n-1-i$, c'est-à-dire $L_{2}[L[i]] = n-1-i$.
En parcourant $i = 0,1,2,3,4$ :

$L_{2}[2] = 4, L_{2}[4] = 3, L_{2}[1] = 2, L_{2}[3] = 1, L_{2}[0] = 0,$

d'où
$\frac{L_{2} = [0, 2, 4, 1, 3]}{gure 6.}$

qui est bien la quatrième grille de la fi
Contrôle. $L_{1}$ et $L_{2}$ doivent rester des configurations valides, puisqu'une isométrie du carré
conserve lignes, colonnes et diagonales (en les permutant). Pour $L_{1} = [0,3,1,4,2]$ : sommes $L_{1}[i]+i =$
$0,4,3,7,6$ et différences $L_{1}[i]-i = 0,2,-1,1,-2$, toutes distinctes. Pour $L_{2} = [0,2,4,1,3]$ : sommes
$0,3,6,4,7$ et différences $0,1,2,-2,-1$, toutes distinctes. $\square$

initiale symétrie rotation
**Q Q Q**
**Q Q Q**
**Q Q Q**
**Q Q Q**
**Q Q Q**

$L = [2,4,1,3,0] L_{1} = [0,3,1,4,2] L_{2} = [0,2,4,1,3]$

**Figure 5** – Question 18 : la symétrie horizontale échange les lignes $i$ et $n-1-i$ (axe en pointillés) et
laisse les colonnes; la rotation d'un quart de tour vers la droite envoie la case $(i,j)$ sur $(j, n-1-i)$.

**Commentaire du correcteur.** Le mot « horizontale » est ambigu si on ne regarde pas la
figure : il désigne ici l'axe (horizontal), donc un échange des lignes, et non l'échange des colonnes.
L'exemple de la Q19 le confirme sans ambiguïté possible : `symetrie([1,0,2])` vaut `[2,0,1]`, qui
est bien la liste retournée, alors que le retournement des colonnes ( $L_{1}[i] = n - 1 - L[i]$) donnerait
`[1,2,0]`. Pour la rotation, la difficulté est que l'indice de la nouvelle liste est la valeur $L[i]$ et non
$i$ : la nouvelle liste ne se remplit donc pas dans l'ordre des indices.

**Question 19**

**Stratégie.** La règle établie en Q18 s'écrit directement : on construit la liste résultat par `append`
en parcourant les indices $n - 1,n - 2,...,0$ de $L$, ce qui n'utilise ni `reverse`, ni `reversed`, ni le
slicing.

**Rédaction.**

`0 def symetrie(L):`
```
1 """Configuration obtenue par symetrie horizontale (echange des lignes)."""
2 n = len(L)
3 M = []
4 for i in range(n):
5 M.append(L[n-1-i])
6 return M
```
Pour $i$ variant de $0$ à $n-1$, l'indice $n-1-i$ décrit $n-1,n-2,...,0$ : la liste `M` vérifie $M[i] = L[n-1-i]$,
ce qui est exactement la règle de la Q18. Les indices utilisés sont tous compris entre $0$ et $n-1$, donc
valides. Coût : $\Theta(n)$.
Vérification : pour $L =$ `[1, 0, 2]`, on obtient $M =$ `[2, 0, 1]`, valeur annoncée par l'énoncé;
pour $L = [2,4,1,3,0]$, on obtient $[0,3,1,4,2] = L_{1}$ (Q18). $\square$

**Commentaire du correcteur.** L'interdiction porte sur les trois raccourcis de Python; l'écrire
à la main coûte trois lignes. L'erreur d'indice à surveiller est `L[n-i]`, qui déborde au premier tour
( $i = 0$). Une variante correcte consiste à faire décroître explicitement l'indice avec une boucle `while`
et un compteur initialisé à $n - 1$.

**Question 20**

**Stratégie.** La relation obtenue en Q18 donne la valeur de la nouvelle liste **à un indice imposé** :
$M[L[i]] = n - 1 - i$. On ne peut donc pas construire $M$ par `append` dans l'ordre; on crée d'abord
une liste de $n$ zéros (fonction `ligne` de la Q3), puis on écrit chaque case à sa place.

**Rédaction.**

`0 def rotation(L):`
```
1 """Configuration obtenue par rotation d'un quart de tour vers la droite."""
2 n = len(L)
3 M = ligne(n)
4 for i in range(n):
5 M[L[i]] = n-1-i
6 return M
```
La ligne 3 réserve les $n$ cases (Q3). À chaque tour, la reine de la case $(i,L[i])$ est envoyée sur la case
$(L[i], n-1-i)$ : la ligne d'arrivée est $L[i]$, on y inscrit la colonne d'arrivée $n-1-i$ (ligne 5). Comme
$L$ est une configuration, ses valeurs sont deux à deux distinctes et parcourent $\{0,...,n-1\}$ : chaque
case de `M` est écrite une fois et une seule, et aucun des zéros initiaux ne subsiste. Les indices $L[i]$
sont valides puisque $0 \leq L[i] \leq n - 1$. Coût : $\Theta(n)$.

Vérification sur l'exemple de l'énoncé, $L =$ `[2, 5, 3, 1, 7, 4, 6, 0]`, $n = 8$ : $M[2] = 7$,
$M[5] = 6$, $M[3] = 5$, $M[1] = 4$, $M[7] = 3$, $M[4] = 2$, $M[6] = 1$, $M[0] = 0$, d'où $M =$
`[0, 4, 7, 5, 2, 6, 1, 3]`, la valeur annoncée. Sur $L = [2,4,1,3,0]$ on retrouve $L_{2} = [0,2,4,1,3]$
(Q18). $\square$

**Remarque.** La rotation d'un quart de tour est une isométrie de la grille : elle envoie lignes sur
colonnes, colonnes sur lignes, et échange les deux familles de diagonales. Elle transforme donc toute
configuration valide en configuration valide — c'est ce qui donne un sens à la notion de configurations
similaires de la sous-partie I.6.

**Commentaire du correcteur.** Écrire `M.append(n-1-i)` au lieu de `M[L[i]] = n-1-i` produit
une liste dans le mauvais ordre : c'est l'erreur principale de la question. Deuxième point de vigilance :
`M` doit être créée avec $n$ cases **avant** la boucle, une liste vide provoquerait une erreur d'indice dès
le premier tour. Enfin, la fonction suppose que $L$ est bien une permutation; appliquée à une liste
quelconque, elle laisserait des zéros parasites — hypothèse qu'il est bon d'expliciter.

**Question 21**

**Stratégie.** Trois questions en une : identifier l'appel de la ligne 1, donner le type et la structure
de la valeur renvoyée, expliquer l'algorithme. On répond en français, en s'appuyant sur les numéros
de lignes du code de l'énoncé.
**Rédaction.** Ligne 1. L'instruction `C = configurations(n)` appelle la fonction de la Q17 : elle
place dans `C` la liste de toutes les configurations valides du problème des $n$ reines sur une grille $n\times n$
(10 listes pour $n = 5$, 92 pour $n = 8$).
Type et structure de la valeur renvoyée. `partition(n)` renvoie

une liste de listes de listes d'entiers.

Précisément, `P` est une liste dont chaque élément `elt` est une classe : une liste de configurations,
chaque configuration étant elle-même une liste de $n$ entiers. Le premier élément `elt[0]` de chaque
classe en est le représentant — la première configuration de `C` qui n'était semblable à aucun représentant déjà rencontré — et les éléments suivants sont les configurations similaires à ce représentant.
Les classes forment une partition de `C` : chaque configuration valide apparaît dans une classe et une
seule.
Fonctionnement. La ligne 2 initialise la liste des classes à vide. La boucle de la ligne 3 traite les
configurations une à une. Pour la configuration `c` courante : le drapeau `test` est mis à `False` (ligne
4); la boucle de la ligne 5 parcourt les classes déjà construites et compare `c` au représentant `elt[0]`
de chacune (ligne 6); si elles sont similaires, `c` est ajoutée à cette classe (ligne 7) et le drapeau
passe à `True` (ligne 8). Après ce parcours, si aucune classe n'a accueilli `c` (ligne 9), c'est que `c` n'est
semblable à aucune configuration déjà classée : on ouvre pour elle une nouvelle classe, réduite à
elle-même (ligne 10). La ligne 11 renvoie la liste des classes.
Deux remarques de correction. D'une part, la boucle de la ligne 5 ne s'interrompt pas après un
succès; ce n'est pas un défaut de correction, car la similarité est une relation d'équivalence (réflexive,
symétrique, transitive, puisque les transformations considérées forment un groupe : rotations et
symétries du carré). Si `c` était similaire à deux représentants distincts, ces deux représentants seraient
similaires entre eux, et le second n'aurait jamais ouvert de classe. Une configuration rejoint donc au
plus une classe. D'autre part, il suffit de comparer `c` au seul représentant `elt[0]`, et non à tous les
membres de la classe, pour la même raison de transitivité.
Coût. Dans le pire des cas, chaque configuration est comparée à toutes les classes déjà créées :
$O(\vert C\vert^{2})$ appels à `similaires`.

Illustration. Pour $n = 5$, les 10 configurations se répartissent en $2$ classes, de tailles $8$ et $2$; pour
$n = 8$, les 92 configurations se répartissent en $12$ classes, onze de taille $8$ et une de taille $4$ (celle
dont les configurations sont invariantes par un demi-tour). $\square$

**Commentaire du correcteur.** « Décrire complètement la structure » veut dire aller jusqu'au
bout de l'emboîtement : répondre « une liste » ne suffit pas, il faut dire liste de classes de configurations, chacune étant une liste d'entiers, et préciser le rôle particulier de elt[0]. L'autre attente est
le rôle du drapeau `test`, qui est le seul moyen, en sortie de la boucle interne, de savoir si une classe
a accueilli `c` — un `else` accroché au `if` de la ligne 6 serait faux, car il se déclencherait à chaque
classe non concernée.

**I.7 — Des graphes pour aller plus vite et plus loin**

**Question 22**

**Stratégie.** Le graphe décrit par la figure 7 a pour sommets les configurations partielles : la liste
vide au niveau 0, puis les listes de longueur $k$ au niveau $k$, un arc reliant $L$ à $L$ suivi d'une colonne $j$.
Le parcours est un parcours en profondeur récursif : on ajoute une reine, on teste la validité partielle

avec `est_possible` (Q10), on descend si le test réussit, et on retire la reine (retour arrière) sinon.
La liste courante joue le rôle de pile, d'où le couple `append` / `pop`.
**Rédaction.** On écrit la fonction `explore`, qui prend la configuration partielle courante `L` et la
taille `n`, et renvoie soit une solution complète prolongeant `L`, soit $-1$.

`0 def explore(L, n):`
```
1 """Solution de taille n prolongeant la configuration partielle L,
2 ou -1 s'il n'en existe pas."""
3 if len(L) == n:
4 return L
5 for j in range(n):
6 L.append(j)
7 if est_possible(L):
8 R = explore(L, n)
9 if R != -1:
10 return R
11 L.pop()
12 return -1
13
14 def resout_graphe(n):
15 """Liste gagnante de positions pour une grille n x n, ou -1."""
16 return explore([], n)
```
Ce que font les zones clés. Ligne 3–4 : cas d'arrêt, la configuration est complète donc c'est une
solution, on la renvoie et le parcours s'arrête. Ligne 5 : on essaie toutes les colonnes possibles pour
la reine suivante — ce sont les arcs sortants du sommet courant sur la figure 7. Ligne 6 : on place la
reine (on descend d'un niveau). Ligne 7 : test d'élagage; si la configuration partielle est déjà invalide,
tout le sous-arbre issu de ce sommet est inutile et n'est pas visité, ce qui est le facteur de rapidité
annoncé par l'énoncé. Ligne 8–10 : on descend récursivement et on remonte la solution trouvée sans
poursuivre le parcours. Ligne 11 : retour arrière, on enlève la dernière reine jouée. Ligne 12 : toutes
les colonnes ont échoué, on signale l'échec par $-1$.
Correction. Montrons par récurrence descendante sur $k = n -$ `len(L)` la propriété : si $L$ est
une configuration partielle valide de longueur $n - k$, alors **explore(L, n)** renvoie une solution de
longueur $n$ prolongeant $L$ s'il en existe une, et $-1$ sinon; et à la sortie de l'appel, en cas d'échec, $L$
a retrouvé son contenu initial.
$k = 0$ : $L$ est de longueur $n$ et valide, c'est une solution; la ligne 4 la renvoie.
$k > 0$ : toute solution prolongeant $L$ commence par $L$ suivi d'une colonne $j \in \{0,...,n - 1\}$, et
sa restriction aux $n - k + 1$ premières lignes est valide, donc vérifie le test de la ligne 7. La boucle
5 examine tous les $j$ possibles; pour chacun, ou bien `est_possible` échoue et aucune solution ne
prolonge $L + [j]$ (une sous-liste initiale d'une configuration valide est valide), ou bien l'hypothèse
de récurrence s'applique à $L + [j]$, de longueur $n - k + 1$. Si l'un des appels réussit, la solution est
remontée telle quelle (lignes 9–10) et aucun `pop` n'est exécuté sur ce chemin : la liste renvoyée est
bien complète. Si tous échouent, chaque `append` de la ligne 6 a été défait par le `pop` de la ligne 11,
$L$ est intacte, et la ligne 12 renvoie $-1$ à bon droit.
Terminaison. La quantité $n-$ `len(L)` est un entier positif qui décroît strictement à chaque appel
récursif : la profondeur des appels est au plus $n$.
Appliqué à la liste vide (ligne 16), qui est valide, l'énoncé de la propriété donne exactement la
spécification demandée pour `resout_graphe`.
Vérifications. `resout_graphe(4)` renvoie `[1, 3, 0, 2]` — la première solution dans l'ordre
lexicographique, la configuration gagnante de la figure 4 étant l'autre solution pour $n = 4$ — et
`resout_graphe(8)` renvoie `[0, 4, 7, 5, 2, 6, 1, 3]`. $\square$

**niveau 0** $[ ]$

**niveau 1** $[0] [1] [2] [3]$

$\times$ **: élagué par** `est_possible`
**niveau 2** $[1,0] [1,1] [1,2] [1,3]$
$\times \times \times$

**niveau 3** $[1,3,0]$

**niveau 4** $[1,3,0,2]$ **solution : on remonte sans poursuivre**

**Figure 6** – Question 22, cas $n = 4$ : parcours en profondeur du graphe des placements. Sous le
sommet $[1]$, trois des quatre colonnes sont éliminées par le test de la ligne 7 (colonne déjà occupée
pour $[1,1]$, diagonales pour $[1,0]$ et $[1,2]$) : leurs sous-arbres ne sont jamais visités. Le chemin restant
conduit à la solution $[1,3,0,2]$.

**Commentaire du correcteur.** Trois points décident de la justesse du code. Le `pop` de la ligne
11 doit être hors du `if` de la ligne 7 : la reine doit être retirée aussi bien après un échec du test
qu'après un sous-arbre exploré en vain, faute de quoi la liste enfle et la fonction devient fausse. La
valeur de retour $-1$ doit être distinguée d'une solution : tester `if R != -1` et non `if R` (une liste non
vide est vraie, mais un test flou est une mauvaise habitude). Enfin, c'est bien `est_possible` (Q10)
qu'il faut appeler ici, et non `est_solution` (Q11) : sur une configuration partielle, la condition (d)
est fausse par construction, et le parcours n'irait jamais au-delà du niveau 1. Signalons pour finir
que, l'énoncé rappelant qu'une solution existe dès $n \geq 4$, la valeur $-1$ n'est jamais renvoyée en
pratique par `resout_graphe` — elle n'en fait pas moins partie de la spécification.

**Question 23**

**Stratégie.** On repart de `explore` en changeant ce qui est remonté : non plus une solution,
mais un nombre de solutions. Deux modifications suffisent : le cas d'arrêt renvoie $1$ (la configuration
complète atteinte est une solution), et on n'interrompt plus le parcours après un succès — on cumule
les résultats des sous-arbres.

**Rédaction.**

`0 def explore2(L, n):`
```
1 """Nombre de solutions de taille n prolongeant la partielle L."""
2 if len(L) == n:
3 return 1
4 total = 0
5 for j in range(n):
6 L.append(j)
7 if est_possible(L):
8 total = total + explore2(L, n)
9 L.pop()
10 return total
11
12 def compte(n):
13 """Nombre de solutions pour une grille n x n."""
14 return explore2([], n)
```

Différences avec **explore**, ligne à ligne. Ligne 3 : on renvoie $1$ au lieu de la configuration — un
sommet du dernier niveau atteint par ce parcours est nécessairement une solution, puisqu'on n'y
descend qu'après le test de la ligne 7. Ligne 4 : un accumulateur, initialisé à $0$. Ligne 8 : on ajoute
le nombre de solutions du sous-arbre au lieu de remonter aussitôt. Ligne 9 : le `pop` est maintenant
exécuté dans tous les cas, sans exception, puisqu'aucun `return` anticipé ne peut court-circuiter la
boucle.
Correction. Par récurrence descendante sur $n-$ `len(L)`, comme en Q22 : si $L$ est une configuration
partielle valide, `explore2(L, n)` renvoie le nombre de solutions de longueur $n$ prolongeant $L$, et laisse
$L$ inchangée. Cas de base : $L$ est de longueur $n$, elle se prolonge d'une seule façon (elle-même), la
ligne 3 renvoie $1$. Hérédité : les prolongements de $L$ se répartissent selon la colonne $j$ de la reine
suivante, en classes deux à deux disjointes; ceux pour lesquels $L + [j]$ est invalide sont en nombre
nul (aucune solution n'a de préfixe invalide) et les autres sont comptés par l'appel de la ligne 8,
d'après l'hypothèse de récurrence. La somme des lignes 5–8 compte donc chaque solution une fois et
une seule.
Vérifications. `compte(4)` vaut $2$, `compte(5)` vaut $10$ et `compte(8)` vaut $92$ : on retrouve les
valeurs annoncées par l'énoncé après la Q17, ce qui confirme que les deux méthodes — énumération
exhaustive des permutations et parcours élagué du graphe — comptent bien le même ensemble. $\square$

**Commentaire du correcteur.** L'erreur qui coûte la question est de conserver un `return` dans
la boucle : le parcours s'arrêterait à la première solution et la fonction ne compterait rien. Attention
aussi à ne pas renvoyer `total` depuis l'intérieur de la boucle (ligne 10 mal indentée) : seule la première
colonne serait explorée. Enfin, l'accumulateur doit être remis à zéro à chaque appel — c'est le cas ici
puisque `total` est une variable locale; une variable globale partagée entre les appels récursifs serait
une faute d'analyse, la portée lexicale de Python interdisant d'ailleurs de la modifier sans déclaration
explicite.
## Partie II — Base de données d'un serveur de jeu en ligne

**Lecture du schéma.** La base comporte quatre tables. `Clients` et `Jeux` portent les entités; `Factures`
et `Records` portent les associations entre un client et un jeu, chacune par un couple de clés étrangères
( `id_client`, `id_jeu`). Toutes les jointures utiles sont donc des équi-jointures sur une égalité de clés,
ce que le programme autorise (§3.1 : jointures internes $T_{1}$ `JOIN` $T_{2}$ `ON` $\varphi$, $\varphi$ conjonction d'égalités).

**Factures**
clé primaire : id\_facture
clés étrangères : id\_client, id\_jeu
date\_achat, montant

**Clients**
**Jeux**
clé primaire : id\_client
clé primaire : id\_jeu
nom, prenom, email
nom\_jeu, description, prix
date\_inscription, anniversaire

**Records**
clé primaire : id\_record
clés étrangères : id\_client, id\_jeu
score, date\_record

**Figure 7** – Schéma sagittal de la base (annexe 1). Chaque flèche va d'une clé étrangère vers la clé
primaire qu'elle référence.

**Remarque.** Deux observations sur l'annexe 1, sans conséquence sur les quatre requêtes. D'une
part, la table `Clients` affiche pour le client 2 la valeur `'22-05'2024'` : c'est manifestement une

coquille pour `'22-05-2024'`, la même date que celle du client 3. D'autre part, les dates sont stockées
comme des chaînes au format `'JJ-MM-AAAA'`, dont l'ordre lexicographique ne coïncide pas avec l'ordre
chronologique; aucune des questions ne demandant de trier ou de comparer des dates, cela ne gêne
pas ici, mais toute requête employant `ORDER BY date_achat` ou une comparaison de dates serait à
proscrire avec ce format.

**Question 24**

**Stratégie.** Une seule table est concernée : une projection sur trois attributs et une sélection sur
`anniversaire`. Le format imposé par l'énoncé est `'JJ-MM'` : le 3 juillet s'écrit `'03-07'`, avec le jour
d'abord.

**Rédaction.**

`SELECT nom, prenom, email`
`FROM Clients`
`WHERE anniversaire = '03-07';`

Sur l'extrait de l'annexe 1, cette requête renvoie les clients 1 (`'Dupont'`, `'Jean'`) et 3 (`'Cruise'`,
`'Tom'`), qui ont tous deux `anniversaire = '03-07'`. $\square$

**Commentaire du correcteur.** Deux pièges de format : écrire `'07-03'` (inversion jour/mois) ou
`'3-07'` (le jour est sur deux chiffres dans toute la table, donc la comparaison de chaînes échouerait).
Le champ `anniversaire` contient le jour anniversaire, pas la date de naissance : il ne faut pas aller
chercher `date_inscription`. Enfin, une chaîne se délimite par des apostrophes simples en SQL.

**Question 25**

**Stratégie.** Le nom et le prénom sont dans `Clients`, les dates d'achat dans `Factures` : il faut
une jointure interne sur l'égalité des `id_client`. La sélection porte sur l' `email`, attribut de `Clients`.

**Rédaction.**
```
SELECT Clients.nom, Clients.prenom, Factures.date_achat
FROM Clients JOIN Factures ON Clients.id_client = Factures.id_client
WHERE Clients.email = 'myriam.sarr@ccinp.edu';
```
La jointure apparie chaque client avec ses factures; la clause `WHERE` ne retient que celles du client
visé. Le résultat comporte une ligne par achat effectué par ce client : le nom et le prénom y sont
répétés, ce qui est normal — c'est le « récapitulatif des achats » demandé. $\square$

**Commentaire du correcteur.** L'attribut `id_client` existe dans les deux tables : ne pas le
préfixer par le nom de sa table rendrait la référence ambiguë et la requête serait rejetée. Ne pas
ajouter de `DISTINCT` : deux achats effectués le même jour produisent deux lignes identiques, que
`DISTINCT` fusionnerait à tort — le récapitulatif doit les montrer tous les deux. Enfin, la sélection sur
l'email doit se lire sur `Clients`; `Factures` ne contient pas cet attribut.

**Question 26**

**Stratégie.** « La somme de tous ses achats » appelle l'agrégat `SUM` et un regroupement par client.
On joint `Clients` et `Factures`, on groupe par la clé primaire du client — et non par son nom, qui
pourrait être partagé par deux homonymes — et on projette les attributs demandés.

**Rédaction.**
```
SELECT Clients.nom, Clients.email, SUM(Factures.montant) AS total_depense
```

```
FROM Clients JOIN Factures ON Clients.id_client = Factures.id_client
GROUP BY Clients.id_client, Clients.nom, Clients.email;
```
Chaque groupe rassemble toutes les factures d'un même client; `SUM` en additionne les montants, et
le renommage `AS total_depense` donne un nom lisible à la colonne calculée. Les attributs `nom` et
`email`, projetés sans agrégation, figurent dans le `GROUP BY`, comme l'exige la norme SQL99 à laquelle
le programme se réfère. $\square$

**Commentaire du correcteur.** Grouper sur le seul `nom` est l'erreur de fond : deux clients
homonymes verraient leurs dépenses fusionnées. Il faut grouper sur la clé primaire. Deuxième point,
à énoncer explicitement : la jointure interne écarte les clients n'ayant jamais rien acheté — ils
n'apparaissent pas dans le résultat, alors que la formulation « pour chaque client du site » pourrait
les appeler. Les rattraper demanderait une jointure externe, hors programme en TSI (le programme
ne retient que les jointures internes, et `NULL` y est explicitement hors programme); on s'en tient donc
à la jointure interne, en signalant la restriction. Enfin, si le gestionnaire veut ses « meilleurs clients »
en tête, il suffit d'ajouter `ORDER BY total_depense DESC`, ce que la question ne demande pas.

**Question 27**

**Stratégie.** Un maximum par jeu : agrégat `MAX` sur `score`, groupé par jeu, après jointure de `Jeux`
et `Records` sur `id_jeu`.

**Rédaction.**
```
SELECT Jeux.nom_jeu, MAX(Records.score) AS meilleur_score
FROM Jeux JOIN Records ON Jeux.id_jeu = Records.id_jeu
GROUP BY Jeux.id_jeu, Jeux.nom_jeu;
```
Chaque groupe rassemble tous les records enregistrés pour un même jeu, tous joueurs confondus; `MAX`
en extrait le meilleur score. Le regroupement se fait sur `id_jeu`, clé primaire, pour ne pas confondre
deux jeux qui porteraient le même nom, et `nom_jeu` est ajouté au `GROUP BY` puisqu'il est projeté
sans agrégation. $\square$

**Commentaire du correcteur.** Trois écueils. Écrire `SELECT nom_jeu, MAX(score)` sans `GROUP`
`BY` renverrait une seule ligne : le meilleur score toutes catégories, pas « le meilleur score pour chaque
jeu ». Ajouter le nom du détenteur du record ne s'obtient pas en projetant `Clients.nom` à côté de
`MAX(score)` — rien ne garantirait que le nom affiché soit celui du recordman; il faudrait une requête
imbriquée comparant chaque score au maximum de son jeu, ce que la question ne demande pas.
Enfin, comme en Q26, un jeu sans aucun record n'apparaît pas dans le résultat, la jointure étant
interne.

**FIN**
