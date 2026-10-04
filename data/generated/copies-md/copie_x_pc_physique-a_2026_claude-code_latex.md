# Corrigé — Composition de physique A

X-ESPCI, concours d'admission 2026 — filière PC, épreuve $n^{o}$ 3

Techniques modernes de spectrométrie de masse de molécules complexes

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le sujet suit la chaîne complète d'un spectromètre de masse moderne.
La première partie est de l'électrostatique pure : on établit la pression électrostatique $P = \frac{1}{2}\epsilon_{0}E^{2}$
sur un conducteur, on l'oppose à la tension superficielle pour obtenir successivement l'instabilité de
Rayleigh d'une goutte chargée (compétition en $Q^{2}/R^{4}$ contre $\gamma/R$) et le cône de Taylor (où l'équilibre
local impose $E \propto r^{-1/2}$, donc un potentiel en $r^{1/2}$). La deuxième partie est de la mécanique du
point et des circuits oscillants : mouvement cyclotron $\omega_{0} = qB/m$ écrit avec la variable complexe
$Z = x + iy$, excitation résonante, amortissement fluide et largeur de résonance $\Delta\omega \sim 1/\tau$, puis
piégeage quadrupolaire et détection par théorème de réciprocité. Le fil directeur est unique : tout se
ramène à mesurer une pulsation, car c'est la seule grandeur que la mécanique d'une charge dans un
champ livre avec précision — et elle ne donne que $m/q$.

**Carte stratégique.** Le rapport du jury de cette session n'étant pas publié, les commentaires cidessous ne lui attribuent rien ; ils signalent les pièges de rédaction. L'énoncé prévient que « la
majorité des questions peuvent être traitées de façon concise » : c'est une consigne de barème. Trois
remarques :
• Les questions 1 à 4 et 15 à 16 sont du cours strict et doivent être expédiées sans faute ; la question
16 est explicitement signalée comme réutilisée partout — une erreur de signe sur $\omega_{0}$ contamine
une dizaine de questions.
• Les questions 13, 27, 29, 30 et 42 sont des questions d'ordre de grandeur : on attend un résultat
numérique ou littéral, pas une démonstration.
• Les questions 37 à 40 (théorème de réciprocité) sont indépendantes du reste : elles sont abordables
même si toute la partie mécanique a échoué.
## I — Ionisation par électronébuliseur

**Question 1**

