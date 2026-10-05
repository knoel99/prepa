# Concours X–ESPCI 2026 — Mathématiques B — filière MP

Corrigé rédigé

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

Loi de l'arcsinus pour les matrices tridiagonales, théorème de Weierstrass, et loi du demi-cercle
pour les matrices de Wigner.

**Fil conducteur.** Le sujet étudie la statistique $S_{f}(M) = \frac{1}{n} \sum_{(\lambda,m_{\lambda})\in Sp(M)} m_{\lambda}f(\lambda)$ des valeurs
propres d'une matrice symétrique $M \in \mathscr{M}_{n}(\mathbb{R})$. La partie I construit la loi de l'arcsinus $\frac{1}{\pi} \surd\frac{dx}{4-x^{2}}$
sur $[-2,2]$ comme limite de sommes de Riemann. La partie II montre que les valeurs propres des
matrices tridiagonales $T_{n}(a,b,c)$ se répartissent $s_{n}$ elon cette loi. La partie III démontre le théorème
de Weierstrass à l'aide des polynômes $(1 - X^{n})^{2}$ . La partie IV combine le tout pour prouver que,
pour une matrice de Wigner $X_{n}$, $P(\vert S_{n}(f) - \Sigma(f)\vert \geq \epsilon) \rightarrow 0$ pour tout $\epsilon > 0$ (le programme MP
déclarant hors programme les notions nomm $\surd$ ées de convergence de suites de variables aléatoires, on
s'en tient à cet énoncé), où $\Sigma(f) = \frac{1}{2\pi} \int_{-2}^{2} f 4 - x^{2} dx$ (loi du demi-cercle).

Table 1: Carte stratégique (ordre de traitement conseillé).

Bloc Questions Rôle / réutilisation

Outils 1, 2, 3a récurrence linéaire d'ordre 2 ; sommes de Riemann décalées
Arcsinus 3b, 3c, 4a, 4b moments et fonction de répartition limite
Spectre de $T_{n}$ 5a–5d, 6, 7 récurrence $=$ celle de Q1 ; v.p. $2cos \frac{k\pi}{n+1}$
Perturbation 8a–8c, 9a, 9b similitudes diagonales, réduction à $T_{n}$
Weierstrass 10a–12 indépendant ; $Q_{n}$ approxime l'échelon
Wigner 13a–17b $(H_{k})$, concentration, conclusion

$y$
$1$

$0.5$

$\frac{x}{-1 1}$

Figure 1: Densité de la loi de l'arcsinus $x \mapsto \pi\surd\frac{1}{4-x^{2}}$ sur $(-2,2)$ (parties I–II).

## Préliminaire

**Question 1**

**Stratégie.** Récurrence linéaire homogène d'ordre $2$ à coefficients constants : on résout par l'équation
caractéristique $r^{2} - \alpha r + 1 = 0$, en distinguant racines distinctes (réelles ou complexes) et racine
double.
**Rédaction**$._{\surd}$ uation caractéristique est $r^{2} - \alpha r + 1 = 0$, de discriminant $\Delta = \alpha^{2} - 4$ ; ses
$\frac{L'éq}{\alpha^{2}-4}$
racines $r_{\pm} = \frac{\alpha\pm}{2}$ vérifient $r_{+}r_{-} = 1$.

Cas $\vert\alpha\vert > 2$. $\Delta > 0$ : deux racines réelles distinctes. Alors $u_{n} = Ar_{+}^{n} + Br_{-}^{n}$ ; les conditions
$u_{0} = 0, u_{1} = 1$ donnent $A = -B = \frac{1}{r+-r-}$, d'où
$n n \sqrt{\alpha^{2} - 4}$
$u_{n} = \surd_{\frac{+ - r_{-}}{\alpha^{2} - 4}}, r_{\pm} = \frac{\alpha \pm}{2}.$
$r$

Cas $\vert\alpha\vert < 2$. $\Delta < 0$ ; posons $\alpha = 2cos\theta$ avec $\theta \in]0,\pi[$. Les racines sont $e^{\pm i\theta}$, distinctes car
$\theta \in/ \{0,\pi\}$. Ainsi $u_{n} = \frac{e^{in\theta}-e^{-in\theta}}{e^{i\theta}-e^{-i\theta}} = \frac{sin(n\theta)}{sin\theta}$. Cas $\alpha = 2$. Racine double $r = 1$ : $u_{n} = (A + Bn)1^{n}$

; $u_{0} = 0,u_{1} = 1 \Rightarrow A = 0,B = 1$, donc $u_{n} = n$. Cas $\alpha = -2$. Racine double $r = -1$ :
$u_{n} = (A + Bn)(-1)^{n}$ ; $u_{0} = 0 \Rightarrow A = 0$, $u_{1} = -B = 1 \Rightarrow B = -1$, donc $u_{n} = (-1)^{n+1}n$. $\square$

**Commentaire**$._{n}$ Pi $è_{n}$ ge : ne pas oublier de traiter séparément les racines doubles ( $\alpha = \pm2$), seul
cas où la formule $\frac{r_{+}-r_{-}}{r+-r-}$ est indéfinie (division par $0$). Cette question fixe l'outil central réutilisé

en 5c.
## Première Partie

**Question 2**

**Stratégie.** On compare $v_{n}$ et $w_{n}$ à la somme de Riemann standard $R_{n} = \frac{1}{n} \sum_{k=1}^{n} f(k/n)$, qui tend
vers $\int_{0}^{1} f$. Le contrôle des écarts repose sur l'uniforme continuité de $f$ (théorème de Heine sur le
compact $[0,1]$).
**Rédaction.** $f$ est continue sur le segment $[0,1]$ : par le théorème des sommes de Riemann,
$R_{n} = \frac{1}{n} \sum_{k=1}^{n} f\bigl(\frac{k}{n}\bigr) -_{n}-_{\rightarrow}-_{\infty}\rightarrow \int_{0}^{1} f$. Par le théorème de Heine, $f$ est uniformément continue sur $[0,1]$ :

pour tout $\epsilon > 0$ il existe $\delta > 0$ tel que $\vert s - t\vert \leq \delta \Rightarrow \vert f(s) - f(t)\vert \leq \epsilon$.
Pour $1 \leq k \leq n$ : $\vert\frac{k}{n+1} - \frac{k}{n}\vert = \frac{k}{n(n + 1)} \leq \frac{1}{n + 1}$, et $\vert\frac{2k}{2n+1} - \frac{k}{n}\vert = \frac{k}{n(2n + 1)} \leq \frac{1}{2n + 1}$. Les

points $\frac{k}{n+1}$ et $\frac{2k}{2n+1}$ appartiennent à $[0,1]$. Dès que $\frac{1}{n+1} \leq \delta$, chaque écart de valeurs de $f$ est $\leq \epsilon$,
d'où
$\vert v_{n} - R_{n}\vert \leq \frac{1}{n} \sum_{k=1}^{n}\vert f\bigl(\frac{k}{n+1}\bigr) - f\bigl(\frac{k}{n}\bigr)\vert \leq \epsilon, \vert w_{n} - R_{n}\vert \leq \epsilon.$

Ainsi $v_{n} -R_{n} \rightarrow 0$ et $w_{n} -R_{n} \rightarrow 0$ ; par conséquent $v_{n}$ et $w_{n}$ convergent, toutes deux vers $\int_{0}^{1} f$. $\square$

**Commentaire.** Piège : les points d'échantillonnage ne sont pas $k/n$ ; il faut donc justifier le
passage par uniforme continuité et non se contenter d'invoquer « c'est une somme de Riemann ».
La même méthode servira en 4a avec $g(t) = f(2cos\pi t)$.

**Question 3a**
$\sqrt{4 - x^{2}}$
**Stratégie.** L'intégrande présente des singularités intégrables en $\pm2$ ; on domine par $\Vert f\Vert_{\infty}/$ .
Le changement de variable $x = 2cos\theta$ est un $\mathcal{C}^{1}$-difféomorphisme décroissant de $]0,\pi[$ sur $] - 2,2[$.

**Rédaction.** $f$ est continue sur le compact $[-2,2]$, donc bornée : $\vert f\vert \leq \Vert f\Vert_{\infty}$. Pour $x \in] - 2,2[$,
$\vert\surd\frac{f(x)}{4-x^{2}}\vert \leq \surd^{\Vert}\frac{f\Vert\infty}{4-x^{2}}$, et $\int_{-2}^{2} \surd\frac{dx}{4-x^{2}} = \bigl[arcsin \frac{x}{2}\bigr]_{-2}^{2} = \pi < \infty$. Par comparaison, $x \mapsto \surd\frac{f(x)}{4-x^{2}}$ est

intégrable sur $] - 2,2[$ : $I(f)$ converge absolument.
Posons $\varphi(\theta) = 2cos\theta$, $\mathcal{C}^{1}$ strictement décroissante et bijective de $]0,\pi[$ sur $]-2,2[$, avec $\varphi^{\prime}(\theta) =$
$-2sin\theta$ et, pour $\theta \in]0,\pi[$, $\surd4 - \varphi(\theta)^{2} = 2\vert sin\theta\vert = 2sin\theta$. Le théorème de changement de variable
sur un intervalle donne

$\int_{-2}^{2} \surd_{\frac{f(x)}{4 - x^{2}}}dx = \int_{\pi}^{0} \frac{f(2cos\theta)}{2sin\theta} (-2sin\theta)d\theta = \int_{0}^{\pi} f(2cos\theta)d\theta,$

d'où $I(f) = \frac{1}{\pi} \int_{0}^{\pi} f(2cos\theta)d\theta$. $\square$

**Co** $\surd$ Piège : justifier la convergence **avant** d'effectuer le changement de variable, et
$\frac{mmentaire.}{4 - 4cos^{2} \theta}$
écrire $= 2sin\theta$ (et non $\vert...\vert$ oublié) grâce à $sin\theta \geq 0$ sur $]0,\pi[$.

**Question 3b**

**Stratégie.** Application directe de 3a avec $f_{n}(x) = x^{n}$.
$\pi \pi$
**Rédaction.** $I(f_{0}) = \frac{1}{\pi} \int_{0}^{\pi} d\theta \frac{1}{\pi} \frac{1}{\pi}[2sin\theta]_{0} = 0$ ; $I(f_{2}) =$
$2 \frac{= 1 ; I(f_{1}) = \int_{0} 2cos\theta d\theta =}{I(f_{0}) = 1, I(f_{1}) = 0, I(f_{2}) = 2.}$
$\frac{1}{\pi} \int_{0}^{\pi} 4cos \theta d\theta = \frac{1}{\pi} \cdot 4 \cdot \frac{\pi}{2} = 2.$ Donc $\square$

**Commentaire.** Question de contrôle : les valeurs $1,0,2$ doivent coïncider avec la formule
générale de 3c ( $\bigl(_{0}^{0}\bigr),0,\bigl(_{1}^{2}\bigr)$).

**Question 3c**

**Stratégie.** On ramène à l'intégrale de Wallis $\int_{0}^{\pi} cos^{n} \theta d\theta$, nulle pour $n$ impair et connue pour $n$
pair.
**Rédaction.** $I(f_{n}) = \frac{2^{n}}{\pi} \int_{0}^{\pi} cos^{n} \theta d\theta$. Le changement $\theta \mapsto \pi - \theta$ transforme $cos^{n}$ en $(-1)^{n} cos^{n}$
; pour $n$ impair l'intégrale est nulle. Pour $n = 2m$, $cos^{2m}$ est $\pi$-périodique donc $\int_{0}^{\pi} cos^{2m} =$
$\frac{1}{2} \int_{0}^{2\pi} cos^{2m} = \pi \bigl(_{m}^{2m}\bigr)4^{-m}$ (formule de Wallis). Ainsi $I(f_{2m}) = \frac{2^{2m}}{\pi} \cdot \pi\bigl(_{m}^{2m}\bigr)4^{-m} = \bigl(_{m}^{2m}\bigr)$. En résumé,

$\bigl(2m\bigr)$
$I(f_{n}) = 0 (n$ impair$), I(f_{2m}) = (n = 2m).$
$m$

$\square$

**Commentaire.** Ce sont les moments de la loi de l'arcsinus. Piège classique : oublier la parité
et la $\pi$-périodicité de $cos^{2m}$.

**Question 4a**

**Stratégie.** $U_{n}$ uniforme donne une moyenne arithmétique ; on l'identifie à la suite $v_{n}$ de Q2
appliquée à $t \mapsto f(2cos\pi t)$, dont la limite est $I(f)$ par Q3a.

**Rédaction.** Par la formule de transfert,

$E\Bigl(f\bigl(2cos \frac{\pi Un}{n+1}\bigr)\Bigr) = \sum_{k=1}^{n} \frac{1}{n} f\bigl(2cos \frac{k\pi}{n+1}\bigr) = \frac{1}{n} \sum_{k=1}^{n}h\Bigl(\frac{k}{n + 1}\Bigr), h(t) := f(2cos\pi t).$

La fonction $h$ est continue sur $[0,1]$ (composée de fonctions continues, $2cos\pi t \in [-2,2]$). La
quantité ci-dessus est exactement la suite $v_{n}$ de la question 2 relative à $h$ ; d'après Q2, $v_{n} \rightarrow$
$\int_{0}^{1} h(t)dt = \int_{0}^{1} f(2cos\pi t)dt$. Le changement $\theta = \pi t$ et la question 3a donnent $\int_{0}^{1} f(2cos\pi t)dt =$
$\frac{1}{\pi} \int_{0}^{\pi} f(2cos\theta)d\theta = \frac{1}{\pi} \int_{-2}^{2} \surd\frac{f(x)}{4-x^{2}}dx$. $\square$

**Commentaire.** Piège : bien vérifier que $2cos \frac{\pi Un}{n+1} \in [-2,2]$ pour appliquer $f$ (définie sur $[-2,2]$),
et invoquer explicitement Q2 et Q3a.

**Question 4b**

**Stratégie.** La fonction indicatrice n'est pas continue : on l'encadre par deux fonctions continues
« rampes » et on applique 4a. La loi limite étant sans atome (densité continue), l'encadrement se
resserre.
**Rédaction.** Notons $Z_{n} = 2cos \frac{\pi Un}{n+1}$ et $y \in [-2,2]$. Cas $y \in] - 2,2[$. Pour $\eta > 0$ assez petit
( $[y - \eta,y + \eta] \subset] - 2,2[$), définissons deux fonctions continues sur $[-2,2]$ :

$- \left\{\right\}1 x \leq y - \eta + \left\{\right\}1 x \leq y$
$\phi = \right\}$ affine $y - \eta \leq x \leq y \phi = \right\}$ affine $y \leq x \leq y + \eta$
$\left\{0 x \geq y \left\{0 x \geq y + \eta.$

Alors $\phi^{-} \leq 1_{\{x<y\}} \leq \phi^{+}$, donc $E(\phi^{-}(Z_{n})) \leq P(Z_{n} < y) \leq E(\phi^{+}(Z_{n}))$. Par 4a, $E(\phi^{\pm}(Z_{n})) \rightarrow$
$I(\phi^{\pm})$. Comme $\phi^{-} \leq 1_{\{x<y\}} \leq \phi^{+}$ et que $\phi^{+} - \phi^{-}$ est nulle hors de $[y - \eta,y + \eta]$ et majorée par $1$,

$0 \leq I(\phi^{+}) - I(\phi^{-}) \leq \frac{1}{\pi} \int_{y-\eta}^{y+\eta} \surd_{\frac{dx}{4 - x^{2}}} -_{\eta}-_{\rightarrow}-\rightarrow_{0} 0.$

Par encadrement (on évite $limsup$/ $liminf$, hors programme MP) : soit $\epsilon^{\prime} > 0$ ; en choisissant $\eta$ assez
petit pour que $I(\phi^{+}) - I(\phi^{-}) \leq \epsilon^{\prime}/2$, puis $N$ tel que $\vert E(\phi^{\pm}(Z_{n})) - I(\phi^{\pm})\vert \leq \epsilon^{\prime}/2$ pour $n \geq N$, on
obtient pour tout $n \geq N$

$I(1_{\{x<y\}}) - \epsilon^{\prime} \leq I(\phi^{-}) - \epsilon\prime 2 \leq P(Z_{n} < y) \leq I(\phi^{+}) + \epsilon\prime 2 \leq I(1_{\{x<y\}}) + \epsilon^{\prime},$

ce qui est exactement la définition de la limite :
$P(Z_{n} < y) -_{n}-_{\rightarrow}-_{\infty}\rightarrow I(1_{(-\infty,y)}) = \frac{1}{\pi} \int_{-2}^{y} \surd_{\frac{dx}{4 - x^{2}}}.$

Cas $y = 2$. $\frac{\pi Un}{n+1} \in]0,\pi[$ donc $Z_{n} < 2$ toujours : $P(Z_{n} < 2) = 1$, et $\frac{1}{\pi} \int_{-2}^{2} \surd\frac{dx}{4-x^{2}} = 1$. Cas $y = -2$.
$P(Z_{n} < -2) = 0$ et $\frac{1}{\pi} \int_{-2}^{-2} = 0$. Dans tous les cas la convergence annoncée a lieu. $\square$

**Commentaire.** Piège majeur : appliquer 4a à une indicatrice discontinue est interdit ;
l'encadrement par fonctions continues et l'absence d'atome sont indispensables. Les cas $y = \pm2$
méritent d'être traités à part.
## Deuxième Partie

$x$
**v**$-_{.p}2_{.} 2_{cos} \frac{k\pi}{9} d_{e} T_{8,} k = 1_{,...}2_{,8}$

Figure 2: Les valeurs propres de $T_{n}$ s'accumulent aux bords $\pm2$ : densité en arcsinus.

**Question 5a**

**Stratégie.** Calcul direct des déterminants.
**Rédaction.** $n = 2$ : $\chi_{2}(X\right) = detX - 1$
$- 1X = X^{2} - 1$, spectre $\{(1,1 ,(-1,1)\}$. $n = 3$ : en développant $detX - 10$
$- 1X - 1 \sqrt{2} \sqrt{2}$
$0 - 1X = X(X^{2} - 1) - X = X^{3} - 2X = X(X^{2} - 2)$, spectre $\{(0,1),( ,1),(- ,1)\}$. $\square$
$\sqrt{2} \sqrt{2}$
**Commentaire.** On vérifiera la cohérence avec Q6 : $2cos \frac{k\pi}{4} \in \{ ,0,- \}$.

**Question 5b**

**Stratégie.** Développement du déterminant tridiagonal selon la dernière colonne.
**Rédaction.** En développant $\chi_{n} = det(XI_{n} - T_{n})$ selon la dernière colonne (deux termes non
nuls, aux positions $(n,n)$ et $(n - 1,n)$), on obtient

$\chi_{n}(X) = X \chi_{n-1}(X) - (-1) \cdot (-1) \cdot \chi_{n-2}(X) = X \chi_{n-1}(X) - \chi_{n-2}(X), n \geq 3,$

avec $\chi_{1}(X) = X$ et la convention $\chi_{0} = 1$. En particulier $\chi_{n} = X\chi_{n-1} - \chi_{n-2}$ pour tout $n \geq 4$. $\square$

**Commentaire.** Point crucial : cette récurrence est exactement celle de Q1 avec $\alpha = X$. On
vérifie $\chi_{0} = u_{1}, \chi_{1} = u_{2}$, d'où $\chi_{n}(\alpha) = u_{n+1}(\alpha)$, ce qui donne 5c gratuitement.

**Question 5c**

**Stratégie.** Identifier $\chi_{n} = u_{n+1}$ (suite de Q1) et appliquer le cas $\vert\alpha\vert < 2$.

**Rédaction.** Les polynômes $(\chi_{n})$ et la suite $(u_{n})$ de Q1 (avec le paramètre $\alpha$) satisfont la même
récurrence d'ordre $2$ ; comme $\chi_{0} = 1 = u_{1}$ et $\chi_{1} = \alpha = u_{2}$, une récurrence immédiate donne
$\chi_{n}(\alpha) = u_{n+1}(\alpha)$ pour tout $n \geq 0$.
$2 \sqrt{4-\alpha^{2}}$
Soit $\alpha \in \mathbb{C}$, $\vert\alpha\vert < 2$. Les racines de $r - \alpha r + 1 = 0$ sont $r_{\pm} = \frac{\alpha\pm i}{2}$, distinctes (car
$2 \surd 2$
$4 - \alpha /= 0$), avec $r_{+} - r_{-} = i 4 - \alpha_{m}$ . $L_{m}$ a formule du cas « racines distinctes » (Q1) reste valable
pour des racines complexes : $u_{m} = \frac{r_{+} -r_{-}}{r+-r-}$. Avec $m = n + 1$,

$\sqrt{4-\alpha^{2}}\bigl[\Bigl( \sqrt{4-\alpha^{2}}\Bigr)^{n+1} \Bigl( \surd \Bigr)^{n+1}\bigr]$
$\chi_{n}(\alpha) = \frac{1}{4 - \alpha^{2}} \frac{\alpha+i}{2} - \frac{\alpha-i}{2} .$
$i$

$\square$

**Commentaire.** Piège : ne pas refaire un calcul ad hoc ; la formule est le cas complexe de Q1.
En écrivant $\alpha = 2cos\theta$ on retrouve $\chi_{n}(2cos\theta) = \frac{sin((n+1)\theta)}{sin\theta}$ (polynôme de Tchebychev $U_{n}$), utile
pour Q6.

**Question 5d**

**S** $\surd$ **t e.** Développer par le binôme la formule 5c ; seuls les termes de puissance impaire de
$\frac{ratégi}{4 - \alpha^{2}}$
$i$ subsistent, ce qui donne une identité polynomiale.
$\sqrt{4 - \alpha^{2}}$
**Rédaction.** Notons $\beta =$ . Le binôme donne

$(\alpha+i\beta) -(\alpha-i\beta) = 2\sum_{j\geq0} \alpha (i\beta) = 2i\beta \sum_{j=0}^{\lfloor n/2\rfloor}(-1) \alpha (4-\alpha ) ,$
$n_{+1} n_{+1} \bigl( n + 1 \bigr) n_{-2j} 2_{j+1} j\bigl( n + 1 \bigr) n_{-2j} 2 j$
$2j + 1 2j + 1$

en utilisant $(i\beta)^{2j+1} = i(-1)^{j}\beta^{2j+1}$ et $\beta^{2j} = (4 - \alpha^{2})^{j}$. En divisant par $i\beta 2^{n+1}$ (formule 5c) :

$\chi_{n}(X) = \frac{1}{2^{n}} \sum_{j=0}^{\lfloor n/2\rfloor}(-1) X (4 - X ) .$
$j\bigl( n + 1 \bigr) n_{-2j} 2 j$
$2j + 1$

Cette égalité de fonctions polynomiales sur $] - 2,2[$ est une identité dans $\mathbb{R}[X]$. En développant
$(4-X^{2})^{j} = \sum_{l=0}^{j} \bigl(_{l}^{j}\bigr)4^{j-l}(-1)^{l}X^{2l}$ on obtient la forme demandée (somme de produits de coefficients
binomiaux) :
$\chi_{n}(X) = \frac{1}{2^{n}} \sum_{j=0 l=0}^{\lfloor n/2\rfloor j}\sum(-1) 4 X .$
$j_{+l}\bigl( n + 1 \bigr)\bigl(j\bigr) j_{-l} n_{-2j+2l}$
$2j + 1 l$

En regroupant selon $X^{n-2m}$ ( $m = j - l$), le coefficient se simplifie en la forme close $[X^{n-2m}]\chi_{n} =$
$m\bigl(n - m\bigr) m\bigl(_{n-m}\bigr) n_{-2m} 2$
$(-1)$ , c'est-à-dire $\chi_{n}(X) = \sum_{m=0}^{\lfloor n/2\rfloor}(-1) m X$ ; on vérifie sur $n = 2$ ( $X - 1$) et
$m$
$n = 3$ ( $X^{3} - 2X$). $\square$
**Commentaire.** Piège : insister sur le passage « identité sur $] - 2,2[ \Rightarrow$ identité dans $\mathbb{R}[X]$ »
(deux polynômes coïncidant sur un ensemble infini). La forme close $(-1)^{m}\bigl(_{m}^{n-m}\bigr)$ se démontre aussi
par récurrence sur $\chi_{n} = X\chi_{n-1} - \chi_{n-2}$.

**Question 6**

**Stratégie.** Localiser les racines de $\chi_{n}$ via $\chi_{n}(2cos\theta) = sin((n + 1)\theta)/sin\theta$.
$\sqrt{4-\alpha^{2}} \pm_{i\theta} \sqrt{4 - \alpha^{2}}$
**Rédaction.** Pour $\theta \in]0,\pi[$, en posant $\alpha = 2cos\theta$ dans 5c on a $\frac{\alpha\pm i}{2} = e$ et $=$
$2sin\theta$, d'où
$\chi_{n}(2cos\theta) = \frac{e^{i(n+1)\theta} - e^{-i(n+1)\theta}}{2isin\theta} = \frac{sin((n + 1)\theta)}{sin\theta}.$

Cette quantité s'annule ( $sin\theta /= 0$) ssi $(n + 1)\theta \in \pi\mathbb{Z}$, soit $\theta = \frac{k\pi}{n+1}$, $k = 1,...,n$ (pour rester dans
$]0,\pi[$). Les $2cos \frac{k\pi}{n+1}$ sont deux à deux distincts ( $cos$ strictement décroissante sur $]0,\pi[$) : ce sont
donc $n$ racines distinctes du polynôme $\chi_{n}$ de degré $n$, qui sont ses seules racines, toutes simples. La
matrice réelle symétrique $T_{n}$ étant diagonalisable à valeurs propres réelles,

$Sp(T_{n}) = \Bigl\{\bigl(2cos \frac{k\pi}{n+1},1\bigr) : k = 1,...,n\Bigr\}.$

$\square$

**Commentaire.** Piège : bien conclure que ces $n$ valeurs distinctes épuisent le spectre (degré $n$),
donc multiplicités $1$.

**Question 7**

**Stratégie.** Réécrire $S_{f}(T_{n})$ comme l'espérance de 4a.
**Rédaction.** Les valeurs propres de $T_{n}$ étant simples (Q6),

$S_{f}(T_{n}) = \frac{1}{n} \sum_{k=1}^{n}f\bigl(2cos \frac{k\pi}{n+1}\bigr) = E\Bigl(f\bigl(2cos \frac{\pi Un}{n+1}\bigr)\Bigr).$

Par la question 4a, pour $f$ continue sur $[-2,2]$, cette espérance tend vers $\frac{1}{\pi} \int_{-2}^{2} \surd\frac{f(x)}{4-x^{2}}dx$. $\square$

**Commentaire.** Question courte, mais c'est le résultat pivot de la partie IV (loi de l'arcsinus $=$
mesure spectrale limite).

**Question 8a**

**Stratégie.** $T_{n}(a,b,c) = aI_{n} + T_{n}(0,b,c)$, translation du spectre.
**Rédaction.** On a $T_{n}(a,b,c) = aI_{n} + T_{n}(0,b,c)$, donc $\chi_{Tn(a,b,c)}(X) = \chi_{Tn(0,b,c)}(X - a)$. Les
valeurs propres sont translatées de $a$, multiplicités conservées :

$Sp\bigl(T_{n}(a,b,c)\bigr) = \{(\lambda + a,m) : (\lambda,m) \in Sp(T_{n}(0,b,c))\}.$

$\square$

**Commentaire.** Rien à signaler.

**Question 8b**

**Stratégie.** Similitude par une matrice diagonale géométrique, qui multiplie sur-diagonale et sousdiagonale par $r$ et $r^{-1}$.
**Rédaction.** Supposons d'abord $c /= 0$. Soit $D = diag(1,c,c^{2},...,c^{n-1})$, inversible. Pour
$M = T_{n}(0,b,c)$, $(D^{-1}MD)_{ij} = c^{j-i}M_{ij}$ : la sur-diagonale ( $j = i + 1$) devient $bc$, la sous-diagonale
( $j = i - 1$) devient $c \cdot c^{-1} = 1$. Donc $D^{-1}T_{n}(0,b,c)D = T_{n}(0,bc,1)$ : les deux matrices sont
semblables, de même spectre. Avec 8a,

$Sp\bigl(T_{n}(a,b,c)\bigr) = \{(\mu + a,m) : (\mu,m) \in Sp(T_{n}(0,bc,1))\}.$

Si $c = 0$, $T_{n}(0,b,0)$ est strictement triangulaire supérieure (nilpotente), de spectre $\{(0,n)\}$, tout
comme $T_{n}(0,0,1)$ : la relation reste vraie. $\square$

**Commentaire.** Piège de rigueur : la similitude suppose $c /= 0$ (division par $c$) ; le cas dégénéré
$c = 0$ se traite via la nilpotence.

**Question 8c**
$\sqrt{bc}$
**St** $\surd$ **r égie.** Comme $bc > 0$, on symétrise par une similitude diagonale ( $b = c =$ ), se ramenant
$\frac{at}{bc}$
à $T_{n}$ dont le spectre est connu (Q6).
$\sqrt{c/b} n_{-1}$
**Rédaction.** Supposons $bc > 0$ ; alors $c/b > 0$. Posons $r = > 0$ et $D = diag(1,r,...,r )$.
Alo $D^{-1}T_{n}(a,b,c)D)_{ij} = r^{j-i}(T_{n}(a, ))_{ij}$ : la diagonale reste $a$, $\surd$ la ur-diagonale devient $br =$
$\frac{rs (}{c/b} -_{1} \frac{b,c}{b/c} \frac{s}{bc}$
$b\surd$ et la sous-diagonale $cr = c\surd$ , deux quantités égales à $\epsilon$ avec $\epsilon = sgn(b) = sgn(c)$
(l'hypothèse est $bc > 0$, ce qui autorise $b < 0$ et $c < 0$). Donc
$-_{1} \sqrt{bc}$
$D T_{n}(a,b,c)D = aI_{n} + \epsilon T_{n}, \epsilon = sgn(b) \in \{\pm1\},$

matrice réelle symétrique dans les deux cas. Ses valeurs propres (don $\surd$ c utes les valeurs propres
$\frac{to}{bc}$
complexes de $T_{n}(a,b,c)$, qui lui est semblable) sont réelles et valent $a+\epsilon \mu_{k}$ où les $\mu_{k} = 2cos \frac{k\pi}{n+1}$
sont données par Q6. L'ensemble $\{\mu_{k}\}_{k=1..n}$ est stable par $x \mapsto -x$ (l'échange $k \leftrightarrow n+1-k$ change
$\mu_{k}$ en $-\mu_{k}$), donc le signe $\epsilon$ ne change pas le spectre, seulement l'indexation :
$\sqrt{bc} \Bigl( \Bigr)$
$\lambda_{k} = a + 2 cos \frac{k\pi}{n + 1} , k = 1,...,n,$ toutes simples.

$\square$

**Commentaire.** Piège : bien que $T_{n}(a,b,c)$ ne soit pas symétrique ( $b /= c$ en général), elle
est se able à une matrice symétrique, d'où le spectre réel. L'hypothèse $bc > 0$ est ce qui rend
$\frac{mbl}{c/b}$
$r = \surd$ réel.

**Question 9a**
$\sqrt{bc}$
**Stratégie.** Réduire à Q7 par le changement d'échelle $g(x) = f(a + x)$.
**Rédaction.** D'après 8c (valeurs propres simples),
$S_{f} T_{n}(a,b,c) = \frac{1}{n} \sum_{k=1}^{n}f a + 2 cos \frac{k\pi}{n+1} = \frac{1}{n} \sum_{k=1}^{n}g 2cos \frac{k\pi}{n+1} = S_{g}(T_{n}),$
$\bigl( \bigr) \Bigl( \sqrt{bc} \Bigr) \Bigl( \Bigr)$

$\sqrt{bc}$
avec $g(x) = f(a + x)$, continue sur $[-2,2]$ (car $f$ continue sur $\mathbb{R}$). Par Q7,
$\sqrt{bc}$
$S_{f} T_{n}(a,b,c) -_{n}-_{\rightarrow}-_{\infty}\rightarrow \frac{1}{\pi} \int_{-2}^{2} \surd_{\frac{g(x)}{4 - x^{2}}}dx = \frac{1}{\pi} \int_{-2}^{2} \surd_{\frac{+}{4 - x^{2}}} dx.$
$\bigl( \bigr) f(a x)$

$\square$
**Commentaire.** Piège : ici $f$ est continue sur tout $\mathbb{R}$ (les valeurs propres peuvent sortir de
$[-2,2]$) ; c'est $g$ que l'on restreint à $[-2,2]$.

**Question 9b**

**Stratégie.** $q_{n}(y) = nS \infty_{,y]}(T_{n}(a,b,c))$ ; on adapte l'encadrement de 4b, la loi limite (image de
$\surd\frac{1_{(-}}{bc}$
l'arcsinus par $x \mapsto a + x$) étant sans atome.
$\sqrt{bc}$
**Rédaction.** Notons $\lambda_{k} = a + 2 cos \frac{k\pi}{n+1}$. Alors $q_{n}(y) = \#\{k : \lambda_{k} \leq y\} =$
$nS_{1_{(-\infty,y]}}(T_{n}(a,b,c))$. En encadrant l'indicatrice par des rampes continues (exactement comme en
4b) et en appliquant 9a, on obtient $\frac{1}{n}q_{n}(y) \rightarrow F(y)$ où

