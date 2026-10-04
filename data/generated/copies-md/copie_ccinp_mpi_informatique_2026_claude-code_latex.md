# Copie — Informatique

CCINP, session 2026 — filière MPI, épreuve spécifique (mutualisée avec e3a-Polytech)
Voyageur de commerce et suite de Prouhet-Thue-Morse — durée 4 heures

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié (parution attendue à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et du programme officiel d'informatique de la filière MPI (arrêté 2021) : c'est une copie IA, pas un corrigé du jury. Aucune statistique,
aucune citation, aucun barème n'est attribué à un rapport; les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques des questions et les points de programme qu'elles mobilisent.

**Thème et fil directeur.** Le sujet est composé de deux parties strictement indépendantes. La partie
I conduit une preuve complète de NP-complétude du problème du voyageur de commerce (TSP)
par une chaîne de deux réductions **Couverture-Sommet** $\leq_{p}$ **Cycle-Hamiltonien** $\leq_{p}$ **TSP**, puis
change de registre : le problème d'optimisation associé, sous inégalité triangulaire, admet une $2$approximation par arbre couvrant minimal, que l'on programme en C. La partie II étudie la suite
de Prouhet-Thue-Morse : quatre définitions équivalentes (compte de bits, doublement par négation,
récurrence sur les indices pairs et impairs, morphisme), puis la propriété combinatoire qui fait la
célébrité de cette suite — le mot infini de Thue-Morse ne contient aucun cube. La programmation
est en OCaml.
Le fil commun des deux parties est le même geste de démonstration : on ne travaille jamais
directement sur l'objet visé. On ne montre pas que TSP est difficile, on y transporte un problème
déjà connu difficile; on ne montre pas que $T$ est sans cube, on montre que $T$ est sans entrelacement,
propriété plus forte mais stable par le morphisme $\mu$, donc transmissible par récurrence.

**Note de lecture.** Il n'y a pas de barème publié pour cette session : les indications d'ordre ci-dessous
portent sur la structure logique de l'énoncé, pas sur la rentabilité des questions. Trois remarques de
méthode :
— Les deux parties sont indépendantes et de longueurs comparables (22 et 19 questions). La partie
II est autonome à partir de la Q23 et ne suppose rien de la partie I.
— À l'intérieur de la partie I, les questions Q13 à Q17 forment un bloc de preuve enchaîné : $c(T) \leq$
$c(H^{\ast})$, puis $c(L) = 2c(T)$, puis raccourcis, puis conclusion. Chacune s'appuie explicitement sur
la précédente; il faut les traiter dans l'ordre.
— Dans la partie II, l'équivalence des quatre définitions (Q26, Q27, Q28) e le socle : toutes les
preuves de la section II.2 utilisent la définition 3 ( $t_{2n} = t_{n}$, $t_{2n+1} = \frac{st}{t_{n}}$) ou la définition 4

(morphisme). Les établir proprement, c'est s'autoriser à choisir la plus commode ensuite.

**Conventions de code.** Les blocs de code sont numérotés à gauche pour permettre d'y renvoyer
dans les analyses; les numéros ne font pas partie du code. Le code C a été compilé et exécuté ( `gcc`
`-Wall -Wextra`); conformément à l'annexe A du programme MPI, il n'utilise pas les opérateurs
d'incrémentation et déclare ses constantes par `const`. Le code OCaml n'utilise que des constructions
de l'annexe B.

## Partie I — Problème du voyageur de commerce

**Question 1**

**Stratégie.** Le programme définit **NP** comme la classe des problèmes de décision que l'on peut
vérifier en temps polynomial à l'aide d'un certificat. Il faut donc exhiber un certificat de taille
polynomiale et un algorithme de vérification polynomial; il n'y a rien à dire sur la résolution du
problème.
moi **R** ns **é** c **d** e **a** ll **c** e **ti** d **o** e **n** l**.** aSmoaittruicneediensstcaonûctes, $($ s $G$ o$,$ it $k)\Omega($ d $ne_{2})$ **T** b **S** i **P** ts,. avec $G = (S,A,c)$ et $n = \vert S\vert$. Sa taille est au

d $n$ e $+$ lC' $1$ ineserttniatfinicecarest..dOen $\left[0$ p$,$ r $n$ op$-$ os $1$ e $\right]$,lasositui $O$ te $(n\sigma lo=g(ns)^{0},$ b $si^{1}$ ts$,.$:$..$ la$,st^{n}a^{-}$ i $l^{1}$ l$,$ e $sd^{n}$ u$)$ dceerstsifiocmamt eestts bpiaerncopuorluysn.oEmlliealceoemnpcoerltlee

Vérification. On exécute successivement :

(i) $s_{n} = s_{0}$ : $O(1)$;
(ii) $(s_{0},...,s_{n-1})$ est une permutation de $S$ : on remplit un tableau de booléens **vu** de taille $n$
initialisé à **false**, et on rejette si l'on rencontre deux fois le même sommet — $O(n)$;
(iii) chaque paire consécutive est une arête de $G$, c'est-à-dire $c(s_{i},s_{i+1}) /= +\infty$ pour $0 \leq i \leq n - 1$
— $n$ lectures dans la matrice, $O(n)$;
(iv) $\sum^{n-1}_{i=0} c(s_{i},s_{i+1}) \leq k$ — $n$ additions d'entiers écrits dans l'instance, donc $O(n)$ opérations
élémentaires.
Le coût total est $O(n)$ opérations élémentaires, donc polynomial en la taille de l'instance.
Correction du critère. Si $\sigma$ passe les quatre tests, alors $\sigma$ est bien un cycle qui passe une fois et
une seule par chaque sommet, revient à son point de départ, et de coût au plus $k$ : c'est un certificat
valide. Réciproquement, si un tel cycle existe, la suite de ses sommets passe les quatre tests. Il y a
donc un certificat vérifiable en temps polynomial si et seulement si l'instance est positive :

**TSP** $\in \mathbf{N}\mathbf{P}$

$\square$

**Commentaire du correcteur.** Trois écueils sur ce type de question. D'abord, il ne suffit pas de
dire « on essaie tous les cycles et on garde le meilleur » : cela montre que le problème est décidable,
pas qu'il est dans **NP**. Ensuite, la taille du certificat doit être majorée explicitement : un certificat
exponentiel disqualifie l'argument. Enfin, le test (ii) est réellement nécessaire — sans lui, la suite
$(0,0,...,0)$ serait acceptée puisque $c(s,s) = 0$; c'est la contrainte « une fois et une seule » de
la définition 1 qui l'impose. On notera aussi que le modèle de calcul du programme MPI est une
machine à mémoire infinie exécutant du C ou de l'OCaml : la notion de machine de Turing est hors
programme et n'a pas à figurer ici.

**I.1 — Réduction de Cycle-Hamiltonien vers TSP**

**Question 2**

**Stratégie.** C'est la question 1 privée de sa dernière ligne : le même certificat convient, sans le
contrôle de coût.
ccoernts **R** iifis **é** cta **d** et **a** àl **c** ac **t** o **i** sn **o** ut **n** irtô**.** elSe $\sigma$ ro $=$ i $s$ t $(G=s_{0}=,s..$, $(.S$ q$,$ u$,sAe_{n-}()s_{1}$ u$,,s$ n$._{n}$ e$.).$ idn$,$ e $s$ sstasnocm$)$ eemsdteeuts **C** nde **y** up **c** ec **l** ry **e** mc**-** lu **H** e,t **a** ad **m** teio **i** t **l** na **t** idl **o** lee **n** $SO$ **ie** $($ ( **n** $n$ t,a $l$ b $on$ l $g$ e $=$ a $n$ u$)\vert$ bd $S$ ie $\vert$ t.sb.OoLonalépverénersni,fid $O$ ca $($ pt $n$ oio$)$ u)nr,

$n 0 0 n-1$
et que $\{s_{i},s_{i+1}\} \in A$ pour $0 \leq i \leq n - 1$ ( $n$ tests d'adjacence, $O(n)$ avec une matrice d'adjacence).
Ces tests réussissent pour un certain $\sigma$ si et seulement si $G$ possède un cycle hamiltonien. Le coût

est $O(n)$ opérations élémentaires :

**Cycle-Hamiltonien** $\in \mathbf{N}\mathbf{P}$

$\square$

**Commentaire du correcteur.** Question de mise en train : deux lignes suffisent à condition de
dire ce qu'est le certificat et de majorer le coût de la vérification. La faute à éviter est de recopier
la question 1 sans retirer le test de coût, qui n'a aucun sens ici : l'instance de **Cycle-Hamiltonien**
ne contient ni $c$ ni $k$.

**Question 3**

**Stratégie.** Il s'agit de compter les opérations de la construction (i)–(iii) et de vérifier que le
résultat lui-même est de taille polynomiale — les deux sont nécessaires, car un algorithme polynomial
ne peut pas produire une sortie super-polynomiale.
don **R** c m **éd** a **a** jo **c** r **t** e **i** r **on** p**.** arNuontopnsol $n$ yn $=$ ôm $\vert S$ e $\vert$.enLa $n$ tasuilffiletd.e l'instance $G$ est au moins $n$ (il faut écrire les sommets),

Taille de la sortie. $G^{\prime}$ est le graphe complet sur $S^{\prime} = S$ : il a $n$ sommets et $\bigl(_{2}^{n}\bigr) = \frac{n(n - 1)}{2}_{2}$

arêtes, chacune munie d'un coût valant $1$ ou $2$, donc codé sur un bit. La sortie occupe $O(n )$ bits,
plus $O(log n)$ bits pour $k = n$.
Coût de la construction. On suppose $G$ donné par sa matrice d'adjacence (sinon on la construit
erenm $O$ pl $($ i $n$ s $s^{2}$ a $+$ ge) $\vert$. $A$ O $\vert)$ nàpapracrotuirrtdaelsorlsistleess $\bigl($ d $n_{2}$' $\bigr)$ adpjaaicreensc $\{$ e, $s,$ e $t$ n $\}$; $O$ p $($ o $nu^{2}$ r$)$ cphoaucurnle'i,nuitniaalicscaètsioàn laetm $O$ a $($ t $\vert$ r $A$ ic $\vert$ e$)$ epnou $O$ r $(1$ le$)$

décide si l'on écrit $1$ ou $2$. Enfin $k = \vert S\vert = n$ se calcule en $O(1)$. Au total

$O(n^{2})$ opérations élémentaires, soit un temps polynomial en la taille de $G$

$\square$

**Commentaire du correcteur.** Le point de programme est la notion de réduction polynomiale
d'un problème de décision à un autre. La faute classique est de ne rien dire de la taille de la sortie :
ici elle est quadratique, ce qui est sans danger, mais une construction qui produirait $2^{n}$ arêtes serait
irrémédiablement disqualifiée même si chaque arête coûtait $O(1)$. Second point de vigilance : la
complexité dépend de la représentation choisie pour $G$ — l'annoncer explicitement (matrice ou listes
d'adjacence) est ce que le programme demande sous l'intitulé « impact de la représentation sur la
complexité ».

**Question 4**

**Stratégie.** Sens direct de la réduction. On transporte le cycle hamiltonien de $G$ tel quel dans $G^{\prime}$
(les sommets sont les mêmes) et on calcule son coût : chaque arête empruntée existe dans $G$, donc
coûte $1$.
**Rédaction.** Supposons que $G = (S,A)$ possède un cycle hamiltonien $H = (s_{0},s_{1},...,s_{n-1},s_{0})$,
où $n = \vert S\vert$ e $t_{\prime}s_{0},...,s_{n-1}$ s $o_{\prime}$ nt les $n$ sommets de $S$, deux à deux distincts.

Comme $S = S$ et que $G$ est complet, la même suite $(s_{0},...,s_{n-1},s_{0})$ est un cycle hamiltonien
de $G^{\prime}$ : elle passe une fois et une seule par chacun des $n$ sommets et revient à son point de départ.
Ce cycle emprunte exactement $n$ arêtes, $\{s_{0},s_{1}\},\{s_{1},s_{2}\},...,\{s_{n-1},s_{0}\}$.

Or chacune de ces arêtes est une arête de $G$, puisque $H$ est un cycle de $G$. D'après la règle (ii)
de la construction, elle reçoit donc le coût $1$ dans $G^{\prime}$. Par conséquent

$c(H) = \{1 + 1 +\}\{\cdot\cdot\cdot + 1\} = n = \vert S\vert = k.$
$n$ termes

Il existe donc dans $G^{\prime}$ un cycle hamiltonien de coût $\leq k$ :

**TSP** répond Vrai sur $(G^{\prime},k).$

$\square$

**Commentaire du correcteur.** La seule subtilité est le décompte des arêtes : un cycle hamiltonien sur $n$ sommets a $n$ arêtes et non $n-1$, car il faut ajouter l'arête de retour. C'est précisément
cdeeudxécsoemnspt(eQq4ueitreQn5d).leOsneupirle $k$ nd $=$ ra $\vert S$ g $\vert$ arjduesteé,gaeltemleecnotnàfonnedrpeaasvéeccri $n$ re$-$ q $1$ ueca«ss $G$ e leatr $G$ é $d_{\prime}$ uocnttiolnesdamnêsmleess

arêtes » : $G^{\prime}$ est complet, il en a en général davantage — ce sont les **sommets** qui coïncident.

**Question 5**

**Stratégie.** Sens réciproque. L'argument est un encadrement : dans $G^{\prime}$ tout cycle hamiltonien a
exactement $n$ arêtes de coût $1$ ou $2$, donc de coût total au moins $n$. Un cycle de coût $\leq k = n$ est
donc de coût exactement $n$, ce qui force toutes ses arêtes à coûter $1$, c'est-à-dire à exister dans $G$.
un c **R** yc **é** l **d** e **a** h **c** a **t** m **io** i **n** lt**.** onSiuepnp $H$ o $s_{\prime}$ o $=$ ns $($ q $s$ u$,$ e$.$ **T**$..$ **S**$,$ **P** $s$ rép$,s$ on$)$ ddeeV $G$ r $a_{\prime}$ itseulrqlu'ien $c$ st $($ a $Hn_{\prime}$ c$)$ e $\leq(Gn^{\prime}$.$,k)$ avec $k = \vert S\vert = n$ : il existe

$0 n-1 0$
$H^{\prime}$ emprunte exactement $n$ arêtes. D'après la règle (ii), chacune a un coût dans $\{1,2\}$, donc
$c(H^{\prime}) \geq n$. Avec l'hypothèse $c(H^{\prime}) \leq n$, on obtient $c(H^{\prime}) = n$.
Écrivons $c(H^{\prime}) = \sum^{n-1}_{i=0} c(s_{i},s_{i+1})$ avec $s_{n} = s_{0}$ et $c(s_{i},s_{i+1}) \geq 1$ pour tout $i$. Si l'une de ces $n$
v $i$ a $\in$ le $\left[$ u $0$ r$,$ s $n$ v$-$ ala $1$ i $\right]$ t. $2$, la somme serait au moins $n + 1 > n$ : c'est exclu. Donc $c(s_{i},s_{i+1}) = 1$ pour tout

Par la règle (ii) lue en sens inverse, un coût $1$ signifie exactement que l'arête existe dans $G$ :
$\{s_{i},s_{i+1}\} \in A$ pour tout $i$. La suite $(s_{0},...,s_{n-1},s_{0})$ est donc un cycle de $G$, et comme $S^{\prime} = S$ elle
passe une fois et une seule par chaque sommet de $S$ : c'est un cycle hamiltonien de $G$. Ainsi

**Cycle-Hamiltonien** répond Vrai sur $G.$

A **C** v **y** e **c** c **l** l **e** a**-H** qu **a** e **m** st **i** i **l** o **t** n **on** 4 **ie** et **n** l $\leq$ a q **T** ue **S** s **P** tio. n 3, la construction $G \mapsto (G^{\prime},\vert S\vert)$ est une réduction polynomia $\square$ le

$p$
**Commentaire du correcteur.** C'est ici que se joue la réduction, et l'argument attendu est
l'encadrement $n \leq c(H^{\prime}) \leq n$, pas un raisonnement au cas par cas. Deux erreurs à éviter : conclure
trop vite que « le coût minimal vaut $n$ donc toutes les arêtes sont de coût $1$ » sans écrire l'inégalité
qui l'établit; et oublier de vérifier que le cycle obtenu est bien **hamiltonien dans** $G$ — il l'est parce
que $S^{\prime} = S$, ce qui est l'unique rôle de la clause (i) de la construction.

**I.2 — Réduction de Couverture-Sommet vers Cycle-Hamiltonien**

$\alpha \gamma$
$e_{5} e_{1} e_{3}$
$\beta e2 \delta$
$e_{6}$
$e_{4}$

$\varepsilon$

**Figure 1** – Le graphe $G$ de la figure 1 de l'énoncé, redessiné. Degrés : $d(\alpha) = d(\beta) = d(\gamma) = d(\varepsilon) = 2$
et $d(\delta) = 4$; la somme vaut $12 = 2 \times 6$.

**Question 6**

**Stratégie.** Pour $m = 3$ il suffit d'exhiber une couverture. Pour $m = 2$ il faut une preuve
d'impossibilité : on la mène en discutant selon que $\delta$, seul sommet de degré $4$, appartient ou non à
la couverture.
**Rédaction.** On lit sur la figure les six arêtes :

$e_{1} = \{\alpha,\delta\}, e_{2} = \{\beta,\delta\}, e_{3} = \{\gamma,\delta\}, e_{4} = \{\delta,\varepsilon\}, e_{5} = \{\alpha,\beta\}, e_{6} = \{\gamma,\varepsilon\}.$

Cas $m = 2$. Soit $S_{c}$ une couverture avec $\vert S_{c}\vert \leq 2$.
— Si $\delta \in/ S_{c}$ : les quatre arêtes $e_{1},e_{2},e_{3},e_{4}$ doivent être couvertes par leur autre extrémité, donc
— S $\{$ (e $\alpha$ il $\delta$ l$,$ e $\beta$ s $\in,$ n $\gamma S$'$,o_{c}\varepsilon$ n: $\}$ t $\delta\subseteq$ acuo $S$ cu $u^{c}$ vneretee $\vert eSx_{1}^{c}$ t$,\vert$ r $e$ é $\geq_{2}$ m$,e4$ i $t_{3}$ é $>,ec_{4}2$ omm: maimisupnnoeis $e$ s$:_{5}$ i $\{$ b $\alpha=$ le$,$. $\{\beta\alpha\},\cap\beta\{\}\gamma$ n$,$ i $\varepsilon\}e_{6}==\emptyset\{$), $\gamma$ d$,$ o $\varepsilon\}$ n.cCleesscdoeuuvxriarrêdteemsasonndtedaiusjmoinotiness

deux sommets supplémentaires et $\vert S_{c}\vert \geq 3 > 2$ : impossible.

Les deux cas étant exhaustifs :
pour $m = 2,$ **Couverture-Sommet** répond Faux.

Cas $m = 3$. Prenons $S_{c} = \{\delta,\alpha,\gamma\}$. Vérification arête par arête : $e_{1},e_{2},e_{3},e_{4}$ contiennent $\delta$ ;
$e_{5} = \{\alpha,\beta\} c_{\frac{6 c}{pour m = 3, Couverture-Sommet répond Vrai, avec S_{c} = \{\alpha,\gamma,\delta\}.}}$ ontient $\alpha$; $e = \{\gamma,\varepsilon\}$ contient $\gamma$. Les six arêtes sont couvertes et $\vert S \vert = 3 \leq 3$ :

(Les ensembles $\{\beta,\gamma,\delta\}$, $\{\alpha,\varepsilon,\delta\}$ et $\{\beta,\varepsilon,\delta\}$ conviennent aussi.) $\square$

**Commentaire du correcteur.** La moitié de la question est le « non » pour $m = 2$, et un «
non » se démontre : exhiber deux ou trois tentatives infructueuses ne prouve rien. La discussion
selon l'appartenance de $\delta$ est la plus courte; l'argument décisif est que $e_{5}$ et $e_{6}$ sont disjointes, donc
qu'aucun sommet ne peut les couvrir toutes deux. Erreur de lecture à éviter : la figure fait passer
l'arête $e_{6}$ près de $\delta$, mais elle relie bien $\gamma$ à $\varepsilon$ — le degré de $\delta$ est $4$, pas $5$, et la somme des degrés le
confirme ( $2 + 2 + 2 + 4 + 2 = 12 = 2\vert A\vert$).

**Question 7**

**Stratégie.** On applique littéralement la définition de $A_{e}$ avec $s = \beta$ et $t = \delta$ : deux chemins
horizontaux de six sommets, puis les quatre arêtes croisées $\{\beta_{3},\delta_{1}\}$, $\{\delta_{3},\beta_{1}\}$, $\{\beta_{6},\delta_{4}\}$, $\{\delta_{6},\beta_{4}\}$. La
disposition imposée par l'énoncé (les $\beta_{i}$ sur une ligne, les $\delta_{i}$ dessous, chacun à la verticale de l'autre)
est celle qui rend visible la symétrie du gadget.
$\left[1,6$ **R** $\right]\}$ **éd** ( $1$ **a** $2$ **ct** s **i** o **o** m **n** m**.** Petosu)re $et_{2} = (\beta,\delta)$, l'ensemble des sommets est $S_{e2} = \{\beta_{i}(e_{2}), i \in \left[1,6\right]\}\cup\{\delta_{i}(e_{2}), i \in$

$A_{e2} = \bigl\{\{\beta_{i},\beta_{i+1}\}\bigr\}_{i\in\left[1,5\right]} \cup\bigl\{\{\delta_{i},\delta_{i+1}\}\bigr\}_{i\in\left[1,5\right]} \cup\bigl\{\{\{\beta_{3},\delta_{1}\}\},\{\{\delta_{3},\beta_{1}\}\bigr\}\}\cup\bigl\{\{\{\beta_{6},\delta_{4}\}\},\{\{\delta_{6},\beta_{4}\}\bigr\}\},$

$\{ \}_{5}\{ \} \{ \}_{5}\{ \} 2 2$

soit $5 + 5 + 2 + 2 = 14$ arêtes, conformément à l'énoncé (on omet l'argument $(e_{2})$ pour alléger).

