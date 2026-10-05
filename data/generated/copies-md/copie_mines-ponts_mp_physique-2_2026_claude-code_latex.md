# Copie corrigée — Deuxième épreuve de physique

Concours commun Mines-Ponts, session 2026 — filière MP
De la physique avec les galaxies

**Avertissement.** Ce document a été rédigé à partir du seul énoncé et des programmes officiels de
physique MPSI et MP (millésime 2021), sans aucune source d'évaluation officielle de la session 2026.
Les blocs « Commentaire du correcteur » n'engagent donc que leur auteur : ce sont des observations
personnelles sur les pièges intrinsèques de chaque question, tels qu'ils ressortent de la structure du
sujet et du périmètre du programme, et non les attentes officielles du concours. Aucune statistique
et aucune citation ne sont attribuées à qui que ce soit.

**Thème et fil directeur.** Le sujet fait de la galaxie un objet de physique générale, et l'aborde par
deux bouts strictement indépendants. La partie **I** est une partie d'optique : elle part du télescope
unique (optique géométrique, résolution du capteur, limite de diffraction), puis montre que deux
télescopes séparés d'une base $b_{0}$ se comportent comme un dispositif de trous d'Young dont l'interfrange et surtout le contraste portent l'information sur la taille angulaire de la source — c'est le
principe de l'interférométrie astronomique, celui de l'Event Horizon Telescope. La partie **II** est une
partie de mécanique et d'analyse vectorielle : théorème de Gauss gravitationnel appliqué à un bulbe
sphérique, courbe de rotation $v_{0}(r)$, contradiction avec l'observation, postulat d'un halo de matière
noire dont on déduit la masse volumique par $div\vec{g}$, puis une équation différentielle non linéaire sur
la masse stellaire d'une galaxie, lue sur un graphe log-log.
Le fil directeur est le même d'un bout à l'autre : une observation ne se lit jamais directement.
On ne mesure pas la taille d'une galaxie, on mesure la disparition d'un contraste ; on ne pèse pas
la matière noire, on mesure une vitesse constante ; on ne suit pas la croissance d'une galaxie, on lit
une pente sur un nuage de points.

**Carte stratégique (structure du sujet).** 22 questions, réparties très inégalement :
• La **Q1** (posée dans le préambule de la partie I, avant la sous-partie I.A) est une question de cours
isolée : une ligne suffit.
• **I.A (Q2 à Q4)** et **II.A (Q14 à Q18)** sont les deux blocs les plus sûrs : optique géométrique
de première année d'un côté, théorème de Gauss et mouvement circulaire de l'autre. Ils sont
indépendants l'un de l'autre et se traitent en premier.
• **I.B.1 (Q5, Q6)** ne demande aucun calcul : deux schémas justes valent deux questions. Ne pas
les sauter sous prétexte qu'il n'y a rien à calculer.
• **I.B.2 (Q7 à Q12)** est le cœur du sujet et forme une chaîne : $p_{A}$ en Q7, $p_{B}$ en Q8, brouillage
en Q8-Q9, résolution en Q10, intégration sur la galaxie en Q12. Une erreur de facteur $2$ sur la
différence de marche se propage jusqu'à la Q12. L'énoncé donne le résultat de la Q7 : il faut donc
y arriver, et le vérifier.
• **Q13** est purement qualitative (le programme MP précise que la superposition de $N$ ondes cohé-
rentes ne doit pas donner lieu à des développements calculatoires) : quelques lignes et un schéma
suffisent.
• **II.B (Q19 à Q22)** exige des lectures graphiques précises. La pente et l'ordonnée à l'origine de la
séquence principale (Q19) commandent les Q20 et Q22 : elles se relèvent sur deux points extrêmes
du tracé, pas au jugé.

**Remarque préalable sur l'énoncé.** La liste des données numériques (page 8/9) porte « Masse du

Soleil : $1M_{\odot} = 2^{30}$ kg », qui est incompatible avec le texte de la page 5/9 (« $M_{\odot} \simeq 2 \times 10^{30}$ kg »)
et avec toute masse stellaire réaliste ( $2^{30} kg \simeq 1,1 \times 10^{9}$ kg). Il s'agit manifestement d'une coquille
typographique pour $2 \times 10^{30}$ kg. Conformément à la consigne liminaire du sujet, on la signale et on
retient $M_{\odot} = 2\times10^{30} kg$ dans toutes les applications numériques. De même, toutes les applications
numériques sont données avec un chiffre significatif, comme l'énoncé le demande.
## Partie I — L'observation des galaxies

**Question 1**

**Stratégie.** Il suffit de situer $\lambda_{0} = 2,0 \mu$ m par rapport aux bornes du domaine visible, qui sont à
connaître.
**Rédaction.** Le domaine visible s'étend d'environ $0,4 \mu$ m (violet) à $0,8 \mu$ m (rouge). La longueur
d'onde $\lambda_{0} = 2,0 \mu m = 2,0 \times 10^{-6}$ m est donc supérieure à la plus grande longueur d'onde visible :
ces ondes appartiennent au domaine **infrarouge**, plus précisément au proche infrarouge (qui s'étend
typiquement de $0,8 \mu$ m à quelques $\mu$ m). $\square$

**Commentaire du correcteur.** Question de prise en main : une ligne suffit, mais elle doit
contenir la borne numérique qui justifie la réponse. Deux erreurs faciles à éviter : confondre les
bornes du visible avec celles données en nanomètres sans conversion ( $400$– $800$ nm $= 0,4$– $0,8 \mu$ m),
et répondre « ultraviolet » par inattention sur le sens de variation ( $\lambda$ grande $\Leftrightarrow$ énergie faible $\Leftrightarrow$
infrarouge). Le choix de l'infrarouge n'est pas anodin dans le contexte : les poussières galactiques y
sont beaucoup plus transparentes que dans le visible.

**Question 2**

**Stratégie.** $A$ et $B$ sont deux points à l'infini : leurs images se forment donc dans le plan focal image
de la lentille. La construction repose sur deux propriétés du programme de MPSI : tous les rayons
issus d'un point à l'infini sont parallèles entre eux, et le rayon qui passe par le centre optique $O$ n'est
pas dévié. La résolution du capteur s'obtient ensuite en imposant que les deux images tombent sur
deux cellules distinctes.
**Rédaction.** Construction. $A$ est à l'infini dans la direction de l'axe optique : le faisceau issu de
$A$ est un faisceau de rayons parallèles à l'axe, qui converge donc au foyer principal image. Ainsi

$A^{\prime} = F^{\prime}.$

$B$ est à l'infini dans la direction faisant l'angle $\varepsilon/2$ avec l'axe : le faisceau issu de $B$ est un faisceau
de rayons parallèles entre eux, inclinés de $\varepsilon/2$. Il converge en un point $B^{\prime}$ du plan focal image, situé
à l'intersection de ce plan avec le rayon particulier passant par $O$, qui n'est pas dévié.

$(L)$

$\frac{A^{\prime} = F^{\prime}}{\prime \prime}\frac{\varepsilon/2}{O}$ axe optique

$A B = f^{\prime}\varepsilon/2$

$B^{\prime}$
$(F^{\prime})$

$f^{\prime}$

Figure 1: Construction des images $A^{\prime}$ et $B^{\prime}$ de deux points à l'infini. Le faisceau issu de $A$ (noir,
parallèle à l'axe) converge en $F^{\prime}$ ; le faisceau issu de $B$ (gris, incliné de $\varepsilon/2$) converge au point du
plan focal image porté par le rayon non dévié passant par $O$.

Distance entre les images. Le rayon issu de $B$ passant par $O$ n'est pas dévié : il coupe le plan
focal image, situé à la distance $f^{\prime}$ de $O$, en un point distant de $f^{\prime} tan(\varepsilon/2)$ de l'axe. Comme $\varepsilon \ll 1$,
$tan(\varepsilon/2) \simeq \varepsilon/2$ et
$A B = f tan \frac{\varepsilon}{2} \simeq \frac{f^{\prime}\varepsilon}{2}$
$\prime \prime \prime \Bigl( \Bigr)$

Résolution du capteur. Les cellules CCD sont distantes de $a$. Deux images ne peuvent être distinguées que si elles n'excitent pas la même cellule, c'est-à-dire si leur distance est au moins égale
au pas $a$ :
$\frac{f^{\prime}\varepsilon}{2} \geqslant a \Leftarrow\Rightarrow \varepsilon \geqslant \frac{2a}{f^{\prime}}.$

La plus petite valeur de $\varepsilon$ détectable par le capteur est donc

$r_{cap} = \frac{2a}{f^{\prime}}$

$\square$

**Commentaire du correcteur.** Le piège de la question est le facteur $2$, et il se propage jusqu'à
la question 4. L'angle sous lequel on voit la galaxie est $\varepsilon$, mais $B$ n'est qu'au bord : l'écart angulaire
entre $A$ et $B$ vaut $\varepsilon/2$, donc $A^{\prime}B^{\prime} = f^{\prime}\varepsilon/2$ et non $f^{\prime}\varepsilon$. Écrire $r_{cap} = a/f^{\prime}$ revient à oublier ce facteur.
Deuxième point de rigueur : $A$ et $B$ nt à l'infini — construire leur image avec la relation de
$\frac{so}{OA}$
conjugaison de Descartes en prenant fini est un contresens ; c'est la propriété « objet à l'infini
$\Rightarrow$ image dans le plan focal image » qu'il faut invoquer. Enfin l'approximation $tan(\varepsilon/2) \simeq \varepsilon/2$ doit
être justifiée par $\varepsilon \ll 1$, hypothèse écrite noir sur blanc dans l'énoncé.

**Question 3**

**Stratégie.** On demande explicitement un ordre de grandeur : l'ouverture angulaire d'une tache de
diffraction ne peut dépendre que de $\lambda_{0}$ et $D$, et un angle est sans dimension — un seul rapport est
donc constructible. On applique ensuite le critère de séparation fourni par l'énoncé, en transposant
la taille angulaire de la tache en taille dans le plan focal.
**Rédaction.** Ouverture angulaire. Les deux seules grandeurs disponibles sont $\lambda_{0}$ (dimension d'une
longueur) et $D$ (idem). Un angle étant sans dimension, il s'écrit nécessairement comme une fonction
du rapport $\lambda_{0}/D$ ; en ordre de grandeur,

$\theta_{diff\sim} \lambda \frac{0_{D}}{D}$

