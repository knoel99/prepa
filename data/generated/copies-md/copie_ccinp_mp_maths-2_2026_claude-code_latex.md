# Copie IA — Mathématiques 2

CCINP, session 2026 — filière MP (épreuve MP3M2), durée 4 heures
Matrices circulantes, racines de l'unité et polynômes de Laguerre

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne). Ce document a donc été rédigé à partir du seul énoncé et des programmes officiels
de MPSI et de MP (millésime 2021) : c'est une copie IA, et non un corrigé officiel. Les blocs «
Commentaire du correcteur » ne rapportent aucune statistique et n'attribuent aucune remarque à
un jury : ils signalent les pièges intrinsèques de chaque question (hypothèse à vérifier, cas dégénéré,
erreur de calcul classique).

**Thème et fil directeur.** Le sujet est composé de deux exercices et d'un problème indépendants,
tous trois construits sur la même idée : diagonaliser pour calculer. L'exercice 1 réduit la matrice
$A = aJ +bI_{3}$, où $J$ est la matrice de coefficients tous égaux à $1$, et en tire les puissances $A^{n}$ par deux
voies (division euclidienne par le polynôme minimal, puis binôme de Newton). L'exercice 2 traite
les matrices circulantes : la matrice de la permutation circulaire $J$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$
avec pour valeurs propres les racines $n$-ièmes de l'unité, ce qui donne les valeurs propres $P(\omega_{k})$ de la
circulante $A = P(J)$ et, par un argument de réalité, le caractère réel du produit $P(\omega_{1})\cdot\cdot\cdot P(\omega_{n-1})$.
Le problème, lui, « diagonalise » un produit scalaire : on construit sur l'espace des fonctions de carré
intégrable pour le poids $e^{-t}$ sur $[0,+\infty[$ une base orthonormale explicite, celle des polynômes de
Laguerre $L_{n}$, et on en déduit l'inégalité de Bessel puis un cas d'égalité calculé de bout en bout.

**Carte stratégique (structure de l'énoncé, sans barème).** Les trois blocs sont indépendants;
à l'intérieur de chacun les dépendances sont fortes et il faut les respecter.
— **Exercice 1 (Q1–Q4)** : entièrement guidé. Q1 conditionne Q2, qui conditionne Q3 et Q4a. Deux
contraintes explicites de l'énoncé décident de la note : diagonaliser $J$ sans déterminant (donc
par un polynôme annulateur ou par le théorème spectral) et justifier le polynôme minimal sans
calculs (donc par la diagonalisabilité).
— **Exercice 2 (Q5–Q9)** : Q5 est un exemple numérique autonome, à traiter en premier; il donne
le sens de tout l'exercice. Q6 et Q7 sont les deux entrées de Q8, dont Q9 est la conclusion. Q9 est
la question la plus délicate du sujet : le produit demandé porte sur $k \in \{1,...,n - 1\}$ et exclut
$\omega_{0} = 1$, si bien que l'argument naïf « $detA \in \mathbb{R}$ puis on divise par $P(1)$ » tombe en défaut dès
que $P(1) = 0$.
— **Problème (Q10–Q20)** : Q10 est une question de cours, à rédiger en premier et sans hésitation.
Q11–Q13 installent le cadre préhilbertien; Q14 fournit l'outil de calcul; **Q15 est le pivot** : Q16,
Q17 et Q20 n'en sont que des cas particuliers. Q18 et Q19 sont la retombée directe de Q10, et
Q20 un calcul explicite de série géométrique.
Ordre de traitement conseillé : Q10, puis l'exercice 1, puis Q5, puis le bloc Q11–Q18, puis Q6–Q9,
enfin Q19–Q20.

## Exercice 1

Dans tout l'exercice, $a$ et $b$ sont réels avec $a /= 0$, $I = I_{3}$,

$A = \left(\left(a +aa b a +aa b a +aa b\right)\right), J = \left(\left(111 111 111\right)\right),$ de sorte que $A = aJ + bI.$
### Q1

**Stratégie.** Le rang se lit sur les colonnes, toutes égales. Pour diagonaliser sans déterminant
— donc sans polynôme caractéristique — on exhibe un polynôme annulateur : le calcul de $J^{2}$ est
immédiat et fournit $X(X - 3)$, scindé à racines simples. Les sous-espaces propres se lisent alors
directement.
**Rédaction.** Les trois colonnes de $J$ sont égales au vecteur $u =^{t}(1,1,1) /= 0$, donc $ImJ = Vect(u)$
et
$rg J = 1$

Un calcul direct donne, pour tous $i,j$, $(J^{2})_{ij} = \sum^{3}_{k=1} 1 \cdot 1 = 3 = 3J_{ij}$, soit

$J^{2} = 3J,$ c'est-à-dire $Q(J) = 0$ avec $Q = X^{2} - 3X = X(X - 3).$

Le polynôme $Q$ est scindé sur $\mathbb{R}$ et ses racines $0$ et $3$ sont simples : d'après le critère du cours (une
matrice est diagonalisable si et seulement si elle annule un polynôme scindé à racines simples), $J$
est diagonalisable dans $\mathcal{M}_{3}(\mathbb{R})$, et $Sp(J) \subset \{0,3\}$.
Précisons les sous-espaces propres. D'une part $E_{0}(J) = kerJ = \{x \in \mathbb{R}^{3} : x_{1}+x_{2}+x_{3} = 0\}$ : c'est
le noyau d'une forme linéaire non nulle, donc un plan, et le théorème du rang le confirme ( $dimkerJ =$
$3 - rg J = 2$). D'autre part $Ju = 3u$ avec $u /= 0$, donc $3 \in Sp(J)$ et $dimE_{3}(J) \geqslant 1$; comme $J$ est
diagonalisable, la somme des dimensions des sous-espaces propres vaut $3$, d'où $dimE_{3}(J) = 1$ et
$E_{3}(J) = Vect(u)$.

$J$ est diagonalisable et semblable à $D = diag(3,0,0),$
$E_{3}(J) = Vect\bigl(^{t}(1,1,1)\bigr), E_{0}(J) = \{x_{1} + x_{2} + x_{3} = 0\}$

$\square$

**Commentaire du correcteur.** Trois exigences, dans cet ordre. (i) L'énoncé interdit le déterminant : écrire $\chi_{J}$ ici serait hors consigne, alors que $J^{2} = 3J$ tient en une ligne. (ii) La diagonalisabilité
doit être justifiée : un polynôme annulateur scindé à racines simples, ou le théorème spectral ( $J$ est
symétrique réelle, résultat au programme de MP), mais pas la seule constatation « $J$ a deux valeurs
propres ». (iii) $Sp(J) \subset \{0,3\}$ est une inclusion : les racines d'un polynôme annulateur ne sont pas
toutes valeurs propres en général. Il faut vérifier que $0$ et $3$ en sont bien, ce que font $kerJ /= \{0\}$ et
$Ju = 3u$.
### Q2

**Stratégie.** $A$ est un polynôme de degré $1$ en $J$ : toute matrice de passage qui diagonalise $J$
diagonalise $A$, et les valeurs propres se transforment par $\mu \mapsto a\mu + b$.
**Rédaction.** D'après la question Q1, il existe $P \in GL_{3}(\mathbb{R})$ telle que $P^{-1}JP = D = diag(3,0,0)$.
Alors, $A = aJ + bI$ donne

$P^{-1}AP = aP^{-1}JP + bP^{-1}IP = aD + bI = diag(3a + b, b, b).$

$\frac{A est semblable à diag(3a + b, b, b)}{\bigl(t \bigr)}$

Les sous-espaces propres sont ceux de $J$ : $E_{3a+b}(A) = Vect (1,1,1)$ et $E_{b}(A) = \{x_{1}+x_{2}+x_{3} = 0\}$.
Comme $a /= 0$, les deux valeurs propres $b$ et $3a + b$ sont distinctes. $\square$

$Au = (3a + b)u$

$u =^{t}(1,1,1)$

$v$

$O$

$E_{b}(A) = \{x_{1} + x_{2} + x_{3} = 0\}$
$w$

**Figure 1** – Décomposition $\mathbb{R}^{3} = Vect(u) \oplus E_{b}(A)$ : $A$ agit par l'homothétie de rapport $3a + b$ sur
la droite engendrée par $u$, et par l'homothétie de rapport $b$ sur le plan $x_{1} + x_{2} + x_{3} = 0$, engendré
par exemple par $v =^{t}(1,-1,0)$ et $w =^{t}(1,0,-1)$.

**Commentaire du correcteur.** L'erreur à éviter est d'oublier la multiplicité : la valeur propre
$b$ est double. Autre point de vigilance : la même matrice $P$ sert pour $J$ et pour $A$ précisément parce
que $A$ est un polynôme en $J$ ; deux matrices diagonalisables quelconques ne se diagonalisent pas dans
une base commune.
### Q3

**Stratégie.** L'énoncé demande une justification « sans calculs » : c'est l'appel explicite au théorème caractérisant le polynôme minimal d'une matrice diagonalisable.
**Rédaction.** D'après Q2, $A$ est semblable à une matrice diagonale, donc $A$ est diagonalisable. Le
polynôme minimal étant invariant par similitude, et le cours affirmant qu'une matrice est diagonalisable si et seulement si son polynôme minimal est scindé à racines simples, $\pi_{A}$ est le produit des
$(X - \lambda)$ pour $\lambda$ parcourant l'ensemble des valeurs propres de $A$ (les racines du polynôme minimal
sont exactement les valeurs propres). Or $Sp(A) = \{b, 3a+b\}$, et ces deux réels sont distincts puisque
$3a /= 0$. Donc $\bigl( \bigr)$
$\pi_{A} = (X - b) X - (3a + b) = (X - b)(X - 3a - b)$

