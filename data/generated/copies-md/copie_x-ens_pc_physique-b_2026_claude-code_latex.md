# Corrigé — Composition de physique B

X-ESPCI-ENS, concours d'admission 2026 — filière PC, épreuve $n^{o}$ 5

De la topologie dans les ondes : de la matière condensée à El Niño

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le sujet construit, à partir d'un objet de cours — la chaîne de masses
et de ressorts —, la notion d'invariant topologique et son corollaire expérimental, la correspondance
b $\vert$ qo $s$ u $i$ ri $n$ d $($ o- $k$ vuo $a$ vl$/$ ru $2$ em$)$ u $\vert$ e,n.zeoLbnaaepndaderetBiienritIleloreduniictnhe,a;oînnpedueitssroléaivsaleéncteatsugcreeesntt:eoslpaaoculoh-gdaiîeqnluàeedm,eooùlnaolcaaotmoumpautiqrreiuc)ee;(dlrayenlcaahtmiaoîinnqeudedeismdeiésdrpéiescréosemioSpnSoeHsne,

sur les matrices de Pauli et où le vecteur $d\vec(k)$ décrit un cercle dont l'enlacement de l'origine —
un entier $\nu$ — distingue deux phases que la relation de dispersion, elle, ne distingue pas. La partie
II montre que les équations de Saint-Venant en rotation ont exactement la même structure, que
l'équateur est une interface entre deux hémisphères d'invariants opposés, et que les ondes de Kelvin
et de Yanai sont les modes de bord ainsi imposés — d'où El Niño.
Le fil directeur tient en une phrase : deux systèmes peuvent avoir la même relation de dispersion
et des propriétés de bord différentes ; ce qui les sépare n'est pas une grandeur locale mais un entier
global.

**Carte stratégique.** Le rapport du jury de cette session n'est pas publié ; les commentaires cidessous ne lui attribuent rien. Trois remarques :
• Les questions 1 à 6 et 22 à 25 sont du cours strict (chaîne d'oscillateurs, équations de Saint-Venant
linéarisées) : elles doivent être traitées vite et sans faute.
• Les questions 7 et 15 sont la même question posée deux fois ; qui a compris la première (partie
réelle imposée par la réalité de $sin^{2}$, puis choix du signe de $k^{\prime\prime}$ par la décroissance) traite la seconde
en quelques lignes.
• Les questions 11 et 12 sont des questions de commentaire : on y attend une observation (l'échange
$\omega_{1} \leftrightarrow \omega_{2}$ laisse $\omega(k)$ invariante), pas un calcul. C'est elle qui motive toute la section 3.
## Partie I — Chaînes masse-ressort

**1. Chaîne monoatomique**

**Question 1**

**Rédaction.** La masse $n$ est reliée à ses deux voisines par des ressorts de raideur $\beta$. L'allongement
du ressort de droite vaut $u - u$ , celui de gauche $u - - u$ , d'où
$\frac{n+1 n n 1 n}{mu\ddot_{n} = \beta (u_{n+1} - u_{n}) + \beta (u_{n-1} - u_{n}) = \beta (u_{n+1} + u_{n-1} - 2u_{n})}$

$\square$

**Question 2**

**Rédaction.** Avec $u_{n} = U_{0}e^{i(kna-\omega t)}$ : $u\ddot_{n} = -\omega^{2}u_{n}$ et $u_{n\pm1} = e^{\pm ika}u_{n}$. L'équation devient

$-m\omega^{2} = \beta\bigl(e^{ika} + e^{-ika} - 2\bigr) = 2\beta\bigl(coska - 1\bigr) = -4\beta sin^{2}\Bigl(\frac{ka}{2}\Bigr),$

en utilisant $cos2\theta = 1 - 2sin^{2} \theta$ avec $\theta = ka/2$. D'où la relation de dispersion

$\omega(k) = 2\surd\frac{\beta}{m} \vert sin\Bigl(\frac{ka}{2}\Bigr)\vert$

$\square$

**Question 3**

**Rédaction.** $\omega(k)$ ne dépend de $k$ que par $sin^{2}(ka/2)$, de période $2\pi/a$ en $k$. La période centrée sur
l'origine est $\Bigl[ \Bigr]$
$k \in - \frac{\pi}{a}, \frac{\pi}{a}$

Physiquement, deux nombres d'onde différant de $2\pi/a$ donnent les mêmes déplacements $u_{n}$ : le
réseau étant discret, seule compte la phase modulo $2\pi$ d'un site à l'autre. $\square$

**Question 4**

**Rédaction.** Sur $[-\pi/a,\pi/a]$, $\omega$ est arche de sinus redressée : nulle en $k = 0$, croissante,
$\frac{une}{\beta/m}$
maximale en $k = \pm\pi/a$ où $\omega_{max} = 2\surd$ ; la courbe est paire, à tangente horizontale en $k = \pm\pi/a$
et à tangente de pente non nulle en $0$ (cf. figure). $\square$

$2\sqrt{\beta/m}\beta/m$ pente $a\surd$ (son)

$\omega$

$-\pi/a 0 \pi/a$

$k$

Figure 1: Questions 4–6 : relation de dispersion de la chaîne monoatomique sur la première zone
de Brillouin. Le comportement linéaire en $k = 0$ (tangente pointillée) est le régime acoustique ; la
tangente horizontale en bord de zone signale une vitesse de groupe nulle.

**Question 5**

$\sqrt{\beta/m}$
**R** lin **é** é **d** a **a** ir **c** e **t**, **i** l **o** a **n** v**.** itPesosuerd $k$ e p $\rightarrow$ ha $0$ s,e $s$ e $i$ t $n($ l $k$ a $a$ v$/$ i $2$ te$)$ s $\simeq$ se $k$ d $a$ e$/$ g $2$ roduopnecc $\omega$ oïn $\simeq$ ci $a$ dent et v $\vert$ a $k$ le $\vert$ n:t la relation de dispersion est

$c_{s} = \frac{d\omega}{dk}\vert_{k=0} = a\surd\frac{\beta}{m}$

C'est la vitesse du son dans la chaîne. Aux grandes longueurs d'onde ( $\lambda \gg a$), l'onde ne « voit »
plus la discrétisation : la chaîne se comporte comme un milieu continu élastique, non dispersif. $\square$

**Question 6**

**Rédaction.** $\frac{d\omega}{dk} = a\surd\frac{\beta}{m} cos\Bigl(\frac{ka}{2}\Bigr)$ pour $k \in [0,\pi/a]$, donc en $k = \pm\pi/a$ :

$v_{g} = a\surd\frac{\beta}{m} cos\Bigl(\frac{\pi}{2}\Bigr) = 0$

L'énergie ne se propage plus : le mode de bord de zone est une onde stationnaire. En $k = \pi/a$ la
longueur d'onde vaut $2a$ : deux masses voisines vibrent en opposition de phase, et les ondes réfléchies
par chaque cellule interfèrent constructivement en retour (condition de Bragg), ce qui interdit tout
transport. $\square$

**Question 7.1**

$\sqrt{\beta/m}$
**Rédaction.** On impose $\omega = \alpha$ avec $\alpha > 2$. La relation de dispersion s'écrit

$sin^{2} \Bigl(\frac{ka}{2}\Bigr) = \frac{m\omega^{2}}{4\beta} = \frac{\alpha^{2}}{4} > 1.$

Or pour $k$ réel, $\vert sin(ka/2)\vert \leqslant 1$ donc $sin_{\frac{2(ka/}{\beta/m}}2) \leqslant 1$ : aucune solution réelle n'existe. La pulsation
imposée dépasse la coupure $\omega_{max} = 2\surd$ ; il faut donc chercher $k$ dans $\mathbb{C}$, sous la forme $k =$
$k^{\prime} + ik^{\prime\prime}$. $\square$

**Question 7.2**

**Rédaction.** Avec $x = k^{\prime}a/2$ et $y = k^{\prime\prime}a/2$, la formule fournie donne

$sin\Bigl(\frac{ka}{2}\Bigr) = sinx chy + icosx shy.$

Le carré de cette quantité doit valoir $\alpha^{2}/4$, réel positif : $sin(ka/2)$ est donc soit réel, soit imaginaire
pur. S'il était imaginaire pur, son carré serait négatif — exclu. Il est donc réel, et sa partie imaginaire
est nulle :
$cosx shy = 0.$
Comme $k^{\prime\prime} /= 0$ (sinon on retombe sur le cas réel impossible), $shy /= 0$, donc $cosx = 0$, soit $x = \frac{\pi}{2} [\pi]$,

c'est-à-dire $k^{\prime}a/2 = \pi/2 [\pi]$. Dans la première zone de Brillouin :

$k^{\prime} = \pm\frac{\pi}{a}$

(les deux bords de zone, qui décrivent le même mode ; on retiendra $k^{\prime} = \pi/a$). $\square$

**Question 7.3**

**Rédaction.** Avec $cosx = 0$, $sinx = \pm1$, il reste $sin(ka/2) = \pm ch(k^{\prime\prime}a/2)$, d'où

$ch\Bigl(\frac{k^{\prime\prime}a}{2}\Bigr) = \frac{\alpha}{2} > 1,$

ce qui est bien possible, et donne $\Bigl( \Bigr)$
$k^{\prime\prime} = \pm\frac{2}{a} argch \frac{\alpha}{2}$

$ch$ étant paire, les deux signes sont solutions. Le déplacement s'écrit

$i(kna-\omega t) ik^{\prime}na -k^{\prime\prime}na -i\omega t$
$u_{n} = U_{0}e = U_{0} e e e ,$

$-k^{\prime\prime}na$
i(dlpofhnaytustilqe:uemmoednutle: el'setxc $\vert$ i $U$ t $a^{0}$ t $\vert e$ ion est.enP $n$ ou $=$ r $0$ q,ule'amlapsliotluudtieonnerpesetuet pboarsncéreoîetrne sin'édloéifignniamnetntdeloilna ds'oeullrec)e,

• pour $n > 0$ : $e_{-k^{\prime\prime}na} \rightarrow 0$, donc $k > 0$, soit $k =_{\prime}+_{\prime}\frac{2}{a} argch(\alpha/_{\prime}2_{\prime})$ ;
$-k^{\prime\prime}na \prime\prime \prime\prime$
• pour $n < 0$ : $e \rightarrow 0$ quand $n \rightarrow -\infty$ exige $k < 0$, soit $k = -\frac{2}{a} argch(\alpha/2)$.

$\square$

**Question 7.4**

$\prime ik^{\prime}na i\pi n n$
**Rédaction.** Avec $k = \pi/a$, $e = e = (-1)$ , si bien que

$u_{n}(t) = U_{0} (-1)^{n} e^{-\vert k^{\prime\prime}\vert\vert n\vert a} e^{-i\omega t}$

Le profil est donc alterné (deux masses voisines vibrent en opposition de phase) et son enveloppe
$\square$ décroît exponentiellement de part et d'autre de la source, avec la longueur caractéristique $\ell = 1/\vert k^{\prime\prime}\vert$.

$U_{0}$

)é
x
fi
$t 0$
à(
$n$
$u$
$-U_{0}$
$-6 -4 -2 0 2 4 6$
$n$

Figure 2: Question 7.4 : onde évanescente au-delà de la coupure. La phase est bloquée à $k^{\prime} = \pi/a$
(alternance $(-1)^{n}$) et l'enveloppe (pointillés) décroît exponentiellement de part et d'autre de la
masse excitée. Aucune énergie n'est transportée.

**Question 7.5**

**Rédaction.** On parle d'onde évanescente parce que le déplacement ne se propage pas : toutes les
masses oscillent en phase ou en opposition de phase — la phase relative $e^{i\pi n}$ est indépendante du
temps — avec une amplitude qui s'éteint exponentiellement avec la distance. Il n'y a ni front d'onde
qui avance, ni transport d'énergie en moyenne (la vitesse de groupe n'est pas définie, $k$ n'étant pas
réel).
Les deux domaines se lisent sur $\omega_{max}$ :

