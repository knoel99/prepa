# Copie — Mathématiques 1

Concours Centrale-Supélec, session 2026 — filière PC — durée 4 heures
Découverte de la planète Neptune

Avertissement. Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel de
la filière PC (millésime 2021) : c'est une copie IA, pas un corrigé officiel. Les blocs « Commentaire
du correcteur » ne rapportent aucune statistique et n'attribuent rien à un jury : ils signalent les
pièges intrinsèques de chaque question et les points du programme qu'elle mobilise.

Thème et fil directeur. Le sujet raconte, en quatre parties indépendantes, le calcul qui a fait
découvrir Neptune. La partie A reconstruit l'équation réduite d'une ellipse à partir de la seule
définition bifocale $MF + MF^{\prime} = 2a$, puis étudie ses paramètres : c'est l'orbite d'une planète isolée.
La partie B introduit les interactions : le mouvement des trois planètes massives est régi par un
système différentiel linéaire $H^{\prime\prime} = AH$ que l'on découple en diagonalisant $A$, ce qui fait apparaître
$\surd$
trois oscillations propres de pulsations $-\lambda_{i}$. La partie C reproduit l'astuce de Le Verrier : obtenir
le polynôme caractéristique d'une matrice $3 \times 3$ à partir des seules traces de $A$, $A^{2}$ et $A^{3}$, sans
déterminant, puis l'appliquer à un exemple numérique. La partie D pose la question de la fiabilité
: la matrice n'est connue qu'approximativement, et l'on étudie comment son spectre réagit à une
perturbation de rang $1$, $D(t) = D + tUU^{\top}$.

Le fil est donc un même objet vu trois fois : les valeurs propres d'une matrice $3 \times 3$. On les fait
apparaître (partie B), on les calcule autrement (partie C), on mesure leur sensibilité (partie D).

Carte stratégique. L'énoncé précise que les quatre parties sont indépendantes et peuvent être
traitées dans l'ordre choisi. La structure interne, elle, est très différente d'une partie à l'autre, et
c'est cela qui doit guider la lecture.
• $\rightarrow$ QPa6–rQQt4ie1 $\rightarrow$ 0A(éQ(tQu5d1ne–edQsee1f0otr)nac:ittiueonnnte, pcthraaascîndésea,nsesexrlcreeénedtéorsùiocirctdhéra)eqnu:eecdqhéuapeqesunteidoemnnatdiilqtlou«needsneerdtlaéadfuuoirrsmeuui»vl.aenQrté1.d $\rightarrow$ uEinteQroe2vb $\rightarrow$ atenncQuh3ee

en Q5 et sont accessibles même si la chaîne a été manquée : il suffit d'admettre Q5, en le disant.
• Partie B (Q11–Q15) : cinq questions, une seule idée (diagonaliser pour découpler), et deux
calculs délicats aux extrémités — le passage $F_{t} = -B^{2}H_{t}$ en Q11 (il faut dériver la première
relation et y injecter la seconde) et l'inversion de $B$ en Q15. Le cœur (Q12, Q13, Q14) est du
cours.
• Partie C (Q16–Q23) : la sous-partie I est théorique et courte ; la sous-partie II est un calcul
numérique entièrement vérifiable. Q21 fournit un contrôle interne : si les traces trouvées ne
redonnent pas exactement $R$, c'est qu'il y a une erreur de produit matriciel, et il faut la corriger
avant Q22.
• Partie D (Q24–Q34) : la plus longue et la plus technique. Tout repose sur une seule figure
— le tableau de variations de $F$ (Q27) — qu'il faut établir proprement avant d'aborder Q28 à
Q34, car les six dernières questions ne font que la relire. Un candidat pressé qui bâcle Q27 perd
mécaniquement la fin du sujet.

Deux conventions utilisées dans toute la copie : $M_{3}(\mathbb{R})$ (resp. $GL_{3}(\mathbb{R})$) désigne les matrices
carrées d'ordre $3$ à coefficients réels (resp. inversibles), et le polynôme caractéristique est pris unitaire,

$P_{A} = det(XI_{3} - A)$ ; ce choix est imposé par l'énoncé lui-même, qui annonce en Q21 que $P_{A}$ vaut
$R = X^{3} + X^{2} - 14X - 24$, de coefficient dominant $1$.
## Partie A — Étude du mouvement d'une planète seulement soumise
## à l'attraction du soleil

$\ast 2 \sqrt{a^{2} - c^{2}}$
Rappel des notations de l'énoncé : $(a,c) \in (\mathbb{R}_{+})$ avec $c < a$, $b = > 0$, $F = (c,0)$,
$F^{\prime} = (-c,0)$, et
$\mathscr{E} = \{M \in P : MF + MF^{\prime} = 2a\}.$

Dans toute la partie, $M$ est le point de coordonnées $(x,y)$. On notera d'emblée que $FF^{\prime} = 2c$ et
que $0 < 2c < 2a$.

**I — Équation réduite de** $\mathscr{E}$

**Question 1**

**Stratégie.** L'inégalité triangulaire dans le triangle (éventuellement aplati) $MFF^{\prime}$ majore un côté
par la somme des deux autres. Appliquée deux fois, en échangeant les rôles de $F$ et $F^{\prime}$, elle majore
aussi une différence de deux côtés par le troisième : c'est exactement l'énoncé demandé.
**Rédaction.** L'inégalité triangulaire appliquée aux trois points $M$, $F$, $F^{\prime}$ s'écrit

$FF^{\prime} \leqslant MF + MF^{\prime}.$

Appliquons-la maintenant aux mêmes trois points, mais en isolant $MF$ : le chemin de $M$ à $F$ est
plus court que le chemin passant par $F^{\prime}$, soit

$MF \leqslant MF^{\prime} + F^{\prime}F,$ d'où $MF - MF^{\prime} \leqslant FF^{\prime}.$

En échangeant les rôles de $F$ et $F^{\prime}$ dans le même argument, $MF^{\prime} \leqslant MF +FF^{\prime}$, d'où $MF^{\prime} -MF \leqslant$
$FFFF_{\prime}^{\prime}$.: Le réel $\vert MF - MF^{\prime}\vert$ vaut $MF - MF^{\prime}$ ou $MF^{\prime} - MF$ ; dans les deux cas il est majoré par

$FF^{\prime} \geqslant \vert MF - MF^{\prime}\vert.$

$\square$

**Commentaire du correcteur.** La question demande deux choses : rappeler l'inégalité
triangulaire ( $FF^{\prime} \leqslant MF + MF^{\prime}$) puis prouver la seconde. Répondre uniquement à la seconde, ou
l'affirmer comme une variante « bien connue » de la première, c'est laisser un tiers de la question.
Le passage à la valeur absolue doit être écrit : c'est la disjonction sur le signe de $MF - MF^{\prime}$ qui
fait le travail. Enfin, ces inégalités valent pour tout point $M$ du plan, y compris les points alignés
avec $F$ et $F^{\prime}$ — aucune hypothèse de non-alignement n'est nécessaire, et il ne faut pas en introduire
une.

**Question 2**

**S** ca **t** l **r** c **a** u **t** le **ég** e **i** x **e** p**.** licIiltesumffienttdàe pcaormtipradreesr c $\vert M$ oor $F$ do$-$ nn $M_{\prime}$ ée $Fs^{\prime}$ d $\vert$ eà $F2a$ e.t $F$ L $a^{\prime}$ :quc'eessttiolà $n_{\prime}$ q1uleel'mhyapjoortehèpsaer $cF<Fa^{\prime}$, ientte $F$ rv $F$ i $e^{\prime}$ nste.

$c <$ **R** $a$, **é** d **d** o **a** n **c** c **tion.** Les points $F = (c,0)$ et $F = (-c,0)$ donnent $FF = \vert c-(-c)\vert = 2c$. Par hypothèse

$\vert MF - MF^{\prime}\vert \leqslant FF^{\prime} = 2c < 2a$

d'après la question 1. Ainsi $\vert MF - MF^{\prime}\vert =/ 2a$, c'est-à-dire $MF - MF^{\prime} \in/ \{-2a,2a\}$ :

$MF - MF^{\prime} - 2a /= 0$ et $MF - MF^{\prime} + 2a /= 0.$

$\square$

**Commentaire du correcteur.** L'inégalité obtenue est stricte, et c'est tout l'enjeu : avec
$c = a$ (donc $b = 0$) les deux quantités pourraient s'annuler et la question 3 tomberait. Écrire
$\vert$ c $M$ ha $F$ îne$-$ Q $M$ 1– $FQ^{\prime}\vert$ 5 $\leqslant$ où $2a$ lensecosuoffirdtondnoénecspdaess. fLoyeecraslcsuerlv $F$ en $Ft^{\prime}$ a $=$ va $2$ n $c$ t dlaoiqtuêetsrteiopnos5é. : c'est le seul endroit de la

**Question 3**

**Stratégie.** Un produit de réels est nul si et seulement si l'un des facteurs est nul. Trois des quatre
facteurs ne s'annulent jamais : deux par la question 2, le troisième parce qu'il est somme de quantités
positives et de $2a > 0$. Il ne reste que le premier, dont l'annulation est précisément la définition de
$\mathscr{E}$ .

**Rédaction.** Posons

$\Pi = (MF^{\prime} + MF - 2a) \times (MF^{\prime} + MF + 2a) \times (MF - MF^{\prime} - 2a) \times (MF - MF^{\prime} + 2a).$

Examinons les trois derniers facteurs.
• $MF^{\prime} + MF + 2a \geqslant 2a > 0$, car $MF \geqslant 0$ et $MF^{\prime} \geqslant 0$ : ce facteur est non nul.
• $MF - MF^{\prime} - 2a /= 0$ et $MF - MF^{\prime} + 2a /= 0$ d'après la question 2.

Le produit des trois derniers facteurs est donc un réel non nul. Par conséquent

$\Pi = 0 \Leftarrow\Rightarrow MF^{\prime} + MF - 2a = 0 \Leftarrow\Rightarrow MF + MF^{\prime} = 2a \Leftarrow\Rightarrow M \in \mathscr{E} ,$

la dernière équivalence étant la définition de $\mathscr{E}$ . D'où

$M \in \mathscr{E} \Leftarrow\Rightarrow \Pi = 0.$

$\square$

**Commentaire du correcteur.** Le sens direct est immédiat ; c'est la réciproque qui porte la
question, et elle exige de traiter les trois facteurs parasites séparément, avec pour chacun sa raison
propre. Oublier le facteur $MF^{\prime}+MF +2a$ — le seul dont la non-nullité ne vient pas de la question 2
— est l'omission naturelle ici. On notera qu'aucune hypothèse sur $M$ n'est faite : l'équivalence vaut
pour tout point du plan.

**Question 4**

**Stratégie.** On ne développe pas les quatre facteurs : on les regroupe deux par deux en identités
remarquables $(\alpha - \beta)(\alpha + \beta) = \alpha^{2} - \beta^{2}$, ce qui fait disparaître les racines carrées cachées dans les
distances. Une seconde identité remarquable achève le travail.
**Rédaction.** Regroupons le premier facteur avec le deuxième, et le troisième avec le quatrième :

$\Pi = \Bigl[(MF^{\prime} + MF)^{2} - 4a^{2}\Bigr] \times \Bigl[(MF - MF^{\prime})^{2} - 4a^{2}\Bigr].$

Posons $s = (MF)^{2} + (MF^{\prime})^{2}$ et $p = MF \cdot MF^{\prime}$, de sorte que $(MF + MF^{\prime})^{2} = s + 2p$ et $(MF -$
$MF^{\prime})^{2} = s - 2p$. Alors

$\Pi = \bigl(s - 4a^{2} + 2p\bigr)\bigl(s - 4a^{2} - 2p\bigr) = \bigl(s - 4a^{2}\bigr)^{2} - 4p^{2}.$

Autrement dit $\Bigl( \prime 2 2 2\Bigr)_{2} \prime 2 2$
$\Pi = (MF ) + (MF) - 4a - 4(MF ) (MF) .$

En reportant dans la question 3 :

$M \in \mathscr{E} \Leftarrow\Rightarrow \Bigl((MF^{\prime})^{2} + (MF)^{2} - 4a^{2}\Bigr)^{2} = 4(MF^{\prime})^{2}(MF)^{2}.$

$\square$

**Commentaire du correcteur.** Le regroupement est imposé : c'est celui qui apparie les facteurs
conjugués. Toute autre association (premier avec troisième, par exemple) laisse des termes croisés
celnas $M$ siq $F$ ue $\cdot M$ co $F$ n $s^{\prime}$ iisrtraéndtuàctdibélveesl.oLpp'ienrtr $\bigl($ o $s$ d$-$ uc $4$ ti $ao_{2}$ n $+$ de $2ps\bigr)\bigl($ e $s$ t $-p$ n $4$' $ae_{2}$ st$-$ p $2$ a $p$ s $\bigr)$ inednisopuebnlsiaabnlte,qumea $s$ is$-$ el $4$ le $a_{2}$ évjiotueel'leerrreôuler

d'un bloc. On remarquera enfin que l'équivalence obtenue est polynomiale en les carrés des distances
: c'est ce qui rend la question 5 purement calculatoire.

**Question 5**

**Stratégie.** On remplace $(MF)^{2}$ et $(MF^{\prime})^{2}$ par leurs expressions en $(x,y)$ — pas de racine carrée,
seulement des carrés, grâce à la question 4 — et on développe. Une identité remarquable de plus
fait apparaître $a^{2} - c^{2} = b^{2}$.
**Rédaction.** Avec $M = (x,y)$, $F = (c,0)$, $F^{\prime} = (-c,0)$ :

$(MF)^{2} = (x - c)^{2} + y^{2}, (MF^{\prime})^{2} = (x + c)^{2} + y^{2}.$

D'une part
$(MF)^{2} + (MF^{\prime})^{2} = (x - c)^{2} + (x + c)^{2} + 2y^{2} = 2\bigl(x^{2} + y^{2} + c^{2}\bigr),$

donc, en posant $u = x^{2} + y^{2} + c^{2}$,

$\Bigl((MF^{\prime})^{2} + (MF)^{2} - 4a^{2}\Bigr)^{2} = 4\bigl(u - 2a^{2}\bigr)^{2}.$

D'autre part, en regroupant $x^{2} + c^{2} + y^{2} = u$ :

$4(MF^{\prime})^{2}(MF)^{2} = 4\bigl(u + 2cx\bigr)\bigl(u - 2cx\bigr) = 4\bigl(u^{2} - 4c^{2}x^{2}\bigr).$

