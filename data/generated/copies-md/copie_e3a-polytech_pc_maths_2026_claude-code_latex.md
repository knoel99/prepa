# Corrigé — Mathématiques

e3a Polytech, épreuve PC8M, filière PC — session 2026

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document est donc une copie IA et non un corrigé du jury : il a été rédigé à partir
du seul sujet et des programmes officiels de première et deuxième années (filières PCSI puis PC). Le
bloc « Commentaire du correcteur » qui clôt chaque question ne rapporte donc aucune statistique ni
remarque de jury; il signale les pièges intrinsèques à la question — hypothèse à vérifier, cas dégénéré,
erreur de calcul classique — que révèle la lecture attentive de l'énoncé et du programme.

**Thème et fil directeur.** Le sujet comporte trois exercices indépendants, chacun bâti sur un même
schéma pédagogique : des questions préliminaires isolent un ou deux résultats généraux, puis un
exemple concret les met en œuvre jusqu'à un résultat frappant. L'exercice 1 étudie un endomorphisme antisymétrique de $\mathbb{R}^{5}$ : on montre qu'il n'est pas diagonalisable, que son carré l'est (spectre
$\{0,-1,-3\}$), et on construit explicitement une base adaptée à cette réduction. L'exercice 2 étudie la
régularité et le comportement asymptotique en $0^{+}$ d'intégrales à paramètre $F(x) = \int_{0}^{1} f(t)/(x+t)dt$,
d'abord sur les monômes (où apparaît le polynôme de Taylor de $ln(1 + X)$), puis sur $f = exp$, où
une combinaison bien choisie de primitives fait apparaître une fonction constante — le levier de
tout l'exercice. L'exercice 3 ramène un problème de probabilités (extremums de la variance d'une
variable à trois valeurs) à l'étude d'une fonction de deux variables sur un triangle compact, résolue
sans aucun point critique intérieur : toute la difficulté se concentre sur le bord.

**Carte stratégique.** Aucun barème n'étant disponible, l'ordre de traitement conseillé suit la structure du sujet lui-même :
— Les questions préliminaires de chaque exercice (Ex. 1 Q1–4, Ex. 2 Q1–3) sont du cours pur, à
traiter en premier et sans hésitation : elles fournissent les outils du reste de l'exercice.
— Dans l'exercice 1, les questions 5.1 à 7 sont mécaniques (calcul matriciel, rang, un théorème du
cours); les questions 8 à 10 sont le cœur de l'exercice — c'est là que la place laissée par l'énoncé
(« on pourra utiliser... ») doit être exploitée avec soin, en particulier à la question 9 où deux
résultats préliminaires distincts se combinent.
— Dans l'exercice 2, la question 5.3 est la plus exposée au risque de calcul : une seule erreur de
signe s'y propage jusqu'à la question 5.4. La question 6 est la plus longue et la plus gratifiante :
elle se déverrouille entièrement par le calcul de $L^{\prime}(x)$, qui doit tomber strictement à zéro — un
contrôle immédiat de la validité du calcul.
— L'exercice 3 est court mais entièrement charnière sur la question 4.5 (absence de point critique
intérieur) : une fois ce fait acquis, tout se ramène à l'étude, sur $[0,1]$, de la seule fonction $g$
introduite à la question 4.6, qui réapparaît sur les trois arêtes du triangle.
## Exercice 1

Questions préliminaires

**Question 1**

**Stratégie.** Il s'agit d'appliquer deux fois la définition d'un vecteur propre.

**Rédaction.** Soit $\mu$ valeur propre de $g$ : il existe $x \in H$, $x /= 0$, tel que $g(x) = \mu x$. Alors

$g^{2}(x) = g(g(x)) = g(\mu x) = \mu g(x) = \mu^{2}x.$

Comme $x /= 0$, ceci montre que $\mu^{2}$ est valeur propre de $g^{2}$, de vecteur propre associé $x$. $\square$

**Commentaire du correcteur.** Question de prise en main : il faut résister à la tentation d'invoquer un résultat général de composition de spectres (qui n'existe pas ici sous cette forme) et se
contenter d'appliquer $g$ deux fois à la définition.

**Question 2**

**Stratégie.** On part de $g^{2}(x) = \lambda x$ avec $\lambda /= 0$ et on calcule $g^{2}(g(x))$; le point délicat est d'écarter
le cas $g(x) = 0$.
**Rédaction.** Soit $x$ vecteur propre de $g^{2}$ associé à $\lambda /= 0$ : $x /= 0$ et $g^{2}(x) = \lambda x$. Alors

$g^{2}(g(x)) = g\bigl(g^{2}(x)\bigr) = g(\lambda x) = \lambda g(x).$

Il reste à vérifier $g(x) /= 0$ : si $g(x) = 0$, alors $g^{2}(x) = g(0) = 0 = \lambda x$, et comme $\lambda /= 0$ ceci force
$x = 0$, ce qui contredit $x /= 0$. Donc $g(x) /= 0$, et l'égalité ci-dessus montre que $g(x)$ est vecteur
propre de $g^{2}$ associé à la valeur propre $\lambda$. $\square$

**Commentaire du correcteur.** Le piège de cette question est précisément d'omettre la vérification $g(x) /= 0$ : sans elle, on n'a pas montré que $g(x)$ est un vecteur propre (qui doit être non nul
par définition), seulement que $g^{2}(g(x)) = \lambda g(x)$.

**Question 3**

**Stratégie.** Pour deux sous-espaces, somme directe équivaut à intersection réduite à $\{0\}$ : c'est
ce qu'on montre.
**Rédaction.** Soient $\mu_{1} /= \mu_{2}$ deux valeurs propres de $g$, et $E_{\mu1}$, $E_{\mu2}$ les sous-espaces propres
associés. Soit $x \in E_{\mu1} \cap E_{\mu2}$. Alors $g(x) = \mu_{1}x$ et $g(x) = \mu_{2}x$, donc $(\mu_{1} -\mu_{2})x = 0$. Comme $\mu_{1} /= \mu_{2}$,
on a $x = 0$. Ainsi $E_{\mu1} \cap E_{\mu2} = \{0\}$, ce qui équivaut, pour deux sous-espaces vectoriels, à ce que leur
somme soit directe :
$E_{\mu1} + E_{\mu2} = E_{\mu1} \oplus E_{\mu2} .$

$\square$

**Commentaire du correcteur.** Pour plusieurs sous-espaces propres la caractérisation par intersections deux à deux nulles ne suffirait plus (il faudrait une famille de vecteurs propres associés à des
valeurs propres distinctes et libre); ici, avec seulement deux sous-espaces, l'argument par intersection
est le plus court et pleinement valide.

**Question 4**

**Stratégie.** Résultats de cours, sans démonstration comme demandé.
**Rédaction.** Pour $A \in \mathcal{M}_{n}(\mathbb{R})$, $n \geqslant 2$ :

$det(-A) = (-1)^{n} det(A)$ et $det(A^{\top}) = det(A) .$

$\square$

**Commentaire du correcteur.** Piège classique : oublier le facteur $(-1)^{n}$ pour $det(-A)$ — c'est
faux de croire $det(-A) = -det(A)$ dès que $n$ est pair (c'est le cas $n = 5$ plus loin où $n$ est impair,
donc $det(-A) = -det(A)$, mais la formule générale dépend de la parité de $n$).

**Partie principale**

**Question 5.1**

**Stratégie.** Calcul direct : additionner $M$ et sa transposée terme à terme.
**Rédaction.** La matrice $M$ est tridiagonale, de diagonale nulle, de sur-diagonale $(-1,-1,-1,-1)$
et de sous-diagonale $(1,1,1,1)$. Sa transposée $M^{\top}$ échange sur- et sous-diagonale : $M^{\top}$ a pour surdiagonale $(1,1,1,1)$ et sous-diagonale $(-1,-1,-1,-1)$. En sommant terme à terme,

