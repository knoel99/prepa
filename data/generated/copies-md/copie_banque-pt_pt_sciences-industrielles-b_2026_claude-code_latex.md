# Corrigé — Épreuve de Sciences Industrielles B

Banque PT, concours d'admission 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel de Sciences Industrielles de l'Ingénieur
des filières PTSI/PT (millésime 2021) et sur les pièges intrinsèques de la question, jamais sur une
statistique ou une remarque de jury.

**Thème et fil directeur.** Le support est une centrifugeuse de précision CTR-20 (société Exail)
destinée à calibrer des accéléromètres : un double-bras de longueur $L = 1$ m tourne autour d'un
axe vertical $(A,\vec{z})$, et le capteur placé en bout de bras subit une accélération centripète $\Gamma = L\Omega^{2}$
que l'on veut connaître à $10$ ppm près, jusqu'à $100g$. Tout le sujet découle de cette unique relation
$\Gamma = \tilde{L}\Omega^{2}$ : si l'on veut $10$ ppm sur $\Gamma$, il faut $10$ ppm sur $\Omega$ et $10$ ppm sur la distance effective $\tilde{L}$ entre
l'axe et le capteur — d'où quatre parties qui attaquent chacune un terme de cette égalité. La **partie**
**I** (cinématique du point, dynamique de rotation, traînée aérodynamique) fixe la vitesse à atteindre
et dimensionne le couple moteur via une équation différentielle non linéaire $\dot{\Omega} + A\Omega^{2} = B$ dont la
solution est une tangente hyperbolique. La **partie II** est un bloc de conception : statique du solide
sur trois pieds pour détecter un déséquilibre de $50$ g, puis montage de roulements à contact oblique
préchargé et calcul de durée de vie. La **partie III** est de la résistance des matériaux en traction :
le bras s'allonge sous l'effet centrifuge et sous l'effet thermique, ce qui augmente $\tilde{L}$ et donc $\Gamma$ — on
quantifie l'erreur relative et l'on constate qu'elle dépasse le cahier des charges. La **partie IV** traite
le second effet parasite, la rotation $\psi$ du plateau due à la flexion du bras, et pré-dimensionne une
masselotte mobile motorisée qui l'annule (RDM en flexion par superposition, puis chaîne d'énergie
moteur–réducteur–poulies–vis).

**Carte stratégique.**
— Les quatre parties sont réellement indépendantes; à l'intérieur d'une partie, en revanche, les
questions s'enchaînent fortement. Les durées conseillées par l'énoncé ( $1$ h30 / $1$ h / $1$ h30 / $1$ h30,
plus $30$ min de lecture) sont un excellent guide de gestion du temps sur $6$ heures.
— **Ordre conseillé.** Commencer par la partie I : elle est la plus « scolaire » (cinématique du point
d'un solide en rotation, moment dynamique) et elle fournit $\Omega_{max} \simeq 31,6$ rad $\cdot s^{-1} \simeq 302$ tr $\cdot$ mi $n^{-1}$,
valeur réutilisée à la question 13 pour lire le catalogue moteur. Enchaîner par la partie III,
courte et très rentable (questions 29 à 40 : toute la chaîne RDM en traction se déroule en une
page). Traiter ensuite la partie IV, qui rapporte beaucoup mais coûte cher, et garder la partie II
(technologie des roulements) pour la fin si l'on est peu à l'aise avec les montages en O et en X.
— **Dépendances internes.** En partie I, tout descend de Q1–Q2 : une erreur de signe sur $\vec\Gamma_{M}+_{,2/0}\cdot\vec{x}_{2}$
cEqounnitpsaoamnrttiinedeuIVQc,3o,QuQr4s34d(eettoRrQsDe1uM3r.)Epaunlrim.paernttiee QII4, 9Q–2Q35 $\rightarrow$ 1 : Qsa2n4s $\rightarrow$ lui,Qo2n5p $\rightarrow$ eutQn2é6afnomrmoiennstturanietecrhQaî4n4e àseQrr4é8e,.

— **Questions les plus coûteuses.** Q9–Q11 (intégration de la traînée le long du bras puis mise en
équation dynamique), Q21–Q22 (montage O/X : il faut savoir le cours, on ne le retrouve pas),
Q43 (six composantes de torseur à ne pas bâcler) et Q49–Q51 (changement de base $(X\vec ,Y\vec ,Z\vec)$ où
se cachent deux signes). À l'inverse, Q6, Q16, Q30, Q36, Q38, Q45 et Q46 sont des questions «
gratuites » à ne surtout pas sauter.

— **Applications numériques.** L'énoncé interdit la calculatrice et exige les AN, $\surd$ e olérant ex-
$-_{2} \frac{n t}{10}$
plicitement quelques pourcents d'erreur. Prendre $g \simeq 10$ m $\cdot$ s , $\pi \simeq 3,14$, $\simeq 3,16$ et
$60/2\pi \simeq 9,55$ : ces quatre valeurs suffisent à traiter toutes les AN du sujet.

**Notations et données numériques utilisées (annexe N).**

Grandeur Valeur Grandeur Valeur
$L$ (demi-envergure) $1$ m $\Gamma_{max} 1000$ m $\cdot s^{-2}$
$M_{tot} 1500$ kg $R_{P} 0,5$ m
$\Delta m 0,05$ kg $\rho_{a} 1,2$ kg $\cdot m^{-3}$
$E$ (acier) $2,0 \times 10^{11}$ Pa $\rho$ (acier) $8000$ kg $\cdot m^{-3}$
$\alpha_{th} 10 \times 10^{-6} K^{-1} h_{m}$ (demi-course) $100$ mm
$m_{m} 40$ kg $pas 4$ mm $\cdot$ t $r^{-1}$
$k$ (réduction) $15,6 \eta 0,75$
$T$ (course totale) $20$ s précision exigée $10$ ppm
## Partie I — Caractéristiques de la centrifugeuse

Le double-bras $(2)$ est en liaison pivot d'axe $(O,\vec{z})$ avec le châssis $(1)$, lui-même encastré dans le
sol $(0)$. On note $\theta = (\vec{x},\vec{x}_{2}) = (\vec{y},\vec{y}_{2})$ et $\Omega = \dot{\theta}$. Le paramétrage est rappelé ci-dessous.

$\vec{z} = \vec{z}_{2}$

$\vec{y}_{2}$
$M^{-} - + M^{+}$
$\frac{Bras (2 ) \vec xB_{2}ras (2 )}{- A H}_{+}$

$H L$
Plateau $(P^{-}) H$ Plateau $(P^{+})$
Châssis $(1)$
$\frac{\vec x}{Sol (0)}O$

**Question 1**

**Stratégie.** Le point $M^{+}$ est fixe dans le solide $(2)$, qui est en rotation pure d'axe $(A,\vec{z})$ par
rapport à $(0)$. On applique directement la formule du champ des vitesses d'un solide, $V\vec_{M}+_{,2/0} =$
$V\vec_{A,2/0} + \Omega\vec_{2/0} \wedge AM\vec +$, avec $V\vec_{A,2/0} = \vec0$ puisque $A$ appartient à l'axe.

**Rédaction.** Le vecteur rotation vaut $\Omega\vec_{2/0} = \Omega(t)\vec{z}$ et $AM\vec + = L\vec{x}_{2} + y_{c}^{+} \vec{y}_{2} + z_{c}^{+} \vec{z}$. Le point $A$
est sur l'axe de la liaison pivot, donc $V\vec_{A,2/0} = \vec0$ et

$V\vec_{M}+_{,2/0} = \Omega\vec{z} \wedge \bigl(L\vec{x}_{2} + y_{c}^{+} \vec{y}_{2} + z_{c}^{+} \vec{z}\bigr).$

Avec $\vec{z} \wedge \vec{x}_{2} = \vec{y}_{2}$, $\vec{z} \wedge \vec{y}_{2} = -\vec{x}$ et $\vec{z} \wedge \vec{z} = \vec0$ :
$\frac{2}{V\vec + = -\Omega(t)y^{+}\vec x + \Omega(t)L\vec y}$

$M ,2/0 c 2 2$
$\square$

**Commentaire du correcteur.** Deux fautes classiques. D'abord dériver « composante par composante » $AM\vec +$ en oubliant que la base $(\vec{x}_{2},\vec{y}_{2},\vec{z}_{2})$ tourne : le résultat serait nul, ce qui est manifestement absurde. Ensuite oublier le terme en $y_{c}^{+}$ : la cote $z_{c}^{+}$ ne produit rien (elle est portée par l'axe

de rotation) mais $y_{c}^{+}$ produit bien une composante radiale de vitesse. Une copie qui écrit seulement
$V\vec = L\Omega\vec{y}_{2}$ « parce que $y_{c}^{+}$ est petit » perd le bénéfice de la question suivante, où ce terme survit.

**Question 2**

**Stratégie.** On dérive le champ de vitesse obtenu en Q1 dans le repère $(0)$, donc en dérivant aussi
les vecteurs de base : $\frac{d\vec x2}{dt}\vert_{0} = \Omega\vec{y}_{2}$ et $\frac{d\vec y2}{dt}\vert_{0} = -\Omega\vec{x}_{2}$.

**Rédaction.** En partant de $V\vec_{M}+_{,2/0} = \Omega(L\vec{y}_{2} - y_{c}^{+} \vec{x}_{2})$ :

$\vec\Gamma_{M}+_{,2/0} = \frac{dV_{M}+_{,2/0}}{dt}\vec \vert = \dot{\Omega}\bigl(L\vec{y}_{2} - y_{c}^{+}\vec{x}_{2}\bigr) + \Omega\bigl(L(-\Omega\vec{x}_{2}) - y_{c}^{+} (\Omega\vec{y}_{2})\bigr).$

$0$
En regroupant :

$\vec\Gamma_{M}+_{,2/0} \cdot \vec{x}_{2} = -L\Omega^{2} - y_{c}^{+} \dot{\Omega}, \vec\Gamma_{M}+_{,2/0} \cdot \vec{y}_{2} = L\dot{\Omega} - y_{c}^{+} \Omega^{2}, \vec\Gamma_{M}+_{,2/0} \cdot \vec{z}_{2} = 0$

$\square$