D'a $\bigl($ près l $a_{2}$ q $\bigr)u_{2}$ esti $o_{2}$ n 4, $M_{2} \in \mathscr{E} é_{4}$ quivaut donc à $\bigl(u - 2a_{2}^{2}\bigr)^{2} = u^{2} - 4c^{2}x^{2}$, soit après développement

de $u - 2a = u - 4a u + 4a$ et simplification de $u$ :

$-4a^{2}u + 4a^{4} + 4c^{2}x^{2} = 0 \Leftarrow\Rightarrow -a^{2}\bigl(x^{2} + y^{2} + c^{2}\bigr) + a^{4} + c^{2}x^{2} = 0.$

En regroupant les termes en $x^{2}$ et en utilisant $a^{4} - a^{2}c^{2} = a^{2}(a^{2} - c^{2}) = a^{2}b^{2}$ :

$-(a^{2} - c^{2})x^{2} - a^{2}y^{2} + a^{2}b^{2} = 0 \Leftarrow\Rightarrow -b^{2}x^{2} - a^{2}y^{2} + a^{2}b^{2} = 0 \Leftarrow\Rightarrow b^{2}x^{2} + a^{2}y^{2} = a^{2}b^{2}.$

Comme $a > 0$ et $b > 0$, on peut diviser par $a^{2}b^{2} > 0$ :

$M \in \mathscr{E} \Leftarrow\Rightarrow \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1.$

$\square$

