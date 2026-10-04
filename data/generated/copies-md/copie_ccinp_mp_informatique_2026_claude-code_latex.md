# CCINP 2026 — Informatique — filière MP

épreuve mutualisée avec e3a-Polytech (MP7IN) — copie rédigée

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore paru. Aucune statistique,
aucune remarque de jury, aucun barème n'est donc invoqué nulle part dans ce document. Le bloc «
Commentaire du correcteur » qui clôt chaque question s'appuie exclusivement sur les deux programmes
officiels du millésime 2021 (informatique de tronc commun, filières MP-PC-PSI-PT, et option informatique MPSI-MP) et sur les pièges intrinsèques de la question.
## Thème et fil directeur

Le sujet est composé de trois problèmes strictement indépendants, qui balaient les trois piliers
de l'option informatique. Le **problème 1** (Q1 à Q11, en Python) part de la représentation des
entiers en base 2 par listes de bits et construit, par la stratégie « diviser pour régner », l'algorithme
de multiplication de Karatsuba : le fil directeur y est la complexité, avec le passage de $\Theta(k^{2})$ à
$O(k^{log_{2} 3})$ obtenu en économisant une multiplication récursive sur quatre. Le **problème 2** (Q12
à Q28, en OCaml) implémente un ensemble de mots par un arbre préfixe (trie) — type récursif,
fonctions récursives sur les arbres généraux — puis réinterprète ce trie comme un automate fini
déterministe et le minimise à l'aide d'une relation d'équivalence sur les états. Le **problème 3** (Q29
à Q41) confronte syntaxe et sémantique du calcul propositionnel : tables de vérité, complétude d'un
système de connecteurs, puis déduction naturelle, correction des règles, et rôle exact de la loi de
Peirce, qui s'avère interchangeable avec le raisonnement par l'absurde.
## Carte stratégique

— **41 questions en 4 heures**, soit un peu moins de 6 minutes par question en moyenne. Les trois
problèmes étant indépendants, on les aborde dans l'ordre où l'on est le plus efficace; rien n'oblige
à suivre l'ordre du sujet.

— **Problème 1 (11 questions).** Les Q1 à Q6 et Q9, Q10 sont des questions de prise en main :
quelques lignes de Python chacune, à ne pas rater. Les vraies difficultés sont **Q7** et **Q8** (résolution
d'une équation de complexité — aucun théorème général de complexité n'étant au programme, il
faut dérouler le calcul à la main) et **Q11** (assemblage complet de Karatsuba : c'est la question
terminale du problème, celle qui vérifie qu'on a compris l'égalité (2)).

— **Problème 2 (17 questions).** Q12, Q13 sont des questions de cours pur. Q14 à Q23 forment un
bloc de programmation OCaml très progressif (Q15, Q17, Q18 sont des exercices classiques) : c'est
le gisement de points le plus sûr du sujet. Le bloc final Q24 à **Q28** est conceptuel et discriminant :
il faut d'abord voir la redondance des suffixes (Q24), puis traduire le trie en automate (Q25,
Q26) et comprendre que la relation $E$ est exactement l'indistinguabilité des états, ce qui donne
l'automate minimal (Q28).

— **Problème 3 (13 questions).** Q29 à Q31 sont des tables de vérité à écrire proprement. Q32 et
Q33 exigent une induction structurelle rédigée (c'est le point de rigueur du problème). Q34 est
le cœur technique : trois arbres de preuve, dont le troisième (Q34.3) demande d'utiliser la loi de
Peirce comme un axiome que l'on déclenche après avoir prouvé sa prémisse. Q35 à Q37 portent
sur la correction, Q38 à Q41 sur l'équivalence entre raisonnement par l'absurde et loi de Peirce.

— **Discipline de rédaction.** Le sujet impose le langage : Python et seulement Python dans le
problème 1, OCaml et seulement OCaml à partir de la Q15. Les annexes des programmes officiels listent limitativement les constructions exigibles : tout le code ci-dessous s'y tient (en Python : range, tranches, append, assert, %, //; en OCaml : match, let rec ... and ..., listes,
`failwith`, `String.length`, `s.[i]`).
## Problème 1 — Multiplication de grands entiers

**Question 1**

**Stratégie.** La question porte sur deux points de cours distincts du programme de tronc commun :
la représentation des entiers positifs et signés sur des mots de taille fixe, et les entiers multi-précision
de Python. On répond donc en deux temps : conséquence de la borne, puis statut particulier de
Python.
**Rédaction.** Si l'on impose que tout entier soit représenté par un nombre fixé $m$ de bits, seuls
$2^{m}$ motifs de bits sont disponibles : l'ensemble des entiers représentables est fini. Avec la convention
non signée, ce sont les entiers de $0$ à $2^{m} - 1$; avec la représentation signée en complément à deux,
ceux de $-2^{m-1}$ à $2^{m-1} - 1$ (soit, pour $m = 64$, de $-2^{63}$ à $2^{63} - 1$). Toute opération dont le résultat
mathématique sort de cet intervalle ne peut pas être représentée : c'est le dépassement de capacité.
Le résultat rendu est alors soit le résultat modulo $2^{m}$ (le calcul « boucle » silencieusement, et une
somme de deux entiers positifs peut devenir négative), soit une erreur signalée, selon le langage.
Ce n'est pas le cas en Python : le type `int` de Python implémente des entiers multi-précision,
dont le nombre de chiffres n'est pas borné a priori et s'ajuste à la valeur représentée; la seule limite
est la mémoire disponible. En contrepartie, les opérations arithmétiques sur ces entiers ne sont plus
à coût constant : leur coût croît avec le nombre de chiffres — ce qui est précisément l'objet de ce
problème. (Les flottants Python, eux, restent sur des mots de taille fixe et débordent.)
$\square$

**Commentaire du correcteur.** Deux erreurs guettent. La première est de répondre « on ne
peut pas dépasser $2^{32}$ » sans dire ce qui se passe alors : c'est le silence du dépassement (résultat faux,
pas d'erreur) qui fait le danger, et c'est cela qu'on attend. La seconde est d'affirmer que Python «
n'a pas de limite » : la formulation correcte est qu'il n'y a pas de limite de format, la limite étant
la mémoire, et que le prix payé est la perte du coût constant des opérations arithmétiques. Enfin,
la question demande deux réponses distinctes; ne pas oublier la seconde phrase (« Est-ce le cas en
Python? »).

**Question 2**

**Stratégie.** La liste donne les bits par poids croissants : `bit_lst[i]` vaut $n_{i}$, coefficient de $2^{i}$.
Calculer $\sum_{i} n_{i}2^{i}$ en évaluant $2^{i}$ à chaque étape ferait un travail superlinéaire; on utilise donc le
schéma de Horner, en parcourant la liste du poids fort vers le poids faible, ce qui ne coûte qu'une
multiplication par 2 et une addition par bit.

**Rédaction.**

`def bit_to_int(bit_lst):`
`n = len(bit_lst)`
`val = 0`
`for i in range(n):`
```
val = 2 * val + bit_lst[n - 1 - i]
return val
```

L'invariant est le suivant : après le tour d'indice $i$, `val` vaut $\sum_{j=0}^{i} n_{n-1-j} 2^{i-j}$, c'est-à-dire l'entier
codé par les $i + 1$ bits de poids les plus forts. À la sortie ( $i = n - 1$), `val` $= \sum_{j=0}^{n-1} n_{j}2^{j}$, la valeur
cherchée. La boucle fait $n$ tours à coût constant : la complexité est bien linéaire en la taille de la
liste. On vérifie sur l'exemple de l'énoncé : `bit_to_int([0,1,0,1,0,1])` $= 42$, et `bit_to_int([])`
$= 0$.
$\square$

**Commentaire du correcteur.** L'écriture spontanée `sum(bit_lst[i] * 2**i for i in`
`range(n))` est fausse au regard de l'énoncé : outre qu'elle utilise une construction absente de
la liste limitative de l'annexe Python, le calcul de $2^{i}$ n'est pas à coût constant sur des entiers
multi-précision, si bien que la complexité annoncée n'est plus linéaire. Le second piège est le sens
de lecture : la liste est donnée poids faibles en tête, et Horner exige de commencer par le poids
fort, d'où l'indice `n-1-i`. Enfin, le cas de la liste vide doit rendre $0$; le code ci-dessus le fait sans
traitement particulier, ce dont on se servira à la Q11.

**Question 3**

**Stratégie.** La question demande une description en français, sans code : on décrit l'addition
posée en colonnes, qui est l'algorithme scolaire transposé en base 2, et on précise l'ordre de parcours
et le sort de la retenue finale.
**Rédaction.** On additionne les deux listes chiffre à chiffre, en partant des poids faibles, c'està-dire du début des listes (indice 0), et en propageant une retenue. On maintient une variable de
retenue, initialisée à $0$. À l'étape $i$, on forme la somme $s = u_{i} +v_{i} +r$, où $r$ est la retenue courante :
cette somme vaut $0$, $1$, $2$ ou $3$. Le chiffre de rang $i$ du résultat est alors $s mod 2$ et la nouvelle retenue
est $s \div 2$ (division entière), qui vaut $0$ ou $1$. On avance ainsi jusqu'à épuisement des deux listes; si
les listes n'ont pas la même longueur, on complète la plus courte par des zéros en fin de liste, ce qui
ne change pas la valeur représentée (poids faibles en tête). Enfin, si la retenue vaut encore $1$ après
le dernier rang, on ajoute un chiffre $1$ en fin de liste : la somme de deux entiers de $k$ bits tient sur
$k + 1$ bits. Chaque rang est traité en temps constant, donc l'algorithme est linéaire en la taille des
listes.
$\square$

**Commentaire du correcteur.** Ce qui est évalué ici n'est pas l'idée (tout le monde sait poser
une addition) mais la précision : dire dans quel sens on parcourt la liste, donner explicitement les
formules $s mod 2$ et $s \div 2$, et surtout ne pas oublier la retenue sortante, qui est l'unique raison
pour laquelle le résultat peut être plus long que les arguments. Une description qui s'arrête à « on
additionne les bits deux à deux avec une retenue » est incomplète.

**Question 4**

**Stratégie.** On traduit littéralement la Q3, en supposant comme l'énoncé y autorise que les deux
listes ont la même longueur. L'interdiction de passer par les entiers Python impose de ne manipuler
que les chiffres.

**Rédaction.**
```
def sum_bits(b_lst_1, b_lst_2):
n = len(b_lst_1)
res = []
retenue = 0
for i in range(n):
s = b_lst_1[i] + b_lst_2[i] + retenue
res.append(s % 2)
retenue = s // 2
```

`if retenue == 1:`
`res.append(1)`
`return res`

Correction : notons $u = \sum_{i<n} u_{i}2^{i}$ et $v = \sum_{i<n} v_{i}2^{i}$. On montre par récurrence sur $i$ l'invariant :
a $\bigl($ près le tour $i,_{j}\bigr)$ la liste `res` cod $e_{i+}l_{1}$ es $i + 1$ bits de poids faibles de $u + v$ et l'on $a_{j}\sum_{j\leq i}(_{n}u_{j} + v_{j})2^{j} =$
$\sum_{j\leq i}$ `res` $[j]2 +$ `retenue` $\cdot 2$ . À la sortie de boucle, $u + v = \sum_{j<n}$ `res` $[j]2 + r 2$ ; le dernier
`append` ajoute le chiffre $r \in \{0,1\}$ de rang $n$, de sorte que `res` code exactement $u + v$. La fonction
construit bien une nouvelle liste et ne modifie pas ses arguments. Elle est linéaire en $n$.
$\square$

**Commentaire du correcteur.** Trois fautes classiques : additionner sans retenue (le code «
marche » sur des exemples où aucune retenue ne se propage, et devient faux dès $1 + 1$); oublier la
retenue finale, ce qui donne `sum_bits` $([1],[1]) = [0]$, soit $1 + 1 = 0$; et modifier l'un des arguments
par `append` au lieu de construire une liste neuve, ce que l'énoncé interdit explicitement pour les
fonctions suivantes et qu'on s'impose dès ici. Noter enfin que `s % 2` et `s // 2` sont légitimes : les
opérandes sont positifs, seul cas au programme.

**Question 5**

**Stratégie.** Compléter sans changer la valeur, c'est ajouter des zéros de poids forts, donc en fin
de liste. L'énoncé impose une vérification qui interrompt le programme : c'est exactement le rôle
d' `assert`, au programme de tronc commun.

**Rédaction.**
```
def complement(lst_bits, size):
assert size >= len(lst_bits)
return lst_bits + [0] * (size - len(lst_bits))
```
L'entier codé est inchangé : les chiffres ajoutés sont d'indices $\ell,...,$ `size` $- 1$ (où $\ell$ est la longueur
initiale) et valent $0$, donc la somme $\sum_{i} n_{i}2^{i}$ n'est pas modifiée. L'opérateur `+` sur les listes construit
une liste neuve : l'argument n'est pas modifié. Coût : $O($ `size`$)$.
$\square$

**Commentaire du correcteur.** Le point à ne pas manquer est le sens du complètement :
ajouter les zéros en tête ( `[0]*k + lst_bits`) multiplierait la valeur par $2^{k}$, puisque les poids faibles
sont en début de liste — c'est d'ailleurs l'opération de la Q10, qu'il ne faut surtout pas confondre
avec celle-ci. Second point, plus subtil : écrire `assert size > len(lst_bits)` (inégalité stricte)
rendrait la fonction inutilisable dans le code de la Q11, où `complement(lst1, n)` est appelée avec
l $n$ a $=$ bo $m$ nn $a$ e $x($ l $\vert$ e $l$ c $s$ t $tu_{1}\vert$ r$,$ e $\vert ls$ d $te_{2}\vert$ «$)$, sduopnécriaeuverc»égicail.itEénpfionu,rl'la'unnneexdeesdudepurxoglirsatmesmaeu nm'aouintos.riLse'in `a` é `s` g `s` a `e` l `r` it `t` é qlauregesaensts

message.

**Question 6**