**Commentaire du correcteur.** On reconnaît la structure canonique : terme centripète en $-\Omega^{2}\times$
$($ distance à l'axe$)$ dirigé vers l'axe, terme tangentiel en $\dot{\Omega} \times ($ distance à l'axe$)$. Le signe « moins »
devant $L\Omega^{2}$ est le point de la question : l'accélération centripète est dirigée vers l'axe, donc selon
$-\vec{x}_{2}$. Une copie qui écrit $+L\Omega^{2}$ arrive à un $\Gamma_{M}+$ positif en Q3 et « sauve » les AN, mais le correcteur
voit le défaut de compréhension. Piège secondaire : la composante selon $\vec{z}_{2}$ est exactement nulle,
ce qui traduit qu'un mouvement plan de rotation n'accélère jamais un point selon l'axe — il faut
l'écrire explicitement, l'énoncé la demande.

**Question 3**

**Stratégie.** Le régime permanent signifie $\Omega = cte$, donc $\dot{\Omega} = 0$; il ne reste que le terme centripète.
**Rédaction.** L'axe de mesure est porté par $\vec{x}_{2}$ et $\Gamma_{M}+ = \vec\Gamma_{M}+_{,2/0} \cdot\vec{x}_{2} = -L\Omega^{2} -y_{c}^{+}\dot{\Omega}$. En régime
permanent $\dot{\Omega} = 0$ :
$\Gamma_{M}+ = -L\Omega^{2}(t)$

soit une accélération de module $L\Omega^{2}$ dirigée vers l'axe de rotation. $\square$

**Commentaire du correcteur.** Remarquable : en régime permanent l'excentration $y_{c}^{+}$ du capteur disparaît de la mesure. C'est précisément ce qui rend la calibration par centrifugeuse robuste :
seule compte la distance $L$ à l'axe selon $\vec{x}_{2}$, pas le positionnement latéral du capteur sur son plateau.
Le signaler d'une phrase est valorisé; une copie qui se contente du calcul sans commenter passe à
côté du sens physique de la question.

**Question 4**

$\Gamma$ **St** $=$ **ra** $1$ **t** $0$ **é** $0$ **g** $0$ **ie** m**.** $\cdot$ O $s_{-}n_{2}$ ientve $L$ rs $=$ e $1$ lamre.lation $\vert\Gamma_{M}+\vert = L\Omega^{2}$ et l'on fait l'AN sans calculatrice à partir de

$max$
**Rédaction.** $\vert\Gamma_{M}+\vert = L\Omega_{max}^{2} = \vert\Gamma_{m \frac{ax}{\surd}}\vert$ donne

$\Omega = \frac{\vert\Gamma_{max}\vert}{L}$
$\frac{max}{\surd}$

$\sqrt{10} -_{1}$
Application numérique : $\Omega_{max} = 1000/1 = 10 \simeq 31,6$ rad $\cdot$ s . En tours par minute, $N =$
$\frac{60}{2\pi} \Omega_{max} \simeq 9,55 \times 31,6$ :

$\Omega_{max} \simeq 31,6 rad \cdot s^{-1} \simeq 302 tr \cdot min^{-1}$

$\square$

**Commentaire du correcteur.** Contrôle de cohérence à faire systématiquement :
$\Gamma_{max} = 1000$ m $\cdot s^{-2} \simeq 102g$, conforme à l'exigence 1.1.1.0 qui annonce $0$ à $100g$. Le passage
brvaardoleu $\cdot$ us $i^{-}$ rll $s^{1}$ o,n $\rightarrow31$ fat$,6$ irt $\cdot$ megtain $3g^{-}0n^{1}2$ e,resdseturoltenetmserpéusultuvinlriesaéihepseuitèregeleleps:luqlseutefaallrcedts.eàurlaesqtue $6$ s $0$ t$/$ io $2$ n $\pi$ 1 $\simeq$ 3 — $9,5$ l $5$ e,s eetncnaodnre $2$ r $\pi$ p$/$ r $6$ o $0$ p.reLmesendteauux

**Question 5**

**Stratégie.** Intégration directe pour $J_{b}$ ; théorème de Huygens dégénéré (masse ponctuelle à
distance $L$) pour $J_{e}$ ; somme pour $J_{eq}$.
**Rédaction.** Pour le double-bras, l'énoncé impose

$J_{b} = 2\int_{0}^{L} \frac{m_{b}}{L}x^{2} dx = \frac{2m_{b}}{L} \bigl[\frac{x^{3}}{3}\bigr]_{0}^{L} = \frac{2}{3}m_{b}L^{2}.$

Les deux étuves équipées, assimilées à des masses ponctuelles $m_{e} + m_{c}$ situées à la distance $L$ de
l'axe, apportent $J_{e} = 2(m_{e} + m_{c})L^{2}$. En ajoutant l'inertie du rotor $J_{r}$, qui tourne à la même vitesse
(prise directe, sans réducteur) :

$J_{b} = \frac{2}{3}m_{b}L^{2}, J_{e} = 2(m_{e} + m_{c})L^{2}, J_{eq} = J_{r} + \frac{2}{3}m_{b}L^{2} + 2(m_{e} + m_{c})L^{2}$

$\square$

**Commentaire du correcteur.** Les deux facteurs $2$ (deux bras, deux étuves) sont les seules
occasions de se tromper. Vérification d'ordre de grandeur toujours bonne à mentionner : un bras
est équivalent, pour l'inertie, à un tiers de sa masse concentrée en bout ( $\frac{1}{3}m_{b}L^{2}$ par bras), une
masse ponctuelle valant $mL^{2}$. L'absence de réducteur est ici essentielle : le rapport de réduction
vaut $1$, donc $J_{r}$ s'ajoute sans être divisé par $k^{2}$. Une copie qui écrit $J_{r}/k^{2}$ par réflexe se trompe de
configuration.

**Question 6**

**Stratégie.** Le frottement fluide s'oppose toujours au mouvement : il suffit de comparer le sens
de $V\vec_{H}+_{,2/0}$ à celui de $\vec{y}_{2}$.

**Rédaction.** Pour $\Omega > 0$, $V\vec_{H}+_{,2}+_{/0} = \Omega\vec{z} \wedge L\vec{x}_{2} = L\Omega\vec{y}_{2}$ est dirigée selon $+\vec{y}_{2}$. La force de
traînée s'oppose au déplacement relatif du solide par rapport à l'air : elle est donc portée par $-\vec{y}_{2}$.
Or $F\vec_{a\rightarrow e}+ = \epsilon_{e} \frac{1}{2}\rho_{a}S_{e}C_{x,e}\Vert V\vec_{H}+_{,2}+_{/0}\Vert^{2}\vec{y}_{2}$ avec $\frac{1}{2}\rho_{a}S_{e}C_{x,e}\Vert V\vec \Vert^{2} > 0$; il faut donc

$\epsilon_{e} = -1$ pour $\Omega > 0$

$\square$

**Commentaire du correcteur.** Question à un point, mais elle conditionne tous les signes des
questions 8 à 11. La justification attendue tient en une ligne : « la traînée s'oppose à la vitesse, or
$V\vec_{H}+$ est selon $+\vec{y}_{2}$ ». Il ne faut pas se contenter de cocher la case du cahier réponse : l'énoncé demande
explicitement « justifier la réponse ». Noter aussi le rôle du couple $(\epsilon_{e},-\epsilon_{e})$ dans les définitions de
b $F\vec a_{a}s_{\rightarrow}e_{e}+$ touetrn $F\vec a_{a}n_{\rightarrow}$ t $e_{e}$,$-$ ce: lqeusiddeounxnéetbuiveens,ddeiuaxmcéoturaplleems ernéstisotpapnotssédees,msuêmbiessesenntsdaesutfoourcredseo $\vec{z}$ p.posées dans la

**Question 7**

**Stratégie.** Même formule qu'en Q1, avec $A\vec K = x\vec{x}_{2}$.

**Rédaction.**

$V\vec_{K,2/0} = V\vec_{A,2/0} + \Omega\vec_{2/0} \wedge A\vec K = \Omega\vec{z} \wedge x\vec{x}_{2},$ soit $V\vec_{K,2/0} = x\Omega\vec{y}_{2}$

Son module vaut $\Vert V\vec_{K,2/0}\Vert = x\vert\Omega\vert$, croissant linéairement le long du bras. $\square$

**Commentaire du correcteur.** La linéarité en $x$ est ce qui va rendre l'intégrale de la question
9 non triviale : la pression dynamique varie en $x^{2}$ et le bras de levier en $x$, d'où un intégrande en $x^{3}$.
Annoncer cette conséquence dès la question 7 montre que l'on anticipe la suite, ce qui est toujours
apprécié.

**Question 8**

**Stratégie.** Moment d'une force en un point : $M\vec_{A} = AH\vec + \wedge F\vec$, avec $\Vert V\vec_{H}+\Vert = L\Omega$.

**Rédaction.** Avec $\epsilon_{e} = -1$ (Q6) et $\Vert V\vec_{H}+_{,2}+_{/0}\Vert^{2} = L^{2}\Omega^{2}$ :

$F\vec_{a\rightarrow e}+ = -\frac{1}{2}\rho_{a}S_{e}C_{x,e}L^{2}\Omega^{2} \vec{y}_{2}, M\vec_{A,a\rightarrow e}+ = AH\vec + \wedge F\vec_{a\rightarrow e}+ = L\vec{x}_{2} \wedge \bigl(-\frac{1}{2}\rho_{a}S_{e}C_{x,e}L^{2}\Omega^{2}\vec{y}_{2}\bigr).$

Comme $\vec{x}_{2} \wedge \vec{y}_{2} = \vec{z}$ :
$M\vec_{A,a\rightarrow e}+ = - \frac{1}{2} \rho_{a} S_{e} C_{x,e} L^{3} \Omega^{2} \vec{z}$

$\square$

**Commentaire du correcteur.** Le moment est négatif selon $\vec{z}$ alors que $\Omega > 0$ : c'est bien un
couple résistant, cohérent avec Q6. Erreur fréquente : oublier d'élever $L\Omega$ au carré et écrire $L^{2}\Omega$ au
lieu de $L^{3}\Omega^{2}$ après le produit vectoriel. Un contrôle dimensionnel rapide lève le doute : $\rho_{a}S_{e}L^{3}\Omega^{2}$
s'exprime en kg $\cdot m^{-3}\cdot m^{2}\cdot m^{3}\cdot s^{-2} =$ kg $\cdot m^{2}\cdot s^{-2} =$ N $\cdot$ m. $\checkmark$

**Question 9**

**Stratégie.** On écrit le moment élémentaire du tronçon centré en $K$, puis on intègre sur $x \in [0,L]$.
L'intégrande est en $x^{3}$.
**Rédaction.** Avec $\epsilon_{e} = -1$ et $\Vert V\vec_{K,2}+_{/0}\Vert^{2} = x^{2}\Omega^{2}$ :

$d\vec F_{a\rightarrow2}+ = -\frac{1}{2}\rho_{a}C_{x,b}H_{b} x^{2}\Omega^{2} dx \vec{y}_{2}, d\vec M_{A,a\rightarrow2}+ = x\vec{x}_{2} \wedge d\vec F_{a\rightarrow2}+$

$\vec \frac{1}{2} 2 3$
$\frac{dM_{A,a\rightarrow2}+ = - \rho_{a} H_{b} C_{x,b} \Omega x dx \vec z}{L}$

Par intégration sur toute la longueur du bras, $\int_{0} x^{3}dx = \frac{L^{4}}{4}$ :

$M\vec_{A,a\rightarrow2}+ = - \frac{1}{8} \rho_{a} H_{b} C_{x,b} \Omega^{2} L^{4} \vec{z}$

$\square$

**Commentaire du correcteur.** Le facteur $1/8$ (et non $1/2$ ni $1/4$) vient du produit $\frac{1}{2} \times \frac{1}{4}$. C'est
le calcul le plus « piégeux » de la partie I, et il n'est pas rare de voir des copies intégrer $x^{2}$ au lieu
de $x^{3}$ en oubliant le bras de levier. Autre remarque de fond : le résultat est proportionnel à $L^{4}$, alors
que la traînée des étuves ne l'est qu'en $L^{3}$ ; à grande envergure, c'est donc le bras lui-même qui finit
par dominer les pertes aérodynamiques.

**Question 10**

**Stratégie.** Par symétrie, les deux bras et les deux étuves contribuent identiquement : il suffit de
doubler chacun des deux résultats précédents.
**Rédaction.** Pour le bras $(2^{-})$ et l'étuve $(e^{-})$, la force change de signe ($-\epsilon_{e}$) et le bras de levier
aussi ($-L\vec{x}_{2}$) : le produit vectoriel redonne exactement le même moment. Le couple aérodynamique
total porté par $\vec{z}$ vaut donc

$C_{aero} = 2 \times \bigl(-\frac{1}{2}\rho_{a}S_{e}C_{x,e}L^{3}\Omega^{2}\bigr) + 2 \times \bigl(-\frac{1}{8}\rho_{a}H_{b}C_{x,b}L^{4}\Omega^{2}\bigr)$

$C_{aero} = -\rho_{a} \Omega^{2} L^{3} \bigl(S_{e} C_{x,e} + \frac{C_{x,b} H_{b} L}{4}\bigr)$

$\square$

**Commentaire du correcteur.** Le point délicat est de justifier que les deux côtés s'ajoutent au
lieu de se compenser : c'est un couple, pas une résultante. Une copie qui conclut $C_{aero} = 0$ « par
symétrie » commet un contresens majeur (la résultante des forces de traînée est effectivement nulle,
mais leur moment ne l'est pas). Vérifier aussi que $C_{aero} < 0$ pour $\Omega > 0$, et que $C_{aero} \propto \Omega^{2}$ : c'est
la signature du frottement fluide quadratique, à l'origine de la non-linéarité de la question suivante.

**Question 11**

**Stratégie.** Théorème du moment dynamique appliqué à l'ensemble tournant, en projection sur
$\vec{z}$ : $J_{eq}\dot{\Omega} = \sum$ moments $\cdot \vec{z}$.

**Rédaction.** L'ensemble tournant $\{$ rotor $+$ bras $+$ étuves $+$ chargement $\}$ est en rotation d'axe
fixe $(A,\vec{z})$, d'inertie équivalente $J_{eq}$. Les seuls moments selon $\vec{z}$ sont le couple moteur $C_{m}$ et le couple
aérodynamique $C_{aero}$ (la liaison pivot est supposée parfaite, la pesanteur a un moment nul selon $\vec{z}$) :

$J_{eq} \dot{\Omega} = C_{m} - \rho_{a}\Omega^{2}L^{3} \bigl(S_{e}C_{x,e} + \frac{C_{x,b}H_{b}L}{4}\bigr),$

soit, sous la forme demandée $\dot{\Omega} + A\Omega^{2} = B$ :

$A = \frac{\rho_{a} L}{J_{eq}}^{3} \bigl(S_{e} C_{x,e} + \frac{C_{x,b} H_{b} L}{4}\bigr), B = \frac{C_{m}}{J_{eq}}$

L'équation **n'est pas linéaire** : le terme $A\Omega^{2}$ est quadratique en l'inconnue $\Omega$, ce qui interdit
d'invoquer le principe de superposition ou une résolution par transformée de Laplace. $\square$

**Commentaire du correcteur.** Question à double détente : le calcul est facile, mais la sousquestion « l'équation est-elle linéaire? » vaut autant. La réponse doit être argumentée par la présence
de $\Omega^{2}$, et non par « il y a des frottements ». Conséquence pratique à signaler : c'est pour cela que
l'énoncé fournit un tableau de simulation (annexe D) au lieu d'une fonction de transfert — on ne
peut pas identifier ici de constante de temps du premier ordre.

**Question 12**

**Stratégie.** On injecte $\Omega = \alpha tanh(\beta t)$ dans l'équation et l'on identifie, en utilisant $tanh^{\prime} =$
$1/cosh^{2} = 1 - tanh^{2}$.

**Rédaction.** Avec $\Omega(t) = \alpha tanh(\beta t)$ :

$\dot{\Omega} = \frac{\alpha\beta}{cosh^{2}(\beta t)} = \alpha\beta \bigl(1 - tanh^{2}(\beta t)\bigr) = \alpha\beta - \frac{\beta}{\alpha} \Omega^{2},$

car $cosh^{2} -sinh^{2} = 1$ entraîne $1/cosh^{2} = 1 - tanh^{2}$. En reportant dans $\dot{\Omega} + A\Omega^{2} = B$ :

$\alpha\beta + \bigl(A - \frac{\beta}{\alpha}\bigr)\Omega^{2} = B$ pour tout $t.$

L'identification, valable quel que soit $t$ donc quel que soit $\Omega$, impose $\beta/\alpha = A$ et $\alpha\beta = B$. On en
tire $\alpha^{2}A = B$ puis :

$\sqrt{AB}\surd \surd$
$\alpha = \frac{B}{A}, \beta = , t_{\rightarrow}li_{+}m_{\infty}\Omega(t) = \alpha = \frac{B}{A} = \Omega_{\infty}$

$\square$

**Commentaire du correcteur.** Le passage $1/cosh^{2} = 1 - tanh^{2}$ est offert par l'énoncé sous la
forme $cosh^{2} -sinh^{2}$ : ne pas l'utiliser conduit à une impasse calculatoire. Vérification physique
$\frac{= 1}{B/A} 2$
gratuite : $\Omega_{\infty} = \surd$ annule $\dot{\Omega}$ dans $\dot{\Omega} + A\Omega = B$, c'est-à-dire correspond à l'équilibre couple
moteur $=$ couple aérodynamique. Le tracé ci-dessous illustre l'allure : montée initiale à pente $\alpha\beta =$
$B = C_{m}/J_{eq}$ (le fluide n'agit pas encore), puis saturation asymptotique.

$40$

) $30$
$-1$
$\cdot$ s
da $20$
r(
$\Omega Cm = 475$ **N** $\cdot$ **m**
$10$
$C_{m} = 250$ **N** $\cdot$ **m**
$\Omega_{max} = 31,6$
$0$
$0 20 40 60 80 100 120$
$t$ (s)

**Question 13**

**Stratégie.** On traduit les deux exigences en contraintes chiffrées sur $C_{m}$ à l'aide du tableau 1
de l'annexe D, puis on filtre le catalogue moteur (annexe E) sur le couple et sur la vitesse limite.
**Rédaction.** Critères de choix.
— Exigence 1.1.1.0 (gamme d'accélération $0$ à $100g$) : la centrifugeuse doit pouvoir atteindre en
régime permanent $\Omega_{max} \simeq 31,6$ rad $\cdot s^{-1}$, soit $302$ tr $\cdot$ mi $n^{-1}$. Il faut donc $\Omega_{\infty} \geq 31,6$ rad $\cdot s^{-1}$.
— Exigence 1.4.3.1 (95 % de la vitesse maximale en moins de $50$ s) : $t_{95\%} \leq 50$ s.
— Le moteur est monté en prise directe : sa vitesse est celle du bras et son couple est celui appliqué
au bras, sans réduction. Il faut donc que le couple utile soit disponible à $302$ tr $\cdot$ mi $n^{-1}$, c'est-à-dire
$N_{lim} \geq 302$ tr $\cdot$ mi $n^{-1}$.
— La centrifugeuse fonctionne $10$ à $12$ h par jour à vitesse élevée : le couple doit être tenu en continu,
donc c'est le couple $C_{S1}$ (et $N_{lim,S1}$) qu'il faut comparer, et non $C_{S6}$ qui n'est disponible que
$40\%$ du temps sur un cycle de $60$ s.
Lecture du tableau de simulation. On cherche le plus petit couple satisfaisant simultanément les
deux premières conditions :

$-1$
$\frac{C_{m} (N\cdot m) \Omega_{\infty} (rad\cdot s ) t_{95\%} (s) Verdict}{425 31,31 52,42 \Omega_{\infty} < 31,6 et t_{95\%} > 50 : refusé}$

$450 32,22 50,94 \Omega_{\infty}$ suffisant mais $t_{95\%} > 50$ s : refusé
$475 33,10 49,58$ **les deux exigences sont satisfaites**
$500 33,96 48,32$ accepté (marge supplémentaire)

Le couple moteur minimal est donc $C_{m}^{min} = 475$ N $\cdot$ m, à fournir jusqu'à $302$ tr $\cdot$ mi $n^{-1}$. On filtre
alors le catalogue :

$\frac{Référence C_{S1} (N\cdot m) C_{S6} (N\cdot m) N_{lim,S1} N_{lim,S6} Retenu}{TKH 295-100-26 510 748 186 130 non (N_{lim,S1} < 302)}$

TKH 295-150-13 $790 1140 405 345$ **oui**
TKH 295-150-26 $790 1140 178 138$ non
TKH 365-100-10 $1000 1460 510 390$ **oui**
TKH 365-100-20 $1000 1470 240 195$ non
TKH 365-150-15 $1570 2275 330 255$ **oui**
TKH 445-100-12 $1550 2270 405 315$ **oui**
TKH 445-100-25 $1550 2270 190 145$ non
TKH 445-150-19 $2400 3516 260 200$ non

$C_{m} \geq 475 N \cdot m$ à $302 tr \cdot min^{-1} =\Rightarrow$ TKH 295-150-13$,$ 365-100-10$,$ 365-150-15$,$ 445-100-12

Parmi ces quatre, le TKH 295-150-13 est le plus petit et le moins cher : c'est le choix naturel. $\square$

**Commentaire du correcteur.** C'est la question de synthèse de la partie, et le piège est double.
Premier piège : ne retenir que le critère de couple. Cinq des neuf moteurs ont un $C_{S1}$ largement
suffisant mais chutent en couple bien avant $302$ tr $\cdot$ mi $n^{-1}$ — la colonne $N_{lim}$ est là pour cela, et une
copie qui l'ignore propose des moteurs inutilisables. Second piège : confondre $95\%$ de $\Omega_{\infty}$ (colonne
$t_{95\%}$ du tableau) avec $95\%$ de $\Omega_{max}$ ; comme $\Omega_{\infty} > \Omega_{max}$ pour les couples retenus, le critère lu dans le
tableau est plus sévère que l'exigence réelle, ce qui va dans le sens de la sécurité — le signaler est un
plus. Enfin, choisir $C_{S6}$ plutôt que $C_{S1}$ n'est défendable que si l'on argumente sur un fonctionnement
intermittent, ce que l'exigence 1.4.1 (« $10$ h par jour ») contredit.
## Partie II — Validation de l'exigence de sécurité

**Question 14**

**Stratégie.** Barycentre de deux masses ponctuelles : $OG\vec_{m} = \frac{\sum m_{i}O\vec M_{i}}{\sum mi}$, projeté dans $(\vec{x}_{2},\vec{y}_{2},\vec{z})$.

**Rédaction.** Avec $OM\vec + = L\vec{x}_{2} + y_{c}^{+}\vec{y}_{2} + (H + z_{c}^{+})\vec{z}$ et $OM\vec - = -L\vec{x}_{2} + y_{c}^{-}\vec{y}_{2} + (H + z_{c}^{-})\vec{z}$ :

$+ \vec + - \vec -$
$OG\vec_{m} = \frac{m_{c} OM + m_{c} OM}{m^{+} + m^{-}},$

$c c$
d'où, composante par composante,

$+ - + + - - + + - -$
$x_{G} = \frac{(m_{c} - m_{c} )L}{m^{+} + m^{-}}, y_{G} = \frac{m_{c} y_{c} + m_{c} y_{c}}{m^{+} + m^{-}}, z_{G} = H + \frac{m_{c} z_{c} + m_{c} z_{c}}{m^{+} + m^{-}}$

$c c c c c c$

$\square$

**Commentaire du correcteur.** Le seul vrai piège est le $-L$ pour le bras $(2^{-})$ : c'est lui qui fait
apparaître la différence $m_{c}^{+} - m_{c}^{-}$, autrement dit le déséquilibre que toute la sous-partie cherche à
détecter. Piège secondaire : oublier le décalage $H$ dans $z_{G}$, car l'énoncé demande les coordonnées
dans le repère d'origine $O$ (au sol) et non $A$ (au niveau du bras). Remarquer que $x_{G} = 0$ si et
seulement si $m_{c}^{+} = m_{c}^{-}$ donne d'emblée le sens physique de la procédure de détection.

**Question 15**

de l **S** ib **t** e **r** r **a** t **t** é **é** l **g** a **i** is **e** s**.** éOlinbraeppplairqulae lliaaidsuoanliatnén«umleolbailciotémspbolosaqnutéeesdu $\leftrightarrow$ aleeffdourttsotrrsaenusrm. issibles » : chaque degré

**Rédaction.**
— Ponctuelle de normale $(P_{1},\vec{z})$ : seule la composante normale de la résultante est transmise, aucun
moment.
— Rotule de centre $P_{2}$ : les trois composantes de résultante sont transmises, aucun moment.
— Sphère-cylindre (linéaire annulaire) d'axe $(P_{3},\vec{y})$ : la translation selon $\vec{y}$ et les trois rotations sont
libres, donc résultante contenue dans le plan $(\vec{x},\vec{z})$ et moment nul.

$\Bigl\{\mathcal{T}_{P1 (0)\rightarrow(1)}\Bigr\} = \left\{ 00 00\right\} \Bigl\{\mathcal{T}_{P2 (0)\rightarrow(1)}\Bigr\} = \left\{XY_{P2}^{P2} 00\right\} \Bigl\{\mathcal{T}_{P3 (0)\rightarrow(1)}\Bigr\} = \left\{X0^{P3} 00\right\}$

$\left\{Z_{P1} 0\right\}_{P1,\mathcal{B}} \left\{Z_{P2} 0\right\}_{P2,\mathcal{B}} \left\{Z_{P3} 0\right\}_{P3,\mathcal{B}}$

$\square$

**Commentaire du correcteur.** Compter les inconnues : $1 + 3 + 2 = 6$, exactement le nombre
d'équations du principe fondamental de la statique dans l'espace. La combinaison ponctuelle $+$ rotule
$+$ linéaire annulaire est le montage isostatique classique d'un solide sur trois appuis — le signaler
prouve que l'on a compris pourquoi le constructeur l'a choisie (pas d'effort d'hyperstatisme lié aux
défauts de planéité du sol, et donc une mesure d'effort propre au pied $P_{1}$). Erreur classique : donner
à la sphère-cylindre une composante nulle selon $\vec{x}$ au lieu de $\vec{y}$ ; l'axe de la liaison est la direction
libre.

**Question 16**

**Stratégie.** Le seul isolement qui ne fasse apparaître que les six inconnues cherchées est celui de
tout ce qui repose sur les pieds.
**Rédaction.** On isole l'ensemble $E = \{$ châssis $(1) +$ double-bras $(2) +$ étuves $+$ chargements $m_{c}^{+}$
et $m_{c}^{-}\}$, c'est-à-dire toute la centrifugeuse à l'exception du sol $(0)$. Les actions extérieures à $E$ sont
la pesanteur et les trois actions de liaison en $P_{1}$, $P_{2}$, $P_{3}$. L'étude étant menée en statique (rotation
très lente), on applique le **principe fondamental de la statique** à $E$, c'est-à-dire le théorème de
la résultante statique (3 équations scalaires) et le théorème du moment statique en un point bien
choisi, par exemple $O$ (3 équations scalaires).

Isolement : $E = \{1 + 2 +$ chargements $\},$ PFS : $\bigl\{\mathcal{T}_{E\rightarrow E}\bigr\} = \{0\}$ (6 équations, 6 inconnues)

$\square$

**Commentaire du correcteur.** Deux exigences de rédaction que les correcteurs sanctionnent
lourdement quand elles manquent : nommer l'isolement (et pas seulement « on isole le système
») et préciser le point de réduction du théorème du moment. Isoler seulement le châssis $(1)$ ferait
apparaître en plus les six inconnues de la liaison pivot avec $(2)$ : le système ne serait plus résoluble à
lui seul. Enfin, il faut justifier d'un mot que la statique est licite : l'énoncé le fait pour nous (« très
faible vitesse de rotation »), mais le reprendre coûte une ligne et sécurise le point.

**Question 17**

**Stratégie.** Dans le cas $y_{c}^{\pm} = 0$, il ne reste que le terme en $cos\theta$ : la mesure oscille sinusoïdalement
à la fréquence de rotati $o_{+}$ n, d' $a_{-}$ mplitude $\vert A_{P1}\vert$.

**Rédaction.** Avec $y_{c} = y_{c} = 0$, $B_{P1} = 0$ et
$0 + -$
$Z_{P1}(\theta) = Z_{P1} + A_{P1} cos\theta, A_{P1} = \frac{2L(m_{c} - m_{c} )g}{3R_{P}}.$

Lva'éuctart au chargement symétrique est $\Delta m = \vert m_{c}^{+} - m_{c}^{-}\vert$, donc l'amplitude de l'oscillation mesurée

$\Delta F = \vert A_{P1}\vert = \frac{2L\Delta mg}{3R_{P}}$

Application numérique avec $L = 1$ m, $\Delta m = 0,05$ kg, $g \simeq 9,81$ m $\cdot s^{-2}$ et $R_{P} = 0,5$ m :

$\Delta F = \frac{2 \times 1 \times 0,05 \times 9,81}{3 \times 0,5} = \frac{0,981}{1,5} =\Rightarrow \Delta F \simeq 0,65 N$

soit une variation crête-à-crête de $2\Delta F \simeq 1,3$ N sur un tour. $\square$

**Commentaire du correcteur.** La question est courte mais elle est le cœur de l'exigence 1.3.2.1
(« détecter un défaut de symétrie de $0,05$ kg »). Deux précautions. D'une part, préciser ce que l'on
appelle « amplitude » : la moitié de l'écart crête-à-crête ici, et le dire explicitement évite toute
ambiguïté avec le correcteur. D'autre part, ne pas oublier que la mesure est dynamique au sens
du signal : c'est la modulation à la fréquence de rotation qui porte l'information, et non la valeur
moyenne $Z_{P1}^{0}$ — c'est d'ailleurs ce qui rend la détection possible malgré une charge statique $7500$
fois plus grande, comme le montre la question suivante.

**Question 18**

**Stratégie.** Ordre de grandeur : le chargement est négligeable, la centrifugeuse répartit son poids
également sur trois pieds équirépartis.
**Rédaction.** Si $m_{c}^{+},m_{c}^{-} \ll M_{tot}$, alors $Z_{P1}^{0} \simeq \frac{M_{tot} g}{3}$ et l'oscillation est négligeable devant cette

valeur moyenne :

$F_{max} \simeq \frac{M_{tot} g}{3}$ A.N. : $F_{max} \simeq \frac{1500 \times 9,81}{3} = 500 \times 9,81$

$F_{max} \simeq 4,9 \times 10^{3} N \simeq 5 kN$

$\square$

**Commentaire du correcteur.** La question demande un ordre de grandeur : la répartition en
trois parts égales suppose implicitement que le centre de gravité de l'ensemble est sur l'axe et que les
trois pieds sont équirépartis, ce que l'énoncé garantit. Il faut le dire. Mettre en regard $F_{max} \simeq 4900$ N
et $\Delta F \simeq 0,65$ N donne le vrai enjeu technologique : on demande au capteur de détecter une variation
de $1,3 \times 10^{-4}$ de sa pleine échelle, soit environ $0,013\%$ — c'est exactement l'argument à réutiliser
en Q19.

**Question 19**

**Stratégie.** Deux contraintes opposées : la charge maximale doit dépasser $F_{max}$ (sécurité), mais
elle doit être la plus faible possible pour maximiser la résolution relative.
**Rédaction.** Il faut Charge max $\geq F_{max} \simeq 4,9$ kN, ce qui élimine FSH04169 ( $2235$ N) et
FSH04171 ( $4450$ N). Parmi les trois restants :

Référence Charge max (N) Flèche (mm) $f_{0}$ (Hz) Analyse
FSH04169 $2235 2,5 \cdot 10^{-2} 3000$ insuffisant ( $< 4900$ N)
FSH04171 $4450 5,0 \cdot 10^{-2} 3000$ insuffisant ( $< 4900$ N)
**FSH04173** $8900 2,5 \cdot 10^{-2} 6300$ **retenu**
FSH04175 $22250 5,0 \cdot 10^{-2} 7000$ possible, résolution relative dégradée
FSH04177 $44500 1,0 \cdot 10^{-1} 7000$ très surdimensionné

Référence retenue : FSH04173 (8900 N)

Justification : c'est la plus petite étendue de mesure compatible avec la charge statique $F_{max} \simeq 4,9$ kN
(coefficient de sécurité $\simeq 1,8$), donc celle qui offre la meilleure résolution relative sur la variation
$\Delta F \simeq 0,65$ N à détecter, soit $\Delta F/$ pleine échelle $\simeq 7,3 \times 10^{-5}$. Elle présente en outre la plus faible
flèche sous charge ( $2,5\times10^{-2}$ mm, donc une grande raideur, ce qui ne perturbe pas l'appui isostatique)
et une fréquence propre élevée ( $6300$ Hz, très au-dessus des $\simeq 5$ Hz de la rotation lente de la
procédure). $\square$

**Commentaire du correcteur.** Le raisonnement attendu n'est pas « le plus gros capteur possible » mais « le plus petit capteur admissible » : c'est un réflexe de métrologie que le sujet teste
explicitement. Trois arguments valorisés : charge admissible, résolution relative, raideur. Il est honnête d'ajouter que $7,3 \times 10^{-5}$ de la pleine échelle reste très exigeant pour une jauge de contrainte
usuelle (classe $0,1\%$) : la détection n'est possible que parce que le signal utile est périodique et $\surd$ peut
être extrait par moyennage synchrone sur plusieurs tours, ce qui abaisse le bruit d'un facteur $N$.
Signaler cette limite est plus payant que de l'ignorer.

**Question 20**

**Stratégie.** Comparer les rôles mécaniques des deux roulements sur le schéma d'architecture, et
se rappeler qu'à encombrement axial égal, un plus grand diamètre signifie plus de billes.
**Rédaction.** Sur la figure 13, le roulement $A$ est le plus proche du bras : c'est lui qui reprend
l'essentiel de la charge axiale $-P_{m}\vec{z}_{2}$ (poids de l'ensemble mobile) et, en cas de déséquilibre résiduel,
le moment de basculement. Trois justifications convergent :
1. Capacité de charge : à largeur identique ( $B = 20$ mm pour les deux), un diamètre plus grand
permet de loger davantage de billes, d'où une charge dynamique de base plus élevée ( $C_{A} = 36,1$ kN
contre $C_{B} = 26,5$ kN) — nécessaire puisque $A$ est le plus chargé ( $F_{A} = 18000$ N contre $F_{B} =$
$3000$ N).
2. Rigidité au basculement : les points de contact sont répartis sur un cercle de plus grand rayon, ce
qui augmente le moment que le roulement peut équilibrer et réduit le défaut angulaire du bras
— directement lié à l'exigence de précision $10$ ppm.
3. Montage : l'arbre est étagé, de diamètre décroissant vers le bas; on peut ainsi enfiler successivement les deux roulements par le bas sans détériorer les portées.
$A$ plus grand $\Rightarrow$ capacité de charge et rigidité au basculement accrues, et montage possible sur arbre étagé
$\square$

**Commentaire du correcteur.** La justification purement « capacité de charge » suffit pour
l'essentiel des points, mais l'argument de rigidité angulaire est celui qui relie la question au fil
directeur du sujet (précision de $10$ ppm $\Leftrightarrow \psi \leq 4,5$ mrad, cf. Q42). Une copie qui répond « pour que
ça tienne mieux » sans chiffrer avec $C_{A}$ et $C_{B}$ perd la moitié des points : les données du tableau de
l'annexe I sont là pour être citées.

**Question 21**

**Stratégie.** Il faut savoir de quel côté chaque roulement « pousse » : dans un montage en O
(dos à dos) les lignes de pression divergent vers l'extérieur, dans un montage en X (face à face)
elles convergent entre les roulements. La précharge s'obtient en imposant à chaque roulement le
déplacement relatif qui comprime ses billes.
**Rédaction.** Les deux géométries sont représentées ci-dessous (lignes de pression en pointillés
rouges).

**Montage en O** (dos à dos) **Montage en X** (face à face)

lignes divergentes lignes convergentes

axe axe

rapprocher les bagues intérieures rapprocher les bagues extérieures

Le raisonnement se mène roulement par roulement. En montage en O, la bague extérieure du
roulement de gauche pousse la bille vers l'extérieur gauche : pour comprimer, il faut rapprocher la
bague intérieure gauche de la bague intérieure droite — ce qui est équivalent à éloigner les bagues
extérieures. En montage en X, les rôles sont inversés. D'où le tableau (la colonne « bagues serrées »
désigne les bagues sur lesquelles on agit) :

