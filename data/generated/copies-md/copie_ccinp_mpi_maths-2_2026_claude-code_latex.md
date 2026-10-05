# Copie — Mathématiques 2

Concours commun CCINP, session 2026 — épreuve spécifique, filière MPI
Matrices $aJ + bI$, matrices circulantes, polynômes de Laguerre

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel de
la filière MPI : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du correcteur »
signalent les pièges intrinsèques de chaque question (hypothèses à vérifier, cas dégénérés, erreurs de
calcul classiques) ; ils n'attribuent aucune statistique ni aucune remarque à un jury.

**Thème et fil directeur.** Le sujet est composé de deux exercices et d'un problème indépendants,
dont le fil commun est la diagonalisation au service du calcul. L'exercice 1 réduit la matrice $A =$
$aJ + bI$ d'ordre 3 en réduisant d'abord $J$, matrice de rang un, puis en déduit polynôme minimal
et puissances de $A$ par deux voies : division euclidienne et formule du binôme. L'exercice 2 fait le
même geste en dimension $n$ sur la matrice de permutation circulaire $J$ : toute matrice circulante
s'écrit $P(J)$, se diagonalise dans $\mathbb{C}$ sur les racines $n$-ièmes de l'unité, et le caractère réel du produit
$P(\omega_{1})\cdot\cdot\cdot P(\omega_{n-1})$ en découle. Le problème construit un produit scalaire intégral de poids $e^{-t}$ sur
$[0,+\infty[$ et en exhibe une base orthonormée explicite de $\mathbb{R}_{n}[X]$ : les polynômes de Laguerre, obtenus
par formule de Rodrigues ; il se clôt sur un cas d'égalité dans l'inégalité de Bessel.

**Carte de lecture du sujet.** Aucun barème n'est publié ; la carte ci-dessous ne décrit que la
structure logique de l'énoncé, afin d'organiser la copie et de ne jamais employer un résultat avant de
l'avoir établi.
• **Exercice 1 (Q1–Q4).** Chaîne stricte : Q1 (réduction de $J$) commande Q2, qui commande
Q3, qui commande Q4.a. La Q4.b est indépendante des trois premières (elle ne repose que sur
$J^{2} = 3J$) et fournit un contrôle croisé du résultat de Q4.a : les deux expressions doivent coïncider,
et c'est la meilleure vérification disponible.
• **Exercice 2 (Q5–Q9).** Q5 est un exemple numérique autonome. Le cœur est Q6–Q8 : polynôme
caractéristique, identification $A = P(J)$, diagonalisation. La Q9 est la conclusion ; elle demande
de repérer que les $\omega_{k}$, $1 \leq k \leq n - 1$, se regroupent par paires conjuguées.
• **Problème (Q10–Q20).** Q10 est une question de cours (projection orthogonale et inégalité de
Bessel) réutilisée telle quelle en Q18 et Q19. Q11–Q13 installent le cadre (intégrabilité, produit
scalaire, sous-espace $F$). La question pivot est **Q15** : la chaîne de $n$ intégrations par parties qu'elle
établit donne d'un seul coup Q16 (orthogonalité), Q17 (normalisation), donc Q18, Q19 et Q20.
Une erreur de signe ou un terme de bord oublié en Q15 se propage à cinq questions.

**Deux imprécisions de l'énoncé, signalées comme le N.B. y invite**, et traitées explicitement
$(n) -t$
en Q15 et Q20 : le crochet $\langle g \vert hn \rangle$ de la Q15 doit se lire sans le poids $e$ pour que la relation
demandée ait un sens, et le « pour tout $\alpha \in \mathbb{R}$ » de la Q20 doit se lire « pour tout $\alpha > -\frac{1}{2}$ »,
condition posée deux lignes plus haut et effectivement nécessaire.

## Exercice 1

Dans tout l'exercice, $a /= 0$, $I = I_{3}$, et l'on note $\lambda = 3a + b$. On observe d'emblée la relation qui
structure l'exercice :
$\left(a + b a a \right)$
$A = \left( a a + b a \right) = aJ + bI.$
$a a a + b$

**Question 1**

**Stratégie.** L'énoncé interdit le déterminant : on réduit donc $J$ par les dimensions. Le rang se lit
sur les colonnes, le noyau s'en déduit par le théorème du rang, et le vecteur $u = t(1,1,1)$ fournit la
valeur propre restante. La somme des dimensions des sous-espaces propres vaut alors $3$, ce qui est
le critère de diagonalisabilité.
**Rédaction.** Les trois colonnes de $J$ sont égales au vecteur non nul $u = t(1,1,1)$, donc $ImJ =$
$Vect(u)$ et
$.$
$\frac{rg(J) = 1}{1 = 2 : 0 e}$

Par le théorème du rang, $dimkerJ = 3 -$ st valeur propre de $J$ et $E_{0}(J) = kerJ =$
$\{^{t}(x,y,z) \in \mathbb{R}^{3} : x + y + z = 0\}$ est un plan.

Par ailleurs $Ju = 3u$ avec $u /= 0$, donc $3$ est valeur propre et $Vect(u) \subset E_{3}(J)$. Les sous-espaces
propres associés à des valeurs propres distinctes étant en somme directe,

$dimE_{0}(J) + dimE_{3}(J) \geq 2 + 1 = 3 = dim\mathbb{R}^{3},$

donc cette somme vaut exactement $3$ et $\mathbb{R}^{3} = E_{0}(J) \oplus E_{3}(J)$ : la matrice $J$ est diagonalisable, de
spectre $\{0,3\}$ avec $dimE_{0}(J) = 2$ et $dimE_{3}(J) = 1$. Ainsi

$J$ est semblable à $D = diag(0,0,3).$

$\square$

$u = t(1,1,1)$
$Ju = 3u$

$t(0,1,-1)$

$kerJ : x + y + z = 0 t(1,-1,0)$

$Jx = 0$

Figure 1: Décomposition $\mathbb{R}^{3} = kerJ \oplus Vect(u)$ : $J$ écrase le plan d'équation $x + y + z = 0$ sur $0$ et
dilate la droite $\mathbb{R}u$ d'un facteur $3$. La même décomposition diagonalise $A = aJ +bI$ (valeurs propres
$b$ et $3a + b$).

**Commentaire du correcteur.** Deux pièges. D'abord la consigne « sans calculer de
déterminant » : elle interdit de passer par $\chi_{J}$ et impose l'argument dimensionnel ci-dessus ;
annoncer $rg J = 1$ sans en déduire $dimkerJ = 2$ ne diagonalise rien. Ensuite la conclusion : exhiber
deux valeurs propres ne suffit pas, c'est l'égalité $dimE_{0} +dimE_{3} = 3$ qui donne la diagonalisabilité.
On peut aussi invoquer le théorème spectral ( $J$ est symétrique réelle), mais il faut alors quand
même calculer les sous-espaces propres pour préciser $D$.

**Question 2**

**Stratégie.** $A$ est un polynôme de degré $1$ en $J$ : toute matrice de passage qui diagonalise $J$
diagonalise $A$, et les valeurs propres se transportent par $x \mapsto ax + b$.

**Rédaction.** On vérifie sur les coefficients que $A = aJ + bI$ (les termes diagonaux valent $a + b$,
les autres $a$). D'après la Q1, il existe $Q \in GL_{3}(\mathbb{R})$ telle que $Q^{-1}JQ = D = diag(0,0,3)$. Alors

$Q^{-1}AQ = Q^{-1}(aJ + bI)Q = aD + bI = diag(b, b, 3a + b),$

d'où
$\frac{A est semblable à diag(b, b, 3a + b) = diag(b, b, \lambda).}{= \{b,\lambda\}, avec E (A) = kerJ de dimension 2 et E (A)}$

En particulier $Sp(A) b \lambda = \mathbb{R}u$ de dimension $1$ ;
comme $a /= 0$, $b /= \lambda$ : ces deux valeurs propres sont bien distinctes. $\square$

**Commentaire du correcteur.** L'hypothèse $a /= 0$ n'est pas décorative : si $a$ était nul, $A = bI$
serait déjà diagonale avec une seule valeur propre, et toute la suite de l'exercice (Q3 notamment)
tomberait. Il faut donc dire où l'on s'en sert. Erreur classique : écrire $A = aJ + bI$ puis « donc
$A$ a les mêmes valeurs propres que $J$ » ; ce sont les vecteurs propres qui sont communs, les valeurs
propres subissent la transformation affine $x \mapsto ax + b$.

**Question 3**

**Stratégie.** Deux faits de cours suffisent, sans aucun calcul : les racines du polynôme minimal sont
exactement les valeurs propres, et une matrice est diagonalisable si et seulement si son polynôme
minimal est simplement scindé.
**Rédaction.** D'après la Q2, $A$ est diagonalisable et $Sp(A) = \{b,\lambda\}$ avec $b /= \lambda$ (car $a /= 0$).
• Les racines de $\pi_{A}$ sont exactement les valeurs propres de $A$ : $b$ et $\lambda$ sont donc racines de $\pi_{A}$, et
comme elles sont distinctes, $(X - b)(X - \lambda)$ divise $\pi_{A}$.
• $A$ étant diagonalisable, $\pi_{A}$ est simplement scindé ; ses racines étant $b$ et $\lambda$, $\pi_{A}$ divise $(X-b)(X-\lambda)$.

Les deux polynômes sont unitaires et se divisent mutuellement, donc

$\pi_{A} = (X - b)\bigl(X - (3a + b)\bigr) = (X - b)(X - 3a - b).$

$\square$

**Commentaire du correcteur.** La question dit « sans calculs » : toute vérification du type «
on calcule $(A - bI)(A - \lambda I)$ et l'on trouve $0$ » est hors sujet — et de toute façon incomplète, car
il resterait à écarter un polynôme minimal de degré $1$. L'argument attendu tient en deux lignes, à
condition d'utiliser les deux caractérisations : les racines de $\pi_{A}$ (qui donne la divisibilité dans un
sens) et le caractère simplement scindé (qui la donne dans l'autre).

**Question 4**

**a) Par division euclidienne. Stratégie.** $\pi_{A}$ annule $A$ : dans $X^{n} = Q\pi_{A} + R$ avec $deg R \leq 1$,
le quotient disparaît en $X = A$ et $A^{n} = R(A)$. Les coefficients de $R$ s'obtiennent en évaluant en les
deux racines $b$ et $\lambda$, distinctes.
**Rédaction.** Soit $n \in \mathbb{N}$. La division euclidienne de $X^{n}$ par $\pi_{A}$, de degré $2$, s'écrit $X^{n} =$
$Q(X)\pi_{A}(X) + \alpha X + \beta$ avec $(\alpha,\beta) \in \mathbb{R}^{2}$. En évaluant en les racines $b$ et $\lambda = 3a + b$ de $\pi_{A}$ :

