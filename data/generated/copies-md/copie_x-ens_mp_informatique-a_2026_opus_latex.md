# Concours X-ENS 2026 — Informatique A — Filière MP

Corrigé rédigé : Bases de données de vecteurs

Corrigé de concours

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

**Thème et fil directeur.** Le sujet étudie trois implémentations d'une base de données de vecteurs,
chacune visant la recherche des plus proches voisins d'une requête. La **Partie I** traite des vecteurs
de bits (reconnaissance d'extraits musicaux via l'indice de Jaccard et le MinHash). La **Partie II**
construit les listes à sauts puis les graphes hiérarchiques navigables, avec une analyse probabiliste
du coût de recherche. La **Partie III** approche la distance euclidienne par quantification de produit
fondée sur les $k$-moyennes. Les trois parties sont indépendantes.

**Comment lire ce document.** Les rapports des sessions antérieures sont constants : « la stratégie
consistant à survoler le sujet en ne répondant qu'aux questions les plus simples ne peut pas aboutir
à une note correcte ». On ne trouvera donc ici aucune cartographie des questions rentables : toutes
les questions sont traitées dans l'ordre.
• Le sujet indique lui-même qu'aucune question de code ne dépasse une douzaine de lignes : une
solution beaucoup plus longue trahit une erreur d'approche.
• Le code n'emploie que les constructions de la liste close du programme (pas de `downto`, ni
`incr`/ `decr`, absents du §A.1 et non rappelés par l'énoncé).
• Les analyses de fonctions récursives sont menées par récurrence explicite, avec cas de base et
hérédité, comme le rapport 2024 l'exige.
## Partie I. Reconnaissance automatique d'extraits musicaux

**Question I.1**

**Stratégie.** On identifie le problème connu sous-jacent, puis on borne le coût de la recherche naïve
en comptant le nombre de positions candidates et le coût d'une comparaison.
**Rédaction.** Déterminer si une musique de durée $D$ est exactement un extrait d'une musique de
durée $T$ revient à chercher une occurrence d'un motif dans un texte : c'est le problème de recherche
de motif (pattern matching). En voyant chaque colonne (instant) du spectrogramme comme une «
lettre » de l'alphabet $\{0,1\}^{F}$, on cherche le mot de longueur $D$ dans le mot de longueur $T$.

Recherche naïve : pour chaque position de départ $t \in \{0,...,T -D\}$ (soit $T -D +1$ positions),
on compare la sous-matrice $F \times D$ de l'extrait à la fenêtre correspondante ; dans le pire cas cette
comparaison examine les $F \cdot D$ cases. Le coût total dans le pire cas est donc

$O\bigl(F \cdot D \cdot (T - D + 1)\bigr),$

soit $O(F \cdot D \cdot T)$ puisque $T > D$. $\square$

on glisse la fenêtre
texte : $T$ colonnes, hauteur $F$

fenêtre $D$

Figure 1: Recherche naïve d'un motif de $D$ colonnes dans un texte de $T$ colonnes : $T - D + 1$
positions, chacune coûtant $F \cdot D$ comparaisons.

**Commentaire du correcteur.** Piège : nommer le problème (pattern matching) et justifier la
complexité par le décompte des positions ; ne pas oublier le facteur $F$ (hauteur des colonnes) et ne
pas confondre « fenêtre glissante » avec un unique balayage.

**Question I.2**

**Stratégie.** Double parcours de la matrice ; on accumule les paires $(f,t)$ dont la case vaut `'x'`. On
parcourt à rebours en préfixant pour obtenir directement la liste dans l'ordre croissant.

**Rédaction.**
```
let to_sparse (s : spectrogram) : sparse =
let res = ref [] in
let n = Array.length s in
for i = 0 to n - 1 do
let m = Array.length s.(i) in
for j = 0 to m - 1 do
if s.(n - 1 - i).(m - 1 - j) = 'x'
then res := (n - 1 - i, m - 1 - j) :: !res
done
done;
!res
```
$\square$

**Commentaire du correcteur.** Piège : comparer à un caractère `'x'` (et non à une chaîne), et
respecter l'ordre $(f,t) = (i,j)$ de l'énoncé.

**Question I.3**

**Stratégie.** Chaque entier $i$ de la liste met le bit $i$ à $1$. Comme la liste est sans doublons, les bits
allumés sont deux à deux distincts : l'addition `+` suffit (pas de retenue), ce qui évite le `lor` non listé
dans les rappels du sujet.

**Rédaction.**
```
let convert (l : int list) : int =
List.fold_left (fun acc i -> acc + (1 lsl i)) 0 l
```
Comme les $i$ sont distincts, les $1$ `lsl` $i$ portent sur des bits différents ; la somme coïncide alors avec
le « ou » bit à bit et code exactement le sous-ensemble. $\square$

**Commentaire du correcteur.** Piège : l'hypothèse « sans doublons » est indispensable pour
remplacer le « ou » bit à bit par une addition.

**Question I.4**

**Stratégie.** L'intersection ensembliste est le « et » bit à bit.

**Rédaction.**
```
let inter (a : int) (b : int) : int = a land b
```
Le bit $i$ de `a land b` vaut $1$ ssi $i$ est dans $a$ et dans $b$ : c'est bien l'intersection. $\square$

**Commentaire du correcteur.** Aucune difficulté.

**Question I.5**

