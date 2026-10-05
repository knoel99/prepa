# X–ENS 2026 – Physique MPI (Épreuve nř5, filière MPI)

Corrigé rédigé : Déviation d'un astéroïde par percussion (mission DART)

Copie exemplaire

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

**Fil directeur.** Le problème suit la mission DART de défense planétaire. La partie I estime, par
lecture de graphe et lois de Kepler, l'orbite de l'astéroïde Didymos. La partie II calcule, par deux
méthodes complémentaires (énergie potentielle effective, puis constantes du mouvement), l'impulsion
radiale à donner à la sonde pour que son aphélie rejoigne le périhélie de Didymos. La partie III modélise
le moteur ionique comme un condensateur plan siège d'une charge d'espace (loi de Child-Langmuir).
La partie IV exploite la courbe de luminosité pour remonter aux tailles, à la masse volumique, puis
interprète l'effet de l'impact sur l'orbite du satellite Dimorphos.
**Consigne de l'énoncé :** « On se contentera de réponses courtes. » La concision est ici barémée :
chaque phrase doit porter un argument.
Aucun rapport de jury n'étant fourni, les commentaires ne citent aucune statistique et signalent les
pièges par mes soins.
## I – Orbite de Didymos autour du Soleil

**Question 1**

**Stratégie.** La planéité du mouvement est une conséquence directe du caractère central de la force
; on invoque la conservation du moment cinétique.
**Rédaction.** La force gravitationnelle exercée par le Soleil sur l'astéroïde est centrale : elle est
constamment dirigée vers le Soleil, pris comme origine. Son moment en ce point est donc nul, et
le théorème du moment cinétique donne $\frac{dL\vec_{O}}{dt} = \vec{0}$, soit $\vec{L}_{O} = \vec{r} \wedge m\vec{v} =$ cste. Le vecteur position
$--\rightarrow$

$\vec{r}$ reste perpendiculaire au vecteur constant $\vec{L}_{O}$ : le mouvement s'effectue dans le plan fixe passant
par le Soleil et orthogonal à $\vec{L}_{O}$. $\square$

**Commentaire du correcteur.** Piège classique : invoquer « la loi des aires » comme un principe
premier ; c'est une conséquence de la conservation du moment cinétique, elle-même conséquence du
caractère central. Il faut nommer le théorème du moment cinétique et vérifier que le moment de la
force est nul.

**Question 2**

**Stratégie.** La distance lue est Terre–Didymos, non Soleil–Didymos : la séparation maximale
s'obtient quand le Soleil est aligné entre les deux corps.
**Rédaction.** Notons $r_{min}$ et $r_{max}$ les distances Soleil–Didymos au périhélie et à l'aphélie, et $d_{max}$
la distance Terre–Didymos maximale (toutes trois absentes de l'énoncé). La séparation maximale

correspond à Didymos à son aphélie, aligné avec la Terre de part et d'autre du Soleil :

$d_{max} = r_{0} + r_{max}.$

La figure 1 donne $d_{max} \simeq 3,3r_{0}$, d'où $r_{max} \simeq 2,3r_{0}$. Le demi-grand axe est la demi-somme des
distances extrêmes au Soleil :
$a = \frac{r_{min} + r_{max}}{2} = \frac{1,01r_{0} + 2,3r_{0}}{2} \simeq 1,66r_{0} ($ soit $\approx 1,7$ UA$).$

**Commentaire du correcteur.** Erreur à éviter : confondre distance Terre–Didymos et distance
Soleil–Didymos, et lire directement $r_{max} = 3,3r_{0}$. Il faut retrancher $r_{0}$.

**Question 3**

**Stratégie.** Troisième loi de Kepler sous sa forme « années–UA ».
**Rédaction.** La troisième loi de Kepler $T^{2} = \frac{4\pi^{2}}{GM_{\odot}} a^{3}$, appliquée aussi à la Terre ( $T_{\oplus} = 1$ an,

$a_{\oplus} = r_{0}$), donne

$\bigl( \bigr)^{2} \bigl( \bigr)^{3} \bigl( \bigr)^{3/2} 3_{/2}$
$\frac{T}{1 an} = \frac{a}{r_{0}} =\Rightarrow T = \frac{a}{r_{0}}$ an $\simeq 1,66$ an $\simeq 2,1$ ans $.$

**Commentai du correcteur.** Le calcul sans calculatrice se mène bien : $1,66^{2} \approx 2,76$, donc
$1,66^{3} \approx 4,6$, et $\surd^{\frac{re}{4,6}} \approx 2,1$. Attention à ne pas arrondir $a$ à $1,6$ avant l'élévation à la puissance $3/2$

: on trouverait $2,0$.

**Question 4**

**Stratégie.** On confronte $T$ à la périodicité observable sur la figure via la période synodique Terre–
Didymos.
**Rédaction.** Les rapprochements (minima de la distance) se reproduisent chaque fois que la
Terre « rattrape » Didymos, c'est-à-dire à la période synodique $P_{syn}$ définie par

$\frac{1}{P_{syn}} = \frac{1}{T_{\oplus}} - \frac{1}{T}.$

La figure montre des minima régulièrement espacés d'environ $2$ ans, soit $P_{syn} \simeq 2$ ans. On en déduit

$\frac{1}{T} = \frac{1}{T_{\oplus}} - \frac{1}{P_{syn}} \simeq 1 - \frac{1}{2} = 0,5$ a $n^{-1} =\Rightarrow T \simeq 2$ ans$,$

en accord avec l'estimation de la question 3. $\square$

**Commentaire du correcteur.** Piège : lire l'espacement des minima les plus profonds (qui
traduisent une quasi-résonance et se répètent sur $\sim 20$ ans), et non celui des rapprochements
ordinaires. Toute lecture donnant $P_{syn} \approx 2$ ans et concluant à la cohérence était valorisée.
## II – Orbite de DART autour du Soleil