**Stratégie.** Théorème de Coulomb (ou Gauss sur un cylindre à cheval sur l'armature).
**Rédaction.** Le champ est nul dans le métal et uniforme entre les armatures. Un cylindre
élémentaire de section $dS$ traversant l'armature ne voit de flux sortant que par sa face située entre
les armatures, d'où $E dS = \sigma dS/\epsilon_{0}$, soit

$E = \frac{\sigma}{\epsilon_{0}}$

le champ étant dirigé de l'armature positive vers l'armature négative (perpendiculaire aux plaques).
$\square$

**Question 2**

**Rédaction.** La densité volumique d'énergie du champ électrostatique vaut

$u_{e} = \frac{1}{2}\epsilon_{0}E^{2}$

$\square$

**Question 3**

**Stratégie.** Bilan énergétique à charge constante : on écarte virtuellement une armature de $dx$, le
champ ne change pas (il ne dépend que de $\sigma$), seul le volume change.
**Rédaction.** Soit $S$ l'aire des armatures et $x$ leur écartement. À charge $Q$ constante, $\sigma = Q/S$
est fixée, donc $E = \sigma/\epsilon_{0}$ est indépendant de $x$, et l'énergie électrostatique stockée vaut

$U(x) = u_{e} \times (Sx) = \frac{1}{2}\epsilon_{0}E^{2} S x.$

La force exercée sur l'armature mobile selon $x$ est $F = -\frac{\partial U}{\partial x} = -\frac{1}{2}\epsilon_{0}E^{2}S < 0$ : elle est attractive,

dirigée vers l'autre armature, c'est-à-dire vers la région où règne le champ. Par unité de surface :

$P = \frac{1}{2}\epsilon_{0}E^{2} = \frac{\sigma^{2}}{2\epsilon_{0}}$

Le sens est celui de la traction : la surface du conducteur est tirée vers l'extérieur du métal, du
côté où le champ existe (les deux armatures s'attirent). Le signe de $\sigma$ n'intervient pas, $P$ étant
quadratique. $\square$

**Commentaire.** Le piège classique est d'écrire $P = \sigma E = \sigma^{2}/\epsilon_{0}$, soit le double : le champ qui
agit sur les charges d'une armature est celui créé par l'autre armature, $E/2$, d'où le facteur $\frac{1}{2}$. Le
raisonnement énergétique évite complètement cette discussion.

$+\sigma P = \frac{1}{2}\epsilon_{0}E^{2}$ (traction)

$u_{e} = \frac{1}{2}\epsilon_{0}E^{2} E\vec$
$x$

$-\sigma$

Figure 1: Question 3 : la pression électrostatique tire chaque armature vers la région de champ. Le
déplacement virtuel à charge constante ne modifie pas $E$ : seule la variation de volume $S dx$ compte,
ce qui donne directement $P = \frac{1}{2}\epsilon_{0}E^{2}$.

**Question 4**

**Stratégie.** Théorème de Gauss sur une sphère : à l'extérieur d'une distribution à symétrie sphérique,
tout se passe comme si la charge était ponctuelle au centre.

**Rédaction.** Par symétrie sphérique, $E\vec(r) = E(r)\vec{e}_{r}$. Le théorème de Gauss sur la sphère de
rayon $r > R$ donne $4\pi r^{2}E(r) = Q/\epsilon_{0}$, d'où

$E\vec(r) = \frac{Q}{4\pi\epsilon_{0}r^{2}} \vec{e}_{r} (r > R).$

À la surface, $E(R) = \frac{Q}{4\pi\epsilon_{0}R^{2}}$, et la pression électrostatique vaut

$P = \frac{1}{2}\epsilon_{0}E(R)^{2} = \frac{Q^{2}}{32\pi^{2}\epsilon_{0}R^{4}}$

dirigée vers l'extérieur : elle tend à faire gonfler la goutte. $\square$

**Question 5**

**Stratégie.** Comparer deux pressions ; l'instabilité est le changement de signe de leur différence.
**Rédaction.** La goutte est stable tant que la cohésion l'emporte, c'est-à-dire tant que

$\frac{Q^{2}}{32\pi^{2}\epsilon_{0}R^{4}} < \frac{\gamma}{R} \Leftarrow\Rightarrow Q^{2} < 32\pi^{2}\epsilon_{0}\gamma R^{3}.$

La force électrostatique l'emporte donc dès que

$Q > Q_{lim} = 32\pi \epsilon_{0}\gamma R = 4\pi\surd$
$\sqrt{2\epsilon_{0}\gamma R^{3}}_{2 3}$

$\square$

**Commentaire.** La dépendance $Q_{lim} \propto R^{3/2}$ est le cœur du mécanisme ESI : à mesure que le
solvant s'évapore, $R$ diminue, $Q_{lim}$ chute, et une goutte stab $\surd$ le evient instable — elle se fragmente,
$\frac{d}{2}$
puis le processus recommence, jusqu'à l'ion isolé. Le facteur signalé en note de bas de page vient
de ce que la déformation réelle n'est pas une homothétie : la modélisation soignée de Rayleigh donne
$Q_{R} = 8\pi\surd\epsilon_{0}\gamma R^{3}$.

$P = \frac{Q^{2}}{32\pi^{2}\epsilon_{0}R^{4}}$ (électrostatique)

$Q, R$

$\frac{\gamma}{R}$ (tension superficielle)

Figure 2: Questions 4–5 : instabilité de Rayleigh. La pression électrostatique (vers l'extérieur,
en $R^{-4}$) et la tension superficielle (vers l'intérieur, en $R^{-1}$) ne décroissent pas au même rythme :
l'évaporation, qui réduit $R$ à $Q$ constant, finit toujours par donner l'avantage à l'électrostatique.

**Question 6**

**Rédaction.** À l'extérieur du cône, la région est vide de charges et l'on se place en électrostatique :
le potentiel vérifie l' **équation de Laplace**

$\Delta V (\vec{r}) = 0$

Sur la surface du cône, constituée d'un liquide conducteur à l'équilibre électrostatique, le champ
intérieur est nul donc le potentiel y est uniforme : la surface est une équipotentielle,

$V =$ constante sur $\theta = \theta_{0}$

$\square$

**Question 7**

**Stratégie.** Écrire l'équilibre local des deux pressions, en réutilisant $P = \frac{1}{2}\epsilon_{0}E^{2}$ admis pour un
conducteur de forme quelconque.
**Rédaction.** À l'équilibre, en tout point de la surface,

$\frac{1}{2}\epsilon_{0}E^{2}(r) = \frac{cte \times \gamma}{r} =\Rightarrow E^{2}(r) \propto \frac{1}{r} =\Rightarrow E(r) \propto r^{-1/2}$

$\square$

**Commentaire.** C'est la clef de toute la fin de la partie : le cône est la forme pour laquelle la
loi de décroissance du champ électrostatique et celle de la tension superficielle coïncident en $r^{-1/2}$
et $r^{-1}$ respectivement une fois élevées au carré — d'où l'existence d'un angle privilégié, et un seul.

**Question 8**

**Stratégie.** Le champ est le gradient du potentiel : la puissance de $r$ baisse d'une unité.
**Rédaction.** En coordonnées sphériques, avec $V = V_{0} + r^{\delta}f(\theta)$ (indépendant de $\varphi$),

$E\vec = -\nabla\vec V = -\frac{\partial V}{\partial r}\vec{e}_{r} - \frac{1}{r} \frac{\partial V}{\partial\theta}\vec{e}_{\theta} = -\delta r^{\delta-1}f(\theta)\vec{e}_{r} - r^{\delta-1}f^{\prime}(\theta)\vec{e}_{\theta}.$

Les deux composantes sont proportionnelles à $r$ , donc $\Vert E\vec\Vert = r \propto r$ à $\theta$ fixé.
$\delta_{-1} \delta_{-1}\sqrt{\delta^{2}f^{2} + f^{\prime2}} \delta_{-1}$
L'exigence $E \propto r^{-1/2}$ de la question 7 impose $\delta - 1 = -\frac{1}{2}$, soit

$\delta = \frac{1}{2}$

$\square$

**Question 9**

**Stratégie.** Injecter la forme séparée dans le laplacien sphérique : toute la dépendance en $r$ se met
en facteur et disparaît.
**Rédaction.** L'énoncé demande seulement d'expliquer pourquoi l'équation se ramène à une EDO
en $f(\theta)$, et l'on peut le faire sans écrire le laplacien sphérique — dont l'annexe 2 du programme
PC précise que « seules [les] expressions en coordonnées cartésiennes sont exigibles » et que «
toutes les autres formules utiles [...] doivent être fournies », ce que le sujet ne fait pas. Argument
d'homogénéité, suffisant : $\Delta$ est un opérateur du second ordre homogène de degré $-2$ en $r$ ; appliqué
à $r^{\delta}f(\theta)$, chacun de ses termes produit donc $r^{\delta-2}$ multiplié par une expression ne dépendant que de
$\theta$ (et de $f$, $f^{\prime}$, $f^{\prime\prime}$). Le facteur $r^{\delta-2}$, jamais nul pour $r > 0$, se met en facteur commun et $\Delta V = 0$
devient une équation portant sur la seule variable $\theta$.
Vérification explicite, si l'on dispose de la formule (à ne pas écrire de mémoire en copie) : pour
une fonction indépendante de $\varphi$,

$\Delta V = \frac{1}{r^{2}} \frac{\partial}{\partial r}\Bigl(r^{2}\frac{\partial V}{\partial r}\Bigr) + \frac{1}{r^{2} sin\theta} \frac{\partial}{\partial\theta}\Bigl(sin\theta \frac{\partial V}{\partial\theta}\Bigr).$

Avec $V = V_{0} +r^{1/2}f(\theta)$ : $\frac{\partial V}{\partial r} = \frac{1}{2}r^{-1/2}f$, donc $r^{2}\frac{\partial V}{\partial r} = \frac{1}{2}r^{3/2}f$ et le premier terme vaut $\frac{1}{r^{2}} \cdot \frac{3}{4}r^{1/2}f =$
$\frac{3}{4} r^{-3/2}f$. Le second vaut $\frac{1}{r^{2} sin\theta}\bigl(sin\theta r^{1/2}f^{\prime}\bigr)^{\prime} = r^{-3/2}\frac{1}{sin\theta}\bigl(sin\theta f^{\prime}\bigr)^{\prime}$. Ainsi

$\Delta V = r^{-3/2}\Bigl[\frac{1}{sin\theta}\bigl(sin\theta f^{\prime}(\theta)\bigr)^{\prime} + \frac{3}{4}f(\theta)\Bigr].$

Le facteur $r^{-3/2}$, jamais nul pour $r > 0$, se met **en facteur commun** : l'équation $\Delta V = 0$ ne contient
plus $r$ et se réduit à une équation différentielle du second ordre portant sur la seule fonction $f$ de
la variable $\theta$. C'est ce découplage — permis uniquement parce que $V$ est de la forme $r^{\delta}f(\theta)$ — qui
rend le problème soluble. $\square$

**Commentaire.** L'équation obtenue est celle de Legendre d'ordre $\nu$ avec $\nu(\nu + 1) = \frac{3}{4}$, soit
$\nu = \frac{1}{2}$ : sa solution régulière en $\theta = 0$ est $P_{1/2}(cos\theta)$, dont le premier zéro donne bien $\theta_{0} \simeq 130,7^{\circ}$,
c'est-à-dire un demi-angle au sommet $\pi - \theta_{0} \simeq 49,3^{\circ}$. L'énoncé demande seulement d'expliquer le
mécanisme.

**Question 10**

**Rédaction.** La surface $\theta = \theta_{0}$ doit être équipotentielle (question 6) : $V (r,\theta_{0}) = V_{0} +r^{1/2}f(\theta_{0})$ doit
être indépendant de $r$ pour tout $r > 0$. Comme $r \mapsto r^{1/2}$ n'est pas constante, cela impose

$f(\theta_{0}) = 0$

(le potentiel du cône vaut alors $V_{0}$). $\square$

tube capillaire ( $0,2$ mm)

$\theta = 0$ ( $a_{1}$ xe du j $e_{1}$ t)
$2\epsilon_{0}E^{2} \propto r$
$\propto \gamma/r$
$\theta_{0}$

$\vec{e}_{r}$

gouttelettes chargées $\rightarrow$ ions

Figure 3: Questions 6–11 : géométrie du cône de Taylor. L'équilibre local entre pression
électrostatique et tension superficielle n'est possible que si les deux varient comme $1/r$ : c'est ce qui
impose $E \propto r^{-1/2}$, $V = V_{0} + r^{1/2}f(\theta)$, et finalement un angle au sommet unique ( $49,3^{\circ}$).

**Question 11**

**Stratégie.** Théorème de Coulomb à la surface du conducteur, puis lecture du comportement en
$r \rightarrow 0$.

**Rédaction.** À la surface d'un conducteur, $\sigma = \epsilon_{0}E$ (question 1 appliquée localement). Comme
$E \propto r^{-1/2}$,
$\sigma(r) \propto r^{-1/2}$

czLhoanardegelenasspistl'éuacsscuduremfnauscéilqemnuetenàtdelcahcaphraogriéngeteedde(ievtffeoerugtteededlaopnsoucinrqftauec)ae.n;Ldielofintrnaanjpesptproqoructhieepuadnruet scdohumasrmogmeetpmaderutuecnsôitntéeaid(n $r$ esiv $\rightarrow$ ioslsu $0$ u)md:eeldelaes

liquide très élevée, et les gouttelettes issues de sa fragmentation héritent de cette charge élevée —
ce qui, combiné à l'instabilité de Rayleigh de la question 5 (qui se déclenche d'autant plus tôt que
$Q$ est grand), produit les ions multichargés recherchés. $\square$
## II — Spectrométrie de masse à résonance cyclotronique ionique

**Question 12**

**Rédaction.** L'équation du mouvement d'un ion soumis aux seules forces électromagnétiques est

$m\frac{d\vec v}{dt} = q\bigl(E\vec + \vec{v} \wedge B\vec\bigr) \Leftarrow\Rightarrow \frac{d\vec v}{dt} = \frac{q}{m}\bigl(E\vec + \vec{v} \wedge B\vec\bigr).$

Les champs $E\vec$ et $B\vec$ étant connus, la trajectoire n'est solution que d'une équation où $q$ et $m$
n'interviennent que par le quotient $q/m$ : deux ions de $(q,m)$ différents mais de même rapport
$q/m$ suivent, à conditions initiales égales, des trajectoires identiques. Aucune mesure de mouvement
ne peut donc les distinguer : on n'accède qu'à $m/q$. $\square$

**Question 13**

**Stratégie.** La charge est quantifiée ; deux pics adjacents du spectre correspondent à des états de
charge consécutifs, ce qui donne une équation à une inconnue entière.
**Rédaction.** Quantification. L'ion est obtenu à partir d'une molécule neutre en lui ajoutant (ici,
par protonation) ou en lui retirant un nombre entier de charges élémentaires ; toute charge étant
multiple entier de $e$, on a $q = ze$ avec $z \in \mathbb{N}^{\ast}$.

Détermination de $z$. Pour une protéine de masse $M$ (en unités de masse atomique) portant $z$
protons de masse $\simeq 1$ u chacun, l'ion a pour masse $M + z$ et

$\Bigl(\frac{m}{z}\Bigr)_{z} = \frac{M + z}{z} = \frac{M}{z} + 1.$

Deux pics voisins du spectre correspondent à $z$ et $z + 1$. Prenons ceux à $1999,30$ et $1888,29$ :

$M = z (1999,30 - 1) = z \times 1998,30, M = (z + 1)(1888,29 - 1) = (z + 1) \times 1887,29.$

En égalant : $z (1998,30 - 1887,29) = 1887,29$, soit $z = \frac{1887,29}{111,01} = 17,00$. Donc

$z(1999,30) = 17$ et $M = 17 \times 1998,30 \simeq 3,40 \times 10^{4}$ u$.$

Pour le pic à $1000,15$ : $z = \frac{M}{1000,15 - 1} = \frac{33971}{999,15} = 34,00$, d'où

$z(1000,15) = 34$

ce qui est cohérent : $m/z$ est exactement divisé par deux quand $z$ double. La vérification sur les autres
preidcsonesntanextc $M$ elle $\simeq$ nt $3$ e $3$: $927102$ u $4$.$,14 \rightarrow z = 16$, $2265,52 \rightarrow z = 15$, $1030,42 \rightarrow z = 33$, $944,61 \rightarrow z = 36$, tous

$M \simeq 3,4 \times 10^{4}$ u $(\simeq 34$ kDa$)$

Nombre d'atomes. La masse en u est le nombre de nucléons. Une protéine est faite de C, H, N,
O, S ; les hydrogènes représentant à peu près la moitié des atomes, la masse moyenne par atome est
de l'ordre de $6$ à $7$ u. D'où

$N_{atomes} \sim \frac{3,4 \times 10^{4}}{7} \approx 5 \times 10^{3}$ atomes

soit un ordre de grandeur de quelques milliers d'atomes (quelques centaines de résidus d'acides
aminés). $\square$

**Commentaire.** L'erreur à éviter est de vouloir déterminer $z$ à partir des seuls deux pics $1000,15$
et $1999,30$ : leur rapport valant exactement $2$, ils sont compatibles avec tout couple $(z,2z)$. Il faut
impérativement utiliser un troisième pic, adjacent à l'un des deux — c'est la quantification de $z$, et
elle seule, qui lève l'indétermination.

**Question 14**

**Rédaction.** Un solénoïde long parcouru par un courant continu crée en son centre un champ
uniforme et constant $B\vec = \mu_{0}nI \vec{e}_{z}$ dirigé selon son axe. Pour atteindre les $7$ T mentionnés à la
question 42, on utilise en pratique un solénoïde supraconducteur refroidi à l'hélium liquide (les
densités de courant nécessaires seraient dissipatives dans un conducteur ordinaire). Une alternative
pour un champ plus modeste et un meilleur accès optique est un dispositif de bobines de Helmholtz :
deux bobines identiques coaxiales, de même courant et de même sens, séparées d'une distance égale
à leur rayon, ce qui annule les dérivées première et seconde du champ au centre. $\square$

