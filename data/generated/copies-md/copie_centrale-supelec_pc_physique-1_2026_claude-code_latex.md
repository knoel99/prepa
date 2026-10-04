# Copie corrigée — Physique 1

Concours Centrale-Supélec, session 2026 — filière PC — durée 4 heures
Autour des gouttes et des bulles

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore paru (publication attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de physique des filières PCSI et PC (millésime 2021). Aucune statistique, aucune attente, aucune
citation n'est ici attribuée à un jury : les blocs « Commentaire du correcteur » ne signalent que les
pièges intrinsèques des questions et les exigences du programme.

**Thème et fil directeur.** Le sujet met bout à bout trois problèmes de films minces et d'interfaces,
rigoureusement indépendants. La partie A traite l'évaporation d'une goutte d'eau : diffusion de
particules en régime quasi-stationnaire, puis couplage avec la diffusion thermique — la goutte se
refroidit en s'évaporant, ce qui ralentit son évaporation ; l'application finale est le psychromètre. La
partie B décrit l'enduction centrifuge : un écoulement de lubrification en référentiel tournant, où la
force centrifuge étale la goutte et la viscosité freine ; on en tire la loi d'amincissement du film. La
partie C mesure l'épaisseur d'un film de bulle par interférences à ondes multiples en transmission,
et exploite les images expérimentales pour ajuster une loi de drainage.
Le fil directeur commun est un couplage entre un transport et une géométrie qui évolue : à
chaque fois, un flux (de matière, de quantité de mouvement, d'énergie) est calculé à géométrie figée
— approximation quasi-stationnaire — puis reporté dans un bilan qui fait évoluer cette géométrie.
C'est le même geste, répété trois fois.

**Carte stratégique (fondée sur la structure de l'énoncé).** Aucun barème n'étant public, ce
qui suit ne classe pas les questions par « rentabilité » mais décrit les dépendances entre questions,
seule information exploitable le jour de l'épreuve.
• **Trois parties totalement indépendantes** (l'énoncé le dit) : A (Q1–Q22, 22 questions), B
(Q23–Q39, 17 questions), C (Q40–Q50, 11 questions). On peut donc commencer par n'importe
laquelle sans rien perdre.
• **Les questions à numéro souligné** — Q18, Q22 et Q50 — demandent de l'initiative : l'énoncé
annonce explicitement qu'elles sont valorisées et que le temps qu'elles coûtent est pris en compte.
Ce sont les seules qui ne se traitent pas « en suivant ».
• mm **Pa** aa **r** isss **t** e **i** c **e**/hcah **A** qaul:eeulerm)ba;liolllceosnQr1eé–sstuQlc9taoetussrtt(.4u)nL,ee(c5bh),laoî(cn8e)Qsé1et0rar–néQte1d(8oFniecnsktés $\rightarrow$ l,eucAnœeRueQrrSrpehu $\rightarrow$ yrsnibqeiulasenedpdureopmpraoagbseslèepm $\rightarrow$ aes :(locooinuepnplae $d$ g $u^{2}$ et)

repartir de l'énoncé à chaque question.
• **Partie B** : Q23–Q29 est un chapelet de justifications d'ordre de grandeur qui conduisent toutes à
la même équation simplifiée (12), elle aussi donnée. Q30–Q36 est en revanche une véritable chaîne
de calcul ; les formules (13) et (14) étant fournies, on peut sauter un maillon et reprendre plus
loin.
• **Partie C** : les interférences à ondes multiples ne sont pas au programme de PC (seules les
interférences à deux ondes le sont, cf. programme PC §1.2–1.4) ; l'énoncé les construit entièrement,
résultats (15) et (16) fournis. Les outils réellement mobilisés — série géométrique, amplitudes
complexes, franges d'égale épaisseur — sont, eux, au programme.
• **Deux questions demandent de lire des figures**, et rien ne les remplace : Q49 (et Q50) exigent

la figure 13 (courbe $R(\alpha)$) et les images 12c–12e. Une réponse qualitative sans relevé chiffré sur
la figure 13 laisse la question à moitié traitée.
## Partie A — Évaporation d'une goutte d'eau

**I — Évolution du rayon d'une goutte sphérique**

**Question 1**

**Stratégie.** Question de cours de thermodynamique du corps pur (programme PCSI, corps pur
diphasé). Il faut la définition d'équilibre, pas une paraphrase, puis le sens de variation justifié.
**Rédaction.** À une température $T$ donnée, la pression de vapeur saturante $p_{sat}(T)$ d'un corps pur
est la pression de sa vapeur lorsque celle-ci est en équilibre avec sa phase liquide : c'est la pression
du palier de changement d'état liquide–vapeur à la température $T$, c'est-à-dire l'ordonnée du point
d'abscisse $T$ de la courbe de vaporisation dans le diagramme $(T,p)$ du corps pur.
$p_{sat}$ est une fonction strictement croissante de $T$ : la relation de Clapeyron donne

$\frac{dp_{sat}}{dT} = \frac{\Delta h_{vap}}{T (v_{g} - v_{\ell})} > 0,$

puisque la vaporisation est endothermique ( $\Delta h_{vap} > 0$) et s'accompagne d'une dilatation ( $v_{g} > v_{\ell}$).
Les données de l'énoncé le confirment : $p_{sat}$ passe de $6,1 \times 10^{2}$ Pa à $273,15$ K à $2,3 \times 10^{3}$ Pa à
$293,15$ K. $\square$

**Commentaire du correcteur.** Le piège est de définir $p_{sat}$ comme « la pression maximale de
vapeur » sans dire par rapport à quoi : la formulation correcte est « pression de la vapeur en
équilibre avec le liquide ». Justifier la croissance par Clapeyron plutôt que par « il fait plus chaud
donc ça s'évapore plus » coûte une ligne et vaut mieux.

**Question 2**

**Stratégie.** Argument de symétrie : on identifie le groupe d'invariance du problème complet
(géométrie et conditions aux limites et forces) avant de conclure.
**Rédaction.** La pesanteur étant négligée, le problème ne comporte aucune direction privilégiée :
la goutte est une sphère de centre $O$, le milieu extérieur (air humide) est homogène et à l'infini la
concentration vaut $c_{\infty}$, uniforme. L'ensemble géométrie + conditions aux limites est donc invariant
par toute rotation autour de $O$.
Par conséquent le champ scalaire $c$ est invariant par ces rotations : en coordonnées sphériques
$(r,\theta,\varphi)$ de centre $O$, $c(\vec{r},t) = c(r,t)$. La loi de Fick (question suivante) donne alors

$\vec{\jmath}_{m} = -D -$ g$-$ ra $\rightarrow$ d $c = -D \frac{\partial c}{\partial r} \vec{e}_{r},$

en utilisant le gradient sphérique du formulaire : le vecteur densité de courant est radial et de norme
ne dépendant que de $r$ et $t$ — le flux diffusif est bien à symétrie sphérique. $\square$

**Commentaire du correcteur.** Il ne suffit pas d'invoquer « la goutte est sphérique » : c'est la
symétrie du problème tout entier (y compris la condition à l'infini et l'absence de pesanteur, que
l'énoncé prend soin de préciser) qui impose l'invariance. Écrire le gradient sphérique en toutes lettres
établit la seconde moitié de la question, celle qu'on oublie le plus souvent.

**Question 3**

**Rédaction.** La loi de Fick relie le vecteur densité de courant diffusif de masse au gradient de
concentration en masse :
$--\rightarrow$
$\frac{\vec\jmath_{m} = -Dgradc}{l :}$

avec, en unités du Système Internationa

grandeur signification unité SI
$c$ concentration en masse de vapeur d'eau kg $\cdot m^{-3}$
$\vec{\jmath}_{m}$ densité de courant diffusif de masse kg $\cdot m^{-2}\cdot s^{-1}$
$D$ coefficient de diffusion $m^{2}\cdot s^{-1}$

Le signe $-$ traduit le caractère dissipatif du transport diffusif : la matière migre des zones concentrées
vers les zones diluées.
**Commentaire du correcteur.** $\vec{\jmath}_{m}$ est ici une densité de courant de masse (et non de particules)
: l'unité kg $\cdot m^{-2}\cdot s^{-1}$ est la seule cohérente avec $c$ en kg $\cdot m^{-3}$. L'homogénéité de $D$ se retrouve d'un
coup d'œil sur la loi elle-même.

**Question 4**

**Stratégie.** La vapeur d'eau est un gaz parfait : on convertit une pression partielle en concentration
massique, puis on traduit les deux informations physiques données par l'énoncé (équilibre liquide–
vapeur en $r = r_{g}$, atmosphère imposée à l'infini).
**Rédaction.** La vapeur d'eau suit la loi des gaz parfaits : dans un volume $V$ contenant $n$ moles de
vapeur sous la pression partielle $p(r,t)$ à la température $T$, $pV = nRT$, donc

$c(r,t) = \frac{nM_{eau}}{V} = \frac{M_{eau} p(r,t)}{RT}$

(la température étant ici uniforme et égale à $T = T_{\infty}$).
Conditions aux limites. À la surface de la goutte, le liquide est en équilibre avec sa vapeur :
$p(r_{g},t) = p_{sat}(T)$, soit
$c(r_{g},t) = \frac{M_{eau} p_{sat}(T)}{RT} \equiv c_{sat}(T).$

Loin de la goutte, $p(r \rightarrow \infty,t) = p_{\infty}(T_{\infty}) = \mathcal{R}_{H} p_{sat}(T)$, soit

$c(r \rightarrow \infty,t) = \frac{M_{eau} p_{\infty}}{RT} = \mathcal{R}_{H} c_{sat}(T) \equiv c_{\infty}.$

Comme $\mathcal{R}_{H} \leqslant 1$, on a $c_{\infty} \leqslant c_{sat}$ : la concentration décroît de la goutte vers l'infini, le flux diffusif
est bien dirigé vers l'extérieur. $\square$

**Commentaire du correcteur.** Deux erreurs classiques : utiliser la masse molaire de l'air $M_{air}$
(qui n'intervient nulle part ici — c'est une donnée-leurre du sujet), et oublier que $\mathcal{R}_{H}$ est défini avec
$p_{sat}(T_{\infty})$, ce qui donne directement $c_{\infty} = \mathcal{R}_{H} c_{sat}$ sans calcul. Signaler le signe de $c_{sat} - c_{\infty}$ prépare
la suite.

$c(r)$

$c_{sat}$
$c(r) = c_{\infty} + (c_{sat} - c_{\infty})\frac{r_{g}}{r}$

$c_{\infty} = \mathcal{R}_{H}c_{sat}$

$rg 2r_{g} 3r_{g} 4r_{g} 5r_{g}$

$r$ (unité : $r_{g}$)

Figure 1: Profil stationnaire de concentration en masse de vapeur d'eau autour de la goutte (question
Q6). La décroissance en $1/r$ est la signature du régime stationnaire à symétrie sphérique ; le gradient
à la surface, donc le flux, varie comme $1/r_{g}$.

**Question 5**

**Stratégie.** L'approximation des régimes quasi-stationnaires (ARQS) consiste à figer la géométrie
pendant l'établissement du profil diffusif. Le critère est donc la comparaison de deux temps : celui
d'établissement du profil et celui d'évolution de la source.
**Rédaction.** L'équation de diffusion $\partial c/\partial t = D \Delta c$ est homogène : sur une échelle de longueur $\ell$, le
temps caractéristique d'établissement du profil stationnaire est $\tau_{diff} \sim \ell^{2}/D$. Ici l'échelle pertinente
est le rayon de la goutte, $\ell \sim r_{g0}$ (c'est la seule longueur du problème, et c'est sur cette distance que
le profil varie notablement, cf. figure ci-dessus). La « source » du phénomène diffusif est la goutte
elle-même, qui évolue sur sa durée de vie $t_{0}$. Le critère quantitatif est donc

$2$
$\tau_{diff} = \frac{r_{g0}}{D} \ll t_{0}$

Ce critère sera vérifié numériquement en Q9.
**Commentaire du correcteur.** L'énoncé demande un critère quantitatif : une phrase du type « la
goutte évolue lentement » ne répond pas. Le point délicat est le choix de la longueur caractéristique
: ce n'est ni la taille du récipient (infinie ici) ni le libre parcours moyen, c'est le rayon de la goutte,
seule longueur du problème.

**Question 6**

**Stratégie.** En régime quasi-stationnaire et à flux conservatif, le flux total $\phi_{m}$ à travers toute sphère
centrée en $O$ est le même. On l'utilise comme constante d'intégration : c'est plus rapide que de
résoudre $\Delta c = 0$.
**Rédaction.** Soit $\phi_{m}$ le flux de masse d'eau sortant à travers la sphère de rayon $r > r_{g}$ :

$\phi_{m} = \int\int \vec{\jmath}_{m} \cdot dS\vec = 4\pi r^{2} j_{m}(r) = -4\pi r^{2}D \frac{dc}{dr}.$

$\vec{\jmath}_{m}$ étant à flux conservatif (admis par l'énoncé, en l'absence de création ou de disparition de molécules
d'eau entre $r_{g}$ et l'infini), $\phi_{m}$ ne dépend pas de $r$. On sépare les variables :

$\frac{dc}{dr} = -\frac{\phi_{m}}{4\pi Dr^{2}} =\Rightarrow c(r) = \frac{\phi_{m}}{4\pi Dr} + K.$

La condition $c(r \rightarrow \infty) = c_{\infty}$ impose $K = c_{\infty}$ ; la condition $c(r_{g}) = c_{sat}$ donne alors

$\phi_{m} = 4\pi D r_{g} \bigl(c_{sat}(T) - c_{\infty}\bigr).$

Avec $c_{sat} = M_{eau}p_{sat}(T)/RT$ et $c_{\infty} = \mathcal{R}_{H} c_{sat}$ (question Q4) :

$\phi_{m} = 4\pi r_{g} \frac{M_{eau}Dp_{sat}(T)}{RT} (1 - \mathcal{R}_{H})$

ce qui est bien la relation (2). Le flux est positif : la goutte perd effectivement de la masse. $\square$

**Commentaire du correcteur.** Le résultat est remarquable : le flux varie comme $r_{g}$ et non comme
$r_{g}^{2}$, alors que la surface d'échange varie comme $r_{g}^{2}$ — c'est le gradient de concentration à la surface,
en $1/r_{g}$, qui compense. Cette non-évidence est le point que la question teste. Attention aussi à
l'orientation : $\phi_{m}$ est sortant, donc $\vec{\jmath}_{m} \cdot dS\vec$ avec $dS\vec = dS \vec{e}_{r}$ ; un signe inversé ici donne une goutte
qui grossit.

**Question 7**

**Stratégie.** « Exprimer de deux manières » : d'un côté la perte par le flux, de l'autre la variation
géométrique du volume. L'égalité fournit l'équation différentielle.
**Rédaction.** Première expression (bilan de matière). Entre $t$ et $t + dt$, la goutte perd exactement
la masse qui traverse sa surface :
$dm = -\phi_{m} dt.$

Seconde expression (géométrie). La goutte reste sphérique et l'eau liquide est incompressible :
$m = \mu_{eau}\frac{4}{3}\pi r_{g}^{3}$, donc

$dm = \mu_{eau} 4\pi r_{g}^{2} dr_{g}.$

En égalant et en utilisant (2) :

$\mu_{eau} 4\pi r_{g}^{2} \frac{dr_{g}}{dt} = -4\pi r_{g} \frac{M_{eau}Dp_{sat}(T)}{RT}(1 - \mathcal{R}_{H}),$

et après simplification par $4\pi r_{g}$ (licite tant que $r_{g} /= 0$, c'est-à-dire tant que la goutte existe) :

$r_{g}(t) \frac{dr_{g}(t)}{dt} = -\frac{M_{eau}Dp_{sat}(T)}{\mu_{eau}RT} (1 - \mathcal{R}_{H})$

soit exactement la relation (3). $\square$

**Commentaire du correcteur.** Deux précautions : (i) le signe — la masse diminue, donc $dm =$
$-\phi_{m}dt$ ; (ii) l'exclusion de $r_{g} = 0$ avant de simplifier, cas dégénéré qui correspond précisément à la
disparition de la goutte, instant où le modèle cesse de valoir (le rayon devient comparable au libre
parcours moyen).

**Question 8**

**Stratégie.** Le membre de gauche est une dérivée exacte : $r_{g}r\dot_{g} = \frac{1}{2} d(r_{g}^{2})/dt$. C'est $r_{g}^{2}$, et non $r_{g}$,
qui est affine en $t$.
$2$
**Rédaction.** Posons $\kappa = \frac{M_{eau}Dp_{sat}(T)}{\mu_{eau}RT}(1 - \mathcal{R}_{H}) > 0$. L'équation (3) s'écrit $\frac{1}{2} \frac{d(r_{g})}{dt} = -\kappa$, d'où,

avec $r_{g}(0) = r_{g0}$ :
$r_{g}^{2}(t) = r_{g0}^{2} - 2\kappa t.$

La goutte disparaît ( $r_{g} = 0$) à la date $t_{0} = r^{2} /(2\kappa)$, d'où la forme compacte
$\frac{g0}{2}$

$r_{g}(t) = r_{g0} 1 - \frac{t}{t_{0}}$ pour $0 \leqslant t \leqslant t_{0}, t_{0} = \frac{\mu_{eau}RT r_{g0}}{2M_{eau}Dp_{sat}(T)(1 - \mathcal{R}_{H})}$
$\surd$

C'est la « loi en $d^{2}$ » : le carré du diamètre décroît linéairement avec le temps. $\square$

$1$

$0.5 rg/rg0 =$
$\sqrt{1 - t/t_{0}}$
$(r_{g}/r_{g0})^{2} = 1 - t/t_{0}$

$0$
$0 0.25 0.5 0.75 1$
$t/t_{0}$

Figure 2: Loi en $d^{2}$ : c'est le carré du rayon qui décroît linéairement. Le rayon, lui, chute avec une
tangente verticale en $t = t_{0}$ : la fin de vie de la goutte est brutale.

**Commentaire du correcteur.** L'erreur à éviter est de traiter (3) comme une équation linéaire du
premier ordre et d'annoncer une décroissance exponentielle : ce n'est pas le cas, la disparition se fait
qenu'toenmapscofimnpi.riMs leantsitornuncteurrleadteanlagesnotleutvioernti—caleetesnig $tn_{0}$ a(leviltaeslsime idt'eévdaupomroatdièolne c $\vert d$ o $rn_{g}$ t$/$ in $d$ u $t\vert$. $\rightarrow \infty$) montre

**Question 9**

**Stratégie.** Application numérique directe, puis retour sur le critère Q5, qu'on peut mettre sous une
forme physique remarquable.
**Rédaction.** Avec $\mathcal{R}_{H} = 0$, $r_{g0} = 1,0 \times 10^{-3}$ m, $\mu_{eau} = 1,0 \times 10^{3}$ kg $\cdot m^{-3}$, $R = 8,314$ J $\cdot K^{-1}\cdot$ mo $l^{-1}$,
$T = 293,15$ K, $M_{eau} = 18 \times 10^{-3}$ kg $\cdot$ mo $l^{-1}$, $D = 2,4 \times 10^{-5} m^{2}\cdot s^{-1}$ et $p_{sat} = 2,3 \times 10^{3}$ Pa :

$t_{0} = \frac{1,0 \times 10^{3} \times 8,314 \times 293,15 \times (1,0 \times 10^{-3})^{2}}{2 \times 18 \times 10^{-3} \times 2,4 \times 10^{-5} \times 2,3 \times 10^{3}} = \frac{2,44}{1,99 \times 10^{-3}}$

$t_{0} \simeq 1,2 \times 10^{3}$ s $\simeq 20$ min

Validité de l'ARQS. Le temps d'établissement du profil vaut
$2$
$\tau_{diff} = \frac{r_{g0}}{D} = \frac{10^{-6}}{2,4 \times 10^{-5}} = 4,2 \times 10^{-2}$ s$, \frac{\tau_{diff}}{t_{0}} = \frac{4,2 \times 10^{-2}}{1,2 \times 10^{3}} \simeq 3,4 \times 10^{-5} \ll 1.$

L'approximation est donc très largement justifiée. On peut d'ailleurs remarquer que le rapport se
simplifie analytiquement : en reportant l'expression de $t_{0}$,
$\frac{\tau_{diff}}{t_{0}} = \frac{2M_{eau} p_{sat}(T)(1 - \mathcal{R}_{H})}{\mu_{eau}RT} = \frac{2c_{sat}(1 - \mathcal{R}_{H})}{\mu_{eau}}.$

L'ARQS est valable parce que la masse volumique de la vapeur saturante ( $c_{sat} = 1,7\times10^{-2}$ kg $\cdot m^{-3}$)
est minuscule devant celle du liquide ( $10^{3}$ kg $\cdot m^{-3}$) : il faut évacuer un volume de vapeur $\mu_{eau}/c_{sat} \simeq$
$6 \times 10^{4}$ fois celui de la goutte pour la faire disparaître, donc la goutte évolue environ $3 \times 10^{4}$ fois
plus lentement que le profil de concentration. $\square$

**Commentaire du correcteur.** Le calcul est direct mais il faut vérifier l'ordre de grandeur : une
goutte millimétrique qui s'évapore en une vingtaine de minutes dans de l'air sec est physiquement
crédible ; un résultat en heures ou en secondes doit alerter. La forme simplifiée du critère n'est pas
exigée, mais elle transforme une vérification numérique en argument physique — c'est exactement
le genre d'initiative que l'énoncé annonce valoriser.

**II — Température de la goutte**

**II.1 — Mise en équation**

**Question 10**

**Stratégie.** On compare la résistance thermique interne de la goutte à la résistance externe de l'air
: c'est le nombre de Biot. Un second argument, temporel, confirme.
**Rédaction.** Argument de résistances. Les deux milieux ont la même géométrie sphérique et la même
échelle $r_{g}$ ; leurs conductances thermiques sont donc respectivement de l'ordre de $\lambda_{eau} r_{g}$ (dans la
goutte) et $\lambda_{air} r_{g}$ (dans l'air, cf. Q12 où l'on trouvera exactement $4\pi\lambda_{air}r_{g}$). Le rapport des écarts
de température qu'elles supportent est le nombre de Biot :

Bi $\sim \frac{R_{th,goutte}}{R_{th,air}} \sim \frac{\lambda_{air}}{\lambda_{eau}} = \frac{2,6 \times 10^{-2}}{0,61} = 4,3 \times 10^{-2} \ll 1.$

La quasi-totalité de la chute de température se produit dans l'air : à l'intérieur de la goutte, elle est
$\sim 4\%$ de $T_{\infty} - T_{g}$, soit moins de $1$ K sur les $15$ K trouvés plus loin. La température de la goutte
peut donc être considérée comme uniforme.
Argument temporel (confirmation). Le temps d'homogénéisation thermique de la goutte vaut

$2$
$\tau_{th} = \frac{\mu_{eau}c_{eau}r_{g0}}{\lambda_{eau}} = \frac{10^{3} \times 4,2 \times 10^{3} \times 10^{-6}}{0,61} \simeq 7$ s $\ll t_{0} \simeq 1,2 \times 10^{3}$ s$.$

La goutte s'homogénéise $\sim 200$ fois plus vite qu'elle ne s'évapore. $\square$

**Commentaire du correcteur.** La donnée $\lambda_{eau} = 0,61$ W $\cdot m^{-1}\cdot K^{-1}$ n'a d'autre usage dans tout
le sujet que cette question : elle est là pour être comparée à $\lambda_{air}$. Un candidat qui ne l'utilise pas
passe à côté de l'argument attendu. Le programme PC (§3.3) autorise explicitement à transposer
aux fluides au repos les équations établies pour les solides ; c'est ce qu'on fait ici pour l'air.

**Question 11**

**Rédaction.** La vaporisation d'un liquide consomme de l'énergie ( $\Delta h_{vap} = 2,4 \times 10^{6}$ J $\cdot$ k $g^{-1} >$
$0$ : c'est l'enthalpie massique qu'il faut fournir pour vaporiser 1 kg d'eau) : l'évaporation est
**endothermique**. Le système goutte prélève cette énergie sur lui-même, se refroidit, et un écart de
température s'installe :
$T_{g} < T_{\infty}$

Le régime permanent est atteint quand le flux thermique reçu de l'air compense exactement la
puissance consommée par le changement d'état. $\square$

**Commentaire du correcteur.** C'est l'expérience quotidienne du corps mouillé qui frissonne au
sortir de l'eau. La question sert de garde-fou : tout signe erroné dans les questions Q13 et Q17 se
détecte en revenant ici.

**Question 12**

**Stratégie.** La diffusion thermique dans l'air, en régime quasi-stationnaire et à symétrie sphérique,
e $\phi$ st f $\rightarrow$ orm $\phi$ el.lement identique à la diffusion de matière de Q6 : on transpose, avec $c \rightarrow T$, $D \rightarrow \lambda_{air}$ et
$m$ **th**
s **R** ta **é** t **d** io **a** n **c** n **ti** a **o** ir **n** e**.**;Denanls'alb'asiern,clee dtreansosuferrcte,eslte pfluurxemtheenrtmdiqiffuuesiefst(locoindseerFvoautriife.rL $\vec{\jmath_{t}}e^{h}$ ca $=$ lc$-$ ul $\lambda d^{ai}e^{r}-$ gQ$-$ ra $\rightarrow$ 6ds $T$ e)treatnqsupaossie-

mot pour mot : $T(r) = T_{\infty} + (T_{g} - T_{\infty})\frac{r_{g}}{r}$ et le flux thermique reçu par la goutte (donc entrant,

compté positivement vers $-\vec{e}_{r}$) vaut

$\phi_{th,d} = 4\pi\lambda_{air} r_{g} (T_{\infty} - T_{g}) =\Rightarrow R_{th,d} = \frac{1}{4\pi\lambda_{air} r_{g}}$

Unité. $[R_{th}] =$ K $\cdot W^{-1}$ (une résistance thermique est un écart de température par unité de flux
thermique) ; on le vérifie sur l'expression : $1/($ W $\cdot m^{-1} \cdot K^{-1} \times$ m$) =$ K $\cdot W^{-1}$. $\square$

**Commentaire du correcteur.** Il faut citer l'analogie plutôt que la subir : diffusion de particules
(programme PC §3.2) et diffusion thermique (§3.3) obéissent à la même équation, et c'est le même
calcul. Attention à l'unité : la tentation est d'écrire K $\cdot m^{2}\cdot W^{-1}$ (résistance surfacique) ; ici $R_{th,d}$
porte sur le flux total, donc K $\cdot W^{-1}$.

**Question 13**

**Stratégie.** Bilan d'énergie sur la goutte en régime permanent : la puissance thermique reçue par
conduction alimente exactement la vaporisation. On factorise ensuite pour faire apparaître la forme
(5).
**Rédaction.** On applique le premier principe à la goutte, en régime quasi-stationnaire (sa
température est stabilisée ; on néglige la variation d'énergie interne liée à la lente diminution de
sa masse devant les deux termes ci-dessous, ce qui revient à supposer $\tau_{th} \ll t_{0}$ — établi en Q10).
Pendant $dt$, la goutte reçoit $\phi_{th,d} dt$ de l'air et perd la masse $\phi_{m} dt$, qui emporte l'enthalpie de
vaporisation $\Delta h_{vap} \phi_{m} dt$. Le bilan s'écrit

$\phi_{th,d} = \Delta h_{vap} \phi_{m}.$

Avec Q12 et l'expression (4) fournie :

$4\pi\lambda_{air}r_{g} (T_{\infty} - T_{g}) = \Delta h_{vap} \times 4\pi r_{g} \frac{M_{eau}D}{R} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}}\bigr].$