$\Bigl\{ n$
$b = \alpha b + \beta n n$
$n =\Rightarrow \lambda - b = \alpha(\lambda - b) = 3a\alpha,$
$\lambda = \alpha\lambda + \beta$

et $3a /= 0$, d'où $\alpha = \frac{\lambda^{n} - b^{n}}{3a}$ puis $\beta = b^{n} - \alpha b$. Comme $\pi_{A}(A) = 0$, il vient $A^{n} = \alpha A + \beta I$, soit

$\forall n \in \mathbb{N}, A = \frac{\lambda^{n} - b^{n}}{3a} A + b - b \frac{\lambda^{n} - b^{n}}{3a} I = \frac{\lambda^{n} - b^{n}}{3a} (A - bI) + b I, \lambda = 3a + b.$
$n \Bigl( n \Bigr) n$

Contrôles : pour $n = 0$ on trouve $A^{0} = I$, pour $n = 1$, $\alpha = 1$ et $\beta = 0$ donc $A^{1} = A$ (pour $n \leq 1$ le
« quotient » est nul et le reste est $X^{n}$ lui-même : la formule reste valide). $\square$

**b) Par le binôme, après calcul de** $J^{k}$**. Stratégie.** $J$ est de rang $1$ et $J^{2} = 3J$ : ses puissances
sont toutes proportionnelles à $J$. Comme $aJ$ et $bI$ commutent, la formule du binôme s'applique et
la somme obtenue se resomme en un binôme complet.
**Rédaction.** Pour tous $i,j$, $(J^{2})_{i,j} = \sum_{k=1}^{3} J_{i,k}J_{k,j} = 3$, donc $J^{2} = 3J$. Par récurrence
immédiate, si $J^{k} = 3^{k-1}J$ pour un $k \geq 1$, alors $J^{k+1} = 3^{k-1}J^{2} = 3^{k}J$ ; ainsi

$\forall k \geq 1, J^{k} = 3^{k-1}J.$

Les matrices $aJ$ et $bI$ commutent, donc la formule du binôme de Newton s'applique :

$A = (aJ + bI) = \sum_{k=0}^{n} a b J = b I + \sum_{k=1}^{n} a b 3 J.$
$n n \bigl(n\bigr) k n_{-k} k n \bigl(n\bigr) k n_{-k} k_{-1}$
$k k$

Or $\sum_{k=1}^{n} (3a) b = (3a + b) - b = \lambda - b$ , donc $\sum_{k=1}^{n} \bigl(_{k}\bigr)a^{k}b^{n-k}3^{k-1} = \frac{\lambda^{n}-b^{n}}{3}$ et
$\bigl(n\bigr) k n_{-k} n n n n n$
$k$

$\forall n \in \mathbb{N}, A^{n} = b^{n} I + \frac{\lambda^{n} - b^{n}}{3} J, \lambda = 3a + b.$

Les deux méthodes concordent : $A - bI = aJ$, donc $\frac{\lambda^{n}-b^{n}}{3a}(A - bI) + b^{n}I = \frac{\lambda^{n}-b^{n}}{3}J + b^{n}I$. $\square$

**Commentaire du correcteur.** Trois points de vigilance. (i) En a), l'évaluation d'une identité
polynomiale en les racines est licite **avant** de substituer la matrice ; on ne substitue $A$ qu'à la fin, en
invoquant $\pi_{A}(A) = 0$. (ii) En b), la formule du binôme exige la commutation — elle est évidente ici
puisque $bI$ est scalaire, mais elle doit être écrite. (iii) La somme $\sum_{k\geq1}$ commence à $k = 1$ parce que
$J^{0} = I /= 3^{-1}J$ : sortir le terme $k = 0$ avant de resommer est l'étape où l'on perd le plus souvent un
facteur $3$. La concordance des deux réponses est un contrôle gratuit : il faut la faire.
## Exercice 2

Dans tout l'exercice, $n \geq 1$, $P = a_{0} + a_{1}X + \cdot\cdot\cdot + a_{n-1}X^{n-1} \in \mathbb{R}[X]$ et $\omega_{k} = e^{2ik\pi/n}$ pour
$k \in \{0,...,n - 1\}$. On note $\omega = \omega_{1}$, de sorte que $\omega_{k} = \omega^{k}$. La matrice $J$ de la Q6 n'a de sens
graphique que pour $n \geq 2$ ; pour $n = 1$ le produit $(\ast)$ est vide, donc égal à $1$, et le résultat est trivial.

**Question 5**

**Stratégie.** $1+j+j^{2}$ se calcule par factorisation de $j^{3}-1$. Pour l'exemple, on choisit $P = 1+2X+3X^{2}$
et l'on exploite que $P$ est à coefficients réels et que $j^{2} = \bar{\jmath}$: le produit est alors un module au carré,
donc réel.
**Rédaction.** On a $j = e^{2i\pi/3} /= 1$ et $j^{3} = 1$, donc $(j - 1)(1 + j + j^{2}) = j^{3} - 1 = 0$, d'où

$1 + j + j^{2} = 0.$

Prenons $P = 1 + 2X + 3X^{2}$ (degré $2$, coefficients réels tous non nuls et deux à deux distincts).
Ici $n = 3$, $\omega_{1} = j$ et $\omega_{2} = j^{2}$. En utilisant $j^{2} = -1 - j$ :

$P(j) = 1 + 2j + 3j^{2} = 1 + 2j + 3(-1 - j) = -2 - j.$

Comme $P$ est à coefficients réels et $j^{2} = \bar{\jmath,}$ on a $P(j^{2}) = P(\bar{\jmath)} = P(j) = -2 - \bar{\jmath.}$ Donc

$2 \sqrt{3} 2$
$P(\omega_{1})P(\omega_{2}) = P(j)P(j) = \vert-2 - j\vert = \vert-2 + \frac{1}{2} - i 2 \vert = \frac{9}{4} + \frac{3}{4} = 3.$

$P(\omega_{1})P(\omega_{2}) = 3 \in \mathbb{R}$

ce qui vérifie $(\ast)$ sur cet exemple. $\square$

