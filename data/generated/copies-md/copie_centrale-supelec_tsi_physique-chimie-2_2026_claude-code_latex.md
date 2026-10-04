# Centrale-Supélec 2026 — Physique-chimie 2 — filière TSI

« Faire face aux inondations »

Copie rédigée
## Présentation de l'épreuve

Le sujet décline un même fil directeur — la protection contre les inondations — en trois problèmes strictement indépendants, qui balaient presque tout le programme de TSI2. La partie A
étudie une barrière anti-inondation « passive » : la poussée de l'eau relève seule la plaque, et l'on
montre que l'équilibre disparaît brutalement au-delà d'un angle critique (statique des fluides, moment d'une force, stabilité d'un équilibre). La partie B construit un capteur de niveau : une sonde
coaxiale dont la résistance varie comme $1/h$ (théorème de Gauss, loi d'Ohm locale) est insérée dans
un multivibrateur astable à ALI, de sorte que la hauteur d'eau se lit sur une période (comparateur
à hystérésis, circuit $RC$). La partie C suit la cartouche de $CO_{2}$ d'un gilet de sauvetage : déclenchement par dissolution d'une pastille de sel (thermochimie, calorimétrie, modèle électrostatique du
cristal), gonflage (gaz parfait, poussée d'Archimède), puis liquéfaction industrielle du $CO_{2}$ lue sur
un diagramme des frigoristes.

Aucun rapport de jury n'existe pour la session 2026 : il paraît à l'automne. Les blocs « Commentaire du
correcteur » de ce document ne s'appuient donc sur aucune source extérieure — ils signalent les pièges
intrinsèques de chaque question et le point de programme mis en jeu.
## Carte stratégique

Structure. 48 questions, trois parties indépendantes de poids très inégal : A (Q1–Q9), B (Q10–
Q26), C (Q27–Q48). La partie C représente à elle seule 22 questions, dont 9 pour la seule liquéfaction.
Trois questions à prise d'initiative (numéro souligné dans l'énoncé) : Q26 (exploitation
de l'oscillogramme), Q31 (bilan calorimétrique), Q48 (coût électrique). Elles demandent d'écrire la
démarche avant le calcul; ce sont aussi les seules qui exigent de relier plusieurs résultats antérieurs.

Ordre de traitement conseillé.
1. Partie A en premier : neuf questions, aucune donnée extérieure, un seul calcul d'intégrale (Q3)
et une seule dérivation (Q6). Q7–Q9 sont qualitatives et se traitent vite si Q5 est juste.
2. Partie B, section I (Q10–Q16) : quatre questions de cours quasi immédiates (Gauss, loi d'Ohm
locale, capacité) puis deux approximations à justifier numériquement — c'est là qu'on gagne ou
perd les points.
3. Partie C, section I (Q27–Q36) : thermochimie et cristal, indépendantes du reste, très rentables.
4. Partie B, section II (Q17–Q26) : l'astable. Q22–Q25 s'enchaînent mécaniquement; Q26 les
réunit toutes.
5. Partie C, sections II et III : garder la liquéfaction pour la fin, car tout y dépend de six lectures
sur le document-réponse; une lecture fausse contamine Q43 à Q48.
Questions charnières (une erreur s'y propage) : Q5 (relation d'équilibre, utilisée en Q6–Q8),
Q15 (expression de $R_{sonde}$, utilisée en Q17, Q22 et Q26), Q42 (placement des six points, qui commande Q43 à Q48).

## Partie A — Barrière anti-inondation passive

$x$
$B$

air ( $P_{0}$)
$y \vec{g} M(x)$

$d\vec F$ eau $h$

$\frac{\theta}{(Oz)}$

$A$

**Figure 1** – Plaque inclinée : l'eau, présente du côté $-\vec{e}_{y}$, exerce sur la partie mouillée ( $0 \leq x \leq$
$h/sin\theta$) une force résultante dirigée selon $+\vec{e}_{y}$, dont l'intensité décroît linéairement avec l'altitude.
### Q1

**Stratégie.** L'eau est au repos dans le référentiel terrestre galiléen : la relation de la statique des
fluides s'applique. Le fluide étant incompressible et le champ de pesanteur uniforme, la pression est
affine en l'altitude; il ne reste qu'à exprimer l'altitude de $M(x)$.
**Rédaction.** On repère l'altitude $z$ à partir du sol. Pour un fluide au repos dans le champ
de pesanteur uniforme, $\frac{dP}{dz} = -\rho g$. L'eau étant incompressible ( $\rho$ uniforme), l'intégration donne

$P(z) = P(0) - \rho gz$. À la surface libre, en $z = h$, la pression vaut $P_{0}$ (continuité de la pression à
l'interface avec l'air) :
$P_{eau}(z) = P_{0} + \rho g (h - z).$

Le point $M(x)$ est à la distance $x$ de $A$ le long de la plaque, laquelle fait l'angle $\theta$ avec l'horizontale :
son altitude est $z = xsin\theta$. D'où

$P_{eau}\bigl(M(x)\bigr) = P_{0} + \rho g (h - xsin\theta) ,$ valable pour $0 \leq x \leq \frac{h}{sin\theta}.$

Au-delà ( $x > h/sin\theta$), le point $M(x)$ est au-dessus de la surface libre et n'est plus en contact avec
l'eau. $\square$

**Commentaire du correcteur.** Deux fautes classiques : écrire $P_{0}+\rho gx$ (on oublie la projection
sur la verticale, seule l'altitude intervient) et oublier de préciser le domaine de validité, qui sert
immédiatement en Q3 comme borne d'intégration. La condition de raccordement $P(z = h) = P_{0}$
doit être écrite : c'est elle qui fixe la constante d'intégration.
### Q2

**Stratégie.** Une force pressante élémentaire est normale à la surface, dirigée du fluide vers la
paroi, et de norme $P dS$. La bande a pour aire $dS = \ell dx$; il faut traiter les deux faces de la plaque,
l'eau n'étant présente que sur la face inférieure et seulement sous la ligne d'eau.
**Rédaction.** L'eau occupe le demi-espace du côté $-\vec{e}_{y}$ (figure 2 de l'énoncé) : elle pousse la plaque
selon $+\vec{e}_{y}$. Pour $0 \leq x \leq h/sin\theta$,

$dF\vec_{eau} = P_{eau}(x)\ell dx \vec{e}_{y} = \bigl[P_{0} + \rho g(h - xsin\theta)\bigr]\ell dx \vec{e}_{y} ,$

et $dF\vec_{eau} = \vec0$ pour $x > h/sin\theta$.

L'air, à la pression uniforme $P_{0}$, agit sur la face supérieure (du côté $+\vec{e}_{y}$) sur toute la hauteur
de la plaque, et aussi sur la face inférieure au-dessus de la ligne d'eau. Donc

$dF\vec_{air} = -P_{0} \ell dx \vec{e}_{y} (x \leq h/sin\theta), dF\vec_{air} = \vec0 (x > h/sin\theta).$

La résultante élémentaire sur la bande est donc, sous la ligne d'eau,

$dF\vec = dF\vec_{eau} + dF\vec_{air} = \rho g (h - xsin\theta)\ell dx \vec{e}_{y},$

et elle est nulle au-dessus : les termes en $P_{0}$ se compensent exactement. $\square$

**Commentaire du correcteur.** Le piège est ici l'air : si l'on n'écrit son action que sur la face
supérieure, on trouve une force résiduelle $-P_{0}\ell dx\vec{e}_{y}$ au-dessus de la ligne d'eau, qui donnerait en Q3
un moment parasite proportionnel à $P_{0}$. Or le résultat imposé par l'énoncé ne contient pas $P_{0}$ : c'est
le contrôle à faire avant de poursuivre. La pression atmosphérique s'élimine parce qu'elle s'exerce
des deux côtés.
### Q3

**Stratégie.** On somme les moments élémentaires par rapport à $(Oz)$. La bande étant située en
$x\vec{e}_{x}$ et la force portée par $\vec{e}_{y}$, le bras de levier est simplement $x$. L'intégrale ne porte que sur la partie
mouillée.
**Rédaction.** La base $(\vec{e}_{x},\vec{e}_{y},\vec{e}_{z})$ est directe. Le moment élémentaire par rapport à l'axe $(Oz)$ de
la force $dF\vec = dF \vec{e}_{y}$ appliquée en $x\vec{e}_{x}$ vaut

$d\mathcal{M} = \bigl(x\vec{e}_{x} \wedge dF \vec{e}_{y}\bigr) \cdot \vec{e}_{z} = xdF.$

D'après Q2, $dF = \rho g(h - xsin\theta)\ell dx$ pour $x \leq h/sin\theta$ et $dF = 0$ au-delà. En supposant la plaque
non entièrement immergée, c'est-à-dire $h/sin\theta \leq L$ (condition vérifiée plus bas), il vient

$h /_{sin\theta0} \bigl[h h_{/sin\theta0}$
$\mathcal{M} \rho g( h- x sin\theta)\ell dx= \rho g\ell \frac{x2^{2}}{-} s \frac{in\theta x3^{3}}{\bigr]}$
$\int^{flu ide=} x =$

$\rho g\ell \frac{3^{2}}{sin2^{\theta} -} h \frac{3^{3}}{sin2^{\theta} \bigr)} \rho g\ell h \frac{3^{s}}{in2^{\theta} \bigl(} \frac{2}{-} 1 \frac{3}{\bigr)} \mathcal{M}$
$\bigl(h = 1 .$

$fl_{ui de=1} 6 \frac{\rho}{g} \ell h 3 \frac{s^{i}}{n2\theta^{>} 0}$ C e

mo mentes tpo sitif:i l te ndbi enàr e leverla pl aque(à au gmenter $\theta$) .Do
mainede va lidité.L' expresession suppose que la ligne d'eau coupe la plaque, soit $h \leq Lsin\theta$.
En combinant avec la relation d'équilibre établie en Q5 ( $h^{3} = 3\frac{mL}{\rho\ell} cos\theta sin^{2} \theta$), cette condition
s'écrit $3\frac{mL}{\rho\ell} cos\theta sin^{2} \theta \leq L^{3} sin^{3} \theta$, soit $tan\theta \geq \frac{3m}{\rho\ell L^{2}} = 0,20$, c'est-à-dire $\theta \geq 11^{\circ}$ : elle est largement
satisfaite au voisinage de la position critique $\theta_{0} \simeq 55^{\circ}$ étudiée dans la suite. $\square$

**Commentaire du correcteur.** Trois écueils : intégrer jusqu'à $L$ au lieu de $h/sin\theta$ (l'énoncé le
sanctionne de lui-même, on ne retrouve pas la formule imposée); oublier le facteur $\ell$; et confondre
$dF$ et sa projection. Le calcul est court, mais c'est un « montrer que » : les deux bornes et la valeur
des deux primitives doivent apparaître. Le contrôle de signe (moment moteur, $> 0$) et le contrôle
d'homogénéité ( $\rho g\ell h^{3}$ est bien en $N \cdot m$) coûtent deux lignes et sécurisent la suite.
### Q4

**Stratégie.** Le poids s'applique au centre d'inertie $G$, milieu de $AB$ puisque la masse est uniformément répartie sur une plaque rectangulaire. On calcule le moment par rapport à $(Oz)$ dans le
repère fixe.

**Rédaction.** La masse étant uniformément répartie, $G$ est le milieu de la plaque : $A\vec G = \frac{L}{2}\vec{e}_{x}$,
soit dans le repère fixe $A\vec G = \frac{L}{2}(cos\theta,sin\theta,0)$. Le poids vaut $P\vec = (0,-mg,0)$. D'où

$\mathcal{M}_{poids} = \bigl(A\vec G \wedge P\vec\bigr) \cdot \vec{e}_{z} = \frac{L}{2} cos\theta \times (-mg) - \frac{L}{2} sin\theta \times 0,$

$\mathcal{M}_{poids} = -\frac{1}{2} mg L cos\theta < 0$

Le signe négatif traduit que le poids tend à rabattre la plaque vers le sol (à diminuer $\theta$), ce qui est
physiquement attendu. $\square$
**Commentaire du correcteur.** Erreur la plus fréquente : écrire $-\frac{mgL}{2} sin\theta$. Le bras de levier du
poids est la distance horizontale de l'axe au point d'application, soit $\frac{L}{2} cos\theta$ ; on peut le vérifier sur
les cas limites, $\theta = 90^{\circ}$ (plaque verticale : le poids passe par l'axe, moment nul) et $\theta = 0$ (moment
maximal). L'énoncé demande le moment, pas sa valeur absolue : le signe fait partie de la réponse.
### Q5

