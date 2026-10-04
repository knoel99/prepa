# Corrigé — Épreuve de Mathématiques

Concours ATS, session 2026 — filière ATS

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme de la filière et sur les pièges intrinsèques de
la question, jamais sur une statistique ou une remarque de jury. Aucune donnée de correction réelle
n'y figure.

**Thème et fil directeur.** L'épreuve est un quatre-quarts très classique dans sa forme (quatre exercices indépendants, trois heures, calculatrice interdite) mais dont trois des quatre exercices vont
nettement plus loin que le simple exercice d'application. Le fil réel qui les relie est celui de l'approximation : approcher une fonction discontinue par un polynôme trigonométrique (exercice 1),
approcher la $n$-ième puissance d'une matrice par une formule close (exercice 2), approcher un point
du cercle par une orbite de rotation (exercice 3), approcher le nombre $e$ par deux suites de vitesses très différentes (exercice 4). L'exercice 1 est de loin le plus long et le plus structurant : sa
partie A est un calcul de série de Fourier de manuel (fonction en dents de scie, série $\sum1/n^{2}$, série
$\sum(-1)^{p}/(2p+1)$), tandis que sa partie B, beaucoup plus ambitieuse, localise tous les points critiques
de la somme partielle $S_{n}$ et en détermine la nature — c'est l'ossature analytique du phénomène de
Gibbs, même si l'énoncé ne prononce jamais ce nom. L'exercice 2 est une réduction de la matrice
$J - I_{3}$ menée deux fois : par diagonalisation, puis par binôme de Newton, avant application à un
système récurrent linéaire. L'exercice 3 étudie la rotation $z \mapsto \lambda z$ du plan complexe et oppose le
cas rationnel (orbite périodique, racines de l'unité) au cas irrationnel (orbite dense, non périodique).
L'exercice 4 construit $e$ par deux chemins — la série $\sum1/k!$ via des intégrales $\int_{0}^{1} t^{n}e^{-t}dt$, et la
suite $(1 + 1/n)^{n}$ via un développement limité — puis compare rigoureusement leurs vitesses de
convergence.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé se déduit de la
structure du sujet et du coût de chaque bloc :
— Les quatre exercices sont totalement indépendants. En trois heures sans calculatrice, la stratégie
payante est de sécuriser d'abord tout ce qui est court et sûr : l'exercice 2 en entier (le plus
rentable : six questions très guidées, aucun piège de fond), l'exercice 3 parties A et B (questions
de deux lignes), puis l'exercice 1 partie A.
— L'exercice 4 vient ensuite : sa partie A est longue mais mécanique (suites adjacentes, intégration
par parties, récurrence), sa partie B tient en cinq lignes de développement limité, sa partie C se
déduit directement de A et B.
— L'exercice 1 partie B est le morceau le plus coûteux de l'épreuve : onze questions enchaînées (8 à
15) dont chacune réutilise la précédente. Il ne faut l'attaquer qu'une fois le reste engrangé, mais
il ne faut pas non plus le sacrifier : les questions 8, 9 et 10 sont en réalité très abordables (somme
géométrique complexe, résolution d'équations trigonométriques élémentaires) et rapportent autant que des questions faciles ailleurs.
— Dépendances internes à connaître : la question 13(a) (réécriture de $S_{n}^{\prime}$ sous forme $N/D$) commande toutes les questions 13(b), 14 et 15; l'énoncé renvoie d'ailleurs deux fois à « la question
6.(b) » là où il faut manifestement lire 13.(b) — signaler cette coquille sur la copie et poursuivre
est la bonne conduite. De même, en exercice 2, la question 3(f) dépend en cascade de 3(c), 3(d)
et 3(e).

— Questions les plus coûteuses en temps : 1.15 (cinq sous-questions de calcul trigonométrique),
1.7(b) et 3.15 (rédaction de code), 4.A.3 (chaîne de cinq sous-questions). Questions les plus
rentables : 2.1 à 2.3(c), 3.1 à 3.7, 4.A.1.
— Deux questions demandent un dessin (1.1 et 3.4) : ne pas les bâcler, un graphe faux ou absent
coûte autant qu'un calcul manqué et ces deux figures sont, elles, immédiates.
## Exercice 1 — Partie A : calcul de la série de Fourier de $f$

On note $f$ la fonction $2\pi$-périodique impaire définie par $f(t) = \frac{\pi - t}{2}$ pour $t \in]0,\pi[$ et $f(0) = 0$, et

$S(t) = a_{0} + \sum_{k=1}^{+\infty}\bigl(a_{k} cos(kt) + b_{k} sin(kt)\bigr), S_{n}(t) = a_{0} + \sum_{k=1}^{n}\bigl(a_{k} cos(kt) + b_{k} sin(kt)\bigr),$

avec les conventions usuelles $a_{0} = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t)dt$, $a_{n} = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t)cos(nt)dt$, $b_{n} = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t)sin(nt)dt$
pour $n \geqslant 1$.

**Question 1**

**Stratégie.** On détermine d'abord l'expression de $f$ sur un intervalle de longueur $2\pi$ complet —
l'énoncé n'en donne qu'une moitié —, puis on recopie ce motif par périodicité sur $[-4\pi,4\pi]$.
**Rédaction.** Soit $t \in] - \pi,0[$. Alors $-t \in]0,\pi[$ et, $f$ étant impaire,

$f(t) = -f(-t) = -\frac{\pi - (-t)}{2} = -\frac{\pi + t}{2}.$

Or pour $t \in]\pi,2\pi[$ on a $t - 2\pi \in] - \pi,0[$, donc par $2\pi$-périodicité

$f(t) = f(t - 2\pi) = -\frac{\pi + (t - 2\pi)}{2} = -\frac{t - \pi}{2} = \frac{\pi - t}{2}.$

Ainsi la même formule vaut sur tout $]0,2\pi[$ :

$f(t) = \frac{\pi - t}{2}$ pour $t \in]0,2\pi[, f(0) = 0, f 2\pi$-périodique$.$

Le graphe est donc une dent de scie : sur chaque intervalle $]2k\pi,2(k + 1)\pi[$, $f$ décroît affinement de
$\pi/2$ (limite à droite en $2k\pi$) à $-\pi/2$ (limite à gauche en $2(k + 1)\pi$), et $f(2k\pi) = 0$. En particulier
$f$ est continue en $\pi$ (où elle vaut $0$) et présente en chaque point de $2\pi\mathbb{Z}$ un saut d'amplitude $\pi$, la
valeur prise étant exactement la demi-somme des limites latérales.

$y$

$\frac{\pi}{2}$

$\frac{f(2k\pi) = 0}{-4\pi -3\pi -2\pi -\pi \pi 2\pi 3\pi 4\pi}$
$t$

$-\frac{\pi}{2}$

$\square$

**Commentaire du correcteur.** Le piège est de tracer $f$ uniquement à partir de la formule
donnée sur $]0,\pi[$ et de la symétrie impaire, en laissant $]\pi,2\pi[$ vide ou en y prolongeant par une pente

inversée : on obtient alors un graphe « en toit » (triangulaire) au lieu d'une dent de scie, et toute
la suite du sujet devient incompréhensible (une fonction paire n'aurait pas de coefficients $b_{n}$). Deux
réflexes distinguent une réponse complète : (i) écrire explicitement $f$ sur $] - \pi,0[$ avant de conclure,
(ii) marquer les points de discontinuité par des cercles vides et la valeur $f(2k\pi) = 0$ par un point
plein. Enfin, la fonction est bien continue en $\pi$ : l'affirmer sans vérifier est une chance, le vérifier est
une preuve.

**Question 2**

**Stratégie.** Parité de l'intégrande : le produit d'une fonction impaire par une fonction paire est
impair, et l'intégrale d'une fonction impaire sur un segment symétrique est nulle.
pcoanirt **R** ein, **é** u $g$ **d** $e_{n}$ **a** $($ p **c**$-$ a **t** r $t$ **io**$)$ m **n** $=$ o**.** rPc $f$ eo $($ au$-$ ur $t$ x$)nc$ e $o$ t $\in s$ b $(-\mathbb{N}$ o $r^{\ast}n$ n, $t$ é$)$ peo $=$ ssuor$-$ n $[$ s $f-(g\pi t^{n}),(\pi cto)]$, $s=(gntf)$ y $(t=$ e$)$ s $c$ t$-o$ i $s$ n $g(t_{n}n$ é $(t$ g $t\right)$ r.aC:blo $ge_{n}$ memteset $f$ imepsatiriem.pLaairefoentct $t$ io $\mapsto$ n $fco$ é $s$ t $($ a $n$ n $t$ t$)$

$n$
$a_{n} = \frac{1}{\pi} \int_{-\pi}^{\pi} g_{n}(t)dt = 0.$

Pour $n = 0$, le même argument appliqué à $f$ elle-même (impaire) donne $a_{0} = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t)dt = 0$.

$\forall n \in \mathbb{N}, a_{n} = 0.$

$\square$
**Commentaire du correcteur.** La question demande $a_{n} = 0$ pour tout $n \in \mathbb{N}$, donc $n = 0$
compris : oublier le cas $a_{0}$, dont la définition n'est pas la même que celle des $a_{n}$ ( $n \geqslant 1$) à cause
du facteur $\frac{1}{2\pi}$, est l'omission la plus fréquente. Deuxième point de rigueur : l'argument de parité
n'a de sens que si l'on intègre sur un intervalle symétrique $[-\pi,\pi]$; un candidat qui écrirait les
coefficients sous la forme $\frac{1}{\pi} \int_{0}^{2\pi}$ (autre choix licite de période) ne pourrait plus invoquer la parité
directement. Enfin, la valeur $f(0) = 0$ en un point isolé ne change aucune intégrale : inutile de
s'en préoccuper, mais le signaler d'une incise montre qu'on a compris que $f$ n'est définie qu'« à un
ensemble négligeable près » pour ce calcul.

**Question 3**

**Stratégie.** (a) Intégration par parties, en dérivant $x$ et en primitivant $sin(nx)$. (b) Réécrire $b_{n}$
à l'aide de la parité (l'intégrande $f(t)sin(nt)$ est paire), puis découper l'intégrale en un morceau
élémentaire et le morceau calculé en (a).
**Rédaction (a).** Soit $n \geqslant 1$. Les fonctions $x \mapsto x$ et $x \mapsto -\frac{cos(nx)}{n}$ sont de classe $\mathcal{C}^{1}$ sur $[0,\pi]$,
donc

$\int_{0}^{\pi} xsin(nx)dx = \Bigl[-\frac{xcos(nx)}{n}\Bigr]_{0}^{\pi} + \frac{1}{n} \int_{0}^{\pi} cos(nx)dx = -\frac{\pi cos(n\pi)}{n} + \frac{1}{n}\Bigl[\frac{sin(nx)}{n}\Bigr]_{0}^{\pi}.$

Or $sin(n\pi) = sin(0) = 0$ et $cos(n\pi) = (-1)^{n}$, d'où

$\int_{0}^{\pi} xsin(nx)dx = -\frac{\pi(-1)^{n}}{n}$

$\square$

**Rédaction (b).** La fonction $t \mapsto f(t)sin(nt)$ est paire (produit de deux fonctions impaires),
donc
$b_{n} = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t)sin(nt)dt = \frac{2}{\pi} \int_{0}^{\pi} f(t)sin(nt)dt = \frac{2}{\pi} \int_{0}^{\pi} \frac{\pi - t}{2} sin(nt)dt,$

soit, en développant, $\bigl( \bigr)$
$b_{n} = \frac{1}{\pi} \pi \int_{0}^{\pi} sin(nt)dt - \int_{0}^{\pi} tsin(nt)dt .$

D'une part $\int_{0}^{\pi} sin(nt)dt = \Bigl[-\frac{cos(nt)}{n}\Bigr]_{0}^{\pi} = \frac{1 - (-1)^{n}}{n}$, d'autre part la question (a) donne

$\int_{0}^{\pi} tsin(nt)dt = -\frac{\pi(-1)^{n}}{n}$. Donc

$b_{n} = \frac{1}{\pi} \bigl(\pi \frac{1 - (-1)^{n}}{n} + \frac{\pi(-1)^{n}}{n}\bigr) = \frac{1}{n}\bigl(1 - (-1)^{n} + (-1)^{n}\bigr) = \frac{1}{n}.$

$\forall n \geqslant 1, b_{n} = \frac{1}{n}$

$\square$

**Commentaire du correcteur.** Le résultat est d'une simplicité suspecte, et c'est précisément ce
qui rend la question sélective : les deux termes $-(-1)^{n}$ et $+(-1)^{n}$ se détruisent exactement, si bien
qu'une erreur de signe dans l'un des deux calculs produit $b_{n} = \frac{1-2(-1)^{n}}{n \pi}$, résultat non nul mais faux,
que rien ne signale ensuite. Il faut donc vérifier : pour $n = 1$, $b_{1} = \frac{2}{\pi} \int_{0} \frac{\pi-t}{2} sintdt = \frac{1}{\pi}(\pi\cdot2-\pi) = 1$,
conforme. Autre erreur classique : passer de $\int_{-\pi}^{\pi}$ à $2\int_{0}^{\pi}$ sans justifier la parité de l'intégrande (et
non de $f$). Enfin, la série de Fourier obtenue, $\sum_{k\geqslant1} \frac{sin(kt)}{k}$, est l'exemple de référence de la série de
Fourier d'une dent de scie : la reconnaître est un gage de confiance pour la suite.

**Question 4**

**Stratégie.** On invoque le théorème de Dirichlet de convergence ponctuelle, après avoir vérifié
ses hypothèses (périodicité, régularité $\mathcal{C}^{1}$ par morceaux), puis on identifie la limite en chaque point
en distinguant les points de continuité des points de saut.
**Rédaction.** Théorème de Dirichlet. Soit $g$ une fonction $2\pi$-périodique et de classe $\mathcal{C}^{1}$ par morceaux sur $\mathbb{R}$. Alors sa série de Fourier converge en tout point $t \in \mathbb{R}$, et

$S_{g}(t) = \frac{g(t^{+}) + g(t^{-})}{2},$

