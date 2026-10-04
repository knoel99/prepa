# Copie — Physique-chimie 1

Centrale-Supélec, concours 2026 — filière MP
Spectroscopie rovibrationnelle et laser

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et des programmes officiels de
MPSI et de MP (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Aucune statistique,
aucune attente et aucune citation ne sont attribuées à un rapport ; les blocs « Commentaire du
correcteur » signalent les pièges intrinsèques de chaque question.

**Thème et fil directeur.** Le sujet suit un même objet — le photon de pulsation $\omega$ échangé
entre la lumière et la matière — à travers trois situations indépendantes. La partie A construit le
modèle quantique de la molécule HCl : oscillateur harmonique pour l'élongation, rotateur rigide
pour la rotation, puis lecture d'un spectre FTIR réel dont on extrait la longueur de liaison $d_{0}$ et la
pulsation propre $\omega_{0}$. La partie B traite la cavité laser comme une cavité électromagnétique à une
dimension : quantification des modes entre deux conducteurs parfaits, puis, quand un miroir devient
partiellement transparent, résonance d'Airy, intervalle spectral libre et finesse. La partie C traite le
milieu amplificateur d'abord en cinétique chimique (cinq processus d'ordre 1, condition d'inversion
de population), puis en bilan d'énergie électromagnétique (gain linéique $\gamma$), et referme le sujet sur
un laser à colorant réel dont on retrouve la longueur de cavité à partir de son spectre.
Le fil directeur est une seule et même équation, écrite trois fois : une condition de résonance
$kL = m\pi$. Elle quantifie les niveaux de vibration en A (via l'équation de Schrödinger), les modes de
cavité en B, et fixe en C la longueur de la microcavité de Lahoz et al. à partir de l'espacement de
ses pics.

**Note de lecture.** L'énoncé souligne le numéro des questions « peu ou pas guidées, [qui] demandent
de l'initiative » : ce sont ici **Q13** et **Q46**, et elles seules. Ce sont donc les deux questions où la
démarche doit être explicitée et illustrée, et non les seules qui « rapportent ». Trois remarques de
structure, sans aucun barème chiffré — il n'y en a pas de public :
• les trois parties sont réellement indépendantes ; A II ne suppose que $E_{J}$ (donné), A I ne sert pas
à B ; on peut donc commencer par n'importe laquelle ;
• d $\rightarrow$ euéxnebrlgoicessednechvaibînréastimoné)riettenQt2d2'–êtQre28tr(aailtléesr-dr'eutnoutrradiatnssanlas ecrarveiutér d $\rightarrow$'alfignèebsrsee):.QU6n–eQe8rr(eSuchrrdöedisniggneer

ou de facteur $2$ au début s'y propage jusqu'au bout ;
• les questions Q13, Q43 et Q44 s'appuient sur la lecture des figures 3 et 6 : les valeurs doivent être
relevées sur les axes, pas devinées.

**Constantes utilisées** (données de l'énoncé, plus $k_{B}$, constante de Boltzmann, universellement
connue et nécessaire à la seule Q12) : $h = 6,626 \times 10^{-34} J \cdot s$, $\hslash = h/2\pi = 1,0546 \times 10^{-34} J \cdot s$,
$c = 2,998\times10^{8} m \cdot s^{-1}$, $1 cm^{-1} \leftrightarrow 1,9863\times10^{-23} J$, $m_{H} = 1,66\times10^{-27} kg$, $k_{B} = 1,38\times10^{-23} J \cdot K^{-1}$.

## Partie A — Spectroscopie rovibrationnelle

**I — Vibration de HCl**

**Question Q1**

**Stratégie.** Question de cours : on écrit le principe fondamental de la dynamique pour une force
de rappel élastique, sous la forme canonique de l'oscillateur harmonique, puis on donne la solution
générale de cette équation différentielle linéaire du second ordre à coefficients constants.
**Rédaction.** La force de rappel s'écrit $F_{x} = -\mu\omega_{0}^{2} x$ (elle dérive de $E_{p} = \frac{1}{2}\mu\omega_{0}^{2}x^{2}$ par $F_{x} =$
$-dE_{p}/dx$). Le principe fondamental de la dynamique appliqué à la particule de masse $\mu$ dans le
référentiel d'étude, supposé galiléen, projeté sur $(Ox)$, donne $\mu x\ddot = -\mu\omega_{0}^{2}x$, soit

$x\ddot(t) + \omega_{0}^{2} x(t) = 0$

Son équation caractéristique $r^{2} + \omega_{0}^{2} = 0$ a pour racines $\pm j\omega_{0}$ ( $\omega_{0} > 0$) : les solutions réelles sont

$x(t) = Acos(\omega_{0}t) + B sin(\omega_{0}t) = X_{m} cos(\omega_{0}t + \varphi)$

avec $(A,B)$ — ou $(X_{m} \geq 0,\varphi)$ — deux constantes réelles fixées par les conditions initiales. $\square$

**Commentaire du correcteur.** Le seul piège est de faire l'impasse sur la seconde demande :
l'énoncé dit « puis rappeler l'expression générale de ses solutions », il faut donc écrire la solution
générale (deu nstantes d'intégration), pas une solution particulière du type $x = X_{m} cos\omega_{0}t$.
$\frac{x co}{k/\mu}$
Écrire $\omega_{0} = \surd$ n'est pas demandé ici : la raideur $k$ n'est pas une donnée du problème.

**Question Q2**

**Stratégie.** Les deux énergies sont des formes quadratiques, donc positives ou nulles ; il reste
à montrer que la borne inférieure $0$ est effectivement atteinte par un mouvement classiquement
possible — c'est ce point qui sera contredit par le modèle quantique en Q4.
**Rédaction.** Avec $x(t) = X_{m} cos(\omega_{0}t + \varphi)$ :

$E_{c}(t) = \frac{1}{2}\mu x\dot^{2} = \frac{1}{2}\mu\omega_{0}^{2}X_{m}^{2} sin^{2}(\omega_{0}t + \varphi), E_{p}(t) = \frac{1}{2}\mu\omega_{0}^{2}x^{2} = \frac{1}{2}\mu\omega_{0}^{2}X_{m}^{2} cos^{2}(\omega_{0}t + \varphi).$

Les valeurs moyennes temporelles sur une période valent, puisque $\langle cos^{2}\rangle = \langle sin^{2}\rangle = \frac{1}{2}$ :

$\langle E_{c}\rangle = \langle E_{p}\rangle = \frac{1}{4}\mu\omega_{0}^{2}X_{m}^{2}, \langle E_{m}\rangle = \langle E_{c}\rangle + \langle E_{p}\rangle = \frac{1}{2}\mu\omega_{0}^{2}X_{m}^{2}.$

Ces trois quantités sont proportionnelles à $X_{m}^{2} \geq 0$ : elles sont positives ou nulles, et elles s'annulent
toutes les trois simultanément pour $X_{m} = 0$, c'est-à-dire pour la particule immobile en $x = 0$ — état
parfaitement autorisé en mécanique classique (c'est la solution de l'équation de Q1 avec $x(0) = 0$ et
$x\dot(0) = 0$). Donc

$\langle E_{c}\rangle_{min} = \langle E_{p}\rangle_{min} = \langle E_{m}\rangle_{min} = 0$ (valeurs atteintes, pour $X_{m} = 0).$

$\square$

**Commentaire du correcteur.** Deux exigences dans cette question courte. D'abord la
positivité ne suffit pas : une borne inférieure n'est une valeur minimale que si elle est atteinte,
et c'est précisément ce qu'il faut affirmer ici (l'oscillateur classique peut être au repos au fond du
puits). Ensuite l'énoncé a pris soin de fixer la référence d'énergie potentielle en $x = 0$ juste avant la
question : sans cette précision, le minimum de $\langle E_{p}\rangle$ serait la constante arbitraire choisie. Ce zéro
classique est le point de comparaison de Q4 — le noter dès maintenant fait gagner du temps.

**Question Q3**

**Stratégie.** On passe aux valeurs moyennes quantiques. Le lien entre $\langle x^{2}\rangle$ et l'écart-type $\Delta x$ est la
définition même de la variance : $\Delta x^{2} = \langle x^{2}\rangle - \langle x\rangle^{2}$. Il faut donc établir que $\langle x\rangle = 0$ et $\langle p_{x}\rangle = 0$
dans un état stationnaire de ce puits.
**Rédaction.** L'état considéré est un état stationnaire lié, de fonction d'onde $\Psi(x,t) = \varphi(x)\chi(t)$
avec $\vert\Psi\vert^{2} = \vert\varphi\vert^{2}$ indépendant du temps et $\varphi \rightarrow 0$ e $n_{2} \pm_{2}\infty$ (état lié, normalisable).
(i) $\langle x\rangle = 0$. L'énergie potentielle $E_{p}(x) = \frac{1}{2}\mu\omega_{0}x$ est paire. Si $\varphi(x)$ est solution de l'équation
de Schrödinger stationnaire d'énergie $E$, alors $x \mapsto \varphi(-x)$ l'est aussi, avec la même énergie ; les
états liés d'un puits à une dimension n'étant pas dégénérés (résultat admis), $\varphi(-x) = \pm\varphi(x)$. Dans
lfeosncdteiounx icmaspalairedecnosnivtéerdgeenptreo).baDb'ioliùté $\vert\varphi\vert^{2}$ est paire, donc $\langle x\rangle = \int_{\mathbb{R}} x\vert\varphi(x)\vert^{2}dx = 0$ (intégrale d'une

$\Delta x^{2} = \langle x^{2}\rangle - \langle x\rangle^{2} = \langle x^{2}\rangle.$

(ii) $\langle p_{x}\rangle = 0$. L'équation de Schrödinger stationnaire $-\frac{\hslash^{2}}{2\mu}\varphi^{\prime\prime} + E_{p}\varphi = E\varphi$ est à coefficients
réels et $E$ est réelle : on peut choisir $\varphi$ réelle (à un facteur de phase global près, sans effet sur les
moyennes). Alors

$\langle p_{x}\rangle = \int_{\mathbb{R}} \varphi^{\ast}\Bigl( - j\hslash\frac{d\varphi}{dx}\Bigr)dx = -j\hslash\int_{\mathbb{R}} \varphi\varphi^{\prime} dx = -j\hslash\Bigl[\frac{\varphi^{2}}{2}\Bigr]_{-\infty}^{+\infty} = 0,$

puisque $\varphi \rightarrow 0$ à l'infini. D'où $\Delta p_{x}^{2} = \langle p_{x}^{2}\rangle$.

(iii) Conclusion. L'énergie potentielle moyenne et l'énergie cinétique moyenne sont les moyennes
quantiques de $\frac{1}{2}\mu\omega_{0}^{2}x^{2}$ et de $p_{x}^{2}/(2\mu)$ :

$2 2 2 2 2 2$
$\langle E_{p}\rangle = \frac{1}{2}\mu\omega_{0}\langle x \rangle = \frac{1}{2}\mu\omega_{0} \Delta x , \langle E_{c}\rangle = \frac{\langle p_{x}\rangle}{2\mu} = \frac{\Delta p_{x}}{2\mu},$

soit
$K_{1} = \frac{1}{2} \mu\omega_{0}^{2}$ et $K_{2} = \frac{1}{2\mu}$

$\square$

**Commentaire du correcteur.** Le cœur de la question n'est pas le calcul mais la justification
de $\langle x\rangle = \langle p_{x}\rangle = 0$ : sans elle, on n'a aucun droit de remplacer $\langle x^{2}\rangle$ par $\Delta x^{2}$, et la question tombe.
L'argument $d_{2}$ e parité est le plus rapide ; il est confirmé a posteriori en Q7–Q8, où l'on trouve
$\varphi = \mathcal{H}(u)e^{-u} /^{2}$ avec $\mathcal{H}$ de parité définie. Autre écueil : écrire $\langle E_{c}\rangle = \frac{1}{2}\mu\langle v\rangle^{2}$ — l'énergie cinétique
moyenne fait intervenir $\langle p_{x}^{2}\rangle$, jamais le carré de la moyenne.

**Question Q4**

**Stratégie.** On somme les deux résultats de Q3, on élimine $\Delta p_{x}$ grâce à l'inégalité de Heisenberg
sp $\surd$ atiale, et on minimise la fonction de $\Delta x^{2}$ obtenue. L'inégalité arithmético-géométrique $a + b \geq$
$2 ab$ évite toute dérivation.
**Rédaction.** D'après la question Q3,
$2 2 2$
$\langle E_{m}\rangle = \langle E_{c}\rangle + \langle E_{p}\rangle = \frac{\Delta p_{x}}{2\mu} + \frac{1}{2}\mu\omega_{0}\Delta x .$

L'inégalité de Heisenberg spatiale s'écrit $\Delta x\cdot\Delta p_{x} \geq \hslash/2$. Comme l'état est lié, $\Delta x > 0$ (une particule
d'extension nulle aurait une impulsion d'écart-type infini), et on peut diviser : $\Delta p_{x} \geq \frac{\hslash}{2\Delta x} > 0$,

d'où, en élevant au carré deux quantités positives,
$\langle E_{m}\rangle \geq \frac{\hslash^{2}}{8\mu\Delta x^{2}} + \frac{1}{2}\mu\omega_{0}^{2}\Delta x^{2}.$

$\sqrt{ab}$
Les deux termes du membre de droite sont strictement positifs ; l'inégalité $a + b \geq 2$ donne

$\sqrt{2 2}_{2}$
$\surd$
$\langle E_{m}\rangle \geq 2 \frac{\hslash^{2}}{8\mu} \times \frac{\mu\omega_{0}}{2} = 2 \frac{\hslash \omega_{0}}{16} = \frac{\hslash\omega_{0}}{2},$

avec égalité lorsque les deux termes sont égaux, c'est-à-dire pour $\Delta x^{2} = \hslash/(2\mu\omega_{0})$. Ainsi

$\langle E_{m}\rangle \geq \langle E_{m}\rangle_{min} = \frac{\hslash\omega_{0}}{2}$

Commentaire physique. Classiquement (Q2), le minimum de l'énergie mécanique moyenne est
nul et il est atteint : la particule peut être au repos au fond du puits. Quantiquement, ce n'est plus
possible : annuler $\langle E_{p}\rangle$ exigerait $\Delta x = 0$ (particule parfaitement localisée en $x = 0$), ce qui imposerait
$\Delta p_{x} = +\infty$ donc une énergie cinétique moyenne infinie, et réciproquement. Le compromis imposé
par l'inégalité de Heisenberg laisse une énergie résiduelle $\hslash\omega_{0}/2$, dite énergie de point zéro : un
oscillateur quantique ne peut pas être immobile. On vérifiera en Q8 que cette borne est exactement
l'énergie du niveau fondamental $n = 0$ : elle est donc atteinte, et non seulement approchée. $\square$
**Commentaire du correcteur.** Trois pièges. (i) Le sens de l'inégalité : de $\Delta x\Delta p_{x} \geq \hslash/2$ on tire
une minoration de $\Delta p_{x}$, donc une minoration de $\langle E_{c}\rangle$ ; écrire une majoration inverse le raisonnement
et rend la conclusion fausse. (ii) Il faut minimiser sur $\Delta x$, et pas se contenter de la valeur en un $\Delta x$
particulier : la borne cherchée est le minimum de la fonction. (iii) Selon la formulation de l'inégalité
de Heisenberg retenue en cours — la forme « ordre de grandeur » $\Delta x\Delta p_{x} \gtrsim \hslash$ est aussi enseignée
— on trouve $\hslash\omega_{0}$ au lieu de $\hslash\omega_{0}/2$ : même ordre de grandeur, même conclusion physique. La forme
$\hslash/2$ est ici la bonne, puisqu'elle redonne exactement le niveau fondamental de Q8.

$7/2 n = 3$