Montage Bagues serrées Rapprocher Rapprocher Éloigner Éloigner
bagues int. bagues ext. bagues int. bagues ext.
O Intérieures $\boxtimes$
O Extérieures $\boxtimes$
X Intérieures $\boxtimes$
X Extérieures $\boxtimes$

O : rapprocher les bagues intérieures $\equiv$ éloigner les extérieures $;$ X : rapprocher les bagues extérieures $\equiv$ éloigner les intérieures
$\square$

**Commentaire du correcteur.** C'est la question de pure connaissance technologique du sujet :
on ne la retrouve pas par le calcul, il faut avoir mémorisé (ou savoir reconstruire par un schéma
de lignes de pression, comme ci-dessus) le sens de la précharge. La méthode infaillible en épreuve :
dessiner une bille avec sa normale de contact, repérer dans quel sens la bague extérieure pousse
la bille, et en déduire le déplacement relatif qui comprime. Deux erreurs classiques : croire que «
rapprocher » convient toujours (c'est vrai pour les intérieures en O, faux en X), et cocher deux cases
par ligne — les deux formulations « rapprocher A » et « éloigner B » décrivent le même déplacement
relatif, mais l'énoncé ne demande qu'une action, celle qui s'exerce sur les bagues désignées.

**Question 22**

**Stratégie.** On croise l'information donnée (les bagues extérieures sont serrées dans le bâti) avec
la solution de précharge décrite en annexe H (une cale insérée entre la bague extérieure de $B$ et le
bâti).
**Rédaction.** L'annexe H montre que la précharge est réalisée en glissant une cale d'épaisseur $p$
entre la bague extérieure du roulement $B$ (le plus bas) et son épaulement dans le bâti : cette cale
remonte la bague extérieure de $B$, donc **rapproche les deux bagues extérieures**. D'après le
tableau de la question 21, c'est la manière de précharger un **montage en X**.

Montage en X (face à face)

Justification complémentaire : les bagues extérieures étant celles sur lesquelles on agit, le montage
en X permet un réglage par simple cale d'épaisseur intercalée sous l'un des roulements, solution la
plus simple à mettre en œuvre et à ajuster à l'assemblage. Avec un montage en O, il faudrait au
contraire écarter les bagues extérieures, ce qu'une cale posée entre la bague et son épaulement ne
permet pas de faire; il faudrait alors régler la précharge côté bagues intérieures, incompatible avec
le choix retenu. $\square$

**Commentaire du correcteur.** La question exige de relier deux informations situées à des pages
différentes du sujet (le texte de la partie II et la figure 14 de l'annexe H) : c'est typiquement ce que
sanctionne une lecture trop rapide. On peut noter, à titre de nuance, que le montage en O aurait été
préférable pour la rigidité au basculement (lignes de pression divergentes, donc appui virtuel plus
large); ici cet argument tombe puisque l'énoncé précise qu'en fonctionnement équilibré la liaison ne
voit aucun effort radial, et que le choix est donc uniquement guidé par la facilité de montage. Le
dire montre que l'on maîtrise le critère habituel et la raison pour laquelle il est écarté ici.

**Question 23**

**Stratégie.** Deux équations : une équation de compatibilité géométrique (la cale est absorbée
par les deux écrasements) et une équation d'équilibre de l'arbre (aucun effort extérieur pendant la
précharge).
**Rédaction.** Géométrie. L'arbre étant infiniment rigide, l'insertion de la cale d'épaisseur $p$ se
traduit par un rapprochement total $p$ des deux appuis, réparti entre les deux roulements :

$\delta_{A}^{0} + \delta_{B}^{0} = p$

Équilibre. L'arbre isolé n'est soumis qu'aux deux actions axiales des roulements, de sens opposés (l'un
pousse vers le haut, l'autre vers le bas). La projection sur $\vec{z}$ du théorème de la résultante statique
donne
$0 0 \bigl( 0\bigr)$
$\frac{F_{A} = F_{B} = F}{0}$

Résolution. Avec $\delta_{A}^{0} = F^{0}/k_{A}$ et $\delta_{B}^{0} = F /k_{B}$ :

$p = F^{0} \bigl(\frac{1}{k_{A}} + \frac{1}{k_{B}}\bigr) = \frac{F^{0}}{k_{eq}} =\Rightarrow F_{A}^{0} = F_{B}^{0} = k_{eq} p$

$\square$

**Commentaire du correcteur.** C'est le schéma classique « deux ressorts en série précontraints
» : même effort, déformations qui s'ajoutent, d'où une raideur équivalente $k_{eq}$ définie par $1/k_{eq} =$
$1/k_{A} + 1/k_{B}$ comme l'énoncé le rappelle. Le piège symétrique consiste à traiter les ressorts comme
s'ils étaient en parallèle ( $k_{eq} = k_{A} + k_{B}$) : le résultat serait $F^{0} = (k_{A} + k_{B})p$, dimensionnellement
tcroèrsrescotumplaei)s, plahycasilqeune'menegnetnfdaruexa. uUcnuenevéprrifiécchaatirogne,imetm $k$ édi $\rightarrow$ ate $0$ lèlevetrlaedduoiuttbeie:ns.i $k_{B} \rightarrow 0$ (roulement $B$
$eq$

**Question 24**

**Stratégie.** On superpose le déplacement $\delta$ dû à la charge extérieure sur l'état préchargé, puis
on réécrit l'équilibre de l'arbre avec $P_{m}$.
**Rédaction.** L'énoncé indique que le déplacement $\delta$ comprime davantage $A$ et décharge $B$ :

$\delta_{A} = \delta_{A}^{0} + \delta, \delta_{B} = \delta_{B}^{0} - \delta$

L'équilibre axial de l'arbre soumis à $-P_{m}\vec{z}_{2}$, à $F_{A}$ et à $F_{B}$ (de sens opposés) s'écrit

$P_{m} = F_{A} - F_{B}$

En reportant $F_{A} = k_{A}\delta_{A} = F^{0} + k_{A}\delta$ et $F_{B} = k_{B}\delta_{B} = F^{0} - k_{B}\delta$ :

$P_{m} = (k_{A} + k_{B})\delta =\Rightarrow \delta = \frac{P_{m}}{k_{A} + k_{B}}.$

Or $\frac{k_{A}}{k_{A} + k_{B}} = \frac{k_{eq}}{k_{B}}$ et $\frac{k_{B}}{k_{A} + k_{B}} = \frac{k_{eq}}{k_{A}}$ (conséquence directe de $k_{eq} = \frac{k_{A}k_{B}}{k_{A}+k_{B}}$), d'où

$F_{A} = k_{eq} p + \frac{k_{eq}}{k_{B}} P_{m}, F_{B} = k_{eq} p - \frac{k_{eq}}{k_{A}} P_{m}$

$\square$

**Commentaire du correcteur.** L'énoncé impose la forme du résultat (« en fonction de $p$, $P_{m}$,
$k_{eq}$ et $k_{eq}/k_{B}$ ») : c'est un indice fort qu'il faut faire apparaître les rapports $k_{eq}/k_{B}$ et $k_{eq}/k_{A}$, et
non $k_{A}/(k_{A} +k_{B})$. Savoir passer d'une écriture à l'autre en une ligne fait gagner du temps. Le point
de physique à retenir : la précharge fait que $A$ ne prend pas toute la charge $P_{m}$, mais seulement la
fraction $k_{eq}/k_{B} < 1$; c'est le principe même de la précharge, qui augmente la rigidité globale au prix
d'un effort permanent supplémentaire dans les deux roulements.

