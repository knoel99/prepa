# Copie IA — Modélisation de systèmes physiques ou chimiques

CCINP (épreuve mutualisée avec e3a-Polytech), session 2026 — filière PC, code PC7MO
Étude d'un spectrophotomètre infrarouge

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels
de physique et de chimie des filières PCSI et PC (millésime 2021). Aucune statistique de réussite,
aucune remarque de jury, aucun barème n'est cité : les blocs « Commentaire du correcteur » signalent
les pièges intrinsèques de chaque question, identifiés par le rédacteur.

**Thème et fil directeur.** Le sujet démonte un spectrophotomètre infrarouge en deux blocs indépendants. La partie I explique pourquoi une molécule absorbe l'infrarouge, en empilant trois modèles
de plus en plus fins d'un même phénomène : l'oscillateur harmonique newtonien (potentiel de Morse
linéarisé, masse réduite, loi de Hooke et multiplicité de liaison), puis sa version quantique (équation
de Schrödinger stationnaire résolue numériquement par différences finies), puis le modèle ondulatoire
de l'absorption elle-même (équations de Maxwell dans un milieu de permittivité complexe, qui redonne la loi de Beer–Lambert). La partie II décrit l'appareil : la source (cristallographie de l'alliage
NiCr, bilan thermique radiatif et conducto-convectif, résolu par dichotomie) et le monochromateur
à réseau (interférences à $N$ ondes, filtrage spectral par une fente, résolution).
Le fil directeur est la modélisation au sens strict de l'intitulé : chaque sous-partie pose un modèle,
en tire une prédiction, puis la confronte soit à une valeur expérimentale (les trois nombres d'onde
de la question Q14, la température $T_{a}$ de la Q47, la résolution $\Delta\lambda$ de la Q56), soit à une simulation
numérique que le candidat doit savoir écrire en Python.

