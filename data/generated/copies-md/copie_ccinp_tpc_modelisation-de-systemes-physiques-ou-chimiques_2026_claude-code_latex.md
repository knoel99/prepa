# Copie — Modélisation de systèmes physiques ou chimiques

CCINP, concours 2026 — filière TPC, épreuve spécifique (TPC7MO), durée 4 h
Étude d'un spectrophotomètre infrarouge

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels
de physique et de chimie de la filière TPC (millésime 2021) : c'est une copie IA, pas un corrigé
du jury. Aucune statistique de réussite, aucun barème et aucune remarque de jury n'y figurent; les
commentaires signalent les pièges intrinsèques de chaque question, tels que les identifie le rédacteur
à la lecture de l'énoncé et du programme.

**Thème et fil directeur.** Le sujet démonte un spectrophotomètre infrarouge en deux temps. La
partie I construit l'objet mesuré : pourquoi une liaison chimique absorbe-t-elle à un nombre d'onde
bien déterminé? On y répond deux fois — d'abord classiquement (potentiel de Morse, approximation
harmonique, deux masses reliées par un ressort, masse réduite), ce qui donne $\sigma_{0} = \frac{1}{2\pi c}\surd k/\mu$ et
permet de classer les liaisons C–N, C=N et C $\equiv$ N par multiplicité; puis quantiquement, en résolvant
numériquement l'équation de Schrödinger stationnaire par un schéma aux différences finies à trois
points. La partie II construit l'instrument : la source (cristallographie de l'alliage nickel–chrome,
bilan thermique du filament résolu par dichotomie) et le monochromateur (réseau par transmission,
lentille, fente de sortie), dont on calcule la résolution spectrale avant de la comparer à la notice.
Le sujet se ferme sur le traitement du fichier de mesures et la détection automatique des pics
d'absorption.
Un même geste traverse les quatre sous-parties : on remplace une équation qu'on ne sait pas
résoudre à la main par une récurrence qu'un ordinateur exécute — récurrence à trois termes pour
Schrödinger, dichotomie pour l'équation transcendante du bilan thermique, balayage indicé pour la
recherche de pics.

**Note de lecture.** Le sujet compte 47 questions et se lit dans l'ordre : les seules dépendances
P(loqyuutrihdfoeansbrssiooqnnuttea **Q** lau **4** tro $\rightarrow$ enla **Q** otmi **5** oe $\rightarrow$ ns **Q** d:eo **6** nré(cpquueruirtefancbcoermiqcpuoldeété $k$ eere $=$ lnes **Q** $2$ l $\alpha$ i **2** $g^{2}$ **5** n $D$)e,sertdéu **Q** em **3** cop **9** dl $\rightarrow$ oey **Q** é2 **4** jsu **1** as $\rightarrow$ nqsu **Q**'aàv **4** o **3Q** i.r **1** Lt **5** er)as,itt **Q** réo **1** lies **6** b+col **Q** odce **1** s **9** 1d $\rightarrow$.eT **Q** croo **2** di **0** es

points d'attention se dégagent de la structure même de l'énoncé :
— l'énoncé fournit les formes finales (équations (2), (3), (7), (8), expression de $\lambda_{\ell}$) : ce sont des
questions « montrer que », donc toute l'algèbre doit figurer, un résultat recopié ne vaut rien;
— les lois physiques non exigibles au programme TPC (loi de Stefan, loi de Newton, équation de
Schrödinger, formule du développement limité) sont données en énoncé ou en annexe : il faut s'y
référer et ne rien invoquer d'autre;
— les compléments de code se rédigent en respectant les noms de variables déjà présents ( `hbar`,
`mu`, `omega0`, `X`, `Dx`, `Ts`, `gamma`) et les seules constructions Python de l'annexe A du programme
d'informatique de tronc commun.

## Partie I — Absorption vibrationnelle

**I.1 — Modèle classique de la vibration d'une molécule diatomique**

**Question 1**

**Stratégie.** Analyse dimensionnelle de l'équation (1). Deux règles suffisent : l'argument d'une exponentielle est sans dimension, et deux termes qu'on additionne (ici $1$ et l'exponentielle) sont de même
dimension.
**Rédaction.** L'exposant $-\alpha(x - x_{e})$ figure comme argument d'une exponentielle : il est donc sans
dimension. Comme $x$ est une abscisse, $x - x_{e}$ est homogène à une longueur, ce qui impose

$[\alpha] = L^{-1}$ soit $\alpha$ en $m^{-1}.$

La même écriture impose que $x_{e}$ soit homogène à $x$, donc à une longueur : $x_{e}$ **en mètres** ( $m$); c'est
d'ailleurs une distance internucléaire.
donEc nfin, $\bigl(1-e^{-\alpha(x-xe)}\bigr)^{2}$ est sans dimension et $E_{p}$ est une énergie : $D$ est homogène à une énergie,

$D$ en joules $(J = kg m^{2} s^{-2}), \alpha$ en $m^{-1}, x_{e}$ en $m.$

$\square$

**Commentaire du correcteur.** La question demande les unités du Système International : répondre
« $D$ en eV » ou « $\alpha$ en c $m^{-1}$ » — unités pourtant usuelles en spectroscopie — ne répond pas à la
question posée. La justification attendue tient en une ligne par constante et doit être écrite : le mot
« Justifier » ferme la porte à une simple liste. Piège symétrique fréquent : croire que $D$ est une force
parce qu'un ressort apparaît plus loin; ici $D$ apparaît en facteur d'un carré sans dimension, donc
c'est bien une énergie.

**Question 2**

**Stratégie.** On étudie $E_{p}$ par ses limites et son unique extremum, obtenu en annulant la dérivée
calculée en **Q4**. La position d'équilibre d'un point matériel soumis à une seule force conservative est
un extremum de $E_{p}$ ; l'équilibre est stable si c'est un minimum.
**Rédaction.** Posons $u(x) = e^{-\alpha(x-xe)} > 0$, de sorte que $E_{p}(x) = D (1 - u)^{2} \geq 0$.

— $E_{p}(x) = 0 \Leftarrow\Rightarrow u = 1 \Leftarrow\Rightarrow x = x_{e}$ ( $\alpha > 0$ donc $u$ est strictement décroissante et injective). Le
minimum de $E_{p}$, valeur $0$, est donc atteint en $x = x_{e}$ et seulement là.
—— QQtrauutaainnoddn $xx$ de $\rightarrow$ dsénc $+$ uroa $\infty$ îgte,sv $u$ eér $\rightarrow$ lsec $0$ t $0^{+}r^{+}$ o,ne $u$ itqcu $E$ re $o^{p}$ sî)t $\rightarrow$. fo $D$ rte:mlaenctouertb $Ee_{p}$ adcmroeîtt tl'raèssyvmitpeto(tmeuhrorréizpounltsaifledû $E^{p}$ à $=$ l'i $D$ nt.erpéné-

$E_{p}$

asymptote $E_{p} = D$

$xe$ minimum : équilibre stable $x$

**F** en **ig** $x$ **u** $=$ **re** $x$ **1**;–laPoctoeunrtbieeltdeendMvoerrsse $DE_{p}$ à $(x$ l$)$'in $=$ fi $D$ ni. $\bigl(1-e^{-\alpha(x-xe)}\bigr)^{2}$. Le minimum, de valeur nulle, est atteint

$e$

Le système possède donc une unique position d'équilibre, $x = x_{e}$ , et cet équilibre est **stable**
car $E_{p}$ y présente un minimum : écarté de $x_{e}$, le point matériel subit une force $F = -dE_{p}/dx$ qui
le ramène vers $x_{e}$. $\square$

**Commentaire du correcteur.** Trois défauts guettent le tracé. (i) Faire passer la courbe au-dessous
de l'axe des abscisses : $E_{p}$ est un carré multiplié par $D > 0$, elle est positive ou nulle, et son minimum
vaut exactement $0$. (ii) Oublier l'asymptote horizontale, alors qu'elle porte toute la question suivante.
(iii) Justifier la stabilité par « la dérivée est nulle » : la dérivée nulle caractérise l'équilibre, pas sa
stabilité — c'est le caractère minimal (dérivée seconde strictement positive, calculée en **Q5**) qui la
donne. La justification demandée tient en une phrase, comme l'énoncé le précise.

**Question 3**

**Stratégie.** $D$ se lit comme un écart d'ordonnées sur le graphe : la limite de $E_{p}$ en $+\infty$ moins la
valeur au minimum. La démarche à justifier est donc le calcul de cette limite.
**Rédaction.** Comme $\alpha > 0$, $x_{\rightarrow}lim_{+\infty}e^{-\alpha(x-xe)} = 0$, donc

$x_{\rightarrow}lim_{+\infty}E_{p}(x) = D(1 - 0)^{2} = D.$

Or $E_{p}(x_{e}) = 0$. Ainsi
$D =_{x\rightarrow}lim_{+\infty}E_{p}(x) - E_{p}(x_{e})$

est la profondeur du puits de potentiel : sur l'axe des ordonnées, $D$ est l'ordonnée de l'asymptote
horizontale, comptée depuis le minimum de la courbe. Physiquement, c'est l'énergie qu'il faut fournir
à la molécule au repos en $x_{e}$ pour éloigner indéfiniment les deux atomes l'un de l'autre : $D$ est
l' **énergie de dissociation** de la liaison $AB$.

$E_{p}$

$D$

$D$

$x_{e} x$

**Figure 2** – Lecture de $D$ : écart entre l'asymptote $E_{p} = D$ et le fond du puits $E_{p}(x_{e}) = 0$, c'est-àdire l'énergie de dissociation.

$\square$

**Commentaire du correcteur.** L'erreur classique consiste à placer $D$ à mi-hauteur, ou à le
confondre avec l'ordonnée du minimum (qui vaut $0$). La justification demandée (« en justifiant
la démarche ») est le passage à la limite : l'écrire, ne pas se contenter d'une flèche sur le dessin.
Attention aussi à ne pas identifier $D$ à l'énergie de dissociation mesurée : la molécule réelle
n'est jamais au repos au fond du puits, elle occupe au minimum le niveau $n = 0$ d'énergie $\frac{1}{2}\hslash\omega_{0}$
(partie I.2), de sorte que l'énergie de dissociation observée vaut $D - \frac{1}{2}\hslash\omega_{0}$. Le sujet ne le demande
pas; il ne faut donc pas affirmer l'égalité stricte sans nuance.

**Question 4**

**Stratégie.** Dérivation d'un carré composé avec une exponentielle. On pose $u = e^{-\alpha(x-xe)}$ une fois
pour toutes, ce qui rend la seconde dérivation immédiate.
**Rédaction.** Posons $u(x) = e^{-\alpha(x-xe)}$, donc $u^{\prime} = -\alpha u$ et $E_{p} = D(1 - u)^{2}$. Alors

$\frac{dE_{p}}{dx} = 2D(1 - u) \times (-u^{\prime}) = 2D(1 - u)\alpha u = 2\alpha D e^{-\alpha(x-xe)}\Bigl(1 - e^{-\alpha(x-xe)}\Bigr)$

ce qui est bien la relation annoncée.
En dérivant à nouveau, avec $\frac{dE_{p}}{dx} = 2\alpha D (u - u^{2})$ :

$2 \prime \prime \prime 2$
$\frac{d E_{p}}{dx^{2}} = 2\alpha D (u - 2uu ) = 2\alpha D u (1 - 2u) = 2\alpha D (-\alpha u)(1 - 2u) = 2\alpha D u(2u - 1),$

soit
$\frac{d E_{p}}{dx^{2}}^{2} = 2\alpha^{2}D e^{-\alpha(x-xe)}\Bigl(2e^{-\alpha(x-xe)} - 1\Bigr).$

$\square$

**Commentaire du correcteur.** Le signe de $u^{\prime} = -\alpha u$ est le seul endroit où l'on se trompe : il
produit deux erreurs de signe successives qui, si elles se compensent en **Q4**, ne se compensent plus
en **Q5** et donnent un $k$ négatif — donc un équilibre instable, en contradiction avec **Q2**. Un contrôle
rapide : à $x = x_{e}$ (donc $u = 1$) la dérivée première doit s'annuler et la dérivée seconde être positive,
puisque le point est un minimum. On peut aussi vérifier que $d^{2}E_{p}/dx^{2}$ change de signe en $u = 1/2$,
c'est-à-dire au point d'inflexion visible sur la figure.

**Question 5**

**Stratégie.** Évaluation en $x = x_{e}$ des trois expressions précédentes; en ce point $e^{-\alpha(x-xe)} = e^{0} = 1$,
ce qui rend les trois calculs immédiats.
**Rédaction.** En $x = x_{e}$ on a $u = 1$, donc, d'après (1) et **Q4** :

$E_{p}(x_{e}) = D(1 - 1)^{2} = 0 , \bigl(\frac{dE_{p}}{dx}\bigr)(x_{e}) = 2\alpha D \times 1 \times (1 - 1) = 0 ,$

$\bigl(\frac{d E_{p}}{dx^{2}}^{2}\bigr)(x_{e}) = 2\alpha^{2}D \times 1 \times (2 - 1) = 2\alpha^{2}D > 0.$

La nullité de la dérivée première confirme que $x_{e}$ est bien une position d'équilibre, et la stricte
positivité de la dérivée seconde confirme ( **Q2**) qu'il s'agit d'un minimum, donc d'un équilibre stable.
$\square$

