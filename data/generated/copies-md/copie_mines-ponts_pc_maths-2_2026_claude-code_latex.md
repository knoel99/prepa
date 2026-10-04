# Copie — Deuxième épreuve de mathématiques

Concours commun Mines-Ponts, session 2026 — filière PC (A2026 — MATH II PC)
Solutions périodiques d'équations différentielles

**Avertissement.** Ce document a été rédigé à partir du seul énoncé et du programme officiel de
la filière PC : c'est une copie, non un corrigé officiel. Aucune source extérieure n'est invoquée; en
particulier, aucune statistique de réussite, aucun barème et aucune attente de correction ne sont
attribués à qui que ce soit. Les blocs « Commentaire du correcteur » sont les observations propres
du rédacteur : ils signalent les pièges intrinsèques de chaque question et les exigences du programme,
rien d'autre.

**Thème et fil directeur.** Le problème étudie l'équation différentielle linéaire du second ordre
$y^{\prime\prime} + b(x)y = c(x)$, où $b$ et $c$ sont continues et $2\pi$ périodiques, et cherche à répondre à une seule
question, posée cinq fois avec des moyens différents : quand cette équation possède-t-elle une solution
périodique? Le fil directeur est le critère de la question 4 : une solution qui recolle en valeur et en
pente entre $0$ et $2\pi$ est $2\pi$ périodique. Tout le reste du sujet consiste à fabriquer une solution qui
recolle. La partie 2 le fait par le calcul explicite sur un exemple à coefficients constants; la partie 3
par un argument d'unicité fondé sur la convexité; la partie 4 par une construction algébrique en
série de sinus; la partie 5 par un argument de compacité, qui démontre le théorème général.

**Carte stratégique** (déduite de la seule structure de l'énoncé).
— Partie 1 (Q1–Q4), le socle. Quatre questions courtes, à traiter sans faute et sans lenteur. Q4 est
le résultat le plus réutilisé du sujet (parties 3 et 5) : il faut le soigner.
— Partie 2 (Q5–Q10), le calcul. Autonome, technique, sans piège conceptuel. Q5 et Q6 sont du
cours de première année. Q7 est la question fine de la partie : elle se traite en deux lignes si l'on
part de l'équation, en trois pages si l'on part de la forme des solutions.
— Partie 3 (Q11–Q14), la plus rentable. Quatre questions très courtes, chacune en deux ou trois
lignes, qui s'enchaînent mécaniquement. C'est le meilleur rapport résultat/temps du sujet.
— Partie 4 (Q15–Q21), le cœur technique. La plus longue. Elle se scinde en deux blocs : un bloc
d'analyse (Q15–Q16, majorations et dérivation terme à terme) et un bloc d'algèbre linéaire
(Q17–Q20, un argument de « degré » répété trois fois); Q21 les recolle. Q15 (l'amorçage de la
majoration) et Q16 (le double décalage d'indice) sont les deux verrous.
— Partie 5 (Q22–Q25), la plus sélective, mais accessible. Elle n'utilise que les questions 2, 3 et 4 : elle
est donc entièrement traitable même si la partie 4 a été laissée de côté. C'est le conseil stratégique
principal de ce sujet. Q22 (trouver $\mathcal{H}$) est la question qui décide; Q24 est un télescopage.
## Préliminaire — l'outil admis

Le sujet ne rappelle nulle part le théorème d'existence et d'unicité pour l'équation $(E)$, alors que
les questions 4, 22 et 25 en dépendent. Les programmes de la filière l'admettent pour les équations
différentielles linéaires : le programme de PCSI énonce « existence et unicité de la solution d'un
problème de Cauchy » en précisant que « la démonstration de ce résultat est hors programme », et
celui de PC parle d'équations différentielles linéaires résolues « en admettant le théorème de Cauchy
». On l'énonce donc une fois pour toutes, et on l'invoquera par son nom.

**Théorème de Cauchy linéaire (admis).** Soient $b$ et $c$ deux fonctions continues sur $\mathbb{R}$ à valeurs
réelles. Pour tout triplet $(x_{0},y_{0},y_{1}) \in \mathbb{R}^{3}$, il existe une unique fonction $f \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ telle que

$\forall x \in \mathbb{R}, f^{\prime\prime}(x) + b(x)f(x) = c(x), f(x_{0}) = y_{0}, f^{\prime}(x_{0}) = y_{1}.$

**C** esoll **o** leu **n** te **s** iso **é** tn **q** in **u** nj **e** ue **n** lclte **c** i) **e** vee **(** t **d** ps **i** a **m** urrlj **e**'e **n** ucn **s** ti **i** ivc **o** ei **n** tép **d** a( **e** run $\mathcal{S}$ l'ee $($ x $H$ sios$)$ ltu**)** e**.** tniLoc'ena.pdCpe'lei $($ cs $E$ att $H$ dioo$)$ nnnc $\Psi$ uul$:$ lne $\mathcal{S}$ ie $($ sn $H$ om $0)$ o $\rightarrow$ aripn $\mathbb{R}$ hsi $i^{2}$ sq$,$ mu $g$ ee, $\mapsto$ seat $\bigl($ d $g$ é $($ r $0$ i$)$ v$,$ é $ge^{\prime}($ c $0$ o$)$ ï $\bigr)$ necsidtelinavéaecirela;

$dim\mathcal{S}(H) = 2$

Par linéarité de $f \mapsto f^{\prime\prime} + bf$, $\mathcal{S}(E)$ est un sous-espace affine de direction $\mathcal{S}(H)$ dès qu'il est non
vide.
## Partie 1. Résultats généraux

**Question 1**

**Stratégie.** $\mathcal{B}(H)$ est par définition l'intersection de $\mathcal{S}(H)$ avec l'ensemble des fonctions bornées.
On applique donc la caractérisation d'un sous-espace vectoriel à l'intérieur de $\mathcal{S}(H)$, dont l'énoncé
rappelle que c'est un espace vectoriel : partie non vide et stable par combinaison linéaire.
**Rédaction.** On a $\mathcal{B}(H) = \mathcal{S}(H) \cap \mathbf{B}(\mathbb{R},\mathbb{R})$.

Inclusion. $\mathcal{B}(H) \subset \mathcal{S}(H)$ par définition.
Non vide. La fonction nulle est de classe $\mathcal{C}^{2}$, vérifie $0^{\prime\prime} + b \cdot 0 = 0$ et est bornée : $0 \in \mathcal{B}(H)$.
Stabilité. Soient $g_{1},g_{2} \in \mathcal{B}(H)$ et $\lambda \in \mathbb{R}$. La fonction $\lambda g_{1} + g_{2}$ appartient à $\mathcal{S}(H)$ car $\mathcal{S}(H)$ est
uinndéepspeancdeanvtecdteor $x$ ie.l.DEonllce $\lambda$ es $g$ t b $+$ or $g$ né $\in$ e : $\mathcal{B}$ p $(H$ ou$)$ r. tout $x \in \mathbb{R}$, $\vert\lambda g_{1}(x) + g_{2}(x)\vert \leq \vert\lambda\vert\Vert g_{1}\Vert + \Vert g_{2}\Vert$, majorant

$1 2$

$\mathcal{B}(H)$ est un sous-espace vectoriel de $\mathcal{S}(H)$

$\square$

**Commentaire du correcteur.** Question de démarrage, à expédier en cinq lignes. Deux maladresses laissent la démonstration incomplète : oublier de dire que $\mathcal{B}(H)$ est inclus dans $\mathcal{S}(H)$ (c'est
la moitié de l'énoncé), et « vérifier » la stabilité sans écrire la majoration qui prouve que la combinaison reste bornée. Le programme demande la caractérisation par la stabilité linéaire, pas la
vérification des axiomes d'espace vectoriel.

**Question 2**

**Stratégie.** Égalité de deux ensembles : double inclusion. Le seul outil est la linéarité de $f \mapsto$
$f^{\prime\prime} + bf$, qui transforme une différence de solutions de $(E)$ en solution de $(EH)$.

**Rédaction.** On suppose $f_{0} \in \mathcal{B}(E)$. Montrons $\mathcal{B}(E) = f_{0} + \mathcal{B}(H)$.
$\subset$ : soit $f \in \mathcal{B}(E)$ et $g = f - f_{0}$. Alors $g \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ et, pour tout $x \in \mathbb{R}$,

$g^{\prime\prime}(x) + b(x)g(x) = \bigl(f^{\prime\prime}(x) + b(x)f(x)\bigr) - \bigl(f_{0}^{\prime\prime}(x) + b(x)f_{0}(x)\bigr) = c(x) - c(x) = 0,$

donc $g \in \mathcal{S}(H)$. De plus $\Vert g\Vert \leq \Vert f\Vert + \Vert f_{0}\Vert < +\infty$, donc $g \in \mathcal{B}(H)$ et $f = f_{0} + g$.
$\supset$ : soit $g \in \mathcal{B}(H)$ et $f = f_{0}+g$. Alors $f \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ et $f^{\prime\prime}+bf = (f_{0}^{\prime\prime}+bf_{0})+(g^{\prime\prime}+bg) = c+0 = c$,
donc $f \in \mathcal{S}(E)$; et $f$ est bornée comme somme de deux fonctions bornées. Donc $f \in \mathcal{B}(E)$.

$\mathcal{B}(E) = f_{0} + \mathcal{B}(H) = \{f_{0} + g, g \in \mathcal{B}(H)\}$

$\square$

**Commentaire du correcteur.** Le défaut à éviter est de ne traiter qu'une inclusion — la plus
facile, $\supset$ — et de conclure. Une égalité d'ensembles se démontre par double inclusion, les deux sens
clairement annoncés. Second point de vigilance : il faut vérifier deux propriétés à chaque fois (être
solution, et être bornée); oublier le caractère borné vide la question de son contenu, puisque c'est
exactement ce qui distingue $\mathcal{B}$ de $\mathcal{S}$. Ce résultat est réemployé aux questions 13 et 22.

**Question 3**

**Stratégie.** Le calcul est immédiat une fois écrite la dérivée seconde de $T(f)$; le point à ne pas
escamoter est l'endroit précis où sert la $2\pi$ périodicité de $b$ et de $c$.
tran **R** sl **é** a **d** ti **a** o **c** n **t** $x$ **io** $\mapsto$ **n.** $x$ So $+$ it $2\pi f$, $\in$ qu $\mathcal{S}$ i e $(E$ st$)$ d. eLcalafsosnec $\mathcal{C}$ t $i_{\infty}$ on; d $T$ o $($ n $f$ c$) T: (xf)\mapsto\in \mathcal{C}f_{2}\left(x\mathbb{R}+,\mathbb{R}2)\pi$, $)$ aveesct composée de $f$ et de la

$T(f)^{\prime}(x) = f^{\prime}(x + 2\pi), T(f)^{\prime\prime}(x) = f^{\prime\prime}(x + 2\pi).$

Soit $x \in \mathbb{R}$. En appliquant l'équation $(E)$ au point $x + 2\pi$ :

$T(f)^{\prime\prime}(x) + b(x)T(f)(x) = f^{\prime\prime}(x + 2\pi) + b(x)f(x + 2\pi).$

Or $b$ est $2\pi$ périodique, donc $b(x) = b(x + 2\pi)$, d'où

$T(f)^{\prime\prime}(x) + b(x)T(f)(x) = f^{\prime\prime}(x + 2\pi) + b(x + 2\pi)f(x + 2\pi) = c(x + 2\pi) = c(x),$

la dernière égalité par $2\pi$ périodicité de $c$. Ainsi

$f \in \mathcal{S}(E) =\Rightarrow T(f) \in \mathcal{S}(E)$

$\square$

**Remarque.** Le même calcul avec $c = 0$ montre que $T$ stabilise $\mathcal{S}(H)$; et comme $\Vert T(f)\Vert = \Vert f\Vert$
(le sup sur $\mathbb{R}$ est invariant par translation), $T$ stabilise aussi $\mathcal{B}(E)$ et $\mathcal{B}(H)$. On s'en servira aux
questions 14 et 24.

**Commentaire du correcteur.** Question courte, mais où une chose précise doit apparaître :
la périodicité de $b$ et celle de $c$ doivent être invoquées, chacune à sa place. Une rédaction qui écrit
jduirseticfiteermqeunet $TT\left(ff\right)^{\prime\prime}$ e $+$ st $b$ b $T$ i $($ e $f$ n$)$ d $=$ e c $c$ la«spsear $\mathcal{C}t_{2}$ r,acneslqauteiolna»dénfienmitoionntrdeeri $\mathcal{S}$ en $(E$. A$)$ uextriegep.oint à ne pas escamoter :

**Question 4**

**Stratégie.** L'indication oriente vers $h = T(f) - f$. D'après la question 3, $T(f)$ et $f$ sont deux
solutions de $(E)$, donc $h$ est solution de $(EH)$; les deux conditions de l'énoncé disent exactement
$h(0) = h^{\prime}(0) = 0$. L'unicité de Cauchy conclut.

**Rédaction.** Posons $h = T(f) - f$, c'est-à-dire $h(x) = f(x + 2\pi) - f(x)$.
D'après la question 3, $T(f) \in \mathcal{S}(E)$; et $f \in \mathcal{S}(E)$ par hypothèse. Par linéarité (comme au sens
$\supset$ de la question 2), $h \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ et