**Question 25**

**Stratégie.** Inverser l'expression de $F_{B}$ obtenue en Q24.
**Rédaction.** On impose $F_{B} = F_{B}^{min}$ :

$min min$
$k_{eq} p - \frac{k_{eq}}{k_{A}} P_{m} = F_{B} =\Rightarrow p = \frac{F_{B}}{k_{eq}} + \frac{P_{m}}{k_{A}}$

$\square$

**Commentaire du correcteur.** Résultat lisible : la cale doit compenser d'une part la précharge
minimale voulue ( $F_{B}^{min}/k_{eq}$), d'autre part le délestage provoqué par la charge extérieure ( $P_{m}/k_{A}$).
Vérification de cohérence à faire : $p$ croît avec $P_{m}$, ce qui est physiquement attendu — plus la charge
est forte, plus il faut serrer pour que $B$ ne se retrouve pas en jeu. Le piège arithmétique est de diviser
$P_{m}$ par $k_{eq}$ au lieu de $k_{A}$ ; la relation $k_{eq}/k_{A}$ de la question précédente doit être maniée dans le bon
sens.

**Question 26**

**Stratégie.** Durée de vie nominale d'un roulement à billes : $L_{10} = (C/P_{eq})^{3}$ en millions de tours,
avec ici $P_{eq} = 0,33F_{axiale}$ fourni par l'énoncé.
**Rédaction.** Dans le cas $F_{B} = F_{B}^{min}$, l'équilibre $P_{m} = F_{A} - F_{B}$ donne $F_{A} = F_{B}^{min} + P_{m}$. Avec
l'exposant $3$ des roulements à billes :

$L_{A} = \Bigl(\frac{C_{A}}{0,33\bigl(F^{min} + P \bigr)}_{B m}\Bigr)^{3} , L_{B} = \bigl(\frac{C_{B}}{0,33F^{min}}_{B}\bigr)^{3}$ (millions de tours)

$\square$

**Commentaire du correcteur.** Deux points de cours à ne pas confondre : l'exposant vaut $3$ pour
les roulements à billes et $10/3$ pour les roulements à rouleaux — ici l'annexe I précise « roulements
à billes à contact oblique », donc $3$. Second point : $C$ est la charge dynamique de base, $C_{0}$ la charge
statique de base; utiliser $C_{0} = 103$ kN au lieu de $C_{A} = 36,1$ kN triplerait la durée de vie et fausserait
toute la fin de la partie. Enfin, il faut penser à réinjecter $F_{A} = F_{B}^{min} + P_{m}$ : l'énoncé demande une
expression en fonction de $F_{B}^{min}$ et $P_{m}$, pas en fonction de $F_{A}$.

**Question 27**

**Stratégie.** Application numérique sans calculatrice : on simplifie les rapports avant d'élever au
cube.

**Rédaction.** Données : $C_{A} = 36,1$ kN $= 36100$ N, $C_{B} = 26,5$ kN $= 26500$ N, $F_{A} = 18000$ N,
$F_{B} = 3000$ N.
Roulement $A$. $P_{eq,A} = 0,33 \times 18000 = 5940$ N, donc $\frac{C_{A}}{P_{eq,A}} = \frac{36100}{5940} \simeq 6,08$ et $6,08^{3} = 6,08 \times$

$6,08 \times 6,08 \simeq 36,9 \times 6,08 \simeq 224$.
Roulement $B$. $P_{eq,B} = 0,33\times3000 = 990$ N, donc $\frac{C_{B}}{P_{eq,B}} = \frac{26500}{990} \simeq 26,8$ et $26,8^{3} \simeq 718\times26,8 \simeq$

$1,92 \times 10^{4}$.

$L_{A} \simeq 2,2 \times 10^{2}$ millions de tours$, L_{B} \simeq 1,9 \times 10^{4}$ millions de tours

Le roulement $B$ a une durée de vie environ $85$ fois supérieure à celle de $A$ : c'est $A$ qui dimensionne
la liaison. $\square$

**Commentaire du correcteur.** L'énoncé tolère explicitement quelques pourcents d'erreur : on
peut donc arrondir $36100/5940$ à $6$ et $26500/990$ à $27$, ce qui donne $216$ et $19683$ — parfaitement
acceptable, et bien plus rapide. Le réflexe attendu est surtout de conclure : identifier immédiatement
le maillon faible, ici le roulement $A$, sur lequel portera la question 28. Une copie qui donne deux
nombres sans les comparer perd le point de synthèse.