**Stratégie.** L'indication de l'énoncé donne l'algorithme : si $n = \sum_{i=0}^{k} n_{i}2^{i}$, alors $n mod 2 = n_{0}$
et $n \div 2 = \sum_{i=0}^{k-1} n_{i+1}2^{i}$. On extrait donc les chiffres un à un, du poids faible vers le poids fort,
c'est-à-dire dans l'ordre même où on doit les ranger dans la liste.
**Rédaction.** Écrivons $n = \sum_{i=0}^{k} n_{i}2^{i}$ avec $n_{i} \in \{0,1\}$. Alors $n = n_{0}+2\sum_{i=1}^{k} n_{i}2^{i-1}$, où la somme
est un entier; comme $n_{0} \in \{0,1\}$, l'unicité de la division euclidienne par 2 donne $n_{0} = n mod 2$ et
$n \div 2 = \sum_{i=1}^{k} n_{i}2^{i-1}$, dont les chiffres sont $n_{1},n_{2},...$ : une division entière par 2 « décale » la
décomposition d'un cran vers les poids faibles. D'où la boucle :

`def int_to_bit(n):`
`if n == 0:`
`return [0]`
`lst = []`
`while n > 0:`
`lst.append(n % 2)`
`n = n // 2`
`return lst`

Terminaison : la suite des valeurs de `n` est strictement décroissante dans $\mathbb{N}$ tant que $n > 0$ (car
$n\div2 < n$ dès que $n \geq 1$), donc la boucle s'arrête; elle fait $\lfloor log_{2} n\rfloor+1$ tours, ce qui est linéaire en la
taille de l'écriture binaire du résultat. Le cas $n = 0$ est traité à part pour renvoyer `[0]` plutôt que la
liste vide (les deux codent l'entier $0$; on choisit ici la liste à un chiffre, conforme à la décomposition
avec $k = 0$).
$\square$

**Commentaire du correcteur.** Le piège est le cas $n = 0$ : sans le test initial, la boucle `while`
ne s'exécute pas et la fonction renvoie `[]`. Ce n'est pas absurde (la somme vide vaut $0$), mais il
faut avoir tranché explicitement, sous peine d'incohérence avec le reste du programme. Deuxième
piège : construire la liste dans le mauvais ordre, en insérant chaque chiffre en tête — outre le coût, on
obtiendrait la convention inverse de celle de l'énoncé. Ici `append` range naturellement $n_{0}$ en premier,
ce qui est exactement la convention demandée.

$d_{u} = \sum_{i<k/2} u_{i}b^{i} f_{u} = \sum_{i<k/2} u_{i+k/2} b^{i}$

$u_{0} u_{1} u_{2} u_{3} u_{4} u_{5} u_{6} u_{7}$

0 1 2 3 4 5 6 7

indice dans la liste (poids croissants de gauche à droite)

$u = d_{u} + b^{k/2}f_{u}$ ( $k = 8$ sur la figure)

**Figure 1** – Découpage d'une liste de bits en poids faibles $d_{u}$ et poids forts $f_{u}$ : la liste étant rangée
poids faibles en tête, $d_{u}$ est le préfixe `lst[0:k/2]` et $f_{u}$ le suffixe `lst[k/2:]`, affecté du facteur $b^{k/2}$.

**Question 7**

**Stratégie.** L'énoncé décompose l'algorithme en quatre étapes : les étapes a, c, d sont linéaires,
l'étape b consiste en 4 appels récursifs sur des listes de taille $k/2$. On écrit l'équation de récurrence
correspondante, puis on la résout **à la main** : aucun théorème général de complexité (« master
theorem ») n'étant au programme, on procède par division par $4^{p}$ et télescopage.

**Rédaction. Équation.** Notons $C(k)$ la complexité sur des listes de taille $k$. Les étapes a, c et
d coûtent $O(k)$ : il existe donc $\lambda > 0$ tel que leur coût total soit majoré par $\lambda k$. L'étape b lance 4
multiplications récursives sur des listes de taille $k/2$. D'où, pour $k \geq 2$ :

$C(k) = 4C\bigl(\frac{k}{2}\bigr) + \lambda k, C(1) = c_{0}.$

**Résolution.** On suppose $k = 2^{p}$ et on pose $D_{p} = C(2^{p})/4^{p}$. L'équation devient

$\frac{C(2^{p})}{4^{p}} = \frac{4C(2^{p-1})}{4^{p}} + \frac{\lambda2^{p}}{4^{p}}$ soit $D_{p} = D_{p-1} + \lambda2^{-p}.$

En sommant ces égalités pour $j = 1,...,p$ (télescopage) :

$p$
$D_{p} = D_{0} + \lambda\sum_{j=1}^{-j}2 = c_{0} + \lambda\bigl(1 - 2^{-p}\bigr) \leq c_{0} + \lambda.$

Donc $C(2^{p}) = 4^{p}D_{p} \leq (c_{0} +\lambda)4^{p} = (c_{0} +\lambda)k^{2}$, d'où $C(k) = O(k^{2})$. Réciproquement, en ne gardant
que le terme récursif, $C(2^{p}) \geq 4C(2^{p-1}) \geq \cdot\cdot\cdot \geq 4^{p} C(1) = c_{0}k^{2}$, donc $C(k) = \Omega(k^{2})$.

$C(k) = 4C(k/2) + \Theta(k)$ et $C(k) = \Theta(k^{2}).$