$)_{0}$
$\omega 5/2 n = 2$
$\hslash($
$/$
$E 3/2 n = 1$
$E0 = \hslash\omega0/2$ : énergie de point zéro $\hslash\omega^{0}$
$1/2 n = 0$

$-3 -2 -1 0 1 2 3$
$u = x/a_{0}$

$2 2 \sqrt{\hslash/\mu\omega_{0}}$
Figure 1: Puits harmonique $E_{p} = \frac{1}{2}\mu\omega_{0}x$ (en unités réduites $u = x/a_{0}$, $a_{0} =$ ) et niveaux
d'énergie $E_{n} = (n + \frac{1}{2})\hslash\omega_{0}$ obtenus en Q8. Les niveaux sont équidistants de $\hslash\omega_{0}$ ; le fondamental
est à $\hslash\omega_{0}/2$ au-dessus du fond du puits, valeur qui sature exactement la borne de Heisenber $\surd$ g établie
en Q4. Chaque trait est tracé entre les positions extrêmes classiquement accessibles $u = \pm 2n + 1$.

**Question Q5**

$\alpha \beta \delta$
**Stratégie.** Analyse dimensionnelle : on écrit l'équation aux dimensions de $a_{0} = \hslash \omega_{0}\mu$ dans la
base (masse, longueur, temps) et on identifie. L'application numérique suit immédiatement.
**Rédaction.** $\hslash$ est homogène à une action ( $J \cdot s$), donc $[\hslash] = M L^{2} T^{-1}$ ; $[\omega_{0}] = T^{-1}$ ; $[\mu] = M$.
L'égalité $[a_{0}] = L$ impose

$2 -_{1} \alpha -_{1} \beta \delta \left\{\right\}M : \alpha + \delta = 0$
$(M L T ) (T ) M = L \Leftarrow\Rightarrow \right\}L : 2\alpha = 1$
$\left\{T : -\alpha - \beta = 0$

d'où
$\surd$
$\alpha = \frac{1}{2}, \beta = -\frac{1}{2}, \delta = -\frac{1}{2}$ soit $a_{0} = \frac{\hslash}{\mu\omega_{0}}$

Application numérique avec $\mu \simeq m_{H} = 1,66 \times 10^{-27} kg$ et $\omega_{0} \simeq 10^{15} rad \cdot s^{-1}$ :

$\sqrt{6,35 \times 10^{-23}}\sqrt{a \simeq 8 \times 10^{-12} m \sim 10^{-11} m}$
$a_{0} = \frac{1,05 \times 10^{-34}}{1,66 \times 10^{-27} \times 10^{15}} = m =\Rightarrow 0$

Interprétation. L'amplitude des oscillations vaut environ $10 \%$ de la longueur de liaison ( $d_{0} \sim$
$10^{-10} m$, énoncé) : la liaison « respire » sans se rompre, ce qui justifie a posteriori le modèle
d'oscillateur harmonique, valable pour de petites élongations autour d m du p $\surd$ ts de
$\frac{u minimu}{\hslash/(2\mu\omega_{0})} \frac{ui}{2}$
potentiel réel. On notera aussi que le $\Delta x$ optimal trouvé en Q4 vaut $\surd = a_{0}/$ : $a_{0}$
est bien l'échelle de longueur naturelle du problème. $\square$
**Commentaire du correcteur.** Erreur classique : oublier que $\hslash$ contient une masse et écrire
$[\hslash] = L^{2}T^{-1}$ (c'est la dimension de $\hslash/\mu$). Le contrôle est immédiat : $\hslash\omega$ est une énergie. Second
point, l'énoncé demande « évaluer un ordre de grandeur » : donner $a_{0}$ sans le comparer à $d_{0}$, c'est
laisser le résultat muet ; c'est la comparaison qui valide le modèle.

**Question Q6**

**Stratégie.** Séparation des variables dans l'équation de Schrödinger dépendante du temps : la
partie temporelle d'un état stationnaire est l'exponentielle de Planck-Einstein, et la partie spatiale
obéit à l'équation de Schrödinger indépendante du temps, qu'on adimensionne avec $u = x/a_{0}$ et
$\epsilon = E/(\hslash\omega_{0})$.
**Rédaction.** Pour un état stationnaire d'énergie $E$, l'équation de Schrödinger $j\hslash\partial_{t}\Psi = \hat{H}\Psi$
donne, en séparant les variables,
$\chi(t) = \chi_{0} e^{-jEt/\hslash}$

(s $\chi$ t $a_{0}$ tioconnnsatiaren)t.e ; $\vert\chi\vert^{2} = \vert\chi_{0}\vert^{2}$ est bien indépendant du temps, comme il se doit pour un état

La partie spatiale vérifie l'équation de Schrödinger indépendante du temps :

$-\frac{\hslash^{2}}{2\mu} \frac{d^{2}\varphi}{dx^{2}} + \frac{1}{2}\mu\omega_{0}^{2}x^{2} \varphi = E \varphi.$

On pose $x = a_{0}u$ avec $a_{0}^{2} = \frac{\hslash}{\mu\omega_{0}}$ (question Q5), d'où $\frac{d^{2}}{dx^{2}} = \frac{1}{a^{2}} \frac{d^{2}}{du^{2}}$. Les deux préfacteurs deviennent

$0$
$\frac{\hslash^{2}}{2\mu a^{2}} = \frac{\hslash^{2}}{2\mu} \cdot \frac{\mu\omega_{0}}{\hslash} = \frac{\hslash\omega_{0}}{2}, \frac{1}{2}\mu\omega_{0}^{2}a_{0}^{2} = \frac{1}{2}\mu\omega_{0}^{2} \cdot \frac{\hslash}{\mu\omega_{0}} = \frac{\hslash\omega_{0}}{2},$

$0$
si bien que l'équation s'écrit $-\frac{\hslash\omega0}{2}\varphi^{\prime\prime}(u) + \frac{\hslash\omega0}{2}u^{2}\varphi(u) = E\varphi(u)$. En divisant par $\hslash\omega_{0}$ et en posant
$\epsilon = E/(\hslash\omega_{0})$ :
$\varphi^{\prime\prime}(u) + \bigl(2\epsilon - u^{2}\bigr)\varphi(u) = 0$

$\square$

**Commentaire du correcteur.** Le signe de l'exponentielle temporelle est le piège récurrent :
c'est $e^{-jEt/\hslash}$ et non $e^{+jEt/\hslash}$, ce qui se contrôle en reportant dans $j\hslash\partial_{t}\Psi = E\Psi$. La deuxième source
d'erreur est le changement de variable : il faut penser à transformer aussi la dérivée seconde (facteur
$1/a_{0}^{2}$). Le fait que les deux préfacteurs deviennent égaux n'est pas un hasard : c'est le choix de $a_{0}$
fait en Q5 qui rend l'équation sans dimension et symétrique.

**Question Q7**

$-u^{2}/2$
**Stratégie.** Calcul direct : on dérive deux fois le produit $\varphi = \mathcal{H}(u)e$ , on reporte dans l'équation
de Q6, et on simplifie par l'exponentielle qui ne s'annule jamais.
$-u^{2}/2$
**Rédaction.** Avec $\varphi(u) = \mathcal{H}(u)e$ :

$\varphi^{\prime}(u) = \bigl(\mathcal{H}^{\prime}(u) - u\mathcal{H}(u)\bigr)e^{-u^{2}/2}, 2 2$

$\varphi^{\prime\prime}(u) = \Bigl(\bigl(\mathcal{H}^{\prime\prime}(u) - \mathcal{H}(u) - u\mathcal{H}^{\prime}(u)\bigr)e^{-u} /^{2} - u\Bigr)\bigl(\mathcal{H}^{\prime}(_{2}u) - u\mathcal{H}(u)\bigr)e^{-u} /^{2}$

$= \mathcal{H}^{\prime\prime}(u) - 2u\mathcal{H}^{\prime}(u) + (u^{2} - 1)\mathcal{H}(u) e^{-u} /^{2}.$

En reportant dans $\varphi^{\prime\prime} + (2\epsilon - u^{2})\varphi = 0$ :

$\Bigl(\mathcal{H}^{\prime\prime} - 2u\mathcal{H}^{\prime} + (u^{2} - 1)\mathcal{H} + (2\epsilon - u^{2})\mathcal{H}\Bigr)e^{-u^{2}/2} = 0.$

$-u^{2}/2 2$
L'exponentielle $e$ ne s'annule pour aucun $u$ réel : on peut simplifier. Les termes en $u \mathcal{H}$ se
compensent exactement, et il reste

$\mathcal{H}^{\prime\prime}(u) - 2u\mathcal{H}^{\prime}(u) + (2\epsilon - 1)\mathcal{H}(u) = 0$

$\square$

**Commentaire du correcte** $u_{2}$ **r.** La seule difficulté est calculatoire : dans $\varphi^{\prime\prime}$, le terme en $u^{2}\mathcal{H}$
provient de la dérivée de $-u\mathcal{H}e^{-u} /^{2}$ et il ne faut pas l'oublier, sinon les $u^{2}$ ne se simplifient pas et
l'équation obtenue n'est plus polynomiale. Le contrôle est immédiat : si les $u^{2}$ ne disparaissent pas,
il y a une erreur, puisque l'énoncé annonce le résultat. Justifier la simplification par l'exponentielle
(qui ne s'annule pas) coûte une demi-ligne et évite une division illicite.

**Question Q8**

**Stratégie.** L'équation de Q7 est polynomiale ; identifier le coefficient du monôme de plus haut
degré, $u^{n}$, suffit à quantifier $\epsilon$ — car $\mathcal{H}^{\prime\prime}$, de degré $n - 2$, n'y contribue pas.
**Rédaction.** Écrivons $\mathcal{H}(u) = c_{n}u^{n} + ...$ avec $c_{n} /= 0$ ( $\mathcal{H}$ est de degré $n$). Les trois termes de
l'équation de Q7 ont pour degrés respectifs $n-2$, $n$ et $n$ : le coefficient de $u^{n}$ dans $\mathcal{H}^{\prime\prime}$ est nul, celui
de $-2u\mathcal{H}^{\prime}$ vaut $-2nc_{n}$ et celui de $(2\epsilon - 1)\mathcal{H}$ vaut $(2\epsilon - 1)c_{n}$. Un polynôme est nul si et seulement
si tous ses coefficients sont nuls ; en particulier celui de $u^{n}$ :

$-2nc_{n} + (2\epsilon - 1)c_{n} = 0 \Leftarrow_{c /=}\Rightarrow_{0} 2\epsilon - 1 = 2n \Leftarrow\Rightarrow \epsilon = n + \frac{1}{2}$
$n$
Comme $\epsilon = E/(\hslash\omega_{0})$, les énergies de vibration de la molécule sont

$E_{n} = \Bigl(n + \frac{1}{2}\Bigr)\hslash\omega_{0}, n \in \mathbb{N}$

Deux conséquences à noter. (i) $E_{0} = \hslash\omega_{0}/2 /= 0$ : la borne de Q4 est exactement atteinte par
le niveau fondamental — le modèle quantique et l'inégalité de Heisenberg sont cohérents. (ii) Les
snqtuirviueceatxuupxrléisqeounseteuqélqueuemidleeinststappneactrst,rleasédrpoeatrvaétisbiordnae.ti $\hslash$ o $\omega n^{0}$ d:etloautfiegsulrees3trsaonistitcieonntsré $n$ s $\rightarrow$ ur $n$ un $+$ e $1$ uonniqtulea fmréêqmueenécneer $\omega g_{0}$ ie$/$, $2$ c $\pi\square$ e,

**Commentaire du correcteur.** Il faut dire pourquoi $\mathcal{H}^{\prime\prime}$ ne contribue pas (son degré est
$n - 2 < n$) et pourquoi on peut diviser par $c_{n}$ (coefficient dominant, non nul par définition du
degré $n$). Attention aussi à ne pas conclure trop vite que la relation vaut pour tous les coefficients :
les monômes de degré inférieur fournissent une relation de récurrence entre les $c_{k}$, qui détermine $\mathcal{H}$ à
une constante près (et impose sa parité), mais c'est le seul monôme dominant qui quantifie l'énergie.
Enfin, ne pas oublier de revenir à $E$ : la question demande « l'expression des énergies de vibration
», pas seulement $\epsilon$.

**II — Rovibration de HCl**

**Question Q9**

**Stratégie.** Application directe de la formule $E_{J} = BJ(J + 1)$ fournie.
**Rédaction.**

$\Delta E_{J} = E_{J+1} - E_{J} = B\bigl[(J + 1)(J + 2) - J(J + 1)\bigr] = B(J + 1)\bigl[(J + 2) - J\bigr],$

soit
$\Delta E_{J} = 2B (J + 1)$

L'écart entre niveaux rotationnels voisins croît linéairement avec $J$ : les niveaux de rotation,
contrairement aux niveaux de vibration (Q8), ne sont pas équidistants. $\square$

**Commentaire du correcteur.** Question de calcul pur ; la seule erreur possible est de
développer sans factoriser et de se tromper d'un facteur $2$. Le résultat sert de clé à toute la suite :
c'est lui qui donne l'espacement $2B$ entre raies consécutives d'une même branche (Q13).

**Question Q10**

**Stratégie.** On calcule l'énergie d'une transition rovibrationnelle dans les deux cas $\Delta J = +1$ et
$\Delta J = -1$, on compare au centre de bande, puis on lit la figure 3 en repérant l'anomalie d'espacement
qui marque ce centre.
négivael **R** easu **é**,x **da** v **c** ib **ti** r **o** a **n** ti**.** onLn'eélnserégtaientabsséoprabréées ldoers $\hslash$ d $\omega'_{0}$ un(eQt8r)anestitlieosnc $($ o $n$ ns $=$ tan $0$ t$,$ e $Js^{\prime\prime})$ ro $\rightarrow$ tat $($ i $n$ on $=$ nel $1$ l$,$ e $Js^{\prime}$ é$)$ tvaanutts,ulpespodseéuexs

$\Delta E = \hslash\omega_{0} + B\bigl[J^{\prime}(J^{\prime} + 1) - J^{\prime\prime}(J^{\prime\prime} + 1)\bigr],$ soit $hc\nu\tilde = \hslash\omega_{0} + B\bigl[J^{\prime}(J^{\prime} + 1) - J^{\prime\prime}(J^{\prime\prime} + 1)\bigr].$

• **Branche R** ( $J^{\prime} = J^{\prime\prime} + 1$) : le crochet vaut $2(J^{\prime\prime} + 1) > 0$, donc $hc\nu\tilde = \hslash\omega_{0} + 2B(J^{\prime\prime} + 1) > \hslash\omega_{0}$.
Les raies R sont au-dessus du centre de bande.
• **Branche P** ( $J^{\prime} = J^{\prime\prime}-1$, avec $J^{\prime\prime} \geq 1$) : le crochet vaut $-2J^{\prime\prime} < 0$, donc $hc\nu\tilde = \hslash\omega_{0}-2BJ^{\prime\prime} < \hslash\omega_{0}$.
Les raies P sont en dessous.
Il reste à situer le centre de bande $\nu\tilde_{0} = \omega_{0}/(2\pi c)$ sur la figure 3. Les raies y sont régulièrement
espacées d'environ $20 cm^{-1}$ sauf entre $2865$ et $2906 cm^{-1}$, où l'écart vaut $41 cm^{-1}$, soit exactement
le double. Ce trou est la signature du centre de bande : aucune transition n'y est permise puisque
$\Delta J = 0$ est interdit. On en déduit

branche R : $\nu\tilde \in [2906;3073] cm^{-1}$ branche P : $\nu\tilde \in [2626;2865] cm^{-1}$

les bornes étant les raies extrêmes effectivement visibles sur la figure 3. $\square$

**Commentaire du correcteur.** Le piège de lecture est l'orientation de l'axe de la figure 3 : les
nombres d'onde y décroissent de gauche à droite (de $3100$ à $2600 cm^{-1}$). La branche R, de plus
haute énergie, est donc à gauche de la figure, contrairement à l'intuition. Répondre « R à droite »
est l'erreur la plus coûteuse de la partie, car elle inverse toute l'attribution de Q11. Second point :
c'est le trou d'espacement, et non l'allure générale, qui localise $\nu\tilde_{0}$ ; l'expliquer par l'interdiction de
$\Delta J = 0$ montre qu'on a compris les règles de sélection.

**branche P (** $\Delta J = -1$**) branche R (** $\Delta J = +1$**)**
).
a.
u( $4\tilde{B} = 41 2\tilde{B}$
n
oit
pr
os
b
a

$2700 2800 \nu\tilde_{0} = 2886 3000 3100$
$\nu\tilde$ (c $m^{-1}$) — axe croissant vers la droite

Figure 2: Structure de la bande rovibrationnelle reconstruite avec le modèle de l'énoncé ( $\nu\tilde_{0} =$
$2886 cm^{-1}$, $\tilde{B} = 10,25 cm^{-1}$, intensités proportionnelles à la population du niveau de départ). Les
raies sont équidistantes de $2\tilde{B} \simeq 20,5 cm^{-1}$ à l'intérieur de chaque branche, mais l'écart entre la
première raie R et la première raie P vaut $4\tilde{B}$ : c'est le trou central, dû à l'interdiction de $\Delta J = 0$.
Attention : l'axe est ici orienté dans le sens des $\nu\tilde$ croissants, à l'inverse de la figure 3 de l'énoncé.