**Carte stratégique.** Le sujet compte 56 questions pour 4 heures, soit environ 4 minutes par question
en moyenne : c'est un sujet « long et régulier », sans question-piège isolée, où la vitesse d'exécution
sur le socle décide autant que la technicité. Trois observations tirées de la structure de l'énoncé :
— **Les deux parties sont indépendantes** (l'énoncé le dit en page 1) et, à l'intérieur de la partie I,
les trois sous-parties I.1, I.2 et I.3 le sont également, à ceci près que la constante de force $k$ de I.1
réapparaît dans le potentiel $V (x) = \frac{1}{2}kx^{2}$ de I.2. On peut donc entrer par n'importe quel bloc.
Le bloc le plus rentable pour un départ rapide est I.1 (Q1 à Q14) : quatorze questions de cours
de mécanique de PCSI.
— **Trois blocs de programmation Python** (Q20–Q26, Q45–Q47, Q49–Q56) pèsent 22 questions
sur 56, soit 40 % du sujet. Elles sont courtes, s'appuient sur une annexe qui donne la liste des
commandes autorisées, et sont très largement indépendantes de la physique qui les précède : les
traiter, même sans avoir établi la formule physique en amont (qui est toujours rappelée dans
l'énoncé), est le meilleur rapport points/temps du sujet.
— **Six questions sont des « montrer que » à résultat imposé** (Q8, Q15, Q19, Q33, Q44,
Q48) : le résultat étant donné, seul le chemin est noté. Un calcul escamoté qui « retombe » sur la
formule de l'énoncé ne rapporte rien; à l'inverse, ces questions permettent de poursuivre même
si l'on a échoué à la précédente.
O $\rightarrow$ rarcdIinIr.ee2dc(eaQrt4rré8ae–itQecmo5m6e)np.tlLecxeosen)q,sueQielsl3ét3io:n(Iv.s1elce(tsQepu1lr–uQsd1et4eP)cho $\rightarrow$ nyinqItu.i2negs(Qdeu1n5s–nuQojet2ta6ts)ioo $\rightarrow$ nnt cIQIo.2m19p((Qlde3xé7ve)–elQoept47pQ)em5 $\rightarrow$ 0enI(.ts3olmi(mQmi2teé7–ddQ'eu3n $N$ 6e)

amplitudes complexes en Python).

## Partie I — Absorption vibrationnelle

**I.1 — Modèle classique de la vibration d'une molécule diatomique**

**Question 1**

**Stratégie.** Analyse dimensionnelle pure. Deux règles suffisent : l'argument d'une exponentielle
est sans dimension, et une énergie potentielle est homogène à une énergie.
**Rédaction.** L'exposant $-\alpha(x - x_{e})$ de l'exponentielle doit être sans dimension. Comme $x$ est
une distance internucléaire, $x - x_{e}$ est une longueur, donc $x_{e}$ est homogène à une longueur et $\alpha$ à
ll'aindviemrseensdi'ounnedelo $E$ ng,uce'uers.t-Làe-dfiarceteuunre $\bigl($ é $1$ ne$-$ rg $ei^{-}e^{\alpha}:^{(x-xe)}\bigr)^{2}$ étant alors sans dimension, $D$ porte à lui seul

$p$

$[D] =$ J $, [\alpha] = m^{-1} , [x_{e}] =$ m

$\square$

**Commentaire du correcteur.** Question de démarrage, à expédier en quatre lignes. Deux
maladresses coûtent des points : donner les unités sans la justification demandée explicitement par
l'énoncé («Justifier»), et répondre « $D$ en eV » — l'énoncé impose le Système International, où
l'énergie se mesure en joules. On peut ajouter que $D$ est de l'ordre de quelques eV pour une liaison
covalente, soit quelques $10^{-19}$ J.

**Question 2**

**Stratégie.** L'énoncé interdit le calcul : il faut lire la figure 3 et invoquer la caractérisation
graphique des positions d'équilibre d'un système conservatif à un degré de liberté.
**Rédaction.** Pour un système conservatif à un degré de liberté, les positions d'équilibre sont
les extremums de l'énergie potentielle, les minimums correspondant aux équilibres stables et les
maximums aux équilibres instables. La courbe de la figure 3 présente un unique extremum : un
minimum, atteint en $x = x_{e}$. Donc

le système possède une unique position d'équilibre, $x = x_{e} ,$ et cet équilibre est stable.

Justification en une phrase, comme le demande l'énoncé : écarté de $x_{e}$, le système voit son énergie
potentielle croître, donc la force $-dE_{p}/dx$ le ramène vers $x_{e}$ ; un minimum d'énergie potentielle est
une position d'équilibre stable. $\square$

**Commentaire du correcteur.** Le piège est de sortir le calcul de $dE_{p}/dx$ alors que l'énoncé
écrit « sans calcul » : on perd du temps et on ne répond pas à la question posée. L'autre écueil est
de confondre « minimum d'énergie potentielle » et « minimum d'énergie mécanique » : c'est bien
$E_{p}$ qui pilote la stabilité, $E_{m}$ étant constante.

**Question 3**

**Stratégie.** Il faut placer $D$ sur le graphe, donc identifier deux valeurs particulières de $E_{p}$ : sa
valeur au fond du puits et sa limite quand la molécule est dissociée. Le caractère lié ou libre se lit
ensuite sur l'existence, ou non, de points de rebroussement, en traçant la droite horizontale $E_{m}$.
**Rédaction.** Deux évaluations directes de $E_{p}(x) = D \bigl(1 - e^{-\alpha(x-xe)}\bigr)^{2}$ :

$E_{p}(x_{e}) = D(1 - 1)^{2} = 0, x_{\rightarrow}lim_{+\infty}E_{p}(x) = D(1 - 0)^{2} = D.$

La constante $D$ est donc l'écart entre le fond du puits et l'asymptote horizontale de la courbe, c'està-dire l'énergie qu'il faut fournir à la molécule au repos en $x_{e}$ pour la dissocier : $D$ est l'énergie de
dissociation de la liaison.

$E_{m} > D$ : état libre

$)$
$x(E_{p} D$ asymptote $Ep \rightarrow D$

$E_{m} < D$ : état lié
$D$

$0$

$x_{e}$
$x$

**Figure 1** – Potentiel de Morse. $D$ est la profondeur du puits, mesurée entre le minimum $E_{p}(x_{e}) = 0$
eptuli'saisnyfmérpietuotree $Eà_{p}D\rightarrow$. $D$ ; les deux horizontales en pointillés figurent une énergie mécanique supérieure

Le mouvement n'est possible que là où $E_{m} \geq E_{p}(x)$, l'énergie cinétique $E_{m} - E_{p}$ étant positive.

— Si $E_{m} > D$ : comme $E_{p}(x) < D < E_{m}$ pour tout $x > x_{e}$, la condition est vérifiée jusqu'à
$x$ la $\rightarrow$ mo $+$ lé $\infty$ cu;leausecudnisspoociinet. dCe'ersetburonuésstaemt leibnrten(eoulimdietedilffeumsioounv)e.ment du côté des grandes distances,

— Si $E_{m} < D$ : l'équation $E_{p}(x) = E_{m}$ possède exactement deux solutions $x_{1} < x_{e} < x_{2}$ (la branche
de gauche croît vers $+\infty$, la branche de droite croît vers $D > E_{m}$); le mouvement est confiné à
$[x_{1},x_{2}]$ : c'est un état lié, la molécule oscille.

$E_{m} > D \Rightarrow$ état libre (dissociation) $; E_{m} < D \Rightarrow$ état lié (vibration)
$\square$

**Commentaire du correcteur.** Le point noté ici est la justification du placement de $D$ : le
tracé seul ne vaut rien, il faut avoir calculé $E_{p}(x_{e}) = 0$ et $E_{p}(+\infty) = D$. Erreur classique : marquer
$D$ comme l'ordonnée du minimum (elle vaut zéro) plutôt que comme la hauteur du puits. Second
écueil : oublier que le mouvement reste borné à gauche même dans l'état libre — la molécule ne peut
pas traverser la barrière répulsive de cœur dur, seule la dissociation vers $x \rightarrow +\infty$ est permise.

**I.1.2 — Modèle élastique**

**Question 4**

**Stratégie.** Développement limité à l'ordre 2 de $E_{p}$ autour de $x_{e}$, formule rappelée en annexe.
Les deux premiers termes s'annulent (c'est un minimum) : seul le terme quadratique subsiste, et
tout le calcul se résume à $E_{p}^{\prime\prime}(x_{e})$.

$-\alpha u 2$
**Rédaction.** Posons $u = x - x_{e}$ et $g(u) = D (1 - e )$ . Alors

$g^{\prime}(u) = 2D \bigl(1 - e^{-\alpha u}\bigr)\alpha e^{-\alpha u}, g^{\prime\prime}(u) = 2D\alpha^{2}e^{-2\alpha u} - 2D\alpha^{2} \bigl(1 - e^{-\alpha u}\bigr)e^{-\alpha u}.$

$E_{\frac{1}{2}}($ n $xu-=a)0_{2}f$: $g_{\prime\prime}\left(a0\right)$, $=$ ap $0$ p,l $g$ i $q^{\prime}($ u $0$ é$)$ e $=$ en $0a$ et $=g^{\prime}x^{\prime}(0$,$)$ d $=$ on $2$ n $D$ e $\alpha^{2}$. La formule de l'annexe, $f(x) \simeq f(a)+(x-a)f^{\prime}(a)+$

$e$

$E_{p}(x) \simeq D\alpha^{2} (x - x_{e})^{2}$

$\square$

**Commentaire du correcteur.** Deux voies mènent au résultat : dériver deux fois comme cidessus, ou développer d'abord l'exponentielle, $1 - e^{-\alpha u} \simeq \alpha u - \frac{\alpha^{2}u^{2}}{2}$, puis élever au carré en ne

gardant que le terme d'ordre 2, ce qui redonne $E_{p} \simeq D\alpha^{2}u^{2}$. La seconde est plus rapide mais
demande de la rigueur : il faut développer $1-e^{-\alpha u}$ à l'ordre 2 avant de l'élever au carré, sous peine
de perdre le contrôle de l'erreur. L'erreur la plus fréquente est un facteur 2 sur $g^{\prime\prime}(0)$ : le terme
$-2D\alpha^{2}(1 - e^{-\alpha u})e^{-\alpha u}$ s'annule en $u = 0$, il ne se retranche pas.

**Question 5**

**Stratégie.** Identification terme à terme avec la forme canonique de l'énergie potentielle élastique.
**Rédaction.** En écrivant $D\alpha^{2}(x - x_{e})^{2} = \frac{1}{2}k(x - x_{e})^{2}$, l'identification est immédiate :

$k = 2D\alpha^{2}$

Comme $D > 0$ et $\alpha^{2} > 0$, on a $k > 0$ : **la constante de force est positive**, ce qui était nécessaire
pour que $x_{e}$ soit un minimum (et non un maximum) de $E_{p}$, donc un équilibre stable, en accord avec
la question Q2. $\square$

**Commentaire du correcteur.** Le signe de $k$ n'est pas une question rhétorique : il relie la Q2
(stabilité) à la Q9 (existence d'oscillations). Si $k$ était négatif, $\mu x\ddot = -k(x - x_{e})$ conduirait à des
exponentielles réelles divergentes, donc à un équilibre instable et à aucune fréquence propre.

**Question 6**

**Stratégie.** Deuxième loi de Newton appliquée à $A$ seul, dans le référentiel d'étude supposé
galiléen. La seule force est celle du « ressort » modélisant la liaison; son allongement est $x - x_{e}$ et
elle est portée par $\vec{u}_{x}$.
**Rédaction.** Le système $\{A\}$, de masse $m_{A}$, est soumis à la seule force de rappel exercée par la
liaison (la molécule est isolée, le mouvement est unidimensionnel selon $Ox$). Le ressort équivalent a
pour longueur $x = x_{B} - x_{A} > 0$ et pour longueur à vide $x_{e}$ ; son allongement est donc $x - x_{e}$.
Si $x > x_{e}$ (ressort étiré), il tire $A$ vers $B$, c'est-à-dire vers les $x$ croissants : la force sur $A$ vaut
$+k(x - x_{e})\vec{u}_{x}$ (et $-k(x - x_{e})\vec{u}_{x}$ si $x < x_{e}$, la formule couvrant les deux cas). La deuxième loi de
Newton projetée sur $\vec{u}_{x}$ donne la **relation (1)** :

$m_{A} x\ddot_{A} = k (x - x_{e})$

$\square$

**Commentaire du correcteur.** Tout se joue sur le signe, et le signe se joue sur l'orientation
de l'axe : avec la figure 2, $A$ est à gauche de $B$, donc un ressort étiré tire $A$ vers la droite, dans le
sens $+\vec{u}_{x}$. Écrire $m_{A}x\ddot_{A} = -k(x - x_{e})$ est l'erreur la plus courante — elle se propage jusqu'à la Q8
et conduit à $\mu x\ddot = +k(x - x_{e})$, incompatible avec des oscillations. Le réflexe de contrôle : la somme
$m_{A}x\ddot_{A} + m_{B}x\ddot_{B}$ doit être nulle (la molécule est isolée, son centre de masse n'accélère pas) — ce qui
impose des signes opposés en Q6 et Q7.

**Question 7**

**Stratégie.** Même raisonnement pour $B$, avec le principe des actions réciproques : la force est
opposée.
**Rédaction.** Le ressort étiré ( $x > x_{e}$) tire $B$ vers $A$, donc vers les $x$ décroissants. La deuxième
loi de Newton appliquée à $\{B\}$ et projetée sur $\vec{u}_{x}$ donne la **relation (2)** :

$m_{B} x\ddot_{B} = -k (x - x_{e})$

$\square$

**Commentaire du correcteur.** On peut aussi l'obtenir sans refaire de bilan, par la troisième
loi de Newton : les forces intérieures à la molécule sont opposées, donc $m_{B}x\ddot_{B} = -m_{A}x\ddot_{A}$. Le dire
explicitement est valorisé, à condition de ne pas confondre « forces opposées » et « accélérations
opposées » — ce sont les quantités de mouvement qui se compensent, pas les accélérations, sauf si
$m_{A} = m_{B}$.

**Question 8**

**Stratégie.** La variable demandée est $x = x_{B} - x_{A}$ : on divise chaque relation par la masse
correspondante avant de soustraire, ce qui fait apparaître naturellement $1/m_{A} + 1/m_{B}$, donc la
masse réduite.
**Rédaction.** Des relations (1) et (2) :

$x\ddot_{A} = \frac{k}{m_{A}}(x - x_{e}), x\ddot_{B} = -\frac{k}{m_{B}}(x - x_{e}).$

Comme $x = x_{B} - x_{A}$, on a $x\ddot = x\ddot_{B} - x\ddot_{A}$, d'où

$x\ddot = -k(x - x_{e})\bigl(\frac{1}{m_{A}} + \frac{1}{m_{B}}\bigr) = -\frac{k}{\mu}(x - x_{e})$ en posant $\frac{1}{\mu} = \frac{1}{m_{A}} + \frac{1}{m_{B}}.$

En multipliant par $\mu$ et en réordonnant :

$\mu x\ddot + k x = k x_{e}$ avec $\mu = \frac{m_{A} m_{B}}{m_{A} + m_{B}}$

$\square$

**Commentaire du correcteur.** La question porte un résultat imposé : c'est le passage « diviser
par les masses puis soustraire » qui est noté, pas la formule finale. Piège d'homogénéité : $1/\mu =$
$1$ (a$/$ t $m$ o $m^{A}$ e $+$ lo $1$ u$/$ r $md^{B}$ imdmoonbniele $\mu$) a $=$ lor $m$ s $\mu^{A}m\rightarrow^{B}m/(_{A}m,^{A}$ ce $+$ q $m$ u $i^{B}$ e$)$ s,t ebtiennolne $m$ c $o^{A}$ mp $+$ or $m$ t $e^{B}$ m;ecnotnattrtôelnedrua.pide, si $m^{B} \rightarrow \infty$

**Question 9**

**Stratégie.** L'équation de la Q8 est celle d'un oscillateur harmonique de position d'équilibre $x_{e}$.
Le changement de variable $X = x - x_{e}$ la met sous forme canonique.
**Rédaction.** Posons $X = x - x_{e}$ ; comme $x_{e}$ est constante, $\ddot{X} = x\ddot$ et l'équation devient

$2 \surd$
$\mu\ddot{X} + kX = 0 \Leftarrow\Rightarrow \ddot{X} + \omega_{0}X = 0, \omega_{0} = \frac{k}{\mu}.$

Comme $k > 0$ (Q5) et $\mu > 0$, $\omega_{0}$ est bien réelle : les solutions sont sinusoïdales de pulsation $\omega_{0}$, donc
de fréquence
$\surd$
$f0 = \frac{\omega_{0}}{2\pi} = \frac{1}{2\pi} \frac{k}{\mu}$

$\square$

**Commentaire du correcteur.** Confusion classique entre pulsation et fréquence : l'énoncé demande $f_{0}$, pas $\omega_{0}$, donc le facteur $1/2\pi$ est indispensable. Il est utile de remarquer que $x_{e}$ a disparu :
la fréquence de vibration ne dépend pas de la longueur de la liaison, seulement de sa raideur et des
masses.

**Question 10**

**Stratégie.** Chaîner deux relations : $\lambda_{0} = c/f_{0}$ dans le vide, puis l'expression de $f_{0}$ obtenue en
Q9.
**Rédaction.** L'onde est monochromatique de fréquence $f_{0}$ et se propage dans le vide à la célérité
$c$, donc $\lambda_{0} = c/f_{0}$ et
$\sigma_{0} = \frac{1}{\lambda_{0}} = \frac{f_{0}}{c}$

En reportant $f_{0}$ de la question Q9 :
$\surd$
$\sigma0 = \frac{1}{2\pi c} \frac{k}{\mu}$

$\square$

**Commentaire du correcteur.** Le nombre d'onde $\sigma_{0}$ s'exprime en $m^{-1}$ dans le SI, mais les
spectroscopistes l'expriment en c $m^{-1}$ (cf. les valeurs de la Q14) : un facteur 100 sépare les deux,
et c'est là que se perdent les applications numériques de spectroscopie. Ne pas confondre non plus
$\sigma_{0} = 1/\lambda_{0}$ avec le vecteur d'onde $k = 2\pi/\lambda_{0}$ : le facteur $2\pi$ n'y est pas.

**I.1.3 — Validité de la loi de Hooke sur la multiplicité de la liaison**

**Question 11**

**Stratégie.** Deux ressorts en parallèle subissent le même allongement (leurs extrémités sont
solidaires) et leurs forces s'ajoutent : c'est la définition même de l'association en parallèle. On
identifie la force totale à celle d'un ressort unique de même longueur à vide.
**Rédaction.** Les deux ressorts ont la même longueur à vide $x_{e}$ et sont fixés d'un côté au support,
de l'autre au même point matériel : à chaque instant, ils ont donc la même longueur $\ell$, donc le même
allongement $\ell - x_{e}$.

$k$

$O x$
$\mu$

$k$

**Figure 2** – Masse $\mu$ reliée au support par deux ressorts identiques $(k,x_{e})$ en parallèle : les deux
ressorts subissent le même allongement, leurs forces de rappel s'ajoutent.

La force totale exercée sur le point matériel est la somme des deux forces de rappel :

$F\vec = F\vec_{1} + F\vec_{2} = -k(\ell - x_{e})\vec{u}_{x} - k(\ell - x_{e})\vec{u}_{x} = -2k(\ell - x_{e})\vec{u}_{x}.$

C'est exactement la force d'un ressort unique de longueur à vide $x_{e}$ et de raideur

$k_{eq} = 2k$

$\square$

**Commentaire du correcteur.** L'erreur à ne pas commettre est d'appliquer la loi des associations en série ( $1/k_{eq} = 1/k_{1} +1/k_{2}$, soit $k_{eq} = k/2$) : ici les ressorts partagent leurs deux extrémités,
ils sont en parallèle, et les raideurs s'ajoutent. Le contrôle physique est immédiat : mettre deux
ressorts côte à côte rend le système plus raide, donc $k_{eq} > k$. La justification attendue tient en une
phrase — même allongement, forces additives — mais elle doit y être : c'est un « établir ».

**Question 12**

**Rédaction.** Le raisonnement se transpose sans changement à trois ressorts identiques partageant
les mêmes extrémités :
$k_{eq} = 3k$

et, plus généralement, $k_{eq} = pk$ pour $p$ ressorts identiques en parallèle. $\square$

**Commentaire du correcteur.** L'énoncé écrit « sans démonstration » : une ligne suffit, il ne
faut surtout pas y consacrer plus. Le seul risque est d'oublier de répondre.

**Question 13**

ne c **S** h **t** a **r** n **a** g **t** e **é** p **g** a **ie** s**.**:Ocen sroenptrelnesdmleêrméseusldtaetuxdeatlaomQe1s0. en y substituant $k \rightarrow k_{eq}$. La masse réduite $\mu$, elle,

**Rédaction.** Le modèle remplace la liaison de multiplicité $p$ par un ressort unique de raideur
$\surd$
$k_{eq} = pk$, sans modifier les masses. La formule de la Q10 donne donc $\sigma_{0} = \frac{1}{2\pi c} \frac{k_{eq}}{\mu}$, soit :

**a) Double liaison** ( $k_{eq} = 2k$) :

$(_{2)} \sqrt{2}\surd (_{1)}$
$\sigma_{0} = \frac{1}{2\pi c} \frac{2k}{\mu} = \sigma_{0}$

**b) Triple liaison** ( $k_{eq} = 3k$) :

$(_{3)} \sqrt{3}\surd (_{1)}$
$\sigma_{0} = \frac{1}{2\pi c} \frac{3k}{\mu} = \sigma_{0}$

**Conclusion.** À masses égales, le nombre d'onde d'absorption croît comme la racine carrée de la
multiplicité de la liaison :
$(_{1)} (_{2)} (_{3)} \sqrt{2} \sqrt{3}$
$\sigma_{0} : \sigma_{0} : \sigma_{0} = 1 : : \simeq 1 : 1,4 : 1,7.$

Le modèle prédit donc, entre deux mêmes atomes, un déplacement vers les grands nombres d'onde
quand la liaison se renforce, sans jamais atteindre un facteur 2 : une triple liaison n'absorbe pas à
trois fois le nombre d'onde d'une simple, mais à environ 1,7 fois. $\square$

**Commentaire du co** $\surd$ **r cte** $\surd$ **u .** La conclusion demandée est le cœur de la question : elle doit être
$\frac{re}{2} \frac{r}{3}$
quantitative (les facteurs et ), pas seulement qualitative (« $\sigma_{0}$ augmente»). Erreur fréquente :
croire que $\mu$ change avec la multiplicité — la masse réduite ne dépend que des deux atomes, et c'est
précisément ce qui rend la comparaison de la Q14 possible.

**Question 14**

**Stratégie.** Les trois liaisons proposées joignent les mêmes atomes, C et N : la masse réduite $\mu$
et la raideur élémentaire $k$ sont communes aux trois. Seule la multiplicité change, $\surd$ d nc l $\surd$' dre des
$\frac{o}{2} \frac{or}{3}$
nombres d'onde est celui des multiplicités, et les rapports doivent être proches de et .
**Rédaction.** Les trois liaisons de l'énoncé sont, dans l'ordre où elles sont dessinées, $C - N$
(simple), $C \equiv N$ (triple) et $C = N$ (double). D'après la Q13, à $\mu$ et $k$ fixés, $\sigma_{0}$ est une fonction
croissante de la multiplicité, donc

$\sigma_{0}(C - N) < \sigma_{0}(C = N) < \sigma_{0}(C \equiv N).$

En classant les trois valeurs fournies dans l'ordre croissant, $1300 < 1650 < 2200$ c $m^{-1}$, l'attribution
est forcée :

$\sigma_{0}(C - N) = 1300$ c $m^{-1}, \sigma_{0}(C = N) = 1650$ c $m^{-1}, \sigma_{0}(C \equiv N) = 2200$ c $m^{-1}$

**Vérification quantitative du modèle.** Les rapports mesurés valent
$\sqrt{3}\surd$
$\frac{1650}{1300} = 1,27 ($ théorie $2 \simeq 1,41), \frac{2200}{1300} = 1,69 ($ théorie $\simeq 1,73).$

L'accord est excellent pour la triple liaison (écart de 2 %) et honorable pour la double (écart de
10 %) : le modèle des ressorts en parallèle rend bien compte de l'ordre de grandeur et de l'ordre
relatif, sans être quantitativement exact — la raideur d'une liaison double n'est pas rigoureusement
le double de celle d'une simple. $\square$

$\sqrt{3}$
$\frac{mesuré \times1,69 – modèle \simeq 1,73}{- N C=N C \equiv}$
$C N$