(le calcul exact de la tache d'Airy fournit un préfacteur numérique de l'ordre de l'unité, qui n'a pas
de sens ici puisqu'on raisonne en ordre de grandeur).
Résolution due à la diffraction. Une tache d'ouverture angulaire $\theta_{difff}$ en sortie de lentille a, dans
le plan focal image situé à la distance $f^{\prime}$, une taille caractéristique

$\prime \lambda$
$\ell_{tache} \sim f \theta_{diff\sim} f \frac{\prime 0_{D}}{.}$.

D'après le critère donné par l'énoncé, $A$ et $B$ sont distinguables si la distance entre leurs images
géométriques dépasse cette taille. Or, d'après la question 2, $A^{\prime}B^{\prime} = f^{\prime}\varepsilon/2$. La condition s'écrit

$\prime$
$\frac{f^{\prime}\varepsilon}{2} > \frac{f \lambda_{0}}{D} \Leftarrow\Rightarrow \varepsilon > \frac{2\lambda_{0}}{D},$

d'où la résolution angulaire due à la diffraction

$r_{diff=} 2 \frac{\lambda0_{D}}{\square}$

□

**Commentaire du correcteur.** Trois points de vigilance. D'abord, la question dit « en ordre de
grandeur » : donner $1,22\lambda_{0}/D$ n'est pas faux mais suppose un calcul de diffraction par une ouverture
circulaire qui n'est pas au programme de la filière — l'argument dimensionnel, lui, est complet et
suffisant. Ensuite, il faut passer de l'angle à la longueur dans le plan focal (facteur $f^{\prime}$) avant de
comparer à $A^{\prime}B^{\prime}$ : comparer un angle à une longueur est une faute d'homogénéité. Enfin, le même
facteur $2$ qu'en question 2 réapparaît, pour la même raison ; il est indispensable pour que la question
4 se referme proprement.

**Question 4**

**Stratégie.** Les deux limitations agissent en parallèle : le télescope ne peut séparer deux points que
si l'écart angulaire dépasse à la fois $r_{cap}$ et $r_{difff}$. La résolution effective est donc le plus grand des
deux. Seule $r_{difff}$ dépend de $D$, et elle décroît : augmenter $D$ n'apporte plus rien dès que $r_{difff}$ passe
sous $r_{cap}$.
**Rédaction.** La résolution angulaire effective du télescope est

$2 .$
$r(D) = max(r_{cap}, r_{diff(}D))= m ax\bigl( \frac{af}{\prime^{,}}2 \frac{\lambda0_{D}}{\bigr)}$ .

Le premier terme est indépendant de $D$ ; le second est une fonction strictement décroissante de $D$.
Tant que $r_{diff>} r c_{app}$, augmenter $D$ diminue $r$ : la résolution s'améliore. Dès que $r_{diff<} r c_{app}$, $r$ vaut
$r_{cap}$ et ne dépend plus de $D$ : la résolution n'augmente plus. Le diamètre limite est celui qui réalise
l'égalité :
$\prime$
$\frac{2\lambda_{0}}{D_{max}} = \frac{2a}{f^{\prime}} =\Rightarrow D_{max} = \frac{\lambda_{0}f}{a}$

Application numérique.

$D_{max} = \frac{2,0 \times 10^{-6} \times 10}{1,0 \times 10^{-6}} = \frac{2,0 \times 10^{-5}}{1,0 \times 10^{-6}} = 20 m$

(on vérifie la cohérence : $r_{cap} = 2a/f^{\prime} = 2\times10^{-7}$ rad, et $r_{diff(}20m )= 2 \times2,0\times10-^{6/}20= 2 \times10-^{77}$
rad — les deux limitations se rejoignent bien.)
Commentaire physique. $D_{max} \simeq 20$ m est du même ordre que le diamètre des plus grands
télescopes optiques existants (classe $8$– $10$ m) ou en construction (quelques dizaines de mètres) :

l'échantillonnage du capteur est donc bien adapté à l'optique, sans être un facteur limitant pour les
instruments actuels, qui restent limités par la diffraction. Pour aller au-delà de $20$ m, il ne suffirait
pas d'agrandir le miroir : il faudrait aussi réduire le pas $a$ des cellules, ou augmenter la focale $f^{\prime}$,
afin d'échantillonner plus finement la tache de diffraction. $\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse consiste à additionner les deux résolutions ou à en prendre le minimum : c'est bien le maximum qui gouverne, puisqu'il faut satisfaire
simultanément les deux critères. Le mot « Commenter » attend une comparaison chiffrée avec des
diamètres réels, pas une paraphrase : sans elle, la question est incomplète. Enfin le facteur $2$ se
simplifie ici entre les deux membres : une copie qui aurait oublié le facteur $2$ des questions 2 et 3
aux deux endroits retomberait malgré tout sur le bon $D_{max}$ — ce qui ne dispense pas de l'avoir écrit
correctement.

**Question 5**

**Stratégie.** La source est à l'infini : les surfaces d'onde sont des plans perpendiculaires à la direction
de propagation (théorème de Malus). La différence de marche entre les deux rayons se lit donc sur
la projection de la base $b_{0}$ sur la direction de propagation, obtenue en traçant le plan d'onde qui
passe par le télescope atteint le premier.
**Rédaction.** Notons $T_{1}$ et $T_{2}$ les deux télescopes, distants de $b_{0}$ au sol, et $u\hat$ le vecteur unitaire
de la direction de propagation de la lumière, qui fait l'angle $\theta$ avec la verticale. La source étant à
l'infini, l'onde reçue est plane : ses surfaces d'onde sont les plans perpendiculaires à $u\hat$, et deux points
d'un même plan d'onde sont atteints en phase.

zénith

vers la source

$K$

plan d'onde
$\theta \delta_{0}$

$T_{1} T_{2}$
sol
$b_{0}$

Figure 2: Différence de marche à l'entrée des télescopes. Le plan d'onde passant par $T_{2}$ coupe en $K$
le rayon qui atteindra $T_{1}$ : celui-ci doit encore parcourir $\delta_{0} = KT_{1} = b_{0} sin\theta$.

Traçons le plan d'onde qui passe par $T_{2}$ (le télescope atteint le premier, la source étant du côté
de $T_{2}$). Il coupe en $K$ le rayon qui va atteindre $T_{1}$. Les chemins optiques depuis la source jusqu'à
$T_{2}$ et jusqu'à $K$ sont égaux ; la différence de marche entre les deux rayons à l'entrée des télescopes
vaut donc $\delta_{0} = KT_{1}$.
Dans le triangle rectangle $T_{1}KT_{2}$ (l'angle droit est en $K$, car $(T_{2}K)$ est perpendiculaire aux
rayons), l'angle en $T_{2}$ entre la base horizontale $T_{2}T_{1}$ et le segment $T_{2}K$ vaut $\theta$ : en effet $(T_{2}K)$ est
perpendiculaire à $u\hat$, qui fait l'angle $\theta$ avec la verticale, donc $(T_{2}K)$ fait l'angle $\theta$ avec l'horizontale.
Par suite
$\delta_{0}(\theta) = b_{0} sin\theta$

Nécessité de la compensation. Pour que des interférences soient observables, il faut que les deux
ondes recombinées soient cohérentes entre elles : la différence de marche totale doit rester petite
devant la longueur de cohérence $\ell_{c} = c\Delta t$ de la source, où $\Delta t$ est le temps de cohérence, relié à la
largeur spectrale par $\Delta f \cdot \Delta t \sim 1$. Même avec un filtrage spectral sévère, $\ell_{c}$ n'excède pas quelques

centimètres pour une source thermique. Or avec $b_{0}$ de plusieurs centaines de mètres, $\delta_{0}$ atteint la
centaine de mètres : $\delta_{0} \gg \ell_{c}$, les deux ondes sont incohérentes entre elles et les intensités s'ajoutent
sans terme d'interférence — les franges disparaissent. Le système de miroirs mobiles (ligne à retard)
doit donc rallonger le trajet du faisceau issu de $T_{2}$ de $\delta_{0}$ exactement, pour ramener la différence
de marche à zéro. Comme $\theta$ varie continûment au cours de la nuit (rotation de la Terre), cette
compensation doit de plus être permanente et asservie. $\square$

**Commentaire du correcteur.** Le schéma est ici la réponse : un plan d'onde tracé perpendiculairement aux rayons, et le triangle rectangle qui en découle. Sans lui, le $sin\theta$ se confond très
facilement avec un $cos\theta$ — d'autant que la question suivante, sur la même figure, fait apparaître
$cos\theta$. Le repère à retenir : $\theta$ est mesuré depuis la verticale, donc au zénith ( $\theta = 0$) les deux télescopes sont sur un même plan d'onde horizontal et $\delta_{0} = 0$, ce que $b_{0} sin\theta$ donne bien et que $b_{0} cos\theta$
contredirait. Sur la justification de la compensation, la réponse « pour que la différence de marche
soit nulle » est circulaire : c'est la comparaison à la longueur de cohérence qui constitue l'argument
physique.

**Question 6**

**Stratégie.** La « distance entre les deux axes optiques » est la distance entre deux droites parallèles,
c'est-à-dire la longueur du segment perpendiculaire commun. On la lit sur le même triangle rectangle
qu'à la question 5, dont l'hypoténuse est la base $b_{0}$.
**Rédaction.** Les deux télescopes pointent dans la même direction $\theta$ : leurs axes optiques sont
deux droites parallèles, de vecteur directeur $u\hat$, passant respectivement par $T_{1}$ et $T_{2}$. La distance
entre ces deux droites est la longueur du segment issu de $T_{2}$ et perpendiculaire à l'axe de $T_{1}$ ; notons
$K$ son pied.

**zénith**
**axe de** $T_{1}$

$K$
**axe de** $T_{2}$
$b(\theta)$
$\theta$

$\frac{\theta}{T_{1} T_{2}}$

$b_{0}$

Figure 3: Base équivalente : la distance entre les deux axes optiques parallèles est la perpendiculaire
commune $T_{2}K$, projection de la base $b_{0}$ perpendiculairement à la direction de visée.

Le triangle $T_{1}KT_{2}$ est rectangle en $K$. Son hypoténuse est $T_{1}T_{2} = b_{0}$ (horizontale). Son angle en
$T_{2}$ vaut $\theta$ : le segment $T_{2}K$, perpendiculaire à $u\hat$ qui fait l'angle $\theta$ avec la verticale, fait l'angle $\theta$ avec
l'horizontale $T_{2}T_{1}$. Donc
$b(\theta) = T K = b cos\theta.$
$\frac{2 0}{b(\theta) = b_{0} cos\theta}$

(On retrouve au passage la relation de Pythagore avec la question 5 : $b(\theta)^{2} + \delta_{0}(\theta)^{2} = b_{0}^{2} cos^{2} \theta +$
$b_{0}^{2} sin^{2} \theta = b_{0}^{2}$.)

Caractère variable de la base équivalente. Les télescopes suivent un astre donné pendant plusieurs
heures. Or la Terre tourne : la direction de l'astre dans le référentiel terrestre change continûment,
donc $\theta$ varie continûment au cours de l'observation. Puisque $b(\theta) = b_{0} cos\theta$, la base équivalente

varie elle aussi, balayant les valeurs de $b_{0}$ (astre au zénith, $\theta = 0$) jusqu'à $0$ (astre à l'horizon,
$\theta \rightarrow \pi/2$). $b(\theta)$ n'est donc pas un paramètre de construction figé, mais un paramètre expérimental
que la rotation terrestre fait varier gratuitement — et c'est précisément ce balayage qui rendra la
mesure des questions 9 et 12 possible. $\square$

**Commentaire du correcteur.** La question dit « Montrer par un schéma » : un schéma sans
le triangle rectangle et sans l'angle $\theta$ correctement reporté ne montre rien. L'écueil est de reporter $\theta$
au mauvais sommet et d'obtenir $b_{0} sin\theta$. Le contrôle de cohérence est immédiat et doit figurer sur la
copie : au zénith les deux axes sont verticaux et distants de $b_{0}$, donc $b(0) = b_{0}$ — ce que $cos$ donne
et $sin$ non. Sur la seconde partie de la question, il ne suffit pas de dire que « $\theta$ varie » : il faut dire
pourquoi (la rotation terrestre, à astre fixe) et entre quelles bornes, puisque c'est cet intervalle $[0,b_{0}]$
qui sera utilisé en question 10.

