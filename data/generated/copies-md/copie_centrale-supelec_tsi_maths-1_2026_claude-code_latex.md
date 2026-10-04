# Copie — Mathématiques 1

Concours Centrale-Supélec, session 2026 — filière TSI
La méthode des moindres carrés

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul sujet et du programme officiel de
mathématiques de la filière TSI (millésime 2021) : c'est une copie IA, pas un corrigé officiel. Aucun
commentaire ci-dessous n'attribue quoi que ce soit à un jury : les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question et les exigences du programme.

**Thème et fil directeur.** Le sujet est une traversée complète de la méthode des moindres carrés,
du cas d'école à l'algorithme. Un même énoncé revient sous cinq habits : minimiser $\Vert z - u\Vert$ quand
$u$ parcourt un sous-espace de dimension finie, c'est projeter orthogonalement. La partie A l'illustre
deux fois — distance d'un vecteur de $\mathcal{M}_{4,1}(\mathbb{R})$ à un plan, puis somme partielle de Fourier vue
comme projeté orthogonal; la partie C le refait dans $\mathbb{R}_{n}[X]$ muni du produit scalaire d'évaluation,
où les polynômes de Lagrange forment une base orthonormée toute faite; la partie D traduit enfin le
problème en équations normales $A^{T}Ax = A^{T}y$ et le résout par décomposition en valeurs singulières.
La partie B, purement algébrique, prépare l'outil de convergence dont la partie E a besoin pour faire
tourner la méthode du gradient à pas optimal, dont la vitesse est gouvernée par le conditionnement
$c(A) = \lambda_{p}/\lambda_{1}$ via l'inégalité de Kantorovich.

**Carte stratégique.** L'énoncé annonce que les parties A, B, C et D sont indépendantes; seule la
partie E dépend des parties B et D. Cela dessine un ordre de traitement :
— **Socle à sécuriser d'abord** (cours strict, aucune idée à trouver) : **Q1–Q3** (base orthogonale,
projeté, distance), **Q17–Q20** (polynômes de Lagrange, produit scalaire d'évaluation), **Q11–Q12**
(orthogonalité du système trigonométrique), **Q13**, **Q15**, **Q27–Q28**, **Q34–Q35**. Une copie qui
traite proprement ce socle a déjà couvert le tiers du sujet.
— **Cœur du problème** : **Q24–Q33**. C'est la partie la plus rentable après le socle : très guidée, elle
enchaîne existence du minimum, équations normales et caractérisation **Q32**. La question **Q28**
( $ker(A^{T}A) = kerA$) est le pivot de tout le sujet — elle resservira en Q33, Q36 et Q44.
— **Questions charnières**, à ne pas manquer si l'on veut aller plus loin : **Q14** (critère de convergence
de $(A^{k})$), **Q21** (moindres carrés polynomiaux), **Q30**– **Q32**, **Q36**– **Q38** (construction de la SVD),
**Q49**– **Q50**.
— **Questions les plus exigeantes**, à réserver au temps restant : **Q5**, **Q6**, **Q8**– **Q10** (le bloc «
équation différentielle et coefficients de Fourier complexes »), **Q16**, **Q23**, **Q42**, **Q46**, **Q51**.
— **Réflexes payants** : dans tout ce sujet, une norme nulle donne un vecteur nul (le produit scalaire
est défini), et $\Vert Ax\Vert_{2}^{2} = x^{T}A^{T}Ax$ est la clé de presque toutes les questions matricielles. Enfin, le
théorème de Pythagore fait à lui seul les questions Q30, Q41 et Q43.

## Partie A — Quelques problèmes de minimisation et de convergence

**I — Distance entre un vecteur et un sous-espace vectoriel**

**Question 1**

**Stratégie.** On calcule les trois produits scalaires deux à deux; une famille orthogonale de vecteurs
**non nuls** est libre (résultat du cours), donc génératrice et libre de $F = Vect(e_{1},e_{2},e_{3})$, donc base.
La base orthonormée s'en déduit par normalisation, ce qui suppose de calculer les trois normes.

**Rédaction.** Les trois vecteurs sont non nuls. Avec le produit scalaire canonique $\langle A,B\rangle = A^{T}B$ :

$\langle e_{1},e_{2}\rangle = 1\cdot1+(-2)\cdot1+1\cdot1+0 = 0, \langle e_{1},e_{3}\rangle = 1-0-1+0 = 0, \langle e_{2},e_{3}\rangle = 1+0-1+0 = 0.$

La famille $(e_{1},e_{2},e_{3})$ est donc orthogonale et formée de vecteurs non nuls : elle est libre. Comme elle
engendre $F$ par définition, c'est une base orthogonale de $F$ (et $dimF = 3$).
Les normes valent
$\sqrt{3}\sqrt{6} \sqrt{2}\sqrt{1 + 0 + 1 + 0}\surd \surd$
$\Vert e_{1}\Vert_{2} = 1 + 4 + 1 + 0 = , \Vert e_{2}\Vert_{2} = 1 + 1 + 1 + 0 = , \Vert e_{3}\Vert_{2} = = .$

Une base orthonormée de $F$ est donc

$\Bigl(\surd\frac{1}{6}e_{1}, \surd\frac{1}{3}e_{2}, \surd\frac{1}{2}e_{3}\Bigr).$

$\square$

**Commentaire du correcteur.** Question de démarrage : trois produits scalaires, trois normes, et
l'argument « famille orthogonale de vecteurs non nuls $\Rightarrow$ libre ». Deux omissions coûtent des points
ici. La première : ne pas signaler que les vecteurs sont **non nuls** — l'hypothèse est indispensable, le
vecteur nul est orthogonal à tout et rendrait la famille liée. La seconde : conclure « c'est une base
» sans dire qu'elle engendre $F$ (ici, c'est vrai par définition de $Vect$, mais il faut l'écrire). Enfin,
normaliser signifie diviser par la norme, pas par son carré.

**Question 2**

**Stratégie.** On dispose d'une base orthogonale de $F$ : le cours donne l'expression du projeté orthogonal dans une base orthogonale, $p_{F}(u) = \sum_{i} \frac{\langle u,e_{i}\rangle}{\Vert e_{i}\Vert_{2}^{2}} e_{i}$. Le calcul est direct; on en tirera au passage

une description très simple de $F$, qui servira de vérification.

**Rédaction.** Posons $u = \bigl(x y z t\bigr)^{T}$. On calcule

$\langle u,e_{1}\rangle = x - 2y + z, \langle u,e_{2}\rangle = x + y + z, \langle u,e_{3}\rangle = x - z.$

D'après la question 1, $(e_{1},e_{2},e_{3})$ est une base orthogonale de $F$, donc

$p_{F}(u) = \frac{x - 2y + z}{6} e_{1} + \frac{x + y + z}{3} e_{2} + \frac{x - z}{2} e_{3}.$

Calculons les quatre coordonnées de ce vecteur en réduisant au même dénominateur $6$ :

$1_{e}^{re} : \frac{1}{6}\bigl[(x - 2y + z) + 2(x + y + z) + 3(x - z)\bigr] = \frac{6x}{6} = x,$

$2_{e} : \frac{1}{6}\bigl[\bigl[ - 2(x - 2y + z) + 2(x + y + z) + 0\bigr] =\bigr]\frac{6y}{6} = y,$
3 $: \frac{1}{6} (x - 2y + z) + 2(x + y + z) - 3(x - z) = \frac{6z}{6} = z,$
$4^{e} : 0.$

Ainsi $\left(x\right) \left(x\right)$

$y y$
$pF \left(z\right) = \left(z\right).$

$t 0$

Ce résultat se contrôle immédiatement : $e_{1},e_{2},e_{3}$ ont tous une quatrième coordonnée nulle, donc
$F \subset G := \{(x,y,z,0)^{T}\}$; comme $dimF = 3 = dimG$, on a $F = G$, et le projeté orthogonal sur $F$
consiste bien à annuler la dernière coordonnée. $\square$

$v$

$v - p_{F}(v)$

$0 p_{F}(v)$
$F$

**Figure 1** – Le projeté orthogonal $p_{F}(v)$ est l'unique point de $F$ le plus proche de $v$ ; le vecteur résidu
$v - p_{F}(v)$ est orthogonal à $F$ et sa norme est la distance de $v$ à $F$. C'est le schéma qui gouverne
tout le sujet.

**Commentaire du correcteur.** Le piège est classique : appliquer la formule du projeté en base
orthonormée, $\sum\langle u,e_{i}\rangle e_{i}$, alors que la base donnée n'est qu'orthogonale. Il faut diviser par $\Vert e_{i}\Vert_{2}^{2}$ (ou
travailler avec la base orthonormée de la question 1, ce qui revient au même). L'autre écueil est de
se lancer dans un système linéaire d'orthogonalité sans exploiter la base orthogonale déjà obtenue :
c'est licite mais trois fois plus long. Enfin, remarquer que $F$ est l'hyperplan $\{t = 0\}$ est un excellent
réflexe de vérification — un candidat qui trouve autre chose que $(x,y,z,0)^{T}$ sait immédiatement
qu'il s'est trompé.

**Question 3**

**Stratégie.** Le cours dit que le projeté orthogonal $p_{F}(v)$ est l'unique élément de $F$ minimisant
$\Vert v - u\Vert_{2}$ pour $u \in F$, et que ce minimum est la distance de $v$ à $F$, c'est-à-dire $\Vert v - p_{F}(v)\Vert_{2}$. Il n'y
a plus qu'à appliquer la question 2.

**Rédaction.** $F$ est un sous-espace vectoriel de dimension finie de $\mathcal{M}_{4,1}(\mathbb{R})$. D'après le cours, le
mlainquimesutmion $m$ 2 $ind_{u}o_{\in}n_{F}$ n $\Vert$ e $vp-u(\Vert v_{2})$ e $=$ xi $($ s $1$ t$,$ e $1$, $,$ e $1$ st$,0$ a$)t_{T}$ te,idntonecn $vu-=pp_{F}\left(vv\right)=$ et $($ v $0$ a$,$ u $0$ t$,0\Vert,v1-)_{T}p_{F}$ e $($ t $v)\Vert_{2}$. Avec $v = (1,1,1,1)^{T}$,

$F F$

$m_{u\in}i_{F}n\Vert v - u\Vert_{2} = 1.$

$\square$

**Commentaire du correcteur.** Trois lignes suffisent, à condition de citer le théorème qui autorise
à remplacer un $min$ par un calcul : c'est la caractérisation du projeté orthogonal comme meilleure
approximation. Écrire directement « le minimum vaut $\Vert v - p_{F}(v)\Vert$ » sans nommer ce résultat, c'est
escamoter précisément ce que la question teste. Vérification d'ordre de grandeur : $\Vert v\Vert_{2} = 2$ et $v$ n'est
pas dans $F$, donc la distance doit être strictement comprise entre $0$ et $2$.

II — Séries de Fourier

**Question 4**

**Stratégie.** On vérifie d'abord que $f$ est bien continue sur $\mathbb{R}$ (le raccord en $\pi$ n'est pas gratuit) et
paire, ce qui annule les $b_{n}$. On calcule ensuite $a_{0}$ et $a_{n}$ sur la période $[-\pi,\pi]$ — plus commode que
$[0,2\pi]$ — en linéarisant le produit $cos(\alpha t)cos(nt)$.

**R** $f($ **é**$-$ **d** $\pi$ **a**$)$ **ct** $=$ **io** $f$ **n** $($**.** $\pi)$ C $=$ on $co$ ti $s$ n $($ u $\alpha$ i $\pi$ té$)$.pSaurr $2]\pi-$- $\pi$ p$,$ é $\pi$ ri$]$ o,d $f$ icciotéïn, ceitde $lim$ avec l $a_{+}$ fo $f$ n $($ c $x$ ti$)$ o $=$ n c $c$ o $o$ n $s$ t $($ i$-$ nu $\alpha$ e $\pi t)\mapsto= ccooss\left(\alpha\alpha\pi t\right)$. Apuuisrqaucceo $c$ r $o$ d $s$,

(edstepcalairses.eD $\mathcal{C}_{1}$ onscur $f[-$ es $\pi$ t$,$ c $\pi$ o$]$ n)t.inue sur $\mathbb{R}$, c'est-à-dire $f \in^{x\rightarrow}E^{-}.^{\pi}$ Elle est de plus de classe $\mathcal{C}^{1}$ par morceaux

Parité. Pour $x \in] - \pi,\pi[$ on a $-x \in] - \pi,\pi[$ et $f(-x) = cos(-\alpha x) = cos(\alpha x) = f(x)$; l'égalité
$f(-\pi) = f(\pi)$ vient d'être vérifiée, et la $2\pi$-périodicité propage la parité à $\mathbb{R}$ tout entier. Donc $f$ est
paire, et pour $n \geq 1$ la fonction $t \mapsto f(t)sin(nt)$ est impaire et $2\pi$-périodique, d'où

$b_{n}(f) = \frac{1}{\pi} \int_{0}^{2\pi} f(t)sin(nt)dt = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t)sin(nt)dt = 0,$

en utilisant que l'intégrale d'une fonction $2\pi$-périodique continue par morceaux sur une période ne
dépend pas de la période choisie.
Calcul de $a_{0}$. Comme $\alpha /= 0$ (car $\alpha \in/ \mathbb{Z}$),

$a_{0}(f) = \frac{1}{2\pi} \int_{-\pi}^{\pi} cos(\alpha t)dt = \frac{1}{2\pi}\Bigl[\frac{sin(\alpha t)}{\alpha}\Bigr]_{-\pi}^{\pi} = \frac{1}{2\pi} \cdot \frac{2sin(\alpha\pi)}{\alpha} = \frac{sin(\alpha\pi)}{\alpha\pi}.$

$\alpha \in/$ C $\mathbb{Z}$ a,lcleusl rdéeel $as_{n}\alpha$, $n+\geq n$ e $1$ t. $\alpha$ On$-$ l $n$ inséoanritseno:n $co$ n $s$ u $($ l $\alpha$ s, $t)$ d $c$ o $o$ n $s$ c $(nt) = \frac{1}{2}\bigl[cos((\alpha + n)t) + cos((\alpha - n)t)\bigr]$. Comme

$a_{n}(f) = \frac{1}{2\pi} \int_{-\pi}^{\pi}\bigl[cos((\alpha + n)t) + cos((\alpha - n)t)\bigr]dt = \frac{1}{2\pi} \bigl[\frac{2sin((\alpha + n)\pi)}{\alpha + n} + \frac{2sin((\alpha - n)\pi)}{\alpha - n}\bigr].$

Or $sin((\alpha \pm n)\pi) = sin(\alpha\pi)cos(n\pi) \pm cos(\alpha\pi)sin(n\pi) = (-1)^{n} sin(\alpha\pi)$. D'où

$a_{n}(f) = \frac{(-1)^{n} sin(\alpha\pi)}{\pi} \bigl[\frac{1}{\alpha + n} + \frac{1}{\alpha - n}\bigr] = \frac{(-1)^{n} sin(\alpha\pi)}{\pi} \cdot \frac{2\alpha}{\alpha^{2} - n^{2}}.$

On a bien

$b_{n}(f) = 0, a_{0}(f) = \frac{sin(\alpha\pi)}{\alpha\pi}, a_{n}(f) = \frac{(-1)^{n}}{\pi} \cdot \frac{2\alpha sin(\alpha\pi)}{\alpha^{2} - n^{2}} (n \geq 1).$

$\square$

$1$

$x$
$-3\pi -2\pi -\pi \pi 2\pi 3\pi$

$-1$

**Figure 2** – Allure de $f$ pour $\alpha = 1,5$ : le motif $cos(\alpha x)$ sur $]-\pi,\pi]$ est répété par $2\pi$-périodicité. Le
graphe est symétrique par rapport à l'axe des ordonnées (fonction paire, d'où $b_{n} = 0$) et se raccorde
continûment en $\pm\pi$ ; en revanche la tangente y présente un point anguleux, ce qui explique que $f$ ne
soit que de classe $\mathcal{C}^{1}$ par morceaux.

**Commentaire du correcteur.** Trois points font la différence. (i) La continuité de $f$ en $\pi$ n'est
pas une évidence à passer sous silence : c'est elle qui place $f$ dans $E$ et qui, à la question 5, permettra
$\alpha$ d'é $\in/$ cr $\mathbb{Z}$ irese $Sr_{N}$ t d $(f$ eu$)($ x $\pi$ f$)$ o $\rightarrow$ is — $f(\pi$ p$)$ ouprardlievitsheéroprèamr e $\alpha$ deetDpairric $\alpha h_{2}$ le$-$ t s $na_{2}$ n;siplafsasuetrlpaacriltaerréaguuxladreisuéxe.e(nidi)roLi'thsy.p(ioitih)èLsee

déplacement de l'intervalle d'intégration de $[0,2\pi]$ à $[-\pi,\pi]$ doit être justifié par la $2\pi$-périodicité;
sans lui, on ne peut pas remplacer $f(t)$ par $cos(\alpha t)$ sur tout l'intervalle, et c'est là que les erreurs de
sàig $f$ n $\equiv$ e s $1$'i.nstallent. Contrôle de cohérence : quand $\alpha \rightarrow 0$, $a_{0} \rightarrow 1$ et $a_{n} \rightarrow 0$, ce qui correspond bien

**Question 5**

**Stratégie.** La convergence des deux séries s'obtient par comparaison à une série de Riemann. Pour
les sommes, on dispose de deux théorèmes et d'une fonction dont on connaît tous les coefficients :
le théorème de Dirichlet évalué en $x = \pi$ (là où les $(-1)^{n}$ s'éliminent) donne la première somme; le
théorème de Parseval, qui fait apparaître les $a_{n}^{2}$, donne la seconde.

**Rédaction.** Convergence. Comme $\alpha \in/ \mathbb{Z}$, aucun dénominateur ne s'annule. De plus $n^{2} - \alpha^{2} \sim n^{2}$
quand $n \rightarrow +\infty$, donc

$\vert\frac{1}{n^{2} - \alpha^{2}}\vert_{n\rightarrow}\sim_{+\infty} \frac{1}{n^{2}}, \vert\frac{1}{(n^{2} - \alpha^{2})^{2}}\vert_{n\rightarrow}\sim_{+\infty} \frac{1}{n^{4}}.$

Les séries de Riemann $\sum1/n^{2}$ et $\sum1/n^{4}$ convergent ( $2 > 1$ et $4 > 1$); par comparaison de séries à
termes positifs, les deux séries proposées convergent absolument, donc convergent.
Première somme. La fonction $f$ de la question 4 est continue sur $\mathbb{R}$, $2\pi$-périodique et de classe
$\mathcal{C}^{1}$ par morceaux. Le théorème de Dirichlet s'applique et, $f$ étant continue, sa régularisée est $f$
elle-même : $S_{N}(f)(x) -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow f(x)$ pour tout $x$. En $x = \pi$, avec $cos(n\pi) = (-1)^{n}$ et $b_{n}(f) = 0$ :

$cos(\alpha\pi) = f(\pi) = a_{0}(f) + \sum_{n=1}^{+\infty}a_{n}(f)(-1)^{n} = \frac{sin(\alpha\pi)}{\alpha\pi} + \frac{2\alpha sin(\alpha\pi)}{\pi} \sum_{n=1}^{+\infty} \frac{1}{\alpha^{2} - n^{2}},$

car $(-1)^{n} \cdot (-1)^{n} = 1$. En remplaçant $\alpha^{2} - n^{2}$ par $-(n^{2} - \alpha^{2})$ :

$cos(\alpha\pi) = \frac{sin(\alpha\pi)}{\alpha\pi} - \frac{2\alpha sin(\alpha\pi)}{\pi} \sum_{n=1}^{+\infty} \frac{1}{n^{2} - \alpha^{2}}.$

Comme $\alpha \in/ \mathbb{Z}$, $sin(\alpha\pi) /= 0$ : on peut isoler la somme,

$\sum_{n=1}^{+\infty} \frac{1}{n^{2} - \alpha^{2}} = \frac{1}{2\alpha^{2}} - \frac{\pi cos(\alpha\pi)}{2\alpha sin(\alpha\pi)}.$

Seconde somme. Le théorème de Parseval s'applique à $f$ ( $2\pi$-périodique et continue par morceaux) :
$\frac{1}{2\pi} \int_{0}^{2\pi} f(t)^{2} dt = a_{0}(f)^{2} + \frac{1}{2} \sum_{n=1}^{+\infty}\bigl(a_{n}(f)^{2} + b_{n}(f)^{2}\bigr).$

Le membre de gauche vaut, après linéarisation $cos^{2}(\alpha t) = \frac{1+cos(2\alpha t)}{2}$,

$\frac{1}{2\pi} \int_{-\pi}^{\pi} cos^{2}(\alpha t)dt = \frac{1}{2\pi} \bigl[\pi + \frac{sin(2\alpha\pi)}{2\alpha}\bigr] = \frac{1}{2} + \frac{sin(2\alpha\pi)}{4\alpha\pi} = \frac{1}{2} + \frac{sin(\alpha\pi)cos(\alpha\pi)}{2\alpha\pi},$

en utilisant $sin(2\alpha\pi) = 2sin(\alpha\pi)cos(\alpha\pi)$. Le membre de droite vaut, en notant $S = \sum_{n\geq1} \frac{1}{(n^{2}-\alpha^{2})^{2}}$
et puisque $a_{n}(f)^{2} = \frac{4\alpha^{2} sin^{2}(\alpha\pi)}{\pi^{2}(n^{2}-\alpha^{2})^{2}}$,

$\frac{sin^{2}(\alpha\pi)}{\alpha^{2}\pi^{2}} + \frac{2\alpha^{2} sin^{2}(\alpha\pi)}{\pi^{2}} S.$

On isole $S$ (licite car $sin(\alpha\pi) /= 0$ et $\alpha /= 0$) :
$S = \frac{\pi^{2}}{2\alpha^{2} sin^{2}(\alpha\pi)} \bigl[\frac{1}{2} + \frac{sin(\alpha\pi)cos(\alpha\pi)}{2\alpha\pi} - \frac{sin^{2}(\alpha\pi)}{\alpha^{2}\pi^{2}}\bigr],$

soit après développement

$\sum_{n=1}^{+\infty} \frac{1}{(n^{2} - \alpha^{2})^{2}} = \frac{\pi^{2}}{4\alpha^{2} sin^{2}(\alpha\pi)} + \frac{\pi cos(\alpha\pi)}{4\alpha^{3} sin(\alpha\pi)} - \frac{1}{2\alpha^{4}}.$

$\square$

**Remarque.** Contrôle numérique (avec $\alpha = 0,3$) : la somme partielle de la première série jusqu'à
$n = 3 \cdot 10^{5}$ vaut $1,751384$ et la formule encadrée donne $1,751388$; pour la seconde, $1,29313067$ des
deux côtés. Les deux formules sont cohérentes.

**Commentaire du correcteur.** C'est la première question réellement sélective du sujet. Les erreurs à éviter : (i) oublier de justifier la convergence avant de manipuler les sommes — une somme
infinie qu'on n'a pas prouvée convergente n'est pas un nombre; (ii) appliquer Dirichlet sans vérifier
ses hypothèses ( $\mathcal{C}^{1}$ par morceaux) ni signaler que la continuité de $f$ dispense de la régularisée; (iii)
se tromper de signe en passant de $\alpha^{2} - n^{2}$ à $n^{2} - \alpha^{2}$, ce qui inverse le résultat; (iv) dans Parseval,
oublier le facteur $\frac{1}{2}$ devant la somme ou le carré de $a_{0}$. Choisir $x = \pi$ n'est pas un hasard : c'est
le seul point où les $(-1)^{n}$ des $a_{n}$ se simplifient. Enfin, on peut contrôle $\bigl($ r la prem $\bigr)$ ière formule en la
faatitseanndtuteenddere v $1$ e$/$ r $ns_{2}\alpha$. $\rightarrow 0$ : un développement limité donne $\frac{1}{2\alpha^{2}} - \frac{\pi}{2\alpha} \frac{1}{\alpha\pi} - \frac{\alpha\pi}{3} \rightarrow \frac{\pi^{2}}{6}$, la valeur
$\sum$

**Question 6**

**Stratégie.** La formule demandée est la précédente réécrite : il suffit de poser $t = \alpha\pi$ dans le résultat
de la question 5, après avoir isolé le quotient $cos(\alpha\pi)/sin(\alpha\pi)$. Il faut vérifier que le changement de
paramètre décrit exactement l'ensemble $\mathbb{R} \backslash \pi\mathbb{Z}$.

**Rédaction.** Soit $t \in \mathbb{R} \backslash \pi\mathbb{Z}$ et posons $\alpha = t/\pi$. Alors $\alpha \in \mathbb{R} \backslash \mathbb{Z}$ (car $t \in/ \pi\mathbb{Z}$), donc la question 5
s'applique. En multipliant la formule obtenue par $2\alpha$ et en réarrangeant :
$\frac{\pi cos(\alpha\pi)}{sin(\alpha\pi)} = \frac{1}{\alpha} - 2\alpha\sum_{n=1}^{+\infty} \frac{1}{n^{2} - \alpha^{2}} = \frac{1}{\alpha} + \sum_{n=1}^{+\infty} \frac{2\alpha}{\alpha^{2} - n^{2}},$

le passage à l'intérieur de la somme étant licite car la série converge (question 5) et $2\alpha$ est une
constante. Avec $\alpha\pi = t$ et $\alpha = t/\pi$ :
$\frac{\pi cos(t)}{sin(t)} = \frac{\pi}{t} + \sum_{n=1}^{+\infty} \frac{2t/\pi}{2} = \frac{\pi}{t} + \sum_{n=1}^{+\infty} \frac{2t\pi}{t^{2} - (n\pi)^{2}}.$
$\frac{t^{2}}{\pi^{2}} - n$

En divisant par $\pi /= 0$, on obtient pour tout $t \in \mathbb{R} \backslash \pi\mathbb{Z}$ :

$\frac{cos(t)}{sin(t)} = \frac{1}{t} + \sum_{n=1}^{+\infty} \frac{2t}{t^{2} - (n\pi)^{2}}.$

$\square$

**Commentaire du correcteur.** Question courte, mais deux vérifications l'authentifient. D'abord
l'équivalence des domaines : $t \in/ \pi\mathbb{Z} \Leftarrow\Rightarrow t/\pi \in/ \mathbb{Z}$, ce qui garantit à la fois $sint /= 0$ (division licite)
et l'applicabilité de la question 5. Ensuite la gestion des $\pi$ : on multiplie numérateur et dénominateur
par $\pi^{2}$ dans le terme général, ce qui fait apparaître $(n\pi)^{2}$. Toute copie qui « voit » le résultat sans
écrire ces deux étapes se prive de l'essentiel. On notera que la formule obtenue est le développement
en éléments simples de la cotangente : chaque pôle $n\pi$ de $cot$ apparaît explicitement.

**Question 7**

**Stratégie.** Pure manipulation de définitions : on écrit $e^{-int} = cos(nt) - isin(nt)$ et on reconnaît, par linéarité de l'intégrale, les intégrales qui définissent $a_{n}$ et $b_{n}$. Les deux dernières relations
s'obtiennent en additionnant et soustrayant les deux premières.

**Rédaction.** Soit $n \in \mathbb{N}^{\ast}$. Par linéarité de l'intégrale (les fonctions sont continues sur $[0,2\pi]$ car $f$
est de classe $\mathcal{C}^{2}$) :

