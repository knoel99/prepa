# Copie — Épreuve spécifique de Physique

CCINP, session 2026 — filière MP (sujet MP5P), durée 4 heures
Cahier de bord d'une expédition sur la planète X

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
MPSI et de MP : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question, identifiés par le rédacteur; ils n'attribuent
aucune statistique ni aucune remarque à un jury.

**Convention de notation.** L'énoncé note $\iota$ l'imaginaire pur. Pour la lisibilité, cette copie écrit $i$, avec
$i^{2} = -1$; toutes les grandeurs complexes sont soulignées comme dans l'énoncé lorsque la confusion
est possible, sinon notées par leur seul symbole.

**Thème et fil directeur.** Le sujet suit le carnet d'un explorateur qui doit mesurer un environnement
inconnu avec presque rien. Le fil directeur est un objet unique — un ressort — décliné en trois
instruments : gravimètre (partie I.1), sismomètre (partie I.2) et thermomètre (partie I.3). La partie
II change d'échelle et transporte le même ressort à l'intérieur de l'atome : l'électron élastiquement lié
donne la constante diélectrique du milieu, donc l'absorption d'un rayonnement. La partie III mesure
enfin par la lumière : puits quantique infini pour étalonner un spectrophotomètre, interféromètre
d'Young pour peser l'indice de l'atmosphère. Le sujet est explicitement constitué de trois parties
totalement indépendantes.

**Carte stratégique (structure du sujet, pas barème).** 51 questions numérotées Q1 à Q51, sur
14 pages, en 4 heures : environ 4 minutes par question en moyenne. Les calculatrices sont interdites
et l'énoncé fournit les seules aides numériques $\pi^{2} \simeq 10$ et $2,5^{2} \simeq 1,6$ — toute application numérique
doit donc tomber sur un calcul mental.
— **Ce qui est indépendant** : les trois parties le sont; à l'intérieur de la partie I, les sections I.1,
I.2 et I.3 le sont également (seule la valeur $k = 50,0$ N $\cdot m^{-1}$ circule de I.1 vers I.2, en Q21.f). En
partie II, la section II.2 (Q34 à Q42) se traite sans avoir établi la partie II.1, l'expression de $\epsilon_{r}$
étant donnée.
— d **L** Qe **e** 1s **s** 6fi. **b** ag $\rightarrow$ **l** u **o** r **c** Qe **s** s1 **e** 66 **n**.de **c** t **h** (r7 **a** e) **î** l, **n** aQt **é** i **s** o3,n4o $\rightarrow$ dùeQudn4ie1spe(erdrrisesiupornerscseoiopmnropcploeaxmgeep),l:eQQx1e170p $\rightarrow\rightarrow$ uiQQs 21a13bs((oéérqnbuearangticieoen)c,idnQuét4si5qis $\rightarrow$ umeQodm4u7èrt(erpsesuopirtutsispinleefiscantniu)tr.)e,

— **Les questions de cours pur**, à expédier sans faute et sans bavardage : Q14.a, Q15, Q22, Q26
à Q29, Q43, Q44, Q48.
— **Les questions les plus techniques**, à ne pas aborder en premier : Q10 et Q11 (intégration
sur le ressort et bilan énergétique), Q16.b (développement limité d'une racine complexe), Q21.e
(calcul de la pulsation de résonance), Q40 (moyenne temporelle d'un vecteur de Poynting en
milieu absorbant), Q51.b (comptage de franges).
— **Deux lectures de figures** sont indispensables et rapportent seules la Q21.f : la figure 6 donne
$g_{max} = 100$ atteint en $x = 1$, la figure 7 donne $f_{0} = 10$ Hz et un maximum à $40$ dB. Les deux
disent la même chose : $Q = 100$.

**Deux imprécisions de l'énoncé, signalées ici une fois pour toutes** (l'énoncé invite explicitement à le faire) :

1. Les données annoncent « charge de l'électron : $e = -1,6 \cdot 10^{-19}$ C » alors que le texte de la
partie II écrit « les électrons (de charge $-e$) » et que la Q33 impose un numérateur $-e/m$. Ces
deux lectures sont incompatibles; la copie prend la convention usuelle et cohérente avec la Q33 :
$e = +1,6 \cdot 10^{-19}$ C et charge de l'électron $q_{e} = -e < 0$. Aucune application numérique du sujet
n'utilise $e$, la question est donc sans conséquence sur les résultats.
2. En Q23.b, l'énoncé demande $T_{f}$ « en fonction de $T_{i}$, $\ell_{i}$, $\ell_{f}$, $C_{\ell}$ et de $D$ » : la longueur à vide $\ell_{o}$
apparaît nécessairement dans le résultat, puisqu'elle figure dans l'expression donnée de $dS$. Elle
est traitée comme la constante du ressort qu'elle est.
## Partie I — Le ressort, couteau-suisse de la physique

**I.1 — Mesures du champ de pesanteur de la planète**

**Q1.a**

**Stratégie.** La masse est à l'altitude $z$ au-dessus du sol, donc à la distance $R_{p}+z$ du centre de la
planète assimilée à une sphère homogène. Le théorème de Gauss gravitationnel — ou, ce qui suffit
ici, le résultat de cours sur une distribution à symétrie sphérique — permet de traiter la planète
comme un point matériel de masse $M_{p}$ placé en son centre. Il ne reste qu'un développement limité
en $z/R_{p} \ll 1$.

**Rédaction.** La planète est une sphère de masse homogène : à l'extérieur, son champ gravitationnel est celui d'un point matériel de masse $M_{p}$ situé au centre. La masse $m$, à la distance $R_{p} + z$
du centre, subit donc une force d'intensité

$F_{grav} = \frac{GM_{p}m}{(R_{p} + z)^{2}} = \frac{GM_{p}m}{R^{2}}_{p} \bigl(1 + \frac{z}{R_{p}}\bigr)^{-2} .$

Comme $z \ll R_{p}$, le développement limité à l'ordre un $(1 + u)^{-2} = 1 - 2u + o(u)$ appliqué à
$u = z/R_{p} \rightarrow 0$ donne

$F_{grav} \simeq mg_{o} \bigl(1 - \frac{2z}{R_{p}}\bigr)$ avec $g_{o} = \frac{GM_{p}}{R^{2}}_{p}$

$g_{o}$ est bien homogène à une accélération et représente l'intensité du champ de gravitation au niveau
du sol ( $z = 0$). $\square$

**Commentaire du correcteur.** Deux pièges. Le premier est d'écrire $z$ au lieu de $R_{p} + z$ au
dénominateur : l'altitude est comptée depuis le sol, pas depuis le centre. Le second est d'oublier le
facteur $2$ de l'exposant $-2$; c'est lui qui pilote toute la question suivante. Signaler que l'on utilise
lé'véiqdueinvcaele.nce sphère homogène $\leftrightarrow$ masse ponctuelle est attendu : c'est un résultat de cours, pas une

**Q1.b**

**Rédaction.** La variation relative de l'intensité entre le sol et l'altitude $z$ vaut

$\vert\frac{F_{grav}(z) - F_{grav}(0)}{F_{grav}(0)}\vert = \frac{2z}{R_{p}}.$

La condition $2z/R_{p} \leqslant 10^{-2}$ s'écrit $z \leqslant R_{p}/200$, soit

$z_{max} = \frac{R_{p}}{200} = \frac{4000}{200} km = 20 km$

Commentaire physique. $20$ km est immense devant la taille de tout dispositif de mesure (un pendule,
un ressort, un laboratoire, voire une montagne). Le champ de gravitation peut donc être considéré
comme uniforme dans toutes les expériences de Major Tom : c'est exactement l'hypothèse « $F\vec = m\vec{g}_{o}$
constante et uniforme » que l'énoncé pose juste après. $\square$

**Commentaire du correcteur.** L'application numérique se fait de tête ( $4000/200 = 20$); écrire
« $z \leqslant 20$ km » sans commenter ne répond qu'à la moitié de la question, qui demande explicitement
de commenter. Le commentaire attendu n'est pas « c'est grand » mais « c'est grand devant l'échelle
des expériences, donc l'hypothèse d'uniformité est légitime ».

**Q2**

**Stratégie.** Pendule simple : le mouvement est circulaire de rayon $\ell$ constant, la tension du fil
est portée par $\vec{u}_{r}$ et ne travaille pas. On projette donc le principe fondamental de la dynamique sur
$\vec{u}_{\theta}$ (ce qui élimine $T$ inconnue), puis on linéarise pour identifier la période.
**Rédaction.** Le référentiel lié au sol est supposé galiléen. Le point $m$ décrit un cercle de centre
$O$ et de rayon $\ell$ : en coordonnées polaires $(\vec{u}_{r},\vec{u}_{\theta})$ de la figure 1, $-O-M\rightarrow = \ell\vec{u}_{r}$ et

$\vec{a} = -\ell\dot{\theta}^{2} \vec{u}_{r} + \ell\ddot{\theta}\vec{u}_{\theta}.$

Les forces sont la tension $T\vec = -T \vec{u}_{r}$ ( $T > 0$, le fil est tendu et ne peut que tirer vers $O$) et le poids
$F\vec = mg_{o}(cos\theta \vec{u}_{r}-sin\theta \vec{u}_{\theta})$, puisque $F\vec$ est vertical descendant et que $\vec{u}_{r}$ fait l'angle $\theta$ avec la verticale
descendante. Le principe fondamental de la dynamique projeté sur $\vec{u}_{\theta}$ donne $m\ell\ddot{\theta} = -mg_{o} sin\theta$, soit

$\ddot{\theta}+ \frac{g_{o}}{\ell} sin\theta = 0$