$\square$

**Commentaire du correcteur.** L'hypothèse $a /= 0$ est ici décisive et doit être citée : si $a$ était
nul, $A = bI$ aurait pour polynôme minimal $X -b$, de degré $1$, et la formule de l'énoncé serait fausse.
Signaler que $\pi_{A}$ est unitaire et de degré $2$ (donc distinct de $\chi_{A} = (X - b)^{2}(X - 3a - b)$, de degré 3)
montre qu'on a compris la différence entre les deux.
### Q4

**Q4.a) Par division euclidienne**

**Stratégie.** Comme $\pi_{A}(A) = 0$, seul le reste de la division euclidienne de $X^{n}$ par $\pi_{A}$ subsiste
quand on évalue en $A$. Ce reste, de degré $\leqslant 1$, est déterminé par ses valeurs aux deux racines
distinctes de $\pi_{A}$.

**Rédaction.** Posons $\lambda = 3a + b$. Soit $n \in \mathbb{N}$. La division euclidienne de $X^{n}$ par $\pi_{A}$, de degré $2$,
s'écrit
$X^{n} = \pi_{A} Q_{n} + R_{n}, R_{n} = \alpha_{n}X + \beta_{n}, (\alpha_{n},\beta_{n}) \in \mathbb{R}^{2}.$

Évaluons en les deux racines $b$ et $\lambda$ de $\pi_{A}$, distinctes car $\lambda - b = 3a /= 0$ :
$b^{n} = \alpha_{n}b + \beta_{n}, \lambda^{n} = \alpha_{n}\lambda + \beta_{n}.$

En soustrayant, $\lambda^{n} - b^{n} = \alpha_{n}(\lambda - b) = 3a\alpha_{n}$, d'où
$\alpha_{n} = \frac{\lambda^{n} - b^{n}}{3a}, \beta_{n} = b^{n} - \alpha_{n}b = b^{n} - \frac{b(\lambda^{n} - b^{n})}{3a}.$

Enfin $\pi_{A}(A) = 0$ (théorème de Cayley–Hamilton n'est même pas nécessaire : $\pi_{A}$ annule $A$ par
définition), donc $A^{n} = \pi (A)Q (A) + R (A) = R (A)$ :
$\frac{A n n n}{\bigl( \bigr)}$
$\forall n \in \mathbb{N}, A^{n} = \frac{\lambda^{n} - b^{n}}{3a} A + b^{n} - \frac{b(\lambda^{n} - b^{n})}{3a} I$ avec $\lambda = 3a + b$

Contrôles : pour $n = 0$, $\alpha_{0} = 0$ et $\beta_{0} = 1$, on retrouve $A^{0} = I$ ; pour $n = 1$, $\alpha_{1} = (\lambda - b)/(3a) = 1$
et $\beta_{1} = b - b = 0$, on retrouve $A$. $\square$

**Commentaire du correcteur.** Le point technique est la division par $\lambda - b = 3a$ : elle n'est
licite que parce que $a /= 0$, ce qu'il faut écrire. Si les deux racines étaient confondues, il faudrait
dériver la relation $X^{n} = \pi_{A}Q_{n} +R_{n}$ pour obtenir la seconde équation — méthode à connaître, mais
inutile ici. Erreur classique : croire qu'il faut calculer $Q_{n}$ ; seul le reste compte.

**Q4.b) Par le binôme de Newton**

**Stratégie.** $J$ et $I$ commutent, ce qui autorise le binôme; et les puissances de $J$ sont toutes
proportionnelles à $J$, ce qui fait de la somme binomiale une simple somme géométrique déguisée.
**Rédaction.** Montrons par récurrence que $J^{k} = 3^{k-1}J$ pour tout $k \geqslant 1$. C'est vrai pour $k = 1$.
Si $J^{k} = 3^{k-1}J$, alors $J^{k+1} = 3^{k-1}J^{2} = 3^{k-1} \cdot 3J = 3^{k}J$ en utilisant $J^{2} = 3J$ (Q1). D'où

$\forall k \geqslant 1, J^{k} = 3^{k-1}J$

Les matrices $aJ$ et $bI$ commutent ( $I$ commute avec tout), donc le binôme de Newton s'applique :
pour $n \in \mathbb{N}$,
$A^{n} = (aJ + bI)^{n} = \sum_{k=0}^{n}\bigl(nk\bigr)a^{k}b^{n-k}J^{k} = b^{n}I + \sum_{k=1}^{n}\bigl(nk\bigr)a^{k}b^{n-k}3^{k-1}J.$

Or $\sum_{k=1}^{n}\bigl(nk\bigr)a^{k}b^{n-k}3^{k-1} = \frac{1}{3} \sum^{n}\bigl(nk\bigr)(3a)^{k}b^{n-k} = \frac{1}{3} \Bigl[\sum^{n}\bigl(nk\bigr)(3a)^{k}b^{n-k} - b^{n}\Bigr] = \frac{(3a + b)^{n} - b^{n}}{3}.$

$\frac{k=1 k=0}{n n}$
$\forall n \in \mathbb{N}, A = b I + \frac{\lambda^{n} - b^{n}}{3} J$ avec $\lambda = 3a + b$

Cohérence des deux méthodes. En reportant $A = aJ + bI$ dans le résultat de Q4.a),
$\alpha_{n}A + \beta_{n}I = \alpha_{n}aJ + (\alpha_{n}b + \beta_{n})I = \frac{\lambda^{n} - b^{n}}{3} J + b^{n}I,$

qui est bien l'expression obtenue ici. $\square$

**Commentaire du correcteur.** Deux pièges. (i) Le binôme de Newton exige la commutation :
la mentionner, même si elle est évidente ici. (ii) La formule $J^{k} = 3^{k-1}J$ est fausse pour $k = 0$
( $J^{0} = I /= 3^{-1}J$) : il faut sortir le terme $k = 0$ de la somme avant d'appliquer la formule, faute de
quoi le résultat est faux. L'énoncé demandant une réponse « sans le signe somme », s'arrêter à la
somme binomiale ne répond pas à la question.

## Exercice 2

$k \in$ I $\left[$ c $0$ i$,nn -\in 1\mathbb{N}\right]^{\ast}$,dé $P$ sig $=$ ne $a^{0}$ le $+$ s r $aa^{1}$ c $X$ ine $+$ s $n\cdot\cdot$-i $\cdot$ è $+$ me $as^{n-}d^{1}$ e $X$ l$'^{n}u^{-}n^{1}$ ité $\in$. O $\mathbb{R}[$ n $X$ v$]$ eeusttédtaebdliergré $n - 1$, et $\omega^{k} = e^{2ik\pi/n}$ pour

$(\ast) P(\omega_{1})P(\omega_{2})\cdot\cdot\cdot P(\omega_{n-1}) \in \mathbb{R}.$
### Q5

**Stratégie.** $1$, $j$, $j^{2}$ sont les trois racines cubiques de l'unité : leur somme est nulle (somme géométrique, ou somme des racines du polynôme $X^{3} -1$ dont le coefficient de $X^{2}$ est nul). Pour l'exemple,
on choisit $P = 1 + 2X + 3X^{2}$ et on développe le produit $P(j)P(j^{2})$ en réduisant systématiquement
les puissances de $j$ modulo $j^{3} = 1$.
**Rédaction.** Comme $j = e^{2i\pi/3} /= 1$ et $j^{3} = 1$, la somme géométrique donne

$1 + j + j^{2} = \frac{j^{3} - 1}{j - 1} = 0 =\Rightarrow 1 + j + j^{2} = 0$

Prenons $n = 3$ et $P = 1 + 2X + 3X^{2}$ : ses coefficients $1,2,3$ sont réels, tous non nuls et deux à
deux distincts, et $deg P = 2 = n - 1$. Ici $\omega_{1} = j$ et $\omega_{2} = j^{2}$. Avec $j^{3} = 1$, donc $j^{4} = j$ :

$P(j) = 1 + 2j + 3j^{2}, P(j^{2}) = 1 + 2j^{2} + 3j^{4} = 1 + 3j + 2j^{2}.$

Développons :

$P(j)P(j^{2}) = 1 \cdot 1 + 2j \cdot 2j^{2} + 3j^{2} \cdot 3j +(1 \cdot 3j + 2j \cdot 1 + 3j^{2} \cdot 2j^{2})+(1 \cdot 2j^{2} + 2j \cdot 3j + 3j^{2} \cdot 1),$
$\{ =_{1+4j^{3}}\}_{+}\{_{9j^{3}=14} \} \{ =_{3j+2j}\}_{+}\{_{6j^{4}=11j} \} \{ =_{2j^{2}+6j^{2}}\}_{+}\{_{3j^{2}=11j^{2}} \}$

d'où, avec $j + j^{2} = -1$,

$P(j)P(j^{2}) = 14 + 11(j + j^{2}) = 14 - 11 = 3.$

$P(\omega_{1})P(\omega_{2}) = 3 \in \mathbb{R}$ pour $P = 1 + 2X + 3X^{2}$

Le résultat $(\ast)$ est bien vérifié sur cet exemple. $\square$