$c_{n}(f) = \frac{1}{2\pi} \int_{0}^{2\pi} f(t)\bigl(cos(nt)-isin(nt)\bigr)dt = \frac{1}{2} \frac{1}{\pi} \int_{0}^{2\pi}f(t)cos(nt)dt-\frac{i}{2} \frac{1}{\pi} \int_{0}^{2\pi}f(t)sin(nt)dt = \frac{a_{n}(f) - ib_{n}(f)}{2}.$

$\{ =_{a}\}_{n}\{_{(f)} \} \{ =_{b}\}_{n}\{_{(f)} \}$

De même, $e^{int} = cos(nt) + isin(nt)$ donne

$c_{-n}(f) = \frac{1}{2\pi} \int_{0}^{2\pi} f(t)e^{int}dt = \frac{a_{n}(f) + ib_{n}(f)}{2}.$

En additionnant ces deux égalités : $c_{n}(f) + c_{-n}(f) = a_{n}(f)$. En les soustrayant : $c_{n}(f) - c_{-n}(f) =$
$-ib_{n}(f)$, d'où, en multipliant par $i$ et grâce à $i \cdot (-i) = 1$,

$a_{n}(f) = c_{n}(f) + c_{-n}(f)$ et $b_{n}(f) = i\bigl(c_{n}(f) - c_{-n}(f)\bigr).$

$\square$

**Commentaire du correcteur.** Question de cours déguisée : le seul risque est le signe de $i$, et
l'oubli du fait que $c_{-n}$ s'obtient en changeant $n$ en $-n$ dans la définition, donc $e^{-i(-n)t} = e^{int}$.
Attention aussi aux normalisations : $a_{n}$ et $b_{n}$ sont définis avec $1/\pi$, $c_{n}$ avec $1/2\pi$ — c'est de là
que vient le facteur $2$ au dénominateur. Ici $f$ est à valeurs complexes, donc $a_{n}(f)$ et $b_{n}(f)$ sont des
nombres complexes : on ne peut pas invoquer de relation de conjugaison entre $c_{n}$ et $c_{-n}$.

**Question 8**

**Stratégie.** Deux intégrations par parties successives font sortir les crochets — nuls par $2\pi$périodicité de $f$ et de $f^{\prime}$ — et abaissent $f^{\prime\prime}$ en $f$ au prix d'un facteur $(in)^{2}$. On utilise ensuite
l'équation $(\mathcal{E})$ pour calculer $c_{n}(f^{\prime\prime})$ d'une seconde manière, ce qui donne la relation de récurrence;
celle-ci se propage vers le bas depuis $n = 0$ pour les indices négatifs, et vers le haut par récurrence
pour les indices positifs.

**Rédaction.** Soit $n \in \mathbb{Z}$. Comme $f$ est de classe $\mathcal{C}^{2}$ et $2\pi$-périodique, $f^{\prime}$ et $f^{\prime\prime}$ sont continues et
$2\pi$-périodiques; en particulier $f(2\pi) = f(0)$ et $f^{\prime}(2\pi) = f^{\prime}(0)$.
Première expression. Deux intégrations par parties (les fonctions sont de classe $\mathcal{C}^{1}$ sur $[0,2\pi]$) :

$\int_{0}^{2\pi} f^{\prime\prime}(t)e^{-int}dt = \Bigl[f^{\prime}(t)e^{-int}\Bigr]_{0}^{2\pi} + in\int_{0}^{2\pi} f^{\prime}(t)e^{-int}dt.$

Le crochet vaut $f^{\prime}(2\pi)e^{-2in\pi} - f^{\prime}(0) = f^{\prime}(2\pi) - f^{\prime}(0) = 0$ car $e^{-2in\pi} = 1$. De même

$\int_{0}^{2\pi} f^{\prime}(t)e^{-int}dt = \Bigl[f(t)e^{-int}\Bigr]_{0}^{2\pi} + in\int_{0}^{2\pi} f(t)e^{-int}dt = 0 + in \cdot 2\pi c_{n}(f).$

En combinant : $\int_{0}^{2\pi} f^{\prime\prime}(t)e^{-int}dt = (in)^{2} 2\pi c_{n}(f) = -2\pi n^{2}c_{n}(f)$, d'où

$c_{n}(f^{\prime\prime}) = -n^{2}c_{n}(f).$

Seconde expression. L'équation $(\mathcal{E})$ donne $f^{\prime\prime}(t) = -e^{it}f(t)$, donc

$c_{n}(f^{\prime\prime}) = -\frac{1}{2\pi} \int_{0}^{2\pi} e^{it}f(t)e^{-int}dt = -\frac{1}{2\pi} \int_{0}^{2\pi} f(t)e^{-i(n-1)t}dt = -c_{n-1}(f).$

En égalant les deux expressions : $-c_{n-1}(f) = -n^{2}c_{n}(f)$, c'est-à-dire

$c_{n-1}(f) = n^{2}c_{n}(f) (n \in \mathbb{Z}).$

Conséquences. Pour $n = 0$ la relation donne $c_{-1}(f) = 0$. Montrons par récurrence sur $k \geq 1$
que $c_{-k}(f) = 0$. C'est acquis pour $k = 1$. Si $c_{-k}(f) = 0$, la relation appliquée à $n = -k$ donne
$c_{-k-1}(f) = k^{2}c_{-k}(f) = 0$. Donc $c_{n}(f) = 0$ pour tout $n < 0$.
Pour $n \geq 1$, la relation se réécrit $c_{n}(f) = \frac{c_{n-1}(f)}{n^{2}}$. Montrons par récurrence que $c_{n}(f) = \frac{c_{0}(f)}{(n!)^{2}}$ :

c'est vrai pour $n = 0$ (car $0! = 1$), et si c'est vrai au rang $n-1$ alors $c_{n}(f) = \frac{1}{n^{2}} \cdot \frac{c_{0}(f)}{((n - 1)!)^{2}} = \frac{c_{0}(f)}{(n!)^{2}}$,

puisque $n! = n(n - 1)!$. Finalement

$c_{n}(f) = \left\{\frac{c_{0}(f)}{(n!)^{2}}$ si $n \geq 0,$

$\left\{0$ si $n < 0.$

$\square$

**Commentaire du correcteur.** La question demande trois choses et chacune a son piège. (i)
L'annulation des crochets repose sur la périodicité de $f$ et de $f^{\prime}$ ainsi que sur $e^{-2in\pi} = 1$ : il faut
écrire ces trois ingrédients. (ii) Le passage de $e^{it}e^{-int}$ à $e^{-i(n-1)t}$ demande un peu de soin sur le
signe : c'est $c_{n-1}$ et non $c_{n+1}$. (iii) Pour les indices négatifs, on ne peut pas « faire tendre $n$ vers
$-\infty$ » : il faut amorcer en $n = 0$ (qui donne $c_{-1} = 0$) puis descendre par récurrence. Beaucoup de
copies traitent le cas $n \geq 0$ et oublient de traiter séparément le cas $n < 0$, alors que c'est là que la
relation est la plus subtile — le coefficient $n^{2}$ ne s'annule jamais pour $n /= 0$, donc l'information ne
vient que de $n = 0$.

**Question 9**

**Stratégie.** Le théorème de Dirichlet du programme concerne les fonctions à valeurs réelles ; on
l'applique donc séparément à $Ref$ et $Imf$, puis on recombine par linéarité. On convertit ensuite
l'écriture réelle $a_{n} cos+b_{n} sin$ en écriture exponentielle à l'aide de la question 7, et on injecte les
valeurs de la question 8.

**Rédaction.** Convergence de la série de Fourier. Posons $u = Ref$ et $v = Imf$ : ce sont deux
fonctions $2\pi$-périodiques de classe $\mathcal{C}^{2}$ à valeurs réelles, donc continues et de classe $\mathcal{C}^{1}$ par morceaux.
Le théorème de Dirichlet s'applique à chacune et, la fonction étant continue, la limite est la fonction

$S$ delolen $($-n $f$ mé$)$ ês $=$ mpae $S$ r:d $S($ e $u^{N}$ s$)($ i $u$ n $+)$ t $($ é $ix$ g $S$ r$)$ a $\rightarrow$ l $($ e $v$ s$)u$, $($ iel $x$ ts,$)$ speotonut $S$ r $l^{N}$ itn $($ oé $v$ ua$)$ ti $($ r $xx$ e$)$ s $\in\rightarrow$ en $\mathbb{R}vf$, $(x$:$)ap_{n}($ o $f$ u$)$ r $=$ tou $at_{n}(xu)\in+\mathbb{R}i$. $aL_{n}$ e $($ s $v)$ coeetffidceiemnêtms deepFoouurr $b$ i $e_{n}$ r. Détoannct

$N N N$

$S_{N}(f)(x) = a_{0}(f) + \sum_{n=1}^{N}\bigl(a_{n}(f)cos(nx) + b_{n}(f)sin(nx)\bigr) -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow f(x).$

Passage à l'écriture exponentielle. D'après la question 7, pour $n \geq 1$,

$a_{n}(f)cos(nx) + b_{n}(f)sin(nx) = \bigl(c_{n}(f\bigl() + c_{-n}(f)\bigr)cos(nx) +\bigr) i\bigl(c_{n}(f) -\bigl( c_{-n}(f)\bigr)sin(nx) \bigr)$
$= c_{n}(f) cos(nx) + isin(nx) + c_{-n}(f) cos(nx) - isin(nx)$
$= c_{n}(f)e^{inx} + c_{-n}(f)e^{-inx}.$

Par ailleurs $a_{0}(f) = c_{0}(f)$ par définition. On obtient donc, pour tout $x \in \mathbb{R}$,

$f(x) = c_{0}(f) + \sum_{n=1}^{+\infty}\bigl(c_{n}(f)e^{inx} + c_{-n}(f)e^{-inx}\bigr),$

la série convergeant comme limite des sommes partielles $S_{N}(f)(x)$.
Valeurs des coefficients. La question 8 donne $c_{-n}(f) = 0$ pour $n \geq 1$ et $c_{n}(f) = \frac{c0(f)}{(n!)^{2}}$ pour $n \geq 0$.
Donc
$f(x) = c_{0}(f) + \sum_{n=1}^{+\infty} \frac{c_{0}(f)}{(n!)^{2}}e^{inx} = c_{0}(f)\sum^{+\infty} \frac{e^{inx}}{(n!)^{2}}$

$\frac{n=0}{2}$
(plaarsléarireècgolenvdeergde'Aalbesmolbuemrte)n.t puisque $\vert e^{inx}/(n!)^{2}\vert = 1/(n!)$ et que $\sum1/(n!)^{2}$ converge, par exemp $\square$ le

**Commentaire du correcteur.** Le point sensible est le statut du théorème de Dirichlet : au
programme de TSI, il est énoncé pour des fonctions à valeurs réelles. Le séparer en partie réelle
et partie imaginaire n'est pas une coquetterie, c'est la seule façon rigoureuse de l'utiliser ici — et
c'est très peu coûteux. Second point : il faut justifier que $f$ est continue (elle est $\mathcal{C}^{2}$) pour identifier
la limite à $f(x)$ et non à la régularisée. Troisième point : la dernière égalité n'est pas un simple
changement d'écriture, elle utilise les deux résultats de la question 8 — la nullité des coefficients
d'indice négatif fait disparaître toute la moitié gauche de la série.

**Question 10**

**Stratégie.** La dimension vient du théorème de Cauchy linéaire pour les équations du second ordre :
l'application « conditions initiales » $f \mapsto (f(0),f^{\prime}(0))$ est un isomorphisme de l'espace des solutions
sur $\mathbb{C}^{2}$. Pour la seconde question, on compare cette dimension $2$ à celle de l'espace des solutions
$2\pi$-périodiques, que les questions 8 et 9 identifient comme une droite.

**Rédaction.** Dimension. L'équation $(\mathcal{E})$ s'écrit $y^{\prime\prime} + a(x)y^{\prime} + b(x)y = 0$ avec $a \equiv 0$ et $b : x \mapsto e^{ix}$,
fonctions continues sur l'intervalle $\mathbb{R}$. Notons $S$ l'ensemble de ses solutions, qui est un $\mathbb{C}$-espace
vectoriel. L'application
$\Phi : S -\rightarrow \mathbb{C}^{2}, g \mapstochar-\rightarrow \bigl(g(0),g^{\prime}(0)\bigr)$

est clairement linéaire. Le théorème de Cauchy linéaire affirme que, pour toute condition initiale
$(\mu,\nu) \in \mathbb{C}^{2}$, il existe une unique solution $g$ de $(\mathcal{E})$ telle que $g(0) = \mu$ et $g^{\prime}(0) = \nu$ : l'existence signifie
que $\Phi$ est surjective, l'unicité qu'elle est injective. Donc $\Phi$ est un isomorphisme et

$dim_{\mathbb{C}} S = 2.$

Existence d'une solution non $2\pi$-périodique. Notons $g_{0} : x \mapsto \sum_{n\geq0} \frac{e^{inx}}{(n!)^{2}}$, dont l'énoncé admet
que c'est une solution de $(\mathcal{E})$; elle est $2\pi$-périodique (chaque $e^{inx}$ l'est) et non nulle car $g_{0}(0) =$
$\sum_{n\geq0} \frac{1}{(n!)^{2}} > 0$. Soit $P$ l'ensemble des solutions de $(\mathcal{E})$ qui sont $2\pi$-périodiques : c'est un sous-espace
vectoriel de $S$. Toute $g \in P$ est de classe $\mathcal{C}^{2}$ (c'est une solution) et $2\pi$-périodique, donc les questions
8 et 9 s'appliquent et donnent $g = c_{0}(g)g_{0}$. Ainsi $P \subset \mathbb{C}g_{0}$, et l'inclusion réciproque est claire :
$P = \mathbb{C}g_{0}$ est de dimension $1$.

Comme $dimS = 2 > 1 = dimP$, l'inclusion $P \subset S$ est stricte : il existe une solution de $(\mathcal{E})$ qui
n'est pas $2\pi$-périodique. Par exemple, l'unique solution $g_{1}$ telle que $g_{1}(0) = 0$ et $g_{1}^{\prime}(0) = 1$ n'est pas
$2\pi$-périodique : sinon elle serait de la forme $cg_{0}$ avec $cg_{0}(0) = 0$, donc $c = 0$ (car $g_{0}(0) /= 0$), donc
$g_{1} = 0$, ce qui contredit $g_{1}^{\prime}(0) = 1$.

Oui : $(\mathcal{E})$ admet des solutions non $2\pi$-périodiques.

$\square$

**Commentaire du correcteur.** Beaucoup de copies répondront « dimension $2$ » sans justification :
c'est la justification qui est demandée, et elle tient en trois lignes (isomorphisme conditions initiales).
Il faut nommer le théorème de Cauchy linéaire et vérifier ses hypothèses — coefficients continus sur
un intervalle. Pour la seconde partie, l'erreur serait de répondre « oui » sans preuve, ou de croire qu'il
faut exhiber une solution explicite : l'argument est un pur comptage de dimensions, rendu possible
par les questions 8 et 9 qui montrent que les solutions périodiques sont toutes proportionnelles à $g_{0}$.
Noter que le fait que $g_{0}$ soit non nulle est indispensable (sinon $P = \{0\}$ et le raisonnement changerait
de forme, mais pas de conclusion).

**Question 11**

**Stratégie.** Calcul direct des produits scalaires $\varphi$ entre les fonctions $e_{n} : x \mapsto cos(nx)$ et $f_{n} : x \mapsto$
$sin(nx)$, par linéarisation. Pour la seconde question, il suffit de comparer $\Vert e_{0}\Vert$ à $\Vert e_{1}\Vert$.

**Rédaction.** Toutes ces fonctions sont continues et $2\pi$-périodiques, donc appartiennent à $E$. Soient
$n,m \in \mathbb{N}$ avec $n /= m$; on linéarise :

$\varphi(e_{n},e_{m}) = \frac{1}{2\pi} \int_{0}^{2\pi}cos(nx)cos(mx)dx = \frac{1}{4\pi} \int_{0}^{2\pi}\bigl[cos((n + m)x) + cos((n - m)x)\bigr]dx = 0,$

car $n + m$ et $n - m$ sont des entiers non nuls (si $n /= m$ et $(n,m) /= (0,0)$) et $\int_{0}^{2\pi} cos(kx)dx = 0$
pour $k \in \mathbb{Z}^{\ast}$. De même, pour $1 \leq n /= m$,

$\varphi(f_{n},f_{m}) = \frac{1}{4\pi} \int_{0}^{2\pi} \bigl[cos((n - m)x) - cos((n + m)x)\bigr]dx = 0.$

Enfin, pour tous $n \in \left[0,N\right]$ et $m \in \left[1,N\right]$,

$\varphi(e_{n},f_{m}) = \frac{1}{4\pi} \int_{0}^{2\pi} \bigl[sin((n + m)x) - sin((n - m)x)\bigr]dx = 0,$

car $\int_{0}^{2\pi} sin(kx)dx = 0$ pour tout $k \in \mathbb{Z}$ (y compris $k = 0$). La famille $(e_{0},...,e_{N},f_{1},...,f_{N})$ est
donc orthogonale pour $\varphi$.
Elle n'est pas orthonormale : en effet $e_{0}$ est la fonction constante égale à $1$, donc $\Vert e_{0}\Vert^{2} =$
$\frac{1}{2\pi} \int_{0}^{2\pi} 1dx = 1$, tandis que pour $n \geq 1$,

$\Vert e_{n}\Vert^{2} = \frac{1}{2\pi} \int_{0}^{2\pi} cos^{2}(nx)dx = \frac{1}{4\pi} \int_{0}^{2\pi} \bigl[1 + cos(2nx)\bigr]dx = \frac{1}{2},$

et de même $\Vert f_{n}\Vert^{2} = \frac{1}{2}$. Comme $\Vert e_{1}\Vert = \surd\frac{1}{2} /= 1$, la famille est orthogonale mais non orthonormale.

Famille orthogonale; non orthonormale, car $\Vert e_{0}\Vert = 1$ et $\Vert e_{n}\Vert = \Vert f_{n}\Vert = \surd\frac{1}{2} (n \geq 1).$

$\square$

**Commentaire du correcteur.** Question de cours, mais où l'exhaustivité compte : il y a trois
familles de produits scalaires à traiter ( $e$– $e$, $f$– $f$, $e$– $f$), et le cas $e_{0}$ doit être examiné à part (c'est la
seule fonction de norme $1$). L'erreur la plus fréquente sur ce type de question est de répondre « oui,
orthonormale » par habitude du système trigonométrique normalisé : ici le produit scalaire porte le
facteur $\frac{1}{2\pi}$ et non $\frac{1}{\pi}$, ce qui casse la normalisation pour $n \geq 1$. On peut au passage remarquer que la
famille étant orthogonale et formée de vecteurs non nuls, elle est libre : $dimV_{N} = 2N + 1$.

**Question 12**

**Stratégie.** On applique la formule du projeté orthogonal en base orthogonale, avec les normes
calculées à la question 11; les facteurs $\frac{1}{2}$ au dénominateur transforment exactement $\varphi(g,e_{n})$ en
$a_{n}(g)$. On reconnaît alors $S_{N}(g)$, et le cours donne que le projeté réalise la distance minimale.

**Rédaction.** D'après la question 11, $(e_{0},...,e_{N},f_{1},...,f_{N})$ est une base orthogonale de $V_{N}$ (famille
orthogonale de vecteurs non nuls, donc libre, et génératrice par définition de $V_{N}$). La formule du
projeté orthogonal en base orthogonale donne

$p_{V_{N}}(g) = \frac{\varphi(g,e_{0})}{\Vert e_{0}\Vert^{2}}e_{0} + \sum_{n=1}^{N}\bigl(\frac{\varphi(g,e_{n})}{\Vert e_{n}\Vert^{2}}e_{n} + \frac{\varphi(g,f_{n})}{\Vert f_{n}\Vert^{2}}f_{n}\bigr).$

Or $\frac{\varphi(g,e_{0})}{\Vert e_{0}\Vert^{2}} = \frac{1}{2\pi} \int_{0}^{2\pi} g(t)dt = a_{0}(g)$, et pour $n \geq 1$, comme $\Vert e_{n}\Vert^{2} = \Vert f_{n}\Vert^{2} = \frac{1}{2}$,

$\frac{\varphi(g,e_{n})}{\Vert e_{n}\Vert^{2}} = 2 \cdot \frac{1}{2\pi} \int_{0}^{2\pi} g(t)cos(nt)dt = a_{n}(g), \frac{\varphi(g,f_{n})}{\Vert f_{n}\Vert^{2}} = b_{n}(g).$

Donc
$p_{V_{N}}(g) = a_{0}(g) + \sum_{n=1}^{N}\bigl(a_{n}(g)e_{n} + b_{n}(g)f_{n}\bigr) = S_{N}(g).$

Enfin, $V_{N}$ est un sous-espace vectoriel de dimension finie de $E$ ; d'après le cours, le projeté orthogonal
de $g$ sur $V_{N}$ est l'unique élément de $V_{N}$ qui minimise $\Vert g - v\Vert$ pour $v \in V_{N}$. La fonction $h = S_{N}(g)$,
qui est continue et $2\pi$-périodique donc élément de $E$, convient :

$h = S_{N}(g)$ vérifie $\Vert g - h\Vert =_{v}m_{\in V}in \Vert g - v\Vert.$
$N$
$\square$

**Commentaire du correcteur.** C'est le point de rencontre annoncé par le titre du sujet : la
$N$-ième somme de Fourier est un problème de moindres carrés, dans l'espace $E$ muni de $\varphi$. Deux
erreurs guettent. La première, déjà rencontrée à la question 2 : utiliser la formule du projeté en
base orthonormée alors que la base n'est qu'orthogonale — ici cela ferait perdre le facteur $2$ et
donnerait $\frac{an}{2}$ au lieu de $a_{n}$. La seconde : oublier de vérifier que $h \in E$, alors que l'énoncé le demande
explicitement (« une fonction $h \in E$ »). Il faut aussi citer le théorème de meilleure approximation,
sans quoi la conclusion sur le minimum est une affirmation gratuite.

## Partie B — Limites de suites de matrices

**Question 13**

**Stratégie.** Par définition, une suite de matrices converge si et seulement si chacune de ses suites de
coefficients converge. Il suffit donc, pour prouver la divergence, d'exhiber un coefficient dont la suite
diverge. Les deux matrices proposées sont d'ordre fini pour la multiplication ( $A^{2} = I_{2}$, $B^{3} = I_{2}$), ce
qui rend les puissances périodiques et non constantes.

**Rédaction.** Cas de $A$. Un calcul direct donne $A^{2} = \bigl(01 10\bigr)^{2} = \bigl(10 01\bigr) = I_{2}$. Par récurrence

immédiate, $A^{2k} = I_{2}$ et $A^{2k+1} = A$ pour tout $k \in \mathbb{N}$. Le coefficient en position $(1,1)$ de $A^{k}$ vaut donc
$1$ si $k$ est pair et $0$ si $k$ est impair : la suite $(m_{k,1,1})_{k\in\mathbb{N}}$ possède deux valeurs d'adhérence distinctes,
$0$ et $1$, donc diverge. Par définition de la convergence d'une suite de matrices, $(A^{k})_{k\in\mathbb{N}}$ diverge.
Cas de $B$. On reconnaît $cos\bigl(\frac{2\pi}{3}\bigr) = -\frac{1}{2}$ et $sin\bigl(\frac{2\pi}{3}\bigr) = \sqrt{3}_{2}$, donc

$B = \bigl(csoins\theta\theta -cosisn\theta\theta\bigr)$ avec $\theta = \frac{2\pi}{3}.$

Le produit d $\bigl($ e $c$ d $o$ e $s$ u $k$ x $\theta$ mat$-$ ri $s$ c $i$ e $n$ s $(k$ d $\theta$ e$)$ r $\bigr)$ otation étant la rotation de la somme des angles, une récurrence
donne $B^{k} = sin\left(k\theta\right) cos(k\theta)$ . En particulier $B^{3} = I_{2}$ (rotation d'angle $2\pi$). Le coefficient $(1,1)$

ndoen $Bc^{k}$ onvastuatn $c$ te $o$, $s\bigl($ d $\frac{2k\pi}{3}$ onc $\bigr)$,dqivueirgpernented. Asuicncseis $($ s $B$ i $v_{k}$ e$)$ mentdlievsevrgaele.urs $1,-\frac{1}{2},-\frac{1}{2},1,...$ : la suite est périodique
$k\in\mathbb{N}$

Les suites $(A^{k})$ et $(B^{k})$ divergent.

$\square$

**Commentaire du correcteur.** Question de mise en train, où l'on gagne du temps en ne calculant
qu'un seul coefficient : la définition de la convergence matricielle est coefficient par coefficient, donc
un seul témoin suffit à faire diverger l'ensemble. L'erreur à éviter est de vouloir invoquer un résultat
général de la question 14 — qui n'est pas encore démontré, et qui d'ailleurs ne s'appliquerait pas à
$B$, cette matrice n'étant pas diagonalisable sur $\mathbb{R}$ (son polynôme caractéristique $X^{2} +X +1$ n'a pas
de racine réelle). Il faut aussi justifier la forme de $B^{k}$ : « $B$ est une rotation » est une observation,
pas une démonstration; la récurrence ou la formule d'addition des angles doit apparaître.

**Question 14**

**Stratégie.** On écrit $A = PDP^{-1}$ avec $D$ diagonale réelle, d'où $A^{k} = PD^{k}P^{-1}$. Le résultat admis
en préambule de la partie (multiplication à gauche et à droite par des matrices fixes) permet de
transférer la convergence dans les deux sens entre $(A^{k})$ et $(D^{k})$. Il ne reste qu'à caractériser les réels
$\mu$ tels que $(\mu^{k})$ converge.

**Rédaction.** Préliminaire. Comme $A$ est diagonalisable sur $\mathbb{R}$, il existe $P \in GL_{n}(\mathbb{R})$ et $D =$
$Diag_{n,n}(\mu_{1},...,\mu_{n})$ à coefficients réels telles que $A = PDP^{-1}$. Le polynôme caractéristique de $A$ est
alors celui de $D$, scindé sur $\mathbb{R}$, donc $Sp(A) = \{\mu_{1},...,\mu_{n}\} \subset \mathbb{R}$ : le spectre complexe de $A$ est bien
formé de réels. Une récurrence immédiate donne $A^{k} = PD^{k}P^{-1}$ et $D^{k} = Diag_{n,n}(\mu_{1}^{k},...,\mu_{n}^{k})$.

Lemme scalaire. Pour $\mu \in \mathbb{R}$, la suite $(\mu^{k})_{k\in\mathbb{N}}$ converge si et seulement si $\mu \in] - 1,1]$. En effet :
dsio $\vert$ n $\mu$ c $\vert$ d $<$ iv $1$ eragleor;ssi $\mu\vert^{k}\mu\rightarrow\vert >01$; asilo $\mu$ rs $=\vert\mu1\vert_{k}$ al $\rightarrow$ ors $+\mu\infty^{k}=$ et $1$ la $\rightarrow$ su $1$ it;esin' $\mu$ es $=$ t p$-$ a $1$ s lbaosrnuéitee, vdaountcadlitveerrngaet.ivement $1$ et $-1$