Le facteur $4\pi r_{g}$ se simplifie (le résultat ne dépend pas du rayon, point capital pour la suite) :

$T_{\infty} - T_{g} = \frac{\Delta h_{vap}M_{eau}D}{\lambda_{air}R} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}}\bigr].$

On met enfin $\frac{p_{sat}(T_{\infty})}{T_{\infty}}$ en facteur dans le crochet :

$[ \cdot\cdot\cdot ] = \frac{p_{sat}(T_{\infty})}{T_{\infty}} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} \cdot \frac{T_{\infty}}{p_{sat}(T_{\infty})} - \frac{p_{\infty}(T_{\infty})}{p_{sat}(T_{\infty})}\bigr],$

et en reconnaissant $\mathcal{R}_{H} = p_{\infty}(T_{\infty})/p_{sat}(T_{\infty})$ :

$T_{\infty} - T_{g} = \frac{\Delta h_{vap}M_{eau}Dp_{sat}(T_{\infty})}{\lambda_{air}RT_{\infty}} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} \frac{T_{\infty}}{p_{sat}(T_{\infty})} - \mathcal{R}_{H}\bigr]$

C'est la relation (5). $\square$

**Commentaire du correcteur.** Trois points de rigueur : (i) le bilan est celui de la goutte, pas
de l'air — c'est elle qui reçoit $\phi_{th,d}$ et perd $\phi_{m}$ ; (ii) $\Delta h_{vap}$ est une enthalpie massique, donc elle
multiplie un flux de masse, pas un flux molaire ; (iii) la disparition de $r_{g}$ est le résultat structurant :
l'écart $T_{\infty} -T_{g}$ est le même pour toutes les tailles de goutte, ce qui rendra la loi en $d^{2}$ de Q8 encore
valable en Q18. Il faut le dire.

$\phi_{th,rad}$ (partie III)

air, $T_{\infty}$, $p_{\infty}$

$\phi_{th,d} \phi_{m}$
$T_{g}$
(reçu) (perdu)

goutte, rayon $r_{g}$

Figure 3: Bilan d'énergie de la goutte en régime permanent (Q13, complété en Q19–Q20) : la
conduction dans l'air et le rayonnement apportent la puissance que le changement d'état consomme.
L'équilibre fixe $T_{g} < T_{\infty}$.

**II.2 — Résolution numérique**

**Question 14**

**Stratégie.** La méthode de dichotomie exige (i) une fonction $f$ qui s'annule à la solution et (ii)
un intervalle $[a,b]$ sur lequel $f$ change de signe, avec $f$ continue. On écrit donc (5) sous la forme
$f(T_{g}) = 0$ en y injectant (6), puis on encadre $T_{g}$ par deux bornes physiques.
**Rédaction.** En reportant (6) dans (5) et en identifiant les constantes du programme,

$C_{1} = \frac{\Delta h_{vap} DM_{eau} p_{sat}(T_{\infty})}{\lambda_{air}RT_{\infty}}, C_{2} = \frac{\Delta h_{vap}M_{eau}}{R},$

la relation (5) s'écrit, avec $x = T_{g}$ :

$T_{\infty} - x = C_{1} \bigl[\frac{T_{\infty}}{x} exp\bigl(C_{2}\Bigl(\frac{1}{T_{\infty}} - \frac{1}{x}\Bigr)\bigr) - \mathcal{R}_{H}\bigr].$

On pose donc

`17 # à compléter :`
`18 def f(x):`
```
19 return Tinf - x - C1*(Tinf/x*np.exp(C2*(1/Tinf - 1/x)) - RH)
20
21 a = 273.0 # borne inférieure : la goutte reste liquide (T > Tfus)
22 b = 293.0 # borne supérieure : Tg < Tinf (l'évaporation refroidit, Q11)
```
Justification des bornes. D'après Q11, $T_{g} < T_{\infty} = 293$ K : on prend $b = T_{\infty}$, et $f(b) = -C_{1}(1 -$
$\mathcal{R}_{H}) < 0$ pour $\mathcal{R}_{H} < 1$. En $a = 273$ K (température de fusion, en deçà de laquelle la goutte ne
serait plus liquide et le modèle caduc), le calcul donne $f(a) \simeq +8,8 > 0$. La fonction $f$ est continue
sur $[273;293]$ (composée de fonctions continues, $x > 0$) et change de signe : la dichotomie converge.
Exécution. Le programme ainsi complété a été exécuté (Python 3, `scipy` 1.18) et renvoie
`Tg = 277.736328125 K`, à comparer aux $277,744$ K annoncés par l'énoncé : l'écart, $8 \times 10^{-3}$ K,
est inférieur à la tolérance `xtol=1e-2` demandée — la dichotomie ne définit sa racine qu'à $10^{-2}$ K
près, et le résultat dépend légèrement des bornes choisies. $\square$