**Question 7**

**Stratégie.** On est ramené au dispositif des trous d'Young du programme de MP, avec une lentille
et une observation dans le plan focal image. Les rayons issus de $A$ (à l'infini sur l'axe) arrivent en
phase sur les deux fentes ; toute la différence de marche naît après les fentes, entre les deux rayons
parallèles qui convergent en $M(x)$. La formule de Fresnel donne ensuite l'intensité.
**Rédaction.** Construction. $A$ est à l'infini sur l'axe : le front d'onde qui l'accompagne est perpendiculaire à l'axe, donc parallèle au plan des fentes. Les fentes $(1)$ et $(2)$ sont donc atteintes en
phase : aucune différence de marche n'est acquise avant les fentes.

Après les fentes, les deux rayons qui se superposent en $M(x)$ sont les deux rayons parallèles
inclinés de l'angle $\alpha = x/f^{\prime}$ sur l'axe (c'est la lentille qui, conjuguant une direction avec un point
de son plan focal image, sélectionne ce couple de rayons). Le plan d'onde perpendiculaire à ces
rayons et passant par la fente $(1)$ coupe le rayon issu de $(2)$ en $P$ : la différence de marche vaut
$\delta_{A} = b(\theta)sin\alpha$. Enfin, entre ce plan d'onde et $M$, les chemins optiques sont égaux (stigmatisme
rigoureux de la lentille pour le couple direction/point focal : tous les rayons d'un même faisceau
parallèle ont même chemin optique du plan d'onde jusqu'au point de convergence). Avec $x \ll f^{\prime}$,
donc $\alpha \ll 1$ et $sin\alpha \simeq x/f^{\prime}$ :

$\delta_{A}(x) = b(\theta) \frac{x}{f^{\prime}},$ d'où $p_{A}(x) = \frac{\delta_{A}(x)}{\lambda_{0}} = \frac{b(\theta)x}{\lambda_{0}f^{\prime}}$

$(L)$
$x$
**rayons issus de** $A M(x)$
$(1)$

$\frac{b(\theta) \alpha}{O F^{\prime}}$

$P$
$(2)$
**plan d'onde**
$\delta_{A} = b(\theta)sin\alpha$ **plan focal**

$f^{\prime}$

Figure 4: Trous d'Young équivalents, éclairés par la source $A$ à l'infini sur l'axe. Les fentes sont
atteintes en phase ; les deux rayons qui interfèrent en $M(x)$ sont les rayons parallèles d'inclinaison
$\alpha = x/f^{\prime}$, et la différence de marche $b(\theta)sin\alpha$ est acquise entre les fentes et le plan d'onde passant
par $P$.

Intensité. Les deux ondes qui se superposent en $M$ sont issues de la même source ponctuelle $A$ :
elles sont cohérentes entre elles. De même intensité $I_{0}$, elles donnent, par la formule de Fresnel,

$\sqrt{I_{0}I_{0}} \bigl( \bigr) \bigl[ \bigl( \bigr)\bigr]$
$I_{A}(x) = I_{0} + I_{0} + 2 cos \frac{2\pi\delta_{A}}{\lambda_{0}} = 2I_{0} 1 + cos \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}} .$

$\bigl[ \bigl( \bigr)\bigr]$
$I_{A}(x) = 2I_{0} 1 + cos \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}}$

ce qui est bien la forme annoncée. $I_{0}$ **est l'intensité que produirait en** $M$ **une seule des deux**
**fentes (un seul télescope), l'autre étant obturée** : c'est l'intensité de chacune des deux ondes
prises séparément. On vérifie que $I_{A}$ oscille entre $0$ et $4I_{0}$, de valeur moyenne $2I_{0}$ — la somme des
deux intensités incidentes, comme l'exige la conservation de l'énergie.
Allure de la figure. L'intensité ne dépend que de $x$ : les franges sont des droites parallèles à la direction des fentes (perpendiculaires à la ligne qui les joint), rectilignes et équidistantes. L'interfrange,
période spatiale de $I_{A}$, vaut
$\prime$
$i = \frac{\lambda_{0}f}{b(\theta)}$

Le contraste vaut
$C = \frac{I_{max} - I_{min}}{I_{max} + I_{min}} = \frac{4I_{0} - 0}{4I_{0} + 0} = 1.$

Dépendance en $b(\theta)$. Le contraste vaut $1$ quelle que soit $b(\theta)$ : il n'en dépend pas, parce que les
deux ondes ont toujours la même intensité et sont parfaitement cohérentes. L'interfrange, lui, est
inversement proportionnel à $b(\theta)$ : plus la base équivalente est grande, plus les franges sont serrées.
$\square$

**Commentaire du correcteur.** La question donne le résultat : la seule chose qui rapporte est
le chemin qui y mène, et notamment les deux affirmations qui portent tout le calcul — (i) les fentes
sont atteintes en phase parce que $A$ est sur l'axe, (ii) la lentille n'introduit aucune différence de
marche supplémentaire entre le plan d'onde et $M$. Écrire directement $\delta = bx/f^{\prime}$ sans les énoncer,
c'est réciter. Attention aussi à la question « Que représente $I_{0}$ ? » : ce n'est ni l'intensité maximale
( $4I_{0}$) ni l'intensité moyenne ( $2I_{0}$), mais l'intensité d'une seule voie. Enfin la dernière sous-question
demande de distinguer deux comportements opposés : contraste indépendant de $b$, interfrange en
$1/b$. Répondre globalement « tout dépend de $b(\theta)$ » revient à manquer la question — et à rendre
incompréhensible la suite du problème, entièrement fondée sur la chute du contraste.

**Question 8**

**Stratégie.** Par rapport à $A$, la seule nouveauté est que le front d'onde issu de $B$ arrive incliné :
une différence de marche préexiste à l'entrée des fentes, et s'ajoute à celle acquise après. Pour la
superposition, on invoque l'additivité des intensités de deux sources mutuellement incohérentes, puis
on somme les deux systèmes de franges.
**Rédaction.** Ordre d'interférence pour $B$. $B$ est à l'infini dans la direction $\varepsilon/2$ : le plan d'onde
qui lui est associé est perpendiculaire à cette direction, donc incliné de $\varepsilon/2$ sur le plan des fentes.
Par le même raisonnement qu'à la question 5 (projection de la base sur la direction de propagation),
les deux fentes sont atteintes avec une différence de marche
$\delta_{ent} = b(\theta)sin \frac{\varepsilon}{2} \simeq b(\theta)\frac{\varepsilon}{2}, (\varepsilon \ll 1).$
$\Bigl( \Bigr)$

Cette différence s'ajoute à celle acquise après les fentes, inchangée puisqu'elle ne dépend que du
point d'observation :

$\bigl( \bigr) \bigl( \bigr)$
$\delta_{B}(x) = b(\theta) \frac{x}{f^{\prime}} + \frac{\varepsilon}{2} ,$ donc $p_{B}(x) = \frac{b(\theta)}{\lambda_{0}} \frac{x}{f^{\prime}} + \frac{\varepsilon}{2}$

(la convention de signe est celle de l'énoncé, qui écrit en fin de partie $dI_{gal}$ avec le terme $x/f^{\prime}+\alpha$ ; le
signe est sans effet sur l'intensité, $cos$ étant paire). Le système de franges dû à $B$ est donc identique
à celui dû à $A$, simplement translaté : sa frange centrale ( $p_{B} = 0$) est en $x = -f^{\prime}\varepsilon/2$, c'est-à-dire au
niveau de l'image géométrique de $B$, conformément à la question 2.
Superposition. $A$ et $B$ sont deux points distincts de la galaxie : ce sont deux sources indépendantes, dont les atomes émettent sans relation de phase. Leur déphasage relatif fluctue aléatoirement
sur des durées très courtes devant le temps de réponse du détecteur : le terme d'interférence croisé
entre une onde issue de $A$ et une onde issue de $B$ a une moyenne temporelle nulle. Les deux sources
sont incohérentes entre elles, et les intensités s'ajoutent :

$I(x) = I_{A}(x) + I_{B}(x) = 2I_{0} \bigl[2 + cos\bigl(2\pi p_{A}\bigr) + cos\bigl(2\pi p_{B}\bigr)\bigr].$

Posons $\Phi = \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}}$ et $\psi = \frac{\pi b(\theta)\varepsilon}{2\lambda_{0}}$, de sorte que $2\pi p_{A} = \Phi$ et $2\pi p_{B} = \Phi+2\psi$. La formule de somme

$cosu + cosv = 2cos \frac{u+v}{2} cos \frac{u-v}{2}$ donne

$cos\Phi + cos(\Phi + 2\psi) = 2cos(\Phi + \psi)cos\psi,$

d'où
$\bigl[ \bigl( \bigr) \bigl( \bigr)\bigr]$
$I(x) = 4I_{0} 1 + cos \frac{\pi b(\theta)\varepsilon}{2\lambda_{0}} cos \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}} + \frac{\pi b(\theta)\varepsilon}{2\lambda_{0}}$

L'interfrange est inchangé ; seul le facteur $cos\psi$, indépendant de $x$, module l'amplitude des oscillations. Le contraste vaut
$C(b) = \vert cos \frac{\pi b(\theta)\varepsilon}{2\lambda_{0}} \vert.$
$\bigl( \bigr)$

Brouillage. Les franges disparaissent lorsque $C = 0$, c'est-à-dire

$\frac{\pi b(\theta)\varepsilon}{2\lambda_{0}} = \frac{\pi}{2} + k\pi, k \in \mathbb{N} \Leftarrow\Rightarrow b(\theta) = (2k + 1)\frac{\lambda_{0}}{\varepsilon}, k \in \mathbb{N}$

$\square$

**Commentaire du correcteur.** Trois pièges, tous classiques. Le premier : oublier la différence
de marche à l'entrée et ne translater que la figure — on retrouve alors $p_{B} = p_{A}$ et le brouillage
devient impossible, ce qui vide la fin du problème. Le deuxième : justifier l'additivité des intensités
par « les sources sont différentes » sans dire un mot de la fluctuation aléatoire du déphasage relatif et
de la moyenne temporelle : c'est exactement le point que le programme demande de savoir justifier.
Le troisième : sommer les deux cosinus « à la main » en développant, au lieu d'utiliser la formule de
transformation somme/produit — le calcul aboutit rarement, alors qu'en deux lignes le facteur de
contraste apparaît, isolé. Noter enfin que $k$ doit être un entier positif ou nul : $b(\theta)$ est une distance.

**Question 9**

**Stratégie.** La plus petite valeur d'annulation correspond à $k = 0$ dans la famille précédente. La
méthode de mesure s'en déduit en renversant la relation : on mesure ce $b$ critique, on en tire $\varepsilon$, puis
la taille physique par la distance.
**Rédaction.** La famille des valeurs annulant le contraste est $b_{k} = (2k +1)\lambda_{0}/\varepsilon$, $k \in \mathbb{N}$, croissante
en $k$. La plus petite est obtenue pour $k = 0$ :

$b_{min} = \frac{\lambda_{0}}{\varepsilon}$

Mesure de la taille d'une galaxie. La rotation terrestre fait varier $\theta$, donc $b(\theta) = b_{0} cos\theta$, continûment au cours de la nuit (question 6). On observe la figure d'interférence en continu et on relève la

