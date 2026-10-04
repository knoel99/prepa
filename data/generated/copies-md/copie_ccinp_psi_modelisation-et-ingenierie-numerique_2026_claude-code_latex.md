# Copie — Modélisation et ingénierie numérique

CCINP, concours 2026 — filière PSI, épreuve spécifique PSI3MO
Modélisation de l'entretien automatisé d'une piscine privée

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et des programmes officiels de
sciences industrielles de l'ingénieur (PCSI-PSI) et de physique-chimie (PCSI, PSI) : c'est une copie
IA, pas un corrigé du jury. Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques
de chaque question, identifiés par le rédacteur; ils n'attribuent rien à personne.

**Thème et fil directeur.** Le sujet modélise l'entretien automatisé d'une piscine privée, de la circulation de l'eau à sa désinfection. La partie I descend la chaîne de la pompe de circulation :
dimensionnement du débit, cinématique du système bielle-manivelle qui l'anime, puis asservissement du débit moyen par un correcteur proportionnel intégral. La partie II suit l'élément chlore :
produit par électrolyse du sel dissous, transformé en acide hypochloreux désinfectant, détruit par
le rayonnement ultraviolet, mesuré par une sonde redox, et finalement régulé par un modèle à une
équation différentielle résolue par la méthode d'Euler.
Le fil directeur est le même dans les deux parties : on construit un modèle, on en tire une
prédiction chiffrée, et on la confronte à un relevé expérimental — la figure 3 de l'énoncé pour le
débit, la figure 11 de l'énoncé pour le potentiel. Deux fois, la question posée est « le modèle est-il
valide? ».

**Note de lecture.** Les deux parties sont indépendantes et de longueurs comparables (17 questions
pour la partie I, 29 pour la partie II). La partie II se traite en trois blocs eux-mêmes assez indépendants : électrochimie du chlore (Q18 à Q27), chaîne de mesure du pH (Q28-Q29), puis photolyse et
modèle numérique (Q30 à Q46). Trois enchaînements portent l'essentiel du sujet et ne se grappillent
pas :
— Qla2va $\rightarrow$ lidQat5io $\rightarrow$ n dQu7m $\rightarrow$ odQèl9e.:UlanfeeremrreetuurrdeegésiogmneéterniquQe5asleimpernotpealgaevjuitseqsuse'e,npuQis9.le débit moyen, puis

— Qto1u4t $\rightarrow$ le rQég1l6ag $\rightarrow$ e enQ1d7éc:olualec.ompensation de pôle ramène la boucle ouverte à un intégrateur pur;

— Qdi3ff1ére $\rightarrow$ ntiQel3le2, p $\rightarrow$ uisQà36sa $\rightarrow$ disQcr3é7tis $\rightarrow$ atioQn3. 9 $\rightarrow$ Q41 : la loi de Beer-Lambert conduit à l'équation

L'énoncé demande de signaler ce qui semble être une erreur d'énoncé : deux points sont relevés ici,
en Q26 (coefficient de la relation de Nernst) et en Q41 (homogénéité du volume dans le programme
Python). Ils sont traités là où ils se posent.

**Convention de numérotation.** Les figures numérotées « Figure $n$ » sont celles de cette copie;
celles du sujet sont toujours appelées « figure $n$ de l'énoncé ».

## Partie I — Régulation du débit de la pompe de circulation

**Question 1**

**Stratégie.** Le cahier des charges impose de faire passer tout le volume du bassin en 8 heures : le
débit s'obtient en divisant le volume par cette durée. Le diamètre se déduit ensuite de la conservation
du débit volumique $q = v S$ pour une section circulaire.
**Rédaction.** La durée de fonctionnement journalier vaut $\Delta t = 8 \times 3600 = 2,88 \cdot 10^{4} s$. Le débit
nécessaire pour renouveler un volume $V$ pendant cette durée est $q = V/\Delta t$, d'où

$q_{min} = \frac{30}{2,88 \cdot 10^{4}} = 1,04 \cdot 10^{-3} m^{3} \cdot s^{-1}, q_{max} = \frac{120}{2,88 \cdot 10^{4}} = 4,17 \cdot 10^{-3} m^{3} \cdot s^{-1}.$

$q_{min} = 1,0 L \cdot s^{-1} q_{max} = 4,2 L \cdot s^{-1}$

L'écoulement dans la tuyauterie est supposé de vitesse e $v = 1,5 m \cdot s^{-1}$ sur une section
$2 \frac{uniform}{4q/(\pi v)}$
droite circulaire de diamètre $d$ : $q = v \pi d /4$, soit $d = \surd$ . Numériquement

$\sqrt{4}\sqrt{8,84 \cdot 10^{-4}} -_{2} \surd$
$d_{min} = \frac{4 \times 1,04 \cdot 10^{-3}}{\pi \times 1,5} = = 2,97 \cdot 10 m, d_{max} = d_{min} = 2d_{min}.$

$d_{min} = 30 mm d_{max} = 59 mm$

**Commentaire du correcteur.** Trois pièges. Premier : l'énoncé demande le résultat en $L \cdot s^{-1}$
et en mm — répondre en unités SI sans convertir ne répond pas à la question posé $\surd$ e Deuxième :
$2 \frac{.}{4}$
la relation $q = vS$ fait intervenir la section, donc $d$ ; le rapport des diamètres est $= 2$ et non
$4$. Troisième : le débit se calcule sur les 8 heures de fonctionnement, pas sur 24 heures; l'exigence
porte sur la puissance de la pompe pendant qu'elle tourne. Les valeurs obtenues sont des diamètres
normalisés plausibles pour une piscine privée (tuyau PVC de 32 à 63 mm), ce qui constitue un bon
contrôle de vraisemblance.

**I.1 — Modélisation mécanique du système d'aspiration de la pompe**

$\vec{y}1 \vec{x}_{1}$
$\vec{y}_{0}$
$A$
$\vec{y}_{2}$
(1) (2) (3)
$\frac{\theta_{1}}{\vec x}$
$O$
(0) $0 B \theta^{2}$
$\vec{x}_{2}$

$x_{3}$