1 300 1 650 2 200 $\sigma0$ (c $m^{-1}$)

**Figure 3** – Attribution des trois bandes d'absorption. Le nombre d'onde croît avec la multiplicité
$\surd$
de la liaison C–N, conformément à la loi $\sigma_{0} \propto p$.

**Commentaire du correcteur.** Il faut regarder les schémas de l'énoncé : les trois liaisons y sont
dessinées dans l'ordre simple, triple, double — et non simple, double, triple. Recopier l'ordre des
valeurs sans lire les traits de liaison conduit à une attribution fausse. L'énoncé demande de justifier :
invoquer la Q13 et le caractère cro $\surd$ is nt $\surd$ d $\sigma_{0}$ avec la multiplicité, à $\mu$ constante, est le minimum;
$\frac{sa}{2} \frac{e}{3}$
comparer les rapports aux valeurs et est ce qui distingue une bonne copie. Enfin, on n'a pas
besoin de connaître les valeurs de $k$ ni de $\mu$ : seul l'ordre compte.

**I.2 — Le modèle quantique**

**Question 15**

**Stratégie.** Il s'agit d'une séparation des variables : on injecte la forme stationnaire proposée
dans l'équation de Schrödinger, on dérive une fois en temps, deux fois en espace, puis on simplifie
par le facteur de phase, qui ne s'annule jamais.
**Rédaction.** Posons $\psi(x,t) = \varphi(x)e^{-i\frac{E}{\hslash}t}$. Les dérivées partielles se calculent en traitant $\varphi$ et
l'exponentielle séparément :

$\frac{\partial\psi}{\partial t} = - \frac{iE}{\hslash} \varphi(x)e^{-i\frac{E}{\hslash}t}, \frac{\partial^{2}\psi}{\partial x^{2}} = \frac{d^{2}\varphi}{dx^{2}}(x)e^{-i\frac{E}{\hslash}t}.$

L'équation de Schrödinger devient

$i\hslash\bigl(-\frac{iE}{\hslash}\bigr)\varphi e^{-i\frac{E}{\hslash}t} = -\frac{\hslash^{2}}{2\mu} \frac{d^{2}\varphi}{dx^{2}}e^{-i\frac{E}{\hslash}t} + \frac{1}{2}\mu\omega_{0}^{2}x^{2} \varphi e^{-i\frac{E}{\hslash}t}.$

Le facteur $e^{-iEt/\hslash}$ est de module 1, donc non nul pour tout $t$ : on peut simplifier par lui. Comme
$i \times (-i) = 1$, il reste l'équation indépendante du temps

$E \varphi = -\frac{\hslash^{2}}{2\mu} \frac{d^{2}\varphi}{dx^{2}} + \frac{1}{2}\mu\omega_{0}^{2}x^{2}\varphi.$

En multipliant par $-\frac{2\mu}{\hslash^{2}}$ et en regroupant :

$\frac{d^{2}\varphi}{dx^{2}} + \frac{2\mu}{\hslash^{2}} \bigl(E - \frac{1}{2}\mu\omega_{0}^{2}x^{2}\bigr)\varphi = 0,$

soit, en factorisant le $\frac{1}{2}$ :
$\frac{d^{2}\varphi(x)}{dx^{2}} + \frac{\mu}{\hslash^{2}} \bigl(2E - \mu\omega_{0}^{2}x^{2}\bigr)\varphi(x) = 0$

$\square$

**Commentaire du correcteur.** Le calcul est court mais la justification de la simplification par
$e^{-iEt/\hslash}$ doit y figurer : c'est elle qui fait passer d'une équation aux dérivées partielles à une équation
différentielle ordinaire, et c'est ce que signifie « état stationnaire ». Erreur de signe la plus fréquente :
oublier que $i\hslash \times (-iE/\hslash) = +E$ et non $-E$. On notera enfin que $\psi$ dépend du temps mais que la
densité de probabilité $\vert\psi\vert^{2} = \vert\varphi\vert^{2}$ n'en dépend pas — d'où le nom d'état stationnaire.

**Question 16**

**Stratégie.** Application directe de la formule de Taylor de l'annexe, en $a = x$, pour les deux
points voisins $x + dx$ et $x - dx$.
**Rédaction.** La formule de l'annexe, $f(y) \simeq f(a) + (y - a)f^{\prime}(a) + \frac{1}{2}(y - a)^{2}f^{\prime\prime}(a)$, appliquée à
$\varphi$ autour de $a = x$ avec successivement $y = x + dx$ (donc $y - a = +dx$) puis $y = x - dx$ (donc
$y - a = -dx$) :
$\varphi(x + dx) \simeq \varphi(x) + dx\varphi^{\prime}(x) + \frac{dx^{2}}{2}\varphi^{\prime\prime}(x)$

$\varphi(x - dx) \simeq \varphi(x) - dx\varphi^{\prime}(x) + \frac{dx^{2}}{2}\varphi^{\prime\prime}(x)$

$\square$

**Remarque.** L'énoncé écrit « au second ordre par rapport à $x$ »; il faut lire « au second ordre en
$dx$ », $dx$ étant la petite quantité du développement. On le signale et on poursuit.

**Commentaire du correcteur.** La seule difficulté est le signe du terme d'ordre 1 dans le second
développement : $(-dx)^{2} = +dx^{2}$, donc le terme quadratique garde le même signe dans les deux
formules — c'est précisément ce qui permet de l'éliminer par soustraction (dérivée première) ou de
le conserver par addition (dérivée seconde, ici).

**Question 17**

**Stratégie.** Additionner les deux développements de la Q16 : le terme en $\varphi^{\prime}$ disparaît, ce qui isole
$\varphi^{\prime\prime}$.
**Rédaction.** En sommant membre à membre les deux relations de la Q16, les termes $\pm dx\varphi^{\prime}(x)$
se compensent :
$\varphi(x + dx) + \varphi(x - dx) \simeq 2\varphi(x) + dx^{2} \varphi^{\prime\prime}(x).$

En isolant la dérivée seconde :

$\frac{d^{2}\varphi(x)}{dx^{2}} \simeq \frac{\varphi(x + dx) + \varphi(x - dx) - 2\varphi(x)}{dx^{2}}$

$\square$

$\varphi_{i}$

$\varphi_{i+1}$
$\varphi_{i-1}$

$x_{i} x x_{+1} x$
$\frac{-1}{dx}\frac{i i}{dx}$

**Figure 4** – Schéma à trois points de la dérivée seconde : $\varphi^{\prime\prime}(x_{i})$ est estimée à partir des seules
valeurs $\varphi_{i-1}$, $\varphi_{i}$ et $\varphi_{i+1}$, régulièrement espacées de $dx$.

**Commentaire du correcteur.** Il faut donner le résultat en fonction des trois valeurs demandées
— écrire $\varphi^{\prime\prime} = (\varphi(x+dx)-2\varphi(x)+\varphi(x-dx))/dx^{2}$ avec un $dx$ au lieu de $dx^{2}$ au dénominateur est
l'erreur classique; le contrôle d'homogénéité (une dérivée seconde est une grandeur divisée par une
longueur au carré) la détecte immédiatement.

**Question 18**

**Rédaction.** Les points $x_{i}$ étant régulièrement espacés de $dx$, on a $x_{i\pm1} = x_{i} \pm dx$, donc $\varphi(x_{i} +$
$dx) = \varphi_{i+1}$ et $\varphi(x_{i} - dx) = \varphi_{i-1}$. La relation de la Q17, écrite au point $x_{i}$, devient

$\frac{d^{2}\varphi}{dx^{2}}\vert_{x_{i}} = \frac{\varphi_{i+1} + \varphi_{i-1} - 2\varphi_{i}}{dx^{2}}$

$\square$

**Commentaire du correcteur.** Simple réécriture, à ne pas négliger : c'est elle qui transforme
une équation différentielle en une relation de récurrence entre trois termes consécutifs, donc en un
algorithme. Une ligne suffit.

**Question 19**

**Stratégie.** Égaler les deux expressions de $\varphi^{\prime\prime}$ : celle que fournit l'équation de Schrödinger (Q15)
et celle que fournit la discrétisation (Q18), puis isoler $\varphi_{i+1}$. La seule subtilité de mise en forme est de
faire apparaître le regroupement $\frac{1}{2}\mu\omega_{0}x_{i}^{2}-\hslash(v+ \frac{1}{2})$ imposé par l'énoncé, ce qui suppose de remplacer
$E$ par $\hslash\omega_{0}(v + \frac{1}{2})$ et de factoriser $\omega_{0}$.

**Rédaction.** L'équation de la Q15, écrite au point $x_{i}$, donne
$\frac{d^{2}\varphi}{dx^{2}}\vert_{x_{i}} = -\frac{\mu}{\hslash^{2}} \bigl(2E - \mu\omega_{0}^{2}x_{i}^{2}\bigr)\varphi_{i} = \frac{\mu}{\hslash^{2}} \bigl(\mu\omega_{0}^{2}x_{i}^{2} - 2E\bigr)\varphi_{i}.$

En y injectant l'expression discrétisée de la Q18 :
$\frac{\varphi_{i+1} + \varphi_{i-1} - 2\varphi_{i}}{dx^{2}} = \frac{\mu}{\hslash^{2}} \bigl(\mu\omega_{0}^{2}x_{i}^{2} - 2E\bigr)\varphi_{i},$

d'où, en isolant $\varphi_{i+1}$, $\bigl( \bigr)$
$\varphi_{i+1} = 2 + \frac{\mu dx^{2}}{\hslash^{2}} \bigl(\mu\omega_{0}^{2}x_{i}^{2} - 2E\bigr) \varphi_{i} - \varphi_{i-1}.$

Lin'téénreierguiree e:st quantifiée : $E = \hslash\omega_{0} \bigl(v + \frac{1}{2}\bigr)$. On remplace et on factorise $2\omega_{0}$ dans la parenthèse

$\mu\omega_{0}^{2}x_{i}^{2} - 2\hslash\omega_{0} \bigl(v + \frac{1}{2}\bigr) = 2\omega_{0} \bigl(\frac{1}{2}\mu\omega_{0}x_{i}^{2} - \hslash\bigl(v + \frac{1}{2}\bigr)\bigr).$

En reportant :

$\varphi_{i+1} = \bigl(2 + \frac{2\mu\omega_{0}}{\hslash^{2}} dx^{2} \bigl(\frac{1}{2} \mu\omega_{0}x_{i}^{2} - \hslash\bigl(v + \frac{1}{2}\bigr)\bigr)\bigr)\varphi_{i} - \varphi_{i-1}$

qui est bien la relation demandée. $\square$

**Commentaire du correcteur.** Résultat imposé : c'est le chemin qui compte, et le chemin
comporte deux étapes distinctes qu'il faut afficher — l'élimination de $\varphi^{\prime\prime}$ entre Q15 et Q18, puis la
substitution $E = \hslash\omega_{0}(v + \frac{1}{2})$ suivie de la factorisation par $2\omega_{0}$. Sauter la seconde et « annoncer » le
résultat ne vaut rien. Contrôle d'homogénéité utile : $\frac{1}{2}\mu\omega_{0}x^{2}$ et $\hslash(v+ \frac{1}{2})$ sont tous deux homogènes à
une action (J $\cdot$ s), et $\mu\omega_{0}dx^{2}/\hslash^{2}$ à l'inverse d'une action — la parenthèse est donc bien sans dimension,
comme le 2 qui la précède.

**Question 20**

**Stratégie.** $L$ est défini comme l'abscisse du point où le niveau $v = 5$ coupe la parabole $V (x)$ :
c'est le point de rebroussement classique de ce niveau, là où toute l'énergie est potentielle. On écrit
$V (L) = E_{v=5}$ et on résout.
**Rédaction.** Par définition de $L$ (figure 5) :

$V (L) = \frac{1}{2}\mu\omega_{0}^{2}L^{2} = \hslash\omega_{0} \bigl(5 + \frac{1}{2}\bigr) = \frac{11}{2}\hslash\omega_{0} =\Rightarrow L^{2} = \frac{11\hslash}{\mu\omega_{0}}, L = \surd\frac{11\hslash}{\mu\omega_{0}}.$

D'où l' `instruction 1.1` :
```
# equivaut a np.sqrt(11*hbar/(mu*omega0))
L = np.sqrt(2*hbar*omega0*(5+1/2)/(mu*omega0**2))
```
Numériquement, $L = 11 \times 1,05 \cdot 10 /(10 \times 10 ) = \surd \simeq 3,4 \cdot 10$ m, soit une
$\sqrt{1,155 \cdot 10^{-19}}_{-34 -28 14} -_{10}$
amplitude de vibration de l'ordre de l'ångström — cohérent avec une distance internucléaire. $\square$

**Commentaire du correcteur.** Deux pièges. D'abord la numérotation : la figure 5 étiquette
ses niveaux $E_{1}$ à $E_{5}$ alors que le nombre quantique $v$ part de zéro; c'est le texte qui fait foi, il
impose $v = 5$, don $\frac{11}{2}\hslash\omega_{0}$ — lire « le cinquième niveau au-dessus du fondamental », soit $v = 4$,
$\frac{c E =}{9\hslash/\mu\omega_{0}}$
donnerait $L = \surd$ et une erreur de 10 % sur $L$. Ensuite l'énergie de point zéro : oublier le
$\frac{1}{2}$ de $(v + \frac{1}{2})$ est l'erreur la plus fréquente. Enfin, la racine carrée doit être écrite avec la fonction
`np.sqrt` donnée en annexe, et non avec un exposant `**0.5` improvisé.

