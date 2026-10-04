# Corrigé — Épreuve spécifique de Mathématiques

e3a-Polytech, filière PSI, session 2026

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels des
filières PCSI et PSI : c'est une copie IA, pas un corrigé du jury. Les commentaires qui suivent chaque
question signalent les pièges intrinsèques à l'énoncé et au programme, sans prétendre reproduire une
quelconque statistique ou remarque de jury.

**Thème et fil directeur.** Le sujet est composé de quatre exercices indépendants qui balaient les trois
grands blocs du programme de deuxième année : l'exercice 1 traite un problème d'extremum d'une
fonction de plusieurs variables (formule de Taylor-Young, hessienne, matrice $I_{n}+J$ symétrique définie
positive); l'exercice 2 étudie une suite récurrente $v_{n+1} = ln(1- \frac{1}{2}v_{n})$ puis la convergence uniforme de
la série de fonctions associée; l'exercice 3, le plus long, construit par réduction spectrale une famille de
polynômes orthogonaux (analogues des polynômes de Gegenbauer) pour l'endomorphisme $\Phi(P) =$
$((X^{2} - 1)P)^{\prime\prime}$ ; l'exercice 4 conjugue fonctions génératrices et racines de l'unité pour démontrer
l'impossibilité classique de truquer deux dés à six faces afin que leur somme suive une loi uniforme.

**Carte stratégique.** Les quatre exercices étant indépendants, l'ordre de traitement importe peu;
en revanche, chacun a sa propre logique interne à respecter :
— **Exercice 1** est autonome et court (8 questions) : les questions préliminaires (rang et spectre
de $J$, positivité de $I_{n} + J$) sont la clé de voûte qui permet, sans nouveau calcul, de conclure en
question 8.
— **Exercice 2** s'articule en deux temps qui se répondent : la partie 1 établit une inégalité de
contraction pointwise (question 1.5) que la partie 2 réutilise telle quelle, variable $x$ gelée, pour
obtenir la convergence normale de la série de fonctions.
— **Exercice 3** est cumulatif du début à la fin : le calcul de $\Phi(P_{k})$ en question 2 nourrit toutes
les questions suivantes (matrice, spectre, diagonalisabilité, parité, orthogonalité). Une erreur de
signe en question 2 se propage jusqu'en question 14.
— **Exercice 4** se referme sur une preuve par l'absurde (question 10) qui recycle deux résultats
antérieurs (le lemme de degré impair des questions préliminaires, et le calcul des racines de $G_{S}$) :
c'est la question la plus exigeante de la copie et celle qui justifie tout l'exercice.
## Exercice 1

Questions préliminaires

**Question 1**

**Stratégie.** Il s'agit de restituer un résultat de cours, sans démonstration ni calcul : la formule
de Taylor-Young à l'ordre 2 pour une fonction de plusieurs variables.
**Rédaction.** Soit $f$ une fonction de classe $\mathscr{C}^{2}$ sur $\mathbb{R}^{n}$ et $a \in \mathbb{R}^{n}$. Pour tout $h = (h_{1},...,h_{n}) \in \mathbb{R}^{n}$,

au voisinage de $h = 0$ :

$f(a + h) = f(a) + \sum_{i=1}^{n} \frac{\partial f}{\partial x_{i}}(a)h_{i} + \frac{1}{2} \sum_{i=1 j=1}^{n n}\sum \frac{\partial^{2}f}{\partial x_{i}\partial x_{j}}(a)h_{i}h_{j} + o\bigl(\Vert h\Vert^{2}\bigr)$

c'est-à-dire, avec le gradient $\nabla f(a)$ et la matrice hessienne $H_{f}(a)$ :

$f(a + h) = f(a) + \nabla f(a) \cdot h + \frac{1}{2}^{t}hH_{f}(a)h + o(\Vert h\Vert^{2}).\square$

**Commentaire du correcteur.** Question de restitution pure : aucun calcul n'est demandé, la
formule ne se redémontre pas. Le seul piège est de confondre la forme quadratique $\frac{1}{2}^{t}hH_{f}(a)h$ avec
sa version « double somme » et d'oublier le facteur $\frac{1}{2}$ devant le terme d'ordre 2, ou d'oublier que le
reste est un $o(\Vert h\Vert^{2})$ et non un $O(\Vert h\Vert^{2})$.

**Question 2.1**

**Stratégie.** $J$ est de rang 1 car toutes ses lignes (et colonnes) sont égales : on l'écrit comme un
produit extérieur pour le voir immédiatement.
**Rédaction.** Notons $u = (1,...,1)^{t} \in \mathcal{M}_{n,1}(\mathbb{R})$. Alors $J = tuu$ au sens matriciel, plus précisément $J = u^{t}u$ (le $(i,j)$-ième coefficient de $u^{t}u$ vaut $1 \times 1 = 1$ pour tous $i,j$, ce qui est bien $J$).
Comme $u /= 0$, la matrice $u^{t}u$ est de rang $1$ : en effet toutes ses colonnes sont des multiples de $u$ (la
$j$-ième colonne de $u^{t}u$ vaut $u$), donc $Im(J) = Vect(u)$, de dimension $1$ puisque $u /= 0$. Donc

$rg(J) = 1 \square$

**Commentaire du correcteur.** L'écriture $J = u^{t}u$ est le point de vue le plus rapide et sera
réutilisé constamment dans la suite (questions 2.2, 2.3, 5, 7.2) : mieux vaut la poser dès maintenant
que la redécouvrir à chaque question.

**Question 2.2**

**Stratégie.** $0$ est valeur propre si et seulement si $J$ n'est pas inversible, ce qui découle immédiatement du rang. La multiplicité s'obtient par le théorème du rang, complété par le théorème spectral
qui garantit que $J$, symétrique réelle, est diagonalisable.
**Rédaction.** Comme $n \geq 2$, $rg(J) = 1 < n$ : $J$ n'est donc pas injective (le théorème du rang
donne $dimkerJ = n-rg(J) = n-1 > 0$), donc $J$ n'est pas inversible, donc $0 \in Sp(J)$. Par théorème
du rang, la multiplicité géométrique de la valeur propre $0$ vaut $dimkerJ = n - 1$.
$J$ est symétrique réelle $(^{t}J = J$ puisque tous ses coefficients valent $1$), donc par le théorème
spectral $J$ est diagonalisable dans une base orthonormée : pour chaque valeur propre, multiplicité
algébrique et multiplicité géométrique coïncident. Donc la valeur propre $0$ est de multiplicité (algébrique)
$n - 1 \square$

**Commentaire du correcteur.** Le piège classique est d'affirmer la multiplicité algébrique sans
justification, en la confondant implicitement avec la dimension du noyau : ce n'est vrai en général
que grâce à la diagonalisabilité, qu'il faut donc citer (théorème spectral, $J$ étant symétrique réelle
— résultat du programme PSI, section réduction des endomorphismes autoadjoints).

**Question 2.3**

**Stratégie.** La symétrie de $I_{n} + J$ est immédiate. Pour le caractère défini positif, on calcule la
forme quadratique associée en utilisant $J = u^{t}u$, qui la fait apparaître comme somme d'un carré
scalaire et d'un carré de forme linéaire.
**Rédaction.** $I_{n}$ et $J$ sont symétriques réelles, donc $I_{n}+J$ aussi. Soit $x = (x_{1},...,x_{n})^{t} \in \mathbb{R}^{n}$, non
nul. Alors $n$
$tx(I_{n} + J)x =^{t}xx +^{t}x(u^{t}u)x = \Vert x\Vert^{2} + (^{t}ux)^{2} = \sum_{k=1}^{2}x_{k} + \Bigl(\sum_{k=1}^{n}x_{k}\Bigr)^{2}.$

Le premier terme $\Vert x\Vert^{2} > 0$ car $x /= 0$; le second terme est un carré, donc $\geq 0$. Par somme,

$tx(I_{n} + J)x \geq \Vert x\Vert^{2} > 0$ pour tout $x /= 0$

donc $I_{n} + J$ est symétrique définie positive. $\square$

**Commentaire du correcteur.** Il est inutile (et plus long) de diagonaliser $I_{n}+J$ pour conclure :
la minoration directe par $\Vert x\Vert^{2}$ suffit et anticipe exactement la structure de $f$, qui s'écrit $f(m) =$
$tx(I_{n} + J)x -^{t}ux$ — c'est la clé de tout l'exercice.

**Partie principale**

**Question 3**

**Stratégie.** $f$ est une somme de fonctions polynomiales des coordonnées, donc $\mathscr{C}^{\infty}$ ; on le justifie
par les théorèmes usuels de régularité.
**Rédaction.** Chaque application coordonnée $m = (x_{1},...,x_{n}) \mapsto x_{k}$ est $\mathscr{C}^{\infty}$ sur $\mathbb{R}^{n}$ (linéaire).
Par somme, produit et composition de fonctions $\mathscr{C}^{\infty}$ (le carré et l'élévation au carré d'une somme
sont polynomiales), la fonction

$f(m) = \sum_{k=1}^{2}^{n}x_{k} + \Bigl(\sum_{k=1}^{n}x_{k}\Bigr)^{2} - \sum_{k=1}^{n}x_{k}$

est $\mathscr{C}^{\infty}$ sur $\mathbb{R}^{n}$, donc en particulier

$f$ est de classe $\mathscr{C}^{2}$ sur $\mathbb{R}^{n} \square$

**Commentaire du correcteur.** Question de pure forme : il suffit d'invoquer la stabilité de la
classe $\mathscr{C}^{\infty}$ (a fortiori $\mathscr{C}^{2}$) par opérations algébriques sur des fonctions polynomiales des coordonnées;
nul besoin de calculer la moindre dérivée partielle à ce stade.

**Question 4.1**

**Stratégie.** Dérivation directe, terme à terme, en notant $S = \sum_{k=1}^{n} x_{k}$ pour alléger l'écriture —
cette notation sera systématique dans toute la suite de l'exercice.
**Rédaction.** Notons $S = \sum_{k=1}^{n} x_{k}$, de sorte que $f(m) = \sum_{k} x_{k}^{2} + S^{2} - S$. Alors $\frac{\partial S}{\partial x_{1}} = 1$, donc

$\frac{\partial f}{\partial x_{1}}(m) = 2x_{1} + 2S - 1 \square$

**Commentaire du correcteur.** L'écueil est d'oublier que $S$ dépend de $x_{1}$ : le terme $S^{2}$ se dérive
en $2S \cdot \partial S/\partial x_{1} = 2S$, pas en $0$.

**Question 4.2**

**Stratégie.** On dérive le résultat de la question précédente (généralisé à $\partial f/\partial x_{i} = 2x_{i} + 2S - 1$)
par rapport à la seconde variable.
**Rédaction.** D'après 4.1 généralisée, $\frac{\partial f}{\partial x_{1}}(m) = 2x_{1} + 2S - 1$. En dérivant par rapport à $x_{2}$ (à

$x_{1}$ fixé) : $\partial S/\partial x_{2} = 1$, donc
$\frac{\partial^{2}f}{\partial x_{2}\partial x_{1}}(m) = 2 \frac{\partial S}{\partial x_{2}} = 2.$