**Question 5**

**Réd** la même orbite circulaire que la Terre, à $r_{0}$, DART a la vitesse de la Terre :
$\frac{action. Placé sur}{v = 30 km \cdot s^{-1}}$
$v =$ .
$\frac{0}{Commentaire du}$
**correcteur.** Question de mise en route.

**Question 6**

**Stratégie.** L'impulsion est radiale (dirigée vers le Soleil) : elle ne modifie ni $r$ ni la vitesse
orthoradiale.
**Rédaction.** Au moment de l'impulsion, la position ( $r = r_{0}$) et la composante orthoradiale de la
vitesse ( $v_{\theta} = v_{0}$) sont inchangées ; seule apparaît une composante radiale $v_{1}$. Le moment cinétique
$\vec{L} = mr v_{\theta} \vec{e}_{z}$ conserve donc sa valeur :
$\Delta\vec{L} = \vec{0} .$

(De façon cohérente, l'impulsion étant radiale, elle passe par le Soleil et son moment y est nul.)
**Commentaire du correcteur.** Il faut argumenter par $L = mrv_{\theta}$ inchangé, ou par le moment
nul d'une force radiale — les deux justifient $\Delta\vec{L} = \vec{0}$.

**Question 7**

**Stratégie.** L'énergie ne change que par le terme cinétique radial ajouté ; on relie ensuite $a$ à $E$ par
$E = -\frac{GM_{\odot}m}{2a}$.

**Ré .** La position étant inchangée, l'énergie potentielle ne varie pas ; la vitesse passe de
$\frac{daction}{v^{2} + v^{2}}$
$v_{0}$ à $\sqrt{mv^{2}}_{0 1}$, d'où
$\Delta E = \frac{1}{2}m\bigl(v_{0}^{2} + v_{1}^{2}\bigr) - \frac{1}{2}mv_{0}^{2} = \frac{1}{2} 1 > 0.$

Avec $E = -\frac{GM_{\odot}m}{2a}$ et l'orbite initiale circulaire ( $a_{0} = r_{0}$, $E_{0} = -\frac{1}{2}mv_{0}^{2}$, en utilisant $GM_{\odot} = v_{0}^{2}r_{0}$)

:
$\bigl( 2\bigr) 2 \bigl( \bigr)^{2}$
$a = \frac{a_{0}}{1 + \Delta E/E_{0}} = \frac{r_{0}}{1 - v^{2}/v^{2}} \simeq r_{0} 1 + \frac{v_{1}}{v^{2}} =\Rightarrow \Delta a \simeq r_{0} \frac{v_{1}}{v^{2}} = r_{0} \frac{v_{1}}{v_{0}} .$

$1 0 0 0$

**Commentaire du correcteur.** Point subtil : l'impulsion étant radiale, la variation d'énergie
est quadratique en $v_{1}$ ; il n'y a donc pas de terme linéaire pour $\Delta a$, dont la variation est du second
ordre en $v_{1}/v_{0}$. L'énoncé demande « la variation du demi-grand axe au premier ordre en $\vert v_{1}\vert/v_{0}$, en
négligeant les corrections du second ordre » : au premier ordre strict cette variation est nulle, et le
premier terme non nul, $\Delta a = r_{0}(v_{1}/v_{0})^{2}$, est justement du second ordre — c'est lui que l'on retient.

**Question 8**

**Stratégie.** On sépare l'énergie cinétique en parts radiale et orthoradiale, cette dernière se réécrivant
en potentiel effectif via $L$ constant.
**Rédaction.** L'énergie mécanique s'écrit, avec $L = mr^{2}\dot{\theta}$ constant,

$E = \frac{1}{2}m\dot{r}^{2} + \frac{L^{2}}{2mr^{2}} - \frac{GM_{\odot}m}{r} .$

$\{ E_{p,}\}_{e}\{_{ff(r)} \}$

Pour l'orbite de DART, $L = mr_{0}v_{0}$ et $GM_{\odot} = v_{0}^{2}r_{0}$, d'où

$2 2 2$
$E_{p,eff}(r) = \frac{mv_{0}r_{0}}{2r^{2}} - \frac{mv_{0}r_{0}}{r} .$

**Commentaire du correcteur.** Bien justifier que le terme centrifuge provient de $\frac{1}{2}mr^{2}\dot{\theta}^{2} =$
$L^{2}/(2mr^{2})$ ; c'est l'usage de la constante $L$ qui ramène le mouvement à une dimension.

**Question 9**

**Stratégie.** L'orbite circulaire correspond à un extremum (minimum) du potentiel effectif : $\dot{r} \equiv 0$.
**Rédaction.** L'orbite circulaire est le point d'équilibre du mouvement radial : $E_{p,eff}^{\prime}(r) = 0$. Or

$\prime 2 2 2 2 \Bigl( \Bigr)$
$E_{p,eff}(r) = -\frac{mv_{0}r_{0}}{r^{3}} + \frac{mv_{0}r_{0}}{r^{2}} = \frac{mv_{0}r_{0}}{r^{2}} 1 - \frac{r_{0}}{r} ,$

qui s'annule en $r = r_{0}$. On retrouve bien le rayon $r_{0}$ de l'orbite circulaire. $\square$

[Figure : voir courbe de $E_{p,eff}$ ci-dessous.]

$E_{p,eff}$ (u.a.)

$r/r_{0}$
$r_{0}$

minimum

Figure 1: Potentiel effectif $E_{p,eff}(r)$ : minimum en $r = r_{0}$ (orbite circulaire), puits autour duquel
oscille $r(t)$ pour une orbite faiblement elliptique.

**Commentaire du correcteur.** Bien préciser qu'il s'agit d'un **minimum** (position d'équilibre
stable), ce qui rend possibles les petites oscillations de la question suivante.