**Question 28**

**Stratégie.** Convertir $\Omega_{moy}$ en tours par jour, puis diviser la durée de vie du roulement critique.
**Rédaction.** $\Omega_{moy} = 20$ rad $\cdot s^{-1}$ correspond à $n = \frac{20}{2\pi} \simeq 3,18$ tr $\cdot s^{-1}$. En $12$ h $= 43200$ s :

$N_{jour} \simeq 3,18 \times 43200 \simeq 1,38 \times 10^{5}$ tours par jour $= 0,138$ million de tours par jour$.$

Le roulement critique est $A$, avec $L \simeq 224$ millions de tours :
$\frac{A}{3}$
$L_{h} = \frac{L_{A}}{N_{jour}} \simeq \frac{224}{0,138} \simeq 1,6 \times 10$ jours $\simeq 4,5$ ans

Commentaire. Une durée de vie $L_{10}$ de l'ordre de $4$ à $5$ ans d'utilisation intensive ( $12$ h par jour,
tous les jours) est **faible pour un équipement industriel de ce prix**, d'autant que $L_{10}$ signifie
que $10\%$ des roulements auront cédé avant cette échéance. Trois remarques nuancent toutefois le
verdict : (i) l'hypothèse « $12$ h par jour tous les jours de l'année » est majorante, le comptage en
jours ouvrés donnerait plutôt $6$ à $7$ ans; (ii) la centrifugeuse ne tourne pas en permanence à $\Omega_{moy}$
pendant tout le temps d'ouverture; (iii) surtout, l'effort $F_{A} = 18000$ N contient $P_{m} = 15000$ N
de poids incompressible mais aussi $3000$ N de précharge : abaisser $F_{B}^{min}$ allongerait sensiblement
$L_{A}$, puisque $L_{A} \propto F_{A}^{-3}$ — un gain de $17\%$ sur $F_{A}$ donne $+75\%$ sur la durée de vie. Il faut donc
soit prévoir une maintenance planifiée du roulement $A$, soit retenir un roulement de capacité $C_{A}$
supérieure. $\square$

**Commentaire du correcteur.** La question demande explicitement de « commenter » : la
moitié des points est là. Un commentaire de qualité s'appuie sur des chiffres (comparaison à la durée
de vie attendue d'une machine de production, sensibilité en $F_{A}^{-3}$) et propose une action corrective.
Autre remarque à faire si l'on a le temps : $P_{m} = 15000$ N correspond à une masse mobile de $1530$ kg,
alors que l'annexe N annonce $M_{tot} = 1500$ kg pour toute la centrifugeuse — les deux données ne
sont pas parfaitement cohérentes entre elles; le signaler sur la copie, comme l'y invite la consigne de
garde du sujet, est parfaitement légitime et bien vu.
## Partie III — Précision de l'accélération imposée

