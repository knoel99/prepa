# Copie IA — Épreuve spécifique d'informatique

CCINP, session 2026 — filière TPC (sujet TPC5IN), durée 3 heures
« Autour de jeux » : le problème des $n$ reines, puis une base de données de jeu en ligne

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié. Ce document a été
rédigé à partir du seul énoncé et du programme officiel d'informatique de la filière TPC (arrêté
2021) : c'est une copie IA, pas un corrigé du jury. Aucune statistique, aucune attente et aucun
barème ne sont attribués au jury; les blocs « Commentaire du correcteur » ne signalent que les
pièges intrinsèques de chaque question et les exigences du programme.

**Note de lecture.** L'énoncé renvoie à un Document Réponse (DR) pour les questions à compléter
(Q2, Q5, Q12, Q16, Q22, Q23). Ce DR n'accompagne pas le sujet diffusé; les squelettes de code à
trous ne sont donc pas reproductibles ici. Ces questions sont traitées en écrivant la fonction complète,
ce qui contient a fortiori la réponse attendue dans les pointillés. Tous les codes de ce document ont
été exécutés sous Python 3 et toutes les requêtes SQL sous SQLite; les valeurs annoncées (10
configurations pour $n = 5$, 92 pour $n = 8$) ont été retrouvées par le programme.

**Thème et fil directeur.** Le sujet est un parcours guidé du problème des $n$ reines : placer $n$ reines sur
un échiquier $n\times n$ sans que deux d'entre elles ne partagent une ligne, une colonne ou une diagonale.
Tout repose sur un choix de représentation : une configuration est codée par une liste `L` de $n$ entiers,
`L[i]` étant la colonne de la reine de la ligne `i`. Ce codage rend la contrainte « une reine par ligne
» automatique et transforme les trois autres contraintes en trois tests d'unicité (colonnes, sommes
$i +$ `L[i]`, différences `L[i]` $- i$). La partie I explore alors trois algorithmes de difficulté croissante —
tirage aléatoire, énumération exhaustive des permutations, parcours en profondeur avec retour sur
trace — et mesure ce que chacun coûte. La partie II, indépendante, est un exercice de requêtes SQL
sur la base d'un site de jeux.

**Carte stratégique (lecture de la structure du sujet).** Le sujet compte 27 questions pour trois
heures, réparties en deux parties indépendantes : 23 questions en partie I (Python, algorithmique,
complexité) et 4 en partie II (SQL). L'énoncé annonce lui-même ses dépendances : les sous-parties
I.4 et I.5 supposent Q11, la sous-partie I.6 suppose Q17, la sous-partie I.7 suppose Q10, et il autorise explicitement à réutiliser les fonctions des questions précédentes sans les avoir écrites. Trois
conséquences pratiques :
— les fonctions `tous_distincts` (Q8), `est_possible` (Q10) et `est_solution` (Q11) sont le pivot
de toute la partie I : elles servent en I.4, I.5 et I.7. Une erreur de signe dans les diagonales se
paie sur toute la partie;
— la partie II est indépendante et courte : elle ne demande ni le reste du sujet ni de Python. Il n'y
a aucune raison de la laisser de côté;
— les questions de lecture de code (Q15, Q21) et de correction de code (Q9) ne demandent aucune
invention : elles se traitent en déroulant le code sur l'exemple donné, à la main, puis en formulant
ce qui a été observé.

## Partie I — Des algorithmes pour résoudre le problème des $n$ reines

**I.1 — Introduction**

**Q1**

**Stratégie.** Il faut lire la figure 4 case par case, relever les quatre positions de la configuration
perdante, puis exhiber **une** paire de reines en conflit. Les lignes et les colonnes se vérifient d'un coup
d'œil; le conflit sera donc à chercher sur une diagonale.
**Rédaction.** Sur la configuration perdante de la figure 4, les reines occupent les cases $(0,0)$, $(1,2)$,
$(2,3)$ et $(3,1)$, notées (ligne, colonne). Il y a bien une reine par ligne et les colonnes occupées, $0$, $2$,
$3$ et $1$, sont deux à deux distinctes : ces deux contraintes sont respectées.
En revanche, les reines placées en $(1,2)$ et $(2,3)$ vérifient

$2 - 1 = 3 - 2 = 1,$

c'est-à-dire qu'elles ont la même différence colonne moins ligne : elles sont sur une même **diagonale**
**descendante**, et elles y sont même adjacentes. La reine de la ligne 1 contrôle donc la case occupée par
la reine de la ligne 2. **La configuration perdante place deux reines sur une même diagonale**
**descendante, ce qui viole la consigne du problème.** $\square$

0 1 2 3 0 1 2 3
0 D 0 D
1 D 1 D
2 D 2 D
3 D 3 D

**gagnante :** $[2,0,3,1]$ **perdante :** $[0,2,3,1]$

**Figure 1** – Les deux configurations de la figure 4 de l'énoncé (lignes numérotées de haut en bas,
colonnes de gauche à droite). Le trait épais relie les reines $(1,2)$ et $(2,3)$ : elles sont sur la même
diagonale descendante, ce qui invalide la configuration de droite.

**Commentaire du correcteur.** Question d'entrée : elle ne demande qu'une lecture soigneuse de la
figure et une justification **nommée**. Deux écueils. Le premier est de répondre « les reines se contrôlent
» sans dire lesquelles ni sur quelle diagonale : une réponse qui n'exhibe pas la paire fautive ne prouve
rien. Le second est de confondre les deux familles de diagonales : ici, la différence colonne $-$ ligne est
constante, il s'agit donc d'une diagonale **descendante** (au sens de la figure 1, celle qui va vers le bas
à droite), et non montante. Il suffit d'un conflit pour conclure : on n'a pas à examiner les six paires.

**Q2**

**Stratégie.** Le codage impose de lire la figure ligne par ligne, dans l'ordre des lignes croissantes, et
de noter à chaque fois la colonne occupée.
**Rédaction.** En relevant les positions déjà établies à la question Q1 :

configuration gagnante : $L = [2, 0, 3, 1]$ configuration perdante : $L = [0, 2, 3, 1]$

On vérifie sur la première que les colonnes $2,0,3,1$ sont distinctes, que les sommes $L[i] + i$ valent
$2,1,5,4$ (distinctes) et que les différences $L[i] - i$ valent $2,-1,1,-2$ (distinctes) : elle satisfait bien
les critères (a), (b), (c) qui seront énoncés en I.3. Sur la seconde, les différences valent $0,1,1,-2$ : la
valeur $1$ apparaît deux fois, ce qui retrouve le conflit de la question Q1. $\square$

**Commentaire du correcteur.** Le risque est l'inversion des rôles : `L[i]` est la colonne de la reine
de la ligne `i`, et non l'inverse. Le sujet fournit un garde-fou, la configuration de la figure 5 codée
$[2,4,1,3,0]$ : il faut prendre dix secondes pour la relire et vérifier son propre sens de lecture avant
de répondre. Deuxième piège, la numérotation part de $0$, pas de $1$; une réponse $[3,1,4,2]$ trahit un
décalage d'indice qui contaminerait ensuite tout le sujet.

**I.2 — Mise en place d'un affichage**

**Q3**

**Stratégie.** L'annexe A du programme autorise la construction d'une liste par répétition `[e] * n`.
C'est la réponse la plus courte, et elle est en temps linéaire. Le module `numpy` est explicitement
interdit par l'énoncé.

**Rédaction.**

`0 def ligne(n):`
```
1 """n : entier naturel. Renvoie une liste de n zeros."""
2 return [0] * n
```
Une variante par accumulation, tout aussi acceptable, consiste à partir de la liste vide et à empiler
`n` zéros :

`0 def ligne(n):`
`1 L = []`
`2 for k in range(n):`
`3 L.append(0)`
`4 return L`

Les deux versions renvoient `[0, 0, 0, 0, 0]` pour `n = 5` et une liste vide pour `n = 0`. $\square$

**Commentaire du correcteur.** Rien de difficile, mais le cas $n = 0$ mérite un regard : les deux
codes renvoient `[]`, ce qui est le comportement raisonnable. La seule vraie faute possible est d'écrire
`[0 * n]`, qui renvoie la liste `[0]` à un élément — l'astérisque doit porter sur la liste, pas sur son
contenu.

**Q4**

**Stratégie.** L'énoncé insiste : « $n$ listes distinctes ». C'est un avertissement contre le piège classique
`[[0] * n] * n`, qui duplique $n$ fois la même référence. On réutilise donc la fonction `ligne` dans une
boucle, chaque appel créant une liste neuve.

