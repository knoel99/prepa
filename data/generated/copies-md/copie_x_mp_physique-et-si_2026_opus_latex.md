# Concours X–ESPCI 2026 — Épreuve de Physique et Sciences de
# l'Ingénieur
# Filière MP — Corrigé rédigé

Corrigé exemplaire

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

Sur les satellites d'étude du Soleil
## En-tête et fil directeur

Le sujet est construit en deux parties strictement indépendantes autour de la mission SMILE d'étude
du vent solaire. **La partie Physique** traite d'abord la propagation d'une onde électromagnétique
dans l'ionosphère modélisée en plasma froid non collisionnel (relation de dispersion, pulsation plasma,
dispersion), puis l'existence et la stabilité des points de Lagrange du système Soleil–Terre (référentiel
tournant, pseudo-potentiel, constante de Jacobi, stabilité dynamique par la force de Coriolis). **La**
**partie Sciences de l'ingénieur** étudie le déploiement des panneaux solaires (analyse mécanique,
dynamique du solide, torseurs) puis leur orientation (asservissement en vitesse et en position). Le
fil directeur commun est le maintien à poste d'un satellite d'observation : où le placer, comment
communiquer avec lui, comment déployer et orienter ses panneaux.
## Carte stratégique

Aucun rapport du jury n'accompagne ce sujet dans le dossier fourni : les indications ci-dessous
proviennent uniquement de l'énoncé.

• **Gestion du temps.** L'énoncé conseille « de ne pas consacrer plus de deux heures par partie
». Les deux parties étant indépendantes, on sécurise d'abord les questions de cours (1, 2, 4 en
physique ; 18–23, 31–37 en SI), puis on attaque les blocs techniques.
• **Applications numériques.** Consigne stricte : deux chiffres significatifs pour les A.N., un seul
pour les ordres de grandeur. Concernées : 3b, 6b, 12, 16b, 17, 33.
• **Questions qualitatives à argumenter systématiquement** : 3c–d, 5, 6b, 8, 13, 14, 20, 28–30,
36–37.
• **Questions les plus discriminantes** (résolution la plus détaillée) : 3a, 7–8, 10–12, 15–17
(physique) ; 24–27 (dynamique du déploiement, SI).
• **Outils du formulaire** : double produit vectoriel (Q3a, Q7), gradient en cylindriques (Q7,
Q10–11). À citer explicitement.

## Partie Physique — 1. Communications entre le satellite et la Terre

**Question 1.a**

**Stratégie.** On applique la deuxième loi de Newton à une particule du plasma, en recensant les
forces : le plasma est « peu dense » (non collisionnel) et les seules interactions retenues sont celles
du champ de l'onde.

**Rédaction.** Une particule de charge $q$ et de masse $m$ est soumise à la force de Lorentz. Le plasma
étant peu dense, on néglige les chocs entre particules ; la gravité est négligeable devant les forces
électromagnétiques. Le principe fondamental de la dynamique dans le référentiel (galiléen) lié à la
Terre donne
$m \frac{d\vec v}{dt} = q \vec{E}(\vec{r},t) + \vec{v} \wedge \vec{B}(\vec{r},t) .$
$\Bigl( \Bigr)$

$\square$

**Commentaire du correcteur.** Piège de ma résolution : bien préciser que l'on néglige poids et
collisions, sinon l'équation n'est pas justifiée ; ne pas oublier le terme magnétique à ce stade, il sera
discuté en 1.b.

**Question 1.b**

**Stratégie.** On compare les ordres de grandeur des forces électrique et magnétique pour une onde
électromagnétique en régime non relativiste.

**Rédaction.** Pour une onde électromagnétique dans le vide (ou un plasma peu dense), $\Vert\vec{B}\Vert \simeq$
$\Vert\vec{E}\Vert/c$. Le rapport des normes des forces magnétique et électrique vaut donc

$\frac{\Vert q\vec v \wedge B\vec\Vert}{\Vert q E\vec\Vert} \sim \frac{v B}{E} \sim \frac{v}{c} \ll 1$

car $v \ll c$. La force magnétique est négligeable devant la force électrique. L'équation du mouvement
se simplifie en
$m \frac{d\vec v}{dt} = q \vec{E}(\vec{r},t) .$

$\square$

**Commentaire du correcteur.** Piège : il faut vraiment comparer les deux forces (via $B \simeq E/c$)
et non affirmer sans justification que « le champ magnétique est faible ».

**Question 2.a**

**Stratégie.** On compare les vitesses acquises par électrons et ions sous la même force électrique,
en régime harmonique.

**Rédaction.** Sous $\vec{E}$, une particule acquiert une vitesse d'amplitude $\propto q/m$ (d'après 1.b, $\vec{\dot{v}} = \frac{q}{m}\vec{E}$).
Ions et électrons portant des charges de même valeur absolue $e$, le rapport des vitesses est $v_{i}/v_{e} \sim$
$m_{e}/m_{i}$. Or $m_{i} \gtrsim m_{p} = 1,6 \times 10^{-27}$ kg, soit $m_{e}/m_{p} \approx 5,7 \times 10^{-4} \ll 1$. Comme $n_{i} = n_{e}$, la densité
de courant ionique $\vec{j}_{i} = n_{i}q_{i}\vec{v}_{i}$ est négligeable devant $\vec{j}_{e}$. Seuls les électrons contribuent au courant.
$\square$

**Commentaire du correcteur.** Piège : l'argument porte sur la masse (inertie), pas sur la charge,
identique en valeur absolue.

**Question 2.b**

**Stratégie.** On résout l'équation de 1.b en notation complexe pour l'électron ( $q = -e$, $m = m_{e}$),
puis on forme $\vec{j} = n_{e}q\vec{v}$.

**Rédaction.** Avec la convention $\vec{E} = \vec{E}_{0} e^{i(\vec{k}\vec{\cdot r}-\omega t)}$, on a $\frac{d}{dt} \rightarrow -i\omega$. L'équation $m_{e}\vec{\dot{v}} = -e\vec{E}$ donne

$-i\omega m_{e}\vec{v} = -e\vec{E} =\Rightarrow \vec{v} = \frac{e}{i\omega m_{e}} \vec{E}.$