**Commentaire du correcteur.** Trois fautes fréquentes et rédhibitoires ici : (i) écrire
`f(x) = Tinf - x` sans le second membre, c'est-à-dire oublier de mettre l'équation sous forme
annulée ; (ii) inverser $1/T_{\infty} - 1/T_{g}$ dans l'exponentielle, ce qui donne $p_{sat}(T_{g}) > p_{sat}(T_{\infty})$ et une
goutte plus chaude que l'air ; (iii) oublier le facteur $T_{\infty}/x$ devant l'exponentielle, qui vient de ce

que (5) fait intervenir $p_{sat}/T$ et non $p_{sat}$. Enfin, des bornes qui n'encadrent pas la racine font lever
une exception : les justifier en une phrase, comme ci-dessus, fait partie de la réponse. On notera au
passage deux imprécisions de commentaires dans le listing de l'énoncé : **Lambda** est une conductivité
thermique (et non un « coefficient de diffusion thermique »), et $\Delta h_{vap}$ s'exprime en J $\cdot$ k $g^{-1}$ (et non
en J/K/kg) ; cela ne change rien au calcul.

**II.3 — Résolution approchée**

**Question 15**

**Stratégie.** Le modèle (7) est affine : il est entièrement déterminé par deux points. L'énoncé fournit
$p_{sat}$ en $T_{\infty}$ et en $T_{fus}$ : on écrit (7) en $T = T_{fus}$ et on isole $\alpha$.
**Rédaction.** La concentration en masse de vapeur saturante est $c_{sat}(T) = M_{eau}p_{sat}(T)/(RT)$ (Q4).
En écrivant (7) en $T = T_{fus}$ :

$\frac{c_{sat}(T_{fus})}{c_{sat}(T_{\infty})} = \frac{p_{sat}(T_{fus})}{p_{sat}(T_{\infty})} \cdot \frac{T_{\infty}}{T_{fus}} = 1 - \alpha(T_{\infty} - T_{fus}),$

d'où $\bigl[ \bigr]$
$\alpha = \frac{1}{T_{\infty} - T_{fus}} 1 - \frac{p_{sat}(T_{fus})}{p_{sat}(T_{\infty})} \cdot \frac{T_{\infty}}{T_{fus}}$

Application numérique. $\frac{6,1 \times 10^{2}}{2,3 \times 10^{3}} = 0,265$ et $\frac{293,15}{273,15} = 1,073$, donc le crochet vaut $1-0,265\times1,073 =$

$0,715$, et
$\alpha = \frac{0,715}{20,0} =\Rightarrow \alpha \simeq 3,6 \times 10^{-2} K^{-1}$

$\square$

**Commentaire du correcteur.** Le piège est de confondre $c_{sat}$ et $p_{sat}$ : le modèle (7) porte sur
la concentration, donc le facteur $T_{\infty}/T_{fus}$ ne doit pas être oublié (il contribue pour $7\%$). Contrôle
d'homogénéité : $\alpha$ est bien en $K^{-1}$. Contrôle de valeur : $\alpha\Delta T \sim 0,5$ pour $\Delta T \sim 15$ K, donc la
vapeur saturante est divisée par deux entre $20^{\circ}$ C et $5^{\circ}$ C — ordre de grandeur correct.

**Question 16**

**Stratégie.** On réécrit le bilan de Q13 en concentrations plutôt qu'en pressions : le modèle (7)
devient alors linéaire en $\Delta T = T_{\infty} - T_{g}$, et l'équation implicite se résout algébriquement.

**Rédaction.** Le flux de masse (4) s'écrit exactement, avec $c = M_{eau}p/(RT)$ :

$\phi_{m} = 4\pi r_{g} \frac{M_{eau}D}{R} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}}\bigr] = 4\pi r_{g}D \bigl[c_{sat}(T_{g}) - c_{\infty}\bigr].$

Le bilan d'énergie de Q13, $\phi_{th,d} = \Delta h_{vap}\phi_{m}$, devient donc, après simplification par $4\pi r_{g}$ :

$\lambda_{air} \Delta T = \Delta h_{vap} D \bigl[c_{sat}(T_{g}) - c_{\infty}\bigr], \Delta T \equiv T_{\infty} - T_{g}.$

Or (7) donne $c_{sat}(T_{g}) = c_{sat}(T_{\infty})[1 - \alpha\Delta T]$, et Q4 donne $c_{\infty} = \mathcal{R}_{H} c_{sat}(T_{\infty})$. En posant

$K \equiv \frac{\Delta h_{vap} Dc_{sat}(T_{\infty})}{\lambda_{air}} = \frac{\Delta h_{vap} DM_{eau} p_{sat}(T_{\infty})}{\lambda_{air} RT_{\infty}} ($ homogène à une température$),$

il vient $\Delta T = K\bigl[1 - \alpha\Delta T - \mathcal{R}_{H}\bigr] \Leftarrow\Rightarrow \Delta T (1 + K\alpha) = K (1 - \mathcal{R}_{H}),$

soit exactement la relation (8) :

$T_{\infty} - T_{g} = \frac{K}{1 + K\alpha} (1 - \mathcal{R}_{H}), K = \frac{\Delta h_{vap} DM_{eau} p_{sat}(T_{\infty})}{\lambda_{air} RT_{\infty}}$

$\square$