Le bras $(2^{+})$ est modélisé par une poutre encastrée en $A$, chargée en traction par une densité
linéique $q(x) = ax$ (effort centrifuge réparti) et par un effort ponctuel $F$ en $x = L$ (effort centrifuge

de l'équipage en bout de bras).

$q(x) = ax$

$H^{+} F$
$\frac{\vec z}{A}^{2}L$

$x = 0 \vec{x}2$

**Question 29**

**Stratégie.** Identifier la nature de la liaison entre le bras et l'arbre : le bras est solidaire de
l'arbre, la liaison est un encastrement.
**Rédaction.** Le bras $(2^{+})$ est encastré sur l'arbre $(1)$ : la liaison bloque les six degrés de liberté,
donc transmet les six composantes d'actions mécaniques :

$\Bigl\{\mathcal{T}_{A + (1)\rightarrow(2 )}\Bigr\} = \left\{XY_{A}^{A} ML_{A}^{A}\right\}$

$\left\{Z_{A} N_{A}\right\}_{A,\mathcal{B}2}$

Compte tenu du chargement particulier de cette sous-partie — purement axial, porté par $\vec{x}_{2}$, et sans
pesanteur — seule la composante $X_{A}$ sera non nulle; les cinq autres sont nulles pour ce problème.
$\square$

**Commentaire du correcteur.** La question porte sur la « forme » du torseur : il faut donner
les six composantes de l'encastrement. Mais préciser dans la foulée lesquelles s'annulent pour ce
chargement particulier prépare la question 31 et prouve que l'on distingue bien la liaison (qui, elle,
peut tout transmettre) du chargement (qui ne sollicite qu'un axe). Erreur classique : donner d'emblée
un torseur à une seule composante — c'est confondre le résultat du calcul avec la nature de la liaison.

**Question 30**

**Stratégie.** Le plus court chemin vers $X_{A}$ : isoler la poutre entière, et n'écrire que l'équation
utile.
**Rédaction.** On isole le bras $(2^{+})$ dans son ensemble, soumis :

— à l'action de liaison de l'arbre $(1)$ en $A$;
— à la charge linéique $q(x) = ax$ sur $[0,L]$;
— à l'effort ponctuel $F \vec{x}_{2}$ en $x = L$.
On applique le **principe fondamental de la statique**, et plus précisément le théorème de la
résultante statique en projection sur $\vec{x}_{2}$, qui fournit directement et sans calcul de moment la seule
inconnue utile $X_{A}$.

Isolement : bras $(2^{+})$ entier $;$ théorème de la résultante statique projeté sur $\vec{x}_{2}$

$\square$

**Commentaire du correcteur.** Question « offerte » de méthode, mais qui demande une rédaction précise : nommer le solide isolé, énumérer les actions extérieures, nommer le théorème et
préciser la projection. Une réponse du type « on isole la poutre et on applique le PFS » n'obtient
pas tous les points, faute d'indiquer quelle équation on utilise.

**Question 31**

**Stratégie.** Somme des efforts selon $\vec{x}_{2}$, en intégrant la charge répartie.
**Rédaction.** La résultante de la charge répartie vaut $\int_{0}^{L} axdx = \frac{aL^{2}}{2}$ (portée par $\vec{x}_{2}$). L'équi-

libre selon $\vec{x}_{2}$ s'écrit

$X_{A} + \frac{aL^{2}}{2} + F = 0 =\Rightarrow X_{A} = -\bigl(\frac{aL^{2}}{2} + F\bigr)$

$\square$

alor **C** s **o** qu **m** e **m** le **e** s **n** e **t** ff **a** o **i** r **r** t **e** s **d** ce **u** nt **c** r **o** if **r** u **r** g **e** e **c** s **t** l **e** e **u** t **r** ir**.** eLnet vsiegrnsel'nexégtéartiiefuers.tUantteencodpuie: ql'uaribdroenrneetie $Xn_{A}$ t $=$ le b $+$ ra $\bigl(a$ s $Lv_{2}$ e$/$ rs $2$ l $+$'ax $F$ e $\bigr)$,

sans préciser de convention se contredit avec la figure. Le calcul de la résultante d'une charge triangulaire ( $\frac{1}{2} \times$ base $\times$ hauteur, soit $\frac{1}{2}L \times aL$) est un automatisme à posséder.

**Question 32**

**Stratégie.** Coupure fictive en $x$, isolement de la partie aval $[x,L]$ dont on somme les efforts
extérieurs. $\bigl\{ \bigr\}$
app **R** liq **é** u **d** é **a** es **ct** à **io** la **n.** paLretiteoarvseaulr $Pd_{+}$ e $=$ co $[$ h $x$ é$,$ s $L$ io$]$.nSel $\mathcal{T}o_{(}n_{P}+\vec{x}_{)\rightarrow}:_{(P}-_{)}$ est égal au torseur des actions extérieures
$2$

$N(x) = \int_{x}^{L} asds + F = a\bigl[\frac{s^{2}}{2}\bigr]_{x}^{L} + F$

$N(x) = \frac{a}{2} \bigl(L^{2} - x^{2}\bigr) + F$

On vérifie que $N(0) = \frac{aL^{2}}{2}+F = -X_{A}$ (l'effort normal à l'encastrement équilibre bien l'action de liai-
son) et $N(L) = F$ : la poutre est partout en traction, l'effort normal étant maximal à l'encastrement
et minimal en bout de bras. $\square$

**Commentaire du correcteur.** Le contrôle aux deux extrémités ( $N(0)$ et $N(L)$) est le meilleur
garde-fou : il coûte deux lignes et détecte immédiatement une erreur de borne d'intégration ou de
signe. Piège récurrent : intégrer de $0$ à $x$ au lieu de $x$ à $L$, ce qui revient à isoler la mauvaise partie;
on obtiendrait $N(x) = \frac{a}{2}x^{2}$, croissant, en contradiction avec le fait qu'en bout de bras il ne reste que
$F$.

$1.5$
).
a.
u( $1$
$)$
$x(N 0.5 N(x) = F + \frac{a}{2}(L^{2} - x^{2})$

$F$ seul
$0$
$0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1$
$x/L$

**Question 33**

**Stratégie.** Loi de comportement en traction : $\sigma = E\epsilon$ avec $\sigma = N/S_{b}$ et $\epsilon = u^{\prime}(x)$.

**Rédaction.** La contrainte normale est supposée uniforme sur la section : $\sigma_{xx} = N(x)/S_{b}$. La
déformation longitudinale est $\epsilon_{xx} = u^{\prime}(x)$. La loi de Hooke $\sigma_{xx} = E \epsilon_{xx}$ donne

$N(x) = E S_{b} u^{\prime}(x)$

$\square$

**Commentaire du correcteur.** Formule de cours à connaître par cœur; l'erreur la plus fréquente
est d'écrire $N = ES_{b} u$ (sans dérivée), ce qui est dimensionnellement faux. On peut retenir la version
intégrale $\Delta L = \frac{NL}{ES_{b}}$ pour un effort constant : c'est la même relation, et c'est le cas particulier qui

servira de contrôle en question 35.

**Question 34**

**Stratégie.** Intégrer $u^{\prime}(x) = N(x)/(ES_{b})$ et appliquer la condition d'encastrement.

**Rédaction.** À l'encastrement, le déplacement est bloqué :

$u(0) = 0$

Par intégration de $u^{\prime}(x) = \frac{1}{ES_{b}} \bigl(F + \frac{aL^{2}}{2} - \frac{a}{2}x^{2}\bigr)$ :

$u(x) = \frac{1}{ES_{b}} \bigl[\bigl(F + \frac{aL^{2}}{2}\bigr)x - \frac{a}{6}x^{3}\bigr] +$ cte$,$

et la constante est nulle d'après $u(0) = 0$. Par identification avec $u(x) = A_{0} + A_{1}x + A_{3}x^{3}$ :

$A_{0} = 0, A_{1} = \frac{1}{E S_{b}} \bigl(F + \frac{aL^{2}}{2}\bigr), A_{3} = -\frac{a}{6E S_{b}}$

$\square$

**Commentaire du correcteur.** La forme $A_{0} + A_{1}x + A_{3}x^{3}$ imposée par l'énoncé est un indice
précieux : l'absence de terme en $x^{2}$ confirme que l'effort normal est pair en $x$, donc que l'intégration
ne peut produire que des puissances impaires plus une constante. Si l'on trouve un $A_{2}$ non nul, c'est
qu'on s'est trompé quelque part. Le signe négatif de $A_{3}$ est également attendu : l'allongement croît
moins vite près du bout de bras, où l'effort normal diminue.

**Question 35**

**Stratégie.** Évaluer $u(L)$.

**Rédaction.**
$\Delta L = u(L) - u(0) = \frac{1}{ES_{b}} \bigl[\bigl(F + \frac{aL^{2}}{2}\bigr)L - \frac{aL^{3}}{6}\bigr] = \frac{1}{ES_{b}} \bigl[FL + \frac{aL^{3}}{2} - \frac{aL^{3}}{6}\bigr]$

$\Delta L = \frac{F L}{E S_{b}} + \frac{aL^{3}}{3E S_{b}} = \frac{L}{E S_{b}} \bigl(F + \frac{aL^{2}}{3}\bigr)$

$\square$

**Commentaire du correcteur.** Deux contrôles gratuits. Si $a = 0$, on retrouve $\Delta L = FL/(ES_{b})$,
la formule de la barre en traction simple. Si $F = 0$, l'allongement vaut $aL^{3}/(3ES_{b})$, soit celui
d'une barre soumise à un effort équivalent $aL^{2}/3$, c'est-à-dire les deux tiers de la résultante $aL^{2}/2$ :
cohérent, puisque la charge répartie n'agit pas intégralement sur toute la longueur. Le $1/3$ (et non
$1/2$) est l'erreur la plus fréquente de la question.

**Question 36**

**Stratégie.** Question de définition : $\Gamma_{c}(\tilde{L}) = \tilde{L}\Omega^{2}$ est proportionnelle à la longueur.

**Rédaction.**
$e_{\Gamma} = \frac{\Gamma_{c}(L\tilde) - \Gamma_{c}(L)}{\Gamma_{c}(L)} = \frac{L\tilde \Omega^{2} - L\Omega^{2}}{L\Omega^{2}} = \frac{L\tilde - L}{L} =\Rightarrow e_{\Gamma} = \frac{\Delta L}{L}$

$\square$

**Commentaire du correcteur.** C'est le point charnière de toute la partie III : l'erreur relative
sur l'accélération est **exactement** l'erreur relative sur la longueur, sans facteur d'atténuation. Autrement dit, viser $10$ ppm sur $\Gamma$ impose $10$ ppm sur $L$, soit $10 \mu$ m sur $1$ m. Énoncé ainsi, le problème
devient parlant, et le verdict des questions 37 à 39 devient prévisible. Une copie qui écrit seulement
« $e_{\Gamma} = \Delta L/L$ » sans cette lecture physique répond juste mais sans valeur ajoutée.

**Question 37**

**Stratégie.** Simplifier l'expression fournie de $\Delta L$ avec $m_{e}^{+} +m_{c}^{+} \approx 0$, puis appliquer Q36 et faire
l'AN.
**Rédaction.** L'énoncé fournit $\Delta L = \frac{L^{2}\Omega^{2}}{3ES_{b}} (\rho S_{b}L + 3(m_{e}^{+} + m_{c}^{+}))$. Avec $m_{e}^{+} + m_{c}^{+} \approx 0$ :

$2 2 0$
$\Delta L = \frac{L \Omega \rho S_{b} L}{3ES_{b}} = \frac{\rho L^{3} \Omega^{2}}{3E} =\Rightarrow e = \frac{\Delta L}{L} = \frac{\rho L^{2} \Omega^{2}}{3E}$
$\frac{\Gamma}{-3}$

Application numérique pour $\Omega = 30$ rad $\cdot s^{-1}$, $L = 1$ m, $\rho = 8000$ kg $\cdot$ m , $E = 2,0 \times 10^{11}$ Pa :

$e_{\Gamma}^{0} = \frac{8000 \times 1^{2} \times 900}{3 \times 2,0 \times 10^{11}} = \frac{7,2 \times 10^{6}}{6,0 \times 10^{11}} =\Rightarrow e_{\Gamma}^{0} = 1,2 \times 10^{-5} = 12 ppm$

**Conclusion.** Le cahier des charges (exigence 1.1.1.0) impose $10$ ppm : avec $12$ ppm, l'exigence **n'est**
**déjà pas respectée** dans le cas le plus favorable, celui d'un équipage de masse nulle, et à une vitesse
( $30$ rad $\cdot s^{-1}$) inférieure à $\Omega_{max} \simeq 31,6$ rad $\cdot s^{-1}$. À $\Omega_{max}$, on obtiendrait $e_{\Gamma}^{0} = \rho L^{2}\Gamma_{max}/(3EL) \simeq$
$1,3 \times 10^{-5} = 13$ ppm. $\square$

**Commentaire du correcteur.** La question ne se réduit pas à l'AN : elle demande explicitement
de conclure vis-à-vis du cahier des charges, et c'est là que se joue le point de synthèse. Deux remarques
valorisées. D'abord, $e_{\Gamma}^{0}$ est **indépendant** de la section $S_{b}$ : rigidifier le bras en l'épaississant n'y change
rien, car on ajoute autant de masse centrifugée que de raideur — seul le rapport $E/\rho$ compte. Ensuite,
$e_{\Gamma}^{0} \propto L^{2}$ : raccourcir le bras améliorerait la précision, mais imposerait d'augmenter $\Omega$ pour garder
$\Gamma = L\Omega^{2}$, ce qui aggrave d'autres postes. C'est le genre de discussion que le sujet attend en question
40.

**Question 38**

**Stratégie.** Question de définition : la dilatation thermique libre d'une barre homogène est uniforme.
**Rédaction.** La déformation thermique étant homogène, $\Delta L_{th} = \epsilon_{th} L = \alpha_{th} \Delta T L$, d'où

$e^{th} = \frac{\Delta L_{th}}{L} = \alpha \Delta T$
$\frac{\Gamma th}{-6 -1}$

Application numérique pour $\alpha_{th} = 10 \times 10$ K et $\Delta T = 10^{\circ}$ C :

$e_{\Gamma}^{th} = 10 \times 10^{-6} \times 10 = 1,0 \times 10^{-4} = 100 ppm$

$\square$

**Commentaire du correcteur.** Question la plus rapide de la partie, et la plus décisive : $100$ ppm,
soit dix fois le budget d'erreur total, pour une élévation de température de seulement $10^{\circ}$ C. L'effet
thermique est donc d'un ordre de grandeur supérieur à l'effet centrifuge ( $12$ ppm) — hiérarchie qu'il
faut énoncer, car elle oriente entièrement la préconisation de la question 40. Piège d'unité : $\Delta T$ en
kelvins ou en degrés Celsius, peu importe pour un écart de température; en revanche $\alpha_{th}$ est bien
en $K^{-1}$, pas en $\%$.

**Question 39**

**Stratégie.** Additionner les deux contributions et comparer au budget de $10$ ppm.
**Rédaction.** Les deux effets s'ajoutent (l'un et l'autre allongent le bras) :

$e_{\Gamma}^{tot} \simeq e_{\Gamma}^{0} + e_{\Gamma}^{th} \simeq 12 + 100 = 112 ppm \gg 10 ppm.$

L'exigence 1.1.1 n'est PAS respectée : $e_{\Gamma}^{tot} \simeq 1,1 \times 10^{-4},$ soit $11$ fois le budget autorisé

Justification détaillée : le seul terme centrifuge dépasse déjà le budget dans l'hypothèse idéale $m_{e}^{+} +$
$m_{c}^{+} = 0$, hypothèse d'ailleurs irréaliste puisque l'énoncé annonce $m_{e} = 100$ kg et $m_{c} = 20$ kg, ce
qui multiplie $\Delta L$ par un facteur $(\rho S_{b}L + 3(m_{e} + m_{c}))/(\rho S_{b}L) > 1$, potentiellement grand. Le terme
thermique, lui, est à lui seul dix fois hors tolérance. $\square$

**Commentaire du correcteur.** La réponse est courte mais doit être argumentée chiffre en
main : « non, car $112$ ppm $> 10$ ppm ». Le raffinement qui distingue une bonne copie est de signaler
que les deux contributions ne sont pas de même nature — l'allongement centrifuge est déterministe
et calculable (il ne dépend que de $\Omega$, mesurée avec précision), tandis que l'allongement thermique
dépend d'une température qui, elle, n'est pas mesurée sur le bras. C'est exactement l'ouverture de
la question 40.

**Question 40**

**Stratégie.** Distinguer les erreurs que l'on peut compenser de celles qu'il faut supprimer, et
proposer pour chacune une action.
**Rédaction.** Plusieurs propositions, classées par efficacité :
1. **Compenser par la commande** l'erreur centrifuge, qui est parfaitement prédictible : la loi
$\Delta$ ve $L$ ut $(\Omega\Gamma)=$ éta $\tilde{L}$ n $\Omega t_{2}$ coanvencue $\tilde{L}$ a $=$ na $L$ ly $\bigl($ t $1$ iq $+$ ue $\rho$ m $Le_{2}$ n $\Omega t_{2}$ ($/$ q $($ u $3$ e $E$ st$)$ i $+$ on$.$ 3$.$ 5$.\bigr)$),; iolnsurffiéstoudtencuomrriégreiqruleamcoenntsiegnne $\Omega$ deetvli'toensspe.ilOotne

le variateur sur cette valeur corrigée. Coût nul, gain de $12$ ppm.
2. **Mesurer la température du bras** (quelques sondes réparties sur la longueur) et appliquer la
même correction pour le terme $\alpha_{th}\Delta T$. C'est la mesure la plus rentable, puisqu'elle attaque le
poste dominant ( $100$ ppm).
3. **Isoler thermiquement** le bras des étuves (barrière thermique entre le plateau et le bras, ventilation, calorifugeage), pour réduire $\Delta T$ d'un ordre de grandeur : à $\Delta T = 1 \circ$ C on redescend à
$10$ ppm.
4. **Changer de matériau** : un alliage à très faible dilatation (type Invar, $\alpha_{th} \simeq 1,5\times10^{-6} K^{-1}$) diviserait le terme thermique par $7$; un composite à haut module spécifique $E/\rho$ (carbone) réduirait
le terme centrifuge, qui ne dépend que de ce rapport.
5. **Mesurer directement** la position réelle du capteur en rotation (règle optique, interférométrie,
télémétrie laser embarquée), ce qui rend la calibration insensible à la cause de l'allongement —
solution la plus coûteuse mais la seule qui traite toutes les sources à la fois.
Solution la plus efficace : instrumenter le bras en température et corriger la consigne $\Omega$ des deux allongements calculés
$\square$

**Commentaire du correcteur.** Question ouverte : le barème valorise la hiérarchie (traiter
d'abord le poste à $100$ ppm) et la faisabilité industrielle, pas le nombre d'idées. Une réponse du
type « rigidifier le bras » est explicitement mauvaise ici, puisque la question 37 a montré que $e_{\Gamma}^{0}$ ne
dépend pas de $S_{b}$ — c'est le piège tendu par le sujet. Le mot-clé attendu est compensation : on ne
supprime pas l'allongement, on le mesure ou on le calcule, et on l'intègre au modèle de calibration.
## Partie IV — Proposition d'une évolution technique

**Question 41**

**Stratégie.** L'accéléromètre ne mesure que la projection de l'accélération sur son axe sensible $\vec{n}^{\prime}$,
incliné de $\psi$ par rapport à $\vec{x}_{2}$.
**Rédaction.** L'accélération imposée est $\Gamma\vec{x}_{2}$ et l'axe de mesure est $\vec{n}^{\prime}$ tel que $(\vec{x}_{2},\vec{n}^{\prime}) = \psi$. Le
capteur mesure donc
$\tilde{\Gamma} = \Gamma\vec{x}_{2} \cdot \vec{n}^{\prime} = \Gamma cos\psi.$

Le développement limité fourni donne $cos\psi = 1 - \frac{\psi^{2}}{2} + o(\psi^{3})$, d'où

$\tilde{\Gamma} = \Gamma cos\psi$ et $\tilde{\Gamma} \simeq \Gamma\bigl(1 - \frac{\psi^{2}}{2}\bigr)$ à l'ordre $2$

$\square$

**Commentaire du correcteur.** Le fait que le développement soit quadratique et non linéaire
est le point clé, et c'est une bonne nouvelle pour le concepteur : un défaut angulaire du premier
ordre ne produit qu'une erreur du second ordre. Piège classique : chercher un terme en $sin\psi$, qui
n'apparaît pas ici puisque l'axe sensible tourne dans le plan contenant $\vec{x}_{2}$ et que l'accélération n'a
de composante que selon $\vec{x}_{2}$. L'énoncé fournit gratuitement les deux DL : ne pas utiliser celui de $cos$
serait dommage.

**Question 42**

**Stratégie.** Erreur relative immédiate, puis inversion pour obtenir l'angle limite.

**Rédaction.**

$\vert\frac{\Gamma\tilde - \Gamma}{\Gamma}\vert = \vert\frac{\Gamma(1 - \psi^{2}/2) - \Gamma}{\Gamma}\vert =\Rightarrow \vert\frac{\Gamma\tilde - \Gamma}{\Gamma}\vert = \frac{\psi^{2}}{2}$

La précision visée est $10$ ppm $= 10^{-5}$, d'où

$-_{5} \sqrt{20}_{-5}\surd -_{3} -_{3}$
$\frac{\psi^{2}}{2} \leq 10 =\Rightarrow \psi \leq 2 \times 10 = \times 10 \simeq 4,5 \times 10$ rad

$\psi \leq 4,5 \times 10^{-3} rad \simeq 0,26^{\circ} \simeq 15^{\prime}$

$\square$
$\sqrt{2 \times 10^{-5}} \sqrt{20 \times 10^{-6}}$
**C** $\surd$ **o mentaire du correcteur.** Deux conversions à maîtriser : $= =$
$-_{3} \frac{m}{20} \circ$
$10$ , et $4,5$ mrad $\times57,3 \simeq 0,26$ . L'ordre de grandeur mérite un commentaire : $4,5$ mrad sur
$1$ m de bras correspond à une flèche de bout de bras de l'ordre de $3$ mm (puisque $\psi = 3y(L)/(2L)$
pour une poutre encastrée chargée en bout) — la tolérance angulaire n'est donc pas si sévère, ce qui
explique qu'une correction mécanique par masselotte soit envisageable. Beaucoup de copies concluent
« c'est très petit » sans quantifier : le correcteur attend l'inverse.

**Question 43**

**Stratégie.** Réduire au point $H^{+}$ les six actions listées; les trois centres de gravité sont sur l'axe
$(H^{+},\vec{z})$, ce qui simplifie considérablement les moments.
**Rédaction.** On note $H^{\vec{+}}G_{i} = z_{i} \vec{z}$ pour $i \in \{m,e,c\}$. Chaque point $G_{i}$ subit $F\vec_{i} = m_{i}L\Omega^{2} \vec{x}_{2} -$
$m_{i}g \vec{z}$.
Résultante. En sommant :

$R\vec = (m_{m} + m_{e} + m_{c})L\Omega^{2} \vec{x}_{2} - (m_{m} + m_{e} + m_{c})g \vec{z}.$

$\vec{z}$ M $\wedge$ om $\vec{x}$ en $=$ t $\vec{y}$ en: $H^{+}$. $M\vec_{H}+ = \sum_{i} H^{\vec{+}}G_{i} \wedge F\vec_{i} = \sum_{i} z_{i}\vec{z} \wedge \bigl(m_{i}L\Omega^{2}\vec{x}_{2} - m_{i}g\vec{z}\bigr)$. Comme $\vec{z} \wedge \vec{z} = \vec0$ et

$2 2 2$
$M\vec_{H}+ = L\Omega (m_{m}z_{m} + m_{e}z_{e} + m_{c}z_{c})\vec{y}_{2}.$

D'où, dans la base $(\vec{x}_{2},\vec{y}_{2},\vec{z})$ :

$X = (m_{m} + m_{e} + m_{c})L\Omega^{2}, L_{H}+ = 0,$
$Y = 0, M_{H}+ = L\Omega^{2} (m_{m}z_{m} + m_{e}z_{e} + m_{c}z_{c}),$

$Z = -(m_{m} + m_{e} + m_{c})g, N_{H}+ = 0.$

$\square$

**Commentaire du correcteur.** Le cœur de la question tient dans une observation : la pesanteur,
portée par $\vec{z}$ et appliquée en des points situés sur l'axe $(H^{+},\vec{z})$, a un moment nul en $H^{+}$. Seuls les
efforts centrifuges, portés par $\vec{x}_{2}$ et appliqués à des points décalés selon $\vec{z}$, créent un moment — et
ce moment est porté par $\vec{y}_{2}$, donc provoque exactement la rotation parasite $\psi$ que l'on cherche à
annuler. Écrire les six composantes, y compris les trois qui sont nulles, est explicitement demandé
par le cahier réponse : les omettre coûte des points. Le mécanisme correcteur devient alors limpide :
on place une masse $m_{m}$ à une cote $z_{m}$ telle que son moment centrifuge compense les autres.

**Question 44**

**Stratégie.** Coupure en $x$, isolement de la partie aval, qui ne porte qu'un couple pur.
**Rédaction.** Pour le problème $(P_{1})$, la partie aval $[x,L]$ n'est soumise qu'au couple $CZ\vec$ appliqué
en $H^{+}$. La résultante est nulle et le moment d'un couple est indépendant du point de réduction :

$N(x) = 0, T_{Y} (x) = 0, T_{Z}(x) = 0, M_{t}(x) = 0, M_{fY} (x) = 0, M_{fZ}(x) = C$

Sollicitations présentes : **flexion** seule (flexion pure, $M_{fZ}$ constant et effort tranchant nul). Pas de
traction/compression, pas de cisaillement, pas de torsion.

Problème Traction/Compression Flexion Cisaillement Torsion
$(P_{1})$ : couple pur $CZ\vec \boxtimes$
$(P_{2})$ : effort transverse $FY\vec \boxtimes \boxtimes$

$\square$

**Commentaire du correcteur.** L'énoncé insiste : « si une composante est nulle, indiquer clairement $0$ ». Laisser une case vide est traité comme une non-réponse. La distinction flexion pure (effort
tranchant nul, $M_{f}$ constant) / flexion simple (effort tranchant non nul, $M_{f}$ variable) est du cours
et doit être nommée. Piège : croire qu'un couple porté par $Z\vec$ produit de la torsion — la torsion
correspond au moment porté par l'axe de la poutre, $X\vec$ , pas par $Z\vec$.