**Stratégie.** On retire un par un le bit de poids faible avec l'indication $b \wedge (-b)$, en comptant les
retraits : le nombre d'itérations est exactement le cardinal. La preuve repose sur un invariant reliant
le compteur au nombre de bits restants.

**Rédaction (a).**

`let size (n : int) : int =`
`let count = ref 0 in`
`let b = ref n in`
`while !b <> 0 do`
`count := !count + 1;`
`b := !b - (!b land (- !b))`
`done;`
`!count`

Complexité. `!b land (-!b)` isole le bit de poids faible de `!b` ; le soustraire éteint exactement ce bit,
donc chaque itération diminue de $1$ le nombre de bits à $1$. Le nombre d'itérations est donc égal au
cardinal $s$ du sous-ensemble, et chaque itération est en $O(1)$ : la complexité est $O(s)$, linéaire dans
la taille de l'ensemble représenté. $\square$

**Rédaction (b) — correction.** Notons $s$ le nombre de bits à $1$ de $n$ et, pour un entier $x \geq 0$,
$pc(x)$ son nombre de bits à $1$. On considère l'invariant, vérifié au début de chaque tour de boucle :

$(\mathcal{I})$ `!count` $+ pc($`!b`$) = s$ et `!b` $\geq 0.$

Initialisation. `count` $= 0$, `b` $= n$ : $(\mathcal{I})$ s'écrit $0 + pc(n) = s$, vrai.
Hérédité. Si `!b` $/= 0$, retirer le bit de poids faible fait passer $pc($`!b`$)$ à $pc($`!b`$)-1$ tandis que `count`
augmente de $1$ ; la somme est préservée, et `!b` décroît strictement en restant positif.
Terminaison. `!b` décroît strictement à valeurs entières positives : la boucle s'arrête,
nécessairement quand `!b` $= 0$. Alors $(\mathcal{I})$ donne `!count` $+ pc(0) = s$, c'est-à-dire `!count` $= s$. La
fonction renvoie donc le cardinal. $\square$

**Commentaire du correcteur.** Pièges : justifier que $b \wedge (-b)$ éteint un seul bit (d'où la
linéarité), et énoncer un invariant qui relie le compteur au nombre de bits restants, sans lequel la
correction n'est pas établie. La terminaison mérite d'être dite (variant : `!b` strictement décroissant).

**Question I.6**

**Stratégie.** Les deux listes étant strictement croissantes, on procède comme la fusion du tri fusion :
on compare les têtes et on avance dans la liste dont la tête est la plus petite.

**Rédaction (a).**

```
let rec sparse_inter (a : 'a list) (b : 'a list) : int =
match a, b with
| [], _ | _, [] -> 0
| x :: a', y :: b' ->
if x = y then 1 + sparse_inter a' b'
else if x < y then sparse_inter a' b
else sparse_inter a b'
```
La fonction est polymorphe (types `'a` quelconques dotés de `=` et `<`), donc s'applique aux entiers
comme aux $d$-uplets. $\square$

**Rédaction (b) — complexité.** À chaque appel récursif, on retire au moins une tête (les deux
dcdhaaanncssullneesecfflaoesncgdtuu'éaegunartlsiutdén,ensuodnmeeubsxreeulilbseotesrsinn.éodne).coLme pnaormaibsroenstoetnal $O$ d $($' $1$ a$)$ p.pLealsceosmt pdloenxcitémeasjtor $O$ é $(\vert$ p $a$ a $\vert$ r $+\vert\vert ab\vert\vert)+$, l $\vert$ i $b$ n $\vert$ é $+$ air $\square1$ e,

**Commentaire du correcteur.** Piège : ne pas repartir d'une recherche de chaque élément de
$a$ dans $b$ (ce serait quadratique) ; c'est l'hypothèse « listes triées » qui autorise la fusion linéaire.

**Question I.7**

**Stratégie.** On convertit `sp` en tableau pour un accès indicé en $O(1)$, puis on énumère les paires
ordonnées d'occurrences et on retient les triplets dont l'écart temporel est dans $]0,\Delta]$.

**Rédaction (a).**
```
let tosignature (sp : sparse) (delta : int) : signature =
let a = Array.of_list sp in
let n = Array.length a in
let res = ref [] in
for i = 0 to n - 1 do
let (f1, t1) = a.(i) in
for j = 0 to n - 1 do
let (f2, t2) = a.(j) in
let d = t2 - t1 in
if d > 0 && d <= delta then res := (f1, f2, d) :: !res
done
done;
!res
```
Chaque triplet $(f_{1},f_{2},\delta)$ ajouté correspond à une paire d'occurrences $(f_{1},t_{1})$, $(f_{2},t_{1} + d)$ avec $0 <$
$d \leq \Delta$ : c'est bien la définition (1) de $S_{\Delta}(M)$. $\square$

**Rédaction (b) — complexité.** `Array.of_list` coûte $O(n)$. Les deux boucles imbriquées
effectuent $n^{2}$ tours, chacun en $O(1)$ (accès indicés, test, ajout en tête). Le coût total est $O(n^{2})$,
comme demandé. $\square$

