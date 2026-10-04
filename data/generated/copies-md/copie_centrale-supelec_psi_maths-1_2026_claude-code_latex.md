# Copie corrigée — Mathématiques 1

Concours Centrale-Supélec, session 2026 — filière PSI
Obtention de piles successifs lors de lancers d'une pièce

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de mathématiques de la filière PSI (millésime 2021, avec le programme de PCSI pour les acquis de
première année). Aucune statistique, aucune citation, aucun barème n'est attribué au jury : les
blocs « Commentaire du correcteur » signalent les pièges intrinsèques des questions et les exigences
de rigueur imposées par le programme.

**Thème et fil directeur.** Le sujet étudie le temps d'attente $X_{n}$ de la première série de $n$ « pile
» consécutifs lors de lancers indépendants d'une pièce déséquilibrée, puis la probabilité $P(A_{n,k})$
qu'une telle série apparaisse au cours des $k$ premiers lancers. Le mécanisme est toujours le même :
conditionner par la position du premier « face ». Cette décomposition fournit une récurrence linéaire
d'ordre $n$ à coefficients constants, et tout le sujet consiste à l'exploiter par trois voies successives —
résolution explicite ( $n = 2$), réduction matricielle ( $n = 3$), fonction génératrice ( $n$ quelconque) —
avant d'appliquer la même machinerie à la variante « au moins $n$ piles en $k$ lancers » de la partie D.
Le polynôme
$n$
$f(t) = t^{n} - q \sum_{i=1}^{i-1}p t^{n-i}$

défini dans l'introduction est le pivot caché du sujet : c'est exactement le polynôme caractéristique
de la récurrence, et donc de la matrice compagnon de la partie B. C'est lui qu'on retrouve en Q31,
Q42 et Q45.

**Conventions.** La pièce n'a que deux faces, donc $q = 1 - p$ ; on utilisera librement $p + q = 1$. Les
lancers sont indépendants et de même loi. Le polynôme caractéristique d'une matrice $M \in \mathcal{M}_{r}(\mathbb{K})$
est pris unitaire, $\chi_{M}(X) = det(XI_{r} -M)$ ; la question 19 de l'énoncé, qui impose $(X -p)\chi_{M}(X) =$
$X^{4} - X^{3} + qp^{3}$, confirme cette convention.

**Carte stratégique.** Le sujet compte 45 questions réparties en quatre parties de longueur
comparable, mais de rentabilité très inégale. La lecture de l'énoncé permet de repérer trois choses.
• **Trois blocs d'entrée à prendre sans faute** (environ la moitié des questions) : Q1–Q6, Q14–
Q17, Q29–Q30 et Q36–Q39. Ce sont les mêmes raisonnements écrits trois ou quatre fois — le
système complet d'événements « position du premier face » — et un candidat qui a compris la
partie A les traite mécaniquement. Q38 (Python) est une question de programmation directe, à
ne surtout pas laisser.
• **Trois charnières**, à traiter avec soin car tout ce qui suit en dépend : Q7–Q9 (racines du trinôme
et forme explicite de $P(X_{2} = k)$), Q18–Q20 (localisation des racines de $\chi_{M}$ et diagonalisabilité),
Q31–Q32 (choix de $t$ et majoration $P(X_{n} = k) \leqslant t^{k}$, qui donne le rayon de convergence en Q33).
• **Quatre questions difficiles**, à garder pour la fin : Q13 (variance, calcul long), Q24–Q25
(comparaison des modules), Q42 (récurrence d'ordre $n$ avec un $\alpha$ à construire), Q45 (question
ouverte de synthèse, qui ne demande aucun calcul et se rédige en quinze lignes : elle est très
rentable une fois la partie B comprise).

Ordre de traitement conseillé : partie A en entier, puis Q36–Q41 et Q43–Q44 (courtes et peu
coûteuses), puis la partie B, la partie C, et enfin Q42 puis Q45.
## A — Les cas où $n = 1$ et $n = 2$

**I — Le cas où** $n = 1$

**Question 1**

**Stratégie.** $X_{1}$ est le rang du premier « pile ». L'événement $(X_{1} = k)$ se décrit par un unique mot
de longueur $k$ ; l'indépendance des lancers donne sa probabilité. On reconnaîtra la loi géométrique.

**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. L'événement $(X_{1} = k)$ est réalisé si et seulement si les $k - 1$ premiers
lancers donnent face et le $k$-ième donne pile. Les lancers étant indépendants et de même loi,

$P(X_{1} = k) = q^{k-1}p.$

De plus $\sum_{k\geqslant1}^{k-1}q p = \frac{p}{1 - q} = \frac{p}{p} = 1$ (série géométrique de raison $q \in]0,1[$), donc $P(X_{1} = +\infty) =$

$1 - \sum_{k\geqslant1} P(X_{1} = k) = 0$. La variable $X_{1}$ est donc presque sûrement finie et

$X_{1} \hookleftarrow\rightarrow \mathcal{G}(p) : X_{1}(\Omega) = \mathbb{N}^{\ast}, \forall k \in \mathbb{N}^{\ast}, P(X_{1} = k) = q^{k-1}p, P(X_{1} = +\infty) = 0.$

$\square$

**Commentaire du correcteur.** Deux exigences que le programme rend incontournables. D'abord,
on ne peut pas se contenter d'écrire « $X_{1}$ suit une loi géométrique » : il faut décrire l'événement
$(X_{1} = k)$ et invoquer explicitement l'indépendance des lancers. Ensuite, l'énoncé autorise la valeur
$+\infty$ ; une loi n'est « donnée explicitement » que si l'on précise le poids de cette valeur. Ici la somme
des $P(X_{1} = k)$ vaut $1$, ce qui règle la question en une ligne — c'est justement le calcul que les
questions 10 et 33 reprendront dans les cas plus difficiles.

**Question 2**

**Stratégie.** La question demande de donner les résultats, c'est-à-dire de les énoncer sans
démonstration (la question 3 les fera démontrer). On restitue donc les formules de cours relatives à
la loi géométrique.

**Rédaction.** Pour $X_{1} \hookleftarrow\rightarrow \mathcal{G}(p)$ :

$\forall z \in \mathbb{C}, \vert z\vert < \frac{1}{q}, G_{X1}(z) = \frac{pz}{1 - qz}, E(X_{1}) = \frac{1}{p}, V (X_{1}) = \frac{q}{p^{2}}.$

Le rayon de convergence de la série entière définissant $G_{X1}$ vaut $1/q > 1$. $\square$