**Question 15**

**Rédaction.** La force de Lorentz magnétique s'écrit, avec $B\vec = B\vec{e}_{z}$,

$\vec{v} \wedge B\vec = (x\dot,y\dot,z\dot) \wedge (0,0,B) = (y\dot B, -x\dot B, 0).$

La relation fondamentale de la dynamique donne donc

$mx\ddot = qBy\dot, my\ddot = -qBx\dot, mz\ddot = 0$

$\square$

**Question 16**

**Stratégie.** Combiner les deux premières équations en $x\ddot + iy\ddot$ et reconnaître $-i(x\dot + iy\dot)$.
**Rédaction.** En formant (première équation) $+i\times$ (deuxième) :

$m(x\ddot + iy\ddot) = qB(y\dot - ix\dot) = -iqB(x\dot + iy\dot),$ soit $\ddot{Z} + i\omega_{0}\dot{Z} = 0, \omega_{0} = \frac{qB}{m}$

où l'on a utilisé $y\dot - ix\dot = -i(x\dot + iy\dot)$.
$-i\omega_{0}^{\prime}t \prime \prime2$
Vérification de la solution proposée. Avec $Z = Z_{0}e$ : $\dot{Z} = -i\omega_{0}Z$ et $\ddot{Z} = -\omega_{0} Z$, d'où