**Commentaire du correcteur.** Piège : la condition doit être $0 < d \leq \Delta$ (écart strictement
positif). La liste renvoyée peut contenir des doublons ; sémantiquement $S_{\Delta}(M)$ est un ensemble,
mais l'énoncé n'exige pas la déduplication (et l'exiger romprait le $O(n^{2})$).

**Question I.8**

**Stratégie.** On veut compter les paires $(i,j)$, $i < j$, telles que $0 < t_{j} - t_{i} \leq \Delta$, en un seul parcours.
Comme `sp` est trié par temps strictement croissant, on maintient une file des temps encore « dans

la fenêtre » : à l'arrivée de $t$, on retire de la tête les temps trop anciens, et le nombre de triplets se
terminant en $t$ est la longueur courante de la file.

**Rédaction (a).**
```
let signature_size (sp : sparse) (delta : int) : int =
let q = Queue.create () in
let count = ref 0 in
List.iter (fun (_, t) ->
while Queue.length q > 0 && t - Queue.peek q > delta do
Queue.drop q
done;
count := !count + Queue.length q;
Queue.push t q
) sp;
!count
```
(On utilise `Queue.length`, `Queue.peek`, `Queue.drop`, `Queue.push`, tous rappelés par le sujet.) $\square$

**Rédaction (b) — correction et complexité.** Correction. Comme les $t_{i}$ sont distincts et
croissants, pour tout couple $i < j$ on a $t_{j} - t_{i} > 0$ : la seule contrainte à vérifier est $t_{j} - t_{i} \leq \Delta$.
À l'arrivée de $t = t_{j}$, la boucle `while` défile exactement les temps $t_{i}$ tels que $t_{j} - t_{i} > \Delta$ ; il reste
dans la file les temps $t_{i} < t_{j}$ avec $0 < t_{j} - t_{i} \leq \Delta$, c'est-à-dire exactement les partenaires légitimes
de $t_{j}$. On ajoute donc `Queue.length q` triplets, puis on insère $t_{j}$. En sommant sur $j$, on obtient
l $[$ e $(1$ n$,1$ o$)$ m$;.$ b$.$ r$.$ e$;$ t $($ o $5$ t$,$ a $5$ l$)]$ d, e $\Delta$ tr $=$ ip $1$ le $0$ tsdo $\vert Sn_{\Delta}$ ne $(M0 +)\vert$. $1$ O $+$ n $2$ v $+$ ér $3$ ifi $+$ e $4$ su $=$ r $1$ le $0$ s. exemples : $[(1,1);(5,5)]$, $\Delta = 3$ donne $0$ ;

Complexité. Chaque temps est enfilé une fois et défilé au plus une fois ; toutes les opérations de
file sont en $O(1)$. Le coût est donc $O(n)$ (un seul parcours, amortissement des défilements), $n$ étant
la longueur de `sp`. $\square$

**Commentaire du correcteur.** Pièges : le sujet ne rappelle pas `Queue.is_empty` ; on teste
donc `Queue.length q > 0`. Il faut aussi bien argumenter l'amortissement (chaque élément défilé au
plus une fois) pour justifier le $O(n)$ malgré la boucle `while` interne.

**Question I.9**

**Stratégie.** On raisonne sur la répartition des écarts temporels $t_{i}^{\prime} - t_{i}$ des triplets partagés.

$\prime(A)$
**Rédaction.** C'est la musique $A$. Pour $A$, les trois écarts $t_{i} -t_{i}$ sont tous égaux (histogramme
concentré sur la valeur $1$) : les triplets communs apparaissent avec un décalage temporel constant, ce
qui est la signature d'un véritable alignement (l'extrait $M$ est $A$ décalée dans le temps). Pour
$B$, les écarts sont dispersés ( $3,8,12$) : aucun décalage global ne fait coïncider les triplets, les
cporrérseesnpteonudnaenccoeshésroenntcefotretmuiptoerse.lleB.ien que $\vert S_{\Delta}(M) \cap S_{\Delta}(A)\vert = \vert S_{\Delta}(M) \cap S_{\Delta}(B)\vert = 3$, seule $\square A$

nb nb

3 3
2 2
1 1
$\prime(A) \prime(B)$
$t_{i} - t_{i} t_{i} - t_{i}$
$A$ : écarts identiques ( $= 1$) $B$ : écarts dispersés

Figure 2: Un décalage temporel constant (à gauche) atteste un vrai alignement de $M$ avec $A$ ; la
dispersion (à droite) trahit des coïncidences.

**Commentaire du correcteur.** Piège : conclure sur le seul cardinal $3$ (identique pour $A$ et $B$)
est insuffisant ; l'argument décisif est la concentration des écarts (décalage constant).

**Question I.10**

