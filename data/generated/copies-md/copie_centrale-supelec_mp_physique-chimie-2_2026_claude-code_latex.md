# Copie — Physique-chimie 2

Concours Centrale-Supélec, session 2026 — filière MP
Microscopie thermique à sonde locale

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié (parution attendue à
l'automne). Ce document a été rédigé à partir du seul énoncé et des programmes officiels de physiquechimie MPSI et MP (millésime 2021). Les blocs « Commentaire du correcteur » signalent les pièges
intrinsèques de chaque question, tels que le rédacteur les identifie ; ils n'attribuent aucune statistique,
aucune remarque et aucun barème à un jury.

**Thème et fil directeur.** Une micro-pointe de microscope à force atomique, taillée dans un fil de
Wollaston (âme de platine rhodié, gaine d'argent), sert de thermomètre-chauffage local : parcourue
par un courant, elle s'échauffe par effet Joule, et sa résistance électrique — donc la tension à ses
bornes — chute lorsqu'on l'approche d'un échantillon qui lui prend de la chaleur. Le sujet parcourt
la chaîne complète. La partie A fabrique la pointe : on dénude l'argent par attaque acide, ce qui
demande de lire un diagramme potentiel-pH de l'azote et de superposer le couple $Ag^{+}/Ag$. La partie
B modélise le filament en ailette thermique unidimensionnelle avec source volumique, calcule le profil
d'échauffement hors contact, puis en contact via deux conductances thermiques en série, et exploite
la saturation du signal pour remonter aux paramètres du contact. La partie C alimente la pointe en
courant alternatif : la puissance Joule oscille à $2\omega$, la tension porte donc une harmonique à $3\omega$ dont
la réponse en fréquence — plateau puis décroissance en $1/\omega$ — livre la longueur et le rayon réels de
la pointe, sans microscope électronique.
Le fil directeur est un même geste répété : la pointe est à la fois le chauffage et le capteur,
et toute l'information est dans la moyenne spatiale $\langle\theta\rangle$ de son échauffement, parce que c'est cette
moyenne, et elle seule, qui fixe sa résistance électrique.

**Carte stratégique.** La structure de l'énoncé, et non un barème, dicte l'ordre de traitement.
• La **partie A** (Q1–Q9) est explicitement indépendante des deux autres : c'est un exercice de
diagramme potentiel-pH auto-suffisant. Q5 et Q6 en sont le cœur ; tout le reste (Q7, Q8) en
découle. À traiter en premier si la chimie est un point fort, à sauter et à reprendre en fin d'épreuve
sinon.
• La **partie B** est fortement chaînée : Q13–Q16 fournissent $\theta_{hc}$, Q18 sa moyenne, et toute la fin
(Q23, Q25, Q26, puis Q30 et Q33 en partie C) réutilise $J$ et $L$. Une erreur de facteur en Q14 ou
Q16 se propage sur une quinzaine de questions : il faut vérifier Q16 en injectant la solution dans
l'équation, ce qui coûte deux lignes.
• Les deux questions à prise d'initiative sont **Q28** et **Q46** (numéros soulignés dans l'énoncé). Toutes
deux se traitent proprement à partir de résultats déjà établis (Q26 pour l'une, Q45 pour l'autre)
: ce ne sont pas des questions ouvertes sans appui, ce sont des exploitations. Elles méritent qu'on
y consacre du temps.
• La **partie C** se referme sur elle-même : Q34 est donnée, Q35 en découle par une intégration, et
Q36–Q40 ne sont que des limites. Un candidat pressé peut admettre Q34 et enchaîner Q35–Q42
sans perte.
• **Coquille de l'énoncé, signalée en Q36** : le développement limité fourni, $\frac{e^{x}-e^{-x}}{e^{x}+e^{-x}} = x - \frac{x^{3}}{6} +$
$o(x^{3})$, est faux — le terme cubique vaut $-x^{3}/3$. Cette erreur se propage à l'expression de $f_{c}$
donnée en Q40, d'un facteur $2$. La question Q36 ci-dessous établit le développement correct et en

donne une vérification physique indépendante.
## Partie A — Production de la pointe

**Question 1**

**Stratégie.** L'énoncé donne les colonnes du tableau périodique (15 pour l'azote, 16 pour l'oxygène)
: on en tire directement le nombre d'électrons de valence, $5$ pour N et $6$ pour O. On compte alors le
nombre total d'électrons de valence de chaque édifice (en ajoutant une charge pour les anions), on
le divise par deux pour obtenir le nombre de doublets, et on les répartit en respectant la règle de
l'octet — ou en identifiant l'écart à cette règle, ce qui est précisément la clef pour $NO$.
**Rédaction.** Décomptes des électrons de valence :

$NO_{3}^{-} : 5 + 3 \times 6 + 1 = 24 ($ 12 doublets$), NO_{2}^{-} : 5 + 2 \times 6 + 1 = 18 ($ 9 doublets$),$

$HNO_{3} : 1 + 5 + 3 \times 6 = 24 ($ 12 doublets$), HNO_{2} : 1 + 5 + 2 \times 6 = 18 ($ 9 doublets$),$

$NO : 5 + 6 = 11$ électrons, soit 5 doublets et **un électron célibataire**$.$

Les schémas de Lewis correspondants sont donnés figure 1. Dans les quatre premiers cas, l'azote et
les oxygènes satisfont la règle de l'octet ; l'azote, engagé dans quatre liaisons dans $NO_{3}^{-}$ et $HNO_{3}$,
y porte une charge formelle $+$, compensée par la charge $-$ d'un oxygène simplement lié. Pour $NO_{3}^{-}$
et $NO_{2}^{-}$, on peut écrire plusieurs schémas équivalents en permutant le rôle des atomes d'oxygène.

Le monoxyde d'azote possède un nombre impair d'électrons de valence : il est impossible de les
apparier tous. Son schéma de Lewis comporte donc un électron célibataire — l'azote ne respecte
pas la règle de l'octet (7 électrons autour de lui).

$NO$ est un radical : c'est son électron célibataire qui explique sa très forte réactivité.

$\square$

O O

$\oplus$ N $\oplus$ N
N N N O
O O $\ominus$ O O
O O O O
$\ominus \ominus \ominus$ H
$- -$ H
$NO_{3} NO_{2} HNO3 HNO2 NO$

Figure 1: Schémas de Lewis des espèces azotées de l'énoncé (traits gras : doublets non liants ; point
: électron célibataire). Les charges formelles sont indiquées. Seul $NO$ viole la règle de l'octet : c'est
un radical.

**Commentaire du correcteur.** Trois pièges. (i) L'énoncé impose que « les atomes d'oxygène
soient systématiquement liés à l'atome d'azote » : écrire un pont $O-O$ dans $NO_{3}^{-}$ est hors consigne.
(ii) Le proton acide de $HNO_{3}$ et de $HNO_{2}$ est porté par un oxygène, pas par l'azote : un schéma
$H-N$ est faux. (iii) La question demande une particularité, au singulier : la réponse est le nombre
impair d'électrons, donc le caractère radicalaire. Répondre « $NO$ est un gaz » ou « il est peu soluble
» ne répond pas à la question posée. Enfin, on ne peut pas conclure sur la géométrie de ces édifices
sans méthode de prévision : ce n'est pas demandé, il ne faut pas l'inventer.

**Question 2**

**Stratégie.** On écrit la réaction de l'acide sur l'eau, puis on compare son $pK_{a}$ à la borne inférieure
du domaine de pH du diagramme.

**Rédaction.** La dissolution de l'acide nitrique dans l'eau est une réaction acido-basique avec le
couple $H_{3}O^{+}/H_{2}O$ :

$HNO_{3}(aq) + H_{2}O(\ell) -\rightarrow NO_{3}^{-}(aq) + H_{3}O^{+}(aq)$

Sa constante d'équilibre vaut $K^{\circ} = 10^{-pKa} = 10^{1,4} \simeq 25 \gg 1$ : la réaction est quantitative, $HNO_{3}$
est un acide fort en solution aqueuse, nivelé par l'eau.
Sur un diagramme de prédominance en pH, $HNO_{3}$ ne prédomine que pour $pH < pK_{a} = -1,4$.
Or le diagramme fourni est tracé pour $pH \in [0;14]$ : le domaine de prédominance de $HNO_{3}$ est
entièrement hors de la fenêtre, seul $NO_{3}^{-}$ y subsiste.

$HNO_{3}$ n'a pas de domaine de prédominance pour $pH \geqslant 0 :$ il n'apparaît pas sur le diagramme.

$\square$

**Commentaire du correcteur.** La justification attendue est quantitative : c'est la comparaison
$pK_{a} = -1,4 < 0$ qui tranche, pas l'affirmation « l'acide nitrique est un acide fort, c'est bien connu
». Piège de signe : un $pK_{a}$ négatif signifie un $K_{a}$ grand, donc un acide fort — l'erreur inverse est
vite commise.

**Question 3**

**Stratégie.** Ici l'argument acido-basique ne suffit pas : $pK_{a} = 3,3 > 0$, donc $HNO_{2}$ prédominerait
pour $pH < 3,3$. Son absence du diagramme ne peut donc venir que de l'oxydoréduction : il faut
montrer que son domaine de stabilité rédox est vide, c'est-à-dire que $HNO_{2}$ se dismute. On écrit
pour cela les deux frontières dans lesquelles $HNO_{2}$ intervient, l'une comme réducteur, l'autre comme
oxydant, et on constate qu'elles sont dans le mauvais ordre.
**Rédaction.** Conventions de tracé : toute espèce dissoute est à $c^{0} = 0,1 mol \cdot L^{-1}$, les gaz à
$P^{0} = P^{\circ} = 1$ bar, et $\frac{RT ln10}{\mathcal{F}} = 0,06$ V.
$HNO_{2}$ comme réducteur — couple $NO_{3}^{-}/HNO_{2}$, $E_{1}^{\circ} = 0,94$ V :

$- + - \circ - 3$
$NO_{3} + 3H + 2e = HNO_{2} + H_{2}O, E = E_{1} + \frac{0,06}{2} log \frac{[NO_{3} ]h}{[HNO_{2}]} = 0,94 - 0,09pH,$

les concentrations, égales à $c^{0}$, se simplifiant. $HNO_{2}$ n'est stable que sous cette frontière.
$HNO_{2}$ comme oxydant — couple $HNO_{2}/NO$, $E_{2}^{\circ} = 1,00$ V :

$HNO_{2}+H^{+}+e^{-} = NO(g)+H_{2}O, E = E_{2}^{\circ}+0,06log \frac{[HNO_{2}]h}{P_{NO}/P^{\circ}} = 1,00+0,06log(0,1)-0,06pH = 0,94-0,06pH.$

$HNO_{2}$ n'est stable qu'au-dessus de cette seconde frontière.
Pour tout $pH > 0$ on a $0,94 - 0,09pH < 0,94 - 0,06pH$ : il faudrait que $E$ soit à la fois inférieur
à la plus basse des deux droites et supérieur à la plus haute. C'est impossible.

Le domaine de stabilité de $HNO_{2}$ est vide pour $pH > 0 : HNO_{2}$ se dismute, il n'apparaît pas sur le diagramme.

La réaction de dismutation, obtenue en combinant les deux demi-équations (une oxydation pour
deux réductions), s'écrit

$3HNO_{2}(aq) -\rightarrow NO_{3}^{-}(aq) + 2NO(g) + H^{+}(aq) + H_{2}O(\ell).$

$\square$

**Commentaire du correcteur.** Le piège est de recopier l'argument de la Q2 : $pK_{a} = 3,3$
est dans la fenêtre du diagramme, l'argument acido-basique ne peut donc pas conclure — c'est

d'ailleurs pourquoi l'énoncé pose deux questions séparées. Deuxième piège : comparer directement
$E_{2}^{\circ} = 1,00 > E_{1}^{\circ} = 0,94$ conclut correctement à la dismutation à $pH = 0$, mais les deux frontières
n'ayant pas la même pente, il faut vérifier que l'ordre se conserve sur tout le domaine ; c'est le calcul
ci-dessus, et il ne coûte que deux lignes. Enfin, ne pas oublier la convention $c^{0} = 0,1$ dans le terme
en $log$ du second couple : elle décale $E_{2}^{\circ}$ de $-0,06$ V, et c'est ce décalage qui fait coïncider les deux
droites en $pH = 0$.

**Question 4**

**Stratégie.** Après élimination de $HNO_{3}$ (Q2) et $HNO_{2}$ (Q3), il reste trois espèces pour trois domaines
: $NO_{3}^{-}$ ( $N$ au degré $+$ V), $NO_{2}^{-}$ ( $+$ III) et $NO$ ( $+$ II). On les place par nombre d'oxydation décroissant
vers le haut du diagramme, et on vérifie la cohérence avec la forme des domaines.
**Rédaction.** Le potentiel croît avec le pouvoir oxydant : le domaine situé en haut du diagramme
est celui de l'espèce la plus oxydée. Les nombres d'oxydation de l'azote sont $+$ V dans $NO_{3}^{-}$, $+$ III
dans $NO_{2}^{-}$ et $+$ II dans $NO$. Le domaine 2, seul domaine haut et s'étendant sur toute la gamme de
pH, est donc celui de $NO_{3}^{-}$. Le domaine 3, coincé entre deux frontières issues de $A$ et n'existant que
pour $pH > pH_{A}$, correspond à l'espèce intermédiaire ; le domaine 1, le plus bas, à l'espèce la plus
réduite :

domaine 1 $: NO(g) ;$ domaine 2 $: NO_{3}^{-}(aq) ;$ domaine 3 $: NO_{2}^{-}(aq).$

La forme du domaine 3 — un coin ouvert vers les pH élevés — est cohérente : par le même
raisonnement qu'en Q3, $NO_{2}^{-}$ n'est stable que si la frontière $NO_{2}^{-}/NO$ passe sous la frontière
$NO_{3}^{-}/NO_{2}^{-}$, ce qui n'est vrai qu'au-delà du point $A$ (cf. Q5 et Q7). $\square$

**Commentaire du correcteur.** L'erreur classique est d'attribuer les domaines dans l'ordre
des numéros, ou de placer $NO$ en haut « parce que c'est un gaz ». Le seul critère est le nombre
d'oxydation, et il doit être calculé, pas deviné : dans $NO_{2}^{-}$, $n.o.(N) = -1 + 2 \times 2 = +III$.

**Question 5**

**Stratégie.** Une frontière sépare deux domaines : on écrit la demi-équation électronique du couple
correspondant, on applique la relation de Nernst, puis les conventions de tracé ( $c^{0} = 0,1$ pour les
espèces dissoutes, $P^{\circ}$ pour $NO$).
**Rédaction.** Frontière 2/3 — couple $NO_{3}^{-}/NO_{2}^{-}$, $E^{\circ} = 0,84$ V. La demi-équation, équilibrée en
O par $H_{2}O$ et en H par $H^{+}$, s'écrit

$- + - - - 2$
$NO_{3} + 2H + 2e = NO_{2} + H_{2}O, E = 0,84 + \frac{0,06}{2} log \frac{[NO_{3} ]h}{[NO^{-}]}.$

$2$
Sur la frontière, $[NO_{3}^{-}] = [NO_{2}^{-}] = c^{0}$ : le rapport vaut 1 et il reste

$E_{2/3} = 0,84 - 0,06pH ($ en volts$).$

Frontière 1/3 — couple $NO_{2}^{-}/NO$, $E^{\circ} = 1,20$ V.

$- + - - \circ \circ 2$
$NO_{2} + 2H + e = NO(g) + H_{2}O, E = 1,20 + 0,06log \frac{([NO_{2} ]/c )(h/c )}{P_{NO}/P^{\circ}}.$