**Commentaire du correcteur.** Question de contrôle : ces trois valeurs doivent être cohérentes avec
le tracé de **Q2**. Le seul risque est arithmétique ( $2 \times 1 \times (2 \times 1 - 1) = 2$, pas $4$). Noter que l'énoncé
impose l'ordre « $E_{p}(x_{e})$, puis $(dE_{p}/dx)(x_{e})$ et $(d^{2}E_{p}/dx^{2})(x_{e})$ » : il faut les trois, la dernière n'étant
pas facultative même si les deux premières sont nulles.

**Question 6**

**Stratégie.** Report des trois valeurs de **Q5** dans le développement limité fourni. Les deux premiers
termes disparaissent, il ne reste que le terme quadratique.
**Rédaction.** Le développement limité à l'ordre $2$ autour de $x_{e}$ donné par l'énoncé s'écrit

$E_{p}(x) \simeq E\{ p\}(\{x_{e}\})+(x - x_{e})\bigl(\frac{dE_{p}}{dx}\bigr)(x_{e})+\frac{1}{2}(x - x_{e})^{2} \bigl(\frac{d E_{p}}{dx^{2}}^{2}\bigr)(x_{e}),$

$=^{0} \{ =\}\{_{0} \} \{ =_{2}\}_{\alpha}\{_{2D} \}$

soit
$E_{p}(x) \simeq \frac{1}{2} (2\alpha^{2}D)(x - x_{e})^{2}.$

En identifiant à la forme $E_{p}(x) = \frac{1}{2}k(x - x_{e})^{2}$ demandée, il vient

$k = 2\alpha^{2}D$

et l'on vérifie l'homogénéité : $[\alpha^{2}D ] = m^{-2} \cdot J = Nm^{-1}$, qui est bien l'unité d'une constante de
raideur. $\square$

**Commentaire du correcteur.** L'identification n'est légitime que parce que les deux premiers
termes du développement s'annulent — c'est ce qui fait de l'approximation harmonique une approximation valable seulement au voisinage de la position d'équilibre, hypothèse rappelée par l'énoncé («
on ne considère que de petites variations de $x$ autour de $x_{e}$ »). Perdre le facteur $\frac{1}{2}$ du développement limité, ou l'appliquer deux fois, donne $k = \alpha^{2}D$ ou $k = 4\alpha^{2}D$ ; le contrôle d'homogénéité ne
les distingue pas, seul le calcul soigné le fait. Enfin, la constante $k$ ainsi obtenue est d'autant plus
grande que le puits est profond ( $D$) et étroit ( $\alpha$) : c'est cohérent.

**Question 7**

**Stratégie.** Application de la deuxième loi de Newton à l'atome $A$ seul, dans le référentiel d'étude
supposé galiléen. La molécule étant isolée, la seule force sur $A$ est celle du « ressort » modélisant la
liaison; son expression se déduit de $E_{p}$ par $F\vec = -\frac{dE_{p}}{dx_{A}} \vec{u}_{x}$.

**Rédaction.** Système : l'atome $A$, ponctuel, de masse $m_{A}$, repéré par $x_{A}$. Référentiel : celui de
l'énoncé, supposé galiléen. Bilan des forces : la molécule est isolée, on néglige donc toute action
extérieure; seule s'exerce la force de liaison, dérivant de l'énergie potentielle $E_{p} = \frac{1}{2}k(x - x_{e})^{2}$ avec
$x = x_{B} - x_{A}$.
Comme $\frac{\partial x}{\partial x_{A}} = -1$,

$F\vec_{B\rightarrow A} = -\frac{dE_{p}}{dx_{A}} \vec{u}_{x} = -k(x - x_{e}) \times (-1)\vec{u}_{x} = +k (x - x_{e})\vec{u}_{x}.$

Le signe se lit sur le dessin : si $x > x_{e}$ le ressort est étiré et tire $A$ vers $B$, c'est-à-dire dans le sens
$+\vec{u}_{x}$ puisque $x_{B} > x_{A}$.

ressort : raideur $k$, longueur à vide $x_{e}$
$mA F\vec_{B\rightarrow A} = +k(x -mxB_{e})\vec{u}_{x}$

$O x$
$x = x_{B} - x_{A}$
$x_{A} x_{B}$
$F\vec_{A\rightarrow B} = -k(x - x_{e})\vec{u}_{x}$

**Figure 3** – Modèle élastique de la molécule $AB$ dans le cas $x > x_{e}$ (ressort étiré) : les deux forces
sont opposées, chacune ramenant son atome vers l'autre.

La deuxième loi de Newton projetée sur $\vec{u}_{x}$ donne alors $m_{A}x\ddot_{A} = k (x - x_{e})$, soit

$x\ddot_{A} - \frac{k}{m_{A}}(x - x_{e}) = 0$

qui est l'équation (2). $\square$

**Commentaire du correcteur.** Le programme de TPC1 (partie M.2, lois de Newton) exige que
le système, le référentiel et le bilan des forces soient explicitement énoncés : les omettre coûte des
points même si l'équation finale est juste. Le point délicat est le signe : ici l'équation (2) porte un
signe $-$ devant $k/m_{A}$, ce qui peut surprendre — elle n'est pas de la forme « oscillateur harmonique
» car $x_{A}$ n'est pas la bonne variable. Ce n'est qu'en **Q9**, sur $x = x_{B} - x_{A}$, que l'on retrouvera un
oscillateur. Enfin, on ne néglige pas le poids ici : on l'ignore parce que le système est déclaré isolé
par l'énoncé — la nuance mérite d'être écrite.

**Question 8**

**Stratégie.** Même démarche, sur l'atome $B$. La troisième loi de Newton (action–réaction) donne
directement la force, opposée à celle de **Q7**.
**Rédaction.** Système : l'atome $B$, de masse $m_{B}$, repéré par $x_{B}$ ; même référentiel galiléen. Puisque
$\frac{\partial x}{\partial x_{B}} = +1$,

$F\vec_{A\rightarrow B} = -\frac{dE_{p}}{dx_{B}} \vec{u}_{x} = -k (x - x_{e})\vec{u}_{x} = -F\vec_{B\rightarrow A},$

conformément à la troisième loi de Newton. Physiquement : si $x > x_{e}$, le ressort étiré tire $B$ vers $A$,
donc dans le sens $-\vec{u}_{x}$.
La deuxième loi de Newton projetée sur $\vec{u}_{x}$ s'écrit $m_{B}x\ddot_{B} = -k(x - x_{e})$, soit

$x\ddot_{B} + \frac{k}{m_{B}}(x - x_{e}) = 0$

**le signe devant** $k/m_{B}$ **est donc le signe** $+$. $\square$

**Commentaire du correcteur.** La question ne demande pas seulement l'équation, elle demande de
préciser le signe : la réponse doit contenir la phrase « le signe est $+$ », faute de quoi la question n'est
pas traitée. Le contrôle est immédiat par la troisième loi de Newton : les deux forces étant opposées
et les deux équations (2) et (3) portant la même quantité $k(x-x_{e})$, les signes devant $k/m_{A}$ et $k/m_{B}$
doivent être opposés.

**Question 9**

**Stratégie.** On soustrait membre à membre (2) et (3) pour faire apparaître $x\ddot = x\ddot_{B} - x\ddot_{A}$, puis on
regroupe les deux masses en une seule.
**Rédaction.** D'après **Q7** et **Q8** :
$x\ddot_{A} = \frac{k}{m_{A}}(x - x_{e}), x\ddot_{B} = -\frac{k}{m_{B}}(x - x_{e}).$

Comme $x = x_{B} - x_{A}$ et que $x\bigl(_{A}$, $x_{B}$ sont $\bigr)$ deux fois dérivables, $x\ddot = x\ddot_{B} - x\ddot_{A}$ et donc
$x\ddot = -k \frac{1}{m_{A}} + \frac{1}{m_{B}} (x - x_{e}) = -k \frac{m_{A} + m_{B}}{m_{A}m_{B}} (x - x_{e}).$

Posons $\mu = \frac{m_{A}m_{B}}{m_{A} + m_{B}}$ (bien défini car $m_{A} + m_{B} > 0$), de sorte que $\frac{1}{\mu} = \frac{1}{m_{A}} + \frac{1}{m_{B}}$. En multipliant

par $\mu$ :
$\mu x\ddot = -k(x - x_{e})$ soit $\mu x\ddot + kx = kx_{e}, \mu = \frac{m_{A}m_{B}}{m_{A} + m_{B}}.$

$\square$

**Commentaire du correcteur.** Deux vérifications à porter sur la copie. (i) Homogénéité : $\mu$ est
bien une masse (produit de deux masses divisé par une masse). (ii) Cas limite : si $m_{B} \gg m_{A}$ alors
$\mu$ at $\rightarrow$ ten $m$ d $u_{A}$ (—c'els'tatloemcaeslodu'urdneselritaidso'anncCr–aHge).fiLxe'erertesuerullal'patluosmceolmégmerunveiberest, cde'éqcuriireest $\mu$ le $=$ co $m$ mp $+$ ort $m$ emeonut
$A B$
$\mu = (m_{A} + m_{B})/2$; le calcul ci-dessus l'exclut. Noter enfin que le mouvement du centre de masse a
disparu de l'équation : la soustraction l'a éliminé, ce qui est précisément l'intérêt de la variable $x$.

**Question 10**

**Stratégie.** L'équation de **Q9** est celle d'un oscillateur harmonique en la variable $X = x-x_{e}$ ; on lit
la pulsation propre, puis on convertit en fréquence.
**Rédaction.** Posons $X = x - x_{e}$ ; comme $x_{e}$ est une constante, $\ddot{X} = x\ddot$ et l'équation de **Q9** devient

$\ddot{X} + \frac{k}{\mu} X = 0.$

$\sqrt{k/\mu}$
C'est l'équation canonique d'un oscillateur harmonique de pulsation propre $\omega_{0} =$ (le coefficient
$k/\mu$ est bien strictement positif). La fréquence des petites oscillations vaut donc

$\surd$
$f0 = \frac{\omega_{0}}{2\pi} = \frac{1}{2\pi} \frac{k}{\mu}$

$\square$

**Commentaire du correcteur.** Le programme de TPC1 (partie S.4) insiste sur l'universalité du
modèle de l'oscillateur harmonique : la reconnaissance de la forme canonique doit être immédiate.
Piège récurrent : confondre pulsation et fréquence et répondre $f_{0} = \surd k/\mu$ — l'énoncé demande
explicitement la fréquence, le facteur $2\pi$ n'est pas décoratif, et il se propage jusqu'à **Q15**. Le changement de variable $X = x - x_{e}$ doit être écrit : sans lui, l'équation $\mu x\ddot + kx = kx_{e}$ n'est pas sous
forme canonique (elle a un second membre).

**Question 11**

**Stratégie.** L'onde électromagnétique se propage dans le vide à la célérité $c$; on relie longueur d'onde
et fréquence, puis on injecte **Q10**.
**Rédaction.** Dans le vide, $\lambda_{0} = \frac{c}{f_{0}}$, donc

$\sigma_{0} = \frac{1}{\lambda_{0}} = \frac{f_{0}}{c}$

et, en reportant l'expression de $f_{0}$ obtenue en **Q10** :

$\surd$
$\sigma0 = \frac{1}{2\pi c} \frac{k}{\mu}$

$\sqrt{k/\mu} -_{1} -_{1} -_{1}$
On vérifie l'homogénéité : est en $s$ et $c$ en $ms$ , donc $\sigma_{0}$ est bien en $m$ — les spectroscopistes l'expriment usuellement en $cm^{-1}$, unité employée en Q15. $\square$

**Commentaire du correcteur.** La résonance a lieu quand la fréquence de l'onde excitatrice égale
la fréquence propre : c'est la fréquence, et non la longueur d'onde ni le nombre d'onde, qui est
commune à l'onde et à l'oscillateur. Écrire $\sigma_{0} = c/f_{0}$ (inverse) est l'erreur la plus fréquente; le
contrôle d'homogénéité la détecte immédiatement. Attention enfin à la conversion en $cm^{-1}$ pour la
suite : $1 m^{-1} = 10^{-2} cm^{-1}$.

**Question 12**

**Stratégie.** Les deux ressorts sont montés en parallèle entre le même support fixe et le même point
matériel : ils subissent donc le même allongement. On somme les deux forces et on identifie à celle
d'un ressort unique.
**Rédaction.** Repérons le point matériel par son abscisse $x$ comptée depuis le support fixe $O$ (figure 4); les deux ressorts, de longueur à vide $x_{e}$, ont alors tous deux la longueur $x$ et donc le même
allongement $x - x_{e}$.

$k$
$\mu$

$-2k(x - x_{e})\vec{u}_{x}$
$k$

$O x$

