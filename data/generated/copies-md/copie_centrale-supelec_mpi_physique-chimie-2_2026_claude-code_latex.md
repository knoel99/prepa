# Copie — Physique-chimie 2

Centrale-Supélec, concours d'admission 2026 — filière MPI
JO 2024 : comment ils nous ont fait vibrer...

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul sujet et des programmes officiels de
physique-chimie des filières MP2I et MPI : c'est une copie IA, pas un corrigé du jury. Les blocs
« Commentaire du correcteur » signalent les pièges intrinsèques de chaque question, jamais des
attentes attribuées à un rapport.

**Thème et fil directeur.** Le sujet suit un athlète dans l'eau et mesure, à chaque étape, un
transfert : transfert de quantité de mouvement au départ plongé ( **partie A.I**), transfert d'énergie
mécanique pendant la nage ( **A.II**), transfert d'électrons pour désinfecter le bassin ( **A.III**), transfert
d'information optique pour mesurer une vitesse d'écoulement ( **partie B**), transfert de quantité de
mouvement à l'eau lors du plongeon de haut vol ( **partie C**), transfert thermique enfin, entre le nageur
et la Seine ( **partie D**). Les quatre parties sont indépendantes et couvrent quatre chapitres distincts
du programme : mécanique du point, oxydoréduction en solution aqueuse, optique géométrique et
interférences à deux ondes, diffusion et transferts thermiques.

**Note de lecture.** L'énoncé indique que les questions « peu ou pas guidées » sont repérées par un
soulignement de leur numéro : dans ce sujet, il n'y en a que deux, **Q5** et **Q28**, et l'énoncé précise que
le barème y valorise la prise d'initiative et tient compte du temps de résolution. Ces deux questions
demandent d'expliciter les choix de modélisation et les valeurs estimées : c'est la démarche, pas le
résultat, qui est attendue, et une estimation clairement assumée vaut mieux qu'un chiffre sorti de
nulle part. Partout ailleurs le guidage est serré et l'exigence est celle du cours. Trois remarques de
structure :
• Les quatre parties sont indépendantes : on peut les traiter dans n'importe quel ordre, et l'abandon
d'une question ne condamne jamais la suivante (les résultats intermédiaires utiles sont redonnés
par l'énoncé).
• Cinq questions demandent explicitement de reproduire une figure (Q8, Q14, Q16, Q19) ou de
proposer un schéma (Q35). Elles ne se traitent pas en français : un schéma propre, avec sens des
flèches, foyers placés et grandeurs nommées, est la réponse.
• Une dizaine de questions se terminent par une application numérique (Q3, Q4, Q24, Q28, Q32,
Q33, Q34, Q36, Q39, Q40). Chacune se contrôle en homogénéité et en ordre de grandeur : c'est
le seul garde-fou disponible le jour J.
## Partie A — Étude du 100 m nage libre

**I — Première étape : plonger vite et loin**

**Q1**

**Stratégie.** Chute libre à deux dimensions : le système est le nageur assimilé à son centre de
masse $M$, dans le référentiel du bassin supposé galiléen, soumis à son seul poids (frottements de

l'air négligés par l'énoncé). On intègre deux fois, on cherche l'instant où l'altitude s'annule, puis
l'abscisse à cet instant.
**Rédaction.** On repère $M$ par $(x,z)$ dans le repère d'origine $O$ située au niveau de l'eau, à la
verticale de $M$, avec $\vec{u}_{x}$ horizontal dans le sens du mouvement et $\vec{u}_{z}$ vertical ascendant. À $t = 0$ :
$x(0) = 0$, $z(0) = H_{0}$ et $\vec{v}(0) = v_{0} cos\alpha\vec{u}_{x} + v_{0} sin\alpha\vec{u}_{z}$.
Le poids étant la seule force, la deuxième loi de Newton donne $\vec{a} = -g \vec{u}_{z}$, d'où par intégrations
successives
$x(t) = v_{0} cos\alpha t, z(t) = -\frac{1}{2}gt^{2} + v_{0} sin\alpha t + H_{0}.$

L'entrée dans l'eau a lieu à l'instant $t_{1} > 0$ tel que $z(t_{1}) = 0$, c'est-à-dire $\frac{1}{2}gt_{1}^{2} -v_{0} sin\alpha t_{1} -H_{0} = 0$.
Le discriminant $\Delta = v_{0}^{2} sin^{2} \alpha + 2gH_{0}$ est strictement positif ( $H_{0} > 0$), les deux racines sont de
signes opposés (leur produit vaut $-2H_{0}/g < 0$) : une seule est physiquement acceptable, la positive.

$\sqrt{v^{2} sin^{2} \alpha + 2gH}$
$v sin\alpha +$
$t_{1} = \frac{0 0 0}{g}$

puis, en reportant dans $x$ :

$L_{1} = v_{0} cos\alpha t_{1} = \frac{v_{0} cos\alpha}{g}\Bigl(v_{0} sin\alpha + \sqrt{v^{2} sin^{2} \alpha + 2gH}_{0 0}\Bigr)$

Contrôle. Pour $H_{0} = 0$ on retrouve $t_{1} = 2v_{0} sin\alpha/g$ et $L_{1} = v_{0}^{2} sin2\alpha/g$, la portée classique d'un tir
depuis le sol. Les deux expressions sont homogènes à un temps et à une longueur. $\square$

$\vec{v}_{0}$

$\alpha$
$M$

$H_{0}$

**niveau de l'eau**
$\frac{E}{\beta}$

$L_{1}$

Figure 1: Trajectoire du centre de masse pendant la phase de vol, tracée avec les valeurs de l'énoncé
( $H_{0} = 1,3$ m, $v_{0} = 5,0$ m $\cdot s^{-1}$) pour l'angle optimal $\alpha = 0,61$ rad de la question Q2 : la portée vaut
alors $L_{1} = 3,62$ m et le sommet de la parabole est à $1,72$ m au-dessus de l'eau. L'angle $\alpha$ est orienté,
l'angle d'entrée $\beta$ est pris en valeur absolue.

**Q2**

**Stratégie.** « Le nageur est plus rapide en dehors de l'eau » : à vitesse initiale imposée, tout mètre
gagné en vol est un mètre parcouru à $\approx 4$ m $\cdot s^{-1}$ au lieu de $2$ à $3$ m $\cdot s^{-1}$. Le plongeon idéal est donc
celui qui maximise $L_{1}$ : on lit l'abscisse du maximum sur le graphe de gauche de la figure 3, puis la
durée correspondante sur celui de droite, et on recoupe avec Q1.
**Rédaction.** Le graphe de gauche présente un maximum net :

$L_{1}^{max} \simeq 3,6 m$ pour $\alpha \simeq 0,61 rad \simeq 35^{\circ}$

$\frac{t_{1} \simeq 0,89 s}{0,573 et cos}$
Le graphe de droite, lu à la même abscisse, donne .
Vérification par Q1. Avec $\alpha = 0,61$ rad, $sin\alpha = \alpha = 0,820$ :
$\sqrt{8,2 + 25,5}\surd$
$t_{1} = \frac{5,0 \times 0,573 + (5,0 \times 0,573)^{2} + 2 \times 9,81 \times 1,3}{9,81} = \frac{2,87 +}{9,81} = \frac{2,87 + 5,81}{9,81} = 0,88 s,$

puis $L_{1} = 5,0\times0,820\times0,88 = 3,6$ m. Les deux lectures graphiques sont confirmées à mieux que 2%.
$\square$