Sens direct. Supposons $(A^{k})$ convergente. En appliquant le résultat admis avec les matrices fixes
$P^{-1}$ (à gauche) et $P$ (à droite), la suite $(P^{-1}A^{k}P)_{k} = (D^{k})_{k}$ converge. Par définition, chaque suite
de coefficients diagonaux $(\mu_{i}^{k})_{k}$ converge, donc $\mu_{i} \in]-1,1]$ pour tout $i$ d'après le lemme, c'est-à-dire
$Sp(A) \subset] - 1,1]$.
Réciproque. Supposons $Sp(A) \subset] - 1,1]$. Alors chaque $(\mu_{i}^{k})_{k}$ converge d'après le lemme, donc
$(D^{k})_{k}$ converge (tous ses coefficients convergent : les coefficients hors diagonale sont constants égaux
à $0$). Le résultat admis appliqué avec $P$ à gauche et $P^{-1}$ à droite montre que $(PD^{k}P^{-1})_{k} = (A^{k})_{k}$
converge.
$(A^{k})_{k\in\mathbb{N}}$ converge $\Leftarrow\Rightarrow Sp(A) \subset] - 1,1].$

$\square$

$\mu = -1$ exclu

divergence divergence

$\mu$
$-2 -1 0 1 2$

convergence de $(\mu^{k})$
( $\mu^{k} \rightarrow 0$ si $\vert\mu\vert < 1$, $\mu^{k} \rightarrow 1$ si $\mu = 1$)

**Figure 3** – Position des valeurs propres et convergence de $(A^{k})$ pour $A$ diagonalisable sur $\mathbb{R}$ : la
borne $-1$ est exclue (oscillation $\pm1$), la borne $+1$ est incluse (suite constante). C'est le seul intervalle
semi-ouvert du sujet — un point à ne pas confondre.

**Commentaire du correcteur.** La difficulté est de faire les deux sens, clairement séparés, et de
ne pas oublier que la borne $1$ est incluse alors que $-1$ ne l'est pas : c'est précisément ce qui distingue
$] - 1,1]$ de $] - 1,1[$ et ce que la question teste. L'autre exigence est le transfert de convergence :
on n'a pas le droit d'écrire « $A^{k}$ converge donc $D^{k}$ converge » sans invoquer le résultat admis en
préambule de la partie — la limite d'un produit de suites de matrices n'est pas au programme sous
forme générale, c'est pour cela que l'énoncé le fournit. Enfin, il faut signaler que le spectre complexe
est ici réel, sans quoi l'inclusion $Sp(A) \subset] - 1,1]$ n'aurait pas de sens.

**Question 15**

**Stratégie.** $A$ est symétrique réelle : le théorème spectral donne la diagonalisabilité sans calcul.
Pour les valeurs propres, on remarque que $2A = J - I_{3}$ où $J$ est la matrice dont tous les coefficients
valent $1$, dont le spectre est immédiat. On conclut par la question 14.

**Rédaction.** Diagonalisabilité. La matrice $A = \frac{1}{2} \left(\left(011 101 110\right)\right)$ est symétrique réelle ( $A^{T} = A$).

D'après le théorème spectral, elle est diagonalisable sur $\mathbb{R}$ (et même par une matrice orthogonale).
Spectre. Notons $J \in \mathcal{M}_{3}(\mathbb{R})$ la matrice dont tous les coefficients valent $1$, de sorte que $2A = J-I_{3}$.
sPporoiostpo $A$ rnes $x$. $w$ P $=$ a $=$ r$-$ a $\bigl(_{\frac{1}{2}}$ i $1$ l $x$ le.uL $1$ r'sh,y $1$ sp $\bigr)i^{T}$ e $x$ r.pO $=$ lann $(x$ a $H_{1}J,x=w_{2},=\{xx_{3}3)^{T}w+$,v $x$ déroi $+$ nfice $x2xA_{1}=w+0=x\}_{2}$, $3+$ d $w$ e $x-d_{3}$ i $w$ m $=$ e $=0$ n,si $2$ ao $w$ lno,r $2$ ss,o $J$ iet $x$ st $A=$ d $w$ o $0$ n $=$ cd $w$ oconnc:t $1$ e $2$ n $A$ eus $x$ td $=$ vaanl$-$ seu $x$ ler,

$1 2 3$
sous-espace propre associé à $-\frac{1}{2}$. Comme $dimH = 2$ et que le sous-espace propre associé à $1$ contient

$w \in/ H$, on a $\Bigl\{ \Bigr\}$
$\mathcal{M}_{3,1}(\mathbb{R}) = \mathbb{R}w \oplus H, Sp(A) = 1,-\frac{1}{2} .$

(Ces deux sous-espaces propres, de dimensions $1$ et $2$, engendrent bien tout l'espace, ce qui redémontre au passage la diagonalisabilité.)
Convergence. On a $1 \in] - 1,1]$ et $-\frac{1}{2} \in] - 1,1]$, donc $Sp(A) \subset] - 1,1]$. La matrice $A$ étant
diagonalisable sur $\mathbb{R}$, la question 14 s'applique :

$A$ est diagonalisable sur $\mathbb{R}$ et $(A^{k})_{k\in\mathbb{N}}$ converge.

$\square$
s **R** p **e** e **m** ctr **a** a **r** u **q** x **u** a **e** s**.** soOcniéspeàu $1$ t emtê$-m_{\frac{1}{2}}$ e,iddoenntcifi $Ae_{k}$ r $\rightarrow$ la $p$ lim $=$ i $t_{\frac{1}{3}}$ e $J$:. $A^{k} = p + \bigl( - \frac{1}{2}\bigr)^{k}q$ où $p$ et $q$ sont les projecteurs

**C** $\chi$ **o** $($ **m** $X$ **m**$)$ **e** $=$ **nt** $(X$ **air**$-$ **e** $1$ **d**$)\bigl($ **u** $X$ **c** $+$ **o** $r_{\frac{1}{2}}$ **r** $\bigr)e_{2}$ **c**, **t** o **e** u **ur** l**.**'astDuecuex $2A$ vo $=$ ies $J$ s$-$'off $I$ re.nLta:selecocnadlecuelstdbuiepnoplylnuôsmraepicdaeraecttéérviistteiqluees
$A 3$
erreurs de développement de déterminant $3 \times 3$. Dans les deux cas, la diagonalisabilité doit être
justifiée par le théorème spectral (le polynôme caractéristique a une racine double : sans argument
supplémentaire, on ne peut pas conclure à partir de lui seul, il faudrait calculer la dimension du
sous-espace propre). Attention enfin à ne pas oublier de conclure sur la convergence en citant la
question 14 et en vérifiant l'inclusion du spectre — c'est la moitié de la question.

**Question 16**

**Stratégie.** Pour montrer que deux matrices sont semblables, le plus sûr est d'exhiber une matrice
de passage. On lit $T$ comme la matrice d'un endomorphisme dans une base $(u,v,w)$ : ses colonnes
imposent $Au = u$, $Av = -v$ et $Aw = v - w$. On résout ces trois systèmes, on vérifie que la famille
obtenue est une base, et $P$ est construite. Pour la convergence, on se ramène à $T^{k}$, dont le bloc
triangulaire fait apparaître un terme en $k$.

**Rédaction.** Similitude. Cherchons trois vecteurs $u,v,w$ de $\mathcal{M}_{3,1}(\mathbb{R})$ tels que

$Au = u, Av = -v, Aw = v - w,$

ce qui traduit colonne par colonne l'égalité recherchée. Pour $x = (x_{1},x_{2},x_{3})^{T}$ on a $Ax = (x_{2}, x_{3}, x_{1}+$
$x_{2} - x_{3})^{T}$.

$\bullet Au = u$ équivaut à $u_{2} = u_{1}$, $u_{3} = u_{2}$ et $u_{1} + u_{2} - u_{3} = u_{3}$ ; les deux premières donnent
$u_{1} = u_{2} = u_{3}$ et la troisième est alors automatiquement vérifiée. On prend $u = (1,1,1)^{T}$.

$\bullet Av = -v$ équivaut à $v_{2} = -v_{1}$, $v_{3} = -v_{2}$ et $v_{1} + v_{2} - v_{3} = -v_{3}$ ; les deux premières donnent
$v = (1,-1,1)^{T}v_{1}$ et la troisième est alors vérifiée. On prend $v = (1,-1,1)^{T}$.
$\bullet Aw = v -w$ s'écrit $(A+I_{3})w = v$, c'est-à-dire $(w_{1} +w_{2}, w_{2} +w_{3}, w_{1} +w_{2})^{T} = (1,-1,1)^{T}$. Le
système se réduit à $w_{1}+w_{2} = 1$ et $w_{2}+w_{3} = -1$ (la troisième équation est identique à la première);
en prenant $w_{2} =\left(0$ on obtient $\right)w = (1,0,-1)^{T}$.

$1 1 1$
Posons $P = \left(11 -11 -01\right)$, dont les colonnes sont $u,v,w$. Son déterminant vaut

$detP = 1\bigl((-1)(-1) - 0 \cdot 1\bigr) - 1\bigl(1 \cdot (-1) - 0 \cdot 1\bigr) + 1\bigl(1 \cdot 1 - (-1) \cdot 1\bigr) = 1 + 1 + 2 = 4 /= 0,$

donc $P$ est inversible. Par construction des colonnes,

$AP = \left(\left(111 --111 -201\right)\right) = PT,$

ce que l'on vérifie directement (les colonnes de $AP$ sont $Au = u$, $Av = -v$, $Aw = v - w$ ; celles de
$PT$ sont $u$, $-v$, $v - w$). D'où $A = PTP^{-1}$ :

$A$ et $T$ sont semblables, via $P = \left(\left(111 -111 -101\right)\right).$

Convergence. Écrivons le bloc $2 \times 2$ inférieur de $T$ sous la forme $N = \bigl(-01 -11\bigr) = -I_{2} + F$

avec $F = \bigl(00 10\bigr)$. Comme $F^{2} = 0$ et que $-I_{2}$ commute avec $F$, la formule du binôme donne

$N^{k} = (-1)^{k}I_{2} + k(-1)^{k-1}F$, donc

$T^{k} = \left(\left(010 (-001)^{k} (-(-1)01^{k})_{k}^{-1}k\right)\right).$

Le coefficient en position $(2,3)$ vaut $(-1)^{k-1}k$, dont la valeur absolue tend vers $+\infty$ : la suite $(T^{k})$
diverge. Si $(A^{k})$ convergeait, alors, par le résultat admis appliqué avec les matrices fixes $P^{-1}$ et $P$,
la suite $(P^{-1}A^{k}P)_{k} = (T^{k})_{k}$ convergerait aussi — contradiction. Donc

la suite $(A^{k})_{k\in\mathbb{N}}$ diverge.

$\square$

**Remarque.** La question 14 ne s'a $\left($ pp $1$ liq $1$ ue $0$ p $\right)$ as ici : $A$ n'est pas diagonalisable. En effet $\chi_{A} = (X -$

$1)(X + 1)^{2}$ tandis que $A + I_{3} = \left(01 11 10\right)$ est de rang $2$ (ses première et troisième lignes sont

égales), donc le sous-espace propre associé à $-1$ est de dimension $1 < 2$. C'est bien pour cela que
l'énoncé passe par $T$.

**Commentaire du correcteur.** La tentation est de conclure à la similitude par « même polynôme
caractéristique » : c'est faux en général (deux m $\bigl($ a $1$ tric $1$ e $\bigr)$ s peuvent partager leur polynôme caractéris-

tique sans être semblables, par exemple $I_{2}$ et ). La seule preuve accessible en TSI est la
$0 1$
construction explicite de $P$, colonne par colonne, à partir de la lecture de $T$ ; il faut alors impérativement vérifier que $detP /= 0$. Pour la seconde partie, l'erreur serait d'appliquer la question 14 : son
hypothèse (diagonalisabilité) est en défaut. Le bon raisonnement est par contraposée, via le transfert
de convergence par $P$, et le calcul de $T^{k}$ doit être mené proprement — c'est le terme linéaire en $k$,
invisible sur le spectre, qui fait diverger la suite.
## Partie C — Interpolation polynômiale et moindres carrés

**Question 17**

**Stratégie.** Lecture directe du produit : si $k /= i$, l'un des facteurs s'annule; si $k = i$, tous les
facteurs valent $1$.

**Rédaction.** Les $x_{j}$ étant deux à deux distincts, les dénominateurs $x_{i} - x_{j}$ ( $j /= i$) sont non nuls
et $L_{i}$ est bien défini; c'est un polynôme de degré $n$, donc $L_{i} \in \mathbb{R}_{n}[X]$.

Soit $(i,k) \in \left[0,n\right]^{2}$. Si $k /= i$, alors $k$ figure parmi les indices $j$ du produit, et le facteur correspondant vaut $\frac{x_{k} - x_{k}}{x_{i} - x_{k}} = 0$ : le produit est nul. Si $k = i$, chaque facteur vaut $\frac{x_{i} - x_{j}}{x_{i} - x_{j}} = 1$, donc le