**Question Q11**

**Stratégie.** On numérote les raies à partir du trou central : la première raie à droite du centre est
$R(0)$, la suivante $R(1)$... ; la première à gauche est $P(1)$, la suivante $P(2)$...
**Rédaction.** D'après Q10, les raies de la branche R sont, par nombre d'onde croissant, $R(J^{\prime\prime})$ avec
$J^{\prime\prime} = 0,1,2,...$ et celles de la branche P, par nombre d'onde décroissant, $P(J^{\prime\prime})$ avec $J^{\prime\prime} = 1,2,3,...$
(il n'y a pas de $P(0)$, puisque $J^{\prime} = J^{\prime\prime} -1 = -1$ n'existe pas). Les quatre raies demandées encadrent
le trou central : $2906$ et $2926$ sont les deux premières de la branche R, $2865$ et $2844$ les deux premières
de la branche P. D'où :

$-1 \prime\prime \prime$
$\frac{\nu\tilde (cm ) J J branche transition}{2926 1 2 R n = 0,J^{\prime\prime} = 1 \rightarrow n = 1,J^{\prime} = 2}22980665 01 10$ RP $\left(nn == 00,,JJ_{\prime\prime}^{\prime\prime} == 01\right) \rightarrow\rightarrow \left(nn == 11,,JJ_{\prime}^{\prime} == 10\right)$

$2844 2 1$ P $\left(n = 0,J^{\prime\prime} = 2\right) \rightarrow \left(n = 1,J^{\prime} = 1\right)$

Vérification. Avec $\nu\tilde_{0} = 2885,5$ et $\tilde{B} = 10,25 cm^{-1}$ (Q13), le modèle prévoit $R(0) = \nu\tilde_{0} + 2\tilde{B} =$
$2906$, $R(1) = \nu\tilde_{0} + 4\tilde{B} = 2926,5$, $P(1) = \nu\tilde_{0} - 2\tilde{B} = 2865$ et $P(2) = \nu\tilde_{0} - 4\tilde{B} = 2844,5$ : les quatre
valeurs de l'énoncé sont reproduites à moins de $1 cm^{-1}$, c'est-à-dire dans l'incertitude-type annoncée.
$\square$

**Commentaire du correcteur.** Deux confusions à éviter. (i) $J^{\prime\prime}$ désigne le niveau de départ
(état vibrationnel fondamental) et $J^{\prime}$ le niveau d'arrivée : les inverser fait passer de la branche R à la
branche P. (ii) La branche P commence à $J^{\prime\prime} = 1$, pas à $J^{\prime\prime} = 0$ : le décompte à partir du trou central
doit en tenir compte, sans quoi toutes les attributions P sont décalées d'une unité. La vérification
numérique ci-dessus n'est pas un luxe : elle valide en trois lignes l'ensemble de l'attribution.

**Question Q12**

**Stratégie.** Deux ingrédients : les transitions accessibles sont contraintes par les règles de sélection,
et l'intensité d'une raie est proportionnelle à la population du niveau de départ, qui suit un facteur
de Boltzmann. On montre que ce facteur éteint les raies au-delà de $J^{\prime\prime} \simeq 10$– $12$, ce qui correspond
précisément aux bornes de l'intervalle observé.

**Rédaction.** (i) Seules certaines transitions sont possibles. L'énoncé précise que les raies
observées correspondent aux transitions entre les niveaux rotationnels de $n = 0$ et ceux de $n = 1$,
avec $\Delta J = \pm1$. D'après Q10, leurs nombres d'onde valent $\nu\tilde_{0}+2\tilde{B}(J^{\prime\prime}+1)$ (branche R) ou $\nu\tilde_{0}-2\tilde{B}J^{\prime\prime}$
(branche P) : elles se répartissent donc symétriquement autour de $\nu\tilde_{0} \simeq 2886 cm^{-1}$, d'autant plus
loin du centre que $J^{\prime\prime}$ est grand. Les autres transitions de la molécule tombent hors de la fenêtre : les
transitions purement rotationnelles ( $n$ inchangé) ont des énergies $\Delta E_{J} = 2B(J + 1)$, soit quelques
ednizvairinoens $5$ d $8$ e $00cmcm_{-1}^{-1}$ (.infrarouge lointain), et une transition $n = 0 \rightarrow n = 2$ demanderait $2\hslash\omega_{0}$, soit

(ii) Les grands $J^{\prime\prime}$ ne sont pas peuplés. L'intensité d'une raie d'absorption est proportionnelle
pauopnuolamtbiorne ddeu mniovleéacuule $Js_{\prime\prime}$ deasntsploenndiévreéaeupdaer dleépfaarctt.euÀr dl'eéqBuoillitbzrmeatnhnerm $ex$ i $p$ q $\bigl($ u$-$ e $E$ à $l_{\prime}a_{\prime}/k$ tem $T$ p $\bigr)$ éraavteucre $ET_{\prime\prime}$, $=$ la
$J B J$
$BJ^{\prime\prime}(J^{\prime\prime} + 1)$. Exprimé en $cm^{-1}$, à $T \simeq 300 K$ :

$\frac{k_{B}T}{hc} = \frac{1,38 \times 10^{-23} \times 300}{1,9863 \times 10^{-23}} \simeq 2,1 \times 10^{2} cm^{-1}, \tilde{B} \simeq 10,25 cm^{-1}.$

Làcoe $5$ rrf $\times$ aescp $1$ te $0$ o $u^{-}$ n $r^{4}$ dadpneotuBesroli $J$ tn $z^{\prime}o^{\prime}$ mb $=$ saen $1$ rn $2$ v.avbLalueesst.n $e$ O $x$ iv $p$ re $\bigl[$ ac$-$ ue $\tilde{B}$ sx r $JJa^{\prime \prime}i^{\prime \prime}$ e $(\gtrsim Js^{\prime}s^{\prime}1$ e $+2$ ra $1$ sieo$)$ n$/$ n $($ tt $k$ s $d^{B}$ iot $T$ un$/$ éce $h$ vs $c$ i$)$ ad $\bigr]$ ue:-sdiàellclà'héducehteelàle $5$ d $\times$ e l $1$ a $0^{-}m^{3}$ espuoruer, e $Jt^{\prime\prime}$ l $=$ es $1$ r $0$ aieest

$\nu\tilde_{0} \pm 2\tilde{B} \times 12 \simeq 2886 \pm 246 cm^{-1},$ soit hors de $[2640;3130] cm^{-1}.$

On retrouve, à la précision du modèle, l'intervalle $[2600;3100] cm^{-1}$ de l'énoncé.

Hors de $[2600;3100] cm^{-1},$ il n'existe pas de transition permise
issue d'un niveau rotationnel thermiquement peuplé : les raies s'éteignent
quand $B J^{\prime\prime}(J^{\prime\prime} + 1) \gg k_{B}T,$ c'est-à-dire pour $J^{\prime\prime} \gtrsim 12.$

$\square$

**Remarque.** Le raisonnement ci-dessus n'utilise que le facteur de Boltzmann. Il explique la
disparition des raies aux extrémités, mais pas le fait que les raies les plus intenses ne soient pas
celles de $J^{\prime\prime} = 0$ : sur la figure 3, les raies les plus profondes sont vers $2963$– $2945$ et $2844$– $2822 cm^{-1}$,
c'est-à-dire $J^{\prime\prime} \simeq 2$– $4$. Cela tient à la dégénérescence des niveaux de rotation (un niveau $J$ regroupe
$2J + 1$ états de même énergie), qui multiplie la population par $2J + 1$ et déplace le maximum vers
les $J$ intermédiaires. Cette dégénérescence n'est pas au programme et n'est pas nécessaire ici : elle
est mentionnée pour cohérence avec la figure, pas utilisée dans la démonstration.

**Commentaire du correcteur.** La réponse « parce que les règles de sélection l'interdisent » est
incomplète : les règles de sélection autorisent des raies pour tout $J^{\prime\prime}$, aussi grand soit-il ; ce qui les
éteint, c'est la population du niveau de départ. Inversement, invoquer seulement Boltzmann sans
dmdeiêremlapeqouuunersiqttuéioo—ni isllaann'dsyornaépnpoéaenss«ed. $1$'aPu $c$ i $m$ tèr $g_{-}$ ee $s_{1}$ nb $\leftrightarrow$ uamn $1$ dé$,9$ eris $8$ q $6$ (u $3$ reo $\times$ tcal $1$ at $0$ iso $s_{-}$ n $i_{2}q_{3}$ upe $J$ ur:»e,cdohemalrp'méanrooennricq $k$ é $u_{B}$ ee $T$ s $n$ tàl $=$ à $\tilde{B}$ p $0$ os $\rightarrow$ aunrs $2$ cce)olalna.visesretilradmanositliaé

**Question Q13**

Question à prise d'initiative (numéro souligné dans l'énoncé) : la démarche est explicitée, les
incertitudes sont propagées, et le choix des raies exploitées est justifié.
**Stratégie.** Le modèle de Q10 fournit deux inconnues ( $\nu\tilde_{0}$ et $\tilde{B}$) et un système de raies. Deux
raies suffisent, et les deux les plus proches du centre de bande sont les meilleures : elles encadrent
le trou, ce qui donne à la fois la somme (centre) et la différence ( $4\tilde{B}$). On propage ensuite les
incertitudes-types ( $1 cm^{-1}$ par raie) jusqu'à $d_{0}$ et $\omega_{0}$.

**Rédaction.** (a) Extraction de $\nu\tilde_{0}$ et $\tilde{B}$. D'après Q10 et Q11,

$\nu\tilde_{R(0)} = \nu\tilde_{0} + 2\tilde{B} = 2906 cm^{-1}, \nu\tilde_{P(1)} = \nu\tilde_{0} - 2\tilde{B} = 2865 cm^{-1}.$

La somme et la différence donnent

$\nu\tilde_{0} = \frac{2906 + 2865}{2} = 2885,5 cm^{-1}, \tilde{B} = \frac{2906 - 2865}{4} = 10,25 cm^{-1}.$

Les deux nombres d'onde étant mesurés indépendamment avec $u(\nu\tilde) = 1 cm^{-1}$, la propagation
quadratique donne
$\sqrt{2}\surd$
$u(\nu\tilde_{0}) = \frac{2}{2} u(\nu\tilde) = 0,71 cm^{-1}, u(\tilde{B}) = u(\nu\tilde) = 0,35 cm^{-1}.$
$4$

$10_{-}(_{2}b_{3}$) $J$ L)o:ngueur de liaison $d_{0}$. On a $B = hc\tilde{B}$, avec la conversion de l'énoncé ( $1 cm^{-1} \leftrightarrow 1,9863 \times$

$B = 10,25 \times 1,9863 \times 10^{-23} = 2,036 \times 10^{-22} J.$

La masse réduite est celle du couple $1H–^{35}Cl$ (isotope majoritaire, $76 \%$) :

$\mu = \frac{m_{H} m_{Cl}}{m_{H} + m_{Cl}} = \frac{35}{36} m_{H} = 1,614 \times 10^{-27} kg.$

De $B = \frac{\hslash^{2}}{2\mu d^{2}}$ on tire $d_{0} = \sqrt{2\mu B}$ :
$\hslash$

$0$
$d_{0} = \frac{-34}{\surd}_{\frac{1,0546 \times 10}{2 \times 1,614 \times 10^{-27} \times 2,036 \times 10^{-22}}} = \frac{1,0546 \times 10^{-34}}{8,11 \times 10^{-25}} = 1,30 \times 10^{-10} m.$

Comme $d_{0} \propto \tilde{B}^{-1/2}$, l'incertitude relative se divise par deux : $\frac{u(d_{0})}{d_{0}} = \frac{1}{2} \frac{u(B\tilde)}{B\tilde} = 1,7 \%$, soit

$u(d_{0}) = 0,02 \times 10^{-10} m$.
$d_{0} = (1,30 \pm 0,02) \times 10^{-10} m$

(c) Pulsation propre $\omega_{0}$. Le centre de bande correspond à la transition purement vibrationnelle
: $\hslash\omega_{0} = hc\nu\tilde_{0}$, soit $\omega_{0} = 2\pi c\nu\tilde_{0}$ avec $\nu\tilde_{0}$ en $m^{-1}$ :

$\omega_{0} = \frac{2885,5 \times 1,9863 \times 10^{-23}}{1,0546 \times 10^{-34}} = \frac{5,732 \times 10^{-20}}{1,0546 \times 10^{-34}} = 5,435 \times 10^{14} rad \cdot s^{-1}.$

Ici $\omega_{0} \propto \nu\tilde_{0}$, donc $u(\omega_{0})/\omega_{0} = u(\nu\tilde_{0})/\nu\tilde_{0} = 2,4 \times 10^{-4}$ :

$\omega_{0} = (5,435 \pm 0,001) \times 10^{14} rad \cdot s^{-1}$

(d) Contrôles. La longueur trouvée est bien de l'ordre de $10^{-10} m$ annoncé en début d'énoncé,
et $\omega_{0} \simeq 5 \times 10^{14} rad \cdot s^{-1}$ est cohérent avec l'estimation $10^{15} rad \cdot s^{-1}$ imposée en Q5 (à un facteur
$2$ près), ce qui valide au passage l'ordre de grandeur $a_{0} \sim 10^{-11} m$. $\square$