$M + M^{\top} = 0_{5} .$

$\square$

**Commentaire du correcteur.** Ce résultat, anodin en apparence, est la clé de tout l'exercice :
il signifie que $M$ est antisymétrique, propriété qui sera reformulée à la question 5.6 sous forme
vectorielle $(f(x) \vert y) = -(x \vert f(y))$, et réutilisée jusqu'à la question 9.

**Question 5.2**

**Stratégie.** $f$ automorphisme équivaut à $det(M) /= 0$; on exploite l'antisymétrie de $M$ en dimension impaire.
**Rédaction.** Puisque $M + M^{\top} = 0$, on a $M^{\top} = -M$, donc par la question 4 (avec $n = 5$,
impair) :
$det(M) = det(M^{\top}) = det(-M) = (-1)^{5} det(M) = -det(M).$

D'où $2det(M) = 0$, soit $det(M) = 0$. La matrice $M$ n'est donc pas inversible, et

$f$ n'est pas un automorphisme de $E .$

$\square$

**Commentaire du correcteur.** Argument à retenir : toute matrice antisymétrique réelle de
taille impaire est de déterminant nul, donc non inversible — c'est un fait de parité pur, indépendant
des coefficients précis de $M$.

**Question 5.3**

**Stratégie.** On détermine $ker(M)$ par résolution directe du système $MX = 0$; le rang s'en déduit
par le théorème du rang.
**Rédaction.** Soit $X = (x_{1},...,x_{5})^{\top}$ tel que $MX = 0$. Les cinq équations (lignes de $M$) s'écrivent :

$-x_{2} = 0, x_{1} - x_{3} = 0, x_{2} - x_{4} = 0, x_{3} - x_{5} = 0, x_{4} = 0.$

On en tire $x_{2} = x_{4} = 0$ et $x_{1} = x_{3} = x_{5}$. En posant $x_{1} = t \in \mathbb{R}$, l'ensemble des solutions est la
droite vectorielle engendrée par $w = (1,0,1,0,1)$. Donc $dimker(M) = 1$, et par le théorème du rang
appliqué à $M : \mathbb{R}^{5} \rightarrow \mathbb{R}^{5}$ :
$rg(M) = 5 - dimker(M) = 4 .$
$\square$

**Commentaire du correcteur.** Erreur fréquente sur ce type de système creux : résoudre les
équations dans le désordre et perdre une relation. Ici l'ordre naturel (ligne 1, puis 3, puis 5) donne
directement $x_{2} = x_{4} = 0$, puis les lignes 2 et 4 donnent $x_{1} = x_{3} = x_{5}$ : la vérification que $w$ satisfait
bien $Mw = 0$ est immédiate et vaut la peine d'être faite.

**Question 5.4**

**Stratégie.** Il s'agit de vérifier $(M^{2})^{\top} = M^{2}$, en utilisant $M^{\top} = -M$.
**Rédaction.** La matrice de $f^{2} = f \circ f$ dans la base orthonormale $\mathscr{B}$ est $M^{2}$. Or

$(M^{2})^{\top} = (M^{\top})^{2} = (-M)^{2} = M^{2}.$

Donc $M^{2}$ est symétrique, ce qui signifie exactement, la base étant orthonormale, que

$f^{2}$ est un endomorphisme autoadjoint (symétrique) de $E .$

$\square$

**Commentaire du correcteur.** La justification $(AB)^{\top} = B^{\top}A^{\top}$ appliquée à $A = B = M$
donne $(M^{2})^{\top} = M^{\top}M^{\top} = (-M)(-M) = M^{2}$ : deux signes se compensent, il ne faut pas conclure
trop vite à la symétrie de $M$ elle-même (qui, elle, est antisymétrique).

**Question 5.5**

**Stratégie.** Application directe du théorème spectral aux matrices symétriques réelles, au programme de la partie « réduction des endomorphismes autoadjoints ».
**Rédaction.** D'après la question 5.4, $M^{2}$ est une matrice symétrique réelle. Le théorème spectral affirme que toute matrice symétrique réelle est diagonalisable (dans une base orthonormale de
vecteurs propres). Donc
$M^{2}$ est diagonalisable dans $\mathcal{M}_{5}(\mathbb{R}) .$

$\square$

**Commentaire du correcteur.** Le mot « alors » dans l'énoncé signale explicitement que cette
question ne demande aucun calcul : c'est une application immédiate du théorème spectral, à condition
d'avoir établi la symétrie de $M^{2}$ à la question précédente.

**Question 5.6**

**Stratégie.** Traduire le produit scalaire usuel en produit matriciel et utiliser $M^{\top} = -M$.

$(MX$ **R**$)é_{\top}$ **d** $Y$ **ac** $=$ **tio** $Xn_{\top}$**.** $M$ P $o_{\top}$ u $Y$ r $x$. $,$ C $y$ o $\in$ mm $E$ ed $M$ e $c_{\top}$ oo $=$ rd$-$ on $M$ né(eqsu $X$ es$,$ t $Y$ ionda5n.1s)l,a base orthonormale $\mathscr{B}$, on a $(f(x) \vert y) =$

$(f(x) \vert y) = X^{\top}(-M)Y = -X^{\top}MY = -(x \vert f(y)).$

$\forall(x,y) \in E^{2}, (f(x) \vert y) = -(x \vert f(y)) .$

$\square$

**Commentaire du correcteur.** Cette identité, réécriture vectorielle de l'antisymétrie de $M$, est
l'outil qui remplacera systématiquement, dans la suite, tout calcul matriciel explicite — elle sera
invoquée aux questions 6.1, 6.3, 7 et 9.

**Question 6.1**

**Stratégie.** On utilise l'identité de la question 5.6 avec $x = y$ vecteur propre.
don **R** c **édaction.** Pour tout $x \in E$, la question 5.6 donne $(f(x) \vert x) = -(x \vert f(x))$, soit $2(f(x) \vert x) = 0$,

$\forall x \in E, (f(x) \vert x) = 0.$ ( $\ast$)

Soit $\mu$ une valeur propre réelle de $f$, de vecteur propre $x /= 0$ : $f(x) = \mu x$. Alors $(\ast)$ donne $\mu\Vert x\Vert^{2} = 0$,
et comme $x /= 0$, $\Vert x\Vert^{2} /= 0$, donc $\mu = 0$. Ainsi toute valeur propre de $f$ est nulle. Réciproquement, $0$
est bien valeur propre de $f$ puisque $ker(f) = ker(M)$ est non réduit à $\{0\}$ (question 5.3). Donc

$0$ est l'unique valeur propre de $f .$

$\square$

