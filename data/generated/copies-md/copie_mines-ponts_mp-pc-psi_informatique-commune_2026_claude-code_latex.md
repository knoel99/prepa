# Copie — Épreuve d'informatique commune

Concours commun Mines-Ponts, session 2026 — filières MP, PC et PSI
Jeu Quixo à deux joueurs

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul sujet et du programme officiel d'informatique commune des filières MP, PC, PSI et PT (millésime 2021) : c'est une copie IA, pas un
corrigé du jury. Les blocs « Commentaire du correcteur » ne rapportent donc aucune statistique ni
aucune remarque de jury : ils signalent les pièges intrinsèques de chaque question.

**Thème et fil directeur.** Le sujet programme le jeu Quixo, un morpion $5\times5$ à cubes glissants : on
ne pose pas de pion, on retire un cube du bord et on le réinsère à une extrémité de sa ligne ou de sa
colonne, ce qui décale tous les autres. La partie 2 construit, brique par brique, le tour de jeu humain :
validité du cube choisi (Q1–Q6), validité de la case de réinsertion (Q7), glissement effectif du plateau
(Q8–Q9), détection des alignements (Q10–Q11). La partie 3 fait jouer l'ordinateur : dénombrement
des mouvements (Q12), stratégie minimax sur l'arbre de jeu (Q13–Q14), heuristique d'évaluation
(Q15–Q17), puis élagage alphabeta (Q18–Q19). La partie 4 interroge en SQL une base des parties
jouées (Q20–Q21).
Le fil directeur est celui de toute IA de jeu à deux joueurs : l'arbre complet est hors d'atteinte,
on le tronque à quelques niveaux, on remplace les feuilles manquantes par une heuristique, et on
économise les branches inutiles par un élagage. Les questions 12 et 14 sont exactement le chiffrage
qui justifie ce renoncement.