**Remarque** (Limite du modèle, plus importante que l'incertitude de lecture)**.** Le modèle suppose
la même constante rotationnelle dans les deux états vibrationnels. La figure 3 le dément : dans
la branche R les écarts entre raies successives diminuent ( $20$, $19$, $18$, ..., $14 cm^{-1}$) alors que dans
la branche P ils augmentent ( $21$, $22$, ..., $26 cm^{-1}$). C'est la signature de $\tilde{B}^{\prime} < \tilde{B}^{\prime\prime}$ : la distance
internucléaire moyenne est plus grande dans l'état vibrationnel excité. Cet effet systématique est bien
supérieur à l'incertitude de lecture ; c'est lui qui justifie de n'exploiter que les deux raies encadrant
le centre de bande, pour lesquelles $J$ est minimal et l'écart entre $\tilde{B}^{\prime}$ et $\tilde{B}^{\prime\prime}$ le moins pénalisant.

**Commentaire du correcteur.** C'est la question à initiative de la partie A : on attend une
démarche explicitée (quelles raies, pourquoi celles-là), le calcul mené jusqu'au nombre, et surtout les
incertitudes — que l'énoncé demande explicitement. Trois erreurs guettent. (i) Prendre $\mu = m_{H}$ :
l'écart n'est que de $3 \%$ sur $\mu$, donc $1,5 \%$ sur $d_{0}$, mais c'est une faute de modèle, la masse réduite
étant définie par l'énoncé. (ii) Confondre $\tilde{B}$ et $2\tilde{B}$ : l'espacement entre raies voisines d'une même
branche vaut $2\tilde{B}$, et l'écart entre les deux raies centrales vaut $4\tilde{B}$. (iii) Oublier la division par deux
dsaenls'icnhcieffrrteitsusdiegnriefilcaatitvifes lcoorhsédreuntpsa(siscaigtero $\tilde{B}$ is $\rightarrow$ au $dp_{0}$ lu(sr)ancienevacuatrrpéaes).grEannfidn-c,huosne.résultat sans unité ou

**Question Q14**

**Stratégie.** Le doublement affecte toutes les raies : la cause doit être une propriété de la molécule,
pas de l'appareil. Les données de l'énoncé donnent l'abondance naturelle de deux isotopes du chlore
— c'est l'indice. On vérifie que l'écart prévu est de l'ordre du $cm^{-1}$, donc observable.
**Rédaction.** Le chlore naturel est un mélange de deux isotopes, $3^{5}Cl$ ( $76 \%$) et $3^{7}Cl$ ( $24 \%$).
L'échantillon contient donc deux espèces, $H^{35}Cl$ et $H^{37}Cl$, qui ne diffèrent que par leur masse réduite
:
$\mu_{35} = \frac{35}{36}m_{H}, \mu_{37} = \frac{37}{38}m_{H}, \frac{\mu_{37}}{\mu_{35}} = \frac{37 \times 36}{38 \times 35} = 1,0015.$

Or la liaison chimique est la même (même constante de force), de sorte que $\omega_{0} \propto \mu^{-1/2}$ : l'isotope
lourd vibre un peu plus lentement. En nombre d'onde,

$\frac{\Delta\nu\tilde_{0}}{\nu\tilde_{0}} = \frac{\mu_{35}}{\mu_{37}} - 1 = -7,5 \times 10 =\Rightarrow \Delta\nu\tilde_{0} \simeq -2,2 cm .$
$\surd -4 -1$

De même $B \propto 1/\mu$ décale légèrement les positions rotationnelles ( $\Delta\tilde{B} \simeq -0,015 cm^{-1}$, effet
secondaire). Chaque raie de $H^{35}Cl$ est donc accompagnée, à environ $2 cm^{-1}$ plus bas, de la raie
homologue de $H^{37}Cl$ :

Chaque raie est en fait un doublet isotopique $H^{35}Cl/H^{37}Cl,$
séparé d'environ $2 cm^{-1},$ la composante de plus bas nombre d'onde
(isotope lourd) étant environ trois fois moins intense $(76\%$ contre $24\%).$

L'écart prévu, $2 cm^{-1}$, est du même ordre que l'incertitude-type annoncée ( $1 cm^{-1}$) : le doublet
est effectivement à la limite de résolution, ce qui concorde avec le fait que l'énoncé ne le mentionne
qu'après coup. $\square$

**Commentaire du correcteur.** Il faut écarter les fausses pistes plutôt que les ignorer :
un dédoublement dû à l'hydrogène est exclu $(^{1}H$ représente $99,985 \%$), un artefact instrumental
n'affecterait pas toutes les raies de la même façon, et une structure fine électronique n'a pas de sens
ici. Le rapport d'intensités $76/24 \simeq 3$ est le second élément de preuve, et il est gratuit : le donner
distingue une réponse affirmée d'une réponse devinée. Enfin, la présence des abondances isotopiques
dans les données de l'énoncé est un indice qu'il faut savoir lire : une donnée fournie sert toujours à
quelque chose.
## Partie B — Cavité d'un laser

I — Cavité sans pertes

**Question Q15**

**Stratégie.** Question de cours ; on écrit les quatre équations locales avec $\rho = 0$ et $\vec{\jmath} = \vec0$ (vide).

**Rédaction.** Dans le vide, sans charge ni courant :

$div E\vec = 0 ; div B\vec = 0 ; -r\rightarrow otE\vec = -\frac{\partial B\vec}{\partial t} ; -r\rightarrow otB\vec = \mu_{0}\epsilon_{0}\frac{\partial E\vec}{\partial t}$

(respectivement : Maxwell-Gauss, Maxwell-flux (ou Maxwell-Thomson), Maxwell-Faraday, Maxwell-
Ampère). $\square$

**Commentaire du correcteur.** Deux fautes fréquentes : oublier de préciser que $\rho = 0$ et
$\vec{\jmath} = \vec0$ (l'énoncé demande les équations dans le vide, il faut donc dire ce qu'on a annulé), et écrire
$-r$ li $\rightarrow o$ g $t$ n $B$ e $\vec$ e $=$ t n $\mu e_{0}\vec{\jmath}$ p $+$ eu $\mu t_{0}$ p $\epsilon_{0}$ a $\partial s_{t}$ n $E\vec$ uisraen.s supprimer le terme de courant. Nommer les quatre équations coûte une

**Question Q16**

**Stratégie.** On prend le rotationnel de Maxwell-Faraday et on utilise l'identité du formulaire, en
exploitant $div E\vec = 0$.

**Rédaction.** Prenons le rotationnel de Maxwell-Faraday :

$-r\rightarrow ot\bigl(-r\rightarrow otE\vec\bigr) = -\frac{\partial}{\partial t}\bigl(-r\rightarrow otB\vec\bigr) = -\mu_{0}\epsilon_{0}\frac{\partial^{2}E\vec}{\partial t^{2}},$

l'interversion des dérivations spatiale et temporelle étant licite pour des champs de classe $\mathcal{C}^{2}$. Le
Dfo'romùulaire donne $-r\rightarrow ot(-r\rightarrow otE\vec) = -g-ra\rightarrow d(divE\vec) - \Delta E\vec = -\Delta E\vec$, puisque $div E\vec = 0$ dans le vide (Q15).

$\Delta E\vec - \frac{1}{c^{2}} \frac{\partial^{2}E\vec}{\partial t^{2}} = \vec0$ avec $c = \sqrt{0 0}\frac{1}{\mu \epsilon}$

qui est l'équation de d'Alembert à trois dimensions, de célérité $c = 2,998 \times 10^{8} m \cdot s^{-1}$ : la célérité
de la lumière dans le vide. $\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est l'annulation du terme
$-g$ L$-r$ e $a\rightarrow d$ se $($ c $d$ o $iv$ nd $E\vec$ p$)$ o:ineltleesrtepdoese«spurréMcisaexrwleallc-éGléaruitsés d»,ancsomlemveidde,emetaenldleés:erdaoitnfnaeurss $c$ e $=$ en $1/$ p $\surd$ ré $\mu$ sen $\epsilon$ ceedtescahvaarlgeeusr.

$0 0$
numérique.

**Question Q17**

**Stratégie.** On injecte l'onde plane progressive harmonique dans l'équation de d'Alembert, en
notation complexe.
$j(\omega t-\vec k\vec{\cdot r}) 2 2 2$
L'éq **R** u **é** at **d** i **a** on **ct** d **io** e **n** d**.**'APleomur $b_{\frac{E\vec}{er}}$ t $=d_{\frac{E_{0}}{e Q}}$ 1 $e$ 6 donne $\vec{u}_{y}$, les opérateurs se réduisent à $\Delta \rightarrow -k$ et $\partial_{t} \rightarrow -\omega$ .

$\Bigl(-k^{2} + \frac{\omega^{2}}{c^{2}}\Bigr)E\vec = \vec0.$

Cette égalité doit valoir pour un champ non identiquement nul, d'où la relation de dispersion

$k^{2} = \frac{\omega^{2}}{c^{2}}$ soit $k = \frac{\omega}{c} (k > 0)$

Le vide n'est pas dispersif : les vitesses de phase $\omega/k$ et de groupe $d\omega/dk$ valent toutes deux $c$. $\square$
**Commentaire du correcteur.** Il faut justifier qu'on peut simplifier par $E\vec$ (champ non nul),
sans quoi on divise par zéro. Attention également à ne pas confondre la relation de dispersion
(relation entre $\omega$ et $k$) avec la structure de l'onde (transversalité), qui n'est pas demandée ici.

**Question Q18**

**Stratégie.** Sur un conducteur parfait, le champ est nul à l'intérieur du métal ; la relation de
passage fournie ne permet de discontinuité que sur la composante **normale** du champ électrique,
donc la composante tangentielle s'annule à la surface. Le champ $E\vec$ étant selon $\vec{u}_{y}$, il est tangentiel
aux deux miroirs.
**Rédaction.** Le champ total dans la cavité s'écrit

$E\vec (x,t) = \bigl(E_{0+} e^{-jkx} + E_{0-} e^{+jkx}\bigr)e^{j\omega t} \vec{u}_{y}.$

Dans un conducteur parfait, le champ électromagnétique est nul. Appliquons la relation de passage
du formulaire en un point du miroir $M_{1}$ ( $x = 0$), en prenant le milieu $1$ = le conducteur et le milieu
$2$ = le vide de la cavité, de sorte que $\vec{n}_{12} = \vec{u}_{x}$ :

$E\vec(M_{2},t) - E\vec(M_{1},t) = \frac{\sigma(M,t)}{\epsilon_{0}} \vec{u}_{x}.$

$\{ =\}\{_{\vec{0}} \}$

Le second membre est porté par $\vec{u}_{x}$ : la composante selon $\vec{u}_{y}$ du champ dans la cavité est donc nulle
en $x = 0$. Le même raisonnement en $x = L$ (avec $\vec{n}_{12} = -\vec{u}_{x}$) donne l'annulation en $x = L$. Comme
$e^{j\omega t} /= 0$ :
$E_{0+} + E_{0-} = 0$ et $E_{0+} e^{-jkL} + E_{0-} e^{+jkL} = 0$

$\square$

**Commentaire du correcteur.** L'énoncé renvoie explicitement au formulaire : il faut donc
s'en servir, et non asséner « la composante tangentielle est continue ». Le raisonnement en une
ligne est : le saut de $E\vec$ est **normal** à l'interface, donc la composante tangentielle est continue, donc
nulle puisqu'elle est nulle dans le métal. Attention aussi à ne pas écrire la condition sur le champ
magnétique (qui, lui, est discontinu par les courants surfaciques) : la question porte sur $E\vec$.

**Question Q19**

**Stratégie.** On élimine entre les deux relations de Q18 et on impose que la solution soit non
$\frac{E_{0-}}{on d}$
triviale : c'est la conditi e quantification.
**Rédaction.** La première relation de Q18 donne $E_{0-} = -E_{0+}$. En reportant dans la seconde :

$E_{0+}\bigl(e^{-jkL} - e^{+jkL}\bigr) = 0 \Leftarrow\Rightarrow -2j E_{0+} sin(kL) = 0.$

Si $= 0$, alors $E_{0-} = 0$ et le champ est identiquement nul : il n'y a pas de rayonnement. Pour
$\frac{E_{0+}}{mod}$
un e non trivial, il faut donc

$sin(kL) = 0 \Leftarrow\Rightarrow kL = m\pi, m \in \mathbb{Z} \Leftarrow\Rightarrow k = \frac{m\pi}{L}.$

La relation de dispersion (Q17) $k = \omega/c = 2\pi\nu/c$ donne alors $\frac{2\pi\nu_{m}}{c} = \frac{m\pi}{L}$, soit

$\nu = m \times FSR$ avec $FSR = \frac{c}{2L}, m \in \mathbb{N}^{\ast}$
$\frac{m \nu \nu}{\ast}$

La restriction $m \in \mathbb{N}$ s'impose : $m = 0$ donne $k = 0$ donc un champ nul, et $m < 0$ redonne les
mêmes ondes stationnaires (le changement $m \rightarrow -m$ revient à échanger les rôles de $E_{0+}$ et $\frac{E_{0-}}{E_{0+}}$). $\square$

**Commentaire du correcteur.** Deux exigences. (i) Justifier l'exclusion de la solution $= 0$
: sans cela, la quantification n'est pas démontrée, elle est postulée. (ii) Justifier $m \geq 1$, que l'énoncé
impose (« entier naturel non nul ») : le mode $m = 0$ correspond à un champ nul, ce n'est pas

un mode. Le contrôle physique est immédiat : $L = m\lambda/2$, la cavité contient un nombre entier de
demi-longueurs d'onde, avec un nœud sur chaque miroir.

$M_{1}$ **mode** $m = 3$ **:** $L = 3\lambda/2 M_{2}$

**ventre**

**nœuds**

$\lambda/2 x$
$0 L$

Figure 3: Onde stationnaire dans la cavité sans pertes (mode $m = 3$). Les deux miroirs parfaitement
conducteurs imposent un nœud de champ électrique en $x = 0$ et $x = L$ (question Q18), d'où
$L = m\lambda/2$ et $\nu_{m} = mc/2L$. L'enveloppe est tracée en trait plein et en pointillé : le champ oscille
entre ces deux courbes sans se propager.

**II — Cavité avec pertes**

**Question Q20**

**Stratégie.** $R$ et $T$ sont des rapports d'intensités, donc de puissances surfaciques : leur somme égale
à $1$ traduit un bilan de puissance sur le miroir.
**Rédaction.** Les intensités $I_{i}$, $I_{r}$ et $I_{t}$ sont proportionnelles aux puissances transportées par les
ondes incidente, réfléchie et transmise à travers une même section. La relation

$R + T = 1 \Leftarrow\Rightarrow I_{r} + I_{t} = I_{i}$

signifie que la puissance lumineuse incidente sur le miroir $M_{1}$ se répartit intégralement entre l'onde
réfléchie et l'onde transmise :

Le miroir n'absorbe ni ne diffuse d'énergie (et n'en crée pas) :
la relation $R + T = 1$ est la conservation de l'énergie électromagnétique
au niveau du miroir.

$\square$

**Commentaire du correcteur.** Une réponse d'une ligne suffit, mais elle doit mentionner
l'hypothèse cachée : pas d'absorption. Dans un miroir réel, une fraction $A$ de l'énergie est absorbée
ou diffusée et l'on a $R + T + A = 1$ ; c'est d'ailleurs cette absorption résiduelle qui limite la finesse
des vraies cavités. Dire seulement « c'est la conservation de l'énergie » sans dire ce qu'on néglige,
c'est ne répondre qu'à moitié.

**Question Q21**

**Stratégie.** La relation est une superposition linéaire : en $x = 0^{+}$, l'onde qui part vers la droite a
deux origines, et une seule pour chacun des deux coefficients fournis.
**Rédaction.** Plaçons-nous juste à l'intérieur de la cavité, en $x = 0^{+}$. L'onde qui s'y propage vers
la droite, d'amplitude complexe $E_{D}$, résulte de la superposition de deux contributions, les équations
de Maxwell et les relations de passage étant linéaires :
• la fraction du faisceau de pompe (amplitude $E_{p}$, incident depuis l'extérieur, se propageant vers la
droite) qui traverse le miroir $M_{1}$ : elle contribue pour $\tau E_{p}$ ;

• l'onde interne qui revient de $M_{2}$ (amplitude , se propageant vers la gauche) et qui se réfléchit
$\frac{E_{G}}{ur}$
sur la face interne de $M_{1}$ : elle contribue po $r E_{G}$, l'énoncé précisant que $r$ ne dépend pas du
sens de traversée du miroir.
D'où
$E_{D} = \tau E_{p} + r E_{G}$

C'est le bilan des ondes sortant vers la droite du miroir $M_{1}$, en fonction des deux ondes qui y arrivent.
$\square$

**Commentaire du correcteur.** La difficulté n'est pas physique mais géométrique : il faut
identifier correctement quelles ondes arrivent sur $M_{1}$ (la pompe par la gauche, l'onde interne par la
droite) et laquelle en sort vers la droite. Sur une copie, un petit schéma avec quatre flèches étiquetées
vaut mieux qu'un paragraphe. Mentionner que $r$ et $\tau$ sont indépendants du sens de traversée n'est
pas une formalité : c'est ce qui autorise à employer le même $r$ pour une réflexion interne que pour
une réflexion externe.

**Question Q22**

**Stratégie.** L'onde qui va vers la gauche est celle qui a été réfléchie sur $M_{2}$, resté un conducteur
parfait : on applique la condition aux limites de Q18 en $x = L$. $\bigl( -_{jkx} +_{jkx}\bigr) j_{\omega t}$
**Rédaction.** Dans la cavité, le champ s'écrit $\frac{E\vec}{ir}(x,t) = E_{D}e + E_{G}e e \vec{u}_{y}$, les
amplitudes $E_{D}$ et étant définies en $x = 0$. Le m oir $M_{2}$ est inchangé (conducteur parfait) :
$\frac{E_{G}}{mp}$
d'après Q18, le cha électrique tangentiel s'y annule, soit en $x = L$
$E_{D} e^{-jkL} + E_{G} e^{+jkL} = 0.$

D'où, en multipliant par $e^{-jkL}$ :
$E_{G} = -E_{D} e^{-2jkL}$

L'interprétation est directe : l'onde effectue un aller-retour sur la longueur $L$, ce qui lui fait accumuler
le déphasage $2kL$, et se réfléchit sur $M_{2}$ avec un coefficient en amplitude $-1$ (d'où le signe moins).
$\square$

**Commentaire du correcteur.** Deux pièges de facteur $2$. D'abord le déphasage est $2kL$ (aller
et retour), pas $kL$. Ensuite le coefficient de réflexion en amplitude sur un conducteur parfait vaut
$-1$ et non $+1$ : oublier ce signe déplace les résonances d'une demi-période et fait trouver, en Q27,
des modes en $kL = (m + \frac{1}{2})\pi$, en contradiction avec Q19.

**Question Q23**

**Stratégie.** On élimine $E_{G}$ entre Q21 et Q22.
**Rédaction.** En reportant $E_{G} = - e^{-2jkL}$ (Q22) dans $E_{D} = \tau + rE_{G}$ (Q21) :
$\frac{E_{D}}{2jkL} \frac{E_{p}}{2jk}$

$\sqrt{T}E_{D} =\sqrt{1 - R}\tau E_{p} -\surd r E_{D} e^{-} \Leftarrow\Rightarrow E_{D}\bigl(1 + r e^{-} L\bigr) = \tau E_{p}.$

Avec $r = - R$ et $\tau = =$ :
$\sqrt{R}$
$\frac{E_{D}}{E_{p}} = \surd_{\frac{1 -}{R}_{-2jkL}}$
$1 - e$
$\sqrt{R}$
Le dénominateur ne s'annule jamais puisque $< 1$ : la division est licite pour tout $k$. $\square$
$\sqrt{R}$
**Commentaire du correcteur.** Le signe de $r$ est ici décisif : avec $r = -$ , le signe moins de
Q22 se change en signe moins au dénominateur, ce qui place les résonances en $kL = m\pi$. Une erreur
de signe donne une expression formellement voisine mais des résonances décalées, contradictoires
avec Q19. Vérifier que le dénominateur ne s'annule pas (sinon $I_{D}/I_{p}$ serait infini, ce qui n'a pas de
sens physique) est un contrôle rapide et apprécié.

**Question Q24**

**Stra** $\surd$ **t ie.** L'intensité est proportionnelle au module carré de l'amplitude complexe ; on développe
$\frac{ég}{R} -_{2jkL} 2 2 2$
$\vert1 - e \vert$ et on fait apparaître $sin (kL)$ à l'aide de $1 - cos2\theta = 2sin \theta$.
**Rédaction.** Les deux ondes considérées se propagent dans le même milieu (le vide), donc
$I \propto \vert E\vert^{2}$ avec le même coefficient de proportionnalité :

$2$
$\frac{I_{D}}{I_{p}} = \vert\frac{E_{D}}{E_{p}}\vert = \frac{1 - R}{\vert -^{2jkL}\vert^{2}}1 - \sqrt{R}e .$

Or $\vert1 - \sqrt{R}e^{-2jkL}\vert^{2} = \bigl(1 - \sqrt{R}cos2kL\bigr)^{2} + Rsin^{2} 2kL = 1 + R - 2\sqrt{R}cos(2kL),$

et, avec $1 - cos(2kL) = 2sin^{2}(kL)$ :
$1 + R - 2\sqrt{R}cos(2kL) = \bigl(1 - \sqrt{R}\bigr)^{2} + 2\sqrt{R}\bigl(1 - cos2kL\bigr) = \bigl(1 - \sqrt{R}\bigr)^{2} + 4\sqrt{R} sin^{2}(kL).$

$\sqrt{R} 2$
En factorisant par $(1 - )$ :

$\frac{I_{D}}{I_{p}} = \frac{1 - R}{\bigl( \bigr)^{2}}\sqrt{R} \cdot \surd_{\frac{1}{R}} ,$
$1 + \frac{4}{\bigl( \bigr)^{2}}\sqrt{R} sin (kL)$
$1 - 2$
$1 -$

c'est-à-dire la forme annoncée, avec

$\sqrt{R} \sqrt{R} \sqrt{R}$
$g = \frac{1 - R}{\bigl( \bigr)^{2}}\sqrt{R} = \frac{\bigl(1 - \bigr)\bigl(1 + \bigr)}{\bigl( \bigr)^{2}}\sqrt{R} = \frac{1 +}{1 -}\sqrt{R}$

$1 - 1 -$

$\square$
$\sqrt{R} \sqrt{R}$
**Commen** $\surd$ **t e du correcteur.** La forme factorisée $g = (1 + )/(1 - )$ est préférable à
$\frac{air}{R}_{2}$
$($ é $1$ cr$-$ ire $R\vert)1/-(1\sqrt{R}- e_{-2})_{jkL}$: $\vert_{2}$ ell $=$ e s $1$ e $+$ ca $R$ lcu$-$ le $2\surd d_{\frac{e t}{R}}c$ ê $o$ te $s($ e $2$ t $kL$ m$)$ ondtermeaqnudee $g$ de $\rightarrow$ n $\infty$ e pqasuaonudbl $R$ ier $\rightarrow$ le $1$ d.ouPbièlegepdroedcuailtcu; lle:

contrôle est $R = 0$ (miroir transparent) $\Rightarrow g = 1$ et $I_{D} = I_{p}$, ce qui est bien le résultat attendu.

**Question Q25**

**Stratégie.** Le coefficient devant $sin^{2}(kL)$ est énorme pour $R = 96,0 \%$ : on le chiffre, puis on
encadre le rapport hors résonance et à la résonance.
$\sqrt{R} \sqrt{R} -_{2}$
**Rédaction.** Avec $R = 0,960$ : $= 0,9798$, $1 - = 2,02 \times 10$ , donc
$\sqrt{R} \sqrt{R}$
$\mathcal{M} \equiv \frac{4}{\bigl( \bigr)^{2}}\sqrt{R} = \frac{4 \times 0,9798}{\bigl( -2\bigr)^{2}} = 9,6 \times 10^{3}, g = \frac{1 +}{1 -}\sqrt{R} = 98,0.$
$1 - 2,02 \times 10$

Le rapport s'écrit $\frac{I_{D}}{I_{p}} = \frac{g}{1 + \mathcal{M}sin^{2}(kL)}$ avec $\mathcal{M} \gg 1$.

$\sqrt{\mathcal{M}} -_{2}$
• **H** $\mathcal{M}$ **o** $s$ **r** $i$ **s** $n_{2}$ **r** $($ **é** $k$ **s** $L$ **o**$)$ **n** e **a** t **n** $I$ **ce.**$/I$ Dè $\simeq$ s q $g$ u$/$ e $(\mathcal{M}\vert sisnin(k_{2}Lk)L\vert)\gg\ll1g/$. Pou $=$ r u $1$ n$,0$ e $\times$ va $1$ le $0$ ur ,tylepidquéneo $s$ m $in$ i $n_{2}($ a $k$ t $L$ eu$)$ r $=$ es $t_{\frac{1}{2}}$,doonmionbétipenart

$D p$
$I_{D}/I_{p} = 98,0/(1 + 4,8 \times 10^{3}) = 2,0 \times 10^{-2}$, soit près de $5000$ fois moins qu'au maximum : le
rayonnement de pompe ne pénètre pratiquement pas dans la cavité.
• **À la résonance.** Le rapport est maximal quand $sin^{2}(kL) = 0$, et il vaut alors $g = 98,0$ : l'intensité
stockée dans la cavité est près de cent fois celle de la pompe.

$\sqrt{R}$
$\frac{I_{D}}{I_{p}}$ est maximal, égal à $g = \frac{1 +}{1 -}\sqrt{R} \simeq 98,$ si et seulement si $sin(kL) = 0,$

c'est-à-dire pour $k = \frac{m\pi}{L}, m \in \mathbb{N}^{\ast} ;$ ailleurs $\frac{I_{D}}{I_{p}} \lesssim 1,$

soit une valeur négligeable devant le maximum $g.$

$\square$

**Commentaire du correcteur.** « Quasiment nul » se démontre avec un nombre : il faut chiffrer
$\mathcal{M}$ et comparer, pas se contenter de dire que le dénominateur est grand. Attention aussi à ne pas
confondre « nul en valeur absolue » et « négligeable devant le maximum » : hors résonance $I_{D}$ vaut
environ $2 \%$ de $I_{p}\surd$, ce qui n'est pas nul dans l'absolu mais représente $10^{-4}$ du pic. Enfin, la largeur
caractéristique $1/ \mathcal{M} \simeq 10^{-2} rad$ trouvée ici est exactement la demi-largeur qui servira en Q28 :
la calculer maintenant fait gagner du temps.

**Question Q26**

**Stratégie.** La fonction est périodique de période $\pi$ en $kL$ ; il suffit de la tracer sur quelques
périodes en respectant deux informations quantitatives : la hauteur des pics ( $g \simeq 98$) et leur largeur
( $\simeq 2 \times 10^{-2} rad$, calculée en Q25 et Q28).
**Rédaction.** La fonction $kL \mapsto g/(1 + \mathcal{M}sin^{2} kL)$ est $\pi$-périodique, paire autour de chaque
maximum. Elle vaut $g = 98,0$ en $kL = m\pi$ et chute à $g/(1 + \mathcal{M}) ,0 \times 10^{-2}$ en $kL = (m + \frac{1}{2})\pi$.
$\surd\frac{\simeq 1}{\mathcal{M}} -_{2}$
Sa largeur totale à mi-hauteur, obtenue en Q28, vaut $\Delta(kL) = 2/ = 2,0\times10 rad$, soit $0,65 \%$
de la période : la courbe est un peigne de pics extrêmement fins (fonction d'Airy), quasiment nulle
partout ailleurs.

$g = 98 \sqrt{\mathcal{M}}$
$\Delta(kL) = 2/ = 2,0 \times 10^{-2}$ **rad**
$80$

$I/^{p} 60 m_{i-hauteur} g_{/2}$
$I^{D}$
$40$

$20 m = 1 m = 2 m = 3$ **(numéros de mode)**

$00 \pi 2\pi 3\pi$

$kL$ (rad)

Figure 4: Rapport $I_{D}/I_{p}$ en fonction de $kL$ pour $R = 96,0 \%$ (fonction d'Airy). Les pics de résonance,
de hauteur $g = 98$, sont situés en $kL = m\pi$ ; leur largeur totale à mi-hauteur $2,0\times10^{-2} rad$ représente
$0,65 \%$ de la période $\pi$. Entre deux pics, le rapport tombe au minimum à $g/(1 + \mathcal{M}) \simeq 10^{-2}$.

$\square$

**Commentaire du correcteur.** Un tracé sans échelle ne vaut rien : il faut porter les axes
nommés, la position des pics ( $m\pi$), leur hauteur ( $g = 98$, calculée en Q25) et leur largeur. Erreur
fréquente : dessiner des pics larges, en oubliant que $\mathcal{M} \simeq 10^{4}$ les rend cinquante fois plus étroits que
l'espacement. Erreur de période : la fonction est de période $\pi$ en $kL$ (et non $2\pi$), car c'est $sin^{2}$ qui
intervient.

**Question Q27**

**Stratégie.** Les maxima trouvés en Q25 définissent les modes ; on les convertit en fréquences par la
relation de dispersion, puis on compare à Q19.
**Rédaction.** D'après Q25, le rapport $I_{D}/I_{p}$ est maximal pour $k_{m} = \frac{m\pi}{L}$, $m \in \mathbb{N}^{\ast}$. La relation

de dispersion $k = 2\pi\nu/c$ (Q17) donne

$\nu_{m} = \frac{ck_{m}}{2\pi} = m \frac{c}{2L}$ d'où $FSR_{\nu}^{\prime} = \nu_{m+1} - \nu_{m} = \frac{c}{2L} = FSR_{\nu}$

Comparaison avec la cavité sans pertes (Q19). Les modes sont aux mêmes fréquences et l'intervalle
spectral libre est inchangé : rendre un miroir partiellement transparent ne déplace pas les résonances,
puisque la condition d'interférence constructive après un aller-retour ( $2kL = 2m\pi$) est la même. Ce
qui change est la nature des modes :
• sans pertes, seules les fréquences $\nu_{m}$ sont autorisées, les autres correspondant à un champ
rigoureusement nul : le spectre est un ensemble discret ;
• avec pertes, toutes les fréquences peuvent exister dans la cavité, mais elles n'y pénètrent
efficacement qu'au voisinage des $\nu_{m}$ : les modes deviennent des résonances de largeur finie $\Delta\nu_{c}$,
d'autant plus fines que $R$ est proche de $1$.
$\square$

**Commentaire du correcteur.** Répondre « $FSR_{\nu}^{\prime} = c/2L$, identique » est exact mais très
court pour une question qui demande explicitement de comparer. L'apport attendu est la différence
qualitative : discrétisation stricte d'un côté, résonances de largeur finie de l'autre — c'est cette
largeur qui donne un sens à la finesse introduite juste après. Attention à ne pas croire que la
transparence du miroir « décale » les modes : le calcul de Q23–Q25 montre le contraire, et un
décalage contredirait Q19.

**Question Q28**

**Stratégie.** On détermine la largeur à mi-hauteur d'un pic en $kL$, on la convertit en fréquence
(relation affine entre $kL$ et $\nu$), puis on forme le rapport avec $FSR_{\nu}^{\prime}$.

**Rédaction.** (a) Largeur d'un pic en $kL$. Le maximum vaut $g$ ; la mi-hauteur est atteinte lorsque
$\sqrt{R}$
$1 + \mathcal{M}sin^{2}(kL) = 2 \Leftarrow\Rightarrow sin^{2}(kL) = \frac{1}{\mathcal{M}}, \mathcal{M} = \frac{4}{(1 - )^{2}}\sqrt{R} .$

$\sqrt{\mathcal{M}}$
Au voisinage d'un maximum $kL = m\pi + \delta$, on a $sin(kL) = \pm si\surd n \pm\delta$ car $\delta$ reste petit ( $1/ =$
$-_{2} \frac{\delta \simeq}{\mathcal{M}}$
$1,0 \times 10 \ll 1$). La mi-hauteur correspond donc à $\delta_{1/2} = \pm1/$ , d'où la largeur totale
$\sqrt{R}$
$\Delta(kL) = \surd_{\frac{2}{\mathcal{M}}} = \frac{1 -}{R^{1/4}}.$

(b) Passage aux fréquences. $kL = \frac{2\pi\nu L}{c} = \frac{\pi\nu}{FSR^{\prime}}$ : la relation entre $kL$ et $\nu$ est linéaire, donc

$\nu$
les largeurs se correspondent : $\Delta(kL) = \frac{\pi \Delta\nu_{c}}{FSR^{\prime}}$. Par conséquent

$\nu$
$\prime \sqrt{\mathcal{M}}$
$\mathcal{F} = \frac{FSR_{\nu}}{\Delta\nu_{c}} = \frac{\pi}{\Delta(kL)} =\Rightarrow \mathcal{F} = \frac{\pi}{2} = \frac{\pi R^{1/4}}{1 -}\sqrt{R}$

$\sqrt{R} 1_{/4}$
(c) Application numérique ( $R = 0,960$, $= 0,97980$, $R = 0,98985$) :
$\mathcal{F} = \frac{\pi \times 0,98985}{1 - 0,97980} = \frac{3,1096}{2,0204 \times 10^{-2}} =\Rightarrow \mathcal{F} \simeq 1,54 \times 10^{2}$

Ce résultat est cohérent avec l'hypothèse $\Delta\nu_{c} \ll FSR_{\nu}^{\prime}$ faite par l'énoncé, puisque $\Delta\nu_{c} = FSR_{\nu}^{\prime}/154$.
$\square$

**Comment** $\surd$ **a du correcteur.** Trois points de rigueur. (i) L'approximation $sin\delta \simeq \delta$ doit être
$\frac{ire}{\mathcal{M}}$
justifiée par $1/ \ll 1$, ce qui est vrai ici mai $\surd$ s faux pour un miroir médiocre ; sans cette hypothèse
lc(eieiicq)auIliclupflaeuremxtaevctétrdidfieoetnrrnalenarsacpioothr $\Delta$ téer $($ re $k$ nl $L$ ace$)$ laa $=$ rvge $2$ ecu $a$ rl $r$' $c$ hs $s$ ay $i$ n $n$ ps $($ o $1$ tr$/$ hecèas $\mathcal{M}$ elcud$)$ le., el('tiéin)co'Lensactécleo(n $\Delta$ mv $\nu$ êemrsnieoénagrlg $k$ igu $L$ ema $\leftrightarrow$ benlet $\nu$ dqeeusvitasnleitnrvéli'arIiaSreLe)n: :Qcu'4en4set.