**Rédaction.**

`0 def grille(n):`
```
1 """n : entier naturel. Renvoie n listes distinctes de n zeros."""
2 G = []
3 for i in range(n):
4 G.append(ligne(n))
5 return G
```
À la ligne 4, chaque appel `ligne(n)` construit une liste nouvelle, stockée à une adresse
propre : les $n$ sous-listes de `G` sont bien deux à deux distinctes. L'appel `grille(3)` renvoie
`[[0, 0, 0], [0, 0, 0], [0, 0, 0]]`. $\square$

**Commentaire du correcteur.** C'est le premier vrai piège du sujet, et il est signalé par l'énoncé.
Avec `G = [[0] * n] * n`, l'affichage est identique, mais l'affectation `G[0][0] = 1` met un $1$ dans
toutes les lignes, car les $n$ cases de `G` pointent vers un seul et même objet liste. La question suivante
(Q5) écrit précisément dans `G[i][j]` : une erreur ici produirait une grille entièrement remplie de $1$.
Le programme demande explicitement que le choix des collections soit « un choix éclairé »; expliquer
en une phrase pourquoi les listes doivent être distinctes vaut mieux que de le subir.

**Q5**

**Stratégie.** Deux écritures sont possibles : parcourir toutes les cases et tester `L[i] == j` (double
boucle), ou écrire directement le $1$ à sa place, `G[i][L[i]] = 1`. C'est la seconde que l'énoncé valorise :
elle ne fait qu'un passage sur `L`.

**Rédaction.**

`0 def remplir(L):`
```
1 """L : liste de n positions. Renvoie la grille n x n associee."""
2 n = len(L)
3 G = grille(n)
4 for i in range(n):
5 G[i][L[i]] = 1
6 return G
```
La boucle des lignes 4–5 place, pour chaque ligne `i`, un unique $1$ à la colonne `L[i]` : c'est exactement
la spécification demandée, $G[i][j] = 1$ si et seulement si $j = L[i]$. Test :

`>>> remplir([1, 3, 0, 2])`
```
[[0, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0]]
```
ce qui est bien la valeur annoncée par l'énoncé. $\square$

**Commentaire du correcteur.** Une précision s'impose sur la complexité, car l'énoncé la valorise.
La phase de remplissage (lignes 4–5) coûte $O($ `len(L)`$)$ opérations, contre $O(n^{2})$ pour la double boucle
avec test `L[i] == j` : c'est bien le gain demandé. En revanche le coût total de `remplir` ne peut pas
descendre en dessous de $\Theta(n^{2})$, puisque la valeur renvoyée est un tableau de $n^{2}$ cases qu'il faut bien
créer (ligne 3). Annoncer « ma fonction est linéaire » sans cette nuance serait faux; annoncer « le
remplissage est linéaire, la création de la grille reste quadratique car il y a $n^{2}$ cases » est exact et
montre qu'on sait ce qu'on compte. Second point : la fonction ne vérifie pas que les `L[i]` sont dans
$\{0,...,n-1\}$; si ce n'était pas le cas, la ligne 5 lèverait une erreur d'indice. L'énoncé garantit cette
hypothèse, il suffit de la mentionner.

**Q6**

**Stratégie.** « Ne renvoie rien mais affiche » : la fonction ne contient aucun `return` et se contente d'un
`print` par ligne. L'exemple de l'énoncé montre que chaque ligne est affichée telle quelle, crochets et
virgules compris : un simple `print` de la sous-liste suffit.

**Rédaction.**

`0 def affiche(G):`
```
1 """G : grille. Affiche G ligne par ligne, ne renvoie rien."""
2 for ligne_courante in G:
3 print(ligne_courante)
```
Sur l'exemple de l'énoncé :

```
>>> affiche(remplir([1, 3, 0, 2]))
[0, 1, 0, 0]
[0, 0, 0, 1]
[1, 0, 0, 0]
[0, 0, 1, 0]
```
$\square$

**Commentaire du correcteur.** Deux points de vigilance. D'abord le nom de la variable de boucle :
appeler `ligne` l'élément courant masquerait la fonction `ligne` de la question Q3 dans le reste de
la fonction — le programme demande une « portée lexicale » maîtrisée, on évite donc la collision.
Ensuite, l'énoncé demande une fonction sans valeur de retour : ajouter `return G` en fin de fonction
ne répond pas à la question posée. L'affichage demandé est exactement celui de `print` appliqué à
une liste; il n'y a pas lieu de reformater les crochets.

**I.3 — Tester si une configuration est valide**

**Q7**

**Stratégie.** Le codage par liste rend automatique une des quatre contraintes; il faut d'abord le dire,
puis traduire (a) et (b)–(c) en termes de cases de l'échiquier. La clé est l'identification des deux
familles de diagonales : sur une diagonale montante, la somme ligne + colonne est constante; sur
une descendante, c'est la différence colonne $-$ ligne.

**Rédaction.** Notons que la reine de la ligne $i$ occupe la case $(i, L[i])$. Le codage lui-même garantit
qu'il y a au plus une reine par ligne, puisque la ligne $i$ ne possède qu'une case mémorisée, `L[i]`.
Condition (a). Les `L[i]` sont les colonnes occupées. Dire qu'ils sont deux à deux distincts, c'est
dire que deux reines n'occupent jamais la même colonne : **(a) traduit la contrainte « au plus**
**une reine par colonne ».**
Conditions (b) et (c). Deux cases $(i,j)$ et $(i^{\prime},j^{\prime})$ sont sur une même diagonale montante lorsque
$i + j = i^{\prime} + j^{\prime}$ (quand on descend d'une ligne, on recule d'une colonne), et sur une même diagonale
descendante lorsque $j-i = j^{\prime}-i^{\prime}$ (quand on descend d'une ligne, on avance d'une colonne). Appliqué
aux reines, cela donne :

(b) $L[i] + i$ deux à deux distincts $\Leftarrow\Rightarrow$ au plus une reine par diagonale montante,

(c) $L[i] - i$ deux à deux distincts $\Leftarrow\Rightarrow$ au plus une reine par diagonale descendante.

**Le respect de (a) exprime donc la contrainte de colonne, celui de (b) et (c) les deux**
**contraintes de diagonale, la contrainte de ligne étant assurée par le codage lui-même.**
$\square$

0 1 2 3 4 0 1 2 3 4
0 0 1 2 3 4 0 0 1 2 3 4
1 1 2 3 4 5 1 -1 0 1 2 3
2 2 3 4 5 6 2 -2 -1 0 1 2
3 3 4 5 6 7 3 -3 -2 -1 0 1
4 4 5 6 7 8 4 -4 -3 -2 -1 0

(b) $i + j$ : montantes (c) $j - i$ : descendantes

**Figure 2** – Chaque case porte la valeur de l'invariant de sa diagonale : à gauche $i + j$ (constant le
long d'une diagonale montante, grisée pour $i+j = 3$), à droite $j-i$ (constant le long d'une diagonale
descendante, grisée pour $j - i = 1$). Deux reines sont en conflit exactement lorsqu'elles portent la
même valeur dans l'une des deux grilles, ou la même colonne.

**Commentaire du correcteur.** La question demande d'expliquer, donc de relier une écriture arithmétique à une contrainte géométrique : une réponse du type « (a) signifie que les éléments sont
distincts » paraphrase l'énoncé sans rien traduire. Le piège de fond est l'échange entre (b) et (c) :
avec des lignes numérotées de haut en bas, c'est la somme qui est constante sur une diagonale montante. Le vérifier sur un cas concret, par exemple les cases $(0,3)$ et $(1,2)$ de la figure 1 qui sont bien
sur une même montante et vérifient $0+3 = 1+2$, coûte une ligne et sécurise toute la suite du sujet.
Enfin, il faut penser à dire que la contrainte de ligne est gratuite : c'est tout l'intérêt du codage
proposé en Q2, et c'est pour cela que la liste des conditions n'en compte que trois plus la taille.

**Q8**

**Stratégie.** L'énoncé impose l'algorithme : un dictionnaire jouant le rôle d'ensemble des valeurs déjà
vues, et une sortie anticipée dès la première répétition. L'annexe 2 rappelle que le test d'appartenance
à un dictionnaire et l'insertion coûtent $O(1)$; c'est ce qui rend la méthode linéaire.

**Rédaction.**