où $g(t^{\pm})$ désignent les limites à droite et à gauche de $g$ en $t$. En particulier, en tout point où $g$ est
continue, $S_{g}(t) = g(t)$.
Vérification des hypothèses. $f$ est $2\pi$-périodique par construction. Sur $]0,2\pi[$ elle coïncide avec
la fonction affine $t \mapsto \frac{\pi-t}{2}$, qui est de classe $\mathcal{C}^{\infty}$ ; $f$ admet en $0^{+}$ la limite $\pi/2$ et en $(2\pi)^{-}$ la limite
$-\pi/2$, ainsi qu'une dérivée constante $-\frac{1}{2}$ admettant des limites finies aux bornes. Donc $f$ est $\mathcal{C}^{1}$ par
morceaux sur $\mathbb{R}$, avec pour seuls points de discontinuité les éléments de $2\pi\mathbb{Z}$.
Conclusion. La série de Fourier de $f$ converge en tout point. Pour $t \in/ 2\pi\mathbb{Z}$, $f$ est continue en $t$
et $S(t) = f(t)$. Pour $t = 2k\pi$,

$\frac{\pi}{2} \frac{\pi}{2}$
$S(2k\pi) = \frac{f(0^{+}) + f(0^{-})}{2} = \frac{+ \bigl(- \bigr)}{2} = 0 = f(2k\pi),$

puisque l'énoncé a précisément régularisé $f$ en posant $f(0) = 0$. Finalement

la série de Fourier de $f$ converge en tout point de $\mathbb{R}$ et $\forall t \in \mathbb{R}, S(t) = f(t).$

$\square$

**Commentaire du correcteur.** L'énoncé exige explicitement d'« énoncer le théorème utilisé
» : une réponse qui se contente d'affirmer « $S = f$ » perd l'essentiel des points, même juste. Trois
fautes typiques. Primo, invoquer le théorème de convergence normale (dit de Dirichlet « fort ») : il

exige $f$ continue et $\mathcal{C}^{1}$ par morceaux, ce qui est faux ici — la série $\sum \frac{sin(kt)}{k}$ ne converge d'ailleurs
pas normalement, puisque $\sum \frac{1}{k}$ diverge. Secundo, oublier de traiter les points de $2\pi\mathbb{Z}$; c'est là que
le théorème dit quelque chose de non trivial et que la « régularisation » $f(0) = 0$ prend son sens :
l'énoncé n'a pas posé $f(0) = 0$ par hasard. Tertio, conclure « $S = f$ partout » sans le justifier point
par point. Une copie complète signale que la convergence est simple mais non uniforme au voisinage
de $0$ — ce que la partie B va précisément quantifier.

**Question 5**

rela **S** ti **t** o **r** n **a** $S$ **té** $($ **g** $t)$ **ie** $=$**.** $f$ (a $($) $t)$ Ddiescluatqeruessetlioonn l4aapuapriotéintde $t =k \pi$ et$/2$ uetitliisnejrec $s$ t $i$ e $n$ r $\bigl(\frac{\pi}{2}$ (a $+$). $p\pi\bigr) = (-1)^{p}$. (b) Évaluer la

**Rédaction (a).** Soit $k \in \mathbb{N}^{\ast}$. $\ast \bigl( \bigr)$
— Si $k$ est pair, $k = 2p$ avec $p \in \mathbb{N}$ , alors $sin \frac{k\pi}{2} = sin(p\pi) = 0$. $\bigl( \bigr) \bigl( \bigr)$
— Si $k$ est impair, $k = 2p + 1$ avec $p \in \mathbb{N}$, alors $\frac{k\pi}{2} = \frac{\pi}{2} + p\pi$, d'où $sin \frac{k\pi}{2} = sin \frac{\pi}{2} cos(p\pi) +$
$cos\bigl(\frac{\pi}{2}\bigr)sin(p\pi) = (-1)^{p}$. Or $p = \frac{k-1}{2}$, donc $sin\bigl(\frac{k\pi}{2}\bigr) = (-1)^{\frac{k-1}{2}}$.

$sin\Bigl(_{\frac{k\pi}{2}}\Bigr) = \Bigl\{(-1)^{\frac{k-1}{2}}$ si $k$ est impair,

$0$ si $k$ est pair.

$\square$
**Rédaction (b).** D'après les questions 2, 3 et 4, pour tout $t \in \mathbb{R}$, $S(t) = \sum_{k\geqslant1} \frac{sin(kt)}{k} = f(t)$. En
$kt == 2\frac{\pi}{2}p$, $+$ qu $1$ i acponptarritbiuenetntà:$]0,\pi[$, $f\bigl(\frac{\pi}{2}\bigr) = \frac{\pi-}{2}^{\frac{\pi}{2}} = \frac{\pi}{4}$. Par ailleurs, d'après (a), seuls les indices impairs

$S\Bigl(\frac{\pi}{2}\Bigr) = \sum_{k=1}^{+\infty} \frac{1}{k} sin\Bigl(\frac{k\pi}{2}\Bigr) = \sum_{p=0}^{+\infty} \frac{(-1)^{p}}{2p + 1}.$

(La série de gauche converge d'après la question 4, donc la série extraite obtenue en supprimant les
termes nuls converge et a même somme.) On en déduit

$S\Bigl(\frac{\pi}{2}\Bigr) = \frac{\pi}{4}$ et $\sum_{p=0}^{+\infty} \frac{(-1)^{p}}{2p + 1} = \frac{\pi}{4}$

$\square$

**Commentaire du correcteur.** C'est la formule de Leibniz–Madhava, et le correcteur attend
qu'on justifie pourquoi $S(\pi/2) = f(\pi/2)$ : parce que $\pi/2 \in/ 2\pi\mathbb{Z}$, donc $f$ y est continue. Écrire
directement « $S(\pi/2) = \pi/4$ » sans ce mot de justification revient à utiliser un théorème sans en
vérifier l'hypothèse. Piège de calcul : dans $(-1)^{(k-1)/2}$, l'exposant n'a de sens que pour $k$ impair
— l'écrire sans restriction est une faute de forme. Piège de sommation : le passage de $\sum_{k}$ à $\sum_{p}$
n'est pas une simple réindexation, c'est une extraction de sous-suite de sommes partielles; elle est
légitime ici uniquement parce que la série initiale converge. Une copie qui le mentionne d'une phrase
se distingue nettement.

**Question 6**

**Stratégie.** Énoncer l'identité de Parseval avec la convention de coefficients du sujet, calculer
$\frac{1}{2\pi} \int_{-\pi}^{\pi} f^{2}$, puis identifier.

**Rédaction.** Hypothèses de l'identité de Parseval. Il suffit que $f$ soit $2\pi$-périodique et continue
par morceaux sur $\mathbb{R}$ (donc de carré intégrable sur une période). Aucune hypothèse de continuité

ni de dérivabilité n'est nécessaire : c'est ce qui distingue Parseval de Dirichlet. Avec la convention
$S(t) = a_{0} + \sum_{k\geqslant1}(a_{k} cos(kt) + b_{k} sin(kt))$, l'identité s'écrit

$+\infty$
$\frac{1}{2\pi} \int_{-\pi}^{\pi} f(t)^{2} dt = a_{0}^{2} + \frac{1}{2} \sum_{n=1}^{2}\bigl(a_{n} + b_{n}^{2}\bigr).$

$f$ est bien continue par morceaux et bornée, donc l'identité s'applique.
Membre de gauche. $f^{2}$ est paire, et $f(t)^{2} = \frac{(\pi-t)^{2}}{4}$ sur $]0,\pi[$ :

$\frac{1}{2\pi} \int_{-\pi}^{\pi} f(t)^{2} dt = \frac{1}{\pi} \int_{0}^{\pi} \frac{(\pi - t)^{2}}{4} dt = \frac{1}{4\pi}\Bigl[-\frac{(\pi - t)^{3}}{3}\Bigr]_{0}^{\pi} = \frac{1}{4\pi} \cdot \frac{\pi^{3}}{3} = \frac{\pi^{2}}{12}.$

Membre de droite. $a_{0} = 0$, $a_{n} = 0$ et $b_{n} = \frac{1}{n}$, donc il vaut $\frac{1}{2} \sum_{n\geqslant1} \frac{1}{n^{2}}$. L'égalité donne $\frac{1}{2} \sum_{n\geqslant1} \frac{1}{n^{2}} =$
$\frac{\pi^{2}}{12}$, c'est-à-dire

$\sum_{n=1}^{+\infty} \frac{1}{n^{2}} = \frac{\pi^{2}}{6}$

$\square$

**Commentaire du correcteur.** Le point sensible est la convention. Selon q $u_{2}$ e l'on écrit la série
de Fourier avec $a_{0}$ ou avec $\frac{a0}{2}$, Parseval prend la forme $a_{0}^{2} + \frac{1}{2} \sum(a_{n}^{2} + b_{n}^{2})$ ou $\frac{a_{0}}{2} + \frac{1}{2} \sum(a_{n}^{2} + b_{n}^{2})$,
et le préfacteur devant l'intégrale peut être $\frac{1}{2\pi}$ ou $\frac{1}{\pi}$ : un candidat qui panache deux conventions
obtient $\pi^{2}/12$ ou $\pi^{2}/3$ au lieu de $\pi^{2}/6$. Le réflexe qui sauve : le résultat $\sum1/n^{2} = \pi^{2}/6$ est connu,
il sert de contrôle. La seconde exigence est de rappeler les hypothèses, comme demandé — et de
noter que Parseval est plus faible en exigences que Dirichlet (continuité par morceaux seule), ce qui
est exactement l'inverse de ce que beaucoup retiennent. Enfin, l'intégration $\int_{0}^{\pi}(\pi - t)^{2}dt = \pi^{3}/3$ se
vérifie par le changement de variable $u = \pi - t$.

**Question 7**

**Stratégie.** (a) Dérouler la boucle à la main pour $n = 3$ et donner la fraction exacte. (b) Écrire
une boucle « tant que » qui accumule les termes et s'arrête au premier $n$ vérifiant le critère; le test
doit porter sur la valeur absolue de l'écart à $\pi^{2}/6$.
**Rédaction (a).** Le pseudo-code calcule $f(n) = \sum_{k=1}^{n} \frac{1}{k^{2}}$. Pour $n = 3$ :

$f(3) = \frac{1}{1} + \frac{1}{4} + \frac{1}{9} = \frac{36 + 9 + 4}{36} =\Rightarrow f(3) = \frac{49}{36}$

$\square$
**Rédaction (** $b_{2}$**).** On cherche le plus petit $n$ tel que $\vert\sum_{k=1}^{n} \frac{1}{k^{2}}-\frac{\pi^{2}}{6}\vert \leqslant \epsilon$. La somme étant croissante
et majorée par $\pi /6$, l'écart $\frac{\pi^{2}}{6} - S_{n}$ est positif et décroissant vers $0$ : la boucle termine.

`from math import pi`

`def approx(eps):`
```
# renvoie le plus petit n tel que |somme des 1/k^2 pour k=1..n - pi^2/6| <= eps
cible = pi**2 / 6
n = 0
S = 0.0
while abs(S - cible) > eps: # tant que le critere n'est pas atteint
n = n + 1
S = S + 1.0 / (n * n)
return n
```

Version en pseudo-code, strictement équivalente :

`fonction approx(eps)`
`cible <- pi*pi/6`
`n <- 0`
`S <- 0`
```
tant que |S - cible| > eps faire
n <- n + 1
S <- S + 1/(n*n)
fin tant que
retourner n
fin fonction
```
$\square$

**Commentaire du correcteur.** Trois exigences discriminantes. (i) La boucle doit être une boucle
**non bornée** (« tant que »), pas une boucle « pour » : le nombre d'itérations est inconnu a priori.
o(ini)sL'aerrtêetset dd'èasrrqêuted $\leqslant$ oit $\epsilon$ êt—re ilnav **n** er **é** s **g** e **a** r **ti** l **o**' **n** inédgualcitréitèorue udteimlisaenrd $<$ é :aounlcieountdineu $\leqslant$ e tdanéctaqleuele $\vert S$ ré$-$ sucltibatle $\vert$ d $>$'un $\epsilon$ e,

unité sur les cas limites. (iii) Il faut incrémenter $n$ **avant** d'ajouter $1/n^{2}$, sans quoi on renvoie $n - 1$.
Deux remarques de fond qu'une bonne copie ajoute : d'une part, le reste vaut $\sum_{k>n} \frac{1}{k^{2}} \sim \frac{1}{n}$, donc
l'algorithme effectue de l'ordre de $1/\epsilon$ itérations — il est irréaliste pour $\epsilon = 10^{-9}$ ; d'autre part,
si $\epsilon \geqslant \pi^{2}/6$ le code renvoie $n = 0$, valeur qu'on peut vouloir exclure en initialisant différemment.
Signaler cette limite est valorisé; l'ignorer n'est pas sanctionné, mais l'inventer une majoration fausse
du reste le serait.
## Exercice 1 — Partie B : extremums de $S_{n}$

pRaarptpieelAon, s les notations : $2\pi\mathbb{Z} = \{2\pi k \vert k \in \mathbb{Z}\}$, $n\mathbb{Z} = \{nk \vert k \in \mathbb{Z}\}$, $\mathbb{R} \backslash 2\pi\mathbb{Z}$, $\mathbb{Z} \backslash n\mathbb{Z}$. D'après la

$S_{n}(t) = \sum_{k=1}^{n} \frac{sin(kt)}{k}.$

**Question 8**

**Stratégie.** $S_{n}$ est une **somme finie** : la dérivabilité est immédiate et la dérivation se fait terme
à terme, sans aucun théorème de dérivation de série.
**Rédaction.** Comme $a_{0} = 0$, $a_{k} = 0$ et $b_{k} = \frac{1}{k}$ (partie A), $S_{n}(t) = \sum_{k=1}^{n} \frac{1}{k} sin(kt)$. Chaque
fonction $t \mapsto \frac{1}{k} sin(kt)$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, de dérivée $t \mapsto cos(kt)$. Une somme finie de fonctions
dérivables est dérivable et sa dérivée est la somme des dérivées, donc $S_{n}$ est dérivable (et même $\mathcal{C}^{\infty}$)
sur $\mathbb{R}$ et
$\forall t \in \mathbb{R}, S_{n}^{\prime}(t) = \sum_{k=1}^{n}cos(kt).$

$\square$

**Commentaire du correcteur.** Question de mise en route, mais deux écueils. Le premier est
de croire qu'il faut un théorème de dérivation sous le signe somme (convergence normale de la série
des dérivées, etc.) : ici la somme est **finie**, ce serait un contresens et surtout, pour la série complète,
l'hypothèse serait fausse ( $\sum cos(kt)$ diverge grossièrement). Le deuxième est d'oublier le facteur $\frac{1}{k}$ :
la dérivée de $\frac{sin(kt)}{k}$ est $cos(kt)$, pas $k cos(kt)$; c'est la simplification $\frac{k}{k} = 1$ qui rend la suite du sujet
possible. Vérification de bon sens : $S_{n}^{\prime}(0) = n$, valeur qui servira en question 10(c).

**Question 9**

**Stratégie.** (a) Linéarité de la partie réelle. (b) Somme géométrique de raison $e^{it} /= 1$, puis
factorisation par l'« arc moitié ». (c) Prendre la partie réelle du résultat de (b), en remarquant que
le quotient de sinus est réel.
**Rédaction (a).** Pour tout $k$, $e^{ikt} = cos(kt) + isin(kt)$, donc $Re(e^{ikt}) = cos(kt)$. L'application
$Re : \mathbb{C} \rightarrow \mathbb{R}$ est $\mathbb{R}$-linéaire, donc elle commute aux sommes finies :

$\sum_{k=1}^{n}cos(kt) = \sum_{k=1}^{n}Re\bigl(e^{ikt}\bigr) = Re\Bigl(\sum_{k=1}^{ikt}^{n}e \Bigr).$

$\square$
**Rédaction (b).** Soit $t \in \mathbb{R} \backslash 2\pi\mathbb{Z}$. Alors $e^{it} /= 1$ et la somme géométrique de premier terme $e^{it}$,
de raison $e^{it}$ et de $n$ termes vaut $n$
$\sum_{k=1}^{ikt}e = e^{it} \frac{1 - e^{int}}{1 - e^{it}}.$

Factorisons numérateur et dénominateur par l'exponentielle de l'arc moitié :

$1 - e^{int} = e^{i\frac{nt}{2}}\Bigl(e^{-i\frac{nt}{2}} - e^{i\frac{nt}{2}}\Bigr) = -2ie^{i\frac{nt}{2}} sin\Bigl(\frac{nt}{2}\Bigr), 1 - e^{it} = -2ie^{i}2^{t} sin\Bigl(\frac{t}{2}\Bigr).$

Comme $t \in/ 2\pi\mathbb{Z}$, $\frac{t}{2} \in/ \pi\mathbb{Z}$ donc $sin\bigl(\frac{t}{2}\bigr) /= 0$ et la division est licite :

$n$
$i_{t} i_{\frac{(n-1)t}{2}} \frac{nt}{2} i_{\frac{(n+1)t}{2}} \frac{nt}{2}$
$\sum_{k=1}^{ikt}e = e \cdot e \cdot \frac{sin\bigl( \bigr)}{sin\bigl( \bigr)} = e \frac{sin\bigl( \bigr)}{sin\bigl( \bigr)}.$
$\frac{t}{2} \frac{t}{2}$

En prenant la partie réelle et en utilisant (a),

$\forall t \in \mathbb{R} \backslash 2\pi\mathbb{Z}, \sum_{k=1}^{n}cos(kt) = Re\Bigl(e^{i\frac{(n+1)t}{2}} \frac{sin\bigl( \bigr)}{sin\bigl( \bigr)}_{\frac{t}{2}}^{\frac{nt}{2}}\Bigr).$

$\square$
**Rédaction (c).** Le facteur $\rho = \frac{sin nt/2}{sin t/2}^{\left( \right)}$ est un nombre réel, donc $Re\bigl(\rho e^{i\frac{(n+1)t}{2}}\bigr) =$

$\rho Re\bigl(e^{i\frac{(n+1)t}{2}}\bigr) = \rho cos\bigl(\frac{(n+1)t}{2}\bigr)$. Ainsi

$\forall t \in \mathbb{R} \backslash 2\pi\mathbb{Z}, S_{n}(t) = \sum_{k=1}^{n}cos(kt) = \frac{cos\bigl( \bigr) sin\bigl( \bigr)}{sin\bigl( \bigr)}$
$\prime \frac{(n+1)t}{2} \frac{nt}{2}$
$\frac{t}{2}$

$\square$

**Commentaire du correcteur.** Le calcul est un classique absolu, mais trois détails séparent
une réponse juste d'une réponse rigoureuse. (i) La somme commence à $k = 1$, pas $k = 0$ : le premier
terme est $e^{it}$, d'où le facteur $e^{it}$ en tête; oublier ce décalage donne $e^{i\frac{(n-1)t}{2}}$ au lieu de $e^{i\frac{(n+1)t}{2}}$. (ii)
L'hypothèse $t \in/ 2\pi\mathbb{Z}$ doit être invoquée deux fois : une fois pour écrire la somme géométrique
( $e^{it} /= 1$), une fois pour diviser par $sin(t/2)$. (iii) En (c), sortir $\rho$ de la partie réelle exige d'observer
que $\rho \in \mathbb{R}$; c'est trivial mais c'est exactement le point que la question évalue. Une erreur de signe
fréquente vient de $e^{-i\alpha} - e^{i\alpha} = -2isin\alpha$ (et non $+2isin\alpha$) : le signe moins apparaît deux fois et se
simplifie, mais s'il n'apparaît qu'une fois, le résultat est faux.

**Question 10**

**Stratégie.** Résolution des équations trigonométriques élémentaires $sinu = 0$ et $cosu = 0$, puis
application à $S_{n}^{\prime}$ en n'oubliant pas d'examiner à part les points de $2\pi\mathbb{Z}$, où la formule de la question
9 ne vaut pas.
**Rédaction (a).** Pour $t \in \mathbb{R}$,

$sin\Bigl(\frac{nt}{2}\Bigr) = 0 \Leftarrow\Rightarrow \frac{nt}{2} \in \pi\mathbb{Z} \Leftarrow\Rightarrow \exists m \in \mathbb{Z}, \frac{nt}{2} = m\pi \Leftarrow\Rightarrow \exists m \in \mathbb{Z}, t = \frac{2m\pi}{n}.$

$sin\Bigl(\frac{nt}{2}\Bigr) = 0 \Leftarrow\Rightarrow t \in \Bigl\{\frac{2m\pi}{n} \vert m \in \mathbb{Z}\Bigr\}$

$\square$

**Rédaction (b).** De même,

$cos\Bigl(\frac{(n + 1)t}{2}\Bigr) = 0 \Leftarrow\Rightarrow \frac{(n + 1)t}{2} \in \frac{\pi}{2} + \pi\mathbb{Z} \Leftarrow\Rightarrow \exists m \in \mathbb{Z}, \frac{(n + 1)t}{2} = \frac{\pi}{2} + m\pi = \frac{\pi(2m + 1)}{2},$

soit $t = \frac{\pi(2m+1)}{n+1}$ (division licite car $n + 1 \geqslant 2 /= 0$).

$cos\Bigl(\frac{(n + 1)t}{2}\Bigr) = 0 \Leftarrow\Rightarrow t \in \Bigl\{\frac{\pi(2m + 1)}{n + 1} \vert m \in \mathbb{Z}\Bigr\}$

$\square$
**Rédaction (c). Cas** $t \in 2\pi\mathbb{Z}$**.** Si $t = 2k\pi$ alors $cos(jt) = cos(2jk\pi) = 1$ pour tout $j$, donc
$S_{n}^{\prime}(t) = \sum_{k=1}^{n} 1 = n > 0$ : **aucun** point de $2\pi\mathbb{Z}$ n'annule $S_{n}^{\prime}$.

$\prime \frac{(n+1)t}{2} \frac{nt}{2}$
**Cas** $t \in/ 2\pi\mathbb{Z}$**.** La question 9(c) donne $S_{n}(t) = \frac{cos( )sin( )}{sin(^{t} )}$, dont le dénominateur est non nul.
D $0$ oonuc $sSin_{n}^{\prime}\left(_{\frac{nt}{2}}t)\bigr)==00$ s.i Ieltfsaeuutleemnseunittesirleetniruemr déreacteesurdeesutxneunl,secm' $e^{2}$ bstl-eàs-dleisrep,o $\mathbb{R}$ inéttsadnet i $2$ n $\pi$ tè $\mathbb{Z}$ gr:e, si $cos\bigl(\frac{(n+1)t}{2}\bigr) =$