valeur $b^{\star}$ de la base équivalente pour laquelle les franges disparaissent pour la première fois (contraste
nul). Alors $b^{\star} = \lambda_{0}/\varepsilon$, d'où l'angle sous lequel la galaxie est vue :

$\varepsilon = \frac{\lambda_{0}}{b^{\star}}.$

Si la distance $d$ de la galaxie au télescope est connue par ailleurs, et comme $\varepsilon \ll 1$, son diamètre
vaut
$L = \varepsilon d = \frac{\lambda_{0} d}{b^{\star}}$

On mesure donc une taille sans jamais résoudre l'objet : c'est la disparition du contraste, et non la
séparation de deux taches, qui porte l'information. $\square$

**Commentaire du correcteur.** Deux exigences. D'abord la première annulation : si l'on prend
une valeur quelconque de $k$, on ne peut plus remonter à $\varepsilon$, puisque $k$ est inconnu — il faut donc dire
que l'on suit le contraste depuis $b = b_{0}$ (ou depuis $b$ petit) et que l'on repère la première extinction.
Ensuite, le passage de l'angle à la taille suppose $\varepsilon \ll 1$ (relation $L = \varepsilon d$ et non $L = 2dtan(\varepsilon/2)$
exact) : c'est licite ici, mais cela se dit. Piège de lecture : $\varepsilon$ est l'angle sous lequel la galaxie entière
est vue (son diamètre), pas son rayon — c'est bien $L = \varepsilon d$ qu'on encadre.

**Question 10**

**Stratégie.** La mesure précédente n'est possible que si la valeur critique $\lambda_{0}/\varepsilon$ est atteignable, c'està-dire si elle appartient à l'intervalle des valeurs prises par $b(\theta)$. Cette contrainte définit le plus petit
objet mesurable, donc la résolution.
**Rédaction.** D'après la question 6, $b(\theta) = b_{0} cos\theta$ décrit tout l'intervalle $[0,b_{0}]$ quand $\theta$ balaie
$[0,\pi/2[$. La disparition du contraste, seule signature exploitable, n'est observable que si
$b_{min} = \frac{\lambda_{0}}{\varepsilon} \leqslant b_{0} \Leftarrow\Rightarrow \varepsilon \geqslant \frac{\lambda_{0}}{b_{0}}.$

Un objet de taille angulaire inférieure ne produit aucune extinction : sa présence est indiscernable
de celle d'une source ponctuelle. La résolution angulaire du télescope double est donc

$r_{double} = \frac{\lambda_{0}}{b_{0}}$

Équivalence avec un télescope unique de diamètre $b_{0}$. La question 3 a donné, pour un télescope
unique de diamètre $D$, $r_{diff=} 2 \lambda0_{/}D$ D, soit $r_{diff\sim} \lambda 0_{/}D$ D en ordre de grandeur. En remplaçant $D$ par
$b_{0}$ on retrouve $r_{double}$ : en termes de résolution angulaire, l'association de deux télescopes distants de
$b_{0}$ équivaut donc à un télescope unique dont le diamètre serait la base $b_{0}$ — ce qui est spectaculaire,
puisque $b_{0}$ peut valoir des centaines de mètres, voire (par liaison intercontinentale) des milliers de
kilomètres, là où un miroir monolithe plafonne à quelques dizaines de mètres.
Application numérique, pour $b_{0} = 1$ km $= 10^{3}$ m :

$r_{double} = \frac{2,0 \times 10^{-6}}{10^{3}} = 2 \times 10^{-9} rad$

soit environ $4 \times 10^{-4}$ seconde d'arc — quatre ordres de grandeur de mieux que le télescope unique
de $20$ m de la question 4 ( $2 \times 10^{-7}$ rad). $\square$

**Commentaire du correcteur.** Le raisonnement tient en une ligne mais il faut l'écrire : ce
n'est pas $b(\theta)$ qui est limité par $b_{0}$ « en général », c'est la condition d'existence d'une extinction dans
l'intervalle accessible qui impose $\varepsilon \geqslant \lambda_{0}/b_{0}$. Sur l'équivalence, il faut assumer le facteur $2$ d'écart : les
deux expressions coïncident en ordre de grandeur, les préfacteurs dépendant des conventions (critère
de séparation d'un côté, première extinction de l'autre) ; prétendre à une égalité stricte serait faux.
Enfin l'application numérique se fait sans calculatrice : $2,0 \times 10^{-6}/10^{3}$ n'exige qu'une soustraction
d'exposants.

**Question 11**

**Stratégie.** Il faut séparer deux performances qu'on confond volontiers : la résolution angulaire, qui
dépend de l'étendue de la pupille, et la sensibilité, qui dépend de sa surface collectrice. Le télescope
double n'imite le grand télescope que sur la première.
**Rédaction.** L'intensité reçue d'un astre est proportionnelle à la puissance lumineuse collectée,
donc à la surface de la pupille d'entrée.
$2$
• Télescope unique de diamètre $b_{0}$ : surface collectrice $S_{1} = \frac{\pi b_{0}}{4}$.

• Association de deux télescopes de diamètre $D$ : la lumière n'entre que par les deux ouvertures,
soit $S_{2} = 2 \times \frac{\pi D^{2}}{4}$. L'espace entre les deux télescopes ne collecte rien.

Le rapport vaut
$\frac{S_{2}}{S_{1}} = \frac{2D^{2}}{b^{2}},$

$0$
soit, pour des ordres de grandeur réalistes $D \sim 10$ m et $b_{0} = 1$ km, $S_{2}/S_{1} \sim 2 \times 10^{-4}$ : le télescope
double collecte environ cinq mille fois moins de lumière que le télescope unique de diamètre $b_{0}$.
Un objet peu lumineux fournit alors un flux trop faible pour émerger du bruit du détecteur :
il reste invisible, quand bien même le dispositif serait capable, en principe, de résoudre ses détails.
**L'interférométrie achète de la résolution, pas de la sensibilité :** elle synthétise l'étendue
d'une grande pupille, pas sa surface. $\square$

**Commentaire du correcteur.** La réponse est courte mais doit être quantitative : le rapport
des surfaces, avec des ordres de grandeur, vaut mieux qu'une phrase qualitative. Erreur à éviter :
invoquer les « pertes dans le système de miroirs de recombinaison » comme cause principale — elles
existent, mais elles ne changent rien à l'argument, qui est géométrique et porte sur un facteur $10^{4}$.
Cette question explique aussi pourquoi les interféromètres réels associent des télescopes de plusieurs
mètres, et non de petites lunettes : on cherche à récupérer par le diamètre individuel ce que la
configuration ne donne pas.

**Question 12**

**Stratégie.** La galaxie est un objet étendu et incohérent : on somme les intensités élémentaires de
toutes ses directions $\alpha$, en intégrant sur l'étendue angulaire de l'objet, soit $\alpha \in [-\varepsilon/2,\varepsilon/2]$ puisque
le centre est pointé par l'axe. La formule de transformation d'une différence de sinus, donnée en
annexe, fait apparaître le sinus cardinal.
**Rédaction.** Le centre de la galaxie est sur l'axe optique et celle-ci est vue sous l'angle $\varepsilon$ : les
étoiles occupent les directions $\alpha \in [-\varepsilon/2,+\varepsilon/2]$. Toutes ces directions sont mutuellement incohérentes
(points distincts de la source), donc leurs intensités s'ajoutent (question 8) :

$\left\{ \left[ \Bigl( \Bigr)\right]\right\}$
$2\pi b(\theta) \frac{x}{f^{\prime}} + \alpha$
$I_{gal}(x) = \int_{-\varepsilon/2}^{+\varepsilon/2} \Gamma 1 + cos\left[ \right] d\alpha.$
$\left\{ \lambda^{0} \right\}$

Posons $\Phi = \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}}$ et $\kappa = \frac{2\pi b(\theta)}{\lambda_{0}}$. Le premier terme donne $\Gamma\varepsilon$. Pour le second, l'intégrande est

$cos(\Phi + \kappa\alpha)$, de primitive $sin(\Phi + \kappa\alpha)/\kappa$ (avec $\kappa /= 0$, c'est-à-dire $b(\theta) /= 0$ ; le cas $b = 0$ est traité à
part ci-dessous) :

$\int_{-\varepsilon/2}^{\varepsilon/2} cos(\Phi + \kappa\alpha)d\alpha = \frac{1}{\kappa} sin \Phi + \frac{\kappa\varepsilon}{2} - sin \Phi - \frac{\kappa\varepsilon}{2} .$
$\Bigl[ \Bigl( \Bigr) \Bigl( \Bigr)\Bigr]$

La formule de l'annexe $sinp - sinq = 2sin \frac{p-q}{2} cos \frac{p+q}{2}$, avec $p = \Phi + \kappa\varepsilon/2$ et $q = \Phi - \kappa\varepsilon/2$, donne

$\Bigl( \Bigr) sin\bigl(\frac{\kappa\varepsilon}{2}\bigr) \bigl( \bigr)$
$\int_{-\varepsilon/2}^{\varepsilon/2} cos(\Phi + \kappa\alpha)d\alpha = \frac{2}{\kappa} sin \frac{\kappa\varepsilon}{2} cos\Phi = \varepsilon cos\Phi = \varepsilon sinc \frac{\pi b(\theta)\varepsilon}{\lambda_{0}} cos\Phi,$
$\frac{\kappa\varepsilon}{2}$

en reconnaissant $\frac{\kappa\varepsilon}{2} = \frac{\pi b(\theta)\varepsilon}{\lambda_{0}}$. Ainsi

$\bigl[ \bigl( \bigr) \bigl( \bigr)\bigr]$
$I_{gal}(x) = \Gamma\varepsilon 1 + sinc \frac{\pi b(\theta)\varepsilon}{\lambda_{0}} cos \frac{2\pi b(\theta)x}{\lambda_{0}f^{\prime}}$

Pour $b(\theta) = 0$ l'intégrande vaut $2\Gamma$ et $I_{gal} = 2\Gamma\varepsilon$ : la formule encadrée reste valable puisque $sinc(0) =$
$1$, elle est donc licite sur tout l'intervalle.
Contraste. $sinc$ change de signe, mais l'intensité reste positive et le contraste est par définition
positif :
$C\bigl(b(\theta)\bigr) = \vert sinc \frac{\pi b(\theta)\varepsilon}{\lambda_{0}} \vert$
$\bigl( \bigr)$

$1$