**Commentaire du correcteur.** Il faut les deux sens : que $0$ soit la seule valeur propre possible
(l'argument $(\ast)$) ne suffit pas à conclure que $f$ a une valeur propre — c'est la question 5.3 (noyau
non trivial) qui l'assure.

**Question 6.2**

**Stratégie.** Raisonnement par l'absurde à partir de la question 6.1.
**Rédaction.** Si $f$ était diagonalisable, sa matrice dans une base de vecteurs propres serait diagonale, à coefficients diagonaux les valeurs propres de $f$ — ici uniquement $0$ d'après 6.1. La matrice
de $f$ dans cette base serait donc la matrice nulle, ce qui signifierait $f = 0$. Or $f /= 0$ (par exemple
$f(e_{1}) = e_{2} /= 0$, lu sur la première colonne de $M$). Contradiction, donc

$f$ n'est pas diagonalisable $.$

$\square$

**Commentaire du correcteur.** Piège classique de ce type de question : croire qu'un endomorphisme non nul de noyau non trivial ( $f$ non injectif) ne peut de toute façon pas être diagonalisable;
c'est faux en général (un projecteur non nul de noyau non trivial est diagonalisable). C'est bien
l'unicité de la valeur propre $0$ qui force ici $f = 0$, pas la seule non-injectivité.

**Question 6.3**

**Stratégie.** On combine l'antisymétrie de $f$ (question 5.6) avec la définition d'une valeur propre
de $f^{2}$.
**Rédaction.** Soit $\lambda /= 0$ valeur propre de $f^{2}$, de vecteur propre $x /= 0$ : $f^{2}(x) = \lambda x$. En appliquant
la question 5.6 au couple $(x,f(x))$ :

$(f(x) \vert f(x)) = -(x \vert f(f(x))) = -(x \vert f^{2}(x)) = -\lambda(x \vert x) = -\lambda\Vert x\Vert^{2}.$

$\lambda$ Or$/=(0f($ p $x$ a$)$ r $\vert$ h $f$ y $($ p $x$ o$)$ t$)$ hè $=$ se $\Vert$, $f(x)\Vert^{2} \geqslant 0$ et $\Vert x\Vert^{2} > 0$ (car $x /= 0$). Donc $-\lambda\Vert x\Vert^{2} \geqslant 0$, soit $\lambda \leqslant 0$. Comme

$\lambda < 0 .$
$\square$

**Commentaire du correcteur.** On utilise ici que $M^{2}$ est symétrique réelle (question 5.4), donc
ses valeurs propres sont réelles : la comparaison $\lambda \leqslant 0$ n'aurait aucun sens si $\lambda$ pouvait être complexe.
Le résultat admis ensuite ( $Sp(f^{2}) = \{0,-1,-3\}$) est cohérent : les deux valeurs non nulles sont bien
strictement négatives.

**Question 7**

**Stratégie.** Le théorème du rang donne l'égalité des dimensions; il reste à montrer que l'intersection est triviale, en utilisant l'identité 5.6.
**Rédaction.** Par le théorème du rang, $dimker(f)+dimIm(f) = dimE = 5$; d'après les questions
5.3 et 6.1, $dimker(f) = 1$ et $dimIm(f) = 4$, soit $1 + 4 = 5$ : les dimensions sont compatibles avec

une somme directe. Montrons $ker(f)\cap Im(f) = \{0\}$. Soit $z \in ker(f)\cap Im(f)$ : il existe $y \in E$ tel que
$z = f(y)$, et $f(z) = 0$. Par la question 5.6 appliquée à $(y,z)$ :

$(z \vert z) = (f(y) \vert z) = -(y \vert f(z)) = -(y \vert 0) = 0.$

Donc $\Vert z\Vert^{2} = 0$, d'où $z = 0$. Ainsi $ker(f) \cap Im(f) = \{0\}$, et comme $dimker(f) + dimIm(f) = dimE$,

$E = ker(f) \oplus Im(f) .$

$\square$

**Commentaire du correcteur.** Il ne suffit pas d'invoquer l'égalité des dimensions : pour un
endomorphisme quelconque de $E$, $ker(f)$ et $Im(f)$ ne sont supplémentaires que sous des hypothèses
supplémentaires (ici, l'antisymétrie de $f$, via l'identité 5.6); sans cette vérification d'intersection
triviale, l'égalité des dimensions seule est insuffisante.

**Question 8.1**

**Stratégie.** On suppose une relation de liaison entre $x$ et $f(x)$, on lui applique $f$, et on utilise le
signe de $\lambda$ établi à la question 6.3 pour aboutir à une contradiction.
**Rédaction.** Soit $x /= 0$ vecteur propre de $f^{2}$ associé à $\lambda /= 0$ (donc $\lambda < 0$ par 6.3). Soient $a,b \in \mathbb{R}$
tels que
$ax + bf(x) = 0.$ ( $\dagger$)

Si $b = 0$, $(\dagger)$ donne $ax = 0$, et comme $x /= 0$, $a = 0$ : la relation est triviale. Supposons $b /= 0$. Alors
$f(x) = -\frac{a}{b} x$; notons $k = -a/b$, de sorte que $f(x) = k x$. En appliquant $f$ :

$f^{2}(x) = k f(x) = k^{2}x.$

Or $f^{2}(x) = \lambda x$ avec $x /= 0$, donc $\lambda = k^{2} \geqslant 0$. Ceci contredit $\lambda < 0$ (question 6.3). Donc l'hypothèse
$b /= 0$ est impossible, ce qui force $b = 0$ puis $a = 0$. La seule relation $(\dagger)$ est la relation triviale, donc

$(x,f(x))$ est une famille libre $.$

$\square$

**Commentaire du correcteur.** L'articulation logique est ici plus importante que le calcul :
c'est le signe strictement négatif de $\lambda$, établi à la question précédente, qui interdit à $x$ d'être un
vecteur propre de $f$ lui-même (auquel cas $f(x) = kx$ donnerait $\lambda = k^{2} \geqslant 0$). Une famille $(x,f(x))$
liée équivaudrait précisément à $x$ vecteur propre de $f$, exclu par la question 6.1 sauf si $\lambda = 0$.

**Question 8.2**

**Stratégie.** On montre l'inclusion $Vect(x,f(x)) \subset Im(f)$, puis on conclut avec la liberté établie
en 8.1.
**Rédaction.** D'une part, $f(x) \in Im(f)$ trivialement. D'autre part, comme $\lambda /= 0$,
$x = \frac{1}{\lambda}f^{2}(x) = f\Bigl(\frac{1}{\lambda}f(x)\Bigr) \in Im(f).$

Donc $Vect(x,f(x)) \subset Im(f)$. Par la question 8.1, $(x,f(x))$ est libre, donc $Vect(x,f(x))$ est un
sous-espace de dimension $2$, c'est-à-dire un plan vectoriel, inclus dans $Im(f)$ :

$(x,f(x))$ engendre un plan vectoriel de $Im(f) .$

$\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est $x \in Im(f)$ : ce n'est pas trivial
(contrairement à $f(x) \in Im(f)$), et repose sur l'inversibilité du scalaire $\lambda$, c'est-à-dire précisément
sur l'hypothèse $\lambda /= 0$.

**Question 9**

**Stratégie.** On établit que $Vect(u,f(u))$ et $Vect(v,f(v))$ sont chacun inclus dans un sous-espace
propre de $f^{2}$, distincts, donc en somme directe; le compte des dimensions conclut.
**Rédaction.** Notons $E_{-1}$ et $E_{-3}$ les sous-espaces propres de $f^{2}$ associés à $-1$ et $-3$. Par la
question 2 des préliminaires (appliquée à $g = f$), $f(u) \in E_{-1}$ (car $f^{2}(u) = -u /= 0$) et $f(v) \in E_{-3}$
(car $f^{2}(v) = -3v /= 0$); et bien sûr $u \in E_{-1}$, $v \in E_{-3}$. Donc

$Vect(u,f(u)) \subset E_{-1}, Vect(v,f(v)) \subset E_{-3}.$

Comme $-1 /= -3$, la question 3 des préliminaires donne $E_{-1} \cap E_{-3} = \{0\}$, donc a fortiori

$Vect(u,f(u)) \cap Vect(v,f(v)) = \{0\}.$

Par la question 8.1 (appliquée successivement à $u$ avec $\lambda = -1$, puis à $v$ avec $\lambda = -3$), les familles
$(u,f(u))$ et $(v,f(v))$ sont chacune libres. Une famille formée de la réunion de deux familles libres
dont les espaces engendrés sont en somme directe est encore libre : donc $(u,f(u),v,f(v))$ est une
famille libre de $4$ vecteurs de $Im(f)$ (inclusion obtenue à la question 8.2). Comme $dimIm(f) = 4$
(question 5.3 et théorème du rang), cette famille libre de cardinal $4$ est une base de $Im(f)$ :

$(u,f(u),v,f(v))$ est une base de $Im(f) .$

$\square$

**Commentaire du correcteur.** C'est la question la plus dense de l'exercice : elle mobilise quatre
résultats antérieurs (préliminaires 2 et 3, questions 8.1 et 8.2). L'erreur la plus probable est d'oublier
de justifier que $f(u) \in E_{-1}$ (et non de supposer que $f(u) = u$ ou un multiple de $u$, ce qui est faux
puisque $u$ n'est pas $f$-propre) : ce point s'obtient uniquement via la question préliminaire 2.

**Question 10**

**Stratégie.** On complète $(u,f(u),v,f(v))$, base de $Im(f)$, par un vecteur $w$ non nul de $ker(f)$
(question 5.3), pour obtenir une base de $E$ ; on y lit la matrice de $f$.
**Rédaction.** Par la question 7, $E = ker(f) \oplus Im(f)$. Soit $w = (1,0,1,0,1)$ (question 5.3), base
de la droite $ker(f)$. Alors $\mathscr{B}^{\prime} = (w,u,f(u),v,f(v))$ est une base de $E$ (concaténation d'une base de
$ker(f)$ et d'une base de $Im(f)$, en somme directe). Calculons l'image de chaque vecteur de $\mathscr{B}^{\prime}$ par
$f$ :
——— $fff\left(fwu\right)(u$ e $=)$ s$)$ t $0$, $=$ pc $f$ aar $r_{2}($ d $wu$ é$)$ fi $\in=$ n $k$ it$-e$ i $r$ o $u($ n $f$,($)$ cl;eartr $u$ oi $\in$ siè $E$ me)v,escotietu $f$ r $($ d $f$ e $(u\mathscr{B}))^{\prime} =$: $f-(u1)\cdot=u$; $1 \cdot f(u)$;

—— $ff\left((vf)(v=))1=\cdot ff(^{2}v()v$,$)$ l $=$ e c$-$ in $3$ q $v$ ui(ècmare $v$ ve $\in$ ct $Ee^{-}u_{- \prime}^{1}r_{3}$)d,eso $\mathscr{B}$ i $t^{\prime} f$; $(f(v)) = -3 \cdot v$. $\prime$

La matrice de $f$ dans la base $\mathscr{B}$ (colonnes = images des vecteurs de $\mathscr{B}$ , dans l'ordre
$(w,u,f(u),v,f(v))$) est donc $\left(0 0 0 0 0 \right)$

$T = \left(\left(000 100 -001 000 -003\right)\right),$

$0 0 0 1 0$
qui est exactement de la forme demandée avec

$\alpha = -1, \beta = 1, \gamma = -3, \delta = 1 .$

Cette matrice $T$ représente le même endomorphisme $f$ que $M$, dans une autre base : $M$ et $T$ sont
donc semblables. $\square$

**Commentaire du correcteur.** Il est essentiel de fixer un ordre précis pour la base $\mathscr{B}^{\prime}$ et de s'y
tenir : la matrice $T$ dépend $\bigl($ d $0$ e ce$-$ t $1$ o $\bigr)$ rdre (ici, l'ordre $(w,u,f(u),v,f(v))$ imposé $\bigl($ p $0$ ar $-$ la $3$ f $\bigr)$ orme même

de $T$, qui isole un bloc $2\times2$ pour la valeur propre $-1$ de $f^{2}$ et un bloc pour $-3$).
$1 0 1 0$
On vérifie a posteriori que chaque bloc, élevé au carré, redonne bien $-Id$ et $-3Id$ respectivement
— un contrôle rapide et payant.

**Schéma de synthèse.** La figure 1 résume la décomposition de $E$ obtenue : une droite propre de
$f$ (le noyau) en somme directe avec deux plans invariants par $f$, sur chacun desquels $f$ agit comme
une « rotation-dilatation » de carré $-\vert\lambda\vert Id$.

$E = \mathbb{R}^{5}$

$\oplus \oplus$

$ker(f)$
$Vect(u,f(u)) Vect(v,f(v))$
$dim1 2 2$
$f = -1 \cdot Id f = -3 \cdot Id$
$w = (1,0,1,0,1)$

$Im(f) = Vect(u,f(u)) \oplus Vect(v,f(v))$

**Figure 1** – Décomposition $E = ker(f)\oplus Im(f)$, avec $Im(f)$ lui-même somme directe des deux plans
invariants correspondant aux valeurs propres $-1$ et $-3$ de $f^{2}$.
## Exercice 2

Questions préliminaires

**Question 1**

**Stratégie.** Formule de Taylor-Young à l'ordre 2 pour l'exponentielle, résultat de cours.

**Rédaction.**
$e^{t} = 1 + t + \frac{t^{2}}{2} + o(t^{2})$ au voisinage de $0 .$

$\square$

**Commentaire du correcteur.** Résultat immédiat, à condition de ne pas confondre développement limité et développement en série entière (ici seul le DL à l'ordre 2 est demandé, sans reste
intégral).

**Question 2**

**Stratégie.** $H$ est une primitive de $h$ qui s'annule en $a$ : c'est le théorème fondamental de l'analyse.
**Rédaction.** La fonction $h$ est continue sur $\mathbb{R}_{+}^{\ast}$. Le théorème fondamental de l'analyse (existence
de primitives d'une fonction continue sur un intervalle) assure que $x \mapsto \int_{a}^{x} h(t)dt$ est l'unique
primitive de $h$ sur $\mathbb{R}_{+}^{\ast}$ qui s'annule en $a$; elle est donc de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$, et

$H^{\prime}(x) = h(x) .$

$\square$
**Commentaire du correcteur.** La continuité de $h$ sur l'intervalle $\mathbb{R}_{+}^{\ast}$ tout entier est l'hypothèse
essentielle; sans elle, $H$ serait seulement continue, pas nécessairement $\mathcal{C}^{1}$.

**Question 3**

**Stratégie.** On exprime $G$ comme différence de deux translatées de $H$ (indépendante du choix
de $a$), puis on dérive une composée.
**Rédaction.** Pour $a \in \mathbb{R}_{+}^{\ast}$ fixé, on a $G(x) = \int_{a}^{x+1} h(t)dt - \int_{a}^{x} h(t)dt = H(x + 1) - H(x)$,
expression indépendante de $a$. Comme $H$ est $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$ (question 2) et que $x \mapsto x+1$ est $\mathcal{C}^{1}$ (affine),
$G$ est $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$ par composition et différence, et

$G^{\prime}(x) = H^{\prime}(x + 1) - H^{\prime}(x) = h(x + 1) - h(x) .$

$\square$

**Commentaire du correcteur.** Ce résultat, appliqué à $h(t) = e^{t}/t$, sera repris presque tel quel
à la question 6.1 pour établir la régularité de $G$ de l'exercice.

**Partie principale**

**Question 4**

**Stratégie.** Pour $x > 0$ fixé, on vérifie que l'intégrande, fonction de $t$, est continue sur le segment
$[0,1]$ et que le dénominateur ne s'annule pas.
**Rédaction.** Soit $x > 0$ fixé. Pour $t \in [0,1]$, $x + t \geqslant x > 0$ : le dénominateur ne s'annule
jamais sur $[0,1]$. La fonction $t \mapsto f(t)/(x + t)$ est donc continue sur le segment $[0,1]$ (quotient
de fonctions continues à dénominateur ne s'annulant pas), donc intégrable sur $[0,1]$. Ainsi $F(x) =$
$\int_{0}^{1} f(t)/(x + t)dt$ est bien définie, pour tout $x \in \mathbb{R}_{+}^{\ast}$ :

$F$ est définie sur $\mathbb{R}_{+}^{\ast} .$

$\square$

**Commentaire du correcteur.** Le piège serait d'essayer de justifier la définition en $x = 0$ :
le dénominateur $t$ s'annule alors en $t = 0$, ce qui expliquera précisément la divergence étudiée à la
question 6.2.3. Ne traiter que $x > 0$ ici est donc essentiel, pas restrictif.

**Question 5.1**

**Stratégie.** Calcul direct d'une primitive logarithmique.

**Rédaction.**
$F_{0}(x) = \int_{0}^{1} \frac{dt}{x + t} = \bigl[ln(x + t)\bigr]_{0}^{1} = ln(x + 1) - ln(x).$

$F_{0}(x) = ln\bigl(1 + \frac{1}{x}\bigr) .$

$\square$

$l$ 5 $n$.4 $\bigl($ **C** $\frac{x+1}{x}$ po **o** u **m** $\bigr)$ r $=$ **m** $n =$ **e** $ln$ **n** $(0$ **t** $1$ **a** ( $+$ **i** o **r** ù **e** $1/P$ **d** $x)$ **u** $=$ e **c** s $0$ t **o**) **r** l.a **re** fo **c** r **t** m **eu** e **r** q**.** uÉi cpreirreme $ln$ tt $($ r $x$ a $+$ d' $1$ id$)$ e$-$ nti $l$ fi $n$ e $(x$ r$)$ disroeuctsemforemnteled'ruénsuultnaitqudee llaogqaureitshtimone

$0$

**Question 5.2**

**Stratégie.** On regroupe les deux intégrales sous un même signe intégral et on factorise par $t^{k-1}$.
**Rédaction.** Pour $k \in \mathbb{N}^{\ast}$,

$F_{k}(x) + xF_{k-1}(x) = \int_{0}^{1} \frac{t^{k} + xt^{k-1}}{x + t} dt = \int_{0}^{1} \frac{t^{k-1}(t + x)}{x + t} dt = \int_{0}^{1} t^{k-1} dt.$

$F_{k}(x) + xF_{k-1}(x) = \frac{1}{k} .$

$\square$

**Commentaire du correcteur.** La factorisation $t^{k}+xt^{k-1} = t^{k-1}(t+x)$, qui simplifie exactement
avec le dénominateur $x + t$, est le geste central : c'est elle qui transforme une intégrale a priori
compliquée en l'intégrale élémentaire d'un monôme.

**Question 5.3**

**Stratégie.** On divise la relation de la question 5.2 par $(-x)^{k}$ et on réarrange les deux termes en
$F_{k-1}$, qui se compensent.
**Rédaction.** D'après 5.2, $F_{k}(x) = \frac{1}{k} - xF_{k-1}(x)$. Divisons par $(-x)^{k}$ :

$\frac{F_{k}(x)}{(-x)^{k}} = \frac{1}{k(-x)^{k}} - \frac{xF_{k-1}(x)}{(-x)^{k}}.$

Or $\frac{x}{(-x)^{k}} = \frac{-(-x)}{(-x)^{k}} = \frac{-1}{(-x)^{k-1}}$, donc $-\frac{xF_{k-1}(x)}{(-x)^{k}} = \frac{F_{k-1}(x)}{(-x)^{k-1}}$. Ainsi

$\frac{F_{k}(x)}{(-x)^{k}} - \frac{F_{k-1}(x)}{(-x)^{k-1}} = \frac{1}{k(-x)^{k}} = \frac{1}{k} \cdot \frac{1}{(-1)^{k}x^{k}} = \frac{(-1)^{k}}{k} \bigl(\frac{1}{x}\bigr)^{k}$

(en utilisant $(-1)^{-k} = (-1)^{k}$). Soit

$\frac{F_{k}(x)}{(-x)^{k}} - \frac{F_{k-1}(x)}{(-x)^{k-1}} = \frac{(-1)^{k}}{k} \bigl(\frac{1}{x}\bigr)^{k} .$

$\square$
**Commentaire du correcteur.** Le calcul du signe $\frac{x}{(-x)^{k}} = \frac{-1}{(-x)^{k-1}}$ est le point le plus délicat

de l'exercice : une confusion entre $(-x)^{k}$ et $-x^{k}$ (deux écritures qui coïncident pour $k$ impair mais
diffèrent pour $k$ pair) y conduit droit à une erreur de signe qui se propage jusqu'au polynôme $P_{n}$ de
la question suivante. On vérifie sur le cas $k = 1$ : $F_{1}(x)/(-x) - F_{0}(x) = -1/x$, ce que donne bien la
formule encadrée.

**Question 5.4**

**Stratégie.** On somme la relation télescopique de la question 5.3 pour $k = 1,...,n$, et l'on
reconnaît le polynôme de Taylor de $ln(1 + X)$.
**Rédaction.** Sommons la relation de 5.3 pour $k$ allant de $1$ à $n$ ( $n \geqslant 1$) : la somme est télescopique,

$\sum_{k=1}^{n}\bigl(\frac{F_{k}(x)}{(-x)^{k}} - \frac{F_{k-1}(x)}{(-x)^{k-1}}\bigr) = \frac{F_{n}(x)}{(-x)^{n}} - F_{0}(x) = \sum_{k=1}^{n} \frac{(-1)^{k}}{k} \bigl(\frac{1}{x}\bigr)^{k} .$

En utilisant $F_{0}(x) = ln(1 + 1/x)$ (question 5.1) :

$\frac{F_{n}(x)}{(-x)^{n}} = ln\bigl(1 + \frac{1}{x}\bigr) + \sum_{k=1}^{n} \frac{(-1)^{k}}{k} \bigl(\frac{1}{x}\bigr)^{k} = ln\bigl(1 + \frac{1}{x}\bigr) - \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k} \bigl(\frac{1}{x}\bigr)^{k} .$

En posant $P_{n}(X) = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k}X^{k}$ (avec $P_{0} = 0$), on obtient pour tout $n \in \mathbb{N}$ :

$F_{n}(x) = (-x)^{n} \bigl(ln\bigl(1 + \frac{1}{x}\bigr) - P_{n}\bigl(\frac{1}{x}\bigr)\bigr), P_{n}(X) = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k}X^{k} .$