Sur la frontière, $[NO_{2}^{-}] = c^{0} = 0,1 mol \cdot L^{-1}$ et $P_{NO} = P^{0} = 1$ bar, d'où $log(0,1) = -1$ :

$E_{1/3} = 1,20 - 0,06 - 0,12pH = 1,14 - 0,12pH ($ en volts$).$

Contrôle graphique. En $pH = 14$ ces deux droites valent respectivement $0,84 - 0,84 = 0,00$ V et
$1,14 - 1,68 = -0,54$ V, ce qui est bien ce que l'on relève sur la figure 2 de l'énoncé. $\square$

**Commentaire du correcteur.** Trois vérifications à faire systématiquement. (i) Le signe de la
pente : les frontières descendent, donc le coefficient de $pH$ est négatif ; une pente $-0,06m/n$ où $m$
est le nombre de protons et $n$ le nombre d'électrons. (ii) La convention sur les gaz : $P_{NO} = 1$ bar
n'apporte rien, mais $[NO_{2}^{-}] = 0,1$ apporte le $-0,06$ V qui décale l'ordonnée à l'origine de $1,20$ à $1,14$.
L'oublier donne une droite parallèle mais décalée, et fait rater le point $A$ de la question suivante.
(iii) La lecture de la figure est un contrôle gratuit : deux valeurs relevées en $pH = 14$ valident ou
invalident les deux équations en dix secondes.

**Question 6**

**Stratégie.** $A$ est le point de concours des frontières : c'est l'intersection des deux droites de la Q5.
**Rédaction.** On résout $E_{2/3} = E_{1/3}$ :

$0,84 - 0,06pH = 1,14 - 0,12pH \Leftarrow\Rightarrow 0,06pH = 0,30 \Leftarrow\Rightarrow pH_{A} = 5,0,$

puis $E_{A} = 0,84 - 0,06 \times 5 = 0,54$ V.

$A = (pH_{A} = 5,0 ; E_{A} = 0,54 V)$

Contrôle. En $A$ les trois espèces coexistent, donc la frontière $NO_{3}^{-}/NO$ (qui sépare les domaines
2 et 1 pour $pH < pH_{A}$) doit aussi y passer. Le couple $NO_{3}^{-}/NO$ ( $E^{\circ} = 0,96$ V) donne $NO_{3}^{-}+4H^{+}+$
$3e^{-} = NO + 2H_{2}O$, soit

$E_{1/2} = 0,96 + \frac{0,06}{3} log\bigl(0,1h^{4}\bigr) = 0,96 - 0,02 - 0,08pH = 0,94 - 0,08pH,$

qui vaut $0,94 - 0,40 = 0,54$ V en $pH = 5$ : la droite passe bien par $A$, et son ordonnée à l'origine
$0,94$ V correspond au point de départ de la frontière supérieure gauche lue sur la figure 2. $\square$

$E$ (V)

$p1H.0 = 2,5 -$
2 : $NO_{3}$
$\frac{Ag^{+}/Ag :}{A(5; 0,54)}$
$E = 0,74$ V

$0.5$

1 : $NO(g)$
$pH$
0 2 4 6 8 10 12$-$ 14
3 : $NO_{2}$

$-0.5$ attaque de $Ag$ possible

Figure 2: Diagramme potentiel-pH de l'azote reconstruit à partir des questions Q5 et Q6 (conventions
$c^{0} = 0,1 mol \cdot L^{-1}$, $P^{0} = 1$ bar, $T = 298$ K), avec superposition de la frontière $Ag^{+}/Ag$ (Q8). Les
domaines de $Ag$ et de $NO_{3}^{-}$ sont disjoints pour $pH < 2,5$.