$\surd \surd$
$0 \leqslant \omega \leqslant 2 \frac{\beta}{m} :$ ondes propagatives $; \omega > 2 \frac{\beta}{m} :$ ondes évanescentes

La chaîne se comporte comme un filtre passe-bas mécanique. $\square$

**2. Chaîne dimérisée : le modèle SSH mécanique**

**Question 8**

**Rédaction.** La maille contient deux masses. Convenons que la masse $2n$ est reliée à la masse $2n+1$
(à sa droite) par le ressort $\beta_{1}$, et à la masse $2n - 1$ (à sa gauche) par le ressort $\beta_{2}$ ; la masse $2n + 1$
est donc reliée à $2n$ par $\beta_{1}$ et à $2n + 2$ par $\beta_{2}$. Il vient

$mu\ddot_{2n} = \beta_{1} (u_{2n+1} - u_{2n}) + \beta_{2} (u_{2n-1} - u_{2n}),$

$mu\ddot_{2n+1} = \beta_{2} (u_{2n+2} - u_{2n+1}) + \beta_{1} (u_{2n} - u_{2n+1}).$

$\square$

$\beta_{1} \beta_{2} \beta_{1} \beta_{2} \beta_{1}$

$u_{2n} u_{2n+1} u_{2n+2}$
maille : $2a$

Figure 3: Question 8 : la chaîne dimérisée SSH. Les raideurs alternent ( $\beta_{1}$ épais, $\beta_{2}$ fin) : la maille
contient deux masses et mesure $2a$. C'est ce doublement de maille qui replie la zone de Brillouin et
ouvre une bande interdite.

**Question 9**

**Stratégie.** Substituer l'ansatz de Bloch ; les voisins hors maille apportent les facteurs de phase
$e^{\pm2ika}$.
**Rédaction.** Posons $\omega_{1}^{2} = \beta_{1}/m$ et $\omega_{2}^{2} = \beta_{2}/m$. Avec $u_{2n} = U_{0}e^{i(2kna-\omega t)}$ et $u_{2n+1} =$
$U_{1}e^{i(2kna-\omega t)}$, on a $u_{2n-1} = U_{1}e^{-2ika}e^{i(2kna-\omega t)}$ et $u_{2n+2} = U_{0}e^{+2ika}e^{i(2kna-\omega t)}$. Les deux équations
donnent, après division par $-me^{i(2kna-\omega t)}$ :

$\omega_{2}^{2}U_{0} = (\omega_{1}^{2} +_{2} \omega_{2}^{2})U_{0 2 +}-_{2ik}\bigl(_{a}\omega_{1}^{2} + \omega_{2}^{2}e_{2}^{-2ika}\bigr)_{2}U_{1},$