**Question 10**

$\sqrt{E^{\prime\prime} (r_{0})/m}$
**Stratégie.** Petites oscillations autour du minimum : pulsation $\omega = p_{,eff}$ , la masse effective
du mouvement radial valant $m$ (car terme cinétique $\frac{1}{2}m\dot{r}^{2}$).

**Rédaction.**

$\prime\prime 2 2 2 \prime\prime 2 2 2$
$E_{p,eff}(r) = \frac{3mv_{0}r_{0}}{r^{4}} - \frac{2mv_{0}r_{0}}{r^{3}}, E_{p,eff}(r_{0}) = \frac{3mv_{0}}{r^{2}} - \frac{2mv_{0}}{r^{2}} = \frac{mv_{0}}{r^{2}} > 0.$

$0 0 0$
Le mouvement radial obéit à $m\ddot{r}_{1} = -E_{p,eff}^{\prime\prime}(r_{0})r_{1}$, d'où

$\sqrt{\prime\prime}$
$\omega = \frac{E_{p,eff}(r_{0})}{m} = \frac{v_{0}}{r_{0}} .$

**Commentaire du correcteur.** Remarque physique : $\omega = v_{0}/r_{0}$ est exactement la pulsation
orbitale, ce qui reflète le fait que les orbites képlériennes sont fermées (période radiale = période
orbitale).

**Question 11**

**Stratégie.** On compare l'amplitude requise à $r_{0}$.
**Rédaction.** L'aphélie de DART, noté ici $r_{max}^{DART}$ (à ne pas confondre avec l'aphélie $r_{max} = 2,3r_{0}$
de Didymos, Q2), doit valoir le périhélie de Didymos : $r_{max}^{DART} = 1,01r_{0}$. L'amplitude des oscillations

vaut donc $\vert r_{1}\vert_{max} = r_{max}^{DART} - r_{0} = 0,01r_{0}$, soit

$\frac{\vert r_{1}\vert_{max}}{r_{0}} = 0,01 \ll 1.$

L'approximation des petites oscillations est donc pleinement justifiée. $\square$

**Commentaire du correcteur.** Réponse courte attendue ; l'essentiel est de chiffrer $\vert r_{1}\vert/r_{0} =$
$1\%$.

**Question 12**

**Stratégie.** $r_{1}(t) = \frac{v_{1}}{\omega} sin(\omega t)$ : l'amplitude relie $\vert v_{1}\vert$ à $\vert r_{1}\vert_{max}$.

**Rédaction.** Avec $r_{1}(0) = 0$ et $\dot{r}_{1}(0) = v_{1}$, on a $r_{1}(t) = \frac{v_{1}}{\omega} sin(\omega t)$, d'amplitude $\frac{\vert v_{1}\vert}{\omega}$. On impose

$\frac{\vert v_{1}\vert}{\omega} = 0,01r_{0}$, d'où

$\vert v_{1}\vert = 0,01r_{0} \omega = 0,01r_{0} \cdot \frac{v_{0}}{r_{0}} = 0,01v_{0} = 0,3$ km $\cdot s^{-1} = 300$ m $\cdot s^{-1} .$

**Commentaire du correcteur.** Application numérique immédiate ; attention aux unités ( $r_{0}$ se
simplifie).

**Question 13**

**Stratégie.** Deux voies : période des oscillations $2\pi/\omega$, ou Kepler avec $a \simeq r_{0}$.

**Rédaction.** La période de l'oscillation radiale, donc de l'orbite, est

$T_{DART} = \frac{2\pi}{\omega} = \frac{2\pi r_{0}}{v_{0}} \simeq \frac{2\pi \times 1,5 \cdot 10^{11}}{3 \cdot 10^{4}}$ s $\simeq 3,1 \cdot 10^{7}$ s $\simeq 1$ an $.$

**Sans calcul :** le demi-grand axe de DART reste $a \simeq r_{0}$ (correction du second ordre) ; par la troisième
loi de Kepler, sa période est donc, comme celle de la Terre, égale à $1$ an.
**Commentaire du correcteur.** Les deux justifications étaient attendues (calcul et argument
képlérien).

**Question 14**

**Stratégie.** On repère l'instant d'aphélie sur $r_{1}(t) = \frac{v_{1}}{\omega} sin(\omega t)$, et on l'identifie à l'impact ( $t = \frac{3}{4}T$).

**Rédaction.** L'aphélie est le maximum de $r$. Si $v_{1} > 0$ (impulsion vers l'extérieur, à l'opposé
du Soleil), $r_{1}$ croît d'abord et l'aphélie est atteint en $t = T/4$. Si $v_{1} < 0$ (impulsion vers le Soleil),
$r_{1}(t) = \frac{v_{1}}{\omega} sin(\omega t)$ est d'abord négatif (périhélie en $t = T/4$) et le maximum survient en $\omega t = \frac{3\pi}{2}$,