**Commentaire du correcteur.** L'énoncé impose « tous non nuls et tous différents » pour
interdire les exemples dégénérés ( $P = X^{2}$, $P = 1 + X + X^{2}$ qui s'annule en $j$...) : il faut respecter
la contrainte, sinon l'exemple ne teste rien. Le calcul se mène sans jamais séparer partie réelle et
partie imaginaire si l'on pense à réduire par $j^{2} = -1-j$ ; on peut aussi conclure en remarquant que
$\omega_{2} = \omega_{1}$ — c'est exactement l'idée qui servira en Q9. Vérification indépendante possible : la matrice
$\Bigl(1_{3} 2_{1} 3_{2}\Bigr)$
circulante associée, $2 3 1$ , a pour déterminant $18 = P(1) \times 3$, conforme à ce que donneront les
Q7–Q9.

**Question 6**

**Stratégie.** Plutôt que de développer le déterminant $det(XI_{n} - J)$, on exhibe $n$ vecteurs propres
: pour chaque racine $n$-ième de l'unité $\omega$, le vecteur $v_{\omega} = t(1,\omega,...,\omega^{n-1})$ convient. Les $n$ racines
étant distinctes, on obtient $n$ valeurs propres distinctes, ce qui détermine $\chi_{J}$, unitaire de degré $n$.
**Rédaction.** La matrice $J$ vérifie $J_{i,j} = 1$ si $j \equiv i + 1 [n]$ et $J_{i,j} = 0$ sinon ; autrement dit, pour
$x =^{t}(x_{1},...,x_{n})$,
$(Jx)_{i} = x_{i+1} (1 \leq i \leq n - 1), (Jx)_{n} = x_{1}.$
Soit $\mu \in \mathbb{C}$ tel que $\mu^{n} = 1$ et $v_{\mu} = t(1,\mu,\mu^{2},...,\mu^{n-1}) /= 0$. Pour $1 \leq i \leq n - 1$, $(Jv_{\mu})_{i} = \mu^{i} =$
$\mu \cdot \mu^{i-1} = \mu(v_{\mu})_{i}$, et $(Jv_{\mu})_{n} = (v_{\mu})_{1} = 1 = \mu^{n} = \mu \cdot \mu^{n-1} = \mu(v_{\mu})_{n}$. Donc

$J v_{\mu} = \mu v_{\mu}.$

Les $n$ nombres $\omega_{0},...,\omega_{n-1}$ sont deux à deux distincts et sont racines $n$-ièmes de l'unité : ce sont
donc $n$ valeurs propres distinctes de $J$. Chacune est racine de $\chi_{J}$, donc $\prod_{k=0}^{n-1}(X-\omega_{k})$ divise $\chi_{J}$. Ces
deux polynômes étant unitaires de degré $n$, ils sont égaux ; et comme $X^{n} - 1$ est unitaire de degré
$n$ et admet exactement les $\omega_{k}$ pour racines (toutes simples), $\prod_{k=0}^{n-1}(X - \omega_{k}) = X^{n} - 1$. Finalement

$\chi_{J} = X^{n} - 1.$

$\square$

**Commentaire du correcteur.** La voie par le déterminant est parfaitement recevable : en
développant $det(XI_{n}-J)$ selon la première colonne, on obtient $X \cdot X^{n-1}+(-1)^{n+1}(-1)\cdot(-1)^{n-1} =$
$X^{n} - 1$ — mais c'est là que se perdent les signes, car le second mineur est triangulaire inférieur
de diagonale $-1$. La voie par les vecteurs propres évite tout signe et prépare directement la Q8.
Attention à la convention : le programme pose $\chi_{J} = det(XI_{n} - J)$, unitaire ; avec la convention
$det(J - XI_{n})$ on trouverait $(-1)^{n}(X^{n} - 1)$, ce qui contredirait l'énoncé.

**Question 7**

**Stratégie.** Il suffit de savoir où $J$ place ses $1$ : $J$ décale les indices d'un cran, donc $J^{m}$ les décale de
$m$ crans modulo $n$. La combinaiso $\sum^{m}$ n $a_{m}J^{m}$ reconstitue alors ligne par ligne le tableau de l'énoncé.

**Rédaction.** De $(Jx)_{i} = x_{i+1} [_{n]}$ on tire par récurrence $(J^{m}x)_{i} = x_{i+m} [_{n]}$, c'est-à-dire

$(J^{m})_{i,j} = 1 \Leftarrow\Rightarrow j \equiv i + m [n], (J^{m})_{i,j} = 0$ sinon$,$

pour $0 \leq m \leq n - 1$ (et $J^{0} = I_{n}$, cas $m = 0$). Par linéarité, la matrice $P(J) = \sum_{m=0}^{n-1} a_{m}J^{m}$ a pour
coefficient général
$\bigl(P(J)\bigr)_{i,j} = a_{(j-i)} m_{od} n.$

C'est exactement la loi de formation décrite par l'énoncé : première ligne $a_{0},a_{1},...,a_{n-1}$ (cas $i = 1$),
puis décalage d'une case vers la droite à chaque ligne suivante. Donc

$A = P(J).$

$\square$

**Commentaire du correcteur.** La vérification doit porter sur au moins deux lignes, dont la
dernière : pour $i = n$, $(P(J))_{n,j} = a_{j} m_{od} n$ vaut $a_{1},...,a_{n-1}$ puis $a_{0}$ en dernière colonne, ce qui est
bien la ligne $a_{1} a_{2} ... a_{n-1} a_{0}$ de l'énoncé. Piège de notation : $P$ étant de degré $n - 1$, la somme
s'arrête à $m = n-1$ ; on n'a donc jamais besoin de $J^{n} = I_{n}$ ici, mais il est bon de noter que $J^{n} = I_{n}$
(c'est la matrice d'une permutation circulaire d'ordre $n$).

**Question 8**

**Stratégie.** Q6 a fourni $n$ valeurs propres distinctes pour $J$ : dans $\mathcal{M}_{n}(\mathbb{C})$, cela suffit à la
diagonalisabilité. Et si $J$ se diagonalise, tout polynôme en $J$ se diagonalise dans la même base, avec
les valeurs propres transformées par ce polynôme.
**Rédaction.** D'après la Q6, $\chi_{J} = X^{n} - 1$ est scindé à racines simples dans $\mathbb{C}$ : $J$ possède $n$
valeurs propres distinctes dans $\mathbb{C}$, donc est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$ et

$\mathbb{C} n^{-1}$
$\frac{J est semblable dans \mathcal{M}_{n}( ) à \Delta = diag(\omega_{0},\omega_{1},...,\omega_{n-1}) = diag(1,\omega,...,\omega ).}{-1}$

Soit $Q \in GL_{n}(\mathbb{C})$ telle que $Q JQ = \Delta$ (par exemple la matrice des colonnes $v_{\omega_{k}}$ de la Q6). Pour
tout polynôme $S$, $Q^{-1}S(J)Q = S(Q^{-1}JQ) = S(\Delta)$, et $S(\Delta) = diag\bigl(S(\omega_{0}),...,S(\omega_{n-1})\bigr)$ puisque
$\Delta$ est diagonale. Avec $S = P$ et $A = P(J)$ (Q7) :

$Q^{-1}AQ = diag\bigl(P(\omega_{0}),P(\omega_{1}),...,P(\omega_{n-1})\bigr),$

donc $A$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$, de valeurs propres les $P(\omega_{k})$. $\square$

**Commentaire du correcteur.** Deux précautions. D'abord la diagonalisation de $J$ est
demandée **dans** $\mathbb{C}$ : sur $\mathbb{R}$, $X^{n} - 1$ n'est pas scindé dès que $n \geq 3$, et $J$ n'y est pas diagonalisable.
Ensuite, les $P(\omega_{k})$ ne sont pas nécessairement distincts : $A$ est diagonalisable sans que son spectre
ait $n$ éléments, et il ne faut donc surtout pas « conclure » que $A$ a $n$ valeurs propres distinctes. La
matrice de passage est la même pour $J$ et pour $A$ : c'est le point de fond, et il repose sur $A = P(J)$.

**Question 9**

**Stratégie.** La Q8 donne $detA = \prod_{k=0}^{n-1} P(\omega_{k}) = P(1) \cdot Z$ où $Z$ est le produit cherché, et $detA \in \mathbb{R}$
car $A$ est réelle : cela conclut dès que $P(1) /= 0$. Pour lever cette restriction, on montre directement
que $Z$ est son propre conjugué, en appariant $\omega_{k}$ et $\omega_{n-k}$.
**Rédaction.** Posons $Z = \prod_{k=1}^{n-1} P(\omega_{k})$.

**(i) Ce que donne la Q8.** Deux matrices semblables ont même déterminant, donc

$detA = \prod_{k=0}^{n-1}P(\omega_{k}) = P(\omega_{0})Z = P(1)Z, P(1) = \sum_{i=0}^{n-1}a_{i} \in \mathbb{R}.$

Or $A \in \mathcal{M}_{n}(\mathbb{R})$, donc $detA \in \mathbb{R}$. Si $P(1) /= 0$, on en déduit $Z = \frac{detA}{P(1)} \in \mathbb{R}$.

i) Argument valable sans hypothèse sur $P(1)$. Le polynôme $P$ est à coefficients réels, donc
$\frac{(i}{P(z)} -_{2ik\pi/n} 2_{i(n-k)\pi/n}$
$= P(\bar{z})$ pour tout $z \in \mathbb{C}$. De plus, pour $1 \leq k \leq n - 1$, $\omega_{k} = e = e = \omega_{n-k}$, et
l'application $k \mapsto n - k$ est une involution, donc une bijection, de $\{1,...,n - 1\}$ sur lui-même. Par
conséquent
$Z = \prod_{k=1}^{n-1}P(\omega_{k}) = \prod_{k=1}^{n-1}P(\omega_{k}) = \prod_{k=1}^{n-1}P(\omega_{n-k}) = \prod_{k^{\prime}=1}^{n-1}P(\omega_{k}\prime) = Z,$

la dernière égalité résultant du changement d'indice $k^{\prime} = n - k$. Un nombre complexe égal à son
conjugué est réel :
$Z = P(\omega_{1})P(\omega_{2})\cdot\cdot\cdot P(\omega_{n-1}) \in \mathbb{R}.$

On peut même préciser sa valeur en regroupant les facteurs conjugués : si $n$ est impair, $\{1,...,n-1\}$
se partitionne en paires $\{k,n - k\}$ et

$Z = \prod_{k=1}^{(n-1)/2}P(\omega_{k})P(\omega_{k}) = \prod_{k=1}^{(n-1)/2}\vert P(\omega_{k})\vert^{2} \geq 0;$

si $n$ est pair, l'indice $k = n/2$ est son propre conjugué, avec $\omega_{n/2} = -1$, et

$Z = P(-1)\prod_{k=1}^{n/2-1}\vert P(\omega_{k})\vert^{2},$

qui est réel mais peut être négatif (par exemple $n = 2$, $P = a_{0} + a_{1}X$ : $Z = P(-1) = a_{0} - a_{1}$). $\square$

$Im$

$\omega2 \omega1$

$\omega3 \omega0 Re$

$\omega4 \omega5$
paires conjuguées $\{k, n - k\}$

Figure 2: Cas $n = 6$ : les racines $6$-ièmes de l'unité. Les indices $k$ et $n - k$ sont conjugués (traits
pointillés) ; seuls $\omega_{0} = 1$ et, $n$ étant pair, $\omega_{3} = -1$ sont réels. Le produit $P(\omega_{1})\cdot\cdot\cdot P(\omega_{n-1})$ regroupe
donc des facteurs $\vert P(\omega_{k})\vert^{2}$, plus $P(-1)$ lorsque $n$ est pair.

**Commentaire du correcteur.** Le point délicat est le cas $P(1) = 0$ : la seule voie « $detA$ réel
donc $Z = detA/P(1)$ réel » y est en défaut, et c'est le cas qu'une copie oublie le plus volontiers (il
se produit par exemple pour $P = 1 -$ L'argument par conjugaison le couvre et ne coûte rien
de plus. Deux erreurs à éviter : écrir $e^{\frac{X).}{k}}\omega = \omega_{-k}$ sans dire que l'indice se lit modulo $n$, et oublier

que pour $n$ pair l'indice $k = n/2$ n'est apparié à aucun autre — c'est lui qui empêche de conclure «
$Z \geq 0$ » en général.

## Problème

**Question 10 — question de cours**

**a) Expression du projeté orthogonal. Stratégie.** L'énoncé fournit la caractérisation : $p (x)$
est l'unique vecteur de $F$ tel que $x-p_{F}(x) \in F^{\perp}$. Il suffit donc de vérifier que le candidat $y = \sum^{F}\langle x \vert$