$c$
finesse de $1,5$ l'aurait invalidée.

**Question Q29**

**Stratégie.** Relier la finesse à la largeur spectrale de la lumière émise, puis la largeur spectrale au
temps — donc à la longueur — de cohérence, grandeur qui gouverne directement la faisabilité d'une
expérience d'interférences.
**Rédaction.** À intervalle spectral libre fixé, une grande finesse signifie une largeur de raie
$\Delta\nu_{c} = FSR_{\nu}/\mathcal{F}$ très petite : la lumière émise est d'autant plus monochromatique. Or le temps
de cohérence d'une source est relié à sa largeur spectrale par $\tau_{c} \simeq 1/\Delta\nu_{c}$, d'où une longueur de
cohérence
$\ell_{c} = c\tau_{c} \simeq \frac{c}{\Delta\nu_{c}} = \frac{c\mathcal{F}}{FSR_{\nu}} = \frac{c\mathcal{F}}{c/2L} = 2L\mathcal{F}.$

Une grande finesse donne une raie très fine, donc une longueur de cohérence
$\ell_{c} \simeq 2L\mathcal{F}$ très grande : on peut faire interférer les deux voies d'un
interféromètre avec une différence de marche importante sans perdre le contraste.

Interprétation physique du résultat $\ell_{c} = 2L\mathcal{F}$ : la finesse compte, à un facteur près, le nombre
d'allers-retours qu'effectue la lumière dans la cavité avant d'en sortir ; la longueur de cohérence est
simplement la longueur du train d'ondes ainsi accumulé. Cela autorise les mesures interférométriques
de très grande sensibilité (mesure de petits déplacements, métrologie des longueurs, spectroscopie à
haute résolution). $\square$