**C** l'é **o** n **m** on **m** cé **en** so **t** u **a** ffl **ir** e **e** e **d** n **u** é **c** c **o** ri **r** v **r** a **e** n **c** t **t** l **e** e **u** m **r.** oLdèaleclé(7e)stsuler c $c$ hang: esmanenstludie, voanrigaabrledepruensesioénqu $\rightarrow$ aticoonncternantrsacteinodna,nqtuee.
sat
Deux vérifications à faire figurer : $K$ est bien homogène à une température (c'est la constante $C_{1}$
du programme de Q14, soit $K \simeq 38$ K), et la formule redonne $\Delta T = 0$ pour $\mathcal{R}_{H} = 1$ (atmosphère
saturée : pas d'évaporation, donc pas de refroidissement) — contrôle de cohérence gratuit.

**Question 17**

**Rédaction.** Avec $\Delta h_{vap} = 2,4 \times 10^{6}$ J $\cdot$ k $g^{-1}$, $D = 2,4 \times 10^{-5} m^{2}\cdot s^{-1}$, $M_{eau} = 18 \times 10^{-3}$ kg $\cdot$ mo $l^{-1}$,
$p_{sat}(T_{\infty}) = 2,3 \times 10^{3}$ Pa, $\lambda_{air} = 2,6 \times 10^{-2}$ W $\cdot m^{-1}\cdot K^{-1}$, $R = 8,314$ et $T_{\infty} = 293,15$ K :

$c_{sat}(T_{\infty}) = \frac{18 \times 10^{-3} \times 2,3 \times 10^{3}}{8,314 \times 293,15} = 1,70 \times 10^{-2}$ kg $\cdot m^{-3},$

$K = \frac{2,4 \times 10^{6} \times 2,4 \times 10^{-5} \times 1,70 \times 10^{-2}}{2,6 \times 10^{-2}} = 37,6$ K$.$

Puis, avec $\alpha = 3,6 \times 10^{-2} K^{-1}$ et $\mathcal{R}_{H} = 0$ :

$K\alpha = 1,35, \Delta T = \frac{37,6}{1 + 1,35} =\Rightarrow T_{\infty} - T_{g} \simeq 16$ K

**Commentaire.** La résolution numérique exacte de Q14 donnait $293 - 277,7 = 15,3$ K : le modèle
affine surestime l'écart de $5\%$ environ. C'est cohérent avec la convexité de $p_{sat}(T)$ : le modèle
(7) remplace la courbe $c_{sat}(T)$ par sa **corde** entre $T_{fus}$ et $T_{\infty}$, et la corde d'une fonction convexe est
au-dessus de la fonction ; on surestime donc $c_{sat}(T_{g})$, donc le flux évaporatif, donc le refroidissement.
Physiquement, l'effet est considérable : $16$ K de refroidissement pour une goutte d'eau dans de
l'air sec à $20^{\circ}$ C — la goutte est à $4^{\circ}$ C. Noter aussi que $K\alpha = 1,35$ n'est pas petit : la rétroaction
(la goutte se refroidit, donc s'évapore moins, donc se refroidit moins) divise l'écart par $2,35$. Enfin
$\Delta T/T_{\infty} = 5,5 \times 10^{-2} \ll 1$, hypothèse qui servira en Q19. $\square$

**Commentaire du correcteur.** L'énoncé demande de commenter : une valeur nue ne suffit pas.
Trois commentaires sont attendus et vérifiables — comparaison à la valeur numérique de Q14, sens
de l'écart (et sa cause : la convexité de $p_{sat}$), amplitude physique de l'effet. Attention à ne pas
conclure « $\Delta T$ est faible » : $16$ K, c'est énorme, c'est précisément le principe du psychromètre de la
partie IV.

**Question 18 (question à prise d'initiative)**

**Stratégie.** Rien à recalculer de zéro : le seul changement par rapport à Q8 est la force motrice de
l'évaporation, $c_{sat}(T_{\infty}) - c_{\infty}$ devenant $c_{sat}(T_{g}) - c_{\infty}$. Encore faut-il vérifier que la **forme** de la loi
survit, ce qui tient au fait que $\Delta T$ ne dépend pas de $r_{g}$.
**Rédaction.** Reprenons Q7 avec le flux corrigé (4) :

$\mu_{eau} 4\pi r_{g}^{2} \frac{dr_{g}}{dt} = -4\pi r_{g}D\bigl[c_{sat}(T_{g}) - c_{\infty}\bigr] =\Rightarrow r_{g} \frac{dr_{g}}{dt} = -\mu D_{eau}\bigl[c_{sat}(T_{g}) - c_{\infty}\bigr].$

D'après Q13, l'écart $\Delta T = T_{\infty} - T_{g}$ est **indépendant de** $r_{g}$ : le second membre est donc encore
une constante, et toute l'analyse de Q8 reste valable. Le nouveau temps d'évaporation s'obtient en

divisant $t_{0}$ par le rapport des forces motrices :

$\prime$
$\frac{t_{0}}{t_{0}} = \frac{c_{sat}(T_{\infty}) - c_{\infty}}{c_{sat}(T_{g}) - c_{\infty}} = \frac{1 - \mathcal{R}_{H}}{1 - \alpha\Delta T - \mathcal{R}_{H}}.$

Pour une atmosphère sèche ( $\mathcal{R}_{H} = 0$), avec $\alpha\Delta T = 3,6 \times 10^{-2} \times 16,0 = 0,574$ :

$\prime \prime 3$
$\frac{t_{0}}{t_{0}} = \frac{1}{1 - 0,574} = 2,3 =\Rightarrow t_{0} \simeq 2,9 \times 10$ s $\simeq 48$ min

La goutte vit donc **plus de deux fois plus longtemps** que ne le prévoyait la partie I. Physiquement
: en se refroidissant de $16$ K, la goutte fait chuter sa propre pression de vapeur saturante d'un facteur
$\simeq 2,3$, ce qui divise d'autant le flux évaporatif. Le modèle isotherme de la partie I n'est donc pas
une bonne approximation : négliger le couplage thermique fait une erreur d'un facteur 2 sur la durée
de vie.

**Remarque.** Contrôle indépendant : en utilisant non plus le modèle affine mais la valeur exacte
$eTx_{g}p\bigl[=C2(717/,7T$ K$-$ de $1/$ Q $T$ 14$)\bigr]$ e $\times$ t l $T$ a r$/$ el $T$ ati $=$ on $0$ d$,3$ e $9$ C $5$,ladu'soiùus $t-_{\prime}$ Cl $=$ ap $t$ ey$/$ r $0$ o$,$ n $39$ ( $5$ 6) $=$, l $3$ e$,1$ ra $\times$ pp $1$ o $0r_{3}$ t sd.esLecsondceeunxtreasttioimnsatviaounts
$2 \infty g \infty g 0 0$
diffèrent de $7\%$ : la conclusion (un facteur compris entre $2,3$ et $2,5$ sur la durée de vie) est robuste.

$\square$

**Commentaire du correcteur.** Question à initiative : ce qui est jugé est la démarche. Le point non
trivial, et qu'il faut écrire explicitement, est que la loi en $d^{2}$ subsiste — parce que $\Delta T$ ne dépend pas
de $r_{g}$. Sans cette vérification, on n'a pas le droit de parler d'un « temps d'évaporation ». L'erreur
de raisonnement à éviter est de corriger $t_{0}$ par le rapport des températures ( $T_{g}/T_{\infty} = 0,95$, effet de
$5\%$) au lieu du rapport des pressions de vapeur saturante (effet d'un facteur 2) : c'est l'exponentielle
de Clausius-Clapeyron qui domine tout.

III — Effets radiatifs

**Question 19**

**Stratégie.** Linéariser $T_{\infty}^{4} - T_{g}^{4}$ au premier ordre en $\Delta T/T_{\infty} \ll 1$, puis identifier une résistance
thermique par analogie avec Q12.
**Rédaction.** Posons $\epsilon_{T} = \Delta T/T_{\infty} = (T_{\infty} - T_{g})/T_{\infty}$ ; Q17 donne $\epsilon_{T} \simeq 5,5 \times 10^{-2} \ll 1$. Alors

$T_{\infty}^{4} - T_{g}^{4} = T_{\infty}^{4} \bigl[1 - (1 - \epsilon_{T})^{4}\bigr] = T_{\infty}^{4} \bigl[4\epsilon_{T} + O(\epsilon_{T}^{2})\bigr] \simeq 4T_{\infty}^{3} (T_{\infty} - T_{g}).$

Avec $S_{goutte} = 4\pi r_{g}^{2}$, la loi de Stefan donne

$\phi_{th,rad} = \sigma\epsilon4T_{\infty}^{3}(T_{\infty} - T_{g}) \times 4\pi r_{g}^{2} = 16\pi\sigma\epsilon T_{\infty}^{3}r_{g}^{2} (T_{\infty} - T_{g}) \equiv \frac{T_{\infty} - T_{g}}{R_{rad}},$

soit
$R_{rad} = \frac{1}{16\pi \sigma \epsilon T^{3} r^{2}}$

$\infty g$
(en K $\cdot W^{-1}$, comme $R_{th,d}$). $\square$

**Commentaire du correcteur.** Le facteur $4$ du développement limité est le seul enjeu calculatoire
; le facteur $4\pi r_{g}^{2}$ de la surface en est un second, souvent perdu. Attention à la notation : $\epsilon = 0,96$
est l'émissivité, à ne pas confondre avec le petit paramètre du développement. Noter la différence de
structure avec $R_{th,d} \propto 1/r_{g}$ : $R_{rad} \propto 1/r_{g}^{2}$, parce que le rayonnement est un phénomène de surface
alors que la conduction dans l'air fait intervenir le gradient en $1/r_{g}$ — c'est cette différence qui fait
toute la question suivante.

**Question 20**

**Stratégie.** Les deux flux étant proportionnels au même écart $T_{\infty} - T_{g}$, ils se comportent comme
deux résistances en parallèle : le flux dominant est celui de plus petite résistance.
**Rédaction.** La goutte reçoit $\phi_{th,d} + \phi_{th,rad}$, donc

$\frac{\phi_{th,d}}{\phi_{th,rad}} = \frac{R_{rad}}{R_{th,d}} = \frac{4\pi\lambda_{air}r_{g}}{16\pi\sigma\epsilon T^{3} r^{2}} = \frac{\lambda_{air}}{4\sigma\epsilon T^{3} r_{g}}.$

$\infty g \infty$

La condition $\phi_{th,d} \gg \phi_{th,rad}$ s'écrit donc

$r_{g} \ll r_{c} \equiv \frac{\lambda_{air}}{4\sigma \epsilon T^{3}}$

$\infty$

Application numérique. $T_{\infty}^{3} = (293,15)^{3} = 2,52 \times 10^{7} K^{3}$, donc $4\sigma\epsilon T_{\infty}^{3} = 4 \times 5,67 \times 10^{-8} \times 0,96 \times$
$2,52 \times 10^{7} = 5,5$ W $\cdot m^{-2}\cdot K^{-1}$, et

$r_{c} = \frac{2,6 \times 10^{-2}}{5,5} \simeq 4,7 \times 10^{-3}$ m $\simeq 4,7$ mm$.$

Discussion honnête. Avec $r_{g0} = 1$ mm, on a $r_{g0}/r_{c} = 0,21$ : le flux radiatif représente environ $20\%$
du flux conductif à l'instant initial. Ce n'est pas négligeable au sens strict, mais l'écart se creuse
rapidement puisque $r_{g}$ décroît : dès que la goutte est descendue sous $0,5$ mm, la correction tombe
sous $10\%$. Le modèle purement diffusif des parties I et II est donc une approximation raisonnable,
quoique pas excellente, pour une goutte millimétrique ; il devient excellent pour les gouttelettes de
brouillard ( $r_{g} \sim 10 \mu$ m, correction $2 \times 10^{-3}$). $\square$

$R_{th,d}$
$\Delta h_{vap} \phi_{m}$
$T_{\infty} Tg$
**(puissance consommée)**
$R_{rad}$

$R_{th,d} = \frac{1}{4\pi\lambda_{air}r_{g}} \propto \frac{1}{r_{g}} R_{rad} = \frac{1}{16\pi\sigma\epsilon T_{\infty}^{3}r_{g}^{2}} \propto \frac{1}{r_{g}^{2}}$

Figure 4: Analogie électrique du bilan thermique de la goutte : conduction et rayonnement sont
deux résistances en parallèle entre $T_{\infty}$ et $T_{g}$. Comme elles ne dépendent pas de la même puissance
de $r_{g}$, c'est la taille de la goutte qui décide laquelle domine (Q20).

**Commentaire du correcteur.** L'erreur de sens est fréquente : les deux flux alimentant la goutte en
parallèle, c'est la plus petite résistance qui porte le plus grand flux, donc $\phi_{th,d} \gg \phi_{th,rad} \Leftrightarrow R_{th,d} \ll$
$R_{rad}$, c'est-à-dire $r_{g} \ll r_{c}$ (les petites gouttes sont dominées par la conduction). Un candidat qui
obtient $r_{g} \gg r_{c}$ a inversé le rapport. Enfin, il faut oser dire que $1$ mm n'est pas $\ll 4,7$ mm : annoncer
« la condition est bien vérifiée » sans regarder les chiffres serait faux.

**IV — Application : mesure du taux d'humidité**

**Question 21**

**Rédaction.** Par définition $\Delta p = p_{\infty}(T_{\infty}) - p_{sat}(T_{g})$, donc l'équation psychrométrique (9) donne
$p_{\infty}(T_{\infty}) = p_{sat}(T_{g}) - \mathcal{A}p_{atm} \Delta T$. En divisant par $p_{sat}(T_{\infty})$ :

$\mathcal{R}_{H} = \frac{p_{sat}(T_{g})}{p_{sat}(T_{\infty})} - \frac{\mathcal{A}p_{atm} \Delta T}{p_{sat}(T_{\infty})} = \frac{p_{sat}(T_{g}) - \mathcal{A}p_{atm} (T_{\infty} - T_{g})}{p_{sat}(T_{\infty})}$

avec, dans le psychromètre, $T_{g} = T_{hum}$ (thermomètre humide) et $T_{\infty} = T_{sec}$ (thermomètre sec), les
deux seules grandeurs mesurées. $\square$

**Commentaire du correcteur.** La question est courte mais le signe est piégeux : $\Delta p < 0$ (la
vapeur au loin est moins dense qu'à la surface, sinon rien ne s'évapore) et $\Delta T > 0$, donc $\mathcal{A} > 0$.
Vérification : si l'air est saturé, $T_{hum} = T_{sec}$, $\Delta T = 0$ et la formule donne $\mathcal{R}_{H} = 1$. C'est bien le
principe de l'instrument : plus l'air est sec, plus l'écart entre les deux thermomètres est grand.

**Question 22 (question à prise d'initiative)**

**Stratégie.** Le coefficient psychrométrique doit sortir du même bilan d'énergie qu'en Q13/Q16, mais
écrit avec ventilation. Toute l'astuce est que les deux coefficients de ventilation étant ég x, ils se
$\frac{au}{T}$
simplifient ; il reste à linéariser le terme $p/T$ en introduisant la température moyenne , ce que
l'énoncé souffle.
**Rédaction.** Bilan d'énergie ventilé. En régime permanent, la goutte de la mèche humide reçoit par
convection $\phi_{th,conv} = f_{h} \phi_{th,d}$ et perd par évaporation ventilée $\phi_{vent} = f_{ev} \phi_{m}$, d'où

$f_{h} \phi_{th,d} = \Delta h_{vap} f_{ev} \phi_{m}.$

Comme $f_{ev} = f_{h}$ (hypothèse de l'énoncé), les coefficients de ventilation se simplifient et l'on retrouve
le même bilan qu'en Q13 :

$4\pi\lambda_{air}r_{g}(T_{\infty} - T_{g}) = \Delta h_{vap} 4\pi r_{g} \frac{M_{eau}D}{R} \bigl[\frac{p_{sat}(T_{g})}{T_{g}} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}}\bigr].$

Linéarisation. Les deux températures ne diffèrent que de uelques kelvins devant $\sim 290$ K ( $\Delta T/T \simeq$
$-_{2} \frac{q}{T}$
$5 \times 10$ , Q1 ; on introduit la température moyenne $= (T_{\infty} + T_{g})/2$ et l'on écrit, au premier
$\frac{7)}{T}$
ordre en $\Delta T/$ ,
$\frac{p_{sat}(T_{g})}{T_{g}} - \frac{p_{\infty}(T_{\infty})}{T_{\infty}} \simeq \frac{-}{T} = -_{\frac{\Delta p}{T}}.$
$p_{sat}(T_{g}) p_{\infty}(T_{\infty})$

En reportant et en simplifiant par $4\pi r_{g}$ :

$\lambda_{air} \Delta T = -\frac{\Delta h_{vap} a_{u}D}{R}_{\frac{M_{e}}{T}} \Delta p =\Rightarrow \Delta p = -\frac{\lambda_{air}RT}{\Delta h_{vap}M_{eau}D} \Delta T.$

L'identification avec (9), $\Delta p = -\mathcal{A}p_{atm} \Delta T$, donne

$\mathcal{A} = \frac{\lambda_{air} RT}{\Delta h_{vap} M_{eau} Dp_{atm}}, T = \frac{T_{\infty} + T_{g}}{2}$

Application numérique (avec $T \simeq 285$ K d'après Q17) :

$\mathcal{A} = \frac{2,6 \times 10^{-2} \times 8,314 \times 285}{2,4 \times 10^{6} \times 18 \times 10^{-3} \times 2,4 \times 10^{-5} \times 1,013 \times 10^{5}} = \frac{61,6}{1,05 \times 10^{5}} \simeq 5,9 \times 10^{-4} K^{-1},$

valeur qui a bien la dimension attendue ( $K^{-1}$) et l'ordre de grandeur des coefficients psychrométriques
tabulés pour l'eau ( $\sim 6,5 \times 10^{-4} K^{-1}$).

Discussion. Trois enseignements : (i) $\mathcal{A}$ est indépendant de la vitesse $U$ de ventilation, puisque
$f_{ev}$ et $f_{h}$ se sont simplifiés — c'est ce qui rend l'instrument utilisabl ; (ii) $\mathcal{A}$ ne dépend que de
$\frac{e}{T}$
propriétés du couple air/eau, et très faiblement de la température par ; (iii) l'hypothèse $f_{ev} = f_{h}$
est donc la clé de tout l'appareil : elle traduit l'analogie entre transport de masse et transport de
chaleur (nombres de Sherwood et de Nusselt égaux), analogie légitime parce que $D$ et la diffusivité
thermique de l'air sont du même ordre. $\square$

**Commentaire du correcteur.** Question à initiative, et la plus exigeante de la partie A : rien n'est
donné, il faut reconnaître qu'on doit refaire Q13 avec ventilation. Le piège d'écriture est d'oublier

que la ventilation multiplie les deux flux, et de conclure que $\mathcal{A}$ dépend de — ce qui contredirait
$\frac{U}{T}$
l'existence même d'un coefficient psychrométrique tabulé. L'introduction de , imposée par l'énoncé,
doit être justifiée (petitesse de $\Delta T/T$) et non posée sans commentaire.

L'évaporation refroidit la mèche : $\Delta T = T_{sec} - T_{hum}$ mesure la sécheresse de l'air
$U\vec$

coton humide

thermomètre sec thermomètre humide
$T_{sec} = T_{\infty} T_{hum} = T_{g} < T_{\infty}$

Figure 5: Principe du psychromètre (Q21–Q22). L'écart entre les deux thermomètres, converti par
le coefficient $\mathcal{A}$, donne l'humidité relative.
## Partie B — Spin coating

**I — Équation de Stokes**

**Question 23**

**Stratégie.** Question de cours : nommer chaque terme de l'équation fournie en annexe et, pour $f\vec_{vol}$,
énumérer les forces volumiques dans le référentiel non galiléen lié au plateau (programme PC §4.2).
**Rédaction.** L'équation de Navier-Stokes rappelée en annexe s'écrit

$\mu\frac{\partial\vec v}{\partial t} +\mu\{ (\vec{v} \cdot\}-$ g $\{-$ ra $\rightarrow$ d$)\vec{v}\} = f\vec_{vol} -\{ -$ g $\}-$ ra $\{\rightarrow$ d $p\}+\eta\{\}\Delta\{\vec{v}\}.$

$\{_{(}\}_{1}\{_{)}\}$ (2) (3) (4)

(1) Inertie locale : densité volumique de quantité de mouvement stockée par l'instationnarité du
champ de vitesse en un point fixe.
(2) Inertie convective : accélération subie par une particule de fluide qui se déplace dans un champ
de vitesse non uniforme. (1)+(2) forment l'accélération particulaire $\mu d\vec{v}/dt$.
(3) Force volumique de pression, dirigée des hautes vers les basses pressions.
(4) Force volumique de viscosité : diffusion de quantité de mouvement, d'intensité fixée par la viscosité
dynamique $\eta$ ; c'est le terme dissipatif.
Forces volumiques dans le référentiel tournant. Le référentiel $\mathcal{R}^{\prime}$ lié au plateau tourne à $\vec{\omega} = \omega\vec{e}_{z}$
constante par rapport au référentiel du laboratoire supposé galiléen ; il est donc non galiléen, et

$f\vec_{vol} = \mu\vec{g} + \mu\omega^{2}r\vec{e}_{r} -2\mu\vec{\omega} \wedge \vec{v}$
$p_{e}\{_{sa}\}_{n}\{_{t}\}_{eur} i_{nertie} d_{'entr}\{_{aîn}\}_{em}\{_{en}\}_{t (centrifuge) ine}\{_{rtie d}\}_{e}\{_{Cori}\}_{olis}$

(la force d'entraînement se réduit à la force centrifuge $\mu\omega^{2}r\vec{e}_{r}$ car le mouvement d'entraînement est
une rotation uniforme autour d'un axe fixe : $\dot{\omega}\vec = \vec0$).

**Commentaire du correcteur.** L'oubli le plus coûteux est celui de la force de Coriolis : c'est elle
que la question suivante demande d'évaluer, et l'énoncé ne la nommera pas deux fois. Second point
: $\omega\dot = 0$ en régime stationnaire — l'énoncé précise bien que l'étude porte sur l'étape (3) de la figure
4, pas sur l'accélération de l'étape (2), sinon un terme $-\mu\dot{\omega}\vec \wedge -O-M\rightarrow$ s'ajouterait.

**Question 24**

**Stratégie.** Former le rapport des deux normes, puis estimer la seule inconnue, la vitesse radiale,
par une donnée macroscopique de l'énoncé : la goutte s'étale de $R_{0} = 5$ mm vers $R_{max} = 10$ cm au
plus en $T = 30$ s.
**Rédaction.** Les deux forces volumiques d'inertie ont pour normes

$\Vert f\vec_{cf}\Vert = \mu\omega^{2}r, \Vert f\vec_{Cor}\Vert = 2\mu\Vert\vec{\omega} \wedge \vec{v}\Vert \leqslant 2\mu\omega v,$

d'où
$\vec$
$\frac{\Vert f_{cf}\Vert}{\Vert f\vec_{Cor}\Vert} \gtrsim \frac{\omega r}{2v}.$

**Estimation de** $v$**.** L'énoncé fournit les données macroscopiques : le rayon de la goutte passe de
$R_{0} = 5$ mm à au plus $R_{max} = 10$ cm pendant $T = 30$ s, d'où une vitesse radiale caractéristique

$v \sim \frac{R_{max} - R_{0}}{T} \simeq \frac{0,095}{30} \simeq 3 \times 10^{-3}$ m $\cdot s^{-1}.$

**Application numérique.** $\omega = 2000$ tr $\cdot$ mi $n^{-1} = 2000 \times \frac{2\pi}{60} = 2,09 \times 10^{2}$ rad $\cdot s^{-1}$. Pour $r$ de l'ordre

du centimètre :
$\vec 2$
$\frac{\Vert f_{cf}\Vert}{\Vert f\vec_{Cor}\Vert} \sim \frac{2,09 \times 10^{2} \times 10^{-2}}{2 \times 3 \times 10^{-3}} \simeq 3 \times 10 \gg 1,$

et le rapport atteint $\sim 3\times10^{3}$ au bord du substrat. **Le terme centrifuge est donc prépondérant**
et la force de Coriolis sera négligée dans toute la suite. $\square$

**Remarque.** Vérification a posteriori (une fois (13) et Q39 établis). Avec la vitesse débitante $v\bar =$
$Q/(2\pi rh) = \mu\omega^{2}rh^{2}/(3\eta)$, le rapport ci-dessus s'écrit exactement $\frac{\omega r}{2v\bar} = \frac{3\eta}{2\mu\omega h^{2}}$ : la condition ne

dépend que de l'épaisseur,

$\surd \surd$
$h \ll \frac{3\eta}{2\mu\omega} = \frac{3 \times 3,6 \times 10^{-2}}{2 \times 1,06 \times 10^{3} \times 2,09 \times 10^{2}} \simeq 0,5$ mm$.$

Elle est marginalement vérifiée à $t = 0$ ( $h_{0} = 0,5$ mm) mais très largement dès que le film s'est
aminci : à $t = 30$ s, $h = 4,4 \mu$ m (Q39) et le rapport vaut $1 \times 10^{4}$. La description est donc valable
après un très bref transitoire, de durée $\tau \simeq 2$ ms (Q39).

**Commentaire du correcteur.** La difficulté est d'oser choisir une vitesse caractéristique alors que
l'énoncé n'en donne aucune : il faut la construire à partir des données du texte (ici $R_{max}$ et $T$) et le
**dire**. Une réponse qui compare $\mu\omega^{2}r$ à $2\mu\omega v$ sans jamais chiffrer $v$ ne répond pas à la question, qui
exige une application numérique.

**Question 25**

**Stratégie.** Deux affirmations à établir séparément : l'indépendance en $\theta$ (symétrie), puis la nullité
de $v_{\theta}$ (aucune source de quantité de mouvement orthoradiale).
**Rédaction. (a) Indépendance en** $\theta$**.** La goutte possède la symétrie de révolution autour de $(Oz)$
(énoncé), le substrat est un disque centré sur cet axe, et dans le référentiel tournant les forces
volumiques restantes sont $\mu\vec{g} = -\mu g\vec{e}_{z}$ et $\mu\omega^{2}r\vec{e}_{r}$ : toutes deux invariantes par rotation autour
de $(Oz)$. Le problème géométrie + conditions aux limites + forces est donc invariant par rotation
autour de $(Oz)$, et il en va de même de ses champs scalaires : $\Vert\vec{v}\Vert$, $p$ et $h$ ne dépendent pas de $\theta$, et
$\partial/\partial\theta = 0$ pour toute composante.

(b) $v_{\theta} = 0$. La force de Coriolis étant négligée (Q24), aucune des forces volumiques n'a de
composante selon $\vec{e}_{\theta}$, et $-\bigl(-$ g$-$ ra $\rightarrow$ d $p\bigr)_{\theta} = -\frac{1}{r} \frac{\partial p}{\partial\theta} = 0$ d'après (a). La projection de Navier-Stokes sur $\vec{e}_{\theta}$

se réduit donc à une équation d'évolution homogène pour $v_{\theta}$ :

$\mu\bigl[\frac{\partial v_{\theta}}{\partial t} + (\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d$)v_{\theta} + \frac{v_{r}v_{\theta}}{r}\bigr] = \eta (\Delta\vec{v})_{\theta}.$

Cette équation admet la solution $v_{\theta} \equiv 0$, qui satisfait les conditions aux limites (adhérence sur le
plateau : $v_{\theta}(z = 0) = 0$ dans le référentiel tournant, où le plateau est immobile ; surface libre :
b $\partial$ l $vo_{\theta}$ c$/\partial$ p $z$ a $\vert r_{z=}$ l $e_{h}$ p $=$ la $0$ te)aeut. lCa'ceostnddiotniocnlainsitoilaulteiodnu:ré $v$ gim $=$ e $0$.stationnaire étudié, où le liquide est entraîné e $\square$ n
$\theta$
**Commentaire du correcteur.** La faute classique est de confondre les deux affirmations : dire
« par symétrie, $v_{\theta} = 0$ » est incorrect, car un champ orthoradial uniforme en $\theta$ est parfaitement
compatible avec la symétrie de révolution (une rotation d'ensemble en est un). C'est l'absence de
force orthoradiale — donc l'élimination de Coriolis à la question précédente — qui annule $v_{\theta}$, et il
faut invoquer les conditions aux limites pour conclure.

**Question 26**

**Stratégie.** Écrire div $\vec{v} = 0$ avec le formulaire cylindrique, puis comparer les ordres de grandeur en
exploitant $h \ll R$ (hypothèse de film mince).

**Rédaction.** L'écoulement est incompressible : div $\vec{v} = 0$. Avec $v_{\theta} = 0$ et $\partial/\partial\theta = 0$ (Q25), le
formulaire donne
$\frac{1}{r} \frac{\partial(rv_{r})}{\partial r} + \frac{\partial v_{z}}{\partial z} = 0.$

Notons $R$ l'échelle radiale ( $R \sim r$, de l'ordre de $R_{0}$ à $R_{max}$) et $h$ l'échelle verticale. Les deux termes
ci-dessus, nécessairement du même ordre puisque leur somme est nulle, valent respectivement $\sim v_{r}/R$
et $\sim v_{z}/h$, d'où
$\frac{v_{z}}{h} \sim \frac{v_{r}}{R} =\Rightarrow \frac{v_{z}}{v_{r}} \sim \frac{h}{R} \ll 1,$

puisque la goutte est très aplatie ( $h_{0} \ll R_{0}$, et le rapport ne fait que décroître : $h_{0}/R_{0} = 0,1$ à $t = 0$,
$h/r \simeq 8 \times 10^{-5}$ à $t = 30$ s d'après Q39). Donc

$\vec{v}(\vec{r},t) \simeq v_{r}(r,z,t)\vec{e}_{r}$

$\square$

**Commentaire du correcteur.** Cette approximation — dite de lubrification — est le pivot de
toute la partie B : c'est elle qui autorise Q27 et Q30. Attention à ne pas conclure $v_{z} = 0$ : $v_{z}$ est
petit devant $v_{r}$, mais non nul, et c'est bien lui qui fait descendre la surface libre. Le bilan de masse
de la partie II le prend en compte, sous la forme intégrée $\partial h/\partial t$.

**Question 27**

**Rédaction.** Le formulaire donne

$(\Delta\vec{v}) \cdot \vec{e}_{r} = \frac{1}{r} \frac{\partial}{\partial r}\Bigl(r\frac{\partial v_{r}}{\partial r}\Bigr)-\frac{v_{r}}{r^{2}} + \frac{1}{r^{2}} \frac{\partial v_{r}}{\partial\theta^{2}}^{2} -\frac{2}{r^{2}} \frac{\partial v_{\theta}}{\partial\theta} + \frac{\partial v_{r}}{\partial z^{2}}^{2} .$

$\{ (\}_{a}\{_{)} \}\{_{(}\}_{b}\{_{)}\} \{ (\}_{c}\{_{)} \}\{ (\}_{d}\{_{)} \} \{_{(}\}_{e}\{_{)}\}$

D'après Q25, $\partial/\partial\theta = 0$ et $v_{\theta} = 0$ : les termes $(c)$ et $(d)$ sont rigoureusement nuls. Restent

$(a) \sim \frac{v_{r}}{R^{2}}, (b) \sim \frac{v_{r}}{R^{2}}, (e) \sim \frac{v_{r}}{h^{2}},$

puisque $v_{r}$ varie sur l'échelle $R$ selon $r$ et sur l'échelle $h$ selon $z$ (il passe de $0$ en $z = 0$ à sa valeur
maximale en $z = h$). Le rapport vaut

$\frac{(e)}{(a)} \sim \bigl(\frac{R}{h}\bigr)^{2} \gg 1,$

soit $10^{2}$ à l'instant initial ( $R_{0}/h_{0} = 10$) et $1,5 \times 10^{8}$ à $t = 30$ s ( $r/h = 1,2 \times 10^{4}$, Q39). Donc

$2$
$(\Delta\vec{v}) \cdot \vec{e}_{r} \simeq \frac{\partial v_{r}}{\partial z^{2}}$

le cisaillement vertical domine très largement. $\square$

**Commentaire du correcteur.** L'énoncé dit « comparer chacun des termes » : il faut les passer
tous les cinq en revue, en signalant que deux sont nuls (et pourquoi) et non seulement négligeables.
C'est aussi ici qu'on comprend la structure d'un film mince : les gradients verticaux sont $(R/h)$ fois
plus raides que les gradients horizontaux, donc les gradients verticaux au carré sont $(R/h)^{2}$ fois plus
grands.

**Question 28**

**Stratégie.** Définition, choix explicite des échelles, application numérique, conclusion sur les termes
à supprimer.
**Rédaction.** Définition. Le nombre de Reynolds compare l'ordre de grandeur du terme d'inertie
convective à celui du terme visqueux dans l'équation de Navier-Stokes :

Re $= \frac{\mu V L}{\eta}$ où $V$ et $L$ sont les échelles de vitesse et de longueur de l'écoulement.

Choix des échelles. La longueur pertinente pour le terme visqueux est celle sur laquelle la vitesse
varie, c'est-à-dire l'épaisseur du film $L \sim h \leqslant h_{0} = 0,5$ mm (Q27) ; la vitesse est celle estimée en
Q24, $V \sim 3 \times 10^{-3}$ m $\cdot s^{-1}$.

Re $= \frac{1,06 \times 10^{3} \times 3 \times 10^{-3} \times 5 \times 10^{-4}}{3,6 \times 10^{-2}} \simeq 5 \times 10^{-2} \ll 1.$

(Le rapport exact inertie/viscosité est encore plus petit : l'inertie convective vaut $\mu v^{2}/R$ et le terme
visqueux $\eta v/h^{2}$, de rapport Re $\times h/R \simeq 5 \times 10^{-3}$ ; et Re chute encore quand le film s'amincit.)

Conséquence. L'écoulement est dominé par la viscosité : on néglige le terme d'inertie convective
$\mu$ **d** $($ **e** $\vec{v}$ **S** $\cdot-$ g **t**$-$ r **o** a $\rightarrow$ **k** d **e**$)$ **s** $\vec{v}$ :devant $\eta\Delta\vec{v}$. Joint à Q29 (qui élimine $\mu\partial\vec{v}/\partial t$), cela ramène Navier-Stokes à l' **équation**

$\vec0 = f\vec_{vol} - -$ g$-$ ra $\rightarrow$ d $p + \eta \Delta\vec{v}$

$\square$

**Commentaire du correcteur.** Deux exigences : dire quelles échelles on choisit (le résultat change
d'un facteur $R/h = 10$ à $10^{4}$ selon qu'on prend $h$ ou $R$ !) et ne pas conclure « l'écoulement est
laminaire », ce qui n'est pas la question : Re $\ll 1$ autorise à supprimer un terme, c'est cela qu'il faut
énoncer. Le titre de la sous-partie (« Équation de Stokes ») donne d'ailleurs la réponse attendue.

**Question 29**

**Stratégie.** Comparer le temps de diffusion visqueuse à travers le film — temps d'établissement du
profil de vitesse — au temps d'évolution de la géométrie.

**Rédaction.** Le terme visqueux dominant $\eta \partial^{2}v_{r}/\partial z^{2}$ diffuse la quantité de mouvement à travers
l'épaisseur du film avec la diffusivité $\nu = \eta/\mu$ ; le profil de vitesse s'établit donc en

$\tau_{visq} \sim \frac{h^{2}}{\nu} = \frac{\mu h^{2}}{\eta} = \frac{1,06 \times 10^{3} \times (5 \times 10^{-4})^{2}}{3,6 \times 10^{-2}} \simeq 7 \times 10^{-3}$ s $($ avec $h = h_{0}).$

La géométrie, elle, évolue sur la durée du procédé $T = 30$ s. Comme $\tau_{visq} \ll T$, le champ de
vitesse s'adapte instantanément à l'épaisseur courante : l'écoulement est **quasi-stationnaire**, et
l'on néglige $\mu\partial\vec{v}/\partial t$. $\square$

**Remarque.** Précisément, en comparant $\tau_{visq} = \mu h^{2}/\eta$ au temps propre d'évolution de l'épaisseur
$\tau_{h} = h/\vert dh/d_{\frac{t\vert = 3\eta/}{3\eta/(2\mu\omega)}}(2\mu\omega^{2}h^{2})$ (Q37), on obtient $\tau_{visq}/\tau_{h} = \frac{2}{3}\bigl(\mu\omega h^{2}/\eta\bigr)^{2}$, c'est-à-dire le même
critère $h \ll \surd \simeq 0,5$ mm qu'en Q24. Les deux approximations (Coriolis négligeable, quasistationnarité) sont donc valides ensemble, marginalement à $t = 0$ et très largement dès $t \gtrsim \tau \simeq 2$ ms.
Cela n'a aucune conséquence sur le résultat final : on verra en Q39 que $h(t)$ oublie complètement
$h_{0}$ dès que $t \gg \tau$.

**Commentaire du correcteur.** Comparer $\tau_{visq}$ à la période de rotation $2\pi/\omega = 3 \times 10^{-2}$ s serait
un contresens : dans le référentiel tournant, la rotation est stationnaire, elle n'impose aucune échelle
de temps d'évolution. Le temps pertinent est celui sur lequel varie l'épaisseur.

**Question 30**

**Stratégie.** Rassembler toutes les simplifications acquises (Q24 à Q29) et projeter l'équation de
Stokes sur $\vec{e}_{r}$.
**Rédaction.** Bilan des simplifications :
• $\mu\partial\vec{v}/\partial t$ négligé (Q29, quasi-stationnarité) ;
• $-\mu-(\rightarrow\vec{v} \cdot -$ g$-$ ra $\rightarrow$ d $\vec)\vec{v}$ négligé (Q28, Re $\ll 1$) ;

• grad $p = 0$ (pression uniforme, admis par l'énoncé) ;
• $\mu\vec{g}$ négligé (admis par l'énoncé), Coriolis négligé (Q24) ;
• $(\Delta\vec{v}) \cdot \vec{e}_{r} \simeq \partial^{2}v_{r}/\partial z^{2}$ (Q27).

Il ne reste, sur $\vec{e}_{r}$, que la force centrifuge et la viscosité :

$2 2 2$
$0 = \mu\omega r + \eta \frac{\partial v_{r}}{\partial z^{2}} =\Rightarrow \frac{\partial v_{r}}{\partial z^{2}} = -\frac{\mu\omega^{2}r}{\eta}$

soit exactement l'équation (12). Le signe est cohérent : la force centrifuge, dirigée vers l'extérieur,
engendre un profil de vitesse radial concave, maximal à la surface libre. $\square$

**Commentaire du correcteur.** L'équation (12) exprime un équilibre local entre entraînement
centrifuge et frottement visqueux : c'est le cœur mécanique du spin coating. Le récapitulatif explicite
des hypothèses employées est ce qui distingue une réponse complète d'une simple recopie du résultat
donné.

**Question 31**

**Rédaction.** En $z = 0$ : condition d'adhérence. Le fluide visqueux adhère à la paroi solide ; dans le
référentiel du plateau, celui-ci est immobile, donc

$v_{r}(r,z = 0,t) = 0$

(et de même $v_{\theta} = v_{z} = 0$).

En $z = h(r,t)$ : surface libre. À l'interface liquide/air, la contrainte tangentielle est continue. La
contrainte visqueuse tangentielle exercée par l'air sur le liquide est $\eta_{air} (\partial v_{r}/\partial z)_{air}$, celle exercée par
le liquide est $\eta (\partial v_{r}/\partial z)_{z=h}$. Comme $\eta_{air} \simeq 1,8\times10^{-5}$ Pa $\cdot$ s est négligeable devant $\eta = 3,6\times10^{-2}$ Pa $\cdot$ s
(rapport $5 \times 10^{-4}$), l'air n'exerce aucune contrainte tangentielle appréciable et

$\eta \bigl(\frac{\partial v_{r}}{\partial z}\bigr)_{z=h} = 0 =\Rightarrow \bigl(\frac{\partial v_{r}}{\partial z}\bigr)_{z=h} = 0$

On utilise ici l'hypothèse de l'énoncé selon laquelle l'interface reste de pente très faible, ce qui permet
de confondre la normale à l'interface avec $\vec{e}_{z}$ et la tangente avec $\vec{e}_{r}$. $\square$

**Commentaire du correcteur.** La condition en $z = h$ n'est pas « la vitesse est maximale » (c'est
une conséquence, pas une cause) : c'est la nullité de la contrainte de cisaillement sur une surface
libre. Justifier par le rapport des viscosités, chiffré, est ce qui est attendu. La mention de la faible
pente n'est pas facultative : sans elle, la condition porterait sur la contrainte projetée sur la vraie
tangente à l'interface.

**Question 32**

**Rédaction.** On intègre (12) à $r$ et $t$ fixés. Une première intégration donne
$\frac{\partial v_{r}}{\partial z} = -\frac{\mu\omega^{2}r}{\eta} z + C_{1}(r,t),$

et la condition en $z = h$ (Q31) impose $C_{1} = \frac{\mu\omega^{2}r}{\eta}h$. Une seconde intégration donne

$v_{r} = \frac{\mu\omega^{2}r}{\eta} \bigl(hz - \frac{z^{2}}{2}\bigr) + C_{2}(r,t),$

et l'adhérence en $z = 0$ impose $C = 0$. Finalement
$\frac{2}{\bigl( \bigr)}$
$v_{r}(r,z,t) = \frac{\mu\omega^{2} r}{2\eta} z 2h(r,t) - z$

C'est un profil semi-parabolique : nul à la paroi, croissant, de dérivée nulle à la surface libre, où il
atteint son maximum $v_{r}^{max} = \mu\omega^{2}rh^{2}/(2\eta)$. $\square$

$z$
surface libre $v_{r}^{max} = \frac{\mu\omega^{2}rh^{2}}{2\eta}$

$(\partial v_{r}/\partial z)_{z=h} = 0$
$h$

$f\vec_{cf} = \mu\omega^{2}r\vec{e}_{r}$

substrat en rotation ( $\omega$) — adhérence : $v_{r}(z = 0) = 0$

Figure 6: Profil de vitesse dans le film (Q32) : demi-parabole, engendrée par l'équilibre entre la
force centrifuge (uniforme sur l'épaisseur) et le cisaillement visqueux. C'est l'analogue exact d'un
écoulement de Poiseuille à une seule paroi.

**Commentaire du correcteur.** L'ordre d'application des conditions aux limites importe : c'est
celle en $z = h$ qui fixe $C_{1}$ (elle porte sur la dérivée), celle en $z = 0$ qui fixe $C_{2}$. Les inverser conduit
à une impasse. Vérification : $v_{r} > 0$ pour $0 < z < 2h$, donc partout dans le film — le liquide part
bien vers l'extérieur.

**Question 33**

**Rédaction.** Le débit volumique traversant le cylindre de rayon $r$ et de hauteur $h(r,t)$ s'obtient en
intégrant $v_{r}$ sur cette surface latérale, d'élément $dS = r d\theta dz$ :

$Q(r,t) = \int_{0}^{2\pi}\int_{0}^{h} v_{r}(r,z,t) r dz d\theta = 2\pi r \int_{0}^{h} \frac{\mu\omega^{2}r}{\eta} \bigl(hz - \frac{z^{2}}{2}\bigr)dz$

(l'intégration sur $\theta$ donne simplement $2\pi$ car $v_{r}$ n'en dépend pas, Q25). Or

$\int_{0}^{h} \bigl(hz - \frac{z^{2}}{2}\bigr)dz = \frac{h^{3}}{2} - \frac{h^{3}}{6} = \frac{h^{3}}{3},$

d'où
$Q(r,t) = \frac{2\pi \mu\omega^{2} r^{2}}{3\eta} h(r,t)^{3}$

soit exactement (13). $\square$

**Commentaire du correcteur.** Contrôle d'homogénéité indispensable : $[\mu\omega^{2}r^{2}h^{3}/\eta] =$ kg $\cdot m^{-3} \cdot$
$s^{-2} \cdot m^{5} \cdot ($ Pa $\cdot$ s$)^{-1} = m^{3} \cdot s^{-1}$ — c'est bien un débit volumique. La dépendance en $h^{3}$ est le fait
marquant : diviser l'épaisseur par 10 divise le débit par 1000, ce qui explique l'amincissement de
plus en plus lent observé en Q37.

**II — Bilan de masse**

**Question 34**

**Rédaction.** Le système ouvert est la couronne comprise entre les rayons $r$ et $r + dr$, de hauteur
$h(r,t)$ : son volume, au premier ordre en $dr$, vaut $dV = 2\pi r h(r,t)dr$, donc sa masse vaut $dm =$
$\mu2\pi r h(r,t)dr$ (le liquide est incompressible, $\mu$ est uniforme et constante). Entre $t$ et $t + dt$, seule
$h$ varie :
$d^{2}m(r,t) = \mu2\pi r \frac{\partial h}{\partial t}(r,t)dr dt$

$\square$

**Commentaire du correcteur.** La notation $d^{2}m$ de l'énoncé indique une quantité doublement
infinitésimale, en $dr dt$ : une réponse en $dr$ seul ou en $dt$ seul est nécessairement fausse. La dérivée
est partielle car $r$ est fixé (le système est délimité par des surfaces géométriques immobiles).

**Question 35**

**Rédaction.** La surface intérieure du système est le cylindre de rayon $r$ : le liquide la traverse de
l'intérieur vers l'extérieur avec le débit volumique $Q(r,t)$, donc la masse entrante par cette face vaut

$\delta m_{e}(r,t) = \mu Q(r,t)dt.$

La surface extérieure est le cylindre de rayon $r + dr$ : le liquide la traverse en sortant, avec le débit
$Q(r + dr,t)$ ; la masse entrante par cette face est donc négative :

$\delta m_{e}(r + dr,t) = -\mu Q(r + dr,t)dt.$

La masse totale entrant dans le système ouvert entre $t$ et $t + dt$ vaut donc, au premier ordre en $dr$ :

$\delta^{2}m_{e} = \mu\bigl[Q(r,t) - Q(r + dr,t)\bigr]dt =\Rightarrow \delta^{2}m_{e} = -\mu \frac{\partial Q}{\partial r}(r,t)dr dt$

(Il n'y a pas d'échange par les faces $z = 0$, imperméable, ni $z = h$, surface libre suivie par le fluide :
le solvant ne s'évapore qu'à l'étape (4), postérieure à celle étudiée.) $\square$

**Commentaire du correcteur.** Le signe de la seconde face est le seul enjeu : le sens conventionnel
des deux flux est le même ( $+\vec{e}_{r}$), donc ce qui est « entrant » en $r$ est « sortant » en $r + dr$. Écrire
les deux termes avec le même signe conduit à une équation de conservation fausse, immédiatement
détectable en Q36.

**Question 36**

**Stratégie.** Égaler la variation de masse (Q34) à la masse entrante (Q35), puis injecter l'expression
(13) de $Q$ et dériver le produit $r^{2}h^{3}$.

**Rédaction.** Le liquide étant incompressible et sans source, la masse du système ouvert ne varie que
par les échanges à travers ses faces :

$d^{2}m(r,t) = \delta^{2}m_{e} =\Rightarrow \mu2\pi r \frac{\partial h}{\partial t} dr dt = -\mu \frac{\partial Q}{\partial r} dr dt,$

soit, après simplification par $\mu dr dt$ :

$2\pi r \frac{\partial h}{\partial t} = -\frac{\partial Q}{\partial r}.$

Avec (13), $Q = \frac{2\pi\mu\omega^{2}}{3\eta} r^{2}h^{3}$, où $\mu$, $\omega$ et $\eta$ sont des constantes :

$\frac{\partial Q}{\partial r} = \frac{2\pi\mu\omega^{2}}{3\eta} \frac{\partial}{\partial r}\bigl(r^{2}h^{3}\bigr) = \frac{2\pi\mu\omega^{2}}{3\eta} \bigl(2r h^{3} + 3r^{2}h^{2}\frac{\partial h}{\partial r}\bigr).$

En reportant et en divisant par $2\pi r$ (licite pour $r > 0$) :

$\frac{\partial h}{\partial t} = -\frac{\mu\omega^{2}}{3\eta} \bigl(2h^{3} + 3r h^{2}\frac{\partial h}{\partial r}\bigr),$

c'est-à-dire $\bigl[ \bigr]$
$\frac{\partial h}{\partial t} = -\frac{\mu\omega^{2}}{\eta} \frac{2}{3} h^{3} + r h^{2} \frac{\partial h}{\partial r}$

soit exactement l'équation-bilan (14). $\square$

**Commentaire du correcteur.** Le seul vrai risque est la dérivation du produit $r^{2}h^{3}$, où $h$ dépend
de $r$ : oublier le second terme donne une équation dont la solution serait indépendante de la forme
initiale de la goutte, ce que (14) contredit. Contrôle de signe : le premier terme du crochet, $\frac{2}{3}h^{3}$, est
toujours positif et amincit le film ; le second, $r h^{2} \partial h/\partial r$, change de signe avec la pente de l'interface,
et il est négatif là où l'épaisseur décroît vers l'extérieur (cas de la figure 5 de l'énoncé). L'équation
(14) n'impose donc pas un amincissement en tout point : le film peut s'épaissir localement là où
la pente est assez forte, ce qui correspond au bourrelet périphérique bien connu des expériences
d'enduction centrifuge.

**III — Loi d'évolution de** $h(t)$ **et** $r(t)$

**Question 37**

**Stratégie.** Le modèle cylindrique impose $\partial h/\partial r = 0$ : (14) devient une équation différentielle
ordinaire, non linéaire mais à variables séparables.

**Rédaction.** Dans le modèle de la figure 7, $h$ est uniforme sur la goutte : $\partial h/\partial r = 0$, et (14) se
réduit à
$\frac{dh}{dt} = -\frac{2\mu\omega^{2}}{3\eta} h^{3}.$

Comme $h > 0$ tant que la goutte existe, on peut diviser par $h^{3}$ :

$\frac{dh}{h^{3}} = -\frac{2\mu\omega^{2}}{3\eta} dt =\Rightarrow -\frac{1}{2} \bigl[\frac{1}{h^{2}}\bigr]_{h0}^{h(t)} = -\frac{2\mu\omega^{2}}{3\eta} t =\Rightarrow \frac{1}{h(t)^{2}} = \frac{1}{h^{2}}_{0} + \frac{4\mu\omega^{2}}{3\eta} t.$

En factorisant $1/h_{0}^{2}$ et en posant

$\tau = \frac{3\eta}{4\mu\omega^{2} h^{2}} ,$ il vient $h(t) = \frac{h_{0}}{\surd}$
$1 + \frac{t}{\tau}$
$0$

$\tau$ est bien homogène à un temps : $[\eta/(\mu\omega^{2}h^{2})] =$ Pa $\cdot$ s $\cdot m^{3} \cdot$ k $g^{-1} \cdot s^{2} \cdot m^{-2} =$ s. $\square$

**Commentaire du correcteur.** L'équation est non linéaire : toute solution exponentielle est
fausse. Deux comportements limites à signaler, rce qu'ils font la physique du procédé : $h \simeq$
$\frac{pa}{\tau/t} 2$
$h_{0}(1-t/2\tau)$ aux temps courts, et surtout $h \simeq h_{0}\surd = \surd3\eta/(4\mu\omega t)$ aux temps longs — expression
indépendante de $h_{0}$.

**Question 38**

**Stratégie.** Le liquide est incompressible et rien ne s'évapore pendant cette phase : le volume de la
goutte cylindrique est conservé.
**Rédaction.** Conservation du volume entre $t = 0$ et $t$ :
$2 2 \surd$
$\pi r(t) h(t) = \pi R_{0} h_{0} =\Rightarrow r(t) = R_{0} \frac{h_{0}}{h(t)}.$

Avec $h(t) = h_{0}(1 + t/\tau)^{-1/2}$ :
$r(t) = R_{0} \bigl(1 + \frac{t}{\tau}\bigr)^{1/4}$

La croissance du rayon est très lente (exposant $1/4$) : c'est l'épaisseur qui s'ajuste, pas l'extension
latérale. $\square$

**Commentaire du correcteur.** Il faut dire pourquoi le volume est conservé (incompressibilité, et
pas d'évaporation avant l'étape (4) de la figure 4). Vérification à faire en Q39 : le rayon obtenu
doit rester inférieur à $R_{max} = 10$ cm, faute de quoi le liquide quitterait le substrat et le modèle
s'effondrerait.

**Question 39**

**Rédaction.** Vitesse angulaire. $\omega = 2000$ tr $\cdot$ mi $n^{-1} = \frac{2000 \times 2\pi}{60} = 2,09 \times 10^{2}$ rad $\cdot s^{-1}$.

Temps caractéristique. Avec $\eta = 3,6 \times 10^{-2}$ Pa $\cdot$ s, $\mu = 1,06 \times 10^{3}$ kg $\cdot m^{-3}$ et $h_{0} = 5,0 \times 10^{-4}$ m :

$\tau = \frac{3 \times 3,6 \times 10^{-2}}{4 \times 1,06 \times 10^{3} \times (2,09 \times 10^{2})^{2} \times (5,0 \times 10^{-4})^{2}} = \frac{0,108}{46,5} =\Rightarrow \tau \simeq 2,3 \times 10^{-3}$ s

Épaisseur à $T = 30$ s. $T/\tau = 1,3 \times 10^{4} \gg 1$, donc

$\surd -_{4} \surd$
$h(T) = \frac{h_{0}}{1 + T/\tau} \simeq h_{0} \frac{\tau}{T} = 5,0 \times 10 \times \frac{2,3 \times 10^{-3}}{30} ,$
$\surd$

$h(T) \simeq 4,4 \times 10^{-6}$ m $= 4,4 \mu$ m

Contrôles. (i) L'épaisseur obtenue tombe dans la gamme annoncée par l'énoncé pour l'enduction
centrifuge (« d'une dizaine de nanomètres à plusieurs micromètres ») — l'étape (4) d'évaporation
du solvant l'amincira encore. (ii) Le rayon final vaut $r(T) = R_{0}(1 + T/\tau)^{1/4} = 5,0 \times 10^{-3} \times (1,3 \times$
$10^{4})^{1/4} = 5,3$ cm, inférieur à $R_{max} = 10$ cm : la goutte ne déborde pas du substrat, le modèle est
cohérent. (iii) $h/r = 8 \times 10^{-5} \ll 1$ : l'hypothèse de film mince est très largement satisfaite.

Interprétation. Puisque $T \gg \tau$,
$\surd$
$h(T) \simeq \frac{3\eta}{4\mu\omega^{2}T} :$

l'épaisseur finale ne dépend plus de $h_{0}$, donc ni de la quantité de solution déposée ni de la forme
initiale de la goutte. Elle n'est fixée que par $\eta$, $\mu$, $\omega$ et la durée $T$ — et varie comme $1/\omega$ : c'est
exactement ce qui fait la reproductibilité industrielle du procédé, et c'est pourquoi l'énoncé insiste
sur la « séquence pré-réglée » de la tournette. $\square$

$\tau = 2,3$ **ms** $T = 30$ **s**
$-_{1} R_{max} = 10$ **cm**
$10$
$10^{-2}$
$10^{-3}$
$10^{-4} h(t) = h0(1 + t/\tau)^{-1/2}$ **(m)**
$10^{-5} r(t) = R0(1 + t/\tau)^{1/4}$ **(m)**
$10^{-6} -_{4} -_{3} -_{2} -_{1} 0 1 2$
$10 10 10 10 10 10 10$
$t$ (s)

Figure 7: Amincissement du film et étalement de la goutte (Q37–Q39), en échelles logarithmiques.
Au-delà de $\tau$, $h \propto t^{-1/2}$ et $r \propto t^{1/4}$ : l'épaisseur finale oublie l'épaisseur initiale. À $T = 30$ s,
$h = 4,4 \mu$ m et $r = 5,3$ cm, sous le rayon du substrat.

**Commentaire du correcteur.** Trois pièges numériques : la conversion des tours par minute en
rad $\cdot s^{-1}$ (facteur $2\pi/60$ ; oublier $2\pi$ divise $\tau$ par $40$) ; le carré sur $h_{0}$ dans $\tau$ ; et l'oubli du contrôle
$r(T) < R_{max}$, seul moyen de valider a posteriori tout le modèle. L'énoncé fournit $R_{max}$ précisément
pour ce contrôle : une donnée non utilisée est un signal.
## Partie C — Mesure de l'épaisseur d'une bulle par interférométrie

Note de périmètre. Les interférences à ondes multiples ne figurent pas au programme de PC, qui
ne traite que la superposition de deux ondes (trous d'Young, interféromètre de Michelson : §1.2
à 1.4). L'énoncé les construit donc entièrement et fournit les résultats (15) et (16). Les outils
réellement employés ci-dessous — somme d'une série géométrique de raison complexe de module
$< 1$, notation complexe des amplitudes, différence de marche d'une lame à faces parallèles, franges
d'égale épaisseur, lois de Snell-Descartes — sont tous au programme.

I — Intensité transmise par la bulle

**Question 40**

**Stratégie.** « Faisceau parallèle » signifie : tous les rayons issus du dispositif sont parallèles entre
eux, donc issus d'un point objet à l'infini. Il faut donc placer une source ponctuelle au foyer objet
d'une lentille convergente — et le diaphragme est là pour rendre la source étendue ponctuelle.

**Rédaction.** Montage en deux étages :
1. Condenseur. Une première lentille convergente $L_{1}$ concentre la lumière de la lampe spectrale
étendue (vapeur de sodium) sur le diaphragme : on gagne en luminosité.
2. Sélection. Le diaphragme (trou de petit diamètre) isole une source quasi ponctuelle $S$ — c'est
indispensable, une source étendue donnant autant de faisceaux parallèles que de points sources,
donc un faisceau divergent globalement.
3. Collimation. $S$ est placé au foyer objet $F_{1}^{\prime}$ d'une seconde lentille convergente $L_{2}$ : tout rayon issu
de $S$ émerge de $L_{2}$ parallèlement à l'axe optique. Le faisceau émergent est parallèle (onde plane),
ce qu'exige l'énoncé pour que tous les points de la bulle situés sur l'arc de mesure reçoivent la
même incidence.
Réglage pratique : on ajuste la distance diaphragme– $L_{2}$ jusqu'à ce que l'image du trou par $L_{2}$,
observée sur un écran, ne bouge plus quand on éloigne l'écran (autocollimation, ou test du faisceau
de diamètre constant).

$L_{2}$ (collimatrice)
$L_{1}$ (condenseur)

lampe Na
(étendue) faisceau parallèle
diaphragme vers la bulle
(source $S$ quasi ponctuelle)
au foyer objet de $L_{2}$

Figure 8: Montage de collimation demandé en Q40 : condenseur, diaphragme au foyer objet de la
lentille collimatrice, faisceau parallèle en sortie.

**Commentaire du correcteur.** Le rôle du diaphragme doit être justifié, pas seulement mentionné
: il transforme une source étendue en source ponctuelle. Placer le diaphragme ailleurs qu'au foyer
objet de $L_{2}$ donne un faisceau convergent ou divergent — et l'angle d'incidence $\alpha = 84,2^{\circ}$, sur lequel
repose toute la mesure, ne serait plus défini.

**Question 41**

**Rédaction.** Angle de réfraction. La loi de Snell-Descartes à l'entrée (air d'indice $n_{air} = 1$ vers huile
d'indice $n = 1,4$) donne $n_{air} sin\alpha = nsin\beta$, soit
$sin\beta = \frac{sin\alpha}{n} = \frac{sin84,2^{\circ}}{1,4} = \frac{0,995}{1,4} = 0,711 =\Rightarrow \beta \simeq 45,3^{\circ} (cos\beta = 0,704).$

La lumière pénètre-t-elle toujours ? Oui, quel que soit $\alpha \in [0;90^{\circ}[$ : le passage se fait d'un milieu
moins réfringent vers un milieu plus réfringent, cas où la loi $sin\beta = sin\alpha/n$ admet toujours une
solution puisque $sin\alpha/n \leqslant 1/n < 1$. Il n'y a jamais de réflexion totale à l'entrée ; l'angle réfracté est
borné par $\beta_{max} = arcsin(1/n) = 45,6^{\circ}$. (Ce qui interdit la mesure en incidence rasante n'est donc
1p3as: ul'ninetreénflseitxéiotnratnostmalies,ems'aainsnluelefa.)it que le coefficient de réflexion $R \rightarrow 1$ quand $\alpha \rightarrow 90^{\circ}$ — figure

Angle d'émergence. À la face de sortie, la normale est la même (faces parallèles) et l'angle
d'incidence interne vaut $\beta$ ; la loi de Snell-Descartes donne $nsin\beta = sin\alpha^{\prime}$, soit $sin\alpha^{\prime} = sin\alpha$ :

$\alpha^{\prime} = \alpha = 84,2^{\circ}$

les rayons émergents sortent parallèlement au rayon incident (et donc parallèles entre eux, ce que
l'énoncé affirme). On note que $\beta = 45,3^{\circ}$ est juste inférieur à l'angle limite huile $\rightarrow$ air $arcsin(1/n) =$

$45,6^{\circ}$ : la transmission de sortie est possible, mais de justesse — ce qui confirme qu'à $\alpha = 90^{\circ}$
exactement plus rien ne sort. $\square$

**Commentaire du correcteur.** La question porte trois demandes distinctes ; il faut répondre aux
trois. La deuxième est un piège de sens : beaucoup répondent « non, il y a réflexion totale » en
confondant les deux sens de traversée. La réflexion totale ne peut se produire que du milieu le plus
réfringent vers le moins réfringent — et ici on reste juste en deçà de l'angle limite. La troisième
demande se traite en deux lignes grâce au parallélisme des faces.

**Question 42**

**Stratégie.** Calcul géométrique classique de la différence de marche d'une lame à faces parallèles
pour les rayons transmis : un aller-retour supplémentaire dans la lame, moins le trajet gagné dans
l'air par le décalage latéral.
**Rédaction.** Considérons deux rayons émergents successifs $(k)$ et $(k + 1)$ (figure ci-dessous) : le
second a effectué un aller-retour supplémentaire dans la lame.
• Trajet supplémentaire dans le liquide : deux traversées obliques de la lame, soit $2h/cos\beta$
géométriquement, donc $2nh/cos\beta$ en chemin optique.
• Ce faisant, le point d'émergence est décalé latéralement de $\ell = 2htan\beta$ le long de la face de
sortie. Comme les rayons émergents sont parallèles, entre eux et inclinés de $\alpha$ sur la normale, le
rayon $(k)$ parcourt dans l'air, avant d'atteindre le plan d'onde commun, un chemin supplémentaire
$\ell sin\alpha = 2htan\beta sin\alpha$.
La différence de marche vaut donc

$\delta = \frac{2nh}{cos\beta} - 2htan\beta sin\alpha = \frac{2nh}{cos\beta} - 2h \frac{sin\beta}{cos\beta} (nsin\beta) = \frac{2nh}{cos\beta}\bigl(1 - sin^{2} \beta\bigr)$

en ayant utilisé $sin\alpha = nsin\beta$ (Q41). D'où le résultat classique

$\delta = 2nh cos\beta =\Rightarrow \varphi = \varphi_{k+1} - \varphi_{k} = \frac{2\pi}{\lambda} \delta = \frac{4\pi nh cos\beta}{\lambda}$

Aucun terme supplémentaire de $\pi$ n'intervient : les deux réflexions responsables du retard
s $r$ urpépellémpoesnittaifir—e onletsldieéuphtoausatgesesdéevuexntsuuerlslaàmlaêmréeflienxtieornfacseonltiqiudiednet $\rightarrow$ iqauiers, eett ls'eéncoonmcépepnosseentd'daailnlesulras

différence $\varphi_{k+1} - \varphi_{k}$. $\square$

$\delta = \frac{2nh}{cos\beta} - \ell sin\alpha = 2nhcos\beta$

$\alpha$
$\frac{air}{\beta pla}$

**n d'onde**
$h n = 1,4$ **(à l'infini)**

**air** $\ell = 2htan\beta$

$s_{1} s_{2}$

Figure 9: Différence de marche entre deux rayons émergents successifs d'une lame à faces parallèles
(Q42) : un aller-retour de plus dans le liquide, moins le trajet gagné dans l'air par le décalage latéral
$\ell$. L'angle interne $\beta \simeq 45^{\circ}$ est à l'échelle ; l'angle d'incidence $\alpha = 84,2^{\circ}$ a été réduit pour la lisibilité
du schéma.

**Commentaire du correcteur.** L'oubli du terme $-\ell sin\alpha$ est l'erreur canonique : elle donne
$\delta = 2nh/cos\beta$, faux d'un facteur $1/cos^{2} \beta = 2$ ici. Le second point de rigueur est l'absence de
$\pi$ supplémentaire : en **transmission** il n'y en a pas, contrairement à la réflexion sur une lame —
l'énoncé le confirme implicitement en imposant $r$ réel positif.

**Question 43**

**Stratégie.** Les rayons successifs forment une suite géométrique : à chaque aller-retour, l'amplitude
est multipliée par $r^{2}$ (deux réflexions internes) et la phase retardée de $\varphi$.

**Rédaction.** Le rayon $k$ a subi $2(k - 1)$ réflexions internes (énoncé) et $k - 1$ allers-retours de plus
que le rayon $1$. Donc :
$S_{k+1} = r^{2} S_{k}$ et $\varphi_{k+1} = \varphi_{k} + \varphi,$

soit, sur les amplitudes complexes $k = S_{k} exp(-i\varphi_{k})$ : $S_{k+1} = r^{2}e^{-i\varphi} S_{k}$. La suite $(S_{k})$ est
$2 -_{i\varphi} \frac{S}{où}$
géométrique de raison $q = r e$ , d'

$s_{k}(\vec{r},t) = s_{1}(\vec{r},t)\bigl(r^{2}e^{-i\varphi}\bigr)^{k-1}$

**S** e $et_{i}o_{\omega}m_{t}$ v,a **m** oun **e** t**.** p $1$ C$/$ e $($ uo $1$ tm$-$ dmo $q$ en$)$ c $\vert$. $q$ s $\vert$ Po $=$ amrm $rl^{2}$ ien $<$ réale $1$ rsi(talé'médnpeolniltacuédsoiemmspcmooesme(p $0$ tloe $<$ uxse $r$ sl)e $<$ s: $1$ ra),yolanssépriaertgaégoemntétlreiqmueêm $\sum e^{k}f^{\geqslant}a^{1}$ ct $qe^{k}u^{-}r^{1}$ tceomnvpeorrgeel

$s = \sum_{k=1}^{\infty}s_{k} = s_{1} \sum_{k=1}^{\infty 2}\bigl(r e^{-i\varphi}\bigr)^{k-1} =\Rightarrow s = \frac{1}{1 - r^{2} p(-i\varphi)}\frac{s}{ex}$

soit la relation (15). $\square$

**Commentaire du correcteur.** Deux justifications à ne pas escamoter : le facteur $r^{2}$ (et non $r$)
pldaa'orsmoamilslsmeiroe-nredqteouuilarcos—ûértieiel.dyeSsaopm **d** om **e** in **u** et **x** sr ;ruéincfleielxsaiéorvniéesrigifinécotaemtrinéotenrsitqpiueanertsteaonnusrcivn—éqrimefiteortlas $\vert q$ pc $\vert$ uo $<$ nisdq $1$ iutieeoslnt'ée $\vert$ n $q$ xo $\vert$ an $<$ cctée $1$ mimqepnuotislleeég $r$ gite $<$ inmr $1$ ee.

**Question 44**

a **S** u **tr** n **a** u **t** m **ég** é **i** r **e** a**.** teCuar.lculer $\vert s\vert^{2}$, puis exprimer $\vert s_{1}\vert^{2}$ en fonction de $\mathcal{I}_{0}$ pour faire apparaître exactement $\mathcal{I}_{0}$

**Rédaction. Module carré du dénominateur.**

$\vert1 - r^{2}e^{-i\varphi}\vert^{2} = \bigl(1 - r^{2} cos\varphi\bigr)^{2} + \bigl(r^{2} sin\varphi\bigr)^{2} = 1 - 2r^{2} cos\varphi + r^{4} = (1 - r^{2})^{2} + 2r^{2} (1 - cos\varphi).$

Avec la linéarisation fournie par le formulaire, $1 - cos\varphi = 2sin^{2}(\varphi/2)$ :

$\vert1 - r^{2}e^{-i\varphi}\vert^{2} = (1 - r^{2})^{2} + 4r^{2} sin^{2}(\varphi/2).$

**Amplitude du premier rayon.** Le rayon $1$ a subi deux transmissions (entrée et sortie) et aucune
réflexion : $s_{1} = t^{2} s_{0}$, donc
$\mathcal{I}_{1} = \vert s_{1}\vert^{2} = t^{4} \mathcal{I}_{0} = (1 - r^{2})^{2} \mathcal{I}_{0}$

en utilisant la relation de conservation de l'énergie $t^{2} = 1 - r^{2}$ donnée par l'énoncé.

**Conclusion.**

$\ast 2 2$
$\mathcal{I} = ss = \frac{(1 - r ) \mathcal{I}_{0}}{(1 - r^{2})^{2} + 4r^{2} sin^{2}(\varphi/2)} = \frac{\mathcal{I}_{0}}{2},$
$1 + \frac{4r^{2}}{(1 - r^{2})^{2}} sin (\varphi/2)$

soit exactement (16), avec
$m = \frac{4r^{2}}{\bigl( 2\bigr)^{2}}$

$1 - r$

$\square$

**Commentaire du correcteur.** Le passage délicat est le numérateur : l'énoncé affirme que c'est
$\mathcal{I}_{0}$, l'intensité incidente, et non $\mathcal{I}_{1}$. Il faut donc écrire $\frac{s}{V}_{1} = t^{2}s_{0}$ et utiliser $t^{2} + r^{2} = 1$ ; un candidat
qui laisse $\mathcal{I}_{1}$ n'a pas démontré la formule demandée. érification de cohérence avec la figure 11 de
l'énoncé : pour $m = 11$, $\mathcal{I}_{min}/\mathcal{I}_{max} = 1/(1 + m) = 0,083$, ce qu'on lit bien sur la courbe.

**II — Analyse des images**

**Question 45**

**Rédaction.** D'après (16), $\mathcal{I}$ est maximale quand le dénominateur est minimal, c'est-à-dire quand
$sin^{2}(\varphi/2) = 0$ :
$\varphi = 2p\pi, p \in \mathbb{Z}, \mathcal{I}_{max} = \mathcal{I}_{0}$

Commentaires. (i) Le maximum vaut exactement l'intensité incidente : à la résonance, la lame
transmet toute la lumière, quel que soit $r$. Ce n'est pas un hasard — l'énoncé a posé $r^{2} + t^{2} = 1$,
c'est-à-dire une lame sans absorption : l'énergie qui n'est pas transmise est réfléchie, et à la résonance
les ondes réfléchies interfèrent destructivement. (ii) Les maxima sont équidistants en $\varphi$, de période
$2\pi$, ce que montre bien la figure 11. (iii) Comme $m = 11 \gg 1$, entre deux maxima l'intensité chute
jusqu'à $\mathcal{I}_{0}/(1+m) = \mathcal{I}_{0}/12$ : les pics sont fins et bien séparés — c'est la signature des interférences
à ondes multiples, et l'origine des « franges très fines et contrastées » de la figure 8. $\square$

$m = 11,4$ ( $\alpha = 84,2^{\circ}$, bord de la bulle)
$m = 0,12$ ( $\alpha = 0$, centre de la bulle)

$1$

$0$
$\mathcal{I}$
$/$
$\mathcal{I}$
$\frac{1}{2}$
$\sqrt{m}$
$\Delta\varphi_{1/2} = 4/$

$\frac{1}{1+m}$

$0 2\pi 4\pi$
$\varphi$ (rad)

Figure 10: Fonction de transmission (16) pour les deux incidences extrêmes rencontrées sur la bulle
(Q45, Q48, Q49). Au centre de l'image ( $\alpha \simeq 0$, $R = 0,03$) le contraste est imperceptible ; au bord
( $\alpha = 84,2^{\circ}$, $R = 0,55$) les pics sont fins et contrastés.

**Commentaire du correcteur.** « Commenter » appelle plus que la valeur de $\mathcal{I}_{max}$ : le fait que
le maximum soit exactement $\mathcal{I}_{0}$ est remarquable et se justifie par l'absence d'absorption. Écrire
$\varphi = 2p\pi$ sans préciser $p \in \mathbb{Z}$, ou seulement $\varphi = 0$, laisse la question à moitié traitée.

**Question 46**

**Rédaction.** D'après Q42, $\varphi = 4\pi nhcos\beta/\lambda$ ; la condition de frange brillante $\varphi = 2p\pi$ donne

$\frac{4\pi nhcos\beta}{\lambda} = 2p\pi =\Rightarrow h_{p} = \frac{p\lambda}{2n cos\beta}, p \in \mathbb{N}$

Les franges brillantes sont donc des franges d'égale épaisseur : à chacune correspond une épaisseur
multiple de
$\Delta h = \frac{\lambda}{2n cos\beta} = \frac{589,3 \times 10^{-9}}{2 \times 1,4 \times 0,704} = 2,99 \times 10^{-7}$ m $\simeq 0,30 \mu$ m

Contrôle. $\Delta h$ vaut environ $\lambda/2$ : c'est cohérent, puisque $2ncos\beta = 1,97 \simeq 2$ ici, le facteur $n$ et le
facteur $cos\beta$ se compensant presque. $\square$

**Commentaire du correcteur.** Deux oublis fréquents : le facteur $n$ (chemin optique) et le facteur
$cos\beta$ (incidence oblique). Un candidat qui écrit $\Delta h = \lambda/2 = 0,29 \mu$ m tombe presque juste par
compensation d'erreurs — le résultat ne prouve rien s'il n'est pas établi. Attention aussi à $p = 0$ :
c'est bien un maximum de transmission ( $h = 0$, le film n'existe plus), remarque qui servira en Q49.

**Question 47**

**Rédaction.** Définition. Le contraste (ou visibilité) d'une figure d'interférences est

$\mathcal{C} = \frac{\mathcal{I}_{max} - \mathcal{I}_{min}}{\mathcal{I}_{max} + \mathcal{I}_{min}} \in [0;1].$

Expression. D'après (16), $\mathcal{I}_{max} = \mathcal{I}_{0}$ (pour $sin^{2}(\varphi/2) = 0$) et $\mathcal{I}_{min} = \frac{\mathcal{I}_{0}}{1 + m}$ (pour $sin^{2}(\varphi/2) = 1$,

soit $\varphi = (2p + 1)\pi$). Donc
$1 - \frac{1}{1 + m}$
$\mathcal{C} = = \frac{m}{m + 2}.$
$1 + \frac{1}{1 + m}$

En remplaçant $m = 4r^{2}/(1 - r^{2})^{2}$ :

$m + 2 = \frac{4r^{2} + 2(1 - r^{2})^{2}}{(1 - r^{2})^{2}} = \frac{2(1 + r^{4})}{(1 - r^{2})^{2}} =\Rightarrow \mathcal{C} = \frac{2r^{2}}{1 + r^{4}}$

Valeurs. Sur l'arc de mesure, la figure 13 donne $R = r^{2} \simeq 0,55$ à $\alpha = 84,2^{\circ}$, d'où $\mathcal{C} = 2 \times 0,55/(1 +$
$0,30) = 0,85$ : contraste excellent. Au centre de l'image ( $\alpha \simeq 0$, $R \simeq 0,03$), $\mathcal{C} = 0,06$ : les franges y
sont invisibles. $\square$

**Commentaire du correcteur.** L'énoncé demande de définir puis d'exprimer : la définition doit
fi $r$ g $\rightarrow$ ure $1$ r.etL $\mathcal{C}$ a $\rightarrow$ for $0$ mqeu $\mathcal{C}$ an $=$ d $2rr^{2}\rightarrow/(10$. $+$ L $re^{4})$ caelsctuplldues $($ p $1$ a$-$ rla $rn_{2}$ t$)e_{2} +$ qu $2$ e $rm_{2}\cdot/.(.m.$ d $+$ oi $2$ t$)$ êctarre emlleenmé opnrtorpereqmueen $\mathcal{C}$ t $\rightarrow$: l' $1$ idqeunatintdé

$4r^{2} + 2(1 - r^{2})^{2} = 2(1 + r^{4})$ est le seul passage technique.

**Question 48**

**Rédaction.** La condition $\mathcal{I}(\varphi) = \mathcal{I}_{max}/2$ s'écrit, avec $\mathcal{I}_{max} = \mathcal{I}_{0}$ :

$1 + msin^{2}(\varphi/2) = 2 \Leftarrow\Rightarrow sin \frac{\varphi}{2} = \pm\surd_{\frac{1}{m}}.$

$\sqrt{m}$
Au voisinage de $\varphi = 0$ et pour $m \gg 1$, $1/ \ll 1$ donc $\varphi/2$ est petit et $sin(\varphi/2) \simeq \varphi/2$ :

$\varphi_{\pm} \simeq \pm\surd_{\frac{2}{m}} =\Rightarrow \Delta\varphi_{1/2} = \varphi_{+} - \varphi_{-} \simeq \surd_{\frac{4}{m}}$

Application numérique. Avec $m = 11,4$ : $\Delta\varphi_{1/2} = 4/3,37 = 1,19$ rad, à comparer à l'interfrange
$2\pi 6,28$ rad. Le pic occupe donc $19\%$ de l'interfrange : on définit la finesse $\mathcal{F} = 2\pi/\Delta\varphi_{1/2} =$
$\pi\surd^{\frac{=}{m}}/2 \simeq 5,3$, nombre de franges que l'on peut distinguer par ordre. $\square$

**Commentaire du correcteur.** L'énoncé impose $m \gg 1$ : c'est cette hypothèse qui autorise le
développement $sinx \simeq x$, et elle doit être invoquée plicitement ttention à la largeur : $\Delta\varphi_{1/2}$ est
$\surd_{\frac{ex}{m}} \surd_{\frac{. A}{m}} \surd$
la largeur totale à mi-hauteur, donc $\varphi_{+}-\varphi_{-} = 4/$ et non $2/$ . Remarquer que $\Delta\varphi_{1/2} \propto 1/ m$
: plus la réflectivité est grande, plus les franges sont fines — c'est le principe du Fabry-Pérot, dont
l'énoncé fait ici redécouvrir la formule.

**Question 49**

**Stratégie.** Il faut relier trois choses : la géométrie (quel angle d'incidence en quel point de l'image),
la figure 13 (quel $R$, donc quel $m$ et quel contraste), et l'épaisseur $h(\theta,t)$ (quelle position pour
chaque frange). Chacune explique un aspect de ce qu'on voit.

**Rédaction.**
(a) Pourquoi les franges ne sont visibles que sur le pourtour. D'après la vue en coupe de la figure
9, la lumière arrive parallèlement à un axe horizontal ; un rayon situé à la distance $d$ de cet axe
rencontre le film sphérique de rayon $r_{0}$ sous l'incidence $\alpha$ telle que

$sin\alpha = \frac{d}{r_{0}}.$

Sur l'image, $d$ est donc la distance au centre de la bulle : le centre de l'image correspond à l'incidence
normale ( $\alpha = 0$), le bord à l'incidence rasante ( $\alpha \rightarrow 90^{\circ}$). Or la figure 13 donne (relevés) :

$\alpha 0^{\circ} 45^{\circ} 60^{\circ} 75^{\circ} 84,2^{\circ} \rightarrow 90^{\circ}$
$\frac{d/r_{0} 0 0,71 0,87 0,97 0,995 1}{R = r^{2} (fig. 13) 0,03 0,04 0,07 0,23 0,55 1}$

$m\mathcal{C} ==24RR//((11+-RR^{2}\right)^{2} 00,,1026 00,,1068 00,,3134 01,,454 01,815 \rightarrow1\infty$

Le contraste ne devient appréciable que pour $\alpha \gtrsim 75^{\circ}$, c'est-à-dire $d \gtrsim 0,97r_{0}$ : **seuls les** $3\%$
**extérieurs du rayon de l'image portent des franges visibles**, ce que montre exactement la
figure 8 (fine couronne de franges le long du contour, intérieur uniformément orange). Et tout au
blcaoomrbdup,lrlo $\alpha$ ems $\rightarrow$ uisre $9$ lne $0$ t $s^{\circ}$ reidmouanngneceson $R$ 1t2rc $\rightarrow$ a–s1te $1$ 2eéd.loeCvnéc'e(su $\mathcal{C}$ tnpe $=$ otu $0$ r$,$ ra $8$ qn $5$ us)moieitsl'suéinonnoentncruéalnliemsm:pioscss'eeiosdnteleanmcmeosriunercemerebssauunrrdalbe'alrenc.oi $d$ re $=$ qu $0$ i$,9$ b $9$ o $5$ r $rd_{0}$ e,

(b) Forme et orientation des franges. Les franges sont des franges d'égale épaisseur : chacune
correspond à une valeur $h_{p} = p\Delta h$ (Q46). Par symétrie de révolution du drainage autour de l'axe
vertical, $h$ ne dépend que de la colatitude $\theta$ ; les lignes $h =$ cte sont donc les parallèles $\theta =$ cte
de l'hémisphère, dont l'altitude est $z = r_{0} cos\theta$ : vues de côté, elles se projettent en **segments**
**horizontaux**. C'est bien ce qu'on observe, et c'est pourquoi les repères tracés sur les figures 12c–
12e sont des traits horizontaux.
(c) Espacement des franges. $h(\theta)$ croît très vite avec $\theta$ (le drainage épaissit la base) : l'écart
angulaire entre deux franges consécutives, $\Delta\theta \simeq \Delta h/(dh/d\theta)$, diminue donc quand on descend. Le
tableau 1 le confirme : $28,4^{\circ}$ entre les franges 1 et 2, mais seulement $1,1^{\circ}$ entre les franges 8 et 9.
Les franges se resserrent vers la base — aspect caractéristique des images 12c–12e.

(d) Évolution temporelle. Le drainage gravitaire amincit le sommet et épaissit la base. Une
frange donnée matérialise une épaisseur fixée $h_{p}$ : comme $h$ diminue partout en haut, le lieu où
$h = h_{p}$ descend. D'où la migration des franges vers la base : la ligne tiretée, qui repérait la frange
du sommet ( $\theta = 0$) à $t = 0$ sur la figure 12c, se retrouve nettement plus bas sur 12d ( $t = 220$ s), puis
plus bas encore sur 12e ( $t = 370$ s). Simultanément, chaque fois que $h(\theta = 0,t)$ franchit un multiple
de $\Delta h$, une nouvelle frange apparaît au sommet (ligne pointillée, apparue à $t = 220$ s).
(e) Le film noir du sommet à $t = 370$ s. Lorsque l'épaisseur au sommet devient inférieure à
$\Delta h = 0,30 \mu$ m, il n'y a plus aucun ordre $p \geqslant 1$ au sommet : on se trouve entre l'ordre $0$ ( $h = 0$) et
l'ordre $1$. Comme $m \gg 1$, la transmission y est proche de son minimum $\mathcal{I}_{0}/(1 + m) \simeq \mathcal{I}_{0}/12$ sur
presque tout cet intervalle — le pic d'ordre $0$ n'occupe qu'une largeur $h \lesssim \Delta h\Delta\varphi_{1/2}/(4\pi) \simeq 0,03 \mu$ m.
Le sommet apparaît donc **uniformément sombre** : c'est le « film noir » annoncé, signature d'un
film de quelques dizaines de nanomètres seulement, sur le point de se rompre.
(f) Protocole de mesure de $h(\theta,t)$.
1. Enregistrer une séquence d'images à cadence régulière (quelques images par seconde suffisent au
vu de la durée de vie de quelques minutes), géométrie et éclairage fixes.
2. Sur chaque image, repérer le centre et le rayon $r_{0}$ du disque de la bulle, puis extraire le profil
d'intensité $\mathcal{I}(\theta)$ le long de l'arc de rayon $0,995r_{0}$. Sur cet arc, l'incidence est la même partout
( $\alpha = 84,2^{\circ}$, donc $\Delta h$ constant), et l'angle polaire du point coïncide avec la colatitude $\theta$ du point
du film éclairé.
3. Relever les positions $\theta_{k}$ des maxima ; les localiser par ajustement du profil (16) plutôt qu'au pixel
le plus brillant, la largeur $\Delta\varphi_{1/2}$ étant connue.
4. Calibrer les ordres absolus grâce à l'événement remarquable signalé par l'énoncé : à $t = 220$ s
la dernière frange brillante apparaît au sommet, ce qui identifie l'ordre $p = 1$ et donc $h(\theta =$
$0,t = 220$ s$) = \Delta h = 0,30 \mu$ m. En descendant, les franges portent les ordres $p = 1,2,3,...$ et
$h(\theta_{k}) = k \Delta h$.
5. Propager la calibration dans le temps par continuité : chaque frange conserve son ordre au cours
de son glissement ; une frange nouvelle apparaissant au sommet reçoit l'ordre $1$ et fait incrémenter
d'une unité les ordres de toutes celles qui la précèdent.
6. Interpoler entre franges (l'intensité entre deux maxima donne $\varphi$ modulo $2\pi$, donc $h$ à l'intérieur
de l'interfrange) pour obtenir $h(\theta,t)$ continûment.
Résolution attendue : $\Delta h = 0,30 \mu$ m entre deux ordres, et une localisation des pics au dixième
d'interfrange donne $\delta h \sim 3 \times 10^{-8}$ m. $\square$

**Commentaire du correcteur.** C'est la question la plus longue de la partie, et elle ne se traite
pas sans regarder les deux figures : la figure 13 fournit les valeurs de $R$ (donc de $m$ et de $\mathcal{C}$) qui
expliquent pourquoi les franges sont confinées au pourtour, et les images 12c–12e fournissent le
sens du mouvement. Une réponse purement qualitative (« les franges bougent parce que l'épaisseur
change ») ne répond pas à « expliquer précisément ». Le point le plus subtil, et celui qui décide
de la qualité du protocole, est la détermination de l'ordre absolu : le comptage des franges seul ne
donne que des différences d'épaisseur ; c'est l'apparition de la dernière frange au sommet qui fournit
l'origine.

**Question 50 (question à prise d'initiative)**

**Stratégie.** On dispose de couples (numéro de frange, angle). Le numéro donne l'épaisseur par Q46
; il reste à tester la loi proposée. Une loi puissance en $cos\theta$ se teste par régression linéaire après
passage au logarithme : $ln(h/h_{0}) = -\ell ln(cos\theta)$.

**Rédaction.**
Étape 1 — des franges aux épaisseurs. D'après Q46, une frange brillante correspond à $h = p\Delta h$
avec $\Delta h = \lambda/(2ncos\beta) = 0,299 \mu$ m. L'énoncé précise qu'à $t = 220$ s la frange $n^{o}$ 1, située au sommet
( $\theta = 0$), est la dernière frange brillante avant la disparition du film : c'est donc l'ordre le plus bas

encore observable, $p = 1$ (l'ordre $p = 0$ correspondrait à $h = 0$, c'est-à-dire à l'absence de film). En
descendant, les franges numérotées $k = 1,...,9$ portent les ordres $p = k$, d'où

$h_{k} = k \Delta h,$ et en particulier $h_{0} \equiv h(\theta = 0) = \Delta h.$

Ainsi $h_{k}/h_{0} = k$ : le numéro de la frange est directement le rapport d'épaisseur.
Étape 2 — linéarisation. La loi (17) $h(\theta) = h_{0} cos^{-\ell}(\theta)$ équivaut à

$ln\bigl(\frac{h}{h_{0}}\bigr) = -\ell ln\bigl(cos\theta\bigr) \Leftarrow\Rightarrow lnk = \ell \times \bigl[-ln(cos\theta_{k})\bigr].$

On doit donc obtenir une droite passant par l'origine, de pente $\ell$, en portant $lnk$ en fonction de
$-lncos\theta_{k}$.

Étape 3 — exploitation des données du tableau 1.

$\circ$
$\frac{k \theta_{k} ( ) -lncos\theta_{k} lnk pente \ell_{k}}{1 0,0 0 0 —}$

2 $28,4 0,1282 0,6931 5,41$
3 $35,2 0,2019 1,0986 5,44$
4 $39,3 0,2564 1,3863 5,41$
5 $42,0 0,2969 1,6094 5,42$
6 $44,1 0,3311 1,7918 5,41$
7 $45,8 0,3607 1,9459 5,39$
8 $47,2 0,3865 2,0794 5,38$
9 $48,3 0,4076 2,1972 5,39$

Les huit pentes locales $\ell_{k} = lnk/(-lncos\theta_{k})$ sont constantes à $0,6\%$ près : l'alignement est excellent
et la loi (17) est donc validée. La régression linéaire par moindres carrés, contrainte à passer par
l'origine, donne

$\ell = \frac{\sum_{k} x_{k}y_{k}}{\sum x^{2}}$ avec $x_{k} = -lncos\theta_{k}, y_{k} = lnk =\Rightarrow \ell \simeq 5,4$

$k k$
L'écart maximal entre le modèle $k_{modèle} = cos^{-5,4} \theta_{k}$ et les numéros observés est de $0,8\%$ (frange 8),
inférieur à l'incertitude de lecture des positions angulaires.
Conclusion. À $t = 220$ s, le profil d'épaisseur du film s'écrit

$h(\theta) \simeq h_{0} cos^{-5,4}(\theta), h_{0} = \Delta h = 0,30 \mu$ m

soit une épaisseur passant de $0,30 \mu$ m au sommet à $9\Delta h = 2,7 \mu$ m à $\theta = 48,3^{\circ}$ : le film est neuf fois
plus épais à mi-hauteur de la bulle qu'à son sommet. L'exposant élevé ( $\ell \simeq 5,4$) traduit un drainage
très fortement non uniforme : la gravité vide le sommet au profit de la base.

tableau 1 $cos^{-5,4} \theta$
$2 y = 5,4x 10$ franges 1 à 9

$0$
$k h/)$
$nl \theta($
$1 h 5$

$0 0$
$0 0.1 0.2 0.3 0.4 0 10 20 30 40 50$
$-ln(cos\theta_{k}) \theta (^{\circ}$)

Figure 11: Q50. À gauche : la linéarisation $lnk = \ell[-lncos\theta_{k}]$ aligne les neuf points sur une droite
passant par l'origine, de pente $\ell = 5,4$. À droite : le profil d'épaisseur reconstruit, en unités de
$h_{0} = \Delta h = 0,30 \mu$ m, comparé aux positions mesurées des franges.

$\square$

**Commentaire du correcteur.** Question à prise d'initiative : l'énoncé ne dit ni comment passer
des numéros de franges aux épaisseurs, ni comment tester une loi puissance. Deux étapes sont
décisives et doivent être écrites.
• L'identification de l'ordre absolu. Sans la phrase « au sommet, on observe la dernière frange
brillante apparaître », on ne connaîtrait $h$ qu'à une constante additive près ( $h_{k} = (k +c)\Delta h$) et la
loi (17), qui impose $h(0) = h_{0}$, ne pourrait pas être testée. C'est la donnée-clé de la question, et
sa lecture attentive est ce qui la débloque. A posteriori, l'excellence de l'alignement obtenu avec
$c = 0$ confirme ce choix : avec $c = \pm1$, les pentes locales varieraient de plus de $20\%$ et aucune
droite ne passerait par l'origine.
• La linéarisation logarithmique. Chercher $\ell$ « à la main » sur un seul couple de points est possible
mais fragile ; porter les neuf points et constater l'alignement est ce qui démontre que la loi (17)
convient — c'est exactement ce que demande le verbe « montrer » de l'énoncé.
Enfin, une valeur numérique de $\ell$ sans contrôle de dispersion ne prouve rien : indiquer l'écart maximal
( $0,8\%$) est ce qui donne du poids à la conclusion.

**Fin de la copie.** Les cinquante questions du sujet ont été traitées, dans l'ordre et avec la
numérotation de l'énoncé.