Pour des oscillations de faible amplitude $\theta \simeq \theta$ et l'équation devient celle d scillateur har-
$2 \frac{, sin}{g_{o}/\ell} \frac{'un o}{\ell/g_{o}}$
monique $\ddot{\theta}+\omega \theta = 0$ de pulsation $\omega = \surd$ , donc de période propre $T_{o} = 2\pi\surd$ , indépendante
de l'amplitude et de la masse (isochronisme des petites oscillations).
Protocole. On lance le pendule à petite amplitude ( $\theta \lesssim 10^{\circ}$) et on chronomètre la durée $t_{N}$ de $N$
oscillations complètes (par exemple $N = 20$) : on en tire $T_{o} = t_{N}/N$, puis

$g_{o} = \frac{4\pi^{2}\ell}{T^{2}} = \frac{4\pi^{2}\ell N^{2}}{t^{2}}$

$o N$

Chronométrer $N$ oscillations et non une seule divise par $N$ l'incertitude relative due au temps de
réaction de l'opérateur. $\square$

$O$

$\vec{u}_{z} \theta T\vec$

$\ell \vec{u}\theta$
$m$

$F\vec = m\vec{g}_{o} \vec{u}r$

**Figure 1** – Pendule simple : base polaire $(\vec{u}_{r},\vec{u}_{\theta})$ liée au fil. La tension est portée par $-\vec{u}_{r}$ ; seule
la composante $-mg_{o} sin\theta$ du poids sur $\vec{u}_{\theta}$ fait tourner le pendule.

**Commentaire du correcteur.** Trois exigences sur cette question de cours. (i) Projeter sur
$\vec{u}_{\theta}$ et non sur $\vec{u}_{r}$ : la projection radiale ne donne que la tension, pas l'équation du mouvement.
(ii) Conserver $sin\theta$ dans le résultat encadré : la linéarisation est une étape suivante, explicitement

justifiée par « petites oscillations ». (iii) La question demande comment mesurer $g_{o}$ : une réponse
complète énonce le protocole (petites amplitudes, $N$ oscillations chronométrées) et la formule inversée
$g_{o} = 4\pi^{2}\ell/T_{o}^{2}$. Répondre « on mesure la période » sans la relation ne vaut rien.

**Q3**

**Stratégie.** Le référentiel lié au sol est en rotation uniforme à la vitesse angulaire $\Omega$ autour de
l'axe des pôles, fixe dans le référentiel « planétocentrique » supposé galiléen. Pour un corps au repos
relatif, la force d'inertie d'entraînement se calcule à partir de l'accélération d'entraînement d'un
mouvement circulaire uniforme.
**Rédaction.** Le point $M$ coïncidant décrit, dans le référentiel galiléen, un cercle de centre $H$
(projeté de $M$ sur l'axe de rotation) et de rayon $HM = R_{p} cos\lambda$, à la vitesse angulaire constante $\Omega$.
Son accélération d'entraînement est donc centripète :
$\vec{a}_{e} = -\Omega^{2} -H-M\rightarrow = -\Omega^{2}R_{p} cos\lambda \vec{u}.$

La force d'inertie d'entraînement vaut $F\vec = -m\vec{a}$ :
$\frac{ie e}{F\vec = m\Omega^{2}R cos\lambda \vec u}$

$ie p$

Elle est centrifuge (dirigée selon $+\vec{u}$, de $H$ vers $M$), maximale à l'équateur ( $\lambda = 0$) et nulle aux pôles
( $\lambda = \pm\pi/2$). Le corps étant au repos relatif, la force d'inertie de Coriolis $-2m\Omega\vec \wedge\vec{v}_{rel}$ est nulle : elle
n'intervient pas ici. $\square$

**Commentaire du correcteur.** L'erreur classique est le rayon du cercle décrit : c'est $R_{p} cos\lambda$
(distance à l'axe), non $R_{p}$ (distance au centre). Le signe est l'autre piège : l'accélération d'entraînement est centripète, la force d'inertie qui en résulte est centrifuge. Enfin, préciser que Coriolis est
nul parce que le corps est au repos relatif est une phrase qui se paie : c'est l'hypothèse explicite de
l'énoncé.

**Q4.a**

**Rédaction.** Par définition rappelée par l'énoncé, le poids est la somme de la force de gravitation
$m\vec{g}_{o}$ et de la force d'inertie d'entraînement; comme $P\vec = m\vec{g}$,

$m\vec{g} = m\vec{g}_{o} + m\Omega^{2}R_{p} cos\lambda\vec{u} =\Rightarrow \vec{g} = \vec{g}_{o} + \Omega^{2}R_{p} cos\lambda \vec{u}$

$\square$

$\Omega\vec$

$M$
$H \vec{u}$

$\vec{g}_{o}$
$\vec{g}$
$\lambda$ **équateur**

**Figure 2** – Champ de pesanteur à la latitude $\lambda$ : $\vec{g}$ est la somme de $\vec{g}_{o}$ (dirigé vers le centre) et du
terme centrifuge $\Omega^{2}R_{p} cos\lambda\vec{u}$ (dirigé de l'axe vers $M$). L'écart est maximal à l'équateur et nul aux
pôles; hors de ces deux cas, $\vec{g}$ n'est pas exactement dirigé vers le centre.

**Commentaire du correcteur.** La question porte sur des vecteurs : une réponse scalaire ( $g =$
$g_{o} +\Omega^{2}R_{p} cos\lambda$) est fausse, car $\vec{g}_{o}$ et $\vec{u}$ ne sont pas colinéaires (sauf à l'équateur et aux pôles). C'est
précisément ce qui produit la déviation de la verticale.

**Q4.b**

**Rédaction.** On peut confondre $\vec{g}$ et $\vec{g}_{o}$ à toute latitude dès que le terme centrifuge est négligeable
devant $g_{o}$ pour la latitude la plus défavorable, c'est-à-dire à l'équateur où $cos\lambda = 1$ :

$\Omega^{2}R_{p} \ll g_{o} = \frac{GM_{p}}{R^{2}} \Leftarrow\Rightarrow \Omega^{2}R_{p}^{3} \ll GM_{p}$

$p$
$\sqrt{GM_{p}/R^{3}}$
On peut lire cette condition ainsi : $\Omega \ll p$, la vitesse angulaire de rotation propre doit être
très petite devant celle d'un satellite en orbite rasante — autrement dit la planète tourne beaucoup
plus lentement que sa « vitesse de dislocation ». $\square$

**Commentaire du correcteur.** La question impose les quatre grandeurs $R_{p},\Omega,M_{p},G$ : il faut
donc remplacer $g_{o}$ par $GM_{p}/R_{p}^{2}$, sans quoi la réponse est hors consigne. Le point de méthode est de
traiter le cas le plus défavorable en $\lambda$ : une condition « pour toute latitude » se teste au maximum
de $cos\lambda$.

**Q5**

**Rédaction.** À l'équilibre, la masse $m$ (quasi ponctuelle) est soumise à son poids $m\vec{g}$ et à la force
de rappel du ressort, d'intensité $kh$ où $h$ est l'allongement depuis la longueur à vide (loi de Hooke),
la masse $m_{o}$ du ressort étant négligée devant $m$. La condition d'équilibre projetée sur la verticale
s'écrit $mg - kh = 0$, d'où
$g = \frac{kh}{m}$

$\square$

**Commentaire du correcteur.** Question de mise en route : la seule maladresse possible est de
faire intervenir la longueur à vide $\ell_{o}$, qui ne sert à rien ici puisque $h$ est l'allongement. Noter que la
masse du ressort est négligée est attendu : l'énoncé le dit, et la Q11 y reviendra.

**Q6**

**Rédaction.** Application numérique :

$g = \frac{kh}{m} = \frac{50,0 \times 2,0 \cdot 10^{-2}}{0,200} = \frac{1,00}{0,200} =\Rightarrow g = 5,0 m \cdot s^{-2}$

Incertitude-type. $g$ est un produit-quotient de trois grandeurs mesurées indépendamment : la propagation des incertitudes-types composées s'écrit

$\sqrt{\bigl( \bigr)^{2} \bigl( \bigr)^{2} \bigl( \bigr)^{2}}$
$\frac{u(g)}{g} = \frac{u(k)}{k} + \frac{u(h)}{h} + \frac{u(m)}{m} .$

En l'absence d'indication, on associe à chaqu $\surd$ e aleur donnée une résolution $\Delta$ égale à une unité de
$\frac{v}{3}$
son dernier chiffre significatif, d'où $u = \Delta/(2 ) \simeq 0,29\Delta$ (loi uniforme) :

$\frac{u(k)}{k} = \frac{0,29 \times 0,1}{50,0} \simeq 6 \cdot 10^{-4}, \frac{u(h)}{h} = \frac{0,29 \times 0,1}{2,0} \simeq 1,5 \cdot 10^{-2},$

$\frac{u(m)}{m} = \frac{0,29 \times 0,001}{0,200} \simeq 1,4 \cdot 10^{-3}.$

Le terme en $h$ écrase les deux autres (ils y contribuent pour moins de $1\%$ en valeur quadratique) :

$\frac{u(g)}{g} \simeq 1,5 \cdot 10^{-2} \simeq 1,5\% , g = (5,00 \pm 0,08) m \cdot s^{-2}$

$\square$
$\sqrt{3}$
**Commentaire du correcteur.** Ce qui est jugé ici n'est pas la valeur du facteur $1/(2 )$ —
d'autres conventions de résolution sont acceptables pourvu qu'elles soient annoncées — mais trois
choses : la formule de composition en somme quadratique des incertitudes relatives (parce que $g$ est
un produit-quotient), l'identification du terme dominant ( $h$, connu avec deux chiffres significatifs
seulement), et un résultat final dont le nombre de chiffres est cohérent avec l'incertitude. Écrire
$g = 5,0000$ est une faute; écrire $u(g)/g$ sans dire d'où viennent les $u$ en est une autre.

**Q7**

**Stratégie.** On repère la masse par son écart $x$ à la position d'équilibre, orienté vers le bas.
Ce choix fait disparaître le poids de l'équation grâce à la Q5 : c'est le réflexe systématique sur un
oscillateur vertical.
**Rédaction.** Soit $x$ l'abscisse de $m$ comptée depuis la position d'équilibre, orientée vers le bas.
L'allongement du ressort vaut alors $h + x$, et la force de rappel $-k(h + x)$ sur l'axe descendant. Le
principe fondamental de la dynamique dans le référentiel du sol (galiléen) donne

$mx\ddot = mg - k(h + x) = (mg - kh) -kx,$
$=\{_{0} d_{'a}\}_{p}\{_{rès Q}\}_{5}$

soit
$x\ddot + \frac{k}{m} x = 0$

Le mouvement est celui d'un oscillateur harmonique non amorti. $\square$

**Commentaire du correcteur.** L'intérêt de l'origine à l'équilibre doit être écrit : c'est la condition d'équilibre de la Q5 qui annule le poids. Une copie qui part de la longueur à vide et oublie
ensuite de retrancher $h$ obtient une équation avec second membre constant, et se trompe sur la
position moyenne du mouvement.

**Q8**

$2 \sqrt{k/m}$
**Rédaction.** La solution générale de $x\ddot + \omega_{o}x = 0$ avec $\omega_{o} =$ est $x(t) = Acos(\omega_{o}t) +$
$B sin(\omega_{o}t)$. Les conditions initiales « écartée de $x_{o}$ vers le bas et lâchée sans vitesse » s'écrivent
$x(0) = x_{o}$ et $x\dot(0) = 0$, d'où $A = x_{o}$ et $B = 0$ :

$\surd$
$x(t) = x_{o} cos(\omega_{o}t) , \omega_{o} = \frac{k}{m}$

La pulsation propre ne dépend que de $k$ et $m$, pas de l'amplitude ni de $g$. $\square$

**Commentaire du correcteur.** La question demande de résoudre et d'identifier : il faut donc les
deux constantes déterminées par les conditions initiales, pas seulement la forme générale. Remarquer
que $\omega_{o}$ ne dépend pas de $g$ prépare la Q9 : c'est la comparaison entre la statique (qui contient $g$) et
la dynamique (qui ne le contient pas) qui donne la mesure.

**Q9.a**

**Rédaction.** D'après la Q5, $g = kh/m$, et d'après la Q8, $\omega_{o}^{2} = k/m$. En éliminant le rapport
$k/m$ :
$g = \omega_{o}^{2} h$

$\square$

**Commentaire du correcteur.** La force de ce résultat mérite une phrase : $k$ et $m$ ont disparu.
La mesure de $g$ ne demande donc ni de peser la masse, ni d'étalonner le ressort — seulement une
longueur et un temps, deux grandeurs mesurables sur une planète inconnue avec une règle et un
chronomètre.

**Q9.b**

**Rédaction.** $N = 10$ allers-retours, c'est $10$ périodes complètes, effectuées en $T_{10} = 4$ s : la
période vaut $T = T_{10}/N = 0,40$ s, donc

$\omega_{o} = \frac{2\pi}{T} = \frac{2\pi}{0,40} = 5\pi rad \cdot s^{-1} \simeq 15,7 rad \cdot s^{-1}.$

D'où, avec $h = 2,0$ cm et l'aide $\pi^{2} \simeq 10$ fournie par l'énoncé :

$g = \omega_{o}^{2}h = (5\pi)^{2} \times 2,0 \cdot 10^{-2} = 25\pi^{2} \times 2,0 \cdot 10^{-2} = 0,50\pi^{2} =\Rightarrow g \simeq 5,0 m \cdot s^{-2}$

**Commentaire.** La méthode dynamique redonne exactement la valeur statique de la Q6, $5,0$ m $\cdot s^{-2}$ :
l'écart entre les deux mesures est bien inférieur à l'incertitude-type de $1,5\%$ estimée en Q6, les deux
résultats sont donc compatibles. La pesanteur de la planète X vaut environ la moitié de celle de la
Terre. $\square$

**Commentaire du correcteur.** Le piège est le mot « allers-retours » : un aller-retour est une
période complète, pas une demi-période. Confondre les deux donne $T = 0,80$ s et $g = 1,2$ m $\cdot s^{-2}$,
résultat incompatible avec la Q6 — et le commentaire demandé, précisément, est cette comparaison.
Une copie qui trouve deux valeurs différentes et ne le remarque pas perd le bénéfice de la question.

**Q10.a**

**Stratégie.** Le champ de déplacement du ressort est donné : il est **affine en** $\tau$. L'énergie cinétique
s'obtient en sommant celle des éléments de masse $\delta m$, c'est-à-dire en intégrant sur $\tau$ de $0$ à $\ell$; seule
l'intégrale $\int^{\ell}_{0} \tau^{2}d\tau$ est à calculer.
**Rédaction.** Le champ de déplacement est $\xi(\tau,t) = x_{o}\frac{\tau}{\ell} cos(\Gamma t)$. À $\tau$ fixé (l'énoncé précise que

$\tau$ est « très lentement variable sur une durée $T = 2\pi/\Gamma$ », ce qui autorise à dériver à $\tau$ constant) :

$\frac{\partial\xi}{\partial t} = -x_{o}\frac{\tau}{\ell} \Gamma sin(\Gamma t).$

L'élément de ressort compris entre $\tau$ et $\tau + d\tau$ a la masse $\delta m = m_{o}d\tau/\ell$ et l'énergie cinétique

$dE_{c} = \frac{1}{2} \frac{m_{o}d\tau}{\ell} x_{o}^{2}\frac{\tau^{2}}{\ell^{2}}\Gamma^{2} sin^{2}(\Gamma t).$

En intégrant sur tout le ressort, $\tau$ variant de $0$ à $\ell$ :

$E_{c} = \frac{m_{o}x_{o}\Gamma sin (\Gamma t)}{2\ell^{3}} \int_{0}^{\ell} \tau d\tau = \frac{m_{o}x_{o}\Gamma sin (\Gamma t)}{2\ell^{3}} \cdot \frac{\ell^{3}}{3},$
$2 2 2 2 2 2 2$

soit
$E_{c}(t) = \frac{1}{6} m_{o} x_{o}^{2} \Gamma^{2} sin^{2}(\Gamma t)$

$\square$

**Commentaire du correcteur.** Le résultat ne dépend plus de $\ell$ : c'est le contrôle immédiat de
l'intégration (les $\ell^{3}$ se compensent). Deux fautes fréquentes : dériver $\xi$ par rapport à $\tau$ au lieu de
$t$, et oublier le carré dans $(\tau/\ell)^{2}$, qui est ce qui produit le facteur $1/3$ — donc, in fine, le fameux «
tiers de la masse du ressort ».

**Q10.b**

**Rédaction.** $sin^{2}(\Gamma t)$ varie entre $0$ et $1$ et atteint effectivement $1$ (par exemple en $\Gamma t = \pi/2$) : le
maximum est atteint et vaut
$E_{c,max} = \frac{1}{6} m_{o} x_{o}^{2} \Gamma^{2}$

Il est atteint au passage par la position d'équilibre, là où l'énergie potentielle est minimale. $\square$

**Commentaire du correcteur.** Dire que le maximum est atteint (et non pas seulement majoré)
coûte une ligne et se paie : c'est ce qui légitime le bilan énergétique de la question suivante, où l'on
égale un maximum d'énergie cinétique à un maximum d'énergie potentielle.

**Q11**

**Stratégie.** Le système $\{$ ressort pesant $+$ masse $\}$ est conservatif (pas de frottement). On écrit
son énergie mécanique totale comme somme de l'énergie cinétique du ressort (Q10), de celle de la
masse accrochée à l'extrémité $\tau = \ell$, et de l'énergie potentielle. L'annulation de la dérivée temporelle
— ou, ce qui revient au même, l'égalité des deux maxima — donne $\Gamma$.
**Rédaction.** L'extrémité $\tau = \ell$ du ressort porte la masse $m$ et se déplace de $\xi(\ell,t) = x_{o} cos(\Gamma t)$ :
la masse a donc l'énergie cinétique

$E_{c}^{(m)} = \frac{1}{2}mx_{o}^{2}\Gamma^{2} sin^{2}(\Gamma t).$

En ajoutant la contribution du ressort obtenue en Q10.a :

$E_{c}^{tot} = \frac{1}{2} \Bigl(m + \frac{m_{o}}{3}\Bigr)x_{o}^{2}\Gamma^{2} sin^{2}(\Gamma t).$

L'énergie potentielle totale (élastique $+$ pesanteur), repérée depuis la position d'équilibre par l'écart
$x$, vaut $E_{p} = \frac{1}{2}k(h+x)^{2}-mg x+cte$; comme $kh = mg$ (Q5), les termes linéaires en $x$ se compensent
et $E_{p} = \frac{1}{2}kx^{2} + cte$, avec ici $x = x_{o} cos(\Gamma t)$ :

$E_{p} = \frac{1}{2}k x_{o}^{2} cos^{2}(\Gamma t) + cte.$

Le système étant conservatif, $E_{c}^{tot}+E_{p}$ est constante au cours du temps. En dérivant, ou en identifiant
les deux maxima (atteints à un quart de période d'intervalle) :

$\frac{1}{2} \Bigl(m + \frac{m_{o}}{3}\Bigr)x_{o}^{2}\Gamma^{2} = \frac{1}{2}k x_{o}^{2} =\Rightarrow \Gamma^{2} = \frac{k}{m +}_{\frac{m_{o}}{3}} = \frac{k/m}{1 +}_{\frac{m_{o}}{3m}}.$

$\sqrt{k/m}$
Avec $\omega_{o} =$ :
$\Gamma = \surd_{\frac{\omega_{o}}{1 + \beta}}$ avec $\beta = \frac{m_{o}}{3m}$

Tout se passe comme si un tiers de la masse du ressort venait s'ajouter à la masse suspendue. $\square$

**Commentaire du correcteur.** La question dit « vérifier » : la forme du résultat est donnée,
l'enjeu est le chemin. Deux points sont décisifs. (i) Ne pas oublier l'énergie cinétique de la masse $m$ :
le système est $\{$ ressort et masse $\}$. (ii) Justifier que l'énergie potentielle se réduit à $\frac{1}{2}kx^{2}$ autour de
l'équilibre, c'est-à-dire réutiliser $kh = mg$ ; sinon le terme de pesanteur reste et le bilan est faux. On
peut aussi remarquer que $\Gamma < \omega_{o}$ : alourdir l'oscillateur le ralentit, ce qui est le contrôle qualitatif
du signe.

**Q12**

**Rédaction.** La loi de Hooke étant inchangée, la condition d'équilibre statique reste $mg = kh$,
donc $g = kh/m = \omega_{o}^{2}h$ (Q9.a). Mais la pulsation effectivement mesurée au chronomètre est $\Gamma$, et
non $\omega_{o}$ ; la Q11 donne $\omega_{o}^{2} = (1 + \beta)\Gamma^{2}$, d'où

$g = \omega_{o}^{2}h = (1 + \beta)\Gamma^{2}h$ avec $\beta = \frac{m_{o}}{3m}$

C'est la seconde forme qui est utilisable expérimentalement : elle exprime $g$ à partir de la période
mesurée $T = 2\pi/\Gamma$ et de la correction de masse du ressort. $\square$

**Commentaire du correcteur.** L'énoncé demande $g$ « en fonction de $\omega_{o}$, $h$ et $\beta$ » alors que
$g = \omega_{o}^{2}h$ ne contient pas $\beta$ : c'est le signe que la grandeur mesurée est $\Gamma$. Donner les deux écritures lève
l'ambiguïté sans rien contredire. Attention aussi à ne pas croire que $\beta$ modifie la statique : l'énoncé
fait explicitement l'hypothèse que la loi de rappel est inchangée, ce qui gèle $mg = kh$ (une prise
en compte complète du poids propre du ressort ajouterait une contribution $m_{o}/2$ à l'allongement
statique — hors du cadre posé ici).

**Q13**

**Rédaction.** Pour $m_{o} = m/10$, $\beta = \frac{m_{o}}{3m} = \frac{1}{30}$. La mesure de la Q9.b est celle de $\Gamma$ : $\Gamma =$

$5\pi$ rad $\cdot s^{-1}$ et $\Gamma^{2}h = 0,50\pi^{2} \simeq 5,0$ m $\cdot s^{-2}$. Donc

$g = (1 + \beta)\Gamma^{2}h = \bigl(1 + \frac{1}{30}\bigr) \times 5,0 = \frac{31}{30} \times 5,0 =\Rightarrow g \simeq 5,2 m \cdot s^{-2}$

Commentaire. La correction relative vaut $\beta = 1/30 \simeq 3,3\%$ : elle est supérieure à l'incertitude-type
de $1,5\%$ estimée en Q6. Négliger la masse du ressort n'est donc pas légitime pour une mesure fine :
cela sous-estime $g$ d'environ $3\%$, soit deux fois l'incertitude. En revanche, avec $h$ connu à deux
chiffres significatifs seulement, le troisième chiffre de $5,17$ n'a pas de sens : la valeur publiable est
$g = (5,2 \pm 0,1)$ m $\cdot s^{-2}$. $\square$

**Commentaire du correcteur.** « Commenter » signifie ici comparer la correction à l'incertitude,
pas seulement dire « c'est petit ». C'est le sens même de la phrase de l'énoncé : « pour avoir une
mesure plus fine de l'intensité de la pesanteur ». Et il faut tenir la cohérence des chiffres significatifs :
annoncer $5,1667$ après avoir estimé une incertitude de $1,5\%$ est contradictoire.

**I.2 — Que tremble la planète !**

**Q14.a**

**Rédaction.** Une onde est longitudinale lorsque la grandeur vectorielle qui oscille (ici le déplacement local de la matière) est parallèle à la direction de propagation; elle est transversale lorsque
cette grandeur est perpendiculaire à la direction de propagation.

— Exemple d'onde longitudinale : l'onde sonore dans un fluide (onde de compression); en sismologie,
les ondes P.
— Exemple d'onde transversale : l'onde le long d'une corde vibrante; en sismologie, les ondes S;
l'onde électromagnétique plane dans le vide.
$\square$

**Commentaire du correcteur.** La définition doit porter sur la direction de la grandeur qui
oscille relativement à celle de la propagation : dire « l'onde va dans le sens de la vibration » sans
nommer les deux directions ne définit rien. Le sujet demande un exemple de chacune : deux exemples,
donc, pas un.

**Q14.b**

**Rédaction.** $c_{s}$ est la célérité de l'onde dans le milieu : la vitesse de propagation des surfaces
d'onde, homogène à une vitesse (m $\cdot s^{-1}$). L'équation de d'Alembert étant à coefficients constants,
cette célérité est la même pour toutes les pulsations : le milieu est non dispersif et une perturbation
de forme quelconque se propage sans déformation. $\square$

**Commentaire du correcteur.** Le mot juste est « célérité » (vitesse de propagation de l'onde), à
ne pas confondre avec la vitesse de déplacement de la matière $\partial s/\partial t$, qui est une tout autre grandeur
— confusion classique et lourdement sanctionnée dans les problèmes d'ondes.

**Q15.a**

**Rédaction.** La phase de $\frac{s}{s}(z,t) = S_{o}e^{i(\omega t-kz)}$ est $\varphi = \omega t-kz$. Les plans d'onde (phase constante)
vérifient $z = (\omega t - \varphi)/k$ : ils e déplacent à la vitesse $dz/dt = \omega/k > 0$ pour $\omega > 0$ et $k > 0$. L'onde
se propage donc selon la direction $(Oz)$, dans le sens des $z$ croissants ( $+\vec{u}_{z}$). $\square$

**Commentaire du correcteur.** La justification tient en une ligne (déplacement d'un plan de
phase constante) : l'énoncer plutôt que réciter « $\omega t - kz$ va vers les $z > 0$ » est ce qui distingue
une réponse d'un réflexe. Attention, cela suppose $k > 0$, ce que l'énoncé garantit en appelant $k$ « la
norme du vecteur d'onde ».

**Q15.b**

**Rédaction.** En notation complexe, $\partial_{t} \rightarrow i\omega$ et $\partial_{z} \rightarrow -ik$ (la fonction $s$ est de classe $C^{\infty}$, la
substitution est licite). L'équation de d'Alembert $\frac{1}{c^{2}} \frac{\partial^{2}}{\partial t}\frac{s}{2} = \frac{\partial^{2}}{\partial z}\frac{s}{2}$ donne

$s$

$\frac{(i\omega)^{2}}{c^{2}} s = (-ik)^{2} s =\Rightarrow -\frac{\omega^{2}}{c^{2}} = -k^{2} =\Rightarrow k^{2} = \frac{\omega^{2}}{c^{2}} ,$ soit $k = \frac{\omega}{c_{s}} (k > 0)$

$s s s$
La relation est linéaire en $\omega$ : le milieu est non dispersif, conformément à la Q14.b. $\square$

**Commentaire du correcteur.** Il faut simplifier par , ce qui suppose $/= 0$ : le dire une fois
$\frac{s}{nn} \frac{s}{d}$
suffit, mais l'écrire est propre. La conclusion « $k$ proportio el à $\omega$ donc pas e dispersion » referme
la Q14.b et se paie.

**Q16.a**

**Rédaction.** La nouvelle équation est $\frac{1}{c^{2}} \frac{\partial^{2}}{\partial t}\frac{s}{2} + \eta\frac{\partial}{\partial}\frac{s}{t} = \frac{\partial^{2}}{\partial z}\frac{s}{2}$. Avec $s = S_{o}e^{i(\omega t-kz)}$ et les mêmes

$s$
substitutions :
$-\frac{\omega^{2}}{c^{2}} + i\eta\omega = -k^{2},$

$s$

soit
$k^{2} = \frac{\omega^{2}}{c^{2}}_{s} - i\eta \omega = \frac{\omega^{2}}{c^{2}}_{s} \bigl(1 - i \frac{\eta c_{s}}{\omega}^{2}\bigr)$

$k$ est donc complexe : le terme en $\partial_{t}$, dissipatif, interdit une propagation sans atténuation. $\square$

**Commentaire du correcteur.** La mise en facteur de $\omega^{2}/c_{s}^{2}$ n'est pas cosmétique : elle fait
apparaître le petit paramètre sans dimension $\eta c_{s}^{2}/\omega$ que la question suivante demande de développer.
Vérifier son caractère adimensionné est le contrôle d'homogénéité à faire ici.

**Q16.b**
$2 \sqrt{1 + u}$
**Stratégie.** On développe la racine carrée complexe à l'ordre un en $\eta c_{s}/\omega \ll 1$ avec $=$
$1 + u/2 + o(u)$, puis on choisit la détermination de la racine qui décrit une onde se propageant vers
les $z > 0$ en s'atténuant.
**Rédaction.** Posons $u = -i\eta c_{s}^{2}/\omega$, de module $\eta c_{s}^{2}/\omega \ll 1$ par hypothèse. Alors

$k = \pm\frac{\omega}{c_{s}}\sqrt{2}1 - i\frac{\eta c_{s}}{\omega} = \pm\frac{\omega}{c_{s}} \bigl(1 - i \frac{\eta c_{s}}{2\omega}^{2} + o\bigl(\frac{\eta c_{s}}{\omega}^{2}\bigr)\bigr) = \pm\bigl(\frac{\omega}{c_{s}} - i \frac{\eta c_{s}}{2}\bigr).$

On retient la détermination de partie réelle positive, qui décrit la propagation vers les $z$ croissants
(Q15.a) :
$k_{r} = Re(k) = \frac{\omega}{c_{s}} , k_{i} = Im(k) = -\frac{\eta c_{s}}{2}$

La partie imaginaire est négative, ce qui est physiquement nécessaire : avec $k = k_{r} + ik_{i}$, le facteur
$e^{-ikz}$ contient $e^{k_{i}z}$, qui décroît quand $z$ croît si et seulement si $k_{i} < 0$. La détermination opposée
donnerait une onde d'amplitude divergente, à rejeter. $\square$

**Commentaire du correcteur.** Le point qui décide de la note est la discussion du signe de la
racine. Une racine carrée complexe a deux déterminations; c'est un argument physique (propagation
vers $+z$, amplitude bornée) qui tranche, pas une convention tacite. Second piège : $k_{i}$ ne dépend pas
de $\omega$ ici, alors que $k_{r}$ en dépend — l'atténuation est la même à toutes les fréquences dans cette
approximation, ce qui est une information à relever.

**Q16.c**

**Rédaction.** Avec $k = k_{r} + ik_{i}$,

$s(z,t) = S_{o}e^{i(\omega t-kz)} = S_{o} e^{k_{i}z} e^{i(\omega t-krz)}.$

En prenant la partie réelle ( $S_{o}$ réel) et en posant $k_{i} = -1/b$ :

$s(z,t) = S_{o} e^{-z/b} cos(\omega t - k_{r}z),$

soit, par identification avec la forme imposée $S_{o} cos(\omega t - az)e^{-z/b}$ :

$a = \frac{\omega}{c_{s}} , b = \frac{2}{\eta c_{s}}$

$\square$

**Commentaire du correcteur.** Identification, donc : il faut relier $b$ à $k_{i}$ avec le bon signe
( $b = -1/k_{i} > 0$). Une copie qui écrit $b = 1/k_{i}$ obtient un $b$ négatif, incompatible avec l'écriture $e^{-z/b}$
d'une onde atténuée; le contrôle de positivité est immédiat et doit être fait.

**Q16.d**

**Rédaction.** $b$ est la distance caractéristique d'atténuation de l'onde : c'est la distance au bout
de laquelle l'amplitude de l'onde est divisée par $e$ ( $\simeq 2,7$). Au-delà de quelques $b$, l'onde sismique
est indétectable; $1/b = \eta c_{s}/2$ mesure donc l'absorption du sol. La courbe $z \mapsto S_{o} cos(\omega t - az)e^{-z/b}$
est une sinusoïde spatiale de période $\lambda = 2\pi/a$, enveloppée par les exponentielles $\pm S_{o}e^{-z/b}$ ; à $t$ fixé
tel que $\omega t = 0$, elle part de $S_{o}$ en $z = 0$.

$s(z,t)$ à $t$ fixé

$\lambda = 2\pi/a$
$S_{o}$

$S_{o}e^{-z/b}$

$z$
$\frac{2\pi}{a} \frac{4\pi}{a}$
$z = b$

$-S_{o}$

**Figure 3** – Onde sismique atténuée à un instant fixé : sinusoïde de période spatiale $2\pi/a$, d'amplitude initiale $S_{o}$, enveloppée par $\pm S_{o}e^{-z/b}$. En $z = b$ l'enveloppe vaut $S_{o}/e \simeq 0,37S_{o}$.

$\square$

**Commentaire du correcteur.** Le tracé doit porter les trois grandeurs demandées : $S_{o}$ (ordonnée initiale), $a$ (par la période spatiale $2\pi/a$) et $b$ (par l'enveloppe et le point $z = b$). Un tracé sans
axes nommés ni repères chiffrés ne répond pas à la question. Erreur d'interprétation fréquente : $b$
n'est pas la distance d'annulation de l'onde (l'exponentielle ne s'annule jamais), mais la distance de
division par $e$.

**Q17**

**Stratégie.** Le bâti $\mathcal{R}_{b}$ est en translation accélérée par rapport au référentiel galiléen de la
planète : dans $\mathcal{R}_{b}$ il faut ajouter la force d'inertie d'entraînement $-MA\vec$ (la force de Coriolis est
nulle, la translation n'imposant aucune rotation). On écrit le PFD dans $\mathcal{R}_{b}$, puis on retranche la
condition d'équilibre relatif pour éliminer le poids et la longueur à vide.
**Rédaction.** Travaillons dans $\mathcal{R}_{b}$, en projection sur l'axe $(Ox)$ de vecteur unitaire $\vec{e}_{x}$ de la figure
3. $\mathcal{R}_{b}$ est en translation (non uniforme) par rapport au référentiel de la planète, supposé galiléen : la
force d'inertie d'entraînement vaut $-MA\vec = -M\ddot{X}\vec{e}_{x}$ et la force d'inertie de Coriolis est nulle (pas
de rotation d'entraînement). Le solide de masse $M$, repéré par la longueur $\ell$ du ressort, subit :
— son poids, de projection $Mg$ sur $\vec{e}_{x}$ (orienté vers le bas sur la figure);
— la force de rappel $-k(\ell - \ell_{o})$;
— la force de frottement fluide $-\alpha\dot{\ell}$ (vitesse relative au bâti);
— la force d'inertie d'entraînement $-M\ddot{X}$.

Le principe fondamental de la dynamique dans $\mathcal{R}_{b}$ s'écrit

$M\ddot{\ell}= Mg - k(\ell - \ell_{o}) - \alpha\dot{\ell} - M\ddot{X}.$

La position d'équilibre relatif $\ell_{eq}$ correspond au cas sans excitation ( $\ddot{X} = 0$, $\dot{\ell} = \ddot{\ell} = 0$) : $Mg =$
$k(\ell_{eq} - \ell_{o})$. En posant $u = \ell - \ell_{eq}$ (donc $u\dot = \dot{\ell,} u\ddot = \ddot{\ell)}$ et en retranchant :

$Mu\ddot = -k u - \alpha u\dot - M\ddot{X} =\Rightarrow u\ddot + \frac{\alpha}{M}u\dot + \frac{k}{M}u = -\ddot{X}.$

Par identification avec la forme imposée $u\ddot + \frac{\Omega_{o}}{Q}u\dot + \Omega_{o}^{2}u = -\ddot{X}$ :

$\sqrt{kM}\surd$
$\Omega_{o} = \frac{k}{M} , \frac{\Omega_{o}}{Q} = \frac{\alpha}{M} =\Rightarrow Q = \frac{M\Omega_{o}}{\alpha} =$
$\alpha$

$\square$

$O \mathcal{R}b$

$\vec{e}x -\alpha\vec{v}_{/\mathcal{R}_{b}}$
$\ell(t)$

$M$

$x$
Sol $A\vec = \ddot{X} \vec{e}_{x}$

**Figure 4** – Sismomètre : la masse $M$ est reliée au bâti $\mathcal{R}_{b}$ (solidaire du sol) par un ressort de raideur
$k$ et un amortisseur de coefficient $\alpha$. C'est le déplacement relatif $u = \ell - \ell_{eq}$ de $M$ par rapport au
bâti qui est enregistré, l'excitation étant l'accélération $\ddot{X}$ du sol.

**Commentaire du correcteur.** Trois exigences. (i) Nommer le référentiel de travail et justifier
la force d'inertie : c'est une translation, donc pas de Coriolis — l'écrire évite de se demander plus
tard s'il manque un terme. (ii) La force de frottement fluide porte sur la vitesse relative au bâti,
comme l'énoncé le précise; utiliser la vitesse absolue change l'équation. (iii) Passer par l'équilibre
relatif pour éliminer $g$ et $\ell_{o}$ : sans cela, il reste un second membre constant parasite et l'équation
n'a pas la forme demandée.

**Q18**

**Rédaction.**
— $A$ est l'amplitude du déplacement du sol (donc du bâti) au passage de l'onde sismique : c'est la
grandeur que l'on cherche à mesurer, en mètres.
— $B$ est l'amplitude du déplacement de la masse $M$ par rapport au bâti : c'est la grandeur effectivement enregistrée par l'appareil (le déplacement de l'aiguille), en mètres.
— $\varphi$ est le déphasage du mouvement relatif $u$ par rapport au mouvement du sol $X$ : il mesure le
retard (ou l'avance) de la réponse de l'instrument sur l'excitation, en radians.
$\square$

**Commentaire du correcteur.** Le point de compréhension physique du sismomètre est tout
entier dans la distinction $A/B$ : un sismomètre ne mesure jamais le déplacement du sol directement
(il est lui-même posé dessus), il mesure le déplacement relatif d'une masse d'inertie. La question
suivante — la fonction de transfert — n'est rien d'autre que le rapport $B/A$.

**Q19**

**Rédaction.** En régime sinusoïdal forcé, $\frac{X}{vi} = Ae^{i\omega t}$ donne $\ddot{X} = -\omega^{2}X$, et $u = Be^{i(\omega t+\varphi)}$ donne
$u\dot = i\omega u$, $u\ddot = -\omega^{2}u$. L'équation de la Q17 de ent

$\bigl(-\omega^{2} + i\frac{\omega\Omega_{o}}{Q} + \Omega_{o}^{2}\bigr)u = -\ddot{X} = +\omega^{2}X,$

d'où
$\frac{u}{X} = \frac{\omega^{2}}{2 2}.$
$\Omega_{o} - \omega + i\frac{\omega\Omega_{o}}{Q}$

La fonction de transfert demandée est le module de ce rapport ( $H = B/A$, réel positif) :

$H(\omega) = \vert\frac{u}{X} \vert = \frac{2}{\surd}_{\frac{\omega}{\bigl( \bigr)^{2}}} = \frac{2}{\surd}_{\frac{x}{\bigl( \bigr)^{2}}}$ avec $x = \frac{\omega}{\Omega_{o}}$

$(\Omega_{o} - \omega ) + \frac{\omega\Omega_{o}}{Q} (1 - x ) + \frac{x}{Q}$
$2 2 2 2 2$

$2 \sqrt{(1 - x^{2})^{2} + (x/Q)^{2}}$
Sous cette forme réduite, $H$ coïncide exactement avec la fonction $g(x,Q) = x /$
codée à la ligne 6 du script 1 (figure 4) : c'est ce que trace la figure 6. $\square$
**Commentaire du correcteur.** Le signe est le piège : le second membre est $-\ddot{X}$, et $-\ddot{X} = +\omega^{2}X$
en complexes — les deux signes négatifs se compensent. Une erreur ici donne un $H$ de signe opposé,
invisible sur le module mais fatale pour la phase. Le rapprochement explicite avec la fonction $g$ du
script n'est pas demandé mais il constitue la vérification de toute la suite : c'est lui qui garantit que
la figure 6 se lit comme $H(x)$.

**Q20**

**Stratégie.** Les lignes à compléter doivent produire, en fonction de $f_{0}$ et $Q$ définis lignes 6 et
7, le gain en décibels de la fonction de transfert de la Q19 sur la plage `frequencies`. Il faut donc
convertir fréquence $\rightarrow$ pulsation, définir le coefficient d'amort $i_{2}$ ssement, puis écrire $G_{dB} = 20log_{10} H$.
**Rédaction.** L'équation du sismomètre s'écrit $u\ddot + \alpha u\dot + \omega_{0}u = -\ddot{X}$ avec $\omega_{0} = 2\pi f_{0}$ et $\alpha = \omega_{0}/Q$
(c'est le « coefficient du filtre » de la ligne 12, homogène à l'inverse d'un temps; il vaut $\alpha_{méca}/M$
avec les notations de la Q17). Le gain vaut alors, pour une pulsation $\omega = 2\pi f$ :

$G_{dB} = 20log_{10} \frac{2}{\surd 0}_{\frac{\omega}{(\omega^{2} - \omega^{2})^{2} + (\alpha\omega)^{2}}}.$

Les trois lignes manquantes du script 2 sont donc :

`11 omega0 = 2*np.pi*f0`
`12 alpha = omega0/Q`
```
18 gain_db = 20*np.log10((2*np.pi*frequencies)**2
/np.sqrt((omega0**2-(2*np.pi*frequencies)**2)**2
+(alpha*2*np.pi*frequencies)**2))
```
(la ligne 18 est une seule instruction, coupée ici pour la mise en page; les parenthèses ouvrantes autorisent cette coupure en Python.) On peut aussi introduire au préalable w = 2np.pifrequencies
et écrire `gain_db = 20*np.log10(w**2/np.sqrt((omega0**2-w**2)**2+(alpha*w)**2))` : toute
écriture est acceptable pourvu que les lignes 11, 12 et 18 soient mutuellement cohérentes.
Vérification. Avec $f_{0} = 10$ Hz et $Q = 100$, ce script donne $G_{dB}(1 Hz) = -40,0$ dB, $G_{dB}(10^{5} Hz) =$
$0,0$ dB et un maximum de $+40,0$ dB au voisinage de $10$ Hz : c'est exactement la figure 7. $\square$

**Commentaire du correcteur.** Trois pièges de programmation, tous sanctionnés parce qu'ils
rendent le tracé faux. (i) `frequencies` est une fréquence en hertz, pas une pulsation : oublier le
facteur $2\pi$ décale la courbe d'un facteur $6,3$ en abscisse. (ii) Le gain en décibels se calcule avec
$20log_{10}$ pour une amplitude (et non $10log_{10}$, réservé à une puissance). (iii) Le code est vectoriel : il
faut utiliser `np.sqrt` et `np.log10`, qui opèrent sur les tableaux, et non `math.sqrt`. Enfin, la ligne 12
n'a de sens que si la ligne 18 utilise la même définition de `alpha` — une incohérence entre les deux
lignes est la faute la plus coûteuse ici.

**Q21.a**

**Rédaction.** À partir de $H = \frac{x^{2}}{1 - x^{2} + ix/Q}$ avec $x = \omega/\Omega_{o} = f/f_{0}$ :

— Basses fréquences ( $x \ll 1$) : le dénominateur tend vers $1$, donc $\frac{H}{2} \simeq x^{2} = \bigl(\frac{\omega}{\Omega_{o}}\bigr)^{2}$, et $H \rightarrow 0$.

— Hautes fréquences ( $x \gg 1$) : le dénominateur est dominé par $-x$ , donc $H \simeq -1$, et $H \rightarrow 1$.

$H_{BF} \simeq \bigl(\frac{f}{f_{0}}\bigr)^{2} -\rightarrow 0 , H_{HF} \simeq 1$

$\square$

**Commentaire du correcteur.** Comparer les trois termes du dénominateur (et pas seulement
deux) est nécessaire : à basse fréquence, $x/Q$ est certes petit, mais il faut vérifier qu'il l'est devant
$1$ et non devant $x^{2}$. Avec $Q = 100$, $x/Q \ll 1$ dès que $x \ll 100$, ce qui est bien le cas.

**Q21.b**

**Rédaction.** $G_{dB} = 20log_{10} H$. En basses fréquences,

$G_{dB} = 20log \bigl(\frac{f}{f_{0}}\bigr)^{2} = 40log \bigl(\frac{f}{f_{0}}\bigr),$

droite de pente $+40$ dB par décade dans le plan $(log(f/f_{0}),G_{dB})$. En hautes fréquences, $G_{dB} =$
$20log(1) = 0$, droite horizontale :

$G_{dB}^{BF} = 40log\bigl(\frac{f}{f_{0}}\bigr) , G_{dB}^{HF} = 0 dB$

$\square$

**Commentaire du correcteur.** La pente est $+40$ dB/décade et non $+20$ : c'est le carré de $x$
qui la double, signature d'un ordre 2. Sur la figure 7, on lit bien $G_{dB} = -40$ dB à $f = 1$ Hz, soit
une décade sous $f_{0} = 10$ Hz : la pente est confirmée par la figure.

**Q21.c**

**Rédaction.** Les deux asymptotes se coupent lorsque $40log(f/f_{0}) = 0$, soit $log(f/f_{0}) = 0$ et
$f = f^{0}$ : point d'intersection : $\bigl(log\bigl(\frac{f}{f_{0}}\bigr) = 0$ c.-à-d. $f = f_{0} ; G_{dB} = 0 dB\bigr)$

C'est ce point que la figure 7 matérialise par la droite verticale en pointillés étiquetée **f0**. $\square$

**Commentaire du correcteur.** Question courte, à traiter en deux lignes. Elle n'est pas gratuite :
elle donne le mode de lecture de $f_{0}$ sur un relevé expérimental (l'intersection des asymptotes), qui
sert immédiatement en Q21.f.

**Q21.d**

**Rédaction.** Le gain est nul en basses fréquences et vaut $1$ en hautes fréquences, avec une pente
asymptotique de $+40$ dB/décade et un dénominateur polynomial de degré $2$ en $i\omega$ :

filtre passe-haut du second ordre, de gain $1$ en haute fréquence

Interprétation. Le sismomètre ne « voit » que les secousses de fréquence supérieure à $f_{0}$ : pour
$f \gg f_{0}$, $B \simeq A$, la masse reste immobile dans le référentiel galiléen et le déplacement relatif
reproduit fidèlement celui du sol. Pour $f \ll f_{0}$ (dérive lente du sol), la masse suit le bâti et l'appareil
ne détecte rien. $\square$

**Commentaire du correcteur.** « Nature et ordre » : les deux mots doivent apparaître. L'interprétation physique (un sismomètre est un passe-haut, il faut donc un $f_{0}$ bas pour détecter les ondes
longues) n'est pas exigée mais c'est elle qui montre qu'on a compris l'instrument.

**Q21.e**

**Stratégie.** La résonance est le maximum de $H(x)$. Plutôt que de dériver $H$, on minimise le
carré du dénominateur divisé par le carré du numérateur, ce qui revient à minimiser une fonction
polynomiale simple de la variable $X = x^{2}$.
**Rédaction.** Posons $X = x^{2} > 0$ et

$(1 - X)^{2} + \frac{X}{Q^{2}}$
$\frac{1}{H^{2}} = 2 =: \Phi(X).$
$X$

$H$ est maximale là où $\Phi$ est minimale. $\Phi$ est dérivable sur $]0,+\infty[$ et

$\prime \bigl[-2(1 - X) + \frac{1}{Q^{2}}\bigr]X^{2} - 2X \bigl[(1 - X)^{2} + \frac{X}{Q^{2}}\bigr] \bigl[ \bigr]$
$\Phi (X) = 4 = \frac{1}{X^{3}} 2X - \frac{X}{Q^{2}} - 2 .$
$X$

(le calcul du crochet : $-2X + 2X^{2} + \frac{X}{Q^{2}} - 2 + 4X - 2X^{2} - \frac{2X}{Q^{2}} = 2X - \frac{X}{Q^{2}} - 2$.) $\Phi^{\prime}$ s'annule pour

$X \bigl(2 - \frac{1}{Q^{2}}\bigr) = 2 =\Rightarrow X_{r\acute es} = \frac{2}{2 -}_{\frac{1}{Q^{2}}} = \frac{1}{1 -}_{\frac{1}{2Q^{2}}}.$

$2 \sqrt{2} \prime$
Cette solution n'est acceptable ( $X > 0$) que si $2 - 1/Q > 0$, soit $Q > 1/$ ; $\Phi$ est alors négative
avant $X_{r\acute es}$ et positive après, donc $\Phi$ y atteint son minimum et $H$ son maximum. D'où

$\omega_{r\acute es} = \frac{\Omega_{o}}{1 -}$ (existe si et seulement si $Q > \surd\frac{1}{2}$)
$\surd$
$\frac{1}{2Q^{2}}$

Contrairement à un $\bigl($ passe-bas $\bigr)$ du second ordre, la résonance a lieu ici au-dessus de $\Omega_{o}$. Avec $Q = 100$
(Q21.f), $\omega_{r\acute es} \simeq \Omega_{o} 1 + \frac{1}{4Q^{2}} = \Omega_{o}(1 + 2,5 \cdot 10^{-5}) \simeq \Omega_{o} = 2\pi f_{0} \simeq 63$ rad $\cdot s^{-1}$, ce qui explique que

la figure 6 place le maximum en $x = 1$ à la précision du tracé. $\square$

**Commentaire** $\surd$ **correcteur.** Deux exigences que le calcul brut ne donne pas. (i) La condition
$\frac{du}{2}$
d'existence $Q > 1/$ : sans elle, la formule encadrée serait fausse pour un amortissement fort (pas
$\frac{de \Phi^{\prime}), et no}{1 - 1/(2Q^{2})}$
de résonance du tout). (ii) La justification qu'il s'agit bien d'un maximum (signe n d'un
point critique quelconque. Enfin il faut résister à la tentation d'écrire $\omega_{r\acute es} = \Omega_{o}\surd$ : c'est
le résultat du passe-bas, et il donnerait une résonance sous $\Omega_{o}$, contredisant l'allure de la figure 6.

**Q21.f**

**Stratégie.** La valeur de $Q$ se lit deux fois : sur la figure 6 (maximum $\surd g$) et sur la figure 7
$\frac{de}{kM}$
(maximum du gain en décibels). Il faut ensuite remonter à $\alpha$ par $Q = /\alpha$, en éliminant $M$
grâce à $\Omega_{o} = \surd k/M$.

**Rédaction.** Détermination de $Q$. À la résonance, $H_{max}$ vaut (en reportant $X_{r\acute es}$ dans $H$) $H_{max} =$
$Q/ \simeq Q$ dès que $Q \gg 1$; plus simplement, en $x = 1$ exactement, $H(1) = \frac{1}{1/Q} = Q$.
$\sqrt{1 - 1/(4Q^{2})}$

Or :
— la figure 6 montre un pic de hauteur $g_{max} = 100$ atteint en $x = 1$;
— la figure 7 montre un maximum du gain à $+40$ dB, soit $H_{max} = 10^{40/20} = 10^{2}$.

Les deux lectures concordent :
$\frac{Q \simeq 100}{= 10 Hz}$

Estimation de $\alpha$. La figure 7 donne aussi $f_{0}$ (droite vertic $\surd$ ale étiquetée **f0** au niveau de
$10^{1}$ Hz), donc $\Omega_{o} = 2\pi f_{0} = 20\pi \simeq 63$ rad $\cdot s^{-1}$. D'après la Q17, $Q = kM/\alpha$ et $\Omega_{o} = \surd k/M$, donc
$M = k/\Omega_{o}^{2}$ et $\sqrt{kM}$
$\alpha = = \frac{M\Omega_{o}}{Q} = \frac{k}{Q\Omega_{o}}.$
$Q$
L'énoncé ne redonne pas la raideur dans la partie I.2 : le ressort est celui de Major Tom, de raideur
$k = 50,0$ N $\cdot m^{-1}$ (donnée de la partie I.1). Avec $\Omega_{o} \simeq 63$ rad $\cdot s^{-1}$ et $Q = 100$ :

$M = \frac{k}{\Omega^{2}} = \frac{50}{4\pi^{2} \times 10^{2}} = \frac{50}{4 \times 10 \times 10^{2}} \simeq 1,3 \cdot 10^{-2} kg, \alpha = \frac{50}{100 \times 63} \simeq 8 \cdot 10^{-3} kg \cdot s^{-1}.$

$o$

$Q \simeq 100 , \alpha \simeq 8 \cdot 10^{-3} kg \cdot s^{-1} ($ avec $M \simeq 1,3 \cdot 10^{-2} kg)$

$\square$

$40 20log Q = 40$ **dB**

$20$
)
B
d( $(f0, 0 dB)$
$B 0$
$d$
$G$
$-20 GdB$**,** $Q = 100$
**asymptote BF :** $40log(f/f_{0})$
$f_{0} = 10$ **Hz asymptote HF :** $0$ **dB**
$-40$
$10^{0} 10^{1} 10^{2} 10^{3} 10^{4} 10^{5}$
$f$ (Hz)

**Figure 5** – Diagramme de Bode en gain du sismomètre (reconstruction de la figure 7 avec $f_{0} = 10$ Hz
et $Q = 100$) : passe-haut d'ordre 2, asymptote basse fréquence de pente $+40$ dB/décade, asymptote
haute fréquence à $0$ dB, intersection en $(f_{0},0 dB)$, résonance aiguë culminant à $20logQ = 40$ dB.

**Commentaire du correcteur.** La question dit « déterminer numériquement » : elle exige donc
une lecture graphique, avec le relevé explicite des deux repères ( $100$ en ordonnée sur la figure 6,
$+40$ dB et $f_{0} = 10$ Hz sur la figure 7). Deux prudences. D'abord $H_{max} = Q$ n'est vrai qu'à l'ordre
$1/Q^{2}$ près : le préciser évite d'annoncer une précision imaginaire. Ensuite, $\alpha$ ne peut être estimé
qu'en important $k = 50,0$ N $\cdot m^{-1}$ de la partie I.1, ce qu'il faut dire — c'est une initiative, et l'énoncé
demande explicitement de signaler et d'expliquer les initiatives prises. Contrôle d'homogénéité final :
$[\alpha] = [k]/([\Omega][1]) = N \cdot m^{-1} \cdot s = kg \cdot s^{-1}$, cohérent avec une force de frottement fluide $\alpha v$.

**I.3 — Température de l'atmosphère**

**Q22.a**

**Rédaction.** Le second principe s'écrit $dS = \delta S_{échangé}+\delta S_{créé}$ avec $\delta S_{échangé} = \delta Q/T_{surface}$. Pour
une transformation adiabatique $\delta Q = 0$, et pour une transformation réversible $\delta S_{créé} = 0$ :

$dS = 0$ : la transformation est isentropique, $S = cte$

$\square$

**Commentaire du correcteur.** Il faut les deux hypothèses et les deux termes : une transformation adiabatique seule ne donne que $dS = \delta S_{créé} \geqslant 0$, et une transformation réversible seule ne donne
que $dS = \delta Q/T$. C'est la conjonction qui donne l'isentropique. Le mot « isentropique » lui-même
est attendu.

**Q22.b**

**Rédaction.** Pour $n$ moles de gaz parfait, l'équation d'état $PV = nRT$ donne $\frac{P}{T} = \frac{nR}{V}$. En

reportant dans l'expression fournie et en écrivant $dS = 0$ :

$0 = \frac{nR}{\gamma - 1} \frac{dT}{T} + \frac{P}{T}dV = \frac{nR}{\gamma - 1} \frac{dT}{T} + nR\frac{dV}{V}.$

On divise par $\frac{nR}{\gamma - 1} /= 0$ :

$\frac{dT}{T} + (\gamma - 1)\frac{dV}{V} = 0$

$\square$

**Commentaire du correcteur.** La seule étape est l'usage de l'équation d'état pour éliminer
$P$ : elle doit être écrite. Le facteur $(\gamma - 1)$ apparaît en divisant par le coefficient de $dT/T$ ; l'oublier
conduit à une loi de Laplace fausse à la question suivante.

**Q22.c**

**Rédaction.** $T$ et $V$ restent strictement positifs, les logarithmes sont donc définis. En intégrant
l'équation précédente entre un état initial et un état courant :

$lnT + (\gamma - 1)lnV = cte =\Rightarrow T V^{\gamma-1} = cte$

C'est l'une des trois formes de la loi de Laplace, valable pour un gaz parfait de $\gamma$ constant subissant
une transformation adiabatique réversible. $\square$

**Commentaire du correcteur.** Le nom est explicitement demandé : « loi de Laplace ». Il
faut aussi rappeler ses conditions de validité (gaz parfait, $\gamma$ constant, transformation adiabatique
et réversible); c'est le genre de précision que les énoncés attendent quand ils demandent « préciser
sous quel nom est connue cette loi ».

**Q23.a**

**Rédaction.** Par analogie terme à terme avec le gaz parfait, où $\frac{nR}{\gamma - 1} = C_{V}$ est la capacité

thermique à volume constant, $C_{\ell}$ est la capacité thermique du ressort à longueur constante : à $\ell$ fixé,
$d\ell = 0$ donc $dS = C_{\ell}\frac{dT}{T}$ et, pour une évolution réversible, $\delta Q = TdS = C_{\ell}dT$. $C_{\ell}$ est donc l'énergie

qu'il faut fournir au ressort maintenu à longueur constante pour élever sa température de $1$ K; elle
s'exprime en J $\cdot K^{-1}$ et est positive. $\square$

**Commentaire du correcteur.** L'analogie doit être explicitée : le couple $(P,V )$ du gaz est
remplacé par le couple $(-F,\ell)$ du ressort, et $C_{V}$ par $C_{\ell}$. Répondre « c'est une capacité thermique
» sans préciser « à longueur constante » perd tout le sens de la question — c'est exactement la
distinction $C_{V} /C_{P}$ transposée.

**Q23.b**

**Rédaction.** L'évolution est isentropique : $dS = 0$ à chaque instant, donc

$C_{\ell}\frac{dT}{T} + D(\ell - \ell_{o})d\ell = 0.$

$C_{\ell}$ étant indépendante de $T$, on intègre entre l'état initial $(T_{i},\ell_{i})$ et l'état final $(T_{f},\ell_{f})$ :

$C_{\ell} ln \frac{T_{f}}{T_{i}} + D \bigl[\frac{(\ell - \ell_{o})}{2}^{2}\bigr]_{\ell_{i}}^{\ell_{f}} = 0 =\Rightarrow ln \frac{T_{f}}{T_{i}} = -\frac{D}{2C_{\ell}} \bigl[(\ell_{f} - \ell_{o})^{2} - (\ell_{i} - \ell_{o})^{2}\bigr],$

d'où $\bigl( \bigr)$
$T_{f} = T_{i} exp -\frac{D}{2C_{\ell}} \bigl[(\ell_{f} - \ell_{o})^{2} - (\ell_{i} - \ell_{o})^{2}\bigr]$

( $\ell_{o}$, longueur à vide, est une constante caractéristique du ressort; elle figure dans l'expression donnée
de $dS$ et ne peut donc pas disparaître du résultat.)
lc'oehxépCrooesnnattnratôvleeescdte $k$ n $($ cé $T$ ogh$)$ aét $=$ riefn $k$ ecte$-$. $T$ S $D_{f}$ i $T<$ l'o:n $Te_{i}$ ént:irreuefnrloeéidrteiirssessaomnrettn,atlue-adrdeeislaàsboadrtteiqsseuaerpaoriésdviittei.rosnibilneitrieaflreo(i $\vert$ d $\ell i^{f}$ t $-$ le $\ell^{o}$ r $\vert$ es $>$ so $\vert$ r $\ell t^{i}$.$-$ C $\ell'^{o}$ e $\vert$ s $\square$)t,

$o$
**Commentaire du correcteur.** L'intégration de $D(\ell - \ell_{o})d\ell$ donne $\frac{D}{2}(\ell - \ell_{o})^{2}$ et non $D\ell^{2}/2$ :
c'est la faute de calcul la plus probable. Le contrôle du sens de variation de $T$ (l'étirement refroidit)
est une garantie peu coûteuse, et il prépare le protocole de la question suivante.

**Q23.c**

**Stratégie.** Le résultat précédent relie deux températures à deux longueurs, mais ne donne pas
$T$ seule : il faut une seconde relation. La dépendance $k(T) = k_{o} -DT$ en fournit une, et $k$ se mesure
sans thermomètre — par la période d'oscillation d'une masse connue, exactement comme en partie
I.1, au chronomètre.
**Rédaction.** Protocole proposé.
1. Laisser le ressort, de longueur $\ell_{i}$, s'équilibrer thermiquement avec l'atmosphère : sa température
est alors $T_{i} = T_{atm}$, l'inconnue cherchée. $\sqrt{m/k_{i}}$
2. Y accrocher une masse connue $m$ et mesurer au chronomètre la période $T^{(1)} = 2\pi$ de $N$
oscillations : on en tire $k_{i} = k(T_{i}) = 4\pi^{2}mN^{2}/t_{N}^{2}$.
3. Étirer le ressort de $\ell_{i}$ à $\ell_{f}$ rapidement (pour que la transformation soit adiabatique : pas le temps
d'échanger de la chaleur avec l'atmosphère) mais en douceur (pour qu'elle reste quasi statique et
réversible). L'évolution est alors isentropique et la question précédente s'applique.
4. Mesurer aussitôt la nouvelle raideur $k_{f} = k(T_{f})$ par la même méthode chronométrique.
Exploitation. En notant $\Delta = \frac{D}{2C_{\ell}} \bigl[(\ell_{f} - \ell_{o})^{2} - (\ell_{i} - \ell_{o})^{2}\bigr]$ (calculable à partir des seules longueurs

mesurées, $D$, $C_{\ell}$ et $\ell_{o}$ étant supposés étalonnés), on a $T_{f} = T_{i}e^{-\Delta}$. Or $k = k_{o} - DT$, donc

$k_{f} - k_{i} = -D(T_{f} - T_{i}) = D T_{i} \bigl(1 - e^{-\Delta}\bigr) =\Rightarrow T_{atm} = T_{i} = \frac{k_{f} - k_{i}}{D(1 - e^{-\Delta})}$

La constante inconnue $k_{o}$ s'élimine d'elle-même : la mesure ne demande que $D$, $C_{\ell}$, $\ell_{o}$, une masse
étalon, une règle et un chronomètre — c'est-à-dire exactement l'équipement de Major Tom. Si l'on
connaît en outre $k_{o}$, une seule mesure suffit : $T = (k_{o} - k)/D$. $\square$

**Commentaire du correcteur.** La question est ouverte, mais deux éléments sont attendus.
(i) Justifier que la transformation réalisée est bien celle de la question précédente : rapide $\Rightarrow$ adiabatique, douce $\Rightarrow$ quasi statique et réversible. Ce couple d'exigences contradictoires en apparence est
le cœur physique du protocole. (ii) Dire par quel instrument on accède à la grandeur intermédiaire :
répondre « on mesure $k$ » sans dire comment ne propose aucun protocole. Une réponse qui n'utilise
pas le résultat de la Q23.b répond à côté de la consigne (« compte tenu du résultat précédent »).
## Partie II — Interaction lumière-matière

**II.1 — Modèle de l'électron élastiquement lié et propagation du rayonnement**

**Q24**

**Rédaction.** Le noyau est au minimum $1836$ fois plus massif que l'électron (rapport $m_{proton}/m_{e}$),
et davantage encore pour un noyau à plusieurs nucléons. Soumis à des forces de même intensité
(les forces électrostatiques internes sont opposées deux à deux, la force du champ électrique est
proportionnelle à la charge), il subit une accélération $a = F/M$ plus petite d'au moins trois ordres
de grandeur. Son déplacement est donc négligeable devant celui de l'électron : on le considère fixe,
et le référentiel lié au noyau (ou au centre de la « soupe » positive) est assimilé à un référentiel
galiléen. $\square$

**Commentaire du correcteur.** L'argument doit être quantitatif : c'est le rapport des masses
(donc des accélérations à force donnée) qui le porte, pas une impression de lourdeur. Donner l'ordre
de grandeur $10^{3}$ à $10^{5}$ suffit.

**Q25.a**

**Rédaction.** Invariances. La distribution (boule de centre $O$, chargée uniformément en volume)
est invariante par toute rotation autour de $O$ : en coordonnées sphériques de centre $O$, le champ ne
dépend donc ni de $\theta$ ni de $\varphi$, mais seulement de $r$.
Symétries. Tout plan contenant $O$ et $M$ est un plan de symétrie de la distribution de charges.
Le champ électrique, vecteur vrai (polaire), appartient à tout plan de symétrie passant par le point
considéré : $E\vec(M)$ appartient donc à l'intersection de tous ces plans, qui est la droite $(OM)$. D'où

$E\vec(M) = E(r)\vec{u}_{r}$

$\square$

**Commentaire du correcteur.** Les deux arguments sont distincts et tous deux nécessaires : les
invariances donnent la dépendance ( $r$ seul), les symétries donnent la direction ( $\vec{u}_{r}$). Une copie qui
invoque « la symétrie sphérique » en bloc répond à la question posée sans la traiter — or l'énoncé
demande précisément de justifier « la dépendance et la direction ».

**Q25.b**

**Rédaction.** Appliquons le théorème de Gauss à la sphère $\Sigma$ de centre $O$ et de rayon $r < R_{o}$,
fermée et orientée vers l'extérieur. Compte tenu de la forme du champ, $E\vec \cdot dS\vec = E(r)dS$ et $E(r)$ est
constant sur $\Sigma$ :
$\int_{\Sigma}\int_{fermée} E\vec \cdot dS\vec = E(r)4\pi r^{2} = \frac{Q_{int}}{\epsilon_{o}}.$

La charge est uniformément répartie en volume, donc la charge intérieure à $\Sigma$ est proportionnelle au
$\frac{4}{3}$
volume : $Q_{int} = Q_{o}\frac{\pi r^{3}}{\pi R^{3}} = Q_{o}\frac{r^{3}}{R^{3}}$. Il vient
$\frac{4}{3} o o$

$E\vec(M) = \frac{Q_{o}}{4\pi\epsilon_{o}R^{3}} r \vec{u}_{r} (r < R_{o})$

$o$

Le champ croît linéairement de $0$ au centre à $Q_{o}/(4\pi\epsilon_{o}R_{o}^{2})$ au bord, où il se raccorde continûment
au champ extérieur $Q_{o}/(4\pi\epsilon_{o}r^{2})$. $\square$

$E(r)$

$\frac{Q_{o}}{4\pi\epsilon_{o}R^{2}}$

$o$

$\propto r 2$
$\propto 1/r$

$r$
$R_{o}$

**Figure 6** – Champ créé par la boule uniformément chargée du modèle de Thomson : croissance
linéaire à l'intérieur (c'est elle qui donne une force de rappel harmonique), décroissance en $1/r^{2}$ à
l'extérieur, raccordement continu en $r = R_{o}$.

**Commentaire du correcteur.** Le piège classique est d'écrire $Q_{int} = Q_{o}$ : à l'intérieur d'une
distribution volumique, seule la charge contenue dans la surface de Gauss compte, d'où le facteur
$(r/R_{o})^{3}$. C'est ce facteur qui rend le champ proportionnel à $r$, donc la force harmonique — sans lui,
tout le modèle de l'électron élastiquement lié s'effondre.

**Q25.c**

**Rédaction.** L'électron, de charge $q_{e} = -e$ ( $e > 0$), placé à la distance $r$ du centre à l'intérieur
de la boule positive, subit la force électrostatique

$f\vec = q_{e}E\vec = -e \frac{Q_{o}}{4\pi\epsilon_{o}R^{3}}_{o} r \vec{u}_{r} = -\frac{eQ_{o}}{4\pi\epsilon_{o}R^{3}}_{o} -O-M\rightarrow,$

puisque $-O-M\rightarrow = r\vec{u}_{r}$. C'est exactement la forme $f\vec_{r} = -\kappa-O-M\rightarrow$ postulée par l'énoncé, avec

$\kappa = \frac{eQ_{o}}{4\pi\epsilon_{o}R^{3}} > 0$

$o$

Interprétation. La force de rappel modélise donc l'attraction électrostatique exercée sur l'électron par
la « soupe » de charges positives uniformément répartie dans laquelle il baigne. C'est la répartition
volumique uniforme qui rend cette force proportionnelle au déplacement : l'atome se comporte comme
un ressort de raideur $\kappa$, d'où le nom d'« électron élastiquement lié ». $\square$

**Commentaire du correcteur.** La question comporte deux demandes (« identifier » et « préciser
l'expression ») : il faut nommer l'interaction, pas seulement calculer $\kappa$. Le signe est essentiel : $q_{e} < 0$
et $E\vec$ centrifuge donnent une force centripète, donc un rappel — si l'on oublie le signe de la charge,
on obtient une force répulsive et un $\kappa$ négatif, incompatible avec un oscillateur.

**Q26**

**Rédaction.** Comparaison terme à terme avec les équations de Maxwell dans le vide :
— $div E\vec = 0$ au lieu de $\rho/\epsilon_{o}$ : le milieu est isolant et globalement neutre, il n'y a pas de charge
libre ;
— $div B\vec = 0$ : inchangée (le flux magnétique est toujours conservatif);
—— $-r-r\rightarrow\rightarrow oottBE\vec\vec ==-\mu\partial_{o}B\epsilon\vec_{o}/\epsilon\partial_{r}t\partial E$: $\vec$ i$/$ n $\partial$ c $t$ haanugéleieu(Mdaexw $\mu_{o}$ e $\vec{\jmath}$ ll- $+$ Fa $\mu r_{o}$ a $\epsilon d_{o}$ a $\partial$ y $E\vec$ n$/$ e $\partial$ f $t$ ai:tipl ans'yinaterpvaesnidrelecomuirlaienut)l;ibre, et la seule

modification est la substitution $\epsilon_{o} \rightarrow \epsilon_{o}\epsilon_{r}$.
Seule Maxwell-Ampère change : $\epsilon_{o} -\rightarrow \epsilon_{o}\epsilon_{r}$

Toute la réponse du milieu (charges et courants de polarisation créés par le déplacement des électrons
liés) est ainsi codée dans la seule constante $\epsilon_{r}$ : formellement, on retrouve les équations du vide
avec $c \rightarrow c/\surd^{\frac{en}{\epsilon_{r}}}$. $\square$

**Commentaire du correcteur.** La réponse attendue n'est pas la liste des quatre équations
mais l'identification de ce qui change et pourquoi. Le point conceptuel : les charges et courants de
polarisation ne disparaissent pas, ils sont cachés dans $\epsilon_{r}$ — c'est le sens même d'une description
macroscopique du diélectrique.

**Q27**

**Rédaction.** La phase est $\omega t - kz$ : les plans d'onde se déplacent selon $+\vec{u}_{z}$ (Q15.a). Donc :

propagation selon $+ \vec{u}_{z} , \vec k = k \vec{u}_{z} ,$ polarisation rectiligne selon $\vec{u}_{x}$

Le champ $E\vec$ garde une direction fixe $\vec{u}_{x}$ au cours du temps, d'amplitude sinusoïdale : c'est la définition
d'une polarisation rectiligne. $\square$

**Commentaire du correcteur.** Les trois éléments demandés (direction de propagation, vecteur
d'onde, direction de polarisation) doivent être donnés séparément : $\vec k$ est un vecteur, $k\vec{u}_{z}$, et non le
scalaire $k$.

**Q28**

trad **R** ui **é** t **d** p **a** a **c** r **t**$-$ **io** $i$ **n** $\vec k$**.**, dPoonucr $d$ u $i$ n $v$ e $E\vec$ on $=$ de$-$ p $i\vec k$ la $\cdot$ n $E\vec$ e.pLr'oégqrueasstiivoenmdeonMoacxhwroemll-aGtiaquusesednan $es^{i(\omega}$ l $e^{t-}m^{\vec k\vec{\cdot r}}$ i $l^{)}$ i,eul'osp'éécrraitte $d$ u $i$ r $v-gE\vec-ra\rightarrow=d$ s $0$ e,

d'où
$-i\vec k \cdot E\vec = 0 =\Rightarrow \vec k \cdot E\vec = 0 ,$ soit $E_{z} = 0$

Le champ électrique n'a pas de composante selon la direction de propagation $\vec{u}_{z}$ : il est transverse.
C'est bien le cas de l'expression proposée, portée par $\vec{u}_{x}$. $\square$

**Commentaire du correcteur.** Il ne suffit pas de constater que le champ donné est selon $\vec{u}_{x}$ :
cela ne démontre rien, c'est une donnée. La démonstration part de Maxwell-Gauss et de la structure
d'onde plane. Attention à la traduction $-\rightarrow\nabla \rightarrow -i\vec k$ (signe $-$ car la phase contient $-\vec k \cdot \vec{r}$).

**Q29**
$-i\omega$ **R** $B\vec$ **é**, **d** d **a**'o **c** ù **tion.** Maxwell-Faraday, $-r\rightarrow otE\vec = -\partial B\vec/\partial t$, se traduit pour une onde plane par $-i\vec k \wedge E\vec =$

$\vec i_{(\omega t-kz)}$
$B\vec = \frac{k \wedge E\vec}{\omega} = \frac{k}{\omega}E_{o}e \vec{u}_{y}$

(en utilisant $\vec{u}_{z} \wedge\vec{u}_{x} = \vec{u}_{y}$). Le produit vectoriel impose $\frac{B\vec}{ta} \perp \vec k$, donc $\vec k\cdot B\vec = 0$ : le champ magnétique
est lui aussi transverse (on retrouve directement ce résul t par Maxwell-flux, $div B\vec = 0 \Rightarrow \vec k\cdot B\vec = 0$).
Le trièdre $(E\vec,B\vec,\vec k)$ est direct. $\square$

$E\vec \Vert \vec{u}_{x} \vec$
$E = E_{o} cos(\omega t - kz)\vec{u}_{x}$

$\vec k = k\vec{u}_{z}$

$B\vec \Vert \vec{u}_{y}$

**Figure 7** – Structure de l'onde plane progressive monochromatique polarisée rectilignement : $E\vec$,
$B\vec$ et $\vec k$ forment un trièdre direct, $E\vec$ et $B\vec$ sont tous deux orthogonaux à la direction de propagation
(onde transverse).

**Commentaire du correcteur.** Deux exigences : la relation de structure doit être établie (par
Maxwell-Faraday), pas récitée, et la transversalité de $B\vec$ doit être justifiée — le produit vectoriel
suffit, mais il faut le dire. Noter que $k$ deviendra complexe en II.2 : la relation $B\vec = \vec k \wedge E\vec/\omega$ reste
alors valable, ce qui servira en Q40.

**Q30**

**Rédaction.** Comparons les intensités des deux termes de la force de Lorentz. Avec $\Vert B\vec\Vert =$
$\frac{k}{\omega}\Vert E\vec\Vert = \Vert\frac{E\vec}{v_{\varphi}}\Vert$ (Q29, $v_{\varphi} = \omega/k$ étant la vitesse de phase dans le milieu) :

$\frac{\Vert q_{e}\vec v \wedge B\vec\Vert}{\Vert q_{e}E\vec\Vert} \leqslant \frac{vB}{E} = \frac{v}{v_{\varphi}}.$

La force magnétique est donc négligeable si et seulement si

$v \ll v_{\varphi} \simeq c$

c'est-à-dire si la vitesse de l'électron reste très petite devant la vitesse de propagation de l'onde (dans
un milieu peu dense $\epsilon_{r} \simeq 1$ et $v_{\varphi} \simeq c$) : il faut que le mouvement de l'électron soit non relativiste,
ce qui suppose une amplitude $E_{o}$ pas trop grande (rayonnement d'intensité modérée). $\square$

**Commentaire du correcteur.** La clé est d'utiliser la relation de structure de la Q29 pour
éliminer $B$ : sans elle, on compare deux grandeurs sans lien et la condition reste vide. Le majorant
$\Vert\vec{v} \wedge B\vec\Vert \leqslant vB$ suffit, inutile de discuter l'angle.

**Q31**

**Rédaction.** L'ordre de grandeur de la taille d'un atome est $d \sim 10^{-10}$ m ( $0,1$ nm, soit l'ordre
du rayon de Bohr $a_{0} = 53$ pm; un diamètre atomique vaut typiquement $0,1$ à $0,3$ nm).
Pour $\lambda = 200$ nm $= 2 \cdot 10^{-7}$ m, la variation de phase du champ d'un bout à l'autre de l'atome
vaut
$\vert\Delta\varphi\vert = k d = \frac{2\pi d}{\lambda} = \frac{2\pi \times 10^{-10}}{2 \cdot 10^{-7}} = \pi \cdot 10^{-3} \simeq 3 \cdot 10^{-3} rad \ll 1.$

Le champ garde donc une phase — et une amplitude — quasiment identiques sur toute l'étendue de
l'atome :

$d/\lambda \sim 5 \cdot 10^{-4} \ll 1 =\Rightarrow E\vec(\vec{r},t) \simeq E\vec(\vec0,t) = E_{o}e^{i\omega t}\vec{u}_{x}$ à l'échelle de l'atome

C'est l'approximation dipolaire électrique, qui justifie d'écrire l'équation du mouvement de l'électron
avec un champ ne dépendant que du temps. $\square$

**Commentaire du correcteur.** « Montrer que » : il faut le rapport numérique, pas l'affirmation.
Le calcul se fait de tête ( $2\pi \cdot 10^{-10}/2 \cdot 10^{-7}$), sans calculatrice. Bien voir que c'est la comparaison
$d \ll \lambda$ qui compte, et énoncer la conséquence (le champ ne dépend plus que de $t$ dans l'équation du
mouvement) : c'est elle qui sera utilisée en Q32.

**Q32**

rfléufiéd **R** reen **é**$-$ t **d** i $\alpha$ **a** el $\vec\dot{r}$ **c**, **t** d **i** eu **o** t **n** nla**.** oyLfao'urécleescudtprepoLonso,érdegenatmlzilaé $q$ ses $($ ne $E\vec$ ( $m$ Q $+$ 2 $\vec{v}$ e4t $\wedge$),d $B\vec$ iel$)$ sc $\simeq$ uhba$-$ irtg $e$ e: $E\vec$ l $q$ a $(^{e}$ lfa $=$ orpc$-$ aer $e$ td,ieeemrsataprgpenpeélétr$-$ iéq $\kappa$ up $\vec{r}$ ea,relsa $\vec{r}$ t $($ fn $t$ o$)$ érgc $=$ eligd$-O$ e$-$ ea $M\rightarrow$ bfrl.oetDdte'aamnpsernèlest

$e$
la Q30, et $E\vec$ est uniforme à l'échelle de l'atome d'après la Q31). Le principe fondamental de la
dynamique s'écrit alors
$m \frac{d^{2}\vec r}{dt^{2}} + \alpha \frac{d\vec r}{dt} + \kappa\vec{r} = -eE_{o}e^{i\omega t} \vec{u}_{x}$

C'est l'équation d'un oscillateur harmonique amorti soumis à une excitation sinusoïdale : le poids
de l'électron ( $\sim 10^{-29}$ N) est négligeable devant la force électrique et n'est pas écrit. $\square$

**Commentaire du correcteur.** Il faut citer les deux approximations utilisées (Q30 pour la
force magnétique, Q31 pour l'uniformité du champ) : ce sont elles qui rendent l'équation linéaire à
coefficients constants et donc soluble. Le signe de la charge est encore le point sensible : le second
membre est $-eE_{o}$, pas $+eE_{o}$.

**Q33**

**Rédaction.** En régime sinusoïdal forcé, on cherche $\vec{r}$ oscillant à la pulsation $\omega$ : $\vec\dot{r} = i\omega\vec{r}$ et
$\vec\ddot{r} = -\omega^{2}\vec{r}$. L'équation de la Q32 devient

$\bigl(-m\omega^{2} + i\alpha\omega + \kappa\bigr)\vec{r} = -eE\vec,$

soit, après division par $m /= 0$,
$\Bigl(\frac{\kappa}{m} - \omega^{2} + i\frac{\alpha}{m}\omega\Bigr)\vec{r} = -\frac{e}{m}E\vec.$

Par identification avec la forme imposée $\vec{r} = \frac{-e/m}{\omega^{2} - \omega^{2} + i\omega\omega_{o}/Q}E\vec$ :

$o$
$\frac{\kappa}{m} = \omega_{o}^{2}$ et $\frac{\alpha}{m} = \frac{\omega_{o}}{Q},$

d'où
$\sqrt{m\kappa}\surd$
$\omega_{o} = \frac{\kappa}{m} , Q = \frac{m\omega_{o}}{\alpha} =$
$\alpha$

Le déplacement est en phase avec le champ à basse pulsation, en opposition de phase à haute
pulsation, et en quadrature à la résonance $\omega = \omega_{o}$ : c'est cette quadrature qui produira l'absorption.
$\square$

**Commentaire du correcteur.** Structurellement, c'est la même identification qu'en Q17 : oscil-
$\surd$
pslaiuotiensu,lr $[$' $\alpha$ iad$]$ me $=$ notriktfiigc $\cdot\rightarrow$ as $t_{-}i_{1}$ o $(\omega$ n $e^{o}$,t$,$ p $[Q\surd$ a$)$ s $m$,da $\kappa$ ev$]$ ed $=$ cev $Q\surd$ in $=k$ er $g$ l $\cdot$ e $mN$ r $\kappa$ é $\cdot$ s$/m$ u $\alpha l_{-}$ t$._{1}$ aLt $=$ e. V«kégmr $\cdot$ iso $fi_{-}$ n $c_{1}$ ta.rte $\checkmark$ ironqude'h»omimopgoésneéidt'éécurtiirlee l:'é $Q$ queasttiosnancsomdipmleexne-

**II.2 — Solution des équations de Maxwell et aspect énergétique**

**Q34**

**Rédaction.** Pour l'onde plane $E\vec = E_{o}e^{i(\omega t-kz)}\vec{u}_{x}$, on a $\Delta E\vec = \frac{\partial^{2}}{\partial}\frac{E\vec}{z^{2}} = (-ik)^{2}E\vec = -k^{2}E\vec$ et

$\frac{\partial^{2}}{\partial}\frac{E\vec}{t^{2}} = -\omega^{2}E\vec$. L'équation de propagation donnée devient

$-k^{2}E\vec = \frac{\epsilon_{r}}{c^{2}}(-\omega^{2})E\vec =\Rightarrow k^{2} = \epsilon_{r} \frac{\omega^{2}}{c^{2}}$

$\square$
**Commentaire du correcteur.** Il faut simplifier par $E\vec /= \vec0$ et noter que $\epsilon_{r}$ est complexe : $k^{2}$
l'est donc aussi, et $k$ ne peut plus être réel. C'est toute la suite de la partie qui en découle.

**Q35**

**Rédaction.** Avec $k = k_{1} - ik_{2}$ et $\epsilon_{r} = \epsilon_{1} - i\epsilon_{2}$ ( $k_{1},k_{2},\epsilon_{1},\epsilon_{2}$ réels) :

$k^{2} = (k_{1} - ik_{2})^{2} = k_{1}^{2} - k_{2}^{2} - 2ik_{1}k_{2}, \epsilon_{r}\frac{\omega^{2}}{c^{2}} = \frac{\omega^{2}}{c^{2}}\epsilon_{1} - i\frac{\omega^{2}}{c^{2}}\epsilon_{2}.$

Deux nombres complexes sont égaux si et seulement si leurs parties réelles et imaginaires le sont;
en identifiant :
$k_{1}^{2} - k_{2}^{2} = \frac{\omega^{2}}{c^{2}} \epsilon_{1}(\omega)$ et $2k_{1}k_{2} = \frac{\omega^{2}}{c^{2}} \epsilon_{2}(\omega)$

Comme $\epsilon_{2} > 0$ (l'énoncé précise que $\epsilon_{1}$ et $\epsilon_{2}$ sont positifs), $k_{1}$ et $k_{2}$ sont de même signe : en choisissant
$k_{1} > 0$ (propagation vers les $z$ croissants), on a $k_{2} > 0$, donc une onde atténuée — cohérent avec
l'écriture $k = k_{1} - ik_{2}$ adoptée par l'énoncé. $\square$

**Commentaire du correcteur.** L'identification partie réelle / partie imaginaire n'est licite que
parce que les quatre grandeurs sont réelles : le dire une fois est une exigence de rigueur, pas une
coquetterie. La discussion du signe de $k_{2}$ (deuxième relation $+\epsilon_{2} > 0$) est ce qui garantit qu'on
décrit une atténuation et non une amplification.

**Q36**

**Rédaction.** Avec $k = k_{1} - ik_{2}$, l'exposant devient

$i(\omega t - kz) = i(\omega t - k_{1}z) - k_{2}z,$

donc $E\vec = E_{o}e^{-k2z}e^{i(\omega t-k1z)}\vec{u}_{x}$. En prenant la partie réelle ( $E_{o} \in \mathbb{R}$) :

$E\vec(z,t) = E_{o} e^{-k2(\omega)z} cos(\omega t - k_{1}(\omega)z) \vec{u}_{x}$

L'onde se propage à la vitesse $\omega/k_{1}$ selon $+\vec{u}_{z}$ en s'atténuant exponentiellement. $\square$

**Commentaire du correcteur.** Le signe de l'exponentielle décide de tout : avec la convention
$k = k_{1} - ik_{2}$ de l'énoncé et $k_{2} > 0$, on obtient bien $e^{-k2z}$, décroissant. Une copie qui aboutit à
$e^{+k2z}$ a interverti la convention et doit s'en apercevoir : une onde qui grandit en traversant un milieu
absorbant est physiquement impossible.

**Q37**

**Rédaction.** L'amplitude du champ électrique est $E_{o}e^{-z/\delta}$ avec $\delta = 1/k_{2}$ :

$\delta = \frac{1}{k_{2}}$ : distance caractéristique d'atténuation de l'onde dans le milieu

Sur une distance $\delta$, l'amplitude du champ est divisée par $e \simeq 2,7$; l'énergie, proportionnelle au
carré de l'amplitude, est atténuée deux fois plus vite (sur $\delta/2$). Au-delà de quelques $\delta$, l'onde est
pratiquement éteinte : le milieu est opaque. $\square$

**Commentaire du correcteur.** Distinguer l'atténuation de l'amplitude (en $\delta$) de celle de l'intensité (en $\delta/2$) est le point de précision de la question — et il resservira en Q40 et Q41, où
l'exponentielle porte $2k_{2}$.

**Q38**

**Stratégie.** « Peu absorbant » signifie $\epsilon_{2} \ll \epsilon_{1}$, donc $k_{2} \ll k_{1}$ : on néglige $k_{2}^{2}$ devant $k_{1}^{2}$ dans la
première relation de la Q35, puis on reporte dans la seconde.
**Rédaction.** Si le milieu est peu absorbant, $\epsilon_{2} \ll \epsilon_{1}$ et, d'après la Q35, $k_{2} \ll k_{1}$. La première
relation devient alors $k_{1}^{2} \bigl(1 - k_{2}^{2}/k_{1}^{2}\bigr) \simeq k_{1}^{2} = \frac{\omega^{2}}{c^{2}}\epsilon_{1}$, d'où $k_{1} \simeq \frac{\omega}{c}\sqrt{\epsilon_{1}}$ (racine positive). En reportant

dans $2k_{1}k_{2} = \frac{\omega^{2}}{c^{2}}\epsilon_{2}$ :

$2 2$
$k_{2} = \frac{\omega \epsilon_{2}}{2c^{2}k_{1}} = \frac{\omega \epsilon_{2}}{2c^{2}} \cdot \frac{c}{\omega}\sqrt{\epsilon_{1}}.$

Finalement
$k_{1}(\omega) \simeq \frac{\omega}{c} , k_{2}(\omega) \simeq \frac{\omega}{c} \frac{\epsilon}{2\surd}_{\frac{2(\omega)}{\epsilon_{1}(\omega)}}$
$\sqrt{\epsilon_{1}(\omega)}$

On vérifie la cohérence de l'hypothèse : $k_{2}/k_{1} = \epsilon_{2}/(2\epsilon_{1}) \ll 1$. $\square$

**Commentaire du correcteur.** L'hypothèse « peu absorbant » doit être traduite en inégalité
sur les $\epsilon$ avant d'être utilisée sur les $k$, et le raisonnement doit se refermer par la vérification a
posteriori $k_{2} \ll k_{1}$ : sans elle, l'approximation est postulée, pas justifiée. C'est un raisonnement
d'auto-cohérence classique en physique des ondes.

**Q39**

**Rédaction.** Définition. La vitesse de phase est la vitesse de déplacement des surfaces d'égale
phase de l'onde. La phase de l'onde réelle (Q36) est $\omega t - k_{1}z$ ; elle est constante le long de $z =$
$(\omega t - \varphi_{0})/k_{1}$, d'où
$v_{\varphi} = \frac{dz}{dt} = \frac{\omega}{k_{1}(\omega)} =\Rightarrow v_{\varphi} = \frac{c}{\epsilon_{1}(\omega)}$
$\surd$

Dispersion. $\epsilon_{1}$ dépend de $\omega$ (l'expression donnée de $\epsilon_{r}$ le montre explicitement, avec sa résonance en
$\omega = \omega_{o}$), donc $v_{\varphi}$ dépend de $\omega$ :
le milieu est dispersif
Une impulsion lumineuse, superposition de composantes de pulsations différentes, s'y déforme. $\square$

**Commentaire du correcteur.** La question demande la définition : une réponse qui écrit $v_{\varphi} =$
$\omega/k_{1}$ sans dire ce que c'est ne répond qu'à moitié. Le critère de dispersion porte sur la dépendance
de $v_{\varphi}$ en $\omega$ (équivalente à la non-linéarité de la relation $k_{1}(\omega)$), pas sur l'existence d'une absorption.

**Q40**

**Stratégie.** Le vecteur de Poynting est quadratique en champ : on ne peut pas le calculer en
prenant le produit des grandeurs complexes. On utilise la formule de la valeur moyenne $\langle\Pi\vec \rangle =$
$\frac{1}{2\mu o}Re\Bigl(E\vec \wedge B\vec^{\ast}\Bigr)$, avec la relation de structure de la Q29 étendue à $k$ complexe.

**Rédaction.** D'après la Q29, valable pour $k$ complexe,

$B\vec = \frac{k}{\omega} E_{o} e^{-k2z} e^{i(\omega t-k1z)} \vec{u}_{y}, k = k_{1} - ik_{2}.$

Le vecteur de Poynting réel est $\Pi\vec = \frac{E\vec \wedge B\vec}{\mu_{o}}$ ; sa valeur moyenne temporelle, pour deux grandeurs

sinusoïdales de même pulsation, vaut

$\langle\Pi\vec \rangle = \frac{1}{2\mu_{o}}Re\Bigl(E\vec \wedge B\vec^{\ast}\Bigr).$

Or
$E\vec \wedge B\vec^{\ast} = E_{o}e^{-k2z}e^{i(\omega t-k1z)} \frac{k^{\ast}}{\omega}E_{o}e^{-k2z}e^{-i(\omega t-k1z)} \vec{u}_{x} \wedge \vec{u}_{y} = \frac{k_{1} + ik_{2}}{\omega} E_{o}^{2} e^{-2k2z} \vec{u}_{z},$

$\{ =\}_{\vec{u}}\{_{z} \}$

dont la partie réelle est $\frac{k_{1}}{\omega}E_{o}^{2}e^{-2k2z}\vec{u}_{z}$. Donc

$2 -2k (\omega)z$
$\langle\Pi\vec \rangle = \frac{k_{1}(\omega)E_{o}}{2\mu_{o} \omega} e 2 \vec{u}_{z}$

Le flux d'énergie se propage selon $+\vec{u}_{z}$ et décroît sur la distance caractéristique $1/(2k_{2}) = \delta/2$ :
l'énergie est absorbée deux fois plus vite que l'amplitude ne décroît, conformément à la Q37. $\square$

**Commentaire du correcteur.** Trois fautes possibles, toutes rédhibitoires. (i) Multiplier les
grandeurs complexes sans conj $u_{\ast}$ gaison : $\Pi\vec$ est quadratique, la notation complexe ne s'y applique
qu'avec la formule en $\frac{1}{2}Re(_{\frac{E\vec}{li}}\wedge_{\frac{B\vec}{u d}})$. (ii) Oublier que $k$ est complexe et écrire $k/\omega$ au lieu de $Re(k^{\ast})/\omega =$
$k_{1}/\omega$. (iii) Écrire $e^{-k2z}$ au e e $e^{-2k2z}$ : c'est le produit de deux amplitudes. Le facteur $\frac{1}{2}$ vient de
la moyenne de $cos^{2}$.

**Q41**

**Rédaction.** D'après la Q40, la norme de $\langle\Pi\vec \rangle$ ne dépend de $z$ que par le facteur $e^{-2k2z}$ ; à $\omega$ fixée,

$\frac{\Vert\langle\Pi\vec \rangle(z + L)\Vert}{\Vert\langle\Pi\vec \rangle(z)\Vert} = \frac{e^{-2k2(z+L)}}{e^{-2k2z}} = e^{-2k2L},$

rapport indépendant de $z$. Par conséquent

$\mathcal{A}_{L} = -log_{10} \Bigl(e^{-2k2L}\Bigr) = 2k_{2}Llog_{10}(e) = \frac{2L}{ln10} k_{2},$

soit
$\mathcal{A}_{L} = \frac{2L}{ln10} k_{2}(\omega) \simeq 0,87Lk_{2}(\omega) \propto k_{2}(\omega)$

L'absorbance est bien proportionnelle à $k_{2}$ (à $\omega$ et $L$ fixés), et proportionnelle à la longueur traversée
$L$ : c'est la loi de Beer-Lambert. $\square$

**Commentaire du correcteur.** « Montrer que » : il faut le calcul complet, y compris le passage
$log_{10}(e^{-x}) = -x/ln10$. Remarquer que le rapport ne dépend pas de $z$ est essentiel — c'est ce qui
donne un sens à l'absorbance comme grandeur caractéristique du milieu et non du point de mesure.

**Q42**

**Rédaction.** L'absorbance donne accès à $k_{2}(\omega)$, donc — via la Q38, $k_{2} = \frac{\omega\epsilon}{2c}\surd_{\frac{2}{\epsilon_{1}}}$ — à $\epsilon_{2}(\omega)$, dont

l'expression fournie par l'énoncé,

$\Omega^{2} \frac{\omega\omega_{o}}{Q}$

$\epsilon_{2} = 2 2 2 \bigl( \bigr)_{2},$
$(\omega_{o} - \omega ) + \frac{\omega\omega_{o}}{Q}$

présente un maximum marqué au voisinage de $\omega = \omega_{o}$, d'autant plus étroit que $Q$ est grand.
En balayant la pulsation du rayonnement et en relevant $\mathcal{A}_{L}$, Major Tom obtient donc le spectre
d'absorption de l'échantillon :
— la position des pics donne les pulsations propres $\omega_{o}$ des électrons liés, qui sont caractéristiques
des atomes ou molécules présents : c'est une signature permettant de les identifier ;
— la largeur des pics renseigne sur $Q$, donc sur l'amortissement $\alpha$ (interactions dans le milieu);
— la hauteur des pics dépend de $\Omega$, qui « caractérise le milieu » selon l'énoncé (elle croît avec la
densité d'électrons oscillants) : elle donne donc accès à la quantité d'espèce absorbante.

L'absorbance donne la nature (position des raies) et la concentration (intensité) des espèces
$\square$

**Commentaire du correcteur.** La question est qualitative mais elle attend une chaîne de
dlq'uéadb'euslolcertpi«otnicosanrea»xcpntlé'iarcpiistpeeolr:ete $\mathcal{A}$ m $r^{L}$ iileien $\rightarrow$ u. A» $k$. $t^{2}$ ten $\rightarrow$ tio $\epsilon n^{2}$ à $\rightarrow$ nerpéassonsuarnicneteernpré $\omega t^{o}$ e.rSlaeccoonnstteanntteer $\Omega$ d:el'«énoonncpéeduitt sceounlenmaîetnret
## Partie III — Mesure optique et spectroscopie

III.1 — Spectroscopie Ultra-Violette/Visible (UV/Vis)

**Q43**

**Rédaction.** Un état stationnaire est un état quantique dont la fonction d'onde s'écrit $\Psi(x,t) =$
$\varphi(x)e^{-iEt/\hslash}$, produit d'une fonction de l'espace par une exponentielle temporelle de module $1$. Ses
deux propriétés caractéristiques :
—— llpa'éonuderernlgasiietvédaledeeularpprpoarbrotapibcreuilli $E$ eté)e.sdtepparréfsaeintecme eenstt idnédfiénpieen, dégaanlteeàdu $E$ t(elm'étpast:e $\vert$ s $\Psi$ t $($ é $x$ ta$,t$ t$)$ p $\vert^{2}$ ro $=$ pr $\vert\varphi$ e $($ d $x$ u$)\vert h^{2}$ a;miltonien

$\square$

dp'louns **C** df **o** reé, **m** qeu **m** lleen **e**,t **n** ed **t** é **a** spu **i** e **r** rn **e** cde **d** td **u** teu **c** nt **o** oe **r** mt **r** io **e** pn **c** s. **t** p **e** a **u** r **r.** saLephmaoste.«Csotantfioonndnraeirlees»dpeourxteessutrl' $\vert$ e $\Psi$ rr $\vert e^{2}$ u, rpadsescuorm $\Psi$ pr:élhaefnosniocntiolna

**Q44**

**Rédaction.** L'équation de Schrödinger dépendante du temps s'écrit, à une dimension,

$i\hslash \frac{\partial\Psi(x,t)}{\partial t} = -\frac{\hslash^{2}}{2m} \frac{\partial^{2}\Psi(x,t)}{\partial x^{2}} + V (x)\Psi(x,t)$

Cohérence avec l'énoncé. En y injectant $\Psi = \varphi(x)e^{-iEt/\hslash}$, le membre de gauche vaut $i\hslash\times(-iE/\hslash)\Psi =$
$E\Psi$ et l'on retrouve exactement l'équation de Schrödinger stationnaire donnée par l'énoncé, après
simplification par $e^{-iEt/\hslash} /= 0$. $\square$

**Commentaire du correcteur.** Question de cours : les signes et le facteur $\hslash^{2}/2m$ doivent être
exacts. La vérification de cohérence avec l'équation stationnaire fournie coûte deux lignes et sécurise
la suite, notamment la relation $\kappa^{2} = 2mE/\hslash^{2}$.

**Q45**

**Rédaction.** Sur $]0,a[$, $V (x) = 0$ et l'équation stationnaire devient

$-\frac{\hslash^{2}}{2m}\varphi^{\prime\prime}(x) = E\varphi(x) \Leftarrow\Rightarrow \varphi^{\prime\prime}(x) + \kappa^{2}\varphi(x) = 0$ avec $\kappa^{2} = \frac{2mE}{\hslash^{2}}.$

Comme $E > 0$ (donnée de l'énoncé), $\kappa^{2} > 0$ et $\kappa$ est réel : l'équation différentielle linéaire du second
ordre à coefficients constants a pour équation caractéristique $r^{2}+\kappa^{2} = 0$, de racines $\pm i\kappa$. Sa solution
générale est donc
$\mathbb{C}^{2}$
$\frac{\varphi(x) = Acos(\kappa x) + B sin(\kappa x) , (A,B) \in}{\prime i\kappa x \prime -i\kappa x}$

(forme équivalente : $\varphi(x) = A e + B e$ ). $\square$

**Commentaire du correcteur.** Le signe de $E$ décide de la forme des solutions (sinusoïdes si
$E > 0$, exponentielles réelles si $E < 0$) : l'énoncé impose $E > 0$, il faut s'en servir explicitement.
Deux constantes d'intégration, donc, pour une équation du second ordre.

**Q46**

**Rédaction.** Conditions aux limites. La fonction d'onde est continue partout; à l'extérieur du
segment le potentiel est infini, la particule n'y a aucune probabilité de présence, donc $\varphi = 0$ hors de
$[0,a]$. Par continuité,
$\varphi(0) = 0$ et $\varphi(a) = 0.$

La première donne $Acos0+B sin0 = A = 0$, donc $\varphi(x) = B sin(\kappa x)$. La seconde donne $B sin(\kappa a) =$
$0$; comme $B /= 0$ (sinon $\varphi \equiv 0$, ce qui n'est pas un état physique — la probabilité de présence totale
doit valoir $1$), il faut
$sin(\kappa a) = 0 =\Rightarrow \kappa a = n\pi, n \in \mathbb{N}^{\ast}$

( $n = 0$ est exclu car il redonne $\varphi \equiv 0$, et $n < 0$ ne donne rien de nouveau, le signe étant absorbé par
$B$). La quantification de $\kappa$ entraîne celle de l'énergie : $E = \frac{\hslash^{2}\kappa^{2}}{2m}$, donc

$E_{n} = \frac{n^{2}\pi^{2}\hslash^{2}}{2ma^{2}} = \frac{n^{2}h^{2}}{8ma^{2}} , n \in \mathbb{N}^{\ast} E_{1} = \frac{h^{2}}{8ma^{2}} , E_{n} = n^{2} E_{1}$

(on a utilisé $\hslash = h/2\pi$). L'énergie du fondamental est non nulle : c'est l'énergie de confinement,
conséquence directe de l'inégalité de Heisenberg. $\square$

$E_{4} = 16E_{1}$

$E_{3} = 9E_{1}$ (LUMO)
$\Delta E = 5E_{1} = \frac{hc}{\lambda}$

$E_{2} = 4E_{1}$ (HOMO)

$E_{1}$

$0 V = 0 a = 3d_{cc}$

**Figure 8** – Niveaux d'énergie du puits infini de largeur $a$ appliqués au but-1,3-diène ( $N = 4$
(c $n$ ar $=$ bo $3$ n)esc)oû: tlees $\Delta NE/2==(92-$ ni $4$ v$)$ e $E$ aux $=$ le $5$ s $E$ p.lus bas sont occupés, la transition HOMO ( $n = 2$) $\rightarrow$ LUMO
$1 1$

**Commentaire du correcteur.** Trois points font la différence. (i) Justifier $\varphi(0) = \varphi(a) = 0$
par la continuité de la fonction d'onde et l'annulation hors du puits (le potentiel infini), et non les
poser d'autorité. (ii) Exclure $B = 0$ et $n = 0$, faute de quoi la « solution » est identiquement nulle,
non normalisable. (iii) Écrire les deux formes $\hslash$ et $h$ : la suite du problème utilise $h$, donné dans les
données numériques.

**Q47.a**

**Rédaction.** Le but-1,3-diène $CH_{2}=CH-CH=CH_{2}$ (figure 9) possède $N = 4$ atomes de carbone
alignés, donc $3$ liaisons carbone-carbone consécutives. L'énoncé précise que l'espace accessible s'étend
« du premier carbone à gauche jusqu'au dernier à droite » :

$a = (N - 1)d_{cc} = 3d_{cc}$

$\square$

**Commentaire du correcteur.** Le décompte est celui des liaisons, pas des atomes : $4$ carbones
donnent $3$ intervalles. Compter $4d_{cc}$ est l'erreur naturelle, et elle se propage au carré dans la longueur
d'onde (facteur $16/9$).

**Q47.b**

**Rédaction.** Pour $N = 4$, $N/2 = 2$ niveaux sont occupés (les niveaux $n = 1$ et $n = 2$, deux
électrons par niveau) : la HOMO est le niveau $n = 2$, la LUMO le niveau $n = 3$. L'énergie de la
transition vaut donc, d'après la Q46,

$\Delta E = E_{3} - E_{2} = (3^{2} - 2^{2})E_{1} = 5E_{1} = \frac{5h^{2}}{8ma^{2}} = \frac{5h^{2}}{8m(3d_{cc})^{2}} = \frac{5h^{2}}{72md^{2}}.$

$cc$
Le photon absorbé a l'énergie $h\nu = hc/\lambda$; l'égalité $hc/\lambda = \Delta E$ donne

$2$
$\lambda = \frac{hc}{\Delta E} = \frac{72mcd_{cc}}{5h}$

$\square$

**Commentaire du correcteur.** Deux étapes distinctes, toutes deux à écrire : le calcul de $\Delta E$
(avec l'identification correcte de HOMO et LUMO — $n = 2$ et $n = 3$, et non $n = 1$ et $n = 2$) puis la
cdoenlvaerfosiromnuélneefirngiaele $\rightarrow$ ( $[m$ lon $cdg_{2}$ u$/$ e $h$ u$]$ r $=$ d' $k$ on $g$ d $\cdot$ e $m$ p $\cdot$ a $sr_{-}l_{1}$ a $\cdot$ r $m$ el $a_{2}/$ ti $($ o $J$ n $\cdot$ d $s)$ e $=$ Pl $m$ an)ckes-Et iinmsmteéind.iaLteectornatsrsôulered.'homogénéité

**Q47.c**

**Rédaction.** Avec $d_{cc} \simeq 10^{-10}$ m, $m = 9,1 \cdot 10^{-31}$ kg, $c = 3,0 \cdot 10^{8}$ m $\cdot s^{-1}$ et $h = 6,6 \cdot 10^{-34}$ J $\cdot$ s :

$\lambda = \frac{72 \times 9,1 \cdot 10^{-31} \times 3,0 \cdot 10^{8} \times 10^{-20}}{5 \times 6,6 \cdot 10^{-34}} = \frac{72 \times 9,1 \times 3,0}{33} \cdot 10^{-31+8-20+34} = \frac{1966}{33} \cdot 10^{-9} m,$

soit
$\lambda \simeq 6 \cdot 10^{-8} m = 60 nm$

(ordre de grandeur : quelques dizaines de nanomètres, domaine de l'ultraviolet lointain).
Commentaire. Le modèle du puits infini place donc la transition dans l'UV lointain. C'est le bon
domaine spectral — l'UV, et non le visible — mais l'ordre de grandeur reste grossier : le modèle
suppose l'électron rigoureusement confiné entre les carbones extrêmes, alors que le nuage $\pi$ déborde
de part et d'autre de la chaîne; une boîte plus large donnerait un $\lambda$ plus grand ( $\lambda \propto a^{2}$). L'énoncé
ne demande d'ailleurs qu'un ordre de grandeur. $\square$

**Commentaire du correcteur.** Sans calculatrice, le calcul se mène en séparant mantisses et
puissances de dix, comme ci-dessus; annoncer trois chiffres significatifs serait ici une faute de méthode
autant que de physique, puisque $d_{cc}$ n'est connu qu'à un ordre de grandeur ( $\simeq$). La conclusion honnête
est « quelques dizaines de nanomètres, UV lointain ».

**III.2 — Interféromètre d'Young : mesure de l'indice optique**

**Q48**

**Rédaction.** La source ponctuelle $S$ étant au foyer principal objet $F_{1}$ de $(\mathcal{L}_{1})$, le faisceau émergent
est un faisceau de rayons parallèles à l'axe : l'onde qui arrive sur les fentes est une onde plane. Les
avantages sont :
— le plan des fentes est un plan d'onde : les deux fentes sont éclairées en phase, les chemins optiques
$(SS_{1})$ et $(SS_{2})$ sont égaux et ne contribuent pas à la différence de marche, qui ne dépend alors
que du point d'observation et des cuves;
— la lumière traverse les deux cuves sous incidence normale, en parcourant exactement la même
longueur géométrique $\ell$ dans chacune : la différence de marche introduite par les cuves vaut alors
simplement $(n_{1} - n_{2})\ell$;
— le dispositif est réglé une fois pour toutes : le système de franges ne se déplace pas si l'on translate
légèrement la source dans le plan focal, et l'éclairement est maximal.
$\square$

**Commentaire du correcteur.** Le point décisif est le premier : annuler le terme de source dans
la différence de marche. Répondre « pour avoir des rayons parallèles » sans en tirer la conséquence
sur $\delta$ ne répond pas à la question « expliquer l'intérêt ».

**Q49**

**Stratégie.** L'écran étant dans le plan focal image de $(\mathcal{L}_{2})$, un point $M$ de l'écran reçoit les
rayons issus des deux fentes qui sont parallèles entre eux, sous l'incidence $\theta$ telle que $x = f_{1}^{\prime}\theta$ dans
les conditions de Gauss. La différence de marche est alors la différence de chemin optique entre deux
rayons parallèles, calculée par projection sur la direction commune.

**Rédaction.** Notons $S_{1}$ la fente située du côté de la cuve $C_{1}$ (abscisse $-a/2$ sur l'axe $x$) et $S_{2}$ celle
du côté de $C_{2}$ (abscisse $+a/2$). Comme $(\mathcal{L}_{2})$ est stigmatique, tous les rayons parallèles à une même
direction convergent en un unique point de son plan focal image; le point $M(x,y,0)$ correspond à
la direction faisant l'angle $\theta$ avec l'axe optique tel que, dans les conditions de Gauss ( $\theta$ petit),

$x = f_{2}^{\prime} tan\theta \simeq f_{1}^{\prime} \theta (f_{2}^{\prime} = f_{1}^{\prime}).$

Deux rayons parallèles à cette direction, issus de $S_{1}$ et $S_{2}$, ont depuis le plan des fentes des chemins
oCpotmiqmueesldesoncthelamidnisffé $($ r $S$ en $S$ ce$)$ eestt $($ l $S$ a $S$ pr$)$ ojseocnttionégaduex$-S-(_{1}$ Q $S\rightarrow_{2}$ 48s)uretlaqudeirelcetsiornaydoensprpoapracgoautrieonnt, esnoistui $a$ te $sin$ de $\theta$ s.

$1 2$
chemins optiques égaux jusqu'à $M$ (stigmatisme de $\mathcal{L}_{2}$) :

$\delta(M) = (SS_{1}M) - (SS_{2}M) = asin\theta \simeq a\theta,$

d'où
$\delta(M) = \frac{ax}{f^{\prime}}$

$1$
(La différence de marche ne dépend pas de $y$ : les franges sont des droites parallèles à $(Oy)$, rectilignes,
d'interfrange $i = \lambda f_{1}^{\prime}/a$.) $\square$

$(\mathcal{L}_{1}) (\mathcal{L}_{2}) x$

$S_{2}$
$C_{2}$
$M$
$a \prime z$
$S = F_{1} O = F_{2}$
$C_{1}$
$S_{1}$
écran
$\ell$

**Figure 9** – Montage : la source au foyer objet de $(\mathcal{L}_{1})$ produit une onde plane; les deux faisceaux
traversent les cuves $C_{1}$ (gaz) et $C_{2}$ puis les fentes distantes de $a$; $(\mathcal{L}_{2})$ ramène chaque direction $\theta$ en
un point $x = f_{1}^{\prime}\theta$ de l'écran placé dans son plan focal image.

**Commentaire du correcteur.** Il faut dire pourquoi on a le droit de raisonner sur des rayons
parallèles : c'est l'écran dans le plan focal image qui l'impose. Ensuite, la différence de marche entre
deux rayons parallèles est la projection $asin\theta$, et $sin\theta \simeq \theta \simeq x/f_{1}^{\prime}$ dans les conditions de Gauss — la
question demande expressément de s'y placer. Enfin, la convention de signe (quel chemin moins quel
chemin) doit être annoncée : sans elle, le signe du déplacement de la frange en Q51 est indécidable.

**Q50**

**Rédaction.** Initialement, les deux cuves sont identiques, de même longueur $\ell$, et contiennent le
même gaz à la même pression : leurs contributions au chemin optique sont égales et se compensent
exactement dans $\delta$. La différence de marche se réduit donc à son terme géométrique $\delta = ax/f_{1}^{\prime}$, et
l'ordre d'interférence vaut $p = \delta/\lambda = ax/(\lambda f_{1}^{\prime})$. L'ordre nul correspond à $\delta = 0$, soit

$x = 0 :$ la frange d'ordre nul est au centre de l'écran, sur l'axe optique, au foyer image $F_{2}^{\prime}$

C'est une frange brillante (interférences constructives), centre du système de franges rectilignes. $\square$

**Commentaire du correcteur.** La justification est le caractère identique des deux cuves (même
gaz, même pression, même longueur) : c'est ce qui annule leur contribution. Une copie qui répond
« au centre » sans dire pourquoi n'a pas identifié que la position de l'ordre zéro est précisément
l'observable de toute la mesure qui suit.

**Q51.a**

**Rédaction.** Lorsque $C_{2}$ est vide, son indice vaut $n = 1$ tandis que $C_{1}$ contient toujours le gaz
d'indice $n_{gaz} > 1$ sur la même longueur $\ell$. Le chemin optique du trajet passant par $S_{1}$ augmente de
$(n_{gaz}-1)\ell$ par rapport à celui passant par $S_{2}$. Avec la convention $\delta = (SS_{1}M)-(SS_{2}M)$ de la Q49 :

$\delta(M) = \frac{ax}{f^{\prime}} + (n_{gaz} - 1)\ell.$

$1$
La frange d'ordre nul est en $\delta = 0$ :

$\prime$
$x_{0} = -\frac{(n_{gaz} - 1)\ell f_{1}}{a}$

Elle a donc quitté l'axe optique : elle s'est déplacée, de la quantité $(n_{gaz}-1)\ell f_{1}^{\prime}/a$, du côté de la cuve
$C_{1}$ — c'est-à-dire du côté du bras dont le chemin optique est le plus grand, ce qui est le résultat
général : la frange centrale se déplace vers le bras « retardé », de sorte que le supplément de chemin
optique soit compensé par un raccourcissement du trajet géométrique. $\square$

$\vert x0I\vert$

$x$ (sur l'écran)

**Figure 10** – Translation du système de franges lorsqu'on vide $C_{2}$ (en gris : état initial, les deux
cuves pleines; en noir : état final, $C_{2}$ vidée) : l'ordre zéro (maximum central) quitte l'axe pour
$x_{0} = -(n_{gaz} - 1)\ell f_{1}^{\prime}/a$, du côté de la cuve restée pleine. L'interfrange $i = \lambda f_{1}^{\prime}/a$, lui, est inchangé.

**Commentaire du correcteur.** Le résultat encadré doit être signé et le sens du déplacement
commenté : c'est la seule façon de montrer qu'on ne l'a pas simplement recopié. Deux fautes classiques : écrire $n_{gaz}\ell$ au lieu de $(n_{gaz} - 1)\ell$ (la cuve remplace du gaz par du vide, pas par rien : c'est
bien la différence de chemin optique qui compte); et croire que l'interfrange change — il ne dépend
que de $a$, $\lambda$ et $f_{1}^{\prime}$, la figure est simplement translatée.

**Q51.b**

**Stratégie.** Le capteur est fixe, sur l'axe ( $x = 0$). Chaque fois qu'une frange brillante défile devant
lui, l'ordre d'interférence en ce point varie d'une unité : le nombre de franges comptées est donc la
variation totale de l'ordre entre l'état initial et l'état final.
**Rédaction.** En $x = 0$, la différence de marche vaut, à un instant quelconque de la vidange où la
cuve $C_{2}$ contient un gaz d'indice $n_{2}(t)$ : $\delta(0) = (n_{gaz}-n_{2}(t))\ell$, et l'ordre d'interférence $p(0) = \delta(0)/\lambda$.
Il passe donc continûment de

$p_{i} = 0 ($ les deux cuves identiques, Q50$)$ à $p_{f} = \frac{(n_{gaz} - 1)\ell}{\lambda} (C_{2}$ vide$).$

Ll'éennoonmcébrperédceisfreaqnugeesl'binritlelannsitteés eqsuti mdéafixliemntaldeevàaln'éttlaetcfiapntael,urceesqtuliaevsatricaothioénrednet l:'o $p$ rdr $=$ e, $N\vert p_{f}$ e$-$ st $p_{i}$ b $\vert$ ie $=$ n $N$ un;
$f$
entier. D'où
$\frac{(n_{gaz} - 1)\ell}{\lambda} = N =\Rightarrow n_{gaz} = 1 + \frac{N\lambda}{\ell}$

Application numérique :

$n_{gaz} = 1 + \frac{100 \times 600 \cdot 10^{-9}}{0,200} = 1 + \frac{6,0 \cdot 10^{-5}}{2,00 \cdot 10^{-1}} = 1 + 3,0 \cdot 10^{-4},$

$n_{gaz} = 1,00030$

Commentaire. L'indice d'un gaz à pression ordinaire diffère de $1$ de quelques $10^{-4}$ seulement : la
valeur trouvée est du même ordre que celle de l'air terrestre ( $1,00029$). La méthode interférentielle
est ici indispensable — mesurer $3 \cdot 10^{-4}$ par réfraction demanderait une précision inaccessible, alors
que le comptage de $100$ franges est une opération sans ambiguïté. $\square$

**Commentaire du correcteur.** Le raisonnement doit passer par la variation de l'ordre au point
d'observation fixe ; c'est le seul raisonnement correct, et il évite le piège du facteur $2$ (il n'y a pas
d'aller-retour ici, contrairement à un Michelson, où la lumière traverse deux fois la lame). Vérifier
que le résultat est légèrement supérieur à $1$ et de l'ordre de $10^{-4}$ est le contrôle final : un indice
de $1,3$ pour un gaz devrait alerter. Enfin, la précision de $n$ est limitée par celle de $N$ : $100$ franges
comptées à une frange près donnent $n$ à $3 \cdot 10^{-6}$ près, ce qui justifie l'écriture $1,00030$.

**FIN**