$\omega U_{1} = -\bigl(\omega_{1} + \omega_{2}e \bigr)U_{0} + (\omega_{1} + \omega_{2})U_{1}.$

C'est bien un problème aux valeurs propres $\omega^{2}\bigl(_{U}^{U0}\bigr) = D(k)\bigl(_{U}^{U0}\bigr)$ avec
$\frac{1 1}{\Bigl( 2 2 \bigl( 2 2 -2ika\bigr)\Bigr)}$

$\omega_{1} + \omega_{2} - \omega_{1} + \omega_{2}e$
$\frac{1 2 1 2}{2}D(k) = -\bigl(\omega^{2} + \omega^{2}e^{+2ika}\bigr) \omega^{2} + \omega^{2}$

Cette matrice est hermitienne, ce qui garantit des valeurs propres $\omega$ réelles. $\square$

**Question 10**

**Rédaction.** Une solution $\bigl($ n $d$ on n $z$ u $\bigr)$ lle existe si et seulement si $\omega^{2}$ est valeur propre de $D(k)$. Pour

$0 2 2$
une matrice hermitienne $z\bar d_{0}$ , les valeurs propres sont $d_{0} \pm \vert z\vert$. Ici $d_{0} = \omega_{1} + \omega_{2}$ et $z =$

$-\bigl(\omega_{1}^{2} + \omega_{2}^{2}e^{-2ika}\bigr)$, dont le module vérifie

$\vert z\vert^{2} = \bigl(\omega_{1}^{2} + \omega_{2}^{2} cos2ka\bigr)^{2} + \bigl(\omega_{2}^{2} sin2ka\bigr)^{2} = \omega_{1}^{4} + \omega_{2}^{4} + 2\omega_{1}^{2}\omega_{2}^{2} cos(2ka).$

D'où
$\sqrt{\omega^{4} + \omega^{4} + 2\omega^{2}\omega^{2} cos(2ka)}$
$\omega^{2} = \omega_{1}^{2} + \omega_{2}^{2} \pm 1 2 1 2$

$\square$

**Question 11**

**Rédaction.** La relation de dispersion ne dépend de $\omega_{1}$ et $\omega_{2}$ que par les quantités $\omega_{1}^{2} +\omega_{2}^{2}$, $\omega_{1}^{4} +\omega_{2}^{4}$
et $\omega_{1}^{2}\omega_{2}^{2}$, toutes symétriques en $\omega_{1} \leftrightarrow \omega_{2}$. Par conséquent :

les cas $\omega_{1}/\omega_{2} = 2/3$ et $\omega_{1}/\omega_{2} = 3/2$ ont exactement la même relation de dispersion

Mêmes bandes, même bande interdite, mêmes vitesses de groupe : aucune mesure de $\omega(k)$ ne peut
les distinguer. Les deux chaînes sont pourtant physiquement différentes — c'est la même chaîne vue
« en commençant par le ressort fort » ou « par le ressort faible ». Cette différence, invisible dans le
spectre de volume, est précisément ce que la section 3 va capturer par un invariant topologique, et
elle se manifestera par l'existence, ou non, d'un mode de bord. $\square$

**Commentaire.** C'est la question-charnière du problème : elle explique pourquoi tout ce qui
précède ne suffit pas, et pourquoi il faut un objet nouveau. La réponse tient en une ligne de symétrie
— encore faut-il la voir.

**Question 12**

**Rédaction.** La dépendance en $k$ passe par $cos(2ka)$, de période $\pi/a$ (et non $2\pi/a$). La première
zone de Brillouin est donc $\Bigl[ \Bigr]$
$k \in - \frac{\pi}{2a}, \frac{\pi}{2a}$

soit une zone deux fois plus petite que celle de la chaîne monoatomique. C'est la contrepartie exacte
du doublement de la maille dans l'espace direct ( $2a$ au lieu de $a$) : zone de Brillouin et maille sont
réciproques l'une de l'autre. La conséquence est le repliement de bande : l'unique branche de la
chaîne monoatomique, définie sur $[-\pi/a,\pi/a]$, se replie en deux branches sur $[-\pi/2a,\pi/2a]$ — une
branche acoustique et une branche optique. $\square$

**Question 13.1**

$\sqrt{(\omega^{2} + \omega^{2})^{2}} 2 2$
**Rédaction.** En $k = 0$, $cos(2ka) = 1$ et la racine vaut $1 2 = \omega_{1} + \omega_{2}$. Donc

$\omega^{2} = 0$ (branche $-$) ou $\omega^{2} = 2(\omega_{1}^{2} + \omega_{2}^{2})$ (branche $+$)

$\sqrt{2(\omega^{2} + \omega^{2})}$
soit $\omega = 0$ et $\omega = 1 2$ . Le mode $\omega = 0$ est la translation d'ensemble (mode acoustique) ;
le mode $+$ est le mode optique, où les deux masses de la maille vibrent en opposition de phase. $\square$

**Question 13.2**

$\sqrt{(\omega^{2} - \omega^{2})^{2}}$
**Rédaction.** En $k = \pm\pi/(2a)$, $2ka = \pm\pi$ donc $cos(2ka) = -1$ et la racine vaut $1 2 =$
$\vert\omega_{1}^{2} - \omega_{2}^{2}\vert$. Donc

$2 2 2 2 2 \sqrt{2} \sqrt{2}$
$\omega = \omega_{1} + \omega_{2} \pm \vert\omega_{1} - \omega_{2}\vert =\Rightarrow \omega = \omega_{1}$ et $\omega = \omega_{2}$

$\surd$ (l plus grande d $\surd$ e deux étant sur la bran $\surd$ c $+$). Il existe donc une bande interdite entre
$\frac{a}{2} \frac{s}{2} \frac{he}{2}$
$min(\omega_{1},\omega_{2})$ et $max(\omega_{1},\omega_{2})$, de largeur $\vert\omega_{1} - \omega_{2}\vert$ : elle ne se referme que si $\omega_{1} = \omega_{2}$. $\square$

**Question 13.3**

**Rédaction.** Pour $k \rightarrow 0$, $cos(2ka) = 1 - 2k^{2}a^{2} + o(k^{2})$, donc

$\omega_{1}^{4} + \omega_{2}^{4} + 2\omega_{1}^{2}\omega_{2}^{2} cos(2ka) = (\omega_{1}^{2} + \omega_{2}^{2})^{2} - 4\omega_{1}^{2}\omega_{2}^{2}a^{2}k^{2} + o(k^{2}),$

et, en développant la racine,

$\sqrt{2 2 2 2}$
$\sqrt{\cdot\cdot\cdot} 2 2 2 2 2 2 2 2$
$= (\omega_{1} + \omega_{2}) 1 - \frac{4\omega_{1}\omega_{2}a k}{(\omega^{2} + \omega^{2})^{2}} \simeq (\omega_{1} + \omega_{2}) - \frac{2\omega_{1}\omega_{2}a k}{\omega^{2} + \omega^{2}}.$

$1 2 1 2$

D'où, pour la branche acoustique (signe $-$),

$2 2 2 2 2 \surd$
$\omega \simeq \frac{2\omega_{1}\omega_{2} a}{\omega^{2} + \omega^{2}} k =\Rightarrow c = \frac{\omega}{k} = a\omega_{1}\omega_{2} \frac{2}{\omega^{2} + \omega^{2}}$