$\ddot{Z} + i\omega_{0}\dot{Z} = \bigl( - \omega_{0}^{\prime2} + i\omega_{0} \times (-i\omega_{0}^{\prime})\bigr)Z = \bigl( - \omega_{0}^{\prime2} + \omega_{0}\omega_{0}^{\prime}\bigr)Z = 0.$

Comme $Z_{0} /= 0$ et $\omega_{0}^{\prime} /= 0$, il vient $\omega_{0}^{\prime} = \omega_{0}$ :

$\omega_{0} = \frac{qB}{m}$ (pulsation cyclotron)

Le mouvement $Z = Z_{0}e^{-i\omega0t}$ est un cercle parcouru dans le sens **horaire** du plan $(x,y)$ pour $q > 0$,
à vitesse angulaire $\omega_{0}$ indépendante du rayon. $\square$

**Commentaire.** L'énoncé insiste : « vous vérifierez soigneusement votre résultat ». Une erreur
de signe ici ( $\ddot{Z} - i\omega_{0}\dot{Z}$) inverse le sens de rotation et fait disparaître la résonance à la question 22
— c'est la faute qui coûte le plus cher dans tout le problème.

**Question 17**

**Rédaction.** La force d'excitation a pour affixe complexe

$F_{x} + iF_{y} = F cos\omega t - iF sin\omega t = F e^{-i\omega t}.$

En reprenant le calcul de la question 16 avec ce terme supplémentaire :

$\ddot{Z} + i\omega_{0}\dot{Z} = \frac{F}{m} e^{-i\omega t}$

$\square$

**Question 18**

**Rédaction.** Le rapport $m/\tau$ est homogène à un coefficient de frottement fluide, c'est-à-dire à
une masse divisée par un temps ; $\tau$ est donc **homogène à un temps** (c'est le temps caractéristique
d'amortissement de la vitesse en l'absence d'autre force : $m\vec\dot{v} = -\frac{m}{\tau}\vec{v}$ donne $\vec{v} \propto e^{-t/\tau}$).

Une force de frottement de cette forme (proportionnelle et opposée à la vitesse) se rencontre
notamment :
• en **mécanique des fluides**, comme force de Stokes $-6\pi\eta a\vec{v}$ sur une sphère de rayon $a$ en écoulement
à faible nombre de Reynolds ;
• dans le **modèle de Drude** de la conduction électrique, où $\tau$ est le temps moyen entre deux collisions
d'un porteur avec le réseau — c'est l'analogie la plus proche ici, puisqu'il s'agit précisément de
collisions de l'ion avec le gaz résiduel.
$\square$

**Question 19**

**Rédaction.** Le frottement ajoute $-\frac{m}{\tau}\vec{v}$, d'affixe $-\frac{m}{\tau}\dot{Z}$ :

$m\ddot{Z} = -iqB\dot{Z} - \frac{m}{\tau}\dot{Z} + Fe^{-i\omega t} \Leftarrow\Rightarrow \ddot{Z} + \Bigl(i\omega_{0} + \frac{1}{\tau}\Bigr)\dot{Z} = \frac{F}{m}e^{-i\omega t}$

En régime forcé, $Z = Z_{0}e^{-i\omega t}$ donne $\dot{Z} = -i\omega Z$, $\ddot{Z} = -\omega^{2}Z$, d'où

$Z_{0}\Bigl[ - \omega^{2} + \Bigl(i\omega_{0} + \frac{1}{\tau}\Bigr)(-i\omega)\Bigr] = \frac{F}{m} \Leftarrow\Rightarrow Z_{0}\Bigl[\omega_{0}\omega - \omega^{2} - \frac{i\omega}{\tau}\Bigr] = \frac{F}{m},$

soit
$F/m 1$
$Z_{0} = = \frac{F}{m\omega} \cdot$
$\omega(\omega_{0} - \omega) - \frac{i\omega}{\tau} (\omega_{0} - \omega) - \frac{i}{\tau}$

$\square$

**Question 20**

**Stratégie.** Étudier le module ; si l'amortissement est faible, le facteur $1/\omega$ varie lentement devant
le dénominateur résonant.
**Rédaction.** Le module vaut

$\vert Z_{0}(\omega)\vert = \frac{F}{m\omega} \cdot \surd_{\frac{1}{2}}.$
$(\omega_{0} - \omega) + \frac{1}{\tau^{2}}$

Spduieqpfuapéçoeosnsounnrséulgenlifgirneotatebtrelvema(lel $\delta$ ne $\omega$ td$/$ fe $\omega$ aliabr $\sim$ leg,e $1$ ua$/$ ru $(\omega\sim$ se $\tau1$ n$)/$ s $\tau\ll\omega a^{0}$ u $\tau1$ t) $\gg$ o.uLr $1$ ed. emA $\omega$ ol $o_{0}$ dr,ustlerlèapsfréoétnsrecontiittoednde $\omega$ voan $\mapsto$ nctb $\omega\bigl[$ i $(e_{0}\omega$ n$,^{0}$ tua$-$ nnd $\omega$ mi$)$ s $a^{2}$ qx $+$ uime $\tau$ u $1^{-}$ m$/^{2}\omega\bigr]^{-}$ m $y^{1}a^{/}v^{2}$ raqerusiéet

$0 0$
au voisinage de $\omega = \omega_{0}$, où il vaut
$\vert Z_{0}(\omega_{0})\vert = \frac{F\tau}{m\omega_{0}} ,$

$\sqrt{2}$
dso'anumtaanxtimpluums glroarnsqduqeu $($ e $\omega\tau -$ es $\omega$ t $)g_{2}$ ra $=$ nd $1$.$/\tau L_{2}$ a, cla'ersgte-uàr-dsiereli $\vert$ t $\omega$ s$-$ ur $\omega$ le $\vert$ d $=$ én $1$ o$/$ m $\tau$.inDat'eouùr : $\vert Z_{0}\vert$ tombe à $1/$ de
$0 0$

$\Delta\omega \sim \frac{1}{\tau}$

$\sqrt{2}$
Précision sur la convention : le critère à $1/$ est celui de la largeur à $-3$ dB, qui est la largeur
à $\vert Z$ mi- $=$ hau $\vert Z$ teu $\vert$ r d$/$ e $2\vert Z$ i $m_{0}\vert p^{2}$ oeste v $($ a $\omega$ ut$-2/\omega\tau)._{2} +$ La $1/$ la $\tau r_{2}$ ge $=$ ur $4$ à$/\tau m_{2}$,i-hsoaiutte $\vert\omega$ ur$-$ de $\omega \vert\vert Z=_{0}\vert$ e $\surd l_{\frac{le}{3}}$-$/$ m $\tau$ êemteuenset lpalrugseugrratnodtaele:
$\surd^{0}\frac{\vert}{3} 0 m^{ax} 0 0$
$2 /\tau \approx 3,5/\tau$. L'ordre de grandeur demandé, $\Delta\omega \sim 1/\tau$, est le même dans les deux conventions.
Le facteur de qualité de la résonance est $Q = \omega_{0}/\Delta\omega \sim \omega_{0}\tau$. $\square$

$\omega_{0}\tau = 25$ (frottement faible)
$\omega_{0}\tau = 5$

$\vert)\omega(Z_{0} \Delta\omega \sim 1/\tau$

$\vert$

$\omega_{0}$
$\omega$

Figure 4: Question 20 : la résonance cyclotronique. Plus le gaz résiduel est raréfié (grand $\tau$), plus
le pic est étroit et haut — donc plus la mesure de $\omega_{0}$, donc de $m/z$, est précise. C'est pourquoi une
cellule FT-ICR travaille sous ultravide.

**Question 21**

**Stratégie.** Traduire « distinguer deux masses proches » en une condition sur la résolution relative,
et exprimer celle-ci avec $\Delta\omega \sim 1/\tau$.
**Rédaction.** De $\omega_{0} = \frac{zeB}{m}$ on tire $\frac{m}{z} = \frac{eB}{\omega_{0}}$, et en différentiant logarithmiquement,

$\frac{\delta(m/z)}{m/z}\vert \vert = \frac{\vert\delta\omega_{0}\vert}{\omega_{0}}.$

O $\vert\delta\omega$ r d $\vert$ e $\gtrsim$ ux $\Delta$ p $\omega$ ul $\sim$ sa $1$ ti$/$ o $\tau$ n.sLnae rséosnotludtiisocnerrnealabtlievseqaucecessisiebllleesesdtiffdèornecnt d'au moins la largeur de résonance :
$0$
$\vert\frac{\delta(m/z)}{m/z}\vert \gtrsim \frac{1}{\omega_{0}\tau} = \frac{m}{z eB \tau}.$

Elle est d'autant meilleure (petite) que $z$ et $B$ sont grands : augmenter $z$ (grâce à l'électronébulisation,
cf. question 11) ou $B$ (aimant supraconducteur) élève $\omega_{0}$ à durée de vie $\tau$ donnée, donc augmente
le nombre d'oscillations observables et affine le pic. $\square$