**Commentaire du correcteur.** Trois consignes de l'énoncé sont à respecter scrupuleusement
sous peine de ne pas répondre à la question : degré exactement $2$, coefficients tous non nuls et tous
différents (un polynôme comme $1 + X + X^{2}$ ou $1 + X^{2}$ ne convient pas). Piège de calc l : $P(j^{2})$
$2 2 4 2 \frac{u}{j} 2$
s'obtient en remplaçant $X j$ , donc le terme $3X$ devient $3j = 3j$ et non $3j$ . Enfin $= j$ : le
$2 \frac{par}{P(j)} 2$
sperogdéuniétra $P$ li $($ s $j$ e$)P$ pa $($ s $j$ t$)$ el $=$ le $P$ qu $(j$ e$)$ lle à $n=$ qu $\vert P$ el $($ c $j$ o$)$ n $\vert$ queset. même un réel positif, remarque valable ici mais qui ne
### Q6

**Stratégie.** $XI_{n}-J$ n'a que deux coefficients non nuls sur sa première colonne : un développement
selon cette colonne fait apparaître deux mineurs triangulaires, dont les déterminants sont immédiats.
**Rédaction.** La matrice $J$ est définie par $J_{i,i+1} = 1$ pour $1 \leqslant i \leqslant n - 1$, $J_{n,1} = 1$, tous les autres
coefficients étant nuls.
Le cas $n = 1$ est immédiat : $J = (1)$ et $\chi_{J} = X - 1 = X^{1} - 1$. Supposons $n \geqslant 2$ et posons
$M = XI_{n} - J$, de sorte que $\chi_{J} = detM$ (convention $\chi_{J} = det(XI_{n} - J)$, polynôme unitaire). La
première colonne de $M$ a pour seuls coefficients non nuls $M_{1,1} = X$ et $M_{n,1} = -1$. Le développement
du déterminant selon la première colonne donne

$detM = X \Delta_{1,1} + (-1) \cdot (-1)^{n+1}\Delta_{n,1},$

où $\Delta_{i,1}$ est le mineur obtenu en supprimant la ligne $i$ et la colonne $1$.

— $\Delta_{1,1}$ est le déterminant de la sous-matrice des lignes et colonnes $2,...,n$ : elle porte $X$ sur sa
diagonale et $-1$ sur sa sur-diagonale, elle est triangulaire supérieure, donc $\Delta_{1,1} = X^{n-1}$.
— $\Delta_{n,1}$ est le déterminant de la sous-matrice des lignes $1,...,n - 1$ et des colonnes $2,...,n$. Son
coefficient d'indice $(i,j^{\prime})$ (où $j^{\prime} = j - 1$ repère la colonne $j$) vaut $M_{i,j}\prime_{+1}$, c'est-à-dire $-1$ si
$j^{\prime} = i$ et $X$ si $j^{\prime} = i - 1$ : elle est triangulaire inférieure de diagonale constante égale à $-1$, donc
$\Delta_{n,1} = (-1)^{n-1}$.

Par conséquent

$\chi_{J} = X \cdot X^{n-1} + (-1)^{n+2}(-1)^{n-1} = X^{n} + (-1)^{2n+1} = X^{n} - 1.$

$\chi_{J} = X^{n} - 1$

**Remarque.** Vérification indépendante : pour $n = 3$, $M = \left(\left(-X01 -X01 -X01\right)\right)$ et la règle de Sarru $\square$ s

donne $detM = X^{3} - 1$.

**Commentaire du correcteur.** Le piège est le signe : le cofacteur associé à la position $(n,1)$ vaut
$(-1)^{n+1}$, et le coefficient lui-même vaut $-1$; c'est le produit des deux, multiplié par $\Delta_{n,1} = (-1)^{n-1}$,
qui donne $-1$ pour toute parité de $n$. Une vérification sur $n = 2$ ou $n = 3$ coûte deux lignes et
sécurise la réponse. Autre voie acceptable : constater que les $n$ vecteurs $V = (1,\omega_{k},...,\omega_{k}^{n-1})$ sont
des vecteurs propres associés aux $n$ valeurs distinctes $\omega_{k}$, donc que $\chi_{J} =\prod^{t k n-1}_{k=0}(X - \omega_{k}) = X^{n} - 1$;

il faut alors justifier que ces valeurs propres épuisent le spectre, ce que fait leur nombre.
### Q7

**Stratégie.** $J$ est la matrice d'une permutation circulaire : $J^{k}$ décale les indices de colonnes de $k$
crans modulo $n$. Il suffit donc de repérer la position des coefficients de $P(J) = \sum_{k} a_{k}J^{k}$.

**Rédaction.** Les coefficients de $J$ s'écrivent $J_{i,j} = 1$ si $j \equiv i + 1 [n]$, et $0$ sinon. Une récurrence
immédiate sur $k$ donne alors, pour tout $k \in \mathbb{N}$,

$(J_{k})_{i,j} = \Bigl\{1$ si $j \equiv i + k [n],$

$0$ sinon,

(l'hérédité résulte de $(J^{k+1})_{i,j} = \sum_{\ell}(J^{k})_{i,\ell}J_{\ell,j}$, où un seul terme est non nul, celui d'indice $\ell \equiv i+k$,
et il vaut $1$ exactement lorsque $j \equiv \ell + 1 \equiv i + k + 1$).
coloPnonuer $jk\equiv\in i +\left[0k,n[n-]$. $1$ E $\right]$ nfisxoém, mchaanqtu, e ligne de $J^{k}$ contient donc un unique coefficient non nul, en

$\bigl(P(J)\bigr)_{i,j} = \sum_{k=0}^{n-1}a_{k} (J^{k})_{i,j} = a_{(j-i) mod n},$

pldiug'unisneqeu(c $i$'ua $=$ sne $1$ sv)eeuerlsstilnaadidnicrseoii $(k$ t $ae_{0}\in$:$,a$ c $\left['_{1}0$ e$,,$ s$.n$ t$..$ e$-,$ x $a$ a $1_{n}$ c $\right]_{-}$ te $v_{1}$ mé$)$,reiefintetpl $j$ aas $\equiv$ msea $i$ rt $+$ driec $k$ ela $[An$ l$]$ i,dgneàels' $i$ éanvàoolniarcé $k$ li.g $=$ ne $(ij+-1i)$ d $m$ éc $o$ a $d$ le $n$ l.esLcaopeffirecmieinèrtes

$A = P(J)$

$\square$

**Commentaire du correcteur.** Contrôle utile sur la dernière ligne : la formule donne $A_{n,j} =$
$a_{(j-n) mod n} = a_{j mod n}$, soit $(a_{1},a_{2},...,a_{n-1},a_{0})$, ce qui est bien la dernière ligne écrite par l'énoncé.
Attention au sens du décalage : avec la convention $J_{i,i+1} = 1$ c'est $J$ (et non $J^{-1} =^{t}J$) qui produit
le décalage vers la droite ; l'autre convention conduirait à $A =^{t}P(J)$, matrice différente en général.

### Q8

**Stratégie.** $J^{n} = I_{n}$ fournit le polynôme annulateur $X^{n} - 1$, scindé à racines simples sur $\mathbb{C}$ : $J$
est diagonalisable, et Q6 identifie son spectre. Comme $A = P(J)$, la même base propre convient et
les valeurs propres deviennent les $P(\omega_{k})$.
**Rédaction.** D'après la formule de Q7, $(J^{n})_{i,j} = 1$ si et seulement si $j \equiv i+n \equiv i [n]$, c'est-à-dire
$J^{n} = I_{n}$. Le polynôme $X^{n} - 1$ annule donc $J$, et

$X^{n} - 1 = \prod_{k=0}^{n-1}(X - \omega_{k})$

est scindé sur $\mathbb{C}$ à racines simples (les $\omega_{k}$, $0 \leqslant k \leqslant n - 1$, sont deux à deux distincts). Donc $J$ est
diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$; et d'après Q6, $\chi_{J} = X^{n} - 1 = \prod_{k}(X - \omega_{k})$, si bien que chaque $\omega_{k}$ est
valeur propre simple. Il existe donc $Q \in GL_{n}(\mathbb{C})$ telle que

$Q^{-1}JQ = \Delta := diag(\omega_{0},\omega_{1},...,\omega_{n-1}) = diag\bigl(1,e^{2i\pi/n},...,e^{2i(n-1)\pi/n}\bigr)$

(un choix possible de colonnes de $Q$ est $V_{k} =^{t}(1,\omega_{k},...,\omega_{k}^{n-1})$).

Comme $A = P(J)$ (Q7) et que $J = Q\Delta Q^{-1}$, on a $J^{m} = Q\Delta^{m}Q^{-1}$ pour tout $m$, donc par
linéarité $A = P(J) = QP(\Delta)Q^{-1}$, et $P(\Delta)$ est diagonale de coefficients $P(\omega_{k})$ :

$Q^{-1}AQ = diag\bigl(P(\omega_{0}),P(\omega_{1}),...,P(\omega_{n-1})\bigr)$

En particulier $A$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C})$ et $\chi_{A} = \prod^{n-1}_{k=0} \bigl(X - P(\omega_{k})\bigr)$. $\square$

**Commentaire du correcteur.** Deux précautions. (i) La diagonalisation de $J$ a lieu dans
$\mathcal{M}_{n}(\mathbb{C})$ et non dans $\mathcal{M}_{n}(\mathbb{R})$ : pour $n \geqslant 3$, $X^{n} - 1$ n'est pas scindé sur $\mathbb{R}$ et $J$ n'y est pas diagonalisable. (ii) Les $P(\omega_{k})$ ne sont pas nécessairement deux à deux distincts : $A$ est diagonalisable,
mais ses valeurs propres peuvent être multiples (par exemple $P = X^{n-1} + ...$ constant sur plusieurs $\omega_{k}$). L'écriture $\chi_{A} = \prod_{k}(X -P(\omega_{k}))$ reste valable, comme produit de facteurs éventuellement
répétés.
### Q9