$\vert)$
$u$
$\pi(c$
$nis$
$\vert 0,5$
$=$
$C$
$0,22$

$0$
$0 \frac{\lambda0}{\varepsilon} \frac{2\lambda0}{\varepsilon} \frac{3\lambda0}{\varepsilon} \frac{4\lambda0}{\varepsilon}$

$u = \frac{b(\theta)\varepsilon}{\lambda_{0}}$

Figure 5: Contraste de la figure d'interférence produite par une galaxie de diamètre angulaire $\varepsilon$, en
fonction de la base équivalente $b(\theta)$. Il vaut $1$ à base nulle, s'annule pour $b = \lambda_{0}/\varepsilon$, puis ne se relève
qu'en lobes secondaires d'amplitude décroissante ( $0,22$ ; $0,13$ ; ...).

Commentaire. À base nulle ( $\theta \rightarrow \pi/2$), toutes les directions donnent la même figure : le contraste
est maximal, $C = 1$. Quand $b(\theta)$ croît, les figures dues aux différents points de la galaxie se décalent
les unes par rapport aux autres et se brouillent mutuellement : le contraste chute et s'annule pour
$b = \lambda_{0}/\varepsilon$ — on retrouve exactement le résultat de la question 9, obtenu sur le modèle à deux points.
Au-delà, il renaît en lobes secondaires de faible amplitude ( $0,22$ au premier), sans jamais revenir à
$1$.
Galaxie ou étoile double ? Pour deux points sources séparés de $\varepsilon/2$, la question 8 a donné
$C = \vert cos \pi b \frac{\varepsilon/2}{\lambda0} \vert$ : c'est une fonction périodique de $b$, qui revient à $1$ pour chaque $b = 2k\lambda_{0}/\varepsilon$. Pour
$\Bigl( \Bigr)$

la galaxie, $C$ est un sinus cardinal : il décroît en enveloppe et ne revaut jamais $1$. Les deux objets ont
la même première extinction ; ce qui les distingue, c'est le comportement au-delà. En balayant $b(\theta)$
sur tout l'intervalle $[0,b_{0}]$ et en suivant le contraste, on tranche : **une résurgence du contraste**
**jusqu'à** $1$ **signe une étoile double, une décroissance en lobes de plus en plus faibles signe**
**un objet étendu.** $\square$

**Commentaire du correcteur.** La difficulté est en amont du calcul : identifier les bornes d'intégration. L'énoncé ne les donne pas — il faut voir que le centre étant pointé par l'axe et l'objet vu

sous l'angle $\varepsilon$, les directions vont de $-\varepsilon/2$ à $+\varepsilon/2$. Intégrer de $0$ à $\varepsilon$ donne un contraste de même
module (le sinus cardinal survit) mais une figure décalée, et rompt la cohérence avec la question
9. Deuxième point : le contraste est un module ; laisser $C = sinc(\cdot)$ sans valeur absolue conduit à
un « contraste négatif », qui n'a pas de sens (il correspond simplement à une inversion des franges
claires et sombres). Troisième point : la dernière sous-question n'appelle pas une réponse vague sur
« la forme de la courbe », mais la comparaison précise entre une fonction périodique et une fonction
amortie — c'est le seul critère opérationnel.

**Question 13**

**Stratégie.** Le programme de MP indique explicitement que la superposition de $N$ ondes cohérentes
ne doit pas donner lieu à des développements calculatoires : la réponse attendue est donc qualitative.
Elle repose sur le critère fourni par l'énoncé (intensité non nulle seulement si deux télescopes voisins
reçoivent des rayons en phase) et sur la comparaison des largeurs de franges.
**Rédaction.** Dispositif. Les $N$ télescopes alignés, distants de $b_{0}$ au sol et pointant tous dans la
direction $\theta$, sont équivalents à $N$ fentes régulièrement espacées de $b(\theta) = b_{0} cos\theta$, placées devant une
lentille convergente de focale $f^{\prime}$, l'observation se faisant dans le plan focal image.

$(L)$
onde plane
inciden
$\frac{te}{)}(1) x$

