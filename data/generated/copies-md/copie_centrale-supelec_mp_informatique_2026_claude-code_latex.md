# Copie — Option Informatique

Concours Centrale-Supélec, session 2026 — filière MP
Coloriages

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et des programmes officiels
d'option informatique MPSI/MP (arrêté 2021) : c'est une copie IA, pas un corrigé officiel. Les blocs
« Commentaire du correcteur » signalent les pièges intrinsèques de chaque question — hypothèses
oubliées, cas dégénérés, erreurs de programmation classiques — et n'attribuent aucune statistique
ni aucune remarque à un jury.

**Thème et fil directeur.** Le sujet porte un titre unique, « Coloriages », et deux objets à colorier.
La partie A colorie du texte : l'analyse lexicale d'un source OCaml, c'est-à-dire le découpage d'une
liste de caractères en lexèmes par un automate fini déterministe, avec le rappel — via le langage des
mots bien parenthésés — que l'automate fini ne sait pas compter. La partie B colorie des graphes
: bicoloration (caractérisée par l'absence de cycle impair, puis calculée par recherche exhaustive,
puis par un parcours en largeur linéaire), 3-coloration par retour sur trace, enfin graphes planaires,
formule d'Euler et théorème des cinq couleurs.
Le fil directeur est un contraste de coût. Un même problème de coloration passe du linéaire
( $k = 2$, où la contrainte se propage de proche en proche et détermine tout) à l'exponentiel ( $k = 3$,
où il faut essayer), et la planarité — une contrainte purement géométrique — redonne du linéaire
pour $k = 2$ et garantit gratuitement $k = 5$.