$e_{i}\rangle e_{i}$ appartient à $F$ et que $x - y$ est orthogonal à chaque vecteur de la base — l'orthogonalité à $F$
tout entier s'ensuit par linéarité.
**Rédaction.** Soit $(e_{0},e_{1},...,e_{n})$ une base orthonormale de $F$ et $y = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle e_{i}$. C'est une
combinaison linéaire des $e_{i}$, donc $y \in F$. Pour $j \in \{0,...,n\}$, par bilinéarité et par $\langle e_{i} \vert e_{j}\rangle = \delta_{i,j}$ :
$\langle y \vert e_{j}\rangle = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle\langle e_{i} \vert e_{j}\rangle = \langle x \vert e_{j}\rangle,$ donc $\langle x - y \vert e_{j}\rangle = 0.$

Tout élément de $F$ s'écrivant $\sum_{j} \mu_{j}e_{j}$, la linéarité à droite donne $\langle x - y \vert z\rangle = 0$ pour tout $z \in F$,
c'est-à-dire $x - y \in F^{\perp}$. Ainsi $y$ est un vecteur de $F$ tel que $x - y \in F^{\perp}$ ; par unicité,

$p_{F}(x) = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle e_{i}.$

$\square$

**b) Inégalité de Bessel. Stratégie.** Le théorème de Pythagore, appliqué deux fois : une fois à la
décomposition $x = p_{F}\left(x\right)+(x-p_{F}(x))$, orthogonale par définition, une fois à la famille orthonormale
$(e_{i})$ pour calculer $\Vert p_{F} x \Vert^{2}$.
**Rédaction.** Les vecteurs $p_{F}(x) \in F$ et $x - p_{F}(x) \in F^{\perp}$ sont orthogonaux ; le théorème de
Pythagore appliqué à $x = p_{F}(x) + \bigl(x - p_{F}(x)\bigr)$ donne

$\Vert x\Vert^{2} = \Vert p_{F}(x)\Vert^{2} + \Vert x - p_{F}(x)\Vert^{2} \geq \Vert p_{F}(x)\Vert^{2},$

d'où $\Vert p_{F}(x)\Vert^{2} \leq \Vert x\Vert^{2}$ . Par ailleurs, la famille $(e_{i})_{0\leq i\leq n}$ étant orthonormale, le théorème de
Pythagore (version famille orthogonale finie) donne
$\Vert p_{F}(x)\Vert = \Vert\sum_{i=0}^{n}\langle x \vert e_{i}\rangle e_{i}\Vert = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle \Vert e_{i}\Vert = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle ,$
$2 2 2 2 2$

et en combinant :
$\sum_{i=0}^{n}\langle x \vert e_{i}\rangle^{2} \leq \Vert x\Vert^{2}$ (inégalité de Bessel).

$\square$

$x$

$F x - pF(x) \in F^{\perp}$
$e1$

$pF(x)$
$e0$

Figure 3: Projection orthogonale sur $F$ : le triangle $\bigl(0,p_{F}(x),x\bigr)$ est rectangle en $p_{F}(x)$, d'où
$\Vert x\Vert^{2} = \Vert p_{F}(x)\Vert^{2} + \Vert x - p_{F}(x)\Vert^{2}$ et l'inégalité de Bessel. C'est ce schéma qui sera appliqué en Q19
à $F = \mathbb{R}_{N}[X]$ et à la famille de Laguerre.

**Commentaire du correcteur.** En a), l'erreur classique consiste à « démontrer » la formule en
projetant coordonnée par coordonnée sans jamais vérifier l'orthogonalité : ici la définition fournie
par l'énoncé est une caractérisation par unicité, il faut donc exhiber un candidat et vérifier les deux
propriétés. En b), l'hypothèse d'orthonormalité est cruciale dans les deux calculs : avec une base
seulement orthogonale, les termes seraient $\langle x \vert e_{i}\rangle^{2}/\Vert e_{i}\Vert^{2}$. Enfin, $F$ est ici de dimension finie : c'est
ce qui garantit l'existence du projeté (en dimension infinie l'énoncé n'aurait plus de sens).

**Question 11**

**Stratégie.** L'inégalité $\vert ab\vert \leq \frac{a^{2}+b^{2}}{2}$ est le développement d'un carré. Elle sert immédiatement à
dominer $\vert fg\vert e^{-t}$ par une fonction intégrable, ce qui est exactement le critère de comparaison pour
les fonctions positives.
**Rédaction.** Soient $a,b \in \mathbb{R}$. Alors $\bigl(\vert a\vert - \vert b\vert\bigr)^{2} \geq 0$, c'est-à-dire $a^{2} + b^{2} - 2\vert a\vert\vert b\vert \geq 0$, d'où