**Stratégie.** Q8 donne $\chi_{A} = \prod^{n-1}_{k=0}(X - P(\omega_{k}))$, où le facteur $k = 0$ vaut $X - P(1)$. Pour isoler
le produit sur $k \geqslant 1$ en restant dans le réel, on ne divise pas par $P(1)$ (qui peut être nul) : on
factorise géométriquement, en remarquant que $u =^{t}(1,...,1)$ est un vecteur propre réel de $A$ et que
l'hyperplan $H = \{x \in \mathbb{R}^{n} : x_{1} + \cdot\cdot\cdot + x_{n} = 0\}$, lui aussi réel, est stable par $A$. Le déterminant de
l'endomorphisme induit sur $H$ est alors un réel, et c'est précisément le produit cherché.
**Rédaction.** Le cas $n = 1$ est trivial (produit vide, égal à $1 \in \mathbb{R}$); supposons $n \geqslant 2$.

cl'heanctÉuietnarp $($ de $j$ e1s$-$: $ai$ d$)$ ee $m$ uxx $o$ a $d$ rcet $n$ leamtdieoéncntrsitudneuensoefomfiosm,iseec.thDial'qaeunpervèéasléQdme7e,mn $A$ t $ê^{i}m^{,}d^{j}$ ee $=\left[$ d $0a$ e$,^{(}n^{j}c^{-}$ h$-^{i}a^{)}$ q $1^{m}$ u $\right]^{o}e^{d}$: $c^{n}$ coh.lÀaoqn $i$ unfieex.liéAg,nvloeecrds $u$ qeu $=A$ e $j_{t}$ c $($ od $1$ né$,$ tc $1$ ir$,$ ei$.$ nt$.$ t $\left[.1$ d$,,1$ o $n)$ n $\right]$ c:,

$k$

$Au = P(1)u$ et $tAu = P(1)u,$ où $P(1) = \sum_{k=0}^{n-1}a_{k}.$

Étape 2 : un hyperplan réel stable. Posons $H = \{x \in \mathbb{R}^{n} : tux = 0\}$; c'est le noyau de la forme
linéaire non nulle $x \mapsto^{t}ux$, donc un hyperplan réel de dimension $n - 1$. Pour $x \in H$,

$tu(Ax) = (^{t}Au)^{\top}x = P(1)^{t}ux = 0,$

donc $Ax \in H$ : $H$ est stable par $A$. Par ailleurs $tuu = n /= 0$, donc $u \in/ H$ et $\mathbb{R}^{n} = Vect(u) \oplus H$.

Étape 3 : forme réduite réelle. Soit $(u_{1},...,u_{n-1})$ une base réelle de $H$ ; alors $\mathcal{B} = (u,u_{1},...,u_{n-1})$
est une base de $\mathbb{R}^{n}$ et, puisque $Au = P(1)u$ et $Au_{j} \in H$, la matrice de $A$ dans $\mathcal{B}$ est diagonale par
blocs : $Mat_{\mathcal{B}}(A) = \bigl(P0(1) M0 \bigr), M \in \mathcal{M}_{n-1}(\mathbb{R}).$

Le polynôme caractéristique étant invariant par changement de base, $\chi_{A} = (X - P(1))\chi_{M}$, avec
$\chi_{M} \in \mathbb{R}[X]$ car $M$ est réelle.
Étape 4 : identification. D'après Q8, $\chi_{A} = \prod^{n-1}_{k=0}(X - P(\omega_{k}))$, et $\omega_{0} = 1$. Donc, dans $\mathbb{C}[X]$,

$(X - P(1))\chi_{M} = (X - P(1))\prod_{k=1}^{n-1}\bigl(X - P(\omega_{k})\bigr).$

$\mathbb{C}[X]$ est intègre et $X - P(1) /= 0$ : on peut simplifier, d'où $\chi_{M} = \prod^{n-1}_{k=1}(X - P(\omega_{k}))$. En évaluant
en $0$ :
$\chi_{M}(0) = \prod_{k=1}^{n-1}\bigl( - P(\omega_{k})\bigr) = (-1)\prod_{k=1}^{n-1 n-1}P(\omega_{k}),$

et $\chi_{M}(0) \in \mathbb{R}$ puisque $\chi_{M} \in \mathbb{R}[X]$. Par conséquent

$\prod_{k=1}^{n-1}P(\omega_{k}) = (-1)^{n-1}\chi_{M}(0) = detM \in \mathbb{R}$

ce qui est exactement le résultat $(\ast)$. $\square$

**rque.** érification directe, indépendante de tout l'exercice : $P$ étant à coefficients réels,
$d^{\frac{Rema}{P(\omega_{k})}}$ uit est $=$ do $P$ n $(c^{\frac{V}{k}}\omega$ le$)$ p $=$ rod $P$ u $($ i $\omega t^{n}l^{-}u^{k}$ i-$)$ m, êemt e $k$, $\mapsto$ qui $n$ es$-$ t a $k$ inessitruéenle. Sinuvroll'uetxieomnpdlee d $\left[1$ e$,$ Q $n$ 5$-$, $d1e\right]t$. $M$ Levcaountjubgieuné $3$ d.u pro-

$Im$
$\omega_{2} \omega_{1}$

$\omega_{0} = 1$
$\omega_{3} = -1$
$Re$

$\omega_{4} \omega_{5}$

**Figure 2** – Cas $n = 6$ : les racines $n$-ièmes de l'unité. Le produit $(\ast)$ porte sur $k = 1,...,n - 1$
et exclut $\omega_{0} = 1$ (entouré). Les pointillés relient les couples conjugués $\omega_{k}$ et $\omega_{n-k}$, dont les images
par $P$ sont conjuguées : c'est cet appariement qui rend le produit réel. Pour $n$ pair, la racine réelle
$\omega_{n/2} = -1$ est son propre conjugué, et $P(-1)$ est réel.

**Commentaire du correcteur.** Le raccourci tentant est : « $detA = \prod^{n-1}_{k=0} P(\omega_{k})$ est réel car $A$
est réelle, et $P(1)$ est réel, donc le quotient l'est aussi ». Il suppose $P(1) /= 0$, hypothèse que rien
ne garantit — prendre $n = 3$ et $P = 1 + X - 2X^{2}$, pour lequel $P(1) = 0$ : le produit $P(j)P(j^{2})$
vaut alors $9$, mais l'argument par quotient ne permet pas de le voir. Si l'on tient à cette voie, il faut
traiter à part le cas $P(1) = 0$ (par exemple par l'argument de conjugaison de la remarque ci-dessus)
et le dire.

## Problème

Note de lecture. La lettre $n$ désigne dans le problème à la fois le degré fixé de $F = \mathbb{R}_{n}[X]$ (questions
Q11, Q13, Q18) et l'indice courant des fonctions $h_{n}$, $L_{n}$ (questions Q14 à Q20). Nous conservons la
notation de l'énoncé, en précisant à chaque fois lequel des deux rôles $n$ joue.
### Q10 — Question de cours

**Q10.a)**

**Stratégie.** L'énoncé définit $p_{F}(x)$ comme l'unique vecteur de $F$ tel que $x-p_{F}(x) \in F^{\perp}$. Il suffit
dpoanrcl'udneivciétréifiaedrmqiusee.le vecteur candidat $y = \sum_{i}\langle x \vert e_{i}\rangle e_{i}$ possède ces deux propriétés, et de conclure

**Rédaction.** Soit $x \in E$ et $y = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle e_{i}$. Comme combinaison linéaire des $e_{i}$, $y \in F$.

Soit $j \in \left[0,n\right]$. Par bilinéarité du produit scalaire et orthonormalité de la base ( $\langle e_{i} \vert e_{j}\rangle = \delta_{i,j}$) :

$\langle x - y \vert e_{j}\rangle = \langle x \vert e_{j}\rangle - \sum_{i=0}^{n}\langle x \vert e_{i}\rangle\langle e_{i} \vert e_{j}\rangle = \langle x \vert e_{j}\rangle - \langle x \vert e_{j}\rangle = 0.$

Le vecteur $x - y$ est donc orthogonal à tous les vecteurs de la famille $(e_{0},...,e_{n})$, qui engendre $F$ ;
par bilinéarité, il est orthogonal à tout élément de $F$, soit $x - y \in F^{\perp}$. Ainsi $y \in F$ et $x - y \in F^{\perp}$ :
par l'unicité contenue dans la définition,

$p_{F}(x) = \sum_{i=0}^{n}\langle x \vert e_{i}\rangle e_{i}$

$\square$

**Q10.b)**

**Stratégie.** Deux applications du théorème de Pythagore : l'une sur la décomposition $x = p_{F}(x)+$
$(x - p_{F}(x))$, l'autre sur la famille orthonormale $(e_{i})$.
vect **R** eu **é** r **d** s **a** $p$ **ct** e **i** t **o** $x$ **n.**$-$ P $p$ ossoonnst o $p$ r $=$ tho $pg^{F}$ o $($ n $x$ a$)$ u.xP.aLredtéhfiénoirtèiomne $p$ de $\in$ P $F$ ytehta $x$ go$-$ re $p$ a $\in$ pp $F$ li $q^{\perp}$ u,édàon $x$ c $=\langle pp\vert+x(-x -p\rangle p=)$ d $0$ o:nnlees

$\Vert x\Vert^{2} = \Vert p\Vert^{2} + \Vert x - p\Vert^{2} \geqslant \Vert p\Vert^{2},$

puisque $\Vert x - p\Vert^{2} \geqslant 0$. D'où
$\Vert p_{F}(x)\Vert^{2} \leqslant \Vert x\Vert^{2}$