Symétriquement, $\partial f/\partial x_{2}(m) = 2x_{2} + 2S - 1$, dérivée par rapport à $x_{1}$ : $\partial^{2}f/\partial x_{1}\partial x_{2}(m) = 2$. Les
deux dérivées croisées coïncident, comme l'assure le théorème de Schwarz puisque $f$ est $\mathscr{C}^{2}$ (question
3) :
$\frac{\partial^{2}f}{\partial x_{2}\partial x_{1}}(m) = \frac{\partial^{2}f}{\partial x_{1}\partial x_{2}}(m) = 2 \square$

**Commentaire du correcteur.** Signaler explicitement le théorème de Schwarz (et la raison
pour laquelle il s'applique : $f$ est $\mathscr{C}^{2}$) est attendu, même si le calcul direct suffirait seul à conclure.

**Question 4.3**

**Stratégie.** On dérive $\partial f/\partial x_{1}(m) = 2x_{1} + 2S - 1$ par rapport à $x_{1}$ cette fois, en n'oubliant ni le
terme direct $2x_{1}$ ni la dépendance de $S$ en $x_{1}$.
**Rédaction.** $\partial S/\partial x_{1} = 1$, donc

$\frac{\partial^{2}f}{\partial x^{2}}(m) = \frac{\partial}{\partial x_{1}}(2x_{1} + 2S - 1) = 2 + 2 = 4 .\square$

$1$

**Commentaire du correcteur.** Erreur fréquente : écrire $2$ au lieu de $4$ en oubliant la contribution
de $S^{2}$ à la dérivée seconde diagonale — c'est elle qui distingue les termes diagonaux ( $4$) des termes
croisés ( $2$) de la hessienne, cf. question 7.1.

**Question 5**

**Stratégie.** On rassemble les $n$ dérivées partielles obtenues en 4.1 (généralisées à tout indice $i$)
en un vecteur.
avec **R** $u$ **éd** $=$ **a** $($ **c** $1$ **t**$,$ **io**$..$ **n**$.$**.**$,1$ P$)o_{t}$ u, r tout $i \in \left[1,n\right]$, $\partial f/\partial x_{i}(m) = 2x_{i} +2S - 1$ par le même calcul qu'en 4.1. Donc,

$\nabla f(m) = (2x_{i} + 2S - 1)_{1\leq i\leq n} = 2m + (2S - 1)u \square$

**Commentaire du correcteur.** On peut aussi écrire $\nabla f(m) = 2(I_{n} + J)m - u$ (avec $J = u^{t}u$
de la question 2.1), ce qui prépare directement la question 6 : $\nabla f(m) = 0$ équivaut à un système
linéaire en $m$ dont la matrice est précisément $I_{n} + J$, inversible par la question 2.3.

**Question 6**

**Stratégie.** On résout $\nabla f(a) = 0$ : les $n$ équations $2a_{i} +2S -1 = 0$ imposent que tous les $a_{i}$ sont
égaux, ce qui réduit le système à une seule inconnue.
**Rédaction.** Soit $a = (a_{1},...,a_{n})$ un point critique, $S = \sum_{k} a_{k}$. Pour tout $i$, $2a_{i} + 2S - 1 = 0$,
donc $a_{i} = \frac{1 - 2S}{2}$ : cette expression ne dépend pas de $i$, donc tous les $a_{i}$ sont égaux à une même

constante $c = \frac{1 - 2S}{2}$. Alors $S = nc$, d'où

$c = \frac{1 - 2nc}{2} \Leftarrow\Rightarrow 2c = 1 - 2nc \Leftarrow\Rightarrow c(2 + 2n) = 1 \Leftarrow\Rightarrow c = \frac{1}{2n + 2}.$

Réciproquement, on vérifie que $a = \bigl(\frac{1}{2n+2},..., \frac{1}{2n+2}\bigr)$ annule bien $\nabla f$ : $S = \frac{n}{2n + 2}$, et $2a_{i}+2S-1 =$

$\frac{1}{n + 1} + \frac{n}{n + 1} - 1 = 0$. Donc $f$ admet un unique point critique dans $\mathbb{R}^{n}$ :

$a = \Bigl(\frac{1}{2n + 2},..., \frac{1}{2n + 2}\Bigr) \square$

**Commentaire du correcteur.** La preuve d'unicité (et pas seulement l'existence) exige de
montrer que le système force tous les $a_{i}$ à être égaux avant de résoudre : sauter cette étape et poser
directement « $a_{i} = 1/(2n + 2)$ » revient à deviner la réponse sans la démontrer.

**Question 7.1**

**Stratégie.** On dérive une seconde fois les expressions de 4.2 et 4.3, généralisées à tout couple
d'indices.
don **R** c **édaction.** Pour tout $(i,j) \in \left[1,n\right]^{2}$, $\partial f/\partial x_{i}(m) = 2x_{i} + 2S - 1$, et $\partial S/\partial x_{j} = 1$ pour tout $j$,

$\frac{\partial^{2}f}{\partial x_{j}\partial x_{i}}(m) = 2\delta_{ij} + 2,$

où $\delta_{ij}$ est le symbole de Kronecker (le terme $2\delta_{ij}$ provient de la dérivée de $2x_{i}$, non nulle seulement
si $j = i$; le terme $2$ provient de $2S$, présent pour tout $j$). Ainsi $H_{f}(m)$ a pour coefficients $2\delta_{ij} + 2$,
c'est-à-dire, avec $J = u^{t}u$ :

$H_{f}(m) = 2I_{n} + 2J = 2(I_{n} + J) \square$

indépendante de $m$ (cohérent avec $f$ polynomiale de degré 2). $\square$

**Commentaire du correcteur.** On retrouve bien les valeurs numériques de 4.2 ( $i /= j$ : $2$) et
4.3 ( $i = j$ : $4 = 2 + 2$), ce qui est un test de cohérence à ne pas sauter.

**Question 7.2**

**Stratégie.** On réutilise le spectre de $J$ établi en question 2.2, complété par la valeur propre non
nulle associée au vecteur $u$.
**Rédaction.** $Ju = u^{t}uu = (^{t}uu)u = nu$ (car $tuu = \sum_{k} 1^{2} = n$) : $u$ est donc vecteur propre de $J$
pour la valeur propre $n$. Avec la question 2.2 ( $0$ valeur propre de multiplicité $n-1$) et $J$ symétrique
réelle de taille $n$ (donc $n$ valeurs propres comptées avec multiplicité), le spectre de $J$ est exactement
$\{0,n\}$, avec multiplicités $n-1$ et $1$. Donc $I_{n} +J$ a pour spectre $\{1,n+1\}$ (multiplicités $n-1$ et $1$),
et $H_{f}(m) = 2(I_{n} + J)$ a pour spectre

$Sp(H_{f}(m)) = \{2 ($ multiplicité $n - 1), 2(n + 1) ($ multiplicité $1)\} \square$

$2 2(n + 1)$
valeurs propres
mult. $n - 1$ mult. $1$

**Figure 1** – Spectre de la hessienne $H_{f}(m) = 2(I_{n} +J)$ : toutes les valeurs propres sont strictement
positives, indépendamment de $m$.

**Commentaire du correcteur.** Le point capital, invisible si l'on ne l'énonce pas explicitement :
le spectre ne dépend pas de $m$, car $f$ est quadratique. C'est ce qui permettra en question 8 de
conclure à un extremum global, pas seulement local.

**Question 8**

**Stratégie.** $H_{f}(m)$ étant définie positive pour tout $m$ (question 7.2, spectre $\subset \mathbb{R}_{>0}$), $f$ est une
forme quadratique affine strictement convexe : le point critique $a$ est l'unique minimum global.
**Rédaction.** $f$ est de la forme $f(m) = tx(I_{n} + J)x -^{t}ux$ (calcul de la question 2.3) : c'est une
fonction quadratique de $m$ dont la partie quadratique a pour matrice $I_{n} + J$, symétrique définie
positive (question 2.3). Comme $f$ est un polynôme de degré $2$, la formule de Taylor à l'ordre $2$ en $a$
(question 1) est exacte, sans reste : pour tout $m \in \mathbb{R}^{n}$, en posant $h = m - a$,

$f(m) = f(a) + \nabla f(a) \cdot h + \frac{1}{2}^{t}hH_{f}(a)h = f(a) +^{t}h(I_{n} + J)h$

puisque $\nabla f(a) = 0$ (question 6) et $H_{f}(a) = 2(I_{n} + J)$ (question 7.1). Or $I_{n} + J$ est définie positive
(question 2.3), donc $th(I_{n} + J)h \geq 0$, avec égalité si et seulement si $h = 0$. Ainsi

$\forall m \in \mathbb{R}^{n}, f(m) \geq f(a),$ avec égalité si et seulement si $m = a :$

$f$ admet en $a$ un **minimum global strict** (donc local). Calculons sa valeur : avec $a_{i} = \frac{1}{2n+2}$ pour
tout $i$ et $S = \frac{n}{2n+2}$,

$f(a) = n\Bigl(\frac{1}{2n + 2}\Bigr)^{2} +\Bigl(\frac{n}{2n + 2}\Bigr)^{2} - \frac{n}{2n + 2} = \frac{n + n^{2}}{4(n + 1)^{2}}-\frac{n}{2(n + 1)} = \frac{n}{4(n + 1)}-\frac{2n}{4(n + 1)} = -\frac{n}{4(n + 1)}.$

$\{ \sum_{i}^{2}\}\{_{a} \} \{ \}_{S}\{_{2} \} \{ \}_{S}\{ \}$

$f$ admet en $a$ un minimum global strict, de valeur $f(a) = -\frac{n}{4(n + 1)} \square$

**Commentaire du correcteur.** Le raisonnement usuel « point critique + hessienne définie
positive en ce point $\Rightarrow$ minimum local » ne donnerait qu'un minimum local et demanderait un
argument topologique supplémentaire. Ici, la hessienne étant constante et définie positive sur $\mathbb{R}^{n}$
tout entier (question 7.2), on obtient directement le caractère global en écrivant l'égalité de Taylor
exacte — c'est l'économie de moyens que permet la structure quadratique de $f$, et c'est elle qu'il
faut mettre en avant plutôt qu'un argument de convexité invoqué sans justification.
## Exercice 2

**1. Étude de la suite** $(v_{n})_{n\in\mathbb{N}}$

**Question 1.1**