**Question 45**

**Stratégie.** Relation moment fléchissant / courbure, sous hypothèse de Bernoulli.
**Rédaction.** L'hypothèse de Bernoulli donne $\psi_{1}(x) = \frac{dy_{1}}{dx}$, et la loi de comportement en flexion

$2$
s'écrit $M_{fZ} = E I_{GZ} \frac{d y_{1}}{dx^{2}}$. En combinant :

$M_{fZ}(x) = E I_{GZ} \frac{d\psi_{1}(x)}{dx}$

La section $S$ n'intervient pas : seule la géométrie « en flexion », résumée par le moment quadratique
$I_{GZ}$, compte. $\square$

**Commentaire du correcteur.** Question de cours, mais deux confusions la plombent régulièrement : écrire $M_{fZ} = EI_{GZ}\psi_{1}$ (sans dérivée) ou faire intervenir la section $S$, qui ne joue qu'en
traction ( $N = ES u^{\prime}$). L'énoncé cite $S$ dans l'introduction précisément pour tester ce discernement.
Signaler que $I_{GZ}$ est un moment quadratique en $m^{4}$ (et non un moment d'inertie en kg $\cdot m^{2}$) est un
bon réflexe de vocabulaire.

**Question 46**

**Stratégie.** Une seule constante d'intégration à déterminer, donc une seule condition aux limites :
celle de l'encastrement, en $x = 0$.
**Rédaction.** La poutre est encastrée en $A$ ( $x = 0$) : la section droite n'y tourne pas. La condition
pertinente est donc
$\psi_{1}(0) = 0$

(les trois autres propositions du cahier réponse sont fausses : $\psi_{1}(L) = 0$ contredirait le chargement,
et $\psi_{1}^{\prime}(0) = 0$ ou $\psi_{1}^{\prime}(L) = 0$ imposeraient un moment fléchissant nul aux extrémités, ce qui est faux
ici puisque $M_{fZ} = C$ partout).
Par intégration de $\psi_{1}^{\prime}(x) = \frac{C}{EI_{GZ}}$ avec $\psi_{1}(0) = 0$ :

$\psi_{1}(x) = \frac{C x}{E I_{GZ}} =\Rightarrow \psi_{1}(L) = \frac{C L}{E I_{GZ}}$

$\square$

**Commentaire du correcteur.** La bonne stratégie est de compter d'abord les constantes d'intégration : on intègre une fois, donc une constante, donc une condition aux limites. Cocher deux
cases est une faute de méthode, pas seulement de résultat. Le résultat $\psi_{1}(L) = CL/(EI_{GZ})$ est un
classique à mémoriser, au même titre que $\psi_{2}(L) = FL^{2}/(2EI)$ de la question 48 et que la flèche
$FL^{3}/(3EI)$.

**Question 47**

**Stratégie.** Même coupure, mais la partie aval porte maintenant une force, dont le moment
dépend du bras de levier $(L - x)$.
**Rédaction.** La partie aval $[x,L]$ est soumise au seul effort $FY\vec$ appliqué en $H^{+}$ (abscisse $L$).
**Résultante** : $R\vec = F Y\vec$ , donc $N = 0$, $T_{Y} = F$, $T_{Z} = 0$.
**Moment en** $G(x)$ : $GH\vec + \wedge FY\vec = (L - x)X\vec \wedge FY\vec = F(L - x)Z\vec$ (car $X\vec \wedge Y\vec = Z\vec$), donc $M_{t} = 0$,
$M_{fY} = 0$, $M_{fZ} = F(L - x)$.

$N(x) = 0, T_{Y} (x) = F, T_{Z}(x) = 0, M_{t}(x) = 0, M_{fY} (x) = 0, M_{fZ}(x) = F (L - x)$

Sollicitations présentes : **flexion** et **cisaillement** (flexion simple). $\square$

**Commentaire du correcteur.** Contrôle immédiat : $M_{fZ}(L) = 0$, car il n'y a aucun couple
appliqué à l'extrémité libre — un moment fléchissant non nul en bout de poutre libre est un signe
d'erreur. Erreur fréquente : écrire $M_{fZ} = Fx$ (en confondant le bras de levier avec l'abscisse), ce
qui donnerait un moment nul à l'encastrement, absurde. Il faut aussi cocher **deux** cases pour les
sollicitations : l'effort tranchant $T_{Y} = F$ signe le cisaillement, même si son effet sur la flèche est
négligé dans le modèle de Bernoulli.

Problème $(P_{1})$ : couple pur Problème $(P_{2})$ : effort transverse

$Y\vec Y\vec FY\vec$
$CZ\vec$
$X\vec X\vec$
$H^{+} H^{+}$
$L L$
$A A$

**Question 48**

**Stratégie.** Dériver l'expression fournie de $y_{2}(x)$, puis évaluer en $x = L$.
**Rédaction.** À partir de $y_{2}(x) = \frac{F}{6EI_{GZ}} x^{2}(3L - x) = \frac{F}{6EI_{GZ}} \bigl(3Lx^{2} - x^{3}\bigr)$ :

$\psi_{2}(x) = \frac{dy_{2}}{dx} = \frac{F}{6EI_{GZ}} \bigl(6Lx - 3x^{2}\bigr) =\Rightarrow \psi_{2}(x) = \frac{F}{2E I_{GZ}} x(2L - x)$

En $x = L$ :
$\psi_{2}(L) = \frac{F L^{2}}{2E I_{GZ}}$

$\square$
**Commentaire du correcteur.** Contrôles gratuits : $\psi_{2}(0) = 0$ (encastrement, $\checkmark$) et $\psi_{2}^{\prime}(L) = 0$,
ce qui traduit $M_{fZ}(L) = 0$ conformément à la question 47 ( $\checkmark$). On peut aussi vérifier au passage la
flèche de bout de poutre $y_{2}(L) = FL^{3}/(3EI_{GZ})$, formule de cours. Trois contrôles pour deux lignes
de calcul : ne pas s'en priver, ils valident l'ensemble de la démarche.

**Question 49**

**Stratégie.** Superposition des deux rotations, puis identification de $F$ et $C$ avec les composantes
du torseur de la question 43 dans la base $(X\vec ,Y\vec ,Z\vec)$.

**Rédaction.** Le problème étant linéaire, les rotations s'ajoutent :

$\psi = \psi_{1}(L) + \psi_{2}(L) = \frac{C L}{E I_{GZ}} + \frac{F L^{2}}{2E I_{GZ}}$

**Identification.** Le trièdre est $(X\vec = \vec{x}_{2}, Y\vec = \vec{z}_{2}, Z\vec = -\vec{y}_{2})$. Or le torseur de la question 43 s'écrit,
dans $(\vec{x}_{2},\vec{y}_{2},\vec{z})$, avec une résultante $X\vec{x}_{2} + Y \vec{y}_{2} + Z\vec{z}$ et un moment $L_{H}+\vec{x}_{2} + M_{H}+\vec{y}_{2} + N_{H}+\vec{z}$. Par
conséquent :
— l'effort transverse selon $Y\vec = \vec{z}$ est la composante $Z$ du torseur;
— le couple selon $Z\vec = -\vec{y}$ est l' **opposé** de la composante $M$ .
$\frac{2 H^{+}}{F = Z = -(m + m + m )g, C = -M + = -L\Omega^{2} (m z + m z + m z )}$

$m e c H m m e e c c$
$\square$

**Commentaire du correcteur.** C'est la question où se perdent les copies : le changement de
befisantsaedl': $($ é $\vec{x}$ ec $n^{2}$ ri$,$ rl $\vec{y}$'e $a^{2}$ e$,$ bx $\vec{z}$ sp$)$ enl $\rightarrow$ icceit $($ de $X\vec$ me$,$ me $Y\vec$ nat$,$ s $ZZ\vec$ s $\vec$ e$)=$ mino$-$ tbr $\vec{y}$ oi $l_{2}$ deueetittdauevnpecrsoi $z$ gjent $=$ eer« $z$, pml $=$ uoit $0$ nô,stoq»nuseoubdrteilee«nctvoo $\psi$ uirp $=$ l»e,$-$ leet $($ r $m$ éusnul $+$ tsae $m$ ut.l.C$)$ Lo $g$ an $L$ t $m_{2}$ r$/$ ôé $($ lte $2$ h $E$ poh $I$ dyesisq$)$ ûur $<$ ee

$e c e c GZ$
$0$, c'est-à-dire une rotation positive autour de $\vec{y}_{2}$, qui incline le bout de bras vers le bas — ce qui est
bien l'effet attendu de la pesanteur. Ce contrôle vaut la peine d'être écrit : il prouve au correcteur
que le signe a été vérifié et non deviné.

**Question 50**

**Stratégie.** Réécrire $\psi$ sous la forme imposée et identifier terme à terme.
**Rédaction.** En reportant $F$ et $C$ :

$\psi = \frac{L}{EI_{GZ}} \bigl[-L\Omega^{2} (m_{m}z_{m} + m_{e}z_{e} + m_{c}z_{c})\bigr] + \frac{L^{2}}{2EI_{GZ}} [-(m_{m} + m_{e} + m_{c})g]$

$= -\frac{L^{2}}{EI_{GZ}} \bigl[\frac{(m_{m} + m_{e} + m_{c})g}{2} + (m_{m}z_{m} + m_{e}z_{e} + m_{c}z_{c})\Omega^{2}\bigr].$

Par identification avec $\psi = -\frac{L^{2}}{EI_{GZ}} \bigl[A + B \Omega^{2}\bigr]$ :

$A = \frac{(m_{c} + m_{e} + m_{m})g}{2}, B = m_{m} z_{m} + m_{e} z_{e} + m_{c} z_{c}$

$\square$

**Commentaire du correcteur.** La forme imposée est un excellent garde-fou : $A$ ne doit contenir
que des masses et $g$ (effet de la pesanteur, indépendant de la vitesse), $B$ que des masses et des cotes
(effet centrifuge, en facteur de $\Omega^{2}$). Si l'on trouve un $g$ dans $B$ ou un $z_{i}$ dans $A$, c'est qu'une
identification a dérapé. Le facteur $1/2$ de $A$ vient exclusivement de $\psi_{2}(L) = FL^{2}/(2EI)$ : l'oublier
fausse toute la question 51 d'un facteur $2$.

**Question 51**

**Stratégie.** Annuler $\psi$ revient à annuler le crochet, puis à isoler $z_{m}$.
**Rédaction.** $\psi = 0 \Leftarrow\Rightarrow A + B\Omega^{2} = 0$, soit

$m_{m}z_{m} + m_{e}z_{e} + m_{c}z_{c} = -\frac{(m_{m} + m_{e} + m_{c})g}{2\Omega^{2}}$

$z_{m} = -\frac{1}{m_{m}} \bigl[\frac{(m_{m} + m_{e} + m_{c})g}{2\Omega^{2}} + m_{e}z_{e} + m_{c}z_{c}\bigr]$

Application numérique avec $z_{e} = 0$, $z_{c} = 0,1$ m, $m_{e} = 100$ kg, $m_{c} = 20$ kg, $m_{m} = 40$ kg, $\Omega =$
$30$ rad $\cdot s^{-1}$ et $g \simeq 9,81$ m $\cdot s^{-2}$ : le crochet contient deux termes homogènes à des kg $\cdot$ m :

$\frac{(m_{m} + m_{e} + m_{c})g}{2\Omega^{2}} = \frac{160 \times 9,81}{2 \times 900} = \frac{1569,6}{1800} \simeq 0,872 kg \cdot m, m_{e}z_{e}+m_{c}z_{c} = 100\times0+20\times0,1 = 2 kg \cdot m.$

D'où
$z_{m} = -\frac{0,872 + 2}{40} = -\frac{2,872}{40} =\Rightarrow z_{m} \simeq -7,2 \times 10^{-2} m = -72 mm$

Réalisabilité. La demi-course disponible est $h_{m} = 100$ mm, donc $z_{m} \in [-100,+100]$ mm : la position
$z_{m} = -72$ mm est **réalisable**, avec une marge de $28$ mm. $\square$