$\square$

**Commentaire du correcteur.** Le polynôme $P_{n}$ obtenu n'est autre que le polynôme de Taylor
de $ln(1+X)$ en $0$ à l'ordre $n$ : $ln(1+X) = X-\frac{X^{2}}{2}+\frac{X^{3}}{3}-...$. Cette identification n'est pas fortuite; elle
éclaire complètement le rôle du logarithme dans la formule et peut servir de vérification a posteriori
du calcul.

**Question 6.1**

**Stratégie.** Après le changement de variable indiqué, $G$ se réexprime avec une fonction de la
forme étudiée à la question 3 des préliminaires.
**Rédaction.** Posons $u = x + t$ dans $G(x) = \int_{0}^{1} \frac{e^{t}}{x + t} dt$ : pour $x > 0$ fixé, ce changement de

variable affine ( $t = u - x$, $dt = du$) envoie $t = 0$ sur $u = x$ et $t = 1$ sur $u = x + 1$, donc

$x+1$
$G(x) = \int_{x}^{x+1} \frac{e^{u-x}}{u} du = e\int_{x}^{-x} \frac{e^{u}}{u} du.$

La fonction $\varphi : u \mapsto e^{u}/u$ est continue sur $\mathbb{R}_{+}^{\ast}$. D'après la question 3 des préliminaires (appliquée à
$h = \varphi$), $\Phi : x \mapsto \int_{x}^{x+1} \varphi(u)du$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$, avec $\Phi^{\prime}(x) = \varphi(x + 1) - \varphi(x) = \frac{e^{x+1}}{x + 1} - \frac{e^{x}}{x}$.