soit $t = \frac{3}{4}T$.
L'impact ayant eu lieu à $t = \frac{3}{4}$ d'année $\simeq \frac{3}{4}T$, l'aphélie est atteint après un tour et demi de quart
de période : l'impulsion était donc dirigée vers le Soleil (DART plonge d'abord vers le Soleil avant
de remonter vers l'aphélie). $\square$

**Commentaire du correcteur.** Piège : oublier que $\frac{3}{4}T$ correspond au **maximum** de $-sin$, donc
à une impulsion initiale rentrante. Un schéma de $r_{1}(t)$ lève toute ambiguïté.

**Question 15**

**Stratégie.** On dérive $\vec{T} = \vec{v} - B\vec{e}_{\theta}$ et on choisit $B$ pour annuler $\frac{dT\vec}{dt}$ (vecteur de Runge-Lenz

déguisé).
**Rédaction.** On a $\frac{d\vec v}{dt} = -\frac{GM_{\odot}}{r^{2}}\vec{e}_{r}$ et $\frac{d\vec e_{\theta}}{dt} = -\dot{\theta}\vec{e}_{r}$. Donc

$\frac{dT\vec}{dt} = -\frac{GM_{\odot}}{r^{2}}\vec{e}_{r} + B\dot{\theta}\vec{e}_{r} = -\frac{GM_{\odot}}{r^{2}} + B\dot{\theta} \vec{e}_{r}.$
$\bigl( \bigr)$

Avec $L = mr^{2}\dot{\theta}$, on a $\dot{\theta} = \frac{L}{mr^{2}}$, d'où

$\frac{dT\vec}{dt} = -\frac{GM_{\odot}}{r^{2}} + \frac{BL}{mr^{2}} \vec{e}_{r}.$
$\bigl( \bigr)$

Ce terme s'annule pour tout $r$ si et seulement si

$B = \frac{GM_{\odot}m}{L} ,$

valeur pour laquelle $\vec{T} = \vec{v} - \frac{GM_{\odot}m}{L}\vec{e}_{\theta}$ est un vecteur constant du mouvement. $\square$

**Commentaire du correcteur.** Question technique et discriminante : il faut connaître $\frac{d\vec e_{\theta}}{dt} =$

$-\dot{\theta}\vec{e}_{r}$ et faire apparaître $L$. C'est le vecteur excentricité (Runge-Lenz) réécrit ; inutile de le nommer,
mais la rigueur du calcul est notée.

**Question 16**

**Rédaction.** Pour l'orbite circulaire de rayon $r_{0}$ : $L = mr_{0}v_{0}$ et $GM_{\odot} = v_{0}^{2}r_{0}$, d'où

$2$
$B = \frac{GM_{\odot}m}{L} = \frac{v_{0}r_{0} m}{mr_{0}v_{0}} = v_{0}.$

Comme $\vec{v} = v_{0}\vec{e}_{\theta}$ sur cette orbite,

$B = v_{0}, \vec{T} = v_{0}\vec{e}_{\theta} - v_{0}\vec{e}_{\theta} = \vec{0} .$

**Commentaire du correcteur.** Résultat cohérent : l'orbite circulaire a une excentricité nulle,
donc $\vec{T} = \vec{0}$.

**Question 17**

**Stratégie.** On évalue $\vec{T}$ (constant) au périhélie et à l'aphélie, où $\vec{v}$ est purement orthoradiale.

**Rédaction.** Plaçons le périhélie en $\theta = 0$ (position $+x$, Soleil au foyer). Le mouvement étant
direct, $\vec{v} = v_{p}\vec{e}_{\theta} = v_{p} \vec{u}_{y}$ au périhélie et $\vec{v} = -v_{a} \vec{u}_{y}$ à l'aphélie. La constance de $\vec{T}$ impose $(v_{p} -$
$B)\vec{u}_{y} = (B - v_{a})\vec{u}_{y}$, donc $B = \frac{1}{2}(v_{p} + v_{a})$ et

$\vec{T} = (v_{p} - B)\vec{u}_{y} = \frac{1}{2}(v_{p} - v_{a})\vec{u}_{y}.$

Comme $v_{p} > v_{a}$, $\vec{T}$ est perpendiculaire à l'axe des apsides (le grand axe) :

$\vec{T}$ est dirigé selon le petit axe

dans le sens de la vitesse au périhélie.

sens du parcours

$\vec{T} = \vert\vec{T}\vert\hat{T}$

aphélie périhélie
grand axe Soleil
(foyer)

Figure 2: Orbite elliptique de DART : Soleil au foyer (côté périhélie), parcours direct. Le vecteur
constant $\vec{T}$ est porté par le petit axe, orienté dans le sens de la vitesse au périhélie.

**Commentaire du correcteur.** Erreur fréquente : croire $\vec{T}$ dirigé selon le grand axe (comme
le vecteur excentricité). Ici $\vec{T} = \vec{v} - B\vec{e}_{\theta}$ diffère du vecteur excentricité d'un produit vectoriel par $\vec{L}$
: il tourne de $90^{\circ}$, d'où le petit axe. Le calcul aux apsides tranche.

**Question 18**

**Stratégie.** On réutilise $B = GM_{\odot}m/L$ avec $L$ inchangé, puis on évalue $\vec{T}$ à l'instant de l'impulsion.