**Stratégie.** La plaque est un solide en rotation autour de l'axe fixe $(Oz)$. À l'équilibre, la somme
des moments par rapport à cet axe est nulle; la liaison pivot étant parfaite, son moment est nul par
définition.
**Rédaction.** Le système est la plaque, soumise à : son poids, les forces pressantes de l'eau et de
l'air, et l'action de la liaison pivot. La liaison étant parfaite, son moment par rapport à $(Oz)$ est nul.
L'équilibre dans le référentiel terrestre galiléen impose

$\mathcal{M}_{flu ide+} \mathcal{M} p_{oids=} 0 \Leftarrow \Rightarrow1 \frac{6}{\rho}g\ell h\frac{3^{s}}{in2^{\theta} =} 1 \frac{2}{m}gLcos\theta.g$

$/ =0$ 0 se simplifie; en multipliant par $\frac{6sin^{2} \theta}{\rho\ell}$ puis en divisant par $3mL/(\rho\ell)$ :

$h^{3} = 3 \frac{mL}{\rho\ell} cos\theta sin^{2} \theta \Leftarrow\Rightarrow cos\theta sin^{2} \theta = \frac{1}{3} \frac{\rho\ell}{mL} h^{3},$

et comme $sin^{2} \theta = 1 - cos^{2} \theta$ :

$cos\theta \bigl(1 - cos^{2} \theta\bigr) = \frac{1}{3} \frac{\rho\ell}{mL} h^{3}$

$\square$

**Commentaire du correcteur.** Il faut dire pourquoi la liaison pivot ne contribue pas — «
parfaite » signifie précisément que sa puissance, donc son moment autour de l'axe, est nulle. C'est
une justification d'une ligne, mais elle est attendue. Vérification utile : $\rho\ell h^{3}/(mL)$ est sans dimension
(rapport de deux masses), le membre de gauche aussi.
### Q6

**Stratégie.** La relation d'équilibre donne $h$ comme fonction explicite de $\theta$ ; $t \mapsto t^{1/3}$ étant strictement croissante sur $\mathbb{R}^{+}$, maximiser $h$ revient à maximiser $f(\theta) = cos\theta sin^{2} \theta$. Le changement de
variable $u = cos\theta$ transforme la dérivation en une équation du second degré.
**Rédaction.** D'après Q5, $h(\theta) = \Bigl(3\frac{mL}{\rho\ell}\Bigr)^{1/3} \bigl(cos_{2}\theta sin^{2} \theta\bigr)^{1/3}$ sur $]0, \frac{\pi}{2}[$. La fonction cube-racine

étant strictement croissante, $h$ et $f : \theta \mapsto cos\theta sin \theta$ atteignent leur maximum au même point.
Posons $u = cos\theta \in]0,1[$ :

$f = u(1 - u^{2}) = u - u^{3}, \frac{df}{du} = 1 - 3u^{2}.$

$\sqrt{3} \sqrt{3}$
Cette dérivée s'annule pour $u = 1/$ (la racine négative est exclue), est positive pour $u < 1/$ et
négative au-delà : $f$ y admet donc un maximum. Comme $\theta \mapsto cos\theta$ est strictement décroissante, $h$
est maximale pour

$cos\theta_{0} = \sqrt{3}\frac{1}{3} =\Rightarrow \theta_{0} = arccos\bigl(\surd1 \bigr) \simeq 54,7^{\circ}$

Valeur associée : $sin^{2} \theta_{0} = 2/3$, donc $h_{max} = \bigl(3\times\frac{200\times1,00}{1,00\cdot10^{3}\times3,00}\times\surd\frac{1}{3}\times\frac{2}{3}\bigr)^{1/3} = (7,70\cdot10^{-2})^{1/3} = 0,425 m$,
en accord avec le maximum lu sur la figure 3. $\square$

$0.5$
$h_{max} = 0,425$ m
$0.4$

) $0.3$
m(
$h 0.2$

$0.1 h(\theta)$ à l'équilibre
$\theta_{0} = 54,7^{\circ}$
$0$
$0 20 40 60 80$
$\theta$ (degrés)

**Figure 2** – Hauteur d'eau à l'équilibre en fonction de l'inclinaison, tracée à $\surd$ rtir de la relation de
$\frac{pa}{3}$
Q5 avec les données de l'énoncé. Le maximum est atteint en $\theta_{0} = arccos(1/ )$.

**Commentaire du correcteur.** La faute à éviter est de dériver $h$ directement, ce qui alourdit
inutilement le calcul : il faut dire pourquoi maximiser $cos\theta sin^{2} \theta$ suffit (stricte croissance de $x \mapsto$
$x^{1/3}$). Il faut aussi justifie $\sqrt{3}$ r qu'il s'agit d'un maximum et non d'un simple point critique (signe de la
dérivée). Enfin $arccos(1/ )$ n'est pas $45^{\circ}$ : la valeur numérique doit être donnée, et le recoupement
avec la figure 3 est gratuit.
### Q7

**Stratégie.** À hauteur $h = h(\theta_{0})$ fixée, les deux moments sont des fonctions explicites de $\theta$ :
$\mathcal{M}$ a $m_{flu}b_{i}i_{d}g_{e}u_{=}$ ï $K$ té;$/$ d $s$ e $i$ u $n$ x $2^{\theta}$ vθaleetur $\vert$ s $\mathcal{M}$ n $u_{po}m_{id}é_{s}$ r $\vert$ i $=$ que $\frac{mgL}{2}$ s co $c$ n $o$ c $s$ lu $\theta$ e.nLt.eur comportement quand $\theta \rightarrow 90^{\circ}$ les distingue sans

**Rédaction.** On pose $h = h(\theta_{0}) = 0,425$ m, d'où $K = \frac{1}{6}\rho g\ell h^{3} = \frac{1}{6} \times 1,00 \cdot 10^{3} \times 9,81 \times 3,00 \times$
$7,70 \cdot 10^{-2} = 3,8 \cdot 10^{2} N \cdot m$ et

$\mathcal{M}_{flu ide(}\theta)= K \frac{s}{in2^{\theta} ,}\vert \mathcal{M}p_{oids\vert}(\theta)= m \frac{gL2}{c} os\theta= 2 \frac{00\times 9 ,81\times 1 ,002}{c} os\theta= 9 81cos\theta( N\cdot m ).$.

A $>$ porig $0$ dusm.0e.nLtaqcuoaulirtbaetifq.uQi udaéncrdoî $\theta$ t $\rightarrow$ le p $9$ l $0u^{\circ}$ s, v $\vert\mathcal{M}$ it $e^{p}e^{o}t^{ids}$ p $\vert$ a $\rightarrow$ sse $0$ le(lpelupsoibdasspaaussxegpraarndl'saxaen)glaelsoresstqudeon $\mathcal{M}$ c $c^{flu}e^{i}l^{d}l^{e}e^{\rightarrow}$ d $K$ u

$981$ V $\times$ ér $0$ i$,$ fi $7$ c $0$ a $7$ tio $=$ n $6$ n$,$ u $9$ m $\cdot$ é $1$ r $0i_{2}$ quNe. $\cdot$ mEn; e $\theta$ n $=\theta 4=5^{\circ}6$: $5_{\circ}\mathcal{M}:_{flu}\mathcal{M}_{ide=} 3 ,38\cdot 1,08\cdot2^{/}100,250_{/}00=,8271=,64\cdot 1,062\cdot^{2}1$ N $02\cdot m_{2}$ eett $\vert\vert\mathcal{M}\mathcal{M}_{poids}\vert\vert ==$

$flu ide= poids$
$981 \times 0,423 = 4,2 \cdot 10^{2}$ N $\cdot$ m. Ces valeurs sont exactement celles lues sur la figure 4 pour la courbe 2
(760 puis 460) et la courbe 1 (695 puis 420).

courbe 1 $= \vert\mathcal{M}_{poids}\vert,$ courbe 2 $= \mathcal{M}_{flu idee}$

O $n_{\prime}$ note de plus que les deu $x_{\mathcal{M}}$ courbes sont tangentes en $\theta_{0}$ et non simplement sécantes : en effet
$= \sqrt{c}$:
$\frac{\mathcal{M}_{flu ide\mathcal{M}}}{fl_{ui de=-}} 2 t\frac{a}{n\theta et} \vert\mathcal{M} \frac{po_{ids\vert\prime}\vert}{po_{ids\vert=}-} t an\theta$,qu ico ïncidentlo rsque $ta n2\theta 2$ , so it $co s\theta=1 / 3$ ' estpr

écisément $\theta0 ._{\square}4 5$

$u_{id e=K/} s in2\theta(^{c}$ o urbe2) $\vert \mathcal{M}p$
$fl\mathcal{M} 0\theta$ ( $oids\vert=mg L \frac{2co}{s}$ i $\theta$ (co urbe1) $\theta 0$ F

) g
m $\cdot$
N $070$
(t
n
e
m $060$

$050$
$50 55 60 65 40$
d egrés)mo

**u** pa **re** rt **3** o**–** ut **L**, **e** avsecdeéugaxlmiotéxamuesneutlsàp $h$ o $=$ in $h$ t $(\theta$ . $\theta0)_{c}$ o nstante.El Elles sont tangentes en $\theta_{0}$ : $\mathcal{M}_{flu ide\geq} \vert \mathcal{M}p_{oids\vert}$ |

$0$

**Commentaire du correcteur.** « En le justifiant » interdit de se contenter d'une affirmation : la
comparaison des limites en $90^{\circ}$ ou deux applications numériques constituent la justification attendue.
Attention à ne pas raisonner sur la seule concavité apparente : sur un intervalle de $20^{\circ}$, $cos\theta$ paraît
presque affine et $1/sin^{2} \theta$ à peine courbée, l'œil seul ne tranche pas.
### Q8

**Stratégie.** Étudier la stabilité, c'est examiner le signe du moment résultant lorsqu'on écarte la
plaque de sa position d'équilibre à hauteur d'eau fixée. On dispose de deux lectures : le critère local
(signe de la dérivée du moment résultant) et la lecture graphique de la figure 4.
**Rédaction.** À hauteur $h$ fixée, le moment résultant s'écrit

$\Gamma(\theta) = \mathcal{M}_{flu ide+} \mathcal{M} p_{oids=} \rho \frac{g\ell h3^{6}}{sin2^{\theta} -} m \frac{gL2}{c} os\theta.$.

En une position d'équilibre $\theta_{e}$ on a $\Gamma(\theta_{e}) = 0$, c'est-à-dire $\frac{\rho g\ell h^{3}}{6} = \frac{mgL}{2} cos\theta_{e} sin^{2} \theta_{e}$. En dérivant $\Gamma$
puis en y reportant cette égalité :

$\Gamma^{\prime}(\theta) = -\frac{\rho g\ell h^{3}}{3} \frac{cos\theta}{sin^{3} \theta} + \frac{mgL}{2} sin\theta =\Rightarrow \Gamma^{\prime}(\theta_{e}) = \frac{mgL}{2} \bigl(sin\theta_{e} - \frac{2cos \theta_{e}}{sin\theta_{e}}^{2}\bigr) = \frac{mgL}{2} \frac{1 - 3cos \theta_{e}}{sin\theta_{e}}^{2}.$

— Si $\theta_{e} < \theta_{0}$, alors $cos^{2} \theta_{e} > 1/3$ et $\Gamma^{\prime}(\theta_{e}) < 0$ : un écart $\delta\theta > 0$ crée un moment résultant négatif,
qui ramène la plaque. L'équilibre est **stable**.
— Si $\theta_{e} > \theta_{0}$, alors $\Gamma^{\prime}(\theta_{e}) > 0$ : le moment résultant a le signe de l'écart, il l'amplifie. L'équilibre
est **instable**.
Physiquement, au-delà de $\theta_{0}$ le moment du poids décroît (bras de levier $\frac{L}{2} cos\theta$) plus vite que celui
de l'eau ne peut le suivre : dès que $\theta$ augmente, la poussée l'emporte, ce qui augmente encore $\theta$, etc.
— l'écart diverge et la plaque bascule d'un coup jusqu'à la butée à $90^{\circ}$.
La figure 4 illustre le même fait à $h = h(\theta_{0})$ constante. Avec $K = \frac{mgL}{2} cos\theta_{0} sin^{2} \theta_{0}$,

$2 2$
$\Gamma(\theta) = \frac{mgL}{2} \frac{cos\theta_{0} sin \theta_{0} - cos\theta sin \theta}{sin^{2} \theta} \geq 0,$

puisque $\theta_{0}$ maximise $\theta \mapsto cos\theta sin^{2} \theta$ (Q6), avec égalité pour le seul $\theta = \theta_{0}$ : la courbe 2 est partout
au-dessus de la courbe 1 et les touche en $\theta_{0}$. L'équilibre y est donc limite : la moindre augmentation
de $\theta$ laisse un moment résultant strictement positif, et l'écart entre les deux courbes ne fait que
croître ensuite. $\square$

**Commentaire du correcteur.** Le raisonnement doit se faire à $h$ fixée : c'est la précaution
explicitement prise par l'énoncé (« hauteur supposée maintenue constante par un dispositif annexe
»). Conclure « instable car $h$ diminue » est un contresens. Le critère correct est le signe de $d\Gamma/d\theta$ ;
un raisonnement purement graphique est acceptable à condition de dire dans quel sens l'écart des
courbes pousse la plaque.
### Q9

**Stratégie.** Deux phrases, l'une sur le service rendu, l'autre sur le prix à payer, en restant sur la
fonction du dispositif : protéger une entrée de parking sans énergie ni intervention.
**Rédaction.** Avantage. Le basculement est un « tout ou rien » : dès que la hauteur d'eau
atteint le seuil $h_{max} = 0,43$ m, la barrière se dresse complètement et atteint la position verticale,
la plus protectrice, sans énergie ni intervention humaine. Elle ne reste jamais dans une position
intermédiaire, inefficace, où l'eau passerait par-dessus; le déploiement est de plus quasi instantané,
ce qui convient à une crue soudaine.
Inconvénient. Ce mouvement est brutal et incontrôlé : la plaque (200 kg) vient percuter la butée,
ce qui fatigue la liaison pivot et présente un danger pour toute personne ou tout véhicule se trouvant
sur le passage. Le seuil de déclenchement est en outre figé par la construction ( $m$, $L$, $\ell$) : on ne
peut ni le régler, ni maintenir volontairement la barrière à un angle intermédiaire, ni empêcher un
déclenchement intempestif si l'eau stagne au seuil. $\square$

**Commentaire du correcteur.** Question courte : deux arguments suffisent, mais ils doivent
être liés à l'instabilité démontrée en Q8, pas à la barrière en général (« c'est écologique » ne répond
pas à la question). Citer l'ordre de grandeur du seuil (43 cm) et la masse en jeu ancre la réponse
dans le problème.
## Partie B — Capteur de niveau d'eau