$4 3,62$ **m**
$1.2$
$3$
**) )** $1 0,89$ **s**
**m(** $2$ **s(**
$1 t1 0.8$
$L$
$1 0.6$

$0 0.4$
$0 0.5 1 1.5 0 0.5 1 1.5$
$\alpha$ **(rad)** $\alpha$ **(rad)**

Figure 2: Reconstruction de la figure 3 à partir des expressions de Q1 et des données numériques
de l'énoncé. Le maximum de $L_{1}$ est plat : entre $0,50$ et $0,70$ rad, $L_{1}$ varie de moins de $1,5$ %, ce qui
borne la précision de la lecture de $\alpha$ mais rend le plongeon tolérant à l'erreur d'exécution.

**Commentaire du correcteur.** Deux pièges. D'abord le critère d'optimisation : rien n'est
demandé sur la vitesse d'entrée ni sur la hauteur du sommet, c'est bien $L_{1}$ qu'il faut maximiser, et
la phrase « le nageur est plus rapide en dehors de l'eau » est là pour le dire. Ensuite l'unité : l'axe
est gradué en radians et la question demande $\alpha$ « en degrés » ; oublier la conversion $0,61 rad = 35^{\circ}$
coûte le point. Enfin, on n'oubliera pas que $\alpha = 45^{\circ}$ n'est pas l'optimum ici : le tir part d'une
altitude non nulle, ce qui déplace l'optimum vers les angles plus petits.

**Q3**

**Stratégie.** La question porte sur la norme de la vitesse : c'est un invariant énergétique. Le poids
étant la seule force, il dérive d'une énergie potentielle et l'énergie mécanique se conserve — aucun
calcul de composantes n'est nécessaire, et c'est précisément ce qui fait disparaître $\alpha$.
**Rédaction.** Entre le départ ( $z = H_{0}$, $\Vert\vec{v}\Vert = v_{0}$) et l'entrée dans l'eau ( $z = 0$, $\Vert\vec{v}\Vert = v_{E}$), le
système n'est soumis qu'à son poids, force conservative ; le théorème de l'énergie mécanique donne

$\sqrt{v^{2} + 2gH_{0}}$
$\frac{1}{2}mv_{E}^{2} + 0 = \frac{1}{2}mv_{0}^{2} + mgH_{0} =\Rightarrow v_{E} = 0$

Cette expression ne fait pas intervenir $\alpha$ : l'angle de départ n'a aucune influence sur la norme de la
vitesse d'entrée, il n'agit que sur sa direction. Numériquement :

$\sqrt{50,5}_{2}\sqrt{25,0 + 25,5} -_{1}$
$v_{E} = (5,0) + 2 \times 9,81 \times 1,3 = = \surd =\Rightarrow v_{E} = 7,1 m \cdot s$

soit $26$ km $\cdot h^{-1}$. $\square$

**Commentaire du correcteur.** On peut aussi conclure par les composantes ( $v_{E}^{2} = v_{x}^{2} +v_{z}^{2}$ avec
$v_{x} = v_{0} cos\alpha$ et $v_{z} = v_{0} sin\alpha - gt_{1}$), mais il faut alors développer le carré du radical de Q1 : c'est
trois fois plus long et une occasion d'erreur de signe. Le théorème de l'énergie mécanique est la voie
attendue, à condition d'énoncer son hypothèse — seul le poids travaille, ce qui n'est vrai que parce
que l'énoncé néglige les frottements de l'air. La comparaison finale mérite d'être écrite : $7,1$ m $\cdot s^{-1}$,
c'est plus du double de la vitesse de nage en crawl ( $2,0$ à $3,0$ m $\cdot s^{-1}$), ce qui justifie qu'on cherche à
prolonger la phase aérienne puis la coulée.

**Q4**

**S** L' **t** é **r** n **a** o **t** n **é** c **g** é **ie** i**.** mLp'oasnegluende'eenxtprréeesesisotnceelnuifdouncvteicotneudrev $L$ ites(seetavneocnl'dheor $t$ iz)on:taoleneénlim $E$ i:ne $tatn\beta$ p $=$ ar $\vert$ l $va_{z}($ r $te_{1}$ l$)$ a $\vert/$ ti $vo_{x}$ n.
$1 1 1$
$L_{1} = v_{0} cos\alpha t_{1}$.
**Rédaction.** En $E$ : $v_{x} = v_{0} cos\alpha > 0$ et $v_{z}(t_{1}) = v_{0} sin\alpha - gt_{1}$, négatif puisque le nageur
descend. L'angle $\beta$ étant pris en valeur absolue,

$tan\beta = \frac{-v_{z}(t_{1})}{v_{x}} = \frac{gt_{1} - v_{0} sin\alpha}{v_{0} cos\alpha}$ avec $t_{1} = \frac{L_{1}}{v_{0} cos\alpha},$

d'où $\bigl( \bigr)$
$\beta = arctan \frac{gL_{1}}{v^{2} cos^{2} \alpha} - tan\alpha$

$\frac{0}{2}$
Application avec $L_{1} = 3,62$ m, $\alpha = 0,61$ rad ( $cos \alpha = 0,672$, $tan\alpha = 0,699$) :

$tan\beta = \frac{9,81 \times 3,62}{25,0 \times 0,672} - 0,699 = 2,12 - 0,70 = 1,42 =\Rightarrow \beta \simeq 55^{\circ}$

Contrôle. $cos\beta = v_{x}/v_{E} = 4,10/7,11 = 0,576$, soit $\beta = 54,8^{\circ}$ : cohérent avec Q3.

avanLceesr,deesutxpeexrtdrêume,ees.t lSein $\beta$ ag $\rightarrow$ eur $\pi$ p$/2$ iq,ule'enentréperoefsotndveerutric—aleil: dleavvraitersesmeohnotreirz,ocnetaqleu,i sceouûlteeudtuiletepmopusr

es(ratisdlqoeunlegaudedeuisrbt,laelnascssueu.rreSf,aigc $\beta$ eerf $\rightarrow$ breon $0$ dt,'aella'eeuno)tffreeétretileesnàt'ylr'aeasaapunluteesst:dmeleacxcooiumrlpéaeslefs,roaluapspdleé'eclaéaulés.ruartfiaocneedtel'pimlepinacfotuseotntsuvriotloeuntt $\square$ es

**Commentaire du correcteur.** Trois occasions de perdre des points. (i) Le signe : $v_{z}(t_{1}) < 0$,
et $\beta$ est absolu — l'énoncé le précise dans la légende de la figure 2 ; écrire $tan\beta = v_{z}/v_{x}$ donne un
angle négatif. (ii) L'expression demandée est en $L_{1}$, pas en $t_{1}$ : la substitution $t_{1} = L_{1}/(v_{0} cos\alpha)$
est le geste attendu. (iii) « Citer un inconvénient » demande deux phrases, une par extrême, et des
arguments physiques (perte de vitesse horizontale d'un côté, surface d'impact de l'autre) — pas un
commentaire esthétique sur le plongeon.

**II — Deuxième étape : nager à fond le 100 m nage libre**

**Q5** (question à prise d'initiative)

**Stratégie.** Aucune donnée n'est fournie : tout doit être lu sur les figures 5 et 6. Le chemin le plus
court est le travail de la force propulsive. En régime établi, la vitesse du nageur est constante : la
force propulsive oyenne compense exactement la tr née, et le travail mécanique fourni sur une
$\frac{m}{F} \frac{aî}{F}$
distance $L$ vaut $L$. La figure 5 donne directement et la vitesse (par les $18,9$ m du dispositif).
On recoupe ensuite avec la figure 6, puis on convertit en dépense métabolique via un rendement.

**Rédaction.**
1. Lecture de la figure 5 (« MAD system »). Entre les deux traits pointillés, situés à $t \simeq 1,0$ s et
$t \simeq 14,0$ s, on compte $14$ appuis pour les $18,9$ m du dispositif. D'où

$v \simeq \frac{18,9}{13,0} = 1,5 m \cdot s^{-1}, T_{cycle} \simeq \frac{13,0}{14} = 0,93 s.$

Chaque appui est une impulsion à peu près triangulaire, de valeur crête $F_{max} \simeq 1,9 \times 10^{2}$ N et de
base $\simeq 0,75$ s. La force moyenne sur un cycle vaut donc

$F \simeq \times \frac{F_{max} \times 0,75}{2} \simeq \frac{190 \times 0,75}{2 \times 0,93} \simeq 0,8 \times 10 N.$
$1 2$
$T_{cycle}$

2. Travail mécanique sur 100m. Les capteurs étant fixes par rapport a assin, le nageur avance
$\frac{u b}{F}$
en s'appuyant dessus : le travail qu'il fournit sur une distance $L$ est $W = L$. Dans les conditions
du MAD system (bras seuls, $1,5$ m $\cdot s^{-1}$) :

$W \simeq 80 \times 100 = 8 \times 10^{3} J.$

En sprint réel, le nageur ance plutôt à $2,0$ m $\cdot s^{-1}$ ; la traînée hydrodynamique variant comme $v^{2}$,
$\frac{av}{F} 2 2$
la force moyenne devient $\simeq 80 \times (2,0/1,5) \simeq 1,5 \times 10$ N, d'où

$W \simeq 1,5 \times 10^{4} J ($ travail mécanique sur $100 m)$

3. Recoupement par la figure 6. Sur la phase aquatique d'un bras ( $0$ à $0,75$ s), la force moyenne
vaut environ $55$ N (elle passe de $\simeq 25$ N en ES-DC à $\simeq 140$ N pendant l'insweep, puis $\simeq 50$ N en
upsweep) e a vitesse moyenne de la main $\simeq 2,6$ m $\cdot s^{-1}$. La puissance développée par un bras est
$\frac{t l}{F} 2$
donc $P \simeq v \simeq 1,4 \times 10$ W. En crawl les bras alternent : à tout instant l'un des deux est en
phase aquatique, la puissance moyenne reste de l'ordre de $1,5\times10^{2}$ W, et sur les $50$ s d'un 100m cela
redonne $W \simeq 7 \times 10^{3}$ J. Les deux estimations concordent à l'ordre de grandeur près : $W \sim 10^{4}$ J.

4. Comparaison. La barre chocolatée apporte

$E_{barre} = 205 \times 10^{3} \times 4,18 = 8,6 \times 10^{5} J.$

Le travail mécanique du sprint n'en représente donc que $W/E_{barre} \simeq 2 \times 10^{-2}$, soit moins de $2\%$.
Le muscle et la nage sont toutefois très peu efficaces : en prenant un rendement global $\eta \simeq 10\%$
(le reste est dissipé en chaleur et communiqué à l'eau mise en mouvement), la dépense métabolique
atteint
$E_{métabolique} \simeq \frac{W}{\eta} \simeq 1,5 \times 10^{5} J \simeq 36 kcal \simeq \frac{1}{6}$ barre chocolatée

Un 100m nage libre coûte donc, au plus, le sixième d'une barre chocolatée : l'apport énergétique
des aliments est colossal devant le travail mécanique d'un sprint. $\square$

**Commentaire du correcteur.** C'est l'une des deux questions à prise d'initiative : le barème
récompense la démarche explicitée, pas la valeur. Trois exigences. (i) Annoncer les lectures
graphiques (nombre d'appuis, force crête, durée) avant de les utiliser : un chiffre non sourcé
n'est pas une estimation, c'est une invention. (ii) Distinguer le travail mécanique de la dépense
métabolique : sauter cette étape fait conclure qu'un 100m coûte $2\%$ d'une barre, ce qui est vrai
mais ne répond pas à la question posée en termes d'« énergie dépensée par un nageur ». (iii)
Conserver un seul chiffre significatif : toute estimation ici est à $\pm50\%$, et écrire $1,47 \times 10^{4}$ J serait
une fausse précision. Le piège classique est d'utiliser directement la vitesse de la main ( $\simeq 2,6$ m $\cdot s^{-1}$)
comme vitesse d'avancement du nageur : ce sont deux grandeurs différentes, la main recule dans
l'eau pendant que le corps avance.

**III — Traitement de l'eau du centre aquatique olympique**

**Q6**

**Stratégie.** On identifie chaque couple par le produit observé à l'électrode : $H_{2}$ et $HO^{-}$ en (A)
désignent le couple de l'eau écrit en milieu basique, $Cl_{2}$ en (B) désigne le couple $Cl_{2}/Cl^{-}$. On
combine les deux demi-équations en éliminant les électrons.
**Rédaction.** Les deux couples mis en jeu sont

$H_{2}O/H_{2(g)} : 2H_{2}O + 2e^{-} = H_{2(g)} + 2HO_{(aq)}^{-} (E_{1}^{\circ} = -0,83 V)$

$Cl_{2(g)}/Cl_{(aq)}^{-} : Cl_{2(g)} + 2e^{-} = 2Cl_{(aq)}^{-} (E_{3}^{\circ} = 1,36 V)$

À l'électrode (A) le premier couple fonctionne dans le sens de la réduction, à l'électrode (B) le second
dans le sens de l'oxydation. La somme, où les électrons se compensent, donne l'équation bilan de
l'étape 1 :
$2H_{2}O_{(l)} + 2Cl_{(aq)}^{-} = H_{2(g)} + Cl_{2(g)} + 2HO_{(aq)}^{-}$

Cohérence des données. $E_{1}^{\circ}$ et $E_{2}^{\circ}$ décrivent le même couple de l'eau, écrit en milieu basique ou
acide. La relation de Nernst à $pH = 14$ donne en effet $E(H^{+}/H_{2}) = E_{2}^{\circ} - 0,06 \times 14 = -0,84$ V, soit
bien $E_{1}^{\circ}$ à l'arrondi près. $\square$

**Commentaire du correcteur.** Le piège est le choix entre $E_{1}^{\circ}$ et $E_{2}^{\circ}$. L'énoncé indique que
l'on forme des ions hydroxyde à l'électrode (A) : la demi-équation attendue est celle qui les fait
apparaître, donc l'écriture en milieu basique et le potentiel $E_{1}^{\circ}$. Utiliser $E_{2}^{\circ} = 0,00$ V conduirait, aux
questions Q9 et Q10, à des constantes fausses de plusieurs ordres de grandeur. Autre vérification
à ne pas sauter : l'équation bilan doit être équilibrée en charge ($-2$ de chaque côté) autant qu'en
éléments.

**Q7**

**Rédaction.** L'espèce oxydée est celle qui cède les électrons : l'ion chlorure $Cl^{-}$, dont le nombre
d'oxydation du chlore passe de $-I$ à $0$ dans $Cl_{2}$ ; l'oxydation a lieu à l'électrode (B).

L'espèce réduite est celle qui capte les électrons : l'eau $H_{2}O$, dont le nombre d'oxydation de
l'hydrogène passe de $+I$ à $0$ dans $H_{2}$ ; la réduction a lieu à l'électrode (A).

oxydée : $Cl_{(aq)}^{-} ($ électrode B$) ;$ réduite : $H_{2}O_{(l)} ($ électrode A$)$

$\square$

**Commentaire du correcteur.** Vocabulaire : l'espèce « oxydée » est le réducteur du couple,
celui qui subit l'oxydation — l'inversion est l'erreur la plus fréquente sur ce type de question. On
répond en nommant les espèces de départ ( $Cl^{-}$ et $H_{2}O$), pas les produits.

**Q8**

**Stratégie.** Trois informations à porter, et une seule règle à appliquer : l'électrode où a lieu
l'oxydation est l'anode, elle est reliée à la borne $+$ du générateur ; le courant sort de la borne
$+$, traverse la solution de l'anode vers la cathode, et les électrons circulent en sens inverse dans les
fils.
**Rédaction.** L'électrode (A), siège d'une réduction, est la cathode (borne $-$) ; l'électrode (B),
siège d'une oxydation, est l'anode (borne $+$). Les électrons, libérés en (B), traversent le fil de (B)
vers le générateur puis du générateur vers (A). Le courant, de sens conventionnel opposé, va donc
du générateur vers (B), traverse la solution de (B) vers (A) — porté par la migration des ions, $Na^{+}$
vers la cathode et $Cl^{-}$, $HO^{-}$ vers l'anode — puis revient de (A) au générateur.

$i - + i$
$- G -$
$e e$
Électrode (A) Électrode (B)

bulles de bulles de
$H_{2(g)} Cl_{2(g)}$

$i$ dans la solution
Eau de piscine : $Na_{(aq)}^{+}, Cl_{(aq)}^{-}$

**cathode** ($-$) : **réduction anode** ( $+$) : **oxydation**
$2H_{2}O + 2e^{-} \rightarrow H_{2} + 2HO^{-} 2Cl^{-} \rightarrow Cl_{2} + 2e^{-}$

Figure 3: Figure 8 reproduite et complétée : sens de circulation des électrons (bleu), sens positif du
courant $i$ (rouge, sortant de la borne $+$ du générateur), nature de la réaction à chaque électrode.
Dans la solution, le courant circule de l'anode (B) vers la cathode (A).

$\square$

**Commentaire du correcteur.** L'erreur classique consiste à transposer le schéma d'une pile :
dans une pile l'anode est la borne $-$, dans un électrolyseur elle est reliée à la borne $+$ du générateur.
La règle qui ne trompe pas est indépendante du dispositif : anode = oxydation, et le courant entre
dans la solution par l'anode. Il faut aussi que les trois informations demandées figurent effectivement
sur le dessin — électrons, courant, nature des réactions — et non dans un paragraphe à côté.

**Q9**

**Stratégie.** Le caractère favorisé d'une réaction d'oxydoréduction se lit sur l'ordre des potentiels
standard : la réaction thermodynamiquement favorisée est celle qui fait réagir l'oxydant du couple
de plus haut potentiel avec le réducteur du couple de plus bas potentiel. On peut de plus chiffrer la
constante d'équilibre.
**Rédaction.** Dans l'étape 1, l'oxydant qui réagit est $H_{2}O$, du couple de potentiel $E_{1}^{\circ} = -0,83$ V,
et le réducteur est $Cl^{-}$, du couple de potentiel $E_{3}^{\circ} = 1,36$ V. On a $E_{1}^{\circ} < E_{3}^{\circ}$ : l'oxydant mis en jeu
est le plus faible des deux et le réducteur le plus faible aussi. C'est exactement l'inverse de la règle
dLua «réagcatmiomnad»e l;'élatarpéeac1tieosnt ndaotnucrethlleeremsotdlyanraémacitqiuoenmiennvtertsreès( $H$ d $é_{2}$ f $+$ av $C$ or $li_{2}$ sé $\rightarrow$ e. $2HCl$, violente et connue).

Quantitativement, avec $n = 2$ électrons échangés et à $25^{\circ}$ C :
$\circ \circ \circ \circ -73$
$log K = \frac{n(E_{1} - E_{3})}{0,06} = \frac{2 \times (-0,83 - 1,36)}{0,06} = -73 =\Rightarrow K \simeq 10 \ll 1$

La transformation ne peut donc pas se produire spontanément : c'est le générateur qui, en imposant le
sens du courant, force le système à évoluer dans ce sens — d'où le terme d'électrolyse (transformation
forcée). $\square$

**Commentaire du correcteur.** La question demande une justification qualitative : la
comparaison des deux potentiels standard suffit, à condition de préciser lequel joue le rôle d'oxydant
et lequel celui de réducteur dans le sens de l'équation écrite. Le calcul de $K^{\circ}$ est un bonus qui
sécurise la réponse, mais il faut alors ne pas se tromper sur $n$ : c'est $2$ ici, et oublier ce facteur divise
l'exposant par deux. Attention enfin à la conclusion : « défavorisée » ne signifie pas « impossible »
— elle a bien lieu, mais parce qu'un travail électrique extérieur est fourni.

**Q10**

**Stratégie.** L'étape 2 est une dismutation du dichlore : $Cl_{2}$ y est à la fois oxydé (en $ClO^{-}$) et réduit
(en $Cl^{-}$). On l'obtient en combinant les deux couples du chlore, ce qui donne $K^{\circ}$ par la relation
entre constante d'équilibre et potentiels standard.
**Rédaction.** Les potentiels fournis correspondent aux demi-équations

$(1) \frac{1}{2}Cl_{2(g)} + e^{-} = Cl_{(aq)}^{-} E_{3}^{\circ} = 1,36 V,$

$(2) ClO_{(aq)}^{-} + H_{2}O_{(l)} + e^{-} = \frac{1}{2}Cl_{2(g)} + 2HO_{(aq)}^{-} E_{4}^{\circ} = 0,42 V.$

La différence $(1)-(2)$ redonne exactement l'équation de l'étape 2 : $Cl_{2(g)} +2HO^{-} = Cl^{-} +ClO^{-} +$
$H_{2}O$, avec $n = 1$ électron échangé. Sa constante d'équilibre s'écrit

$\circ \frac{[Cl^{-}]}{c^{\circ}} \cdot \frac{[ClO^{-}]}{c^{\circ}} \circ \circ \circ$
$K = \bigl( \bigr)_{2}$ et $log K = \frac{n(E_{3} - E_{4})}{0,06} = \frac{1,36 - 0,42}{0,06} = 15,7.$
$\frac{P_{Cl2}}{P^{\circ}} \cdot \frac{[HO^{-}]}{c^{\circ}}$

$K^{\circ} \simeq 5 \times 10^{15} \gg 1$

La dismutation du dichlore en milieu basique est donc quantitative : tout le $Cl_{2}$ produit à l'étape 1
est converti, ce qui justifie l'hypothèse de transformation totale faite par l'énoncé pour la suite. $\square$

**Commentaire du correcteur.** Deux vigilances. D'abord l'écriture de $K^{\circ}$ : $Cl_{2}$ est gazeux,
son activité est $P_{Cl2}/P^{\circ}$, et l'eau, solvant, a une activité égale à $1$ — la faire figurer au numérateur
est une faute d'expression. Ensuite le nombre d'électrons : en écrivant les demi-équations avec $\frac{1}{2}Cl_{2}$
on obtient directement $n = 1$ ; si on les écrit avec $Cl_{2}$ entier, on trouve $n = 2$ pour le double de
l'équation demandée, donc $K^{\circ}$ au carré. C'est l'erreur qui coûte le plus cher ici, et le contrôle est
simple : $n$ est le nombre d'électrons échangés par équation-bilan telle qu'elle est écrite dans l'énoncé.

**Q11**

**Stratégie.** La charge qui traverse la cellule pendant une heure se convertit en quantité d'électrons
par la constante de Faraday ; la stœchiométrie des étapes 1 puis 2 fait le reste.
**Rédaction.** La charge écoulée pendant $t = 1,0$ h vaut $Q = I t = 20 \times 3600 = 7,2 \times 10^{4}$ C, d'où

$n(e^{-}) = \frac{I t}{F} = \frac{7,2 \times 10^{4}}{96485} =\Rightarrow n(e^{-}) = 0,75 mol$

$n$ L $($'é $et_{-}$ a$)$ p$/$ e $2$ 1 $=$ é $0$ c$,$ h $3$ a $7$ nmgeol. $2$ Eéllleectprroondsuiptasrimmuolltéacnuélme ednet d $n$ i $($ c $H$ hl $O$ o $r_{-}$ e$)$ f $=$ orm $n($ é $ee_{-})$ ( $2=Cl0^{-},75\rightarrow$ mo $C$ l $l._{2} + 2e^{-}$) : $n(Cl_{2}) =$

L'étape 2, totale, consomme $1 Cl_{2}$ et $2 HO^{-}$ pour former $1 ClO^{-}$. Les deux réactifs sont ici en
proportions exactement stœchiométriques ( $0,37$ et $0,75$ mol), donc

$n(ClO^{-}) = n(Cl_{2}) = 0,37 mol par heure$

$\square$

**Commentaire du correcteur.** Le facteur $2$ est le seul vrai piège : il apparaît une fois (électrons
ve $\rightarrow$ xéraidcfitiecerhmlaoeurnept),aecssteanqgueeiqseeusetrélp'piroèéntceihspyéamdsreoànxtyl'dléeetasnpe'neess2td,puoaùs«llicemycritaleapnpfteor—rmtéi $C$ l» $ln^{2}$ ev$:$ al $C$'ne $l$ ts $O$ é $t^{-}$ ppaavsra,ull'etésn $1$ do$:$ en $1$ uc.xé.Iéltavpaeustsl'aempbeionîetednet

**Q12**

**Stratégie.** On remonte à la quantité d'ions chlorure consommés à l'étape 1, on la convertit en
masse de $NaCl$, puis on la compare au stock dissous dans le bassin, que l'on obtient par le volume
$\times$ la concentration massique.
**Rédaction.** L'étape 1 consomme $2$ ions chlorure par dichlore formé : $n(Cl^{-}) = 2n(Cl_{2}) =$
$n(e^{-}) = 0,75$ mol par heure. Avec $M(NaCl) = 23,0 + 35,5 = 58,5$ g $\cdot$ mo $l^{-1}$ :

$m(NaCl) = 0,75 \times 58,5 \simeq 44 g par heure$

Le bassin a pour volume $V = 1250 \times 3 = 3,75 \times 10^{3} m^{3} = 3,75 \times 10^{6}$ L, et contient donc

$m_{dispo} = 5 \times 3,75 \times 10^{6} = 1,9 \times 10^{7} g = 19$ tonnes de $NaCl.$

Le rapport vaut $1,9\times10^{7}/44 \simeq 4\times10^{5}$ : même sans régénération des ions chlorure, le stock dissous
permettrait $4 \times 10^{5}$ heures de traitement, soit près de cinquante ans de fonctionnement continu.

La quantité disponible est très largement suffisante $($ facteur $4 \times 10^{5})$

$\square$

**Commentaire du correcteur.** Deux étourderies guettent : la conversion $1 m^{3} = 10^{3}$ L (un
facteur $1000$ sur le stock), et le passage de $n(Cl_{2})$ à $n(Cl^{-})$, qui demande de multiplier par $2$ — soit
$n(Cl^{-}) = n(e^{-})$, coïncidence commode qui mérite d'être signalée plutôt que subie. La conclusion
doit être chiffrée : « suffisante » sans le rapport $4 \times 10^{5}$ ne démontre rien. On peut ajouter que la
production d'hypochlorite est lente à l'échelle du bassin ( $0,37$ mol dans $3,75\times10^{6}$ L, soit $10^{-7}$ mol $\cdot L^{-1}$
par heure) : le traitement fonctionne en permanence, en circuit fermé, et non par à-coups.

**Q13**

**S** $l$ d $o$ i **t** $g$ m **r** $\bigl($ **a** i $[$ n $C$ **t** u **é** $l$ e $O$ **gi** $l^{-}$ **e** e$]$**.**$/$ ra $[H$ pL $C$ peo $lO$ rrta$]$,p $\bigr)$ d.pooOnrntc lrdeeegpmaHrad.nedéalosres lcite qsuure flaaitrle'laajtoiount dd'u'énquaicliibdreefoarctid:oi-lbparsoiqtounee $p$ la $H$ ba $=$ se $pCKlO^{a -}+$,

**Rédaction.** Pour le couple $HClO/ClO^{-}$ de $pK_{a} = 7,5$ :

$[ClO^{-} ] p_{H-pKa}$
$\frac{(aq)}{[HClO_{(aq)}]} = 10 .$

À $pH = 8,0$ ce rapport vaut $10^{0,5} = 3,2$ : l'ion hypochlorite prédomine nettement.

$2H$ L $O$' $a_{+}$ ci $+$ de $SO$ s $u_{2}l_{-}$ fu.rLiqeuseioensts $H$ un $Od_{+}$ iaaciidnesifaoprtpo:rtdéisssroéuags,isislenlitbaèvreecqluaabnatisteatmivaejmoreintatir $He_{2}$ d $S$ u $Om_{4}$ i $+$ lie $2$ u $H$, $C_{2}OlO\rightarrow_{-}$,
$3 4 3$
selon
$H_{3}O^{+} + ClO^{-} = HClO + H_{2}O, K^{\circ} = 10^{pKa} = 10^{7,5} \gg 1 ($ réaction totale$).$

Chaque mole d'ions oxonium versée transforme donc une mole de $ClO^{-}$ en $HClO$ : le rapport
$[ClO^{-}]/[HClO]$ diminue, et avec lui le pH puisque $pH = pK_{a} + log$ (rapport). Pour ramener le pH
dans la fourchette visée :

$pH = 7,6 \Rightarrow \frac{[ClO^{-}]}{[HClO]} = 1,3; pH = 7,2 \Rightarrow \frac{[ClO^{-}]}{[HClO]} = 0,50.$

Passer de $pH = 8,0$ à $[7,2;7,6]$ revient à faire chuter le rapport de $3,2$ à $\approx 1$

Autrement dit, l'acide fort déplace le couple vers sa forme acide $HClO$. C'est doublement
favorable : le pH revient dans la plage de confort des nageurs, et l'espèce désinfectante devient

majoritairement $HClO$, molécule neutre bien plus efficace que l'anion $ClO^{-}$ pour traverser les
membranes bactériennes. $\square$

**Commentaire du correcteur.** L'énoncé impose l'outil : c'est le rapport de concentrations qu'il
faut faire parler, pas une formule de pH — le programme précise d'ailleurs qu'aucune formule de
calcul de pH n'est exigible. Le raisonnement attendu tient en trois maillons : (i) $H_{2}SO_{4}$ est un acide
fort, donc source quantitative de $H_{3}O^{+}$ ; (ii) ces ions sont consommés par $ClO^{-}$, base majoritaire,
avec une constante $10^{7,5}$ qui rend la réaction totale ; (iii) le rapport diminue, donc le pH. Sauter
le maillon (ii) donne l'impression que le pH baisserait « tout seul » sans interaction avec le chlore
actif, ce qui est faux : c'est le couple $HClO/ClO^{-}$ qui tamponne le milieu.
## Partie B — Vélocimétrie laser à franges

**I — Expansion du faisceau**

**Q14**

**Stratégie.** Un faisceau parallèle doit entrer et ressortir parallèle : le système est afocal. Pour deux
lentilles convergentes, cela impose que le foyer image de la première coïncide avec le foyer objet de
la seconde, $F_{1}^{\prime} \equiv F_{2}$. Le tracé d'un rayon marginal donne ensuite tout.
**Rédaction.** On place $\mathcal{L}_{1}$ puis $\mathcal{L}_{2}$ à la distance $D = f_{1}^{\prime} + f_{2}^{\prime}$, de sorte que $F_{1}^{\prime} \equiv F_{2}$. Un rayon
incident parallèle à l'axe, à la distance $d_{0}/2$ de celui-ci, émerge de $\mathcal{L}_{1}$ en passant par $F_{1}^{\prime}$ ; comme ce
point est le foyer objet de $\mathcal{L}_{2}$, il ressort de $\mathcal{L}_{2}$ parallèle à l'axe. Le faisceau de sortie est donc bien
parallèle, et son rayon vaut $d_{0}^{\prime}/2$. Pour $\tau = d_{0}^{\prime}/d_{0} > 1$, il faut $f_{2}^{\prime} > f_{1}^{\prime}$.

$\mathcal{L}_{1} \mathcal{L}2$

$d\frac{\prime}{0 0}d$ **axe optique**
$F1 F_{1}^{\prime} \equiv F_{2} F_{2}^{\prime}$

$\frac{\prime}{1} \frac{\prime}{\prime \prime 2}$
$\frac{f f}{1 2}D = f + f$

Figure 4: Q14 — expanseur képlérien : deux lentilles convergentes en système afocal ( $F_{1}^{\prime} \equiv F_{2}$).
Le tracé est fait pour $f_{2}^{\prime} = 2f_{1}^{\prime}$, soit $\tau = 2$. Noter le point de concentration de l'énergie en $F_{1}^{\prime}$, à
l'intérieur du système, et l'inversion du faisceau (le rayon marginal supérieur ressort en bas).

$\square$

**Q15**

**Rédaction.** Le rayon marginal, incident à la hauteur $h = d_{0}/2$, coupe l'axe en $F_{1}^{\prime}$ après $\mathcal{L}_{1}$ : sa
pente entre les deux lentilles vaut $-h/f_{1}^{\prime}$. Il parcourt ensuite la distance $f_{2}^{\prime}$ entre $F_{1}^{\prime}$ et $\mathcal{L}_{2}$, où il
arrive donc à la hauteur $\prime$
$h^{\prime} = -\frac{h}{f^{\prime}}_{1} \times f_{2}^{\prime},$ soit $\vert h^{\prime}\vert = h \frac{f_{2}}{f^{\prime}}_{1}.$

Comme $d_{0}^{\prime} = 2\vert h^{\prime}\vert$ et $d_{0} = 2h$ : $\prime \prime$
$\tau = \frac{d_{0}}{d_{0}} = \frac{f_{2}}{f^{\prime}}$

$1$

La condition $\tau > 1$ s'écrit $f_{2}^{\prime} > f_{1}^{\prime}$. $\square$

**Commentaire du correcteur.** La démonstration doit passer par un rayon particulier identifié
(le rayon marginal parallèle à l'axe) et non par une invocation vague du grandissement : un système
afocal n'a pas de grandissement transversal au sens usuel, seulement un grandissement angulaire et
un rapport de diamètres de faisceau. Le signe $-$ est physique (le faisceau est inversé) : on prend le
rapport en valeur absolue puisque $\tau$ compare deux diamètres.

**Q16**

**Stratégie.** Même condition d'afocalité, mais la première lentille est divergente : $f_{3}^{\prime} < 0$. Le foyer
image de $\mathcal{L}_{3}$ est avant elle, et il doit coïncider avec le foyer objet de $\mathcal{L}_{1}$ : $F_{3}^{\prime} \equiv F_{1}$, ce qui place les
deux lentilles à la distance $D = f_{1}^{\prime} + f_{3}^{\prime} = f_{1}^{\prime} - \vert f_{3}^{\prime}\vert$.

**Rédaction.** Un rayon incident parallèle à l'axe à la hauteur $d_{0}/2$ émerge de $\mathcal{L}_{3}$ en semblant
provenir de $F_{3}^{\prime}$ ; ce point étant le foyer objet de $\mathcal{L}_{1}$, le rayon ressort de $\mathcal{L}_{1}$ parallèle à l'axe, à
une hauteur plus grande. Aucun point de convergence n'existe dans le système : c'est l'avantage
recherché.

$\mathcal{L}_{1}$
$\mathcal{L}_{3}$

$d\frac{\prime}{0 0}d$ **axe optique**
$F_{3}^{\prime} \equiv F_{1} F_{1}^{\prime}$

$\frac{\prime}{1}f$
$\frac{\prime}{3}\vert f \vert D\frac{\prime \prime}{1 3}= f - \vert f \vert$

Figure 5: Q16 — expanseur galiléen : la divergente $\mathcal{L}_{3}$ précède la convergente $\mathcal{L}_{1}$, avec $F_{3}^{\prime} \equiv F_{1}$.
Tl'ernaccéompboruerm $\vert$ e $fn_{3}^{\prime}\vert$ t $=D f=_{1}^{\prime}/f2_{\prime}$,$-$ so $\vert$ i $ft_{\prime}\vert\tau e^{\prime}$ s $=$ t in $2$ f.érLieeurfaàisc $fe_{\prime}$ a.u n'est jamais focalisé à l'intérieur du système, et

$1 3 1$

$\square$

**Q17**

**Rédaction.** Le rayon marginal, incident à la hauteur $h = d_{0}/2$, semble issu de $F_{3}^{\prime}$ situé à la distance
$\vert$ e $ft_{3}^{\prime}$ y $\vert$ eanrraivmeoàntladhea $\mathcal{L}u_{3}$ te:usra $hp_{\prime}$ e $=$ nt $h$ e $fa_{\prime}$ p$/$ r $\vert$ è $fs_{\prime}\vert\mathcal{L}$. $3$ Dv'oaùut $h/\vert f_{3}^{\prime}\vert$. Il parcourt la distance $f_{1}^{\prime}$ entre $F_{1} \equiv F_{3}^{\prime}$ et $\mathcal{L}_{1}$,

$1 3$

$\prime \prime \prime \prime$
$\tau = \frac{d_{0}}{d_{0}} = \frac{f_{1}}{\vert f^{\prime}\vert} = -\frac{f_{1}}{f^{\prime}}$

$3 3$

( $f_{3}^{\prime} < 0$, donc $\tau^{\prime} > 0$ ; la condition $\tau^{\prime} > 1$ s'écrit $f_{1}^{\prime} > \vert f_{3}^{\prime}\vert$). $\prime \square$

**Commentaire du correcteur.** La valeur absolue n'est pas une coquetterie : $f_{3}$ est négatif
pour une divergente, et écrire $\tau^{\prime} = f_{1}^{\prime}/f_{3}^{\prime}$ sans commentaire donne un taux d'expansion négatif.
Contrairement au montage képlérien, le faisceau n'est pas inversé ici (les deux rayons marginaux
restent du même côté de l'axe), ce que le tracé doit montrer.

**Q18**

**Rédaction.** L'afocalité impose dans les deux cas que la distance entre lentilles soit la somme
algébrique des distances focales images :

képlérien : $D = f_{1}^{\prime} + f_{2}^{\prime} = f_{1}^{\prime} (1 + \tau);$ galiléen : $D^{\prime} = f_{1}^{\prime} + f_{3}^{\prime} = f_{1}^{\prime}\Bigl(1 - \frac{1}{\tau^{\prime}}\Bigr).$

$D_{kep} = f_{1}^{\prime}(1 + \tau) ; D_{gal} = f_{1}^{\prime} \bigl(1 - \frac{1}{\tau^{\prime}}\bigr)$

À $f_{1}^{\prime}$ et taux d'expansion identiques ( $\tau = \tau^{\prime} > 1$), on a $D_{gal} < f_{1}^{\prime} < D_{kep}$, et plus précisément

$\frac{D_{gal}}{D_{kep}} = \frac{1 - 1/\tau}{1 + \tau} = \frac{\tau - 1}{\tau(1 + \tau)} < 1.$

Pour $\tau = 3$ par exemple, $D_{kep} = 4f_{1}^{\prime}$ contre $D_{gal} = 0,67f_{1}^{\prime}$, soit un facteur $6$.

L'expanseur galiléen est nettement plus compact

Il cumule donc les deux avantages : encombrement réduit et absence de point de focalisation interne.
$\square$

**Commentaire du correcteur.** L'erreur à éviter est d'écrire $D = f_{1}^{\prime} - f_{3}^{\prime}$ pour le galiléen «
parce que la lentille est divergente » : la relation d'afocalité est toujours $D = f_{1}^{\prime} + f_{3}^{\prime}$, c'est le signe
ldaeq $fu_{1}^{\prime}$ esqtuioinfaditemleatnrdaevauinl.e Lcoemrapcacroauisrocni $D$ « à $=ff_{1 \prime}^{\prime}$ et$-$ t $\vert$ a $fu_{3}^{\prime}$ x $\vert$ eds'texcpoarnresciot,nmdoanisniélsf»au:tlla'acvoomirpjaursatiisfioén. dEonitfisne,

$1$
faire à paramètres égaux, pas entre deux systèmes quelconques.

**II — Division du faisceau**

**Q19**

**Stratégie.** Le prisme est un carré vu en coupe, dont une diagonale porte l'axe optique : les deux
faces de gauche font donc $45^{\circ}$ avec le faisceau. On applique la loi de Snell-Descartes à l'entrée, on
suit le rayon dans le verre, et on constate que la face de sortie est parallèle à la face d'entrée — le
prisme se comporte, pour chaque demi-faisceau, comme une lame à faces parallèles.
**Rédaction.** Réfraction à l'entrée. L'angle d'incidence sur une face de gauche vaut $i = 45^{\circ}$. La
loi de Snell-Descartes $nsini = n_{v} sinr$ donne

$sinr = \frac{sin45^{\circ}}{1,5} = 0,471 =\Rightarrow r = 28,1^{\circ},$

soit une déviation $i - r = 16,9^{\circ}$ du rayon vers la normale. Le rayon qui entre par la face supérieure
gauche est dévié vers le bas, celui qui entre par la face inférieure gauche vers le haut.
Traversée et sortie. Dans le carré, la face inférieure droite est parallèle à la face supérieure gauche
(et réciproquement). Le rayon dévié vers le bas atteint donc une face parallèle à sa face d'entrée,
sous l'incidence interne $r = 28,1^{\circ}$, et en ressort sous $45^{\circ}$ : il émerge parallèle à sa direction d'entrée,
simplement translaté. Le décalage latéral vaut, pour une lame d'épaisseur $c$ (le côté du carré),

$\delta_{lat} = c \frac{sin(i - r)}{cosr} = c \frac{sin16,9^{\circ}}{cos28,1^{\circ}} = 0,33c.$

Rayon axial. Le rayon porté par l'axe optique frappe exactement l'arête gauche du prisme : sa
moitié supérieure est réfractée par la face supérieure gauche, sa moitié inférieure par la face inférieure

gauche. C'est ce rayon qui matérialise la division : il est bien « dévié par chacune des deux faces de
gauche ».
Bilan. Les deux demi-faisceaux ressortent parallèles à l'axe, l'un au-dessus, l'autre au-dessous,
séparés d'environ $0,66c$ : le faisceau incident est divisé en deux faisceaux parallèles distincts.

prisme

$i$

$r df$
$\frac{\prime}{0}d$ axe

$d_{f}$

Figure 6: Q19 — figure 11 complétée. Chaque demi-faisceau est réfracté par une face de gauche
(le' $i$ natx $=$ ree $4$ ole $5$ p $s^{\circ}$ tidq $\rightarrow$ euuex $r$ etf $=$ atcr $2$ eas $8$ n$,$ s: $1l^{\circ}$ ac)t',eéstdtrealvu $0$ ei$,$ r $3$ qs $3$ ue $c$ iled( $c$ ivv:eisrcerôelteéetfdauriseccseasoarrruét.)p.LaLerseltraraayfiaotcsnepapoxaiinraatl,illlqlèéluseigforrpaispposposeénelt',alredêsotnnec,oerpmsatarpalealslrètlaaeugxàé

faces d'entrée.

**Remarque.** Le tracé suppose le prisme grand devant le faisceau. Un rayon qui entrerait trop haut
sur la face supérieure gauche atteindrait d'abord la face supérieure droite, qui lui est perpendiculaire,
sous l'incidence $90^{\circ} - r = 61,9^{\circ}$, supérieure à l'angle de réfraction limite $arcsin(1/1,5) = 41,8^{\circ}$ : il
y subirait une réflexion totale et sortirait par le bas, perpendiculairement à l'axe. La condition à
respecter est $d_{0}^{\prime} \lesssim 0,66c$.

$\square$

**Q20**

**Rédaction.** L'arête gauche coupe le faisceau incident en deux moitiés égales, et une lame à faces
parallèles ne modifie ni la direction ni la largeur d'un faisceau : elle le translate seulement. Chaque
faisceau émergent a donc la largeur de la moitié du faisceau incident :

$\prime$
$d_{f} = \frac{d_{0}}{2}$

$\square$

**Commentaire du correcteur.** La tentation est d'appliquer une formule de « rétrécissement
» du faisceau à la traversée d'un dioptre : en incidence oblique, la largeur d'un faisceau change
bien à chaque dioptre (facteur $cosr/cosi$), mais les deux dioptres traversés étant parallèles, les deux
facteurs se compensent exactement et la largeur finale est celle de départ. C'est le seul argument
à donner ; il tient en une phrase, à condition d'avoir vu le parallélisme des faces à la question
précédente.

**Q21**

**Rédaction.** Le montage est symétrique par rapport à l'axe optique : le trajet optique d'un rayon
du faisceau supérieur est l'image, par cette symétrie, du trajet du rayon correspondant du faisceau

inférieur — mêmes longueurs parcourues dans l'air et dans le verre, donc même chemin optique. Par
ailleurs, à l'intérieur d'un même faisceau, l'onde reste plane à la traversée de la lame à faces parallèles
(tous les rayons subissent exactement la même translation), de sorte qu'un plan orthogonal à l'axe
optique en sortie est un plan d'onde commun aux deux faisceaux. Ainsi

$\delta = 0$

Intérêt du dispositif. Les deux faisceaux issus de la division sont donc, en sortie : de même intensité
(l'arête partage le faisceau en deux moitiés égales), plans, et en phase ( $\delta = 0$). Ce sont exactement
les trois conditions énoncées au début de la partie B. Surtout, un écart de marche nul garantit la
cohérence mutuelle quelle que soit la longueur de cohérence de la source : le contraste des franges
sera maximal, et il le restera malgré les fluctuations du laser. $\square$

**Commentaire du correcteur.** Répondre « $\delta = 0$ » sans justification ne vaut rien : c'est
la symétrie du dispositif qui l'impose, et c'est elle qu'il faut nommer. On prendra garde à ne pas
confondre la différence de marche $\delta$ (nulle ici, en sortie du prisme) avec celle qui apparaîtra plus loin
entre les deux ondes au point $M$ du champ d'interférence (non nulle, et à l'origine des franges de
Q22) : le prisme fabrique deux ondes en phase, c'est la géométrie de recroisement qui crée ensuite
le déphasage.

**III — Interférences des deux faisceaux**

**Q22**

**Stratégie.** Deux ondes planes de même amplitude, cohérentes : on somme les amplitudes complexes
det'éocnrirperepnrodplreemmeondtulleesadueucaxrrvée.ctTeouurst dle'ocnadlceuàl spearrtéidrudite àlacfielguuirede12 $(\vec k._{2} -\vec k_{1}) \cdot -O-M\rightarrow$, ce qui demande

**Rédaction.** L'indice de l'eau étant pris égal à $1$, $\Vert\vec k_{1}\Vert = \Vert\vec k_{2}\Vert = k = 2\pi/\lambda_{0}$. D'après la figure
12, les deux faisceaux se propagent vers les $x$ croissants, symétriquement de part et d'autre de l'axe
$(Ox)$, à $\pm\alpha$ :

$\vec k_{1} = k(cos\alpha\vec{u}_{x} - sin\alpha\vec{u}_{y}), \vec k_{2} = k(cos\alpha\vec{u}_{x} + sin\alpha\vec{u}_{y}), \vec k_{2} -\vec k_{1} = 2k sin\alpha \vec{u}_{y}.$

En $M(x,y,z)$, l'amplitude totale vaut $s = s_{1} + s_{2} = s_{0}e^{j\omega t}\bigl(e^{-j\vec k1\cdot-O-M\rightarrow} + e^{-j\vec k2\cdot-O-M\rightarrow}\bigr)$, d'où

$I = \vert s\vert^{2} \propto 2s_{0}^{2}\Bigl[1 + cos\bigl((\vec k_{2} -\vec k_{1}) \cdot -O-M\rightarrow\bigr)\Bigr],$

et comme chaque onde seule produirait l'intensité $I_{0}$ :

$I(x,y,z) = 2I_{0} \bigl[1 + cos\bigl(\frac{4\pi sin\alpha}{\lambda_{0}} y\bigr)\bigr] = 4I_{0} cos^{2} \bigl(\frac{2\pi sin\alpha}{\lambda_{0}} y\bigr)$

Description. $I$ ne dépend ni de $x$ ni de $z$ : les surfaces d'égale intensité sont les plans $y = cte$. Dans
le plan de la figure, on observe donc des franges rectilignes, parallèles à $(Ox)$, également espacées,
de contraste maximal ( $I$ varie de $0$ à $4I_{0}$). Une frange brillante passe par $O$, et les franges brillantes
sont en $y = p\lambda_{0}/(2sin\alpha)$, $p \in \mathbb{Z}$. Ce système de franges n'existe que dans la zone de recouvrement
des deux faisceaux. $\square$

**Commentaire du correcteur.** Trois pièges. (i) Le signe des composantes : les deux vecteurs
d'onde ont la même composante selon $x$ — c'est elle qui disparaît dans la différence, et c'est pour
cela que $I$ ne dépend pas de $x$. Se tromper d'orientation donnerait des franges perpendiculaires, donc
une mesure de vitesse impossible. (ii) Le facteur $2$ dans $2k sin\alpha$ : il se retrouve dans l'interfrange,
puis dans la vitesse ; c'est l'erreur qui se propage le plus loin dans cette partie. (iii) La normalisation
: $I_{0}$ est l'intensité de chaque onde, donc l'intensité maximale vaut $4I_{0}$ et la moyenne $2I_{0}$ ; écrire
$I = I_{0}(1 + cos\varphi)$ est une erreur de facteur $2$.

**Q23**

**Rédaction.** L'interfrange $i$ est la distance, mesurée perpendiculairement aux franges, entre deux
franges brillantes consécutives (ou deux franges sombres consécutives). Ici les franges sont les plans
$y = cte$ et l'intensité est $2\pi$-périodique en $\frac{4\pi sin\alpha}{\lambda_{0}}y$ :

$\frac{4\pi sin\alpha}{\lambda_{0}} i = 2\pi =\Rightarrow i = \frac{\lambda_{0}}{2sin\alpha}$

Numériquement, avec $\lambda_{0} = 514$ nm et $\alpha = 6,00^{\circ}$ ( $sin\alpha = 0,1045$) :

$i = \frac{514 \times 10^{-9}}{2 \times 0,1045} = 2,46 \times 10^{-6} m =\Rightarrow i = 2,46 \mu m$

$\square$

$y$

$d_{f}$
$\vec k_{1}$

$\frac{\alpha}{O} x$
$\frac{\Delta}{\alpha}$

$\vec k_{2}$

écoulement de l'eau, $V\vec = V \vec{u}_{y}$

Figure 7: Q22, Q23 et Q25 — champ d'interférence. Les franges brillantes (traits clairs) sont les
plans $y = cte$, espacés de $i = \lambda_{0}/(2sin\alpha)$ ; la zone de recouvrement est le losange de diagonale
verticale $\Delta = d_{f}/cos\alpha$. L'angle $\alpha$ est ici tracé à $25^{\circ}$ au lieu de $6^{\circ}$ pour la lisibilité : le losange réel
est cinq fois plus allongé selon $x$. Une particule entraînée selon $\vec{u}_{y}$ traverse $\Delta/i$ franges.

**Q24**

**Stratégie.** Une particule qui se déplace selon $(Oy)$ à la vitesse $V$ passe d'une frange sombre à
une frange brillante une fois par interfrange parcouru : la fréquence de clignotement est $f = V/i$.
L'incertitude se compose ensuite avec la formule fournie, appliquée deux fois.
d'où **R** $f$ **éd** $=$ **ac** $V$ **t**$/$ **i** $i$ **on** et**.** La particule parcourt la distance $i$ entre deux passages successifs sombre $\rightarrow$ brillant,

$V = if = \frac{\lambda_{0} f}{2sin\alpha}$

$V = \frac{514 \times 10^{-9} \times 1,200 \times 10^{6}}{2 \times 0,1045} = 2,95 m \cdot s^{-1}.$

Incertitude. $V$ est un produit-quotient de trois facteurs ; la formule fournie, appliquée deux fois de
suite, donne $\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$\frac{u(V )}{V} = \frac{u(\lambda_{0})}{\lambda_{0}} + \frac{u(f)}{f} + \frac{u(sin\alpha)}{sin\alpha} .$

Comme $u(sin\alpha) = cos\alpha u(\alpha)$ avec $u(\alpha) = 0,10^{\circ} = 1,75 \times 10^{-3}$ rad,

$\frac{u(sin\alpha)}{sin\alpha} = \frac{u(\alpha)}{tan\alpha} = \frac{1,75 \times 10^{-3}}{0,1051} = 1,66 \times 10^{-2}.$

Avec $u(\lambda_{0})/\lambda_{0} = 10/514 = 1,95 \times 10^{-2}$ et $u(f)/f = 0,050/1,200 = 4,17 \times 10^{-2}$ :

$\frac{u(V )}{V} = \times 10 = 4,9 \times 10 , u(V ) = 0,049 \times 2,95 = 0,14 m \cdot s .$
$\sqrt{(1,95)^{2} + (4,17)^{2} + (1,66)^{2}} -_{2} -_{2} -_{1}$

$V = (2,95 \pm 0,14) m \cdot s^{-1} ($ soit $5 \%)$

$\square$

**Commentaire du correcteur.** Deux fautes fréquentes. (i) Prendre $u(sin\alpha)/sin\alpha = u(\alpha)/\alpha$ :
c'est numériquement acceptable ici ( $\alpha$ est petit, l'écart est de $0,4\%$) mais il faut le dire ; en toute
rigueur c'est $u(\alpha)/tan\alpha$. (ii) Oublier une des trois sources : la fréquence pèse le plus ( $4,2\%$ sur
$4,9\%$ au total), et c'est elle qu'il faudrait améliorer en premier — remarque que le correcteur attend.
On notera enfin que la mesure ne donne que la **norme** de $V$ : le dispositif à franges fixes ne distingue
pas $+\vec{u}_{y}$ de $-\vec{u}_{y}$. La valeur trouvée, $3$ m $\cdot s^{-1}$, est bien de l'ordre des vitesses d'écoulement autour
d'un nageur.

**Q25**

**Stratégie.** La zone d'interférence est l'intersection des deux faisceaux : un losange. $\Delta$ est sa
diagonale portée par $(Oy)$ : on l'obtient en écrivant qu'un faisceau de largeur $d_{f}$ incliné de $\alpha$
intercepte sur l'axe $(Oy)$ un segment de longueur $d_{f}/cos\alpha$.
**Rédaction.** Le faisceau $1$ occupe la bande de demi-largeur $d_{f}/2$ autour de sa droite moyenne,
cd'eesstp-oài-ndtirsetel'lesnqsueem $\vert$ b $x$ le $si$ d $n$ e $\alpha$ s$-$ po $y$ in $co$ ts $s\alpha$ te $\vert$ l $\leq$ s q $d$ ue$/2\vert x$. $s$ S $in$ ur $\alpha$ l' $+$ ax $y$ e $c(oOsy\alpha)\vert$ ( $\leq xd=_{f}/02$),;leles fdaeiuscxeacuon $2$ d,itsiyomnsétsreiqruéde,uicseelnuti
$f$
à $\vert y\vert cos\alpha \leq d_{f}/2$, soit un segment de longueur

$\Delta = \frac{d_{f}}{cos\alpha}$

Numériquement, pour $d_{f} = 0,65$ mm : $\Delta = 0,654$ mm. $\square$

**Commentaire du correcteur.** La faute naturelle est d'écrire $\Delta = d_{f}/sin\alpha$ (l'autre diagonale
du losange, celle portée par $(Ox)$, qui vaut ici $6,2$ mm, dix fois plus). Le contrôle est immédiat :
lqaualanrdge $\alpha$ ur $\rightarrow d0$ sleeslodneu $y$ x—faics'ceesatubxiesne $\Delta$ sup $\rightarrow$ er $d$ posqeunet,ll'aonzodnoeitdoevbiteenntiri,nefitninmonen $\Delta$ t lo $\rightarrow$ ng $\infty$ ue. selon $x$ mais garde
$f f$

**Q26**

**Stratégie.** Pour qu'une particule « clignote », il faut qu'elle traverse au moins une frange en restant
dans la zone d'interférence : la condition minimale est $\Delta \geq i$. On y injecte les résultats de Q23 et
Q25.
**Rédaction.** La condition $\Delta \geq i$ s'écrit

$\frac{d_{f}}{cos\alpha} \geq \frac{\lambda_{0}}{2sin\alpha} =\Rightarrow d_{f} \geq d_{f,min} = \frac{\lambda_{0}}{2tan\alpha}$

$d_{f,min} = \frac{514 \times 10^{-9}}{2 \times 0,1051} = 2,4 \times 10^{-6} m = 2,4 \mu m.$

Conclusion. Le tableau 1 annonce pour ce laser un diamètre de faisceau de $0,65$ mm ; après expansion
( $\tau > 1$) puis division par deux, le diamètre $d_{f}$ des faisceaux qui interfèrent est au minimum $0,65/2 =$
$0,33$ mm. Dans tous les cas
$\frac{d_{f}}{d_{f,min}} \gtrsim \frac{3,3 \times 10^{-4}}{2,4 \times 10^{-6}} \simeq 1,4 \times 10^{2},$

et le nombre de franges contenues dans la zone vaut $N = \Delta/i = 2d_{f} tan\alpha/\lambda_{0} \simeq 1,3\times10^{2}$ à $2,7\times10^{2}$.

Le laser argon convient très largement : chaque particule traverse $\sim 10^{2}$ franges

Le clignotement comporte donc une centaine de périodes, ce qui permet de mesurer sa fréquence
avec précision — condition nécessaire pour l'incertitude de $5\%$ obtenue en Q24. $\square$

**Commentaire du correcteur.** La question a deux volets et le second (« conclure ») compte
autant que le premier : il faut comparer le $d_{f,min}$ trouvé à la donnée du tableau 1 et dire pourquoi
la marge est confortable. Attention à la notation : le tableau appelle $d_{f}$ le diamètre du faisceau en
sortie du laser, c'est-à-dire $d_{0}$ dans les notations de la partie B.I ; comme l'expansion puis la division
donnent $d_{f} = \tau d_{0}/2 \geq d_{0}/2$, la conclusion est la même dans les deux lectures, et il est prudent de le
signaler plutôt que de trancher.
## Partie C — Le plongeon de haut vol

**Q27**

**Stratégie.** Trois forces seulement : poids, poussée d'Archimède (l'énoncé en donne l'expression),
traînée quadratique. Le mouvement est vertical descendant ; on projette la deuxième loi de Newton
sur un axe orienté vers le bas pour travailler directement sur $v = \Vert\vec{v}\Vert > 0$.

**Rédaction.** Système : le plongeur, de masse $m$ et de masse volumique $\rho_{h}$, donc de volume $V =$
$m/\rho_{h}$, entièrement immergé. Référentiel : celui du bassin, galiléen. Axe $(Oz^{\prime})$ vertical descendant,
$\vec{v} = v \vec{u}_{z}\prime$ avec $v > 0$. Forces :
• le poids $mg \vec{u}_{z}\prime$ ;
• la poussée d'Archimède $-\rho V g \vec{u}_{z}\prime = -\rho\frac{m}{\rho_{h}}g \vec{u}_{z}\prime$ ;

• la traînée $f\vec = -k v\vec{v} = -kv^{2} \vec{u}_{z}\prime$ (opposée au mouvement).

La deuxième loi de Newton projetée sur $\vec{u}_{z}\prime$ donne $m\frac{dv}{dt} = mg - \rho\frac{m}{\rho_{h}}g - kv^{2}$, soit

$\frac{dv}{dt} = g \bigl(1 - \frac{\rho}{\rho_{h}}\bigr) - \frac{k}{m} v^{2}$

$\square$

surface
$P\vec_{A}$
$f\vec$

$\vec{u}_{z}\prime$

$\vec{v}$

eau, $\rho m\vec{g}$

Figure 8: Q27 — bilan des forces sur le plongeur immergé : poids $m\vec{g}$, poussée d'Archimède $P\vec_{A} =$
$-\rho V g \vec{u}_{z}\prime$ avec $V = m/\rho_{h}$, et traînée $f\vec = -kv\vec{v}$. La poussée d'Archimède compense $93\%$ du poids
( $\rho/\rho_{h} = 0,93$) : le poids apparent ne vaut que $mg(1 - \rho/\rho_{h}) = 52$ N, ce qui explique la très faible
vitesse limite trouvée en Q28.

**Commentaire du correcteur.** Deux points de rigueur. (i) Le volume immergé est $V = m/\rho_{h}$
et non $m/\rho$ : c'est la masse volumique du plongeur qui donne son volume. (ii) La force de traînée
est donnée sous la forme vectorielle $-kv\vec{v}$ : sur l'axe descendant, avec $v > 0$, elle vaut $-kv^{2}$ — écrire
$-kv$ (frottement linéaire) change toute la suite, notamment la forme de la solution proposée avant
Q29. On prendra garde aussi à ne pas oublier que $\rho_{h} > \rho$ (l'énoncé le précise) : c'est ce qui rend le
terme constant positif et le mouvement descendant possible.

**Q28** (question à prise d'initiative)

**Stratégie.** La vitesse limite annule l'accélération. Pour l'existence, il suffit d'étudier le signe du
second membre, fonction strictement décroissante de $v$ ; pour l'application numérique, il faut estimer
$k = \frac{1}{2}\rho C_{x}S$, donc choisir un modèle géométrique dans le tableau 2 et estimer la surface frontale sur
la figure 14.
**Rédaction.** Existence. Posons $\varphi(v) = B - Av^{2}$ avec $A = k/m > 0$ et $B = g(1 - \rho/\rho_{h}) > 0$ (car
s $\rho'_{h}$ an $>$ nu $\rho$ l)e. e $\varphi$ neusntecounntiiqnuuee veatlesturric $v$ teme $>$ nt $0$,décroissante sur $\mathbb{R}_{+}$, avec $\varphi(0) = B > 0$ et $\varphi(v) \rightarrow -\infty$ : elle

$lim$

$\sqrt{\bigl( \bigr)}\sqrt{\bigl( \bigr)}$
$\surd$
$v_{lim} = \frac{B}{A} = \frac{mg}{k} 1 - \frac{\rho}{\rho_{h}} = \frac{2mg}{\rho C_{x}S} 1 - \frac{\rho}{\rho_{h}}$

La fonction constante $v \equiv v_{lim}$ est solution de l'équation différentielle ; par unicité de la solution du
problème de Cauchy (le second membre est de classe $\mathcal{C}^{1}$), aucune autre solution ne peut la croiser.
Partant de $v_{0} > v_{lim}$, on a donc $v(t) > v_{lim}$ pour tout $t$, et $dv/dt = \varphi(v) < 0$ : $v$ est décroissante et
mlaincoonrévee,rgdeonncce cdoenv $v$ eqrguee vsier $\varphi$ s $($ u $\ell)$ ne $=$ li $0$ m, idtoen $\ell$ c $\geq\ell =v_{li}v_{m}$. A. lors $dv/dt \rightarrow \varphi(\ell)$, ce qui n'est compatible avec
$lim$
Application numérique. Il faut estimer $C_{x}$ et $S$, que l'énoncé ne donne pas.
• Choix de $C_{x}$. Le plongeur, bras tendus et corps gainé, est bien plus proche d'un cylindre allongé
que d'une sphère ou d'un ellipsoïde parfait : pour une taille $L = 1,75$ m et une « épaisseur »
$D \simeq 0,35$ m, on a $L/D \simeq 5$, et la vitesse d'entrée dépasse $2,5$ m $\cdot s^{-1}$. Le tableau 2 donne alors
$C_{x} = 0,35$.
• Choix de $S$. La figure 14 délimite la section frontale de l'athlète : de l'ordre de $0,5$ m de large sur
$0,6$ m de haut, avec un contour arrondi, soit $S \simeq 0,5 \times 0,6 \times 0,8 \simeq 0,3m^{2}$.
D'où $k = \frac{1}{2} \times 1000 \times 0,35 \times 0,30 = 53$ kg $\cdot m^{-1}$ et

$mg \bigl(1 - \frac{\rho}{\rho_{h}}\bigr) = 75 \times 9,81 \times \bigl(1 - \frac{1000}{1076}\bigr) = 735 \times 0,0706 = 52 N,$

$\sqrt{v \simeq 1,0 m \cdot s^{-1}}$
$v_{lim} = \frac{52}{53} =\Rightarrow l_{im}$

Validation. La figure 15 donne, pour $C_{x} = 0,35$, une asy tote à $1,0$ m $\cdot s^{-1}$ ; et les trois asymptotes
$\surd\frac{mp}{C_{x}}$
lues ( $3,0$ ; $1,0$ ; $0,87$) sont bien dans les rapports $1/$ attendus. L'estimation de $S$ est donc
cohérente avec la modélisation de l'énoncé.
Interprétation. Cette vitesse limite est étonnamment faible parce que la poussée d'Archimède
compense $93\%$ du poids : il ne reste que $52$ N, soit l'équivalent de $5$ kg, pour entraîner le plongeur
vers le fond. $\square$

**Commentaire du correcteur.** Question à initiative : le correcteur attend que les deux
estimations ( $C_{x}$ et $S$) soient annoncées et justifiées, pas devinées. Le piège numérique est le facteur
$(1 - \rho/\rho_{h}) = 0,071$ : l'oublier donne $v_{lim} = 3,7$ m $\cdot s^{-1}$, incompatible avec la figure 15 — et c'est là
qu'on voit l'intérêt de recouper systématiquement l'application numérique avec les courbes fournies.
Pour la démonstration d'existence, une simple étude de signe suffit : invoquer un « régime permanent
» sans montrer que $v$ y converge n'est pas une démonstration.

**Q29**

**Stratégie.** On identifie d'abord $A$ et $B$ par comparaison avec Q27, puis on reporte la solution
proposée dans l'équation. Il est plus rapide de poser $u = exp(-2t/\tau + k_{2})$ et de dériver $v =$
$k_{1}(1 + u)/(1 - u)$ que de dériver l'expression brute.
**Rédaction.** La comparaison de $dv/dt = -Av^{2} + B$ avec Q27 donne immédiatement

$A = \frac{k}{m}$ et $B = g \bigl(1 - \frac{\rho}{\rho_{h}}\bigr)$

Posons $u(t) = exp(-2t/\tau + k_{2})$, de sorte que $u\dot = -\frac{2}{\tau}u$ et $v = k_{1}\frac{1 + u}{1 - u}$ (l'expression a bien un sens

tant que $u /= 1$). Alors

$\frac{dv}{dt} = k_{1} \frac{(1 - u) + (1 + u)}{(1 - u)^{2}} u\dot = \frac{2k_{1}}{(1 - u)^{2}} \times \bigl(-\frac{2u}{\tau}\bigr) = -\frac{4k_{1} u}{\tau (1 - u)^{2}},$

tandis que
$-Av^{2} + B = -Ak_{1}^{2}\frac{(1 + u)^{2}}{(1 - u)^{2}} + B.$

L'identification est possible pour tout $t$ si et seulement si $Ak_{1}^{2} = B$, auquel cas

$-Av^{2} + B = B \frac{(1 - u)^{2} - (1 + u)^{2}}{(1 - u)^{2}} = -\frac{4B u}{(1 - u)^{2}}.$

La comparaison des deux expressions donne $k_{1}/\tau = B$. Ainsi

$\surd$
$k_{1} = \frac{B}{A} (= v_{lim})$ et $\tau = \frac{k_{1}}{B} = \surd_{\frac{1}{AB}}$

Enfin, la condition initiale $v(0) = v_{0}$ avec $u(0) = e^{k2}$ donne $v_{0}(1 - e^{k2}) = k_{1}(1 + e^{k2})$, soit

$k_{2} = ln\bigl(\frac{v_{0} - k_{1}}{v_{0} + k_{1}}\bigr) = ln\Bigl(\frac{v_{0} -}{v_{0} +}\sqrt{B/A}\sqrt{B/A}\Bigr)$

qui est bien défini puisque $v_{0} > v_{lim} = k_{1}$ (le plongeur entre dans l'eau bien plus vite que sa vitesse
limite), et négatif, donc $u(0) < 1$ : le dénominateur $1 - u$ ne s'annule jamais pour $t \geq 0$.

Valeurs numériques (avec $k = 53$ kg $\cdot m^{-1}$, $m = 75$ kg, $v_{0} = 13,9$ m $\cdot s^{-1}$ soit $50$ km $\cdot h^{-1}$) : $A =$
$0,70m^{-1}$, $B = 0,69$ m $\cdot s^{-2}$, $k_{1} = 1,0$ m $\cdot s^{-1}$, $\tau = 1,4$ s, $k_{2} = -0,14$. $\square$

**Commentaire du correcteur.** L'identification $k_{1} = v_{lim}$ peut aussi s'obtenir en une ligne, par
lvpaiagsvisélaargnifiecceàastl:iaolnleimqsuiigtenelea $t$ d $\rightarrow$ foen $k+$ ct $\infty$ i(oinl( $u$ epsr $\rightarrow$ topn $0$ oégsdaéoetinfe,csts $v$ abn $\rightarrow$ isenq $k$ u $s^{1}$ o)oliu:ltcei'oednsét,npuounmisbiqnouanetecluaornqtsur'aôensletn,ioumnleardiaesimtilaennnedudeniastpuesemsnisp $\tau$ es.pfiDanseiudexet

$2$
la v $\surd$ itesse divergerait) et l'homogénéité, à contrôler systématiquement : $[A] = m^{-1}$, $[B] = m \cdot s^{-2}$,
$[1/ AB] = s$.

**Q30**

**Stratégie.** La méthode d'Euler explicite consiste à remplacer la dérivée par un taux d'accroissement
sur un pas $h$ : c'est le développement de Taylor à l'ordre 1. Les deux lignes à compléter sont donc,
l'une, le second membre de l'équation, l'autre, le schéma d'itération.
**Rédaction.** Principe. On discrétise l'intervalle $[t_{0},t_{f}]$ en $N$ instants $t_{i} = t_{0} + ih$ régulièrement
espacés de $h = (t_{f} - t_{0})/(N - 1)$. Le développement de Taylor à l'ordre 1 donne

$v(t_{i+1}) = v(t_{i} + h) = v(t_{i}) + h \frac{dv}{dt}(t_{i}) + O(h^{2}) \simeq v(t_{i}) + hF\bigl(v(t_{i})\bigr),$

où $F$ est le second membre de l'équation différentielle, connu explicitement. On construit ainsi de
proche en proche, à partir de $v(t_{0}) = v_{0}$, une approximation de la solution : l'erreur commise à
chaque pas est en $O(h^{2})$ et l'erreur globale en $O(h)$ — d'où la nécessité d'un pas petit devant le
temps caractéristique $\tau$ (ici $h = 10/999 = 10^{-2}$ s pour $\tau = 1,4$ s : le rapport $10^{-2}$ est confortable).

Les deux lignes à compléter.

`6 return -A*v**2 + B # ligne 6`
```
14 valeurs_v.append(valeurs_v[i] + h*F(valeurs_v[i])) # ligne 14
```
$\frac{return -A*v**2 + B ; valeurs_v.append(valeurs_v[i] + h*F(valeurs_v[i]))}{fication. Exécuté avec A = 0,70, B = 0,69 et v_{0} = 13,9, ce programme rend v(10}$

Véri $s) =$
$0,995$ m $\cdot s^{-1}$, en accord avec la vitesse limite de Q28 et avec la courbe $C_{x} = 0,35$ de la figure 15. $\square$

**Commentaire du correcteur.** Trois détails qui coûtent des points. (i) À la ligne 14, c'est
`F` (le paramètre de la fonction `Euler`) qu'il faut appeler, pas `F1` : la fonction doit rester utilisable
pour une autre équation. (ii) Il faut utiliser `valeurs_v[i]` et non `valeurs_v[-1]` ou une variable
non définie : l'indice de boucle est disponible et l'énoncé l'utilise déjà à la ligne 13. (iii) L'ordre des
termes à la ligne 6 doit reproduire l'équation de Q27 : un signe $+Av^{2}$ ferait diverger la solution en
quelques pas, ce que le tracé révélerait aussitôt.

**Q31**

**Stratégie.** La profondeur doit garantir que le plongeur ne touche pas le fond avant d'avoir pu
réagir. On chiffre donc la descente pendant le temps de réaction ( $1$ s), on ajoute la longueur bras
tendus ( $1$ m), et l'on compare à $5$ m. Le modèle pertinent est celui du corps profilé, $C_{x} = 0,35$.
**Rédaction.** Le plongeur entre dans l'eau à $v_{0} = 13,9$ m $\cdot s^{-1}$ ( $50$ km $\cdot h^{-1}$), en position gainée :
parmi les trois courbes, celle de $C_{x} = 0,35$ (cylindre $L/D \simeq 5$ à $v > 2,5$ m $\cdot s^{-1}$) est la seule qui
corresponde à un corps humain — $C_{x} = 0,04$ décrit un ellipsoïde parfaitement profilé et $C_{x} = 0,47$
une sphère.
Sur le graphe d'altitude de la figure 15, la courbe $C_{x} = 0,35$ donne, au bout du temps de réaction
$t_{r} = 1,0$ s :
$z(t_{r}) \simeq -3,5 m$ et $v(t_{r}) \simeq 1,5 m \cdot s^{-1}.$

Le centre de masse est alors à $3,5$ m sous la surface ; les mains, tendues $1$ m devant, à $4,5$ m.

profondeur atteinte par les mains à la fin du temps de réaction : $\simeq 4,5 m$

Une profondeur de $5$ m laisse donc $0,5$ m de marge à l'instant précis où le plongeur peut commencer
à agir ; et il ne descend plus alors qu'à $1,5$ m $\cdot s^{-1}$, vitesse à laquelle il peut ouvrir les bras, freiner et
se retourner sans danger.
Contre-épreuve. Dans le bassin de nage de $3$ m de profondeur (partie A.III), les mains
atteindraient le fond ( $z = -2$ m pour le centre de masse) au bout de $0,3$ s seulement, à $3,6$ m $\cdot s^{-1}$ :
bien avant toute réaction possible. La profondeur de $5$ m n'est donc pas un luxe, c'est le minimum
compatible avec le temps de réaction humain. $\square$

$0$
$v(t)$**,** $C_{x} = 0,35$ **centre de masse à** $t_{r}$ **:** $-3,5$ **m**
$v_{lim} = 1,0$ **mains à** $t_{r}$ **:** $-4,5$ **m**
$1$**)** $10$
$-$ **)** $-5$
$\cdot$ **s m(**
**m(** $z$
$v 5$
$-10$
$v(1s) = 1,5 z(t)$**,** $C_{x} = 0,35$
**fond du bassin**
$0$
$0 2 4 6 8 10 0 2 4 6 8 10$
$t$ **(s)** $t$ **(s)**

Figure 9: Q30 et Q31 — solution de l'équation de Q27 pour $C_{x} = 0,35$ (courbes conformes à la
figure 15). À gauche, la vitesse chute de $13,9$ à $1,5$ m $\cdot s^{-1}$ en une seconde ; à droite, l'altitude du
centre de masse, et la position des mains à la fin du temps de réaction. Le fond à $-5$ m n'est pas
atteint.

**Commentaire du correcteur.** L'erreur de cadrage serait de raisonner sur la courbe $C_{x} = 0,04$,
qui donne $-8$ m au bout d'une seconde et conduirait à condamner la profondeur de $5$ m : il faut
justifier le choix du coefficient de traînée par la géométrie du corps, en s'appuyant sur le tableau 2.
L'autre oubli fréquent est celui du mètre qui sépare les mains du centre de masse : l'énoncé le donne
explicitement, ce n'est pas une décoration. Enfin, la lecture graphique doit être annoncée avec sa
précision : $z$ se lit à $\pm0,3$ m sur la figure, ce qui laisse la conclusion intacte.
## Partie D — Comment éviter l'hypothermie en natation marathon ou
## triathlon ?

**Q32**

**Stratégie.** Résistance thermique d'une couche plane, par analogie avec l'électrocinétique : on écrit
la loi de Fourier en régime stationnaire sans terme source, on montre que le flux est uniforme, puis
on intègre. Les trois couches sont traversées par le même flux : elles sont en série.
**Rédaction.** Modèle. Couche plane d'épaisseur $e_{e}$, de conductivité $\lambda_{e}$, de section $S$, entre les
abscisses $x = 0$ (température $T_{1}$) et $x = e_{e}$ (température $T_{2}$), en régime stationnaire et sans source.
Le bilan d'énergie sur une tranche $[x,x + dx]$ donne $\frac{\partial}{\partial x}\bigl(j_{th}S\bigr) = 0$ : le flux $\Phi = j_{th}S$ est uniforme.

La loi de Fourier $j_{th} = -\lambda_{e}\frac{dT}{dx}$ s'intègre alors en

$T_{1} - T_{2} = \int_{0}^{ee} \frac{\Phi}{\lambda_{e}S} dx = \frac{e_{e}}{\lambda_{e}S} \Phi =\Rightarrow R_{épiderme} = \frac{e_{e}}{\lambda_{e}S}$

Association. Les trois couches sont traversées par le même flux $\Phi$ et leurs écarts de température
s'ajoutent : elles sont en série, donc

$R_{peau} = \frac{1}{S} \bigl(\frac{e_{e}}{\lambda_{e}} + \frac{e_{d}}{\lambda_{d}} + \frac{e_{g}}{\lambda_{g}}\bigr)$

Application numérique. La surface vaut $S = 0,007184 \times 75^{0,425} \times 175^{0,725} = 1,90m^{2}$, et

$\frac{e_{e}}{\lambda_{e}} = \frac{0,08 \times 10^{-3}}{0,24} = 3,3 \times 10^{-4} m^{2} \cdot K \cdot W^{-1}, \frac{e_{d}}{\lambda_{d}} = \frac{2,0 \times 10^{-3}}{0,45} = 4,4 \times 10^{-3} m^{2} \cdot K \cdot W^{-1},$

$\frac{e_{g}}{\lambda_{g}} = \frac{10,0 \times 10^{-3}}{0,19} = 5,3 \times 10^{-2} m^{2} \cdot K \cdot W^{-1},$

soit une somme de $5,74 \times 10^{-2} m^{2}\cdot$ K $\cdot W^{-1}$ et

$R_{peau} = \frac{5,74 \times 10^{-2}}{1,90} = 3,0 \times 10^{-2} K \cdot W^{-1}$

La graisse sous-cutanée fournit à elle seule $92\%$ de cette résistance : c'est l'isolant naturel du nageur.
$\square$

**Commentaire du correcteur.** Il faut vraiment établir la résistance, comme l'énoncé le
demande : partir de la loi de Fourier, dire pourquoi le flux est uniforme (régime stationnaire, pas
de source, section constante), puis intégrer. Réciter $R = e/(\lambda S)$ ne répond pas à la question. Deux
vigilances numériques : les épaisseurs du tableau 3 sont en millimètres, et la formule de la surface
corporelle exige $m$ en kg et $H$ en cm — un $H$ en mètres donnerait $S = 0,07m^{2}$, soit une résistance
$27$ fois trop grande, absurde pour un corps humain.

**Q33**

**Rédaction.** Le flux conducto-convectif à travers la surface externe vaut $\Phi_{cc} = j_{cc}S = hS (T_{paroi} -$
$T_{0})$, d'où par définition de la résistance thermique

$R_{cc} = \frac{T_{paroi} - T_{0}}{\Phi_{cc}} = \frac{1}{hS}$

$R_{cc} = \frac{1}{455,0 \times 1,90} =\Rightarrow R_{cc} = 1,2 \times 10^{-3} K \cdot W^{-1}$

$\square$

**Commentaire du correcteur.** Cette résistance est trente fois plus faible que celle de la peau
: l'eau en écoulement évacue la chaleur presque sans opposer de résistance, ce qui est la raison
physique pour laquelle on se refroidit si vite dans l'eau (dans l'air, $h \sim 10$ W $\cdot m^{-2}\cdot K^{-1}$ donnerait
$R_{cc} \simeq 5 \times 10^{-2}$, comparable à la peau). Le signaler dès maintenant prépare la discussion de Q36.

**Q34**

**Stratégie.** Factoriser $T_{paroi}^{4} - T_{0}^{4}$ pour faire apparaître $\Delta T$, puis linéariser. Le point délicat est de
dire à quelle température on évalue le facteur restant.
**Rédaction.** On factorise :

$T_{paroi}^{4} - T_{0}^{4} = \bigl(T_{paroi}^{2} + T_{0}^{2}\bigr)\bigl(T_{paroi} + T_{0}\bigr)\bigl(T_{paroi} - T_{0}\bigr).$

Si $\Delta T = T_{paroi}-T_{0} \ll T_{0}$, alors $T_{paroi} \simeq T_{0}$ dans les deux premiers facteurs, qui valent respectivement
$2T_{0}^{2}$ et $2T_{0}$ au premier ordre. Donc

$\Phi_{rad} = \epsilon\sigma S\bigl(T_{paroi}^{4} - T_{0}^{4}\bigr) \simeq 4\epsilon\sigma S T_{0}^{3} \Delta T,$

qui est bien proportionnel à $\Delta T$. Le rayonnement se modélise donc par une résistance thermique

$R_{rad} = \frac{\Delta T}{\Phi_{rad}} = \frac{1}{4\epsilon\sigma S T^{3}}$

$0$

Avec $T_{0} = 16^{\circ}C = 289$ K : $4 \times 0,9 \times 5,7 \times 10^{-8} \times 1,90 \times (289)^{3} = 9,4$ W $\cdot K^{-1}$, d'où

$R_{rad} = 1,1 \times 10^{-1} K \cdot W^{-1}$

$\square$

**Commentaire du correcteur.** Deux fautes classiques. (i) Les températures de la loi de Stefan
sont absolues : oublier la conversion en kelvins fait perdre plusieurs ordres de grandeur ( $16^{3}$ au lieu
de $289^{3}$, soit un facteur $6\times10^{3}$). (ii) La linéarisation doit être justifiée par la comparaison $\Delta T \ll T_{0}$
— ici $\Delta T$ est de l'ordre de quelques kelvins pour $T_{0} = 289$ K, l'approximation est excellente (l'erreur
relative est de l'ordre de $2\Delta T/T_{0} \simeq 2\%$ pour $\Delta T = 3$ K).

**Q35**

**Stratégie.** On suit le trajet de la chaleur : elle traverse d'abord la peau, puis la combinaison
(mêmes flux : en série) ; arrivée à la paroi externe, elle repart vers l'eau par deux chemins parallèles,
convection et rayonnement, soumis au même écart $T_{paroi} - T_{0}$.

**Rédaction.**

$\Phi_{cc}$

$R_{cc}$
$\Phi$ **tot** $T_{paroi}$
$T$ (corps) $R$ **peau** $R_{combi} T_{0}$ (eau)

$R_{rad}$

$\Phi_{rad}$

rpFéaisgriuastlrlaeènl1ec0e(:.mQêPm3e5aeu—éceatsrctchodémmebtaienméalepiscéotrrnaiqtsuuorenetéaqeuunxivsbaéolrerinnete.(sm)A.ênmaleogfliuex:) $\Delta$; $T$ co $\leftrightarrow$ nvetcetniosinone,t $\Phi$ ra $\leftrightarrow$ yoninnteemnesnitté,so $Rn^{t}t^{h}$ e $\leftrightarrow$ n

$R_{tot} = R_{peau} + R_{combi} + \frac{R_{cc} R_{rad}}{R_{cc} + R_{rad}}$ et $\Phi_{tot} = \frac{T - T_{0}}{R_{tot}}$

$\square$

**Commentaire du correcteur.** L'erreur structurante serait de mettre $R_{rad}$ en série : le
rayonnement ne traverse pas la couche d'eau après la convection, c'est un second chemin pour
évacuer la même chaleur depuis la même paroi vers le même milieu — donc un parallèle. On vérifie
la cohérence du schéma en constatant que les deux branches partagent leurs deux nœuds ( $T_{paroi}$ et
$T_{0}$).

**Q36**

**Rédaction.** Comparons les deux branches parallèles :
$\frac{R_{rad}}{R_{cc}} = \frac{1,06 \times 10^{-1}}{1,15 \times 10^{-3}} \simeq 92.$

La résistance radiative est presque cent fois plus grande : dans une association parallèle, c'est la plus
petite qui impose sa loi,
$\frac{R_{cc}R_{rad}}{R_{cc} + R_{rad}} = R_{cc} \frac{1}{1 + R_{cc}/R_{rad}} = R_{cc} \times 0,989 \simeq R_{cc} ($ à $1\%$ près$).$

Le rayonnement est négligeable : $R_{tot} \simeq R_{peau} + R_{combi} + R_{cc}$

Avec $R_{combi} = \frac{e}{\lambda_{Ar}S} = \frac{4,0 \times 10^{-3}}{0,04887 \times 1,90} = 4,3 \times 10^{-2}$ K $\cdot W^{-1}$ (tableaux 4) :

$R_{tot} = 3,0 \times 10^{-2} + 4,3 \times 10^{-2} + 1,2 \times 10^{-3} =\Rightarrow R_{tot} = 7,4 \times 10^{-2} K \cdot W^{-1}$

Commentaire physique. Dans l'eau, l'échange conducto-convectif court-circuite littéralement le
rayonnement : $h = 455$ W $\cdot m^{-2}\cdot K^{-1}$ est deux ordres de grandeur au-dessus de la valeur en air
calme, et l'eau est de surcroît opaque à l'infrarouge. Les deux résistances qui comptent sont celles
de la combinaison ( $58\%$ du total) et de la peau ( $41\%$) : la combinaison, à elle seule, multiplie par
$2,4$ la résistance thermique entre le nageur et l'eau. $\square$

**Commentaire du correcteur.** La question demande de « montrer » la simplification : le
rapport $R_{rad}/R_{cc} \simeq 10^{2}$ doit être calculé, pas affirmé, et la conclusion doit être chiffrée ( $1\%$ d'erreur).
Le commentaire attendu porte sur le milieu : ce résultat n'est pas général, dans l'air le rayonnement
redevient du même ordre que la convection. Ne pas oublier non plus de calculer $R_{combi}$, qui n'a
été demandé nulle part explicitement mais sans lequel $R_{tot}$ n'est pas calculable — et de prendre la
conductivité de l'argon, l'énoncé précisant que la combinaison est soufflée à l'argon.

**Q37**

**Stratégie.** Bilan d'énergie sur le nageur considéré comme un système fermé de capacité thermique
$mc$, de température uniforme : la variation d'énergie interne est la somme de la puissance produite
par l'effort et du flux perdu vers l'eau.
**Rédaction.** Entre $t$ et $t + dt$, le premier principe appliqué au nageur (de température uniforme
$T(t)$, hypothèse de l'énoncé, et de capacité thermique $mc$) s'écrit
$mc \frac{dT}{dt} = \mathcal{P}_{h} - \Phi_{tot} = \mathcal{P}_{h} - \frac{T - T_{0}}{R_{tot}},$

soit, en réorganisant,
$\frac{dT}{dt} + \frac{T}{mcR_{tot}} = \frac{\mathcal{P}_{h}}{mc} + \frac{T_{0}}{mcR_{tot}}.$

C'est bien la forme demandée, avec

$\tau = mcR_{tot}$ et $\xi = \frac{\mathcal{P}_{h}}{mc} + \frac{T_{0}}{mcR_{tot}} = \frac{1}{mc} \bigl(\mathcal{P}_{h} + \frac{T_{0}}{R_{tot}}\bigr)$

Numériquement $\tau = 75 \times 3,5 \times 10^{3} \times 7,4 \times 10^{-2} = 1,95 \times 10^{4}$ s, soit $5,4$ h. $\square$

**Commentaire du correcteur.** Contrôle d'homogénéité obligatoire : $[\tau] = kg\times J \cdot K^{-1} \cdot kg^{-1}\times$
$K \cdot W^{-1} = s$, et $[\xi] = K \cdot s^{-1}$. Le signe du flux est le piège : $\Phi_{tot}$ est sortant (le nageur se refroidit),
il apparaît donc avec un signe $-$ dans le bilan. L'hypothèse de température uniforme est donnée par
l'énoncé ; celle de « régime lentement variable » qui permet de réutiliser $\Phi_{tot}$ du régime stationnaire
est également donnée — mais il faut la citer, car c'est elle qui autorise à écrire une équation d'ordre
1 plutôt qu'une équation de diffusion.

**Q38**

**Rédaction.** L'équation est linéaire du premier ordre à coefficients constants. La solution générale
est la somme de la solution de l'équation homogène, $T_{h}(t) = Ke^{-t/\tau}$, et d'une solution particulière
constante $T_{p} = \xi\tau$ :
$T(t) = \xi\tau + K e^{-t/\tau}.$

À $t = 0$, le nageur entre dans l'eau à la température de son corps hors de l'eau, $T(0) = T_{c}$, d'où
$K = T_{c} - \xi\tau$ et

$T(t) = \xi\tau + (T_{c} - \xi\tau)e^{-t/\tau} = T_{\infty} + (T_{c} - T_{\infty})e^{-t/\tau}$ avec $T_{\infty} = \xi\tau.$

$\square$

**Commentaire du correcteur.** La condition initiale est le seul enjeu : l'énoncé demande
explicitement d'introduire $T_{c}$, c'est-à-dire de reconnaître que le nageur entre dans l'eau à $37,0^{\circ}$ C.
Écrire la solution avec une constante d'intégration anonyme, sans l'expliciter, ne répond pas à la
question.

**Q39**

**Rédaction.** En régime permanent, $dT/dt = 0$, donc $T_{\infty} = \xi\tau$ :

$T_{\infty} = T_{0} + R_{tot} \mathcal{P}_{h}$

(l'écart au bain est le produit de la résistance par la puissance dissipée : c'est exactement une loi
d'Ohm thermique). Numériquement :

$T_{\infty} = 16,0 + 7,4 \times 10^{-2} \times 2,5 \times 10^{2} = 16,0 + 18,6 =\Rightarrow T_{\infty} = 34,6 \circ C$

Le régime permanent est atteint, à quelques pour cent près, au bout de $5\tau$ :

$t \simeq 5\tau = 5 \times 1,95 \times 10^{4} s \simeq 10^{5} s \simeq 27 h$

Autrement dit, plus d'une journée de nage continue — d'où le « malgré tout » ironique de l'énoncé.
Sur les deux heures d'une épreuve, le nageur équipé reste très loin de cet équilibre. $\square$

**Commentaire du correcteur.** Le résultat mérite d'être commenté et non simplement encadré
: $T_{\infty} = 34,6^{\circ}$ C est inférieur au seuil d'hypothermie de $35^{\circ}$ C. La combinaison ne supprime donc
pas le risque, elle le repousse très loin dans le temps (cf. Q40). Le critère « $5\tau$ » doit être annoncé
comme une convention (à $5\tau$, l'écart résiduel vaut $e^{-5} = 0,7\%$) : dire « le régime permanent est
atteint » sans préciser à quelle tolérance n'a pas de sens pour une exponentielle.

**Q40**

**Stratégie.** Même modèle, deux jeux de résistances : avec combinaison ( $R_{peau} + R_{combi} + R_{cc}$) et
sans ( $R_{peau}+R_{cc}$), le rayonnement étant négligé et $h$ inchangé comme l'indique l'énoncé. On inverse
ensuite la loi de refroidissement pour trouver l'instant où $T = 35^{\circ}$ C.
**Rédaction.** De $T(t) = T_{\infty} + (T_{c} - T_{\infty})e^{-t/\tau}$ on tire

$t_{hypo} = \tau ln\bigl(\frac{T_{c} - T_{\infty}}{T_{hypo} - T_{\infty}}\bigr) , T_{hypo} = 35,0 \circ C.$

Avec combinaison. $R_{tot} = 7,43 \times 10^{-2}$ K $\cdot W^{-1}$, $\tau = 1,95 \times 10^{4}$ s, $T_{\infty} = 34,6^{\circ}$ C :

$t_{hypo} = 1,95 \times 10^{4} \times ln\bigl(\frac{37,0 - 34,6}{35,0 - 34,6}\bigr) = 1,95 \times 10^{4} \times ln(6,0) = 3,4 \times 10^{4} s =\Rightarrow t_{hypo} \simeq 9,5 h$

Sans combinaison. $R_{tot}^{\prime} = R_{peau} + R_{cc} = 3,0 \times 10^{-2} + 1,2 \times 10^{-3} = 3,13 \times 10^{-2}$ K $\cdot W^{-1}$, d'où
$\tau^{\prime} = mcR_{tot}^{\prime} = 8,2 \times 10^{3}$ s $= 2,3$ h et $T_{\infty}^{\prime} = 16,0 + 3,13 \times 10^{-2} \times 250 = 23,8^{\circ}$ C :

$t_{hypo}^{\prime} = 8,2 \times 10^{3} \times ln\bigl(\frac{37,0 - 23,8}{35,0 - 23,8}\bigr) = 8,2 \times 10^{3} \times ln(1,18) = 1,4 \times 10^{3} s =\Rightarrow t_{hypo}^{\prime} \simeq 23 min$

Conclusion. Le champion nage le marathon en « un peu plus de deux heures » :
• avec combinaison, l'hypothermie surviendrait au bout de $9,5$ h, soit plus de quatre fois la durée
de l'épreuve : le nageur termine à environ $36^{\circ}$ C, en sécurité ;
• sans combinaison, elle survient au bout de $23$ minutes, soit avant le sixième de la course, et la
température d'équilibre ( $23,8^{\circ}$ C) est incompatible avec la survie.

À $16^{\circ}C,$ la combinaison est indispensable : elle fait passer le délai de $23 min$ à $9,5 h$

Le caractère obligatoire de la combinaison en dessous de $16^{\circ}$ C est donc pleinement justifié. $\square$

$35$
$9,5$ **h**
$23$ **min**
**) avec combinaison**
$\circ$ **C**
**(** $30$ **sans combinaison**
$T$ **seuil d'hypothermie** $35^{\circ}$ **C**
**fin de l'épreuve (** $\simeq 2$ **h)**
$25$

$0 2 4 6 8 10 12$
$t$ **(h)**

Figure 11: Q40 — refroidissement du nageur dans une eau à $16^{\circ}$ C, rayonnement négligé. Sans
combinaison ( $\tau^{\prime} = 2,3$ h, $T_{\infty}^{\prime} = 23,8^{\circ}$ C) le seuil de $35^{\circ}$ C est franchi après $23$ minutes ; avec
combinaison ( $\tau = 5,4$ h, $T_{\infty} = 34,6^{\circ}$ C) il ne l'est qu'après $9,5$ heures, bien au-delà des deux heures
de l'épreuve.

**Commentaire du correcteur.** Le calcul « avec combinaison » est numériquement délicat :
$T_{\infty} = 34,6^{\circ}$ C est très proche du seuil $35^{\circ}$ C, et le logarithme amplifie la moindre erreur sur $R_{tot}$ —
d'où l'intérêt de conserver trois chiffres dans les résistances intermédiaires et de n'arrondir qu'à la
fin. Deux pièges de lecture : l'énoncé impose de négliger le rayonnement et de garder $h = 455,0$
sans combinaison (l'eau lèche alors directement la peau) — modifier $h$ « parce qu'il n'y a plus de
combinaison » serait hors énoncé. Enfin la conclusion doit comparer les deux durées à la durée réelle
de l'épreuve, seule façon de « justifier le caractère obligatoire » demandé.

Fin de la copie — 40 questions traitées.