Par ailleurs, la famille $(e_{i})_{0\leqslant i\leqslant n}$ étant orthonormale, le théorème de Pythagore (version à $n + 1$
termes, obtenue par récurrence) appliqué à $p = \sum_{i}\langle x \vert e_{i}\rangle e_{i}$ donne

$\Vert p\Vert^{2} = \sum_{i=0}^{n}\bigl\langle x \vert e_{i}\bigr\rangle^{2}\Vert e_{i}\Vert^{2} = \sum_{i=0}^{n}\bigl\langle x \vert e_{i}\bigr\rangle^{2}.$

En combinant avec l'inégalité précédente :

$\sum_{i=0}^{n}\bigl\langle x \vert e_{i}\bigr\rangle^{2} \leqslant \Vert x\Vert^{2}$

$\square$

$x$

$x - p_{F}(x) \in F^{\perp}$
$e_{0}$

$p_{F}(x)$
$O$

$e1 F$

**Figure 3** – Projeté orthogonal de $x$ sur $F$ : $p_{F}(x) \in F$ et $x-p_{F}(x) \in F^{\perp}$. Le théorème de Pythagore
dans le triangle rectangle donne $\Vert p_{F}(x)\Vert \leqslant \Vert x\Vert$, d'où l'inégalité de Bessel.

**Commentaire du correcteur.** Question de cours : elle doit être rédigée sans une hésitation.
Deux points sont réellement notés. (i) En a), il faut dire pourquoi l'orthogonalité à chaque $e_{j}$ entraîne
l'orthogonalité à $F$ tout entier (la famille engendre $F$, et le produit scalaire est linéaire à droite); et
invoquer l'unicité, sinon on n'a prouvé qu'une implication. (ii) En b), l'orthogonalité de $p$ et $x - p$
n'est pas gratuite : elle vient de $p \in F$ et $x - p \in F^{\perp}$. Écrire $\Vert x\Vert^{2} = \Vert p\Vert^{2} + \Vert x - p\Vert^{2}$ sans le justifier
revient à supposer ce qu'on démontre.
### Q11

ddoonm **S** tin **t** l' **r** aé **a** tni **t** oo **é** nn **g** c **i** pé **e** o**.** guaLrr'ali'nnitnéigttéagll'iritnaétbéi $\vert$ gl $a$ irt $b$ aé $\vert$ bd $\leqslant$ ileité $f^{\frac{a^{2}+b^{2}}{2}}$. $g e^{-t}$ v:ielnetpdroududiétveselopmpaejmoreentpadr'uunnecasorrmé.mEelldeesdeertuxenfosunictteiodnes

**Rédaction.** Soit $(a,b) \in \mathbb{R}^{2}$. On a $\bigl(\vert a\vert - \vert b\vert\bigr)^{2} \geqslant 0$, soit $a^{2} + b^{2} - 2\vert a\vert\vert b\vert \geqslant 0$, c'est-à-dire

$\vert ab\vert = \vert a\vert\vert b\vert \leqslant \frac{a^{2} + b^{2}}{2}$

Soient maintenant $f,g \in E$. La fonction $\varphi : t \mapsto f(t)g(t)e^{-t}$ est continue sur $I = [0,+\infty[$
comme produit de fonctions continues. Pour tout $t \in I$, l'inégalité précédente appliquée à $a = f(t)$
et $b = g(t)$, multipliée par $e^{-t} > 0$, donne

$\vert\varphi(t)\vert = \vert f(t)g(t)\vert e^{-t} \leqslant \frac{1}{2}\Bigl(f(t)^{2}e^{-t} + g(t)^{2}e^{-t}\Bigr).$

Or $t \mapsto f(t)^{2}e^{-t}$ et $t \mapsto g(t)^{2}e^{-t}$ sont intégrables sur $I$ par définition de $E$, donc leur demi-somme
l'est aussi (l'ensemble des fonctions intégrables sur $I$ est un espace vectoriel). Par le théorème de
comparaison pour les fonctions continues positives, $\vert\varphi\vert$ est intégrable sur $I$, c'est-à-dire :

$\forall(f,g) \in E^{2}, t \mapsto f(t)g(t)e^{-t}$ est intégrable sur $I$

$\square$

est **C** un **o** e **m** p **m** ro **e** p **n** ri **t** é **a** t **i** é **re** de **d** l **u** a **c** v **o** a **r** le **r** u **e** r **ct** a **e** b **u** so **r.** luLea. Cm'aesjotrpartéiocnisédmoietnptoproteurrqsuuroi $\vert\varphi$ l' $\vert$ é,neotnncoénfasiutra $\varphi$ pp:alr'ianîttéregr $\vert$ a $a$ b $b$ i $\vert$ liteét

non $ab$ en Q11 — la version sans valeur absolue, $ab \leqslant \frac{a^{2}+b^{2}}{2}$, est vraie mais insuffisante ici.
### Q12

**Stratégie.** $E$ est une partie de l'espace vectoriel $\mathcal{C}(I,\mathbb{R})$ : on montre que c'est un sous-espace
vectoriel, la stabilité par combinaison linéaire reposant sur le développement de $(f + \lambda g)^{2}$ et sur

Q11 pour le double produit. Le caractère de produit scalaire se vérifie ensuite point par point, la
définition venant du théorème sur les fonctions continues positives d'intégrale nulle.
**Rédaction.** $E$ est un espace vectoriel. $E$ est inclus dans l'espace vectoriel $\mathcal{C}(I,\mathbb{R})$ des fonctions
continues de $I$ dans $\mathbb{R}$, et contient la fonction nulle. Soient $f,g \in E$ et $\lambda \in \mathbb{R}$. La fonction $f +\lambda g$ est
continue sur $I$, et pour tout $t \in I$ :
$\bigl(f(t) + \lambda g(t)\bigr)^{2}e^{-t} = f(t)^{2}e^{-t} + 2\lambda f(t)g(t)e^{-t} + \lambda^{2}g(t)^{2}e^{-t}.$

Les deux termes extrêmes sont intégrables sur $I$ (définition de $E$) et le terme central l'est d'après
Q11; une combinaison linéaire de fonctions intégrables l'étant aussi, $t \mapsto (f+\lambda g)^{2}(t)e^{-t}$ est intégrable
sur $I$ et $f + \lambda g \in E$. Donc $E$ est un sous-espace vectoriel de $\mathcal{C}(I,\mathbb{R})$ : c'est un $\mathbb{R}$-espace vectoriel.

$\langle \vert \rangle$ est un produit scalaire. L'application est bien définie sur $E \times E$ d'après Q11. Elle est :

— symétrique : $f(t)g(t) = g(t)f(t)$;
— bilinéaire : par linéarité de l'intégrale sur les fonctions intégrables — pour $f_{1},f_{2},g \in E$ et $\lambda \in \mathbb{R}$,
l $g$ e $\rangle$ s $+$ tr $\lambda$ o $\langle$ is $f$ fo $\vert$ n $g$ c $\rangle$ t;iolanslin $f_{1}$ é $g$ a $e$ r $i^{-}t^{t}$ é, à $f_{2}$ d $g$ r $eo^{-}$ i $t^{t}$ eest'e $($ n $fs_{1}$ u $+$ it p $\lambda$ a $fr_{2})$ s $g$ y $em^{-}é^{t}$ tsroien;t intégrables, et $\langle f_{1} + \lambda f_{2} \vert g\rangle = \langle f_{1} \vert$

$2$
—— pddoé'isfininttiéivegera::les $\langle$ i $f$ n $\langle$ u $\vert f$ l $f$ le $\rangle\vert$; $=f$ d' $\rangle$ a $\int^{+\infty}^{0}$ p $=$ rès $0f$,le $($ l $t$ at$)h^{2}$ éf $e$ o $o^{-}$ n $r^{t}$ èc $d$ mt $t$ ioe $\geqslant$ ndu $0t$ cc $\mapsto$ oaurr $f$ ls',i $($ n $t$ e$)$ t $l^{2}$ éle $eg^{-}$ rea $s^{t}$ tnedidsetenecstotiqnputioensmuiteei,fn;tpnousiltleivseuret $I$.inCtoémgrmabele $e_{-}s_{t}$ u $>$ r $I0$,,

on en déduit $f(t)^{2} = 0$ puis $f(t) = 0$ pour tout $t \in I$, soit $f = 0$.

$E$ est un $\mathbb{R}$-espace vectoriel et $\langle f \vert g\rangle = \int_{0}^{+\infty} f(t)g(t)e^{-t}dt$ y est un produit scalaire

$\square$

**Commentaire du correcteur.** L'axiome qui coûte des points est le caractère défini. Il exige
les trois hypothèses du théorème — continuité, positivité, intégrale nulle — et la continuité de $f$ y
est essentielle : sans elle, la conclusion tombe. Deuxième point de méthode : montrer que $E$ est un
sous-espace d'un espace vectoriel connu est bien plus court que de vérifier les huit axiomes.
### Q13

**Stratégie.** Il suffit de montrer $F \subset E$, l'inclusion étant déjà une inclusion de sous-espaces d'un
même espace de fonctions. L'intégrabilité de $P(t)^{2}e^{-t}$ est un cas d'école de croissances comparées.
**Rédaction.** Soit $P \in \mathbb{R}_{n}[X]$, identifié à sa fonction polynomiale. Elle est continue sur $I$. La
fonction $t \mapsto P(t)^{2}e^{-t}$ est continue sur $I$, et par croissances comparées

$t^{2} P(t)^{2}e^{-t} -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$ donc $P(t)^{2}e^{-t} t_{\rightarrow}=_{+\infty} o\bigl(\frac{1}{t^{2}}\bigr).$

spCuoorsmi $[$ t $0$ miv$,$ e $1$ e,$]$. $t$ eFl $\mapsto$ leinea $1$ sl$/$ te $t$ m $i^{2}$ netenésgttr $t$ ainb $\mapsto$ tléeg $P$ sru $($ a $t$ rb$)$ l $[_{2}$ e $1e,_{-}$ s $+u_{t}\infty$ res $\left[$ t $1$;$,$ ie $+$ nltl $\infty$ éege $[$ rsa(tbidnleteéspgulrurasl $I$ ecoedtnet $P$ iRnu $\in$ ieem $E$ sau.nrnle, s $\alpha$ eg $=$ me $2$ n $>$ t $[01,$) $1]$ e,tdqounec i $P$ n $t^{2}$ é $eg^{-}r^{t}$ abeslet

Ainsi $F = \mathbb{R}_{n}[X] \subset E$. Or $F$ est un sous-espace vectoriel de l'espace des fonctions de $I$ dans $\mathbb{R}$
(image de $\mathbb{R}_{n}[X]$ par l'application linéaire « fonction polynomiale associée »), et $F \subset E$ : donc

$F = \mathbb{R}_{n}[X]$ est un sous-espace vectoriel de $E,$ de dimension $n + 1$

La dimension vaut $n+1$ car l'application $P \mapsto P$ est injective : un polynôme dont la fonction associée
s'annule sur $I$, ensemble infini, est le polynôm $\widetilde{e}$ nul. $\square$

**Commentaire du correcteur.** Deux automatismes à afficher : la croissance comparée « exponentielle contre polynôme » est le seul argument recevable pour l'intégrabilité en $+\infty$, et il faut
la formuler comme une comparaison à une fonction intégrable de référence; le comportement en $0$
n'est pas un problème (continuité sur un segment), mais l'omettre entièrement laisse l'intervalle $I$
incomplètement traité.

### Q14

**Q14.a)**

**Stratégie.** $h_{n}$ est un produit de deux fonctions de classe $\mathcal{C}^{\infty}$ dont les dérivées successives sont
$(p)$
connues : la formule de Leibniz donne directement $hn$ .
**Rédaction.** Posons $u(x) = x^{n}$ et $v(x) = e^{-x}$, de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, avec

$u^{(k)}(x) = \frac{n!}{(n - k)!} x^{n-k} (0 \leqslant k \leqslant n), v^{(m)}(x) = (-1)^{m}e^{-x}.$

Soit $p \in \mathbb{N}$ avec $p \leqslant n$. La formule de Leibniz appliquée à $h_{n} = uv$ donne

$\forall x \in \mathbb{R}, h_{n}^{(p)}(x) = \sum_{k=0}^{p}\bigl(kp\bigr)u^{(k)}(x)v^{(p-k)}(x) = e\sum_{k=0}^{p -x}(-1)^{p-k}\bigl(kp\bigr)\frac{n!}{(n - k)!} x^{n-k}$

(tous les termes ont un sens car $k \leqslant p \leqslant n$).
Si $p < n$ : dans chaque terme de la somme, l'exposant $n-k$ vérifie $n-k \geqslant n-p \geqslant 1$, donc $x^{n-k}$
s'annule en $x = 0$. Par conséquent

$p < n =\Rightarrow h_{n}^{(p)}(0) = 0$

$\square$

$(n)$
**Remarque.** Pour $p = n$, le terme $k = n$ est constant et vaut $n!$ : $hn (0) = n!$, donc $L_{n}(0) = 1$.

**Q14.b)**

**Stratégie.** On prend $p = n$ dans la formule précédente : le facteur $e^{-x}$ est exactement compensé
par le $e^{x}$ de la définition de $L_{n}$, ce qui laisse un polynôme. Un changement d'indice le met sous
forme réduite.
**Rédaction.** Avec $p = n$ dans Q14.a) et $L_{n}(x) = \frac{e^{x}}{n!}hn (x)$ :
$(n)$

$L_{n}(x) = \frac{1}{n!} \sum_{k=0}^{n}(-1)^{n-k}\bigl(nk\bigr)\frac{n!}{(n - k)!} x^{n-k} = \sum_{k=0}^{n}(-1)^{n-k}\bigl(nk\bigr)\frac{x^{n-k}}{(n - k)!}.$

Le changement d'indice $m = n - k$, avec $\bigl(_{n-m}^{n}\bigr) = \bigl(_{m}^{n}\bigr)$, donne

$L_{n} = \sum_{m=0}^{n}(-1)^{m}\bigl(mn\bigr)\frac{X^{m}}{m!} \in \mathbb{R}[X]$

C'est une combinaison linéaire à coefficients réels de $1,X,...,X^{n}$, donc $L_{n} \in \mathbb{R}[X]$ (et même $L_{n} \in$
$\mathbb{R}_{n}[X] = F$). Le coefficient de $X^{n}$ vaut $(-1)^{n}\bigl(_{n}^{n}\bigr)\frac{1}{n!} = \frac{(-1)^{n}}{n!} /= 0$, donc

$deg L_{n} = n,$ coefficient dominant $= \frac{(-1)^{n}}{n!}$

Les premiers polynômes sont $L_{0} = 1$, $L_{1} = 1 - X$, $L_{2} = 1 - 2X + \frac{X^{2}}{2}$, $L_{3} = 1 - 3X + \frac{3X^{2}}{2} - \frac{X^{3}}{6}$. $\square$

$L_{n}(t)$
$2$

$1$

$\frac{t}{1 2 3 4 5 6 7}$
$8$
$L_{0}$
$-1 L_{1}$
$L_{2}$
$-2 L_{3}$

**Figure 4** – Les quatre premiers polynômes de Laguerre sur $[0,8]$. Tous valent $1$ en $0$ (remarque de
Q14.a); on lit sur la figure que $L_{1}$, $L_{2}$ et $L_{3}$ ont respectivement $1$, $2$ et $3$ racines dans $]0,+\infty[$. C'est
la famille dont Q16 et Q17 montrent qu'elle est orthonormale pour $\langle P \vert Q\rangle = \int^{+\infty}_{0} PQe^{-t}dt$.

**Commentaire du correcteur.** Le calcul de $u^{(k)}$ est la source d'erreurs : $\frac{d^{k}}{dx^{k}}x^{n} = n(n -$
$1)\cdot\cdot\cdot(n - k + 1)x^{n-k} = \frac{n!}{\left(^{n-k}\right)^{!}}x^{n-k}$, valable seulement pour $k \leqslant n$ (au-delà la dérivée est nulle).
Ne pas oublier le facteur $-1 p^{-k}$ de la dérivée de $e^{-x}$ : c'est lui qui donne le signe du coefficient
dominant. Enfin, « préciser le degré » impose de vérifier que le coefficient dominant est **non nul**, ce
que garantit $1/n! /= 0$.
### Q15