**Rédaction.** Le moment cinétique est inchangé (Q6) : $L = mr_{0}v_{0}$, donc

$2$
$B = \frac{GM_{\odot}m}{L} = \frac{v_{0}r_{0} m}{mr_{0}v_{0}} = v_{0}.$

À l'instant de l'impulsion, $\vec{v} = v_{1}\vec{e}_{r} + v_{0}\vec{e}_{\theta}$ (en $r = r_{0}$), d'où

$\vec{T} = \vec{v} - B\vec{e}_{\theta} = v_{1}\vec{e}_{r} + v_{0}\vec{e}_{\theta} - v_{0}\vec{e}_{\theta} = v_{1}\vec{e}_{r} =\Rightarrow B = v_{0}, \vert\vec{T}\vert = \vert v_{1}\vert .$

**Commentaire du correcteur.** Le fait que $B$ soit inchangé découle uniquement de la
conservation de $L$ : bien le souligner.

**Question 19**

**Stratégie.** Aux apsides $\vec{v}$ est orthoradiale et colinéaire à $\vec{T}$ (petit axe) ; on lit les projections.
**Rédaction.** Au périhélie, $\vec{e}_{\theta}$ est parallèle à $\vec{T}$ et $\vec{T} = (v_{p} - B)\vec{e}_{\theta} = \vert\vec{T}\vert\hat{T}$, d'où $v_{p} = B + \vert v_{1}\vert$. À
l'aphélie, $\vec{e}_{\theta} = -\hat{T}$ et $\vec{T} = (v_{a} - B)\vec{e}_{\theta} = (B - v_{a})\hat{T} = \vert\vec{T}\vert\hat{T}$, d'où $v_{a} = B - \vert v_{1}\vert$. Avec $B = v_{0}$ :

$v_{périhélie} = v_{0} + \vert v_{1}\vert, v_{aphélie} = v_{0} - \vert v_{1}\vert .$

**Commentaire du correcteur.** La cohérence avec Q17 (colinéarité de $\vec{e}_{\theta}$ et $\vec{T}$ aux apsides) est
le point clé.

**Question 20**

**Stratégie.** Le moment cinétique $L = mrv$ (aux apsides $\vec{v} \perp \vec{r}$) relie vitesse et distance.

**Rédaction.** Aux apsides, $\vec{v}$ est orthoradiale donc $L = mr v$. La conservation de $L = mr_{0}v_{0}$
donne, à l'aphélie,

$mr_{aph} v_{aph} = mr_{0}v_{0} =\Rightarrow r_{aph} = \frac{r_{0}v_{0}}{v_{0} - \vert v_{1}\vert} = \frac{r_{0}}{1 - \vert v_{1}\vert/v_{0}} .$

**Commentaire du correcteur.** Bien préciser que $L = mrv$ n'est valable qu'aux apsides (où
$v_{r} = 0$).

**Question 21**

**Rédaction.** Pour $\vert v_{1}\vert \ll v_{0}$,

$\bigl( \bigr)^{-1} \bigl( \bigr)$
$r_{aph} = r_{0} 1 - \frac{\vert v_{1}\vert}{v_{0}} \simeq r_{0} 1 + \frac{\vert v_{1}\vert}{v_{0}} ,$

soit un excès d'aphélie $\Delta r = r_{0}\frac{\vert v_{1}\vert}{v_{0}}$. C'est exactement l'amplitude $\frac{\vert v_{1}\vert}{\omega} = r_{0}\frac{\vert v_{1}\vert}{v_{0}}$ trouvée à la question

12 (avec $\vert v_{1}\vert = 0,01v_{0}$, $\Delta r = 0,01r_{0}$, donc $r_{aph} = 1,01r_{0}$). Les deux méthodes concordent. $\square$

**Commentaire du correcteur.** Question de contrôle : le développement limité au premier
ordre en $\vert v_{1}\vert/v_{0}$ redonne la méthode « oscillations ».
## III – Moteur ionique

**Question 22**

**Stratégie.** Théorème de la quantité de mouvement (poussée constante) : $\Delta t = M\Delta v/F$, comparé
à la période orbitale.
**Rédaction.** La variation de vitesse à réaliser est $\Delta v = \vert v_{1}\vert = 300$ m $\cdot s^{-1}$. Avec $F = M \frac{\Delta v}{\Delta t}$,

$\Delta t = \frac{M \Delta v}{F} = \frac{600 \times 300}{0,2} = 9 \times 10^{5}$ s $= \frac{9 \times 10^{5}}{9 \times 10^{4}}$ jours $= 10$ jours $.$

La durée caractéristique de référence est la période de la trajectoire, $T_{DART} \simeq 1$ an $\simeq 3 \times 10^{7}$ s. Le
rapport vaut $\frac{9 \times 10^{5}}{3 \times 10^{7}} \simeq 3\%$ : la poussée dure quelques pourcents de la période, ce qui justifie de la

traiter comme une impulsion « brève ». $\square$

**Commentaire du correcteur.** Piège : comparer $\Delta t$ à la seule durée du transfert (9 mois) ; la
référence pertinente pour « brève » est la période orbitale.

**Question 23**

**Stratégie.** Régime stationnaire + géométrie 1D $\Rightarrow$ conservation de la charge.