Comme $G(x) = e^{-x}\Phi(x)$ est un produit de deux fonctions $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$ ( $x \mapsto e^{-x}$ est $\mathcal{C}^{\infty}$),

$G$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast} ,$

avec, par la formule de dérivation d'un produit,

$G^{\prime}(x) = -e^{-x}\Phi(x) + e^{-x}\Phi^{\prime}(x) = -G(x) + \frac{e}{x + 1} - \frac{1}{x}.$

$\square$

**Commentaire du correcteur.** L'astuce consiste à isoler, après le changement de variable, une
fonction $\Phi$ de la forme exacte de la question 3 des préliminaires (avec $h = \varphi$) : sans ce changement
de variable, la borne inférieure $0$ de l'intégrale d'origine (fixe) ne permettrait pas cette identification
directe. L'expression de $G^{\prime}(x)$ obtenue ici sera réutilisée telle quelle à la question 6.2.2.

**Question 6.2.1**

**Stratégie.** Il faut prolonger par continuité l'intégrande de $J$ en $t = 0$ (forme $0/0$), en utilisant
le DL de la question 1.
**Rédaction.** Pour $K$ : la fonction $t \mapsto e^{t}/(1+t)$ est continue sur $\mathbb{R}_{+}$ (le dénominateur $1+t \geqslant 1 > 0$
ne s'annule jamais). Par le théorème fondamental de l'analyse (question 2, adapté à $\mathbb{R}_{+}$), $K$ est de
classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}$, de dérivée $K^{\prime}(x) = \frac{e^{x}}{1 + x}$.