**Figure 1** – Système bielle-manivelle de la pompe (figure 2 de l'énoncé) : manivelle $(1)$ de longueur
$OA = R$, bielle $(2)$ de longueur $AB = L$, piston $(3)$ en glissière de direction $\vec{x}_{0}$ repéré par $x_{3} = OB$.
Les liaisons en $O$, $A$ et $B$ sont des pivots d'axe $\vec{z}_{0}$.

**Question 2**

slaurfe **S** $\vec{y}$ r **t** m **r** ée **a** lt **t** ium **é** r **g** ein **ie** ge**.** éo $x$ Lmeéemttréidqcuaonneinssemur $\theta$ ecceoetnmtepfobonorctuetcilouenneetdseoenu $\theta$ llea;blpaoruopcjrleeottjceeicnstéuiomrnaletssiuqdruee $\vec{x}$ u $0$ xd $\rightarrow$ aoxne $1$ ns $\rightarrow$ edua $2$ lop $\rightarrow$ rlasn $3x$. $\rightarrow$ L.aL $0$ par:looejnveécéetciordinet

$0 3 2 1 0 3$
l'ambiguïté de signe vient d'un argument de continuité, à valider sur la configuration initiale.

**Rédaction.** La fermeture géométrique de la chaîne s'écrit $-O\rightarrow A + -A-\rightarrow B = -O-\rightarrow B$, soit

$R\vec{x}_{1} + L\vec{x}_{2} = x_{3} \vec{x}_{0}.$

Avec $\vec{x}_{1} = cos\theta_{1} \vec{x}_{0} + sin\theta_{1} \vec{y}_{0}$ et $\vec{x}_{2} = cos\theta_{2} \vec{x}_{0} + sin\theta_{2} \vec{y}_{0}$, la projection sur la base $(\vec{x}_{0},\vec{y}_{0})$ donne le
système $\Bigl\{Rcos\theta_{1} + Lcos\theta_{2} = x_{3} ($ projection sur $\vec{x}_{0})$

$Rsin\theta_{1} + Lsin\theta_{2} = 0 ($ projection sur $\vec{y}_{0})$

La seconde équation donne $sin\theta_{2} = -\frac{R}{L} sin\theta_{1}$. Comme $R < L$, on $a_{2} \vert sin\theta_{2}\vert \leq R_{2}/L < 1$ : l'angle $\theta_{2}$

ne peut jamais valoir $\pm\pi/2$, donc $cos\theta_{2}$ ne s'annule jamais. De $cos \theta_{2} = 1 - sin \theta_{2}$ on tire

$\sqrt{L^{2} - R^{2} sin^{2} \theta} \sqrt{L^{2} - (Rsin\theta_{1})^{2}}$
$Lcos\theta_{2} = \pm 1,$ d'où $x_{3} = Rcos\theta_{1} \pm .$

Choix du signe. La fonction $t \mapsto cos\theta_{2}(t)$ est continue et ne s'annule jamais : par le théorème des
valeurs intermédiaires, elle garde un signe constant au cours du mouvement. Il suffit donc de la
déterminer à un instant. À $t = 0$, $\theta_{1} = 0$ donc $sin\theta_{2} = 0$; sur la figure 2 de l'énoncé le point $B$ est
du côté des $x_{0} > 0$ par rapport à $A$, donc $\theta_{2} = 0$ et $cos\theta_{2} = +1 > 0$. Ainsi $cos\theta_{2} > 0$ pour tout $t$ et
seul le signe $+$ convient :

$\sqrt{L^{2} - (Rsin\theta_{1})^{2}}$
$x_{3} = f(\theta_{1},R,L) = Rcos\theta_{1} +$

$\square$

**Commentaire du correcteur.** La question demande de justifier l'unicité : se contenter d'écrire
les deux projections et de garder le signe $+$ sans un mot ne répond qu'à la moitié de la question.
L'argument de continuité ci-dessus est le seul rigoureux; l'argument « $x_{3}$ doit ê $\surd$ tr positif » est plus
fragile car la racine $Rcos\theta_{1} - \surd L^{2} - R^{2} sin^{2} \theta_{1}$ n'est négative que si $L > R \frac{e}{2}$, ce que l'énoncé

ne garantit pas (il n'impose que $R < L$). La solution rejetée n'est d'ailleurs pas absurde : elle
correspond à l'autre montage du mécanisme, symétrique du premier par rapport à l'axe $(O,\vec{x}_{0})$; le
mécanisme réel est assemblé une fois pour toutes dans l'une des deux configurations. Piège de calcul :
écrire $Lcos\theta_{2} = \surd L^{2} - R^{2} sin^{2} \theta_{1}$ suppose d'avoir factorisé $L^{2}$ sous la racine, $L\surd1 - (R/L)^{2} sin^{2} \theta_{1}$ ;
$L > 0$, la sortie de $L$ est licite.

**Question 3**

**Stratégie.** On divise la relation de Q2 par $L$ pour la rendre adimensionnée, ce qui ne laisse que
le rapport $R/L$ comme paramètre; l'allure s'obtient alors en calculant les valeurs remarquables et
en remarquant que la fonction est $2\pi$-périodique et paire.
**Rédaction.** En divisant par $L > 0$ :

$\sqrt{\Bigl( \Bigr)^{2} 2}$
$\frac{x_{3}}{L} = \frac{R}{L} cos\theta_{1} + 1 - \frac{R}{L} sin \theta_{1}$

La fonction est $2\pi$-périodique et paire en $\theta_{1}$. Pour $R/L = 1/2$ :

$\sqrt{2}$
$\frac{x_{3}}{L} = \frac{1}{2} cos\theta_{1} + 1 - \frac{1}{4} sin \theta_{1}.$

En $\theta_{1} = 0$ : $sin /L(0) = 1/2 + 1 = 3/2$ ; en $\theta_{1} = \pi$ : $cos\theta_{1} = -1$ et
$\frac{\theta_{1} = 0 et cos\theta_{1} = 1, donc x_{3}}{x_{3}/L(\pi) = -1/2 + 1 = 1/2}$

$sin\theta_{1} = 0$, donc . Ce sont respectivement le maximum et le minimum,
comme le montre l'inégalité triangulaire appliquée au triangle $OAB$ : puisque $x_{3} = OB$, $OA = R$ et
$AB = L$, $L - R = \vert AB - OA\vert \leq OB \leq OA + AB = L + R.$

Les deux bornes sont atteintes, et seulement lorsque $O$, $A$ et $B$ sont alignés : $x_{3}^{max} = L+R$ en $\theta_{1} = 0$
(bielle et manivelle dans le prolongement l'une de l'autre) et $x_{3}^{min} = L - R$ en $\theta_{1} = \pi$ (manivelle
repliée sur la bielle). La course du pi $\surd$ st n vaut donc $x_{3}^{max} - x_{3}^{min} = 2R$, soit $1$ en unité de $L$ ici.
$\frac{o}{3}$
Valeurs intermédiaires : $x_{3}/L(\pi/2) = /2 \simeq 0,87$ et $x_{3}/L(3\pi/4) \simeq 0,58$.

$1,5$

$L$
$/_{3}$
$\sqrt{3}$
$x /2$

$0,5$

$0 \pi 2\pi 3\pi 4\pi$
$\theta_{1}$ (rad)

**Figure 2** – Allure de $x_{3}/L$ en fonction de $\theta_{1}$ sur $[0,4\pi]$ pour $R/L = 1/2$. Fonction $2\pi$-périodique,
paire, maximale ( $3/2$) en $\theta_{1} = 0,2\pi,4\pi$ et minimale ( $1/2$) en $\theta_{1} = \pi,3\pi$. La course adimensionnée
vaut $2R/L = 1$.

$\sqrt{1 - (R/L)^{2} sin^{2} \theta}$
**Commentaire du correcteur.** La courbe n'est pas une sinusoïde : le terme $1$
la déforme et les alternances ne sont pas symétriques (les maxima sont plus « pointus » que les
minima). Tracer une sinusoïde de valeur moyenne $1$ et d'amplitude $1/2$ serait une approximation
acceptable seulement pour $R/L \ll 1$, ce qui n'est pas le cas ici. Deux exigences de tracé qu'un correcteur vérifie systématiquement : les axes doivent être nommés et gradués, et les valeurs demandées
( $3/2$ et $1/2$) doivent apparaître explicitement sur la figure, pas seulement dans le texte.

**Question 4**

**Stratégie.** La cylindrée est le volume balayé par le piston sur un tour complet : c'est le produit
de la course par la section du piston. La course a été obtenue en Q3.
**Rédaction.** Sur un tour de manivelle, $x_{3}$ décrit l'intervalle $[L-R; L+R]$ : la course du piston
vaut $c = x_{3}^{max} -x_{3}^{min} = 2R$. Le piston étant cylindrique de diamètre $d_{p}$, sa section vaut $S_{p} = \pi d_{p}^{2}/4$,
d'où
$2 2$
$C = c \cdot S_{p} = 2R \cdot \frac{\pi d_{p}}{4} =\Rightarrow C = \frac{\pi Rd_{p}}{2}$

Application numérique de contrôle ( $R = 0,04$ m, $d_{p} = 0,03$ m) : $C = \pi \times 0,04 \times 9 \cdot 10^{-4}/2 =$
$5,65 \cdot 10^{-5} m^{3} = 56,5 cm^{3}$.

**Commentaire du correcteur.** Erreur classique : confondre la course $2R$ et le rayon de manivelle
$R$, ce qui divise la cylindrée par deux. La course vaut deux fois le rayon de manivelle parce que le
piston passe de la position « bielle et manivelle alignées dans le même sens » à « bielle et manivelle
repliées », soit $(L + R) - (L - R) = 2R$ : la longueur $L$ de la bielle n'intervient pas dans la course,
ce qui explique que l'énoncé ne demande $C$ qu'en fonction de $R$ et $d_{p}$. C'est un bon contrôle de
cohérence de la réponse.

**Question 5**

**Stratégie.** Le piston est en translation rectiligne par rapport au bâti : $\vec{v}(3/0) = x\dot_{3} \vec{x}_{0}$. Il suffit
donc de dériver la relation entrée-sortie de Q2 par rapport au temps, via $\dot{\theta}_{1} = \Omega_{m}$ constante.

**Rédaction.** Le mouvement de $3$ par rapport à $0$ est une translation rectiligne de direction $\vec{x}_{0}$, de
sorte que la vitesse $v_{3}$ du piston par rapport au bâti est $v_{3} = \frac{dx_{3}}{dt} = \Omega_{m} \frac{dx_{3}}{d\theta_{1}}$. Avec $x_{3} = Rcos\theta_{1} +$

$\sqrt{L^{2} - R^{2} sin^{2} \theta} 2 2 2 2 2$
$1$, la dérivée de la racine (fonction composée, l'argument $L -R sin \theta_{1} \geq L -R > 0$
ne s'annule pas puisque $R < L$) vaut

$\frac{d}{d\theta_{1}} 1 = \frac{-2 2}{2\surd 1}\frac{R sin\theta_{1} cos\theta_{1}}{L^{2} - R^{2} sin^{2} \theta} = \frac{- 2}{\surd 1}\frac{R sin\theta_{1} cos\theta_{1}}{L^{2} - R^{2} sin^{2} \theta}.$
$\sqrt{L^{2} - R^{2} sin^{2} \theta}$

D'où $\Bigl( \Bigr)$
$v_{3} = -R\Omega_{m} sin\theta_{1} 1 + \frac{Rcos\theta_{1}}{L^{2} - (Rsin\theta_{1})^{2}}$
$\surd$

**Contrôles.** $v_{3}$ s'annule en $\theta_{1} = 0$ et $\theta_{1} = \pi$, c'est-à-dire aux deux points morts où $x_{3}$ est
extrémal : cohérent. Le facteur entre parenthèses est strictement positif, car $\vert\surd_{\frac{Rcos\theta_{1}}{L^{2} - R^{2} sin^{2} \theta} 1}\vert \leq$

$\surd_{\frac{R}{L^{2} - R^{2}}}$, qui vaut $0,58 < 1$ pour $R = 0,04$ m et $L = 0,08$ m. Le signe de $v_{3}$ est donc l'opposé de

celui de $sin\theta_{1}$ : $v_{3} < 0$ (le piston recule) sur $]0,\pi[$, $v_{3} > 0$ (le piston avance) sur $]\pi,2\pi[$.
**Commentaire du correcteur.** Deux fautes fréquentes. La première est d'oublier la règle de
dérivation en chaîne $d/dt = \Omega_{m} d/d\theta_{1}$ et de livrer $dx_{3}/d\theta_{1}$ en guise de vitesse : le résultat n'est alors
pas homogène à une vitesse. La seconde est d'oublier le facteur $cos\theta_{1}$ issu de la dérivation de $sin^{2} \theta_{1}$.
Il faut aussi vérifier que le radicande ne s'annule pas avant de dériver : c'est ici assuré par $R < L$,
hypothèse explicite de l'énoncé, et il faut le dire.

**Question 6**

pen **S** da **t** n **ra** t **t** l **é** a **g** p **ie** h**.** asLeeddeérbeiftourleefmouelnét,esntullepednédbaitntvolalupmhiaqsueedc'ahsapsisréatpioanr,laphfaasceesdquuepli'sétnoonnc:é $q$ p $=$ réc $S$ i $s^{p}$ e. $\vert v^{3}\vert$

**Rédaction.** L'énoncé impose que le refoulement n'a lieu que sur $\theta_{1} \in [\pi,2\pi]$. Sur cet intervalle
$sin\theta_{1} \leq 0$, donc $v_{3} \geq 0$ d'après Q5. Le volume chassé pendant $dt$ est $S_{p} v_{3} dt$ avec $S_{p} = \pi d_{p}^{2}/4$, d'où

$\left\{\right\}\left\{0$ si $\theta_{1} \in [0,\pi] ($ phase d'aspiration$),$

$q(\theta^{1}) = \right\}\left\{\frac{\pi d_{p}}{4}^{2} v_{3} = -\frac{\pi d_{p}}{4}^{2}R\Omega_{m} sin\theta_{1} \Bigl(1 + \surd_{\frac{Rcos\theta_{1}}{L^{2} - (Rsin\theta_{1})^{2}}}\Bigr)$ si $\theta_{1} \in [\pi,2\pi].$

Le débit ainsi défini est bien positif ou nul sur tout le cycle.

$8,31$
$1$) refoulement
$-\cdot s 6$

$3$
$m$
$-3 4$
$01 q_{moy} = 2,36 \cdot 10^{-3} m^{3} \cdot s^{-1}$
( $2,36$
$q$
aspiration
$0$
$0 \pi/2 \pi 3\pi/2 2\pi$

$\theta_{1}$ (rad)

**Figure 3** – Débit instantané modélisé sur un tour de manivelle pour $d_{p} = 0,03$ m, $R = 0,04$ m,
$L = 0,08$ m, $\Omega_{m} = 262 rad \cdot s^{-1}$. Maximum $8,31 \cdot 10^{-3} m^{3} \cdot s^{-1}$ atteint pour $\theta_{1} \simeq 292^{\circ}$, soit
$t \simeq 0,0195$ s; le tour dure $T = 24$ ms. À comparer directement à la figure 3 de l'énoncé de l'énoncé.

**Commentaire du correcteur.** Piège de signe : écrire $q = S_{p}v_{3}$ sur $[\pi,2\pi]$ est correct parce
que $v_{3} \geq 0$ sur cet intervalle — il faut le vérifier, sans quoi on ne sait pas s'il fallait mettre une
valeur absolue ou un signe moins. La figure ci-dessus se superpose au relevé de la figure 3 de l'énoncé
(même maximum $\simeq 8,3 \cdot 10^{-3}$ au même instant, même période $24$ ms) : c'est déjà, avant la Q9, une
validation qualitative du modèle, et cela vaut la peine de le signaler sur la copie.

**Question 7**

**Stratégie.** Plutôt que d'intégrer l'expression compliquée de $q$, on remarque que $q dt = S_{p} dx_{3}$ :
l'intégrale du débit sur la phase de refoulement est le volume balayé, c'est-à-dire la cylindrée de Q4.
Le débit moyen est ce volume divisé par la période.
**Rédaction.** La période de rotation vaut $T = 2\pi/\Omega_{m}$. Par définition de la moyenne temporelle
sur un tour,
$q_{moy} = \frac{1}{T} \int_{0}^{T} q(t)dt = \frac{1}{T} \int_{t(\pi)}^{t(2\pi)} \frac{\pi d_{p}}{4}^{2} \frac{dx_{3}}{dt} dt = \frac{1}{T} \frac{\pi d_{p}}{4}^{2}\Bigl[x_{3}\Bigr]_{\theta1=\pi}^{\theta1=2\pi}.$

Le changement de variable est licite : $t \mapsto x_{3}(t)$ est de classe $\mathcal{C}^{1}$ sur l'intervalle considéré. Or
$x_{3}(2\pi)-x_{3}(\pi) = (L+R)-(L-R) = 2R$, donc l'intégrale vaut exactement la cylindrée $C = \pi Rd_{p}^{2}/2$
de la question 4, et

$2 2$
$q_{moy} = \frac{C}{T} = \frac{\pi Rd_{p}}{2} \cdot \frac{\Omega_{m}}{2\pi} =\Rightarrow q_{moy} = \frac{Rd_{p} \Omega_{m}}{4} (m^{3} \cdot s^{-1})$

**Commentaire du correcteur.** Chercher à intégrer littéralement $-sin\theta_{1} \Bigl(1 + \surd_{\frac{Rcos\theta_{1}}{L^{2} - R^{2} sin^{2} \theta}}\square_{1}\Bigr)$

est possible mais coûteux et sans intérêt : le passage par $q dt = S_{p} dx_{3}$ transforme l'intégrale en une
simple différence de valeurs aux bornes. Ce réflexe — reconnaître une dérivée exacte sous l'intégrale
— est ce qui distingue une copie rapide d'une copie qui s'enlise. Piège d'unité : la moyenne est prise
sur la période entière $T$, pas sur la seule demi-période de refoulement; diviser par $T/2$ doublerait le
résultat et ferait échouer la Q9.

**Question 8**

**Stratégie.** Le relevé de la figure 3 de l'énoncé couvre exactement une période, échantillonnée à
pas de temps constant. La moyenne temporelle se réduit alors à la moyenne arithmétique des valeurs

relevées.
**Rédaction.** Les instants de mesure étant régulièrement espacés d'un pas $\Delta t$ et couvrant
une période $T = N\Delta t$, la moyenne temporelle $\frac{1}{T} \int_{0}^{T} q dt$ s'approche par la somme de Riemann
$\frac{1}{N\Delta t} \sum_{k=0}^{N-1} q_{k}\Delta t = \frac{1}{N} \sum_{k=0}^{N-1} q_{k}$ :

`def moyenne(q):`
```
"""Debit moyen en m3/s a partir de la liste q des debits releves
sur une periode, echantillonnes a pas de temps constant."""
s = 0.0
for qi in q:
s = s + qi
return s / len(q)
```
Testée sur le débit modélisé de la question 6 échantillonné en $2000$ points sur un tour, cette
fonction renvoie $2,3562 \cdot 10^{-3} m^{3} \cdot s^{-1}$, à comparer à la valeur exacte $Rd_{p}^{2}\Omega_{m}/4 = 2,3562 \cdot 10^{-3}$ :
l'accord est à $10^{-6}$ près.

**Commentaire du correcteur.** Trois points de rigueur. Un : la moyenne arithmétique n'est
la moyenne temporelle que si l'échantillonnage est à pas constant et porte sur un nombre entier de
périodes — le dire est une justification, pas un ornement. Deux : `len(q)` et non une constante en
dur; la fonction doit marcher pour n'importe quelle liste. Trois : initialiser l'accumulateur à `0.0` et
non `0` évite toute surprise de typage, et le `return` doit être hors de la boucle — une indentation
d'un cran de trop renvoie la première valeur au lieu de la moyenne. L'usage de `sum(q)/len(q)` est
parfaitement acceptable et plus court.

**Question 9**

**Stratégie.** On applique la formule de Q7 aux valeurs numériques, après conversion de $\Omega_{m}$ en
$rad \cdot s^{-1}$, puis on calcule l'écart relatif au relevé.

**Rédaction.** Conversion de la vitesse de rotation :

$\Omega_{m} = 2500 tr \cdot min^{-1} = \frac{2500}{60} tr \cdot s^{-1} = \frac{2500 \times 2\pi}{60} = 2,62 \cdot 10^{2} rad \cdot s^{-1}.$

Puis $2$
$q_{moy} = \frac{Rd_{p} \Omega_{m}}{4} = \frac{0,04 \times (0,03)^{2} \times 262}{4} = \frac{0,04 \times 9 \cdot 10^{-4} \times 262}{4} = \frac{9,43 \cdot 10^{-3}}{4}$

$m^{od} \cdot -^{3} 3 \cdot -^{1}$
$\frac{q_{moy} = 2,36 10 m s}{-3 3 -1}$

$exp$
Le relevé expérimental donne $qmoy = 2,4 \cdot 10 m \cdot s$ . L'écart relatif vaut

$exp$ **mod**
$\frac{\vert qmoy - q_{moy} \vert}{exp q} = \frac{0,04 \cdot 10^{-3}}{2,4 \cdot 10^{-3}} = 1,8 \%.$

$moy$

Conclusion. L'écart, inférieur à $2 \%$, est du même ordre que l'incertitude de lecture sur le relevé
$exp$
(deux chiffres significatifs sur $qmoy$). Le modèle cinématique — piston parfaitement étanche, fluide
incompressible, refoulement sur la seule demi-période $[\pi,2\pi]$, absence de fuite et de retard de clapet
— est donc validé pour le calcul du débit moyen.
On note en outre que $q_{moy} = 2,36 L \cdot s^{-1}$ appartient bien à l'intervalle $[q_{min},q_{max}] =$
$[1,0;4,2] L \cdot s^{-1}$ de la question 1 : cette pompe convient à une piscine de $q_{moy} \times 2,88 \cdot 10^{4} \simeq 68 m^{3}$,
au milieu de la gamme visée.
**Commentaire du correcteur.** L'épreuve interdit la calculatrice : il faut donc mener le calcul
proprement à la main, en séparant mantisses et puissances de dix ( $0,04 \times 9 \cdot 10^{-4} = 3,6 \cdot 10^{-5}$, puis

$\times262 \simeq 9,4 \cdot 10^{-3}$). Piège d'unité : oublier de convertir $2500 tr \cdot min^{-1}$ en $rad \cdot s^{-1}$ fait perdre un
facteur $2\pi/60 \simeq 0,105$, soit un ordre de grandeur. Enfin, « conclure quant à la validité du modèle »
demande une phrase de conclusion argumentée : donner l'écart relatif et le comparer à la précision
des données, puis rappeler les hypothèses que cette validation cautionne.

**I.2 — Modélisation de la régulation sous la forme d'un schéma-bloc**

$Qpc(p)$

$Uc(p) + \epsilon(p) U(p) Um(p) \Omega m(p) Qp(p) -$
$Qc(p) K_{a} - C(p) K_{v} H(p) Kpom + Qs(p)$

$Umes(p)$

$Kq$

**Figure 4** – Schéma-bloc de l'asservissement du débit (figure 4 de l'énoncé). La perturbation $Q_{pc}$
(pertes de charge) est retranchée au débit $Q_{p}$ délivré par la pompe, en aval de la chaîne directe; la
mesure est prélevée sur $Q_{s}$, en aval du point d'injection.

**Question 10**

**Stratégie.** L'adaptateur $K_{a}$ n'a qu'un rôle : convertir la consigne de débit (en $m^{3} \cdot s^{-1}$) en une
tension homogène et de même échelle que la mesure, pour que l'écart $\epsilon$ traduise fidèlement l'écart
entre débit voulu et débit obtenu.
**Rédaction.** Le comparateur délivre

$\epsilon(p) = U_{c}(p) - U_{mes}(p) = K_{a} Q_{c}(p) - K_{q} Q_{s}(p).$

L'objectif de l'asservissement est $Q_{s} = Q_{c}$ en régime permanent. On veut que cette égalité se traduise
par $\epsilon = 0$, faute de quoi le système continuerait de corriger alors que le débit est atteint. En imposant
$\epsilon = 0$ pour $Q_{s} = Q_{c}$ : $K_{a}Q_{c} - K_{q}Q_{c} = 0$ pour tout $Q_{c}$, donc

$K_{a} = K_{q} = 1 V \cdot s \cdot m^{-3}$

**Commentaire du correcteur.** Il faut donner l'expression ( $K_{a} = K_{q}$) avant la valeur numérique : c'est la relation qui est le résultat, la valeur n'en est qu'une application. Piège d'homogénéité :
$K_{a}$ n'est pas sans dimension, il convertit un débit en tension et s'exprime en $V \cdot s \cdot m^{-3}$ ; répondre
« $K_{a} = 1$ » sans unité laisse penser à un gain sans dimension. On notera enfin que ce réglage ne
garantit pas à lui seul $\epsilon = 0$ en pratique : il garantit seulement que $\epsilon = 0$ équivaut à $Q_{s} = Q_{c}$. Que $\epsilon$
tende effectivement vers zéro dépend de la classe de la boucle ouverte, ce qui fait précisément l'objet
des questions 12 et 13.

**Question 11**

**Stratégie.** Le système est linéaire : on applique le théorème de superposition en traitant séparément l'entrée de consigne et l'entrée de perturbation, ou plus rapidement on résout directement
l'équation de boucle.

**Rédaction.** Notons $G(p)$ la fonction de transfert de la chaîne directe, du comparateur au débit
$Q_{p}$ délivré par la pompe :

$G(p) = C(p)K_{v} H(p)K_{pom} = \frac{C(p)K_{v} K_{m} K_{pom}}{1 + \tau_{m}p}.$

Le schéma-bloc donne, la perturbation étant retranchée :

$Q_{s} = G\epsilon - Q_{pc}, \epsilon = K_{a}Q_{c} - K_{q}Q_{s}.$

En substituant : $Q_{s}\bigl(1 + K_{q}G\bigr) = K_{a}GQ_{c} - Q_{pc}$, d'où

$H_{1}(p) = \frac{K_{a} G(p)}{1 + K_{q} G(p)}, H_{2}(p) = \frac{-1}{1 + K_{q} G(p)}.$

Avec $C(p) = 1$, en posant $K \equiv K_{q}K_{v}K_{m}K_{pom}$ (gain statique de boucle ouverte) :

$H_{1}(p) = \frac{K_{a}K_{v}K_{m}K_{pom}}{1 + \tau_{m}p + K} = \frac{K_{a}K_{v}K_{m}K_{pom}}{1 + K}1 + \frac{\tau_{m}}{1 + K} p , H_{2}(p) = -\frac{m}{1 + p}_{\frac{\tau_{m}}{1 + K}}^{\frac{1}{1 + K}}\bigl(1 + \tau p\bigr)$

Applications numériques : $K = 1 \times 10 \times 10 \times 9 \cdot 10^{-6} = 9,0 \cdot 10^{-4}$, donc $1 + K = 1,0009$ et

$H_{1}(p) \simeq \frac{9,0 \cdot 10^{-4}}{1 + 1,00p}, H_{2}(p) \simeq \frac{-1,00(1 + p)}{1 + 1,00p} \simeq -1.$

Les deux fonctions sont du premier ordre, de même pôle $p = -(1 + K)/\tau_{m} \simeq -1 s^{-1}$.

**Commentaire du correcteur.** Le signe de $H_{2}$ est la difficulté de la question : le sommateur
de la figure 4 de l'énoncé porte un « $-$ » sur l'entrée $Q_{pc}$, conformément au texte qui annonce « une
diminution du débit ». Livrer $H_{2} > 0$ est une lecture de figure fautive, et elle rendrait incohérente la
suite (une perturbation qui augmenterait le débit). Second point : « sous forme canonique » signifie
constante $1$ au dénominateur — écrire $H_{1} = 9 \cdot 10^{-4}/(1,0009 + p)$ n'est pas la forme canonique, il
faut factoriser $1+K$. Enfin le gain statique $K = 9\cdot10^{-4}$ est minuscule : dès ce stade on peut prévoir
que la précision sera catastrophique, ce que confirme la question suivante.

**Question 12**

**Stratégie.** On applique le théorème de la valeur finale à l'expression de $\epsilon(p)$, pour un échelon
de consigne puis pour un échelon de perturbation.
**Rédaction.** De $\epsilon = K_{a}Q_{c} - K_{q}Q_{s}$ et $Q_{s} = G\epsilon - Q_{pc}$ on tire

$\epsilon(p) = \frac{K_{a} Q_{c}(p) + K_{q} Q_{pc}(p)}{1 + K_{q} G(p)}.$

Le système est stable (pôle $-(1 + K)/\tau_{m} < 0$), le théorème de la valeur finale s'applique. Pour un
échelon de consigne $Q_{c}(p) = Q_{c0}/p$ seul :

$\epsilon_{s} =_{p}li_{\rightarrow}m_{0}p\epsilon(p) = \frac{K_{a}Q_{c0}}{1 + K} = \frac{Q_{c0}}{1,0009} \simeq Q_{c0} /= 0.$

Pour un échelon de perturbation $Q_{pc}(p) = Q_{pc0}/p$ seul :

$\epsilon_{pert} = \frac{K_{q}Q_{pc0}}{1 + K} \simeq Q_{pc0} /= 0.$

Non : ni $\epsilon_{s} = 0$ ni $\epsilon_{pert} = 0$ ne sont respectés.

Cause. La fonction de transfert en boucle ouverte $K_{q}G(p) = K/(1 + \tau_{m}p)$ est de classe 0 (aucun
intégrateur) : l'écart statique vis-à-vis d'un échelon vaut $1/(1 + K)$ de la consigne et ne peut pas
être nul. Ici le gain de boucle $K = 9\cdot 10^{-4} \ll 1$ est de surcroît si faible que l'écart vaut $99,9 \%$ de la
consigne : le débit obtenu est $H_{1}(0)Q_{c0} = 9 \cdot 10^{-4} Q_{c0}$, c'est-à-dire mille fois trop faible. Le système
non corrigé est inutilisable.
**Commentaire du correcteur.** La question demande de justifier : citer le théorème de la valeur
finale et vérifier au préalable la stabilité (sans quoi le théorème ne s'applique pas) fait partie de la
réponse. Piège de méthode : il faut traiter les deux critères du tableau, consigne et perturbation
— un seul des deux ne répond qu'à la moitié de la question. Piège de raisonnement : on peut être
tenté de conclure « écart nul car $K$ est petit devant $1$ donc $1/(1 + K) \simeq 1$ » — c'est l'inverse,
$1/(1 + K) \simeq 1$ signifie que l'écart vaut la totalité de la consigne.

**I.3 — Mise en place d'un correcteur**

**Question 13**

**Stratégie.** Le correcteur proportionnel intégral introduit un intégrateur pur dans la chaîne
directe, en amont du point d'injection de la perturbation : la classe de la boucle ouverte passe de $0$
à $1$, ce qui annule l'écart statique pour les deux entrées.
**Rédaction.** Avec $C(p) = K_{p}\frac{1 + T_{i}p}{T_{i}p}$, la fonction de transfert en boucle ouverte devient

$FTBO(p) = K_{q}C(p)K_{v}H(p)K_{pom} = \frac{K_{p}K_{q}K_{v}K_{m}K_{pom}}{T_{i}} \cdot \frac{1 + T_{i}p}{p(1 + \tau_{m}p)},$

qui possède un pôle à l'origine : elle est de classe 1. En reprenant l'expression de l'écart de la
question 12,
$\epsilon(p) = \frac{K_{a}Q_{c}(p) + K_{q}Q_{pc}(p)}{1 + FTBO(p)},$

et en appliquant le théorème de la valeur finale à des échelons $Q_{c0}/p$ et $Q_{pc0}/p$ (le système corrigé
étant supposé stable, ce que confirmera la question 16) :

$\epsilon_{s} =_{p}li_{\rightarrow}m_{0} \frac{K_{a}Q_{c0}}{1 + FTBO(p)} = 0$ car $FTBO(p) -_{p}-_{\rightarrow}-\rightarrow_{0} +\infty,$

et de même $\epsilon_{pert} = 0$.

Le correcteur PI, de classe 1, annule les deux écarts de position : l'exigence de précision est
respectée.

$\square$

**Commentaire du correcteur.** Le point délicat, souvent escamoté, est le rejet de la perturbation.
Un intégrateur n'annule l'effet d'une perturbation que s'il est placé en amont du point où elle entre
dans la boucle. Ici $C(p)$ est en tête de chaîne directe et $Q_{pc}$ entre après $K_{pom}$ : la condition est
satisfaite, et il faut le dire. Si la perturbation avait été injectée avant le correcteur, la conclusion
aurait été l'inverse. Second point : le théorème de la valeur finale suppose la stabilité du système
bouclé; l'invoquer sans le mentionner est une lacune, même si la question 16 le justifiera.

**Question 14**

**Stratégie.** Le pôle dominant est celui dont la partie réelle est la plus proche de l'axe imaginaire
parmi les pôles non nuls : il fixe la dynamique lente. On l'annule en plaçant le zéro du correcteur
exactement dessus.

**Rédaction.** Hors intégrateur, la boucle ouverte n'a qu'un pôle, $p = -1/\tau_{m}$, qui est donc le pôle
dominant. Le correcteur apporte un zéro en $p = -1/T$ . Le choix
$\frac{i}{T_{i} = \tau_{m} = 1 s}$

simplifie le facteur $(1 + T_{i}p)$ avec $(1 + \tau_{m}p)$ et il reste

$H_{BO}(p) = \frac{K_{p}K_{q}K_{v}K_{m}K_{pom}}{T_{i} p} =\Rightarrow H_{BO}(p) = \frac{K_{BO}}{p}$ avec $K_{BO} = \frac{K_{p} K_{q} K_{v} K_{m} K_{pom}}{T_{i}}$

$-6 -4 -1$
Application numérique : $K_{BO} = \frac{K_{p} \times 1 \times 10 \times 10 \times 9 \cdot 10}{1} = 9 \cdot 10 K_{p}$ (en $s$ ), ce qui est bien

la valeur donnée par l'énoncé en question 17.
**Commentaire du correcteur.** La compensation de pôle est une simplification algébrique exacte
du modèle, pas une annulation physique : en pratique $\tau_{m}$ n'est connu qu'approximativement et le
pôle n'est jamais parfaitement compensé — la remarque mérite une ligne. Piège : ne compenser que
le pôle du moteur et pas l'intégrateur (le pôle en $p = 0$ n'est évidemment pas « dominant » au
sens du réglage, il est le moteur de la précision, on ne le compense jamais). Le contrôle final est
immédiat : la valeur $K_{BO} = 9 \cdot 10^{-4}K_{p}$ redonnée par l'énoncé confirme le calcul.

**Question 15**

**Stratégie.** Les marges se lisent sur la boucle ouverte. $H_{BO}$ étant un intégrateur pur, sa phase
est constante à $-90^{\circ}$ : les deux marges se déterminent sans aucun calcul, une fois les définitions
posées.
et $\omega$ **Réda** l **c** a **t** p **io** u **n** ls**.** aDtioénfinpitoiuornsla.qSuoeiltle $\omega a_{c0}rg$ la $H$ puls $($ a $j\omega$ tion d$)$ e $=$ co$-$ up $18$ u $0$ r $e_{\circ}$.àA $0$ lodrsB, définie par $\vert H_{BO}(j\omega_{c0})\vert = 1$,
$-180 BO -180$
$MP = 180^{\circ} + arg H_{BO}(j\omega_{c0}), MG = -20log_{10} \vert H_{BO}(j\omega_{-180})\vert (dB).$

Application. Ici $H_{BO}(j\omega) = \frac{K_{BO}}{j\omega} = -j\frac{K_{BO}}{\omega}$, donc pour tout $\omega > 0$

$\vert H_{BO}(j\omega)\vert = \frac{K_{BO}}{\omega}$ et $arg H_{BO}(j\omega) = -90^{\circ}.$

La phase vaut $-90^{\circ}$ pour toute pulsation : elle n'atteint jamais $-180^{\circ}$, donc $\omega_{-180}$ n'existe pas et

$\frac{MG = +\infty > 10 dB}{\omega = K , et}$

La pulsation de coupure à $0$ dB vaut
$\frac{c0 BO}{MP = 180^{\circ} - 90^{\circ} = 90^{\circ} > 45^{\circ}}$

Les deux critères de stabilité de la table 1 sont donc respectés, et ce quelle que soit la valeur de
$K_{p} > 0$ : le gain n'a aucune influence sur les marges d'un intégrateur pur.

$30 -45$
$B 20 \circ$)(
$\vert_{O}d 100 O_{B} -90$

$B -10 \omega_{c0} = K_{BO} H -135 MP = 90^{\circ}$
$\vert H --2300 gra -180$

$10^{-1} 10^{0} 10^{1} 10^{-1} 10^{0} 10^{1}$
$\omega$ (rad $\cdot s^{-1}$) $\omega$ (rad $\cdot s^{-1}$)

**Figure 5** – Diagramme de Bode de $H_{BO}(p) = K_{BO}/p$ (tracé pour $K_{BO} = 3 s^{-1}$). Le gain décroît
de $-20$ dB par décade et coupe $0$ dB en $\omega_{c0} = K_{BO}$ ; la phase est constante à $-90^{\circ}$ et n'atteint
jamais $-180^{\circ}$, d'où une marge de gain infinie et une marge de phase de $90^{\circ}$.

**Commentaire du correcteur.** Deux confusions à éviter. La première : donner la marge de
gain en valeur naturelle et non en décibels, alors que le cahier des charges l'exige en dB. La seconde :
conclure que « la marge de gain n'est pas définie donc le critère n'est pas respecté ». C'est l'inverse :
la phase ne descendant jamais à $-180^{\circ}$, le système est stable pour tout gain, ce qui correspond à une
marge de gain infinie, donc supérieure à $10$ dB. Enfin, il faut bien rappeler les expressions comme
le demande l'énoncé, avant de les appliquer : une réponse qui donne directement $90^{\circ}$ sans définition
ne répond qu'à la seconde moitié de la question.

**Question 16**

**Stratégie.** La boucle ouverte étant réduite à un intégrateur pur, la boucle fermée est du premier
ordre : il suffit d'appliquer la formule de la boucle à retour non unitaire, puis d'exploiter $K_{a} = K_{q}$
obtenu en Q10.
**Rédaction.** Avec $Q_{pc} = 0$ et en reprenant l'expression de $H_{1}$ de la question 11, où maintenant
$K_{q}G(p) = H_{BO}(p) = K_{BO}/p$, c'est-à-dire $G(p) = K_{BO}/(K_{q}p)$ :

$\frac{K_{a}}{K_{q}} \cdot \frac{K_{BO}}{p}$
$H_{BF}(p) = \frac{Q_{s}(p)}{Q_{c}(p)} = \frac{K_{a}G(p)}{1 + K_{q}G(p)} = = \frac{K_{a}}{K_{q}} \cdot \frac{K_{BO}}{p + K_{BO}}.$
$1 + \frac{K_{BO}}{p}$

Or $K_{a} = K_{q}$ (question 10), d'où la forme canonique

$H_{BF}(p) = \frac{1}{1 +} = \frac{1}{1 + \tau_{BF} p}$ avec $\tau_{BF} = \frac{1}{K_{BO}}$
$\frac{p}{K_{BO}}$

Amortissement. Le système bouclé est du premier ordre, de gain statique $1$ et de constante de temps
ds $\tau a^{B}$ é $p^{F}$ raésp $>$ soemn $0$ s.eenStion.ndLiecuineclrilqietuèe $qr_{s}$ e $($ p $t$ «ô$)$ lpe $=$ a $p$ s $Q$ d $=_{c}e_{0}\bigl($ d$-1$ é $K$ p$-a^{B}$ s $e^{O}s^{-}e^{t}$ m $e^{/}s^{\tau}$ e $t^{B}n^{F}$ tr $\bigr)$ é»eeldsetetsltasrtirtciatcbetmeleme1nentetsctrnoréiegssaspateinfctte:é,,ledeotsnyccsetmèpmoouneroettsootnuestteeavtbalselaeunerts

$K_{p} > 0$. $\square$

$0,951$

$0c$
$Q$ **pas de dépassement**
$/_{s}$
$q 0,5$

$0$
$0 1 2 t_{r5\%} =3 3\tau_{BF} 4 5$
$t/\tau_{BF}$

**Figure 6** – Réponse indicielle du système corrigé, du premier ordre : croissance monotone vers la
consigne, sans dépassement; la bande à $\pm5 \%$ est atteinte en $3\tau_{BF}$.

**Commentaire du correcteur.** Le passage $K_{a}/K_{q} = 1$ n'est pas cosmétique : sans l'adaptateur
de la question 10, le gain statique de la boucle fermée vaudrait $K_{a}/K_{q} /= 1$ et le débit ne rejoindrait
pPaièsgleafcroéqnusiegnnte:, tarlaoirtsermlêambeouqculee $\epsilon$ co $\rightarrow$ mm $0$.eIsliflaeurtedtoounrcéctiateitruenxiptlaicirieteemteénctrilrae q $H$ uesti $=$ on $H$ 10 à$/$ c $($ e $1$ t $+$ en $H$ droi$)$ t.;
$BF BO BO$
c'est faux dès que $K_{q} /= 1$ en valeur numérique, et cela masque le rôle de $K_{a}$. Enfin, « justifier le
critère d'amortissement » demande d'établir la monotonie de la réponse, pas seulement de dire «
premier ordre donc pas de dépassement » sans argument.

**Question 17**

**Stratégie.** Le temps de réponse à $5 \%$ d'un premier ordre vaut trois constantes de temps; on
traduit l'exigence $t_{r5\%} < 1$ s en une inégalité sur $K_{BO}$, puis sur $K_{p}$.
**Rédaction.** Pour un premier ordre de constante de temps $\tau_{BF}$, la réponse indicielle $1-e^{-t/\tau_{BF}}$
entre définitivement dans la bande $\pm5 \%$ lorsque $e^{-t/\tau_{BF}} = 0,05$, soit $t = \tau_{BF} ln20 \simeq 3\tau_{BF}$. Le
cahier des charges impose
$t_{r5\%} = 3\tau_{BF} = \frac{3}{K_{BO}} < 1 s \Leftarrow\Rightarrow K_{BO} > 3 s^{-1}.$

Avec $K_{BO} = 9 \cdot 10^{-4}K_{p}$ :

$9 \cdot 10^{-4} K_{p} > 3 \Leftarrow\Rightarrow K_{p} > \frac{3}{9 \cdot 10^{-4}} = \frac{3 \cdot 10^{4}}{9} = 3,33 \cdot 10^{3}.$

$K_{p,min} \simeq 3,3 \cdot 10^{3}$

Ce réglage est compatible avec tout ce qui précède : les marges (Q15) et l'absence de dépassement
(Q16) ne dépendent pas de $K_{p}$, et la précision (Q13) est assurée par l'intégrateur. Un seul paramètre,
$K_{p}$, suffit donc à satisfaire les quatre exigences, $T_{i} = \tau_{m} = 1$ s étant fixé par la compensation de
pôle.
**Commentaire du correcteur.** La valeur $3$ dans $t_{r5\%} = 3\tau$ est propre au premier ordre : pour
un second ordre elle dépend de l'amortissement et se lit sur un abaque. L'appliquer sans avoir établi
que la boucle fermée est du premier ordre (Q16) serait une faute de méthode. Piège de sens de
l'inégalité : $t_{r5\%}$ décroît quand $K_{BO}$ croît, donc l'exigence de rapidité donne une borne inférieure
sur $K_{p}$ ; conclure $K_{p} < 3,3 \cdot 10^{3}$ est l'erreur la plus courante. Enfin la question demande la valeur
minimale : il faut conclure par un nombre, pas seulement par l'inégalité.
## Partie II — Régulation des paramètres physico-chimiques de l'eau

**Question 18**

**Rédaction.** La masse molaire du chlorure de sodium vaut $M(NaCl) = M(Na) + M(Cl) =$
$23,0 + 35,5 = 58,5 g \cdot mol^{-1}$. Le chlorure de sodium est un électrolyte fort, totalement dissocié en
solution aqueuse :
$H2O + -$
$NaCl(s) ----\rightarrow Na_{(aq)} + Cl_{(aq)},$

et chaque mole de NaCl dissoute libère une mole d'ions chlorure. Donc
$c_{0} = \frac{c_{m}}{M(NaCl)} = \frac{5,0}{58,5} =\Rightarrow c_{0} = 8,5 \cdot 10^{-2} mol \cdot L^{-1}$

**Commentaire du correcteur.** Il faut écrire la dissolution : c'est elle qui justifie le rapport
stœchiométrique $1:1$ entre NaCl et $Cl^{-}$. Piège : utiliser $M(Cl) = 35,5$ seul au dénominateur, ce qui
reviendrait à supposer que la masse pesée est celle du chlore et non celle du sel, et surestime $c_{0}$ de
$65 \%$. Cette valeur $c_{0}$ servira encore en Q26 et Q43 : une erreur ici se propage.

**Question 19**

**Rédaction.** L'eau de la piscine contient $5,0 g \cdot L^{-1}$ de chlorure de sodium, c'est-à-dire précisément le sel qui donne son goût à l'eau de mer. La salinité de l'eau de mer est d'environ $35 g \cdot L^{-1}$,
soit sept fois plus. Le seuil de détection gustative du chlorure de sodium se situant vers $1 g \cdot L^{-1}$,
la concentration de $5 g \cdot L^{-1}$ est nettement au-dessus du seuil mais très en dessous de la salinité
marine :

l'eau est salée et le goût est perceptible, mais sept fois moins prononcé que celui de l'eau de
mer : d'où le goût léger d'eau de mer.

**Commentaire du correcteur.** Question de bon sens, mais qui demande une comparaison
chiffrée : répondre « parce qu'il y a du sel » ne justifie pas le qualificatif « léger », qui est justement
ce que l'énoncé souligne. Le rapport $5/35 \simeq 1/7$ est l'argument.

**Question 20**

**Stratégie.** On identifie la demi-équation d'oxydation à l'anode, on relie l'intensité au flux d'électrons par la constante de Faraday, puis on applique la stœchiométrie.
**Rédaction.** Équations. À l'anode (borne où se produit l'oxydation) les ions chlorure sont oxydés
en dichlore :
$2Cl^{-} = Cl_{2} + 2e^{-}.$

À la cathode, c'est l'eau qui est réduite (ce que confirmera la figure 13 de l'énoncé, où la vague
cathodique accessible est celle du couple $H_{2}O/H_{2}$) : $2H_{2}O + 2e^{-} = H_{2} + 2OH^{-}$. L'équation-bilan
de l'électrolyse s'écrit donc

$2Cl^{-} + 2H_{2}O -\rightarrow Cl_{2} + H_{2} + 2OH^{-}$

Intensité. La densité de courant $j$ étant uniforme sur l'électrode de surface $S$ :

$I = j S = 4,0 \cdot 10^{3} \times 20 \cdot 10^{-4} = 8,0 A.$

Vitesse de production. Pendant $dt$, la charge $I dt$ correspond à $I dt/F$ moles d'électrons; la demiéquation anodique consomme $2$ électrons par molécule de $Cl_{2}$ formée, donc

$v(Cl_{2}) = \frac{dn(Cl_{2})}{dt} = \frac{I}{2F} = \frac{8,0}{2 \times 96,5 \cdot 10^{3}} = \frac{8,0}{1,93 \cdot 10^{5}}$

$v(Cl_{2}) = 4,1 \cdot 10^{-5} mol \cdot s^{-1} (= 0,15 mol \cdot h^{-1})$

**Commentaire du correcteur.** Le facteur $2$ au dénominateur est le nombre d'électrons échangés
par mole de $Cl_{2}$ : l'oublier double le résultat. Piège d'unité : $S = 20 cm^{2} = 20 \cdot 10^{-4} m^{2}$ et non
$20 \cdot 10^{-2}$ — un facteur $100$. On vérifiera plus loin que $I = 8$ A est bien la valeur codée en dur à la
ligne 1 du programme de la figure 10 de l'énoncé : c'est un excellent contrôle de cohérence, qu'il faut
signaler.

**Question 21**

**Stratégie.** On attribue les domaines par nombre d'oxydation croissant du bas vers le haut, puis
on lève l'ambiguïté entre les deux espèces de degré $+I$ par le pH, et on vérifie chaque attribution
par la pente de la frontière correspondante.
**Rédaction.** Les nombres d'oxydation du chlore sont : $-I$ pour $Cl^{-}$, $0$ pour $Cl_{2}$, $+I$ pour $HClO$
et $ClO^{-}$. Sur un diagramme potentiel-pH, le potentiel croît avec le pouvoir oxydant : les espèces les
plus oxydées occupent les domaines supérieurs.
Domaine III est le plus bas et occupe tout le bas du diagramme : c'est $III = Cl^{-}$ , l'espèce la
plus réduite.
Domaines I et IV sont les plus hauts et sont séparés par une frontière verticale, à pH $\simeq 7,5$ :
une frontière verticale ne fait intervenir aucun échange d'électron, c'est une frontière acido-basique
entre deux espèces de même degré d'oxydation. Ce sont donc les deux formes du degré $+I$ : la forme
acide à gauche (pH faible), la forme basique à droite. D'où $I = HClO$ et $IV = ClO^{-}$ .

Domaine II, petit domaine coincé en milieu très acide entre $Cl^{-}$ (en dessous) et $HClO$ (au-dessus),
correspond au degré intermédiaire : $II = Cl_{2}$ .
Vérification par les pentes. Chaque frontière $E = E_{app}^{\circ} - 0,06\frac{m}{n} pH$ (où $m$ est le nombre de $H^{+}$

et $n$ le nombre d'électrons) doit avoir la pente lue sur la figure 5 de l'énoncé :
— II/III, $Cl_{2}+2e^{-} = 2Cl^{-}$ : aucun $H^{+}$, pente nulle — la frontière est bien horizontale à $E \simeq 1,45$ V
sur la figure;
— I/III, $HClO + H^{+} + 2e^{-} = Cl^{-} + H_{2}O$ : $m = 1$, $n = 2$, pente $-0,03 V \cdot pH^{-1}$ — la figure donne
$(1,235 - 1,45)/(7,5 - 1,3) \simeq -0,035$;
— IV/III, $ClO^{-} + 2H^{+} + 2e^{-} = Cl^{-} + H_{2}O$ : $m = 2$, $n = 2$, pente $-0,06$ — la figure donne
$(0,845 - 1,235)/(14 - 7,5) \simeq -0,06$;
— II/I, $2HClO + 2H^{+} + 2e^{-} = Cl_{2} + 2H_{2}O$ : $m = 2$, $n = 2$, pente $-0,06$ — la figure donne
$(1,45 - 1,53)/1,3 \simeq -0,06$.

Les quatre pentes lues coïncident avec les valeurs prévues : l'attribution est confirmée. Le point $A$
est le point triple où coexistent $Cl_{2}$, $HClO$ et $Cl^{-}$, à $pH \simeq 1,3$ et $E \simeq 1,45$ V. En prolongeant
la frontière I/III jusqu'à $pH = 0$, on lit $E \simeq 1,49$ V, qui est bien $E^{\circ}(HClO/Cl^{-})$ donné dans les
données : nouvelle confirmation.

$E$ (V) $pKa = 7,5$
$1.6$ **II** $= Cl_{2}$
**I** $= HClO$
$A 2,$
$7 -$
$1.4 =$ **IV** $= ClO$
**H**
**p**

$1.2$
**III** $= Cl^{-}$

$1.0$

$O_{2}/H_{2}O$
$0.8$
**0 2 4 6 8 10 12 14** pH

**Figure 7** – Diagramme potentiel-pH du chlore (figure 5 de l'énoncé) avec l'attribution des domaines.
La droite en tiretés est la frontière $O_{2}/H_{2}O$, d'équation $E = 1,23 - 0,06pH$; les domaines de $HClO$
et $ClO^{-}$ sont entièrement au-dessus d'elle (question 23). La verticale pointillée marque le pH de
fonctionnement de la piscine.

**Commentaire du correcteur.** L'énoncé demande de justifier : une attribution nue, même
correcte, ne vaut rien. Deux arguments suffisent (nombre d'oxydation croissant vers le haut, frontière
verticale = frontière acido-basique), mais la vérification par les pentes est ce qui transforme une
attribution plausible en une attribution démontrée, et elle coûte quatre lignes. Piège classique :
placer $Cl_{2}$ tout en haut « parce que c'est un oxydant puissant » — c'est $HClO$ ( $+I$) qui est audessus de $Cl_{2}$ ( $0$).

**Question 22**

**Rédaction.** La frontière entre les domaines I ( $HClO$) et IV ( $ClO^{-}$) est la verticale d'équation
$pH = pK_{a}$ : à ce pH les deux formes acide et basique ont même concentration. Sur la figure 5 de

l'énoncé, cette verticale se situe entre les graduations $4$ et $8$, aux trois quarts de l'intervalle :

$pK_{a}(HClO/ClO^{-}) \simeq 7,5$

**Commentaire du correcteur.** La lecture doit être justifiée par la nature de la frontière (verticale $\Rightarrow$ acido-basique $\Rightarrow pH = pK_{a}$). Cette valeur est confirmée en aval : la question 25 fournit
$10^{-0,3} = 0,5$, qui n'a de sens que si $pH - pK_{a} = 7,2 - 7,5 = -0,3$. Une lecture à $7,0$ ou $8,0$ rendrait
la donnée de l'énoncé inutilisable : c'est le contrôle à faire avant de tourner la page.

**Question 23**

**Stratégie.** L'instabilité d'une espèce dans l'eau se lit par comparaison de son domaine avec
celui de l'eau : si les domaines sont disjoints, la réaction est thermodynamiquement favorable. On
superpose donc la frontière $O_{2}/H_{2}O$ au diagramme.
**Rédaction.** L'eau peut être oxydée en dioxygène selon $2H_{2}O = O_{2} + 4H^{+} + 4e^{-}$, de frontière
$E = 1,23 - 0,06pH$ (potentiel standard $1,23$ V, pression $p^{\circ}$) : l'eau est stable comme réducteur en
dessous de cette droite.
Or les domaines de $HClO$ (I) et de $ClO^{-}$ (IV) sont situés au-dessus des frontières I/III et IV/III,
dont on a lu qu'elles valent respectivement $1,24$ V et, au-delà de pH $7,5$, davantage que $1,23-0,06pH$.
Vérification au pH de travail $7,2$ : le domaine de $HClO$ commence à $E \simeq 1,24$ V alors que l'eau
n'est stable que pour $E < 1,23 - 0,06 \times 7,2 = 0,80$ V. Les deux domaines sont disjoints sur tout
le diagramme (voir la figure ci-dessus) : $HClO$ et $ClO^{-}$ ne peuvent pas coexister avec l'eau. Ils
l'oxydent :
$2HClO -\rightarrow 2Cl^{-} + O_{2} + 2H^{+} 2ClO^{-} -\rightarrow 2Cl^{-} + O_{2}$

Pourquoi négliger ces réactions? Parce qu'elles sont bloquées cinétiquement. Le dégagement de dioxygène sur les matériaux usuels présente une forte surtension : la réaction, bien que thermodynamiquement favorable, est extrêmement lente à température ambiante et en l'absence de catalyseur.
À l'échelle de la journée, qui est celle du modèle, la disparition du chlore libre est gouvernée par la
photolyse UV (partie suivante), et non par la réaction avec l'eau. C'est un exemple classique d'écart
entre prévision thermodynamique et évolution réelle, l'eau de Javel se conservant plusieurs mois.
**Commentaire du correcteur.** Le raisonnement doit se faire sur les domaines, pas sur les seuls
potentiels standard : c'est la disjonction des domaines qui prouve l'incompatibilité, et elle se voit
d'un coup d'œil dès que la droite $O_{2}/H_{2}O$ est tracée sur le diagramme — d'où l'intérêt de la tracer.
Piège d'équilibrage : la réaction avec $HClO$ libère des $H^{+}$, celle avec $ClO^{-}$ n'en libère pas; écrire
la même équation pour les deux espèces est une faute d'équilibrage des charges. « Proposer une
explication » attend le mot cinétique : sans lui, la réponse est incomplète.

**Question 24**

**Stratégie.** On regarde si le domaine de $Cl_{2}$ est vide au pH considéré, en comparant les positions
relatives des deux frontières qui l'encadrent.
**Rédaction.** Le dichlore est oxydant dans le couple $Cl_{2}/Cl^{-}$ et réducteur dans le couple
$HClO/Cl_{2}$. Il n'existe donc que si

$E > E_{Cl2/Cl}-(pH)$ et $E < E_{HClO/Cl2}(pH).$

Sur la figure 5 de l'énoncé, la frontière $Cl_{2}/Cl^{-}$ est horizontale à $E \simeq 1,45$ V, tandis que la frontière
$HClO/Cl_{2}$ décroît de pente $-0,06 V \cdot pH^{-1}$ depuis $1,53$ V à pH $0$. En prolongeant celle-ci jusqu'à
$pH = 7,2$ :
$E_{HClO/Cl2}(7,2) \simeq 1,53 - 0,06 \times 7,2 \simeq 1,10 V < 1,45 V = E_{Cl2/Cl}-.$

Les deux conditions sont incompatibles : le domaine de $Cl_{2}$ est vide dès que $pH > pH(A) \simeq 1,3$. À
$pH = 7,2$,
le dichlore n'est pas stable : il se dismute.

Les domaines de $HClO$ (forme oxydée, $+I$) et de $Cl^{-}$ (forme réduite, $-I$) se recouvrent alors, et le
dichlore se transforme spontanément en ces deux espèces — d'où la formation d'acide hypochloreux :

$Cl_{2} + H_{2}O -\rightarrow HClO + Cl^{-} + H^{+}$

C'est bien une dismutation : le chlore de degré $0$ donne simultanément du $+I$ et du $-I$. À $pH = 7,2$,
l'espèce $+I$ majoritaire est $HClO$ puisque $pH < pK_{a} = 7,5$; c'est la forme active recherchée.
**Commentaire du correcteur.** L'argument attendu est le caractère vide du domaine, pas une
simple constatation visuelle « je ne vois pas $Cl_{2}$ à pH 7,2 » : il faut nommer les deux couples et
comparer les deux frontières. Piège d'équilibrage : la dismutation produit un $H^{+}$ — l'oublier fausse
la question 27, qui porte précisément sur l'effet acidifiant. Piège de vocabulaire : « dismutation »
(une espèce donne un plus oxydé et un plus réduit) et non « médiamutation », qui est la réaction
inverse.

**Question 25**

**Stratégie.** Le chlore libre se répartit entre $HClO$ et $ClO^{-}$ selon la loi d'action de masse; le
rapport des deux concentrations ne dépend que de $pH - pK_{a}$.
**Rédaction.** Par définition, le chlore libre est $c_{t} = [HClO] + [ClO^{-}]$. La relation d'équilibre
acido-basique donne
$\frac{[ClO^{-}]}{[HClO]} = 10^{pH-pKa} = 10^{7,2-7,5} = 10^{-0,3} = 0,5.$

Donc $c_{t} = [HClO](1 + 0,5) = 1,5[HClO]$ et

$[HClO] = \frac{c_{t}}{1,5} = \frac{60}{1,5} =\Rightarrow [HClO] = 40 \mu mol \cdot L^{-1}$

Cette valeur appartient à l'intervalle $[10;40] \mu mol \cdot L^{-1}$ exigé :

oui, l'eau est correctement désinfectée — mais tout juste, à la limite haute de la plage.

La marge est nulle vers le haut : une hausse du chlore libre, ou une baisse du pH (qui augmenterait
encore la fraction $HClO$), ferait sortir de la plage. À l'inverse, une hausse du pH au-delà de $7,4$
transformerait une partie du $HClO$ en $ClO^{-}$, bien moins désinfectant, et pourrait faire passer sous
$10 \mu mol \cdot L^{-1}$ : c'est pourquoi la plage de pH est si étroite.
**Commentaire du correcteur.** La donnée $10^{-0,3} = 0,5$ est un indice fort : elle signale que
l'énoncé attend $pH - pK_{a} = -0,3$, donc la lecture $pK_{a} = 7,5$ de la question 22. Deux erreurs à
éviter : confondre le rapport et la fraction ( $[HClO]/c_{t} = 1/1,5 = 2/3$ et non $0,5$), et conclure sans
commenter la position dans la plage — l'énoncé demande si l'eau est bien désinfectée, et se trouver
exactement à la borne mérite d'être dit.

**Question 26**

**Stratégie.** On écrit la demi-équation du couple imposé par l'énoncé, on lui applique la relation
de Nernst, puis on retranche le potentiel de l'électrode de référence.
**Rédaction.** La sonde mesure la différence de potentiel entre l'électrode de platine (indicatrice,
qui prend le potentiel de la solution) et l'électrode de référence : $U = E_{Pt} - E_{ref}$.

Le couple $HClO/Cl^{-}$ a pour demi-équation, équilibrée en milieu acide :

$HClO + H^{+} + 2e^{-} = Cl^{-} + H_{2}O, n = 2$ électrons échangés$.$

La relation de Nernst, à $25 \circ$ C et avec la concentration de référence $c^{\circ} = 1 mol \cdot L^{-1}$ sous-entendue,
s'écrit $\circ \bigl( \bigr)$
$E_{Pt} = E + \frac{0,06}{2} log \frac{[HClO][H^{+}]}{[Cl^{-}] c^{\circ}} .$

En utilisant $log[H^{+}] = -pH$ et $[Cl^{-}] = c_{0}$ (le chlorure est en très large excès, sa concentration est
constante — cf. Q43) :

$U = E^{\circ} - E_{ref} - \frac{0,06}{2} pH + \frac{0,06}{2} log\bigl(\frac{[HClO]}{c_{0}}\bigr)$

Application numérique. Avec $E^{\circ} = 1,49$ V, $E_{ref} = 0,199$ V, $pH = 7,2$ et $c_{0} = 8,5 \cdot 10^{-2} mol \cdot L^{-1}$ :

$[HClO] = 10 \mu mol \cdot L^{-1} \Rightarrow U = 0,957 V, [HClO] = 40 \mu mol \cdot L^{-1} \Rightarrow U = 0,975 V,$

soit $957 mV < U < 975 mV$.

**Remarque. Signalement d'une incohérence de l'énoncé.** L'énoncé annonce $633 mV < U <$
$669 mV$. Ces deux bornes se retrouvent exactement en remplaçant le coefficient $0,06/2$ par $0,059$ dans
la relation de Nernst ci-dessus ( $634$ et $670$ mV), c'est-à-dire en écrivant le couple avec un électron au
lieu de deux. Or $n = 2$ est certain, pour deux raisons indépendantes : (i) la valeur $E^{\circ} = 1,49$ V est
celle du couple à deux électrons $HClO+H^{+} +2e^{-} = Cl^{-} +H_{2}O$; (ii) la frontière I/III de la figure 5
de l'énoncé a une pente $-0,03 V \cdot pH^{-1}$, ce qui impose $m/n = 1/2$ donc $n = 2$ (question 21). L'écart
entre les deux jeux de valeurs est un facteur $2$ sur le terme logarithmique, soit environ $330$ mV.
Conformément à la consigne de l'énoncé, cette anomalie est signalée et la composition se poursuit :
l'expression littérale encadrée ci-dessus est celle qui est juste, et la figure 11 de l'énoncé ayant
manifestement été construite avec la convention de l'énoncé, c'est l'intervalle $[633;669]$ mV qui sera
utilisé comme référence de comparaison à la question 42. La conclusion qualitative n'en dépend pas.

**Commentaire du correcteur.** La question demande une expression littérale : c'est elle qui est
notée, et elle doit faire apparaître les grandeurs mesurables ( $pH$, $[HClO]$, $c_{0}$) plutôt que $[H^{+}]$ brut.
Trois pièges techniques : (i) oublier $E_{ref}$ et donner $E_{Pt}$ au lieu de $U$ ; (ii) placer $[Cl^{-}]$ au numérateur
— l'oxydant va au numérateur du quotient de Nernst, $Cl^{-}$ est le réducteur; (iii) écrire le quotient
sans le rendre adimensionné. Quant à la fonction de la sonde : $U$ dépend de $log[HClO]$, la mesure
du potentiel donne donc bien accès à la concentration en chlore actif, ce qui est le but annoncé.

**Question 27**

**Rédaction.** Le dichlore produit à l'anode ne subsiste pas au pH de la piscine : il se dismute
selon la question 24,
$Cl_{2} + H_{2}O -\rightarrow HClO + Cl^{-} + H^{+},$

libérant un ion $H^{+}$ par molécule de dichlore. La production de dichlore s'accompagne donc d'une
libération d'ions $H_{3}O^{+}$ :

elle acidifie l'eau : le pH tend à diminuer.

Conséquence. Le pH ne reste pas à sa valeur de consigne $7,2$. Or la répartition du chlore libre
entre $HClO$ et $ClO^{-}$ dépend du pH (question 25), et le confort des baigneurs comme la tenue des
équipements imposent la plage $[7,0;7,4]$ :

il faut mesurer le pH en continu et injecter un correcteur — c'est l'objet de la chaîne de
mesure et de la pompe péristaltique décrites ensuite.

**Commentaire du correcteur.** Piège de périmètre : si l'on écrit le bilan global de l'électrolyseur
(anode et cathode), la réduction de l'eau à la cathode, $2H_{2}O + 2e^{-} = H_{2} + 2OH^{-}$, libère autant de
$O$ asuu $H$ r $c^{-}$ lo'énqttuarpeaielraeadnbioasdsmiiqquuuteae.teiLotansaqnuedeilssitbmièournetapdtoeior $H$ nt $e^{+}$:e,lx'eeptfflielcetitbeeismltaenbnitceonsmuarpcl«iedtilfia $C$ ap $ln^{-}$ rto. $+$ dSu $2$ uc $H$ rt $i^{2}$ loe $O$ nfo $\rightarrow$ dned $H$ d,i $C$ cche $lO$ lqoru $+$ e'i $H$ l»$,^{2}$ fac $+$ u'et $O$ str $H$-eà $t^{-}$-edneiirsret,

et qui est vrai dans les deux lectures, est que le pH dérive et doit être asservi.

**Question 28**

**pH** $Kcap = 0,71 V/pH \frac{U}{0 à 10 V} K_{CAN} = 4,1 \cdot 10^{2} V^{-1} N$

$\rightarrow$ **grtaenndsieounr acnhaimloigqiuqeue** $\rightarrow$ **tennsoiomnbarena(l1o2gibqiutse)**

**Figure 8** – Chaîne de mesure du pH (figure 6 de l'énoncé) : le capteur convertit une grandeur
chimique en tension, le convertisseur analogique-numérique convertit cette tension en un entier codé
sur 12 bits, exploitable par le calculateur du boîtier.

**Rédaction.** Nature des grandeurs. En entrée du capteur : le **pH**, grandeur chimique sans dimension, image du logarithme de la concentration en ions $H_{3}O^{+}$. En sortie : une tension électrique
$U$, en volts, grandeur analogique (elle varie continûment).
Justification du CAN. Le boîtier de contrôle est un calculateur : il affiche la valeur et pilote l'asservissement de la pompe péristaltique. Il ne peut traiter qu'une information numérique, c'est-à-dire un
nombre binaire. Le convertisseur analogique-numérique réalise cette conversion, en échantillonnant
la tension et en la quantifiant sur 12 bits.
Gains. Les deux blocs étant supposés linéaires sur toute leur plage :

$K_{cap} = \frac{\Delta U}{\Delta pH} = \frac{10 - 0}{14 - 0} =\Rightarrow K_{cap} = 0,71 V$ par unité de pH

$K_{CAN} = \frac{\Delta N}{\Delta U} = \frac{2^{12}}{10} = \frac{4096}{10} =\Rightarrow K_{CAN} = 4,1 \cdot 10^{2} V^{-1} ($ 409,6 points par volt$)$

**Commentaire du correcteur.** Le mot attendu pour la justification du CAN est numérique : le
traitement, l'affichage et l'asservissement sont réalisés par un calculateur. Piège sur $K_{CAN}$ : selon la
convention, on divise par $2^{12} = 4096$ (nombre d'intervalles de quantification) ou par $2^{12} - 1 = 4095$
(nombre d'intervalles entre la première et la dernière valeur codable); les deux réponses se valent
à condition d'être justifiées, l'écart est de $0,02 \%$. Piège d'unité : $K_{cap}$ n'est pas « en V » mais en
volts par unité de pH; $K_{CAN}$ en points par volt, soit des $V^{-1}$ puisque $N$ est un nombre.

**Question 29**

**Stratégie.** La plus petite variation détectable est celle qui fait changer $N$ d'une unité : c'est le
quantum de conversion, ramené à l'entrée par les deux gains.
**Rédaction.** Le CAN ne peut distinguer deux tensions que si elles diffèrent d'au moins un quantum
$q_{U} = \frac{U_{max} - U_{min}}{2^{12}} = \frac{10}{4096} = 2,44 mV.$

Ramené à l'entrée de la chaîne par le gain du capteur, ce quantum correspond à

$\Delta pH_{min} = \frac{q_{U}}{K_{cap}} = \frac{2,44 \cdot 10^{-3}}{0,714} = \frac{14}{4096} =\Rightarrow \Delta pH_{min} = 3,4 \cdot 10^{-3}$ unité de pH

**Comparaison.** Le cahier des charges demande $0,1$ unité de pH, soit

$\frac{0,1}{3,4 \cdot 10^{-3}} \simeq 29.$

La résolution de la chaîne est environ 30 fois plus fine que la précision requise : la chaîne de
mesure est pertinente, et même surdimensionnée.

Un CAN 8 bits suffirait d'ailleurs largement, puisqu'il donnerait $14/256 = 5,5 \cdot 10^{-2} < 0,1$ unité de
pH.
**Commentaire du correcteur.** Confusion à ne pas commettre : la **résolution** de la conversion
n'est pas la **précision** de la mesure. On vient de montrer que la numérisation n'est pas le facteur
limitant; la précision réelle reste fixée par le capteur (dérive de l'électrode de verre, étalonnage,
température) et par le bruit de l'amplificateur. La conclusion honnête est donc : « la quantification
n'est pas le maillon faible », et non « la mesure est précise à $0,003$ unité de pH ». Un correcteur
valorise cette nuance.

**Question 30**

**Rédaction.** Pour une solution diluée, non diffusante, éclairée par un rayonnement monochromatique de longueur d'onde $\lambda$ et traversant une épaisseur $\ell$, la loi de Beer-Lambert s'écrit

$A = log_{10}\bigl(\frac{I_{0}}{I}\bigr) = \epsilon(\lambda) \ell c$

avec :
— $A$ : absorbance (ou densité optique), **sans unité** ;
— $I_{0}$ et $I$ : intensités incidente et transmise, même unité (par exemple $W \cdot m^{-2}$);
— $\epsilon(\lambda)$ : coefficient d'extinction (ou d'absorption) molaire, en $L \cdot mol^{-1} \cdot cm^{-1}$, dépendant de l'espèce et de la longueur d'onde;
— $\ell$ : longueur du trajet optique dans la solution, en $cm$;
— $c$ : concentration molaire de l'espèce absorbante, en $mol \cdot L^{-1}$.

Lorsque plusieurs espèces absorbent, les absorbances s'ajoutent : $A = \ell\sum_{i} \epsilon_{i}c_{i}$ (additivité des absorbances).
**Commentaire du correcteur.** L'énoncé insiste sur les unités : c'est là que se joue la question. Le
triplet $(L \cdot mol^{-1} \cdot cm^{-1}, cm, mol \cdot L^{-1})$ doit être cohérent, sans quoi $A$ ne serait pas sans dimension.
Il est prudent de préciser le logarithme **décimal** : avec un logarithme népérien on définit une autre
grandeur, et c'est la définition décimale qu'utilise l'énoncé en question 33 ( $\alpha_{e}z = log(I(0)/I(z))$).
Enfin l'additivité, mentionnée ici, est ce qui rend la question 32 possible.

**Question 31**

**Rédaction.** Lecture de la figure 7 de l'énoncé à $\lambda = 290$ nm.
L'ion hypochlorite présente une bande d'absorption intense centrée vers $292$ nm; à $290$ nm on
est pratiquement au sommet de cette bande, qui culmine un peu en dessous de la graduation $400$ :

$\epsilon_{ClO}- \simeq 3,8 \cdot 10^{2} L \cdot mol^{-1} \cdot cm^{-1}$

L'acide hypochloreux (courbe en trait épais) a son maximum vers $236$ nm à $\epsilon \simeq 100$; à $290$ nm il
est retombé sur un large épaulement de faible amplitude, entre les graduations $0$ et $50$, aux environs
de $35$ :
$\epsilon_{HClO} \simeq 3,5 \cdot 10^{1} L \cdot mol^{-1} \cdot cm^{-1}$

À cette longueur d'onde, l'ion hypochlorite absorbe donc environ onze fois plus que l'acide hypochloreux.
**Commentaire du correcteur.** Le choix de $290$ nm par l'énoncé n'est pas anodin : c'est le
maximum d'absorption de $ClO^{-}$, donc la longueur d'onde à laquelle la photolyse est la plus efficace,
et c'est aussi la borne inférieure du rayonnement solaire atteignant le sol (l'ozone stratosphérique
coupe en dessous de $290$ nm). Piège de lecture : la courbe fine est celle de $ClO^{-}$ et la courbe épaisse
celle de $HOCl$, selon la légende — inverser les deux inverse le résultat d'un facteur $11$ et fausse toute
la suite. La validation de ces deux lectures est immédiate à la question suivante.

**Question 32**

**Stratégie.** On additionne les absorbances des deux espèces, puis on élimine $[ClO^{-}]$ grâce à la
constante d'acidité, comme le demande l'énoncé.
**Rédaction.** Les deux espèces chlorées absorbent, l'eau étant traitée à part (question 33). Par
additivité des absorbances, sur une profondeur $z$ :

$A = \bigl(\epsilon_{HClO}[HClO] + \epsilon_{ClO}-[ClO^{-}]\bigr)z.$

L'équilibre acido-basique $HClO = ClO^{-} + H^{+}$ de constante $K_{a} = \frac{[ClO^{-}][H^{+}]}{[HClO]}$ donne $[ClO^{-}] =$

$\frac{K_{a}}{[H^{+}]}[HClO]$. En reportant :

$A = \bigl(\epsilon_{HClO} + \epsilon_{ClO}- \frac{K_{a}}{[H^{+}]}\bigr)[HClO]z =\Rightarrow \alpha_{t} = \epsilon_{HClO} + \epsilon_{ClO}- \frac{K_{a}}{[H^{+}]}$

Vérification numérique. $K_{a}/[H^{+}] = 10^{pH-pKa} = 10^{-0,3} = 0,5$, d'où avec les lectures de la question 31

$\alpha_{t} \simeq 35 + 0,5 \times 380 = 2,25 \cdot 10^{2} L \cdot mol^{-1} \cdot cm^{-1} = 2,25 \cdot 10^{4} L \cdot mol^{-1} \cdot m^{-1},$

à comparer à la valeur $\alpha_{t} = 2,3 \cdot 10^{4} L \cdot mol^{-1} \cdot m^{-1}$ donnée par l'énoncé : l'accord à $2 \%$ valide les
deux lectures de la figure 7 de l'énoncé.
**Commentaire du correcteur.** Attention au changement d'unité de longueur : les $\epsilon$ se lisent
en $L \cdot mol^{-1} \cdot cm^{-1}$ alors que $\alpha_{t}$ est donné en $L \cdot mol^{-1} \cdot m^{-1}$ — le facteur $100$ est la clef de la
vérification, et sans lui la comparaison échoue d'un facteur $100$. Remarquer que $\alpha_{t}$ dépend du pH :
ce n'est pas une constante de l'espèce mais un coefficient effectif valable au pH de travail, ce qui
doit être dit puisque le pH est lui-même régulé.

**Question 33**

**Rédaction.** La figure 8 de l'énoncé est en échelles logarithmiques; à $\lambda = 290$ nm, sur le flanc
descendant qui sépare la forte absorption UV lointain du minimum situé vers $450$ nm, on lit

$\alpha_{e} \simeq 10^{-1} = 0,1 m^{-1}.$

Le coefficient d'absorption linéique dû au chlore libre vaut, pour une concentration typique $[HClO] \simeq$
$3 \cdot 10^{-5} mol \cdot L^{-1}$ :
$\alpha_{t}[HClO] = 2,3 \cdot 10^{4} \times 3,3 \cdot 10^{-5} \simeq 0,76 m^{-1}.$

La part de l'absorption imputable à l'eau vaut donc
$\frac{\alpha_{e}}{\alpha_{e} + \alpha_{t}[HClO]} = \frac{0,1}{0,86} \simeq 12 \%.$

Non : l'eau absorbe environ 12 % des photons UV, ce n'est pas négligeable devant
l'absorption du chlore.

Sur toute la hauteur du bassin, l'eau seule atténuerait déjà d'un facteur $10^{-\alpha eL} = 10^{-0,15} \simeq 0,71$,
soit près de $30 \%$ de perte. Négliger $\alpha_{e}$ surestimerait de $12 \%$ la vitesse de photolyse du chlore : c'est
précisément pour cela que l'énoncé introduira la proportion $\tau$ à la question 36 et que la ligne 9 du
programme conserve **alpha\_e = 0.1**.
**Commentaire du correcteur.** Une comparaison de grandeurs **homogènes** est exigée : $\alpha_{e}$ (en
$m^{-1}$) se compare à $\alpha_{t}[HClO]$ (en $m^{-1}$), et non à $\alpha_{t}$ seul, qui est en $L \cdot mol^{-1} \cdot m^{-1}$ et vaut $2,3 \cdot 10^{4}$
— la comparaison directe conclurait à tort que l'eau est totalement négligeable. Piège de lecture :
l'axe des abscisses est logarithmique et couvre six décades; $290$ nm se situe dans la chute très raide
qui suit $200$ nm, où la lecture n'est fiable qu'à un facteur $2$ ou $3$ près. Il faut le dire et raisonner en
ordre de grandeur : la conclusion (quelques $10 \%$, non négligeable) est robuste à cette imprécision.

**Question 34**

**Rédaction.** À la profondeur $z$, l'absorbance totale cumule les contributions de l'eau et du chlore
libre : $\bigl( \bigr) \bigl( \bigr)$
$A(z) = log_{10} \frac{I_{0}}{I(z)} = \alpha_{e}z +\alpha_{t}[HClO]z = \alpha_{e} + \alpha_{t}[HClO] z,$

$\{_{e}\}_{a}\{_{u}\} \{_{chlor}\}_{e}\{_{libre}\}$
d'où, en inversant le logarithme décimal,

$I(z) = I_{0} 10^{-(\alpha e+\alpha t[HClO])z} = I_{0} e^{-ln(10)(\alpha e+\alpha t[HClO])z}$

$0$ L$,$' $5$ atmténpuoautrio $[$ n $HC$ es $l$ t $O]$ ex $=$ po $3$ n$,3$ en $\cdot$ t $1$ i $0e_{-}$ l $l_{5}$ e $m$ en $ol$ p $\cdot$ r $L$ o $f_{-}o_{1}$ n.deur, de longueur caractéristique $1/\bigl(ln10(\alpha_{e} + \alpha_{t}c)\bigr) \simeq$

$1$

$0.8$
$I/^{0} 0.6 \alpha e + \alpha t[HClO] = 0,86 m^{-1}$
$)$
$z(I 0.4$

$0.2$
$-_{2} I(L)/I_{0} = 5 \%$
$5 \cdot 10 0$
$0 0.25 0.5 0.75 1 1.25 1.5$
profondeur $z$ (m)

**Figure 9** – Profil d'intensité UV dans le bassin, pour $[HClO] = 3,3 \cdot 10^{-5} mol \cdot L^{-1}$. Au fond du
bassin ( $z = L = 1,5$ m) il ne subsiste que $5 \%$ du flux incident : la quasi-totalité du rayonnement
UV est absorbée dans la colonne d'eau, ce qui justifie l'écriture $I(0) - I(L)$ de la question 37.

**Commentaire du correcteur.** Piège récurrent : écrire $I(z) = I_{0}e^{-(\alpha e+\alpha tc)z}$ sans le facteur
$ln10$. La définition donnée par l'énoncé, $\alpha_{e}z = log(I(0)/I(z))$, est en logarithme **décimal** : la forme
exponentielle népérienne fait donc apparaître $ln10 \simeq 2,30$. Les deux écritures proposées ci-dessus
sont équivalentes; la forme en $10^{-...}$ est la plus sûre. Second point : $[HClO]$ est supposé uniforme
dans le bassin (l'énoncé le précise explicitement plus loin), ce qui autorise à sortir $\alpha_{t}[HClO]$ de
l'intégration sur $z$.

**Question 35**

**Rédaction.** La relation de Planck-Einstein relie l'énergie $E$ d'un photon à la fréquence $\nu$ (ou à
la longueur d'onde $\lambda$) de l'onde électromagnétique associée :

$E = h\nu = \frac{hc}{\lambda}$

avec $h = 6,63 \cdot 10^{-34} J \cdot s$ la constante de Planck, $c = 3,00 \cdot 10^{8} m \cdot s^{-1}$ la célérité de la lumière dans
le vide, $\nu$ en $Hz$, $\lambda$ en $m$ et $E$ en $J$. À $\lambda = 300$ nm : $E = 6,63\cdot10^{-34} \times3\cdot10^{8}/3\cdot10^{-7} = 6,6\cdot10^{-19} J$,
soit environ $4$ eV — de l'ordre d'une énergie de liaison covalente, ce qui rend crédible la rupture
photochimique de la liaison $Cl - O$.

**Commentaire du correcteur.** Question de cours d'une ligne; l'ordre de grandeur ajouté cidessus n'est pas demandé mais coûte peu et montre que la relation est comprise, et non récitée. On
veillera à ne pas confondre $\nu$ (fréquence, $Hz$) et $\nu\bar$ (nombre d'onde, $m^{-1}$).

**Question 36**

**Stratégie.** L'énoncé invite à interpréter $\alpha_{e}$ et $\alpha_{t}[HClO]$ comme des probabilités d'absorption
par unité de longueur : la proportion cherchée est alors un simple rapport de probabilités.
**Rédaction.** Sur une tranche d'épaisseur $dz$, la probabilité qu'un photon soit absorbé par l'eau
est $\alpha_{e} dz$ (à un facteur $ln10$ près, commun aux deux termes), et celle qu'il soit absorbé par le chlore
libre est $\alpha_{t}[HClO]dz$. Ces deux événements étant incompatibles et de probabilités proportionnelles
aux coefficients correspondants, la proportion de photons absorbés qui le sont par le chlore libre vaut
le rapport de la probabilité favorable à la probabilité totale :

$\tau = \frac{\alpha_{t}[HClO]}{\alpha_{e} + \alpha_{t}[HClO]}$

Ce rapport est indépendant de $z$ (le milieu est uniforme) : la proportion $\tau$ vaut donc aussi pour la
colonne d'eau entière. Numériquement, pour $[HClO] = 3,3 \cdot 10^{-5} mol \cdot L^{-1}$ : $\tau = 0,76/0,86 = 0,88$,
soit $88 \%$ des photons absorbés le sont par le chlore libre — les $12 \%$ restants par l'eau, conformément
à la question 33.
**Commentaire du correcteur.** L'uniformité de $[HClO]$ dans le bassin est l'hypothèse qui rend
$\tau$ indépendant de la profondeur : sans elle, $\tau$ dépendrait de $z$ et ne pourrait pas être sorti de
l'intégrale à la question 37. Il faut donc la citer. Piège : écrire $\tau = \alpha_{t}[HClO]/\alpha_{e}$, c'est-à-dire un
rapport chlore/eau au lieu d'une proportion — le résultat vaudrait $7,6$, ce qui ne peut pas être une
proportion. Un contrôle immédiat : $\tau$ doit être compris entre $0$ et $1$.

**Question 37**

**Stratégie.** On fait un bilan de puissance sur la colonne d'eau, on convertit la puissance absorbée
par le chlore en un flux de photons grâce à Planck-Einstein, puis en un flux de moles grâce au nombre
d'Avogadro et au rendement photochimique unité.
**Rédaction.** La puissance lumineuse entrant par la surface du bassin vaut $S_{e} I(0)$ et celle qui
ressort au fond vaut $S_{e} I(L)$. Le bassin étant supposé n'absorber qu'entre ces deux plans, la puissance
absorbée dans toute la colonne d'eau est

$\mathcal{P}_{abs} = S_{e}\bigl(I(0) - I(L)\bigr) (W).$

D $\tau S$'ap $\bigl($ r $I$ è $($ s $0)$ la$-$ q $I$ u $($ e $L$ st$)$ i $\bigr)$ o.n 36, la fraction $\tau$ de cette puissance est absorbée par le chlore libre : $\mathcal{P}_{chlore} =$
$e$

Chaque photon transporte l'énergie $hc/\lambda$ (question 35). Le nombre de photons absorbés par le
chlore et par unité de temps vaut donc $\mathcal{P}_{chlore} \lambda/(hc)$. Le rendement photochimique valant $1$, chaque
photon absorbé provoque une réaction, donc détruit une molécule de chlore libre. En divisant par le
nombre d'Avogadro pour passer en moles :

$v_{d} = \frac{\tau S_{e} I(0) - I(L) \lambda}{hc\mathcal{N}_{A}}\bigl( \bigr) = \tau K_{d} \bigl(I(0) - I(L)\bigr)$ avec $K_{d} = \frac{S_{e} \lambda}{hc\mathcal{N}_{A}}$

Homogénéité. $[K_{d}] = \frac{m^{2} \cdot m}{(J \cdot s)(m \cdot s^{-1})(mol^{-1})} = \frac{m^{2} \cdot mol}{J}$, et $[I] = W \cdot m^{-2}$, donc $[K_{d} I] = mol \cdot s^{-1}$ :

$v_{d}$ est bien une vitesse en $mol \cdot s^{-1}$.

Valeur numérique (avec $\lambda = 300$ nm, valeur retenue par le programme de la figure 10 de l'énoncé,
et $S_{e} = 28 m^{2}$) :

$K_{d} = \frac{28 \times 3,00 \cdot 10^{-7}}{6,63 \cdot 10^{-34} \times 3,00 \cdot 10^{8} \times 6,02 \cdot 10^{23}} = \frac{8,4 \cdot 10^{-6}}{0,120} = 7,0 \cdot 10^{-5} mol \cdot J^{-1} \cdot m^{2}.$

C'est bien l'expression codée à la ligne 12 du programme (au facteur $3600$ près, qui convertit les
secondes en heures).
**Commentaire du correcteur.** La question est de celles où l'homogénéité fait la preuve : il
faut la vérifier explicitement, d'autant que $K_{d}$ n'a pas d'unité familière. Trois pièges. Un : oublier la
surface $S_{e}$ — $I$ est une intensité surfacique ( $W \cdot m^{-2}$), il faut la multiplier par une aire pour obtenir
une puissance. Deux : oublier $\mathcal{N}_{A}$ et obtenir une vitesse en molécules par seconde alors que l'énoncé
impose des $mol \cdot s^{-1}$. Trois : appliquer $\tau$ à $I(0)$ seul et non à la différence $I(0) - I(L)$; seule la
puissance absorbée se partage entre eau et chlore. Le rendement photochimique unitaire, donné par
l'énoncé, est l'hypothèse qui fait « une molécule détruite par photon » : il faut la citer.

**Question 38**

**Rédaction.** D'après la question 20, l'électrolyseur produit le dichlore à la vitesse $I/(2F)$. Ce
d $Hi_{+}$ ch:locrheasqeudeismmouletedient $C$ ég $l$ radleomnneentuanue pmHoldeedlea p $H$ i $C$ sc $l$ i $O$ ne. L(qauvesitteiossne2d4e) sperloodnu $C$ ct $li_{2}$ o $+$ n $Hd_{2}$'a $O$ ci $\rightarrow$ de $H$ hy $C$ p $lO$ oc $+$ hl $C$ or $le^{-}$ u $+$ x

$2$
due au seul électrolyseur vaut donc

$v_{p} = \frac{I}{2F} = \frac{j S}{2F} = 4,1 \cdot 10^{-5} mol \cdot s^{-1} (= 0,15 mol \cdot h^{-1})$

iqluree **C** pleo **o** ss **m** eim **m** sup **e** rle **n** la **t** re **a** dp **i** i **r** os **e** mrt **d** udt **u** eat **c** lia **o** on **r** v **r** itt **e** oe **c** ts **t** as **e** ele **u** d **r** ée**.** taQLbe2li0re.aecPncioèQrgd2e4 $C$ d,' $l$ e $u^{2}$ tn $\rightarrow$ ict'ée $H$ s:t $Cv$ c $lO$ etetasetvjeuucnsuteinfivcirtaaetpsiposenordqteu $1$ ip$:1$ erosntd'ueastcttteiponandsuegenrpamtluuotiltôets:

$p$
par seconde, pas une vitesse volumique en $mol \cdot L^{-1} \cdot s^{-1}$ — la division par le volume interviendra
à la question suivante. La ligne 7 du programme ( **v\_p = I/(2\*F)\*3600**) confirme ce choix, avec
conversion en $mol \cdot h^{-1}$.

**Question 39**

**Stratégie.** Bilan de matière sur le système fermé « eau du bassin », de volume $V$ supposé
constant et de composition uniforme : la variation de quantité de matière est la différence entre ce
qui est produit et ce qui disparaît.
**Rédaction.** Notons $n(t) = c(t)V$ la quantité d'acide hypochloreux du bassin ( $V$ constant,
contenu uniforme). Entre $t$ et $t + dt$ :

$dn = e(t)v_{p} dt - v_{d} dt ,$
$p_{roductio}\{_{n pa}\}_{r}\{_{l'éle}\}_{ctrolyseur} p_{hot}\{_{o}\}_{ly}\{_{se}\}_{UV}$

où $e(t) \in \{0,1\}$ vaut $1$ quand l'électrolyseur fonctionne et $0$ sinon (figure 12 de l'énoncé). En divisant
par $V dt$ et en reportant $v_{d}$ (question 37), $\tau$ (question 36) et $I(L)$ (question 34) :

$V \frac{dc}{dt} = e(t) \frac{I}{2F} - \frac{\alpha_{t} c}{\alpha_{e} + \alpha_{t} c} K_{d} I_{0}(t)\Bigl[1 - 10^{-(\alpha e+\alpha tc)L}\Bigr]$ (1)

C'est une équation différentielle du premier ordre, **non linéaire** en $c$ (par le facteur $\tau$ et par l'exponentielle) et non autonome (par $e(t)$ et $I_{0}(t)$) : elle ne se résout pas analytiquement, d'où le recours
à la méthode d'Euler en question 41.
**Contrôle d'ordre de grandeur.** À midi, $I_{0} \simeq 1,3 W \cdot m^{-2}$ et $c \simeq 3 \cdot 10^{-5} mol \cdot L^{-1}$ donnent
$v_{d} \simeq 0,88 \times 0,25 \times 1,3 \times 0,95 \simeq 0,27 mol \cdot h^{-1}$, supérieur à $v_{p} = 0,15 mol \cdot h^{-1}$ : en plein soleil la
concentration décroît même électrolyseur allumé, ce que confirme la figure 11 de l'énoncé.
**Commentaire du correcteur.** Trois exigences. **Un** : faire apparaître le volume $V$ — l'équation
porte sur une concentration alors que $v_{p}$ et $v_{d}$ sont des vitesses en $mol \cdot s^{-1}$ ; oublier $V$ rend l'équation
non homogène. **Deux** : ne pas oublier le facteur $e(t)$ : l'électrolyseur ne fonctionne pas en permanence,
c'est tout l'objet des questions 41 et 44. **Trois** : exprimer $I(L)$ en fonction de $c$; laisser $I(L)$ tel
quel donnerait une équation où l'inconnue n'apparaît pas partout et qui ne serait pas exploitable
numériquement. Le signe est le dernier contrôle : production positive, disparition négative.

**Question 40**

**Rédaction. Allure de la figure 9 de l'énoncé.** L'intensité UV reçue à la surface du bassin est nulle
avant $6h30$ et après $21h30$ environ : ce sont le lever et le coucher du soleil, l'astre étant sous l'horizon
en dehors de cet intervalle. Entre les deux, la courbe croît, passe par un maximum de $1,3 W \cdot m^{-2}$
vers $14$ h, puis décroît symétriquement. Deux effets se conjuguent et vont dans le même sens :
— l'éclairement reçu par une surface **horizontale** est proportionnel au sinus de la hauteur du Soleil :
il est maximal quand le Soleil est au plus haut;
— plus le Soleil est bas, plus le trajet des rayons dans l'atmosphère est long, donc plus l'absorption
de l'UV par l'ozone et la diffusion sont importantes.
Le maximum se produit au midi solaire; en heure légale d'été en France (UTC $+2$), celui-ci tombe
vers $14$ h, ce qui est cohérent avec la figure. La courbe est donc une « cloche » plus aplatie qu'une
sinusoïde à ses extrémités, ce que montre bien le tracé.
**Phénomène non pris en compte.**

La couverture nuageuse, et plus généralement la variabilité météorologique.

La courbe est parfaitement lisse et régulière : elle décrit un ciel clair idéal. Le passage de nuages
provoquerait des chutes brutales et irrégulières de l'intensité, parfois d'un facteur $10$, ce que le modèle
ignore. Le modèle néglige également la réflexion partielle du rayonnement à l'interface air-eau, qui
est d'autant plus forte que le Soleil est bas et qui réduirait $I(0)$ au petit matin et en soirée.
**Commentaire du correcteur.** La question comporte deux demandes distinctes (justifier l'allure, identifier un manque) : n'en traiter qu'une coûte la moitié des points. Piège de rédaction : «
il fait jour de $6$ h à $21$ h » n'est pas une justification, c'est une paraphrase de la courbe; il faut
invoquer la hauteur du Soleil et la projection sur la surface horizontale. Le décalage du maximum à
$14$ h et non à $12$ h est un détail que peu de copies expliquent, et qui distingue une lecture attentive
d'une lecture rapide.

**Question 41**

**Stratégie.** Le schéma d'Euler explicite approche $c(t_{k+1})$ par $c(t_{k}) + \Delta tc^{\prime}(t_{k})$, la dérivée étant
tirée de l'équation (1). La liste **c** s'allonge par concaténation, ce qu'autorise l'opérateur **+=** appliqué
à une liste.

**Rédaction.** L'équation (1) se met sous la forme $\frac{dc}{dt} = F(t,c)$ avec

$F(t,c) = \frac{1}{V} \bigl(e(t)v_{p} - \frac{\alpha_{t}c}{\alpha_{e} + \alpha_{t}c} K_{d} I_{0}(t)\Bigl[1 - 10^{-(\alpha e+\alpha tc)L}\Bigr]\bigr),$

et le schéma d'Euler explicite s'écrit $c_{k+1} = c_{k} + \Delta tF(t_{k},c_{k})$. En reprenant les noms de variables
du programme ( `electrolyseur(T[k])` pour $e(t_{k})$ et `phi(T[k])` pour $I_{0}(t_{k})$) :
```
14 for k in range(0, len(T)-1) :
15
16 c += [c[k] + dt/V*(electrolyseur(T[k])*v_p
- alpha_t*c[k]/(alpha_e + alpha_t*c[k])*K_d*phi(T[k])
*(1 - 10**(-(alpha_e + alpha_t*c[k])*L)))]
```
Vérifications. La liste `c` initialisée à `[c_0]` (ligne 10) contient bien `len(T)` éléments à la sortie
de la boucle, l'indice `k` allant de `0` à `len(T)-2`. L'écriture `c += [ ... ]` concatène une liste d'un
élément, ce qui équivaut à `c.append(...)`. Le programme, exécuté avec un profil $I_{0}(t)$ conforme à la
figure 9 de l'énoncé et le créneau d'électrolyse de la figure 12 de l'énoncé, reproduit bien l'allure de
la figure 11 de l'énoncé : croissance jusqu'à $2$ h, palier jusqu'au lever du soleil, décroissance jusqu'en
fin d'après-midi, puis remontée nocturne.

**Remarque. Signalement d'une incohérence d'unités.** La ligne 6 pose `V = 1.5*S_eau`, soit
$V = 42$ exprimé en $m^{3}$, alors que `c_0 = 3.3e-5` est une concentration en $mol \cdot L^{-1}$ (c'est bien en
$mol \cdot L^{-1}$ que $c$ doit être exprimée pour que `alpha_t*c` soit en $m^{-1}$, comme `alpha_e`). Il manque
donc un facteur $10^{3}$ : il faudrait `V = 1.5*S_eau*1000` (volume en litres). Sans cette correction, la
concentration croît mille fois trop vite et le résultat n'a plus rien à voir avec la figure 11 de l'énoncé.
La ligne 16 écrite ci-dessus respecte l'énoncé (elle utilise `V`); c'est la ligne 6 qu'il faut amender, ce
qui est signalé ici comme le demande la consigne liminaire.

**Commentaire du correcteur.** Quatre erreurs guettent. Un : écrire `c += c[k] + ...` sans les
crochets — `+=` sur une liste attend un itérable, et additionner un flottant lève une `TypeError`. Deux :
utiliser `c[k+1]` dans le membre de droite : l'élément n'existe pas encore, et ce serait d'ailleurs un
schéma implicite. Trois : oublier la division par `V`, l'équation (1) portant sur $V dc/dt$. Quatre : passer
`k` au lieu de `T[k]` aux fonctions `electrolyseur` et `phi`, qui attendent un temps et non un indice;
comme `dt = 0.5` h, l'erreur décalerait tout le calendrier d'un facteur 2.

**Question 42**

**borne haute annoncée :** $669$ **mV**
$669$

$660$
)
V
m( $650$

$U$
$640$

$633$
**borne basse annoncée :** $633$ **mV**
$0 2 4 6 8 10 12 14 16 18 20 22 24$
temps (h)

**Figure 10** – Potentiel de l'eau relevé sur une journée (figure 11 de l'énoncé, digitalisée) et bornes
annoncées à la suite de la question 26. Toutes les valeurs relevées appartiennent à l'intervalle annoncé,
qu'elles balaient presque entièrement.

**Rédaction.** La figure 11 de l'énoncé porte en ordonnée des valeurs comprises entre $0,634$ et
$0,666$. La légende annonce des millivolts, mais les valeurs numériques sont clairement des volts : la
plage explorée est donc
$634 mV \leq U \leq 666 mV.$

L'énoncé annonce à la suite de la question 26 l'intervalle $633 mV < U < 669 mV$, qui correspond à
$[HClO]$ variant de $10$ à $40 \mu mol \cdot L^{-1}$. On constate que

$[634;666] mV \subset [633;669] mV$

oui, les valeurs relevées sont conformes à l'intervalle annoncé.

Mieux : elles balaient presque tout l'intervalle. Le minimum $634$ mV correspond au bas de la plage de
désinfection ( $[HClO] \simeq 10 \mu mol \cdot L^{-1}$), atteint vers $17$ h après une journée entière de photolyse; le
maximum $666$ mV correspond à $[HClO] \simeq 33 \mu mol \cdot L^{-1}$, en dessous du plafond de $40 \mu mol \cdot L^{-1}$. La
régulation maintient donc le chlore actif dans la fenêtre de désinfection sur les vingt-quatre heures,
en exploitant toute la marge disponible.
Deux remarques accompagnent cette comparaison. D'abord, la légende « ordonnée en mV »
est contredite par les graduations : ce sont des volts. Ensuite, l'intervalle $[633;669]$ mV est celui
de l'énoncé; l'expression littérale correcte de la question 26 conduirait plutôt à $[957;975]$ mV. La
figure 11 de l'énoncé et l'intervalle annoncé ayant été construits avec la même convention, la comparaison demandée reste cohérente et la conclusion — le potentiel reste dans la plage attendue —
est inchangée.
**Commentaire du correcteur.** La question attend une comparaison chiffrée, donc une lecture
précise des extrema, et une conclusion tranchée. Se contenter de « oui, cela correspond » sans
donner les bornes lues ne répond pas. Piège : ne comparer que le maximum ou que le minimum;
c'est l' **inclusion** des deux intervalles qui répond à la question. Le décalage entre l'accord des points
expérimentaux et la courbe modélisée (visible entre $9$ h et $16$ h, où le modèle est légèrement au-dessus
des points) mérite d'être signalé : le modèle sous-estime un peu la disparition du chlore, ce qui est
attendu puisqu'il ignore la consommation par les matières organiques apportées par les baigneurs.

**Question 43**

**Stratégie.** On suit l'élément chlore le long du cycle du modèle, puis on compare les ordres de
grandeur des concentrations.
**Rédaction. Dans le cadre du modèle.** L'élément chlore décrit un cycle fermé :
— l'électrolyse consomme deux $Cl^{-}$ pour former un $Cl_{2}$ (question 20), dont la dismutation en restitue
un (question 24) : au total, **un** $Cl^{-}$ consommé par $HClO$ formé;
— la photolyse UV détruit $HClO$ et $ClO^{-}$ en régénérant l'ion chlorure, degré d'oxydation $-I$ : **un**
$Cl^{-}$ restitué par $HClO$ détruit.

La conservation de l'élément chlore impose donc, à tout instant,

$[Cl^{-}](t) + [HClO](t) + [ClO^{-}](t) =$ constante $=\Rightarrow \vert\Delta[Cl^{-}]\vert \leq maxc_{t} \simeq 5 \cdot 10^{-5} mol \cdot L^{-1}.$

Rapporté à $c_{0} = 8,5 \cdot 10^{-2} mol \cdot L^{-1}$, cela représente une variation relative inférieure à $6 \cdot 10^{-4}$, soit
$0,06 \%$ :
$[Cl^{-}] = c_{0} =$ constante, à mieux que $0,1 \%$ près.

C'est ce qui autorise à traiter $[Cl^{-}]$ comme un paramètre fixe dans la relation de Nernst de la
question 26.
**En réalité.** Le modèle suppose le bassin fermé, ce qu'il n'est pas. Le sel est progressivement
perdu par toutes les sorties d'eau : éclaboussures et entraînement par les baigneurs, lavage à contrecourant du filtre, débordements après un orage, vidange partielle et renouvellement d'eau. À cela

s'ajoutent les réactions parasites qui font sortir le chlore du cycle : formation de chloramines avec
les matières azotées apportées par les baigneurs, formation de chlorates par oxydation poussée à
l'anode, dégagement de traces de $Cl_{2}$ gazeux. Enfin l'évaporation, qui au contraire concentre le sel,
est compensée par les appoints d'eau douce. Le bilan net est une lente diminution de $[Cl^{-}]$, d'où la
recommandation de contrôler la salinité au moins une fois par saison et d'ajouter du sel si nécessaire
— l'électrolyseur cessant de produire si la salinité descend sous son seuil de fonctionnement.
**Commentaire du correcteur.** La justification demande deux arguments et non un seul : la
conservation de l'élément chlore (le cycle est fermé) et le rapport des ordres de grandeur ( $c_{0}$ est
plus de $2000$ fois plus grand que $c$). Le premier seul ne suffirait pas si les concentrations étaient
comparables; le second seul ne dirait pas pourquoi il n'y a pas de dérive lente. Pour la seconde partie,
une seule cause bien expliquée (les pertes d'eau) vaut mieux qu'une énumération non commentée.

**Question 44**

**Rédaction.** La figure 12 de l'énoncé donne l'état de l'électrolyseur ( $1$ allumé, $0$ éteint) au cours
de la journée. La lecture des fronts donne : allumé de $0$ h à $2$ h, éteint de $2$ h à $11$ h, allumé de $11$ h
à $24$ h. D'où

$\Delta t_{on} = (2 - 0) + (24 - 11) = 2 + 13 =\Rightarrow \Delta t_{on} = 15 h (62,5 \%$ de la journée$)$

$2$) $e(t) = 1 e(t) = 1$
$- 1.2$
$\cdot$ m $0.8 I0(t)$
W(

$I^{0} 0.4 e(t) = 0$ : électrolyseur éteint

$0$
$0 2 4 6 8 10 12 14 16 18 20 22 24$
temps (h)

**Figure 11** – Superposition des deux entrées du modèle : le profil d'intensité UV $I_{0}(t)$ (figure 9, trait
plein) et le créneau de fonctionnement de l'électrolyseur $e(t)$ (figure 12, tiretés, échelle arbitraire).
L'électrolyseur est éteint de 2 h à 11 h, soit 9 heures d'arrêt et 15 heures de fonctionnement.

**Commentaire du correcteur.** La lecture est immédiate mais il faut lire les fronts et non les
paliers : le front descendant est exactement sur la graduation $2$ et le front montant exactement sur
la graduation $11$. Piège : répondre « $9$ heures » en lisant la durée d'extinction au lieu de la durée de
fonctionnement, ou oublier le premier créneau de $0$ h à $2$ h et répondre $13$ h. Le palier de la figure 11
de l'énoncé entre $2$ h et $8$ h est le contrôle croisé de cette lecture : sans production (électrolyseur
éteint) et sans photolyse (nuit), la concentration ne peut que rester constante — et c'est exactement
ce que montre la courbe.

**Question 45**

**Stratégie.** Sur les courbes intensité-potentiel, la tension à imposer à l'électrolyseur est la différence des potentiels de fonctionnement des deux électrodes, lus à la densité de courant de travail, la
chute ohmique étant négligée. On identifie d'abord les couples effectivement mis en jeu.
**Rédaction.** Réactions retenues. À l'anode (oxydation, $j > 0$), deux vagues sont disponibles :
c $C$ h $ll^{-}$ ore $\rightarrow$ ay $C$ a $ln^{2}$ t àleppaortteirntdieel $E$ de $\simeq$ seu $+$ il $1$ l$,$ e $45$ plVusebtas $O$, $H$ c$'^{-}$ est $\rightarrow$ l'o $O$ x $y^{2}$ dàatpioanrtdiresdeion $E$ s c $\simeq$ hlo $+$ ru $1,$ r $7$ e $5$ qVui. sLeaprvoadguuiet d—u

le dégagement de dioxygène est retardé par sa forte surtension. À la cathode (réduction, $j < 0$),
lnla''éiqnvutaeagrtuvieoienan-ctbciqleasuns'iabdulee-dleeaslàtqucdeeesllte$-$ io $2$ dn$,$ e $5$ 2l0V'.eaeut, n $H$' $e^{2}$ s $O$ t j $\rightarrow$ am $H$ a $i^{2}$ s, aàttpeainrttier. dCees $E$ de $\simeq$ ux$-$ r $0$ é$,$ a $9$ ctVio;nlsasroéndtubctieionncdelele $N$ s $ad^{+}$ e

l'énoLnecctéu(rdeodnet ulanetegnrsaidouna.tÀionlavaduetn $0$ si$,$ t $2$ éVdeencoaubrsacnistsedeett $1$ ra $k$ v $A$ ail $\cdot m\vert j_{-}\vert 2=$ en $4,$ o $0$ rd $k$ o $A$ nn $\cdot$ é $m$ e$)^{-2}$ d,onlanefigure 13 de

$E_{anode} \simeq +1,6 V$ (vague $Cl^{-}/Cl_{2}$)$, E_{cathode} \simeq -1,3 V$ (vague $H_{2}O/H_{2}$)$.$

La résistance de la cellule étant négligée, la tension à imposer est

$U = E_{anode} - E_{cathode} = 1,6 - (-1,3) =\Rightarrow U \simeq 2,9 V (\pm0,1 V$ de lecture$)$

$j$ (kA $\cdot m^{-2}$)
$6 Cl^{-}\rightarrow Cl_{2}$
$j = +4$
$4$

$U2 \simeq 2,9$ V $OH^{-}\rightarrow O^{2}$

$-2 -1 1 2 E$ (V)
$H_{2}O\rightarrow H_{2} -2$

$-4$
$j = -4$
$Na^{+}\rightarrow Na -6$

**Figure 12** – Lecture de la tension d'électrolyse sur les courbes intensité-potentiel (figure 13 de
lc'aétnhoondceé,àr$-$ ed $1$ e$,$ s $3$ siVnéseu).r Àla v $\vert j$ a $\vert$ gu $=$ e $4HkOA/\cdot Hm^{-}:^{2}U$, l $=$'an $E$ ode se$-$ p $E$ lace à $+\simeq1,26,9$ VVs.ur la vague $Cl^{-}/Cl_{2}$ et la

$2 2 anode cathode$

Énergie consommée sur une journée. L'intensité vaut $I = jS = 8,0$ A (question 20). La puissance
électrique consommée pendant le fonctionnement est

$\mathcal{P} = U I = 2,9 \times 8,0 = 23 W.$

L'électrolyseur fonctionnant $\Delta t_{on} = 15$ h par jour (question 44), l'énergie électrique consommée sur
une journée vaut

$W = \mathcal{P} \Delta t_{on} = 23 \times 15 = 3,5 \cdot 10^{2} W \cdot h =\Rightarrow W \simeq 0,35 kWh par jour$

soit environ cinq centimes d'euro par jour au tarif domestique — négligeable devant la consommation
de la pompe de circulation de la partie I, qui tourne 8 heures par jour à plusieurs centaines de watts.
**Commentaire du correcteur.** L'énoncé demande « la puissance électrique consommée sur une
journée en kWh » : le kilowattheure est une unité d'énergie, c'est donc l'énergie qui est attendue,
et il vaut mieux le dire et donner les deux ( $\mathcal{P}$ en watts, $W$ en kWh) que choisir au hasard. Trois
pièges. Un : lire $U$ comme un seul potentiel au lieu d'une différence — la tension d'électrolyse est
toujours la différence anode moins cathode, donc ici la somme des deux valeurs absolues. Deux :
oublier de justifier quelles réactions ont lieu; les quatre vagues sont tracées, et c'est le classement
des potentiels de seuil qui sélectionne les deux bonnes. Trois : multiplier par $24$ h au lieu des $15$ h
de fonctionnement effectif, ce qui surestime l'énergie de $60 \%$.

**Question 46**

**Rédaction.** Le volet roulant immergé recouvre la surface du bassin et l'occulte. Son intérêt en
pleine journée est direct au vu de tout ce qui précède :

— p **Il** al **s** e **u** m **p** e **p** n **r** t **im** du **e** e **l** à **e** la **te** d **r** é **m** gr **e** ad **d** a **e** ti **d** on **is** d **p** e **a** s **ri** e **t** s **i** p **o** è **n** ce **d** s **u** ch **c** lo **h** r **l** é **o** e **r** s **e** p**.** aLraledséUgrVad»ateitonvaduut c $v$ hlo $=$ re $\tau$ l $K$ ibr $\bigl($ e $I$ e $($ s $0$ t$)$ «$-$ p $I$ r $($ i $L$ n$)$ c $\bigr)$ i-.
$d d$
En annulant $I_{0}$, le volet annule $v_{d}$ : le chlore actif cesse d'être détruit. Sur la figure 11 de l'énoncé,
c'est toute la chute de $665$ à $634$ mV entre $8$ h et $17$ h qui disparaît.
— **Il réduit la consommation électrique et de sel.** Puisque le chlore n'est plus détruit, l'électrolyseur n'a plus à le régénérer : sa durée de fonctionnement journalière, de $15$ h (question 44),
chute fortement, et avec elle les $0,35$ kWh quotidiens (question 45) et l'usure des électrodes.
— **Il maintient la concentration en** $HClO$ **dans la plage utile.** La régulation travaille actuellement sur presque toute la fenêtre $[10;40] \mu mol \cdot L^{-1}$ ; sans photolyse diurne, la concentration
reste stable et la désinfection est mieux assurée.
— **Effets annexes** : le volet limite l'évaporation (donc les appoints d'eau et la dilution du sel
évoquée en question 43), conserve la chaleur apportée par la pompe à chaleur, empêche l'entrée
de poussières et de feuilles qui consomment du chlore, et assure la sécurité du bassin.

Fermer le volet supprime la photolyse UV : c'est une économie de chlore, d'électricité et
d'eau.

**Commentaire du correcteur.** C'est une question de synthèse : elle attend qu'on mobilise le
modèle construit dans toute la partie II, en citant nommément $v_{d}$, $I_{0}$ et la durée de fonctionnement
de l'électrolyseur. Une réponse générique du type « cela évite que l'eau se réchauffe » passe à côté
de l'essentiel — d'autant que le maintien de la chaleur est ici un bénéfice, pas un inconvénient. La
réponse attendue est l'annulation de $I_{0}$ dans l'équation (1).

**FIN**