**Stratégie.** On identifie l'événement $\{minHash(h)(A) = minHash(h)(B)\}$ à l'événement « l'élément
de $A \cup B$ de plus petit rang appartient à $A \cap B$ », puis on invoque l'uniformité de la permutation
aléatoire $h$.
**Rédaction (a).** On suppose $A\cup B /= \varnothing$ (sinon $J$ n'est pas défini). Soit $x^{\star} = argmin_{x\in A\cup B} h(x)$
; comme $h$ est une permutation, les valeurs $h(x)$ sont deux à deux distinctes, donc $x^{\star}$ est unique.
Montrons l'équivalence

$minHash(h)(A) = minHash(h)(B) \Leftarrow\Rightarrow x^{\star} \in A \cap B.$

( $\Leftarrow$) Si $x^{\star} \in A \cap B$ : puisque $x^{\star}$ réalise le minimum de $h$ sur $A \cup B \supseteq A$ et que $x^{\star} \in A$, on a
$minHash(h)(A) = h(x^{\star})$ ; de même $minHash(h)(B) = h(x^{\star})$. Les deux sont égaux.
( $\Rightarrow$) Par contraposée, si $x^{\star} \in/ A \cap B$ : comme $x^{\star} \in A \cup B$, supposons (sans perte de généralité)
$x^{\star} \in A\backslash B$. Alors $minHash(h)(A) = h(x^{\star})$, tandis que $x^{\star} \in/ B$ donc $minHash(h)(B) = min_{b\in B} h(b) >$
$h(x^{\star})$ (valeurs distinctes, $x^{\star}$ minimum strict sur $A \cup B \supseteq B$). Les deux diffèrent.

Enfin, $h$ étant une permutation uniforme, sa restriction à $A \cup B$ induit un ordre uniformément
distribué sur $A \cup B$ ; l'élément de plus petit rang $x^{\star}$ est donc uniforme sur $A \cup B$. D'où

$Pr\bigl(minHash(h)(A) = minHash(h)(B)\bigr) = Pr(x^{\star} \in A \cap B) = \frac{\vert A \cap B\vert}{\vert A \cup B\vert} = J(A,B). \square$

**Rédaction (b).** On tire $r$ fonctions de hachage indépendantes $h_{1},...,h_{r}$ et l'on résume chaque
ensemble (ici, chaque signature $S_{\Delta}$ de musique) par sa signature MinHash

$\bigl(minHash(h_{1})(S),...,minHash(h_{r})(S)\bigr) \in [N]^{r},$

cpdoreoorbtdaaoiblnlienliétfiéesxeqiud $r$ eenitdnieqduuéxepsenseidgnantnraetteudrdeeuesx $\vert$ c $S$ os $\vert$ iïgnn(cgaidatieunnretms véMamuiontiHr $J$ ea) $($ s. $A$ h$,$ eD $B$ s't$)$ apu;rnèspeas(rtaim)i,nadptéeopuurernsdcahannasqceub,eialicasoodfrerdaoc $J$ nt $($ in $A$ oén$,$ e $B$ dl$)$ ae,

d'autant plus précis que $r$ est grand (loi des grands nombres). Méthode : calculer la signature
MinHash de l'extrait, la comparer aux signatures (pré-calculées) des musiques de la base, estimer $J$
par la fraction d'accords, et renvoyer les musiques de plus grande similarité estimée. $\square$

**Commentaire du correcteur.** Pièges (question la plus délicate de la partie) : bien traiter
le cas $A \cup B = \varnothing$ ; établir l'équivalence par double implication avec l'argument du minimum strict
; et invoquer explicitement l'uniformité de la permutation pour conclure que $x^{\star}$ est uniforme sur
$A\cup B$. En (b), insister sur le double bénéfice : compression à taille fixe et estimation non biaisée de
Jaccard.
## Partie II. Listes à sauts et graphes hiérarchiques navigables

**Question II.1**

**Stratégie.** On suit les successeurs de l'étage $0$ (liste chaînée triée usuelle) depuis le nœud factice,
en comptant les nœuds atteints.

**Rédaction.**
```
let skip_length (skl : skip_list) : int =
```

`let rec aux node acc =`
`match node.successors.(0) with`
`| None -> acc`
```
| Some next -> aux next (acc + 1)
in
aux skl.init_node 0
```
On part du nœud factice (non compté) et l'on suit l'étage $0$, qui contient toutes les valeurs. $\square$

**Commentaire du correcteur.** Piège : compter à l'étage $0$ (toutes les valeurs y sont présentes)
et exclure le nœud factice. En version impérative, penser à écrire `(!cur).successors` (le champ se
lie plus fort que `!`).

**Question II.2**

**Stratégie.** Une valeur est présente à l'étage $\ell$ ssi son `random_level` vaut au moins $\ell$ ; on calcule
cette probabilité.
**Rédaction.** La fonction `random_level` incrémente le niveau tant qu'un tirage de Bernoulli de
paramètre $p$ réussit ; le nombre d'incréments est le nombre de succès consécutifs. Comme le nombre
d'étages est supposé non borné, la valeur atteint le niveau $\ell$ ssi les $\ell$ premiers tirages réussissent,
d'où $Pr($ niveau $\geq \ell) = p^{\ell}$. Par linéarité de l'espérance sur les $n$ valeurs (indicatrices de présence), le
nombre moyen de valeurs présentes à l'étage $\ell$ est

$np^{\ell}. \square$

**Commentaire du correcteur.** Piège : « présent à l'étage $\ell$ » = « niveau tiré $\geq \ell$ » (probabilité
$p^{\ell}$, pas $p^{\ell}(1 - p)$ qui serait « exactement $\ell$ »).

**Question II.3**

**Stratégie.** On part du nœud factice à l'étage initial ; à chaque étage on avance tant que le successeur
porte une valeur $< v$, sinon on descend d'un étage ; on conclut à l'étage $0$.

**Rédaction (a).**
```
let search (skl : skip_list) (v : int) : skip_node option =
let rec descend node level =
match node.successors.(level) with
| Some nx when nx.value = v -> Some nx
| Some nx when nx.value < v -> descend nx level
| _ -> if level = 0 then None else descend node (level - 1)
in
descend skl.init_node skl.init_level
```
$\square$

**Rédaction (b) — correction.** `descend` étant récursive, on raisonne par récurrence. Posons
l'invariant

$\mathcal{I}($ `node`$,$ `level`$) : v$ est dans la liste $\Leftarrow\Rightarrow v$ apparaît à l'étage $0$ strictement à droite de `node`$,$

et notons $\mu($ `node`$,$ `level`$)$ le couple formé du niveau `level` et du nombre de nœuds de l'étage $0$
situés à droite de `node`, ordonné lexicographiquement. Démontrons par récurrence forte sur $\mu$ que
si $\mathcal{I}($ `node`$,$ `level`$)$ vaut à l'appel, alors `descend node level` renvoie `Some nx` avec `nx.value` $= v$ si
$v$ est présente, et `None` sinon.

Cas de base $\mu = (0,0)$ : `node` est le dernier nœud de l'étage $0$, son successeur est `None`, la
troisième branche renvoie `None` ; et $\mathcal{I}$ dit qu'alors $v$ est absente. Conforme.

Hérédité. Supposons le résultat acquis pour tout état de mesure $< \mu$.
• Si le successeur `nx` vérifie `nx.value` $= v$, la fonction renvoie `Some nx` : correct sans appel récursif.

• Si `nx.value` $< v$, l'appel `descend nx level` a une mesure strictement plus petite (même étage,
un nœud de moins à droite). L'invariant est préservé : aucune valeur $\leq$ `nx.value` $< v$ n'est
perdue en avançant, puisque les listes sont triées.
• Sinon ( `nx` absent ou `nx.value` $> v$) et si `level` $> 0$, l'appel `descend node (level-1)` a une
mesure strictement plus petite (étage inférieur). L'invariant est préservé : les nœuds de l'étage
`level` formant un sous-ensemble de ceux de l'étage `level`$-1$, sauter par-dessus `nx` à l'étage
supérieur n'aurait pu franchir aucune occurrence de $v$, qui serait $<$ `nx.value`.
• Sinon ( `level` $= 0$) la fonction renvoie `None` ; à l'étage $0$ tous les nœuds sont présents, donc $v$, qui
serait strictement entre `node` et `nx`, n'existe pas.