**R** $e_{(}m_{n)}$ **arque préalable sur l'én** $o_{(}n_{n}c_{)}$ **é.** $L_{-}e_{t}$ crochet $\langle \vert \rangle$ défini en Q12 porte le poids $e^{-t}$. Pris à la lettre,
$\langle g \vert hn \rangle$ désignerait $\int^{+\infty}_{0} g(t)h (t)e dt$, $e_{-}t_{2t}$ aucune relation du type demandé ne $\prime$ pourrait tenir :
pour $n = 1$ et $g = 1$, on aurait $\int^{n +\infty}_{0}(1 - t)e dt = \frac{1}{2} - \frac{1}{4} = \frac{1}{4} /= 0$ alors que $\int^{+\infty}_{0} g (t)h_{1}(t)dt = 0$.

La seule lecture compatible avec la seconde moitié de la question — et celle que nous adoptons, en
le signalant — est l'intégrale **sans** poids

$\langle g \vert h_{n}^{(n)}\rangle := \int_{0}^{+\infty} g(t)h_{n}^{(n)}(t)dt,$

$-t (n) -t$
q $u_{(n}i_{)}$ est exactement $n!\langle g \vert L_{n}\rangle$ puisque $L_{n}(t)e = hn (t)/n!$ : le poids $e$ est déjà contenu dans
$hn$ .
**Stratégie.** On transfère les $n$ dérivations de $h_{n}$ vers $g$ par $n$ intégrations par parties. Les termes
de bord s'annulent en $0$ grâce à Q14.a) et en $+\infty$ par croissances comparées. La seconde formule
$(n) -t$
s'en déduit en remplaçant $hn$ par $n!L_{n}e$ .
**Rédaction.** Soit $g \in \mathbb{R}[X]$ et $n \in \mathbb{N}$. Toutes les fonctions rencontrées sont de la forme $t \mapsto$
$R(t)e^{-t}$ avec $R$ polynomiale (Q14.a), donc toutes les intégrales écrites convergent (même argument
de croissances comparées qu'en Q13).
Montrons par récurrence sur $p \in \left[0,n\right]$ la propriété

$\mathcal{P}(p) : \int_{0}^{+\infty} g(t)h_{n}^{(n)}(t)dt = (-1)\int_{0}^{+\infty p} g^{(p)}(t)h_{n}^{(n-p)}(t)dt.$

$(p) (n-p-1)$
$\mathcal{P}(0)$ est immédiate. Supposons $\mathcal{P}(p)$ vraie pour un $p \leqslant n-1$. Les fonctions $g$ et $hn$ sont de
classe $\mathcal{C}^{1}$ sur $[0,A]$; une intégration par parties donne

$\int_{0}^{A} g^{(p)}(t)h_{n}^{(n-p)}(t)dt = \Bigl[g^{(p)}(t)h_{n}^{(n-p-1)}(t)\Bigr]_{0}^{A} - \int_{0}^{A} g^{(p+1)}(t)h_{n}^{(n-p-1)}(t)dt.$

$(n-p-1)$
Or $n - p - 1 < n$ et $n - p - 1 \geqslant 0$, donc $hn (0) = 0$ d'après Q14.a) : le terme de bord en $0$ est
$(p) (n-p-1) -A$
nul. Et $g (A)hn (A)$ est de la forme $R(A)e$ avec $R$ polynomiale, donc tend vers $0$ quand
$A \rightarrow +\infty$. Les deux intégrales convergeant, un passage à la limite $A \rightarrow +\infty$ donne

$\int_{0}^{+\infty} g^{(p)}h_{n}^{(n-p)} = -\int_{0}^{+\infty} g^{(p+1)}h_{n}^{(n-p-1)},$

d'où $\mathcal{P}(p + 1)$. La propriété $\mathcal{P}(n)$ s'écrit

$\int_{0}^{+\infty} g(t)h_{n}^{(n)}(t)dt = (-1)\int_{0}^{+\infty n} g^{(n)}(t)h_{n}(t)dt$

$(n)$
Enfin, $L_{n}(t)e^{-t} = \frac{hn (t)}{n!}$ par définition de $L_{n}$, donc

$\langle g \vert L_{n}\rangle = \int_{0 n}^{+\infty} g(t)L_{n}(t)e^{-t}dt = \frac{1}{n!} \int_{0}^{+\infty} g(t)h_{n}^{(n)}(t)dt = \frac{(-1)^{n}}{n!} \int_{0}^{+\infty} g^{(n)}(t)h_{n}(t)dt,$

et comme $h_{n}(t) = t e^{-t}$ :

$\forall g \in \mathbb{R}[X], \langle g \vert L_{n}\rangle = \frac{(-1)^{n}}{n!} \int_{0}^{+\infty} g^{(n)}(t)t^{n}e^{-t} dt$

$\square$

**Commentaire du correcteur.** C'est la question pivot : Q16, Q17 et Q20 en découlent. Trois
exigences de rédaction. (i) L'intégration par parties se fait sur un segment $[0,A]$, avec passage à
la limite justifié par la convergence des intégrales : écrire directement des crochets entre $0$ et $+\infty$
n'est licite qu'après avoir établi cette convergence. (ii) L'annulation du terme de bord en $0$ n'est
pas gratuite : c'est tout l'objet de Q14.a), et l'indice de dérivation reste bien strictement inférieur à
$n$ à chaque étape. (iii) L'hypothèse $g$ polynomiale sert deux fois — pour la convergence et pour la
limite nulle en $+\infty$; elle devra être revérifiée avant tout emploi de la formule sur une fonction non
polynomiale (cf. Q20).
### Q16