$1_{\{a} \sqrt{bc} y_{\}}$
$F(y) = \frac{1}{\pi} \int_{-2}^{2} \surd_{\frac{+ x\leq}{4 - x^{2}}} dx.$

En posant $z = y\surd\frac{-a}{bc}$ : si $z \leq -2$, $F(y) = 0$ ; si $z \geq 2$, $F(y) = 1$ ; et pour $-2 < z < 2$,

$F(y) = \frac{1}{\pi} \int_{-2}^{z} \surd_{\frac{dx}{4 - x^{2}}} = \frac{1}{2} + \frac{1}{\pi} arcsin \frac{y -}{2}\surd_{\frac{a}{bc}} .$
$\Bigl( \Bigr)$

$\sqrt{bc}\surd$
Ainsi, pour $y$ dans la « masse » $\bigr]a - 2 bc, a + 2 \bigl[$ (où $F(y) \in]0,1[$),

$\bigl( \bigr)$
$q_{n}(y) \sim n \frac{1}{2} + \frac{1}{\pi} arcsin \frac{y -}{2}\surd_{\frac{a}{bc}} (n \rightarrow \infty).$

Les deux cas ex $\surd$ t mes couvrent le reste de $\mathbb{R}$ (l'énoncé demande un équivalent pour tout $y\surd$ el).
$\frac{rê}{bc} \frac{ré}{bc}$
Pour $y \geq a + 2$ , toutes les val $\surd$ eurs propres sont $\leq\surd y$ onc $q_{n}(y) = n \sim n$. Pour $y \leq a - 2$ —
$\frac{d}{bc}$
borne incluse — on a $\lambda_{k} = a + 2 bccos \frac{k\pi}{n+1} > a - 2$ pour tout $k \in \{1,...,n\}$, car $\frac{k\pi}{n+1} \in]0,\pi[$
donne $cos \frac{k\pi}{n+1} > -1$ ; donc $q_{n}(y) = 0$ pour tout $n \geq 2$, et pas seulement à partir d'un certain rang.
$\square$

**Commentaire.** Piège : l'équivalent n'a de sens que si $F(y) > 0$ ; hors de la masse, préciser
$q_{n} = n$ ou $q_{n} = 0$.
## Troisième Partie

$y H$
$1$
$P_{3}$
$P_{5}$
$0.5$

$\frac{x}{1 -0.8 -0.6 -0.4 -0.2 0.2 0.4 0.6 0.8}$
$- 1$

Figure 3: Les polynômes $P_{n} = Q_{n}\bigl(\frac{1-X}{2}\bigr)$ convergent vers l'échelon $H$, uniformément loin de $0$.

**Question 10a**

**Stratégie.** Encadrements élémentaires : inégalité de Bernoulli pour la borne inférieure, $1-u \leq e^{-u}$
pour la borne supérieure.
$n 2^{n} n n n 2^{n}$
**Rédaction.** Pour $t \in [0,1]_{n}$, $Q_{n}(t) = (1 - t ) \in [0,1]$. Sur $[0,\kappa]_{n}$, $t \leq \kappa$ et $t \mapsto (1 - t )$
décroît, donc $Q_{n}(t) \geq (1 - \kappa^{n})^{2}$ . Par l'inégalité de Bernoulli $((1 - u)^{2} \geq 1 - 2^{n}u$ pour $u \in [0,1])$,

$n 2^{n} n n n$
$0 \leq 1 - Q_{n}(t) \leq 1 - (1 - \kappa ) \leq 2 \kappa = (2\kappa) -_{n}-_{\rightarrow}-_{\infty}\rightarrow 0 (2\kappa < 1),$

donc $sup_{[0,\kappa]} \vert Q_{n} - 1\vert \leq (2\kappa)^{n} \rightarrow 0$ : convergence uniforme vers $1$. Sur $[1 - \kappa,1]$, $t \geq 1 - \kappa > 1/2$
$n -t^{n}$
donc $2t \geq 2(1 - \kappa) > 1$ ; avec $1 - t \leq e$ ,

$n 2^{n} -2^{n}t^{n} -(2t)^{n} -(2(1-\kappa))^{n}$
$0 \leq Q_{n}(t) = (1 - t ) \leq e = e \leq e -_{n}-_{\rightarrow}-_{\infty}\rightarrow 0,$

donc $sup_{[1-\kappa,1]} Q_{n} \rightarrow 0$ : convergence uniforme vers $0$. $\square$

**Commentaire.** Piège : la forme indéterminée $1^{\infty}$ près de $1 - \kappa$ ; l'exposant $2^{n}$ (doubleexponentiel) écrase $t^{n}$ précisément parce que $2t > 1$. Les inégalités de Bernoulli et $1 - u \leq e^{-u}$
rendent tout élémentaire.

**Question 10b**

**Stratégie.** Traduire $P_{n}(x) = Q_{n}\bigl(\frac{1-x}{2}\bigr)$ ; l'échelon en $0$ correspond à $t = \frac{1}{2}$, et $10a$ fournit les deux
régimes.
**Rédaction.** Soit $t = \frac{1-x}{2}$, bijection décroissante de $[-1,1]$ sur $[0,1]$, avec $x \geq 0 \Leftarrow\Rightarrow t \leq \frac{1}{2}$.
Posons $\kappa = \frac{1}{2} - \frac{\eta}{2} \in [0, \frac{1}{2})$ pour $\eta \in]0,1]$. Si $x \in [\eta,1]$ : $t = \frac{1-x}{2} \leq \frac{1-\eta}{2} = \kappa$, donc par 10a
$P_{n}\left(x\right) = Q_{n}(t) \rightarrow 1 = H(x)$ uniformément. Si $x \in [-1,-\eta]$ : $t \geq \frac{1+\eta}{2} = 1 - \kappa$, donc $P_{n}(x) =$
$Q_{n} t \rightarrow 0 = H(x)$ uniformément. Comme $[-1,1] \backslash [-\eta,\eta] \subset [-1,-\eta] \cup [\eta,1]$, on a bien $P_{n} \rightarrow H$
uniformément sur $[-1,1] \backslash [-\eta,\eta]$. $\square$