$\forall(a,b) \in \mathbb{R}^{2}, \vert ab\vert = \vert a\vert\vert b\vert \leq \frac{a^{2} + b^{2}}{2}.$

Soient maintenant $f,g \in E$. La fonction $t \mapsto f(t)g(t)e^{-t}$ est continue sur $I = [0,+\infty[$ comme
produit de fonctions continues. Pour tout $t \in I$, en appliquant l'inégalité précédente à $a = f(t)$ et
$b = g(t)$ et en multipliant par $e^{-t} > 0$ :

$\vert f(t)g(t)e^{-t}\vert \leq \frac{1}{2}\Bigl(\bigl(f(t)\bigr)^{2}e^{-t} + \bigl(g(t)\bigr)^{2}e^{-t}\Bigr).$

Le membre de droite est intégrable sur $I$ : c'est une combinaison linéaire des fonctions $t \mapsto (f(t))^{2}e^{-t}$
et $t \mapsto (g(t))^{2}e^{-t}$, intégrables sur $I$ par définition de $E$. Par le théorème de comparaison pour les
fonctions continues positives, $t \mapsto \vert f(t)g(t)e^{-t}\vert$ est intégrable sur $I$, donc

$t \mapsto f(t)g(t)e^{-t}$ est intégrable sur $I = [0,+\infty[.$

$\square$

**Commentaire du correcteur.** Le mot « intégrable » signifie ici « continue par morceaux
et d'intégrale absolument convergente » : la domination doit donc porter sur la valeur absolue,
et la continuité doit être mentionnée séparément — c'est elle qui autorise à parler d'intégrabilité.
Écrire l'inégalité sans valeur absolue ( $fg \leq \frac{f^{2}+g^{2}}{2}$, vraie mais inutile ici) ne démontre rien, car une
majoration par une fonction intégrable ne suffit pas si la fonction majorée n'est pas de signe constant.

**Question 12**

**Stratégie.** Pour la structure d'espace vectoriel, on montre que $E$ est un sous-espace vectoriel de
$\mathcal{C}(I,\mathbb{R})$ : la stabilité par combinaison linéaire repose sur le développement de $(f + \mu g)^{2}$, dont le
double produit est traité par la Q11. Pour le produit scalaire, on vérifie les quatre propriétés, le
caractère défini reposant sur le théorème « fonction continue positive d'intégrale nulle ».
**Rédaction.** $E$ est un espace vectoriel. $E$ est une partie de l'espace vectoriel $\mathcal{C}(I,\mathbb{R})$ des fonctions
continues de $I$ dans $\mathbb{R}$.
• La fonction nulle appartient à $E$ (la fonction nulle est intégrable sur $I$), donc $E /= \emptyset$.
• Soient $f,g \in E$ et $\mu \in \mathbb{R}$. La fonction $f + \mu g$ est continue sur $I$ et, pour tout $t \in I$,

$\bigl(f(t) + \mu g(t)\bigr)^{2}e^{-t} = \bigl(f(t)\bigr)^{2}e^{-t} + 2\mu f(t)g(t)e^{-t} + \mu^{2}\bigl(g(t)\bigr)^{2}e^{-t}.$

Les trois termes sont intégrables sur $I$ : les deux extrêmes par définition de $E$, celui du milieu
d'après la Q11. Donc $t \mapsto (f + \mu g)^{2}(t)e^{-t}$ est intégrable et $f + \mu g \in E$.

Ainsi $E$ est un sous-espace vectoriel de $\mathcal{C}(I,\mathbb{R})$, donc un $\mathbb{R}$-espace vectoriel.
$\langle\cdot \vert \cdot\rangle$ est un produit scalaire. D'après la Q11, l'intégrale $\langle f \vert g\rangle = \int_{0}^{+\infty} f(t)g(t)e^{-t} dt$ converge
pour tous $f,g \in E$ : l'application est bien définie sur $E \times E$.
• Symétrie : évidente puisque $f(t)g(t) = g(t)f(t)$.
• Bilinéarité : par symétrie il suffit de la linéarité à gauche, qui résulte de la linéarité de l'intégrale
sur l'espace des fonctions intégrables sur $I$ : $\langle f + \mu h \vert g\rangle = \langle f \vert g\rangle + \mu\langle h \vert g\rangle$.
• Positivité : $\langle f \vert f\rangle = \int_{0}^{+\infty}\bigl(f(t)\bigr)^{2}e^{-t}dt \geq 0$ comme intégrale convergente d'une fonction positive.
• Caractère défini : si $\langle f \vert f\rangle = 0$, la fonction $t \mapsto (f(t))^{2}e^{-t}$ est continue, positive, intégrable sur
$I$ et d'intégrale nulle ; elle est donc identiquement nulle sur $I$. Comme $e^{-t} > 0$, il vient $f(t)^{2} = 0$
pour tout $t \in I$, soit $f = 0$.

$\bigl(E,\langle\cdot \vert \cdot\rangle\bigr)$ est un espace préhilbertien réel.

$\square$

**Commentaire du correcteur.** Trois écueils. (i) On ne montre pas « $E$ est un espace vectoriel
» à partir de rien : on l'identifie comme sous-espace d'un espace connu, et la seule vérification réelle
est la stabilité — dont le point non trivial est le double produit, qui est exactement l'objet de la Q11
(l'énoncé a placé les deux questions dans cet ordre pour cette raison). (ii) La bonne définition du
produit scalaire exige de vérifier d'abord que l'intégrale converge : sans la Q11, l'expression n'aurait
pas de sens. (iii) Pour le caractère défini, l'hypothèse de continuité est indispensable ; c'est elle qui
interdit à $f$ d'être non nulle sur un ensemble négligeable.

**Question 13**

**Stratégie.** Il suffit de montrer $F = \mathbb{R}_{n}[X] \subset E$, car $F$ est déjà un espace vectoriel ; l'appartenance à
$E$ se règle par croissances comparées, la décroissance exponentielle l'emportant sur toute puissance.
**Rédaction.** Soit $P \in \mathbb{R}_{n}[X]$, identifié à sa fonction polynomiale, continue sur $I$. La fonction
$t \mapsto \bigl(P(t)\bigr)^{2}e^{-t}$ est continue sur $I$, et par croissances comparées

$2 2 -_{t} 2 -_{t} \bigl( \bigr)$
$t \bigl(P(t)\bigr) e -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0,$ donc $\bigl(P(t)\bigr) e t_{\rightarrow}=_{+\infty} o \frac{1}{t^{2}} .$

Comme $t \mapsto 1/t^{2}$ est intégrable sur $[1,+\infty[$ (intégrale de Riemann d'exposant $2 > 1$) et que $t \mapsto$
$(P(t))^{2}e^{-t}$ est continue donc intégrable sur le segment $[0,1]$, la fonction $t \mapsto (P(t))^{2}e^{-t}$ est intégrable
sur $I$. Donc $P \in E$, et $F = \mathbb{R}_{n}[X] \subset E$.
$F$ est un $\mathbb{R}$-espace vectoriel (c'est $\mathbb{R}_{n}[X]$), inclus dans $E$ et non vide, stable par combinaison
linéaire :
$F = \mathbb{R}_{n}[X]$ est un sous-espace vectoriel de $E,$ de dimension $n + 1.$

$\square$

**Commentaire du correcteur.** L'intégrabilité se joue en $+\infty$ seulement : en $0$ il n'y a aucun
problème puisque la fonction est continue sur le segment $[0,1]$ — le dire évite l'erreur symétrique
consistant à chercher un problème là où il n'y en a pas. Attention aussi à ne pas confondre $F$
(dimension finie $n+1$) et $\mathbb{R}[X]$ (dimension infinie) : le produit scalaire est bien défini sur $\mathbb{R}[X]$ tout
entier, mais le projeté orthogonal de la Q10 n'existe que sur un sous-espace de dimension finie.

**Question 14**

**a) Dérivées successives de** $h_{n}$**. Stratégie.** $h_{n}$ est un produit de deux fonctions dont toutes
les dérivées sont connues : formule de Leibniz. L'annulation en $0$ pour $p < n$ se lit ensuite sur les
exposants de $x$, tous strictement positifs.

**Rédaction.** La fonction $h_{n} : x \mapsto x^{n}e^{-x}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ comme produit de telles
fonctions. Pour $k \leq n$, $(x^{n})^{(k)} = \frac{n!}{(n-k)!}x^{n-k}$ et $(e^{-x})^{(q)} = (-1)^{q}e^{-x}$. La formule de Leibniz donne,
pour $0 \leq p \leq n$ :

$h_{n} (x) = \sum_{k=0}^{p} \frac{n!}{(n - k)!} (-1) x e = e\sum_{k=0}^{-x}(-1) \frac{n!}{(n - k)!} x .$
$(_{p)} \bigl(p\bigr) p_{-k} n_{-k} -_{x} p p_{-k}\bigl(p\bigr) n_{-k}$

$k k$

(Tous les indices $k$ vérifient $k \leq p \leq n$, donc $\frac{n!}{(n-k)!}$ a bien un sens.)

Si $p < n$ : chaque terme de la somme contient le facteur $x^{n-k}$ avec $n - k \geq n - p \geq 1$, donc
s'annule en $x = 0$. Ainsi
$(p)$
$\frac{\forall p < n, h_{n} (0) = 0.}{(n)}$

(Pour $p = n$, seul le terme $k = n$ survit en $0$ et donne $hn (0) = n!$.) $\square$

**b) Nature de** $L_{n}$**. Stratégie.** Il suffit de reporter la formule du a) avec $p = n$ dans la définition
de $L_{n}$ : le facteur $e^{x}$ efface l'exponentielle et il ne reste qu'un polynôme, dont on lit le degré et le
coefficient dominant après changement d'indice.
**Rédaction.** Par définition, $L_{n}(x) = \frac{e^{x}}{n!}hn (x)$. Avec $p = n$ dans le a) :
$(n)$

$n n_{-k}\bigl(n\bigr) n_{-k} n_{-k}\bigl(n\bigr)$
$L_{n}(x) = \frac{e^{x}}{n!} e\sum_{k=0}^{-x}(-1) \frac{n!}{(n - k)!}x = \sum_{k=0}^{n}(-1) \frac{x^{n-k}}{(n - k)!}.$

$k k$

Le changement d'indice $m = n-k$ (bijectif de $\{0,...,n\}$ sur lui-même), joint à $\bigl(_{n-m}^{n}\bigr) = \bigl(_{m}^{n}\bigr)$, donne

$L_{n}(x) = \sum_{m=0}^{n}(-1) \frac{x^{m}}{m!}.$
$m\bigl(n\bigr)$
$m$

C'est une fonction polynomiale, donc $L_{n} \in \mathbb{R}[X]$. Le coefficient de $x^{m}$ vaut $(-1)^{m}\bigl(_{m}^{n}\bigr)/m!$, non nul
pour $m = n$ :
$deg L_{n} = n,$ coefficient dominant $= \frac{(-1)^{n}}{n!}.$

En particulier $L_{0} = 1$, $L_{1} = 1 - X$, $L_{2} = 1 - 2X + \frac{X^{2}}{2}$, $L_{3} = 1 - 3X + \frac{3X^{2}}{2} - \frac{X^{3}}{6}$, et $L_{n}(0) = 1$ pour
tout $n$. $\square$

$L0 = 1$
$6 L1 = 1 - x$
$L2$
$4 L_{3}$

$2$
$\frac{x}{1 2 3 4 5 6}$

$-2$

$-4$

Figure 4: Les quatre premiers polynômes de Laguerre sur $[0,6]$. Tous valent $1$ en $0$ et $L_{n}$ possède $n$
racines dans $]0,+\infty[$ ; ils forment, pour le produit scalaire de poids $e^{-t}$ construit en Q12, une famille
orthonormée (Q16 et Q17).

**Commentaire du correcteur.** La formule de Leibniz demande d'être attentif à deux signes :
celui de $(-1)^{p-k}$ et celui du changement d'indice. Un contrôle immédiat est $L_{1} = 1-X$, à recalculer
à la main ( $h_{1}^{\prime}(x) = (1 - x)e^{-x}$). Second contrôle : $L_{n}(0) = 1$ pour tout $n$, car $\sum_{m}$ se réduit au
terme $m = 0$. Enfin, le coefficient dominant $(-1)^{n}/n!$ n'est pas un détail : c'est lui qui donnera
$L^{(}n^{n)} = (-1)^{n}$ à la Q17, donc la normalisation. Ne pas confondre $\frac{n!}{(n-k)!}$ (dérivée de $x^{n}$) et $\bigl(_{k}^{n}\bigr)$.

**Question 15**

**Signalement d'une imprécision d'énoncé.** Le crochet $\langle\cdot \vert \cdot\rangle$ défini à la Q12 comporte le poids
$-t (n) (n) -t$
$e$ ; avec cette convention, $\langle g \vert hn \rangle = \int_{0}^{+\infty} g(t)hn (t)e dt$, quantité qui ne s'exprime pas au
moyen de $\int_{0}^{+\infty} g^{(n)}(t)h_{n}(t)dt$. La lecture qui rend la question cohérente — et qui est celle exigée
$(n)$
par la seconde partie de l'énoncé — est l'intégrale **sans poids** $\int_{0}^{+\infty} g(t)hn (t)dt$ : c'est exactement
ce qui apparaît dans $\langle g \vert L_{n}\rangle$, puisque le facteur $e^{x}$ de la définition de $L_{n}$ compense précisément le
poids $e^{-t}$. C'est cette lecture que l'on adopte, en le signalant comme le N.B. de l'énoncé y invite.

**Stratégie.** On fait glisser les $n$ dérivations de $h_{n}$ vers $g$ par $n$ intégrations par parties successives.
$(p)$
Tous les termes de bord s'annulent : en $0$ grâce à la Q14.a ( $hn (0) = 0$ pour $p < n$), en $+\infty$ par
croissances comparées. Chaque étape produit un signe $-$, d'où le facteur $(-1)^{n}$.
**Rédaction.** Soit $g \in \mathbb{R}[X]$. Toutes les fonctions rencontrées sont de la forme $t \mapsto R(t)e^{-t}$ avec $R$
polynomiale (Q14.a), donc continues et intégrables sur $I$ (même argument de croissances comparées
qu'en Q13) : toutes les intégrales écrites convergent.
$(j) (n-j-1) 1$
Soit $j \in \{0,...,n - 1\}$. Les fonctions $g$ et $hn$ sont de classe $\mathcal{C}$ sur $I$. Pour $X > 0$,
l'intégration par parties sur $[0,X]$ donne

$\int_{0}^{X} g (t)h_{n} (t)dt = g (t)h_{n} (t) 0 - \int_{0}^{X} g (t)h_{n} (t)dt.$
$(_{j)} (_{n-j)} \Bigl[ (_{j)} (_{n-j-1)} \Bigr]^{X} (_{j+1)} (_{n-j-1)}$

$(n-j-1)$
Le terme de bord en $0$ est nul car $n-j -1 < n$, donc $hn (0) = 0$ (Q14.a). Le terme en $X$ tend
$(j) (n-j-1) -X$
vers $0$ quand $X \rightarrow +\infty$ : $g$ est polynomiale et $hn (X) = R(X)e$ avec $R$ polynomiale, donc
le produit est de la forme (polynôme) $\times e^{-X} \rightarrow 0$ par croissances comparées. Les deux intégrales
convergeant, on peut passer à la limite :

$\int_{0}^{+\infty} g^{(j)}h_{n}^{(n-j)} dt = -\int_{0}^{+\infty} g^{(j+1)}h_{n}^{(n-j-1)} dt.$

En enchaînant cette relation pour $j = 0,1,...,n - 1$ (soit $n$ intégrations par parties) :

$(n) +\infty (n)$
$\int_{0}^{+\infty} g(t)h_{n} (t)dt = (-1)\int_{0}^{n} g (t)h_{n}(t)dt.$

Enfin, $L_{n}(t)e = \frac{1}{n!}hn (t)$ par définition de $L_{n}$, donc
$-t (n)$

$\langle g \vert L_{n}\rangle = \int_{0}^{+\infty} g(t)L_{n}(t)e^{-t}dt = \frac{1}{n!} \int_{0}^{+\infty} g(t)h_{n}^{(n)}(t)dt,$

et comme $h_{n}(t) = t^{n}e^{-t}$ :

$\forall g \in \mathbb{R}[X], \langle g \vert L_{n}\rangle = \frac{(-1)^{n}}{n!} \int_{0}^{+\infty} g^{(n)}(t)t^{n}e^{-t} dt.$

$\square$

**Commentaire du correcteur.** C'est la question pivot du problème : cinq questions en
dépendent. Trois exigences. (i) L'intégration par parties sur un intervalle non borné se justifie

sur un segment $[0,X]$ puis par passage à la limite, après s'être assuré de la convergence — l'écrire
directement entre $0$ et $+\infty$ sans contrôler les termes de bord est le défaut le plus coûteux ici. (ii) Les
deux annulations de bord n'ont pas la même raison : en $0$ c'est la Q14.a (et c'est tout l'intérêt de cette
sous-question), en $+\infty$ ce sont les croissances comparées. (iii) Le signe : $n$ intégrations par parties,
donc $(-1)^{n}$, et non $(-1)^{n-1}$ ; on peut le contrôler sur $n = 1$, $g = X$ : $\int_{0}^{+\infty} t(1-t)e^{-t}dt = 1-2 = -1$
et $(-1)\int_{0}^{1 +\infty} 1 \cdot te^{-t}dt = -1$.

**Question 16**

**Stratégie.** La formule de la Q15 fait apparaître $g^{(j)}$ : en prenant $g = L_{i}$ avec $i < j$, on dérive $j$ fois
un polynôme de degré $i < j$, ce qui donne le polynôme nul.
**Rédaction.** Soient $i < j$ deux entiers, $L_{i}$ et $L_{j}$ les polynômes de la Q14. Appliquons la Q15 à
$g = L_{i} \in \mathbb{R}[X]$ et à l'indice $j$ :

$\langle L_{i} \vert L_{j}\rangle = \frac{(-1)^{j}}{j!} \int_{0}^{+\infty} L_{i} (t)t e dt.$
$(j) j -t$

$(j)$
Or $deg L_{i} = i < j$ (Q14.b), donc $L_{i} = 0$ : l'intégrande est identiquement nul et

$\forall i < j, \langle L_{i} \vert L_{j}\rangle = 0.$

La famille $(L_{0},L_{1},...,L_{n})$ est donc orthogonale ; par symétrie du produit scalaire, la relation vaut
pour tout couple $i /= j$. $\square$

**Commentaire du correcteur.** L'ordre des arguments compte : c'est bien à l'indice le plus
grand qu'il faut appliquer la formule de la Q15 (le polynôme $L_{n}$ y joue un rôle particulier, pas $g$). En
prenant $g = L_{j}$ et l'indice $i$, on obtiendrait $\frac{(-1)^{i}}{i!} \int L_{j} (t)t e dt$ avec $L_{j} /= 0$ : rien ne se simplifie.
$(i) i -t (i)$
C'est aussi l'occasion de noter que, la famille étant orthogonale et formée de vecteurs non nuls, elle
est libre — fait réutilisé en Q18.

**Question 17**

**Stratégie.** L'intégrale $\int_{0}^{+\infty} t^{n}e^{-t}dt$ se calcule par récurrence, une intégration par parties abaissant
l'exposant d'une unité. Pour $\langle L_{n} \vert L_{n}\rangle$, on réapplique la Q15 avec $g = L_{n}$ : la dérivée $n$-ième d'un
polynôme de degré $n$ est la constante $n! \times ($ coefficient dominant$)$.
**Rédaction.** Calcul de $I_{n} = \int_{0}^{+\infty} t^{n}e^{-t}dt$. L'intégrale converge (croissances comparées, cf. Q13).
On a $I_{0} = \int_{0}^{+\infty} e^{-t}dt = 1$. Pour $n \geq 1$ et $X > 0$, une intégration par parties sur $[0,X]$ ( $u = t^{n}$,
$v^{\prime} = e^{-t}$) donne

$\int_{0}^{X} t^{n}e^{-t}dt = \bigl[-t^{n}e^{-t}\bigr]_{0}^{X} + n\int_{0}^{X} t^{n-1}e^{-t}dt = -X^{n}e^{-X} + n\int_{0}^{X} t^{n-1}e^{-t}dt.$

Or $X^{n}e^{-X} \rightarrow 0$ quand $X \rightarrow +\infty$, donc $I_{n} = nI_{n-1}$. Par récurrence immédiate,

$\forall n \in \mathbb{N}, \int_{0}^{+\infty} t^{n}e^{-t}dt = n!$

Calcul de $\langle L_{n} \vert L_{n}\rangle$. D'après la Q14.b, $L_{n}$ est de degré $n$ et de coefficient dominant $\frac{(-1)^{n}}{n!}$, donc
sa dérivée $n$-ième est la fonction constante

$L_{n}^{(n)} = n! \times \frac{(-1)^{n}}{n!} = (-1)^{n}.$

La Q15 appliquée à $g = L_{n}$ donne alors

$\langle L_{n} \vert L_{n}\rangle = \frac{(-1)^{n}}{n!} \int_{0}^{+\infty}(-1)^{n} t^{n}e^{-t}dt = \frac{(-1)^{2n}}{n!} \cdot n! = 1.$

$\forall n \in \mathbb{N}, \langle L_{n} \vert L_{n}\rangle = \Vert L_{n}\Vert^{2} = 1.$

$\square$
**Commentaire du correcteur.** Deux vérifications utiles : $I_{1} = 1$ et $\Vert L_{1}\Vert^{2} = \int_{0}^{+\infty}(1 -$
$t)^{2}e^{-t}dt = I_{0} - 2I_{1} + I_{2} = 1 - 2 + 2 = 1$, conforme. Comme en Q15, l'intégration par parties
doit se faire sur un segment puis passer à la limite ; écrire directement $[-t^{n}e^{-t}]_{0}^{+\infty}$ sans justifier
la limite en $+\infty$ est une facilité que la rigueur de l'épreuve ne permet pas. Enfin, $(-1)^{2n} = 1$ : le
signe disparaît, ce qui est heureux puisque $\Vert L_{n}\Vert^{2}$ doit être positif — c'est un contrôle de cohérence
gratuit.

**Question 18**

**Stratégie.** Orthogonale (Q16), normée (Q17), de cardinal $n + 1 = dimF$ : la famille est une base
orthonormale de $F$. La Q10.a s'applique alors mot pour mot.
**Rédaction.** D'après les Q16 et Q17, la famille $(L_{0},L_{1},...,L_{n})$ est orthonormale : $\langle L_{i} \vert L_{j}\rangle =$
$\delta_{i,j}$. Étant orthogonale et formée de vecteurs non nuls, elle est libre. De plus $deg L_{k} = k \leq n$ pour
tout $k \in \{0,...,n\}$, donc elle est constituée de $n + 1$ vecteurs de $F = \mathbb{R}_{n}[X]$, qui est de dimension
$n + 1$. Donc
$(L_{0},L_{1},...,L_{n})$ est une base orthonormale de $F = \mathbb{R}_{n}[X].$

Par conséquent, la Q10.a appliquée à l'espace préhilbertien $E$, au sous-espace $F$ de dimension finie
et à sa base orthonormale $(L_{k})_{0\leq k\leq n}$ donne, pour tout $g \in E$ :

$P_{F}(g) = \sum_{k=0}^{n}\langle g \vert L_{k}\rangle L_{k} = \sum_{k=0}^{n} \int_{0}^{+\infty} g(t)L_{k}(t)e dt L_{k}.$
$\bigl( -_{t} \bigr)$

$\square$

**Commentaire du correcteur.** Il faut les trois ingrédients : famille orthonormale (donc libre),
incluse dans $F$, et de cardinal égal à $dimF$ ; en omettre un laisse la conclusion en l'air. Noter que
la famille est échelonnée en degré ( $deg L_{k} = k$), ce qui redonne directement la liberté et montre
que c'est l'orthonormalisée de Gram-Schmidt de la base canonique $(1,X,...,X^{n})$, au signe près.
Attention enfin à l'indice muet : le $n$ de $L_{n}$ dans la formule de la Q15 et le $n$ de $\mathbb{R}_{n}[X]$ jouent des
rôles différents, d'où l'emploi de $k$ dans la somme.

**Question 19**

**Stratégie.** Pour chaque $N$, la somme partielle est le carré de la norme du projeté de $g$ sur $\mathbb{R}_{N}[X]$
: l'inégalité de Bessel de la Q10.b la majore par $\Vert g\Vert^{2}$, indépendamment de $N$. Une série à termes
positifs dont les sommes partielles sont majorées converge.
**Rédaction.** Soit $g \in E$. Les questions Q16 et Q17 valent pour tous les indices : pour tout
$N \in \mathbb{N}$, la famille $(L_{0},...,L_{N})$ est orthonormale dans $E$, et c'est une base orthonormale du sousespace de dimension finie $F_{N} = \mathbb{R}_{N}[X]$ de $E$. L'inégalité de Bessel (Q10.b), appliquée dans $E$ à
$x = g$ et à $F_{N}$, donne
$\forall N \in \mathbb{N}, \sum_{k=0}^{N}\langle g \vert L_{k}\rangle^{2} \leq \Vert g\Vert^{2}.$

La série $\sum_{n\geq0}\langle g \vert L_{n}\rangle^{2}$ est à termes positifs et ses sommes partielles sont majorées par le réel fixe
$\Vert g\Vert^{2}$ : elle converge, et par passage à la limite dans l'inégalité ( $N \rightarrow +\infty$) :

$\sum_{n=0}^{+\infty}\langle g \vert L_{n}\rangle^{2} \leq \Vert g\Vert^{2} = \int_{0}^{+\infty}\bigl(g(t)\bigr)^{2}e^{-t} dt.$

$\square$

**Commentaire du correcteur.** Le critère utilisé est celui des séries à termes positifs :
convergence équivaut à sommes partielles majorées ; c'est le seul argument disponible ici, car on ne
sait rien du comportement individuel des $\langle g \vert L_{n}\rangle$. Deux points à ne pas escamoter : la majoration
doit être uniforme en $N$ (le majorant $\Vert g\Vert^{2}$ ne dépend pas de $N$), et le passage à la limite dans
une inégalité large en conserve le sens. Enfin, $g$ est un élément quelconque de $E$, pas de $F$ : c'est
bien l'inégalité de Bessel dans l'espace préhilbertien $E$ (de dimension infinie) qu'on applique, le
sous-espace de dimension finie étant $F_{N}$.

**Question 20**

**Signalement.** L'énoncé pose $\alpha > -\frac{1}{2}$ puis demande de vérifier que « pour tout $\alpha \in \mathbb{R}$, $g_{\alpha} \in E$ ».
La condition $\alpha > -\frac{1}{2}$ est en réalité nécessaire : pour $\alpha \leq -\frac{1}{2}$, $g_{\alpha}(t)^{2}e^{-t} = e^{-(2\alpha+1)t}$ ne tend pas
vers $0$ en $+\infty$ et n'est pas intégrable sur $I$. On lit donc, et l'on démontre, « pour tout $\alpha > -\frac{1}{2}$ ».

**Stratégie.** L'appartenance à $E$ et le calcul de $\Vert g_{\alpha}\Vert^{2}$ sont deux intégrales d'exponentielles. Pour
les coefficients $\langle g_{\alpha} \vert L_{n}\rangle$, on n'utilise pas la Q15 (qui suppose $g$ polynomiale) mais l'expression
explicite de $L_{n}$ obtenue en Q14.b et la formule $\int_{0}^{+\infty} t^{m}e^{-ct}dt = m!/c^{m+1}$ : la somme finie se
reconnaît alors comme un binôme. La somme des carrés est enfin une série géométrique, dont la
raison est $< 1$ exactement lorsque $\alpha > -\frac{1}{2}$.
**Rédaction.** (i) $g_{\alpha} \in E$ et calcul de $\Vert g_{\alpha}\Vert^{2}$. Soit $\alpha > -\frac{1}{2}$. La fonction $g_{\alpha} : t \mapsto e^{-\alpha t}$ est continue
sur $I$ et $2$
$\bigl(g_{\alpha}(t)\bigr) e^{-t} = e^{-(2\alpha+1)t}, 2\alpha + 1 > 0,$

qui est intégrable sur $I$ avec $\int_{0}^{+\infty} e^{-(2\alpha+1)t}dt = \frac{1}{2\alpha + 1}$. Donc

$g_{\alpha} \in E$ et $\Vert g_{\alpha}\Vert^{2} = \frac{1}{2\alpha + 1}.$

(ii) Calcul de $\langle g_{\alpha} \vert L_{n}\rangle$. Posons $c = 1+\alpha$ ; comme $\alpha > -\frac{1}{2}$, on a $c > \frac{1}{2} > 0$. Pour tout $m \in \mathbb{N}$, le
changement de variable $u = ct$ (bijectif, strictement croissant, de classe $\mathcal{C}^{1}$ de $]0,+\infty[$ sur lui-même)
et la Q17 donnent
$\int_{0}^{+\infty} t^{m}e^{-ct}dt = \frac{1}{c^{m+1}} \int_{0}^{+\infty} u^{m}e^{-u}du = \frac{m!}{c^{m+1}}.$

En utilisant l'expression explicite $L_{n}(t) = \sum_{m=0}^{n}(-1)^{m}\bigl(_{m}^{n}\bigr)\frac{t^{m}}{m!}$ (Q14.b) et la linéarité de l'intégrale
(somme finie de fonctions intégrables) :

$\langle g_{\alpha} \vert L_{n}\rangle = \int_{0}^{+\infty} e L_{n}(t)e dt = \sum_{m=0}^{n} \frac{(-1)^{m}}{m!} \int_{0}^{+\infty} t e dt = \frac{1}{c} \sum_{m=0}^{n} \frac{-1}{c} .$
$-_{\alpha t} -_{t} \bigl(n\bigr) m -_{ct} \bigl(n\bigr)\bigl( \bigr)^{m}$
$m m$

La formule du binôme donne $\sum_{m=0}^{n} \bigl(_{m}^{n}\bigr)(-1/c)^{m} = \bigl(1 - \frac{1}{c}\bigr)^{n} = \bigl(\frac{c-1}{c}\bigr)^{n} = \bigl(\frac{\alpha}{1+\alpha}\bigr)^{n}$, d'où

$\forall n \in \mathbb{N}, \langle g_{\alpha} \vert L_{n}\rangle = \frac{\alpha^{n}}{(1 + \alpha)^{n+1}}$

(avec la convention $\alpha^{0} = 1$, qui redonne pour $\alpha = 0$ le résultat direct $g_{0} = 1 = L_{0}$).

(iii) Somme de la série. On a

$\langle g_{\alpha} \vert L_{n}\rangle^{2} = \frac{1}{(1 + \alpha)^{2}} q^{n}, q = \frac{\alpha^{2}}{(1 + \alpha)^{2}} \geq 0.$

Or $(1 + \alpha)^{2} - \alpha^{2} = 1 + 2\alpha > 0$, donc $\alpha^{2} < (1 + \alpha)^{2}$ et $0 \leq q < 1$ : la série géométrique converge (ce
qui recoupe la Q19) et

$\sum_{n=0}^{+\infty}\langle g_{\alpha} \vert L_{n}\rangle^{2} = \frac{1}{(1 + \alpha)^{2}} \cdot \frac{1}{1 - q} = \frac{1}{(1 + \alpha)^{2} - \alpha^{2}} = \frac{1}{1 + 2\alpha}.$

En comparant avec (i) :
$\sum_{n=0}^{+\infty}\langle g_{\alpha} \vert L_{n}\rangle^{2} = \frac{1}{1 + 2\alpha} = \Vert g_{\alpha}\Vert^{2}.$

$\square$

**Remarque.** L'inégalité de Bessel de la Q19 est donc une égalité pour les fonctions $g_{\alpha}$ : autrement
dit $\Vert g_{\alpha} - P_{F_{N}}(g_{\alpha})\Vert^{2} = \Vert g_{\alpha}\Vert^{2} - \sum_{k=0}^{N}\langle g_{\alpha} \vert L_{k}\rangle^{2} \rightarrow 0$, la distance de $g_{\alpha}$ à $\mathbb{R}_{N}[X]$ tend vers $0$ :
les projetés orthogonaux de $g_{\alpha}$ sur les $\mathbb{R}_{N}[X]$ convergent vers $g_{\alpha}$ en norme quadratique de poids
$e^{-t}$. C'est l'égalité de Parseval pour la famille de Laguerre, lisible ici sur un exemple explicite ; la
condition $\alpha > -\frac{1}{2}$, qui assurait déjà $g_{\alpha} \in E$, est exactement celle qui rend la raison $q$ strictement
inférieure à $1$.

**Commentaire du correcteur.** Trois pièges. (i) On ne peut pas appliquer la Q15 à $g_{\alpha}$ : cette
formule a été établie pour $g$ polynomiale (c'est $g^{(n)}$ qui devient nulle ou constante dans les Q16 et
Q17). La voie explicite via la Q14.b est ici la plus sûre — on peut aussi refaire les $n$ intégrations
$(j) (n-j-1) j -\alpha t -t$
par parties, licites car $g\alpha (t)hn (t) = (-\alpha) e R(t)e \rightarrow 0$ dès que $\alpha > -1$, mais il faut alors
le vérifier. (ii) Le changement de variable $u = ct$ exige $c > 0$, ce qui est garanti par $\alpha > -\frac{1}{2}$ et doit
être écrit. (iii) La convergence de la série géométrique équivaut à $\vert\alpha\vert < \vert1 + \alpha\vert$, soit $1 + 2\alpha > 0$ : la
coïncidence avec la condition d'appartenance à $E$ n'est pas fortuite et mérite d'être signalée, comme
le fait la remarque ci-dessus.

**FIN**