**Stratégie.** Appliquer Q15 avec $g = L_{i}$ et l'indice $j$ à la place de $n$ : la dérivée $j$-ième d'un
polynôme de degré $i < j$ est nulle.
**Rédaction.** Soient $i < j$ deux entiers. $L_{i}$ est un polynôme (Q14.b), donc Q15, appliquée à $g = L_{i}$
et à l'entier $j$, donne
$\langle L_{i} \vert L_{j}\rangle = \frac{(-1)^{j}}{j!} \int_{0}^{+\infty} L_{i} (t)t e dt.$
$(j) j -t$

$(j)$
Or $deg L_{i} = i < j$ (Q14.b), donc $L_{i} = 0$ : la dérivée d'ordre $j$ d'un polynôme de degré strictement
inférieur à $j$ est le polynôme nul. L'intégrale est donc nulle et

$\forall i < j, \langle L_{i} \vert L_{j}\rangle = 0$

La famille $(L_{0},L_{1},...,L_{n})$ est donc orthogonale (le cas $i > j$ s'obtient par symétrie du produit
scalaire). $\square$

**Commentaire du correcteur.** Il faut appliquer Q15 dans le bon sens : c'est l'indice le plus
grand, $j$, qui doit jouer le rôle de $n$ dans la formule, car c'est lui qui fournit les $j$ dérivations. En
$(i)$
spyrmenéatnrtiq $g$ ue $=$ a $L$ u $t_{j}$ oertisle'incediccheo $i$ i,xo:nletodmirbeeernaitunsuerp $Lh_{j}$ ras$/=$ e. $0$ et l'argument échouerait. Le fait que $\langle \vert \rangle$ soit

### Q17

**Stratégie.** L'intégrale $\int_{n}^{+\infty}_{0} t^{n}e^{-t}dt$ vérifie une relation de récurrence obtenue par intégration
pdaegrrpéa $n$ rteiesst.laPocuorns $\langle$ t $L$ a $n_{n}$ te $\vert Ln! \times\rangle$, $($ ocnoeaffippcileiqnutedoQm15inaanvte$)$ c. $g = L_{n}$ : la dérivée $n$-ième d'un polynôme de

**Rédaction.** Posons $I_{n} = \int_{0 +\infty 0}^{+\infty}t^{n}e^{-t}dt$ pour $n \in \mathbb{N}$; ces intégrales convergent (croissances

comparées, cf. Q13). On a $I_{0} = \int e^{-t}dt = 1$. Pour $n \geqslant 1$ et $A > 0$, une intégration par parties
avec $u(t) = t^{n}$ et $v^{\prime}(t) = e^{-t}$, toutes deux de classe $\mathcal{C}^{1}$ sur $[0,A]$, donne

$\int_{0 n -A}^{A} t^{n}e^{-t}dt = \bigl[ - t^{n}e^{-t}\bigr]_{0}^{A} + n\int_{0}^{A} t^{n-1}e^{-t}dt = -A^{n}e^{-A} + n\int_{0}^{A} t^{n-1}e^{-t}dt.$

oCnomobmtieen $A$ t $Ie =\rightarrow nI0$ qu.aUndne $A$ ré $\rightarrow$ cu $+$ rr $\infty$ enc(ecrimoismsaédnicaetsecdoomnpnaeréaelos)rset que les deux intégrales convergent,
$n n-1$
$\forall n \in \mathbb{N}, \int_{0}^{+\infty} t^{n}e^{-t} dt = n!$

Appliquons maintenant Q15 à $g = L_{n}$, polynôme de degré $n$ et de coefficient dominant $\frac{(-1)^{n}}{n!}$
(Q14.b). Sa dérivée $n$-ième est la constante $Ln = n! \times \frac{(-1)^{n}}{n!} = (-1)$ . D'où
$(n) n$

$\langle L_{n} \vert L_{n}\rangle = \frac{(-1)^{n}}{n!} \int^{+\infty}(-1)^{n} t^{n}e^{-t}dt = \frac{(-1)^{2n}}{n!} I_{n} = \frac{n!}{n!} = 1.$

$\frac{0}{\forall n \in \mathbb{N}, \langle L_{n} \vert L_{n}\rangle = 1, soit \Vert L_{n}\Vert = 1}$

$\square$

**Commentaire du correcteur.** Deux vérifications élémentaires évitent une erreur grossière :
$I_{0} = 1_{(n)}$ (et non $0$), et $\langle L_{0} \vert L_{0}\rangle = \int_{n}^{+\infty}_{0} e^{-t}dt = 1$, cohérent avec le résultat général. Piège de calcul

sur $Ln$ : la dérivée $n$-ième de $cX$ est $cn!$, et non $c$ — c'est ce facteur $n!$ qui compense le $1/n!$ de
Q15 et rend la norme exactement égale à $1$.
### Q18

**Stratégie.** Une famille orthonormale est libre; comptée avec le bon cardinal dans un espace de
dimension finie, c'est une base orthonormale. La formule de Q10.a) s'applique alors mot pour mot.
$L$ si $\rangle$ **R** $=\mu$ **é** $\delta$ **d** $L_{i,}a_{j}$ **c**: $=$ **t** l **i** a **o** $0$ **n** f,a**.** lmeDipl'larepo $($ dr $L$ èu $s_{0}$ it$,$ Q$.$ s$.$ 1c$.$ 4a$,$.l $L$ bai$)_{n}$ r,$)$ e $L$ ea $s^{i}$ vte $\in$ ocrt $L\mathbb{R}h^{n}$ o $[$ nd $X$ oor$]$ nmn $=$ eale $F\mu$, dp $=$ oonu $0$ cr)l.i $0$ bEr $\leqslant$ lele( $i$ ucno $\leqslant$ emfp $n$ at.meDi $n$ ll'ea $+$ porr $1$ ètshvoeQnct1oe6rumresatledQae1ns7ts,l $F$ i $\langle$ b $L$, $r^{i}$ ede: $\vert$

$\sum^{j} i i j j$

dimension $n + 1$ (Q13) : c'est donc une base de $F$.

$(L_{0},L_{1},...,L_{n})$ est une base orthonormale de $F = \mathbb{R}_{n}[X]$

$E$ est un espace préhilbertien réel (Q12) et $F$ en est un sous-espace de dimension finie (Q13) :
la question Q10.a) s'applique, avec $e = L$ . Donc, pour tout $g \in E$ :
$\frac{i i}{n}$

$p_{F}(g) = \sum_{i=0}\langle g \vert L_{i}\rangle L_{i}$

$\square$

**Commentaire du correcteur.** L'argument de cardinal exige la dimension de $F$, établie en
Q13 : ne pas la rappeler laisse la conclusion en suspens. On peut aussi conclure par les degrés (la
famille est échelonnée en degré, donc libre) — les deux voies sont correctes, la première est plus
courte ici puisque l'orthonormalité vient d'être démontrée.

### Q19