$1 2 1 2$

$2 2 2 2 2 2 2$
(et pour la branche optique $\omega \simeq 2(\omega_{1} + \omega_{2}) - \frac{2\omega_{1}\omega_{2}a}{\omega_{1}^{2}+\omega_{2}^{2}}k$ , maximale en $k = 0$). $\square$

$\sqrt{\beta/m}$
**Commentaire.** Contrôle utile : pour $\omega_{1} = \omega_{2} = \omega_{0}$, on retrouve $c = a\omega_{0} = a$ , la vitesse
du son de la question 5 — la chaîne dimérisée dégénérée est la chaîne monoatomique.

**Question 13.4**

**Rédaction.** En $k = 0$ : la branche acoustique a pour pente $c$ (donnée ci-dessus, non nulle), la
branche optique a une pente nulle (extremum, développement en $k^{2}$).
En $k = \pm\pi/(2a)$ : dérivons $\omega^{2}$. En notant $R(k)$ le radicande, on a $\frac{d(\omega^{2})}{dk} = \pm\frac{R^{\prime}}{2\surd}_{\frac{(k)}{R(k)}}$ avec

$R$ e $n^{\prime}($ b $k$ o$)$ r $=$ d d$-$ e $4a$ zo $\omega n_{1}^{2}$ e $\omega R_{2}^{2}s=in\left(2\omega k_{2}a-)$, $\omega q_{2}$ u$)i_{2}$ s.'annule bien en $2ka = \pm\pi$. Mais il faut regarder le dénominateur :

$1 2$
$\bullet$ Cas $\omega_{1} /= \omega_{2}$ (gap ouvert). Alors $R /= 0$, le quotient est bien défini et nul, et comme $\omega /= 0$ en
bord de zone,
$\frac{d\omega}{dk} = 0$ en $k = \pm\frac{\pi}{2a}$ pour les deux branches $(\omega_{1} /= \omega_{2})$

Les deux branches arrivent alors horizontalement sur les bords de la bande interdite.
$\bullet$ Cas dégénéré $\omega_{1} = \omega_{2} = \omega_{0}$ (gap fermé). $R$ s'annule simultanément avec $R^{\prime}$ : le quotient est une
forme indéterminée $0/0$ et l'argument précédent ne conclut pas. Il faut alors repartir de l'expression,
qui se simplifie : $\omega^{2} = 2\omega_{0}^{2}\bigl(1 \pm \vert coska\vert\bigr)$, d'où en $ka = \pi/2$ une dérivée $\frac{d(\omega^{2})}{dk} = \mp2a\omega_{0}^{2} /= 0$ : les

deux branches se croisent au bord de zone avec des pentes opposées, non nulles. C'est ce cas que l'on
retrouvera sur le second tracé de la question suivante. $\square$

**Question 14**

**Rédactio** $\surd$ **n** Vo $\surd$ ir a figure. Pour $\omega_{1}/\omega_{2} = 2/3$, les deux branches sont séparées par une bande
$\frac{.}{2} \frac{l}{2}$
interdite $[ \omega_{1}, \omega_{2}]$, qu'elles bordent avec des tangentes horizontales. Pour $\omega_{1}/\omega_{2}\surd 1$, la bande
$\frac{=}{2}$
interdite se referme : les deux branches se rejoignent en $k = \pm\pi/(2a)$ à la valeur $\omega_{1}$, avec un
croisement à tangentes non nulles — on retrouve exactement, après dépliement, l'arche unique de la
chaîne monoatomique de la question 4.

$\omega_{1}/\omega_{2} = 2/3 \omega_{1}/\omega_{2} = 1$

$\sqrt{2}\surd$
$2\omega_{2} \omega_{1}$
**gap**
$\omega \sqrt{2}$
$\omega_{1}$

**gap fermé en bord de zone**
$-\frac{\pi}{2a} 0 \frac{\pi}{2a} -\frac{\pi}{2a} 0 \frac{\pi}{2a}$

$k k$

Figure 4: Question 14 : bandes de la chaîne dimérisée. À gauche, la dimérisation ouvre une bande
interdite que les deux branches bordent à tangente horizontale. À droite, pour $\omega_{1} = \omega_{2}$, le gap se
referme en bord de zone : c'est exactement la chaîne monoatomique, repliée.

$\square$

**Question 15.1**

**Rédaction.** Pour $\omega$ dans la bande interdite, aucun $k$ réel ne convient ; on pose $k = k^{\prime} + ik^{\prime\prime}$.
La relation de dispersion n'a de sens que si $cos(2ka)$ est réel. Avec la formule fournie ( $x = 2k^{\prime}a$,
$y = 2k^{\prime\prime}a$) :
$cos(2ka) = cosx chy - isinx shy,$

dont la partie imaginaire s'annule si $sin(2k^{\prime}a) = 0$ (car $shy /= 0$), soit $2k^{\prime}a = 0 [\pi]$ :

$k^{\prime} = 0$ ou $k^{\prime} = \pm\frac{\pi}{2a}$

$\square$

**Question 15.2**

**Rédaction.** Examinons les deux cas, en notant $C = cos(2ka)$ et $ch(2k^{\prime\prime}a) \geqslant 1$ (avec égalité
seulement si $k^{\prime\prime} = 0$).
$\bullet$ Si $k^{\prime} = 0$ : $C = +ch(2k^{\prime\prime}a) > 1$. Alors le radicande vaut $\omega_{1}^{4} +\omega_{2}^{4} +2\omega_{1}^{2}\omega_{2}^{2}C > (\omega_{1}^{2} +\omega_{2}^{2})^{2}$, donc
la racine dépasse $\omega_{1}^{2} + \omega_{2}^{2}$. La branche $-$ donnerait $\omega^{2} < 0$ (impossible) et la branche $+$ donnerait
$\omega^{2} > 2(\omega_{1}^{2}+\omega_{2}^{2})$, c'est-à-dire une pulsation au-dessus de toute la bande optique — pas dans la bande
interdite. Ce cas est donc à rejeter.
$\bullet$ Si $k^{\prime} = \pi/(2a)$ : $C = -ch(2k^{\prime\prime}a) < -1$. Le radicande vaut alors $\omega_{1}^{4} + \omega_{2}^{4} - 2\omega_{1}^{2}\omega_{2}^{2} ch(2k^{\prime\prime}a) \leqslant$
$(\omega_{1}^{2} - \omega_{2}^{2})^{2}$, donc la racine est inférieure à $\vert\omega_{1}^{2} - \omega_{2}^{2}\vert$ et

$2min(\omega_{1}^{2},\omega_{2}^{2}) \leqslant \omega^{2} \leqslant 2max(\omega_{1}^{2},\omega_{2}^{2}),$
$\sqrt{2} \sqrt{2}$
c'est-à-dire exactement $\omega \in [ \omega_{1}, \omega_{2}]$ : la bande interdite.

seule la solution $k^{\prime} = \frac{\pi}{2a}$ convient

$\square$

**Question 15.3**

$ik^{\prime}(2a) i\pi$
**Rédaction.** Le facteur de phase d'une maille à la suivante vaut $e = e = -1$. Avec $u_{0} = U_{0}$,
le déplacement de la $n$-ième maille est donc

$u_{n} = U_{0} (-1)^{n} e^{-2\vert k^{\prime\prime}\vert na} (n > 0)$