**Commentaire du correcteur.** La réponse « la raie est plus fine » est vraie mais n'est pas
edneccoorheéurennacvea $\rightarrow$ ntadgiefféproeunrcel'idnetemrfaérrcohmeéatcrciees:siibllfea.uCt'feasitreexleacliteenmfiennetslseec $\rightarrow$ hemlairngeduurcsopuercstrsaulrel $\rightarrow$ a colohnégrueneucer

temporelle. À l'inverse, invoquer la « puissance » ou la « directivité » du laser répond à côté : ces
qualités ne dépendent pas de la finesse.
## Partie C — Milieu amplificateur d'un laser

**I — Évolution de populations**

**Question Q30**

**Stratégie.** Chaque processus est une « réaction » d'ordre 1 par rapport à l'espèce qui disparaît :
sa vitesse volumique est le produit de la constante de vitesse par la population de l'état de départ.
$v =$ **R** $k$ **é** $[X$ **da**$]$. **c** E **ti** n **on** id**.** ePntoiufiranutn,eproéuarctcihoanqude'oprdrorece1ss $X$ us $\rightarrow$, l'e $Y$ spdèececoqnusitdainstpeardaeîtv:itesse $k$, la loi de vitesse est

processus réaction constante loi de vitesse

pompage $M_{\ast}\rightarrow_{\ast} M_{\ast}^{\ast\ast} \Gamma v_{pomp} = \Gamma n_{1}$

désexcitation non radiative $M \rightarrow M_{\ast} k_{nr} \frac{v_{nr} = k_{nr} n_{3}}{v_{abs} = \beta n_{1}}$
absorption $M_{\ast}\rightarrow M \beta$
émission stimulée $M_{\ast} \rightarrow M \beta \frac{v_{stim} = \beta n_{2}}{v_{spont} = An_{2}}$
émission spontanée $M \rightarrow M A$

$\square$

**Commentaire du correcteur.** L'unique difficulté est de ne pas se tromper d'espèce de départ
: l'absorption part de $M$ (donc $n_{1}$) et l'émission stimulée de $M^{\ast}$ (donc $n_{2}$), avec la **même** constante
$\beta$ — c'est cette égalité, posée par l'énoncé, qui produira la différence de populations $\Delta n$ en Q34. Les
cinq processus sont demandés : en oublier un (typiquement le non radiatif) coûte la suite, puisque
$dn_{3}/dt$ en dépend.

**Question Q31**