La mesure décroissant strictement à chaque appel, la récurrence est fondée et la terminaison acquise.
L'appel initial `descend skl.init_node skl.init_level` vérifie $\mathcal{I}$ (le nœud factice précède toute la
liste), d'où la correction. $\square$

**Rédaction (c) — complexité.** À chaque étape on avance (le nœud courant progresse
strictement dans l'ordre de l'étage $0$) ou l'on descend d'un étage. Comme les successeurs pointent
toujours vers l'avant, le nœud courant ne recule jamais : il y a au plus $n - 1$ avancées et au plus $L$
descentes. Dans le pire cas, la complexité est donc

$O(n + L). \square$

**Commentaire du correcteur.** Pièges : ne pas balayer naïvement l'étage $0$ ; pour la complexité
pire cas, remarquer que le nœud courant est monotone (d'où $O(n + L)$, à ne pas confondre avec le
coût moyen $O(log n)$ des questions suivantes).

**Question II.4**

**Stratégie.** On parcourt le chemin de recherche à rebours et on fait une analyse au premier pas :
à chaque pas inverse, on monte d'un étage avec probabilité $p$, on se déplace horizontalement avec
probabilité $1 - p$.

**Rédaction.** Plaçons-nous sur un nœud du chemin inversé, à un certain étage, et considérons le
pas de recherche qui y a conduit (dans le sens direct). Deux cas :
• ce pas était une descente de l'étage supérieur vers l'étage courant, au même nœud : cela se
produit lorsque ce nœud est présent à l'étage supérieur, ce qui, conditionnellement à sa présence
à l'étage courant, a lieu avec probabilité $p$ (la loi géométrique des niveaux est sans mémoire). À
rebours, ce pas fait monter d'un étage ;
• sinon (probabilité $1 - p$), ce pas était un déplacement horizontal au même étage ; à rebours il
reste au même étage.

Notons $C_{\ell}$ le nombre moyen de pas pour monter de $\ell$ étages. L'analyse au premier pas donne

$C_{\ell} = 1 + pC_{\ell-1} + (1 - p)C_{\ell}, C_{0} = 0.$

D'où $pC_{\ell} = 1+pC_{\ell-1}$, soit $C_{\ell} = \frac{1}{p} +C_{\ell-1}$ pour $\ell \geq 1$. Récurrence sur $\ell$ : cas de base $C_{0} = 0 = 0/p$
; hérédité, si $C_{\ell-1} = (\ell - 1)/p$ alors $C_{\ell} = \frac{1}{p} + \frac{\ell-1}{p} = \frac{\ell}{p}$. D'où, pour tout $\ell \geq 0$ :

$C_{\ell} = \frac{\ell}{p} . \square$

chemin de recherche parcouru à rebours
étage 2

étage 1
$p$ : montée
étage 0
$1 - p$ : horizontal

Figure 3: À rebours : chaque pas monte d'un étage avec probabilité $p$, reste au même étage
(déplacement horizontal) avec probabilité $1 - p$.

**Commentaire du correcteur.** Pièges (question difficile) : justifier que la probabilité de «
monter » est $p$ conditionnellement à la présence à l'étage courant (absence de mémoire de la loi
géométrique) ; poser proprement la récurrence au premier pas avec le terme $(1 - p)C_{\ell}$ qui « boucle
» sur $C_{\ell}$.

**Question II.5**

**Stratégie.** On coupe l'analyse à un étage seuil $\ell^{\star}$ où l'espérance du nombre de nœuds vaut $1$ : sous
ce seuil on applique $C_{\ell}\star$, au-dessus on majore par le nombre attendu de nœuds présents.
**Rédaction.** Posons $\ell = log_{1/p} n = \frac{logn}{log(1/p)}$, de sorte que $p = 1/n$. Le nombre moyen de pas
$\star \ell^{\star}$