$\forall x \in \mathbb{R}, h^{\prime\prime}(x) + b(x)h(x) = c(x) - c(x) = 0,$

donc $h \in \mathcal{S}(H)$.
Par ailleurs $h(0) = f(2\pi) - f(0) = 0$ et $h^{\prime}(0) = f^{\prime}(2\pi) - f^{\prime}(0) = 0$.

La fonction nulle est elle aussi solution de $(EH)$ et vérifie ces deux mêmes conditions initiales
en $x_{0} = 0$. Les hypothèses du théorème de Cauchy linéaire sont réunies ( $b$ et le second membre nul

sont continues sur $\mathbb{R}$) : le problème de Cauchy $\{y^{\prime\prime} + b(x)y = 0, y(0) = 0, y^{\prime}(0) = 0\}$ a une unique
solution sur $\mathbb{R}$. Donc $h = 0$, soit

$\forall x \in \mathbb{R}, f(x + 2\pi) = f(x) : f$ est $2\pi$ périodique

$\square$

$x$
$-2\pi 2\pi 4\pi$

**Figure 1** – Question 4. Une solution de $(E)$ qui recolle à la fois en valeur et en pente aux deux bouts
d'une fenêtre de longueur $2\pi$ se répète à l'identique sur toute la droite : la fonction $h = T(f)-f$ est
une solution de $(EH)$ partant de $(0,0)$, et l'unicité de Cauchy interdit toute autre issue que $h = 0$.

**Commentaire du correcteur.** C'est la question pivot du sujet : elle est réutilisée telle quelle
aux questions 14 et 25. Trois pièges. D'abord, il ne suffit pas de dire que $h$ s'annule en $0$ ainsi que
sa dérivée : sans invoquer nommément l'unicité du problème de Cauchy, on n'a rien démontré (une
fonction non nulle peut très bien vérifier $h(0) = h^{\prime}(0) = 0$). Ensuite, l'unicité s'applique à $h$ parce
que $h$ est solution d'une équation linéaire — la même que celle dont la fonction nulle est solution.
Enfin, la conclusion demandée est la périodicité sur $\mathbb{R}$ tout entier, pas seulement sur $[0,2\pi]$ : l'égalité
$f(x + 2\pi) = f(x)$ obtenue vaut bien pour tout $x$ réel, c'est le sens de $h \equiv 0$.
## Partie 2. Un exemple d'équation à coefficients constants

Dans toute cette partie, $\omega > 0$, $\omega /= 1$, $b(x) = \omega^{2}$ et $c(x) = cosx$; l'équation est $y^{\prime\prime}+\omega^{2}y = cosx$.

**Question 5**

**Stratégie.** On reporte $f_{0} = dcos$ dans l'équation et on identifie; l'hypothèse $\omega /= 1$ est exactement ce qui rend l'identification possible (absence de résonance). Pour $u$ et $v$, on part de la solution
générale de $y^{\prime\prime}+\omega^{2}y = 0$, connue depuis la première année, et on ajuste les deux conditions initiales.
**Rédaction.** Solution particulière. Pour $f_{0}(x) = dcosx$ on a $f_{0}^{\prime\prime}(x) = -dcosx$, donc

$f_{0}^{\prime\prime}(x) + \omega^{2}f_{0}(x) = d(\omega^{2} - 1)cosx.$

Cette fonction vaut $cosx$ pour tout $x$ si et seulement si $d(\omega^{2} - 1) = 1$ (la valeur en $x = 0$ donne la
condition nécessaire, et elle est visiblement suffisante). Comme $\omega > 0$ et $\omega /= 1$, on a $\omega^{2} - 1 /= 0$ et

$d = \frac{1}{\omega^{2} - 1}$

Base de $\mathcal{S}(H)$. L'équation $y^{\prime\prime} + \omega^{2}y = 0$ est linéaire du second ordre à coefficients constants,
d'équation caractéristique $r^{2} + \omega^{2} = 0$, de racines $\pm i\omega$ avec $\omega /= 0$. Ses solutions réelles sont donc
les $x \mapsto \alpha cos(\omega x) + \beta sin(\omega x)$, $(\alpha,\beta) \in \mathbb{R}^{2}$. Une telle fonction $g$ vérifie $g(0) = \alpha$ et $g^{\prime}(0) = \beta\omega$. En
résolvant :
$\forall x \in \mathbb{R}, u(x) = cos(\omega x), v(x) = \frac{sin(\omega x)}{\omega}$

Vérification : $u(0) = 1$ et $u^{\prime}(x) = -\omega sin(\omega x)$ donne $u^{\prime}(0) = 0$; $v(0) = 0$ et $v^{\prime}(x) = cos(\omega x)$ donne
$v^{\prime}(0) = 1$. $\square$

**Commentaire du correcteur.** Question de cours; le seul point réellement à justifier est pourquoi $\omega^{2} - 1 /= 0$, c'est-à-dire d'utiliser l'hypothèse $\omega /= 1$ que l'énoncé a pris soin de poser. Cette
hypothèse écarte le cas de résonance $\omega = 1$, où aucune solution de la forme $dcos$ n'existe (il faudrait
$x \mapsto \frac{x}{2} sinx$, non bornée) : le signaler d'une phrase montre qu'on a compris la structure de la partie.
Attention aussi au facteur $1/\omega$ dans $v$ : il est imposé par $v^{\prime}(0) = 1$ et il réapparaît tel quel dans le
système de la question 8.

**Question 6**

**Stratégie.** $\mathcal{S}(E)$ s'obtient par la structure affine (solution particulière $+$ solution générale de
l'homogène). Pour $\mathcal{B}(E)$, il suffit de constater que toutes ces solutions sont bornées, ce qui est propre
à cet exemple.
**Rédaction.** D'après la question 5 et la structure de l'ensemble des solutions d'une équation
linéaire (préliminaire : $\mathcal{S}(E) = f_{0} + \mathcal{S}(H)$, avec $\mathcal{S}(H) = Vect(u,v)$ de dimension $2$) :

$\mathcal{S}(E) = \bigl\{x \mapsto \frac{cosx}{\omega^{2} - 1} + Acos(\omega x) + \frac{B}{\omega} sin(\omega x) ; (A,B) \in \mathbb{R}^{2}\bigr\}$

Soit $f \in \mathcal{S}(E)$, écrite comme ci-dessus. Pour tout $x \in \mathbb{R}$,

$\vert f(x)\vert \leq \frac{1}{\vert\omega^{2} - 1\vert} + \vert A\vert + \frac{\vert B\vert}{\omega},$

majorant indépendant de $x$ : $f$ est bornée. Donc $\mathcal{S}(E) \subset \mathcal{B}(E)$, et l'inclusion réciproque est immédiate
par définition. Ainsi
$\mathcal{B}(E) = \mathcal{S}(E)$
$\square$

**Commentaire du correcteur.** Le réflexe économique est de partir de la structure affine plutôt
que de « résoudre » à nouveau. Le piège est de croire que l'égalité $\mathcal{B}(E) = \mathcal{S}(E)$ va de soi : elle est
fausse en général (dès la partie 3, $\mathcal{B}(E)$ contient au plus un élément alors que $\mathcal{S}(E)$ en contient une
infinité). Ici elle tient parce que $cos$ et $sin$ sont bornées, c'est-à-dire parce que $b = \omega^{2} > 0$ : il faut
l'écrire.

**Question 7**

**Stratégie.** Voie tentante : partir de la forme explicite de $f$ et discuter les périodes de $cosx$,
$cos(\omega x)$ et $sin(\omega x)$ — long et pénible. Beaucoup plus court : faire agir la périodicité de $f$ sur
l'équation elle-même. Si $f$ est $T$ périodique, $f^{\prime\prime}$ l'est aussi, donc le second membre $cos$ doit l'être.