$2 2$
La densité de courant (électrons seuls, d'après 2.a) est $\vec{j} = n_{e}(-e)\vec{v} = -\frac{n_{e}e}{i\omega m_{e}}\vec{E} = i \frac{n_{e}e}{\omega m_{e}}\vec{E}$. On

identifie $\vec{j} = \sigma \vec{E}$ avec

$2 2 2$
$\sigma = i \frac{n_{e}e}{m_{e} \omega} = i \frac{\epsilon_{0} \omega_{p}}{\omega} , \omega_{p}^{2} = \frac{n_{e}e}{\epsilon_{0}m_{e}}.$

$\square$

**Commentaire du correcteur.** Piège : soigner le signe de $1/i = -i$ ; $\sigma$ est imaginaire pur, signe
d'un milieu non dissipatif (courant en quadrature avec $\vec{E}$).

**Question 3.a**

**Stratégie.** On injecte l'onde plane dans les équations de Maxwell (Faraday et Ampère–Maxwell)
en notation complexe, avec $=_{\frac{\sigma}{or}\frac{E\vec}{m}}$ ; l'onde transverse ( $\vec{k} \cdot \vec{E} = 0$) fournit la relation entre $k$ et $\omega$.
$\frac{\vec j}{d}$
Le double produit vectoriel u f ulaire est utilisé.

**Rédaction.** En notation complexe, $\nabla \rightarrow \vec{ik}$, $\partial_{t} \rightarrow -i\omega$. Maxwell–Faraday : $\vec{ik} \wedge \vec{E} = i\omega \vec{B}$, d'où
$\vec$
$\vec{B} = \frac{k \wedge E\vec}{\omega}$. Maxwell–Ampère : $\vec{ik} \wedge \vec{B} = \mu_{0}\vec{j} + \mu_{0}\epsilon_{0}(-i\omega)\vec{E}$. En substituant $\vec{B}$ :

$\frac{i}{\omega} \vec{k} \wedge (\vec{k} \wedge \vec{E}) = \mu_{0}\bigl(\sigma - i\epsilon_{0}\omega\bigr)\vec{E}.$

Avec la formule du double produit vectoriel $\vec{k}\wedge(\vec{k}\wedge\vec{E}) = (\vec{k}\cdot\vec{E})\vec{k}-k^{2}\vec{E}$ et la transversalité $\vec{k}\cdot\vec{E} = 0$
(structure d'onde plane dans un milieu isotrope) :

$-\frac{ik^{2}}{\omega}\vec{E} = \mu_{0}(\sigma - i\epsilon_{0}\omega)\vec{E}.$

En reportant $\sigma = i\epsilon_{0}\omega_{p}^{2}/\omega$, il vient $-ik^{2} = i\mu_{0}\epsilon_{0}\omega_{p}^{2} - i\mu_{0}\epsilon_{0}\omega^{2}$, soit, avec $\mu_{0}\epsilon_{0} = 1/c^{2}$,

$k^{2}c^{2} = \omega^{2} - \omega_{p}^{2} .$

La relation de dispersion fait apparaître une pulsation particulière $\omega_{p}$ (annulant $k$) :

$\sqrt{2}$
$\omega_{p} = \frac{n_{e}e}{\epsilon_{0}m_{e}} .$

$\square$

**Commentaire du correcteur.** Pièges : citer explicitement le double produit vectoriel du
formulaire et justifier $\vec{k} \cdot \vec{E} = 0$ ; ne pas confondre $\omega_{p}$ (propriété du milieu) avec $\omega$ (de l'onde).

**Question 3.b**

**Stratégie.** Application numérique directe, ordre de grandeur (un chiffre significatif).

**Rédaction.**

$\omega_{p} = \frac{n_{e}e}{\epsilon_{0}m_{e}} = \frac{10^{12} \times (1,6 \times 10^{-19})^{2}}{8,8 \times 10^{-12} \times 9,1 \times 10^{-31}} \approx \frac{2,56 \times 10^{-26}}{8,0 \times 10^{-42}} \approx 3,2 \times 10 s .$
$2 2 15 -2$

$\omega_{p} \approx 5,7 \times 10^{7}$ rad $\cdot s^{-1}$, d'où

$f_{p} = \frac{\omega_{p}}{2\pi} \approx 9 \times 10^{6} Hz \sim 10 MHz .$

$\square$

**Commentaire du correcteur.** Piège : rester à un chiffre significatif pour l'ordre de grandeur,
comme demandé en préambule.

**Question 3.c**

**Stratégie.** Interprétation physique de $\omega_{p}$.

**Rédaction.** La pulsation plasma est la pulsation propre des oscillations collectives des électrons
autour des ions : écartés de leur position, les électrons subissent une force de rappel électrostatique et
oscillent à $\omega_{p}$. C'est la fréquence caractéristique de réponse du plasma à une sollicitation électrique.
$\square$

**Commentaire du correcteur.** Piège : donner une image physique (oscillation de rappel), pas
seulement « fréquence de coupure ».

**Question 3.d**

**Stratégie.** Discuter le signe de $k^{2}$ selon $\omega$.

**Rédaction.** D'après $k^{2}c^{2} = \omega^{2} - \omega_{p}^{2}$ :

• si $\omega < \omega_{p}$ : $k^{2} < 0$, $k$ imaginaire pur, l'onde est évanescente et ne se propage pas (elle est réfléchie
par le plasma) ;

• si $\omega > \omega_{p}$ : $k$ réel, l'onde se propage.

Conséquence : pour transmettre des données à travers l'ionosphère, il faut $f > f_{p}$. En dessous de
$f_{p}$, les ondes sont renvoyées vers le sol (utile pour les radiocommunications terrestres, rédhibitoire
pour un lien satellite). $\square$

**Commentaire du correcteur.** Piège : bien conclure sur la transmission (le sujet le demande
explicitement) et non seulement sur la propagation.

**Question 4**

**Stratégie.** On dérive la relation de dispersion pour $v_{\varphi} = \omega/k$ et $v_{g} = d\omega/dk$.

**Rédaction.** Pour $\omega > \omega_{p}$, $k = \frac{1}{c} p$. Alors
$\sqrt{\omega^{2} - \omega^{2}}$

$\sqrt{2}$
$v_{\varphi} = \frac{\omega}{k} = \frac{c}{1 - \omega^{2}/\omega^{2}} > c, v_{g} = \frac{d\omega}{dk} = \frac{kc^{2}}{\omega} = c 1 - \frac{\omega_{p}}{\omega^{2}} < c,$
$\surd p$

et l'on vérifie $v_{\varphi} v_{g} = c^{2}$. Commentaire : $v_{\varphi} > c$ ne viole pas la relativité (aucune énergie ni
information ne se propage à $v_{\varphi}$) ; c'est $v_{g} < c$ qui transporte l'énergie et l'information. Quand
$\omega \rightarrow \omega_{p}^{+}$, $v_{g} \rightarrow 0$ (l'onde ne progresse plus). $\square$

**Commentaire du correcteur.** Piège : ne pas s'alarmer de $v_{\varphi} > c$ ; justifier proprement en
distinguant vitesse de phase et vitesse de groupe.

**Question 5.a**

**Stratégie.** Tracer $k(\omega)$ et repérer où $dv_{g}/d\omega$ (courbure) est grande.

$\sqrt{\omega^{2} - \omega^{2}}$
**Rédaction.** $k(\omega) = p/c$ pour $\omega \geq \omega_{p}$ : nulle en $\omega_{p}$, à tangente verticale, puis tendant
vers l'asymptote non dispersive $k \simeq \omega/c$.

$4$
$k(\omega)$
asymptote $k = \omega/c$
$3$

$p$
$\omega$
$/c 2$
$k$

$1$

$0$
$0 0.5 1 1.5 2 2.5 3 3.5 4$
$\omega/\omega_{p}$

Figure 1: Courbe de dispersion du plasma. Forte dispersion près de $\omega_{p}$ (courbure marquée, $v_{g}$ varie
vite), faible dispersion pour $\omega \gg \omega_{p}$ (quasi-linéaire).

Critère : un milieu est d'autant plus dispersif que $v_{g} = d\omega/dk$ dépend de $\omega$, c'est-à-dire que la
courbe $k(\omega)$ s'écarte d'une droite. La dispersion est forte au voisinage de $\omega_{p}$, faible loin de $\omega_{p}$. $\square$

**Commentaire du correcteur.** Piège : énoncer un critère de dispersion (variation de $v_{g}$), pas
seulement dessiner.

**Question 5.b**

**Rédaction.** Un signal réel possède une largeur spectrale $\Delta f$. En milieu dispersif, ses composantes
voyagent à des $v_{g}$ différentes : le paquet d'ondes s'étale temporellement (distorsion), les symboles
successifs se recouvrent (interférence inter-symboles), ce qui dégrade et limite le débit de
transmission. $\square$

**Commentaire du correcteur.** Piège : relier l'étalement à la largeur spectrale du signal.

**Question 5.c**

**Rédaction.** La bande Ku ( $10,7$– $14,5$ GHz) vérifie $f \gg f_{p} \sim 10$ MHz. On a donc $\omega \gg \omega_{p}$ : d'une
part la propagation est assurée (Q3d), d'autre part le milieu est quasi non dispersif ( $v_{\varphi} \simeq v_{g} \simeq c$,
Q5a). La transmission subit peu de distorsion, ce qui autorise un débit élevé. Ce choix garantit un
lien fiable à travers l'ionosphère. $\square$

**Commentaire du correcteur.** Piège : donner deux arguments (propagation possible et faible
dispersion).

## Partie Physique — 2. Points de Lagrange et stabilité

**Question 6.a**

**Stratégie.** On applique le principe fondamental à la Terre en orbite circulaire autour du barycentre
$O$, en identifiant force gravitationnelle et force centripète.

**Rédaction.** Dans $\mathcal{R}_{s}$, $S$ et $T$ décrivent des cercles autour de $O$ à la vitesse angulaire $\Omega$. La Terre,
à la distance $R_{T} = \frac{M_{S}}{M}R$ de $O$, subit l'attraction du Soleil :

$2 2 \surd$
$\frac{GM_{S}M_{T}}{R^{2}} = M_{T} \Omega R_{T} = M_{T} \Omega \frac{M_{S}}{M}R =\Rightarrow \Omega = \frac{GM}{R^{3}} , M = M_{S} + M_{T}.$

$\square$

**Commentaire du correcteur.** Piège : $R_{T}$ est la distance de la Terre au barycentre, mais la
distance d'interaction gravitationnelle est $R = ST$ ; la combinaison redonne bien la troisième loi de
Kepler.

**Question 6.b**

$\surd$
**Rédaction.** $T = \frac{2\pi}{\Omega} = 2\pi \frac{R^{3}}{GM}$. Comme $M_{T} \ll M_{S}$, $M \approx M_{S}$ et $R = 1$ UA : $T$ est la période

de révolution de la Terre autour du Soleil, soit

$T \approx 1$ an $.$

$\square$

**Commentaire du correcteur.** Piège : l'énoncé demande d'éviter tout calcul numérique ; il suffit
de reconnaître l'année.

**Question 7.a**

**Stratégie.** On écrit le PFD dans le référentiel tournant $\mathcal{R}_{\Omega}$ ( $\Omega$ constant), en explicitant forces
d'inertie d'entraînement (centrifuge) et de Coriolis, puis on identifie les seconds membres à des
dérivées partielles d'une fonction $U$.

**Rédaction.** Dans $\mathcal{R}_{\Omega}$ (non galiléen, $\vec{\Omega} = \Omega\vec{e}_{z}$ constant), pour $\vec{r} = x\vec{e}_{x} + y\vec{e}_{y}$ :

$m\vec{a}_{rel} = \vec{F}_{grav} - m\vec{\Omega} \wedge (\vec{\Omega} \wedge \vec{r}) - 2m\vec{\Omega} \wedge \vec{v}_{rel}.$

Avec $-\vec{\Omega} \wedge (\vec{\Omega} \wedge \vec{r}) = \Omega^{2}\vec{r}$ et $-2\vec{\Omega} \wedge \vec{v} = 2\Omega\dot{y}\vec{e}_{x} - 2\Omega\dot{x}\vec{e}_{y}$, la projection donne

$\ddot{x} - 2\Omega\dot{y} = \frac{(F_{grav})_{x}}{m} + \Omega^{2}x, \ddot{y}+ 2\Omega\dot{x} = \frac{(F_{grav})_{y}}{m} + \Omega^{2}y.$

Or $\frac{F\vec_{grav}}{m} = -\vec{\nabla} -\frac{GM_{S}}{r_{S}} - \frac{GM_{T}}{r_{T}}$ et $\Omega^{2}x = \frac{\partial}{\partial x}\bigl(\frac{1}{2}\Omega^{2}r^{2}\bigr)$. En posant
$\bigl( \bigr)$

$U(P) = \frac{GM_{S}}{r_{S}} + \frac{GM_{T}}{r_{T}} + \frac{1}{2}\Omega^{2}r^{2},$

on obtient exactement
$\ddot{x} - 2\Omega\dot{y} = \frac{\partial U}{\partial x}, \ddot{y}+ 2\Omega\dot{x} = \frac{\partial U}{\partial y} .$

$\square$

**Commentaire du correcteur.** Piège : $\Omega$ est constante donc pas de force d'inertie d'Euler ; la
force de Coriolis reste au premier membre (elle ne dérive pas d'un potentiel).

**Question 7.b**

**Rédaction.**
$U(P) = \frac{GM_{S}}{r_{S}} + \frac{GM_{T}}{r_{T}} + \frac{1}{2}\Omega^{2}r^{2} .$

Interprétation : $U$ est un pseudo-potentiel regroupant les potentiels gravitationnels des deux astres
et le potentiel centrifuge $\frac{1}{2}\Omega^{2}r^{2}$. À la force de Coriolis près (qui ne travaille pas), $-mU$ joue le rôle
d'énergie potentielle effective dans $\mathcal{R}_{\Omega}$. $\square$

**Commentaire du correcteur.** Piège : la force de Coriolis n'est pas incluse dans $U$, d'où le terme
« pseudo-potentiel ».

**Question 8.a**

**Stratégie.** On multiplie la première équation par $\dot{x}$, la seconde par $\dot{y}$, on somme : les termes de
Coriolis se compensent et on reconnaît une dérivée totale.

**Rédaction.**
$\dot{x}\ddot{x} + \dot{y}\ddot{y}-\{ 2\Omega\dot{x}\dot{y}\}+\{ 2\Omega\dot{x}\dot{y}\} = \dot{x}\frac{\partial U}{\partial x} + \dot{y}\frac{\partial U}{\partial y} = \frac{dU}{dt}.$

$=0$
Le premier membre vaut $\frac{d}{dt}\bigl(\frac{1}{2}v^{2}\bigr)$, donc $\frac{d}{dt}\bigl(\frac{1}{2}v^{2} - U\bigr) = 0$ : la quantité $2U - v^{2}$ est conservée :

$C_{J} = 2U - v^{2} =$ cste $.$

Interprétation : la force de Coriolis ne travaillant pas, l'« énergie » dans $\mathcal{R}_{\Omega}$ est conservée. On a
$E = \frac{1}{2}mv^{2} -mU = -\frac{1}{2}mC_{J}$ : $C_{J}$ est (à un facteur $-\frac{m}{2}$ près) l'énergie mécanique dans le référentiel
tournant. $\square$

**Commentaire du correcteur.** Piège : bien expliquer pourquoi les termes de Coriolis
disparaissent (produit scalaire nul), ce qui est l'idée centrale.

**Question 8.b**

**Rédaction.** Puisque $v^{2} = 2U-C_{J} \geq 0$, la particule ne peut se trouver que dans les régions vérifiant
$U \geq C_{J}/2$. Les zones d'exclusion sont donc celles où $U < C_{J}/2$ (vitesse imaginaire, impossible). La
frontière $U = C_{J}/2$ est la courbe de vitesse nulle : fixée par les conditions initiales (qui déterminent
$C_{J}$), elle délimite le domaine accessible au mouvement. $\square$

**Commentaire du correcteur.** Piège : c'est l'existence physique de $v^{2} \geq 0$ qui interdit certaines
zones — argument à énoncer clairement.

**Question 9.a**

**Stratégie.** On exprime les unités dérivées et on montre que $\omega$ et $\Gamma$ valent 1.

**Rédaction.** L'unité de vitesse angulaire est $u_{\Omega} = 1/u_{t} = 2\pi/T = \Omega$. Donc $\omega = \Omega/u_{\Omega} = 1$. L'unité
$3 2 3$
de constante de gravitation est $u_{G} = \frac{u_{L}}{u_{M} u^{2}} = \frac{R^{3} \Omega^{2}}{M}$. Or (Q6.a) $\Omega = GM/R$ , d'où $u_{G} = G$ et

$t$
$\Gamma = G/u_{G} = 1$.
$\omega = 1, \Gamma = 1 .$
$\square$

**Commentaire du correcteur.** Piège : identifier correctement $u_{\Omega} = 1/u_{t}$ et $u_{G}$ par analyse
dimensionnelle.

**Question 9.b**

**Rédaction.** $\tau = \frac{t}{u_{t}} = \Omega t$. Comme $\theta = \Omega t$ (Q6, $\theta = \Omega t$) et que $\theta = (\vec{e}_{\xi},\vec{e}_{x})$ est l'angle dont a

tourné le repère synodique depuis $t = 0$, on a

$\tau = \theta .$

$\square$

**Commentaire du correcteur.** Piège : $\tau$ est un temps adimensionné, mais il coïncide
numériquement avec l'angle balayé (car $\omega = 1$).

**Question 10**

**Stratégie.** On cherche les extrema de $\tilde{U}(x\tilde,y\tilde)$ hors de l'axe $Ox$, en tenant compte de la dépendance
de $\rho_{S},\rho_{T}$ en $(x\tilde,y\tilde)$. On place $S$ en $x\tilde = -\mu_{T}$ et $T$ en $x\tilde = \mu_{S}$ (barycentre à l'origine).

$2 2 2 2 2 2 \Bigl( 2 \Bigr) \Bigl( 2 \Bigr)$
**Rédaction.** On a $\rho_{S} = (x\tilde+\mu_{T}) +y\tilde$ , $\rho_{T} = (x\tilde-\mu_{S}) +y\tilde$ . De $\tilde{U} = \mu_{S} \frac{1}{\rho_{S}} + \frac{\rho_{S}}{2} +\mu_{T} \frac{1}{\rho_{T}} + \frac{\rho_{T}}{2} -$

$\frac{1}{2}\mu_{S}\mu_{T}$,
$\frac{\partial U\tilde}{\partial y\tilde} = \mu_{S} \rho_{S} - \frac{1}{\rho^{2}}_{S} \frac{y\tilde}{\rho_{S}} + \mu_{T} \rho_{T} - \frac{1}{\rho^{2}}_{T} \frac{y\tilde}{\rho_{T}}.$
$\Bigl( \Bigr) \Bigl( \Bigr)$

Pour $y\tilde /= 0$, l'annulation simultanée de $\partial_{x\tilde}\tilde{U}$ et $\partial_{y\tilde}\tilde{U}$ est assurée si $\rho_{S} -\rho_{S}^{-2} = 0$ et $\rho_{T} -\rho_{T}^{-2} = 0$, soit

$\rho_{S} = \rho_{T} = 1 .$

Les deux points sont donc à distance $R$ de chaque astre (triangles équilatéraux). En résolvant
$(x\tilde + \mu_{T})^{2} + y\tilde^{2} = 1 = (x\tilde - \mu_{S})^{2} + y\tilde^{2}$ : $x\tilde = \frac{1}{2} - \mu_{T}$ et $y\tilde^{2} = \frac{3}{4}$. Ainsi

$\Bigl( \sqrt{3}\Bigr)$
$L_{4},L_{5} : (\rho_{S},\rho_{T}) = (1,1), (x\tilde,y\tilde) = \frac{1}{2} - \mu_{T}, \pm 2 .$

$\square$

$L_{4}$

$S O T$

$L_{5}$

Figure 2: $L_{4}$ et $L_{5}$ forment des triangles équilatéraux avec $S$ et $T$ ( $\rho_{S} = \rho_{T} = 1$).

**Commentaire du correcteur.** Piège majeur signalé par l'énoncé lui-même : ne pas oublier que
$\rho_{S},\rho_{T}$ dépendent de $(x\tilde,y\tilde)$ lors de la dérivation.

**Question 11**

**Stratégie.** Sur $Ox$ entre $S$ et $T$, on exprime $\rho_{S},\rho_{T}$ en fonction de $x\tilde_{1}$ et on annule $\partial_{x\tilde}\tilde{U}$ (avec
$y\tilde = 0$).

**Rédaction.** $L_{1}$ étant entre $S$ ( $x\tilde = -\mu_{T}$) et $T$ ( $x\tilde = \mu_{S}$) :

$\rho_{S} = x\tilde_{1} + \mu_{T}, \rho_{T} = \mu_{S} - x\tilde_{1},$ d'où $\rho_{S} + \rho_{T} = \mu_{S} + \mu_{T} = 1, \rho_{S} = 1 - \rho_{T}.$

Sur l'axe, $\partial_{x\tilde}\rho_{S} = +1$, $\partial_{x\tilde}\rho_{T} = -1$, donc l'équilibre $\partial_{x\tilde}\tilde{U} = 0$ donne

$\Bigl( \Bigr) \Bigl( \Bigr)$
$\mu_{S} \rho_{S} - \frac{1}{\rho^{2}}_{S} - \mu_{T} \rho_{T} - \frac{1}{\rho^{2}}_{T} = 0.$

$-2 3 2 -2 3$
Avec $\rho_{S} = 1 - \rho_{T}$ : $\rho_{S} - \rho_{S} = \frac{(1 - \rho_{T}) - 1}{(1 - \rho_{T})^{2}} = \frac{-\rho_{T}(3 - 3\rho_{T} + \rho_{T})}{(1 - \rho_{T})^{2}}$ et $\rho_{T} - \rho_{T} = \frac{\rho_{T} - 1}{\rho^{2}} =$

$3 T$
$\frac{-(1 - \rho_{T})}{\rho^{2}}$. En reportant :

$T 2 3$
$\mu_{S} \frac{\rho_{T}(3 - 3\rho_{T} + \rho_{T})}{(1 - \rho_{T})^{2}} = \mu_{T} \frac{1 - \rho_{T}}{\rho^{2}}.$

$T$
En isolant $\mu_{T}/\mu_{S}$ et en notant $3 - 3\rho_{T} + \rho_{T}^{2} = 3\bigl(1 - \rho_{T} + \frac{\rho_{T}}{3}^{2}\bigr)$, on obtient

$2$
$3 1 - \rho + \frac{\rho_{T}}{3}$
$\frac{\mu_{T}}{3\mu_{S}} = \rho_{T} \frac{T}{(1 - \rho_{T})^{2} (1 - \rho^{3} )}$ (équation (5)).

$T$

$\square$

**Commentaire du correcteur.** Piège : factoriser $(1 - \rho_{T})^{3} - 1$ et $\rho_{T}^{3} - 1$ proprement ; c'est là
que se perdent les copies.

**Question 12.a**

**Rédaction.** $\alpha = \frac{\mu_{T}}{3\mu_{S}} = \frac{M_{T}}{3M_{S}} = \frac{6,0 \times 10^{24}}{3 \times 2,0 \times 10^{30}} = 1,0 \times 10^{-6}$. Pour $\rho_{T}$ petit, l'équation (5) se

réduit au terme dominant $\alpha \approx \rho_{T}^{3}$, d'où

$\rho_{T} \approx \alpha^{1/3} = (10^{-6})^{1/3} = 10^{-2} = 0,01 .$

$\square$

**Commentaire du correcteur.** Piège : au premier ordre, tous les facteurs de (5) autres que $\rho_{T}^{3}$
valent $\approx 1$.

**Question 12.b**

**Rédaction.** $r_{T} = \rho_{T} R = 0,01 \times 1,5 \times 10^{11} = 1,5 \times 10^{9}$ m, soit

$r_{T} \approx 1,5 \times 10^{9} m \approx 1,5$ million de km $.$

$\square$

**Commentaire du correcteur.** C'est bien la distance réelle du point $L_{1}$ Soleil–Terre ( $\approx 1,5 \times$
$10^{6}$ km), gage de cohérence.

**Question 13**

**Rédaction.** Sur la figure 2, les courbes de niveau passant par $L_{1},L_{2},L_{3}$ se croisent en ces points
: ce sont des points-cols (points-selle) de $\tilde{U}$. En un col, $\tilde{U}$ est maximale selon une direction et
minimale selon une autre. Comme $E_{p} = -mU$, il existe une direction où $E_{p}$ présente un maximum
: un déplacement dans cette direction est amplifié (force vers l'extérieur). Les points $L_{1},L_{2},L_{3}$ ne
peuvent donc pas être des équilibres stables. $\square$

**Commentaire du correcteur.** Piège : identifier le caractère de col (et non d'extremum) à partir
du croisement des lignes de niveau.

**Question 14**

**Rédaction.** En $L_{4}$, $E_{p}$ est maximale : sans Coriolis, une particule écartée « glisserait » le long
de $E_{p}$ et s'échapperait. Mais dès qu'elle acquiert une vitesse $\vec{v}$, la force de Coriolis $-2m\vec{\Omega} \wedge \vec{v}$,
perpendiculaire à $\vec{v}$, incurve la trajectoire. Elle transforme la fuite en une giration autour de $L_{4}$ :
la particule reste piégée dans une orbite bornée (épicycloïdale). C'est cette déviation systématique
qui assure la stabilité dynamique de $L_{4}$ et $L_{5}$. $\square$

**Commentaire du correcteur.** Piège : insister sur le caractère perpendiculaire de la force de
Coriolis (elle ne travaille pas mais courbe la trajectoire).

**Question 15**

**Stratégie.** On développe $\partial_{X}\tilde{U},\partial_{Y} \tilde{U}$ à l'ordre 1 (les dérivées premières s'annulent au point
d'équilibre) et on met (7) sous forme d'état.

**Rédaction.** Au voisinage de $L_{i}$, $\frac{\partial U\tilde}{\partial X} = U_{xx}X + U_{xy}Y$ et $\frac{\partial U\tilde}{\partial Y} = U_{xy}X + U_{yy}Y$ . Les équations (7)

s'écrivent
$X^{\prime\prime} = U_{xx}X + U_{xy}Y + 2Y^{\prime}, Y^{\prime\prime} = U_{xy}X + U_{yy}Y - 2X^{\prime}.$

Avec le vecteur d'état $(X,Y,X^{\prime},Y^{\prime})^{T}$ :

$\left(X^{\prime}\right) \left( 0 0 1 0\right)\left(X \right)$
$Y^{\prime} 0 0 0 1 Y$
$\left(X\prime\prime\right) = \left(U_{xx} U_{xy} 0 2\right)\left(X\prime\right).$

$Y^{\prime\prime} \{ U_{xy} U_{y}\}_{y}\{ -2 0 \} Y^{\prime}$

$\mathbf{A}$

$\square$

**Commentaire du correcteur.** Piège : bien placer les termes de Coriolis ( $+2$ et $-2$) et se souvenir
que les dérivées premières de $\tilde{U}$ sont nulles à l'équilibre.

**Question 16.a**

**Stratégie.** On pose $\Lambda = \lambda^{2}$ dans (10) et on impose que les $\lambda$ soient imaginaires purs (oscillations
bornées).

$\sqrt{1 - 27\mu_{T}(1 - \mu_{T})}$
**Rédaction.** L'équation $\Lambda^{2} +\Lambda+ \frac{27}{4}\mu_{T}(1-\mu_{T}) = 0$ a pour racines $\Lambda = \frac{-1 \pm}{2}$.

$\sqrt{\vert\Lambda\vert}$
La stabilité exige $\lambda = \pm i$ imaginaire pur, donc $\Lambda$ réel négatif. Comme la somme des $\Lambda$ vaut
$-1 < 0$ et leur produit $\frac{27}{4}\mu_{T}(1 - \mu_{T}) > 0$, les deux racines sont négatives dès qu'elles sont réelles,
c'est-à-dire dès que le discriminant est positif :

$\sqrt{23/27}$
$27\mu_{T}(1 - \mu_{T}) \leq 1 \Leftarrow\Rightarrow \mu_{T} \leq \frac{1 -}{2} \approx 0,0385.$

$\square$

**Commentaire du correcteur.** Piège : ne pas oublier de vérifier que les deux $\Lambda$ sont bien négatifs
(via somme et produit), condition d'oscillations non divergentes.

**Question 16.b**

**Rédaction.** $\mu_{T} = \frac{M_{T}}{M_{S} + M_{T}} \approx \frac{M_{T}}{M_{S}} = \frac{6,0 \times 10^{24}}{2,0 \times 10^{30}} = 3,0 \times 10^{-6} \ll 0,0385$. La condition de

stabilité est très largement satisfaite : $L_{4}$ et $L_{5}$ sont dynamiquement stables pour le système Soleil–
Terre. $\square$

**Commentaire du correcteur.** Ce résultat est cohérent avec la découverte de « troyens »
terrestres en $L_{4}/L_{5}$, évoquée par l'énoncé.

**Question 17**

**Stratégie.** On calcule les deux $\Lambda$ (donc $\vert\lambda\vert$) pour $\mu_{T} \ll 1$, puis on convertit les pulsations
adimensionnées en périodes réelles via $T_{réel} = T_{an}/\omega_{adim}$ (car $\tau = \Omega t$).

$-_{6} -_{5} \sqrt{1 - 8,1 \times 10^{-5}} -_{5}$
**Rédaction.** Avec $27\mu_{T}(1-\mu_{T}) \approx 27\times3,0\times10 = 8,1\times10$ et $\approx 1-4,1\times10$
:
$\Lambda_{+} = \frac{-1 + (1 - 4,1 \times 10^{-5})}{2} \approx -2,0 \times 10^{-5}, \Lambda_{-} = \frac{-1 - (1 - 4,1 \times 10^{-5})}{2} \approx -1.$

$\sqrt{\vert\Lambda_{-}\vert} \sqrt{\vert\Lambda_{+}\vert} -_{3}$
Les pulsations adimensionnées sont $\omega_{1} = \approx 1$ (mode rapide) et $\omega_{2} = \approx 4,5 \times 10$
(mode lent). Comme $\tau = \Omega t$, une pulsation adimensionnée $\omega_{adim}$ correspond à une période réelle
$T = T_{an}/\omega_{adim}$ ( $T_{an} \approx 1$ an) :

$T_{1} = \frac{1 an}{1} \approx 1$ an $, T_{2} = \frac{1 an}{4,5 \times 10^{-3}} \approx 2,2 \times 10^{2}$ ans $.$

Le mouvement combine une libration rapide de période $\approx 1$ an et une dérive lente de période
$\approx 220$ ans ( $T_{2} > T_{1}$). $\square$

**Commentaire du correcteur.** Piège : la conversion temps adimensionné $\rightarrow$ temps réel ( $\times u_{t} =$
$1/\Omega$) est l'étape décisive ; oublier le facteur $\Omega$ fait perdre le sens physique.

## Partie Sciences de l'Ingénieur — 2. Déploiement des panneaux
## solaires

**Question 18**

**Stratégie.** On recense solides et liaisons d'après l'énoncé : les charnières « permettant les 3
rotations de l'espace » sont des liaisons rotule (sphériques).

**Rédaction.** Solides : satellite $0$, arbre $1$, bras $2$, panneaux $3,4,5$. Liaisons :

• $0$– $1$ : pivot d'axe $(O_{1},\vec{x}_{1})$ ;

• $1$– $2$ : pivot d'axe $(O_{2},\vec{z}_{2})$ (charnière principale) ;

• $2$– $3$ : deux rotules ( $J_{3}$, $I_{3}$) ; $3$– $4$ : deux rotules ( $J_{4}$, $I_{4}$) ; $4$– $5$ : deux rotules ( $J_{5}$, $I_{5}$).

pivot $\vec{x}1$ pivot $\vec{z}_{2}$ 2 rotules 2 rotules 2 rotules

0 1 2 3 4 5

Figure 3: Graphe de liaisons du système de panneaux solaires.

$\square$

**Commentaire du correcteur.** Piège : traduire « les 3 rotations de l'espace » par une rotule, et
non par un pivot.

**Question 19**

**Rédaction.** Schéma cinématique en configuration déployée : une chaîne ouverte partant du bâti
$0$.

$0 O$
$\frac{1 1}{O}\frac{2}{2 O}\frac{3}{3 O}\frac{4}{4 O}\frac{5}{5}$

Figure 4: Schéma cinématique (déployé) : pivot $\vec{x}_{1}$ en $O_{1}$, pivot $\vec{z}_{2}$ en $O_{2}$, puis liaisons pivot
équivalentes d'axes $(J_{i}I_{i})$ en $O_{3},O_{4},O_{5}$ (parallèles à $\vec{z}_{2}$ en configuration de déploiement).

$\square$

**Commentaire du correcteur.** Piège : deux rotules $(J_{i},I_{i})$ montées en parallèle entre les mêmes
deux solides ne sont pas équivalentes à une rotule, mais à une liaison pivot d'axe $(J_{i}I_{i})$ — le seul
mouvement relatif restant est la rotation autour de la droite joignant les deux centres. C'est ce que
dit l'énoncé en 2.2 (« le panneau $3$ est en liaison pivot d'axe $(O_{3},\vec{z}_{0})$ par rapport au bras $2$ »), et c'est
ce qui autorise le paramétrage par le seul angle $\alpha_{3}$. Le montage réel à deux rotules est hyperstatique
de degré $1$ vis-à-vis de cette liaison équivalente. Le graphe de liaisons de la Q18 (deux rotules par
étage) reste, lui, correct.

**Question 20**

**Rédaction.** $\mathcal{R}_{0}$ est lié au satellite, en orbite : il est accéléré (translation curviligne + très lente
rotation orbitale, $\Omega_{orb} \sim 2 \times 10^{-7}$ rad $\cdot s^{-1}$), donc non galiléen. Cependant, sur la durée du
déploiement ( $\leq 8$ s) et à l'échelle du mécanisme (quelques mètres), les forces d'inertie d'entraînement
et de Coriolis associées à ce mouvement orbital sont totalement négligeables devant les couples des
ressorts. On peut donc assimiler $\mathcal{R}_{0}$ à un référentiel galiléen. $\square$

**Commentaire du correcteur.** Piège : justifier quantitativement (durée courte, $\Omega_{orb}$ minuscule),
pas seulement affirmer.

**Question 21**

**Stratégie.** Panneau $3$ = plaque rectangulaire homogène de côtés $L$ (selon $\vec{x}_{3}$), $e$ (selon $\vec{y}_{3}$), $l$ (selon
$\vec{z}_{3}$). On applique les formules du parallélépipède.

**Rédaction.** Les axes $(\vec{x}_{3},\vec{y}_{3},\vec{z}_{3})$ sont axes de symétrie : les produits d'inertie sont nuls. Pour un
parallélépipède homogène de masse $m_{3}$ et de dimensions $(a,b,c) = (L,e,l)$ :

$A_{3} = \frac{m_{3}}{12}(e^{2} + l^{2}), B_{3} = \frac{m_{3}}{12}(L^{2} + l^{2}), C_{3} = \frac{m_{3}}{12}(L^{2} + e^{2}) .$

$\square$

**Commentaire du correcteur.** Piège : associer chaque moment à la somme des carrés des deux
dimensions perpendiculaires à l'axe considéré.

**Question 22**

**Stratégie.** Liaisons pivot parfaites d'axe $\vec{z}_{0}$ : le moment axial transmissible est nul, seul le ressort
fournit un couple selon $\vec{z}_{0}$. On écrit les torseurs au point de la liaison.

**Rédaction.** Dans le problème plan, $\vec{z}_{0} = \vec{z}_{2} = \vec{z}_{3}$. La pivot en $O_{2}$ transmet une résultante $\vec{R}_{0\rightarrow2}$
et un moment sans composante axiale ; seul le ressort ajoute $-K_{2}\alpha_{2}\vec{z}_{0}$. Au point $O_{2}$ :

$\Bigl\{ \Bigr\}$
$\vec{R}_{0\rightarrow2}$
$\{\mathcal{T}_{0\rightarrow2}\} = .$
$-K_{2} \alpha_{2} \vec{z}_{2} O_{2}$

De même, au point $O_{3}$ :
$\Bigl\{ \Bigr\}$
$\vec{R}_{2\rightarrow3}$
$\{\mathcal{T}_{2\rightarrow3}\} = .$
$-K_{3} \alpha_{3} \vec{z}_{2} O_{3}$

(La résultante de pivot reste inconnue ; elle sera éliminée par un choix judicieux de point/système
au théorème du moment dynamique.) $\square$

**Commentaire du correcteur.** Piège : pivot parfaite $\Rightarrow$ moment axial nul, d'où le seul terme
$-K\alpha\vec{z}_{0}$ selon l'axe.

**Question 23**

**Stratégie.** $O_{2}$ fixe dans $\mathcal{R}_{0}$. On compose les rotations : $\vec{\Omega}_{2/0} = \dot{\alpha}_{2}\vec{z}_{0}$, $\vec{\Omega}_{3/0} = (\dot{\alpha}_{2} + \dot{\alpha}_{3})\vec{z}_{0}$.

**Rédaction.**
$---\rightarrow$
$\vec{V}_{2,0}(G_{2}) = \vec{\Omega}_{2/0} \wedge O_{2}G_{2} = \dot{\alpha}_{2}\vec{z}_{0} \wedge \frac{L}{4}\vec{x}_{2} = \frac{L}{4}\dot{\alpha}_{2} \vec{y}_{2} .$

Pour $G_{3}$, $\vec{V}_{3,0}(O_{3} \in 2) = \dot{\alpha}_{2}\vec{z}_{0} \wedge \frac{L}{2}\vec{x}_{2} = \frac{L}{2}\dot{\alpha}_{2}\vec{y}_{2}$, puis

$---\rightarrow$
$\vec{V}_{3,0}(G_{3}) = \vec{V}_{3,0}(O_{3}) + \vec{\Omega}_{3/0} \wedge O_{3}G_{3} = \frac{L}{2}\dot{\alpha}_{2} \vec{y}_{2} + \frac{L}{2}(\dot{\alpha}_{2} + \dot{\alpha}_{3})\vec{y}_{3} .$

$\square$

**Commentaire du correcteur.** Piège : continuité de la vitesse au passage de la charnière $O_{3}$
(point commun aux solides $2$ et $3$).

**Question 24**

**Stratégie.** On dérive dans $\mathcal{R}_{0}$ en tenant compte de $\frac{d\vec y_{2}}{dt} = -\dot{\alpha}_{2}\vec{x}_{2}$ et $\frac{d\vec y_{3}}{dt} = -(\dot{\alpha}_{2} + \dot{\alpha}_{3})\vec{x}_{3}$.

**Rédaction.**
$\vec{a}_{2,0}(G_{2}) = -\frac{L}{4}\dot{\alpha}_{2}^{2} \vec{x}_{2} + \frac{L}{4}\ddot{\alpha}_{2} \vec{y}_{2} .$

$\vec{a} (G ) = -\frac{L}{2}\dot{\alpha}^{2} \vec{x} + \frac{L}{2}\ddot{\alpha} \vec{y} - \frac{L}{2}(\dot{\alpha} + \dot{\alpha} )^{2} \vec{x} + \frac{L}{2}(\ddot{\alpha} + \ddot{\alpha} )\vec{y} .$
$\frac{3,0 3 2 2 2 2 2 3 3 2 3 3}{via \vec x = cos\alpha \vec x + sin\alpha \vec y , \vec y = -sin\alpha \vec x + cos\alpha \vec y .}$

Projeté dans $\mathcal{R}_{2} 3 3 2 3 2 3 3 2 3 2 \square$

**Commentaire du correcteur.** Piège : les termes centripètes ($-\dot{\alpha}^{2}$) sur $\vec{x}$ et tangentiels ( $\ddot{\alpha}$) sur
$\vec{y}$ ; ne pas oublier la contribution de $O_{3}$ dans $\vec{a}(G_{3})$.

**Question 25**

**Stratégie.** Résultante dynamique $= m_{i}\vec{a}(G_{i})$ ; moment dynamique axial autour de $\vec{z}_{0}$ via le
moment d'inertie et le transport.

**Rédaction. Bras 2**, torseur dynamique en $O_{2}$ ( $O_{2}$ fixe) :

$\Bigl\{ \Bigl( 2 \Bigr) \Bigr\}$
$m_{2} - \frac{L}{4}\dot{\alpha}_{2}\vec{x}_{2} + \frac{L}{4}\ddot{\alpha}_{2}\vec{y}_{2}$
$\{\mathcal{D}_{2/0}\}_{O2} = .$
$\bigl(C_{2} + m_{2}\frac{L^{2}}{16}\bigr)\ddot{\alpha}_{2} \vec{z}_{0}$

**Panneau 3**, torseur dynamique en $O_{3}$ : la résultante est $m_{3}\vec{a}_{3,0}(G_{3})$ et le moment dynamique axial,
$---\rightarrow$
obtenu par $\vec{\delta}_{O3} = \vec{\delta}_{G3} + O_{3}G_{3} \wedge m_{3}\vec{a}(G_{3})$, vaut

$2\Bigl[ 2 \Bigr]$
$\vec{\delta}_{O3,3/0} \cdot \vec{z}_{0} = C_{3}(\ddot{\alpha}_{2} + \ddot{\alpha}_{3}) + \frac{m_{3}L}{4} (\ddot{\alpha}_{2} + \ddot{\alpha}_{3}) + \ddot{\alpha}_{2} cos\alpha_{3} + \dot{\alpha}_{2} sin\alpha_{3} .$

$\square$

**Commentaire du correcteur.** Piège : $O_{3}$ n'étant ni fixe ni centre de masse, appliquer la formule
$-\rightarrow$
de transport du moment dynamique $\vec{\delta}_{A} = \vec{\delta}_{G} + AG \wedge m\vec{a}_{G}$.

**Question 26**

**Stratégie.** Deux théorèmes du moment dynamique projetés sur $\vec{z}_{0}$. Sur $\{3\}$ en $O_{3}$ d'abord : la
réaction de la pivot $O_{3}$ y a un moment nul. Sur le seul solide $2$ en $O_{2}$ ensuite : la réaction de la
pivot $O_{2}$ y a un moment nul, et l'action de $3$ sur $2$ est connue par le principe des actions réciproques
appliqué au bilan de $3$. On n'isole surtout pas l'ensemble $\{2 \cup 3\}$ : le ressort $K_{3}$ y deviendrait
intérieur, alors que la forme (54) demandée contient précisément un terme $-E\alpha_{3}$ qui n'est autre que
son moment.

**Rédaction.** Notons $\theta_{2} = \alpha_{2}$ et $\theta_{3} = \alpha_{2} + \alpha_{3}$ les angles absolus du bras $2$ et du panneau $3$,
$---\rightarrow ---\rightarrow$
$\vec{u}(\theta) = cos\theta \vec{x}_{0} + sin\theta \vec{y}_{0}$ et $\vec{v}(\theta) = d\vec{u}/d\theta$. On a $O_{2}O_{3} = \frac{L}{2}\vec{u}(\theta_{2})$ et $O_{3}G_{3} = \frac{L}{2}\vec{u}(\theta_{3})$, d'où

$\vec{a}(G_{3}) = \frac{L}{2} \ddot{\theta_{2}}\vec{v}(\theta_{2}) - \dot{\theta}_{2} \vec{u}(\theta_{2}) + \frac{L}{2} \ddot{\theta_{3}}\vec{v}(\theta_{3}) - \dot{\theta}_{3} \vec{u}(\theta_{3}) .$
$\Bigl[ 2 \Bigr] \Bigl[ 2 \Bigr]$

Les deux seuls produits mixtes utiles sont

$\bigl(\vec{u}(\theta) \wedge \vec{v}(\varphi)\bigr)\cdot\vec{z}_{0} = cos(\varphi - \theta), \bigl(\vec{u}(\theta) \wedge \vec{u}(\varphi)\bigr)\cdot\vec{z}_{0} = sin(\varphi - \theta).$

$\bigl(---\rightarrow \bigr)$
Système $\{3\}$, moment en $O_{3}$. Avec $\vec{\delta}_{O3,3/0}\cdot\vec{z}_{0} = C_{3}\ddot{\theta_{3}} + O_{3}G_{3} \wedge m_{3}\vec{a}(G_{3}) \cdot\vec{z}_{0}$ et $\theta_{3} - \theta_{2} = \alpha_{3}$ :

$\bigl(---\rightarrow \bigr) 2\Bigl[ 2 \Bigr]$
$O_{3}G_{3} \wedge m_{3}\vec{a}(G_{3}) \cdot\vec{z}_{0} = \frac{m_{3}L}{4} \ddot{\theta_{2}} cos\alpha_{3} + \dot{\theta}_{2} sin\alpha_{3} + \ddot{\theta_{3}} .$

Le seul moment axial extérieur étant celui du ressort, $-K_{3}\alpha_{3}$, il vient

$\Bigl(C_{3} + \frac{m3L^{2}}{4}\Bigr)(\ddot{\alpha}_{2} + \ddot{\alpha}_{3}) + \frac{m_{3}L}{4}^{2}\bigl(\ddot{\alpha}_{2} cos\alpha_{3} + \dot{\alpha}_{2}^{2} sin\alpha_{3}\bigr) + K_{3}\alpha_{3} = 0.$ ( $E_{2}$)

Système $\{2\}$ seul, moment en $O_{2}$. Le solide $3$ n'étant soumis qu'à l'action de $2$, le principe
fondamental appliqué à $3$ donne $\vec{R}_{2\rightarrow3} = m_{3}\vec{a}(G_{3})$, donc $\vec{R}_{3\rightarrow2} = -m_{3}\vec{a}(G_{3})$, appliquée en $O_{3}$. Les
moments axiaux extérieurs sur $2$ sont alors : $-K_{2}\alpha_{2}$ (ressort de la charnière principale), $+K_{3}\alpha_{3}$
$\bigl(---\rightarrow \bigr)$
(réaction du ressort de la charnière active, qui exerce $-K_{3}\alpha_{3}$ sur $3$), et $O_{2}O_{3} \wedge (-m_{3}\vec{a}(G_{3})) \cdot\vec{z}_{0}$.
Avec $\vec{\delta}_{O2,2/0}\cdot\vec{z}_{0} = \bigl(C_{2} + \frac{m2L^{2}}{16}\bigr)\ddot{\alpha}_{2}$ :

$\Bigl( 2\Bigr) \bigl(---\rightarrow \bigr)$
$C_{2} + \frac{m_{2}L}{16} \ddot{\alpha}_{2} + O_{2}O_{3} \wedge m_{3}\vec{a}(G_{3}) \cdot\vec{z}_{0} + K_{2}\alpha_{2} - K_{3}\alpha_{3} = 0.$ ( $E_{1}$)

$\square$

**Commentaire du correcteur.** Piège central : choisir un système et un point qui éliminent les
inconnues de liaison. Isoler $\{2 \cup 3\}$ élimine bien la liaison en $O_{3}$, mais rend le ressort $K_{3}$ intérieur
: on perd le terme $-E\alpha_{3}$ de la forme imposée. Isoler $2$ seul le conserve, au prix du transport de
$-m_{3}\vec{a}(G_{3})$ — que le rapport 2025 demande justement d'écrire en toutes lettres (« le produit vectoriel
[...] est surprenamment mal maîtrisé »).

**Question 27**

**Stratégie.** Développer le produit vectoriel de ( $E_{1}$), puis identifier terme à terme avec le gabarit
(54).

**Rédaction.** L'équation ( $E_{2}$) est déjà de la forme voulue :

$F \ddot{\alpha}_{3} + G(\alpha_{3})\ddot{\alpha}_{2} + H(\alpha_{3})\dot{\alpha}_{2}^{2} + K_{3}\alpha_{3} = 0$

avec

$2 2 2$
$F = C_{3} + \frac{m_{3}L}{4}, G(\alpha_{3}) = C_{3} + \frac{m_{3}L}{4}\bigl(1 + cos\alpha_{3}\bigr), H(\alpha_{3}) = \frac{m_{3}L}{4} sin\alpha_{3}.$

$---\rightarrow$
Pour ( $E_{1}$), on développe le produit vectoriel avec $O_{2}O_{3} = \frac{L}{2}\vec{u}(\theta_{2})$ :

$\bigl(---\rightarrow \bigr) 2\Bigl[ 2 2 \Bigr]$
$O_{2}O_{3} \wedge m_{3}\vec{a}(G_{3}) \cdot\vec{z}_{0} = \frac{m_{3}L}{4} \ddot{\theta_{2}}\{ cos0 \}-\{\dot{\theta}_{2} sin0\}+\ddot{\theta_{3}}\{ cos\alpha_{3} \}-\{\dot{\theta}_{3} sin\alpha\}_{3} ,$

terme $\theta2$ terme $\theta3$

c'est-à-dire, en revenant aux angles relatifs ( $\theta_{2} = \alpha_{2}$, $\theta_{3} = \alpha_{2} + \alpha_{3}$),

$\bigl(---\rightarrow \bigr) 2\Bigl[ 2 \Bigr]$
$O_{2}O_{3} \wedge m_{3}\vec{a}(G_{3}) \cdot\vec{z}_{0} = \frac{m_{3}L}{4} \ddot{\alpha}_{2} + (\ddot{\alpha}_{2} + \ddot{\alpha}_{3})cos\alpha_{3} - (\dot{\alpha}_{2} + \dot{\alpha}_{3}) sin\alpha_{3} .$

Le terme quadratique est donc unique et porte bien la combinaison $(\dot{\alpha}_{2} + \dot{\alpha}_{3})^{2}$ du gabarit — il n'y
a rien à « regrouper ». En reportant dans ( $E_{1}$) :

$A(\alpha_{3})\ddot{\alpha}_{2} + B(\alpha_{3})\ddot{\alpha}_{3} - C(\alpha_{3})(\dot{\alpha}_{2} + \dot{\alpha}_{3})^{2} + K_{2}\alpha_{2} - E \alpha_{3} = 0$

avec, par identification,

$2 2 2$
$A(\alpha_{3}) = C_{2} + \frac{m_{2}L}{16} + \frac{m_{3}L}{4}\bigl(1 + cos\alpha_{3}\bigr), B(\alpha_{3}) = \frac{m_{3}L}{4} cos\alpha_{3},$

$2$
$C(\alpha_{3}) = \frac{m_{3}L}{4} sin\alpha_{3}, E = K_{3} .$

Tous s'expriment en fonction des seules données $L,m_{2},m_{3},C_{2},C_{3},K_{3}$. $\square$

**Commentaire du correcteur.** Le terme $-E\alpha_{3}$ est la signature de l'isolement correct : il
n'apparaît que si l'on isole $2$ seul, car c'est le moment que le ressort de la charnière active exerce en
réaction sur le bras. Un candidat qui isole $\{2 \cup 3\}$ obtient une équation juste, mais pas celle qu'on
lui demande — et ne peut identifier $E$.

## Partie SI — 2.3 Validation et 3. Orientation

**Question 28**

**Rédaction.** Non : les équations ont été établies pour des liaisons libres avec ressorts. Or un
mécanisme bloque chaque pivot dès que l'angle atteint $0$. Sur la figure 6, $\alpha_{2}$ atteint $0$ vers $t \approx 6,75$ s
puis reste nul (bras verrouillé) ; $\alpha_{3}$ continue seul jusqu'à $\approx 8$ s. Il a donc fallu résoudre le modèle par
morceaux : tant qu'aucune butée n'est atteinte, système complet ; après verrouillage de la charnière
principale, on impose $\alpha_{2} = \dot{\alpha}_{2} = \ddot{\alpha}_{2} = 0$ et on n'intègre plus que l'équation en $\alpha_{3}$. $\square$

**Commentaire du correcteur.** Piège : identifier le changement de modèle au verrouillage
(contrainte cinématique nouvelle).

**Question 29**

**Rédaction.** Critère de durée : le déploiement (dernier angle $\alpha_{3} \rightarrow 0$) s'achève vers $t \approx 7,7$ s.
Attention à la lecture : c'est l'axe de la figure 6 qui s'arrête à $8$ s, pas la courbe — $\alpha_{2}$ s'annule dès
$t \approx 6,7$ s (les $6,75$ s citées par l'énoncé en Q30), puis $\alpha_{3}$ seul termine. Le critère $\leq 8$ s est donc
respecté avec une marge d'environ $4\%$, et non « à la limite ». Critère d'encombrement : sur la figure
7, l'ordonnée extrémale de $M_{3}$ atteint environ $-0,93$ m, donc $\vert y\vert_{max} \approx 0,93$ m $< 1,0$ m : critère
respecté. Les deux exigences du cahier des charges sont donc satisfaites. $\square$

**Commentaire du correcteur.** Piège : lire l'encombrement sur $M_{3}$ (point le plus éloigné) et non
$O_{3}$.

**Question 30**

**Rédaction.** À $t \approx 6,75$ s, la charnière principale ( $\alpha_{2} = 0$) atteint sa butée : c'est un choc
(impact/verrouillage brutal), source de vibrations et d'efforts transitoires. Pour l'atténuer, on ajoute
un amortisseur (élément dissipatif) dans les charnières. Cet amortisseur ralentit la rotation en fin
de course : il pourrait allonger la durée de déploiement et risquer de dépasser la limite de 8 s —
donc oui, il peut impacter le respect du cahier des charges. $\square$

**Commentaire du correcteur.** Piège : nommer précisément le composant (amortisseur) et
discuter son effet sur la durée (couplage aux deux critères).

**Question 31**

**Rédaction.** La chaîne directe et les retours se complètent ainsi :

$U U_{m} \Omega_{m} \Omega_{r}$
$\Theta_{c} + K_{G} + Hv(p) K_{a} \frac{K_{m}}{1 + \tau_{m}p} \frac{1}{18} \frac{1}{p} \Theta_{r}$

$- -$

$K_{C}$

Figure 5: Schéma de commande complété : boucle interne de vitesse (retour $K_{C}$) et boucle externe
de position (retour capteur unitaire).

$\square$

**Commentaire du correcteur.** Piège : placer $1/p$ (intégrateur position) après le réducteur et le
retour de vitesse à l'intérieur de la boucle.

**Question 32**

**Stratégie.** Réduction de la boucle interne (retour tachymétrique $K_{C}$) avec $H_{v} = K_{v}$.

**Rédaction.** Chaîne directe interne : $K_{v}K_{a}\frac{K_{m}}{1 + \tau_{m}p}$, retour $K_{C}$. Donc

$K_{v}K_{a}\frac{K_{m}}{1 + \tau_{m}p}$
$H_{1}(p) = \frac{\Omega_{m}}{U} = = \frac{K_{v}K_{a}K_{m}}{1 + K_{C}K_{v}K_{a}K_{m} + \tau_{m}p}.$
$1 + K_{C}K_{v}K_{a}\frac{K_{m}}{1 + \tau_{m}p}$

D'où la forme du premier ordre $H_{1}(p) = \frac{K_{1}}{1 + \tau_{1}p}$ avec

$K_{1} = \frac{K_{v}K_{a}K_{m}}{1 + K_{C}K_{v}K_{a}K_{m}}, \tau_{1} = \frac{\tau_{m}}{1 + K_{C}K_{v}K_{a}K_{m}} .$

$\square$

**Commentaire du correcteur.** Piège : la contre-réaction réduit la constante de temps ( $\tau_{1} < \tau_{m}$),
effet classique du bouclage.

**Question 33**

**Stratégie.** Erreur statique en vitesse pour un échelon $U_{0}$, comparée à la vitesse cible $U_{0}/K_{C}$.

**Rédaction.** En régime permanent $\Omega_{m}(\infty) = K_{1}U_{0}$. La vitesse cible est $U_{0}/K_{C}$ (valeur pour
laquelle $K_{C}\Omega_{m} = U_{0}$). L'erreur relative :

$\frac{U_{0}}{K_{C}} - K_{1}U_{0}$
$= 1 - K_{C}K_{1} = \frac{1}{1 + K_{C}K_{v}K_{a}K_{m}}.$
$\frac{U_{0}}{K_{C}}$

La contrainte $< 5\%$ impose $1+K_{C}K_{v}K_{a}K_{m} > 20$, soit $K_{C}K_{v}K_{a}K_{m} > 19$. Avec $K_{C} = 1$, $K_{a} = 1,3$,
$K_{m} = 1,8$ :
$K_{v} > \frac{19}{1 \times 1,3 \times 1,8} = \frac{19}{2,34} \approx 8,1 =\Rightarrow K_{v} \gtrsim 8,2 .$

$\square$

**Commentaire du correcteur.** Piège : bien rapporter l'erreur à la vitesse cible $U_{0}/K_{C}$ ; un gain
élevé réduit l'erreur statique d'un premier ordre bouclé.

**Question 34**

**Rédaction.** On insère $C(p)$ dans la boucle de position, juste après le comparateur de position et
le gain $K_{G}$, en amont de la boucle de vitesse :

$\Theta_{c} \rightarrow \bigl[\Sigma\bigr] \rightarrow K_{G} \rightarrow C(p) \rightarrow$ (boucle de vitesse $H_{1}) \rightarrow \frac{1}{18} \rightarrow \frac{1}{p} \rightarrow \Theta_{r},$

retour de position unitaire. $\square$

**Commentaire du correcteur.** Piège : $C(p)$ agit sur l'erreur de position, donc en tête de la boucle
externe.

**Question 35**

**Stratégie.** $C(p) = K_{p}$ ; on assemble la FTBO en cascade.

**Rédaction.** Avec $N = 18$,

FTBO $(p) = K_{G} K_{p} H_{1}(p) \frac{1}{N} \frac{1}{p} = \frac{K_{G}K_{p}K_{1}}{N} \cdot \frac{1}{p(1 + \tau_{1}p)}.$

Le dénominateur $p(1 + \tau_{1}p)$ est de degré 2 : ordre 2. Il contient un intégrateur $1/p$ : classe 1. $\square$

**Commentaire du correcteur.** Piège : l'intégrateur $1/p$ (position à partir de la vitesse) fixe la
classe à 1.

**Question 36**

**Rédaction.** Système de classe 1 : l'erreur statique pour une consigne en échelon de position est
nulle (l'intégrateur en boucle ouverte annule l'écart de position en régime permanent). $\square$

**Commentaire du correcteur.** Piège : relier directement classe $\geq 1 \Rightarrow$ erreur de position nulle.

**Question 37**

**Rédaction.** Pour une consigne en rampe, un système de classe 1 présente une erreur de traînage
constante non nulle (finie). Pour l'annuler, il faut passer en classe 2 : ajouter une action intégrale,
c'est-à-dire un correcteur à intégrateur de type PI (ou PID), qui apporte un second pôle en $p = 0$. $\square$

**Commentaire du correcteur.** Piège : identifier qu'une rampe nécessite la classe 2, donc un
correcteur intégral supplémentaire (PI).

$\star \star \star$