**Commentaire du correcteur.** Le calcul est long mais entièrement guidé ; le seul risque est
l'erreur de signe au moment de faire apparaître $b^{2} = a^{2} - c^{2}$. Deux garde-fous pour se contrôler en
fin de calcul : le point $A = (a,0)$ doit appartenir à $\mathscr{E}$ (et l'équation le confirme, $a^{2}/a^{2} + 0 = 1$), de
même que $B = (0,b)$. Enfin, la division finale par $a^{2}b^{2}$ n'est licite que parce que $b /= 0$, ce qui vient
de $c < a$ : c'est la même hypothèse qui a servi en question 2, et il est bon de le redire.

**II — Étude d'une fonction**

$\sqrt{a^{2} - x^{2}}\surd$
Ici $f : [0,a] \rightarrow \mathbb{R}$, $x \mapsto b 1 - \frac{x^{2}}{a^{2}}$, que l'on écrira aussi $f(x) = \frac{b}{a}$ .

**Question 6**
$\surd 2 2$
**Stratégie.** La fonction est une composée $\cdot \circ \varphi$ avec $\varphi(x) = 1-x /a$ positive sur $[0,a]$ et nulle en
$a$ seulement : $f$ est donc continue sur $[0,a]$ mais dérivable seulement sur $[0,a[$. Les deux tangentes
demandées sont de nature différente — l'une horizontale, l'autre verticale — et c'est précisément ce
que la question teste.
**Rédaction.** Domaine et continuité. Pour $x \in [0,a]$, $1 - x^{2}/a^{2} \geqslant 0$, donc $f$ est bien définie et
continue sur $[0,a]$ comme composée de fonctions continues.
$2 2 \sqrt{a^{2} - x^{2}}$
Dérivée. Sur $[0,a[$, $a - x > 0$ et $x \mapsto$ est dérivable ; donc

$\forall x \in [0,a[, f^{\prime}(x) = \frac{b}{a} \cdot \sqrt{a}_{\frac{-2x}{a^{2} - x^{2}}}= - \surd_{\frac{bx}{a^{2} - x^{2}}}.$
$2$
$\sqrt{a^{2} - x^{2}} \prime \prime$
Comme $a > 0$, $b > 0$ et $> 0$ sur $[0,a[$, le signe de $f (x)$ est celui de $-x$ : $f (0) = 0$ et
$ff^{\prime}\left(ax))=<00$. pour $x \in]0,a[$. La fonction $f$ est donc strictement décroissante sur $[0,a]$, de $f(0) = b$ à

$\frac{x 0 a}{f^{\prime}(x) 0 -}$

$f b \searrow 0$

Tangente en $(0,b)$. $f$ est dérivable en $0$ et $f^{\prime}(0) = 0$ : la tangente est horizontale, d'équation

$y = b.$

Tangente en $(a,0)$. $f$ n'est pas dérivable en $a$. En effet, pour $x \in [0,a[$,

$\frac{b}{a} \surd$
$\sqrt{(a - x)(a + x)} \sqrt{(a - x)(a + x)}$
$\frac{f(x) - f(a)}{x - a} = x - a = -\frac{b}{a} a - x = -\frac{b}{a} \frac{a + x}{a - x} -_{x}-_{\rightarrow}-_{a}-\rightarrow_{-} -\infty,$

penui $($ s $a$ q$,$ u $0$ e$)a$ u $+$ ne $x$ d $\rightarrow$ emi $2$- $a$ ta $>$ ng $0$ enette $a$ ve$-$ rt $x$ ica $\rightarrow$ le, $0d^{+}$'.éqLueattiaounx d'accroissement tend vers $-\infty$ : la courbe admet

$x = a.$

$\square$

**Commentaire du correcteur.** Deux pièges, tous deux lié $\surd$ s au bord $x = a$. D'abord, dériver
« comme si de rien n'était » en $a$ conduit à une division par $a^{2} - a^{2} = 0$ : il faut dire que $f$
est dérivable sur $[0,a[$ seulement, et traiter $a$ par le taux d'accroissement. Ensuite, une tangente
verticale n'a pas d'équation de la forme $y = \alpha x + \beta$ ; répondre « $y = -\infty \cdot (x - a)$ » n'a pas de
sens. La bonne réponse est l'équation cartésienne $x = a$. Signalons aussi que $f^{\prime}(0) = 0$ tient à
la parité cachée de la fonction ( $f$ se prolonge en une fonction paire sur $[-a,a]$), ce qui explique
géométriquement la tangente horizontale au sommet $B$.

**Question 7**

**Stratégie.** Le tableau de variations de la question 6 donne tout : une courbe décroissante de $(0,b)$
à $(a,0)$, à tangente horizontale à gauche et verticale à droite. Sa concavité se lit sur le fait que la
courbe est un quart de l'ellipse d'équation $x^{2}/a^{2} + y^{2}/b^{2} = 1$ (question 5), donc concave.
**Rédaction.** Pour $x \in [0,a]$, $y = f(x)$ vérifie $y \geqslant 0$ et $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ : la courbe $\mathcal{C}_{f}$ est exactement

la portion de $\mathscr{E}$ située dans le quart de plan $\{x \geqslant 0, y \geqslant 0\}$. Le tracé respecte les deux tangentes
trouvées en question 6.

$y x = a$

$(0,b)$
$\mathcal{C}_{f} y = b$

$O (a,0) x$

Figure 1: Courbe $\mathcal{C}_{f}$ pour $a = 3$, $b = 2$ : tangente horizontale $y = b$ en $(0,b)$, demi-tangente verticale
$x = a$ en $(a,0)$.

$\square$

**Commentaire du correcteur.** Un tracé de concours porte des informations, pas une allure :
axes nommés, points $(0,b)$ et $(a,0)$ placés et étiquetés, et surtout les deux tangentes tracées, puisque
la question précédente vient de les calculer. L'erreur de dessin la plus visible consiste à faire arriver
la courbe en $(a,0)$ avec une pente finie (un « quart de parabole ») : elle doit y arriver verticalement.

**Question 8**

**Stratégie.** L'équation réduite $x^{2}/a^{2} + y^{2}/b^{2} = 1$ est invariante par $x \mapsto -x$ et par $y \mapsto -y$ : $\mathscr{E}$ est
symétrique par rapport aux deux axes. On obtient donc $\mathscr{E}$ en complétant $\mathcal{C}_{f}$ par ces trois symétries.
Det'app **R** arr **é** ès **d** ra **a** lpa **c** p **t** q **i** ou **o** re **n** ts**.** tàiSo $O$ in $($. $x$ 5,$,$ C $y\mathscr{E}$ o$)$ mvemésrteifid $\mathcal{C}$ eon $xc^{2}$ e$/$ ss $a$ t $y^{2}$ ml $+$ aé $y$ tp $r^{2}$ ai$/$ qrt $b$ u $i^{2}$ ee $=$ pdae $1$ r, $\mathscr{E}$ irlaceponpnovtaretnduàeelm'daêaxmnese $(O$ ldee $x$ q $()$ u$-$,ap $x$ ra$,$ t $y$ rd$)$ r,ea $($ pp $x$ pl$,$ ao$-$ nr $y$ t $x)$ àe $\geqslant$ tl'a $(0-$ x,e $xy,(O-\geqslant yy\right)0$,.

$f$
(question 7), $\mathscr{E}$ est la réunion de $\mathcal{C}_{f}$ et de ses trois images par ces symétries.

$y$

$B(0,b)$
$M \mathscr{E}$

$MF^{\prime}$
$MF$

$\prime$
$\frac{A (-a,0) A(a,0)}{F^{\prime} F}$
$x$

$B^{\prime}(0,-b)$

$\sqrt{5} \prime \prime \prime$
Figure 2: L'ellipse $\mathscr{E}$ ( $a = 3$, $b = 2$, $c =$ ) : grand axe $[A A]$, petit axe $[B B]$, foyers $F$ et $F$ sur
le grand axe. Pour tout point $M$ de $\mathscr{E}$ , $MF + MF^{\prime} = 2a$.

$\square$

**Commentaire du correcteur.** Tr $\surd$ ois points de vigilance sur ce dessin. Les foyers sont sur le
**grand** axe, entre $O$ et $A$ : puisque $c = a^{2} - b^{2} < a$, $F$ est strictement intérieur au segment $[OA]$.
Le grand axe est bien $[A^{\prime}A]$ (longueur $2a$) et le petit $[B^{\prime}B]$ (longueur $2b$), avec $b < a$ : dessiner une
ellipse « verticale » contredit l'énoncé. Enfin le tracé doit être fermé et lisse, à tangente verticale en

$A$ et $A^{\prime}$, à tangente horizontale en $B$ et $B^{\prime}$ — ce sont les tangentes de la question 6, transportées
par symétrie.

III — Paramètres de l'ellipse

**Question 9**
$\sqrt{a^{2} - c^{2}}$
**Stratégie.** L'encadrement $0 < c < a$ se divise par $a > 0$ ; le reste est une réécriture de $b =$ .
**Rédaction.** Par hypothèse $(a,c) \in (\mathbb{R}_{+}^{\ast})^{2}$ et $c < a$, donc $0 < c < a$. En divisant par $a > 0$ :

$0 < \frac{c}{a} < 1,$ c'est-à-dire $e \in]0,1[.$

De $e = c/a$ on tire $c = ae$ , puis

$\sqrt{1 - e^{2}}\sqrt{a^{2} - a^{2}e^{2}} \sqrt{a^{2}\bigl(1 - e^{2}\bigr)}$
$b = a^{2} - c^{2} = = = a\surd ,$

la dernière égalité utilisant $a > 0$ et $1 - e^{2} > 0$ (car $e \in]0,1[$) :

$\sqrt{1 - e^{2}}$
$b = a .$

$\square$

**Commentaire du correcteur.** Questi $\surd$ o e contrôle, à traiter en trois lignes. Le seul détail
$\frac{n d}{a^{2}}$
qlc'euércicrslieer)es.eatnNc $e$ ott $=$ ioern $1$ nqàeuee $c$ s $=$ ltesl $a$ ad(sesouerxgtimebeodnrent)el,asdrseaoucnxitnceeax:sclquuees l: $=$'é $e$ n $\vert a$ o $=\vert$ n $=$ c $0$ é $a$ caonér'rceeassrtptévosrnadpiraqaruit $($ e $a$ à$,$ p $c$ a $c)$ r $=$ c $\in$ e $(0$ q $\mathbb{R}$ u $(_{\ast}$ efo$)ay_{2}$ e $>$ erts $0c$ c,o $<$ entf $a$ oi.lndfauust,

$+$

**Question 10**
$\sqrt{1 - e^{2}}$
**Stratégie.** Tout se lit sur $b = a$ (question 9) : le grand axe est fixé par $a$, et c'est le petit
axe qui varie avec $e$. On compare donc $b$ à $a$ dans les deux régimes, et l'on place les foyers grâce à
$c = ae$.
$\sqrt{1 - e^{2}}$
**Rédaction.** À $a$ fixé, la question 9 donne $b = a$ et $c = ae$.
$\sqrt{1 - e^{2}}$
• Si $e$ est proche de $0$ : est proche de $1$, donc $b$ est proche de $a$, et $c = ae$ est proche de $0$.
L'ellipse est presque un cercle de centre $O$ et de rayon $a$, et les deux foyers sont presque confondus
avec le centre. $\sqrt{1 - e^{2}}$
• Si $e$ est proche de $1$ : est proche de $0$, donc $b$ est petit devant $a$, tandis que $c = ae$ est
proche de $a$. L'ellipse est très aplatie sur son grand axe $[A^{\prime}A]$, et les foyers sont presque confondus
avec les sommets $A^{\prime}$ et $A$.

$y y$

$F^{\prime} F x F^{\prime} F x$

$e = 0,2$ : presque un cercle $e = 0,95$ : très aplatie
$\sqrt{1 - e^{2}}$
Fquigaunrde $e$ 3: $\rightarrow$ A $1$ ll,utraenddeis $\mathscr{E}$ quàe $ac$ fi $=$ xé $ae$ seflaoint ll'eextcraenjettriicnitvéer:se $b$. $= a$ tend vers $a$ quand $e \rightarrow 0$ et vers $0$

$\square$

**Commentaire du correcteur.** La question porte sur l'allure, donc sur une comparaison, pas
sur un calcul : il faut dire par rapport à quoi on compare. Ici tout est fait à $a$ fixé — c'est le seul
choix qui rende la question sensée, puisque $e$ ne détermine la forme qu'à similitude près. Erreur
d'interprétation fréquente : croire que $e$ petit signifie « petite ellipse ». L'excentricité mesure la
forme, pas la taille. Enfin, les deux cas limites $e = 0$ et $e = 1$ ne sont pas atteints (question 9)
: on parle bien d'ellipses proches d'un cercle ou proches d'un segment, jamais d'un cercle ni d'un
segment.
## Partie B — Étude du mouvement des planètes massives du système
## solaire sans négliger les interactions

N $K$ ot $=$ a $t_{t}$ io $(ln_{\prime}$ s $(t$ d$)$ e$,ll_{\prime}$'é $(t$ n$)$ o$,$ n $l_{\prime}$ c $($ é $t)$:$)He_{t}$ t $=F t=(h_{1 t}\left(ht)_{\prime},_{\prime}(ht)_{2},(th)_{\prime},_{\prime}(ht_{3}),(th)_{\prime})_{\prime}($, $tL))_{t}$, $=$ a $v^{t}$ e $($ c $l_{1}$, $($ p $t)$ o$,$ u $lr_{2}($ t $t$ o$)$ u$,lt_{3}(tt\in))$, $\mathbb{R}G_{t}$, $=^{t}(h_{1}^{\prime}(t),h_{2}^{\prime}(t),h_{3}^{\prime}(t))$,

$t 1 2 3 t 1 2 3 +$

$G_{t} = B L_{t}$ et $K_{t} = -B H_{t},$

où $B \in M_{3}(\mathbb{R})$ est constante.

**Question 11**

**Stratégie.** $G_{t}$ est le vecteur dérivé de $H_{t}$ et $K_{t}$ celui de $L_{t}$. On dérive donc la première relation
composante par composante — licite car les coefficients de $B$ ne dépendent pas de $t$ — puis on y
injecte la seconde.
**Rédaction.** Notons $B = (\beta_{ij})_{1\leqslant i,j\leqslant3}$, à coefficients constants. Pour tout $i$, la $i$-ième ligne de
$G_{t} = BL_{t}$ s'écrit
$\forall t \in \mathbb{R}_{+}, h_{i}^{\prime}(t) = \sum_{j=1}^{3}\beta_{ij} l_{j}(t).$

Les fonctions $l_{j}$ sont deux fois dérivables sur $\mathbb{R}_{+}$ ; par linéarité de la dérivation et puisque les $\beta_{ij}$

sont constants, on peut dériver :

$\forall t \in \mathbb{R}_{+}, h_{i}^{\prime\prime}(t) = \sum_{j=1}^{3}\beta_{ij} l_{j}^{\prime}(t).$

Ces trois égalités se rassemblent en $F_{t} = B K_{t}$. En utilisant $K_{t} = -BH_{t}$ :

$F_{t} = B K_{t} = B (-B H_{t}) = -B^{2}H_{t}.$

Ainsi, avec $A = -B^{2}$,
$\forall t \in \mathbb{R}_{+}, F_{t} = A \times H_{t}$ avec $A = -B^{2}.$

$\square$

**Commentaire du correcteur.** Le point de rigueur est la dérivation de $G_{t} = BL_{t}$ : elle
n'est légitime que parce que $B$ est constante — l'énoncé insiste d'ailleurs sur ce point (« dont les
coefficients sont des réels constants et ne dépendent donc pas du temps »), signe qu'il attend qu'on
s'en serve explicitement. Écrire $(BL_{t})^{\prime} = BL_{t}^{\prime}$ sans le justifier, ou pire dériver un produit matriciel
avec la règle de Leibniz appliquée à $B$, est le piège tendu ici. Second point : $F_{t}$ est bien la dérivée
de $G_{t}$, donc $F_{t} = BK_{t}$ et non $F_{t} = BL_{t}^{\prime}$ écrit sans dire que $L_{t}^{\prime} = K_{t}$ — c'est la même chose, mais il
faut le dire une fois.

**Question 12**

**Stratégie.** $A$ est une matrice de $M_{3}(\mathbb{R})$ admettant trois valeurs propres réelles distinctes ; le critère
du cours conclut immédiatement à la diagonalisabilité dans $M_{3}(\mathbb{R})$, et la matrice de passage fournit
le $Q$ demandé.
**Rédaction.** Par hypothèse, $A \in M_{3}(\mathbb{R})$ admet trois valeurs propres réelles $\lambda_{1} < \lambda_{2} < \lambda_{3} < 0$,
donc trois valeurs propres deux à deux distinctes. Or une matrice de $M_{n}(\mathbb{K})$ admettant $n$ valeurs
propres distinctes dans $\mathbb{K}$ est diagonalisable dans $M_{n}(\mathbb{K})$ : ici $n = 3$, $\mathbb{K} = \mathbb{R}$, et le compte y est.
(En effet, en choisissant pour chaque $i$ un vecteur propre $X_{i} /= 0$ associé à $\lambda_{i}$, la famille $(X_{1},X_{2},X_{3})$
est libre — des vecteurs propres associés à des valeurs propres deux à deux distinctes forment une
famille libre — donc c'est une base de $\mathbb{R}^{3}$.)
Soit $Q$ la matrice de $M_{3}(\mathbb{R})$ dont les colonnes sont $X_{1}$, $X_{2}$, $X_{3}$. Cette famille étant une base de
$\mathbb{R}^{3}$, $Q \in GL_{3}(\mathbb{R})$, et par construction $AQ = Qdiag(\lambda_{1},\lambda_{2},\lambda_{3})$, c'est-à-dire

$A = Q \times \left(\left(\lambda00^{1} \lambda00_{2} \lambda00 \right)\right) \times Q^{-1}, Q \in GL_{3}(\mathbb{R}).$

$3$

$\square$

**Commentaire du correcteur.** Il faut nommer le critère et vérifier ses trois hypothèses : trois
valeurs propres, réelles, distinctes. Ce sont exactement les trois adjectifs que l'énoncé a pris soin
d'écrire en Q11 ( $\lambda_{1} < \lambda_{2} < \lambda_{3} < 0$), et la stricte inégalité entre eux est ce qui donne « distinctes ».
Une réponse qui invoque « $A$ symétrique donc diagonalisable » est hors sujet : rien ne dit ici que
$A = -B^{2}$ soit symétrique. Attention enfin au sens de la conjugaison : c'est bien $A = QDQ^{-1}$ avec
$Q$ formée des vecteurs propres en colonnes, et non $Q^{-1}DQ$.

**Question 13**

**Stratégie.** On dérive deux fois $Y_{t} = Q^{-1}H_{t}$ — encore une fois $Q$ est constante — puis on remplace
$H_{t}^{\prime\prime}$ par $AH_{t}$ (question 11) et $A$ par $QDQ^{-1}$ (question 12). Le système se découple parce que $D$ est
diagonale.

**Rédaction.** La matrice $Q^{-1}$ est constante et les $h_{i}$ sont deux fois dérivables, donc chaque
composante $y_{i}$ de $Y_{t} = Q^{-1}H_{t}$ est deux fois dérivable sur $\mathbb{R}_{+}$, et

$\forall t \in \mathbb{R}_{+}, Y_{t}^{\prime\prime} = Q^{-1}H_{t}^{\prime\prime} = Q^{-1}F_{t}.$

D'après la question 11, $F_{t} = AH_{t}$ ; d'après la question 12, $A = QDQ^{-1}$ avec $D = diag(\lambda_{1},\lambda_{2},\lambda_{3})$.
Donc
$Y_{t}^{\prime\prime} = Q^{-1} QD Q^{-1}H_{t} = D Q^{-1}H_{t} = D Y_{t}.$

La matrice $D$ étant diagonale, cette égalité vectorielle se lit ligne par ligne :

$\forall i \in \left[1,3\right], \forall t \in \mathbb{R}_{+}, y_{i}^{\prime\prime}(t) = \lambda_{i} y_{i}(t),$ soit $y_{i}^{\prime\prime} - \lambda_{i}y_{i} = 0.$

$\sqrt{-\lambda_{i}}$
Comme $\lambda_{i} < 0$, en posant $\omega_{i} = > 0$, cette équation s'écrit encore

$y_{i}^{\prime\prime} + \omega_{i}^{2} y_{i} = 0,$

équation différentielle linéaire homogène du second ordre à coefficients constants. $\square$

**Commentaire du correcteur.** Toute la question tient dans la simplification $Q^{-1} \cdot QD Q^{-1} =$
$D Q^{-1}$ : c'est le changement de variable qui découple les trois inconnues, alors que le système initial
$H^{\prime\prime} = AH$ les mélangeait. Deux exigences de rédaction : justifier que $Y$ est deux fois dérivable
(combinaison linéaire à coefficients constants de fonctions deux fois dérivables) et écrire l'équation
sous forme normalisée avec $\omega_{i}^{2} = -\lambda_{i} > 0$, faute de quoi la question 14 partira dans la mauvaise
direction — le signe de $\lambda_{i}$ change entièrement la nature des solutions.

**Question 14**

**Stratégie.** Résolution de $y^{\prime\prime} + \omega^{2}y = 0$ avec $\omega > 0$ : équation caractéristique $r^{2} + \omega^{2} = 0$, à racines
complexes conjugées pures $\pm i\omega$, d'où des solutions oscillantes.
cDo'eaffip **R** rc **é** èis **d** en **a** lta **c** s **t** qc **i** u **o** oe **n** nss**.** ttiaoFnnixts1o3n,s $yi_{i}\in$ es $\left[$ t $1,$ s $3$ o $\right]$ luettiopnossuonrs $\mathbb{R}\omega_{+}^{i} =$ de $\sqrt{-\lambda_{i}}$ l'équa,tbioiennddiéfffiénreinettiesltlreiclitneémaeirnetdpuossieticfocnadr o $\lambda r^{i}$ d $<$ re $0$ à.

$y^{\prime\prime} + \omega_{i}^{2} y = 0.$

Son équation caractéristique $r^{2}+\omega_{i}^{2} = 0$ a pour racines $r = \pm i\omega_{i}$, complexes non réelles conjuguées.
D'après le cours, l'ensemble des solutions réelles est le plan vectoriel engendré par $t \mapsto cos(\omega_{i}t)$ et
$t \mapsto sin(\omega_{i}t)$ :

$\forall t \in \mathbb{R}_{+}, y_{i}(t) = \alpha_{i} cos\bigl(\sqrt{-\lambda_{i}}t\bigr) + \beta_{i} sin\bigl(\sqrt{-\lambda_{i}}t\bigr), (\alpha_{i},\beta_{i}) \in \mathbb{R}^{2}.$

De façon équivalente, il existe $C_{i} \geqslant 0$ et $\varphi$ tels que $y_{i}(t) = C_{i} cos - \varphi_{i})$ : chaque $y_{i}$ est une
$\surd\frac{i \in \mathbb{R}}{-\lambda_{i}} \surd\frac{(\omega_{i}t}{-\lambda_{i}}$
oscillation sinusoïdale de pulsation $\omega_{i} =$ , donc de période $2\pi/$ . $\square$

**Commentaire du correcteur.** C'est ici que le signe de $\lambda_{i}$ est payant : si l'on avait
$\lambda_{i} > 0$, l'équation caractéristiqu $e_{\surd}$ a ait deux racines réelles opposées et les solutions seraient des
$\pm \frac{ur}{\lambda_{i}}_{t}$
combinaisons d'exponentielles $e$ , donc divergentes — physiquement, des orbites instables.
L'hypothèse $\lambda_{3} < 0$ de l'énoncé n'est donc pas décorative : elle aduit la stabilité du système
$\surd\frac{tr}{\lambda_{i}}$
solaire, et il est pertinent de le dire. Piège de calcul : écrire $\omega_{i} =$ , qui n'a aucun sens ici. Enfin,
les constantes $\alpha_{i},\beta_{i}$ ne sont pas déterminées, l'énoncé le dit (« à des constantes multiplicatives près
») : il ne faut pas inventer de conditions initiales.

**Question 15**

**Stratégie.** Pour l'inversibilité de $B$, on n'a pas besoin de déterminant : $A = -B^{2}$ est inversible
(aucune valeur propre nulle), et un vecteur du noyau de $B$ serait dans celui de $A$. Pour l'expression
des $h_{i}$ et des $l_{i}$, on renverse les deux relations $H_{t} = QY_{t}$ et $G_{t} = BL_{t}$.
**Rédaction.** $B$ est inversible. D'après la question 12, $A$ est semblable à $diag(\lambda_{1},\lambda_{2},\lambda_{3})$ dont les
coefficients diagonaux sont non nuls (ils sont $< 0$) ; donc $0$ n'est pas valeur propre de $A$, autrement
dit $kerA = \{0\}$ et $A \in GL_{3}(\mathbb{R})$. Soit maintenant $X \in kerB$ : alors $B^{2}X = B(BX) = 0$, donc
$AX = -B^{2}X = 0$, donc $X \in kerA = \{0\}$, donc $X = 0$. Ainsi $kerB = \{0\}$, et comme $B$ est carrée
d'ordre fini,
$B \in GL_{3}(\mathbb{R}).$

Expression de $h_{1},h_{2},h_{3}$. De $Y_{t} = Q^{-1}H_{t}$ (question 13) on tire $H_{t} = QY_{t}$, soit, en notant
$Q = (q_{ij})$ :

$\left(\left(hhh_{2}^{1}\left((ttt\right))\right)\right) = Q\left(\left(yyy_{2}^{1}\left((ttt\right))\right)\right),$ soit $h_{i}(t) = \sum_{j=1}^{3}q_{ij} y_{j}(t) (1 \leqslant i \leqslant 3).$

$3 3$

Expression de $l_{1},l_{2},l_{3}$. La relation $G_{t} = B L_{t}$ et l'inversibilité de $B$ donnent $L_{t} = B^{-1}G_{t}$.
Or $G_{t} = H_{t}^{\prime}$ et $H_{t} = QY_{t}$ avec $Q$ constante, donc $G_{t} = QY_{t}^{\prime}$ où $Y_{t}^{\prime} = t(y_{1}^{\prime}(t),y_{2}^{\prime}(t),y_{3}^{\prime}(t))$. Par
conséquent
$\left(\left(ll_{2}^{1}\left(tt\right)\right)\right) = B-1 Q\left(\left(yy_{2}^{\prime 1}\prime_{\prime} \left(tt\right)\right)\right).$

$\frac{l_{3}(t) y_{3}(t)}{3 \prime}$

$E_{\prime}$ n notant $\bigl(B^{-1}Q = (r_{ij})$, cela s'écrit $l_{i}\bigr)(t) = \sum_{j=1} r_{ij} y_{j}(t)$, où, avec les notations de la question 14,
$y_{j}(t) = \omega_{j} - \alpha_{j} sin(\omega_{j}t) + \beta_{j} cos(\omega_{j}t)$ . $\square$

**Commentaire du correcteur.** L'inversibilité de $B$ se démontre par le noyau, sans déterminant
: c'est plus court et cela évite la maladresse consistant à écrire $detA = det(-B^{2}) = -det(B)^{2}$
(formule exacte en dimension 3 impaire, mais qu'il faudrait justifier). Pour les $l_{i}$, la tentation est de
partir de $K_{t} = -BH_{t}$, qui donne $L_{t}^{\prime} = -BH_{t}$ et exige donc une primitivation : on hérite alors de
constantes d'intégration parasites. La bonne relation à renverser est $G_{t} = BL_{t}$, qui donne $L_{t}$ sans
intégrer. Enfin, l'énoncé demande une expression « en fonction de $y_{1},y_{2},y_{3}$ et des matrices $B$ et $Q$
» : les $l_{i}$ font intervenir les dérivées $y_{j}^{\prime}$, ce qui est cohérent puisque $y_{j}^{\prime}$ s'exprime à partir de $y_{j}$ et
$y_{j}^{\prime\prime} = \lambda_{j}y_{j}$ — mais il faut l'écrire tel quel plutôt que de prétendre à une formule sans dérivées.

$h_{i}(t)$
$2$

$1$

$0$

$-1$

$-2$
$0 10 20 30$
$t$

Figure 4: Allure d'une coordonnée $h_{i}$ : superposition des trois oscillations propres $y_{1},y_{2},y_{3}$ de
pulsations $\omega_{j} = \surd-\lambda_{j}$ (ici $\omega = 0,43$, $1$ et $1,7$, amplitudes $0,5$, $1$ et $0,7$). Le mouvement d'une
planète n'est plus périodique : c'est la somme de trois oscillations de périodes incommensurables, et
ce sont ces battements lents que Le Verrier a dû ajuster sur les observations d'Uranus.
## Partie C — Méthode de Le Verrier pour déterminer les valeurs
## propres

**I — Résolution des équations**

**Question 16**

**Stratégie.** On calcule les deux traces en explicitant les coefficients, et l'on constate que les deux
sommes doubles obtenues sont identiques à l'ordre de sommation près. Le cas de deux matrices
semblables s'en déduit en groupant astucieusement le produit $P^{-1}AP$.
**Rédaction.** Première partie. Soient $A = (a_{ij})$ et $B = (b_{ij})$ dans $M_{3}(\mathbb{R})$. Pour tout $i$, le
coefficient diagonal $(i,i)$ de $AB$ vaut $\sum_{j=1}^{3} a_{ij}b_{ji}$, donc

$Tr(AB) = \sum_{i=1 j=1}^{3 3}\sum a_{ij}b_{ji}.$

De même $Tr(BA) = \sum_{j=1}^{3} \sum_{i=1}^{3} b_{ji}a_{ij}$. Ces deux sommes portent sur le même ensemble fini d'indices
$\left[$ d $1$ é$,$ p $3$ e $\right]n^{2}$ deatnstupralsesdme lê'moredsretedrme esosm $a_{i}m_{j}ba_{j}t_{i}$ io(lne,produit de deux réels est commutatif) ; une somme finie ne

$\forall(A,B) \in M_{3}(\mathbb{R})^{2}, Tr(AB) = Tr(BA).$

$P_{-1}$ S $M$ ec $P$ on.dEenpaarptpiel.iquSaonietnlte $M$ résuetlta $N$ t pdraéncséd $M$ e $n_{3}$ t $(\mathbb{R}$ au$)$ sceomupblleab $\bigl($ l $P$ e $s_{-}:_{1},$ i $M$ l e $P$ xi $\bigr)$ st:e $P \in GL_{3}(\mathbb{R})$ telle que $N =$

$Tr(N) = Tr\bigl(P^{-1}(MP)\bigr) = Tr\bigl((MP)P^{-1}\bigr) = Tr\bigl(M(PP^{-1})\bigr) = Tr(M).$

Deux matrices semblables de $M_{3}(\mathbb{R})$ ont la même trace.

$\square$

**Commentaire du correcteur.** La démonstration doit être écrite avec les coefficients ; invoquer
« la trace est invariante par similitude » serait circulaire, puisque c'est justement ce qu'on démontre.
Le point subtil de la seconde partie est le parenthésage : on applique $Tr(XY ) = Tr(Y X)$ à $X = P^{-1}$

et $Y = MP$, pas à $X = P^{-1}M$ et $Y = P$ — les deux marchent, mais il faut en choisir un et l'écrire.
Attention aussi à ne pas croire que $Tr(ABC) = Tr(ACB)$ : seule la permutation circulaire est licite.

Dans toute la suite de la sous-partie I, $A = Qdiag(\lambda_{1},\lambda_{2},\lambda_{3})Q^{-1}$ avec $Q \in GL_{3}(\mathbb{R})$ et
$(\lambda_{1},\lambda_{2},\lambda_{3}) \in \mathbb{R}^{3}$ ; on note $D = diag(\lambda_{1},\lambda_{2},\lambda_{3})$.

**Question 17**

**Stratégie.** Les puissances d'une matrice conjuguée se calculent en télescopant les $Q^{-1}Q$ ; on se
ramène ainsi aux puissances de $D$, diagonales, dont la trace est immédiate. La question 16 permet
ensuite de conclure sans effort.
**Rédaction.** Une récurrence immédiate donne, pour tout $k \in \mathbb{N}^{\ast}$, $A^{k} = QD^{k} Q^{-1}$ : c'est vrai
pour $k = 1$, et si $A^{k} = QD^{k}Q^{-1}$ alors $A^{k+1} = A^{k}A = QD^{k}Q^{-1}QDQ^{-1} = QD^{k+1}Q^{-1}$. Or $D$ est
diagonale, donc $D^{k} = diag(\lambda_{1}^{k},\lambda_{2}^{k},\lambda_{3}^{k})$ et $Tr(D^{k}) = \lambda_{1}^{k} + \lambda_{2}^{k} + \lambda_{3}^{k}$.
Les matrices $A^{k}$ et $D^{k}$ étant semblables (conjuguées par $Q \in GL_{3}(\mathbb{R})$), la question 16 donne
$Tr(A^{k}) = Tr(D^{k})$. D'où, pour $k = 1,2,3$ :

$Tr(A) = S_{1}, Tr\bigl(A^{2}\bigr) = S_{2}, Tr\bigl(A^{3}\bigr) = S_{3}.$

$\square$

**Commentaire du correcteur.** La récurrence $A^{k} = QD^{k}Q^{-1}$ doit être annoncée, même
brièvement : c'est elle qui fait tout, et l'affirmer sans preuve revient à admettre le cœur de la
question. On prendra garde à ne pas écrire $Tr(A^{2}) = Tr(A)^{2}$ : la trace n'est pas multiplicative, et
$S_{2} /= S_{1}^{2}$ en général — c'est justement leur écart qui fournira $\alpha_{1}$ en question 19.

**Question 18**

**Stratégie.** Le polynôme caractéristique est invariant par similitude, donc celui de $A$ est celui de $D$,
qui se lit sur la diagonale. Il ne reste qu'à développer un produit de trois facteurs et à identifier les
coefficients.
**Rédaction.** On prend la convention $P_{A} = det(XI_{3}-A)$, unitaire (c'est celle qu'impose l'énoncé,
qui annonce en Q21 que $P_{A} = R$ avec $R$ unitaire). Comme $A = QDQ^{-1}$,

$XI_{3} - A = Q\bigl(XI_{3} - D\bigr)Q^{-1},$ donc $P_{A} = det\bigl(Q(XI_{3} - D)Q^{-1}\bigr) = det(XI_{3} - D) = P_{D},$

en utilisant la multiplicativité du déterminant et $det(Q)det(Q^{-1}) = 1$. Or $XI_{3} - D$ est diagonale,
de coefficients diagonaux $X -\lambda_{1}$, $X -\lambda_{2}$, $X -\lambda_{3}$ ; son déterminant est le produit de ces coefficients
:
$P_{A} = (X - \lambda_{1})(X - \lambda_{2})(X - \lambda_{3}).$

Développons :

$P_{A} = X^{3} - (\lambda_{1} + \lambda_{2} + \lambda_{3})X^{2} + (\lambda_{1}\lambda_{2} + \lambda_{1}\lambda_{3} + \lambda_{2}\lambda_{3})X - \lambda_{1}\lambda_{2}\lambda_{3}.$

Par identification avec $P_{A} = \alpha_{0} +\alpha_{1}X +\alpha_{2}X^{2} +\alpha_{3}X^{3}$ (les coefficients d'un polynôme sont uniques)
:
$\alpha_{3} = 1, \alpha_{2} = -(\lambda_{1} + \lambda_{2} + \lambda_{3}), \alpha_{1} = \lambda_{1}\lambda_{2} + \lambda_{1}\lambda_{3} + \lambda_{2}\lambda_{3}, \alpha_{0} = -\lambda_{1}\lambda_{2}\lambda_{3}.$
$\square$

**Commentaire du correcteur.** La convention de signe est le vrai piège de la question. Avec
l'autre convention usuelle, $det(A - XI_{3})$, on obtient l'opposé et les trois coefficients changent de
signe : $\alpha_{3}$ vaudrait $-1$, et la question 21 ne redonnerait pas $R$ mais $-R$. Il faut donc annoncer la
convention, et vérifier qu'elle est compatible avec la suite de l'énoncé. Second point : il ne faut pas
confondre $\alpha_{2}$ avec $S_{1}$ ; le signe $-$ est là, et il se propage jusqu'à la question 21.

**Question 19**

**Stratégie.** $\alpha_{2}$ est déjà $-S_{1}$. Pour $\alpha_{1}$, on utilise l'identité de développement du carré d'une somme,
qui relie précisément $S_{1}^{2}$, $S_{2}$ et la somme des produits deux à deux.

**Rédaction.** D'après la question 18, $\alpha_{2} = -(\lambda_{1} + \lambda_{2} + \lambda_{3})$, donc

$\alpha_{2} = -S_{1}.$

Par ailleurs, en développant le carré d'une somme de trois termes :

$S_{1}^{2} = (\lambda_{1} + \lambda_{2} + \lambda_{3})^{2} = \lambda_{1}^{2} + \lambda_{2}^{2} + \lambda_{3}^{2} + 2(\lambda_{1}\lambda_{2} + \lambda_{1}\lambda_{3} + \lambda_{2}\lambda_{3}) = S_{2} + 2\alpha_{1},$

la dernière égalité utilisant $\alpha_{1} = \lambda_{1}\lambda_{2} + \lambda_{1}\lambda_{3} + \lambda_{2}\lambda_{3}$ (question 18). D'où

$2$
$\alpha = \frac{S_{1} - S_{2}}{2}$
$\frac{1}{3}$

et, comme l'admet l'énoncé, $\alpha_{0} = \frac{3S_{1}S_{2} - S_{1} - 2S_{3}}{6}$.

Ainsi, en combinant avec la question 17 :

$P_{A} = X^{3} - Tr(A)X^{2} + \frac{Tr(A)^{2} - Tr(A^{2})}{2} X + \frac{3Tr(A)Tr(A^{2}) - Tr(A)^{3} - 2Tr(A^{3})}{6} ,$

formule qui ne fait intervenir que des traces : c'est la méthode de Le Verrier. $\square$

**Commentaire du correcteur.** L'intérêt de la question n'apparaît que si l'on écrit la formule
finale en traces : elle donne le polynôme caractéristique sans calculer un seul déterminant, ce que
souligne le texte de l'énoncé. Un contrôle de cohérence utile et rapide : appliquer la formule à
$A = I_{3}$, pour laquelle $S_{1} = 3$, $S_{2} = 3$, $S_{3} = 3$ ; on trouve $\alpha_{2} = -3$, $\alpha_{1} = (9 - 3)/2 = 3$,
$\alpha_{0} = (27-27-6)/6 = -1$, soit $P_{A} = X^{3} -3X^{2} +3X -1 = (X -1)^{3}$, ce qui est correct. Ce réflexe
de vérification sur un cas connu prend trente secondes et sécurise toute la sous-partie II.

**II — Étude d'un cas particulier**

On pose désormais

$A = \frac{1}{2} \left(\left(-004 1171 1713\right)\right)$ et $R = X^{3} + X^{2} - 14X - 24.$

Il sera commode de poser $N = 2A = \left(\left(-004 1171 1713\right)\right)$, de sorte que $A^{k} = N^{k}/2^{k}$.

**Question 20**

**Stratégie.** Sur $\mathbb{C}$, tout polynôme non constant est scindé ; le critère de trigonalisation du cours
s'applique donc à toute matrice complexe. Quant à la validité des relations de la question 19, il faut
reprendre les deux ingrédients qui les ont produites (question 17 et question 18) et vérifier qu'ils
survivent au remplacement de « diagonale » par « triangulaire ».
**Rédaction.** Existence de la trigonalisation. $A \in M_{3}(\mathbb{R}) \subset M_{3}(\mathbb{C})$. D'après le cours, toute
matrice de $M_{n}(\mathbb{C})$ est trigonalisable — son polynôme caractéristique, de degré $n \geqslant 1$, est scindé
sur $\mathbb{C}$ puisque $\mathbb{C}$ est algébriquement clos. Il existe donc $T \in M_{3}(\mathbb{C})$ triangulaire supérieure et
$Q \in GL_{3}(\mathbb{C})$ telles que
$A = QTQ^{-1}.$

Notons $\mu_{1},\mu_{2},\mu_{3}$ les coefficients diagonaux de $T$.
Validité des relations de Q19. Ces relations reposent sur deux faits.
• Les traces. Comme en question 17, $A^{k} = QT^{k}Q^{-1}$ pour tout $k \in \mathbb{N}^{\ast}$. Or le produit de deux
matrices triangulaires supérieures est triangulaire supérieure, de diagonale le produit terme à
terme des diagonales ; donc $T^{k}$ est triangulaire supérieure de diagonale $(\mu_{1}^{k},\mu_{2}^{k},\mu_{3}^{k})$, et $Tr(A^{k}) =$
$Tr(T^{k}) = \mu_{1}^{k} + \mu_{2}^{k} + \mu_{3}^{k}$ par invariance de la trace par similitude (question 16, dont la preuve vaut
mot pour mot sur $\mathbb{C}$).
• Le polynôme caractéristique. $P_{A} = det(XI_{3} - A) = det(XI_{3} - T)$ par le même calcul qu'en
question 18, et $XI_{3} - T$ est triangulaire supérieure de diagonale $(X - \mu_{1},X - \mu_{2},X - \mu_{3})$ : son
déterminant est le produit de ses coefficients diagonaux, donc $P_{A} = (X - \mu_{1})(X - \mu_{2})(X - \mu_{3})$.

Ces deux points sont exactement ceux qui ont servi en questions 17 et 18 ; le développement de la
question 19 s'en déduit à l'identique. **Oui**, les relations de la question 19 restent valables, à condition
de prendre pour $\lambda_{1},\lambda_{2},\lambda_{3}$ les coefficients diagonaux de $T$, c'est-à-dire les valeurs propres complexes
de $A$ comptées avec multiplicité :

$2 3 k$
$\alpha_{2} = -S_{1}, \alpha_{1} = \frac{S_{1} - S_{2}}{2}, \alpha_{0} = \frac{3S_{1}S_{2} - S_{1} - 2S_{3}}{6}, S_{k} = Tr(A ).$

$\square$

**Commentaire du correcteur.** La question a deux volets et le second est le plus riche :
il demande d'identifier ce qui, dans la démonstration de Q17–Q19, utilisait la diagonalisabilité.
Réponse : rien d'essentiel, seulement le fait que la trace des puissances et le polynôme caractéristique
se lisent sur la diagonale — ce qui reste vrai pour une triangulaire. Répondre « oui » sans cette
analyse laisse la question sans preuve ; répondre « non, car $A$ n'est pas forcément diagonalisable »
est un contresens. On notera enfin que les $S_{k}$ restent réels (ce sont des traces de matrices réelles)
même si les $\mu_{i}$ sont a priori complexes, ce qui rend la formule numériquement exploitable.

**Question 21**

**Stratégie.** On calcule $N^{2}$ et $N^{3}$ à la main, on en déduit les trois traces par $Tr(A^{k}) = Tr(N^{k})/2^{k}$,
puis on applique les formules de la question $\left($ 19 (et de la $\right)$ question 20, qui autorise à s'en servir ici).
$-4 11 13$
**Rédaction.** Calcul de $N^{2}$. Avec $N = \left( 00 17 71 \right)$ :

$N^{2} = \left(\left(1006 551804 153408\right)\right).$

(Détail de la première ligne : $(-4)(-4) = 16$ ; $(-4)(11) + 11 \cdot 1 + 13 \cdot 7 = -44 + 11 + 91 = 58$ ;
$(-4)(13)+11\cdot7+13\cdot1 = -52+77+13 = 38$. Deuxième ligne : $1\cdot1+7\cdot7 = 50$ et $1\cdot7+7\cdot1 = 14$.
Troisième ligne : $7 \cdot 1 + 1 \cdot 7 = 14$ et $7 \cdot 7 + 1 \cdot 1 = 50$.)
Calcul de $N^{3} = N^{2}N$. $\left(-64 500 652\right)$

$N^{3} = \left( 00 134684 316448\right).$

(Première ligne : $16\cdot(-4) = -64$ ; $16\cdot11+58\cdot1+38\cdot7 = 176+58+266 = 500$ ; $16\cdot13+58\cdot7+38\cdot1 =$
$208 + 406 + 38 = 652$. Deuxième ligne : $50 \cdot 1 + 14 \cdot 7 = 148$ et $50 \cdot 7 + 14 \cdot 1 = 364$. Troisième ligne
: $14 \cdot 1 + 50 \cdot 7 = 364$ et $14 \cdot 7 + 50 \cdot 1 = 148$.)
Les trois traces. $Tr(N) = -4 + 1 + 1 = -2$, $Tr(N^{2}) = 16 + 50 + 50 = 116$, $Tr(N^{3}) = -64 +$

$148 + 148 = 232$. Comme $A = N/2$, on a $A^{k} = N^{k}/2^{k}$, donc

$Tr(A) = \frac{-2}{2} = -1, Tr\bigl(A^{2}\bigr) = \frac{116}{4} = 29, Tr\bigl(A^{3}\bigr) = \frac{232}{8} = 29.$

Polynôme caractéristique. D'après la question 20, les relations de la question 19 s'appliquent
avec $S_{1} = -1$, $S_{2} = 29$, $S_{3} = 29$ :

$2$
$\alpha_{2} = -S_{1} = 1, \alpha_{1} = \frac{S_{1} - S_{2}}{2} = \frac{1 - 29}{2} = -14,$

$3$
$\alpha_{0} = \frac{3S_{1}S_{2} - S_{1} - 2S_{3}}{6} = \frac{3 \times (-1) \times 29 - (-1)^{3} - 2 \times 29}{6} = \frac{-87 + 1 - 58}{6} = \frac{-144}{6} = -24.$

Avec $\alpha_{3} = 1$ :
$P_{A} = X^{3} + X^{2} - 14X - 24 = R.$

$\square$

**Commentaire du correcteur.** Trois produits matriciels et deux applications de formule : la
seule difficulté est de ne pas se tromper. Deux contrôles à faire sur la copie. Premier contrôle :
$Tr(A) = -1$ doit donner $\alpha_{2} = +1$, ce qui est bien le coefficient de $X^{2}$ dans $R$ — si l'on trouve $-1$,
c'est la convention de s $\bigl($ ig$-$ n $4$ e de $\ast\bigr)$ Q18 qui a été $\bigl(1$ pris $7$ e $\bigr)$ à l'envers. Second contrôle : la structure de $N$,
triangulaire par blocs avec $S =$ , donne $Tr(N^{k}) = (-4)^{k} + Tr(S^{k})$ ; comme $S$
$0 S 7 1$
a pour valeurs propres $8$ et $-6$, on retrouve $-4 + 2 = -2$, $16 + 100 = 116$ et $-64 + 296 = 232$.
Ce recoupement en deux lignes évite de poursuivre avec une trace fausse, ce qui invaliderait Q22 et
Q23.

**Question 22**

**Stratégie.** Les valeurs propres de $A$ sont les racines de $P_{A} = R$. On cherche une racine évidente
parmi les diviseurs de $24$, puis on factorise et l'on résout le trinôme restant.
**Rédaction.** D'après la question 21, $P_{A} = R = X^{3} + X^{2} - 14X - 24$, et les valeurs propres de
$A$ sont exactement les racines de son polynôme caractéristique. Cherchons une racine entière : les
racines entières éventuelles divisent le terme constant $-24$. On teste $-2$ :

$R(-2) = (-2)^{3} + (-2)^{2} - 14 \times (-2) - 24 = -8 + 4 + 28 - 24 = 0.$

Donc $X + 2$ divise $R$. La division euclidienne (ou l'identification) donne

$R = (X + 2)\bigl(X^{2} - X - 12\bigr),$

ce que l'on vérifie en développant : $(X + 2)(X^{2} - X - 12) = X^{3} - X^{2} - 12X + 2X^{2} - 2X - 24 =$
$X^{3} + X^{2} - 14X - 24$. Le trinôme $X^{2} - X - 12$ a pour discriminant $\Delta = 1 + 48 = 49 = 7^{2}$, d'où les
racines $\frac{1 \pm 7}{2}$, soit $4$ et $-3$. Finalement $R = (X + 2)(X + 3)(X - 4)$ et

$Sp(A) = \{-3, -2, 4\}.$

Ces trois valeurs propres étant deux à deux distinctes et au nombre de $3 = dim\mathbb{R}^{3}$, la matrice $A$ est
de plus diagonalisable dans $M_{3}(\mathbb{R})$ — ce qui prépare la question 23.

$R(X)$

$40$

$20$

$X$
$-4 -3 -2 -1 1 2 3 4 5$
$-20$

$-40$

Figure 5: Graphe de $R = X^{3} + X^{2} - 14X - 24$ : trois racines réelles simples $-3$, $-2$ et $4$, qui sont
les valeurs propres de $A$.

$\square$

**Commentaire du correcteur.** La recherche d'une racine évidente doit être motivée (les racines
entières divisent le coefficient constant) et non présentée comme un coup de chance. La factorisation
obtenue doit être vérifiée par développement : une erreur de signe dans la division euclidienne se
propage directement dans les vecteurs propres de la question suivante. Enfin, il est utile de conclure
explicitement que $A$ est diagonalisable — la question 23 le demande implicitement, et l'affirmer ici
évite d'avoir à s'en inquiéter plus tard.

**Question 23**

**Stratégie.** On détermine un vecteur propre pour chacune des trois valeurs propres en résolvant
$(A - \lambda I_{3})X = 0$, ou plus commodément $(N - 2\lambda I_{3})X = 0$ puisque $N = 2A$. Les trois vecteurs,
associés à des valeurs propres distinctes, forment une base ; $Q$ est la matrice de leurs colonnes.
**Rédaction.** Pour $X \in \mathbb{R}^{3}$ et $\lambda \in \mathbb{R}$, $AX = \lambda X \Leftarrow\Rightarrow NX = 2\lambda X$.

Valeur propre $\lambda = -2$ ( $2\lambda = -4$). $(N + 4I_{3})X = 0$ s'écrit

$\left(0 11 13\right)\left(x\right) \left\{\right\}11y + 13z = 0$
$\left(00 57 75 \right)\left(yz\right) = 0 \Leftarrow\Rightarrow \right\}5y + 7z = 0$
$\left\{7y + 5z = 0.$

Les deux dernières équations forment un système $2 \times 2$ en $(y,z)$ de déterminant $5 \times 5 - 7 \times 7 =$
$-Ve2c4t\bigl(/=_{t}(10,$, $0$ d$,$ o $0$ n$)\bigr)$ c. $y$ V $=$ éri $z$ fic $=$ at $0$ io;nla: $N$ pr $e_{t}($ m $1,$ iè $0$ r$,$ e $0)$ es $=$ t $a_{t}($ lo$-$ r $4$ s$,$ s $0$ a$,$ t $0$ is$)$ fa $=$ it$-$ e $4$ e $t_{t}(x1,$ e $0$ s$,$ t $0)$ li.b $\checkmark$ re. Le sous-espace propre est

Valeur propre $\lambda = -3$ ( $2\lambda = -6$). $(N + 6I_{3})X = 0$ s'écrit

$\left\{\right\}2x + 11y + 13z = 0 \Bigl\{y = -z \Bigl\{y = -z$
$7y + 7z = 0 \Leftarrow\Rightarrow \Leftarrow\Rightarrow$
$\right\}\left\{7y + 7z = 0 2x + 11(-z) + 13z = 0 x = -z.$

Avec $z = -1$ on obtien $t^{t}(1,1,-1)$. Vérification : $N^{t}(1,1,-1)$ a pour composantes $-4+11-13 = -6$,
$0 + 1 - 7 = -6$ et $0 + 7 - 1 = 6$, soit $-6^{t}(1,1,-1)$. $\checkmark$

Valeur propre $\lambda = 4$ ( $2\lambda = 8$). $(N - 8I_{3})X = 0$ s'écrit

$\left\{\right\}-12x + 11y + 13z = 0 \Bigl\{y = z \Bigl\{y = z$
$-7y + 7z = 0 \Leftarrow\Rightarrow \Leftarrow\Rightarrow$
$\right\}\left\{7y - 7z = 0 -12x + 24z = 0 x = 2z.$

Avec $z = 1$ on obtient $t(2,1,1)$. Vérification : $N^{t}(2,1,1)$ a pour composantes $-8 + 11 + 13 = 16$,
$0 + 1 + 7 = 8$ et $0 + 7 + 1 = 8$, soit $8^{t}(2,1,1)$. $\checkmark$

Conclusion. Ces trois vecteurs sont des vecteurs propres associés à des valeurs propres deux à
deux distinctes : ils forment une famille libre de $\mathbb{R}^{3}$, donc une base. La matrice

$Q = \left(\left(100 -111 211\right)\right) \in GL_{3}(\mathbb{R})$ vérifie $Q^{-1}AQ = \left(\left(-002 -003 004\right)\right).$

d(Oévnelvoéprpifiaentauseploansslaagperle'imnvièerresicboilliotnénpea.)r le calcul direct $detQ = 1 \times \bigl(1 \times 1 - 1 \times (-1)\bigr) = 2 /= 0$, e $\square$ n

**Commentaire du correcteur.** Trois exigences. D'abord l'ordre : la diagonale de $Q^{-1}AQ$ doit
être annoncée dans l'ordre des colonnes de $Q$, ici $(-2,-3,4)$ et non $(-3,-2,4)$ ; l'inverser est une
faute de cohérence, pas une coquille. Ensuite le sens de la conjugaison : l'énoncé demande $Q^{-1}AQ$
diagonale, donc $Q$ porte les vecteurs propres en colonnes — c'est bien $AQ = QD$. Enfin, chaque
vecteur propre trouvé doit être vérifié par un produit matriciel : cela coûte trois lignes et supprime
tout risque d'erreur de résolution. Attention au système de $\lambda = -2$ : la première colonne de $N +4I_{3}$
est nulle, ce qui rend $x$ libre ; conclure trop vite que « le système est de rang $2$ donc l'espace propre
est une droite » est juste, mais encore faut-il l'avoir vu.
## Partie D — Perturbation sur une matrice d'ordre $3$

Notations de l'énoncé : $a < b < c$ réels, $(u,v,w) \in (\mathbb{R}^{\ast})^{3}$, $U = t(u,v,w)$, $T = U U^{\top}$, $D =$
$diag(a,b,c)$, $t \in \mathbb{R}^{\ast}$ fixé, $D(t) = D + tT$, et $(E_{t})$ est l'équation d'inconnue $\lambda \in \mathbb{R}$ :

$\frac{u^{2}}{\lambda - a} + \frac{v^{2}}{\lambda - b} + \frac{w^{2}}{\lambda - c} = \frac{1}{t}.$

On notera dès maintenant que $u^{2} > 0$, $v^{2} > 0$ et $w^{2} > 0$, puisque $u,v,w$ sont non nuls : c'est cette
hypothèse qui rend toute la partie possible.

**I — Solutions et spectre**

**Question 24**

**Stratégie.** $\lambda I_{3}-D$ est diagonale : son inversibilité se lit sur ses coefficients diagonaux, tous non nuls
car $\lambda \in/ \{a,b,c\}$. Ensuite on part de l'équation aux valeurs propres, on isole le terme de perturbation
et l'on multiplie à gauche par $U^{\top}$.
**Rédaction.** Inversibilité. $\lambda I_{3} - D = diag(\lambda-a,\lambda-b,\lambda-c)$. Comme $\lambda \in \mathbb{R}\backslash\Bigl(\{a,b,c\}$, ces t $\Bigr)$ rois
coefficients sont non nuls, donc la matrice diagonale est inversible, d'inverse $diag \frac{1}{\lambda-a}, \frac{1}{\lambda-b}, \frac{1}{\lambda-c}$ :

$\lambda I_{3} - D \in GL_{3}(\mathbb{R}).$

Relation. Soit $X /= 0$ un vecteur propre de $D(t)$ associé à $\lambda$ :

$\bigl(D + tUU^{\top}\bigr)X = \lambda X \Leftarrow\Rightarrow tU\bigl(U^{\top}X\bigr) = \bigl(\lambda I_{3} - D\bigr)X.$

En multipliant à gauche par $\bigl(\lambda I_{3} - D\bigr)^{-1}$ :

$X = t\bigl(\lambda I_{3} - D\bigr)^{-1}U \bigl(U^{\top}X\bigr),$

où $U^{\top}X$ est un scalaire (matrice $1\times1$), que l'on peut donc déplacer librement. En multipliant enfin
à gauche par $U^{\top}$ :
$U^{\top}X = tU^{\top}\bigl(\lambda I_{3} - D\bigr)^{-1}U U^{\top}X.$

$\square$

**Commentaire du correcteur.** Le seul point technique est le statut de $U^{\top}X$ : c'est une
matrice $1\times1$, donc un scalaire, et c'est ce qui autorise à l'écrire à droite ou à gauche du produit. En
revanche $UU^{\top}$ est une matrice $3 \times 3$ (de rang $1$) : la confusion entre $U^{\top}U = u^{2} + v^{2} + w^{2}$ (scalaire)
et $UU^{\top} = T$ (matrice) est l'erreur structurante de toute la partie. Autre exigence : rappeler que
$X /= 0$ — c'est la définition d'un vecteur propre, et cette non-nullité servira à la question 25.

**Question 25**

**Stratégie.** La relation de la question 24 est de la forme $s = \kappa s$ avec $s = U^{\top}X$ scalaire. Ou bien
$s = 0$, ou bien $\kappa = 1$. Il faut donc éliminer le cas $s = 0$ : on le fait en remontant à l'expression de
$X$.
**Rédaction.** Posons $s = U^{\top}X \in \mathbb{R}$ et $\kappa = tU^{\top}(\lambda I_{3}-D)^{-1}U \in \mathbb{R}$. La question 24 donne $s = \kappa s$,
et aussi $X = t\bigl(\lambda I_{3} - D\bigr)^{-1}U s.$

Supposons $s = 0$ : la relation ci-dessus donne $X = 0$, ce qui contredit le fait que $X$ est un vecteur
propre (donc non nul). Donc $s /= 0$, et l'égalité $s = \kappa s$ se simplifie par $s$ : $\kappa = 1$, c'est-à-dire
$tU^{\top}(\lambda I_{3} - D)^{-1}U = 1$. Comme $t \in \mathbb{R}^{\ast}$, on peut diviser par $t$ :

$U^{\top}\bigl(\lambda I_{3} - D\bigr)^{-1}U = \frac{1}{t}.$

$\square$

**Commentaire du correcteur.** C'est une question de disjonction : la simplification par $s$ n'est
pas gratuite, elle exige d'écarter $s = 0$, et le seul argument disponible est $X /= 0$. Simplifier sans le
dire, c'est passer à côté de l'unique difficulté. On notera que l'énoncé a fixé $t \in \mathbb{R}^{\ast}$ précisément pour
que la division finale par $t$ soit licite — le cas $t = 0$, exclu ici, correspondrait à $D(t) = D$ et n'aurait
rien à voir avec $(E_{t})$.

**Question 26**

**Stratégie.** Il suffit d'expliciter le produit $U^{\top}(\lambda I_{3} - D)^{-1}U$ à l'aide de l'inverse diagonal calculé en
question 24. $\Bigl( \Bigr)$
**Rédaction.** D'après la question 24, $(\lambda I_{3} - D)^{-1} = diag \frac{1}{\lambda-a}, \frac{1}{\lambda-b}, \frac{1}{\lambda-c}$ , donc

$\left(_{\frac{u}{\lambda-a}}\right)$
$\bigl(\lambda I_{3} - D\bigr)^{-1}U = \left(\frac{v}{\lambda-b}\right),$ puis $U^{\top}\bigl(\lambda I_{3} - D\bigr)^{-1}U = \frac{u^{2}}{\lambda - a} + \frac{v^{2}}{\lambda - b} + \frac{w^{2}}{\lambda - c}.$

$\frac{w}{\lambda-c}$

La question 25 donne alors
$\frac{u^{2}}{\lambda - a} + \frac{v^{2}}{\lambda - b} + \frac{w^{2}}{\lambda - c} = \frac{1}{t},$

c'est-à-dire : $\lambda$ est solution de l'équation $(E_{t})$. $\square$

**Commentaire du correcteur.** Question de calcul, mais le calcul doit être posé : c'est le seul
endroit où l'on voit **pourquoi** l'équation $(E_{t})$ de l'énoncé a cette forme. Erreur possible : écrire
$u/(\lambda - a)$ au lieu de $u^{2}/(\lambda - a)$, en oubliant que $U$ intervient des deux côtés. Le résultat obtenu
est du reste plus fort que l'énoncé ne le demande : il montre que $F(\lambda) = U^{\top}(\lambda I_{3} - D)^{-1}U$, ce qui
donne un sens matriciel à la fonction $F$ étudiée en question 27.

**Question 27**

**Stratégie.** $F$ est définie et dérivable sur $\mathbb{R} \backslash \{a,b,c\}$, réunion de quatre intervalles. Sa dérivée est
une somme de trois termes tous strictement négatifs : $F$ est strictement décroissante sur chacun
des quatre intervalles (jamais sur leur réunion). Les limites aux bornes se lisent terme à terme et
déterminent le nombre de zéros par le théorème de la bijection.
**Rédaction.** Domaine, dérivée. $F$ est définie sur $\mathcal{D} = \mathbb{R} \backslash \{a,b,c\} = I_{1} \cup I_{2} \cup I_{3} \cup I_{4}$ avec

$I_{1} =] - \infty,a[, I_{2} =]a,b[, I_{3} =]b,c[, I_{4} =]c,+\infty[,$

et elle y est dérivable comme somme de fonctions rationnelles, avec

$\forall\lambda \in \mathcal{D}, F^{\prime}(\lambda) = -\frac{u^{2}}{(\lambda - a)^{2}} - \frac{v^{2}}{(\lambda - b)^{2}} - \frac{w^{2}}{(\lambda - c)^{2}} < 0,$

la stricte négativité venant de $u^{2},v^{2},w^{2} > 0$. Donc $F$ est strictement décroissante sur chacun des
quatre intervalles $I_{1},...,I_{4}$.
Limites aux bornes. Chaque terme $\frac{u^{2}}{\lambda - a}$ tend vers $0$ en $\pm\infty$, vers $+\infty$ en $a^{+}$ et vers $-\infty$ en $a^{-}$

; idem pour les deux autres. En un point comme $a$, les deux autres termes ont une limite finie, donc
c'est le terme singulier qui impose la limite. On obtient :

$l_{-}im_{\infty}F = 0^{-}, lim_{-}F = -\infty, lim_{+}F = +\infty, lim_{-}F = -\infty, lim_{+}F = +\infty,$
$a a b b$
$lim_{-}F = -\infty, lim_{+}F = +\infty, l_{+}im_{\infty}F = 0^{+}.$
$c c$
(Pour les limites en $\pm\infty$ le signe s'obtient directement : si $\lambda < a$ les trois dénominateurs sont
négatifs, donc $F(\lambda) < 0$ ; si $\lambda > c$ ils sont tous positifs, donc $F(\lambda) > 0$.)

$\frac{\lambda -\infty a b c +\infty}{F^{\prime}(\lambda) - \Vert - \Vert - \Vert -}$

$-\infty -\infty -\infty$
$F 0^{-} \searrow \Vert \searrow \Vert \searrow \Vert \searrow 0^{+}$
$+\infty +\infty +\infty$

Zéros de $F$. On applique sur chaque intervalle le théorème de la bijection ( $F$ continue et
strictement monotone sur un intervalle réalise une bijection de cet intervalle sur son image, qui
est l'intervalle des limites aux bornes) :
• sur $I_{1}$, $F$ est une bijection de $] - \infty,a[$ sur $] - \infty,0[$ ; comme $0 \in/ ] - \infty,0[$, $F$ ne s'annule pas sur
$I_{1}$ (on le voit aussi directement : $F < 0$ sur $I_{1}$) ;
•• ssuurr $II_{3}^{2}$,, $FF$ eesstt uunnee bbiijjeeccttiioonn ddee $\right]ab,,cb\left[$ ssuurr $\mathbb{R}\mathbb{R}$ :: iill eexxiissttee uunn uunniiqquuee $\rho\rho_{2}^{1} \in\in\right]ba,,cb\left[$ tteellqquuee $FF\left(\rho\rho_{2}^{1}\right)==00$;;

• sur $I_{4}$, $F$ est une bijection de $]c,+\infty[$ sur $]0,+\infty[$ ; comme $0 \in/ ]0,+\infty[$, $F$ ne s'annule pas sur $I_{4}$
(là encore $F > 0$ sur $I_{4}$).
Ainsi $F$ s'annule en exactement deux points, et comme $\rho_{1} < b < \rho_{2}$ :

$F$ s'annule exactement en $\rho_{1} \in]a,b[$ et $\rho_{2} \in]b,c[,$ avec $a < \rho_{1} < b < \rho_{2} < c.$

$F(\lambda)$

$4$

$2$

$\rho \rho \lambda$
$a 1 b 2 c$

$-2$

$-4$

Figure 6: Graphe de $F$ (ici $a = 1$, $b = 2$, $c = 3$, $u^{2} = v^{2} = w^{2} = 1$) : quatre branches strictement
décroissantes, asymptotes verticales en $a$, $b$, $c$, asymptote horizontale $y = 0$ en $\pm\infty$. $F$ ne s'annule
que sur $]a,b[$ et $]b,c[$, en $\rho_{1}$ et $\rho_{2}$.

$\square$

**Commentaire du correcteur.** Deux fautes de principe guettent. La première : annoncer « $F$
est strictement décroissante sur $\mathbb{R} \backslash \{a,b,c\}$ » — cet ensemble n'est pas un intervalle, et une telle
phrase permettrait de conclure faussement à l'unicité globale d'un zéro. Il faut dire « sur chacun des
quatre intervalles ». La seconde : appliquer le théorème de la bijection sans vérifier la continuité,
ou sans identifier l'image. C'est l'image (respectivement $] - \infty,0[$, $\mathbb{R}$, $\mathbb{R}$, $]0,+\infty[$) qui décide du
nombre de solutions, ici comme aux questions 28 et 30. Enfin, la stricte négativité de $F^{\prime}$ repose sur
$u,v,w /= 0$ : si $v$ était nul, $F$ n'aurait plus de branche entre $a$ et $b$ et toute la partie s'effondrerait.
C'est pour cela que l'énoncé impose $(u,v,w) \in (\mathbb{R}^{\ast})^{3}$.

**Question 28**

**Stratégie.** $(E_{t})$ s'écrit $F(\lambda) = 1/t$ : on relit le tableau de variations de la question 27 en coupant
le graphe par la droite horizontale d'ordonnée $1/t$. Le signe de $1/t$ décide sur quelles branches il y
a intersection — d'où la disjonction annoncée par l'énoncé.
**Rédaction.** L'équation $(E_{t})$ s'écrit $F(\lambda) = \frac{1}{t}$ avec $\lambda \in \mathcal{D}$. On utilise les quatre bijections de la

question 27.
Cas $t > 0$ : alors $1/t > 0$.
•• $F$ SSuu $($ rr $\rho II)_{2}^{1}$,, $=FF0\left(I<I_{2}^{1}\right)1=/=t]=-\mathbb{R}F\infty$: $(,$ u $\lambda0$ n $[($ e $t$ n$)$ ue$)$ nceionqnturteaieîsnnotelup $\lambda$ taios $(t$ n $1)/\lambda<t_{1}>(\rho t)0$.. D:Caoounmccum $\lambda$ nee $(tF$ s$)$ ol $\in$ eust$]$ t $a$ io$,$ sn $\rho$ t.ri $[$ c.tement décroissante sur $I_{2}$,

$1 1 1 1 1 1$
• Sur $I_{3}$, de même, une unique solution $\lambda_{2}(t) \in]b,\rho_{2}[$.
• Sur $I_{4}$, $F(I_{4}) =]0,+\infty[$ contient $1/t$ : une unique solution $\lambda_{3}(t) \in]c,+\infty[$.

D'où trois solutions, et l'encadrement

$t > 0 : a < \lambda_{1}(t) < \rho_{1} < b < \lambda_{2}(t) < \rho_{2} < c < \lambda_{3}(t).$

Cas $t < 0$ : alors $1/t < 0$.
•• SSduuécrrr $I$ o $I_{2}^{1}$ is,,s $FF$ an $\left($ t $IIe_{2}^{1}\right)$ d $==$ on$]\mathbb{R}$ n$-$ e: $\infty\lambda$ un$,(t0$ e$)[$ u $>$ cnoin $\rho$ qtui.eenDstool $1$ nu$/$ ct $t$ i $\lambda$ o:nu $(t\lambda$ n$)_{2}$ e $\in(t$ u$)]$ n $\rho$,ieq$,$ tu $bF$ e $[$. $($ s $\lambda$ o $l_{2}$ u $($ t $t$ i$)$ o$)$ n $=\lambda1^{1}/(tt)<\in0] -=\infty F,(\rho a_{1}[$.$)$ avec $F$ strictement

$2 1 2 1$
• Sur $I_{3}$, de même, une unique solution $\lambda_{3}(t) \in]\rho_{2},c[$.

• Sur $I_{4}$, $F(I_{4}) =]0,+\infty[$ ne contient pas $1/t < 0$ : aucune solution.

D'où trois solutions, et l'encadrement

$t < 0 : \lambda_{1}(t) < a < \rho_{1} < \lambda_{2}(t) < b < \rho_{2} < \lambda_{3}(t) < c.$

Dans les deux cas, $(E_{t})$ admet exactement trois solutions réelles, deux à deux distinctes (elles
vivent dans trois intervalles disjoints), que l'on numérote dans l'ordre croissant : $\lambda_{1}(t) < \lambda_{2}(t) <$
$\lambda_{3}(t)$. $\square$

**Commentaire du correcteur.** La disjonction sur le signe de $t$ est imposée par l'énoncé et ne
peut pas être escamotée : les trois solutions ne vivent pas sur les mêmes branches selon le signe. Le
point que l'on oublie le plus volontiers est la comparaison à $\rho_{1}$ et $\rho_{2}$, pourtant explicitement demandée
(« on comparera ces quantités à $a,b,c,\rho_{1},\rho_{2}$ ») : elle s'obtient en comparant $1/t$ à $0 = F(\rho_{i})$ et
en utilisant la stricte décroissance, qui renverse l'inégalité. Attention également à la numérotation :
$\lambda_{1}(t)$ désigne la plus petite des trois solutions, ce qui n'est pas la solution « de la première branche
» dans le cas $t > 0$ — d'où l'importance des encadrements finaux, qui garantissent l'ordre.

**Question 29**

**Stratégie.** Une inclusion est déjà acquise (questions 24 à 26), à ceci près qu'elle suppose $\lambda \in/ \{a,b,c\}$
: il faut donc d'abord vérifier que $a$, $b$ et $c$ ne sont pas valeurs propres de $D(t)$. Pour l'inclusion
réciproque, on fabrique un vecteur propre à partir d'une solution de $(E_{t})$ : c'est le calcul de la
question 24 lu à l'envers.
**Rédaction.** Notons $\mathcal{S}$ l'ensemble des solutions de $(E_{t})$.

Étape 1 : $a$, $b$, $c$ ne sont pas valeurs propres de $D(t)$. Traitons $a$, les deux autres étant identiques.
SpEurnepmrpeiopèsrooerntcsaon $D$ mt, $($ p $t($ o$)aX$ s $I$ an $=-$ te $aD$ d $X$ e$)X$ acve $=$ tetce $0X$,égs$/=$ oailti $0$ té $d$. $i$ Ad $a$ o $g$ lon $(0$ rns$,$ e $attU-u\left(bU,Ua^{\top \top}-XXc\right))=X=(=0aI$; $0^{3}$ o$-$;rc $Dt$ om$)/=X$ m $0$ e $=$ e $a$ t $d-iuagb/=(/=0,0a0$, $-$ deto $b$ n $a,$ c $a-U-c^{\top}c/=X)X0=$., Lle $0$ as.

$3$
d $Ue_{\top}$ u $X$ x d $=$ er $u$ ni $x$ ère$/=$ s c $0$ o,mcepoqsuainctoesntdreed $X$ it $U$ s $o_{\top}$ n $X$ t n $=$ ull $0$ e.s D: o $X$ nc $=a^{t}\in(/xS_{1},p0\bigl(,D0)(t$ a$)$ v $\bigr)$,ecet $xd_{1}$ e$/=$ m $0$ êm(cear $b,Xc \in//=S0p$) $\bigl($. $D$ M $(t$ a$)$ i $\bigr)$ s.alors

$1$
Étape 2 : $Sp(D(t)) \subset \mathcal{S}$. Soit $\lambda \in Sp(D(t))$. D'après l'étape 1, $\lambda \in \mathbb{R}\backslash\{a,b,c\}$ ; les questions 24
à 26 s'appliquent donc et donnent $\lambda \in \mathcal{S}$.
Étape 3 : $\mathcal{S} \subset Sp(D(t))$. Soit $\lambda \in \mathcal{S}$. Par définition de $(E_{t})$, les trois quotients $\frac{u^{2}}{\lambda-a}$, etc., ont un
sens, donc $\lambda \in/ \{a,b,c\}$ et $\lambda I_{3} - D$ est inversible (question 24). Posons

$\left(_{\frac{u}{\lambda-a}}\right)$
$X = \bigl(\lambda I_{3} - D\bigr)^{-1}U = \left(\frac{v}{\lambda-b}\right).$
$\frac{w}{\lambda-c}$

$\bigl($ C $\lambda$ e $I$ ve$-$ cte $D$ u $\bigr)$ r $X$ est $=$ no $U$ n, nsuoilt, c $D$ ar $Xu=/= \lambda0X$ do$-$ nn $U$ e .déDjà'auuntereprpeamrti,èrlee ccoamlcpuol sdaentlea nqounesntuiollne.2P6adrocnonnest $U$ r $u_{\top}$ c $X$ tion $=$,
$3$
$F(\lambda) = \frac{1}{t}$ (c'est exactement l'équation $(E_{t})$). Donc

$D(t)X = DX + tU\bigl(U^{\top}X\bigr) = \bigl(\lambda X - U\bigr) + tU \times \frac{1}{t} = \lambda X - U + U = \lambda X.$

Ainsi $X$ est un vecteur propre de $D(t)$ associé à $\lambda$, donc $\lambda \in Sp(D(t))$.

Conclusion. Par double inclusion,

$\mathcal{S} = Sp\bigl(D(t)\bigr) = \{\lambda_{1}(t),\lambda_{2}(t),\lambda_{3}(t)\}.$

En particulier $D(t)$ possède trois valeurs propres réelles distinctes, donc est diagonalisable dans
$M_{3}(\mathbb{R})$. $\square$

**Commentaire du correcteur.** C'est la question la plus exigeante de la partie, parce qu'elle
demande une double inclusion là où les questions 24 à 26 n'en ont établi qu'une — et encore, sous
une hypothèse restrictive. Deux omissions fréquentes. D'abord l'étape 1 : sans elle, l'inclusion
$Sp(D(t)) \subset \mathcal{S}$ n'est démontrée que pour les valeurs propres différentes de $a,b,c$, et rien n'interdit
a priori que $a$ en soit une. Ensuite l'étape 3 : elle ne se déduit pas des questions précédentes, il
faut exhiber le vecteur propre, et la formule $X = (\lambda I_{3} - D)^{-1}U$ est suggérée par la relation $X =$
$t(\lambda I_{3}-D)^{-1}U (U^{\top}X)$ de la question 24, à un facteur scalaire près. On peut aussi remarquer que $D(t)$
est symétrique réelle, donc diagonalisable par le théorème spectral, mais cela ne dispense d'aucune
des deux étapes : le théorème spectral donne trois valeurs propres comptées avec multiplicité, pas
leur identification aux solutions de $(E_{t})$.

II — Les limites

**Question 30**

**Stratégie.** L'existence des $g_{i}$ est exactement le contenu du théorème de la bijection, déjà utilisé en
question 27 : chaque restriction de $F$ est continue et strictement monotone sur un intervalle. Les
valeurs et limites de $g_{2}$ se lisent alors en « retournant » celles de $F$ sur $]a,b[$.
rdaetilo **R** an **é** bn **d** iej **a** ellc **c** et **t** si **i** oa **o** nn **n**,s**.** eplElôexleirsédtaealnniscsee $I$. $u_{i}$)Pneeotubsritj $i$ reic $\in$ cttie $\left[$ o $1$ mn$,$ e $4$ dn $\right]$ et, ld $I$ aécrseruosrtisrlsi'ciantnittoeenrv(daqelulee $F$ s $F$ tài $($ o $I$ nl'i$)$ 2n,7tee:trv $F$ saa $l^{\prime}$ lre $<$ é $I$ c $0^{i}$ ip)e.rsotDqc'uaoepnrt $g$ èinseulseett(chfooénnotcritènimounee

$i i i$
et strictement décroissante sur $F(I_{i})$. Les images ont été déterminées en question 27 :

$g_{1} :] - \infty,0[ \rightarrow ] - \infty,a[, g_{2} : \mathbb{R} \rightarrow]a,b[, g_{3} : \mathbb{R} \rightarrow]b,c[, g_{4} :]0,+\infty[ \rightarrow ]c,+\infty[,$

toutes continues et strictement décroissantes.
Valeur $g_{2}(0)$. Par définition de $\rho_{1}$ (question 27) : $\rho_{1} \in]a,b[$ et $F(\rho_{1}) = 0$. Donc

$g_{2}(0) = \rho_{1}.$

$g$ aLuixmbitoersndees d $g_{2}$ e. $\mathbb{R}g_{2}$ soenstt ldaornéccilpersobqourendese dlaeb$]a$ ij$,$ e $b$ c $[$ t,ioanppdaérciréoeissseanntseen $F$ s $\vert_{]}i_{a}n_{,b}v_{[}$ e$:$ r$]$ s $a$ e$,$: $b[$ q $\rightarrow$ ua $\mathbb{R}$ nd. L $F$ e $($ s $\lambda$ l$)$ im $\rightarrow$ ite $+$ s $\infty$ de,

$2$
dmc'oeinnstnoerqéruaeeitp $\lambda$ a $F$ r $\rightarrow(ag$, $a($ d $y^{+}$ o$)$,n$)$ ce $\rightarrow$ taqd $F$ uma $($ en $\ell$ t$)$ dufi $F$ nne $($ i, $\lambda$ li$)$ aml $\rightarrow$ oirtse$-$ q $\ell\infty$ u $\in$ e, $[Fa$ c'$,($ e $bg$ s $[$ t $($ e $y$ qn$)$ u$)+$ e $=\infty\lambda y\rightarrow$; $\rightarrow$ si $b^{-}$ l $+$'o. $\infty$ nFaov:rmaaitebls $\ell$ lue $>$ mrdee $a$ n.,t,lDa $g$ o $c^{2}$ nocenst $\ell$ tin $=$ duéict $a$ ré.odiLsesea $F$ nmteêenmee $\ell$ t

$2 2$
argument en $-\infty$ (limite croissante majorée par $b$) donne $b$. Ainsi

$y_{\rightarrow}lim_{+\infty}g_{2}(y) = a$ et $y_{\rightarrow}lim_{-\infty}g_{2}(y) = b.$

$\square$

**Commentaire du correcteur.** L'existence des $g_{i}$ demande de nommer le théorème et d'en
vérifier les deux hypothèses (continuité, stricte monotonie) sur un intervalle : c'est la troisième fois
du sujet que ce point revient, et c'est le pivot de toute la sous-partie II. Sur les limites, l'erreur
d'orientation est facile : $g_{2}$ étant décroissante, sa limite en $+\infty$ est la borne inférieure $a$ de son
ensemble d'arrivée, pas $b$. Le petit raisonnement par l'absurde donné ci-dessus est le moyen le plus
sûr de ne pas se tromper de sens. Enfin $g_{2}$ est définie sur $\mathbb{R}$ tout entier (et non sur $]a,b[$) : confondre
l'ensemble de départ et l'ensemble d'arrivée d'une réciproque rend la question 31 incompréhensible.

**Question 31**

**Stratégie.** La question 28 a localisé chaque solution sur une branche précise ; la question 30
nomme la réciproque de $F$ sur chaque branche. Il suffit d'apparier, en n'oubliant pas que l'équation
est $F(\lambda) = 1/t$, donc que l'argument des $g_{i}$ est $1/t$ et non $t$.

**Rédaction.** Pour $t \in \mathbb{R}^{\ast}$, $\lambda$ est solution de $(E_{t})$ sur $I_{i}$ si et seulement si $\lambda = g_{i}(1/t)$, à condition
que $1/t \in F(I_{i})$.
Cas $t > 0$ (alors $1/t > 0$) : d'après la question 28, $\lambda_{1}(t) \in I_{2}$, $\lambda_{2}(t) \in I_{3}$, $\lambda_{3}(t) \in I_{4}$. Donc

$t > 0 : \lambda_{1}(t) = g_{2}\bigl(\frac{1}{t}\bigr), \lambda_{2}(t) = g_{3}\bigl(\frac{1}{t}\bigr), \lambda_{3}(t) = g_{4}\bigl(\frac{1}{t}\bigr).$

Cas $t < 0$ (alors $1/t < 0$) : d'après la question 28, $\lambda_{1}(t) \in I_{1}$, $\lambda_{2}(t) \in I_{2}$, $\lambda_{3}(t) \in I_{3}$. Donc

$t < 0 : \lambda_{1}(t) = g_{1}\bigl(\frac{1}{t}\bigr), \lambda_{2}(t) = g_{2}\bigl(\frac{1}{t}\bigr), \lambda_{3}(t) = g_{3}\bigl(\frac{1}{t}\bigr).$

On vérifie la cohérence des domaines : pour $t > 0$, $1/t \in]0,+\infty[= F(I_{4})$, ce qui légitime $g_{4}(1/t)$
; pour $t < 0$, $1/t \in] - \infty,0[= F(I_{1})$, ce qui légitime $g_{1}(1/t)$ ; les $g_{2}$ et $g_{3}$ sont définies sur $\mathbb{R}$ tout
entier, donc sans restriction. $\square$

**Commentaire du correcteur.** L'indice des $g_{i}$ « glisse » d'une unité quand on passe de $t > 0$
à $t < 0$ : c'est tout le sel de la question, et c'est la raison de la disjonction que l'énoncé impose. La
vérification finale des domaines n'est pas cosmétique : écrire $\lambda_{3}(t) = g_{4}(1/t)$ pour $t < 0$ serait un
non-sens, $g_{4}$ n'étant pas définie en un point négatif. Erreur d'inattention à éviter : composer avec $t$
au lieu de $1/t$.

**Question 32**

**Stratégie.** $\lambda_{1}$ est déjà continue sur $\mathbb{R}^{\ast}$ comme composée de fonctions continues (question 30 et
$t \mapsto 1/t$). Il reste à calculer les deux limites en $0^{+}$ et en $0^{-}$ et à constater qu'elles coïncident ; on
prolonge alors par cette valeur commune.
**Rédaction.** Continuité sur $\mathbb{R}^{\ast}$. Sur $]0,+\infty[$, $\lambda_{1} = g_{2}\circ\iota$ où $\iota(t) = 1/t$ ; $\iota$ est continue de $]0,+\infty[$
$]$ d$-$ an $\infty$ s $],00,[+$, $\lambda\infty[=\subset g\mathbb{R}\circ$ e $\iota$ t a $gv_{2}$ eces $\iota$ t $\bigl(]$ c$-$ on $\infty$ tin$,$ u $0$ e $[\bigr)$ s $=$ ur$] -\mathbb{R}\infty$ (q$,$ u $0$ e $[$,stqiouni e3s0t)b,iednonlec d $\lambda o_{1}$ measitnecodneti $g$ nu,eetsu $g$ r $]$ c $0$ o$,$ n $+$ ti $\infty$ nu $[$.e :S $\lambda$ ur

$1 1 1 1 1$
est continue sur $] - \infty,0[$.
quesLtiimonite30e,n $0^{+}$. Quand $t \rightarrow 0^{+}$, $1/t \rightarrow +\infty$, donc par composition des limites et d'après la

$t_{\rightarrow}lim_{0^{+}} \lambda_{1}(t) =_{y\rightarrow}lim_{+\infty}g_{2}(y) = a.$

qesut'elLnaimrqéuicteiepstreionoqnu $0^{-}$ 3e0.d,eQlalualaibnmidjietc $t$ et $\rightarrow$ idoen $0gd^{-}$ é,ca $1$ ruo$/$ xi $t$ sbs $\rightarrow$ aonrt$-$ nee $\infty$ s $F$ d. $\vert_{]}e_{-}$ I $l_{\infty}]$ f$-_{,}a_{a}u_{[}\infty$ t$:],$ d$-0$ o $[$ n $\infty$ sc'$,$ ol $a$ ab $[$ tli $\rightarrow$ iemnti$]$ t$-$ een $\infty$ der$,$ e $g0n^{1}[$ ve;ernpsaa$-$ rnt $\infty$ le:.mqLêumaanefdoanr $y$ cgt $\rightarrow$ uiomn $0e_{-}$ n $g^{1}$ t,

$1$
$g$ s $yu^{1}=($ r $y])F-\rightarrow(\infty g -(,y0\infty)[$,$)$,d $\rightarrow$ eotn $F$ cqu $($ a $\ell$ ad$)$ nmfiden $y$ ti,e $\rightarrow$ cno$-$ n$-$ t $\infty$ r $\infty$ ad,ui $g$ n $c^{1}$ tei $($ o $y$ lin$)$ m $\rightarrow$ aitvee $a$ c $\ell^{-}y\in$. $\rightarrow]$ ($-$ Pr$-\infty$ é $\infty$ c$,$ is $a$.é$]$ mD;eosnint $\ell$ c: $<\ell g=a^{1}$, $a$ els.a)tcAdoénicntrsioniiusistaéndtee e $F$ t emna $\ell$ jodroéennpearrai $a$ t

$1$

$t_{\rightarrow}lim_{0^{-}} \lambda_{1}(t) =_{y\rightarrow}lim_{-\infty}g_{1}(y) = a.$

Conclusion. Les deux limites en $0$ existent et valent $a$. En posant $\lambda_{1}(0) = a$, la fonction ainsi
prolongée est continue en $0$, et elle l'est sur $\mathbb{R}^{\ast}$ : elle est continue sur $\mathbb{R}$.

$\lambda_{1}$ se prolonge par continuité à $\mathbb{R}$ en posant $\lambda_{1}(0) = a.$

(De même $\lambda_{2}(0) = b$ et $\lambda_{3}(0) = c$, ce que l'énoncé admet.) $\square$

**Commentaire du correcteur.** Il faut deux limites, une par côté, et elles s'obtiennent par des
chemins différents : $g_{2}$ en $+\infty$ d'un côté, $g_{1}$ en $-\infty$ de l'autre. Traiter un seul côté, ou supposer

par symétrie que l'autre donne la même chose, est la faute naturelle ici. Le résultat est du reste
très parlant : $\lambda_{1}(0) = a$, $\lambda_{2}(0) = b$, $\lambda_{3}(0) = c$, autrement dit le spectre de $D(t)$ tend vers celui de
$D$ quand la perturbation s'efface — ce qui est bien le sujet de la partie. Signalons que $0$ n'était pas
dans le domaine initial de $\lambda_{1}$ puisque l'énoncé a fixé $t \in \mathbb{R}^{\ast}$ ; c'est bien un prolongement, pas une
simple évaluation.

**Question 33**

**Stratégie.** Sur $\mathbb{R}^{\ast}$, la dérivabilité vient du théorème de dérivation d'une bijection réciproque,
applicable car $F^{\prime}$ ne s'annule pas. En $0$, on ne dispose d'aucune formule pour $\lambda_{1}$ : on revient donc
au taux d'accroissement, en exploitant la relation $F(\lambda_{1}(t)) = 1/t$ comme l'énoncé y invite. L'astuce
est de multiplier cette relation par $t$ : les deux termes non singuliers s'écrasent et il ne reste que le
rapport cherché.
**Rédaction.** Dérivabilité sur $\mathbb{R}^{\ast}$. $F$ est dérivable sur chaque $I_{i}$ et $F^{\prime}$ n'y annule jamais
(question 27). D'après le théorème de dérivation de la bijection réciproque, chaque $g_{i}$ est dérivable
sur $F(I_{i})$. Comme $t \mapsto 1/t$ est dérivable sur $\mathbb{R}^{\ast}$, la question 31 montre que $\lambda_{1}$ est dérivable sur
$]0,+\infty[$ (où $\lambda_{1} = g_{2} \circ \iota$) et sur $] - \infty,0[$ (où $\lambda_{1} = g_{1} \circ \iota$).
Dérivabilité en $0$. Posons, pour $t \in \mathbb{R}^{\ast}$, $\epsilon(t) = \lambda_{1}(t) - a$. D'après la question 28, $\lambda_{1}(t) \in]a,\rho_{1}[$
sqiu $t$ an $>$ d $0t$ e $\rightarrow$ t $\lambda0_{1}$. $($ É $t)$ c $\in$ riv$]$ o$-$ ns $\infty$ la$,a$ r $[$ elsait $t$ io $<$ n $0F$: $(\lambda$ da $($ n $t)$ s$)$ l $=$ es $1$ d$/$ e $t$ u:x cas $\epsilon(t) /= 0$, et d'après la question 32 $\epsilon(t) \rightarrow 0$
$1$
$\frac{u^{2}}{\epsilon(t)} + \frac{v^{2}}{\lambda_{1}(t) - b} + \frac{w^{2}}{\lambda_{1}(t) - c} = \frac{1}{t}.$

Multiplions par $t$ (licite, $t /= 0$) :

$\frac{tu^{2}}{\epsilon(t)} + t\bigl(\frac{v^{2}}{\lambda_{1}(t) - b} + \frac{w^{2}}{\lambda_{1}(t) - c}\bigr) = 1.$

Quand $t \rightarrow 0$, $\lambda_{1}(t) \rightarrow a$ (question 32) avec $a /= b$ et $a /= c$, donc la parenthèse tend vers la quantité
finie $\frac{v^{2}}{a - b} + \frac{w^{2}}{a - c}$ ; multipliée par $t \rightarrow 0$, elle tend vers $0$. Par différence,

$\frac{tu^{2}}{\epsilon(t)} -_{t\rightarrow}-\rightarrow_{0} 1.$

Comme $u^{2} /= 0$, on en déduit $\frac{\epsilon(t)}{t} \rightarrow u^{2}$, c'est-à-dire

$\frac{\lambda_{1}(t) - \lambda_{1}(0)}{t - 0} = \frac{\epsilon(t)}{t} -_{t\rightarrow}-\rightarrow_{0} u^{2}.$

Le taux d'accroissement de $\lambda_{1}$ en $0$ admet donc une limite finie : $\lambda_{1}$ est dérivable en $0$ et

$\lambda_{1}^{\prime}(0) = u^{2}.$

Ainsi $\lambda_{1}$ est dérivable sur $\mathbb{R}$ tout entier.

pl'uauisLtoe $\lambda$ r $s_{3}$ is $($ de $t$ e$)$ lu' $\rightarrow$ éxnaou $c$ ntcr(éetes:.rmLeesminêgmuleierrai $w$ s $o^{2}$ n$/$ n $(\lambda$ e $m_{3}($ e $t)$ nt$-$, m $c)$ e)n, édoavnence, $\lambda s^{2}$ a $(t$ n$)$ s $\rightarrow$ jus $b$ ti(fitceartmioensisnugpuplliéemr $v$ e $n^{2}/$ ta $(\lambda$ i $r^{2}$ e $(t$ c$)$ o$-$ mm $b)$ e)

$\lambda_{2}^{\prime}(0) = v^{2}$ et $\lambda_{3}^{\prime}(0) = w^{2}.$

$\square$

**Commentaire du correcteur.** La difficulté est de comprendre pourquoi on multiplie par $t$ :
c'est le seul moyen de transformer une relation où $\epsilon(t)$ apparaît au dénominateur en une relation où

c'est le rapport $\epsilon(t)/t$ qui apparaît. Trois vérifications à ne pas sauter : $\epsilon(t) /= 0$ (sans quoi on divise
par zéro), la finitude de la parenthèse (elle repose sur $a /= b$ et $a /= c$, c'est-à-dire sur l'hypothèse
$a < b < c$ de l'énoncé), et $u^{2} /= 0$ pour l'inversion finale. Le résultat mérite un contrôle : la trace
donne $\lambda_{1}(t) + \lambda_{2}(t) + \lambda_{3}(t) = Tr(D(t)) = a + b + c + t(u^{2} + v^{2} + w^{2})$, donc la somme des dérivées
en $0$ doit valoir $u^{2} + v^{2} + w^{2}$ — ce qui est bien le cas. Ce recoupement confirme du même coup les
valeurs annoncées pour $\lambda_{2}^{\prime}(0)$ et $\lambda_{3}^{\prime}(0)$.

**Question 34**

$g$ fi $S_{2}$ n **tr** ae **a** ln **t** r **é** a $0$ **g** $s^{+}$ s **i** e **e** (md**.** ébOjlàenclreoesnpnraéursteudlpteaartlascdoqnuesteisqntuuioeitnsét)3io1ent:sde3en2 $g+e_{1}$ t $\infty$ e3n3c $0$ o $e^{-}$ nmmu(dneéeteiennrtm$-$ eri $\infty$ npér,eé $1$ tea$/$ nt $t$ io $\rightarrow$ qnue $0$ ds,etieoltanisl3es2n'a)s.igbiLtileidtecéoldmaumlismpeneittceatridreee.

$1/t$ **R** $\rightarrow$ **é** $0$ **da**; **c** $g$ **tio** é **n** ta**.** ntLciomnittienueens $+$ ur $\infty\mathbb{R}$. (qPuoeusrtio $t$ n $>$ 30 $0$), : $\lambda_{1}(t) = g_{2}(1/t)$ (question 31). Quand $t \rightarrow +\infty$,
$2$

$t_{\rightarrow}li_{+}m_{\infty}\lambda_{1}(t) = g_{2}(0) = \rho_{1}.$

$g (y$ L$)$ im $\rightarrow$ it$-$ e $\infty$ enq$-$ ua $\infty$ n.d $y$ Po $\rightarrow$ ur $0t_{-}$. $<$ D $0$ o,n $\lambda c_{1}(t) = g_{1}(1/t)$, et $1/t \rightarrow 0^{-}$ quand $t \rightarrow -\infty$. Or (question 32)

$1$
$lim \lambda_{1}(t) = -\infty.$
$\frac{t\rightarrow-\infty}{lim \lambda_{1}(t) = \rho_{1} et lim \lambda_{1}(t) = -\infty.}$

$t\rightarrow+\infty t\rightarrow-\infty$

Commentaires. Rassemblons ce que l'on sait sur $Sp(D(t)) = \{\lambda_{1}(t),\lambda_{2}(t),\lambda_{3}(t)\}$ comparé à
$Sp(D) = \{a,b,c\}$.

1. Continuité du spectre. $\lambda_{1}(0) = a$, $\lambda_{2}(0) = b$, $\lambda_{3}(0) = c$ (question 32) : quand la perturbation $tT$
s'efface, les valeurs propres de $D(t)$ tendent vers celles de $D$. Une petite erreur sur la matrice
n'entraîne qu'une petite erreur sur son spectre.
2. Contrôle au premier ordre. $\lambda_{1}^{\prime}(0) = u^{2}$, $\lambda_{2}^{\prime}(0) = v^{2}$, $\lambda_{3}^{\prime}(0) = w^{2}$ (question 33), d'où les
développements

$\lambda_{1}(t) = a + u^{2} t + o(t), \lambda_{2}(t) = b + v^{2} t + o(t), \lambda_{3}(t) = c + w^{2} t + o(t).$

L'erreur commise sur chaque valeur propre est donc proportionnelle à l'erreur $t$ sur la matrice,
avec un coefficient explicite : le carré de la composante correspondante de $U$. C'est exactement
la garantie dont Le Verrier avait besoin — ses matrices n'étant connues qu'approximativement,
$\surd$
il fallait savoir que les pulsations $-\lambda_{i}$ calculées restaient fiables.
3. Sens du déplacement. Comme $u^{2},v^{2},w^{2} > 0$, les trois valeurs propres croissent avec $t$ au voisinage
de $0$ ; plus globalement, la question 28 donne $\lambda_{1}(t) > a$, $\lambda_{2}(t) > b$, $\lambda_{3}(t) > c$ pour $t > 0$
et les trois inégalités inverses pour $t < 0$. C'est cohérent avec le fait que $T = UU^{\top}$ vérifie
$X^{\top}TX = (U^{\top}X)^{2} \geqslant 0$ : ajouter $tT$ avec $t > 0$ « pousse » le spectre vers le haut.
4. Entrelacement et saturation. Pour $t > 0$, la question 28 confine $\lambda_{1}(t)$ dans $]a,\rho_{1}[$ et $\lambda_{2}(t)$ dans
$]b,\rho_{2}[$ : ces deux valeurs propres restent bornées quelle que soit l'amplitude de la perturbation, et
pvcoaanlretvuevrregpresrnot $+$ pvr $\infty$ eer.s: $\rho$ A $l^{1}$ eusettdr $\rho$ eem $u^{2}$ xqeunatauntddriet $t$ s, $\rightarrow$ urens $+$ ete $\infty$ pnetr(tpmuiérêbgméaeetsicoaenlncdtureleqrluaeensgcvia- $1$ dleenusesruspspeaurvotepc«re $g$ e $s^{3}$ m)d.peSoe $D$ rut,elere $\lambda$ n $»^{3}$ tr $($ qe $t$ u$)$ la' $=$ ucéne $g$ e $s^{4}($ sa $1$ evu$/$ e $t$ lec$)$

elles.
5. Symétriquement, pour $t < 0$, ce sont $\lambda_{2}$ et $\lambda_{3}$ qui restent bornées (elles tendent vers $\rho_{1}$ et $\rho_{2}$
quand $t \rightarrow -\infty$) et $\lambda_{1}$ qui s'échappe vers $-\infty$ — c'est précisément la limite calculée ci-dessus.

$\lambda_{1}(t)$

$\rho1$

$a$
$\frac{(0,a)}{pente u^{2}}$
$t$

Figure 7: Allure de la fonction $\lambda_{1}$ prolongée : elle vaut $a$ en $0$, y admet la tangente de pente $u^{2} > 0$,
tend vers $\rho_{1}$ en $+\infty$ et vers $-\infty$ en $-\infty$. La plus petite valeur propre de $D(t)$ ne peut donc dépasser
$\rho_{1}$, si grande que soit la perturbation positive.

$\square$

**Commentaire du correcteur.** La question comporte deux limites et un commentaire ;
répondre aux seules limites, c'est laisser la moitié de la question. Sur les limites, l'asymétrie est
le piège : en $+\infty$ on tombe sur $g_{2}(0) = \rho_{1}$, valeur finie obtenue par simple continuité, alors qu'en
sc$-$ eo $\infty$ rnatiitnc'ufeaistutéx $g$, $(^{1}$ Qeta3u2la)v,fiodgiésuirnriveaaglbeeilmditeoén $0$ e $t^{-}$ tr,ec.dooePffinocucriuenlneetcdloiemmsimteenesniintbfiailinirtieeé,.eleÉxpcfolrinicrdietea«t(tpQean3rd3s)uy, memsétotnlraoiets,otn $\lambda$ ai $b^{1}$ eil $\rightarrow$ eitté $\rho$ c $d^{1}$ ounefinsnpe$-$ ecm $\infty$ treen»t:

(Q28). C'est ce qui justifie, dans le contexte du sujet, qu'un calcul mené sur une matrice approchée
donne des valeurs propres — donc des pulsations, donc des trajectoires — utilisables : c'est bien
ainsi que Le Verrier a pu prédire la position de Neptune à moins d'un degré près.