**Commentaire du correcteur.** L'AN se mène sans calculatrice en remarquant que $160 \times$
$9,81/1800 \simeq 1600/1800 \simeq 0,89$ avec $g \simeq 10$, valeur qui donne $z_{m} \simeq -72$ mm à moins de $1\%$
près. Deux remarques de fond qui distinguent une copie excellente. Premièrement, $z_{m}$ dépend de
$\Omega$ : la masselotte doit être repositionnée à chaque changement de vitesse, ce qui justifie entièrement
la motorisation du dispositif (une masse fixe ne corrigerait qu'un seul point de fonctionnement).
Deuxièmement, la course limitée impose une vitesse minimale de fonctionnement : la condition
$\vert z_{m}\vert \leq h_{m} = 0,1$ m s'écrit $\frac{160g}{2\Omega^{2}} \leq 40\times0,1-2 = 2$, soit $\Omega^{2} \geq \frac{160 \times 9,81}{2 \times 2} \simeq 392$, donc $\Omega \geq 20$ rad $\cdot s^{-1}$.

En dessous d'environ $20$ rad $\cdot s^{-1}$ (soit $\Gamma \leq 40g$), la correction est impossible avec cette course : c'est
une limite de conception majeure du dispositif proposé, que le sujet ne mentionne pas mais que le
calcul révèle.

**Question 52**

**Stratégie.** Remonter la chaîne cinématique du moteur jusqu'à la masse : réducteur, puis pouliescourroie, puis système vis-écrou.

Moteur CC Réducteur Poulie Poulie Vis-écrou Masse $m_{m}$
$\omega_{mot} k = 15,6$ motrice $r_{m}$ réceptrice $r_{r} pas V$

$\omega m = \omega mot/k \omega r = \frac{r_{m}}{r_{r}}\omega m V = \frac{pas}{2\pi}\omega r$

**Rédaction.** Réducteur : $k = \omega_{mot}/\omega_{m}$ donc $\omega_{m} = \omega_{mot}/k$.
Poulies-courroie (roulement sans glissement de la courroie sur les deux poulies, vitesse de courroie
commune) : $r_{m} \omega_{m} = r_{r} \omega_{r}$, donc $\omega_{r} = \frac{r_{m}}{r_{r}} \omega_{m} = \frac{r_{m}}{kr_{r}} \omega_{mot}$.

Vis-écrou : un tour de vis ( $2\pi$ rad) fait avancer l'écrou de $pas$, donc $V = \frac{pas}{2\pi} \omega_{r}$. En combinant :

$V = \frac{pas}{2\pi} \cdot \frac{r_{m}}{kr_{r}} \omega_{mot}$

Pour parcourir la course totale $2h_{m}$ en un temps $T$, il faut $V_{moy} = \frac{2h_{m}}{T}$, d'où

$\omega_{mot} = \frac{2\pi kr_{r}}{pas \cdot r_{m}} \cdot \frac{2h_{m}}{T} = \frac{4\pi h_{m} kr_{r}}{T \cdot pas \cdot r_{m}}$

$\square$

**Commentaire du correcteur.** Le facteur $2\pi$ du système vis-écrou est le piège numéro un :
$pas$ est donné en mm par tour, donc en m $\cdot$ ra $d^{-1}$ il vaut $pas/2\pi$. Piège numéro deux : le sens du
rapport de poulies. La poulie motrice de rayon $r_{m}$ entraîne la poulie réceptrice de rayon $r_{r}$, donc
$\omega_{r}/\omega_{m} = r_{m}/r_{r}$ (la petite poulie tourne vite) : une inversion donne un résultat en $r_{r}/r_{m}$, faux dès
que les poulies diffèrent — ici l'annexe M précise $r_{m} = r_{r}$, ce qui masquerait l'erreur à l'AN mais
pas dans l'expression littérale.

**Question 53**

**Stratégie.** Bilan de puissance sur la transmission : la puissance fournie par le moteur, diminuée
des pertes (rendement $\eta$), équilibre la puissance de la pesanteur sur la masse.
**Rédaction.** En régime permanent, la puissance utile est celle nécessaire pour soulever la masse
à la vitesse $V$ : $P_{utile} = m_{m} g V$ . Avec le rendement $\eta$ :

$\eta P_{mot} = P_{utile}$ avec $P_{mot} = c_{mot} \omega_{mot},$

donc $c_{mot} \omega_{mot} = \frac{m_{m}gV}{\eta}$. En utilisant $\frac{V}{\omega_{mot}} = \frac{pas}{2\pi} \cdot \frac{r_{m}}{kr_{r}}$ :

$c_{mot} = \frac{m_{m} g \cdot pas \cdot r_{m}}{2\pi \eta kr_{r}}$

et, avec $V = 2h_{m}/T$ :
$P_{mot} = \frac{m_{m} g}{\eta} \cdot \frac{2h_{m}}{T}$

Application numérique : $m_{m}g = 40 \times 9,81 \simeq 392$ N, $2h_{m} = 0,2$ m, $T = 20$ s donc $V = 0,01$ m $\cdot s^{-1}$ et
$P_{mot} = \frac{392 \times 0,01}{0,75} = \frac{3,92}{0,75} =\Rightarrow P_{mot} \simeq 5,2 W$

À titre de contrôle, avec $r_{m} = r_{r}$, $pas = 4 \times 10^{-3}$ m et $k = 15,6$ :
$c_{mot} = \frac{392 \times 4 \times 10^{-3}}{2\pi \times 0,75 \times 15,6} = \frac{1,57}{73,5} \simeq 2,1 \times 10^{-2} N \cdot m = 21 N \cdot mm,$

$\omega_{mot} = \frac{4\pi \times 0,1 \times 15,6}{20 \times 4 \times 10^{-3}} = \frac{1,96}{0,08} \simeq 245 rad \cdot s^{-1} \simeq 2340 tr \cdot min^{-1},$

et l'on vérifie $c_{mot} \omega_{mot} = 2,1 \times 10^{-2} \times 245 \simeq 5,2$ W. $\checkmark \square$

**Commentaire du correcteur.** Le rendement se place au dénominateur de la puissance motrice :
le moteur doit fournir plus que la puissance utile. Une copie qui écrit $P_{mot} = \eta m_{m}gV$ inverse la
logique et sous-dimensionne le moteur. Second point : ce calcul n'intègre pas la phase d'accélération
de la masse ni les efforts d'inertie centrifuges sur la vis, ce qui est justifié par l'énoncé (« en régime
permanent ») mais mérite d'être signalé — en pratique, un dimensionnement industriel ajouterait
une marge d'au moins $50\%$. Enfin, le contrôle croisé $c_{mot}\omega_{mot} = P_{mot}$ ne coûte rien et sécurise les
trois résultats à la fois.

**Question 54**

**Stratégie.** Réécrire les deux expressions avec $K = k r_{r}/r_{m}$, puis gérer les changements d'unités
(mm, tr $\cdot$ mi $n^{-1}$, N $\cdot$ mm).
**Rédaction.** Vitesse. La vitesse de rotation de la vis vaut, en tours par seconde, $\frac{V}{pas} = \frac{2h_{m}}{T \cdot pas}$

(avec $h_{m}$ et $pas$ dans la même unité de longueur). Donc, en tours par seconde, $\omega_{mot} = K \cdot \frac{2h_{m}}{T \cdot pas}$,

et en tours par minute :
$\omega_{mot} [tr \cdot min^{-1}] = \frac{120h_{m}}{T} \cdot \frac{K}{pas} =\Rightarrow X_{\omega} = \frac{120h_{m}}{T} = \frac{120 \times 100}{20}$

$\frac{X_{\omega} = 600}{tr\cdot min^{-1} \checkmark).}$

(vérification : $\omega_{mot} = 600 \times 15,6/4 = 2340$
Couple. $c_{mot} = \frac{m_{m}g}{2\pi\eta} \cdot \frac{pas}{K}$ ; si $pas$ est en mm $\cdot$ t $r^{-1}$ et $m_{m}g$ en N, le résultat est directement en

N $\cdot$ mm :
$X_{c} = \frac{m_{m} g}{2\pi \eta} = \frac{40 \times 9,81}{2\pi \times 0,75} = \frac{392,4}{4,71} =\Rightarrow X_{c} \simeq 83$

(vérification : $c_{mot} = 83 \times 4/15,6 \simeq 21$ N $\cdot$ mm $\checkmark$). $\square$

**Commentaire du correcteur.** Question purement d'homogénéité, redoutable parce qu'elle
n'est pas « physique ». La méthode sûre consiste à repartir de l'expression en unités SI et à convertir
u $\rightarrow$ nemsienuulteef;olies à $2\pi$ ladfiisnp.aLraeîtfadcete $X$ ur $1$ p $2$ a $0$ rc $=$ e q $2$ u $\times$ e l $6$ e $0$ rcéosumlbtainteeslta dceomurasnedtéoteanleto $2$ u $hr_{m}$ s petarlempiansustaegeetsnecoonndene
$\omega$
rad $\cdot s^{-1}$, mais il subsiste dans $X_{c}$ où le couple reste lié à des radians. Une copie qui laisse $2\pi$ dans
$X_{\omega}$ se trompe d'un facteur $6,28$.

**Question 55**

**Stratégie.** Confronter point par point les besoins calculés en Q53–Q54 aux caractéristiques des
tableaux 1 et 2 de l'annexe M.

**Rédaction.**

Critère Besoin calculé Capacité (annexe M) Verdict
Vitesse moteur $2340$ tr $\cdot$ mi $n^{-1} 4000$ tr $\cdot$ mi $n^{-1}$ (nominale) OK, marge $\simeq 70\%$
Couple moteur $21$ N $\cdot$ mm $29,5$ N $\cdot$ mm (nominal) OK, marge $\simeq 40\%$
Puissance $5,2$ W $10$ W OK, marge $\simeq 90\%$
Couple de démarrage $> 21$ N $\cdot$ mm $150$ N $\cdot$ mm OK, démarrage en charge assuré
Réduction $k = 15,6$ retenu $k = 15,6$ (GPX 22, 2 étages) cohérent
Couple en sortie de réducteur $\simeq 270$ N $\cdot$ mm $700$ N $\cdot$ mm permanent OK, marge $\simeq 160\%$
Rendement $\eta = 0,75$ global $81\%$ (réducteur seul) cohérent (courroie $+$ vis $\simeq 93\%$)

Le couple en sortie de réducteur se calcule par $c_{sortie} = c_{mot} \times k \times \eta_{red} \simeq 21 \times 15,6 \times 0,81 \simeq$
$270$ N $\cdot$ mm, bien inférieur aux $700$ N $\cdot$ mm admissibles en permanence.

L'ensemble DCX 22 L + GPX 22 + codeur 1024 imp/tr convient : tous les critères sont satisfaits avec marge

$\square$

**Commentaire du correcteur.** « Justifier » signifie ici : construire un tableau besoin/capacité
et le commenter, pas écrire « le moteur est assez puissant ». Le critère le plus souvent oublié est
le couple permanent admissible en sortie de réducteur : le moteur peut très bien tenir alors que le
réducteur casse. Deuxième oubli fréquent : vérifier la cohérence du rendement global $\eta = 0,75$ avec
les $81\%$ du réducteur — le solde ( $0,75/0,81 \simeq 0,93$) doit être imputé à la courroie et à la vis, ce qui
n'est plausible que pour une vis à billes ; avec une vis trapézoïdale, le rendement chuterait à $0,3$– $0,5$
et le dimensionnement serait à refaire. Signaler cette hypothèse implicite est une vraie plus-value.

**Question 56**

**Stratégie.** Propager la résolution du codeur et le jeu angulaire du réducteur jusqu'à la translation
de la masse, en utilisant la même chaîne cinématique qu'en Q52.
**Rédaction.** Résolution du codeur. Le codeur est monté sur le moteur, en amont du réducteur.
Une impulsion correspond à $1/N_{imp}$ tour moteur, soit $1/(k N_{imp})$ tour en sortie de réducteur, donc
(avec $r_{m} = r_{r}$) $1/(k N_{imp})$ tour de vis :

$\Delta z_{cod} = \frac{pas}{kN_{imp}} = \frac{4}{15,6 \times 1024} = \frac{4}{15974} =\Rightarrow \Delta z_{cod} \simeq 2,5 \times 10^{-4} mm = 0,25 \mu m$

Jeu du réducteur. Le jeu angulaire de $1^{\circ}$ se situe en sortie de réducteur, donc directement sur l'arbre
récepteur, puis sur la vis :

$\Delta z_{red} = pas \times \frac{1^{\circ}}{360^{\circ}} = \frac{4}{360} =\Rightarrow \Delta z_{red} \simeq 1,1 \times 10^{-2} mm = 11 \mu m$

Préconisation. Le jeu du réducteur est environ $45$ fois plus grand que la résolution du codeur :
c'est lui, et lui seul, qui limite la précision de positionnement. Améliorer le codeur (passer à $4096$
impulsions, ou exploiter la quadrature) ne servirait strictement à rien. Il faut :
1. soit choisir un **réducteur à jeu réduit** (train épicycloïdal précontraint, réducteur harmonique
ou à jeu $< 5^{\prime}$), ce qui diviserait $\Delta z_{red}$ par $10$ à $20$;

2. soit **déplacer la mesure en aval du jeu** : monter le codeur sur l'arbre récepteur (après le
réducteur), ou mieux, mesurer directement la position de la masse par une règle linéaire — le jeu
se retrouve alors à l'intérieur de la boucle d'asservissement et se trouve rattrapé;
3. soit **précharger la transmission** (ressort de rappel sur la masse, écrou à rattrapage de jeu),
de sorte que le jeu soit toujours pris dans le même sens et devienne une erreur systématique,
corrigeable par étalonnage.
$\square$

**Commentaire du correcteur.** L'erreur de raisonnement la plus fréquente est de diviser aussi le
jeu du réducteur par $k$ : le jeu est spécifié en sortie, il ne se réduit pas. Un moyen mnémotechnique :
le codeur est en amont, donc son incertitude est divisée par la réduction (c'est un avantage); le
jeu est en aval, il n'est pas divisé (c'est un inconvénient). La conclusion attendue n'est pas « il
faut un meilleur codeur » mais bien l'inverse — et c'est tout l'intérêt pédagogique de la question.
Reste une limite honnête de cette copie : faute de valeur numérique pour $I_{GZ}$, on ne peut pas
convertir $\Delta z_{red} = 11 \mu$ m en une erreur résiduelle sur $\psi$ (celle-ci vaut $\delta\psi = L^{2}\Omega^{2}m_{m} \Delta z_{red}/(EI_{GZ})$)
et donc vérifier que le budget de $4,5$ mrad est tenu; on peut seulement affirmer que la sensibilité est
proportionnelle à $\Delta z_{red}$, ce qui suffit à hiérarchiser les préconisations.
## Bilan de l'étude

Exigence Grandeur évaluée Résultat Verdict
1.1.1.0 (gamme $100g$) $\Omega_{max} 31,6$ rad $\cdot s^{-1}$ ( $302$ tr $\cdot$ mi $n^{-1}$) atteignable
1.4.3.1 ( $95\%$ en $< 50$ s) $C_{m}$ minimal $475$ N $\cdot$ m 4 moteurs conviennent
1.3.2.1 (défaut $50$ g) $\Delta F 0,65$ N sur $4900$ N capteur FSH04173
Durée de vie pivot $L_{A} 224$ Mtr $\simeq 4,5$ ans juste suffisant
1.1.1 (précision, centrifuge) $e_{\Gamma}^{0} 12$ ppm **non conforme** ( $> 10$ ppm)
1.1.1 (précision, thermique) $e_{\Gamma}^{th} 100$ ppm à $\Delta T = 10^{\circ}$ C **non conforme**
1.1.1 (précision, flexion) $\psi_{lim} 4,5$ mrad corrigeable par masselotte
Dispositif correcteur $z_{m} -72$ mm ( $< h_{m} = 100$ mm) réalisable si $\Omega \geq 20$ rad $\cdot s^{-1}$

**Conclusion d'ensemble.** La centrifugeuse CTR-20 satisfait sans difficulté les exigences de gamme
(accélération jusqu'à $100g$), de cadence (montée en régime en moins de $50$ s avec un moteur de
$475$ N $\cdot$ m) et de sécurité (détection d'un déséquilibre de $50$ g par un capteur d'effort placé sur un
pied, à condition d'exploiter le caractère périodique du signal). En revanche, l'exigence de précision
à $10$ ppm n'est pas tenue en l'état : l'allongement centrifuge du bras coûte déjà $12$ ppm, et une
dérive thermique de $10 \circ$ C en coûte $100$. La partie IV n'attaque qu'un troisième poste, la rotation
parasite du plateau, qu'un dispositif à masselotte mobile annule effectivement au-delà de $20$ rad $\cdot s^{-1}$.
Un système conforme exigerait donc, en plus de ce dispositif, une instrumentation en température
du bras et une correction logicielle de la consigne de vitesse — c'est la réponse attendue à la question
40, et c'est aussi la morale du sujet : à ce niveau de précision, la mécanique seule ne suffit plus, il
faut mesurer et compenser.
