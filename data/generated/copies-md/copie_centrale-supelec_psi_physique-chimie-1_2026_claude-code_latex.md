# Copie — Physique-chimie 1

Concours Centrale-Supélec, session 2026 — filière PSI, épreuve de 4 heures
Transferts, mesures et stockage d'énergie électrique

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
PCSI et de PSI : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question — hypothèses oubliées, cas dégénérés, erreurs
de calcul classiques — et n'attribuent aucune statistique ni aucune remarque à un rapport.

**Thème et fil directeur.** Le sujet suit une seule grandeur, la puissance électrique, sur les trois
moments de sa vie : la transférer, la mesurer, la stocker. La partie A pose la question du transfert
filaire optimal (adaptation d'impédance, puis transfert résonnant). La partie B supprime le fil :
couplage capacitif — qui est en réalité un problème d'électrostatique du condensateur plan avec effets
de bord et d'exploitation d'une régression — puis couplage magnétique par inductance mutuelle. La
partie C réalise la multiplication $u \times i$ nécessaire à un wattmètre, d'abord par effet Hall (physique
des porteurs de charge, circuit magnétique, cristallographie du semi-conducteur), ensuite par voie
numérique (échantillonnage, modulation de largeur d'impulsion, ALI). La partie D est la partie
chimie : l'accumulateur lithium-air, de la stabilité thermodynamique du lithium dans l'eau au
dimensionnement d'une batterie de véhicule.

**Note de lecture.** Les quatre parties sont indépendantes, et à l'intérieur de chacune les blocs le sont
largement : la partie BII (couplage magnétique) ne suppose rien de BI, la partie CII (le cristal)
rien de CI. Les seules chaînes de dépendance réelles sont courtes et il faut les identifier avant de
commencer :
•• QQer17re $\rightarrow$ u $\rightarrow$ r sQQu48r ( $Q\rightarrow$ msêQem9per $\rightarrow$ oopptaQigme1i0sjua:stqitouon'u,àteeQnl1ar0ése;olupsu-pisaretniecoAmIpIlteixeen)tpàuilsa Qfo5nc;tion de transfert de Q7 ; une

•• QQ1162 $\rightarrow\rightarrow$ QQ1174 ( $\rightarrow$ il fQau18t $C$; $0$ pour exploiter la loi d'échelle) ;

••• QQQ312597 e $\rightarrow\rightarrow$ t QQQ232960 $\rightarrow$ e $\rightarrow$ t QQQ332811/;;QQQ233293 $\rightarrow\rightarrow\rightarrow$ QQQ234340;; $\rightarrow$ Q41 $\rightarrow$ Q42.

Quatre questions portent un numéro souligné : **Q18, Q23, Q34, Q42**. L'énoncé indique qu'elles
demandent une prise d'initiative, que « le barème valorise », et qu'il faut « expliciter clairement la
démarche, les choix et les illustrer, le cas échéant, par un schéma » : sur ces quatre-là, écrire les
hypothèses retenues fait partie de la réponse. Enfin, le préambule de l'énoncé fournit un résultat
mathématique tout fait — la fonction $f(x) = x/(x^{2}+2kax+a^{2})$ est maximale en $x = a$ pour $k > -1$
— qui n'a qu'un seul emploi dans le sujet, la **Q4** : c'est un indice, pas une décoration.

## Partie A — Transfert filaire

**I — Adaptation d'impédance**

**Q1**

**Stratégie.** Circuit à une maille en régime continu : on exprime le courant, puis la puissance reçue
par $r_{e}$, et on étudie cette fonction de $r_{e}$ à $e_{0}$ et $r_{i}$ fixés.
**Rédaction.** La maille unique donne $i = \frac{e_{0}}{r_{i} + r_{e}}$. La puissance fournie au récepteur est celle

dissipée dans $r_{e}$ :
$2 2$
$P_{g} = r_{e} i = \frac{r_{e} e_{0}}{(r_{i} + r_{e})^{2}}$

Étudions $P_{g}$ en fonction de $r_{e} \in]0,+\infty[$ :

$2 2 2$
$\frac{dP_{g}}{dr_{e}} = e_{0} \frac{(r_{i} + r_{e}) - r_{e} \cdot 2(r_{i} + r_{e})}{(r_{i} + r_{e})^{4}} = e_{0} \frac{r_{i} - r_{e}}{(r_{i} + r_{e})^{3}}.$

Cette dérivée est strictement positive pour $r_{e} < r_{i}$, nulle en $r_{e} = r_{i}$, strictement négative au-delà :
$P_{g}$ présente donc un maximum, atteint pour

$2$
$r_{e} = r_{i}$ et $P_{g,max} = \frac{e_{0}}{4r_{i}}$

$\square$

**Commentaire du correcteur.** Question de prise en main, à traiter en quelques lignes. Deux
pièges seulement. Le premier : confondre la puissance fournie au récepteur ( $r_{e}i^{2}$) avec la puissance
délivrée par la source ( $e_{0}i$), qui, elle, est décroissante en $r_{e}$ et n'admet aucun maximum intérieur —
la question dit bien « fournie par le générateur au récepteur ». Le second : conclure au maximum
sans étudier le signe de la dérivée (annuler une dérivée ne prouve pas un maximum). Le résultat
$P_{g,max} = e_{0}^{2}/4r_{i}$ sera le point de contrôle de la Q4 : on doit le retrouver dans le cas particulier
$\varphi_{e} = 0$.

**Q2**

**Rédaction.** Le circuit est une maille unique d'impédance totale $Z_{i} + Z_{e}$ ; le récepteur constitue un
diviseur de tension :
$i_{e} = \frac{e}{+} , u_{e} = Z_{e} i_{e} = \frac{Z_{e}}{+} e$
$Z_{i} Z_{e} Z_{i} Z_{e}$

$\square$

**Commentaire du correcteur.** Rien de plus qu'une loi des mailles en notation complexe, mais
l'énoncé exige des amplitudes complexes : écrire $u_{e} = Z_{e}i_{e}$ avec des modules serait faux dès la
question suivante, où c'est le déphasage $\varphi_{e}$ qui porte toute la physique.

**Q3**

**Stratégie.** La puissance moyenne consommée en régime sinusoïdal forcé ne dépend que de la partie
résistive de l'impédance : $P = \mathcal{R}e(Z_{e})I_{e,eff}^{2}$. On calcule ensuite $I_{e,eff}$ à partir de Q2, ce qui impose
de développer $\vert Z_{i} + Z_{e}\vert^{2}$.

**Rédaction.** La puissance moyenne reçue par un dipôle d'impédance $= Z_{e}e^{j\varphi e}$ parcouru par
$\frac{Z_{e}}{Z_{e}}$
un courant de valeur efficace $I_{e,eff}$ vaut $P_{a} = U_{e,eff}I_{e,eff} cos\varphi_{e}$ avec $U_{e,eff} = I_{e,eff}$, d'où

$P_{a} = Z_{e} cos\varphi_{e} I_{e,eff}^{2}$

Par ailleurs $I_{e,eff} = \frac{E_{0,eff}}{\vert Z_{i} + Z_{e}\vert}$ et

$\vert Z_{i} + Z_{e}\vert^{2} = \bigl(Z_{i} cos\varphi_{i} + Z_{e} cos\varphi_{e}\bigr)^{2} + \bigl(Z_{i} sin\varphi_{i} + Z_{e} sin\varphi_{e}\bigr)^{2} = Z_{i}^{2} + Z_{e}^{2} + 2Z_{i}Z_{e} cos(\varphi_{e} - \varphi_{i}),$

en utilisant $cos\varphi_{i} cos\varphi_{e} + sin\varphi_{i} sin\varphi_{e} = cos(\varphi_{e} - \varphi_{i})$. Finalement

$2$
$P_{a} = \frac{E_{0,eff} Z_{e} cos\varphi_{e}}{Z^{2} + Z^{2} + 2Z_{i}Z_{e} cos(\varphi_{e} - \varphi_{i})}$

$i e$

$\square$

**Commentaire du correcteur.** Le facteur $cos\varphi_{e}$ n'est pas décoratif : une impédance purement
réactive ( $\varphi_{e} = \pm\pi/2$) ne consomme rien en moyenne. L'erreur classique consiste à écrire $P_{a} =$
$U$ sla' $a^{e}q^{,}j^{e}$ u $o^{ff}$ eu $Il^{e}$ lt $e^{,}e^{e}n^{ff}$ l'tésnaponanss)cf.éaclNetesoutiermrdpqeouspeeuldiesèsssavnlaecleep,uréorsaumeàffibouculaebc.eliserévleitdenotubtloeupsrloedsufiatctdeaunrss $\vert^{\frac{Z_{i}}{1/}}2+$: $\frac{Z_{e}}{c'}\vert e^{2}$ st(lleas rmaiosdounlepsonuer

**Q4**

**Stratégie.** Avec $\varphi_{i} = -\varphi_{e}$, l'expression de Q3 devient exactement la fonction $f$ fournie en
préambule, à condition de lire $Z_{e}$ comme la variable. On applique le résultat admis, puis on calcule
la puissance maximale et la puissance dissipée en interne pour conclure sur le rendement.
**Rédaction.** Avec $\varphi_{i} = -\varphi_{e}$, on a $cos(\varphi_{e} - \varphi_{i}) = cos2\varphi_{e}$ et

$P_{a} = E_{0,eff}^{2} cos\varphi_{e} \frac{Z_{e}}{Z^{2} + 2(cos2\varphi_{e})Z_{i} Z_{e} + Z^{2}}.$

$e i$
C'est la fonction $f(x) = \frac{x}{x^{2} + 2kax + a^{2}}$ du préambule, avec $x = Z_{e} \geqslant 0$, $a = Z_{i} > 0$ et $k = cos2\varphi_{e}$.

L'hypothèse $k > -1$ est bien vérifiée dès que $\varphi_{e} /= \pm\pi/2$, c'est-à-dire dès que le récepteur consomme
effectivement de la puissance (sinon $cos\varphi_{e} = 0$ et $P_{a} \equiv 0$). Le maximum est donc atteint en $x = a$ :

$Z_{e} = Z_{i}$ (et, avec $\varphi_{e} = -\varphi_{i}$, $Z_{e} = Z_{i}^{\ast}$)

Pour cette valeur, $Z_{e}^{2} + 2Z_{i}Z_{e} cos2\varphi_{e} + Z_{i}^{2} = 2Z_{i}^{2}(1 + cos2\varphi_{e}) = 4Z_{i}^{2} cos^{2} \varphi_{e}$, d'où

$2 2$
$P_{a,max} = \frac{E_{0,eff} Z_{i} cos\varphi_{e}}{4Z^{2} cos^{2} \varphi_{e}} =\Rightarrow P_{a,max} = \frac{E_{0,eff}}{4Z_{i} cos\varphi_{e}}$

$i$

La puissance dissipée dans l'impédance interne vaut $P_{diss} = \mathcal{R}e(Z_{i})I_{e,eff}^{2} = Z_{i} cos\varphi_{i} I_{e,eff}^{2}$ avec
$cos\varphi_{i} = cos(-\varphi_{e}) = cos\varphi_{e}$ et $I_{e,eff}^{2} = E_{0,eff}^{2}/(4Z_{i}^{2} cos^{2} \varphi_{e})$ :

$2$
$P_{diss} = \frac{E_{0,eff}}{4Z_{i} cos\varphi_{e}} = P_{a,max}$

Commentaire physique. À l'adaptation, le générateur dissipe en interne exactement autant qu'il
ne fournit au récepteur : le rendement énergétique vaut $\eta = 1/2$. Adapter maximise la puissance
transmise, pas le rendement. C'est pourquoi on adapte en télécommunications ou en instrumentation

(où le signal compte, pas la facture) et certainement pas en transport d'énergie, où l'on impose au
contraire $Z_{e} \gg Z_{i}$. $\square$

**Commentaire du correcteur.** Il faut résister à la tentation de dériver « à la main » : le
préambule fournit le résultat, l'utiliser en vérifiant ses hypothèses ( $x \geqslant 0$, $a > 0$, $k > -1$) est plus
rapide et plus sûr. Deux écueils : oublier que $\varphi_{i} = -\varphi_{e}$ impose $\mathcal{R}e( ) = Z_{i} cos\varphi_{e}$ (et non $Z_{i}$), et
$\frac{Z_{i}}{st}$
surtout omettre le commentaire demandé — l'égalité $P_{diss} = P_{a,max}$ e le but de la question, pas un
sous-produit. On contrôle enfin l'homogénéité et le cas particulier $\varphi_{e} = 0$ : on retrouve $E_{0,eff}^{2}/4Z_{i}$,
c'est-à-dire la Q1.

**Q5**

**Stratégie.** La condition d'adaptation obtenue en Q4 s'écrit $Z_{i} = Z_{e}^{\ast}$. Il suffit donc de calculer $Z_{e}$
à $f = 1$ kHz et d'en prendre le conjugué, puis de reconnaître les dipôles correspondants.
**Rédaction.** Le haut-parleur est modélisé par $r_{e}$ en série avec $\ell_{e}$ :
$Z_{e} = r_{e} + j\ell_{e}\omega, \omega = 2\pi f = 6,28 \times 10^{3}$ rad $\cdot s^{-1}, \ell_{e}\omega = 0,5 \times 10^{-3} \times 6,28 \times 10^{3} = 3,14 \Omega.$

L'adaptation impose $Z_{i} = Z_{e}^{\ast} = r_{e} - j\ell_{e}\omega$, soit une résistance en série avec un dipôle de réactance
$-\ell_{e}\omega$ : c'est un condensateur, de capacité $C_{i}$ telle que $\frac{1}{C_{i}\omega} = \ell_{e}\omega$ :

$C_{i} = \frac{1}{\ell_{e}\omega^{2}} = \frac{1}{0,5 \times 10^{-3} \times (6,28 \times 10^{3})^{2}} = 5,1 \times 10^{-5}$ F$.$

$Z_{i} = R_{i} + \frac{1}{jC_{i}\omega}$ avec $R_{i} = r_{e} = 6 \Omega$ (résistance) et $C_{i} = 51 \mu$ F (condensateur)

$\square$

$\frac{Z_{i}}{R}$
(générateur adapté)

$i = 6 \Omega C_{i} = 51 \mu$ F

$r_{e} = 6 \Omega$
$e Ze$
$\ell_{e} = 0,5$ mH

$f = 1$ kHz : $Z_{i} = Z_{e}^{\ast}$

Figure 1: Adaptation d'impédance sur un haut-parleur : l'impédance interne du générateur doit être
le conjugué de l'impédance d'entrée du récepteur, soit $6 \Omega$ en série avec $51 \mu$ F à 1 kHz.

**Commentaire du correcteur.** Trois pièges. (i) Écrire $=$ (mêmes dipôles, donc une
$\frac{Z_{i}}{re} \frac{Z_{e}}{on}$
bobine) : la condition est $Z_{e} = Z_{i}$ et $\varphi_{i} = -\varphi_{e}$, c'est-à-di la c jugaison — une bobine ne
compense pas une bobine. (ii) Écrire $C_{i} = 1/(\ell_{e}\omega)$ : l'homogénéité règle la question, il faut $\omega^{2}$.
(iii) L'adaptation obtenue n'est valable qu'à $f = 1$ kHz : le dire en une phrase est bienvenu, un
haut-parleur travaillant par nature sur toute une bande.

II — Transfert résonnant

**Q6**

**Rédaction.** L'énoncé précise que l'impédance interne du générateur est nulle : $= 0$. La condition
$\ast \frac{Z_{i}}{e R}$
d'adaptation $Z_{e} = Z_{i} = 0$ imposerait un récepteur d'impédance nulle, ce qu en parallèle avec

$C$ n'est jamais.

Non : le générateur étant idéal $(Z_{i} = 0),$ la condition $Z_{e} = Z_{i}^{\ast}$ n'est pas réalisée.

La notion perd d'ailleurs son objet : une source idéale impose sa tension quelle que soit la charge,
la puissance transférée n'est pas bornée et il n'y a plus d'optimum à chercher. $\square$

**Commentaire du correcteur.** Question courte, mais qui mérite une phrase de plus, car elle
éclaire toute la sous-partie : si l'on choisit d'incorporer la bobine de liaison au générateur (générateur
$\surd\frac{e}{C} \frac{Z_{e}}{\surd L}\frac{= -}{/C}$
équivalent de f.é.m$._{\frac{e}{L}}$ t d'impédance interne $jL\omega$), l'adaptation demanderait $jL\omega$. Or à la
pulsation $\omega_{0} = 1/$ et pour $Q \gg 1$, $= R/(1 + jRC\omega) \simeq 1/(jC\omega_{0}) = -j = -jL\omega_{0}$ : la
$\frac{Z_{e}}{es}$
résonance étudiée aux questions suivant est l'adaptation d'impédance approchée de ce générateur
équivalent. Le lien est à signaler, à condition de le poser comme une remarque et non comme la
réponse : la question porte sur le générateur tel que l'énoncé le définit, et pour lui la réponse est
non.

**Q7**

**Stratégie.** Le récepteur est $R$ en parallèle avec $C$ (figure 2), la bobine $L$ est en série : c'est un
diviseur de tension entre $jL\omega$ et l'impédance du parallèle. On identifie ensuite terme à terme avec
la forme imposée.
$\frac{1}{jC\omega}$
**Rédaction.** L'impédance du récepteur est $Z_{p} = \frac{R \cdot}{R +} = \frac{R}{1 + jRC\omega}$. Le générateur étant
$\frac{1}{jC\omega}$
idéal, le diviseur de tension donne

$H = \frac{u_{s}}{e} = \frac{Z_{p}}{\omega +} = \frac{R}{R + jL\omega (1 + jRC\omega)} = \frac{R}{R + jL\omega - LRC\omega^{2}} = \frac{1}{2}.$
$1 + j\frac{L\omega}{R} - LC\omega$
$jL Z_{p}$

L'identification avec $H = \frac{H_{0}}{1 + j -}$ donne
$\frac{\omega}{Q\omega0} \frac{\omega^{2}}{\omega_{0}^{2}}$

$\surd$
$H_{0} = 1 , \omega_{0} = \surd_{\frac{1}{LC}} , Q = \frac{R}{L\omega_{0}} = R \frac{C}{L}$

$\square$

**Commentaire du correcteur.** La topologie est décisive : si l'on lit (à tort) $R$ et $C$ en série, on
obtient $\frac{H}{.} = jRC\omega/(1 + jRC\omega - LC\omega^{2})$, dont le numérateur en $j\omega$ est incompatible avec la forme
imposée La forme imposée est donc arde-fou : elle vérifie la lecture du schéma. Attention aussi
$\frac{un g}{C/L}$
au facteur de qualité, qui est ici $R\surd$ (grand pour $R$ grande, contrairement au $RLC$ série) : c'est
le circuit « bouchon » alimenté à travers une inductance, et l'inversion des rôles est l'erreur la plus
fréquente sur ce montage.

**Q8**

**Stratégie.** Seule une résistance consomme en moyenne ; on écrit la puissance en fonction de $U_{s,eff}$,
puis on remplace $U_{s,eff} = \vert H\vert E_{0,eff}$.
**Rédaction.** Le condensateur ne consomme aucune puissance en moyenne (sa puissance
instantanée est la dérivée d'une énergie périodique, de moyenne nulle) : seule $R$ consomme. Comme
$u_{s}$ est précisément la tension aux bornes de $R$,

$2$
$P_{a} = \frac{U_{s,eff}}{R}$

Or $U_{s,eff} = \vert H\vert E_{0,eff}$ avec, d'après Q7 et $H_{0} = 1$,

$\vert H\vert^{2} = \frac{1}{\bigl( \bigr)^{2}}.$
$1 - \frac{\omega^{2}}{\omega^{2}} + \frac{\omega^{2}}{Q^{2}\omega^{2}}$

$0 0$
Donc
$2 2$
$P_{a} = \frac{E_{0,eff}}{R} \cdot \frac{1}{\Bigl( \Bigr)^{2}} = \frac{P_{a,0}}{\Bigl( \Bigr)^{2}}, P_{a,0} = \frac{E_{0,eff}}{R}$

$1 - \frac{\omega^{2}}{\omega_{0}^{2}} + \frac{\omega^{2}}{Q^{2}\omega_{0}^{2}} 1 - \frac{\omega^{2}}{\omega_{0}^{2}} + \frac{\omega^{2}}{Q^{2}\omega_{0}^{2}}$

$P$ v $o_{a}i_{,}t_{0}$ ds'iirnetcetrepmrèetnet:lac'seosutrlcae.puissance consommée à très basse fréquence, où $H \rightarrow 1$ et où le récepteu $\square$ r

**Commentaire du correcteur.** Le piège est de calculer la puissance par $P = \mathcal{R}e( )I^{2}$ avec le
$\frac{Z_{p}}{rs U}$
courant total : c'est correct mais bien plus long, et l'énoncé oriente explicitement ve $s_{,eff}$ (« en
fonction de $U_{s,eff}$ et d'un des paramètres du récepteur »). Répondre à la question telle qu'elle est
posée économise ici dix lignes de calcul. Ne pas oublier de justifier en une phrase que le condensateur
ne consomme rien : c'est ce qui est demandé par « quel dipôle du récepteur consomme de la puissance
? ».

**Q9**

**Stratégie.** En $x = \omega/\omega_{0} = 1$, la courbe réduite vaut exactement $Q^{2}$ : la lecture du graphe de
droite donne $Q$. Pour l'écart, on maximise le dénominateur en la variable $u = x^{2}$, ce qui évite toute
dérivation lourde.
**Rédaction.** Posons $x = \omega/\omega_{0}$ et $y = P_{a}/P_{a,0} = \frac{1}{(1 - x^{2})^{2} + x^{2}/Q^{2}}$.

Lecture de $Q$. En $x = 1$ : $y(1) = Q^{2}$. Le graphe de droite (agrandissement au voisinage de
$x = 1$) donne $y(1) \simeq 16$, d'où
$Q = 4$

Position du maximum. Avec $u = x^{2}$, le dénominateur $D(u) = (1-u)^{2} +u/Q^{2}$ est un trinôme en
$u$, de dérivée $D^{\prime}(u) = -2(1-u)+1/Q^{2}$, nulle pour $u^{\star} = 1- \frac{1}{2Q^{2}}$ ; $D$ étant un trinôme de coefficient

$\star \star \sqrt{2}$
dominant positif, $u$ est bien son minimum, donc le maximum de $y$. (Il faut $u > 0$, soit $Q > 1/$
: c'est la condition d'existence d'une résonance, ici largement vérifiée.) Donc

$\surd \surd$
$x_{max} = 1 - \frac{1}{2Q^{2}}$ et $\frac{\delta\omega}{\omega_{0}} = 1 - x_{max} = 1 - 1 - \frac{1}{2Q^{2}} Q\simeq_{\gg1} \frac{1}{4Q^{2}}.$

$\sqrt{1 - 1/32}$
Pour $Q = 4$ : $x_{max} = = 0,984$, soit

$\frac{\delta\omega}{\omega_{0}} \simeq \frac{1}{4Q^{2}} = 1,6 \times 10^{-2}$

ce qui est bien l'abscisse du maximum lue sur l'agrandissement ( $x \simeq 0,98$). L'écart décroît comme
$1/Q^{2}$ : plus la résonance est aiguë, plus son sommet est proche de $\omega_{0}$. On vérifie de même $y_{max} =$
$\frac{Q^{2}}{1 -} = 16,25$, en accord avec l'ordonnée maximale lue ( $\simeq 16,2$). $\square$
$\frac{1}{4Q^{2}}$

$x = 0,984$ ; $y = 16,25$
$15 \frac{max max}{0,9y_{max}}$

$0,a$
$P$
$/_{a} 10$
$P \pm4,2\%$
$=$
$y$
$5$

$0$
$0.4 0.6 0.8 1 1.2 1.4 1.6 1.8 2$
$x = \omega/\omega_{0}$

Figure 2: Puissance réduite $y(x)$ pour $Q = 4$ : maximum $y_{max} = 16,25$ en $x_{max} = 0,984$, et bande
dans laquelle la puissance reste supérieure à $90\%$ de son maximum ( $0,941 \leqslant x \leqslant 1,025$).

**Commentaire du correcteur.** Le point d'entrée est la valeur en $x = 1$, pas le maximum :
$y(1) = Q^{2}$ exactement, alors que $y_{max} = Q^{2}/(1-1/4Q^{2})$ n'est égal à $Q^{2}$ qu'approximativement. Lire
$Q \simeq 4$ à partir de $y_{max} \simeq 16,2$ marche ici, mais par chance. Piège de calcul : dériver en $x$ conduit
à une équation bicarrée où l'on perd facilement un facteur 2 ; le changement de variable $u = x^{2}$
transforme le problème en minimisation d'un trinôme, en trois lignes. Enfin, l'énonc $\surd$ é ande «
$\frac{dem}{1 - \epsilon}$
comment cet écart dépend-il de $Q$ ? Justifier » : il faut le développement limité $1 - \simeq \epsilon/2$,
pas une simple assertion.

**Q10**
$\sqrt{LC}$
**Stratégie.** Trois calculs indépendants puis une discussion. $L$ vient de $\omega_{0} = 1/$ ; $R$ vient de
la puissance maximale, en utilisant le facteur d'amplification $y_{max} = 16,25$ lu sur la figure 3 ; la
tolérance en fréquence vient de la bande à $-10\%$ calculée en Q9.
**Rédaction.** Inductance. Le transfert est maximal au voisinage de $\omega_{0} = 2\pi f_{0}$, d'où

$L = \frac{1}{C\omega^{2}} = \frac{1}{20 \times 10^{-12} \times (2\pi \times 2,00 \times 10^{5})^{2}} =\Rightarrow L = 3,2 \times 10^{-2}$ H $= 32$ mH

$0$

Résistance. En se plaçant dans les conditions de la figure 3 ( $Q = 4$), la puissance au sommet
vaut $P_{a,max} = y_{max}P_{a,0} = 16,25E_{0,eff}^{2}/R$, d'où

$2$
$R = \frac{16,25E_{0,eff}}{P_{a,max}} = \frac{16,25 \times (100)^{2}}{1,0 \times 10^{3}} =\Rightarrow R \simeq 1,6 \times 10^{2} \Omega$

$\sqrt{P_{a,max}R} 2$
Contrôle : la tension aux bornes de $R$ vaut alors $U_{s,eff} = = 4,0 \times 10$ V, soit exactement
$QE_{0,eff} = 4 \times 100$ V — c'est bien la surtension de résonance attendue.
Tolérance en fréquence. On cherche la bande telle que $y \geqslant 0,9y_{max}$. Au voisinage du sommet,
en posant $x = 1 + \epsilon$ avec $\vert\epsilon\vert \ll 1$ : $1 - x^{2} \simeq -2\epsilon$ et $D \simeq 4\epsilon^{2} + 1/Q^{2}$, tandis que $D_{min} \simeq 1/Q^{2}$, donc

$\surd -_{2}$
$\frac{y}{y_{max}} \simeq \frac{1}{1 + 4Q^{2}\epsilon^{2}} \geqslant 0,9 \Leftarrow\Rightarrow \vert\epsilon\vert \leqslant \frac{1}{2Q} \frac{1}{9} = \frac{1}{6Q} = 4,2 \times 10 .$

(La résolution numérique exacte donne $0,941 \leqslant x \leqslant 1,025$, soit la même demi-largeur $4,2 \times 10^{-2}$.)
D'où
$\vert\frac{\delta f}{f_{0}}\vert \leqslant \frac{1}{6Q} = 4,2 \% , \vert\delta f\vert \leqslant 8$ kHz

Discussion et solution proposée. Comme $f_{0} = \frac{1}{2\pi}\sqrt{LC}$, une dérive de $C$ déplace la résonance de

$\frac{\delta f_{0}}{f_{0}} = -\frac{1}{2} \frac{\delta C}{C}$ : la tolérance de $4,2\%$ sur la fréquence n'est tenue que si $C$ est stable à $8,4\%$ près.

Une capacité « susceptible de grandes variations » — ce qui est le cas d'un couplage capacitif dont la
géométrie change, cf. partie B — fait donc sortir le système de la résonance et effondrer la puissance
transmise (à $x = 0,9$, $y$ n'est plus que de $5$ au lieu de $16$, soit un facteur 3). Deux remèdes, non
exclusifs :
• asservir la fréquence du générateur à la résonance du récepteur (détection du maximum de
puissance ou de l'annulation du déphasage, par boucle à verrouillage de phase) : c'est la solution
retenue dans les chargeurs à couplage résonnant ;
• accorder le circuit en ajoutant une capacité variable commandée qui maintient $LC\omega^{2} = 1$ ; à
défaut, abaisser $Q$ (diminuer $R$), ce qui élargit la bande mais réduit d'autant la puissance maximale
: la largeur relative de bande est en $1/Q$ et le gain de puissance en $Q^{2}$.
$\square$

**Commentaire du correcteur.** Deux avertissements. (i) Les données numériques de cette
question sont surdéterminées : si l'on impose en outre $Q = R\surd C/L = 4$ avec $L = 32$ mH et
$C = 20$ pF, on trouve $R = Q\surd L/C = 1,6\times10^{5} \Omega$ et une puissance maximale de $1$ W, non de $1$ kW.
Les trois exigences (résonance à 200 kHz avec $C = 20$ pF, allure de la figure 3, puissance de 1 kW
sous 100 V) ne sont donc pas simultanément réalisables ; la rédaction ci-dessus suit l'énoncé, qui
prescrit de « se placer dans les conditions de la figure 3 », donc d'utiliser $Q = 4$ et le facteur $16,25$, et
le contrôle $U_{s,eff} = QE_{0,eff} = 400$ V confirme que c'est la lecture cohérente. Signaler l'incompatibilité
en une phrase est ce que l'on attend d'une copie qui contrôle ses résultats ; s'y arrêter serait une
perte de temps. (ii) La bande à $-10\%$ n'est pas la bande passante à $-3$ dB : ici le critère porte sur
$P/P_{max} = 0,9$ et non $0,5$, ce qui donne $1/(6Q)$ et non $1/(2Q)$. Enfin, la dernière question appelle
une vraie proposition technique : « asservir la fréquence » est la réponse attendue, pas « choisir un
meilleur condensateur ».
## Partie B — Transfert d'énergie sans contact

**I — Couplage capacitif**

**Q11**

**Stratégie.** Le champ est orthogonal aux équipotentielles et orienté vers les potentiels décroissants
; sa norme se lit sur l'espacement local : $\Vert E\vec\Vert \simeq \Delta V/\Delta n$ avec $\Delta V = 10$ V. On exploite en outre la
symétrie du dispositif : l'axe $x = 0$ est un axe de symétrie de la distribution, donc $E\vec$ y est vertical.

**Rédaction.** L'armature inférieure est au potentiel $+V_{0} = +100$ V, la supérieure à $-V_{0} = -100$ V
; le plan $y = 0$ est l'équipotentielle $V = 0$. Le champ est donc dirigé, en tout point, du bas vers
le haut à l'intérieur, et il « rayonne » à l'extérieur en sortant de l'armature positive pour rejoindre
l'armature négative.
Point $A(0; 3,5$ cm$)$, entre les armatures. Les équipotentielles y sont des droites horizontales
régulièrement espacées : les neuf équipotentielles $-10$ V à $-90$ V se répartissent entre le plan
médian ( $V = 0$, en $y = 0$) et l'armature supérieure ( $V = -100$ V, en $y = +5,5$ cm), ce qui fait dix
intervalles égaux, soit $\Delta n = 0,55$ cm pour $\Delta V = 10$ V. Le champ est vertical, dirigé selon $+\vec{u}_{y}$ (vers
les potentiels décroissants), et

$\Vert E\vec(A)\Vert \simeq \frac{10}{0,55 \times 10^{-2}} = 1,8 \times 10^{3}$ V $\cdot m^{-1}$

ce qui est bien le champ uniforme $2V_{0}/d = 200/0,11 = 1,8 \times 10^{3}$ V $\cdot m^{-1}$.

Point $C (0; -9,3$ cm$)$, sous l'armature positive. $C$ est situé entre les équipotentielles $+90$ V
( $y \simeq -8,0$ cm) et $+80$ V ( $y \simeq -11,0$ cm), distantes de $\Delta n \simeq 2,8$ cm :

$\Vert E\vec(C)\Vert \simeq \frac{10}{2,8 \times 10^{-2}} = 3,6 \times 10^{2}$ V $\cdot m^{-1}$

soit environ cinq fois moins qu'entre les armatures. Le potentiel décroissant quand on s'éloigne de
l'armature positive, $E\vec(C)$ est vertical dirigé vers le bas ($-\vec{u}_{y}$) ; $C$ étant sur l'axe de symétrie, la ligne
de champ qui y passe est la demi-droite verticale issue de la face externe de l'armature positive.
Point $B (30; 2,4$ cm$)$, à l'extérieur, au-delà du bord. Les équipotentielles y sont fortement
inclinées (elles contournent le bord de l'armature) ; $E\vec(B)$ leur est perpendiculaire et pointe vers
le haut et vers la gauche, avec une norme du même ordre qu'en $C$, soit quelques centaines de
V $\cdot m^{-1}$. La ligne de champ qui passe par $B$ part de la face inférieure de l'armature $+V_{0}$, contourne
le bord et remonte vers la face supérieure de l'armature $-V_{0}$. $\square$

$y$ (cm)

$10$
armature $-V_{0} = -100$ V
$\frac{E\vec}{A E\vec(A)}$
$(B)$
$B$
$0 V = 0$

$-10 C$
armature $+V_{0} = +100$ V $E\vec(C)$

$x$ (cm)

Figure 3: Document réponse Q11 : champ électrique en $A$, $B$ et $C$ et lignes de champ associées.
Entre les armatures, le champ est uniforme et vertical ( $1,8$ kV $\cdot m^{-1}$) ; à l'extérieur il subsiste un
champ de fuite, cinq fois plus faible en $C$, qui contourne les bords.

**Commentaire du correcteur.** Trois fautes guettent. (i) Orienter $E\vec$ des potentiels croissants
vmeorsntlee,s edtécbreoaisuscaonutps edset lcaoprèiegsled(e $E\vec$ ssi $=$ ne$-$ nt$-$ g$-$ rl'a $\rightarrow$ idnv $V$ er)s:eipcialr'ahrambaittuudree.d(uiib)asAeffistrmpoesritqiuvee,lleecchhaammpp einstténriueluàr

l'extérieur : c'est vrai du condensateur idéal infini, faux ici, et la figure le montre — c'est d'ailleurs
tout l'objet de la Q13. (iii) Donner une valeur numérique sans relever l'échelle : l'énoncé fournit
$\Delta V = 10$ V entre deux équipotentielles voisines et une graduation en centimètres, il faut mesurer
$\Delta n$ sur la figure et non l'estimer. Le contrôle est immédiat entre les armatures : la lecture doit
redonner $2V_{0}/d$.

**Q12**

**Stratégie.** On identifie l'énergie du condensateur calculée de deux façons : par la densité volumique
d'énergie électrique intégrée sur le volume inter-armatures, et par la formule $\frac{1}{2}C_{0}U^{2}$.

**Rédaction.** La densité volumique d'énergie électrique est

$2$
$u_{E} = \frac{\epsilon_{0}E}{2}$

Le champ étant supposé uniforme, de norme $E = U/d$ (avec $U = 2V_{0}$ la tension entre armatures),
et localisé dans le volume $\ell^{2}d$ :

$U_{E} = u_{E} \ell^{2}d = \frac{\epsilon_{0}}{2} \frac{U^{2}}{d^{2}} \ell^{2}d = \frac{1}{2} \bigl(\frac{\epsilon_{0}\ell}{d}^{2}\bigr)U^{2}.$

Par identification avec $U_{E} = \frac{1}{2}C_{0}U^{2}$ :

$C_{0} = \frac{\epsilon_{0} \ell}{d}$ soit $C_{0} = \frac{8,85 \times 10^{-12} \times (0,48)^{2}}{0,11} = 1,85 \times 10$ F $= 18,5$ pF
$2 -11$

$\square$

**Commentaire du correcteur.** La question demande une déduction de $C_{0}$ à partir de l'énergie,
pas le rappel de la formule du condensateur plan : sauter l'étape énergétique, c'est ne pas répondre.
Attention à l'unité de $\ell$ et $d$ (centimètres dans l'énoncé, mètres dans le calcul) : l'erreur de facteur
$10^{4}$ sur $\ell^{2}$ est immédiate. La valeur trouvée, quelques dizaines de picofarads pour des armatures de
0,5 m de côté distantes de 11 cm, est un ordre de grandeur à connaître.

**Q13**

**Stratégie.** On compare les énergies emmagasinées à tension imposée : la figure montre du champ
hors du volume inter-armatures, donc de l'énergie en plus.
**Rédaction.** À tension $U = 2V_{0}$ fixée, la carte des équipotentielles montre deux choses : entre
les armatures, le champ reste essentiellement uniforme et égal à $U/d$ (les équipotentielles y sont
horizontales et régulièrement espacées) ; à l'extérieur, il subsiste un champ de fuite non nul (les
équipotentielles $\pm90$ V, $\pm80$ V, ... s'y prolongent), qui stocke lui aussi de l'énergie $\epsilon_{0}E^{2}/2$ par
unité de volume, positive. L'énergie réelle est donc strictement supérieure à celle du modèle idéal :
$U_{E,réel} > U_{E,idéal} = \frac{1}{2}C_{0}U^{2}$. Or $C_{réel} = 2U_{E,réel}/U^{2}$, d'où

$C_{réel} > C_{0}$

$\square$

**Commentaire du correcteur.** L'argument énergétique est le plus court et il réutilise la Q12
; l'argument en termes de charges (les lignes de champ qui sortent par les bords partent de charges
supplémentaires portées par les armatures, donc $Q > C_{0}U$) est aussi recevable, à condition d'être
mené à tension imposée. Ce qu'il ne faut pas faire : invoquer vaguement « les effets de bord
augmentent la surface utile » — c'est une image, pas une justification, et l'énoncé demande de se
fonder sur la figure.

**Q14**

**Stratégie.** La loi proposée est une loi de puissance : le passage au logarithme la linéarise, et les
deux paramètres de la droite de régression donnée dans la légende fournissent directement $\beta$ (pente)
et $\kappa$ (exponentielle de l'ordonnée à l'origine).
**Rédaction.** De $C_{réel} = C_{0} \bigl(1 + \kappa(d/\ell)^{\beta}\bigr)$ on tire $\frac{C_{réel} - C_{0}}{C_{0}} = \kappa\bigl(\frac{d}{\ell}\bigr)^{\beta}$, puis, en prenant le

logarithme népérien,
$ln \frac{C_{réel} - C_{0}}{C_{0}} = ln\kappa + \beta ln \frac{d}{\ell},$

$\{ \}_{y}\{ \} \{\}_{x}\{\}$

qui est bien affine en $x$. L'identification avec la droite de régression $y = 0,927x + 0,819$ donne

$\beta = 0,93$ et $\kappa = e^{0,819} = 2,3$

Pour le condensateur de la figure 5, $d/\ell = 11/48 = 0,229$ et $(d/\ell)^{\beta} = e^{0,927ln0,229} = 0,255$, d'où

$C_{réel} = C_{0} (1 + 2,27 \times 0,255) = 1,58C_{0} = 1,58 \times 18,5$ pF $=\Rightarrow C_{réel} \simeq 29$ pF

L'écart au modèle idéal atteint ici $58\%$ : pour $d/\ell \simeq 0,23$, le condensateur est loin d'être « plan
infini », et l'on vérifie au passage $C_{réel} > C_{0}$ (Q13). $\square$

**Commentaire du correcteur.** Le piège est de lire $\kappa = 0,819$ : l'ordonnée à l'origine est $ln\kappa$,
pas $\kappa$. Piège symétrique en physique : $\beta \simeq 0,93$ est proche de 1 mais ne vaut pas 1 ; on garde
la valeur ajustée. Enfin l'application numérique demande $C_{0}$, donc la Q12 : une erreur sur $C_{0}$ se
propage ici, d'où l'intérêt du contrôle d'ordre de grandeur ( $C_{réel}$ de quelques dizaines de pF).

**Q15**

**Stratégie.** La méthode de Monte-Carlo consiste à simuler $N$ jeux de mesures compatibles avec les
incertitudes-types, à refaire la régression sur chacun, puis à prendre la moyenne et l'écart-type des
paramètres obtenus. Le seul point délicat est le lien entre la demi-largeur d'un tirage uniforme et
l'incertitude-type qu'il doit représenter.
**Rédaction.** Les données ne fournissent que `np.random.uniform(a,b)` : les $\surd$ rages sont
$\frac{ti}{3}$
uniformes sur $[a,b]$. Une variable uniforme sur $[y_{j} - \Delta,y_{j} + \Delta]$ a pour écart-type $\Delta/\sqrt{3}$ ; pour que
cet écart-type soit l'incertitude-type $u_{y}$, il faut donc prendre la demi-largeur $\Delta = u_{y}$ . Les lignes
19 à 21 s'écrivent :

`19 for j in range(len(x)):`
```
20 Y_i.append(np.random.uniform(y[j]-u_y*np.sqrt(3),
y[j]+u_y*np.sqrt(3)))
21 a_i,b_i = np.polyfit(x,Y_i,1)
```
(la boucle parcourt les dix mesures ; `np.polyfit(x,Y_i,1)` renvoie le couple pente/ordonnée à
l'origine de la régression du jeu simulé, conformément aux spécifications fournies).
Justification des lignes 30 et 31. On a $\kappa = e^{b}$ où $b$ est l'ordonnée à l'origine. La valeur retenue
pour $b$ est la moyenne `b_m` des $N$ tirages ; comme l'exponentielle est régulière et que la dispersion
relative de $b$ est faible ( $u_{b} \ll 1$), on peut linéariser autour de `b_m` :

$\kappa = e^{b} \simeq e^{bm} (1 + (b - b_{m})),$

$\kappa_{m} = e^{bm}$ (ligne 30)$, u_{\kappa} = \vert\frac{d\kappa}{db}\vert u_{b} = e^{bm}u_{b} = \kappa u_{b}$ (ligne 31)$.$

Autrement dit, l'incertitude absolue sur $b$ devient l'incertitude relative sur $\kappa$ : $u_{\kappa}/\kappa = u_{b}$. Pour $\beta$,
aucune transformation n'est nécessaire puisque $\beta = a$ : la moyenne et l'écart-type des pentes sont
directement ceux de $\beta$ (ligne 35). $\square$

**Commentaire du correcteur.** La faute qui c $\surd$ o e le plus cher est de tirer uniformément sur
$\frac{ût}{3}$
$[y_{j} - u_{y}, y_{j} + u_{y}]$, c $\surd$'e t-à-dire d'oublier le facteur dans la demi-largeur : on simule alors une
$\frac{s}{3}$
incertitude-type $u\surd_{y}$ , soit $0,029$ au lieu de $0,05$, et les incertitudes finales sont sous-estimées de
$\frac{/}{3}$
$42\%$. Le facteur est le point de la question. Deuxième attention : c'est bien la liste simulée `Y_i`
qui doit être passée à `polyfit`, pas `y` — sans quoi les $N$ régressions sont identiques et les écarts-types
nuls. Troisième : `np.std(a,ddof=1)` (déjà écrit, ligne 26) correspond à l'estimateur non biaisé, ce
qui est cohérent avec un échantillon simulé. On peut enfin remarquer, en exécutant le code, que la
régression des dix mesures listées lignes 4-5 donne une pente $0,86$ et une ordonnée à l'origine $0,79$,
légèrement différentes de la droite imprimée sur la figure 6 ( $0,927$ et $0,819$) : cela ne change rien à
ce qui est demandé, et l'on conserve les valeurs de la légende pour la Q14.

**II — Couplage magnétique**

**Q16**

**Stratégie.** On écrit la loi des mailles dans chaque circuit, la tension aux bornes de chaque bobine
comportant le terme propre et le terme mutuel. La condition $L_{1}C_{1}\omega^{2} = L_{2}C_{2}\omega^{2} = 1$ annule alors
chaque réactance propre et ne laisse subsister que le couplage.
**Rédaction.** Avec les orientations de la figure 7 et un couplage positif, la tension aux bornes
de chaque bobine (en convention récepteur vis-à-vis de son propre courant) s'écrit $\frac{u}{e}_{L1} = jL_{1}\omega +$
$\frac{i_{e}}{ur}$
$jM\omega$ et $L_{2} = jL_{2}\omega + jM\omega i_{e}$. La loi des mailles donne alors, au primair (maille so ce
$\rightarrow C_{1}^{\frac{i_{s}}{\rightarrow}} L^{\frac{u}{1)}}$ et au seco $n^{\frac{i_{s}}{da}}$ ire (maille $L \rightarrow C \rightarrow$ batterie) :
$\frac{2 2}{\bigl( \bigr)}$

$u_{e} = jL_{1}\omega + \frac{1}{jC_{1}\omega} i_{e} + jM\omega i_{s},$

$u_{s} = -\bigl(jL_{2}\omega + \frac{1}{jC_{2}\omega}\bigr)i_{s} - jM\omega i_{e}.$

Or $jL\omega + \frac{1}{jC\omega} = j \bigl(L\omega - \frac{1}{C\omega}\bigr)$ s'annule dès que $LC\omega^{2} = 1$. Dans le cas idéal, les deux réactances

propres disparaissent et il reste

$u_{e} = jM\omega i_{s} , u_{s} = -jM\omega i_{e}$

Rôle des condensateurs. Chaque condensateur est en série avec sa bobine et compense exactement
sa réactance à la fréquence de travail : chaque circuit est à la résonance série. Le générateur ne
voit plus alors qu'une charge purement résistive (cf. Q17), le facteur de puissance vaut 1, le courant
primaire est maximal à tension imposée et la puissance réactive échangée avec le réseau est nulle : les
condensateurs accordent le coupleur et rendent le transfert possible malgré une inductance mutuelle
faible.
Application numérique. $\omega = 2\pi f = 2\pi \times 1,20 \times 10^{5} = 7,54 \times 10^{5}$ rad $\cdot s^{-1}$ et

$C_{1} = \frac{1}{L_{1}\omega^{2}} = \frac{1}{50 \times 10^{-6} \times (7,54 \times 10^{5})^{2}} =\Rightarrow C_{1} = 3,5 \times 10^{-8}$ F $= 35$ nF

$\sqrt{L_{1}L_{2}} \sqrt{50 \times 30}$
(on notera aussi $M = \eta = 0,7 \mu$ H $= 27 \mu$ H, utile dès la question suivante). $\square$

**Commentaire du correcteur.** Le point sensible est le signe des termes mutuels, qui dépend
des orientations. Deux garde-fous : l'énoncé affirme que le couplage est positif avec les orientations
choisies, et surtout le contrôle physique de la Q17 — avec le jeu de signes ci-dessus, on trouvera $u_{e}$
en phase avec , donc un générateur qui fournit de la puissance ; le jeu de signes opposé donnerait
$\frac{i_{e}}{q}$
un générateur ui en reçoit, ce qui est absurde. Autre faute classique : écrir $e_{\frac{u}{n}^{L}} = jL\omega i$ seule,
en oubliant le terme mutuel — il n'y a alors plus aucun couplage et la questio n'a plus d'objet.
Enfin, l'énoncé demande « deux relations » : il faut effectivement les deux mailles, pas seulement le
primaire.

**Q17**

**Stratégie.** On ferme le système avec la loi d'Ohm sur la batterie ( $u_{s} = R$ , en convention
$\frac{i_{s}}{éd}$
récepteur), ce qui donne puis $u_{e}$ en fonction de $i_{e}$ : toutes les phases se d uisent alors de
$\frac{i_{s}}{fé}$
$\frac{i_{e}}{ac}$
celle de , prise comme ré rence.
**Réd tion.** La batterie étant équivalente à $R$ : $u_{s} = Ri_{s}$. En reportant dans $u_{s} = -jM\omega i_{e}$ :

$i_{s} = -j\frac{M\omega}{R} i_{e}, u_{s} = -jM\omega i_{e}, u_{e} = jM\omega i_{s} = \frac{(M\omega)^{2}}{R} i_{e}.$

Ainsi, en prenant $i_{e}$ réel positif comme référence des phases :

• est en phase avec : le générateur voit une résistance pure $R_{eq} = (M\omega)^{2}/R$ (impédance
$\frac{u_{e}}{ra} \frac{i_{e}}{)}$
menée du secondaire ;
• et $u_{s}$ sont tous deux en quadrature retard sur $i_{e}$ ($-\pi/2$), et en phase entre eux (la charge est
$\frac{i_{s}}{ré}$
sistive).
Numériquement, $M\omega = 27,1\times10^{-6} \times7,54\times10^{5} = 20,4 \Omega$, donc $R_{eq} = (20,4)^{2}/10 = 41,8 \Omega$, et avec
$U_{e,eff} = 9$ V :

$I_{e,eff} = \frac{U_{e,eff}}{R_{eq}} = 0,215$ A$, I_{s,eff} = \frac{M\omega}{R}I_{e,eff} = 0,440$ A$, U_{s,eff} = M\omega I_{e,eff} = 4,40$ V$.$

La puissance transférée à la batterie vaut, $u_{s}$ et $i_{s}$ étant en phase,

$2$
$P = U_{s,eff}I_{s,eff} = \frac{U_{s,eff}}{R} = \frac{(4,40)^{2}}{10} =\Rightarrow P = 1,9$ W

On vérifie la cohérence énergétique : côté primaire, $U_{e,eff}I_{e,eff} cos0 = 9 \times 0,215 = 1,9$ W — tout ce
qui entre ressort, puisque bobines et condensateurs ne consomment rien en moyenne. $\square$

(a) cas idéal : $u_{e}$ colinéaire à $i_{e}$ (b) $C_{1} = 40$ nF : tourne de $+6,2^{\circ}$
$\frac{u_{e}}{u}$

$e$

$i_{e}$ (0,215 A) $\varphi = +6,2^{\circ}$

$u_{e}$ (9 V) $ie$
$i_{s}$ (0,440 A) $-\frac{\pi}{2} is$

$u_{s}$ (4,40 V) $us$

$\frac{i_{e}}{=} \circ$
Figure 4: Diagrammes de Fresnel du coupleur (Q17 et Q18), avec pour référence des phases.
Tensions et courants ne sont pas à la même échelle ; en (b), l'angle $\varphi 6,2$ est représenté exagéré
(à l'échelle, $u_{e}$ serait presque confondu avec $i_{e}$).

**Commentaire du correcteur.** L'énoncé demande les quatre grandeurs sur un même
diagramme : en oublier une, ou ne pas préciser l'échelle relative, coûte des points. Le résultat
structurant est que le secondaire ramène au primaire une résistance pure $(M\omega)^{2}/R$ : c'est ce qui
rend et colinéaires, et c'est le contrôle de signes annoncé en Q16. Piège numérique : $M$ n'est
$\frac{u_{e}}{on} \frac{i_{e}}{di}$
pas d né rectement, il faut passer par $\eta$ ; et $M\omega$ doit être calculé avec $\omega = 2\pi f$, pas avec $f$.

**Q18**

**Stratégie.** Question à prise d'initiative : le primaire n'est plus accordé, il subsiste une réactance
résiduelle $X_{1}$ en série. On la calcule, on en déduit la nouvelle impédance d'entrée (partie réelle
inchangée, partie imaginaire $X_{1}$), puis la puissance à $U_{e,eff}$ imposée.
**Rédaction.** Hypothèses retenues. Seul $C_{1}$ est modifié ; le secondaire reste accordé ( $L_{2}C_{2}\omega^{2} = 1$),
de sorte que la relation $u_{s} = -jM\omega i_{e}$ et donc $i_{s} = -j(M\omega/R)i_{e}$ sont inchangées.

La réactance résiduelle du primaire vaut

$X_{1} = L_{1}\omega- \frac{1}{C_{1}\omega} = 37,70- \frac{1}{40 \times 10^{-9} \times 7,54 \times 10^{5}} = 37,70-33,16 = +4,5 \Omega ($ caractère inductif$).$

La première équation de Q16 devien $t_{\frac{u_{e}}{41,}} = jX_{1}i_{e}+jM\omega i_{s} = \bigl[\frac{(M\omega)^{2}}{R} + jX_{1}\bigr]i_{e}$, soit une impédance

d'entrée $Z = R_{eq} + jX_{1}$ avec $R_{eq} = 8 \Omega$.

Modification du diagramme de Fresnel. et $u_{s}$ gardent leur quadrature retard sur et leurs
$\frac{i_{s}}{ng} \frac{i_{e}}{ce}$
modules proportionnels à $I_{e,eff}$ ; seul $u_{e}$ cha e : il n'est plus colinéaire à $i_{e}$ mais en avan de

$\varphi = arctan \frac{X_{1}}{R_{eq}} = arctan \frac{4,5}{41,8} = +6,2^{\circ},$

et son module est multiplié par $\vert Z\vert/R_{eq} = 1,006$ à courant donné (voir figure ci-dessus, cas (b)).

Variation de puissance à $U_{e,eff} = 9$ V. La puissance transmise est celle consommée par $R_{eq}$ :

$2$
$P^{\prime} = R_{eq}I_{e,eff}^{2} = \frac{R_{eq}U_{e,eff}}{R^{2} + X^{2}} = \frac{P}{\bigl( \bigr)^{2}} = \frac{1,94}{1 + (0,109)^{2}} = 1,92$ W$,$

$1 + \frac{X_{1}}{R_{eq}}$
eq $1$

soit
$2$
$\frac{\Delta P}{P} = -\frac{(X_{1}/R_{eq})}{1 + (X_{1}/R_{eq})^{2}} \simeq -1,2 \%$

Lcraeanmtdeièénmgéreead $($ d $M$ aeti $\omega$ loan$)_{2}$ p$/$ eu $R$ sitss $=$ daonn $4$ cc $2$ e,t $\Omega$ rpèaserscfteaigbqrluaene:dlealedpedevréatsenatcecsloatrddréudaecstea $1$ cno $4$ nc $\%$ ed rsoéursrdidr $C$ u $e^{1}$ eelln(e $3$. $5XE_{1}\rightarrow/$ n $R$ r $4_{e}$ e $0_{q}$ vanentFc)qhuen,eellecaofûraétcsetiesqutaurn'udcnee

puissance passe de 1 à $cos6,2^{\circ} = 0,994$ et le générateur doit fournir de la puissance réactive. $\square$

**Commentaire du correcteur.** C'est une des quatre questions à initiative : il faut annoncer les
hypothèses (seul $C_{1}$ change, secondaire toujours accordé) avant de calculer. Deux erreurs typiques.
La première est de croire que le déphasage de $6^{\circ}$ « ne change presque rien » sans le chiffrer : la
question demande d'évaluer la variation de puissance. La seconde, plus grave, est d'oublier que $U_{e,eff}$
est imposée : c'est alors $I_{e,eff}$ qui diminue, non l'inverse. Contrôle de cohérence utile : si le désaccord
était grand ( $X_{1} \gg R_{eq}$), la puissance chuterait comme $1/X_{1}^{2}$ — c'est bien ce que donne la formule
encadrée.
## Partie C — Mesures de puissances

I — Multiplicateur à effet Hall

**Q19**

**Stratégie.** Bilan des forces sur un porteur, puis régime stationnaire : accélération nulle, la somme
des forces s'annule.
**Rédaction.** La force de Lorentz subie par un porteur de charge $q_{i}$ animé de la vitesse $\vec{v}_{i}$ dans
les champs $E\vec$ et $B\vec_{0}$ s'écrit $\Bigl( \Bigr)$

$f\vec_{L,i} = q_{i} E\vec + \vec{v}_{i} \wedge B\vec_{0}$

En régime de déplacement stationnaire, la vitesse $\vec{v}_{i,s}$ est constante : le principe fondamental de la
dynamique appliqué au porteur (référentiel du laboratoire supposé galiléen) donne $m_{i}\frac{d\vec v_{i,s}}{dt} = \vec0$, soit

$q_{i} \Bigl(E\vec + \vec{v}_{i,s} \wedge B\vec_{0}\Bigr) - \lambda_{i}\vec{v}_{i,s} = \vec0 =\Rightarrow \vec{v}_{i,s} = \frac{q_{i}}{\lambda_{i}} \Bigl(E\vec + \vec{v}_{i,s} \wedge B\vec_{0}\Bigr).$

Par identification avec la forme imposée,

$\mu_{i} = \frac{q_{i}}{\lambda_{i}}$

$\square$

**Commentaire du correcteur.** La mobilité ainsi définie a le signe de la charge : pour les
électrons $\mu_{e} < 0$, ce que confirment les données ( $\mu_{e} = -3,3$ U.S.I.). Beaucoup de copies posent
ae $\mu$ nu $=$ s $\vec{v}$ si $\vert$ q $q\vert$ u($/$ ee $\lambda$ llleeppafirogiurdérsefleedtxaelnaesftolrescseedrdee'tuirnxotuemrvaeecmnttiboarnevsee)cnt:urnec'pessoitgrntneeourframsusaxol,nstcu'rnesé $K$ tg $l^{H}$ cigeétdtsee,uesxttrqquuuceetuslatrieorenqlsuatipiolpunrsoedlsoutiinirm.a pNl'leiocfftieetetr

$i,$ s
Hall.

**Q20**

**Stratégie.** On exprime $\vec j$ en fonction de $\vec{v}_{e,s}$, puis on réinjecte $\vec{v}_{e,s}$ tiré de $\vec j$ dans la relation de Q19.

**Rédaction.** Seuls les électrons contribuent : $\vec j = n_{e}(-e)\vec{v}_{e,s}$, donc $\vec{v}_{e,s} = -\frac{\vec j}{n_{e}e}$. En reportant

dans $\vec{v}_{e,s} = \mu_{e}(E\vec + \vec{v}_{e,s} \wedge B\vec_{0})$ :

$-\frac{\vec j}{n_{e}e} = \mu_{e} \Bigl(E\vec - \frac{\vec j \wedge B\vec_{0}}{n_{e}e}\Bigr) =\Rightarrow \vec j = -n_{e}e\mu_{e}E\vec + \mu_{e}\vec j \wedge B\vec_{0} = -n_{e}e\mu_{e} \bigl(E\vec - \frac{1}{n_{e}e} \vec j \wedge B\vec_{0}\bigr).$

Par identification avec $\vec j = \gamma \Bigl(E\vec + K_{H}\vec j \wedge B\vec_{0}\Bigr)$ :

$\gamma = -n_{e}e\mu_{e} = n_{e}e\vert\mu_{e}\vert > 0 , K_{H} = -\frac{1}{n_{e}e} < 0$

On retrouve pour $B\vec_{0} = \vec0$ la loi d'Ohm locale $\vec j = \gamma E\vec$ avec la conductivité usuelle du modèle de
Drude. $\square$

**Commentaire du correcteur.** La constante de Hall $K_{H}$ ne dépend que de la densité de
porteurs, pas de la mobilité : c'est ce qui fait de la mesure de $K_{H}$ une mesure de $n_{e}$ (Q21), et c'est
aussi ce qui justifie l'emploi d'un semi-conducteur. Signe : $\gamma > 0$ impose $\mu_{e} < 0$, cohérence à vérifier
explicitement. Erreur classique : écrire $\vec j = n_{e}e\vec{v}$ sans le signe de la charge, ce qui inverse $K_{H}$ et
donc le signe de la tension de Hall.

**Q21**

**Rédaction.** De $K_{H} = -1/(n_{e}e)$ on tire

$n_{e} = \frac{1}{e\vert K_{H}\vert} = \frac{1}{1,602 \times 10^{-19} \times 9,98 \times 10^{-5}} =\Rightarrow n_{e} = 6,3 \times 10^{22} m^{-3}$

puis

$\gamma = n_{e}e\vert\mu_{e}\vert = 6,25 \times 10^{22} \times 1,602 \times 10^{-19} \times 3,3 =\Rightarrow \frac{\gamma = 3,3 \times 10 S \cdot m}{29 -3}^{4 -1}$

Comparaison. Pour un métal usuel (cuivre), $\gamma \simeq 6 \times 10^{7}$ S $\cdot m^{-1}$ et $n_{e} \simeq 10$ m : l'arséniure
d'indium est environ $2 \times 10^{3}$ fois moins conducteur, et surtout $10^{6}$ fois moins peuplé en porteurs.

Pourquoi un semi-conducteur ? Parce que la tension de Hall est proportionnelle à $K_{H} =$
$-1/(n_{e}e)$, donc inversement proportionnelle à la densité de porteurs : avec $10^{6}$ fois moins de
porteurs, le semi-conducteur donne une tension de Hall $10^{6}$ fois plus grande qu'un métal à courant
et champ identiques, ce qui la rend mesurable (millivolts au lieu de nanovolts). $\square$

**Commentaire du correcteur.** Deux valeurs de référence sont attendues et doivent être connues
: $\gamma_{Cu} \sim 10^{7}$– $10^{8}$ S $\cdot m^{-1}$ et $n_{e} \sim 10^{29} m^{-3}$ dans un métal (un électron libre par atome). La justification
finale ne doit pas être « parce que c'est plus sensible » mais expliciter le mécanisme : $U_{H} \propto 1/n_{e}$.
Attention à la question posée : on demande $n_{e}$ puis $\gamma$, donc de réutiliser $\mu_{e}$, dont seule la valeur
absolue intervient dans $\gamma$.

**Q22**

**Stratégie.** On projette la relation vectorielle de Q20 sur $\vec{e}_{y}$ en tenant compte de $\vec j = j_{x}\vec{e}_{x}$ (pas de
courant transverse en régime établi), puis on relie $E_{y}$ à $U_{H}$ par circulation, $j_{x}$ à $I$ par la section, et
$I$ à $u$ par la loi d'Ohm intégrée.
**Rédaction.** Avec $\vec j = j_{x}\vec{e}_{x}$ et $B\vec_{0} = B_{0}\vec{e}_{z}$ : $\vec j \wedge B\vec_{0} = j_{x}B_{0} (\vec{e}_{x} \wedge \vec{e}_{z}) = -j_{x}B_{0}\vec{e}_{y}$. La relation
$\vec j = \gamma(E\vec + K_{H}\vec j \wedge B\vec_{0})$ projetée sur $\vec{e}_{y}$ donne $0 = \gamma (E_{y} - K_{H}B_{0}j_{x})$, soit

$E_{y} = K_{H}B_{0} j_{x}$

Tension de Hall. Orientons l'axe $y$ de $C$ vers $D$, les deux faces distantes de $b$ (figure 8). Le champ
$E_{y}$ étant uniforme,

$U_{H} = V (D) - V (C) = \int_{D}^{C} E\vec \cdot d\vec\ell = -E_{y} b = -K_{H}B_{0} j_{x} b.$

Le courant traverse la section $b \times c$ perpendiculaire à $\vec{e}_{x}$, donc $I = j_{x} bc$ et $j_{x} = I/(bc)$ :

$U_{H} = -\frac{K_{H} B_{0} I}{c}$

Relation à $u$. La plaquette, de longueur $a$ selon $x$ et de section $bc$, obéit à $j_{x} = \gamma E_{x}$ avec $u = E_{x}a$
(champ uniforme), donc $I = \gamma\frac{bc}{a}u$. En reportant :

$U_{H} = -\frac{K_{H}B_{0}}{c} \cdot \gamma\frac{bc}{a}u = -K_{H}\gamma\frac{b}{a}B_{0}u,$ soit $A_{H} = -K_{H} \gamma \frac{b}{a} = -\mu_{e}\frac{b}{a}$

puisque $K_{H}\gamma = \bigl(-\frac{1}{n_{e}e}\bigr)(-n_{e}e\mu_{e}) = \mu_{e}$. Numériquement $A_{H} = 3,3 \times 3/5 = 2,0$ : c'est un nombre

sans dimension, ce qui se vérifie ( $[\mu] = m^{2} \cdot V^{-1} \cdot s^{-1}$ et $[B] =$ V $\cdot$ s $\cdot m^{-2}$). $\square$

**Commentaire du correcteur.** Le signe de $U_{H}$ dépend de l'orientation choisie pour l'axe $y$ (de
$C$ vers $D$ ici) et du sens de $u$ : il faut annoncer la convention, sinon la réponse n'a pas de sens. Ce
pqesuutiisseqesultoeninlet $y$ rci;noisunèrtqaeunrevt,eercst'tiersstleel $\vert$ so $A$ n $d^{H}$ e $x\vert$ u, $=$ xete $\vert\mu$ sl $t^{e}$ a $\vert$ l' $b$ de$/$ irs $a$ rtea $\simeq$ unrc $2$ el$,$ a $0$ d.peDlucesirucfxruélaqauuttieornentseepseittèg $b$ eel(slep:acslhaa $c$ ns)egpcetuilioesnqruéuestuillleetacethstadm' $b$ u $c$ pn(dpfaeacstHe $a$ au $b$ lr)l

$(b/c)^{2} = 36$. Enfin, la simplification $K_{H}\gamma = \mu_{e}$ est élégante et vaut d'être signalée : la constante
$A_{H}$ n'est autre que la mobilité multipliée par le rapport de forme de la plaquette.

**Q23**

**Stratégie.** Question à prise d'initiative. Il faut d'abord établir $B_{0} \propto i$ par le théorème d'Ampère
appliqué au circuit magnétique (avec entrefer), ce qui, combiné à $U_{H} = A_{H}B_{0}u$, donne la
proportionnalité au produit $u \times i$ ; puis proposer un protocole de mesure de la constante.
**Rédaction.** Champ dans l'entrefer. Le tore est un milieu ferromagnétique doux de perméabilité
relative $\mu_{r}$. On applique le théorème d'Ampère pour l'excitation magnétique $H\vec$ sur la ligne moyenne
du tore, de longueur $l$, qui enlace une seule fois le fil parcouru par $i$ :

$\oint H\vec \cdot d\vec\ell = H_{fer}(l - \ell_{e}) + H_{e}\ell_{e} = i.$

La conservation du flux magnétique (section constante, fuites négligées grâce à $l \gg \ell_{e}$) impose la
continuité de la composante normale de $B\vec$ : $B_{fer} = B_{e} = B_{0}$. Avec $H_{fer} = B_{0}/(\mu_{0}\mu_{r})$ et $H_{e} = B_{0}/\mu_{0}$
: $B_{0} \bigl[\frac{l - \ell_{e}}{\mu_{0}\mu_{r}} + \frac{\ell_{e}}{\mu_{0}}\bigr] = i =\Rightarrow B_{0} = \ell +\mu^{0} i .$

$e \frac{l - \ell_{e}}{\mu_{r}}$

Numériquement $\frac{l - \ell_{e}}{\mu_{r}} = \frac{48 \times 10^{-3}}{10^{5}} = 4,8\times10^{-7}$ m, totalement négligeable devant $\ell_{e} = 2\times10^{-3}$ m

(rapport $4 \times 10^{-4}$) : la réluctance du circuit est entièrement dans l'entrefer, et

$B_{0} \simeq \frac{\mu_{0} i}{\ell_{e}} = \frac{1,26 \times 10^{-6}}{2 \times 10^{-3}} i = 6,3 \times 10^{-4} i ($ T $\cdot A^{-1}).$

Produit $u \times i$. En reportant dans $U_{H} = A_{H}B_{0}u$ (Q22) :

$U_{H} = \alpha ui$ avec $\alpha = A_{H} \frac{\mu_{0}}{\ell_{e}} = -\mu_{e}\frac{b}{a} \cdot \frac{\mu_{0}}{\ell_{e}}$

$\vert\alpha\vert = 2,0 \times 6,3 \times 10^{-4} =\Rightarrow \vert\alpha\vert \simeq 1,2 \times 10^{-3} A^{-1}$

(la tension de Hall est bien proportionnelle au produit $u \times i$, c'est-à-dire à la puissance instantanée
reçue par le dipôle mesuré : le dispositif est un wattmètre).
Protocole de mesure de $\alpha$. On procède par étalonnage en régime continu :
1. alimenter la plaquette par une source de tension continue réglable $u$, mesurée au voltmètre, en
série avec un ampèremètre si l'on veut contrôler $I$ (la plaquette a une résistance $a/(\gamma bc) \simeq 0,10 \Omega$
: on limite $u$ à quelques dizaines de millivolts pour éviter l'échauffement) ;
2. faire circuler dans le fil enlacé un courant continu $i$ réglable, mesuré à l'ampèremètre (ou par la
tension aux bornes d'un shunt étalonné) ;
3. mesurer $U_{H}$ entre $D$ et $C$ au millivoltmètre (impédance d'entrée élevée : le courant prélevé doit
être négligeable, faute de quoi la mesure perturbe la répartition transverse des charges) ;
4. relever $U_{H}$ pour une dizaine de couples $(u,i)$ balayant la plage utile, en inversant le sens de $i$
pour éliminer une éventuelle tension d'offset (défaut d'alignement des contacts $C$ et $D$) : on la
supprime en prenant la demi-différence $[U_{H}(+i) - U_{H}(-i)]/2$ ;
5. tracer $U_{H}$ en fonction du produit $ui$ : les points doivent s'aligner sur une droite passant par
l'origine, dont la pente, obtenue par régression linéaire, donne $\alpha$ — l'incertitude-type sur cette
pente s'obtient par la méthode de Monte-Carlo de la Q15.
$\square$

**Commentaire du correcteur.** La question est signalée « à initiative », mais la première
moitié est du cours strict : théorème d'Ampère sur $H\vec$ , conservation du flux, et surtout justification
du caractère négligeable de la réluctance du fer — écrire $B_{0} = \mu_{0}i/\ell_{e}$ sans le montrer, c'est perdre
le seul calcul intéressant de la question. Attention à ne pas oublier que le fil n'est enlacé qu'une fois
( $N = 1$) et à ne pas confondre $B\vec$ et $H\vec$ dans le fer (rapport $\mu_{r} = 10^{5}$). Sur le protocole, on attend
des grandeurs mesurées, des appareils nommés et une exploitation quantitative : « on mesure $U_{H}$
et on en déduit $\alpha$ » ne suffit pas ; en revanche, il n'est pas nécessaire d'être exhaustif — une dizaine
de lignes structurées valent mieux qu'une page.

$\vec{e}_{y}$
(vue de dessus ; épaisseur $c$ selon $\vec{e}_{z}$)
$\vec{e}_{x}$
$D B\vec_{0}$ sortant ( $+\vec{e}_{z}$)

$+ + + + + + +$

$UH \vec j$, $I \vec{v}_{e} E\vec_{H} b$
$f\vec$
$- - - - - - -$
$C$
$a$ (selon $\vec{e}_{x}$)

Figure 5: Principe de l'effet Hall dans la plaquette, vue de dessus (Q19 à Q22). Les électrons, de
vitesse $\vec{v}_{e}$ opposée à $\vec j$, subissent $f\vec = -e\vec{v}_{e} \wedge B\vec_{0}$ dirigée selon $-\vec{e}_{y}$ : ils s'accumulent sur la face $C$,
laissant la face $D$ chargée positivement. Le champ de Hall $E_{y} = K_{H}B_{0}j_{x}$ ( $K_{H} < 0$, donc $E_{y} < 0$)
qui en résulte compense la déviation en régime stationnaire, et $U_{H} = V (D) - V (C) > 0$.

II — Le cristal

**Q24**

**Stratégie.** On dénombre les ions par les règles de partage habituelles de la maille cubique, puis on
utilise la stœchiométrie et la géométrie du site tétraédrique.
**Rédaction.** Population. Les ions $In^{3+}$ occupent les nœuds d'un réseau cubique à faces centrées
: 8 sommets comptant chacun pour $1/8$ et 6 centres de faces comptant chacun pour $1/2$, soit
$8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ ions $In^{3+}$ par maille. La maille cfc contient 8 sites tétraédriques (les centres des
huit cubes d'arête $a/2$), tous intérieurs à la maille donc comptant pour 1 ; les ions $As^{3-}$ en occupent
la moitié, soit 4 :
$4 In^{3+}$ et $4 As^{3-}$ par maille (motif InAs, $Z = 4)$

Électroneutralité. La charge totale de la maille vaut $4 \times (+3e) + 4 \times (-3e) = 0$ : le cristal est
électriquement neutre, ce qui est cohérent avec la formule brute InAs (un cation trivalent pour un
anion trivalent).
Coordinence. Un site tétraédrique est, par construction, le centre d'un tétraèdre dont les quatre
sommets sont des ions $In^{3+}$ (les quatre sommets non adjacents du petit cube d'arête $a/2$) :

coordinence As–In $= 4$

(et, la stœchiométrie étant 1:1, la coordinence In–As vaut également 4 : c'est la structure blende).
$\square$

**Commentaire du correcteur.** Il faut justifier le décompte, pas l'asséner : $1/8$ par sommet,
$1/2$ par face, $1$ pour un site intérieur. Erreur classique : compter 4 sites tétraédriques au lieu de 8
(confusion avec les sites octaédriques, qui sont au nombre de 4 : 1 au centre + 12 arêtes comptant
chacune $1/4$). La cohérence stœchiométrie/électroneutralité est le contrôle : si l'on trouvait 4 cations
et 8 anions, la maille serait chargée, donc le décompte serait faux.

**Q25**

**Stratégie.** Le contact anion-cation se fait selon la direction reliant un sommet du cube au centre
du petit cube d'arête $a/2$, c'est-à-dire selon une demi-diagonale de ce petit cube : c'est la condition
de tangence qui donne $a$.

**Rédaction.** Paramètre de maille. Le centre d'un site tétraédrique est le centre d'un cube
d'arête $a/2$ dont les sommets sont des positions $In^{3+}$ ; la distance du centre à un sommet vaut donc
la demi-diagonale de ce petit cube :
$\sqrt{3}$
$\sqrt{3}$
$d(In-As) = \frac{1}{2} \cdot \frac{a}{2} = \frac{a}{4}.$

La tangence des ions impose $d = r_{In}3+ + r_{As}3-$, d'où

$4(r_{In}3+ r_{As}3-) 4 \times (80 + 1 ) \times 10^{-12} -_{10}$
$a = \surd_{\frac{+}{3}} = \surd_{\frac{60}{3}} = 5,54 \times 10$ m $= 554$ pm

Masse volumique. La maille contient 4 motifs InAs :

$\rho_{InAs} = \frac{4(M_{In} + M_{As})}{\mathcal{N}_{A} a^{3}} = \frac{4 \times (114,8 + 74,9) \times 10^{-3}}{6,02 \times 10^{23} \times (5,54 \times 10^{-10})^{3}} = 7,4 \times 10^{3}$ kg $\cdot m^{-3}$

Contrôle. La valeur expérimentale pour InAs est voisine de $5,7 \times 10^{3}$ kg $\cdot m^{-3}$ : le modèle ionique
surestime la masse volumique de $30\%$ car il sous-estime la distance In–As (554 pm calculés contre
606 pm mesurés pour $a$). La liaison In–As est en réalité largement covalente, et le modèle des sphères
dures tangentes chargées $\pm3$ est ici une approximation grossière — la comparaison modèle/mesure
est précisément ce que le programme demande de savoir mener. $\square$
$\sqrt{3}$
**Commentaire du correcteur.** Le facteur $/4$ est le cœur de la question : $\surd$ il 'obtient en
$\frac{s}{3}$
re $\surd$ p rant le site tétraédrique en $(a/4,a/4,a/4)$ et en calculant la distance à l'origine, $a/4$. Écrire
$\frac{é}{2}$
$a /4$ (contact selon la diagonale d'une face, valable pour un site octaédrique ou pour le contact
cation-cation) est l'erreur la plus fréquente. Une masse volumique doit toujours être commentée :
quelques $10^{3}$ kg $\cdot m^{-3}$ est l'ordre de grandeur attendu, et l'écart au réel mérite une phrase — sans
lui, on ne fait qu'appliquer une formule.

**III — Multiplicateur numérique à modulation d'amplitude**

**Q26**

**Rédaction.** Le spectre de $u$ étant contenu dans $[0,F]$, l'échantillonnage à la fréquence $f_{e} = 1/T_{e}$
ne provoque pas de repliement de spectre si

$f_{e} = \frac{1}{T_{e}} > 2F$

(condition de Nyquist-Shannon). Dans le cas contraire, les motifs spectraux translatés de $kf_{e}$ se
recouvrent : des composantes de fréquence supérieure à $f_{e}/2$ réapparaissent repliées à basse fréquence
et le signal ne peut plus être reconstitué. $\square$

**Commentaire du correcteur.** Question de cours : la réponse tient en une ligne, mais l'inégalité
doit être stricte et porter sur $f_{e}$, pas sur $T_{e}$ « inférieure à $2F$ » — une période ne se compare pas
à une fréquence. Ajouter la conséquence physique (repliement) justifie le mot « satisfaisant » de
l'énoncé.

**Q27**

**Stratégie.** Le comparateur bascule quand la rampe croise la valeur échantillonnée ; on écrit
l'équation de la rampe sur $[nT_{e},(n + 1)T_{e}]$ et on résout.
**Rédaction.** Sur $[nT_{e},(n + 1)T_{e}]$, la rampe croît linéairement de $-U_{0}$ à $+U_{0}$ :

$s_{r}(t) = -U_{0} + 2U_{0} \frac{t - nT_{e}}{T_{e}}.$

Le signal échantillonné $u_{ech} = u_{n}$ est appliqué sur l'entrée non inverseuse et $s_{r}$ sur l'entrée inverseuse
( $S$ fig $>$ ur $0$ e;1l1a)b:as $S$ cu $=$ le $+$ a $Vl_{s}i_{a}e_{t}$ utàanlt'inqsutean $ut_{n}t>=s_{r}n(tT)$. $+$ À $\alpha$ l'in $T$ staonùt $s$ in $($ i $t$ tia$)$ l $=s_{r}u=$ :$-U_{0} < u_{n}$ (car $\vert u\vert < U_{0}$), donc
$n e n e r n n$

$-U_{0} + 2U_{0}\alpha_{n} = u_{n} =\Rightarrow \alpha_{n} = \frac{1}{2} \bigl(1 + \frac{u_{n}}{U_{0}}\bigr) = \frac{U_{0} + u_{n}}{2U_{0}}$

Olinnéaviérreimfieenqtuela $\alpha v_{n}$ al $\in$ eu$]0$ r$,$ é $1$ c $[$ hpaunitsiqlluoenn $\vert u$ é $e_{n}$. $\vert < U_{0}$, et que $\alpha_{n} = 1/2$ pour $u_{n} = 0$ : le rapport cyclique cod $\square$ e

**Commentaire du correcteur.** Il faut d'abord lire le schéma pour savoir quelle entrée reçoit
quoi : si l'on intervertit les entrées du comparateur, on obtient $\alpha_{n} = (U_{0} - u_{n})/(2U_{0})$ et le signe
du produit final est inversé. Deuxième point : c'est $u_{ech}$, constant sur l'intervalle, qui est comparé
— pas $u(t)$ ; c'est ce qui rend $\alpha_{n}$ bien défini. Un contrôle en une ligne ( $u_{n} = 0 \Rightarrow \alpha_{n} = 1/2$,
$u_{n} \rightarrow U_{0} \Rightarrow \alpha_{n} \rightarrow 1$) sécurise le résultat.

**Q28**

**Rédaction.** L'ALI est idéal et fonctionne en régime linéaire (rétroaction sur l'entrée inverseuse) :
$\epsilon = 0$ donc $V_{-} = V_{+} = 0$ (masse virtuelle), et les courants d'entrée sont nuls. Le courant $i$ traverse
donc intégralement la résistance $R$ de la borne $-$ vers la sortie :

$0 - v_{i} = Ri =\Rightarrow v_{i}(t) = -Ri(t)$

Intérêt. C'est un convertisseur courant-tension à masse virtuelle : l'impédance d'entrée vue par le
circuit à mesurer est nulle, comme celle d'un ampèremètre idéal. Insérer ce montage ne modifie donc
pas le courant $i$ que l'on veut mesurer (aucune chute de tension parasite), tout en fournissant une
tension image de $i$, exploitable par la suite de la chaîne. La sortie de l'ALI est de plus de basse
impédance, ce qui permet d'attaquer l'échantillonneur sans effet de charge. $\square$

**Commentaire du correcteur.** La justification du régime linéaire (rétroaction négative) doit
être écrite : c'est elle qui autorise $V_{-} = V_{+}$. L'intérêt attendu est la masse virtuelle — répondre «
cela transforme un courant en tension » est exact mais insuffisant, puisque c'est déjà ce que ferait
une simple résistance shunt ; l'avantage propre du montage est de ne pas perturber le circuit mesuré.

**Q29**

**Stratégie.** Deux configurations selon l'état de $K$ : interrupteur fermé, l'entrée $+$ est à la masse ;
interrupteur ouvert, aucun courant ne circule dans la branche du bas.
**Rédaction.** L'ALI est idéal, en régime linéaire (rétroaction par la résistance $R$ sur l'entrée $-$)
: $V_{+} = V_{-}$ et les courants d'entrée sont nuls.
$K$ fermé ( $S > 0$). L'entrée non inverseuse est reliée à la masse : $V_{+} = 0$, donc $V_{-} = 0$. Le
montage est l'amplificateur inverseur de gain $-R/R = -1$ : $v_{i,mod} = -v_{i,ech}$.

$K$ ouvert ( $S < 0$). Aucun courant ne traverse la résistance $R$ de la branche inférieure (l'entrée
$+$ n'absorbe rien), donc aucune chute de tension : $V_{+} = v_{i,ech}$, d'où $V_{-} = v_{i,ech}$. Le courant dans la
résistance d'entrée supérieure vaut $(v_{i,ech} -V_{-})/R = 0$ : il ne circule rien non plus dans la résistance
de contre-réaction, donc $v_{i,mod} = V_{-} = v_{i,ech}$.

$v_{i,mod} = \Bigl\{-v_{i,ech}$ si $S(t) > 0 (K$ fermé$),$

$+v_{i,ech}$ si $S(t) < 0 (K$ ouvert$).$

Le montage est donc un inverseur commandé : il multiplie $v_{i,ech}$ par le signe de $-S$, c'est-à-dire par
$\pm1$. $\square$

**Commentaire du correcteur.** Le cas $K$ ouvert est le seul qui demande un raisonnement : il
faut voir que le courant nul dans la branche du bas met $V_{+}$ au potentiel d'entrée, ce qui bloque tout
courant dans la branche du haut et fait du montage un suiveur de gain $+1$. L'erreur fréquente est
de traiter la branche ouverte comme si $V_{+}$ restait nul, et de conclure à un gain $-1$ dans les deux cas
— le modulateur ne modulerait alors plus rien, ce que la Q31 démentirait immédiatement. Contrôle
: le montage doit changer de signe, sinon la suite du montage n'a pas de sens.

**Q30**

**Rédaction.** Le montage intégrateur inverseur associe une résistance $R_{0}$ en entrée sur l'entrée
inverseuse et un condensateur $C_{0}$ en contre-réaction, l'entrée non inverseuse étant à la masse. L'ALI
idéal en régime linéaire donne $V_{-} = V_{+} = 0$ : le courant d'entrée $v_{e}/R_{0}$ traverse intégralement le
condensateur, donc $\frac{v_{e}}{R_{0}} = -C_{0}\frac{dv_{s}}{dt}$ et

$v_{s}(t) = -\frac{1}{R_{0}C_{0}} \int^{t} v_{e}(t^{\prime})dt^{\prime}$

La constante de temps de l'énoncé est donc $\tau = R_{0}C_{0}$. $\square$

$C_{0}$

$R_{0}$
$-$
$\triangleright\infty$
$v_{e}$
$+ v_{s}$

$v_{s} = -\frac{1}{R_{0}C_{0}} \int v_{e} dt$ , $\tau = R_{0}C_{0}$

Figure 6: Montage intégrateur actif (Q30) : masse virtuelle sur l'entrée inverseuse, le courant $v_{e}/R_{0}$
charge le condensateur de contre-réaction.

**Commentaire du correcteur.** Le montage doit être dessiné (l'énoncé dit « proposer le schéma
») et le calcul mené, pas seulement le résultat annoncé. Deux réserves qu'il est bon de mentionner
: l'intégrateur pur est instable en pratique (la moindre composante continue sature la sortie), d'où
la résistance de fuite en parallèle sur $C_{0}$ dans les montages réels ; et le signe $-$ est intrinsèque
au montage inverseur — c'est précisément le signe qui figure dans l'expression de $v_{m}$ donnée par
l'énoncé.

**Q31**

**Stratégie.** Sur un intervalle, $v_{i,ech}$ est constant et $v_{i,mod}$ ne prend que deux valeurs opposées,
pendant $\alpha_{n}T_{e}$ puis $(1 - \alpha_{n})T_{e}$ : l'intégrale se calcule sans primitive.
**Rédaction.** Sur $]nT_{e},(n + 1)T_{e}]$, $v_{i,ech} = v_{i,n} = -Ri_{n}$ (Q28) est constant. D'après Q29,
$v_{i,mod} = -v_{i,n}$ pendant la durée $\alpha_{n}T_{e}$ (où $S > 0$) puis $+v_{i,n}$ pendant $(1 - \alpha_{n})T_{e}$. Donc

$\int_{nTe}^{(n+1)Te} v_{i,mod} dt = -v_{i,n} \alpha_{n}T_{e} + v_{i,n}(1 - \alpha_{n})T_{e} = v_{i,n}T_{e} (1 - 2\alpha_{n}).$

Or, d'après Q27, $1 - 2\alpha_{n} = 1 - \bigl(1 + \frac{u_{n}}{U_{0}}\bigr) = -\frac{u_{n}}{U_{0}}$, d'où

$v_{m,n} = -\frac{1}{\tau} \int_{nTe}^{(n+1)Te} v_{i,mod} dt = \frac{v_{i,n}T_{e}}{\tau} \cdot \frac{u_{n}}{U_{0}} = \frac{(-Ri_{n})T_{e}}{\tau U_{0}} u_{n}$

$v_{m,n} = -\frac{RT_{e}}{\tau U_{0}} u_{n} i_{n}$

La tension disponible en fin de chaque intervalle est donc proportionnelle au produit $u_{n}i_{n}$ des valeurs
échantillonnées, avec la constante multiplicative $-RT_{e}/(\tau U_{0})$, indépendante du signal : le montage
réalise bien la multiplication cherchée, et donc, échantillon par échantillon, la puissance instantanée.
$\square$

qQu3i1 **C** r:e **o** nc **m** d'es **m** lte **e** lpe **n** rt **t** oe **a** dr **i** mu **re** iet $1$ **d** p$-$ **u** os $2$ s **c** i $\alpha$ b $o_{n}$ l **r** e **r** q. **e** u **c** Di **t** fe **e** au **u** itx **r** a**.** fpaTpuatoerusatîe:trleoau $u$ q $b_{n}$ ul,ieeesrttiqco'uneestt $v$ ileantmdoadcnuhslaanlt'gieoenncdhdeaeîsnsiigegnmneeen((teettQnn2oo7nn $\rightarrow$ dseeunQlie2vm9eae $\rightarrow$ un)t

$i,$ **mod**
dvda'aarnmisaiplt'léidtnuaodnnesc)é,l'eicntetceq'reuvsiatldlceoen—qnueic $($ r'e $1$ esn$-$ tdl $2$ ale $\alpha s^{n}$ coa$)$ rltc $\rightarrow$ iuel é $1$ icmhematnéftadiilitalotdn.insLépeeamrqauoîtnirteeang $u$ t $e^{n}$ ren;'deeasttnsicnotlreérgemrcetordq $v$ u $u^{i}$ l $e^{,}a^{m}$ t $s^{o}$ e $i^{d}$ u $u$ rc,oemtc' $i$ emsvtearésiciern $v$ it $t^{i}$

peu sur $T_{e}$, ce qui renvoie à la condition de Shannon de la Q26.

$s_{r}$
$U_{0}$
$u_{0}$
$u_{1}$
$t$

$-U_{0}$
$\alpha_{0}T_{e} \alpha_{1}T_{e}$
$S$
$+V_{sat}$

$t$

$-V_{sat}$
$v_{i,mod}$
$+v_{i,0}$
$t$
$-v_{i,0}$
$0 T_{e} 2T_{e}$

Figure 7: Chronogrammes du multiplicateur numérique (Q27, Q29, Q31) : la rampe transforme la
valeur échantillonnée $u_{n}$ en rapport cyclique $\alpha_{n}$, qui pilote le signe de $v_{i,mod}$ ; l'intégrale sur une
période vaut $v_{i,n}T_{e}(1 - 2\alpha_{n}) \propto u_{n}i_{n}$.

**Q32**

**Rédaction.** Étudions les limites de $H = \bigl[1 - \frac{5}{(RC\omega)^{2}} + \frac{1}{jRC\omega} \bigl(6 - \frac{1}{(RC\omega)^{2}}\bigr)\bigr]^{-1}$.

• Quand $\omega \rightarrow +\infty$, tous les termes en $1/(RC\omega)$ tendent vers 0 : $\frac{H}{1} \rightarrow 1$, gain unité, déphasage nul.
• Quand $\omega \rightarrow 0$, le terme dominant du dénominateur est $-jRC\omega \cdot \frac{1}{(RC\omega)^{2}} = \frac{j}{(RC\omega)^{3}}$, donc

$\vert H\vert \sim (RC\omega)^{3} \rightarrow 0$ : le gain décroît comme $\omega^{3}$, soit une pente de $+60$ dB par décade.

Filtre passe-haut du troisième ordre, de gain unité à haute fréquence.
$\square$

**Commentaire du correcteur.** Il faut justifier par les deux limites, pas seulement annoncer «
passe-haut » : l'ordre 3 se lit sur l'exposant du comportement asymptotique, et c'est lui qui rend

l'oscillation possible (trois cellules peuvent fournir le déphasage de $\pi$ nécessaire, deux ne le pourraient
$\frac{H}{cé}$
pas). Attention : les trois cellules ne sont pas indépendantes (elles se chargent mutuellement), et
n'est donc pas le cube de la fonction de transfert d'une cellule — c'est d'ailleurs pourquoi l'énon
fournit $H$.

**Q33**

**Stratégie.** L'amplificateur est un montage inverseur ; en fermant $K^{\prime}$ on boucle le système, et
l'existence d'un régime sinusoïdal permanent impose la condition de bouclage $\frac{G}{co}_{\frac{H}{nd}} = 1$ (critère de
Barkhausen). Elle se scinde en une condition de phase (qui donne $\omega_{osc}$) et une ition de module
(qui donne $G$).
**Rédaction.** Gain de l'amplificateur. L'ALI est idéal, en régime linéaire ; l'entrée $+$ est à la
masse donc $V_{-} = 0$ (masse virtuelle). Le courant $v/R$ traverse $R^{\prime}$ :

$G = \frac{v_{s}}{v} = -\frac{R^{\prime}}{R}$

Condition d'oscillation. $K^{\prime}$ fermé, la sortie est rebouclée sur l'entrée du réseau : $v_{e} = v_{s}$. Comme
$v = H v_{e}$ et $v_{s} = Gv$, il vient $v_{s} = GH v_{s}$. Une solution sinusoïdale non nulle existe si et seulement
si
$GH(\omega_{osc}) = 1$

$G$ étant réel, cette égalité impose d'abord que $H$ soit réel :

$6 - \frac{1}{(RC\omega)^{2}} = 0 =\Rightarrow (RC\omega_{osc})^{2} = \frac{1}{6} =\Rightarrow \omega_{osc} = \frac{1}{RC}\sqrt{6}$

Pour cette pulsation, $\frac{5}{(RC\omega_{osc})^{2}} = 30$ et $H = \frac{1}{1 - 30} = -\frac{1}{29}$. La condition de module donne alors

$G = \frac{1}{H} = -29$ soit $R^{\prime} = 29R.$

Le signe négatif est cohérent : le réseau déphaseur apporte $\pi$ à cette pulsation, et l'amplificateur
inverseur apporte les $\pi$ manquants pour boucler à $2\pi$. $\square$

**Commentaire du correcteur.** La démarche « phase d'abord, module ensuite » est la seule
peffioucraqcueo:i chedrochiteêrt $\vert$ r $G$ e $\frac{H}{ré}$ e $\vert$ l $=$— $1$ peanrcpereqmueie $G$ r clo'ensdtu—it eàtunnoenélq'audamtieotntreen. E $\omega$ nifinnex, t $G$ ric $=$ ab$-$ le $2$. $9$ Isligfanuifitea $\vert$ u $G$ ss $\vert$ i $=$ di $2$ r $9$ e
$\frac{H}{\prime}$
:à é2c9ripreou $R$ r q $=$ ue$-$ le $2$ s $9R$ oscnil'laautrioanitsaduécmunarsreennts,pcheyqsuiqiuees.t Eexnacptreamtieqnute,l'oonbjpetrednedla $\vert G$ q $\vert$ uleésgtèiorenmseunivtasnutpeé.rieur

**Q34**

**Stratégie.** Question à prise d'initiative. Le raisonnement est celui de la stabilité de l'amplitude :
le gain doit être supérieur au gain critique pour les petites amplitudes (démarrage) et inférieur pour
les grandes (saturation douce), donc décroissant avec $A_{osc}$. On identifie ensuite $r$ en écrivant qu'à
$A_{osc} = 7$ V le gain vaut exactement le gain critique.
$R_{com}$
**Rédaction.** Le gain de l'amplificateur devient $\vert G\vert = R$ , et la condition de Barkhausen
$\vert G\vert = 29$ définit le gain critique. Le régime d'oscillation est stable en amplitude si :
•• ppoouurr $AA_{osc}$ pgreatnitdee,, $\vert G\vert G\vert\vert><2299$::toleusteospceilrltautirobnastisoonntcraomîto, rlteisesos;cillations démarrent ;

osc

c'est-à-dire si $R_{com}$ est une fonction décroissante de $A_{osc}$. Or

$\frac{d}{dA_{osc}} \Bigl(R_{0} + \frac{r}{1 +}_{\frac{Aosc}{V0}}\Bigr) = -\frac{r/V_{0}}{\Bigl( \Bigr)^{2}}1 + \frac{Aosc}{V0} < 0,$

alors que l'expression 2) est croissante. C'est donc

$r$
$R_{com} = R_{0} +$ (expression 1)
$1 + \frac{A_{osc}}{V_{0}}$

Vérification des deux bornes : à amplitude nulle $R_{com} = R_{0}+r$, qu'il faut supérieur à $29R = 145$ k $\Omega$
pl $R$ aouvarlde $\leqslant$ uémr $R$ carri $=$ rteirq $1$ u; $2$ e $5$ à, kailm $\Omega$ epxdlioistntuecdde $\vert G$ oinn $\vert$ cfi $\leqslant$ nui $2$ ne $5$ e $R<a^{c}m^{o}2^{m}9$ pl $\rightarrow$:itule $R$ ds $e^{0}$ o $=$ dsc'éi $1$ lql $2$ au $5$ tiilkoib $\Omega$ nrs,e,snoeeittde $\vert$ é $G$ lmle $\vert$ a $\rightarrow$ ersrte $2$ rs $5$ atia $<$ ebnlt $2$ e $9$.ja:(mAlaeviegsc.a)iln'extrparveesrssioenbi2e)n,

**com** $0$
Détermination de $r$. L'amplitude s'établit à la valeur $A_{osc}$ pour laquelle $R_{com} = 29R$ :

$R_{0} + \frac{r}{1 +}_{\frac{Aosc}{V0}} = 29R =\Rightarrow r = (29R - R_{0})\bigl(1 + \frac{A_{osc}}{V_{0}}\bigr) = (145 - 125) \times \bigl(1 + \frac{7}{5}\bigr)$ k $\Omega$

$r = 20 \times 2,4 = 48$ k $\Omega$
Contrôle : $R_{0} + r = 173$ k $\Omega > 145$ k $\Omega$, le démarrage est bien assuré. $\square$

**Commentaire du correcteur.** La question demande « et pourquoi ? » : l'argument de
stabilité doit être écrit dans les deux sens (démarrage et saturation), et non résumé par « il faut que
le gain diminue ». La vérification des valeurs limites ( $R_{0} + r = 173$ k $\Omega$ et $R_{0} = 125$ k $\Omega$ encadrant
$29R = 145$ k $\Omega$) est le contrôle qui distingue une réponse justifiée d'une réponse devinée : sans elle,
on ne sait pas si l'équilibre existe. Piège numérique : $29R$ vaut $145$ k $\Omega$ et non $29$ k $\Omega$ ; $R$ est en
kilohms comme $R_{0}$.
## Partie D — Accumulateur lithium-air

I — Stabilité du lithium

**Q35**

**Rédaction.** Les deux demi-équations, écrites dans le sens de la réduction :

$Li_{(aq)}^{+} + e^{-} = Li_{(s)} , 2H_{(aq)}^{+} + 2e^{-} = H_{2(g)}$

Le lithium métallique est oxydé par $H^{+}$ ; en ajustant sur deux atomes de lithium (deux électrons
échangés) :
$2Li_{(s)} + 2H_{(aq)}^{+} = 2Li_{(aq)}^{+} + H_{2(g)}$

Cette réaction est la somme de l'oxydation de $Li$ et de la réduction de $H^{+}$, avec $n = 2$ électrons
échangés ; son enthalpie libre standard vaut donc

$\Delta_{r}G^{o} = -nF (E_{2}^{o} - E_{1}^{o}) = -2F \bigl[E^{o}(H^{+}/H_{2}) - E^{o}(Li^{+}/Li)\bigr]$

soit numériquement $\Delta_{r}G^{o} = -2 \times 9,65 \times 10^{4} \times [0 - (-3,045)] = -5,88 \times 10^{5}$ J $\cdot$ mo $l^{-1}$, c'est-à-dire
$\Delta_{r}G^{o} \simeq -588$ kJ $\cdot$ mo $l^{-1} \square$

**Commentaire du correcteur.** Le signe est ici tout le sujet : la relation $\Delta_{r}G^{o} = -nF\Delta E^{o}$
avec $\Delta E^{o} = E^{o}($ oxydant$) - E^{o}($ réducteur$)$, c'est-à-dire le potentiel du couple qui est réduit moins
celui du couple qui est oxydé. Ici l'oxydant est $H^{+}$ et le réducteur $Li$, donc $\Delta E^{o} = 0-(-3,045) > 0$
et $\Delta_{r}G^{o} < 0$ : la réaction est thermodynamiquement favorisée, ce qui est conforme à l'intuition (le
lithium réagit violemment avec l'eau). L'énoncé impose l'ajustement à deux atomes de lithium : le
respecter compte, car $\Delta_{r}G^{o}$ est proportionnel à $n$.

**Q36**

**Rédaction.** La constante d'équilibre s'obtient par $\Delta_{r}G^{o} = -RT lnK^{o}$, soit

$K^{o} = exp\bigl(-\frac{\Delta_{r}G}{RT}^{o}\bigr) = exp\bigl(\frac{2F (E_{2} - E_{1})}{RT}^{o o}\bigr)$ ou $log K^{o} = \frac{2(E_{2} - E_{1})}{0,059}^{o o}$

$log K^{o} = \frac{2 \times 3,045}{0,059} = 103 =\Rightarrow K^{o} \simeq 10^{103}$

Conséquences. La réaction est totale : en l'absence de blocage cinétique, le lithium métallique mis
au contact d'une solution aqueuse serait intégralement consommé, même à très faible concentration
en $H^{+}$ (l'eau elle-même suffit). L'accumulateur s'autodéchargerait donc immédiatement et
irréversiblement ; de plus, le dégagement de dihydrogène, très inflammable, dans un milieu confiné
et exothermique, présente un risque d'incendie ou d'explosion. C'est ce qui rend indispensable le
revêtement protecteur de l'électrode de lithium, perméable aux seuls ions $Li^{+}$. $\square$

**Commentaire du correcteur.** Passer par $log K^{o} = n\Delta E^{o}/0,059$ est plus rapide et plus sûr
que l'exponentielle (l'énoncé fournit $RT ln10/F = 0,059$ V précisément pour cela) ; une calculatrice
renvoie d'ailleurs un dépassement de capacité sur $e^{237}$. La question « quelles pourraient en être les
conséquences ? » attend deux réponses distinctes — autodécharge/destruction de l'électrode, et
danger lié au dihydrogène — et fait le lien avec le revêtement décrit à la partie II.

**Q37**

**Rédaction.** Les ions $H^{+}$ sont réactifs dans l'équation bilan. Augmenter le pH, c'est diminuer $[H^{+}]$,
donc augmenter le quotient de réaction

$+ 2 o$
$Q_{r} = \frac{[Li ] p(H_{2})/p}{[H^{+}]^{2}}$

(à $[Li^{+}]$ et $p(H_{2})$ fixés). Comme $\Delta_{r}G = \Delta_{r}G^{o} + RT lnQ_{r}$ est une fonction croissante de $Q_{r}$,
l'enthalpie libre de réaction augmente : la réaction est thermodynamiquement moins favorisée.

Diminuer $[H^{+}]$ (réactif) augmente $Q_{r},$ donc $\Delta_{r}G :$ sens direct défavorisé.

$\square$

**Commentaire du correcteur.** Réponse qualitative attendue en trois lignes : c'est la loi de
modération appliquée à un réactif dont on diminue l'activité. On peut la formuler avec les potentiels
(le potentiel du couple $H^{+}/H_{2}$ décroît de $0,059$ V par unité de pH tandis que celui du lithium n'en
dépend pas, donc l'écart des potentiels diminue), ce qui prépare directement la Q38. Ce qu'il ne
faut pas écrire : que la constante $K^{o}$ diminue — $K^{o}$ ne dépend que de la température.

**Q38**

**Stratégie.** Formule de Nernst pour chacun des deux couples, puis $\Delta_{r}G = -nF(E_{2} - E_{1})$, qui est
la version « hors standard » de la relation de Q35.

**Rédaction.** Potentiels. Pour le couple du lithium ( $Li^{+} + e^{-} = Li$, $Li$ solide d'activité 1) :

$o + + +$
$\frac{E_{1} = E (Li /Li) + 0,059 log[Li ] = -3,045 + 0,059log[Li ]}{+ - o}$

Pour le couple de l'eau ( $2H + 2e = H_{2}$), avec $p(H_{2}) = 1$ bar $= p$ :

$E_{2} = E^{o}(H^{+}/H_{2}) + \frac{0,059}{2} log \frac{[H^{+}]^{2}}{p(H_{2})/p^{o}} = 0,059log[H^{+}] =\Rightarrow E_{2} = -0,059 pH$

Enthalpie libre de réaction. Avec $n = 2$,

$\Delta_{r}G = -2F (E_{2} - E_{1}) = -2F \bigl(-0,059pH + 3,045 - 0,059log[Li^{+}]\bigr),$

soit, en faisant apparaître $\Delta_{r}G^{o} = -2F \times 3,045$ :

$o \bigl( + \bigr)$
$\frac{\Delta_{r}G = \Delta_{r}G + 2F \times 0,059 pH + log[Li ]}{-1}$

Application numérique ( $pH = 14$, $[Li^{+}] = 1,0$ mol $\cdot$ L , $T = 298$ K) :

$\Delta_{r}G = -588 + 2 \times 9,65 \times 10^{4} \times 0,059 \times 14 \times 10^{-3} = -588 + 159 = -4,3 \times 10^{2}$ kJ $\cdot$ mo $l^{-1}$

Conclusion. $\Delta_{r}G$ reste très largement négatif : la réaction demeure thermodynamiquement
quantitative.

Non : le milieu basique atténue la force motrice ( $+159$ kJ $\cdot$ mo $l^{-1}$) mais ne l'annule pas.

Il faudrait $pH \simeq 52$ pour annuler $\Delta_{r}G$, ce qui est hors d'atteinte en solution aqueuse. Seul un
obstacle cinétique — le revêtement étanche à l'eau — peut protéger le lithium. $\square$

**Commentaire du correcteur.** Trois vérifications. (i) L'activité du lithium solide vaut 1 : elle
ne figure pas dans la formule de Nernst. (ii) Pour le couple de l'eau, le facteur est $0,059/2$ devant
$log[H^{+}]^{2}$, ce qui redonne $0,059log[H^{+}]$ : les deux « 2 » se simplifient, mais il faut les écrire. (iii)
La question demande explicitement de conclure (« la réaction est-elle évitée ? ») — répondre par
un simple nombre serait incomplet, et la conclusion attendue est négative, ce qui explique tout le
dispositif de la partie II.

**II — Fonctionnement de l'accumulateur**

**Q39**

**Rédaction.** Demi-réaction sur l'électrode de nickel (électrode à dioxygène, en milieu basique) :

$O_{2(g)} + 2H_{2}O_{(l)} + 4e^{-} = 4HO_{(aq)}^{-}$

Potentiel. Le potentiel standard fourni concerne le couple écrit en milieu acide ( $O_{2} + 4H^{+} + 4e^{-} =$
$2H_{2}O$, $E^{o} = 1,23$ V). La formule de Nernst donne

$E_{O2} = E^{o}(O_{2}/H_{2}O) + \frac{0,059}{4} log \bigl(\frac{p(O_{2})}{p^{o}}[H^{+}]^{4}\bigr) = 1,23 + \frac{0,059}{4} log \frac{p(O_{2})}{p^{o}} - 0,059pH.$

Avec $p(O_{2}) = 0,2$ bar et $pH = 14$ :

$E_{O2} = 1,23 + 0,0148 \times (-0,70) - 0,826 = 1,23 - 0,010 - 0,826 =\Rightarrow E_{O2} = 0,39$ V

Électrode de lithium, avec $[Li^{+}] = 0,1$ mol $\cdot L^{-1}$ :

$E_{Li} = -3,045 + 0,059log(0,1) = -3,045 - 0,059 =\Rightarrow E_{Li} = -3,10$ V

Force électromotrice. La f.é.m. est la différence des potentiels des deux électrodes, la borne $+$ étant
celle de plus haut potentiel :

$e = E_{O2} - E_{Li} = 0,39 + 3,10 =\Rightarrow e = 3,5$ V

en bon accord avec la valeur de 3 V annoncée dans le tableau 1 pour une cellule réelle (l'écart
provient des chutes ohmiques et des surtensions, absentes du calcul thermodynamique). $\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse est d'oublier le terme $-0,059pH$ : à
pH 14, il vaut $-0,83$ V, soit les deux tiers du potentiel standard. Écrire la demi-équation en milieu
basique tout en appliquant Nernst avec le $E^{o}$ acide est parfaitement licite (c'est le même couple,
donc le même potentiel), à condition de le dire ; on peut aussi calculer $E^{o}$ du couple $O_{2}/HO^{-}$
( $1,23 - 0,059 \times 14 = 0,40$ V) et vérifier la cohérence. Le terme en $p(O_{2})$ ne pèse que $10$ mV : le
signaler comme négligeable est une bonne façon de montrer qu'on maîtrise les ordres de grandeur,
mais il faut l'avoir calculé.

**Q40**

**Stratégie.** En décharge, l'accumulateur fonctionne en générateur : la borne négative est celle où a
lieu l'oxydation (anode), la positive celle où a lieu la réduction (cathode). Tout le reste s'en déduit.
**Rédaction.** En décharge :
• **Électrode de lithium** : siège de l'oxydation $Li_{(s)} = Li_{(aq)}^{+} + e^{-}$, c'est l' **anode** ; elle libère les

électrons dans le circuit extérieur, c'est donc le **pôle** $-$ (potentiel le plus bas, cf. Q39).
• **Électrode de carbone poreux** : siège de la réduction $O_{2} + 2H_{2}O + 4e^{-} = 4HO^{-}$, c'est la
**cathode**, donc le **pôle** $+$.
• **Électrons** : ils circulent dans le circuit extérieur de l'électrode de lithium vers l'électrode de
carbone (du $-$ vers le $+$).
• **Courant** : de sens conventionnel opposé, il circule dans le circuit extérieur du $+$ vers le $-$,
c'est-à-dire du carbone vers le lithium à travers $R$.
• **Ions dans l'électrolyte** : les cations $Li^{+}$ migrent vers la cathode (électrode de carbone, pôle
$+$), les anions $HO^{-}$ vers l'anode (électrode de lithium, pôle $-$) : le courant est ainsi assuré à
l'intérieur du même sens que du $-$ vers le $+$.
$\square$

$- - \frac{sens conventionnel du courant i}{R} + +$

$e^{-} e^{-}$

**électrolyte basique**
$Li^{+}$
**x**
**iL uero** $O_{2}$ **(air)**

$-$ **p**
$HO$ **C**

**anode (**$-$**) : oxydation cathode (** $+$**) : réduction**
$Li = Li^{+} + e^{-} O_{2} + 2H_{2}O + 4e^{-} = 4HO^{-}$

Figure 8: Document réponse Q40 : accumulateur Li-air **en décharge**. L'électrode de lithium est
l'anode et le pôle $-$, l'électrode de carbone poreux la cathode et le pôle $+$ ; dans l'électrolyte, $Li^{+}$
migre vers la cathode et $HO^{-}$ vers l'anode.

**Commentaire du correcteur.** Le piège classique est l'association « anode = pôle $+$ », vraie
en électrolyse (charge) et fausse en décharge : la bonne règle, valable dans tous les cas, est anode
= oxydation, et c'est la nature du fonctionnement (générateur ou récepteur) qui fixe la polarité.
Deuxième piège : le sens de migration des ions. Les anions vont toujours vers l'anode — d'où leur
nom — et cela assure la neutralité locale : à la cathode on produit $HO^{-}$, il faut donc qu'ils s'en
éloignent et que $Li^{+}$ s'en rapproche. Enfin l'énoncé énumère six items : les traiter tous, explicitement,
sur le document réponse.

**Q41**

**Rédaction.** La lithine précipite là où le produit $[Li^{+}][HO^{-}]$ est le plus grand. En décharge : les
ions $HO^{-}$ sont produits à l'électrode à dioxygène (carbone poreux, ou nickel selon la position de
$K$), et c'est vers cette même électrode que migrent les ions $Li^{+}$ (Q40). Les deux ions se rencontrent
donc en concentration maximale au voisinage immédiat de l'électrode à $O_{2}$ :

Le précipité LiOH se forme à l'électrode à dioxygène, en décharge.

(En charge, au contraire, $HO^{-}$ y est consommé et $Li^{+}$ s'en éloigne : il n'y a pas de précipitation à
cet endroit.)
Problème posé. L'électrode à $O_{2}$ est poreuse : le dépôt solide obstrue ses pores et recouvre sa
surface active. Il en résulte
• un blocage de la diffusion du dioxygène depuis l'air vers les sites réactionnels, donc une chute du
courant disponible ;
• une passivation de la surface, donc une augmentation de la résistance interne et des surtensions,
donc une chute de la tension en charge et du rendement ;
• à terme, une perte de capacité irréversible si le dépôt ne se redissout pas à la charge.

$\square$

**Commentaire du correcteur.** Il faut répondre aux trois demandes : où, quand, et quel
problème. La localisation se justifie par la migration des ions établie en Q40 : ce n'est pas « au
fond de l'accumulateur » (ce que l'énoncé suppose ensuite, une fois le problème résolu), mais bien à
l'électrode à dioxygène. Le mot clé est poreuse : c'est la porosité, indispensable à l'arrivée de $O_{2}$,
qui rend le colmatage particulièrement pénalisant.

**Q42**

**S** $\rightarrow$ hy **t** p **r** q **a** ou **t** tah **é** nè **g** ts **i** ie **e** ts**.** éadQveaunmetsatdtioeiènrceaàldcpuerllieisrte.hidu'min,itpiautiisvere:trailnfcahuetr claonfsratrcutiiorensqoui-imreêsmtee elna scohlauîtnieoné.nOerngiean $\rightarrow$ nonchcearlgees

**Rédaction.** Hypothèses.

1. On considère la décharge complète d'une batterie chargée à son maximum, c'est-à-dire l'énergie
nécessaire à l'autonomie maximale de 600 km.
2. Tout le lithium oxydé se retrouve sous forme d'ions $Li^{+}$, qui précipitent en LiOH dès que la
concentration atteint $c_{max}$ ; la fraction dissoute est au plus $c_{max} \times V$ , où $V$ est le volume
d'électrolyte, assimilé au volume de la batterie (ce qui majore la fraction dissoute, donc minore
le dépôt).
3. Le rendement faradique est de 1 (pas de réaction parasite).
Énergie et charge. Pour 600 km à $15$ kW $\cdot$ h par 100 km :

$W = 6 \times 15 = 90$ kW $\cdot$ h $= 90 \times 3,6 \times 10^{6} = 3,24 \times 10^{8}$ J$.$

Les cellules étant en série, la même charge $Q$ traverse chacune d'elles et $W = QU_{batterie}$ :

$Q = \frac{W}{U} = \frac{3,24 \times 10^{8}}{400} = 8,1 \times 10^{5}$ C$.$

Quantité de lithium. La demi-équation $Li = Li^{+} + e^{-}$ échange un électron par ion : dans chaque
cellule, $n_{cell} = Q/F = 8,1 \times 10^{5}/9,65 \times 10^{4} = 8,4$ mol. Le nombre de cellules en série vaut
$N = U/e_{cell} = 400/3 = 1,3 \times 10^{2}$, d'où

$n_{Li}+ = N \frac{Q}{F} = 133 \times 8,4 = 1,12 \times 10^{3}$ mol$.$

Volume et fraction dissoute. Le volume de la batterie est $V = W/W_{max} = 90/2,2 = 41$ L, d'où une
quantité maximale d'ions restant en solution $n_{dissous} = c_{max}V = 5,25 \times 41 = 2,2 \times 10^{2}$ mol.
Masse de lithine. Avec $M(LiOH) = 6,9 + 16 + 1 = 23,9$ g $\cdot$ mo $l^{-1}$ :

$m = (n_{Li}+ - n_{dissous})M(LiOH) = (1119 - 215) \times 23,9$ g

$m \simeq 9,0 \times 10^{2}$ mol $\times 23,9$ g $\cdot$ mo $l^{-1} \simeq 2,2 \times 10^{1}$ kg

Commentaire. Une vingtaine de kilogrammes de solide pour une batterie de 41 litres : c'est
considérable (la masse de lithium consommée n'est elle-même que de $1119 \times 6,9 = 7,7$ kg). Ce
dépôt représente à lui seul une part importante de la masse embarquée et occupe un volume non
négligeable ; sa gestion — évacuation, redissolution à la charge — est le verrou technologique de la
filière lithium-air. $\square$

**Commentaire du correcteur.** Question longue mais entièrement guidée par le tableau de
données : la difficulté est de ne pas s'égarer dans les facteurs $N$. Le point à ne pas manquer :
les cellules sont en série, donc la charge est la même dans chacune et c'est le nombre de cellules
qui multiplie la quantité de matière, pas la charge. Contrôle d'homogénéité et de vraisemblance
obligatoire : quelques dizaines de kilogrammes, c'est beaucoup, mais du même ordre que les 7,7 kg
de lithium consommés — si l'on trouve quelques grammes ou plusieurs tonnes, c'est qu'un facteur
$F$, $N$ ou $3,6 \times 10^{6}$ manque. Enfin, la fraction dissoute ( $215$ mol sur $1119$) n'est pas négligeable : la
retrancher fait partie de la question, puisque l'énoncé donne $c_{max}$.

**Q43**

**Stratégie.** On identifie ce qui limite le courant dans chaque sens de fonctionnement : le transport
de matière en décharge, la cinétique de transfert électronique en charge.
**Rédaction.** En décharge, le dioxygène est consommé : il doit être amené depuis l'air jusqu'aux
sites réactionnels, où il doit de plus se dissoudre dans l'électrolyte. L'étape limitante est le transport
(diffusion) de $O_{2}$ ; on y remédie non par la cinétique mais par la géométrie, en offrant une très
grande surface d'échange et des chemins de diffusion courts : c'est le rôle de l'électrode en carbone
poreux, à travers laquelle diffuse le dioxygène (figure 15a).
En charge, le dioxygène est au contraire produit et s'échappe spontanément sous forme de gaz
: aucune porosité n'est nécessaire. Ce qui limite alors le courant est la cinétique du transfert
électronique, la réaction de dégagement de $O_{2}$ présentant une forte surtension ; il faut donc une
électrode électrocatalytique, c'est-à-dire rapide — l'électrode de nickel, qui de plus ne s'oxyde pas
aux potentiels élevés atteints en charge, alors que le carbone y serait corrodé.

C'est à la charge qu'une réaction rapide est nécessaire : électrode de nickel.

À la décharge, c'est l'apport de $O_{2}$ qui limite : électrode de carbone poreux.

Une réaction rapide en charge signifie une surtension plus faible, donc une tension de charge plus
proche de la f.é.m., donc un meilleur rendement énergétique du cycle et une recharge plus rapide. $\square$

**Commentaire du correcteur.** La figure 15a tranche la question : la flèche $O_{2}$ à l'électrode de
nickel est dirigée vers le haut (dégagement gazeux), tandis que celle de l'électrode de droite entre
depuis l'air. Lire ces deux flèches évite toute hésitation. L'argument à écrire est celui de l'étape
limitante — transport en décharge, transfert en charge — et non un vague « il faut aller vite pour
recharger ». Il faut également justifier les deux électrodes, comme l'énoncé le demande.

**Q44**

**Stratégie.** « Spontanée » signifie : sans commande extérieure, donc pilotée par la seule grandeur
qui change de signe entre charge et décharge — le sens du courant. Le composant qui ne laisse
passer le courant que dans un sens est la diode.
**Rédaction.** Entre charge et décharge, le courant traversant l'accumulateur change de sens. Il
suffit donc de placer les deux électrodes à dioxygène en parallèle, chacune en série avec une diode,
les deux diodes étant montées en sens inverses l'une de l'autre :
• en décharge, la diode de la branche du carbone poreux est passante, celle du nickel est bloquée :
seule l'électrode poreuse travaille ;
• en charge, le courant s'inverse, la première diode se bloque et la seconde devient passante : seule
l'électrode de nickel travaille.
La commutation est ainsi automatique, sans capteur ni commande. $\square$

décharge
électrode de carbone poreux
(décharge)

vers le circuit extérieur

électrode de nickel
(charge)

charge

Figure 9: Q44 : réalisation de l'interrupteur $K$ par deux diodes tête-bêche. En décharge, le courant
sort de l'électrode à dioxygène (pôle $+$) vers le circuit extérieur et n'emprunte que la branche du
carbone poreux ; en charge il s'inverse et n'emprunte que celle du nickel. La commutation est donc
spontanée.

**Commentaire du correcteur.** Le mot « spontanée » est l'indice : il exclut tout interrupteur
commandé (transistor piloté, relais) et impose un composant passif non linéaire — la diode. Deux
précisions valorisées : les diodes doivent être orientées en sens inverses (une diode seule ne ferait
qu'interdire un des deux fonctionnements), et leur tension de seuil ( $\sim 0,6$ V pour une diode au
silicium) n'est pas négligeable devant les 3 V de la cellule : on choisira des diodes à faible chute
directe (Schottky), sous peine de perdre $20\%$ du rendement.

**Bilan de la copie.** Les 44 questions du sujet sont traitées dans l'ordre et avec la numérotation de
l'énoncé. Deux points ont été signalés en cours de rédaction et sont rappelés ici pour la transparence
: les données numériques de la **Q10** sont surdéterminées (résonance à 200 kHz avec $C = 20$ pF,
allure de la figure 3 et puissance de 1 kW sous 100 V ne sont pas simultanément réalisables ; on suit
l'énoncé, qui prescrit de se placer « dans les conditions de la figure 3 »), et la droite de régression
imprimée sur la figure 6 ( $y = 0,927x + 0,819$) diffère légèrement de l'ajustement des dix mesures
listées dans le code Python de la **Q15** ( $0,86$ et $0,79$) — sans conséquence sur les réponses demandées,
la légende faisant foi.