**Figure 4** – Deux ressorts identiques en parallèle (figure 4 de l'énoncé) : même allongement $x - x_{e}$,
donc forces qui s'ajoutent. Cas $x > x_{e}$ représenté.

Chaque ressort exerce sur le point matériel la force $-k(x-x_{e})\vec{u}_{x}$, donc la somme des forces vaut

$\sum F\vec = -k(x - x_{e})\vec{u}_{x} - k(x - x_{e})\vec{u}_{x} = -2k (x - x_{e})\vec{u}_{x}.$

Par définition, la raideur équivalente $k_{éq,2}$ est celle du ressort unique, de même longueur à vide $x_{e}$,
qui exercerait la même force : $\sum F\vec = -k_{éq,2}(x - x_{e})\vec{u}_{x}$. En identifiant,

$k_{éq,2} = 2k$

$\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est l'hypothèse « même allongement
» : c'est elle, et elle seule, qui distingue le montage en parallèle du montage en série (où c'est la force
qui est commune et où les raideurs s'ajoutent en inverse, $1/k_{éq} = 2/k$). Comme les deux ressorts ont
ici la même longueur à vide $x_{e}$ et sont fixés aux deux mêmes points, l'égalité des allongements est
immédiate; il faut néanmoins l'écrire. Enfin, l'énoncé impose de passer par « la somme des forces
exercées sur le point matériel » : un raisonnement énergétique, quoique correct, ne répond pas à la
question posée.

**Question 13**

**Stratégie.** Généralisation immédiate de **Q12**; l'énoncé dispense de la démonstration.
**Rédaction.** Trois ressorts identiques, de même raideur $k$ et de même longueur à vide $x_{e}$, placés en
parallèle, subissent le même allongement $x - x_{e}$ et exercent donc chacun la force $-k(x - x_{e})\vec{u}_{x}$. Par
le même raisonnement qu'en **Q12** :
$k_{éq,3} = 3k$

et plus généralement $k_{éq,p} = pk$ pour $p$ ressorts identiques en parallèle. $\square$

**Commentaire du correcteur.** « Sans démonstration » ne signifie pas « sans phrase » : la réponse
doit rappeler en une ligne pourquoi la généralisation est licite (même allongement pour les trois
ressorts). C'est aussi l'occasion de mesurer la portée du modèle : il suppose qu'une liaison double
est exactement « deux liaisons simples côte à côte », ce que la chimie quantique dément (liaisons $\sigma$
et $\pi$ n'ont ni la même nature ni la même énergie). La confrontation de **Q15** permettra de quantifier
l'écart.

**Question 14**

**Stratégie.** On reprend la relation de **Q11** en y substituant la raideur équivalente; la masse réduite,
elle, est inchangée puisque ce sont les mêmes atomes.
**Rédaction.** La relation de **Q11**, $\sigma_{0} = \frac{1}{2\pi c}$ , reste valable en remplaçant $k$ par la raideur
$\sqrt{k_{éq}/\mu}$
équivalente de la liaison considérée, la masse réduite $\mu$ n'étant pas modifiée (les deux atomes sont
les mêmes). D'où, avec **Q12** et **Q13** :

$\sqrt{2}\sqrt{3}\surd \surd$
$\sigma_{0,2} = \frac{1}{2\pi c} \frac{2k}{\mu} = \sigma_{0}, \sigma_{0,3} = \frac{1}{2\pi c} \frac{3k}{\mu} = \sigma_{0}.$

$\surd$
Le nombre d'onde d'absorption croît donc avec la multiplicité de la liaison, comme $p$. $\square$

**Commentaire du correcteur.** L'invariance de $\mu$ est l'hypothèse cachée de la question : elle doit
être énoncée, sans quoi la comparaison de **Q15** n'a au $\surd$ c n sens. Erreur d'échelle classique : écrire
$\frac{u}{2}$
$\sigma_{0,2} = 2\sigma_{0}$ en oubliant la racine carrée — le facteur $\simeq 1,41$ et le facteur $2$ conduisent à des
attributions différentes en **Q15**.

**Question 15**

**Stratégie.** Les trois liaisons proposées mettent en jeu les mêmes atomes ( $C$ et $N$), donc la même
masse réduite : d'après **Q14**, le classement des nombres d'onde suit exactement le classement des
multiplicités. On attribue par ordre croissant, puis on teste quantitativement le modèle.
**Rédaction.** Les trois liaisons C–N, C=N et C $\equiv$ N unissent les mêmes atomes : $\mu$ est identique pour
$\surd$
les trois. D'après **Q14**, $\sigma_{0,p} = p\sigma_{0}$ est une fonction strictement croissante de la multiplicité $p$. Le
classement des nombres d'onde reproduit donc celui des multiplicités :

C–N $: 1,30 \cdot 10^{3} cm^{-1},$ C=N $: 1,65 \cdot 10^{3} cm^{-1},$ C $\equiv$ N $: 2,20 \cdot 10^{3} cm^{-1}.$

Test quantitatif du modèle. En prenant $\sigma_{0} = 1,30 \cdot 10^{3} cm^{-1}$ comme référence, le modèle prédit
$\sqrt{3}_{3 3 -1}\surd 3 3 -_{1}$
$2 \times 1,30 \cdot 10 = 1,84 \cdot 10 cm$ et $\times 1,30 \cdot 10 = 2,25 \cdot 10 cm ,$

à comparer aux valeurs mesurées $1,65 \cdot 10^{3}$ et $2,20 \cdot 10^{3} cm^{-1}$ : l'écart relatif est de $11 \%$ pour la
double liaison et de seulement $2 \%$ pour la triple. Le modèle « une liaison multiple = plusieurs ressorts
identiques en parallèle » restitue donc correctement l'ordre des trois absorptions, mais seulement
l'ordre de grandeur des écarts : il surestime la raideur de la double liaison, ce qui était prévisible
puisqu'une liaison $\pi$ n'est pas énergétiquement équivalente à une liaison $\sigma$. $\square$

**Commentaire du correcteur.** L'attribution seule ne suffit pas : la justification (même $\mu$, donc
$\sigma_{0}$ croît avec $k_{éq}$, donc avec la multiplicité) est le cœur de la question. Le test numérique n'est pas
exigé par l'énoncé, mais il est peu coûteux et c'est exactement la démarche de modélisation que le
programme met en avant — confronter la prédiction du modèle à la mesure et énoncer ses limites.
Attention enfin à ne pas inverser le raisonnement : ce n'est pas parce que la liaison triple est « plus
courte » qu'elle absorbe plus haut dans ce modèle, c'est parce qu'elle est plus raide ( $x_{e}$ n'intervient
pas dans $\sigma_{0}$).

**I.2 — Modèle quantique**

**Question 16**

**Stratégie.** On injecte la forme stationnaire $\psi(x,t) = \varphi(x)e^{-iEt/\hslash}$ dans l'équation de Schrödinger
rappelée par l'énoncé, puis on simplifie par l'exponentielle, qui ne s'annule jamais.
**Rédaction.** Avec $\psi(x,t) = \varphi(x)e^{-iEt/\hslash}$, les deux dérivées valent

$\frac{\partial\psi}{\partial t} = -\frac{iE}{\hslash} \varphi(x)e^{-iEt/\hslash}, \frac{\partial^{2}\psi}{\partial x^{2}} = \frac{d^{2}\varphi}{dx^{2}}(x)e^{-iEt/\hslash}.$

L'équation de Schrödinger s'écrit alors

$i\hslash\bigl(-\frac{iE}{\hslash}\bigr)\varphi e^{-iEt/\hslash} = -\frac{\hslash^{2}}{2\mu} \frac{d^{2}\varphi}{dx^{2}} e^{-iEt/\hslash} + V (x)\varphi e^{-iEt/\hslash}.$

Or $i\hslash \times (-iE/\hslash) = E$ et, pour tout $t$, $e^{-iEt/\hslash} /= 0$ : on peut donc simplifier par ce facteur, ce qui
élimine le temps — c'est le sens de l'appellation « état stationnaire ». Il reste

$E \varphi(x) = -\frac{\hslash^{2}}{2\mu} \frac{d^{2}\varphi}{dx^{2}} + V (x)\varphi(x),$ soit $\frac{d^{2}\varphi}{dx^{2}} + \frac{2\mu}{\hslash^{2}}\bigl(E - V (x)\bigr)\varphi(x) = 0.$

En remplaçant $V (x)$ par son expression (5), $V (x) = \frac{1}{2}\mu\omega_{0}^{2}x^{2}$ :

$\frac{d^{2}\varphi(x)}{dx^{2}} + \frac{2\mu}{\hslash^{2}} \bigl(E - \frac{1}{2}\mu\omega_{0}^{2}x^{2}\bigr)\varphi(x) = 0$

qui est l'équation (6). $\square$

**Commentaire du correcteur.** L'équation de Schrödinger n'est pas exigible au programme de TPC
(la partie S.12 est explicitement qualitative et proscrit toute « dérive calculatoire ») : elle est donc
donnée, et la question ne teste que la manipulation des dérivées partielles. Deux pièges : (i) oublier
que $\varphi$ ne dépend pas de $t$, donc que $\partial\psi/\partial t$ ne porte que sur l'exponentielle; (ii) simplifier par $e^{-iEt/\hslash}$
sans dire pourquoi c'est licite — une exponentielle complexe de module $1$ ne s'annule jamais, il suffit
de l'écrire. Enfin, le signe de $i\hslash \times (-iE/\hslash)$ : $-i^{2} = +1$, donc le résultat est $+E$.

**Question 17**

**Stratégie.** Application directe de la formule de développement limité rappelée en annexe, avec $a = x$
et un accroissement $\pm dx$.
**Rédaction.** L'annexe donne $f(x) \simeq f(a) + (x - a)f^{\prime}(a) + \frac{1}{2}(x - a)^{2}f^{\prime\prime}(a)$. Appliquée à $\varphi$, au point
$a = x$, avec un accroissement $+dx$ puis $-dx$ (supposé petit devant l'échelle de variation de $\varphi$) :

$\varphi(x + dx) \simeq \varphi(x) + dx \frac{d\varphi}{dx}(x) + \frac{dx^{2}}{2} \frac{d^{2}\varphi}{dx^{2}}(x)$

$\varphi(x - dx) \simeq \varphi(x) - dx \frac{d\varphi}{dx}(x) + \frac{dx^{2}}{2} \frac{d^{2}\varphi}{dx^{2}}(x)$

(le terme d'ordre 1 change de signe, celui d'ordre 2 non, car $(-dx)^{2} = dx^{2}$). $\square$

**Commentaire du correcteur.** Le seul piège est le signe du terme d'ordre 2 dans le second développement : $(-dx)^{2} = +dx^{2}$. Une erreur ici fait disparaître la dérivée seconde en Q18 et détruit
tout le schéma numérique. Écrire les deux développements l'un sous l'autre rend la suite évidente.

**Question 18**

**Stratégie.** On additionne les deux développements de **Q17** : les termes d'ordre 1 s'éliminent, ne
laissant que la dérivée seconde.
**Rédaction.** En sommant membre à membre les deux relations de **Q17**, les termes en $dx\varphi^{\prime}(x)$ se
compensent :
$\varphi(x + dx) + \varphi(x - dx) \simeq 2\varphi(x) + dx^{2} \frac{d^{2}\varphi}{dx^{2}}(x).$

En isolant la dérivée seconde (licite car $dx /= 0$) :

$\frac{d^{2}\varphi(x)}{dx^{2}} = \frac{\varphi(x + dx) - 2\varphi(x) + \varphi(x - dx)}{dx^{2}}$

$\square$

**Commentaire du correcteur.** La formule obtenue est la différence finie centrée d'ordre 2. Deux
arepmpraorxqiumeastiuotnilepsoàurpo $d$ r $x$ terfinsiu,rclea qcuoepiele:slyemsbigonlee $\simeq=$ dne'es **Q** t **1** v **7** alarbalpepqelua'iàt)l;a eltiml'iételim $dx$ ina $\rightarrow$ tio $0$ n (dcu'estterumnee

d'ordre 1 est précisément ce qui rend le schéma centré plus précis qu'un schéma décentré. Ne pas
oublier le facteur $dx^{2}$ au dénominateur : une analyse dimensionnelle ( $\varphi$ divisé par une longueur au
carré) le contrôle.

**Question 19**

**Stratégie.** Transcription littérale de **Q18** au point discret $x_{i}$, avec le pas $\mathtt{D}\mathtt{x}$ et les notations $\varphi_{i} =$
$\varphi(x_{i})$.
**Rédaction.** Les points $x_{i}$ sont régulièrement espacés du pas $\mathtt{D}\mathtt{x}$, donc $x_{i}+\mathtt{D}\mathtt{x} = x_{i+1}$ et $x_{i}-\mathtt{D}\mathtt{x} = x_{i-1}$.
En écrivant **Q18** au point $x = x_{i}$ avec $dx = \mathtt{D}\mathtt{x}$ :

$\bigl(\frac{d^{2}\varphi}{dx^{2}}\bigr)_{x_{i}} = \frac{\varphi_{i+1} - 2\varphi_{i} + \varphi_{i-1}}{\mathtt{D}\mathtt{x}^{2}}$

relation valable pour $i \in \{1,...,N - 2\}$, seuls indices pour lesquels $\varphi_{i-1}$ et $\varphi_{i+1}$ existent.

$\varphi i-1 \mathtt{D}\mathtt{x} \varphi i \mathtt{D}\mathtt{x} \varphi i+1$

$x_{0} = -L xi-1 xi xi+1 x_{N-1} = Lx$

**Figure 5** – Discrétisation de $[-L,L]$ en $N$ points de pas $\mathtt{D}\mathtt{x}$ et molécule à trois points servant à
approcher $\varphi^{\prime\prime}$ en $x_{i}$.

$\square$

**Commentaire du correcteur.** Il faut préciser le domaine de validité des indices : la formule ne
s'applique ni en $i = 0$ ni en $i = N -1$, ce qui explique que le code n'initialise pas $\varphi$ par la récurrence
mais par des conditions aux limites ( **Q24**). L'énoncé note $x_{i} = i \cdot \mathtt{D}\mathtt{x}$; comme le tableau **X** balaie
$[-L,L]$ (question **Q22**), la relation exacte est $x_{i} = -L + i \cdot \mathtt{D}\mathtt{x}$ — le décalage d'origine ne change
rien à la formule ci-dessus, qui ne fait intervenir que des écarts, mais il intervient dans le terme en
$x_{i}^{2}$ de **Q20** et il faut donc utiliser **X[i]** dans le code, pas **i\*Dx**.