**Commentaire.** Piège : contrôler la convergence uniformément sur chacun des deux morceaux,
pas seulement ponctuellement.

**Question 11**

**Stratégie.** Escalier de pas $\leq \epsilon$ : uniforme continuité de $f$, sauts $a_{i} = f(c_{i}) - f(c_{i-1})$ contrôlés par
le pas de subdivision.
**Rédaction.** $f$ est uniformément continue sur $[-1,1]$ (Heine) : soit $\delta > 0$ tel que $\vert s - t\vert \leq \delta \Rightarrow$
$\vert f(s) - f(t)\vert \leq \epsilon$. Choisissons $N$ avec $\frac{2}{N+1} \leq \delta$ et $c_{i} = -1 + \frac{2i}{N+1}$ ( $i = 1,...,N$), de sorte que
$-1 < c_{1} < \cdot\cdot\cdot < c_{N} < 1$, avec $c_{1} - (-1) = c_{i+1} - c_{i} = 1 - c_{N} = \frac{2}{N+1} \leq \delta$. Posons $c_{0} = -1$ et

$a_{1} = f(c_{1}) (= f(c_{1}) - f(-1)), a_{i} = f(c_{i}) - f(c_{i-1}) (2 \leq i \leq N).$

Comme $f(-1) = 0$ et $\vert c_{i} -c_{i-1}\vert \leq \delta$, on a $\vert a_{i}\vert \leq \epsilon$ pour tout $i$. La fonction $\Phi(x) = \sum_{i=1}^{N} a_{i}H(x-c_{i})$
vaut $\sum_{j=1}^{i} a_{j} = f(c_{i})$ sur $[c_{i},c_{i+1})$ (avec $c_{N+1} = 1^{+}$) et $0$ sur $[-1,c_{1}\right)$. Pour $x \in [c_{i},c_{i+1})$, $\vert x-c_{i}\vert \leq \delta$
donc $\vert f\left(x\right)- \Phi(x)\vert = \vert f(x) - f(c_{i})\vert \leq \epsilon$ ; pour $x \in [-1,c_{1})$, $\vert f(x - \Phi(x)\vert = \vert f(x) - f(-1)\vert \leq \epsilon$.
Ainsi $\vert f x - \sum_{i=1}^{N} a_{i}H(x - c_{i})\vert \leq \epsilon$ sur $[-1,1]$. $\square$

**Commentaire.** L'hypothèse $f(-1) = 0$ garantit $\vert a_{1}\vert \leq \epsilon$, et la borne $\vert a_{i}\vert \leq \epsilon$ sera essentielle en
Q12.

**Question 12**

**Stratégie.** Remplacer chaque échelon $H(\cdot - c_{i})$ par le polynôme $P_{n}$ (10b). Pour garantir que
l'argument reste dans le domaine $[-1,1]$ où $P_{n}$ est contrôlé (hors de ce domaine $P_{n}$ diverge), on
utilise $P_{n}\bigl(\frac{x-c_{i}}{2}\bigr)$, ce qui ne change pas la limite $H$ tout en gardant $\frac{x-c_{i}}{2} \in [-1,1]$.

**Rédaction.** Quitte à remplacer $f$ par $f - f(-1)$ (une constante est un polynôme), on suppose
$f(-1) = 0$. Fixons $\epsilon > 0$ et appliquons Q11 avec $\epsilon/3$ : on obtient $N$, $-1 < c_{1} < \cdot\cdot\cdot < c_{N} < 1$,
$a_{i} \in [-\epsilon/3,\epsilon/3]$ tels que $\vert f - \Phi\vert \leq \epsilon/3$ sur $[-1,1]$, $\Phi = \sum a_{i}H(\cdot - c_{i})$. Choisissons $\eta > 0$ tel que les
$[c_{i} - \eta,c_{i} + \eta]$ soient deux à deux disjoints. Posons

$F_{n}(x) = \sum_{i=1}^{N}a_{i} P_{n} \frac{x - c_{i}}{2} \in \mathbb{R}[X].$
$\Bigl( \Bigr)$

Pour $x,c_{i} \in [-1,1]$, $\frac{x-c_{i}}{2} \in [-1,1]$ ; de plus $H\bigl(\frac{x-c_{i}}{2}\bigr) = H(x - c_{i})$ (même signe). D'après 10b
appliqué avec le paramètre $\eta/2$, $P_{n}\bigl(\frac{\cdot-c_{i}}{2 x-c}\bigr) \rightarrow H(\cdot - c_{i})$ uniformément sur $\{\vert x - c_{i}\vert \geq \eta\}$ ; il existe
donc $\epsilon_{n} \rightarrow 0$ tel que $\vert H(x - c_{i}) - P_{n}(\frac{i}{2})\vert \leq \epsilon_{n}$ dès que $\vert x - c_{i}\vert \geq \eta$.
Fixons $x \in [-1,1]$. Par disjonction, au plus un indice $i_{0}$ vérifie $\vert x - c_{i0}\vert < \eta$ ; pour lui, $\vert H(x -$
$c_{i0}) - P_{n}(\frac{x-c_{i0}}{2})\vert \leq 1$ (car $P_{n} \in [0,1]$ sur $[-1,1]$ et $H \in \{0,1\}$). Donc

$\vert\Phi(x) - F_{n}(x)\vert \leq \vert a_{i0}\vert \cdot 1 + \sum_{i/=i0} \vert a_{i}\vert\epsilon_{n} \leq \frac{\epsilon}{3} + N \cdot \frac{\epsilon}{3} \epsilon_{n}.$

Pour $n$ assez grand, $N\epsilon_{n} \leq 1$, d'où $\vert\Phi - F_{n}\vert \leq \frac{\epsilon}{3} + \frac{\epsilon}{3} = \frac{2\epsilon}{3}$ sur $[-1,1]$. Finalement $\vert f - F_{n}\vert \leq$
$\vert f - \Phi\vert + \vert\Phi - F_{n}\vert \leq \frac{\epsilon}{3} + \frac{2\epsilon}{3} = \epsilon$ sur $[-1,1]$. Le polynôme $P := F_{n}$ (auquel on rajoute $f(-1)$ dans le
cas général) convient. $\square$

**Commentaire.** Point délicat que je signale : le polynôme $P_{n}(X - c_{i})$ pris tel quel évalue $Q_{n}$
en des arguments $> 1$ lorsque $x - c_{i} < -1$ (possible si $c_{i} > 0$), où $Q_{n}$ diverge ; d'où le recadrage
$P_{n}\bigl(\frac{x-c_{i}}{2}\bigr)$, qui maintient l'argument dans $[-1,1]$ tout en préservant l'échelon. La borne $\vert a_{i}\vert \leq \epsilon$ issue
de Q11 est ce qui rend inoffensif l'unique intervalle « mauvais » $[c_{i0} - \eta,c_{i0} + \eta]$.
## Quatrième Partie

$0.4 y$

$0.3$

$0.2$

$0.1$
$\frac{x}{2 -1 1}$
$-$
$\sqrt{4-x^{2}}$
Figure 4: Densité de la loi du demi-cercle $x \mapsto 2_{\pi}$ : limite de la mesure spectrale de $X_{n}$.

**Question 13a**

**Stratégie.** $X_{n}$ est réelle symétrique, donc diagonalisable à spectre réel ; la trace des puissances est
la somme des puissances des valeurs propres.
**Rédaction.** $X_{n}(\omega)$ est symétrique réelle, donc son polynôme caractéristique est scindé sur
$\mathbb{R}$ et $\sum_{(\lambda,m_{\lambda})} m_{\lambda} = n$. Le théorème spectral donne $X_{n}^{k} = \sum_{(\lambda,m_{\lambda})} \lambda^{k} ($ projecteurs$)$ et $Tr(X_{n}^{k}) =$
$\sum_{(\lambda,m_{\lambda})\in Sp(Xn)} m_{\lambda}\lambda^{k}$. Or $f_{k}(\lambda) = \lambda^{k}$, donc

$S_{n}(f_{k})(\omega) = S_{f_{k}}(X_{n}(\omega)) = \frac{1}{n} \sum_{(\lambda,m_{\lambda})}m_{\lambda}\lambda^{k} = \frac{1}{n}Tr(X_{n}(\omega)^{k}).$

Égalité de variables aléatoires (valable pour tout $\omega$). $\square$

**Commentaire.** Le caractère symétrique de $X_{n}$ (spectre réel de somme des multiplicités $n$) est
indispensable pour identifier $Sp$ à toutes les valeurs propres.

**Question 13b**

**Stratégie.** Calcul par $x = 2cos\theta$ ; on reconnaît les nombres de Catalan.

$k\sqrt{4 - x^{2}} k 2$
**Rédaction.** $\Sigma(f_{k}) = \frac{1}{2\pi} \int_{-2}^{2} x dx = \frac{2^{k+1}}{\pi} \int_{0}^{\pi} cos \theta sin \theta d\theta$ (via $x = 2cos\theta$). Pour $k$
impair, l'intégrande change de signe par $\theta \mapsto \pi - \theta$ : $\Sigma(f_{k}) = 0$. Pour $k = 2m$, avec $sin^{2} = 1 - cos^{2}$
et Wallis $\int_{0}^{\pi} cos^{2p} = \pi\bigl(_{p}^{2p}\bigr)4^{-p}$ :

$\bigl(2m\bigr) \bigl(2m + 2\bigr) \Bigl( \Bigr)\bigl(2m\bigr) \bigl(2m\bigr)$
$\Sigma(f_{2m}) = 2 - \frac{1}{2} = 2 - \frac{2m+1}{m+1} = \frac{1}{m + 1} =: C_{m}.$
$m m + 1 m m$

$\bigl(2m\bigr)$
Donc $\Sigma(f_{k}) = 0 (k$ impair$), \Sigma(f_{2m}) = C_{m} = \frac{1}{m+1} . \square$
$m$

**Commentaire.** Contraste marquant avec Q3c : la loi de l'arcsinus a pour moments $\bigl(_{m}^{2m}\bigr)$, celle
du demi-cercle les nombres de Catalan $C_{m}$.

**Question 13c**

**Stratégie.** Calcul direct des traces pour $k = 0,1,2$ ; pour la seconde partie de $(H_{k})$, montrer que
la variance de $\frac{1}{n}Tr(X_{n}^{k})$ tend vers $0$.
**Rédaction.** $k = 0$. $Tr(I_{n}) = n$ : $\frac{1}{n}E(n) = 1 = \Sigma(f_{0}) = C_{0}$, et $\frac{1}{n^{2}}E(n^{2}) = 1 = \Sigma(f_{0})^{2}$.
$k = 1$. $Tr(X_{n}) = \surd\frac{1}{n} \sum_{i} W_{ii}$, $E(W_{ii}) = 0$ donc $\frac{1}{n}E(TrX_{n}) = 0 = \Sigma(f_{1})$. De plus $E(Tr(X_{n})^{2}) =$
$\frac{1}{n} \sum_{i,j} E(W_{ii}W ) = \frac{1}{n} \cdot n = 1$ (indépendance, $E(W^{2}) = 1$), d'où $\frac{1}{n^{2}}E(Tr(X_{n})^{2}) = \frac{1}{n^{2}} \rightarrow 0 = \Sigma(f_{1})^{2}$.
$k = 2$. $Tr(X_{n}^{2}) \sum_{i,j}^{jj}= (X_{n})_{ij}^{2} = \frac{1}{n}\bigl(\sum_{i} W_{ii}^{2} + 2\sum_{i<j} W_{ij}^{2}\bigr) =: \frac{1}{n}Y$ . Par indépendance et $E(W^{2}) = 1$,

$E\left(Y \right)= n + 2\bigl(_{2}^{n}\bigr) = n^{2}$, donc $\frac{1}{n}E(TrX_{n}^{2}) = \frac{1}{n^{2}}E(Y ) = 1 = \Sigma(f_{2}) = C_{1}$. $Y$ est somme de $n + 2\bigl(_{2}^{n}\bigr) =$
$O n^{2}$ termes indépendants de variance constante $Var(W^{2}) = E(W^{4})-1 < \infty$ (moments finis), donc
$Var(Y ) = O(n^{2})$ et $E(Y^{2}) = E(Y )^{2} + Var(Y ) = n^{4} + O(n^{2})$. Ainsi $\frac{1}{n^{2}}E(Tr(X_{n}^{2})^{2}) = \frac{1}{n^{4}}E(Y^{2}) \rightarrow$
$1 = \Sigma(f_{2})^{2}$. Donc $(H_{k})$ vaut pour $k \in \{0,1,2\}$. $\square$

**Commentaire.** Piège : bien compter les entrées hors-diagonale deux fois (symétrie), et n'utiliser
que la finitude des moments (pour $Var(W^{2})$) et l'indépendance.

**Question 14**

**Stratégie.** $g_{k,B} \geq 0$ : inégalité de Markov, puis majoration ponctuelle $g_{k,B} \leq B^{-k}f_{2k}$.
**Rédaction.** $S_{n}(g_{k,B}) = \frac{1}{n} \sum_{k}m_{\lambda}g_{k,B}(\lambda) \geq 0$. Par l'inégalité de Markov, $P(S_{n}(g_{k,B}) \geq \epsilon) \leq$
$\frac{E(Sn(g_{k,B}))}{\epsilon}$. Or pour $\vert x\vert > B$, $\vert x\vert = \frac{\vert x\vert^{2k}}{\vert x\vert^{k}} < \frac{x^{2k}}{B^{k}}$, donc $g_{k,B} \leq B^{-k}f_{2k}$ sur $\mathbb{R}$. La statistique

$S_{n}$ étant linéaire et croissante ( $g \leq h \Rightarrow S_{n}(g) \leq S_{n}(h)$), on a $S_{n}(g_{k,B}) \leq B^{-k}S_{n}(f_{2k})$, puis
$E(S_{n}(g_{k,B})) \leq B^{-k}E(S_{n}(f_{2k}))$. Ainsi

$P(S_{n}(g_{k,B}) \geq \epsilon) \leq \frac{E(S_{n}(f_{2k}))}{\epsilon B^{k}}.$

$\square$

**Commentaire.** Rien à signaler, si ce n'est de bien justifier $g_{k,B} \geq 0$ pour Markov.

**Question 15**

**Stratégie.** Q14 seule donne une borne cons $t_{\prime}$ ante ; l'indication permet de passer à un exposant $k^{\prime}$
arbitrairement grand, puis d'utiliser $C_{k}\prime \leq 4^{k}$ et $B > 4$.
$\prime k k^{\prime} \prime$
**Rédaction.** Pour $k \leq k$ et $B > 4 > 1$, si $\vert x\vert > B$ alors $\vert x\vert \leq \vert x\vert$ , donc $g_{k,B} \leq g_{k ,B}$ et
$S_{n}(g_{k,B}) \leq S_{n}(g_{k}\prime_{,B})$. Avec Q14 (à l'ordre $k^{\prime}$) puis $(H_{2k}\prime)$ (qui donne $E(S_{n}(f_{2k}\prime)) \rightarrow \Sigma(f_{2k}\prime) = C_{k}\prime$,
donc bornée),
$P(S_{n}(g_{k,B}) \geq \epsilon) \leq \frac{E(S_{n}(f_{2k}\prime))}{k^{\prime} \epsilon B} -_{n}-_{\rightarrow}-_{\infty}\rightarrow \frac{C_{k}\prime}{k^{\prime} \epsilon B},$

donc pour tout $\epsilon^{\prime} > 0$ et tout $n$ assez grand, $P(S_{n}(g_{k,B}) \geq \epsilon) \leq \frac{C_{k}\prime}{\epsilon B^{k\prime}} + \epsilon^{\prime}$ (on évite $limsup$, hors
programme MP). Comme $C_{k}\prime = \frac{1}{k^{\prime}+1}\bigl(_{k}^{2k}\prime^{\prime}\bigr) \leq \bigl(_{k}^{2k}\prime^{\prime}\bigr) \leq 4^{k^{\prime}}$, on a $\frac{C_{k}\prime}{\epsilon B^{k\prime}} \leq \frac{1}{\epsilon}\bigl(\frac{4}{B}\bigr)^{k^{\prime}} -_{k}-_{\prime\rightarrow}--_{\infty}\rightarrow 0$ (car $B > 4$).

Le membre de gauche ne dépendant pas de $k^{\prime}$, il est nul :

$li_{n}mP(S_{n}(g_{k,B}) \geq \epsilon) = 0 (B > 4).$

$\square$

**Commentaire.** Piège central : la borne de Q14 ne tend pas vers $0$ à $k$ fixé ; c'est la comparaison
$g_{k,B} \leq g_{k}\prime_{,B}$ avec $k^{\prime} \rightarrow \infty$ et $B > 4$ qui « tue » la queue.

**Question 16**

**Stratégie.** Bienaymé–Tchebychev : la variance de $S_{n}(f_{k})$ tend vers $0$ par $(H_{k})$.
**Rédaction.** Par Q13a, $S_{n}(f_{k}) = \frac{1}{n}Tr(X_{n}^{k})$. Par $(H_{k})$, $E(S_{n}(f_{k})) = \frac{1}{n}E(TrX_{n}^{k}) \rightarrow \Sigma(f_{k})$ et
$E(S_{n}(f_{k})^{2}) = \frac{1}{n^{2}}E(Tr(X_{n}^{k})^{2}) \rightarrow \Sigma(f_{k})^{2}$. Donc

$Var(S_{n}(f_{k})) = E(S_{n}(f_{k})^{2}) - E(S_{n}(f_{k}))^{2} -_{n}-_{\rightarrow}-_{\infty}\rightarrow \Sigma(f_{k})^{2} - \Sigma(f_{k})^{2} = 0.$

Par l'inégalité de Bienaymé–Tchebychev, $P(\vert S_{n}(f_{k}) - E(S_{n}(f_{k}))\vert \geq \epsilon) \leq \frac{Var(Sn(f_{k}))}{\epsilon^{2}} \rightarrow 0. \square$

**Commentaire.** C'est ici que la seconde partie de $(H_{k})$ (le moment d'ordre $2$) sert : elle exprime
exactement la décorrélation asymptotique donnant $Var \rightarrow 0$.