de la recherche (égal à celui du chemin inversé) se décompose :
• pour monter de l'étage $0$ à l'étage $\ell^{\star}$ : d'après la question II.4, $C_{\ell}\star = \frac{\ell^{\star}}{p} = \frac{1}{plog(1/p)} log n =$

$O(log n)$ ;
• au-dessus de $\ell^{\star}$ : le nombre de pas est majoré par le nombre total de nœuds présents aux étages
$\geq \ell^{\star}$, dont l'espérance vaut, d'après II.2,

$\sum_{\ell\geq\ell^{\star}} np \leq np \cdot \frac{1}{1 - p} = \frac{1}{1 - p} = O(1).$
$\ell \ell^{\star}$

En sommant, le nombre moyen d'étapes est $O(log n) + O(1) = O(log n)$. $\square$
$\ell^{\star}$
**Commentaire du correcteur.** Piège classique : découper à l'étage seuil $p = 1/n$. Sans ce
découpage, on ne contrôle pas les étages supérieurs ; la somme géométrique $\sum_{\ell\geq\ell}\star np^{\ell}$ y est bornée
par une constante.

**Question II.6**

**Stratégie.** On réutilise la descente de `search` mais en mémorisant, dans un tableau `update`, le
dernier nœud visité à chaque étage (le futur prédécesseur) ; on insère ensuite le nouveau nœud aux
étages $0,...,\ell$.
**Rédaction (a).** La valeur est présente exactement aux étages $0,...,\ell$ où $\ell$ est tiré par
`random_level`. À chacun de ces $\ell + 1$ étages, on redirige un seul successeur (celui du prédécesseur
à cet étage). Il suffit donc de modifier au plus

$\ell + 1 \leq L =$ `max_level` $+ 1$

successeurs existants (auxquels s'ajoute le remplissage du tableau de successeurs du nouveau nœud).
$\square$

**Rédaction (b).**

```
let insert (skl : skip_list) (v : int) : unit =
let lvl = random_level p skl.max_level in
let new_node = create_node skl.max_level v in
let update = Array.make (skl.max_level + 1) skl.init_node in
let rec advance node level =
match node.successors.(level) with
| Some nx when nx.value < v -> advance nx level
| _ -> node
in
let node = ref skl.init_node in
(* meme descente que search, en memorisant le predecesseur par etage *)
for i = 0 to skl.init_level do
let level = skl.init_level - i in
node := advance !node level;
update.(level) <- !node
done;
(* splice du nouveau noeud aux etages 0..lvl *)
for level = 0 to lvl do
new_node.successors.(level) <- update.(level).successors.(level);
update.(level).successors.(level) <- Some new_node
done
```
La différence avec `search` est le tableau `update` qui retient, pour chaque étage, le prédécesseur du
point d'insertion ; le second bloc réalise le chaînage. Pour les étages compris entre `init_level+1`
et `lvl`, `update` garde sa valeur par défaut `init_node` (dont le successeur y est `None`), ce qui insère
correctement `new_node` en tête. Conformément à l'énoncé, on ne modifie pas `init_level`. $\square$

Commentaire du correcteur. Pièges : mémoriser les prédécesseurs à chaque étage (le tableau
`update`) et non un seul ; ordre du chaînage (d'abord `new_node.successors`, puis le successeur du
prédécesseur). On suppose une variable globale `p` accessible, comme le fait le sujet en fournissant
`random_level`.

Question II.7

Stratégie. Recherche gloutonne : à chaque étage, on se déplace vers un voisin strictement plus
proche de `query` tant qu'il en existe ; à défaut, on descend d'un étage ; à l'étage $0$, on renvoie le
nœud courant.

Rédaction (a).
```
let closest (query : vector) (g : hgraph) : int =
let l = Array.length g.(0) in (* nombre d'etages L *)
let current = ref 0 in
let level = ref (l - 1) in
let dcur = ref (dist query db.(!current)) in
let finished = ref false in
while not !finished do
let best = ref !current and dbest = ref !dcur in
List.iter (fun j ->
let dj = dist query db.(j) in
if dj < !dbest then begin dbest := dj; best := j end
) g.(!current).(!level);
if !best <> !current then begin
current := !best; dcur := !dbest (* deplacement au meme etage *)
```

`end else if !level = 0 then`
```
finished := true (* minimum local a l'etage 0 *)
else
level := !level - 1 (* on descend d'un etage *)
done;
!current
```
$\square$

**Rédaction (b) — complexité.** Une itération soit se déplace vers un nœud strictement
plus proche, soit descend d'un étage. Comme la distance à `query` décroît strictement à chaque
déplacement, aucun nœud n'est revisité : au plus $n-1$ déplacements ; et au plus $L$ descentes. Chaque
itération examine la liste d'adjacence du couple (nœud, étage) courant, jamais vue auparavant
(nœuds distincts à un étage donné, étages distincts sinon) : la somme des degrés parcourus est
bornée par $\sum_{\ell} 2\vert E_{\ell}\vert = 2\vert E\vert$, et chaque distance coûte $O(d)$. Au total :

$O\bigl(\vert E\vert \cdot d + n + L\bigr),$

le terme $\vert E\vert \cdot d$ (calculs de distance) dominant en général. $\square$

**Rédaction (c) — terminaison.** Non, il n'est pas nécessaire de marquer les nœuds. La distance
`dist` $($ `query`$,$ `db`$.(current))$ constitue un variant : elle décroît strictement à chaque déplacement,
ce qui interdit tout cycle au sein d'un étage (les valeurs de distance visitées sont strictement
décroissantes, donc les nœuds ne se répètent pas). Les descentes sont bornées par $L$. L'algorithme
termine donc sans marquage. $\square$