**Stratégie.** $f : x \mapsto ln(1 - \frac{1}{2}x)$ est dérivable là où $1 - \frac{1}{2}x > 0$, ce qui couvre $[-1,1]$; le signe de
$f^{\prime}$ donne la monotonie, puis les valeurs aux bornes donnent $a,b$.
**Rédaction.** Pour $x \in [-1,1]$, $1 - \frac{1}{2}x \in [\frac{1}{2}, \frac{3}{2}] \subset]0,+\infty[$, donc $f$ est bien définie et dérivable sur
$[-1,1]$, de dérivée
$\prime \frac{1}{2}$
$f (x) = \frac{-}{1 - x} = \frac{-1}{2 - x}.$
$\frac{1}{2}$

Pour $x \in [-1,1]$, $2-x \in [1,3] \subset]0,+\infty[$, donc $f^{\prime}(x) < 0$ : $f$ est strictement décroissante sur $[-1,1]$.
Ses valeurs aux bornes :
$f(-1) = ln\Bigl(1 + \frac{1}{2}\Bigr) = ln \frac{3}{2}, f(1) = ln\Bigl(1 - \frac{1}{2}\Bigr) = ln \frac{1}{2} = -ln2.$

Par stricte décroissance et continuité (théorème de la bijection monotone), $f$ réalise une bijection
strictement décroissante de $[-1,1]$ sur $[f(1),f(-1)]$, donc

$f([-1,1]) = [a,b], a = -ln2, b = ln \frac{3}{2}$

$b = ln \frac{3}{2} f(x)$

$\frac{x}{-1 1}$

$a = -ln2$

**Figure 2** – Graphe de $f : x \mapsto ln(1 - \frac{1}{2}x)$ sur $[-1,1]$ : strictement décroissante, de $b = ln \frac{3}{2}$ à
$a = -ln2$.

**Commentaire du correcteur.** Attention à l'ordre : $f$ étant décroissante, l'image du plus petit
argument ($-1$) est la plus grande valeur ( $b$), et non l'inverse — une inattention fréquente à ce stade
fausserait tous les encadrements des questions suivantes.

**Question 1.2**

**Stratégie.** On compare numériquement $a$ et $b$ à $\pm1$ en utilisant $2 < e$.
**Rédaction.** D'une part $2 < e$ donne $ln2 < 1$, donc $a = -ln2 > -1$. D'autre part $\frac{3}{2} < e$ (car
$e \approx 2,718 > 1,5$) donne $b = ln \frac{3}{2} < 1$. Enfin $a < b$ car $f$ est strictement décroissante et $-1 < 1$. Donc

$-1 < a < b < 1,$ i.e. $[a,b] \subset] - 1,1[ \square$

**Commentaire du correcteur.** La comparaison $2 < e$ (donc $ln2 < 1$) et $\frac{3}{2} < e$ sont deux faits
numériques élémentaires qu'il faut énoncer, pas seulement admettre : c'est la majoration $lnx < x-1$
pour $x /= 1$ (ou la simple connaissance de $e \approx 2,718$) qui les justifie.

**Question 1.3**

**Stratégie.** Récurrence utilisant la stabilité de $[-1,1]$ par $f$ (question 1.1) puis celle de $[a,b]$ par
$f$, obtenue grâce à la question 1.2.
**Rédaction.** Montrons d'abord que $[a,b]$ est stable par $f$, c'est-à-dire $f([a,b]) \subset [a,b]$. Par la
question 1.2, $a,b \in] - 1,1[\subset [-1,1]$, donc $f$ est bien définie en $a$ et $b$, et $f$ y reste strictement
décroissante (restriction de la fonction de 1.1). Ainsi $f(-1) = b$ et $f(1) = a$ (question 1.1) donnent,
puisque $-1 < a < b < 1$ et $f$ décroissante :

$a = f(1) < f(b) < f(a) < f(-1) = b,$

donc $f([a,b]) = [f(b),f(a)] \subset]a,b[\subset [a,b]$.
Montrons maintenant par récurrence que pour tout $n \geq 1$, $v_{n}$ est bien défini et $v_{n} \in [a,b]$.
Initialisation ( $n = 1$) : $v_{0} \in [-1,1]$ (hypothèse de l'énoncé), donc $v_{1} = f(v_{0})$ est bien défini et

$vv_{n+}^{1}\in_{1} f=([f-(1v,_{n}1)])$ es $=$ t b $[a$ ie$,$ n $b]$.dHéfiénréi,dietté $v:_{n}s_{+}i_{1}v^{n}\in\in f(\left[aa,,bb\right])$ p $\subset$ ou $[$ r $a$ u$,$ n $b]n$ (s $\geq$ tab $1$ i,liatléorcsi- $vd^{n}$ es $\in$ su $[$ s$-$). $1,$ D $1$ o$]$ n(cqupeasrtiroéncu1r.r2e)n,cdeo,nc

$\forall n \geq 1, v_{n}$ est bien défini et $v_{n} \in [a,b] \square$

**Commentaire du correcteur.** La difficulté n'est pas dans la récurrence elle-même mais dans
la stabilité de $[a,b]$ par $f$, qui n'est pas immédiate : il faut la démontrer à partir de la décroissance
de $f$ et des valeurs $f(\pm1) = b,a$, pas simplement l'admettre parce que « $f$ est contractante ».

**Question 1.4**

**Stratégie.** $f^{\prime}(x) = -1/(2 - x)$ est de plus en plus grande en valeur absolue quand $x$ croît sur
$[a,b]$ (car $2 - x$ décroît) : le maximum de $\vert f^{\prime}\vert$ est donc atteint au point $x = b$.
**Rédaction.** Pour $x \in [a,b] \subset [-1,1]$, $\vert f^{\prime}(x)\vert = \frac{1}{2 - x}$. La fonction $x \mapsto 2 - x$ est strictement

décroissante, donc $x \mapsto \frac{1}{2 - x}$ est strictement croissante sur $[a,b]$ : son maximum sur $[a,b]$ est atteint

en $x = b$, valant
$k := \frac{1}{2 - b} = \frac{1}{2 - ln}.$
$\frac{3}{2}$

Numériquement $b = ln \frac{3}{2} \in]0,1[$ (question 1.2), donc $2 - b \in]1,2[$, d'où $k \in]\frac{1}{2},1[$. En particulier
$k \in]0,1[$ et
$\forall x \in [a,b], \vert f^{\prime}(x)\vert \leq k = \frac{1}{2 - b} \in]0,1[ \square$

**Commentaire du correcteur.** Il faut exhiber la valeur de $k$ (le majorant optimal $1/(2 - b)$,
atteint en $x = b$) plutôt qu'un majorant grossier non explicite : la question 1.5 a besoin de la valeur
numérique précise pour que $k < 1$ soit exploitable.

**Question 1.5**

**Stratégie.** Inégalité des accroissements finis entre $0$ et $v_{n-1}$, en utilisant $f(0) = 0$ et le fait que $0$
et $v_{n-1}$ appartiennent tous deux à l'intervalle $[a,b]$ (donc le segment qui les joint aussi, par convexité
d'un intervalle).
**Rédaction.** Remarquons $f(0) = ln(1 - 0) = ln1 = 0$, et $0 \in [a,b]$ car $a < 0 < b$ (question
1.2). Soit $n \geq 2$ : par la question 1.3, $v_{n-1} \in [a,b]$. L'intervalle $[a,b]$ étant convexe et contenant $0$
ePtar $v_{n}l_{-}$'i $n_{1}$,égilacliotnétdieenstalcecrsoeigsmseemnten $[$ t $m$ s $i$ fi $n$ n $(0$ is$,va_{n}p_{-}p_{1}$ l$)$ iq$,m$ ué $a$ e $x$ à $(0f,ve_{n}n_{-}t_{1}$ r$)$ e$]$. $0$ Seutr $v$ ce seg:ment, $\vert f^{\prime}\vert \leq k$ (question 1.4).

$n-1$

$\vert f(v_{n-1}) - f(0)\vert \leq k \vert v_{n-1} - 0\vert.$

Comme $f(0) = 0$ et $f(v_{n-1}) = v_{n}$ (par définition de la suite),

$\forall n \geq 2, \vert v_{n}\vert \leq k \vert v_{n-1}\vert \square$

**Commentaire du correcteur.** L'astuce est de faire apparaître $f(0) = 0$ : sans ce point fixe
apparent, l'inégalité des accroissements finis ne donnerait qu'une comparaison entre $v_{n}$ et $v_{n-1}$, pas
une majoration de $\vert v_{n}\vert$ lui-même.

**Question 1.6**

vers **S** $0$ **tr** c **a** a **t** r **é** $k$ **gi** $<$ **e.** $1$ O. n itère l'inégalité de 1.5 pour obtenir une majoration géométrique de $\vert v_{n}\vert$, qui tend

**Rédaction.** Par récurrence immédiate à partir de la question 1.5, pour tout $n \geq 2$ :

$\vert v_{n}\vert \leq k\vert v_{n-1}\vert \leq k^{2}\vert v_{n-2}\vert \leq \cdot\cdot\cdot \leq k^{n-1}\vert v_{1}\vert.$

Comme $k \in]0,1[$ (question 1.4), $k^{n-1} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$, et $\vert v_{1}\vert$ est une constante fixée (finie, car $v_{1} \in [a,b]$

par la question 1.3). Par encadrement, $\vert v_{n}\vert -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$, donc $(v_{n})$ converge et

$n_{\rightarrow}lim_{+\infty}v_{n} = 0 \square$

**Commentaire du correcteur.** On peut vérifier la cohérence : $0$ est bien le point fixe de $f$
trouvé en 1.5 ( $f(0) = 0$), ce qui confirme que la limite ne pouvait être que $0$ — un argument de
continuité de $f$ en $0$ (passage à la limite dans $v_{n+1} = f(v_{n})$) donnerait une seconde preuve, mais
moins précise que la vitesse géométrique obtenue ici.

**2. Étude d'une série de fonctions**

**Question 2**

**Stratégie.** Pour chaque $x \in [-1,1]$ fixé, la suite $(u_{n}(x))_{n}$ est exactement la suite $(v_{n})$ de la
partie 1 avec $v_{0} = x$ : tous les résultats précédents s'appliquent point par point, avec une constante
$k$ et une borne $M$ **indépendantes** de $x$, ce qui donne la convergence normale — donc uniforme.
**Rédaction.** Fixons $x \in [-1,1]$. Posons $v_{0} = x$ et $v_{n+1} = f(v_{n})$ : par définition, $u_{n}(x) = v_{n}$ pour
tout $n$ (même récurrence, même fonction $f$). Les questions 1.3 à 1.5 ne dépendent que de $v_{0} \in [-1,1]$
(et non de sa valeur précise) : elles donnent donc, pour **tout** $x \in [-1,1]$ :
— $u_{n}(x) \in [a,b]$ pour tout $n \geq 1$ (question 1.3);
— $\vert$ it $ué_{n}$ r $($ é $x$ e$)$ c $\vert$ o $\leq$ mm $k^{n}e^{-}e^{1}$ n $\vert u1_{1}$. $($ 6 $x$)$)$. $\vert$ pour tout $n \geq 2$, où $k = \frac{1}{2-b} \in]0,1[$ ne dépend pas de $x$ (question 1.5

P $u_{1}$ o $($ s $x$ o$)$ ns $=Mf(x=) \in m[aax,b(\vert]a$ p $\vert,$ o $\vert$ u $b\vert$ r$)$ to $=$ ut $\vert ax\vert \in=[-ln1,21]$ (c(aqrue $\vert a$ st $\vert$ io $=$ n 1 $ln$.1 $2$), $\approx$ on $0$ a$,6\vert9u3_{1}(>x)\vert\vert\leq b\vert M=$ p $ln$ o $u^{\frac{3}{2}}$ r $\approx$ tou $0$ t$,4x0$. $5$)D.oCncomme

$\forall n \geq 1, \forall x \in [-1,1], \vert u_{n}(x)\vert \leq k^{n-1}M$

(pour $n = 1$ directement, pour $n \geq 2$ en combinant les deux points ci-dessus). En particulier,

$\Vert u_{n}\Vert_{\infty,[-1,1]} =_{x\in}s_{[}u_{-}p_{1,1]}\vert u_{n}(x)\vert \leq k^{n-1}M.$

La série numérique $\sum_{n\geq1} k^{n-1}M$ est géométrique de raison $k \in]0,1[$, donc convergente. Par comparaison, $\sum_{n\geq1} \Vert u_{n}\Vert_{\infty}$ converge : la série de fonctions $\sum_{n\geq1} u_{n}$ converge normalement, donc uniformément, sur $[-1,1]$.

$\sum_{n\geq1}u_{n}$ converge uniformément sur $[-1,1] \square$

**Commentaire du correcteur.** Le point à souligner explicitement est que $k$ et $M$ sont des
constantes **uniformes en** $x$ : c'est cette indépendance, héritée du fait que les majorations de la
partie 1 ne portaient que sur l'intervalle $[a,b]$ (jamais sur la valeur précise de $v_{0}$), qui transforme la
convergence simple de la partie 1 en convergence normale ici. Omettre ce point revient à ne montrer
que la convergence simple.

## Exercice 3

**Question 1**

**Stratégie.** Linéarité de $\Phi$ immédiate (dérivation et multiplication par des polynômes fixes sont
linéaires); il reste à vérifier la stabilité du degré, en examinant le coefficient dominant.
**Rédaction.** Soit $P \in E_{n} = \mathbb{R}_{n}[X]$ de degré $d \leq n$ (le cas $P = 0$ est trivial), $P = c_{d}X^{d} + ...$
avec $c_{d} /= 0$ si $d \geq 0$. Alors $P^{\prime\prime}$ est de degré $d - 2$ si $d \geq 2$ (nul sinon), $(X^{2} - 1)P^{\prime\prime}$ est de degré $d$
(terme dominant $c_{d} d(d - 1)X^{d}$, car $(X^{2} - 1)$ multiplie par $X^{2}$ au premier ordre) si $d \geq 2$, sinon de
degré $\leq 0$; $4XP^{\prime}$ est de degré $d$ si $d \geq 1$ (terme dominant $4c_{d} dX^{d}$), sinon nul; $2P$ est de degré $d$
(terme dominant $2c_{d}X^{d}$). Dans tous les cas, le coefficient de $X^{d}$ dans $\Phi(P)$ vaut

$c_{d}\bigl[d(d - 1) + 4d + 2\bigr] = c_{d}(d + 1)(d + 2),$

et aucun terme de degré $> d$ n'apparaît. Donc $deg \Phi(P) \leq d \leq n$, c'est-à-dire $\Phi(P) \in E_{n}$. Par
linéarité de la dérivation et de la multiplication par $X^{2} - 1$, $4X$, $2$, $\Phi$ est linéaire. Donc

$\Phi$ est un endomorphisme de $E_{n} \square$

**Commentaire du correcteur.** Le seul point non trivial est la stabilité du degré (que $\Phi(P)$ ne
dépasse pas le degré $n$) : il faut l'établir par un calcul de coefficient dominant, comme ci-dessus, et
pas seulement l'affirmer parce que « les termes se compensent ». Le calcul du coefficient $(d+1)(d+2)$
fait ici sera réutilisé mot pour mot en question 7.1.

**Question 2**

**Stratégie.** Application directe de la formule de $\Phi$ à $P_{k} = X^{k}$, avec un traitement séparé (mais
cohérent) des petits degrés $k = 0,1$.
**Rédaction.** Pour $k \geq 0$, $P_{k}^{\prime} = kX^{k-1}$, $P_{k}^{\prime\prime} = k(k - 1)X^{k-2}$ (avec la convention usuelle que ces
expressions sont nulles si $k < 2$, resp. $k < 1$). Alors

$\Phi(P_{k}) = (X^{2} - 1)k(k - 1)X^{k-2} + 4X \cdot kX^{k-1} + 2X^{k} = k(k - 1)X^{k} - k(k - 1)X^{k-2} + 4kX^{k} + 2X^{k}.$

Donc
$\frac{\Phi(P_{k}) = (k + 1)(k + 2)P_{k} - k(k - 1)P_{k-2}}{erme en P est absent (son coefficient k(k -}$

avec la convention que le t $k_{-2} 1)$ s'annule) pour $k = 0$ et
$k = 1$ : $\Phi(P_{0}) = 2P_{0}$, $\Phi(P_{1}) = 6P_{1}$. $\square$

**Commentaire du correcteur.** C'est la formule pivot de tout l'exercice : toute erreur de signe ou
de coefficient ici se répercute jusqu'à la question 14. On vérifiera par exemple que $\Phi(P_{2}) = 12X^{2} -2$
(soit $12P_{2} - 2P_{0}$), cohérent avec la formule pour $k = 2$.

**Question 3**

**Stratégie.** On lit la matrice colonne par colonne à partir de la formule de la question 2 : la
$j$-ième colonne (indexée de $1$ à $n + 1$, correspondant à $P_{j-1}$) n'a que deux coefficients non nuls.
**Rédaction.** Convenons d'indexer les lignes et colonnes de $1$ à $n + 1$, la colonne $j$ donnant les
coordonnées de $\Phi(P_{j-1})$ dans $\mathscr{B} = (P_{0},...,P_{n})$. D'après la question 2 :

$\Phi(P_{0}) = 2P_{0}, \Phi(P_{1}) = 6P_{1}, \Phi(P_{2}) = 12P_{2} - 2P_{0}.$

Les trois premières colonnes de $M$ sont donc

$\left(2\right) \left(0\right) \left(-02\right)$

col. 1 $= \left(\left(00$.. $\right)\right),$ col. 2 $= \left(\left(60$.. $\right)\right),$ col. 3 $= \left(\left(102\right)\right).$

$0$. $0$. $\left($ ... $\right)$

$0$

qPuoeusrti $j$ on $\in$ 2 $\left[3$,$,$ d $n$ on $+$ c $1$ l $\right]$ a( $j$ s-oiiètm $k$ e $=$ co $j$ lo$-$ nn $1$ e $\in$ de $\left[2M,n\right]$)n,'a $\Phi($ q $Pu_{j}e_{-}d_{1}$ e$)$ u $=$ x $j$ c $($ o $j$ effi $+$ c $1$ ie$)$ n $Pt_{j}s_{-1}$ no$-$ n $($ n $j$ u$-$ ls $1$:$)(j - 2)P_{j-3}$ d'après la

$M_{j,j} = j(j + 1), M_{j-2,j} = -(j - 1)(j - 2),$ tous les autres coefficients de la colonne $j$ sont nuls

(pour $j \in \left[3,n + 1\right]$). $\square$

**Commentaire du correcteur.** La matrice $M$ n'est ni diagonale ni triangulaire au sens strict
des indices consécutifs, mais elle est triangulaire supérieure au sens large : $M_{i,j} = 0$ dès que $i > j$,
ce qui sera la clé de la question 4 (les valeurs propres se lisent sur la diagonale). Prendre garde à la
convention d'indexation demandée par l'énoncé (colonnes numérotées de $1$ à $n + 1$, et non de $0$ à $n$)
pour éviter un décalage d'indice.

**Question 4**

**Stratégie.** $M$ est triangulaire supérieure (question 3) : ses valeurs propres sont ses coefficients
diagonaux, qu'il suffit de comparer pour établir qu'ils sont deux à deux distincts.
nLoenp **R** noul **é** y **d** lns **a** ôq **c** mu **t**'e **i** a **o** uc **n** ax**.** rlaDigc'tnaéeprsirsè $\leq$ tsiq $j$ lua(elqidgu'neusent $j$ ieoemnta3ét,vrepicnoetuutreriltaloenumgtue $j$ nlat $\in$ irlie $\left[$ g $1$ ne$,$ s $n$ et $j+$ le$-1$ p $2\right]$ r,)ol:ad $M$ uciotelodsntesnde $($ o $X$ n $j$ c$-$ dter $M$ i $M$ ang$)$ nu,'ladaoidrneecscsuoepesffiévracielieeuunrtress.

$j,j$
pàrlo'ipnrdeiscseo $k$ nt $=$ ex $j$ a$-$ cte $1$ m $\in$ e $\left[$ n $0$ t$,$ s $n$ e $\right]$ s:coefficients diagonaux $M_{j,j} = j(j+1)$, $j = 1,...,n+1$, soit, en repassant

$\lambda_{k} = (k + 1)(k + 2), k = 0,...,n.$

La fonction $k \mapsto (k+1)(k+2)$ est strictement croissante sur $\mathbb{N}$ (produit de deux facteurs strictement
croissants et positifs), donc les $\lambda_{k}$ sont deux à deux distincts :

$\lambda_{0} = 2 < \lambda_{1} = 6 < \lambda_{2} = 12 < \cdot\cdot\cdot < \lambda_{n} = (n + 1)(n + 2)$

ce sont $n + 1$ valeurs propres deux à deux distinctes de $\Phi$. $\square$

**Commentaire du correcteur.** Le raisonnement clé — souvent baclé — est de justifier que
les valeurs propres d'une matrice triangulaire sont ses coefficients diagonaux (conséquence du calcul
du déterminant $det(M -XI)$ par développement, lui-même triangulaire), et non de l'admettre sans
justification.

**Question 5**

**Stratégie.** $0$ n'étant pas valeur propre de $\Phi$ (question 4), $\Phi$ est injectif, donc bijectif en dimension
finie.
**Rédaction.** D'après la question 4, $Sp(\Phi) = \{\lambda_{0},...,\lambda_{n}\}$ avec $\lambda_{k} = (k + 1)(k + 2) \geq 2 > 0$ pour
tout $k \geq 0$ : $0 \in/ Sp(\Phi)$. Donc $\Phi$ est injectif (un endomorphisme non injectif admettrait $0$ comme
valeur propre, associée à un vecteur non nul de son noyau). $E_{n}$ étant de dimension finie, $\Phi$ injectif
équivaut à $\Phi$ bijectif. Donc

$\Phi$ est un automorphisme de $E_{n} \square$

**Commentaire du correcteur.** L'argument dimension finie (injectif $\Leftrightarrow$ surjectif $\Leftrightarrow$ bijectif)
est indispensable à citer explicitement : sans lui, l'injectivité seule ne suffirait pas à conclure à la
bijectivité dans un espace de dimension infinie.

**Question 6**

**Stratégie.** $\Phi$ possède $n + 1 = dimE_{n}$ valeurs propres distinctes : c'est le critère le plus direct
de diagonalisabilité.
**Rédaction.** $dimE_{n} = n + 1$ (base $\mathscr{B} = (P_{0},...,P_{n})$). D'après la question 4, $\Phi$ possède $n + 1$
valeurs propres deux à deux distinctes. Un endomorphisme d'un espace de dimension $N$ possédant $N$
valeurs propres distinctes est diagonalisable (chaque sous-espace propre contient au moins un vecteur
non nul, la somme des sous-espaces propres est directe et sa dimension est $\geq n + 1 = dimE_{n}$, donc
$E_{n}$ est somme directe des sous-espaces propres). Donc

$\Phi$ est diagonalisable

De plus, la somme des dimensions des $n + 1$ sous-espaces propres vaut $dimE_{n} = n + 1$, et chacune
est $\geq 1$ : nécessairement,

chaque sous-espace propre $E_{\lambda_{k}}$ est de dimension $1 \square$

**Commentaire du correcteur.** Le passage « $n + 1$ valeurs propres distinctes dans un espace
de dimension $n + 1 \Rightarrow$ chaque sous-espace propre est une droite » est un argument de comptage de
dimensions qu'il faut détailler (et non simplement énoncer), car il est réutilisé sans discussion dans
toute la suite (questions 7 à 14).

**Question 7.1**

**Stratégie.** On généralise le calcul de coefficient dominant de la question 1 à un polynôme
quelconque de degré $d$, ce qui donne $deg \Phi(P) = deg P$ ; en écrivant que $T$ est vecteur propre, on
identifie son degré à $k$ par comparaison des coefficients dominants.
**Rédaction.** Soit $P \in E_{n} \backslash\{0\}$ de degré $d$, de coefficient dominant $c_{d} /= 0$. D'après le calcul de la
question 1, le coefficient de $X^{d}$ dans $\Phi(P)$ vaut $c_{d}(d + 1)(d + 2)$, et $\Phi(P)$ n'a pas de terme de degré
$> d$; comme $(d + 1)(d + 2) /= 0$, ce coefficient est non nul, donc

$deg \Phi(P) = deg P = d (\forall P \in E_{n} \backslash \{0\}).$

Soit maintenant $T$ un vecteur propre de $\Phi$ associé à $\lambda_{k}$ ( $T /= 0$), de degré $d$ et de coefficient dominant
$c_{d} /= 0$. Alors $\Phi(T) = \lambda_{k}T$ : en particulier $\Phi(T)$ a même degré $d$ que $T$ (ce qui est cohérent avec le
résultat ci-dessus) et le coefficient de $X^{d}$ dans $\Phi(T)$ vaut à la fois $c_{d}(d + 1)(d + 2)$ (calcul général)
et $\lambda_{k}c_{d}$ (car $\Phi(T) = \lambda_{k}T = \lambda_{k}c_{d}X^{d} + ...$). Donc

$c_{d}(d + 1)(d + 2) = \lambda_{k}c_{d},$ et $c_{d} /= 0 =\Rightarrow (d + 1)(d + 2) = \lambda_{k} = (k + 1)(k + 2).$

La fonction $x \mapsto (x + 1)(x + 2)$ est strictement croissante donc injective sur $\mathbb{N}$, donc $d = k$ :

$deg T = k \square$

**Commentaire du correcteur.** Le point à ne pas escamoter est que $\Phi$ ne fait jamais baisser
le degré (le calcul de la question 1 le montre pour tout $P /= 0$, pas seulement pour les $P_{k}$) : c'est ce
fait, combiné à l'injectivité de $k \mapsto (k + 1)(k + 2)$, qui permet l'identification $d = k$.

**Question 7.2**

**Stratégie.** On montre que $\Phi$ commute avec l'involution $R \mapsto R(-X)$, en vérifiant l'identité sur
l'expression explicite de $\Phi$.
**Rédaction.** Pour $R \in E_{n}$, notons $R(X) = R(-X)$. Alors $R^{\prime}(X) = -R^{\prime}(-X)$ et $R^{\prime\prime}(X) =$
$\prime_{\prime} \widetilde \widetilde \widetilde$
$R (-X)$. Donc

$\Phi(R)(X) = (X^{2} - 1)R^{\prime\prime}(X) + 4XR^{\prime}(X) + 2R(X) = (X^{2} - 1)R^{\prime\prime}(-X) - 4XR^{\prime}(-X) + 2R(-X).$
$\widetilde \widetilde \widetilde \widetilde$
D'autre part, en évaluant $\Phi(R)(Y ) = (Y^{2} - 1)R^{\prime\prime}(Y ) + 4Y R^{\prime}(Y ) + 2R(Y )$ en $Y = -X$ :

$\Phi(R)(-X) = (X^{2}-1)R^{\prime\prime}(-X)+4(-X)R^{\prime}(-X)+2R(-X) = (X^{2}-1)R^{\prime\prime}(-X)-4XR^{\prime}(-X)+2R(-X).$

Les deux expressions coïncident : $\Phi(R) = \widetilde{\Phi(R)}$ pour tout $R \in E_{n}$.
$\widetilde$
Appliquons ceci à $R = T$, vecteur propre de $\Phi$ pour $\lambda_{k}$ : $\Phi(T) = \lambda_{k}T$, donc

$\Phi(Q) = \Phi(T) = \widetilde{\Phi(T)} = \lambda_{k}T = \lambda_{k}T = \lambda_{k}Q.$
$\widetilde \widetilde \widetilde$

Comme $T /= 0$, $Q(X) = T(-X) /= 0$ (un polynôme non nul évalué en $-X$ reste non nul). Donc

$Q$ est un vecteur propre de $\Phi$ associé à la valeur propre $\lambda_{k} \square$

**Commentaire du correcteur.** La méthode efficace est de prouver l'identité opératorielle $\Phi \circ$
$(\cdot) = (\cdot) \circ \Phi$ une fois pour toutes (elle provient de la parité de $X^{2} - 1$ et de $2$, et de l'imparité de
$4\widetilde{X}$ dan $\widetilde{s}$ l'expression de $\Phi$), plutôt que de refaire le calcul terme à terme sur un $T$ générique.

**Question 8**

**Stratégie.** L'espace propre $E_{\lambda_{k}}$ est une droite (question 6); on y choisit le vecteur $T$ de coefficient
dominant $1$ et l'on montre que la relation de parité demandée est automatique, en comparant les
coefficients dominants de $T$ et de $T$.
de s **R** es **é** é **d** l **a** ém **ct** e **i** n **o** t **n** s**.**. PFaixrolnasq $k$ ue $\in$ st $\left[$ i $0$ o$,$ n $n$ 7 $\right]$.. $\widetilde$ 1P,a $d$ r $e$ l $g$ a $T$ qu $=$ es $k$ ti:onno6t,on $Es^{\lambda_{k}}c_{k}$ e$/=$ st $0$ unsoendcrooietffie cvieecnttordioemllein:asnoti.tP $T$ os$/=$ on $0$ s un

$Q_{k} := \frac{1}{c_{k}} T,$

qui est un vecteur propre de $\Phi$ pour $\lambda_{k}$ (multiple scalaire non nul de $T$), monique (coefficient
dominant $1$) et de degré $k$.
Montrons que $Q_{k}(-X) = (-1)^{k}Q_{k}(X)$. D'après la question 7.2, $T = T(-X)$ est aussi vecteur
propre pour $\lambda_{k}$, donc appartient à la droite $E_{\lambda_{k}} = Vect(T)$ : il exist $\widetilde{e} \mu \in \mathbb{R}$ tel que $T = \mu T$. En
$k \widetilde k$
comparant les coefficients de $X$ des deux membres : le coefficient dominant de $T(X) = c_{k}X + ...$
e $\mu$ s $ct_{k}$. $c^{k}$ D,odnocnc $c_{k}$ c $($ e$-$ lu $1$ i$)_{k}$ de $=T\mu(c-_{k}X$, e$)$ t $=c_{k}c^{k}/=(-0X$ d$)o^{k}$ nn $+$ e $\cdot\mu\cdot\cdot==(c-^{k}(1-)_{k}1$.$)^{k}$ A $X$ i $n^{k}$ si $+T.(.-. X$ es$)$ t $=c^{k}\left(--11\right)_{k}^{k}T$; $($ c $X$ elu$)$,i edtee $\mu$ n $T$ d $($ i $X$ vi$)$ saenstt

par $c_{k} /= 0$ :
$Q_{k}(-X) = (-1)^{k}Q_{k}(X).$

Unicité. Si $Q_{k}^{\prime}$ est un autre polynôme monique de degré $k$ dans $E_{\lambda_{k}}$, alors $Q_{k}^{\prime} = \alpha Q_{k}$ pour un $\alpha \in \mathbb{R}^{\ast}$
(droite vectorielle), et l'égalité des coefficients dominants ( $1 = \alpha \cdot 1$) impose $\alpha = 1$, donc $Q_{k}^{\prime} = Q_{k}$ :
$Q_{k}$ est l'unique élément monique de degré $k$ de $E_{\lambda_{k}}$, et il vérifie automatiquement la relation de
parité demandée.
Enfin, $(Q_{0},...,Q_{n})$ est une famille libre : les $Q_{k}$ sont de degrés $0,1,...,n$ deux à deux distincts
(échelonnement en degré : toute combinaison linéaire nulle $\sum\alpha_{k}Q_{k} = 0$ force, en examinant le plus

haut degré non annulé, tous les $\alpha_{k}$ à être nuls). C'est donc une famille libre de $n + 1 = dimE_{n}$
vecteurs de $E_{n}$ : une base. Donc

il existe une unique base $\mathscr{U} = (Q_{0},...,Q_{n})$ de $E_{n}$ vérifiant les conditions demandées $\square$

**Commentaire du correcteur.** La simplification décisive est de remarquer que la parité
$Q_{k}(-X) = (-1)^{k}Q_{k}(X)$ n'est pas une condition supplémentaire à imposer : elle découle **automa-**tiquement de la comparaison des coefficients dominants dès que l'on normalise $T$ en polynôme
monique. Un candidat qui poserait « on choisit $\mu = (-1)^{k}$ » sans le justifier perdrait l'unicité de la
construction.

**Question 9**

**Stratégie.** Traduction directe de l'identité $Q_{k}(-X) = (-1)^{k}Q_{k}(X)$ en langage de parité de
fonctions.
**Rédaction.** Par définition, une fonction $g$ est paire si $g(-X) = g(X)$, impaire si $g(-X) =$
$-g(X)$. La relation $Q_{k}(-X) = (-1)^{k}Q_{k}(X)$ donne exactement :

$Q_{k}$ est une fonction paire si $k$ est pair, impaire si $k$ est impair $\square$

(i.e. $Q_{k}$ a la parité de son degré $k$, et ne contient donc que des monômes de même parité que $k$).

**Commentaire du correcteur.** Conséquence immédiate mais qu'il faut énoncer clairement :
elle explique par exemple pourquoi $Q_{2}$ et $Q_{3}$ (question 11) n'ont respectivement que des puissances
paires et impaires de $X$.

**Question 10**

**Stratégie.** $(Q_{0},...,Q_{k})$ est une sous-famille de la base $\mathscr{U}$ de $E_{n}$ (question 8), de degrés étagés
$0,...,k$ : c'est l'argument d'échelonnement en degré appliqué à $R_{k}[X]$.
**Rédaction.** $(Q_{0},...,Q_{k})$ est libre (sous-famille d'une famille libre — la base $\mathscr{U}$ , question 8), de
$k + 1$ vecteurs de degrés $0,1,...,k$ respectivement, tous inclus dans $\mathbb{R}_{k}[X] = E_{k}$ (puisque $deg Q_{i} =$
$i \leq k$). Or $dim\mathbb{R}_{k}[X] = k +1$ : une famille libre de $k +1$ vecteurs dans un espace de dimension $k +1$
est une base. Donc
$(Q_{0},Q_{1},...,Q_{k})$ est une base de $\mathbb{R}_{k}[X] \square$

**Commentaire du correcteur.** Résultat immédiat une fois la question 8 acquise : il prépare
directement la question 14 (décomposition de $S \in \mathbb{R}_{j-1}[X]$ sur $(Q_{0},...,Q_{j-1})$).

**Question 11**

**Stratégie.** On calcule $Q_{k}$ pour $k = 0,1,2,3$ en écrivant $Q_{k} = X^{k}+($ termes de même parité que $k,$ de degré $<$
$k)$, et en résolvant $\Phi(Q_{k}) = \lambda_{k}Q_{k}$ grâce à la formule de la question 2.
**Rédaction.** $k = 0$ : $\Phi(P_{0}) = 2P_{0} = \lambda_{0}P_{0}$ (question 2), donc $P_{0} = 1$ est déjà monique, propre
pour $\lambda_{0}$ : $Q_{0} = 1$.
$k = 1$ : $\Phi(P_{1}) = 6P_{1} = \lambda_{1}P_{1}$ (question 2), $P_{1} = X$ est monique, propre pour $\lambda_{1}$ : $Q_{1} = X$.
$k = 2$ : $Q_{2}$ est pair (question 9) et monique de degré $2$ : $Q_{2} = X^{2} + c$. D'après la question 2,
$\Phi(P_{2}) = 12P_{2} - 2P_{0} = 12X^{2} - 2$ et $\Phi(P_{0}) = 2P_{0} = 2$, donc par linéarité

$\Phi(Q_{2}) = \Phi(X^{2}) + c\Phi(1) = (12X^{2} - 2) + 2c = 12X^{2} + (2c - 2).$

On veut $\Phi(Q_{2}) = \lambda_{2}Q_{2} = 12(X^{2} + c) = 12X^{2} + 12c$, d'où $2c - 2 = 12c$, soit $c = -\frac{1}{5}$ :

$Q_{2} = X^{2} - \frac{1}{5}$

$k = 3$ : $Q_{3}$ est impair (question 9) et monique de degré $3$ : $Q_{3} = X^{3} + cX$. D'après la question
2 : $\Phi(P_{3}) = 20P_{3} - 6P_{1} = 20X^{3} - 6X$ et $\Phi(P_{1}) = 6P_{1} = 6X$, donc

$\Phi(Q_{3}) = (20X^{3} - 6X) + c(6X) = 20X^{3} + (6c - 6)X.$

On veut $\Phi(Q_{3}) = \lambda_{3}Q_{3} = 20(X^{3} + cX) = 20X^{3} + 20cX$, d'où $6c - 6 = 20c$, soit $c = -\frac{3}{7}$ :

$Q_{3} = X^{3} - \frac{3}{7}X \square$

**Commentaire du correcteur.** La parité établie en question 9 fait gagner un temps précieux :
elle élimine d'emblée la moitié des coefficients inconnus ( $Q_{2}$ n'a pas de terme en $X$, $Q_{3}$ n'a pas de
terme constant ni en $X^{2}$), ce qui réduit chaque calcul à la détermination d'un seul coefficient.

**Question 12**

**Stratégie.** Vérification des axiomes du produit scalaire : bilinéarité symétrique immédiate, positivité par positivité de l'intégrande, caractère défini par annulation d'une fonction continue positive
sur un segment.
**Rédaction.** L'application $(P,Q) \mapsto (P\vert Q) = \int_{-1}^{1}(1 - t^{2})P(t)Q(t)dt$ est :

bilinéaire : linéarité de l'intégrale en $P$ (à $Q$ fixé) et en $Q$ (à $P$ fixé), les applications $t \mapsto$
$(1 - t^{2})P(t)Q(t)$ étant continues sur le segment $[-1,1]$ donc intégrables;
symétrique : $(1 - t^{2})P(t)Q(t) =_{2} (1 - t^{2})Q(t_{2})P(t)$ pour tout $t$, donc $(P\vert Q) = (Q\vert P)$;

d'oùpo $($ s $P$ it $\vert$ i $P$ ve$) =$: p $\int_{-1}^{1}$ our $(t1\in-[t-_{2})1P,1(]t$,$)_{2}1d-tt\geq\geq0$; $0$ et $P(t) \geq 0$, donc l'intégrande de $(P\vert P)$ est $\geq 0$ sur $[-1,1]$,

$[$ d$-$'i $1$ nd$,$ t $1$ éég$]$ fi,rndail'eeinnt:uésglulreapslpeuornsuuonlnlsese: $($ ge $P$ mll $\vert$ e $P$ ene$)$ stte $=$ dsto $0$ nn.uclLildeaesnuftorinqccueteisomengemn $t$ ten $\mapsto$ ntu)l.l $($ eP $1$ sou$-$ urr $t[t^{2}-)\in1P,](-1t])1^{2}$ ($,$ u $1$ en $[$ s,et $1$ fo$-$ cno $t$ n $c_{2}$ tti $>$ ionnu $0$ e,codenottnipcnuo $P$ sei $($ tp $t$ i$)$ o $v_{2}$ sei $=$ tsiuv $0$ er,

i.e. $P(t) = 0$. Ainsi $P$ s'annule sur l'intervalle infini $] - 1,1[$ : un polynôme ayant une infinité de
racines est nul, donc $P = 0$.
Ainsi $(\cdot\vert\cdot)$ est bilinéaire symétrique définie positive :

$(P,Q) \mapsto \int_{-1}^{1}(1 - t^{2})P(t)Q(t)dt$ est un produit scalaire sur $E_{n} \square$

**Commentaire du correcteur.** L'argument « fonction continue positive d'intégrale nulle sur
un segment $\Rightarrow$ nulle sur ce segment » (et non seulement presque partout, une subtilité de théorie
de l'intégration hors programme ici) est le point technique à énoncer proprement; le poids $(1 - t^{2})$
s'annulant aux bornes $\pm1$ ne pose pas de problème car on ne travaille que sur l'ouvert $] - 1,1[$ pour
conclure $P \equiv 0$.

**Question 13.1**

**Stratégie.** Deux intégrations par parties successives, en utilisant que $(1-t^{2})$ s'annule en $t = \pm1$
pour éliminer systématiquement les termes de bord.

**Rédaction.** Posons, pour $P \in E_{n}$, $g(t) = (t^{2}-1)P(t)$, de sorte que $\Phi(P) = g^{\prime\prime}$. Pour $P,Q \in E_{n}$ :

$(\Phi(P)\vert Q) = \int_{-1}^{1}(1 - t^{2})g^{\prime\prime}(t)Q(t)dt.$

Première intégration par parties (facteurs $g^{\prime\prime}$ et $(1 - t^{2})Q$) :

$= \Bigl[(1 - t^{2})g^{\prime}(t)Q(t)\Bigr]_{-1}^{1} - \int_{-1}^{1} \bigl[(1 - t^{2})Q(t)\bigr]^{\prime} g^{\prime}(t)dt.$

Le crochet est nul car $1 - t^{2} = 0$ en $t = \pm1$. Donc, avec $[(1 - t^{2})Q]^{\prime} = -2tQ + (1 - t^{2})Q^{\prime}$ :

$(\Phi(P)\vert Q) = -\int_{-1}^{1} \bigl[ - 2tQ(t) + (1 - t^{2})Q^{\prime}(t)\bigr]g^{\prime}(t)dt.$

Seconde intégration par parties, en posant $h(t) = -2tQ(t) + (1 - t^{2})Q^{\prime}(t)$ (facteurs $h$ et $g^{\prime}$) :

$(\Phi(P)\vert Q) = -\Bigl[h(t)g(t)\Bigr]_{-1}^{1} + \int_{-1}^{1} h^{\prime}(t)g(t)dt.$

Le crochet est nul car $g(\pm1) = (t^{2} - 1)P(t)\vert_{t=\pm1} = 0$. Il reste

$(\Phi(P)\vert Q) = \int_{-1}^{1} h^{\prime}(t)g(t)dt, h^{\prime}(t) = -2Q(t) - 4tQ^{\prime}(t) + (1 - t^{2})Q^{\prime\prime}(t).$

Or $g(t) = (t^{2} - 1)P(t) = -(1 - t^{2})P(t)$, donc

$(\Phi(P)\vert Q) = -\int_{-1}^{1}(1-t^{2})P(t)\bigl[-2Q(t)-4tQ^{\prime}(t)+(1-t^{2})Q^{\prime\prime}(t)\bigr]dt = \int_{-1}^{1}(1-t^{2})P(t)\bigl[2Q(t)+4tQ^{\prime}(t)-(1-t^{2})Q^{\prime\prime}(t)\bigr]dt.$

Le crochet vaut exactement $(t^{2}-1)Q^{\prime\prime}(t)+4tQ^{\prime}(t)+2Q(t) = \Phi(Q)(t)$ (définition de $\Phi$, car $-(1-t^{2}) =$
$t^{2} - 1$). Donc
$(\Phi(P)\vert Q) = \int_{-1}^{1}(1 - t^{2})P(t)\Phi(Q)(t)dt = (P\vert\Phi(Q)).$

$\forall P,Q \in E_{n}, (\Phi(P)\vert Q) = (P\vert\Phi(Q)) : \Phi$ est un endomorphisme symétrique (autoadjoint) de $(E_{n},(\cdot\vert\cdot)) \square$

**Commentaire du correcteur.** L'annulation des deux crochets de bord, à chaque intégration
par parties, tient exactement à l'annulation de $1 - t^{2}$ (respectivement de $t^{2} - 1$, via $g$) en $t = \pm1$ :
c'est ce qui rend l'opérateur $\Phi$ autoadjoint pour ce produit scalaire précis, et pas pour un autre —
un point à souligner explicitement plutôt que de le laisser implicite dans le calcul.

**Question 13.2**

de $\Phi$ **St** ( **r** q **a** u **t** e **é** s **g** t **i** io **e** n**.** O1n3.1c)alceutl $\Phi$ e $\left(Q\Phi(Q) i=)\vert Q\lambda_{j})Q$ deddeeul'xauftarçeon—s —etvli'aon $\Phi$ c $(Q$ o $m_{i})$ p $=$ are $\lambda,_{i}Q$ s $a_{i}$ cdh'aunntclôetsé $\lambda$, viadelauxsyàmdéetruixe
$j j j k$
distincts (question 4).
**Rédaction.** Soient $i /= j$ dans $\left[0,n\right]$. D'une part, $Q_{i}$ étant vecteur propre de $\Phi$ pour $\lambda_{i}$ :

$(\Phi(Q_{i})\vert Q_{j}) = (\lambda_{i}Q_{i}\vert Q_{j}) = \lambda_{i}(Q_{i}\vert Q_{j}).$

D'autre part, par symétrie de $\Phi$ (question 13.1) puis $\Phi(Q_{j}) = \lambda_{j}Q_{j}$ et symétrie du produit scalaire :

$(\Phi(Q_{i})\vert Q_{j}) = (Q_{i}\vert\Phi(Q_{j})) = (Q_{i}\vert\lambda_{j}Q_{j}) = \lambda_{j}(Q_{i}\vert Q_{j}).$

Edonnécgalant : $\lambda_{i}(Q_{i}\vert Q_{j}) = \lambda_{j}(Q_{i}\vert Q_{j})$, soit $(\lambda_{i} - \lambda_{j})(Q_{i}\vert Q_{j}) = 0$. Comme $i /= j$, $\lambda_{i} /= \lambda_{j}$ (question 4),

$(Q_{i}\vert Q_{j}) = 0$ pour tout $i /= j$

L $\square$ a famille $\mathscr{U} = (Q_{0},...,Q_{n})$, déjà une base (question 8), est donc une base **orthogonale** pour $(\cdot\vert\cdot)$.

**Commentaire du correcteur.** C'est l'argument standard « vecteurs propres associés à des
valeurs propres distinctes d'un endomorphisme autoadjoint sont orthogonaux » : il repose entièrement
sur la symétrie établie en 13.1 et sur la distinction des valeurs propres établie en question 4 — deux
résultats antérieurs qu'il faut citer explicitement, pas seulement réutiliser en silence.

**Question 14**

**Stratégie.** On décompose $S$ dans la base de $\mathbb{R}_{j-1}[X]$ fournie par la question 10, puis on utilise
l'orthogonalité de la question 13.2 terme à terme.
**Rédaction.** Soit $j \in \left[1,n\right]$ et $S \in \mathbb{R}_{j-1}[X]$. D'après la question 10 (appliquée à $k = j - 1$),
$(Q_{0},...,Q_{j-1})$ est une base de $\mathbb{R}_{j-1}[X]$ : il existe des scalaires $\alpha_{0},...,\alpha_{j-1}$ tels que $S = \sum_{i=0}^{j-1} \alpha_{i}Q_{i}$.
Par bilinéarité du produit scalaire,

$(S\vert Q_{j}) = \sum_{i=0}^{j-1}\alpha_{i} (Q_{i}\vert Q_{j}).$

Pour chaque $i \in \left[0,j - 1\right]$, $i /= j$, donc $(Q_{i}\vert Q_{j}) = 0$ (question 13.2). Donc

$\forall S \in \mathbb{R}_{j-1}[X], (S\vert Q_{j}) = 0 \square$

**Commentaire du correcteur.** Ce résultat exprime que $Q_{j}$ est orthogonal à tout $\mathbb{R}_{j-1}[X]$ :
combiné à la question 9 (parité) et à la construction unitaire de la question 8, il caractérise $(Q_{k})_{k\geq0}$
comme la famille de polynômes orthogonaux associée au poids $(1-t^{2})$ sur $[-1,1]$ — les analogues, à
$(3/2)$
normalisation près, des polynômes de Gegenbauer $C_{k}$ . Ce rapprochement, hors programme, n'est
mentionné qu'à titre culturel et n'intervient dans aucune démonstration ci-dessus.
## Exercice 4

Questions préliminaires

**Question 1**

**Stratégie.** Théorème des valeurs intermédiaires, en utilisant le comportement du terme dominant
d'un polynôme de degré impair en $\pm\infty$.
**Rédaction.** Soit $P \in \mathbb{R}[X]$ de degré impair $2m + 1$ ( $m \in \mathbb{N}$), de coefficient dominant $a /= 0$.
Quitte à remplacer $P$ par $-P$ (qui a les mêmes racines), on peut supposer $a > 0$. Comme $deg P$ est
e $x$ imst $\rightarrow$ pcaoirn$-$,t $\infty$ i $P$ nu $($, $x$ el$)$'seu $\sim$ xr $p^{x}$ o $\mathbb{R}^{\rightarrow}s^{+}$ a( $n^{\infty}$ fotn $a$ éct $x$ ta $i^{2}$ o $n^{m}$ n $t^{+}$ p $i^{1}$ mo $\rightarrow$ lpyani $+$ or)m $\infty$. iDaeloetn) $P$ c: $($ pi $x$ la$)$ rex $\sim$ lie $s^{x}$ t $t^{\rightarrow}$ e $h^{-}$ é $Ao^{\infty}$ rè $>a$ m $x$ e $0^{2m}$ d $t^{+}$ ee $s^{1}$ l vq $\rightarrow$ aulee$-$ u $P$ r $\infty$ s $(A$ in($)$ ctea $>$ rrm $x0é^{2}d^{m}$ ei $a^{+}$ t $i^{1}$ r $P$ e $\rightarrow$ s $(-$ ap $A-$ p$)\infty$ li $<$ ququé $0$ a.snu $P$ dr

$[-A,A]$, il existe $c \in [-A,A]$ tel que $P(c) = 0$. Donc

tout polynôme réel de degré impair possède au moins une racine réelle $\square$

**Commentaire du correcteur.** Le cas $a < 0$ ne doit pas être traité séparément : le passage à $-P$
(mêmes racines) est la façon la plus économique de s'y ramener, plutôt que de recopier l'argument
avec les inégalités inversées.

**Question 2**

**Stratégie.** Les racines de $X^{11} - 1$ sont les racines onzièmes de l'unité, obtenues par résolution
directe dans $\mathbb{C}$.
**Rédaction.** $z \in \mathbb{C}$ vérifie $z^{11} = 1$ si et seulement si $\vert z\vert^{11} = 1$ (donc $\vert z\vert = 1$) et $11arg(z) \equiv 0 [2\pi]$,
donc $arg(z) = \frac{2k\pi}{11}$ pour un $k \in \mathbb{Z}$. Les valeurs de $z = e^{i\cdot2k\pi/11}$ sont $2\pi$-périodiques en $k$ modulo $11$,

donc distinctes pour $k = 0,1,...,10$. Comme $X^{11} - 1$ est de degré $11$, il a au plus $11$ racines : ce
sont exactement
$\omega_{k} = e^{2ik\pi/11}, k = 0,1,...,10 \square$

$\omega_{2}$

$\omega_{1}$

$\omega_{0} = 1$

**Figure 3** – Les 11 racines de $X^{11} - 1$, régulièrement réparties sur le cercle unité.

**Commentaire du correcteur.** La justification qu'il n'y a **pas** d'autre racine repose sur le
compte : $11$ valeurs distinctes de $k$ modulo $11$ donnent $11$ complexes distincts, exactement le nombre
de racines d'un polynôme de degré $11$ (compté avec multiplicité, et ici toutes simples car distinctes) :
il n'en manque donc aucune.

**Question 3**

**Stratégie.** On factorise $X^{11} - 1$ par $(X - 1)$ pour faire apparaître $\sum_{k=0}^{10} X^{k}$, puis on retire la
racine $\omega_{0} = 1$ de la liste précédente; la non-réalité se lit sur l'argument $2k\pi/11$.
**Rédaction.** Pour tout $X$ : $(X - 1)\sum_{k=0}^{10} X^{k} = X^{11} - 1$ (identité usuelle de factorisation, ou
télescopage direct). Donc les racines de $X^{11}-1$ sont exactement $\{1\}\cup\{$ racines de $\sum_{k=0}^{10} X^{k}\}$, l'union
étant disjointe si et seulement si $1$ n'est pas racine de $\sum_{k}X^{k}$ — ce qui est le cas car $\sum_{k=0}^{10} 1^{k} = 11 /= 0$.
D'après la question 2, les racines de $X^{11} - 1$ sont les $\omega = e^{2ik\pi/11}$, $k = 0,...,10$, et $\omega_{0} = 1$. Donc

$10$
les racines de $\sum_{k=0}^{k}X$ sont $\omega_{k} = e^{2ik\pi/11}, k = 1,...,10$

(dix racines, simples, cohérent $a_{2}v_{i}e_{k}c_{\pi/}l_{1}e_{1}$ degré $10$ du polynôme). $\bigl( \bigr)$
Aucune n'est réelle : $\omega_{k} = e$ est réel si et seulement si $sin \frac{2k\pi}{11} = 0$, i.e. $\frac{2k\pi}{11} \equiv 0 [\pi]$, i.e.
d $11$ e $\vert112$. $k$.DCoonmc me $pgcd(2,11) = 1$, cela équivaut à $11 \vert k$. Pour $k \in \{1,...,10\}$, $k$ n'est jamais multiple

aucune des dix racines de $\sum_{k=0}^{10} X^{k}$ n'est réelle $\square$

**Commentaire du correcteur.** Le point technique est $pgcd(2,11) = 1$ (lemme de Gauss) qui
pdeer $1$ m $1$ eptadremsiim $1,$ p$.$ l$.$ ifi$.,$ e $1$ r $01$. $1 \vert 2k$ en $11 \vert k$ : sans lui, on ne pourrait pas exclure directement les multiples

**Le problème des dés**

**Question 4**

**Stratégie.** Lecture directe de l'énoncé : $U$ et $V$ sont les résultats de deux dés à six faces numérotées de $1$ à $6$.
dan **R** s $\left[$ **é** $1$ **d**$,6$ **a** $\right]$ **c**, **t** $S$ **io** $=$ **n.** $U$ P $+$ ar $V$ dépfirnenitdiosne,s $U$ va $(\Omega$ le$)$ ur $=$ s d $V$ a $($ n $\Omega$ s$)\left[1=+\left[11,,66\right]$. $+$ C $6$ o $\right]$ m $=$ m $\left[2$ e$,1U2,\right]V$, etsocnhtaqinudeévpaelneduarndteesceett iàntvearlveaulrles

est effectivement atteinte (par exemple $s = U + V$ avec $U = max(1,s - 6),...$ ; plus simplement,
$s$ po $=$ ur $\left[2$ chesat $\right]$ quatete $s$ in $\in$ t $\left[$ p $2$ a$,$ r $12(\right]1,$ e $1$ n$)$,chqouiisiasspanrotb $U$ ab $=$ ilit $k$ é, $PV(U==s -1)Pk($ a $V$ ve $=$ c $k1,)s>-0k$ p $\in$ ar $\left[1$ h$,$ y $6$ p $\right]$,opthoèssseib,leetpdoeurmtêomuet

$s \in 2,12$ ). Donc $\left[ \right] \left[ \right]$
$U(\Omega) = V (\Omega) = 1,6 , S(\Omega) = 2,12 \square$

mpoaiin **C** st,a **o** uu **m** stsi **m** liisq **e** au **n** ne **t** t **a** cq **i** h **r** ua **e** eq **d** uce **u** hav **c** qa **o** ul **r** eeu **re** fra **c** yc **t** e **e** e **u** ast **r** u**.** anItletefapinurtotebvaaévbreiifilcietpérrnnoobonnabsnieluuitlléleem,steqrnuictitqesumereean $S$ timnpepolpsiicetiuitvteemp—aesntsco'reréstuitrtcidleiessé $\left[$ e $2$ cp$,$ o $1$ on $2$ ud $\right]$ r,

donner un sens à « $S$ suit une loi uniforme sur $\left[2,12\right]$ ».

**Question 5**

finie **S**, **t** d **r** o **a** n **t** c **ég** u **i** n **e.** p $S$ olyéntaônmteà; vsoaulesulr'shydpaontshlè'seenseenmcabdleréfien(iu $\left[$ n $2,$ if $1$ o $2$ r $\right]$ m, esa),fcohnacqtuioenpgréonbéarbaitlriticéeveasuttu $1$ n$/$ e $11$ s.omme

don **R** c $P$ **éd** $(S$ **ac** $=$ **tio** $s$ **n**$)$ **.** $=$ S $o_{\frac{1}{11}}$ usplo'huyrptootuhtès $s$ e $\in$ en $\left[2$ ca$,1$ d $2$ r $\right]$ é.eP, $S$ arsudiétfilnaitloioinu,niforme sur $\left[2,12\right]$ (qui compte $11$ éléments),

$12$
$G_{S}(t) = E(t^{S}) = \sum_{s=2}^{12}P(S = s)t^{s} = \frac{1}{11} \sum_{s=2}^{s}t ,$

somme finie de monômes : c'est bien une fonction polynomiale. En factorisant $t^{2}$ :

$10$
$G_{S}(t) = \frac{t^{2}}{11} \sum_{k=0}^{k}t \square$

**Commentaire du correcteur.** La finitude du support de $S$ (question 4) est ce qui transforme
la série génératrice, a priori une série entière, en un polynôme : c'est ce qu'il faut souligner, la
fonction génératrice d'une variable à support infini (par exemple géométrique) n'étant en général
pas polynomiale.

**Question 6**

**Stratégie.** On factorise $G_{S}$ en un facteur $t^{2}$ (racine double en $0$) et le polynôme $\sum_{k=0}^{10} t^{k}$ dont
les racines ont été calculées en question 3.
**Rédaction.** D'après la question 5, $G_{S}(t) = \frac{t^{2}}{11} \sum_{k=0}^{10} t^{k}$. Les racines de $G_{S}$ sont donc celles de $t^{2}$

(à savoir $0$, avec multiplicité $2$) et celles de $\sum_{k=0}^{10} t^{k}$, calculées en question 3 : $e^{2ik\pi/11}$, $k = 1,...,10$
(dix racines simples, non réelles). Donc

les racines de $G_{S}$ dans $\mathbb{C}$ sont $0$ (double) et $e^{2ik\pi/11}, k = 1,...,10$ (simples)

soit $12$ racines comptées avec multiplicité, cohérent avec $deg G_{S} = 12$. $\square$

**Commentaire du correcteur.** Point à retenir pour la suite : le seul réel parmi les racines de
$G_{S}$ est $0$ — c'est exactement ce fait, établi ici, qui armera la contradiction de la question 10.

**Question 7**

cons **S** t **t** a **r** n **a** t **t**, **é** fa **g** c **ie** to**.** r $U$ isapbrleenpdarse $t$ s. valeurs dans $\left[1,6\right]$ : sa fonction génératrice est un polynôme sans terme

non **R** n **é** u **d** lle **a**) **c**, **t** a **io** v **n** ec**.** Notons $pp_{k}==1$. $P$ A $(U$ lor $=$ s $k) > 0$ pour $k \in \left[1,6\right]$ (hypothèse : chaque face a une probabilité
$\sum_{k=1}^{6} k$

$G_{U}(t) = \sum_{k=1}^{6}p_{k}t^{k} = t\sum_{k=1}^{6}p_{k}t^{k-1} = tQ(t), Q(t) := \sum_{k=1}^{6}p_{k}t^{k-1} = p_{1}+p_{2}t+p_{3}t^{2}+p_{4}t^{3}+p_{5}t^{4}+p_{6}t^{5}.$

De même, avec $q_{k} = P(V = k) > 0$ pour $k \in \left[1,6\right]$, $\sum q_{k} = 1$ :

$G_{V} (t) = tR(t), R(t) := \sum_{k=1}^{6}q_{k}t^{k-1} = q_{1} + q_{2}t + q_{3}t^{2} + q_{4}t^{3} + q_{5}t^{4} + q_{6}t^{5}.$

$Q(X) = \sum_{k=1}^{6}p_{k}X^{k-1}, R(X) = \sum_{k=1}^{6}q_{k}X^{k-1} \square$

**Commentaire du correcteur.** Noter d'emblée deux faits qui serviront en questions 8 et 10 :
$Q$ (et $R$) sont de degré exactement $5$ (car $p_{6} /= 0$, resp. $q_{6} /= 0$, par hypothèse — chaque face a une
probabilité non nulle), et $Q(0) = p_{1} > 0$ (resp. $R(0) = q_{1} > 0$).

**Question 8**

**Stratégie.** $Q$ et $R$ sont de degré $5$, impair : la question préliminaire 1 s'applique directement.
**Rédaction.** D'après la question 7, $Q(X) = \sum_{k=1}^{6} p_{k}X^{k-1}$ a pour coefficient de $X^{5}$ le réel $p_{6} > 0$
(hypothèse : chaque face du dé $U$ a une probabilité non nulle) : $Q$ est donc de degré exactement $5$,
impair. D'après la question préliminaire 1, $Q$ possède au moins une racine réelle. De même, $R$ est
de degré exactement $5$ (coefficient $q_{6} > 0$), donc possède au moins une racine réelle. Donc

$Q$ et $R$ possèdent chacun au moins une racine réelle $\square$

**Commentaire du correcteur.** C'est ici que l'hypothèse « chaque face possède une probabilité
non nulle » entre en jeu de façon décisive : sans elle, $p_{6}$ (ou $q_{6}$) pourrait être nul, $Q$ (ou $R$) serait de
degré $< 5$, potentiellement pair, et l'argument de la question préliminaire 1 ne s'appliquerait plus.

**Question 9**

**Stratégie.** $U$ et $V$ étant indépendantes et à valeurs dans $\mathbb{N}$, la fonction génératrice de leur
somme est le produit des fonctions génératrices (résultat de cours).
**Rédaction.** $U$ et $V$ sont indépendantes, à valeurs dans $\mathbb{N}$ : par le théorème du programme
sur la fonction génératrice d'une somme de variables indépendantes, $G_{U+V} = G_{U} \cdot G_{V}$ , c'est-à-dire
$G_{S} = G_{U} \cdot G_{V}$ . D'après la question 7, $G_{U}(t) = tQ(t)$ et $G_{V} (t) = tR(t)$, donc

$\forall t \in \mathbb{R}, G_{S}(t) = G_{U}(t)G_{V} (t) = t^{2} Q(t)R(t) \square$

**Commentaire du correcteur.** Le théorème invoqué (fonction génératrice d'une somme de variables indépendantes à valeurs dans $\mathbb{N}$ égale au produit des fonctions génératrices) est explicitement
au programme de PSI; il n'a pas à être redémontré ici, seulement cité et appliqué avec ses hypothèses
vérifiées (indépendance, valeurs dans $\mathbb{N}$).

**Question 10**

**Stratégie.** On évalue $G_{S}$ en une racine réelle de $Q$ (question 8) : elle doit être racine de $G_{S}$,
donc valoir $0$ (question 6); or $Q(0) = p_{1} > 0$ (question 7) : contradiction.
**Rédaction.** Par la question 8, $Q$ possède une racine réelle $r$ : $Q(r) = 0$. D'après la question 9
(qui vaut pour tout réel $t$, en particulier sous l'hypothèse encadrée « $S$ suit une loi uniforme », dont
on rappelle qu'elle a servi à établir les questions 5 et 6) :

$G_{S}(r) = r^{2} Q(r)R(r) = r^{2} \cdot 0 \cdot R(r) = 0.$

Donc $r$ est une racine réelle de $G_{S}$. Or, d'après la question 6, les racines de $G_{S}$ dans $\mathbb{C}$ sont $0$ (double)
et les dix complexes $e^{2ik\pi/11}$ ( $k = 1,...,10$), qui sont tous **non réels** (question 3). La seule racine
réelle possible de $G_{S}$ est donc $r = 0$.
Ainsi $Q(0) = 0$. Or, d'après la question 7, $Q(0) = p_{1} = P(U = 1)$, qui est **strictement positif**
par hypothèse (chaque face de chaque dé a une probabilité non nulle d'apparition). On obtient donc
$0 = Q(0) = p_{1} > 0$, ce qui est absurde. Donc

la supposition encadrée « $S$ suit une loi uniforme » est fausse $\square$

**Commentaire du correcteur.** Cette contradiction est l'aboutissement de tout l'exercice : elle
mobilise à la fois le lemme des polynômes de degré impair (question préliminaire 1), le calcul explicite
des racines non réelles de $\sum X^{k}$ (question 3, elle-même dérivée des racines onzièmes de l'unité de
la question 2), la factorisation de $G_{S}$ (question 6) et celle de $G_{S} = G_{U}G_{V}$ (question 9). Omettre
l'un de ces chaînons — par exemple ne pas vérifier que toutes les racines non nulles de $G_{S}$ sont non
réelles — laisserait un trou dans la preuve.

**Question 11**

**Stratégie.** La question 10 a montré, pour des dés quelconques (probabilités $p_{k},q_{k} > 0$ arbitraires
sur chaque face), que l'hypothèse « $S$ uniforme » est toujours fausse : la réponse à la question 11 en
découle directement, sans nouvelle hypothèse à faire.
**Rédaction.** Le raisonnement des questions 4 à 10 n'a fait aucune hypothèse sur les probabilités
$(p_{k})_{1\leq k\leq6}$ et $(q_{k})_{1\leq k\leq6}$ des deux dés, si ce n'est qu'elles sont strictement positives et somment à
$1$ chacune (dés à six faces, « pas forcément équilibrés », chaque face de probabilité non nulle). Le
rcaoinscolnunteàmcehnatqsu'aepfpoliisqàuel'dimonpcosàsitboiulittéchqouiex $S$ de $=$ p $U$ on $+$ dé $V$ ratsiuoinvedleas ldoeiuuxnidfoésrmvéersifiuarn $\left[$ t $2,$ c $1$ e $2$ s $\right]$.coDnotnracintes, et

non : il est impossible de truquer deux dés à six faces (à faces toutes de probabilité
$\square$
non nulle) pour que $S$ suive une loi uniforme

**Commentaire du correcteur.** La condition « chaque face a une probabilité non nulle »,
imposée dès le début de l'énoncé, est essentielle : elle exclut par exemple les « dés de Sicherman
généralisés dégénérés » qui concentreraient certaines faces à probabilité nulle. C'est un résultat
classique de probabilités discrètes (impossibilité de rendre uniforme la somme de deux dés usuels),
ici redémontré par une méthode purement algébrique via les racines de l'unité, sans recours à un
argument probabiliste ad hoc.