**Question 17a**

**Stratégie.** Weierstrass (Partie III, maintenant autorisé) approxime $f$ sur $[-B,B]$ par un polynôme
$P$ ; on décompose $f = P - P1_{\vert x\vert>B} + (f - P)1_{[-B,B]}$ et on contrôle le reste déterministe grâce à
$(H_{k})$.
**Rédaction.** Posons $\delta = \epsilon/6$. Par le théorème de Weierstrass sur $[-B,B]$ (démontré en III via
un changement affine), il existe $P \in \mathbb{R}[X]$ avec $sup_{[-B,B]} \vert f -P\vert \leq \delta$. Comme $f = 0$ hors de $[-B,B]$,

$f = P1_{[-B,B]} + (f - P)1_{[-B,B]} = P - P1_{\vert x\vert>B} + (f - P)1_{[-B,B]}.$

$S_{n}$ et $\Sigma$ étant linéaires,

$S_{n}(f) - \Sigma(f) = \{[S_{n}(P) -\}E\{(S_{n}(P))\}]-S\{_{n}(P\}1\{_{\vert x\vert>B}\})+S\{_{n}((f - P)1_{[-B,B]})\}+\{ [E(S_{n}(P)) - \Sigma(f)\}].$

$A C D$

Contrôle de $D$. $\vert(f -P)1_{[-B,B]}\vert \leq \delta$ donc $\vert S_{n}((f -P)1_{[-B,B]})\vert$ r $\frac{1}{n} \sum m_{\lambda} = 1$). Comme $B >$
$\surd\frac{\leq \delta (ca}{4 - x^{2}}$
$4 > 2$, $\Sigma(P1_{\vert x\vert>B}) = 0$ et, sur $[-2,2]$, $\vert P - f\vert \leq \delta$ avec $\frac{1}{2\pi} \int_{-2}^{2} = 1$, d'où $\vert\Sigma(P) - \Sigma(f)\vert \leq \delta$.
$j$
Enfin, écrivant $P = \sum_{j} p_{j}f_{j}$, $(H_{j})$ donne $E(S_{n}(P)\right) = \sum_{j} p_{j} \frac{1}{n}E(TrXn) \rightarrow \Sigma(P)$ ; soit $N$ tel que
$\vert E(S_{n}(P)) - \Sigma(P)\vert \leq \delta$ pour $n \geq N$. Alors $\vert E(S_{n}(P ) - \Sigma(f)\vert \leq 2\delta$, donc $\vert D\vert \leq 3\delta = \epsilon/2$.
Ainsi, pour $n \geq N$, $\{\vert S_{n}(f) - \Sigma(f)\vert \geq \epsilon\}$ entraîne $\vert A - C\vert \geq \epsilon/2$, donc $\vert A\vert \geq \epsilon/4$ ou $\vert C\vert \geq \epsilon/4$.
Par conséquent

$P(\vert S_{n}(f) - \Sigma(f)\vert \geq \epsilon) \leq P(\vert S_{n}(P1_{\vert x\vert>B})\vert \geq \epsilon/4) + P(\vert S_{n}(P) - E(S_{n}(P))\vert \geq \epsilon/4).$

$\square$

**Commentaire.** Piège : bien utiliser $B > 4 > 2$ pour que $1_{\vert x\vert>B}$ ne « voie » pas $[-2,2]$ (support
de $\Sigma$), et $\vert S_{n}(g)\vert \leq sup\vert g\vert$.

**Question 17b**

**Stratégie.** Majorer chacun des deux termes de 17a : le premier par Q15 (queue), le second par Q16
(concentration), le tout pour un polynôme.
**Rédaction.** Écrivons $P = \sum_{j=0}^{d} p_{j}f_{j}$. Second terme. $S_{n}(P) = \sum_{j} p_{j}S_{n}(f_{j})$ et $Var(S_{n}(P)) \leq$
$\sqrt{Var(S_{n}(f_{j}))} 2$
$\bigl(\sum_{j} \vert p_{j}\vert \bigr) \rightarrow 0$ par Q16 ; donc $P(\vert S_{n}(P) - E(S_{n}(P))\vert \geq \epsilon/4) \leq \frac{16Var(Sn(P))}{\epsilon^{2}} \rightarrow 0$.
Premier terme. Pour $\vert x\vert > B$, $\vert P(x)\vert \leq \sum_{j} \vert p_{j}\vert\vert x\vert^{j}$, donc $\vert S_{n}(P1_{\vert x\vert>B})\vert \leq \sum_{j} \vert p_{j}\vert S_{n}(g_{j,B})$. Si cette
somme $\geq \epsilon/4$, l'un des termes vérifie $S_{n}(g_{j,B}) \geq \frac{\epsilon}{4(d+1)\vert p_{j}\vert} =: \epsilon_{j} > 0$ (pour $p_{j} /= 0$), d'où

$P(\vert S_{n}(P1_{\vert x\vert>B})\vert \geq \epsilon/4) \leq \sum_{j:p_{j}/=0}P(S_{n}(g_{j,B}) \geq \epsilon_{j}) -_{n}-_{\rightarrow}-_{\infty}\rightarrow 0$

par Q15 ( $B > 4$). Les deux termes tendant vers $0$, l'inégalité de 17a donne

$nl_{\rightarrow}im_{\infty}P\bigl(\vert S_{n}(f) - \Sigma(f)\vert \geq \epsilon\bigr) = 0.$

Autrement dit, la mesure spectrale empirique de la matrice de Wigner $X_{n}$ converge en probabilité,
testée contre toute fonction continue à support compact, vers la loi du demi-cercle. $\square$

**Commentaire.** Aboutissement du sujet : c'est la loi des grands nombres pour la mesure
spectrale (théorème de Wigner, version « en probabilité »). Piège : la concentration Q16 et la queue
Q15 sont bien utilisées séparément, réunies par la décomposition de 17a.

**Remarque.** Le sujet compose trois idées : (i) une mesure limite reconnue par ses moments (arcsinus
en I–II, demi-cercle en IV) ; (ii) l'universalité via le théorème de Weierstrass (III), qui permet de
passer des moments $f_{k}$ à toute fonction test continue ; (iii) la concentration ( $(H_{k})$ + Bienaymé–
Tchebychev) qui transforme la convergence des moments en convergence en probabilité.