`0 def tous_distincts(L):`
```
1 """L : liste. True si les elements de L sont deux a deux distincts."""
2 presents = dict()
3 for x in L:
4 if x in presents:
5 return False
6 presents[x] = True
7 return True
```
Correction. On montre l'invariant suivant : avant chaque tour de la boucle de la ligne 3, les clés de
`presents` sont exactement les éléments déjà parcourus de `L`, et ceux-ci sont deux à deux distincts.
Il est vrai initialement ( `presents` est vide, aucun élément n'a été parcouru). S'il est vrai avant un
tour traitant l'élément `x` : ou bien `x` est déjà une clé, donc `x` a déjà été rencontré, et la ligne 5 renvoie
`False` à bon droit; ou bien il ne l'est pas, donc `x` est distinct de tous les précédents, et la ligne 6
rétablit l'invariant. Si la boucle se termine, tous les éléments ont été parcourus sans doublon : le
`True` de la ligne 7 est correct. La terminaison est immédiate, la boucle parcourant une liste finie.
Complexité. Au pire (aucun doublon), la boucle fait `len(L)` tours, chacun composé d'un test
d'appartenance et d'une insertion, tous deux en $O(1)$ d'après l'annexe 2 : le coût est $O(n)$ pour
$n =$ `len(L)`. $\square$

**Commentaire du correcteur.** L'erreur qui coûte le plus cher est d'utiliser une liste `presents` et
le test `x in presents` : l'annexe 2 rappelle que ce test est en $O($ `len(L)`$)$ sur une liste, ce qui ferait
retomber la fonction en $O(n^{2})$ et ruinerait la comparaison demandée en Q9. La valeur associée à la clé
n'a aucune importance (l'énoncé propose `True`) : c'est la présence de la clé qui porte l'information.
Enfin, il faut renvoyer `False` à l'intérieur de la boucle, et non mémoriser un drapeau : l'énoncé
demande explicitement de « quitter la fonction ».

**Q9**

**Stratégie.** On déroule le code de l'étudiant sur un cas minimal pour localiser les fautes, on les
corrige toutes, puis on compte les opérations dans le pire des cas pour les deux versions. Le pire des
cas, pour ces deux fonctions, est celui où il n'y a pas de doublon : aucune sortie anticipée n'a alors
lieu.
**Rédaction.** Diagnostic. Le code proposé comporte trois défauts.
— Ligne 3 : `for j in range(i, n)` autorise $j = i$. Le test de la ligne 4 compare alors `L[i]`
à lui-même, ce qui est toujours vrai. Il faut comparer chaque élément aux suivants, donc

`range(i+1, n)`.
— Ligne 5 : trouver deux éléments égaux signifie qu'ils ne sont pas tous distincts; il faut renvoyer
`False`, pas `True`.
— Ligne 6 : symétriquement, avoir épuisé toutes les paires sans égalité signifie que tous les éléments
sont distincts; il faut renvoyer `True`.
Tel qu'il est écrit, le code renvoie donc `True` pour toute liste non vide et `False` pour la liste vide :
il est faux dans tous les cas. Version corrigée :

`0 def tous_distincts2(L):`
`1 n = len(L)`
`2 for i in range(n):`
`3 for j in range(i+1, n):`
`4 if L[i] == L[j]:`
`5 return False`
`6 return True`

Comparaison des complexités. Pour `tous_distincts` (Q8), le pire des cas est une liste sans doublon :
la boucle fait $n$ tours et chaque tour coûte $O(1)$ (test d'appartenance et insertion dans un dictionnaire,
annexe 2), soit un coût en $O(n)$.
Pour `tous_distincts2` corrigée, le pire des cas est également une liste sans doublon, car aucun
`return` anticipé n'intervient. Le nombre de comparaisons effectuées est alors
$\sum_{i=0}^{n-1}\bigl(n - 1 - i\bigr) = \sum_{k=0}^{n-1}k = \frac{n(n - 1)}{2},$

chaque comparaison coûtant $O(1)$ (accès par indice à une liste). Le coût est donc en $O(n^{2})$.

`tous_distincts` $: O(n)$ contre `tous_distincts2` $: O(n^{2})$