**Rédaction.** En régime stationnaire, la conservation de la charge s'écrit $div\vec{\jmath} = 0$. La géométrie
plane impose $\vec{\jmath} = j(x)\vec{u}_{x}$, donc $\frac{dj}{dx} = 0$ : $j$ est indépendant de $x$. Le courant étant de convection

(ions de densité de charge $\rho(x) > 0$ animés de la vitesse $v(x)$),

$j = \rho(x)v(x) =$ cste $.$

**Commentaire du correcteur.** Bien invoquer explicitement $div\vec{\jmath} = 0$ (régime permanent) puis
la réduction 1D.

**Question 24**

**Stratégie.** Théorème de l'énergie cinétique pour un ion (champ conservatif).
**Rédaction.** L'ion part du repos en $x = 0$ où $V = 0$. Le théorème de l'énergie cinétique entre $0$
et $x$ donne $\frac{1}{2}mv(x)^{2} - 0 = e(V (0) - V (x)) = -eV (x)$, soit

$\frac{1}{2}mv(x)^{2} = -eV (x) ($ avec $V (x) \leq 0,$ donc $- eV \geq 0).$

**Commentaire du correcteur.** Vérifier le signe : $V < 0$ et $e > 0$ donnent bien $v^{2} > 0$.

**Question 25**