— $\frac{2m\pi}{n} \in 2\pi\mathbb{Z} \Leftarrow\Rightarrow \frac{m}{n} \in \mathbb{Z} \Leftarrow\Rightarrow m \in n\mathbb{Z}$. On doit donc restreindre $m$ à $\mathbb{Z} \backslash n\mathbb{Z}$.
— $\frac{\pi(2m+1)}{n+1} \in 2\pi\mathbb{Z}$ imposerait $2m + 1 = 2j(n + 1)$ pour un $j \in \mathbb{Z}$, égalité impossible car le membre
de gauche est impair et celui de droite pair. Aucun point n'est à retirer.

$\{t \in \mathbb{R} \vert S_{n}^{\prime}(t) = 0\} = \Bigl\{\frac{2m\pi}{n} \vert m \in \mathbb{Z} \backslash n\mathbb{Z}\Bigr\} \cup \Bigl\{\frac{\pi(2m + 1)}{n + 1} \vert m \in \mathbb{Z}\Bigr\}$

$\square$

**Commentaire du correcteur.** C'est **la** question où l'on perd des points sans s'en apercevoir. La
formule de 9(c) n'étant valable que sur $\mathbb{R}\backslash2\pi\mathbb{Z}$, on ne peut pas conclure directement : il faut traiter
les points de $2\pi\mathbb{Z}$ séparément, et c'est précisément ce que la notation $\mathbb{Z} \backslash n\mathbb{Z}$ de l'énoncé signale.
Deux erreurs symétriques : oublier l'exclusion $m \in \mathbb{Z}\backslash n\mathbb{Z}$ (on ajoute alors des points, comme $t = 0$,
qui ne sont pas critiques puisque $S_{n}^{\prime}(0) = n$), ou au contraire exclure aussi des $t_{2,m}$ par excès de
prudence, sans vérifier que la parité l'interdit. Le calcul $S_{n}^{\prime}(2k\pi) = n$ est le contrôle décisif, et il est
immédiat depuis la question 8 — encore faut-il y penser. Notons enfin que les deux ensembles ne
sont pas disjoints en général : $\frac{2m\pi}{n} = \frac{\pi(2m^{\prime}+1)}{n+1}$ peut arriver, ce qui ne gêne pas ici (on décrit une
réunion) mais interdirait de compter les points critiques par simple addition.

**Question 11**

**Stratégie.** Intersecter chacun des deux ensembles de la question 10(c) avec $[0,2\pi[$ : c'est une
double inégalité sur $m$, à résoudre soigneusement.

**Rédaction.** Points $t_{1,m} = \frac{2m\pi}{n}$, $m \in \mathbb{Z} \backslash n\mathbb{Z}$.

$0 \leqslant \frac{2m\pi}{n} < 2\pi \Leftarrow\Rightarrow 0 \leqslant \frac{m}{n} < 1 \Leftarrow\Rightarrow 0 \leqslant m < n \Leftarrow\Rightarrow m \in \{0,1,...,n - 1\}$

(la multiplication par $n > 0$ préserve les inégalités). La condition $m \in/ n\mathbb{Z}$ élimine $m = 0$ et n'élimine
rien d'autre dans $\{0,...,n - 1\}$ (aucun autre multiple de $n$ n'y figure). Il reste $m \in \{1,...,n - 1\}$,
soit $n - 1$ points.
Points $t_{2,m} = \frac{\pi(2m+1)}{n+1}$, $m \in \mathbb{Z}$.

$0 \leqslant \frac{\pi(2m + 1)}{n + 1} < 2\pi \Leftarrow\Rightarrow 0 \leqslant 2m + 1 < 2(n + 1) \Leftarrow\Rightarrow -\frac{1}{2} \leqslant m < n + \frac{1}{2} \Leftarrow\Rightarrow m \in \{0,1,...,n\},$

soit $n + 1$ points. Aucune exclusion n'est à faire d'après 10(c).

$t_{1,m} = \frac{2m\pi}{n} (1 \leqslant m \leqslant n - 1)$ et $t_{2,m} = \frac{\pi(2m + 1)}{n + 1} (0 \leqslant m \leqslant n)$

$\square$

**Commentaire du correcteur.** Question courte mais où l'inégalité stricte à droite compte :
l'intervalle est $[0,2\pi[$, fermé à gauche et ouvert à droite. Pour la famille $t_{2,m}$, une erreur d'un rang
provient de la conversion $2m + 1 < 2n + 2 \Leftarrow\Rightarrow m < n + \frac{1}{2} \Leftarrow\Rightarrow m \leqslant n$ : écrire $m < n$ perd
le point $t_{2,n}$, qui est justement celui qui, par symétrie, correspond au dernier extremum avant $2\pi$.
Pour la famille $t_{1,m}$, le vrai contenu de la question est l'exclusion de $m = 0$ — c'est-à-dire de $t = 0$
—, seul endroit où la contrainte $m \in \mathbb{Z} \backslash n\mathbb{Z}$ mord. Une copie complète compte les points ( $n - 1$ et
$n+1$, soit au plus $2n$ points critiques par période) et observe que ce nombre croît linéairement avec
$n$ : la somme partielle oscille de plus en plus vite, ce qui est cohérent avec la non-uniformité de la
convergence.

**Question 12**

**Stratégie.** Application numérique directe de la question 11 avec $n = 3$.
**Rédaction.** Pour $n = 3$ :
— $t_{1,m} = \frac{2m\pi}{3}$ pour $1 \leqslant m \leqslant 2$, soit $t_{1,1} = \frac{2\pi}{3}$ et $t_{1,2} = \frac{4\pi}{3}$ ;
— $t_{2,m} = \frac{\pi(2m+1)}{4}$ pour $0 \leqslant m \leqslant 3$, soit $\frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}$.

Ces six valeurs sont deux à deux distinctes (les premières ont un dénominateur $3$ au sens de la
fraction irréductible en facteur de $\pi$, les secondes un dénominateur $4$), donc