**Question 21**

**Rédaction.** L'annexe fournit exactement l'outil : `np.linspace(start,stop,N_points)` renvoie
`N_points` valeurs régulièrement espacées entre `start` et `stop`. D'où l' `instruction 1.2` :

`X = np.linspace(-L, L, N)`

$\square$

**Commentaire du correcteur.** Deux erreurs à éviter : écrire `np.linspace(-L,L)` sans le troisième argument (le nombre de points est imposé, $N = 10000$), et confondre avec np.zeros(N), qui
crée un tableau nul et non une subdivision. On remarquera que `linspace` inclut les deux bornes : le
tableau contient bien $x_{0} = -L$ et $x_{N-1} = +L$.

**Question 22**

**Rédaction.** Les points étant régulièrement espacés, le pas est l'écart entre deux éléments consécutifs quelconques du tableau $X$ ; l' instruction 1.3 est donc :

`dx = X[1] - X[0]`

$\square$

**Commentaire du correcteur.** L'énoncé impose de calculer $dx$ « à partir du vecteur $X$ » :
la réponse `dx = 2*L/N` ne répond donc pas à la question, et elle est en outre fausse — `linspace`
produit $N$ points, donc $N -1$ intervalles, et le pas vaut $2L/(N -1)$. C'est un écart relatif de $10^{-4}$ ici,
sans conséquence numérique, mais l'erreur de raisonnement (confondre nombre de points et nombre
d'intervalles) est classique et se paie plus cher en Q24.

**Question 23**

**Stratégie.** Trois étapes imposées par l'énoncé : créer le tableau, le remplir de zéros, puis appliquer
la récurrence de la Q19 avec les deux conditions initiales $\varphi_{0} = 0$ et $\varphi_{1} = 1$. La récurrence est à deux
termes : elle démarre en $i = 1$ (car elle utilise $\varphi_{i-1}$) et s'arrête en $i = N - 2$ (car elle calcule $\varphi_{i+1}$).

**Rédaction.** `instructions 2` :
```
phi = np.zeros(N) # tableau rempli de 0 : phi[0] = 0 est acquis
phi[1] = 1 # choix arbitraire impose par l'enonce
for i in range(1, N-1):
c = 2 + 2*mu*omega0/hbar**2*dx**2*(0.5*mu*omega0*X[i]**2 - hbar*(v+1/2))
phi[i+1] = c*phi[i] - phi[i-1]
```
$\square$

**Commentaire du correcteur.** Trois points de vigilance. (i) Les bornes de la boucle :
`range(1,N-1)` parcourt $i = 1,...,N - 2$, donc remplit $\varphi_{2}$ à $\varphi_{N-1}$ — partir de `i=0` provoquerait
un accès à `phi[-1]`, qui en Python ne lève pas d'erreur mais désigne silencieusement le dernier
élément du tableau : le bug est invisible. (ii) L'initialisation `phi[0]=0` est déjà assurée par `np.zeros`,
la mentionner est correct mais pas nécessaire. (iii) La variable `v` est l'argument de la fonction
`fonction_onde`, elle est donc disponible dans le corps; en revanche `X`, `dx`, `mu`, `omega0` et `hbar` sont
des variables globales, ce qui est acceptable dans le cadre du programme fourni.
Une exécution de ce code avec les valeurs de l'énoncé redonne bien les allures de la figure 7 :
$\varphi_{0}$ sans zéro (une bosse), $\varphi_{1}$ avec un zéro, $\varphi_{2}$ avec deux zéros, d'amplitude maximale de l'ordre de
$7 \cdot 10^{4} m^{-1/2}$ sur $[-L,L]$ avec $L \simeq 3,4 \cdot 10^{-10}$ m.

$\varphi_{v}(x) v = 0$
$v = 1$
$v = 2$

$x$
$-3 -2 -1 1 2 3$

**Figure 5** – Allure des trois premières fonctions e spatiales normalisées de l'oscillateur har-
$\frac{d'ond}{\hslash/\mu\omega_{0}}$
monique (échelle en $x$ réduite, $x$ en unités de $\surd$ ) : $\varphi_{v}$ possède exactement $v$ zéros. C'est la
figure 7 de l'énoncé que le programme doit reproduire.

**Question 24**

**Stratégie.** La méthode des rectangles à gauche approche $\int_{a}^{b} f$ par $\sum_{i}(x_{i+1} -x_{i})f(x_{i})$. Ici le pas
est constant et vaut $dx$, la fonction à intégrer est $\varphi^{2}$, et la somme porte sur les $N - 1$ intervalles
$[x_{i},x_{i+1}]$, donc sur les indices $i = 0,...,N - 2$ : le dernier point du tableau n'intervient pas.

**Rédaction.** `instruction 3.1` :
```
norm = np.sum(phi[:-1]**2) * dx
```
soit, si l'on préfère la version explicite en plusieurs lignes :

`norm = 0`
`for i in range(N-1):`
`norm = norm + phi[i]**2 * dx`

$\square$

**Commentaire du correcteur.** Le point sanctionné est l'indice terminal : la méthode des
rectangles à gauche utilise $f(x_{i})$ sur $[x_{i},x_{i+1}]$, donc les points $x_{0}$ à $x_{N-2}$ ; écrire `np.sum(phi**2)*dx`
ajoute un rectangle de trop et déborde de l'intervalle $[-L,L]$. L'écart numérique est ici négligeable,
mais la faute de méthode est visible. Autre erreur : oublier d'élever au carré (on normalise $\int \varphi^{2}$, pas
$\int \varphi$), ou multiplier par $dx$ à l'intérieur et à l'extérieur de la somme.

**Question 25**

**Rédaction.** `instruction 3.2` :

`phi = phi / np.sqrt(norm)`

$\square$

**Commentaire du correcteur.** L'opération est vectorielle : `numpy` divise chaque élément du
tableau par le scalaire, aucune boucle n'est nécessaire. Après cette division, $\int_{-L}^{L} \varphi^{2}dx = 1$ : la
$\surd$
particule est certaine de se trouver dans $[-L,L]$. Attention à diviser par norm et non par `norm` —
c'est $\varphi^{2}$, pas $\varphi$, dont l'intégrale doit valoir 1.

**Question 26**

**Rédaction.** `instructions 4` : on appelle la fonction pour les trois valeurs de $v$ demandées et
on superpose les trois tracés avant un unique `show`.

`for v in [0, 1, 2]:`
`plt.plot(X, fonction_onde(v))`
`plt.show()`

$\square$

**Commentaire du correcteur.** Deux détails décident de la validité du code. D'abord,
`plt.show()` doit être hors de la boucle : à l'intérieur, on obtiendrait trois fenêtres successives
et non « un seul graphique » comme l'exige l'énoncé. Ensuite, `plt.plot` attend deux tableaux
de même longueur : `X` (les abscisses) et le tableau renvoyé par `fonction_onde` (les ordonnées) — tracer plt.plot(phi) seul mettrait les indices en abscisse. Ajouter plt.xlabel('x'),
`plt.ylabel('phi(x)')` et `plt.legend()` n'est pas exigé mais correspond à la figure 7, qui porte
des axes légendés.

**I.3 — Le modèle ondulatoire : absorption d'une onde par une solution chimique**

**Question 27**

**Stratégie.** Méthode standard d'obtention d'une équation de propagation : prendre le rotationnel
de l'équation de Maxwell–Faraday, utiliser l'identité vectorielle rappelée en annexe, puis injecter
Maxwell–Ampère. La nullité de $div E\vec$ est donnée par l'énoncé : il faut s'en servir, pas l'admettre
implicitement.
**Rédaction.** On part de $-r\rightarrow ot(E\vec ) = -\partial\frac{B\vec}{\partial t}$ et on prend le rotationnel des deux membres. Le membre

de gauche se transforme par l'identité de l'annexe :
$-r\rightarrow ot\Bigl(-r\rightarrow ot(E\vec )\Bigr) = -g-ra\rightarrow d\Bigl(div E\vec \Bigr) - \Delta E\vec = -\Delta E\vec ,$

puisque $div \frac{E\vec}{nt} = 0$ dans le milieu (première équation donnée). Le membre de droite s'obtient en
intervertissa les dérivations spatiale et temporelle — licite car les champs sont supposés de classe
$\mathcal{C}^{2}$ — puis en utilisant Maxwell–Ampère :

$-r\rightarrow ot\Bigl(-\partial\frac{B\vec}{\partial t}\Bigr) = -\frac{\partial}{\partial t}-r\rightarrow ot(B\vec ) = -\frac{\partial}{\partial t} \Bigl(\epsilon\mu_{0}\partial\frac{E\vec}{\partial t}\Bigr) = -\epsilon\mu_{0}\frac{\partial^{2}}{\partial}\frac{E\vec}{t^{2}},$

$\epsilon$ et $\mu_{0}$ étant des constantes. En égalant :

$\Delta E\vec - \epsilon\mu_{0} \frac{\partial^{2}}{\partial}\frac{E\vec}{t^{2}} = \vec0$

$\square$

**Remarque.** Cette équation ressemble à l'équation de d'Alembert, mais $\frac{\epsilon}{a}$ est complexe : elle n'a
de sens qu'en notation complexe et, comme on va le voir, elle ne décrit p s une propagation sans
déformation. C'est précisément ce que traduit la partie imaginaire $\epsilon_{i}$, responsable de l'absorption.
$0$ d.irSe **C** eqc **o** uo **m**'nild **m** esp **e** to **n** ni **t** nu **a** tl **i**: **r**: **e** ll'ea **d** ns **u** nige **c** nx **o** ee **r**. **r** dD **e** o **c** ne **t** un **e** xe **u** ls **r**'ii**.** dgLnenaestfiat«éutcmeooqmiunpislcèo»teû,ateiplplfeaaprualtuisdssoeennsctt dj(u'lo'suutinbfiledierarsnalsedtli'esirdpmeanertit$-g$ iti$-r$ oé $a\rightarrow$ n, $d$ l $($ p' $d$ aa $i$ ur $v$ t $d$ r $E\vec$ e $iv)_{\frac{E\vec}{da}}$ sann $=$ ss

Maxwell–Faraday) et se compensent; une erreur ici donne une équation à solutions exponentielles
réelles, sans propagation.

**Question 28**

**Stratégie.** On substitue la forme d'onde plane proposée dans l'équation de propagation. En
notation complexe, $\partial/\partial t \rightarrow j\omega_{j}e_{(}t_{\omega t}\partial_{-}/_{k}\partial_{x)}x \rightarrow -jk$, donc $\Delta \rightarrow -k^{2}$.
**Rédaction.** Pour $E\vec = E_{0}e \vec{u}_{y}$, qui ne dépend que de $x$ :

$\Delta E\vec = \frac{\partial^{2}}{\partial}\frac{E\vec}{x^{2}} = (-jk)^{2}E\vec = -k^{2}E\vec , \frac{\partial^{2}}{\partial}\frac{E\vec}{t^{2}} = (j\omega)^{2}E\vec = -\omega^{2}E\vec .$

dL''aémqupaltitioundedneolnanQul2le7 :devient $\bigl(-k^{2} + \epsilon\mu_{0}\omega^{2}\bigr)E\vec = \vec0$. Cette égalité devant valoir pour une onde

$k^{2} = \epsilon\mu_{0} \omega^{2} = \mu_{0} \omega^{2} (\epsilon_{r} - j\epsilon_{i})$
$\square$
**Commentaire du correcteur.** Il faut préciser que l'on divise par $\frac{E\vec}{,} /= \vec0$ (sinon la relation
de dispersion n'a pas lieu d'être). Attention à la convention de l'énoncé $e^{j(\omega t-kx)}$ avec $j^{2} = -1$
(convention des électriciens) : avec la convention des physiciens $e^{i(kx-\omega t)}$, la permittivité s'écrirait
$\epsilon_{r} + i\epsilon_{i}$. Suivre la convention de l'énoncé est impératif, sous peine d'obtenir une onde qui s'amplifie
en se propageant.

**Question 29**
$\sqrt{1 + u}$
**Stratégie.** Développement limité à l'ordre 1 de la racine carrée pour $\epsilon_{i}/\epsilon_{r} \ll 1$ : $\simeq$
$1 + u/2$. Le choix de la détermination de la racine (deux racines opposées) se fait par un argument
physique : l'onde se propage vers les $x$ croissants et doit s'atténuer, pas s'amplifier.
**Rédaction.** Factorisons $\epsilon_{r}$ dans la relation de dispersion :

$k^{2} = \mu_{0}\omega^{2}\epsilon_{r} \bigl(1 - j\frac{\epsilon_{i}}{\epsilon_{r}}\bigr).$

$\sqrt{1 + u}$
Comme $0 < \epsilon_{i} \ll \epsilon_{r}$, le nombre $u = -j\epsilon_{i}/\epsilon_{r}$ est de module petit devant 1, et $\simeq 1 + \frac{u}{2}$ à

l'ordre 1 : $\sqrt{\mu_{0}\epsilon_{r}}\bigl( \bigr)$
$k \simeq \pm\omega 1 - \frac{j}{2} \frac{\epsilon_{i}}{\epsilon_{r}} .$