Pour $J$ : posons $\psi(t) = \frac{e^{t} - 1}{t}$ pour $t > 0$. D'après la question 1, $e^{t} - 1 = t + \frac{t^{2}}{2} + o(t^{2})$, donc

$\psi(t) =_{\ast} 1+ \frac{t}{2} +o(t) -_{t\rightarrow}-\rightarrow_{0} 1$. La fonction $\psi$, prolongée par $\psi(0) = 1$, est donc continue en $0$, et continue
sur $\mathbb{R}_{+}$ comme quotient de fonctions continues à dénominateur non nul; elle est donc continue sur
$\mathbb{R}_{+}$ tout entier. Le théorème fondamental de l'analyse donne alors que $J$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}$,
avec $J^{\prime}(x) = \psi(x) = \frac{e^{x} - 1}{x}$ pour $x > 0$ et $J^{\prime}(0) = 1$.

$J$ et $K$ sont de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}, J^{\prime}(x) = \frac{e^{x} - 1}{x} ($ prolongée par $1$ en $0), K^{\prime}(x) = \frac{e^{x}}{1 + x} .$

$\square$

**Commentaire du correcteur.** L'énoncé lui-même signale la difficulté par la formule « lorsque
cela existe » : c'est une invitation explicite à vérifier que l'intégrande de $J$, en apparence singulière
en $t = 0$, se prolonge continûment — précisément le DL demandé à la question préliminaire 1, qui
n'est donc pas un hors-d'œuvre gratuit.

**Question 6.2.2**

**Stratégie.** On dérive $L$ terme à terme en utilisant $G^{\prime}$ (question 6.1), $J^{\prime}$, $K^{\prime}$ (question 6.2.1), et
l'on vérifie que tout se simplifie en $0$.
**Rédaction.** Pour $x > 0$, $L$ est de classe $\mathcal{C}^{1}$ comme combinaison de fonctions $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$ ( $G$, $exp$,
$K$, $J$, $ln$). Calculons :

$L^{\prime}(x) = G^{\prime}(x)e^{x} + G(x)e^{x} - eK^{\prime}(x) + J^{\prime}(x) + \frac{1}{x}.$

D'apr $è_{x}$ s 6.1, $G^{\prime}(x)e^{x} + G(x)e^{x} = e^{x}\bigl(- G(x) + \frac{e}{x+1} - \frac{1}{x}\bigr)+ G(x)e^{x} = \frac{e^{x+1}}{x + 1} - \frac{e^{x}}{x}$ (les deux termes en

$G(x)e$ s'annulent). Donc

$L^{\prime}(x) = \frac{e^{x+1}}{x + 1} - \frac{e^{x}}{x} - e \cdot \frac{e^{x}}{1 + x} + \frac{e^{x} - 1}{x} + \frac{1}{x}.$

Or $e \cdot \frac{e^{x}}{1 + x} = \frac{e^{x+1}}{x + 1}$, qui annule le premier terme. Il reste

$L^{\prime}(x) = -\frac{e^{x}}{x} + \frac{e^{x} - 1}{x} + \frac{1}{x} = \frac{-e^{x} + (e^{x} - 1)}{x} + \frac{1}{x} = \frac{-1}{x} + \frac{1}{x} = 0.$

$L^{\prime}(x) = 0$ pour tout $x > 0 .$

Comme $\mathbb{R}_{+}^{\ast}$ est un intervalle, $L$ est constante sur $\mathbb{R}_{+}^{\ast}$. $\square$

**Commentaire du correcteur.** C'est le nœud de tout l'exercice : les quatre termes exponentiels
( $e^{x+1}/(x + 1)$ apparaissant deux fois avec des signes opposés, $e^{x}/x$ apparaissant deux fois avec des
signes opposés) se compensent exactement. Si le calcul ne tombe pas rigoureusement à $0$, une erreur
de signe s'est glissée en amont (le candidat doit refaire le calcul plutôt que d'admettre une constante
non nulle pour $L^{\prime}$ : la nullité de $L^{\prime}$ n'est pas approximative, elle doit être exacte).

**Question 6.2.3**

**Stratégie.** On exploite la constance de $L$ pour isoler $G(x)e^{x}$, puis on fait tendre $x$ vers $0^{+}$ en
observant que $J$ et $K$, continues en $0$, restent bornées alors que $ln(x)$ diverge.
**Rédaction.** Notons $C$ la valeur constante de $L$ sur $\mathbb{R}_{+}^{\ast}$ (question 6.2.2). Pour tout $x > 0$ :

$G(x)e^{x} = C + eK(x) - J(x) - ln(x).$

D'après la question 6.2.1, $K$ et $J$ sont continues en $0$ (avec $K(0) = J(0) = 0$), donc $eK(x) -$
$J(x) -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0$ : cette combinaison reste bornée au voisinage de $0^{+}$. En revanche, $-ln(x) -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} +\infty$.

Donc
$G(x)e^{x} = -ln(x) + \bigl(C + eK(x) - J(x)\bigr) -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} +\infty,$

et comme $e^{x} \rightarrow 1$,
$lim_{+} G(x) = +\infty .$
$x\rightarrow0$
Ddoenpclpursé,p $C$ on $+$ dé $e$ r $K$ an $($ t $x)$ d$-$ eva $J$ n $($ t $x)C\rightarrow+ eCK$ ( $($ u $x$ n$)$ e$-$ co $J$ n $($ s $x$ t$)$ a,nctee)qutainddoinsnqeu $G$ e $(-x)lne_{x}(x)\sim\rightarrow +-\infty ln($: $x$ l$)$ e, etetrcmoem$-$ me $lne(_{x}x)\sim$ es $1$ t,

$x\rightarrow0^{+}$

$G(x)_{x\rightarrow}\sim_{0^{+}} -ln(x)\Bigl( = ln\frac{1}{x}\Bigr) .$

$\square$

**Commentaire du correcteur.** Deux pièges à éviter : croire qu'il faut calculer explicitement la
constante $C$ (inutile ici, elle est absorbée dans le $o(ln(1/x))$); et confondre limite infinie et équivalent
— la conclusion demande les deux, et l'équivalent doit être justifié en toutes lettres (« le terme
constant est négligeable devant $-lnx$ qui tend vers $+\infty$ ») et non simplement affirmé.

$4$
$-ln(x) + C$ (allure de $G$)

$2$

$\frac{x}{0.5 1 1.5 2 2.5}$
$3$

**Figure 2** – Allure qualitative de $x \mapsto G(x)$ au voisinage de $0^{+}$ : divergence logarithmique vers $+\infty$,
conforme à l'équivalent $G(x) \sim -ln(x)$ établi en 6.2.3 (la constante $C$ de la question 6.2.2 ne modifie
que la position verticale de la courbe, pas son comportement asymptotique).
## Exercice 3