**Question 20**

**Stratégie.** On écrit (6) au point $x_{i}$, on y remplace la dérivée seconde par l'expression discrète de
**Q19** et l'énergie par sa valeur quantifiée (4), puis on isole $\varphi_{i+1}$.
**Rédaction.** L'équation (6) évaluée en $x = x_{i}$ donne

$\bigl(\frac{d^{2}\varphi}{dx^{2}}\bigr)_{x_{i}} = -\frac{2\mu}{\hslash^{2}} \bigl(E - \frac{1}{2}\mu\omega_{0}^{2}x_{i}^{2}\bigr)\varphi_{i} = \frac{2\mu}{\hslash^{2}} \bigl(\frac{1}{2}\mu\omega_{0}^{2}x_{i}^{2} - E\bigr)\varphi_{i}.$

En y reportant **Q19** et en multipliant par $\mathtt{D}\mathtt{x}^{2}$ :

$\varphi_{i+1} - 2\varphi_{i} + \varphi_{i-1} = \frac{2\mu}{\hslash^{2}} \bigl(\frac{1}{2}\mu\omega_{0}^{2}x_{i}^{2} - E\bigr)\mathtt{D}\mathtt{x}^{2} \varphi_{i}.$

O $\omega$ r $\bigl($, $\frac{1}{2}$ d $\mu$'a $\omega$ pr $xè_{2}$ s$-$ (4 $($) $n$, $+E \frac{1}{2}=)\hslash(\bigr)n$, d $+$'où $\frac{1}{2})\hslash\omega_{0}$. En factorisant $\omega_{0}$ dans la parenthèse, $\frac{1}{2}\mu\omega_{0}^{2}x_{i}^{2} - (n + \frac{1}{2})\hslash\omega_{0} =$

$0 0 i$

$\varphi_{i+1} - 2\varphi_{i} + \varphi_{i-1} = \frac{2\mu\omega_{0}}{\hslash^{2}} \bigl(\frac{1}{2}\mu\omega_{0}x_{i}^{2} - (n + \frac{1}{2})\hslash\bigr)\mathtt{D}\mathtt{x}^{2} \varphi_{i}.$

En isolant $\varphi_{i+1}$ et en mettant $2\varphi_{i}$ en facteur :

$\varphi_{i+1} = 2\Bigl[1 + \frac{\mu\omega_{0}}{\hslash^{2}} \bigl(\frac{1}{2}\mu\omega_{0}x_{i}^{2} - (n + \frac{1}{2})\hslash\bigr)\mathtt{D}\mathtt{x}^{2}\Bigr]\varphi_{i} - \varphi_{i-1}$

qui est exactement l'équation (7). $\square$

**Commentaire du correcteur.** C'est la question pivot de la partie : tout le code 1 en dépend. Le
seul point technique est le passage du facteur $2$ à l'extérieur du crochet, qui oblige à diviser par $2$
le coefficient $2\mu\omega_{0}/\hslash^{2}$ — d'où le $\mu\omega_{0}/\hslash^{2}$ de l'équation (7). Contrôle d'homogénéité indispensable :
$\frac{\mu\omega0}{\hslash^{2}} \times \hslash \times \mathtt{D}\mathtt{x}^{2}$ a la dimension de $\frac{\mu\omega0\mathtt{D}\mathtt{x}^{2}}{\hslash}$, c'est-à-dire d'une masse fois une vitesse fois une longueur
divisée par $\hslash$ : sans dimension, comme il se doit puisqu'on l'ajoute à $1$. Le crochet étant sans
dimension, $\varphi_{i+1}$ a la même dimension que $\varphi_{i}$.

**Question 21**

**Stratégie.** $L$ est défini comme l'abscisse d'intersection du potentiel avec le niveau $n = 5$ : on écrit
l'égalité $V (L) = E(n = 5)$ et on résout en $L$, en ne retenant que la racine positive.

**Rédaction.** L'énoncé définit $L$ par $V (x = L) = E(n = 5)$, soit, avec (5) et (4) :
$\frac{1}{2}\mu\omega_{0}^{2}L^{2} = \bigl(5 + \frac{1}{2}\bigr)\hslash\omega_{0} = \frac{11}{2}\hslash\omega_{0}.$

En divisant par $\frac{1}{2}\mu\omega_{0}^{2} > 0$ :

$2 \surd$
$L = \frac{11\hslash}{\mu\omega_{0}} =\Rightarrow L = \frac{11\hslash}{\mu\omega_{0}}$

(seule la racine positive a un sens, $L$ étant une demi-largeur).
Application numérique de contrôle (non demandée mais immédiate) : avec $\hslash = 1,05 \cdot 10^{-34} Js$,
$\mu = 10^{-28} kg$ et $\omega_{0} = 10^{14} rads^{-1}$,

$\sqrt{1,155 \cdot 10^{-19}} -_{10}$
$L = \frac{11 \times 1,05 \cdot 10^{-34}}{10^{-28} \times 10^{14}} = \surd = 3,4 \cdot 10 m,$

en accord avec l'axe des abscisses de la **figure 7**, qui s'étend de $-3,4 \cdot 10^{-10}$ à $+3,4 \cdot 10^{-10} m$.

**Ligne 11 du code Python 1 :**
```
L = np.sqrt(11 * hbar / (mu * omega0)) # Q21
```
$V (x)$

$\frac{E5}{E}$
$\frac{E4}{3}$

$\frac{E2}{E}$
$\frac{E1}{0}$

$-_{L} L x$

$2 2 \sqrt{\hslash/\mu\omega_{0}}$
**Figure 6** – Puits harmonique $V (x) = \frac{1}{2}\mu\omega_{0}x$ (unités réduites $x/$ et $V/\hslash\omega_{0}$) et six premiers
niveaux $E_{n} = (n + \frac{1}{2})\hslash\omega_{0}$. $L$ est l'abscisse où $V$ coupe le niveau $E_{5}$.

$\square$
**Commentaire du correcteur.** tes à éviter. (i) Prendre $n = 5$ dans $E = n\hslash\omega_{0}$ au lieu de
$\frac{Deux fau}{10\hslash/\mu\omega_{0}}$
$(n+\frac{1}{2})\hslash\omega_{0}$ : on obtiendrait $L = \surd$ , écart de $5 \%$ sur $L$, ce qui suffirait à faire diverger le tracé
au bord. (ii) Écrire `np.sqrt(11*hbar/mu*omega0)` sans les parenthèses au dénominateur : Python
évalue de gauche à droite et calcule $11\hslash\omega_{0}/\mu$, soit une valeur $10^{28}$ fois trop grande. Le contrôle de
l'ordre de grandeur sur la figure 7 est ici le meilleur garde-fou : $L$ doit valoir quelques dixièmes de
nanomètre, soit la taille d'une molécule.

**Question 22**

**Stratégie.** L'annexe fournit `np.linspace(a, b, n)`, qui engendre exactement $n$ valeurs régulièrement espacées entre $a$ et $b$ inclus : c'est la commande adaptée à un intervalle $[-L,L]$ discrétisé en
$N$ points.
**Rédaction.** Le tableau `X` doit contenir les $N$ positions régulièrement espacées de $-L$ à $+L$, bornes
comprises :

```
X = np.linspace(-L, L, N) # Q22
```
On a alors $\mathtt{X}[0] = -L$, $\mathtt{X}[\mathtt{N} - 1] = +L$ et $x_{i} = -L + i\mathtt{D}\mathtt{x}$. $\square$

**Commentaire du correcteur.** L'exemple de l'annexe est explicite : `np.linspace(3, 10, 5)` rend
`[3. 4.75 6.5 8.25 10.]`, donc $5$ valeurs, bornes incluses. Écrire `np.linspace(-L, L, N-1)` ou
`np.linspace(0, L, N)` contredit l'énoncé (« les `N` positions discrètes accessibles à la particule dans
l'intervalle $[-L,L]$ »). Rappelons que le programme d'informatique de tronc commun n'exige la
connaissance d'aucun module : c'est bien l'annexe du sujet qui fait autorité ici, et il faut s'y référer
explicitement.

**Question 23**

**Stratégie.** Deux écritures équivalentes; l'énoncé laisse le choix. Le pas est l'écart entre deux points
consécutifs du tableau, ou la longueur $2L$ divisée par le nombre d'intervalles, qui vaut $N - 1$ et non
$N$.
**Rédaction.** Les $N$ points délimitent $N - 1$ intervalles de même longueur sur $[-L,L]$, de longueur
totale $2L$ :
```
Dx = X[1] - X[0] # Q23 (à partir du tableau X)
```
ou, de façon strictement équivalente,
```
Dx = 2 * L / (N - 1) # Q23 (à partir de L et N)
```
$\square$

**Commentaire du correcteur.** La faute classique est `2*L/N` : elle introduit une erreur relative de
$1/N = 10^{-4}$ sur le pas, invisible à l'œil sur le tracé mais qui décale légèrement l'énergie propre du
schéma. La première écriture, `X[1]-X[0]`, est plus robuste car elle reste juste quel que soit le mode
de construction de `X` : c'est celle qu'on préférera.

**Question 24**

**Stratégie.** La récurrence (7) est d'ordre 2 : elle a besoin de deux valeurs initiales. L'énoncé les fournit
sous la forme $\varphi(x_{0}) = 0$ et $\varphi(x_{1}) = 1$. La création du tableau rempli de zéros donne gratuitement la
première.

**Rédaction.**
```
phi = np.zeros(N) # Q24 (tableau de taille N rempli de 0)
phi[1] = 1 # Q24 (condition phi(x_1) = 1)
```
La condition $\varphi(x_{0}) = 0$ est automatiquement réalisée par `np.zeros`, qui initialise toutes les cases à
$0$; il ne reste donc qu'à imposer $\varphi(x_{1}) = 1$. $\square$

**Commentaire du correcteur.** L'énoncé ventile la question sur deux lignes : la ligne 17 crée le
tableau, la ligne 18 l'initialise. Répondre `phi = np.zeros(N)` seul laisse la ligne 18 vide et la récurrence produit alors le tableau identiquement nul — solution mathématique de (7), mais dépourvue
de sens physique (une fonction d'onde nulle partout ne se normalise pas, et la ligne 26 diviserait par
zéro). Le choix $\varphi(x_{1}) = 1$ est arbitraire : il fixe une amplitude que la normalisation de la ligne 26
corrigera de toute façon.

Question 25

Stratégie. Transcription de l'équation (7). Les indices utilisables sont ceux pour lesquels $\varphi_{i-1}$, $\varphi_{i}$
existent et $\varphi_{i+1}$ est à remplir : $i$ va donc de $1$ à $N - 2$ inclus.