Choix de la déterm $i_{\prime\prime}$ nation. $\prime$ L'énoncé impose la forme $\frac{k}{ro} = k^{\prime} - jk^{\prime\prime}$ avec $k^{\prime\prime} > 0$; le champ
$E_{0}e^{j(\omega t-kx)} = E_{0}e^{-k} xe^{j(\omega t-k x)}$ s'atténue alors quand $x$ c ît, ce qui est le comportement physique
d'une onde entrant dans un milieu absorbant en $x = 0$. C'est la détermination avec le signe $+$
(l'autre décrit une onde se propageant vers les $x$ décroissants). D'où, par identification des parties
réelle et imaginaire :

$\sqrt{0 r}\surd$
$k = \omega \mu_{0}\epsilon_{r} , k = \frac{\omega \epsilon_{i}}{2} \frac{\mu_{0}}{\epsilon_{r}} = \frac{\omega \mu \epsilon}{2} \frac{\epsilon_{i}}{\epsilon_{r}}$
$\prime \prime_{\prime} \surd$

On vérifie que $k^{\prime\prime} > 0$ (car $\epsilon_{i} > 0$) et que $k^{\prime\prime} \ll k^{\prime}$ : l'atténuation est faible à l'échelle d'une longueur
d'onde. $\square$

**Commentaire du correcteur.** Trois exigences se cumulent ici, et c'est ce qui fait la difficulté
de la question. (i) Justifier le développement limité par l'hypothèse $\epsilon_{i} \ll \epsilon_{r}$ explicitement rappelée
par l'énoncé. (ii) Choisir la bonne détermination de la racine carrée complexe, et dire pourquoi —
une racine carrée complexe a deux valeurs opposées, seul un argument physique tranche. (iii) Vérifier
$\prime_{\prime} \surd$
a posteriori la condition $k > 0$ imposée par l'énoncé. Une copie qui écrit directement $\frac{k}{hé}= \omega \mu_{0}\epsilon$
sans développement ne répond pas à la question, qui demande une « expression approc e ».

**Question 30**

**Stratégie.** Repasser en réel, c'est prendre la partie réelle du champ complexe après avoir séparé
le module (facteur d'atténuation) et la phase.
**Rédaction.** Avec $k = k^{\prime} - jk^{\prime\prime}$ :

$E\vec (x,t) = E_{0}e^{j(\omega t-(k^{\prime}-jk^{\prime\prime})x)}\vec{u}_{y} = E_{0} e^{-k^{\prime\prime}x} e^{j(\omega t-k^{\prime}x)} \vec{u}_{y},$

$j\times(+jk^{\prime\prime}x) -k^{\prime\prime}x$
puisque $e = e$ . En prenant la partie réelle ( $E_{0}$ étant choisi réel) :

$\vec -k^{\prime\prime}x \bigl( \prime \bigr)$
$\frac{E(x,t) = E_{0} e cos \omega t - k x \vec u_{y}}{\prime\prime}$

**Le milieu est absorbant** : l'amplitude de l'onde, $E_{0}e^{-k} x$, décroît exponentiellement avec la
distance parcourue, puisque $k^{\prime\prime} > 0$. L'onde cède donc de l'énergie au milieu au fur et à mesure de
sa progression; la distance caractéristique de cette décroissance est $1/k^{\prime\prime}$. $\square$

$E^{y}$ enveloppe $E0e^{-k^{\prime\prime}x}$
$E_{0}$

$x$

période spatiale $\lambda = 2\pi/k^{\prime}$

**Figure 6** – Champ électrique réel dans le milieu absorbant, à un instant fixé : oscillation de vecteur
d'onde $k^{\prime}$ sous une enveloppe exponentielle décroissante de longueur caractéristique $1/k^{\prime\prime}$.

$-j(-jk^{\prime\prime})x$
$2 C_{\prime\prime}$ **omme** $n_{\prime}t_{\prime}$ **aire du correcteur.** L'erreu $r_{\prime\prime}$ de signe sur le produit $j\times j$ est ici fatale : $e =$
$e^{j} k x = e^{-k} x$. Une copie qui obtient $e^{+k} x$ conclut à un milieu amplificateur, ce qui contredit
l'énoncé ( $\epsilon_{i} > 0$). L'énoncé demande aussi de justifier le caractère absorbant : invoquer la décroissance de l'amplitude, pas simplement la présence d'une partie imaginaire.

**Question 31**

**Stratégie.** La vitesse de phase est la vitesse à laquelle il faut se déplacer pour voir une phase
constante; elle se lit sur la partie réelle du vecteur d'onde. Le caractère dispersif se juge sur la
dépendance de $v_{\varphi}$ en $\omega$.
$\prime -k^{\prime\prime}x$
**Rédaction.** La phase de l'onde est $\omega t - k x$ (le facteur $e$ est un module, pas une phase).
Elle est constante le long de la trajectoire $x(t)$ telle que $\omega dt - k^{\prime} dx = 0$, d'où

$v\varphi = \frac{\omega}{k^{\prime}} = \frac{\omega}{\omega \mu \epsilon}\sqrt{0 r} = \sqrt{0 r}\frac{1}{\mu \epsilon}$

**Le milieu n'est pas dispersif** dans le cadre de ce modèle : $v_{\varphi}$ ne dépend pas de $\omega$, les constantes
$\mu_{0}$ et $\epsilon_{r}$ étant traitées ici comme des constantes du milieu. Toutes les composantes spectrales d'un
paquet d'ondes s'y propagent à la même vitesse. $\square$

**Remarque.** Ce résultat est propre au modèle, où $\epsilon_{r}$ est supposée indépendante de la fréquence.
Dans un milieu matériel réel, l'absorption et la dispersion sont indissociables : $\epsilon_{r}$ dépend de $\omega$,
notamment au voisinage des bandes d'absorption — c'est d'ailleurs tout le sujet de la partie I. Le
modèle n'est donc légitime que sur une bande spectrale étroite, ce qui est le cas ici puisque l'énoncé
fixe $\lambda = 6000$ nm.

**Commentaire du correcteur.** Piège classique : calculer $v_{\varphi} = \omega/_{\frac{k}{eu}}$ avec $\frac{k}{tr}$ complexe, ce qui n'a
pas de sens physique — la vitesse de phase se définit à partir de $k^{\prime}$ s l. Au e erreur : conclure «
dispersif car $\frac{k}{t}$ est complexe ». Absorption et dispersion sont deux notions distinctes; milieu
$\frac{ici le}{\epsilon_{r}/\epsilon_{0}}$
est absorban et non dispersif dans le modèle proposé. On peut ajouter que $v_{\varphi} = c/\surd = c/n$
définit l'indice optique du milieu.

**Question 32**

**Stratégie.** Le champ magnétique s'obtient de $E\vec$ par Maxwell–Faraday. En notation complexe
et pour une onde plane, l'opération $-r\rightarrow ot$ se ramène au produit $-jk \vec{u}_{x}\wedge$, et $\partial_{t}$ à $j\omega$.

**Rédaction.** Pour $E\vec = E_{y}(x)\vec{u}_{y}$ ne dépendant que de $x$ :

$-r\rightarrow ot(E\vec ) = \partial^{\frac{E}{\partial x}^{y}} \vec{u}_{z} = -jk E_{y} \vec{u}_{z}.$

Maxwell–Faraday donne $-\partial\frac{B\vec}{\partial t} = -j\omega B\vec$ pour une dépendance en $e^{j\omega t}$, donc

$-j\omega B\vec = -jk E_{y} \vec{u}_{z} =\Rightarrow B\vec = \frac{k}{\omega} E_{y} \vec{u}_{z}.$

En explicitant avec $k = k^{\prime} - jk^{\prime\prime}$ :

$B\vec (x,t) = \frac{k^{\prime} - jk^{\prime\prime}}{\omega} E_{0} e^{-k^{\prime\prime}x} e^{j(\omega t-k^{\prime}x)} \vec{u}_{z}$

$\square$

**Remarque.** La structure de l'onde reste celle d'une onde plane progressive : le trièdre $(\vec{u}_{x},E\vec,B\vec)$
est direct et orthogonal. En revanche $\frac{k}{ja}/\omega$ est complexe, donc $B\vec$ est déphasé par rapport à $E\vec$ d'un
angle $arctan(k^{\prime\prime}/k^{\prime})$ — ce qui n'arrive mais dans le vide, où $B\vec = E\vec \wedge\vec{u}_{x}/c$ est en phase avec $E\vec$. Ce
déphasage est petit ici puisque $k^{\prime\prime} \ll k^{\prime}$.

$\vec$
**Commentaire du correcteur.** On peut aussi passer par la relation de structure $B\vec = \frac{k \wedge E\vec}{\omega}$

avec $\frac{\vec k}{eu}= \frac{k}{a}\vec{u}_{x}$, à condition de savoir qu'elle est valable en notation complexe pour une onde plane.
L'err r l plus fréquente est d'écrire $B\vec = E\vec/c$ en oubliant que la célérité dans le milieu n'est pas
$c$; l'erreur la plus coûteuse est de se tromper d'orientation ( $\vec{u}_{y} \wedge \vec{u}_{x} = -\vec{u}_{z}$) et d'obtenir un vecteur
de Poynting dirigé vers les $x$ décroissants.

**Question 33**

**Stratégie.** Application directe de la fo $r_{\ast}$ mule du vecteur de Poynting moyen donnée en annexe.
Tout le calcul se joue sur le produit $\frac{E\vec}{t.} \wedge B\vec$ : les exponentielles de phase se compensent, les expo-
nentielles d'atténuation se multiplien
**Rédaction.** D'après l'annexe, $\langle\Pi\vec \rangle = \frac{1}{2}\mathcal{R}e\Bigl(\frac{E\vec \wedge}{\mu}\frac{B\vec}{0}^{\ast}\Bigr)$. Avec les résultats des Q30 et Q32 :

$E\vec = E_{0}e^{-k^{\prime\prime}x}e^{j(\omega t-k^{\prime}x)}\vec{u}_{y}, B\vec^{\ast} = \frac{k^{\prime} + jk^{\prime\prime}}{\omega}E_{0}e^{-k^{\prime\prime}x}e^{-j(\omega t-k^{\prime}x)}\vec{u}_{z}.$

Le produit vectoriel donne, puisque $\vec{u}_{y} \wedge\vec{u}_{z} = \vec{u}_{x}$ et que les facteurs de phase conjugués se simplifient
( $e^{j\theta}e^{-j\theta} = 1$) :
$E\vec \wedge B\vec^{\ast} = \frac{k^{\prime} + jk^{\prime\prime}}{\omega} E_{0}^{2} e^{-2k^{\prime\prime}x} \vec{u}_{x}.$

Sa partie réelle ne retient que $k^{\prime}$ :

$\prime 2 -2k^{\prime\prime}x$
$\langle\Pi\vec \rangle = \frac{k E_{0}}{2\mu_{0}\omega} e \vec{u}_{x}.$

L'intensité lumineuse est la norme de ce vecteur, qui est bien de la forme annoncée :

$I = I_{0} exp\Bigl(-\frac{x}{\delta}\Bigr)$ avec $I_{0} = \frac{k E_{0}}{2\mu_{0} \omega}^{\prime 2}$ et $\delta = \frac{1}{2k^{\prime\prime}}$

$\square$

**Comme** $n_{\prime}t_{\prime}$ **aire du correcteur.** Le facteur 2 sur $\delta$ est le point décisif : l'amplitude $d_{\prime\prime}$ u champ
décroît en $e^{-k} x$, mais l'intensité, quadratique en champ, décroît deux fois plus vite, en $e^{-2k} x$. Écrire
$\delta = 1/k^{\prime\prime}$ est l'erreur la plus répandue sur ce type de question, et ell $e_{\ast}$ se propage jusqu'à la Q35.
Deuxième point de vigilance : la formule de l'annexe fait intervenir , le conjugué — utiliser $B\vec$
$2_{j(\omega t-k^{\prime}x)} \frac{B\vec}{mp}$
ferait apparaître un terme oscillant en $e$ , dont la moyenne te orelle est nulle, et donnerait
$I = 0$. Enfin, la partie réelle se prend sur le coefficient complexe $(k^{\prime} + jk^{\prime\prime})/\omega$, dont seule la partie
réelle $k^{\prime}$ contribue au flux d'énergie moyen.

**Question 34**

**Rédaction.** La solution occupe $0 \leq x \leq e$; l'intensité en sortie de cuve est donc $I(x = e)$, soit,
avec $\delta = 1/(\alpha c_{0})$ : $\Bigl( \Bigr)$
$I_{s} = I_{0} exp -\frac{e}{\delta} = I_{0} e^{-\alpha c0e}$

$\square$

**Commentaire du correcteur.** Substitution immédiate, mais deux confusions de notation
guettent : $e$ désigne ici l'épaisseur de la cuve, à ne pas confondre avec la base de l'exponentielle
— écrire $e^{-e/\delta}$ est correct mais illisible, mieux vaut $exp(-\alpha c_{0}e)$. Par ailleurs $I_{0}$ est bien l'intensité à
l'entrée de la cuve ( $x = 0$), et non l'intensité émise par la source : les réflexions aux interfaces sont
négligées par hypothèse, ce que l'énoncé précise.

**Question 35**

**Stratégie.** Il faut passer du logarithme népérien (issu de l'exponentielle) au logarithme décimal
de la définition de $A$ : la relation $log x = lnx/ln10$ est rappelée en annexe.
**Rédaction.** De la Q34, $\frac{I_{0}}{I_{s}} = e^{+\alpha c0e}$, donc

$A = log \frac{I_{0}}{I_{s}} = \frac{ln(e^{\alpha c0e})}{ln10} =\Rightarrow A = \frac{\alpha c_{0} e}{ln10}$

et, directement,
$T = \frac{I_{s}}{I_{0}} = exp(-\alpha c_{0}e)$

On vérifie la cohérence des deux résultats : $T = 10^{-A}$, donc $A = -log T$, et $0 < T \leq 1$ puisque $\alpha$,
$c_{0}$ et $e$ sont positifs — la cuve ne peut qu'atténuer. $\square$

**Commentaire du correcteur.** L'oubli du facteur $ln10$ est l'erreur classique, et elle est détectable : sans lui, $A$ et $-lnT$ seraient confondus, alors que l'absorbance est définie en logarithme décimal (c'est une convention de chimie analytique). Attention aussi au sens du rapport : $A = log(I_{0}/I_{s})$
est positif, $log(I_{s}/I_{0})$ serait négatif.

**Question 36**

**Rédaction.** Avec $\varepsilon_{em} = \frac{\alpha}{ln10}$, la Q35 donne immédiatement

$A = \varepsilon_{em} c_{0} e$

C'est la **loi de Beer–Lambert** : l'absorbance d'une solution est proportionnelle à la concentration
de l'espèce absorbante et à la longueur du trajet optique, le coefficient de proportionnalité $\varepsilon_{em}$
(coefficient d'extinction molaire) dépendant de l'espèce et de la longueur d'onde. $\square$

solution, concentration $c_{0}$

$I0 I_{s} = I_{0}e^{-\alpha c0e}$

$e$
$x$
$0 e$

**Figure 7** – Absorption dans la cuve : l'intensité décroît exponentiellement sur la longueur du trajet
optique, ce qui conduit à la loi de Beer–Lambert $A = \varepsilon_{em}c_{0}e$.

**Commentaire du correcteur.** Le nom de la loi est explicitement demandé : « loi de Beer–
Lambert » (on rencontre aussi « loi de Beer–Lambert–Bouguer »). Il vaut la peine de signaler les
conditions de validité, que la démonstration a mises en évidence : solution homogène, faible concentration ( $\epsilon_{i} \ll \epsilon_{r}$, donc absorption faible sur une longueur d'onde), lumière monochromatique, réflexions aux interfaces négligées. C'est exactement ce que le sujet a construit question après question
— et c'est ce qui rend le spectrophotomètre quantitatif.
## Partie II — Principe de fonctionnement d'un spectrophotomètre in-
## frarouge

**II.1 — Étude de la source infrarouge**

**II.1.1 — Étude cristalline**

**Question 37**

**Stratégie.** Remplissage par la règle de Klechkowski ( $n + \ell$ croissant, puis $n$ croissant), puis
lecture de la période et de la colonne sur la configuration de valence.
**Rédaction.** Pour $Z = 28$, l'ordre de remplissage est $1s,2s,2p,3s,3p,4s,3d$ et il faut placer 28
électrons :
$2 2 6 2 6 2 8$
$\frac{Ni : 1s 2s 2p 3s 3p 4s 3d}{2 + 8 = 28).}$

(vérification : $2 + 2 + 6 + 2 + 6 +$
Position dans la classification. Le nombre quantique principal le plus élevé occupé est $n = 4$ :
le nickel appartient à la $4^{e}$ **période (ligne 4)**. C'est un élément de transition (sous-couche $d$ en
cours de remplissage); le numéro de colonne s'obtient en comptant les électrons de valence $4s$ et $3d$ :
$2 + 8 = 10$. D'où :
ligne 4, colonne 10
$\square$

**Commentaire du correcteur.** Trois erreurs à éviter. (i) Écrire $3d^{8} 4s^{2}$ dans l'ordre des $n$ croissants est admis, mais il faut alors préciser que le remplissage s'est fait dans l'ordre de Klechkowski.
(ii) Chercher une exception à Klechkowski : le nickel n'en est pas une (contrairement au chrome,
$4s^{1} 3d^{5}$, et au cuivre, $4s^{1} 3d^{10}$) — et le chrome apparaît justement dans la suite de l'énoncé, ce qui
invite à la confusion. (iii) Compter la colonne à partir du seul $3d^{8}$ (colonne 8) : pour un métal de
transition, la colonne vaut le nombre total d'électrons de valence $ns + (n - 1)d$.

**Question 38**

**Stratégie.** Décompte en parts : dans une maille cubique, un atome au sommet est partagé entre
8 mailles, un atome au centre d'une face entre 2 mailles.
**Rédaction.** Les atomes de nickel occupent les 8 sommets et les centres de 4 faces; les atomes
de chrome occupent les centres des 2 faces restantes (opposées).

$N(Ni) = 8 \times \frac{1}{8} + 4 \times \frac{1}{2} = 1 + 2 = 3, N(Cr) = 2 \times \frac{1}{2} = 1.$

$3$ atomes de Ni et $1$ atome de Cr par maille

Le décompte total, $3 + 1 = 4$ atomes par maille, est bien celui d'une structure cubique à faces
centrées, et la stœchiométrie de l'alliage est $Ni_{3}Cr$. $\square$

Ni (8 sommets + 4 faces) : 3 par maille

Cr (2 faces opposées) : 1 par maille

$a$

**Figure 8** – Maille cubique à faces centrées de l'alliage nickel-chrome, en perspective cavalière. Les
deux atomes de chrome occupent les centres des faces avant et arrière, qui sont opposées; ils comptent
chacun pour une demi-maille.

**Commentaire du correcteur.** L'erreur classique est de compter 4 Ni et 2 Cr, en oubliant les
fractions de partage. Le contrôle est simple : une maille CFC contient toujours 4 motifs, quelle que
soit la décoration des sites, donc $N(Ni) + N(Cr) = 4$. Une réponse qui viole ce total est fausse sans
qu'il soit besoin de vérifier le détail.

**Question 39**

**Stratégie.** Écrire la masse volumique comme le rapport de la masse contenue dans une maille
au volume de la maille, en passant des masses molaires aux masses par le nombre d'Avogadro.
**Rédaction.** La masse d'une maille est celle de ses $3$ atomes de nickel et de son atome de chrome :

$m_{maille} = \frac{3M(Ni) + M(Cr)}{N_{A}},$

$N_{A}$ étant la constante d'Avogadro. Le volume de la maille cubique est $a^{3}$, d'où

$\mu(NiCr) = m^{m}a_{3}^{aille} = \frac{3M(Ni) + M(Cr)}{N_{A} a^{3}} =\Rightarrow a = \bigl(\frac{3M(Ni) + M(Cr)}{N_{A} \mu(NiCr)}\bigr)^{1/3}$

et l'énoncé indique que l'application numérique donne $a = 350$ pm. $\square$

**Commentaire du correcteur.** Deux vigilances. (i) Le coefficient 3 devant $M(Ni)$ vient de la
Q38 : une erreur de décompte s'y propage directement. (ii) La constante d'Avogadro doit apparaître
— c'est elle qui convertit une masse molaire (par mole) en masse d'atomes (par maille); l'oublier
rend la formule non homogène. On peut contrôler l'homogénéité : $[M/(N_{A})] = kg$, divisé par $kg \cdot m^{-3}$
donne des $m^{3}$, dont la racine cubique est bien une longueur. Attention enfin à la notation : ici $\mu$
désigne une masse volumique, sans rapport avec la masse réduite de la partie I.

**Question 40**

**Stratégie.** Dans une structure cubique à faces centrées d'atomes identiques, les plus proches
voisins sont un sommet et le centre d'une face adjacente : ils sont alignés sur la diagonale d'une face,
qui porte deux rayons de part et d'autre du centre de face.
$\sqrt{2}$
**Rédaction.** La diagonale d'une face vaut $a$ et contient, en partant d'un sommet, un atome
au sommet, un au centre de la face, un au sommet opposé. La distance entre deux atomes voisins
est donc la moitié de cette diagonale :
$\sqrt{2}$
$d = \frac{a}{2} = \sqrt{2} = \frac{350}{1,4} pm$
$a$

$\sqrt{2}$
(en utilisant $\simeq 1,4$ et l'aide aux calculs $350/1,4 = 250$) :

$d \simeq 250 pm = 2,5 \cdot 10^{-10} m$

Ordre de grandeur cohérent : le rayon métallique du nickel étant d'environ 125 pm, deux atomes
tangents sont bien distants de 250 pm. $\square$

centre
de face

$\sqrt{2}$
$d = \frac{a}{2}$
sommet
$a$

**Figure 9** – Une fa $\surd$ c de la maille CFC : les plus proches voisins sont alignés sur la diagonale de
$\frac{e}{2}$
face, de longueur $a$ , qui en contient deux intervalles.

$\surd$ **ommentaire du correcteur.** L'erreur qui guette est de prendre la grande diagonale du cube
$\frac{C}{3}$
( $a$ ) au lieu de la diagonale de face : c'est d'ailleurs pour cela que l'aide aux calculs propose aussi
$350/1,7 \simeq 206$ — une valeur qui ne correspond à rien ici, et qui sanctionne le mauvais choix. Autre
erreur : prendre l'arête $a = 350$ pm elle-même, ce qui reviendrait à supposer une structure cubique
simple. Il faut donc justifier le choix de la diagonale de face, en une phrase, avant de calculer.

**II.1.2 — Évaluation de la température ambiante**

**Question 41**

**Rédaction.** La tige, de résistance $R = \frac{L}{\gamma\pi a^{2}}$, est parcourue par un courant d'intensité $i$; elle

reçoit donc, par effet Joule, la puissance électrique

$P_{élec} = Ri^{2} =\Rightarrow P_{élec} = \frac{Li^{2}}{\gamma \pi a^{2}}$

$\square$

**Commentaire du correcteur.** Une ligne suffit; la seule erreur possible est d'utiliser $P = Ui$
ou $P = U^{2}/R$ sans exprimer $U$, ce qui ne répond pas à la question (les variables imposées sont $\gamma$,
$L$, $a$ et $i$). On notera que cette puissance est intégralement convertie en chaleur : c'est elle qui porte
la tige à 1 000 K.

**Question 42**

**Stratégie.** Bilan radiatif entre deux corps noirs : la tige émet $\sigma T_{s}^{4}$ par unité de surface et reçoit
$\sigma T_{a}^{4}$ du gaz environnant, supposé lui aussi corps noir à la température $T_{a}$. La surface d'échange est
la surface latérale du cylindre.
**Rédaction.** La tige est un cylindre de rayon $a$ et de longueur $L$; sa surface latérale vaut $S =$
$2\pi aL$ (on néglige les deux disques d'extrémité, ce qui est légitime pour une tige longue, $L \gg a$).
D'après la loi de Stefan, la tige émet la puissance $\sigma T_{s}^{4}S$ et absorbe la puissance $\sigma T_{a}^{4}S$ rayonnée
par le gaz environnant, considéré comme un corps noir à $T_{a}$ l'entourant complètement. La puissance
thermique nette cédée par la tige au gaz par rayonnement est donc

$P_{ray} = 2\pi aL\sigma \bigl(T_{s}^{4} - T_{a}^{4}\bigr)$

$\square$

**Commentaire du correcteur.** Trois points sont notés ici. (i) La surface : $2\pi aL$, et non $\pi a^{2}$
(section) ni $2\pi a^{2} + 2\pi aL$ (surface totale, dont l'énoncé ne veut pas puisqu'il n'introduit que $a$ et
$L$). (ii) Le bilan : la tige ne fait pas qu'émettre, elle reçoit aussi le rayonnement du gaz — écrire
$P_{ray} = 2\pi aL\sigma T_{s}^{4}$ oublie la moitié du problème et rend la Q44 impossible. (iii) Le sens de l'échange :
ici $T_{s} > T_{a}$ donc $P_{ray} > 0$ est bien une puissance perdue par la tige, ce qu'il faut annoncer pour ne
pas se tromper de signe en Q44.

**Question 43**

**Rédaction.** La loi de Newton donne la puissance échangée par conducto-convection entre le
solide, à $T_{s}$, et le fluide, à $T_{a}$, à travers la même surface $S = 2\pi aL$. La puissance cédée par la tige
au gaz vaut donc
$P_{cc} = 2\pi aLH (T_{s} - T_{a})$
$\square$

$T )\vert$ **C**: **o** c **m**'es **m** t **e** a **n** u **t** c **a** a **i** n **re** di **d** d **u** at **c** d **o** e **rr** fi **e** x **c** e **t** r **e** l **u** e **r** s**.** iLgn'éensoenlcoénélceristelnaslodiedle'éNcheawntgoen.aCvoemc umnee v $T$ ale $>$ ur $T$ ab, sloalutieg,e $\vert H$ cè $S$ d $($ e $T$ d$-$ e
$a s a$
l'énergie et $P_{cc} > 0$ avec la convention choisie. Il faut être cohérent entre Q42, Q43 et Q44 : les deux
puissances doivent être comptées dans le même sens, sinon le bilan est faux.

**Question 44**

**Stratégie.** En régime permanent, la température de la tige est constante : son énergie interne
ne varie pas, donc la puissance reçue égale la puissance cédée. Le facteur $2\pi aL$ se simplifie, ce qui
fait apparaître la forme imposée.
**Rédaction.** Système : la tige. Régime permanent : son énergie interne est constante, donc le
premier principe appliqué à la tige entre $t$ et $t + dt$ donne

$\frac{dU}{dt} = 0 = P_{élec} - P_{ray} - P_{cc} =\Rightarrow P_{élec} = P_{ray} + P_{cc}.$

En reportant les trois expressions :

$\frac{Li^{2}}{\gamma\pi a^{2}} = 2\pi aL\sigma \bigl(T_{s}^{4} - T_{a}^{4}\bigr) + 2\pi aLH (T_{s} - T_{a}).$

On divise les deux membres par $2\pi aL > 0$ :

$\frac{i^{2}}{2\pi^{2}\gamma a^{3}} = \sigma T_{s}^{4} - \sigma T_{a}^{4} + HT_{s} - HT_{a}.$

En basculant les termes en $T_{a}$ à gauche et le terme électrique à droite :

$\sigma T_{a}^{4} + H T_{a} = \sigma T_{s}^{4} + H T_{s} - \frac{i^{2}}{2\pi^{2}\gamma a^{3}}$

qui est bien l'équation annoncée. $\square$

gaz environnant à $T_{a} 4 4$
$P_{ray} = 2\pi aL\sigma(T_{s} - T_{a})$
$P_{cc} = 2\pi aLH(T_{s} - T_{a})$

$i$

tige : $T_{s} = 1000$ K, rayon $a$, longueur $L$
$P_{élec} = \frac{Li^{2}}{\gamma\pi a^{2}}$ (reçue par effet Joule)

**Figure 10** – Bilan de puissance de la tige en régime permanent : la puissance Joule reçue est
intégralement évacuée vers le gaz, par rayonnement et par conducto-convection.

**Commentaire du correcteur.** Il faut dire que l'on se place en régime permanent et ce que cela
implique ( $dU/dt = 0$) : c'est l'hypothèse qui autorise à égaler les puissances, et l'énoncé la rappelle
pour qu'on l'utilise. Erreur de signe fréquente : écrire $P_{élec} + P_{ray} + P_{cc} = 0$ sans avoir défini de
convention cohérente. Le contrôle final est immédiat : en l'absence de courant ( $i = 0$), l'équation
donne $T_{a} = T_{s}$, ce qui est bien l'équilibre thermique attendu.

**II.1.3 — Détermination de** $T_{a}$ **par dichotomie**

**Question 45**

**Stratégie.** La dichotomie résout $f(x) = 0$ : il faut donc mettre l'équation de la Q44 sous la
forme « membre de gauche moins membre de droite $= 0$ », avec $x = T_{a}$.

**Rédaction.** On pose

$f(T_{a}) = \sigma T_{a}^{4} + H T_{a} - \sigma T_{s}^{4} - H T_{s} + \frac{i^{2}}{2\pi^{2}\gamma a^{3}},$

dont l'annulation est équivalente à l'équation de la Q44. D'où l' `instruction 4` :

`def f(x):`
```
return sigma*x**4 + H*x - sigma*Ts**4 - H*Ts + i**2/(2*np.pi**2*gamma*a**3)
```
(si `numpy` n'est pas importé dans ce programme, remplacer `np.pi` par `3.1416` ou ajouter `from math`
`import pi`). $\square$

**Commentaire du correcteur.** Le piège est le signe du terme Joule : il figure au second membre
de l'équation de la Q44, précédé d'un signe moins; en le faisant passer à gauche, il devient positif
dans $f$. Une erreur de signe ici change la solution — avec $-i^{2}/(2\pi^{2}\gamma a^{3})$, on trouverait $T_{a} \simeq 1014$ K,
supérieure à $T_{s}$, ce qui est thermodynamiquement absurde puisque la tige doit céder de la chaleur
au gaz. Second piège : le nom de variable `i` est déjà utilisé comme donnée (l'intensité); il ne faut
donc surtout pas s'en servir comme indice de boucle dans ce programme.

**Question 46**

**Stratégie.** Traduire littéralement le principe rappelé par l'énoncé : tant que l'intervalle est plus
large que la précision demandée, on le coupe en deux et on garde la moitié où $f$ change de signe. Le
test « $f(b)$ et $f(m)$ de même signe » se code par $f(b) \times f(m) > 0$.

**Rédaction.** `instructions 5` :

`def dichotomie(f, b, c, p):`
`while c - b > p:`
`m = (b + c)/2`
```
if f(b)*f(m) > 0: # meme signe : la racine est dans [m, c]
b = m
else: # signes opposes : la racine est dans [b, m]
c = m
return (b + c)/2
```
Vérification des hypothèses. La fonction $f$ est continue et strictement croissante sur $[298,1000]$ (sa
dérivée $4\sigma x^{3} + H$ est strictement positive pour $x > 0$), et

$f(298) \simeq -5,4 \cdot 10^{4} < 0, f(1000) = \frac{i^{2}}{2\pi^{2}\gamma a^{3}} \simeq +3,2 \cdot 10^{3} > 0 :$

$f$ change bien de signe sur l'intervalle de départ, la racine existe et est unique (théorème
des valeurs intermédiaires appliqué à une fonction continue strictement monotone). L'appel
`dichotomie(f,298,1000,1)` est donc légitime, et il converge : la largeur de l'intervalle est divisée
par 2 à chaque tour, il faut $\lceil log_{2}(702/1)\rceil = 10$ itérations pour descendre sous 1 K. $\square$

$\cdot10^{4}$
$f(c) > 0$
$0$

$)_{a}$ racine $\simeq 986$ K
$T($
$f$

$f(b) < 0$

$b = 298 c = 1000$
$T_{a}$ (K)

**Figure 11** – La fonction $f$ de la question Q45 sur l'intervalle de recherche : continue, strictement
croissante, de signes opposés aux bornes — les hypothèses de la dichotomie sont vérifiées et la racine
est unique.

**Commentaire du correcteur.** Quatre écueils classiques sur une dichotomie. (i) La condition
d'arrêt : `while c-b > p` (largeur de l'intervalle), et non un nombre d'itérations arbitraire. (ii) Le test
de signe : comparer les signes, ce que fait $f(b)f(m) > 0$; comparer les valeurs ( `if f(m) > 0`) n'est
correct que si l'on sait que $f$ est croissante — ce qui est vrai ici mais restreint la portée de la fonction,
alors que l'énoncé la veut valable pour toute $f$ monotone. (iii) Ne pas recalculer inutilement $f(b)$ :
on peut le stocker, ce qui divise par deux le nombre d'évaluations. (iv) La fonction doit retourner
une valeur, et non l'afficher.

**Remarque.** L'énoncé nomme la fonction `dichotomie` (question Q46) mais l'appelle `Dichotomie`
dans l'instruction finale. Python distingue majuscules et minuscules : tel quel, le programme lèverait
une `NameError`. On signale la coquille et on poursuit, en gardant le nom demandé par la question
Q46.

**Question 47**

**Stratégie.** Commenter une valeur numérique, c'est la confronter à ce qu'on en attendait : ordre
de grandeur, cohérence avec les hypothèses du modèle, et vraisemblance physique. Ici, comparer $T_{a}$
à $T_{s}$ et comprendre pourquoi elles sont si proches.

**Rédaction.** La dichotomie donne $T_{a} \simeq 986$ K, soit seulement 14 K en dessous de la température
de surface de la tige, $T_{s} = 1000$ K.
Pourquoi un tel résultat. Le second membre de l'équation de la Q44 fait apparaître le terme
électrique
$\frac{i^{2}}{2\pi^{2}\gamma a^{3}} = \frac{25^{2}}{2\pi^{2} \times 10^{7} \times (10^{-3})^{3}} \simeq 3,2 \cdot 10^{3} W \cdot m^{-2},$

à comparer à la puissance surfacique rayonnée par la tige, $\sigma T_{s}^{4} = 5,67\cdot10^{-8}\times10^{12} \simeq 5,7\cdot10^{4}$ W $\cdot m^{-2}$.
La puissance à évacuer ne représente donc que 5,6 % de la puissance que la tige rayonne : un très
faible écart de température suffit à l'évacuer, puisque le terme radiatif est extrêmement « raide »
( $d(\sigma T^{4})/dT = 4\sigma T^{3} \simeq 227$ W $\cdot m^{-2}\cdot K^{-1}$ à 1 000 K). Un ordre de grandeur direct le confirme :

$\Delta T \simeq \frac{3,2 \cdot 10^{3}}{4\sigma T^{3} + H} \simeq \frac{3,2 \cdot 10^{3}}{228} \simeq 14 K,$

$s$
exactement l'écart trouvé.

$T_{a} \simeq 986 K$ cohérente avec le modèle, mais irréaliste pour un « gaz ambiant ».

Critique du modèle. 986 K, soit 713 řC, n'est évidemment pas la température de l'air d'un

laboratoire. Le résultat dit donc que les hypothèses du modèle sont trop grossières, et l'on peut en
identifier trois :
— le gaz est traité comme un corps noir entourant complètement la tige; or les gaz diatomiques homonucléaires de l'air ( $N_{2}$, $O_{2}$) sont pratiquement transparents dans l'infrarouge — c'est d'ailleurs
le principe même de la spectroscopie IR de la partie I. Le rayonnement de la tige n'est donc pas
absorbé par le gaz mais par les parois de l'enceinte, bien plus froides;
— la constante de conducto-convection $H = 1$ W $\cdot m^{-2}\cdot K^{-1}$ est très faible : la convection naturelle
de l'air se situe plutôt entre 5 et 25 en unités SI, et la convection forcée bien au-delà;
— les pertes par conduction dans les supports de la tige et par les extrémités du cylindre sont
négligées.
Il faut enfin noter que la solution, 986 K, est très proche de la borne supérieure 1 000 K de l'intervalle
de recherche : le calcul reste valide (les signes de $f$ aux bornes sont bien opposés), mais un intervalle
plus large aurait été plus prudent, et la précision demandée $p = 1$ K est du même ordre que l'écart
$T_{s} - T_{a}$ lui-même. $\square$

**Commentaire du correcteur.** « Commenter » n'est pas « paraphraser » : répondre « la
sens physique (une température ambiante de 713 řC est absurde) suivie de la remise en cause d'une
température est de 986 K » ne rapporte rien. Ce qui est attendu, c'est la confrontation au bon

hypothèse précise du modèle. La comparaison du terme Joule à $\sigma T_{s}^{4}$ est le raisonnement le plus court
et le plus convaincant, et elle ne demande aucune calculatrice (interdite) : $5,67 \cdot 10^{-8} \times (10^{3})^{4} =$
$5,67 \cdot 10^{4}$, et $625/(2\pi^{2} \cdot 10^{-2}) \simeq 3,2 \cdot 10^{3}$.

**II.2 — Monochromateur à réseau**

**Remarque.** Le calcul de la répartition d'intensité pour un dispositif interférentiel à $N$ ondes ne
figure pas au programme de PC, qui se limite aux dispositifs à deux ondes (trous d'Young, Michelson).
L'énoncé fournit donc lui-même la somme des $N$ amplitudes complexes et la recette $I = \frac{A}{d}\cdot_{\frac{A}{m}}^{\ast}$ : tout
le travail demandé se ramène à des outils au programme — chemin optique, différence e arche,
déphasage, conditions de Gauss — plus la traduction en Python. On s'y tient strictement dans ce
qui suit.

**Question 48**

**Stratégie.** Deux étapes bien distinctes. (i) Avant la lentille : la différence de marche entre deux
rayons parallèles issus de deux fentes consécutives se lit sur la projection de $S_{1}\vec S_{2}$ sur la direction
d'émergence. (ii) La lentille : elle est stigmatique, donc elle n'introduit aucune différence de chemin
optique supplémentaire entre deux rayons parallèles qui convergent en $M$ ; elle sert seulement à relier
l'angle $\theta$ à l'ordonnée $x$.
**Rédaction.** Différence de marche. Le réseau est éclairé sous incidence normale par une onde
plane : les deux fentes consécutives $S_{1}$ et $S_{2}$, distantes de $a$, sont donc sur la même surface d'onde
et vibrent en phase. Les deux rayons émergents sont parallèles, inclinés de $\theta$ sur la normale. En
abaissant depuis $S_{1}$ la perpendiculaire au rayon issu de $S_{2}$, on lit la différence de chemin optique
dans l'air (indice 1) :
$\delta = (S_{2}M) - (S_{1}M) = asin\theta.$

écran
lentille

onde plane
$M$
$S1 x$

$a$
$\theta$
$S_{2}$

$\delta = asin\theta$

$f^{\prime}$

**Figure 12** – Différence de marche entre deux fentes consécutives du réseau. Les rayons sortent
parallèles sous l'angle $\theta$ ; la lentille, stigmatique, les fait converger en $M$ sans ajouter de différence
de chemin optique.

**Passage à l'ordonnée** $x$**.** La lentille convergente, de distance focale $f^{\prime}$, est placée à la distance $f^{\prime}$ de
l'écran : l'écran est donc dans son plan focal image. Tous les rayons parallèles inclinés de $\theta$ convergent
au point $M$ du plan focal d'ordonnée
$x = f^{\prime} tan\theta.$

Dans les conditions de Gauss, l'angle $\theta$ est petit, donc $tan\theta \simeq sin\theta \simeq \theta$, d'où $sin\theta \simeq x/f^{\prime}$ et, avec
$a = 1/n$ :
$\delta = asin\theta \simeq \frac{x}{nf^{\prime}}$

Le déphasage correspondant s'obtient en multipliant par $2\pi/\lambda_{0}$ :

$\varphi = \frac{2\pi\delta}{\lambda_{0}} = \frac{2\pi x}{\lambda_{0} nf^{\prime}}$

$\square$

**Commentaire du correcteur.** La question est un « en déduire que » à résultat imposé : c'est
le rôle de la lentille qui est noté. Deux affirmations doivent y figurer explicitement — l'écran est
dans le plan focal image, donc des rayons parallèles convergent en un point unique; et la lentille,
stigmatique, conserve les différences de chemin optique. Sans elles, le passage de $\theta$ à $x$ est un tour de
passe-passe. Piège de calcul : le facteur $a = 1/n$ ( $n$ est un nombre de traits **par unité de longueur**) se
retrouve au dénominateur — d'où $\varphi = 2\pi x/(\lambda_{0}nf^{\prime})$ et non $2\pi nx/(\lambda_{0}f^{\prime})$. Le contrôle d'homogénéité
tranche : $nf^{\prime}$ est sans dimension ( $n$ en $m^{-1}$, $f^{\prime}$ en m), donc $x/(\lambda_{0}nf^{\prime})$ est bien sans dimension.

**Question 49**

**Rédaction.** `instruction 6` — traduction directe du résultat de la Q48 (les variables globales
`n` et `f` sont définies en tête du programme 3) :

`def phi(x, lamda):`
`return 2*np.pi*x/(lamda*n*f)`

$\square$

**Commentaire du correcteur.** L'énoncé écrit `lamda` et non `lambda` : c'est volontaire, `lambda`
est un mot-clé réservé de Python (fonctions anonymes) et son emploi comme nom de variable est

une erreur de syntaxe. Respecter les noms imposés fait partie de la question. On veillera aussi à ce
que `n` soit bien le nombre de traits par mètre : l'en-tête du programme donne `n=50_000`, cohérent
avec 50 traits par millimètre.

**Question 50**

**Stratégie.** L'énoncé donn $e_{\frac{A}{r l}} = A_{0} \sum_{p=0}^{N-1} e^{-jp\varphi}$ et $I =_{\frac{A}{0}}\cdot_{\frac{A}{1}}^{\ast}$. On somme donc $N$ exponentielles
complexes puis on multiplie pa e conjugué. En prenant $A =$ , la fonction renvoie $I/I_{0}$, ce qui est
exactement la grandeur tracée sur les figures 10 et 11.
**Rédaction.** `instructions 7`, en utilisant les commandes `np.linspace` et `np.sum` de l'annexe
et la méthode `.conjugate()` :

`def intensite(x, lamda):`
```
p = np.linspace(0, N-1, N) # indices des N traits
A = np.sum(np.exp(-1j*p*phi(x, lamda))) # amplitude totale, A0 = 1
return (A*A.conjugate()).real # I / I0, reel positif
```
La même chose s'écrit avec une boucle explicite, si l'on préfère :

`def intensite(x, lamda):`
`A = 0`
`for p in range(N):`
```
A = A + np.exp(-1j*p*phi(x, lamda))
return (A*A.conjugate()).real
```
$\square$

**Commentaire du correcteur.** Trois détails techniques décident de l'exécution. (i) L'imaginaire
pur s'écrit `1j` en Python ( `j` seul serait un nom de variable). (ii) Le produit $\ast$ est un complexe de
$\frac{A}{pe}\frac{A}{c}$
partie imaginaire nulle au sens numérique, mais Python le range dans le ty `omplex` : sans `.real`,
la comparaison `intensite(...) > I_seuil` de la Q54 lèverait une `TypeError`, les complexes n'étant
pas ordonnés. (iii) Les indices courent de 0 à $N - 1$, soit $N$ traits — `range(N)` et non `range(1,N)`.
On peut vérifier la fonction sur un cas connu : pour $\varphi = 0$ (soit $x = 0$), les $N$ amplitudes sont en
phase, $A = N$ et $I/I_{0} = N^{2} = 10^{6}$, ce que confirme la figure 10.

**Question 51**

**Rédaction.** La fente, de largeur $b$, est centrée en $x_{0}$ : elle laisse passer les rayons d'ordonnée
comprise entre $x_{0} - b/2$ et $x_{0} + b/2$. `instructions 8.1` :

`x_min = x0 - b/2`
`x_max = x0 + b/2`

$\square$

**Commentaire du correcteur.** L'énoncé dit « centrée en $x_{0}$ et de largeur $b$ » (et la figure 12
le confirme) : les demi-largeurs valent donc $b/2$ de part et d'autre. Prendre $x_{0} \pm b$ double la largeur
de la fente et fausse la Q56 d'un facteur 2.

**Question 52**

**Rédaction.** `instructions 8.2` :

```
X_list = np.linspace(x_min, x_max, 1000)
Lambda_list = np.linspace(2e-6, 6e-6, 1000)
```
$\square$

**Commentaire du correcteur.** Le troisième argument de `linspace` est le nombre de points,
imposé ici à 1 000 par l'énoncé — et non un pas. Il faut noter que ce choix fixe la résolution de la
simulation : le pas en longueur d'onde vaut $(6-2)\cdot10^{-6}/999 \simeq 4,0\cdot10^{-9}$ m, ce qui pèsera directement
sur le résultat de la Q56.

**Question 53**

**Rédaction.** L'intensité maximale est atteinte lorsque les $N$ vibrations sont en phase : $= NA_{0}$,
$2 2 6 \frac{A}{te}$
donc $I_{max} = N I_{0}$, soit $N = 10$ avec la normalisation $I_{0} = 1$ de la fonction `intensi` — c'est
exactement l'ordonnée des pics de la figure 10. Le seuil vaut donc `instruction 8.3` :

`I_seuil = 0.1*N**2`

$\square$

**Commentaire du correcteur.** Il faut lire la figure 10 : elle donne $I/I_{0} = 10^{6}$ au sommet des
pics, ce qui valide $I_{max} = N^{2}$ et donc $I_{seuil} = 10^{5}$. Écrire `I_seuil = 0.1*N` ou `0.1*max(...)` sans
avoir de tableau d'intensités sous la main ne conduit à rien. On peut aussi calculer le maximum en
appelant `intensite(0, lamda)`, mais c'est inutilement coûteux quand le résultat théorique $N^{2}$ est
immédiat.

**Question 54**

**Rédaction.** `instructions 8.4` — double boucle sur les longueurs d'onde puis sur les abscisses
accessibles :

`longueur_onde = []`
`for lamda in Lambda_list:`
`for x in X_list:`
```
if intensite(x, lamda) > I_seuil:
longueur_onde.append(lamda)
```
$\square$

**Commentaire du correcteur.** Deux remarques. (i) L'ordre des boucles est imposé par l'énoncé
(« pour chaque élément `lamda` ... et pour chaque élément `x` »); il est aussi le plus naturel, puisque
c'est la longueur d'onde que l'on stocke. (ii) Une même longueur d'onde peut être ajoutée plusieurs
fois, si plusieurs abscisses de la fente la transmettent : c'est sans conséquence pour la Q55, qui ne
cherche que le maximum et le minimum de la liste. On peut néanmoins ajouter `break` après l'ajout,
ce qui accélère sensiblement l'exécution — un million d'appels à `intensite`, chacun sommant mille
termes, représente un milliard d'opérations.

**Question 55**

**Rédaction.** `instruction 8.5`, à l'intérieur de la fonction `resolution` :
```
return max(longueur_onde) - min(longueur_onde)
```
$\square$

**Commentaire du correcteur.** Les fonctions `max` et `min` de l'annexe s'appliquent à une liste; il
faut que la liste soit non vide, ce qui suppose qu'au moins une longueur d'onde soit transmise (c'est
le cas ici). Une copie prudente signale ce cas dégénéré : si aucune longueur d'onde n'atteint le seuil,
l'appel lèverait une `ValueError`, et il faudrait renvoyer 0.

**Question 56**

**Stratégie.** Commenter une largeur spectrale, c'est la rapporter à trois échelles : l'étendue du
spectre de la source, la longueur d'onde elle-même (pouvoir de résolution), et les largeurs que le
dispositif impose intrinsèquement (largeur d'un pic du réseau, largeur géométrique due à la fente).
**Rédaction.** Où se forme la raie? Pour $x_{0} = 3$ cm, la condition d'interférences constructives
$\varphi = 2\pi p$ ( $p$ entier) donne $\lambda_{0} = \frac{x_{0}}{pnf^{\prime}}$ avec $nf^{\prime} = 50000\times0,2 = 10^{4}$. Pour $p = 1$ : $\lambda_{0} = 3\cdot10^{-2}/10^{4} =$

$3\cdot10^{-6}$ m, qui appartient bien à la bande émise $[2 ;6] \mu$ m; pour $p = 2$ on trouverait $1,5 \mu$ m et pour
$p = 0$ toutes les longueurs d'onde (ordre zéro, en $x = 0$) : dans la fente centrée sur $x_{0} = 3$ cm, seul
l'ordre 1 contribue. La fente sélectionne donc une bande centrée sur $3 \mu$ m.
Interprétation de $\Delta\lambda = 1,2 \cdot 10^{-8}$ m. Deux effets se composent :
— la largeur géométrique de la fente : en différentiant $\lambda_{0} = x/(pnf^{\prime})$ à l'ordre $p = 1$, une ouverture
$b$ correspond à $\Delta\lambda_{fente} = \frac{b}{nf^{\prime}} = \frac{10^{-4}}{10^{4}} = 1,0 \cdot 10^{-8}$ m;

— la largeur intrinsèque d'un pic du réseau : les $N = 1000$ traits donnent des pics très fins (figure 10), dont la largeur mesurée au dixième du maximum correspond à $\Delta\lambda_{pic} \simeq 4,4 \cdot 10^{-9}$ m.
La somme, $\simeq 1,4 \cdot 10^{-8}$ m, est du bon ordre; l'écart avec la valeur affichée tient à la discrétisation
de `Lambda_list`, dont le pas vaut $4,0\cdot10^{-9}$ m : seules quatre valeurs du tableau sont retenues, d'où
$\Delta\lambda = 3 \times 4,0 \cdot 10^{-9} = 1,2 \cdot 10^{-8}$ m. La valeur obtenue est donc limitée par la finesse du maillage
autant que par l'optique.
Le monochromateur est-il bon? Trois comparaisons :

$\frac{\Delta\lambda}{\lambda_{0}} = \frac{1,2 \cdot 10^{-8}}{3 \cdot 10^{-6}} = 4 \cdot 10^{-3}$ soit un pouvoir de résolution $\frac{\lambda_{0}}{\Delta\lambda} \simeq 250$

— la bande transmise (12 nm) est 300 fois plus étroite que le spectre émis par la source (4000 nm) :
le dispositif monochromatise effectivement le faisceau, ce qui était son rôle;
— exprimé en nombre d'onde, l'unité de la spectroscopie IR : $\sigma_{0} = 1/\lambda_{0} = 3333$ c $m^{-1}$ et $\Delta\sigma =$
$\Delta\lambda/\lambda_{0}^{2} \simeq 13$ c $m^{-1}$. C'est très inférieur à l'écart entre les bandes d'absorption identifiées en Q14
(1 300, 1 650 et 2 200 c $m^{-1}$) : la résolution est largement suffisante pour séparer les liaisons
simples, doubles et triples, ce qui boucle le sujet;
— en revanche, le pouvoir de résolution réellement atteint (250) est très en deçà de celui que le
réseau pourrait fournir : la largeur intrinsèque d'un pic correspond à $\lambda_{0}/\Delta\lambda_{pic} \simeq 700$. C'est donc
la fente qui limite l'appareil; la rétrécir améliorerait la résolution, jusqu'à la limite imposée par
le réseau — au prix d'une perte de flux lumineux, donc d'un rapport signal sur bruit dégradé.
C'est le compromis universel des spectromètres.
$\square$

$p = -1 p = 0 p = 1 p = 1$

$\lambda = 2 \mu$ m

$\lambda = 3 \mu$ m

$-3 -2 0 2 3 x$ (cm)

fente : $x_{0} = 3$ cm, largeur $b$

$b$

**Figure 13** – Filtrage spectral. Pour $x_{0} = 3$ cm, seule la raie d'ordre $p = 1$ de la longueur d'onde
$3 \mu$ m tombe dans la fente : elle sélectionne une bande de largeur $\Delta\lambda \simeq 12$ nm autour de $3 \mu$ m.

**Commentaire du correcteur.** Une réponse complète comporte au moins deux des trois comparaisons ci-dessus; se contenter de « la résolution est bonne » ne vaut rien. Le calcul $\lambda_{0} = x_{0}/(nf^{\prime}) =$
$3 \mu$ m mérite d'être fait : il identifie la longueur d'onde sélectionnée et il est immédiat sans calculatrice. Le piège d'unité est classique : $n = 50$ traits $\cdot$ m $m^{-1}$ vaut $5 \cdot 10^{4} m^{-1}$, et le commentaire de
l'en-tête du programme le confirme; utiliser 50 au lieu de $5 \cdot 10^{4}$ décale le résultat de trois ordres
de grandeur. Enfin, le lien avec la partie I (une résolution de 13 c $m^{-1}$ sépare sans peine des bandes
distantes de 350 c $m^{-1}$) est ce qui distingue une copie qui a compris le sujet d'une copie qui l'a subi.

**FIN**