**Question 1**

**Stratégie.** $X$ prend ses valeurs dans $\{1,2,3\}$; il suffit d'élever au carré.
**Rédaction.** Comme $X(\Omega) = \{1,2,3\}$, la variable $X^{2}$ prend ses valeurs dans $\{1^{2},2^{2},3^{2}\}$ :

$X^{2}(\Omega) = \{1,4,9\} .$

$\square$

**Commentaire du correcteur.** Aucune difficulté; il faut simplement énoncer que $X^{2}(\Omega) =$
$\{x^{2} : x \in X(\Omega)\}$, sans oublier qu'ici les trois carrés $1,4,9$ sont bien distincts (ce ne serait pas
automatique si $X$ prenait des valeurs opposées).

**Question 2**

**Stratégie.** Formule de transfert (ou calcul direct par définition de $X^{2}$).

**Rédaction.** Par la formule de transfert,

$3$
$\mathbb{E}(X^{2}) = \sum_{k=1}^{2}k p_{k} = p_{1} + 4p_{2} + 9p_{3}.$

$\mathbb{E}(X^{2}) = p_{1} + 4p_{2} + 9p_{3} .$

$\square$

**Commentaire du correcteur.** Résultat immédiat; il servira, combiné à $p_{1} + p_{2} + p_{3} = 1$, à
éliminer $p_{3}$ dans la question suivante.

**Question 3**

**Stratégie.** On élimine $p_{3} = 1 - p_{1} - p_{2}$ dans $\mathbb{E}(X^{2})$ et dans $\mathbb{E}(X)$, puis on développe $\mathbb{V}(X) =$
$\mathbb{E}(X^{2}) - \mathbb{E}(X)^{2}$.

**Rédaction.** Comme $p_{1} + p_{2} + p_{3} = 1$, $p_{3} = 1 - p_{1} - p_{2}$. Alors

$\mathbb{E}(X^{2}) = p_{1} + 4p_{2} + 9(1 - p_{1} - p_{2}) = 9 - 8p_{1} - 5p_{2},$

$\mathbb{E}(X) = p_{1} + 2p_{2} + 3(1 - p_{1} - p_{2}) = 3 - 2p_{1} - p_{2}.$

Donc
$\mathbb{V}(X) = \mathbb{E}(X^{2}) - \mathbb{E}(X)^{2} = (9 - 8p_{1} - 5p_{2}) - (3 - 2p_{1} - p_{2})^{2}.$

En développant $(3 - 2p_{1} - p_{2})^{2} = 9 + 4p_{1}^{2} + p_{2}^{2} - 12p_{1} - 6p_{2} + 4p_{1}p_{2}$ :

$\mathbb{V}(X) = 9 - 8p_{1} - 5p_{2} - 9 - 4p_{1}^{2} - p_{2}^{2} + 12p_{1} + 6p_{2} - 4p_{1}p_{2}.$

$\mathbb{V}(X) = 4p_{1} + p_{2} - 4p_{1}^{2} - p_{2}^{2} - 4p_{1}p_{2} .$

$\square$

**Commentaire du correcteur.** Le développement du carré $(3 - 2p_{1} - p_{2})^{2}$ est la seule source
d'erreur possible ici (six termes à ne pas perdre); on note dès à présent que l'expression obtenue est
exactement la fonction $f(x,y) = 4x+y-4x^{2}-y^{2}-4xy$ de la question 4, évaluée en $(x,y) = (p_{1},p_{2})$
— vérification immédiate et rassurante pour la suite.

**Question 4.1**

**Stratégie.** $T$ est le triangle de sommets $(0,0),(1,0),(0,1)$ : on le trace.
**Rédaction.** $T = \{(x,y) \in [0,1]^{2} : x + y \leqslant 1\}$ est le triangle plein de sommets $(0,0)$, $(1,0)$ et
$(0,1)$, représenté figure 3. $\square$

$y$

$(0,1)$

$1$

$T$

$x$
$(0,0) 1 (1,0)$

**Figure 3** – Le triangle fermé et borné $T = \{(x,y) \in [0,1]^{2} : x + y \leqslant 1\}$.

**Commentaire du correcteur.** La condition $x + y \leqslant 1$ ampute le carré $[0,1]^{2}$ du triangle
supérieur droit (zone hachurée) : c'est une erreur fréquente que de tracer le carré entier sans retirer
cette zone.

**Question 4.2**

**Stratégie.** $f$ est polynomiale.
**Rédaction.** $f(x,y) = 4x + y - 4x^{2} - y^{2} - 4xy$ est une fonction polynomiale des deux variables
$(x,y)$; toute fonction polynomiale de $\mathbb{R}^{2}$ dans $\mathbb{R}$ est de classe $\mathcal{C}^{\infty}$, donc en particulier

$f$ est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}^{2} .$

$\square$

**Commentaire du correcteur.** Il suffit d'invoquer le caractère polynomial; nul besoin de calculer les dérivées partielles à ce stade (elles serviront à la question 4.4).

**Question 4.3**