$\{t \in [0,2\pi[ \vert S_{3}^{\prime}(t) = 0\} = \Bigl\{\frac{2\pi}{3}, \frac{4\pi}{3}, \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}\Bigr\}$

$\square$

Voici, à titre d'illustration, le graphe de $S_{3}$ superposé à $f$ sur $[0,2\pi]$, avec ses six points critiques :

$\frac{\pi}{2} S3$
$f$

$\frac{\pi}{2} \pi \frac{3\pi}{2} 2\pi$

$-\frac{\pi}{2}$

**Commentaire du correcteur.** Question « cadeau », à condition d'avoir la question 11 juste :
elle sert de garde-fou et signale immédiatement une erreur de bornes. Un candidat qui trouverait sept
ou cinq points saurait qu'il faut revenir en arrière. Deux réflexes de vérification sans calculatrice :
(i) les points $t_{2,m}$ sont symétriques par rapport à $\pi$ (car $\frac{\pi}{4} + \frac{7\pi}{4} = 2\pi$), de même que les $t_{1,m}$
( $\frac{2\pi}{3} + \frac{4\pi}{3} = 2\pi$) — cette symétrie provient de l'imparité de $f$ et donc de $S_{n}$ ; (ii) le plus petit point
ccl'reeilntuijiqeuuoeùd,es $te^{2}l^{,}a^{0}$ p $=$ rpoad $r^{\frac{\pi}{n+1}}$ tuiiet,Blte.enddépvaesrssem $0$ eqnutandde $n$ Gi $\rightarrow$ bb $+$ s. $\infty$ Un:ec'ceosptieexqauctielme ernetmla'arbqusceismseodnutreprqeum'eiellremaacxoimmupmris,

**Question 13**

**Stratégie.** (a) Appliquer la formule de linéarisation fournie avec $A = \frac{nt}{2}$ et $B = \frac{(n+1)t}{2}$. (b)
Dériver le quotient $N/D$ et utiliser $N(t) = 0$ au point critique.
**Rédaction (a).** Posons $A = \frac{nt}{2}$ et $B = \frac{(n+1)t}{2}$. Alors

$A + B = \frac{(2n + 1)t}{2} = \Bigl(n + \frac{1}{2}\Bigr)t, A - B = -\frac{t}{2},$

et la formule $2cos(B)sin(A) = sin(A + B) + sin(A - B)$ donne

$2cos\Bigl(\frac{(n + 1)t}{2}\Bigr)sin\Bigl(\frac{nt}{2}\Bigr) = sin\Bigl(\bigl(n + \frac{1}{2}\bigr)t\Bigr) + sin\Bigl(-\frac{t}{2}\Bigr) = sin\Bigl(\bigl(n + \frac{1}{2}\bigr)t\Bigr) - sin\Bigl(\frac{t}{2}\Bigr).$

En divisant la relation de la question 9(c) — dont le numérateur est $cos(B)sin(A)$ — on obtient,
pour $t \in \mathbb{R} \backslash 2\pi\mathbb{Z}$,
$\prime \frac{1}{2} \frac{t}{2}$
$S_{n}(t) = \frac{sin\bigl((n + )t\bigr) - sin\bigl( \bigr)}{2sin\bigl( \bigr)} = \frac{N(t)}{D(t)}$
$\frac{t}{2}$

avec $N(t) = sin\bigl((n + \frac{1}{2})t\bigr) - sin\bigl(\frac{t}{2}\bigr)$ et $D(t) = 2sin\bigl(\frac{t}{2}\bigr)$. $\infty \square$
**Rédaction (b).** Les fonctions $N$ et $D$ sont de classe $\mathcal{C}$ sur $\mathbb{R}$, et $D$ ne s'annule pas sur $\mathbb{R}\backslash2\pi\mathbb{Z}$.
Sur cet ouvert, la formule de dérivation d'un quotient donne

$S_{n}^{\prime\prime}(t) = \frac{N^{\prime}(t)D(t) - N(t)D^{\prime}(t)}{D(t)^{2}}.$

SLie $t$ seecstonudntpeorminet cdruitniquumeédreat $Se_{n}$ uradveiscp $t$ ar $\in/$ aî $2$ t $\pi$: $\mathbb{Z}$, alors $S_{n}^{\prime}(t) = \frac{N t}{D t}^{\left( \right)} = 0$, donc $N(t) = 0$ (car $D(t) /= 0$).

$S_{n}^{\prime\prime}(t) = \frac{N^{\prime}(t)D(t)}{D(t)^{2}} = \frac{N^{\prime}(t)}{D(t)}$

$\square$

**Commentaire du correcteur.** La question (a) est purement calculatoire mais le choix de $A$
et $B$ n'est pas symétrique : c'est $cos$ qui porte $B = \frac{(n+1)t}{2}$ et $sin$ qui porte $A = \frac{nt}{2}$. Les intervertir
$\prime 1$
donne $A + B$ inchangé mais $A - B = +\frac{t}{2}$, d'où $S_{n} = \frac{sin((n+_{2})t)+sin(t/2)}{2sin(t/2)}$ — faux, et immédiatement
dlc'eéatsqetcuuticaeébvcleietnepturdaiesleqdudé'eorinvtoeourbtdteieeluanxdprfaaoriittsie $Su^{n}B^{\prime}$ n $($ e $t$:$)$ elxa $\rightarrow$ pdrée $+$ rs $\infty$ isvioéenensleo $t$ cuor $\rightarrow$ nddee. $0$ Leanelourpsnoiqnpuoteind $S$ t $e^{\prime n}$ cr $($ ri $0$ igt$)$ uiqe $=$ uuer $n$ nà.eLndaeéqppeuanesdstriqaoutneer(dbees)t $N$ els $a^{\prime}$ t,

justification $N(t) = 0$ : elle vient de $S_{n}^{\prime}(t) = 0$ et $D(t) /= 0$. Écrire directement $S_{n}^{\prime\prime} = N^{\prime}/D$ sans
mentionner que $t$ est critique serait faux en général.

**Question 14**

**Stratégie.** Calculer $N^{\prime}$, l'évaluer en $t_{1,m} = \frac{2m\pi}{n}$ en simplifiant les arguments modulo $2\pi$, puis
appliquer 13(b). Le signe se lit ensuite sur la position de $\frac{m\pi}{n}$ par rapport à $\frac{\pi}{2}$.

**Rédaction (a).** On a

$N^{\prime}(t) = \Bigl(n + \frac{1}{2}\Bigr)cos\Bigl(\bigl(n + \frac{1}{2}\bigr)t\Bigr) - \frac{1}{2} cos\Bigl(\frac{t}{2}\Bigr).$

Évaluons en $t_{1,m} = \frac{2m\pi}{n}$ avec $1 \leqslant m \leqslant n - 1$ :

$\Bigl(n + \frac{1}{2}\Bigr)t_{1,m} = \Bigl(n + \frac{1}{2}\Bigr)\frac{2m\pi}{n} = 2m\pi + \frac{m\pi}{n}, \frac{t_{1,m}}{2} = \frac{m\pi}{n}.$

Par $2\pi$-périodicité du cosinus, $cos\bigl((n + \frac{1}{2})t_{1,m}\bigr) = cos\bigl(\frac{m\pi}{n}\bigr)$, donc

$N^{\prime}(t_{1,m}) = \Bigl(n + \frac{1}{2}\Bigr)cos\Bigl(\frac{m\pi}{n}\Bigr) - \frac{1}{2} cos\Bigl(\frac{m\pi}{n}\Bigr) = ncos\Bigl(\frac{m\pi}{n}\Bigr).$

Ppaarrteanilalenutrpsa $D$ s $($ à $t_{1}2_{,m}\pi\mathbb{Z})$ , $=$ la $2$ q $s$ u $in$ e $\bigl($ st $\frac{m\pi}{n}$ ion $\bigr)$,1n3(obn)nsu'alpcpalriq $\frac{m\pi}{n}$ ue : $\in]0,\pi[$. Comme $t_{1,m}$ est un point critique n'ap-

$\prime_{\prime} \frac{m\pi}{n} \frac{m\pi}{n}$
$S_{n}(t_{1,m}) = \frac{ncos\bigl( \bigr)}{2sin\bigl( \bigr)} = \frac{n}{2} \cdot \frac{cos\bigl( \bigr)}{sin\bigl( \bigr)}$
$\frac{m\pi}{n} \frac{m\pi}{n}$

est c **R** e **é** lu **d** i **a** d **c** e **ti** $c$ **o** $o$ **n** $s\bigl((_{\frac{m\pi}{n}}$ **b)** $\bigr)$**.**.POour,rs $1$ u $\leqslant$ r $]0m,\pi\leqslant[$, $n-1$, on a $0 < \frac{m\pi}{n} < \pi$, donc $sin\bigl(\frac{m\pi}{n}\bigr) > 0$ et le signe de $S_{n}^{\prime\prime}(t_{1,m}\square)$

$cos\Bigl(\frac{m\pi}{n}\Bigr) > 0 \Leftarrow\Rightarrow \frac{m\pi}{n} < \frac{\pi}{2} \Leftarrow\Rightarrow m < \frac{n}{2}, cos\Bigl(\frac{m\pi}{n}\Bigr) < 0 \Leftarrow\Rightarrow m > \frac{n}{2}.$

$S_{n}^{\prime\prime}(t_{1,m}) > 0$ si $m < \frac{n}{2}, S_{n}^{\prime\prime}(t_{1,m}) < 0$ si $m > \frac{n}{2}.$

$\square$

**Rédaction (c).** Soit $m /= \frac{n}{2}$. Le point $t_{1,m}$ vérifie $S_{n}^{\prime}(t_{1,m}) = 0$ et $S_{n}^{\prime\prime}(t_{1,m}) /= 0$; le critère de la
dérivée seconde s'applique :
—— ssii $mm <> \frac{n}{2 n}_{2}$,, $SSn_{\prime\prime n}^{\prime\prime}\left(tt_{1,m}^{1,m}\right) >< 00$ :: $tt_{1,m}^{1,m}$ eesstt uunn **mmianxiimmuummllooccaall** ddee $SS_{n}^{n}$;.

$t_{1,m}$ minimum local si $m < \frac{n}{2},$ maximum local si $m > \frac{n}{2}.$

erellger **C** odue **o** pm **m** ear **m** nod **e** be **n** ti **t** de **a** en **i** t **r** v **e** $c$ o $o$ i **d** r $s$ **u** $\bigl(q_{\frac{(2n+1)m\pi}{n}}$ u **c** e **or** l **r** e **e** t **c** e **t** r $\bigr)$ **e** m **u** ee **r** t**.** $2$ rL $m$ esat $\pi$ seidmbilspoplqiafiurcéaa.îttDiopenaurx $\bigl(n$ ipè $+$ ém $r^{\frac{1}{2}}$ ieo $\bigr)$ p $d^{\frac{2m\pi}{n}}$ iociintté $=$.:Ul $2$ a $m$ ns $\pi$ coau $+$ n $s^{\frac{m\pi}{n}}$ tdriadcaettsitoqnluei $\bigl($ c $n$ œdé $+$ uvr $e_{\frac{1}{2}}$ tloe $\bigr)$ cp$-$ hpn $e_{\frac{1}{2}}$ iqs $=$ uane $\square n$ s:

n'est possible que parce que les **deux** cosinus ont le même argument $\frac{m\pi}{n}$ — c'est une coïncidence
propre à la famille $t_{1,m}$, et elle ne se reproduira pas en question 15 (où apparaîtra un signe moins).
Troisième point, souvent négligé : le critère de la dérivée seconde exige $S_{n}^{\prime\prime} /= 0$, d'où l'exclusion
explicite de $m = \frac{n}{2}$ (possible seulement si $n$ est pair); dans ce cas $S_{n}^{\prime\prime}(t_{1,n/2}) = 0$ et le critère est
muet — il faudrait pousser le développement à l'ordre suivant. Enfin, attention à ne pas inverser la
conclusion : $S_{n}^{\prime\prime} > 0$ signifie convexité locale donc **minimum**, ce que l'intuition « positif = maximum
» trahit régulièrement.

**Question 15**

**m** ra **u** p **l** p **Sti** o **tp** r **rl** t **ea** à **tiém** l **g** a **piae** fa **i.r** mMdilêelem $\pi t$ e mmo.éicnasnuiqnuepeqtuit'eann1g4le,,mda'oisùlu'anrgsuigmneen$-$ t $\bigl($ q $n$ u $+$ i i $n^{\frac{1}{2}}$ v $\bigr)te^{2}r^{,}s^{m}$ e tsoeurtéedsulietsmcoondculluosi $2$ o $\pi$ nsàpuanr

$1,m$
**Rédaction (a).** Posons $x_{m} = \frac{\pi 2m+1)}{2 n+1)}^{\left(}$, de sorte que $t_{2,m} = 2x_{m}$. Alors

$\Bigl(n + \frac{1}{2}\Bigr)t_{2,m} = \frac{(2n + 1)}{2} \cdot \frac{\pi(2m + 1)}{n + 1} = \frac{\pi(2m + 1)(2n + 1)}{2(n + 1)}.$

Or $\pi(2m + 1) - \frac{\pi(2m + 1)}{2(n + 1)} = \pi(2m + 1)\Bigl(1 - \frac{1}{2(n + 1)}\Bigr) = \pi(2m + 1) \cdot \frac{2n + 1}{2(n + 1)},$

qui est bien la même quantité. Donc

$\Bigl(n + \frac{1}{2}\Bigr)t_{2,m} = \pi(2m + 1) - x_{m}.$

Eutnilidsaénvetlo $co$ p $s$ p $($ a $\pi$ n $($ t $2mco+s(\pi1()2)m= +(-11\right)_{2}-_{m+}x_{m 1}=) =-1c$, $ossi(n\pi(\pi(2(m2m++11)\right))co=s(0x_{m}$: $) + sin(\pi(2m + 1))sin(x_{m})$ et en

$\Bigl(n + \frac{1}{2}\Bigr)t_{2,m} = \pi(2m + 1) - \frac{\pi(2m + 1)}{2(n + 1)}$ et $cos\Bigl(\bigl(n + \frac{1}{2}\bigr)t_{2,m}\Bigr) = -cos\Bigl(\frac{\pi(2m + 1)}{2(n + 1)}\Bigr)$

**Rédaction (b).** Avec $N^{\prime}(t) = \bigl(n + \frac{1}{2}\bigr)cos\bigl((n + \frac{1}{2})t\bigr) - \frac{1}{2} cos\bigl(\frac{t}{2}\bigr)$ et $\frac{t2,m}{2} = x_{m}$ : $\square$

$N^{\prime}(t_{2,m}) = \Bigl(n + \frac{1}{2}\Bigr)\bigl(-cos(x_{m})\bigr) - \frac{1}{2} cos(x_{m}) = -\Bigl(n + \frac{1}{2} + \frac{1}{2}\Bigr)cos(x_{m}) = -(n + 1)cos(x_{m}).$

$N^{\prime}(t_{2,m}) = -(n + 1)cos\Bigl(\frac{\pi(2m + 1)}{2(n + 1)}\Bigr)$

$1\}$ d **R** on **éd** c **action (c).** On a $D(t_{2,m}) = 2sin\bigl(\frac{t2,m}{2}\bigr) = 2sin(x_{m})$. Pour $0 \leqslant m \leqslant n$, $2m+1 \in \{1,...,2n\square+$

$0 < x_{m} = \frac{\pi(2m + 1)}{2(n + 1)} \leqslant \frac{\pi(2n + 1)}{2(n + 1)} < \pi,$

d'où $sin(x_{m}) > 0$ et $D(t_{2,m}) /= 0$; de plus $t_{2,m} \in/ 2\pi\mathbb{Z}$ (question 10(c)). La question 13(b) donne alors

$\prime_{\prime} \bigl(_{\frac{\pi 2m+1)}{2 n+1)}}\left( \bigr)$
$S_{n}(t_{2,m}) = \frac{-(n + 1)cos(x_{m})}{2sin(x_{m})} = -\frac{n + 1}{2} \cdot \frac{cos}{sin\bigl( \left( \bigr)}$
$\frac{\pi 2m+1)}{2 n+1)}$

$\square$

**Rédaction (d).** Comme $sin(x_{m}) > 0$ et $-\frac{n+1}{2} < 0$, le signe de $S_{n}^{\prime\prime}(t_{2,m})$ est l' **opposé** de celui de
$cos(x_{m})$. Or, $x_{m} \in]0,\pi[$ :

$cos(x_{m}) > 0 \Leftarrow\Rightarrow x_{m} < \frac{\pi}{2} \Leftarrow\Rightarrow \frac{2m + 1}{2(n + 1)} < \frac{1}{2} \Leftarrow\Rightarrow 2m + 1 < n + 1 \Leftarrow\Rightarrow m < \frac{n}{2}.$

Donc
$S_{n}^{\prime\prime}(t_{2,m}) < 0$ si $m < \frac{n}{2}, S_{n}^{\prime\prime}(t_{2,m}) > 0$ si $m > \frac{n}{2}.$

$\square$

**Rédaction (e).** Pour $m /= \frac{n}{2}$, $S_{n}^{\prime\prime}(t_{2,m}) /= 0$ et le critère de la dérivée seconde s'applique :

—— ssii $mm <> \frac{n}{2 n}_{2}$ :: $SSn_{\prime\prime n}^{\prime\prime}\left(tt_{2,m}^{2,m}\right) <> 00$,, ddoonncc $tt_{2,m}^{2,m}$ eesstt uunn **mmainxiimmuummllooccaall**.;

$t_{2,m}$ maximum local si $m < \frac{n}{2},$ minimum local si $m > \frac{n}{2}.$

$\square$

**Synthèse des deux familles.**

Famille Abscisse $m < \frac{n}{2} m > \frac{n}{2}$

$t_{1,m}$, $1 \leqslant m \leqslant n - 1 \frac{2m\pi}{n}$ minimum local maximum local

$t_{2,m}$, $0 \leqslant m \leqslant n \frac{\pi(2m + 1)}{n + 1}$ maximum local minimum local

Les deux familles s'entrelacent donc : sur $]0,\pi[$, $S_{n}$ alterne maximum ( $t_{2,0} = \frac{\pi}{n+1}$), minimum ( $t_{1,1} =$
$\frac{2\pi}{n}$), maximum ( $t_{2,1} = \frac{3\pi}{n+1}$), etc.

**Commentaire du correcteur.** L'inversion de conclusion par rapport à la question 14 est le
featitsemtarroqmupanets,yesttécm'easttiqauuesmsielnet.prLiencsiipganlerivsiqeunet d: eunlacsaenudleidaidtenptrietsésé $co$ r $s$ e $\bigl($ c $($ o $n$ pi $+$ e $l_{\frac{1}{2}}$ e$)$ s $t$ con $\bigr)$ cl $=$ usi$-$ on $c$ s $os$ d $($ e $x$ 14$)$
$2,m m$
de la sous-question (a); c'est pourquoi l'énoncé la fait démontrer d'abord. Deuxième subtilité :
en (b), les deux termes s'ajoutent en valeur absolue ( $n + \frac{1}{2} + \frac{1}{2} = n + 1$) alors qu'en 14 ils se
retranchaient ( $n + \frac{1}{2} - \frac{1}{2} = n$) — d'où $n + 1$ ici et $n$ là-bas, différence qu'une recopie mécanique
manque. Troisième point : l'encadrement $0 < x_{m} < \pi$ doit être établi, pas supposé; c'est lui qui
autorise à dire $sin(x_{m}) > 0$, et il repose sur les bornes $0 \leqslant m \leqslant n$ de la question 11. Une copie
r $t$ ema $=$ rq $u_{\frac{\pi}{n+1}}$ abl,etceonndclvuetrssu $0$ rtla'nendtirselqauceem $S$ en $\bigl(t_{\frac{\pi}{n+1}}$ de $\bigr)$ s tdeenudx vfearmsil $\int_{0}^{\pi}$ le $s_{\frac{sinu}{u}}$ et o $d$ b $u$ se $\simeq$ rve $1,$ q $8$ u $52$ e,lsetrpicretemmieerntmsauxpiméruiemur,
$2,0 n$
à $f(0^{+}) = \frac{\pi}{2} \simeq 1,571$ : c'est le phénomène de Gibbs, qui explique pourquoi la convergence de la
question 4 ne peut pas être uniforme. Cette dernière remarque n'est pas exigible, mais elle donne
son sens à toute la partie B.
## Exercice 2 — Partie A : réduction et puissances de $A$

On considère $A = \left(\left(011 101 110\right)\right)$.

**Question 1**

**Stratégie.** (a) Développer le déterminant $det(A-XI_{3})$ selon une ligne, ou exploiter la structure
très symétrique de $A$. (b) Factoriser le polynôme obtenu en cherchant une racine évidente.
**Rédaction (a).** On calcule, en développant selon la première ligne,

$\chi_{A}(X) = det(A - XI_{3}) = \vert 11 -1X -1X\vert = -X \vert-1X -1X\vert - 1\vert11 -1X\vert + 1\vert11 -1X\vert.$
$-X 1 1$

Les trois mineurs valent respectivement $X^{2} - 1$, $-X - 1$ et $1 + X$, d'où

$\chi_{A}(X) = -X(X^{2} - 1) - (-X - 1) + (1 + X) = -X^{3} + X + X + 1 + 1 + X = -X^{3} + 3X + 2.$

$\chi_{A}(X) = -X^{3} + 3X + 2 = -(X^{3} - 3X - 2)$

$\square$

**Rédaction (b).** $X = 2$ est racine : $8 - 6 - 2 = 0$. La division euclidienne de $X^{3} - 3X - 2$
par $X - 2$ donne $X^{2} + 2X + 1 = (X + 1)^{2}$. En effet $(X - 2)(X + 1)^{2} = (X - 2)(X^{2} + 2X + 1) =$
$X^{3} + 2X^{2} + X - 2X^{2} - 4X - 2 = X^{3} - 3X - 2$. Donc

$\chi_{A}(X) = -(X - 2)(X + 1)^{2}.$

Les valeurs propres de $A$ sont les racines de $\chi_{A}$, c'est-à-dire $-1$ et $2$, distinctes.

$\lambda_{1} = -1$ de multiplicité $2, \lambda_{2} = 2$ de multiplicité $1, \lambda_{1} < \lambda_{2}.$

$\square$

**Commentaire du correcteur.** Le calcul du déterminant $3 \times 3$ doit être conduit proprement :
l'erreur la plus fréquente est un signe oublié dans le développement de Laplace (le cofacteur central
porte le signe $-$). Un contrôle imparable : la somme des valeurs propres, comptées avec multiplicité,
vaut $tr(A) = 0$, et l'on a bien $-1-1+2 = 0$; leur produit vaut $det(A) = 2$, et $(-1)\times(-1)\times2 = 2$.
Autre contrôle : $A$ est la matrice d'adjacence du triangle, dont la ligne de somme constante $2$
impose immédiatement que $(1,1,1)^{\top}$ est vecteur propre pour la valeur propre $2$. Attention enfin à
la convention : $det(A - XI)$ et $det(XI - A)$ diffèrent d'un facteur $(-1)^{3} = -1$; les deux réponses
sont acceptables si la convention est annoncée, mais mélanger les deux au fil du calcul conduit à un
signe faux.

**Question 2**

**Stratégie.** Résoudre les systèmes linéaires $(A - \lambda I)X = 0$ pour $\lambda = 2$ puis $\lambda = -1$, comparer
les dimensions obtenues aux multiplicités et conclure.
**Rédaction (a).** $X = (x,y,z)^{\top} \in E_{2} = ker(A - 2I_{3})$ si et seulement si

$\left\{\right\}-2x + y + z = 0$