**Rédaction.** Soit $f$ une solution périodique de $(E)$ et $T > 0$ une période de $f$ (une période
es'satpppolisqiutieveàp $\vert T$ ar $\vert$)c.onvention; si l'on autorise $T < 0$, alors $\vert T\vert$ est encore une période et l'argument

De $f(x + T) = f(x)$ pour tout $x$, on tire en dérivant deux fois (licite, $f$ est de classe $\mathcal{C}^{2}$) :
$f^{\prime\prime}(x + T) = f^{\prime\prime}(x)$ pour tout $x$. Alors, pour tout $x \in \mathbb{R}$,

$cos(x + T) = f^{\prime\prime}(x + T) + \omega^{2}f(x + T) = f^{\prime\prime}(x) + \omega^{2}f(x) = cosx.$

En particulier, pour $x = 0$ : $cosT = 1$, donc $T \in 2\pi\mathbb{Z}$. Comme $T > 0$, il existe $k \in \mathbb{N}^{\ast}$ tel que

$T = 2k\pi, k \in \mathbb{N}^{\ast}$

$\square$

**Commentaire du correcteur.** C'est la question la plus fine de cette partie, et la seule où l'idée
compte plus que le calcul. Deux erreurs sérieuses guettent. La première est de raisonner sur la forme
explicite de $f$ en oubliant le cas $A = B = 0$ (où $f = f_{0}$ est $2\pi$ périodique) ou en manipulant des
« périodes communes » sans preuve. La seconde, plus grave, est d'affirmer que $T$ est une période
de $cos$ et de $x \mapsto cos(\omega x)$ séparément : rien ne le garantit — seule la combinaison $f^{\prime\prime} + \omega^{2}f$ est
contrainte. Enfin il faut bien conclure $k \in \mathbb{N}^{\ast}$ et non $k \in \mathbb{Z}$ : une période est non nulle, et positive
par convention.

**Question 8**

**Stratégie.** La périodicité de $f$ de période $T = 2k\pi$ donne en particulier $f(2k\pi) = f(0)$ et
$f^{\prime}(2k\pi) = f^{\prime}(0)$. Il suffit d'écrire ces deux égalités sur la décomposition $f = f_{0} + Au + Bv$ : les
contributions de $f_{0}$ se simplifient parce que $f_{0} = dcos$ est $2\pi$ périodique, donc $2k\pi$ périodique.
**Rédaction.** D'après la question 7, $T = 2k\pi$ avec $k \in \mathbb{N}^{\ast}$. Posons $\theta = 2k\pi\omega$. Avec $u(x) = cos(\omega x)$
et $v(x) = \frac{1}{\omega} sin(\omega x)$ :

$f(x) = dcosx + Acos(\omega x) + \frac{B}{\omega} sin(\omega x), f^{\prime}(x) = -dsinx - A\omega sin(\omega x) + B cos(\omega x).$

On évalue en $0$ et en $2k\pi$, en utilisant $cos(2k\pi) = 1$ et $sin(2k\pi) = 0$ ( $k$ entier) :

$f(0) = d + A, f(2k\pi) = d + Acos\theta + \frac{B}{\omega} sin\theta,$

$f^{\prime}(0) = B, f^{\prime}(2k\pi) = -A\omega sin\theta + B cos\theta.$

La périodicité de $f$ de période $2k\pi$ donne $f(2k\pi) = f(0)$, et aussi $f^{\prime}(2k\pi) = f^{\prime}(0)$ (on dérive
$f(x + 2k\pi) = f(x)$ puis on prend $x = 0$). En reportant, et en simplifiant par $d$ dans la première
égalité :
$\left\{ \bigl(cos(2k\pi\omega) - 1\bigr)A + \frac{sin(2k\pi\omega)}{\omega} B = 0$

$\left\{-\omega sin(2k\pi\omega)A + \bigl(cos(2k\pi\omega) - 1\bigr)B = 0$

$\square$

**Commentaire du correcteur.** Question de calcul, mais deux vérifications sont nécessaires.
D'une part l'existence même de $A$ et $B$ : elle vient de la question 6, qui dit que $(u,v)$ engendre $\mathcal{S}(H)$
— l'énoncé la présuppose en écrivant « les deux réels $A,B$ tels que... ». D'autre part la disparition
de $f_{0}$ : c'est parce que $2k\pi$ est un multiple entier de $2\pi$ que $f_{0}(2k\pi) = f_{0}(0)$ et $f_{0}^{\prime}(2k\pi) = f_{0}^{\prime}(0)$;
l'écrire coûte une ligne et prouve qu'on n'a pas simplifié au hasard. Erreur de signe à surveiller :
oublier le $-\omega$ provenant de la dérivée de $u$.

**Question 9**

null **S** e **t** e **r** t **a** $f$ **té** $=$ **gi** $f$ **e.**.LIel rseysstteèmàevodier lqauqeule'isrtriaotnio8nas'léitcéridte $M\omega\bigl(e_{B}^{A}$ m $\bigr)$ pê $=$ ch $(e_{0}^{0}d)$. $et$ S $M$ i $de$ d $t$ e $M$ s'a$/=$ nn $0$ u,llear.seule solution est

$0$
**Rédaction.** Posons encore $\theta = 2k\pi\omega$. Alors

$detM = \bigl(cos\theta - 1\bigr)^{2} - \frac{sin\theta}{\omega} \times \bigl(-\omega sin\theta\bigr) = (cos\theta - 1)^{2} + sin^{2} \theta = cos^{2} \theta - 2cos\theta + 1 + sin^{2} \theta,$

d'où, avec $cos^{2} \theta + sin^{2} \theta = 1$ :

$detM = 2\bigl(1 - cos(2k\pi\omega)\bigr) = 4sin^{2}(k\pi\omega)$

Ce déterminant est nul si et seulement si $cos\theta = 1$, c'est-à-dire $2k\pi\omega \in 2\pi\mathbb{Z}$, c'est-à-dire $k\omega \in \mathbb{Z}$.
Supposons maintenant $\omega \in/ \mathbb{Q}$ et soit $f$ une solution périodique de $(E)$, de période $T = 2k\pi$ avec
$k \in \mathbb{N}^{\ast}$ (question 7). Si l'on avait $k\omega = m \in \mathbb{Z}$, alors $\omega = m/k$ serait rationnel ( $k /= 0$), ce qui
est exclu. Donc $k\omega \in/ \mathbb{Z}$ et $detM /= 0$ : la matrice $M$ est inversible, et le système homogène de la
question 8 n'admet que la solution $A = B = 0$. Par suite $f = f_{0}$.
Réciproquement $f_{0} : x \mapsto dcosx$ est bien une solution de $(E)$, et elle est $2\pi$ périodique. Conclusion :
$\omega \in/ \mathbb{Q} =\Rightarrow f_{0}$ est la seule solution périodique de $(E)$

$\square$

**Commentaire du correcteur.** Le calcul du déterminant est sans difficulté à condition de ne
pas perdre le signe : le produit des termes antidiagonaux vaut $\frac{sin\theta}{\omega} \times (-\omega sin\theta) = -sin^{2} \theta$, et il est
retranché, d'où le $+sin^{2} \theta$. Deux exigences de rédaction. Il faut passer de « $detM = 0$ » à « $k\omega \in \mathbb{Z}$
» en énonçant l'équivalence $cos\theta = 1 \Leftrightarrow \theta \in 2\pi\mathbb{Z}$; et il faut utiliser l'irrationalité au bon endroit, à
savoir sur $k\omega$ avec $k$ entier non nul, pas sur $\omega$ tout seul. Enfin la réciproque (« $f_{0}$ est bien périodique
») tient en une ligne, mais elle fait partie de l'énoncé, qui affirme que $f_{0}$ est une solution périodique.

**Question 10**

**Stratégie.** Une période commune doit être à la fois période de $cos$ (multiple de $2\pi$) et période
de $x \mapsto cos(\omega x)$ et $x \mapsto sin(\omega x)$ (multiple de $2\pi/\omega = 2\pi q/p$). Le plus simple est de proposer $2q\pi$ et
de vérifier.
**Rédaction.** Supposons $\omega = \frac{p}{q}$ avec $p,q \in \mathbb{N}^{\ast}$. Posons $T_{0} = 2q\pi > 0$ et soit $f \in \mathcal{S}(E)$ quelconque :

$f(x) = dcosx + Acos(\omega x) + \frac{B}{\omega} sin(\omega x)$ (question 6). Pour tout $x \in \mathbb{R}$ :
— $cos(x + 2q\pi) = cosx$, car $q \in \mathbb{N}^{\ast}$ donc $2q\pi$ est $u_{\ast}$ n multiple $\bigl($ entier de $2\pi\bigr)$; $\bigl($
— $\omega(x + 2q\pi) = \omega x + \frac{p}{q} 2q\pi = \omega x + 2p\pi$, et $p \in \mathbb{N}$ , donc $cos \omega(x + 2q\pi) = cos(\omega x)$ et $sin \omega(x +$

$2q\pi)\bigr) = sin(\omega x)$.
Par conséquent $f(x + 2q\pi) = f(x)$ pour tout $x \in \mathbb{R}$ :

$T_{0} = 2q\pi$ est une période commune à toutes les solutions de $(E)$

$\square$

$\sqrt{2}$
$\omega = 1/2$ : période commune $4\pi \omega =$ : jamais périodique

$x$
$4\pi 8\pi$

**Figure 2** – Questions 9 et 10. En bleu, la solution $x \mapsto -\frac{4}{3} cosx + cos \frac{x}{2}$ pour $\omega = 1/2 = p/q$ ec
$\surd\frac{av}{2}$
$q = 2$ : ell $\surd$ e e reproduit exactement après $2q\pi = 4\pi$. En rouge, la solution $x \mapsto cosx + cos( x)$
$\frac{s}{2}$
pour $\omega =$ irrationnel : les deux oscillations ne se remettent jamais en phase, et seule $f_{0}$ (obtenue
pour $A = B = 0$) est périodique.

**Commentaire du correcteur.** La question ne demande pas la plus petite période commune,
seulement une période commune : proposer $2q\pi$ et vérifier suffit, et il est inutile (et risqué) de discuter
la parité de $p$ et $q$ ou de supposer la fraction irréductible — $2q\pi$ convient dans tous les cas. Le calcul
décisif à faire figurer est $\omega \cdot 2q\pi = 2p\pi$ : c'est là que l'hypothèse « $\omega$ rationnel » travaille. Attention
enfin à ne pas oublier le terme $dcosx$, dont la période est $2\pi$ et non $2\pi/\omega$ : c'est lui qui force le
facteur $q$ dans le résultat.
## Partie 3. Unicité lorsque la fonction $b$ est négative

Dans cette partie $b(x) = -(1 + cosx)$, donc $b \leq 0$ sur $\mathbb{R}$, et $c$ est une fonction continue $2\pi$
périodique quelconque. L'équation homogène s'écrit $y^{\prime\prime} = (1 + cosx)y$.

**Question 11**

**Stratégie.** $g^{2}$ est de classe $\mathcal{C}^{2}$ ; on calcule sa dérivée seconde et on utilise l'équation pour remplacer $g^{\prime\prime}$. Le signe de $1 + cosx$ fait le reste. Comme la notion de fonction convexe ne figure pas au
programme de la filière (c'est l'énoncé qui l'introduit), on en rappelle la définition et on démontre
le critère utilisé.
**Rédaction.** Lemme (critère du second ordre). Soit $\varphi \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ telle que $\varphi^{\prime\prime} \geq 0$ sur $\mathbb{R}$. Alors
$\varphi$ est convexe, c'est-à-dire

$\forall(x,y) \in \mathbb{R}^{2}, \forall\lambda \in [0,1], \varphi\bigl(\lambda x + (1 - \lambda)y\bigr) \leq \lambda\varphi(x) + (1 - \lambda)\varphi(y).$

Preuve. $\varphi^{\prime}$ est dérivable de dérivée $\varphi^{\prime\prime} \geq 0$, donc $\varphi^{\prime}$ est croissante sur $\mathbb{R}$. Soient $x < y$ et $\lambda \in]0,1[$
(les cas $\lambda \in \{0,1\}$ et $x = y$ sont immédiats). Posons $z = \lambda x + (1 - \lambda)y$, de sorte que $x < z < y$,
$z - x = (1 - \lambda)(y - x)$ et $y - z = \lambda(y - x)$. L'égalité des accroissements finis appliquée à $\varphi$ sur $[x,z]$
puis sur $[z,y]$ fournit $c_{1} \in]x,z[$ et $c_{2} \in]z,y[$ tels que

$\varphi(z) - \varphi(x) = \varphi^{\prime}(c_{1})(z - x), \varphi(y) - \varphi(z) = \varphi^{\prime}(c_{2})(y - z).$

Comme $c_{1} < z < c_{2}$ et $\varphi^{\prime}$ est croissante, $\varphi^{\prime}(c_{1}) \leq \varphi^{\prime}(c_{2})$. Alors

$\lambda\varphi(x) + (1 - \lambda)\varphi(y) - \varphi(z) = -\lambda\bigl(\varphi(z) - \varphi(x)\bigl(\bigr) +_{\prime} (1 - \lambda)_{\prime}\bigl(\varphi(y\bigr)) - \varphi(z)\bigr)$
$= \lambda(1 - \lambda)(y - x) \varphi (c_{2}) - \varphi (c_{1}) \geq 0.$

Le lemme est démontré. $\square$
Application. Soit $g \in \mathcal{S}(H)$ et $\varphi = g^{2}$. Comme $g \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$, $\varphi \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$ avec $\varphi^{\prime} = 2gg^{\prime}$ et

$\varphi^{\prime\prime} = 2(g^{\prime})^{2} + 2gg^{\prime\prime}.$

Or $g$ est solution de $(EH)$, soit $g^{\prime\prime}(x) = (1 + cosx)g(x)$ pour tout $x$. Donc

$\varphi^{\prime\prime}(x) = 2\bigl(g^{\prime}(x)\bigr)^{2} + 2(1 + cosx)g(x)^{2}.$

Les deux termes sont positifs ou nuls : le premier est un carré, et $1 + cosx \geq 0$ pour tout $x$ réel (car
$cosx \geq -1$). Donc $\varphi^{\prime\prime} \geq 0$ sur $\mathbb{R}$ et, par le lemme,

$g^{2}$ est convexe sur $\mathbb{R}$

$\square$

**Commentaire du correcteur.** La difficulté n'est pas le calcul mais la justification du signe :
il faut dire explicitement que $1+cosx \geq 0$ pour tout $x$. Deuxième point, décisif : $\varphi^{\prime\prime} = 2(g^{\prime})^{2} +2gg^{\prime\prime}$
demande la formule de dérivation d'un produit appliquée deux fois; écrire $(g^{2})^{\prime\prime} = 2gg^{\prime\prime}$ est une faute
de calcul qui ruine la question, puisque c'est précisément le terme $2(g^{\prime})^{2}$ qui servira à la question 12.

**Question 12**

**Stratégie.** Si $g$ est bornée, $g^{2}$ est convexe et majorée; le résultat admis force $g^{2}$ constante. On
revient alors à $\varphi^{\prime\prime} = 0$ : la somme de deux termes positifs est nulle, donc chacun l'est, ce qui donne
$g^{\prime} = 0$ puis $g = 0$.
**Rédaction.** Soit $g \in \mathcal{B}(H)$, et $\varphi = g^{2}$.
Étape 1 : $\varphi$ est constante. $g$ est bornée, donc $0 \leq \varphi \leq \Vert g\Vert^{2}$ : $\varphi$ est majorée sur $\mathbb{R}$. D'après la
question 11, $\varphi$ est convexe. Le résultat admis par l'énoncé (« une fonction convexe non constante
n'est pas majorée sur $\mathbb{R}$ ») interdit à $\varphi$ d'être non constante : $\varphi$ est constante.
Étape 2 : $g = 0$. $\varphi$ constante entraîne $\varphi^{\prime\prime} = 0$, soit, pour tout $x \in \mathbb{R}$,

$2\bigl(g^{\prime}(x)\bigr)^{2} + 2(1 + cosx)g(x)^{2} = 0.$

C'est une somme de deux quantités positives ou nulles, donc chacune est nulle. En particulier $(1 +$
$cosx)g(x)^{2} = 0$ pour tout $x$; en $x = 0$, $1 + cos0 = 2 /= 0$, donc $g(0) = 0$. Et $g^{\prime}(x) = 0$ pour tout $x$,
donc $g$ est constante. Une constante nulle en $0$ est nulle :

$\mathcal{B}(H) = \{0\}$

$\square$

**Remarque.** On peut se passer du résultat admis, et même de la convexité, par un argument de trois
$\varphi$ li $g_{\prime}($ n $x$ e$)$ s $\geq$: $\varphi\varphi_{\prime}^{\prime}($ e $x$ st$)$ c,rdooisnsca,nptear(ql'uineéstgiaolnité11d)e.sSa'iclceroxiisssteamite $xn_{0}$ tsafivnecis, $\varphi\varphi^{\prime}((xx_{0}\right)\geq>\varphi0$, $(x$ alo$)$ r $+$ s $\varphi$ p $o_{\prime}($ u $x$ r $)x(x\geq-xx_{0}$ o$)$ n$--$ au$-$ r$-$ a $\rightarrow$ it

$0 \prime 0 0 0 x\rightarrow+\infty$
$+\infty$, ce qui contredit le fait que $\varphi$ est majorée; de même $\varphi (x_{0}) < 0$ conduit à une contradiction en
$-\infty$. Donc $\varphi^{\prime} \equiv 0$, $\varphi$ est constante, et on conclut comme à l'étape 2.

$\varphi = g^{2}$

$M$
tangente

$x$

**Figure 3** – Question 12. Une fonction convexe reste au-dessus de chacune de ses tangentes; dès
qu'une tangente a une pente non nulle, la fonction franchit toute barre horizontale $M$. Une solution
bornée de $(EH)$ rend $g^{2}$ convexe et majorée, donc constante — puis nulle.

**Commentaire du correcteur.** Le raccourci tentant consiste à s'arrêter à « $g^{2}$ est constante
» puis à conclure « donc $g$ est c $\surd$ onstante donc nulle » : ce dernier « donc » est faux tel quel. De
l $g$ ra $é^{2}$ dc $=$ iogné $K$ setacoin-ntdeetsdisrauenssse(lru'eélveqmeunaeitnritoàn $\vert g\varphi$— $\vert^{\prime\prime}==$ si $0g$, $K$ ecs,eteqctuoiinldsrtoeansntnteeeàléegésacdlaeerutàexr $\kappa$ i,lneafolcorarmssa $0K$ ti $=$ o $>$ n $gs_{\prime}0_{\prime}$ d. $=$'uDn $($ e $1$ uc $+$ xou $c$ vp $o$ o) $s$ i,e $x$ so$)$ u $\kappa$ prbpoiopeurnersitno:jeucctetle $x$ ler,

et $x = 0$ donne $\kappa = 0$. Ne pas oublier non plus de dire que $\varphi$ est majorée (et pas seulement minorée) :
c'est l'hypothèse du résultat admis.

**Question 13**

**Stratégie.** « Au plus une » est un énoncé d'unicité : on prend deux solutions bornées et on
montre qu'elles coïncident, via la question 2 et la question 12.

**Rédaction.** Soient $f_{1},f_{2} \in \mathcal{B}(E)$. La fonction $g = f_{1} - f_{2}$ est solution de $(EH)$ (même calcul
qu'à la question 2) et bornée, donc $g \in \mathcal{B}(H)$. Or $\mathcal{B}(H) = \{0\}$ d'après la question 12. Donc $g = 0$,
c'est-à-dire $f_{1} = f_{2}$.
$(E)$ possède au plus une solution bornée
$\square$

**Commentaire du correcteur.** Question de trois lignes, à ne pas manquer. Deux précisions
comptent : dire que « au plus une » est un énoncé d'unicité sans affirmer l'existence (rien ici ne
garantit qu'il en existe une; c'est l'objet de la partie 4), et rappeler au point d'emploi que $f_{1} - f_{2}$
est bien bornée, condition indispensable pour appliquer la question 12.

**Question 14**

**Stratégie.** On dispose d'un opérateur, $T$, qui envoie solution bornée sur solution bornée (question 3 et sa remarque), et d'une unicité (question 13). Un opérateur qui préserve un ensemble réduit
à un élément fixe cet élément : c'est exactement $T(f) = f$, c'est-à-dire la $2\pi$ périodicité.
**Rédaction.** Supposons que $(E)$ possède une solution bornée $f$.
D'après la question 3, $T(f)$ est encore une solution de $(E)$; et $T(f)$ est bornée, car

$\Vert T(f)\Vert = s_{x}u_{\in}p_{\mathbb{R}}\vert f(x + 2\pi)\vert = s_{t\in}u_{\mathbb{R}}p\vert f(t)\vert = \Vert f\Vert < +\infty$

(le changement de variable $t = x + 2\pi$ est une bijection de $\mathbb{R}$ sur $\mathbb{R}$). Donc $T(f) \in \mathcal{B}(E)$.

Ainsi $f$ et $T(f)$ sont deux éléments de $\mathcal{B}(E)$. Par la question 13, ils sont égaux : $f(x+2\pi) = f(x)$
pour tout $x \in \mathbb{R}$. Autrement dit $f$ elle-même est $2\pi$ périodique :

si $(E)$ possède une solution bornée, celle-ci est $2\pi$ périodique

En particulier $(E)$ possède une solution $2\pi$ périodique. $\square$

**Commentaire du correcteur.** La rédaction ci-dessus obtient plus que ce qui est demandé —
la solution bornée est périodique, on n'en construit pas une autre — et c'est la voie la plus courte.
La variante par la question 4 est également correcte : la solution bornée $f$ vérifie $f(2\pi) = f(0)$ et
$fT^{\prime}\left(f2)\pi)==f$. $fP^{\prime}($ i $0$ èg$)$,emà aéivsitielrfa: ujutstailfioerrs qduéem $T$ on $(f$ tr$)$ eersctebsodrneuéexeéngadliistaéns,t sciemqpuleimreevniten«tcp'ersétcilsaémmêemnteàfoéntcatbiolinr

décalée », sans écrire que la borne supérieure est invariante par translation.
## Partie 4. Existence d'une solution périodique

$n$, vIécriifieanncotre $b(x) = -(1+cosx)$. On dispose d'une suite bornée $(a_{n})_{n\in\mathbb{N}}\ast$, avec $\vert a_{n}\vert \leq M$ pour tout

$\forall n \geq 2, (n^{2} + 1)a_{n} + \frac{1}{2}(a_{n+1} + a_{n-1}) = 0,$ et $4a_{1} + a_{2} = -2.$

**Question 15**

**Stratégie.** La relation de récurrence exprime $a_{n}$ comme un quotient dont le dénominateur est
de taille $n^{2}$ : elle transforme donc une majoration en une majoration meilleure. On l'utilise deux
—foiset: lca'ebstorcneesebcrountde $\vert$ t $ao_{n}$ u $\vert$ r $\leq$ qu $M$ i rednodnne $n\vert a_{n 2}a\vert =$ ab $O$ so $(1$ lu$/$ m $n^{2}$ e$)$ n,tqcuo'novnerrgéiennjteec.te pour obtenir $\vert a_{n}\vert = O(1/n^{4})$
$\sum n$
**Rédaction.** Premier tour. Pour $n \geq 2$, la relation s'écrit $(n^{2} + 1)a_{n} = -\frac{1}{2}(a_{n+1} + a_{n-1})$, d'où
par inégalité triangulaire
$\vert a_{n}\vert \leq \frac{\vert a_{n+1}\vert + \vert a_{n-1}\vert}{2(n^{2} + 1)} \leq \frac{2M}{2(n^{2} + 1)} = \frac{M}{n^{2} + 1} (n \geq 2),$ ( $\ast$)

puisque les indices $n + 1 \geq 3$ et $n - 1 \geq 1$ appartiennent $à_{2}\mathbb{N}^{\ast}$, où $\vert a_{j}\vert \leq M$.

Comme $\frac{M}{n^{2}+1} \leq \frac{M}{n^{2}}$ et que la série de Riemann $\sum1/n$ converge ( $\alpha = 2 > 1$), le théorème de
comparaison des séries à termes positifs donne la convergence de $\sum\vert a_{n}\vert$ :

$\sum a_{n}$ converge absolument

Second tour. Soit $n \geq 3$. Alors $n - 1 \geq 2$ et $n + 1 \geq 4 \geq 2$, donc $(\ast)$ s'applique aux deux indices
$n - 1$ et $n + 1$ :

$\vert a_{n+1}\vert \leq \frac{M}{(n + 1)^{2} + 1} \leq \frac{M}{(n - 1)^{2}}, \vert a_{n-1}\vert \leq \frac{M}{(n - 1)^{2} + 1} \leq \frac{M}{(n - 1)^{2}}.$

En reportant dans la relation de récurrence :

$\vert a_{n}\vert \leq \frac{1}{2(n^{2} + 1)} \bigl(\frac{M}{(n - 1)^{2}} + \frac{M}{(n - 1)^{2}}\bigr) = \frac{M}{(n^{2} + 1)(n - 1)^{2}} \leq \frac{M}{n^{2}(n - 1)^{2}} (n \geq 3).$

Par conséquent
$n^{2}\vert a_{n}\vert \leq \frac{M}{(n - 1)^{2}} (n \geq 3),$

et $\sum_{n\geq3} \frac{M}{(n-1)^{2}}$ converge (série de Riemann décalée, $\alpha = 2 > 1$). Par comparaison de séries à termes
positifs :
$\sum^{2}n a_{n}$ converge absolument

$\square$

$nR_{2}$ **e** $\vert a$ **ma** $\vert$ **r** p **q** o **u** u **e** r**.** $n$ La $\geq$ co $1$ n.vOerngeancneéaanbmsooluinesdbees $\sum$ oin $n^{2}$ d $a$ u $n$ rperdeomninere tdo'auirllepuorusrcaelmleordceer $\sum$ le $an$ se,cpounidsq:uec'e $\vert a$ s $n$ t $\vert$ u $\leq$ n

$n$
raisonnement par amélioration successive, pas une redondance.

**Commentaire du correcteur.** C'est le premier verrou du sujet. Un seul tour de majoration
dt(edoc'nohnùneiqle $nu^{2}$ ed $\vert$ s $a$ éc $à^{n}$ a $\vert$ nl $\leq$ aegp $e^{\frac{Mn^{2}}{n^{2}+1}}$ asàn $n$ é $\leq$ g $\geq$ li $M$ g $3$ er,a:cuveésqreiucfiioennrdequptoerouleurs)v,einerdtiiecénecsris $n$ rue $\pm$ rl $\sum1$ a rme $n$ s $a^{2}$ t $a$ je $o^{n}$ nrta:dtiialonfnasu $\mathbb{N}_{\frac{1}{(n+1)^{2}+1}}t^{\ast}$ raéivnajnetct $\leq$ de'ra$._{\frac{1}{(n-1)^{2}}}$ pDpleiuqxuedprarlnéecssablueotribononenss

sens. Enfin, c'est bien l'existence d'un majorant uniforme $M$ — que l'énoncé fournit en admettant
la suite bornée — qui amorce toute la machine.

**Question 16**

**Stratégie.** Deux temps. D'abord la régularité : la convergence normale des séries des dérivées
première et seconde, assurée par la question 15, permet de dériver deux fois terme à terme. Ensuite
l'identification : on linéarise $cosx sinnx$, ce qui décale les indices de $\pm1$; on réindexe, et la relation
de récurrence annule tout, sauf le terme en $sinx$ où c'est la condition $4a_{1} + a_{2} = -2$ qui parle.
**Rédaction.** Régularité et dérivation terme à terme. Posons $u_{n}(x) = a_{n} sin(nx)$ pour $n \geq 1$.
Chaque $u_{n}$ est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}$, avec $u_{n}^{\prime}(x) = na_{n} cos(nx)$ et $u_{n}^{\prime\prime}(x) = -n^{2}a_{n} sin(nx)$. Pour tout
$x \in \mathbb{R}$ :
$\vert u_{n}(x)\vert \leq \vert a_{n}\vert, \vert u_{n}^{\prime}(x)\vert \leq n\vert a_{n}\vert \leq n^{2}\vert a_{n}\vert, \vert u_{n}^{\prime\prime}(x)\vert \leq n^{2}\vert a_{n}\vert,$

la m $n_{2}$ a $\vert a$ jor $\vert$ actoionnve $n$ rg $\leq$ ent $n:^{2}$ levsatlaronits pséoruiers $n$ de $\geq$ fo $1$ n.ctDio'anpsrès $u$ la,que $u$ s $t_{\prime}$ ioent 15, $ul_{\prime\prime}$ escosnévrieersgennutmdéorniqcuneosrm $\sum$ al $\vert$ e $am_{n}\vert$ enett
$\sum n \sum n \sum n \sum n$
sur $\mathbb{R}$, donc uniformément sur $\mathbb{R}$.

$k = 2$) s'applique : les $u_{n}$ sont de classe $\mathcal{C}$ sur $\mathbb{R}$, $\sum u_{n}$ converge simplement, et $\sum u_{n}^{\prime}$, $\sum^{k}u_{n}^{\prime\prime}$
Le théorème de dérivation terme à terme d'une série de fonctions (extension à la classe $\mathcal{C}$ , ici
convergent uniformément sur $\mathbb{R}$. Donc $g = \sum_{n\geq1}^{2} u_{n}$ est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}$ et

$+\infty$
$g^{\prime\prime}(x) = -\sum_{n=1}^{2}n a_{n} sin(nx) (x \in \mathbb{R}).$

LdoensIcsdéoernnietspifie $\sum$ cuatt $a$ i $l_{n}$ oens $si$. $n$ séS $($ p $($ o $n$ aitr $\pm$ e $x$ r $1$ e$)\in x$ t$)$ y $\mathbb{R}$ c.doPéncvaaerlreglrienlné'tianradibsiacsoetiloudnme,se $c$ on $o$ mt $s$ (m $x$ lea $s$ ut $i$ r $n$ ios $($ n $n$ te $x$:r$)$ m $=$ es $s^{\frac{1}{2}}$ o $\bigl($ n $si$ t $n$ m $(($ a $n$ jo $+$ ré $1$ s$)x$ en$) +$ mo $s$ d $in$ u $($ l $($ e $n$ p$-$ ar $1\vert)ax_{n})\vert\bigr)$),.

$\sum_{n=1}^{+\infty}a_{n} sin\bigl((n + 1)x\bigr) = \sum_{m=2}^{+\infty}a_{m-1} sin(mx),$

$\sum_{n=1}^{+\infty}a_{n} sin\bigl((n - 1)x\bigr) = \sum_{n=2}^{+\infty}a_{n} sin\bigl((n - 1)x\bigr) = \sum_{m=1}^{+\infty}a_{m+1} sin(mx),$

le terme $n = 1$ de la seconde étant nul puisque $sin(0 \cdot x) = 0$. Ainsi

$cosxg(x) = \frac{1}{2} \sum_{m=2}^{+\infty}a_{m-1} sin(mx) + \frac{1}{2} \sum_{m=1}^{+\infty}a_{m+1} sin(mx).$

Toutes les séries en présence étant absolument convergentes, on peut les combiner terme à terme :

$g^{\prime\prime}(x) - (1 + cosx)g(x) = -\sum_{n=1}^{2}(n + 1)a_{n} sin(nx) - \frac{1}{2} \sum_{n=2}^{+\infty}a_{n-1} sin(nx) - \frac{1}{2} \sum_{n=1}^{+\infty}a_{n+1} sin(nx),$
$+\infty$

soit, en regroupant selon $sin(nx)$ et en isolant le rang $n = 1$, où le terme en $a_{n-1}$ est absent :

$g^{\prime\prime}(x) - (1 + cosx)g(x) = -\Bigl(2a_{1} + \frac{1}{2}a_{2}\Bigr)sinx - \sum_{n=2}^{+\infty}\Bigl[(n^{2} + 1)a_{n} + \frac{1}{2}\bigl(a_{n+1} + a_{n-1}\bigr)\Bigr]sin(nx).$

La somme est nulle terme à terme par la relation de récurrence (valable pour $n \geq 2$), et $2a_{1} + \frac{1}{2}a_{2} =$
$\frac{1}{2}(4a_{1} + a_{2}) = \frac{1}{2} \times (-2) = -1$. Il reste

$\forall x \in \mathbb{R}, g^{\prime\prime}(x) - (1 + cosx)g(x) = sinx$

$\square$

**Commentaire du correcteur.** Deuxième verrou, et la question la plus technique du sujet. Trois
exigences. (i) La dérivation terme à terme doit être justifiée par le théorème, avec ses hypothèses
vérifiées (convergence uniforme — ici normale — de la série des dérivées); l'écrire sans justification
ne vaut rien. (ii) La linéarisation crée deux décalages d'indices de sens contraires : le piège est
d'oublier que le terme $n = 1$ du décalage vers le bas est nul, ce qui fait perdre ou inventer un terme.
(iii) Il faut isoler le rang $n = 1$ avant de conclure : c'est le seul rang où la relation de récurrence ne
s'applique pas, et c'est exactement là que sert la condition $4a_{1}+a_{2} = -2$ — dont on voit a posteriori
qu'elle a été calibrée pour produire $sinx$ et rien d'autre.

**Question 17**

**Stratégie.** La famille est génératrice par définition de $\mathcal{P}_{N}$ ; reste la liberté. L'indication fournit
l'outil : les $s_{n}$ sont deux à deux « orthogonaux » pour l'intégrale sur une période, ce qui permet
d'extraire un coefficient en intégrant contre $s_{m}$.

$\frac{1}{2}\bigl(co$ **R** $s($ **é** $($ **d** $n$ **a**$-$ **ct** $m$ **io**$)$ **n** $t$**.**$) -$ C $c$ a $o$ lc $s$ u $(($ l $n$ p $+$ ré $m$ lim$)t$ i$)$ n $\bigr)$ a.iOrer., pSoouiernt $p \in n,\mathbb{Z}m$, $\in \mathbb{N}^{\ast}$. Par linéarisation, $sin(nt)sin(mt) =$

$\left\{\right\}2\pi 2_{\pi}$ si $p = 0,$
$\int_{0}^{2\pi} cos(pt)dt = \right\}\bigl[_{\frac{sin(pt)}{p}}\bigr] = 0$ si $p /= 0.$

$\left\{ 0$

Si $n /= m$, on a $n - m /= 0$ et $n + m \geq 3 /= 0$, donc

$\int_{0}^{2\pi} s_{n}(t)s_{m}(t)dt = 0 (n /= m);$

si $n = m$, alors $n - m = 0$ et $n + m = 2n /= 0$, donc $\int_{0}^{2\pi} s_{n}(t)^{2} dt = \frac{1}{2}(2\pi - 0) = \pi /= 0$.

Liberté. Soient $\beta_{1},...,\beta_{N}$ des réels tels que $\sum_{k=1}^{N} \beta_{k}s_{k} = 0$ (fonction nulle). Fixons $m \in$
$\{1,...,N\}$. En multipliant par $s_{m}$ et en intégrant sur $[0,2\pi]$ — l'intégrale d'une somme finie se
décompose sans autre justification —

$0 = \int_{0}^{2\pi}\Bigl(\sum_{k=1}^{N}\beta_{k}s_{k}(t)\Bigr)s_{m}(t)dt = \sum_{k=1}^{N}\beta_{k} \int_{0}^{2\pi} s_{k}(t)s_{m}(t)dt = \beta_{m}\pi.$

Donc $\beta_{m} = 0$ pour tout $m$ : la famille $(s_{1},...,s_{N})$ est libre.
Conclusion. Elle est génératrice de $\mathcal{P}_{N}$ par définition de $\mathcal{P}_{N}$. Libre et génératrice :

$(s_{1},...,s_{N})$ est une base de $\mathcal{P}_{N},$ et $dim\mathcal{P}_{N} = N$

$\square$

**Commentaire du correcteur.** Question classique, mais deux détails la font rater. D'abord,
il ne faut pas omettre de dire que la famille est génératrice : l'énoncé définit $\mathcal{P}_{N}$ comme l'espace
engendré, donc c'est immédiat, mais une base est faite de deux propriétés. Ensuite, la manipulation
$\int \sum = \sum\int$ est ici licite parce que la somme est finie : aucun théorème d'interversion n'est nécessaire,
et invoquer à tort un théorème d'intégration terme à terme d'une série serait un contresens. Enfin,
il faut mentionner $\int_{0}^{2\pi} s_{m}^{2} = \pi /= 0$ : c'est ce facteur non nul qui permet de conclure $\beta_{m} = 0$. Le
résultat $dim\mathcal{P}_{N} = N$ est utilisé aux questions 19 et 20; autant l'énoncer ici.

**Question 18**

**Stratégie.** Calcul direct, en linéarisant $cosx sin(nx)$ exactement comme à la question 16; la
convention $s_{0} = 0$ absorbe le cas $n = 1$.
**Rédaction.** Soit $n \geq 1$. Pour tout $x \in \mathbb{R}$, $s_{n}(x) = sin(nx)$ et $s_{n}^{\prime\prime}(x) = -n^{2} sin(nx)$, donc

$L(s_{n})(x) = s_{n}^{\prime\prime}(x) - (1 + cosx)s_{n}(x) = -n^{2} sin(nx) - sin(nx) - cosx sin(nx).$

Oporu $c$ r $onsx=si1n$, $($ o $n$ ù $x)si=n(0\frac{1}{2}\bigl(\cdot sxin)(=(n0+=1)sx()x+) s$ a $i$ v $n$ e $($ c $(n$ la$-$ c $1$ o$)$ n $x$ v$)$ e $\bigr)$ n,tcio'enstd-eà-ld'éirneon $\frac{1}{2}$ c $\bigl($ é $s._{n+}D_{1}$ o $($ n $x$ c$) + s_{n-1}(x)\bigr)$ — y compris

$0$

$\forall n \geq 1, L(s_{n}) = -(n^{2} + 1)s_{n} - \frac{1}{2} s_{n+1} - \frac{1}{2} s_{n-1} (s_{0} = 0)$

En particulier $L(s_{1}) = -2s_{1} - \frac{1}{2}s_{2}$. $\square$

$-_{2}^{1} -_{2}^{1} -_{2}^{1} -_{2}^{1}$

$s_{1} s_{2} s_{3} s_{4} \cdot\cdot\cdot$

$-_{2}^{1} -_{2}^{1} -_{2}^{1}$

coefficient diagonal $-2 -5 -10 -17$

**Figure 4** – Question 18. Action de $L$ sur la base $(s_{n})$ : sa matrice est tridiagonale, de coefficients
diagonaux $-(n^{2} + 1)$ et de coefficients sous- et sur-diagonaux tous égaux à $-\frac{1}{2}$. La flèche bleue
$s$ l $e_{N}$ p $\rightarrow$ lus $sh_{N}a_{+}u_{1}$ t,.jamais nulle, est la clé des questions 19 et 20 : elle interdit toute compensation au rang

**Commentaire du correcteur.** Calcul court, à condition de linéariser dans le bon sens. La faute
à surveiller est un signe : $L$ est défini avec un moins devant $(1 + cosx)$, donc les trois coefficients
sont négatifs. Il faut aussi vérifier explicitement que la formule reste valable en $n = 1$ grâce à la
convention $s_{0} = 0$; l'énoncé la donne précisément pour cela, et une réponse qui traite $n \geq 2$ en
oubliant $n = 1$ est incomplète — c'est le rang $n = 1$ qui servira à la question 19.

**Question 19**

**Stratégie.** Tout repose sur une observation de « degré » : si $p$ a $s_{N}$ pour terme de plus haut
indice, alors $L(p)$ a $s_{N+1}$ pour terme de plus haut indice, avec un coefficient non nul. L'injectivité
et le fait que $s_{1}$ ne soit pas atteint en découlent immédiatement.
**Rédaction.** $L$ est un endomorphisme de $\mathcal{P}$. L'application $p \mapsto p^{\prime\prime} - (1 + cos)p$ est linéaire (la
dérivation et la multiplication par une fonction fixée le sont), et définie sur $\mathcal{P} \subset \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$. De plus,
d'après la question 18, $L(s_{n}) \in \mathcal{P}_{n+1} \subset \mathcal{P}$ pour tout $n \geq 1$; comme $\mathcal{P}$ est engendré par la famille
$(s_{n})_{n\in\mathbb{N}}\ast$ et que $L$ est linéaire, $L(\mathcal{P}) \subset \mathcal{P}$. Donc $L$ est un endomorphisme de $\mathcal{P}$.
Observation de degré. Soit $p \in \mathcal{P}$, $p /= 0$. Il existe $N \geq 1$ et des réels $\beta_{1},...,\beta_{N}$ avec $\beta_{N} /= 0$ tels
que $p = \sum_{k=1}^{N} \beta_{k}s_{k}$ : on prend pour $N$ le plus grand indice de coefficient non nul dans l'écriture de
$p$ dans un $\mathcal{P}_{N0}$ le contenant, écriture unique d'après la question 17. Alors

$L(p) = \sum_{k=1}^{N}\beta_{k}\Bigl(-(k^{2} + 1)s_{k} - \frac{1}{2}s_{k+1} - \frac{1}{2}s_{k-1}\Bigr) \in \mathcal{P}_{N+1},$

et, dans la base $(s_{1},...,s_{N+1})$ de $\mathcal{P}_{N+1}$ (question 17), le coefficient de $s_{N+1}$ ne reçoit de contribution
que du terme $k = N$ : il vaut $-\frac{1}{2}\beta_{N} /= 0$.

$p \in \mathcal{P} \backslash \{0\}$ de plus haut indice $N$
( $\dagger$)
$=\Rightarrow L(p) \in \mathcal{P}_{N+1}$ et son coefficient sur $s_{N+1}$ vaut $- \frac{1}{2}\beta_{N} /= 0$

Injectivité. Soit $p \in kerL$. Si $p /= 0$, $(\dagger)$ fournit un coefficient non nul dans $L(p)$, donc $L(p) /= 0$ :
contradiction. Donc $kerL = \{0\}$ et $L$ est injective.
$s_{1} \in/ ImL$. Supposons $s_{1} = L(p)$ avec $p \in \mathcal{P}$. Si $p = 0$ alors $s_{1} = 0$, ce qui est faux. Donc
$p /= 0$; soit $N \geq 1$ son plus haut indice. D'après $(\dagger)$, le coefficient de $L(p)$ sur $s_{N+1}$, dans la base
$(s_{1},...,s_{N+1})$, est non nul. Mais $s_{1}$ écrit dans cette même base a tous ses coefficients nuls sauf celui
de $s_{1}$, et $N + 1 \geq 2$ : son coefficient sur $s_{N+1}$ est nul. Par unicité des coordonnées dans une base
(question 17), c'est contradictoire. Donc

$L$ est un endomorphisme injectif de $\mathcal{P},$ et $s_{1} \in/ ImL$

$\square$

**Commentaire du correcteur.** La question demande trois choses distinctes — que $L$ va bien de
$\mathcal{P}$ dans $\mathcal{P}$, qu'elle est injective, que $s_{1}$ n'est pas atteint — et il ne faut en omettre aucune. Le point
de méthode : $\mathcal{P}$ est de dimension infinie, donc l'équivalence « injectif $\Leftrightarrow$ surjectif » ne s'applique
pas; c'est tout le sel de la question, puisque $L$ est ici injective sans être surjective. La rédaction
gagne beaucoup à isoler une fois pour toutes l'observation $(\dagger)$, qui sert deux fois ici et encore à la
question 20. Attention enfin à justifier l'unicité des coordonnées : elle vient de la question 17, et sans
elle « le coefficient de $s_{N+1}$ » n'aurait pas de sens.

**Question 20**

**Stratégie.** Trois vérifications : l'inclusion, la somme directe (par $(\dagger)$), puis l'égalité par un
argument de dimension — tous les espaces en jeu étant ici de dimension finie.
**Rédaction.** Soit $N \geq 1$.
Inclusion. Pour $1 \leq k \leq N$, $L(s_{k}) \in \mathcal{P}_{k+1} \subset \mathcal{P}_{N+1}$ (question 18), donc par linéarité $L(\mathcal{P}_{N}) \subset$
$\mathcal{P}_{N+1}$. Et $\mathcal{P}_{1} \subset \mathcal{P}_{N+1}$ car $N + 1 \geq 1$. Donc $L(\mathcal{P}_{N}) + \mathcal{P}_{1} \subset \mathcal{P}_{N+1}$.
Somme directe. Soit $y \in L(\mathcal{P}_{N}) \cap \mathcal{P}_{1}$ : il existe $p \in \mathcal{P}_{N}$ et $\lambda \in \mathbb{R}$ avec $y = L(p) = \lambda s_{1}$. Si $p /= 0$,
soit $m \geq 1$ son plus haut indice ( $m \leq N$); d'après $(\dagger)$, le coefficient de $L(p)$ sur $s_{m+1}$ est non nul,
avec $m + 1 \geq 2$. Or $\lambda s_{1}$ a un coefficient nul sur $s_{m+1}$ ; par unicité des coordonnées dans la base
$(s_{1},...,s_{m+1})$ de $\mathcal{P}_{m+1}$, c'est absurde. Donc $p = 0$, puis $y = L(0) = 0$. Ainsi $L(\mathcal{P}_{N}) \cap \mathcal{P}_{1} = \{0\}$ : la
somme est directe.
Dimensions. $L$ est injective (question 19), donc $dimL(\mathcal{P}_{N}) = dim\mathcal{P}_{N} = N$ (théorème du rang;
ou bien : l'image d'une base par une application linéaire injective est une base de l'image). Avec
$dim\mathcal{P}_{1} = 1$ et la somme directe,

$dim\bigl(L(\mathcal{P}_{N}) \oplus \mathcal{P}_{1}\bigr) = N + 1 = dim\mathcal{P}_{N+1}$ (question 17)$.$

Un sous-espace de dimension finie inclus dans un espace de même dimension lui est égal :

$\forall N \geq 1, L(\mathcal{P}_{N}) \oplus \mathcal{P}_{1} = \mathcal{P}_{N+1}$

$\square$

**Commentaire du correcteur.** L'égalité demandée cache trois affirmations (inclusion, somme
directe, égalité) et il faut les traiter séparément : écrire directement l'égalité par « comptage de dimensions » sans avoir prouvé l'inclusion est un raisonnement circulaire. Le point de fond : on travaille
dans un sous-espace de dimension finie de $\mathcal{P}$, et c'est uniquement là que l'argument dimensionnel
est licite. Noter enfin que la question 19 ( $s_{1} \in/ ImL$) est l'ombre de la somme directe : elle dit que
$\mathcal{P}_{1}$ n'est pas déjà contenu dans l'image, et c'est bien la même observation $(\dagger)$ qui sert.

**Question 21**

**Stratégie.** La question 20 dit que tout élément de $\mathcal{P}_{N+1}$ — en particulier $c \in \mathcal{P}_{N}$ — se décompose
en $L(p) + \lambda s_{1}$. Or $L(p)$ est atteint par $p$ lui-même, et $s_{1} = sin$ est atteint par la fonction $g$ de la
question 16. La solution cherchée est donc $p + \lambda g$.
**Rédaction.** Soit $c \in \mathcal{P}$. Par définition de $\mathcal{P}$ comme réunion des $\mathcal{P}_{N}$, il existe $N \in \mathbb{N}^{\ast}$ tel que
$c \in \mathcal{P}_{N}$, donc $c \in \mathcal{P}_{N+1}$.
D'après la question 20, $\mathcal{P}_{N+1} = L(\mathcal{P}_{N}) \oplus \mathcal{P}_{1}$ : il existe $p \in \mathcal{P}_{N}$ et $\lambda \in \mathbb{R}$ tels que

$c = L(p) + \lambda s_{1}.$

Posons $f = p + \lambda g$, où $g(x) = \sum_{n\geq1} a_{n} sin(nx)$ est la fonction de la question 16. Alors $f \in \mathcal{C}^{2}(\mathbb{R},\mathbb{R})$
(somme de $p$, combinaison linéaire finie de sinus, et de $g$, de classe $\mathcal{C}^{2}$ d'après la question 16), et

pour tout $x \in \mathbb{R}$ :

$f^{\prime\prime}(x) - (1 + cosx)f(x) = \{\bigl(p^{\prime\prime}(x) - (1\}+\{ cosx)p(x)\bigr)\}+\lambda\bigl(\{g^{\prime\prime}(x) - (1\}+\{ cosx)g(x)\bigr)\}$

$=L(p)(x) =sinx=s1(x)$
$= L(p)(x) + \lambda s_{1}(x) = c(x).$

Donc $f$ est solution de $(E)$.
Périodicité. $p = \sum_{k=1}^{N} \beta_{k}s_{k}$ est une combinaison linéaire finie de fonctions $2\pi$ périodiques, donc
$2\pi$ pér $a$ iod $s$ i $i$ q $n$ u $\bigl($ e $n$. $($ P $x$ o $+$ ur $2g\pi)$: $\bigr)$ ch $=$ aque $x \mapsto a as_{n}insi(nn(xn)x$;$)$ eenstp $2$ a $\pi$ sspaénrtioàdilqaueli,mdiotnec $K$ pou $\rightarrow$ r t $+$ ou $\infty$ t $x$ (leetstdoeuutx $K$ sé $\geq$ rie $1$ s,
$\sum_{n=1}^{K} n \sum_{n=1}^{K} n$
convergent, question 15), $g(x + 2\pi) = g(x)$. Donc $f$ est $2\pi$ périodique.

si $c \in \mathcal{P}, (E)$ possède une solution $2\pi$ périodique$,$ à savoir $f = p + \lambda g$

$\square$

**Remarque.** Cette solution $f$ est bornée, comme fonction continue et périodique; d'après la question 13, c'est donc l'unique solution bornée de $(E)$ dans ce cadre.

**Commentaire du correcteur.** Question de synthèse : elle ne demande aucun calcul nouveau,
seulement de voir que la question 20 est un énoncé de surjectivité relative et que la question 16
fournit l'antécédent manquant, celui de $s_{1}$. Deux omissions ruinent la démonstration. La première :
ne pas justifier la périodicité de $f$ — c'est pourtant l'objet même de la question, et pour $g$, somme
d'une série, il faut passer par les sommes partielles. La seconde : oublier de dire pourquoi $c \in \mathcal{P}_{N+1}$
(c'est l'inclusion $\mathcal{P}_{N} \subset \mathcal{P}_{N+1}$, immédiate mais nécessaire pour appliquer la question 20).
## Partie 5. Un théorème général

$b$ et $c$ sont de nouveau quelconques, continues et $2\pi$ périodiques, avec $c$ non identiquement
nulle; $(E)$ possède une solution $f_{0}$ telle que $f_{0}$ et $f_{0}^{\prime}$ soient bornées, $M_{0} = \Vert f_{0}\Vert$, $M_{1} = \Vert f_{0}^{\prime}\Vert$, et
$\mathcal{A} = \{f \in \mathcal{B}(E), \Vert f\Vert \leq M_{0}\}$.

**Question 22**

**Stratégie.** La question 2 décrit $\mathcal{B}(E)$ comme le translaté $f_{0} +\mathcal{B}(H)$, et $\mathcal{B}(H)$ est un sous-espace
de $\mathcal{S}(H)$, de dimension $2$ : tout se passe donc dans un espace de dimension au plus $3$. On prend
$\mathcal{H} = Vect(f_{0}) + \mathcal{B}(H)$. Pour la fermeture, on écrit $\mathcal{A}$ comme l'intersection d'une boule fermée et
d'un sous-espace affine, ce dernier étant décrit par des conditions d'annulation de formes linéaires
coordonnées, continues en dimension finie.
**Rédaction.** Choix de $\mathcal{H}$. Par hypothèse $f$ est bornée, donc $f_{0} \in \mathcal{B}(E) \subset \mathbf{B}(\mathbb{R},\mathbb{R})$. Posons
$\frac{0}{\mathcal{H} = Vect(f_{0}) + \mathcal{B}(H)}$

C'est un sous-espace vectoriel de $\mathbf{B}(\mathbb{R},\mathbb{R})$, comme somme de deux sous-espaces de $\mathbf{B}(\mathbb{R},\mathbb{R})$ (pour
$\mathcal{B}\mathcal{S}\left(HH\right)$,ect'e $d$ s $i$ t $m$ la $\mathcal{S}$ q $(H$ ue$)$ st $=$ ion $2$ 1(p,rséelsiméliénmaiernet)s, détoannct $r$ b$:$ o $=$ rn $d$ é $i$ s $m$ p $\mathcal{B}$ ar $(H$ dé$)$ fi $\leq$ nit $2$ ioent). $di$ S $m$ a $\mathcal{H}$ dim $\leq$ e $1$ ns $+$ io $r$ n $\leq$ est $3$.finie : $\mathcal{B}(H) \subset$

De plus, d'après la question 2 (applicable car $f_{0} \in \mathcal{B}(E)$), $\mathcal{A} \subset \mathcal{B}(E) = f_{0} + \mathcal{B}(H) \subset \mathcal{H}$.
$\mathcal{A}$ est non vide. $f_{0} \in \mathcal{B}(E)$ et $\Vert f_{0}\Vert = M_{0} \leq M_{0}$, donc $f_{0} \in \mathcal{A}$.
$\mathcal{A}$ est bornée. Par définition, $\Vert f\Vert \leq M_{0}$ pour tout $f \in \mathcal{A}$ : $\mathcal{A}$ est contenue dans la boule fermée
de centre $0$ et de rayon $M_{0}$ de $\mathcal{H}$.
$\mathcal{A}$ est fermée dans $\mathcal{H}$. On écrit

$\mathcal{A} = \bigl(f_{0} + \mathcal{B}(H)\bigr) \cap B(0,M_{0}), B(0,M_{0}) = \{f \in \mathcal{H}, \Vert f\Vert \leq M_{0}\}.$

— $B(0,M_{0})$ est une boule fermée de l'espace normé $(\mathcal{H},\Vert \cdot \Vert)$, donc une partie fermée de $\mathcal{H}$.
— $f_{0} + \mathcal{B}(H)$ est fermé dans $\mathcal{H}$. En effet, soit $(g_{1},...,g_{r})$ une base de $\mathcal{B}(H)$, complétée en une
base $(g_{1},...,g_{r},e_{r+1},...,e_{d})$ de $\mathcal{H}$ (avec $d = dim\mathcal{H} < +\infty$), et soient $\varphi_{1},...,\varphi_{d}$ les formes
coordonnées associées. Chaque $\varphi_{i}$ est une application linéaire définie sur l'espace vectoriel normé
$\mathcal{H}$ de dimension finie, donc elle est continue. Or

$f_{0} + \mathcal{B}(H) = \bigcap_{i=r+1}^{d}\varphi_{i}^{-1}\bigl(\{\varphi_{i}(f_{0})\}\bigr),$

intersection finie d'images réciproques du fermé $\{\varphi_{i}(f_{0})\}$ de $\mathbb{R}$ par des applications continues :
c'est un fermé de $\mathcal{H}$. (Si $r = d$, l'intersection porte sur un ensemble vide d'indices et vaut $\mathcal{H}$, qui
est fermé dans lui-même.)
Intersection de deux fermés, $\mathcal{A}$ est fermée dans $\mathcal{H}$.

$\mathcal{A}$ est une partie fermée, bornée et non vide de $\mathcal{H},$ espace normé de dimension $\leq 3$

$\square$

**Remarque.** L'hypothèse « $c$ non identiquement nulle » assure que $f_{0} \in/ \mathcal{S}(H)$, donc que la somme
$Vect(f_{0}) + \mathcal{B}(H)$ est directe et que $dim\mathcal{H} = 1 + r$ exactement. Cette précision n'est pas nécessaire
à la suite : seule compte la finitude de la dimension.

$\mathcal{A}$

$f_{0}$
$M_{0}$

$f^{1} f_{0} + \mathcal{B}(H) = \mathcal{B}(E)$

$\{f \in \mathcal{H}, \Vert f\Vert \leq M_{0}\}$

**Figure 5** – Questions 22 et 23. Dans l'espace $\mathcal{H}$, de dimension au plus $3$, $\mathcal{B}(E)$ est un sous-espace
affine (la droite noire) et $\mathcal{A}$ en est le morceau (en rouge) enfermé dans la boule fermée de rayon $M_{0}$ :
fermé, borné, non vide. La fonction continue $\Phi$ y atteint donc son minimum, en un point noté $f_{1}$.

**Commentaire du correcteur.** C'est la question qui décide de la partie 5, et son véritable
enjeu est de trouver $\mathcal{H}$ : sans la question 2 et sans $dim\mathcal{S}(H) = 2$, on ne voit pas que le problème
est de dimension finie. Trois pièges. (i) Prendre $\mathcal{H} = \mathcal{S}(E)$ ou $\mathcal{H} = \mathcal{S}(H)$ ne convient pas : $\mathcal{S}(E)$
n'est pas un sous-espace vectoriel, et $\mathcal{S}(H)$ n'est pas inclus dans $\mathbf{B}(\mathbb{R},\mathbb{R})$, ses éléments n'étant pas
tous bornés. (ii) La fermeture doit être établie dans $\mathcal{H}$, pas dans $\mathbf{B}(\mathbb{R},\mathbb{R})$; c'est la dimension finie
qui rend l'argument possible. (iii) « Un sous-espace de dimension finie est fermé » ne figure pas au
programme de la filière : on le remplace ici par les formes coordonnées, dont la continuité, elle, est
explicitement au programme (« continuité des applications linéaires » en dimension finie).

**Question 23**

**Stratégie.** L'existence de la borne inférieure vient de ce que $\mathcal{I}$ est une partie non vide et minorée
de $\mathbb{R}$. Pour l'atteinte, on reconnaît $\mathcal{I} = \Phi(\mathcal{A})$ avec $\Phi$ continue sur le fermé borné non vide $\mathcal{A}$ d'un
espace de dimension finie, et on applique le théorème des bornes atteintes.

**Rédaction.** Définissons

$\Phi : \mathcal{H} -\rightarrow \mathbb{R}, \Phi(f) = \vert f(2\pi) - f(0)\vert + \vert f^{\prime}(2\pi) - f^{\prime}(0)\vert.$

$\Phi$ est bien définie : tout élément de $\mathcal{H}$ est combinaison linéaire de $f_{0}$ et d'éléments de $\mathcal{B}(H)$, donc
est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}$. Et $\mathcal{I} = \Phi(\mathcal{A})$.
$\alpha$ est bien défini. $\mathcal{A} =/ \varnothing$ (question 22), donc $\mathcal{I} =/ \varnothing$; et $\mathcal{I} \subset \mathbb{R}_{+}$, donc $\mathcal{I}$ est minorée par $0$. Toute
partie non vide et minorée de $\mathbb{R}$ admet une borne inférieure : $\alpha = inf \mathcal{I}$ existe, et $\alpha \geq 0$.

Continuité de $\Phi$. Les quatre applications

$f \mapsto f(0), f \mapsto f(2\pi), f \mapsto f^{\prime}(0), f \mapsto f^{\prime}(2\pi)$

sont des formes linéaires sur $\mathcal{H}$ (la dérivation et l'évaluation en un point sont linéaires). Comme $\mathcal{H}$
est de dimension finie, toute application linéaire définie sur $\mathcal{H}$ est continue. Par opérations sur les
fonctions continues (différence, valeur absolue, somme), $\Phi$ est continue sur $\mathcal{H}$, donc sur $\mathcal{A}$.
Atteinte. $\mathcal{A}$ est une partie non vide, fermée et bornée de l'espace vectoriel normé $\mathcal{H}$, de dimension
finie (question 22), et $\Phi$ y est continue à valeurs réelles. Le théorème des bornes atteintes s'applique :
$\Phi$ est bornée sur $\mathcal{A}$ et y atteint ses bornes. Il existe donc $f_{1} \in \mathcal{A}$ tel que $\Phi(f_{1}) = min_{\mathcal{A}} \Phi = inf \Phi(\mathcal{A}) =$
$inf \mathcal{I} = \alpha$ :
$\alpha$ existe, et $\exists f_{1} \in \mathcal{A}, \alpha = \vert f_{1}(2\pi) - f_{1}(0)\vert + \vert f_{1}^{\prime}(2\pi) - f_{1}^{\prime}(0)\vert$

$\square$

**Commentaire du correcteur.** La question comporte deux affirmations bien distinctes —
l'existence de la borne inférieure (propriété de $\mathbb{R}$ : partie non vide minorée) et son atteinte (théo-
rème des bornes atteintes) — et il ne faut pas les confondre : une borne inférieure existe toujours
sous ces hypothèses, elle n'est pas toujours atteinte. Le point technique le plus souvent négligé est
la continuité de $f \mapsto f^{\prime}(2\pi)$ : elle n'est pas vraie pour la norme infinie sur un espace de fonctions
quelconque (la convergence uniforme ne contrôle pas les dérivées), et elle ne vaut ici que parce que
$\mathcal{H}$ est de dimension finie. C'est toute la raison d'être de la question 22.

**Question 24**

**Stratégie.** Les fonctions $T^{k}(f_{0})$ sont toutes des solutions de $(E)$ de même norme $M_{0}$ ; leur
moyenne $g_{n}$ est encore solution (les coefficients somment à $1$) et sa norme reste $\leq M_{0}$ : donc $g_{n} \in \mathcal{A}$.
Le gain vient du télescopage — dans $g_{n}(2\pi) - g_{n}(0)$, tous les termes intermédiaires se simplifient et
il ne reste que deux valeurs de $f_{0}$, divisées par $n + 1$.
$n$
**Rédaction.** Soit $n \in \mathbb{N}$ et $g_{n} = \frac{1}{n + 1} \sum_{k=0}^{k}T (f_{0})$, c'est-à-dire $g_{n}(x) = \frac{1}{n + 1} \sum_{k=0}^{n} f_{0}(x + 2k\pi)$.

$g_{n} \in \mathcal{A}$. Une récurrence immédiate sur $k$, fondée sur la question 3, montre que $T^{k}(f_{0}) \in \mathcal{S}(E)$
p $2k$ o $\pi$ ur$)\vert$ t $=$ ou $\Vert$ t $fk\Vert\in=\mathbb{N}M$ (in.itAialolirssat $g$ iones:t $Td^{0}$ e $(fc_{0}$ la$)$ s $=$ se $f\mathcal{C}_{0 2}$).eCt,hpaocuurnetoeustt $x$ b,ornée, avec $\Vert T^{k}(f_{0})\Vert = sup_{x\in\mathbb{R}} \vert f_{0}(x +$

$0 0 n$
$g_{n}^{\prime\prime}(x) + b(x)g_{n}(x) = \frac{1}{n + 1} \sum_{k=0}^{n}\Bigl(\bigl(T^{k}f_{0}\bigr)^{\prime\prime}(x) + b(x)T^{k}f_{0}(x)\Bigr) = \frac{1}{n + 1} \sum_{k=0}^{n}c(x) = \frac{n + 1}{n + 1} c(x) = c(x),$

car les $n + 1$ coefficients $\frac{1}{n+1}$ ont pour somme $1$. Donc $g_{n} \in \mathcal{S}(E)$. De plus

$\Vert g_{n}\Vert \leq \frac{1}{n + 1} \sum_{k=0}^{n}\Vert T^{k}(f_{0})\Vert = \frac{1}{n + 1} (n + 1)M_{0} = M_{0},$

donc $g_{n} \in \mathcal{B}(E)$ et $\Vert g_{n}\Vert \leq M_{0}$, c'est-à-dire $g_{n} \in \mathcal{A}$.

Télescopage. Comme $T^{k}(f_{0})(2\pi) = f_{0}(2\pi + 2k\pi) = f_{0}\bigl(2(k + 1)\pi\bigr)$ et $T^{k}(f_{0})(0) = f_{0}(2k\pi)$ :

$g_{n}(2\pi) - g_{n}(0) = \frac{1}{n + 1} \sum_{k=0}^{n}\Bigl(f_{0}\bigl(2(k + 1)\pi\bigr) - f_{0}(2k\pi)\Bigr) = \frac{f_{0} 2(n + 1)\pi - f_{0}(0)}{n + 1}\bigl( \bigr) ,$

d'où $\vert g_{n}(2\pi) - g_{n}(0)\vert \leq \vert\frac{f_{0}(2(n + 1)\pi) + f_{0}(0)}{n + 1}\vert \vert \vert \leq \frac{2M_{0}}{n + 1}.$

De même $g_{n}^{\prime}(x) = \frac{1}{n+1} \sum_{k=0}^{n} f_{0}^{\prime}(x + 2k\pi)$, et le même télescopage donne

$\vert g_{n}^{\prime}(2\pi) - g_{n}^{\prime}(0)\vert = \vert\frac{f_{0}(2(n + 1)\pi) - f_{0}(0)}{n + 1}^{\prime \prime}\vert \leq \frac{2M_{1}}{n + 1}.$

Conclusion. $g_{n} \in \mathcal{A}$, donc $\Phi(g_{n}) \in \mathcal{I}$ et $\alpha = inf \mathcal{I} \leq \Phi(g_{n})$ :

$\forall n \in \mathbb{N}, \alpha \leq \frac{2(M_{0} + M_{1})}{n + 1}$

$\square$

**Commentaire du correcteur.** La question est entièrement guidée par l'indication, mais elle
demande trois vérifications qu'on ne peut pas sauter. (i) $g_{n}$ est solution de $(E)$ et non de $(EH)$ :
c'est vrai parce que la somme des coefficients vaut $1$ — une somme brute $\sum_{k} T^{k}(f_{0})$ serait solution
de $y^{\prime\prime} + by = (n + 1)c$, ce qui n'est pas $(E)$. (ii) $\Vert g_{n}\Vert \leq M_{0}$, condition d'appartenance à $\mathcal{A}$; c'est
l'inégalité triangulaire, et c'est aussi la raison pour laquelle l'énoncé a défini $\mathcal{A}$ avec le seuil $M_{0}$ et
pleasgauinn.aEurtrreeu. r(iidi)'inLdeicteéleàscéovpitaegre:d $To_{k}$ it $(f$ êt$)$ r $($ e $2$ é $\pi$ c$)$ ri $=$ t : $f$ c' $\bigl($ e $2$ s $($ t $k$ lu $+$ i q $1$ u$)\pi$ i $\bigr)$ fa,bertiqnuoenl $f$ e f $($ a $2$ c $k$ t $\pi$ eu$)$.r $1/(n+1)$, donc tout
$0 0 0$

**Question 25**

**Stratégie.** L'inégalité de la question 24 vaut pour tout $n$ et son majorant tend vers $0$ : donc
$\alpha = 0$. La question 23 fournit alors une solution bornée qui recolle en valeur et en pente entre $0$ et
$2\pi$, et la question 4 la déclare $2\pi$ périodique.
**Rédaction.** Étape 1 : $\alpha = 0$. D'après la question 23, $\alpha \geq 0$. D'après la question 24, $0 \leq \alpha \leq$
$\frac{2(M_{0} + M_{1})}{n + 1}$ pour tout $n \in \mathbb{N}$. Le membre de droite tend vers $0$ quand $n \rightarrow +\infty$ ( $M_{0}$ et $M_{1}$ sont

des constantes fixées); par encadrement, $\alpha = 0$.
Étape 2 : les conditions de recollement. La question 23 fournit $f_{1} \in \mathcal{A}$ tel que

$\vert f_{1}(2\pi) - f_{1}(0)\vert + \vert f_{1}^{\prime}(2\pi) - f_{1}^{\prime}(0)\vert = \alpha = 0.$

Une somme de deux quantités positives ou nulles est nulle si et seulement si chacune l'est, donc

$f_{1}(0) = f_{1}(2\pi)$ et $f_{1}^{\prime}(0) = f_{1}^{\prime}(2\pi).$

Étape 3 : périodicité. $f_{1} \in \mathcal{A} \subset \mathcal{B}(E) \subset \mathcal{S}(E)$ : $f_{1}$ est une solution de $(E)$ vérifiant les deux
conditions de la question 4. Cette question s'applique ( $b$ et $c$ sont continues et $2\pi$ périodiques) et
donne la $2\pi$ périodicité de $f_{1}$.

$f_{1}$ est une solution $2\pi$ périodique de $(E) :$ le théorème est démontré

$\square$

**Commentaire du correcteur.** Question de conclusion, courte, mais où il faut relier correctement quatre résultats : Q24 pour la majoration de $\alpha$, Q23 pour l'existence de $f_{1}$ réalisant la borne

inférieure, la positivité des valeurs absolues pour scinder la somme nulle, et Q4 pour la périodicité.
Deux fautes de logique à éviter. La première consiste à faire tendre $n$ vers l'infini dans une inégalité portant sur $\Phi(g_{n})$ et à croire qu'on obtient une solution périodique « à la limite » : les $g_{n}$ ne
convergent pas nécessairement, et c'est précisément pour cela que le sujet passe par la compacité de
$\mathcal{A}$ plutôt que par une limite de suite. La seconde est d'oublier que $\alpha$ est atteint : si la borne inférieure
n'était pas un minimum, $\alpha = 0$ ne fournirait aucune fonction, seulement une suite de fonctions de
plus en plus proches du recollement — et la démonstration s'effondrerait.

**Vue d'ensemble.** Le problème démontre quatre fois le même énoncé, avec des moyens de plus en
plus généraux : par le calcul (partie 2, coefficients constants), par l'unicité (partie 3, $b \leq 0$), par une
construction algébrique explicite (partie 4, $c \in \mathcal{P}$), enfin par compacité en dimension finie (partie 5,
cas général). Le point de bascule est toujours le même — le critère de recollement de la question 4
— et la seule chose qui change est la manière de produire une solution qui le vérifie. C'est aussi la
leçon de méthode du sujet : quand un problème portant sur un espace de fonctions se ramène à un
espace de dimension finie, tous les outils de topologie élémentaire redeviennent disponibles.