**I — Sonde de mesure**

$(Oz)$
$R_{2}$

$C_{a}$
air : $\gamma0$
$\epsilon_{0} Ra$

$C_{e}$
$H$ cyl. $R1$ cyl. $R2$

eau : $\gamma eau h Re$
$\epsilon0\epsilon r$
les quatre dipôles sont en parallèle
$R_{1}$ (même tension $U$ entre les cylindres)

**Figure 4** – Coupe de la sonde partiellement remplie et modèle électrique associé : la tranche d'eau
(hauteur $h$) et la tranche d'air (hauteur $H - h$) sont soumises à la même différence de potentiel,
donc associées en parallèle.

### Q10

**Stratégie.** En régime permanent, l'intensité qui traverse toute surface entourant le cylindre
intérieur est la même : on écrit le flux de $\vec{\jmath}$ à travers un cylindre coaxial de rayon $r$.
**Rédaction.** Soit $\Sigma_{r}$ le cylindre coaxial de rayon $r \in]R_{1},R_{2}[$ et de hauteur $H$. En négligeant les
effets de bord, $\vec{\jmath} = j(r)\vec{e}_{r}$ est uniforme sur $\Sigma_{r}$ et normal à celle-ci; les bases du cylindre ne sont pas
traversées. Le régime étant permanent, l'intensité traversant $\Sigma_{r}$ est indépendante de $r$ et vaut $I$ :

$I = \int_{\Sigma r}\int \vec{\jmath}\cdot dS\vec = j(r) \times 2\pi rH =\Rightarrow j(r) = \frac{I}{2\pi rH}$

$\square$

**Commentaire du correcteur.** La surface latérale $2\pi rH$ dépend de $r$ : c'est tout l'intérêt de
la géométrie cylindrique, et c'est ce qui produira le $ln(R_{2}/R_{1})$. Écrire $j = I/S$ avec $S$ constante
conduit à une résistance en $(R_{2} - R_{1})$, incompatible avec la forme demandée en Q11.
### Q11

**Stratégie.** La loi d'Ohm locale donne $E\vec$ à partir de $\vec{\jmath}$; la tension s'obtient en circulant le long
d'un rayon, et l'on identifie le coefficient de proportionnalité à $I$.
**Rédaction.** Dans l'air, $\vec{\jmath} = \gamma_{0}E\vec$, donc $E\vec = \frac{I}{2\pi\gamma_{0}Hr} \vec{e}_{r}$. Le champ électrostatique dérive du

potentiel, $E\vec = --g-ra\rightarrow dV$ , donc en circulant sur un rayon de $R_{1}$ vers $R_{2}$ :

$U = V_{1} - V_{2} = \int_{R1}^{R2} E\vec \cdot d\vec{r} = \int_{R1}^{R2} \frac{I}{2\pi\gamma_{0}H} \frac{dr}{r} = \frac{I}{2\pi\gamma_{0}H} ln\frac{R_{2}}{R_{1}}.$

La tension est proportionnelle à $I$ : c'est bien la loi d'Ohm $U = R_{0}I$, avec

$R_{0} = \frac{ln(R_{2}/R_{1})}{2\pi\gamma_{0}H}$

Application numérique de contrôle (avec $H \sim 0,2$ m) : $R_{0} \sim 1,1/(2\pi \times 10^{-12} \times 0,2) \approx 9 \cdot 10^{11} \Omega$ :
l'air est un isolant, la sonde vide ne conduit pratiquement pas. $\square$

**Commentaire du correcteur.** L'ordre des bornes fixe le signe : circuler de $R_{1}$ vers $R_{2}$ donne
$V_{1} - V_{2}$, conformément à la définition de $U$ dans l'énoncé. Une erreur de signe donnerait $R_{0} < 0$. Le
résultat ne dépend que du rapport $R_{2}/R_{1}$, ce qui doit paraître naturel : $ln$ n'accepte qu'un argument
sans dimension.
### Q12

**Stratégie.** Symétries et invariances d'abord, théorème de Gauss ensuite, sur la même surface
cylindrique qu'en Q10.
**Rédaction.** La distribution (deux cylindres coaxiaux uniformément chargés en surface), effets
de bord négligés, est invariante par translation selon $\vec{e}_{z}$ et par rotation autour de $(Oz)$; tout plan
contenant $(Oz)$ et tout plan perpendiculaire à $(Oz)$ sont plans de symétrie. Le champ est donc radial
et ne dépend que de $r$ : $E\vec = E(r)\vec{e}_{r}$.

Appliquons le théorème de Gauss à la surface fermée constituée du cylindre de rayon $r \in]R_{1},R_{2}[$
et de hauteur $H$ fermé par ses deux bases. Le flux à travers les bases est nul ( $E\vec \perp dS\vec$); la charge
intérieure est $Q$ (celle de l'armature interne) :

$E(r) \times 2\pi rH = \frac{Q}{\epsilon_{0}} =\Rightarrow E\vec = \frac{Q}{2\pi\epsilon_{0}H r} \vec{e}_{r}$

Le champ est bien dirigé de l'armature positive vers l'armature négative. $\square$

**Commentaire du correcteur.** L'étude des symétries n'est pas décorative : c'est elle qui autorise
à sortir $E$ de l'intégrale. Le programme demande explicitement d'« utiliser le théorème de Gauss
pour déterminer le champ dans des situations à haut degré de symétrie » : la surface de Gauss doit
être décrite (forme, rayon, hauteur) et la charge intérieure identifiée.
### Q13

**Stratégie.** Rappeler la définition avec les conventions, en insistant sur le fait que $Q$ est la charge
de l'armature portée au potentiel le plus élevé.
**Rédaction.** Un condensateur est constitué de deux armatures portant des charges opposées $+Q$
et $-Q$. La charge de l'armature et la tension entre armatures sont proportionnelles; le coefficient
est la capacité $C$ :
$Q = C U$ soit $C = \frac{Q}{U},$

où $Q$ est la charge de l'armature 1 et $U = V_{1}-V_{2}$ la tension orientée de l'armature 1 vers l'armature
2, c'est-à-dire la convention récepteur (figure ci-dessous). $C$ est positive et s'exprime en farads. $\square$

$C = \frac{Q}{U}$

$+Q -Q$
$i$
$V_{1} V_{2}$

$U = V_{1} - V_{2} > 0$

**Figure 5** – Condensateur en convention récepteur : le courant $i = dQ/dt$ entre par l'armature
portant $+Q$, celle qui est au potentiel le plus élevé.

**Commentaire du correcteur.** La question vaut par la précision des conventions : sans schéma
orienté, $C = Q/U$ n'a pas de sens univoque (on pourrait aussi bien écrire $C = -Q/U$). Il faut donc
fléchier $U$ et préciser à quelle armature se rapporte $Q$.
### Q14

**Stratégie.** On circule le champ de Q12 entre les armatures pour obtenir $U$, puis on applique la
définition de Q13.

**Rédaction.**

$U = V_{1} - V_{2} = \int_{R1}^{R2} E\vec \cdot d\vec{r} = \frac{Q}{2\pi\epsilon_{0}H} \int_{R1}^{R2} \frac{dr}{r} = \frac{Q ln(R_{2}/R_{1})}{2\pi\epsilon_{0}H},$

d'où, par $C_{0} = Q/U$ :
$C_{0} = \frac{2\pi\epsilon_{0}H}{ln(R_{2}/R_{1})}$

$\square$ On remarque au passage que $R_{0}C_{0} = \epsilon_{0}/\gamma_{0}$ : le produit ne dépend ni de la géométrie ni des
dimensions, seulement du milieu. Ce résultat resservira en Q17.
**Commentaire du correcteur.** Le rapprochement avec Q11 est immédiat et il faut le faire :
les deux calculs sont la même intégrale. La relation $RC = \epsilon/\gamma$ vaut pour toute géométrie; l'avoir
remarquée ici épargne un calcul en Q17.

### Q15

**Stratégie.** La tranche d'eau et la tranche d'air voient la même tension $U$ entre les deux cylindres :
elles sont associées en parallèle. On somme donc les conductances, puis on compare numériquement
les deux termes.
**Rédaction.** Les deux cylindres sont des conducteurs, donc équipotentiels : la portion de sonde
remplie d'eau (hauteur $h$) et celle remplie d'air (hauteur $H -h$) sont soumises à la même tension $U$.
Elles constituent donc deux conducteurs en parallèle, dont les conductances s'ajoutent. En négligeant
les effets de bord au niveau de l'interface, le calcul de Q11 s'applique à chaque tranche avec sa propre
hauteur et sa propre conductivité :

$G = \frac{1}{R_{sonde}} = \frac{2\pi\gamma_{eau} h}{ln(R_{2}/R_{1})} + \frac{2\pi\gamma_{0} (H - h)}{ln(R_{2}/R_{1})} = \frac{2\pi}{ln(R_{2}/R_{1})}\Bigl[\gamma_{eau}h + \gamma_{0}(H - h)\Bigr].$

Comparons les deux termes : $\frac{\gamma_{0}(H - h)}{\gamma_{eau}h} = \frac{\gamma_{0}}{\gamma_{eau}} \cdot \frac{H - h}{h}$ avec $\frac{\gamma_{0}}{\gamma_{eau}} = \frac{1,0 \cdot 10^{-12}}{2,0 \cdot 10^{-2}} = 5\cdot10^{-11}$. Comme

$h$ et $H$ sont du même ordre de grandeur, $(H - h)/h$ est de l'ordre de l'unité et le rapport vaut
environ $5 \cdot 10^{-11} \ll 1$ : la conduction dans l'air est totalement négligeable. Il reste

$R_{sonde} \simeq \frac{ln(R_{2}/R_{1})}{2\pi\gamma_{eau}} \cdot \frac{1}{h}$

$\square$

**Commentaire du correcteur.** Deux points sont exigibles : dire pourquoi les deux tranches
sont en parallèle (les armatures sont équipotentielles, la tension est commune) — une association en
série donnerait un résultat faux — et chiffrer l'approximation. « L'air est isolant » sans le rapport
$5 \cdot 10^{-11}$ n'est pas une justification. C'est l'inverse de la résistance, la conductance, qui s'ajoute ici.
### Q16

**Stratégie.** Même découpage, mais pour les capacités : deux condensateurs en parallèle, dont les
capacités s'ajoutent. L'approximation est cette fois beaucoup moins brutale et mérite d'être discutée.
**Rédaction.** Les deux tranches forment deux condensateurs de même tension $U$, donc en parallèle : leurs capacités s'ajoutent. Le calcul de Q14, mené avec $\epsilon_{0}\epsilon_{r}$ dans l'eau et $\epsilon_{0}$ dans l'air,
donne $\Bigl[ \Bigr]$
$C = \frac{2\pi\epsilon_{0}\epsilon_{r} h}{ln(R_{2}/R_{1})} + \frac{2\pi\epsilon_{0} (H - h)}{ln(R_{2}/R_{1})} = \frac{2\pi\epsilon_{0}}{ln(R_{2}/R_{1})} \epsilon_{r}h + (H - h) .$

Le rapport des deux termes vaut $\frac{H - h}{\epsilon_{r}h}$ ; avec $\epsilon_{r} = 80$ et $h$, $H$ du même ordre de grandeur, il est

de l'ordre de $1/80 \approx 1\%$, donc négligeable :

$C_{sonde} \simeq \frac{2\pi\epsilon_{0}\epsilon_{r}}{ln(R_{2}/R_{1})} h$

$\square$

**Commentaire du correcteur.** L'approximation est ici bien moins confortable qu'en Q15 : elle
repose sur le seul facteur $\epsilon_{r} = 80$ et sur l'hypothèse explicite « $h$ et $H$ du même ordre de grandeur ».
Elle tomberait en défaut pour une sonde presque vide ( $h \ll H$) — précisément le cas où le capteur
doit détecter les premiers centimètres d'eau. Le signaler est une marque de rigueur; l'inverser (croire
que $\epsilon_{r}$ joue le même rôle que $\gamma_{eau}/\gamma_{0}$) en est une de précipitation.

**II — Circuit électronique de mesure**

$-$ sonde

$e(t) +$
$s(t) C$
$R R$

**Figure 6** – Le multivibrateur astable : à gauche un comparateur à hystérésis inverseur ( $V^{+} = s/2$
par le pont diviseur, $V^{-} = e$), à droite la charge-décharge de $C$ à travers la sonde. La tension $e$ est
celle aux bornes de $C$.
### Q17

**Stratégie.** Comparer les deux termes de l'admittance de l'association parallèle. Le produit
$R_{sonde}C_{sonde}$ se calcule sans connaître $h$ : c'est le temps de relaxation du milieu.
**Rédaction.** L'association parallèle a pour admittance complexe $Y = \frac{1}{R_{sonde}} + jC_{sonde}\omega$. Elle se

réduit à $R_{sonde}$ si $C_{sonde}\omega \ll 1/R_{sonde}$, c'est-à-dire si $R_{sonde}C_{sonde} \omega \ll 1$. Or, avec Q15 et Q16, le
facteur $h$ et le facteur $ln(R_{2}/R_{1})$ se simplifient :

$R_{sonde}C_{sonde} = \frac{ln(R_{2}/R_{1})}{2\pi\gamma_{eau}h} \times \frac{2\pi\epsilon_{0}\epsilon_{r}h}{ln(R_{2}/R_{1})} = \frac{\epsilon_{0}\epsilon_{r}}{\gamma_{eau}} = \frac{8,85 \cdot 10^{-12} \times 80}{2,0 \cdot 10^{-2}} = 3,5 \cdot 10^{-8} s.$

Pour $f \sim 1$ kHz, $\omega = 2\pi f \sim 6,3 \cdot 10^{3}$ rad $\cdot s^{-1}$ et

$R_{sonde}C_{sonde} \omega \simeq 3,5 \cdot 10^{-8} \times 6,3 \cdot 10^{3} = 2,2 \cdot 10^{-4} \ll 1.$

La branche capacitive est donc parcourue par un courant $2 \cdot 10^{-4}$ fois plus faible que la branche
résistive :
la sonde se comporte comme la seule résistance $R_{sonde}$

A posteriori : la fréquence d'oscillation trouvée en Q26 vaut $5,3$ kHz, ce qui donne $R_{sonde}C_{sonde}\omega \simeq$
$1,2 \cdot 10^{-3}$, toujours très petit devant 1 — l'hypothèse est cohérente. $\square$

**Commentaire du correcteur.** Le point remarquable est que la constante de temps propre de
la sonde ne dépend pas de $h$ : la comparaison est donc valable quel que soit le niveau d'eau. Une
réponse qui compare $R_{sonde}$ et $1/(C_{sonde}\omega)$ en valeurs numériques séparées oblige à se donner un $h$
arbitraire, ce qui affaiblit la démonstration. Attention au sens de l'inégalité : c'est bien un produit
$RC\omega$ petit qui rend la capacité négligeable (elle « ouvre » la branche).
### Q18

**Stratégie.** Chercher, dans le circuit, le seul élément qui puisse fournir de l'énergie en permanence.
**Rédaction.** Les résistances et la sonde sont dissipatives, le condensateur ne fait qu'échanger de
l'énergie sans en produire en moyenne. Seul l'ALI est un composant actif : l'énergie entretenant les
oscillations provient de son **alimentation continue** $\pm V_{cc}$, non représentée sur le schéma, qui fixe
d'ailleurs les tensions de saturation $\pm V_{sat}$. $\square$

**Commentaire du correcteur.** Répondre « le condensateur » est la faute classique : en régime
périodique établi son énergie moyenne est constante, il ne peut donc entretenir aucune oscillation. Il
faut aussi préciser que cette alimentation n'apparaît jamais sur les schémas d'ALI, ce qui n'est pas
une raison de l'oublier.
### Q19

**Stratégie.** Identifier vers quelle entrée la sortie est rebouclée : c'est le signe de la rétroaction qui
décide du régime.
**Rédaction.** La sortie $s$ est reliée à l'entrée $+$ par le pont diviseur des deux résistances $R$ : la
**rétroaction est positive**. Le régime linéaire est alors instable (toute fluctuation de $\epsilon$ est amplifiée
puis renvoyée avec le même signe sur l'entrée $+$, ce qui l'amplifie encore). L'ALI fonctionne donc en
**régime saturé**, $s = \pm V_{sat}$ : c'est un régime non linéaire.
L'entrée $e$ étant appliquée sur la borne $-$ et la rétroaction sur la borne $+$, cette partie du circuit
est un **comparateur à hystérésis (trigger de Schmitt) inverseur**. $\square$

**Commentaire du correcteur.** Il faut nommer les deux choses demandées (le régime **et** le
montage) et justifier la première par le signe de la rétroaction. Le qualificatif « inverseur » n'est pas
cosmétique : il annonce le sens de parcours du cycle de la Q21 et le fait que $s$ bascule vers $-V_{sat}$
quand $e$ croît.
### Q20

**Stratégie.** L'ALI étant idéal, ses courants d'entrée sont nuls : le pont diviseur n'est pas chargé.
**Rédaction.** L'ALI est idéal : $i^{+} = i^{-} = 0$. Le courant d'entrée sur la borne $+$ étant nul, les
deux résistances $R$ forment un pont diviseur non chargé entre la sortie (potentiel $s$) et la masse :

$V^{+} = \frac{R}{R + R} s = \frac{s}{2}.$

Par ailleurs la borne $-$ est reliée directement à l'armature supérieure de $C$ : $V^{-} = e$. D'où

$\epsilon = V^{+} - V^{-} = \frac{s}{2} - e$

$\square$

**Commentaire du correcteur.** La justification « $i^{+} = 0$ donc pont diviseur » est indispensable :
sans elle, rien n'autorise à ignorer la branche d'entrée. Une erreur courante consiste à écrire $V^{+} =$
$(s + e)/2$ en croyant que le pont relie $e$ à $s$; le schéma montre que la résistance verticale va à la
masse.
### Q21

**Stratégie.** On raisonne par hypothèses successives : on suppose un état de sortie et on cherche à
quelle condition sur $e$ cet état est **compatible** avec le signe de $\epsilon$. Le recouvrement des deux domaines
de compatibilité crée l'hystérésis.
**Rédaction.** En régime saturé, deux états sont possibles, et l'ALI idéal impose $s = +V_{sat}$ si
$\epsilon > 0$, $s = -V_{sat}$ si $\epsilon < 0$.
— **Supposons** $s = +V_{sat}$**.** Alors $\epsilon = \frac{Vsat}{2} - e$, et cet état est cohérent tant que $\epsilon > 0$, soit $e < \frac{V_{sat}}{2}$.

Le basculement se produit donc en $e = +V_{sat}/2$.
— **Supposons** $s = -V_{sat}$**.** Alors $\epsilon = -\frac{Vsat}{2} - e$, cohérent tant que $\epsilon < 0$, soit $e > -\frac{V_{sat}}{2}$. Le

basculement se produit en $e = -V_{sat}/2$.

Conséquences : pour $e < -V_{sat}/2$ seul l'état $+V_{sat}$ est possible; pour $e > +V_{sat}/2$ seul l'état $-V_{sat}$ ;
et pour $-V_{sat}/2 < e < +V_{sat}/2$ les deux états sont compatibles : la sortie dépend de l'histoire du
circuit (fonction mémoire). Le cycle est donc parcouru dans le **sens horaire**, avec deux seuils de
basculement $\pm V_{sat}/2$ et deux niveaux de sortie $\pm V_{sat}$. $\square$

$s$
$+V_{sat}$

$-\frac{V_{sat}}{2}$
$\frac{V_{sat}}{2} e$
$+$

$-V_{sat}$

**Figure 7** – Caractéristique $s(e)$ du comparateur à hystérésis inverseur : cycle parcouru dans le sens
horaire, seuils $\pm V_{sat}/2$, largeur du cycle $V_{sat}$.

**Commentaire du correcteur.** « En détaillant le raisonnement » : le tracé sans le raisonnement
par hypothèses ne vaut rien ici. Les deux erreurs à éviter sont de placer les seuils en $\pm V_{sat}$ (on oublie
le pont diviseur) et d'orienter le cycle dans le sens trigonométrique (ce serait le cas d'un montage
non inverseur, où $e$ attaque la borne $+$). Les « grandeurs utiles » réclamées sur les deux axes sont
les quatre valeurs $\pm V_{sat}$ et $\pm V_{sat}/2$.
### Q22

**Stratégie.** La sonde étant assimilée à $R_{sonde}$ (Q17), la branche de droite est un simple circuit
$R_{sonde}$– $C$ attaqué par $s$; on écrit la loi des nœuds au point commun, en utilisant $i^{-} = 0$.

**Rédaction.** L'ALI idéal n'absorbe aucun courant par sa borne $-$ : le courant qui traverse la
sonde traverse intégralement le condensateur. En convention récepteur pour chacun,

$i = \frac{s(t) - e(t)}{R_{sonde}}$ et $i = C \frac{de}{dt}$

( $e$ est la tension aux bornes de $C$, dont l'autre armature est à la masse). En égalant :

$C \frac{de}{dt} = \frac{s - e}{R_{sonde}} \Leftarrow\Rightarrow \frac{de}{dt} + \frac{1}{\tau} e(t) = \frac{1}{\tau} s(t), \tau = R_{sonde} C$

$\square$

**Commentaire du correcteur.** Il faut dire pourquoi le courant de la sonde ne se partage pas
au nœud : c'est $i^{-} = 0$. L'homogénéité se contrôle en une seconde ( $\tau = RC$ est un temps). Le second
membre est $s/\tau$ et non $s$ : une erreur ici fausse tous les régimes transitoires de Q23–Q24.
### Q23

**Stratégie.** Tant que $s$ reste constant, l'équation de Q22 est linéaire du premier ordre à coefficients
constants : sa solution est la somme du régime forcé constant et d'une exponentielle décroissante.
Le basculement est daté par le seuil de Q21.
**Rédaction.** Sur l'intervalle où $s(t) = +V_{sat}$, l'équation $e\dot+e/\tau = V_{sat}/\tau$ a pour solution générale
$e(t) = V_{sat} + Ae^{-t/\tau}$. La condition initiale $e(0) = -V_{sat}/2$ donne $A = -\frac{3}{2}V_{sat}$ :

$e(t) = V_{sat} \bigl(1 - \frac{3}{2} e^{-t/\tau}\bigr).$

Sa dérivée $e\dot = \frac{3V_{sat}}{2\tau}e^{-t/\tau} > 0$ : $e$ **croît** strictement, en tendant vers $+V_{sat}$ (régime forcé). Vérifions

au passage la cohérence de l'état initial : $\epsilon(0) = \frac{Vsat}{2}-\bigl(-\frac{Vsat}{2}\bigr) = V_{sat} > 0$, compatible avec $s = +V_{sat}$.

D'après Q21, la sortie bascule lorsque $e$ atteint le seuil $+V_{sat}/2$; comme $e$ croît vers $V_{sat} > V_{sat}/2$,
ce seuil est effectivement atteint, à la date $t_{1}$ :

$V_{sat} \bigl(1 - \frac{3}{2}e^{-t1/\tau}\bigr) = \frac{V_{sat}}{2} \Leftarrow\Rightarrow \frac{3}{2} e^{-t1/\tau} = \frac{1}{2} \Leftarrow\Rightarrow e^{-t1/\tau} = \frac{1}{3},$

$t_{1} = \tau ln3 \simeq 1,10\tau$ et alors $s$ devient $- V_{sat}.$
$\square$

**Commentaire du correcteur.** Il faut vraiment montrer que $e$ croît (signe de la dérivée, ou
argument du régime forcé au-dessus de la valeur initiale) et que le seuil est atteint — une exponentielle
qui tendrait vers une asymptote inférieure au seuil ne basculerait jamais. Le $ln3$ vient du rapport
$3/2$ sur $1/2$ : une erreur de condition initiale ($-V_{sat}$ au lieu de $-V_{sat}/2$) donne $ln4$ et fausse Q26.
### Q24

**Stratégie.** Même équation, nouvelle valeur de $s$ et nouvelle condition initiale, donnée par la
continuité de la tension aux bornes du condensateur.
**Rédaction.** Pour $t > t_{1}$, $s = -V_{sat}$. La tension aux bornes d'un condensateur est continue
(l'énergie $\frac{1}{2}Ce^{2}$ ne peut varier de façon discontinue), donc $e(t_{1}^{+}) = +V_{sat}/2$. La solution de $e\dot+e/\tau =$
$-V_{sat}/\tau$ vaut alors
$e(t) = -V_{sat} + \frac{3}{2}V_{sat} e^{-(t-t1)/\tau},$

dont la dérivée $-\frac{3V_{sat}}{2\tau}e^{-(t-t1)/\tau} < 0$ : $e$ **décroît**, vers $-V_{sat}$. Le seuil de basculement est maintenant

$-V_{sat}/2$ (Q21), atteint puisque $-V_{sat} < -V_{sat}/2$ :

$-V_{sat} + \frac{3}{2}V_{sat}e^{-(t2-t1)/\tau} = -\frac{V_{sat}}{2} \Leftarrow\Rightarrow e^{-(t2-t1)/\tau} = \frac{1}{3} \Leftarrow\Rightarrow t_{2} - t_{1} = \tau ln3.$

$t_{2} = 2\tau ln3 \simeq 2,20\tau$
$\square$

**Commentaire du correcteur.** La symétrie du montage (seuils opposés, saturations opposées)
rend les deux demi-périodes égales : si l'on ne trouve pas $\tau ln3$ une seconde fois, c'est qu'une condition
initiale est fausse. La continuité de $e$ doit être invoquée explicitement : c'est elle qui fournit la
condition initiale du second régime.
### Q25

**Stratégie.** Montrer que l'état complet du circuit à $t_{2}$ est identique à celui de $t = 0$; l'équation
d'évolution étant autonome, la suite est identique et le régime est périodique.
**Rédaction.** À la date $t_{2}$, $e(t_{2}) = -V_{sat}/2$ et $s(t_{2}) = +V_{sat}$ : c'est exactement l'état du circuit
à $t = 0$. L'état du système est entièrement décrit par le couple $(e,s)$ — $e$ est la seule variable
dynamique (une seule capacité), et $s$ ne prend que deux valeurs — et l'équation d'évolution ne
dépend pas explicitement du temps. L'évolution ultérieure reproduit donc à l'identique celle de
$[0,t_{2}]$ : le régime est **périodique**, de période $T = t_{2}$. D'où

$T = 2\tau ln3$ et $f = \frac{1}{T} = \frac{1}{2\tau ln3} \simeq \frac{0,455}{\tau}$

$\square$

**Commentaire du correcteur.** L'argument de périodicité ne se réduit pas à « $e$ revient à sa
valeur initiale » : il faut aussi que $s$ y revienne, sans quoi la suite serait différente. Le facteur 2 (deux
demi-périodes) est l'erreur d'inattention la plus fréquente, et elle fausse d'un facteur 2 la hauteur
d'eau de Q26.
### Q26

**Stratégie.** Question à prise d'initiative. La démarche est : lire la période sur l'oscillogramme à
l'aide du calibre horizontal, en déduire $\tau$ par Q25, puis $R_{sonde} = \tau/C$, puis $h$ par Q15. Un contrôle
de cohérence sur les amplitudes valide la lecture.
**Rédaction.** Lecture. Le calibre horizontal est de $50,00 \mu$ s par division. Sur la voie carrée ( $s$),
deux fronts montants successifs sont séparés de $3,8$ divisions, soit

$T = 3,8 \times 50 \mu s = 1,9 \cdot 10^{2} \mu s (f = 1/T \simeq 5,3 kHz).$

Contrôle de cohérence. Avec le calibre vertical de $5,00$ V/div, le signal carré occupe $\simeq 4,3$ div crêteà-crête, soit $2V_{sat} \simeq 22$ V ( $V_{sat} \simeq 11$ V), et le signal triangulaire $\simeq 2,2$ div, soit $\simeq 11$ V crête-à-crête.
Le rapport 2 entre les deux amplitudes est bien celui prévu : $s$ oscille entre $\pm V_{sat}$ et $e$ entre $\pm V_{sat}/2$
(Q23–Q24). La fréquence, de l'ordre du kilohertz, valide aussi l'hypothèse de Q17.
Exploitation. D'après Q25, $\tau = \frac{T}{2ln3} = \frac{1,9 \cdot 10^{-4}}{2 \times 1,0986} = 8,6 \cdot 10^{-5} s$, puis

$R_{sonde} = \frac{\tau}{C} = \frac{8,6 \cdot 10^{-5}}{1,0 \cdot 10^{-6}} = 87 \Omega.$

Enfin, en inversant Q15 :

$h = \frac{ln(R_{2}/R_{1})}{2\pi\gamma_{eau}R_{sonde}} = \frac{ln3}{2\pi \times 2,0 \cdot 10^{-2} \times 87} = \frac{1,0986}{10,9}$

$h \simeq 0,10 m = 10 cm$

La formule condensée est $h = \frac{C ln3 ln(R_{2}/R_{1})}{\pi \gamma_{eau} T}$ ; elle montre que $h \propto 1/T$ : le capteur est d'autant

plus rapide que le niveau est haut. $\square$

tensions
$s(t)$
$+V_{sat}$
$+V_{sat}/2$

$t$
$\frac{t_{1} t_{2}}{e(t)} -Vsat/2$

$-V_{sat}$
$T = 2\tau ln3$

**Figure 8** – Chronogrammes du multivibrateur : $e$ (charge-décharge exponentielle de $C$) rebondit
entre les deux seuils $\pm V_{sat}/2$, $s$ commute entre $\pm V_{sat}$. L'amplitude de $e$ vaut la moitié de celle de $s$,
comme sur l'oscillogramme de l'énoncé.

**Commentaire du correcteur.** Question ouverte : la démarche doit être écrite avant les chiffres
(—pélr'iéocdaert $\rightarrow$ en $\tau$ tre $\rightarrow$ de $Ru^{s}x^{on}f^{d}r^{e}$ on $\rightarrow$ ts $h$ d)e. Lmeêmpieègseendseelestctluarbeoensntedempesruenred.rNe eunpeasdeomubi-lpieérrqioudee«puosur»usnigenpifiéerio $\mu$ dse:

une confusion avec la milliseconde donnerait $h = 10^{-4}$ m, incompatible avec une sonde de quelques
dizaines de centimètres. Enfin, le résultat doit être critiqué : $h = 10$ cm est bien inférieur à la hauteur
$H$ de la sonde et du même ordre qu'elle, comme le suppose l'énoncé.
## Partie C — Gilet de sauvetage

I — Dissolution de la pastille de sel
### Q27

**Rédaction.** La dissolution du chlorure de sodium solide dans l'eau libère les ions solvatés :

$NaCl_{(s)} -\rightarrow Na_{(aq)}^{+} + Cl_{(aq)}^{-}$

L'équation est équilibrée en éléments et en charge (0 à gauche, $+1 - 1 = 0$ à droite). $\square$

**Commentaire du correcteur.** Les états physiques sont exigibles : c'est l'écart entre $(s)$ et $(aq)$
qui donne un sens à l'enthalpie de dissolution calculée en Q28, dont les données de l'énoncé sont
précisément les enthalpies de formation de ces espèces-là.
### Q28

**Stratégie.** Loi de Hess appliquée à la réaction de Q27, avec les trois enthalpies standard de
formation fournies.
**Rédaction.** La loi de Hess donne

$\Delta_{r}H^{\circ} = \Delta_{f}H^{\circ}(Na_{aq}^{+}) + \Delta_{f}H^{\circ}(Cl_{aq}^{-}) - \Delta_{f}H^{\circ}(NaCl_{(s)})$

$= (-240,12) + (-167,16) - (-411,18)$

$\Delta_{r}H^{\circ}(298 K) = +3,90 kJ \cdot mol^{-1}$

Le signe est positif : la dissolution est **endothermique**. À pression constante, elle absorbe de l'énergie thermique, prélevée sur le milieu : la solution se refroidit — ce que confirme l'expérience de
calorimétrie (température qui chute de $20,0$ à $16,4 \circ$ C). Physiquement, l'énergie libérée par l'hydratation des ions ne compense pas tout à fait la destruction du réseau cristallin. $\square$

**Commentaire du correcteur.** L'erreur de signe sur le terme du réactif est la plus fréquente
($-(-411,18)$). Le résultat est une petite différence entre trois grands nombres : $+3,90$ contre des
termes de plusieurs centaines de $kJ \cdot mol^{-1}$ — d'où l'obligation de garder toutes les décimales fournies. « Commenter son signe » attend à la fois le mot endothermique et sa conséquence observable.
### Q29

**Stratégie.** Le sens de déplacement de l'équilibre avec la température est donné par la relation
de van 't Hoff.
**Rédaction.** La relation de van 't Hoff s'écrit
$\circ$
$\frac{dlnK^{\circ}}{dT} = \frac{\Delta_{r}H}{RT^{2}}.$

Ici $\Delta_{r}H^{\circ} = +3,90 kJ \cdot mol^{-1} > 0$ et $RT^{2} > 0$, donc $dlnK^{\circ}/dT > 0$ : la constante d'équilibre de
dissolution (donc la solubilité) croît avec la température.

La dissolution est thermodynamiquement favorisée à haute température.

C'est le comportement bien connu du sel (et de la plupart des solides ioniques) dans l'eau chaude.
$\square$

**Commentaire du correcteur.** « Justifier » impose de citer van 't Hoff et le signe de $\Delta_{r}H^{\circ}$ ; la
seule invocation de la « loi de modération » de Le Chatelier est acceptable si elle est correctement
énoncée, mais moins précise. Attention : « favorisée » porte ici sur la thermodynamique (constante
d'équilibre), pas sur la cinétique — la pastille se dissout aussi plus vite en eau chaude, mais ce n'est
pas ce qui est demandé.
### Q30

**Stratégie.** Transformation monotherme et monobare : le transfert thermique reçu est la variation
d'enthalpie, soit $\xi \Delta_{r}H^{\circ}$ pour une dissolution totale.

**Rédaction.** La quantité de matière de sel d'une pastille vaut, avec $M(NaCl) = 23,0 + 35,5 =$
$58,5 g \cdot mol^{-1}$ :
$n = \frac{m_{sel}}{M} = \frac{5,0}{58,5} = 8,5 \cdot 10^{-2} mol.$

La dissolution étant complète, l'avancement final est $\xi = n$. Pour une transformation monobare et
monotherme, $Q = \Delta H = \xi \Delta_{r}H^{\circ}$ :

$Q = 8,5 \cdot 10^{-2} \times 3,90 \cdot 10^{3}$

$Q \simeq +3,3 \cdot 10^{2} J$

L'énergie est bien reçue par la pastille (signe positif), prélevée sur l'eau environnante. $\square$

**Commentaire du correcteur.** Le passage $Q = \Delta H$ n'est licite que pour une transformation
monobare sans travail autre que celui des forces de pression : l'énoncé le garantit, mais il faut le dire.
Ordre de grandeur à retenir : 330 J, c'est l'énergie qu'il faut pour élever de $0,4 \circ$ C les 200 g d'eau
du calorimètre — petit, mais mesurable.
### Q31

**Stratégie.** Question à prise d'initiative. Le calorimètre est un système thermiquement isolé et
monobare : la somme des variations d'enthalpie y est nulle. La dissolution absorbe de l'énergie, la
solution se refroidit d'autant.
**Rédaction.** Système : le contenu du calorimètre (eau + 10 pastilles), supposé adiabatique et de
capacité propre négligeable; transformation monobare, donc $\Delta H_{total} = 0$. On décompose l'évolution
en deux étapes fictives : dissolution des 10 pastilles à $t_{1}$, puis refroidissement de la solution de $t_{1}$ à
$t_{2}$ :
$10Q_{1} + m_{sol} c_{eau} (t_{2} - t_{1}) = 0,$
où $Q_{1}$ est l'énergie thermique nécessaire pour dissoudre une pastille et $m_{sol} = m_{eau} + 10m_{sel} =$
$200 + 50 = 250$ g la masse de l'eau salée obtenue, dont la capacité thermique massique est assimilée
à $c_{eau}$ (énoncé). Ainsi
$Q_{1} = \frac{m_{sol} c_{eau} (t_{1} - t_{2})}{10} = \frac{0,250 \times 4,18 \cdot 10^{3} \times (20,0 - 16,4)}{10} = \frac{3,76 \cdot 10^{3}}{10}$

$Q_{1} \simeq 3,8 \cdot 10^{2} J$ par pastille

Comparaison. La prévision thermodynamique de Q30 était $3,3 \cdot 10^{2}$ J : l'écart relatif est de $13 \%$.
L'accord est satisfaisant compte tenu des approximations : capacité thermique du calorimètre négligée (elle absorbe une part de l'énergie et fait sous-estimer la chute de température), enthalpie de
dissolution supposée indépendante de la concentration alors que la solution obtenue est très concentrée ( $250 g \cdot L^{-1}$, proche de la saturation), et capacité massique de l'eau salée assimilée à celle de
l'eau pure. La valeur tabulée de $\Delta_{r}H^{\circ}$ est donc confirmée par l'expérience.

**Remarque.** Si l'on choisit de ne compter que la masse d'eau initiale ( $200$ g) dans la capacité
thermique, on obtient $Q_{1} = 3,0\cdot10^{2}$ J, soit un écart de $10 \%$ en sens inverse : la conclusion — accord
à environ $10 \%$ — est la même.

$\square$

**Commentaire du correcteur.** Trois exigences : préciser le système et l'hypothèse d'adiabaticité; poser correctement le signe (la solution se refroidit parce que la dissolution absorbe, ce qui
impose $Q_{1} > 0$); et ne pas oublier le facteur 10 (dix pastilles). Enfin, « comparer » n'est pas «
constater » : un écart relatif chiffré et une cause plausible sont attendus.
### Q32

**Stratégie.** Aucune connaissance sur la structure n'est nécessaire : l'énoncé et la figure 9 décrivent
entièrement les positions. On dénombre les ions appartenant en propre à la maille, puis on relie la
masse volumique au volume $a^{3}$.

$Cl^{-}$
$Na^{+}$
$a$

**Figure 9** – Maille cubique de $NaCl_{(s)}$ redessinée d'après la figure 9 : $Cl^{-}$ aux sommets et centres
des faces, $Na^{+}$ aux milieux des arêtes et au centre. La distance entre deux ions voisins de charges
opposées est $a/2$.

**Rédaction.** Dénombrement.
— $Cl^{-}$ : 8 sommets partagés entre 8 mailles ( $8 \times \frac{1}{8} = 1$) et 6 centres de faces partagés entre 2
mailles ( $6 \times \frac{1}{2} = 3$), soit **4 ions** $Cl^{-}$.
— $Na^{+}$ : 12 milieux d'arêtes partagés entre 4 mailles ( $12 \times \frac{1}{4} = 3$) et 1 centre appartenant en
propre à la maille ( $1$), soit **4 ions** $Na^{+}$.

La maille contient donc $Z = 4$ motifs $NaCl$, ce qui est cohérent avec l'électroneutralité.
Masse volumique. La masse d'une maille est $Z M(NaCl)/N_{A}$ et son volume $a^{3}$, d'où

$\mu = \frac{Z M}{N_{A} a^{3}} =\Rightarrow a = \bigl(\frac{Z M}{N_{A} \mu}\bigr)^{1/3} = \bigl(\frac{4 \times 58,5 \cdot 10^{-3}}{6,02 \cdot 10^{23} \times 2,16 \cdot 10^{3}}\bigr)^{1/3} .$

Le cube vaut $\frac{0,234}{1,300 \cdot 10^{27}} = 1,80 \cdot 10^{-28} m^{3}$, donc

$-10$
$\frac{a = 5,6 \cdot 10 m = 0,56 nm}{rayons ioniques de Na^{+} et Cl^{-}}$

Ordre de grandeur cohérent : les valent quelques dixièmes de nanomètre et $a/2 = 0,28$ nm est bien leur somme. $\square$

**Commentaire du correcteur.** Le dénombrement doit être écrit, pas asséné : c'est la seule partie
« structure » de l'épreuve, et l'énoncé fournit tout ce qu'il faut pour la mener sans connaissance
préalable. Piège d'unités : $M$ en $kg \cdot mol^{-1}$ pour obtenir des mètres. Contrôle final indispensable —
un paramètre de maille de quelques dixièmes de nanomètre; toute valeur en $10^{-9}$ ou $10^{-11}$ m doit
alerter.

### Q33

**Rédaction.** L'énergie potentielle d'interaction électrostatique de deux charges ponctuelles $q_{1}$ et
$q_{2}$ distantes de $r_{12}$, avec la convention usuelle d'une énergie nulle à distance infinie, vaut
$\mathcal{E}_{p} = \frac{q_{1} q_{2}}{4\pi\epsilon_{0} r_{12}}$

Elle est négative pour deux charges opposées (interaction attractive, état lié) et positive pour deux
charges de même signe. $\square$

**Commentaire du correcteur.** La référence (énergie nulle à l'infini) fait partie de la définition :
sans elle, $\mathcal{E}_{p}$ est définie à une constante près. Ne pas confondre avec le potentiel $V = q/(4\pi\epsilon_{0}r)$, qui
n'est pas une énergie.
### Q34

**Stratégie.** L'énergie potentielle d'un ion dans le champ de tous les autres est la somme des
énergies d'interaction par paires. La chaîne étant alternée et infinie, on somme séparément les deux
côtés, ce qui fait apparaître la série harmonique alternée fournie.

$- + - + - + -$
$\frac{Cl Na Cl Na Cl Na Cl}{ion étudié}$

$\frac{a}{2a}$

$3a$

**Figure 10** – Modèle unidimensionnel : le $k$-ième voisin, à la distance $ka$, porte la charge $(-1)^{k}e$ si
l'ion étudié porte $+e$. Il y en a deux à chaque distance, un de chaque côté.

**Rédaction.** Prenons pour ion étudié un $Na^{+}$, de charge $+e$ (le calcul est identique, au signe
global de la charge près, pour $Cl^{-}$, et le produit $q_{1}q_{2}$ est inchangé). Les ions étant alternés et
équidistants de $a$, le $k$-ième voisin ( $k \geq 1$) se trouve à la distance $r_{k} = k a$ et porte la charge
$q_{k} = (-1)^{k}e$ : $-e$ pour $k$ impair, $+e$ pour $k$ pair. À chaque rang $k$ correspondent deux ions, un de
chaque côté.
L'énergie potentielle de l'ion étudié est la somme des énergies d'interaction avec tous les autres
(Q33) :
$\mathcal{E}_{ion} = \sum_{k=1}^{+\infty}2 \times \frac{e \times (-1)^{k}e}{4\pi\epsilon_{0} ka} = \frac{e^{2}}{2\pi\epsilon_{0}a} \sum_{k=1}^{+\infty} \frac{(-1)^{k}}{k}.$

La série harmonique alternée converge (critère spécial des séries alternées : $1/k$ décroît vers 0) et
l'énoncé en donne la somme, $-ln2$. D'où

$\mathcal{E}_{ion} = -\frac{e^{2}}{2\pi\epsilon_{0} a} ln2 < 0$

Le signe négatif traduit la cohésion : il faut fournir de l'énergie pour extraire l'ion. Numériquement,
avec $a = 5,6 \cdot 10^{-10}$ m : $\vert\mathcal{E}_{ion}\vert = \frac{(1,6 \cdot 10^{-19})^{2} \times 0,693}{2\pi \times 8,85 \cdot 10^{-12} \times 5,6 \cdot 10^{-10}} = 5,7 \cdot 10^{-19} J = 3,5 eV$. $\square$

**Commentaire du correcteur.** Deux points décident du résultat : le facteur 2 (les deux côtés
de la chaîne) et l'alternance des signes, qu'il faut relier explicitement à $(-1)^{k}$. Oublier le facteur 2
donne $e^{2} ln2/(4\pi\epsilon_{0}a)$, soit la moitié du résultat imposé — l'énoncé fournit donc son propre contrôle.
La convergence, ici, est acquise par la donnée de l'énoncé; il n'est pas nécessaire de la discuter
longuement, mais il faut noter que la série n'est pas absolument convergente, ce qui interdit de
réordonner les termes.

### Q35

**Rédaction.** Chaque motif $NaCl$ dissocié fournit 2 ions. Avec $n = m_{sel}/M = 5,0/58,5 = 8,5 \cdot$
$10^{-2}$ mol :
$N = 2nN = 2 \times 8,5 \cdot 10^{-2} \times 6,02 \cdot 10^{23}$
$\frac{A}{N \simeq 1,0 \cdot 10^{23} ions}$

$\square$

**Commentaire du correcteur.** Le facteur 2 est toute la question : l'énoncé demande le nombre
d'ions, pas de motifs. Il resservira tel quel en Q36.
### Q36

**Stratégie.** L'énergie totale du cristal n'est pas $N\mathcal{E}_{ion}$ : chaque paire serait comptée deux fois.
On divise donc par 2, puis on change le signe pour obtenir l'énergie à fournir.
**Rédaction.** En sommant $\mathcal{E}_{ion}$ sur les $N$ ions, chaque interaction de paire est comptée deux fois
(une fois pour chaque partenaire). L'énergie potentielle totale du cristal est donc

$\mathcal{E}_{tot} = \frac{N}{2} \mathcal{E}_{ion} = -\frac{N}{2} \frac{e^{2} ln2}{2\pi\epsilon_{0}a}.$

Séparer tous les ions revient à les porter à l'infini les uns des autres, où l'énergie potentielle est nulle :
l'énergie à fournir est $\mathcal{E}_{sép} = 0 - \mathcal{E}_{tot} = -\mathcal{E}_{tot}$, soit

$\mathcal{E}_{sép} = \frac{N}{2} \times 5,7 \cdot 10^{-19} = \frac{1,0 \cdot 10^{23}}{2} \times 5,7 \cdot 10^{-19}$

$\mathcal{E}_{sép} \simeq 2,9 \cdot 10^{4} J \simeq 29 kJ ($ soit $3,4 \cdot 10^{2} kJ \cdot mol^{-1})$

Commentaire. Cette valeur est environ **cent fois** plus grande que l'énergie réellement nécessaire
pour dissoudre une pastille ( $3,8 \cdot 10^{2}$ J, Q31). Deux enseignements :

— Dissoudre n'est pas dissocier dans le vide. Les ions libérés ne partent pas à l'infini : ils sont
hydratés par les molécules d'eau, dipolaires, et cette solvatation restitue presque exactement
l'énergie dépensée pour détruire le réseau. Le bilan observable, $+3,9 kJ \cdot mol^{-1}$ (Q28), est la
petite différence entre deux termes de plusieurs centaines de $kJ \cdot mol^{-1}$.
— Le modèle est grossier. Dans le cristal réel, chaque ion a 6 plus proches voisins à la distance
$a/2$, alors que le modèle n'en retient que 2 à la distance $a$ : il sous-estime largement l'énergie
de cohésion (la valeur tabulée est de l'ordre de $8 \cdot 10^{2} kJ \cdot mol^{-1}$). Il donne cependant le bon
ordre de grandeur, c'est-à-dire l'électronvolt par ion.
$\square$

**Commentaire du correcteur.** Le facteur $1/2$ est le point technique de la question : sans lui, on
double l'énergie. Le « commenter » attend une comparaison chiffrée avec les questions précédentes,
pas une appréciation vague : c'est l'occasion de dire pourquoi une réaction quasi athermique met en
jeu, en interne, des énergies énormes.

**II — Gonflage du gilet**
### Q37

**Stratégie.** La flottabilité est, par définition donnée dans l'énoncé, la norme de la poussée d'Archimède du gilet gonflé; celle-ci vaut le poids du volume d'eau déplacé.

**Rédaction.** Le gilet, immergé dans l'eau, subit une poussée d'Archimède de norme $\Pi = \rho g V_{f}$,
où $V_{f}$ est le volume immergé, ici le volume du gilet gonflé. La norme imposée est $\Pi = 150$ N, d'où

$V_{f} = \frac{\Pi}{\rho g} = \frac{150}{1,00 \cdot 10^{3} \times 9,81}$

$V_{f} = 1,5 \cdot 10^{-2} m^{3} = 15 L$

Ordre de grandeur crédible : un boudin de gilet gonflé fait bien une quinzaine de litres. $\square$

**Commentaire du correcteur.** La donnée à utiliser est la masse volumique de l'eau, pas celle
du $CO_{2}$ : c'est le fluide déplacé qui compte. Attention aussi à l'unité du résultat : $1,5\cdot10^{-2} m^{3}$ vaut
15 L et non 15 mL.
### Q38

**Stratégie.** Le $CO_{2}$ vaporisé occupe $V_{f}$ à $20 \circ$ C; le modèle du gaz parfait est légitime aux basses
pressions, ce que le résultat confirmera a posteriori.
**Rédaction.** Avec $M(CO_{2}) = 12,0 + 2 \times 16,0 = 44,0 g \cdot mol^{-1}$ :

$n = \frac{m_{gaz}}{M} = \frac{33}{44,0} = 0,75 mol.$

En assimilant le $CO_{2}$ gazeux à un gaz parfait, à $T = 293$ K :

$P = \frac{nRT}{V_{f}} = \frac{0,75 \times 8,3 \times 293}{1,53 \cdot 10^{-2}}$

$P \simeq 1,2 \cdot 10^{5} Pa = 1,2 bar$

Commentaire. La pression finale est à peine supérieure à la pression atmosphérique ( $\simeq 1,0$ bar). C'est
exactement ce que l'on attend d'un boudin en tissu souple : il ne peut supporter qu'une surpression
faible, et la légère surpression suffit à le tendre et à maintenir le volume. La masse de gaz de la
cartouche (33 g) est donc calibrée pour ce volume; une masse notablement plus grande ferait éclater
le boudin, une masse plus faible laisserait un gilet mou de flottabilité insuffisante. Le modèle du gaz
parfait est bien justifié à $1,2$ bar et $20 \circ$ C. $\square$

**Commentaire du correcteur.** L'erreur classique est d'oublier de convertir la température en
kelvins, ou de garder $V$ en litres avec $R$ en unités SI. Le « commenter » attendu porte sur la
comparaison à la pression atmosphérique : trouver 12 bar ou 0,12 bar sans réagir serait la faute
véritable, car un boudin souple ne tient pas 12 bar.

**III — Liquéfaction du** $CO_{2}$
### Q39

**Rédaction.** Intérêt pratique. Sous forme liquide, le $CO_{2}$ a une masse volumique de l'ordre de
$8 \cdot 10^{2} kg \cdot m^{-3}$ : les 33 g tiennent dans quelques dizaines de millilitres, soit la petite cartouche
métallique de la figure 8. Le même gaz sous $1,2$ bar occuperait 15 L (Q37–Q38), soit près de 400
fois plus : aucun gilet ne pourrait l'emporter. Le stockage liquide permet donc de loger l'énergie de
gonflage dans un volume compatible avec un vêtement, et la détente à l'ouverture de la cartouche
produit instantanément les 15 L nécessaires.
Enjeu écologique. Le $CO_{2}$ est le principal gaz à effet de serre d'origine anthropique. Les procédés
de captage et de stockage du carbone (CSC) consistent à le récupérer en sortie des installations
industrielles, puis à le comprimer et le liquéfier pour le transporter (pipeline, navire) et l'injecter
dans des formations géologiques profondes. La liquéfaction — exactement le procédé étudié ici —

est l'étape qui rend ce transport et ce stockage matériellement possibles, en réduisant le volume d'un
facteur de plusieurs centaines. $\square$

**Commentaire du correcteur.** La première partie de la question appelle un chiffre : le rapport
des volumes liquide/gaz, que les questions précédentes permettent d'estimer. La seconde attend le
lien avec le captage-stockage du carbone, et non une considération générale sur le réchauffement
climatique.
### Q40

**Stratégie.** Premier principe pour un fluide en écoulement stationnaire, appliqué à la vanne prise
comme système ouvert.
**Rédaction.** Pour un fluide en écoulement stationnaire traversant un organe, le premier principe
industriel s'écrit, par unité de masse :

$\Delta h + \Delta e_{c} + \Delta e_{p} = w_{u} + q,$

où $w_{u}$ est le travail utile massique (travail des parties mobiles) et $q$ le transfert thermique massique.
Pour la vanne de détente :
— $w_{u} = 0$ : la vanne ne comporte aucune pièce mobile susceptible de fournir un travail au fluide
(le laminage se fait sur un simple étranglement);
— $q = 0$ : la vanne est calorifugée (énoncé);
— $\Delta e_{c} = \Delta e_{p} = 0$ : négligées d'après l'énoncé.
Il reste $\Delta h = 0$ :
$h_{6} = h_{5} :$ la détente dans la vanne est isenthalpique.
$\square$

**Commentaire du correcteur.** Il faut énoncer les quatre hypothèses et dire laquelle provient
de quoi. « La détente est isenthalpique parce que c'est une détente de Joule-Thomson » est un cercle
vicieux : c'est justement le résultat à établir. Noter que la transformation est fortement irréversible
( $\Delta s > 0$), mais que cela ne change rien à l'enthalpie.
### Q41

**Stratégie.** Second principe pour un système ouvert en régime stationnaire, avec les deux hypothèses de l'énoncé.
**Rédaction.** Le second principe appliqué à un fluide en écoulement stationnaire s'écrit, par unité
de masse,
$\Delta s = s_{éch} + s_{créée}, s_{éch} = \int \frac{\delta q}{T_{ext}}, s_{créée} \geq 0.$

Pour chaque compresseur :
— la compression est adiabatique (énoncé) : $\delta q = 0$ donc $s_{éch} = 0$;
— elle est réversible (énoncé) : $s_{créée} = 0$.

Donc $\Delta s = 0$ :

$s_{2} = s_{1}$ et $s_{4} = s_{3} :$ les compressions sont isentropiques.

$\square$

**Commentaire du correcteur.** Adiabatique et réversible : chacune des deux hypothèses annule
un terme, et il faut le dire séparément. Une compression adiabatique réelle (irréversible) serait
accompagnée de $s_{créée} > 0$, donc d'une augmentation d'entropie — c'est ce qui déplace le point 2
vers la droite sur le diagramme et augmente le travail à fournir.

### Q42

**Stratégie.** Chaque point est défini par deux informations : une pression (donnée) et soit une
température (isotherme, tirets), soit une entropie égale à celle du point précédent (isentrope, traits
mixtes), soit une enthalpie (Q40). On lit les enthalpies massiques en abscisse.
**Rédaction.** Construction des six points.
— **1** : $P_{1} = 6$ bar et $T_{1} = 0 \circ$ C. Intersection de l'isobare 6 bar (bord inférieur du diagramme) et
de l'isotherme $0 \circ$ C : $h_{1} \simeq 4,8\cdot10^{2} kJ \cdot kg^{-1}$. Ce point est dans le domaine de la vapeur sèche,
sur l'isentrope $s_{1} \simeq 2,30 kJ \cdot K^{-1} \cdot kg^{-1}$.
— **2** : $P_{2} = 20$ bar, compression isentropique depuis 1 (Q41). On suit l'isentrope $s = 2,30$ jusqu'à
l'isobare 20 bar : $h_{2} \simeq 5,45 \cdot 10^{2} kJ \cdot kg^{-1}$ (température voisine de $80 \circ$ C).
— **3** : $P_{3} = 20$ bar et $T_{3} = 0 \circ$ C : $h_{3} \simeq 4,6 \cdot 10^{2} kJ \cdot kg^{-1}$ ; ce point est sur l'isentrope $s_{3} \simeq 2,03$.
— **4** : $P_{4} = 80$ bar, compression isentropique depuis 3 : on suit $s = s_{3}$ jusqu'à 80 bar, $h_{4} \simeq$
$5,3 \cdot 10^{2} kJ \cdot kg^{-1}$.
— **5** : $P_{5} = 80$ bar et $T_{5} = 35 \circ$ C : $h_{5} \simeq 3,45 \cdot 10^{2} kJ \cdot kg^{-1}$. La pression étant supérieure à la
pression critique ( $\simeq 74$ bar), le fluide y est dense mais monophasé.
— **6** : détente isenthalpique jusqu'à 6 bar (Q40) : segment vertical $h_{6} = h_{5} = 3,45\cdot10^{2} kJ \cdot kg^{-1}$.
Le point tombe **sous la courbe de saturation** : le $CO_{2}$ y est un mélange liquide-vapeur, de
titre en vapeur $x_{6} \simeq 0,75$ lu entre les courbes $x = 0,70$ et $x = 0,80$.
Tleralocén.g1d $\rightarrow$'u2nlee ilsoenngtrdo'puen,e4i $\rightarrow$ sen5trhooprei,zo2n $\rightarrow$ ta3l h(iosroizboanreta8l 0(isboabra,rere2fr0oibdairs,sermeferonitdidsasenms e $E$ nt)d, a5n $\rightarrow$ s 6 $E_{1}$ v)e,r3t $\rightarrow$ ica4l
$2$
(vanne). Au séparateur, le point 6 se scinde en la vapeur saturante ( $h \simeq 4,3 \cdot 10^{2}$) et le liquide
saturant ( $h \simeq 0,9 \cdot 10^{2}$); la vapeur est réchauffée dans $E_{3}$ à 6 bar et rejoint le point 1. $\square$

100
courbe de saturation 5 4
80 cycle du $CO2$
60 séparateur $S$ (liquide extrait)
vapeur réchauffée dans $E_{3}$

)r 40
a
b( 30
$P$
n 3 2
soi 20
ser
p

10

6
6 1
$100 150 200 250 300 350 400 450 500 550$
enthalpie massique $h$ ( $kJ \cdot kg^{-1}$)

**Figure 11** – Report du cycle sur le diagramme $(P,h)$ du $CO_{2}$ (allure de la courbe de saturation
relevée sur le document-réponse). Le point 6 est diphasé, de titre en vapeur $x_{6} \simeq 0,75$; le séparateur
en extrait le liquide (trait rouge) et renvoie la vapeur vers $E_{3}$ puis vers l'entrée (trait vert).

**Commentaire du correcteur.** Les deux fautes de construction à éviter : relier 2 à 3 (ou 4 à 5)
par autre chose qu'un segment horizontal — l'énoncé précise que les échangeurs sont isobares — et
iinsecnlitnreorpleess(etgrmaitesntm5i $\rightarrow$ xt6es,)aleotrsisqoutheeQrm40esvi(etnirtedts')ét:ablelirpoqiun'til2esstevterrotuicvael.sIulrfalu'itseanutsrsoipneeppaasssacnotnfpoanrdr1e,

pas sur l'isotherme de 1.

Récapitulatif des lectures (précision d'environ $\pm5 kJ \cdot kg^{-1}$) :

point $P$ (bar) $T (^{\circ}$ C) $h$ ( $kJ \cdot kg^{-1}$) état repère utilisé

1 6 0 478 vapeur isotherme $0 \circ$ C
2 20 $\simeq 80$ 544 vapeur isentrope $s_{1} = 2,30$
3 20 0 460 vapeur isotherme $0 \circ$ C
4 80 $\simeq 105$ 531 fluide dense isentrope $s_{3} \simeq 2,03$
5 80 35 345 fluide dense isotherme $35 \circ$ C
6 6 $\simeq -53$ 345 diphasé, $x_{6} \simeq 0,75$ isenthalpe issue de 5
### Q43

**Stratégie.** Premier principe industriel appliqué à chaque compresseur : le travail utile massique
est la variation d'enthalpie massique, puisque la compression est adiabatique. La puissance s'obtient
en multipliant par le débit massique.
**Rédaction.** Pour un compresseur adiabatique, $w_{u} = \Delta h$. Le débit traversant $C_{1}$ et $C_{2}$ vaut
$D_{m} = 0,1 kg \cdot s^{-1}$, donc

$\mathcal{P}_{méca} = D_{m}\bigl[(h_{2} - h_{1}) + (h_{4} - h_{3})\bigr] = 0,1 \times \bigl[(544 - 478) + (531 - 460)\bigr] = 0,1 \times (66 + 71) kW.$

$\frac{\mathcal{P}_{méca} = 0,1 \times 137 = 13,7 kW \simeq 14 kW}{t des travaux comparables (66 et 71 kJ \cdot kg}$

Les deux étages consommen $-^{1}$) : leurs rapports de compression sont voisins ( $20/6 = 3,3$ et $80/20 = 4$) et, grâce à l'échangeur $E_{1}$, ils partent tous deux de
$0 \circ$ C (Q44). $\square$

**Commentaire du correcteur.** Deux chiffres significatifs sont exigés par l'énoncé. Attention à
ne pas ajouter le travail du compresseur de la machine frigorifique, qui fait l'objet de la question
suivante, ni à confondre $h_{3}$ avec $h_{2}$ : c'est bien depuis l'état 3 (refroidi) que démarre la seconde
compression. L'incertitude de lecture ( $\pm5 kJ \cdot kg^{-1}$ par point) se traduit par environ $\pm1$ kW sur ce
résultat.
### Q44

**Stratégie.** Comparer les deux compressions à l'aide de $w = \int v dP$ : à pression égale, un gaz
froid est plus dense, donc moins coûteux à comprimer.
**Rédaction.** Pour une compression isentropique, $w_{u} = \Delta h = \int v dP$ : le travail massique est
d'autant plus faible que le volume massique $v$ du fluide est petit à chaque pression. Or, à pression
donnée, $v$ croît avec la température (pour un gaz, $v \simeq rT/P$). En sortie de $C_{1}$ le $CO_{2}$ est à $\simeq 80 \circ$ C;
l'échangeur $E_{1}$ le ramène à $0 \circ$ C avant le second étage, réduisant son volume massique dans un
rapport voisin de $273/353 \simeq 0,77$. Le second étage coûte donc environ $20 \%$ de moins qu'il ne
coûterait sans refroidissement intermédiaire : la compression étagée avec refroidissement se rapproche
d'une compression isotherme, la moins coûteuse en travail.
S'y ajoutent deux arguments technologiques : la température de refoulement reste modérée ( $\simeq$
$105 \circ$ C au point 4, au lieu d'une valeur bien supérieure pour une compression en un seul étage de
6 à 80 bar), ce qui protège les lubrifiants et les clapets; et chaque machine ne travaille qu'avec un
rapport de compression modéré (3,3 puis 4), pour lequel son rendement est meilleur. $\square$

**Commentaire du correcteur.** L'argument attendu est énergétique et doit s'appuyer sur $w =$
$\int v dP$ ; « pour ne pas trop chauffer » seul est incomplet. Il faut aussi éviter l'erreur inverse : le
refroidissement intermédiaire n'est pas gratuit, il consomme du froid (c'est justement l'objet de
Q45); l'intérêt est de déplacer une dépense du travail mécanique vers un transfert thermique moins
coûteux.

### Q45

**Stratégie.** Calculer la puissance thermique que la machine frigorifique doit extraire du $CO_{2}$ dans
$E_{1}$ et $E_{2}$ (le $CO_{2}$ est ici la source froide de cette machine), puis utiliser la définition de l'efficacité.
**Rédaction.** Les échangeurs sont isobares et ne comportent pas de pièce mobile : le premier
principe industriel y donne $q = \Delta h$. Le $CO_{2}$ reçoit donc

$q_{E1} = h_{3} - h_{2} = 460 - 544 = -84 kJ \cdot kg^{-1}, q_{E2} = h_{5} - h_{4} = 345 - 531 = -186 kJ \cdot kg^{-1}.$

Il cède donc, et la machine frigorifique prélève, la puissance thermique

$\mathcal{P}_{froid} = D_{m}\bigl[(h_{2} - h_{3}) + (h_{4} - h_{5})\bigr] = 0,1 \times (84 + 186) = 27 kW.$

L'efficacité d'une machine frigorifique est le rapport de la puissance thermique prélevée à la source
froide sur la puissance mécanique consommée : $e_{F} = \mathcal{P}_{froid}/\mathcal{P}_{F}$, d'où

$\mathcal{P}_{F} = \frac{\mathcal{P}_{froid}}{e_{F}} = \frac{27}{2,0}$

$\mathcal{P}_{F} = 13,5 kW \simeq 14 kW$
La production de froid coûte donc autant que la compression elle-même. $\square$

**Commentaire du correcteur.** Deux pièges de signe et de sens : le $CO_{2}$ cède de l'énergie
thermique, c'est la machine frigorifique qui la reçoit de sa source froide; et l'efficacité se définit avec
la puissance utile au numérateur, donc $\mathcal{P}_{F} = \mathcal{P}_{froid}/e_{F}$ et non l'inverse (multiplier par 2 au lieu de
diviser donnerait 54 kW, soit une machine qui consommerait plus que ce qu'elle transfère — absurde
pour $e_{F} > 1$). L'échangeur $E_{3}$ n'intervient pas dans ce bilan : l'énoncé ne rattache à la machine
frigorifique que $E_{1}$ et $E_{2}$ ; $E_{3}$ réchauffe la vapeur recyclée et ne consomme donc pas de froid.
### Q46

**Stratégie.** Le séparateur reçoit le mélange diphasé de titre $x_{6}$ ; il en sort la seule fraction liquide,
soit $(1 - x_{6})$ du débit.

**Rédaction.** En 6, le $CO_{2}$ est diphasé. Son titre massique en vapeur se lit sur le diagramme,
ou se calcule par la règle des moments avec les enthalpies des états saturés à 6 bar ( $h_{liq} \simeq 88$ et
$h_{vap} \simeq 432 kJ \cdot kg^{-1}$) :
$x_{6} = \frac{h_{6} - h_{liq}}{h_{vap} - h_{liq}} = \frac{345 - 88}{432 - 88} = \frac{257}{344} = 0,75.$

Le séparateur soutire la phase liquide, soit la fraction $1 - x_{6} = 0,25$ du débit qui le traverse :

$D_{m1} = (1 - x_{6})D_{m} = 0,25 \times 0,1$

$D_{m1} = 2,5 \cdot 10^{-2} kg \cdot s^{-1} = 25 g \cdot s^{-1}$

$\square$

**Commentaire du correcteur.** La règle des moments est au programme et doit être citée comme
telle; la lecture directe du titre sur les courbes $x =$ cte du diagramme est également recevable, à
condition d'annoncer entre quelles courbes on interpole. L'erreur à ne pas commettre est de prendre
$x_{6}$ au lieu de $1 - x_{6}$ : $x$ est le titre en vapeur, et c'est le liquide qu'on récupère. Contrôle de bon
sens : seul un quart du débit est liquéfié à chaque passage, d'où la nécessité de recycler la vapeur.

### Q47

**Stratégie.** Bilan de matière global sur l'installation en régime stationnaire : tout ce qui entre
finit par sortir.
**Rédaction.** En régime stationnaire, la masse de $CO_{2}$ contenue dans l'installation est constante :
le débit entrant égale le débit sortant. Le seul flux entrant est $D_{m0}$, le seul flux sortant est le liquide
$D_{m1}$ soutiré au séparateur, donc

$D_{m0} = D_{m1} = 2,5 \cdot 10^{-2} kg \cdot s^{-1}$

On peut le retrouver localement : au nœud d'entrée se rejoignent l'apport frais $D_{m0}$ et la vapeur
recyclée par $E_{3}$, de débit $x_{6}D_{m}$, et il en sort $D_{m}$ ; d'où $D_{m0} = D_{m} - x_{6}D_{m} = (1 - x_{6})D_{m}$, la même
valeur. Le débit qui circule dans la boucle ( $0,1 kg \cdot s^{-1}$) est donc quatre fois plus grand que le débit
utile : c'est le prix du recyclage des $75 \%$ non liquéfiés. $\square$

**Commentaire du correcteur.** Question courte, mais elle exige de raisonner sur l'installation
entière et non sur un organe. La double justification (bilan global, puis bilan au nœud) est un bon
réflexe : elle prouve que la boucle de recyclage a été comprise. Toute valeur différente de $D_{m1}$ signale
une erreur de lecture du schéma.
### Q48

**Stratégie.** Question à prise d'initiative. La démarche : masse totale à produire, donc durée de
fonctionnement (via $D_{m1}$); puissance électrique totale (via le rendement); énergie en kWh; coût.
**Rédaction.** Masse à produire. Chaque cartouche contient $m_{gaz} = 33$ g de $CO_{2}$ liquide, donc
pour $10000$ cartouches :
$m_{tot} = 10^{4} \times 33 \cdot 10^{-3} = 3,3 \cdot 10^{2} kg.$

Durée. L'installation produit du liquide au débit $D_{m1} = 2,5 \cdot 10^{-2} kg \cdot s^{-1}$ (Q46) :

$\Delta t = \frac{m_{tot}}{D_{m1}} = \frac{330}{2,5 \cdot 10^{-2}} = 1,3 \cdot 10^{4} s = 3,7 h.$

Puissance électrique. Les trois compresseurs (les deux du procédé et celui de la machine frigorifique)
sont alimentés en électricité avec le rendement $\eta = 0,80$; la puissance mécanique totale à fournir est
$\mathcal{P}_{méca} + \mathcal{P}_{F} = 13,7 + 13,5 = 27,2$ kW, donc

$\mathcal{P}_{élec} = \frac{27,2}{0,80} = 34 kW.$

Énergie et coût.

$E = \mathcal{P}_{élec} \Delta t = 34 \times 3,7 = 1,3 \cdot 10^{2} kWh,$ coût $= 1,3 \cdot 10^{2} \times 0,20.$

coût $\simeq 25$ £ pour $10000$ cartouches

Commentaire. Cela représente $2,5\cdot10^{-3}$ £ par cartouche, soit un quart de centime : le coût de l'élec-
tricité de liquéfaction est totalement négligeable devant le prix de vente d'une cartouche (quelques
euros). Ce n'est donc pas l'énergie de liquéfaction qui fait le prix d'un gilet de sauvetage — ce qui,
transposé au captage du $CO_{2}$ (Q39), est plutôt une bonne nouvelle : comprimer et liquéfier le $CO_{2}$
coûte environ $0,4$ kWh par kilogramme, soit moins de $0,1$ £/kg. $\square$

**Commentaire du correcteur.** Il faut expliciter la démarche avant de calculer : c'est une question à initiative, et le correcteur suit le raisonnement autant que le résultat. Trois pièges : utiliser
$D_{m} = 0,1 kg \cdot s^{-1}$ au lieu de $D_{m1}$ pour la durée (on quadruplerait la production); multiplier par
le rendement au lieu de diviser (la puissance électrique consommée est supérieure à la puissance

mécanique utile); et oublier la machine frigorifique dans le bilan électrique, alors que l'énoncé précise que son compresseur est également alimenté en électricité. Enfin, un coût en euros mérite un
commentaire de vraisemblance : 25 £ pour quatre heures de fonctionnement d'une installation de
34 kW est cohérent avec $0,20$ £/kWh.

Bilan

Les résultats à retenir, partie par partie :

Partie A $\mathcal{M}_{flu ide=} 1 \frac{6}{\rho}g\ell h3^{/}sin2^{\theta}$ θ, $\mathcal{M}_{poids} = -\frac{1}{2}mgLcos\theta$
$2 3 \sqrt{3} \circ$
équilibre : $cos\theta(1 - cos \theta) = \frac{1}{3} \frac{\rho\ell}{mL}h$ , $\theta_{0} = arccos(1/ ) = 54,7$ , $h_{max} = 0,43$ m
$\prime 2$
$\frac{instabilité pour \theta > \theta_{0} : \Gamma (\theta_{e}) \propto 1 - 3cos \theta_{e} > 0}{Partie B R = , C = , R C = \epsilon \epsilon /\gamma = 35 ns}$
$0 \frac{ln(R2/R1)}{2\pi\gamma0H} 0 \frac{2\pi\epsilon0H}{ln(R2/R1)} s_{onde} s_{onde} 0 r e_{au}$

astable : seuils $\pm V_{sat}/2$, $T = 2\tau ln3$ avec $\tau = R_{sonde}C$
$2$
$\frac{lecture : T = 1,9 \cdot 10 \mu s \Rightarrow R_{sonde} = 87 \Omega \Rightarrow h = 10 cm}{\circ -1 théo 2 exp 2 Partie C \Delta H = +3,90 kJ \cdot mol (endothermique), Q = 3,3 \cdot 10 J, Q = 3,8 \cdot 10 J}$

$r 1 1$
$a = 0,56$ nm, $\mathcal{E}_{ion} = -3,5$ eV, $\mathcal{E}_{sép} = 29$ kJ par pastille
$V_{f} = 15$ L, $P = 1,2$ bar
$\mathcal{P}_{méca} = 14$ kW, $\mathcal{P}_{F} = 14$ kW, $D_{m0} = D_{m1} = 25 g \cdot s^{-1}$, coût $\simeq 25$ £