**Commentaire du correcteur.** Pièges : conformément à la figure 4, on effectue plusieurs
déplacements au même étage (flèches pleines) avant de descendre (flèche pointillée) ; ne descendre
qu'au minimum local. Pour la terminaison, exhiber le variant (distance strictement décroissante)
plutôt qu'invoquer un marquage inutile.
## Partie III. Quantification de produit

**Question III.1**

**Stratégie.** `Array.init_matrix` remplit directement chaque case $(i,j)$ par `dist2 db.(i) db.(j)`.

**Rédaction.**
```
let compute_all_dist2 (db : matrix) : square =
let n = Array.length db in
Array.init_matrix n n (fun i j -> dist2 db.(i) db.(j))
```
$\square$

**Commentaire du correcteur.** Piège : $D_{ij} = \Vert p_{i} -p_{j}\Vert^{2}$ est bien le carré de la distance, ce que
renvoie `dist2`. Coût $O(n^{2}d)$.

**Question III.2**

**Stratégie.** On calcule les $n$ distances au vecteur `query` et on prend le minimum.
**Rédaction.** Chaque appel `dist2 query db.(i)` coûte $O(d)$ ; il y en a $n$, plus la recherche du
minimum en $O(n)$. La complexité est
$O(n \cdot d). \square$

**Commentaire du correcteur.** Aucune difficulté ; ne pas oublier le facteur $d$.

Question III.3

Stratégie. Pour chaque vecteur de `db`, on cherche le centroïde le plus proche (argmin) et on l'inscrit
dans `centroid_of`.