Le dictionnaire fait gagner un facteur $n$ : c'est exactement le prix de la recherche « à la main » d'un
élément déjà vu, remplacée par un accès en temps constant. $\square$

)s
ac `tous_distincts2` : $n(n - 1)/2$
$1,500$
er `tous_distincts` : $n$
i
p(
s $1,000$
n
osi
ara $500$
p
m
oc $0$
$0 10 20 30 40 50 60$
taille $n$ de la liste

**Figure 3** – Nombre d'opérations élémentaires dans le pire des cas. À $n = 50$, la version à double
boucle effectue $1225$ comparaisons contre $50$ opérations de dictionnaire.

**Commentaire du correcteur.** L'énoncé annonce « plusieurs erreurs » : n'en corriger qu'une,
typiquement l'inversion des booléens, laisse une fonction toujours fausse. Le test $j = i$ est le piège
central, et il est invisible si l'on se contente de relire le code sans le dérouler sur `L = [1, 2]`. Sur
la complexité, deux exigences du programme : il s'agit d'une estimation asymptotique dans le pire
des cas, donc il faut dire quel est ce pire cas (l'absence de doublon, sinon la sortie anticipée fausse le
compte), et il faut justifier le coût des opérations élémentaires en s'appuyant sur l'annexe 2, comme
l'énoncé le demande expressément. Écrire $O(n^{2})$ sans le calcul de $n(n-1)/2$ n'est qu'une affirmation;
et écrire que la somme vaut $n^{2}$ est une approximation qu'aucun calcul ne justifie.

**Q10**

**Stratégie.** Les trois conditions (a), (b), (c) sont trois tests d'unicité, donc trois appels à
`tous_distincts`. Il suffit de construire au préalable les deux listes auxiliaires des sommes et des
différences. L'opérateur `and` étant paresseux, la conjonction s'arrête au premier test faux.

**Rédaction.**

`0 def est_possible(L):`
```
1 """L : positions. True si (a), (b) et (c) sont verifiees."""
2 n = len(L)
3 montantes = []
4 descendantes = []
5 for i in range(n):
6 montantes.append(L[i] + i)
7 descendantes.append(L[i] - i)
8 return (tous_distincts(L) and tous_distincts(montantes)
9 and tous_distincts(descendantes))
```
Les lignes 5–7 construisent en un seul parcours la liste des $L[i]+i$ (condition (b)) et celle des $L[i]-i$
(condition (c)). La ligne 8 conjugue les trois tests d'unicité. Le coût total est en $O(n)$, somme de
quatre parcours linéaires. Tests de l'énoncé :
```
>>> est_possible([2, 4, 1, 7, 0, 6, 3, 5])
True
>>> est_possible([3, 4, 1, 7, 0, 6, 2, 5])
False
```
Sur le second exemple, les sommes valent $3,5,3,10,4,11,8,12$ : la valeur $3$ apparaît deux fois (indices
$0$ et $2$), les reines $(0,3)$ et $(2,1)$ sont sur une même diagonale montante. $\square$

**Commentaire du correcteur.** Trois pièges. Le premier est d'oublier l'indice dans les listes auxiliaires et de tester l'unicité de L[i] trois fois : le code renvoie alors True sur le second exemple de
l'énoncé, qui sert justement de test. Le deuxième est de croire que les différences `L[i] - i` doivent
êntarleespmosoitnitvaensteets deet dperescnednrdeaunnteesvsaylemuértaribqsuoelus.eL:ecetrsoeisraièimt ueneestfadueten,ecparas $\vert L$ re $[i$ m$] -$ arq $i\vert$ uceornqfounedlalefsondciatigoon-

doit accepter des listes de longueur quelconque : elle sera appliquée en I.7 à des configurations partielles, plus courtes que $n$. C'est précisément pour cela que la condition (d) est isolée dans la question
suivante.

**Q11**

**Stratégie.** La condition (d) porte sur la taille; il ne reste qu'à l'ajouter à `est_possible`. L'énoncé
dispense de vérifier que les valeurs sont dans $\{0,...,n - 1\}$.

**Rédaction.**

`0 def est_solution(L, n):`
```
1 """L : liste d'entiers de 0 a n-1 ; n : taille de la grille.
2 True si L est une solution du probleme des n reines."""
3 return len(L) == n and est_possible(L)
```
La conjonction est écrite dans cet ordre à dessein : le test de taille est en $O(1)$ et élimine immédiatement les listes de mauvaise longueur, l'évaluation paresseuse de and évitant alors l'appel plus coûteux
à `est_possible`. Vérification sur les configurations de la figure 4 : `est_solution([2, 0, 3, 1], 4)`

renvoie `True` et `est_solution([0, 2, 3, 1], 4)` renvoie `False`, conformément à la question Q1.
$\square$

**Commentaire du correcteur.** La question est courte mais structurante : elle sépare la validité
locale (aucune paire de reines ne se contrôle, ce que teste `est_possible` et qui a un sens même pour
une grille partiellement remplie) de la validité globale (les $n$ reines sont posées). Toute la sous-partie
I.7 repose sur cette distinction. L'erreur à éviter est de fusionner les deux fonctions en une seule qui
exigerait `len(L) == n` : le parcours en profondeur de Q22 ne pourrait plus élaguer les configurations
partielles.

**I.4 — Une première approche par recherche aléatoire**

**Q12**

**Stratégie.** L'annexe A du programme liste trois formes d'importation : `import module`,
`import module as alias` et `from module import f`. Les deux « méthodes » du DR sont les deux
façons usuelles d'atteindre `sample` : par qualification du module, ou par importation directe du
nom.
**Rédaction.** Méthode 1 — importation du module. La fonction est alors atteinte en la préfixant du
nom du module :

`import random`
`...`
`P = random.sample(L, len(L))`

Méthode 2 — importation directe de la fonction. Le nom `sample` est alors utilisable seul :

`from random import sample`
`...`
`P = sample(L, len(L))`

C'est cette seconde méthode que l'énoncé retient pour la suite : on écrira donc `sample(L, len(L))`
pour obtenir une permutation aléatoire de `L`. $\square$

**Commentaire du correcteur.** Le point à ne pas manquer est la cohérence entre l'importation et l'appel : avec import random, l'appel sample(L, 5) lève une NameError; avec
```
from random import sample`, l'appel `random.sample(L, 5)` en lève une aussi, le nom `random
```
n'ayant pas été importé. Une troisième forme, `import random as rd` puis `rd.sample(...)`, est
également au programme. Le programme précise qu'aucune connaissance sur un module particulier
n'est exigible : c'est bien pour cela que l'énoncé documente lui-même le rôle et la signature de
`sample`.

**Q13**

**Stratégie.** L'algorithme est dicté : construire `[0, 1, ..., n-1]`, tirer au plus $N$ permutations,
tester chacune avec `est_solution` (Q11), renvoyer la première qui convient, sinon la liste vide.

**Rédaction.**

`0 from random import sample`
`1`
```
2 def recherche_aleatoire(n, N):
3 """n, N : entiers non nuls. Renvoie une solution trouvee en au
4 plus N tirages, ou [] en cas d'echec."""
```

`5 L = []`
`6 for i in range(n):`
`7 L.append(i)`
`8 for essai in range(N):`
`9 P = sample(L, n)`
`10 if est_solution(P, n):`
`11 return P`
`12 return []`

La boucle des lignes 8–11 effectue au plus $N$ tours; elle s'interrompt par le `return` de la ligne 11
dès qu'une permutation valide est tirée. Si les $N$ tirages échouent, la ligne 12 renvoie `[]` comme
demandé. Chaque tour coûte $O(n)$ pour le tirage et $O(n)$ pour le test, soit un coût total en $O(nN)$
dans le pire des cas.
Chaque permutation tirée vérifie automatiquement les conditions (a) et (d) — c'est une permutation de $\{0,...,n - 1\}$ —; seules les conditions de diagonales (b) et (c) sont réellement mises à
l'épreuve. C'est ce qui rend la méthode viable : on tire au hasard parmi les $n!$ permutations et non
parmi les $n^{n}$ placements arbitraires. $\square$

**Commentaire du correcteur.** La liste `L` peut aussi s'écrire `[i for i in range(n)]` (compréhension au programme); la boucle explicite est tout aussi acceptable. Deux erreurs guettent. La première
est de tester `est_possible` au lieu de `est_solution` : ici la taille est correcte par construction, donc
le résultat serait le même, mais l'énoncé demande de tester si la liste est solution, et rien ne garantit
que le correcteur accepte le raccourci sans justification. La seconde est de renvoyer `None` ou `-1` en
cas d'échec : l'énoncé impose `[]`, et la partie I.7 imposera au contraire $-1$; il faut lire ce qui est
demandé, à chaque fois. Enfin, la méthode est un tirage avec remise : la même permutation peut
être tirée deux fois et $N$ tirages n'épuisent nullement les $n!$ possibilités. Elle ne prouve donc jamais
l'absence de solution, ce qui explique la sous-partie suivante.

**I.5 — Déterminer toutes les permutations de L = [0, 1, ..., n-1]**

**Q14**

**Stratégie.** L'énoncé décrit la construction en trois temps et interdit toute fonction d'insertion toute
faite : on construit donc une liste neuve par `append` successifs, en trois boucles ou blocs conformes
à cette description.

**Rédaction.**

`0 def insertion(x, L, i):`
```
1 """x : entier ; L : liste ; i : indice entre 0 et len(L).
2 Renvoie une liste egale a L avec x insere a la position i."""
3 M = []
4 for k in range(i):
5 M.append(L[k])
6 M.append(x)
7 for k in range(i, len(L)):
8 M.append(L[k])
9 return M
```
La boucle des lignes 4–5 recopie les termes d'indices $0$ à $i - 1$, la ligne 6 place `x` à la position $i$, la
boucle des lignes 7–8 recopie les termes d'indices $i$ à `len(L)`$-1$. La liste renvoyée a donc `len(L)` $+1$
éléments, et `M[i]` vaut `x`. La liste `L` n'est pas modifiée : la fonction est sans effet de bord. Tests de
l'énoncé :
```
>>> insertion(5, [2, 3, 6, 4], 1)
```

`[2, 5, 3, 6, 4]`
```
>>> insertion(5, [2, 3, 6, 4], 4)
[2, 3, 6, 4, 5]
```
$\square$

**Commentaire du correcteur.** Le cas $i =$ `len(L)` est le cas limite, et c'est le second exemple de
l'énoncé : la première boucle recopie tout, la seconde ne fait aucun tour, `x` est ajouté en queue.
Une écriture par `M = L[:i] + [x] + L[i:]` utilise les tranches et la concaténation, toutes deux au
programme, et ne fait appel à aucune fonction d'insertion : elle est licite, mais la version par boucles
est plus proche de la description imposée. En revanche `L.insert(i, x)` est exclu par l'énoncé —
et, de plus, modifierait `L` au lieu de renvoyer une liste nouvelle, ce qui casserait la construction de
Q16 où chaque permutation source doit être réutilisée plusieurs fois.

**Q15**

**Stratégie.** On déroule le code à la main, en respectant l'ordre des `append`. La boucle externe parcourt
les deux permutations de $\{0,1\}$, la boucle interne les $v + 1 = 3$ positions d'insertion possibles.

**Rédaction.** Premier passage de la boucle externe ( `l1 = [0, 1]`) : la boucle interne insère `v = 2`
aux positions $0$, $1$ puis $2$, d'où

$P = [[2,0,1], [0,2,1], [0,1,2]]$

Après exécution complète : le second passage ( `l1 = [1, 0]`) ajoute de même $[2,1,0]$, $[1,2,0]$ puis
$[1,0,2]$, d'où
$\frac{P = [[2,0,1], [0,2,1], [0,1,2], [2,1,0], [1,2,0], [1,0,2]]}{contient les deux permutations de \{0,1\}. Pour chacune, le}$

Ce que fait ce code. `L` code insère la valeur
$v = 2$ à chacune des $3$ positions possibles d'une liste de longueur $2$, et empile le résultat dans `P`. Il
produit ainsi $2 \times 3 = 6 = 3!$ listes, qui sont exactement les six permutations de $\{0,1,2\}$, chacune
obtenue une seule fois. **Ce code construit toutes les permutations de** $\{0,1,2\}$ **à partir de**
**toutes celles de** $\{0,1\}$**, par insertion de la nouvelle valeur à toutes les places.** $\square$

les deux permutations de $\{0,1\}$

[0, 1] [1, 0]

i=0 i=1 i=2 i=0 i=1 i=2

[2, 0, 1] [0, 2, 1] [0, 1, 2] [2, 1, 0] [1, 2, 0] [1, 0, 2]

les six permutations de $\{0,1,2\}$, dans l'ordre des **append**

**Figure 4** – Le code de la question Q15 : chaque permutation de $\{0,1\}$ engendre trois permutations
de $\{0,1,2\}$ par insertion de $v = 2$ à la position $i$.

**Commentaire du correcteur.** L'énoncé exige l'ordre exact des éléments de `P` : c'est l'ordre des
`append`, donc position d'insertion croissante à l'intérieur de chaque permutation source, et permutations sources dans l'ordre de L. Le piège est d'écrire la liste des six permutations dans l'ordre
lexicographique, qui n'est pas celui-là. Deuxième exigence, « expliquez exactement ce que fait ce
code » : répondre « il calcule les permutations » est insuffisant, il faut dire comment (insertion de
la nouvelle valeur à toutes les positions) et pourquoi le compte est bon ( $2\times3 = 6$). On peut ajouter
que le procédé ne crée aucun doublon, ce qui sera l'argument de correction de Q16.

**Q16**

**Stratégie.** On itère le mécanisme de Q15 : partant de l'unique permutation de $\{0\}$, on insère
successivement $1$, $2$, ..., $n - 1$ à toutes les positions possibles. Chaque étape transforme la liste des
permutations de $\{0,...,v - 1\}$ en celle des permutations de $\{0,...,v\}$.

**Rédaction.**

`0 def permutations(n):`
```
1 """n : entier >= 2. Renvoie toutes les permutations de 0..n-1."""
2 P = [[0]]
3 for v in range(1, n):
4 Q = []
5 for l1 in P:
6 for i in range(v+1):
7 Q.append(insertion(v, l1, i))
8 P = Q
9 return P
```
Correction. Montrons par récurrence sur $v$ l'invariant : à l'issue du tour de boucle d'indice $v$ (ligne 8),
P contient exactement, et une seule fois chacune, toutes les permutations de $\{0,...,v\}$.

Initialisation. Avant le premier tour, `P = [[0]]` contient l'unique permutation de $\{0\}$.

Hérédité. Supposons qu'avant le tour d'indice $v$, `P` contienne exactement les $v!$ permutations de
$\{0,...,v-1\}$, chacune une fois. Soit $\sigma$ une permutation de $\{0,...,v\}$, écrite comme liste de longueur
$v + 1$, et soit $i$ la position qu'y occupe la valeur $v$. En retirant cette valeur, on obtient une liste $\sigma^{\prime}$
de longueur $v$ contenant chaque élément de $\{0,...,v - 1\}$ une fois, c'est-à-dire une permutation de
$\{0,...,v - 1\}$; et $\sigma =$ `insertion` $(v,\sigma^{\prime},i)$. Comme $\sigma^{\prime}$ est dans `P` par hypothèse de récurrence et que
$0 \leq i \leq v$, la liste $\sigma$ est bien produite par les lignes 6–7 : toute permutation de $\{0,...,v\}$ est atteinte.
Réciproquement, le couple $(\sigma^{\prime},i)$ est déterminé par $\sigma$ — $i$ est l'unique position de la valeur $v$ dans
$\sigma$, et $\sigma^{\prime}$ s'en déduit — donc deux couples distincts $(\sigma_{1}^{\prime},i_{1}) /= (\sigma_{2}^{\prime},i_{2})$ donnent des listes distinctes :
aucune permutation n'est produite deux fois. Enfin toute liste produite est bien une permutation
de $\{0,...,v\}$, puisqu'elle contient les $v$ valeurs de $\sigma^{\prime}$ et la valeur $v$, chacune une fois. L'invariant est
rétabli.
Conclusion. Après le tour $v = n - 1$, `P` contient les $n!$ permutations de $\{0,...,n - 1\}$, chacune
une fois. La terminaison est acquise : les trois boucles portent sur des ensembles finis. Test :

`>>> permutations(3)`
```
[[2, 1, 0], [1, 2, 0], [1, 0, 2], [2, 0, 1], [0, 2, 1], [0, 1, 2]]
>>> len(permutations(4))
24
```
On retrouve bien les six permutations annoncées par l'énoncé, dans un ordre différent — ce que
l'énoncé autorise explicitement. $\square$

**Commentaire du correcteur.** Le point délicat est le rôle de la liste auxiliaire `Q` : modifier `P`
pendant qu'on la parcourt (par exemple en écrivant `P.append(...)` dans la boucle de la ligne 5)
produit une boucle qui se nourrit d'elle-même et un résultat faux. Il faut construire la nouvelle
génération à part, puis remplacer. Deuxième point, le cardinal : la fonction renvoie $n!$ listes, soit
$3628800$ pour $n = 10$ et $87178291200$ pour $n = 14$. C'est la raison pour laquelle l'énoncé annonce
que la méthode « fonctionne bien jusqu'à $n = 10$ » et bascule ensuite sur le parcours de graphe. Enfin
le programme demande que la correction d'une construction récurrente soit établie par un invariant :
l'argument de bijection entre les couples $(\sigma^{\prime},i)$ et les permutations de $\{0,...,v\}$ est ce qui garantit
à la fois l'exhaustivité et l'absence de doublons; s'en tenir au décompte $v! \times (v + 1) = (v + 1)!$ ne
prouve rien tant que l'injectivité n'est pas dite.

**Q17**

**Stratégie.** « En déduire » : on filtre la liste produite par `permutations` par le test `est_solution`
de Q11. Aucune autre construction n'est nécessaire.

**Rédaction.**

`0 def configurations(n):`
```
1 """n : entier >= 2. Renvoie les configurations solutions."""
2 C = []
3 for p in permutations(n):
4 if est_solution(p, n):
5 C.append(p)
6 return C
```
La fonction est correcte : d'après Q16, la boucle de la ligne 3 parcourt exactement une fois chaque
permutation de $\{0,...,n - 1\}$; le test de la ligne 4 en retient exactement celles qui vérifient (a),
(b), (c) et (d). Or toute solution du problème est une permutation — la condition (a) dit que les $n$
colonnes sont distinctes et (d) que la liste est de longueur $n$ — donc aucune solution n'échappe au
parcours.

`>>> len(configurations(5))`
`10`
`>>> len(configurations(8))`
`92`

On retrouve les deux valeurs annoncées par l'énoncé, ce qui valide en même temps Q8, Q10, Q11,
Q14 et Q16. $\square$

**Commentaire du correcteur.** Le mot « en déduire » invite à réutiliser les deux briques déjà
écrites : reprogrammer une énumération est une perte de temps et une source d'erreurs. On peut aussi
écrire la fonction en compréhension, `[p for p in permutations(n) if est_solution(p, n)]`, ce
qui est au programme. L'argument à ne pas omettre est celui du dernier paragraphe : le filtrage ne
perd aucune solution parce que toute solution est une permutation. Sans lui, la fonction pourrait
n'être qu'une énumération partielle. Sur la complexité, le coût est en $O(n\cdot n!)$ : $n!$ candidats testés en
$O(n)$ chacun, sans compter la mémoire occupée par les $n!$ listes — c'est cette occupation mémoire,
plus encore que le temps, qui bloque au-delà de $n = 10$.

I.6 — Classer les configurations similaires

**Q18**

**Stratégie.** On lit les deux grilles transformées de la figure 6, ligne par ligne, puis on cherche la
formule qui relie `L1` à `L` et on la vérifie sur l'exemple.
**Rédaction.** La configuration initiale est $L = [2,4,1,3,0]$.
Symétrie horizontale. Sur la deuxième grille de la figure 6, les reines occupent les cases $(0,0)$,
$(1,3)$, $(2,1)$, $(3,4)$ et $(4,2)$, d'où
$L1 = [0, 3, 1, 4, 2]$

Rotation d'un quart de tour vers la droite. Sur la quatrième grille, les reines occupent $(0,0)$, $(1,2)$,
$(2,4)$, $(3,1)$ et $(4,3)$, d'où
$L2 = [0, 2, 4, 1, 3]$

Formule générale pour la symétrie horizontale. L'axe de symétrie est horizontal : la transformation
échange la ligne $i$ et la ligne $n - 1 - i$ sans changer les colonnes. La reine qui était en $(i,L[i])$ se

retrouve donc en $(n - 1 - i, L[i])$, autrement dit

$L1[i] = L[n - 1 - i]$ pour tout $i \in \{0,...,n - 1\}$

**La liste** `L1` **est la liste** `L` **lue à l'envers.** Vérification sur l'exemple : $L = [2,4,1,3,0]$ lue à l'envers
donne $[0,3,1,4,2] = L1$. $\square$

D D D
D D D
D D D
D D D
D D D
$L = [2,4,1,3,0] L1 = [0,3,1,4,2] L2 = [0,2,4,1,3]$

**Figure 5** – À gauche la configuration initiale; au centre son symétrique par rapport à l'axe horizontal
en pointillés (les lignes $i$ et $4 - i$ sont échangées, les colonnes inchangées); à droite son image par la
rotation d'un quart de tour vers la droite.

**Commentaire du correcteur.** Le vrai piège est le sens de l'expression « symétrie horizontale
» : elle désigne ici la symétrie d'axe horizontal, qui retourne la grille de haut en bas, et non un
retournement gauche-droite. La formule est donc $L1[i] = L[n - 1 - i]$ et non $L1[i] = n - 1 - L[i]$,
qui décrirait la symétrie d'axe vertical. Deux éléments de l'énoncé tranchent : la figure 6, où la
première ligne du symétrique porte la reine de la dernière ligne de l'original, et l'exemple de la
question Q19, où `symetrie([1, 0, 2])` vaut `[2, 0, 1]` — c'est bien la liste renversée, alors que la
symétrie verticale donnerait $[1,2,0]$. Il faut vérifier sur ces deux témoins avant de généraliser. Pour
la rotation, l'énoncé donne lui-même la règle en Q20; en Q18, il suffit de lire la figure, mais on gagne
à contrôler la cohérence des deux.

**Q19**

**Stratégie.** La formule $L1[i] = L[n - 1 - i]$ se programme par une boucle d' `append` en parcourant `L`
de la fin vers le début — sans utiliser `reverse`, `reversed` ni la tranche `L[::-1]`, tous trois interdits.

**Rédaction.**

`0 def symetrie(L):`
```
1 """L : configuration. Image de L par la symetrie d'axe horizontal."""
2 n = len(L)
3 M = []
4 for i in range(n):
5 M.append(L[n-1-i])
6 return M
```
Pour $i$ variant de $0$ à $n-1$, l'indice $n-1-i$ décrit $n-1,n-2,...,0$ : la ligne 5 empile les éléments
de `L` de la fin vers le début, et l'on a bien `M[i]` $=$ `L[n-1-i]`. Tous les indices utilisés sont positifs et
valides. Le coût est en $O(n)$ et la liste `L` n'est pas modifiée. Test de l'énoncé :

`>>> symetrie([1, 0, 2])`
`[2, 0, 1]`

$\square$

**Commentaire du correcteur.** L'interdiction porte sur les outils tout faits, pas sur l'idée : la boucle
explicite est attendue. Deux fautes classiques d'indice : écrire `L[n-i]` (indice hors bornes au premier
tour) ou `L[-i-1]` (indice négatif, que l'annexe A du programme ne mentionne pas — elle ne garantit
que l'« accès par indice positif valide »). Il est également possible de parcourir directement les indices
décroissants, mais `range` avec un pas négatif n'est pas listé par l'annexe : la forme retenue ci-dessus
n'utilise que `range(n)`, `len` et `append`, tous explicitement au programme.

**Q20**

**Stratégie.** L'énoncé donne la règle : la reine de la case $(i,L[i])$ va en $(L[i], n-1-i)$. Autrement dit,
la ligne d'arrivée est $L[i]$ et la colonne d'arrivée est $n-1-i$ : la liste image `M` vérifie `M[L[i]]` $= n-1-i$.
On ne peut donc pas construire `M` par `append` successifs (les lignes ne sont pas produites dans l'ordre) :
on l'initialise à la bonne taille, puis on écrit chaque case à sa place.

**Rédaction.**

`0 def rotation(L):`
```
1 """L : configuration (permutation de 0..n-1). Renvoie son image par la
2 rotation d'un quart de tour vers la droite."""
3 n = len(L)
4 M = ligne(n)
5 for i in range(n):
6 M[L[i]] = n-1-i
7 return M
```
La fonction est bien définie : `L` étant une configuration, ses éléments sont deux à deux distincts
(condition (a)) et parcourent $\{0,...,n - 1\}$, donc chaque case de `M` est écrite exactement une fois
par la ligne 6 — aucune n'est oubliée et aucune n'est écrasée. Le coût est en $O(n)$. Test de l'énoncé :
```
>>> rotation([2, 5, 3, 1, 7, 4, 6, 0])
[0, 4, 7, 5, 2, 6, 1, 3]
```
Détail du premier terme : la reine de la ligne $7$ est en colonne $L[7] = 0$; elle arrive en ligne $0$, colonne
$8-1-7 = 0$, d'où `M[0]` $= 0$. Et pour le deuxième : la reine de la ligne $3$ est en colonne $1$, elle arrive
en ligne $1$, colonne $8 - 1 - 3 = 4$, d'où `M[1]` $= 4$. $\square$

**Commentaire du correcteur.** C'est la question la plus technique de la sous-partie, et la source
d'erreurs est l'inversion des rôles : écrire `M[i] = n-1-L[i]` revient à appliquer la rotation dans l'autre
sens (un quart de tour vers la gauche). L'exemple fourni par l'énoncé permet de trancher en trois
secondes, et il faut le faire : sur $[2,5,3,1,7,4,6,0]$, la formule fausse donnerait $M[0] = 5$ alors que la
réponse attendue commence par $0$. Second point, l'hypothèse : la construction n'a de sens que si `L`
est une permutation. Si deux reines partageaient une colonne, deux affectations viseraient la même
case de `M` et une ligne resterait à $0$ — la fonction renverrait silencieusement n'importe quoi. Il est
légitime de le signaler, la fonction étant appliquée à des configurations valides. On peut noter enfin
que la rotation conserve la validité d'une configuration (les diagonales montantes et descendantes
s'échangent), ce qui justifie que l'ensemble des solutions soit stable par ces transformations — c'est
le fondement de la question suivante.

**Q21**

**Stratégie.** Trois demandes distinctes : ce que fait la ligne 1, le type et la structure exacte de la valeur
renvoyée, et le fonctionnement de l'algorithme. On répond aux trois séparément, en s'appuyant sur
le fait que la similarité est une relation d'équivalence.

**Rédaction.** Ligne 1. L'appel `C = configurations(n)` construit, grâce à la fonction de la question Q17, la liste de toutes les configurations solutions du problème des $n$ reines pour une grille
$n \times n$ : c'est la matière première que la fonction va classer.

Type et structure de la valeur renvoyée. `partition(n)` renvoie une **liste de listes de listes**
**d'entiers**. Précisément : `P` est une liste dont chaque élément `elt` est une classe ; une classe est
une liste non vide de configurations, deux à deux similaires; une configuration est une liste de $n$
entiers de $\{0,...,n-1\}$. Le premier élément `elt[0]` de chaque classe en est le représentant : c'est la
première configuration rencontrée de cette classe, et c'est à elle seule que les configurations suivantes
sont comparées. Les classes sont deux à deux disjointes et leur réunion est `C` : la valeur renvoyée est
bien une partition de l'ensemble des solutions.
Fonctionnement. La fonction parcourt les configurations une à une (ligne 3). Pour chacune, elle
balaie les classes déjà constituées (ligne 5) et teste la similarité avec le représentant de chaque classe
(ligne 6). Si une classe convient, la configuration y est ajoutée (ligne 7) et le drapeau `test` passe
à `True` (ligne 8). Si aucune classe ne convient, `test` est resté `False` et la configuration fonde une
nouvelle classe, dont elle devient le représentant (ligne 10). Le résultat est la liste des classes ainsi
obtenues (ligne 11).
Deux remarques de correction. D'une part, la boucle de la ligne 5 ne s'interrompt pas après une
insertion réussie; ce n'est pourtant pas un défaut de correction, car la similarité est une relation
d'équivalence : si `c` était similaire aux représentants de deux classes distinctes, ces deux représentants
seraient similaires entre eux par transitivité, ce qui est impossible puisque le second a précisément
fondé une nouvelle classe faute d'être similaire au premier. La configuration `c` est donc ajoutée à au
plus une classe. D'autre part, on peut noter que la comparaison au seul représentant suffit, toujours
par transitivité : `c` est similaire à un élément de la classe si et seulement si elle l'est au représentant.
Illustration. Pour $n = 5$, les $10$ configurations se répartissent en $2$ classes, l'une de $8$ configurations, l'autre de $2$; pour $n = 6$, les $4$ configurations forment une unique classe. Les classes de petit
cardinal correspondent aux configurations qui sont elles-mêmes invariantes par certaines des huit
transformations. $\square$

**Commentaire du correcteur.** La question porte sur trois points; il faut les traiter tous les trois, et
notamment décrire la structure « complètement », comme le demande l'énoncé : dire « une liste » ne
suffit pas, il faut descendre les trois niveaux d'imbrication et dire le rôle particulier du premier élément
de chaque classe. Le piège de lecture est la ligne 9 : `if test == False` se déclenche après le parcours
complet des classes, non à l'intérieur; comprendre l'inverse ferait créer une classe neuve à chaque
échec de comparaison. On peut signaler, sans que cela soit une faute de l'énoncé, que `if not test`
edsatnls'élceriptiurreedidesiocmaas,tieqtuechdaequlaelaigpnpee9l .àE `s` n `i` fi `m` n `i`, `l` s `a` u `i` r `r` l `e` e `s` coeffûetc:tlueenloumi-mbrêemdeejcuosmqup'aàrahiusoitnstreasntsefonrm $O$ a $(\vert$ t $C$ io $\vert n^{2}$ s$)$

— le classement est donc nettement plus coûteux que la production des configurations, ce qui est
cohérent avec le fait que la sous-partie se limite à de petites valeurs de $n$.

**I.7 — Des graphes pour aller plus vite et plus loin**

**Q22**

**Stratégie.** Le graphe est implicite : un sommet est une configuration partielle, c'est-à-dire une liste
de $k \leq n$ positions (les reines des lignes $0$ à $k - 1$), et les successeurs d'un sommet de niveau $k$ sont
les $n$ listes obtenues en plaçant la reine de la ligne $k$ dans chacune des $n$ colonnes. Le parcours en
profondeur récursif descend tant que la configuration partielle reste valide au sens de `est_possible`
(Q10), et remonte dès qu'elle ne l'est plus. Le drapeau de succès est transmis par la valeur de retour :
une liste si l'on a trouvé, $-1$ sinon.

**Rédaction.**

`0 def explore(L, n):`

```
1 """L : configuration partielle valide ; n : taille de la grille.
2 Renvoie une solution prolongeant L, ou -1 s'il n'en existe pas."""
3 if len(L) == n:
4 return L
5 for c in range(n):
6 M = L + [c]
7 if est_possible(M):
8 R = explore(M, n)
9 if R != -1:
10 return R
11 return -1
12
13 def resout_graphe(n):
14 """n : entier >= 4. Renvoie une configuration gagnante, ou -1."""
15 return explore([], n)
```
Lecture ligne à ligne. La ligne 3 est le cas de base : si $n$ reines sont posées et que `L` a survécu aux
tests de validité, c'est une solution, on la renvoie (ligne 4). Sinon, la ligne 5 énumère les $n$ colonnes
possibles pour la reine de la ligne `len(L)`; la ligne 6 construit le sommet fils sans modifier `L`; la
ligne 7 élague : si la nouvelle reine est en prise avec l'une des précédentes, le sous-arbre n'est même
pas visité. Sinon l'appel récursif de la ligne 8 explore ce fils; s'il rapporte une solution, on la fait
remonter immédiatement (lignes 9–10), ce qui interrompt le parcours comme l'exige l'énoncé. Si les
$n$ colonnes ont été essayées sans succès, la ligne 11 signale l'échec par $-1$, ce qui fait revenir en
arrière l'appelant : c'est le retour sur trace.
Terminaison. La quantité $n -$ `len(L)` est un entier naturel qui décroît strictement d'une unité
à chaque appel récursif (ligne 8, où l'argument est de longueur `len(L)` $+ 1$); elle ne peut décroître
indéfiniment, et l'appel s'arrête au plus tard quand elle vaut $0$ (ligne 3). Chaque appel ne comporte
par ailleurs qu'une boucle finie : la fonction termine.
Correction. Montrons par récurrence descendante sur $n -$ `len(L)` que, pour toute configuration
partielle valide `L`, `explore(L, n)` renvoie une solution prolongeant `L` s'il en existe une, et $-1$ sinon.
Si `len(L)` $= n$, alors `L` est elle-même l'unique prolongement d'elle-même et elle est valide : la ligne 4
répond correctement. Sinon, toute solution prolongeant `L` commence nécessairement par `L` suivie
d'une colonne $c \in \{0,...,n - 1\}$ pour la ligne `len(L)`, et son préfixe `L` $+ [c]$ est valide — une sousfamille de reines deux à deux non en prise est encore deux à deux non en prise. Ce préfixe passe
donc le test de la ligne 7, et l'hypothèse de récurrence appliquée à l'appel de la ligne 8 fournit la
solution. Réciproquement, toute liste renvoyée est de longueur $n$ et a passé le test `est_possible` à
chaque étape, donc vérifie (a), (b), (c) et (d) : c'est bien une solution.
Vérification. `resout_graphe(4)` renvoie `[1, 3, 0, 2]` et `resout_graphe(8)` renvoie
`[0, 4, 7, 5, 2, 6, 1, 3]`; ces deux listes passent `est_solution`. $\square$

**niveau 0** $\varnothing$

**niveau 1 0 1**

**niveau 2 0 1 2 3 0 1 2 3**

**niveau 3 0 1 2 3 0 1 2 3 0**

**niveau 4 0 1 2 3 0 1 2**

**solution** $[1,3,0,2]$

**Figure 6** – Sommets effectivement visités par `resout_graphe(4)`. Chaque nœud porte la colonne
ajoutée; les nœuds en pointillés sont rejetés par `est_possible` et leur sous-arbre n'est jamais
construit. L'exploration s'arrête au nœud grisé. Sur les $4^{4} = 256$ placements possibles et les $4! = 24$
permutations, seuls $27$ sommets sont créés, et les branches partant des colonnes $2$ et $3$ du niveau 1
ne sont jamais ouvertes.

**Commentaire du correcteur.** Trois exigences de l'énoncé structurent la réponse, et chacune
correspond à une ligne précise : arrêter le parcours dès qu'une solution est trouvée (le `return`
de la ligne 10, sans lequel la fonction continuerait à explorer), revenir en arrière sur une grille
invalide (l'absence de récursion quand le test de la ligne 7 échoue), renvoyer $-1$ après un parcours
complet infructueux (ligne 11). Les pièges tiennent à la gestion des deux types de retour : oublier
le test `R != -1` et renvoyer directement `R` ferait remonter le premier échec comme s'il s'agissait
d'un résultat, et abandonnerait la recherche à la première impasse. Piège suivant, la copie : écrire
`L.append(c)` au lieu de `M = L + [c]` modifie la liste partagée par tous les appels de la pile; il
faudrait alors dépiler avec `L.pop()` après l'appel récursif — c'est correct aussi, à condition de ne
pas oublier ce dépilement, y compris sur le chemin d'échec. Enfin il faut appliquer `est_possible`
et non `est_solution` à la configuration partielle : la seconde exigerait `len(M)` $= n$ et rejetterait
tous les sommets intermédiaires, ce qui rendrait l'élagage inopérant. C'est précisément cet élagage
qui explique la performance annoncée par l'énoncé ( $n = 26$ en moins d'une minute) : le nombre de
sommets visités est sans commune mesure avec les $n!$ permutations énumérées en I.5.

**Q23**

**Stratégie.** On garde le squelette de `explore` mais on change ce qui remonte : au lieu d'une solution
ou de $-1$, chaque appel renvoie le nombre de solutions contenues dans le sous-arbre qu'il explore.
Une feuille valide vaut $1$, un sommet interne vaut la somme des valeurs de ses fils non élagués, et
l'on ne s'arrête plus.

**Rédaction.**

`0 def explore2(L, n):`
```
1 """L : configuration partielle valide ; n : taille de la grille.
2 Renvoie le nombre de solutions prolongeant L."""
3 if len(L) == n:
4 return 1
5 total = 0
6 for c in range(n):
7 M = L + [c]
8 if est_possible(M):
9 total = total + explore2(M, n)
10 return total
```

`11`
`12 def compte(n):`
```
13 """n : entier >= 4. Nombre de solutions du probleme."""
14 return explore2([], n)
```
Correction. Par récurrence descendante sur $n -$ `len(L)` : si `len(L)` $= n$, l'unique prolongement de
`L` est `L` elle-même, qui est une solution puisqu'elle est valide et de longueur $n$; la ligne 4 renvoie
bien $1$. Sinon, l'ensemble des solutions prolongeant `L` est la réunion disjointe, sur $c \in \{0,...,n - 1\}$,
des ensembles de solutions prolongeant `L` $+ [c]$ — disjointe car deux valeurs distinctes de $c$ donnent
des reines différentes sur la ligne `len(L)`. Les valeurs de $c$ qui échouent au test de la ligne 8 ne
contribuent pour rien, puisqu'aucune solution ne peut prolonger une configuration déjà invalide. La
ligne 9 somme donc exactement les cardinaux des parties d'une partition : le total est le cardinal
cherché. La terminaison s'établit comme en Q22, avec le même variant $n -$ `len(L)`.

Vérification.
```
>>> compte(4), compte(5), compte(6), compte(8)
(2, 10, 4, 92)
```
On retrouve les valeurs $10$ pour $n = 5$ et $92$ pour $n = 8$ annoncées par l'énoncé après la question Q17,
obtenues cette fois sans énumérer les $n!$ permutations.

`compte(8)` $= 92$

$\square$

**C** c $1$ o **o** emt **m** pnt **m** oen **e** » **n** lae **t** s **a** lti **i** s **r** ut **e** en; **d** elx **u**'aecr **c** cc **o** uic **r** me **r** u **e** dl **c** ea **t** tm **e** e **u** uér **r** t**.** h `t` o `o` Ld `t` ae `al` t:rtarrenomsifspomrlamocaedtilifieocnraet«tioonupsra,racpnoatusicrusipnqéeu;dilees'p `r` a `e` lrur `t` sê `u`.t `r` eL `n` e»ficn $\rightarrow$ aasld«reenpbdaarslc'eoaucrecrnusvmqouuie-i

lateur au lieu de $-1$. Les fautes usuelles sont l'oubli de l'accumulation (écrire `explore2(M, n)` sans
l'ajouter à `total`), la conservation du `return` anticipé — qui ferait compter une seule solution —
et l'initialisation de `total` à l'intérieur de la boucle, qui écraserait le décompte à chaque tour. Un
contrôle s'impose et il est gratuit : l'énoncé fournit deux valeurs de référence, $10$ pour $n = 5$ et $92$
pour $n = 8$. Une réponse qui les retrouve est presque certainement juste; une réponse qui ne les
retrouve pas doit être reprise. Enfin, il faut noter que le coût explose avec $n$ : ici, contrairement
à Q22, l'arbre est parcouru entièrement (aux élagages près), et l'on ne peut plus espérer atteindre
$n = 26$.

## Partie II — Base de données d'un serveur de jeu en ligne

`Factures`
$\frac{id_facture}{id_client,} i_{d_jeu}$

`date_achat`
$i_{d_client}$ `montant`
`Clients` $i^{d_jeu}$ `Jeux`
$\frac{id_client}{nom, pren}_{om} \frac{id_jeu}{nom_je}_{u}$

`email description`
`date_inscription prix`
`anniversaire` $i_{d_client}$ **id\_jeu**
`Records`
$\frac{id_record}{id_client}_{,} i_{d_jeu}$

`score`
`date_record`

**Figure 7** – Schéma de la base (annexe 1) : clés primaires soulignées, flèches des clés étrangères vers
la table référencée. Les tables `Factures` et `Records` portent chacune deux clés étrangères; ce sont
elles qui joignent clients et jeux.

**Q24**

**Stratégie.** Une seule table est concernée, `Clients` : une projection sur trois attributs et une sélection
sur l'attribut `anniversaire`. Le format imposé par l'énoncé est `'JJ-MM'`, donc le 3 juillet s'écrit
`'03-07'` — c'est d'ailleurs la valeur portée par les clients 1 et 3 de l'annexe 1.

**Rédaction.**

`SELECT nom, prenom, email`
`FROM Clients`
`WHERE anniversaire = '03-07';`

$\square$

**Commentaire du correcteur.** Le piège est le format de la date. L'attribut `anniversaire` est une
chaîne `'JJ-MM'` (deux champs), à ne pas confondre avec `date_inscription` ou `date_achat` qui sont
au format `'JJ-MM-AAAA'` (trois champs) : écrire `'03-07-2026'` ne sélectionne rien, et `'07-03'` sélectionne les clients nés le 7 mars. Le programme précise qu'aucune notion relative à la représentation
des dates n'est exigible : il ne faut donc surtout pas invoquer une fonction d'extraction de mois,
mais comparer la chaîne telle que l'énoncé la décrit. Enfin, on ne projette que les trois colonnes
demandées : un `SELECT *` ne répond pas à la question.

**Q25**

**Stratégie.** Le nom et le prénom sont dans `Clients`, les dates d'achat dans `Factures` : il faut une
jointure interne sur l'égalité des `id_client`, c'est-à-dire sur la clé étrangère. La sélection porte sur
l'email, qui identifie le client.

**Rédaction.**
```
SELECT Clients.nom, Clients.prenom, Factures.date_achat
FROM Clients JOIN Factures ON Clients.id_client = Factures.id_client
WHERE Clients.email = 'myriam.sarr@ccinp.edu';
```
La requête renvoie une ligne par achat du client considéré. $\square$

**Commentaire du correcteur.** La condition de jointure porte sur les identifiants, jamais sur les
noms : deux clients peuvent être homonymes, alors que `id_client` est la clé primaire. Il faut préfixer
les attributs ambigus — `id_client` existe dans les deux tables — sous peine d'une requête rejetée.
La condition de sélection sur l'email va dans le `WHERE` et non dans le `ON` : le programme limite les
jointures aux équi-jointures, où $\phi$ est une conjonction d'égalités entre attributs des tables jointes.
Enfin, si le client a acheté deux fois le même jour, la même date apparaîtra deux fois; ajouter
`DISTINCT` supprimerait ce doublon, mais l'énoncé demande « les dates des achats effectués », donc
un récapitulatif : conserver une ligne par achat est le choix le plus fidèle.

**Q26**

**Stratégie.** « Le montant total dépensé pour chaque client » est une agrégation : jointure `Clients`–
`Factures`, regroupement par client, puis somme des montants. Le regroupement se fait sur la clé
primaire, seul attribut qui distingue à coup sûr deux clients.

**Rédaction.**
```
SELECT Clients.nom, Clients.email, SUM(Factures.montant) AS total_depense
FROM Clients JOIN Factures ON Clients.id_client = Factures.id_client
GROUP BY Clients.id_client, Clients.nom, Clients.email
ORDER BY total_depense DESC;
```
Le `GROUP BY` rassemble toutes les factures d'un même client en une seule ligne de résultat; `SUM`
en additionne les montants; le renommage `AS total_depense` rend la colonne lisible et permet de
l'utiliser dans le `ORDER BY`, qui classe les meilleurs clients en tête — ce que demande l'esprit de la
question. $\square$

**Commentaire du correcteur.** Trois points. D'abord, le regroupement doit porter sur l'identifiant :
grouper par `nom` seul fusionnerait deux homonymes en un seul « client ». Ensuite, tout attribut projeté
qui n'est pas agrégé doit figurer dans le `GROUP BY` — c'est ce qu'impose la norme SQL99 à laquelle le
programme renvoie explicitement; d'où la présence de `nom` et `email` à côté de `id_client`. Enfin, une
limite qu'il vaut mieux signaler que subir : la jointure interne n'exhibe que les clients ayant au moins
une facture. Un client inscrit et sans achat n'apparaît pas dans le résultat, alors que la question
dit « pour chaque client du site ». La faire apparaître avec un total nul demanderait une jointure
externe, qui n'est pas au programme de la filière (seules les jointures internes le sont, et `NULL` en est
explicitement exclu) : la requête ci-dessus est donc la meilleure réponse dans le périmètre autorisé,
et il est légitime de le préciser en une ligne sur la copie.

**Q27**

**Stratégie.** Même schéma d'agrégation, sur l'autre paire de tables : le nom du jeu est dans `Jeux`, les
scores dans `Records`. On regroupe par jeu et on prend le maximum des scores.

**Rédaction.**
```
SELECT Jeux.nom_jeu, MAX(Records.score) AS meilleur_score
FROM Jeux JOIN Records ON Jeux.id_jeu = Records.id_jeu
GROUP BY Jeux.id_jeu, Jeux.nom_jeu;
```
Chaque groupe rassemble tous les records enregistrés pour un même jeu; `MAX` en extrait le meilleur
score. Le résultat comporte une ligne par jeu ayant au moins un record. $\square$

**Commentaire du correcteur.** L'énoncé demande le meilleur score pour chaque jeu : c'est un `MAX`
avec `GROUP BY`, et non un `ORDER BY score DESC LIMIT 1` qui ne donnerait que le record absolu,
tous jeux confondus. Piège plus subtil : si l'on voulait aussi afficher qui détient ce record, il ne

suffirait pas d'ajouter `Records.id_client` à la projection — cet attribut n'est ni agrégé ni un
critère de regroupement, et sa valeur n'aurait aucune raison de correspondre à la ligne du maximum.
La question ne le demande pas; il faut donc s'en tenir au nom du jeu et au score, conformément à
l'énoncé. Le regroupement inclut `id_jeu` pour ne pas fusionner deux jeux qui porteraient le même
nom.

FIN