même structure qu'à la question 7.4 : alternance de signe d'une maille à l'autre, enveloppe
exponentiellement décroissante de longueur caractéristique $1/(2\vert k^{\prime\prime}\vert)$. $\square$

**Question 16**

**Rédaction.** Sur le diagramme, les zones où la relation de dispersio $\surd$ n dmet des solutions à $k$ réel
$\frac{a}{2}$
$\surd$ so t les bandes de propag sont les deux bandes $0 \leqslant \omega \leqslant min(\omega_{1},\omega_{2})$ (acoustique) et
$\frac{n}{2} \frac{ation : ce}{2(\omega^{2} + \omega^{2})}$
$max(\omega_{1},\omega_{2}) \leqslant \omega \leqslant \surd 1 2$ (optique). Entre les deux s'étend la bande interdite, où seules
existent des solutions à $k$ complexe (ondes évanescentes, question 15) ; au-dessus de la bande optique
s'étend une seconde région évanescente, analogue à celle de la question 7.5.
$\sqrt{2}$
ddeeufxEernbma $\omega$ en $t^{1}$ du$/$ er $\omega$ s $e^{2}$ se $=$ estt $1$ oe,ussclaehneltanirteg.le:Cui'rlesdstéeplelaarseebualelnspddoeeiniuntxtedrruédgiditmiea,egsra $\omega$ m $\vert\omega$ m $<^{1}$ e$-\omega$ où $\omega e^{2}$ lte $\vert$, $\omega$ ssy'sa $>$ tnènm $\omega$ uel,eees:ttll«e'ogsnaannpsesgpeaerpuetf»e.prmaCseeppeatossilneetsr

$1 2 1 2$
continûment de l'un à l'autre sans le franchir. C'est la signature d'une transition topologique. $\square$

**3. Interprétation topologique**

**Question 17**

**Stratégie.** Identifier terme à terme, en se rappelant que $d_{x}\sigma_{x} + d_{y}\sigma_{y} = \bigl(d_{x} +0 id_{y} d^{x} -0 id^{y}\bigr)$.

**Rédaction.** Le coefficient hors-diagonale supérieur de $D(k)$ vaut

$-\bigl(\omega_{1}^{2} + \omega_{2}^{2}e^{-2ika}\bigr) = -\bigl(\omega_{1}^{2} + \omega_{2}^{2} cos2ka\bigr) + i\omega_{2}^{2} sin2ka,$

qui doit s'identifier à $d_{x} - id_{y}$. Par identification des parties réelle et imaginaire, puis en lisant la
diagonale :

$2 2 \bigl( 2 2 \bigr) 2$
$\frac{d_{0} = \omega_{1} + \omega_{2}, d_{x}(k) = - \omega_{1} + \omega_{2} cos(2ka) , d_{y}(k) = -\omega_{2} sin(2ka)}{2 2 2ika}$

On vérifie que le coefficient inférieur vaut bien $d_{x} + id_{y} = -(\omega_{1} + \omega_{2}e )$. On retrouve au passage
la relation de dispersion : les valeurs propres de $d_{0}I + d\vec \cdot \vec{\sigma}$ sont $d_{0} \pm \Vert d\vec\Vert$, et $\Vert d\vec\Vert^{2} = \omega_{1}^{4} + \omega_{2}^{4} +$
$2\omega_{1}^{2}\omega_{2}^{2} cos2ka$. $\square$

**Question 18**

**Rédaction.** Posons $\theta = 2ka$, qui parcourt $[-\pi,\pi]$ lorsque $k$ parcourt $[-\pi/2a,\pi/2a]$. Alors

$\bigl(dd_{x}\bigr) = \bigl(-0\omega_{1}^{2}\bigr) + \omega_{2 2} \bigl(--csoins\theta\theta\bigr).$

$y$
La trajectoire est donc le cercle de centre $(-\omega_{1}^{2}, 0)$ et de rayon $\omega_{2}^{2}$, parcouru une fois exactement.

origine à l'intérieur du cercle $\Leftarrow\Rightarrow \omega_{1}^{2} < \omega_{2}^{2} \Leftarrow\Rightarrow \omega_{1} < \omega_{2}$

et à l'extérieur si $\omega_{1} > \omega_{2}$. L'angle $\varphi(k)$ est l'angle polaire de $d\vec(k)$ mesuré depuis l'axe $(Ox)$ (voir
figure). $\square$

$d_{y} d_{y}$
$d\vec(k)$
$d\vec(k)$
$\varphi(k) \varphi(k)$
$d_{x} 2 d_{x}$
$-\omega_{1}^{2} -\omega_{1}$

$\omega_{1} > \omega_{2}$ : origine **hors** du cercle $\omega_{1} < \omega_{2}$ : origine **dans** le cercle
$\nu = 0 \nu = 1$

Figure 5: Questions 18–19 : trajectoire de $d\vec(k)$ quand $k$ parcourt la zone de Brillouin. C'est un
cercle de rayon $\omega_{2}^{2}$ centré en $(-\omega_{1}^{2},0)$. Les deux cas de la question 11 — indiscernables par la relation
de dispersion — se distinguent ici sans ambiguïté : l'origine est dedans ou dehors, et cela ne peut
changer sans que le cercle passe par l'origine, c'est-à-dire sans fermer le gap.

**Question 19**

**Rédaction.** Par définition, $\nu = \frac{1}{2\pi} \oint d\varphi$ est le nombre de tours effectués par $d\vec(k)$ autour de

l'origine sur un parcours complet de la zone de Brillouin (indice d'enlacement).
$\bullet$ Si $\omega_{1} > \omega_{2}$, l'origine est extérieure au cercle : $\varphi(k)$ oscille entre deux valeurs extrêmes et
revient à sa valeur initiale sans jamais faire de tour complet, donc

$\nu = 0 (\omega_{1} > \omega_{2})$

$\bullet$ Si $\omega_{1} < \omega_{2}$, l'origine est intérieure : $d\vec$ en fait le tour une fois exactement quand $\theta = 2ka$ parcourt
$[-\pi,\pi]$. L'indice est un entier signé, et le sens de parcours est ici direct avec la paramétrisation de
l'énoncé ( $\theta$ croissant), donc
$\nu = +1 (\omega_{1} < \omega_{2})$

$\nu$ est un entier : il ne peut donc pas varier continûment. Toute déformation continue des
paramètres qui ne fait pas passer le cercle par l'origine — c'est-à-dire qui ne ferme pas la bande
interdite (question 16) — laisse $\nu$ inchangé. C'est en ce sens qu'il est topologique. $\square$
**Commentaire.** Le lien avec la question 16 mérite d'être énoncé explicitement : $\Vert d\vec\Vert = 0$ (le
cercle passe par l'origine) équivaut à $\omega_{1} = \omega_{2}$, seul point où le gap se referme. Fermeture du gap et
changement d'invariant sont un seul et même événement.

**Question 20**

**Rédaction.** La chaîne de droite a $\omega_{1}^{d}/\omega_{2}^{d} > 1$, donc $\nu_{d} = 0$ (question 19), et ce quelle que soit la
partie du graphique.
Pour la chaîne de gauche :
•• ssii $\omega\omega_{1}^{1 g}//\omega\omega_{2}^{2 g} <> 11$ :: $\vert\nu\nu_{g}^{g}=\vert =0$, $1$,dodnocnc $\vert\nu\vert^{g}\nu_{g}--\nu^{d}\nu\vert_{d}=\vert =01$;.
$g g$