**Stratégie.** On recense les processus qui font varier $n_{1}$ (population de l'état fondamental $M$) et on
affecte à chacun le signe correspondant à sa consommation ou sa production.
**Rédaction.** L'état fondamental $M$ intervient dans quatre des cinq processus :
• (ilteersmt e **co**$-$ **ns** $v$ **omm** $=$ **é**$-$ p $\beta$ a $n$ r le) ;pompage $M \rightarrow M^{\ast\ast}$ (terme $-v_{pomp} = -\Gamma n_{1}$) et par l'absorption $M \rightarrow M^{\ast}$

$abs 1$
• i $M$ l $e_{\ast}$ s $\rightarrow$ t **pr** $M$ **odu** (t **i** e **t** rpmaer l $+$'é $v$ missi $=$ on $+$ sp $\beta$ o $n$ nt)a;née $M^{\ast} \rightarrow M$ (terme $+v_{spont} = +An_{2}$) et par l'émission stimulée

$stim 2$
• il n'intervient pas dans la désexcitation non radiative $M^{\ast\ast} \rightarrow M^{\ast}$.

La vitesse de variation de $n_{1}$ est la somme algébrique de ces contributions :

$\frac{dn_{1}}{dt} = -\Gamma n_{1} + An_{2} + \beta n_{2} - \beta n_{1}$

ce qui est bien la relation proposée. $\square$

**Commentaire du correcteur.** Le mot « justifier » impose de dire, processus par processus,
pourquoi le terme est là et avec quel signe — recopier la relation en la déclarant « évidente » ne vaut
rien. Un contrôle utile : les termes en $n_{1}$ sont tous négatifs (l'état fondamental ne peut que se vider
par les processus qui en partent) et les termes en $n_{2}$ tous positifs. Autre contrôle : le processus non
radiatif n'apparaît pas, ce qui est cohérent puisqu'il ne touche ni $M$ ni le fondamental.

**Question Q32**

**Stratégie.** Même recensement pour $M^{\ast}$ (population $n_{2}$) et $M^{\ast\ast}$ (population $n_{3}$).
**Rédaction. Pour** $M^{\ast}$ **:** il est produit par la désexcitation non radiative ( $+k_{nr}n_{3}$) et par
l'absorption ( $+\beta n_{1}$) ; il est consommé par l'émission stimulée ($-\beta n_{2}$) et par l'émission spontanée
($-An_{2}$). D'où
$\frac{dn_{2}}{dt} = k_{nr} n_{3} + \beta n_{1} - \beta n_{2} - An_{2}$

**Pour** $M^{\ast\ast}$ **:** il est produit par le pompage ( $+\Gamma n_{1}$) et consommé par la désexcitation non radiative
($-k_{nr}n_{3}$). D'où
$\frac{dn_{3}}{dt} = \Gamma n_{1} - k_{nr} n_{3}$

$\square$

**Commentaire du correcteur.** Erreur classique : faire apparaître $\Gamma$ dans l'équation de $n_{2}$ ou
$k_{nr}$ dans celle de $n_{1}$. Le pompage relie $M$ à $M^{\ast\ast}$ sans passer par $M^{\ast}$ — c'est tout l'intérêt du laser
à trois niveaux, comme le montre la figure 5. Contrôle immédiat : chaque constante de vitesse doit
apparaître exactement deux fois dans le système (une fois en $-$, une fois en $+$), sauf $\beta$ qui apparaît
quatre fois (absorption et émission stimulée).

**Question Q33**

**Stratégie.** Sommer les trois équations et constater que tout se compense.
**Rédaction.** En additionnant les trois relations (Q31 et Q32) :

$\frac{d}{dt}(n_{1} + n_{2} + n_{3}) = \bigl(-\Gamma n_{1} + An_{2} + \beta n_{2} - \beta n_{1}\bigr)$

$+ \bigl(k_{nr}n_{3} + \beta n_{1} - \beta n_{2} - An_{2}\bigr) + \bigl(\Gamma n_{1} - k_{nr}n_{3}\bigr) = 0,$

tous les termes se compensant deux à deux ( $\pm\Gamma n_{1}$, $\pm\beta n_{1}$, $\pm\beta n_{2}$, $\pm An_{2}$, $\pm k_{nr}n_{3}$). Donc

$n_{1} + n_{2} + n_{3} =$ constante

Interprétation. Les cinq processus ne font que redistribuer l'espèce $M$ entre ses trois niveaux d'énergie
: aucune molécule n'est créée ni détruite. La somme $n_{1} + n_{2} + n_{3}$ est donc la concentration totale
de $M$ dans le milieu amplificateur, imposée par la préparation de celui-ci et conservée au cours du
fonctionnement du laser. C'est la conservation de la matière. $\square$

**Commentaire du correcteur.** La question comporte deux demandes : le calcul (« vérifier »)
et le sens (« interpréter »). Beaucoup de copies s'arrêtent au calcul. L'interprétation doit dire que
la grandeur conservée est la concentration totale de l'espèce, pas « l'énergie » : l'énergie du milieu,
elle, varie (elle est fournie par le pompage et évacuée par les photons et les collisions).

**Question Q34**

**Stratégie.** En régime stationnaire, les trois dérivées sont nulles. L'équation en $n_{3}$ donne $n_{1}$ en
fonction de $n_{3}$ ; celle en $n_{2}$ donne alors $n_{2}$ ; on soustrait.
**Rédaction.** Régime stationnaire : $dn_{1}/dt = dn_{2}/dt = dn_{3}/dt = 0$.
(i) $\frac{dn_{3}}{dt} = 0$ donne $\Gamma n_{1} = k_{nr}n_{3}$, soit

$n_{1} = \frac{k_{nr}}{\Gamma} n_{3}$

( $\Gamma > 0$ : le pompage est effectif, sinon aucun régime laser n'est possible).
(ii) $\frac{dn_{2}}{dt} = 0$ donne $k_{nr}n_{3} + \beta n_{1} = (\beta + A)n_{2}$, d'où, en remplaçant $k_{nr}n_{3} = \Gamma n_{1}$ :

$(\Gamma + \beta)n_{1} = (\beta + A)n_{2} =\Rightarrow n_{2} = \frac{\Gamma + \beta}{\beta + A} n_{1} = \frac{k_{nr}n_{3}}{\Gamma} \cdot \frac{\Gamma + \beta}{\beta + A}$

( $\beta + A > 0$, les constantes de vitesse étant positives).
(iii) Par différence :

$\Delta n = n_{2} - n_{1} = \frac{k_{nr}n_{3}}{\Gamma} \bigl(\frac{\Gamma + \beta}{\beta + A} - 1\bigr) = \frac{k_{nr}n_{3}}{\Gamma} \cdot \frac{\Gamma + \beta - \beta - A}{\beta + A},$

soit
$\Delta n = \frac{k_{nr} (\Gamma - A)}{\Gamma(\beta + A)} n_{3}$

Vérification. La troisième équation ( $dn_{1}/dt = 0$) n'est pas indépendante : elle redonne $(\Gamma + \beta)n_{1} =$
$(A + \beta)n_{2}$, déjà obtenue en (ii) — cohérence attendue, puisque la somme des trois équations est
identiquement nulle (Q33). $\square$

**Commentaire du correcteur.** Il faut vérifier que les divisions sont licites ( $\Gamma /= 0$, $\beta + A /= 0$)
et surtout ne pas s'étonner que le système stationnaire soit de rang $2$ et non $3$ : c'est la conséquence
directe de la loi de conservation de Q33, et le repérer évite de chercher une équation supplémentaire
inexistante. Contrôle dimensionnel : $\Delta n$ doit être homogène à $n_{3}$, ce qui impose au préfacteur d'être
sans dimension — il l'est bien, $k_{nr}$, $\Gamma$, $\beta$ et $A$ étant toutes des constantes de vitesse d'ordre 1, donc
en $s^{-1}$.

**Question Q35**

**Stratégie.** Étudier le signe du résultat de Q34 : tous les facteurs sauf un sont manifestement
positifs.
**Rédaction.** Dans l'expression $\Delta n = \frac{k_{nr}(\Gamma - A)}{\Gamma(\beta + A)}n_{3}$, les grandeurs $k_{nr}$, $\Gamma$, $\beta$, $A$ sont des

constantes de vitesse, donc strictement positives, et $n_{3} \geq 0$ est une concentration. Le signe de
$\Delta n$ est donc celui de $\Gamma - A$ (pour $n_{3} > 0$, c'est-à-dire dès que le pompage fonctionne) :

$\Delta n > 0 \Leftarrow\Rightarrow \Gamma > A$

Interprétation physique. $\Gamma$ est la constante de vitesse du pompage, qui remplit l'état excité $M^{\ast}$ (via
$M^{\ast\ast}$, la relaxation non radiative étant très rapide), et $A$ celle de l'émission spontanée, qui le vide.
L'inversion de population exige donc que le pompage alimente le niveau haut plus vite que l'émission
spontanée ne le dépeuple. C'est le seuil de fonctionnement du laser : sans pompage suffisamment
intense, la population reste majoritairement dans l'état fondamental (situation ordinaire d'un milieu
à l'équilibre) et le milieu absorbe au lieu d'amplifier — ce que confirmera Q40. $\square$

**Commentaire du correcteur.** La condition doit être justifiée par une véritable étude de signe :
affirmer « il faut $\Gamma > A$ » sans dire que tous les autres facteurs sont positifs, c'est sauter l'argument.
Remarquer que $\beta$ n'intervient pas dans la condition (il n'apparaît qu'au dénominateur, positif) est
un point fin et exact : l'émission stimulée réduit l'inversion, mais ne peut jamais l'annuler ni en
changer le signe.

**II — Bilan de puissance électromagnétique dans le milieu amplificateur**

**Question Q36**

**Stratégie.** Passer les cinq processus en revue et se demander, pour chacun, s'il échange de l'énergie
avec l'onde laser — c'est-à-dire avec le mode cohérent qui se propage selon $+\vec{u}_{x}$.
**Rédaction.**
• é **P** cole **o** nc **m** ttrri **p** ibq **a** uu **g** ee **e**,par(sé $M$ aacut $\rightarrow$ iboinl $M$ an $c^{\ast}h^{\ast}$ di)me :li'qolun'éedn)e,erlàagsiueernpe;roialvunite'rynetinfdrté'euqrnvueieennsctoeuqrqucu'eienedcxiertleélcertieedumureefna(til,sacesenearfiuxdaelanspteorlemséptpueo,dpiduéé.lachtIiaolrnngsee.

• **D** th **é** er **s** m **ex** iq **c** u **it** e **a** p **ti** a **o** r **n** co **n** l **o** lis **n** io **r** n **a** s **d**. **i** N **at** e **iv** co **e** n(t $M$ ri $b^{\ast\ast}$ ue $\rightarrow$ pa $M$ s$.^{\ast}$) : sans émission de photon, l'énergie part en agitation

• **A** las **b** e **s** r **o**, **r** d **p** e **t** p **io** u **n** iss(a $M$ nce $\rightarrow$ vo $M$ l $u^{\ast}$ m)iq: uceha $\hslash$ q $\omega$ u $\beta$ e $n$ év.énement retire un photon $\hslash\omega$ à l'onde. Perte pour l'onde

$1$

• d $\hslash$ **É** $\omega$ i **m** re $\beta$ c **i** $n$ **s** t **s** io **i**. **o** n **n**, m **st** ê **i** m **m** e **u** p **lé** h **e** as(e $M$, $\ast$ m $\rightarrow$ ême $M$ é)n:erlgeiep)h:otoilns'éamjoisuteestàcol'hoénrdeen.t aGveacinl,e dpehoptuoinssainncciedevnotlu(mmiêqmuee

$2$
• ed **É** se **m** tpp **i** h **s** ra **s** és **i** le **o** ev **n**;éei **s** l **p** snu **o**'ra **n** pl **t** ep **a** a **n** mr **é** tili **e** ieen(u $M$ t e $p^{\ast}$ ta $\rightarrow$ sraay $M$ uon)fan:iésleceehpaouhrosltaodsneure.msLto'édémenei:srgedilaelen $\hslash$ se $\omega$ su $A$ tnp $n$ e $e_{2}$ drdipruaeerctpuioonnuitraélld'éoaentvodoierleulamesteesrae.tnsderetlaemtiopns

Gain : émission stimulée.
Pertes : absorption, et émission spontanée (rayonnée hors du faisceau).
Sans effet direct : pompage et désexcitation non radiative.

$\square$

**Commentaire du correcteur.** La question demande explicitement de trier : répondre
uniquement sur les processus qui comptent, sans dire pourquoi les deux autres sont exclus, ne
répond qu'à la moitié de la demande. Le point délicat est l'émission spontanée : elle produit bien
des photons, mais incohérents et isotropes — c'est pourquoi elle ne figure pas au gain, alors qu'elle
épuise le niveau excité au détriment du faisceau. C'est exactement ce terme que la forme imposée
en Q37 compte en $-p(\omega)$.

**Question Q37**

**Stratégie.** Bilan d'énergie sur la tranche $[x,x+dx]$ de section $S$ : variation de l'énergie contenue $=$
flux entrant $-$ flux sortant $+$ échanges avec la matière, comptés d'après Q36. On remplace ensuite
$u_{ém}$ par $\Pi/c$ et $\beta$ par $bu_{ém}$.
**Rédaction.** Soit la tranche comprise entre $x$ et $x + dx$, de section $S$, donc de volume $Sdx$.
Pendant $dt$, l'énergie électromagnétique qu'elle contient, $u_{ém}(x,t)S dx$, varie pour trois causes :
• le flux du vecteur de Poynting : il entre $\Pi(x,t)S dt$ en $x$ et il sort $\Pi(x + dx,t)S dt$ en $x + dx$, soit
un apport net $-\frac{\partial\Pi}{\partial x}S dxdt$ ;

• l'émission stimulée et l'absorption, qui ajoutent et retirent des photons $\hslash\omega$ au rythme $\beta n_{2}$ et $\beta n_{1}$
par unité de volume : $+\hslash\omega \beta (n_{2} - n_{1})S dxdt$ ;
• l'émission spontanée, qui prélève $\hslash\omega An_{2}$ par unité de volume et de temps et le rayonne hors du
faisceau : $-\hslash\omega An_{2} S dxdt$.

Le bilan s'écrit donc, après division par $S dxdt$ :

$\frac{\partial u_{ém}}{\partial t} = -\frac{\partial\Pi}{\partial x} + \hslash\omega \beta (n_{2} - n_{1}) - \hslash\omega An_{2}.$

On y reporte les deux relations fournies, $\Pi = cu_{ém}$ (donc $u_{ém} = \Pi/c$) et $\beta = bu_{ém} = b\Pi/c$ :
$\frac{1}{c} \frac{\partial\Pi}{\partial t} = -\frac{\partial\Pi}{\partial x} + \frac{b\hslash\omega (n_{2} - n_{1})}{c} \Pi - \hslash\omega An_{2},$

soit, en regroupant,

$\frac{\partial\Pi}{\partial x} + \frac{1}{c} \frac{\partial\Pi}{\partial t} = \gamma(\omega)\Pi(x,t) - p(\omega)$ avec $\gamma(\omega) = \frac{b\hslash\omega (n_{2} - n_{1})}{c}$ et $p(\omega) = An \hslash\omega$
$\frac{2}{-3 -1 -3}$

Contrôle d'homogénéité. $\partial\Pi/\partial x$ est en $W \cdot m$ ; $p(\omega) = An_{2}\hslash\omega$ est bien en $s \cdot m \cdot J = W \cdot m^{-3}$
; et $\gamma\Pi$ impose $[\gamma] = m^{-1}$, ce que confirme $[b\hslash\omega n/c] = (m^{3} J^{-1} s^{-1})(J)(m^{-3})/(ms^{-1}) = m^{-1}$. $\square$

**Remarque.** Le bilan ci-dessus porte sur l'énergie du faisceau laser, c'est-à-dire du mode cohérent
qui se propage selon $+\vec{u}_{x}$ et dont $\Pi$ est le flux surfacique. Les photons spontanés, isotropes et sans
relation de phase, n'appartiennent pas à ce mode : la puissance volumique $\hslash\omega An_{2}$ qu'ils emportent
est soustraite au bilan du faisceau, ce qui est la convention de signe imposée par l'énoncé. Ce terme
ne joue de toute façon aucun rôle dans la suite, la condition $p \ll \gamma\Pi$ étant admise dès la question
suivante.

**Commentaire du correcteur.** Le bilan doit être posé sur un système explicitement défini (la
tranche $[x,x + dx]$ de section $S$), sur une durée $dt$, avec tous les termes affectés de leur signe : c'est
la forme attendue de tout bilan local en physique. Deux pièges de conversion : $\beta$ dépend de $x$ et $t$ à
travers $u_{ém}$, il ne doit pas rester dans le résultat (l'énoncé impose une expression en fonction de $A$,
$b$, $n_{1}$, $n_{2}$, $c$ et $\hslash\omega$) ; et il faut bien remplacer $u_{ém}$ par $\Pi/c$ dans les deux endroits où il apparaît, y
compris dans $\beta$ — c'est là qu'apparaît le caractère proportionnel à $\Pi$ du terme de gain. Le contrôle
d'homogénéité est ici particulièrement rentable.

**Question Q38**

**Stratégie.** Traduire la condition en termes de vitesses de processus, en utilisant $\gamma\Pi = \hslash\omega\beta\Delta n$
obtenu au cours de Q37.
**Rédaction.** D'après le calcul de Q37, $\gamma(\omega)\Pi = \hslash\omega bu_{ém}(n_{2} - n_{1}) = \hslash\omega \beta \Delta n$, tandis que
$p(\omega) = \hslash\omega An_{2}$. La condition s'écrit donc

$p(\omega) \ll \gamma(\omega)\Pi \Leftarrow\Rightarrow An_{2} \ll \beta \Delta n$

c'est-à-dire : la vitesse d'émission spontanée est très petite devant le gain net par émission stimulée.
Commentaire physique. C'est la condition qui définit un laser. Les photons produits par
émission stimulée sont cohérents avec l'onde (même direction, même phase, même fréquence), ceux de
l'émission spontanée sont émis au hasard. Si l'émission spontanée dominait, le dispositif rayonnerait
une lumière incohérente, isotrope et large en fréquence — une lampe. La condition $p \ll \gamma\Pi$ garantit
au contraire une lumière directive, monochromatique et cohérente : c'est le sens même de l'acronyme
« amplification de la lumière par émission stimulée de radiation ». $\square$

**Commentaire du correcteur.** L'énoncé demande de commenter « au regard de la nature de
la lumière que l'on souhaite obtenir » : la réponse doit nommer les propriétés attendues (cohérence,
monochromaticité, directivité) et les rattacher au caractère cohérent du photon stimulé. Se contenter
de « le terme $p$ est négligeable, on peut le supprimer » répond à la forme, pas à la question. Notons
au passage que cette condition est plus exigeante que celle de Q35 : $\Gamma > A$ assure $\Delta n > 0$, mais il
faut de plus une onde suffisamment intense (via $\beta = bu_{ém}$) pour que l'émission stimulée l'emporte.

**Question Q39**

**Stratégie.** En régime stationnaire, l'équation aux dérivées partielles devient une équation
différentielle linéaire du premier ordre à coefficients constants en $x$.
**Rédaction.** En régime stationnaire $\partial\Pi/\partial t = 0$ et $\Pi$ ne dépend plus que de $x$ ; l'équation de
Q37 devient
$\frac{d\Pi}{dx} = \gamma(\omega)\Pi(x) - p(\omega).$

C'est une équation linéaire du premier ordre à coefficients constants. Sa solution générale est la
somme de la solution générale de l'équation homogène, $\Pi_{h}(x) = Ke^{\gamma x}$, et de la solution particulière
constante $\Pi_{p} = p/\gamma$ (pour $\gamma /= 0$). Avec $\Pi(0) = \Pi_{0}$ :

$\Pi(x) = \Bigl(\Pi_{0} - \frac{p(\omega)}{\gamma(\omega)}\Bigr)e^{\gamma(\omega)x} + \frac{p(\omega)}{\gamma(\omega)}.$

La condition admise $p \ll \gamma\Pi$ signifie précisément $p/\gamma \ll \Pi$ : le terme constant est négligeable devant
les deux autres, et
$\Pi(x) = \Pi_{0} e^{\gamma(\omega)x}$

$\square$

**Commentaire du correcteur.** Deux façons de perdre des points ici : oublier la solution
particulière (l'équation est avec second membre), ou au contraire la conserver alors que l'énoncé a

posé $p \ll \gamma\Pi$ deux questions plus haut. Donner la solution complète puis la simplifier en invoquant
explicitement l'hypothèse est la rédaction la plus sûre. Ne pas oublier non plus d'utiliser la condition
initiale imposée, $\Pi_{0} = \Pi(x = 0)$, que l'énoncé fournit pour cela.

**Question Q40**

**Stratégie.** Lire l'expression de $\gamma$ obtenue en Q37 : sa dimension ( $m^{-1}$) et son signe (celui de $\Delta n$)
donnent tout.
**Rédaction.** Interprétation. $\gamma(\omega) = \frac{b\hslash\omega \Delta n}{c}$ est homogène à l'inverse d'une longueur (Q37).

D'après Q39, $\Pi(x) = \Pi_{0}e^{\gamma x}$ : $\gamma$ est le coefficient de gain linéique du milieu amplificateur, c'est-àdire le taux de variation relatif de l'intensité par unité de longueur parcourue, $\gamma = \frac{1}{\Pi} \frac{d\Pi}{dx}$. Sa valeur

apbasro $e$ lu. e définit une longueur caractéristique $1/\vert\gamma\vert$ sur laquelle l'intensité est multipliée (ou divisée)

Discussion du signe. Comme $b$, $\hslash\omega$ et $c$ sont positifs, $\gamma$ a le signe de $\Delta n = n_{2} - n_{1}$ :
• $\Delta n > 0$ (inversion de population) : $\gamma > 0$, l'intensité croît exponentiellement avec $x$. L'émission
stimulée ( $\propto n_{2}$) l'emporte sur l'absorption ( $\propto n_{1}$) : le milieu amplifie l'onde — c'est l'effet laser.
• $\Delta n < 0$ (situation ordinaire, le niveau bas plus peuplé que le haut) : $\gamma < 0$ et $\Pi(x) =$
$\Pi$ d$'_{0}$ a $eb^{-}s^{\vert}o^{\gamma}r^{\vert x}$ ptdioécnro $\vert\gamma$ ît $\vert$ e:xlpeomneinliteiuelaletmtéennute. lO'onnrdeet.rouve la loi d'absorption de Beer-Lambert, de coefficient

• $\Delta n = 0$ (populations égales, milieu saturé) : $\gamma = 0$, le milieu est transparent.

Lien avec Q35. L'amplification exige $\gamma > 0$, donc $\Delta n > 0$, donc — d'après Q34 et Q35, en
régime stationnaire — $\Gamma > A$ : la constante de vitesse du pompage doit dépasser celle de l'émission
spontanée. La condition cinétique de Q35 est exactement la condition énergétique d'amplification.

$\gamma(\omega) = \frac{b\hslash\omega \Delta n}{c}$ est le gain linéique$; \gamma > 0 \Leftarrow\Rightarrow \Delta n > 0 \Leftarrow\Rightarrow \Gamma > A$ (milieu amplificateur)$.$

$\square$

$\gamma > 0$ **:** $\Delta n > 0$**, amplification**
$\gamma < 0$ **:** $\Delta n < 0$**, absorption**
$\Pi^{0} e$
$/)$
$x($
$\Pi$
$1$
$1/e$
$0 1/\vert\gamma\vert 2/\vert\gamma\vert 3/\vert\gamma\vert$

$x$ (longueur parcourue dans le milieu)

Figure 5: Évolution spatiale du flux d'énergie en régime stationnaire, $\Pi(x) = \Pi_{0}e^{\gamma x}$ (Q39). Le signe
de $\gamma$, donc celui de l'inversion de population $\Delta n$, décide entre amplification (courbe rouge, effet
llaosnegru)eeutr asuttrélnauqauteiollne ld'ientBeneesrit-éLavmarbieerdt'u(ncofuarcbteeubrle $e$ u.e). L'abscisse est graduée en unités de $1/\vert\gamma\vert$,

**Commentaire du correcteur.** La question demande trois choses : interpréter $\gamma$, discuter son
signe, et faire le lien avec Q35 — les trois doivent apparaître. L'interprétation « gain linéique » n'est
convaincante que si l'on donne sa dimension ( $m^{-1}$) et la longueur caractéristique associée. Le cas
$\Delta n < 0$ ne doit pas être expédié : c'est la situation habituelle de la matière, et reconnaître alors la
loi de Beer-Lambert du cours de chimie analytique montre l'unité du propos.

**III — Considérations expérimentales pour un laser à colorant compact**

**Question Q41**

**Stratégie.** La couleur perçue d'une solution colorée est la couleur complémentaire de celle qu'elle
absorbe ; la couleur d'une émission se lit directement sur la longueur d'onde.
**Rédaction.** (a) Le nom « Bleu ». L'énoncé indique que la solution de Bleu de Nil A présente
une bande d'absorption entre $550$ et $620 nm$ environ, c'est-à-dire dans le vert–jaune–orangé. La
lumière blanche qui traverse la solution est donc appauvrie dans cette gamme ; l'œil perçoit la
couleur complémentaire de celle qui est absorbée. Le complémentaire du jaune-orangé (autour de
$585 nm$, milieu de la bande) est le bleu.

La solution absorbe le vert-jaune-orangé $(550$– $620 nm)$ : elle apparaît bleue, d'où son nom.

(b) Couleur de l'émission laser. La figure 6 montre que l'émission laser s'étend de $687$ à $704 nm$
environ, avec un maximum vers $695 nm$. Cette gamme se situe à l'extrémité rouge du spectre visible
(le visible s'arrête vers $780 nm$) :

L'émission laser est rouge (rouge profond, autour de $695 nm).$

$\square$

**Commentaire du correcteur.** Deux erreurs symétriques. La première consiste à dire que la
solution est bleue parce qu'elle absorbe le bleu : c'est l'inverse, un colorant apparaît de la couleur
qu'il n'absorbe pas. La seconde consiste à annoncer « infrarouge » pour l'émission : $695 nm$ est encore
dans le visible, même si le titre de l'article de Lahoz et al. parle de « IR dye laser » (l'appellation
commerciale du colorant, pas la nature du rayonnement). Il faut lire la valeur sur l'axe de la figure
6, ce qui tranche sans hésitation.

**Question Q42**

**Stratégie.** Refaire le raisonnement de Q19, en tenant compte de ce que la cavité est remplie d'un
milieu d'indice $n$ : la célérité y vaut $c/n$. On exprime ensuite les longueurs d'onde des modes et on
calcule l'écart entre deux modes voisins.
**Rédaction.** (a) Modes de la cavité remplie. Dans le colorant, la célérité de l'onde est $v = c/n$,
donc la relation de dispersion devient $k = \omega/v = n\omega/c$. La condition aux limites est inchangée
(nœud de champ sur chaque miroir, Q18–Q19), soit $kL = m\pi$ :

$\frac{n2\pi\nu_{m}}{c}L = m\pi =\Rightarrow \nu_{m} = m \frac{c}{2nL}$ et $FSR_{\nu} = \frac{c}{2nL}.$

Ce n'est autre que le résultat de Q19 où l'on a remplacé $c$ par $c/n$.
(b) Passage aux longueurs d'onde. La longueur d'onde dans le vide du mode $m$ est $\lambda_{m} = c/\nu_{m} =$
$\frac{2nL}{m}$. L'intervalle spectral libre en longueur d'onde est l'écart entre deux modes consécutifs :

$FSR_{\lambda} = \lambda_{m} - \lambda_{m+1} = 2nL\bigl(\frac{1}{m} - \frac{1}{m + 1}\bigr) = \frac{2nL}{m(m + 1)}.$

Or les numéros de mode valent ici $m \simeq 650$ (figure 6) : $m + 1 \simeq m$ à $0,15 \%$ près, et $\frac{2nL}{m^{2}} =$

$\frac{1}{2nL} \bigl(\frac{2nL}{m}\bigr)^{2} = \frac{\lambda_{m}}{2nL}^{2}$. D'où

$FSR_{\lambda} \simeq \frac{\lambda^{2}}{2nL}$

qui est bien la formule de l'article. $\square$

**Commentaire du correcteur.** Deux points sont à ne pas escamoter. (i) L'indice : la formule
contient $n$ précisément parce que la cavité est remplie de colorant ; en oubliant l'indice, on se
trompe de $36 \%$ sur $L$ en Q43. (ii) L'approximation $m(m + 1) \simeq m^{2}$ doit être justifiée par $m \gg 1$,
ce que la figure 6 fournit ( $m \simeq 650$). On peut aussi obtenir le résultat en différentiant $\lambda = c/\nu$
(p $\vert$ e $d$ t $\lambda$ it $\vert$ e $=$ sse $\lambda^{2}$ su $\vert d$ p $\nu$ p $\vert$ l$/$ é $c$ m),emntaaiisrel.e calcul exact ci-dessus est plus court et ne demande aucune hypothèse de

**Question Q43**

**Stratégie.** Relever $FSR_{\lambda}$ et $\lambda$ sur la figure 6, puis inverser la formule de Q42. On contrôle ensuite
le résultat par une seconde méthode indépendante : le numéro de mode.
**Rédaction.** (a) Lecture de la figure 6. Sur le spectre principal, les pics étiquetés vont du mode
$664$ (à $\lambda \simeq 687,7 nm$) au mode $649$ (à $\lambda \simeq 703,7 nm$), soit $15$ intervalles pour $16,0 nm$ :

$FSR_{\lambda} \simeq \frac{16,0}{15} = 1,07 nm.$

L'insert confirme cette lecture : il porte $FSR_{\lambda}$ en fonction du numéro de mode, avec des valeurs
comprises entre $1,02$ et $1,08 nm$ sur l'axe vertical gradué de $1,00$ à $1,12 nm$. On retient $FSR_{\lambda} \simeq$
$1,06 nm$ au voisinage de $\lambda \simeq 695 nm$ (centre du spectre).
(b) Longueur de la cavité. La formule de Q42 s'inverse en $L = \frac{\lambda^{2}}{2nFSR_{\lambda}}$ :

$2$
$L = \frac{\bigl(695 \times 10^{-9}\bigr)}{2 \times 1,3587 \times 1,06 \times 10^{-9}} = \frac{4,83 \times 10^{-13}}{2,88 \times 10^{-9}} =\Rightarrow L \simeq 1,7 \times 10^{-4} m = 0,17 mm$

(c) Contrôle par une seconde méthode. Les numéros de mode sont indiqués sur la figure : le pic
le plus intense, à $\lambda \simeq 695,0 nm$, porte le numéro $m = 657$. Or $\lambda_{m} = 2nL/m$ (Q42), soit

$L = \frac{m\lambda_{m}}{2n} = \frac{657 \times 695 \times 10^{-9}}{2 \times 1,3587} = 1,68 \times 10^{-4} m.$

Les deux déterminations, indépendantes (l'une par l'espacement des pics, l'autre par leur
numérotation absolue), coïncident à $1 \%$ près : la valeur $L \simeq 0,17 mm$ est solide. Elle est bien «
infra-millimétrique », comme l'annonce l'énoncé. $\square$

**Commentaire du correcteur.** L'erreur la plus coûteuse est d'oublier l'indice $n$ : on trouverait
alors $L = 0,23 mm$, incompatible avec la numérotation des modes. Deuxième piège : mesurer $FSR_{\lambda}$
sur deux pics voisins seulement, ce qui donne une valeur bruitée ; utiliser les quinze intervalles
disponibles divise l'incertitude de lecture par quinze. Enfin, le contrôle par le numéro de mode est
gratuit ici — la figure donne $m$ — et vaut mieux qu'un long discours : deux méthodes indépendantes
qui concordent valident à la fois la lecture et le modèle.

**Question Q44**

**Stratégie.** La finesse est un rapport de deux écarts de fréquence pris au même endroit du spectre
:dénlaomcionnavteerusrio,nqufirésqeuseimncpelifi $\rightarrow$ e. longueur d'onde introduit le même facteur au numérateur et au

**Rédaction.** La relation $\nu = c/\lambda$ donne, pour un petit écart autour de $\lambda$,
$\vert\Delta\nu\vert = \frac{c}{\lambda^{2}} \vert\Delta\lambda\vert,$

approximation valable dès que $\Delta\lambda \ll \lambda$ — ce qui est le cas ici, à la fois pour $FSR_{\lambda} = 1,06 nm$ et
pour $\Delta\lambda_{c} = 0,1 nm$ face à $\lambda \simeq 695 nm$ (rapports $1,5 \times 10^{-3}$ et $1,4 \times 10^{-4}$). Le pic de résonance et

l'intervalle entre modes voisins étant situés à la même longueur d'onde, le facteur $c/\lambda^{2}$ est le même
pour les deux :
$2$
$\mathcal{F} = \frac{FSR_{\nu}}{\Delta\nu_{c}} = \frac{(c/\lambda )FSR_{\lambda}}{(c/\lambda^{2})\Delta\lambda_{c}} =\Rightarrow \mathcal{F} = \frac{FSR_{\lambda}}{\Delta\lambda_{c}}$

Application numérique avec $FSR_{\lambda} = 1,06 nm$ (Q43) et $\Delta\lambda_{c} = 0,1 nm$ :

$\mathcal{F} = \frac{1,06}{0,1} \simeq 10$

La finesse de cette microcavité est de l'ordre de $10$ — quinze fois plus faible que celle de la cavité à
$R = 96,0 \%$ étudiée en Q28 ( $\mathcal{F} \simeq 154$). C'est cohérent avec la nature du dispositif : une microcavité
optofluidique, dont les interfaces réfléchissent beaucoup moins bien qu'un miroir diélectrique traité.
$\square$

**Commentaire du correcteur.** Le cœur de la démonstration est que le facteur de conversion
$c/\lambda^{2}$ est le même pour les deux écarts, ce qui suppose qu'ils sont pris au voisinage de la même
longueur d'onde et tous deux petits devant $\lambda$ : le dire explicitement, c'est répondre au « montrer
que ». Sur l'application numérique, l'énoncé demande « un ordre de grandeur » : $\mathcal{F} \simeq 10$ suffit, et
annoncer $10,6$ avec trois chiffres significatifs serait une fausse précision, $\Delta\lambda_{c}$ n'étant connu qu'à «
environ $0,1 nm$ ».

**Question Q45**

**Stratégie.** Chercher, dans les formules établies, la grandeur qui dépend du liquide — et non de la
géométrie ni du colorant.
**Rédaction.** Les positions des modes et leur espacement sont donnés par (Q42)

$\lambda_{m} = \frac{2nL}{m}$ et $FSR_{\lambda} = \frac{\lambda^{2}}{2nL}.$

Dans ces relations, $L$ est fixé par la géométrie du dispositif et $m$ est un entier : la seule grandeur
susceptible de varier avec l'environnement est

$n,$ l'indice optique de la solution remplissant la cavité$.$

Or l'indice d'un liquide dépend à la fois de sa température (par sa masse volumique — c'est l'origine
du « temperature sensor ») et de sa composition chimique (l'énoncé souligne que l'indice de la
solution est « pratiquement égal à celui du solvant éthanol pur à $20 \circ C$ », donc qu'il change si l'on
change le solvant ou si l'on y dissout autre chose — c'est le « chemical sensor »).
Le principe du capteur est donc : mesurer le déplacement des pics du spectre d'émission (ou la
variation de $FSR_{\lambda}$), en déduire $\delta n$ par $\frac{\delta\lambda_{m}}{\lambda_{m}} = \frac{\delta n}{n}$, et remonter à la température ou à la composition.