$b(\theta M(x)$
$(2)$
$b(\theta)$
$(3) O F^{\prime}$

...

$(N)$

$f^{\prime}$

Figure 6: Système équivalent à $N$ télescopes alignés : $N$ ouvertures régulièrement espacées de $b(\theta)$
devant une lentille, observation dans le plan focal image.

Effet du nombre $N$. Deux ouvertures voisines produisent, pour le point $M(x)$, une différence
de marche $b(\theta)x/f^{\prime}$, la même d'un couple au suivant : les $N$ ondes ont des phases en progression
arithmétique. Selon le critère de l'énoncé, l'intensité n'est notable que si ces $N$ ondes sont toutes en
phase, ce qui exige que deux voisines le soient, soit

$\prime$
$\frac{b(\theta)x}{\lambda_{0}f^{\prime}} \in \mathbb{Z} \Leftarrow\Rightarrow x = p \frac{\lambda_{0}f}{b(\theta)} = pi, p \in \mathbb{Z}.$

Les maxima restent donc aux mêmes positions qu'avec deux télescopes : l'interfrange est inchangé.
En revanche, dès qu'on s'écarte un peu d'un maximum, le déphasage cumulé entre la première et la
dernière ouverture atteint $2\pi$ pour un écart $N$ fois plus petit que pour deux ouvertures seulement :
les ondes se répartissent alors régulièrement sur tout le tour de phase et leur somme s'annule. **Les**
**franges brillantes se resserrent d'un facteur** $N$, la figure devenant une suite de pics fins séparés
par de larges zones sombres.

$N = 2 N$ grand (allure)

)eé
sil
a
mr
o
n(
$I$

$0 1 2 3$
$x/i$

Figure 7: Allure comparée de la figure d'interférence pour $N = 2$ (sinusoïde) et pour $N$ grand :
mêmes positions de maxima, donc même interfrange, mais franges brillantes $N$ fois plus fines.

En quelle mesure « un télescope de diamètre infiniment grand ». L'ensemble des $N$ télescopes
s'étend sur une longueur totale $(N -1)b_{0}$ au sol, soit une base équivalente maximale $(N -1)b_{0} cos\theta$.
En reprenant le raisonnement de la question 10 avec cette base, la résolution angulaire devient

$r_{N} \sim \frac{\lambda_{0}}{(N - 1)b_{0}} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Tout se passe donc, du seul point de vue de la résolution angulaire, comme si l'on disposait d'un
télescope unique de diamètre $(N - 1)b_{0}$, que l'on peut rendre aussi grand qu'on veut en alignant
davantage d'instruments. La restriction est double, et elle est importante : la surface collectrice ne
croît que comme $N \times\pi D^{2}/4$ (question 11), et la pupille n'est échantillonnée qu'en $N$ points, si bien
que l'image reconstruite n'a pas la qualité de celle d'un miroir plein de même envergure. $\square$

**Commentaire du correcteur.** Le mot d'ordre est : pas de calcul. Le programme de MP écarte
explicitement les développements calculatoires sur les $N$ ondes ; une copie qui se lance dans la somme
géométrique des amplitudes perd du temps sans gagner de points. Ce qui est attendu tient en trois
affirmations : mêmes positions de maxima (donc même interfrange), largeur divisée par $N$, envergure
totale $(N - 1)b_{0}$ qui joue le rôle du diamètre. Deux maladresses fréquentes : croire que l'interfrange
diminue (il ne change pas, ce sont les pics qui s'affinent), et oublier la nuance finale — « dans quelle
mesure » invite justement à dire ce qui, dans l'analogie, ne tient pas : la lumière collectée et la
complétude de la pupille.
## Partie II — Quelques propriétés galactiques

**Question 14**

**Stratégie.** Le mouvement est circulaire et la force est centrale : la projection du principe fondamental
de la dynamique sur $u\hat_{\varphi}$ (direction orthoradiale dans le plan du disque) suffit à établir l'uniformité.
La projection radiale donne ensuite la vitesse, et la période s'en déduit géométriquement.
**Rédaction.** Uniformité. Plaçons-nous dans le référentiel galactique, supposé galiléen, et repérons
l'étoile $E$ dans le plan $(T,XY )$ par ses coordonnées polaires $(r,\varphi)$ avec $r$ constant (trajectoire
circulaire). L'accélération d'un point en mouvement circulaire de rayon $r$ s'écrit

$\vec{a} = -r\dot{\varphi}^{2} u\hat_{r} + r\ddot{\varphi}u\hat_{\varphi}.$

La seule force est l'attraction gravitationnelle du trou noir, qui est centrale :

$\vec{F} = -\frac{GM_{T}M_{\odot}}{r^{2}}u\hat_{r},$

sans composante orthoradiale. Le principe fondamental de la dynamique projeté sur $u\hat_{\varphi}$ donne donc

$M_{\odot} r\ddot{\varphi} = 0 =\Rightarrow \ddot{\varphi} = 0 =\Rightarrow \dot{\varphi} =$ constante$,$

et la vitesse $v = r\vert\dot{\varphi}\vert$ est constante : **le mouvement est uniforme**. $\square$

Vitesse et période. La projection sur $u\hat_{r}$ donne

$\surd$
$-M_{\odot}\frac{v^{2}}{r} = -\frac{GM_{T}M_{\odot}}{r^{2}} =\Rightarrow v(r) = \frac{GM_{T}}{r}$

La période est le temps mis pour parcourir la circonférence à vitesse constante :

$\surd$
$\tau = \frac{2\pi r}{v} =\Rightarrow \tau = 2\pi \frac{r^{3}}{GM_{T}}$

(on reconnaît la troisième loi de Kepler, $\tau^{2}/r^{3} = 4\pi^{2}/(GM_{T})$).
Application numérique. Le Soleil est à $r = 8 kpc = 8 \times 10^{3} \times 3 \times 10^{16} = 2,4 \times 10^{20}$ m ; le trou
noir a pour masse $M_{T} = 4 \times 10^{6} \times 2 \times 10^{30} = 8 \times 10^{36}$ kg. Alors

$GM_{T} = 6,7 \times 10^{-11} \times 8 \times 10^{36} = 5,4 \times 10^{26} m^{3} \cdot s^{-2}, \frac{GM_{T}}{r} = \frac{5,4 \times 10^{26}}{2,4 \times 10^{20}} = 2,2 \times 10^{6} m^{2} \cdot s^{-2},$

$\sqrt{2,2 \times 10^{6}} 3 -_{1}$
$\frac{v \simeq 1 \times 10^{3} m \cdot s^{-1} = 1 km \cdot s^{-1}}{10^{3} m \cdot s^{-1}, qui s'arrondit bien à 1}$
$v = \simeq 1,5 \times 10 m \cdot s ,$ soit

(un chiffre significatif : la valeur non arrondie est $1,49 \times \times 10^{3}$).
**Non** : la vitesse observée, $200 km \cdot s^{-1}$, est plus de cent fois supérieure. Le trou noir central ne peut
donc pas être la cause du mouvement du Soleil. Pour rendre compte de $200 km \cdot s^{-1}$ à $8$ kpc, il
faudrait une masse intérieure

$M = \frac{v^{2}r}{G} = \frac{(2 \times 10^{5})^{2} \times 2,4 \times 10^{20}}{6,7 \times 10^{-11}} \simeq 1 \times 10^{41} kg \simeq 7 \times 10^{10}M_{\odot},$

soit environ $2 \times 10^{4}$ fois $M_{T}$ : il manque l'essentiel de la masse galactique. $\square$

**Commentaire du correcteur.** « Montrer que le mouvement est uniforme » ne s'expédie pas
par « la force est centrale donc le mouvement est uniforme » : il faut une projection explicite
(sur $u\hat_{\varphi}$), ou l'argument énergétique équivalent — la puissance de la force, $\vec{F} \cdot \vec{v}$, est nulle car $\vec{F}$
est radiale et $\vec{v}$ orthoradiale, donc l'énergie cinétique et la vitesse sont constantes. Attention à ne
pas confondre « mouvement uniforme » (norme de la vitesse constante) et « mouvement rectiligne
uniforme » : l'accélération, elle, n'est pas nulle. Sur l'application numérique, deux conversions sont
sources d'erreur : le parsec ( $1kpc = 3 \times 10^{19}$ m) et la masse solaire, dont la valeur cohérente est
$2 \times 10^{30}$ kg (cf. la remarque liminaire sur la coquille de l'énoncé). Enfin, la question appelle une
conclusion tranchée, chiffrée : donner la masse manquante est le meilleur moyen de la justifier.

**Question 15**

**Stratégie.** Le théorème de Gauss ne repose que sur deux propriétés de la loi de force : sa décroissance
en $1/r^{2}$ et le principe de superposition. La loi de la gravitation et la loi de Coulomb les partageant,
il suffit d'identifier le dictionnaire de traduction entre les deux, puis de l'appliquer au théorème de
Gauss électrostatique.
**Rédaction.** Le champ électrostatique créé par une charge ponctuelle $q$ placée en $O$ et le champ
gravitationnel créé par une masse ponctuelle $m$ placée en $O$ s'écrivent

$\vec{E}(M) = \frac{1}{4\pi\epsilon_{0}} \frac{q}{r^{2}}u\hat_{r}, \vec{g}(M) = -\frac{Gm}{r^{2}}u\hat_{r},$

et tous deux obéissent au principe de superposition. Ils sont donc formellement identiques, à condition
d'effectuer la substitution

$q \leftarrow\rightarrow m, \frac{1}{4\pi\epsilon_{0}} \leftarrow\rightarrow -G$ c'est-à-dire $\frac{1}{\epsilon_{0}} \leftarrow\rightarrow -4\pi G.$

Le signe $-$ traduit le fait que la gravitation est toujours attractive, là où deux charges de même
signe se repoussent.
Le théorème de Gauss de l'électrostatique, admis au programme, s'écrit pour toute surface fermée
$S$
$\vec{E} \cdot d\vec{S} = \frac{Q_{int}}{\epsilon_{0}}.$
$\oint_{S}\oint$

Sa démonstration ne fait intervenir que la dépendance en $1/r^{2}$ et la superposition : le dictionnaire
ci-dessus la transpose terme à terme. En remplaçant $\vec{E}$ par $\vec{g}$, $Q_{int}$ par $M_{int}$ et $1/\epsilon_{0}$ par $-4\pi G$ :

$\oint_{S}\oint$
$\vec{g} \cdot d\vec{S} = -4\pi GM_{int}$

où $M_{int}$ est la masse contenue dans le volume délimité par $S$. $\square$

**Commentaire du correcteur.** L'analogie est au programme de MP (« Les analogies avec la
gravitation sont centrées sur l'application du théorème de Gauss ») : elle doit être énoncée proprement, avec les deux correspondances, et non simplement affirmée. Le point décisif est le signe : écrire
$1/\epsilon_{0} \leftrightarrow 4\pi G$ sans le $-$ donne un champ gravitationnel répulsif et fausse tout le reste de la partie.
Une justification supplémentaire, utile : les deux lois de force sont en $1/r^{2}$ et centrales, ce qui est
exactement ce qui rend le flux indépendant de la forme de $S$. Enfin il ne faut pas oublier de préciser
ce qu'est $M_{int}$ — la masse intérieure à $S$, pas la masse totale du système.

**Question 16**

**Stratégie.** Le disque est assimilé au vide : toute la masse est dans le bulbe, dont la distribution est
à symétrie sphérique. Les symétries imposent la forme du champ, et le théorème de Gauss sur une
sphère de rayon $r$ donne son module, dans les deux domaines. La vitesse circulaire s'obtient ensuite
comme à la question 14.
**Rédaction.** Symétries. La distribution de masse (boule homogène de rayon $R_{b}$, de masse volumique $\mu_{0}$, centrée en $T$) est invariante par toute rotation autour de $T$ : elle est à symétrie sphérique.
Le champ $\vec{g}$ hérite de ces invariances, donc $\vec{g}(M) = g(r)u\hat_{r}$, avec $g$ ne dépendant que de $r$.
Surface de Gauss. On choisit pour $S$ la sphère de centre $T$ et de rayon $r$ passant par $M$ : $\vec{g}$ y est
partout colinéaire à $d\vec{S} = dS u\hat_{r}$ et de module constant, donc

$\vec{g} \cdot d\vec{S} = g(r) \times 4\pi r = -4\pi GM_{int}(r) =\Rightarrow g(r) = -\frac{GM_{int}(r)}{r^{2}}.$
$\oint_{S}\oint 2$

$M$
**disque (vide)**
$\vec{g}$
$r$
$\frac{R_{b}}{T}$

**bulbe** $\mu_{0}$

$R_{d}$
$S$ **: sphère de Gauss, de rayon** $r$

Figure 8: Modèle de la question 16 : toute la masse est dans le bulbe homogène de rayon $R_{b}$, le
disque est assimilé au vide. La surface de Gauss est la sphère de rayon $r$ passant par $M$ ; $\vec{g}$ y est
radial, centripète et de module uniforme.

Champ pour $r \leqslant R_{b}$. La masse intérieure est celle de la boule de rayon $r$ : comme $\mu_{0}$ est uniforme,
$M_{int} = \mu_{0}\frac{4}{3}\pi r^{3} = M_{b}\frac{r^{3}}{R^{3}}$ (avec $M_{b} = \mu_{0}\frac{4}{3}\pi R_{b}^{3}$). D'où

$b$

$\vec{g}(r) = -\frac{GM_{b}}{R^{3}} r u\hat_{r} (0 \leqslant r \leqslant R_{b})$

$b$

Champ pour $R_{b} \leqslant r \leqslant R_{d}$. La sphère de Gauss englobe tout le bulbe et rien d'autre (le disque
est vide) : $M_{int} = M_{b}$. D'où

$\vec{g}(r) = -\frac{GM_{b}}{r^{2}} u\hat_{r} (R_{b} \leqslant r \leqslant R_{d})$

Le champ est continu en $r = R_{b}$, où les deux expressions valent $-GM_{b}/R_{b}^{2}$.

Vitesse circulaire. Pour une étoile en mouvement circulaire uniforme de rayon $r$, la projection
radiale du principe fondamental de la dynamique donne, comme en question 14, $v_{0}^{2}/r = \vert g(r)\vert$, soit

$\surd \surd$
$v_{0}(r) = r \frac{GM_{b}}{R^{3}} (r \leqslant R_{b}), v_{0}(r) = \frac{GM_{b}}{r} (R_{b} \leqslant r \leqslant R_{d})$

$b$

$\sqrt{GM_{b}/R_{b}}$
Les deux expressions se raccordent en $r = R_{b}$ à la valeur maximale $v_{max} =$ .

$\sqrt{GM_{b}/R_{b}}$
$v_{max} =$

$)$
$(r_{0} \sqrt{r}$
$v v0 \propto 1/$ **(képlérien)**
$v_{0} \propto r$

$R_{b} R_{d}$
$r$

Figure 9: Courbe de rotation prévue par le modèle bulbe seul » : croissance linéaire dans le bulbe
(rotation en bloc), décroissance képlérienne en $1/\surd^{\frac{«}{r}}$ dans le disque, avec un maximum en $r = R_{b}$.

Domaine képlérien. Les lois de Kepler décrivent le mouvement d'un point matériel dans le champ
newtonien d'une masse ponctuelle. Pour $r \geqslant R_{b}$, le champ vaut $-GM_{b}/r^{2} u\hat_{r}$ : c'est exactement celui
d'un point matériel de masse $M_{b}$ placé en $T$. **C'est donc le disque,** $R_{b} \leqslant r \leqslant R_{d}$**, qui suit les lois**
$2 \Bigl( \Bigr)^{2} 3$
**de Kepler** ; on y vérifie d'ailleurs $\tau = \frac{2\pi r}{v0} = \frac{4\pi^{2}r^{3}}{GM_{b}} \propto r$ . À l'intérieur du bulbe, au contraire, le

$\sqrt{R^{3}/(GM )}$
champ est proportionnel à $r$ (champ « d'oscillateur harmonique ») : la période $\tau = 2\pi b b$
y est la même pour toutes les orbites, le bulbe tourne en bloc, et la troisième loi de Kepler n'y est
pas vérifiée. $\square$

**Commentaire du correcteur.** L'étude des symétries n'est pas un ornement : c'est elle qui
autorise à sortir $g$ de l'intégrale de flux, et son absence rend le calcul infondé. Deuxième point de
rigueur, la masse intérieure : pour $r \leqslant R_{b}$ elle croît comme $r^{3}$, ce qui donne le champ linéaire —
écrire $M_{int} = M_{b}$ partout est l'erreur qui aplatit la courbe et fait disparaître le maximum. Troisième
point : la question demande de tracer l'allure, donc d'indiquer sur les axes le point $R_{b}$, la valeur
$v_{max}$, et le comportement asymptotique décroissant — un tracé sans repère ne montre rien. Enfin
la justification képlérienne doit s'appuyer sur la forme du champ (identique à celui d'une masse
ponctuelle) et non sur une simple ressemblance de la courbe.

**Question 17**

**Stratégie.** Le passage de la forme intégrale à la forme locale se fait par le théorème de Green-
Ostrogradski, rappelé en annexe, en exploitant le fait que l'égalité vaut pour tout volume. Le champ
dans le halo se déduit ensuite de la vitesse constante, et la divergence en coordonnées sphériques
(fournie par l'énoncé) donne $\mu(r)$.
**Rédaction.** Forme locale du théorème de Gauss. Soit $V$ un volume quelconque, de frontière
fermée $S$. Le théorème de Gauss gravitationnel (question 15) et le théorème de Green-Ostrogradski
donnent respectivement

$\oint_{S}\oint \oint_{S}\oint$
$\vec{g} \cdot d\vec{S} = -4\pi GM_{int} = -4\pi G\int\int_{V}\int \mu dV, \vec{g} \cdot d\vec{S} = \int\int_{V}\int div\vec{g} dV.$

Donc, pour tout volume $V$ ,
$\int\int_{V}\int (div\vec{g} + 4\pi G\mu)dV = 0.$

Cette égalité valant quel que soit $V$ , l'intégrande — supposé continu — est identiquement nul (sinon,
en un point où il serait non nul, il garderait son signe sur une petite boule autour de ce point, dont
l'intégrale serait alors non nulle). D'où, en tout point de l'espace,

$div\vec{g} = -4\pi G\mu$

Masse volumique du halo. Dans le halo, les étoiles décrivent des cercles de vitesse $v_{1}$ constante.
C'est précisément ce plateau qui est inco patible avec le modèle « bulbe seul » de la question 16,
dont la courbe de rotation décroît en $1/\surd^{\frac{m}{r}}$ :

**modèle « bulbe seul » (Q16)**
n
oi **observation :** $v0 = v1$ **constante**
t
at
or **plateau observé** $\Rightarrow$ **masse manquante**
e $v1$
d
ess
eti
v

$R_{b} R_{d}$
$r$

Figure 10: Le désaccord qui impose le halo. Le modèle « bulbe seul » (trait plein) prédit une décroissance képlérienne au-delà de $R_{b}$ ; les observations donnent au contraire une vitesse $v_{1}$ indépendante
de $r$ (tirets). C'est l'écart entre les deux courbes que la masse volumique $\mu(r)$ calculée ci-dessous
vient combler.

La projection radiale du principe fondamental de la dynamique donne $v_{1}^{2}/r = \vert g(r)\vert$, et le champ est
centripète :
$2$
$\vec{g}(r) = -\frac{v_{1}}{r} u\hat_{r}.$

La divergence en coordonnées sphériques d'un champ purement radial (formulaire de l'énoncé) se
réduit à
$\bigl( 2 \bigr) 2 2$
$div\vec{g} = \frac{1}{r^{2}} \frac{\partial r g_{r}}{\partial r} = \frac{1}{r^{2}} \frac{\partial}{\partial r} \bigl(-v_{1}r\bigr) = -\frac{v_{1}}{r^{2}}.$

$2$
En identifiant avec la forme locale, $-\frac{v_{1}}{r^{2}} = -4\pi G\mu(r)$, soit

$2$
$\mu(r) = \frac{v_{1}}{4\pi Gr^{2}} (R_{b} \leqslant r \leqslant R_{h})$

Contrôle par analyse dimensionnelle. Cherchons $\mu$ sous la forme $\mu = k v_{1}^{a}G^{b}r^{c}$ avec $k$ sans
dimension. Avec $[\mu] = M L^{-3}$, $[v_{1}] = LT^{-1}$, $[G] = M^{-1}L^{3}T^{-2}$, $[r] = L$ :

masse : $- b = 1;$ temps : $- a - 2b = 0;$ longueur : $a + 3b + c = -3.$

La première donne $b = -1$, la deuxième $a = -2b = 2$, la troisième $c = -3-a-3b = -3-2+3 = -2$.
Donc $2$
$\mu \sim \frac{v_{1}}{Gr^{2}},$

qui est bien le résultat obtenu, au préfacteur numérique $1/4\pi$ près — inaccessible à l'analyse dimensionnelle, comme il se doit. $\square$

**Commentaire du correcteur.** La faute la plus fréquente sur ce type de passage intégral $\rightarrow$
local est d'oublier la phrase « ceci étant vrai pour tout volume » : sans elle, on ne peut pas identifier
les intégrandes, et le raisonnement n'est pas une démonstration. Deuxième piège : l'expression de la
divergence en sphériques comporte le facteur $r^{2}$ à l'intérieur de la dérivée ; écrire $div\vec{g} = \partial g_{r}/\partial r$
donne $+v_{1}^{2}/r^{2}$ et une masse volumique négative. Troisième piège : le signe du champ — $\vec{g}$ est
centripète, donc $g_{r} < 0$ ; si l'on écrit $g_{r} = +v_{1}^{2}/r$, on obtient $\mu < 0$, absurdité qu'un simple
contrôle de signe détecte. Enfin, la vérification dimensionnelle demandée doit être menée comme une
résolution de système, pas comme une vérification a posteriori de la formule déjà trouvée.

**Question 18**

**Stratégie.** La masse du halo est l'intégrale de $\mu(r)$ sur la couronne sphérique comprise entre $R_{b}$ et
$R_{h}$ ; le $1/r^{2}$ de $\mu$ compense exactement le $r^{2}$ de l'élément de volume, ce qui rend le calcul immédiat.
La comparaison se fait ensuite avec la masse visible $M_{b}$.
**Rédaction.** Le halo occupe la couronne sphérique $R_{b} \leqslant r \leqslant R_{h}$ ; par symétrie sphérique, on
découpe en coquilles d'épaisseur $dr$, de volume $dV = 4\pi r^{2}dr$ :

$M_{h} = \int_{R_{b}}^{R_{h}} \mu(r)4\pi r dr = \int_{R_{b}}^{R_{h}} \frac{v_{1}}{4\pi Gr^{2}} 4\pi r dr = \frac{v_{1}}{G}\int_{R_{b}}^{2 R_{h}} dr,$
$2 2 2$

soit
$2$
$M_{h} = \frac{v_{1}}{G} (R_{h} - R_{b})$

Application numérique. $v_{1} = 200 km \cdot s^{-1} = 2 \times 10^{5} m \cdot s^{-1}$, donc $v_{1}^{2} = 4 \times 10^{10} m^{2} \cdot s^{-2}$ ;
$R_{h} - R_{b} = 100 - 2 = 98 kpc \simeq 1 \times 10^{2} kpc = 1 \times 10^{2} \times 10^{3} \times 3 \times 10^{16} = 3 \times 10^{21}$ m. Alors

$M_{h} = \frac{4 \times 10^{10} \times 3 \times 10^{21}}{6,7 \times 10^{-11}} = \frac{1,2 \times 10^{32}}{6,7 \times 10^{-11}} \simeq 1,8 \times 10^{42} kg,$

soit, en masses solaires ( $M_{\odot} = 2 \times 10^{30}$ kg),

$M_{h} \simeq 9 \times 10^{11} M_{\odot}$

Proportion de la masse galactique. La masse visible est essentiellement celle du bulbe, $M_{b} =$
$2 \times 10^{11}M_{\odot}$, le trou noir ( $4 \times 10^{6}M_{\odot}$) étant totalement négligeable. La masse totale vaut donc

$M_{tot} = M_{h} + M_{b} + M_{T} \simeq (9 + 2) \times 10^{11} = 1,1 \times 10^{12} M_{\odot},$

et la fraction de matière noire

$\frac{M_{h}}{M_{tot}} = \frac{9}{11} \simeq 0,8 =\Rightarrow$ la matière noire représente environ $80 \%$ de la masse galactique

$\square$

**Commentaire du correcteur.** Le calcul d'intégrale est court, mais il faut écrire l'élément de
volume $4\pi r^{2}dr$ et dire d'où il vient (symétrie sphérique, découpage en coquilles) : c'est là que se joue
la simplification. Ne pas oublier la borne inférieure $R_{b}$ — même si, avec $R_{h} = 100$ kpc et $R_{b} = 2$
kpc, elle ne change pas le résultat à un chiffre significatif, l'énoncé précise que le halo « s'étend de $R_{b}$
à $R_{h}$ ». Piège de conversion : $1kpc = 10^{3} pc = 3 \times 10^{19}$ m, et non $3 \times 10^{16}$ m. Enfin, le pourcentage
doit être rapporté à la masse totale (noire + visible) et non à la seule masse visible, ce qui donnerait
$450 \%$ — un chiffre qui ne veut rien dire ici.

**Question 19**

**Stratégie.** La séquence principale est une droite en échelle log-log : sa pente donne l'exposant
$\beta_{0}$ et son ordonnée à l'origine donne $log \alpha_{0}$. On relève deux points extrêmes de la droite tracée,
pour minimiser l'erreur de lecture. L'efficacité de formation stellaire se mesure ensuite par le taux
spécifique $\dot{m}/m$.
**Rédaction.** Lecture du graphe. La relation $\dot{m} = \alpha_{0}m^{\beta0}$ équivaut, en logarithme décimal, à

$log \dot{m} = log\alpha_{0} + \beta_{0} log m,$

c'est-à-dire à une droite de pente $\beta_{0}$ et d'ordonnée à l'origine $log \alpha_{0}$ dans les axes de la figure 6. On
relève sur la droite « séquence principale » ses deux extrémités :

$log m = 9,0 \Rightarrow log \dot{m} = -0,8; log m = 12,0 \Rightarrow log \dot{m} = +1,6.$

D'où
$\beta_{0} = \frac{1,6 - (-0,8)}{12,0 - 9,0} = \frac{2,4}{3,0} = 0,8,$

$log \alpha_{0} = log\dot{m} - \beta_{0} log m = -0,8 - 0,8 \times 9,0 = -8,0 =\Rightarrow \alpha_{0} = 10^{-8}.$

L'équation différentielle vérifiée par $m(t)$ est donc

$\frac{dm}{dt} = \alpha_{0} m^{\beta0}$ avec $\beta_{0} = 0,8$ et $\alpha_{0} = 10^{-8}$

$-1 0,2 -1$
les unités étant celles du graphe : $m$ en $M_{\odot}$, $\dot{m}$ en $M_{\odot}\cdot$ an , donc $\alpha_{0}$ en $M_{\odot} \cdot$ an .
Efficacité de la formation stellaire. L'efficacité ne se mesure pas par $\dot{m}$ — qui croît trivialement
avec la taille de la galaxie — mais par le taux spécifique, c'est-à-dire le taux de formation rapporté
à la masse déjà présente :
$\frac{m\dot}{m} = \alpha_{0} m^{\beta0-1} = \alpha_{0} m^{-0,2}.$

Comme $\beta_{0}-1 = -0,2 < 0$, cette fonction est strictement décroissante de $m$ : à masse plus faible, une
galaxie fabrique chaque année une plus grande fraction de sa propre masse en étoiles nouvelles. **La**
**création d'étoiles est donc plus efficace dans les galaxies les moins massives.** Autrement
dit, le temps caractéristique de doublement $m/\dot{m} = m^{0,2}/\alpha_{0}$ croît avec $m$.

Condition d'inversion. Le sens de variation s'inverse lorsque l'exposant $\beta_{0} - 1$ devient positif :

$\beta_{0} > 1$

( $\beta_{0} = 1$ étant le cas limite d'une efficacité indépendante de la masse). $\square$

**Commentaire du correcteur.** Tout repose sur la lecture graphique, et la lecture graphique se
fait sur les extrémités du tracé, pas sur deux points voisins du milieu du nuage : sur trois décades
l'incertitude sur la pente est divisée d'autant. Deuxième point : l'ordonnée à l'origine de la droite
est $log \dot{m}$ en $log m = 0$, qui est hors du graphe — il faut donc l'extrapoler par le calcul, et non lire
une valeur inexistante. Troisième point, le plus discriminant : l'efficacité est le taux spécifique $\dot{m}/m$,
et non $\dot{m}$. Une copie qui compare les $\dot{m}$ conclut exactement le contraire de l'énoncé (les galaxies
massives forment plus d'étoiles en valeur absolue), et se retrouve à devoir contredire l'affirmation
que la question demande de justifier. Enfin, $\alpha_{0}$ a une dimension : le préciser évite l'illusion d'un «
nombre pur ».

**Question 20**

**Stratégie.** L'équation $\dot{m} = \alpha_{0}m^{\beta0}$ est à variables séparables : on sépare, on intègre entre $0$ et $t$, on
inverse. Le temps caractéristique $\tau_{0}$ apparaît naturellement en factorisant $m_{0}$ dans la solution.
**Rédaction.** Résolution. $m$ est une masse strictement positive, donc on peut diviser par $m^{\beta0} /= 0$
:
$\frac{dm}{m^{\beta0}} = \alpha_{0} dt.$

Comme $\beta_{0} = 0,8 /= 1$, une primitive de $m^{-\beta0}$ est $m^{1-\beta0}/(1 - \beta_{0})$. En intégrant entre l'instant $0$ (où
$m = m_{0}$) et l'instant $t$ (où $m = m(t)$) :

$1_{-\beta0} 1-\beta_{0} \Bigl[ \Bigr]$
$\frac{m(t) - m_{0}}{1 - \beta_{0}} = \alpha_{0}t =\Rightarrow m(t) = m_{0} 1 + \frac{(1 - \beta_{0})\alpha_{0}}{1-\beta0 m} t .$
$1-\beta_{0} 1-\beta0$

$0$

Posons
$1-\beta0$
$\tau_{0} = \frac{m_{0}}{(1 - \beta_{0})\alpha_{0}} = \frac{m_{0}}{(1 - \beta_{0})m\dot (0)}$

qui est bien homogène à un temps. Comme $1 - \beta_{0} = 0,2 > 0$, on élève à la puissance $1/(1 - \beta_{0}) = 5$
:
$\bigl( \bigr)^{\frac{1}{1-\beta0}} \bigl( \bigr)^{5}$
$m(t) = m_{0} 1 + \frac{t}{\tau_{0}} = m_{0} 1 + \frac{t}{\tau_{0}}$

Régimes limites.
• $t \ll \tau_{0}$ : le développement limité $(1 + u)^{5} \simeq 1 + 5u$ pour $u \ll 1$ donne

$\bigl( \bigr) \beta_{0}$
$m(t) \simeq m_{0} 1 + \frac{5t}{\tau_{0}} = m_{0} + \alpha_{0}m_{0} t,$

$-1 \beta0-1 \beta0-1$
en utilisant $5/\tau_{0} = (1-\beta_{0}) \alpha_{0}m_{0} \times(1-\beta_{0}) = \alpha_{0}m_{0}$ . La croissance est linéaire : la galaxie
est encore trop peu modifiée pour que son taux de formation évolue, $\dot{m} \simeq \dot{m}(0)$ reste constant.
• $t \gg \tau_{0}$ : $m(t) \simeq m_{0} (t/\tau_{0})$ , croissance en loi de puissance très raide (le taux de formation nourrit
$5$
la masse, qui nourrit à son tour le taux : la croissance s'auto-accélère). Le modèle ne diverge
cependant pas en temps fini, puisque $1 - \beta_{0} > 0$.

$32 m/m_{0} = (1 + t/\tau_{0})^{5}$
régime linéaire $t \ll \tau_{0}$

$0$
$m$
$/$
$m$

$6$

$1$
$0 0.5 1$
$t/\tau_{0}$

Figure 11: Croissance de la masse stellaire prédite par le modèle. Tangente à l'origine de pente $\dot{m}(0)$
(régime linéaire), puis emballement en loi de puissance $t^{5}$ pour $t \gtrsim \tau_{0}$.

Commentaire. L'ordre de grandeur de $\tau_{0}$ éclaire le modèle. Pour une galaxie de $m_{0} = 10^{10}M_{\odot}$
(valeur typique de la figure 6), $\dot{m}(0) = 10^{-8} \times (10^{10})^{0,8} = 10^{-8} \times 10^{8} = 1 M_{\odot}\cdot$ a $n^{-1}$, donc

$\tau_{0} = \frac{10^{10}}{0,2 \times 1} = 5 \times 10^{10} ans,$

soit environ quatre fois l'âge de l'Univers ( $13,8 \times 10^{9}$ ans). Une galaxie réelle n'a donc jamais quitté
le régime linéaire : le modèle prévoit une croissance quasi uniforme de la masse stellaire depuis la
formation de la galaxie, et un taux de formation d'étoiles qui augmente lentement au cours du temps.
La question 22 confrontera cette prédiction à l'observation. $\square$

**Commentaire du correcteur.** Trois précautions. D'abord justifier la séparation des variables :
on divise par $m^{\beta0}$, ce qui suppose $m /= 0$ — vrai ici puisque $m(0) = m_{0} > 0$ et que $m$ croît. Ensuite ne
pas oublier la constante d'intégration en intégrant entre les bornes $0$ et $t$ : une primitive « à constante
près » suivie d'une identification bâclée est la source d'erreur habituelle. Enfin, la question dit «
On montrera notamment l'existence de deux régimes limites liés à une durée caractéristique $\tau_{0}$ à
introduire » : la copie doit définir $\tau_{0}$ explicitement, vérifier son homogénéité, et donner les deux
comportements asymptotiques avec leur développement limité — l'énoncer sans le calcul ne suffit
pas. Le tracé doit porter la tangente à l'origine, qui matérialise le premier régime.

**Question 21**

**Stratégie.** La relation approchée fournie relie $z$ à $\Delta t$ ; elle est valable pour $z > 1$, ce qui est le cas
de $z = 2$. On l'inverse, puis on évalue $1/H_{0}$ en unités SI avant de convertir en années.
**Rédaction.** La relation donnée, $\frac{1}{1 + z} \simeq \frac{3}{4} (H_{0}\Delta t)$ , est valable pour $z > 1$ : elle s'applique
$2/3$

donc à $z = 2$. On l'inverse :
$2_{/3} \bigl[ \bigr]^{3/2}$
$(H_{0}\Delta t) = \frac{4}{3(1 + z)} =\Rightarrow \Delta t = \frac{1}{H_{0}} \frac{4}{3(1 + z)} .$

Pour $z = 2$, $1 + z = 3$ et $\frac{4}{3 \times 3} = \frac{4}{9}$, dont la puissance $3/2$ se calcule exactement :

$\bigl( \bigr)^{3/2} \Bigl(\bigl( \bigr)^{2}\Bigr)^{3/2} \bigl( \bigr)^{3}$
$\frac{4}{9} = \frac{2}{3} = \frac{2}{3} = \frac{8}{27} \simeq 0,30.$

Évaluation de $1/H_{0}$. $H_{0} = 70 km \cdot s^{-1} \cdot Mpc^{-1} = \frac{7 \times 10^{4} m \cdot s^{-1}}{10^{6} \times 3 \times 10^{16} m} = \frac{7 \times 10^{4}}{3 \times 10^{22}} \simeq 2,3 \times$

$10^{-18} s^{-1}$, donc
$\frac{1}{H_{0}} \simeq 4,3 \times 10^{17} s = \frac{4,3 \times 10^{17}}{3 \times 10^{7}} ans \simeq 1,4 \times 10^{10} ans.$

Finalement

$\Delta t \simeq 0,30 \times 1,4 \times 10^{10} \simeq 4,3 \times 10^{9} ans =\Rightarrow \Delta t \simeq 4$ milliards d'années

Les mesures effectuées à $z = 2$ portent donc sur des galaxies telles qu'elles étaient environ $4$ milliards
d'années après le Big Bang, soit près de $10$ milliards d'années avant aujourd'hui. $\square$

**Commentaire du correcteur.** Le calcul est faisable sans calculatrice à condition de voir que
$4/9 = (2/3)^{2}$, ce qui rend l'exposant $3/2$ trivial : $(2/3)^{3} = 8/27$. Toute tentative d'évaluation
numérique brute de $0,444^{1,5}$ est une perte de temps. Deux contrôles utiles : $1/H_{0} \simeq 1,4 \times 10^{10}$ ans
est du même ordre que l'âge de l'Univers, ce qui est rassurant ; et $\Delta t(z = 2) \simeq 4$ Ga est bien inférieur
à $13,8$ Ga, comme il se doit puisque $z$ plus grand signifie plus tôt. On remarquera d'ailleurs que la
relation appliquée à $z = 0$ donnerait $\Delta t = (4/3)^{3/2}/H_{0} \simeq 22$ Ga, en contradiction avec les $13,8$ Ga
annoncés : c'est normal, l'énoncé restreint explicitement la formule à $z > 1$. Le signaler est un bon
réflexe ; l'utiliser hors de son domaine serait une faute.

**Question 22**

**Stratégie.** La figure 7 superpose les deux séquences principales, à $z = 2$ et $z = 0$. En échelle
logarithmique, un rapport constant se lit comme un décalage vertical constant : il suffit de mesurer
cet écart, à masse donnée, pour obtenir le facteur d'évolution.
**Rédaction.** Lecture. Les deux séquences de la figure 7 sont des droites de même pente ( $0,8$,
inchangée : la loi $\dot{m} \propto m^{0,8}$ reste valable), décalées verticalement d'une quantité constante. On
relève, à masse fixée :

$log m = 9,0 : log \dot{m}(z = 2) \simeq +0,7, log \dot{m}(z = 0) \simeq -0,8;$

$log m = 12,0 : log\dot{m}(z = 2) \simeq +3,0, log \dot{m}(z = 0) \simeq +1,6.$

L'écart vaut $\Delta log \dot{m} \simeq 1,5$ à la première extrémité et $\Delta log \dot{m} \simeq 1,4$ à la seconde : il est constant à
la précision de lecture près, ce qui confirme que le décalage ne dépend pas de la masse. En retenant
$\Delta log \dot{m} \simeq 1,5$, le rapport des taux de formation d'étoiles à masse égale vaut

$\frac{m\dot (z = 2)}{m\dot (z = 0)} = 10^{\Delta log\dot{m}} = 10^{1,5} \simeq 30.$

À masse stellaire égale, le taux de formation d'étoiles a été divisé par environ $30$ entre
$z = 2$ et $z = 0$.

(Autrement dit $\alpha_{0}$ a été divisé par $30$ en $10$ milliards d'années, $\beta_{0}$ restant inchangé.)
Explication proposée. Le modèle de la question 20 prévoyait l'inverse : à masse croissante, $\dot{m}$
devait croître. L'observation le dément, ce qui signifie que le taux de formation d'étoiles n'est pas
gouverné par la masse stellaire déjà formée, mais par la réserve de gaz froid disponible. Or, comme
l'indique le préambule de la partie II.B, cette réserve est alimentée par les filaments de la toile
cosmique, en compétition avec l'expansion de l'Univers :
• l'expansion dilue la matière et éloigne les réservoirs : le taux d'accrétion de gaz frais sur les galaxies
décroît avec le temps ;
• le gaz déjà présent a été en grande partie consommé — converti en étoiles, il n'est plus disponible
pour en former de nouvelles ;
• à $z = 2$, les galaxies étaient donc dans une phase de forte alimentation, tandis qu'aujourd'hui elles
vivent sur un réservoir appauvri.
La formation stellaire cosmique est ainsi un phénomène qui a culminé dans le passé et décline depuis
: le modèle purement local $\dot{m} = \alpha_{0}m^{\beta0}$ décrit correctement la dépendance en masse à une époque
donnée, mais pas l'évolution temporelle, qui exige de tenir compte de l'approvisionnement extérieur.
$\square$

**Commentaire du correcteur.** La lecture doit être faite à masse fixée : la question porte sur
l'évolution du taux, pas sur celle des galaxies elles-mêmes (qui, en gagnant de la masse, se déplacent
aussi le long de la séquence). Vérifier que l'écart est le même aux deux extrémités du graphe est
un contrôle rapide qui valide la lecture et autorise à parler d'un facteur unique. Piège numérique
: le graphe donne un écart de logarithmes, donc un facteur $10^{1,5} \simeq 30$, et non « une différence
de $1,5M_{\odot}$/an ». Enfin, l'explication demandée doit s'appuyer sur les éléments fournis par l'énoncé
lui-même (compétition entre expansion et gravitation, apport de matière par la toile cosmique,
consommation dans les étoiles déjà formées) : c'est la seule manière de rester dans le cadre du sujet,
et cela suffit à construire une réponse complète.

**Bilan.** Les deux parties se répondent : la première montre comment on mesure une galaxie sans la
résoudre (une extinction de contraste vaut une image), la seconde comment on pèse ce qu'on ne voit
pas (une vitesse constante vaut une masse). Dans les deux cas, la physique tient dans un écart entre
une prédiction simple et une observation : $200 km \cdot s^{-1}$ au lieu de $1$, un taux de formation divisé par
$30$ au lieu de croître. C'est cet écart, et non la formule, qui porte la découverte.