**Stratégie.** Théorème des bornes atteintes pour une fonction continue sur un fermé borné.
**Rédaction.** $f$ est continue sur $\mathbb{R}^{2}$ (question 4.2), donc en particulier sur $T$. L'ensemble $T$ est
fermé et borné dans $\mathbb{R}^{2}$, espace vectoriel normé de dimension finie (donné tel quel dans l'énoncé).
Le théorème des bornes atteintes assure alors que $f$, continue sur la partie non vide fermée bornée
$T$, est bornée sur $T$ et y atteint ses bornes :

$f$ possède un maximum global et un minimum global sur $T .$
$\square$

**Commentaire du correcteur.** Le point à vérifier explicitement — et souvent omis — est que
$T$ est bien fermé et borné : $T$ est borné car inclus dans $[0,1]^{2}$, et fermé comme intersection de trois
demi-plans fermés ( $x \geqslant 0$, $y \geqslant 0$, $x + y \leqslant 1$) avec les fermés $x \leqslant 1$, $y \leqslant 1$.

**Question 4.4**

**Stratégie.** Dérivées partielles directes.
**Rédaction.** $\frac{\partial f}{\partial x}(x,y) = 4 - 8x - 4y$ et $\frac{\partial f}{\partial y}(x,y) = 1 - 4x - 2y$. Donc

$\nabla f(x,y) = \bigl(41 -- 84xx -- 42yy\bigr) .$

$\square$

**Commentaire du correcteur.** Calcul mécanique; l'erreur la plus fréquente porte sur le terme
croisé $-4xy$, qui contribue $-4y$ à $\partial_{x}f$ et $-4x$ à $\partial_{y}f$ (et non $-4x$ aux deux, erreur de symétrisation
classique).

**Question 4.5**

**Stratégie.** On résout $\nabla f = 0$ sur $\mathbb{R}^{2}$ tout entier et on montre que le système n'a pas de solution.

**Rédaction.** Un point critique $(x,y)$ vérifie

$\Bigl\{4 - 8x - 4y = 0 \Leftarrow\Rightarrow \Bigl\{8x + 4y = 4 .$

$1 - 4x - 2y = 0 4x + 2y = 1$

La première équation est exactement le double de la seconde ( $8x + 4y = 2(4x + 2y)$), donc si la
seconde est satisfaite ( $4x+2y = 1$), la première impose $2\cdot1 = 4$, c'est-à-dire $2 = 4$ : c'est impossible.
Le système n'a donc aucune solution dans $\mathbb{R}^{2}$, donc a fortiori aucune dans l'intérieur de $T$ :

$f$ n'a pas de point critique dans $\mathring{T} ($ ni ailleurs dans $\mathbb{R}^{2}) .$

$\square$

**Commentaire du correcteur.** Ce résultat est le point de bascule de l'exercice : la question
4.3 garantit l'existence d'un maximum et d'un minimum globaux sur $T$ ; la question 4.5 élimine tout
point critique intérieur comme candidat. Une fonction $\mathcal{C}^{1}$ sur un ouvert ne peut avoir d'extremum
local en un point intérieur que si ce point est critique (condition nécessaire du premier ordre) :
les extrema de $f$ sur $T$ sont donc forcément atteints sur le bord $\partial T$, ce qui oriente toute la suite
(questions 4.6 et 4.7).

**Question 4.6**

**Stratégie.** Étude classique d'une fonction du second degré.
**Rédaction.** $g(x) = x(1 - x) = x - x^{2}$ est dérivable sur $\mathbb{R}$, de dérivée $g^{\prime}(x) = 1 - 2x$, qui
s'annule en $x = 1/2$, positive avant, négative après. Donc $g$ est strictement croissante sur $[0,1/2]$ et
strictement décroissante sur $[1/2,1]$, avec $g(0) = 0$, $g(1/2) = 1/4$, $g(1) = 0$.

$\frac{x 0 1/2 1}{g^{\prime}(x) + 0 -}$

$g(x) 0 \nearrow \frac{1}{4} \searrow 0$

$\square$

$g(x)$
$(1/2, 1/4)$
$0.25$

$\frac{x}{0.5 1}$

**Figure 4** – Représentation graphique de $g : x \mapsto x(1 - x)$ sur $[0,1]$ : parabole concave, maximum
$1/4$ en $x = 1/2$, valeurs nulles aux extrémités.

**Commentaire du correcteur.** Cette fonction $g$, en apparence un exercice isolé, va réapparaître
littéralement sur les trois arêtes du triangle $T$ à la question 4.7 : c'est elle qui gouverne tout le
comportement de $f$ sur le bord.

**Question 4.7**

**Stratégie.** D'après 4.3 et 4.5, les extrema de $f$ sur $T$ sont atteints sur le bord $\partial T$, réunion de
trois segments; on restreint $f$ à chacun et l'on retombe à chaque fois sur (un multiple de) $g$.
**Rédaction.** Le bord de $T$ se décompose en trois arêtes.
Arête $x = 0$, $y \in [0,1]$ : $f(0,y) = y - y^{2} = g(y)$.
Arête $y = 0$, $x \in [0,1]$ : $f(x,0) = 4x - 4x^{2} = 4g(x)$.

Arête $x + y = 1$, $x \in [0,1]$ (donc $y = 1 - x$) :

$f(x,1 - x) = 4x + (1 - x) - 4x^{2} - (1 - x)^{2} - 4x(1 - x).$

En développant $(1 - x)^{2} = 1 - 2x + x^{2}$ et $4x(1 - x) = 4x - 4x^{2}$ :

$f(x,1 - x) = 4x + 1 - x - 4x^{2} - 1 + 2x - x^{2} - 4x + 4x^{2} = x - x^{2} = g(x).$

Ainsi, sur les trois arêtes, $f$ coïncide avec $g$ ou $4g$, fonctions étudiées à la question 4.6, à valeurs
dans $[0,1/4]$ et $[0,1]$ respectivement (car $g(t) = t(1-t) \geqslant 0$ pour $t \in [0,1]$, produit de deux facteurs
positifs, et $g \leqslant 1/4$). Les extrema sur chaque arête sont donc :
— arête $x = 0$ : maximum $\frac{1}{4}$ en $(0, \frac{1}{2})$, minimum $0$ en $(0,0)$ et $(0,1)$;

— arête $y = 0$ : maximum $1$ en $(\frac{1}{2},0)$, minimum $0$ en $(0,0)$ et $(1,0)$;
— arête $x + y = 1$ : maximum $\frac{1}{4}$ en $(\frac{1}{2}, \frac{1}{2})$, minimum $0$ en $(0,1)$ et $(1,0)$.

En comparant les trois maxima ( $1/4$, $1$, $1/4$) et les trois minima (tous $0$), et sachant par 4.3 et 4.5
que les extrema globaux de $f$ sur $T$ sont nécessairement sur le bord :

$m_{T}axf = 1$ atteint en $\bigl(\frac{1}{2},0\bigr), m_{T}inf = 0$ atteint en $(0,0), (1,0), (0,1) .$

$\square$

**Commentaire du correcteur.** Il faut examiner les trois arêtes sans en oublier une : se limiter
à $x = 0$ et $y = 0$ (en négligeant $x + y = 1$) conduirait à ne pas vérifier le comportement de $f$ sur la
troisième — qui, ici, confirme heureusement le même minimum, mais ce n'est pas garanti en général
et doit être établi, non supposé.

**Question 5**

**Stratégie.** On revient à l'identification $\mathbb{V}(X) = f(p_{1},p_{2})$ (question 3) et aux contraintes
$(p_{1},p_{2}) \in T$, $p_{3} = 1 - p_{1} - p_{2}$.
$p +$ **R** $p$ **éd** $+$ **ac** $p$ **tio** $=$ **n** $1$**.** éLqauiqvualeesnttioenxa3ctaemmeonnttàré $(p\mathbb{V}(,Xp \right) \in=Tf$ ( $($ a $pv_{1}$ e$,$ c $p_{2}p)$, $=$ et $1$ le$-$ s $p$ co$-$ nt $p$ rainautetsom $p_{1}$ a$,$ t $p$ i $q_{2}$ u$,$ e $pm_{3}$ e $\in$ nt $[$ d $0,$ a $1$ n$]$ s,

$1 2 3 1 2 3 1 2$
$[0,1]$ dès que $(p_{1},p_{2}) \in T$). D'après la question 4.7 :
— $\mathbb{V}(X)$ est **maximale**, égale à $1$, pour $(p_{1},p_{2}) = (\frac{1}{2},0)$, soit

$(p_{1},p_{2},p_{3}) = \bigl(\frac{1}{2}, 0, \frac{1}{2}\bigr), \mathbb{V}(X)_{max} = 1 ;$

— $\mathbb{V}(X)$ est **minimale**, égale à $0$, pour $(p_{1},p_{2}) \in \{(0,0),(1,0),(0,1)\}$, soit

$(p_{1},p_{2},p_{3}) \in \{(0,0,1), (1,0,0), (0,1,0)\}, \mathbb{V}(X)_{min} = 0 .$

$\square$

**Commentaire du correcteur.** Le passage de $(p_{1},p_{2})$ à $(p_{1},p_{2},p_{3})$ demande de recalculer $p_{3} =$
$1 - p_{1} - p_{2}$ à chaque solution — une étape simple mais indispensable pour répondre complètement
« en termes de $p_{1},p_{2},p_{3}$ », et qu'une lecture pressée pourrait omettre.

**Question 6**

**Stratégie.** Interpréter probabilistiquement une variance nulle.
**Rédaction.** Dans les trois cas de variance minimale, l'une des probabilités $p_{k}$ vaut $1$ et les deux
autres valent $0$ : $X$ est donc presque sûrement égale à une constante ( $X \equiv 1$ si $p_{1} = 1$, $X \equiv 2$ si
$p_{2} = 1$, $X \equiv 3$ si $p_{3} = 1$). Ceci est cohérent avec le résultat général : $\mathbb{V}(X) = 0$ si et seulement si $X$
est presque sûrement constante (égale à $\mathbb{E}(X)$). Ainsi

$\mathbb{V}(X)$ est minimale (nulle) si et seulement si $X$ est presque sûrement constante $.$

$\square$

**Commentaire du correcteur.** C'est la traduction probabiliste attendue du résultat algébrique :
une variable de variance nulle ne fluctue pas — elle prend une seule valeur avec probabilité $1$. Le sujet
boucle ainsi élégamment sur son point de départ : les trois valeurs $p_{k} = 1$ obtenues sont exactement
les trois sommets du triangle $T$, ceux-là mêmes où le minimum de $f$ a été localisé en 4.7.