**Commentaire du correcteur.** Le programme de PSI demande explicitement de « savoir calculer
rapidement la fonction génératrice d'une variable aléatoire de Bernoulli, binomiale, géométrique, de
Poisson » : cette question doit être expédiée en trois lignes. L'erreur à éviter est la confusion avec la
variante $Y = X_{1} -1$ (nombre d'échecs, à valeurs dans $\mathbb{N}$), dont la fonction génératrice est $p/(1-qz)$
et l'espérance $q/p$. Ici $X_{1}$ est le rang du premier succès : $E(X_{1}) = 1/p$.

**Question 3**

**Stratégie.** Trois calculs de séries entières. Pour $G_{X1}$, c'est une série géométrique. Pour les
moments, on dérive terme à terme sur l'intervalle ouvert de convergence — légitime puisque le
rayon vaut $1/q > 1$, donc $1$ est intérieur — et on utilise $E(X) = G_{X}^{\prime}(1)$ et $E(X(X - 1)) = G_{X}^{\prime\prime}(1)$.

**R** ab **é** s **d** ol **a** u **c** m **ti** e **o** n **n** t**.** (séFrioengcétioomnégtréinqéureatdreicera.isPonou $\vert$ r $qzz\vert <\in 1\mathbb{C}$) eatvec $\vert z\vert < 1/q$, la série $\sum_{k\geqslant1} q^{k-1}pz^{k}$ converge

$G_{X1}(z) = \sum_{k=1}^{k-1}q pz^{k} = pz \sum_{k=1}^{+\infty}(qz)^{k-1} = \frac{pz}{1 - qz}.$
$+\infty$

Le rayon de convergence vaut donc $R = 1/q > 1$.
Espérance. La série entière $\sum_{k\geqslant1} P(X_{1} = k)z^{k}$ a un rayon $1/q > 1$ ; la série dérivée
$\sum_{k\geqslant1} kP(X_{1} = k)z^{k-1}$ a le même rayon, donc converge absolument en $z = 1$. Ainsi $\sum_{k} kP(X_{1} = k)$
converge : $X_{1}$ est d'espérance finie et $E(X_{1}) = G_{X1}^{\prime}(1)$. Or, en écrivant $G_{X1}(z) = -\frac{p}{q} + \frac{p}{q} \cdot \frac{1}{1 - qz}$,

on obtient
$G_{X1}^{\prime}(z) = \frac{p}{(1 - qz)^{2}}, G_{X1}^{\prime\prime}(z) = \frac{2pq}{(1 - qz)^{3}}.$

En $z = 1$, $1 - q = p$, d'où
$E(X_{1}) = G_{X1}^{\prime}(1) = \frac{p}{p^{2}} = \frac{1}{p}.$

Variance. La série dérivée seconde a encore le même rayon $1/q > 1$, donc $\sum_{k} k(k-1)P(X_{1} = k)$
converge : $X_{1}^{2}$ est d'espérance finie et $E\bigl(X_{1}(X_{1} - 1)\bigr) = G_{X1}^{\prime\prime}(1) = \frac{2pq}{p^{3}} = \frac{2q}{p^{2}}$. Par linéarité,

$E(X_{1}^{2}) = \frac{2q}{p^{2}} + E(X_{1}) = \frac{2q}{p^{2}} + \frac{1}{p},$

puis, par la formule de Kœnig-Huygens,

$V (X_{1}) = E(X_{1}^{2}) - E(X_{1})^{2} = \frac{2q}{p^{2}} + \frac{1}{p} - \frac{1}{p^{2}} = \frac{2q - 1 + p}{p^{2}} = \frac{q}{p^{2}},$

puisque $2q - 1 + p = 2q - 1 + (1 - q) = q$. $\square$

**Commentaire du correcteur.** Le point de rigueur, ici, n'est pas le calcul mais sa justification :
on n'a le droit de dériver terme à terme une série entière que sur l'intervalle ouvert de convergence,
et $1$ n'y appartient que parce que $R = 1/q > 1$. Une copie qui écrit directement $E(X) = G^{\prime}(1)$ sans
avoir constaté $R > 1$ utilise le théorème hors de ses hypothèses. Deuxième piège classique : oublier
que $G^{\prime\prime}(1)$ donne $E(X(X - 1))$ et non $E(X^{2})$ — d'où le terme $+E(X_{1})$ à ne pas perdre.

**II — Le cas où** $n = 2$

**Question 4**

**Stratégie.** Lecture directe de la définition : il faut au moins deux lancers pour observer deux piles
consécutifs.

**Rédaction.** L'événement $(X_{2} = 1)$ exigerait deux piles consécutifs au bout d'un seul lancer : il
est impossible, donc
$P(X_{2} = 1) = 0.$

L'événement $(X_{2} = 2)$ est réalisé si et seulement si les deux premiers lancers donnent pile ; par
indépendance,
$P(X_{2} = 2) = p^{2}.$

$\square$

**Commentaire du correcteur.** Question de mise en route. Le seul écueil est de croire que
$(X_{2} = 2)$ signifie « les deux premiers lancers donnent pile et pas avant » : il n'y a rien « avant », la
condition est bien $PP$ tout court.

**Question 5**

**Stratégie.** Si $X_{2} = k$ avec $k > 2$, c'est que la série $PP$ n'a pas été réalisée dès les deux premiers
lancers. On décrit donc le complémentaire de $\{PP\}$ dans l'ensemble des quatre résultats possibles
des deux premiers lancers.

**Rédaction.** Les deux premiers lancers donnent l'un des quatre résultats $FF$, $FP$, $PF$, $PP$. Si
le résultat était $PP$, alors deux piles consécutifs apparaîtraient pour la première fois au bout de $2$
lancers, soit $X_{2} = 2$, ce qui contredit $X_{2} = k > 2$. Réciproquement, chacun des trois autres résultats
est compatible avec $X_{2} = k$ pour un $k > 2$ convenable (il suffit de compléter par $P P$ au bon rang).
$\{\}\{\}$
L'ensemble cherché est donc
$\{FF, FP, PF\}$

c'est-à-dire tous les résultats sauf $PP$. $\square$

**Commentaire du correcteur.** La question prépare le système complet d'événements de la
question 6 : le bon regroupement n'est pas $\{FF,FP\} \cup \{PF\}$ mais $\{F$ au $1^{er}$ lancer $\} \cup \{PF\}$, car
c'est la position du premier face qui détermine à partir d'où le processus « repart de zéro ». Il faut
justifier les deux sens : $PP$ est exclu, et les trois autres sont réellement possibles.

$F$ : on repart au lancer $2$
$q$
$PF$ : on repart au lancer $3$
$\bullet q$

$p$
$P$

$p$
$PP$ : $X_{2} = 2$

Figure 1: Système complet d'événements pour $n = 2$ : les trois issues $\{F\},\{PF\},\{PP\}$, de
probabilités respectives $q$, $pq$ et $p^{2}$, partitionnent l'univers. Les deux premières font « repartir »
le processus avec un décalage de $1$ ou de $2$ lancers ; la troisième réalise $X_{2} = 2$.

**Question 6**

**Stratégie.** On applique la formule des probabilités totales au système complet $\{F_{1}, P_{1} \cap F_{2}, P_{1} \cap$
$P_{2}\}$ où $P_{i}$ (resp. $F_{i}$) désigne « le $i$-ième lancer donne pile (resp. face) ». L'indépendance et l'identité
de distribution des lancers donnent la propriété d'homogénéité : après un face au rang $i$, le compteur
repart à zéro.

**Rédaction.** Les événements $F_{1}$, $P_{1} \cap F_{2}$ et $P_{1} \cap P_{2}$ sont deux à deux incompatibles, de réunion
$\Omega$, et de probabilités respectives $q$, $pq$ et $p^{2}$, toutes non nulles puisque $p,q \in]0,1[$ : ils forment un
système complet d'événements. Soit $k \in \mathbb{N}$, $k > 2$. La formule des probabilités totales donne

$P(X_{2} = k) = q P_{F1}(X_{2} = k) + pq P_{P1\cap F2}(X_{2} = k) + p^{2} P_{P1\cap P2}(X_{2} = k).$

Troisième terme. Sachant $P_{1} \cap P_{2}$, on a $X_{2} = 2 /= k$, donc $P_{P1\cap P2}(X_{2} = k) = 0$.

Premier terme. Sachant $F_{1}$, aucune série de deux piles ne peut utiliser le premier lancer ; la
première série de deux piles consécutifs apparaît au rang $k$ si et seulement si elle apparaît pour la
première fois au rang $k - 1$ dans la suite des lancers $2,3,4,...$ Cette suite est une suite de lancers
indépendants de même loi, indépendante du premier lancer : la variable « rang de la première série
$PP$ dans cette suite » a la même loi que $X_{2}$. Donc $P_{F1}(X_{2} = k) = P(X_{2} = k - 1)$, ce qui a un sens
car $k - 1 \geqslant 2$.

Deuxième terme. De même, sachant $P_{1}\cap F_{2}$, le face du rang $2$ interdit à toute série $PP$ d'utiliser
les deux premiers lancers, et le processus repart au lancer $3$ : $P_{P1\cap F2}(X_{2} = k) = P(X_{2} = k - 2)$,
avec $k - 2 \geqslant 1$.

En reportant :

$\forall k > 2, P(X_{2} = k) = q P(X_{2} = k - 1) + pq P(X_{2} = k - 2).$

$\square$

**Commentaire du correcteur.** C'est la question fondatrice du sujet : la même décomposition
sera réécrite en Q15, Q30 et Q37. Trois exigences. (i) Vérifier que le système est bien complet
(incompatibles et de réunion $\Omega$). (ii) Justifier le décalage d'indice par l'indépendance et l'identité
de loi des lancers : c'est là que se joue la question, et une copie qui écrit « on repart de zéro » sans
le dire précisément escamote l'argument. (iii) Contrôler que les indices restent licites ( $k - 2 \geqslant 1$),
ce qui impose bien $k > 2$.

**Question 7**

**Stratégie.** Trinôme du second degré à coefficients réels : on calcule le discriminant, puis on localise
les racines par le signe du trinôme en $\pm1$ et par les relations coefficients-racines (somme et produit).

**Rédaction.** Posons $T(X) = X^{2} - qX - pq$. Son discriminant vaut

$\Delta = q^{2} + 4pq = q(q + 4p) > 0$

car $p,q > 0$ : $T$ admet deux racines réelles distinctes

$\sqrt{q^{2} + 4pq} \sqrt{q^{2} + 4pq}$
$r_{1} = \frac{q +}{2}, r_{2} = \frac{q -}{2}, r_{2} < r_{1}.$

Signes et modules. Les relations coefficients-racines donnent $r_{1} + r_{2} = q > 0$ et $r_{1}r_{2} = -pq < 0$.
Le produit étant strictement négatif, les deux racines sont non nulles et de signes contraires ; comme
$r_{2} < r_{1}$, on a $r_{2} < 0 < r_{1}$. Alors $\vert r_{2}\vert = -r_{2}$ et $\vert r_{1}\vert = r_{1}$, et

$\vert r_{1}\vert - \vert r_{2}\vert = r_{1} + r_{2} = q > 0,$

donc $\vert r_{2}\vert < \vert r_{1}\vert$.
**Localisation dans** $] - 1,1[$**.** On a

$T(1) = 1 - q - pq = (1 - q) - pq = p - pq = p(1 - q) = p^{2} > 0,$
$T(-1) = 1 + q - pq = 1 + q(1 - p) = 1 + q^{2} > 0.$

Comme $T$ est un trinôme de coefficient dominant $1 > 0$, il est strictement négatif entre ses racines
et strictement positif à l'extérieur : $T(1) > 0$ et $T(-1) > 0$ signifient donc que $1 \in/ [r_{2},r_{1}]$ et
$-1 \in/ [r_{2},r_{1}]$. Or $-1 < 0 < r_{1}$ et $r_{2} < 0 < 1$, donc $-1$ est à gauche de $[r_{2},r_{1}]$ et $1$ à droite,
c'est-à-dire
$-1 < r_{2} < 0 < r_{1} < 1.$

Finalement

$\sqrt{q^{2} + 4pq} \sqrt{q^{2} + 4pq}$
$r_{1} = \frac{q +}{2} \in]0,1[, r_{2} = \frac{q -}{2} \in] - 1,0[, r_{2} < r_{1}, \vert r_{2}\vert < \vert r_{1}\vert.$

$\square$

**Commentaire du correcteur.** Il faut vraiment les trois points : deux racines réelles ( $\Delta > 0$
demande $p,q > 0$), leur appartenance à $] - 1,1[$, et la comparaison des modules. Le raccourci «
$T(1) > 0$ donc $r_{1} < 1$ » n'est pas valable seul : il faut savoir de quel côté de l'intervalle des racines se
tedrseotusli'vgaenrge $1$ u.,mceenqtuelefpoulursnictoiucrit $r;^{2}$ l $<$ e c $0$ al $<$ cu $1$ l .exLpaliccoitme pdaersariasocinnedsesfomncotdiounlensepaaurss $\vert ri^{1}$ m $\vert-$ ai $\vert$ s $re^{2}$ x $\vert$ p $=$ os $re^{1} +$ à d $re^{2}$ s $=$ er $q$ re $>$ ur $0$ s

$T(x)$
$1 + q^{2}$

$p^{2}$
$x$
$-1 r2 r1 1$

Figure 2: Le trinôme $T(x) = x^{2} - qx - pq$ pour $p = q = 1/2$ : $T(-1) = 1 + q^{2} > 0$ et $T(1) = p^{2} > 0$
eéntacnatdreennt $x$ l $=$ es $q$ d$/$ e $2$ u $>$ x r $0$ a.cines $r_{2} < 0 < r_{1}$ dans $] - 1,1[$. Le graphe montre aussi $r_{1} > \vert r_{2}\vert$, le sommet

**Question 8**

**Stratégie.** La suite des coefficients est une différence de deux suites géométriques dont les rayons
caossnovceirégsensocnetd $1$'u$/$ n $\vert re_{1}\vert$ soemt m $1/$ e $\vert rd_{2}$ e $\vert$,ddeiustxinscétrsieds'eanptrièèsrelsadqeureastyioonns7d.iffOérnenatpsp. lique la règle sur le rayon de

**Rédaction.** Posons $a = r_{1}^{k-1} - r_{2}^{k-1}$ pour $k \geqslant 2$.
La série entière $\sum_{k\geqslant2}^{k} r_{1}^{k-1}z^{k}$ a pour rayon $1/r_{1}$ : pour $z /= 0$, le quotient de deux termes

csion $\vert r$ sé $z$ c $\vert$ ut $<$ ifs $1$ veatutdi $\vert$ v $re_{1}^{k}$ r $zg^{k}e^{+}g^{1}$ r $\vert$ o$/$ s $\vert$ s $ri_{1}^{k}è^{-}$ r $e^{1}$ m $z^{k}$ e $\vert$ nt $=$ s $\vert$ i $r\vert_{1}rz\vert z$, $\vert$ d $>$ on $1$ c,:d'saopnrèrsayloanrèvgaluetd $1$ e$/$ d $\vert r$'A $\vert$ le $=$ m $1$ b$/$ e $r$ rt,(lcaarsé $r$ rie $>$ co $0$ n)v.erDgee

$1 k-1 1 1 1 1$
même, $\sum_{k\geqslant2} r_{2} z^{k}$ a pour rayon $1/\vert r_{2}\vert$.

deuxD'saéprireèss elnatqièureesstoionnt d7,es $\vert rr_{2}$ a $\vert$ y $<$ ons $\vert rR_{1}\vert$, d$/=$ on $R$ c , $1$ l$/$ e $\vert rr_{1}$ a $\vert$ y $<$ on $1$ d$/$ e $\vert rl_{2}$ e $\vert$ u:r sloesmdmeeuxvaruatyo $m$ n $i$ s $n($ s $R$ ont$,R$ dis$)$ t.inDc'tosù. Or, si
$a b a b$

$R = \frac{1}{r_{1}}$ et $R > 1$ puisque $0 < r_{1} < 1.$

$\square$

**Commentaire du correcteur.** La règle « rayon de la somme $= min$ des rayons lorsqu'ils diffèrent
» figure au programme de PSI ; l'appliquer sans vérifier que les deux rayons sont distincts serait
une faute, car dans le cas $R_{a} = R_{b}$ on ne peut affirmer que $R \geqslant R_{a}$. C'est précisément pourquoi la
qsounetsttioouns7stfraiicstaeimt éetnatbpliorsi $\vert$ t $ri_{2}$ f $\vert$ s $<$ car $\vert r_{1}r\vert$. $>$ On $0 >$ peu $r$ t eatus $r$ si $>$ con $\vert r$ cl $\vert$ u,reetp $a$ ar d$/$'A $a$ lem $\rightarrow$ b $r$ ert),amppaliisqcu'éesàt $ap_{k}$ lu(slelosn $ag_{k}$.
$1 2 1 2 k+1 k 1$
Le fait que $R > 1$ sera réutilisé aux questions 11 et 12.

**Question 9**

**S** dgéo **t** nn **r** é **a** tr **t** al **é**'lé **g** eq **i** eu **e** s**.** att $\alpha$ ioL $r$ n $a_{k}+$ scua $\beta$ rit $r$ ae $c_{k}$ t $\bigl($.é $P$ Ori $($ sn $X$ ti $d^{2}$ qéu $=$ teer $k$ em$)$ s $\bigr)$ t $i^{k}n^{\geqslant}$ le $e^{1}\alpha$ vt$,$ ré $\beta$ irnipfiôaemruelnedesevréalclaeuurqrruesenisncteiitoliiannleé7sa,i $P$ ràe $(X$ dra'ocri $=$ dnre $1$ es$)2$ d $=$ àis $0$ ctioneetcffit $P$ ecs $($ ie $X$:ntsl $=$ acos $2$ no$)$ slu $=$ tatin $p$ o $t_{2}$ ns.

$1 2 2 2$

**Rédaction.** Posons $u_{k} = P(X_{2} = k)$ pour $k \geqslant 1$. D'après la question 6, $u_{k} = qu_{k-1} + pq u_{k-2}$
pour tout $k \geqslant 3$ ; l'équation caractéristique associée est $X^{2} - qX - pq = 0$, dont les racines $r_{1} /= r_{2}$
sont réelles et distinctes (question 7). Il existe donc $(\alpha,\beta) \in \mathbb{R}^{2}$ tel que

$\forall k \geqslant 1, u_{k} = \alpha r_{1}^{k} + \beta r_{2}^{k}.$

Les conditions initiales $u_{1} = 0$ (question 4) et $u_{2} = p^{2}$ (question 4) donnent le système

$\Bigl\{\alpha r_{1} + \beta r_{2} = 0,$

$\alpha r_{1}^{2} + \beta r_{2}^{2} = p^{2}.$

La première équation donne $\beta r_{2} = -\alpha r_{1}$, donc en reportant dans la seconde : $\alpha r_{1}^{2} - \alpha r_{1}r_{2} = p^{2}$,
soit $\alpha r_{1}(r_{1} - r_{2}) = p^{2}$. Comme $r_{1} /= 0$ et $r_{1} /= r_{2}$,

$\alpha = \frac{p^{2}}{r_{1}(r_{1} - r_{2})}, \beta = -\frac{\alpha r_{1}}{r_{2}} = -\frac{p^{2}}{r_{2}(r_{1} - r_{2})}.$

D'où, pour tout $k \geqslant 1$,

$u_{k} = \frac{p^{2}}{r_{1} - r_{2}} \bigl(\frac{r_{1}}{r_{1}}^{k} - \frac{r_{2}}{r_{2}}^{k}\bigr) = \frac{p^{2}}{r_{1} - r_{2}} \Bigl(r_{1}^{k-1} - r_{2}^{k-1}\Bigr).$

$\sqrt{q^{2} + 4pq}$
Avec $r_{1} - r_{2} =$ :

$\forall k \in \mathbb{N}^{\ast}, P(X_{2} = k) = \frac{2}{\surd}_{\frac{p}{q^{2} + 4pq}} \Bigl(r_{1}^{k-1} - r_{2}^{k-1}\Bigr).$

(La formule est valable dès $k = 1$ : elle donne bien $0$ pour $k = 1$ et $p^{2}$ pour $k = 2$.) $\square$

**Commentaire du correcteur.** Deux précautions. D'abord, la récurrence n'est valable que pour
$k \geqslant 3$ : il faut donc deux conditions initiales, et ce sont $u_{1}$ et $u_{2}$, pas $u_{2}$ et $u_{3}$. Ensuite, le théorème
sur les suites récurrentes linéaires d'ordre $2$ suppose les racines distinctes pour la forme $\alpha r_{1}^{k} + \beta r_{2}^{k}$
— c'est $\Delta > 0$, établi en Q7, qui l'autorise. Enfin, il est prudent de vérifier la formule obtenue sur
$k = 1$ et $k = 2$ : cela coûte une ligne et détecte immédiatement une erreur de décalage d'indice.

**Question 10**

**Stratégie.** $(X_{2} \geqslant k)$ est une suite décroissante d'événements dont l'intersection est exactement
$(X_{2} = +\infty)$. Le théorème de la continuité décroissante ramène alors $P(X_{2} = +\infty)$ à la limite des
$P(X_{2} \geqslant k)$, que l'on calcule grâce à la somme de la série de la question 9.

**Rédaction.** Description de l'événement. La variable $X_{2}$ est à valeurs dans $\mathbb{N}^{\ast} \cup \{+\infty\}$. Dire que
$X_{2} = +\infty$, c'est dire que $X_{2} \geqslant k$ pour tout $k \in \mathbb{N}^{\ast}$ ; réciproquement, si $X_{2}$ prend une valeur finie
$k_{0}$, alors $X_{2} \geqslant k_{0} + 1$ est faux. Donc

$(X_{2} = +\infty) = \bigcap_{k\in\mathbb{N}^{\ast}}(X_{2} \geqslant k).$

décrCoaislscaunltdee, la probabilité. La suite $\bigl((X_{2} \geqslant k)\bigr)_{k\geqslant1}$ est décroissante pour l'inclusion. Par continuité

$P(X_{2} = +\infty) =_{k\rightarrow}lim_{+\infty}P(X_{2} \geqslant k) =_{k\rightarrow}lim_{+\infty}\Bigl(1 - \sum_{j=1}^{k-1}P(X_{2} = j)\Bigr) = 1 - \sum_{j=1}^{+\infty}P(X_{2} = j),$

sous réserve que la série converge, ce que l'on vérifie maintenant. D'après la question 9 et puisque
$j-1$
$\vert r_{1}\vert < 1$ et $\vert r_{2}\vert < 1$ (question 7), les deux séries géométriques $\sum_{j\geqslant1} r_{i}$ convergent, et

$\sum_{j=1}^{+\infty}P(X_{2} = j) = \frac{p^{2}}{r_{1} - r_{2}} \left(\left(\sum_{1}^{j-1}_{j\geqslant1}r - \sum_{2}^{j-1}_{j\geqslant1}r \right)\right) = \frac{p^{2}}{r_{1} - r_{2}} \bigl(\frac{1}{1 - r_{1}} - \frac{1}{1 - r_{2}}\bigr).$

Or
$\frac{1}{1 - r_{1}} - \frac{1}{1 - r_{2}} = \frac{(1 - r_{2}) - (1 - r_{1})}{(1 - r_{1})(1 - r_{2})} = \frac{r_{1} - r_{2}}{(1 - r_{1})(1 - r_{2})},$

et $(1-r_{1})(1-r_{2}) = 1-(r_{1} +r_{2})+r_{1}r_{2} = 1-q -pq = p^{2}$ (calcul déjà fait en Q7 : $T(1) = p^{2}$). Donc

$\sum_{j=1}^{+\infty}P(X_{2} = j) = \frac{p^{2}}{r_{1} - r_{2}} \cdot \frac{r_{1} - r_{2}}{p^{2}} = 1.$

Finalement
$P(X_{2} = +\infty) = 1 - 1 = 0.$
$\square$

**Commentaire du correcteur.** Le théorème invoqué doit être nommé : c'est la continuité
décroissante d'une probabilité, applicable parce que la suite d'événements est décroissante pour
l'inclusion — un point à vérifier explicitement. Erreur fréquente sur ce type de question : écrire
$\sum_{j\geqslant1} P(X_{2} = j) = 1$ « parce que c'est une loi de probabilité ». C'est précisément ce qu'il s'agit de
démontrer : tant que $P(X_{2} = +\infty)$ n'est pas connu, la somme des $P(X_{2} = j)$ pourrait être $< 1$. Le
calcul effectif de la somme est donc indispensable, et l'identité $(1 - r_{1})(1 - r_{2}) = p^{2}$ en est la clé.

**Question 11**

**Stratégie.** $X_{2}$ étant presque sûrement finie (question 10), sa fonction génératrice est la somme
de la série entière $\sum P(X_{2} = k)z^{k}$, de rayon $R = 1/r_{1}$ (questions 8 et 9). On somme deux séries
géométriques et on reconnaît $(1 - r_{1}z)(1 - r_{2}z) = 1 - qz - pqz^{2}$.

**R** sér **é** i **d** es **ac** g **t** é **i** o **o** m **n** é**.** triSqouiets $z$ ci $\in$-de $\mathbb{C}$ ssaovuescc $\vert$ o $z$ n $\vert$ v $<$ erg $R$ en $=$ t a $1$ b$/$ s $ro^{1}$ l.umAleonrts. $\vert$ D $r^{1}$' $z$ a $\vert$ pr $<$ ès $1$ laetqu $\vert re^{2}$ s $z$ t $\vert$ io $\leqslant$ n 9 $\vert r,^{1}z\vert < 1$, donc les deux

$G_{X2}(z) = \sum_{k=1}^{+\infty}P(X_{2} = k)z^{k} = \frac{p^{2}}{r_{1} - r_{2}} \sum_{1}^{+\infty}_{k=2}\bigl(r^{k-1} - r_{2}^{k-1}\bigr)z^{k}$

(le terme $k = 1$ est nul). Pour $i \in \{1,2\}$,

$\sum_{i}^{k-1}r z^{k} = z \sum_{k=2}^{+\infty}(r_{i}z)^{k-1} = z \cdot \frac{r_{i}z}{1 - r_{i}z} = \frac{r_{i}z}{1 - r_{i}z}.$
$+\infty 2$

$k=2$
Donc
$G_{X2}(z) = \frac{p^{2}z^{2}}{r_{1} - r_{2}} \bigl(\frac{r_{1}}{1 - r_{1}z} - \frac{r_{2}}{1 - r_{2}z}\bigr) = \frac{p^{2}z^{2}}{r_{1} - r_{2}} \cdot \frac{r_{1}(1 - r_{2}z) - r_{2}(1 - r_{1}z)}{(1 - r_{1}z)(1 - r_{2}z)} = \frac{p^{2}z^{2}}{(1 - r_{1}z)(1 - r_{2}z)},$

puisque $r_{1}(1 - r_{2}z) - r_{2}(1 - r_{1}z) = r_{1} - r_{2}$. Enfin

$(1 - r_{1}z)(1 - r_{2}z) = 1 - (r_{1} + r_{2})z + r_{1}r_{2}z^{2} = 1 - qz - pqz^{2}.$

D'où
$\forall z \in \mathbb{C}, \vert z\vert < R, G_{X2}(z) = \frac{p^{2}z^{2}}{1 - qz - pqz^{2}}.$

$\square$

**Commentaire du correcteur.** La fonction génératrice n'a de sens comme $E(z^{X2})$ que parce que
$P(X_{2} = +\infty) = 0$ : citer la question 10 est ici indispensable. Le dénominateur ne s'annule pas sur le
dp $G$ il $($ su $z$ qs$)$ u $($ re $1$ ap $\vert-z$ id $\vert q$ e $<z$:$-R$ m $p$ pu $q$ ul $z$ ti $i_{2}$ spq$)$ lui $=$ eer $p$ sl $e_{2}$ as $zr_{2}$ réac;cucirn'ereesstnscloaendmte $1$ éQt$/$ h $r$ 6 $o^{1}$ dpeeatrq $1$ u $z/^{k}ri^{2}$ se,etrdaseoemmmompdeluorylepéseo $R$ uerne $k$ tQ $\geqslant1$ 3$/$ 3 $3\vert$. $r,^{2}$ c $\vert$ e $>$ qu $R$ i.dVoanrnieandtierepcotessmibelnet,

**Question 12**

**Stratégie.** Le rayon de convergence de $G_{X2}$ vaut $R = 1/r_{1} > 1$ : le point $1$ est intérieur au disque
de convergence, donc les séries dérivées première et seconde convergent encore en $1$. Cela suffit à
l'existence de $E(X_{2})$ et de $E(X_{2}^{2})$.

**Rédaction.** D'après la question 8, la série entière $\sum_{k} P(X_{2} = k)z^{k}$ a pour rayon $R = 1/r_{1}$, et
$0 < r_{1} < 1$ (question 7) donne $R > 1$.
La série dérivée $\sum_{k\geqslant1} kP(X_{2} = k)z^{k-1}$ et la série dérivée seconde $\sum_{k\geqslant2} k(k - 1)P(X_{2} = k)z^{k-2}$
ont le même rayon $R > 1$. Elles convergent donc absolument en $z = 1$ : les séries à termes positifs

$\sum_{k\geqslant1}kP(X_{2} = k)$ et $\sum_{k\geqslant2}k(k - 1)P(X_{2} = k)$

convergent. $\bigl( \bigr)$
La première donne : la famille $kP(X_{2} = k) k_{\geqslant1}$ est sommable, donc $X_{2}$ (presque sûrement finie
d'après la question 10) est d'espérance finie.
La seconde donne la convergence de $\sum_{k} k(k-1)P(X_{2} = k)$, donc, par somme avec la précédente,
celle de $\sum_{k} k^{2}P(X_{2} = k)$ : $X_{2}^{2}$ est d'espérance finie, et par conséquent $X_{2}$ admet une variance,
donnée par $V (X_{2}) = E(X_{2}^{2}) - E(X_{2})^{2}$.

$X_{2}$ admet une espérance et une variance, et $E(X_{2}) = G_{X2}^{\prime}(1), E\bigl(X_{2}(X_{2} - 1)\bigr) = G_{X2}^{\prime\prime}(1).$

$\square$

**Commentaire du correcteur.** L'argument décisif est $R > 1$, et il ne coûte qu'une ligne à
condition d'avoir soigné Q7 et Q8. Le critère du programme « $X$ est d'espérance finie si et seulement
si $G_{X}$ est dérivable en $1$ » est ici commode mais délicat à manipuler ( $G_{X}$ est a priori définie sur
$[-1,1]$ seulement) : passer par le rayon de convergence est plus sûr et donne l'existence des deux
moments d'un coup. Une copie qui affirme l'existence de la variance sans traiter séparément $E(X_{2}^{2})$
perd la moitié de la question.

**Question 13**

**Stratégie.** Plutôt que de dériver un quotient, on dérive l'identité polynomiale $D(z)G(z) = p^{2}z^{2}$
opùui $D$ s $G(z_{\prime})_{\prime}(=1)1=-Eq\bigl(zX-p(qXz^{2}$.$-$ D $1$ e$)$ u $\bigr)$ x, edtérlaivfaotriomnusleévdaeluKéeœsneing- $z$ H $=$ uy $1$ gednosncnoennctlusut.ccessivement $G^{\prime}(1) = E(X_{2})$

$2 2$

**Rédaction.** Notons $G = G_{X2}$ et $D(z) = 1 - qz - pqz^{2}$. D'après la question 11,

$D(z)G(z) = p^{2}z^{2}$ pour $\vert z\vert < R,$

égalité entre fonctions de classe $\mathcal{C}^{\infty}$ sur $] - R,R[\ni 1$. On a

$D(1) = 1 - q - pq = p^{2}, D^{\prime}(z) = -q - 2pqz, D^{\prime}(1) = -q(1 + 2p), D^{\prime\prime}(z) = -2pq.$

Rappelons $G(1) = 1$ (question 10).
Espérance. En dérivant une fois et en évaluant en $1$ : $D^{\prime}(1)G(1) + D(1)G^{\prime}(1) = 2p^{2}$, soit

$p^{2}G^{\prime}(1) = 2p^{2} + q(1 + 2p) = 2p^{2} + (1 - p)(1 + 2p) = 2p^{2} + 1 + p - 2p^{2} = 1 + p.$

Donc, d'après la question 12,

$E(X_{2}) = G^{\prime}(1) = \frac{1 + p}{p^{2}} = \frac{1}{p^{2}} + \frac{1}{p}$

Moment factoriel d'ordre 2. En dérivant deux fois : $D^{\prime\prime}G + 2D^{\prime}G^{\prime} + DG^{\prime\prime} = 2p^{2}$, d'où en $z = 1$ :

$p^{2}G^{\prime\prime}(1) = 2p^{2} - D^{\prime\prime}(1)G(1) - 2D^{\prime}(1)G^{\prime}(1) = 2p^{2} + 2pq + 2q(1 + 2p) \cdot \frac{1 + p}{p^{2}}.$

Avec $q = 1 - p$ : $2p^{2} + 2pq = 2p^{2} + 2p - 2p^{2} = 2p$, et $q(1 + 2p)(1 + p) = (1 + p - 2p^{2})(1 + p) =$
$1 + 2p - p^{2} - 2p^{3}$. Donc

$p^{2}G^{\prime\prime}(1) = 2p + \frac{2 + 4p - 2p^{2} - 4p^{3}}{p^{2}}, G^{\prime\prime}(1) = \frac{2}{p} + \frac{2 + 4p - 2p^{2} - 4p^{3}}{p^{4}} = \frac{2}{p^{4}} + \frac{4}{p^{3}} - \frac{2}{p^{2}} - \frac{2}{p}.$

ComVmareia $Gn_{\prime}c_{\prime}($ e $1$.$)$ P $=$ o $E$ so $\bigl($ n $X$ s $u(X= -1/1p)$, $\bigr)$ d $=$ e $E$ so $($ r $X$ t $e_{2})$ qu$-$ e $EE((XX_{2}))$, $= u^{2} + u$ et $G^{\prime\prime}(1) = 2u^{4} + 4u^{3} - 2u^{2} - 2u$.

$2 2 2 2$
$V (X_{2}) = E(X_{2}^{2}) - E(X_{2})^{2} = G^{\prime\prime}(1) + E(X_{2}) - E(X_{2})^{2}.$

Or $E(X_{2})^{2} = (u^{2} + u)^{2} = u^{4} + 2u^{3} + u^{2}$, donc

$V (X_{2}) = \bigl(2u^{4} + 4u^{3} - 2u^{2} - 2u\bigr) + \bigl(u^{2} + u\bigr) - \bigl(u^{4} + 2u^{3} + u^{2}\bigr) = u^{4} + 2u^{3} - 2u^{2} - u.$

En revenant à $p$ :
$V (X_{2}) = \frac{1}{p^{4}} + \frac{2}{p^{3}} - \frac{2}{p^{2}} - \frac{1}{p}.$

Contrôle. Pour $p = 1/2$ : $E(X_{2}) = 4 + 2 = 6$ et $V (X_{2}) = 16 + 16 - 8 - 2 = 22$, valeurs bien
connues du temps d'attente de « pile pile » avec une pièce équilibrée. $\square$

**Commentaire du correcteur.** Le calcul est long ; le dériver sous forme de quotient $N/D$ multiplie
les risques d'erreur. Dériver l'identité $DG = N$ est nettement plus sûr, et c'est une technique
transférable. Trois pièges : oublier que $G^{\prime\prime}(1)$ donne $E(X_{2}(X_{2} - 1))$ ; oublier de remplacer $q$ par
$1 - p$ (le résultat demandé ne dépend que de $p$) ; et se tromper de formule finale — c'est bien
$V = G^{\prime\prime}(1) + G^{\prime}(1) - G^{\prime}(1)^{2}$. Le contrôle numérique en $p = 1/2$ coûte deux lignes et sécurise tout le
bloc.
## B — Le cas où $n = 3$

**I — Étude générale à l'aide de l'algèbre linéaire**

**Question 14**

**Stratégie.** Même lecture directe qu'en Q4, avec trois piles au lieu de deux.

**Rédaction.** Trois piles consécutifs exigent au moins trois lancers, donc $(X_{3} = 1)$ et $(X_{3} = 2)$ sont
impossibles. L'événement $(X_{3} = 3)$ est réalisé si et seulement si les trois premiers lancers donnent
pile. Par indépendance :

$P(X_{3} = 1) = P(X_{3} = 2) = 0, P(X_{3} = 3) = p^{3}.$

$\square$

**Commentaire du correcteur.** Question de vérification ; ces trois valeurs sont les conditions
initiales de la récurrence d'ordre $3$ et serviront en Q22. Les recopier correctement (et trois valeurs,
pas deux) conditionne toute la suite de la partie.

**Question 15**

**Stratégie.** On reprend la décomposition de la question 6, avec cette fois quatre issues : premier
face au rang $1$, $2$ ou $3$, ou bien trois piles d'emblée.

**Rédaction.** Notons $P_{i}$ (resp. $F_{i}$) l'événement « le $i$-ième lancer donne pile (resp. face) ». Les
quatre événements

$E_{1} = F_{1}, E_{2} = P_{1} \cap F_{2}, E_{3} = P_{1} \cap P_{2} \cap F_{3}, E_{0} = P_{1} \cap P_{2} \cap P_{3}$

sont deux à deux incompatibles, de réunion $\Omega$ (on classe selon le rang du premier face parmi les trois
premiers lancers, ou son absence), et de probabilités respectives $q$, $pq$, $p^{2}q$ et $p^{3}$, toutes non nulles :
c'est un système complet d'événements.
Soit $k > 3$. Sachant $E_{0}$, on a $X_{3} = 3 /= k$, donc $P_{E0}(X_{3} = k) = 0$.
Sachant $E_{i}$ ( $i \in \{1,2,3\}$), le lancer de rang $i$ donne face : aucune série de trois piles consécutifs
ne peut chevaucher les $i$ premiers lancers, et le processus reprend au lancer $i + 1$. Les lancers
$i+1,i+2,...$ forment une suite de lancers indépendants, de même loi, indépendante des $i$ premiers
: le rang de la première série de trois piles dans cette suite a la même loi que $X_{3}$. Donc $P_{E_{i}}(X_{3} =$
$k) = P(X_{3} = k - i)$, ce qui a un sens car $k - i \geqslant k - 3 \geqslant 1$.

La formule des probabilités totales donne alors

$\forall k > 3, P(X_{3} = k) = q P(X_{3} = k - 1) + pq P(X_{3} = k - 2) + p^{2}q P(X_{3} = k - 3).$

$\square$

**Commentaire du correcteur.** L'énoncé impose « un système complet d'événements adéquat »
: il faut donc l'écrire, vérifier qu'il est complet, et justifier chaque probabilité conditionnelle. Le
coefficient du terme $P(X_{3} = k -3)$ est $p^{2}q$ et non $p^{3}$ : l'événement est « pile, pile, face », pas « pile,
pile, pile ». Cette erreur d'indice se propage ensuite à tout le reste de la partie B.

**Question 16**

**Stratégie.** Lecture matricielle de la récurrence : la première ligne de $M$ code la relation de
récurrence, les deux autres décalent simplement les termes. C'est la matrice compagnon.

**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. On a

$U_{k+1} = \left(\left(PPP\left((XXX_{3}^{3} === kkk +++ 321\right))\right)\right).$

$3$

Comme $k + 3 > 3$, la question 15 donne

$P(X_{3} = k + 3) = q P(X_{3} = k + 2) + pq P(X_{3} = k + 1) + p^{2}q P(X_{3} = k),$

tandis que les deux dernières composantes de $U_{k+1}$ sont les deux premières de $U_{k}$. Ainsi $U_{k+1} = MU_{k}$
avec
$M = \left(\left(10q p01q p00^{2}q\right)\right) \in \mathcal{M}_{3}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Le seul vrai risque est un ordre inversé : ici $U_{k}$ range les indices
décroissants de haut en bas, donc les lignes $2$ et $3$ recopient les composantes $1$ et $2$. Placer la ligne
de la récurrence en bas (et les décalages en haut) correspondrait à la convention inverse et fausserait
le polynôme caractéristique de la question suivante. Il faut aussi vérifier que la relation vaut dès
$k = 1$ : c'est le cas puisque $k + 3 \geqslant 4 > 3$.

**Question 17**

**Stratégie.** Développement du déterminant $det(XI_{3}-M)$ selon la première colonne (ou la dernière
ligne, qui ne contient que deux termes).

**Rédaction.** Avec la convention $\chi_{M}(X) = det(XI_{3} - M)$ :

$\chi_{M}(X) = \vert X--1 q -Xpq -p0^{2}q\vert.$

$0 -1 X$

Développons selon la première colonne :

$\chi_{M}(X) = (X - q)\vert-X1 X0 \vert - (-1)\vert--p1q -Xp^{2}q\vert = (X - q)X^{2} + \bigl( - pqX - p^{2}q\bigr).$

D'où
$\chi_{M}(X) = X^{3} - qX^{2} - pqX - p^{2}q.$

$\square$

**Commentaire du correcteur.** On retrouve exactement l'équation caractéristique de la
récurrence de la question 15, ce qui est la propriété fondamentale de la matrice compagnon :
$\chi_{M}(X) = X^{3} - qX^{2} - pqX - p^{2}q = f(X)$ pour $n = 3$, avec la fonction $f$ de l'introduction. Ce n'est
pas un hasard et cela sera réutilisé en Q45. Attention à la convention de signe : avec $det(M -XI_{3})$
on obtiendrait l'opposé, incompatible avec la factorisation imposée en Q19.

**Question 18**

**Stratégie.** On étudie les variations de $\chi_{M}$ sur $[0,+\infty[$ : sa dérivée est un trinôme n'ayant qu'une
racine positive, donc $\chi_{M}$ décroît puis croît. Comme $\chi_{M}(0) < 0$ et $\chi_{M}(1) > 0$, il y a exactement une
racine, et elle est dans $]0,1[$.

**Rédaction.** La fonction $\chi_{M}$ est polynomiale donc continue et dérivable sur $\mathbb{R}$, avec

$\chi_{M}^{\prime}(X) = 3X^{2} - 2qX - pq.$

Ce trinôme a pour discriminant $4q^{2} + 12pq > 0$ et pour produit des r $pq/3 < 0$ : il possède
$\frac{acines -}{q^{2} + 3pq}$
donc deux racines réelles de signes contraires. Notons $x_{0} = \frac{q + \surd}{3} > 0$ l'unique racine

positive. Ainsi $\chi_{M}^{\prime} < 0$ sur $[0,x_{0}[$ et $\chi_{M}^{\prime} > 0$ sur $]x_{0},+\infty[$ : $\chi_{M}$ est strictement décroissante sur
$[0,x_{0}]$ puis strictement croissante sur $[x_{0},+\infty[$.

Or
$\chi_{M}(0) = -p^{2}q < 0.$

Par décroissance, $\chi_{M} < 0$ sur tout $[0,x_{0}]$ : il n'y a pas de racine dans $[0,x_{0}]$. Sur $[x_{0},+\infty[$, $\chi_{M}$ est
strictement croissante, avec $\chi_{M}(x_{0}) < 0$ et $\chi_{M}(X) -_{X}-_{\rightarrow}--_{+}-_{\infty}\rightarrow +\infty$ : elle s'annule donc en un point et
un seul, noté $\lambda_{1}$, avec $\lambda_{1} > x_{0}$.
Enfin

$\chi_{M}(1) = 1 - q - pq - p^{2}q = 1 - q(1 + p + p^{2}) = 1 - (1 - p)(1 + p + p^{2}) = 1 - (1 - p^{3}) = p^{3} > 0.$

Comme $\chi_{M}$ est strictement croissante sur $[x_{0},+\infty[$ et $\chi_{M}(1) > 0 = \chi_{M}(\lambda_{1})$, on a $\lambda_{1} < 1$.

Conclusion :

$\chi_{M}$ admet une unique racine $\lambda_{1}$ dans $]0,1[,$ qui est aussi sa seule racine dans $[0,+\infty[.$

$\square$

**Commentaire du correcteur.** Le théorème des valeurs intermédiaires donne l'existence ; c'est
la stricte monotonie qui donne l'unicité, et il faut les deux. L'identité $1 - (1 - p)(1 + p + p^{2}) = p^{3}$
(somme géométrique) est le calcul à ne pas rater : elle réapparaît en Q31 sous la forme $f(1) = p^{n}$.
Le renseignement supplémentaire « $\lambda_{1}$ est la seule racine positive » est gratuit ici et sera précieux
en Q24.

**Question 19**

**Stratégie.** La vérification est un développement direct. Pour l'unicité de la racine réelle, on étudie
$\psi(X) = X^{4} - X^{3} + qp^{3}$ : sa dérivée $X^{2}(4X - 3)$ montre que $\psi$ n'a qu'un minimum, donc au plus
deux racines réelles comptées avec multiplicité. Comme $\psi = (X - p)\chi_{M}$ et que $\chi_{M}$ est de degré $3$ à
coefficients réels, cela force $\chi_{M}$ à n'avoir qu'une seule racine réelle.

**Rédaction.** Vérification. En développant,

$(X - p)\chi_{M}(X) = (X_{4} - p)\bigl(X_{3}^{3} - qX_{2}^{2} - p_{2}qX - p^{2}q\bigr)_{3} 2 2 3$

$= X - qX - pqX - p qX - pX + pqX + p qX + p q$
$= X^{4} - (p + q)X^{3} + 0 \cdot X^{2} + 0 \cdot X + qp^{3} = X^{4} - X^{3} + qp^{3},$

puisque $p + q = 1$. Posons $\psi(X) = X^{4} - X^{3} + qp^{3}$, de sorte que $\psi = (X - p)\chi_{M}$.
Nombre de racines réelles de $\psi$. On a $\psi^{\prime}(X) = 4X^{3} - 3X^{2} = X^{2}(4X - 3)$. Comme $X^{2} \geqslant 0$, $\psi^{\prime}$
est du signe de $4X-3$, nul seulement en $0$ et $3/4$. Ainsi $\psi$ est strictement décroissante sur $]-\infty,3/4]$
et strictement croissante sur $[3/4,+\infty[$ (l'annulation isolée en $0$ ne casse pas la stricte monotonie).
Elle prend donc chaque valeur au plus une fois sur chacun de ces deux intervalles : $\psi$ a au plus deux
racines réelles distinctes.
Précisons avec les multiplicités. Une racine réelle multiple de $\psi$ annule $\psi^{\prime}$, donc vaut $0$ ou $3/4$ ;
or $\psi(0) = qp^{3} > 0$, donc $0$ n'est pas racine. Deux cas :
•• ssmiiu $\psi\psi$ lt $\left($ i $33$ p$//$ l $44$ ic $\right)$ it $<=$ é $200$.,, a $\psi$ loarsex $3$ a$/$ c $4$ teemstelnetmdienuixmruamcindees $\psi$ réeetlle $\psi$ s, $>$ to $0$ utaeislleduerusx:s $3$ im$/4$ pleesst;l'unique racine réelle, de

(Le cas $\psi(3/4) > 0$ est exclu car $\psi(p) = p^{4} -p^{3} +qp^{3} = p^{3}(p-1+q) = 0$ : $p$ est racine de $\psi$.) Dans
les deux cas, $\psi$ **possède exactement deux racines réelles comptées avec multiplicité**.
Conclusion. $\chi_{M}$ est un polynôme réel de degré $3$ ; scindé sur $\mathbb{C}$ (théorème de d'Alembert-Gauss),
smeuslrtaipcliinceitsénvoanurtée $1$ lloeus v $3$ o.nCt opmarmpeai $\psi$ res $=$ co $(X$ nju$-$ gu $p$ é$)$ e $\chi$ s, d,ocnecnsoomnbnroempboruerd $\psi$ e rvaacuinte $1$ s $+$ rée $\bigl($ lcleelsuciodmep $\chi$ tée $\bigr)$ s.avSe'icl
$M M$
valait $3$ pour $\chi_{M}$, $\psi$ en aurait $4 > 2$ : impossible. Donc

$\chi_{M}$ admet exactement une racine réelle, à savoir $\lambda_{1} \in]0,1[$ (question 18), et elle est simple.

Le eux autres racines de $\chi_{M}$ sont donc non réelles et conjuguées l'une de l'autre ; on les note $\lambda_{2}$
$\frac{s d}{\lambda_{2}}$
et . $\square$

**Commentaire du correcteur.** Le comptage avec multiplicité est le cœur de la question : sans
lui, « $\psi$ a au plus deux racines réelles » n'interdit pas à $\chi_{M}$ d'avoir une racine double et une simple.
L'observation que $p$ est toujours racine de $\psi$ (car $p - 1 + q = 0$) est utile et gratuite. Enfin, il faut
invoquer explicitement le fait qu'un polynôme réel de degré impair a un nombre impair de racines
réelles comptées avec multiplicité — c'est la conjugaison des racines non réelles qui le donne.

**Question 20**

**Stratégie.** Une matrice de $\mathcal{M}_{3}(\mathbb{C})$ ayant trois valeurs propres distinctes est diagonalisable. Il suffit
donc de montrer que $\chi_{M}$ a trois racines simples dans $\mathbb{C}$, ce qui découle de la question 19.

**Rédaction.** D'après le théorème de d'Alembert-Gauss, $\chi_{M}$ est scindé sur $\mathbb{C}$. D'après la question
19, il admet exactement une racine réelle $\lambda_{1}$, simpl les deux autres racines sont donc non réelles
$\frac{e ;}{\lambda_{2}}$
et, $\chi_{M}$ étant à coefficients réels, conjuguées : $\lambda_{2}$ et avec $Im(\lambda_{2}) /= 0$.
Ces trois nombres sont deux à deux distincts : $\lambda_{2} /= \lambda_{2}$ car $Im(\lambda_{2}) /= 0$, et $\lambda_{1} /= \lambda_{2}$, $\lambda_{1} /= \lambda_{2}$ car
$\lambda_{1}$ est réel et les deux autres ne le sont pas.
Ainsi $M$, vue comme élément de $\mathcal{M}_{3}(\mathbb{C})$, admet trois valeurs propres distinctes, soit autant que
sa taille : elle est diagonalisable dans $\mathcal{M}_{3}(\mathbb{C})$.

$M$ est diagonalisable dans $\mathcal{M}_{3}(\mathbb{C}),$ de spectre $\{\lambda_{1},\lambda_{2},\lambda_{2}\}$ (trois éléments distincts).

$\square$

**Commentaire du correcteur.** Le critère « $r$ valeurs propres distinctes en dimension $r \Rightarrow$
diagonalisable » est au programme et suffit ; inutile de calculer des sous-espaces propres. En
revanche, il faut réellement justifier la distinction des trois racines : « $\chi_{M}$ a une racine réelle et
deux complexes » ne dit rien tant qu'on n'a pas exclu qu'une racine soit double. C'est le mot «
simple » obtenu en Q19 qui verrouille l'argument. Noter aussi que $M$ n'est pas diagonalisable dans
$\mathcal{M}_{3}(\mathbb{R})$ : la question précise bien « dans $\mathbb{C}$ ».

**Question 21**

**Stratégie.** $U_{k} = M^{k-1}U_{1}$ et $M^{k-1} = QD^{k-1}Q^{-1}$ : chaque coefficient de $M^{k-1}$, donc chaque
composante de $U_{k}$, est une combinaison linéaire des $\lambda_{i}^{k-1}$. Il suffit de lire la troisième composante.

**Rédaction.** D'après la question 16, $U_{k+1} = MU_{k}$ pour tout $k \geqslant 1$, donc par récurrence immédiate

$\forall k \geqslant 1, U_{k} = M^{k-1}U_{1}.$

D'après la question 20, $M = QDQ^{-1}$ avec $Q \in GL_{3}(\mathbb{C})$ et $D = diag(\lambda_{1},\lambda_{2},\lambda_{2})$. Alors $M^{k-1} =$
$QD^{k-1}Q^{-1}$ et
$U_{k} = QD^{k-1} Q^{-1}U_{1}.$

$-_{1} \left(v_{1}\right)$
Posons $V = Q U_{1} = \left(vv_{2}\right) \in \mathcal{M}_{3,1}(\mathbb{C})$ et notons $(w_{1},w_{2},w_{3})$ la troisième ligne de $Q$. Comme

$k_{-1} \left( \lambda_{1 k-1}^{k-1}v_{1} \right) 3$

$D V = \left(_{\frac{\lambda_{2}}{\lambda_{2}}k-1}v2 \right)$, la troisième composante de $U_{k}$ vaut
$v_{3}$

$P(X_{3} = k) = \bigl(U_{k}\bigr)_{3} = w_{1}v_{1} \lambda_{1}^{k-1} + w_{2}v_{2} \lambda_{2}^{k-1} + w_{3}v_{3} \lambda_{2}^{k-1}.$

En posant $A = w_{1}v_{1}$, $B = w_{2}v_{2}$ et $C = w_{3}v_{3}$, qui sont trois complexes ne dépendant pas de $k$, on
obtient
$3 k-1 k-1 k-1$
$\mathbb{C} \geqslant$
$\frac{\exists(A,B,C) \in , \forall k 1, P(X_{3} = k) = A\lambda_{1} + B\lambda_{2} + C \lambda_{2} ,}{1[ (question 18) et \lambda \in \mathbb{C}.}$

avec $\lambda_{1} \in]0, 2 \square$

**Commentaire du correcteur.** L'énoncé insiste : « sans calculer $Q$ ». C'est tout l'intérêt de
la méthode — on n'a besoin que de l'existence de $Q$, et les coefficients $A,B,C$ sont déterminés
ensuite par les conditions initiales (question 22). Deux points de vigilance : la troisième composante
de $U_{k}$ est bien $P(X_{3} = k)$ (relire la définition de $U_{k}$), et l'exposant est $k - 1$, pas $k$, parce que
$U_{k} = M^{k-1}U_{1}$.

**Question 22**

**Stratégie.** On écrit la formule de la question 21 pour $k = 1,2,3$, où les valeurs sont connues
(question 14). Le système obte a trois inconnues ; pour n'extraire que $A$, on utilise l'équation du
$\frac{nu}{\lambda_{2}}$
second degré vérifiée par $\lambda_{2}$ et , qui permet d'éliminer $B$ et $C$ d'un coup.

**Rédaction.** Écrivons la relation de la question 21 pour $k = 1,2,3$, en utilisant $P(X_{3} = 1) =$
$P(X_{3} = 2) = 0$ et $P(X_{3} = 3) = p^{3}$ (question 14) :

$2 2 2 3$
$(L_{1}) : A + B + C = 0, (L_{2}) : A\lambda_{1} + B\lambda_{2} + C\lambda_{2} = 0, (L_{3}) : A\lambda_{1} + B\lambda_{2} + C\lambda_{2} = p .$

Posons $s = \lambda_{2} + \lambda_{2}$ et $m = \lambda_{2}\lambda_{2} = \vert\lambda_{2}\vert^{2}$, de sorte que $\lambda_{2}$ et $\lambda_{2}$ sont racines de $X^{2} - sX + m$ :

$2 2$
$\lambda_{2} = s\lambda_{2} - m, \lambda_{2} = s\lambda_{2} - m.$

Alors

$B\lambda_{2}^{2} + C\lambda_{2}^{2} = s\bigl(B\lambda_{2} + C\lambda_{2}\bigr) - m(B + C)^{(L1)}=^{,(L2)} s(-A\lambda_{1}) - m(-A) = A(m - s\lambda_{1}).$

En reportant dans $(L_{3})$ :
$A\bigl(\lambda_{1}^{2} - s\lambda_{1} + m\bigr) = p^{3}.$

Or $\lambda_{1}^{2} - s\lambda_{1} + m = (\lambda_{1} - \lambda_{2})(\lambda_{1} - \lambda_{2})$, qui est non nul car $\lambda_{1} /= \lambda_{2}$ et $\lambda_{1} /= \lambda_{2}$ (question 20). D'où

$A = \frac{p^{3}}{(\lambda_{1} - \lambda_{2})(\lambda_{1} - \lambda_{2})} = \frac{p^{3}}{\vert\lambda_{1} - \lambda_{2}\vert^{2}} > 0.$

(La dernière égalité vient de $\lambda_{1} \in \mathbb{R}$ : $\lambda_{1} - \lambda_{2} = \lambda_{1} - \lambda_{2}$. En particulier $A$ est réel strictement
positif.)

**Remarque.** On peut exprimer $A$ à l'aide des seules racines : $\psi(\lambda_{1}) = 0$ donne $qp^{3} = \lambda_{1}^{3}(1 - \lambda_{1})$, et
$3$
$q = \lambda_{1} + 2Re(\lambda_{2})$ (somme des racines de $\chi_{M}$), d'où $A = \frac{\lambda_{1}(1 - \lambda_{1})}{\bigl(\lambda + 2Re(\lambda )\bigr)\vert\lambda - \lambda \vert^{2}}$.

$1 2 1 2$
$\square$

**Commentaire du correcteur.** L'astuce d'élimination via $X^{2} - sX + m$ évite la résolution
complète d'un système $3 \times 3$ à coefficients complexes ; la résolution frontale par pivot donne bien
sûr le même résultat, au prix d'un calcul nettement plus lourd. Le point à ne pas manquer : $A$ est
réel positif, ce qui sera indispensable en Q25 pour écrire un équivalent (un équivalen vec $A = 0$
$\frac{t a}{\lambda_{2}}$
n'aurait aucun sens). Enfin, il faut justifier la non-nullité du facteur $(\lambda_{1} - \lambda_{2})(\lambda_{1} - )$ avant de
diviser.

**Question 23**

**Stratégie.** Les $P(X_{3} = k)$ sont réels ; par unicité des coefficients $(A,B,C)$ (que l'on établit
ord), la conjugaison échange les rôles de $B$ et $C$, donc $C = B$ et $A \in \mathbb{R}$. Le terme $B\lambda_{2}^{k-1} +$
$\frac{d'}{B}^{\frac{ab}{\lambda_{2}}k-1}$ vaut alors $2Re\bigl(B\lambda_{2}^{k-1}\bigr)$, qu'on développe en écriture trigonométrique.

**Rédaction.** Unicité de $(A,B,C)$. Montrons que le triplet $(A,B,C)$ vérifiant les trois relations
$(L_{1}),(L_{2}),(L_{3})$ de la question 22 est unique. Par linéarité, il suffit de ontrer que le système
$\frac{m}{\lambda_{2}}$
homogène associé n'a que la solution nulle. Notons $\mu_{1} = \lambda_{1}$, $\mu_{2} = \lambda_{2}$, $\mu_{3} =$ , deux à deux distincts
d'après la question 20. Soit $(x_{1},x_{2},x_{3}) \in \mathbb{C}^{3}$ tel que

$(E_{1}) : \sum_{i=1}^{3}x_{i} = 0, (E_{2}) : \sum_{i=1}^{3}x_{i}\mu_{i} = 0, (E_{3}) : \sum_{i=1}^{3}x_{i}\mu_{i}^{2} = 0.$

Fixons $j \in \{1,2,3\}$ et posons $Q_{j}(X) = \prod_{i/=j}(X - \mu_{i}) = X^{2} - \sigma_{j}X + \pi_{j}$, où $\sigma_{j}$ et $\pi_{j}$ sont la somme
et le produit des deux $\mu_{i}$ avec $i /= j$. La combinaison $(E_{3}) - \sigma_{j}(E_{2}) + \pi_{j}(E_{1})$ s'écrit

$\sum_{i=1}^{3}x_{i} Q_{j}(\mu_{i}) = 0,$ soit $x_{j} Q_{j}(\mu_{j}) = 0,$

car $Q_{j}(\mu_{i}) = 0$ pour $i /= j$. Or $Q_{j}(\mu_{j}) = \prod_{i/=j}(\mu_{j} - \mu_{i}) /= 0$. Donc $x_{j} = 0$, et ce pour $j = 1,2,3$ : le
système homogène n'a que la solution nulle, et le triplet $(A,B,C)$ est unique.

Conjugaison. Pour tout $k \geqslant 1$, $P(X_{3} = k)$ est réel, donc en conjuguant la relation de la question
21 : $k_{-1}$
$P(X_{3} = k) = A\lambda_{1}^{k-1} + B \lambda_{2} + C \lambda_{2}^{k-1}$

( $\lambda$ st réel). Le triplet $(A,C )$ vérifie donc le même système que $(A,B,C)$ ; par unicité, $A = A$
$\frac{1 e}{C} \frac{,B}{B}$
et $= B$, soit $A \in \mathbb{R}$ et $C =$ .

$\lambda_{k-}É_{1}$ c $=$ rit $ru_{k}r_{-}e_{1}$ t $\bigl($ r $c$ ig $o$ o $s$ n $(($ o $k$ m$-$ ét $1$ ri$)$ q $\theta$ u$)$ e $+$. $i$ É $s$ c $i$ r $n$ i $($ v $($ o $k$ n$-$ s $\lambda1_{2})\theta=)\bigr)$, $ree^{i}t^{\theta}$ avec $r = \vert\lambda_{2}\vert > 0$ et $\theta$ un argument de $\lambda_{2}$. Alors

$2$
$B\lambda_{2}^{k-1} + B \lambda_{2}^{k-1} = 2Re\Bigl(B\lambda_{2}^{k-1}\Bigr) = 2r^{k-1}\Bigl(Re(B)cos((k - 1)\theta) - Im(B)sin((k - 1)\theta)\Bigr).$

En posant
$a = A \in \mathbb{R}, b = 2Re(B) \in \mathbb{R}, c = -2Im(B) \in \mathbb{R},$

on obtient

$\forall k \in \mathbb{N}^{\ast}, P(X_{3} = k) = a\lambda_{1}^{k-1} + br^{k-1} cos\bigl((k - 1)\theta\bigr) + cr^{k-1} sin\bigl((k - 1)\theta\bigr), (a,b,c) \in \mathbb{R}^{3}.$

$\square$

**Commentaire du correcteur.** Le passage « les $P(X_{3} = k)$ sont réels donc $C = B$ » n'est licite
que grâce à l'unicité du triplet : sans elle, on ne pou ait rien conclure. C'est le point où une copie
$\frac{rr}{B}$
perd le plus facilement des points, en affirmant $C =$ sans justification. Attention aussi au signe :
c'est $c = -2Im(B)$, car $Re(BW) = Re(B)Re(W) - Im(B)Im(W)$.

**Question 24**

**Stratégie.** Enchaînement de quatre étapes courtes. $q < \lambda_{1}$ vient du signe de $\chi_{M}(q)$ et du tableau
d $\vert z$ e$-$ va $1$ r $\vert_{2}$ ia $=$ tio $\vert$ n $z$ s $\vert_{2}$ d$-$ e $2$ Q $R$ 1 $e$ 8 $(z$. $)$ L $+$ a $1$ s.oEmnmfiendlaesrerlaactiinoens $\psi$ d $($ o $\lambda$ n$)$ n $=$ e $R0$, $e($ s $\lambda$ o $i^{2}$ t$)\lambda<_{3}(0\lambda$.$-$ L $1$ e$)$ m $=$ o$-$ du $q$ l $pe_{3}$, $\vert\lambda c^{2}$ om$-$ p $1$ a $\vert$ reselecsamlcuoldeupleasr.

**Rédaction.** (i) $q < \lambda_{1}$. On calcule

$\chi_{M}(q) = q^{3} - q \cdot q^{2} - pq \cdot q - p^{2}q = -pq^{2} - p^{2}q = -pq(q + p) = -pq < 0.$

D'après le tableau de variations établi en Q18, $\chi_{M} < 0$ sur $[0,\lambda_{1}[$ et $\chi_{M} > 0$ sur $]\lambda_{1},+\infty[$. Comme
$q > 0$ et $\chi_{M}(q) < 0$, on a nécessairement $q \in [0,\lambda_{1}[$, donc

$q < \lambda_{1} .$

(ii) $Re(\lambda_{2}) < 0$. La somme des racines de $\chi_{M}(X) = X^{3} - qX^{2} - pqX - p^{2}q$ vaut $q$ :

$\lambda_{1} + \lambda_{2} + \lambda_{2} = q,$ soit $2Re(\lambda_{2}) = q - \lambda_{1} < 0$

$\frac{Re(\lambda_{2}) < 0}{1. Pour tout} 2 2$
d'après (i). Donc .

(iii) $\vert\lambda_{2} - 1\vert > z \in \mathbb{C}$, $\vert z - 1\vert = \vert z\vert - 2Re(z) + 1$. Avec $z = \lambda_{2}$ :

$\vert\lambda_{2} - 1\vert^{2} = \vert\lambda_{2}\vert^{2} - 2Re(\lambda_{2}) + 1 > 1,$

car $\vert\lambda_{2}\vert^{2} > 0$ ( $\lambda_{2} /= 0$ puisque $\chi_{M}(0) = -p^{2}q /= 0$) et $-2Re(\lambda_{2}) > 0$ d'après (ii). D'où $\vert\lambda_{2} - 1\vert > 1$ .

véri(fiievn)t $\vert\lambda X_{2}\vert_{3}(<X\lambda-_{1}$. $1$ D$)$ ' $=$ ap$-$ rè $q$ s $pl_{3}$ a. qDuoenstcio:n 19, $\lambda_{1}$ et $\lambda_{2}$ sont racines de $\psi(X) = X^{4}-X^{3}+qp^{3}$, c'est-à-dire

$\lambda_{1}^{3}(1 - \lambda_{1}) = qp^{3}$ et $\vert\lambda_{2}\vert^{3} \vert\lambda_{2} - 1\vert = \vert\lambda_{2}^{3}(\lambda_{2} - 1)\vert = qp^{3}.$

Comme $\lambda_{1} \in]0,1[$, on a $0 < 1 - \lambda_{1} < 1$, donc

$\vert\lambda_{2}\vert^{3} \vert\lambda_{2} - 1\vert = \lambda_{1}^{3}(1 - \lambda_{1}) < \lambda_{1}^{3}.$

Et comme $\vert\lambda_{2} - 1\vert > 1$ d'après (iii),

$\vert\lambda_{2}\vert^{3} < \vert\lambda_{2}\vert^{3} \vert\lambda_{2} - 1\vert < \lambda_{1}^{3}.$

La fonction $x \mapsto x^{3}$ étant strictement croissante sur $\mathbb{R}^{+}$, on conclut

$\vert\lambda_{2}\vert < \lambda_{1}.$

$\square$

**Commentaire du correcteur.** C'est une question en quatre marches, chacune utilisant la
précédente : sauter (ii) rend (iii) impossible. Deux détails de rigueur : il faut savoir que $\chi_{M}$ est
négatif avant $\lambda_{1}$ et positif après (c'est le tableau de variations de Q18, pas seulement le fait que $\lambda_{1}$
sl'oéiqturiavcailneen)t,deet iQl 2fa5uptovsésriibfileer: $\lambda l_{2}$ e$/=$ ter $0$ maevaonstcidll'aanffitremsterst $\vert$ r $\lambda$ i $c_{2}$ t $\vert^{2}$ em $>$ e $0$ n.t Lnéegrléigsuealtbalte $\vert$ d $\lambda e_{2}$ v $\vert$ a $<$ nt $\lambda\lambda_{1 k}$ e.st ce qui rend

$1$

**Question 25**

**Stratégie.** Dans l'écriture réelle de la question 23, le terme oscillant est majoré en module par
$($ l' $\vert$ é $b$ q $\vert$ u $+$ iv $\vert$ a $c$ l $\vert$ e$)$ n $rt^{k-}e^{1}$ n advéeccou $r$ le. $= \vert\lambda_{2}\vert < \lambda_{1}$ : il est donc négligeable devant $\lambda_{1}^{k-1}$. Comme $a = A > 0$,

**R** av **é** e **d** c **a** $r$ **c** $=$ **tio** $\vert\lambda$ **n.** $\vert$. PRoeuprretnoounts $k$ l,a question 23 : $P(X_{3} = k) = a\lambda_{1}^{k-1}+r^{k-1}\bigl(bcos((k-1)\theta)+csin((k-1)\theta)\bigr)$

$2$

$\vert r^{k-1}\bigl(bcos((k - 1)\theta) + csin((k - 1)\theta)\bigr)\vert \leqslant (\vert b\vert + \vert c\vert)r^{k-1},$

donc $\bigl( \bigr)_{k-1}$
$\vert\frac{P(X_{3} = k)}{a\lambda^{k-1}}_{1} - 1\vert \leqslant \frac{\vert b\vert + \vert c\vert}{a} \frac{r}{\lambda_{1}} -_{k}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0,$

puisque $0 \leqslant r/\lambda_{1} < 1$ (question 24) et $a = A > 0$ (question 22). Donc

$P(X_{3} = k)_{k\rightarrow}\sim_{+\infty} A\lambda_{1}^{k-1} = \frac{A}{\lambda_{1}} \lambda_{1}^{k}.$

En posant $m = A/\lambda_{1}$, on obtient un réel $m > 0$ (car $A > 0$ et $\lambda_{1} > 0$) tel que

$P(X_{3} = k)_{k\rightarrow}\sim_{+\infty} m\lambda_{1}^{k}, m = \frac{p^{3}}{\lambda_{1} (\lambda_{1} - \lambda_{2})(\lambda_{1} - \lambda_{2})} = \frac{p^{3}}{\lambda_{1} \vert\lambda_{1} - \lambda_{2}\vert^{2}} > 0.$

On peut aussi écrire $m = \frac{p^{3}}{\lambda_{1} \chi^{\prime} (\lambda_{1})}$, puisque $\chi_{M}^{\prime}(\lambda_{1}) = (\lambda_{1} - \lambda_{2})(\lambda_{1} - \lambda_{2})$. $\square$

$M$

**Commentaire du correcteur.** Un équivalent ne se démontre jamais « parce que le reste est
plus petit » : il faut faire apparaître le quotient et montrer qu'il tend vers $1$, ce qui exige $a /= 0$.
C'est pourquoi la question 22 faisait calculer $A$ et non $B$ ou $C$. Attention également au décalage
d'exposant : la question 23 fournit $\lambda_{1}^{k-1}$ et l'énoncé demande un équivalent en $\lambda_{1}^{k}$, d'où la division
par $\lambda_{1}$ dans $m$.

**II — Un cas particulier**

**Question 26**

**Stratégie.** On écrit $\chi_{M}$ pour $p = 3/4$, $q = 1/4$, on substitue $X/4$ et on chasse les dénominateurs.
Les racines entières éventuelles divisent le terme constant.

**Rédaction.** Pour $p = 3/4$ et $q = 1/4$ :

$\chi_{M}(X) = X^{3} - \frac{1}{4}X^{2} - \frac{3}{16}X - \frac{9}{64}.$

Donc $\chi_{M}\bigl(\frac{X}{4}\bigr) = \frac{X^{3}}{64} - \frac{1}{4} \cdot \frac{X^{2}}{16} - \frac{3}{16} \cdot \frac{X}{4} - \frac{9}{64} = \frac{1}{64}\Bigl(X^{3} - X^{2} - 3X - 9\Bigr).$

Posons $R(X) = X^{3} - X^{2} - 3X - 9$. Si $d \in \mathbb{N}^{\ast}$ est racine de $R$, alors $d$ divise le terme constant $9$,
donc $d \in \{1,3,9\}$. On teste : $R(1) = 1 - 1 - 3 - 9 = -12 /= 0$, $R(9) = 729 - 81 - 27 - 9 = 612 /= 0$,
et
$R(3) = 27 - 9 - 9 - 9 = 0.$

(De plus $R(0) = -9 /= 0$.) Donc

$3$ est une racine (l'unique racine entière naturelle) de $\chi_{M}\bigl(\frac{X}{4}\bigr).$

$\square$

**Commentaire du correcteur.** Le changement de variable $X \mapsto X/4$ n'a d'autre but que de
rendre le polynôme à coefficients entiers, où la recherche de racines rationnelles est immédiate. Il
faut penser à multiplier par $64$ (le facteur ne change pas les racines) et tester les diviseurs de $9$ ;
annoncer « $3$ est racine » sans vérification est insuffisant, le calcul $R(3) = 0$ doit figurer. On notera
que la racine trouvée redonne $\lambda_{1} = 3/4 = p$ : pour $p = 3/4$, la racine dominante coïncide avec $p$ —
cas particulier qui ne se produit que pour cette valeur.

**Question 27**

**Stratégie.** On factorise $R(X) = X^{3}-X^{2}-3X-9$ par $X-3$ (division euclidienne ou identification),
puis on résout le trinôme restant. Les racines de $\chi_{M}$ s'obtiennent en divisant par $4$.

**Rédaction.** Comme $3$ est racine de $R$, on factorise :

$R(X) = X^{3} - X^{2} - 3X - 9 = (X - 3)\bigl(X^{2} + 2X + 3\bigr),$

ce qu'on vérifie en développant : $(X - 3)(X^{2} + 2X + 3) = X^{3} + 2X^{2} + 3X - 3X^{2} - 6X - 9 =$
$X^{3} - X^{2} - 3X - 9$.
Le trinôme $X^{2} + 2X + 3$ a pour discriminant $4 - 12 = -8 < 0$ : ses racines sont
$\sqrt{8}$
$\sqrt{2}$
$\frac{-2 \pm i}{2} = -1 \pm i .$

$\sqrt{2} \sqrt{2}$
Les racines de $R$, donc de $\chi_{M}(X/4)$, sont ainsi $3$, $-1 + i$ et $-1 - i$ . Enfin, $z$ est racine de $\chi_{M}$
si et seulement si $4z$ est racine de $X \mapsto \chi_{M}(X/4)$. D'où

$Sp_{\mathbb{C}}(M) = \Bigl\{\lambda_{1} = \frac{3}{4}, \lambda_{2} = \frac{-1 + i}{4}\sqrt{2}, \lambda_{2} = \frac{-1 - i}{4}\sqrt{2}\Bigr\}.$

Contrôles. Somme des racines : $\frac{3 - 1 - 1}{4} = \frac{1}{4} = q \checkmark$. Produit : $\frac{3}{4} \cdot \frac{1 + 2}{16} = \frac{9}{64} = p^{2}q \checkmark$. Enfin
$\sqrt{3}$
$\vert\lambda_{2}\vert = 4 \approx 0,433 < \frac{3}{4} = \lambda_{1}$, conformément à la question 24, et $Re(\lambda_{2}) = -\frac{1}{4} < 0 \checkmark$. $\square$

**Commentaire du correcteur.** La vérification par les relations coefficients-racines coûte deux
lignes et sécurise le résultat : c'est exactement le genre de contrôle qu'une copie doit s'imposer avant
d'enchaîner sur la question suivante. Piège d'échelle : les racines de $\chi_{M}$ sont les racines de $R$ divisées
par $4$, pas multipliées.

$Im \vert^{z\vert} = 1$

$\lambda_{2} \vert^{z\vert} = \lambda^{1}$

$r = \frac{\surd 3}{4} \theta$

$3 Re$
$\lambda_{1} = 4$

$\lambda_{2}$

$Re(\lambda2) = -_{4}^{1} < 0$

Figure 3: Les trois racines de $\chi_{M}$ pour $p = 3/4$ dans le plan complexe. Elles sont toutes de module
$< 1$ ; les deux racines non réelles sont strictement à l'intérieur du cercle de rayon $\lambda_{1}$, ce qui illustre
l'inégalité $\vert\lambda_{2}\vert < \lambda_{1}$ de la question 24 et explique la domination du terme $\lambda_{1}^{k}$ dans l'équivalent.

**Question 28**

**Stratégie.** On applique la question 25 avec les valeurs explicites de $\lambda_{1}$ et $\lambda_{2}$ trouvées en Q27.

**Rédaction.** D'après la question 25, $P(X_{3} = k) \sim m\lambda_{1}^{k}$ avec $m = \frac{p^{3}}{\lambda_{1} \vert\lambda_{1} - \lambda_{2}\vert^{2}}$. Ici $p = 3/4$,

$\sqrt{2}$
$\lambda_{1} = 3/4$ et $\lambda_{2} = \frac{-1 + i}{4}$, donc

$\sqrt{2}\surd$
$\lambda_{1} - \lambda_{2} = \frac{3}{4} + \frac{1}{4} - \frac{i 2}{4} = 1 - \frac{i}{4}, \vert\lambda_{1} - \lambda_{2}\vert^{2} = 1 + \frac{2}{16} = \frac{9}{8}.$

Comme $p^{3} = \frac{27}{64}$ :

$m = \frac{27/64}{\cdot} = \frac{27/64}{27/32} = \frac{32}{64} = \frac{1}{2}.$
$\frac{3}{4} \frac{9}{8}$

D'où
$P(X_{3} = k)_{k\rightarrow}\sim_{+\infty} \frac{1}{2} \bigl(\frac{3}{4}\bigr)^{k} (p = 3/4).$

Contrôle numérique. La récurrence de Q15 donne $P(X_{3} = 20) \approx 1,5857 \cdot 10^{-3}$ tandis que
$\frac{1}{2}(3/4)^{20} \approx 1,5856 \cdot 10^{-3}$ : le quotient des deux vaut $1,00008$. $\square$

**Commentaire du correcteur.** Question de récolte : tout le travail a été fait en Q22, Q25 et
Q27. L'erreur la plus coûteuse serait d'oublier le facteur $1/\lambda_{1}$ entre $A$ et $m$, ce qui donnerait $\frac{3}{8}(3/4)^{k}$
au lieu de $\frac{1}{2}(3/4)^{k}$. Un contrôle numérique sur un ou deux rangs (la calculatrice est autorisée) lève
tout doute.
## C — L'étude générale par le calcul de la fonction génératrice

**Question 29**

**Stratégie.** Généralisation immédiate des questions 4 et 14.

**Rédaction.** Il faut au moins $n$ lancers pour observer $n$ piles consécutifs, donc $(X_{n} = k)$ est
impossible pour $k < n$. Et $(X_{n} = n)$ est réalisé si et seulement si les $n$ premiers lancers donnent
tous pile, d'où, par indépendance :

$\forall k \in \{1,...,n - 1\}, P(X_{n} = k) = 0, P(X_{n} = n) = p^{n}.$

$\square$

**Commentaire du correcteur.** Rien à démontrer de plus, mais il faut couvrir les deux cas ( $k < n$
et $k = n$) : l'énoncé demande les valeurs pour tous les $k \in \{1,...,n\}$. Ces $n$ valeurs sont les
conditions initiales de la récurrence d'ordre $n$ qui suit.

**Question 30**

**Stratégie.** Système complet d'événements « rang du premier face parmi les $n$ premiers lancers »,
exactement comme en Q6 et Q15, avec $n + 1$ issues.

**Rédaction.** Notons $P_{i}$ (resp. $F_{i}$) l'événement « le $i$-ième lancer donne pile (resp. face) ». Posons,
pour $i \in \{1,...,n\}$,

$E_{i} = P_{1} \cap \cdot\cdot\cdot \cap P_{i-1} \cap F_{i} ($ donc $E_{1} = F_{1}),$ et $E_{0} = P_{1} \cap \cdot\cdot\cdot \cap P_{n}.$

Ces $n + 1$ événements sont deux à deux incompatibles (ils sont caractérisés par le rang du premier
face parmi les $n$ premiers lancers, ou son absence) et leur réunion est $\Omega$ : c'est un système complet
d'événements. Par indépendance, $P(E_{i}) = p^{i-1}q > 0$ et $P(E_{0}) = p^{n} > 0$.

Soit $k > n$. Sachant $E_{0}$, on a $X_{n} = n /= k$, donc $P_{E0}(X_{n} = k) = 0$.
Sachant $E_{i}$ ( $1 \leqslant i \leqslant n$), le lancer de rang $i$ donne face : aucune série de $n$ piles consécutifs ne
peut utiliser un lancer de rang $\leqslant i$ (les $i - 1 \leqslant n - 1$ premiers piles sont interrompus par ce face).
La première série de $n$ piles apparaît donc au rang $k$ si et seulement si elle apparaît au rang $k - i$
dans la suite des lancers $i + 1,i + 2,...$, suite de lancers indépendants de même loi et indépendante
des $i$ premiers. Donc $P_{E_{i}}(X_{n} = k) = P(X_{n} = k - i)$, licite car $k - i \geqslant k - n \geqslant 1$.

La formule des probabilités totales donne

$\forall k > n, P(X_{n} = k) = \sum_{i=1}^{n}q p^{i-1}P(X_{n} = k - i)$

c'est-à-dire $P(X_{n} = k) = qP(X_{n} = k - 1) + qpP(X_{n} = k - 2) + \cdot\cdot\cdot + qp^{n-1}P(X_{n} = k - n)$. $\square$

**Commentaire du correcteur.** La rédaction est identique à celles de Q6 et Q15 ; la seule
nouveauté est qu'il faut manipuler un système complet à $n+1$ événements et vérifier que les indices
$k - i$ restent $\geqslant 1$, ce qui impose exactement $k > n$. L'argument « le face du rang $i$ empêche toute
série de chevaucher les $i$ premiers lancers » doit être écrit : c'est lui qui rend le conditionnement
légitime.

**Question 31**

**Stratégie.** $f(1)$ se calcule par la somme géométrique $\sum_{i=1}^{n} p^{i-1}$. Le résultat $f(1) = p^{n} > 0$ et la
continuité de $f$ fournissent alors un voisinage de $1$ sur lequel $f > 0$ ; on y choisit $t$ en veillant à
$t > p$.

$n$
**Rédaction.** Calcul de $f(1)$. Comme $p /= 1$, $\sum_{i=1}^{i-1}p = \frac{1 - p^{n}}{1 - p} = \frac{1 - p^{n}}{q}$, donc

$n$
$f(1) = 1 - q \sum_{i=1}^{i-1}p = 1 - q \cdot \frac{1 - p^{n}}{q} = 1 - (1 - p^{n}),$

soit
$f(1) = p^{n} > 0.$

Existence de $t$. La fonction $f$ est polynomiale sur $[0,1]$, donc continue en $1$. Comme $f(1) = p^{n} >$
$0$, il existe $\delta > 0$ tel que
$\forall s \in [1 - \delta,1], f(s) > 0.$
Quitte à diminuer $\delta$, on peut supposer $1 - \delta > p$ (c'est possible car $p < 1$) et $\delta < 1$. Choisissons
alors
$t = 1 - \frac{\delta}{2}.$

Alors $t \in [1 - \delta,1]$, donc $f(t) > 0 \geqslant 0$ ; et $p < 1 - \delta < t < 1$, donc $t \in]p,1[$. D'où

$\exists t \in]p,1[$ tel que $f(t) \geqslant 0.$

$\square$

**Commentaire du correcteur.** La conclusion repose entièrement sur la continuité de $f$ en $1$ :
c'est elle qu'il faut nommer, avec la traduction en $\epsilon$- $\delta$ (ou par le théorème des valeurs intermédiaires
appliqué entre un point où $f < 0$ et $1$, si l'on préfère). Deux contraintes doivent être satisfaites
simultanément : $f(t) \geqslant 0$ et $t > p$ strictement — la seconde servira en Q32 pour majorer $p^{n}$ par $t^{n}$.
Réécrire l'inégalité $f(t) \geqslant 0$ sous la forme $q \sum_{i=1}^{n} p^{i-1}t^{n-i} \leqslant t^{n}$ est la clé de la question suivante ;
on a tout intérêt à le faire dès maintenant.

$n f(t)$
$p$

$t$
$p t 1$

Figure 4: Allure de $f$ sur $[0,1]$ pour $n = 3$ et $p = 1/2$ : $f(0) = -qp^{n-1} < 0$ et $f(1) = p^{n} > 0$. La
continuité fournit tout un intervalle $]t_{\ast},1]$ sur lequel $f \geqslant 0$ ; on y choisit $t$ avec $t > p$. Le point $t_{\ast}$
(ici $\approx 0,92$) est la plus grande racine de $f$ : c'est aussi la racine dominante de la récurrence.

**Question 32**

**Stratégie.** Récurrence forte. L'initialisation traite les rangs $1$ à $n$ grâce à la question 29 et à $p < t$
; l'hérédité utilise la relation de la question 30 et l'inégalité $q \sum_{i=1}^{n} p^{i-1}t^{n-i} \leqslant t^{n}$, qui est exactement
$f(t) \geqslant 0$.

**Rédaction.** Le réel $t \in]p,1[$ vérifie $f(t) \geqslant 0$, c'est-à-dire

$n$
$q \sum_{i=1}^{i-1}p t^{n-i} \leqslant t^{n}.$ ( $\ast$)

Montrons par récurrence forte la propriété $\mathcal{H}_{k}$ : « $P(X_{n} = k) \leqslant t^{k}$ », pour $k \in \mathbb{N}^{\ast}$.
Initialisation ( $1 \leqslant k \leqslant n$). Si $k < n$, $P(X_{n} = k) = 0 \leqslant t^{k}$ car $t > 0$. Si $k = n$, $P(X_{n} = n) =$
$p^{n} \leqslant t^{n}$ car $0 < p < t$ et $x \mapsto x^{n}$ est croissante sur $\mathbb{R}^{+}$. Donc $\mathcal{H}_{1},...,\mathcal{H}_{n}$ sont vraies.

Hérédité. Soit $k > n$ et supposons $\mathcal{H}_{j}$ vraie pour tout $j \in \{1,...,k - 1\}$. Comme $k > n$, la
question 30 s'applique, et pour $i \in \{1,...,n\}$ on a $1 \leqslant k - i \leqslant k - 1$, donc $\mathcal{H}_{k-i}$ est disponible :

$n (\ast)$
$P(X_{n} = k) = \sum_{i=1}^{n}qp^{i-1}P(X_{n} = k - i) \leqslant \sum_{i=1}^{n}qp^{i-1}t^{k-i} = t^{k-n} \cdot q \sum_{i=1}^{i-1}p t^{n-i} \leqslant t^{k-n} \cdot t^{n} = t^{k},$

la mise en facteur de $t^{k-n} > 0$ préservant les inégalités. D'où $\mathcal{H}_{k}$.

Par récurrence forte,
$\forall k \in \mathbb{N}^{\ast}, P(X_{n} = k) \leqslant t^{k}.$

$\square$

**Commentaire du correcteur.** L'initialisation porte sur $n$ rangs, pas sur un seul : la récurrence
de Q30 est d'ordre $n$. Deux erreurs à éviter : n'initialiser qu'en $k = 1$ (la relation de récurrence n'est
alors pas utilisable au rang $n + 1$), et oublier la comparaison $p^{n} \leqslant t^{n}$, qui est précisément la raison
pour laquelle l'énoncé impose $t > p$ en Q31. Toute la question tient dans la mise en facteur de $t^{k-n}$.

**Question 33**

**S** Pde **t** o **r** u $G$ **a** r **t** l **é**'e **g** xe **i** p **e** llr**.** ee-smsLiêoamnm,e,oandjo'moraùutliutoinnpeldiéeeqlluaaarqtéuicoeunsrtrdieounncp3er2epmdaorien $z$ r $n^{k}$ deeeltagorcéno.nsovmermgeen:celaabsosomlumeedseelraéseéxrpieripmoeuern $\vert z$ f $\vert$ on $<$ ct $1$ i$/$ o $t$ n.

$Xn$

c **R** $k$ o$)$ **é** m $zd^{k}$ p $\vert$ **a** a **c** $\leqslant$ r **t** a **i** i **o** s $($ o **n** $t\vert$ n**.** $z\vert$ d$)^{k}$ eD,soétmreiraemisneàe gtdeéernmdéréeafislnpidot'isuoinntie.fs,Sséolraiites $z$ égri $\in$ éeom $\mathbb{C}$ éatvr $P$ ieqc $($ u $X\vert$ e $z\vert$ c $=<$ on $k$ v $1)$ e$/z$ r $tg_{k}$.ecDnot'neavpperruègsiesqlaaubeqsuo $0$ elus $<$ tmioen $t$ n $\vert$ t $z$ 3. $\vert$ 2D, $<$ o $\vert P$ n $1$ c $($. $X^{n}$ Pa $=$ r

$\sum_{k} n$

$G_{Xn}(z) = \sum_{k=1}^{+\infty}P(X_{n} = k)z^{k}$

est bien définie pour tout $z$ tel que $\vert z\vert < 1/t$ (et son rayon de convergence est $\geqslant 1/t > 1$).

Calcul. Notons $u_{k} = P(X_{n} = k)$ et $G = G_{Xn}$. Par convergence absolue, on peut sommer
et réordonner librement. D'après les questions 29 et 30, $u_{k} = 0$ pour $k < n$, $u_{n} = p^{n}$ et $u_{k} =$
$\sum_{i=1}^{n} qp^{i-1}u_{k-i}$ pour $k > n$. Donc

$G(z)-p^{n}z^{n} = \sum_{k>n}u_{k}z^{k} = \sum_{k>n i=1}^{n}\sum qp^{i-1}u_{k-i}z^{k} = \sum_{i=1}^{n}qp^{i-1}z\sum_{k>n}^{i}u_{k-i}z^{k-i} = \sum_{i=1}^{n}qp^{i-1}z^{i} \sum_{j>n-i}u_{j}z^{j},$

l'interversion des deux sommations étant licite car la famille double est sommable (majoration
$\vert$ d $q$ o $pn^{i-}c^{1}u z^{k}\vert u\leqslant z_{j}q(=t\vert z\vert)$ et $unz_{j}$ es $=$ t fi $G$ n $($ i $z$)$)$.. IOlrvipeonutr $i \geqslant 1$ on a $n - i < n$, et $u_{j} = 0$ pour $j < n$,
$\sum_{j>n-i}^{k-i} j \sum_{j\geqslant n}^{k} j$

$G(z) - p^{n}z^{n} = G(z) \cdot q \sum_{i=1}^{i-1}^{n}p z^{i},$ soit $G(z)\Bigl(1 - q \sum_{i=1}^{i-1}^{n}p z^{i}\Bigr) = p^{n}z^{n}.$

Comme $\vert z\vert < 1/t < 1/p$, on a $pz /= 1$ et

$n$
$q \sum_{i=1}^{i-1}p z^{i} = qz \cdot \frac{1 - (pz)^{n}}{1 - pz},$

d'où
$n$
$1 - q \sum_{i=1}^{i-1}p z^{i} = \frac{(1 - pz) - qz\bigl(1 - (pz)^{n}\bigr)}{1 - pz} = \frac{1 - pz - qz + qp^{n}z^{n+1}}{1 - pz} = \frac{qp^{n}z^{n+1} - z + 1}{1 - pz},$

e:fancs'tuieltuislr'iasvanannututl $p$ a $1z$ i.t $+$ Oen $q$ n $zzp_{0}=$ e,ul $z$ ta.droEenlnacfitindoinvleiscfeia-rdc:teesusurs $1$ d$-$ on $q$ n $\sum_{i=1}^{n}$ erait $pp^{i- n}z_{0}^{1 n}z^{i}=$ ne $0$,s'daonnncul $ze_{0}$ p $=$ as $0$ s,uarlolersdqisuq'uene $\vert zz\vert=<01$ c$/$ e $t$

$\forall z \in \mathbb{C}, \vert z\vert < \frac{1}{t}, G_{Xn}(z) = \frac{p^{n}z^{n}(1 - pz)}{qp^{n}z^{n+1} - z + 1}$

Conséquence. En $z = 1$ (licite car $1 < 1/t$) : $G_{Xn}(1) = \frac{p^{n}(1 - p)}{qp^{n} - 1 + 1} = \frac{p^{n}q}{qp^{n}} = 1$. Donc

$\sum_{k\geqslant1} P(X_{n} = k) = 1$ et $P(X_{n} = +\infty) = 0$ : $X_{n}$ est presque sûrement finie, ce qui généralise la
question 10. $\square$

**Commentaire du correcteur.** Trois points de rigueur, tous sanctionnés s'ils manquent. (i)
L'interversion des sommations doit être justifiée par la sommabilité, que fournit la question 32. (ii)
Il faut vérifier $1-pz /= 0$ avant d'utiliser la somme géométrique, ce qui découle de $t > p$. (iii) Il faut
s'assurer que l'on divise par une quantité non nulle sur tout le disque. Le corollaire $P(X_{n} = +\infty) = 0$
est « gratuit » et indispensable pour parler de $E(X_{n})$ à la question suivante.

**Question 34**

**Stratégie.** Le rayon de convergence de $G_{Xn}$ est $\geqslant 1/t > 1$ : $1$ est intérieur, donc la série dérivée
converge en $1$ et $E(X_{n}) = G_{Xn}^{\prime}(1)$. On dérive le quotient obtenu en Q33.

**Rédaction.** Existence. D'après la question 33, la série entière $\sum_{k} P(X_{n} = k)z^{k}$ a un rayon de
caobnsovleurmgeennctee $R$ n $z\geqslant=1/1t$: $>$ la $1$ f.amLiallesé $\bigl($ r $k$ ie $P$ d $(X$ é $r_{n}$ iv $=$ ée $k\sum_{k})\bigr)_{k\geqslant}k_{1}P$ e $($ s $Xt^{n}$ so $=$ mm $k)$ a $zb^{k}l^{-}$ e$.^{1}$ Caolme mmeêm $Xe_{n}$ reasytopnr,esdqounecscûornevmeergnet

finie (question 33), $X_{n}$ est d'espérance finie et $E(X_{n}) = G_{Xn}^{\prime}(1)$.

Calcul. Écrivons $G_{Xn} = N/D$ avec

$N(z) = p^{n}\bigl(z^{n} - pz^{n+1}\bigr), D(z) = 1 - z + qp^{n}z^{n+1}.$

Alors

$N(1) = p^{n}(1 - p) = qp^{n}, N^{\prime}(z) = p^{n}\bigl(nz^{n-1} - p(n + 1)z^{n}\bigr), N^{\prime}(1) = p^{n}\bigl(n - p(n + 1)\bigr),$

$D(1) = qp^{n}, D^{\prime}(z) = -1 + q(n + 1)p^{n}z^{n}, D^{\prime}(1) = -1 + q(n + 1)p^{n}.$

D'où

$E(X_{n}) = G_{Xn}^{\prime}(1) = \frac{N^{\prime}(1)D(1) - N(1)D^{\prime}(1)}{D(1)^{2}} = \frac{p^{n}\bigl(n - p(n + 1)\bigr)qp^{n} - qp^{n}\bigl( - 1 + q(n + 1)p^{n}\bigr)}{q^{2}p^{2n}}.$

En mettant $qp^{n}$ en facteur au numérateur :

$E(X_{n}) = \frac{p^{n}\bigl(n - p(n + 1)\bigr) + 1 - q(n + 1)p^{n}}{qp^{n}} = \frac{p^{n}\bigl(n - pn - p - qn - q\bigr) + 1}{qp^{n}}.$

Or $-pn - qn = -n(p + q) = -n$ et $-p - q = -1$, donc $n - pn - p - qn - q = n - n - 1 = -1$, et

$E(X_{n}) = \frac{1 - p^{n}}{q p^{n}}.$

Contrôles. Pour $n = 1$ : $E(X_{1}) = \frac{1 - p}{qp} = \frac{1}{p} \checkmark$ (question 2). Pour $n = 2$ : $E(X_{2}) = \frac{1 - p^{2}}{qp^{2}} =$

$\frac{(1 - p)(1 + p)}{(1 - p)p^{2}} = \frac{1 + p}{p^{2}} \checkmark$ (question 13). $\square$

**Commentaire du correcteur.** L'existence de l'espérance ne se déduit pas du calcul : elle doit être
établie avant, par l'argument de rayon de convergence. La simplification finale repose sur $p+q = 1$,
employé deux fois ; toute copie qui garde $q$ et $1 - p$ mélangés s'égare. Les deux contrôles $n = 1$ et
$n = 2$ sont l'assurance-vie de la question : ils recoupent les parties A.I et A.II.

**Question 35**

**Stratégie.** On développe chaque $\frac{a_{i}}{z - \lambda_{i}}$ en série entière géométrique (licite car $\vert\lambda_{i}\vert > 1 \geqslant$ le rayon

utile), puis on identifie les coefficients avec ceux de $G_{Xn}$ : deux séries entières égales sur un voisinage
de $0$ ont mêmes coefficients.

**Rédaction.** Pour $i \in \{1,...,n\}$ et $\vert z\vert < \vert\lambda_{i}\vert$ :

$\frac{a_{i}}{z - \lambda_{i}} = \frac{a_{i}}{\bigl( \bigr)} = -\frac{a_{i}}{\lambda_{i}} \sum_{k=0}^{+\infty}\bigl(\frac{z}{\lambda_{i}}\bigr)^{k} = -\sum_{k=0 i}^{+\infty}\frac{a_{i}}{\lambda^{k+1}} z^{k},$

$-\lambda_{i} 1 - \frac{z}{\lambda_{i}}$

stoéruiteesgécoems éetxrpiqaunesioanbssoslounmtevnatlicdoensveetrgl'eonntep.ePutossoonmsm $\rho$ e $=$ r l $m$ es $inn\bigl($ d $1$ é$/$ v $t$ e$,$ lo $m$ p $i$ p $ne^{1}m^{\leqslant i}e^{\leqslant}n^{n}$ t $\vert$ s $\lambda(^{i}$ s $\vert\bigr)$ om $>$ m $0$ e. fiPnoiue)r : $\vert z\vert < \rho$,

$G_{Xn}(z) = a + \sum_{i=1}^{n} \frac{a_{i}}{z - \lambda_{i}} = \Bigl(a - \sum_{i=1}^{n} \frac{a_{i}}{\lambda_{i}}\Bigr) + \sum_{k=1}^{+\infty}\Bigl(-\sum_{i=1 i}^{n}\frac{a_{i}}{\lambda^{k+1}}\Bigr)z^{k}.$

Pe(unantriiècariietlésleddueursr,daé $G$ yv $o^{X}$ en $l^{n}$ o $($ sp $z$ tpr$)$ iec $=$ mteem $\sum_{k\geqslant1}$ ntenetnp $P$ soé $($ sr $X$ iite $i^{n}$ fenq $=$ tuiiè $k$ rc$)$ eo $z$) $ï^{k}$.nEcpinodueinrdte $\vert z$ ns $\vert$ utir $<$ fiaun $1$ nt$/$ v $t$ l,oesidsicononaecgffieacudiesesnit $0$ spoodnuetr $z$ le $\vert_{k}z$ s $\vert$ pmo $<$ uêmr $\rho$. $k$ es $\geqslant$ Dcoe $1$ ueffix: csiéernietss

$\forall k \in \mathbb{N}^{\ast}, P(X_{n} = k) = -\sum^{n} \frac{a_{i}}{\lambda^{k+1}}.$

$\frac{i=1 i}{n}$

(L'identification du terme constant donne de plus $a = \sum_{i=1} a_{i}/\lambda_{i}$, puisque $P(X_{n} = 0) = 0$.) $\square$

**Commentaire du correcteur.** Le théorème invoqué est l'unicité du développement en série
entière, qui figure au programme ; il faut le nommer plutôt que d'« identifier » sans justification.
$1$ gAé,totcmehnaéttqirouinqeuàteelrd'meexelpaotqesanundetstg:iéooncm'e2és5tt.ri $\lambda q^{k i}u^{+}e^{1}$ meetntnovners $\lambda^{k i}0$, :à ocnaurseetrdouuv$-$ e, $1/$ s $\lambda o^{i}$ usmuisneenaufatcrteeuforr.mCe,oml'émqeui $\vert$ v $\lambda a^{i}$ l $\vert$ en $>$ t
## D — Obtenir une succession de pile à la suite de lancers d'une pièce

**Question 36**

**Stratégie.** Même lecture qu'en Q29, en remarquant qu'avec exactement $n$ lancers, « au moins $n$
piles consécutifs » équivaut à « les $n$ lancers donnent pile ».

**Rédaction.** Si $k < n$, il est impossible d'observer $n$ piles consécutifs en $k$ lancers : $A_{n,k} = \varnothing$ et
$P(A_{n,k}) = 0$. Si $k = n$, l'événement $A_{n,n}$ est réalisé si et seulement si les $n$ lancers donnent tous
pile, d'où par indépendance $P(A ) = p^{n}$. Ainsi
$\frac{n,n}{\forall k \in \{1,...,n - 1\}, P(A ) = 0, P(A ) = p^{n}.}$

$n,k n,n$
$\square$

**Commentaire du correcteur.** Numériquement identique à la question 29, mais conceptuellement
différent : $A_{n,k}$ n'est pas $(X_{n} = k)$ mais $(X_{n} \leqslant k)$. Les deux suites ne coïncident que sur $\{1,...,n\}$ ;
confondre les deux fait perdre toute la partie D. On a d'ailleurs $A_{n,k} = (X_{n} \leqslant k)$, donc $A_{n,k} \subset A_{n,k+1}$
— propriété qui servira en Q41 et Q43.

**Question 37**

**Stratégie.** Même système complet d'événements qu'en Q30, à ceci près que l'événement $E_{0}$ (les $n$
premiers lancers donnent pile) réalise **à coup sûr** $A_{n,k}$ au lieu de l'exclure.

**Rédaction.** Reprenons le système complet d'événements de la question 30 : $E_{i} = P_{1}\cap\cdot\cdot\cdot\cap P_{i-1}\cap F_{i}$
pour $i \in \{1,...,n\}$, de probabilité $p^{i-1}q$, et $E_{0} = P_{1} \cap \cdot\cdot\cdot \cap P_{n}$, de probabilité $p^{n}$.

Soit $k > n$. Sachant $E_{0}$, les $n$ premiers lancers donnent pile : $A_{n,k}$ est réalisé, donc $P_{E0}(A_{n,k}) = 1$.
Sachant $E_{i}$ ( $1 \leqslant i \leqslant n$), aucune série de $n$ piles consécutifs ne peut utiliser un lancer de rang $\leqslant i$
(au plus $i-1 \leqslant n-1$ piles consécutifs, puis un face au rang $i$). Donc $A_{n,k}$ est réalisé si et seulement si
une série d'au moins $n$ piles consécutifs apparaît parmi les lancers $i+1,...,k$, c'est-à-dire au cours de
$k - i$ lancers indépendants de même loi, indépendants des $i$ premiers. Donc $P_{E_{i}}(A_{n,k}) = P(A_{n,k-i})$,
avec $k - i \geqslant k - n \geqslant 1$.

La formule des probabilités totales donne alors

$\forall k > n, P(A_{n,k}) = p^{n} + \sum_{i=1}^{n}qp^{i-1}P(A_{n,k-i}).$

$\square$

**Commentaire du correcteur.** La seule différence avec Q30 est le terme constant $p^{n}$, qui provient
de $P_{E0}(A_{n,k}) = 1$ : c'est ce terme qui rend la récurrence **affine** et non plus linéaire, d'où le passage
à $u_{k} = 1 - P(A_{n,k})$ aux questions 39 et 40. L'argument « le face du rang $i$ coupe toute série » doit
être écrit explicitement, sinon le conditionnement n'est pas justifié.

**Question 38**

**Stratégie.** Traduction directe des questions 36 et 37 : on remplit une liste `proba` de gauche à
droite, en distinguant les rangs $< n$, le rang $n$, et les rangs $> n$ où l'on applique la récurrence.
L'élément d'indice $j$ de la liste correspond à $l = j + 1$.

**Rédaction.**

`def probas_series(p, k, n):`
```
"""Renvoie la liste [P(A_{n,1}), P(A_{n,2}), ..., P(A_{n,k})].
```
```
p : probabilite d'obtenir pile (0 < p < 1)
k : nombre de lancers maximal
n : longueur de la serie de piles cherchee
"""
q = 1 - p
proba = [] # proba[j] contiendra P(A_{n, j+1})
for l in range(1, k + 1):
if l < n:
proba.append(0.0) # question 36
elif l == n:
proba.append(p ** n) # question 36
else: # question 37
s = p ** n
for i in range(1, n + 1):
s += q * p ** (i - 1) * proba[l - i - 1]
proba.append(s)
return proba
```
Justification. Pour $l < n$ et $l = n$ on recopie la question 36. Pour $l > n$, la question 37 donne
$P(A_{n,l}) = p^{n} + \sum_{i=1}^{n} qp^{i-1}P(A_{n,l-i})$, et $P(A_{n,l-i})$ est stocké dans `proba[l-i-1]`, indice compris
entre $l-n-1 \geqslant 0$ et $l-2$ : ces valeurs ont déjà été calculées. La fonction effectue $O(nk)$ opérations.

Exécution. `probas_series(0.5, 100, 5)[99]` renvoie $0,8101...$ : sur $100$ lancers d'une pièce
équilibrée, la probabilité d'observer au moins cinq piles consécutifs vaut environ $0,810$. Une
simulation de $2 \cdot 10^{5}$ tirages donne $0,8098$, ce qui confirme le résultat. $\square$

**Commentaire du correcteur.** Les deux fautes classiques sont le décalage d'indice (la liste
commence à l'indice $0$ alors que $l$ commence à $1$) et l'oubli du terme constant $p^{n}$ dans le cas $l > n$.
Il faut aussi traiter les rangs $l < n$ et $l = n$ séparément : sans eux, la boucle n'a pas de valeurs
initiales. Enfin, la fonction doit renvoyer la liste — l'énoncé demande une sortie, pas un affichage.

**Question 39**

**Stratégie.** On injecte $v_{k} = v$ constante dans la relation et on résout l'équation en $v$, en utilisant
la somme géométrique $q \sum_{i=1}^{n} p^{i-1} = 1 - p^{n}$.

**Rédaction.** Cherchons $v \in \mathbb{R}$ tel que la suite constante $v_{k} = v$ vérifie, pour $k > n$,

$n$
$v = p^{n} + q v + qpv + \cdot\cdot\cdot + qp^{n-1}v = p^{n} + v q \sum_{i=1}^{i-1}p .$

Or $q \sum_{i=1}^{n} p^{i-1} = q \cdot \frac{1 - p^{n}}{1 - p} = 1 - p^{n}$. L'équation devient

$v = p^{n} + v\bigl(1 - p^{n}\bigr) \Leftarrow\Rightarrow v p^{n} = p^{n} \Leftarrow\Rightarrow v = 1$

(car $p^{n} /= 0$). Réciproquement, la suite constante égale à $1$ convient. D'où

$\forall k \in \mathbb{N}^{\ast}, v_{k} = 1.$

$\square$

**Commentaire du correcteur.** La somme géométrique $q \sum_{i=1}^{n} p^{i-1} = 1-p^{n}$ est le calcul récurrent
du sujet (déjà vu en Q18 et Q31) ; il faut l'avoir automatisé. La réponse $v = 1$ n'est pas une
ccuoonïnencctluiedlrleeenpscuaerit:ela.erlléecitprraodquuiet (l«e lfaaistuqitueeco $P$ n $($ s $A$ t $a^{n}n^{,k}$ t$)$ e $\rightarrow1$ co $1$ n,vcieenqtu»e),lalaqquueessttiioonn 4d3emdaénmdoannttredrea.déPteernmseinreàr

**Question 40**

**Stratégie.** On pose $u_{k} = 1-P(A_{n,k})$ et on vérifie que cette suite satisfait la relation $(\star)$ ; l'unicité
admise par l'énoncé permet alors d'identifier les conditions initiales $b_{i}$, données par la question 36.

**Rédaction.** Posons $u_{k} = 1 - P(A_{n,k})$ pour $k \in \mathbb{N}^{\ast}$ et montrons que $(u_{k})$ vérifie $(\star)$.
Relation de récurrence. Soit $k > n$. En utilisant $q \sum_{i=1}^{n} p^{i-1} = 1 - p^{n}$ (question 39) puis la
question 37 :

$\sum_{i=1}^{n}qp^{i-1}u_{k-i} = \sum_{i=1}^{n}qp^{i-1}\bigl(1 - P(A_{n,k-i})\bigr) = \bigl(1 - p^{n}\bigr) - \sum_{i=1}^{n}qp^{i-1}P(A_{n,k-i})$

$= \bigl(1 - p^{n}\bigr) - \bigl(P(A_{n,k}) - p^{n}\bigr),$

soit
$\sum_{i=1}^{n}qp^{i-1}u_{k-i} = 1 - P(A_{n,k}) = u_{k}.$

La suite $(u_{k})$ vérifie donc la relation de récurrence de $(\star)$.
Conditions initiales. D'après la question 36, pour $i \in \{1,...,n\}$ : $u_{i} = 1 - P(A_{n,i})$ vaut $1$ si
$i < n$ et $1 - p^{n}$ si $i = n$.

Par l'unicité admise dans l'énoncé, la suite $(u_{k})$ associée à ce $n$-uplet est la suite vérifiant $(\star)$, et
$P(A_{n,k}) = 1 - u_{k}$ pour tout $k \in \mathbb{N}^{\ast}$. Donc

$(b_{1},...,b_{n}) = (1,1,...,1, 1 - p^{n}).$
$\{_{n-1}\}_{t}\{_{erme}\}_{s}$

$\square$

**Commentaire du correcteur.** La substitution $u_{k} = 1 - P(A_{n,k})$ n'est pas un tour de passepasse : elle élimine le terme affine $p^{n}$, exactement comme on retranche une solution particulière
à une équation différentielle linéaire avec second membre — et la solution particulière est la suite
lcaondsetrannitèeredceolnadqituioesntiionniti3a9l.e C $b$'e $=$ st $1$ le$-$ fil $p_{n}$ lo,gqiquui ediQffè3r9e $\rightarrow$ desQa4u0trqeus'.il faut rendre visible. Ne pas oublier
$n$

**Question 41**

**Stratégie.** Tout se lit sur $u_{k} = 1 - P(A_{n,k})$ et sur l'inclusion $A_{n,k} \subset A_{n,k+1}$, sans calcul. Pour la
stricte positivité, on exhibe un événement de probabilité non nulle inclus dans le complémentaire de
$A_{n,k}$.

**Rédaction.** Décroissance. Une série d'au moins $n$ piles consécutifs apparue au cours des $k$ premiers
lancers l'est a fortiori au cours des $k + 1$ premiers : $A_{n,k} \subset A_{n,k+1}$. Par croissance de la probabilité,
$P(A_{n,k}) \leqslant P(A_{n,k+1})$, donc

$u_{k+1} = 1 - P(A_{n,k+1}) \leqslant 1 - P(A_{n,k}) = u_{k} :$

la suite $(u_{k})_{k\in\mathbb{N}}\ast$ est décroissante.
$u_{k} > 0$. L'événement $A_{n,k}$ contient l'événement « les $k$ lancers donnent tous face », de probabilité
$q^{k} > 0$ (car $q > 0$). Donc
$u_{k} = 1 - P(A_{n,k}) = P\bigl(A_{n,k}\bigr) \geqslant q^{k} > 0.$

$u_{k} < 1$ pour $k \geqslant n$. Si $k \geqslant n$, la chaîne d'inclusions $A_{n,n} \subset A_{n,n+1} \subset \cdot\cdot\cdot \subset A_{n,k}$ donne
$A_{n,n} \subset A_{n,k}$, donc $P(A_{n,k}) \geqslant P(A_{n,n}) = p^{n} > 0$ (question 36), et

$u_{k} = 1 - P(A_{n,k}) \leqslant 1 - p^{n} < 1.$

Conclusion :

$\forall k \geqslant n, 0 < u_{k} \leqslant 1 - p^{n} < 1,$ et $(u_{k})_{k\in\mathbb{N}}\ast$ est décroissante.

$\square$

**Commentaire du correcte** Aucune récurrence n'est nécessaire : tout vient de l'interprétation
$\frac{ur.}{A_{n,k}}$
probabiliste de $u_{k}$ comme $P( )$. Chercher à démontrer $0 < u_{k} < 1$ par récurrence à partir de $(\star)$
est possible mais nettement plus long et expose à des erreurs. Le point subtil est la stricte positivité
e suffit pas de dire « une probabilité est positive », il faut exhiber un événement réalisable dans
$\frac{: il n}{A_{n,k}}$
, ici « que des faces ».

**Question 42**

**Stratégie.** On choisit $\alpha$ dans $[M,1[$ assez proche de $1$ pour que $f(\alpha) \geqslant 0$ — possible par continuité
de $f$ et $f(1) = p^{n} > 0$ (question 31), à condition de vérifier $M < 1$. L'inégalité $f(\alpha) \geqslant 0$ s'écrit
$q \sum_{i=1}^{n} p^{i-1}\alpha^{n-i} \leqslant \alpha^{n}$ : c'est exactement ce qui fait fonctionner l'hérédité, comme en Q32. Les $n$
rangs $n + 1,...,2n$ sont initialisés par la définition même de $M$.

**Rédaction.** Étape 1 : $M < 1$. Pour $i \in \{n,...,2n - 1\}$, montrons $u_{i+1} < u_{i}$, c'est-à-dire
$P(A_{n,i}) < P(A_{n,i+1})$. Considérons l'événement

$B_{i} = \{$ les lancers $1,...,i + 1 - n$ donnent face et les lancers $i + 2 - n,...,i + 1$ donnent pile $\},$

bien défini car $i \geqslant n$ donne $i + 1 - n \geqslant 1$. Sur $B_{i}$, les $i$ premiers lancers sont $F \cdot\cdot\cdot F P \cdot\cdot\cdot P$ : il n'y
$\{_{i+}\}_{1}\{_{-n}\}\{ n\}_{-}\{_{1} \}$
a pas $n$ piles consécutifs, donc $B_{i} \subset A_{n,i}$ ; en revanche les $n$ derniers des $i + 1$ premiers lancers sont
tous piles, donc $B_{i} \subset A_{n,i+1}$. Ainsi $B_{i} \subset A_{n,i+1} \backslash A_{n,i}$, et

$P(A_{n,i+1}) - P(A_{n,i}) \geqslant P(B_{i}) = q^{i+1-n}p^{n} > 0.$

Donc $u_{i+1} < u_{i}$, et comme $u_{i} > 0$ (question 41), $\frac{u_{i+1}}{u_{i}} < 1$. Le maximum $M$ portant sur un ensemble

fini d'indices, $M < 1$ ; par ailleurs $M > 0$ car les $u_{i}$ sont $> 0$.
Étape 2 : choix de $\alpha$. $f$ est continue en $1$ et $f(1) = p^{n} > 0$ (question 31) : il existe $\delta \in]0,1[$ tel
que $f > 0$ sur $[1 - \delta,1]$. Posons $\alpha = max\bigl(M, 1 - \delta\bigr).$

Alors $\alpha \in [M,1[$ (car $M < 1$ et $1 - \delta < 1$) et $\alpha \in [1 - \delta,1[$, donc

$n$
$f(\alpha) \geqslant 0,$ c'est-à-dire $q \sum_{i=1}^{i-1}p \alpha^{n-i} \leqslant \alpha^{n}.$ ( $\ast\ast$)

Étape 3 : récurrence d'ordre $n$ à partir du rang $n + 1$. Montrons $\mathcal{P}_{k}$ : « $u_{k} \leqslant \alpha^{k-n}$ » pour tout
$k \geqslant n + 1$.
Initialisation ( $k = n + 1,...,2n$). Par définition de $M$, pour $i \in \{n,...,2n - 1\}$ on a $u_{i+1} \leqslant$
$Mu_{i} \leqslant \alpha u_{i}$. Donc, pour $j \in \{1,...,n\}$, une récurrence immédiate donne $u_{n+j} \leqslant \alpha^{j}u_{n}$. Or
$u_{n} = 1 - p^{n} < 1$ (question 41), d'où

$u_{n+j} \leqslant \alpha^{j}u_{n} < \alpha^{j} = \alpha^{(n+j)-n},$

ce qui établit $\mathcal{P}_{n+1},...,\mathcal{P}_{2n}$.
Hérédité. Soit $k \geqslant 2n+1$ et supposons $\mathcal{P}_{j}$ vraie pour tout $j \in \{n+1,...,k -1\}$. Comme $k > n$,
la relation $(\star)$ s'applique. Pour $i \in \{1,...,n\}$, on a $k - i \geqslant k - n \geqslant n + 1$ et $k - i \leqslant k - 1$ : les
hypothèses $\mathcal{P}_{k-i}$ sont disponibles. Donc

$n (\ast\ast)$
$u_{k} = \sum_{i=1}^{n}qp^{i-1}u_{k-i} \leqslant \sum_{i=1}^{n}qp^{i-1}\alpha^{k-i-n} = \alpha^{k-2n} \cdot q \sum_{i=1}^{i-1}p \alpha^{n-i} \leqslant \alpha^{k-2n} \cdot \alpha^{n} = \alpha^{k-n},$

la mise en facteur de $\alpha^{k-2n} > 0$ préservant les inégalités. D'où $\mathcal{P}_{k}$.

Par récurrence d'ordre $n$,

$\exists\alpha \in [M,1[$ tel que $\forall k \geqslant n + 1, u_{k} \leqslant \alpha^{k-n}.$

$\square$

**Commentaire du correcteur.** C'est la question la plus technique du sujet, et elle se joue sur
trois points. (i) Il faut montrer $M < 1$, faute de quoi l'intervalle $[M,1[$ pourrait être vide ; l'énoncé
ne le donne pas. (ii) L'initialisation porte sur $n$ rangs consécutifs — c'est le sens de « récurrence
d'ordre $n$ à partir du rang $n + 1$ » — et c'est exactement pour cela que $M$ est défini comme un
maximum sur $i \in \{n,...,2n - 1\}$. (iii) L'hérédité est la même mise en facteur qu'en Q32 ; c'est
l'inégalité $f(\alpha) \geqslant 0$ qui la conclut, d'où l'indication « en utilisant la fonction $f$ ». Noter que $\alpha$ n'est
pas unique : toute valeur de $[M,1[$ assez proche de $1$ convient.

**Question 43**

**Stratégie.** La suite $(A_{n,k})_{k}$ est croissante pour l'inclusion : la continuité croissante donne
$P(\bigcup_{k} A_{n,k}) = lim_{k} P(A_{n,k}) = 1 - lim_{k} u_{k}$, et la question 42 montre $u_{k} \rightarrow 0$.

**Rédaction.** Calcul de la probabilité. D'après la question 41, $A_{n,k} \subset A_{n,k+1}$ : la suite d'événements
$(A_{n,k})_{k\geqslant1}$ est croissante pour l'inclusion. Par continuité croissante,

$P \Bigl(\bigcup_{k=1}^{+\infty}A_{n,k}\Bigr) =_{k\rightarrow}lim_{+\infty}P(A_{n,k}) = 1 -_{k\rightarrow}lim_{+\infty}u_{k}.$

tOhré,odrè'amperèds'elancqaudersetmioennt42d,o $0$ nn $<$ e $uu_{k} \rightarrow\leqslant \alpha0.^{k-}D^{n}$ onpcour $k \geqslant n + 1$, avec $0 \leqslant \alpha < 1$ ; comme $\alpha^{k-n} \rightarrow 0$, le

$k$

$P \Bigl(\bigcup_{k=1}^{+\infty}A_{n,k}\Bigr) = 1.$

Interprétation. Fixons $n = 10000$. L'événement « au cours de la suite infinie des lancers, on
o:pbreetnmienieefftresàt,luaunnncmeerotsem.lleDen'tsaépurirneèe,sssciéereileqluedi'aappurpéamcrèaodîietn,,ssc $1$ ee $0$ tt $0$ eé $0$ rv $0$ ménipneimeleseàncutonnessrétacndugetiffipsnro»ib $k$ eas,btdileoitxnéacc $1$ tees:mt ieilnncetlsut $\bigcup_{k\geqslant1}$ sperdesa $A$ qn $u^{1}s^{0}$ e $l^{0}$ e $s^{0}$ s $û^{0,}$ r $k^{k}$.

Ainsi, quelle que soit la valeur de $p \in]0,1[$ (même très petite), on obtiendra presque sûrement, à un
moment, une série d'au moins $10000$ piles consécutifs. $\square$

**Commentaire du correcteur.** Le théorème à nommer est la continuité croissante d'une
probabilité, et il faut vérifier la croissance de la suite d'événements. Le raisonnement ne s'appuie
que sur $\alpha < 1$, indépendamment de la valeur de $n$ : c'est ce qui rend l'énoncé « série de $10000$ piles
» possible. Attention à la formulation : un événement de probabilité $1$ est dit presque sûr, non «
certain » — il ne s'agit pas de $\Omega$.

**Question 44**

**Stratégie.** Application numérique directe de la question 42, avec $n = 5$, $k = 100$ et les valeurs de
$\alpha$ et $\alpha^{95}$ admises par l'énoncé.

**Rédaction.** Ici $n = 5$, $p = 1/2$ et l'on s'intéresse à $k = 100$ lancers. Comme $100 \geqslant n + 1 = 6$, la
question 42 s'applique avec la valeur $\alpha = 0,9827$ admise par l'énoncé :

$u_{100} \leqslant \alpha^{100-5} = 0,9827^{95} \leqslant 0,193.$

Or $P(A_{5,100}) = 1 - u_{100}$ (question 40), donc

$P(A_{5,100}) = 1 - u_{100} \geqslant 1 - 0,193 = 0,807 \geqslant 0,8.$

En $100$ lancers d'une pièce équilibrée, $P(A_{5,100}) \geqslant 0,807 > 0,8.$

Contrôle. La fonction de la question 38 donne $P(A_{5,100}) = 0,8101...$ : la minoration $0,807$ est
donc correcte et très serrée (écart relatif inférieur à $0,4\%$). $\square$

**Commentaire du correcteur.** Question courte, mais qui exige trois vérifications : que $k = 100$
est bien $\geqslant n + 1$ (sinon la majoration de Q42 ne s'applique pas), que l'exposant est $k - n = 95$ et
non $100$, et que l'on passe correctement de $u_{100}$ à $P(A_{5,100})$ par $P = 1 - u$. L'énoncé fournit $\alpha$ et
$\alpha^{95}$ : on les utilise tels quels, sans chercher à les redémontrer.

$1$

$0.8$

éti
li $0.6$
b
a
b
or $0.4$
p $P(A_{5,k})$ (question 38)
$0.2$ minorant $1 - \alpha^{k-5}$, $\alpha = 0,9827$
seuil $0,8$
$0$
$0 10 20 30 40 50 60 70 80 90 100$
$k$ (nombre de lancers)

Figure 5: Partie D pour $n = 5$ et $p = 1/2$ : probabilité d'observer au moins cinq piles consécutifs
au cours des $k$ premiers lancers, et minorant $1-\alpha^{k-n}$ fourni par la question 42. Le minorant croise
le seuil $0,8$ juste avant $k = 100$, ce qui est exactement l'argument de la question 44.

**Question 45**

**S** arau **t** c **r** il **a** nie **t** eu **é** s **g** sd **i** ie **e** m**.** $\bigl($ p $P$ leO $($ s $X$ n $d_{3}$ er $=$ empro $k$ od$)$ d $\bigr)$ uul:eitv $<$ leac $1$ t,dodérimisaaagtroiconhnae,lismdaeatitloranic,pelaecrcottimuerpeBa,gdn'muonanei,scpeoonmlypdnoiômsmaenentsceia.ornac $n$ téreitstsiuqruela(qsuuiiteest $(uf^{k}$)$)$,

**Rédaction.** Voici la démarche, en six étapes.
**Étape 1 — se ramener à une récurrence linéaire.** On travaille sur $u_{k} = 1 - P(A_{n,k})$, qui
vérifie la récurrence linéaire (sans second membre) $u_{k} = \sum_{i=1}^{n} qp^{i-1}u_{k-i}$ pour $k > n$, d'après la
question 40. C'est le gain décisif : le term $e_{t}\bigl($ affine $p^{n}$ de la question 37 $\bigr)$ a disparu.
**Étape 2 — vectoriser.** Poser $V_{k} = u_{k+n-1}, u_{k+n-2}, ..., u_{k} \in \mathcal{M}_{n,1}(\mathbb{R})$. La récurrence
s'écrit $V_{k+1} = NV_{k}$, où $N \in \mathcal{M}_{n}(\mathbb{R})$ est la matrice compagnon

$\left(1q q0p q0p^{2} \cdot\cdot\cdot\cdot\cdot\cdot qp0^{n-1}\right)$

$N = \left(\left(0$.. $1$ . $0$. $\cdot$. $\cdot$. $\cdot 0$.. $\right)\right),$ d'où $V_{k} = N^{k-1}V_{1}.$

. . . .
$0 \cdot\cdot\cdot 0 1 0$

**Étape 3 — calculer le polynôme caractéristique.** Le développement du déterminant
$det(XI_{n} - N)$ (comme en question 17) donne

$n$
$\chi_{N}(X) = X^{n} - q \sum_{i=1}^{i-1}p X^{n-i} = f(X),$

c'est-à-dire exactement la fonction $f$ de l'introduction. On note $\mu_{1},...,\mu_{n}$ ses racines complexes
(avec multiplicité).
$\vert\mu\vert_{n}É_{-}t_{i}$ **a** $\leqslant$ **pe** $\vert\mu\vert4_{n-}—_{1}$ po **m** u **o** r **n** $i$ **t** $\geqslant$ **re** $1$ **r**, d **q** o **u** n **e** c $\vert\mu_{i}\vert < 1$**.** Soit $\mu$ une racine de $f$ et supposons $\vert\mu\vert \geqslant 1$. Alors

$n n n$
$\vert\mu\vert^{n} = \vert q \sum_{i=1}^{i-1}p \mu^{n-i}\vert \leqslant q \sum_{i=1}^{i-1}p \vert\mu\vert^{n-i} \leqslant \vert\mu\vert^{n-1} q \sum_{i=1}^{i-1}p = \vert\mu\vert^{n-1}\bigl(1 - p^{n}\bigr) < \vert\mu\vert^{n-1},$

dd'iomùen $\vert\mu$ si $\vert$ on $<n1$, d:e cl'oéntutrdaedidcetsioqnu.esDtioonncs 1t8ouettes24l.e)s racines vérifient $\vert\mu_{i}\vert < 1$. (C'est le pendant, en

**Étape 5 — montrer que les racines sont simples, et diagonaliser.** On vérifie d'abord,
c:raocmeilnlmeeevmeaunuldtqirupaelietstdi $0$ oen( $f$ e1x9sc,elurla'iicdtaerrnat $\Psi$ citié $($ n $0$ e $()X$ m $=$ u$-$ lt $qp$ i $p$ p$)_{n}$ l $f$ e $(/=X$ de$)0\Psi=$),o $X$ du $o^{n}$ n $n^{+}$ c$/^{1}($ a$-n$ nn $X+u^{n}$ l $1$ e $+)$ r.ai $q$ t $pO^{n}\Psi r^{\prime}$; $(\Psi X$ n $\bigl($ o$)n$ to$/=$ n $(n$ s $X\Psi+^{n-}$ c $1$ e$)^{1}\bigr)\bigl($ p $($ o $n=$ ly $+$ n $0$ ô $1$ mé$)X$ qeu.i$-$ vUa $n$ nu $\bigr)$ et

à $qp^{n} = \frac{n^{n}}{(n + 1)^{n+1}}$, valeur maximale de $p \mapsto (1 - p)p^{n}$ sur $]0,1[$, atteinte uniquement en $p =$

$n$ ce$/($ q $n$ u' $+$ in $1$ te$)$ rd;itla $\Psi r_{\prime}a_{\prime}($ c $X$ in$)$ e $=$ mu $n$ lt $X$ i $p_{n}$ l $e_{-2}$ s $\bigl($ e $($ r $n$ ai $+$ t a $1$ l$)$ o $X$ rs $-$ ég $($ a $n$ le$-$ à $1p)$, $\bigr)$,ento $p$ nsneuralitenra $n$ c$/$ in $(n$ e $+$ de $1\Psi)$. dD'oorndcre $f$ aau $n$ mroaincisne $3$ s,

simples : $N$ possède $n$ valeurs propres distinctes et est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$, $N = QDQ^{-1}$
avec $D = diag(\mu_{1},...,\mu_{n})$.
**Étape 6 — conclure.** On écrit $V_{k} = QD^{k-1}Q^{-1}V_{1}$ et l'on lit la dernière composante, qui vaut
$u_{k}$ : comme en question 21, il existe $(\gamma_{1},...,\gamma_{n}) \in \mathbb{C}^{n}$ tel que $u_{k} = \sum_{i=1}^{n} \gamma_{i}\mu_{i}^{k-1}$ pour tout $k \geqslant 1$.
Enfin $\mu_{i} /= 0$ (car $f(0) = -qp^{n-1} /= 0$), donc en posant $c_{i} = \gamma_{i}/\mu_{i}$ on obtient

$\forall k \in \mathbb{N}^{\ast}, P(A_{n,k}) = 1 - u_{k} = 1 - \sum_{i=1}^{n}c_{i} \mu_{i}^{k}, \vert\mu_{i}\vert < 1.$

$\square$

**Commentaire du correcteur.** L'énoncé demande « une démarche expliquée en quelques étapes
et sans faire les calculs » : la note se joue sur la structure, pas sur la virtuosité. Trois points ne
doivent pas manquer, car ce sont eux qui font que la conclusion est vraie : le passage préalable à $(u_{k})$
(sans quoi la récurrence n'est pas linéaire et la matrice compagnon ne s'applique pas), la simplicité
des racines (sans quoi $N$ pourrait ne pas être diagonalisable et des termes en $k^{j}\mu_{i}^{k}$ apparaîtraient),
cle'otéetlaffiapcmeiea4njto:sr.ca'tUeisontncda $\vert$ é $\mu$ nj $à^{i}$ d $\vert$ il $<$ d'eas $1$ ts,epnqrteuiseisleédspteellueatsqseueuelcsoetinnotdner.notietrodù'al'nonnonucteilrisleesvérataimpeesnt1,la2,n3a,tu5reetp6roebtadb'eilsiqstueisdseers
## Bilan

Le sujet est remarquablement homogène : une seule idée probabiliste — conditionner par le rang du
premier « face » — déclinée quatre fois, puis trois techniques d'analyse et d'algèbre pour exploiter
la récurrence obtenue.

• **Suites récurrentes linéaires et séries entières** (Q7–Q13, Q29–Q35) : le rayon de convergence
de la fonction génératrice, strictement supérieur à $1$, est ce qui donne d'un coup l'existence des
moments et leur calcul par $G^{\prime}(1)$ et $G^{\prime\prime}(1)$.

• **Réduction** (Q16–Q28, Q45) : la matrice compagnon transforme une récurrence d'ordre $n$ en une
itération matricielle ; son polynôme caractéristique est exactement la fonction $f$ de l'introduction,
et toute l'information asymptotique tient dans la position des racines par rapport au disque unité.
• **Probabilités** (Q1–Q6, Q10, Q14–Q15, Q36–Q37, Q41, Q43) : systèmes complets d'événements,
formule des probabilités totales, continuité croissante et décroissante. La valeur $+\infty$ des variables
$X_{n}$ impose de démontrer $P(X_{n} = +\infty) = 0$ plutôt que de le supposer.

Trois résultats méritent d'être retenus au-delà du sujet :
$E(X_{n}) = \frac{1 - p^{n}}{q p^{n}}, G_{Xn}(z) = \frac{p^{n}z^{n}(1 - pz)}{qp^{n}z^{n+1} - z + 1}, P(X_{3} = k)_{k\rightarrow}\sim_{+\infty} m\lambda_{1}^{k} (m > 0).$

Pour $p = 1/2$ et $n = 5$, la première donne $E(X_{5}) = 62$ lancers en moyenne pour voir cinq piles
d'affilée, alors qu'il suffit de $100$ lancers pour que la probabilité d'en voir dépasse $0,81$ : l'écart entre
ces deux nombres est toute la différence entre une espérance et une probabilité de dépassement, et
c'est le message final du problème.