**Note de lecture (le cahier réponses n'est pas reproduit).** L'énoncé public compte 8 pages
de texte; il renvoie pour trois questions au cahier réponses, qui n'y figure pas : le code incomplet
de la procédure de glissement (Q8–Q9), l'arbre de jeu à 16 feuilles (Q13, repris en Q18) et le code
de `deplacements_possibles` (Q15). Ces trois documents (qui concernent les questions 8, 9, 13, 15
et 18) sont reconstruits ici de façon explicitement annoncée, sous la seule forme compatible avec les
règles du jeu et avec les appels de la question 19; la méthode, elle, est celle qu'il faut appliquer sur
le cahier. Aucune autre question n'est concernée : les figures 1, 2, 3 et 4 de l'énoncé, elles, sont bien
dans les huit pages publiques et sont reproduites fidèlement ci-après.

**Conventions de programmation.** Deux contraintes encadrent tout le code de cette copie.
— L'énoncé interdit « les fonctions internes à Python de complexité linéaire sur les listes, dictionnaires et chaînes de caractères, excepté le tranchage ou extraction ». On n'emploie donc ni sum,
ni `max` d'une liste, ni `in` sur une liste, ni `count`, ni `index` : tous les parcours sont écrits à la main.
Le `max(v,x)` de deux nombres, utilisé par l'énoncé lui-même, reste évidemment permis.
— L'annexe A du programme ne liste, pour l'itération, que `range(a, b)` : on écrit systématiquement
`range(0, 5)`. L'énoncé autorise par ailleurs la constante `5` à la place de `len(plateau)`.
On note $J_{1}$ le joueur 1 (marque X, valeur `1`) et $J_{2}$ le joueur 2 (marque O, valeur `2`); `0` code une face
neutre.

## Préliminaire : les cases de réinsertion

Les questions 4, 7, 12 et 15 reposent toutes sur le même petit lemme, qu'on établit une fois pour
toutes à partir de la règle énoncée en partie 1 et de la figure 1(b).

**Lemme.** Soit un cube choisi en case $(i,j)$, située sur le bord. Les cases où il peut être replacé sont
exactement les extrémités de sa ligne, $(i,0)$ et $(i,4)$, et les extrémités de sa colonne, $(0,j)$ et $(4,j)$,
la case $(i,j)$ elle-même étant exclue. Leur nombre vaut $2$ si $(i,j)$ est un coin et $3$ sinon.

**Preuve.** Réinsérer le cube doit « pousser les autres cubes jusqu'à boucher la case libérée » : la
poussée se propage en ligne droite depuis la case d'insertion jusqu'à la case libérée, donc la case
d'insertion est sur la ligne $i$ ou sur la colonne $j$, et c'est une extrémité de celle-ci (sinon les cubes
situés au-delà ne bougeraient pas et la case d'insertion ne serait pas libre). Réciproquement, chacune
de ces quatre cases convient. La règle « il est interdit de remettre le cube à sa place d'origine » retire
$(i,j)$ de cette liste. Une case de bord vérifie $i \in \{0,4\}$ ou $j \in \{0,4\}$; si les deux (c'est un coin), $(i,j)$
est à la fois extrémité de sa ligne et de sa colonne et il reste $4-2 = 2$ cases; sinon exactement l'une
des deux, et il reste $4 - 1 = 3$ cases. $\square$

0 1 2 3 4 0 1 2 3 4
0 0 C
1 1
2 2
3 3
4 4 A X B

(a) les 16 cases de bord (b) les 3 réinsertions du cube $(4,2)$

**Figure 1** – Reproduction commentée de la figure 1 de l'énoncé. À gauche, les 16 cases de bord
(blanches, comme dans l'énoncé), seules cases où un cube peut être prélevé; les neuf cases intérieures
(grisées) sont hors d'atteinte. À droite, un cube prélevé en $(4,2)$ se replace en $(4,0)$ (A), $(4,4)$ (B)
ou $(0,2)$ (C); sa propre case lui est interdite.
## 2. Jeu à deux joueurs humains

**Question 1**

**Rédaction.** Le plateau est une liste de $5$ listes de $5$ entiers, toutes distinctes en mémoire.

`def initialisation():`
`jeu = []`
`for i in range(0, 5):`
`ligne = []`
`for j in range(0, 5):`
`ligne.append(0)`
`jeu.append(ligne)`
`return jeu`

La création par compréhension `[[0] * 5 for i in range(0, 5)]` est également correcte : la création par [e]  n et la création par compréhension figurent toutes deux à l'annexe A du programme.
$\square$

**Commentaire du correcteur.** Le piège est `[[0] * 5] * 5` : la répétition d'une liste ne recopie
pas son contenu, elle duplique cinq fois la même référence. Les cinq lignes sont alors un seul et même

objet, et **jeu[0][0] = 1** écrit un X dans toute la colonne 0. Ce n'est pas une subtilité d'expert : le
programme signale explicitement le « caractère superficiel » de la copie de listes. La version à double
boucle ci-dessus met ce risque hors de portée.

**Question 2**

**Stratégie.** Chaque case porte un état parmi trois, indépendamment des autres : le dénombrement
est un produit cartésien. Le nombre de bits est ensuite le logarithme en base 2 du nombre de valeurs
à distinguer, arrondi par excès.
**Rédaction.** Une configuration est une application de l'ensemble des $25$ cases dans $\{0,1,2\}$. Sans
tenir compte des symétries ni des configurations inaccessibles, leur nombre est donc majoré par

$N \leq 3^{25} = 847288609443 \approx 8,5 \cdot 10^{11}$

Pour coder $N$ configurations par des entiers distincts sur $n$ bits, il faut $2^{n} \geq N$, c'est-à-dire $n \geq$
$log_{2} N$, donc $\bigl\lceil \bigr\rceil$
$n = \bigl\lceil log_{2}\bigl(3^{25}\bigr)\bigr\rceil = \lceil25 log_{2} 3\rceil = 25 \frac{ln3}{ln2} .$

Avec $log_{2} 3 \approx 1,585$, on obtient $25log_{2} 3 \approx 39,6$, donc

$n = 40$ bits $= 5$ octets

L'encadrement se vérifie sans calculatrice : $3^{5} = 243 < 256 = 2^{8}$ donne $3^{25} = (3^{5})^{5} < 2^{40}$, et
$3^{12} = 531441 > 524288 = 2^{19}$ donne $3^{25} = 3 \cdot (3^{12})^{2} > 3 \cdot 2^{38} > 2^{39}$. Ainsi $2^{39} < 3^{25} < 2^{40}$ : $39$ bits
ne suffisent pas, $40$ suffisent. Le stockage naïf en coûtait $25 \times 16 = 400$ : le gain est d'un facteur $10$.
$\square$

**Commentaire du correcteur.** Trois erreurs guettent. Écrire $25^{3}$ au lieu de $3^{25}$ (confusion entre
la base et l'exposant : ce sont les cases qui sont indépendantes, chacune portant $3$ états). Oublier la
partie entière par excès : $39,6$ bits n'existent pas, et arrondir à $39$ rend le codage non injectif. Enfin,
répondre $n = log_{2}(3^{25})$ sans conclure numériquement : l'énoncé demande « le nombre de bits »,
c'est un entier. Le mot « borne supérieure » du sujet est là parce que les symétries du carré (groupe
diédral d'ordre 8) et les configurations inaccessibles font que le compte exact est plus petit — il n'est
pas demandé.

**Question 3**

**Stratégie.** On applique la règle de choix (cube sur le bord, à la marque du joueur ou neutre)
aux $16$ cases de bord de la figure 2, en balayant par ligne croissante.
**Rédaction.** Le joueur 1 joue les X; il peut donc prendre les cases de bord portant un X ou
vides. Ligne par ligne : ligne 0, $(0,3)$ porte un X et $(0,4)$ est neutre; ligne 1, seul le bord $(1,4)$ porte
un X; ligne 2, $(2,0)$ porte un X, $(2,4)$ un O; ligne 3, $(3,4)$ porte un X, $(3,0)$ un O; ligne 4, $(4,1)$
et $(4,3)$ portent des X.

$(0,3), (0,4), (1,4), (2,0), (3,4), (4,1), (4,3)$

soit $7$ cubes utilisables. $\square$

0 1 2 3 4 0 1 2 3 4
0 O O O X 0 A
1 O X 1 B X
2 X O X O O 2
3 O X X 3
4 O X O X O 4 C

(a) Q3 : les 7 cubes choisissables par $J1$ (b) Q4 : les 3 réinsertions du cube $(1,4)$

**Figure 2** – Situation de jeu de la figure 2 de l'énoncé. À gauche, les cubes que $J_{1}$ peut prélever
(encadrés) : cases de bord neutres ou marquées X. À droite, le cube prélevé en $(1,4)$ et ses trois
destinations légales : A $= (0,4)$, B $= (1,0)$, C $= (4,4)$.

**Commentaire du correcteur.** Deux oublis coûtent des points ici : la case neutre $(0,4)$, que
l'on écarte si l'on ne lit que les X (la règle autorise explicitement un cube neutre), et les cases de
bord des lignes intermédiaires, $(1,4)$, $(2,0)$, $(3,4)$, que l'on oublie si l'on ne regarde que les lignes 0
et 4. Enfin l'énoncé impose l'ordre par indice de ligne croissant : la liste se rend triée.

**Question 4**

**Rédaction.** Le cube $(1,4)$ est sur le bord droit, sans être un coin. D'après le lemme préliminaire,
ses cases de réinsertion sont les extrémités de sa ligne, $(1,0)$ et $(1,4)$, et celles de sa colonne, $(0,4)$
et $(4,4)$, privées de $(1,4)$ :
$(0,4), (1,0), (4,4)$

Ccuobnecr $($ è $0$ t$,$ e $4$ m$)$ edn'tun: erecpalsaec;erreepnla $($ c $1$ e$,$ r $0)$ enpo $(4$ u$,$ s $4$ se$)$ lfaailtigrneme 1onvteerrslleas dcurobietse; $(2$ re$,$ p $4)$ la,c $($ e $3$ r$,4$ e$)$ n, $\left(04,,44\right)$.fait descendre $\square$ le

**Commentaire du correcteur.** Le piège est de citer $(1,4)$ — la case d'origine — que la règle
interdit explicitement, ou d'ajouter des cases voisines comme $(0,3)$ ou $(2,4)$ : un cube ne se déplace
pas d'une case, il est réinséré à une extrémité. Répondre « trois cases » sans les nommer ne répond
pas à la question posée.

**Question 5**

**Rédaction.** Une case appartient au bord si et seulement si l'un de ses deux indices vaut $0$ ou $4$.

`def case_bord(i, j):`
```
return i == 0 or i == 4 or j == 0 or j == 4
```
**Commentaire du correcteur.** L'énoncé interdit d'énumérer les $16$ cases du bord : la
réponse attendue est ce test en $O(1)$, et une liste de $16$ couples serait sanctionnée comme
telle. Deux fautes de syntaxe classiques : `i == 0 or 4`, qui est toujours vraie (dès que `i != 0`
l'expression s'évalue en `4`, entier non nul donc considéré comme vrai), et `i or j == 0`. Écrire
`not (0 < i < 4 and 0 < j < 4)` est correct et équivalent.

**Question 6**

**Rédaction.** La case est valide si elle est sur le bord et si elle porte un cube neutre ou à la marque
du joueur.

```
def case_choix_valide(jeu, i, j, joueur):
return case_bord(i, j) and (jeu[i][j] == 0 or jeu[i][j] == joueur)
```
**Commentaire du correcteur.** L'énoncé impose la réutilisation de `case_bord` : recopier le test
coûte le bénéfice de la décomposition. Le parenthésage est essentiel — sans les parenthèses, `and` étant
prioritaire sur `or`, l'expression accepterait n'importe quelle case portant la marque du joueur, bord
ou non. Enfin, le test négatif `jeu[i][j] != 3 - joueur` donne le même résultat tant que le plateau
ne contient que les valeurs $0$, $1$ et $2$, mais il énonce la règle à l'envers et fait dépendre la fonction
d'une hypothèse extérieure : la formulation positive ci-dessus dit exactement ce que dit l'énoncé.

**Question 7**

**Stratégie.** Le lemme préliminaire donne la caractérisation à traduire : même ligne et extrémité
de ligne, ou même colonne et extrémité de colonne, la case de départ étant exclue.
**Rédaction.** Les coordonnées de départ sont supposées valides (donc sur le bord). La nouvelle
case est correcte si et seulement si :
— elle est sur la ligne de départ ( $i_{n} = i_{d}$), à une extrémité ( $j_{n} \in \{0,4\}$), et distincte de la case de
départ ( $j_{n} /= j_{d}$);
— ou bien elle est sur la colonne de départ ( $j_{n} = j_{d}$), à une extrémité ( $i_{n} \in \{0,4\}$), et distincte de
la case de départ ( $i_{n} /= i_{d}$).
```
def case_deplacement_valide(i_d, j_d, i_n, j_n):
if i_n == i_d and (j_n == 0 or j_n == 4) and j_n != j_d:
return True
if j_n == j_d and (i_n == 0 or i_n == 4) and i_n != i_d:
return True
return False
```
Les deux cas sont exclusifs : les vérifier tous les deux ne crée pas de doublon, puisqu'ils ne peuvent
être simultanément vrais que si $i_{n} = i_{d}$ et $j_{n} = j_{d}$, ce que les conditions de stricte différence excluent.
$\square$

**Commentaire du correcteur.** L'oubli le plus coûteux est celui de la clause $j_{n} /= j_{d}$ (resp.
$i_{n} /= i_{d}$) : sans elle, un cube prélevé en $(0,0)$ pourrait être « replacé » en $(0,0)$, ce que la règle
interdit — et chacune des $16$ cases de bord gagnerait ainsi une destination fictive, ce qui ferait
passer le décompte de la question 12 de $44$ à $60$. Attention aussi à ne pas tester séparément $i_{n} \in$
$\{0,4\}$ et $j_{n} \in \{0,4\}$ : cela reviendrait à n'accepter que les coins. Enfin, un test unique de la forme
`i_n == i_d or j_n == j_d` est insuffisant : il accepte $(0,2) \rightarrow (0,1)$, qui ne pousse rien.

**Questions 8 et 9**

**Note.** La procédure de glissement figure sur le cahier réponses, non reproduit dans les huit pages
de l'énoncé. On la reconstitue ci-dessous : c'est la seule forme compatible à la fois avec la règle du
jeu, avec les quatre cas annoncés par l'énoncé (« faisant glisser les pions vers le bas, vers le haut,
vers la gauche ou vers la droite ») et avec l'appel de la ligne 12 de la question 19. Les numéros de
ligne servent à la preuve de terminaison. Le bloc du mouvement 2 (lignes 8 à 11), laissé vide sur le
cahier, y figure déjà complété : c'est précisément l'objet de la question 9, reprise plus bas.
```
1 def deplacement_case(jeu, i_d, j_d, i_n, j_n, joueur):
2 if j_n == j_d and i_n == 0: # mouvement 1
3 i = i_d
4 while i > 0:
```

```
5 jeu[i][j_d] = jeu[i - 1][j_d]
6 i = i - 1
7 elif j_n == j_d and i_n == 4: # mouvement 2
8 i = i_d
9 while i < 4:
10 jeu[i][j_d] = jeu[i + 1][j_d]
11 i = i + 1
12 elif j_n == 4: # mouvement 3 (ici i_n == i_d)
13 j = j_d
14 while j < 4:
15 jeu[i_d][j] = jeu[i_d][j + 1]
16 j = j + 1
17 else: # mouvement 4 (i_n == i_d, j_n == 0)
18 j = j_d
19 while j > 0:
20 jeu[i_d][j] = jeu[i_d][j - 1]
21 j = j - 1
22 jeu[i_n][j_n] = joueur
```
**Q8 — mouvement global des pièces.** Chaque branche traite une extrémité d'insertion.
— **Mouvement 1** ( $i_{n} = 0$, insertion en haut de la colonne $j_{d}$) : les cubes des lignes $0$ à $i_{d} - 1$
de cette colonne **glissent d'une case vers le bas**; la case $(0,j_{d})$, libérée, reçoit la marque du
joueur.
— **Mouvement 2** ( $i_{n} = 4$, insertion en bas de la colonne $j_{d}$) : les cubes des lignes $i_{d}+1$ à $4$ **glissent**
**d'une case vers le haut**; $(4,j_{d})$ reçoit la marque.
— **Mouvement 3** ( $j_{n} = 4$, insertion à droite de la ligne $i_{d}$) : les cubes des colonnes $j_{d} + 1$ à $4$
**glissent d'une case vers la gauche** ; $(i_{d},4)$ reçoit la marque.
— **Mouvement 4** ( $j_{n} = 0$, insertion à gauche de la ligne $i_{d}$) : les cubes des colonnes $0$ à $j_{d} - 1$
**glissent d'une case vers la droite** ; $(i_{d},0)$ reçoit la marque.
Dans les quatre cas, les cubes glissent vers la case libérée, donc en s'éloignant de la case d'insertion :
c'est bien la poussée exercée par le cube que l'on réinsère.
**Q8 — terminaison du mouvement 1.** La seule boucle est celle des lignes 4–6, de condition
`i > 0`. On choisit pour variant l'entier
$V = i$

Trois points le rendent valable. (i) $V$ est à valeurs entières : `i` est initialisé à $i_{d} \in \{0,...,4\}$ (ligne 3)
et modifié par un décrément entier (ligne 6). (ii) $V$ est minoré : tant que la boucle tourne, la condition
d'entrée garantit $i > 0$, donc $V \geq 1 > 0$ avant chaque itération, et $V \geq 0$ après. (iii) $V$ décroît
strictement : chaque itération exécute exactement une fois la ligne 6, qui remplace $i$ par $i - 1$, soit
$V_{k+1} = V_{k} - 1$.

Une suite d'entiers naturels strictement décroissante est finie : la boucle effectue donc au plus
$i_{d} \leq 4$ itérations, puis `i` vaut $0$ et la condition `i > 0` devient fausse. La procédure, qui n'exécute
ensuite que la ligne 22, se termine. On note au passage que l'accès `jeu[i - 1][j_d]` de la ligne 5
est licite : dans la boucle $i \geq 1$, donc $i - 1 \geq 0$. $\square$

**Q9 — complétion du mouvement 2.** Le mouvement 2 est le symétrique du mouvement 1 :
insertion en bas de la colonne, glissement vers le haut. Il s'écrit (lignes 8 à 11) :

`i = i_d`
`while i < 4:`
`jeu[i][j_d] = jeu[i + 1][j_d]`
`i = i + 1`

Son variant est $V = 4 - i$, entier naturel qui décroît strictement d'une unité par itération; la boucle
effectue $4 - i_{d}$ itérations. $\square$

0 1 2 3 4 0 1 2 3 4
0 $a i_{n} = 0$ 0 X
1 $b m_{ouv.}$ 1 1 $a$
2 $c$ 2 $b$
3 $d$ 3 $c$
4 X 4 $d$

avant : $J1$ prélève le cube $(4,2)$ après : la colonne a glissé vers le bas

**Figure 3** – Mouvement 1 : le cube prélevé en $(4,2)$ est réinséré en $(0,2)$. Les quatre cubes $a$, $b$, $c$,
$d$ descendent d'une case pour boucher la case libérée, et la case $(0,2)$ reçoit la marque X. La boucle
parcourt $i = 4,3,2,1$ : le variant $V = i$ décroît de $4$ à $0$.

**Commentaire du correcteur.** Le point de méthode est l'ordre de recopie : pour faire descendre
uPdnuaerdccoéouclaroilnragneeendiclerfoatiausbstalenéacturpirereonpdpaelgahecraeau.ittAeltantemnbtaêimso,nedaovuanlscesuipraaurdcaocnuhsroiitrxou $i$ dteeenllaadébccroraloonincshsnaeen—:t l(e `j` c't `e` ee `u` ss `[` tt `i` ln`]`'eer $\leftarrow$ rpeeuu `j` r `e` tc `u` pl `[` aa `i` sss`-` i `1` êqt`]` ur)ee.

un simple `if i_n == 0`, car un cube prélevé en $(0,3)$ et replacé en $(0,0)$ vérifie lui aussi $i_{n} = 0$
tout en effectuant un glissement de ligne ; c'est le couple (même colonne, ou même ligne) qui décide,
d'où les tests `j_n == j_d` des lignes 2 et 7. Enfin, un variant doit être annoncé comme tel et les
trois propriétés (entier, minoré, strictement décroissant) vérifiées : le programme place explicitement
variants et invariants parmi les outils de validation exigibles.

**Question 10**

**Stratégie.** La contrainte « n'accéder qu'une seule fois à la valeur de chaque case » interdit la
double boucle (départ $\times$ longueur). On maintient donc, en un seul balayage, un compteur du nombre
de pions consécutifs du joueur se terminant à la case courante : il s'incrémente sur un pion du joueur,
il retombe à zéro sinon.

**Rédaction.**

`def alig(jeu, joueur, i, n):`
`c = 0`
`for j in range(0, 5):`
`if jeu[i][j] == joueur:`
`c = c + 1`
`if c == n:`
`return True`
`else:`
`c = 0`
`return False`

Correction. Notons $c_{j}$ la valeur de `c` après le traitement de la colonne $j$, et $\ell_{j}$ la longueur du plus long
bloc de pions du joueur consécutifs se terminant en $(i,j)$ (avec $\ell_{j} = 0$ si $(i,j)$ n'est pas au joueur).
On montre par récurrence l'invariant $c_{j} = \ell_{j}$ : avant la boucle $c = 0$; et si `jeu[i][j]` $=$ `joueur`
alors $\ell_{j} = \ell_{j-1} + 1$, ce que réalise l'incrément, sinon $\ell_{j} = 0$, ce que réalise la remise à zéro. Comme
$c$ ne croît que d'une unité à la fois, le test `c == n` est atteint dès que l'un des $\ell_{j}$ vaut $n$. La fonction
renvoie donc `True` si et seulement s'il existe $j$ tel que $\ell_{j} \geq n$, c'est-à-dire si et seulement si la ligne $i$
contient $n$ pions consécutifs du joueur. $\square$

Coût. Un seul accès par case, $5$ accès pour la ligne, soit $O(1)$ à taille fixe et $O(N)$ pour un plateau
$N \times N$ — contre $O(N^{2})$ pour la version à deux boucles.

Les trois autres fonctions s'en déduisent en changeant la seule case lue : `jeu[i][j]` parcourue en
$i$ à colonne $j$ fixée pour `acol`, `jeu[k][k]` pour `adiag1`, `jeu[k][4 - k]` pour `adiag2`. Elles ne sont
pas demandées; on les utilisera en Q11 et Q16.
**Commentaire du correcteur.** La contrainte d'optimalité de l'énoncé est la question : une
solution correcte mais à deux boucles imbriquées ne répond pas à ce qui est demandé. Le piège de
fond est le mot consécutifs : compter le nombre total de pions du joueur sur la ligne et le comparer à
$n$ est faux (une ligne `X X . X X` contient quatre X mais aucun alignement de trois). Le `else: c = 0`
est donc le cœur de la fonction; l'omettre est l'erreur la plus fréquente sur ce type de balayage. Enfin,
le retour anticipé `return True` dès $c = n$ n'est pas une optimisation cosmétique : il garantit qu'on
ne lit jamais deux fois la même case.

**Question 11**

**Stratégie.** Gagner, c'est aligner $5$ pions sur l'une des $12$ droites du plateau : $5$ lignes, $5$ colonnes,
$2$ diagonales. On appelle les fonctions de la question 10 avec $n = 5$, en profitant de la paresse du `or`
pour s'arrêter au premier alignement trouvé.

**Rédaction.**

`def gagnant(jeu, joueur):`
`for k in range(0, 5):`
```
if alig(jeu, joueur, k, 5) or acol(jeu, joueur, k, 5):
return True
return adiag1(jeu, joueur, 5) or adiag2(jeu, joueur, 5)
```
**Commentaire du correcteur.** Sur un plateau $5 \times 5$, un alignement de $5$ occupe la ligne, la
colonne ou la diagonale entière : les diagonales « brisées » ou les diagonales de longueur $< 5$ n'ont
pas à être testées, et il n'y en a que deux. Deux étourderies : oublier les diagonales (elles font partie
de la règle énoncée en partie 1) et passer $n = 4$ au lieu de $n = 5$. On remarquera que la règle de
départage énoncée par le sujet — si les deux joueurs ont un alignement, c'est celui dont ce n'était
pas le tour qui gagne — ne concerne pas cette fonction, qui ne juge qu'un seul joueur : elle sera
appliquée par l'appelant.
## 3. Jeu contre un ordinateur

**Question 12**

**Stratégie.** Le lemme préliminaire donne le nombre de réinsertions par cube prélevé ( $2$ pour un
coin, $3$ sinon); il ne reste qu'à compter les cubes prélevables, tous disponibles en situation initiale
puisqu'ils sont neutres.
**Rédaction.** Situation initiale. Les $25$ cubes sont neutres, donc les $16$ cases de bord sont toutes
choisissables. Le bord se décompose en $4$ coins et $16 - 4 = 12$ cases de bord non coins. D'après
le lemme, chaque coin offre $2$ réinsertions et chaque autre case de bord en offre $3$, et deux couples
(départ, arrivée) distincts donnent deux mouvements distincts. D'où

$4 \times 2 + 12 \times 3 = 8 + 36 = 44$ mouvements possibles

Nombre minimal. Le nombre de mouvements est la somme, sur les cases de bord disponibles,
de $2$ (pour un coin) ou $3$ (sinon); il vaut donc au moins $2m$, où $m$ désigne le nombre de cases de

bord neutres ou à la marque du joueur. Si $m \leq 1$, l'adversaire occupe au moins $15$ des $16$ cases de
bord, donc au moins l'une des deux lignes extrêmes en entier : il a déjà gagné et la partie est finie.
Donc $m \geq 2$ et le nombre de mouvements est $\geq 4$, avec égalité si et seulement si les deux seules
cases disponibles sont des coins. Cette configuration existe : il suffit que l'adversaire occupe tout le
bord sauf deux coins opposés, qui brisent alors les deux lignes, les deux colonnes extrêmes et une
diagonale (figure 4). D'où
minimum $= 4$ mouvements
$\square$

0 1 2 3 4
0 O O O O
1 O X X O
2 O X O
3 O X O
4 O O O O

**Figure 4** – Une situation à $4$ mouvements, le minimum, pour le joueur $J_{1}$ (X). Seuls les deux coins
encadrés (trait gras) lui sont accessibles; chacun n'offre que deux réinsertions — pour le coin $(0,0)$,
les cases $(0,4)$ et $(4,0)$, grisées. Les deux coins libres brisent la ligne 0, la ligne 4, la colonne 0, la
colonne 4 et la diagonale principale : $J_{2}$ n'a donc pas gagné, la position est bien une situation de
jeu.

**Commentaire du correcteur.** L'erreur de dénombrement la plus commune est $16 \times 3 = 48$ :
elle oublie que les coins n'ont que deux réinsertions parce que leur propre case est extrémité de leur
ligne et de leur colonne. Une autre est de compter les cubes ( $16$) au lieu des mouvements (couples
départ-arrivée). Sur la seconde question, la réponse « $0$ mouvement » est piégeuse : une position où
le joueur ne peut plus jouer suppose tout le bord adverse, donc une partie déjà gagnée; l'énoncé
demande une « situation de jeu ». Enfin, la configuration proposée doit être vérifiée : si l'on laisse
libres deux coins d'un même côté, la ligne opposée est complète et l'adversaire a gagné.

**Question 13**

**Note.** L'arbre de jeu figure sur le cahier réponses. On raisonne donc sur un arbre de mêmes
caractéristiques que celui qu'il décrit : racine contrôlée par MAX, quatre niveaux de choix, $16$
feuilles, valeurs de l'heuristique portées par les feuilles. La méthode détaillée ci-dessous est celle qu'il
faut appliquer aux valeurs du cahier.
**Stratégie.** L'évaluation minimax est une remontée des feuilles vers la racine : à chaque nœud
MAX (carré) on prend le maximum des valeurs des fils, à chaque nœud MIN (rond) le minimum. On
traite donc un niveau complet à la fois, du bas vers le haut. La convention de profondeur du sujet
fait alterner les types : la racine (profondeur 0) est MAX, la profondeur 1 est MIN, la profondeur 2
est MAX, la profondeur 3 est MIN, et les feuilles sont à la profondeur 4.
**Rédaction.** On remonte niveau par niveau.
— Profondeur 3 (MIN) : minimum de chaque paire de feuilles. $min(2,15) = 2$, $min(2,4) = 2$,
$min(3,8) = 3$, $min(6,2) = 2$, $min(9,6) = 6$, $min(6,5) = 5$, $min(7,12) = 7$, $min(8,14) = 8$.
— Profondeur 2 (MAX) : $max(2,2) = 2$, $max(3,2) = 3$, $max(6,5) = 6$, $max(7,8) = 8$.
— Profondeur 1 (MIN) : $min(2,3) = 2$, $min(6,8) = 6$.
— Racine (MAX) : $max(2,6) = 6$.

valeur minimax de la racine $= 6,$ obtenue par la branche de droite

Le mouvement recommandé à MAX est donc son second coup : c'est celui dont la valeur garantie,
quelle que soit la défense de MIN, est la plus grande. $\square$

MAX 6

MIN 2 6

MAX 2 3 6 8

MIN 2 2 3 2 6 5 7 8

feuilles 2 15 2 4 3 8 6 2 9 6 6 5 7 12 8 14

**Figure 5** – Question 13 — remontée minimax. Carrés : nœuds MAX; ronds : nœuds MIN. Les
valeurs des feuilles sont celles de l'heuristique; chaque nœud interne porte la valeur remontée. Le
trait épais indique le coup choisi par MAX à la racine (valeur $6$).

**Commentaire du correcteur.** Trois pièges. D'abord l'alternance des rôles : il faut identifier
le type de chaque niveau avant de calculer, sous peine d'appliquer deux fois $max$ de suite. Ensuite
le sens de MIN : MIN n'est pas « l'adversaire qui joue mal », c'est l'adversaire qui joue le mieux
pour lui, donc qui minimise notre score — la valeur remontée est une garantie pour MAX, pas une
prévision. Enfin la lecture du résultat : la valeur de la racine ne désigne pas la meilleure feuille de
l'arbre (ici $15$, hors d'atteinte, car MIN ne laissera jamais MAX l'atteindre) mais la meilleure valeur
garantie.

**Question 14**

**Stratégie.** Il s'agit de majorer le nombre de mouvements à chaque tour, puis de multiplier :
le nombre de feuilles d'un arbre de profondeur 3 est le produit des facteurs de branchement. La
question 12 fournit le premier facteur; les deux suivants se majorent avec le même lemme.
**Rédaction.** Tour 1. En situation initiale, $J_{1}$ dispose de $44$ mouvements (Q12).
Tour 2. Après le coup de $J_{1}$, le plateau porte exactement un pion X, situé sur le bord (c'est
la case de réinsertion), les $24$ autres cubes étant neutres. $J_{2}$ peut prélever les $15$ autres cases de
bord; le nombre de ses mouvements vaut donc $44$ diminué du nombre de réinsertions du cube X,
soit $44 - 2 = 42$ si le X est sur un coin, $44 - 3 = 41$ sinon. Au pire (c'est-à-dire au plus) : $42$.

Tour 3. Le plateau porte alors un X et un O, ce dernier sur le bord. $J_{1}$ peut prélever tout le bord
sauf la seule case qui porte un O : il a donc, lui aussi, au plus $44 - 2 = 42$ mouvements.

D'où, pour trois tours de jeu consécutifs :

$44 \times 42 \times 42 = 77616$ suites de trois mouvements

Cette borne est atteinte (il suffit que chacun des deux premiers coups place sa marque sur un coin)
et elle est bien inférieure à la majoration grossière $44^{3} = 85184$.
Discussion. Explorer $7,8 \cdot 10^{4}$ feuilles est parfaitement faisable : chaque nœud demande une
copie du plateau ( $25$ entiers) et une évaluation en temps constant, soit de l'ordre de $10^{6}$ opérations
élémentaires — quelques dixièmes de seconde. En revanche le coût croît comme $b^{p}$ avec $b \approx 44$ :
environ $8\cdot10^{4}$ à profondeur 3, $3,7\cdot10^{6}$ à profondeur 4, $7,3\cdot10^{9}$ à profondeur 6. Or une partie de Quixo
dure plusieurs dizaines de tours et peut même ne pas terminer : l'arbre complet est hors d'atteinte,

y compris en tenant compte du fait que $b$ décroît un peu quand le plateau se remplit.

Minimax est utilisable à profondeur $3$ ou $4,$ pas sur l'arbre complet du jeu.

C'est exactement ce qui impose les deux dispositifs de la suite du sujet : une heuristique d'évaluation
pour couper l'arbre à une profondeur fixée (Q17), et un élagage pour ne pas explorer les branches
dont on sait déjà qu'elles ne changeront pas le résultat (Q18–Q19). $\square$

**Commentaire du correcteur.** La question demande une discussion fondée sur un calcul : une
réponse qualitative (« l'arbre est trop grand ») sans le nombre ne répond pas. Symétriquement, le
nombre seul ne conclut pas : $77616$ est un petit nombre, et c'est bien pour cela que la profondeur 3
est faisable — l'obstacle n'est pas là, il est dans la croissance exponentielle. Deux glissements à
éviter : additionner les tours ( $44 + 42 + 42$) au lieu de les multiplier, et confondre le nombre de
feuilles avec le nombre de nœuds de l'arbre ( $44 + 44 \cdot 42 + 44 \cdot 42 \cdot 42 = 79508$, du même ordre).

**Question 15**

**Note et convention.** Le code de `deplacements_possibles` figure sur le cahier réponses. L'ordre
des mouvements renvoyés dépend de son parcours; on adopte le parcours naturel qu'impose la
réutilisation des fonctions précédentes : balayage des cases de départ par ligne puis par colonne
croissantes (test `case_choix_valide`), et pour chaque départ, balayage des cases d'arrivée dans le
même ordre (test `case_deplacement_valide`) :
```
def deplacements_possibles(jeu, joueur):
depl = []
for i in range(0, 5):
for j in range(0, 5):
if case_choix_valide(jeu, i, j, joueur):
for i_n in range(0, 5):
for j_n in range(0, 5):
if case_deplacement_valide(i, j, i_n, j_n):
depl.append([i, j, i_n, j_n])
return depl
```
**Rédaction.** Sur le plateau de la figure 3, le joueur 1 (X) ne dispose que de trois cubes prélevables :
$(0,3)$, $(2,0)$ et $(4,4)$ — toutes les autres cases de bord portent un O. Leurs réinsertions, par le lemme
préliminaire :
—— $\left(02,,30\right)$,, bboorrdd nnoonn ccooiinn :: $\left(00,,00\right)$,, $\left(02,,44\right)$ eett $\left(44,,30\right)$;;

— $(4,4)$, coin : $(0,4)$ et $(4,0)$.
La fonction renvoie donc la liste de $3 + 3 + 2 = 8$ mouvements

$[[0,3,0,0], [0,3,0,4], [0,3,4,3],$
$[2,0,0,0], [2,0,2,4], [2,0,4,0],$
$[4,4,0,4], [4,4,4,0]]$

$\square$

0 1 2 3 4
0 O O O X O
1 O X O
2 X X X X O
3 O X X X O
4 O O O O X

**Figure 6** – Situation de la figure 3 de l'énoncé. Les trois seuls cubes prélevables par $J_{1}$ sont
encadrés : $(0,3)$ et $(2,0)$ offrent trois réinsertions chacun, le coin $(4,4)$ n'en offre que deux, soit huit
mouvements.

**Commentaire du correcteur.** L'énoncé insiste sur l'ordre : c'est la seule difficulté réelle de
la question, et elle se traite en déroulant le balayage, sans chercher à « deviner » une liste. Le coin
$(4,4)$ est le piège de fond : y placer trois mouvements donne neuf au lieu de huit. Une remarque
sur la position elle-même, qui éclaire la suite du sujet : $J_{2}$ menace de gagner immédiatement, en
prélevant l'un des O de la colonne 4 et en le réinsérant en $(4,4)$ — la colonne remonte, la ligne 4
devient `O O O O O`. Vérification faite sur les huit mouvements, aucun ne pare la menace, et les deux
mouvements du coin $(4,4)$ donnent même la victoire sur-le-champ en dégageant ce coin : la position
est perdue pour $J_{1}$. C'est le genre de menace à un coup qu'une évaluation de profondeur $\geq 2$ détecte
et qu'une évaluation directe (profondeur 0) manque complètement.

**Question 16**

**Stratégie.** L'énoncé impose de réutiliser `alig`, `acol`, `adiag1`, `adiag2` avec $n = 4$. Ces fonctions
étant booléennes, elles comptent au plus un alignement par droite : le nombre cherché est le nombre
de droites du plateau portant au moins quatre pions consécutifs du joueur.

**Rédaction.**

`def alignement_4(jeu, joueur):`
`c = 0`
`for k in range(0, 5):`
`if alig(jeu, joueur, k, 4):`
`c = c + 1`
`if acol(jeu, joueur, k, 4):`
`c = c + 1`
`if adiag1(jeu, joueur, 4):`
`c = c + 1`
`if adiag2(jeu, joueur, 4):`
`c = c + 1`
`return c`

La valeur renvoyée est comprise entre $0$ et $12$ ( $5$ lignes, $5$ colonnes, $2$ diagonales). $\square$

**Commentaire du correcteur.** Il faut assumer la sémantique exacte imposée par les outils
fournis : une ligne `X X X X X` est comptée une fois, alors qu'elle contient deux blocs de quatre au
sens ensembliste. C'est cohérent — l'heuristique cherche à mesurer le nombre de menaces, pas de
sous-blocs — et c'est ce que l'énoncé demande en imposant ces fonctions. Écrire une double boucle
recomptant les blocs de quatre serait donc hors sujet, en plus d'être plus coûteux. La boucle unique
sur `k` pour les lignes et les colonnes évite de dupliquer le parcours.

**Question 17**

**Stratégie.** On traduit littéralement les règles de l'énoncé, dans l'ordre : cas gagnant d'abord
(il court-circuite tout le reste), puis les quatre contributions, puis le changement de signe final. Le
décompte des pions se fait à la main, la contrainte de l'énoncé interdisant les fonctions linéaires
internes.

**Rédaction.**
```
def evaluation(jeu, joueur, profondeur):
if gagnant(jeu, 1):
return 100 + profondeur
if gagnant(jeu, 2):
return -100 - profondeur
val = 5 * alignement_4(jeu, joueur) + profondeur
if jeu[2][2] == joueur:
val = val + 20
for i in range(0, 5):
for j in range(0, 5):
if jeu[i][j] == joueur:
val = val + 1
elif jeu[i][j] != 0:
val = val - 1
if joueur == 1:
return val
return -val
```
Lecture des règles. Le score est « positif pour le joueur 1 et négatif pour le joueur 2 » : c'est pourquoi
le cas gagnant est testé pour chacun des deux joueurs, avec $+100 +$ `profondeur` si c'est $J_{1}$ qui a
gagné et $-100 -$ `profondeur` si c'est $J_{2}$, indépendamment du joueur passé en argument. Les quatre
contributions suivantes sont au contraire calculées « en fonction du joueur considéré », puis l'opposé
est renvoyé si ce n'est pas $J_{1}$ — ce qui préserve la convention de signe. Le terme $+$ `profondeur`
favorise, à situation égale, les gains rapides : une victoire trouvée à profondeur 3 vaut $103$, la même
trouvée un tour plus tard vaut $102$.
Vérification sur la figure 3, avec `profondeur` $= 3$. Pour $J_{1}$ : personne n'a gagné; un seul alignement de quatre X (la ligne 2), soit $5$; centre $(2,2)$ au joueur, soit $+20$; $10$ pions X contre $13$ pions O,
soit $-3$; profondeur $+3$. Total $5 + 20 - 3 + 3 = 25$. Pour $J_{2}$ : deux alignements de quatre O (ligne 4
et colonne 4), soit $10$; centre non possédé; $13 - 10 = +3$; profondeur $+3$; total $16$, dont on renvoie
l'opposé, $-16$. Les deux signes sont conformes à la convention. $\square$

**Commentaire du correcteur.** Quatre pièges. (i) Le retour anticipé du cas gagnant : sans lui,
on ajouterait les bonus d'alignement à $100$, et l'échelle des valeurs perdrait son sens. (ii) Le signe
final : oublier de renvoyer l'opposé pour $J_{2}$ casse l'alternance MAX/MIN de l'algorithme, qui suppose
un score unique orienté $J_{1}$. (iii) Le décompte des pions doit soustraire ceux de l'adversaire, et ne
pas compter les cases neutres — d'où le `elif jeu[i][j] != 0`. (iv) La case centrale est $(2,2)$ : elle
appartient aux quatre droites qui passent par le centre, ce qui justifie son bonus de $20$, du même
ordre que quatre alignements de quatre.

**Question 18**

**Stratégie.** On reprend l'arbre de la question 13 et on l'explore en profondeur, de gauche à droite,
en propageant l'intervalle $[\alpha,\beta]$ : $\alpha$ est le meilleur score déjà garanti à MAX, $\beta$ le meilleur score déjà
garanti à MIN. La règle est celle du pseudo-code : à un nœud MAX, si $v \geq \beta$ on arrête (coupure $\beta$);
à un nœud MIN, si $\alpha \geq v$ on arrête (coupure $\alpha$).

**Rédaction.** On déroule le parcours; on note $[\alpha,\beta]$ l'intervalle transmis.
1. Le premier nœud MIN de profondeur 3 évalue ses feuilles $2$ et $15$ : il vaut $2$. Son père MAX passe
donc $\alpha = 2$ à son second fils.
2. Ce second fils est un nœud MIN d'intervalle $[2,+\infty]$. Sa première feuille vaut $2$, donc $v = 2$ et
$\alpha \geq v$ : **coupure** $\alpha$, sa seconde feuille ( $4$) n'est pas évaluée. Il renvoie la borne $v \leq 2$. Le nœud
MAX vaut $max(2,2) = 2$.
3. Le nœud MIN de profondeur 1 vaut donc au plus $2$ : il transmet $\beta = 2$ à son second fils, un nœud
MAX. Celui-ci évalue son premier fils MIN, qui vaut $min(3,8) = 3$. Comme $3 \geq \beta = 2$ : **coupure**
$\beta$, tout le sous-arbre du second fils (feuilles $6$ et $2$) n'est pas exploré. Il renvoie $v \geq 3$. Le nœud
MIN de profondeur 1 vaut $min(2,3) = 2$.
4. La racine retient $\alpha = 2$ et explore sa branche droite. Le premier nœud MIN de profondeur 3 de
cette branche vaut $min(9,6) = 6$; son père MAX passe $\alpha = 6$ au suivant, dont la première feuille
vaut $6$ : $\alpha \geq v$, **coupure** $\alpha$, la feuille $5$ n'est pas évaluée. Ce nœud MAX vaut $6$.
5. Le nœud MIN de profondeur 1 transmet alors $\beta = 6$ au nœud MAX suivant, dont le premier fils
vaut $min(7,12) = 7 \geq 6$ : **coupure** $\beta$, le sous-arbre des feuilles $8$ et $14$ n'est pas exploré. Ce nœud
MIN vaut $6$.
6. La racine vaut $max(2,6) = 6$.

même valeur $6$ à la racine, avec $10$ feuilles évaluées sur $16 (23$ nœuds visités sur $31)$
$\square$

MAX 6

MIN 2 6

MAX 2 $\geq 3$ 6 $\geq 7$
$\beta \beta$

MIN 2 $\leq 2$ 3 ? 6 $\leq 6$ 7 ?
$\alpha \alpha$

feuilles 2 15 2 4 3 8 6 2 9 6 6 5 7 12 8 14

**Figure 7** – Question 18 — le même arbre exploré par « alphabeta », de gauche à droite. Les quatre
doubles barres marquent les coupures ( $\alpha$ ou $\beta$); les nœuds et arêtes en pointillés gris ne sont jamais
calculés. Les nœuds coupés ne portent plus qu'un encadrement ( $\leq$ pour un nœud MIN interrompu,
$\geq$ pour un nœud MAX interrompu), suffisant pour conclure. La racine vaut $6$, comme en question 13.

**Commentaire du correcteur.** Le point à comprendre — et à écrire — est que les valeurs
des nœuds coupés ne sont plus des valeurs minimax mais des bornes, et qu'elles peuvent différer
de la vraie valeur : le second nœud MIN de la branche droite renvoie $6$ alors qu'il vaut $5$, et le
dernier nœud MAX renvoie $7$ alors qu'il vaut $8$. C'est sans conséquence, précisément parce que la
coupure n'intervient que lorsque cette imprécision ne peut pas remonter jusqu'à la racine; il faut
donc éviter d'écrire la vraie valeur dans un nœud coupé. Deux autres écueils : ne pas propager $\alpha$
et $\beta$ vers les fils (ils se transmettent de haut en bas et se resserrent), et couper au mauvais endroit
— la comparaison est $v \geq \beta$ dans un nœud MAX, $\alpha \geq v$ dans un nœud MIN. On notera enfin que
le nombre de coupures dépend de l'ordre d'exploration, imposé ici « en commençant par les nœuds
situés à gauche » : avec un ordre plus favorable, l'élagage serait plus efficace, et c'est pourquoi les
vrais programmes trient les coups avant de les explorer.

**Question 19**

**Stratégie.** On calque le pseudo-code ligne à ligne. La ligne 3 est le test d'arrêt (« nœud feuille
ou profondeur atteinte »), la ligne 4 le calcul de l'heuristique, la ligne 12 l'application du mouvement
sur la copie du plateau, la ligne 13 l'appel récursif sur le fils, avec le joueur adverse et la profondeur
déjà décrémentée à la ligne 6.
**Rédaction.** Un nœud est une feuille lorsque la partie y est terminée, c'est-à-dire lorsque l'un
des deux joueurs a un alignement gagnant; « profondeur atteinte » signifie `profondeur == 0`.
```
3 if profondeur == 0 or gagnant(jeu, 1) or gagnant(jeu, 2):
4 eval = evaluation(jeu, joueur, profondeur)
5 return eval, None
```
```
12 deplacement_case(jeu_c, depl[0], depl[1], depl[2], depl[3], joueur)
13 v = max(v, alphabeta(jeu_c, 3 - joueur, alpha, beta, profondeur)[0])
```
Trois points de rédaction méritent d'être justifiés sur la copie.
— Ligne 12 : le mouvement est appliqué à `jeu_c`, la copie profonde construite à la ligne 11, et
surtout pas à `jeu` — sinon les frères du nœud seraient évalués sur un plateau déjà modifié. Le
mouvement étant la liste $[i_{d},j_{d},i_{n},j_{n}]$, ses quatre composantes s'écrivent `depl[0]` à `depl[3]`
(accès indicé, de coût constant). L'ordre des arguments est celui de la procédure de la question 9.
— Ligne 13 : c'est bien `jeu_c` qu'on transmet, et le joueur devient `3 - joueur` (l'adversaire :
$3-1 = 2$ et $3-2 = 1$), ce qui fait alterner les branches Max et Min à chaque niveau. La profondeur
transmise est `profondeur`, sans nouveau décrément : la ligne 6 l'a déjà fait, exactement comme
le pseudo-code qui décrémente avant la boucle. Le `[0]` final extrait la valeur du couple renvoyé,
le second élément étant le mouvement.
— Ligne 3 : le test de fin de partie doit porter sur les deux joueurs, un nœud gagnant pour l'un ou
pour l'autre étant terminal; et `profondeur == 0` doit être testé en premier, ce qui évite deux
parcours du plateau lorsque la profondeur est épuisée (paresse du `or`).
$\square$

**Commentaire du correcteur.** Trois erreurs classiques sur ce type de complétion. Écrire
`profondeur < 0` au lieu de `profondeur == 0` : le test ne se déclenche plus qu'après un tour supplémentaire, et l'arbre est exploré un niveau trop profond. ( profondeur <= 0 est, lui, équivalent au
test attendu, la profondeur décroissant d'exactement une unité par niveau et atteignant donc $0$.)
Transmettre `profondeur - 1` à la ligne 13 : la profondeur diminuerait deux fois par niveau et l'arbre
serait deux fois moins profond que demandé. Enfin, oublier de changer de joueur dans l'appel récursif : l'algorithme empilerait des nœuds Max et le else ne serait jamais atteint. On remarquera que
l'élagage alphabeta n'est pas au programme d'informatique commune — le programme mentionne
« l'algorithme min-max avec une heuristique » et précise que l'élagage n'en fait pas partie. C'est
pourquoi l'énoncé le décrit intégralement (figure 4, pseudo-code) : tout ce qu'il faut est donné, et il
faut s'y tenir à la lettre plutôt que réciter une variante mémorisée.

## 4. Gestion d'une base de données

**id\_joueur1**
**Partie**
$\frac{id}{id}$ **Joueur**
**\_joueur1 id\_joueur2**
**id\_joueur2** $\frac{id}{no}$ **m**

**id\_gagnant prenom**
**date**
**nbtours**
**id\_gagnant**

**Figure 8** – Diagramme sagittal de la base. Les trois clés étrangères de `Partie` pointent vers la
même clé primaire `Joueur.id` : toute requête qui a besoin de deux joueurs d'une même partie devra
donc joindre deux fois la table `Joueur`, sous deux alias distincts.

**Question 20**

**Stratégie.** Une seule jointure suffit : on relie `Partie.id_joueur1` à `Joueur.id`, on filtre sur le
nom et le prénom, et on agrège. La sélection sur `id_joueur1` traduit à elle seule la condition « quand
il a commencé la partie ».

**Rédaction.**
```
SELECT COUNT(*) AS nb_parties, AVG(Partie.nbtours) AS moyenne_tours
FROM Partie JOIN Joueur ON Partie.id_joueur1 = Joueur.id
WHERE Joueur.nom = 'Doe' AND Joueur.prenom = 'John';
```
**Commentaire du correcteur.** Le filtre doit porter sur `id_joueur1` et sur lui seul : joindre
aussi `id_joueur2`, ou utiliser `OR`, compterait les parties où John Doe a joué en second, que l'énoncé
exclut. Deux autres points : les deux agrégats doivent être calculés dans la même requête (l'énoncé
demande le nombre de parties et la moyenne), et l'absence de `GROUP BY` est ici correcte — la clause
`WHERE` ayant réduit la table à un seul joueur, l'agrégat global porte exactement sur ses parties. Enfin
`'John Doe'` se décompose en prénom et nom : il n'y a pas d'attribut unique portant le nom complet.

**Question 21**

**Stratégie.** Il faut deux exemplaires de `Joueur`, un par joueur de la partie : c'est une autojointure,
avec renommage par `AS`. Le minimum se sélectionne par une requête imbriquée, la sous-requête
calculant `MIN(nbtours)` sur toute la table.

**Rédaction.**

`SELECT Partie.nbtours,`
```
J1.nom AS nom1, J1.prenom AS prenom1,
J2.nom AS nom2, J2.prenom AS prenom2
FROM Partie
JOIN Joueur AS J1 ON Partie.id_joueur1 = J1.id
JOIN Joueur AS J2 ON Partie.id_joueur2 = J2.id
WHERE Partie.nbtours = (SELECT MIN(nbtours) FROM Partie);
```
L'unicité de la partie minimale étant supposée par l'énoncé, cette requête renvoie exactement une
ligne. Une variante, également au programme, remplace la sous-requête par un tri :

```
SELECT Partie.nbtours, J1.nom, J1.prenom, J2.nom, J2.prenom
FROM Partie
JOIN Joueur AS J1 ON Partie.id_joueur1 = J1.id
JOIN Joueur AS J2 ON Partie.id_joueur2 = J2.id
ORDER BY Partie.nbtours
LIMIT 1;
```
**Commentaire du correcteur.** La difficulté est l'autojointure : une seule jointure sur `Joueur`
ne peut pas produire à la fois le joueur 1 et le joueur 2, et joindre sans alias rend les colonnes `nom` et
`prenom` ambiguës. Le renommage `AS` est donc obligatoire, et chaque colonne doit être préfixée par son
alias. Deuxième piège : `WHERE Partie.nbtours = MIN(Partie.nbtours)` est illégal — un agrégat
ne s'écrit pas dans une clause `WHERE`; il faut la sous-requête (ou `HAVING` après un `GROUP BY`, moins
naturel ici). Troisième : ne pas oublier de projeter `nbtours`, que l'énoncé demande explicitement en
plus des noms et prénoms.