$\right\}x - 2y + z = 0$
$\left\{x + y - 2z = 0$

En soustrayant la deuxième ligne de la première : $-3x + 3y = 0$, soit $x = y$. En soustrayant la
troisième de la deuxième : $-3y + 3z = 0$, soit $y = z$. Réciproquement, si $x = y = z$ les trois
équations sont vérifiées ($-2x + x + x = 0$). Donc

$E_{\lambda2} = E_{2} = Vect\bigl((1,1,1)^{\top}\bigr), dimE_{2} = 1.$

$\square$

**Rédaction (b).** $X \in E_{-1} = ker(A + I_{3})$ si et seulement si

$\left\{\right\}x + y + z = 0$
$\right\}x + y + z = 0 \Leftarrow\Rightarrow x + y + z = 0.$
$\left\{x + y + z = 0$

C'est un hyperplan de $\mathbb{R}^{3}$ : une seule équation non triviale, donc $dimE_{-1} = 3 - 1 = 2$. Une base :
en paramétrant $x = -y - z$,

$X = \left(-yy- z\right) = y \left(-11\right) + z \left(-01\right).$

$\left( z \right) \left( 0 \right) \left( 1 \right)$

$E_{\lambda1} = E_{-1} = \{(x,y,z) \vert x + y + z = 0\} = Vect\bigl((-1,1,0)^{\top},(-1,0,1)^{\top}\bigr), dimE_{-1} = 2.$

$\square$

**Rédaction (c).** $A$ est diagonalisable si et seulement si la somme des dimensions de ses sousespaces propres vaut $3$ (autrement dit si, pour chaque valeur propre, la dimension du sous-espace
propre égale la multiplicité dans $\chi_{A}$). Ici

$dimE_{-1} + dimE_{2} = 2 + 1 = 3 = dim\mathbb{R}^{3}.$

$A$ est diagonalisable $: A = PDP^{-1}$ avec $D = \left(\left(-001 -001 002\right)\right), P = \left(\left(-101 -011 111\right)\right).$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer en (b) : les trois équations du
système sont identiques, ce qui est la raison profonde pour laquelle $dimE_{-1} = 2$ et donc pour
laquelle $A$ est diagonalisable. Un candidat qui « résout » ce système comme un système $3 \times 3$
générique risque de conclure à tort $dim = 1$. Deuxième exigence : justifier $dimE_{-1} = 2$ proprement
— soit par le théorème du rang ( $rg(A + I) = 1$ car les trois lignes sont égales et non nulles, donc
$dimker = 3 - 1 = 2$), soit en exhibant une famille libre de deux vecteurs. Troisième : le critère
de diagonalisabilité doit être énoncé, pas seulement appliqué. Remarque bonus : $A = J - I_{3}$ est
symétrique réelle, donc diagonalisable par le théorème spectral — argument parfaitement recevable
et beaucoup plus rapide, à condition qu'il figure au programme de la filière; mieux vaut le donner
en complément d'une preuve par les dimensions que de s'y fier seul.

**Question 3**

**Stratégie.** Écrire $A = B - I$ avec $B$ la matrice de coefficients tous égaux à $1$, justifier la
commutation $BI = IB$ pour appliquer le binôme, calculer $B^{k}$ par récurrence, puis reconnaître une
somme binomiale tronquée.
**Rédaction (a).** Coefficient par coefficient : $B - I_{3}$ a pour coefficients diagonaux $1 - 1 = 0$ et
pour coefficients hors diagonale $1 - 0 = 1$. C'est exactement $A$ :

$A = B - I_{3}$ avec $B = \left(\left(111 111 111\right)\right).$

$\square$

**Rédaction (b).** La formule du binôme de Newton est valable dans un anneau non commutatif
à condition que les deux termes commutent. Ici $A = B + (-I_{3})$ et

$B \times (-I_{3}) = -B = (-I_{3}) \times B,$

puisque $I_{3}$ commute avec toute matrice. Donc, pour $n \in \mathbb{N}$,

$A^{n} = (B + (-I_{3}))^{n} = \sum_{k=0}^{n}\bigl(nk\bigr)B^{k}(-I_{3})^{n-k} = \sum_{k=0}^{n}\bigl(nk\bigr)(-1)^{n-k}B^{k},$

car $(-I_{3})^{n-k} = (-1)^{n-k}I_{3}$ et $MI_{3} = M$.

$A^{n} = \sum_{k=0}^{n}\bigl(nk\bigr)(-1)^{n-k}B^{k}$

$\square$

**Rédaction (c).** Calcul direct : chaque coefficient de $B^{2}$ vaut $\sum_{j=1}^{3} 1 \times 1 = 3$, donc

$B^{2} = \left(\left(333 333 333\right)\right) = 3B.$

Montrons par récurrence sur $k \geqslant 1$ la propriété $\mathcal{P}(k) : B^{k} = 3^{k-1}B$. Initialisation : $B^{1} = 3^{0}B = B$.
Hérédité : si $B^{k} = 3^{k-1}B$ alors $B^{k+1} = B^{k} \times B = 3^{k-1}B^{2} = 3^{k-1} \times 3B = 3^{k}B$. D'où

$B^{2} = 3B$ et $\forall k \in \mathbb{N}^{\ast}, B^{k} = 3^{k-1}B.$

$\square$
**Rédaction (d).** Soit $n \in \mathbb{N}^{\ast}$. On isole le terme $k = 0$ de la somme de (b), pour lequel $B^{0} = I_{3}$ :

$A^{n} = \bigl(n0\bigr)(-1)^{n}I_{3} + \sum_{k=1}^{n}\bigl(nk\bigr)(-1)^{n-k}B^{k} = (-1)^{n}I_{3} + \sum_{k=1}^{n}\bigl(nk\bigr)(-1)^{n-k}3^{k-1}B,$

en utilisant (c) pour $k \geqslant 1$. La matrice $B$ se factorise (les scalaires commutent) :

$A^{n} = (-1)^{n}I_{3} + \Bigl(\sum_{k=1}^{n}\bigl(nk\bigr)3^{k-1}(-1)^{n-k}\Bigr)B$

$\square$
**Rédaction (e).** Le binôme de Newton dans $\mathbb{R}$ donne

$\sum_{k=0}^{n}\bigl(nk\bigr)3^{k}(-1)^{n-k} = (3 + (-1))^{n} = 2^{n}.$

En retirant le terme $k = 0$, qui vaut $(-1)^{n}$ :

$\sum_{k=1}^{n}\bigl(nk\bigr)3^{k}(-1)^{n-k} = 2^{n} - (-1)^{n}.$

Enfin $3^{k-1} = \frac{3^{k}}{3}$, d'où

$\sum_{k=1}^{n}\bigl(nk\bigr)3^{k-1}(-1)^{n-k} = \frac{1}{3}\bigl(2^{n} - (-1)^{n}\bigr)$

$\square$
**Rédaction (f).** En reportant (e) dans (d), pour $n \geqslant 1$ :

$A^{n} = (-1)^{n}I_{3} + \frac{2^{n} - (-1)^{n}}{3} B.$

Comme $I_{3}$ apporte $1$ sur la diagonale et $B$ apporte $1$ partout, on obtient une matrice de la forme
annoncée avec
$a_{n} = (-1)^{n} + \frac{2^{n} - (-1)^{n}}{3} = \frac{3(-1)^{n} + 2^{n} - (-1)^{n}}{3} = \frac{2^{n} + 2(-1)^{n}}{3}, b_{n} = \frac{2^{n} - (-1)^{n}}{3}.$

Pour $n = 0$ ces formules donnent $a_{0} = \frac{1+2}{3} = 1$ et $b_{0} = \frac{1-1}{3} = 0$, c'est-à-dire $A^{0} = I_{3}$ : la formule est
donc valable pour tout $n \in \mathbb{N}$.

$\forall n \in \mathbb{N}, A^{n} = \left(\left(abb_{n}^{n} abb_{n}^{n} abb_{n}^{n}\right)\right), a_{n} = \frac{2^{n} + 2(-1)^{n}}{3}, b_{n} = \frac{2^{n} - (-1)^{n}}{3}.$

$n n n$
$\square$

Vérification sur les premières valeurs :

$\frac{n 0 1 2 3 4 5}{a_{n} 1 0 2 2 6 10}$

$b_{n} 0 1 1 3 5 11$

On contrôle par exemple $A^{2} = (B -I)^{2} = B^{2} -2B +I = 3B -2B +I = B +I$, dont les coefficients
diagonaux valent $2$ et les autres $1$ : conforme à $a_{2} = 2$, $b_{2} = 1$.
**Commentaire du correcteur.** La question 3(b) est celle où l'on est noté sur la justification
et non sur le résultat : l'énoncé dit « en justifiant l'utilisation de la formule du binôme », donc il
faut écrire noir sur blanc que $B$ et $-I_{3}$ commutent. Une copie qui applique le binôme sans un mot
perd l'essentiel du crédit de la question. Deuxième piège : en (d), le terme $k = 0$ doit être sorti
avant d'appliquer $B^{k} = 3^{k-1}B$, formule fausse pour $k = 0$ (elle donnerait $B^{0} = \frac{1}{3}B$ au lieu de $I_{3}$).
Troisième piège : en (e), on ne peut pas factoriser $\frac{1}{3}$ d'une somme où figurerait encore le terme $k = 0$.
Enfin, l'énoncé de (f) demande « pour tout $n \in \mathbb{N}$ » alors que (d) et (e) sont établis pour $n \geqslant 1$ : il
faut donc vérifier le cas $n = 0$ à part, ce qui marche, mais l'omettre est une faille logique. Le contrôle
numérique sur $A^{2}$, immédiat, mérite d'être écrit : il coûte deux lignes et sécurise toute la question.
## Exercice 2 — Partie B : un système récurrent linéaire

On cherche $(u_{n}),(v_{n}),(w_{n})$ vérifiant $u_{n+1} = v_{n} + w_{n}$, $v_{n+1} = u_{n} + w_{n}$, $w_{n+1} = u_{n} + v_{n}$, et on pose
$X_{n} = (u_{n},v_{n},w_{n})^{\top} \in \mathcal{M}_{3,1}(\mathbb{R})$.

**Question 4**

**Stratégie.** Traduire matriciellement le système : il suffit d'identifier la matrice des coefficients.
**Rédaction.** Pour tout $n \in \mathbb{N}$,

$AX = \left(01 10 11\right)\left(uv_{n}\right) = \left(01 \cdot\cdot uu_{n} ++ 10 \cdot\cdot vv_{n} ++ 11 \cdot\cdot ww_{n}\right) = \left(uv_{n} ++ww_{n}\right) = \left(uv_{n+1}\right) = X .$
$n \left(1 1 0\right)\left(w_{n}^{n}\right) \left(1 \cdot u_{n}^{n} + 1 \cdot v_{n}^{n} + 0 \cdot w_{n}^{n}\right) \left(u_{n}^{n} + v_{n}^{n}\right) \left(w_{n+1}^{n+1}\right) n^{+1}$

$\forall n \in \mathbb{N}, X_{n+1} = AX_{n}$

$\square$

**Commentaire du correcteur.** Question de traduction, à traiter en trois lignes mais sans sauter
le calcul : écrire « c'est évident » ne vaut rien, écrire le produit matriciel ligne par ligne vaut tous les
points. Le seul risque réel est de transposer le système, c'est-à-dire de lire les coefficients en colonnes :
ici $A$ est symétrique, donc l'erreur est invisible — raison de plus pour rédiger proprement, car sur
une variante non symétrique de l'exercice elle serait fatale.

**Question 5**

**Stratégie.** Récurrence immédiate à partir de la relation précédente.
**Rédaction.** Montrons par récurrence que $X_{n} = A^{n}X_{0}$ pour tout $n \in \mathbb{N}$. Initialisation : $A^{0}X_{0} =$
$I_{3}X_{0} = X_{0}$. Hérédité : si $X_{n} = A^{n}X_{0}$, alors $X_{n+1} = AX_{n} = A(A^{n}X_{0}) = A^{n+1}X_{0}$ par associativité
du produit matriciel.
$\forall n \in \mathbb{N}, X_{n} = A^{n}X_{0}$

$\square$

**Commentaire du correcteur.** L'initialisation à $n = 0$ nécessite la convention $A^{0} = I_{3}$ : la
rappeler est un réflexe de rigueur. Deuxième point : ne pas écrire $X_{n} = X_{0}A^{n}$, produit qui n'a

même pas de sens dimensionnel ( $X_{0}$ est $3 \times 1$). La récurrence tient en quatre lignes et il ne faut pas
la remplacer par des points de suspension (« $X_{n} = AX_{n-1} = A^{2}X_{n-2} = ...$ ») : c'est admis en
pratique mais formellement insuffisant.

**Question 6**

**Stratégie.** Deux voies : appliquer la formule de la question 3(f), ou remarquer que $X_{0} = (1,1,1)^{\top}$
est vecteur propre de $A$ pour la valeur propre $2$. On donne les deux, la seconde servant de vérification.
**Rédaction.** Voie 1 (formule de 3(f)). Avec $X_{0} = (1,1,1)^{\top}$,

$X_{n} = A^{n}X_{0} = \left(\left(abb_{n}^{n} abb_{n}^{n} abb_{n}^{n}\right)\right)\left(\left(111\right)\right) = \left(\left(aaa_{n}^{n} +++ 222bbb_{n}^{n}\right)\right),$

$n n n n n$
et
$a_{n} + 2b_{n} = \frac{2^{n} + 2(-1)^{n}}{3} + 2 \cdot \frac{2^{n} - (-1)^{n}}{3} = \frac{2^{n} + 2(-1)^{n} + 2 \cdot 2^{n} - 2(-1)^{n}}{3} = \frac{3 \cdot 2^{n}}{3} = 2^{n}.$

Voie 2 (vecteur propre). Chaque ligne de $A$ a pour somme $2$, donc $AX_{0} = 2X_{0}$ : $X_{0}$ est vecteur
propre associé à $\lambda_{2} = 2$. Par récurrence immédiate, $A^{n}X_{0} = 2^{n}X_{0}$.

Les deux voies donnent le même résultat :

$n \left(1\right) n$
$X_{n} = 2 \left(11\right),$ donc $\forall n \in \mathbb{N}, u_{n} = v_{n} = w_{n} = 2 .$

$\square$

**Commentaire du correcteur.** Le résultat se devine immédiatement (par symétrie, $u_{0} = v_{0} =$
$w_{0}$ entraîne $u_{n} = v_{n} = w_{n}$, et alors $u_{n+1} = 2u_{n}$), mais l'énoncé demande de « déterminer le vecteur
$X_{n}$ », donc de passer par $A^{n}$ : la voie 1 est celle attendue, la voie 2 est un excellent contrôle qu'il est
judicieux d'ajouter en deux lignes. L'erreur de calcul possible est dans $a_{n}+2b_{n}$ : les termes en $(-1)^{n}$
doivent se compenser exactement — s'ils ne se compensent pas, c'est que $a_{n}$ ou $b_{n}$ est faux, ce qui
renvoie à la question 3(f). Signalons aussi qu'un candidat qui n'aurait pas réussi la partie A peut
traiter cette question en toute autonomie par l'argument de symétrie, et doit le faire : abandonner une
question parce qu'une question antérieure a échoué est le plus mauvais calcul possible en concours.
## Exercice 3 — Partie A : étude de la transformation

$\lambda \in \mathbb{C}$ de module $1$, $\lambda /= 1$, $f : \mathbb{C} \rightarrow \mathbb{C}$, $z \mapsto \lambda z$, et $z_{n+1} = f(z_{n})$ avec $z_{0} \in \mathbb{C}^{\ast}$.

**Question 1**

**Stratégie.** Multiplicativité du module.
**Rédaction.** Pour $z \in \mathbb{C}$, $\vert f(z)\vert = \vert\lambda z\vert = \vert\lambda\vert\vert z\vert = 1 \times \vert z\vert = \vert z\vert$.

$\forall z \in \mathbb{C}, \vert f(z)\vert = \vert z\vert$

Autrement dit, $f$ est une isométrie de $\mathbb{C}$ fixant $0$ : c'est la rotation de centre $O$ et d'angle $arg(\lambda)$. $\square$

mcoérer **C**.ec **o** At **m** ejmo **m** uetn **e** etr **n** t **t** lo **a**'iu **i** n **r** tt **e** eler **d** prr **u** eéstt **c** ae **o** ti **r** do **r** en **e** l **c**'ge **t** éx **e** oe **u** mr **r** cé**.** ictUreinq:euleelsig(qnruoeetassuttiiffioonnts, dm4e,a7cis,en1lat2rpeerto $O$ 1p)3rinséot'enéstt $\vert z$ t $z$ p $o^{\prime}$ ua $\vert$ st $=$ eesx $\vert$ d $z$ ig $\vert$ e $\vert$ sé $z^{\prime}$ c $\vert$ iocdinosmiétqaêuisterneocrneiesonmdtee-

cette seule identification.

**Question 2**

**Stratégie.** Ramener à une équation produit, en exploitant $\lambda /= 1$.
**Rédaction.** Pour $z \in \mathbb{C}$,

$f(z) = z \Leftarrow\Rightarrow \lambda z = z \Leftarrow\Rightarrow (\lambda - 1)z = 0.$

Le corps $\mathbb{C}$ étant intègre et $\lambda - 1 /= 0$ (car $\lambda /= 1$), on en déduit $z = 0$. Réciproquement $f(0) = 0$.

$\{z \in \mathbb{C} \vert f(z) = z\} = \{0\}$

$\square$

**Commentaire du correcteur.** Le piège est de « diviser par $z$ » pour obtenir $\lambda = 1$ et conclure
à l'absence de solution : on oublie alors $z = 0$, qui est précisément l'unique solution. La bonne
rédaction met tout d'un même côté et factorise. L'hypothèse $\lambda /= 1$ est ici essentielle : si $\lambda = 1$, $f$
serait l'identité et tout $z$ conviendrait — le mentionner montre qu'on a lu l'énoncé.

**Question 3**

**Stratégie.** Écrire $z$ sous forme trigonométrique et multiplier les exponentielles.
Alor **R** s **édaction.** Soit $z \in \mathbb{C}^{\ast}$, d'écriture trigonométrique $z = re^{i\varphi}$ avec $r = \vert z\vert > 0$ et $\varphi = arg(z)$.

$f(z) = \lambda z = e^{i\theta} re^{i\varphi} = re^{i(\varphi+\theta)},$

et comme $r > 0$ cette écriture est bien une forme trigonométrique de $f(z)$. Donc

$arg\bigl(f(z)\bigr) \equiv arg(z) + \theta (mod 2\pi)$

Pour $z = 0$, $f(z) = 0$ n'a pas d'argument : l'énoncé de la propriété se restreint à $\mathbb{C}^{\ast}$. $\square$

**Commentaire du correcteur.** La formulation « modulo $2\pi$ » de l'énoncé n'est pas décorative :
l'argument n'est défini qu'à $2\pi$ près, écrire une égalité stricte $arg(f(z)) = arg(z) + \theta$ est un abus
qu'il vaut mieux éviter (le membre de droite peut sortir de l'intervalle principal). Deuxième point
de rigueur : exclure $z = 0$. Ces deux détails, isolément anodins, sont exactement ce qui sépare une
réponse correcte d'une réponse « exacte ».