**Stratégie.** L'inégalité de Bessel de Q10.b) majore toutes les sommes partielles par $\Vert g\Vert^{2}$, uniformément en $N$. Une série à termes positifs dont les sommes partielles sont majorées converge.
**Rédaction.** Soit $g \in E$ et $N \in \mathbb{N}$. Le raisonnement de Q18, mené avec $N$ à la place de $n$,
montre que $(L_{0},...,L_{N})$ est une base orthonormale de $\mathbb{R}_{N}[X]$, sous-espace de dimension finie de $E$.
L'inégalité de Q10.b) appliquée à $x = g$ et à cette base orthonormale donne

$\sum_{k=0}^{N}\langle g \vert L_{k}\rangle^{2} \leqslant \Vert g\Vert^{2}.$

piLnaadrésppéraeisnesda $\sum$ agn $e^{k}t^{\geqslant}$ à $d^{0}$ l $\langle$ ea $gN$ l $\vert$ im $L:^{k}$ iet $\rangle$ l $e^{2}$ l)ee:csotnàvetergrme.eEsnpopsaitsisfasnettàselas sliommitmee $N$ s p $\rightarrow$ art $+$ ie $\infty$ llesdsaonnstl'minaéjgoarléietés p(qaurileseréceoln $\Vert$ se $g$ r $\Vert v^{2}$ e,

$\sum_{n=0}^{+\infty}\langle g \vert L_{n}\rangle^{2} \leqslant \Vert g\Vert^{2} = \int_{0}^{+\infty} g(t)^{2}e^{-t} dt$

$\square$

**Commentaire du correcteur.** Le mécanisme est celui du critère de convergence des séries
à termes positifs : c'est la majoration uniforme en $N$ qui fait tout, et il faut souligner que $\Vert g\Vert^{2}$
ne dépend pas de $N$. Attention à ne pas invoquer une « égalité de Parseval » : elle n'est pas au
programme dans ce cadre, et c'est justement l'objet de Q20 que d'en vérifier un cas particulier par
le calcul.
### Q20

Remarque préalable sur l'énoncé. L'énoncé pose $g_{\alpha}(x) = e^{-\alpha x}$ « pour $\alpha > -\frac{1}{2}$ », puis demande
de vérifier que $g_{\alpha} \in E$ « pour tout $\alpha \in \mathbb{R}$ ». Cette dernière assertion est fausse telle quelle : le calcul
ci-dessous montre que $g_{\alpha} \in E$ si et seulement si $\alpha > -\frac{1}{2}$. Nous démontrons donc l'équivalence et
travaillons ensuite sous l'hypothèse $\alpha > -\frac{1}{2}$, qui est celle de l'énoncé.

**Stratégie.** L'appartenance à $E$ se ramène à l'intégrabilité de $e^{-(2\alpha+1)t}$. Pour les coefficients,
on n'applique pas Q15 (établie pour $g$ polynomiale, ce que $g_{\alpha}$ n'est pas) : on développe $L_{n}$ sur la
base canonique et on intègre terme à terme une somme finie, ce qui ne demande aucun théorème
d'interversion. Le binôme fait apparaître une suite géométrique, et la somme de la série géométrique
se compare à $\Vert g_{\alpha}\Vert^{2}$.
**Rédaction.** (i) Appartenance à $E$. La fonction $g_{\alpha} : t \mapsto e^{-\alpha t}$ est continue sur $I$, et $g_{\alpha}(t)^{2}e^{-t} =$
$e^{-(2\alpha+1)t}$. Pour $A > 0$,

$\left\{\right\}\frac{1 - e^{-(2\alpha+1)A}}{2\alpha + 1} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{1}{2\alpha + 1}$ si $2\alpha + 1 > 0,$

$\int_{0}^{A} e^{-(2\alpha+1)t}dt = \left\{A -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow +\infty$ si $2\alpha + 1 = 0,$

$\right\}\left\{\frac{e^{(\vert2\alpha+1\vert)A} - 1}{\vert2\alpha + 1\vert} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow +\infty$ si $2\alpha + 1 < 0.$

L'intégrande étant positif, l'intégrabilité équivaut à la convergence de $\int^{A}_{0}$ :

$g_{\alpha} \in E \Leftarrow\Rightarrow \alpha > -\frac{1}{2},$ et alors $\Vert g_{\alpha}\Vert^{2} = \frac{1}{2\alpha + 1}$

(ii) Calcul des coefficients. Soit $\alpha > -\frac{1}{2}$ et posons $\beta = \alpha + 1$; alors $\beta > \frac{1}{2} > 0$. Rappelons
d'abord que pour $m \in \mathbb{N}$ et $\beta > 0$, le changement de variable affine $u = \beta t$ (licite : $t \mapsto \beta t$ est une
bijection de classe $\mathcal{C}^{1}$ strictement croissante de $[0,+\infty[$ sur lui-même) et Q17 donnent

$\int_{0 n}^{+\infty} t^{m}e^{-\beta t}dt = \frac{1}{\beta^{m+1}} \int_{0}^{+\infty} u^{m}e^{-u}du = \frac{m!}{\beta^{m+1}}.$

dAevsecfo $L$ n $c_{n}$ ti $=$ on $\sum^{n}$ s $i_{m}$ n $t_{=}é_{0}$ g $($ r$-$ ab $1$ l$)e^{m}$ s, $\bigl(_{m}$ au $\bigr)$ c $\frac{X^{m}}{m!}$ une(Qin1te4r.bve),rseiotnpusoismqumee/lainstoémgrmalee àesjtufistnifiieer()li:néarité de l'intégrale sur

$\langle g_{\alpha} \vert L_{n}\rangle = \int_{0}^{+\infty} L_{n}(t)e^{-\beta t}dt = \sum_{m=0}^{n} \frac{(-1)^{m}}{m!}\bigl(mn\bigr)\int_{0}^{+\infty} t^{m}e^{-\beta t}dt = \frac{1}{\beta} \sum_{m=0}^{n}\bigl(mn\bigr)\bigl(\frac{-1}{\beta}\bigr)^{m} .$

La formule du binôme de Newton donne $\sum^{n}_{m=0} \bigl(_{m}^{n}\bigr)\Bigl(\frac{-1}{\beta}\Bigr)^{m} = \Bigl(1 - \frac{1}{\beta}\Bigr)^{n} = \Bigl(\frac{\beta-1}{\beta}\Bigr)^{n}$, et $\beta - 1 = \alpha$ :

$\forall n \in \mathbb{N}, \langle g_{\alpha} \vert L_{n}\rangle = \frac{\alpha^{n}}{(\alpha + 1)^{n+1}}$

(iii) Somme de la série. Posons $q = \frac{\alpha}{\alpha + 1} = \frac{\alpha}{\beta}$. On a $\vert q\vert < 1$ : en effet $\beta > 0$, et $\vert\alpha\vert < \beta$ équivaut

à $-\beta < \alpha < \beta$, c'est-à-dire à $-\alpha - 1 < \alpha$ et $\alpha < \alpha + 1$, soit $\alpha > -\frac{1}{2}$ — exactement l'hypothèse. La
série géométrique de raison $q^{2} \in [0,1[$ converge donc, et

$\sum_{n=0}^{+\infty}\langle g_{\alpha} \vert L_{n}\rangle^{2} = \frac{1}{\beta^{2}} \sum_{n=0}^{+\infty 2n}q = \frac{1}{\beta^{2}} \cdot \frac{1}{1 - q^{2}} = \frac{1}{\beta^{2} - \alpha^{2}} = \frac{1}{(\alpha + 1)^{2} - \alpha^{2}} = \frac{1}{2\alpha + 1}.$

En comparant avec $\Vert g_{\alpha}\Vert^{2} = \frac{1}{2\alpha+1}$ obtenu en (i) :

$\sum_{n=0}^{+\infty}\bigl\langle g_{\alpha} \vert L_{n}\bigr\rangle^{2} = \frac{1}{2\alpha + 1} = \Vert g_{\alpha}\Vert^{2}$

L'inégalité de Bessel de Q19 est donc une égalité pour ces fonctions. $\square$

**Remarque.** Contrôle sur un cas particulier : pour $\alpha = 0$, $g_{0} = 1 = L_{0}$, et la formule donne
Q $\langle g1_{0}$ 6 $\vert$– $LQ_{n}$ 1 $\rangle$ 7 $=$; la $0^{n}$ s$/$ o $1m^{n}m^{+1}$ e, vsaouitt $11$ s $=$ i $n\Vert1=\Vert_{2}0$. et $0$ sinon — ce qui est bien cohérent avec l'orthonormalité de

**Commentaire du correcteur.** Trois points décident de la réussite. (i) L'énoncé donne la
condition $\alpha > -\frac{1}{2}$ avant de dire « pour tout $\alpha \in \mathbb{R}$ » : il faut relever la contradiction et démontrer
l'équivalence, ce qu'un candidat attentif fait en trois lignes. (ii) La tentation d'appliquer Q15 à
$(n) n$
$g = g_{\alpha}$ est forte, et le résultat serait d'ailleurs correct ( $g\alpha = (-\alpha) g_{\alpha}$ conduit à la même formule);
mais Q15 a été établie pour $g$ polynomiale, et son extension demanderait de revérifier l'annulation
des termes de bord en $+\infty$ — ce qui marche ici parce que $\beta = \alpha + 1 > \frac{1}{2} > 0$, mais doit être écrit.
La voie du développement sur la base canonique évite entièrement la difficulté. (iii) La condition
$\vert$ e $q$ s $\vert$ t $<$ ex $1$ acnt'eemstepnatscdelélceoqrautiivreen:delll'eenessetméqbuleivdaluenctaelcàul $\alpha$ li $>$ cit$-$ e. $\frac{1}{2}$, ce qui montre que l'hypothèse de l'énoncé

**FIN**