La fonction $C$ étant croissante, l'encadrement se transporte aux tailles quelconques en encadrant $k$
entre deux puissances de 2 consécutives : $2^{p} \leq k < 2^{p+1}$ donne $C(k) \leq C(2^{p+1}) \leq 4(c_{0} +\lambda)k^{2}$. Cette
méthode « diviser pour régner » naïve ne gagne donc rien sur la multiplication posée à l'école, elle
aussi quadratique.
$\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse serait d'invoquer un « théorème maître
» : il est hors programme (le programme d'option précise qu'aucun théorème général de complexité
n'est au programme), et l'invoquer sans le démontrer revient à ne pas répondre. Le calcul par télescopage tient en quatre lignes et doit être écrit. Deux autres écueils : écrire $C(k) = 4C(k/2) + \lambda$
(en oubliant que le recollement est linéaire, pas constant); et conclure à $O(k^{2} log k)$ en majorant
grossièrement la somme $\sum^{-j}2$ par $p$ au lieu de $1$ — c'est ici la convergence de la série géométrique
de raison $1/2$ qui fait que le terme linéaire ne pèse rien. Enfin, la conclusion attendue est qualitative
autant que quantitative : cette version n'apporte aucun gain, ce qui motive la suite.

**Question 8**

**Stratégie.** Il faut compter les produits distincts apparaissant au membre droit de (2), en repérant
que $d_{u} \times d_{v}$ et $f_{u} \times f_{v}$ y figurent deux fois chacun mais ne sont calculés qu'une seule fois.

**Rédaction.** L'égalité (2) s'écrit

$u \times v = \{d_{u}\}\{d\}_{v}+b^{k/2}\Bigl(\{f_{u}\}\{f\}_{v}+d\{_{u}\}\{d\}_{v}-(\{f_{u} - d_{u}\})\{(f_{v} - d_{v}\})\Bigr) + b^{k} f\{_{u}\}\{f\}_{v}.$

$P1 P2 P1 P_{3} P2$

Seuls trois produits distincts y apparaissent : $P_{1} = d_{u}\times d_{v}$, $P_{2} = f_{u}\times f_{v}$ et $P_{3} = (f_{u}-d_{u})\times(f_{v}-d_{v})$.
Les occurrences répétées de $P_{1}$ et $P_{2}$ sont réutilisées, non recalculées. Il faut donc

$3$ multiplications récursives distinctes

portant chacune sur des nombres codés par au plus $k/2$ chiffres (les différences $f_{u}-d_{u}$ et $f_{v}-d_{v}$ sont
de valeur absolue $< b^{k/2}$). Les autres opérations — découpage, deux soustractions et une addition sur
$k/2$ chiffres, décalages par $b^{k/2}$ et $b^{k}$, recollement — restent linéaires en $k$. L'équation de complexité
est donc $\bigl( \bigr)$
$C(k) = 3C \frac{k}{2} + \lambda k.$

(Le mê $m_{p}$ e télesco $p_{p}$ age qu $\bigl($' $e_{l}n_{og_{2}}Q_{3}$ 7 $\bigr)$, avec $D_{p} = C(2^{p})/3^{p}$, donne $D_{p} = c_{0} + \lambda\sum_{j=1}^{p}(2/3)^{j} \leq c_{0} + 2\lambda$,

d'où $C(2 ) = O(3 ) = O k$ , ce que l'énoncé admet.)
$\square$

**Commentaire du correcteur.** Le mot important de la question est « distinctes » : on peut
lire l'égalité (2) comme comportant cinq produits si l'on compte les occurrences, mais l'intérêt de
la formule de Karatsuba est justement de partager $d_{u}d_{v}$ et $f_{u}f_{v}$ entre le terme constant, le terme
médian et le terme de tête. Répondre « 4 » ou « 5 » fait manquer tout le problème. Autre point à

ne pas escamoter : justifier que les trois produits portent bien sur des entiers de $k/2$ chiffres, faute
de quoi l'équation $C(k) = 3C(k/2) + \lambda k$ n'est pas fondée — c'est le cas car $0 \leq d_{u},f_{u} < b^{k/2}$, donc
$\vert f_{u} - d_{u}\vert < b^{k/2}$.

$k k$

$k/2 k/2 k/2 k/2 k/2 k/2 k/2$

$16$ appels de taille $k/4 9$ appels de taille $k/4$
méthode directe : $4^{p}$ feuilles Karatsuba : $3^{p}$ feuilles
$C(k) = \Theta(k^{2}) C(k) = O(k^{log_{2} 3})$

**Figure 2** – Arbres des appels récursifs. Le recollement coûte $\Theta(k)$ à chaque nœud; c'est le nombre
de feuilles, $4^{p} = k^{2}$ contre $3^{p} = k^{log_{2} 3} \simeq k^{1,585}$, qui domine le coût total dans les deux cas.

**Question 9**

**Stratégie.** On lit l'effet de la multiplication par $b^{i}$ sur la décomposition $n = \sum_{j} n_{j}b^{j}$, puis on le
traduit sur la liste, en se rappelant que le rang dans la liste est l'exposant de $b$.
**Rédaction.** Si $n = \sum_{j=0}^{k} n_{j}b^{j}$, alors $b^{i} n = \sum_{j=0}^{k} n_{j}b^{j+i} = \sum_{m=i}^{k+i} n_{m-i}b^{m}$ : les chiffres de $b^{i}n$
sont $0$ pour les rangs $0$ à $i - 1$, puis $n_{0},n_{1},...,n_{k}$ pour les rangs $i$ à $k + i$. Autrement dit, la
multiplication par $b^{i}$ est un décalage de $i$ rangs vers les poids forts : chaque chiffre est déplacé du
rang $j$ au rang $j + i$, et $i$ chiffres nuls apparaissent aux rangs les plus faibles. Sur la représentation
en liste, les poids faibles étant en tête, cela revient à insérer $i$ zéros au début de la liste. Aucune
multiplication n'est effectuée : l'opération est un simple recopiage, de coût $O(k + i)$.
$\square$

**Commentaire du correcteur.** C'est la question qui décide de la Q10 : se tromper de côté
(zéros ajoutés à la fin) donne une fonction `shift` qui ne change pas la valeur — c'est `complement` —
et fait échouer tout le Karatsuba de la Q11. Le réflexe est de revenir à la formule $\sum n_{j}b^{j}$ et de suivre
l'indice, plutôt que de se fier à l'habitude visuelle du « décalage à gauche », qui suppose l'écriture
usuelle poids forts en tête, c'est-à-dire l'ordre inverse de celui de ce sujet.

**Question 10**

**Stratégie.** Traduction directe de la Q9, en construisant une liste neuve.

**Rédaction.**

`def shift(lst_bits, i):`
```
return [0] * i + lst_bits[0:len(lst_bits)]
```
La tranche `lst_bits[0:len(lst_bits)]` produit une copie (superficielle, mais les éléments sont des
entiers) de la liste : l'argument n'est donc pas modifié, et l'opérateur `+` construit encore une liste
neuve. Le chiffre de rang $j$ de la liste renvoyée vaut $0$ si $j < i$ et $n_{j-i}$ sinon : la valeur codée est bien
$b^{i}n$. Coût $O(k + i)$.
$\square$

**Commentaire du correcteur.** La consigne « sans modifier celle passée en argument » est
explicite : une solution utilisant `lst_bits.insert(0,0)` dans une boucle modifierait l'argument (et
coûterait $O(ik)$). Le motif `[0]*i + copie` est à la fois correct, linéaire et non destructif. On peut
aussi écrire `[0]*i + lst_bits` : l'opérateur `+` ne modifie pas ses opérandes, donc la copie explicite
n'est pas indispensable — elle rend seulement l'intention visible.

**Question 11**

**Stratégie.** Les parties A et B sont les cas de base de la récursion : produit de deux listes vides,
puis produit de deux bits. La partie C assemble l'égalité (2) avec exactement trois appels récursifs,
deux décalages et les additions/soustractions admises. On veille à ce que les décalages utilisent
$h = n//2$ et $2h$, et non $n$ : c'est $b^{h}$ qui apparaît dans la décomposition $u = d_{u} + b^{h}f_{u}$ lorsque $n$ est
impair.

**Rédaction.**

`def karatsuba(lst1, lst2):`
`n = max(len(lst1), len(lst2))`
`lst1 = complement(lst1, n)`
`lst2 = complement(lst2, n)`
`if n == 0:`
```
# A : les deux listes sont vides, le produit vaut 0
return []
if n == 1:
# B : produit de deux bits, qui tient sur un bit
return [lst1[0] * lst2[0]]
else:
h = n // 2
d1 = lst1[0:h]
f1 = lst1[h:]
d2 = lst2[0:h]
f2 = lst2[h:]
# C : les trois produits recursifs de l'egalite (2)
p_dd = karatsuba(d1, d2)
p_ff = karatsuba(f1, f2)
p_mid = karatsuba(sub_bit_lst(f1, d1), sub_bit_lst(f2, d2))
# terme median : f_u f_v + d_u d_v - (f_u - d_u)(f_v - d_v)
m = sub_bit_lst(sum_bit_lst(p_ff, p_dd), p_mid)
return sum_bit_lst(sum_bit_lst(p_dd, shift(m, h)),
shift(p_ff, 2 * h))
```
Correction. Avec $h = n//2$, on a $u = d_{1} + b^{h}f_{1}$ et $v = d_{2} + b^{h}f_{2}$ où $d_{1},d_{2}$ sont les $h$ chiffres de poids
faibles et $f_{1},f_{2}$ les $n - h$ chiffres restants. L'égalité (2), écrite avec l'exposant $h$, donne

$u \times v = P_{1} + b^{h}\bigl(P_{2} + P_{1} - P_{3}\bigr) + b^{2h}P_{2},$

qui est exactement la valeur renvoyée : `p_dd` $= P_{1}$, `p_ff` $= P_{2}$, `p_mid` $= P_{3}$, `m` $= P_{2} + P_{1} - P_{3}$, puis
`shift(m, h)` et `shift(p_ff, 2*h)` réalisent les multiplications par $b^{h}$ et $b^{2h}$.

Terminaison. Pour $n \geq 2$, $h = n//2$ vérifie $1 \leq h \leq n - 1$ et $1 \leq n - h \leq n - 1$ : les trois appels
récursifs portent sur des listes strictement plus courtes, et le paramètre $n$ décroît strictement dans
$\mathbb{N}$.

**Remarque.** Les listes de bits ne codent que des entiers positifs, alors que $f_{u} -d_{u}$ et $f_{v} -d_{v}$ peuvent
être négatifs. La fonction `sub_bit_lst` admise par l'énoncé doit donc être comprise comme opérant
sur des valeurs signées. Si l'on veut n'employer que des listes d'entiers positifs, il suffit de traiter les
sol'inagpnlp'easejloàruéptceaursrtisni:foosnun—rccaeplscuuvilsaeqleu $\vert$ u $fe^{u}$ r $($ s$-f$ ab $d-s^{u}$ o $\vert d$ luete$)$ s $(\vert$, $ffe^{v}$ t$--$ l' $d$ o $dn^{v})\vert$ s $=$ (oeun $\pm$ stc $\vert$ r $f$ oamit$-$ p $P$ a $d_{3}$ ras $\vert$ ni $\vert$ t $f$ leds$-$'daeb $d$ uox $\vert$ r.ddLileffesénrodemenucbxersenodonm'tabplerpeemsl)sê,mroéencusliragsnnifcese,,

$u u v v u u v v$
donc la complexité, est inchangé. Les deux versions ont été exécutées et testées sur des couples
d'entiers tirés au hasard jusqu'à $2^{12}$, ainsi que sur $123456789\times987654321 = 121932631112635269$.

$\square$

**Commentaire du correcteur.** Quatre pièges se cumulent dans cette question terminale. (i)
La partie A doit contenir un `return` : sans lui, le cas $n = 0$ tomberait dans le `else` (les deux `if`
ne sont pas chaînés par un `elif`) avec $h = 0$, donc dans une récursion infinie. (ii) Le décalage du
terme de tête est $2h$, et non $n$ : les deux coïncident si $n$ est pair, mais l'énoncé n'a garanti la parité
qu'« quitte à compléter », et le code fourni ne la garantit pas. (iii) Il faut trois appels récursifs et
trois seulement; en écrire quatre (en recalculant $d_{u}d_{v}$ pour le terme médian) annule tout le bénéfice
démontré en Q8. (iv) Le cas $n = 1$ renvoie une liste d'un bit, pas un entier : le produit de deux bits
vaut $0$ ou $1$, il n'y a jamais de retenue.
## Problème 2 — Ensembles de mots implémentés par tries

**Question 12**

**Stratégie.** Question de cours : le programme d'option cite explicitement deux implémentations
du type abstrait « dictionnaire », l'une immuable, l'autre mutable. On les nomme et on donne pour
chacune le coût des opérations, ce qui montre qu'on les distingue.
**Rédaction.** Un dictionnaire est une structure de données abstraite associant une valeur à une
clé, munie des opérations d'ajout, de suppression, de recherche et de test de présence. Deux implémentations sont au programme :
— l' **arbre binaire de recherche** (implémentation immuable) : les couples (clé, valeur) sont rangés
aux nœuds selon l'ordre des clés, chaque opération descend une branche et coûte $O(h)$ où $h$ est
la hauteur de l'arbre;

— la **table de hachage** (implémentation mutable) : la clé est envoyée par une fonction de hachage
sur un indice de tableau, ce qui donne un coût moyen $O(1)$ par opération, au prix d'un coût dans
le pire cas linéaire en cas de collisions nombreuses.
$\square$

**Commentaire du correcteur.** La question dit « au programme » : citer un tableau de couples
ou une liste d'association (corrects mais de coût linéaire) est acceptable comme troisième exemple,
jamais comme réponse principale. Attention aussi à ne pas confondre la structure abstraite (le dictionnaire) et ses implémentations : répondre « le dictionnaire Python et le module Hashtbl » ne
répond pas à la question, ce sont deux fois la même implémentation vue en boîte noire.

**Question 13**

**Stratégie.** Un ensemble n'est qu'un dictionnaire dont on ignore les valeurs : on prend les mots
pour clés. Il faut le dire, et préciser le coût du test d'appartenance.
**Rédaction.** On stocke chaque mot de l'ensemble comme une clé du dictionnaire, la valeur
associée étant arbitraire et sans signification (par exemple le booléen `true`, ou n'importe quelle
constante). Tester si un mot appartient à l'ensemble revient alors à tester la présence de la clé
correspondante dans le dictionnaire. Avec une table de hachage, ce test coûte le calcul du haché
dcleouxûitcmoeogstrt,apsinohdiitqéup $O$ ee $($,n $\vert$ id $m$ lac $\vert$ n$)$ otûotdùeu $\vert Om$ n $($ o $\vert h$ m$)$ esbctroemladpelaornmagiosutoesnusrstdodecukmémso.otstA,,vspeoucitisu $O$ nu $($ n $\vert$ a $m$ erb $\vert$ cr $l$ o $o$ em $g$ bp $n$ ian$)$ rapairoiseuorndueennreacmrhboeryrecehénqenuesiul $O$ irb $($ rl $1$ é'o$)$ dr:derl $n$ ee

mots.
$\square$

**Commentaire du correcteur.** Le point demandé est bien l'usage d'un dictionnaire comme
ensemble : les valeurs ne servent à rien, seule la présence de la clé compte. Deux imprécisions à
éviter : annoncer un coût $O(1)$ sans mentionner que le hachage doit lire le mot entier (donc $O(\vert m\vert)$);

et oublier que ce coût moyen suppose une bonne fonction de hachage. On peut ajouter, ce qui prépare
la suite du problème, que cette solution ne permet pas l'auto-complétion : elle ne sait pas répondre
« existe-t-il un mot commençant par ce préfixe? », alors que le trie le fera en descendant simplement
le long du préfixe.

**Question 14**

**Stratégie.** On construit le trie par insertions successives : chaque mot est un chemin depuis la
racine, les préfixes communs sont partagés, et seul le dernier nœud du chemin porte `true`. Les trois
mots en, bot et routier n'ayant aucune lettre initiale commune, la racine a trois enfants.
**Rédaction.** Les préfixes communs sont : en $\prec$ entier ; bot $\prec$ bottier, bottine (préfixe commun
botti); routier, routine (préfixe commun routi). Le trie a donc trois branches issues de la racine, et
deux bifurcations, après botti et après routi. Il comporte $25$ nœuds et sa hauteur vaut $7$ (longueur du
plus long mot). Les nœuds étiquetés `true` sont exactement au nombre de $7$, un par mot de l'ensemble.

`false`
e b r
`false false false`
n o o
`true false false`
t t u
`false true false`
i t t
`false false false`
e i i
`false false false`
r e n e n
`true false false false false`
r e r e
`true true true true`
**Figure 3** – Trie de l'ensemble {en, entier, bot, bottier, bottine, routier, routine} : $25$ nœuds, hauteur
$7$, sept nœuds `true` (un par mot). Les enfants vides ne sont pas représentés.

$\square$

**Commentaire du correcteur.** Trois vérifications avant de rendre le dessin : le nœud atteint
après en porte `true` et possède un enfant (en est un mot et un préfixe strict de entier) — il en
va de même pour bot ; les mots ne sont marqués qu'au dernier nœud du chemin; et les préfixes
communs sont partagés, sinon on dessine sept chemins disjoints, ce qui n'est plus un trie. Le point
que la question prépare est visible sur le dessin : les fragments -ier et -ine apparaissent trois fois
(sous ent, botti, routi) — c'est l'objet de la Q24.

**Question 15**

**Stratégie.** Une chaîne OCaml est indicée mais immuable, une liste se construit par `::` en tête.
On écrit donc une fonction auxiliaire récursive parcourant les indices croissants, qui construit la liste
depuis la fin : `aux i` renvoie la liste des caractères d'indices $i,i + 1,...$

**Rédaction.**

`let string_to_list s =`
`let n = String.length s in`

```
(* aux i renvoie la liste des caracteres de s d'indices i, i+1, ..., n-1 *)
let rec aux i =
if i >= n then []
else s.[i] :: aux (i + 1)
in
aux 0
```
Correction. On montre par récurrence descendante sur $i$ que `aux i` s'évalue en la liste
$[s_{i};s_{i+1};...;s_{n-1}]$ : c'est vrai pour $i = n$ (liste vide), et si c'est vrai au rang $i + 1$, alors `aux`
```
i` vaut $s_{i}$ suivi de cette liste. En particulier `aux 0` vaut $[s_{0};...;s_{n-1}]$, et `string_to_list "lettre"
```
s'évalue en `['l'; 'e'; 't'; 't'; 'r'; 'e']`.
Complexité. `String.length` est en $O(1)$ et n'est évaluée qu'une seule fois (elle est sortie de la
récursion); chaque appel de `aux` effectue une comparaison d'entiers, un accès `s.[i]` et une construction ::, toutes en $O(1)$; il y a exactement $n + 1$ appels (pour $i = 0,...,n$). Le coût total est donc
$O(n)$ où $n = \vert s\vert$.
$\square$

**Commentaire du correcteur.** La complexité est demandée et doit être justifiée : c'est le seul
endroit du problème où l'énoncé l'exige. Deux écritures naturelles échouent. La première ajoute le
caractère en fin de liste, `aux (i+1) @ [s.[i]]` : d'une part l'ordre obtenu est celui de la chaîne renversée, d'autre part l'opérateur @ est linéaire en la longueur de son premier argument, d'où un coût
total quadratique. La seconde recopie une sous-chaîne à chaque appel ( `String.sub`) : chaque copie
étant linéaire, le coût est là encore quadratique. On peut en revanche parcourir les indices en décroissant avec un accumulateur, aux (i-1) (s.[i] :: acc) en partant de $i = n - 1$ : cette version-là
est correcte et linéaire. Enfin, si l'on écrit une fonction auxiliaire, l'énoncé demande d'expliquer son
rôle : la ligne de commentaire ci-dessus suffit.

**Question 16**

**Stratégie.** « Le trie vide ayant le moins de nœuds possible » : le type `trie` n'a pas de constructeur
d'arbre vide, tout trie a donc au moins un nœud. Le plus petit est la racine seule, sans enfant, ne
contenant aucun mot — donc marquée `false`.

**Rédaction.**
```
let empty_trie () = Node (false, [])
```
Cette valeur est bien de type `unit -> trie`. L'ensemble de mots qu'elle représente est vide : la
racine porte `false`, donc le mot vide n'y est pas, et il n'existe aucun autre chemin.
$\square$

**Commentaire du correcteur.** Deux confusions possibles. Écrire `let empty_trie = Node`
`(false, [])` donne une valeur de type `trie`, pas la fonction de type `unit -> trie` demandée.
Écrire `Node (true, [])` donnerait le trie contenant le mot vide, qui n'est pas le trie vide. Enfin, le
type ne comportant qu'un constructeur, il n'y a pas de « trie vide » à zéro nœud : c'est justement
pourquoi l'énoncé précise « ayant le moins de nœuds possible ».

**Question 17**

**Stratégie.** Récursion sur la liste. La liste étant supposée non vide, le cas de base est la liste à
un élément; on conserve tout de même le cas `[]` pour que le filtrage soit exhaustif, en y levant une
exception.

**Rédaction.**

`let rec max_list lst =`
`match lst with`
```
| [] -> failwith "max_list : liste vide"
| [x] -> x
| x :: reste ->
let m = max_list reste in
if x > m then x else m
```
Correction, par récurrence sur la longueur $\ell \geq 1$ de la liste : si $\ell = 1$, la fonction renvoie l'unique
élément, qui est bien le maximum. Si $\ell \geq 2$, l'appel récursif porte sur une liste non vide de longueur
$\ell - 1$ et renvoie, par hypothèse de récurrence, le maximum $m$ de `reste`; le maximum de la liste
entière est $max(x,m)$, c'est-à-dire la valeur renvoyée. Coût : un appel par élément, donc $O(\ell)$.
$\square$

**Commentaire du correcteur.** Le motif à trois cas est ce que l'on attend : le cas `[x]` sert de
base, et le cas `[]` rend le filtrage exhaustif (OCaml émet sinon un avertissement de non-exhaustivité,
et le programme échouerait sur une liste vide sans message clair). Erreur d'efficacité fréquente : écrire
`if x > max_list reste then x else max_list reste`, ce qui évalue deux fois l'appel récursif et
rend la fonction exponentielle; le `let m = ... in` l'évite. On n'utilise pas la fonction `max` d'OCaml,
absente de la liste limitative de l'annexe, mais la comparaison `>` sur les entiers, qui y figure.

**Question 18**

**Stratégie.** Récursion structurelle sur la liste; l'ordre est conservé en plaçant `f x` en tête du
résultat de l'appel récursif.

**Rédaction.**

`let rec list_map f lst =`
`match lst with`
`| [] -> []`
```
| x :: reste -> f x :: list_map f reste
```
La fonction a bien le type `('a -> 'b) -> 'a list -> 'b list`. Une récurrence immédiate sur la
longueur de la liste montre que `list_map f [` $x_{1}$`; ...;` $x_{n}$`]` s'évalue en `[f` $x_{1}$`; ...; f` $x_{n}$`]`, dans
le même ordre. Coût : $n$ appels de `f` et $n$ constructions `::`, soit $O(n)$ opérations en plus du coût des
appels de `f`.
$\square$

**Commentaire du correcteur.** La seule vraie difficulté est de ne pas inverser l'ordre : une
version « accumulatrice » naïve qui empile les images produit la liste renversée. L'énoncé interdisant
`List.map`, il faut évidemment ne pas l'utiliser non plus de façon déguisée. Noter que `f` n'est appelée
qu'une fois par élément.

**Question 19**

**Stratégie.** La hauteur d'un arbre est la longueur (en nombre d'arêtes) du plus long chemin de
la racine à une feuille : un arbre réduit à un nœud est de hauteur $0$. Pour un trie, on prend donc $0$
si le nœud n'a pas d'enfant, et $1$ de plus que la plus grande des hauteurs des sous-arbres sinon —
d'où l'emploi de `list_map` pour obtenir la liste des hauteurs des enfants, puis de `max_list`.

**Rédaction.**

`let rec height t =`
`match t with`

`| Node (_, []) -> 0`
`| Node (_, enfants) ->`
```
1 + max_list (list_map (fun (_, fils) -> height fils) enfants)
```
Correction, par induction structurelle sur le trie. Si le nœud n'a pas d'enfant, c'est une feuille et sa
hauteur est $0$. Sinon, notons $t_{1},...,t_{p}$ ses sous-arbres ( $p \geq 1$) : tout chemin de la racine à une feuille
traverse une arête vers un $t_{j}$ puis un chemin de la racine de $t_{j}$ à une feuille, donc la hauteur vaut
$1 + max_{j} hauteur(t_{j})$. Par hypothèse d'induction, `height` calcule les $hauteur(t_{j})$; la liste passée à
`max_list` est non vide puisque $p \geq 1$, son appel est donc licite. Sur le trie de la Q14, `height` vaut $7$.
$\square$

**Commentaire du correcteur.** Il faut annoncer la convention choisie : avec « hauteur = nombre
d'arêtes », un nœud isolé est de hauteur $0$ (c'est la convention du programme, qui attribue la hauteur
$-1$ à l'arbre binaire vide); avec « hauteur = nombre de nœuds », tout est décalé de $1$. Les deux se
défendent, l'incohérence ne se défend pas. Piège technique : appeler `max_list` sur la liste vide dans
le cas de la feuille — d'où le premier motif `Node (_, [])`, qui doit être placé avant le cas général,
l'ordre des motifs étant signifiant.

**Question 20**

**Stratégie.** Le nombre de nœuds d'un arbre vaut $1$ (la racine) plus la somme des tailles des sousarbres. On a besoin de parcourir la liste des enfants : on écrit une fonction mutuellement récursive,
ce qui évite tout appel à une fonction de bibliothèque.

**Rédaction.**

`let rec size t =`
`match t with`
```
| Node (_, enfants) -> 1 + size_list enfants
and size_list enfants =
match enfants with
| [] -> 0
| (_, fils) :: reste -> size fils + size_list reste
```
Correction par induction structurelle : `size_list` calcule la somme des tailles des sous-arbres de la
liste (récurrence immédiate sur sa longueur), et `size` ajoute $1$ pour la racine. Comme chaque nœud
est visité exactement une fois, la complexité est linéaire en le nombre de nœuds. Sur le trie de la
Q14, `size` vaut $25$; sur celui de la figure 1 de l'énoncé, $14$.
$\square$

**Commentaire du correcteur.** L'avertissement de l'énoncé (« il ne s'agit pas du nombre de
mots ») vise l'erreur consistant à ne compter que les nœuds `true` : ici le booléen ne joue aucun
rôle, d'où le motif `_`. La récursion croisée `let rec ... and ...` est au programme; on peut aussi
employer `List.fold_left`, mais cette fonction ne figure pas dans la liste limitative de l'annexe
OCaml, contrairement à `map` ou `iter` — mieux vaut l'éviter.

**Question 21**

**Stratégie.** On lit les trois motifs. Les deux premiers traitent un nœud sans enfant et renvoient
$1$ ou $0$ selon son booléen; le troisième « défile » les enfants un à un en conservant le booléen $b$ du
nœud courant, de sorte que ce booléen finit par être compté exactement une fois, au moment où la
liste d'enfants est épuisée.

**Rédaction.** Montrons par induction structurelle que, pour tout trie $t =$ `Node` $(b,[(c_{1},t_{1});...;(c_{p},t_{p})])$,

$f(t) = 1_{b=true} + \sum_{j=1}^{p}f(t_{j}).$

SS $b$ iifi $pp$ xé $=\geq$) $01$ fo,,ullerenstidrtoeliuasxièfomprrmeemmulioeetraisfnmdnooonntincféseed $f$.o $($ n $t)$ n $=$ ent $f(ft(_{1}t\right)+=f1($ `N` s `o` i `d` $b$ `e` v $($ a $b$ u$,[$ t $(ct_{2}$ `r`$,$ `u` $te_{2})$ e$;$ t$..0.]$ s$)$ i$)$ n,oent :unlaefroércmuurrleenecset svuérrifi $p$ é(eà.

Cette relation caractérise le nombre de nœuds portant `true` : la fonction ajoute $1$ pour la racine
si elle est marquée, puis somme sur les sous-arbres. Or, dans un trie, le chemin qui mène de la racine
à un nœud donné est unique et l'étiquette de ce chemin est un mot; les nœuds marqués `true` sont
donc en bijection avec les mots de l'ensemble représenté. Ainsi

$f$ calcule le nombre de mots contenus dans le trie.

Vérification sur la figure 1 de l'énoncé : $f$ y vaut $4$, soit le cardinal de {le, lettre, lettrine, liste}; sur
le trie de la Q14, $f$ vaut $7$.
$\square$

**Commentaire du correcteur.** Le point délicat, et c'est là que la question devient discriminante,
est le rôle du booléen dans le troisième motif : `f (Node (b, tail))` reconduit $b$ à chaque étape. On
pourrait craindre que $b$ soit compté $p$ fois; il n'en est rien, car il n'est effectivement examiné qu'au
moment où la liste d'enfants devient vide, donc une seule fois par nœud. Répondre « $f$ compte les
feuilles » est faux : dans la figure 1, le nœud du mot le porte `true` et a un enfant, tandis qu'aucune
feuille non marquée n'existe — mais le raisonnement, lui, ne repose pas sur les feuilles. Répondre «
$f$ compte les nœuds » est faux aussi (ce serait la Q20). La réponse attendue nomme la grandeur (le
nombre de mots) et justifie par la relation de récurrence.

**Question 22**

**Stratégie.** On descend le trie en consommant le mot lettre à lettre. Quand le mot est épuisé, la
réponse est le booléen du nœud atteint; sinon, on cherche l'enfant étiqueté par la première lettre —
s'il n'existe pas, le mot n'est pas dans le trie. La recherche dans la liste des enfants se fait par une
fonction mutuellement récursive.

**Rédaction.**

`let rec is_in_trie mot t =`
`match mot, t with`
`| [], Node (b, _) -> b`
```
| c :: reste, Node (_, enfants) -> is_in_children c reste enfants
and is_in_children c reste enfants =
match enfants with
| [] -> false
| (l, fils) :: suite ->
if l = c then is_in_trie reste fils
else is_in_children c reste suite
```
Correction par récurrence sur la longueur du mot. Si le mot est vide, il appartient au trie si et
seulement si la racine porte `true` : c'est la définition, et c'est ce que renvoie la fonction. Sinon, le
mot $c \cdot w$ appartient au trie si et seulement si la racine a un enfant étiqueté $c$ et si $w$ appartient
à ce sous-arbre; `is_in_children` parcourt la liste des enfants et renvoie `false` si aucune étiquette
ne vaut $c$, ce qui est correct puisque les enfants absents de la liste sont les enfants vides. Coût : au
pcolumsp $\vert$ a $m$ ra $\vert$ idsoesncsendteecs,arcahcatcèurnese. parcourant une liste d'enfants de longueur au plus $\vert\Sigma\vert$, soit $O(\vert m\vert \cdot \vert\Sigma\vert)$

$\square$

**Commentaire du correcteur.** L'erreur de fond consiste à renvoyer `true` dès que le chemin
existe : le mot let de la figure 1 est un chemin valide mais n'est pas dans le trie, puisque le nœud
atteint porte `false`. C'est tout le sens du booléen. Deux erreurs de forme : oublier le cas de la liste
d'enfants vide (filtrage non exhaustif), et écrire un `match` imbriqué sans parenthèses ni `begin ...`
`end`, auquel cas les motifs du `match` interne « absorbent » ceux du `match` externe — la récursion
croisée employée ici évite complètement ce piège.

**Question 23**

**Stratégie.** Même descente qu'en Q22, mais on reconstruit le trie au retour : la structure étant
immuable, ajouter un mot revient à recopier le chemin emprunté en remplaçant le sous-arbre modifié.
Quand la lettre cherchée n'a pas d'enfant, on crée la branche manquante à partir d'un trie vide.

**Rédaction.**

`let rec add_to_trie mot t =`
`match mot, t with`
```
| [], Node (_, enfants) -> Node (true, enfants)
| c :: reste, Node (b, enfants) -> Node (b, add_children c reste enfants)
and add_children c reste enfants =
match enfants with
| [] -> [(c, add_to_trie reste (Node (false, [])))]
| (l, fils) :: suite ->
if l = c then (l, add_to_trie reste fils) :: suite
else (l, fils) :: add_children c reste suite
```
Correction. Par récurrence sur la longueur du mot. Mot vide : on marque la racine `true` en conservant
ses enfants, donc on ajoute le mot vide sans retirer aucun autre mot. Mot $c \cdot w$ : si un enfant est
étiqueté $c$, on le remplace par le résultat de l'ajout de $w$ dans ce sous-arbre, les autres enfants et
le booléen $b$ étant conservés; si aucun ne l'est, on ajoute en fin de liste le couple $(c,T)$ où $T$ est
le trie obtenu en ajoutant $w$ au trie vide, c'est-à-dire la branche linéaire étiquetée par $w$ terminée
par `true`. Dans les deux cas, l'ensemble des mots du trie renvoyé est celui du trie initial augmenté
du mot ajouté. La fonction ne modifie rien : elle renvoie une nouvelle valeur, les sous-arbres non
concernés étant partagés avec l'ancienne. Coût : $O(\vert m\vert \cdot \vert\Sigma\vert)$.

Vérification. En partant de `empty_trie ()` et en ajoutant successivement les sept mots de la
Q14, on obtient bien un trie de taille $25$, de hauteur $7$, contenant $7$ mots (transcription exécutée et
testée : les sept mots sont reconnus par `is_in_trie`, et e, ent, bo, rout ne le sont pas).
$\square$

**Commentaire du correcteur.** Le piège majeur est de perdre des mots : renvoyer `Node (true,`
`[])` dans le premier cas effacerait tous les mots ayant le mot ajouté pour préfixe strict (ajouter bot
détruirait bottier et bottine); de même, remplacer toute la liste d'enfants au lieu d'y substituer un
seul couple détruirait les frères. Second piège : réinsérer le mot à côté d'une branche existante au
lieu de la suivre, ce qui donne deux enfants portant la même lettre — la structure n'est alors plus
un trie. Enfin, l'ajout d'un mot déjà présent doit être neutre : c'est bien le cas ici.

**Question 24**

**Stratégie.** On compare ce que le trie factorise et ce qu'il ne factorise pas, en s'appuyant sur le
dessin de la Q14.
**Rédaction.** Un trie partage les préfixes communs, mais jamais les suffixes. Sur le trie de la
Q14, les deux sous-arbres suspendus aux nœuds atteints par botti et par routi sont identiques : tous

deux représentent l'ensemble de suffixes {er, ne} avec le même marquage. Ils sont pourtant stockés
deux fois, soit huit nœuds au lieu de quatre; le fragment -ier apparaît même une troisième fois,
sous ent. Plus généralement, la taille d'un trie est de l'ordre du nombre total de lettres des mots,
diminué des seuls préfixes communs : pour un ensemble de mots partageant beaucoup de terminaisons
(marques du pluriel, suffixes de conjugaison, familles -ier/-ine), la redondance est massive alors que
l'information est la même. C'est un gaspillage de mémoire, et non de temps : les opérations de
recherche restent en $O(\vert m\vert)$.
$\square$

**Commentaire du correcteur.** La question porte sur la taille de la structure; répondre « les
recherches sont lentes » est hors sujet, le trie est au contraire optimal en temps. Il faut nommer le
phénomène (duplication de sous-arbres identiques, c'est-à-dire de suffixes communs) et l'illustrer sur
l'exemple de la Q14, qui a été fabriqué exactement pour cela — d'où les deux couples bottier/bottine
et routier/routine. C'est aussi la question qui motive tout le reste du problème.

**Question 25**

**Stratégie.** On met en correspondance les cinq composants d'un automate fini avec les éléments
du trie, en vérifiant que le langage reconnu est bien l'ensemble des mots du trie.
**Rédaction.** Soit $T$ un trie. On lui associe l'automate $\mathcal{A} = (\Sigma,Q,I,F,\delta)$ suivant :
— **alphabet** $\Sigma$ : l'alphabet des lettres utilisées pour étiqueter les enfants (celui sur lequel les mots
sont écrits);

— **états** $Q$ : les nœuds du trie;

— **état initial** : la racine, et elle seule ( $I$ est un singleton);

— **états finaux** $F$ : les nœuds dont le booléen vaut `true`;
— **transitions** : $\delta(q,c) = q^{\prime}$ lorsque $q^{\prime}$ est l'enfant de $q$ étiqueté par la lettre $c$; il n'y a pas de
transition si cet enfant est vide.
Cet automate est déterministe (un nœud a au plus un enfant par lettre) et incomplet en général;
il est de plus acyclique, et tous ses états sont accessibles depuis la racine. Comme chaque nœud est
atteint par un unique chemin depuis la racine, la lecture d'un mot $m$ depuis l'état initial aboutit
exactement au nœud atteint en lisant $m$ dans le trie, quand il existe; ce calcul est acceptant si et
seulement si ce nœud porte `true`, c'est-à-dire si et seulement si $m$ appartient au trie. Le langage
reconnu est donc bien l'ensemble des mots du trie.
$\square$

**Commentaire du correcteur.** Il faut répondre sur les cinq composants demandés, sans en
oublier un (l'alphabet est le plus souvent négligé). Deux précisions rapportent : signaler qu'il n'y
a qu'un état initial (l'automate est déterministe) et que la fonction de transition est partielle (blocage possible), ce dont l'énoncé se servira à la Q27. Ajouter la justification finale — l'unicité du
chemin menant à un nœud — est ce qui distingue une réponse complète d'un simple dictionnaire de
traduction.

**Question 26**

**Stratégie.** On reprend le trie de la Q14 en traduisant les conventions : nœud $\mapsto$ état, booléen
`true` $\mapsto$ état final (double cercle), arête étiquetée $\mapsto$ transition, racine $\mapsto$ flèche entrante.

**Rédaction.** On note $q_{w}$ l'état atteint en lisant le mot $w$ depuis l'état initial $q_{\epsilon}$ (racine). L'automate possède $25$ états et $24$ transitions; ses états finaux sont $q_{en}$, $q_{entier}$, $q_{bot}$, $q_{bottier}$, $q_{bottine}$, $q_{routier}$,
$q_{routine}$.

$q_{\epsilon}$

e b r

n o o
$q_{en}$
t t u

i t t

e i i
$q_{botti} q_{routi}$
r e n e n
$q_{entier} q_{bottie} q_{routie}$
r e r e
$q_{bottier} q_{routier}$

**Figure 4** – Automate déterministe associé au trie de la Q14. L'état atteint en lisant le mot $w$ est
noté $q_{w}$ ; les états finaux sont doublement cerclés, la flèche entrante marque l'état initial $q_{\epsilon}$. Seuls
les états cités dans les Q27 et Q28 sont nommés.

$\square$

**Commentaire du correcteur.** Le dessin doit porter les trois marques qui distinguent un automate d'un arbre : flèche entrante sur l'état initial, doubles cercles sur les états finaux, flèches orientées
et étiquetées sur les transitions. Erreur classique : rendre l'état $q_{bot}$ non final au prétexte qu'il a des
successeurs — or bot est un mot de l'ensemble, l'état est donc final et possède deux transitions
sortantes. Il est inutile de compléter l'automate par un état puits : l'énoncé parle explicitement de
« blocage ».

**Question 27**

**Stratégie.** On cherche d'abord deux états sans transition sortante : la seconde condition de $E$
est alors vide (toutes les lettres bloquent des deux côtés), il suffit qu'ils aient la même finalité. Puis
deux états avec transitions : il faut vérifier la condition lettre par lettre, en descendant jusqu'aux
états déjà reconnus équivalents.
**Rédaction.** Couple sans transition sortante. Prenons $q_{bottier}$ et $q_{routier}$. Ils sont tous deux finaux,
donc la première condition est satisfaite. Aucun des deux n'a de transition sortante : pour toute lettre
$c \in \Sigma$, $c$ est un blocage pour l'un comme pour l'autre, donc la seconde condition est satisfaite. Ainsi
$q_{bottier} E q_{routier}$. (Le même argument vaut pour n'importe quel couple pris parmi $q_{entier}$, $q_{bottier}$,
$q_{bottine}$, $q_{routier}$, $q_{routine}$.)
Couple avec transition sortante. Prenons $q_{bottie}$ et $q_{routie}$. Ils sont tous deux non finaux (les mots
bottie et routie ne sont pas dans l'ensemble). Pour les lettres : la lettre **r** donne $\delta(q_{bottie},$ **r**$) = q_{bottier}$
et $\delta(q_{routie},$ **r**$) = q_{routier}$, qui sont en relation d'après le point précédent; toute autre lettre est un
blocage pour les deux états. Donc $q_{bottie} E q_{routie}$.
$\square$

**Commentaire du correcteur.** La définition de $E$ est corécursive : elle se lit « de bas en
haut » dans un automate acyclique, en commençant par les états sans successeur. Trois erreurs
à éviter : proposer un couple d'états de finalités différentes (par exemple $q_{bot}$, final, et $q_{bott}$, non
final); proposer $q_{botti}$ et $q_{bottin}$, dont les lettres de sortie diffèrent ( **e** et **n** pour l'un, **e** seulement pour
l'autre : la lettre **n** bloque pour le second et pas pour le premier); et surtout se contenter d'invoquer

la « même forme » des deux sous-arbres sans vérifier les deux conditions de la définition, lettre par
lettre. Noter enfin que la condition de blocage est symétrique : une lettre doit bloquer des deux côtés
ou d'aucun.

**Question 28**

Stratégie. Le résultat admis dit que deux états en relation reconnaissent le même langage
résiduel : on peut donc les identifier sans changer le langage global. La méthode consiste à calculer
les classes d'équivalence de $E$, puis à quotienter l'automate. Comme l'automate issu d'un trie est
acyclique, ce calcul se mène de bas en haut, par hauteur croissante, ce qui évite tout raffinement
itératif.
Rédaction. Démarche. La relation $E$ est réflexive, symétrique et transitive (immédiat sur la
définition, en raisonnant par hauteur croissante) : c'est une relation d'équivalence sur les états. On
construit l'automate quotient $\mathcal{A}/E$ :
— ses états sont les classes d'équivalence $[q]$;

— son état initial est $[q_{\epsilon}]$;

— $[q]$ est final si $q$ est final — c'est bien défini, car deux états en relation ont même finalité (première
condition de $E$);
— $\delta_{/E}([q],c) = [\delta(q,c)]$ lorsque $\delta(q,c)$ existe — c'est bien défini car, si $q E q^{\prime}$, alors ou bien $c$ bloque
pour les deux, ou bien $\delta(q,c)E \delta(q^{\prime},c)$, donc $[\delta(q,c)] = [\delta(q^{\prime},c)]$.

Puisque deux états en relation reconnaissent le même langage à partir d'eux-mêmes (résultat admis),
fusionner une classe ne change pas le langage reconnu par l'automate : $\mathcal{A}/E$ reconnaît le même
ensemble de mots, avec un nombre d'états minimal parmi les automates obtenus par fusion.
Calcul effectif des classes. L'automate étant acyclique, on traite les états par hauteur croissante
(la hauteur d'un état étant la longueur du plus long chemin qui en part) :
1. hauteur $0$ : les états sans transition sortante forment au plus deux classes, celle des états finaux
et celle des non finaux;

2. hauteur $h$ : les classes des états de hauteur $< h$ étant connues, on attribue à chaque état $q$ de
hauteur $h$ la signature formée de sa finalité et de l'ensemble des couples $(c,[\delta(q,c)])$ pour les
lettres $c$ non bloquantes. Deux états de même signature sont en relation par $E$ (c'est exactement
la définition), deux états de signatures différentes ne le sont pas; on regroupe donc les états par
signature.
Illustration sur {car, par, cal, pal}. Le trie correspondant, lu comme automate, a $9$ états : $q_{\epsilon}$, $q_{c}$,
$q_{ca}$, $q_{car}$, $q_{cal}$, $q_{p}$, $q_{pa}$, $q_{par}$, $q_{pal}$, dont quatre finaux.
— Hauteur $0$ : $q_{car},q_{cal},q_{par},q_{pal}$ sont finaux et sans transition sortante : ils forment une seule classe,
notée $F$.

— Hauteur $1$ : $q_{ca}$ et $q_{pa}$ sont non finaux et ont tous deux pour signature $\{($ `r`$,F),($ `l`$,F)\}$ : ils forment
une classe, notée $Q_{2}$.

— Hauteur $2$ : $q_{c}$ et $q_{p}$ sont non finaux et de signature commune $\{($ `a`$,Q_{2})\}$ : ils forment une classe,
notée $Q_{1}$.

— Hauteur $3$ : $q_{\epsilon}$ est seul dans sa classe $Q_{0}$ (aucun autre état n'a la signature $\{($ `c`$,Q_{1}),($ `p`$,Q_{1})\}$).
**c**$,$ **p a r**$,$ **l**
crLee'caqouuntinoemasîttatbeexieaqncut $\{$ oe `c` tmi$,$ e `p` enn $\}$ t $\{$ t `a` ale $\}$ d $\{$ po `r` an$,$ r `l` ct $\}$ a4g $=$ eéd $\{$ te $c$ a $a$ ts $r$ su$,$ ffi $c$ a $a$ ux $l$ e$,$ ls $p$ ie $a$ qu $r$ u$,$ id $p$ me $al$ a $\}9$ n.:qCu $Q$ e $a^{0}$ nit'$-$ ea$-$ sut$-\rightarrow$ ptrluie $Q$ s $(^{1}$ uQn$-$ 2$-$ a $\rightarrow$ 4r)b. $Q$ rA $e^{2}$ p:pl$-$ e$-$ lis$-$ q $\rightarrow$ cuhéee $F$ ma,iunastvrseiecerd $F$ eejofiliagnnQael1.n4tI,,l

la même démarche fusionnerait notamment $q_{bottie}$ avec $q_{routie}$ et $q_{bottin}$ avec $q_{routin}$, faisant disparaître
la duplication du fragment -ier/-ine.

$Q_{0}$
c p c, p

$Q_{1}$
a a a

$Q_{2}$
r l r l r, l

$F$

automate du trie : 9 états automate quotient : 4 états

**Figure 5** – Minimisation de l'automate du trie de {car, par, cal, pal}. Les quatre états finaux sans
successeur fusionnent en $F$, puis $q_{ca}$ avec $q_{pa}$, puis $q_{c}$ avec $q_{p}$. Le langage reconnu est inchangé.

$\square$

**Commentaire du correcteur.** La question demande « les grandes lignes » et l'illustration : les
deux sont notées, et l'exemple sans la démarche (ou l'inverse) laisse la moitié des points. Le point de
rigueur est la bonne définition du quotient : il faut dire pourquoi la finalité et les transitions passent
au quotient, ce que garantissent exactement les deux clauses de la définition de $E$ — c'est là que le
travail de la Q27 est réinvesti. Deux mises en garde. D'abord, ne pas fusionner des états de finalités
différentes, même si leurs sous-arbres se ressemblent. Ensuite, le procédé général de minimisation d'un
automate (algorithme de Moore, théorème de Myhill-Nerode) n'est pas au programme de l'option :
on ne l'invoque pas comme un résultat acquis, on se contente de la construction explicite ci-dessus,
entièrement justifiée par la définition de $E$ et par le résultat admis par l'énoncé. Enfin, le gain doit
être chiffré sur l'exemple ( $9 \rightarrow 4$ états) : c'est la réponse concrète au problème soulevé en Q24.
## Problème 3 — Logique implicationnelle

**Préliminaire : deux conventions et un lemme**

Dans tout ce problème, une valuation $v$ affecte à chaque variable propositionnelle une valeur de
vérité ( $V$ ou $F$); elle s'étend de façon unique aux formules par les tables de vérité des connecteurs,
avec $v(\top) = V$ et $v(\perp) = F$. Deux formules $A$ et $B$ sont équivalentes, ce qu'on note $A \equiv B$, lorsque
$v$ fo $($ r $A$ m$)$ u $=$ les $v($ d $B$ e$)\Gamma$ psoautristfaoiutte $F$ v.aluation $v$. On note $\Gamma \vert= F$ lorsque toute valuation qui satisfait toutes les

**Lemme de remplacement.** Si $A \equiv A^{\prime}$ et $B \equiv B^{\prime}$, alors $\neg A \equiv \neg A^{\prime}$, et $A \star B \equiv A^{\prime} \star B^{\prime}$
pour $\star \in \{\wedge,\vee,\rightarrow\}$.

Preuve. Soit $v$ une valuation. La table de vérité du connecteur détermine $v(A \star B)$ à
partir des seules valeurs $v(A)$ et $v(B)$; or $v(A) = v(A^{\prime})$ et $v(B) = v(B^{\prime})$ par hypothèse,
donc $v(A \star B) = v(A^{\prime} \star B^{\prime})$. Idem pour $\neg$. $\square$

Ce lemme, qui exprime la compositionnalité de la sémantique, sera utilisé aux Q32 et Q33 : il autorise
à remplacer une sous-formule par une formule équivalente.

**Question 29**

**Stratégie.** Deux formules sur les mêmes variables $A$ et $B$ : on dresse la table de vérité complète
(quatre lignes) et on compare les deux colonnes finales.

**Rédaction.**

$\frac{A B A \rightarrow B \neg A \neg A \vee B}{V V V F V}$

$V F F F F$
$F V V V V$
$F F V V V$

dLeess vcoalroianbnleessddeon $A$ t $\rightarrow$ dép $B$ enedtednet $\neg$ le $A$ s $\vee$ d $B$ eucxofïonrcmiduelnets.sCurolmesmqeulaatrvealliegunreds,ecv'eésrti-tàé-ddi'ruenpeofuorrmtouuletenveadluéapteinodn

que des valeurs affectées à ses variables, $v(A \rightarrow B) = v(\neg A \vee B)$ pour toute valuation $v$ :

$A \rightarrow B \equiv \neg A \vee B.$

$\square$

**Commentaire du correcteur.** La table doit être complète (les quatre lignes) et la conclusion
doit être écrite : l'égalité des colonnes ne prouve l'équivalence que parce que la valeur d'une formule
ne dépend que de celle de ses variables. Subtilité de lecture : $A$ et $B$ sont des formules quelconques,
pas nécessairement des variables; on raisonne alors sur les valeurs $v(A),v(B)$, qui parcourent bien les
quatre combinaisons possibles — c'est ce que fait la table. Cette équivalence est la « décomposition
de l'implication » du programme de première année.

**Question 30**

**Stratégie.** La formule $\perp$ est fausse sous toute valuation : la table n'a donc que deux lignes,
indexées par la seule valeur de $A$ (la formule $B$ n'intervient pas).

**Rédaction.**

$\frac{A \perp A \rightarrow \perp \neg A}{V F F F}$

$F F V V$

Les deux dernières colonnes coïncident, donc

$\neg A \equiv A \rightarrow \perp.$

Affaauuutsxrs;eemeslieleenttessdetuitlde:omnoecunift,aslueissssoedneeuaxnxatcéftocerémmdeeunnltteseqssutoavnnrtdaéiq $A$ eutiesvosatnlevcnrotaneisseé.,qOcu'neenstpt-eàfau-udtxirl,eeodvrirsraoeinescaeonxnsasctétaqebumleeennt:te $A$ sqtu $\rightarrow$ taonud $\perp$ jo $\neg$ uers $A$ st

l'est.
$\square$

**Commentaire du correcteur.** Piège de lecture : l'énoncé introduit deux formules $A$ et $B$ mais
$B$ n'apparaît pas dans la question — inutile de doubler la table. Cette équivalence est la clé de la
Qle3c3on:neellcetemuron $\neg$ trne'aqureienlapneérgdaut,iopnouersvtudéqfiun'iilsscaobnlseeràvepalartcirondseta $\rightarrow$ nteet $\perp$ d.e $\perp$, donc qu'un système sans

**Question 31**

**Stratégie.** On construit la table colonne par colonne, en calculant les sous-formules de l'intérieur
vers l'extérieur : $A \rightarrow B$, puis $(A \rightarrow B) \rightarrow A$, puis $\varphi$.

**Rédaction.**

$\frac{A B A \rightarrow B (A \rightarrow B) \rightarrow A \varphi = ((A \rightarrow B) \rightarrow A) \rightarrow A}{V V V V V}$

$V F F V V$
$F V V F V$
$F F V F V$

D $(A$ ét $\rightarrow$ ail $B$ de$)$ s $\rightarrow$ deu $A$ xaligunnesanletsécmédoeinnst ifmaumxéedtiavtaeus.tL $V$ ig;naelo2r(s $A\varphi$ varapieo,u $B$ r afnatuéscséed)e:n $A$ t $V\rightarrow$ e $B$ t peosutrfacuosnsseé,qduoennct

$A$ ant $=$ écé $V$ d,endtovnrcai $\varphi$, dvoanuct v $V$ au. tL $F$ ign; e $\varphi$ s a3aeltor4s u( $A$ n afnatuéscséed)e:nt $(A$ fau $\rightarrow$ x e $B$ t $)$ va $\rightarrow$ ut $AV$ .a un conséquent faux et un

La dernière colonne ne contient que des $V$ :

$\varphi$ est une tautologie : toute valuation en est un modèle.

Cette formule est la loi de Peirce ; c'est elle que le système $D_{I}$ prendra pour axiome dans la suite
du problème.
$\square$

**Commentaire du correcteur.** « Détailler » la table signifie faire figurer les colonnes intermédiaires : une table à deux colonnes ( $A,B$ et $\varphi$) ne montre pas le calcul. Le piège de calcul est le
pteinaorncesonntuhcsléuusesalilgoeens,:ea $\varphi$ sltorn«s'eqtsautu'pitcaoislloe $($ gs $A$ iep $\rightarrow$ a»re( $B$ notu$)$ hè $\rightarrow$ «sefs $($ o $A$ rsmo $\rightarrow$ nutlet $A$ ov$)$ ua,tleeidtseél'c»imr)it;pelrsiéc—patoinioldnfraeaus«tsoleeclsileereàesspdteroscatiteteirs.dfiLaaenbslmeloe»ts eacstottnetvnredonup-

faible.

**Question 32**

**Stratégie.** Induction structurelle sur les formules de $S_{P}$. Les cas de base sont immédiats, les cas
éf $\neg$ oqruemtivu $\rightarrow$ alleesanuocebssstieq;nutueoeusl'toplnaervtérharyivpfiaeoiltphcaèorsnetsaidsb'tilenedàdueéclvtimiéorinint.eér. L $\vee$ eeltem $\wedge$ maue dperorfietmdpela $\neg$ ceemte $\rightarrow$ nt,acuetqouriesefoàusrunbisssteintutedreluexs

**Rédaction.** Deux équivalences préalables.

$\frac{A B A \vee B \neg A \rightarrow B \neg B A \rightarrow \neg B \neg(A \rightarrow \neg B) A \wedge B}{V V V V F F V V}$

$V F V V V V F F$
$F V V V F V F F$
$F F F F V V F F$

Les colonnes 3 et 4 coïncident, ainsi que les colonnes 7 et 8 :

$A \vee B \equiv \neg A \rightarrow B, A \wedge B \equiv \neg(A \rightarrow \neg B).$

Induction. Pour une formule $F$ de $S_{P}$, notons $\mathcal{P}(F)$ la propriété : « il existe une formule $F^{\prime}$ de $S_{P}$
séuqruilvaaldeénfitneitàio $F$ n eintdnu'cuttiivliesadnet $S$ qu.e les connecteurs $\neg$ et $\rightarrow$ ». On raisonne par induction structurelle
$P$
— Cas de base. Si $F$ vaut $\top$, $\perp$, ou est une variable propositionnelle, elle ne contient aucun connecteur : $F^{\prime} = F$ convient.

— dCeasre $F$ mp $=$ la $\neg$ ce $A$ m.ePnat,r $\neg$ h $A$ yp $\equiv$ oth $\neg$ è $A$ s $e_{\prime}$,de'tin $\neg$ d $Au_{\prime}$ ctnio'unt,il $A$ ise $\equiv$ qu $Ae^{\prime} \neg$ aveetc $\rightarrow A^{\prime}$ :n $F$' $u_{\prime}$ t $=$ ilis $\neg$ a $A$ n $t_{\prime}$ qcounev $\neg$ ienett. $\rightarrow$. Par le lemme

— **C** $A$ **a** $\rightarrow$ **s** $FB=\equiv AA_{\prime}\rightarrow\rightarrow BB._{\prime}$ A:v $F$ e $c_{\prime} =AA\equiv_{\prime} \rightarrow A^{\prime} B$ e $t_{\prime} B$ con $\equiv$ vi $B$ e $n^{\prime}$ td. onnés par l'hypothèse d'induction, le lemme donne

— **Cas** $F = A \vee B$**.** Le lemme donne $A \vee B \equiv A^{\prime} \vee B^{\prime}$, et l'équivalence préalable, appliquée aux
formules $A^{\prime}$ et $B^{\prime}$, donne $A^{\prime} \vee B^{\prime} \equiv \neg A^{\prime} \rightarrow B^{\prime}$. Par transitivité de $\equiv$, $F^{\prime} = \neg A^{\prime} \rightarrow B^{\prime}$ convient.

— **C** $\neg$ **a** e **s** t $F\rightarrow=$. $A \wedge B$**.** De même, $A \wedge B \equiv A^{\prime} \wedge B^{\prime} \equiv \neg(A^{\prime} \rightarrow \neg B^{\prime})$, et $F^{\prime} = \neg(A^{\prime} \rightarrow \neg B^{\prime})$ n'utilise que

L $\rightarrow$'i,nddouncction est complète : toute formule de $S_{P}$ est équivalente à une formule n'utilisant que $\neg$ et

$\{\neg,\rightarrow\}$ est un système complet de connecteurs.

$\square$

**Commentaire du correcteur.** C'est la question où le **format** de la preuve compte autant que
son contenu : l'énoncé demande une induction sur les formules, il faut donc annoncer la propriété
$\mathcal{P}$, traiter tous les cas de base et tous les constructeurs, et ne pas se contenter d'exhiber les deux
é $Bq_{\prime}$ ui:vaillefnacuets.dL'aebpoordintretmecphlnaicqeure $A$ qupealr'o $An_{\prime}$ esectam $B$ optearle $Bp_{\prime}$ lu(slesmoumveendteesrtemlepplaascseamgeendte), $A$ pu $\vee$ is $B$ aàpp $\neg$ l $A$ i $q^{\prime}$ u $\rightarrow$ er

l'équivalence — l'appliquer directement à $A$ et $B$ laisserait $\vee$ ou $\wedge$ à l'intérieur de $A$ et $B$. Enfin,
$\top$ et $\perp$ ne sont pas des connecteurs mais des constantes de la syntaxe : elles ont le droit de rester
(elles figurent d'ailleurs dans $S_{I}$).

**Question 33**

le $\neg$ **S** r **t** e **r** s **a** t **t** a **é** n **g** t **i** a **e** u**.** Oprnofientcdheaî $\rightarrow$ neeltesddee $\perp$ ux. résultats précédents : la Q32 ramène à $\{\neg,\rightarrow\}$, la Q30 élimine

**Rédaction.** Soit $F$ une formule de $S_{P}$. Par la Q32, il existe $F^{\prime}$ équivalente à $F$ n'utilisant que
lseusrc $F$ o $n_{\prime}$ nqeuc'tileuexrsis $\neg$ teeutn $\rightarrow$ e fo(ertmluelses $F$ y $m_{\prime\prime}$ bdoele $S$ s $\top$ é,qu $\perp$ iveatlednetsevàar $F$ i $a_{\prime}$.bles). Montrons par induction structurelle
$I$
— si $F^{\prime}$ est $\top$, $\perp$ ou une variable, elle appartient déjà à $S_{I}$ : $F^{\prime\prime} = F^{\prime}$ ;

— sdie $F$ r $e^{\prime}$ m $=$ p $A$ lac $\rightarrow$ em $B$ e,ntl'hdyopnontehè $Fs_{\prime}$ e $\equiv$ d'i $An_{\prime}d_{\prime}$ u $\rightarrow$ cti $B$ o $n_{\prime\prime}$,dqounineest $Au^{\prime\prime},$ n $Be^{\prime}f^{\prime}$ odrmanusle $S_{I}$ deéq $S$ uiv;alentes à $A$ et $B$, et le lemme

$I$
— si $F^{\prime} = \neg A$, l'hypothèse d'induction donne $A^{\prime\prime}$ dans $S_{I}$ équivalente à $A$; par le lemme de rempcolancveimenetn:tc $\neg$'e $A$ st $\equiv$ bie $\neg$ n $Au^{\prime\prime}$ n,eeft $o_{\prime\prime}$ rpmarullead $Q_{\prime}e_{\prime}$ 3 $S0_{I}$,apppuliisqquuéee $Aà^{\prime\prime}A$ e $t^{\prime\prime}$, $\perp\neg$ e $An^{\prime\prime}$ so $\equiv$ nt $Ae^{\prime\prime}$ t $\rightarrow$ que $\perp S._{I}$ Deostncst $F$ a $b^{\prime\prime}$ le $=$ pa $Ar^{\prime\prime}\rightarrow\rightarrow$. $\perp$

Par transitivité de $\equiv$, $F \equiv F$ avec $F \in S_{I}$ :

toute formule de $S_{P}$ admet une formule de $S_{I}$ équivalente.

Ljoeinctalacuuxl pcounresmtaennttesim $\top$ pelitca $\perp$ ti,oensnteulnn'seyststdèomneccpoamspmleotindseecxopnrnesescitfequurse.le calcul propositionnel : $\{\rightarrow\}$,

$\square$

**Commentaire du correcteur.** La question porte le mot « justifier » : citer les deux questions
antérieures ne suffit pas, il faut dire **comment** on les compose, et en particulier que le remplacement
cpdoeénri $\neg$ sme $A$ rèvtepreaerxàp $A$ élivci $\rightarrow$ itteerm $\perp$:ecnsrteo $\perp$ ifraeietqtuà $\top$'itl;ofusaatuentsssl $\perp$ ees,plpaesrsoreféorsnuadluteasustrissdederae $\perp$ itl.afaLfuaoxrdm(étufiolneuitt—eiofnodrd'moeùu $S$ le $l_{I}$'innd'douuntcinltiéiseoannp.taErqrulr'eéenu $\rightarrow$ orndceeét

des variables est vraie quand toutes ses variables sont vraies, donc $\neg p$ ne serait pas exprimable).

**Question 34**

**Stratégie.** Trois preuves en déduction naturelle restreinte. Le réflexe est de raisonner **de bas en**
**h** uon **a** n **u** ea **t** pfo:prplmioquuulreepe $B$ lriomuq-vu $\rightarrow$ eir.n $\Gamma$ D'ea $\dashv$ stn $A$ spla $\rightarrow$ estdr $B$ oai,nssioènmleaepcsopénlqitqueuxeenteti,,nltoarnol-oc $\rightarrow$ ihedreecthPieleirurecnseetefoimàurppnlriioctuautvnieoerni $\Gamma$ m $X,A$ pl $\rightarrow$ i $\dashv$ ca $B$ t $B$ io;ndpidospounortnoiibbltlfeeanueittr

prouver l'antécédent : c'est la seule manière d'utiliser un axiome sans prémisse.
**Rédaction. 1.** $A \dashv (A \rightarrow B) \rightarrow B$**.** Notons $\Gamma_{1} = A, A \rightarrow B$.

ax ax
$\frac{\Gamma_{1} \dashv A \rightarrow B \Gamma_{1} \dashv A}{\Gamma_{1} \dashv B}A \dashv (A \rightarrow B) \rightarrow B$ elim- $\rightarrow$ intro- $\rightarrow$

**2.** $A \rightarrow B, B \rightarrow C \dashv A \rightarrow C$**.** Notons $\Gamma_{2} = A \rightarrow B, B \rightarrow C$.

ax ax
ax $\frac{\Gamma_{2},A \dashv A \rightarrow B \Gamma_{2},A \dashv A}{\Gamma_{2},A \dashv B}$ elim- $\rightarrow$ elim- $\rightarrow$
$\frac{\Gamma_{2},A \dashv B \rightarrow C}{\Gamma_{2},A \dashv C}$

$\Gamma_{2} \dashv A \rightarrow C$ intro- $\rightarrow$

alaprloè **3** si**.** di $($ ne $A$ trP $\rightarrow$ oe-i $\rightarrow$ r $B$ c,e$)$ à $(\rightarrow($ c $C$ e $C$ ll $\rightarrow$ e$,$ d $AB$ e $\rightarrow)\Delta\rightarrow C\dashv CC\dashv)$. $C\rightarrow$ O**.** rN $C$ doatrnoasnmsleè $\Gamma$ n $c^{3}$ eo $=$ nlate $($ px $A$ rtee $\rightarrow$ u $\Delta$ ve $B$ od$)$ ne $\rightarrow$ d $C$ is $C$ pà$,$ ocs $A$ eell $\rightarrow$ deed $CA$ e $($ e $\rightarrow C$ t $\Delta C\rightarrow=$ e $B$ t $\Gamma)d^{3}$ e $\rightarrow, CCC\rightarrow\rightarrow$, c $B$' $B$ e,s.tdL-oà'n-iddcéirdeee,:

$A \rightarrow B$ par le point 2; avec $(A \rightarrow B) \rightarrow C$, cela donne $C$.
Notons $\pi$ l'arbre de preuve de $\Delta \dashv A \rightarrow B$, copie de celui du point 2 avec le contexte $\Delta$ :

ax ax
ax $\frac{\Delta,A \dashv A \rightarrow C \Delta,A \dashv A}{\Delta,A \dashv C}$ elim- $\rightarrow$ elim- $\rightarrow$
$\frac{\Delta,A \dashv C \rightarrow B}{\Delta,A \dashv B}$

$\pi = \Delta \dashv A \rightarrow B$ intro- $\rightarrow$

L'arbre complet est alors :

ax $\pi$
Peirce $\frac{\Delta \dashv (A \rightarrow B) \rightarrow C}{\Delta \dashv C}$ elim- $\rightarrow$ intro- $\rightarrow$

$\frac{\Gamma_{3} \dashv ((C \rightarrow B) \rightarrow C) \rightarrow C \Gamma_{3} \dashv (C \rightarrow B) \rightarrow C}{\Gamma_{3} \dashv C}$ elim- $\rightarrow$

$\square$

**Commentaire du correcteur.** Trois exigences de forme, qui font l'essentiel de la notation
d'un arbre de preuve : nommer la règle à chaque barre; écrire le contexte complet à chaque séquent
(les règles de $D_{I}$ ne comportent pas d'affaiblissement, mais la règle ax est donnée sous la forme
$\Gamma,A \dashv A$, ce qui autorise un contexte arbitraire autour de la formule invoquée); et respecter l'ordre
ddduoesnttproroéinsmiènimseseepseséudqteuteeilnrimetr-e $\rightarrow$ pstard—t'ieqml'uipm'elonpyleipcrraoltauiovlnaonidtd'aseboPonredair,nctseéocn:écda'eennstttécu $($ é $C$ ndea $\rightarrow$ nxtioe $B$ mn$)$ seu, $\rightarrow$ itdeo $C$.nScpuuornuleer affoepunpidllil,qeluadeerdileffi'nacrsbuurlitteée,

leoligmiq-u $\rightarrow$ e.inCthueitricohnenrisàtep,reotuvc'eerst $C$ prséacnisséPmeeirnctel'eisntdivcoautéionà ld'éocnhneéce:plaerslé'éqnuoenncté3. n'est pas prouvable en

**Question 35**

**Stratégie.** On énonce la définition de la correction d'une règle (conservation de la conséquence
sémantique en passant des prémisses à la conclusion), puis on vérifie les quatre règles de $D_{I}$ une

par une, en distinguant les règles sans prémisse (dont la conclusion doit être valide en soi) des deux
autres.
**Rédaction.** Définition. Une règle de prémisses $\Gamma_{1} \dashv F_{1},...,\Gamma_{k} \dashv F_{k}$ et de conclusion $\Gamma \dashv F$
efpasaitrttcijocaurmrleiaecirts,epulanosersserqrèugedle':asssasiner $\Gamma$ s $t^{i}$ ipor $\vert=$ nésm $F$ sié $s^{i}$ smpeao(nuutrniqtauoxeuimtome $i$ n,et)alveorsratsiec $\Gamma$ sorà $\vert$ r $=$ euc $F$ tnee.sAaisuestterrsetemiuolneenmstéedmnitta,nsituisnqaeuecrmoèngeclneltucsfoiaorunrsesc $\Gamma$ et.e $\dashv$ En $F$ ne

vérifie $\Gamma \vert= F$.

Vérification des quatre règles de $D_{I}$.
— **ax** : $\Gamma,A \dashv A$, sans prémisse. Soit $v$ une valuation satisfaisant toutes les formules de $\Gamma\cup\{A\}$; en
particulier $v$ satisfait $A$. Donc $\Gamma,A \vert= A$ : la règle est correcte.

— **P** $($ ta $($ **e** $A$ u **i** t **r** $\rightarrow$ o **c** l **e** o $B$ g:ie$)\Gamma\rightarrow$: t $\dashv$ o $A$ u $()$ t $($ e $\rightarrow A$ va $A\rightarrow$ lu:a $B$ ltai$)$ ornè $\rightarrow$ glale $A$ sea$)$ stti $\rightarrow$ scfoari $A$ tr,e,cetsnea.npsarptircéumliiesrset.ouDt'eapvraèlsualtaioQn3s1a,ticsefattiseanfotrm $\Gamma$.uDleoensct $\Gamma$ un $\vert=$ e

— **e** veté **li** r **m** sitoé**-** it $\rightarrow$ d $v$ e: $\rightarrow$ upnr,eéumvnaieslusimeastpi $\Gamma$ olinc $\dashv$ ast $A$ aiotin $\rightarrow$ sfvar $B$ isaaieenttd $\Gamma$' $\Gamma$ a.n $\dashv$ tAé $A$ lco,érdcseonn $v$ t $($ c $A$ lvurs $\rightarrow$ aioina $B\Gamma$ u$)$ n $\dashv=$ c $B$ o $V$ n.sSéequtup $v$ ep $($ no $A$ ts$)$ ovnr $=$ asi, $\Gamma V$ d $\vert=$;ond $A$ c'a $v$ p $\rightarrow($ r $B$ ès $B)$ l $=$ aet $V$ ta $\Gamma$.bA $\vert$ l $=$ ein $A$ dsei,

$\Gamma \vert= B$.

— s **in** at **t** i **r** s **o** fa**-** i $\rightarrow$ san:tpr $\Gamma$ é.mDisesuex $\Gamma$ c$,$ a $A$ s. $\dashv$ Si $Bv$, $($ c $A$ o$)$ nc $=$ lu $F$ sio, nal $\Gamma$ or $\dashv$ s $vA(A\rightarrow\rightarrow B$. $B$ S$)$ u $=$ pp $V$ osopnasr $\Gamma$ la$,A$ ta $\vert$ b $=$ le $B$ deetvséoriitté $v$. uSnie $v$ v $(A$ alua $=$ ti $V$ on,
aDlaonrss $v$ lessadtiesufaxitcatosu $v$ t $($ e $A$ s l $\rightarrow$ es f $B$ or$)$ m $=$ ul $V$ es, ddeon $\Gamma$ c $\cup\Gamma\{\vert A=\}A$, d $\rightarrow$ onc $Bv$. $(B) = V$ par hypothèse, et $v(A \rightarrow B\right) = V$ .

Les quatre règles de $D_{I}$ sont donc correctes. $\square$

**Commentaire du correcteur.** La définition doit être donnée avec précision : la correction est
une implication (si les prémisses sont des conséquences sémantiques, alors la conclusion l'est), et non
« la conclusion est vraie ». Les deux vérifications qui rapportent sont celles des règles sans prémisse,
souvent oubliées au prétexte qu'elles n'ont rien au-dessus de la barre : c'est justement là qu'il faut
travailler, et la correction de l'axiome de Peirce n'est rien d'autre que le résultat de la Q31 — il faut
ceintderrocitetotùe qlauedsétfiionnit.ioPnoudreiln'itmrop-l $\rightarrow$ ica,tliaondimsjaotnécrtiieolnledeestcraéselsluemr $v$ en $(A$ t $)$ uteislitséine.dispensable : c'est l'unique

**Question 36**

stru **S** ct **t** u **r** r **a** e **t** l **é** le **gi** s **e** u**.** rLl'aarrbépreondseepersetulvaec,olrareccotriroenctdiuonsydsetècmhaeq:u $\Gamma$ e $\vert$ r $=$ èg $F$ le. aLsasujurasntitficl'ahtéiroéndsiteéf.ait par induction

**Rédaction.** S'il existe une preuve de $\Gamma \dashv F$ dans un système dont toutes les règles sont correctes,
alors
$\Gamma \vert= F : F$ est conséquence sémantique de $\Gamma,$

c'est-à-dire que toute valuation qui satisfait toutes les formules de $\Gamma$ satisfait $F$.
Justification. Par induction structurelle sur l'arbre de preuve. Un arbre de preuve est soit une
feuille, conclusion d'une règle sans prémisse, soit un nœud dont les sous-arbres sont des preuves
des prémisses d'une règle. Si l'arbre est une feuille, sa conclusion $\Gamma \dashv F$ est celle d'une règle sans
pdreésmséisqsuee,nctosr $\Gamma$ rec $\dashv$ te $F$ padrohnytploesthsèosues,-adrobnrces $\Gamma$ so $\vert=$ nt $F$ d.eSsipnroenu,vleas;dperanrièhryeproètghlèeseapdp'ilniqduuécetiaonp,o $\Gamma$ ur $\vert=$ pr $F$ émpisosuesr
$i i i i$
tout $i$; la règle étant correcte, sa conclusion vérifie $\Gamma \vert= F$. $\square$

àsyndti **C** satx **o** ine **m**/gsu **m** éem **e** r **n** asn **t** o **a** tiig **i** q **r** nu **e** eeu. **d** sLe **u** ma **c** eju **o** nst **r** t **r** idfi **e** e **c** ca **t** l **e** tai **u** op **r** nr**.** otLiueevnatmbeionlitttéreox(ia $\dashv$ sc)ltig:enstetosu«mt caloeisnpdséroqoitbulemènmecneetisroéenmpnoaesnretli'sqiunurdeuc»cett(itonenodtsaiustrtioilnn'actr $\vert=$ ibor)ne,

de preuve, seule façon de propager la correction des règles; « par récurrence sur le nombre de règles

» est acceptable si la rédaction est claire. Attention à ne pas énoncer la réciproque (complétude) :
elle est vraie pour la déduction naturelle classique, mais ne figure pas au programme et n'est pas ce
qui est demandé ici.

**Question 37**

**Stratégie.** Un argument sémantique est demandé : on montre que le séquent conclu n'est pas une
conséquence sémantique, en exhibant une valuation qui satisfait $\Gamma$ sans satisfaire la conclusion. La
correction (Q35, Q36) interdit alors qu'un tel arbre existe. On localise ensuite la règle mal appliquée.
valu **R** at **é** i **d** on **ac** $v$ **ti** d **o** é **n** fi**.** niLe'aprabrre prétend établir $\Gamma \dashv A \rightarrow C$ avec $\Gamma = \{A \rightarrow B, C \rightarrow B\}$. Considérons la

$v(A) = V, v(B) = V, v(C) = F.$

AsDalotonirscsfa $v$ it $(A$ tou $\rightarrow$ tes $B$ l$)$ es $=$ fo $V$ rm(ualnestédcéed $\Gamma$ en.tEent rceovnasnécqhueen $v$ t $(A$ vra $\rightarrow$ is) $C$ e$)$ t $=v(CF$, $\rightarrow$ pui $B$ sq$)$ u $=$ e $vV(A$ ($)$ an $=$ té $V$ cédeetn $v$ t $($ f $C$ au$)$ x $=$) : $Fv$.

$\Gamma /\vert= A \rightarrow C.$

Orerctlee,slarèQgl3e6s edmonpnloeyraéeits $\Gamma$ (a $\vert=$ x, $A$ eli $\rightarrow$ m- $C\rightarrow$,,cientqruoe- $\rightarrow$ la)vsaolunattcioonrre $v$ ccteosnt(rQed3i5t).;Ls'iarl'barreberestédtaointcunnéecepsrseauirveemceonrt-

incorrect.
et $\Gamma$ L$,$ o $A$ ca $\dashv$ lis $C$ at $\rightarrow$ ion $B$ depolaurfacuotnec.lLu'raev $\Gamma$ an$,$ t $A$-d $\dashv$ er $C$ ni.èMreaéitsaepleimp-r $\rightarrow$ étecnodncalpuptlilqeuceornesléiqmu-e $\rightarrow$ nt adu'uxnperéimmpislsiceast $\Gamma$ io$,$ n $A$ d $\dashv$ on $B$ t

onlen'sesadteppuraxosupuvrénéeml'arisènsgteléescé $B$ ddeeen $D$ t $t_{I}C$:, de $\rightarrow$ te i $C$ l $B$ n $\rightarrow$'seosn $B$ ttpevatrsadcieeosr $C$ rae,lcootrns: taqivureeec $B$ llaa—cvoaneluctlauntsoiiononnl' $v$ i $C$ ncviee-sdrtseesf.asuCusse,serq.auiisosnatniesmfaeitnt $\Gamma$ i $\cup$ nv $\{$ e $A$ rs $\}$ é,

$\square$

**Commentaire du correcteur.** La question impose l'argument sémantique : donner la valuation, vérifier ligne à ligne qu'elle satisfait les deux hypothèses et réfute la conclusion, puis invoquer
lstaiyoncntoardxreeiqc $C$ tuieo) $\rightarrow$ n,.mD $B$ êimraeevseesciull $C$'eamjfoeaunuttses«re,l:caolr'mèimgmlpeeleiccliia-mtdie-o $\rightarrow$ snsueesss,tteamnlroairclshaipvtrplaaliiqer,uéépeeton»cs'reeé.sptLocenepdqièàugiceôpdteéerm(ccae'letcsutàluelnastavlra'géluuvamatlueionant-

de satisfaire $\Gamma$. La faute logique commise par l'arbre porte d'ailleurs un nom : c'est l'affirmation du
conséquent.

**Question 38**

$\rightarrow$ con, t **S** dr **t** ea **r** dp **a** icr **t** ot **é** ou **g** ivr **ie** eer,**.** eO $B$ tnldavarenèusgtllee $A$ eclàoimnpt-ae $\perp$ xrttdieréeldinverri $($ ec $A$ hni' $\rightarrow$ idmep $BA$ o$)$ r.t $\rightarrow$ eOqr $A$ uceel:lceilofnosturemffixutteledc,'ooebnnttiepenanirtrtià $A$ cul $\rightarrow$ aliefro $B$ i $B$ s,. $A$ donetc, $\neg$ p $A$ ar:iinlterost-

**Rédaction.** Notons $\Gamma = (A \rightarrow B) \rightarrow A, \neg A$.

ax ax
$\frac{\Gamma,A \dashv A \Gamma,A \dashv \neg A}{\Gamma,A \dashv \perp}$ elim- $\neg$

elim- $\perp$
ax $\frac{\Gamma,A \dashv B}{\Gamma \dashv A \rightarrow B}$ intro- $\rightarrow$
$\frac{\Gamma \dashv (A \rightarrow B) \rightarrow A}{\Gamma \dashv A}$ elim- $\rightarrow$

T $(A$ ou $\rightarrow$ tes $B$ l$)$ es $\rightarrow$ rè $A$ gl$,$ es $\neg$ e $A$ m $\dashv$ pl $A$ oyéeesst (daoxn,ceplirmou- $\neg$ va, belleimd-a $\perp$ n,si $D$ ntro.- $\rightarrow$, elim- $\rightarrow$) appartiennent à $D_{P}$ : le séquent
$P$
$\square$

**Commentaire du correcteur.** Le mouvement à trouver est le détour : pour obtenir $A$, on ne
dcchoeneertcleihxmet-e $\perp$ pdaes(vee $A$ xnfadanilrsteoccotqneumtordealndibtic,ettoo)n,irqefauub'nirleiqnfueoeifsa $AA$ ut $\rightarrow$ apjoa $B$ ustcéao,fin $B$ nfosdn'edobrdetéiacelnveetncgchrleaetrruali'ithseoymnpenonettmhè—esnetc $($'pe $A$ satr $\rightarrow$ ll''ua $B$ sbas$)$ gue $\rightarrow$ rdtye $A$ p:i.qiLcuiee,

on ne conclut rien « par l'absurde », on utilise seulement qu'une contradiction prouve tout. Noter
qu'aucune des règles employées n'est la règle ra : le résultat vaut donc aussi dans le système $D$ de
la Q40.

**Question 39**

**Stratégie.** Montrer que la loi de Peirce est dérivable dans $D_{P}$, c'est construire, avec les seules
plreèrgéslméeqsiusdseeen)t. $D$ d $O^{P}$ en,luaanpQep3lpi8qr.ueuevientdreo- $\Gamma\rightarrow\dashv$, p $(($ u $A$ is $\rightarrow$ le r $B$ ai$)$ so $\rightarrow$ nn $A$ em$) \rightarrow$ ent $A$ paproul'rabtsouurtdceo,nettelx'oten $\Gamma$ re(tcoemttbeereèxgalectne'maepnatssduer

ulanraè **R** rgb **é** ler **d** ea **a** dx **c** e **t** s **i** pu **o** rr **n** e**.** luevSseod,itenuo $\Gamma$ xtéufon $\pi r_{3}$ m $c_{8}$ o,undlteuesxs $($ té $A$ equq $\rightarrow$ eunet $B$ lc $\Gamma$ o$)^{\prime}$ n$,\rightarrow$ q $\neg$ u $AA$ e, $\dashv$ eett $A$ p $\neg$:o $A$ lsa,onqpsurei $\Gamma$ u $a^{\prime}$ vp $=$ epéa $\Gamma$ crr$,$ tiite $($ en $A$ nàe $\rightarrow$ lnat $B$ Qto3$)$ u8 $\rightarrow$ tnes' $A$ udt.ielLuisxae Qaeun38ecffofneottuerqxnutieet

$\Gamma^{\prime},\neg A$; elle est donc valable avec ce contexte élargi.

$\frac{\pi_{38}}{\Gamma^{\prime},\neg A \dashv A}$ ax
$\frac{\Gamma^{\prime},\neg A \dashv \neg A}{\Gamma^{\prime},\neg A \dashv \perp}$ elim- $\neg$

ra
$\frac{\Gamma^{\prime} \dashv A}{\Gamma \dashv ((A \rightarrow B) \rightarrow A) \rightarrow A}$ intro- $\rightarrow$

(Tloaubtaersrleesinrtèegrlmesédeimaiprleoeysétesla—règalxe,realim: d-e $\neg$, $\Gamma r^{\prime},$ a $\neg$, $A$ int $\dashv$ ro $\perp$- $\rightarrow$ o,nptliures $\Gamma$ c $e^{\prime}$ l $\dashv$ les $A$ d;ela $\pi$ bar—re sinonfétrideeusrerèegsltesindtreo $D$- $\rightarrow$):.

$38 P$

la loi de Peirce est dérivable dans $D_{P}.$

$\square$

**Commentaire du correcteur.** Deux exigences. D'abord, il s'agit de dériver une règle sans
prémisse : la conclusion doit être établie pour un contexte $\Gamma$ quelconque, et non pour le seul contexte
vide. Ensuite, il faut justifier la réutilisation de la Q38 dans un contexte élargi; le système $D_{P}$
possédant la règle d'affaiblissement, on peut aussi l'invoquer explicitement, mais la remarque sur la
forme de la règle ax ( $\Gamma,A \dashv A$, avec $\Gamma$ arbitraire) est plus directe. Le point de méthode est que le
raisonnement par l'absurde est ici l'unique moyen d'introduire l'hypothèse $\neg A$, qui manquait à la
Q38.

**Question 40**

**Stratégie.** Réciproque de la Q39 : dans $D$ (qui n'a plus ra mais a Peirce), on suppose donnée
une preuve de $\Gamma,\neg A \dashv \perp$ et l'on veut $\Gamma \dashv A$. L'instance de Peirce indiquée ramène le but à $\Gamma \dashv$
$(A$ e $A$ stp $\rightarrow$ dairs $\perp$ pelo$)$ inm $\rightarrow$ ib- $\perp$ l $A$ e.),,doonnlce, cpoanrfirnotnrtoe- $\rightarrow$ à $\neg$, à $\neg A\Gamma,$— $A \rightarrow$ qu $\perp$ e l $\dashv$ a p $A$ r.éDmaisnssecfeoucronnittepxater,ionntrfoa-b $\neg$ ri—queet $\neg$ l $A$'on(ctairre $A\perp\rightarrow$, d $\perp$ onyc

**Rédaction.** Supposons donnée une preuve de la prémisse $\Gamma,\neg A \dashv \perp$.
Étape 1. La règle intro- $\neg$ appliquée à cette prémisse donne

supposé
$\frac{\Gamma,\neg A \dashv \perp}{\Gamma \dashv \neg\neg A}$ intro- $\neg$

Étape 2. Posons $\Gamma^{\prime} = \Gamma, A \rightarrow \perp$. On prouve d'abord $\Gamma^{\prime} \dashv \neg A$ :

ax ax
$\frac{\Gamma^{\prime},A \dashv A \rightarrow \perp \Gamma^{\prime},A \dashv A}{\Gamma^{\prime},A \dashv \perp}\Gamma_{\prime} \dashv \neg A$ elim- $\rightarrow$ intro- $\neg$

Par ailleurs, l'étape 1 et la règle d'affaiblissement donnent $\Gamma^{\prime} \dashv \neg\neg A$. La règle elim- $\neg$, appliquée à la
formule $\neg A$ (c'est-à-dire avec les prémisses $\Gamma^{\prime} \dashv \neg A$ et $\Gamma^{\prime} \dashv \neg\neg A$), donne $\Gamma^{\prime} \dashv \perp$, puis elim- $\perp$ donne
$\Gamma^{\prime} \dashv A$ :
$\frac{\Gamma^{\prime} \dashv \neg A \Gamma^{\prime} \dashv \neg\neg A}{\Gamma^{\prime} \dashv \perp}$ elim- $\neg$

$\prime$ elim- $\perp$
$\Gamma \dashv A$

est uÉntaapxeio3m. Peadrei $D$ nt,rod-o $\rightarrow$ nc, $\Gamma\Gamma \dashv\dashv \left((AA\rightarrow\rightarrow\perp\perp\right)\rightarrow\rightarrow AA$.$)$ L $\rightarrow$'in $A$ st;aenlcime -d $\rightarrow$ e lcaolnociludte:Peirce $((A \rightarrow \perp) \rightarrow A) \rightarrow A$

Peirce $\frac{\Gamma^{\prime} \dashv A}{\Gamma \dashv (A \rightarrow \perp) \rightarrow A}$ intro- $\rightarrow$
$\frac{\Gamma \dashv ((A \rightarrow \perp) \rightarrow A) \rightarrow A}{\Gamma \dashv A}$ elim- $\rightarrow$

tTioenunteesntleàs $D$ rè,gleetsluatrilèigséleesra—n'aaxj,amaffa,isinéttréo-e $\neg$ m,pelloiymé-e $\neg$:, elim- $\perp$, intro- $\rightarrow$, elim- $\rightarrow$ et Peirce — appar-

le raisonnement par l'absurde est dérivable dans $D.$

$\square$

**Commentaire du correcteur.** La question est la plus technique du problème; trois points la
décident. (i) Il faut partir de la prémisse supposée $\Gamma,\neg A \dashv \perp$ et non la reprouver : c'est la définition
même de la dérivabilité rappelée par l'énoncé. (ii) L'instance de Peirce suggérée impose de prendre
$B$ pdiosut$:=$ irnqcu $\perp$ toe,isde—lolneclj'oéduqeeufilvaeairrleeônlaecpedpesaér $\neg$ ma $A$ îat,rnetmiqlaauisefoadrtmeteulnalteiQo $A$ n3,0 $\rightarrow A$ ne $\rightarrow\perp$ ped $\perp$ ramnestet $\neg$ lep $A$ acsosnodtneetxldteeesu:éxcchf'eoasrntmgeluarleQdsa3sn0ysnqtuaunxieieqpxupreemliuqevuneet,

il faut passer de l'une à l'autre par intro- $\neg$, comme à l'étape 2. (iii) Le passage du contexte $\Gamma$ au
contexte $\Gamma^{\prime}$ requiert l'affaiblissement, présent dans $D_{P}$ donc dans $D$. On peut, en variante, employer
ltaourtèegsleprcéuste,ndteosntdal'nésno $D$ n.cé a montré qu'elle est dérivable à partir de ax, intro- $\rightarrow$ et elim- $\rightarrow$, règles

**Question 41**

**Stratégie.** On confronte les Q39 et Q40 : chacune montre qu'une règle absente d'un système est
dérivable dans l'autre. On en déduit l'égalité des ensembles de séquents prouvables, par induction
sur les arbres de preuve.
**Rédaction.** Réponse. Les systèmes $D$ et $D_{P}$ ont exactement la même puissance déductive : un
séquent est prouvable dans $D$ si et seulement s'il est prouvable dans $D_{P}$. Autrement dit, dans la
déduction naturelle classique, on peut remplacer le raisonnement par l'absurde par la loi de Peirce
sans rien gagner ni rien perdre.
Justification. Rappelons que $D$ est obtenu à partir de $D_{P}$ en retirant ra et en ajoutant Peirce;
les deux systèmes partagent donc toutes les autres règles.
— Toute preuve de $D$ se traduit dans $D_{P}$. Les règles de $D$ autres que Peirce sont des règles de $D_{P}$,
et Peirce est dérivable dans $D_{P}$ (Q39). En remplaçant, dans un arbre de preuve de $D$, chaque
feuille « Peirce » par l'arbre construit à la Q39, on obtient un arbre de preuve du même séquent
n'utilisant que des règles de $D_{P}$ (formellement : induction structurelle sur l'arbre de preuve).

— Toute preuve de $D_{P}$ se traduit dans $D$. Les règles de $D_{P}$ autres que ra sont des règles de $D$, et
ra est dérivable dans $D$ (Q40) : on remplace chaque application de ra par le fragment d'arbre
construit à la Q40, appliqué à la preuve de sa prémisse fournie par l'hypothèse d'induction.
Les deux systèmes prouvent donc les mêmes séquents. On peut ajouter que $D$ est correct : toutes
ses règles le sont — celles de $D_{I}$ par la Q35, les règles d'introduction et d'élimination de $\wedge$, $\vee$, $\neg$ et
$\perp$ par des vérifications du même type — de sorte que, par la Q36, tout séquent prouvable dans $D$
vérifie $\Gamma \vert= F$.

$D$ et $D_{P}$ sont deux présentations du même système : la loi de Peirce et le raisonnement par l'absurde y jouent le même rôle.

$\square$

**Commentaire du correcteur.** La réponse attendue est une équivalence des deux systèmes, et
elle exige les deux sens : la Q39 seule ne donne qu'une inclusion. Il faut aussi dire comment on passe
d'une dérivabilité de règle à une équivalence de systèmes — par substitution des fragments d'arbre,
c'est-à-dire par induction sur la preuve. Deux excès à éviter : affirmer que les deux systèmes sont
« complets », ce qui est un théorème hors programme et n'est pas ce que les questions ont établi;
et conclure que $D_{I}$ tout entier équivaut à $D_{P}$, ce qui est faux tel quel puisque $D_{I}$ ne parle que des
formules de $S_{I}$ (c'est la Q33 qui rétablit le pont, au niveau des formules et non des preuves). Ce que
le problème a montré est plus fin et mérite d'être dit en une phrase : ce sont ra, ou la loi de Peirce,
qui confèrent au système son caractère classique; les règles restantes, purement implicationnelles, ne
suffisent pas à prouver la loi de Peirce.

correction des règles (Q35)
puis induction sur la preuve (Q36)

**Syntaxe Sémantique**
**(arbre** $\Gamma$ **d** $\dashv$ **e** $F$ **preuve) (va** $\Gamma$ **lu** $\vert=$ **ati** $F$ **ons)**

complétude : hors programme,
non utilisée ici

Q37 : on réfute un arbre de preuve en travaillant à droite —
une valuation satisfaisant $\Gamma$ et réfutant $F$ interdit toute preuve correcte.

**Figure 6** – Articulation des questions 35 à 37 : la correction transporte la prouvabilité vers la
conséquence sémantique; c'est en contraposant ce transport que l'on invalide l'arbre de la Q37.

**FIN**