**Question 4**

**Stratégie.** Décrire $D$ en forme trigonométrique, appliquer $f$ terme à terme et reconnaître une
demi-droite.
ou n **R** u **é** ls **d**, **a** s **c** oi **t** t **io** $D$ **n.** $=$ L $\{$ a $t$ d $\vert$ e $t$ m $\in$ i-d $\mathbb{R}$ roi $\}$ te $=D\{t=e_{i\cdot}\{_{0}z\vert \in t \geqslant\mathbb{C}0\vert\}I$. $m$ D $(z$ o$)$ nc $= 0, Re(z) \geqslant 0\}$ est l'ensemble des réels positifs

$+$

$f(D) = \{\lambda t \vert t \geqslant 0\} = \{te^{i\theta} \vert t \geqslant 0\}.$

C'est la demi-droite fermée d'origine $O$ et de vecteur directeur d'affixe $e^{i\theta}$, c'est-à-dire l'image de $D$
par la rotation de centre $O$ et d'angle $\theta$.

$f(D) = \{te^{i\theta} \vert t \in \mathbb{R}_{+}\} =$ demi-droite d'origine $O$ faisant l'angle $\theta$ avec $D.$

$Im$
$f(D)$

$\theta$

$O D Re$

$\square$

**Commentaire du correcteur.** Deux exigences. D'abord, $f(D)$ est une demi-droite, pas une
droite : l'image d'un point d'abscisse $t \geqslant 0$ garde son module $t \geqslant 0$, donc la partie « négative »
n'apparaît jamais. Ensuite, la figure doit faire apparaître l'angle $\theta$ ; la dessiner sans indiquer l'angle,
ou en prenant $\theta = \pi$ par commodité, revient à traiter un cas particulier. Bonne pratique : tracer en
pointillés les arcs qui joignent quelques points de $D$ à leurs images, ce qui rend visible la conservation
du module (question 1) — le correcteur y voit la cohérence entre les questions.
## Exercice 3 — Partie B : étude de la suite $(z_{n})$

**Question 5**

**Stratégie.** Récurrence sur $n$.
**Rédaction.** Montrons $\mathcal{P}(n) : z_{n} = \lambda^{n}z_{0}$ par récurrence. Initialisation : $\lambda^{0}z_{0} = z_{0}$. Hérédité : si
$z_{n} = \lambda^{n}z_{0}$, alors $z_{n+1} = \lambda z_{n} = \lambda \cdot \lambda^{n}z_{0} = \lambda^{n+1}z_{0}$.

$\forall n \in \mathbb{N}, z_{n} = \lambda^{n}z_{0}$

$\square$

**Commentaire du correcteur.** La suite est géométrique de raison $\lambda$ : on peut aussi invoquer
directement le cours sur les suites géométriques complexes. Dans les deux cas, il faut poser l'initialisation à $n = 0$ (avec $\lambda^{0} = 1$) et non à $n = 1$.

**Question 6**

**Rédaction.** $\vert z_{n}\vert = \vert\lambda^{n}z_{0}\vert = \vert\lambda\vert^{n}\vert z_{0}\vert = 1^{n}\vert z_{0}\vert = \vert z_{0}\vert$.

$\forall n \in \mathbb{N}, \vert z_{n}\vert = \vert z_{0}\vert$

$\square$

créadtia **C** vcit **o** tié **m** ond **m** utom **e** u **n** ot **t** d **a** au **i** u **r** lse **e** s.iO **d** v **u** nal **c** pa **o** bo **r** ule **r** v **e** ae **c** itt **t** q **e** au **u** uis **r** sr**.** iéUuennticlshiesaueîlnlpeerotirlnaatvqtaueilechsdtnéioijqànuf1eaip:t $\vert$ a. $\lambda r^{n}$ r $\vert$ é $=$ cur $\vert\lambda$ re $\vert^{n}$ n,cceo(n $\vert z$ s $é_{n}q_{+}u_{1}$ e $\vert$ n $=$ ce $\vert f$ d $($ e $zl_{n}$ a$)\vert$ m $=$ ul $\vert$ t $zi_{n}$ p $\vert$ l)i-,

**Question 7**

$\vert z \vert$ **R** d' **é** a **d** p **a** rè **c** s **ti** l **o** a **n** q**.** uNesottioonns6 $M$. $D_{n}$ olnecp $M$ ointeds'taffià dxeist $za_{n}$ necte $O$ concesltuaindte'a $\vert$ ffi $z$ x $\vert$ ed $0$ e. $O$ Al:ors $OM_{n} = \vert z_{n} - 0\vert = \vert z_{n}\vert =$
$0 n 0$

$\forall n \in \mathbb{N}, M_{n} \in \mathcal{C}(O,\vert z_{0}\vert),$ cercle de centre $O$ et de rayon $\vert z_{0}\vert.$

Ce cercle est bien non dégénéré puisque $z_{0} \in \mathbb{C}^{\ast}$ donc $\vert z_{0}\vert > 0$. $\square$