produit vaut $1$. Ainsi $\Bigl\{$
$1$ si $k = i,$
$L_{i}(x_{k}) =$
$0$ sinon.

$\square$

**Commentaire du correcteur.** Question de définition, en trois lignes. Le seul point à ne pas
omettre est la remarque préliminaire : les $x_{j}$ sont deux à deux distincts, donc les dénominateurs
sont non nuls — sans quoi $L_{i}$ n'existe pas. Il est également utile de signaler dès maintenant que
$deg L_{i} = n$, information réutilisée aux questions 19 et 20.

**Question 18**

**Stratégie.** On vérifie les quatre propriétés définissant un produit scalaire. Seul le caractère défini
demande un argument : il repose sur le fait qu'un polynôme de degré $\leq n$ ayant $n + 1$ racines
distinctes est nul.

**Rédaction.** L'application $(P,Q) \mapsto \langle P,Q\rangle = \sum_{k=0}^{n} P(x_{k})Q(x_{k})$ est définie sur $\mathbb{R}_{n}[X] \times \mathbb{R}_{n}[X]$ et
à valeurs réelles.
Bilinéarité. Pour $P,P^{\prime},Q \in \mathbb{R}_{n}[X]$ et $\lambda \in \mathbb{R}$, $(\lambda P + P^{\prime})(x_{k}) = \lambda P(x_{k}) + P^{\prime}(x_{k})$, donc $\langle\lambda P +$
$P^{\prime},Q\rangle = \lambda\langle P,Q\rangle + \langle P^{\prime},Q\rangle$ par linéarité de la somme; l'application est donc linéaire à gauche, et à
droite par symétrie.
Symétrie. Évidente puisque $P(x_{k})Q(x_{k}) = Q(x_{k})P(x_{k})$.
Positivité. $\langle P,P\rangle = \sum_{k=0}^{n} P(x_{k})^{2} \geq 0$ comme somme de carrés.

chaqCuaeratcertèmree desétfinnui.l,Sduopnpcos $P$ o $($ n $x$ s $\langle)P=,P0\rangle$ p $=$ ou $0$ r.tUounte $k$ so $\in$ m $\left[$ m $0$ e$,n$ d $\right]$ e. cLaerrpéoslydneôrméeels $P$ esatdnmuellteasiinesit $n$ se $+$ ul $1$ emraecnintessi
$k$
deux à deux distinctes; comme $deg P \leq n$, ceci impose $P = 0$ (un polynôme non nul de degré $\leq n$
a au plus $n$ racines).
Les quatre propriétés étant vérifiées,

$\langle\cdot,\cdot\rangle$ est un produit scalaire sur $\mathbb{R}_{n}[X].$

$\square$

**Commentaire du correcteur.** Le cœur de la question est le caractère défini, et c'est là que
l'hypothèse « $deg \leq n$ » est indispensable : sur $\mathbb{R}[X]$ tout entier, l'application ne serait pas un
produit scalaire, puisque $\prod_{k=0}^{n}(X - x_{k})$ serait de « norme » nulle sans être nul. Une copie qui ne
fait pas apparaître cet argument de degré n'a pas répondu à la question. Il faut aussi utiliser que les
$x_{k}$ sont deux à deux distincts pour compter $n + 1$ racines distinctes.

**Question 19**

**Stratégie.** Le calcul de $\langle L_{i},L_{j}\rangle$ est immédiat avec la question 17 : dans la somme sur $k$, un seul
terme peut être non nul. On conclut par le cardinal : une famille orthonormée est libre, et $n + 1$
vecteurs libres dans un espace de dimension $n + 1$ forment une base.

**R** si **é** $k$ **d** $=$ **ac** $i$ **ti** e **o** t **n** $k$**.** $=$ S $j$ oiseimntu $i$ lt$,$ a $j$ n $\in$ ém $\left[0$ e$,$ n $n$ t. $\right]$.DDon'acprès la question 17, $L_{i}(x_{k})L_{j}(x_{k})$ est nul sauf éventuellement

$\langle L_{i},L_{j}\rangle = \sum_{k=0}^{n}L_{i}(x_{k})L_{j}(x_{k}) = \Bigl\{10$ ssiin $i$ o $=$ n, $j,$

(le terme non nul est $L_{i}(x_{i})L_{i}(x_{i}) = 1$ lorsque $i = j$). La famille $(L_{0},...,L_{n})$ est donc orthonormée
pour $\langle\cdot,\cdot\rangle$.

Une famille orthonormée est constituée de vecteurs non nuls (de norme $1$) et orthogonaux deux à
deux, donc elle est libre. Elle compte $n+1$ éléments, tous dans $\mathbb{R}_{n}[X]$ (question 17), et $dim\mathbb{R}_{n}[X] =$
$n + 1$. Une famille libre de cardinal égal à la dimension est une base :

$(L_{0},...,L_{n})$ est une base orthonormée de $\bigl(\mathbb{R}_{n}[X],\langle\cdot,\cdot\rangle\bigr).$

$\square$

**Commentaire du correcteur.** Question courte et très rentable, à condition de ne pas escamoter
l'argument de cardinal : « orthonormée » donne « libre », il faut encore la dimension pour obtenir
« base ». Une justification fréquente mais insuffisante consiste à dire que la famille est génératrice
« parce qu'elle est orthonormée » — c'est faux en général. Notons que c'est cette question qui
rend la partie C si agréable : on dispose d'une base orthonormée explicite, sans aucun procédé de
Gram-Schmidt à mener.

**Question 20**

**Stratégie.** Le premier point est un calcul direct utilisant la question 17. Le second est la décomposition d'un vecteur dans une base orthonormée, formule du cours.

**R** so **é** n **d** t **a** n **c** u **t** ls **io** s **n** a**.** uf cSeoliueindt' $P$ ind $\in$ ic $\mathbb{R}e_{n}k[X=]i$ e:t $i \in \left[0,n\right]$. D'après la question 17, tous les termes de la somme

$\langle L_{i},P\rangle = \sum_{k=0}^{n}L_{i}(x_{k})P(x_{k}) = L_{i}(x_{i})P(x_{i}) = P(x_{i}).$

D'après la question 19, $(L_{0},...,L_{n})$ est une base orthonormée de $\mathbb{R}_{n}[X]$; la formule de décomposition
dans une base orthonormée donne

$P = \sum_{i=0}^{n}\langle L_{i},P\rangle L_{i},$ c'est-à-dire $P = \sum_{i=0}^{n}P(x_{i})L_{i}.$

$\square$

1c **R** e7 **e**)q **m**:uic **a**' **r** pe **q** rsét **u** cl **e** èe**.** dpeE.onClypenaôframtiitceusileniretterra $P$ p $u^{f}$ oxl $=$ aqtue $\sum_{i=0}^{n}$ uesrtdioen $ff$ s $(x$ 2 $a^{i}$ 1u$)L$ xe $t^{i}$ pv2oé3irn.ifitse $xP_{0}^{f},(.x.^{k}.),x=_{n}$, $f$ e $($ t $x^{k}$ c$)$'epstouler tsoeuultd $k$ a $\in$ ns $\left[0\mathbb{R},_{n}n[\right]X$ ($]$ qude'asptiroèns

**Commentaire du correcteur.** L'égalité $\langle L_{i},P\rangle = P(x_{i})$ est le mécanisme central de la partie :
elle dit que, pour ce produit scalaire, « projeter sur $L_{i}$ » et « évaluer en $x_{i}$ » sont la même opération.
La faute serait d'utiliser la formule de décomposition en base orthogonale (avec $\Vert L_{i}\Vert^{2}$ au dénominateur) sans avoir remarqué que la base est orthonormée : ici $\Vert L_{i}\Vert = 1$, donc le dénominateur vaut
$1$, mais l'écrire montre qu'on a compris.

**Question 21**

**Stratégie.** L'indication de l'énoncé — calculer $\langle P_{f}-Q,P_{f}-Q\rangle$ — dit tout : la quantité à minimiser
est le carré de la norme de $P_{f} - Q$ pour le produit scalaire de la question 18. Minimiser sur $Q \in$
$\mathbb{R}_{m}[X]$, sous-espace de dimension finie, c'est projeter orthogonalement $P_{f}$ sur $\mathbb{R}_{m}[X]$; le théorème
de meilleure approximation fournit à la fois l'existence et l'unicité.

**R** $m$ **é** $+$ **da** $1$. **ct** S **i** o **o** i **n** t**.** $Q \in$ Co $\mathbb{R}m_{m}$ m $[X$ e$]m$. D' $\leq$ ap $n$ rè,s $\mathbb{R}$ l $a^{m}$ r $[X$ em$]$ aersqtueundesolausq-uesepstaicoen v2e0c,t $P$ o $r_{f}$ i $($ e $xl_{i}$ d$)$ e $=\mathbb{R}f^{n}([xX_{i})]$,pdouerdtiomuetn $i$ si $\in$ on $\left[0$ fi$,$ n $n$ i $\right]$ e,

donc
$\langle P_{f} - Q, P_{f} - Q\rangle = \sum_{i=0}^{n}\bigl(P_{f}(x_{i}) - Q(x_{i})\bigr)^{2} = \sum_{i=0}^{n}\bigl(f(x_{i}) - Q(x_{i})\bigr)^{2} = \Vert P_{f} - Q\Vert^{2},$

où $\Vert \cdot \Vert$ est la norme associée au produit scalaire de la question 18. Minimiser $\sum_{i=0}^{n}(f(x_{i}) - Q(x_{i}))^{2}$
sur $Q \in \mathbb{R}_{m}[X]$ revient donc à minimiser $\Vert P_{f} -Q\Vert$ sur $Q \in \mathbb{R}_{m}[X]$ (la fonction $t \mapsto t^{2}$ est strictement
croissante sur $\mathbb{R}^{+}$, donc les deux problèmes ont les mêmes solutions).

D'après le cours, le projeté orthogonal $R = p_{\mathbb{R}m[X]}(P_{f})$ de $P_{f}$ sur le sous-espace de dimension finie
$\mathbb{R}_{m}[X]$ existe, appartient à $\mathbb{R}_{m}[X]$, et est l'unique élément de $\mathbb{R}_{m}[X]$ réalisant $min_{Q\in\mathbb{R}m[X]} \Vert P_{f} -Q\Vert$.
Par conséquent :

$\exists!R \in \mathbb{R}_{m}[X], \sum_{i=0}^{n}\bigl(f(x_{i}) - R(x_{i})\bigr)^{2} =_{Q\in}m_{\mathbb{R}m}in_{[X]}\Bigl(\sum_{i=0}^{n}\bigl(f(x_{i}) - Q(x_{i})\bigr)^{2}\Bigr), R = p_{\mathbb{R}m[X]}(P_{f}).$

$\square$

**Remarque.** Concrètement, en notant $(\Pi_{0},...,\Pi_{m})$ une base orthonormée de $\mathbb{R}_{m}[X]$ pour ce produit
scalaire, $R = \sum_{j=0}^{m}\langle\Pi_{j},P_{f}\rangle\Pi_{j}$. C'est exactement la régression polynomiale de degré $m$ sur les données
$(x_{i},f(x_{i}))_{0\leq i\leq n}$ ; le cas $m = 1$ sera repris à la partie D.

**Commentaire du correcteur.** Toute la question consiste à reconnaître un carré de norme là
où l'énoncé écrit une somme de carrés d'écarts — c'est le geste que le sujet répète de partie en
partie. Deux justifications sont exigibles et souvent oubliées : que $\mathbb{R}_{m}[X] \subset \mathbb{R}_{n}[X]$ (d'où l'hypothèse
$m \leq n$, sans laquelle la question n'aurait pas de sens), et que $P_{f}$ interpole $f$ aux nœuds, ce qui
autorise à remplacer $f(x_{i})$ par $P_{f}(x_{i})$. L'unicité, enfin, n'est pas une évidence à concéder : elle vient
du théorème de projection, pas d'un argument de convexité qui serait hors programme.

**Question 22**

**Stratégie.** Récurrence sur $n$, comme le demande l'énoncé. L'initialisation est le théorème de Rolle.
L'hérédité consiste à appliquer Rolle sur chacun des intervalles délimités par les zéros consécutifs, ce
qui produit une fonction $g^{\prime}$ ayant un zéro de moins, puis à lui appliquer l'hypothèse de récurrence.

**Rédaction.** Pour $n \in \mathbb{N}$, notons $H_{n}$ la propriété : « pour toute fonction $g \in \mathcal{C}^{n+1}([a,b],\mathbb{R})$ possédant au moins $n + 2$ zéros deux à deux distincts dans $[a,b]$, la fonction $g^{(n+1)}$ possède au moins un
zéro dans $[a,b]$ ».
Initialisation ( $n = 0$). Soit $g \in \mathcal{C}^{1}([a,b],\mathbb{R})$ ayant deux zéros distincts $c < d$ dans $[a,b]$. La
fonction $g$ est continue sur $[c,d]$, dérivable sur $]c,d[$ et $g(c) = g(d) = 0$ : le théorème de Rolle fournit
$\xi \in]c,d[\subset [a,b]$ tel que $g^{\prime}(\xi) = 0$. Donc $H_{0}$ est vraie.
deuxHédriésdtiintéc.tsS,oqitue $n$ l $\in$'on $\mathbb{N}$ otredloqnunee $H$: $nc_{0}$ s $<$ oit $c_{1}$ vr $<$ aie $\cdot$. $\cdot\cdot$ S $<$ oit $c_{n}g_{+}\in_{2}$, $\mathcal{C}t^{n}o^{+}$ u $s^{2}($ d $[a$ a$,$ n $b$ s$],[\mathbb{R}a,)b$ p$]$.oPssoéudracnhta $n$ qu $+$ e $3j$ z $\in$ ér $\left[$ o $0$ s$,n$ de $+$ ux $1\right]$ à,

la fonction $g$ est continue sur $[c_{j},c_{j+1}]$, dérivable sur $]c_{j},c_{j+1}[$ et $g(c_{j}) = g(c_{j+1}) = 0$ : le théorème de

Rolle fournit $d_{j} \in]c_{j},c_{j+1}[$ tel que $g^{\prime}(d_{j}) = 0$. Les intervalles $]c_{j},c_{j+1}[$ étant deux à deux disjoints,
les réels $d_{0},...,d_{n+1}$ sont deux à deux distincts : $g^{\prime}$ possède au moins $n + 2$ zéros deux à deux
distincts dans $[a,b]$. Comme $g^{\prime} \in \mathcal{C}^{n+1}([a,b],\mathbb{R})$, l'hypothèse $H_{n}$ appliquée à $g^{\prime}$ donne un zéro de
$(g^{\prime})^{(n+1)} = g^{(n+2)}$ dans $[a,b]$. Donc $H_{n+1}$ est vraie.
Conclusion. Par récurrence, $H_{n}$ est vraie pour tout $n \in \mathbb{N}$ :

$g \in \mathcal{C}^{n+1}([a,b],\mathbb{R})$ avec $n + 2$ zéros distincts $=\Rightarrow g^{(n+1)}$ s'annule dans $[a,b].$

$\square$

$d0 d_{2}$

$t$
$c_{0} c_{1} c_{2} c_{3}$
$g$

$d_{1}$

**Figure 4** – Le mécanisme de la question 22 : entre deux zéros consécutifs de $g$ (points noirs), le
théorème de Rolle place un zéro de $g^{\prime}$ (points rouges, tangentes horizontales). Quatre zéros de $g$
donnent trois zéros de $g^{\prime}$ : chaque dérivation coûte un zéro.

**Commentaire du correcteur.** Trois exigences. (i) La récurrence doit porter sur une propriété
quantifiée sur toutes les fonctions $g$ : si l'on fixe $g$ au départ, l'hérédité ne peut pas s'appliquer à
$g^{\prime}$. (ii) Il faut vérifier les hypothèses de Rolle à chaque emploi — continuité sur le segment fermé,
dérivabilité sur l'ouvert, égalité des valeurs aux bornes — et ordonner les zéros, faute de quoi on
ne peut pas parler d'intervalles consécutifs. (iii) La distinction des $d_{j}$ obtenus doit être justifiée
(intervalles disjoints) : c'est elle qui garantit qu'on a bien $n + 2$ zéros et non moins. Enfin, la
régularité $g^{\prime} \in \mathcal{C}^{n+1}$ mérite d'être signalée, sinon l'hypothèse de récurrence ne s'applique pas.

**Question 23**

**Stratégie.** Le polynôme $W$ est construit pour s'annuler aux $n+1$ nœuds (par interpolation) et en
$x$ (par le choix de $K$) : cela fait $n + 2$ zéros. La question 22 donne alors un zéro de $W^{(n+1)}$, et l'on
$(n+1)$
calcule cette dérivée en remarquant que $P_{f} = 0$ et que $\prod(t - x_{i})$ est unitaire de degré $n + 1$.

**Rédaction.** Les $n+2$ zéros. Le réel $K$ est bien défini car $x /= x_{i}$ pour tout $i$, donc $\prod_{i=0}^{n}(x-x_{i}) /= 0$.
La fonction $W : t \mapsto f(t) - P_{f}(t) - K \prod_{i=0}^{n}(t - x_{i})$ est de classe $\mathcal{C}^{n+1}$ sur $[a,b]$ (somme de $f \in \mathcal{C}^{n+1}$
et de fonctions polynomiales).
le faPcoteuurr $k$ n $\in$ ul $\left[x0,n-\right]$ : $xP,_{f}$ d $(xo_{k}$ n$)$ c $=Wf((xx_{k}))=$ (r $0$ e.mPaarqruaeilldeeurlas,qpuaerstdioéfinn2it0i)onetdlee p $K$ ro, duit $\prod_{i}(x_{k} -x_{i})$ contient
$k k k$
$W(x) = f(x) - P_{f}(x) - K \prod_{i=0}^{n}(x - x_{i}) = f(x) - P_{f}(x) - \bigl(f(x) - P_{f}(x)\bigr) = 0.$

Comme $x /= x_{k}$ pour tout $k$ et que les $x_{k}$ sont deux à deux distincts, les réels $x_{0},...,x_{n},x$ sont $n+2$
points deux à deux distincts de $[a,b]$ (les $x_{i}$ sont dans $]a,b[$ et $x \in [a,b]$) en lesquels $W$ s'annule. $\square$

Existence de $\xi_{x}$. La question 22 appliquée à $g = W$ (de classe $\mathcal{C}^{n+1}$ sur $[a,b]$, avec $n + 2$ zéros
distincts) fournit $\xi_{x} \in [a,b]$ tel que $W^{(n+1)}(\xi_{x}) = 0$. Or :
$(n+1)$
— $P_{f} \in \mathbb{R}_{n}[X]$ (combinaison des $L_{i}$, tous de degré $n$), donc $P_{f} = 0$;
— $t \mapsto \prod_{i=0}^{n}(t-x_{i})$ est une fonction polynomiale unitaire de degré $n+1$, donc sa dérivée $(n+1)$-ième
est la constante $(n + 1)!$.

$(n+1) (n+1) (n+1)$
Ainsi $W (t) = f (t) - K (n + 1)!$ pour tout $t$, et l'annulation en $\xi_{x}$ donne $K = \frac{f (\xi_{x})}{(n + 1)!}$.

En reportant dans la définition de $K$ :

$\prod^{n}(x - x_{i})$

$f(x) - P_{f}(x) = \frac{i=0}{(n + 1)!} f^{(n+1)}(\xi_{x}).$

$\square$

$f(x) - P_{f}(x)$

$f$
$t$
$x_{0} x_{1} x_{2} P_{f}$

**Figure 5** – Interpolation de Lagrange : $P_{f}$ coïncide avec $f$ aux nœuds $x_{0},...,x_{n}$ et s'en écarte
entre les nœuds. La question 23 contrôle cet écart par le produit $\prod(x-x_{i})$, qui s'annule aux nœuds,
multiplié par la dérivée $(n + 1)$-ième de $f$.

**Commentaire du correcteur.** C'est la question la plus technique de la partie C, et elle se joue
sur des détails de rédaction. (i) Justifier que $K$ existe (le produit au dénominateur est non nul)
avant de l'utiliser. (ii) Compter correctement les zéros : $n + 1$ nœuds plus le point $x$, et vérifier que
$x$ est distinct des nœuds — c'est l'hypothèse de l'énoncé, il faut la citer. (iii) Le calcul de $W^{(n+1)}$
$(n+1)$
est le point où l'on gagne ou perd la question : $P_{f} = 0$ parce que $deg P_{f} \leq n$, et la dérivée
$($ p $n$ ou $+$ r $1n)$-i $=$ èm $0$ e(du'nunsepuollynnœôumde),ulnaitfaoirrme udleedreegdroén $n$ ne $+f1(x$ va$)$ u$-$ t $(fn(x+_{0})1)=!$ — $(x$ p$-$ as $x(_{0}n)f+_{\prime}(1\xi\right)$,,pca'ess $n$ t-$!$ à.-Udnirecol'nétgraôllieté:

des accroissements finis.
## Partie D — Régression linéaire et moindres carrés

**I — Le cas particulier de la dimension 2**

**Question 24**

**Stratégie.** On commence par identifier $E(a,b)$ à un carré de norme : c'est la réécriture matricielle
dvmeeicmntioamrniudemléed.seaLn'desinmasueemncusbinolencadfilécncurileit.dpeLaedrét $A$ rhi $\bigl($ v $é^{a b}$ éo $\bigr)$ ersèq,mueaetnsddaen $(a$ sm$,$ ae $b$ vi$)$ lolpeiruarràceoduaisprctpur $\mathbb{R}$ to $e^{2}$ xriemlsatacteoixomancptadecominteénn.et a $C$ l $o$ o $l$ r $($ s $A$ l$)$',exsoisutse-necsepadcue

**Rédaction.** Notons $C_{1} = (1,...,1)^{T}$ et $C_{2} = (x_{1},...,x_{n})^{T}$ les deux colonnes de $A$. Pour $(a,b) \in$
$\mathbb{R}^{2}$, la $i$-ième composante de $A\bigl(_{b}^{a}\bigr) - Y$ vaut $a + bx_{i} - y_{i}$, donc

$\Vert A\bigl(ab\bigr) - Y \Vert_{2}^{2} = \sum_{i=1}^{n}\bigl(a + bx_{i} - y_{i}\bigr)^{2} = \sum_{i=1}^{n}\bigl(y_{i} - a - bx_{i}\bigr)^{2} = E(a,b).$

Par ailleurs $A\bigl(_{b}^{a}\bigr) = aC_{1} + bC_{2}$, donc

$\Bigl\{A\bigl(ab\bigr) : (a,b) \in \mathbb{R}^{2}\Bigr\} = Vect(C_{1},C_{2}) = Col(A),$

sous-espace vectoriel de $\mathcal{M}_{n,1}(\mathbb{R})$, de dimension finie. D'après le cours, la distance de $Y$ à $Col(A)$
est atteinte : il existe un unique $z_{0} = p_{Col(A)}(Y ) \in Col(A)$ tel que

$\Vert z_{0} - Y \Vert_{2} = min \Vert z - Y \Vert_{2}.$
$z\in Col(A)$

Comme $z_{0} \in Col(A)$, il existe $(a_{0},b_{0}) \in \mathbb{R}^{2} \bigl(a_{a}$ v $\bigr)$ ec $A\bigl(_{b0}^{a0}\bigr) = z_{0}$. Pour tout $(a,b) \in \mathbb{R}^{2}$, le vecteur $A\bigl(_{b}^{a}\bigr)_{2}$
appartient à $Col(A)$, donc $\Vert z_{0} - Y \Vert_{2} \leq \Vert A b - Y \Vert_{2}$, d'où en élevant au carré (la fonction $t \mapsto t$
est croissante sur $\mathbb{R}^{+}$) :
$E(a_{0},b_{0}) = \Vert z_{0} - Y \Vert_{2}^{2} \leq E(a,b).$

Ainsi $E$ admet un minimum sur $\mathbb{R}^{2}$, atteint en $(a_{0},b_{0})$, et

$m =_{(a}m_{,b)}i_{\in}n_{\mathbb{R}^{2}} E(a,b) =_{(a}m_{,b)}i_{\in}n_{\mathbb{R}^{2}} \Vert A\bigl(ab\bigr) - Y \Vert_{2}^{2} = \Vert Y - p_{Col(A)}(Y )\Vert_{2}^{2}.$

$\square$

**Commentaire du correcteur.** La difficulté cachée est l'existence du minimum : $\mathbb{R}^{2}$ n'est pas une
partie fermée bornée, on ne peut donc pas invoquer directement le théorème « une fonction continue
sur un fermé borné atteint ses bornes ». Deux voies correctes existent : la voie géométrique ci-dessus
(projection orthogonale sur $Col(A)$), qui est la plus courte et celle que le sujet suggère par sa notation
sdmeeartdarémicclieaenlrleeerr;àaovuuoniurdntiersoqvuuoveiéefeuarnnmamléyibtnioqimruneuém.oCù:elu'qonnuipmonieonntvtarcuertitqiruqieeune $E$,ne $($'n $a$ e$,$ sr $b$ te$)$ vp $\rightarrow$ aansc $+$ nhée $\infty$ c,ecsq'seuasaitrneddm'a $\Vert$ enn $($ n $a$ tu$,$ ul $b$ en$)$ r $\Vert$ ele $\rightarrow$ xtgrr $+$ eam $\infty$ duiemnpt,oueettr

la question 26 n'aurait plus de sens. Attention aussi à la mise au carré : l'énoncé demande $\Vert \cdot \Vert_{2}^{2}$ et
non $\Vert \cdot \Vert_{2}$.

**Question 25**

**Stratégie.** Calcul direct de $A^{T}A$ (matrice $2 \times 2$), puis déterminant. La stricte positivité est exactement le cas de non-égalité dans l'inégalité de Cauchy-Schwarz appliquée aux vecteurs $(x_{1},...,x_{n})$
et $(1,...,1)$ — d'où l'hypothèse de non-colinéarité de l'énoncé.

**Rédaction.** On calcule

$A_{T}A = \bigl(x1 x1 \cdot\cdot\cdot\cdot\cdot\cdot x1 \bigr)\left(\left(11$.. $xx$.. $2^{1}\right)\right) = \Bigl( n \sum_{k=1}^{n} xk_{2}\Bigr),$

$1 2 n \left(1$. $x$. $\right) \sum_{k=1}^{n} xk \sum_{k=1}^{n} x_{k}$

$n$

d'où
$det\bigl(A^{T}A\bigr) = n\Bigl(\sum_{k=1}^{2}^{n}x_{k}\Bigr) - \Bigl(\sum_{k=1}^{n}x_{k}\Bigr)^{2} .$

Munissons $\mathbb{R}^{n}$ (identifié à $\mathcal{M}_{n,1}(\mathbb{R})$) de son produit scalaire canonique et posons $X = (x_{1},...,x_{n})$
et $U = (1,...,1)$. L'inégalité de Cauchy-Schwarz donne

$\langle X,U\rangle^{2} \leq \Vert X\Vert_{2}^{2} \Vert U\Vert_{2}^{2},$ c'est-à-dire $\Bigl(\sum_{k=1}^{n}x_{k}\Bigr)^{2} \leq \Bigl(\sum_{k=1}^{2}^{n}x_{k}\Bigr) \cdot n,$

avec égalité si et seulement si la famille $(X,U)$ est liée. Or l'énoncé suppose que $(x_{1},...,x_{n})$ n'est pas
colinéaire à $(1,...,1)$; comme $U /= 0$, la famille $(X,U)$ n'est donc pas liée et l'inégalité est stricte :

$\Bigl(\sum_{k=1}^{n}x_{k}\Bigr)^{2} < n\sum_{k=1}^{2}^{n}x_{k},$ soit $det\bigl(A^{T}A\bigr) > 0.$

$\square$

**Commentaire du correcteur.** Le calcul de $A^{T}A$ ne pose pas de difficulté; la question se joue sur
le cas d'égalité de Cauchy-Schwarz, qu'il faut énoncer (« égalité si et seulement si la famille est liée
») et confronter précisément à l'hypothèse de l'énoncé. Écrire seulement « d'après Cauchy-Schwarz,
$det \geq 0$ » ne répond pas : c'est la stricte positivité qui est demandée, et c'est elle qui rendra $A^{T}A$
inversible à la question 26. Noter que l'hypothèse « les $x_{i}$ sont deux à deux distincts » suffirait aussi
(dès que $n \geq 2$ et que deux $x_{i}$ diffèrent, $X$ n'est pas proportionnel à $U$), mais l'énoncé donne la
non-colinéarité directement : autant l'utiliser telle quelle.

**Question 26**

**Stratégie.** $E$ est polynomiale en $(a,b)$ donc de classe $\mathcal{C}^{1}$ sur l'ouvert $\mathbb{R}^{2}$ ; on calcule ses deux
dv $A$ i $é_{T}$ ern $A$ ivt $z$ éde $=$ es lp $A$ a $a_{T}$ qr $Y$ tuieesleltseitsondeet2C4o;nracmroemecromnden'aaupîntrèelsaxltafroeqrmmuueemstmiosauntrr2iu5cn,ielol'luuenv $2$ iec $A$ rit $t^{T}$ ée $($ ss $A$ tu $\bigl($ iu $t^{a b}$ n. $\bigr)$ p$-$ oi $Y$ nt$)$.crLi'teiqxuiset,enetcequdeulemsiynsimtèumme

**Rédaction.** Gradient. La fonction $E$ est polynomiale en $(a,b)$, donc de classe $\mathcal{C}^{1}$ sur $\mathbb{R}^{2}$. En
dérivant terme à terme :

$\frac{\partial E}{\partial a}(a,b) = \sum_{i=1}^{n}2\bigl(y_{i} - a - bx_{i}\bigr) \times (-1) = -2\sum_{i=1}^{n}\bigl(y_{i} - a - bx_{i}\bigr),$

$\frac{\partial E}{\partial b}(a,b) = \sum_{i=1}^{n}2\bigl(y_{i} - a - bx_{i}\bigr) \times (-x_{i}) = -2\sum_{i=1}^{n}x_{i}\bigl(y_{i} - a - bx_{i}\bigr).$

Or le vecteur $A^{T}\bigl(A\bigl(_{b}^{a}\bigr) - Y \bigr)$ a pour composantes $\sum_{i=1}^{n}(a + bx_{i} - y_{i})$ et $\sum_{i=1}^{n} x_{i}(a + bx_{i} - y_{i})$. Donc

$\left(\left( \sum_{i=1}^{n}(y_{i} - a - bx_{i}) \right)\right) \bigl( T \bigl(a\bigr) T \bigr)$

$\nabla E(a,b) = -2 = 2 A A - A Y .$
$\left(\sum_{i=1}^{n}x_{i}(y_{i} - a - bx_{i})\right) b$

Point critique. Si $(a_{0},b_{0})$ est un point critique de $E$, alors $\nabla E(a_{0},b_{0}) = 0$, c'est-à-dire, en divisant
par $2$, $\bigl( \bigr)$
$T a_{0} T$
$A A = A Y.$
$b_{0}$

Existence et unicité du minimiseur. D'après la question 25, $det(A^{T}A) > 0$, donc $A^{T}A \in \mathcal{M}_{2}(\mathbb{R})$
est inversible et le système $A^{T}Az = A^{T}Y$ admet une unique solution $z^{\ast} = (A^{T}A)^{-1}A^{T}Y$ . Autrement
dit, $E$ admet au plus un point critique, à savoir $z^{\ast}$.
D'après la question 24, $E$ admet un minimum sur $\mathbb{R}^{2}$, atteint en un certain point $(c,d)$. Comme
$\mathbb{R}^{2}$ est un ouvert et que $E$ est de classe $\mathcal{C}^{1}$, ce minimum local (a fortiori global) est atteint en un point

critique : $\nabla E(c,d) = 0$, donc $(c,d) = z^{\ast}$. Réciproquement, tout point où le minimum est atteint est
un point critique, donc égal à $z^{\ast}$ : le point de minimum est unique. Ainsi

$\exists!(c,d) \in \mathbb{R}^{2}, E(c,d) =_{(a}m_{,b)}i_{\in}n_{\mathbb{R}^{2}} E(a,b), \bigl(dc\bigr) = (A^{T}A)^{-1}A^{T}Y.$

$\square$

$y$
$y =(x_{i}c,y+_{i})dx$

$y_{i} - c - dx_{i}$

$x$

**Figure 6** – La droite des moindres carrés : on minimise la somme des carrés des écarts verticaux
(deonntpoleinctailrlréés)d,eetlanonnordmese deisstta $E$ n $($ c $c$ e$,$ s $d$ à$)$.la droite. Ces écarts sont les composantes du vecteur $Y -A\bigl(_{d}^{c}\bigr)$,

**Commentaire du correcteur.** Le calcul du gradient est facile mais la justification finale l'est
moins, et c'est elle qui est notée. La chaîne logique complète est : (1) le minimum existe (question
24); (2) $\mathbb{R}^{2}$ est ouvert et $E$ est $\mathcal{C}^{1}$, donc tout point de minimum est un point critique (théorème du
cours, dont l'hypothèse « ouvert » doit être citée); (3) l'équation des points critiques est de Cramer
(question 25), donc il y a au plus un point critique. Sauter l'étape (1) — c'est-à-dire conclure « le
point critique est le minimum » — est un raisonnement circulaire classique : sans existence préalable,
ld'a'êntnreuléactriiotne d: uellgeraadnineonntcneelepsroéuqvueatriioenns. Ennorfimn,alleasfodremlae mpaarttriieciDel-lIeI $\nabla$ et $E$ le $=$ ve $2$ c $($ t $Ae^{T}$ ur $Ad\bigl(_{k}^{a b}\bigr)$ d$-$ e $A$ l $a^{T}$ p $Y$ a$)$ rtmieérEit.e

**II — Les moindres carrés : le cas général**

**Question 27**

**Stratégie.** L'identité $\Vert Ax\Vert_{2}^{2} = x^{T}A^{T}Ax$ est le moteur de toute la partie : elle transforme une
hypothèse sur $A^{T}A$ en une information sur $Ax$.

**Rédaction.** Soit $x \in \mathcal{M}_{p,1}(\mathbb{R})$ tel que $A^{T}Ax = 0$. En utilisant $(Ax)^{T} = x^{T}A^{T}$ :

$\Vert Ax\Vert_{2}^{2} = \langle Ax,Ax\rangle = (Ax)^{T}(Ax) = x^{T}\bigl(A^{T}Ax\bigr) = x^{T} \cdot 0 = 0.$

Une norme étant positive, $\Vert Ax\Vert_{2} = 0$.

$A^{T}Ax = 0 =\Rightarrow \Vert Ax\Vert_{2} = 0.$

$\square$

**Commentaire du correcteur.** Deux lignes, mais il faut associer correctement le produit matriciel : c'est $x^{T}(A^{T}Ax)$ et non $(x^{T}A^{T}A)x$ mal parenthésé — les deux sont égaux par associativité,
mais seul le premier fait apparaître l'hypothèse. Le piège serait de « simplifier par $A^{T}$ », opération
dépourvue de sens ( $A^{T}$ n'est pas inversible en général, ni même carrée).

**Question 28**

**Stratégie.** Double inclusion pour l'égalité des noyaux, dont un sens est la question 27 combinée
au caractère défini de la norme. Le théorème du rang, appliqué aux deux matrices vues comme
applications linéaires définies sur $\mathcal{M}_{p,1}(\mathbb{R})$, donne alors l'égalité des rangs.

**Rédaction.** Inclusion $ker(A) \subset ker(A^{T}A)$. Si $Ax = 0$, alors $A^{T}Ax = A^{T}(Ax) = 0$.
Inclusion $ker(A^{T}A) \subset ker(A)$. Si $A^{T}Ax = 0$, la question 27 donne $\Vert Ax\Vert_{2} = 0$; le produit scalaire
canonique étant défini, sa norme ne s'annule qu'en $0$, donc $Ax = 0$.
Par double inclusion, $ker(A^{T}A) = ker(A)$.
Rangs. Les matrices $A \in \mathcal{M}_{n,p}(\mathbb{R})$ et $A^{T}A \in \mathcal{M}_{p}(\mathbb{R})$ définissent toutes deux une application
linéaire de source $\mathcal{M}_{p,1}(\mathbb{R})$, espace de dimension $p$. Le théorème du rang appliqué à chacune donne

$rg(A) = p - dimker(A) = p - dimker(A^{T}A) = rg(A^{T}A).$

$ker\bigl(A^{T}A\bigr) = ker(A)$ et $rg \bigl(A^{T}A\bigr) = rg(A).$

$\square$

**Commentaire du correcteur.** C'est la question pivot du sujet : elle resservira aux questions 32,
33, 36 et 44. Deux exigences de rédaction. (i) L'égalité d'ensembles se démontre par double inclusion,
les deux sens clairement séparés; l'inclusion facile ne doit pas être oubliée sous prétexte qu'elle est
facile. (ii) Le passage $\Vert Ax\Vert_{2} = 0 \Rightarrow Ax = 0$ utilise le caractère défini de la norme euclidienne : c'est
le genre de justification d'une ligne qui distingue une copie rigoureuse. Pour les rangs, attention à
appliquer le théorème du rang au bon espace de départ : les deux applications partent de $\mathcal{M}_{p,1}(\mathbb{R})$,
ce qui est justement ce qui rend la comparaison possible.

**Question 29**

$C$ p **S** o **t** $o$ u **r** $l($ **a** r $A$ **t** $d$ **é**$)$, **g** $=$ m **ie** a $I$**.** $m$ is $($ Lp $A$ a'e$)$ s.xpiIslotfueanruc $u$ teeevnniergneétvnadénercahllae. dexécaomminpeorsidteiopnrè $\mathcal{M}$ s $l^{n}$' $u^{,1}$ n $(\mathbb{R}$ ic$)$ ité $=$ a $C$ nn $o$ o $l($ n $A$ c$)$ ée $\oplus$ p $\bigl($ a $C$ r l $o$' $l$ é $($ n $A$ o$)$ n $\bigr)c^{\perp}$ é :eteldleuefsatitvrqauiee

**Rédaction.** Existence. $Col(A)$ est un sous-espace vectoriel de dimension finie de $\mathcal{M}_{n,1}(\mathbb{R})$, donc
$\mathcal{M}\bigl( n_{,1}(\mathbb{R})\bigr)_{\perp}= Col(A) \oplus \bigl(Col(A)\bigr)^{\perp}$. Il existe donc un unique couple $(z,d)$ avec $z \in Col(A)$, $d \in$

$Col(A)$ et $y = z + d$; précisément $z = p_{Col(A)}(y)$ et $d = y - z$. Comme $Col(A)$ est engendré par
les colonnes de $A$, c'est l'image de l'application linéaire $x \mapsto Ax$ : $Col(A) = Im(A)$. Il existe donc
$u \in \mathcal{M}_{p,1}(\mathbb{R})$ tel que $Au = z$, et alors

$y = Au + d, u \in \mathcal{M}_{p,1}(\mathbb{R}), d \in \bigl(Col(A)\bigr)^{\perp}.$

Unicité. Soit $(u^{\prime},d^{\prime})$ un autre tel couple. Alors $Au + d = Au^{\prime} + d^{\prime}$ avec $Au,Au^{\prime} \in Col(A)$ et
$d,d^{\prime} \in (Col(A))^{\perp}$ ; l'unicité de la décomposition dans la somme directe orthogonale impose $Au = Au^{\prime}$
et $d = d^{\prime}$. Donc

$d$ est unique, ainsi que le vecteur $Au = p_{Col(A)}(y); u^{\prime} - u \in ker(A).$

En particulier, $u$ lui-même est unique si et seulement si $ker(A) = \{0\}$, c'est-à-dire si et seulement si
$rg(A) = p$.

**Remarque** (sur l'énoncé)**.** L'énoncé demande « l'existence d'un unique couple $(u,d)$ ». Au sens
strict, l'unicité de $u$ n'est acquise que lorsque $A$ est de rang $p$ : si $ker(A) /= \{0\}$, tout $u + h$ avec
$h \in ker(A)$ convient également. La question 30 le confirme d'ailleurs explicitement, puisqu'elle décrit
le cas d'égalité par la condition $x - u \in ker(A)$, qui serait vide de sens si $u$ était toujours unique.
Ce qui est vrai, et ce qui est utilisé dans toute la suite (questions 30, 31, 32), c'est l'existence d'un
tel couple et l'unicité de $d$ et de $Au$ : nous démontrons donc cet énoncé-là, plus faible mais correct.
Aucune des questions suivantes n'en souffre.

$\square$

**Commentaire du correcteur.** La bonne attitude devant une imprécision d'énoncé est de la
signaler et de démontrer l'énoncé correct, pas de la recopier ni de la passer sous silence. Sur le fond,
la question repose sur deux résultats du cours à citer nommément : l'existence du supplémentaire
orthogonal d'un sous-espace de dimension finie, et l'identification $Col(A) = Im(A)$ — ce dernier
point est souvent considéré comme évident alors qu'il mérite une ligne ( $Ax = \sum_{j} x_{j}C_{j}$).

**Question 30**

**Stratégie.** On fait apparaître la décomposition orthogonale du vecteur $Ax - y$ : sa partie dans
$Col(A)$ est $A(x - u)$, sa partie orthogonale est $-d$. Le théorème de Pythagore conclut, et fournit
gratuitement le cas d'égalité.

**Rédaction.** Soit $x \in \mathcal{M}_{p,1}(\mathbb{R})$. En utilisant $y = Au + d$ (question 29) :

$Ax - y = Ax - Au - d = A(x - u) - d.$

LLee tvheécoteruèmr e $A$ d $(x$ e $-$ Py $u$ t$)$ haagpopraertdioenntneàd $C$ o $o$ n $l$ c $(A)$ et $d$ à $\bigl(Col(A)\bigr)^{\perp}$ : ces deux vecteurs sont orthogonaux.

$\Vert Ax - y\Vert_{2}^{2} = \Vert A(x - u)\Vert_{2}^{2} + \Vert d\Vert_{2}^{2} \geq \Vert d\Vert_{2}^{2},$

puis, en prenant la racine carrée (fonction croissante sur $\mathbb{R}^{+}$), $\Vert Ax - y\Vert_{2} \geq \Vert d\Vert_{2}$.

Il y a égalité si et seulement si $\Vert A(x - u)\Vert_{2}^{2} = 0$, c'est-à-dire (norme définie) $A(x - u) = 0$,
c'est-à-dire $x - u \in ker(A)$.

$\forall x \in \mathcal{M}_{p,1}(\mathbb{R}), \Vert Ax - y\Vert_{2} \geq \Vert d\Vert_{2},$ avec égalité $\Leftarrow\Rightarrow x - u \in ker(A).$

$\square$

**Remarque.** En particulier le minimum de $x \mapsto \Vert Ax - y\Vert_{2}$ existe, vaut $\Vert d\Vert_{2}$ et est atteint (par
exemple en $x = u$) : c'est la distance de $y$ à $Col(A)$.

**Commentaire du correcteur.** Question courte si l'on a le bon réflexe — écrire $Ax - y$ comme
somme d'un vecteur de $Col(A)$ et d'un vecteur de son orthogonal — et laborieuse sinon. Deux
points de rigueur : vérifier explicitement l'orthogonalité **avant** d'invoquer Pythagore, et traiter le cas
d'égalité par équivalences (le sens réciproque est aussi demandé par le « si et seulement si »). Noter
qu'on obtient au passage l'existence du minimum, ce qui servira aux questions 32 et 40.

**Question 31**

**Stratégie.** Il suffit de multiplier $y = Au + d$ par $A^{T}$ et de montrer que $A^{T}d = 0$, ce qui est
exactement la traduction matricielle de $d \in \bigl(Col(A)\bigr)^{\perp}$.

**R** en **é** g **d** en **a** d **c** r **t** é **io** p **n** a**.** r leNso $C$ t $o_{j}$ n, son $Ca^{1},\langle.C.._{j},,Cd\rangle^{p}=$ le $Cs_{j}T$ co $d$ lo $=$ nn $0$ epsoduer t $A$ o.utC $j$ om $\in$ m $\left[1$ e$,pd\right]$. $\in$ Or $\bigl($ l $C$ a $ojl$- $($ i $A$ èm$)\bigr)e^{\perp}$ ligetneqduee $ACTol($ e $A$ st$)Ce_{j}T$ st,

donc la $j$-ième composante de $A^{T}d$ est $C_{j}^{T}d = 0$ : ainsi $A^{T}d = 0$.

En multipliant $y = Au + d$ à gauche par $A^{T}$ :

$A^{T}y = A^{T}Au + A^{T}d = A^{T}Au.$

$A^{T}y = A^{T}Au.$

$\square$

**Commentaire du correcteur.** L'égalité $A^{T}d = 0$ n'est pas une évidence typographique : elle
demande de dire que les composantes de $A^{T}d$ sont les produits scalaires de $d$ avec les colonnes de $A$.
C'est le va-et-vient entre le langage géométrique (orthogonal d'un sous-espace) et le langage matriciel
(transposée) que la question teste, et c'est lui qui donne son nom au système $A^{T}Ax = A^{T}y$ : les «
équations normales », c'est-à-dire les équations d'orthogonalité du résidu.

**Question 32**

**Stratégie.** Les deux implications s'appuient sur la question 30 (qui dit que le minimum vaut $\Vert d\Vert_{2}$
et caractérise les points où il est atteint) et sur la question 28 (qui identifie $ker(A^{T}A)$ et $kerA$). La
question 31 fait le lien entre $A^{T}y$ et $A^{T}Au$.

**Rédaction.** D'après la question 30 et la remarque qui la suit, $min_{x} \Vert Ax - y\Vert_{2} = \Vert d\Vert_{2}$, et

$\Vert Ax_{0} - y\Vert_{2} = min \Vert Ax - y\Vert_{2} \Leftarrow\Rightarrow \Vert Ax_{0} - y\Vert_{2} = \Vert d\Vert_{2} \Leftarrow\Rightarrow x_{0} - u \in ker(A).$
$x\in\mathcal{M}p,1(\mathbb{R})$

Il reste donc à montrer : $x_{0} - u \in ker(A) \Leftarrow\Rightarrow A^{T}Ax_{0} = A^{T}y$.
$(\Rightarrow)$ Si $x_{0} - u \in ker(A)$, alors $x_{0} - u \in ker(A^{T}A)$ (question 28), donc $A^{T}Ax_{0} = A^{T}Au$, qui vaut
$A^{T}y$ d'après la question 31.
$(\Leftarrow)$ Si $A^{T}Ax_{0} = A^{T}y$, alors, avec la question 31, $A^{T}Ax_{0} = A^{T}Au$, soit $A^{T}A(x_{0} - u) = 0$,
c'est-à-dire $x_{0} - u \in ker(A^{T}A) = ker(A)$ (question 28).

En combinant les deux chaînes d'équivalences :

$\Vert Ax_{0} - y\Vert_{2} = min \Vert Ax - y\Vert_{2} \Leftarrow\Rightarrow A^{T}Ax_{0} = A^{T}y.$
$x\in\mathcal{M}p,1(\mathbb{R})$

$\square$

**Commentaire du correcteur.** C'est le théorème central du sujet : « minimiser au sens des
moindres carrés » équivaut à « résoudre les équations normales ». La rédaction gagne à passer par la
condition intermédiaire $x_{0} - u \in ker(A)$ plutôt qu'à foncer d'un bout à l'autre. L'erreur à éviter est
d'utiliser $ker(A^{T}A) = ker(A)$ sans la citer, ou pire, de « simplifier par $A^{T}$ » l'égalité $A^{T}Ax_{0} = A^{T}Au$
pour en déduire $Ax_{0} = Au$ : c'est vrai ici, mais précisément parce que la question 28 le permet —
sans elle, ce serait une faute.

**Question 33**

**Stratégie.** Le rang maximal $p$ et la question 28 donnent $rg(A^{T}A) = p$, donc l'inversibilité de la
matrice carrée $A^{T}A$ d'ordre $p$. La question 32 transforme alors le problème de minimisation en un
système de Cramer.

**Rédaction.** Inversibilité. D'après la question 28, $rg(A^{T}A) = rg(A) = p$. Or $A^{T}A \in \mathcal{M}_{p}(\mathbb{R})$ est
carrée d'ordre $p$ : une matrice carrée d'ordre $p$ et de rang $p$ est inversible. Donc $A^{T}A$ est inversible.
Résolution. D'après la question 32, pour $b \in \mathcal{M}_{p,1}(\mathbb{R})$ :

$\Vert Ab - y\Vert_{2} = min \Vert Ax - y\Vert_{2} \Leftarrow\Rightarrow A^{T}Ab = A^{T}y \Leftarrow\Rightarrow b = (A^{T}A)^{-1}A^{T}y,$
$x\in\mathcal{M}p,1(\mathbb{R})$

la dernière équivalence résultant de l'inversibilité de $A^{T}A$. L'équation admet donc une solution et
une seule :
$b = (A^{T}A)^{-1}A^{T}y.$

$\square$

**Remarque.** L'hypothèse $n > p$ garantit qu'il est possible d'avoir $rg(A) = p$ (car $rg(A) \leq min(n,p)$);
c'est la situation typique des moindres carrés : plus d'équations que d'inconnues, système surdéterminé. On retrouve la question 26 en prenant $p = 2$.

**Commentaire du correcteur.** Question courte, entièrement conditionnée à la question 28 : sans
elle, on ne sait rien du rang de $A^{T}A$. Il faut être précis sur le format — c'est parce que $A^{T}A$ est
carrée d'ordre $p$ que « rang $p$ » entraîne « inversible »; le même argument appliqué à $A$ (de taille
$n \times p$ avec $n > p$) serait faux. Enfin, l'énoncé demande l'unicité : elle vient de l'équivalence de la
question 32, qui ramène le problème à une équation linéaire de Cramer, et non d'un argument de
convexité.

**III — La décomposition en valeurs singulières**

**Question 34**

**Stratégie.** Les deux quantités sont des carrés de normes.

**Rédaction.** Soit $X \in \mathcal{M}_{p,1}(\mathbb{R})$. Ce sont des matrices $1 \times 1$, identifiées à des réels. On a

$X^{T}A^{T}AX = (AX)^{T}(AX) = \Vert AX\Vert_{2}^{2} \geq 0, X^{T}X = \Vert X\Vert_{2}^{2} \geq 0.$

$X^{T}A^{T}AX \geq 0$ et $X^{T}X \geq 0.$

$\square$

**Commentaire du correcteur.** Une ligne, à condition de reconnaître les carrés de normes; c'est
la même identité qu'à la question 27, réutilisée. On peut ajouter les cas d'annulation, qui serviront
plus loin : $X^{T}X = 0 \Leftarrow\Rightarrow X = 0$ et $X^{T}A^{T}AX = 0 \Leftarrow\Rightarrow X \in ker(A)$.

**Question 35**

**Stratégie.** $A^{T}A$ est symétrique réelle : ses valeurs propres sont réelles et admettent des vecteurs
propres réels. On évalue alors le quotient de Rayleigh $X^{T}A^{T}AX/X^{T}X$ sur un vecteur propre.

**Rédaction.** La matrice $A^{T}A$ est symétrique réelle, car $(A^{T}A)^{T} = A^{T}(A^{T})^{T} = A^{T}A$. D'après le
cours, ses valeurs propres complexes sont toutes réelles, et le théorème spectral assure qu'elle est
diagonalisable dans une base orthonormée de vecteurs propres réels.
Soit $\lambda \in Sp(A^{T}A)$ et $X \in \mathcal{M}_{p,1}(\mathbb{R})$ un vecteur propre réel associé, donc $X /= 0$ et $A^{T}AX = \lambda X$.
En multipliant à gauche par $X^{T}$ :

$X^{T}A^{T}AX = \lambda X^{T}X,$ c'est-à-dire $\Vert AX\Vert_{2}^{2} = \lambda\Vert X\Vert_{2}^{2}.$

Comme $X /= 0$, on a $\Vert X\Vert_{2}^{2} > 0$ et donc

$2$
$\lambda = \frac{\Vert AX\Vert_{2}}{\Vert X\Vert^{2}} \geq 0.$

$2$
Toutes les valeurs propres de $A^{T}A$ sont positives ou nulles.
$\square$

**Commentaire du correcteur.** Trois précautions. (i) Justifier que $A^{T}A$ est symétrique — un
calcul d'une ligne, mais qui conditionne tout. (ii) Signaler que l'on peut choisir un vecteur propre
réel : sur $\mathbb{C}$, l'écriture $X^{T}X$ ne serait plus un carré de norme (il faudrait la transconjuguée), et
l'argument tomberait. C'est le théorème spectral qui autorise ce choix. (iii) Diviser par $\Vert X\Vert_{2}^{2}$ suppose
$X /= 0$, ce qui fait partie de la définition d'un vecteur propre : à écrire.

**Question 36**

**Stratégie.** Théorème spectral, puis lecture du rang sur la matrice diagonale pour compter les
valeurs propres non nulles, puis réordonnancement par une permutation des colonnes de $V$ (qui
préserve l'orthogonalité).

**Rédaction.** $A^{T}A$ est symétrique réelle : d'après le théorème spectral, il existe une matrice orthogonale $W \in O_{p}(\mathbb{R})$ et une matrice diagonale $D_{0} = Diag_{p,p}(\mu_{1},...,\mu_{p})$ telles que $A^{T}A = WD_{0}W^{T}$.
D'après la question 35, $\mu_{i} \geq 0$ pour tout $i$.
Comme $W$ est inversible, $rg(D_{0}) = rg(A^{T}A) = r$ ; or le rang d'une matrice diagonale est le
nombre de ses coefficients diagonaux non nuls. Il y a donc exactement $r$ indices $i$ tels que $\mu_{i} > 0$ et
$p - r$ tels que $\mu_{i} = 0$.

desetpoSerortimhtou $\sigma$ gtoauntniaoelnep(aesrsemssouccotiéaloetni(ondneosdnfteolr $\left[$ em $1$ s$,$ ec $p$ no $\right]$ tloruannnnegeesbaasnostenctoercstehlclooenesoffidremci $I$ e $é_{p}$ netpdseepr $\mathcal{M}$ maruotérd $($ e $\mathbb{R}$ sr)e$)$.)dU.éPncoerosmoisnassatrn $V$ itc,e $=$ edt $W$ e $Pp^{\sigma}P$ erlam: mpurtaoatdtriuiocinet

$p,1 \sigma$
de deux matrices orthogonales, $V \in O_{p}(\mathbb{R})$, et

$A^{T}A = WD_{0}W^{T} = \bigl(WP_{\sigma}\bigr)\bigl(P_{\sigma}^{T}D_{0}P_{\sigma}\bigr)\bigl(WP_{\sigma}\bigr)^{T} = V Diag_{p,p}(\lambda_{1},...,\lambda_{r},0,...,0)V^{T},$

où $\lambda_{1} \geq \cdot\cdot\cdot \geq \lambda_{r} > 0$ sont les $\mu_{i}$ non nuls rangés par ordre décroissant (on a utilisé $P_{\sigma}P_{\sigma}^{T} = I_{p}$ et le
fait que conjuguer une matrice diagonale par une permutation permute ses coefficients diagonaux).

$\exists\lambda_{1} \geq \cdot\cdot\cdot \geq \lambda_{r} > 0, \exists V \in O_{p}(\mathbb{R}) : A^{T}A = V Diag_{p,p}(\lambda_{1},...,\lambda_{r},0,...,0)V^{T}.$

$\square$

**Commentaire du correcteur.** Le théorème spectral donne tout de suite la forme $V DV^{T}$ ; l'apport de la question est ailleurs, en deux points souvent bâclés : compter les coefficients diagonaux non
nuls grâce au rang (et non « parce qu'il y en a $r$ »), et justifier que l'on peut réordonner sans quitter
$O_{p}(\mathbb{R})$. Ce dernier point se règle en une phrase — une matrice de permutation est orthogonale, et le
produit de deux matrices orthogonales l'est aussi — mais il doit y être. On notera enfin que $r \geq 1$
puisque $A$ est supposée non nulle en début de sous-partie.

**Question 37**

**Stratégie.** Les colonnes $v_{i}$ de $V$ forment une base orthonormée de vecteurs propres de $A^{T}A$. Le
calcul de $\langle Av_{i},Av_{j}\rangle$ se ramène alors à $v_{i}^{T}A^{T}Av_{j} = \lambda_{j} v_{i}^{T}v_{j}$. Pour compléter en base orthonormée de
$\mathcal{M}_{n,1}(\mathbb{R})$, on prend une base orthonormée de l'orthogonal du sous-espace engendré par les $u_{i}$ déjà
construits.

**Rédaction.** Notons $D = Diag_{p,p}(\lambda_{1},...,\lambda_{r},0,...,0)$ et convenons de poser $\lambda_{i} = 0$ pour $i > r$. De
$A^{T}A = V DV^{T}$ et $V^{T}V = I_{p}$ on tire $A^{T}AV = V D$, dont la lecture colonne par colonne donne

$A^{T}Av_{i} = \lambda_{i}v_{i} (1 \leq i \leq p).$

De plus, $V$ étant orthogonale, $(v_{1},...,v_{p})$ est une base orthonormée de $\mathcal{M}_{p,1}(\mathbb{R})$ : $v_{i}^{T}v_{j} = \delta_{ij}$.

Orthogonalité et normes. Pour $i,j \in \left[1,p\right]$,

$\langle Av_{i},Av_{j}\rangle = (Av_{i})^{T}(Av_{j}) = v_{i}^{T}\bigl(A^{T}Av_{j}\bigr) = \lambda_{j} v_{i}^{T}v_{j} = \lambda_{j} \delta_{ij}.$

En particulier, pour $i /= j$, $\langle Av_{i},Av_{j}\rangle = 0$ : la famille $(Av_{1},...,Av_{r})$ est orthogonale. En faisant
$i = j$ : $\Vert Av_{i}\Vert_{2}^{2} = \lambda_{i}$, donc
$\Vert Av_{i}\Vert_{2} = \Bigl\{\sqrt{\lambda_{i}}$ si $i \leq r,$

$0$ si $i \geq r + 1.$

Construction de la base $(u_{1},...,u_{n})$. Pour $i \leq r$, $\lambda_{i} > 0$ : on peut poser $u_{i} = \surd\frac{1}{\lambda_{i}}Av_{i}$. Alors,
pour $i,j \leq r$,
$\langle u_{i},u_{j}\rangle = \frac{\langle Av \rangle}{\surd}_{\frac{i,Av_{j}}{\lambda_{i}\lambda_{j}}} = \frac{\lambda}{\surd}_{\frac{j\delta_{ij}}{\lambda_{i}\lambda_{j}}} = \delta_{ij},$

donc $(u_{1},...,u_{r})$ est une famille orthonormée de $\mathcal{M}_{n,1}(\mathbb{R})$; en particulier elle est libre, et $r \leq n$ (ce
qu'on savait déjà : $r = rg(A) \leq min(n,p)$).
Notons $G = Vect(u_{1},...,u_{r})$, de dimension $r$. Le sous-espace $G^{\perp}$ est de dimension $n - r$ ;
muni du produit scalaire induit, c'est un espace euclidien, donc il possède une base orthonormée
$(u_{r+1},...,u_{n})$. La famille $(u_{1},...,u_{n})$ est alors orthonormée : les $r$ premiers vecteurs le sont entre
eux, les $n - r$ derniers aussi, et tout vecteur de $G^{\perp}$ est orthogonal à tout vecteur de $G$. Étant
orthonormée de cardinal $n = dim\mathcal{M}_{n,1}(\mathbb{R})$, elle est libre donc c'est une base.

Il existe une base orthonormée $(u_{1},...,u_{n})$ de $\mathcal{M}_{n,1}(\mathbb{R})$ avec $u_{i} = \surd\frac{1}{\lambda_{i}}Av_{i}$ pour $i \leq r.$

$\square$

**Commentaire du correcteur.** Trois exigences. (i) Écrire clairement que les $v_{i}$ sont des vecteurs
propres orthonormés 'est la lecture colonne par colonne de $A^{T}AV = V D$, pas une évidence. (ii)
$\surd\frac{: c}{\lambda_{i}}$
Ne pas diviser par sans avoir dit que $\lambda_{i} > 0$ pour $i \leq r$ — c'est exactement pour cela que
l'énoncé a rangé les valeurs propres non nulles en tête à la question 36. (iii) Pour compléter la
famille, préférer « base orthonormée de $G^{\perp}$ » (existence garantie dans tout espace euclidien) à un
procédé de Gram-Schmidt appliqué à une base complétée : les deux sont au programme, mais le
premier évite d'avoir à justifier que Gram-Schmidt ne modifie pas les $r$ premiers vecteurs.

**Question 38**

**Stratégie.** $U \in O_{n}(\mathbb{R})$ se vérifie en calculant $U^{T}U$ coefficient par coefficient. L'égalité $AV = UD$
se vérifie colonne par colonne, en distinguant $i \leq r$ et $i > r$.

**Rédaction.** $U$ est orthogonale. Le coefficient en position $(i,j)$ de $U^{T}U$ est le produit de la $i$-ième
ligne de $U^{T}$, c'est-à-dire $u_{i}^{T}$, par la $j$-ième colonne de $U$, c'est-à-dire $u_{j}$ : il vaut $u_{i}^{T}u_{j} = \langle u_{i},u_{j}\rangle = \delta_{ij}$
d'après la question 37. Donc $U^{T}U = I_{n}$, c'est-à-dire $U \in O_{n}(\mathbb{R})$.

Égalité $= UD$. Comparons les colonnes. La $j$-ième colonne de $AV$ est $Av_{j}$. La $j$-ième colonne
$\frac{AV}{\lambda_{j}}$
de $D$ est $\surd \epsilon_{j}$ si $j \leq r$ (où $\epsilon_{j}$ est le $j$-ième vecteur de la base canonique de $\mathcal{M}_{n,1}(\mathbb{R})$) et le vecteur
nul si $j > r$ ; donc la $j$-ième colonne de $UD$ est

$U\bigl(\sqrt{\lambda_{j}}\epsilon_{j}\bigr) = \sqrt{\lambda_{j}}u_{j} (j \leq r), 0 (j > r).$

Or pour $j \leq r$, $u_{j} = \frac{1}{\lambda_{j}}Av_{j}$ donne $\surd u_{j} = Av_{j}$ ; et pour $j > r$, la question 37 donne $\Vert Av_{j}\Vert_{2} = 0$
$\sqrt{\lambda_{j}}$

donc $Av_{j} = 0$. Les colonnes coïncident donc dans tous les cas :

$U \in O_{n}(\mathbb{R})$ et $AV = UD,$ d'où $A = UDV^{T}$

(la dernière égalité s'obtient en multipliant $AV = UD$ à droite par $V^{-1} = V^{T}$). $\square$

$\sqrt{\lambda_{i}}$
$A = U V^{T}$
$0$
$p \times p$**, orthogonale**
$n \times p n \times n$**, orthogonal** $D$ **e**

**Figure 7** – Structure de la décomposition en valeurs singulières $A = UDV^{T}$ : deux changements de
base orthonorm encadrent une matrice « diagonale » rectangulaire portant les valeurs singulières
$\surd \surd_{\frac{és}{\lambda_{r}}}$
$\lambda_{1} \geq \geq > 0$. Géométriquement, $A$ envoie la base orthonormée $(v_{i})$ sur la famille orthogo-
$\surd\frac{\cdot\cdot\cdot}{\lambda_{i}}$
nale $( u_{i})$.

**Commentaire du correcteur.** Une matrice est orthogonale par définition si $U^{T}U = I_{n}$ ; le
raccourci « ses colonnes forment une base orthonormée donc elle est orthogonale » est acceptable mais
il vaut mieux expliciter le calcul du coefficient générique de $U^{T}U$, c'est immédiat. Pour $AV = UD$,
la comparaison colonne par colonne est la seule méthode raisonnable; le point à ne pas manquer est
le cas $j > r$, où il faut justifier $Av_{j} = 0$ à partir de la norme nulle (question 37) — beaucoup de
copies traitent seulement $j \leq r$ et croient avoir fini.

**Question 39**

**Stratégie.** On calcule $A\tilde{A} = UD\Delta U^{T}$ et l'on constate que $D\Delta$ est la matrice diagonale
$Diag_{n,n}(1,...,1,0,...,0)$ à $r$ coefficients égaux à $1$. On identifie ensuite $Im(A)$ à $Vect(u_{1},...,u_{r})$,
puis on vérifie que $A\tilde{A}x$ est bien le projeté orthogonal de $x$, en décomposant $x$ dans la base
orthonormée $(u_{i})$.

**Rédaction.** Calcul de $A\tilde{A}$. Avec $A = UDV^{T}$, $\tilde{A} = V \Delta U^{T}$ et $V^{T}V = I_{p}$ :

$A\tilde{A} = UDV^{T}V \Delta U^{T} = UD\Delta U^{T}.$

$\sqrt{\lambda_{i}}$
Le produit $D\Delta \in \mathcal{M}_{n}(\mathbb{R})$ se calcule terme erme : les seuls coefficients non nuls de $D$ sont $D_{ii} =$
$\frac{à t}{\lambda_{j}}$
pour $i \leq r$ et ceux de $\Delta$ sont $\Delta_{jj} = 1/\surd$ pour $j \leq r$, donc

$(D\Delta)_{ij} = \sum_{k}D_{ik}\Delta_{kj} = \Bigl\{\sqrt{\lambda_{i}}0 \cdot \surd^{\frac{1}{\lambda_{i}}} = 1$ ssiin $i$ o $=$ n, $j \leq r,$ i.e. $D\Delta = Diag_{n,n}(\{1,.\}.\{.,1\},0,...,0).$

$r$

Imag e $A$. Comme $(v_{1},...,v_{p})$ est une base de $\mathcal{M}_{p,1}(\mathbb{R})$, $Im ) = Vect(Av_{1},...,Av_{p})$. Or
$\frac{e d}{\lambda_{j}} \frac{(A}{\lambda_{j}}$
$Av_{j} = \surd u_{j}$ pour $j \leq r$ et $Av_{j} = 0$ pour $j > r$ (question 38), et $\surd /= 0$ pour $j \leq r$. Donc

$Im(A) = Vect(u_{1},...,u_{r}).$

Identification de $A\tilde{A}$. Soit $x \in \mathcal{M}_{n,1}(\mathbb{R})$. La famille $(u_{1},...,u_{n})$ étant une base orthonormée,
$x = \sum_{i=1}^{n} \alpha_{i}u_{i}$ avec $\alpha_{i} = \langle u_{i},x\rangle$. Comme la $i$-ième ligne de $U^{T}$ est $u_{i}^{T}$, on a $U^{T}x = (\alpha_{1},...,\alpha_{n})^{T}$.

Puis $D\Delta U^{T}x = (\alpha_{1},...,\alpha_{r},0,...,0)^{T}$, et enfin

$\left(\alpha_{1}\right)$
$\left(\alpha$..$._{r}\right)$
$A\tilde{A}x = U \left( 0 \right) = \sum_{i=1}^{r}\alpha_{i}u_{i} = \sum_{i=1}^{r}\langle u_{i},x\rangle u_{i}.$

$\left($ ... $\right)$

$0$

C'est exactement l'expression, dans la base orthonormée $(u_{1},...,u_{r})$, du projeté orthogonal de $x$ sur
$Vect(u_{1},...,u_{r}) = Im(A)$. Donc

$A\tilde{A}$ est la matrice de la projection orthogonale sur $Im(A).$

$\square$

**Commentaire du correcteur.** Trois étapes, trois occasions de se tromper : le produit $D\Delta$ (attention aux formats, $n \times p$ fois $p \times n$ donne $n \times n$), l'identification de $Im(A)$ (qui utilise que les
$v_{i}$ forment une base, pas seulement une famille), et la reconnaissance du projeté (qui exige d'écrire
la formule $\sum\langle u_{i},x\rangle u_{i}$ valable en base orthonormée). Affirmer que $UD\Delta U^{T}$ « est visiblement un
projecteur orthogonal » sans ce calcul, c'est escamoter la question. Vérification utile : $(A\tilde{A})^{2} = A\tilde{A}$
et $(A\tilde{A})^{T} = A\tilde{A}$, les deux caractéristiques d'un projecteur orthogonal.

**Question 40**

**Stratégie.** $Ab = A\tilde{A}y$ est, d'après la question 39, le projeté orthogonal de $y$ sur $Im(A)$, et le projeté
orthogonal réalise la distance minimale à $Im(A)$. Comme les vecteurs $Ax$ décrivent exactement
$Im(A)$, le minimum cherché est atteint en $b$.

**Rédaction.** Posons $b = \tilde{A}y$. D'après la question 39, $Ab = A\tilde{A}y = p_{Im(A)}(y)$.

Soit $x \in \mathcal{M}_{p,1}(\mathbb{R})$; alors $Ax \in Im(A)$. Le projeté orthogonal de $y$ sur le sous-espace de dimension
finie $Im(A)$ étant l'élément de ce sous-espace le plus proche de $y$ :

$\Vert Ab - y\Vert_{2} = \Vert p_{Im(A)}(y) - y\Vert_{2} \leq \Vert Ax - y\Vert_{2}.$

Comme de plus $b \in \mathcal{M}_{p,1}(\mathbb{R})$, la borne inférieure est atteinte en $x = b$ :

$\Vert Ab - y\Vert_{2} = min \Vert Ax - y\Vert_{2}.$
$x\in\mathcal{M}p,1(\mathbb{R})$

$\square$

**Commentaire du correcteur.** Question de synthèse, très courte si la question 39 est acquise.
Le seul point de vigilance : dire que tout $Ax$ est dans $Im(A)$ et que réciproquement $Ab$ en est un
élément — c'est ce qui transforme une inégalité en un minimum atteint. Cette question généralise
la question 33 : elle donne une solution du problème des moindres carrés sans supposer $A$ de rang
maximal, ce qui est tout l'intérêt de la SVD.

**Question 41**

**Stratégie.** Le premier point est la définition même du résidu d'une projection orthogonale. Le
second est encore Pythagore, appliqué à la décomposition $Ax_{0} - y = A(x_{0} - b) + (Ab - y)$.

**Rédaction. Premier point.** D'après la question 39, $Ab = p_{Im(A)}(y)$, donc

$Ab - y = -\bigl(y - p_{Im(A)}(y)\bigr) \in \bigl(Im(A)\bigr)^{\perp},$

puisque le résidu $y - p_{F}(y)$ d'une projection orthogonale sur $F$ appartient à $F^{\perp}$, et que $F^{\perp}$ est un
sous-espace vectoriel (donc stable par passage à l'opposé).
**Second point.** Écrivons $Ax - y = A(x - b) + \bigl(Ab - y\bigr),$
$0 0$
athvéeocr $A$ èm $(xe_{0}$ d$-$ e $b$ P$)$ y $\in$ th $I$ a $m$ go $($ r $A$ e$)$, et $Ab - y \in \bigl(Im(A)\bigr)^{\perp}$ : ces deux vecteurs sont orthogonaux, donc, par le

$\Vert Ax_{0} - y\Vert_{2}^{2} = \Vert A(x_{0} - b)\Vert_{2}^{2} + \Vert Ab - y\Vert_{2}^{2}.$

Or, par hypothèse, $x_{0}$ réalise lui aussi le minimum, donc $\Vert Ax_{0} - y\Vert_{2} = \Vert Ab - y\Vert_{2}$ (question 40). En
simplifiant, $\Vert A(x_{0} - b)\Vert_{2}^{2} = 0$, d'où $A(x_{0} - b) = 0$ (norme définie) :

$Ab - y \in \bigl(Im(A)\bigr)^{\perp}$ et $x_{0} - b \in ker(A).$

$\square$

**Commentaire du correcteur.** Le même schéma qu'à la question 30, et c'est volontaire : ce sujet
répète trois fois (Q30, Q41, Q43) le couple « décomposition orthogonale $+$ Pythagore ». Le piège
serait d'oublier le signe — c'est $Ab - y$, l'opposé du résidu habituel — mais l'orthogonal étant un
sous-espace vectoriel, cela ne change rien; il faut néanmoins le dire. Et là encore, l'implication «
$\Vert z\Vert_{2} = 0 \Rightarrow z = 0$ » repose sur le caractère défini de la norme.

**Question 42**

**Stratégie.** Suivre l'indication : exprimer $Im(\tilde{A})$ et $ker(A)$ dans la base orthonormée $(v_{1},...,v_{p})$.
On trouve deux sous-espaces engendrés par des paquets complémentaires de $v_{i}$, donc orthogonaux
l'un à l'autre, et de dimensions complémentaires : ils sont orthogonaux l'un de l'autre.

**R** $\mathcal{M}$ **éda** $($ **c** $\mathbb{R}$ **t**$)$ **i**) **o**, **n** c**.** ar **I** l **m** es **a** c **g** o **e** m **d** p **e** o $\tilde{A}$ sa**.** nPteosudre $jU\in_{T}\left[u1,$ s $n$ o $\right]$ n,t $U$ l $e^{T}$ s $u\langle_{j}u=,u\epsilon_{j}\rangle$ ( $=$ le $\delta j$-i.èDmoenvcecteur de la base canonique de

$n,1 j i j ij$
$\tilde{A}u_{j} = V \Delta U_{T}u_{j} = V \Delta\epsilon_{j} = \left\{\sqrt{\surd}\frac{1}{\lambda_{j}} V \epsilon j = \frac{1}{\lambda_{j}} vj$ si $j \leq r,$

$\left\{0$ si $j > r.$

Comme $(u_{1},...,u_{n})$ est une base de $\mathcal{M}_{n,1}(\mathbb{R})$, $Im(\tilde{A}) = Vect(\tilde{A}u_{1},...,\tilde{A}u_{n}) = Vect(v_{1},...,v_{r})$.
**Noyau de** $A$**.** Soit $x = \sum_{j}^{p} \beta_{j}v_{j}$. Alors, d'après la question 38, $Ax = \sum_{j=1}^{r} \beta_{j} u_{j}$. La famille
$\sqrt{\lambda_{j}}$
$\frac{=1}{\lambda_{j}}$
$(u_{1},...,u_{r})$ étant libre et $\surd /= 0$ pour $j \leq r$, on a $Ax = 0$ si et seulement si $\beta_{j} = 0$ pour tout
$j \leq r$. Donc
$ker(A) = Vect(v_{r+1},...,v_{p}).$

**Conclusion.** La famille $(v_{1},...,v_{p})$ est orthonormée, donc tout vecteur de $Vect(v_{1},...,v_{r})$ est
orthogonal à tout vecteur de $Vect(v_{r+1},...,v_{p}) = ker(A)$ : ainsi $Vect(v_{1},...,v_{r}) \subset ker(A)^{\perp}$. Les
dimensions coïncident : $dimVect(v_{1},...,v_{r}) = r$ et $dimker(A)^{\perp} = p-dimker(A) = p-(p-r) = r$.
Donc $Vect(v_{1},...,v_{r}) = ker(A)^{\perp}$, et

$b = \tilde{A}y \in Im(\tilde{A}) = Vect(v_{1},...,v_{r}) = ker(A)^{\perp},$ soit $b \in ker(A)^{\perp}.$

$\square$

$\sqrt{\lambda_{i}}$
$A$ : $v_{i} \mapsto u_{i}$ (bijection)
$ker(A)^{\perp} = Vect(v_{1},...,v_{r}) Im(A) = Vect(u1,...,ur)$

$-1/2$
$\tilde{A}$ : $u_{i} \mapsto \lambda_{i} v_{i} \perp$
$ker(A) = Vect(vr+1,...,vp) ker(A) \mapsto 0 Im(A) = Vect(u_{r+1},...,u_{n})$

$\mathcal{M}_{p,1}(\mathbb{R}) \mathcal{M}_{n,1}(\mathbb{R})$

**Figure 8** – Les quatre sous-espaces de la SVD. $A$ écrase $ker(A)$ sur $0$ et réalise une bijection de
$ker(A)^{\perp}$ sur $Im(A)$; $\tilde{A}$ est l'application réciproque de cette bijection, prolongée par $0$ sur $Im(A)^{\perp}$.
C'est pourquoi $b = \tilde{A}y$ tombe dans $ker(A)^{\perp}$ (question 42) et y est de norme minimale (question 43).

**Commentaire du correcteur.** L'indication de l'énoncé n'est pas décorative : sans l'expression
des deux sous-espaces en fonction des $v_{i}$, la question est difficile. Deux points de rigueur : pour
$Im(\tilde{A})$, il faut utiliser que $(u_{1},...,u_{n})$ est une base de l'espace de départ (l'image est engendrée par
les images des vecteurs d'une base); pour l'égalité $Vect(v_{1},...,v_{r}) = ker(A)^{\perp}$, une inclusion plus un
argument de dimension suffisent — on ne peut pas se contenter de l'inclusion.

**Question 43**

**Stratégie.** Les questions 41 et 42 fournissent une décomposition orthogonale de $x_{0}$ : sa composante
dans $ker(A)^{\perp}$ est $b$, celle dans $ker(A)$ est $x_{0} - b$. Pythagore conclut, cas d'égalité compris.

**Rédaction.** Écrivons $x_{0} = b + (x_{0} - b)$. D'après la question 42, $b \in ker(A)^{\perp}$ ; d'après la question
41, $x_{0} - b \in ker(A)$. Ces deux vecteurs sont donc orthogonaux et le théorème de Pythagore donne

$\Vert x_{0}\Vert_{2}^{2} = \Vert b\Vert_{2}^{2} + \Vert x_{0} - b\Vert_{2}^{2} \geq \Vert b\Vert_{2}^{2},$

d'où $\Vert x_{0}\Vert_{2} \geq \Vert b\Vert_{2}$ en prenant la racine carrée.
Il y a égalité si et seulement si $\Vert x_{0} -b\Vert_{2}^{2} = 0$, c'est-à-dire, la norme étant définie, si et seulement
si $x_{0} = b$.
$\Vert x_{0}\Vert_{2} \geq \Vert b\Vert_{2},$ avec égalité $\Leftarrow\Rightarrow x_{0} = b.$
$\square$

**Remarque.** Conclusion de la partie D-III : parmi tous les vecteurs qui minimisent $\Vert Ax - y\Vert_{2}$, le
vecteur $b = \tilde{A}y$ est celui de plus petite norme — et c'est le seul. C'est la « pseudo-solution » du
système $Ax = y$, celle que fournissent les logiciels de calcul numérique.

**Commentaire du correcteur.** Trois lignes, à condition d'avoir les deux questions précédentes.
L'unique risque est d'oublier de traiter le cas d'égalité, que l'énoncé demande explicitement, ou de
le traiter à moitié (un seul sens). C'est la troisième application de Pythagore du sujet : quand deux
questions consécutives fournissent « $z \in F$ » et « $z^{\prime} \in F^{\perp}$ », le réflexe doit être immédiat.
## Partie E — La méthode du gradient

Convention de la partie. Les valeurs propres de $A^{T}A$ sont ici numérotées dans l'ordre croissant
$\lambda_{1} \leq \cdot\cdot\cdot \leq \lambda_{p}$ et toutes supposées strictement positives — c'est l'inverse de la convention de la
partie D-III, où elles étaient rangées par ordre décroissant. On note $(e_{1},...,e_{p})$ la base orthonormée
de vecteurs propres associée : $A^{T}Ae_{i} = \lambda_{i}e_{i}$.

**Question 44**

**Stratégie.** $0$ n'est pas valeur propre de $A^{T}A$, donc cette matrice est inversible; le noyau de $A$
s'obtient alors par la question 28.

**R** est **éd** in **a** v **c** e **t** r **i** s **o** ib **n** l**.** e siPeatr sheyupleomtheènste,si $\lambda^{i}0>n_{T}$' $0$ esptopuarstlo'uunte $i$ d $\in$ e $\left[$ s $1$ e$,$ s $p\right]$ v,aldeounrcs $0$ pr $\in/$ op $S$ r $p$ e $($ s $A:^{T}AA^{T})A$. Oesrtuinnevemrsaitbrliec.e carrée

(De façon équivalente : $A A$ est symétrique réelle donc diagonalisable, semblable à
$Diag_{p,p}(\lambda_{1},...,\lambda_{p})$, et $det(A^{T}A) = \prod_{i=1}^{p} \lambda_{i} > 0$.)

Comme $A^{T}A$ est inversible, $ker(A^{T}A) = \{0\}$; d'après la question 28, $ker(A) = ker(A^{T}A)$, donc

$A^{T}A$ est inversible et $ker(A) = \{0\}.$

$\square$

**Commentaire du correcteur.** Question de cours en deux temps. Le second temps n'est pas
gratuit : $A$ n'est pas carrée, on ne peut donc pas parler de son inversibilité, et c'est la question 28 —
et elle seule — qui transporte l'information du noyau de $A^{T}A$ à celui de $A$. Une copie qui écrit « $A^{T}A$
inversible donc $A$ inversible » commet une erreur de format en plus d'une erreur de raisonnement.

**Question 45**

**Stratégie.** Vérification des quatre propriétés. La symétrie utilise $(A^{T}A)^{T} = A^{T}A$; le caractère
défini utilise $ker(A) = \{0\}$, c'est-à-dire la question 44.

**Rédaction.** Notons $\Phi(x,y) = \langle A^{T}Ax,y\rangle = (A^{T}Ax)^{T}y = x^{T}A^{T}Ay$.
Bilinéarité. L'application $x \mapsto A^{T}Ax$ est linéaire et le produit scalaire canonique est bilinéaire :
$\Phi$ est linéaire en chacune de ses deux variables.
Symétrie. $\Phi(x,y) = x^{T}A^{T}Ay$ est une matrice $1 \times 1$, donc égale à sa transposée : $\Phi(x,y) =$
$\bigl(x^{T}A^{T}Ay\bigr)^{T} = y^{T}(A^{T}A)_{T}^{T}x =_{T}y^{T}A^{T}Ax =_{2}\Phi(y,x)$, en utilisant $(A^{T}A)^{T} = A^{T}A$.

Positivité. $\Phi(x,x) = x A Ax = \Vert Ax\Vert_{2} \geq 0$ (question 34).
Caractère défini. Si $\Phi(x,x) = 0$, alors $\Vert Ax\Vert_{2} = 0$ donc $Ax = 0$, c'est-à-dire $x \in ker(A) = \{0\}$
(question 44), donc $x = 0$.
Les quatre propriétés étant vérifiées,

$(x,y) \mapsto \langle A^{T}Ax,y\rangle$ est un produit scalaire sur $\mathcal{M}_{p,1}(\mathbb{R}).$

$\square$

**Remarque.** Le même raisonnement s'applique à $(x,y) \mapsto \langle(A^{T}A)^{-1}x,y\rangle$ : la matrice $(A^{T}A)^{-1}$
e $\Phi$ s $\bigl($ t $(A$ e $l_{T}$ le $A$ a$)u_{-}s_{1}$ s $x$ i$,$ s $($ y $Am_{T}$ é $A$ tr$)i_{-}q_{1}$ u $x$ e $\bigr)$ ( $>$ l'in $0$ vpeorsuer d $x$'u$/=$ ne $0$.mCaetrfiaciet sseyrmviértariaquuxe qinuveesrtsiiobnlse 5l'0esett),51et. $\langle(A^{T}A)^{-1}x,x\rangle =$

**Commentaire du correcteur.** La seule propriété qui demande un vrai argument est le caractère
défini, et elle repose entièrement sur $ker(A) = \{0\}$ : sans l'hypothèse $\lambda_{i} > 0$ de la partie E, l'application ne serait que positive, pas définie. Le signaler montre qu'on a compris pourquoi l'énoncé
a ajouté cette hypothèse. Pour la symétrie, l'astuce « un scalaire est égal à sa transposée » est
standard et doit être maîtrisée.

**Question 46**

**Stratégie.** La première inégalité est une identité remarquable. Pour la seconde, on exprime les
$\bigl($ deux fact $e_{2}$ urs dans $\bigr)$ la base orthonormée $(e_{i})$, puis on applique la première inégalité au couple
$\frac{1}{\lambda1} \sum\lambda_{i}v_{i} , \lambda_{p} \sum^{2}\frac{v_{i}}{\lambda_{i}}$ , choisi précisément pour que la somme $\alpha + \beta$ soit celle du membre de droite.

**Rédaction.** Première inégalité. Pour $(\alpha,\beta) \in \mathbb{R}^{2}$,

$\frac{1}{4}(\alpha + \beta)^{2} - \alpha\beta = \frac{\alpha^{2} + 2\alpha\beta + \beta^{2} - 4\alpha\beta}{4} = \frac{(\alpha - \beta)^{2}}{4} \geq 0,$ donc $\alpha\beta \leq \frac{1}{4}(\alpha + \beta)^{2}.$

Expression des deux facteurs. Soit $v = \sum_{i=1}^{p} v_{i}e_{i}$. Comme $A^{T}Ae_{i} = \lambda_{i}e_{i}$, on a $A^{T}Av =$
$\sum_{i=1}^{p} \lambda_{i}v_{i}e_{i}$, et la base $(e_{i})$ étant orthonormée,

$\langle A^{T}Av,v\rangle = \sum_{i=1}^{p}\lambda_{i}v_{i}^{2}.$

De même, comme $\lambda_{i} /= 0$, $(A^{T}A)^{-1}e_{i} = \frac{1}{\lambda_{i}}e_{i}$ (en appliquant $(A^{T}A)^{-1}$ à $A^{T}Ae_{i} = \lambda_{i}e_{i}$), donc
$(A^{T}A)^{-1}v = \sum_{i=1}^{p} \frac{v_{i}}{\lambda_{i}}e_{i}$ et
$\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle = \sum_{i=1}^{p 2}\frac{v_{i}}{\lambda_{i}}.$

Application. Posons
$\alpha = \frac{1}{\lambda_{1}} \sum_{i=1}^{p}\lambda_{i}v_{i}^{2}, \beta = \lambda_{p} \sum_{i=1}^{p 2}\frac{v_{i}}{\lambda_{i}}.$

Alors, d'une part,
$\alpha\beta = \frac{\lambda_{p}}{\lambda_{1}}\Bigl(\sum_{i=1}^{p}\lambda_{i}v_{i}^{2}\Bigr)\Bigl(\sum_{i=1}^{p 2}\frac{v_{i}}{\lambda_{i}}\Bigr) = \frac{\lambda_{p}}{\lambda_{1}} \bigl\langle A^{T}Av,v\bigr\rangle\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle,$

et d'autre part, $\bigl( \bigr)$
$\alpha + \beta = \sum_{i=1}^{p} \frac{\lambda_{i}}{\lambda_{1}} + \frac{\lambda_{p}}{\lambda_{i}} v_{i}^{2}.$

La première inégalité donne donc

$\frac{\lambda_{p}}{\lambda_{1}} \bigl\langle A^{T}Av,v\bigr\rangle\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle \leq \frac{1}{4} \Bigl(\sum_{i=1}^{p}\bigl(\frac{\lambda_{i}}{\lambda_{1}} + \frac{\lambda_{p}}{\lambda_{i}}\bigr)v_{i}^{2}\Bigr)^{2} ,$

et, en multipliant par $\frac{\lambda_{1}}{\lambda_{p}} > 0$ (ce qui ne change pas le sens de l'inégalité) :

$\bigl\langle A^{T}Av,v\bigr\rangle\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle \leq \frac{1}{4} \frac{\lambda_{1}}{\lambda_{p}} \Bigl(\sum_{i=1}^{p}\bigl(\frac{\lambda_{i}}{\lambda_{1}} + \frac{\lambda_{p}}{\lambda_{i}}\bigr)v_{i}^{2}\Bigr)^{2} .$

$\square$

**Commentaire du correcteur.** La question est facile une fois le bon couple $(\alpha,\beta)$ trouvé, et
impossible sinon. La méthode pour le trouver : on regarde le membre de droite, qui contient $(\alpha+\beta)^{2}$ ;
la somme $\sum_{T}(\frac{\lambda_{i}}{\lambda1} + \frac{\lambda p}{\lambda_{i}})v_{i}^{2}$ se scinde naturellement en deux morceaux, l'un proportionnel à $\langle A^{T}Av,v\rangle$,
l'autre à $\langle(A A)^{-1}v,v\rangle$; il ne reste qu'à vérifier que le produit reconstitue le membre de gauche au
facteur $\lambda_{p}/\lambda_{1}$ près. Deux points de rigueur souvent oubliés : justifier $(A^{T}A)^{-1}e_{i} = \lambda_{i}^{-1}e_{i}$, et signaler
que la multiplication finale se fait par un réel strictement positif.

**Question 47**

**Stratégie.** Étude classique d'une fonction sur un segment : dérivée, tableau de variations, comparaison des valeurs aux bornes. La particularité — et l'élégance — de cette fonction est que ses deux
valeurs aux bornes coïncident.

**Rédaction.** La fonction $\psi : t \mapsto \frac{t}{\lambda_{1}} + \frac{\lambda_{p}}{t}$ est définie et dérivable sur $[\lambda_{1},\lambda_{p}] \subset \mathbb{R}_{+}^{\ast}$ (car $\lambda_{1} > 0$), et

$\prime 2$
$\psi (t) = \frac{1}{\lambda_{1}} - \frac{\lambda_{p}}{t^{2}} = \frac{t - \lambda_{1}\lambda_{p}}{\lambda_{1}t^{2}}.$

$\prime 2 \prime \ast \sqrt{\lambda_{1}\lambda_{p}}$
Sur $[\lambda_{1},\lambda_{p}]$, $\psi (t)$ e sign $- \lambda$ donc $\psi$ s'annule en $t =$ , qui appartient bien à
$\surd\frac{st du}{\lambda_{1}\lambda_{1}} \frac{e de t}{\lambda_{1}\lambda_{p}} \frac{1\lambda_{p},}{\lambda_{p}\lambda_{p}} \ast$
$[\lambda_{1},\lambda_{p}]$ (car $\lambda_{1} = \leq \surd \leq \surd = \lambda_{p}$). Ainsi $\psi$ est décroissante sur $[\lambda_{1},t ]$ et croissante
sur $[t^{\ast},\lambda_{p}]$ : son maximum sur le segment est atteint en l'une des bornes. Or

$\psi(\lambda_{1}) = 1 + \frac{\lambda_{p}}{\lambda_{1}}, \psi(\lambda_{p}) = \frac{\lambda_{p}}{\lambda_{1}} + 1.$

Les deux valeurs sont égales, donc

$max \psi = 1 + \frac{\lambda_{p}}{\lambda_{1}} = \frac{\lambda_{1} + \lambda_{p}}{\lambda_{1}},$ atteint en $t = \lambda_{1}$ et en $t = \lambda_{p}.$
$[\lambda1,\lambda p]$

$\square$

$\psi$
$()t$
$1 + c$
$\sqrt{c}$
$2$

$\frac{t}{\lambda_{1} \lambda_{p}}\sqrt{\lambda_{1}\lambda_{p}}$

**Figure 9** – La fonction $\psi(t) = \frac{t}{\lambda1} + \frac{\lambda p}{t}$ sur $[\lambda_{1}$ tracée r $\lambda_{1} = 1$ et $\lambda_{p} = 4$ (donc $c(A) = 4$) :
$\frac{,\lambda_{p}],}{c(A)} \frac{pou}{\lambda_{1}\lambda_{p}}$
elle décroît puis croît, atteint son minimum $2\surd$ en $\surd$ et son maximum $1 + c(A)$ aux deux
bornes. C'est cette valeur maximale qui majore chaque $\psi(\lambda_{i})$ à la question 48.

**Commentaire du correcteur.** Étude de fonction sans piège, mais qui demande de la précision :
justifier que le point critique appartient au segment (sinon la monotonie change), conclure que le
maximum est atteint en une borne parce que la fonction décroît puis croît, et remarquer que les
deux bornes donnent la même valeur — ce dernier point est la clé de la question 48, et le passer
sous silence donne une réponse ambiguë. Attention aussi au cas dégénéré $\lambda_{1} = \lambda_{p}$ : le segment est
réduit à un point, et la formule reste valable ( $\psi(\lambda_{1}) = 2 = 1 + 1$).

**Question 48**

**Stratégie.** Chaque $\lambda_{i}$ appartient à $[\lambda_{1},\lambda_{p}]$, donc $\frac{\lambda_{i}}{\lambda1} + \frac{\lambda p}{\lambda_{i}} = \psi(\lambda_{i})$ est majoré par $1+c(A)$ (question
47). On reporte dans la question 46, en reconnaissant $\sum_{i}^{2}v = \Vert v\Vert_{2}^{2}$ grâce à l'orthonormalité de la
base.

**Rédaction.** Pour tout $i \in \left[1,p\right]$, $\lambda_{1} \leq \lambda_{i} \leq \lambda_{p}$, donc $\lambda_{i} \in [\lambda_{1},\lambda_{p}]$ et, d'après la question 47,
$\frac{\lambda_{i}}{\lambda_{1}} + \frac{\lambda_{p}}{\lambda_{i}} = \psi(\lambda_{i}) \leq 1 + \frac{\lambda_{p}}{\lambda_{1}} = 1 + c(A).$

Comme $v_{i}^{2} \geq 0$, on peut sommer ces majorations pondérées :
$\sum_{i=1}^{p}\bigl(\frac{\lambda_{i}}{\lambda_{1}} + \frac{\lambda_{p}}{\lambda_{i}}\bigr)v_{i}^{2} \leq \bigl(1 + c(A)\bigr)\sum_{i=1}^{2}^{p}v_{i} = \bigl(1 + c(A)\bigr)\Vert v\Vert_{2}^{2},$

la dernière égalité venant de ce que $(e_{1},...,e_{p})$ est orthonormée. Les deux membres étant positifs,
on peut élever au carré, puis reporter dans la question 46 :
$\bigl\langle A^{T}Av,v\bigr\rangle\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle \leq \frac{1}{4} \cdot \frac{\lambda_{1}}{\lambda_{p}}\bigl(1 + c(A)\bigr)^{2}\Vert v\Vert_{2}^{4}.$

Comme $\frac{\lambda_{1}}{\lambda_{p}} = \frac{1}{c(A)}$, on obtient l'inégalité de Kantorovich :

$2$
$\bigl\langle A^{T}Av,v\bigr\rangle\bigl\langle(A^{T}A)^{-1}v,v\bigr\rangle \leq \frac{\bigl(c(A) + 1\bigr)}{4c(A)} \Vert v\Vert_{2}^{4}.$

$\square$

**Commentaire du correcteur.** Question de conclusion, courte mais où deux justifications doivent
apparaître : la positivité des $v_{i}^{2}$ (sans elle, on n'a pas le droit de sommer des majorations pondérées)
et l'identité $\sum_{i}^{2}v = \Vert v\Vert_{2}^{2}$, qui n'est vraie que parce que la base est **orthonormée**. Le passage au carré
demande aussi que les deux membres soient positifs, ce qui est le cas. Vérification : pour $c(A) = 1$
(toutes les valeurs propres égales), l'inégalité devient $\langle A^{T}Av,v\rangle\langle(A^{T}A)^{-1}v,v\rangle \leq \Vert v\Vert_{2}^{4}$, avec en fait
égalité — le cas le plus favorable, celui où la méthode du gradient converge en une étape.

**Question 49**

**Stratégie.** On développe le membre de droite en utilisant la bilinéarité et la symétrie du produit
scalaire $\Phi$ de la question 45, et l'égalité $A^{T}A\ell = A^{T}y$ qui définit $\ell$.

**Rédaction.** Par définition, $\ell = (A^{T}A)^{-1}A^{T}y$, donc

$A^{T}A\ell = A^{T}y.$

Notons $\Phi(x,z) = \langle A^{T}Ax,z\rangle$, produit scalaire d'après la question 45; en particulier $\Phi$ est bilinéaire
et symétrique. On développe :

$\Phi(x - \ell,x - \ell) = \Phi(x,x) - 2\Phi(x,\ell) + \Phi(\ell,\ell).$
Or $\Phi(x,\ell) = \langle A^{T}Ax,\ell\rangle = \Phi(\ell,x) = \langle A^{T}A\ell,x\rangle = \langle A^{T}y,x\rangle = \langle x,A^{T}y\rangle$ (par symétrie de $\Phi$ puis du
produit scalaire canonique). Donc
$\Phi(x - \ell,x - \ell) = \langle A^{T}Ax,x\rangle - 2\langle x,A^{T}y\rangle + \Phi(\ell,\ell) = f(x) + \Phi(\ell,\ell).$

Par ailleurs, en appliquant cette même relation $\Phi(\ell,\ell) = \langle A^{T}A\ell,\ell\rangle = \langle\ell,A^{T}y\rangle$ :

$f(\ell) = \langle A^{T}A\ell,\ell\rangle - 2\langle\ell,A^{T}y\rangle = \Phi(\ell,\ell) - 2\Phi(\ell,\ell) = -\Phi(\ell,\ell).$

En combinant les deux dernières égalités :

$f(x) - f(\ell) = f(x) + \Phi(\ell,\ell) = \bigl\langle A^{T}A(x - \ell), x - \ell\bigr\rangle.$

$\square$

**Remarque.** En particulier $f(x) - f(\ell) = \Vert A(x - \ell)\Vert_{2}^{2} \geq 0$ : $\ell$ est le minimum global de $f$, et c'est
le seul puisque $ker(A) = \{0\}$. Comme $\Vert Ax - y\Vert_{2}^{2} = f(x) + \langle y,y\rangle$, $\ell$ minimise aussi $x \mapsto \Vert Ax - y\Vert_{2}$
— ce qui sera repris à la question 52.

**Commentaire du correcteur.** Le calcul est purement formel, mais il faut manipuler $\langle A^{T}Ax,\ell\rangle$
et $\langle A^{T}A\ell,x\rangle$ comme des quantités égales : c'est la symétrie établie à la question 45, à citer. L'autre
écueil est de vouloir « vérifier » l'identité en développant les deux membres en coordonnées : c'est
beaucoup plus long et propice aux erreurs de signe. Le facteur $2$ devant $\langle x,A^{T}y\rangle$ dans la définition
de $f$ est exactement ce qui fait fonctionner l'identité : sans lui, la mise sous forme d'un carré serait
impossible.

**Question 50**

**Stratégie.** On pose $w_{k} = x_{k} -\ell$, de sorte que $d_{k} = A^{T}Aw_{k}$ et $x_{k+1} -\ell = w_{k} -t_{k}d_{k}$. On développe
$\Phi(w_{k} - t_{k}d_{k}, w_{k} - t_{k}d_{k})$ avec la valeur de $t_{k}$, ce qui fait apparaître un télescopage; il reste à
reconnaître $\Phi(w_{k},w_{k}) = \langle(A^{T}A)^{-1}d_{k},d_{k}\rangle$ pour factoriser.

**Rédaction.** Posons $S = A^{T}A$ (symétrique, inversible d'après la question 44) et $w_{k} = x_{k} - \ell$.
Comme $A^{T}y = S\ell$, on a

$d_{k} = Sx_{k} - A^{T}y = S(x_{k} - \ell) = Sw_{k},$ donc $w_{k} = S^{-1}d_{k},$

et $x_{k+1} - \ell = x_{k} - t_{k}d_{k} - \ell = w_{k} - t_{k}d_{k}$.
D'après la question 49 appliquée à $x = x_{k+1}$ puis à $x = x_{k}$, et en notant $\Phi(a,b) = \langle Sa,b\rangle$
(bilinéaire symétrique) :

$f(x_{k+1}) - f(\ell) = \Phi(w_{k} - t_{k}d_{k}, w_{k} - t_{k}d_{k})$
$= \Phi(w_{k},w_{k}) - 2t_{k}\Phi(w_{k},d_{k}) + t_{k}^{2}\Phi(d_{k},d_{k}).$

Or $\Phi(w_{k},d_{k}) = \langle Sw_{k},d_{k}\rangle = \langle d_{k},d_{k}\rangle = \Vert d_{k}\Vert_{2}^{2}$, et $\Phi(d_{k},d_{k}) = \langle Sd_{k},d_{k}\rangle$, qui est strictement positif
$2$
car $d_{k} /= 0$ et $\Phi$ est un produit scalaire (question 45) : la définition de $t_{k} = \frac{\Vert d_{k}\Vert_{2}}{\langle Sd_{k},d_{k}\rangle}$ a bien un sens.

Il vient

$4 4 4$
$f(x_{k+1}) - f(\ell) = \Phi(w_{k},w_{k}) - 2\frac{\Vert d_{k}\Vert_{2}}{\langle Sd_{k},d_{k}\rangle} + \frac{\Vert d_{k}\Vert_{2}}{\langle Sd_{k},d_{k}\rangle^{2}}\langle Sd_{k},d_{k}\rangle = \Phi(w_{k},w_{k}) - \frac{\Vert d_{k}\Vert_{2}}{\langle Sd_{k},d_{k}\rangle}.$

Enfin, avec $w_{k} = S^{-1}d_{k}$ et la symétrie du produit scalaire canonique,

$\Phi(w_{k},w_{k}) = \langle Sw_{k},w_{k}\rangle = \langle d_{k},S^{-1}d_{k}\rangle = \bigl\langle S^{-1}d_{k},d_{k}\bigr\rangle,$

quantité elle aussi strictement positive : en effet $\langle S^{-1}d_{k},d_{k}\rangle = \Phi(w_{k},w_{k}) = \Vert Aw_{k}\Vert_{2}^{2}$ et $w_{k} = S^{-1}d_{k} /=$
$0$ car $d_{k} /= 0$, donc $Aw_{k} /= 0$ puisque $ker(A) = \{0\}$ (question 44). On peut donc la mettre en facteur :

$f(x_{k+1}) - f(\ell) = \bigl\langle S^{-1}d_{k},d_{k}\bigr\rangle\bigl(1 - \frac{\Vert d_{k}\Vert_{2}}{\langle Sd_{k},d_{k}\rangle\langle S^{-1}d_{k},d_{k}\rangle}^{4}\bigr),$

et comme $\langle S^{-1}d_{k},d_{k}\rangle = \Phi(w_{k},w_{k}) = f(x_{k}) - f(\ell)$ (question 49 appliquée à $x = x_{k}$) :

$f(x_{k+1}) - f(\ell) = \bigl(f(x_{k}) - f(\ell)\bigr)\Bigl(1 - \frac{\Vert d_{k}\Vert_{2}}{\bigl\langle A^{T}Ad ,d \bigr\rangle\bigl\langle(A^{T}A)^{-1}d ,d \bigr\rangle}_{k k k k}^{4}\Bigr).$

$\square$

**Remarque.** Le pas $t_{k}$ n'est pas choisi au hasard : c'est celui qui minimise $t \mapsto f(x_{k} -td_{k})$ (trinôme
du second degré en $t$ de coefficient dominant $\langle Sd_{k},d_{k}\rangle > 0$). On vérifie de plus que $\langle d_{k+1},d_{k}\rangle =$
$\Vert d_{k}\Vert_{2}^{2} - t_{k}\langle Sd_{k},d_{k}\rangle = 0$ : deux directions de descente consécutives sont orthogonales, d'où l'allure
en zigzag de la trajectoire.

$x_{0}$

$x_{2}$

lignes de niveau de $f$
$\ell$
$x_{1}$

**Figure 10** – Méthode du gradient à pas optimal pour $A^{T}A = Diag_{2,2}(1,4)$ (donc $c(A) = 4$) :
les lignes de niveau de $f$ sont des ellipses centrées en $\ell$, et deux déplacements consécutifs sont
orthogonaux. Plus $c(A)$ est grand, plus les ellipses sont allongées et plus le zigzag est lent : c'est
exactement ce que quantifie le facteur $\bigl(\frac{c A -1}{c A +1}^{\left( \right)}\bigr)^{2}$ de la question 51.

**Commentaire du correcteur.** La question demande un calcul soigné, où trois justifications sont
exigibles et rarement toutes présentes : (i) $d_{k} = S(x_{k}-\ell)$, qui vient de $A^{T}y = S\ell$; (ii) $\langle Sd_{k},d_{k}\rangle > 0$,
sans quoi $t_{k}$ n'est pas défini; (iii) $\langle S^{-1}d_{k},d_{k}\rangle > 0$, sans quoi la factorisation finale est illicite. L'astuce
centrale est de remarquer que $\Phi(w_{k},w_{k}) = \langle S^{-1}d_{k},d_{k}\rangle$, ce qui fait apparaître le second facteur du
dénominateur : sans elle, on obtient une formule correcte mais qui ne ressemble pas à celle de l'énoncé.

**Question 51**

**Stratégie.** L'inégalité de gauche s'obtient en minorant chaque $\lambda_{i}$ par $\lambda_{1}$ dans l'expression de
$\langle S(x_{k} -\ell),x_{k} -\ell\rangle$ en coordonnées. Celle de droite s'obtient en majorant le facteur de la question 50
grâce à Kantorovich (question 48), puis par récurrence.

**Rédaction.** Inégalité de gauche. Décomposons $x_{k} - \ell = \sum_{i=1}^{p} \gamma_{i}e_{i}$ dans la base orthonormée $(e_{i})$.
Alors, comme à la question 46,

$p$
$f(x_{k}) - f(\ell) = \bigl\langle A^{T}A(x_{k} - \ell),x_{k} - \ell\bigr\rangle = \sum_{i=1}^{p}\lambda_{i}\gamma_{i}^{2} \geq \lambda_{1} \sum_{i=1}^{2}\gamma_{i} = \lambda_{1}\Vert x_{k} - \ell\Vert_{2}^{2},$

en utilisant $\lambda_{i} \geq \lambda_{1}$ et $\gamma_{i}^{2} \geq 0$, puis l'orthonormalité de la base.

Inégalité de droite. Appliquons l'inégalité de Kantorovich (question 48) au vecteur $v = d_{k}$ (non
nul par hypothèse) :

$\bigl\langle A^{T}Ad_{k},d_{k}\bigr\rangle\bigl\langle(A^{T}A)^{-1}d_{k},d_{k}\bigr\rangle \leq \frac{(c(A) + 1)^{2}}{4c(A)}\Vert d_{k}\Vert_{2}^{4}.$

Les deux membres sont strictement positifs (question 50), donc en passant aux inverses et en multipliant par $\Vert d_{k}\Vert_{2}^{4} > 0$ :

$4$
$\frac{\Vert d_{k}\Vert_{2}}{\bigl\langle A^{T}Ad ,d \bigr\rangle\bigl\langle(A^{T}A)^{-1}d ,d \bigr\rangle} \geq \frac{4c(A)}{(c(A) + 1)^{2}}.$

$k k k k$

Par conséquent, le facteur apparaissant à la question 50 vérifie

$0 \leq 1- \frac{\Vert d_{k}\Vert_{2}}{\langle A^{T}Ad_{k},d_{k}\rangle\langle(A^{T}A)^{-1}d_{k},d_{k}\rangle}^{4} \leq 1- \frac{4c(A)}{(c(A) + 1)^{2}} = \frac{(c(A) + 1)^{2} - 4c(A)}{(c(A) + 1)^{2}} = \bigl(\frac{c(A) - 1}{c(A) + 1}\bigr)^{2} ,$

la minoration par $0$ venant de ce que $f(x_{k+1}) - f(\ell) = \Vert A(x_{k+1} - \ell)\Vert_{2}^{2} \geq 0$ et $f(x_{k}) - f(\ell) > 0$
(question 50 : cette quantité vaut $\langle S^{-1}d_{k},d_{k}\rangle > 0$). Comme $f(x_{k}) - f(\ell) \geq 0$, la question 50 donne

$f(x_{k+1}) - f(\ell) \leq \bigl(f(x_{k}) - f(\ell)\bigr)\bigl(\frac{c(A) - 1}{c(A) + 1}\bigr)^{2} .$

$N_{0}$ otons $q = \Bigl(\frac{c A -1}{c A +1}^{\left( \right)}\Bigr)^{2}$. Une récurrence immédiate sur $k$ (la proprié $t_{k}$ é étant vraie pour $k = 0$ où

$q = 1$, et l'hérédité résultant de l'inégalité ci-dessus, multipliée par $q \geq 0$) donne

$f(x_{k}) - f(\ell) \leq \bigl(f(x_{0}) - f(\ell)\bigr)q^{k} = \bigl(f(x_{0}) - f(\ell)\bigr)\bigl(\frac{c(A) - 1}{c(A) + 1}\bigr)^{2k} .$

En rassemblant :

$\lambda_{1}\Vert x_{k} - \ell\Vert_{2}^{2} \leq f(x_{k}) - f(\ell) \leq \bigl(f(x_{0}) - f(\ell)\bigr)\bigl(\frac{c(A) - 1}{c(A) + 1}\bigr)^{2k} .$

$\square$

**Commentaire du correcteur.** La question superpose trois mécanismes et chacun peut faire
chuter. (i) À gauche, il faut passer en coordonnées dans la base orthonormée et minorer par la
plus petite valeur propre — ici $\lambda_{1}$, car la partie E range les valeurs propres dans l'ordre croissant,
à l'inverse de la partie D. Confondre les deux conventions est l'erreur la plus coûteuse du sujet.
(ii) Le passage à l'inverse dans une inégalité exige la stricte positivité des deux membres : elle
doit être établie, pas supposée. (iii) La récurrence finale ne peut être menée que si l'on sait que
$f(x_{k}) - f(\ell) \geq 0$, faute de quoi multiplier une inégalité par cette quantité en changerait le sens. Le
calcul $1 - \frac{4c}{(c+1)^{2}} = \bigl(\frac{c-1}{c+1}\bigr)^{2}$ est une identité remarquable qu'il vaut mieux écrire en entier.

**Question 52**

**Stratégie.** L'encadrement de la question 51 donne une majoration géométrique de $\Vert x_{k} -\ell\Vert_{2}^{2}$, avec
une raison strictement inférieure à $1$ car $c(A) \geq 1$; le théorème d'encadrement conclut, et le critère
admis en fin de partie B traduit cette convergence de normes en convergence de la suite de matrices
colonnes. Pour le second point, on repart de la reformulation $\Vert Ax - y\Vert_{2}^{2} = f(x) + \langle y,y\rangle$ donnée en
tête de partie.

**Rédaction.** Convergence. On a $\lambda_{p} \geq \lambda_{1} > 0$, donc $c(A) = \lambda_{p}/\lambda_{1} \geq 1$ et

$0 \leq \frac{c(A) - 1}{c(A) + 1} < 1,$

(le numérateur est positif et strictement plus petit que le dénominateur, car $c(A) + 1 > c(A) - 1$).
Donc $q = \bigl(\frac{c A -1}{c A +1}^{\left( \right)}\bigr)^{2} \in [0,1[$ et $q^{k} -_{k}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$.

D'après la question 51, pour tout $k$,

$0 \leq \Vert x_{k} - \ell\Vert_{2}^{2} \leq \frac{f(x_{0}) - f(\ell)}{\lambda_{1}} q^{k},$

où $\lambda_{1} > 0$ et $f(x_{0}) - f(\ell) \geq 0$. Le membre de droite tend vers $0$; par le théorème d'encadrement,
l $\Vert$ a $x_{k}$ fin$-$ d $\ell$ e $\Vert_{2}^{2}$ la $\rightarrow$ pa $0$ r,tideoBnc, a $\Vert$ p $xp_{k}$ l$-$ iqu $\ell$ é $\Vert_{2}$ a $\rightarrow$ ux $0$ m(actornicteinsuciotléondneelsadreac $\mathcal{M}$ ine ca $(\mathbb{R}$ rr$)$ é,eceenci $0$ é)q.uDiv'aauptrèàs le critère admis à

$p,1$

$k_{\rightarrow}lim_{+\infty}x_{k} = \ell.$

$\ell$ minimise $x \mapsto \Vert Ax - y\Vert_{2}$. D'après la relation rappelée en tête de la partie E, pour tout
$x \in \mathcal{M}_{p,1}(\mathbb{R})$,
$\Vert Ax - y\Vert_{2}^{2} = \bigl\langle A^{T}Ax,x\bigr\rangle - 2\bigl\langle x,A^{T}y\bigr\rangle + \langle y,y\rangle = f(x) + \langle y,y\rangle.$

Or la question 49 donne $f(x) - f(\ell) = \langle A^{T}A(x - \ell),x - \ell\rangle = \Vert A(x - \ell)\Vert_{2}^{2} \geq 0$, donc $f(\ell) \leq f(x)$
pour tout $x$. En ajoutant la constante $\langle y,y\rangle$ et en prenant la racine carrée (fonction croissante sur
$\mathbb{R}^{+}$) :
$\Vert A\ell - y\Vert_{2} \leq \Vert Ax - y\Vert_{2}$ pour tout $x \in \mathcal{M}_{p,1}(\mathbb{R}),$

et le minimum est atteint en $x = \ell$ :

$\Vert A\ell - y\Vert_{2} = min \Vert Ax - y\Vert_{2}.$
$x\in\mathcal{M}p,1(\mathbb{R})$

$\square$

**Remarque.** On retrouve bien la question 33 : ici $rg(A) = p$ (car $kerA = \{0\}$), et $\ell = (A^{T}A)^{-1}A^{T}y$
est exactement le vecteur $b$ de cette question. La partie E en donne une méthode de calcul approché
—géoumtiélteriqquuaendde $p$ raeisstognra $\bigl(n_{\frac{c A -1}{c A +1}^{\left(}}d_{\right)}$ et l $\bigr)$' $i_{2}$ nv: edr'saiuotnadnte p $A$ l $u^{T}$ s $A$ ratrpoipdecoqûuteelueseco—ndditoionntnlaemveitnetss $c$ e $(A$ de$)$ ecsotnvperrogcehnecdeees $1$ t.

**Commentaire du correcteur.** Question de clôture, qui récompense la rigueur sur trois points.
(i) Justifier $c(A) \geq 1$ (conséquence de l'ordre croissant des $\lambda_{i}$) puis $0 \leq \frac{c-1}{c+1} < 1$ : sans cette stricte
inégalité, la suite géométrique ne tend pas vers $0$ et tout s'effondre. (ii) Diviser par $\lambda_{1}$ suppose
$\lambda_{1} > 0$, hypothèse propre à la partie E. (iii) Conclure sur la convergence de la suite de matrices
exige d'invoquer le critère admis en fin de partie B — c'est là l'unique endroit du sujet où la partie
B sert à la partie E, et c'est sans doute pour cela que l'énoncé l'a placé. Le second point peut
aussi se traiter en invoquant la question 32 (les équations normales $A^{T}A\ell = A^{T}y$ sont vérifiées par
construction de $\ell$); la voie directe présentée ici a l'avantage de ne rien emprunter à la partie D
au-delà de ce que l'énoncé rappelle.

**Bilan.** Les 52 questions du sujet sont traitées. Le sujet est remarquable par sa cohérence : un unique
théorème — le projeté orthogonal sur un sous-espace de dimension finie est l'élément le plus proche
— traverse les cinq parties sous cinq déguisements (distance à un plan de $\mathcal{M}_{4,1}(\mathbb{R})$, somme partielle
de Fourier, régression polynomiale, équations normales, pseudo-inverse de la SVD). Trois résultats
sont réutilisés partout et méritent d'être retenus tels quels :
— $\Vert Ax\Vert_{2}^{2} = x^{T}A^{T}Ax$, d'où $ker(A^{T}A) = ker(A)$ et $rg(A^{T}A) = rg(A)$ (question 28);
— la caractérisation « $x$ minimise $\Vert Ax - y\Vert_{2} \Leftarrow\Rightarrow A^{T}Ax = A^{T}y$ » (question 32);
— le théorème de Pythagore, qui règle à lui seul les questions 30, 41 et 43.