Or le graphique des fréquences propres montre précisément des solutions dans la zone blanche (c'est-
$g g$
à-dire dans la bande interdite commune aux deux chaînes) uniquement pour $\omega_{1}/\omega_{2} < 1$, et il y en a
alors une. Le nombre de modes de gap est donc bien

$N = \vert\nu_{g} - \nu_{d}\vert$

C'est la correspondance bord-volume : une grandeur calculée sur le volume infini de chaque côté (les
invariants $\nu$) prédit exactement le nombre de modes localisés à l'interface, sans qu'on ait à résoudre
le problème d'interface. $\square$

**Question 21**

**Rédaction.** La fréquence du mode se situe dans la bande interdite des deux chaînes : de part et
d'autre de l'interface, la solution est donc nécessairement évanescente, du type obtenu à la question
15.3. Le profil est donc :
• alterné d'une maille à la suivante ( $k = \pi/2a$ des deux côtés, donc facteur de phase $e = -1$
$\prime ik^{\prime}(2a)$
par maille). Attention : $n$ indexant les masses, cela fait un changement de signe tous les deux
sites, soit un motif de période $4$ du type $+,+,-,-,+,+,...$ — et non une alternance à chaque
masse. En séparant les deux sous-réseaux,

$u_{2n} = U_{0} (-1)^{n}e^{-2\vert k^{\prime\prime}\vert na}, u_{2n+1} = U_{1} (-1)^{n}e^{-2\vert k^{\prime\prime}\vert na},$

le rapport $U_{1}/U_{0}$ étant fixé par le vecteur propre de $D(k)$ évalué en $k = \pi/(2a) + ik^{\prime\prime}$ ; son signe
décide de la phase du motif ( $+,+,-,-$ si $U_{1}/U_{0} > 0$) ;
• d'amplitude maximale au voisinage de l'interface $n = 0$ ;
• dquécirdoiiffssèarnenttexdpeopnaerntteietllde'mauentrtev(elress $nk_{\prime\prime}\rightarrow$ ne $+$ s $\infty$ ontetpavserless $n$ m $\rightarrow$ êm$-$ es $\infty$, l,esav $\omega$ ec$/$ d $\omega$ eséltoanngtudeiuffrésredn'atst)t.énuation