$\beta_{1} \beta_{2} \beta_{3} \beta_{4} \beta_{5} \beta_{6}$

$\delta_{1} \delta_{2} \delta_{3} \delta_{4} \delta_{5} \delta_{6}$

**Figure 2** – Le graphe gadget $G_{e2}$ de l'arête $e_{2} = (\beta,\delta)$ : $12$ sommets, $14$ arêtes. Les quatre arêtes
obliques sont $\{\beta_{3},\delta_{1}\}$, $\{\delta_{3},\beta_{1}\}$, $\{\beta_{6},\delta_{4}\}$ et $\{\delta_{6},\beta_{4}\}$. Seuls $\beta_{1},\delta_{1},\beta_{6},\delta_{6}$ (les quatre coins) recevront
des arêtes supplémentaires dans $G^{\prime}$.

**Commentaire du correcteur.** La question se joue entièrement sur la lecture de la formule
ddfaoaunnsnsseal.neDst ed $A$ u $e^{e}$ xux:colsenestnrisôn)ld,eisectàesufandireeesisnayvrsêettréesmisoanctrioeqinuséefemasitennuetn:soctonomtutppataesurtslryeesmgaérrtaêrptiqehsueeo,sbdtpoeannrtuehlasa(sq $1$ au $4$ red,svt(ai $3$ olen $\rightarrow$ ur8q $1$ dueeevtli'e $6$ énn $\rightarrow$ dornac $4$ iét,

donne — c'est un contrôle gratuit), et vérifier que les quatre sommets $\beta_{1},\delta_{1},\beta_{6},\delta_{6}$ sont bien aux
extrémités du dessin, puisque ce sont eux qui seront reliés au reste de $G^{\prime}$.

**Question 8**

**Stratégie.** L'énoncé restreint les points d'entrée et de sortie du gadget aux quatre sommets
$s_{1},t_{1},s_{6},t_{6}$. La trace d'un cycle hamiltonien de $G^{\prime}$ sur $G_{e}$ est donc une famille de chemins deux
à deux disjoints, couvrant les $12$ sommets, dont les extrémités sont parmi ces quatre-là. Pour les
énumérer, on remarque que les sommets de degré $2$ du gadget forcent des arêtes.
**Rédaction.** Écrivons $e = (s,t)$ et notons $\mathcal{C}$ la trace du cycle hamiltonien sur $G_{e}$ : c'est un ensemble de chemins sommet-disjoints couvrant $S_{e}$, dont les extrémités appartiennent à $\{s_{1},t_{1},s_{6},t_{6}\}$.
Arêtes forcées. Dans $G_{e}$, les sommets $s_{2},s_{5},t_{2},t_{5}$ sont de degré $2$ : $s_{2}$ n'est voisin que de $s_{1}$ et $s_{3}$,
$s_{5}$ que de $s_{4}$ et $s_{6}$, et symétriquement. Comme ils ne peuvent pas être des extrémités de $\mathcal{C}$, ils sont
intérieurs à un chemin, donc leurs deux arêtes sont empruntées. Sont donc forcés les quatre segments

$s_{1} - s_{2} - s_{3}, s_{4} - s_{5} - s_{6}, t_{1} - t_{2} - t_{3}, t_{4} - t_{5} - t_{6}.$

Il reste six arêtes disponibles pour les raccorder : $\{s_{3},s_{4}\}$, $\{s_{3},t_{1}\}$, $\{s_{1},t_{3}\}$, $\{t_{3},t_{4}\}$, $\{s_{6},t_{4}\}$, $\{t_{6},s_{4}\}$.
Les extrémités $s_{3},s_{4},t_{3},t_{4}$ des quatre segments ne figurant pas parmi $\{s_{1},t_{1},s_{6},t_{6}\}$, chacune doit
être raccordée.
Discussion. Deux cas selon que $\{s_{3},s_{4}\}$ est empruntée.
— $\{s_{3},s_{4}\}$ empruntée. Alors $s_{4}$ a déjà ses deux arêtes ( $s_{3}$ et $s_{5}$), donc $\{t_{6},s_{4}\}$ ne l'est pas et $t_{6}$ est
une extrémité. Reste à raccorder $t_{3}$ et $t_{4}$. Ou bien $\{t_{3},t_{4}\}$ est empruntée : on obtient les deux
cohneombitnisen $st_{1}$ l $\rightsquigarrow$'un $si_{6}$ qu(ecôcthée $s$ m)ient $tt_{1}\rightsquigarrow\rightsquigarrow tt_{6}$ p(caôsstaén $t$ t) p—artrtaovuetrlseéega **(c** d**)** g.etO—u btireanv $\{$ er $ss_{1}$ é$,$ e $t_{3}$ **(** $\}$ **b** e**)** t. $\{s_{6},t_{4}\}$ le sont :

$1 6$
— $\{s_{3},s_{4}\}$ non empruntée. Alors $s_{3}$ est raccordé par $\{s_{3},t_{1}\}$ et $s_{4}$ par $\{t_{6},s_{4}\}$. Les segments se
recollent en deux chemins $s_{1}-s_{2}-s_{3}-t_{1}-t_{2}-t_{3}$ et $t_{4}-t_{5}-t_{6}-s_{4}-s_{5}-s_{6}$. L'extrémité $t_{3}$ doit
encore être raccordée : par $\{s_{1},t_{3}\}$ elle refermerait le premier chemin en un cycle de longueur $6$,
ce qui est exclu (un cycle hamiltonien de $G^{\prime}$ ne contient pas de sous-cycle strict). Donc $\{t_{3},t_{4}\}$
est empruntée et l'on obtient l'unique chemin $s_{1} \rightsquigarrow s_{6}$ — traversée **(a)**.

Les trois traversées possibles sont donc exactement :

**(a)** $s_{1} s_{2} s_{3} t_{1} t_{2} t_{3} t_{4} t_{5} t_{6} s_{4} s_{5} s_{6}$ (un chemin, de $s_{1}$ à $s_{6}$)
**(b)** $t_{1} t_{2} t_{3} s_{1} s_{2} s_{3} s_{4} s_{5} s_{6} t_{4} t_{5} t_{6}$ (un chemin, de $t_{1}$ à $t_{6}$)
**(c)** $s_{1} s_{2} s_{3} s_{4} s_{5} s_{6}$ et $t_{1} t_{2} t_{3} t_{4} t_{5} t_{6}$ (deux chemins)

$s1 s2 s3 s4 s5 s6$
**(a)**
$t1 t2 t3 t4 t5 t6$

$s1 s2 s3 s4 s5 s6$
**(b)**
$t1 t2 t3 t4 t5 t6$

$s1 s2 s3 s4 s5 s6$
**(c)**
$t1 t2 t3 t4 t5 t6$

**Figure 3** – Les trois traversées du gadget $G_{e}$ (traits épais) sur le squelette du gadget (traits gris).
(a) le cycle entre en $s_{1}$ et sort en $s_{6}$ : $s$ est sélectionné, $t$ ne l'est pas. (b) symétrique : $t$ sélectionné,
$s$ non. (c) deux passages séparés : $s$ et $t$ sont tous deux sélectionnés. Aucune traversée ne relie $s_{1}$ à
$t_{6}$ : c'est ce qui interdit qu' **aucune** des deux extrémités de $e$ ne soit sélectionnée.

**Commentaire du correcteur.** La question dit « donner » : exhiber les trois traversées suffit
à répondre, mais la preuve d'exhaustivité (« il n'y en a pas d'autre ») est ce qui donne un sens
au gadget, et elle tient en quelques lignes grâce aux sommets de degré $2$. Le piège de fond est de
croire qu'un chemin de $s_{1}$ à $t_{6}$ couvrant les $12$ sommets existerait : la discussion ci-dessus montre
qu'il n'en est rien, et c'est exactement cette impossibilité qui traduit « au moins une extrémité de $e$
est dans la couverture ». Le second piège est d'oublier qu'un cycle hamiltonien ne peut pas contenir
de sous-cycle strict : sans cette remarque, le second cas de la discussion admettrait une solution
parasite.

**Remarque.** L'énoncé écrit « des arêtes supplémentaires construites dans l'étape (ii) ». L'étape (ii)
est celle qui construit le gadget lui-même; ce sont les étapes (iii) et (iv) qui ajoutent des arêtes aux
sommets $s_{1},t_{1},s_{6},t_{6}$. On lit donc la phrase avec « (iii) et (iv) », ce qui est cohérent avec le reste de
la construction et avec la liste des quatre sommets concernés.

**Question 9**

**Stratégie.** Application directe de l'étape (iii). Il faut d'abord relever le degré et la liste des
arêtes incidentes de $\gamma$ et de $\delta$ sur la figure 1, puis fixer un ordre — l'énoncé le laisse arbitraire, il
suffit de l'annoncer.
**Rédaction.** Sur la figure 1, $\gamma$ est incident à $e_{3}$ et $e_{6}$, donc $d(\gamma) = 2$; $\delta$ est incident à $e_{1},e_{2},e_{3},e_{4}$,
donc $d(\delta) = 4$. $\bigl\{ \bigr\}$
L'étape (iii) construit $A_{s} = \{s_{6}(e_{s[j]}),s_{1}(e_{s[j+1]})\} j_{\in\left[1,d(s)-1\right]}$, où $e_{s[1]},...,e_{s[d(s)]}$ énumèrent les
arêtes incidentes à $s$ dans un ordre arbitraire. Choisissons l'ordre croissant des indices.
Pour $\gamma$, avec $e_{\gamma[1]} = e_{3}$ et $e_{\gamma[2]} = e_{6}$, il y a $d(\gamma) - 1 = 1$ arête :

$A_{\gamma} = \bigl\{ \{\gamma_{6}(e_{3}), \gamma_{1}(e_{6})\} \bigr\}$

Pour $\delta$, avec $e_{\delta[1]} = e_{1}, e_{\delta[2]} = e_{2}, e_{\delta[3]} = e_{3}, e_{\delta[4]} = e_{4}$, il y a $d(\delta) - 1 = 3$ arêtes :

$A_{\delta} = \bigl\{ \{\delta_{6}(e_{1}),\delta_{1}(e_{2})\}, \{\delta_{6}(e_{2}),\delta_{1}(e_{3})\}, \{\delta_{6}(e_{3}),\delta_{1}(e_{4})\} \bigr\}$

$a_{i}$

$A_{\delta} A_{\delta} A_{\delta}$
$G_{e_{1}} G_{e_{2}} G_{e_{3}} G_{e_{4}}$

$\delta1 \delta6 \delta1 \delta6 \delta1 \delta6 \delta1 \delta6$

**Figure 4** – Le chemin construit par l'étape (iii) pour $s = \delta$ : les quatre gadgets où $\delta$ apparaît sont
enfilés par les trois arêtes de $A_{\delta}$ (traits épais), chacune reliant le sommet $\delta_{6}$ d'un gadget au sommet
$\delta_{1}$ du suivant. L'étape (iv) relie ensuite chaque $a_{i}$ aux deux extrémités libres $\delta_{1}(e_{1})$ et $\delta_{6}(e_{4})$ du
chemin (traits pointillés).

**Commentaire du correcteur.** Deux points de rigueur. D'une part, la notation $\gamma_{i}(e)$ n'a de
sens que si $\gamma$ est une extrémité de $e$ : écrire $\gamma_{6}(e_{1})$ n'aurait aucun sens, $e_{1} = \{\alpha,\delta\}$. D'autre part,
l'ordre des arêtes incidentes est arbitraire mais doit être annoncé : $A_{\delta}$ dépend de cet ordre, et ne pas
lseoidtir $1$ eplaoiusrse $\gamma$ laetré $3$ ppoonuser i $\delta$ nd—étuernmcihneéme.inEnsfiunr $d$ le $(s$ c$)$ argdaidngaeltsseacobnietnrô $d$ le $(s$ i$)$ m$-$ m $1$ édairaêtteemsednetl:ia $\vert A$ is $o_{s}\vert$ n $=$. $d(s)-1$,

**Question 10**

**Stratégie.** Même méthode qu'en question 3 : borner la taille de $G^{\prime}$, puis le coût de sa construction. Ici les quatre étapes se comptent séparément, et le total s'exprime en $\vert S\vert$, $\vert A\vert$ et $m \leq \vert S\vert$.
dcheagnr **R** ég **é** e $0$ **d** rn **a** lae **ct** rfi **i** ég **o** pu **n** or**.** nesNdeoadtnoesn **C** asu **o** $n$ c **u** u $=$ **v** n **e** $\vert$ g $S$ **r** a **t** $\vert$ d **u** egt **r** e **e** t $p$**-** e $=$ **S** t **o** n $\vert A$ **m**'a $\vert$ **m** p. **e** pO **t** anr.tTpieeonuuttsàsleuaspup $d$ c $($ uo $s$ sn$)$ eersao $G$ rnêtstaea,nloosrnssop $\geq$ meum $1$ t,eclteeirsqeoutliéirde:orunennnes $O$ oum $($ n $n$ ms$)$ eesntasdnàes

$e_{s[1]}$ et $e_{s[d(s)]}$.
Taille de $G^{\prime}$. Par construction,

$\vert S^{\prime}\vert = m + 12p, \vert A^{\prime}\vert = \{1\}4\{p\} +\sum_{s\in S}\bigl(d(s) - 1\bigr)+ \{2m\}\{n\} .$

étape (ii) étape (iv)
$\{ é_{tap}\}_{e}\{_{(iii)} \}$

Or $\sum_{s\in S} d(s) = 2p$ (lemme des poignées de main), donc la somme de l'étape (iii) vaut $2p - n$. Avec
$m \leq n$ :
$\vert S^{\prime}\vert \leq n + 12p, \vert A^{\prime}\vert = 16p - n + 2mn \leq 16p + 2n^{2}.$

La taille de $G^{\prime}$ est donc $O(p + n^{2})$, polynomiale en celle de l'instance $(G,m)$.

Coût de la construction.

— Étape (i) : $m \leq n$ sommets créés, $O(n)$.
— Étape (ii) : pour chacune des $p$ arêtes, $12$ sommets et $14$ arêtes écrits, soit $O(1)$ par arête et $O(p)$
au total.
— Étape (iii) : un seul parcours de $A$ suffit à ranger, pour chaque sommet $s$, la liste de ses arêtes
incidentes (on ajoute $e$ aux listes de ses deux extrémités), en $O(n + p)$; puis on écrit $d(s) - 1$
arêtes pour chaque $s$, soit $2p - n$ arêtes au total. Coût $O(n + p)$.
— Étape (iv) : $2mn \leq 2n^{2}$ arêtes écrites, en $O(1)$ chacune, soit $O(n^{2})$.

Au total

$O(n^{2} + p)$ opérations élémentaires : $G^{\prime}$ se construit en temps polynomial en la taille de $(G,m).$

$\square$

qdu'oiu **C** ébv **o** lii **m** eter **m** lu'én **e** te **n** a **t** pm **a** ea **ir** (j **e** iovr)a **d**,t **u** qioun **c** i **o** eg **r** sr **r** to **e** sl **c** sai **t** èp **e** r **u** leu **r** sd**.** uvLotelyuplmeemin $\sum$ meu $e_{s}$ s $($ ed $d($ e( $s$ s $2)m$ p$-$ o $n$ i $1$ ga$)$ nréê $\leq$ etse $n$ sd) $\cdot$ ee $n$ tm.qaLuiani, fà(a $\sum$ uet $l^{s}$ lee $d$ l $($ sa $s$ eu$)$ pll $=$ eu,si $2$ mc $\vert$ o $A$ pû $\vert$ ot)seeeussltee lts'eeorrumatiietl

$n^{2}$. Comme en question 3, il ne suffit pas de compter les opérations : il faut aussi constater que la
sortie est de taille polynomiale, sans quoi le reste de la chaîne de réductions s'effondrerait.

**I.3 — Conclusion des réductions**

**Question 11**

**Stratégie.** Rassembler les trois briques : appartenance à **NP**, les deux réductions, et la transitivité de $\leq_{p}$. C'est ce dernier point, souvent passé sous silence, qu'il faut justifier.

**Rédaction.** On dispose de :
(1) **TSP** $\in \mathbf{N}\mathbf{P}$ (question 1);
(2) **Couverture-Sommet** $\leq_{p}$ **Cycle-Hamiltonien** : l'application $(G,m) \mapsto G^{\prime}$ de la section I.2
se calcule en temps polynomial (question 10) et vérifie « $G^{\prime}$ a un cycle hamiltonien $\Leftarrow\Rightarrow G$ a
une couverture de sommets de taille $\leq m$ » (équivalence admise par l'énoncé);
(3) tr **C** eé **y** mci **c** pp **l** rso **e** pq**-H** oule **a** y)n **m**;o **i** m **lt** ia **o** l **n** ( **i** q **e** u **n** es $\leq$ ti $o^{p}$ n **T** 3 **S**) **P** et :vél'raifipeplli'céaqtuioivnal $G$ enc $\mapsto$ e pa $(G$ r $l^{\prime}$ e$,$ s $\vert S$ q $\vert$ u$)$ edsteiolnass4ec(tsieonns dI.i1rescet)ceatlc5u(leseenns

(4) **Couverture-Sommet** est **NP**-complet (admis).

Transitivité. Soient $f$ calculable en temps $\leq P(N)$ et $g$ en temps $\leq Q(N)$, $P$ et $Q$ polynomiaux
eLteccraolicsuslandtes. $g($ C $f$ o $($ m $x)$ m$)$ ecouûnteadlgoonrcitahumpeluesn $P$ te $($ m $\vert x$ p $\vert)$ s $+PQ(N\bigl(P)($ é $\vert x$ cr $\vert)$ it $\bigr)$,aquuipelusts p $P$ o $($ l $N$ yn$)$ osmyimalbeonle $\vert$ s $x$, $\vert\vert$; $f$ e $($ t $x)x\vert \in\leq\mathcal{A}P(\Leftarrow\vert x\Rightarrow\vert)$.

$f(x) \in \mathcal{B} \Leftarrow\Rightarrow g(f(x)) \in \mathcal{C}$. Donc $\leq_{p}$ est transitive.
En composant (2) et (3) : **Couverture-Sommet** $\leq_{p}$ **TSP**.
Conclusion. Soit $\mathcal{L} \in \mathbf{N}\mathbf{P}$ quelconque. Comme **Couverture-Sommet** est **NP**-complet, $\mathcal{L} \leq_{p}$
**Couverture-Sommet**, puis par transitivité $\mathcal{L} \leq_{p}$ **TSP** : **TSP** est **NP**-difficile. Joint à (1) :

**TSP** est $\mathbf{N}\mathbf{P}$-complet.

$\square$

**Commentaire du correcteur.** Une preuve de **NP**-complétude a toujours deux volets, et l'oubli
de l'appartenance à **NP** est la faute la plus fréquente sur ce type de question — c'est pourtant elle
que la question 1 avait préparée. Second point : le sens des réductions. On réduit un problème
connu difficile vers le problème étudié, jamais l'inverse; réduire **TSP** vers **Couverture-Sommet**
ne prouverait que la facilité relative de **TSP**. Enfin, la transitivité de $\leq_{p}$ se justifie en deux lignes
(mlaaims al'jéocrrairteiocnoû $\vert f$ te $(x$ p$)$ e $\vert$ u $\leq$. $P(\vert x\vert)$ en est la clé) : l'invoquer sans preuve est acceptable si on la nomme,

**I.4 — 2-approximation du problème TSP**

**Question 12**

**Stratégie.** La figure 2 nomme « étape 2 » le calcul de l'arbre couvrant de coût minimal $T$ (ligne
3 de l'algorithme 1); c'est donc l'algorithme de recherche d'un arbre couvrant de poids minimum
qui est demandé. Le programme de MPI en cite un : Kruskal.
**Rédaction.** Algorithme. On utilise l' **algorithme de Kruskal**. Il trie les arêtes par coût croissant, puis les examine dans cet ordre en conservant celles dont les deux extrémités appartiennent à
deux composantes connexes différentes de la forêt déjà construite, et en fusionnant alors ces deux

rceocmtipoonsarenpteoss.eIslusr'alrarêptreoparpiréètsé adveocirourepteen: ul'a $\vert$ r $S$ ê $\vert$ t$-$ e d $1$ eacroêûtetsm. Cin'iemstaludn'uanlgeorciotuhpmeeagplpoaurttoinen, tdoànutnlaarcborre-

couvrant minimal.
Complexité. Notons $n = \vert S\vert$ et $p = \vert A\vert$.

— Tri des $p$ arêtes par un tri par comparaisons efficace : $O(plog p)$.
— Gestion des composantes : on maintient un tableau **comp** de taille $n$ donnant le numéro de
composante de chaque sommet. Le test « même composante? » coûte $O(1)$; la fusion, réalisée
en réétiquetant les sommets de l'une des deux composantes, coûte $O(n)$. Il y a exactement $n-1$
fusions, donc $O(n^{2})$ au total.

Soit une complexité
$O\bigl(plog p + n^{2}\bigr).$

Dans le cadre de la section I.4, $G$ est complet : $p = \frac{n(n - 1)}{2} = \Theta(n^{2})$, donc $log p = \Theta(logn)$ et la

complexité devient

$O(n^{2} log n)$ pour un graphe complet à $n$ sommets.

$\square$

**Commentaire du correcteur.** Le programme de MPI mentionne nommément « recherche d'un
arbre couvrant de poids minimum par l'algorithme de Kruskal »; c'est donc la réponse attendue,
et il vaut mieux la donner que citer un algorithme non inscrit au programme. Sur la complexité,
deux précautions : annoncer la structure choisie pour gérer les composantes connexes (elle change
le second terme, et une structure « union-find » ramènerait la gestion des fusions à un coût quasi
constant, sans changer l'ordre total puisque le tri domine); et traduire le résultat dans le cadre de la
question — sur un graphe complet $p$ n'est pas un paramètre indépendant de $n$, et laisser la réponse
en $O(plog p)$ masque le coût réel $O(n^{2} log n)$.

**Question 13**

**Stratégie.** Un cycle hamiltonien privé d'une arête est un chemin qui passe par tous les sommets,
donc un arbre couvrant particulier. La minimalité de $T$ conclut, à condition d'avoir observé que les
coûts sont positifs.
$($ e $sn_{0},$ s **R** u $s_{1}$ p **é**$,$ p **d**$.$ r$.$ **a** i$.$ m **c**$,$ **t** $s$ a $i_{n}$ n $o_{-}$ t $n_{1}$**.** l$,$'a $s$ S $r_{0}$ uê$)$ ptepuno $\{$ s $s$ ocyncsl$,$ e $ns$ h $=\}$ a.m $\vert S$ il $\vert$ to $\geq$ nie $3$ n(soapntsimqaulo, ietil sno'iyt a $P$ p $=$ as $(sd_{0}$ e$,sc_{1}$ y$,$ c$.$ le$..$ h$,sa_{n}m_{-}i_{1}$ lt$)$ olneiecnh)e.mSionito $H$ b $t^{\ast}$ en $=$ u

$n-1 0$
$P$ est un arbre couvrant de $G$. Le graphe $(S,P)$ a $n$ sommets, $n - 1$ arêtes, et il est connexe
puisque $P$ est un chemin qui passe par tous les sommets; un graphe connexe à $n$ sommets et $n - 1$
arêtes est un arbre. Il couvre $S$ par construction.
Comparaison des coûts. La fonction $c$ est à valeurs dans $\mathbb{N}$, donc $c(s_{n-1},s_{0}) \geq 0$ et

$c(P) = c(H^{\ast}) - c(s_{n-1},s_{0}) \leq c(H^{\ast}).$

Minimalité. $T$ est un arbre couvrant de coût minimal de $G$; $P$ est un arbre couvrant de $G$. Donc
$c(T) \leq c(P)$. En combinant :
$c(T) \leq c(P) \leq c(H^{\ast}).$
$\square$

**Commentaire du correcteur.** Deux justifications sont indispensables et souvent escamotées.
D'abord que le chemin obtenu est bien un arbre couvrant : c'est ce qui autorise à lui appliquer la
minimalité de $T$. Ensuite la positivité de $c$ : sans elle, le retrait d'une arête pourrait augmenter le
cl'oinûvte.rIscei : $cT: S$ es $\times$ t m $S$ o $\rightarrow$ ins $\mathbb{N}$ colentgraariannttqitu,eet $Hi_{\ast}$ l f(aiul tn'lae pdairse.àEêntrfienu, nl'icnyécglael)i,tédoenstcbmieonin $c$ s $(T$ ch$)$ e $\leq$ r. $c(H^{\ast})$ et non

**Question 14**

**Stratégie.** La liste $L$ est la trace du parcours en profondeur de $T$, aller et retour compris. Chaque
arête de $T$ y est donc empruntée exactement deux fois, ce qui donne $c(L) = 2c(T)$; la question 13
conclut.
**Rédaction.** Chaque arête de $T$ est empruntée exactement deux fois par $L$. On procède par
récurrence sur le nombre de sommets de l'arbre. Notons $W(T,r)$ la suite des sommets rencontrés
par le parcours en profondeur de $T$ enraciné en $r$, en notant chaque sommet à chaque fois qu'on
l'atteint.
— Si $T$ est réduit à $r$, $W(T,r) = (r)$ et l'énoncé est vide.
— Sinon, notons $v_{1},...,v_{k}$ les fils de $r$ et $T_{1},...,T_{k}$ leurs sous-arbres. Le parcours en profondeur
descend vers $v_{1}$, parcourt $T_{1}$, remonte vers $r$, descend vers $v_{2}$, etc. :

$W(T,r) = (r) \cdot W(T_{1},v_{1}) \cdot (r) \cdot W(T_{2},v_{2}) \cdot (r)\cdot\cdot\cdot W(T_{k},v_{k}) \cdot (r).$

Chaque arête $\{r,v_{j}\}$ apparaît donc deux fois (à la descente et à la remontée) et, par hypothèse
de récurrence appliquée à $T_{j}$, chaque arête de $T_{j}$ apparaît deux fois. Comme les arêtes de $T$ sont
exactement les $\{r,v_{j}\}$ et celles des $T_{j}$, la propriété est établie.

Le coût de $L = W(T,r)$ est la somme des coûts des arêtes consécutives, donc

$c(L) = \sum_{a\in T} 2c(a) = 2c(T).$

Avec la question 13, $c(T) \leq c(H^{\ast})$ :

$c(L) = 2c(T) \leq 2c(H^{\ast}).$

Contrôle sur l'exemple de la figure 2. $T$ a $8$ sommets et $7$ arêtes; $L$ a $15 = 2 \times 8 - 1$ éléments,
donc $14 = 2 \times 7$ arêtes empruntées. $\square$

**Commentaire du correcteur.** Il faut vraiment démontrer que chaque arête est parcourue deux
fois : c'est l'unique contenu de la question, et l'affirmer sans récurrence sur la structure de l'arbre
rfaeivrieenfitguàraedr.mOetntrneolteerraéseunltfiant.qLuee c $L$ onnt'reôsltepdaeslcoengquueeurpr $\vert$ o $L$ d $\vert$ u $=$ ira $2n$ la$-$ fo $1$ ncetsitonun **df** g **s** arddee-floauqiumesmtiéodnia1t9, à:

celle-ci n'enregistre qu'une occurrence par sommet, c'est-à-dire directement le résultat de la question
16.

**Question 15**

**Stratégie.** C'est exactement l'inégalité triangulaire, appliquée au sommet que l'on supprime et
à ses deux voisins dans $L$. L'hypothèse « $G$ complet » sert à garantir que l'arête de raccourci existe.
som **R** m **é** e **d** t **a** $v$ **ct** a **io** p **n** pa**.** rÉaicsrsievoanusm $L$ o $=$ ins $(vu_{0}$ n$,$ e $v_{1}$ a$,$ u$.$ t$.$ r$.$ e$,v$ f $o_{q})$ isadvaencs $vL_{q}$. $=$ P $vo_{0}$ so(nlas racine). Soit $j \in \left[1,q - 1\right]$ tel que le
$j$

$L^{\prime} = (v_{0},...,v_{j-1},v_{j+1},...,v_{q}).$

$L^{\prime}$ est licite. $G$ étant complet, l'arête $\{v_{j-1},v_{j+1}\}$ existe; $L^{\prime}$ est donc encore un parcours fermé
de $G$. Il visite encore tous les sommets, car $v_{j}$ figure ailleurs dans $L$ et n'a pas été supprimé de cette
autre position.
Coût. Toutes les arêtes de $L$ sont conservées sauf $\{v_{j-1},v_{j}\}$ et $\{v_{j},v_{j+1}\}$, remplacées par
$\{v_{j-1},v_{j+1}\}$. Donc

$c(L^{\prime}) - c(L) = c(v_{j-1},v_{j+1}) - c(v_{j-1},v_{j}) - c(v_{j},v_{j+1}).$

L'inégalité triangulaire appliquée au triplet $(v_{j-1},v_{j},v_{j+1}) \in S^{3}$ donne $c(v_{j-1},v_{j+1}) \leq c(v_{j-1},v_{j}) +$
$c(v_{j},v_{j+1})$, d'où $c(L^{\prime}) - c(L) \leq 0$ :
$c(L^{\prime}) \leq c(L).$

$\square$

$v_{j}$

$c(v_{j-1},v_{j}) c(v_{j},v_{j+1})$

$vj-1 c(v_{j-1},v_{j+1}) vj+1$

**Figure 5** – Suppression d'une visite : le raccourci en pointillé (existant car $G$ est complet) coûte
au plus autant que le détour par $v_{j}$, en vertu de l'inégalité triangulaire.

**Commentaire du correcteur.** Les deux hypothèses ajoutées en tête de la section I.4 sont ici
toutes les deux nécessaires, et la copie doit le dire : l'inégalité triangulaire pour la majoration, la
complétude de $G$ pour que le raccourci soit une arête. Deuxième point de vigilance : on ne supprime
qu'une occurrence répétée, et jamais $v_{0}$ ni $v_{q}$ — sinon le parcours cesserait de couvrir tous les sommets
ou de se refermer. Ce sont ces deux réserves qui rendent la question 16 possible.

**Question 16**

**Stratégie.** On itère la question 15 jusqu'à épuisement des répétitions. Le résultat admet une
description directe : $H$ est la liste $L$ où l'on ne garde que la première occurrence de chaque sommet,
refermée sur la racine.
**Rédaction.** Construction. On applique la question 15 à toutes les occurrences $v_{j}$ ( $1 \leq j \leq q-1$)
qui ne sont pas la première occurrence de ce sommet dans $L$, tant qu'il en reste. Chaque application
diminue de $1$ la longueur de la liste, donc le procédé termine.
Terminaison et forme du résultat. Chaque suppression est légitime au sens de la question 15 : on
retire une occurrence qui n'est pas la première, donc le sommet subsiste. À la fin, aucun sommet n'a
deux occurrences parmi les indices $0,...,q^{\prime} - 1$, et le dernier élément est resté $v_{0}$. La liste obtenue
est donc

$H = \bigl($ première occurrence de chaque sommet dans $L,$ dans l'ordre de $L\bigr)$ suivie de la racine.

Elle comporte $n + 1$ éléments, ses $n$ premiers sont deux à deux distincts et exhaustent $S$, et le
dernier est égal au premier : $H$ est bien un cycle hamiltonien de $G$ (toutes les arêtes existent, $G$
étant complet).
Autrement dit, $H$ visite les sommets dans l'ordre préfixe du parcours en profondeur de $T$.
Sur l'exemple de la figure 2. $L = [1,2,3,2,8,2,1,4,5,6,5,7,5,4,1]$; en ne gardant que les premières occurrences on obtient $[1,2,3,8,4,5,6,7]$, d'où

$H = [1,2,3,8,4,5,6,7,1].$

$\square$

1
1 4
7 2

2 5 6 3

5 8
3 8 6 7
4

arbre $T$ (étape 2) cycle $H$ (étape 3)

**Figure 6** – À gauche, l'arbre $T$ de la figure 2 de l'énoncé. À droite, le cycle hamiltonien $H =$
$[1,2,3,8,4,5,6,7,1]$ obtenu : il suit l'ordre préfixe du parcours en profondeur de $T$ (donc $1$, puis le
sous-arbre de $2$, puis celui de $4$) et court-circuite les remontées.

**Commentaire du correcteur.** La question demande « en déduire » : il faut donc partir de la
question 15 et non redéfinir $H$ de zéro. Deux points à ne pas omettre : la terminaison du procédé
(la longueur décroît strictement) et la vérification que le résultat est bien un cycle hamiltonien —
c'est-à-dire $n$ sommets distincts plus le retour. Piège de rédaction : conserver la dernière occurrence
de chaque sommet au lieu de la première donne un cycle également valide, mais alors la description
« ordre préfixe du parcours » devient fausse; il faut que la description et la construction coïncident.

**Question 17**

**Stratégie.** Il ne reste qu'à enchaîner les inégalités des questions 14, 15 et 16, et à rappeler ce que
signifie « $2$-approximation » : une solution admissible dont le coût est au plus deux fois l'optimum,
calculée en temps polynomial.
**Rédaction.** L'algorithme 1 renvoie $H$.
— $H$ est admissible : c'est un cycle hamiltonien de $G$ (question 16), donc une solution du problème
d'optimisation.
— Majoration. Chaque suppression opérée en question 16 est une application de la question 15,
qui ne fait pas croître le coût. Par une récurrence immédiate sur le nombre de suppressions,
—— $c$ MT $($ e $H$ imn$)$ opr $\leq$ satd $c$ ieo $($ n $L$ c.$)$ a. $H$ lcA $u^{\ast}$ vl.eéctKalnrautqsdkueaelscteoinûont $O$ o1 $($ p4 $n$ t$,_{2}$ im $cl(o$ a $Lg$ l$)n$ e $\leq)$ t $H$ ( $2$ q $c$ u $($ a $H$ edsm $t^{\ast}$ i$)$ oi,snsdi'1bo2lùe),, $cc($ p $(H$ a $H$ r$)c^{\ast}$ o $\leq)$ u $\leq$ r $2$ s $cc\left($ e $H$ n $H^{\ast}$ p $\right)$.r.ofondeur de $T$ en $O(n_{2})$

avec la représentation par tableau de parents de la question 19, suppressions en $O(n)$ : le total
est polynomial.
Finalement
$c(H^{\ast}) \leq c(H) \leq 2c(H^{\ast})$

et $H$ se calcule en temps polynomial : l'algorithme 1 est une $2$-approximation de **TSP**. $\square$

**Commentaire du correcteur.** Une $2$-approximation, ce sont trois choses : une solution admissible, une garantie de facteur $2$, et un temps polynomial — ce dernier point est celui que l'on
oublie, alors que c'est lui qui donne son intérêt au résultat (sans lui, l'algorithme exact serait une
$1$-approximation). On remarquera que rien n'est démontré ici sans les hypothèses de la section I.4 :
sans inégalité triangulaire, aucune approximation à facteur constant de **TSP** n'est possible en temps
polynomial, sauf si $\mathbf{P} = \mathbf{N}\mathbf{P}$; le lecteur peut s'en convaincre en reprenant la réduction de la section
I.1 avec un coût $1$ pour les arêtes de $G$ et un coût très grand pour les autres.

**Question 18**

**Stratégie.** Lecture séquentielle avec `fscanf` : d'abord l'en-tête $n p$, qui donne les dimensions;
on alloue alors la matrice $n \times n$ et on l'initialise ( $0$ sur la diagonale, $+\infty$ ailleurs); puis on lit les $p$
lignes d'arêtes en remplissant symétriquement, le graphe étant non orienté.
**Rédaction.** On convient que les sommets sont numérotés de $0$ à $n-1$ dans le fichier (si le fichier
les numérote de $1$ à $n$, il suffit de retrancher $1$ après chaque lecture). L'infini est représenté par une
constante entière assez grande pour qu'aucune somme de $n$ coûts réels ne l'atteigne; le programme
la déclare par `const`, conformément à l'annexe A du programme.
```
1 const int INFINI = 1000000000;
2
3 Graphe* creer_graphe(char* nom_fichier) {
4 FILE* f = fopen(nom_fichier, "r");
5 assert(f != NULL);
6 int n = 0;
7 int p = 0;
8 fscanf(f, "%d %d", &n, &p);
9
10 Graphe* G = malloc(sizeof(Graphe));
11 G->n = n;
12 G->C = malloc(n * sizeof(int*));
13 for (int i = 0; i < n; i = i + 1) {
14 G->C[i] = malloc(n * sizeof(int));
15 for (int j = 0; j < n; j = j + 1) {
16 if (i == j) G->C[i][j] = 0;
17 else G->C[i][j] = INFINI;
18 }
19 }
20
21 for (int k = 0; k < p; k = k + 1) {
22 int s = 0;
23 int t = 0;
24 int cout = 0;
25 fscanf(f, "%d %d %d", &s, &t, &cout);
26 G->C[s][t] = cout;
27 G->C[t][s] = cout;
28 }
29
30 fclose(f);
31 return G;
32 }
```
Correction. À la sortie de la boucle des lignes 13–19, l'invariant « $C[i][j] = 0$ si $i = j$, $C[i][j] =$
`INFINI` sinon » est établi, ce qui traduit la convention $c(s,s) = 0$ et $c(s,t) = +\infty$ en l'absence
d'arête. La boucle des lignes 21–28 n'écrase que les cases correspondant à une arête effectivement
lue, dans les deux sens (lignes 26 et 27) puisque le graphe est non orienté. Complexité : $O(n^{2} + p)$
en temps, $O(n^{2})$ en espace. $\square$

**Commentaire du correcteur.** Trois fautes guettent. L'ordre des opérations d'abord : il faut
lire $n$ avant d'allouer, ce qui interdit toute déclaration de tableau statique. L'initialisation ensuite :
`malloc` ne remplit pas la mémoire, et une matrice non initialisée fait lire des valeurs arbitraires; la
diagonale nulle et l' $+\infty$ hors arêtes sont imposés par la définition de $c$ dans l'énoncé. La symétrie

enfin : oublier la ligne 27 produit un graphe orienté, incompatible avec la suite du problème. On
notera qu' `INFINI` n'est pas la plus grande valeur représentable : une addition de deux coûts infinis
déborderait, alors qu'ici $2 \times 10^{9}$ reste en deçà de la capacité d'un `int` sur $32$ bits ( $\simeq 2,15 \cdot 10^{9}$) et
que toute comparaison reste correcte.

**Question 19**

**Stratégie.** L'arbre est donné par le tableau `parent` : les fils d'un sommet $s$ ne sont pas listés, il
faut les chercher en balayant les $n$ sommets et en retenant ceux dont le parent vaut $s$. Le parcours
est alors une récursion directe, l'ajout au tableau `chemin` se faisant à l'entrée dans le sommet —
c'est bien ce que demande l'énoncé (« à chaque fois qu'un sommet est exploré »).

**Rédaction.**
```
1 void dfs(ACM* a, int s, int* chemin, int* indice) {
2 chemin[*indice] = s;
3 *indice = *indice + 1;
4 for (int i = 0; i < a->n; i = i + 1) {
5 if (i != s && a->parent[i] == s) {
6 dfs(a, i, chemin, indice);
7 }
8 }
9 }
```
Correction. Montrons par récurrence sur la hauteur du sous-arbre enraciné en $s$ que l'appel
`dfs(a, s, chemin, indice)` écrit dans `chemin`, à partir de la position `*indice`, exactement les
sommets du sous-arbre de $s$ dans l'ordre préfixe, et laisse `*indice` augmenté de la taille de ce
sous-arbre.
— Hauteur $0$ : $s$ est une feuille, aucun $i$ ne vérifie la condition de la ligne 5; les lignes 2–3 écrivent
$s$ et incrémentent l'indice. La propriété est vraie.
— Hérédité : les lignes 2–3 placent $s$ en tête. La boucle 4–8 sélectionne exactement les fils de $s$
— la condition `a->parent[i] == s` les caractérise, et le test `i != s` écarte la racine lorsque la
convention est `parent[r] = r` (avec la convention `parent[r] = -1`, la condition de la ligne 5
est de toute façon fausse pour $i = r$). Chaque appel récursif est fait sur un sous-arbre de hauteur
strictement moindre; par hypothèse de récurrence il écrit son sous-arbre en ordre préfixe à la
suite.
La récursion termine car la hauteur décroît strictement à chaque appel. Complexité : $O(n)$ par
sommet pour le balayage, soit $O(n^{2})$ au total, et $O(h)$ en espace de pile où $h$ est la hauteur de
l'arbre. $\square$

**Commentaire du correcteur.** Le point technique est le passage par pointeur de `indice` :
c'est le mécanisme que le programme appelle « simulation de valeurs de retour multiples », et il
faut écrire `*indice = *indice + 1` et non `indice = indice + 1` (qui déplacerait le pointeur) ni
`*indice++` (dont la priorité est piégeuse, et dont l'opérateur d'incrémentation n'est de toute façon
pas au programme). Le second point est la représentation : avec un tableau de parents, on n'a pas
d'accès direct aux fils, d'où le balayage en $O(n)$ — c'est précisément l'« impact de la représentation
sur la complexité » que le programme met en avant. Enfin, aucun tableau de sommets visités n'est
nécessaire : dans un arbre enraciné, la relation parent interdit de revenir en arrière.

**Question 20**

**Stratégie.** Le tableau `chemin` contient déjà les $n$ sommets dans l'ordre du cycle. Il ne reste qu'à
l'allouer dans une structure `CH` avec une case supplémentaire, et à y recopier le premier sommet pour

refermer le cycle.

**Rédaction.**
```
1 CH* calcule_CH(int* chemin, int n) {
2 CH* cycle = malloc(sizeof(CH));
3 cycle->l = n + 1;
4 cycle->cycle = malloc((n + 1) * sizeof(int));
5 for (int i = 0; i < n; i = i + 1) {
6 cycle->cycle[i] = chemin[i];
7 }
8 cycle->cycle[n] = chemin[0];
9 return cycle;
10 }
```
Correction. `chemin` contient les $n$ sommets deux à deux distincts produits par `dfs` (question 19,
appliqué à un arbre couvrant : tous les sommets y figurent une fois). Le tableau renvoyé a $n + 1$
cases; ses $n$ premières sont ces sommets dans l'ordre, et la dernière (ligne 8) ramène au sommet de
départ. C'est exactement le cycle $H$ de la question 16. $\square$

**Commentaire du correcteur.** Trois erreurs faciles à commettre et faciles à éviter : allouer
$n$ cases au lieu de $n + 1$ (débordement d'écriture ligne 8); renseigner `cycle->l = n` alors que le
champ est documenté comme « longueur du cycle = taille du tableau `cycle` », donc $n+1$; et oublier
d'allouer la structure elle-même (ligne 2) avant d'écrire dans ses champs. L'énoncé insiste : « on
prendra soin d'allouer correctement la structure de donnée retournée ».

**Question 21**

**Stratégie.** Symétrique des allocations : chaque `malloc` appelle un `free`, et l'on libère le tableau
interne avant la structure qui le pointe, faute de quoi le pointeur serait perdu.

**Rédaction.**

`1 void free_ACM(ACM* a) {`
`2 if (a == NULL) return;`
`3 free(a->parent);`
`4 free(a);`
`5 }`
`6`
`7 void free_CH(CH* cycle) {`
`8 if (cycle == NULL) return;`
`9 free(cycle->cycle);`
`10 free(cycle);`
`11 }`

Correction. L'énoncé précise que `Recherche_ACM` alloue exactement deux blocs (la structure et le
tableau `parent`) et n'effectue pas d'allocation supplémentaire : les lignes 3 et 4 les libèrent tous les
deux. De même la question 20 alloue deux blocs pour un `CH`, libérés lignes 9 et 10. Aucune mémoire
n'est perdue et aucun pointeur n'est déréférencé après libération. $\square$

**Commentaire du correcteur.** L'ordre des deux `free` est la seule difficulté : libérer `a` d'abord
rendrait `a->parent` inaccessible (lecture d'une zone libérée, comportement indéfini). Les tests contre
`NULL` ne sont pas exigés ( `free(NULL)` est licite en C) mais ils protègent le déréférencement des lignes
3 et 9, qui, lui, ne l'est pas. Il ne faut pas non plus libérer le graphe ici : les deux fonctions demandées
ne concernent que `ACM` et `CH`.

**Question 22**

**Stratégie.** Assembler les briques précédentes dans l'ordre de l'algorithme 1 : arbre couvrant
minimal, parcours en profondeur depuis la racine, fermeture du cycle. Les seules allocations propres
à cette fonction sont `chemin` et l' `ACM`, qu'il faut libérer avant de rendre la main; le `CH` est le résultat
et reste alloué.

**Rédaction.**

`1 CH* TSP2(Graphe* G) {`
`2 ACM* a = Recherche_ACM(G);`
`3`
`4 int racine = 0;`
```
5 for (int i = 0; i < a->n; i = i + 1) {
6 if (a->parent[i] == i || a->parent[i] < 0) racine = i;
7 }
8
9 int* chemin = malloc(G->n * sizeof(int));
10 int indice = 0;
11 dfs(a, racine, chemin, &indice);
12
13 CH* cycle = calcule_CH(chemin, G->n);
14
15 free(chemin);
16 free_ACM(a);
17 return cycle;
18 }
```
Correction et gestion mémoire. La boucle 5–7 repère la racine de l'arbre, seul sommet qui n'a
pas de vrai parent : on accepte les deux conventions usuelles ( `parent[r] = r` ou `parent[r] = -1`).
L'appel de la ligne 11 remplit `chemin` avec les $n$ sommets en ordre préfixe (question 19), la ligne 13 le
referme en cycle (question 20). Les lignes 15 et 16 libèrent les deux objets temporaires; la structure
renvoyée reste allouée et sera libérée par l'appelant au moyen de `free_CH`.
Complexité pour `Recherche_ACM` par Kruskal (question 12), $O(n^{2})$ pour `dfs`, $O(n)$
$\frac{. O(n^{2} logn)}{O(n^{2} logn)}$

pour le reste : .

Vérification. Le programme complet (structures de l'énoncé, `creer_graphe`, `dfs`, `calcule_CH`,
`free_ACM`, `free_CH`, `TSP2` et une implémentation d'appoint de `Recherche_ACM`) a été compilé sans
avertissement et exécuté sur le graphe complet des cinq points du plan $(0,0),(4,0),(4,3),(0,3),(2,6)$
muni des distances euclidiennes arrondies à l'entier le plus proche (l'inégalité triangulaire a été
vérifiée sur les $125$ triplets, l'arrondi pouvant en principe la mettre en défaut). Il renvoie le cycle
$012340$, de coût $21$, alors que l'optimum, calculé par recherche exhaustive, vaut $18$. On a bien
$18 \leq 21 \leq 36 = 2 \times 18$, conformément à la question 17. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de « prendre soin d'allouer/désallouer la mémoire lorsque cela est nécessaire » : c'est la moitié de la question. Deux fuites
classiques — ne pas libérer `chemin`, qui n'est plus utile après la recopie de la question 20, et ne pas
libérer l' `ACM`; et une faute plus grave — libérer `cycle` avant de le retourner. Sur le fond, le seul
choix à justifier est celui de la racine : le tableau `parent` ne dit pas directement où commencer, et
partir d'un sommet quelconque produirait un parcours incomplet si ce sommet n'est pas la racine.
On notera enfin que `dfs` ne produit pas $L$ mais directement $H$ privé de sa fermeture : les questions
15 et 16 sont déjà « intégrées » dans le code, ce qui est cohérent mais mérite d'être signalé sur la
copie.

## Partie II — Suite de Prouhet-Thue-Morse

**II.1 — Définitions**

**Question 23**

**Stratégie.** Application directe de la définition 1 : $T_{3} = t_{0}t_{1} \cdot\cdot\cdot t_{7}$, et $t_{n}$ vaut $1$ si l'écriture binaire
de $n$ contient un nombre impair de $1$.
**Rédaction.** On tabule $n$, son écriture binaire, $b_{n}$ (nombre de bits à $1$) et $t_{n}$ :

$n$ 0 1 2 3 4 5 6 7
binaire $000 001 010 011 100 101 110 111$
$b_{n}$ 0 1 1 2 1 2 2 3
$t_{n}$ 0 1 1 0 1 0 0 1

$T_{3} = 01101001$
$\square$

**Commentaire du correcteur.** Le seul risque est de se tromper de longueur : $T_{n}$ compte $2^{n}$
lettres, donc $T_{3}$ en compte $8$ et no . Un contrôle immédiat : $T_{3}$ doit commencer par $T_{2} = 0110$
$\frac{n 3}{T_{2}}$
(définition 2), et se poursuivre par $= 1001$ — ce qui est le cas.

**Question 24**

**Stratégie.** Le bit de poids faible de $n$ est $n mod 2$; le décalage vers la droite est $n/2$ (division
entière). La récursion s'arrête en $0$, et sa profondeur est le nombre de chiffres binaires de $n$.

**Rédaction.**

`1 let rec compte_bits_a_un n =`
`2 if n = 0 then 0`
```
3 else n mod 2 + compte_bits_a_un (n / 2)
```
Correction. Montrons par récurrence forte sur $n \geq 0$ que `compte_bits_a_un` $(n) = b_{n}$.

— $n = 0$ : la ligne 2 renvoie $0 = b_{0}$.
— $n > 0$ : écrivons $n = 2q +r$ avec $r = n mod 2 \in \{0,1\}$ et $q = n/2 < n$. L'écriture binaire de $n$ est
celle de $q$ suivie du chiffre $r$, donc $b_{n} = b_{q}+r$. La ligne 3 renvoie $r+$ `compte_bits_a_un` $(q) = r+b_{q}$
par hypothèse de récurrence.
La récursion termine puisque $n/2 < n$ pour $n > 0$. La signature est bien `int -> int`, et la complexité
$O(log n)$. $\square$

**Commentaire du correcteur.** Deux précautions. La fonction n'est spécifiée que pour $n \geq 0$ : le
programme de MPI ne garantit le comportement de `mod` que pour des opérandes positifs. Pour $n < 0$,
la récursion termine bien (en OCaml la division tronque vers zéro, $(-3)/2 = -1$ puis $(-1)/2 = 0$)
mais renvoie une valeur négative dépourvue de sens : $(-3) mod 2 = -1$, d'où `compte_bits_a_un`
$(-3) = -2$. Ensuite, l'énoncé impose une fonction récursive : une boucle `while` avec une référence
répondrait à côté de la consigne.

**Question 25**

**Stratégie.** $T_{n} = t_{0}t_{1} \cdot\cdot\cdot t_{2}n_{-1}$ : il suffit de faire varier $i$ de $0$ à $2^{n} - 1$ et d'afficher $t_{i} = b_{i} mod 2$,
où $b_{i}$ est fourni par la question 24. L'énoncé impose une fonction auxiliaire récursive `puissance2`.

**Rédaction.**

`1 let rec puissance2 n =`
`2 if n = 0 then 1`
`3 else 2 * puissance2 (n - 1)`
`4`
`5 let affiche_ptm n =`
```
6 for i = 0 to puissance2 n - 1 do
7 print_int (compte_bits_a_un i mod 2)
8 done
```
Correction. Une récurrence immédiate donne `puissance2` $(n) = 2^{n}$ pour $n \geq 0$ : vrai pour
$n = 0$ (ligne 2), et $2 \times 2^{n-1} = 2^{n}$ pour l'hérédité (ligne 3). La boucle de la ligne 6 parcourt donc
$i = 0,...,2^{n} - 1$ et affiche $b_{i} mod 2$, qui vaut $1$ si $b_{i}$ est impair et $0$ sinon : c'est exactement $t_{i}$ selon
la définition 1 (y compris pour $i = 0$, où $b_{0} = 0$ donne $t_{0} = 0$). Le corps de la boucle est de type
`unit`, donc `affiche_ptm` a bien la signature `int -> unit`. Complexité : $O(2^{n} n)$. $\square$

**Commentaire du correcteur.** L'application de fonction lie plus fort que `mod` : à la ligne 7, c'est
bien le résultat de l'appel qui est réduit modulo $2$, et non son argument. Deux fautes fréquentes :
afficher $2^{n}$ termes en partant de $i = 1$ (ce qui décale toute la suite), ou appeler `puissance2 n` à chaque
tour de boucle — ici l'expression de la ligne 6 n'est évaluée qu'une fois, ce qui est le comportement
d'une boucle `for` en OCaml, mais il vaut mieux le savoir que l'espérer. Enfin `print_int` affiche sans
séparateur : la sortie est bien le mot $T_{n}$ et non une liste.

**Question 26**

**Stratégie.** Tout repose sur une observation d'arithmétique binaire : pour $0 \leq i < 2^{n}$, l'écriture
binaire de $2^{n} + i$ est celle de $i$ précédée d'un $1$ en position $n$. Donc $b_{2}n_{+i} = b_{i} + 1$ et les parités
s'inversent, ce qui est exactement la règle de la définition 2.
**Rédaction.** Notons $(t_{n})$ la suite de la définition 1 et $(t_{n}^{\prime})$ celle de la définition 2. Montrons par
récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{P}(n) : \forall i \in \left[0,2^{n} - 1\right], t_{i}^{\prime} = t_{i}.$

Initialisation. $\mathcal{P}(0)$ : les deux définitions posent $t_{0} = t_{0}^{\prime} = 0$.
$\geq$ dan $n$ Lsse $\{$ om $0$ n$,$ tm $1$ ne $\}$ u.elSst.olAi'télco $i$ rri $\in$ stu $2\left[r^{n}0$ e$,+$ b $2^{n}$ i $i$ n $=-$ air $11$ e $\right]\cdot$.e $2$ s $É^{n}$ tc $+$ urin $\sum$ vio $q_{k}$ n $u_{<}$ s $e_{n}$) $i$. $d=$ D $\sum_{k k}2$ onc $e^{k}s^{<}t^{n}$ l' $dé^{k}$ c $2$ r $i^{k}$ tu; rceombimnaeir $i$ e $<$ de $22^{n n}$, $+$ to $i$ u(slelesschchiffiffrersessodn'itnbdiiecne

$b_{2}n_{+i} = b_{i} + 1.$

Par suite $b_{2}n_{+i}$ est impair si et seulement si $b_{i}$ est pair, c'est-à-dire

$t_{2}n_{+i} = t_{i}.$ ( $\star$)

Hérédit $é_{n}$. S $u_{\prime}$ pposons $\mathcal{P}(n)$. Soit $j \in \left[0,2^{n+1} - 1\right]$.

— Si $j < 2$ : $t_{j} = t_{j}$ par $\mathcal{P}(n)$.
— S $t_{\prime}$ i $=2^{n}t \leq$ pa $j$ r $<\mathcal{P}(2n^{n})^{+},^{1}$ d:onéccr $t$ i $v_{\prime}$ o $=n_{\frac{s j}{t_{i}}}$. O $=$ r $2(^{n}\star)+$ d $i$ onanveec $ti =\in t\left[0_{n},2^{n}=-_{\frac{1}{t_{i}}}$. $\right]$.DLoancd $té_{\prime}$ fin $=$ it $t$ io.n 2 pose $t_{2}^{\prime}n_{+i} = t_{i}^{\prime}$, et

$i i j j 2 +i j j$
Apoinusri $n\mathcal{P}$ a $($ s $n$ se $+$ z $1$ g$)$ raensdt v: raie, et $\mathcal{P}(n)$ vaut pour tout $n$. Comme tout entier $j$ appartient à $\left[0,2^{n} - 1\right]$

les définitions 1 et 2 définissent la même suite, et $T_{n+1} = T_{n} T_{n}.$

$\square$

$T_{2} = 0110 n^{égation} b^{inaire}$

$T_{2} T_{2} T_{3} = 01101001$

**Figure 7** – Définition 2 : $T_{n+1}$ s'obtient en concaténant $T_{n}$ et son complémentaire $T_{n}$. L'ajout d'un
bit $1$ de poids $2^{n}$ à l'indice inverse la parité du nombre de bits à $1$, donc la lettre.

**Commentaire du correcteur.** La question dit « montrer par récurrence » : la récurrence doit
donc porter sur un énoncé quantifié ( $\mathcal{P}(n)$ ci-dessus), et non se réduire à la vérification de quelques
valeurs. Le point technique — et c'est là que la question se gagne — est l'égalité $b_{2}n_{+i} = b_{i} + 1$, qui
exige de dire pourquoi $2^{n}$ et $i$ ne « s'additionnent pas avec retenue » : c'est l'hypothèse $i < 2^{n}$, sans
laquelle la propriété est fausse (par exemple $b_{4+5} = b_{9} = 2$ alors que $b_{5} + 1 = 3$).

**Question 27**

**Stratégie.** Même idée qu'en question 26, appliquée cette fois au décalage : l'écriture binaire de
$2n$ est celle de $n$ suivie d'un $0$, celle de $2n+1$ est celle de $n$ suivie d'un $1$. On conclut par récurrence
forte.
**Rédaction.** Lemme. Soit $n \geq 1$, d'écriture binaire $n = \sum_{k} d_{k}2^{k}$. Alors $2n = \sum_{k} d_{k}2^{k+1}$ et
$2n + 1 = 1 + \sum_{k} d_{k}2^{k+1}$ sont les écritures binaires de $2n$ et $2n + 1$. Donc

$b_{2n} = b_{n}$ et $b_{2n+1} = b_{n} + 1,$

d'où, en passant aux parités,
$t_{2n} = t_{n}$ et $t_{2n+1} = t_{n}.$ ( $\dagger$)

Ces deux égalités valent aussi pour $n = 0$ : $t_{0} = t_{0}$ et $t_{1} = 1 = t_{0}$ (car $b_{1} = 1$).
Équivalence. Notons $(t_{n}^{\prime\prime})$ la suite de la définition 3. Montrons par récurrence forte sur $m \geq 0$ que
$t_{m}^{\prime\prime} = t_{m}$.
— $m = 0$ es deux définitions posent $0$. $m = 1$ : la définition 3 donne $t_{1}^{\prime\prime} = t_{0}^{\prime\prime} = 1$ (relation
$t_{2n+1} = \frac{: l}{t_{n}}$ prise en $n = 0$), et $t_{1} = 1$.

— $m \geq 2$ : soit $m = 2n$, soit $m = 2n + 1$, avec dans les deux cas $1 \leq n < m$. Par hypothèse de
récurrence forte, $t_{n}^{\prime\prime} = t_{n}$. Si $m = 2n$, la finition 3 donne $t_{m}^{\prime\prime} = t_{n}^{\prime\prime} t_{n}$ et $(\dagger)$ donne $t_{m} = t_{n}$. Si
$m = 2n + 1$, la définition 3 donne $t_{m}^{\prime\prime} = \frac{dé}{t^{\prime\prime}}_{n} = t_{n}$ et $(\dagger)$ donne $t_{m} = \frac{=}{t_{n}}$.

Donc

la définition 3 définit la même suite que la définition 1 (donc que la définition 2).

$\square$

**Remarque.** L'énoncé énonce les relations de la définition 3 « pour tout $n > 0$ ». Prises à la lettre,
elles ne déterminent pas $t_{1}$ (qui s'obtiendrait par $n = 0$), donc pas non plus la suite entière. On les
lit donc pour $n \geq 0$, ce qui donne $t_{1} = t_{0} = 1$ et rend la définition complète — c'est bien la valeur
que fournit la définition 1.

**Commentaire du correcteur.** La récurrence doit être forte : pour établir $t_{m}^{\prime\prime}$ on invoque $t_{n}^{\prime\prime}$
avec $n = \lfloor m/2\rfloor$, qui n'est pas $m-1$. Une récurrence simple ne convient pas et ce n'est pas un détail
de forme. Second point : traiter le cas $n = 0$ à part, comme ci-dessus, plutôt que le laisser dans
l'ombre — c'est le seul endroit où l'énoncé est imprécis, et le signaler vaut mieux que le contourner.

**Question 28**

**Stratégie.** Le morphis $\mu$ envoie une lettre $a$ sur $aa$. Appliquer $\mu$ à $T_{i}$ revient donc à remplacer
chaque $t_{j}$ par le couple $(t_{j}^{\frac{me}{t_{j}}}, )$, c'est-à-dire, d'après la définition 3, par $(t_{2j},t_{2j+1})$ : on obtient $T_{+1}$.
$\frac{i}{0}$
**Rédactio** Observons d'abord que pour $a \in \Sigma$, $\mu(a) = aa$ : en effet $\mu(0) = 01 = 0$ et
$\frac{n.}{1}$
$\mu(1) = 10 = 1$ .
Montrons par récurrence sur $i \in \mathbb{N}$ que $u_{i} = T_{i}$ (l'énoncé demande $i \in \mathbb{N}^{\ast}$ ; on démontre l'énoncé
pour tout $i \geq 0$, ce qui est plus fort et rend la récurrence naturelle).
Initialisation. $u_{0} = 0$ et $T_{0} = t_{0} = 0$ : $u_{0} = T_{0}$.
Hérédité. Supposons $u_{i} = T_{i} = t_{0}t_{1} \cdot\cdot\cdot t_{2}i_{-1}$. Comme $\mu$ est un morphisme, $\mu(v.w) = \mu(v).\mu(w)$
pour tous mots $v,w$ ; une récurrence immédiate sur la longueur donne $\mu(a_{0}a_{1} \cdot\cdot\cdot a_{p-1}) =$
$\mu(a_{0})\mu(a_{1})\cdot\cdot\cdot\mu(a_{p-1})$. Donc

$u_{i+1} = \mu(u_{i}) = \mu(T_{i}) = \mu(t_{0})\mu(t_{1})\cdot\cdot\cdot\mu(t_{2}i_{-1}) = t_{0}t_{0} t_{1}t_{1} \cdot\cdot\cdot t_{2}i_{-1}t_{2}i_{-1}.$

Ce mot a $2 \cdot 2^{i} = 2^{i+1}$ lettres. Sa lettre d'indice $2j$ vaut $t_{j}$ et sa lettre d'indice $2j + 1$ vaut $t_{j}$, pour
$0 \leq j \leq 2^{i} - 1$. Or la définition 3, do la question 27 a établi l'équivalence avec la définition 1,
donne exactement $t_{2j} = t_{j}$ et $t_{2j+1} = \frac{nt}{t_{j}}$. Les lettres d'indices $0,1,...,2^{i+1} - 1$ de $u_{i+1}$ sont donc

$t_{0},t_{1},...,t_{2}i+1_{-1}$, c'est-à-dire
$u_{i+1} = T_{i+1}.$

Ainsi
$\forall i \in \mathbb{N}, u_{i} = T_{i}$

et en particulier $\forall i \in \mathbb{N}^{\ast}$, $u_{i} = T_{i}$. $\square$

$t_{0} t_{1} t_{2} t_{3} = T_{2}$

$\mu t0 t_{0} t1 t_{1} t2 t_{2} t3 t_{3} = T_{3}$

**Figure 8** – Définition 4 : $\mu$ dédouble chaque lettre $t_{j}$ en $t_{j} t_{j}$, qui sont précisément les lettres
d'indices $2j$ et $2j + 1$ de la suite (définition 3). D'où $\mu(T_{i}) = T_{i+1}$.

**Commentaire du correcteur.** La propriété de morphisme n'est donnée que sur des concaténations de deux mots; l'étendre à $p$ facteurs demande une récurrence, courte mais qu'il faut mentionner.
Le vrai levier est l'identité $\mu(a) = aa$, qui fait apparaître la définition 3 : sans elle, on se retrouve
à recopier des $01$ et des $10$ sans pouvoir conclure. On prendra garde enfin à ce que l'énoncé de la
définition 4 écrive « pour tout $i \in \mathbb{N}^{\ast} u_{i+1} = \mu(u_{i})$ » : la relation vaut aussi pour $i = 0$, faute de
quoi $u_{1}$ ne serait pas défini.

**Question 29**

**Stratégie.** `morphisme` est un filtrage sur la tête de la liste : $0$ produit `0 :: 1 :: ...`, $1$ produit 1 :: 0 :: ..., et toute autre valeur lève l'exception demandée. thue_morse_4 itère $n$ fois ce
morphisme à partir de $[0] = u_{0}$, ce qui donne $u_{n} = T_{n}$ par la question 28.

**Rédaction.**

`1 exception INVALID_ARGUMENT`
`2`
`3 let rec morphisme m =`
`4 match m with`

`5 | [] -> []`
```
6 | 0 :: q -> 0 :: 1 :: morphisme q
7 | 1 :: q -> 1 :: 0 :: morphisme q
8 | _ -> raise INVALID_ARGUMENT
9
10 let thue_morse_4 n =
11 let rec itere k mot =
12 if k = 0 then mot
13 else itere (k - 1) (morphisme mot)
14 in
15 itere n [0]
```
Correction. Si $m$ est binaire, une récurrence sur sa longueur montre que `morphisme` $m$ vaut $\mu(m)$ :
c'est vrai pour $m = []$ (ligne 5, $\mu(\epsilon) = \epsilon$), et pour $m = a :: q$ les lignes 6–7 produisent $\mu(a)$ suivi
de $\mu(q)$, ce qui est $\mu(a.q)$ par la propriété de morphisme. Si $m$ contient une lettre hors de $\{0,1\}$,
la ligne 8 lève `INVALID_ARGUMENT` : le motif `_` n'est atteint que si la tête n'est ni $0$ ni $1$, l'ordre des
motifs étant significatif.
Ensuite, une récurrence sur $k$ montre que `itere k mot` vaut $\mu^{k}($ `mot`$)$. Donc `thue_morse_4 n`
$= \mu^{n}(u_{0}) = u_{n} = T_{n}$ par la question 28. La signature est `int -> int list`, celle de `morphisme` est
`int list -> int list`, comme demandé.
Vérification. Une transcription fidèle de ce code a été exécutée : pour $0 \leq n \leq 8$, la liste produite
coïncide exactement avec $(t_{i})_{0\leq i<2}n$ calculée par la définition 1. En particulier `thue_morse_4 3`
$= [0;1;1;0;1;0;0;1]$, conforme à la question 23. Complexité : $O(2^{n})$ en temps et en espace. $\square$

**Commentaire du correcteur.** Trois points. L'ordre des motifs : le cas `_` doit venir en dernier,
sinon il capture tout et le compilateur signale les cas suivants comme inaccessibles. La levée d'exception doit porter sur un mot non binaire, pas sur la liste vide, qui est un mot binaire légitime ( $\epsilon$).
Enfin, l'énoncé impose que `thue_morse_4` fasse appel à `morphisme` : reconstruire $T_{n}$ par la définition
1 ou par la définition 2 répondrait à côté de la consigne.

**II.2 — Mot infini de Thue-Morse**

**Question 30**

**Stratégie.** Il suffit de traiter les mots de longueur exactement $4$ : tout mot plus long en contient
un comme facteur. Sur quatre lettres binaires, ou bien deux lettres consécutives sont égales — et
l'on a un carré de longueur $2$ —, ou bien le mot alterne, et c'est alors lui-même un carré.
**Rédaction.** On appelle sans carré un mot dont aucun facteur non vide n'est un carré (le mot
vide est un carré au sens de la définition 5, avec $w = \epsilon$; c'est évidemment de carrés non vides qu'il
s'agit ici).
Soit $m \in \Sigma^{\ast}$ de longueur $\geq 4$ et soit $a_{0}a_{1}a_{2}a_{3}$ un facteur de $m$ de longueur $4$ (il en existe un).

— S'il existe $i \in \{0,1,2\}$ tel que $a_{i} = a_{i+1}$, alors $a_{i}a_{i+1}$ est un facteur de $m$ et c'est le carré $w.w$
avec $w = a_{i}$.
— Sinon, $a_{0} /= a_{1}$, $a_{1} /= a_{2}$ et $a_{2} /=$ . Com $\Sigma = \{0,1\}$ n'a q deux éléments, « différent »
signifie « complémentaire » : $a_{1} = \frac{a_{3}}{0}a$ , $a_{2} =^{\frac{me}{1}}a = a_{0}$ et $a_{3} = a_{2} =^{\frac{ue}{0}}a = a_{1}$. Le facteur s'écrit donc

$a_{0}a_{1}a_{0}a_{1}$, c'est-à-dire le carré $w.w$ avec $w = a_{0}a_{1}$.
Dans les deux cas $m$ contient un carré non vide :

il n'existe aucun mot de $\Sigma^{\ast}$ de longueur $\geq 4$ sans carré.

Optimalité. La borne $4$ est la bonne : $010$ et $101$ sont sans carré, de longueur $3$. (Une énumération
exhaustive confirme qu'il n'y a aucun mot binaire sans carré de longueur comprise entre $4$ et $16$, et

les deux mots ci-dessus sont les seuls de longueur $3$.) $\square$

sTahnus **C** e-c **o** Ma **m** ror **m** rése **e** a)r **n**.b **t** Li **a** tar **ir** a **e** diries **d** mjo **u** enn **c** ctt **o** i **r** olo **r** n **e** n **c** g« **t** s **e** de **u** exu **r** ix**.** stLelen'atttrrg(eucs'mecseotnntjsuédscétuectmiisviefensetsétugqnaueleesa, $\vert$ p $\Sigma$ opu $\vert$ li $=$ caal $2$ ttieo:rnnsaucnrlcatesrso»iiqsuelesettdterexehsla,adusesutsiitvmeeodetets

courte; y ajouter une énumération des $16$ mots de longueur $4$ n'est pas faux mais nettement plus
lourd. Ne pas oublier la première phrase : un mot de longueur $\geq 4$ contient un facteur de longueur
$4$, et un facteur d'un facteur est un facteur.

**Question 31**

reco **S** n **t** s **r** tr **a** u **t** i **é** s **g** a **i** n **e** t**.** laOlnistcealacuulreet $\vert$ o $m$ u $\vert$ r$/$, $2$ e,tpruenisvouineelefornesctteiotnelrqécuuerl.sive prélève les $k$ premiers éléments en

**Rédaction.**

`1 let rec longueur l =`
`2 match l with`
`3 | [] -> 0`
`4 | _ :: q -> 1 + longueur q`
`5`
`6 let rec prefixe k m =`
`7 if k = 0 then ([], m)`
`8 else match m with`
`9 | [] -> ([], [])`
```
10 | x :: q -> let (g, d) = prefixe (k - 1) q in (x :: g, d)
11
12 let divise_mot m = prefixe (longueur m / 2) m
```
parCréocrurercretinocne.s `l` u `o` r `n` $k$ `gu` $\geq$ `eu` $0$ `r` qcualec,uslie $\vert\vert mm\vert\vert\geq$ pa $k$ r,r `p` é `r` cu `e` r `f` r `i` e `x` n `e` ce `k` im `m` mréednviaotiee sluercloaupstlreu $($ c $g$ t$,$ u $d$ r$)$ e odùe l $g$ aelissttefo. rMmoéndtreosn $k$ s

premiers éléments de $m$ et $d$ des suivants, avec $m = g @d$ :
— $k = 0$ : la ligne 7 renvoie $([],m)$, correct.
— $k$ dper $>$ ermé $0$ cieu:rrarmleonorscrce $m$ elae$/=$ ud. $[$ éc$]$,oduopnacge $m$ d $=$ e $qx$ e$:$ n$: q(k$ av$-$ ec $1\vert)q\vert$ p $=$ rem $\vert m$ ie $\vert$ r$-$ s $1$ élé $\geq$ m $k$ en$-$ t $1$ s.eLtarelisgtne,ep1u0isobretipelnatcepa $x$ r ehnyptoêttehèdsue

CLpaaormslim'génneaot $\vert$ n $m$ ucré $\vert$ eeeessstttpp `i` ao `n` ir `t` rt,é `l` $k$ e `i` p $=$ `s` a `t` r $\vert m$`-p>r` $\vert/$ `e` $2$ `ifni` v `tx` é `e` r `l` i;fi `i` e `dsit` $\vert$ `v` $m$ `i*` $\vert$ `s` $\geq$ `ei_nm` $k$ `to` e `tl` t `i` nl `s` e'e `t` sn.dCeesoutmxqpmuleeoxrliceteépa:oui $O$ xnt $($ o $\vert$ nd $m$ t'e $\vert)$ lna.tLrméaeê,rméacevuelrcosni $k$ ognu $=$ edu $\vert$ e $m$ rm $\vert\vert/$ a $m2$ n $\vert$.d$/$ é $\square2$ e.

**Commentaire du correcteur.** La ligne 10 est le cœur de la question : on ne peut pas construire
$g$ « à l'endroit » en descendant, il faut récupérer le couple du résultat récursif et lui ajouter $x$ en
tête au retour — c'est le schéma habituel des fonctions récursives sur les listes en OCaml. Deux
garde-fous : le cas `[]` de la ligne 9 rend la fonction totale même si l'appel est mal formé (l'énoncé
seutp `l` p `o` o `n` s `g` e `u` $\vert$ `e` $m$ `ur` $\vert$ p `m` air`/` e, `2` msa'iasnuanlyesfeonbcietnioncoqmumi lèev `(` e `l` u `o` n `n` e `gu` ex `e` c `u` e `r` pt `m` i`)` on`/` no `2` n. dOenmpaenudtéeauesstsipulutsiligsêenra `L` n `i` t `s` e `t` q`.` u `l`' `e` u `n` ti `g` l `t` e) `h`;,

qui figure à l'annexe B du programme.

**Question 32**

deux **St** m **ra** o **t** it **é** i **g** és **ie** f**.** ouOrnniteesspteard `d`'a `i` b `v` o `i` r `s` d `e_` la `mo` p `t` araiutémdoey $\vert$ e $m$ n $\vert$ dc'oumnemceoml'épnaornaciséolnerdéecmurasnivdee,élpéumisenotnpcaormépléamreenlet.s

**Rédaction.**

`1 let rec egales l1 l2 =`
`2 match l1, l2 with`
`3 | [], [] -> true`
```
4 | x :: q1, y :: q2 -> x = y && egales q1 q2
5 | _, _ -> false
6
7 let est_carre m =
8 if longueur m mod 2 <> 0 then false
9 else
10 let (g, d) = divise_mot m in
11 egales g d
```
Correction. `egales` teste l'égalité de deux listes par récurrence sur leur longueur commune; la
l $wm$ ig$.w$ n $=$ e( $w$ 5d$.$ or $w$ nentévlqoauieilvo `f` an `a` ug `l` tu `s` eà `e` u«rqu $2$ le $\vert$ a $w$ sn $\vert$ ddeeeusltxlepsmanior'ieot)niét:slpdaaesli $m$ glanesmo8ênmtreeéngvlaoolnieegsud»eo,uncrc'.eScstoi-r $\vert$ àr $m$-edc $\vert$ itreeesmtàeimn `e` t `g` p `af` a `la` ir `el` e `ss`, `e` $m$ `g`. Sn `d` ie. $\vert m$ Lpae $\vert$ usetisgtsn'péacatriuirrreee,

est `int list -> bool` et la complexité $O(\vert m\vert)$.
Cas limite. Pour $m = []$ la fonction renvoie `true` : c'est conforme à la définition 5 de l'énoncé,
qui autorise $w = \epsilon$. Dans un test de non-existence de carré (question 30), c'est bien entendu des
carrés non vides qu'il s'agit. $\square$

»diff: é **C** srae **o** nn **m** stec **m** se **e** ett **n** es **t** `e` t **a**, `g` **i** `ad` **r** `l` **e** `iev` **d** `si` **u** `s` r `e` e **c** `_` n **o** `m` v **r** `o` e **r** `t` r **e** r **c** da **t** iét **e** co **u** `f` u **r** `a` p**.** `l` e `s` Lr `e`'aé,intdouonnncnémadnoettmdpaeanrdloecnhegaxunpecluiecriltiaemmbpeoannirtnedeeenr«édpveoéunrxsifiemer—oqrcumeeaa $\vert$ ui $m$ sx $\vert$ pdeoesuttrapiaullinerees

mauvaise raison, et la copie serait sanctionnée sur la rigueur, pas sur le résultat. On peut aussi
écrire `g = d` : l'égalité structurelle d'OCaml compare bien les listes d'entiers; la version explicite a
l'avantage de ne rien supposer sur la sémantique de `=`.

**Question 33**

**Stratégi** La définition 3 dit que $T$ se décompose, à partir de l'indice $0$, en blocs de deux lettres
$t_{2n}t_{2n+1} = t_{n}^{\frac{e.}{t_{n}}}$, qui valent donc $01$ ou $10$. Or tout facteur de trois lettres consécutives contient un

tel bloc en entier : il ne peut pas être $000$ ni $111$.
**Rédaction.** Le mot infini de Thue-Morse est $T = t_{0}t_{1}t_{2} \cdot\cdot\cdot$ (c'est le mot obtenu en itérant $\mu$
depuis $0$, et les questions 26 à 28 ont montré que toutes les définitions coïncident : $T$ a pour lettre
d'indice $n$ le terme $t_{n}$).
Structure par blocs. Pour tout $n \geq 0$, la définition 3 donne $t_{2n} = t_{n}$ et $t_{2n+1} = t_{n}$, donc

$t_{2n} t_{2n+1} = t_{n} t_{n} \in \{01, 10\}.$ ( $\ddagger$)

Autrement dit, $T$ est la concaténation des blocs $B_{n} = t_{2n}t_{2n+1}$, $n \geq 0$, chacun égal à $01$ ou $10$; le
bloc $B_{n}$ occupe les positions $2n$ et $2n + 1$.
Conclusion. Supposons que $T$ contienne le facteur $t_{i}t_{i+1}t_{i+2} = 000$.

— Si $i$ est pair, $i = 2n$ : alors $t_{2n}t_{2n+1} = t_{i}t_{i+1} = 00$, ce qui contredit $(\ddagger)$.
— Si $i$ est impair, $i + 1$ est pair, $i + 1 = 2n$ : alors $t_{2n}t_{2n+1} = t_{i+1}t_{i+2} = 00$, ce qui contredit encore
$(\ddagger)$.

Le raisonnement est identique pour $111$ (le bloc vaudrait $11$). Donc

$T$ ne contient ni $000$ ni $111 :$ aucun cube $w.w.w$ avec $w \in \{0,1\}.$

$\square$

**positions :** $0,1 \vert 2,3 \vert 4,5 \vert ...$ **; chaque bloc vaut** $01$ **ou** $10$

0 1 1 0 1 0 0 1 1 0 0 1 $\cdot\cdot\cdot$

$B0 B1 B2 B3 B4 B5$

**Figure 9** – Le mot infini $T$ vu comme une suite de blocs $B_{n} = t_{n}t_{n} \in \{01,10\}$ alignés sur les
positions paires. Trois lettres consécutives contiennent toujours un bloc entier, qui n'est jamais $00$
ni $11$ : $000$ et $111$ sont donc impossibles.

**Commentaire du correcteur.** Le point à ne pas manquer est la discussion de parité de $i$ :
sans elle, on n'a montré l'impossibilité que pour les facteurs commençant en position paire. L'astuce
— trois positions consécutives contiennent toujours un bloc aligné complet — est exactement ce qui
rend la démonstration courte. On notera que la question ne demande pas l'absence de tout cube
(c'est l'objet des questions 36 à 41), mais seulement des cubes $000$ et $111$, c'est-à-dire ceux dont le
motif $w$ est d'une seule lettre.

**Question 34**

**Stratégie.** Deux compteurs à faire décroître : $i$ tant qu'on n'est pas arrivé au début de la sousliste, puis $l$ tant qu'on la construit. Les deux cas de sortie ( $l \leq 0$ et liste vide) donnent la troncature
demandée.

**Rédaction.**

`1 let rec sousliste lst i l =`
`2 if l <= 0 then []`
`3 else`
`4 match lst with`
`5 | [] -> []`
`6 | x :: q ->`
```
7 if i > 0 then sousliste q (i - 1) l
8 else x :: sousliste q 0 (l - 1)
```
Correction. Par récurrence sur $\vert lst\vert$ :

— Si $l \leq 0$, la ligne 2 renvoie la liste vide : la sous-liste de longueur nulle.
— Si $lst = []$, la ligne 5 renvoie $[]$ : c'est la troncature annoncée par l'énoncé lorsque la sous-liste
dépasse la fin de $lst$.
— Sinon $lst = x :: q$. Si $i > 0$, on doit encore avancer de $i$ positions : la ligne 7 relance sur $q$ avec
$i - 1$, ce qui est correct puisque les éléments de $lst$ d'indice $\geq i$ sont ceux de $q$ d'indice $\geq i - 1$.
Si $i = 0$, l'élément $x$ est le premier de la sous-liste (ligne 8) et il reste $l - 1$ éléments à prendre à
partir de l'indice $0$ de $q$.
La signature est `int list -> int -> int -> int list`, la complexité $O(i+l)$ bornée par $O(\vert lst\vert)$.
Vérification. `sousliste [1;2;3;4;5] 1 3` $= [2;3;4]$; `sousliste [1;2;3] 2 5` $= [3]$ (troncature); sousliste [1;2;3] 5 2 $= []$. $\square$

**Commentaire du correcteur.** L'ordre des deux tests importe : si l'on filtrait d'abord la liste,
on ne saurait pas s'arrêter proprement quand $l$ atteint $0$ au milieu de la liste. Le test `l <= 0` plutôt
que `l = 0` met à l'abri d'un appel avec une longueur négative. Enfin, il faut relire la spécification : la
sous-liste commence à l'indice $i$ (indices numérotés à partir de $0$) et est de longueur $l$ — pas jusqu'à
l'indice $l$.

**Question 35**

**Stratégie.** L'énoncé suggère la méthode : parcourir les longueurs de facteurs, et pour chaque
longueur chercher deux occurrences qui se chevauchent. Traduisons la définition. Si $m$ contient $xyz$
aednveeupcxo $x$ so $y$ ictci $=$ ounr $y$ r $iz$ en,(qcpueosisoeésngtsa $x$ l $\ell$ e $y$ s $=$)de $\vert$ e $x$ stl $y$ oé $\vert$ ngegatul $d$ eàu $=$ cre $\vert\ell$ l $x$ ud $\vert$ ié:ccoaamlolérmesse $1$ nd $\leq$ çea $d$ n $d$ t $\in\leq$ en $\left[\ell1$ p$-,\ell$ o $1$ s$-$,itei $1$ to $\right]$ nlee $i$ tf $+$ atce $d$ tnea(uqnrutdideeaslntosn $y$ g $zm$ u).efuRoruérc $\ell$ nipcisorsomeqnmuteeumnnçeantnett,l

$xyz$. La fonction énumère donc les triplets $(\ell,i,d)$.
$i \geq$ **R** $0$ **é** e **d** t **a** $d$ **c** $\in$ **tio** $\left[1$ **n**$,$**.** $\ell$ T$-$ ra $1$ d $\right]$ utcetlisoqnu.e $mi +$ es $d$ t $+$ un $\ell$ e $\leq$ nt $\vert$ r $m$ el $\vert$ aectement si et seulement s'il existe des entiers $\ell \geq 2$,

$m[i; i + \ell) = m[i + d; i + d + \ell).$

En effet, en posant $x = m[i;i+d)$, $y = m[i+d;i+\ell)$ et $z = m[i+\ell;i+d+\ell)$, on a $xy = m[i;i+\ell)$,
$yz = m[i + d;i + d + \ell)$, $\vert x\vert = \vert z\vert = d \geq 1$, $\vert y\vert = \ell - d \geq 1$, et $xyz$ est le facteur $m[i;i + d + \ell)$ de $m$.

`1 let est_entrelacement m =`
`2 let n = longueur m in`
`3 let rec test_d l i d =`
`4 if d >= l then false`
```
5 else if i + d + l > n then false
6 else if egales (sousliste m i l) (sousliste m (i + d) l) then true
7 else test_d l i (d + 1)
8 in
9 let rec test_i l i =
10 if i + l + 1 > n then false
11 else if test_d l i 1 then true
12 else test_i l (i + 1)
13 in
14 let rec test_l l =
15 if l > n - 1 then false
16 else if test_i l 0 then true
17 else test_l (l + 1)
18 in
19 test_l 2
```
Correction. `test_d l i d` teste les décalages $d,d + 1,...$ : la ligne 4 arrête quand $d$ atteint $\ell$
(le chevauchement $y$ serait vide), la ligne 5 quand le facteur $xyz$ ne tient plus dans $m$ — et comme
$i+d+\ell$ croît avec $d$, il est correct d'arrêter là plutôt que de continuer. `test_i` balaie les positions de
départ, en s'arrêtant dès que même le décalage minimal $d = 1$ ne tient plus ( $i + \ell + 1 > n$). `test_l`
balaie les longueurs $\ell = 2,3,...$, jusqu'à $n-1$ (au-delà, $i+d+\ell \geq 0+1+n > n$). L'énumération est
donc exhaustive et exacte, et la fonction renvoie `true` si et seulement si un triplet $(\ell,i,d)$ convient,
c'est-à-dire si et seulement si $m$ est un entrelacement. Elle utilise obligatoirement `sousliste`, comme
l'énoncé le demande, et `egales` de la question 32.
Complexité. $O(n^{3})$ triplets, chacun traité en $O(n)$ : $O(n^{4})$ dans le pire cas.

Vérification. Une transcription fidèle de ce code a été exécutée et comparée, pour tous les mots
binaires de longueur $\leq 10$ ( $2047$ mots), à la définition littérale « il existe $x,y,z$ non vides, facteurs consécutifs, avec $xy = yz$ » : les deux coïncident sans exception. Sur l'exemple de l'énoncé,
`est_entrelacement [1;0;1;0;1;0;0;1]` renvoie `true`. Le chevauchement décrit par l'énoncé est le
triplet $\ell = 3$, $i = 1$, $d = 2$ — soit $x = 01$, $y = 0$, $z = 10$ et $xyz = 01010$, c'est-à-dire les deux
occurrences de $010$ en positions $1$ et $3$ du mot $10101001$ (positions $2$ et $4$ dans la numérotation
à partir de $1$ de l'énoncé); le balayage, qui parcourt les positions $i$ par ordre croissant, rencontre

d'abord le triplet tout aussi valide $\ell = 3$, $i = 0$, $d = 2$ (deux occurrences de $101$, en positions $0$ et
$2$), et renvoie **true** à ce moment-là. $\square$

**Commentaire du correcteur.** La difficulté est de traduire la définition en conditions sur des
ioLnnedsiccthereosricashvbeaonàrtntders'oé(ics $d$ rip $\leq$ raer $\ell$ ua$-$ nme $1$ ètlpirgoenuserinqddueéecpo $y$ ednsedoia:tnsntasonnestvlaild'orene,l $d$ aétc $\geq$ iroint $1$ u $\vert$ p $x$ no $\vert$ eu $=$ rfoq $\vert$ n $z$ uc $\vert$ et $=$ i $x$ on $d$ etf(a $z$ cuolsnesseséoqoiueunetnin,cu $i$ e $+$ tdil $d$ eem $+\vert x$ e $\ell y$ n $\leq\vert$ t $=$ l $n$ o $\vert$ up $y$ r $z$ od $\vert$ ue)r.,

que $xyz$ tienne dans $m$) doivent apparaître explicitement; en oublier une donne des faux positifs ou
des faux négatifs. Enfin, chercher $\ell$ à partir de $2$ et non de $1$ : un facteur $xy$ d'une seule lettre ne
peut pas se découper en $x$ et $y$ tous deux non vides.

**Question 36**

**Stratégie.** Un cube $www$ est un entrelacement, avec le découpage le plus simple possible :
$x = y = z = w$.
**Rédaction.** Soit $m$ contenant un facteur cube $w.w.w$ avec $w \in \Sigma^{\ast}$ non vide (un cube de motif
vide est le mot vide et n'apporte rien). Posons

$x = w, y = w, z = w.$

— $x$, $y$ et $z$ sont des facteurs de $m$ : chacun est une occurrence de $w$ à l'intérieur du facteur $www$
de $m$, et ils sont non vides.
— $xyz = w.w.w$ est bien un facteur de $m$, et $x$, $y$, $z$ y sont consécutifs.
— $xy = w.w = yz$.
Les conditions de la définition 6 sont donc remplies :

si $m$ contient un facteur cube, alors $m$ est un entrelacement.

La partie commune est $y = w$, de longueur $\vert w\vert \geq 1$. $\square$

**Commentaire du correcteur.** Question de deux lignes, à condition de vérifier les trois conditions de la définition 6 une par une — en particulier que $x$, $y$, $z$ sont non vides, ce qui impose de
préciser $w /= \epsilon$. C'est la contraposée qui servira : un mot sans entrelacement est sans cube (question
41). Il faut donc éviter l'erreur logique consistant à croire qu'on a montré la réciproque : il existe
des entrelacements sans cube, par exemple $01010$ ( $x = 01$, $y = 0$, $z = 10$).

**Question 37**

$\vert y\vert =$ **St** $1$ **r**, **a** d **té** is **g** o **i** n **e** s**.** $y$ L' $=$ ind $a$ i.cLat'éioqnuaatdiomnis $x$ e $a$ r $=$ am $a$ è $z$ nedilteaclaosrsgqénuéerlael mà outn $u$ ch $=$ ev $x$ a $a$ ucchoemmmeenntcde'uetnefinseitulpearle $a$ tt;reen:

substituant $az$ à $xa$ dans $xyz$, on fait apparaître $x$ deux fois, et comme $x$ commence par $a$ on obtient
la forme $avava$.
**Rédaction.** Supposons $m$ entrelacement : il contient un facteur $xyz$ avec $x,y,z$ non vides et
$xy = yz$. D'après le résultat admis, on peut supposer $\vert y\vert = 1$; écrivons $y = a \in \Sigma$. L'égalité devient

$xa = az.$ ( $\ast$)

En particulier $\vert x\vert = \vert z\vert$; notons $p = \vert x\vert \geq 1$.
$x$ commence par $a$. Le membre de droite de $(\ast)$ commence par $a$; le membre de gauche commence
par la première lettre de $x$ (car $x$ est non vide). Donc la première lettre de $x$ est $a$, et l'on peut écrire
$x = av$ avec $v \in \Sigma^{\ast}$ (éventuellement vide, si $p = 1$).

Réécriture du facteur. Le facteur considéré est $W = xy z = xaz$. En utilisant $(\ast)$ sous la forme
$az = xa$ :
$W = x(az) = x(xa) = xxa.$

En substituant $x = av$ :
$W = (av)(av)a = av av a.$

Ainsi
$m$ contient le facteur $av av a,$ avec $a \in \Sigma$ et $v \in \Sigma^{\ast}.$

$\square$

$yz$
$xy$

$x y z$

$xyz = xxa = av av a$ **(avec** $\vert y\vert = 1$**,** $y = a$**,** $x = av$**)**

**Figure 10** – Un entrelacement : les deux occurrences $xy$ et $yz$ se chevauchent sur $y$. Lorsque le
chevauchement se réduit à une lettre $a$, l'équation $xa = az$ force $x$ à commencer par $a$ et le facteur
prend la forme $avava$.

**Commentaire du correcteur.** Le pivot est la substitution $az = xa$ dans $W = x(az)$ : elle
transforme un facteur « $x$, une lettre, $z$ » en « $x$, $x$, une lettre », ce qui fait disparaître $z$ dont on
ne sait rien. Deux vérifications à ne pas sauter : $x$ est non vide (sinon on ne pourrait pas parler de
sa première lettre), et $v$ peut être vide — auquel cas $avava = aaa$, un cube, ce qui est cohérent. On
prendra garde à ne pas invoquer le résultat admis dans l'autre sens : il ramène un chevauchement
long à un chevauchement de longueur $1$, et non l'inverse.

**Question 38**

**Stratégie.** Le mot $0m0$ commence par $0$; si sa décomposition en blocs $01$ ou $10$ existait, le
premier bloc serait $01$, ce qui impose la lettre suivante. On propage alors de proche en proche :
chaque contrainte sur $0m0$ force une lettre de $m$, et chaque bloc de $m$ force la suivante. Au bout de
la chaîne, le dernier bloc de $0m0$ vaut $00$ : contradiction.
**Rédaction.** Écrivons $m = a_{0}a_{1} \cdot\cdot\cdot a_{2n-1}$ avec, pour tout $i \in \left[0,n - 1\right]$,

$a_{2i}a_{2i+1} \in \{01,10\},$ c'est-à-dire $a_{2i+1} = a_{2i}.$ ( $H$)

Cas de $0m0$. Notons $c_{0}c_{1} \cdot\cdot\cdot c_{2n+1}$ ce mot : $c_{0} = 0$, $c_{j} = a_{j-1}$ pour $1 \leq j \leq 2n$, et $c_{2n+1} =$
$0\{$. $01$ S$,$ u $1$ p $0$ p $\}$ opsoonusr tpoaurtl $i$'a $\in$ bs $\left[$ u $0$ r$,$ d $n$ e $\right]$ q—u'icl'eesxti-sàt-ediuren,epéucirsiqtuuere $bc_{0}=c_{1}c\cdot\cdot$, $\cdot$ a $cv_{2}e_{n}c_{+1} = b_{0}b_{1} \cdot\cdot\cdot b_{2n+1}$ avec $b_{2i}b_{2i+1} \in$
$j j$

$c_{2i}c_{2i+1} \in \{01,10\}$ pour tout $i \in \left[0,n\right].$ ( $H^{\prime}$)

Montron $s_{\prime}$ par récurrence sur $i \in \left[0,n - 1\right]$ que $a_{2i} = 1$ et $a_{2i+1} = 0$.
— $i = 0$. $(H )$ en $i = 0$ nne $c_{0}c_{1} \in \{01,10\}$; or $c_{0} = 0$, donc $c_{0}c_{1} = 01$ et $a_{0} = c_{1} = 1$. Puis $(H)$
en $i = 0$ donne $a_{1} = \frac{do}{0}a = 0$.

— Hérédité. Soit $i \leq n - 2$ et supposons $a_{2i} = 1$, $a_{2i+1} = 0$. Le bloc d'indice $i + 1$ de $(H^{\prime})$ est
$c_{2i+2}c_{2i+3} = a_{2i+1}a_{2i+2} = 0a_{2i+2}$ ; comme il appartient à $\{01,10\}$ et commence par $0$, il vaut $01$
et $a_{2i+2} = 1$. Puis $(H)$ en $i + 1$ donne $a_{2i+3} = a_{2i+2} = 0$.
En particulier $a_{2n-1} = 0$. Mais le bloc d'indice $n$ de $(H^{\prime})$ vaut

$c_{2n}c_{2n+1} = a_{2n-1} 0 = 00 = 00 \in/ \{01,10\},$

ce qui contredit $(H^{\prime})$. (Pour $n = 0$, $m = \epsilon$ et $0m0 = 00$ contredit directement $(H^{\prime})$.)

Cas de $1m1$. Le raisonnement est le même en échangeant les rôles de $0$ et de $1$ : le premier bloc
vpaouutr $1$ t $0$ o,utd' $i$ où $\in a\left[_{0}0,=n 0-$, $1$ p $\right]$ u;isle $(H$ de$)$ rndioenrnbelo $ac_{1}$ v $=$ au $1$ d,reatitunaleorrséc $c$ urr $c$ ence id $=$ en $a$ tique $1$ do $=$ nn $1$ e $1a=_{2i} 1=1 0\in/$, $a\{0_{2i}1_{+},_{1}10=\}1$:
$2n 2n+1 2n-1$
contradiction.

ni $0m0$ ni $1m1$ ne se décompose en blocs de $\{01,10\}$ alignés sur les positions paires.

$\square$

$m$ : $1 0 1 0 1 0$

$0m0$ : $0 1 0 1 0 1 0 0 00 \in/ \{01,10\}$ : impossible

**Figure 11** – Mécanisme de la question 38, illustré pour $n = 3$ et $m = 101010$. Les blocs de $m$ (en
haut) et ceux de $0m0$ (en bas) sont décalés d'une position : la contrainte se propage de gauche à
droite et force $m = 1010\cdot\cdot\cdot10$, si bien que le dernier bloc de $0m0$ (encadré épais) vaut $00$.

**Commentaire du correcteur.** La difficulté est purement d'indices : les blocs de $m$ et ceux
de $0m0$ sont décalés d'une position, et c'est cet emboîtement alterné qui propage la contrainte. Il
faut donc écrire soigneusement $c_{j} = a_{j-1}$ et ne pas travailler « à vue ». Trois points de rigueur : la
propriété propagée doit porter sur les deux lettres $a_{2i}$ et $a_{2i+1}$ (propager seulement $a_{2i} = 1$ ne suffit
pas à enclencher l'étape suivante); la contradiction se produit au dernier bloc, celui d'indice $n$, qui
n'est pas couvert par la récurrence; et le cas dégénéré $n = 0$ mérite sa ligne.

**Question 39**

**Stratégie.** Le mot $\mu(m)$ est concaténation de blocs $\mu(m_{j}) \in \{01,10\}$ alignés sur les positions
paires. Si $\mu(m)$ est un entrelacement, la question 37 y place un facteur $avava$, et l'indication admise
moduiêtmiqmuepepa $\vert$ ai $v$ rr $\vert$ eiteé(s,itleietmsltp'oadniércr,aedlméoondnc'utqenueàel $m\vert$ e $a$ t $v$ tsr $\vert$ eele)os.ntDpqaauniers.clLeetsetsedtepruoaxirsitcoéacsecsuotnrrpeoanbircteeies(nldetefda $a$ acnstoseun $m$ rt eauslotnrasflaiàcgtndeéeussrupdroesleiltasiobfnolosrmcdsee)

$bV bV b$, c'est-à-dire un entrelacement.
**daction.** Notons $m = m_{0}m_{1} \cdot\cdot\cdot m_{q-1}$ et $\mu(m) = \mu(m_{0})\mu(m_{1})\cdot\cdot\cdot\mu(m_{q-1})$. Le bloc $\mu(m_{j}) =$
$m_{j}^{\frac{Ré}{j}}m$ occupe les positions $2j$ et $2j + 1$ de $\mu(m)$; en particulier

$\mu(m)_{2j} = m_{j}$ pour tout $j.$ ( $B$)

Notons aussi que $\mu$ est injective sur les mots de même longueur : par $(B)$, $m$ se reconstruit à partir
de $\mu(m)$ en lisant une lettre sur deux.
Supposons $\mu(m)$ entrelacement. Par la question 37, il contient un facteur $av av a$ avec $a \in \Sigma$,
$v$ faadc $\in$ mte $\Sigma$ iu $s^{\ast}$ er,;s $\vert$ é' $v$ éc $\vert$ crrievistotn $x$ ism $x\mu$ p $a($ a $m$:irl$)$ e;s $=$ ptor $w$ sooi $($ ns $a$ s $av\vert av$ s $v$ o $\vert a$ n $=)$ t $z2$ a $r$ uext$-p$ p $1$ o $=$ asiv $\vert$ te $w$ ioc $\vert$ n $r$ lsa $\geq p$ p, $1$ o $p$.si $+$ Atilo $2$ on $r$ rsed $x$ te $p:$ l $=$ a $+$ p $a4$ r $vr$ em,etsiotèurdeteelselotdntergeum $a$ eêu.mrPe $2$ a $r$ rp,al'priaintidériecq,auetetio $p$ lne.

Cas 1 : $p$ pair, $p = 2q_{0}$. Alors $x$ occupe les positions $2q_{0},...,2q_{0} + 2r - 1$, soit exactement les
blocs d'indices $q_{0},...,q_{0}+r-1$ : $x = \mu(X)$ avec $X = m_{q0} \cdot\cdot\cdot m_{q0+r-1}$, de longueur $r \geq 1$. La seconde
occurrence de $x$ occupe les blocs $q_{0}+r,...,q_{0}+2r-1$, donc $x = \mu(X^{\prime})$ avec $X^{\prime} = m_{q0+r} \cdot\cdot\cdot m_{q0+2r-1}$ ;
par injectivité, $X^{\prime} = X$. Enfin la dernière lettre $a$ est en position $2(q_{0} + 2r)$, paire, donc par $(B)$ :
$a = m_{q0+2r}$. Le mot $m$ contient donc le facteur

$m_{q0} \cdot\cdot\cdot m_{q0+2r} = X X a.$

Par $(B)$ encore, la première lettre de $X$ est $\mu(X)_{0} = x_{0} = a$ : écrivons $X = aV$ . Alors $m$ contient
$XXa = aV aV a$.
Cas 2 : $p$ impair, $p = 2q_{0} + 1.$ La lettre $a$ en position $p$ est la seconde du bloc $q_{0}$, donc $a = m_{q0}$ ;
posons $b = a = m_{q0}$. Le facteur $avava$ occupe les positions $2q_{0} + 1$ à $2q_{0} + 4r + 1$; il s'écrit donc

$av av a = m_{q0} \cdot \mu(N), N := m_{q0+1} \cdot\cdot\cdot m_{q0+2r},$

car les positions $2q_{0} + 2$ à $2q_{0} + 4r + 1$ sont exactement les blocs $q_{0} + 1,...,q_{0} + 2r$ (soit $2r$ blocs,
$4$ d $r$ eulxetctroepsi)esetde $\vert vvaava$ s $\vert$ o $=$ nt $2$ a $($ l $2$ ig $r$ n$-$ ée $1$ s$)$ s $+$ ur $2$ le $=$ s $4$ b $r$ lo.cAs,indsoin $\mu$ c $(Nva)==\mu v(aVv)a$ av $=$ ec $(vVa)=(vma)$ avec $\cdot\cdot\vert\cdot vma\vert = 2r$ d'puanireep:alrets,
$q0+1 q0+r$
$va = \mu(V^{\prime})$ avec $V^{\prime} = m_{q0+r+1} \cdot\cdot\cdot m_{q0+2r}$ d'autre part; par injectivité $V^{\prime} = V$ et

$N = V V, \vert V \vert = r \geq 1.$

De plus $\mu(V ) = va$ se termine par $a$, or le dernier bloc de $\mu(V )$ est $V_{fin}V_{fin}$ : donc $V_{fin} = a$, c'est-à-dire
$V_{fin} = a = b$. Écrivons $V = W b$. Le mot $m$ contient alors

$m_{q0} N = bV V = b(Wb)(Wb) = bW bW b.$

Conclusion. Dans les deux cas, $m$ contient un facteur de la forme $\alpha U \alpha U \alpha$ avec $\alpha \in \Sigma$ et
$U \in \Sigma^{\ast}$. Posons $X_{1} = \alpha U$, $Y_{1} = \alpha$, $Z_{1} = U\alpha$ : ce sont trois facteurs non vides et consécutifs de $m$
( $X_{1}Y_{1}Z_{1} = \alpha U\alpha U\alpha$), et
$X_{1}Y_{1} = \alpha U\alpha = Y_{1}Z_{1}.$

Donc
si $\mu(m)$ est un entrelacement, alors $m$ en est un.
$\square$

$a$
$x = \mu(X) x = \mu(X)$

cas $p$ pair $m$ contient $X X a = aV aV a$

$va = \mu(V ) va = \mu(V )$

cas $p$ impair $m$ contient $bV V = bW bW b$

$a = mq_{0}$

**F** spoa **i** n **g** irt **u**:l **r** el **e** sesb **1** dl **2** oecu–sxQ $\mu$ cu $($ o $m$ eps $i_{j}$ te$)$ iso,ndael3ig9 $a$ n $v$ (éis(llcusausstrr $p$ éleepsapiporou)sroitu $r$ io $=$ dnes $2v$,p $a$ asoi(ricetas $\vert$.s $v$ C $\vert p=$ oimm $3$ mp).aeiLr $\vert$)e $v$ st $\vert$ opemastibreeimsntdpeeaxicra,acs $\vert$ te $a$ es $v$ m $\vert$ een $=$ ncta $\vert$ ds $v$ ur $a$ ér $\vert$ eds $=$ eesn $2$ b $r$ gloreacssst

entiers, et l'injectivité de $\mu$ permet de les relever en facteurs de $m$.

**Commentaire du correcteur.** C'est la question la plus technique de la partie, et tout y repose
sds'uearldiugénnpeearrqatuit(elssetusiroonluedsbelbielporacrrsie.tvéDie:enustaxnàrsénlfl'eienxtdreaiscitaàetriaovqnouiared:lmadiimssetoin(i $\vert$ tg $v$ iué $\vert$ eidrmulpepasridro)eb,ul $\vert$ èx $a$ m $v$ c $\vert$ ea)ps,oseuetlrorjnauistltaiêfipterarerilit'miénpdjeaecirtlaievtpitroéiseidnteion $\mu$ ne

(lecture d'une lettre sur deux, $(B)$) avant de « relever » un facteur de $\mu(m)$ en un facteur de $m$.
On notera que dans le cas dégénéré $r = 1$ le facteur obtenu est $\alpha\alpha\alpha$, un cube — cohérent avec la
question 36.

**Question 40**

**Stratégie.** Récurrence directe : $T_{n+1} = \mu(T_{n})$ (question 28), et la question 39 dit que $\mu$ ne peut
pas « créer » d'entrelacement à partir d'un mot qui n'en est pas un. L'initialisation est un contrôle
de longueur.
**Rédaction.** Montrons par récurrence sur $n \in \mathbb{N}$ que $T_{n}$ n'est pas un entrelacement.

Initialisation. $T_{0} = 0$ est de longueur $1$. Or un entrelacement contient un facteur $xyz$ avec $x$, $y$,
$z$ non vides, donc de longueur $\geq 3$ : un mot de longueur $< 3$ ne peut pas être un entrelacement.
Donc $T_{0}$ n'en est pas un. (De même $T_{1} = 01$, de longueur $2$.)
Hérédité. Supposons que $T_{n}$ ne soit pas un entrelacement. D'après la question 28, $T_{n+1} = u_{n+1} =$
$\mu(u_{n}) = \mu(T_{n})$. Si $T_{n+1} = \mu(T_{n})$ était un entrelacement, la question 39 (appliquée à $m = T_{n}$)
donnerait que $T_{n}$ en est un : contradiction. Donc $T_{n+1}$ n'est pas un entrelacement.

$\forall n \in \mathbb{N}, T_{n}$ n'est pas un entrelacement.

Contrôle. Le programme de la question 35, exécuté sur les mots $T_{0},...,T_{9}$ (jusqu'à $512$ lettres),
ne trouve aucun entrelacement — conformément au résultat. $\square$

**Commentaire du correcteur.** La récurrence est courte, mais elle n'a de sens qu'au prix de
deux résultats antérieurs qu'il faut citer explicitement : $T_{n+1} = \mu(T_{n})$ (question 28, sans quoi la
question 39 ne s'applique à rien) et la contraposée de la question 39. L'initialisation ne doit pas être
bâclée : l'argument est un argument de longueur, et il faut avoir remarqué qu'un entrelacement a au
moins trois lettres — ce qui découle de « $x$, $y$, $z$ non vides » dans la définition 6.

**Question 41**

**Stratégie.** Contraposée de la question 36, combinée à la question 40.
**Rédaction.** Soit $n \in \mathbb{N}$. Supposons par l'absurde que $T_{n}$ contienne un facteur cube $w.w.w$ avec
$w$ non vide. D'après la question 36, $T_{n}$ serait alors un entrelacement, ce que la question 40 exclut.
Donc
$\forall n \in \mathbb{N}, T_{n}$ ne contient aucun cube.

Par passage à la limite (les $T_{n}$ sont préfixes les uns des autres et tout facteur du mot infini $T$ est
facteur d'un $T_{n}$ pour $n$ assez grand), l'énoncé admet alors que $T$ n'est pas un entrelacement et ne
contient donc pas de cube.
Contrôle. Une recherche exhaustive de cubes dans $T_{0},...,T_{9}$ n'en trouve aucun, tandis que
$T_{3} = 01101001$ contient bien des carrés — le carré $11$ en positions $1$– $2$, et le carré $(10)(10) = 1010$
en positions $2$– $5$ — ce qui est cohérent avec la question 30, qui interdit à tout mot binaire de plus
de trois lettres d'échapper aux carrés. $\square$

**Commentaire du correcteur.** Le raisonnement complet est une chaîne de contraposées : sans
cube $\Leftarrow$ sans entrelacement (Q36), sans entrelacement par récurrence (Q40), récurrence permise par
la stabilité de la propriété sous $\mu$ (Q39). C'est le fil directeur annoncé en tête de copie : on démontre
une propriété plus forte que celle visée, précisément parce qu'elle est stable par le morphisme, alors
que « sans cube » ne l'est pas de façon évidente. Erreur à ne pas commettre en conclusion : $T$ est
sans cube mais pas sans carré — la question 30 interdit à tout mot binaire de plus de trois lettres
de l'être.

**FIN**