Rédaction.
```
let pick (db : matrix) (centroids : matrix) (centroid_of : int array) : unit =
let n = Array.length db and k = Array.length centroids in
for i = 0 to n - 1 do
let best = ref 0 and dbest = ref (dist2 db.(i) centroids.(0)) in
for j = 1 to k - 1 do
let dj = dist2 db.(i) centroids.(j) in
if dj < !dbest then begin dbest := dj; best := j end
done;
centroid_of.(i) <- !best
done
```
(On suppose $k \geq 1$, sans quoi il n'y a pas de centroïde.) Coût $O(nk d)$. $\square$

Commentaire du correcteur. Piège : initialiser `dbest` avec le centroïde $0$ pour un vrai argmin
(et non avec une constante arbitraire).

Question III.4

Stratégie. On accumule pour chaque centroïde la somme des vecteurs qui lui sont affectés et leur
nombre, puis on divise. On évite l'aliasing en créant les accumulateurs par `Array.init`.

Rédaction.
```
let update (k : int) (db : matrix) (centroid_of : int array)
(centroids : matrix) : unit =
let n = Array.length db in
let d = Array.length db.(0) in
let sums = Array.init k (fun _ -> Array.make d 0.) in
let counts = Array.make k 0 in
for i = 0 to n - 1 do
let j = centroid_of.(i) in
sums.(j) <- vector_sum sums.(j) db.(i);
counts.(j) <- counts.(j) + 1
done;
for j = 0 to k - 1 do
if counts.(j) > 0 then
centroids.(j) <- vector_div sums.(j) (float_of_int counts.(j))
done
```
$\square$

Commentaire du correcteur. Piège majeur : `Array.make k (Array.make d 0.)` crée $k$
références vers le même tableau (aliasing) ; il faut `Array.init k (fun _ -> Array.make d 0.)`.
On laisse inchangé un centroïde de cluster vide, ce qui prépare la question III.5.

Question III.5

Stratégie. Un centroïde peut n'être le plus proche d'aucun vecteur.

Rédaction. Oui. Si un centroïde $j$ n'est le plus proche d'aucun vecteur de `db` (cluster vide),
alors `counts.(j)` $= 0$ et le code ne met pas $j$ à jour. Cela se produit par exemple si deux centroïdes
initiaux sont identiques, ou si un centroïde est plus éloigné de tous les points que les autres. Moins
de $k$ centroïdes peuvent donc être mis à jour. $\square$

Commentaire du correcteur. Piège : ne pas diviser par `counts.(j)` $= 0$ ; c'est précisément
le test `if counts.(j) > 0` qui rend le phénomène possible et le code correct.

Question III.6

Stratégie. On initialise les centroïdes aux $k$ premiers vecteurs (copie indépendante), puis on alterne
`pick` et `update` pendant `n_iter` itérations.

Rédaction.
```
let kmeans (db : matrix) (k : int) (n_iter : int) : int array * matrix =
let n = Array.length db in
let centroids = Array.init k (fun j -> Array.copy db.(j)) in
let centroid_of = Array.make n 0 in
for _ = 1 to n_iter do
pick db centroids centroid_of;
update k db centroid_of centroids
done;
(* retablit l'invariant apres le dernier update *)
pick db centroids centroid_of;
(centroid_of, centroids)
```
$\square$

Commentaire du correcteur. Piège : `Array.copy` à l'initialisation, faute de quoi modifier un
centroïde modifierait aussi le vecteur correspondant de `db`. Une itération = une affectation ( `pick`)
suivie d'une mise à jour ( `update`).

Question III.7

Stratégie. On découpe `db` en $m$ paquets via `submatrix`, on lance les $k$-moyennes sur chaque paquet
pour obtenir les codes $c_{\ell}$ et les centroïdes, puis $D_{ij}^{\prime}$ se lit comme une somme sur les paquets des
carrés de distances entre centroïdes affectés.

Rédaction.
```
let approx_dist (db : matrix) (k : int) (n_iter : int) (m : int) : square =
let n = Array.length db in
let packs = submatrix db m in
(* un couple (centroid_of, centroids) par paquet *)
let quant = List.map (fun pack -> kmeans pack k n_iter) packs in
Array.init_matrix n n (fun i j ->
List.fold_left (fun acc (centroid_of, centroids) ->
acc +. dist2 centroids.(centroid_of.(i)) centroids.(centroid_of.(j))
) 0. quant)
```
Pour le paquet $\ell$, `centroid_of.(i)` $= c_{\ell}(p_{i})$ et `dist2 centroids.(` $c_{\ell}(p_{i})$`) centroids.(` $c_{\ell}(p_{j})$`)` $=$
$d_{\ell}(c_{\ell}(p_{i}),c_{\ell}(p_{j}))$ ; le `fold_left` somme sur $\ell$, ce qui donne bien $D_{ij}^{\prime} = \sum_{\ell=1}^{m} d_{\ell}(c_{\ell}(p_{i}),c_{\ell}(p_{j}))$. $\square$

$p_{i} \in \mathbb{R}^{d}$ **paquet 1 paquet 2 paquet 3** $q(p_{i}) = (c_{1},c_{2},c_{3})$

$c1(p_{i}) \in [k] c2(p_{i}) \in [k] c3(p_{i}) \in [k]$

Figure 4: Quantification de produit : le vecteur est découpé en $m$ paquets, chacun remplacé par
l'indice de son centroïde ; $D_{ij}^{\prime}$ se calcule paquet par paquet.

**Commentaire du correcteur.** Piège : bien composer `submatrix`, `kmeans` et le `fold_left` ;
utiliser `+.` (flottants). L'énoncé encourage explicitement le découpage en plusieurs fonctions.

**Question III.8**

**Stratégie.** On dénombre les entrées du dictionnaire et le coût unitaire, puis on raisonne sur le
nombre de codes possibles et sur le coût des requêtes une fois le pré-calcul disponible.
**Rédaction (a).** Le dictionnaire contient une entrée par triplet $(\ell,a,b) \in \{1,...,m\} \times [k] \times [k]$,
dsoimite $m$ ns $k$ i $o^{2}$ ne $d$ n$/$ t $m$ ré,esc.alcCuhléaqeune $Od(_{\ell}d(/am,b\right)$. eCstoûutntoctaarlré: de distance euclidienne entre deux centroïdes de

$m \cdot k^{2} \cdot \frac{d}{m} = O\bigl(k^{2} d\bigr). \square$

**Rédaction (b).** $D_{ij}^{\prime}$ ne dépend de $i,j$ qu'à travers les codes $q(p_{i}),q(p_{j}) \in [k]^{m}$. Le nombre de
codes distincts est au plus $k^{m}$, donc le nombre de couples de codes est au plus $(k^{m})^{2} = k^{2m}$. Ainsi
les $D_{ij}^{\prime}$, pour $(i,j) \in [n]^{2}$, prennent au plus
$k^{2m}$

valeurs distinctes. $\square$

dreiccht **R** ieor **é** nc **d** nha **a** ei **c** rd **t** eu **i**, **o** cm **n** ailnc **(** ui **c** ml**)** eu**.** rm $D$ L$,_{i}^{\prime}$ e $l_{j}$ aspccoooumdrepsulen $cx^{\ell}$ i $j($ t $p$ é $fi^{i}$ x$)$ esétéctaonûttest $m$ ocakdésditeitonless( $Od^{\ell}\left(ma,)b$)$)$. eSnur $O$ le $($ s $1)n$ pcaarndciodnastuslt $j$ a,tipolnusdlua

$O(n \cdot m). \square$

**Rédaction (d).** Pour un vecteur nouveau $p \in \mathbb{R}^{d}$, on calcule d'abord son code $q(p) =$
$(dc/_{1}m(p$,$)$ s$,$ o$.$ i$.$ t$.,kc_{m}\cdot \left(dp/)m)$ :$)$ doapnérsacthioanqsu,eetpa $m$ qupeatq $\ell$ u,eotns,cdh'eorùch $m$ e $\cdot$ le $k$ p $\cdot$ l $($ u $d$ s$/$ p $m$ r$)$ oc $=$ he $O$ d $($ e $k$ s $dk)$.cPenutirsooïdnescoemnpdairmee $p$ nsaiuonx

$n$ vecteurs de `db` comme en (c), en $O(nm)$. Total :

$O\bigl(k d + nm\bigr). \square$

**Commentaire du correcteur.** Pièges : en (a), le coût unitaire est $O(d/m)$ (dimension d'un
paquet), d'où la simplification en $k^{2}d$ ; en (b), voir que $D_{ij}^{\prime}$ ne dépend que des codes ; en (d), ne
pas oublier l'étape supplémentaire de codage $O(kd)$ du nouveau vecteur, absente en (c) où les codes
sont déjà stockés.