**Question 22**

**Stratégie.** Écrire $cos\omega t$ comme demi-somme de deux exponentielles complexes : un champ rectiligne
est la superposition de deux excitations tournant en sens opposés.
**Rédaction.** La force est $F\vec = qE\vec = qE cos(\omega t)\vec{e}_{x}$, d'affixe

$F_{x} + iF_{y} = qE cos\omega t + i \cdot 0 = \frac{qE}{2}e^{-i\omega t} + \frac{qE}{2}e^{+i\omega t} = \frac{qE}{2}e^{-i\omega t} + \frac{qE}{2}e^{-i(-\omega)t}.$

C'est exactement la somme de deux excitations de la forme de la question 17, toutes deux d'amplitude
$F = \frac{qE}{2}$, l'une de pulsation $+\omega$, l'autre de pulsation $-\omega$ — physiquement, deux champs tournants

de sens de rotation opposés.
Par linéarité de l'équation différentielle, le régime forcé est la somme des deux réponses données
par la question 19, la seconde s'obtenant en remplaçant $\omega$ par $-\omega$ :

$\left[ \right]$
$Z(t) = \frac{qE}{2m} \left[^{\frac{e^{-i\omega t}}{2}}\omega_{0}\omega - \omega - \frac{i\omega}{\tau} + \frac{e^{+i\omega t}}{2}-\omega_{0}\omega - \omega + \frac{i\omega}{\tau} \right]$