**Commentaire du correcteur.** La valeur $pH_{A} = 5$ est ronde : c'est un indice de justesse, et
la lecture graphique la confirme. Le contrôle par la troisième frontière (qui n'est pas demandé) est
peu coûteux et sécurise les questions Q7 et Q8, qui en dépendent toutes deux.

**Question 7**

**Stratégie.** L'espèce du domaine 3 est $NO_{2}^{-}$. Son domaine n'existe que pour $pH > pH_{A}$ : en deçà,
comme pour $HNO_{2}$ en Q3, les deux frontières s'inversent et le domaine devient vide. On écrit alors
la réaction que subit une espèce dont le domaine est vide : une dismutation.
**Rédaction.** Pour $pH < pH_{A} = 5$, on a $E_{1/3} = 1,14 - 0,12pH > E_{2/3} = 0,84 - 0,06pH$ : il
faudrait que $E$ soit à la fois au-dessus de $E_{1/3}$ (pour que $NO_{2}^{-}$ ne soit pas réduit) et au-dessous de
$E_{2/3}$ (pour qu'il ne soit pas oxydé), ce qui est impossible. $NO_{2}^{-}$ n'a donc pas de domaine de stabilité
et se dismute : il est à la fois oxydé en $NO_{3}^{-}$ et réduit en $NO$. En combinant une oxydation (2
électrons cédés) et deux réductions (1 électron capté chacune) :

$\Bigl\{NO_{2}^{-}\bigl( + H_{2 -}O -\rightarrow_{+}NO_{3 -}^{-}+ 2H^{+} + 2e^{-} \bigr)$

$2 \times NO_{2} + 2H + e -\rightarrow NO + H_{2}O$

$- + -$
$\frac{3NO_{2} (aq) + 2H (aq) -\rightarrow NO_{3} (aq) + 2NO(g) + H_{2}O(\ell)}{- + -}$

rséoaitc,tieonnfdaeisa **d** n **i** t **sm** ap **u** p **t** a **a** r **t** a **i** î **o** t **n** re(ll''iaoznotoexo $+$ nIiIuImse, $3$ ré $N$ p $O$ a $r_{2}$ tit $+$ e $2$ n $H+_{3}$ V $O$ et $\rightarrow+$ I $N$ I) $O$. $3 + 2NO(g) + 3H_{2}O$. C'est un $\square$ e

**Commentaire du correcteur.** Vérifier l'équilibrage avant d'encadrer : 6 atomes d'oxygène à
gauche, $3 + 2 + 1 = 6$ à droite ; 2 hydrogènes de chaque côté ; charge $-3 + 2 = -1$ à gauche, $-1$ à
droite. Le vocabulaire est sanctionné : « dismutation » (une espèce donne deux, l'une plus oxydée,
l'autre plus réduite), à ne pas confondre avec « médiamutation », qui est la réaction inverse.

**Question 8**

**Stratégie.** Superposer au diagramme de l'azote la frontière du couple $Ag^{+}/Ag$, tracée avec la même
convention. L'attaque est thermodynamiquement favorisée là où le domaine du métal ( $Ag$, sous sa
frontière) et celui de l'oxydant sont disjoints. On calcule ensuite $K^{\circ}$ par la relation entre constante
d'équilibre et potentiels standard.
**Rédaction.** Frontière $Ag^{+}/Ag$. $Ag^{+}+e^{-} = Ag(s)$, $E^{\circ} = 0,80$ V ; l'argent est un solide (activité
1) et $[Ag^{+}] = c^{0} = 0,1$ :
$E_{Ag} = 0,80 + 0,06log(0,1) = 0,74 V,$

frontière horizontale (aucun proton dans la demi-équation), tracée en pointillés sur la figure 2.
L'argent métallique est stable sous cette droite.
Domaine d'attaque. Le seul oxydant susceptible d'attaquer $Ag$ est l'espèce du haut du
diagramme, $NO_{3}^{-}$, apportée avec des protons par l'acide nitrique. Les domaines de $Ag$ et de $NO_{3}^{-}$
sont disjoints lorsque la frontière basse de $NO_{3}^{-}$ est au-dessus de $0,74$ V. Pour $pH < pH_{A}$ cette
frontière est $E_{1/2} = 0,94 - 0,08pH$ (cf. Q6), d'où

$0,94 - 0,08pH > 0,74 \Leftarrow\Rightarrow pH < 2,5 :$ attaque par l' **acide nitrique**

(Pour $pH > 2,5$ les domaines se recouvrent et la réaction n'est plus favorisée ; l'acide nitreux, lui,
est exclu puisqu'il ne survit pas en solution, cf. Q3.)
Équation bilan. L'oxydant est $NO_{3}^{-}$ en milieu acide, réduit en $NO$ ; le réducteur est $Ag(s)$ :

$3Ag(s) + NO_{3}^{-}(aq) + 4H^{+}(aq) -\rightarrow 3Ag^{+}(aq) + NO(g) + 2H_{2}O(\ell)$

Constante d'équilibre. Pour une réaction d'oxydoréduction échangeant $n$ électr $o_{\circ}$ ns en $t_{\circ}$ re deux
couples de potentiels standard $E_{ox}^{\circ}$ (l'oxydant) et $E_{red}^{\circ}$ (le réducteur), $log K^{\circ} = \frac{n(E_{ox} - E_{red})}{0,06}$. Ici

$n = 3$, $E^{\circ}(NO_{3}^{-}/NO) = 0,96$ V et $E^{\circ}(Ag^{+}/Ag) = 0,80$ V :

$log K^{\circ} = \frac{3 \times (0,96 - 0,80)}{0,06} = \frac{0,48}{0,06} = 8, K^{\circ} = 1 \times 10^{8}$

La réaction est quantitative : l'attaque de la gaine d'argent par l'acide nitrique concentré est
effectivement le procédé de dénudation. $\square$

**Commentaire du correcteur.** (i) Ne pas confondre les deux niveaux : la frontière ( $0,74$ V, qui
dépend de la convention $c^{0} = 0,1$) sert à délimiter le domaine de pH ; le potentiel standard ( $0,80$ V)
sert à calculer $K^{\circ}$, qui est une grandeur thermodynamique indépendante de toute convention de
tracé. Utiliser $0,74$ dans le calcul de $K^{\circ}$ est une faute. (ii) Le couple réducteur de $NO_{3}^{-}$ à retenir
est $NO_{3}^{-}/NO$ et non $NO_{3}^{-}/NO_{2}^{-}$, puisque pour $pH < pH_{A}$ le nitrite est instable. (iii) Vérifier
l'équilibrage des électrons : $3 \times 1 = 3$ cédés par l'argent, $3$ captés par le nitrate.

**Question 9**

**Stratégie.** Une électrolyse impose le sens des transformations par un générateur : la borne $+$ fixe
l'anode, siège de l'oxydation. Ici on veut oxyder l'argent : le fil de Wollaston doit donc être l'anode,
l'électrode de platine étant la cathode. On précise ensuite les réactions et le sens du courant, puis
on justifie l'intérêt du procédé en le comparant à l'attaque chimique spontanée de la Q8.
**Rédaction.** Le montage est celui de la figure 3 : les deux électrodes plongent dans le bain
d'acide nitrique dilué et sont reliées à un générateur imposant la tension (ou le courant).
Anode (électrode reliée à la borne $+$, siège de l'oxydation) : le fil de Wollaston.

$Ag(s) -\rightarrow Ag^{+}(aq) + e^{-}.$

Cathode (borne $-$, siège de la réduction) : l'électrode de platine, sur laquelle se réduit l'oxydant du
milieu, l'acide :

$2H^{+}(aq) + 2e^{-} -\rightarrow H_{2}(g)$ (dégagement gazeux visible).

Sens du courant : dans le circuit extérieur, le courant conventionnel sort de la borne $+$ du générateur,
entre dans l'électrolyte par l'anode (fil de Wollaston), traverse la solution de l'anode vers la cathode
et revient au générateur par le platine. Les électrons circulent en sens inverse dans les fils.
Intérêt. Quatre arguments, tous vérifiables sur ce qui précède :
• **Contrôle quantitatif.** La loi de Faraday relie la quantité d'argent dissous à la charge : $n(Ag) =$
$\frac{I \Delta t}{\mathcal{F}}$. En imposant $I$ et $\Delta t$, on choisit la longueur dénudée, donc $2L$ — paramètre géométrique

dont la partie C montre qu'il gouverne toute la mesure. L'attaque chimique spontanée, elle, n'est
contrôlée que par le temps d'immersion et la cinétique.
• **Élargissement des conditions.** L'attaque spontanée n'est possible que pour $pH < 2,5$ (Q8),
c'est-à-dire en acide concentré. L'électrolyse, qui force la réaction, fonctionne dans un bain
beaucoup plus dilué, donc moins agressif pour le filament et plus lent, donc plus fin à régler.
• **Sélectivité.** Le platine est bien plus noble que l'argent ; en imposant une tension modérée, on
n'oxyde que l'argent. L'attaque s'arrête donc d'elle-même lorsque le filament de platine est atteint.
• **Détection de la fin.** La disparition de l'argent au contact de l'électrolyte se traduit par une
variation brutale du courant (à tension imposée) : on dispose d'un signal d'arrêt, alors que
l'attaque chimique se surveille à l'œil.
$\square$

$+ -$
fil de W $\frac{I}{de, +)}$ ollaston platine
( **ano** générate( **c** u **a** r **thode**, $-$)

sens du courant dans l'électrolyte
$Ag \rightarrow$ (o $A$ xy $gd^{+}$ a $+$ tio $en^{-}$) $2$ (r $H$ é $d^{+}$ u $+$ ct $2$ io $en^{-}$) $\rightarrow H^{2}$

bain d'acide nitrique dilué ( $H^{+}, NO_{3}^{-}$)

Figure 3: Électrolyse de dénudation. Le fil de Wollaston est l'anode : l'argent y est oxydé en $Ag^{+}$
et passe en solution, dégageant le filament de platine. La charge imposée fixe la quantité d'argent
dissoute, donc la longueur dénudée $2L$.

**Commentaire du correcteur.** La faute qui coûte tous les points est l'inversion anode/cathode.
Le repère sûr : **anode** = **oxydation** (les deux commencent par une voyelle) ; dans un électrolyseur,
l'anode est reliée à la borne $+$ du générateur — contrairement à une pile, où l'anode est le pôle $-$.
Deuxième point : le schéma doit porter le **sens du courant** tel qu'il est explicitement demandé, dans
le circuit extérieur **et** dans l'électrolyte. Troisième point : « justifier son intérêt » n'est pas satisfait
par « c'est plus rapide » ; l'argument attendu est le contrôle par la charge électrique, que la loi de
Faraday rend quantitatif.
## Partie B — Mesures thermiques en régime continu

**I — Principe de la mesure**

**Question 10**

**Stratégie.** Le filament est un cylindre homogène de longueur totale $2L$ et de section $S$ constante
: la résistance d'un tel conducteur est $\rho\ell/S$. Attention à la longueur : l'énoncé appelle $L$ la **demi**longueur.
**Rédaction.** Le filament s'étend de $x = -L$ à $x = +L$, soit une longueur $\ell = 2L$, et sa section
vaut $S = \pi R^{2}$. À la température uniforme $T_{0}$, sa résistivité est $\rho_{0}$, d'où

$R = \frac{\rho_{0} (2L)}{S} = \frac{2\rho_{0}L}{\pi R^{2}}$
$\frac{0}{-7}$

Application numérique avec $\rho_{0} = 1,9 \times 10 \Omega \cdot m$, $L = 100 \mu m$ et $R = 2,5 \mu m$ :

$S = \pi(2,5 \times 10^{-6})^{2} = 1,96 \times 10^{-11} m^{2}, R_{0} = \frac{1,9 \times 10^{-7} \times 2,00 \times 10^{-4}}{1,96 \times 10^{-11}} = 1,94 \Omega.$

$R_{0} \simeq 1,9 \Omega$
$\square$

**Commentaire du correcteur.** L'erreur d'un facteur 2 (prendre $\ell = L$) est la plus fréquente
et se paie deux fois, puisque $R_{0}$ resservira en Q12, Q31, Q32 et Q46. Contrôle d'homogénéité :
$[\rho_{0} \ell/S] = \Omega \cdot m \times m/m^{2} = \Omega$. Contrôle d'ordre de grandeur : quelques ohms pour un fil métallique
de $200 \mu m$ et $5 \mu m$ de diamètre, c'est plausible — un fil de cuivre de section millimétrique et de
$200 \mu m$ de long ferait, lui, $3 \times 10^{-6} \Omega$.

**Question 11**

**Stratégie.** Les fils de Wollaston sont en série avec le filament : la tension mesurée se répartit
proportionnellement aux résistances. Il suffit de comparer $R_{W}$ à $R_{0}$.
**Rédaction.** Le courant $I_{0}$ traverse successivement les fils de Wollaston et le filament, montés
en série. La tension aux bornes de la pointe est donc $U = (R_{W} +R_{p})I_{0}$ où $R_{p} \simeq R_{0}$ est la résistance
du filament. L'écart relatif entre $U$ et la tension $R_{p}I_{0}$ aux bornes du seul filament vaut

$\frac{R_{W}}{R_{W} + R_{p}} \simeq \frac{R_{W}}{R_{0}} = \frac{1,5 \times 10^{-3}}{1,9} \simeq 8 \times 10^{-4},$

soit moins de $0,1 \%$.

$R_{W} \ll R_{0} \Rightarrow$ la tension mesurée est celle du filament à $10^{-3}$ près.

La raison physique : l'argent est bien meilleur conducteur que le platine rhodié, et la gaine de
Wollaston a une section très supérieure à celle du filament dénudé. $\square$

**Commentaire du correcteur.** La question dit « justifier » : une comparaison numérique
chiffrée est exigée, l'affirmation « $R_{W}$ est négligeable » ne suffit pas. Ce résultat est ce qui autorise,
dans toute la suite, à identifier la résistance de la pointe à celle du filament — il faut donc l'établir,
pas le postuler.

**Question 12**

**Stratégie.** On modélise la pointe par une résistance $R_{0}(1 + a\langle\theta\rangle)$, comme l'énoncé l'autorise, on
écrit la loi d'Ohm à courant imposé $I_{0}$, et on soustrait les deux situations. La linéarité de la moyenne
fait le reste.
**Rédaction.** D'après l'énoncé, la résistance de la pointe portée au profil d'échauffement $\theta(x)$
vaut, en utilisant la résistivité effective $\rho_{0}(1 + a\langle\theta\rangle)$ et le résultat de la Q10,

$R_{p} = \frac{\rho_{0}(1 + a\langle\theta\rangle)2L}{S} = R_{0}\bigl(1 + a\langle\theta\rangle\bigr).$

Le courant $I_{0}$ est imposé et ne change pas lors de la mise en contact (c'est ce que vérifiera la Q44
pour le montage réel : la variation relative de $I_{0}$ est inférieure à $1 \%$ même pour un doublement de
$R_{p}$). La tension aux bornes de la pointe vaut donc $U = R_{p}I_{0}$, à quoi s'ajoute la contribution $R_{W}I_{0}$
des fils de Wollaston, indépendante de la température du filament et donc identique dans les deux
situations. En soustrayant :

$\Delta U_{DC} = U_{ec} - U_{hc} = R_{0}I_{0} a\bigl(\langle\theta_{ec}\rangle - \langle\theta_{hc}\rangle\bigr).$

La moyenne $\langle\cdot\rangle = \frac{1}{2L} \int^{L}_{-L}(\cdot)dx$ est linéaire, donc $\langle\theta_{ec}\rangle - \langle\theta_{hc}\rangle = \langle\theta_{ec} - \theta_{hc}\rangle = \langle\Delta\theta\rangle$ :

$\Delta U_{DC} = aR_{0} I_{0} \langle\Delta\theta\rangle$

La tension mesurée est bien proportionnelle à $\langle\Delta\theta\rangle$, le coefficient $aR_{0}I_{0}$ étant connu. $\square$

**Commentaire du correcteur.** Deux points portent la question. (i) Il faut dire, et non sousentendre, que $I_{0}$ est le même avant et après contact : sans cela $\Delta U$ contiendrait un terme $R_{0}\Delta I$ et
la proportionnalité tomberait. (ii) L'égalité $\langle\theta_{ec}\rangle - \langle\theta_{hc}\rangle = \langle\Delta\theta\rangle$ n'est pas une évidence de notation
: c'est la linéarité de l'intégrale, qu'il faut invoquer. On notera enfin que $\Delta U_{DC} < 0$ (la pointe se
refroidit au contact, cf. Q26) : c'est bien une chute de tension.

**II — Échauffement hors contact**

**Question 13**

**Stratégie.** Bilan d'énergie interne sur une tranche du filament comprise entre $x$ et $x + dx$, en
régime quelconque. Le programme limite l'établissement au cas d'une seule variable d'espace : c'est
exactement la situation ici, puisque toute section est isotherme. Les entrées et sorties se font par
conduction aux deux faces, plus une création volumique par effet Joule.
**Rédaction.** Système : la tranche de filament comprise entre les abscisses $x$ et $x+dx$, de volume
$S dx$ et de masse $\mu S dx$, considérée comme un solide indéformable (le travail des forces de pression
est nul).
Le premier principe pour ce système, pendant $dt$, s'écrit $dU = \delta Q+\delta W_{Joule}$, soit en divisant par
$dt$ :
$\mu cS dx \frac{\partial T}{\partial t} = \Phi(x,t) - \Phi(x + dx,t) + p_{J,lin} dx,$

où $\Phi(x,t) = j_{x}(x,t)S$ est le flux thermique conductif entrant par la face d'abscisse $x$, et $p_{J,lin}dx$ la
puissance Joule dissipée dans la tranche. Les échanges latéraux avec l'air et le rayonnement sont
négligés d'après l'énoncé : les seules faces d'échange sont les deux sections droites.
Un développement au premier ordre donne $\Phi(x) - \Phi(x + dx) = -\frac{\partial\Phi}{\partial x} dx = -S\frac{\partial j_{x}}{\partial x-}dx$. La loi de

Fourier, valable dans un solide isotrope de conductivité $\lambda$ uniforme, s'écrit $\vec{\jmath} = -\lambda g-ra\rightarrow dT$, soit ici

$j_{x} = -\lambda \frac{\partial T}{\partial x}$, d'où

$-S\frac{\partial j_{x}}{\partial x} = \lambda S \frac{\partial^{2}T}{\partial x^{2}}.$

En reportant et en simplifiant par $dx$ :

$\mu cS \frac{\partial T}{\partial t} = \lambda S \frac{\partial^{2}T}{\partial x^{2}} + p_{J,lin}$

$\square$

$p_{J,lin} dx$ (effet Joule)
thermostat thermostat

$\Phi(x) \Phi(x + dx)$
$T_{0} T_{0}$

$\frac{\mu cSdx}{-L 0 x x + dx L} x$

Figure 4: Bilan d'énergie interne sur la tranche $[x,x + dx]$ du filament modélisé en ailette. Les
extrémités $x = \pm L$ sont maintenues à $T_{0}$ par les fils de Wollaston ; les échanges latéraux sont
négligés.

**Commentaire du correcteur.** Les trois exigences d'un bilan thermique bien conduit : définir
explicitement le système (une tranche, pas « le filament »), écrire les flux entrant et sortant avec
leur orientation, et n'invoquer la loi de Fourier qu'après. Erreur classique : oublier le signe $-$ de
la loi de Fourier, ce qui donne une équation antidiffusive $\partial_{t}T = -D \partial_{x}^{2}T$, physiquement absurde.
Autre piège : l'énoncé demande le régime quelconque, donc le terme $\partial T/\partial t$ doit figurer — c'est lui
qui servira en partie C.

**Question 14**

**Stratégie.** On applique la loi de Joule à la même tranche, dont la résistance électrique s'obtient
comme en Q10.
**Rédaction.** La tranche $[x,x + dx]$, de résistivité $\rho_{0}$ (les variations avec la température sont
négligées) et de section $S$, a pour résistance $dR = \rho_{0} dx/S$. Parcourue par $I_{0}$, elle dissipe par effet
$2 2$
Joule la puissance $dP = dRI_{0} = \frac{\rho_{0}I_{0}}{S} dx$, d'où la puissance linéique

$2$
$p_{J,lin} = \frac{dP}{dx} = \frac{\rho_{0}I_{0}}{S}$

Contrôle : la puissance totale $2Lp_{J,lin} = \frac{2\rho_{0}L}{S}I_{0}^{2} = R_{0}I_{0}^{2}$, ce qui est bien la loi de Joule pour le

filament entier. $\square$

**Commentaire du correcteur.** Le contrôle par la puissance totale est ce qui protège de l'erreur
classique $p_{J,lin} = \rho_{0}I_{0}^{2}/S^{2}$ (obtenue en confondant densité linéique et densité volumique de puissance
: $p_{vol} = \rho_{0}j^{2} = \rho_{0}I_{0}^{2}/S^{2}$, et $p_{lin} = S p_{vol}$). Il est homogène : $[\rho_{0}I_{0}^{2}/S] = \Omega \cdot m \cdot A^{2}/m^{2} = W \cdot m^{-1}$.

**Question 15**

**Stratégie.** On reporte Q14 dans Q13 en régime permanent ( $\partial_{t}T = 0$), et on remarque que $T$ et
$\theta = T - T_{0}$ ont les mêmes dérivées spatiales puisque $T_{0}$ est une constante.
**Rédaction.** En régime permanent, $\partial T/\partial t = 0$ et $T$ ne dépend que de $x$. Comme $T_{0}$ est
constante, $\frac{d \theta_{hc}}{dx^{2}} = \frac{d^{2}T}{dx^{2}}$. L'équation de la Q13 devient
$2$

$2 2 2 2$
$0 = \lambda S \frac{d \theta_{hc}}{dx^{2}} + \frac{\rho_{0}I_{0}}{S},$ soit $\frac{d \theta_{hc}}{dx^{2}} = - \frac{\rho_{0}I_{0}}{\lambda S^{2}} = -J$

avec $J = \frac{\rho_{0}}{\lambda S^{2}}I_{0}^{2}$, en accord avec la notation introduite par l'énoncé en Q16, et $[J] = K \cdot m^{-2}$.

Conditions aux limites : les fils de Wollaston se comportent en thermostats à $T_{0}$, donc $\theta_{hc}(-L) =$
$\theta_{hc}(L) = 0$. $\square$

**Commentaire du correcteur.** Poser $\theta = T -T_{0}$ et vérifier que la dérivée seconde est inchangée
coûte une ligne et évite l'erreur de traîner $T_{0}$ dans l'équation. Il faut rappeler ici les conditions aux
limites : une équation différentielle du second ordre sans conditions ne détermine rien, et c'est la
Q16 qui en dépend.

**Question 16**

**Stratégie.** Double primitivation, puis détermination des deux constantes par les conditions aux
limites. La parité du problème permet d'anticiper $A = 0$, mais on le démontre.
**Rédaction.** L'intégration de $\theta_{hc}^{\prime\prime} = -J$ donne $\theta_{hc}^{\prime}(x) = -Jx + A$ puis

$\theta_{hc}(x) = -\frac{J}{2}x^{2} + Ax + B,$

qui est bien la forme annoncée. Les conditions $\theta_{hc}(\pm L) = 0$ s'écrivent

$-\frac{J}{2}L^{2} + AL + B = 0$ et $- \frac{J}{2}L^{2} - AL + B = 0.$

La différence donne $2AL = 0$, donc $A = 0$ ; la somme donne alors $B = \frac{JL^{2}}{2}$ :

$A = 0, B = \frac{JL^{2}}{2}, \theta_{hc}(x) = \frac{J}{2}\bigl(L^{2} - x^{2}\bigr)$

Vérification : $\theta_{hc}^{\prime\prime} = -J \checkmark$, $\theta_{hc}(\pm L) = 0 \checkmark$, et $\theta_{hc} \geqslant 0$ sur $[-L,L]$ — le filament est bien plus chaud
que ses extrémités. $\square$

**Commentaire du correcteur.** $A = 0$ traduit la symétrie du problème ( $x \mapsto -x$ laisse
l'équation et les conditions invariantes, donc la solution, unique, est paire). L'invoquer est légitime,
mais il faut alors dire pourquoi l'unicité est acquise — la démonstration par les deux conditions
aux limites est plus courte et sans faille. C'est ici qu'il faut vérifier son résultat, car $J$, $L$ et cette
parabole irriguent une quinzaine de questions.

**Question 17**

**Stratégie.** $\theta_{hc}$ est une parabole ; il suffit d'en donner le sommet, les zéros et la tangente horizontale
au centre, en portant les valeurs sur les axes.
**Rédaction.** $\theta_{hc}$ est une parabole de concavité tournée vers le bas (coefficient $-J/2 < 0$), paire,
s'annulant en $x = \pm L$ et maximale en $x = 0$ où

$\theta_{hc}(0) = \frac{JL^{2}}{2} = \theta_{max}$ (tangente horizontale, puisque $\theta_{hc}^{\prime}(0) = 0$)$.$

Les pentes aux extrémités valent $\theta_{hc}^{\prime}(\mp L) = \pm JL$. Le tracé est donné figure 6 (courbe en trait
plein). $\square$

**Commentaire du correcteur.** Un tracé de concours doit porter : les deux axes nommés avec
leur unité, l'échelle, les points remarquables ( $\pm L$, le maximum $JL^{2}/2$) et la tangente horizontale au
sommet. Une parabole « à main levée » sans graduation ni valeur du maximum ne vaut rien. Piège
: ne pas confondre le maximum $JL^{2}/2$ et la moyenne $JL^{2}/3$ de la question suivante.

**Question 18**

**Stratégie.** Intégration directe de la parabole sur $[-L,L]$, puis application numérique en calculant
d'abord $J$.
**Rédaction.**

$\langle\theta_{hc}\rangle = \frac{1}{2L} \int_{-L}^{L} \frac{J}{2}(L^{2} - x^{2})dx = \frac{J}{4L} \bigl[L^{2}x - \frac{x^{3}}{3}\bigr]_{-L}^{L} = \frac{J}{4L} \cdot \frac{4L^{3}}{3},$

$2 2$
$\langle\theta_{hc}\rangle = \frac{JL^{2}}{3} = \frac{\rho_{0}I_{0}L}{3\lambda S^{2}} = \frac{2}{3} \theta_{max}$

Application numérique pour $I_{0} = 50$ mA. Avec $S = 1,96\times10^{-11} m^{2}$, donc $S^{2} = 3,86\times10^{-22} m^{4}$
: $2$
$J = \frac{\rho_{0}I_{0}}{\lambda S^{2}} = \frac{1,9 \times 10^{-7} \times (5,0 \times 10^{-2})^{2}}{38 \times 3,86 \times 10^{-22}} = \frac{4,75 \times 10^{-10}}{1,46 \times 10^{-20}} = 3,24 \times 10^{10} K \cdot m^{-2},$

$\langle\theta_{hc}\rangle = \frac{3,24 \times 10^{10} \times (10^{-4})^{2}}{3} = \frac{3,24 \times 10^{2}}{3}, \langle\theta_{hc}\rangle \simeq 1,1 \times 10^{2} K$

soit un échauffement moyen d'environ $108 K$, et un maximum au centre $\theta_{max} = \frac{3}{2}\langle\theta_{hc}\rangle \simeq 160$ K
(température centrale voisine de $180 \circ C$). $\square$

**Commentaire du correcteur.** La valeur est physiquement crédible et il faut le dire : la pointe
doit être nettement plus chaude que l'échantillon pour qu'un flux mesurable s'établisse, mais rester
loin de la fusion du platine ( $1770 \circ C$). Contrôle utile : $a\langle\theta_{hc}\rangle = 1,66 \times 10^{-3} \times 108 \simeq 0,18$, c'est-àdire une élévation de résistance de $18 \%$ — significative, mesurable, et compatible avec l'hypothèse
de linéarisation. Erreur classique : confondre la moyenne $JL^{2}/3$ avec la demi-somme des valeurs
extrêmes, ou avec $\theta_{max}$.

**III — Mesure du flux transmis au contact**

**Question 19**

**Stratégie.** Dans l'échantillon, le transfert est radial à partir de la demi-boule isotherme : c'est un
problème de conduction stationnaire à une seule variable d'espace en géométrie sphérique, donc au
programme. On écrit la conservation du flux à travers une demi-sphère de rayon $r$ quelconque, on
intègre la loi de Fourier, et on identifie la conductance.
**Rédaction.** Conservation du flux. En régime permanent et sans source dans l'échantillon, le
flux thermique traversant toute demi-sphère de rayon $r \geqslant b$ centrée sur le contact est le même, égal
à $\Phi$ (bilan d'énergie sur la coquille hémisphérique comprise entre $r$ et $r + dr$ : ce qui entre sort).
L'aire d'une demi-sphère est $2\pi r^{2}$, et par symétrie $\vec{\jmath} = j_{r}(r)\vec{u}_{r}$, d'où

$\Phi = j_{r}(r) \times 2\pi r^{2}$ (indépendant de $r$)$.$

Loi de Fourier. $j_{r} = -\lambda_{e}\frac{dT}{dr}$, donc

$\frac{dT}{dr} = -\frac{\Phi}{2\pi\lambda_{e}r^{2}} =\Rightarrow T(r) = \frac{\Phi}{2\pi\lambda_{e} r} +$ cte$.$

Conditions aux limites. $T(r \rightarrow \infty) = T_{0}$ fixe la constante à $T_{0}$ ; et $T(b) = T_{1}$ donne

$T_{1} - T_{0} = \frac{\Phi}{2\pi\lambda_{e} b} =\Rightarrow \Phi = 2\pi\lambda_{e} b(T_{1} - T_{0}).$

Par définition d'une conductance thermique ( $\Phi = G_{e} \Delta T$) :

$G_{e} = 2\pi\lambda_{e} b$

Contrôle d'homogénéité : $[\lambda_{e} b] = W \cdot m^{-1} \cdot K^{-1} \times m = W \cdot K^{-1}$. $\square$

**Commentaire du correcteur.** (i) L'aire est $2\pi r^{2}$ et non $4\pi r^{2}$ : l'épanouissement se fait dans
un demi-espace, l'échantillon occupant $z < 0$. Ce facteur 2 est l'unique difficulté de la question. (ii)
La conservation du flux doit être justifiée (régime permanent, pas de source), c'est elle qui permet de
sortir $\Phi$ de l'intégration. (iii) La convergence de l'intégrale à l'infini est ce qui rend la conductance
finie en géométrie sphérique — en géométrie cylindrique ou plane, la résistance d'épanouissement
jusqu'à l'infini divergerait. C'est un point remarquable du modèle et il mérite d'être signalé.

**Question 20**

**Stratégie.** Le flux part de la pointe (échauffement $\theta_{ec}(0)$) et rejoint l'infini (échauffement nul)
en franchissant successivement deux obstacles : le contact ( $G_{c}$) puis l'épanouissement ( $G_{e}$). Deux
conductances en série s'associent comme deux résistances en série, par analogie électrocinétique.
**Rédaction.** Notons $\theta_{1} = T_{1} - T_{0}$ l'échauffement de la demi-boule. En régime permanent, le
même flux $\Phi$ traverse le contact puis l'échantillon :

$\Phi = G_{c}\bigl(\theta_{ec}(0) - \theta_{1}\bigr)$ et $\Phi = G_{e} \theta_{1}.$

En éliminant $\theta_{1} = \Phi/G_{e}$ dans la première :

$\Phi\bigl(1 + \frac{G_{c}}{G_{e}}\bigr) = G_{c} \theta_{ec}(0) =\Rightarrow \Phi = \frac{1}{+}_{\frac{1}{G_{c}} \frac{1}{G_{e}}} \theta_{ec}(0).$

Le flux est donc bien proportionnel à $\theta_{ec}(0)$, $\Phi = G\theta_{ec}(0)$, avec, en reportant $G_{e} = 2\pi\lambda_{e}b$ :

$\frac{1}{G} = \frac{1}{G_{c}} + \frac{1}{2\pi\lambda_{e}b}$ soit $G = \frac{2\pi\lambda_{e} bG_{c}}{2\pi\lambda_{e} b + G_{c}}$

Les résistances thermiques $1/G_{c}$ et $1/G_{e}$ s'ajoutent : c'est la loi d'association en série, applicable ici
parce que le même flux traverse les deux éléments. $\square$

filament $\theta_{ec}(0)$ en $x = 0$

$\Phi G_{c}$ (contact)
$\frac{0}{T_{1} b}T \rightarrow T$ à l'infini

échantillon, $\lambda_{e} G_{e} = 2\pi\lambda_{e}b$

Figure 5: Modèle du contact : le flux $\Phi$ franchit la conductance de contact $G_{c}$, puis s'épanouit
radialement dans l'échantillon depuis la demi-boule isotherme de rayon $b$ (conductance $G_{e}$). Les
deux conductances sont en série.

**Commentaire du correcteur.** L'association en série se fait sur les résistances $1/G$, jamais sur
les conductances : écrire $G = G_{c} + G_{e}$ est la faute qui guette. Le contrôle est immédiat : $G$ doit
être plus petit que chacune des deux conductances (l'ensemble transmet moins bien que son meilleur
maillon), et l'on vérifie que $G \leqslant min(G_{c},G_{e})$ sur la formule obtenue. Il faut aussi justifier que c'est
bien le même flux qui traverse les deux étages : régime permanent, et la demi-boule n'accumule ni
ne crée d'énergie.

**Question 21**

**Stratégie.** Orienter les grandeurs, puis raisonner sur le sens réel des transferts. Le filament cède
de l'énergie à l'échantillon en $x = 0$ : de part et d'autre, la chaleur converge vers l'origine.
**Rédaction.** Signe de $\Phi$. $\Phi$ est compté positivement de la pointe vers l'échantillon (fig. 5) ; le
filament, plus chaud, cède de l'énergie : $\Phi > 0$ . C'est cohérent avec $\Phi = G\theta_{ec}(0)$ où $G > 0$ et
$\theta_{ec}(0) > 0$.
Signe de $j_{x}(0^{-})$. Sur la partie gauche, l'énergie qui alimente le contact vient de $x < 0$ et se dirige
vers $x = 0$, donc dans le sens des $x$ croissants : $j_{x}(0^{-}) > 0$ .

Signe de $j_{x}(0^{+})$. Sur la partie droite, l'énergie va également vers le contact, mais depuis $x > 0$,
donc dans le sens des $x$ décroissants : $j_{x}(0^{+}) < 0$ .

Le contact étant central et le problème symétrique, chaque moitié fournit la moitié du flux :
$S j_{x}(0^{-}) = -S j_{x}(0^{+}) = \Phi/2$. $\square$

**Commentaire du correcteur.** La discontinuité de $j_{x}$ en $x = 0$ n'est pas une anomalie :
c'est la traduction mathématique du puits ponctuel de puissance que constitue le contact. Le saut
$S[j_{x}(0^{-}) - j_{x}(0^{+})] = \Phi$ est exactement le flux extrait. Piège de raisonnement : conclure « $j_{x} > 0$
partout puisque la chaleur va vers l'échantillon » — c'est ignorer que le vecteur densité de flux est
orienté selon $\vec{u}_{x}$, et que les deux moitiés du filament alimentent le contact en sens opposés.

**Question 22**

**Stratégie.** Écrire que la puissance sortant de la moitié droite du filament en $x = 0^{+}$ vaut $\Phi/2$, puis
traduire par la loi de Fourier.
**Rédaction.** La puissance thermique quittant la partie droite ( $x > 0$) par sa face d'abscisse $0^{+}$
vaut $-S j_{x}(0^{+})$ (positive d'après la Q21), et elle représente la moitié du flux transmis à l'échantillon
:
$-S j_{x}(0^{+}) = \frac{\Phi}{2}.$

Or la loi de Fourier donne $j_{x}(0^{+}) = -\lambda \frac{d\theta_{ec}}{dx}(0^{+})$ (la dérivée de $T$ et celle de $\theta$ coïncident). Donc

$\lambda S \frac{d\theta_{ec}}{dx}(0^{+}) = \frac{\Phi}{2} = \frac{G\theta_{ec}(0)}{2},$

d'où
$\frac{d\theta_{ec}}{dx}(0^{+}) = \frac{G\theta_{ec}(0)}{2\lambda S} > 0$

$\square$

**Commentaire du correcteur.** Le facteur $\frac{1}{2}$ est le cœur de la question : le flux est « extrait à
parts égales des deux parties du filament », comme le dit l'énoncé, parce que le contact est au milieu
et le problème symétrique. L'oublier fausse $u$ d'un facteur 2, donc les Q23 à Q28. Contrôle de signe
: la dérivée trouvée est positive, c'est-à-dire que $\theta_{ec}$ croît en s'éloignant du contact vers la droite —
ce qui est bien le comportement attendu d'un point froid, et ce que montrera le tracé de la Q24.

**Question 23**

**Stratégie.** Sur $]0,L[$, l'équation différentielle et sa solution générale sont celles de la Q16 ; seules
changent les conditions : $\theta_{ec}(L) = 0$ d'une part, et la condition de raccordement de la Q22 en $0^{+}$
d'autre part. On identifie ensuite avec la forme imposée par l'énoncé pour lire $u$.
**Rédaction.** L'énoncé précise que le bilan de la Q13 et l'équation de la Q15 restent valables sur
$]0,L[$ : donc $\theta_{ec}^{\prime\prime} = -J$, dont la solution générale s'écrit

$\theta_{ec}(x) = -\frac{J}{2}x^{2} + Cx + D, D = \theta_{ec}(0), C = \theta_{ec}^{\prime}(0^{+}).$

Condition en $0^{+}$ (Q22) : $C = \frac{G}{2\lambda S} D$.

Condition en $L$ : $-\frac{J}{2}L^{2} + CL + D = 0$.

Posons $u = \frac{GL}{2\lambda S}$, de sorte que $C = \frac{u}{L}D$. La seconde condition devient

$-\frac{J}{2}L^{2} + uD + D = 0 =\Rightarrow D = \frac{J}{2} \frac{L^{2}}{1 + u}, C = \frac{u}{L}D = \frac{J}{2} \frac{uL}{1 + u}.$

D'où, pour $x > 0$ :

$\theta_{ec}(x) = \frac{J}{2} \bigl(-x^{2} + \frac{u}{1 + u} Lx + \frac{L^{2}}{1 + u}\bigr)$ avec $u = \frac{GL}{2\lambda S}$

Vérifications. (a) $\theta_{ec}^{\prime\prime} = -J \checkmark$; (b) en $x = L$ : $\frac{J}{2}\bigl( - L^{2} +_{2}\frac{uL^{2}}{1+u}_{2}+ \frac{L^{2}}{1+u}\bigr) = \frac{J}{2}L^{2}\bigl( - 1 + \frac{u+1}{1+u}\bigr) = 0 \checkmark$; (c)
s $[G$ i $uL/\rightarrow(\lambda0S)$ ($]$ c $=$ ont $W$ ac $\cdot$ t $K$ c $o_{-}u_{1}$ p $\cdot$ é $m$, $/G(W\rightarrow\cdot0m)_{-}o_{1}$ n $\cdot$ r $K$ e $t_{-}$ r $o_{1}$ u $\cdot$ v $me_{2}\theta)_{e}=_{c}=1 \checkmark\frac{J}{2}($. $L - x ) = \theta_{hc} \checkmark$; (d) $u$ est sans dimension $\square$:

**Commentaire du correcteur.** La vérification (c) est le meilleur garde-fou : à contact rompu,
la solution doit redonner exactement le profil hors contact. La question est un « en déduire que »
: on ne peut pas se contenter de constater que la forme proposée convient, il faut la construire —
mais une fois construite, la vérifier coûte trois lignes et sécurise Q25 à Q28. Enfin, $u$ compare la
conductance du contact $G$ à la conductance « axiale » du filament $2\lambda S/L$ : c'est le seul paramètre
sans dimension du problème, et c'est lui qui pilotera toute la suite.

**Question 24**

**Stratégie.** Étudier $\theta_{ec}$ sur $[0,L]$ (sommet, valeurs aux bornes) puis symétriser, en insistant sur le
point anguleux en $x = 0$.
**Rédaction.** Sur $[0,L]$, $\theta_{ec}$ est une parabole de concavité vers le bas, de dérivée $\theta_{ec}^{\prime}(x) =$
$-Jx + \frac{J}{2} \frac{uL}{1+u}$, qui s'annule en
$x_{m} = \frac{uL}{2(1 + u)} \in ]0,L/2[.$

Valeurs remarquables :

$\theta_{ec}(0) = \frac{JL^{2}}{2(1 + u)} < \theta_{hc}(0) = \frac{JL^{2}}{2}, \theta_{ec}(x_{m}) = \frac{JL^{2}}{2} \bigl[\frac{1}{1 + u} + \frac{u^{2}}{4(1 + u)^{2}}\bigr], \theta_{ec}(L) = 0.$

Le problème est symétrique par rapport à $x = 0$ (les deux moitiés jouent le même rôle), donc $\theta_{ec}$
est **paire** ; mais sa dérivée est discontinue en $0$ ( $\theta_{ec}^{\prime}(0^{\pm}) = \pm\frac{J}{2} \frac{uL}{1+u}$) : le profil présente un **point**
**anguleux** en $x = 0$, minimum local, encadré par deux maxima en $\pm x_{m}$. Le tracé est donné figure 6.
$\square$

$1$

$)$
$22/ \frac{1}{1+u}$
$L$
$J($
$/$
$\theta$

$\theta_{hc}$ (hors contact)
$\theta_{ec}$ (en contact, $u = 0,5$)
$0$
$-1 -0,5 -x_{m}/L 0 x_{m}/L 0,5 1$

$x/L$

Figure 6: Profils d'échauffement le long du filament, normalisés par $\theta_{max} = JL^{2}/2$ (tracé pour
$u = 0,5$). Trait plein : $\theta_{hc}$, parabole de sommet $1$ en $x = 0$ (Q17). Tirets : $\theta_{ec}$, avec un **point**
**anguleux** en $x = 0$ où $\theta_{ec}(0) = \theta_{max}/(1 + u)$, et deux maxima en $\pm x_{m} = \pm uL/[2(1 + u)]$. L'écart
entre les deux courbes est le signal mesuré.

**Commentaire du correcteur.** Ce qui est spécifiquement demandé ici, c'est le **point anguleux**
: un tracé lisse en $x = 0$ manque l'essentiel de la question, car c'est la singularité qu'introduit le
contact ponctuel (Q21). Deux autres exigences : faire figurer $\theta_{hc}$ en comparaison — l'écart entre les
deux courbes est précisément la grandeur mesurée — et porter les valeurs $\theta_{ec}(0)$ et $\pm x_{m}$. Piège :
croire que le maximum reste en $x = 0$.

**Question 25**

**Stratégie.** Soustraction directe des deux paraboles : les termes en $x^{2}$ s'éliminent, il ne reste qu'une
fonction affine.
**Rédaction.** Pour $x > 0$, avec Q16 et Q23 :

$\Delta\theta(x) = \frac{J}{2} \bigl(-x^{2} + \frac{u}{1 + u}Lx + \frac{L^{2}}{1 + u}\bigr) - \frac{J}{2}\bigl(L^{2} - x^{2}\bigr) = \frac{J}{2} \bigl(\frac{u}{1 + u}Lx + \frac{L^{2}}{1 + u} - L^{2}\bigr).$

Or $\frac{L^{2}}{1 + u} - L^{2} = -\frac{u}{1 + u}L^{2}$, d'où

$\Delta\theta(x) = \frac{J}{2} \frac{u}{1 + u} L(x - L) (0 < x < L)$

C'est une fonction **affine** de $x$, négative sur $[0,L[$ et nulle en $x = L$ : la mise en contact refroidit
le filament partout, d'autant plus qu'on est près du contact. Le refroidissement maximal vaut
$\vert\Delta\theta(0)\vert = \frac{JL^{2}}{2} \frac{u}{1 + u}$. Par parité, $\Delta\theta(x) = \frac{J}{2} \frac{u}{1+u}L(\vert x\vert - L)$ sur $[-L,L]$. $\square$

**Commentaire du correcteur.** Que la différence de deux paraboles de même courbure soit
affine est le petit miracle de la question, et c'est ce qui rend la Q26 immédiate. Le signe doit
être commenté : $\Delta\theta < 0$, donc $\Delta U_{DC} < 0$ (Q12) — au contact, la tension **chute**, ce que l'énoncé
annonçait dès l'introduction (« sa résistance diminue en conséquence »). Un $\Delta\theta$ positif est donc
détectable comme faux sans calcul.

**Question 26**

**Stratégie.** Intégrer la fonction affine de la Q25 sur $[-L,L]$ en exploitant la parité, puis former le
rapport avec $\langle\theta_{hc}\rangle = JL^{2}/3$ (Q18).

**Rédaction.** $\Delta\theta$ étant paire,

$\langle\Delta\theta\rangle = \frac{1}{2L} \int_{-L}^{L} \Delta\theta dx = \frac{1}{L} \int_{0}^{L} \frac{J}{2} \frac{u}{1 + u}L(x - L)dx = \frac{J}{2} \frac{u}{1 + u} \bigl[\frac{x^{2}}{2} - Lx\bigr]_{0}^{L} = \frac{J}{2} \frac{u}{1 + u} \bigl(-\frac{L^{2}}{2}\bigr),$

$\langle\Delta\theta\rangle = - \frac{JL^{2}}{4} \frac{u}{1 + u} < 0$

En rapportant à $\langle\theta_{hc}\rangle = \frac{JL^{2}}{3}$ (Q18), les grandeurs $J$ et $L$ disparaissent :

$\frac{\vert\langle\Delta\theta\rangle\vert}{\langle\theta_{hc}\rangle} = \frac{JL^{2}u/[4(1 + u)]}{JL^{2}/3} = \frac{3}{4} \frac{u}{1 + u}$

Cesettt **b** e **or** f **n** o **é** nc **p** t **a** io **r** n $75$ de $\%u$, cqruoeîltledequ $0$ e(scoointtlaactqunaulli,té $u$ d $=$ u $0$ c)onàt $3$ a$/$ c $4$ t.(contact parfait, $u \rightarrow \infty$) : le signal relat $\square$ if

**Commentaire du correcteur.** Le résultat remarquable est que le rapport ne dépend que de
$u$ : ni de $I_{0}$, ni de $L$, ni de la résistivité. C'est ce qui rend la figure 5 de l'énoncé universelle et
leexpcolonittraôblleeneantuQr2el8;—obitlenfairutunlerdaiprpeoerxtpsluicpitéermieuenrtà. $3$ V$/$ é $4$ risfiiegrnalelesrdaietuuxnleimeirtreesur(. $u \rightarrow 0$ et $u \rightarrow \infty$) est

**Question 27**

**Stratégie.** Écrire $u$ en fonction de $\lambda_{e}$ via la Q20, et étudier ce qui se passe quand $\lambda_{e}$ devient grand
: c'est le maillon le plus résistant qui impose sa loi, et ce maillon cesse d'être l'échantillon.

**Rédaction.** D'après la Q20 et la Q23,

$u = \frac{GL}{2\lambda S}, \frac{1}{G} = \frac{1}{G_{c}} + \frac{1}{2\pi\lambda_{e}b}.$

Lorsque $\lambda_{e}$ croît, $G_{e} = 2\pi\lambda_{e}b$ croît, sa résistance $1/G_{e}$ devient négligeable devant $1/G_{c}$, et

$\lambda_{e}$ grand $=\Rightarrow G -\rightarrow G_{c}, u -\rightarrow u_{\infty} = \frac{G_{c}L}{2\lambda S}, \frac{\vert\langle\Delta\theta\rangle\vert}{\langle\theta_{hc}\rangle} -\rightarrow \frac{3}{4} \frac{u_{\infty}}{1 + u_{\infty}}.$

Pour $\lambda_{e}$ grand, c'est la résistance de contact qui limite le transfert : le signal sature et ne dépend plus de $\lambda_{e}.$

Concrètement, pour le tantale et le titane ( $\lambda_{e} \sim 20$ à $60 W \cdot m^{-1} \cdot K^{-1}$), on a $G_{e} \sim 3$ à $10 \times$
$10^{-4} W \cdot K^{-1}$, très supérieur à $G_{c} \simeq 1,3 \times 10^{-5} W \cdot K^{-1}$ (Q28) : les deux matériaux « voient » le
même goulet d'étranglement, celui du contact, et donnent donc la même variation relative — $0,33$ et
$0,34$ sur la figure 5, indiscernables aux barres d'erreur près. La condition mentionnée par l'énoncé,
$\lambda_{e} \gg \lambda$, exprime la même idée : dès que l'échantillon conduit mieux que le filament, ce n'est plus
lui qui limite.
Conséquence pratique : la microscopie thermique perd toute sensibilité pour les bons conducteurs.
Elle est en revanche très discriminante entre $0,02$ et $2 W \cdot m^{-1} \cdot K^{-1}$ (air, polymères, verres), domaine
où $G_{e} \lesssim G_{c}$. $\square$

**Commentaire du correcteur.** L'explication doit être menée sur les résistances en série et non
pdnaieffrdéureenmnvtasan.gduUeenp«easrçéappsooauntrsuqeruecoh»iiffl:erécse'ie,gsnctoa $1$ ml$/$ em $G$ s $t^{e}$ e $\rightarrow$ gcri-ad $0$ nedqs,suumisf,aaivistaudptiosumpraiqreuauoîxtirqeilu $\lambda$'e $u^{e}$ sntdelaer $u$ gm.uêmPmieèengtepqdouuearlleidtcaetutuirxfe. m: al'téénroianucxé

**Question 28 (question à prise d'initiative)**

**Stratégie.** Deux inconnues, $b$ et $G_{c}$ : il faut deux informations indépendantes tirées de la figure 5.
(i) Le plateau à grand $\lambda_{e}$ ne dépend que de $G_{c}$ (Q27) : il le donne directement. (ii) Un point de la
zone de montée (où $G_{e}$ et $G_{c}$ sont comparables) fournit alors $b$. On inverse pour cela la relation de
la Q26.
**Rédaction.** Inversion. En notant $r = \vert\langle\Delta\theta\rangle\vert/\langle\theta_{hc}\rangle$, la Q26 donne $r = \frac{3}{4} \frac{u}{1+u}$, soit

$u = \frac{4r}{3 - 4r},$ puis $G = \frac{2\lambda S}{L} u.$

Numériquement $\frac{2\lambda S}{L} = \frac{2 \times 38 \times 1,96 \times 10^{-11}}{1,0 \times 10^{-4}} = 1,49 \times 10^{-5} W \cdot K^{-1}$.

Détermination de $G_{c}$ (plateau). La courbe de la figure 5 plafonne vers $r_{\infty} \simeq 0,34$– $0,35$ pour
$\lambda_{e} \gtrsim 20 W \cdot m^{-1} \cdot K^{-1}$ (points Ta et Ti relevés à $0,33$ et $0,34$, la courbe de tendance atteignant
$0,345$). Avec $r_{\infty} = 0,345$ :

$u_{\infty} = \frac{4 \times 0,345}{3 - 4 \times 0,345} = \frac{1,38}{1,62} = 0,85, G_{c} = 1,49 \times 10^{-5} \times 0,85,$

$G_{c} \simeq 1,3 \times 10^{-5} W \cdot K^{-1}$

Détermination de $b$ (zone de montée). Pour un point de mesure $(\lambda_{e},r)$ on calcule $u$, donc $G$, puis
on isole $G_{e}$ par $\frac{1}{G_{e}} = \frac{1}{G} - \frac{1}{G_{c}}$, et enfin $b = \frac{G_{e}}{2\pi\lambda_{e}}$. Sur le point « Verre » ( $\lambda_{e} \simeq 1,2 W \cdot m^{-1} \cdot K^{-1}$,

$r \simeq 0,25$) :

$u = \frac{1,00}{2,00} = 0,50, G = 7,4 \times 10^{-6}, \frac{1}{G_{e}} = 1,34 \times 10^{5} - 7,7 \times 10^{4} = 5,7 \times 10^{4},$

$G_{e} = 1,7 \times 10^{-5} W \cdot K^{-1}, b = \frac{1,7 \times 10^{-5}}{2\pi \times 1,2} = 2,3 \mu m.$

Le même calcul sur « Feuille d'acétate » ( $0,32$ ; $0,16$) donne $b \simeq 2,8 \mu m$, sur « Vitro-céramique
» ( $1,6$ ; $0,26$) $b \simeq 2,2 \mu m$, et sur « PVDF » ( $0,12$ ; $0,11$) $b \simeq 4 \mu m$ — la dispersion vient de la
sensibilité de la méthode à la lecture graphique. On retient donc

$b \simeq 3 \mu m (2$ à $4 \mu m)$

Cohérence. $b$ est du même ordre que le rayon du filament ( $R = 2,5 \mu m$) : la zone de l'échantillon
portée à $T_{1}$ a la taille de l'objet qui la touche, ce qui est le résultat attendu — et c'est aussi la
résolution spatiale de la technique, de l'ordre du micromètre. La courbe théorique correspondante,
tracée figure 7 avec $b = 2,8 \mu m$ et $G_{c} = 1,3 \times 10^{-5} W \cdot K^{-1}$, reproduit correctement les mesures. $\square$

$0.5$ modèle : $b = 2,8 \mu m$, $G_{c} = 1,3 \cdot 10^{-5}$ W/K
mesures relevées sur la figure 5
$\rangle_{c} 0.4$ saturation $r\infty$
$h$
$\langle\vert\rangle\theta/ 0.3$

$\theta$
$\langle\vert\Delta 0.2$

$0.1$

$0 -_{1} 0 1 2$
$10 10 10 10$
$\lambda_{e}$ (W $\cdot m^{-1}\cdot K^{-1}$)

Figure 7: Exploitation de la figure 5 de l'énoncé. Le plateau donne $G_{c}$ ; la pente initiale, où $G_{e}$
domine, donne $b$. Les points sont les huit matériaux de l'énoncé (Air, PVDF, acétate, verre, vitrocéramique, TiAlV, puis les deux métaux).

**Commentaire du correcteur.** C'est une question à prise d'initiative : la démarche doit être
explicitée avant les calculs — « deux inconnues, donc deux exploitations différentes de la courbe :
le plateau, puis la montée ». Le calcul brut sans cette phrase perd le bénéfice de la question. Trois
précautions : (i) ne pas utiliser un point du plateau pour déterminer $b$, puisque $b$ y est justement
invisible (la sensibilité y est nulle, et la moindre erreur de lecture y donne n'importe quel $b$) ; (ii)
annoncer la précision — les valeurs sont « approximatives » selon l'énoncé lui-même, et un résultat
donné avec quatre chiffres significatifs serait une faute de mesure ; (iii) conclure en confrontant $b$ à
$R$, seul contrôle disponible.
## Partie C — Mesure des paramètres géométriques en mode alternatif

**I — Réponse thermique en fonction de la fréquence**

**Question 29**

**Stratégie.** La puissance Joule est quadratique en courant : avec $i(t) = I_{0} cos\omega t$, elle contient
$cos^{2} \omega t$, que la linéarisation trigonométrique décompose en une constante et un terme à $2\omega$. C'est
l'origine de toute la partie C.
**Rédaction.** En reprenant le raisonnement de la Q14 avec $i(t)$ au lieu de $I_{0}$ (les variations de $\rho_{0}$

avec la température sont négligées) :

$2 2 2 2$
$p_{J,lin}(t) = \frac{\rho_{0} i(t)}{S} = \frac{\rho_{0}I_{0}}{S} cos (\omega t) = \frac{\rho_{0}I_{0}}{S} \cdot \frac{1 + cos(2\omega t)}{2},$

$2 2$
$p_{J,lin}(t) = \frac{\rho_{0}I_{0}}{2S} + \frac{\rho_{0}I_{0}}{2S} cos(2\omega t)$

$t_{erm}\{_{e}\}_{c}\{_{on}\}_{tinu} t_{erm}\{_{e à la}\}_{p}\{_{ulsation}\}_{2\omega}$

Les deux contributions ont la même amplitude, égale à la moitié de la puissance linéique du régime
continu de la partie B. L'équation de la diffusion thermique (Q13) devient donc

$\mu cS \frac{\partial T}{\partial t} = \lambda S \frac{\partial^{2}T}{\partial x^{2}} + \frac{\rho_{0}I_{0}}{2S}^{2}\bigl[1 + cos(2\omega t)\bigr]$

ou, en divisant par $\lambda S$ et en faisant apparaître $J = \rho_{0}I_{0}^{2}/(\lambda S^{2})$ et $\theta = T - T_{0}$ :

$\frac{\mu c}{\lambda} \frac{\partial\theta}{\partial t} = \frac{\partial^{2}\theta}{\partial x^{2}} + \frac{J}{2}\bigl[1 + cos(2\omega t)\bigr].$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer : la thermique répond au carré du
courant, donc à $2\omega$, jamais à $\omega$. C'est ce doublement de fréquence qui, combiné à la loi d'Ohm,
produira l'harmonique 3 de la Q32 — d'où le nom de « méthode $3\omega$ ». Le facteur $\frac{1}{2}$ devant $\rho_{0}I_{0}^{2}/S$
est essentiel : la valeur moyenne de $cos^{2}$ est $\frac{1}{2}$, pas $1$.

**Question 30**

**Stratégie.** L'équation est linéaire en $\theta$ à coefficients constants : on peut superposer les réponses
aux deux termes de source. La réponse au terme constant est le régime permanent de la partie
B (avec une source deux fois plus faible), la réponse au terme sinusoïdal est sinusoïdale de même
pulsation, en régime établi.
**Rédaction.** L'équation de la Q29 est linéaire à coefficients constants, avec conditions aux limites
homogènes ( $\theta(\pm L,t) = 0$). Le principe de superposition s'applique : la solution en régime établi est
la somme
• de la réponse au terme de source constant $J/2$, elle-même indépendante du temps : c'est $\theta_{DC}(x)$ ;
• de la réponse au terme de source sinusoïdal de pulsation $2\omega$ ; le système étant linéaire, invariant
dans le temps et le régime transitoire étant amorti (la diffusion dissipe), cette réponse est
sinusoïdale de même pulsation $2\omega$, avec une amplitude $\theta_{AC}(x)$ et une phase $\phi(x)$ qui dépendent
a priori du point considéré.
D'où la forme annoncée : $\theta(x,t) = \theta_{DC}(x) + \theta_{AC}(x)cos(2\omega t + \phi(x))$.
$2$
Lien avec la partie B. $\theta_{DC}$ vérifie $\frac{d \theta_{DC}}{dx^{2}} = -\frac{J}{2}$ avec $\theta_{DC}(\pm L) = 0$ ; c'est exactement le problème

de la Q15–Q16 avec $J$ remplacé par $J/2$. La linéarité donne donc immédiatement

$\theta_{DC}(x) = \frac{1}{2} \theta_{hc}(x) = \frac{J}{4}\bigl(L^{2} - x^{2}\bigr),$ et $\langle\theta_{DC}\rangle = \frac{\langle\theta_{hc}\rangle}{2} = \frac{JL^{2}}{6}$

(la pointe est ici hors contact, seul cas étudié en partie C). $\square$

**Commentaire du correcteur.** La justification demandée repose sur trois mots que l'on attend
explicitement : linéarité, superposition, régime établi (le transitoire est oublié). Le facteur $\frac{1}{2}$ entre
$\theta_{DC}$ et $\theta_{hc}$ est le point noté : il vient de ce que la valeur moyenne de la puissance alternative vaut
la moitié de la puissance continue de même amplitude. Écrire $\theta_{DC} = \theta_{hc}$ est l'erreur classique.

**Question 31**

**Stratégie.** Reprendre le modèle de résistance de la Q12, $R_{p} = R_{0}(1+a\langle\theta\rangle)$, en y injectant la forme
de $\theta(x,t)$ de la Q30 et en utilisant l'hypothèse $\phi$ indépendant de $x$.
**Rédaction.** La moyenne spatiale étant linéaire, et $\phi$ ne dépendant pas de $x$ (hypothèse de
l'énoncé), le terme alternatif se moyenne sans altérer sa dépendance temporelle :

$\langle\theta\rangle(t) = \langle\theta_{DC}\rangle + \bigl\langle\theta_{AC}(x)\bigr\rangle cos(2\omega t + \phi).$

D'où, avec $R_{p}(t) = R_{0}\bigl(1 + a\langle\theta\rangle(t)\bigr)$ :

$R_{p}(t) = R_{0}\Bigl[1 + a\langle\theta_{DC}\rangle + a\langle\theta_{AC}\rangle cos(2\omega t + \phi)\Bigr]$

La résistance de la pointe oscille donc à la pulsation $2\omega$ autour de la valeur moyenne $R_{0}(1+a\langle\theta_{DC}\rangle)$.
$\square$

**Commentaire du correcteur.** L'hypothèse « $\phi$ indépendant de $x$ » n'est pas décorative : si
$\phi$ dépendait de $x$, la moyenne de $\theta_{AC}(x)cos(2\omega t + \phi(x))$ ne serait pas $\langle\theta_{AC}\rangle cos(2\omega t + \phi)$ mais une
sinusoïde d'amplitude réduite — il faut donc citer cette hypothèse au moment où on l'utilise. (La
question Q35 lèvera l'ambiguïté en calculant directement la moyenne de l'amplitude complexe, qui
contient à la fois l'amplitude et la phase.)

**Question 32**

**Stratégie.** La tension est le produit d'une résistance oscillant à $2\omega$ par un courant à $\omega$ : la
linéarisation de $cos(2\omega t + \phi)cos(\omega t)$ fait apparaître $\omega$ et $3\omega$. C'est le mécanisme central de la
méthode.
**Rédaction.** La tension aux bornes de la pointe vaut $u(t) = R_{p}(t)i(t)$ :

$u(t) = R_{0}\Bigl[1 + a\langle\theta_{DC}\rangle + a\langle\theta_{AC}\rangle cos(2\omega t + \phi)\Bigr]I_{0} cos(\omega t).$

Le produit se linéarise par $cospcosq = \frac{1}{2}[cos(p + q) + cos(p - q)]$ :

$cos(2\omega t + \phi)cos(\omega t) = \frac{1}{2} cos(3\omega t + \phi) + \frac{1}{2} cos(\omega t + \phi).$

Donc
$u(t) = R_{0}I_{0}\bigl(1 + a\langle\theta_{DC}\rangle\bigr)cos\omega t + \frac{aR_{0}I_{0}\langle\theta_{AC}\rangle}{2} cos(\omega t + \phi) + \frac{aR_{0}I_{0}\langle\theta_{AC}\rangle}{2} cos(3\omega t + \phi).$

$\{ f_{onda}\}_{m}\{_{ental} \} \{ h_{armo}\}_{n}\{_{ique 3} \}$

$U_{3\omega} = \frac{aR_{0} I_{0} \langle\theta_{AC}\rangle}{2}$

Le courant étant $i(t) = I_{0} cos(\omega t)$, l'harmonique 3 s'écrit $U_{3\omega} cos(3\omega t + \varphi_{3\omega})$ avec

$\varphi_{3\omega} = \phi$

la phase de l'harmonique 3 par rapport au courant est donc directement le déphasage de
l'échauffement alternatif sur la puissance Joule qui l'engendre. $\square$

**Commentaire du correcteur.** Trois points de contrôle. (i) $U_{3\omega}$ porte un facteur $\frac{1}{2}$ issu
de la linéarisation ; l'oublier fausse d'un facteur 2 la détermination de $R$ en Q37 et Q42. (ii)
ll $U$ a' $o^{3}n^{\omega}$ fig $\propto$ pueru $Ie^{0}$ t6 $\times$ é,ce $J$ rtir $\propto$ leee $I$ sn $i^{3 0}$ gtnrpeaul $\phi$ iesrqeupter $\varphi$ o $\langle$ u $\theta v^{A}e^{C}$ »q $\rangle$:u $\propto$ l'ao $J$ nré $\propto$ apco $I$ o $n^{2 0}$ mse:pecrs'iestsllte'éeggxraaalciptthée,em.àe(nciotiin)cdeLitq'iéuonenojnduc'saétvidofieiermlp'aornrisddeolen«ncoléaeurr $\vert$ ae $U$ ln $a^{3}t^{\omega}$ tic$/$ oo $I$ n $m^{3 0}\vert$ qmudeee

$3\omega$
référence de phase — ce qu'il faut dire.

**Question 33**

**S** $\mathfrak{R}$ **t** $\mathfrak{e}$ **r** $\bigl(a_{\frac{\theta}{t}}t_{A}é_{C}$ **g** $($ **i** $x$ **e**$)$**.** $e2$ P $j\omega$ as $t\bigr)$ sedraenns nl'oéqtautaitoinoncodme plaleQxe29p,oeutridlaensteiufileer pleasrttieermaletseronsacitlilvaent:ss(ulabsptaitrutieerc $\theta$ on $=$ tin $\theta^{D}$ u $e^{C}($ é $x$ ta$)$ n $+$ t

déjà raitée en Q30). $\bigl( 2_{j\omega t}\bigr)$
**Rédaction.** Reportons $\theta(x,t) = \theta_{DC}(x) + \mathfrak{R}\mathfrak{e} \theta_{AC}(x)e$ dans

$\mu c \frac{\partial\theta}{\partial t} = \lambda \frac{\partial^{2}\theta}{\partial x^{2}} + \frac{\lambda J}{2}\bigl[1 + cos(2\omega t)\bigr].$

Le terme constant est vérifié par $\theta_{DC}$ (Q30). Pour la partie alternative, en écrivant $cos(2\omega t) =$
$\mathfrak{R}\mathfrak{e}(e^{2j\omega t})$ et en identifiant les amplitudes complexes (l'équation étant linéaire à coefficients réels,
l'identification est licite) :
$2$
$\mu c(2j\omega)\theta_{AC}(x) = \lambda \frac{d A_{C}}{d 2}\frac{\theta}{x} + \frac{\lambda J}{2}.$

En divisant par $\lambda$ et en posant $m^{2} = \frac{2j\omega\mu c}{\lambda}$ :

$2 2 2$
$\frac{d A_{C}}{d 2}\frac{\theta}{x} - m \theta_{AC}(x) = -\frac{J}{2}, m = 2j\omega\frac{\mu c}{\lambda}$

$\square$

s $su_{-}b_{1}$ t **C** $\cdot$ il **o** $J$ it **m** é $\cdot m$ **m**$:_{-}e_{3}$ **n** c $\cdot$ **t**' $K$ e **a** s $i_{-}$ t $r_{1}$ **e**$/$ la $(W$ **d** p **u** u $\cdot$ l $m$ s **c** $a_{-}$ **o** $t_{1}$ **r** io **r** $\cdot$ n **e** $Kc_{-}$ **t** th $e_{1}$ e **u**$)$ r **r** m $=$**.** iquLe,a dsouub,bsdtleiotnudcteionceel $\partial$ ls $e^{t}$ t d $\rightarrow$ uenc $2$ ol $j$ u' $\omega$ irnavn(eetr.tse ndoC'nuonne $j$ tr $\omega$ ôl)olenegs:uteu $[l_{\frac{m}{r}}$'u $n^{2}$—$]$ iqul $=$ ae

$\frac{m^{-2} \checkmark}{\lambda/(\omega\mu c)} \frac{m}{ct} \surd\frac{bi}{2}$
longueur de diffusion thermique $\delta = \surd$ , à un fa eur près.

**Question 34**

**Stratégie.** Équation linéaire du second ordre à coefficients constants avec second membre constant
: solution particulière constante $+$ solution homogène en $e^{\pm mx}$, puis conditions aux limites.
**Rédaction.** Solution particulière constante : $-m^{2}\theta_{p} = -J/2$, soit $\theta_{p} = \frac{J}{2m^{2}}$ (licite car $m^{2} /= 0$

pour $\omega /= 0$).
Solution générale : $\theta_{AC}(x) = \frac{J}{2 2} + \alpha e^{mx} + \beta e^{-mx}$.
$\frac{m}{d}$
Conditions aux limites : les fils e Wollaston restent des thermostats à $T_{0}$, donc $\theta_{AC}(\pm L) = 0$ :

$\frac{J}{2m^{2}} + \alpha e^{mL} + \beta e^{-mL} = 0, \frac{J}{2m^{2}} + \alpha e^{-mL} + \beta e^{mL} = 0.$

La différence donne $(\alpha-\beta)(e^{mL} -e^{-mL}) = 0$, donc $\alpha = \beta$ (pour $\omega /= 0$, $e^{mL} /= e^{-mL}$) — la solution
est paire, comme le problème. La somme donne alors $\alpha = -\frac{J}{2m^{2}} \frac{1}{e^{mL} + e^{-mL}}$, d'où

$\theta_{AC}(x) = \frac{J}{2m^{2}} \bigl(1 - \frac{e x + e^{-} x}{e L + e^{-} L}^{\frac{m}{m} \frac{m}{m}}\bigr)$

qui est bien l'expression annoncée par l'énoncé. $\square$

**Commentaire du correcteur.** La parité de la solution peut être invoquée d'emblée, mais elle
se démontre en une ligne comme ci-dessus. Vérification indispensable : $\frac{\theta}{s}_{AC}(\pm L) = 0$ sur l'expression
finale (le quotient vaut 1) $\checkmark$, et le signe est cohérent — la parenthèse 'annule au bord et vaut au
plus 1 au centre, l'échauffement alternatif est maximal au milieu comme le continu.

**Question 35**

**Stratégie.** Intégrer l'expression de la Q34 sur $[-L,L]$ ; seule l'intégrale des exponentielles demande
un calcul, et elle fait apparaître la tangente hyperbolique.
**Rédaction.**
$\int_{-L}^{L} \bigl(e^{mx} + e^{-mx}\bigr)dx = \bigl[\frac{e^{mx} - e^{-mx}}{m}\bigr]_{-L}^{L} = \frac{2\bigl(e^{mL} - e^{-mL}\bigr)}{m}.$

D'où $\langle\theta_{AC}\rangle = \frac{1}{2L} \int^{L} \theta_{AC}(x)dx = \frac{J}{2m^{2}} \bigl(1 - \frac{1}{2L} \cdot \frac{2}{m} \cdot \frac{e L - e^{-} L}{e L + e^{-} L}^{\frac{m}{m} \frac{m}{m}}\bigr),$

$\frac{-L}{\bigl( \bigr) \bigl( \bigr)}$
$\langle\theta_{AC}\rangle = \frac{J}{2m^{2}} 1 - \frac{1}{mL} \frac{e L - e^{-} L}{e L + e^{-} L} = \frac{J}{2m^{2}} 1 - \frac{tanh( L)}{m}\frac{m}{L}$
$\frac{m}{m} \frac{m}{m}$

$\square$

**Commentaire du correcteur.** On garde l'écriture en exponentielles, celle de l'énoncé : elle
permet d'utiliser le développement limité de la Q36 sans détour, et évite d'invoquer une fonction
$0$ h,ypceerqbuoilicqoumepde'anrsgeulme e $1$ n$/$ t $mc_{2}$ omdipvleerxgee.ntC—ontlraôlleimdietecobhaésrseenfcreéq:ulaenpcaereenstthfiènsiee,tecnodmvmeerse $0$ llequdaonitdl' $m$ êt $L$ re $\rightarrow$.

**Question 36**

**Coquille de l'énoncé.** Le développement limité fourni, $\frac{e^{x}-e^{-x}}{e^{x}+e^{-x}} = x - \frac{x^{3}}{6} + o(x^{3})$, est erroné : le
coefficient du terme cubique vaut $-\frac{1}{3}$ et non $-\frac{1}{6}$. En effet

$\frac{e^{x} - e^{-x}}{e^{x} + e^{-x}} = x + \frac{x^{3}}{6} + o(x_{2}^{3}) = \bigl(x + \frac{x^{3}}{6}\bigr)\bigl(1 - \frac{x^{2}}{2}\bigr) + o(x^{3}) = x - \frac{x^{3}}{3} + o(x^{3}).$

$1 + \frac{x^{2}}{2} + o(x )$

La résolution ci-dessous utilise le développement correct ; une vérification physique indépendante en
confirme le résultat.
où l **S** e **t** t **r** e **a** rm **té** e **gi** d **e** o**.** mBinaassnetsafprépqaureanîtc,elsessigdneuifixep $\vert_{\frac{m}{re}}L$ m $\vert$ ie $\ll$ rs $1$ or:dorensdséevceolompppeenlsaapnat.renthèse de la Q35 à l'ordre

**Rédaction.** Posons $y = mL$, avec $\vert y\vert \rightarrow 0$ quand $\omega \rightarrow 0$. Alors

$\frac{1}{y} \frac{e^{y} - e^{-y}}{e^{y} + e^{-y}} = \frac{1}{y} \bigl(y - \frac{y^{3}}{3} + o(y^{3})\bigr) = 1 - \frac{y^{2}}{3} + o(y^{2}),$

d'où $\bigl( 2 2 \bigr)$
$\langle\theta_{AC}\rangle = \frac{J}{2m^{2}} \frac{m^{2}L^{2}}{3} + o(m L ) --_{\omega}-_{\rightarrow}-_{0}\rightarrow \frac{JL^{2}}{6}.$

La limite est réelle et positive : $\langle\theta_{AC}\rangle \rightarrow JL^{2}/6$ et $\phi \rightarrow 0$. En reportant dans la Q32 :

$2$
$U_{3\omega,BF} = \frac{aR_{0}I_{0}}{2} \cdot \frac{JL^{2}}{6} = \frac{aR_{0} I_{0} J L}{12}$

Vérification physique indépendante (elle tranche la coquille signalée ci-dessus). À très basse
fréquence, la diffusion thermique a le temps d'établir à chaque instant le régime permanent
correspondant à la puissance instantanée : l'échauffement suit quasi-statiquement la source.
L'amplitude de la partie oscillante est donc la solution stationnaire du problème de source $\frac{J}{2}$ :

$\theta^{\prime\prime} = -\frac{J}{2}, \theta(\pm L) = 0 =\Rightarrow \theta(x) = \frac{J}{4}(L^{2} - x^{2}), =\Rightarrow \langle\theta\rangle = \frac{J}{4} \cdot \frac{2L^{2}}{3} = \frac{JL^{2}}{6},$

en accord exact avec la limite calculée. (Avec le développement tel qu'il est imprimé dans l'énoncé,
on obtiendrait $JL^{2}/12$, incompatible avec ce calcul quasi-statique.) $\square$

**Commentaire du correcteur.** Une coquille d'énoncé se signale, se corrige et se justifie — c'est
exactement ce qu'attend un correcteur, et le calcul quasi-statique ci-dessus en fournit la preuve en
trois lignes. Le piège de calcul, indépendant de la coquille, est de développer trop tôt : les termes
d'ordre $0$ se compensent dans la parenthèse, il faut donc pousser jusqu'à $y^{2}$ sous peine de trouver $0$.

**Question 37**

**Stratégie.** Tout expliciter en fonction de $R$ : $R_{0}$, $J$ et $S$ en dépendent. La question est purement
algébrique, mais elle est le cœur de la méthode — c'est elle qui transforme une mesure électrique en
une mesure géométrique.
$2 2$
**Rédaction.** Avec $S = \pi R$ , $R_{0} = \frac{2\rho_{0}L}{S}$ et $J = \frac{\rho_{0}I_{0}}{\lambda S^{2}}$ :

$2 2 2 3 3 2 3 3$
$U_{3\omega,BF} = \frac{aI_{0}L}{12} \cdot \frac{2\rho_{0}L}{S} \cdot \frac{\rho_{0}I_{0}}{\lambda S^{2}} = \frac{a\rho_{0} I_{0} L}{6\lambda S^{3}} = \frac{a\rho_{0} I_{0} L}{6\pi^{3}\lambda R^{6}}.$

D'où
$R = \bigl(\frac{a\rho_{0} I_{0} L}{6\pi^{3} \lambda U_{3\omega,BF}}^{2 3 3}\bigr)^{1/6}$

Contrôles. (i) $U_{3\omega,BF} \propto I_{0}^{3}$, donc $R$ ne dépend pas de $I_{0}$ : la mesure est indépendante du courant
choisi, c'est bien ce que suppose la figure 6 en portant $U_{3\omega}/I_{0}^{3}$. (ii) $R$ décroît quand $U_{3\omega,BF}$ croît :
un filament fin chauffe plus (résistance plus grande, section plus petite) et donne un signal plus fort.
(iii) Dépendance en $R^{-6}$, donc très sensible : c'est ce qui fait la précision de la méthode, mais aussi
ce qui impose de connaître $L$ indépendamment (Q42). $\square$

**Commentaire du correcteur.** La puissance $1/6$ est à la fois la force et la limite de la méthode
: une erreur de $10 \%$ sur $U_{3\omega,BF}$ ne se traduit que par $1,6 \%$ sur $R$ (excellent), mais l'exposant élevé
rend impératif de ne perdre aucun facteur numérique en amont — le $\frac{1}{2}$ de la Q32 et le $\frac{1}{6}$ de la Q36
y sont tous deux enfouis.

**Question 38**

d **S** e **tr** m **at** o **é** d **g** u **ie** le**.** 1H,audtoenscfrléequteernmcees csoigrnreificteif $\vert_{\frac{m}{e}}$ n $L\vert1\gg/(m1 L$: $)$ latteanndgevnetreshzyépreor,beotliqiluenteenredstveerqsuuenelacosnoslutatniotne

particulière.
**Rédaction.** Quand $\omega \rightarrow \infty$, $\vert m\vert \rightarrow \infty$ et

$\vert\frac{1}{mL} \frac{e L - e^{-} L}{e L + e^{-} L}^{\frac{m}{m} \frac{m}{m}}\vert \leqslant \frac{C}{\vert m\vert L} -\rightarrow 0$

(le quotient d'exponentielles reste borné, sa limite étant de module 1 puisque $\mathfrak{R}\mathfrak{e}(m) > 0$). Il reste

$\langle\theta_{AC}\rangle \simeq \frac{J}{2m^{2}} = \frac{J}{2} \cdot \frac{\lambda}{2j\omega\mu c} = -j \frac{J\lambda}{4\mu c\omega}, \langle\theta_{AC}\rangle = \vert\langle\theta_{AC}\rangle\vert = \frac{J\lambda}{4\mu c\omega}.$

D'où, avec la Q32,
$U_{3\omega,HF} = \frac{aR_{0}I_{0}}{2} \cdot \frac{J\lambda}{4\mu c\omega} = \frac{aR_{0} I_{0} J \lambda}{8\mu c\omega}$

Le signal décroît en $1/\omega$ : sur un diagramme log-log, une droite de pente $-1$, soit une division par
10 par décade. $\square$

**Commentaire du correcteur.** Interprétation physique à donner : à haute fréquence, la chaleur
n'a plus le temp ser jusqu'aux extrémités du filament pendant une période — la longueur de
$\frac{s de diffu}{\lambda/(\omega\mu c)}$
diffusion $\delta = \surd$ devient petite devant $L$ — de sorte que les conditions aux limites, donc $L$,
cessent d'influer : $\langle_{\frac{\theta}{gi}^{AC}}\rangle$ ne dépend plus que de la capacité thermique du matériau. C'est précisément
pour cela que le ré me HF ne contient aucune information sur $L$, et que la comparaison des deux
asymptotes en donne une (Q40).

**Question 39**

**Stratégie.** La phase est l'argument de $\langle\theta_{AC}\rangle$ (Q32 : $\varphi_{3\omega} = \phi$) ; il suffit de reprendre les deux limites
précédentes.
**Rédaction.** Basses fréquences (Q36) : $\langle\theta_{AC}\rangle \rightarrow JL^{2}/6 \in \mathbb{R}_{+}^{\ast}$, donc

$\varphi_{3\omega,BF} = 0$

L'échauffement suit la puissance Joule sans retard : régime quasi-statique.
Hautes fréquences (Q38) : $\langle\theta_{AC}\rangle \simeq -j \frac{J\lambda}{4\mu c\omega}$, nombre imaginaire pur de partie imaginaire

négative, donc
$\varphi_{3\omega,HF} = -\frac{\pi}{2} = -90^{\circ}$

L'échauffement est en quadrature retard sur la puissance : le filament se comporte en pur
accumulateur d'énergie ( $\mu cS \partial_{t}\theta \simeq p_{J,lin}$, donc $\theta$ est l'intégrale de la source, d'où le retard de $\pi/2$).
$\square$

**Commentaire du correcteur.** Le signe du déphasage doit être négatif : un système physique
dissipatif retarde sur son excitation, il ne l'anticipe pas. On vérifiera sur la figure 6 que la phase
mesurée est bien comprise entre $0$ et $-90^{\circ}$, ce qui valide à la fois la convention de l'énoncé et le
calcul.

**Question 40**

**Stratégie.** La fréquence caractéristique est celle où les deux comportements limites deviennent
comparables : on égale les deux expressions asymptotiques de $U_{3\omega}$.
**Rédaction.** L'égalité $U_{3\omega,BF} = U_{3\omega,HF}$ s'écrit

$2$
$\frac{aR_{0}I_{0}JL}{12} = \frac{aR_{0}I_{0}J\lambda}{8\mu c\omega_{c}} \Leftarrow\Rightarrow \frac{L^{2}}{12} = \frac{\lambda}{8\mu c\omega_{c}} \Leftarrow\Rightarrow \omega_{c} = \frac{3\lambda}{2L^{2}\mu c}$

Cette pulsation est bien caractéristique du problème : c'est celle po aquelle la longueur de diffusion
$\frac{ur l}{2/3}$
thermique $\delta = \surd\lambda/(\omega\mu c)$ devient de l'ordre de $L$ (ici $\delta(\omega_{c}) = L\surd$ ), c'est-à-dire la frontière entre
le régime où la chaleur atteint les thermostats et celui où elle reste confinée.
Deux fréquences se déduisent de $\omega_{c}$, selon la grandeur que l'on repère :

$f_{c}^{(courant)} = \frac{\omega_{c}}{2\pi} = \frac{3\lambda}{4\pi L^{2}\mu c}$ et $f_{c}^{(therm.)} = \frac{2\omega_{c}}{2\pi} = \frac{3\lambda}{2\pi L^{2}\mu c} .$

$f_{réque}\{_{nce du courant}\}_{,}\{_{abscisse de la fi}\}_{gure 6} f_{ré}\{_{quence de l'exci}\}_{ta}\{_{tion thermique}\}_{2\omega}$

La seconde est exactement l'expression donnée par l'énoncé : celui-ci repère donc le régime par la
fréquence de l'excitation thermique, qui est la grandeur naturelle du problème (c'est elle qui apparaît
dans $m$ ). Comme l'abscisse de la figure 6 est la fréquence du courant, c'est $fc = \frac{3\lambda}{4\pi L^{2}\mu c}$ que
$2 (courant)$

l'on lira sur le graphe en Q41–Q42. $\square$

**Commentaire du correcteur.** La question est un « montrer que » : il faut mener l'égalité des
asymptotes jusqu'au bout, en simplifiant $aR_{0}I_{0}J$ des deux côtés. Deux avertissements. (i) Pulsation
et fréquence : le facteur $2\pi$ est source d'erreurs, et il s'ajoute ici au facteur $2$ entre $\omega$ (courant) et $2\omega$
(thermique) — il faut dire explicitement laquelle des deux fréquences on manipule, sous peine de se
tromper d'un facteur 2 sur $L$ en Q42. (ii) Le résultat s'écrit aussi $\omega_{c} = 3D/(2L^{2})$ avec $D = \lambda/(\mu c)$
la diffusivité thermique : c'est la forme homogène à retenir, $[D] = m^{2} \cdot s^{-1}$ et $L^{2}/D$ est bien un
temps.

**Question 41**

**Stratégie.** Confronter point par point les quatre prédictions établies (plateau BF, phase nulle BF,
pente $-1$ HF, phase $-90^{\circ}$ HF), puis vérifier que la fréquence de transition et le niveau du plateau
sont du bon ordre de grandeur pour la géométrie nominale.
**Rédaction.** Relevés sur la figure 6 (les valeurs sont lues sur les graduations logarithmiques) :

$f$ (Hz) 2 10 100 300 1000 10000
$\vert AUr^{3}g^{\omega}(/UI_{3\omega}^{3 0}\vert/$ ( $IV_{3 0}\cdot)$ A $(_{\circ}^{-})^{3}$) 206 $-$ 2 $5$ 5 $-2$ 2 $6$ 3 $-5$ 1 $5$ 5 $-$ 5 $7$, $7$ 7 $-$ 0, $9$ 63 $4$

(a) Régime basses fréquences. Entre $2$ et $100$ Hz l'amplitude varie de moins de $10 \%$ : c'est bien
un plateau, conformément à la Q36 qui prévoit une limite finie indépendante de $\omega$. La phase y est
nulle à quelques degrés près, conformément à la Q39. $\checkmark$

(b) Régime hautes fréquences. De $1$ à $10$ kHz, l'amplitude passe de $5,7$ à $0,63$, soit une division
par $9,1 \simeq 10$ pour une décade : c'est la pente $-1$ prévue par la Q38 ( $U_{3\omega} \propto 1/\omega$). La phase atteint
$-94^{\circ}$, compatible avec la limite $-90^{\circ}$ de la Q39 aux incertitudes de mesure près. $\checkmark$

(c) Proportionnalité en $I_{0}^{3}$. L'ordonnée choisie par les auteurs, $U_{3\omega}/I_{0}^{3}$, n'a de sens que si $U_{3\omega} \propto I_{0}^{3}$
: c'est ce qu'établit la Q32 combinée à $J \propto I_{0}^{2}$. $\checkmark$

(d) Fréquence de transition. L'intersection des deux asymptotes se lit en prolongeant le plateau
( $25,5$ V $\cdot A^{-3}$) et la droite HF (qui passe par $(10^{3};5,7)$ et $(10^{4};0,63)$, soit $\vert U_{3\omega}/I_{0}^{3}\vert \simeq 6,0 \times 10^{3}/f$) :

$f_{c}^{(courant)} = \frac{6,0 \times 10^{3}}{25,5} \simeq 2,3 \times 10^{2} Hz.$

La phase franchit $-45^{\circ}$ vers $2\times10^{2}$ Hz, ce qui corrobore l'ordre de grandeur. Or, pour la géométrie
nominale $L = 100 \mu m$, la Q40 prévoit

$f_{c}^{(courant)} = \frac{3\lambda}{4\pi L^{2}\mu c} = \frac{3 \times 38}{4\pi \times (10^{-4})^{2} \times 19,9 \times 10^{3} \times 150} = \frac{114}{3,75 \times 10^{-1}} = 3,0 \times 10^{2} Hz,$

du même ordre que la valeur mesurée, à $25 \%$ près. $\checkmark$

(e) Niveau du plateau. La Q37 prévoit, pour la géométrie nominale,

$\frac{U_{3\omega,BF}}{I^{3}} = \frac{a\rho_{0}L}{6\lambda S^{3}} = \frac{1,66 \times 10^{-3} \times (1,9 \times 10^{-7})^{2} \times 10^{-12}}{6 \times 38 \times (1,96 \times 10^{-11})^{3}} = \frac{6,0 \times 10^{-29}}{1,73 \times 10^{-30}} = 35 V \cdot A ,$
$2 3 -3$

$0$
à comparer aux $25,5$ mesurés : même ordre de grandeur, à $30 \%$ près. $\checkmark$

Les mesures sont compatibles avec le modèle ; les écarts ( $25$ à $30 \%$) traduisent l'écart de la pointe réelle à ses cotes nominales.

Les deux écarts vont d'ailleurs dans le même sens : $f_{c}$ plus basse et plateau plus faible que prévu
signifient tous deux une pointe un peu plus longue et un peu plus épaisse que le nominal — c'est ce
que la Q42 va quantifier. $\square$

plateau $U_{3\omega,BF}/I_{0}^{3} = 25,5f^{c} \simeq 2,3 \cdot 10^{2}$ Hz
$3$)
$-$
$\cdot$ A $10^{1}$
$3\vert$ V $(_{0}$

$I$
$/_{\omega}$
$3$ pente $-1$
$\vert U 10^{0}$

mesures (figure 6)

$10^{0} 10^{1} 10^{2} 10^{3} 10^{4}$
Fréquence du courant $f$ (Hz)

$0$
$\varphi_{3\omega,BF} = 0$
$\circ$)
( $-20$
$3)_{0}$
$I/_{\omega} -40$
$3$
$U(g -60$
$r$
$A$
$-80$
$\varphi$ m $3\omega$ e$,H$ su $F$ r $=$ es$-$ (fi $90g^{\circ}$ ure 6)
$-100 0 1 2 3 4$
$10 10 10 10 10$
Fréquence du courant $f$ (Hz)

Figure 8: Confrontation des mesures de la figure 6 de l'énoncé aux prédictions des questions Q36
à Q39 (points : relevés ; tirets : asymptotes). À gauche, le plateau basses fréquences et la droite
de pente $-1$ se coupent en $f_{c} \simeq 2,3 \times 10^{2}$ Hz. À droite, la phase part de $0$ et tend vers $-90^{\circ}$,
franchissant $-45^{\circ}$ au voisinage de la même fréquence.

**Commentaire du correcteur.** « Vérifier la compatibilité » suppose une confrontation chiffrée,
prédiction par prédiction : constater « ça ressemble bien à un filtre passe-bas » ne vaut rien. Le
contrôle le plus probant est celui de la pente HF, qui se fait en deux lectures et ne dépend d'aucun
paramètre matériau. Piège d'unité : l'ordonnée est en $V \cdot A^{-3}$, ce n'est pas une tension — toute
comparaison doit passer par $U_{3\omega}/I_{0}^{3}$.

**Question 42**

**Stratégie.** Deux mesures indépendantes, deux inconnues : la fréquence de coupure donne $L$ (Q40,
où $R$ n'intervient pas), puis le niveau du plateau donne $R$ (Q37, où $L$ est désormais connue). L'ordre
est imposé.
**Rédaction.** Demi-longueur $L$. La Q40 donne $fc = \frac{3\lambda}{4\pi L^{2}\mu c}$, d'où
$(courant)$

$\surd$
$L = \frac{3\lambda}{4\pi \mu cf_{c}}.$

Avec $\mu c = 19,9 \times 10^{3} \times 150 = 2,99 \times 10^{6} J \cdot m^{-3} \cdot K^{-1}$, $\lambda = 38 W \cdot m^{-1} \cdot K^{-1}$ et $f_{c} = 2,3 \times 10^{2} Hz$
(Q41) :
$\sqrt{1,32 \times 10^{-8}}\surd$
$L = \frac{3 \times 38}{4\pi \times 2,99 \times 10^{6} \times 2,3 \times 10^{2}} = \frac{114}{8,63 \times 10^{9}} = \surd ,$

$-4 2$
$\frac{L \simeq 1,2 \times 10 m = 1,2 \times 10 \mu m}{a valeur nominale 100 \mu m.}$

soit environ $15 \%$ de plus que l
Rayon $R$. La Q37, écrite avec la grandeur portée en ordonnée sur la figure 6, $K \equiv U_{3\omega,BF}/I_{0}^{3} =$
$25,5 V \cdot A^{-3}$ :
$R = \bigl(\frac{a\rho_{0} L}{6\pi^{3}\lambda K}^{2 3}\bigr)^{1/6} .$

Numériquement, avec $L = 1,15 \times 10^{-4}$ m donc $L^{3} = 1,52 \times 10^{-12} m^{3}$ :

numérateur $= 1,66 \times 10^{-3} \times (1,9 \times 10^{-7})^{2} \times 1,52 \times 10^{-12} = 9,1 \times 10^{-29},$

dénominateur $= 6 \times \pi^{3} \times 38 \times 25,5 = 1,80 \times 10^{5}, R^{6} = 5,1 \times 10^{-34} m^{6},$

$log_{10} R = \frac{-33,30}{6} = -5,55 =\Rightarrow R \simeq 2,8 \mu m$

soit environ $13 \%$ de plus que le rayon nominal $2,5 \mu m$.
Contrôle. Avec ce couple $(L,R)$, la résistance à froid vaut $R_{0} = 2\rho_{0}L/(\pi R^{2}) = 1,7 \Omega$, voisine de
la valeur nominale $1,9 \Omega$ ; et les deux écarts trouvés ( $+15 \%$ sur $L$, $+13 \%$ sur $R$) sont cohérents
avec le constat de la Q41 (fréquence de coupure plus basse et plateau plus faible que prévu). Ils
sont du même ordre que les incertitudes de fabrication annoncées en tête de partie C : la méthode
$3\omega$ atteint bien son objectif, mesurer la géométrie de la pointe sans microscope électronique. $\square$

**Commentaire du correcteur.** L'ordre des deux déterminations est imposé et doit être justifié
: $f_{c}$ ne dépend que de $L$ (les paramètres $\rho_{0}$ et $R$ se simplifient dans le rapport des asymptotes), tandis
que le plateau dépend des deux — c'est ce découplage qui rend la méthode opérante, et le signaler
est le cœur de la question. Deux précautions numériques : lire $f_{c}$ comme abscisse de l'intersection
des asymptotes et non comme la fréquence où la courbe « commence à descendre » ; et vérifier que
$L$ et $R$ trouvés restent proches du nominal, faute de quoi il faut soupçonner un facteur $2$ ou $2\pi$ égaré
(cf. la mise en garde de la Q40).

**II — Traitement électronique du signal**

**Question 43**

**Stratégie.** Le voltmètre étant d'impédance infinie, aucun courant ne passe par la branche $AB$ :
les deux branches du pont sont indépendantes, chacune constituant un simple diviseur. Celle qui
contient la pointe est la branche $R_{2}$– $R_{p}$.
**Rédaction.** Le voltmètre idéal n'absorbe aucun courant : la branche $A-B$ est parcourue par
un courant nul, et $R_{2}$ et $R_{p}$ sont donc en série entre les deux bornes du générateur (figure 9). La
loi des mailles sur cette branche donne $e(t) = (R_{2} + R_{p})i(t)$, soit

$i(t) = \frac{e(t)}{R_{2} + R_{p}}$

Seules $R_{2}$ et $R_{p}$ interviennent : $R_{1}$ et $R_{c}$ appartiennent à l'autre branche et n'ont aucune influence
sur $i$. $\square$

$R_{1} R_{2}$

$\frac{v(t)}{V}$

B A
$e(t)$
$i(t)$

$R_{c}$ (réglable) $R_{p}$ (pointe)

Figure 9: Pont de Wheatstone de la figure 7 de l'énoncé. Le voltmètre étant idéal, les deux branches
$R_{1}$– $R_{c}$ et $R_{2}$– $R_{p}$ sont deux diviseurs de tension indépendants ; $R_{c}$ règle l'équilibre du pont.

**Commentaire du correcteur.** L'hypothèse d'impédance infinie doit être invoquée
explicitement : c'est elle, et elle seule, qui découple les deux branches. Sans elle, le pont
serait un réseau à résoudre entièrement.

**Question 44**

**Stratégie.** Comparer $I_{0} = E/(R_{2} + R_{p})$ pour $R_{p} = R_{0}$ puis $R_{p} = 2R_{0}$, et former la variation
relative. Tout repose sur $R_{2} \gg R_{0}$.
**Rédaction.** D'après la Q43, l'amplitude du courant vaut $I_{0} = \frac{E}{R_{2} + R_{p}}$. Avec $R_{2} = 220 \Omega$ et

$R_{0} = 1,9 \Omega$ (Q10) :
$I_{0}(R_{0}) = \frac{E}{221,9}, I_{0}(2R_{0}) = \frac{E}{223,8},$

$\vert\frac{\Delta I_{0}}{I_{0}}\vert = \frac{I_{0}(R_{0}) - I_{0}(2R_{0})}{I_{0}(R_{0})} = 1 - \frac{221,9}{223,8} = \frac{1,9}{223,8} = 8,5 \times 10^{-3},$

$\vert\frac{\Delta I_{0}}{I_{0}}\vert \simeq 0,85 \% < 1 \%$

Commentaire physique demandé. Puisque $R_{2} \gg R_{p}$, la branche se comporte en quasi-source de
courant : $I_{0} \simeq E/R_{2}$, presque indépendante de $R_{p}$. Or les variations réelles de $R_{p}$ sont bien plus
faibles qu'un doublement : avec $a\langle\theta\rangle \simeq 0,09$ à $0,18$ (Q18, Q30), $R_{p}$ varie de $10$ à $20 \%$, ce qui donne
$\vert\Delta I_{0}/I_{0}\vert \simeq (\Delta R_{p}/R_{2}) \lesssim 2 \times 10^{-3}$, soit $0,2 \%$.

L'amplitude $I_{0}$ du courant est insensible à la température de la pointe : c'est ce qui légitime l'hypothèse « $I_{0}$ constant » des parties B et C.

$\square$

**Commentaire du correcteur.** La question ferme une boucle : l'hypothèse de courant imposé,
admise dès la Q12, est ici vérifiée sur le montage réel. Il faut le dire, c'est le sens de « commenter
». Piège de calcul : la variation relative se calcule sur $I_{0}$, pas sur $R_{p}$ — c'est $R_{2}$ au dénominateur
qui écrase l'effet, et non la petitesse de $\Delta R_{p}$ elle-même.

**Question 45**

**Stratégie.** Exprimer les potentiels de $A$ et de $B$ par deux diviseurs de tension indépendants (Q43),
puis éliminer $e(t)$ au profit de $i(t)$.

**Rédaction.** Prenons pour référence de potentiel le nœud inférieur du pont, le nœud supérieur
étant alors au potentiel $e(t)$.
Branche de droite ( $R_{2}$ puis $R_{p}$, parcourue par $i$) : $V_{A} = R_{p} i(t)$, avec $e = (R_{2} + R_{p})i$.
Branche de gauche ( $R_{1}$ puis $R_{c}$) : le courant y vaut $e/(R_{1} + R_{c})$, donc $V_{B} = \frac{R_{c}}{R_{1} + R_{c}} e(t)$.

La tension mesurée est $v = V_{A} - V_{B}$ (orientation de la flèche de la figure 7, de $B$ vers $A$) :

$v(t) = R_{p} i - \frac{R_{c}}{R_{1} + R_{c}} (R_{2} + R_{p})i = \frac{R_{p}(R_{1} + R_{c}) - R_{c}(R_{2} + R_{p})}{R_{c} + R_{1}} i(t).$

Le numérateur se simplifie : $R_{p}R_{1} + R_{p}R_{c} - R_{c}R_{2} - R_{c}R_{p} = R_{1}R_{p} - R_{2}R_{c}$, d'où

$v(t) = \frac{R_{1}R_{p} - R_{2}R_{c}}{R_{c} + R_{1}} i(t)$

On retrouve la condition d'équilibre classique du pont : $v = 0$ si et seulement si $R_{1}R_{p} = R_{2}R_{c}$. $\square$

**Commentaire du correcteur.** Deux fautes possibles. (i) L'orientation : $v = V_{A} - V_{B}$ et non
l'inverse ; la flèche de la figure 7 pointe de $B$ vers $A$, il faut la lire. (ii) Utiliser $i$ (le courant de la
branche de la pointe) et non $e$ : c'est l'énoncé qui impose la forme finale, et le passage de $e$ à $i$ se
fait par $e = (R_{2} + R_{p})i$, une substitution qui doit être écrite.

**Question 46 (question à prise d'initiative)**

**Stratégie.** On développe $v(t)$ avec $R_{p}(t)$ de la Q31 : le facteur $R_{1}R_{p}(t) - R_{2}R_{c}$ contient un
terme constant et un terme à $2\omega$ ; le produit par $i(t)$ engendre un fondamental (issu des deux)
et une harmonique 3 (issue du seul terme à $2\omega$). Le fondamental est énorme tant que le terme
constant subsiste : on annule ce terme constant en équilibrant le pont à la température moyenne de
fonctionnement. $\bigl[ \bigr]$
**Rédaction.** Avec $R_{p}(t) = R_{0} 1 + a\langle\theta_{DC}\rangle + a\langle\theta_{AC}\rangle cos(2\omega t + \phi)$ (Q31), posons

$\mathcal{R} \equiv R_{1}R_{0}\bigl(1 + a\langle\theta_{DC}\rangle\bigr) - R_{2}R_{c}$ (partie constante du numérateur).

Alors, avec $i(t) = I_{0} cos\omega t$ et la linéarisation de la Q32,

$v(t) = \frac{I_{0}}{R_{c} + R_{1}} \bigl[\mathcal{R}cos\omega t + \frac{aR_{1}R_{0}\langle\theta_{AC}\rangle}{2}\Bigl(cos(\omega t + \phi) + cos(3\omega t + \phi)\Bigr)\bigr].$

Les amplitudes des deux harmoniques utiles valent donc

$V_{3\omega} = \frac{aR_{1}R_{0}I_{0}\langle\theta_{AC}\rangle}{2(R_{c} + R_{1})}, V_{\omega} = \frac{I_{0}}{R_{c} + R_{1}} \vert\mathcal{R} + \frac{aR_{1}R_{0}\langle\theta_{AC}\rangle}{2}e^{j\phi}\vert.$

Tant que $\mathcal{R}$ est de l'ordre de $R_{1}R_{0}$, on retrouve le rapport $V_{\omega}/V_{3\omega} \sim 2/(a\langle\theta_{AC}\rangle) \sim 10^{3}$ annoncé par
l'énoncé. Pour ramener ce rapport à l'unité, il faut et il suffit d'annuler $\mathcal{R}$, c'est-à-dire d' **équilibrer**
**le pont à la température moyenne de fonctionnement** :

$\mathcal{R} = 0 \Leftarrow\Rightarrow R_{c} = \frac{R_{1}R_{0} 1 + a\langle\theta_{DC}\rangle}{R_{2}}\bigl( \bigr)$

Il reste alors $V_{\omega} = V_{3\omega}$ exactement : le fondamental résiduel, engendré par le battement entre
l'oscillation thermique à $2\omega$ et le courant à $\omega$, ne peut pas être supprimé — mais il est du même
ordre que l'harmonique 3, ce qui est précisément ce que demande l'énoncé.
Application numérique. Avec $R_{1} = 1 k\Omega$, $R_{2} = 220 \Omega$, $R_{0} = 1,9 \Omega$ et $\langle\theta_{DC}\rangle = JL^{2}/6 \simeq 54$ K
(Q30 et Q18, pour $I_{0} = 50$ mA), soit $a\langle\theta_{DC}\rangle \simeq 0,09$ :

$R_{c} = \frac{1000 \times 1,9 \times 1,09}{220} = 9,4 \Omega, R_{c} \simeq 9 \Omega ($ une dizaine d'ohms$)$

C'est bien une résistance réglable qu'il faut, comme le montre le symbole de la figure 7 : $\langle\theta_{DC}\rangle$ dépend
de $I_{0}$ et de la pointe, donc l'équilibrage se fait in situ, en annulant le fondamental à l'oscilloscope.
Ordre de grandeur du signal utile. Avec $\langle\theta_{AC}\rangle = \langle\theta_{DC}\rangle \simeq 54$ K à basse fréquence, $I_{0} = 50$ mA
et $R_{c} + R_{1} \simeq R_{1}$ : $V_{3\omega} \simeq \frac{1,66\times10^{-3}\times1,9\times5\times10^{-2}\times54}{2} \simeq 4 mV$ — parfaitement mesurable par détection
synchrone. $\square$

**Commentaire du correcteur.** Question à prise d'initiative : c'est la démarche qui compte, et
elle tient en une phrase à écrire avant tout calcul — « équilibrer le pont à la température moyenne
pour annuler le fondamental d'origine résistive ». Trois pièges. (i) Oublier la correction $1 + a\langle\theta_{DC}\rangle$
donne $R_{c} = 8,6 \Omega$ : l'écart est de $9 \%$, donc le pont resterait déséquilibré de $9 \%$ et le fondamental
serait encore $\sim 10^{2}$ fois trop grand. La correction n'est donc pas cosmétique. (ii) Croire qu'on peut
annuler totalement le fondamental : le terme de battement subsiste par construction, et l'énoncé
le sait, qui demande « du même ordre de grandeur » et non « négligeable ». (iii) Ne pas conclure
sur le caractère réglable de $R_{c}$, alors que le schéma de l'énoncé le représente explicitement par une
flèche.

**Bilan.** Le sujet forme une chaîne complète de métrologie : fabriquer (partie A, électrochimie),
modéliser et étalonner le capteur (partie B, ailette thermique et conductances de contact), puis
mesurer les paramètres du capteur lui-même par une méthode fréquentielle (partie C, méthode $3\omega$).
Les deux résultats à retenir sont la saturation du signal pour $\lambda_{e} \gg \lambda$ — la microscopie thermique ne
discrimine que les mauvais conducteurs, parce que la résistance de contact devient le maillon limitant
— et le découplage de la partie C : la fréquence de coupure ne dépend que de $L$, le plateau des deux
paramètres, ce qui permet de les extraire l'un après l'autre. Les valeurs obtenues, $L \simeq 1,2\times10^{2} \mu m$ et
$R \simeq 2,8 \mu m$, s'écartent d'une dizaine de pour cent des cotes nominales : c'est exactement l'incertitude
de fabrication que la partie C se proposait de lever.