$1 2$
On parle de mode de bord (ou mode d'interface) parce que l'énergie du mode est concentrée dans une
région de quelques mailles autour de l'interface : le mode n'existe que là. Il ne peut pas s'échapper
dans le volume, puisque sa fréquence tombe dans la bande interdite des deux milieux — aucune onde
propagative ne peut l'emporter. Et il ne peut pas disparaître par une petite perturbation, puisque
son existence est imposée par des entiers. $\square$

$\nu_{g} = 1$ interface $\nu_{d} = 0$

$n$
$u$

$-10 -5 0 5 10$
$n$

$g g$
Figure 6: Question 21 : profil du mode de bord pour $\omega_{1}/\omega_{2} = 0,7$. La fréquence appartient à la
bande interdite des deux chaînes : le mode est piégé à l'interface et s'éteint exponentiellement des
deux côtés. Son existence est imposée par $\vert\nu_{g} - \nu_{d}\vert = 1$.
## Partie II — Ondes équatoriales : états de bord topologiques

**1. Mise en équation**

**Question 22**

**Rédaction.** La première équation, $\frac{\partial h}{\partial t} + div(h\vec{u}) = 0$, est l'équation de conservation de la masse

(équation de continuité) intégrée sur l'épaisseur de la couche : $h$ y joue le rôle d'une masse surfacique
(à densité constante) et $h\vec{u}$ celui d'un flux.

La seconde, $\frac{\partial\vec u}{\partial t} + (\vec{u} \cdot gr\vec ad)\vec{u} = -g gr\vec adh + F\vec_{c}$, est l' **équation d'Euler** (bilan de quantité de

mouvement d'un fluide parfait), écrite dans le référentiel tournant : le membre de gauche est
l'accélération particulaire, le premier terme de droite la force de pression sous forme hydrostatique,
le second la force de Coriolis.
L'ensemble constitue les **équations de Saint-Venant** ( **shallow water**) en rotation. $\square$

**Question 23**

**Rédaction.** $\Omega\vec$ est porté par l'axe des pôles. Au point de latitude $\hat{\ell,}$ la verticale locale $\vec{e}_{z}$ fait avec
$\Omega\vec$ l'angle $\frac{\pi}{2} - \hat{\ell,}$ donc $\Omega\vec \cdot \vec{e}_{z} = \Omega sin\hat{\ell}$ et

$f = 2\Omega sin\hat{\ell}$

À l'équateur, $\hat{\ell} = 0$ donc : le paramètre de Coriolis **s'annule**, et il change de signe en
$\frac{f = 0}{> 0 au}$
changeant d'hémisphère ( $f$ nord, $f < 0$ au sud). C'est ce changement de signe qui fera de
l'équateur une interface. $\square$

**Question 24**

**Rédaction.** Avec $\vec{u} = u\vec{e}_{x}+v\vec{e}_{y}$ (mouvement horizontal), $\vec{e}_{z}\wedge\vec{u} = u(\vec{e}_{z}\wedge\vec{e}_{x})+v (\vec{e}_{z}\wedge\vec{e}_{y}) = u\vec{e}_{y}-v\vec{e}_{x}$.
Donc $F\vec_{c} = -f \vec{e}_{z} \wedge \vec{u}$ a pour composantes

$F_{c,x} = f v, F_{c,y} = -f u, F_{c,z} = 0$

$\square$

**Question 25**

**Rédaction.** On pose $h = H + \eta$ avec $\eta \ll H$, et $u,v$ du premier ordre. Alors $h\vec{u} = H\vec{u} + O(2)$ et
$(\vec{u} \cdot gr\vec ad)\vec{u} = O(2)$ : ces termes sont négligés. Il reste

$\frac{\partial\eta}{\partial t} + H\Bigl(\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y}\Bigr) = 0,$

$\frac{\partial u}{\partial t} = -g\frac{\partial\eta}{\partial x} + f v,$

$\frac{\partial v}{\partial t} = -g\frac{\partial\eta}{\partial y} - f u.$

$\square$

**2. Hypothèse de Lord Kelvin**

**Question 26**

**Rédaction.** Avec $\Psi = \Psi_{0}e^{i(kxx+kyy-\omega t)}$, on substitue $\partial_{t} \rightarrow -i\omega$, $\partial_{x} \rightarrow ik_{x}$, $\partial_{y} \rightarrow ik_{y}$ et $f = f_{0}$ :

$-i\omega\eta_{0} + H i(k_{x}u_{0} + k_{y}v_{0}) = 0 =\Rightarrow \omega \eta_{0} = Hk_{x}u_{0} + Hk_{y}v_{0},$
$-i\omega u_{0} = -igk_{x}\eta_{0} + f_{0}v_{0} =\Rightarrow \omega u_{0} = gk_{x}\eta_{0} + if_{0}v_{0},$
$-i\omega v_{0} = -igk_{y}\eta_{0} - f_{0}u_{0} =\Rightarrow \omega v_{0} = gk_{y}\eta_{0} - if_{0}u_{0}.$

C'est bien $M\Psi_{0} = \omega\Psi_{0}$ avec $\left( \right)$
$0 Hk_{x} Hk_{y}$
$M = \left(ggkkx_{y} -0if_{0} if00 \right)$

$\square$

**Commentaire.** La structure est exactement celle de la question 9 : un problème aux valeurs
propres matriciel paramétré par le vecteur d'onde. Le sujet a construit toute la partie I pour qu'on
reconnaisse ici le même objet — c'est le message central du problème.

**Question 27**

**Rédaction.** On cherche $det(M - \omega I) = 0$ :

$\vert ggkk_{x} --i\omega f -if\omega_{0} \vert = -\omega\bigl(\omega^{2} - f_{0}^{2}\bigr) + gH\omega k_{x}^{2} + gH\omega k_{y}^{2},$
$-\omega Hk_{x} Hk_{y}$

$y 0$

les termes croisés en $if_{0}$ se compensant exactement. En factorisant par $-\omega$ :

$-\omega\Bigl[\omega^{2} - f_{0}^{2} - gH\bigl(k_{x}^{2} + k_{y}^{2}\bigr)\Bigr] = 0.$

D'où les trois branches, avec $k^{2} = k_{x}^{2} + k_{y}^{2}$ :

$\sqrt{f^{2} + gH k^{2}}$
$\omega = 0$ ou $\omega = \pm 0$

$\square$

**Question 28**
$2 2 \sqrt{gH}$
**Rédaction.** Pour $gHk \gg f_{0}$ (haute fréquence, courte longueur d'onde), $\omega \simeq \pm k$ : la relation
devient linéaire, donc non dispersive, de vitesse

$\sqrt{gH}$
$c =$

C'est la célérité des ondes de gravité en eau peu profonde. $\square$

**Question 29**

$\sqrt{f^{2} + c^{2}k^{2}}$
**Rédaction.** Voir la figure. Pour $f_{0} = \pm1$ : deux branches hyperboliques $\omega = \pm 0 x$,
$\vert$ d $\omega$'a $\vert$ s $<$ ym $\vert$ p $f$ to $\vert$.tePs o $\omega$ ur $=f \pm=ck0_{x}$,:sélepsarhéyepseprbaorlelas dbéagnédneèrpelnatteen $\omega$ le $=$ s d $0$ ro;itleess $\omega$ br $=$ anc $\pm$ h $c$ e $k$ s ,n'qauttiesigencernotisjeanmt aeins
$0 0 x$
l'origine — le gap est refermé. $\square$

$\omega$

$f_{0} = \pm1$ **: bandes** $(\pm)$ **de Poincaré**
**bande plate** $(0)$ **: mode géostrophique**
$f0 = 0$ **:** $\omega = \pm ckx$ **(** $+$ **ga** $\vert$ **p** $f_{0}$ **f** $\vert$ **ermé)**

$k_{x}$

$-\vert f_{0}\vert$

Figure 7: Question 29 : relations de dispersion de Saint-Venant en rotation, pour $k_{y} = 0$. La rotation
( $ff_{0}=/=00$ l)eoguavpreseunreefebramnede—inetxeardctiteem $0$ en $<$ t $\vert$ c $\omega$ o $\vert$ m $<$ m $\vert$ e $f_{0}$ la $\vert$ ecnhtarîenelaSbSaHndàe $\omega$ pla $=$ te $\omega$ et. les bandes de Poincaré ; à
$0 1 2$

**Question 30**

**R** $\omega$ **é** $=$ **d** $0$ **a**. **ct** I **i** l **o** n **n**'e**.** xiLstees dboanncdeasucduenePooinndcaerpérvoépraigfiaetnitve $\vert\omega$ d $\vert$ e $\geqslant$ pu $\vert$ l $fs^{0}$ a $\vert$ t,ioent sltaritcrtoeimsieènmtecosomluptriiosne eensttreex $0$ acettem $\vert f_{0}$ e $\vert$ nt:

$0 < \vert\omega\vert < \vert f_{0}\vert :$ bandes interdites

(qdueeujxoubaaintdlaesdiinmteérrdisiatetsiosnydmaéntsrilqauepsa,rt$]0$ ie$,\vert$ I $f_{0}$: $\vert$ e $[$ lelet o$]$ u$-$ vr $\vert fe_{0}$ u $\vert,$ n $0[$ g)a. pL.a rotation joue ici exactement le rô $\square$ le

**3. Le cas équatorial**

**Question 31**

**Rédaction.** Avec $f(y) = \beta y$, le paramètre de Coriolis est positif dans l'hémisphère nord ( $y > 0$) et
négatif dans l'hémisphère sud ( $y < 0$) : il change de signe en traversant l'équateur, où il s'annule.
Or les invariants topologiques valent, d'après le texte, $\{\mathcal{C}^{(-)},\mathcal{C}^{(0)},\mathcal{C}^{(+)}\} = \{2,0,-2\} \times signe(f_{0})$.
De part et d'autre de l'équateur, loin de lui, l'océan se comporte donc comme un milieu homogène
de type « Kelvin » (avec $f_{0}$ localement constant), mais avec des invariants opposés :

nord : $\{2,0,-2\}$ ; sud : $\{-2,0,2\}.$

L'équateur est ainsi l'interface entre deux milieux de topologies différentes — exactement la situation
de la question 20, où la chaîne de gauche et celle de droite avaient $\nu_{g} /= \nu_{d}$. Le passage de l'un à
l'autre est d'ailleurs obligé de fermer le gap, puisque $f = 0$ à l'équateur (question 29).
Conséquence. Par correspondance bord-volume, il doit exister des modes piégés à l'équateur, dont
la fréquence tombe dans la bande interdite des deux hémisphères, en nombre imposé par la variation
de l'invariant. Ces modes ne peuvent pas s'échapper vers les hautes latitudes, et leur existence ne
peut être détruite par aucune petite perturbation. $\square$

**Question 32**

$f$ **Ré** $=$ **d** $\beta$ **a** $y$ **ct** d **io** ép **n** e**.** ndOndeg $y$ a.rdLee $\partial s^{x}$ ys $\rightarrow$ tèm $ike^{x}$ lientéa $\partial r^{t}$ is $\rightarrow$ é d$-$ e $i$ la $\omega$,qumeasitsio $\partial n^{y}$ 2r5esdteeviuennto $\mathcal{M}$ pér $($ a $y$ t$)$ e $\Psi$ ur $(y$ d$)$ e $=$ d $\omega$ ér $\Psi$ iv $($ a $y$ t$)$ ioanvepcuisque

$\left( 0 Hk_{x} -iH \frac{d}{dy}\right)$

$\mathcal{M}(y) = \left( gk_{x} 0 i\beta y \right)$

$\left(-ig\frac{d}{dy} -i\beta y 0 \right)$

(chaque équation a été multipliée par $+i$, ce qui envoie $H\partial_{y}v$ sur $-iH \frac{d}{dy}$ ; multiplier par $-i$ donnerait
$-\omega\eta$ au premier membre). Contrairement à $M$ en question 26, $\mathcal{M}$ n'est pas hermitien tel qu'il est
écrit : $\mathcal{M}_{12} = Hk_{x}$ alors que $\mathcal{M}_{21} = gk_{x}$, et $\mathcal{M}_{13} Hd/dy$ alors que $\mathcal{M}_{31} = -igd/dy$ ; il le
$\frac{= -i}{g/H}$
nvdauelvmeiueénrrsidqrpuareiotpmaraepsirsèdsu'onlpaoérpreéanrtaeoturemru,ardlidosinaffttéiolreensnutsioseluluemtliloeantr $\eta$ sicl $\rightarrow$ oiecla $\surd$ leinsée $y$ s:p $\eta$ lre,èspinrduoetbi $y$ llèem $=$ icei $0$.essCtonedtenvp'erenéscutispuélnmusepnruotnbleelèsmmmaetoardiucexes

de bord. $\square$

**Question 33**

**Rédaction.** Sur la figure, entre la bande basse (Rossby, quasi géostrophique) et la bande haute
(dbPeauossxinecbàarraléan)cb—haensdc'qeeushita-tàur-tadevireleorsrdesnqatnuselel $k$ agabppaanrddceeoupinrattret $\mathbb{R}$ rde:nitep $0$ ar $<$ t, $\omega$ c'e $<$ st $\vert$- $fà^{0}$- $\vert$ didrue pquroibrleèlmieentàc $f$ onctoinnûstmanentt—laobnavnodiet

$x$

l'onde de Kelvin $(\omega = k_{x}c)$ et l'onde de Yanai

Ces deux modes sont unidirectionnels : leur vitesse de groupe $d\omega/dk_{x}$ est positive sur toute la
traversée — ils vont vers l'est, et seulement vers l'est. Ce sont eux les modes topologiques recherchés
: ce sont les seuls dont la fréquence traverse la bande interdite des deux hémisphères, et ils sont
piégés autour de $y = 0$.
Ce compte de $2$ est cohérent avec la variation de l'invariant : l'invariant du gap change de signe
en traversant l'équateur (il vaut $\pm2$ selon l'hémisphère pour les bandes dispersives, $0$ pour la bande
g $\vert0$ éo$-$ st $($ r $\mp$ op $2$ h$)\vert$ iq $=$ ue $2$)., Cet'edsetulxe bstarnicdtesanaadljoagcueentdees blaorqduaensttiounn 2m0ê,moùe g $\vert\nu$ ap$-$ on $\nu$ t $\vert$ ddesoninnvaaitrialentnsoqmubirdeiffdèermenotddees
$g d$
d'interface. $\square$

**Commentaire.** La conclusion physique mérite d'être soulignée : l'existence des ondes de Kelvin
et de Yanai n'est pas un accident de la géométrie terrestre. Elle est imposée par le changement de
signe de $f$ à l'équateur, et donc robuste — c'est ce qui explique leur rôle si régulier dans la dynamique
du Pacifique.

**Question 34**

**Rédaction.** Posons $A = \frac{\beta}{c}(2n+1) > 0$ (avec $n \in \mathbb{N}^{\ast}$, $\beta > 0$, $c > 0$). Alors $\omega = \frac{-\beta k_{x}}{k^{2} + A}$ et la vitesse

$x$
de phase vaut
$v_{\varphi} = \frac{\omega}{k_{x}} = \frac{-\beta}{k^{2} + A} < 0$

$x$
Le dénominateur $k_{x}^{2} + A$ est strictement positif quel que soit $k_{x}$, et $\beta > 0$ : la vitesse de phase est
donc toujours négative, c'est-à-dire dirigée vers les $x$ décroissants — vers l'Ouest, et ce quelle que
soit la longueur d'onde. $\square$

**Question 35**

**Rédaction.** Dérivons :
$2 2$
$v_{g} = \frac{d\omega}{dk_{x}} = -\beta \frac{(k_{x} + A) - k_{x}(2k_{x})}{(k^{2} + A)^{2}} = \beta \frac{k_{x} - A}{(k^{2} + A)^{2}}.$

$x x$
Le signe de $v$ est donc celui de $k^{2} - A$ :
$\frac{g x}{v_{g} < 0 (vers l'Ouest) si \vert k_{x}\vert < , v_{g} > 0 (vers l'Est) si \vert k_{x}\vert >}\sqrt{A} \sqrt{A}$

$\sqrt{A} \surd$
Le changement de signe a lieu en $\vert k_{x}\vert = = \frac{\beta(2n + 1)}{c}$, soit une longueur d'onde critique

$\lambda_{c} = \surd_{\frac{\pi}{A}} = 2\pi \frac{c}{\beta (2n + 1)}$
$2 \surd$

Conclus $\surd$ i physique. Un paquet d'ondes de Rossby de grande longueur d'onde ( $\lambda > \lambda_{c}$, donc
$\vert$ llao $kn^{x}$ t $\vert$ grua $<$ enusr $p^{\frac{on}{A}}$ sord)t'eotnrvdaeenr,sspplo'hEratssete.seoLtnaénépenhregarigseeie,voevylelaergs,evln'aOt tduooeusnjtcou;ernusnsveenprsasqolup'Oeptousedésest.p(eqtuiteestlioonng3u4e)ur: dp'oounrdele(s $\lambda$ co $<$ ur $\lambda$ te $\square^{c}$ s)

$v_{g} > 0$ : Est

$\sqrt{A} \sqrt{A} k^{x}$
$- +$

$\omega(k_{x})$ (Rossby)
$v_{g} < 0$ : Ouest $v^{g} = d\omega/dk^{x}$

Figure 8: Questions 34–35 : ondes de Rossby. La vitesse de phase $\omega/k_{x}$ est négative pa $\surd$ rt t
$\frac{ou}{A}$
(apur-odpelaàgadteiolna ldoengpuheausredv'oernsdel'Ocruiteisqtu),e m $\lambda$ a,isl'élnaervgitieesrseemdoentgerovuerpsel'cEhsatn.ge de signe en $\vert k_{x}\vert =$ :
$c$

**Question 36**

**Rédaction.** L'onde de Kelvin possède trois propriétés que ne partage aucun autre mode : elle est
non dispersive ( $\omega = ck_{x}$, donc $v_{\varphi} = v_{g} = c$ pour toute longueur d'onde : un paquet d'ondes se
propage sans se déformer) ; elle est strictement unidirectionnelle, dirigée vers l'Est ( $c > 0$) ; et elle
est piégée à l'équateur, son amplitude décroissant exponentiellement avec la latitude.
Lors d'un épisode El Niño, l'affaiblissement des alizés — qui, normalement, poussent les eaux
chaudes de surface vers l'ouest du Pacifique — relâche cette accumulation. La perturbation de
hauteur d'eau ainsi créée dans le Pacifique ouest est prise en charge par l'onde de Kelvin équatoriale,
qui la transporte intégralement (pas de dispersion) et sans fuite latérale (mode piégé) d'ouest en est,
sur toute la largeur du Pacifique.
Arrivée au large du Pérou, l'onde rencontre la côte américaine, qui l'arrête : ne pouvant
poursuivre vers l'est, l'eau chaude qu'elle transporte s'accumule contre le continent. La thermocline
s'y approfondit, ce qui interrompt la remontée d'eaux froides profondes (l'upwelling) qui caractérise
habituellement cette côte — d'où le réchauffement anormal des eaux de surface péruviennes,
signature d'El Niño. $\square$

**Commentaire.** La boucle du problème se referme ici : c'est parce que l'onde de Kelvin est
un mode topologique de bord qu'elle est unidirectionnelle et insensible aux irrégularités du bassin
océanique — et c'est cette robustesse-là qui lui permet de traverser un océan entier sans se disperser
ni rebrousser chemin.