**Carte stratégique.** Aucun barème n'est communiqué par l'énoncé ; les remarques ci-dessous
portent sur la seule structure du sujet.
• **Découplage maximal.** L'énoncé le dit deux fois : la partie A et la partie B sont totalement
indépendantes, les sous-parties de B sont « largement indépendantes », et toute fonction demandée
peut être réutilisée même non traitée. Sauter un bloc ne coûte donc que ce bloc. En particulier
I.3 (structure de file, Q16 à Q21) et III.1 (formule d'Euler, Q31 à Q36) ne dépendent d'aucun
code antérieur : ce sont deux blocs autonomes.
• **Trois blocs de nature très différente.** Les questions de programmation (Q12 à Q14, Q17,
Q22, Q28, Q29) sont courtes et se rédigent vite ; les questions de complexité (Q6, Q15, Q19 à
Q21, Q24, Q30) demandent une phrase de justification et non un simple ordre de grandeur asséné
; les questions de preuve (Q7, Q9 à Q11, Q18, Q23, Q25, Q31 à Q36, Q40 à Q43) sont celles où
le raisonnement doit être écrit en entier.
• **Les questions les plus exigeantes** sont Q11 (récurrence sur le nombre d'arêtes, avec un cas
de figure à ne pas oublier), Q25 (correction de `bicol` : il faut deux énoncés, un pour chaque
valeur renvoyée), Q32-Q33 (formule d'Euler, où l'ingrédient géométrique doit être identifié et non
escamoté) et Q41-Q43 (échanges de couleurs le long d'une chaîne de Kempe). Elles se traitent
après avoir sécurisé le reste.
• **Contraintes formelles à respecter** : programmation exclusivement en OCaml ; modules
`Queue` et `Stack` interdits dans toute la partie I.3 ; en partie III, « tout dessin visant à illustrer
l'argumentation sera valorisé » — c'est une invitation explicite à dessiner.

## Partie A — Exercice : coloration syntaxique
### Q1

**Stratégie.** Le langage est décrit par une disjonction de deux cas : le mot $0$ d'une part, les mots
commençant par $1$ d'autre part. On traduit littéralement cette disjonction avec les trois opérations
régulières du programme (union notée $\vert$, concaténation par juxtaposition, étoile de Kleene).
**Rédaction.** Sur $\Sigma = \{0,1\}$, une écriture binaire d'entier est soit le mot $0$, soit un mot
commençant par $1$ suivi d'une suite quelconque (éventuellement vide) de $0$ et de $1$. D'où l'expression
régulière
$\ast$
$\frac{e = 0 \vert 1(0\vert1)}{\{0,1\}^{\ast}\}, c'est-à-d}$

eSnatideérnsontaattuiornelse.st bien $\{0\} \cup \{1w \vert w \in$ ire l'ensemble des écritures binaires de $\square$ s

douénbo **C** lite **o** el **m** etom **m** uso **e** t **n** le $0$ **t** s, **a** s **i** m **r** e **e** uolt **d** sm, **u** odto **c** an **o** ut **r** t **r** $0$ o **e** $1$ r **c** i $0$ s **t** $1$ é **e**, **u** àq **r** cu**.** oimDnm'eeuesxtncpeerarrsepuuarrnse $0$ s.éycLmreiéttmurrioeqtunveoisdrmegu $\epsilon$ aelntisteéeendto;.itéÉcprcairrsierneo $1$ n $\left(00$ p $\vert\vert11$ lu $\right)^{\ast \ast}$ s attoopuupttarcctooeuunrrirtt

au langage : c'est le cas ici, les deux membres de l'union produisant des mots de longueur $\geq 1$.
### Q2

**Stratégie.** On construit directement un automate déterministe complet à partir de l'expression de
**Q1** : un état initial, un état acceptant pour le mot $0$ (qui ne doit accepter aucune suite), un état
acceptant pour les mots commençant par $1$ (stable par lecture de tout chiffre), et un état puits pour
compléter.
**Rédaction.** On pose $\mathcal{A} = (\{q_{i},q_{z},q_{u},q_{p}\},\Sigma,q_{i},\{q_{z},q_{u}\},\delta)$ avec

$\delta(q_{i},0) = q_{z}, \delta(q_{i},1) = q_{u}, \delta(q_{z},0) = \delta(q_{z},1) = q_{p},$
$\delta(q_{u},0) = \delta(q_{u},1) = q_{u}, \delta(q_{p},0) = \delta(q_{p},1) = q_{p}.$

$0,1$
$qz qp 0,1$
$0$

$q_{i}$

$1$
$qu 0,1$

Fdoiguubrleem1e:nAt ucetrocmléast,e $q$ fineistdléeteprumitisn.iste complet reconnaissant $0\vert1(0\vert1)^{\ast}$ ; les états acceptants sont

$p$

Correction. L'automate est déterministe (une transition par état et par lettre) et complet. Un
calcul immédiat donne : $\delta^{\ast}(q_{i},\epsilon) = q_{i}$ non acceptant ; $\delta^{\ast}(q_{i},0) = q_{z}$ acceptant ; $\delta^{\ast}(q_{i},0w) = q_{p}$
non acceptant pour $w /= \epsilon$ ; $\delta^{\ast}(q_{i},1w) = q_{u}$ acceptant pour tout $w$. Le langage reconnu est donc
exactement la dénotation de $e$.
Passage à la base 10. Il suffit de changer d'alphabet et de dupliquer les transitions : on prend
$\Sigma_{10} = \{0,1,...,9\}$ et

$\delta(q_{i},0) = q_{z}, \delta(q_{i},d) = q_{u} (1 \leq d \leq 9),$
$\delta(q_{u},d) = q_{u}, \delta(q_{z},d) = q_{p}, \delta(q_{p},d) = q_{p} (0 \leq d \leq 9).$

La structure (quatre états, mêmes états acceptants) est inchangée : seule l'étiquette « $1$ » de
Lla'etxrparnessistiioonn r $qé_{i}$ gu $\rightarrow$ lièr $qe_{u}$ cdoervreiesnpton«da $1$ n$,$ t $2$ e$,.$ e$.$ s$.$ t$,09\vert$ » $(1\vert$ e $2$ t $\vert\cdot$ le $\cdot$ s $\cdot\vert9$ ét$)$ i $($ q $0$ u $\vert1$ e $\vert$ t $\cdot$ te $\cdot$ s $\cdot\vert9$ «$)_{\ast}0$.$,1$ » deviennent « $0,1,...,9$ ».

**Commentaire du correcteur.** Le piège est l'automate à deux états qui accepte $0101$ : il
faut un état $q_{z}$ sans boucle, et donc un puits pour rester complet. Si l'on autorise un automate
déterministe incomplet, on peut supprimer $q_{p}$ et les transitions qui y mènent — il faut alors le dire,
car la définition du programme demande d'exhiber explicitement l'automate émondé ou complet que
l'on manipule.
### Q3

**Stratégie.** Sur la figure 1, l'état $1$ est initial (flèche entrante) et l'état $4$ est acceptant (flèche
mdsoéorrttoauenlsteter)dlao;nlcecosnadsctecrueupxcttépioosnritedetnestsepuuanlreetmibeeson,utoclsne'idléétccioqrnuitteitel'énuetn $\Sigma$ ilqe,ufeeatcitnleefuocrrhm `l` ea `e` mt `t` ii.onnP $1$ ou $\rightarrow$ utirled $2$:é $\rightarrow$ tlearm $3$ loi $\rightarrow$ nngisu $4$ eerué,rppedlluuletôp `l` tl `e` uq `t` su.leoUndnge

suffixe du préfixe déjà lu qui soit un préfixe de `let`.
**Rédaction.** Langage reconnu. Un calcul acceptant de $\mathcal{A}_{l}$ part de $1$, y reste un certain temps
grâce à la boucle $\Sigma$, lit `l`, `e`, `t`, puis reste en $4$ grâce à la boucle $\Sigma$. Un mot $u$ est donc accepté si et
seulement s'il s'écrit $u = x$ `let` $y$ avec $x,y \in \Sigma^{\ast}$ :

$L(\mathcal{A}_{l}) = \Sigma^{\ast}$ `let` $\Sigma^{\ast} = \{u \in \Sigma^{\ast} \vert$ `let` est un facteur de $u\}$

Automate déterministe. On note $\Sigma$ l'alphabet des caractères, qui contient `l`, `e`, `t`. On pose
$\mathcal{D} = (\{p_{0},p_{1},p_{2},p_{3}\},\Sigma,p_{0},\{p_{3}\},\delta)$ où l'état $p_{k}$ signifie « le plus long suffixe du mot déjà lu qui soit
un préfixe de `let` est de longueur $k$ », l'état $p_{3}$ étant absorbant (une fois `let` rencontré, le mot est
accepté quoi qu'il arrive ensuite) :

$\delta(p_{0},$ `l`$) = p_{1}, \delta(p_{0},c) = p_{0} (c /=$ `l`$),$
$\delta(p_{1},$ `e`$) = p_{2}, \delta(p_{1},$ `l`$) = p_{1}, \delta(p_{1},c) = p_{0} (c \in/ \{$ `l`$,$ `e` $\}),$
$\delta(p_{2},$ `t`$) = p_{3}, \delta(p_{2},$ `l`$) = p_{1}, \delta(p_{2},c) = p_{0} (c \in/ \{$ `l`$,$ `t` $\}),$
$\delta(p_{3},c) = p_{3} (c \in \Sigma).$

$\Sigma \backslash \{$ `l` $\}$ `l` $\Sigma$

$p_{0}$ `l` $p_{1}$ `e` $p_{2}$ `t` $p_{3}$

$\Sigma \backslash \{$ `l`$,$ `e` $\}$ `l`

$\Sigma \backslash \{$ `l`$,$ `t` $\}$

Figure 2: Automate déterministe complet reconnaissant $\Sigma^{\ast}$ `let` $\Sigma^{\ast}$. L'état $p_{k}$ mémorise la longueur
$k$ du plus long suffixe lu qui soit préfixe de `let`.

Correction. Notons $f(u)$ la longueur du plus long suffixe de $u$ qui soit un préfixe de `let`, tant que
p `l` (s `e` au `t` sffifnax'ceetse `l` tu)prlaadselfeac $u$ ct,tueeruter $\delta$ d $d^{\ast}$ ee $(p$ `l` $u_{0}$.r$,$ e $u$ Od$)$ on $=$ nvné $p$ e $r_{3}$ ilfiedeèsupsffiaqruxreeéc `ll` u, `e` r `t` dreelnp'ecuseits.s $p$ uLr'h( $\vert u$ séu $\vert$ rffiéqduxieteé $\delta l^{\ast}$ s `e` $($ e) $pl^{0}$ lia$,$ t $u$ ls$)$ euc $=$ rtul $p$ e $r^{f}$ s $e^{(u}$ td $r^{)}$ eoti `l` asndctaoqsnun:eed `l` lee `e` p `t` suuniffis'ex $p$ s $e_{1}$ t

$2$
`l`, et toute autre lettre qui ne prolonge pas le motif ramène au suffixe vide. Le mot est accepté si et
seulement si l'on atteint $p_{3}$, c'est-à-dire si et seulement si `let` est facteur de $u$. $\square$

**Commentaire du correcteur.** La détermination par la construction des parties est
évidemment acceptable : les parties accessibles sont $\{1\}$, $\{1,2\}$, $\{1,3\}$ puis toutes celles contenant

$4$, qui sont toutes acceptantes et que l'on peut fusionner — on retrouve exactement $\mathcal{D}$. L'erreur
`l l`
croelùansvlseeiqrmruaoeittiefesnt« d $p$ re$'_{0}$ oduaépbmrliaèesrrr `l` ela `e` » $\cdot$ `l` tàrraeln'fisunistteiéorrnaieitu $pr^{2}$ àd$-$ t$-$'ou $\rightarrow$ rnt.e $p$ T $t^{1}$ eo(nuetjtaotu $p$ i $v^{1}$ rse$-$ t$-$ a $\rightarrow$ evsotre $p$ t $r^{1}$ é)seo.:nsauurtolemmatoetd `l` é `e` t `l` e `e` rm `t` iunnistaeustuomr uantemqouti
### Q4

**Stratégie.** On montre que chacune des huit familles de lexèmes forme un langage régulier, puis
on invoque la stabilité de la classe des langages réguliers par union finie et le théorème de Kleene,
qui garantit l'existence d'un automate ; la déterminisation fournit enfin l'automate déterministe
demandé.
**Rédaction.** Notons $\Gamma = \{$ `a`$,...,$ `z` $\}$ et $C = \{$ `0`$,...,$ `9` $\}$. Les huit langages de lexèmes sont :
• $L_{let} = \{$ `let` $\}$, $L_{in} = \{$ `in` $\}$, $L_{(} = \{$ `(` $\}$, $L_{)} = \{$`)` $\}$, $L_{+} = \{$ `+` $\}$, $L_{=} = \{$ `=` $\}$ : langages finis, donc
réguliers (chacun est dénoté par la concaténation des lettres du mot, et une union finie de tels
mots) ;
•• $L$ e $Ls_{v}^{i}t_{ar}^{nt}$ fid $=$ néin $M$ doot $\backslash$ né $\{$ cp `l` r `e` aé `t` rg$,$ u `0i` l $\vert$ `n` ie $(\}$ r `1` o $\vert$; $\cdot$ ùl $\cdot$ a $M\cdot\vert$ c `9` le$)$ a $($ ss `0` ts $\vert$ ed $\cdot$ éd $\cdot$ ne $\cdot$ os $\vert$ `9` tlé$)a^{\ast}$ pn,agdraog $($ n `a` ecs $\vert\cdot$ rr $\cdot$ ée $\cdot$ gc $\vert$ uo `z` nl$)$ i $($ ne `a` ra $\vert$ i; $\cdot$ ss $\cdot$ a $\cdot$ b $\vert$ `z` le$)^{\ast}$ s.eLsteslatanbglaegpea $M$ r ceosmt rpélgémuleienrt;ai $\{$ r `l` e `e` e `t` t$,$ `i` p `n` a $\}$ r

intersection finie (théorème du cours), donc $L_{var} = M \cap \{$ `let`$,$ `in` $\}$ est régulier.

L'ensemble des lexèmes est l'union de ces huit langages ; la classe des langages réguliers étant stable
par union finie, cet ensemble est régulier. Par le théorème de Kleene, il est reconnu par un automate
fini (par exemple l'automate de Glushkov d'une expression régulière le dénotant), et tout automate
fini non déterministe se déterminise (construction des parties). Il existe donc un automate fini
déterministe reconnaissant l'ensemble des lexèmes du type `token`. $\square$

**Commentaire du correcteur.** Le point technique est $L_{var}$ : « une suite de caractères
en minuscule autre que les mots clés » est une différence ensembliste, et c'est la stabilité par
complémentaire — qui n'a rien d'évident et qui, elle, exige un automate déterministe et complet
dont on échange états acceptants et non acceptants — qui la donne. Répondre « c'est régulier, c'est
évident » sans nommer les propriétés de stabilité utilisées, c'est répondre à côté d'une question dont
l'énoncé demande justement de « justifier ». Second point : la déterminisation fusionne des états
acceptants provenant de familles différentes (après `let`, on est à la fois sur un mot clé et sur un nom
de variable) ; c'est précisément pourquoi l'énoncé fixe ensuite une priorité entre constructeurs.
### Q5

**Stratégie.** L'automate doit à la fois reconnaître les trois familles et les distinguer : on prend l'arbre
des préfixes de `let` et `in`, on ajoute un état $V$ absorbant pour « nom de variable », et on marque
chaque état acceptant du constructeur qui lui correspond. Tous les mots de $\Gamma^{+}$ sont acceptés (un
mot de minuscules est soit un mot clé, soit un nom de variable) : seul l'état initial est non acceptant.
**Rédaction.** Sur $\Gamma = \{$ `a`$,...,$ `z` $\}$, on pose $\mathcal{L} = (Q,\Gamma,q_{0},F,\delta)$ avec $Q = \{q_{0},q_{l},q_{le},q_{let},q_{i},q_{in},V \}$,
$F = Q \backslash \{q_{0}\}$ et

$\delta(q_{0},$ `l`$) = q_{l}, \delta(q_{0},$ `i`$) = q_{i}, \delta(q_{0},c) = V (c \in/ \{$ `l`$,$ `i` $\}),$
$\delta(q_{l},$ `e`$) = q_{le}, \delta(q_{le},$ `t`$) = q_{let}, \delta(q_{i},$ `n`$) = q_{in},$

et toute transition non listée mène à $V$ , l'état $V$ étant absorbant ( $\delta(V,c) = V$ pour tout $c \in \Gamma$). Les
constructeurs associés aux états acceptants sont :

$q_{let} \mapsto$ `Let`$, q_{in} \mapsto$ `In`$, q_{l}, q_{le}, q_{i}, V \mapsto$ `Var`$.$

$q_{l}$ `e` $q_{le}$ `t` $q_{let}$

`l`

$\Gamma \backslash \{$ `l`$,$ `i` $\}$
$q0 V$

`i Let` : $q_{let}$
$\Gamma$
$q_{i} q_{in}$ `In` : $q_{in}$
`n Var` : $q_{l},q_{le},q_{i},V$

Figure 3: Automate déterministe des mots clés `let`, `in` et des noms de variables. Toute transition
non dessinée mène à l'état absorbant $V$ . Seul $q_{0}$ est non acceptant ; le constructeur de token associé
à chaque état acceptant est rappelé à droite.

Correction. L'automate est déterministe et complet par construction. Un mot $u \in \Gamma^{+}$ mène en
$q_{let}$ si et seulement si $u =$ `let`, en $q_{in}$ si et seulement si $u =$ `in`, et dans un autre état acceptant
sinon : il reconnaît donc $\Gamma^{+}$ tout entier, en séparant les deux mots clés du reste, qui est exactement
l'ensemble des noms de variables. $\square$

**Commentaire du correcteur.** Trois écueils. (i) Oublier que `l`, `le`, `i` sont eux-mêmes des
noms de variables légitimes : ces états doivent être acceptants, étiquetés `Var`. (ii) Oublier que
`lets` ou `ink` sont des variables : $q_{let}$ et $q_{in}$ doivent envoyer sur $V$ , pas sur un puits. (iii) Ne pas
répondre à la question réellement posée, qui est d'indiquer le constructeur associé à chaque état final
— un automate sans étiquetage laisse la moitié de la question sans réponse. La règle de priorité
de l'énoncé (mot clé avant variable) est ici automatiquement respectée, puisque $q_{let}$ et $q_{in}$ sont des
états distincts de $V$ .
### Q6

**Stratégie.** On compte séparément le nombre de transitions effectuées et le coût de construction des
tokens. Le point clé est que le caractère qui provoque l'échec est relu une fois — et une seule — au
début du lexème suivant : chaque caractère est donc lu au plus deux fois.
**Rédaction.** Soit $n$ la longueur de la liste de caractères et $k$ le nombre de lexèmes reconnus.
Notons $p_{1} < p_{2} < \cdot\cdot\cdot < p_{k+1}$ les positions de départ des lectures successives ( $p_{1} = 0$, $p_{k+1} = n$ à
un caractère près) : la $j$-ième lecture parcourt les caractères de $p_{j}$ à $p_{j+1}$ inclus, soit $p_{j+1} - p_{j} + 1$
caractères. Le nombre total de transitions est donc
$\sum_{j=1}^{k}\bigl(p_{j+1} - p_{j} + 1\bigr) = (p_{k+1} - p_{1}) + k \leq n + k \leq 2n,$

puisque chaque lexème contient au moins un caractère, donc $k \leq n$. Chaque transition coûte $O(1)$
(lecture de la table de transition, indexée par l'état et le caractère, sur un alphabet fixé), et le
passage au caractère suivant dans une liste OCaml est en $O(1)$.
Reste la construction des tokens : un `Var` demande de reconstituer une chaîne à partir des
caractères lus, et un `Int` de calculer un entier, tous deux en temps proportionnel à la longueur du
lexème. La somme des longueurs des lexèmes est majorée par $n$, donc ce coût total est $O(n)$. Enfin,
en empilant les tokens en tête d'une liste puis en renversant celle-ci une seule fois à la fin ( `List.rev`,
en $O(k)$), l'accumulation coûte $O(n)$. Au total :

la phase d'analyse lexicale est en $\Theta(n)$ (linéaire en le nombre de caractères).

$\square$

**Commentaire du correcteur.** Le piège de programmation est ici plus dangereux que le piège
de comptage : accumuler les tokens avec l'opérateur `@` ( `liste @ [t]`) coûte $O(k)$ à chaque ajout,

soit $O(n^{2})$ au total — le programme rappelle explicitement que la complexité de `@` est au programme.
Autre erreur fréquente : annoncer $O(n)$ sans justifier que le caractère fautif n'est relu qu'une fois,
ce qui est exactement le point non trivial du mécanisme décrit par l'énoncé.
### Q7

**Stratégie.** Le langage impose une égalité entre deux compteurs non bornés : c'est la situation type
qduuilfeomrcmeeledefalc'téetuoirlep.oOmnpéapàpnliequceoncteelnuiir-cqiuàeudnesmpoatrbenietnhècsheosisoiu, vernanextepsl.oitant la contrainte $\vert xy\vert \leq n$

**Rédaction.** Raisonnons par l'absurde et supposons $L$ régulier. Il est alors reconnu par un
a $\vert u$ u $\vert$ t $\geq$ om $n$ a,teil fiexniistdeét $x$ e$,$ r $y$ m$,$ i $z$ nitsetles àqu $n$ e états, et le lemme de l'étoile s'applique : pour tout $u \in L$ tel que

$u = xyz, \vert xy\vert \leq n, y /= \epsilon, xy^{\ast} z \subseteq L.$

C $\vert$ e $u$ sht $\vert$ o $=$ uisni $2$ s $n$ psor $\geq$ énfis $n$ x $u$ e. Sd $=$ oei `(` t $(^{n}u_{n}$`)` $=:^{n}$ l.e $x$ s $y$ O $z$ mnuontaseb $x$ dieéencto $u$ m $y$ pn $\in$ oes $L$ sitoi(noitlnfcdooornmntniéeésnetqpu $n$ aerpdlaeerlepenamtrhmenèest.ehsèCsooeusmvomruaevnrt $\vert$ a $x$ esn $y$ t $\vert$ ee $\leq$ ts. $nn$ C,foelemrmfmaacentte $y$ eus$/=$ r) $x$ e $\epsilon y$ t,

il existe $m \geq 1$ tel que $y = (^{m}$, et $m \leq n$.
Prenons alors $k = 0$ : le lemme donne $xz \in L$. Or $xz = (^{n-m} )^{n}$, qui contient $n-m$ parenthèses
ouvrantes et $n$ fermantes. Comme $m \geq 1$, on a $n - m /= n$, donc $xz \in/ L$ : contradiction.

$L = \{x \in \Sigma^{\ast} \vert \vert x\vert_{(} = \vert x\vert_{)}\}$ n'est pas un langage régulier.

$\square$

**Commentaire du correcteur.** Trois exigences de rédaction, et ce sont elles qui font la
différence sur une copie. (i) Le mot témoin doit dépendre de $n$ : choisir $(^{10})^{10}$ ne démontre rien,
pcc'lueaisustsqeueelll'eal,regelutemmeemlnlete stneoeumlseb',aepq(puleliiqfgauacertaequnurt'iat `(` u`)` qxuseme po $y$ otsmndepeecolsoannntgiseunqetuuirptta $\geq$ esr $n$ d $L$ e.).p((iaiir)iie)nIltLhfeaèsuleetmfeemxrpmelodainetteler'ét $\vert$; $x$ o $y$ isla $\vert$ en $\leq$ esstc $n$ eutn—tee

condition nécessaire de régularité : on ne peut l'utiliser que par contraposée, jamais pour prouver
qu'un langage est régulier.
### Q8

**Stratégie.** Le bon parenthésage d'une liste de tokens ne dépend que des `Lpar` et `Rpar`. Comme il
n'y a qu'un seul type de parenthèses, la pile qui servirait dans le cas général se réduit à sa hauteur
: un simple compteur entier suffit.
**Rédaction.** On parcourt la liste de tokens une seule fois, de gauche à droite, en maintenant un
compteur entier $c$ initialisé à $0$ (c'est le nombre de parenthèses ouvertes et non encore fermées) :
• à la lecture de `Lpar`, on incrémente $c$ ;
• à la lecture de `Rpar`, on décrémente $c$ ; si $c$ devient strictement négatif, on s'arrête immédiatement
: le code n'est pas bien parenthésé (une parenthèse fermante n'a pas d'ouvrante correspondante) ;
• tout autre token est ignoré.

À la fin du parcours, le code est bien parenthésé si et seulement si $c = 0$ (sinon il reste des parenthèses
ouvertes).
Correction. Notons $c_{j}$ la valeur du compteur après $j$ tokens. Par récurrence, $c_{j}$ est la différence
entre le nombre de `Lpar` et le nombre de `Rpar` parmi les $j$ premiers. Un mot de parenthèses est bien
parenthésé si et seulement si toutes ses différences partielles sont positives ou nulles et sa différence
totale est nulle : c'est exactement ce que teste l'algorithme.

Complexité. Une seule passe, un travail en $O(1)$ par token (un test de motif, une incrémentation)
: le coût est $\Theta(m)$ où $m$ est le nombre de tokens, donc linéaire.
Vérification sur les exemples de l'énoncé. Sur `[Int 3; Lpar; Equal; Rpar]`, le compteur vaut
$0,0,1,1,0$ : jamais négatif et nul à la fin, le code est bien parenthésé. Sur `[Lpar; Int 2; Add;`
`Int 3; Rpar; Rpar; Lpar]`, il vaut $0,1,1,1,1,0,-1$ : il devient négatif au sixième token, le code
est rejeté. $\square$

**Commentaire du correcteur.** Il ne faut surtout pas se contenter du test final $c = 0$ : la liste
`[Rpar; Lpar]` donne $c = 0$ à la fin alors qu'elle est mal parenthésée. Le test de négativité en cours
de route est la moitié de la réponse. On peut aussi employer une pile (empiler à `Lpar`, dépiler à `Rpar`,
échouer si la pile est vide) — c'est d'ailleurs la solution obligatoire dès qu'il y a plusieurs sortes de
délimiteurs, car il faut alors vérifier l'appariement des types. Enfin, il n'y a aucune contradiction avec
**Q7** : le compteur prend une infinité de valeurs, ce n'est pas une mémoire finie, et aucun automate
fini ne peut le simuler.
## Partie B — Problème : coloration de graphes

I.1 — Graphes bipartis

**Q9**

**Stratégie.** Les deux notions sont deux lectures du même objet : la partition en deux classes d'un
côté, la fonction à deux valeurs de l'autre. On démontre l'équivalence par double implication, en
construisant explicitement l'un des objets à partir de l'autre.
**Rédaction.** Rappelons la définition : $G = (S,A)$ est biparti s'il existe une partition $S = S_{0}\sqcup S_{1}$
telle que toute arête de $A$ ait une extrémité dans $S_{0}$ et l'autre dans $S_{1}$.
et $S(\Rightarrow=)$ S $cu_{-}p_{1}$ p $(\{$ o $1$ so $\}$ n$)$.s $G$ Ce $2$ s-cdoelourxabelneseetmsboliets $c$ s$:$ o $S$ nt $\rightarrow$ di $\{$ sj $0$ o$,$ i $1$ n $\}$ tsuente d $2$-ecorléournaitoionn $S$ va:lidce'e.sPt ousnoensp $S$ a $r_{0}$ t $=$ itio $cn^{-1}$ d $(\{$ e $0S\})$.

$1$
Soit $\{u,v\} \in A$ ; la validité donne $c(u) /= c(v)$, et comme $c$ est à valeurs dans $\{0,1\}$, l'un des deux
sommets est dans $S_{0}$ et l'autre dans $S_{1}$. Donc $G$ est biparti.
e $\left[0$ t$,c1\left(\right]\Leftarrow u$,$)$ c$)$' $=$ eSsu $1$ tpdspioon $u$ sco $\in$ nusn $SGe_{1} 2$:b-ic $c$ poaelorsttria,btdiioeennp.daSérofitiinttiioe $\{$ n $u$ ($,$ l $S$ a $v\}=$ pa $\in S$ rt $A^{0}$ it $\sqcup$ i:o $S$ n $p^{1}$ a.ersDthéydfipinsojitoshsinoètsnees e $uc$ t$:$ ert $S$ ec $v\rightarrow$ onuev $\mathbb{N}$ rseopna $S$ tr)p $c$ e $($ at $u$ s$)$ àd $=$ avna $0$ lsesuliar $u$ smd $\in$ êam $S$ n $e^{0}$ s

classe, donc $c(u) /= c(v)$. La $2$-coloration est valide.

$G$ est $2$-colorable $\Leftarrow\Rightarrow G$ est biparti.

$\square$

**Commentaire du correcteur.** La question est facile mais se rate en n'écrivant qu'un seul sens,
ou en oubliant de vérifier que la construction proposée est bien une partition (pour $\Rightarrow$) ou bien une
application (pour $\Leftarrow$). Un point de convention à signaler : on autorise ici une classe vide, sans quoi
un graphe sans arête ne serait pas biparti alors qu'il est trivialement $2$-colorable ; c'est la convention
usuelle.

**Q10**

**Stratégie.** Le long d'un cycle, deux sommets consécutifs sont adjacents ; avec seulement deux
couleurs, la couleur est donc entièrement déterminée par la parité du rang. Faire le tour complet
impose alors une condition de parité sur la longueur.
**Rédaction.** Supposons que $G$ contienne un cycle $s_{0},s_{1},...,s_{p} = s_{0}$ de longueur $p$ impaire
( $p \geq 3$), et supposons par l'absurde que $G$ admette une $2$-coloration valide $c : S \rightarrow \{0,1\}$.

$0$ etP $1$ o,ucretlaouétqu $i$ i $\in$ va $\left[$ u $0$ t$,p$ à$-c(s1\right]$, $\{)s=_{i},s1_{i+}-_{1}\}c(\in s A)$,,sdooitn $c$ c $(cs(s_{i}\right)/=\equiv cc\left(ss_{i+})_{1}+)$ ; $1$ c $($ o $m$ m $o$ m $d$ e $2c)$.ne prend que les valeurs
$i+1 i i+1 i$
Une récurrence immédiate sur $i$ donne alors

$c(s_{i}) \equiv c(s_{0}) + i (mod 2) (0 \leq i \leq p).$

En $i = p$ : $c(s_{p}) \equiv c(s_{0}) + p (mod 2)$. Or $s_{p} = s_{0}$, donc $c(s_{p}) = c(s_{0})$, d'où $p \equiv 0 (mod 2)$ : $p$ est
pair, ce qui contredit l'hypothèse.

Un graphe contenant un cycle impair n'est pas $2$-colorable.

$\square$

**Commentaire du correcteur.** La rédaction doit passer par la récurrence : « les couleurs
alternent, donc il faut un nombre pair d'arêtes » est l'idée juste, mais l'argument n'est complet
que si l'on écrit la relation $c(s_{i}) \equiv c(s_{0}) + i$ et qu'on l'évalue en $i = p$. Attention aussi à ne pas
confondre longueur du cycle (nombre d'arêtes) et nombre de sommets distincts : ils coïncident ici,
mais l'énoncé définit bien la longueur comme le nombre d'arêtes du chemin fermé.

**Q11**

**S** houy **t** p **r** n **a** oo **t** tnh **é** è **g** ds **i** ae **e** n**.** dseOleréngcrusarupriethnelc'pein,rdievitcéaodtnieocnlh'ae:rrêcthreéec:àudrrraeencnosclelleersp.urrDeme $\vert A$ uixe $\vert$.rccaOassnsuernpetrpiérlsueesnutcneoenutratsreêclthoeenm $\{$ q $u$ iun$,$ e $v$ f $\}$ a $u$,berotiqn $v$ ucesooulnontrerceyplciaélesr

impair si les couleurs coïncident, dans le second on échange les couleurs sur toute une composante
connexe.
**Rédaction.** Démontrons par récurrence forte sur $m \in \mathbb{N}$ la propriété

$\mathcal{P}(m) :$ « tout graphe non orienté à $m$ arêtes sans cycle impair est $2$-colorable ».

Initialisation. Si $m = 0$, la coloration constante $c \equiv 0$ est valide : il n'y a aucune arête à vérifier.
Donc $\mathcal{P}(0)$.
Hérédité. Soit $m \geq 1$ ; supposons $\mathcal{P}(m^{\prime})$ vraie pour tout $m^{\prime} < m$ et soit $G = (S,A)$ sans cycle
i $Gm_{\prime}$ paai $m$ r a$-$ vec $1 \vert$ a $A$ r $\vert$ êt $=$ es $m$ e.t Cnehociosinstsioennst upnaes adreêtcey $a$ cle $=$ im $\{u$ p$,$ a $v$ i $\}$ r $\in$ (to $A$ utetcypcolseondse $GG_{\prime}^{\prime}=$ es $($ t $S$ u$,A$ n $\backslash$ cy $\{$ c $a$ le $\})$ d. eLe $G$ g).rapPhaer

hypothèse de récurrence, $G^{\prime}$ admet une $2$-coloration valide $c^{\prime}$.
Premier cas : $u$ et $v$ sont reliés par un chemin dans $G^{\prime}$. Soit $s_{0} = u,s_{1},...,s_{\ell} = v$ un chemin
de $G^{\prime}$ de longueur $\ell$ minimale. Ses sommets sont deux à deux distincts : si l'on avait $s_{i} = s_{j}$ avec
$i < j$, en supprimant la portion $s_{i},...,s_{j}$ on obtiendrait un chemin strictement plus court de $u$ à
$v$. De plus $\ell \geq 2$ : $\ell = 0$ est impossible car $u /= v$ (le graphe est sans boucle), et $\ell = 1$ signifierait
$\{u,v\} \in A \backslash \{a\}$, impossible puisque $a$ est l'unique arête $\{u,v\}$ de $A$.
Supposons par l'absurde $c^{\prime}(u) = c^{\prime}(v)$. Comme en **Q10**, la validité de $c^{\prime}$ le long du chemin donne
$c^{\prime}(s_{i}) \equiv c^{\prime}(u) + i (mod 2)$, donc $c^{\prime}(v) \equiv c^{\prime}(u) + \ell$, d'où $\ell$ pair. Mais alors $s_{0},s_{1},...,s_{\ell},s_{0}$ est, dans
$G$, un chemin fermé de longueur $\ell + 1 \geq 3$ dont les sommets sont deux à deux distincts sauf les
extrémités (on utilise l'arête $a$ pour revenir de $v$ à $u$) : c'est un cycle de $G$, de longueur $\ell+1$ impaire
— contradiction. Donc $c^{\prime}(u) /= c^{\prime}(v)$, et $c^{\prime}$ est encore valide pour $G$, car la seule arête ajoutée est $a$.
Second cas : $u$ et $v$ ne sont pas reliés dans $G^{\prime}$. Si $c^{\prime}(u) /= c^{\prime}(v)$, $c^{\prime}$ convient pour $G$ comme
ci-dessus. Sinon, soit $K$ la composante connexe de $v$ dans $G^{\prime}$ ; on a $u \in/ K$. Définissons $c$ par
$c(x) = 1 - c^{\prime}(x)$ si $x \in K$ et $c(x) = c^{\prime}(x)$ sinon. Alors $c$ est une $2$-coloration valide de $G^{\prime}$ : pour
une arête $\{x,y\}$ de $G^{\prime}$, ou bien $x$ et $y$ sont tous deux dans $K$ (les deux couleurs sont échangées,
elles restent distinctes), ou bien aucun des deux n'y est (rien ne change) ; le cas d'une arête ayant
exactement une extrémité dans $K$ est impossible, par définition d'une composante connexe. Enfin

$c(u) = c^{\prime}(u) = c^{\prime}(v) /= 1 - c^{\prime}(v) = c(v)$ : l'arête $a$ est elle aussi bicolore, donc $c$ est une $2$-coloration
valide de $G$.
Dans les deux cas $G$ est $2$-colorable, ce qui établit $\mathcal{P}(m)$ et achève la récurrence.

Un graphe sans cycle impair est $2$-colorable ; avec **Q10** :
$G$ est $2$-colorable $\Leftarrow\Rightarrow G$ n'a pas de cycle impair.

$\square$

$s1 s2$
$\cdot\cdot\cdot$
$u v$
arête $a$ retirée

si $c^{\prime}(u) = c^{\prime}(v)$, la longueur $\ell$ du plus court chemin est paire,
donc le cycle obtenu en ajoutant $a$ est de longueur $\ell + 1$ impaire

Figure 4: Hérédité de **Q11**, premier cas : un plus court chemin de $u$ à $v$ dans $G^{\prime} = G - a$ fabrique,
avec $a$, un cycle dont la parité contredit l'hypothèse.

**Commentaire du correcteur.** C'est la question la plus délicate de la sous-partie, et le second
cas est celui qu'on oublie : si $u$ et $v$ tombent dans deux composantes connexes distinctes de $G^{\prime}$, rien
n'oblige $c^{\prime}$ à les colorer différemment, et il faut l'action corrective (échanger les couleurs sur toute
une composante). Deuxième point de vigilance : prendre un chemin quelconque de $u$ à $v$ ne suffit
pas — un chemin fermé de longueur impaire n'est pas un cycle au sens de l'énoncé s'il repasse par
un sommet. C'est en le choisissant de longueur minimale qu'on obtient gratuitement des sommets
distincts. Une preuve alternative, par parcours en largeur et coloration selon la parité de la distance,
est correcte mais ne suit pas l'indication et redemande le même travail de vérification.

**I.2 — Une solution naïve**

**Q12**

**Stratégie.** Passer à la bicoloration suivante, c'est ajouter $1$ à l'entier écrit en base $2$ dans le tableau,
le bit de poids faible étant en indice $0$ : on propage la retenue depuis l'indice $0$ tant qu'on rencontre
des $1$, que l'on remet à $0$, puis on pose un $1$ au premier $0$ rencontré. S'il n'y a que des $1$, l'entier est
maximal et il n'y a pas de suivante.
**Rédaction.**
```
let suivante (c : col) : bool =
let n = Array.length c in
let i = ref 0 in
while !i < n && c.(!i) = 1 do
c.(!i) <- 0;
incr i
done;
if !i = n then false
else begin c.(!i) <- 1; true end
```
Correction. La boucle `while` a pour invariant : « les cases d'indices $0,...,$`!i`$-1$ valaient toutes
$1$ et valent maintenant $0$ ». À la sortie, ou bien `!i` $= n$ et toutes les cases valaient $1$ : l'entier
était $2^{n} - 1$, maximal, il n'y a pas de bicoloration suivante et la fonction renvoie `false` ; ou bien
$c1.($ a`!` v `i` e$)$ c $=$ pr $0$ o,peatgaletimonetdterereàte $1$ nauper,èpsuaisvqouirea $\bigl($ nnulé l $2e_{j}$ s $\bigr)$ c $+$ as $1$ es $=$ pr $2é_{i}$.cédentes réalise exactement l'addition de
$\sum_{j<i}$

Complexité. Le corps de la boucle est en $O(1)$ et s'exécute autant de fois qu'il y a de $1$ consécutifs
en tête. Dans le meilleur cas $c.(0) = 0$ : la boucle ne s'exécute pas, la fonction est en $\Theta(1)$, comme
demandé. Dans le pire cas elle est en $\Theta(n)$.

**Remarque.** Lorsque la fonction renvoie `false`, le tableau a été entièrement remis à zéro : on «
repasse » de $2^{n} -1$ à $0$. L'énoncé ne prescrit rien dans ce cas ; cette convention est sans danger pour
**Q14**, où la valeur `false` arrête la recherche.

$\square$

**Commentaire du correcteur.** L'erreur de conception consiste à recalculer l'entier associé au
tableau, à l'incrémenter, puis à le réécrire en base $2$ : c'est $\Theta(n)$ dans tous les cas, donc contraire
à l'exigence explicite « en temps constant dans le meilleur cas », et cela expose au dépassement
de capacité dès $n \geq 63$. L'erreur d'implémentation classique est d'oublier le test `!i` $< n$ avant
l'accès $c.($`!i`$)$ : en OCaml, la conjonction `&&` est paresseuse, c'est elle qui protège de l'exception
`Invalid_argument` — l'écrire dans le bon ordre n'est pas cosmétique.

**Q13**

**Stratégie.** La validité se lit arête par arête. Comme le graphe est donné par listes d'adjacence, on
parcourt tous les sommets et, pour chacun, tous ses voisins ; chaque arête est ainsi examinée deux
fois, ce qui est sans importance pour la correction.
**Rédaction.**
```
let valide (g : graphe) (c : col) : bool =
let ok = ref true in
for u = 0 to g.nbr - 1 do
List.iter (fun v -> if c.(u) = c.(v) then ok := false) g.adj.(u)
done;
!ok
```
Correction. La référence `ok` vaut `false` à la fin si et seulement s'il existe un sommet $u$ et un voisin
$v$ de $u$ tels que $c(u) = c(v)$, c'est-à-dire si et seulement s'il existe une arête $\{u,v\} \in A$ monochrome.
La fonction renvoie donc `true` si et seulement si la coloration est valide.
Co $d$ m $e$ p $g$ l $($ e $u$ x$)$ ité $=$. $2$ L $\vert A$ a $\vert$ b:oluacfloen `f` c `o` ti `r` onfaeistt $\vert$ e $S$ n $\vert \Theta$ to $($ u $\vert S$ rs $\vert +$ et $\vert A$ le $\vert)$ p.arcours de `g.adj.(u)` coûte $\Theta(deg(u))$, ave $\square$ c
$\sum_{u\in S}$

**Commentaire du correcteur.** Cette version examine toutes les arêtes même après avoir trouvé
une arête monochrome. On peut sortir plus tôt en levant une exception ( `failwith` puis rattrapage)
ou en écrivant une fonction récursive sur les listes ; ce n'est pas exigé et ne change pas la complexité
dans le pire cas. En revanche, il faut résister à la tentation d'écrire `if c.(u) = c.(v) then false`
dans le `List.iter` : la fonction passée à `iter` doit renvoyer `unit`, et une telle expression ne compile
pas. C'est le genre de faute de typage qu'un candidat repère en se demandant systématiquement
quel est le type de chaque expression qu'il écrit.

**Q14**

d **S** u **tr** t **a** a **t** b **é** l **g** ea **ie** u**.** nOunl, eétnuomnèsr'earlreêste $2^{\vert}à^{S\vert}$ labipcorelomraiètrieonvsaldidanes; ls'iorl'dérneucmroérisastaionnt ds'eéspeunisteie,risl nas'ysoecniésa, aeuncupnaret.ant

**Rédaction.**
```
let bicolnaif (g : graphe) : bool * col =
let c = Array.make g.nbr 0 in
let continuer = ref true in
let trouve = ref false in
```

`while !continuer do`
```
if valide g c then begin trouve := true; continuer := false end
else continuer := suivante c
done;
(!trouve, c)
```
Correction. Terminaison : à chaque tour où la coloration n'est pas valide, on appelle `suivante`,
q $2_{\vert}u_{S}i_{\vert}$ f$-$ ait $1$,stdroicntcemlaenbtoucrcoleîtrse'alr'reênttei,ersoaistsopcairéceà q `c` ut'uannte qcuo'leolrlaetiroennvvoaielid `t` e `ru` a `e` é;técettroeunvtiéeer, essotitmpaajrocreé qpuaer

`suivante` a renvoyé `false`.
jusqCuo'àrr $2$ e $c_{\vert S}t_{\vert}$ io$-$ n $1$ p,arct'eiesltl-eà-:didr'eaptorèuste **Q** s **1** le **2** s, blaicsouloitreatdioesnscodleor $S$ ati(oln'éscreixtuamreineénesbaesset e $2$ xsauctre $\vert$ m $S$ e $\vert$ nbtit $0$ s$,1$ e$,$ st $2,$ u$.$ n$.$ e$.$

`(` b `t` ij `r` e `u` ct `e` i`,` on `c` e`)` ntarveec $\left[0c,2v^{\vert}a^{S}l^{\vert}$ id$-$ e, $1\right]$ d'eatp $\{$ r $0$ ès$,1$ **Q** $\}^{S}$ **1**) **3**. ;Sisiln'uonneteosuttevsaloidnet,éltaébtoeustcéleess'eatrrlêatefoàncltaiopnrermenièvroeieet `(f` re `a` n `l` v `s` o `e` i`,` e

`_)`. $\square$

**Remarque.** Sur le graphe $G_{2}$ de la figure 3, cette fonction renvoie exactement la bicoloration de
l'énoncé, `[|1; 1; 0; 1; 0; 0|]`, associée à l'entier $11$ : les onze premières colorations testées sont
toutes invalides.

**Commentaire du correcteur.** Deux points. D'abord la coloration nulle doit être testée avant
le premier appel à `suivante` : commencer par incrémenter fait manquer la coloration $0$, qui est
valide dès que le graphe n'a pas d'arête. Ensuite, lorsque la réponse est `false`, le tableau renvoyé
n'a aucune signification (c'est le tableau nul, remis à zéro par le dernier appel à `suivante`) : c'est
licite, l'énoncé ne demandant une coloration que « le cas échéant », mais mieux vaut le signaler que
le laisser croire.

**Q15**

**Stratégie.** On multiplie le nombre de colorations testées par le coût d'un test, sans oublier de
contrôler que le coût cumulé des incrémentations reste négligeable.
pas **R** $2$- **é** c **d** ol **a** o **c** r **t** a **i** b **o** l **n** e,**.** pNaorteoxnesm $n$ pl $=$ e $G\vert S_{1}\vert$ qetui $m$ co $=$ nt $\vert$ i $A$ en $\vert$.t Dleatnrsialnegpleir $0$ e$,$ c $2a_{n},$ s $3$——cl'eesst $2-^{n}$ à-cdoirloerlaotrisoqnusesolentgrtaepsthéeesn.'est

• Chaque appel à `valide` coûte $\Theta(n + m)$ ( **Q13**), soit $\Theta(2 (n + m))$ au total.
• Le coût cumulé des appels à `suivante` est le nombre total de bits modifiés lors des incrémentations
svuacuctessives $\bigl\lfloor$ d $2e_{n}0/2à_{j}\bigr\rfloor2^{n}\leq-2_{n}1_{+}._{1}$ L:eibl ietstd'einnd $O$ ic $($ e $2_{n}j)$ c,hnaénggliegeuanbelefodisevsaunrt $2l^{j}$ e ipnrcércéémdeenntt.ations, donc ce total
$\sum_{j=0}^{n-1}$

D'où $C_{pire}($ `bicolnaif`$) = \Theta\bigl(2^{\vert S\vert} (\vert S\vert + \vert A\vert)\bigr) = O\bigl(2^{\vert S\vert} \vert S\vert^{2}\bigr).$

La complexité est exponentielle en le nombre de sommets : la méthode est inutilisable dès quelques
dizaines de sommets. $\square$

**Commentaire du correcteur.** Répondre « $O(2^{n})$ » seul est incomplet : le facteur $n + m$ du
test de validité fait partie de la réponse. À l'inverse, majorer le coût des incrémentations par $\Theta(n)$
par appel donnerait $O(2^{n}n)$ — majoration correcte mais grossière ; l'analyse fine ci-dessus (qui est
un exemple de coût amorti, comme en **Q21**) montre que ce terme est en réalité en $O(2^{n})$. Enfin il
faut préciser quand le pire cas se produit : ici quand aucune bicoloration n'est valide.

**I.3 — Un détour par les structures de données**

**Q16**

**Stratégie.** Comparer les opérations d'une pile (empiler, dépiler, tester la vacuité) aux opérations
élémentaires de la liste OCaml, et vérifier que chacune est en temps constant.
**Rédaction.** La liste OCaml, définie inductivement par les constructeurs `[]` et `::`, réalise
exactement l'interface d'une pile, chaque opération étant en $\Theta(1)$ :
• constructeur : la pile vide est `[]` ;
• transformateur « empiler » : `x :: p` ajoute $x$ en tête, en temps constant (un seul maillon est
alloué, la liste `p` n'est pas recopiée mais partagée) ;
• accesseur et transformateur « dépiler » : le filtrage `match p with | [] -> ... | x :: r ->`
`...` donne en une seule opération le sommet $x$ et la pile restante $r$, en temps constant ;
• test de vacuité : le filtrage sur `[]`, en temps constant.

La discipline LIFO est intrinsèque : le dernier élément ajouté en tête est le premier accessible. De
plus la structure est immuable et persistante — empiler ne détruit pas l'ancienne pile, ce qui est
précieux dans un algorithme à retour sur trace — et polymorphe, d'où le type `'a pile = 'a list`.
Enfin, les seules opérations coûteuses sur les listes (accès au $i$-ième élément, concaténation `@`, calcul
de la longueur, en $\Theta(n)$) sont précisément celles dont une pile n'a jamais besoin. $\square$

**Commentaire du correcteur.** La réponse attendue n'est pas « parce que c'est pratique »
m $O$ la $($ aq $1$ isu$)$ au»lnitsétaandbselemaceeutntdteieoicnmonrperlreésmqpueoenntldeaatdnioécnpe.iolepOménreanpttieoupntar $\rightarrow$ afijolctuortûaetgr.eqUlu'neesctleaanpudasisrditaantgeqedusiittréuqcrcuitetu«rlaealmjéovouiittteeiértdeoneuttceêetreqeuceiostpfaieeint,

ce qui n'est pas le cas d'une implémentation par tableau dynamique.

**Q17**

**Stratégie.** On suit littéralement l'algorithme de l'énoncé. Les piles sont des listes, la file est un
enregistrement immuable : chaque opération renvoie une nouvelle file. Seul `defile` demande une
attention particulière — le transfert n'a lieu que si la pile « sortie » est vide.
**Rédaction.** On écrit d'abord la boucle « TANT QUE la pile entree est non vide : dépiler et
empiler sur sortie » sous forme d'une fonction récursive terminale, qui n'est autre que `List.rev`
lorsque la seconde pile est vide :
```
let rec transfert (e : 'a pile) (s : 'a pile) : 'a pile =
match e with
| [] -> s
| x :: r -> transfert r (x :: s) (* depile x de e, empile x sur s *)
```
`(* a. *)`
```
let initFile () : 'a file = { entree = [] ; sortie = [] }
```
`(* b. *)`
```
let estVideFile (f : 'a file) : bool =
match f.entree, f.sortie with
| [], [] -> true
| _, _ -> false
```
`(* c. *)`
```
let enfile ((x, f) : 'a * 'a file) : 'a file =
{ entree = x :: f.entree ; sortie = f.sortie }
```
`(* d. *)`
```
let defile (f : 'a file) : 'a * 'a file =
```

`match f.sortie with`
```
| x :: r -> (x, { entree = f.entree ; sortie = r })
| [] ->
begin match transfert f.entree [] with
| [] -> failwith "defile : file vide"
| x :: r -> (x, { entree = [] ; sortie = r })
end
```
ecsotntJbiueiensnttifipuconaltyéimolénomsr.epn `i` ht `n` e,. `i` c `t` eL `F` t `i` a `l` éfi `e` lélemeseetsnbttievenisdtuednsaeinfesotnlcasetiufiollneem.(ee `e` lnl `n` et `f` ps `i` ir `l` e `e` snedsem `u` d `n` pe `i` uil `t` xe),psudilroens«cleesnostnornétteyp:»e,s `u` ic `n` ol `i`'nu `t` fno $\rightarrow$ remd`'` éem `a` s ed `f` ne `i` tu `l` x `e` à

l'énoncé. `defile` suit exactement l'algorithme : si « sortie » est vide, on y transfère toute la pile «
entrée », puis on dépile le sommet de « sortie » ; si les deux piles sont vides, la file est vide et l'on
lève une erreur. $\square$

**Commentaire du correcteur.** Trois pièges. (i) Respecter les signatures imposées : `enfile`
est non curryfiée (`'a * 'a file -> 'a file`), elle prend un couple ; `defile` renvoie un couple.
(ii) Ne transférer que si « sortie » est vide : transférer systématiquement casserait l'ordre FIFO.
(iii) Ne pas oublier le cas de la file vide dans `defile`, sous peine d'un filtrage non exhaustif — le
compilateur OCaml l'aurait signalé. Enfin le `match` imbriqué doit être délimité par `begin ... end`
(ou des parenthèses), sinon les cas du second se rattachent au premier.

**Q18**

**Stratégie.** On exhibe un invariant qui décrit le contenu de la file dans l'ordre d'arrivée en fonction
des deux piles, et on vérifie qu'il est préservé par chacune des deux opérations. Le résultat en découle
immédiatement.
**Rédaction.** Pour une file $f = \{$ `entree` $= e;$ `sortie` $= s\}$, posons

$contenu(f) = s @ rev(e),$

la liste des éléments présents dans la file. Montrons par récurrence sur le nombre d'opérations
effectuées depuis la file vide l'invariant

$(\mathcal{I})$ : $contenu(f)$ énumère les éléments présents dans la file, du plus anciennement entré au plus
récemment entré.

Initialisation. Pour $f =$ `initFile ()`, $contenu(f) = [ ]$ : vrai.
Hérédité. Supposons $(\mathcal{I})$ vraie pour $f$, d'où $contenu(f) = [a_{1};...;a_{p}]$ avec $a_{1}$ le plus ancien.
• `enfile (x, f)` donne $e^{\prime} = x :: e$ et $s^{\prime} = s$, donc $contenu = s @ rev(x :: e) = s @ rev(e) @ [x] =$
$[a_{1};...;a_{p};x]$ : $x$ est ajouté en dernière position, ce qui est bien sa place puisqu'il vient d'arriver.
$(\mathcal{I})$ est préservée.
• `defile f` avec $s = x :: r$ : alors $x = a_{1}$ (c'est la tête de $s @ rev(e)$), c'est le plus ancien ; la
nouvelle file a pour contenu $r @ rev(e) = [a_{2};...;a_{p}]$. $(\mathcal{I})$ est préservée.
• `defile f` avec $s = [ ]$ : alors $contenu(f) = rev(e)$. Après transfert, $s^{\prime} = rev(e)$ et $e^{\prime} = [ ]$, donc
le contenu vaut $rev(e) @ [ ] = contenu(f)$ : le transfert ne change pas le contenu, il ne fait que
déplacer les éléments d'une pile à l'autre en les renversant. On est ramené au cas précédent, et
l'élément renvoyé est $a_{1}$.
Ainsi chaque `defile` renvoie le plus ancien élément encore présent, et le retire.

Les éléments sortent dans l'ordre où ils sont entrés : la structure est bien une file (FIFO).

$\square$

somm `e` e `n` t `file` somm `d` e `e` t `file`

transfert (seulement si « sortie » est vide)
$ep s_{1}$
... ...
$e_{1} sq$

pile « enotrrdéree»d'arrivée : $s1,...,sq,e1,$ p$..$ il$.$ e$,e$ « $p$ sortie »

Figure 5: La file réalisée par deux piles. Le transfert renverse la pile « entrée », ce qui remet les
éléments dans l'ordre d'arrivée sur la pile « sortie ».

**Commentaire du correcteur.** Une preuve par « on voit bien que le transfert remet les éléments
dans le bon ordre » ne vaut rien : c'est précisément ce qu'il faut démontrer. La seule rédaction solide
est celle d'un invariant portant sur les deux piles à la fois, vérifié sur les trois transitions possibles. Le
cas subtil est le troisième : il faut dire que le transfert laisse le contenu inchangé, sinon on démontre
l'ordre de sortie pour la moitié des exécutions seulement.

**Q19**

**Stratégie.** Le coût de `defile` est celui du transfert, quand il a lieu.
**Rédaction.** Si la pile « sortie » est non vide, `defile` fait un filtrage et construit un
enregistrement : $\Theta(1)$. Si elle est vide et que la pile « entrée » contient $p$ éléments, l'appel
`transfert` effectue $p$ dépilements et $p$ empilements, soit $\Theta(p)$.
Le pire cas est donc atteint lorsque tous les éléments de la file sont dans la pile « entrée » : c'est
le cas si l'on effectue $p$ `enfile` consécutifs à partir d'une file vide, puis un `defile`.

Dans le pire cas, `defile` est en $\Theta(p),$
où $p$ est le nombre d'éléments présents dans la file : c'est linéaire.

$\square$

**Commentaire du correcteur.** Il faut nommer le paramètre de la complexité : « linéaire »
en quoi ? Ici en le nombre d'éléments présents dans la file au moment de l'appel — et non en le
nombre total d'opérations déjà effectuées. C'est ce coût individuel médiocre qui rend la question
**Q21** intéressante : il est compensé globalement.

**Q20**

**Stratégie.** Suivre le parcours d'un élément unique à travers la structure : il est empilé sur « entrée
», éventuellement transféré une fois, éventuellement dépilé de « sortie ». Le point crucial est qu'un
élément passé sur « sortie » n'en revient jamais.
**Rédaction.** Considérons un élément $x$ qui entre dans la file. Les seules opérations d'empilement
et de dépilement qui peuvent le concerner sont, dans cet ordre :
(1) un empilement sur la pile « entrée », lors du `enfile` qui l'introduit — il a toujours lieu ;
(2) un dépilement de la pile « entrée », lors d'un transfert ;
(3) un empilement sur la pile « sortie », lors du même transfert ;
(4) un dépilement de la pile « sortie », lorsque $x$ sort de la file.
Les opérations (2) et (3) ont lieu ensemble ou pas du tout, et au plus une fois : le transfert vide
entièrement la pile « entrée » dans la pile « sortie », et aucune opération ne remet jamais un élément

de « sortie » vers « entrée ». L'opération (4) suppose (2) et (3) faites. D'où

$1 \leq \#\{$ empile/dépile subis par $x\} \leq 4.$

Le minimum $1$ est atteint par un élément qui entre et reste dans la pile « entrée » ; le maximum $4$
par un élément qui entre, est transféré, puis sort. $\square$

**Commentaire du correcteur.** Tout repose sur « au plus un transfert par élément » ; c'est
cette phrase qu'il faut écrire, car c'est elle qui interdit à un élément de faire des allers-retours entre
les deux piles. Les valeurs intermédiaires sont réalisables ( $3$ pour un élément transféré mais non
encore sorti) mais la question ne demande qu'un encadrement.

**Q21**

**Stratégie.** On somme la majoration de **Q20** sur les éléments qui entrent, puis on relie le nombre
d' `enfile` au nombre total d'opérations en observant qu'on ne peut pas défiler plus qu'on n'a enfilé.
**Rédaction.** Effectuons $n$ opérations `enfile` ou `defile` sur une file initialement vide, toutes
légales (on ne défile jamais une file vide). Notons $k$ le nombre d' `enfile` et $d$ le nombre de `defile`,
de sorte que $n = k + d$. Comme la file est initialement vide et que chaque `defile` en retire un
élément, on a $d \leq k$, d'où
$\frac{n}{2} \leq k \leq n.$

Exactement $k$ éléments transitent par la structure, et d'après **Q20** chacun subit entre $1$ et $4$
opérations de pile. Le nombre total $N$ d'empilements et de dépilements vérifie donc $k \leq N \leq 4k$,
soit
$\frac{n}{2} \leq N \leq 4n.$

Complexité amortie. Hors opérations de pile, chaque `enfile` et chaque `defile` ne coûte qu'un
nombre borné d'opérations élémentaires (filtrages, constructions d'enregistrement), et chaque
empilement ou dépilement coûte $\Theta(1)$ ( **Q16**). Le coût total d'une suite de $n$ opérations est donc
$\Theta(n)$, et le coût moyen par opération est borné :

`enfile` et `defile` ont une complexité amortie $\Theta(1).$

Autrement dit, bien qu'un `defile` isolé puisse coûter $\Theta(p)$ ( **Q19**), une suite de $n$ opérations coûte
$\Theta(n)$ : les défilements chers sont rares, et chacun est « payé d'avance » par les enfilements qui l'ont
rendu possible. $\square$

**Commentaire du correcteur.** La confusion à éviter est celle entre complexité amortie et
complexité en moyenne : la première est une garantie déterministe sur le coût total d'une suite
d'opérations, la seconde une espérance sur une distribution d'entrées. Ici aucune probabilité
n'intervient. Autre point : la majoration $N \leq 4n$ ne suffit pas à conclure si l'on n'a pas dit que
chaque opération de pile est en $\Theta(1)$ — c'est la conjonction des deux qui donne le coût total $\Theta(n)$.

**I.4 — Une solution plus efficace**

**Q22**

**Stratégie.** La bicoloration est forcée : une fois la couleur du sommet $0$ choisie, celle de tout sommet
est imposée par n'importe quel voisin déjà coloré. On propage donc les couleurs par un parcours
en largeur, en coloriant chaque sommet découvert de la couleur complémentaire de celle du sommet
dont il est issu, et en signalant une arête monochrome dès qu'on en rencontre une. La valeur $-1$
marque les sommets non encore rencontrés.
**Rédaction.**

```
let bicol (g : graphe) : bool * col =
let n = g.nbr in
let c = Array.make n (-1) in
let ok = ref true in
if n > 0 then begin
c.(0) <- 0;
let f = ref (enfile (0, initFile ())) in
while not (estVideFile !f) do
let (u, reste) = defile !f in
f := reste;
List.iter
(fun v ->
if c.(v) = -1 then begin
c.(v) <- 1 - c.(u);
f := enfile (v, !f)
end
else if c.(v) = c.(u) then ok := false)
g.adj.(u)
done
end;
(!ok, c)
```
Le tableau `c` joue le double rôle de coloration et de marquage : `c.(v) = -1` signifie « $v$ n'a pas
encore été découvert ». La file, réalisée par la structure de I.3, contient les sommets découverts dont
les voisins n'ont pas encore été examinés. $\square$

2 3

0

4
1
5

**niveau 0 niveau 1 niveau 2**

Figure 6: Parcours en largeur de $G_{2}$ depuis le sommet $0$ : la couleur d'un sommet est la parité de
sdoenl'nénivoenacué.. On retrouve la bicoloration $c = [\vert0;0;1;0;1;1\vert]$, complémentaire de celle de la figure 3

**Commentaire du correcteur.** Deux fautes classiques. (i) Renvoyer `false` et s'arrêter dès
la première arête monochrome : ce n'est pas faux, mais avec une file immuable et un `List.iter`
il faut alors une exception ; poser un drapeau `ok` est plus simple et laisse le parcours se terminer
proprement. (ii) Colorer un sommet au moment où on le défile plutôt qu'au moment où on le
découvre : un même sommet pourrait alors être enfilé plusieurs fois, et le parcours ne serait plus
linéaire. La règle est immuable : on marque à l'enfilement.

**Q23**

**Stratégie.** Exhiber un majorant du nombre total d'enfilements, puis observer que chaque tour de
boucle consomme un élément de la file.
**Rédaction.** Un sommet $v$ n'est enfilé que dans la branche `c.(v) = -1`, et l'instruction `c.(v) <-`
`1 - c.(u)` qui suit lui donne immédiatement la valeur $0$ ou $1$ ; or aucune instruction du programme

ne réaffecte $-1$ à une case de `c`. Le test `c.(v) = -1` est donc faux pour toujours ensuite : chaque
sommet est enfilé au plus une fois. En comptant l'enfilement initial du sommet $0$, le nombre total
d'enfilements sur toute l'exécution est majoré par $n = \vert S\vert$.

Chaque tour de la boucle `while` exécute exactement un `defile`, qui retire un élément de la file.
Comme la file est initialement vide et qu'au plus $n$ éléments y sont introduits, on ne peut effectuer
plus de $n$ défilements : la boucle effectue au plus $n$ tours. Chaque tour se termine (le `List.iter`
parcourt une liste finie, le corps de la fonction anonyme est une suite de tests et d'affectations).
Donc `bicol` termine.
Formellement, la quantité entière

$\varphi = \bigl($ nombre de sommets non encore découverts $\bigr) \times 1 + \bigl($ nombre d'éléments dans la file $\bigr)$

est un variant : elle est positive, et chaque tour de boucle la fait décroître strictement — le défilement
la diminue de $1$, et chaque sommet enfilé fait passer un sommet de « non découvert » à « dans la
file », ce qui la laisse inchangée. $\square$

**Commentaire du correcteur.** La justification n'est pas « le parcours en largeur termine
toujours » — c'est le résultat, pas la preuve. Le seul argument recevable désigne l'endroit précis
du code qui empêche un sommet d'être enfilé deux fois, à savoir l'ordre entre le test `c.(v) = -1`
et l'affectation `c.(v) <- 1 - c.(u)`, et le fait qu'aucune case ne redevient jamais $-1$. Inverser ces
deux instructions (enfiler avant de colorer) casserait la terminaison sur un graphe avec cycle.

**Q24**

**Stratégie.** On additionne trois contributions : l'initialisation du tableau, les opérations de file, et
le parcours des listes d'adjacence.
**Rédaction.** Posons $n = \vert S\vert$ et $m = \vert A\vert$.
• `Array.make n (-1)` coûte $\Theta(n)$.
• D'après **Q23**, il y a au plus $n$ enfilements et au plus $n$ défilements, soit au plus $2n$ opérations sur
la file. D'après **Q21**, le coût total de ces opérations est $\Theta(n)$ (et non $\Theta(n^{2})$ : c'est ici que sert la
complexité amortie constante).
• Chaque sommet est défilé au plus une fois, et son traitement parcourt la liste `g.adj.(u)`, avec un
travail $\Theta(1)$ par voisin. Le coût cumulé est donc $\sum_{u\in S} \Theta(1 + deg(u)) = \Theta(n + 2m) = \Theta(n + m)$.

Au total : $C($ `bicol`$) = \Theta\bigl(\vert S\vert + \vert A\vert\bigr),$

c $\vert A$'e $\vert$ s$)$ t$)$-àd-edi **Q** re **1** l **5** in.éaire en la taille du graphe donné par listes d'adjacence — à comparer au $\Theta(2^{\vert S\vert}(\vert S\vert+\square$

**Commentaire du correcteur.** Le point à ne pas manquer est l'usage de la complexité amortie
cdoorirteêcttreemécariistequ; ic'reastteell'leessqeunitijeulsteitfiemqausqeule'olnanlienépaaryietéc.hSaeqcuoenadrêptoeinqtue: dlaeubxorfnoeis. $\sum_{u}^{2}deg(u) = 2\vert A\vert$
des opérations de file : majorer chaque `defile` par son pire cas $\Theta(n)$ donnerait $O(n )$, majoration

**Q25**

**Stratégie.** Il y a deux énoncés à démontrer, un par valeur renvoyée. On établit d'abord que tous
les sommets sont colorés (connexité), puis que si `ok` vaut `true` la coloration est valide, enfin que si `ok`
vaut `false` aucune bicoloration valide n'existe — pour ce dernier point, on montre que la coloration
calculée est forcée : toute bicoloration valide s'en déduit à échange de couleurs près.
**Rédaction.** On suppose $n \geq 1$ et $G$ connexe. Notons $c$ le tableau final.

(a) Tout sommet est coloré à la fin. Un sommet est coloré exactement au moment où il est enfilé,
et la boucle ne s'arrête que lorsque la file est vide : tout sommet coloré finit donc par être défilé,

et son traitement colore tous ses voisins non encore colorés. Supposons qu'un sommet reste à $-1$.
Comme le sommet $0$ est coloré et que $G$ est connexe, il existe une arête $\{u,v\}$ avec $u$ coloré et $v$ non
coloré (prendre un chemin du sommet $0$ à un sommet non coloré et considérer la première arête qui
quitte l'ensemble des sommets colorés). Mais $u$ a été défilé, et lors de son traitement $v$ aurait été
coloré : contradiction. Donc $c$ est bien une $2$-coloration de $S$ tout entier.
(b) Si `ok` vaut `true`, la coloration est valide. Observons d'abord qu'une case de `c` ne change plus
de valeur une fois différente de $-1$. Soit $\{u,v\} \in A$. Le sommet $u$ est défilé (par (a)) et, lors de son
traitement, le voisin $v$ est examiné :
• ou bien $c.(v) = -1$ à cet instant, et l'affectation `c.(v) <- 1 - c.(u)` donne $c(v) /= c(u)$, valeurs
définitives ;
• ou bien $c.(v) /= -1$, et le test `c.(v) = c.(u)` est effectué : si les couleurs étaient égales, `ok` serait
passé à `false`. Comme `ok` vaut `true`, c'est que $c(v) /= c(u)$, valeurs définitives.

Toute arête est donc bicolore : $c$ est une bicoloration valide, et la réponse `true` est correcte.
(c) Si `ok` vaut `false`, le graphe n'est pas $2$-colorable. Supposons par l'absurde qu'il existe une
bsoicnotlocroalotiroéns pvaarlidl'eal $cg^{\ast}$ or$:$ it $S$ hm $\rightarrow$ e q $\{$ u $0$ e$,1\}$. Montrons par récurrence sur l'ordre dans lequel les sommets

$\forall x \in S, c(x) \equiv c^{\ast}(x) + c^{\ast}(0) (mod 2).$

Initialisation : $c(0) = 0$ et $c^{\ast}(0) + c^{\ast}(0) \equiv 0$. Hérédité : si $x$ est coloré depuis $u$ (donc $\{u,x\} \in A$
et $c(x) = 1 - c(u)$), la validité de $c^{\ast}$ donne $c^{\ast}(x) /= c^{\ast}(u)$, soit $c^{\ast}(x) \equiv c^{\ast}(u) + 1 (mod 2)$ ; avec
l'hypothèse de récurrence appliquée à $u$,

$c(x) \equiv c(u) + 1 \equiv c^{\ast}(u) + c^{\ast}(0) + 1 \equiv c^{\ast}(x) + c^{\ast}(0) (mod 2).$

Or `ok` vaut `false` : il existe une arête $\{u,v\} \in A$ avec $c(u) = c(v)$. En appliquant la relation
ci-dessus aux deux extrémités, $c^{\ast}(u) + c^{\ast}(0) \equiv c^{\ast}(v) + c^{\ast}(0)$, donc $c^{\ast}(u) = c^{\ast}(v)$ — ce qui contredit
la validité de $c^{\ast}$ sur l'arête $\{u,v\}$. Donc aucune bicoloration valide n'existe, et la réponse `false` est
correcte.
En combinant (b) et (c) :

`bicol` $g$ renvoie `true` si et seulement si $g$ est $2$-colorable,
et dans ce cas $c$ est une bicoloration valide.

$\square$

**Commentaire du correcteur.** L'erreur d'architecture est de ne démontrer que le sens facile («
si `ok` est vrai, la coloration est valide ») et de considérer l'autre comme évident : c'est pourtant lui
qui contient l'idée, à savoir que la bicoloration d'un graphe connexe est unique à échange des deux
couleurs près. On peut aussi conclure (c) via **Q10**, en construisant un chemin fermé de longueur
impaire, mais il faut alors prouver qu'un chemin fermé impair contient un cycle impair, ce que la
rédaction ci-dessus évite. Enfin, la connexité sert deux fois : en (a) pour colorer tout le monde, et
en (c) pour que la relation de forçage atteigne tous les sommets.

**Q26**

**Stratégie.** Un graphe est $2$-colorable si et seulement si chacune de ses composantes connexes
l'est, puisqu'aucune arête ne relie deux composantes : les colorations des composantes se choisissent
indépendamment. Il suffit donc de relancer le parcours depuis chaque sommet non encore coloré.
**Rédaction.** On encapsule le parcours de **Q22** dans une boucle sur les sommets :
```
let bicol_general (g : graphe) : bool * col =
let n = g.nbr in
```

`let c = Array.make n (-1) in`
`let ok = ref true in`
`for s = 0 to n - 1 do`
```
if c.(s) = -1 then begin (* nouvelle composante connexe *)
c.(s) <- 0;
let f = ref (enfile (s, initFile ())) in
while not (estVideFile !f) do
let (u, reste) = defile !f in
f := reste;
List.iter
(fun v ->
if c.(v) = -1 then begin
c.(v) <- 1 - c.(u);
f := enfile (v, !f)
end
else if c.(v) = c.(u) then ok := false)
g.adj.(u)
done
end
done;
(!ok, c)
```
Correction. À l'issue du parcours lancé depuis $s$, tous les sommets de la composante connexe de
$s$ sont colorés (argument (a) de **Q25** appliqué à cette composante, qui est connexe). La boucle `for`
garantit donc que toutes les composantes sont traitées, chacune exactement une fois. D'après **Q25**,
`ok` reste `true` si et seulement si chaque composante est $2$-colorable, c'est-à-dire si et seulement si $G$
l'est : toute arête ayant ses deux extrémités dans une même composante, une coloration valide de
$G$ induit une coloration valide de chaque composante, et réciproquement des colorations valides des
composantes se recollent en une coloration valide de $G$.
Complexité. Chaque sommet est traité une seule fois et chaque arête examinée deux fois : la
complexité reste $\Theta(\vert S\vert + \vert A\vert)$. $\square$

**Commentaire du correcteur.** L'argument de recollement doit être écrit, même en une phrase
: c'est lui qui légitime de traiter les composantes séparément. Attention aussi à ne pas réinitialiser
`ok` au début de chaque composante — une seule composante fautive suffit à rendre le graphe non
$2$-colorable.

**Q27**

**Stratégie.** Le raisonnement de **Q25** n'utilise jamais l'ordre FIFO : il utilise seulement que chaque
sommet est coloré une fois, d'une couleur opposée à celle du sommet qui l'a découvert, et que
chaque arête est examinée depuis au moins une de ses extrémités. Ces deux propriétés valent pour
n'importe quel parcours ; on peut donc remplacer la file par une pile, ou écrire directement le
parcours en profondeur récursif.
**Rédaction.** Version récursive :
```
let bicol_profondeur (g : graphe) : bool * col =
let n = g.nbr in
let c = Array.make n (-1) in
let ok = ref true in
let rec visite (u : int) : unit =
List.iter
(fun v ->
if c.(v) = -1 then begin
c.(v) <- 1 - c.(u);
visite v (* appel recursif : on descend aussitot *)
end
```

```
else if c.(v) = c.(u) then ok := false)
g.adj.(u)
in
if n > 0 then begin c.(0) <- 0; visite 0 end;
(!ok, c)
```
La pile d'appels de `visite` joue le rôle de la file : la différence avec **Q22** tient au seul moment
où l'on descend chez le voisin — immédiatement, au lieu de le mettre en attente.
Justification. Terminaison : comme en **Q23**, `visite v` n'est appelée que sur un sommet qui
vcphioeauncrtumdneopptaar—scsoeu(rarda)entto$-$ uu $1$ tnàesoulminstemecefiotunelieesut. rCc,odolroorrneécctcaiaournp $G$ l:ulseesustnpceoofinonnitsesxp(eaar)e,sto( `v` bm `i`)m `s` e `i` te `t` t( `e` c;)i `u` ldyceoa **Q** lod **2** roe **5** nctsoaeuutsrplaelnussspv $\vert$ oo $S$ iss $\vert$ eiannptspmneolosnt,

colorés de $u$ ; (b) toute arête $\{u,v\}$ est examinée lors de l'appel `visite u` (qui a lieu puisque $u$ est
coloré) ; (c) la relation de forçage $c(x) \equiv c^{\ast}(x)+c^{\ast}(0)$ ne dépend que du fait que $x$ est coloré depuis
un voisin. Complexité : inchangée, $\Theta(\vert S\vert + \vert A\vert)$.

On peut aussi conserver la boucle `while` de **Q22** en remplaçant la file par la pile `'a pile` de
I.3 ( `x :: p` pour empiler, filtrage pour dépiler) : le code est alors identique à un remplacement
de structure près, ce qui illustre bien l'interchangeabilité des implémentations d'une structure de
données abstraite. $\square$

**Commentaire du correcteur.** La réponse « on remplace la file par une pile » est correcte mais
doit être accompagnée d'une phrase disant pourquoi la preuve survit au changement — sans quoi
la question de justification n'est pas traitée. Deux différences méritent d'être signalées : la version
rgeésrctaupsrhasneivs;eiemctoplnaosrcotomalnomrcaeetpiloaunipsoiqlbeutedent'aoupueptpeeselsud,tedudexiffpséroroenfrotndvdeaelciuderlelse $O$.d $(\vert$ e $S$ **Q** $\vert)$, **2** c **2** e(ql'uoridpreeudteddéébcoorudveerrstuerchuanntgreè)s, cgeraqnudi

**II — Cas de la 3-COLORATION**

**Q28**

**Stratégie.** Il s'agit d'un test purement local : on compare la couleur du sommet $s$, supposée
différente de $-1$, à celle de chacun de ses voisins. La valeur $-1$ étant compatible avec tout, aucun
traitement particulier n'est nécessaire — le test d'égalité l'écarte automatiquement.
**Rédaction.**
```
let partial (g : graphe) (c : col) (s : int) : bool =
let ok = ref true in
List.iter (fun v -> if c.(v) = c.(s) then ok := false) g.adj.(s);
!ok
```
Correction. La fonction renvoie `false` si et seulement s'il existe un voisin $v$ de $s$ avec $c(v) = c(s)$.
Comme $s$ est supposé vraiment coloré, $c(s) /= -1$ ; un voisin non encore coloré vérifie $c(v) =$
$-1 /= c(s)$ et ne déclenche donc rien, ce qui traduit exactement la convention « $-1$ est localement
compatible avec toutes les autres couleurs ».
Complexité. $\Theta(deg(s))$. $\square$

**Commentaire du correcteur.** Ajouter un test explicite `if c.(v) <> -1 && c.(v) = c.(s)`
n'est pas faux mais redondant. En revanche, tester la validité globale de la coloration à chaque étape
d(een $\Theta$ ré $($ u $d$ t $e$ i $g$ li $($ s $s$ a$)$ n$)$ tà `va` ch `li` a `d` q `e` uedenœ **Q** u **1** d **3**)deselr'aairtburenedfeauretcehde'raclhgeo,rietthmsuirqtuoeut: c `v` e `a` l `l` a `i` c `d` o `e` ûtdeércaliatr $\Theta$ er $($ a $\vert$ i $S$ t $\vert$ i $+$ nv $\vert$ a $A$ li $\vert$ d$)$ eautoluietue

coloration partielle où deux sommets non colorés portent la même valeur $-1$.

**Q29**

**Stratégie.** Retour sur trace classique : on colore les sommets dans l'ordre des indices ; pour le
sommet courant on essaie les trois couleurs, on ne poursuit que si la coloration reste localement
valide, et si aucune couleur ne mène à une solution on remet le sommet à $-1$ (défaisant le choix) et
on remonte.
**Rédaction.**
```
let backtracking (g : graphe) : bool * col =
let n = g.nbr in
let c = Array.make n (-1) in
let rec explore (s : int) : bool =
if s = n then true (* tous les sommets sont colores *)
else begin
let trouve = ref false in
let couleur = ref 0 in
while (not !trouve) && !couleur < 3 do
c.(s) <- !couleur;
if partial g c s && explore (s + 1) then trouve := true
else incr couleur
done;
if not !trouve then c.(s) <- (-1); (* retour sur trace *)
!trouve
end
in
let b = explore 0 in
(b, c)
```
Correction. Montrons par récurrence descendante sur $s$ l'invariant :

rcseoinlloevrsoaitseioom `t` n `r` m `u` p `e` aertsstiie $0$ le$,$ lte$..$ sn$.$ e'$,$ ua $s$ lea$-$ muc $1$ eunsntoensitarccêeottletoermécsoonldooarcanhtsrioo $\left[$ nm $0,$ ep $2$ a $\right]$ pr,atrlieemslliesolesmsemsporemotslom $s$ ne$,$ gt$.$ es$..$ e $0,$ n$,n..$ u$-.$ n$,$ e $1s 3-$ v-ac $1$ loa,lnoatrlao$-$ tri $1$ so,n `e` e `x` vt `p` a `l` slii `o` d `r` cee `e` tdt `s` ee

$G$ ; en cas de succès, `c` contient un tel prolongement, et en cas d'échec `c` est restauré dans son état
d'entrée.

Cas de base $s = n$ : la coloration est totale et sans arête monochrome, c'est une $3$-coloration
valide ; `explore n` renvoie `true` et ne modifie pas `c`.
Hérédité : pour $s < n$, tout prolongement attribue à $s$ l'une des trois couleurs. Après `c.(s)`
`<- !couleur`, les arêtes nouvellement complètes sont exactement les arêtes $\{s,v\}$ avec $v < s$
colorée — les autres voisins valent $-1$ ; `partial g c s` teste donc précisément l'absence d'arête
monochrome dans la nouvelle coloration partielle ( **Q28**). Si ce test échoue, aucun prolongement ne
peut commencer par ce choix ; sinon on applique l'hypothèse de récurrence à $s+1$. La boucle essaie
les trois couleurs et s'arrête au premier succès. Si les trois échouent, la coloration ne se prolonge
pas, et `c.(s) <- (-1)` restaure l'état d'entrée.
L'appel initial `explore 0` porte sur la coloration vide, qui se prolonge en une $3$-coloration valide
si et seulement si $G$ est $3$-colorable.
Terminaison : la quantité $n - s$ décroît strictement à chaque appel récursif et reste positive ;
chaque boucle `while` fait au plus trois tours. $\square$

**Commentaire du correcteur.** Le retour sur trace, c'est le `c.(s) <- (-1)` de l'échec : l'oublier
laisse des couleurs fantômes dans le tableau et fausse tous les tests `partial` des branches explorées
ensuite. Deuxième point : la paresse de `&&` dans `partial g c s && explore (s + 1)` est essentielle
— c'est elle qui réalise l'élagage, en n'explorant la suite que si le choix courant est localement
acceptable. Enfin, un candidat qui écrit `(explore 0, c)` obtient le bon résultat (le tableau est
modifié en place et `c` désigne toujours le même tableau), mais l'ordre d'évaluation des composantes

d'un couple n'étant pas spécifié en OCaml, nommer le booléen avant de construire le couple est plus
sûr.

**Q30**

**Stratégie.** On majore la taille de l'arbre de recherche et le coût d'un nœud, puis on montre que la
majoration est atteinte à un facteur polynomial près, sur une famille explicite de graphes connexes.
**Rédaction.** Notons $n = \vert S\vert$ et $\Delta$ le degré maximal.

Majoration. L'arbre des appels de `explore` a pour nœuds les colorations partielles essayées : à
la profondeur $s$ il y a au plus $3^{s}$ appels, donc au plus
$n$
$\sum_{s=0}^{s}3 = \frac{3^{n+1} - 1}{2} = O(3^{n})$

appels au total. Chaque appel effectue au plus trois tests `partial`, chacun en $\Theta(deg(s)) = O(\Delta) =$
$O(n)$, plus un travail $\Theta(1)$. D'où

$C_{pire}($ `backtracking`$) = O\bigl(3^{\vert S\vert} \times \Delta\bigr) = O\bigl(\vert S\vert3^{\vert S\vert}\bigr).$

Cette majoration est essentiellement atteinte. Considérons, pour $n \geq 5$, le graphe connexe $H_{n}$
formé des sommets $0,...,n - 1$ où $\{n - 4,n - 3,n - 2,n - 1\}$ induit un graphe complet $K_{4}$ et où
chacun des sommets $0,...,n - 5$ est relié au seul sommet $n - 1$. Lorsque l'algorithme colore un
sommet $s \leq n - 5$, son unique voisin $n - 1$ vaut encore $-1$ : le test `partial` réussit pour les trois
couleurs, et les trois branches sont explorées. On explore donc les $3^{n-4}$ colorations des $n-4$ premiers
sommets, et chacune échoue ensuite sur le $K_{4}$ — qui n'est pas $3$-colorable, ses quatre sommets étant
deux à deux adjacents. Le nombre d'appels est donc $\Omega(3^{n})$, et la complexité est bien exponentielle
: $\Theta(3^{n})$ à un facteur polynomial près.

Interprétation. L'énoncé précise que la $3$-coloration est un problème difficile, que l'on ne sait
pas résoudre en temps polynomial dans le cas général : l'élagage par `partial` accélère beaucoup en
pratique mais ne change pas la nature exponentielle de la recherche dans le pire cas. $\square$

**Commentaire du correcteur.** Trois précautions. (i) L'énoncé demande de justifier : annoncer
$O(3^{n})$ sans dire d'où vient le $3^{n}$ (trois couleurs par sommet, $n$ sommets) ni le facteur de coût par
nœud ne répond pas. (ii) Le facteur $\Delta$ ne doit pas être oublié : un nœud ne coûte pas $\Theta(1)$. (iii) Il
ne faut pas confondre « le pire cas est exponentiel » et « l'algorithme est toujours exponentiel » : sur
un graphe $3$-colorable rencontré tôt, l'exécution peut être très rapide. On se gardera enfin de parler
de complétude NP : la notion de classe de complexité d'un problème de décision est hors programme,
et l'énoncé lui-même s'en tient prudemment à « on ne sait pas résoudre en temps polynomial ».

**III — Graphes planaires**

**Remarque. Préliminaire sur le cadre.** Les graphes planaires, les faces et la formule d'Euler
ne figurent pas au programme d'option informatique : tout le vocabulaire nécessaire est donné par
l'énoncé, qui définit les faces comme les composantes connexes par arcs du plan privé du tracé. Les
démonstrations de III.1 reposent donc, en plus de la combinatoire, sur deux faits géométriques que
l'on ne peut pas établir avec les outils du programme et que l'on utilisera explicitement, sans les
dissimuler :
(G1) un arc simple attaché au tracé par une seule de ses extrémités ne sépare pas la région dans laquelle
il est dessiné (on peut toujours contourner son extrémité libre) ;
(G2) une courbe fermée simple du plan le sépare en exactement deux régions, une bornée et une non
bornée, et tout arc joignant un point de l'une à un point de l'autre la rencontre (théorème de
Jordan).
Ce sont les ingrédients admis par tout traitement élémentaire du sujet.

**Q31**

**Stratégie.** Les deux sommes se calculent par le même procédé : compter les incidences de deux
façons. Une arête a deux extrémités ; elle a aussi deux côtés.
**Rédaction.** Somme des degrés des sommets. Comptons le nombre de couples $(s,a) \in S \times A$
tels que $s \in a$. En sommant sur les sommets on trouve $\sum_{s\in S} deg(s)$ ; en sommant sur les arêtes,
chaque arête étant une paire de sommets distincts (le graphe est sans boucle), on trouve $2\vert A\vert$. D'où

$\sum_{s\in S}deg(s) = 2\vert A\vert$ (lemme des poignées de main).

Somme des degrés des faces. Le degré d'une face est la longueur d'un parcours de frontière
minimal, c'est-à-dire le nombre d'arêtes comptées avec multiplicité que ce parcours emprunte.
Chaque arête $a$ possède deux côtés dans le plan :
• si les deux côtés appartiennent à deux faces distinctes $f_{1} /= f_{2}$, l'arête est empruntée une fois par
le parcours de frontière de $f_{1}$ et une fois par celui de $f_{2}$ ;
• si les deux côtés appartiennent à la même face $f$ (c'est le cas d'un isthme, une arête dont la
suppression déconnecte le graphe), le parcours de frontière de $f$ l'emprunte deux fois, une fois
dans chaque sens.
Dans les deux cas, l'arête est comptée exactement deux fois au total, d'où

$\sum_{f\in F} deg(f) = 2\vert A\vert.$

DegVréésridfiecsatsioomnmsuertsla: fi $2$ g $+$ ur $2$ e $+$ 4 $3$ de $+$ l' $3$ én $+$ o $2$ nc $+$ é. $2$ C $=$ e $1$ g $4$ ra $=$ ph $2$ e $\times$ a $7\vert S$. $\vert$ D $=$ eg $6$ r,és $\vert A$ d $\vert$ e $=$ s f $7$ ac(e $a$ s $b$:, $a3c$ (,f $b$ a $c$ c,e $c$ 1 $d$), $+de3$, $e$ ( $f$ fa,c $f$ e $d$ 2)).

$+8$ (face 3) $= 14 = 2 \times 7$. $\square$

$3$
$b e$

$1 c d 2$

$a f$
l'isthm $de$ e $g(c1d)$ e $=$ st $3$ p,a $d$ r $e$ c $g$ o $($ u $2$ r$)$ u $=$ de $3$ u,x $de$ fo $g$ i $($ s $3)$ pa $=$ r $8$ la;ftrootnatliè $1$ r $4$ e $=$ de $2$ l $\vert$ a $A$ f $\vert$ ace $3$

Figure 7: Le graphe de la figure 4 de l'énoncé, avec ses trois faces. L'arête $cd$ borde deux fois la
faaucenonmonbrbeodrneéceou: pcl'eesst(flaecec,asardê'téeg)a. lité qui rend la somme des degrés des faces égale à $2\vert A\vert$ et non

**Commentaire du correcteur.** La somme des degrés des faces est la seule des deux qui présente
une difficulté, et c'est l'isthme qui la porte : un candidat qui écrit « chaque arête sépare deux faces
» obtient la bonne formule pour de mauvaises raisons et se trompera à la question **Q32**, où l'arbre
n'a qu'une seule face. Il faut donc distinguer les deux cas — l'exemple de l'énoncé, où la face $3$ est
de degré $8$ et non $7$, est là pour le rappeler.

**Q32**

**S** su **t** r **ra** le **té** n **g** o **i** m **e** b**.** rPeoduersuonmamrebtrse,enlesrettrioraisntquuannetfietéusilslee,ceatlc $\vert F$ ul $\vert$ e $=$ nt $1$ sécpaarruénmternatc:é $\vert$ s $A$ an $\vert$ s $=$ cy $\vert S$ cl $\vert$ e$-$ n $1$'enpfaerrmréecuarurceunncee

région. On conclut par un calcul.

**Rédaction.** Un arbre est un graphe connexe sans cycle, supposé ici non vide.
Lemme 1 : tout arbre ayant au moins deux sommets possède une feuille (sommet de degré $1$).
Considérons un chemin $s_{0},s_{1},...,s_{k}$ de longueur maximale à sommets deux à deux distincts — il
en existe, car de tels chemins sont en nombre fini et il y en a au moins un de longueur $1$ (le graphe
eb $i$ si $\leq$ etnc $k$ o $w-$ nn $\in/2$ e, $\{$ xe $s$ e $t_{0},$ aa$.$ vlo$.$ e$.$ rcs$,s\vert sS_{k}\},\vert s\geq$ et l $2$ e$,$)$.$.c$.$ h$.$ Le$,$ m $s$ e is$,$ no $s$ msesmepreratoitl $s$ o $u^{k}$ nngaecrypacoitlue,rcdovenoltiosrniendgui $s$ se $a^{k}u^{-}$ nr $t^{1}$. $k$ la$-$ Sm' $i$ ila $+$ xai $1$ vma $\geq$ iatli $3$ tu,énc;oaonuuttrrebedieivsnaoni $w$ stin $=$ l'a $wsb_{i}$ s:eanvoceuec

$i i+1 k i$
de cycle. Donc $deg(s_{k}) = 1$.
arêtLee(mpmased2e :botouuctlea)r:br $\vert$ e $A$ v $\vert$ é $=$ rifi $0$ e $=\vert A\vert\vert S=\vert -\vert S1\vert$.$-$ Si $1$. $\vert S$ R $\vert$ é $\geq$ cu $2$ r,resnocite $v$ suurn $\vert$ e $S\vert$ f.euSilile $\vert S$ ( $\vert$ le $=$ mm $1$,el'1a)rberte $Tn_{\prime}$'a $=$ au $T$ c$-$ un $v$ e

le graphe obtenu en retirant $v$ et son unique arête incidente. $T^{\prime}$ est sans cycle (sous-graphe d'un
graphe sans cycle) et connexe : un chemin de $T$ entre deux sommets $/= v$ ne peut pas passer par $v$,
puisqu'il faudrait y entrer et en sortir par deux arêtes distinctes alors que $deg(v) = 1$. Donc $T^{\prime}$ est
un arbre à $\vert S\vert - 1$ sommets, et par hypothèse de récurrence $\vert A\vert - 1 = \vert S\vert - 2$, d'où $\vert A\vert = \vert S\vert - 1$.
lreettirrLaeecmuénmeesetfe3uuni:llpteoo $v$ uint:ttpreaatcrléehpyplplaaonntahiprèresievdéd'uedn'ruéancrubprroereinantceeex,satlcectetormnanecenéxtdeuepn $T$ aer$-$ faarc $v$ ces.a:Ruunécneuesresrueeulnelcefeafscauecre $f$. $\vert$, $S$ Se $\vert$ it. $\vert$ lS $S$ ei $\vert$ t $\vert\geq$ r $S$ a $\vert$ c $2=$ é, od $1$ ne,

$T$ s'obtient en ajoutant dans $f$ un arc attaché au tracé par sa seule extrémité $u$, l'autre extrémité $v$
étant libre. Par le fait (G1), cet arc ne sépare pas $f$ : le nombre de faces reste égal à $1$.
Conclusion. Pour un arbre, $\vert S\vert - \vert A\vert + \vert F\vert = \vert S\vert - (\vert S\vert - 1) + 1 = 2$ :

la formule d'Euler $\vert S\vert - \vert A\vert + \vert F\vert = 2$ est vérifiée par tout arbre.

$\square$

une seule face : $\vert S\vert = 6$, $\vert A\vert = 5$, $\vert F\vert = 1$, $6 - 5 + 1 = 2$

Figure 8: Un arbre tracé dans le plan n'enferme aucune région : sa frontière unique se parcourt en
$2\vert A\vert = 10$ pas, chaque arête étant un isthme parcouru deux fois.

**Commentaire du correcteur.** La question dit « en détail » : les trois lemmes doivent
aurapntpemaeroantî,tprraee.lonraLsnetqpu«leulesc'sseoosmtuvmleanetsteloueulepblliuinésfoeérslmotigalentiéolendmepmlraoepr3raec—mineenb»teapsualcanonsuajpiursedteidfieecrolpasioeqnsueeaxsffitisirotmenn.ecneLt en $\vert F$ iles $\vert$ om $=$ nmd $1$ eegs1raénses;

l'argument du chemin de longueur maximale est le plus court.

**Q33**

**Stratégie.** Récurrence sur le nombre d'arêtes. Le cas de base est celui des arbres ( **Q32**). Dans le
cas contraire, le graphe possède un cycle : on retire une arête de ce cycle, ce qui préserve la connexité
et fusionne exactement deux faces, laissant la quantité $\vert S\vert - \vert A\vert + \vert F\vert$ invariante.

**Rédaction.** Soit $G$ un graphe planaire connexe non vide, muni d'un tracé sans croisement.
Démontrons $\vert S\vert - \vert A\vert + \vert F\vert = 2$ par récurrence forte sur $\vert A\vert$.

Cas de base. Si $G$ ne contient aucun cycle, $G$ est un arbre et la formule est établie par **Q32**.
C'est en particulier le cas si $\vert A\vert = 0$ (alors $\vert S\vert = 1$ par connexité).

Hérédité. Supposons $G$ connexe avec un cycle $C$, et supposons la formule acquise pour tout
graphe planaire connexe ayant strictement moins d'arêtes. Soit $a = \{u,v\}$ une arête de $C$, et
$G^{\prime} = G - a$ (même tracé, l'arc de $a$ effacé).
• $G^{\prime}$ est connexe : tout chemin de $G$ empruntant $a$ se réécrit en remplaçant l'arête $a$ par le reste du
cycle $C$, qui relie $u$ à $v$ sans utiliser $a$.
• $G^{\prime}$ est planaire, tracé par le tracé de $G$ privé de l'arc de $a$.
• $a$ borde deux faces distinctes de $G$. Le cycle $C$ est tracé comme une courbe fermée simple ; par le
théorème de Jordan (G2), il sépare le plan en une région bornée et une région non bornée. Les
deux côtés de l'arc de $a$ sont, l'un dans l'intérieur, l'autre dans l'extérieur de $C$. Or toute face de
$G$ est une partie connexe par arcs du plan privé du tracé de $G$, donc du plan privé de $C$ : elle est
contenue dans l'intérieur ou dans l'extérieur de $C$. Les deux faces $f_{1}$ et $f_{2}$ bordant $a$ de part et
d'autre sont donc distinctes.
• Effacer $a$ fusionne $f_{1}$ et $f_{2}$ et ne change rien d'autre. L'ensemble $f_{1} \cup f_{2} \cup\mathring a$ (où $\mathring a$ est l'arc de
$a$ privé de ses extrémités) est connexe par arcs — on passe de $f_{1}$ à $f_{2}$ en traversant $\mathring a$ — et c'est
une composante connexe du plan privé du tracé de $G^{\prime}$. Les autres faces sont inchangées. D'où
$\vert F^{\prime}\vert =_{\prime} \vert F\vert - 1$. $\prime \prime$

Ainsi $\vert S \vert = \vert S\vert$, $\vert A \vert = \vert A\vert - 1$, $\vert F \vert = \vert F\vert - 1$, et

$\vert S\vert - \vert A\vert + \vert F\vert = \vert S^{\prime}\vert - (\vert A^{\prime}\vert + 1) + (\vert F^{\prime}\vert + 1) = \vert S^{\prime}\vert - \vert A^{\prime}\vert + \vert F^{\prime}\vert = 2$

p $G$ a.r hypothèse de récurrence appliquée à $G^{\prime}$ (qui a $\vert A\vert - 1$ arêtes). La formule est donc vraie pour

Pour tout graphe planaire connexe non vide : $\vert S\vert - \vert A\vert + \vert F\vert = 2.$
$\square$

on efface $a$
$f_{1} f_{1} \cup f_{2}$

$a$
$f_{2}$

$G$ : $4 - 4 + 2 = 2 G - a$ : $4 - 3 + 1 = 2$

Figure 9: Hérédité de **Q33** : retirer une arête située sur un cycle fait perdre une arête et une face,
laissant $\vert S\vert - \vert A\vert + \vert F\vert$ inchangé.

**Commentaire du correcteur.** L'erreur de structure consiste à faire la récurrence sur le nombre
de sommets en retirant un sommet quelconque : on perd alors la connexité et le contrôle du nombre
de faces. La récurrence sur les arêtes, avec les arbres comme cas de base, est la seule qui se rédige
proprement. Le point qu'il ne faut pas escamoter est « $a$ borde deux faces distinctes » : c'est faux
pour un isthme, et c'est exactement pour cela qu'on choisit $a$ sur un cycle.

**Q34**

**Stratégie.** On minore le degré de chaque face par $3$, ce qui borne le nombre de faces via **Q31**, puis
ol'nonélaimppinliequ $\vert F$ e $\vert$ àg $K$ râc.e à la formule d'Euler. L'inégalité obtenue devient un test de non-planarité, que
$5$
**Rédaction.** Soit $G$ connexe planaire avec $\vert S\vert \geq 3$ (donc $\vert A\vert \geq 2$ par connexité).

Étape 1 : toute face est de degré au moins $3$. Soit $f$ une face et $W$ un parcours de frontière
minimal, de longueur $d = deg(f)$. On ne peut avoir $d = 1$ : cela demanderait une boucle, exclue. On
ne peut avoir $d = 2$ : le parcours serait $x \rightarrow y \rightarrow x$, empruntant soit deux arêtes distinctes entre $x$ et

$y$ — exclu, le graphe est simple — soit deux fois la même arête $\{x,y\}$, auquel cas la frontière de $f$ se
rdéeddueirgariét $\geq$ à c $2$ et:taeuunvoiqisuienaagreêtde.e O $x$,r,le $G$ s $d$ é $e$ t $g$ a $($ n $x$ t$)$ caorncnseixneciadveencts $\vert S$ d $\vert$ é $\geq$ co $3$ u,ple'nutneundepseetixttrdéimsqiutéese,ndi $d$ so $eg$ n $($ s $xx)$, $\geq$ es $2$ t

secteurs, et le secteur contenu dans $f$ est bordé par deux arcs distincts, tous deux dans la frontière
de $f$ — contradiction. Donc $d \geq 3$.
d'EuÉltearp(e **Q** 2 **33**: )l'dionnégnaeli $\vert$ t $F$ é. $\vert =$ Av $2$ e$-$ c $\vert$ **Q** $S$ **3** $\vert +$ **1**, $\vert A2\vert\vert A$, $\vert$ d' $=$ où $\sum_{f\in F} deg(f) \geq 3\vert F\vert$, donc $\vert F\vert \leq \frac{2\vert A\vert}{3}$. La formule

$2 - \vert S\vert + \vert A\vert \leq \frac{2\vert A\vert}{3} \Leftarrow\Rightarrow \frac{\vert A\vert}{3} \leq \vert S\vert - 2 \Leftarrow\Rightarrow \vert A\vert \leq 3\vert S\vert - 6.$

Étape 3 : $K_{5}$ n'est pas planaire. Le graphe complet à $5$ sommets est connexe, simple, et vérifie
D $\vert S$ o $\vert$ n $=$ c $5$, $\vert A\vert = \bigl(_{2}^{5}\bigr) = 10$. S'il était planaire, l'inégalité donnerait $10 \leq 3 \times 5 - 6 = 9$, ce qui est faux.

$K_{5}$ n'est pas planaire.
$\square$

el'tinsé **C** egra **o** tl **m** ietxé **m** a $\vert$ c $A$ **e** t **n** e $\vert$ m **t** $\leq$ **a** e **i** $3$ n **r** $\vert$ t **e** $S$ à $\vert$ **d**$-$ l **u**' $6$ ét **c** eas **o** pt **r** ef **r** a **e** 1u **c** s: **t** s **e** ep **u** o( **r** $1$ u**.** r $\leq$ lDe $0$ e)gu.rxa(piivh)iegLilr'aiénndécugeiastl.iàté(uie)nsetLua'hrnyêetpeco,otnlh'duèisnteiiqo $\vert$ nu $S$ e $\vert$ nfé $\geq$ accees $3$ saaeisrpteoiudnreddpiselpagenrnéasra $2$ itbéelet:

elle prouve qu'un graphe n'est pas planaire quand elle est violée, mais ne prouve jamais qu'un graphe
est planaire quand elle est vérifiée — $K_{3,3}$, avec $9 \leq 12$, en est le contre-exemple de la question **Q36**.

**Q35**

**Stratégie.** Raisonner par l'absurde : si tous les degrés étaient $\geq 6$, le lemme des poignées de main
donnerait trop d'arêtes au regard de **Q34**. Ne pas oublier les graphes à moins de trois sommets,
pour lesquels **Q34** ne s'applique pas.
**Rédaction.** Soit $G$ connexe planaire non vide.
$\leq 1$ C $\leq$ as $5$, $\vert S$ la $\vert$ c $\leq$ on $2$ c.lusLioengersatpahceqeusitser.éduit à un sommet ou à une arête : tout sommet est de degré

Cas $\vert S\vert \geq 3$. Supposons par l'absurde que tout sommet soit de degré $\geq 6$. Alors, par **Q31**,

$2\vert A\vert = \sum_{s\in S}deg(s) \geq 6\vert S\vert,$ donc $\vert A\vert \geq 3\vert S\vert.$

Mais **Q34** donne $\vert A\vert \leq 3\vert S\vert - 6 < 3\vert S\vert$ : contradiction.

Tout graphe planaire connexe possède un sommet de degré $\leq 5.$

**Remarque.** Le résultat vaut pour un graphe planaire quelconque, non nécessairement connexe : il
suffit de l'appliquer à l'une de ses composantes connexes, qui est elle-même planaire et connexe, et
de remarquer qu'un sommet a le même degré dans sa composante et dans le graphe entier. C'est
sous cette forme qu'il sera utilisé en III.4.

$\square$

**Commentaire du correcteur.** La question dit « en déduire » : l'argument doit partir de **Q34**,
desotncuntragirtaeprhàeppalratn $\vert$ a $S$ ir $\vert$ e $\leq$ d $2$ onotùtcoeutsteleinsésgoamlitméentes ss'oanptpldiqeudeepgraés. $5$ L,asibborienne $5$ que'sotnopnteimpeaulet:pla'iscoessapèédrerer

mieux — ce qui explique que le théorème des cinq couleurs se démontre facilement et pas celui des
quatre.

**Q36**

**Stratégie.** Même schéma qu'en **Q34**, avec une minoration meilleure du degré des faces : dans un
graphe biparti, tout parcours fermé est de longueur paire, donc tout degré de face est pair, donc au
moins $4$.
**Rédaction.** Soit $G$ connexe planaire biparti avec $\vert S\vert \geq 3$, de bipartition $S = S_{0} \sqcup S_{1}$.

Étape 1 : toute face est de degré au moins $4$. Soit $f$ une face et $W = x_{0},x_{1},...,x_{d} = x_{0}$ un
parcours de frontière minimal, de longueur $d = deg(f)$. C'est un parcours fermé du graphe : deux
sommets consécutifs sont adjacents, donc appartiennent à des classes différentes de la bipartition.
Ainsi la classe de $x_{i}$ ne dépend que de la parité de $i$ ; comme $x_{d} = x_{0}$, $d$ est pair. Par **Q34** (étape
1), $d \geq 3$ ; étant pair, $d \geq 4$.
donÉneta $\vert$ p $F$ e $\vert$ 2 $=$: $2$ l'$-$ in $\vert$ é $S$ ga $\vert$ l $+$ ité $\vert A$. $\vert$ A,vde'coù **Q31**, $2\vert A\vert = \sum_{f\in F} deg(f) \geq 4\vert F\vert$, soit $\vert F\vert \leq \frac{\vert A\vert}{2}$. La formule d'Euler

$2 - \vert S\vert + \vert A\vert \leq \frac{\vert A\vert}{2} \Leftarrow\Rightarrow \frac{\vert A\vert}{2} \leq \vert S\vert - 2 \Leftarrow\Rightarrow \vert A\vert \leq 2\vert S\vert - 4.$

Étape 3 : $K_{3,3}$ n'est pas planaire. Le graphe biparti complet $K_{3,3}$ est connexe, simple, biparti,
afavuexc. $\vert S$ D $\vert$ o $=$ nc $6$ et $\vert A\vert = 3\times 3 = 9$. S'il était planaire, l'inégalité donnerait $9 \leq 2 \times 6 - 4 = 8$, ce qui est

$K_{3,3}$ n'est pas planaire.

$\square$

**Commentaire du correcteur.** Le raisonnement de parité doit porter sur le parcours de
frontière, qui est un parcours fermé quelconque (il peut repasser par un sommet ou une arête)
et non sur un cycle : c'est pour cela qu'on invoque « tout parcours fermé d'un graphe biparti est de
longueur paire » et non « tout cycle est pair ». Noter que $K_{3,3}$ passe le test de **Q34** ( $9 \leq 12$) : c'est
précisément pourquoi il faut une seconde inégalité, adaptée au cas biparti.

**III.2 — Cas du problème Planar-2-COL**

**Q37**

**SQ** lin **t2r** é **2a** a,i **t** r **é** ée **g** tme **i** n **e** en**.** dtueLaneu $\vert$ x $S$ pr $\vert$ g,orbcaelpèhqmeuesi nt $2$ ro-aCnnOscfoLonrmneesetxecdseétetjàne c **Q** roém **2** so **6** pl.uleIxelintséu $\Theta$ ffien $($ t $\vert S$ udn $\vert$ ee $+$ rceo $\vert$ m $A$ ma $\vert)$ prqlepuxaeirrtélqeluinepéalaaricrpoeulearnnsalereintséeluablrognreonumerb $\vert A$ dree $\vert$

de sommets.
**Rédaction.** Stratégie proposée. Appliquer au graphe planaire donné l'algorithme
`bicol_general` de **Q26** : on lance un parcours en largeur depuis chaque sommet non encore
coloré, en attribuant à chaque sommet découvert la couleur complémentaire de celle de son
découvreur, et on répond `true` si et seulement si aucune arête monochrome n'a été rencontrée. La
correction est celle de **Q25** et **Q26**, sans aucune modification : elle n'utilise pas la planarité.
$\vert$ c $A$ ha $\vert$ qC $=$ uoem $OG$ p $(\vert$ l $S$ eex $\vert$ si$)$ tt.ép.ElanLn'aeaffilregeto,ertidthcéocmonemnepexsoets,oednnosn $\Theta G$ c $(\vert$ e $S$ n $\vert$ c $+$ om $\vert A$ p $\vert$ o$)$ sa(n **Q** t **2** es **4**)c.onOnerx,epso $G$ u $r_{1},$ u$..$ n$.,$ g $G$ r $a_{r}$ p, hdee ptalailnleasir $($ e $ns_{i},$ im $mp_{i})$ le,;

$i$
• si $n_{i} \geq 3$ : $m_{i} \leq 3n_{i} - 6 \leq 3n_{i}$ par **Q34** ;
• si $n_{i} = 1$ : $m_{i} = 0 \leq 3n_{i}$ ; si $n = 2$ : $m_{i} \leq 1 \leq 3n_{i}$.
En sommant, $\vert A\vert = \sum_{i} m_{i} \leq 3\sum_{i}^{i} n_{i} = 3\vert S\vert$. Par conséquent

$\Theta(\vert S\vert + \vert A\vert) = \Theta(\vert S\vert) :$ Planar-2-COL se résout en temps linéaire en le nombre de sommets.

Oobntennouteereastqudeonlac loepcttiumrealme.ême de l'entrée (les listes d'adjacence) coûte $\Theta(\vert S\vert + \vert A\vert)$ : la complexit $\square$ é

**Commentaire du correcteur.** Répondre « on fait un parcours en largeur » sans exploiter
la planarité laisse la question à moitié traitée : c'est l'énoncé lui-même qui insiste sur « en temps
Iglilrnaféapauhirteeacpuoasnsrnirepaxepenp,soder'ratàuatulraennpooamnrb-tcrloe'nindnéeegxsaioltimét,émsdueetrs **Q** d»e **3**,u **4** extapluelasspnias.s:sadg'eundeep $\vert S$ ar $\vert$ t $+$ l' $\vert$ a $A$ lg $\vert$ oàri $\vert$ t $S$ h $\vert$ meestdteo **Q** ut **2** e **2** lasuqpupesotsieonle.

**III.3 — Cas du problème Planar-3-COL**

**Q38**

**Stratégie.** Il y a deux propriétés à examiner sur trois graphes. Pour la $3$-colorabilité, une coloration
explicite prouve le « oui » et un sous-graphe complet $K_{4}$ prouve le « non ». Pour la planarité, un
tracé sans croisement prouve le « oui » et un sous-graphe $K_{3,3}$ ou $K_{5}$ prouve le « non ». On
commence par relever les arêtes sur la figure 5.
**Rédaction.** Relevé des arêtes. Les trois graphes ont pour sommets $\{0,1,2,3,4,5\}$ et

$G_{3} : \{0,2\},\{0,3\},\{0,4\},\{1,2\},\{1,3\},\{1,5\},\{2,3\},\{2,4\},\{2,5\},\{3,4\} (10$ arêtes$),$
$G_{4} : \{0,2\},\{0,3\},\{0,4\},\{1,2\},\{1,3\},\{1,5\},\{2,3\},\{2,5\},\{3,4\} (9$ arêtes$),$
$G_{5} : \{0,3\},\{0,4\},\{0,5\},\{1,3\},\{1,4\},\{1,5\},\{2,3\},\{2,4\},\{2,5\},\{0,2\},\{1,2\} (11$ arêtes$).$

Ainsi $G_{4} = G_{3} \backslash \{2,4\}$, et $G_{5}$ contient les neuf arêtes du graphe biparti complet entre $\{0,1,2\}$ et
$\{3,4,5\}$, plus les deux arêtes $\{0,2\}$ et $\{1,2\}$.

$G_{3}$ : planaire, mais pas $3$-colorable. Les sommets $0,2,3,4$ sont deux à deux adjacents
( $\{0,2\},\{0,3\},\{0,4\},\{2,3\},\{2,4\},\{3,4\}$ sont toutes des arêtes de $G_{3}$) : $G_{3}$ contient $K_{4}$ comme
sous-graphe. Dans toute coloration valide, ces quatre sommets ont des couleurs deux à deux
distinctes, donc au moins $4$ couleurs sont nécessaires : $G_{3}$ n'est pas $3$-colorable. Il est en revanche
planaire, comme le montre le tracé de la figure ci-dessous.
$G_{4}$ : planaire et $3$-colorable. La coloration

$c(0) = c(1) = 0, c(2) = c(4) = 1, c(3) = c(5) = 2$

est valide : on vérifie les neuf arêtes, $\{0,2\}(0/=1)$, $\{0,3\}(0/=2)$, $\{0,4\}(0/=1)$, $\{1,2\}(0/=1)$,
$\{1,3\}(0/=2)$, $\{1,5\}(0/=2)$, $\{2,3\}(1/=2)$, $\{2,5\}(1/=2)$, $\{3,4\}(2/=1)$. Le tracé ci-dessous montre qu'il
est planaire (c'est celui de $G_{3}$ privé de l'arête $\{2,4\}$). Il n'est pas $2$-colorable, car $0,2,3$ forment un
triangle, cycle impair ( **Q10**) : son nombre chromatique vaut exactement $3$.
$G_{5}$ : $3$-colorable, mais pas planaire. La coloration

$c(0) = c(1) = 0, c(2) = 1, c(3) = c(4) = c(5) = 2$

est valide : les arêtes $\{0,2\}$ et $\{1,2\}$ joignent la couleur $0$ à la couleur $1$, et les neuf arêtes du biparti
complet joignent $\{0,1,2\}$ (couleurs $0$ ou $1$) à $\{3,4,5\}$ (couleur $2$). En revanche $G_{5}$ contient $K_{3,3}$
comme sous-graphe (parts $\{0,1,2\}$ et $\{3,4,5\}$) ; si $G_{5}$ était planaire, ce sous-graphe le serait aussi
(il suffit d'effacer du tracé les deux arêtes $\{0,2\}$ et $\{1,2\}$), ce qui contredit **Q36**. Donc $G_{5}$ n'est pas
planaire.
Seul $G_{4}$ est à la fois planaire et $3$-colorable ;
$G_{3}$ est planaire non $3$-colorable, $G_{5}$ est $3$-colorable non planaire.

$\square$

4 4

0 3

0 0

2 3 2 3 1 4

5 1 5 1 2 5

$K_{3,3} \subseteq G_{5}$ :
$G_{3}$ : planaire, contient $K_{4} G_{4}$ : planaire et $3$-colorable
non planaire

Figure 10: À gauche et au centre, des tracés sans croisement de $G_{3}$ et de $G_{4}$ : ils sont planaires. Le
grisé sur $G_{4}$ donne la $3$-coloration ( $0$ et $1$ blancs, $2$ et $4$ gris clair, $3$ et $5$ gris foncé). À droite, le
sous-graphe $K_{3,3}$ de $G_{5}$, qui interdit toute représentation planaire.

**Commentaire du correcteur.** L'erreur qui coûte le plus cher ici est de ne pas relever les
arêtes une par une sur la figure : $G_{3}$ et $G_{4}$ ne diffèrent que d'une arête, et c'est précisément celle
qui ferme le $K_{4}$. Deuxième point : justifier la planarité exige un dessin sans croisement — dire « on
peut le redessiner » sans le faire ne prouve rien, d'autant que l'énoncé annonce que tout dessin sera
valorisé. Enfin, pour $G_{5}$, il est inutile d'invoquer le théorème de Kuratowski : **Q36** suffit, puisque
$K_{3,3}$ apparaît comme sous-graphe et non seulement comme sous-division.

**Q39**

**Stratégie.** Il faut trois graphes connexes planaires à $4$ sommets de nombres chromatiques respectifs
$\leq 2$, exactement $3$, exactement $4$. On les construit par degré de contrainte croissant : un cycle pair,
un $K_{4}$ privé d'une arête, puis $K_{4}$ lui-même. Pour chacun, on donne une coloration valide (existence)
et un cycle impair ou un sous-graphe complet (impossibilité).
**Rédaction.** (a) Connexe, planaire, $2$-colorable. Le cycle $C_{4}$ de sommets $0,1,2,3$ et d'arêtes
$\{0,1\},\{1,2\},\{2,3\},\{3,0\}$. Il est connexe, se trace sans croisement (un carré), et la coloration $c(0) =$
$c(2) = 0$, $c(1) = c(3) = 1$ est une $2$-coloration valide : les quatre arêtes joignent un sommet pair à
un sommet impair.
(b) Connexe, planaire, $3$-colorable mais pas $2$-colorable. Le graphe $D$ (« diamant ») obtenu
en retirant l'arête $\{0,1\}$ à $K_{4}$ : arêtes $\{0,2\},\{0,3\},\{1,2\},\{1,3\},\{2,3\}$. Il est connexe et se trace
sans croisement (figure). Il n'est pas $2$-colorable car $0,2,3$ forment un triangle, cycle de longueur $3$
impaire ( **Q10**). Il est $3$-colorable : $c(0) = c(1) = 0$, $c(2) = 1$, $c(3) = 2$ est valide (les cinq arêtes sont
vérifiées : $0/=1$, $0/=2$, $0/=1$, $0/=2$, $1/=2$).
(c) Connexe, planaire, $4$-colorable mais ni $2$- ni $3$-colorable. Le graphe complet $K_{4}$ : arêtes $\{i,j\}$
pour tous $i < j$ dans $\{0,1,2,3\}$. Il est connexe et planaire — on le trace en plaçant un sommet à
Sdl'eiisnsttiqénruciaetetursre:dsuiolmtnrm'ieasenttgsnleéitf $2$ ao-nrmtnidé $3$ epu-acxrolàloersdaetbruloxei,saeadtujaltarceecsnot(lsfio,rgatuotriueot)ne; $c$ cc $($ oe $i$ l$)$ otrr $=$ aact $i$ éiomanobvniaetlnride $\vert$ e $S$ qlu $\vert$ e$-$'uil $\vert$ r $A$ eds $\vert$ ot $+$ n $4\vert$ n $F$-ce $\vert$ oql $=$ oura $4$ at$-$ brel $6$ ec. $+$ ou $4$ l $=$ eur $\square2$ s.

2 2
3 2

0 1 3

0 1 3 0 1

(a) $C_{4}$
(b) $K_{4}$ privé de $\{0,1\}$ (c) $K_{4}$
$2$-colorable
$3$-colorable, pas $2$-colorable $4$-colorable seulement

Figure 11: Trois graphes connexes planaires à quatre sommets, de nombres chromatiques $2$, $3$ et $4$.
Les niveaux de gris indiquent une coloration valide minimale.

**Commentaire du correcteur.** La question demande trois exemples et leur justification :
pour chacun, il faut à la fois une coloration explicite (qui prouve la colorabilité) et un argument
d'impossibilité (cycle impair, ou clique). Se contenter de dessiner trois graphes est une réponse à
moitié faite. Attention également à ne pas proposer, pour (c), un graphe non planaire : $K_{4}$ est
planaire, c'est $K_{5}$ qui ne l'est pas ( **Q34**).

**III.4 — Cas** $k \geqslant 4$

**Q40**

**Stratégie.** Si $v$ a au plus quatre voisins, ceux-ci occupent au plus quatre des cinq couleurs : il en
reste une, disponible pour $v$.
**Rédaction.** On suppose la propriété acquise au rang $n \geq 5$ et l'on considère $G$ planaire à $n + 1$
sommets, $v$ un sommet de degré $\leq 5$ ( **Q35**, appliqué au besoin à la composante connexe de $v$). Soit
$G^{\prime} = G - v$, obtenu en supprimant $v$ et ses arêtes incidentes : $G^{\prime}$ est planaire (son tracé est celui de
$G$ amputé) et possède $n$ sommets, donc il admet une $5$-coloration valide $c^{\prime}$, à $v_{\prime}$ aleurs dan $s_{\prime} \left[0,4\right]$.

a auSupplupsos $4$ onéslé $d$ m $e$ e $g$ n $(v$ ts$)$, $\leq$ alo $4$ restqnuoeto $\left[$ n $0$ s$,4v^{1}\right],$ e$.$ n$..$ c$,$ o $vm^{de}p^{g(}t^{v}e^{)}$ l $5$ es:violiseixnisstdeed $v$ o.nLc'eunnseemcobulele $\{$ u $c$ r $(\gamma v^{1}\in),.\left[.0.,,4c\right]($ q $vu^{d}i^{eg}n^{(v}'^{)}$ e$)$ s $\}$ t

utilisée par aucun voisin de $v$.
Définissons $c$ sur $S$ par $c(x) = c^{\prime}(x)$ pour $x /= v$ et $c(v) = \gamma$. Toute arête de $G$ est ou bien une
arête de $G^{\prime}$ — sur laquelle $c$ coïncide avec $c^{\prime}$, donc bicolore — ou bien une arête $\{v,v_{i}\}$, et alors
$c(v) = \gamma /= c^{\prime}(v_{i}) = c(v_{i})$ par choix de $\gamma$. Donc $c$ est une $5$-coloration valide de $G$.

Si $deg(v) \leq 4, G$ est $5$-colorable.

$\square$

**Commentaire du correcteur.** L'argument tient en une phrase, mais il faut la bonne : ce
n'est pas « $v$ a moins de $5$ voisins donc il reste une couleur » — c'est le principe des tiroirs appliqué
aux couleurs des voisins, qui sont au plus $4$ pour $5$ couleurs disponibles. Le même argument couvre
d'ailleurs le cas $deg(v) = 5$ lorsque deux voisins partagent une couleur, ce que l'énoncé qualifie de «
on conclut facilement ».

**Q41**

**Stratégie.** L'ensemble $E$ décrit par l'énoncé est la composante connexe de $s_{1}$ dans le sous-graphe
de $G^{\prime}$ formé des sommets colorés $a$ ou $c$ (une chaîne de Kempe). Échanger les couleurs $a$ et $c$ sur un
tel ensemble produit encore une coloration valide, car aucune arête ne relie $E$ à un sommet extérieur
coloré $a$ ou $c$. Si $s_{3} \in/ E$, cet échange libère la couleur $a$ pour $v$.

**Rédaction.** Les cinq couleurs étant nommées $a,b,c,d,e$ par l'énoncé, on note dans cette question
et la suivante $\varphi$ la $5$-coloration valide de $G^{\prime}$ (celle appelée $c^{\prime}$ en **Q40**), afin de ne pas confondre la
coloration avec la couleur $c$.
Description de $E$. Par construction, $E$ contient $s_{1}$ (coloré $a$), puis les voisins de $s_{1}$ colorés $c$,
puis leurs voisins colorés $a$, etc. : $E$ est exactement l'ensemble des sommets que l'on peut atteindre
depuis $s_{1}$ par un chemin de $G^{\prime}$ dont tous les sommets sont colorés $a$ ou $c$. Autrement dit, en notant
$H$ le sous-graphe de $G^{\prime}$ induit par $\varphi^{-1}(\{a,c\})$, $E$ est la composante connexe de $s_{1}$ dans $H$ (les
couleurs alternent automatiquement le long d'un chemin de $H$, puisque deux sommets adjacents y
ont des couleurs distinctes, toutes deux dans $\{a,c\}$).
Échange de couleurs. Définissons $\psi$ sur $G^{\prime}$ par

$\left\{\right\}c$ si $x \in E$ et $\varphi(x) = a,$
$\psi(x) = \right\}a$ si $x \in E$ et $\varphi(x) = c,$
$\left\{\varphi(x)$ sinon.

$\psi$ est une $5$-coloration valide de $G^{\prime}$. Soit $\{x,y\}$ une arête de $G^{\prime}$.
• Si $x,y \in E$ : leurs couleurs sont dans $\{a,c\}$ et distinctes ; l'échange les garde distinctes.
• Si $x,y \in/ E$ : rien ne change, $\psi(x) = \varphi(x) /= \varphi(y) = \psi(y)$.
• Si $x \in E$ et $y \in/ E$ : alors $\varphi(y) \in/ \{a,c\}$. En effet, si $\varphi(y)$ valait $a$ ou $c$, le sommet $y$ serait dans
$H$ et adjacent à $x \in E$, donc dans la même composante connexe de $H$, c'est-à-dire dans $E$ —
contradiction. Or $\psi(x) \in \{a,c\}$ et $\psi(y) = \varphi(y) \in/ \{a,c\}$ : les couleurs diffèrent.
Conclusion lorsque $s_{3} \in/ E$. Les sommets $s_{2}$, $s_{4}$, $s_{5}$ portent les couleurs $b$, $d$, $e$, qui n'appartiennent
pas à $\{a,c\}$ : ils ne sont donc pas dans $E$ et leurs couleurs sont inchangées. Le sommet $s_{1}$ appartient
à $E$ et passe de $a$ à $c$. Le sommet $s_{3}$, coloré $c$ et supposé hors de $E$, conserve la couleur $c$ (le troisième
cas ci-dessus montre au passage que $s_{1}$ et $s_{3}$ ne sont pas adjacents, sans quoi $s_{3}$ serait dans $E$). Les
couleurs des cinq voisins de $v$ sont donc désormais

$\psi(s_{1}) = c, \psi(s_{2}) = b, \psi(s_{3}) = c, \psi(s_{4}) = d, \psi(s_{5}) = e,$

et la couleur $a$ n'apparaît plus parmi elles. En prolongeant $\psi$ au sommet $v$ par $\psi(v) = a$, on obtient
une $5$-coloration valide de $G$ : les arêtes de $G^{\prime}$ sont bicolores parce que $\psi$ l'est sur $G^{\prime}$, et les arêtes
$\{v,s_{i}\}$ le sont parce qu'aucun $s_{i}$ n'est coloré $a$.

Si $s_{3} \in/ E, G$ est $5$-colorable.

$\square$

**Commentaire du correcteur.** Le point qu'il ne faut pas croire évident est la validité de la
coloration après échange, et plus précisément le troisième cas : c'est la maximalité de $E$ comme
composante connexe qui interdit à un voisin extérieur de porter la couleur $a$ ou $c$. Sans cette
remarque, l'échange pourrait créer une arête monochrome. Il faut aussi vérifier — c'est immédiat
mais doit être dit — que $s_{2}$, $s_{4}$ et $s_{5}$ ne sont pas dans $E$, sans quoi on ne saurait rien de leurs
couleurs après l'échange.

**Q42**

**Stratégie.** Si $s_{3} \in E$, il existe un chemin de $s_{1}$ à $s_{3}$ dans $H$ ; en le refermant par $v$ on obtient un
cycle. Ce cycle est une courbe fermée du plan : il sépare l'intérieur de l'extérieur, et comme les cinq
voisins sont rangés dans l'ordre trigonométrique autour de $v$, il passe « entre » $s_{2}$ d'un côté et $s_{4}$,
$s_{5}$ de l'autre.
**Rédaction.** Existence du cycle. Supposons $s_{3} \in E$. Alors $s_{1}$ et $s_{3}$ sont dans la même composante
connexe de $H$ : il existe un chemin de $s_{1}$ à $s_{3}$ dans $G^{\prime}$ dont tous les sommets sont colorés $a$ ou $c$.
Choisissons-en un de longueur minimale $s_{1} = x_{0},x_{1},...,x_{p} = s_{3}$ ; comme en **Q11**, ses sommets sont

deux à deux distincts, et $p \geq 1$ puisque $s_{1} /= s_{3}$. Le sommet $v$ n'appartient pas à $G^{\prime}$, donc ne figure
pas sur ce chemin. Par conséquent

$C : v, s_{1} = x_{0}, x_{1}, ..., x_{p} = s_{3}, v$

est un chemin fermé de longueur $p + 2 \geq 3$ dont tous les sommets sont distincts sauf les extrémités
: c'est un cycle de $G$, et il utilise les arêtes $\{v,s_{1}\}$ et $\{v,s_{3}\}$.

Si $s_{3} \in E, G$ contient un cycle passant par $\{v,s_{1}\}$ et $\{v,s_{3}\}.$

Position de $s_{2}$ et de $s_{4}$. Tracé dans le plan, le cycle $C$ est une courbe fermée simple : par le
théorème de Jordan (G2), il délimite une zone intérieure bornée et une zone extérieure non bornée.
Au voisinage de $v$, les cinq arcs $\{v,s_{i}\}$ sortent de $v$ dans l'ordre trigonométrique $s_{1},s_{2},s_{3},s_{4},s_{5}$ ;
les deux arcs $\{v,s_{1}\}$ et $\{v,s_{3}\}$ appartiennent à $C$ et découpent un petit disque centré en $v$ en deux
secteurs. L'arc $\{v,s_{2}\}$ part dans l'un de ces secteurs, les arcs $\{v,s_{4}\}$ et $\{v,s_{5}\}$ dans l'autre. Les
points de départ de ces arcs sont donc de part et d'autre de $C$, et comme les arêtes ne se croisent
pas, $s_{2}$ et $s_{4}$ restent de part et d'autre.

Non : $s_{2}$ et $s_{4}$ ne peuvent être ni tous deux à l'intérieur ni tous deux à l'extérieur de $C.$

Exactement l'un des deux est intérieur, l'autre extérieur (avec $s_{5}$ du même côté que $s_{4}$). $\square$

chemin de $s_{1}$ à $s_{3}$
$s1$ (couleurs $a$/ $c$)

$v s^{2}$

$s^{5}$ intérieur

extérieur $s s^{3}$
$4$

Figure 12: Le cycle formé par le chemin de $s_{1}$ à $s_{3}$ (arc gris) et les deux arêtes $\{v,s_{1}\}$, $\{v,s_{3}\}$.
L'ordre trigonométrique des voisins autour de $v$ place $s_{2}$ d'un côté, $s_{4}$ et $s_{5}$ de l'autre.

**Commentaire du correcteur.** L'énoncé dit explicitement qu'il ne demande pas de preuve
rigoureuse mais des dessins : la réponse attendue est donc géométrique, et il faut la dessiner. Un
point de rigueur reste néanmoins exigible : dire pourquoi le chemin fabrique bien un cycle (sommets
distincts, $v$ hors de $G^{\prime}$) et pourquoi c'est l'ordre trigonométrique donné par l'énoncé qui sépare $s_{2}$
de $s_{4}$.

**Q43**

**Stratégie.** Dans le cas restant, on refait le raisonnement de **Q41** avec l'autre paire de couleurs, $b$ et
$d$, portées par $s_{2}$ et $s_{4}$. Le cycle de **Q42** interdit justement à la chaîne de Kempe de $s_{2}$ d'atteindre
$s_{4}$ : elle devrait traverser un cycle dont tous les sommets sont colorés $a$ ou $c$, ce qui est impossible.
**Rédaction.** Plaçons-nous dans le cas $deg(v) = 5$, les cinq voisins portant les cinq couleurs
distinctes $a,b,c,d,e$, et $s_{3} \in E$ ; soit $C$ le cycle construit en **Q42**, et supposons (quitte à échanger
les rôles) $s_{2}$ à l'intérieur de $C$ et $s_{4}$ à l'extérieur.
Soit $H^{\prime}$ le sous-graphe de $G^{\prime}$ induit par les sommets colorés $b$ ou $d$, et $E^{\prime}$ la composante connexe
de $s_{2}$ dans $H^{\prime}$ — c'est la chaîne de Kempe de $s_{2}$ pour la paire $(b,d)$.

Affirmation : $s_{4} \in/ E^{\prime}$. Sinon, il existerait un chemin $\gamma$ de $s_{2}$ à $s_{4}$ dans $G^{\prime}$ dont tous les sommets
sont colorés $b$ ou $d$. Tracé dans le plan, $\gamma$ joint un point intérieur à $C$ à un point extérieur à $C$ ; par
le théorème de Jordan (G2), il rencontrerait $C$. Or :
• il ne peut pas rencontrer $C$ en un sommet, car les sommets de $C$ sont $v$ (qui n'est pas dans $G^{\prime}$,
donc pas sur $\gamma$) et des sommets colorés $a$ ou $c$, alors que ceux de $\gamma$ sont colorés $b$ ou $d$ — et $a,b,c,d$
sont deux à deux distincts ;
• il ne peut pas rencontrer $C$ en un point intérieur d'une arête, car le tracé de $G$ est planaire : deux
arêtes ne se croisent pas ailleurs qu'en un sommet commun.
Contradiction ; donc $s_{4} \in/ E^{\prime}$.
Conclusion. On échange alors les couleurs $b$ et $d$ sur $E^{\prime}$. Exactement comme en **Q41** (avec la
paire $(b,d)$ au lieu de $(a,c)$), la coloration obtenue reste une $5$-coloration valide de $G^{\prime}$, car aucun
sommet hors de $E^{\prime}$ adjacent à $E^{\prime}$ n'est coloré $b$ ou $d$. Après échange, $s_{2}$ porte la couleur $d$, tandis
que $s_{4}$, qui n'est pas dans $E^{\prime}$, la conserve aussi ; les sommets $s_{1}$, $s_{3}$, $s_{5}$ (colorés $a$, $c$, $e$) ne sont pas
dans $E^{\prime}$ et gardent leurs couleurs. Les cinq voisins de $v$ portent donc les couleurs $a, d, c, d, e$ : la
couleur $b$ est libre. On attribue enfin la couleur $b$ au sommet $v$, ce qui fournit une $5$-coloration valide
de $G$.
Bilan de la récurrence. Pour $n \leq 5$, un graphe planaire à $n$ sommets est $5$-colorable : il suffit de
donner à chaque sommet une couleur différente. Pour l'hérédité, soit $G$ planaire à $n + 1$ sommets
( $n \geq 5$) et $v$ un sommet de degré $\leq 5$ ( **Q35**) ; $G^{\prime} = G-v$ est planaire à $n$ sommets, donc $5$-colorable.
Trois cas :
((iii)) $dd$ co $ee$ u $gg$ l $\left($ e $vv$ u $\right)$ r $\leq$ s $=$, i $45$ l :eentcordneescutluex uevnnoei **Q** sipn **4** os **0** uar;u $v$ m(moiênmsepaarrtgaugmenenttuqnue'ecnou **Q** le **4** u **0** r):;les voisins occupent au plus $4$

(iii) $deg(v) = 5$ et les cinq voisins portent cinq couleurs distinctes : si $s_{3} \in/ E$, on conclut par **Q41**
; sinon, on conclut par l'échange $(b,d)$ ci-dessus.
Dans tous les cas $G$ est $5$-colorable, ce qui achève la récurrence :

Tout graphe planaire est $5$-colorable.

$\square$

**Commentaire du correcteur.** Trois exigences pour cette question de synthèse. (i) Il faut
vraiment conclure, c'est-à-dire récapituler les cas et refermer la récurrence, et pas seulement traiter
le dernier. (ii) L'argument central est que la chaîne de Kempe $(b,d)$ ne peut pas franchir un cycle
entièrement colorié en $a$ et $c$ ; il faut dire pourquoi le franchissement est impossible et par un sommet,
et par une arête — c'est là que sert la planarité du tracé. (iii) Ce raisonnement est exactement celui
qu'Alfred Kempe avait cru pouvoir pousser jusqu'au théorème des quatre couleurs en 1879 ; comme
le rappelle l'énoncé, Percy Heawood y a trouvé une faille en 1890 — avec deux paires de couleurs à
échanger simultanément, les deux échanges interfèrent. Avec cinq couleurs, un seul échange suffit et
l'argument est correct.

**Récapitulatif des résultats principaux.**
• **Q** en **1** $\Theta$**–Q** $(n$ **6**$)$.: $0\vert1(0\vert1)^{\ast}$ ; automate déterministe à quatre états ; $L(\mathcal{A}_{l}) = \Sigma^{\ast}$ `let` $\Sigma^{\ast}$ ; analyse lexicale

• **Q7–Q8** : le langage des mots équilibrés n'est pas régulier (lemme de l'étoile) ; un compteur teste
le bon parenthésage en temps linéaire.
•• **QQ91–2Q–Q1115**: : $2$-rceoclhoerracbhlee e $\Leftarrow$ xh $\Rightarrow$ ausbtiivpearetni $\Theta\Leftarrow(\Rightarrow2_{\vert S\vert}$ s $($ a $\vert S$ n $\vert$ s $+$ cy $\vert$ c $A$ le $\vert))$ im. pair.

• **Q16–Q21** : file par deux piles ; `defile` en $\Theta(p)$ dans le pire cas, mais $\Theta(1)$ amorti ; entre $1$ et $4$
opérations de pile par élément.

• Qtra2n2s–pQos2a7ble: aubipcoalrocroautriosnenpparrofpoanrdceouurrseteanuxlagrgraepuhresenno $\Theta$ n $($ c $\vert S$ on $\vert$ n $+$ ex $\vert$ e $A$ s. $\vert)$, correcte et terminante,

• Qpo2ly8n–oQm3i0al :prrèest.our sur trace pour la $3$-coloration, en $O(\vert S\vert3^{\vert S\vert})$, borne atteinte à un facteur

• ;eQn $\vert$ 3 $A\Theta$ 1 $\vert$– $(\leq\vert$ Q $S2$ 3 $\vert)\vert$ 7 $S$. $\vert$:$-\sum4d$ d $e$ a $g$ n $(s$ s$)$ le $=$ c $\sum$ as $d$ b $e$ ip $g$ a $(f$ rt$)$ i $=$ (d $2$'o $\vert A$ ù $\vert K;_{3}$ f $o_{,3}$ rmnounlepdl'aEnualierre); ; $\vert A$ d $\vert$ eg $\leq$ ré $3\vert$ m $S$ i $\vert$ n$-$ im $6$ a(dl ' $\leq$ où $5K;^{5}$ Pnlaonnaprl-a2n-CaiOreL)

• Q38–Q39 : seul $G_{4}$ est planaire et $3$-colorable ; $C_{4}$, le diamant et $K_{4}$ réalisent les nombres
chromatiques $2$, $3$ et $4$ sur quatre sommets planaires.
• Q40–Q43 : théorème des cinq couleurs, par récurrence et échanges le long de chaînes de Kempe.