Rédaction. La récurrence calcule $\varphi_{i+1}$ à partir de $\varphi_{i}$ et $\varphi_{i-1}$. Le premier indice utilisable est $i = 1$
(les cases $0$ et $1$ sont initialisées); le dernier est $i = N - 2$, pour lequel on remplit la dernière case
$N - 1$. Comme `range(a, b)` exclut la borne $b$, on écrit `range(1, N - 1)` :
```
for i in range(1, N - 1): # Q25
phi[i + 1] = 2 * (1 + mu * omega0 / hbar**2
* (0.5 * mu * omega0 * X[i]**2
- (n + 0.5) * hbar) * Dx**2) * phi[i] - phi[i - 1]
```
(l'expression peut évidemment tenir sur une seule ligne; elle est coupée ici pour la lisibilité). $\square$

Commentaire du correcteur. Trois pièges d'indice et de traduction. (i) `range(N)` déborderait du
tableau à la dernière itération ( `phi[N]` n'existe pas); `range(0, N-1)` lirait `phi[-1]`, qui en Python
désigne la dernière case et non une case inexistante : l'erreur serait silencieuse, donc particulièrement dangereuse. (ii) Utiliser iDx au lieu de X[i] : le tableau commence à $-L$, pas à $0$ (cf. Q19). (iii)
Écrire `hbar**2` et non `hba` $r^{2} : enPython,$ `^` $estunoprateurbitbit,pasunepuissance.V rificationfaiteenexcutantleprogrammecomplt,onretrouveexactementla$ `figure 7` $:\varphi$
```
sans zéro pour` $n = 0$ `avec un maximum` $\simeq 7,4 \cdot 10^{4}$ `en` $x = 0$`, un zéro pour` $n = 1$ `avec
des extremums en` $x \simeq \pm1,0 \cdot 10^{-10} m$`, deux zéros pour` $n = 2$ `avec des extremums en
```
$x \simeq \pm1,6 \cdot 10^{-10} m$`.`

Question 26
```
Stratégie. Interprétation probabiliste de la fonction d'onde, seul contenu quantique
exigible ici (programme TPC2, partie S.12).
dpReaérdtapicrctéuisloeennc.ee.nEntrPeamréclaecnsoinqsauébeqsuceqinustasnetsiq` $x$ `uee,t` $\vert x\varphi+(xd)x\vert^{2}$`;` $dx\vert\varphi$ `e` $($ `s` $x$ `t`$)\vert^{2}$ `laesptrodboanbciluinteé ddeenstirtoéuvdeerplraobabilité
```
$K = \int_{-L}^{L} \vert\varphi(x)\vert^{2} dx$
```
est la probabilité de trouver la particule quelque part dans l'intervalle` $[-L,L]$`.
Imposer
```
$\frac{K = 1}{uve avec}$
```
c'est affirmer que la particule se tro certitude dans l'intervalle` $[-L,L]$ `:
c'est la condition de normalisation de la fonction d'onde. Elle traduit ici que la
```
`particule est effectivement localisée dans` $[-L,L]$`, hypothèse posée par l'énoncé.` $\square$
```
Commentaire du correcteur. La réponse attendue tient en une phrase, mais elle doit
clRo'éniptnoetnnédigrrreall«ees` $\varphi$ `suderesutxtonuiotnrgmrlééeedid»eonmetassitn:euna` $\vert$ `e` $\varphi$ `c` $\vert$ `c` $r^{2}$ `eesefssoitrbmluuenleavtadiueotnns,` $1$ `itpcéaasrduelnaeprpeoaxbrpatlbiiiccluailtteiéoyndeepshptyrséciseqeruntecaei;,neemtent.
```
```
répondre « l'énergie est conservée » est hors sujet. On notera que la normalisation
impose au passage l'unité de` $\varphi$ `:` $m^{-1/2}$ `à une dimension — ce qu` $\surd$ `confirme l'ordre de
```
$4 5 \frac{e}{L} 4 -_{1/2}$
```
grandeur` $10$ `–` $10$ `des ordonnées de la figure 7, comparable à` $1/ \simeq 5 \cdot 10 m$ `.
```
Question 27
```
Stratégie. Transcription de la méthode des rectangles à gauche rappelée par l'énoncé
:pasonessotmmceons` $f$ `t` $(x$ `a` $n_{i})$ `t` $\times$`,` $($ `é` $xg_{i+}$ `a` $l_{1}-$ `à` $x\mathtt{D}_{i})\mathtt{x}$`,suqru'toonuspeluets dionntcerfvaacltloersiséelré.mentaires. Ici` $f = \vert\varphi\vert^{2}$ `et le
```

```
Rédaction. Avec un pas constant,` $x_{i+1} - x_{i} = \mathtt{D}\mathtt{x}$ `pour tout` $i$`, et l'énoncé donne
```
$K \simeq \sum_{i=0}^{N-2}\bigl(x_{i+1} - x_{i}\bigr)\vert\varphi(x_{i})\vert^{2} = \mathtt{D}\mathtt{x}\sum_{i=0}^{N-2}\vert\varphi_{i}\vert^{2}.$

`La somme porte sur les` $N - 1$ `intervalles élémentaires, donc sur les indices` $i \in$
$\{0,...,N - 2\}$`, c'est-à-dire range(N-1). En utilisant np.sum et abs de l'annexe :`
```
I = np.sum([abs(phi[i])**2 for i in range(N-1)]) * Dx # Q27
```
```
La ligne 26, phi = phi / np.` $\surd$ `s t(I), réalise alors la normalisation demandée en Q26
```
$\frac{qr}{K}$
`: si` $\varphi$ `est remplacée par` $\varphi/$ `, l'intégrale devient` $K/K = 1$`.` $\square$

`Commentaire du correcteur. Deux points de vigilance. (i) Le nombre de termes :` $N$
```
points définissent` $N - 1$ `intervalles, donc range(N-1) et non range(N) — la méthode
des rectangles` à gauche `ignore la dernière valeur` $\varphi_{N-1}$`, ce que le squelette du
```
`code confirme par son range(N-1) partiel déjà écrit. (ii) La valeur absolue :` $\varphi$
```
geésntérraéleiltlée,deatnsl'caennperxoegrfaomumren,itmajiusst` $\vert\varphi$ `e` $\vert m^{2}$ `enetstablsa.sEenuflien,éclraitduirveiscioornrepcatre` $\surd e_{\frac{n}{I}}$ `tàoultae
```
```
ligne 26 impose` $I > 0$ `: c'est garanti dès que` $\varphi$ `n'est pas identiquement nulle,
d'où l'importance de l'initialisation de Q24.
```
$\varphi$ (u.a.)

$n = 0$ (0 zéro)
$n = 1$ (1 zéro)
$n = 2$ (2 zéros)

$-L -1 1 L x/x_{0}$

**Figure 7** – Allur rois premi $\surd$ ères fonctions d'onde produites par le code 1, en variable réduite
$\frac{e des t}{\hslash/\mu\omega_{0}}$
$x/x_{0}$ avec $x_{0} = \surd$ (soit $L = 11x_{0}$). Le nombre de zéros vaut $n$ ; la parité alterne. À comparer
à la figure 7 de l'énoncé.
## Partie II — Principe de fonctionnement d'un spectrophotomètre in-
## frarouge

II.1 — Étude de la source infrarouge

Question 28
```
Stratégie. Remplissage des sous-couches par ordre d'énergie croissante (règle
de Klechkowski), puis lecture de la période et du groupe dans la classification
périodique.
```
`Rédaction. Le nickel a` $Z = 28$ `électrons. L'ordre de remplissage` $1s,2s,2p,3s,3p,4s,3d$
`conduit à`
$2 2 6 2 6 2 8 2 8$
$\frac{Ni : 1s 2s 2p 3s 3p 4s 3d soit [Ar]4s 3d}{2 + 6 + 2 + 6 + 2 + 8 = 28 électrons).}$

`(vérification :` $2 +$

```
Position dans la classification. Le nombre quantique principal le plus élevé
occupé est` $n = 4$ `: le nickel appartient à la` $4^{e}$ `période. Les électrons de valence
sont ceux des sous-couches` $4s$ `et` $3d$`, au nombre de` $2 + 8 = 10$ `: c'est un élément du
```
`bloc` $d$`, du groupe 10.` $\square$
```
Commentaire du correcteur. La sous-couche` $4s$ `se remplit avant la` $3d$ `(règle de
Klechkowski :` $n + \ell$ `croissant, puis` $n$ `croissant) ; écrire` $...3d^{10}4s^{0}$ `ou` $...3d^{8}4s^{2}$ `dans
le désordre est toléré si l'ordre de remplissage est explicité, mais l'inversion
pure et simple` $3p^{6}3d^{8}4s^{2}$ `sans commentaire est fautive. Le nickel n'est pas une des
exceptions de la règle (contrairement au chrome voisin,` $[Ar]4s^{1}3d^{5}$`) : inutile de
chercher une configuration « exceptionnelle » ici. Pour le groupe, la règle du bloc
```
$d$ `est : numéro de groupe` $=$ `nombre d'électrons` $(n-1)d+ns$`, soit` $8+2 = 10$ `— répondre`
```
« groupe VIII » relève d'une notation ancienne que la question, qui demande « le
groupe », n'attend plus.
```
Question 29
```
Stratégie. On décompte les atomes d'une maille cubique à faces centrées en pondérant
chaque position par la fraction de l'atome contenue dans la maille, puis on applique
la substitution décrite.
Rédaction. Dans une maille cubique à faces centrées :
— les` $8$ `sommets sont partagés entre` $8$ `mailles : contribution` $8 \times \frac{1}{8} = 1$ `;
— les` $6$ `centres de faces sont partagés entre` $2$ `mailles : contribution` $6 \times \frac{1}{2} = 3$`.
Soit` $4$ `atomes par maille au total. L'énoncé précise que deux atomes situés aux
centres de deux faces opposées sont des atomes de chrome, les autres faces restant
occupées par du nickel. Ces deux positions de face comptent chacune pour` $\frac{1}{2}$ `:
```
$N_{Cr} = 2 \times \frac{1}{2} = 1$ `et` $N_{Ni} = 4 - 1 = 3$
```
La maille contient donc 1 atome de chrome et 3 atomes de nickel, ce qui correspond
à la stœchiométrie` $Ni_{3}Cr$`.
```
Cr Cr

Ni

$a$

**Figure 8** – Maille de l'alliage : réseau cubique à faces centrées où les deux centres de faces opposées
(gauche et droite, en blanc) sont occupés par du chrome. Décompte : $8\times \frac{1}{8} +4\times \frac{1}{2} = 3$ Ni et $2\times \frac{1}{2} = 1$
Cr.

$\square$
```
Commentaire du correcteur. La maille CFC est la seule maille dont la connaissance
soit exigible au programme de chimie de TPC1 : son décompte (` $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$`)
doit être immédiat et écrit, pas récité. L'erreur la plus fréquente est de compter
```
$2$ `atomes de chrome (en oubliant que deux mailles voisines se partagent un centre`
```
de face), ce qui donnerait` $NiCr$ `au lieu de` $Ni_{3}Cr$ `et fausserait Q30. On remarquera
```

```
que la substitution brise la symétrie cubique du motif chimique — la maille n'est
plus rigoureusement cubique en toute rigueur cristallographique ; l'énoncé conserve
néanmoins un paramètre` $a$ `unique, hypothèse qu'il faut accepter et qu'il est honnête
de signaler.
```
Question 30
```
Stratégie. La masse volumique est le rapport de la masse contenue dans une maille
au volume de cette maille. On exprime la masse à partir du décompte de Q29 et des
masses molaires, via le nombre d'Avogadro.
Rédaction. La masse d'une maille est la somme des masses des atomes qu'elle contient.
La masse d'un atome de nickel vaut` $M_{Ni}/N_{A}$ `et celle d'un atome de chrome` $M_{Cr}/N_{A}$`.
D'après Q29 :
```
$m_{maille} = \frac{3M_{Ni} + M_{Cr}}{N_{A}}.$
```
Le volume de la maille cubique d'arête` $a$ `vaut` $a^{3}$`, donc
```
$\mu_{NiCr} = \frac{m_{maille}}{a^{3}} = \frac{3M_{Ni} + M_{Cr}}{N_{A} a^{3}} =\Rightarrow a = \bigl(\frac{3M_{Ni} + M_{Cr}}{\mu_{NiCr} N_{A}}\bigr)^{1/3}$
```
Contrôle d'homogénéité :` $\frac{kgmol^{-1}}{kgm^{-3} \times mol^{-1}} = m^{3}$`, dont la racine cubique est bien une
```
`longueur.` $\square$
```
Commentaire du correcteur. La question demande une expression littérale : y glisser
des valeurs numériques est hors sujet, d'autant que l'énoncé donne lui-même le
résultat (` $a = 350$ `pm) à la question suivante. Deux fautes récurrentes : oublier
le facteur` $3$ `devant` $M_{Ni}$ `(ce qui reviendrait à compter un seul atome de chaque),
et diviser par` $N_{A}$ `deux fois. Attention à la lettre` $\mu$`, qui désigne ici une masse
volumique et qui, dans la partie I, désignait une masse réduite : deux grandeurs
sans rapport, ce qu'il est prudent de signaler sur la copie.
```
Question 31
```
Stratégie. Dans un réseau CFC d'atomes assimilés à des sphères identiques, les plus
proches voisins sont en contact le long de la diagonale d'une face : la distance
entre deux atomes voisins est la moitié de cette diagonale.
Rédaction. Considérons une face du cube : elle porte quatre atomes aux sommets
et un au centre. L'atome central de la face est le plus proche voisin des quatre
atomes de sommet` $\sqrt{2}$`, et la distance qui les sépare vaut la moitié de la diagonale de
```
$a$
```
la face, soit` $\frac{a}{2} = \sqrt{2}$`. Aucune autre distance interatomique n'est plus petite :
```
$\sqrt{2}$
```
le long d'une arête, deux atomes sont distants de` $a > a/$ `. Donc
```
$a 35 2$
$d = \sqrt{2} = \surd_{\frac{0}{2}} pm =\Rightarrow d \simeq 2,5 \cdot 10 pm = 247 pm$

$\sqrt{2}$
```
en utilisant l'aide au calcul` $350/ \simeq 247$`. (On en déduirait, si les rayons étaient
```
`identiques,` $r = d/2 \simeq 124$ `pm.)` $\square$
```
Commentaire du correcteur. L'aide aux calculs fournie par l'énoncé contient quatre
valeurs don` $\surd$ `t ne seule est utile : c'est un test de compréhension géométrique.
```
$\frac{u}{2}$
```
Choisir` $350 \simeq 495$ `revient à prendre la diagonale entière (deux fois trop grand)
```

$\sqrt{3}$
```
; choisir` $350/ \simeq 202$ `revient à confondre CFC et cubique centré, où le contact se
fait le long de la grande diagonale du cube. La justification géométrique — contact
selon la diagonale de face — doit figurer, sans quoi la valeur numérique n'est
qu'un tirage au sort parmi les quatre proposées. Enfin, l'hypothèse « atomes de
rayons identiques » est explicitée par l'énoncé : elle est fausse en toute rigueur
(` $r_{Cr} /= r_{Ni}$`), ce qui est bien le sens du conditionnel employé (« dans un modèle où il
serait formé »).
```
Question 32
```
Stratégie. Effet Joule dans un conducteur ohmique parcouru par un courant d'intensité
```
$I$`, avec la résistance donnée par l'énoncé.`
```
Rédaction. Le filament est un conducteur ohmique de résistance` $R$ `parcouru par le
courant constant` $I$`. La puissance électrique qu'il reçoit est dissipée entièrement
par effet Joule :
```
$P_{élec} = RI^{2}$ `avec` $R = \frac{4L}{\gamma\pi D^{2}},$

`d'où`
$P_{élec} = \frac{4LI^{2}}{\gamma \pi D^{2}}$

$\square$
```
Commentaire du correcteur. Question de cours d'une ligne (loi de Joule, programme
S.2 de TPC1) : la traiter en trois lignes serait du temps perdu. Le seul risque est
```
`d'écrire` $P = UI$ `sans relier` $U$ `à` $RI$`, ou` $P = RI$ `(non homogène). Un contrôle :` $\gamma$
```
étant une conductivité, la résistance lui est inversement proportionnelle — c'est
bien ce que donne l'expression fournie.
```
Question 33
```
Stratégie. On applique la loi de Stefan donnée par l'énoncé aux deux sources de
rayonnement (filament à` $T_{s}$`, gaz à` $T_{a}$`) et on multiplie par l'aire de la surface
d'échange, la surface latérale du cylindre.
Rédaction. Le filament est un cylindre de diamètre` $D$ `et de longueur` $L$ `: sa surface
latérale d'échange vaut
```
$S = \pi DL$

`(on néglige les deux disques d'extrémité, d'aire` $2 \times \pi D^{2}/4$`, négligeable devant` $\pi DL$
`dès que` $L \gg D$`).`
```
D'après la loi de Stefan rappelée par l'énoncé, le filament, corps noir à la
température` $T_{s}$`, rayonne la puissance surfacique` $\sigma T_{s}^{4}$ `; il reçoit simultanément du
gaz, corps noir à` $T_{a}$`, la puissance surfacique` $\sigma T_{a}^{4}$`. Le bilan net, compté positivement
du filament vers le gaz, s'écrit
```
$P_{ray} = \sigma \pi DL\bigl(T_{s}^{4} - T_{a}^{4}\bigr)$

$\square$
```
Commentaire du correcteur. L'énoncé insiste sur l'existence de deux sources de
rayonnement : ne retenir que` $\sigma T_{s}^{4}$ `(le filament seul) est l'erreur attendue, et elle
rend l'équation (8) inaccessible. Le programme de TPC2 (partie E.6, rayonnement
thermique) précise qu'aucune formule n'est exigible : c'est bien pourquoi la loi
de Stefan est donnée, et il faut la citer comme telle. Attention enfin à la surface
```

```
d'échange : c'est la surface latérale` $\pi DL$`, et non la section` $\pi D^{2}/4$ `ni le volume ;
le fait de négliger les extrémités mérite une demi-ligne de justification.
```
Question 34
```
Stratégie. Même schéma, avec la loi de Newton donnée par l'énoncé et la même surface
d'échange.
Rédaction. La loi de Newton fournie donne la puissance surfacique échangée par
conducto-convection entre le solide à` $T_{s}$ `et le fluide à` $T_{a}$ `:` $\varphi_{c} = h(T_{s} - T_{a})$`. Sur la
même surface latérale` $S = \pi DL$ `:
```
$P_{conv} = h\pi DL\bigl(T_{s} - T_{a}\bigr)$

`comptée, comme` $P_{ray}$`, positivement du filament vers le gaz.` $\square$
```
Commentaire du correcteur. La cohérence des conventions de signe entre Q33 et Q34
est le vrai enjeu : les deux puissances doivent être comptées dans le même sens,
faute de quoi le bilan de Q35 donne une équation fausse. Deuxième point : la même
surface` $\pi DL$ `sert aux deux modes de transfert, ce qui n'a rien d'évident a priori
et doit être dit — c'est ce qui permettra de simplifier par` $\pi DL$ `en Q35.
```
Question 35
```
Stratégie. Bilan de puissance sur le filament en régime permanent : ce qu'il reçoit
électriquement égale ce qu'il cède au gaz par les deux voies. On simplifie ensuite
par` $\pi DL$ `et on réorganise pour retrouver la forme (8).
Rédaction. Système : le filament. Régime : permanent, puisque la température
d'équilibre` $T_{s}$ `est atteinte — l'énergie interne du filament est donc constante et
sa dérivée temporelle est nulle. Le premier principe appliqué au filament s'écrit
alors
```
$0 = P_{élec} - P_{ray} - P_{conv},$

`soit, avec Q32, Q33 et Q34 :`

$\frac{4LI^{2}}{\gamma\pi D^{2}} = \sigma\pi DL\bigl(T_{s}^{4} - T_{a}^{4}\bigr) + h\pi DL\bigl(T_{s} - T_{a}\bigr).$
```
On divise les deux membres par` $\pi DL > 0$ `; le premier membre devient
```
$\frac{4LI^{2}}{\gamma\pi D^{2}} \times \frac{1}{\pi DL} = \frac{4I^{2}}{\gamma\pi^{2}D^{3}},$

`d'où`
$\frac{4I^{2}}{\gamma\pi^{2}D^{3}} = \sigma T_{s}^{4} - \sigma T_{a}^{4} + hT_{s} - hT_{a}.$
```
En regroupant dans un membre les termes en` $T_{a}$ `:
```
$\sigma T_{a}^{4} + hT_{a} = \sigma T_{s}^{4} + hT_{s} - \frac{4I^{2}}{\gamma\pi^{2}D^{3}}$

`qui est bien l'équation (8).`

$P_{ray} = \sigma\pi DL(T_{s}^{4} - T_{a}^{4})$

gaz environnant : $T_{a}$

$P_{élec}$
filament : $Ts$, diamètre $D$, longueur $L D$
$= \frac{4LI^{2}}{\gamma\pi D^{2}}$
$L$

$P_{conv} = h\pi DL(T_{s} - T_{a})$

**Figure 9** – Bilan de puissance sur le filament en régime permanent : la puissance Joule reçue est
intégralement évacuée vers le gaz, par rayonnement et par conducto-convection.

$\square$
```
Commentaire du correcteur. C'est un « montrer que » : chaque étape doit être écrite,
en particulier la simplification par` $\pi DL$ `qui fait passer de` $D^{2}$ `à` $D^{3}$ `et fait
apparaître` $\pi^{2}$ `— deux transformations où l'on se trompe volontiers. L'hypothèse de
régime permanent doit être énoncée : c'est elle qui annule la variation d'énergie
interne. Enfin, on remarquera que le signe` $-$ `devant le terme Joule dans (8) traduit
un fait physique : plus le filament est chauffé, plus` $T_{a}$ `est élevée — puisque le
second membre diminue et que` $T \mapsto \sigma T^{4} + hT$ `est strictement croissante sur` $\mathbb{R}^{+}$`.
```
Question 36
```
Stratégie. On écrit l'équation (8) sous la forme` $f(T_{a}) = 0$`, en passant tout dans le
même membre, puis on la transcrit avec les noms de variables du code.
Rédaction. L'équation (8) équivaut à` $f(T_{a}) = 0$ `avec
```
$f(T) = \sigma T^{4} + hT - \bigl(\sigma T_{s}^{4} + hT_{s} - \frac{4I^{2}}{\gamma\pi^{2}D^{3}}\bigr).$
```
La fonction` $f$ `est continue et strictement croissante sur` $\mathbb{R}^{+}$ `(somme de deux fonctions
strictement croissantes,` $\sigma > 0$ `et` $h > 0$`) : l'équation` $f(T) = 0$ `y admet donc au plus
une solution, ce qui justifie l'emploi de la dichotomie.
```
`Ligne 11 du code Python 2 :`

`def f(T):`
```
return sigma*T**4 + h*T - (sigma*Ts**4 + h*Ts - 4*I**2/(gamma*3.14159265**2*D**3))
```
```
Le code 2 n'important aucun module, la constante` $\pi$ `y est écrite explicitement ; si
```
`numpy avait été importé comme dans le code 1, on écrirait np.pi à sa place.` $\square$
```
Commentaire du correcteur. La question précise « en fonction des variables globales
Ts, h, I, gamma et de D » : la portée lexicale (rappelée par l'annexe A du programme
d'informatique) autorise en effet l'accès à ces variables depuis le corps de f
sans les passer en paramètres. Deux pièges : (i) définir f comme le membre de
gauche seul de (8) — la fonction ne s'annulerait pas à la solution ; (ii) écrire
gamma*pi**2*D**3 sans parenthèses englobantes au dénominateur, ce qui multiplierait
au lieu de diviser. Contrôle numérique immédiat :` $f(T_{s}) = 4I^{2}/(\gamma\pi^{2}D^{3}) > 0$`, donc la
racine est nécessairement inférieure à` $T_{s}$ `— le gaz est plus froid que le filament,
ce qui est physiquement requis.
```

Question 37
```
Stratégie. Transcription littérale de l'algorithme décrit par l'énoncé, en respectant
le squelette imposé (lignes 15 à 23) : condition d'arrêt sur la largeur de l'intervalle,
calcul du milieu, sortie anticipée si le milieu est racine exacte, puis choix du
demi-intervalle selon les signes.
Rédaction. L'énoncé fixe la règle : si` $f(a)$ `et` $f(m)$ `sont de même signe, la racine
est dans` $[m,b]$ `(on remplace` $a$ `par` $m$`) ; sinon elle est dans` $[a,m]$ `(on remplace` $b$ `par
```
$m$`). On itère tant que la largeur` $b - a$ `dépasse la précision voulue` $\epsilon$`.`
```
def dichotomie(f, a, b, eps): # Q37
while b - a > eps:
m = (a + b) / 2
if f(m) == 0:
return m
if f(a) * f(m) > 0:
a = m
else:
b = m
return (a + b) / 2
```
```
Correction et terminaison. L'invariant de boucle est : la racine appartient
```
`à` $[a,b]$`. Il est vrai à l'entrée puisque` $f(a)$ `et` $f(b)$ `sont de signes opposés et` $f$
```
continue (théorème des valeurs intermédiaires) ; il est conservé par les deux
branches, par construction. La largeur` $b - a$ `est divisée par` $2$ `à chaque tour :
partant de` $b_{0} - a_{0} = 1000 - 298 = 702$ `a boucle s'arrête dès que` $702/2^{p} \leq 1$`,
```
$\frac{K, l}{10}$
```
soit` $p \geq log_{2}(702) \simeq 9,5$`, donc au bout de itérations. La valeur renvoyée, milieu
```
`du dernier intervalle, est à moins de` $\epsilon/2$ `de la racine.` $\square$
```
Commentaire du correcteur. La condition d'arrêt while b - a > eps est le point noté
: écrire while abs(f(m)) > eps confond une précision sur l'abscisse (des kelvins)
avec une précision sur l'ordonnée (des` $W m^{-2}$`), et rend le programme dépendant de
la pente de` $f$`. Deuxième piège : tester if f(a) > 0 and f(m) > 0 au lieu du produit
— c'est correct mais oublie le cas où les deux sont négatifs, cas qui se produit
ici puisque` $f(298) < 0$ `et` $f(m) < 0$ `aux premières itérations. Le test du produit
couvre les deux. Enfin, la ligne 23 doit renvoyer` $(a + b)/2$ `et non` $a$ `ou` $b$ `: cela
divise par deux l'erreur maximale.
```
Question 38
```
Stratégie. On confronte la valeur affichée aux données du code : à` $T_{s}$ `d'abord, puis
aux ordres de grandeur des trois flux en jeu, enfin à la précision demandée.
Rédaction. Le calcul rend` $T_{a} \simeq 986 K$ `alors que le filament est à` $T_{s} = 1,00 \cdot 10^{3} K$ `:
l'écart n'est que de
```
$T_{s} - T_{a} \simeq 14 K,$ `soit` $1,4 \%$ `de` $T_{s}.$

`Trois commentaires s'imposent.`
```
(i) Le sens de l'écart est correct.` $T_{a} < T_{s}$ `: le gaz est plus froid que le
filament, qui est bien la source chaude. C'est ce que garantit le calcul de Q36
(` $f(T_{s}) > 0$ `et` $f$ `strictement croissante).
(ii) La faiblesse de l'écart s'explique par les données numériques. La puissance
```

`surfacique Joule vaut`

$\frac{4I^{2}}{\gamma\pi^{2}D^{3}} = \frac{4 \times (25,0)^{2}}{10^{7} \times \pi^{2} \times (2,00 \cdot 10^{-3})^{3}} \simeq 3,2 \cdot 10^{3} W m^{-2},$
```
à comparer à l'émission propre du filament` $\sigma T_{s}^{4} = 5,67 \cdot 10^{4} W m^{-2}$ `: la puissance
à évacuer ne représente que` $5,6 \%$ `de ce que le filament rayonne déjà. Un écart de
température de quelques pour cent suffit donc à déséquilibrer les deux rayonnements
de la quantité voulue. Par ailleurs, avec` $h = 1,00 W m^{-2} K^{-1}$`, le flux conducto-convectif
ne vaut que` $h(T_{s} - T_{a}) \simeq 14 W m^{-2}$`, soit` $0,4 \%$ `du flux total évacué : le transfert
est ici presque exclusivement radiatif, la loi de Newton ne joue pratiquement aucun
rôle.
(iii) La précision affichée est trompeuse. L'appel se fait avec` $\epsilon = 1 K$ `: le
troisième chiffre significatif de « 986 » est donc à la limite de ce que l'algorithme
garantit. Surtout, les données du code ne comportent que trois chiffres significatifs
```
`(` $D = 2,00 \cdot 10^{-3} m$`,` $\gamma = 1,00 \cdot 10^{7} Sm^{-1}$`,` $h = 1,00 W m^{-2} K^{-1}$`) : annoncer` $T_{a} = 986 K$
```
plutôt que` $T_{a} \simeq 9,9 \cdot 10^{2} K$ `est excessif.
Limite du modèle. Le modèle enferme le filament dans un gaz supposé corps
noir à température uniforme` $T_{a}$`, sans aucune autre voie d'évacuation : toute la
puissance Joule doit donc être absorbée par ce seul gaz, d'où une température de
gaz nécessairement très proche de celle du filament. Dans un spectrophotomètre
réel, le gaz échange aussi avec les parois de l'enceinte, et sa température est
```
`bien inférieure à` $986 K$`.` $\square$
```
Commentaire du correcteur. « Commenter au regard des données numériques » appelle
des chiffres, pas une appréciation qualitative : la comparaison à` $T_{s}$`, le poids
relatif des deux modes de transfert et la question du nombre de chiffres significatifs
sont les trois angles attendus. Une réponse du type « la valeur est plausible » ne
vaut rien. Inversement, il ne faut pas conclure que le calcul est faux : il est
exact dans le modèle posé, et c'est le modèle, non le code, qu'il faut critiquer.
```
II.2 — Monochromateur à réseau

Question 39
```
Stratégie. Différence de marche entre deux rayons issus de deux fentes consécutives,
avant et après le réseau. On projette les vecteurs unitaires des directions incidente
et diffractée sur le vecteur qui joint les deux fentes ; les surfaces d'onde (planes,
puisque le faisceau incident est parallèle et l'observation se fait à l'infini)
fournissent les deux plans de référence.
Rédaction. Notons` $F_{1}$ `et` $F_{2}$ `deux fentes consécutives,` $F_{1}$ `étant au-dessus de` $F_{2}$ `sur
la figure 9. Choisissons le repère` $(O,\vec{u}_{x},\vec{u}_{y})$ `avec` $\vec{u}_{x}$ `normal au réseau (dans le sens
de propagation) et` $\vec{u}_{y}$ `dans le plan du réseau, dirigé de` $F_{2}$ `vers` $F_{1}$ `; les angles
sont comptés algébriquement depuis la normale, positivement dans le sens indiqué
par le «` $+$ `» de la figure 9. On a alors
```
$-F-_{1}-F\rightarrow_{2} = -a\vec{u}_{y}, \vec{u}_{i} = cosi_{0} \vec{u}_{x} + sini_{0} \vec{u}_{y}, \vec{u}_{d} = cos\theta \vec{u}_{x} + sin\theta \vec{u}_{y}.$
```
Le faisceau incident étant parallèle, les surfaces d'onde amont sont les plans
perpendiculaires à` $\vec{u}_{i}$ `; les rayons étant diffractés parallèlement dans la direction
```
$\theta$`, les surfaces d'onde aval sont les plans perpendiculaires à` $\vec{u}_{d}$`. La différence de`
```
marche se calcule donc entre un plan d'onde amont` $(\Sigma_{i})$ `et un plan d'onde aval` $(\Sigma_{d})$`,
tous deux communs aux deux rayons. Choisissons-les passant par` $F_{1}$`.
```

(1)
réseau

$\frac{\theta}{d}F1 (\Sigma )$ (2)

$a$
$(\Sigma i) K$
$i_{0}$
$F_{2}$
$H$

**Figure 10** – Différence de marche entre deux fentes consécutives. $(\Sigma_{i})$ et $(\Sigma_{d})$ sont les plans d'onde
amont et aval passant par $F_{1}$ ; $H$ et $K$ sont les pieds des perpendiculaires abaissées de $F_{1}$ et $F_{2}$.
```
Le chemin optique supplémentaire par avant le réseau par le rayon (2) par
rapport au rayon (1), depuis` $(\Sigma_{i})$`, vaut` $\frac{couru}{HF_{2}} = \vec{u}_{i} \cdot -F-_{1}-F\rightarrow_{2}$`. Le` $c_{\frac{hemi}{F_{2}K}}$ `n supplé`$-$ `m`$-$ `e`$-$ `n` $\rightarrow$ `taire
```
```
parcouru après le réseau par le rayon (2), jusqu'à` $(\Sigma_{d})$`, vaut` $- = -\vec{u}_{d} \cdot F_{1}F_{2}$`. Au
total, le milieu étant homogène d'indice` $1$ `:
```
$\delta_{2/1} = \bigl(\vec{u}_{i} - \vec{u}_{d}\bigr) \cdot -F-_{1}-F\rightarrow_{2} = \bigl(sini_{0} - sin\theta\bigr) \times (-a)$

`soit` $\delta_{2/1} = a\bigl(sin\theta - sini_{0}\bigr)$

$\square$
```
Commentaire du correcteur. Le réseau n'est pas au programme de TPC — le programme
de TPC2 ne traite en interférences que les trous d'Young et le Michelson, et précise
qu'« aucun autre interféromètre à division du front d'onde n'est exigible ». C'est
bien pourquoi l'énoncé donne le dispositif, la figure et le résultat : la question
ne teste que la notion de différence de marche entre deux plans d'onde, celle-là au
programme (partie S.9.1). Deux exigences en découlent. (i) Il faut nommer les deux
plans d'onde de référence (amont et aval) : sans eux, la différence de marche n'est
pas définie, car les rayons ne se rejoignent qu'à l'infini. (ii) Il faut fixer
et écrire la convention d'orientation des angles — c'est elle, et elle seule, qui
décide du signe final ; avec l'orientation inverse on obtiendrait` $a(sini_{0} - sin\theta)$`,
et un candidat qui ne précise pas sa convention ne peut pas justifier le signe de
l'énoncé.
```
Question 40
```
Stratégie. On identifie l'équation (9) à une condition d'interférences constructives
```
$\delta = p\lambda$ `à` $N$ `ondes.` $\bigl( \bigr)$
```
Rédaction. L'équation (9) se réécrit` $a sin\theta - sini_{0} = -\lambda$`, c'est-à-dire, d'après Q39
:
```
$\delta_{2/1} = -\lambda = p\lambda$ `avec` $p = -1.$
```
Or deux ondes interfèrent constructivement lorsque leur différence de marche est
un multiple entier de la longueur d'onde. Comme la différence de marche est la même
entre deux fentes consécutives quelconques du réseau, les ondes issues de toutes
les fentes sont alors en phase deux à deux, et l'intensité résultante est maximale.
```

```
L'équation (9) exprime la condition d'interférences constructives à
la sortie du réseau, dans la direction` $\theta$`, pour la longueur d'onde` $\lambda$`,
à l'ordre de diffraction` $p = -1$`. À une direction` $\theta$ `donnée correspond
alors une seule longueur d'onde : c'est cette dispersion angulaire qui
permet au monochromateur de sélectionner une bande étroite de longueurs
d'onde.
```
$\square$
```
Commentaire du correcteur. La question dit « rappeler le sens physique » : une
réponse purement algébrique («` $\delta = -\lambda$ `») ne suffit pas, il faut nommer le phénomène
(interférences constructives), préciser l'ordre (` $p = -1$`) et dire à quoi cela
sert (dispersion, sélection en longueur d'onde). Attention à ne pas confondre
l'ordre` $p = -1$ `avec l'ordre` $0$ `: à l'ordre` $0$ `(` $\theta = i_{0}$`) toutes les longueurs d'onde
émergent dans la même direction et aucune séparation spectrale n'est possible —
c'est précisément pourquoi un monochromateur travaille toujours à un ordre non nul.
```
Question 41
```
Stratégie. Propriété du foyer image d'une lentille mince convergente : les rayons
parallèles à l'axe optique convergent en` $F^{\prime}$`. On en tire` $\theta$`, puis` $i_{0}$ `par l'équation
(9).
Rédaction. La lentille est placée parallèlement au réseau, donc son axe optique
est normal au réseau : c'est la direction` $\theta = 0$`. Or, d'après les lois de l'optique
géométrique dans les conditions de Gauss, tout faisceau de rayons parallèles à
l'axe optique converge au foyer image` $F^{\prime}$`. Réciproquement, les rayons qui arrivent
en` $F^{\prime}$ `sont ceux qui sortent du réseau parallèlement à l'axe optique :
```
$\theta = 0$
```
En reportant dans l'équation (9) écrite pour` $\lambda = \lambda_{0}$ `:
```
$sin0 = sini_{0} - \frac{\lambda_{0}}{a} =\Rightarrow sini_{0} = \frac{\lambda_{0}}{a} =\Rightarrow i_{0} = arcsin\bigl(\frac{\lambda_{0}}{a}\bigr)$
```
Cette expression n'a de sens que si` $\lambda_{0} \leq a$`, c'est-à-dire` $\sigma_{0} \geq 1/a = 3,0 \cdot 10^{3} cm^{-1}$ `:
au-delà de cette longueur d'onde, l'ordre` $-1$ `n'existe pas et la fente ne peut plus
```
`être atteinte dans ces conditions.` $\square$
```
Commentaire du correcteur. Le cœur de la question est la propriété du foyer image,
notion de TPC1 (partie S.1, formation des images) : elle doit être invoquée nommément.
L'erreur classique est de croire que` $\theta = i_{0}$ `(le rayon « qui va tout droit ») ou que
```
$F^{\prime}$ `reçoit le rayon passant par le centre optique :` $F^{\prime}$ `est sur l'axe, donc seule la`
```
direction` $\theta = 0$ `y converge. La discussion d'existence de l'` $arcsin$ `n'est pas demandée,
```
`mais elle est le réflexe attendu dès qu'on écrit une fonction réciproque :` $arcsin$
```
n'est défini que sur` $[-1,1]$`.
```
Question 42
```
Stratégie. Dans les conditions de Gauss, un faisceau parallèle incliné de` $\theta$ `sur
l'axe converge dans le plan focal image au point d'ordonnée` $x = f^{\prime} tan\theta \simeq f^{\prime}\theta$`. On
écrit que ce point est le bord supérieur de la fente.
```

```
Rédaction. Un faisceau de rayons parallèles faisant l'angle` $\theta$ `avec l'axe optique
converge, dans le plan focal image (où se trouve la fente de sortie, à la distance
```
$f^{\prime}$ `de la lentille), au point d'ordonnée`

$x = f^{\prime} tan\theta \simeq f^{\prime} \theta$
```
l'approximation` $tan\theta \simeq \theta$ `étant précisément l'hypothèse des conditions de Gauss
(angles petits).
```
lentille $(f^{\prime})$ fente de sortie

$\frac{\theta b/2}{F^{\prime} axe o}^{\ell}b$
ptique

$f^{\prime}$

**Figure 11** – Dans le plan focal image, le faisceau incliné de $\theta$ converge en $x \simeq f^{\prime}\theta$. L'angle limite
$\theta_{\ell}$ est celui qui amène le point de convergence sur le bord supérieur de la fente, en $x = b/2$.
```
La fente de sortie, de largeur` $b$`, est centrée sur` $F^{\prime}$ `(figure 10) : son bord
supérieur est donc à l'ordonnée` $x = +b/2$`. L'angle limite` $\theta_{\ell}$ `vérifie donc` $f^{\prime}\theta_{\ell} = b/2$`,
soit
```
$\theta_{\ell} = \frac{b}{2f^{\prime}}$
```
Application numérique de contrôle :` $\theta_{\ell} = \frac{0,1}{2 \times 100} = 5 \cdot 10^{-4} rad$`, très petit devant` $1$ `—
```
`les conditions de Gauss sont bien respectées.` $\square$
```
Commentaire du correcteur. Le facteur` $2$ `est tout l'enjeu : la fente a pour largeur
totale` $b$`, donc pour demi-largeur` $b/2$`. L'oublier double la résolution calculée en
Q43 et détruit l'accord avec la notice. Deuxième point : la fente est dans le plan
focal image de la lentille (c'est ce qu'indique la cote` $f^{\prime}$ `de la figure 10), ce qui
autorise la formule` $x = f^{\prime}\theta$ `; le dire explicitement.
```
Question 43

`Stratégie. On applique l'équation (9) à l'angle limite` $\theta_{\ell}$`, avec la valeur de` $sini_{0}$
```
trouvée en Q41, puis on double l'écart pour tenir compte des deux bords de la
fente.
Rédaction. L'équation (9) écrite pour la longueur d'onde` $\lambda_{\ell}$ `émergeant dans la
direction` $\theta_{\ell}$ `donne` $sin\theta_{\ell} = sini_{0} - \frac{\lambda_{\ell}}{a}$`, soit
```
$\lambda_{\ell} = a\bigl(sini_{0} - sin\theta_{\ell}\bigr).$
```
Or` $sini_{0} = \lambda_{0}/a$ `d'après Q41, et` $sin\theta_{\ell} \simeq \theta_{\ell} = b/2f^{\prime}$ `dans les conditions de Gauss (Q42).
```
`D'où` $\bigl( \bigr)$
$\lambda_{\ell} = a \frac{\lambda_{0}}{a} - \frac{b}{2f^{\prime}} =\Rightarrow \lambda_{\ell} = \lambda_{0} - \frac{ab}{2f^{\prime}}$

```
qui est bien l'expression annoncée.
Résolution spectrale. Le bord inférieur de la fente correspond, par symétrie, à
l'angle` $-\theta_{\ell}$ `et donc à la longueur d'onde` $\lambda_{0} + \frac{ab}{2f^{\prime}}$`. Les longueurs d'onde atteignant
```
```
la fente sont donc celles de l'intervalle` $\bigl[\lambda_{0} - \frac{ab}{2f^{\prime}}, \lambda_{0} + \frac{ab}{2f^{\prime}}\bigr]$`, de largeur
```
$\Delta\lambda = \frac{ab}{f^{\prime}}$
```
Application numérique. Le réseau comporte` $n = 1/a = 3 \cdot 10^{2}$ `traits/mm, donc
```
$a = \frac{1}{3 \cdot 10^{2} mm^{-1}} = 3,33 \cdot 10^{-3} mm = 3,33 \mu m,$
```
et avec` $b = 0,1 mm$ `et` $f^{\prime} = 1 \cdot 10^{1} cm = 100 mm$ `:
```
$\Delta\lambda = \frac{3,33 \cdot 10^{-3} \times 0,1}{100} mm = 3,33 \cdot 10^{-6} mm =\Rightarrow \Delta\lambda \simeq 3,3 nm$
```
Comparaison à la notice. Le tableau 1 annonce une largeur spectrale de` $3 nm$ `:
la valeur calculée,` $3,3 nm$`, en est à` $10 \%$ `près. Le modèle — une seule limitation,
la largeur géométrique de la fente de sortie — rend donc compte, à lui seul, de la
résolution annoncée par le constructeur. On notera en revanche que la précision et
la reproductibilité annoncées (` $\pm2$ `nm chacune) sont du même ordre : elles relèvent,
elles, de la mécanique du monochromateur (positionnement angulaire du réseau) et
```
`non de ce calcul.` $\square$
```
Commentaire du correcteur. Trois écueils. (i) Confondre` $\lambda_{0}-\lambda_{\ell} = ab/2f^{\prime}$ `(demi-largeur)
et` $\Delta\lambda = ab/f^{\prime}$ `(largeur totale) : l'énoncé demande « l'intervalle` $\Delta\lambda$ `des longueurs
d'onde atteignant la fente de sortie », donc la largeur totale, ce qui impose de
traiter aussi le bord inférieur. (ii) Les conversions d'unités :` $a$ `se déduit d'un
nombre de traits par millimètre et` $f^{\prime}$ `est donné en centimètres — travailler en
millimètres partout, comme ci-dessus, évite deux facteurs` $10$`. (iii) La comparaison
à la notice fait partie de la question : donner` $3,3$ `nm sans le confronter aux` $3$ `nm
du tableau 1 laisse la question à moitié traitée. Ne pas surinterpréter pour autant
: le très bon accord ne prouve pas que la fente est la seule limitation, il montre
seulement que le modèle est suffisant.
```
Question 44
```
Stratégie. On revient à la définition de la grandeur tracée. Une absorbance négative
signifie une transmittance supérieure à` $100 \%$`, c'est-à-dire un échantillon qui
transmettrait plus que la référence — physiquement impossible pour un milieu purement
absorbant. Il faut donc chercher l'explication du côté de la mesure.
Rédaction. La transmittance est mesurée comme le rapport de l'intensité transmise
par la solution à une intensité de référence (« ligne de base » ou « blanc »)
enregistrée sans l'échantillon. Un milieu qui ne fait qu'absorber vérifie nécessairement
```
$T \leq 100 \%$`, donc` $A \geq 0$ `: la loi de Beer–Lambert donne une absorbance proportionnelle`
`à la concentration, positive.`
```
Les valeurs` $T > 100 \%$ `observées au voisinage de` $1500 cm^{-1}$ `et de` $3000 cm^{-1}$ `—
par exemple` $T = 102,2 \%$ `à` $1536 cm^{-1}$ `dans l'extrait du tableau 2 — ne traduisent
donc aucune propriété de la solution. Ce sont des artefacts de mesure, d'amplitude
```
$\lesssim 2 \%$`, qui correspondent exactement au niveau de bruit de l'appareil :`

```
— Bruit du détecteur et dérive de la source : la référence et l'échantillon ne sont
pas mesurés au même instant ; toute fluctuation de l'émission du filament ou de
la sensibilité du détecteur entre les deux acquisitions se traduit par un rapport
légèrement différent de` $1$`, dans un sens ou dans l'autre.
— Compensation imparfaite de la ligne de base : le trajet optique traverse la
cuve, le solvant et l'atmosphère du compartiment. Si l'un de ces éléments absorbe
davantage lors de la mesure de référence que lors de la mesure de l'échantillon
(teneur en vapeur d'eau ou en dioxyde de carbone différente, par exemple), le
rapport dépasse localement` $100 \%$`.
Ces deux effets sont d'autant plus visibles que la solution n'absorbe pas à ces
nombres d'onde : l'absorbance vraie y est nulle, et le signal mesuré n'est que du
bruit, de signe aléatoire.
```
```
Une absorbance négative n'a pas de sens physique : elle signale que,
à ces nombres d'onde, la solution n'absorbe pas et que la mesure n'est
que du bruit résiduel de la ligne de base (` $\pm2 \%$`). C'est précisément
pour ignorer ce bruit que la détection automatique des pics (Q47)
impose un seuil d'absorption minimal.
```
$\square$
```
Commentaire du correcteur. L'erreur à éviter est de chercher une explication physique
à un phénomène instrumental : la solution n'émet pas, ne fluoresce pas, ne « restitue
» pas de lumière. Il faut au contraire partir de l'impossibilité (` $A < 0$ `contredit
la loi de Beer–Lambert) pour conclure à un artefact, puis en nommer les causes. Il
est également attendu qu'on relie l'ordre de grandeur du bruit (` $\pm2 \%$`) au fait que
ces régions sont des régions de non-absorption du spectre : la figure 11 y montre
bien une ligne de base plate et bruitée.
```
Question 45
```
Stratégie. Comprendre le tranchage (slicing) d'un tableau à deux dimensions produit
par np.loadtxt.
Rédaction. La ligne 4 lit le fichier spectre.csv en ignorant les lignes commençant
par # (l'en-tête # 1/CM, TRANSMITTANCE). Le tableau data obtenu est donc un tableau
à deux dimensions : une ligne par point de mesure, deux colonnes (nombre d'onde,
transmittance), conformément au tableau 2.
— Ligne 5, s = data[:, 0] : le premier indice : désigne toutes les lignes, le
second indice 0 la première colonne. s est donc le tableau unidimensionnel des
nombres d'onde` $\sigma$`, exprimés en` $cm^{-1}$ `(` $1499,955$`,` $1512,008$`, ...).
— Ligne 6, T = data[:, 1] : de même avec la seconde colonne. T est le tableau
unidimensionnel des transmittances correspondantes, exprimées en pourcentage
(` $99,118$`,` $99,2053$`, ...).
Les deux tableaux ont la même longueur, et s[i] et T[i] se rapportent au même point
de mesure — ce qui autorise la ligne 19, print(s[indices_abs]), à convertir des
```
`indices de pics en nombres d'onde.` $\square$
```
Commentaire du correcteur. Deux points doivent apparaître : la séparation des
colonnes d'un tableau à deux dimensions, et le fait que les deux tableaux restent
indexés de la même façon. Répondre « la ligne 5 extrait la première colonne »
sans dire ce qu'elle contient physiquement (des nombres d'onde en` $cm^{-1}$`) laisse
la moitié de la question. On peut vérifier la cohérence sur les données : le pas
```

```
entre deux nombres d'onde consécutifs vaut environ` $12,05 cm^{-1}$`, ce qui, appliqué aux
```
`indices` $45$`,` $61$ `et` $103$ `affichés à la ligne 18, redonne bien` $2042$`,` $2235$ `et` $2741 cm^{-1}$
`de la ligne 19.`

Question 46
```
Stratégie. Transcription de la définition` $A = -log(T)$ `donnée par l'énoncé, en
prenant garde que «` $log$ `» désigne ici le logarithme décimal et que les valeurs du
fichier sont des pourcentages.
Rédaction. L'énoncé pose` $A = -log(T)$`, où` $log$ `est le logarithme décimal (convention
universelle en spectrophotométrie, cohérente avec la loi de Beer–Lambert` $A = \epsilon\ell c$`).
L'annexe fournit np.log10 pour le logarithme décimal — np.log étant le logarithme
népérien. Enfin, la seconde colonne du fichier contient des transmittances en
pourcentage (tableau 2 :` $99,118$`, et non` $0,99118$`), qu'il faut donc ramener à une
fraction avant de prendre le logarithme :
```
`A = -np.log10(T / 100) # Q46`
```
Cette écriture opère terme à terme sur tout le tableau : A a la même longueur que
```
`T.` $\square$
```
Commentaire du correcteur. Trois pièges, dont un signalé par l'énoncé lui-même («
à l'aide de l'Annexe »). (i) np.log au lieu de np.log10 : l'absorbance en serait
multipliée par` $ln10 \simeq 2,3$`. (ii) Oublier la division par` $100$ `: on obtiendrait
```
$A = -log_{10}(99,118) \simeq -2$ `pour un point qui n'absorbe pas, au lieu de` $A \simeq +0,004$`.`
```
(iii) Oublier le signe` $-$ `: l'absorbance serait négative partout.
```
```
Remarque sur la cohérence de l'énoncé (à signaler sur la copie). Avec cette définition,
l'absorbance reste comprise entre` $0$ `et` $0,5$ `environ sur ce spectre (le pic le plus
intense correspond à` $T \simeq 30 \%$`, soit` $A \simeq 0,5$`). Or la figure 11 porte en ordonnée
une « Absorbance [%] » allant de` $0$ `à` $100$`, et l'appel de la ligne 18 utilise le
seuil` $p_{abs} = 40$`, décrit par la légende comme un pourcentage d'absorption. Ces deux
grandeurs sont distinctes :
```
$\{A = -log\}\{_{10}(T/100\})$ `et` $1\{00\bigl(1 - 10^{-A}\}\bigr)\{= 100 - T[\%\}].$
```
absorbance, sans unité pourcentage de lumière absorbée
```
```
C'est la seconde qui est tracée sur la figure 11 (vérification sur l'extrait du
tableau 2 :` $T = 102,2 \%$ `à` $1536 cm^{-1}$ `donne bien une ordonnée` $-2,2 \%$`, comme le
```
`montre le tracé au voisinage de` $1500 cm^{-1}$`), et c'est à elle que le seuil` $p_{abs} = 40$
```
doit être comparé. La question Q47 en tient compte explicitement. Un candidat qui
écrirait A[i] >= p_abs avec l'absorbance` $-log_{10}(T/100)$ `obtiendrait un tableau vide.
```
Question 47
```
Stratégie. Un pic est un maximum local : la valeur en` $i$ `dépasse celle de ses deux
voisins. On y ajoute le critère d'intensité (absorption d'au moins` $p_{abs}$ `pour cent),
qui élimine le bruit de la ligne de base analysé en Q44. Les trois conditions du if
de la ligne 14 sont exactement celles-là.
Rédaction. Les indices utilisables sont ceux qui possèdent un voisin de chaque
côté, soit` $i \in \{1,...,n - 2\}$`, c'est-à-dire range(1, n - 1).
```
`def recherche_pics(A, p_abs):`

`n = len(A)`
```
pics = [] # liste des indices trouvés
for i in range(1, n - 1): # Q47
if A[i] > A[i-1] and A[i] > A[i+1] and 100*(1 - 10**(-A[i])) >= p_abs: # Q47
pics.append(i) # Q47
return np.array(pics)
```
```
Les deux premières conditions caractérisent un maximum local strict ; la troisième
mtroaidnusit` $p$`, copmomuer écteanbtl,ipeunisQq4u6e,` $1$ `q` $0$ `u` $0$ `e` $\bigl(1$ `l`$-$ `a` $1$ `f` $0r_{-}a_{A}c_{i}$ `t` $\bigr)$ `i` $=$ `on` $10$ `d` $0$ `e`$-$ `lu` $T$ `m` $[$ `i` $\%$ `è`$]$ `r.e absorbée en` $x_{i}$ `vaut au
```
**abs** $i$

**Remarque.** Si l'on choisit de stocker directement le pourcentage d'absorption (c'est-à-dire l'ordonnée de la figure 11) en écrivant A = 100 - T à la ligne 7, la troisième condition se simplifie en A[i]
`>= p_abs`. Les deux versions sont rigoureusement équivalentes : $T \mapsto -log_{10}(T/100)$ et $T \mapsto 100-T$
sont toutes deux strictement décroissantes, donc elles ont exactement les mêmes maxima locaux, et
le troisième test porte dans les deux cas sur la même quantité $100 - T_{i}$. Les deux versions rendent
donc le même tableau d'indices.
```
Vérification. Exécutée sur un spectre de test à trois pics d'absorption` $47 \%$`,
```
$70 \%$ `et` $51 \%$ `plus un pic parasite à` $16 \%$ `noyé dans un bruit de` $\pm0,3 \%$`, la fonction`
```
rend les seuls trois indices attendus : le seuil élimine à la fois le bruit et le
pic mineur, conformément à la légende de la figure 11 (« pics repérés (absorption
```
$\geq 40 \%$`) ») et au commentaire de la ligne 18 ([45 61 103]).`

$\square$

**Commentaire du correcteur.** Quatre points sont notés ici. (i) Les bornes de la boucle : `range(n)`
provoquerait une lecture de `A[n]` (inexistant) et de `A[-1]` (la dernière case, en Python) — cette
seconde erreur est silencieuse et donc redoutable. (ii) Les inégalités strictes pour le maximum local :
avec $\geq$, un plateau de deux points égaux serait compté deux fois. (iii) L'usage de `append`, seule
méthode de construction incrémentale de liste figurant à l'annexe A du programme d'informatique
de tronc commun. (iv) La cohérence de l'unité comparée à `p_abs`, discutée en **Q46** : c'est le point
que l'énoncé n'explicite pas et qu'il faut donc expliciter soi-même. Signalons enfin la limite de la
méthode : un pic à sommet plat, ou un pic dont le maximum tombe exactement entre deux points
de mesure, échappe à ce critère — la finesse du pas ( $12 cm^{-1}$ ici) conditionne la détection.

**FIN**