La grande sensibilité vient de ce que les pics sont fins et nombreux : un déplacement de $0,1 nm$ sur
$695 nm$, soit $\delta n/n \simeq 10^{-4}$, est déjà mesurable. $\square$

**Commentaire du correcteur.** Répondre « la longueur d'onde d'émission » est insuffisant :
c'est l'observable, pas le paramètre sensible que la question demande. Répondre « la longueur $L$
de la cavité » n'est pas défendable non plus : la dilatation thermique du support existe, mais elle
ne dépend pas de la composition chimique du liquide, et l'article parle d'un capteur des deux. La
chaîne complète — $n$ varie, donc $\lambda_{m}$ se déplace, donc on mesure — est ce qui fait la valeur de la
réponse.

**Question Q46**

Question à prise d'initiative (numéro souligné dans l'énoncé) : la démarche est explicitée, chiffrée,
et illustrée par un schéma.

**Stratégie.** Tout se joue sur un seul nombre : passer de $L = 0,17 mm$ à $L = 1 m$ multiplie
la longueur de cavité par $6 \times 10^{3}$, donc divise l'intervalle spectral libre d'autant. On chiffre le
nouvel ISL, on le compare à la largeur de la bande de gain du colorant (inchangée) et au pouvoir de
résolution d'un spectromètre, puis on trace.
**Rédaction.** (a) Ce qui change et ce qui ne change pas. Les miroirs sont inchangés, donc $R$ —
donc la finesse $\mathcal{F} \simeq 10$ — est inchangée (Q28 : $\mathcal{F}$ ne dépend que de $R$). Le colorant est inchangé,
donc la bande sur laquelle le milieu amplifie est la même : l'enveloppe du spectre reste celle de la
figure 6, d'une largeur de l'ordre de $\Delta\lambda_{gain} \simeq 20 nm$ autour de $695 nm$. Seule la longueur de cavité
change, $L = 1 m$.
(b) Nouvel intervalle spectral libre. D'après Q42 :

$2$
$FSR_{\lambda} = \frac{\lambda^{2}}{2nL} = \frac{\bigl(695 \times 10^{-9}\bigr)}{2 \times 1,3587 \times 1} = 1,8 \times 10^{-13} m = 1,8 \times 10^{-4} nm,$

et en fréquence $FSR_{\nu} = \frac{c}{2nL} = 1,1 \times 10^{8} Hz = 110 MHz$. Les modes sont donc $6 \times 10^{3}$ fois plus

resserrés que dans la microcavité. Le nombre de modes contenus dans la bande de gain est

$N \simeq \frac{\Delta\lambda_{gain}}{FSR_{\lambda}} = \frac{20}{1,8 \times 10^{-4}} \simeq 1 \times 10^{5}.$

La largeur de chaque pic vaut $\Delta\lambda_{c} = FSR_{\lambda}/\mathcal{F} \simeq 1,8 \times 10^{-5} nm$, et le numéro du mode central est
$m = 2nL/\lambda \simeq 3,9 \times 10^{6}$.
(c) Allure du spectre observé. Un spectromètre de laboratoire résout au mieux $10^{-2}$ à $10^{-1} nm$,
soit $10^{2}$ à $10^{3}$ fois plus que l'espacement des modes : les $10^{5}$ raies sont totalement non résolues.
Le spectre enregistré apparaît donc comme une bande quasi continue, dont la forme est simplement
celle de la courbe de gain du colorant.

(a) microcavité, $L = 0,17$ mm (b) cavité traditionnelle, $L = 1$ m

$FSR\lambda = 1,06$ **nm** $FSR_{\lambda} = 1,8 \times 10^{-4}$ **nm**
$\simeq 16$ **modes résolus** $\simeq 10^{5}$ **modes non résolus**
). ).
a. a.
u( u(
$I I$

$690 695 700 705 690 695 700 705$
$\lambda$ (nm) $\lambda$ (nm)

Figure 6: Comparaison des spectres d'émission, à colorant et miroirs identiques. (a) Microcavité
de Lahoz et al. ( $L = 0,17 mm$) : les modes, espacés de $1,06 nm$, sont individuellement résolus et
numérotables — c'est la figure 6 de l'énoncé. (b) Cavité de longueur $L = 1 m$ : l'intervalle spectral
libre tombe à $1,8 \times 10^{-4} nm$, les $\sim 10^{5}$ modes de la bande de gain ne sont plus séparables et le
spectre enregistré se réduit à l'enveloppe, c'est-à-dire à la courbe de gain du colorant (en pointillé
sur le panneau (a)). La zone pleine du panneau (b) représente ce peigne non résolu.

(d) Commentaire. La conclusion est contre-intuitive et mérite d'être formulée : plus la cavité
est courte, plus le spectre est propre. C'est tout l'intérêt du dispositif de Lahoz et al. — une
cavité infra-millimétrique sélectionne naturellement quelques modes bien séparés, dont on peut
suivre individuellement le déplacement, ce qui en fait un capteur (Q45). Un laser de laboratoire
à cavité métrique, lui, émet un très grand nombre de modes simultanés : pour le rendre monomode
il faut ajouter des éléments sélectifs dans la cavité (étalon Fabry-Pérot intracavité, réseau, filtre
biréfringent), qui ne laissent survivre qu'une raie. En contrepartie, la cavité longue offre un volume

de milieu amplificateur bien plus grand, donc une puissance de sortie très supérieure : le choix de $L$
est un compromis entre pureté spectrale et puissance.

Pour $L = 1 m : FSR_{\lambda} = 1,8 \times 10^{-4} nm (FSR_{\nu} = 110 MHz),$ soit $\sim 10^{5}$ modes
dans la bande de gain, non résolus : le spectre observé est une bande
quasi continue épousant la courbe de gain du colorant.

$\square$

**Commentaire du correcteur.** C'est la seconde question à initiative, et la dernière du sujet
: l'énoncé demande explicitement « justifications à l'appui » et un commentaire. Une réponse
purement qualitative (« il y a plus de modes ») ne suffit donc pas ; il faut chiffrer $FSR_{\lambda}$, en déduire
le nombre de modes, et confronter cet espacement au pouvoir de résolution de l'instrument — c'est
cette confrontation qui justifie l'allure continue du tracé. Deux erreurs à éviter : croire que la finesse
change (elle ne dépend que de $R$, inchangé), et croire que la bande d'émission s'élargit (elle est
fixée par le colorant, inchangé). Enfin, un tracé sans axes gradués ni comparaison avec la figure 6
ne permettrait pas de voir l'effet, qui est précisément un changement d'échelle de quatre ordres de
grandeur.