**Commentaire du correcteur.** Question de traduction géométrique, valant surtout par la définition rappelée : le cercle de centre $\Omega$ et de rayon $r$ est l'ensemble des points $M$ tels que $\Omega M = r$,
ecterlcaled»istaanucneseenntsr)e:dce'eusxt pl'ouinnitqsude'auffisaxgeesd $a$ e$,b$ l'hvyapuott $\vert$ h $b$ è$-$ se $az\vert$. $\in$ Ne $\mathbb{C}p_{\ast}$ adsaonusbcleietrteqquuee $\vert$ s $zt_{0}$ io $\vert$ n $>$. $0$ (donc que «
$0$

**Question 8**

**Stratégie.** (a) Écrire $\frac{\theta}{2\pi}$ comme un quotient d'entiers et prendre $p$ égal au dénominateur. (b)
En déduire la périodicité par la formule de la question 5.
**Rédaction (a).** Supposons $\frac{\theta}{2\pi} \in \mathbb{Q}$ : il existe $a \in \mathbb{Z}$ et $p \in \mathbb{N}^{\ast}$ tels que $\frac{\theta}{2\pi} = \frac{a}{p}$, c'est-à-
dire $\theta = \frac{2a\pi}{p}$ (quitte à changer les signes de $a$ et du dénominateur, on peut toujours prendre le
dénominateur strictement positif). Alors

$\lambda^{p} = \bigl(e^{i\theta}\bigr)^{p} = e^{ip\theta} = e^{i\cdot2a\pi} = 1.$

$\exists p \geqslant 1, \lambda^{p} = 1$

$\square$
**Rédaction (b).** Avec ce $p \geqslant 1$, pour tout $n \in \mathbb{N}$,

$z_{n+p} = \lambda^{n+p}z_{0} = \lambda^{p}\lambda^{n}z_{0} = 1 \times \lambda^{n}z_{0} = z_{n}.$

Donc $(z_{n})$ est périodique, de période $p$.

$(z_{n})_{n\in\mathbb{N}}$ est périodique de période $p.$

$\square$
**Commentaire du correcteur.** Deux subtilités de rédaction. La première : la définition de $\mathbb{Q}$
donne $\frac{\theta}{2\pi} = \frac{a}{b}$ avec $b \in \mathbb{Z}^{\ast}$, pas nécessairement $b > 0$; il faut donc dire un mot pour se ramener
à un dénominateur positif, puisque l'énoncé exige $p \geqslant 1$. La seconde : la définition de « période »
donnée par l'énoncé n'impose pas la minimalité — $p$ est **une** période, pas nécessairement la plus
petite. Beaucoup de candidats perdent du temps à chercher la période minimale, qui vaut en réalité
$\frac{p}{pgcd(a,p)}$ ; ce n'est pas demandé. Enfin, la formule $(e^{i\theta})^{p} = e^{ip\theta}$ est la formule de Moivre : la citer
coûte trois mots et sécurise le calcul.

**Question 9**

**Stratégie.** Raisonner par l'absurde : une période fournirait une relation $\lambda^{p} = 1$, donc la rationalité de $\frac{\theta}{2\pi}$.

**Rédaction.** Supposons $\frac{\theta}{2\pi} \in/ \mathbb{Q}$ et $z_{0} /= 0$, et supposons par l'absurde que $(z_{n})$ soit périodique
de période $p \in \mathbb{N}^{\ast}$. En particulier $z_{p} = z_{0}$, c'est-à-dire $\lambda^{p}z_{0} = z_{0}$, soit $(\lambda^{p} - 1)z_{0} = 0$. Comme $z_{0} /= 0$
et $\mathbb{C}$ est intègre, $\lambda^{p} = 1$, donc $e^{ip\theta} = 1$, donc il existe $k \in \mathbb{Z}$ tel que $p\theta = 2k\pi$. Alors

$\frac{\theta}{2\pi} = \frac{k}{p} \in \mathbb{Q},$

ce qui contredit l'hypothèse. Donc $(z_{n})$ n'est pas périodique.

$\frac{\theta}{2\pi} \in/ \mathbb{Q}$ et $z_{0} /= 0 =\Rightarrow (z_{n})_{n\in\mathbb{N}}$ n'est pas périodique.

Si $z_{0} = 0$, la suite est constante nulle, donc périodique (de période $1$) : l'hypothèse $z_{0} /= 0$, déjà
contenue dans $z_{0} \in \mathbb{C}^{\ast}$, est indispensable. $\square$

**Commentaire du correcteur.** Le mécanisme est celui de la question 8 lu à l'envers, et c'est ce
qu'il faut voir : les questions 8 et 9 établissent ensemble l'équivalence « $(z_{n})$ périodique $\Leftarrow\Rightarrow \frac{\theta}{2\pi} \in \mathbb{Q}$
» (pour $z_{0} /= 0$). Deux points de rigueur. D'une part, il suffit d'utiliser la périodicité en $n = 0$ : inutile
d'écrire la relation pour tout $n$. D'autre part, le passage de $\lambda^{p}z_{0} = z_{0}$ à $\lambda^{p} = 1$ exige explicitement
$z_{0} /= 0$ — c'est exactement la parenthèse « (sauf si $z_{0} = 0$) » de l'énoncé, et l'ignorer rend la preuve
fausse. Signalons enfin, sans que ce soit exigible, la conséquence forte de ce résultat : dans le cas
icrerractlieondneerla,yloesn $z\vert z_{n} \vert$ so—ntcd'eesutxceà qdueiufxerdaistteirnmctisneertll''aelngsoermithbmlee $\{$ d $z_{n}$ e l $\vert$ a $n$ qu $\in$ es $\mathbb{N}$ ti $\}$ ones1t5e.n fait dense dans le

$0$
## Exercice 3 — Partie C : application numérique

Ici $z_{0} = 1+i$, $N \in \mathbb{N}^{\ast}$, $\mathbb{U}_{N}$ désigne l'ensemble des racines $N$-ièmes de l'unité, $\lambda \in \mathbb{U}_{N}$, et $\mathcal{C}_{r}$ le cercle
de centre $0$ et de rayon $r > 0$.

**Question 10**
$\sqrt{1^{2} + 1^{2}}$
**Rédaction.** $r_{0} = \vert1 + i\vert =$ , donc
$\sqrt{2}$
$r_{0} =$
$\sqrt{2} i_{\pi/4}$
On peut préciser $z_{0} = e$ . $\square$

Dquoens **C** ntie **o** or **m** na **m** 1u5 **e**.p **n** a **t** s **a** sa **ir** g **e** e l **d** a **u** fo **c** rm **or** e **re** tr **c** i **t** g **e** o **u** n **r** o**.** mLéterisqeuuel criosmqupelèteest $\surd d^{\frac{'é}{2}}ec^{i\pi}$ r $i^{/}r^{4}$ ee $\vert$ s $1$ t $+$ un $i\vert$ in $=$ ve $2$ stiesnseomuebnltiaunttilleaproaucrinlea.

**Question 11**

**Rédaction.** Par définition, $\lambda \in \mathbb{U}_{N}$ signifie $\lambda^{N} = 1$. En écrivant $\lambda = \rho e^{i\alpha}$ avec $\rho > 0$, la relation
$\rho^{N}e^{iN\alpha} = 1$ impose $\rho^{N} = 1$ donc $\rho = 1$, puis $N\alpha \in 2\pi\mathbb{Z}$, soit $\alpha = \frac{2k\pi}{N}$ avec $k \in \mathbb{Z}$; deux entiers $k$
congrus modulo $N$ donnent le même $\lambda$. Donc

$\lambda = e^{\frac{2ik\pi}{N}}$ pour un $k \in \{0,1,...,N - 1\}, \mathbb{U}_{N} = \Bigl\{e^{\frac{2ik\pi}{N}} \vert 0 \leqslant k \leqslant N - 1\Bigr\}, Card\mathbb{U}_{N} = N.$

En particulier $\theta = \frac{2k\pi}{N}$ et $\frac{\theta}{2\pi} = \frac{k}{N} \in \mathbb{Q}$. $\square$

**Commentaire du correcteur.** L'énoncé demande « l'expression sous forme trigonométrique »,
donc le module et l'argument : dire seulement « $\lambda = e^{2ik\pi/N}$ » sans justifier que le module vaut $1$ est
incomplet. Le vrai contenu de la question, en vue de la suite, est la remarque finale $\frac{\theta}{2\pi} = \frac{k}{N} \in \mathbb{Q}$ :
elle place immédiatement la situation dans le cas de la question 8. Attention aussi à la contrainte
$\lambda /= 1$ de l'énoncé général, qui exclut $k = 0$; la question 12 reste néanmoins vraie pour $k = 0$ (suite
constante).

**Question 12**

**Stratégie.** Appliquer la question 8 avec $p = N$, ou refaire le calcul directement.
**Rédaction.** Soit $\lambda \in \mathbb{U}_{N}$. Par définition $\lambda^{N} = 1$, donc pour tout $n \in \mathbb{N}$

$z_{n+N} = \lambda^{n+N}z_{0} = \lambda^{N}\lambda^{n}z_{0} = \lambda^{n}z_{0} = z_{n}.$

La suite $(z_{n})$ est donc périodique et $N \in \mathbb{N}^{\ast}$ en est une période.

$(z_{n})_{n\in\mathbb{N}}$ est périodique, de période $N.$

Précision (non demandée). Si $\lambda = e^{2ik\pi/N}$ avec $d = pgcd(k,N)$, la plus petite période est $\frac{N}{d}$ : en
effet $\lambda^{p} = 1 \Leftarrow\Rightarrow N \vert kp \Leftarrow\Rightarrow \frac{N}{d} \vert p$. $\square$

**Commentaire du correcteur.** Question courte, à ne pas surcharger : $N$ est une période, la
question ne demande pas la plus petite. Deux erreurs opposées se rencontrent : partir chercher la
période minimale (perte de temps, et risque d'erreur sur le pgcd), ou oublier de conclure que la
définition de périodicité de l'énoncé est bien satisfaite (« pour tout $n$ », et pas seulement pour
$n = 0$). Une phrase de plus, gratuite et appréciée : la périodicité était prévisible par la question 8,
puisque $\frac{\theta}{2\pi} = \frac{k}{N}$ est rationnel.

**Question 13**

**Stratégie.** Double inclusion, ou argument de cardinal après avoir montré une inclusion et l'injectivité.
**Rédaction.** Soit $\lambda \in \mathbb{U}_{N}$.
Inclusion $f(\mathbb{U}_{N}) \subset \mathbb{U}_{N}$. Soit $\mu \in \mathbb{U}_{N}$. Alors $(\lambda\mu)^{N} = \lambda^{N}\mu^{N} = 1 \times 1 = 1$, donc $f(\mu) = \lambda\mu \in \mathbb{U}_{N}$.
Inclusion réciproque. Soit $\nu \in \mathbb{U}_{N}$. Comme $\lambda /= 0$ (son module vaut $1$), posons $\mu = \lambda^{-1}\nu = \bar{\lambda}\nu$.
Alors $\mu^{N} = (\lambda^{-1})^{N}\nu^{N} = 1^{-1} \times 1 = 1$, donc $\mu \in \mathbb{U}_{N}$, et $f(\mu) = \lambda\mu = \nu$. Donc $\nu \in f(\mathbb{U}_{N})$.

$\mathbb{U} \mathbb{U} \mathbb{U}$
$\frac{\forall\lambda \in N, f( N) = N}{\prime \prime}$

Variante. $f$ est injective (si $\lambda\mu = \lambda\mu$ alors $\mu = \mu$ car $\lambda /= 0$); comme $\mathbb{U}_{N}$ est fini de cardinal $N$ et
que $f(\mathbb{U}_{N}) \subset \mathbb{U}_{N}$ avec $Cardf(\mathbb{U}_{N}) = N$, on conclut à l'égalité. $\square$

**Commentaire du correcteur.** Une seule inclusion ne suffit pas : l'énoncé demande une égalité
d'ensembles. C'est l'erreur dominante sur ce type de question, et elle coûte la moitié des points. Deux
rédactions sont acceptables : la double inclusion (la plus sûre) ou l'argument de cardinal (élégant
mais qui exige de justifier l'injectivité et la finitude). Sur le fond, la question dit que $\mathbb{U}_{N}$ est stable
par la multiplication par l'un quelconque de ses éléments : c'est la structure de groupe de $\mathbb{U}_{N}$, et $f$
y agit comme une permutation circulaire des $N$ sommets du polygone régulier. Le dire vaut mieux
que de le taire.

$Im$
$e^{i\pi/3}$

$f$
$1 Re$

$\mathbb{U}6$ et l'action de $f$ pour $\lambda = e^{i\pi/3}$ : une permutation circulaire

**Question 14**

**Stratégie.** Identifier $\theta$, tester la rationalité de $\frac{\theta}{2\pi}$ et appliquer la question 9.
$2_{i}\sqrt{2}_{\pi} \sqrt{2}$
**Rédaction.** Ici $\lambda = e$ , donc $\theta = 2 \pi$ et
$\sqrt{2}$
$\frac{\theta}{2\pi} = .$

$\sqrt{2} \sqrt{2} 2 2$
Or $\in/ \mathbb{Q}$ (irrationalité classique : si $= \frac{a}{b}$ sous forme irréductible, alors $a = 2b$ , donc $a$ est pair,
$a = 2a^{\prime}$, donc $2a^{\prime2} = b^{2}$ et $b$ est pair, ce qui contredit l'irréductibilité). Par ailleurs $z_{0} = 1 + i /= 0$.

La question 9 s'applique :

Non : la suite $(z_{n})_{n\in\mathbb{N}}$ n'est pas périodique.

Concrètement, les points $z_{n}$ sont deux à deux distincts et remplissent progressivement le cercle $\mathcal{C}^{\sqrt{2}}$
sans jamais repasser exactement par un point déjà visité. $\square$

**Commentaire du correcteur.** L $a_{\surd}$ uestion se répond en trois lignes, à co $\surd$ ition de ne pas se
$2_{i} \frac{q}{2}_{\pi} \frac{nd}{2}$
laisser impressionner par la notation $e$ : il faut simplem nt identifier $\theta = 2 \pi$ et former $\frac{\theta}{2\pi}$. Le
$\sqrt{2} \frac{e}{2}$
piège de lecture serait de croire $\theta =$ (auquel cas $\frac{\theta}{2\pi} = \frac{\surd}{2\pi}$, ég ement irrationnel — la conclusion
$\surd\frac{al}{2}$
serait la même, mais par chance). Rappeler l'irrationalité de , même brièvement, est apprécié :
c'est le seul fait non trivial mobilisé. Et il faut vérifier $z_{0} /= 0$, sans quoi la question 9 ne s'applique
pas.

**Question 15**

**Stratégie.** Boucle « tant que » sur $n$, avec mise à jour multiplicative $z_{n+1} = \lambda z_{n}$ ; la terminaison
repose sur la densité de l'orbite dans $\mathcal{C}_{r0}$, à justifier.
**Rédaction.** Existence du plus petit $n$. Puisque $\frac{\theta}{2\pi} \in/ \mathbb{Q}$, les $z_{n}$ sont deux à deux distincts (si
$z_{n} = z_{m}$ avec $n < m$, alors $\lambda^{m-n} = 1$ et $\frac{\theta}{2\pi} \in \mathbb{Q}$). Ils appartiennent tous au cercle $\mathcal{C}_{r0}$, qui est
compact : par le principe des tiroirs appliqué à un découpage du cercle en arcs de longueur $< \epsilon$,
d«peusuiasxsuatinencrdei»scesasuuc $n$ ccue $<$ nssiav $m$ recs vddéeeril $\lambda$ fi $o^{q}$ enngpturoe $\vert z$ u $g^{n}$ rre$-$ s $\epsilon$ se: $zn^{m}$ tto $\vert$ au $<$ ltor $z$ s $\epsilon$, $\in$ sudr $\mathcal{C}$ onlec ec $\vert$ se $\lambda$ t $r^{q}$ cal$-$ eppp $1$ ra $\vert$ orc $<$ hpéa $\epsilon$ sà$/$ d $r\epsilon^{0}$ e lpaovrnèegscupe $q$ aurr $=$ u $<$ n $m\epsilon z-$ et. $n$ nLe' $\geqslant$ enpse $1$ eu.mvLebnelest

$r0 n$
$\{n \in \mathbb{N} \vert \vert z_{n} - z\vert < \epsilon\}$ est donc une partie non vide de $\mathbb{N}$ : elle admet un plus petit élément.

Algorithme.

`from cmath import exp`
`from math import pi, sqrt`
```
def premier_indice(eps, z, theta, z0=complex(1, 1)):
"""Affiche et renvoie le plus petit n tel que |z_n - z| < eps,
ou z_n = lambda^n * z0 avec lambda = exp(i*theta).
Hypotheses : eps > 0, |z| = |z0| = sqrt(2), theta/(2*pi) irrationnel."""
lam = exp(1j * theta) # lambda = e^{i theta}, de module 1
n = 0
zn = z0 # zn contient z_n a chaque tour
while abs(zn - z) >= eps: # on continue tant que le critere n'est pas atteint
zn = lam * zn # passage de z_n a z_{n+1}
n = n + 1
print(n)
return n
```
Version en pseudo-code :
```
fonction premier_indice(eps, z, theta, z0)
lam <- exp(i*theta)
n <- 0
zn <- z0
tant que |zn - z| >= eps faire
zn <- lam * zn
n <- n + 1
fin tant que
```

`afficher n`
`retourner n`
`fin fonction`

L'algorithme ci-dessus termine et affiche le plus petit $n$ tel que $\vert z_{n} - z\vert < \epsilon.$
$\square$

**Commentaire du correcteur.** Trois exigences de fond. (i) Il faut une boucle « tant que »,
le nombre d'itérations étant inconnu; une boucle bornée serait hors sujet. (ii) La mise à jour doit
êeléttgr,eèsrumermutoeltuniptt,liaacuactcfiiuvlmedu(e $z$ lse $\leftarrow$ ilteésr $\lambda$ ae $z$ tr)iroeenutsrns—odn'aoprnarospsneeduritp; aleernc $\lambda$ p $o^{n}$ rrraritegiceqarulceeu,nlaérveàencochdrmaesqaulfliesoattntoatunr $z$ ts:,r $\leftarrow$ elecam $r$ lcou $z$ dleu$/$ rl $\vert$ e $z\lambda d^{n}\vert$ e,cro $z$ e $û_{n}$ mtdeaércrqhiuveeer

$n 0 n n$
qui distingue une très bonne copie. (iii) La terminaison doit être justifiée, et c'est le vrai contenu
mathématique de la question : elle repose sur la densité de $\{z_{n}\}$ dans $\mathcal{C}_{r0}$, elle-même conséquence de
l'irrationalité de $\frac{\theta}{2\pi}$ (questions 9 et 14). L'argument par tiroirs esquissé ci-dessus est le plus court
honnête; le résultat complet (équirépartition de Weyl) dépasse le programme et je ne l'invoque donc
pas comme acquis. Enfin, l'énoncé demande d'afficher $n$ : ne pas se contenter de le renvoyer.
## Exercice 4 — Partie A : convergence de $(a_{n})$

$a_{n} = \sum_{k=0}^{n} \frac{1}{k!}$ et $b_{n} = a_{n} + \frac{1}{n \cdot n!}$ pour $n \in \mathbb{N}^{\ast}$.

**Question 1**

**Stratégie.** Étudier les signes de $a_{n+1} - a_{n}$ et $b_{n+1} - b_{n}$ (le second calcul demande une mise
au même dénominateur soigneuse), puis appliquer la définition des suites adjacentes et le théorème
correspondant.
**Rédaction (a).** Pour $n \geqslant 1$,

$a_{n+1} - a_{n} = \sum_{k=0}^{n+1} \frac{1}{k!} - \sum_{k=0}^{n} \frac{1}{k!} = \frac{1}{(n + 1)!} > 0.$

$(a_{n})_{n\in\mathbb{N}}\ast$ est strictement croissante
$\square$
**Rédaction (b).** Pour $n \geqslant 1$,

$b_{n+1} - b_{n} = \{(a_{n+1} - a_{n}\})+\frac{1}{(n + 1)(n + 1)!} - \frac{1}{n \cdot n!} = \frac{1}{(n + 1)!}\Bigl(1 + \frac{1}{n + 1}\Bigr) - \frac{1}{n \cdot n!}.$

$=\frac{\}\{_{1}}{(n+1)!}$

Comme $(n + 1)! = (n + 1)n!$, on met tout sur le dénominateur $n!$ :

$b_{n+1} - b_{n} = \frac{1}{n!} \bigl(\frac{n + 2}{(n + 1)^{2}} - \frac{1}{n}\bigr) = \frac{1}{n!} \cdot \frac{n(n + 2) - (n + 1)^{2}}{n(n + 1)^{2}},$

et $n(n + 2) - (n + 1)^{2} = n^{2} + 2n - n^{2} - 2n - 1 = -1$, d'où

$b_{n+1} - b_{n} = \frac{-1}{n!n(n + 1)^{2}}.$

Ce nombre est strictement négatif pour $n \geqslant 1$.

$b_{n+1} - b_{n} = -\frac{1}{n(n + 1)^{2} n!} < 0,$ donc $(b_{n})$ est strictement décroissante

$\square$

**Rédaction (c).** Deux suites sont dites adjacentes si l'une croît, l'autre décroît, et si leur différence
tend vers $0$. Ici $(a_{n})$ croît, $(b_{n})$ décroît et

$b_{n} - a_{n} = \frac{1}{n \cdot n!} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$

car $n \cdot n! \rightarrow +\infty$. Donc $(a_{n})_{n\in\mathbb{N}}\ast$ et $(b_{n})_{n\in\mathbb{N}}\ast$ sont adjacentes.

$\square$

**Rédaction (d).** Le théorème des suites adjacentes affirme que deux suites adjacentes convergent
et ont la même limite. Donc $(a_{n})$ converge vers un réel $\ell$, et $(b_{n})$ converge vers ce même $\ell$. De plus,
la croissance de $(a_{n})$ et la décroissance de $(b_{n})$ donnent l'encadrement, valable pour tout $n \geqslant 1$,

$a_{n} \leqslant \ell \leqslant b_{n} = a_{n} + \frac{1}{n \cdot n!}.$

$(a_{n})$ converge vers un réel $\ell,$ avec $a_{n} \leqslant \ell \leqslant a_{n} + \frac{1}{n \cdot n!}$

$\square$

**Commentaire du correcteur.** La sous-question (b) est le seul obstacle calculatoire : il faut
voir $(n + 1)! = (n + 1)n!$ et mener la mise au même dénominateur jusqu'au bout. Le numérateur
$n(n + 2) - (n + 1)^{2} = -1$ est le petit miracle de l'exercice — s'il ne vaut pas $-1$, c'est qu'il y
a une erreur. Piège fréquent : écrire $b_{n+1} = a_{n+1} + \frac{1}{n\cdot n!}$ en oubliant de remplacer $n$ par $n + 1$
dans le terme correctif. Sur (c), il ne suffit pas que l'une croisse et l'autre décroisse : la condition
Ed $b^{n}$ èns$-$ fimn $a$ a $l^{n}$'ien $\rightarrow$ ntcean $0$ daernesttmfiaennidttigsdpaege(nndse)ar,bdbleuie(ntseiqmnuopensn.leosndeexupxlicsiuteitmesenpteudvemenatncdoén,vseerrgaelravcelresf ddeeslalimpaitretisedCiff:élreenptoesse)r.

**Question 2**

**Stratégie.** (a) Encadrer $e^{-t}$ par croissance de l'exponentielle, multiplier par $t^{n} \geqslant 0$ et intégrer
(croissance de l'intégrale). (b) Passer à la limite dans l'expression de $\varphi_{n}$ par encadrement.
**Rédaction (a).** La fonction $t \mapsto e^{-t}$ est décroissante sur $[0,1]$ (dérivée $-e^{-t} < 0$), donc pour
$t \in [0,1]$,
$e^{-1} \leqslant e^{-t} \leqslant e^{0} = 1,$ soit $\frac{1}{e} \leqslant e^{-t} \leqslant 1.$

En multipliant par $t^{n} \geqslant 0$ (l'inégalité est préservée) : $\frac{t^{n}}{e} \leqslant t^{n}e^{-t} \leqslant t^{n}$ pour tout $t \in [0,1]$. Les trois
fonctions étant continues sur $[0,1]$, la croissance de l'intégrale sur $[0,1]$ (avec $0 \leqslant 1$) donne

$\frac{1}{e} \int_{0}^{1} t^{n} dt \leqslant \int_{0}^{1} t^{n}e^{-t} dt \leqslant \int_{0}^{1} t^{n} dt,$ et $\int_{0}^{1} t^{n} dt = \Bigl[\frac{t^{n+1}}{n + 1}\Bigr]_{0}^{1} = \frac{1}{n + 1}.$

$\forall n \in \mathbb{N}, \frac{1}{e(n + 1)} \leqslant f_{n} \leqslant \frac{1}{n + 1}$

$\square$

**Rédaction (b).** Pour $n \in \mathbb{N}$, $n! \geqslant 1$ donc

$0 \leqslant \frac{f_{n}}{n!} \leqslant \frac{1}{(n + 1)n!} = \frac{1}{(n + 1)!} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Par encadrement, $\frac{fn}{n!} \rightarrow 0$, donc $\varphi_{n} = e\Bigl(1 - \frac{fn}{n!}\Bigr) \rightarrow e(1 - 0) = e$.

$(\varphi_{n})_{n\in\mathbb{N}}$ converge et $n_{\rightarrow}lim_{+\infty}\varphi_{n} = e$

$\square$

**Commentaire du correcteur.** En (a), l'ordre des opérations compte : on encadre $e^{-t}$, puis on
multiplie par $t^{n}$ (positif sur $[0,1]$ — le préciser), puis on intègre. Multiplier par $t^{n}$ sans signaler sa
positivité, ou intégrer sans mentionner que les bornes sont dans le bon ordre, sont les deux fautes
de rigueur classiques. En (b), la majoration $\frac{fn}{n!} \leqslant \frac{1}{(n+1)!}$ est plus fine que nécessaire mais gratuite;
l'essentiel est d'obtenir un encadrement par deux suites de limite $0$ (théorème des gendarmes). Notons
que la minoration $f_{n} \geqslant \frac{1}{e(n+1)} > 0$ ne sert pas ici, mais garantit $f_{n} > 0$, ce qui servira implicitement
en question 3 : $\varphi_{n} < e$ pour tout $n$, donc $a_{n} < e$.

**Question 3**

**Stratégie.** (a) Calculs directs. (b) Intégration par parties. (c) Report dans la définition de $\varphi_{n}$.
(d) Comparaison des deux récurrences et récurrence sur $n$. (e) Conclusion par unicité de la limite.

**Rédaction (a).**

$f_{0} = \int_{0}^{1} e^{-t} dt = \bigl[-e^{-t}\bigr]_{0}^{1} = 1 - e^{-1}, \varphi_{0} = e\Bigl(1 - \frac{f_{0}}{0!}\Bigr) = e\bigl(1 - 1 + e^{-1}\bigr) = e \cdot e^{-1} = 1.$

$f_{0} = 1 - \frac{1}{e}, \varphi_{0} = 1$

$\square$
**Rédaction (b).** Soit $n \in \mathbb{N}$. Les fonctions $t \mapsto t^{n+1}$ et $t \mapsto -e^{-t}$ sont $\mathcal{C}^{1}$ sur $[0,1]$, donc

$f_{n+1} = \int_{0}^{1} t^{n+1}e^{-t} dt = \bigl[-t^{n+1}e^{-t}\bigr]_{0}^{1} + (n + 1)\int_{0}^{1} t^{n}e^{-t} dt = -e^{-1} + (n + 1)f_{n}.$

$\forall n \in \mathbb{N}, f_{n+1} = (n + 1)f_{n} - \frac{1}{e}$

**Rédaction (c).** Par définition, $\varphi_{n+1} = e\Bigl(1- \frac{fn+1}{(n+1)!}\Bigr)$. En reportant (b) et en utilisant $(n+1)! \square=$

$(n + 1)n!$ :
$-1$
$\frac{f_{n+1}}{(n + 1)!} = \frac{(n + 1)f_{n} - e}{(n + 1)n!} = \frac{f_{n}}{n!} - \frac{e^{-1}}{(n + 1)!},$

d'où $\varphi_{n+1} = e\Bigl(1 - \frac{f_{n}}{n!} + \frac{e^{-1}}{(n + 1)!}\Bigr) = e\Bigl(1 - \frac{f_{n}}{n!}\Bigr) + \frac{e \cdot e^{-1}}{(n + 1)!} = \varphi_{n} + \frac{1}{(n + 1)!}.$

$\forall n \in \mathbb{N}, \varphi_{n+1} = \varphi_{n} + \frac{1}{(n + 1)!}$

$\square$

**Rédaction (d).** D'une part, pour $n \geqslant 1$,

$a_{n+1} - a_{n} = \sum_{k=0}^{n+1} \frac{1}{k!} - \sum_{k=0}^{n} \frac{1}{k!} = \frac{1}{(n + 1)!},$ soit $a_{n+1} = a_{n} + \frac{1}{(n + 1)!}$

(relation également vraie pour $n = 0$ si l'on pose $a_{0} = 1$).
D'autre part, $(\varphi_{n})$ vérifie exactement la même relation d'après (c). Montrons par récurrence
que $\varphi_{n} = a_{n}$ pour tout $n \in \mathbb{N}^{\ast}$. Initialisation ( $n = 1$) : $a_{1} = \frac{1}{0!} + \frac{1}{1!} = 2$, et d'après (c) et (a),
$\varphi_{1} = \varphi_{0} + \frac{1}{1!} = 1 + 1 = 2$. Donc $\varphi_{1} = a_{1}$. Hérédité : si $\varphi_{n} = a_{n}$ pour un $n \geqslant 1$, alors

$\varphi_{n+1} = \varphi_{n} + \frac{1}{(n + 1)!} = a_{n} + \frac{1}{(n + 1)!} = a_{n+1}.$

$\forall n \in \mathbb{N}^{\ast}, \varphi_{n} = a_{n}$

(L'égalité vaut même pour $n = 0$ avec la convention $a_{0} = \frac{1}{0!} = 1 = \varphi_{0}$.) $\square$
la li **R** m **é** it **d** e **a** d **c**' **t** u **i** n **o** e **n** s **(** u **e** it**)** e**.** cDo'navperrègse(ndt)e,, $a_{n} = \varphi_{n}$ pour tout $n \geqslant 1$, et d'après 2(b), $\varphi_{n} \rightarrow e$. Par unicité de

$n_{\rightarrow}lim_{+\infty}a_{n} = e,$ c'est-à-dire $\sum_{k=0}^{+\infty} \frac{1}{k!} = e (\ell = e).$

$\square$

**Commentaire du correcteur.** La chaîne est longue mais chaque maillon est court, et l'exercice
récompense la persévérance : abandonner en cours de route perd bien plus que les points de la
question abandonnée, puisque la partie C réutilise l'encadrement de 1(d) et le résultat $\ell = e$. Points
sensibles. En (b), le crochet vaut $-1 \cdot e^{-1} - 0 = -e^{-1}$ : le signe moins et l'annulation en $0$ (grâce à
$t^{n+1}$, nul en $0$ dès que $n \geqslant 0$) doivent être écrits. En (c), la simplification $e \cdot e^{-1} = 1$ est ce qui fait
disparaître $e$ du terme correctif — c'est elle qui rend les deux récurrences identiques; la manquer
ruine (d). En (d), la phrase de l'énoncé « En déduire que les suites pour tout entier naturel non nul,
$\varphi_{n} = a_{n}$ » est manifestement mal formée (coquille d'énoncé) : il faut la lire « en déduire que, pour
tout entier naturel non nul, $\varphi_{n} = a_{n}$ », le signaler sur la copie et poursuivre. Enfin, l'initialisation
de la récurrence doit être faite au bon rang : à $n = 1$ si l'on suit l'énoncé, ce qui oblige à calculer $\varphi_{1}$
à partir de $\varphi_{0}$ — beaucoup de copies initialisent à $n = 0$ sans dire que la formule $a_{0} = 1$ a bien un
sens.
## Exercice 4 — Partie B : convergence de $(c_{n})$

$c_{n} = \Bigl(1 + \frac{1}{n}\Bigr)^{n}$ pour $n \in \mathbb{N}^{\ast}$.

**Question 1**

com **S** p **t** o **r** s **a** e **t** r **é** p **g** a **i** r **e.** l'ePxopsoerne $x$ nt $=$ iel $\frac{1}{n}$ le $\rightarrow$ en $0$ d,évdeélvoeploppapnter $e_{u}ln$ à $(1$ l' $+$ or $x$ d$)$ reà $1$ l.'ordre $2$ (voire $3$), multiplier par $n$, puis

**Rédaction.** Pour $n \geqslant 1$, $1 + \frac{1}{n} > 0$ donc

$c_{n} = exp\Bigl(nln\Bigl(1 + \frac{1}{n}\Bigr)\Bigr).$

Le développement limité $ln(1 + x) = x - \frac{x^{2}}{2} + o(x^{2})$ en $0$, appliqué à $x = \frac{1}{n} \rightarrow 0$, donne

$ln\Bigl(1 + \frac{1}{n}\Bigr) = \frac{1}{n} - \frac{1}{2n^{2}} + o\Bigl(\frac{1}{n^{2}}\Bigr),$ donc $nln\Bigl(1 + \frac{1}{n}\Bigr) = 1 - \frac{1}{2n} + o\Bigl(\frac{1}{n}\Bigr).$

Posons $u_{n} = -\frac{1}{2n} + o\bigl(\frac{1}{n}\bigr) \rightarrow 0$. Avec $e^{u} = 1 + u + o(u)$ en $0$ :

$c_{n} = e^{1+un} = ee^{un} = e\bigl(1 + u_{n} + o(u_{n})\bigr) = e\Bigl(1 - \frac{1}{2n} + o\Bigl(\frac{1}{n}\Bigr)\Bigr),$

car $o(u_{n}) = o\bigl(\frac{1}{n}\bigr)$. Finalement
$c_{n} = e - \frac{e}{2n} + o\Bigl(\frac{1}{n}\Bigr)$

$\square$

**Commentaire du correcteur.** Le point technique est le niveau de troncature. Il faut développer
$ln(1 + x)$ à l'ordre $2$ et non $1$ : à l'ordre $1$ on obtiendrait $nln(1 + \frac{1}{n}) = 1 + o(1)$, donc seulement
$cp^{n}$ ar $\rightarrow n$, $e$ l,esraensstele $o\bigl($ t $e_{\frac{1}{n^{2}}}$ rm $\bigr)$ edee $v_{n}$ ni $e^{\frac{1}{n}}$ nt— $o\bigl(i_{\frac{1}{n}}$ n $\bigr)$ su; ffiécsrairnet $o$ p $\bigl(o_{\frac{1}{n^{2}}}$ ur $\bigr)$ laapprèasrtmieuClt.ipDliecuatxiioènmeestpifèaguex:. Taprorèissièmmueltpipièligceat:ionne

pl'aexspéocnrierneti $ce^{n}$ lle $=$ lè $\bigl($ v $1$ e. $+U^{\frac{1}{n}}$ n $\bigr)$ e c $\approx$ opi $1e^{n}$ r $=$ igo $1$ ur—eusle'injudséttiefiremqinuaet $1$ io $+$ n $1\frac{1}{n}^{\infty}>$ e $0$ stapvarénctisdé'mécernirteclee qlougearleithpmases.age par

**Question 2**

**Rédaction.** D'après la question précédente, $\frac{e}{2n} \rightarrow 0$ et $o\bigl(\frac{1}{n}\bigr) \rightarrow 0$, donc

$(c_{n})_{n\in\mathbb{N}}\ast$ converge et $n_{\rightarrow}lim_{+\infty}c_{n} = e$

$\square$

**Commentaire du correcteur.** Question de conclusion, deux lignes, mais elle mérite une remarque : les deux suites $(a_{n})$ et $(c_{n})$ ont donc la même limite $e$, ce qui donne tout son sens à la
partie C — comparer non plus les limites, mais les vitesses. Signalons aussi que $c_{n} < e$ pour tout $n$
(la suite $(c_{n})$ est croissante et majorée par $e$), fait classique cohérent avec le signe $-$ du terme $-\frac{e}{2n}$.
## Exercice 4 — Partie C : vitesses de convergence

cRoanpvpeergl ednecel'éensotnlecnét:e $($ s $ui_{n}\beta)$ c $=$ on $1$ v,edregetyvpeersgé $\alpha$ o,mnéetrpirqeunedsjia $0$ m $<$ ais $\beta$ l $<$ a v $1$ a,leraupri $\alpha$ de, esti $\beta\frac{\vert un+1-\alpha\vert}{\vert un-\alpha\vert}= 0$. $\rightarrow \beta \in [0,1]$. La

**Question 1**

**Stratégie.** (a) Utiliser l'encadrement $a_{n+1} \leqslant e \leqslant b_{n}$ hérité des suites adjacentes. (b) Former le
quotient à partir de l'encadrement et conclure par encadrement.
**Rédaction (a).** D'après la question 1(d) de la partie A, la limite commune est $\ell = e$ (partie A,
question 3(e)), et pour tout $n \geqslant 1$ :

$a_{n} \leqslant e \leqslant b_{n} = a_{n} + \frac{1}{n \cdot n!}.$

Majoration. L'inégalité de droite donne directement $e - a_{n} \leqslant \frac{1}{n\cdot n!}$.
Minoration. $(a_{n})$ étant croissante et de limite $e$, on a $a_{n+1} \leqslant e$, donc

$e - a_{n} \geqslant a_{n+1} - a_{n} = \frac{1}{(n + 1)!}.$

$\forall n \in \mathbb{N}^{\ast}, \frac{1}{(n + 1)!} \leqslant e - a_{n} \leqslant \frac{1}{n \cdot n!}$

En particulier $e - a_{n} > 0$ : la suite $(a_{n})$ ne prend jamais la valeur $e$, hypothèse requise pour parler
de vitesse de convergence. $\square$

**Rédaction (b).** Posons $u_{n} = a_{n}$ et $\alpha = e$. D'après (a) appliqué en $n$ et en $n + 1$ :

$0 < e - a_{n+1} \leqslant \frac{1}{(n + 1)(n + 1)!}$ et $e - a_{n} \geqslant \frac{1}{(n + 1)!} > 0.$

En divisant (les deux quantités étant strictement positives) :

$\frac{1}{(n + 1)(n + 1)!}$
$0 < \frac{\vert a_{n+1} - e\vert}{\vert a_{n} - e\vert} = \frac{e - a_{n+1}}{e - a_{n}} \leqslant \frac{1}{(n + 1)!} = \frac{1}{n + 1} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Par encadrement, $\beta = lim \frac{\vert an+1-e\vert}{\vert an-e\vert} = 0$.

$\beta = 0 :$ la convergence de $(a_{n})$ vers $e$ est rapide.

$\square$

**Commentaire du correcteur.** La minoration de (a) est la moins évidente : elle vient de
$e \geqslant a_{n+1}$ (la limite d'une suite croissante majore tous ses termes), donc $e - a_{n} \geqslant a_{n+1} - a_{n}$. Un
candidat qui n'a pas ce réflexe reste bloqué. En (b), le piège est de vouloir un équivalent de $e-a_{n}$ : ce
n'est pas nécessaire, l'encadrement suffit — et c'est heureux, car obtenir l'équivalent $e-a_{n} \sim \frac{1}{(n+1)!}$
demanderait un travail supplémentaire. Attention à l'ordre des bornes dans le quotient : on majore le
numérateur et on minore le dénominateur (tous deux positifs), sans quoi l'inégalité est fausse. Enfin,
il faut conclure avec le vocabulaire exact fourni par l'énoncé (« rapide »), pas avec une paraphrase.

**Question 2**

**Stratégie.** (a) Lire l'équivalent directement sur le développement limité de la partie B. (b)
Former le quotient des équivalents. $\bigl( \bigr)$
**Rédaction (a).** La question 1 de la partie B donne $c_{n} - e = -\frac{e}{2n} + o \frac{1}{n}$ . Comme $-\frac{e}{2n} /= 0$ et
que le reste est négligeable devant $\frac{1}{n}$, donc devant $-\frac{e}{2n}$ :

$c_{n} - e_{n\rightarrow}\sim_{+\infty} -\frac{e}{2n}$

En particulier $c_{n} - e < 0$ pour $n$ assez grand : $c_{n} /= e$, hypothèse requise. $\square$

**Rédaction (b).** Avec $u_{n} = c_{n}$ et $\alpha = e$ :
$\vert c_{n} - e\vert \sim \frac{e}{2n}, \vert c_{n+1} - e\vert \sim \frac{e}{2(n + 1)},$

donc
$\frac{e}{2(n + 1)}$
$\frac{\vert c_{n+1} - e\vert}{\vert c_{n} - e\vert} n_{\rightarrow}\sim_{+\infty} \frac{e}{2n} = \frac{n}{n + 1} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1.$

(Le quotient de deux suites équivalentes à des suites non nulles a pour limite la limite du quotient
de ces équivalents.) Donc $\beta = 1$.

$\beta = 1 :$ la convergence de $(c_{n})$ vers $e$ est lente.

$\square$

**Synthèse chiffrée.** Le contraste est spectaculaire; les valeurs ci-dessous sont obtenues à partir des
formules établies (encadrement de 1(a) et équivalent de 2(a)) :

$\frac{n 2 5 10 20}{-1 -3 -8 -20}$
majorant de $e - a_{n}$ : $\frac{1}{n \cdot n!} 2,5 \cdot 10 1,7 \cdot 10 2,8 \cdot 10 2,1 \cdot 10$

équivalent de $e - c_{n}$ : $\frac{e}{2n} 6,8 \cdot 10^{-1} 2,7 \cdot 10^{-1} 1,4 \cdot 10^{-1} 6,8 \cdot 10^{-2}$

Pour obtenir $10^{-8}$, il faut $n = 10$ termes avec $(a_{n})$, et de l'ordre de $10^{8}$ avec $(c_{n})$.

**Commentaire du correcteur.** La sous-question (b) est un piège logique classique : on ne peut
pas conclure « $\beta = 1$ » en disant que le quotient de deux équivalents est équivalent à $1$ sans plus
de précaution — il faut passer par le quotient des équivalents et invoquer que le quotient de suites
équivalentes (non nulles à partir d'un certain rang) tend vers la même limite. La rédaction ci-dessus
est la plus sûre. Second point : il faut vérifier l'hypothèse « $(u_{n})$ ne prend pas la valeur $\alpha$ », qui
découle du signe strict de l'équivalent. Enfin, la morale de l'exercice mérite une phrase de conclusion :
les deux suites ont la même limite $e$, mais l'une l'atteint « en dix termes » et l'autre « en cent millions
» — c'est exactement l'écart entre une convergence rapide et une convergence lente, et c'est ce qui,
en analyse numérique, décide du choix d'un algorithme. Sur ce sujet comme sur la question 7(b) de
l'exercice 1, l'énoncé tisse discrètement le même fil : une formule mathématiquement exacte peut
être numériquement inutilisable.