Quelle composante résonne ? Le premier dénominateur, $\omega(\omega_{0} -\omega)-i\omega/\tau$, devient petit (de module
$\omega\omega C^{0}$' $>$ e$/$ s $\tau$ t $0$)deqotuna $\omega$ c $n_{0}$ lda $>\omega$ c $0$ o $\rightarrow$ m: pi $\omega$ l $o^{0}$ rsea:sntiteleyddeaelr'poéursdolsnraeatnidocene $2$. $+\omega$ L $\omega_{0}^{2}$ ee—stecscoaencldloe,nqdtrueiibmtuootuidorunnleeesd $\geqslant$ tapn $\omega$ ls $($ u $\omega$ ls $e^{0}$ p $+$ metê $\omega$ imt$)$ e,edns'eeunsn'safnqaucnteuellueerjma $\sim$ mo $1$ ua$/$ vis $($ e $\omega$ m $p_{0}$ oe $\tau$ un$)$ rt.

cyclotron — qui occasionne la résonance. $\square$

**Commentaire.** C'est la version mécanique de l'approximation séculaire (rotating wave
approximation) : seul le champ tournant en phase avec la particule lui cède de l'énergie sur plusieurs
tours ; le champ contra-rotatif alterne accélération et freinage et se moyenne à zéro.

**Question 23**

**Rédaction.** Deux plaques métalliques planes, parallèles, perpendiculaires à l'axe $x$, distantes de $\ell$,
entre lesquelles on impose la tension sinusoïdale $u(t) = U cos(\omega t)$. Entre les plaques, loin des bords,
le champ est uniforme et vaut $E\vec = \frac{U cos\omega t}{\ell}\vec{e}_{x}$ : c'est bien le champ demandé, avec $E = U/\ell$. En

pratique ces électrodes d'excitation sont deux des parois de la cellule d'analyse. $\square$

**Question 24**

**Rédaction.** À la résonance $\omega = \omega_{0}$, sans frottement ( $1/\tau = 0$), en ne gardant que la composante
résonante d'amplitude $qE/2$ (question 22), l'équation de la question 17 devient

$\ddot{Z} + i\omega_{0}\dot{Z} = \frac{qE}{2m} e^{-i\omega0t}$

$\square$

**Question 25**

**Stratégie.** Injecter l'expression proposée. Le terme forçant étant à la pulsation propre, la réponse
est séculaire (croissante en $t$) : c'est la signature de la résonance non amortie.
**Rédaction.** Posons $Z(t) = iAte^{-i\omega0t}$. Alors

$\dot{Z} = iAe^{-i\omega0t} + A\omega_{0}te^{-i\omega0t}, \ddot{Z} = 2A\omega_{0} e^{-i\omega0t} - iA\omega_{0}^{2}te^{-i\omega0t},$

et
$i\omega_{0}\dot{Z} = -A\omega_{0}e^{-i\omega0t} + iA\omega_{0}^{2}te^{-i\omega0t}.$

En sommant, les termes en $t$ se compensent exactement et il reste $\ddot{Z} + i\omega_{0}\dot{Z} = A\omega_{0}e^{-i\omega0t}$.
L'identification avec le second membre donne $A\omega_{0} = \frac{qE}{2m}$, soit, puisque $\omega_{0} = qB/m$,

$A = \frac{qE}{2m\omega_{0}} = \frac{qE}{2m} \cdot \frac{m}{qB} = \frac{E}{2B}$

$\square$

**Commentaire.** Le résultat est remarquable : $A = E/2B$ ne dépend ni de $m$ ni de $q$. Tous les
ions en résonance, quelle que soit leur masse, voient leur rayon croître à la même vitesse — ce qui
permet de les exciter tous de la même façon avec une durée $t_{E}$ unique (question 27).

**Question 26**

**Stratégie.** Lire module et argument de $Z(t)$ ; éliminer $t$ entre les deux.
**Rédaction.** Écrivons $Z(t) = iAte^{-i\omega0t} = Ate^{i(\pi/2-\omega0t)}$. En coordonnées polaires $Z = re^{i\theta}$ :

$r(t) = At, \theta(t) = \frac{\pi}{2} - \omega_{0}t.$

En éliminant $t = \frac{\pi/2 - \theta}{\omega_{0}}$ :

$r = f(\theta) = \frac{A}{\omega_{0}}\Bigl(\frac{\pi}{2} - \theta\Bigr)$

Le rayon est fonction affine de l'angle : la trajectoire est une spirale d'Archimède, parcourue dans le
sens des $\theta$ décroissants (sens horaire), dont l'écartement entre deux spires consécutives est constant
et vaut $2\pi A/\omega_{0}$.
Rôles respectifs des champs. Le champ magnétique ne travaille pas : il ne fait que courber la
trajectoire et impose la pulsation de rotation $\omega_{0}$ — c'est lui qui crée le mouvement circulaire et
sélectionne la fréquence. Le champ électrique, maintenu en phase avec la vitesse (c'est le sens de
la résonance), fournit à l'ion un travail moteur à chaque instant : il augmente régulièrement son
énergie cinétique, donc son rayon. La combinaison des deux donne l'enroulement en spirale à pas
constant. $\square$

$y$

$x$

$r = At$

Figure 5: Question 26 : trajectoire de l'ion à la résonance. Le champ magnétique impose
l'enroulement à la pulsation $\omega_{0}$ ; le champ électrique, toujours en phase avec la vitesse, fait croître
le rayon proportionnellement au temps. D'où une spirale d'Archimède, à pas constant $2\pi A/\omega_{0}$.

**Question 27**

**Stratégie.** Le rayon croît linéairement : on veut le plus grand rayon compatible avec la cellule.
**Rédaction.** D'après la question 25, $r(t) = At = \frac{E}{2B}t$. On souhaite l'amplitude la plus grande

possible, mais sans que l'ion ne sorte de la cellule : $r(t_{E}) \lesssim d$. D'où

$t_{E} \sim \frac{d}{A} = \frac{2Bd}{E} \sim \frac{Bd}{E}$

$\square$

**Question 28**

**Rédaction.** C'est l'uniformité du champ magnétique qui importe le plus.
En effet, la grandeur mesurée est la pulsation $\omega_{0} = qB/m$, et c'est d'elle seule qu'on déduit $m/z$.
Si $B$ varie d'un point à l'autre de la cellule, chaque ion tourne à une pulsation légèrement différente
selon l'endroit où il se trouve : les pics du spectre s'élargissent et se déplacent, et la précision sur
$m/z$ — l'unique enjeu de l'instrument — est directement dégradée, d'un écart relatif $\delta B/B$.
Une non-uniformité du champ électrique d'excitation, en revanche, ne modifie pas la pulsation
propre : elle ne change que le coefficient $A = E/2B$, donc l'amplitude atteinte au bout du temps
$t_{E}$. Les ions sont alors excités de façon inégale, ce qui affecte l'intensité des pics — un défaut
photométrique, non un défaut de justesse. $\square$

**Question 29**

**Rédaction.** À l'équilibre thermique à la température $T$, le théorème d'équipartition attribue $\frac{1}{2}k_{B}T$
à chaque degré de liberté quadratique, soit pour une direction $\frac{p^{2}}{2m} \sim \frac{1}{2}k_{B}T$. D'où l'ordre de grandeur

$\sqrt{mk_{B}T}$
$p \sim$

$\square$

**Question 30**

**Stratégie.** Rayon cyclotron $r = p_{\perp}/(qB)$, puis traduire $r \ll d$.
**Rédaction.** Pour un mouvement circulaire uniforme dans le plan perpendiculaire à $B\vec$, la force
$2$
magnétique est centripète : $\frac{mv_{\perp}}{r} = qv_{\perp}B$, d'où

$\sqrt{mk_{B}T}$
$r = \frac{mv_{\perp}}{qB} = \frac{p_{\perp}}{qB} \sim .$
$qB$
La condition $r \ll d$ s'écrit alors
$\sqrt{mk_{B}T}$
$\ll d \Leftarrow\Rightarrow mk_{B}T \ll q^{2}B^{2}d^{2} \Leftarrow\Rightarrow m \ll m_{max} = \frac{q^{2}B^{2}d^{2}}{k_{B}T}$
$qB$
$\square$

**Commentaire.** Ce résultat borne par le haut les masses analysables — et il explique, encore
une fois, l'intérêt d'un $z$ élevé : $m_{max} \propto q^{2}$ croît comme $z^{2}$, si bien que l'électronébulisation, en
multipliant la charge, repousse d'autant la limite de l'instrument.

**Question 31**

**Rédaction.** La troisième équation de la question 15 s'écrit $mz\ddot = 0$ : la force magnétique,
orthogonale à $B\vec = B\vec{e}_{z}$, n'a aucune composante selon $z$. Le mouvement longitudinal est donc
rectiligne uniforme, $z(t) = z_{0} + z\dot_{0}t$ : rien ne rappelle l'ion vers le centre. Toute vitesse initiale $z\dot_{0}$
non nulle — et l'agitation thermique en garantit une — finit par amener l'ion sur une paroi. Il faut
donc un confinement supplémentaire selon $z$. $\square$

**Question 32**

**Rédaction.** Le champ est $E\vec = -\nabla\vec V$ avec $V = \frac{\alpha}{2}(-x^{2} - y^{2} + \beta z^{2})$ :

$E_{x} = \alpha x, E_{y} = \alpha y, E_{z} = -\alpha\beta z$

La cellule étant vide de charges, l'équation de Maxwell–Gauss impose $\Delta V = 0$ :
$\Delta V = \frac{\alpha}{2}\bigl( - 2 - 2 + 2\beta\bigr) = \alpha(\beta - 2) = 0 =\Rightarrow \beta = 2$

$\square$

**Commentaire.** La contrainte $\beta = 2$ n'est pas un choix technologique mais une nécessité : un
potentiel électrostatique dans le vide ne peut pas être confinant dans les trois directions (théorème
d'Earnshaw). Le prix du confinement selon $z$ est une **déconfinement** dans le plan — d'où les
modifications des questions 34 à 36.

**Question 33**

**Rédaction.** Selon $z$, la force est $qE_{z} = -2q\alpha z$ (avec $\beta = 2$), donc
$mz\ddot = -2q\alpha z \Leftarrow\Rightarrow z\ddot+ \frac{2q\alpha}{m}z = 0.$

Pour $q > 0$ et $\alpha > 0$ le coefficient est positif : c'est l'équation d'un oscillateur harmonique, et l'ion
oscille autour de $z = 0$ à la pulsation
$\surd$
$\omega_{p} = \frac{2q\alpha}{m}$

$\square$

**Question 34**

**Rédaction.** Dans le plan, la force électrique supplémentaire a pour composantes $qE_{x} = q\alpha x$ et
$qE_{y} = q\alpha y$, donc pour affixe $q\alpha(x + iy) = q\alpha Z$ : elle est centrifuge. L'équation de la question 16
devient
$2$
$m\ddot{Z} = -iqB\dot{Z} + q\alpha Z \Leftarrow\Rightarrow \ddot{Z} + i\omega_{0}\dot{Z} - \frac{\omega_{p}}{2}Z = 0$

$2$
puisque $\frac{q\alpha}{m} = \frac{\omega_{p}}{2}$. $\square$

**Question 35**

**Rédaction.** En injectant $Z = Z_{0}e^{-i\omega t}$ avec $Z_{0} /= 0$ :

$2 2$
$-\omega^{2} + i\omega_{0}(-i\omega) - \frac{\omega_{p}}{2} = 0 \Leftarrow\Rightarrow \omega^{2} - \omega_{0}\omega + \frac{\omega_{p}}{2} = 0.$

Le discriminant vaut $\omega_{0}^{2} - 2\omega_{p}^{2}$, strictement positif dès que $\omega_{p} \ll \omega_{0}$ : il existe bien deux solutions
réelles
$\sqrt{\omega^{2} - 2\omega^{2}}$
$\omega \pm$
$\omega_{\pm} = \frac{0 0 p}{2}$

$\sqrt{\omega^{2} - 2\omega^{2}} \sqrt{1 - 2\omega^{2}/\omega^{2}} 2$
Dans la limite $\omega_{p} \ll \omega_{0}$, le développement $0 p = \omega_{0} p 0 \simeq \omega_{0} - \frac{\omega_{p}}{\omega_{0}}$ donne

$2 2$
$\omega_{+} \simeq \omega_{0} - \frac{\omega_{p}}{2\omega_{0}}$ et $\omega_{-} \simeq \frac{\omega_{p}}{2\omega_{0}}$

$\square$

**Question 36**

$2$
**Rédaction.** Décalage de la résonance. La pulsation rapide devient $\omega_{+} \simeq \omega_{0} - \frac{\omega_{p}}{2\omega_{0}}$ : le champ de

$2$
piégeage abaisse la pulsation cyclotron d'une petite quantité $\frac{\omega_{p}}{2\omega_{0}}$, négligeable devant $\omega_{0}$ puisque le

$2$
rapport vaut $\frac{\omega_{p}}{2\omega^{2}} \ll 1$. La mesure de $m/z$ est donc légèrement biaisée, d'un écart relatif $\omega_{p}^{2}/(2\omega_{0}^{2})$

$0$
qu'il faut corriger dans les instruments de haute précision.
Mouvement lent. La seconde solution correspond à un mouvement de rotation dans le plan à
$2$
la pulsation $\omega_{-} \simeq \frac{\omega_{p}}{2\omega_{0}}$, beaucoup plus lente que $\omega_{0}$ (le rapport $\omega_{-}/\omega_{+} \simeq \omega_{p}^{2}/(2\omega_{0}^{2}) \ll 1$). Son

expression est remarquable : avec $\omega_{p}^{2} = \frac{2q\alpha}{m}$ et $\omega_{0} = \frac{qB}{m}$,

$\omega_{-} \simeq \frac{1}{2\omega_{0}} \cdot \frac{2q\alpha}{m} = \frac{q\alpha}{m} \cdot \frac{m}{qB} = \frac{\alpha}{B}$

qui ne dépend ni de $m$ ni de $q$ : c'est le mouvement dit magnétron, une lente dérive commune à tous
les ions, fixée par le seul appareillage ( $\alpha$ et $B$). $\square$

**Commentaire.** Cette indépendance vis-à-vis de $m/q$ est précieuse en pratique : le mouvement
magnétron ne porte aucune information de masse, il est donc identifiable et soustrayable sans
ambiguïté du signal détecté.

électrode de détection, $y = +d/2$
$B\vec = B\vec{e}_{z}$
$\Delta q = -\frac{2q y_{0}}{d}$

$i(t) = \frac{d(\Delta q)}{dt}$

électrode de détection, $y = -d/2$

Figure 6: Questions 37–41 : la détection. L'ion, en spiralant, module la charge induite sur les deux
plaques ; la différence $\Delta q$ est proportionnelle à son ordonnée $y_{0}(t)$, donc oscille à la pulsation du
mouvement. Mesurer la fréquence du courant $i(t)$ revient à mesurer $\omega_{0}$, donc $m/z$.

**Question 37**

**Rédaction.** Le potentiel créé en $\vec{r}_{i}$ par les $N - 1$ autres charges est la somme des potentiels
coulombiens :
$V_{i} = \frac{1}{4\pi\epsilon_{0}} \sum_{j/=i} \frac{q_{j}}{\Vert\vec r_{i} -\vec r_{j}\Vert}$

(on exclut $j = i$ : une charge ponctuelle ne crée pas de potentiel fini en son propre point). $\square$

**Question 38**

**Stratégie.** Écrire les deux sommes et constater qu'elles portent sur les mêmes couples $(i,j)$ avec le
même noyau symétrique $1/r_{ij}$.
**Rédaction.** Notons $r_{ij} = \Vert\vec{r}_{i} - \vec{r}_{j}\Vert = r_{ji}$. Alors

$\sum_{i=0}^{N-1}q_{i}V_{i}^{\prime} = \frac{1}{4\pi\epsilon_{0}} \sum_{i=0 j/=i}^{N-1}\sum \frac{q_{i} q_{j}}{r_{ij}}.$
$\prime$

De même $\sum_{i}^{\prime}q_{i}V_{i} = \frac{1}{4\pi\epsilon_{0}} \sum_{i j/=i}\sum^{\prime}\frac{q_{i} q_{j}}{r_{ij}}$. Dans cette dernière double somme, effectuons le changement

d'indices muets $i \leftrightarrow j$ : elle porte sur l'ensemble des couples ordonnés $(i,j)$ ave $c_{\prime}i /= j$, qui est
globalement invariant par cet échange, et $r_{ji} = r_{ij}$ ; elle devient donc $\frac{1}{4\pi\epsilon0} \sum_{j} \sum_{i/=j} \frac{q_{j}q_{i}}{r_{ij}}$, c'est-à-dire

exactement la première. D'où le théorème de réciprocité

$N-1$
$\sum_{i=0}^{N-1}q_{i}V_{i}^{\prime} = \sum_{i=0}^{\prime}q_{i}V_{i}$

$\square$

**Question 39**

**Rédaction.** Dans la configuration primée, il n'y a pas de charge en $y_{0}$ et les deux plaques, parallèles
et distantes de $d$, sont portées aux potentiels $-V/2$ en $y = -d/2$ et $+V/2$ en $y = +d/2$. Entre deux
plaques planes parallèles, le potentiel est affine en $y$ : $V^{\prime}(y) = ay + b$ avec $V^{\prime}(\pm d/2) = \pm V/2$, ce
qui donne $b = 0$ et $a = V/d$. Donc

$V_{0}^{\prime} = V^{\prime}(y_{0}) = \frac{V y_{0}}{d}$

$\square$

**Question 40**

**Stratégie.** Appliquer le théorème de réciprocité aux trois « objets » (charge ponctuelle, électrode
1, électrode 2) : le membre de droite est identiquement nul.
**Rédaction.** Configuration réelle : $q_{0} = q$ en $y_{0}$, $V_{1} = V_{2} = 0$. Configuration primée : $q_{0}^{\prime} = 0$,
$V_{1}^{\prime} = -V/2$, $V_{2}^{\prime} = +V/2$, et $V_{0}^{\prime} = V y_{0}/d$ (question 39). Le théorème de réciprocité donne

$q_{0}V_{0}^{\prime} + q_{1}V_{1}^{\prime} + q_{2}V_{2}^{\prime} = q_{0}^{\prime}V_{0} + q_{1}^{\prime}V_{1} + q_{2}^{\prime}V_{2} = 0,$
$\{ \}\{ \} \{ \}\{ \}$
$= q\frac{V y0}{d} + \frac{V}{2} (q_{2} - q_{1}) = 0 + 0 + 0$

le membre de droite étant nul car $q_{0}^{\prime} = 0$ et $V_{1} = V_{2} = 0$. En simplifiant par $V /= 0$ :

$\Delta q = q_{2} - q_{1} = -\frac{2q y_{0}}{d}$

Détermination de la fréquence. La charge induite est donc, à chaque instant, proportionnelle
à l'ordonnée $y_{0}(t)$ de l'ion. Or, en régime excité, $y_{0}(t)$ oscille à la pulsation du mouvement dans
le plan, c'est-à-dire $\omega_{0}$ (ou $\omega_{+}$ en présence du piégeage). Le courant qui circule dans le fil reliant
les deux électrodes, $i(t) = \frac{d(\Delta q)}{dt} = -\frac{2q}{d}y\dot_{0}(t)$, est donc un courant sinusoïdal de pulsation $\omega_{0}$ : son
analyse spectrale livre $\omega_{0}$, donc $m/z = eB/\omega_{0}$, sans jamais avoir à collecter l'ion. $\square$

**Commentaire.** Le point remarquable est que la détection est non destructive : l'ion n'est pas
capté, seule son influence électrostatique est mesurée. C'est ce qui autorise à l'observer pendant un
temps long $\tau$ — et la question 20 a montré que c'est précisément ce temps long qui fait la finesse de
la résonance.

**Question 41**

**Rédaction.** Le champ d'excitation est dirigé selon $\vec{e}_{x}$ et créé par des électrodes perpendiculaires
à $x$, portées à une tension élevée (il faut communiquer à l'ion un rayon de l'ordre du centimètre).
Le signal à détecter, lui, est le courant induit par une unique charge élémentaire multipliée par $z$,
c'est-à-dire extraordinairement faible.
Si les électrodes de détection étaient elles aussi perpendiculaires à $x$, elles seraient en regard
direct des électrodes d'excitation : le couplage capacitif entre les deux circuits injecterait dans la
chaîne de mesure un signal parasite à la pulsation $\omega$, de plusieurs ordres de grandeur supérieur au
signal utile, qui serait totalement noyé. En disposant les électrodes de détection perpendiculairement
à $\vec{e}_{y}$, donc orthogonalement aux électrodes d'excitation, on annule au premier ordre ce couplage (par
symétrie, les deux plaques de détection reçoivent la même influence de l'excitation, qui disparaît
donc de la différence $q_{2} - q_{1}$). $\square$

**Question 42**

**Stratégie.** Critère de Shannon–Nyquist : échantillonner à plus du double de la fréquence maximale
présente dans le signal. La fréquence maximale correspond au plus petit $m/z$ du spectre.
**Rédaction.** La fréquence du signal induit par un ion est

$f = \frac{\omega_{0}}{2\pi} = \frac{qB}{2\pi m} = \frac{B}{2\pi} \cdot \frac{e}{m_{u}} \cdot \frac{1}{(m/z)_{u}},$

où $(m/z)_{u}$ est le rapport $m/z$ exprimé en unités de masse atomique. La fréquence la plus élevée
correspond au plus petit $m/z$ du spectre de la figure 2, soit $(m/z)_{u} \simeq 9 \times 10^{2}$. Avec $B = 7$ T et

$e/m_{u} = 10^{8}$ C $\cdot$ k $g^{-1}$ :

$f_{max} = \frac{7 \times 10^{8}}{2\pi \times 9 \times 10^{2}} = \frac{7 \times 10^{8}}{5,7 \times 10^{3}} \simeq 1,2 \times 10^{5}$ Hz $\simeq 120$ kHz$.$

Le critère de Shannon impose $f_{éch} > 2f_{max}$ :

$f_{éch} \gtrsim 2,5 \times 10^{5}$ Hz $\simeq 250$ kHz

ce qui est très accessible à une acquisition numérique courante. $\square$

**Commentaire.** Deux écueils : prendre le plus grand $m/z$ (donc la plus basse fréquence) au
lieu du plus petit, et oublier le facteur $2$ de Shannon. Le calcul est à mener sans calculatrice :
$2\pi \times 900 \simeq 5,7 \times 10^{3}$, et $7/5,7 \simeq 1,2$.

**Question 43**

**Rédaction.** D'après la question 40, la charge induite sur les électrodes vaut $\Delta q = -\frac{2qy_{0}}{d} = -\frac{2zey_{0}}{d}$

: elle est proportionnelle à $z$. À amplitude de mouvement égale — et l'on a vu à la question 25 que
cette amplitude $A = E/2B$ est la même pour tous les ions —, un ion de charge $z$ élevée induit donc
un courant $z$ fois plus intense. Le rapport signal sur bruit de la détection croît comme $z$ : c'est un
avantage distinct de celui de la question 21 (qui portait sur la résolution en fréquence), et il porte
ici sur la sensibilité. $\square$