**Stratégie.** Le flux de quantité de mouvement = (débit de particules) $\times$ (quantité de mouvement
individuelle).
**Rédaction.** Le flux de particules à travers $S$ vaut $\frac{j}{e}S$ (nombre d'ions par unité de temps),

chacune portant $mv(x)$. D'où
$\mathcal{F}(x) = \frac{S j m}{e} v(x) .$

En $x = 0$, $v(0) = 0$ donc $\mathcal{F}(0) = 0$. Comme aucune quantité de mouvement n'entre en $x = 0$ et
qu'elle sort au débit $\mathcal{F}(d)$ en $x = d$, les ions gagnent, par unité de temps, la quantité de mouvement
$\mathcal{F}(d) - \mathcal{F}(0) = \mathcal{F}(d)$ selon $+\vec{u}_{x}$ : le dispositif exerce donc sur eux la force $+\mathcal{F}(d)\vec{u}_{x}$. Par la
troisième loi de Newton, les ions exercent sur le moteur $-\mathcal{F}(d)\vec{u}_{x}$ : la poussée vaut $\mathcal{F}(d)$ et est
$\frac{dirigée selon - \vec u_{x}}{Commentaire}$
(opposée à l'éjection des ions, faite vers les $x > 0$).
**du correcteur.** Erreur possible sur le sens : les ions positifs sont attirés vers
la grille à potentiel $V_{0} < 0$ (vers $x = d$), éjectés vers $+x$ ; la poussée est donc vers $-x$.

**Question 26**

**Rédaction.** En dérivant $\frac{1}{2}mv^{2} = -eV$ : $mvv^{\prime} = -eV^{\prime}(x)$. Or $E(x) = -\frac{dV}{dx}$, donc $V^{\prime} = -E$ et

$mvv^{\prime} = eE$ :
$v^{\prime}(x) = \frac{dv}{dx} = \frac{eE(x)}{mv(x)} .$

**Commentaire du correcteur.** Attention au signe reliant $E$ et $V^{\prime}$.

**Question 27**

**Stratégie.** On montre $\frac{dQ}{dx} = 0$ en utilisant l'équation de Maxwell-Gauss $\frac{dE}{dx} = \frac{\rho}{\epsilon_{0}}$ et $\rho = j/v$.

**Rédaction.** On a $\frac{d}{dx}\bigl(\frac{1}{2}\epsilon_{0}E^{2}\bigr) = \epsilon_{0}E E^{\prime}$. L'équation de Maxwell-Gauss en 1D donne $E^{\prime} = \frac{\rho}{\epsilon_{0}} =$

$\frac{j}{\epsilon_{0}v}$, donc

$\frac{d}{dx}\bigl(\frac{1}{2}\epsilon_{0}E^{2}\bigr) = \epsilon_{0}E \cdot \frac{j}{\epsilon_{0}v} = \frac{jE}{v}.$

$\bigl( \bigr) \prime$
Par ailleurs $\frac{\mathcal{F}(x)}{S} = \frac{jm}{e}v$, donc $\frac{d}{dx} \frac{\mathcal{F}}{S} = \frac{jm}{e}v = \frac{jm}{e} \cdot \frac{eE}{mv} = \frac{jE}{v}$ (Q26). Ainsi

$\frac{dQ}{dx} = \frac{jE}{v} - \frac{jE}{v} = 0 =\Rightarrow Q = \frac{1}{2}\epsilon_{0}E(x)^{2} - \frac{\mathcal{F}(x)}{S} =$ cste $.$

En $x = 0$, $\mathcal{F}(0) = 0$, donc $Q = \frac{1}{2}\epsilon_{0}E(0)^{2} \geq 0$ : $Q$ est positif ou nul .

**Commentaire du correcteur.** Question centrale : bien identifier $\rho = j/v$ pour exprimer $E^{\prime}$.
Le signe de $Q$ s'obtient sans effort en $x = 0$.

**Question 28**

**Stratégie.** On isole la poussée $\mathcal{F}(d)/S = \frac{1}{2}\epsilon_{0}E(d)^{2} - Q$ et on optimise sous les deux contraintes.
**Rédaction.** De $Q = \frac{1}{2}\epsilon_{0}E(x)^{2} - \mathcal{F}(x)/S$, on tire en $x = d$ :

$\frac{\mathcal{F}(d)}{S} = \frac{1}{2}\epsilon_{0}E(d)^{2} - Q.$

La poussée est d'autant plus grande que $E(d)$ est grand ( $\leq E_{max}$) et que $Q$ est petit ( $\geq 0$). Le
maximum est donc atteint pour $E(d) = E_{max}$ et $Q = 0$ :

$\mathcal{F}_{max} = \frac{1}{2} \epsilon_{0} E_{max}^{2} S .$

**Commentaire du correcteur.** Il faut vérifier que $E$ est maximal en $x = d$ (le champ croît
avec $x$ dans ce régime de charge d'espace), sinon la contrainte $E \leq E_{max}$ ne se traduit pas en
$E(d) = E_{max}$.

**Question 29**

**Stratégie.** On pose $Q = 0$ et on remplace $E$, $\mathcal{F}$ par leurs expressions en $V$ .
$2 \prime \surd$
**Rédaction.** Pour $Q = 0$ : $\frac{1}{2}\epsilon_{0}E = \frac{\mathcal{F}(x)}{S} = \frac{jm}{e}v$. Avec $E = -V$ et $v = -\frac{2eV}{m}$ (Q24) :

$\prime 2 \sqrt{-V}\surd \surd$
$\frac{1}{2}\epsilon_{0} (V ) = \frac{jm}{e} -\frac{2eV}{m} = j \frac{2m}{e} ,$

soit l'équation différentielle
$\bigl( \bigr)^{2} \sqrt{-V (x)}$
$\frac{1}{2} \epsilon_{0} \frac{dV}{dx} = j \frac{2m}{e} \surd .$

$\surd \surd$
**Commentaire du correcteur.** Piège algébrique sur la simplification $\frac{m}{e} \frac{2e}{m} = \frac{2m}{e}$.

**Question 30**

**Stratégie.** On injecte $V = V_{0}(x/d)^{\beta}$ et on identifie les exposants de $x$.
**Rédaction.** Avec $V = V_{0}(x/d)^{\beta}$ ( $V_{0} < 0$) :

$\prime \Bigl( \Bigr)^{\beta-1} \prime 2 \Bigl( \Bigr)^{2\beta-2} \sqrt{-V} \sqrt{-V_{0}}\Bigl( \Bigr)^{\beta/2}$
$V = \frac{V_{0}\beta}{d} \frac{x}{d} , (V ) \propto \frac{x}{d} , = \frac{x}{d} .$

L'équation de Q29 impose l'égalité des exposants : $2\beta - 2 = \frac{\beta}{2}$, soit $\frac{3}{2}\beta = 2$ :

$\beta = \frac{4}{3} .$

(Loi de Child-Langmuir.)
**Commentaire du correcteur.** L'identification des exposants suffit ; inutile de calculer $j$.
Résultat archétypal, exigible sur le principe.

**Question 31**

**Stratégie.** Comparer $V = V_{0}(x/d)^{4/3}$ (charge d'espace) à $V = V_{0} x/d$ (condensateur vide, $\rho = 0$
donc $V^{\prime\prime} = 0$, profil affine).

**Rédaction.** Le condensateur vide donne un profil linéaire $V = V_{0} x/d$. Avec charge d'espace,
$V = V_{0}(x/d)^{4/3}$ : puisque $4/3 > 1$ et $V_{0} < 0$, la courbe a une pente nulle en $x = 0$ et devient plus
raide près de $x = d$ ; elle reste au-dessus (moins négative) de la droite entre $0$ et $d$, les deux se
rejoignant en $x = 0$ et $x = d$.

$\frac{V x}{d}$

charge d'espace : $V_{0}(x/d)^{4/3}$
$V0$ condensateur vide : $V_{0} x/d$

Figure 3: Profil de potentiel. Avec charge d'espace ( $\beta = 4/3$), $V^{\prime}(0) = 0$ (donc $E(0) = 0$) ; le
condensateur vide donne un profil affine à champ uniforme.

**Commentaire du correcteur.** À retenir : dans le régime de Child-Langmuir, le champ s'annule
à l'entrée ( $E(0) = 0$, pente nulle), ce qui est physiquement la condition de charge d'espace saturante.
## IV – Astéroïde double Didymos–Dimorphos et effet de l'impact

**Question 32**

**Stratégie.** La luminosité est proportionnelle à la surface éclairée (section apparente $\propto R^{2}$) ; le
second creux masque entièrement $S$.
**Rédaction.** Hors éclipse, la lumière est $\propto R_{1}^{2} + R_{2}^{2}$ ; lorsque $S$ passe derrière Didymos, seule
reste $\propto R_{1}^{2}$. La baisse relative vaut

$2 2$
$\frac{R_{2}}{R^{2} + R^{2}} = 0,04 =\Rightarrow \frac{R_{2}}{R^{2}} = \frac{0,04}{0,96} \simeq 0,042 =\Rightarrow \frac{R_{2}}{R_{1}} \simeq 0,2 .$

$1 2 1$

**Commentaire du correcteur.** Piège : écrire $R_{2}^{2}/R_{1}^{2} = 0,04$ (au lieu de $R_{2}^{2}/(R_{1}^{2} +R_{2}^{2})$) ; l'écart
est ici mineur car $R_{2} \ll R_{1}$.

**Question 33**

**Stratégie.** La largeur temporelle d'un creux est le temps mis par $S$ pour traverser le disque de
Didymos, à la vitesse orbitale $\Omega D$.
**Rédaction.** $S$ parcourt son orbite à la vitesse $v = \Omega D = \frac{2\pi}{P}D$. Le creux dure le temps de

traverser le diamètre apparent de Didymos ( $\approx 2R_{1}$, car $R_{2} \ll R_{1}$) :

$\Delta t_{creux}$
$\Delta t_{creux} = \frac{2R_{1}}{\Omega D} =\Rightarrow = \frac{2R_{1}}{2\pi D} = \frac{R_{1}}{\pi D}.$
$P$

La figure donne une largeur de creux $\Delta t_{creux}/P \simeq 0,1$, d'où

$\frac{R_{1}}{D} \simeq \pi \times 0,1 \simeq 0,3 .$

$D$

Dimorphos ( $R_{2} \simeq 0,2R_{1}$)

Didymos ( $R_{1} \simeq 0,3D$)

Figure 4: Astéroïde double à l'échelle : $R_{1} \simeq 0,3D$, $R_{2} \simeq 0,2R_{1} \simeq 0,06D$, orbite circulaire de $S$ de
rayon $D$.

**Commentaire du correcteur.** La lecture de la largeur du creux ( $\sim 0,1P$) est approximative
; toute valeur $R_{1}/D \approx 0,3$ est correcte. Le schéma doit respecter les proportions.

**Question 34**

**Stratégie.** L'intervalle entre les deux creux vaut une demi-période ( $S$ passe de « devant » à « derrière
» = un demi-tour) ; la troisième loi de Kepler appliquée à $S$ autour de Didymos fait apparaître $\rho_{1}$.
**Rédaction.** Les deux creux sont séparés d'un demi-tour de $S$, soit $\Delta t = P/2$ : on en déduit $P$.
La révolution de $S$ (masse négligeable) autour de Didymos (masse $M_{1} = \rho_{1}\frac{4}{3}\pi R_{1}^{3}$) obéit à

$\Omega = \frac{GM_{1}}{D^{3}} =\Rightarrow \frac{2\pi}{P} = \frac{4\pi}{3}G\rho_{1} \frac{R_{1}}{D} .$
$2 \Bigl( \Bigr)^{2} \Bigl( \Bigr)^{3}$

D'où
$\rho_{1} = \frac{3\pi}{GP^{2} (R_{1}/D)^{3}} .$

Cette masse volumique ne dépend que de $P$ (déduit de l'intervalle entre creux) et de $R_{1}/D$ (Q33),
tous deux mesurables : $\rho_{1}$ est donc entièrement déterminée. $\square$

**Commentaire du correcteur.** Point remarquable : la géométrie détaillée disparaît, seul
compte le rapport $R_{1}/D$. Bien justifier $\Delta t = P/2$ (demi-orbite entre passages devant/derrière).

**Question 35**

**Remarque préliminaire sur l'énoncé.** L'énoncé indique une période « augmentée de 4,8 % ».
La mission DART réelle a en fait mesuré une diminution de la période. Je traite la donnée telle
qu'écrite (augmentation) ; les signes seraient inversés en cas de diminution.
**Stratégie.** Kepler ( $T^{2} \propto a^{3}$) donne $\Delta a/a$ ; le bilan d'énergie à distance fixée $r = D$ relie $\Delta v/v$
à $\Delta a/a$.
**Rédaction.** Demi-grand axe. De $T^{2} \propto a^{3}$, on tire $\frac{\Delta T}{T} = \frac{3}{2} \frac{\Delta a}{a}$, d'où

$\frac{\Delta a}{a} = \frac{2}{3} \frac{\Delta T}{T} = \frac{2}{3} \times 4,8\% = +3,2\% .$

Vitesse. Immédiatement après l'impact, $S$ est encore en $r = D$ mais sa vitesse a changé. L'énergie
mécanique $E = \frac{1}{2}mv^{\prime2} - \frac{GM_{1}m}{D} = -\frac{GM_{1}m}{2a}$ donne

$v = GM_{1} \frac{2}{D} - \frac{1}{a} .$
$\prime_{2} \Bigl( \Bigr)$

En différentiant à $D$ fixé (au voisinage de l'orbite circulaire $a = D$, $v^{\prime2} = GM_{1}/D$) :

$2v^{\prime} dv^{\prime} = GM_{1}\frac{da}{a^{2}} =\Rightarrow \frac{\Delta v}{v} = \frac{GM_{1}}{2v^{\prime2}a^{2}} \Delta a = \frac{1}{2} \frac{\Delta a}{a} = \frac{1}{2} \times 3,2\% = +1,6\% .$

La vitesse a donc augmenté juste après l'impact : la percussion a communiqué à $S$ de la quantité de
mouvement dans le sens de son mouvement (impact « par l'arrière »), ce qui augmente son énergie,
son demi-grand axe et sa période. $\square$

**Commentaire du correcteur.** Deux subtilités : (i) il faut faire le bilan d'énergie à $r = D$
fixé (l'orbite n'est plus circulaire après l'impact), et non utiliser $v^{2} = GM_{1}/a$ qui donnerait le signe
opposé ; (ii) contre-intuitif mais correct : accélérer $S$ à un instant donné agrandit l'orbite et allonge
la période, bien qu'une orbite circulaire plus grande soit plus lente. Enfin, l'énoncé indique une
augmentation de période, contraire à la mesure réelle de DART (diminution) : le candidat qui suit
fidèlement l'énoncé conclut à un impact prograde.
