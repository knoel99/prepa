# Copie de concours — Mathématiques 2

Centrale-Supélec, concours 2026 — filière TSI, durée 4 heures
Matrices de Pascal, sous-factorielles et graphes de permutations

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de mathématiques de la filière TSI (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Les
blocs « Commentaire du correcteur » ne citent aucune statistique ni aucune remarque de jury : ils
signalent les pièges intrinsèques de chaque question et les hypothèses que l'énoncé oblige à vérifier.

**T** fa **h** ct **è** o **m** rie **e** lle **et**$!n$ **fil**— **di** l **r** e **ec** n **t** o **e** m **u** b **r.** reLdeespuejertmfuatiattcioonnsvedrgee $\left[$ r $1\bigl($ q$,_{j}$ u $n\bigr)$ a $\right]$ trseancshepm $o_{\top}$ iinnts fivexres. uLnampêamrteienoAmcborne,stlrauistouless-

matrices de Pascal $U$ (triangulaire supérieure des $i$ ), $L = U$ et $S = LU$, et démontre qu'elles
sont toutes semblables à leur inverse, la conjugaison se faisant par la matrice des signes alternés
$D = diag((-1)^{i})$. La partie B étudie la suite $a_{0} = 1$, $a = 0$, $a_{n+1} = n(a_{n} + a_{n-1})$ : on montre
$a_{n} = n!S_{n}$ où $S_{n} = \sum^{n}_{k=0} \frac{(-1)^{k}}{k!}$, puis, via la série entière $\sum^{1} \frac{an}{n!}x^{n}$ de somme $s(x) = \frac{e^{-x}}{1-x}$, la relation

lD $p$ e$!$ s $=$ cmal $\sum^{p}$ cau $t^{k}$ rle $i^{=}c^{0}$ eesn $\bigl(^{p k}$ fid $\bigr)$ ne $a^{k}$ lpa.eLprmraoupbtaaarbttiiiloeintCédqciuaog'duoennueanlpieseaprbmelreumstau:ttiacoteniostnoirnpétaereaxuuanchtgaersmaaperhndetnec'taeliplteasaruducenusenimnpvaootinlruitctefiio,xneest,.cdaLeruaaxcptfaéorriitssiee:

par la série entière de la partie B, puis par une inversion du système triangulaire $LB = F$ écrit avec
la matrice de Pascal de la partie A.

**Note de lecture.** L'énoncé annonce quatre parties « largement indépendantes », et c'est exact :
A, B et C se lisent séparément. Seule la partie D est tributaire des autres, et de façon très localisée
— la question 40 utilise la série entière de B.II, la question 41 utilise la matrice $L$ de la question 7.
On n'organise donc pas sa copie en cherchant les questions « rentables » : on traite dans l'ordre, en
prenant garde aux trois articulations qui portent réellement le sujet, à savoir la question 6 (l'identité
$DU = U^{-1}D$, dont découlent 7 et 9), la question 21 ( $a_{n} = n!S_{n}$, dont découlent 22, 23 et 40) et
la question 30 ( $M(\sigma^{2}) = M(\sigma)^{2}$, dont découle tout le théorème de C.III). Les questions 13, 14, 15
forment un bloc combinatoire autonome, et les questions 26, 27 sont deux vérifications de lecture
des conventions : elles ne coûtent que le temps de relire la définition de $M(\sigma)$.

**Deux remarques de lecture de l'énoncé,** signalées ici et reprises en place :
• **Q31** renvoie à « la matrice introduite en **Q25** ». La question 25 n'introduit aucune matrice ; le
polynôme caractéristique annoncé, $(X - 1)^{3}(X + 1)$, est celui de la matrice $4 \times 4$ de la **figure 4**
**de l'énoncé**, c'est-à-dire celle de la **question 26**. C'est cette matrice que l'on traite.
• **Q37** pose « par convention $b_{0} = 0$ ». Cette convention rend fausses les trois formules qui la suivent
(Q37 en $j = n$, Q38 en $p = 0$, Q39). La convention cohérente est $b_{0} = 1$ ; le détail est donné en
tête de la question 37.

## Partie A — Matrices de Pascal

I — Cas particulier $n = 2$

**Question 1**

**Stratégie.** Deux choses à établir, et pas une seule : que $u$ envoie bien $\mathbb{R}_{2}[X]$ dans $\mathbb{R}_{2}[X]$ (stabilité
du degré), et qu'elle est linéaire. La matrice s'obtient ensuite en développant $u(1)$, $u(X)$, $u(X^{2})$ sur
la base canonique : les coordonnées de $u(P)$ forment la colonne d'indice correspondant.

**Rédaction.** Soit $P = a + bX + cX^{2} \in \mathbb{R}_{2}[X]$. Alors

$u(P) = P(X + 1) = a + b(X + 1) + c(X + 1)^{2} = (a + b + c) + (b + 2c)X + cX^{2},$

qui appartient à $\mathbb{R}_{2}[X]$ : l'application $u$ est bien à valeurs dans $\mathbb{R}_{2}[X]$.
Elle est linéaire : pour $(P,Q) \in \mathbb{R}_{2}[X]^{2}$ et $(\lambda,\mu) \in \mathbb{R}^{2}$, le polynôme $\lambda P + \mu Q$ évalué en $X + 1$
vaut $\lambda P(X +1)+\mu Q(X +1)$, c'est-à-dire $u(\lambda P +\mu Q) = \lambda u(P)+\mu u(Q)$ (la substitution $X \mapsto X +1$
est un morphisme d'anneaux, en particulier elle est additive et commute aux scalaires).
Donc $u$ est un endomorphisme de $\mathbb{R}_{2}[X]$.

Calculons les images des vecteurs de $e = (1,X,X^{2})$ :

$u(1) = 1, u(X) = X + 1 = 1 \cdot 1 + 1 \cdot X, u(X^{2}) = (X + 1)^{2} = 1 \cdot 1 + 2 \cdot X + 1 \cdot X^{2}.$

En rangeant en colonnes les coordonnées dans la base $e$ :

$Mat_{e}(u) = \left(\left(100 110 121\right)\right).$

$\square$

**Commentaire du correcteur.** Question de prise en main, à traiter en quelques lignes — mais
sans sauter la vérification que $u(P)$ reste de degré $\leq 2$ : c'est elle qui fait de $u$ un endomorphisme
et non une simple application linéaire de $\mathbb{R}_{2}[X]$ dans $\mathbb{R}[X]$. Le piège de rédaction est de ranger les
images en lignes : la colonne d'indice $j$ de la matrice est le vecteur des coordonnées de l'image du
$j$-ème vecteur de base.

**Question 2**

**Stratégie.** La matrice est triangulaire : son déterminant est le produit des coefficients diagonaux,
ce qui règle l'inversibilité et donne le spectre. Pour l'inverse, on évite le pivot de Gauss : $u$ a
un inverse évident, $P \mapsto P(X - 1)$, dont on écrit la matrice. La diagonalisabilité se tranche par
l'argument de rigidité : une matrice diagonalisable de spectre $\{1\}$ est semblable à $I_{3}$, donc égale à
$I_{3}$.

**Rédaction.** Notons $A = Mat_{e}(u)$. Elle est triangulaire supérieure, donc $detA = 1\times1\times1 = 1 /= 0$
: $A$ **est inversible**. $\bigl( \bigr) \bigl( \bigr)$
et dSeoimt ê $v$ m$:$ e $Pv\mapsto\bigl(u(PP()X\bigr) -=1P)$.. PDouorntcou $v$ t $=P u\in_{-}\mathbb{R}_{2 1}$ e $[X$ t $]A,_{-}u_{1}v=(PM) a=t (vv()P$.$)($ O $X$ r $+v(11))==P1$, $(Xv(+X)1)=- 1X -= P1$,

$e$
$v(X^{2}) = (X - 1)^{2} = 1 - 2X + X^{2}$, d'où

$A^{-1} = \left(\left(001 -011 -112\right)\right).$

Vérification : $AA^{-1} = I_{3}$ (le produit se calcule en trois lignes).

$A$ étant triangulaire, ses valeurs propres sont ses coefficients diagonaux : $Sp(A) = \{1\}$ .

Enfin, supposons $A$ diagonalisable. Elle serait semblable à une matrice diagonale dont les
coefficients diagonaux sont les valeurs propres, donc à $I_{3}$ : il existerait $P$ inversible avec $A =$
$PI_{3}P^{-1} = I_{3}$. Or $A /= I_{3}$ (son coefficient d'indice $(1,2)$ vaut $1$). Contradiction : $A$ **n'est pas**
**diagonalisable**. $\square$

**Commentaire du correcteur.** Trois pièges. (i) Calculer $A^{-1}$ par Gauss est possible mais long
; l'inverse fonctionnel $P \mapsto P(X - 1)$ est immédiat et se vérifie en une ligne. (ii) Le spectre d'une
matrice triangulaire, c'est la **diagonale**, pas les coefficients « visibles ». (iii) La non-diagonalisabilité
ne se justifie pas en disant « il n'y a qu'une valeur propre » — une homothétie n'a qu'une valeur
propre et est diagonale. Il faut l'argument complet : diagonalisable et de spectre $\{1\} \Rightarrow$ semblable
à $I_{3} \Rightarrow$ égale à $I_{3}$. On peut aussi conclure par les dimensions : $dimker(A - I_{3}) = 1 < 3$.

**II — Des matrices semblables à leurs inverses**

**Question 3**

**Stratégie.** Le calcul de $u(X^{j}) = (X+1)^{j}$ par la formule du binôme donne d'un coup la triangularité
(le degré de l'image est $j$, donc pas de coordonnée sur $X^{i}$ pour $i > j$) et la valeur des coefficients.
La diagonalisabilité se traite comme en Q2, en distinguant le cas dégénéré $n = 0$.

**Rédaction.** Fixons $j \in \left[0,n\right]$. La formule du binôme de Newton donne

$u(X^{j}) = (X + 1)^{j} = \sum_{i=0}^{j}\bigl(ji\bigr)X^{i}.$

La colonne d'indice $j$ de $U$ est donc le vecteur de coordonnées $\bigl(\bigl(_{i}^{j}\bigr)\bigr)_{0\leq i\leq n}$, avec $\bigl(_{i}^{j}\bigr) = 0$ dès que $i > j$
(convention rappelée par l'énoncé). Autrement dit :

$\forall(i,j) \in \left[0,n\right]^{2}, U_{i,j} = \bigl(ji\bigr),$

et $U_{i,j} = 0$ pour $i > j$ : $U$ **est triangulaire supérieure**.
Ses coefficients diagonaux valent $U_{i,i} = \bigl(_{i}^{i}\bigr) = 1$, donc $Sp(U) = \{1\}$.

**Cas dégénéré.** Si $n = 0$, $U = (1) = I_{1}$ est diagonale, donc diagonalisable.
Si $n \geq 1$ : supposons $U$ diagonalisable. Comme $Sp(U) = \{1\}$, elle serait semblable à $I_{n+1}$, donc
$\square$ égale à $I_{n+1}$. Or $U_{0,1} = \bigl(_{0}^{1}\bigr) = 1 /= 0$, donc $U /= I_{n+1}$. **Pour** $n \geq 1$**,** $U$ **n'est pas diagonalisable.**

**Commentaire du correcteur.** La question demande deux choses (« montrer que $U$ est
triangulaire supérieure **puis** démontrer que le coefficient... ») : le binôme répond aux deux d'un
seul geste, mais il faut le dire. Le cas $n = 0$ n'est pas une coquetterie : l'énoncé écrit $n \in \mathbb{N}$ dans
cette sous-partie, et une réponse « $U$ n'est jamais diagonalisable » serait fausse pour $n = 0$.

**Question 4**

**Stratégie.** $u \circ v$ se calcule directement par substitution ; on obtient l'identité, ce qui donne la
bijectivité sans passer par le rang. Les coefficients de $U^{-1} = Mat_{e}(v)$ s'obtiennent alors par le
binôme appliqué à $(X - 1)^{j}$.

**Rédaction.** Pour tout $P \in \mathbb{R}_{n}[X]$,

$(u \circ v)(P) = u\bigl(P(X - 1)\bigr) = P\bigl((X + 1) - 1\bigr) = P,$

donc $u \circ v = id_{\mathbb{R}n[X]}$ , et symétriquement $v \circ u = id_{\mathbb{R}n[X]}$. Ainsi $u$ est bijective, d'inverse $v$. (Une
seule des deux égalités suffirait : $u \circ v = id$ rend $u$ surjective, et un endomorphisme surjectif d'un
espace de dimension finie est bijectif.)
du bEinnôcmonesédqounennece $U = Mat_{e}(u)$ est inversible, d'inverse $U^{-1} = Mat_{e}(v)$. Pour $j \in \left[0,n\right]$, la formule

$v(X^{j}) = (X - 1)^{j} = \sum_{i=0}^{j}\bigl(ji\bigr)X^{i}(-1)^{j-i},$

d'où $\bigl(j\bigr)$
$\forall(i,j) \in \left[0,n\right]^{2}, \bigl(U^{-1}\bigr)_{i,j} = (-1)^{j-i} i .$

Cohé $r_{2}$ e $\bigl(n_{2}$ c $\bigr)$ e avec Q2. Pour $n = 2$, cett $e_{0}\bigl(f_{1}$ o $\bigr)$ rmule donne $1$ s $\bigl(u_{2}$ c $\bigr)$ cessivement $(-1)^{0}\bigl(_{0}^{0}\bigr) = 1$, $(-1)^{1}\bigl(_{0}^{1}\bigr) =$
$-1$, $(-1) 0 = 1$ en première ligne, $(-1) 1 = 1$ et $(-1) 1 = -2$ ensuite, soit

$U^{-1} = \left(\left(001 -011 -112\right)\right) (n = 2) :$

c'est exactement la matrice obtenue en Q2. $\square$

**Commentaire du correcteur.** Le signe est le seul endroit où l'on se trompe : c'est $(-1)^{j-i}$ et
non $(-1)^{i}$ ni $(-1)^{i+j}$ — ces deux dernières expressions coïncident d'ailleurs avec la bonne, puisque
$(-1)^{j-i} = (-1)^{j+i}$, mais pas $(-1)^{i}$. La vérification demandée sur le cas $n = 2$ n'est pas décorative :
c'est le contrôle qui rattrape une erreur de signe, et l'énoncé l'exige explicitement.

**Question 5**

**Stratégie.** Une matrice diagonale se met au carré coefficient par coefficient : $D^{2} = I_{n+1}$ règle tout
d'un coup, inversibilité comprise.

**Rédaction.** $D$ est diagonale de coefficients $D_{i,i} = (-1)^{i}$. Donc $D^{2}$ est diagonale de coefficients
$\bigl((-1)^{i}\bigr)^{2} = 1$, c'est-à-dire $D^{2} = I_{n+1}$.

Cette égalité montre que $D$ est inversible (elle admet $D$ pour inverse à droite et à gauche, et une
matrice carrée admettant un inverse à droite est inversible), et que

$D^{-1} = D.$

$\square$

**Commentaire du correcteur.** Deux lignes suffisent. On peut aussi invoquer $detD =$
$(-1)^{0+1+\cdot\cdot\cdot+n} /= 0$, mais l'identité $D^{2} = I_{n+1}$ est plus utile : c'est elle qu'on réutilisera cinq fois
dans les questions 6, 7 et 9.

**Question 6**

**Stratégie.** On calcule les deux produits coefficient par coefficient : la multiplication par $D$ à
gauche multiplie la ligne $i$ par $(-1)^{i}$, à droite elle multiplie la colonne $j$ par $(-1)^{j}$. Les deux résultats
coïncident ; on conclut en multipliant l'égalité par $D$ des deux côtés, en utilisant $D^{2} = I_{n+1}$ (Q5).

**Rédaction.** Soit $(i,j) \in \left[0,n\right]^{2}$. $i\bigl(_{j}\bigr)$

Comme $D$ est diagonale, $(DU)_{i,j} = D_{i,i}U_{i,j} = (-1) i$ .
De m $ê_{2}m_{j}$ e $\bigl(U^{-1}D\bigr)_{i,j -}=_{i} \bigl(U^{-1}\bigr)_{i,j i}D_{j,j} = (-1)^{j-i}\bigl(_{i}^{j}\bigr)(-1)^{j} = (-1)^{2j-i}\bigl(_{i}^{j}\bigr) = (-1)^{-i}\bigl(_{i}^{j}\bigr) = (-1)^{i}\bigl(_{i}^{j}\bigr)$

(car $(-1) = 1$ et $(-1) = (-1)$ ).

Les deux matrices ont donc les mêmes coefficients :
$DU = U^{-1}D.$

Multiplions cette égalité à gauche et à droite par $D$ :
$D(DU)D = D\bigl(U^{-1}D\bigr)D \Leftarrow\Rightarrow D^{2} U D = D U^{-1} D^{2} \Leftarrow\Rightarrow UD = DU^{-1},$

puis en multipliant à droite par $D$ : $UD^{2} = DU^{-1}D$, c'est-à-dire

$U = DU^{-1}D = DU^{-1}D^{-1}$

(la dernière égalité par Q5). Comme $D$ est inversible, cette relation est exactement la définition de
la similitude : $U$ **est semblable à** $U^{-1}$. $\square$

**Commentaire du correcteur.** C'est l'identité pivot de toute la partie A : elle sert en Q7 et en
Q9. Deux exigences. D'abord, dire pourquoi on a le droit de conclure à la similitude : $A$ et $B$ sont
semblables lorsqu'il existe $P$ inversible telle que $A = PBP^{-1}$ ; ici $P = D$, dont l'inversibilité vient
de Q5. Ensuite, ne pas « simplifier » $DU = U^{-1}D$ en $U = U^{-1}$ : les matrices ne commutent pas, et
$D$ ne se barre pas des deux côtés.

**Question 7**

**Stratégie.** Tout est déjà fait : il suffit de transposer l'identité de Q6, en utilisant que $D$ est
symétrique et que transposition et inversion commutent.

**R** $\bigl( é_{\top}$ **d** $\bigr)a_{-}c_{1}$ **tion.** Rappelons deux règles de cours : $(AB)^{\top} =_{\top}B^{\top}A^{\top}$ et, pour $A$ inversible, $\bigl(A^{-1}\bigr)^{\top} =$

$A$ . Par ailleurs $D$ est diagonale donc symétrique : $D = D$.
Transposons $U = DU^{-1}D$ (Q6) :

$L = U^{\top} = \bigl(DU^{-1}D\bigr)^{\top} = D^{\top}\bigl(U^{-1}\bigr)^{\top}D^{\top} = D\bigl(U^{\top}\bigr)^{-1}D = DL^{-1}D.$

Notons au passage que $L = U^{\top}$ est bien inversible, comme transposée d'une matrice inversible. Ainsi

$L = DL^{-1}D = DL^{-1}D^{-1},$

et $L$ **est semblable à** $L^{-1}$. $\square$

**C** o $U$ u **om** p $=$ ir **m** e $\bigl($, $e_{i}\bigr)$ **n** de **t** e **a** tr **i** e $\bigl($ **r** f $L$ **e** $a_{-}$ i **d** $r_{1}$ e **u** $\bigr)$ to **c** u **o** $=$ t **rr** $($ l **e**$-$ e **c** $1$ c **t**$)$ a $e_{i}$ l $u_{-}$ c $u_{j}$ **r** $\bigl($**.** $l_{i}\bigr)$ deL:accoefaesffiudtceeiueàxntéfsovriptmeoruulreess $L$ ts.de'réOvcinrriornneot $\bigl($ te $U$ e $n^{-}$ a $Q^{1}$ u $\bigr)$ s $4^{\top}$ s1i., $=$ p $\bigl($ o $U$ u $r^{\top}$ l $\bigr)a^{-1}$ susiatne,s qleueju $L$ s $t_{i}i_{,}fi_{j}$ e $=$ r,

$j,i j i,j j$

**III — Une matrice diagonalisable semblable à son inverse**

**Question 8**

**Stratégie.** On calcule $S = LU$ pour $n = 2$, on invoque le théorème spectral pour la
diagonalisabilité (c'est le seul argument nécessaire, $S$ étant symétrique réelle), puis on factorise le
polynôme caractéristique. La racine $1$ se devine ; le facteur restant est un trinôme dont le produit
des racines vaut $1$, ce qui fait apparaître la structure $\{1,\alpha,1/\alpha\}$.

**Rédaction.** Pour $n = 2$, $U = \left(\left(100 110 121\right)\right)$ et $L = U^{\top} = \left(\left(111 012 001\right)\right)$, d'où

$S = LU = \left(\left(111 123 136\right)\right).$

Diagonalisabilité. $S^{\top} = (LU)^{\top} = U^{\top}L^{\top} = LU = S$ : $S$ est symétrique réelle. Le **théorème**
**spectral** affirme que toute matrice symétrique réelle est diagonalisable (et même orthogonalement)
: $S$ **est diagonalisable**.
Spectre. Calculons $\chi_{S}(X) = det(XI_{3} - S)$ :

$det\left(\left(X---111 X---312 X---316\right)\right).$

En développant selon la première ligne :

$\chi_{S}(X) = (X - 1)\bigl(\bigl[(X_{2} - 2)(X -\bigr)6) - 9\bigr] + 1 \cdot \bigl[(-1)(X - 6) - 3\bigr] - 1 \cdot \bigl[3 + (X - 2)\bigr]$

$= (X - 1) X - 8X + 3 + (3 - X) - (X + 1)$
$= (X - 1)\bigl(\bigl(X_{2}^{2} - 8X + 3\bigr)\bigr) - 2(X - 1)$

$= (X - 1) X - 8X + 1 .$
$\sqrt{15}$
$2 \sqrt{15}$
Le trinôme $X -8X+1$ a pour discriminant $\Delta = 64-4 = 60 > 0$ et pour racines $\frac{8 \pm 2}{2} = 4\pm$ .

$\sqrt{15} \sqrt{15}$
Posons $\alpha = 4 +$ . Comme $3 < < 4$, on a $\alpha > 7 > 1$. Le produit des racines du trinôme
$\sqrt{15}$
vaut $1$ (coefficient constant sur coefficient dominant), donc l'autre racine est $\frac{1}{\alpha} = 4 -$ . Enfin

$1 \in/ \{\alpha,1/\alpha\}$ puisque $\alpha > 1$. D'où

$Sp(S) = \Bigl\{1, \alpha, \frac{1}{\alpha}\Bigr\}$ avec $\alpha = 4 + \sqrt{15} > 1.$

$\square$

**Commentaire du correcteur.** Le calcul du déterminant $3 \times 3$ est le seul endroit où l'on perd
des points bêtement : les signes de la règle de Sarrus ou du développement se contrôlent en vérifiant
$\chi_{S}(0) = -detS = -1$ (ici $(0 - 1)(0 - 0 + 1) = -1 \checkmark$) et le coefficient de $X^{2}$, qui doit valoir
$-tr(S) = -9$ (ici $-1 - 8 = -9 \checkmark$). Ces deux contrôles coûtent dix secondes. Par ailleurs, la
diagonalisabilité peut aussi se déduire de « trois valeurs propres distinctes en dimension $3$ » — mais
cet argument suppose le spectre déjà calculé, alors que le théorème spectral est immédiat.

**Question 9**

**Stratégie.** La diagonalisabilité et l'inversibilité sont générales et se justifient en une ligne chacune.
Pour l'identité, on développe le membre de droite en remplaçant $S = LU$, puis on fait glisser $D$ de
gauche à droite grâce aux deux identités $DU = U^{-1}D$ (Q6) et $LD = DL^{-1}$ (conséquence de Q7).

**Rédaction.** Diagonalisabilité. Comme en Q8, $S^{\top} = (LU)^{\top} = U^{\top}L^{\top} = LU = S$ (car $L = U^{\top}$
donc $L^{\top} = U$) : $S$ est symétrique réelle, donc diagonalisable par le théorème spectral.

Inversibilité. $S = LU$ est un produit de deux matrices inversibles (Q4 pour $U$, Q7 pour $L$), donc
$S$ est inversible et $S^{-1} = U^{-1}L^{-1}$.
Identité. De Q7, $L = DL^{-1}D$ ; en multipliant à droite par $D$ et en utilisant $D^{2} = I_{n+1}$ :
$LD = DL^{-1}D^{2} = DL^{-1}$. Alors, en utilisant $D^{-1} = D$ (Q5) :

$(DU)S (DU)^{-1} = (DU)(LU)U^{-1}D^{-1} = D U LD$

$= (DU)(LD)$
$= \bigl(U_{-1}^{-1}D_{2}\bigr)\bigl(_{-}D_{1}L^{-1}\bigr)_{-1} -_{1} -_{1} -_{1}$ (Q6 et l'identité ci-dessus)

$= U D L = U L = (LU) = S .$

D'où
$S^{-1} = (DU)S (DU)^{-1}.$

La matrice $DU$ étant inversible (produit de deux inversibles), cette égalité signifie exactement que
$S^{-1}$ **est semblable à** $S$, donc que $S$ est semblable à son inverse (la similitude est une relation
symétrique). $\square$

**Commentaire du correcteur.** Le calcul se fait de gauche à droite sans jamais permuter deux
facteurs : c'est la seule discipline à tenir. Les deux identités motrices sont $DU = U^{-1}D$ et $LD =$
$DL^{-1}$ ; la seconde ne figure pas telle quelle dans l'énoncé, il faut la tirer de Q7 en une ligne. Enfin, la
conclusion demande de rappeler que la similitude est symétrique, sinon on a prouvé « $S^{-1}$ semblable
à $S$ » et non l'inverse littéral de l'énoncé.

**Question 10**

**Stratégie.** L'indication est décisive : $X^{\top}SX$ se calcule d'un côté avec $SX = \lambda X$, de l'autre en
exploitant la factorisation $S = U^{\top}U$, qui transforme la forme quadratique en un carré de norme. La
conclusion vient de la stricte positivité de $\Vert UX\Vert^{2}$, elle-même conséquence de l'inversibilité de $U$.

**Rédaction.** Soit $\lambda \in \mathbb{R}$ une valeur propre de $S$ et $X \in \mathcal{M}_{n+1,1}(\mathbb{R})$ un vecteur propre associé, donc
$X /= 0$ et $SX = \lambda X$.
Première façon. $X^{\top}SX = X^{\top}(\lambda X) = \lambda X^{\top}X = \lambda\Vert X\Vert^{2}$, en notant $\Vert X\Vert^{2} = X^{\top}X = \sum_{i} X_{i}^{2}$.
Seconde façon. Comme $L = U^{\top}$, on a $S = U^{\top}U$, donc

$X^{\top}SX = X^{\top}U^{\top}UX = (UX)^{\top}(UX) = \Vert UX\Vert^{2}.$

Conclusion. Ces deux calculs donnent $\lambda\Vert X\Vert^{2} = \Vert UX\Vert^{2}$. Or :
• $X /= 0$ donc $\Vert X\Vert^{2} > 0$ (une somme de carrés de réels est nulle si et seulement si tous les réels sont
nuls) ;
• $U$ est inversible (Q4) et $X /= 0$, donc $UX /= 0$, donc $\Vert UX\Vert^{2} > 0$.

Par suite $\lambda = \frac{\Vert UX\Vert^{2}}{\Vert X\Vert^{2}} > 0$ :

toute valeur propre de $S$ est strictement positive.
$\square$

**Commentaire du correcteur.** Trois points de rigueur, et ce sont eux qui font la question. (i)
Écrire $S = U^{\top}U$ : c'est la traduction de $L = U^{\top}$ et de $S = LU$, et sans elle le calcul ne démarre
pas. (ii) Justifier $\Vert X\Vert^{2} > 0$ : c'est la définition d'un vecteur propre qui l'autorise ( $X /= 0$), et
l'oubli de cette hypothèse est la faute classique. (iii) Justifier $UX /= 0$ par l'inversibilité de $U$ : sans
elle on n'obtiendrait que $\lambda \geq 0$, et l'énoncé demande $\lambda > 0$ strictement. Enfin, les valeurs propres
considérées sont bien réelles : $S$ est symétrique réelle, donc son spectre est réel.

**Question 11**

**Stratégie.** Une seule idée : si $\lambda$ est valeur propre de $S$, alors $1/\lambda$ est valeur propre de $S^{-1}$ ; or
$S^{-1}$ est semblable à $S$ (Q9), et deux matrices semblables ont même spectre.

**Rédaction.** D'abord, $x \mapsto 1/x$ est bien définie sur $Sp(S)$ : $S$ est inversible (Q9), donc $0 \in/ Sp(S)$
— ce qu'on savait déjà par Q10, qui donne même $\lambda > 0$.
$S_{-1}$ S $X$ oit $=\lambda_{\frac{1}{\lambda}}X\in$ a $S$ v $p$ e $($ c $SX)$ e$/=$ t $X0$. D$/=$ on $0$ ct $e_{\frac{1}{\lambda}}$ l $\in$ qu $S$ e $p\bigl(SSX_{-1}\bigr)=$. $\lambda X$. En multipliant par $S^{-1}$ : $X = \lambda S^{-1}X$, soit

Or par Q9, $S^{-1} = (DU)S(DU)^{-1}$ : les matrices $S^{-1}$ et $S$ sont semblables. Deux matrices
$d$ se $e$ m $t\bigl($ b $P$ lab $X$ le $I$ s $-$ on $A$ t $)$ l $Pe_{-}m_{1}\bigr)$ êm $=$ e $d$ p $e$ o $t$ l $($ y $X$ nô $I$ m$-$ e $A$ ca$)$ ra—ctédriosnticqulee m—êmsie $B$ spe $=$ ctre $P$. $AP$ A $i^{-}n^{1}$ sia $S$ lo $p$ r $\bigl($ s $Sd_{-}e_{1}t\bigr)(X=I S-p(BS\right)$ e $=$ t
$\frac{1}{\lambda} \in Sp\left(S)$.

$Sp(S)$ est stable par $x \mapsto \frac{1}{x}.$

$\square$

**Commentaire du correcteur.** L'énoncé dit « stable » et rappelle en préambule qu'un ensemble
$A$ est stable par $f$ si $f$ est définie sur $A$ et $f(A) \subset A$ : il faut donc les deux, et commencer par
vérifier que $0$ n'est pas valeur propre. Vérification sur le cas $n = 2$ de Q8 : $\{1,\alpha,1/\alpha\}$ est bien
stable par passage à l'inverse.

**Question 12**

**S** si **t** m **r** i **a** li **t** t **é** u **g** d **i** e **e.** le mUonincsoncotrûet-eeuxxemàpclaelcsuulffierteàstrélafuttrearcuen:esrié $t$ c $r$ i $($ p $A$ ro$)$ q$/=$ ue $t$, $r\bigl($ e $A$ t $l_{-}$' $é_{1}$ n $\bigr)$,onlecsédleeufxoumrnaittr.icLe'sinnveaprieaunvtednet

être semblables.

a **R** v **é** e **d** c **a** $Ac_{-}$ **t** $i_{1}$ **o** $=$ **n.** $diaAg\bigl(=_{\frac{1}{2}}, d_{\frac{1}{2}}i,a2g\bigr)\bigl($. $2,2, \frac{1}{2}\bigr)$ est diagonale de coefficients diagonaux non nuls, donc inversible,

récipSroonqsupeeecntrveiseasgtée $S$. $p(A) = \bigl\{2, \frac{1}{2}\bigr\}$, manifestement stable par $x \mapsto \frac{1}{x}$ : $A$ vérifie l'hypothèse de la

Calculons les traces :

$tr(A) = 2 + 2 + \frac{1}{2} = \frac{9}{2}, tr\bigl(A^{-1}\bigr) = \frac{1}{2} + \frac{1}{2} + 2 = 3.$

O $Atr_{-}$ r $\bigl(P_{1}$ d$.^{-}e^{1}$ u $P$ x $A$ m $\bigr)$ a $=$ tri $t$ c $r$ e $($ s $A)$ s,empabrlalbalerselaotnitonm $t$ ê $r$ m $(M$ e $N$ tr$)$ ac $=$ e $t$ ( $r$ s $($ i $NBM)=$). $P$ C $A$ om $Pm^{-1}$ e, $\frac{9}{2}$ al$/=$ ors $3$, $tAr(B$ n$)$'es $=$ t p $t$ a $r$ s $\bigl(P$ se $A$ m $P$ b $l^{-}a^{1}$ b $\bigr)$ le $=$ à

Non : la réciproque est fausse. $A$ a son spectre stable par $x \mapsto \frac{1}{x}$ sans être semblable à $A^{-1}.$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer : la stabilité du spectre ne dit rien
des multiplicités. Ici la valeur propre $2$ est double et $\frac{1}{2}$ est simple ; dans $A^{-1}$ c'est l'inverse. C'est
précisément ce déséquilibre que la trace détecte. Une copie qui se contente d'écrire « les spectres
sont égaux donc les matrices sont semblables » commet l'erreur que la question est construite pour
piéger : l'égalité des spectres n'entraîne pas la similitude, même pour des matrices diagonalisables.

**IV — Calcul des coefficients de** $S$ **à l'aide d'un dénombrement dans un graphe**

**Question 13**

**Stratégie.** On liste $\Omega_{2,2}$ en organisant l'énumération : un chemin est une suite de déplacements
« vers le bas » ( $i + 1$) et « vers la droite » ( $j + 1$), et il est entièrement déterminé par l'ordre de
ces déplacements. Cette remarque, énoncée en toute généralité, donne aussitôt la formule par une
bijection avec les parties de cardinal $i$ d'un ensemble à $i + j$ éléments.

**Rédaction.** On suppose $n \geq 2$ pour que le sommet $(2,2)$ existe.
(fa«ubtTaeosxua»tctc:ehm $($ e $i$ m$,$ e $j$ ni$)$ nt $\rightarrow$ ddeeu $($ x $\Omega i +^{2}a^{,}r^{2}$ c $1$ sc$,$ o $jb$ m$)$)emtoeudne $d$ cuex(«paardrcrslo'i $d$ utne;iq»leu:ech $($ ae $i$ rm$,$ c $j$ i$)$ n $s\rightarrow$ e $\rightarrow$ st $(i($ d$,0$ é $j,$ t $0$ e $+)$ r,m $1$ p$)$ i)nu.éisPpeaonrucrhl'aoaîrlnldeerredddeesan $($ a $0$ sr$,$ cl $0$ es$)$ qduàee $($ lt $2$ oy$,$ np $2$ e$)$ lei $b$ sl

effectue. Les six ordres possibles $bbdd$, $bdbd$, $bddb$, $dbbd$, $dbdb$, $ddbb$ donnent :

$\Omega_{2,2} = \bigl\{ s \rightarrow (0,0) \rightarrow (1,0) \rightarrow (2,0) \rightarrow (2,1) \rightarrow (2,2),$
$s \rightarrow (0,0) \rightarrow (1,0) \rightarrow (1,1) \rightarrow (2,1) \rightarrow (2,2),$
$s \rightarrow (0,0) \rightarrow (1,0) \rightarrow (1,1) \rightarrow (1,2) \rightarrow (2,2),$
$s \rightarrow (0,0) \rightarrow (0,1) \rightarrow (1,1) \rightarrow (2,1) \rightarrow (2,2),$
$s \rightarrow (0,0) \rightarrow (0,1) \rightarrow (1,1) \rightarrow (1,2) \rightarrow (2,2),\bigr\}$
$s \rightarrow (0,0) \rightarrow (0,1) \rightarrow (0,2) \rightarrow (1,2) \rightarrow (2,2) ,$

soit $\vert\Omega_{2,2}\vert = 6 = \bigl(_{2}^{4}\bigr)$. $2$

sl'oamuCtmraees.dUgeénsndécehrauelxm. cinSooodrietdo $s($ n $i$ à$,$ n $j($ é$)i$ e$,$ s $\in j$,$)$ e $\left[$ et $0$ sa$,$ tu $n$ dg $\right]$ omn.ecnCftoheramdq'éuexedaeaclrt'ceamrdceen $s$ t $G\rightarrow1^{n}$ l $($'a $0$ uu$,$ nt $0$ er$)$ edseuqsiuvdeied $s$ uex $\rightarrow i$ c $+$ o $($ o $j0$ r$,$ ad $0$ roc$)$ nsn,aéudegosmnsteaennxtseamcdtoeedm $1$ ifienelart

$i$ de type $b$ et $j$ de type $d$.
arcsCdoenstiydpéero $b$ n.sEl'laleppeslitcabtiieonndqéufiin,ieà eutn $\vert E$ te $\vert$ l $=$ ch $i$ e.min, associe l'ensemble $E \subset \left[1,i + j\right]$ des rangs des

• Injective : la donnée de $E$ détermine la suite des types d'arcs, donc, en partant de $(0,0)$, la suite
• dSdeéusprjlseaoccmteimvmeeent:tssvraéisbciiotpéursto.iqssuaenmteànt $($, $i,$ t $j$ o$)$ u;tetopuasrtliees $E$ somdme e $\left[$ t $1$ s$,i$ in $+$ ter $j$ m $\right]$ éddeiaicraersdoinnatlle $i$ urdséfidneiutxucnoeorsduointenédees

bcoiemnpdriasness $G$ ent.re $0$ et $max(i,j) \leq n$, donc appartiennent à $\left[0,n\right]^{2}$, et tous les arcs utilisés existent

C'est donc un $e^{n}$ bijection de $\Omega_{i,j}$ sur l'ensemble des parties à $i$ éléments de $\left[1,i + j\right]$, d'où

$\forall(i,j) \in \left[0,n\right]^{2}, \vert\Omega_{i,j}\vert = \bigl(i +i j\bigr).$

$\square$

$s$

1 1 1

$(0,0) (0,1) (0,2)$

1 2 3

$(1,0) (1,1) (1,2)$

1 3 6

$(2,0) (2,1) (2,2)$

Fcch'iegesmutrilenes1c:oisnsLtueesnudgreda $s$ pe.hlaeLeq $G$ u $t^{2}$ ea.sbtliEeoannu1gd5rea.sceàs cnôetuéf dneomchbareqsueesstoemxmacettem $(i$ e$,$ n $j$ t$)$ la: mleantroimceb $S$ re c $\vert$ a $\Omega$ l $c^{i,}u^{j}\vert$ lé $=$ e e $\bigl(n^{i+ i}Q^{j}\bigr)$ 8 —de

**Commentaire du correcteur.** Le point technique est la bijection, pas l'intuition : dire « il y a
$\bigl($ l $e^{i+ i}t^{j}$ r $\bigr)$ avcahielmàinmsociatiréilfafiatu.tLcahoviésririfi $i$ cpataisonpadremsiu $i$ r $+$ je $j$ ct»ivsitaénsesetxplelisceituelreln'adprpoliitcaotùioln'anpipsaerstedneaunxceseàns $\left[0$ la$,$ i $n$ ss $\right]$ e $2$

est utilisée : sans elle, on aurait compté des chemins sortant du graphe. Enfin, on n'oublie pas l'arc
initial $s \rightarrow (0,0)$ : il est unique et n'apporte aucun choix, mais il fait partie de chaque chemin.

**Question 14**

**Stratégie.** L'énoncé donne la décomposition à utiliser : couper un chemin de $A_{k}$ au moment où
il traverse la « diagonale » $\{$ somme des coordonnées $= i\}$. Le dénombrement de chaque morceau
se ramène à Q13. Pour le système complet, on observe que la somme des coordonnées augmente
exactement de $1$ à chaque arc : la valeur $i$ est donc atteinte une fois et une seule.

**Rédaction.** Fixons $(i,j) \in \left[0,n\right]^{2}$. On munit l'univers $\Omega_{i,j}$ de la probabilité $u_{2}$ niforme.

et $0$ C $\leq$ al $i$ cu$-$ l $k$ de $\leq\vert Ai_{k}\leq\vert$. $n$ S)o.itU $k$ n $\in$ ch $\left[$ e $0$ m$,i$ i $\right]$ n. dLee $A$ somsme detéc $($ o $k$ m$,i$ p$-$ os $k$ e$)$ daepfpaaçrotnienutnibqiueen eàn $\left[$ l $0$ a$,n$ co $\right]$ nc(actaérn $0$ at $\leq$ ion $k \leq i \leq n$
$k$
•• ddso''uuitnn $j$ cchhaeremcmsiinnauddeteo $s$ t $($ a $k$ àl$,$, $(ik$ e$-$ t$,i$ l $k-$ e$)$ m $k$ à$)$ ê $($ m: $i,$ ei $j$ l$)$ ayr:geunumnae $\bigl($ tn $e^{k}$ t $l^{+}d^{(}c^{i k}$ e $h^{-}e^{k}$ b $m^{)}$ i $\bigr)$ jien $=$ ctci $\bigl($ o $o^{i k}$ nm $\bigr)$ ppqoaurr'etQen1 $i$ Q3$-$ 1;3 $k$ eanrcdson $b$ neet $\bigl(j j-\bigr)(i$ ($-$ no $k$ m$)$ barercnsu $d$ l,,

$i-k$
conformément à la convention de l'énoncé, lorsque $i - k > j$ — et il n'y a effectivement aucun
chemin dans ce cas, la seconde coordonnée ne pouvant décroître).
Réciproquement, toute concaténation de deux tels chemins est un chemin de $A_{k}$. Donc

$\vert A_{k}\vert = \bigl(i\bigr)\bigl( j \bigr).$
$k i - k$

vcoisuitrSeaynusttnèvmeateuutcno $0$ m,seppuulleitss.oamSuomgimtete $\omega$ ndt $\in$ oen $\Omega$ td $e^{i}l^{,}a^{j}1$.soàAmpcmhrèaesqdule'easraccroc $s$ o,r $\rightarrow$ jduosn $($ q $0$ nu$,$ é' $0$ àe$)$ s, $i$ vl $+$ aau $j$ st.o $i$ mC;mnomoetmodneess- $0$ lceo $\leq$ o $(k$ r $i$ d$,i$ o $\leq-$ nn $ik$ é $+)$ e.s $j$ Sd,aulepsrcoehmmemmièerinet

cl'oaorrridvoénen. éDeovnécri $k$ fie $\in k\left[0\geq,i\right]0$,etet $\omega k\in\leq Ai$ cpaorurlacepr $k$ emetièpreoucrooluridosenunlé.e croît le long du chemin et vaut $i$ à
$k$
nesutlluLene;ssleyésvstérènemetimereecrnontmsep $A$ clh $e^{0}$ ta$,.$ nd$.$ g'$.$ ée$,$ v $A$ nén $i^{i}$ elsamonpetnatrdsto.itni(ocCndeudeuxexp $\Omega$ àoudr,enlueixslqeiunsecslosomm $i$ p$-$ mae $k$ tisb $>$ clei- $j$ sdseeotsnsdoteuvsri.éd)uens,iodnon $\Omega c^{i,}d^{j}$ e: p $($ r $Ao^{k}$ b$)a^{k}b^{\in}i^{\left[}l^{0}$ i $t^{,i}é^{\right]}$

$i,j$

Conclusion. En dénombrant $\Omega_{i,j}$ selon cette partition et en utilisant Q13 :

$\bigl(i + j\bigr) = \vert\Omega_{i,j}\vert = \sum_{k=0}^{i}\vert A_{k}\vert =\Rightarrow \bigl(i + j\bigr) = \sum_{k=0}^{i}\bigl(i\bigr)\bigl( j \bigr).$

$i i k i - k$

$\square$

**Commentaire du correcteur.** Trois exigences. (i) La décomposition d'un chemin de $A_{k}$ doit
être annoncée bijective dans les deux sens : l'énoncé souffle la première moitié (« un chemin de $A_{k}$
est constitué de... »), il reste à dire que la réciproque fonctionne, faute de quoi on n'obtient qu'une
inégalité. (ii) L'argument « la somme des coordonnées augmente de $1$ à chaque arc » est l'unique
justification correcte de l'incompatibilité et de l'exhaustivité ; invoquer un vague « le chemin passe
forcément par un de ces sommets » n'est pas une preuve. (iii) Il faut traiter le cas $i - k > j$, où $A_{k}$
est vide : la convention $\bigl(_{i-k}^{j}\bigr) = 0$ rappelée en tête d'énoncé n'est pas là par hasard.

**Question 15**

**Stratégie.** On écrit le coefficient $(i,j)$ du produit $S = LU$ en fonction des $\bigl(_{\cdot}^{\cdot}\bigr)$, pu $\bigl($ i $s_{i}\bigr)$ on r $\bigl($ a $m_{i}$ è $\bigr)$ ne la
somme obtenue à celle de Q14 par le changement d'indice $k \mapsto i - k$ et la symétrie $k = i_{-k}$ .

**R** Do **é** n **d** c **action.** Soit $(i,j) \in \left[0,n\right]^{2}$. Comme $L = U^{\top}$, on a $L_{i,k} = U_{k,i} = \bigl(_{k}^{i}\bigr)$ (Q3), et $U_{k,j} = \bigl(_{k}^{j}\bigr)$.

$S_{i,j} = (LU)_{i,j} = \sum_{k=0}^{n}L_{i,k}U_{k,j} = \sum_{k=0}^{n}\bigl(ki\bigr)\bigl(kj\bigr) = \sum_{k=0}^{i}\bigl(ki\bigr)\bigl(kj\bigr),$

la dernière égalité parce que $\bigl(_{k}^{i}\bigr) = 0$ dès que $k > i$.

(quiUdtéilcirsiotn $\left[$ s $0$ l$,$ a $i\right]$ syqmuaéntrdie $k\bigl(_{k}d^{i}\bigr)$ éc $=$ rit $\bigl(_{i}\left[_{-}0_{k}^{i},i\bigr)\right]$,)v:alable pour $0 \leq k \leq i$, puis le changement d'indice $m = i-k$

$S_{i,j} = \sum_{k=0}^{i}\bigl( i \bigr)\bigl(j\bigr) = \sum_{m=0}^{i}\bigl( i \bigr)\bigl( j \bigr) = \bigl(i + j\bigr)$

$i - k k m i - m i$

d'après Q14. D'où $\bigl( \bigr)$
$\forall(i,j) \in \left[0,n\right]^{2}, S_{i,j} = i +i j .$

Contrôle. Pour $n = 2$ cela donne $\left(\left(111 123 136\right)\right)$ : c'est bien la matrice $S$ calculée en Q8, et ce sont

les neuf nombres portés par la figure 1. $\square$

d **C** deu **o** $U$ **m** co, **m** esffie **e** sc **n** ii **t** enn **a** dt **i** i **r** cb **e** eisn **d** os **u** mon **c** it **o** a **r** lé **r** cin **e** hv **c** ao **t** n **e** qg **u** uéés **r**.e**.** LaveLeecchsseaaunlgcreoimnsqdeuintetioedns'tidndedeivccaoelniddfoointitédêr $0$ etr $\leq Le^{i}é^{,}k^{k}$ cra $\leq$ ivte $i$ (c. $m\bigl(L^{k i}=$ e $\bigr)$ :c $i$ o $L-$ ntér $k$ tôa)l,netestlualratr $n$ asyn $=$ mspé $2$ otsrnéieee

coûte rien et sécurise toute la sous-partie.

## Partie B — Étude d'une suite et d'une série entière

**I — Étude d'une suite**

**Question 16**

**Stratégie.** Application directe de la relation de récurrence en $n = 1$ puis $n = 2$.

**Rédaction.** La relation $a_{n+1} = n(a_{n} + a_{n-1})$ vaut pour $n \in \mathbb{N}^{\ast}$. Donc

$a_{2} = 1 \times (a_{1} + a_{0}) = 1 \times (0 + 1) = 1, a_{3} = 2 \times (a_{2} + a_{1}) = 2 \times (1 + 0) = 2.$

$a_{2} = 1, a_{3} = 2.$
$\square$

**Commentaire du correcteur.** Une ligne. L'unique erreur possible est de décaler l'indice du
facteur : c'est bien $n$ (et non $n + 1$) qui multiplie la parenthèse, donc $a_{2}$ s'obtient avec $n = 1$.

**Question 17**

**Stratégie.** La récurrence est d'ordre $2$ : on initialise la liste avec $[a_{0},a_{1}] = [1,0]$ et on ajoute les
termes suivants un par un. Le cas $n = 0$ doit être isolé, sans quoi la liste renvoyée aurait deux
éléments au lieu d'un.

**Rédaction.**

`def liste_an(n):`
```
"""Renvoie la liste [a_0, a_1, ..., a_n]."""
if n == 0:
return [1]
a = [1, 0] # a_0 et a_1
for k in range(1, n): # a[k+1] = k * (a[k] + a[k-1])
a.append(k * (a[k] + a[k - 1]))
return a
```
Correction. La boucle maintient l'invariant : « avant l'itération d'indice $k$, la liste `a` vaut
$[a_{0},...,a_{k}]$ ». Il est vrai avant la première itération ( $k = 1$, liste $[a_{0},a_{1}]$) ; s'il est vrai avant
l'itération $k$, l'instruction ajoute $k (a_{k} +a_{k-1}) = a_{k+1}$, donc il est vrai avant l'itération $k +1$. Après
la dernière itération ( $k = n - 1$), la liste vaut $[a_{0},...,a_{n}]$. Pour $n = 1$, la boucle `range(1,1)` est
vide et la liste $[1,0]$ est bien $[a_{0},a_{1}]$.
Exécution. `liste_an(6)` renvoie `[1, 0, 1, 2, 9, 44, 265]`, conforme à Q16 pour $a_{2}$ et $a_{3}$.

**Commentaire du correcteur.** Deux fautes coûteuses. La première est d'oublier le cas $n = 0$ :
la liste $[1,0]$ contient un terme de trop. La seconde est de se tromper de borne dans `range` : il faut
$n - 1$ itérations pour passer de $[a_{0},a_{1}]$ à $[a_{0},...,a_{n}]$, d'où `range(1, n)`. On veillera aussi à ce que
la fonction renvoie la liste et ne se contente pas de l'afficher.

**Question 18**

**Stratégie.** La récurrence fait intervenir les deux termes précédents : il faut une récurrence double,
avec deux initialisations et une hérédité portant sur deux rangs.

**Rédaction.** Pour $n \in \mathbb{N}$, notons $\mathcal{P}(n)$ la propriété : « $a_{n} \in \mathbb{N}$ et $a_{n+1} \in \mathbb{N}$ ».
Initialisation. $a_{0} = 1 \in \mathbb{N}$ et $a_{1} = 0 \in \mathbb{N}$, donc $\mathcal{P}(0)$ est vraie.
Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{P}(n)$ soit vraie, c'est-à-dire $a_{n} \in \mathbb{N}$ et $a_{n+1} \in \mathbb{N}$. Alors, la relation
de récurrence appliquée en $n + 1 \in \mathbb{N}^{\ast}$ donne

$a_{n+2} = (n + 1)\bigl(a_{n+1} + a_{n}\bigr),$

produit et somme d'entiers naturels, donc $a_{n+2} \in \mathbb{N}$. Ainsi $\mathcal{P}(n + 1)$ est vraie.
Conclusion. Par récurrence, $\mathcal{P}(n)$ est vraie pour tout $n \in \mathbb{N}$, donc

$\forall n \in \mathbb{N}, a_{n} \in \mathbb{N}.$

$\square$

**Commentaire du correcteur.** Une récurrence simple ne suffit pas : de « $a_{n} \in \mathbb{N}$ » seul on ne
peut rien tirer sur $a_{n+1}$, qui dépend aussi de $a_{n-1}$. Le format à deux crans (ou une récurrence
forte) est obligatoire. On notera que $\mathbb{N}$ est ici stable par somme et par produit — c'est ce qui rend
l'hérédité immédiate ; le même schéma appliqué à $\mathbb{Z}$ n'aurait pas donné la positivité.

**Question 19**

**S** ob **t** t **r** i **a** e **t** n **é** t **g** e **i** n **e.** facMtoêrmisaenstch $(n$ ém$-$ a $1$ d$)$ e$!$.récurrence double. Le calcul clé est $n\bigl(n!+(n-1)!\bigr) = (n+1)!$, qu'on

**Rédaction.** Notons $\mathcal{Q}(n)$ : « $a_{n} \leq n!$ et $a_{n+1} \leq (n + 1)!$ ».
Initialisation. $a_{0} = 1 = 0!$ et $a_{1} = 0 \leq 1 = 1!$ : $\mathcal{Q}(0)$ est vraie.
Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{Q}(n)$ soit vraie. Comme $a_{n} \geq 0$ et $a_{n+1} \geq 0$ (Q18), et comme
$n + 1 \geq 1 > 0$, on peut majorer :

$a_{n+2} = (n + 1)\bigl(a_{n+1} + a_{n}\bigr) \leq (n + 1)\bigl((n + 1)! + n!\bigr).$

Or $(n + 1)! + n! = n!\bigl((n + 1) + 1\bigr) = n!(n + 2)$, donc

$a_{n+2} \leq (n + 1)n!(n + 2) = (n + 1)!(n + 2) = (n + 2)!.$

Ainsi $\mathcal{Q}(n + 1)$ est vraie.

Conclusion.
$\forall n \in \mathbb{N}, a_{n} \leq n!.$

$\square$

**Commentaire du correcteur.** La majoration $a_{n+1} + a_{n} \leq (n + 1)! + n!$ demande que les deux
majorations soient utilisées simultanément : c'est encore une récurrence double. Elle demande aussi
implicitement que le facteur $(n+1)$ soit positif — c'est le cas, mais on ne multiplie pas une inégalité
par un nombre sans en connaître le signe. Le calcul $(n + 1)! + n! = (n + 2)n!$ se contrôle sur $n = 1$
: $2 + 1 = 3 = 3 \times 1 \checkmark$.

**Question 20**

**Stratégie.** Trois demandes distinctes. La convergence et la limite viennent du développement en
série entière de l'exponentielle, évalué en $-1$. L'encadrement, lui, ne s'obtient pas du théorème des
séries alternées seul (qui ne donne que la convergence) : on démontre que les suites $(S_{2p})$ et $(S_{2p+1})$
sont adjacentes, ce qui livre l'encadrement pour tout rang.

**Rédaction.** Convergence et limite. Le développement en série entière usuel de l'exponentielle,
$e^{x} = \sum^{+\infty}_{k=0} \frac{x^{k}}{k!}$ de rayon de convergence infini, est valable pour tout $x \in \mathbb{R}$. En $x = -1$ :

$\sum_{k=0}^{+\infty} \frac{(-1)^{k}}{k!}$ converge et $\sum_{k=0}^{+\infty} \frac{(-1)^{k}}{k!} = e^{-1} = \frac{1}{e}.$

Autrement dit $S_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{1}{e}$.

Encadrement. Étudions les deux sous-suites extraites. Pour $p \in \mathbb{N}$ :

$S_{2p+2} - S_{2p} = \frac{(-1)^{2p+1}}{(2p + 1)!} + \frac{(-1)^{2p+2}}{(2p + 2)!} = \frac{1}{(2p + 2)!} - \frac{1}{(2p + 1)!} \leq 0,$

car $(2p + 2)! \geq (2p + 1)!$ : la suite $(S_{2p})_{p\in\mathbb{N}}$ est décroissante. De même

$S_{2p+3} - S_{2p+1} = \frac{1}{(2p + 2)!} - \frac{1}{(2p + 3)!} \geq 0,$

donc $(S_{2p+1})_{p\in\mathbb{N}}$ est croissante. Enfin $S_{2p} - S_{2p+1} = \frac{1}{(2p + 1)!} -_{p}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$.

Les suites $(S_{2p})$ et $(S_{2p+1})$ sont donc adjacentes ; elles convergent vers une même limite, qui est
nécessairement $\frac{1}{e}$ (limite de $(S_{n})$). De plus, pour des suites adjacentes, la limite commune $\ell$ vérifie
$S_{2p+1} \leq \ell \leq S_{2p}$ pour tout $p$ :
$\forall p \in \mathbb{N}, S_{2p+1} \leq \frac{1}{e} \leq S_{2p}.$

En traduisant selon la parité de $n$ :

$\forall n \in \mathbb{N}, \bigl(n$ impair $\bigr) S_{n} \leq \frac{1}{e} \leq S_{n+1}$ ou $\bigl(n$ pair $\bigr) S_{n+1} \leq \frac{1}{e} \leq S_{n}.$

On retiendra la conséquence quantitative, utilisée en Q21 :

$\vert\frac{1}{e} - S_{n}\vert \leq \vert S_{n+1} - S_{n}\vert = \frac{1}{(n + 1)!}.$

$\square$

$1 S_{n}$

$1/e$
$0.75$

$S^{n} 0.5$

$0.25$

$0$
$0 1 2 3 4 5 6 7$
$n$

Figure 2: Les sommes partielles $S_{n} = \sum^{n}_{k=0} \frac{(-1)^{k}}{k!}$ encadrent alternativement $1/e \simeq 0,3679$ : les rangs
pceaiqrsuipraernadul-'deenscsaudsr,elmesenratnegxstriêmmpeamiresnptarraepnidde.essous. L'écart $\vert S_{n} - 1/e\vert$ est majoré par $1/(n + 1)!$,

**Commentaire du correcteur.** Le piège est de croire que le théorème des séries alternées suffit
: dans sa formulation du programme, il conclut à la convergence et à rien d'autre. L'encadrement
dlaemmaonndoétosn'oiebtdieen $\bigl(t_{\frac{1}{k!}}$ p $\bigr)$ ar: le'allreguemstednétcdroeissssaunitteesaaudjsaecnesntlaesr,geq,up'iulifsaquute $d_{\frac{1}{0!}}$ on $=$ c $r_{\frac{1}{1!}}$ éd $=$ ige $1$ r.—Atdt'eonùtiolenparuesmsiieàr

encadrement $S_{1} = 0 \leq \frac{1}{e} \leq 1 = S_{0}$, qui est bien large et non strict. Enfin, la limite ne se « devine »
pas : elle se lit sur le développement en série entière de $e^{x}$ en $x = -1$.

**Question 21**

**Stratégie.** L'égalité $a_{n} = n!S_{n}$ se prouve par récurrence double, en injectant la définition $S_{n+1} =$
$S_{n} + \frac{(-1)^{n+1}}{(n+1)!}$ dans le calcul. La caractérisation comme plus proche entier découle ensuite de la

tmoaujtojruasttioenin $\vert1$ su$/$ ffi $e-$ sa $Sn_{n}$ te $\vert$. $\leq \frac{1}{(n+1)!}$ obtenue en Q20 ; le rang $n = 1$ se traite à part, la majoration y étant

**Rédaction.** Première partie. Notons $\mathcal{R}(n)$ : « $a_{n} = n\bigl(!S_{n}$ et $\bigr) a_{n+1} = (n + 1)!S_{n+1}$ ».
Initialisation. $0!S_{0} = 1 \times 1 = 1 = a_{0}$ et $1!S_{1} = 1 \times 1 - 1 = 0 = a_{1}$ : $\mathcal{R}(0)$ est vraie.
Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{R}(n)$ soit vraie. Alors, en appliquant la relation de récurrence en
$n + 1 \in \mathbb{N}^{\ast}$ :

$a_{n+2} = (n + 1)\bigl(a_{n+1} + a_{n}\bigr) = (n + 1)\bigl((n + 1)!S_{n+1} + n!S_{n}\bigr).$

Or $S_{n} = S_{n+1} - \frac{(-1)^{n+1}}{(n + 1)!}$, donc $n!S_{n} = n!S_{n+1} - \frac{(-1)^{n+1}}{n + 1}$ et

$a_{n+2} = (n + 1)\Bigl((n + 1)!S_{n+1} + n!S_{n+1} - \frac{(-1)^{n+1}}{n + 1}\Bigr)$

$= (n + 1)S_{n+1}\bigl((n + 1)! + n!\bigr) -_{n}(-_{+2}1)^{n+1}$

$= (n + 1)S_{n+1} (n + 2)n! + (-1)$ car $(n + 1)! + n! = (n + 2)n!$
$= (n + 2)!S_{n+1} + (-1)^{n+2}$
$= (n + 2)!\Bigl(S_{n+1} + \frac{(-1)^{n+2}}{(n + 2)!}\Bigr) = (n + 2)!S_{n+2}.$

Donc $\mathcal{R}(n + 1)$ est vraie, et par récurrence

$\forall n \in \mathbb{N}, a_{n} = n!S_{n}.$

Seconde partie. Soit $n \in \mathbb{N}^{\ast}$. D'après Q20, $\vert\frac{1}{e} - S_{n}\vert \leq \frac{1}{(n + 1)!}$, donc, en multipliant par $n! > 0$

:
$\vert\frac{n!}{e} - a_{n}\vert = n!\vert\frac{1}{e} - S_{n}\vert \leq \frac{n!}{(n + 1)!} = \frac{1}{n + 1}.$

• Si $n \geq 2$ : $\frac{1}{n + 1} \leq \frac{1}{3} < \frac{1}{2}$, donc $\vert\frac{n!}{e} - a_{n}\vert < \frac{1}{2}$.

• Si $n = 1$ : $a_{1} = 0$ et $\vert\frac{1!}{e} - a_{1}\vert = \frac{1}{e}$. Or $e > 2$ donc $\frac{1}{e} < \frac{1}{2}$.

Dans tous les cas, $\vert\frac{n!}{e} - a_{n}\vert < \frac{1}{2}$, et $a_{n} \in \mathbb{N} \subset \mathbb{Z}$ par Q18.

Unicité. Si $m \in \mathbb{Z}$ vérifie aussi $\vert\frac{n!}{e} - m\vert < \frac{1}{2}$, alors l'inégalité triangulaire donne

$\vert m - a_{n}\vert \leq \vert m - \frac{n!}{e}\vert + \vert\frac{n!}{e} - a_{n}\vert < \frac{1}{2} + \frac{1}{2} = 1.$

Un entier de valeur absolue strictement inférieure à $1$ est nul, donc $m = a_{n}$.

$\forall n \in \mathbb{N}^{\ast}, a_{n}$ est l'unique entier tel que $\vert\frac{n!}{e} - a_{n}\vert < \frac{1}{2} : a_{n}$ est le plus proche entier de $\frac{n!}{e}.$

$\square$

**Commentaire du correcteur.** La question porte tout le reste du problème : c'est ici qu'il
faut être irréprochable. Trois points. (i) La récurrence est double et l'hérédité doit faire apparaître
$(n+1)!+n! = (n+2)n!$ — la faute de calcul la plus fréquente consiste à écrire $(n+1)!+n! = (n+1)n!$.
(ii) Le rang $n = 1$ doit être traité à part : la majoration générale y donne $\frac{1}{2}$, borne qui n'est pas
strictement inférieure à $\frac{1}{2}$. (iii) L'unicité n'est pas offerte par l'énoncé : elle se démontre en trois
lignes par l'inégalité triangulaire, et sans elle la formulation « l'unique entier tel que... » n'est pas
justifiée.

**Question 22**

**Stratégie.** Un équivalent se démontre en formant le quotient et en montrant qu'il tend vers $1$. Il
faut d'abord s'assurer que le dénominateur ne s'annule pas.

**Rédaction.** Pour tout $n \in \mathbb{N}$, $\frac{n!}{e} > 0$, donc le quotient ci-dessous est bien défini. Par Q21,

$\frac{a_{n}}{n!/e} = \frac{n!S_{n}}{n!/e} = eS_{n}.$

Or $S_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{1}{e}$ (Q20), donc $eS_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow e \times \frac{1}{e} = 1$. Par définition de l'équivalence,

$a_{n} n_{\rightarrow}\sim_{+\infty} \frac{n!}{e}.$

$\square$

**C** »dé **o** sna **m** onms **m** ifno **e** ar **n** mt **t** e **a** eu **i** rr **r** l **e** neo **d** qnu **u** ont **c** ui **o** el.n **rr** tO **e**:n **c** c **t** r' **e** ee **u** smt **r** a**.** larqdQuéeufirenasittqiiuooenn ldc'oéequlur'étievq,aulmievnaatliesenosctnecnqo'uméicpdriaottiitpbaêlestr«eava $S$ ep $c^{n}$ pQ $\rightarrow$ liq1u9 $1$ é$/$ (e $ea$,deot $\leq$ necl $n$ le $a!)^{n}$ exe $\sim$ itgea $n$ v$!$ u$/$ en $e$ c

$n$
les valeurs numériques : $a_{6} = 265$ et $6!/e = 720/e \simeq 264,9$.

**II — Étude d'une série entière**

**Question 23**

$r$ **St** $\geq$ **ra** $0$ **té** te **g** l **i** s **e** q**.** ueP $\bigl(o_{\frac{an}{n!}}$ ur $rl_{n}$ e $\bigr)$ rsaoyiotnb,oornnépea—rt deet loanduétfiilnisitei $o_{\frac{an}{n!}}$ n d $=$ u $S$ pro $\rightarrow$ gr $a_{\frac{1}{e}}$ m$/=$ m $0$ e —: bo $R$ rneéset plaoubror $r$ n $<$ e s $1$ u,pnéorineubroerndéees
$n$
pour $r > 1$. Pour l'équation différentielle, on dérive terme à terme (licite dans l'intervalle ouvert de
convergence) et on regroupe les coefficients de $x^{m}$ en injectant la relation de récurrence.

**Rédaction.** Rayon de convergence. Posons $c_{n} = \frac{a_{n}}{n!}$. Par Q21, $c_{n} = S_{n}$, et par Q20, $0 = S_{1} \leq$

$S_{n} \leq S_{0} = 1$ pour tout $n$ ainsi que $S_{n} \rightarrow \frac{1}{e} > 0$.

• S $1_{-}$ i , $0R\leq\geq r 1<$. $1$ : $\vert c_{n}r^{n}\vert \leq r^{n} \leq 1$, la suite $(c_{n}r^{n})$ est bornée, donc $R \geq r$. En faisant tendre $r$ vers

• pSai s $r$ b $>$ or $1$ né:e $c,_{n}$ d $ro^{n}$ n $\geq$ c $R\frac{1}{2e}\leq r^{n}r$.poEunr f $n$ aiasassnetztgenradnrde $r$ (pvueirssqu $1e_{+}$, $c_{n}R\rightarrow\leq \frac{1}{e}1$)., et $r^{n} \rightarrow +\infty$ : la suite $(c_{n}r^{n})$ n'est

D'où $R = 1$ .
Équation différentielle. Sur l'intervalle ouvert de convergence $] - 1,1[$, la somme $s$ d'une série
entière est de classe $\mathcal{C}^{\infty}$ et se dérive terme à terme :

$s(x) = \sum_{n=0}^{+\infty} \frac{a_{n}}{n!}x^{n}, s^{\prime}(x) = \sum_{n=1}^{+\infty}n \frac{a_{n}}{n!}x^{n-1} = \sum_{n=1}^{+\infty} \frac{a_{n}}{(n - 1)!}x^{n-1} = \sum_{m=0}^{+\infty} \frac{a_{m+1}}{m!}x^{m}.$

D'abord, $s(0) = \frac{a_{0}}{0!} = 1$ : la condition initiale est satisfaite.

Ensuite, sur $]-1,1[$ (où toutes les séries écrites convergent, ce qui autorise à les soustraire terme
à terme) :

$(1 - x)s^{\prime}(x) = \sum_{m=0}^{+\infty} \frac{a_{m+1}}{m!}x^{m} - \sum_{m=0}^{+\infty} \frac{a_{m+1}}{m!}x^{m+1} = \sum_{m=0}^{+\infty} \frac{a_{m+1}}{m!}x^{m} - \sum_{m=1}^{+\infty} \frac{a_{m}}{(m - 1)!}x^{m}$

$= \frac{a_{1}}{0!} +\sum_{m=1}^{+\infty}\bigl(\frac{a_{m+1}}{m!} - \frac{a_{m}}{(m - 1)!}\bigr)x^{m}.$

$\{_{=}\}\{_{0}\}$

Pour $m \geq 1$, la relation de récurrence donne $a_{m+1} = m(a_{m} + a_{m-1})$, et $\frac{a_{m}}{(m - 1)!} = \frac{ma_{m}}{m!}$, donc

$\frac{a_{m+1}}{m!} - \frac{a_{m}}{(m - 1)!} = \frac{ma_{m} + ma_{m-1} - ma_{m}}{m!} = \frac{ma_{m-1}}{m!} = \frac{a_{m-1}}{(m - 1)!}.$

Par conséquent
$(1 - x)s^{\prime}(x) = \sum_{m=1}^{+\infty} \frac{a_{m-1}}{(m - 1)!}x^{m} = x\sum_{k=0}^{+\infty} \frac{a_{k}}{k!}x^{k} = xs(x).$

Ainsi $(1 - x)s^{\prime}(x) - xs(x) = 0$ sur $] - 1,1[$ et $s(0) = 1$ :

$s$ est solution sur $] - 1,1[$ du système $\Bigl\{y(1(0-) =x)y1^{\prime}.- xy = 0$

$\square$

**Commentaire du correcteur.** Deux exigences. (i) Le rayon : il faut traiter les deux inégalités
n $R$ la'e $\geq$ lsitm $1$ pitaeestqg $R$ urai $\leq$ tduoi $1$ tn.enL:e'ea $R$ lrleg $\leq$ usme $1$ jeu—nstti«sfiaen $c^{n}$ spa $\rightarrow$ erllele$,^{\frac{1}{e}}$ to$/=$ hné $0$ onre»èmpseeeurdttudriaceonnusrclsoenssucdlrueluraex.sso(emini)ms,Lemadad'iuésnrciev'easséttrioilenaetnneotrinmè-rene,uàlvlaitteléarbmdleee

sur l'intervalle ouvert de convergence. Le décalage d'indice ( $m = n - 1$) est le lieu des fautes ; on
contrôle le résultat en comparant les termes constants : $(1 - x)s^{\prime}(x)$ a pour terme constant $a_{1} = 0$,
et $xs(x)$ aussi.

**Question 24**

**Stratégie.** L'équation $(1-x)y^{\prime}-xy = 0$ se met sous la forme normalisée $y^{\prime}-a(x)y = 0$ sur $]-1,1[$
(où $1- x$ ne s'annule pas) ; on applique le cours sur les équations différentielles linéaires homogènes
du premier ordre, puis on détermine la constante par la condition initiale.

**Rédaction.** Sur $I =] - 1,1[$, $1 - x > 0$, donc l'équation $(1 - x)y^{\prime} - xy = 0$ équivaut à

$y^{\prime} - a(x)y = 0, a(x) = \frac{x}{1 - x}.$

La fonction $a$ est continue sur $I$ (quotient de fonctions continues à dénominateur ne s'annulant pas).
Le cours affirme que les solutions de cette équation homogène sur $I$ sont exactement les $x \mapsto K e^{A(x)}$,
$K \in \mathbb{R}$, où $A$ est une primitive de $a$ sur $I$.

Cherchons $A$. Pour $x \in I$,

$a(x) = \frac{x}{1 - x} = \frac{-(1 - x) + 1}{1 - x} = -1 + \frac{1}{1 - x},$

donc $A(x) = -x - ln(1 - x)$ convient (elle est bien définie car $1 - x > 0$ sur $I$, et $A(0) = 0$). Alors

$e^{A(x)} = e^{-x} e^{-ln(1-x)} = \frac{e^{-x}}{1 - x}.$

Les solutions sur $I$ sont donc les $x \mapsto K \frac{e^{-x}}{1 - x}$, $K \in \mathbb{R}$.

La condition initiale $y(0) = 1$ donne $K \frac{e^{0}}{1} = K = 1$. Le théorème de Cauchy linéaire garantit

l'unicité de la solution du problème de Cauchy ; comme $s$ en est solution (Q23), on conclut :

$\forall x \in] - 1,1[, s(x) = \frac{e^{-x}}{1 - x}.$

$\square$

$y$
$4$
$x = 1$

$3$

$2$

$s(0) = 1$
$1$

$x$

$-1 -0.5 0.5 1$

Figure 3: La somme $s(x) = \frac{e^{-x}}{1 - x}$ sur l'intervalle ouvert de convergence $] - 1,1[$. Comme $s^{\prime}(x) =$

$\frac{x}{1-x}s(x)$, la fonction décroît sur $] - 1,0[$, atteint son minimum $s(0) = 1$, puis croît et diverge vers
$+\infty$ en $1^{-}$ : la singularité en $x = 1$ est la raison géométrique pour laquelle le rayon de convergence
vaut $1$.

**Commentaire du correcteur.** Trois précautions. (i) Diviser par $1 - x$ suppose $x /= 1$ : le dire,
et rappeler que l'on travaille sur $] - 1,1[$. (ii) La primitive $-ln(1 - x)$ s'écrit sans valeur absolue
$K$ parncee qsueed $1$ ev$-$ in $x$ e $>$ pa $0$ ss:urla $I$ c;oéncdriirteio$-$ n $lyn(\vert01)-=x\vert1$ nd'eositt pêatrsefaaupxplmiqauiéseoàblilg'eexàprdeisssciuonterg.én(iéiir)alLea. cLoansftoarnmtee

du résultat est à retenir : $\frac{1}{1-x}$ est la série génératrice exponentielle des $n!$, et $e^{-x}$ celle des signes
alternés — c'est cette factorisation que la question 25 va exploiter.

**Question 25**

**Stratégie.** Le produit $e^{x} s(x)$ vaut $\frac{1}{1-x}$ d'après Q24 : ses dérivées successives en $0$ se calculent
explicitement. La formule de Leibniz développe la même dérivée comme une somme de produits,
où les dérivées de $s$ en $0$ s'identifient aux $a_{k}$ par la relation entre coefficients d'une série entière et
dérivées en $0$.

**Rédaction.** Posons $f(x) = e^{x} s(x)$ pour $x \in] - 1,1[$. Par Q24,
$f(x) = e^{x} \cdot \frac{e^{-x}}{1 - x} = \frac{1}{1 - x}.$

Dérivées de $f$. Montrons par récurrence que $f^{(p)}(x) = \frac{p!}{(1 - x)^{p+1}}$ sur $] - 1,1[$. C'est vrai pour

$p = 0$. Si c'est vrai au rang $p$, alors en dérivant $x \mapsto p!(1-x)^{-(p+1)}$ on obtient $p!(p+1)(1-x)^{-(p+2)} =$
$\frac{(p + 1)!}{(1 - x)^{p+2}}$, d'où le rang $p + 1$. En particulier

$f^{(p)}(0) = p!.$

Lien entre $a_{k}$ et $s^{(k)}(0)$. La somme $s$ d'une série entière de rayon $1$ est $\mathcal{C}^{\infty}$ sur $] - 1,1[$, et ses
coefficients sont liés à ses dérivées en $0$ par $c_{k} = \frac{s^{(k)}(0)}{k!}$. Ici $c_{k} = \frac{a_{k}}{k!}$, donc

$\mathbb{N} (^{k)}$
$\frac{\forall k \in , s (0) = a_{k}.}{x}$

Formule de Leibniz. Les fonctions $x \mapsto e$ et $s$ sont de classe $\mathcal{C}^{\infty}$ sur $] - 1,1[$ ; la formule de
Leibniz donne, pour $p \in \mathbb{N}$,
$f^{(p)}(0) = \bigl(e^{\bullet}s\bigr)^{(p)}(0) = \sum_{k=0}^{p}\bigl(kp\bigr)\bigl(e^{\bullet}\bigr)^{(p-k)}(0)s^{(k)}(0) = \sum_{k=0}^{p}\bigl(kp\bigr)e^{0} a_{k} = \sum_{k=0}^{p}\bigl(kp\bigr)a_{k},$

puisque toutes les dérivées de l'exponentielle valent $e^{x}$, donc $1$ en $0$.
En rapprochant les deux expressions de $f^{(p)}(0)$ :

$\forall p \in \mathbb{N},$ en particulier $\forall p \in \left[0,n\right], p! = \sum_{k=0}^{p}\bigl(kp\bigr)a_{k}.$

Contrôle. $p = 3$ : $\bigl(_{0}^{3}\bigr)a_{0} + \bigl(_{1}^{3}\bigr)a_{1} + \bigl(_{2}^{3}\bigr)a_{2} + \bigl(_{3}^{3}\bigr)a_{3} = 1 + 0 + 3 + 2 = 6 = 3! \checkmark$. $\square$

**Commentaire du correcteur.** Le mécanisme est simple, la rédaction l'est moins : il faut calculer
$f^{(p)}(0)$ de deux façons, et l'énoncé le dit à demi-mot. La première demande la simplification $e^{x}s(x) =$
$\frac{1}{1-x}$ — le point où l'on gagne la question — puis une récurrence pour $f^{(p)}$. La seconde exige de citer
explicitement la relation $c_{k} = s^{(k)}(0)/k!$, faute de quoi les $a_{k}$ n'apparaissent jamais. Un contrôle
numérique sur $p = 2$ ou $p = 3$ prend cinq secondes et détecte une erreur d'indice.
## Partie C — Permutations de $\left[1,n\right]$

**I — Représentations d'une permutation**

**Question 26**

**Stratégie.** On lit la permutation ligne par ligne : le $1$ de la ligne $i$ est en colonne $\sigma(i)$. On trace
ensuite un arc $i \rightarrow \sigma(i)$ pour chaque $i$.

**Rédaction.** Notons $N$ la matrice de la figure 4 de l'énoncé. Ligne par ligne :

$\left(10 00 00 01\right)$

$N = \left(0 0 1 0\right) =\Rightarrow \sigma(1) = 1, \sigma(2) = 4, \sigma(3) = 3, \sigma(4) = 2.$

$0 1 0 0$

bLie-bgoruapclhee( $G2 (\rightarrow\sigma)4$ c $\rightarrow$ om $2$ p)o.rte donc les arcs $1 \rightarrow 1$, $2 \rightarrow 4$, $3 \rightarrow 3$ et $4 \rightarrow 2$ : deux boucles ( $1$ et $3$) et une

$1 3 2 4$

boucle boucle bi-boucle

Figure 4: Le graphe $G(\sigma)$ de la permutation $\sigma \in \mathcal{S}_{4}$ de la figure 4 de l'énoncé : $\sigma(1) = 1$, $\sigma(2) = 4$,
$\sigma(3) = 3$, $\sigma(4) = 2$.

$\square$

**Commentaire du correcteur.** Toute la question tient dans la convention : le coefficient d'indice
$(i,j)$ vaut $1$ si et seulement si $\sigma(i) = j$, donc on lit les lignes pour obtenir les images. Lire les
colonnes revient à tracer le graphe de $\sigma^{-1}$ : ici $\sigma = \sigma^{-1}$, ce qui masquerait l'erreur — raison de plus
pour énoncer la convention avant de dessiner.

**Question 27**

**Stratégie.** Inverse de la précédente : on relève sur la figure le sens de chaque arc, on en déduit $\sigma$,
puis on place un $1$ en position $(i,\sigma(i))$ de chaque ligne.

**Rédaction.** Lecture des flèches de la figure 5 de l'énoncé, pointe par pointe :
• l'arc supérieur va de $1$ vers $2$ (la pointe est sur $2$) : $\sigma(1) = 2$ ;
• l'arc gauche va de $2$ vers $4$ (pointe sur $4$) : $\sigma(2) = 4$ ;
• l'arc inférieur va de $4$ vers $3$ (pointe sur $3$) : $\sigma(4) = 3$ ;
• l'arc droit va de $3$ vers $1$ (pointe sur $1$) : $\sigma(3) = 1$ ;
• la boucle sur $5$ : $\sigma(5) = 5$.

mLaatpriecremruetpartéisoennt $\sigma$ at $\in$ ive $\mathcal{S},^{5}$ doenstt dlaonlicgnlee $i$ cypcolerte $1$ u $\rightarrow$ n u $2$ n $\rightarrow$ ique $4 1\rightarrow$ en $3$ c $\rightarrow$ olon $1$ naec $\sigma$ co $($ m $i)$,peasgtné du point fixe $5$. Sa

$\left(00 10 00 01 00\right)$

$M(\sigma) = \left(\left(10 00 01 00 00\right)\right).$

$0 0 0 0 1$

Contrôle. Chaque ligne et chaque colonne contient exactement un $1$ — condition nécessaire pour
une matrice de permutation, $\sigma$ étant bijective. $\square$

**Commentaire du correcteur.** La seule difficulté est la lecture du sens des arcs : le cycle de la
fidergirsuepruoersititnoiouvnirsnidbeeledssasinnisél'eol.ensLneienresco $1$ lnet $\rightarrow$ rcôylc $2$ elep $\rightarrow$ aàs $4$.l'eL $\rightarrow$ nevce $3$ orsn $\rightarrow$ tdroô $1$ nl,enc«e'eus $M$ tn- $($ às $\sigma$-ed$)$ u $i^{\top}$ rl,e $1$ sdpoaiatnrsllailgenmseeanetrtsicpterairgdoceno $\sigma$ loo $m^{-}n^{1}$ néte(rQi»q2un9ee) pd—oétueurcntlaee

pas cette inversion ; c'est la pointe des flèches qui tranche.

II — Propriétés

**Question 28**

**Stratégie.** On calcule le produit coefficient par coefficient, en écrivant $M(\sigma)_{i,j}$ à l'aide du symbole
de Kronecker : la somme se réduit alors à un unique terme.

**Rédaction.** Pour une permutation $\tau \in \mathcal{S}_{n}$, la définition s'écrit

$M(\tau)_{i,j} = \Bigl\{10$ ssiin $j$ on $=$, $\tau(i)$ c'est-à-dire $M(\tau)_{i,j} = \delta_{j,\tau(i)},$

où $\delta$ désigne le symbole de Kronecker ( $\delta_{a,b} = 1$ si $a = b$, $0$ sinon).
Soit $(i,j) \in \left[1,n\right]^{2}$. Alors

$\bigl(M(\sigma)M(\sigma^{-1})\bigr)_{i,j} = \sum_{k=1}^{n}M(\sigma)_{i,k} M(\sigma^{-1})_{k,j} = \sum_{k=1}^{n}\delta_{k,\sigma(i)} \delta_{j,\sigma}-1_{(k)}.$

Dans cette somme, un seul terme est éventuellement non nul : celui d'indice $k = \sigma(i)$ (les autres ont
$\delta_{k,\sigma(i)} = 0$). Il vaut $\delta_{j,\sigma}-1_{(\sigma(i))} = \delta_{j,i}$. Donc

$M(\sigma)M(\sigma^{-1}) = I_{n}.$

$M(\sigma)$ et $M(\sigma^{-1})$ étant des matrices carrées, cette égalité suffit à conclure qu'elles sont inversibles
et inverses l'une de l'autre :
$M(\sigma)^{-1} = M(\sigma^{-1}).$

$\square$

**Commentaire du correcteur.** L'écriture $M(\tau)_{i,j} = \delta_{j,\tau(i)}$ est l'investissement rentable de toute
la partie : elle sert ici, en Q29 et en Q30. Deux points de rigueur : dire explicitement pourquoi un
seul terme survit dans la somme, et rappeler qu'en dimension finie un inverse à droite d'une matrice
carrée est un inverse tout court (la question ne demande le produit que dans un sens).

**Question 29**

**Stratégie.** Sur le graphe, $\sigma^{-1}(j) = i \Leftarrow\Rightarrow \sigma(i) = j$ : on renverse les arcs. Sur la matrice, la même
équivalence échange les deux indices : on transpose. Combiné à Q28, cela livre l'égalité demandée.

**Rédaction.** Graphes. Par définition, $G(\sigma^{-1})$ a un arc de $i$ vers $j$ si et seulement si $\sigma^{-1}(i) = j$, ce
qui équivaut à $\sigma(j) = i$, c'est-à-dire à la présence d'un arc de $j$ vers $i$ dans $G(\sigma)$. Donc :

$G(\sigma^{-1})$ s'obtient à partir de $G(\sigma)$ en renversant le sens de tous les arcs.

(En particulier les boucles sont conservées, et les bi-boucles aussi.)

Matrices. Pour $(i,j) \in \left[1,n\right]^{2}$ :

$M(\sigma^{-1})_{i,j} = 1 \Leftarrow\Rightarrow \sigma^{-1}(i) = j \Leftarrow\Rightarrow \sigma(j) = i \Leftarrow\Rightarrow M(\sigma)_{j,i} = 1.$

Les deux matrices n'ayant que des $0$ et des $1$ pour coefficients, cela signifie $M(\sigma^{-1})_{i,j} = M(\sigma)_{j,i}$
pour tous $i,j$, c'est-à-dire
$M(\sigma^{-1}) = M(\sigma)^{\top}$

( $M(\sigma^{-1})$ s'obtient donc à partir de $M(\sigma)$ par transposition).

Conclusion. En combinant avec Q28 :

$M(\sigma)^{-1} = M(\sigma^{-1}) = M(\sigma)^{\top}.$

Autrement dit, toute matrice de permutation est une matrice **orthogonale**. $\square$

**Commentaire du correcteur.** L'enchaînement d'équivalences $\sigma^{-1}(i) = j \Leftarrow\Rightarrow \sigma(j) = i$ est le
cœur de la question et doit être écrit : c'est la définition de l'application réciproque, pas une évidence
graphique. On notera la conséquence, réutilisée en Q32 : $M(\sigma)^{\top}M(\sigma) = I_{n}$, c'est exactement la
définition d'une matrice orthogonale.

**Question 30**

**Stratégie.** Même calcul qu'en Q28, avec $\sigma$ à la place de $\sigma^{-1}$.

**Rédaction.** Soit $(i,j) \in \left[1,n\right]^{2}$. Avec la notation de Q28 :

$\bigl(M(\sigma)^{2}\bigr)_{i,j} = \sum_{k=1}^{n}M(\sigma)_{i,k}M(\sigma)_{k,j} = \sum_{k=1}^{n}\delta_{k,\sigma(i)} \delta_{j,\sigma(k)}.$

Seul le terme d'indice $k = \sigma(i)$ peut être non nul, et il vaut $\delta_{j,\sigma(\sigma(i))} = \delta_{j,\sigma}2_{(i)} = M(\sigma^{2})_{i,j}$.
deux(Obnijevcétriiofinesaduep $\left[$ a $1$ s$,$ s $n$ a $\right]$ gedaqnuselu $\sigma i^{2}$-m $=$ êm $\sigma$ e $\circ$, $\sigma$ ceeqstuibdieonnnueneunpesremnsutàat $M$ ion $(\sigma d_{2})$ e.) $\left[1,n\right]$, comme composée de

D'où
$M(\sigma^{2}) = M(\sigma)^{2}.$

$\square$

**Commentaire du correcteur.** Question courte mais décisive : c'est elle qui permet de traduire
une information matricielle ( $M^{2} = I_{n}$) en une information sur la permutation ( $\sigma^{2} = id$) aux questions
34 et 35. Attention à ne pas la « généraliser » à la légère : le calcul analogue donne $M(\sigma)M(\tau) =$
$M(\tau \circ\sigma)$, avec inversion de l'ordre. Cette inversion est sans conséquence ici puisque $\sigma$ commute avec
elle-même, mais elle en aurait ailleurs.

**III — Matrices de permutation diagonalisables**

**Question 31**

**Stratégie.** L'énoncé renvoie à « la matrice introduite en Q25 » : c'est une coquille, la question
25 n'introduit aucune matrice. Le polynôme annoncé étant de degré $4$, il s'agit de la matrice $4 \times 4$
de la figure 4 de l'énoncé, celle de la question 26 — ce que confirme le calcul ci-dessous. On calcule
$det(XI_{4} - N)$ par développement, puis on compare la dimension du sous-espace propre associé à $1$
à sa multiplicité.

**Rédaction.** Lectu $\left($ re $1$ de $0$ l'é $0$ non $0$ c $\right)$ é. On traite la matrice $N$ de la figure 4 de l'énoncé, introduite à la

$0 0 0 1$
question 26 : $N = \left(0 0 1 0\right)$.

$0 1 0 0$
Polynôme caractéristique.

$\left(X 0- 1 X0 00 -01\right)$

$XI4 - N = \left( 0 0 X - 1 0 \right).$

$0 -1 0 X$

En développant selon la première colonne (qui n'a qu'un coefficient non nul) :

$\chi_{N}(X) = (X - 1)det\left(\left(-X01 X 00- 1 -X01\right)\right),$

puis en développant ce déterminant $3 \times 3$ selon sa deuxième ligne :

$\chi_{N}(X) = (X - 1)(X - 1)det\bigl(-X1 -X1\bigr) = (X - 1)^{2}\bigl(X^{2} - 1\bigr) = (X - 1)^{3}(X + 1).$

$\chi_{N} = (X - 1)^{3}(X + 1).$

Diagonalisabilité. $\chi_{N}$ est scindé sur $\mathbb{R}$, de racines $1$ (multiplicité $3$) et $-1$ (multiplicité $1$). Le
critère du cours s'applique : $N$ est diagonalisable si et seulement si, pour chaque valeur propre, la
dimension du sous-esp $\left($ ace propre égale $\right)$ la multiplicité.
$0 0 0 0$
$0 -1 0 1$
• $\lambda = 1$ : $N - I_{4} = \left(0 0 0 0 \right)$. Les lignes $2$ et $4$ sont opposées et les lignes $1$ et $3$ nulles,

$0 1 0 -1$
donc $rg(N - I_{4}) = 1$ et $dimker(N - I_{4}) = 4 - 1 = 3$, égal à la multiplicité.
• $\lambda = -1$ : la multiplicité vaut $1$, et la dimension du sous-espace propre est toujours comprise entre
$1$ et la multiplicité ; elle vaut donc $1$.
La somme des dimensions vaut $3 + 1 = 4$ : $N$ **est diagonalisable**.
Cohérence avec le théorème. La question 26 a montré que $G(\sigma)$ ne contient que deux boucles
(d $1$ iageton $3$ a)liseatbulene: **c** b**'** i **e**-b **st** ou **b** c **i** l **e** e **n** ( $2$ **ce** $\rightarrow$ **qu** $4$**'o** $\rightarrow$ **n t** $2$ **r**) **o**. **u** L **ve** e.théorème annoncé prédit donc que $M(\sigma) = N$ es $\square$ t

**Commentaire du correcteur.** Le développement du déterminant doit exploiter les zéros : partir
de la première colonne ramène à un déterminant $3 \times 3$, puis à un $2 \times 2$. Deux contrôles gratuits
sur la factorisation obtenue. Le produit des valeurs propres vaut $1 \cdot 1 \cdot 1 \cdot (-1) = -1$, et l'on
calcule directement $detN = -1$ (en développant $N$ selon sa première colonne). Leur somme vaut
$1 + 1 + 1 - 1 = 2$, égale à $tr(N) = 1 + 0 + 1 + 0 = 2$. Enfin, la diagonalisabilité ne se conclut pas du
seul caractère scindé de $\chi_{N}$ : il faut le calcul de rang.

**Question 32**

**Stratégie.** L'indication renvoie à Q10 : on calcule $X^{\top}M^{\top}MX$ de deux façons, en utilisant
l'orthogonalité $M^{\top}M = I_{n}$ démontrée en Q29.

**Rédaction.** Notons $M = M(\sigma)$. Comme $M$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{R})$, ses valeurs propres
sont réelles et il existe, pour chacune, un vecteur propre à coefficients réels. Soit donc $\lambda \in \mathbb{R}$ une
valeur propre et $X \in \mathcal{M}_{n,1}(\mathbb{R})$, $X /= 0$, tel que $MX = \lambda X$.

D'après Q29, $M^{-1} = M^{\top}$, donc $M^{\top}M = M^{-1}M = I_{n}$.
Première façon. $X^{\top}M^{\top}MX = X^{\top}I_{n}X = X^{\top}X = \Vert X\Vert^{2}$.
Seconde façon $\bigl($. $2X^{\top}M\bigr)^{\top}MX_{2} = (MX)^{\top}(MX) = (\lambda X)_{2}^{\top}(\lambda X) = \lambda^{2} X^{\top}X = \lambda^{2}\Vert X\Vert^{2}$.

En égalant : $\lambda - 1 \Vert X\Vert = 0$. Comme $X /= 0$, $\Vert X\Vert > 0$, d'où

$\lambda^{2} = 1,$ c'est-à-dire $\lambda \in \{-1,1\}.$

$\square$

**Commentaire du correcteur.** Le calcul est le même qu'en Q10, à ceci près que c'est $M^{\top}M = I_{n}$
(et non $S = U^{\top}U$) qui sert de pivot : il faut donc citer Q29. La justification $\Vert X\Vert^{2} > 0$ repose
encore sur $X /= 0$, hypothèse contenue dans la définition d'un vecteur propre. On notera enfin que
l'hypothèse de diagonalisabilité ne sert ici qu'à garantir que $\lambda$ est réelle et $X$ à coefficients réels ; le
résultat serait faux sur $\mathbb{C}$ sans précaution (une matrice de permutation admet des valeurs propres
complexes de module $1$, par exemple $j$ pour un $3$-cycle).

**Question 33**

**Stratégie.** $M$ est diagonalisable donc semblable à une matrice diagonale formée de ses valeurs
propres, toutes égales à $\pm1$ d'après Q32. Il ne reste qu'à réordonner la base de vecteurs propres pour
regrouper les $+1$ en tête, ce qui est encore une similitude.

**Rédaction.** Notons $M = M(\sigma)$, supposée diagonalisable. Il existe donc $P \in GL_{n}(\mathbb{R})$ et $\Delta =$
$diag(\lambda_{1},...,\lambda_{n})$ telles que $M = P\Delta P^{-1}$, les $\lambda_{i}$ étant les valeurs propres de $M$ répétées selon leur
multiplicité.
$q \in$ D $\left[0$'a$,n$ pr $\right]$ èestQ $n$ 3$-$ 2, $q\lambda i_{i}$ n $\in$ dic $\{$ e$-$ s $1$ v$,$ é $1$ r $\}$ ifiepnotur $\lambda$ to $=$ ut$-i1$.. Notons $q$ le nombre d'indices $i$ tels que $\lambda_{i} = 1$ ; alors
$i$
Quitte à permuter les colonnes de $P$ (c'est-à-dire à réordonner la base de vecteurs propres, ce
qui revient à remplacer $P$ par $PQ$ et $\Delta$ par $Q^{-1}\Delta Q$ pour une matrice de permutation $Q$ — encore
une similitude), on peut supposer que les $q$ premiers $\lambda_{i}$ valent $1$ et les $n - q$ suivants $-1$. Ainsi

$\left(1$ . $\right) \right\}$
$\left($ .. $1 \right) \right\}q$ fois

$\exists q \in \left[0,n\right], M(\sigma)$ est semblable à $\Delta_{q} = \left( -1 \right) \right\}$

$\left($ ... $\right) \right\}n - q$ fois

$-1$

$\square$

**Commentaire du correcteur.** Deux points souvent escamotés. (i) Les coefficients diagonaux
d'une matrice diagonale semblable à $M$ sont les valeurs propres de $M$ (avec multiplicités) : c'est ce
qui autorise à leur appliquer Q32. (ii) Le regroupement des $+1$ en tête n'est pas gratuit : il faut dire
qLues'ucnaesp $q$ e $=$ rm $0$ ut(a $M$ tio $=$ n d$-$ e $I$ s v)eectte $q$ u $=$ rs $n$ de( $M$ la b $=$ as $I$ e )esstounnt acdhmanisgseimbleens,t dd'eoùba $q$ se $\in$, d $\left[0$ o$,$ n $n$ c $\right]$ pertésneornve $\left[1$ la$,n$ si$-$ mi $1$ li $\right]$ t.ude.
$n n$

**Question 34**

**Stratégie.** $\Delta_{q}^{2} = I_{n}$ car $(\pm1)^{2} = 1$ ; on remonte à $M^{2} = I_{n}$ par la similitude, puis à $\sigma^{2} = id$ par
Q30 et l'injectivité de $M$. La description du graphe suit en séparant les points fixes des autres.

**Rédaction.** $\sigma^{2} = id$. Avec les notations de Q33, $M = P\Delta_{q}P^{-1}$. Comme $\Delta_{q}$ est diagonale de
coefficients $\pm1$, $\Delta_{q}^{2}$ est diagonale de coefficients $(\pm1)^{2} = 1$, soit $\Delta_{q}^{2} = I_{n}$. Donc

$M(\sigma)^{2} = P\Delta_{q}^{2}P^{-1} = PI_{n}P^{-1} = I_{n}.$

Or $M(\sigma)^{2} = M(\sigma^{2})$ par Q30, et $I_{n} = M(id)$ (car $M(id)_{i,j} = \delta_{j,i}$). Ainsi $M(\sigma^{2}) = M(id)$. L'énoncé
admet que $M$ est une bijection de $\mathcal{S}_{n}$ sur $M(\mathcal{S}_{n})$, en particulier injective :

$\sigma^{2} = id.$

et pSotsrouncstu $j$ re $=$ d $\sigma$ e $(Gi)$. $(\sigma)$. Les arcs de $G(\sigma)$ sont exactement les $i \rightarrow \sigma(i)$ pour $i \in \left[1,n\right]$. Soit $i \in \left[1,n\right]$

•• SS $j$ ii $\rightarrow jj =/=i$ a $ii$ v:e:cla' $j$ alor$/=$ rcs $ii\sigma\rightarrow$ f $($ o $j$ r$)i$ m $=$ eesnt $\sigma$ tu $\bigl($ u $\sigma$ nn $($ ee $i)$ b $\bigr)$ boiu $=$-bclo $\sigma$ eu$.^{2}$ c $($ l $i$ e$)$. $= i$, donc l'arc $j \rightarrow i$ existe aussi ; les deux arcs $i \rightarrow j$ et

Tout arc de $G(\sigma)$ est donc une boucle ou fait partie d'une bi-boucle :

$G(\sigma)$ ne contient que des boucles ou des bi-boucles.

$\square$

**Commentaire du correcteur.** La chaîne de déductions doit être complète : $M^{2} = I_{n} \Rightarrow$
$M(\sigma^{2}) = M(id) \Rightarrow \sigma^{2} = id$. Sauter le deuxième maillon (l'injectivité de $M$, admise par l'énoncé)
revient à confondre une égalité de matrices avec une égalité de permutations. Pour la seconde partie,
il ne suffit pas de dire « $\sigma$ est une involution donc son graphe n'a que des boucles et des bi-boucles
» : il faut exhiber l'arc retour $j \rightarrow i$, qui est précisément ce que $\sigma^{2} = id$ fournit.

**Question 35**

**Stratégie.** On refait le chemin inverse : la structure du graphe donne $\sigma^{2} = id$, donc $M^{2} = I_{n}$
par Q30. Reste à en déduire la diagonalisabilité. On évite tout recours à la théorie des polynômes
annulateurs (hors programme en TSI) : la décomposition $x = \frac{x+Mx}{2} + \frac{x-Mx}{2}$ montre directement
que $\mathbb{R}^{n}$ est somme des sous-espaces propres — c'est l'argument du cours identifiant les symétries
comme endomorphismes diagonalisables.

**R** et **é** $j$ **d** $=$ **ac** $\sigma$ **ti** $($ **o** $i)$ **n**,**.** deSsuoprtpeoqsounes $i$ q $\rightarrow$ ue $jG$ e $($ s $\sigma$ t$)$ unneacrco.ntienne que des boucles ou des bi-boucles. Soit $i \in \left[1,n\right]$

• Si cet arc est une boucle, $j = i$ donc $\sigma^{2}(i) = \sigma(i) = i$.
• $\sigma$ S $i_{2}$ n $($ o $i)$ n $=$ il $\sigma$ a $($ p $j$ p$)$ a $=$ rt $i$ i.ent à une bi-boucle : $j /= i$ et l'arc $j \rightarrow i$ existe, c'est-à-dire $\sigma(j) = i$, donc

Dans les deux cas $\sigma^{2}(i) = i$ ; ceci valant pour tout $i$, $\sigma^{2} = id$.
Par Q30, $M(\sigma)^{2} = M(\sigma^{2}) = M(id) = I_{n}$. Notons $M = M(\sigma)$ et montrons que $M$ est
diagonalisable.
Posons $E_{1} = ker(M - I_{n})$ et $E_{-1} = ker(M + I_{n})$.

(a) $\mathbb{R}^{n} = E_{1} + E_{-1}$. Soit $x \in \mathcal{M}_{n,1}(\mathbb{R})$. Écrivons

$x = \frac{x + Mx}{2} + \frac{x - Mx}{2} .$

$\{ =\}_{:x}\{_{+} \} \{ =\}_{:x}\{_{-} \}$

Alors $Mx_{+} = \frac{Mx + M^{2}x}{2} = \frac{Mx + x}{2} = x_{+}$, donc $x_{+} \in E_{1}$ ; et $Mx_{-} = \frac{Mx - M^{2}x}{2} = \frac{Mx - x}{2} =$

$-x_{-}$, donc $x_{-} \in E_{-1}$.
(b) La somme est directe. Si $x \in E_{1} \cap E_{-1}$, alors $Mx = x$ et $Mx = -x$, d'où $2x = 0$ et $x = 0$.
Donc $\mathcal{M}_{n,1}(\mathbb{R}) = E_{1} \oplus E_{-1}$.

Conclusion. Si $E_{1}$ et $E_{-1}$ sont tous deux non réduits à $\{0\}$, ce sont les sous-espaces propres de
$M$ (associés à $1$ et $-1$) et leur somme est l'espace tout entier : $M$ est diagonalisable. Si $E_{-1} = \{0\}$,
alors $\mathbb{R}^{n} = E_{1}$, c'est-à-dire $M = I_{n}$, qui est diagonale ; si $E_{1} = \{0\}$, alors $M = -I_{n}$, également
diagonale. Dans tous les cas :
$M(\sigma)$ est diagonalisable.

Joint à la question 34, ceci achève la démonstration du théorème :

$M(\sigma)$ diagonalisable $\Leftarrow\Rightarrow G(\sigma)$ ne contient que des boucles ou des bi-boucles.

$\square$

$1$

$1 2 3$
$2 3$

$\sigma^{2} = id$
$M(\sigma)$ **diagonalisable** $\sigma^{3} = id$, $\sigma^{2} /= id$
$M(\sigma)$ **non diagonalisable** sur $\mathbb{R}$

Figure 5: Le théorème de la sous-partie C.III, illustré sur $n = 3$. À gauche, un graphe formé d'une
boucle et d'une bi-boucle : la permutation est une involution et sa matrice est diagonalisable. À
droite, un $3$-cycle : ni boucle ni bi-boucle, et la matrice n'est pas diagonalisable sur $\mathbb{R}$ (elle admettrait
alors une valeur propre $\lambda$ avec $\lambda^{2} = 1$ d'après Q32, donc $\sigma^{2} = id$ d'après Q34, ce qui est faux).

**Commentaire du correcteur.** Le réflexe naturel — « $X^{2} - 1$ annule $M$ et est scindé à racines
simples, donc $M$ est diagonalisable » — mobilise un critère qui n'est pas au programme de la filière
(le programme précise que tout développement sur les polynômes d'endomorphisme ou de matrice
est hors programme, et ne retient que le lien entre racines d'un polynôme annulateur et spectre). La
voie au programme est la décomposition explicite ci-dessus, qui est aussi celle par laquelle le cours
établit que les symétries sont diagonalisables : elle tient en cinq lignes et ne coûte rien. Il faut en
revanche penser aux cas dégénérés $M = \pm I_{n}$, où l'un des deux sous-espaces est nul et n'est donc pas
un sous-espace propre.
## Partie D — Graphes de permutations sans boucle

**I — Introduction**

**Question 36**

**Stratégie.** Le cardinal vient de la bijectivité de $G$ (admise) et du dénombrement des permutations.
Pour l'ensemble des valeurs, on identifie $X_{n}$ au nombre de points fixes et l'on remarque qu'une

permutation ne peut avoir exactement $n - 1$ points fixes : le dernier élément serait contraint de
l'être aussi.

**Rédaction.** Cardinal. $G$ est une bijection de $\mathcal{S}_{n}$ sur $G(\mathcal{S}_{n})$, donc

$\vert G(\mathcal{S}_{n})\vert = \vert\mathcal{S}_{n}\vert = n!$

(le nombre de bijections d'un ensemble à $n$ éléments dans lui-même vaut $n!$).
$X$ Vesatleluernsodmeb $X$ r $e_{n}$ d. eUpnoeinbtsouficxleesddee $G\sigma($. $\sigma$ C$)$ 'eessttuunnaerncti $i$ er $\rightarrow$ de $i$, $\left[$ c $0$'$,$ e $n$ st $\right]$-.à-dire un indice $i$ tel que $\sigma(i) = i$ :
$n$
déleém $\left[$ M $1$ e$,$ no $n$ tn $\right]$ tnr $\backslash$ oo $\{$ nn $i$ sfi $\}$ qxués.eurLlaacevrtaesleetnursircetm $n$ iob$-$ nled $1$.eCn $\sigma$'oemsàtm $\left[$ j $1$ ae$,$ m $n\sigma\right]$ a $\backslash$ iess $\{$ ta $i_{0}$ ti $\}$ ntejeienscttteilv.'iedS,ei $\sigma$ n $\sigma($ t $i$ itfié$)$ x,ende $n$ onp$-$ ceu $\sigma1$ tpéêlrtéermnedeanudtcésu,jànnetootduoetnescse $i$ l $s^{0}$ esvl'avulaenluieqrusures:

$0 0$
nécessairement $\sigma(i_{0}) = i_{0}$, ce qui contredit le choix de $i_{0}$.
$m$ agir $=$ Rséu $0$ cri(plpereosrq $m$ muue $=$ mtae $n$ tnio$-$ tn, $j$ tdoreuetsle'teanvnastelsemuubrnlee $j$ pv $\in$ eidr $\left[$ me $0$)$,$ u $n$ ett $\right]$ at $\backslash$ pioo $\{$ nu $n$ rs$-$ a $m$ n $1$ s $\}\geq$ peo $2$ sitn(taletfitxceeyin.ctlUeen: $c$ eot $\rightarrow$ nellfie $c$ xpee $\rightarrow j$ rmé $\cdot$ lué $\cdot$ tm $\cdot$ a $\rightarrow$ teinotn $c$ s eext $\rightarrow$ islt'oe $c$ npfonau'iart

$1 2 m 1$
aucun point fixe) ; le seul cas exclu est $m = 1$, soit $j = n - 1$.

$\frac{X_{n}(\Omega) = \left[0,n\right] \backslash \{n - 1\}.}{r n = 2, \{0,2\} : conforme au}$

(Pour $n = 1$ cela donne $\{1\}$, et pou dénombrement direct.) $\square$

**C**:d' **o** el'x **m** écnl **m** ouns **e** ico **n** én **t** d **a** de **ir** em **e** $n$ an **d**$-$ d **u** e $1$ **c** l **o**'tei **r** ne **r** ns **e** et **c** m **t** eb **e** nl **u** et **r** r**.** doeissLlvaiganlreéeupsrosentsperrei«speos $\left[$ s, $0$ e$,$ p $n$ sau $\right]$ sr»ulnaessetenfusaleuemsisbneljeeectqtuicvi'eitlséet.slecOopnnitèipgerenetnd.derLlaa'agqraguruedmseteiodnnet

justifier aussi la réciproque, sans quoi on n'a montré qu'une inclusion.

**Question 37**

**Stratégie.** On dénombre les permutations ayant exactement $j$ points fixes : on choisit l'ensemble
d( $b$ es popinotsssifibxileitsés() $\bigl(._{j}^{n}\bigr)$ Ilpfoasustibaiulitpérsé),alpaubilse ucnoreripgeerrmlautcaotniovnenstaionns psuorin $b$ t fi. xe des $n - j$ éléments restants

$n-j 0$

**Rédaction. Remarque préalable sur l'énoncé.** L'énoncé pose « par convention $b_{0} = 0$ ». Cette
caolonrvseqnutieon $X$ ren $=$ d $n$ laefsotrrméaulliesédepmaralnadséeeuflaeupsseermpuoutart $j$ io $=$ n $ind$,: dle'omùe $P$ m $($ b $X$ re d $=$ e $n$ d$)$ ro $=$ ite $1/$ v $n$ a$!$ u$/=$ dra $0$ i.tE $\bigl(_{n}^{n}$ ll $\bigr)$ e $b_{0}$ c$/$ o $n$ nt$!$ r $=$ ed $0$ it,

$n n$
éc $b$ goan $=$ ldeum $0$ i)re.anitLtalàac $b$ fo $o_{1}$ nrv $=$ meun $1$ lt,eioadnleocrQosh3qé8ureeennltae $p$ s— $=$ eu $0$ leet(qplauerismdeuuonlteantqeirouaniitrde $0$ en$!$ d $\left[=$ e $1,$ v $b1^{0}$ r $\right]$,aieseosstitlle' $1$ sid $=$ qeun $0$ at)ittreéet, fqloeursimvauallueeusnreqsubdioesuuQcilve3e,9nd(toe—nllce

$1$
est
$b_{0} = 1$

(l'unique « permutation » de l'ensemble vide n'a aucune boucle). C'est cette convention que l'on
adopte ; tout le reste de la partie D est inchangé.

Démonstration. L'univers est $G(\mathcal{S}_{n})$, muni de la probabilité uniforme (le graphe est « choisi de façon
aléatoire »), de cardinal $n!$ par Q36. Via la bijection $G$, cela revient à tirer $\sigma$ uniformément dans
$\mathcal{S}_{n}$, et $X_{n}$ est le nombre de points fixes de $\sigma$ (Q36).
est dSéotiter $j$ m $\in$ in $\left[$ é $0$ e$,$ d $n$ e $\right]$.faDçoénnoumnbiqrounesplaers l $\sigma$ a $\in$ do $\mathcal{S}n_{n}$ néaeya: nt exactement $j$ points fixes. Une telle permutation

•• dsdteeablla'leenrelsesetmcroibcmlteipo $F$ lnémd $\subset$ een $\left[\sigma1$ ta$,$ à $n$ ir $\right]\left[$ e $1$ d $\left[,1$ e $n,\right]$ s $n$ e $\backslash\right]$ s $F\backslash$ p $F$.oiC,ndtosemficmxaeerds $\sigma$,inaeavsletc $n$ u $\vert-$ n $F$ e $j\vert$ b, $=$ iejte $j$ cy:tiioinlndyufiaixta $\bigl($ u $n^{n j}$ nt $\bigr)$ e $F$ cpheporioxminu;ttaptaironposiannts, eploleinltaifisxsee

(sinon $\sigma$ aurait un point fixe hors de $F$). Réciproquement toute permutation sans point fixe de ce
complémentaire convient. Le nombre de telles permutations ne dépend que du cardinal $n - j$ de
l'ensemble : c'est $b_{n-j}$ (pour $n - j = 0$, c'est $b_{0} = 1$).
Cexeasctdemeuexntc $j$ hopioxinéttsafinxtesi.ndEénpeénqduaipnrtos,balbeiliptér,incipe multiplicatif donne $\bigl(_{j}^{n}\bigr)b_{n-j}$ permutations à

$\bigl(n\bigr)b_{n-j}$
$\forall j \in \left[0,n\right], P(X_{n} = j) = \frac{j}{n!}$

$\square$

Contrôle sur $n = 3$ (avec $b_{0} = 1,b_{1} = 0,b_{2} = 1,b_{3} = 2$) : $P(X_{3} = 0) = \frac{2}{6}$, $P(X_{3} = 1) = \frac{3\times1}{6} = \frac{3}{6}$,
$P(X_{3} = 2) = \frac{3\times0}{6} = 0$, $P(X_{3} = 3) = \frac{1}{6}$. Somme $= \frac{2+3+0+1}{6} = 1 \checkmark$, et la valeur $j = 2 = n - 1$ est
bien de probabilité nulle, conformément à Q36.

**Commentaire du correcteur.** Deux exigences. (i) La convention $b_{0}$ : détecter qu'elle doit
valoir $1$ et le dire proprement vaut mieux que de dérouler des formules fausses — on signale la
coquille, on adopte la valeur cohérente, on poursuit. (ii) Le dénombrement doit établir que la
donnée $(F,$ restriction$)$ détermine $\sigma$ et réciproquement, et surtout que la restriction est sans point
fixe : c'est cette contrainte qui fait apparaître $b_{n-j}$ et non $(n - j)!$. Le contrôle « la somme des
probabilités vaut $1$ » est immédiat et détecte toute erreur d'indice.

**Question 38**

**Stratégie.** La somme des probabilités d'un système complet vaut $1$ : appliquée à la loi de Q37,
elle donne la relation pour $p = n$. Comme les $b_{k}$ ne dépendent pas de $n$, il suffit de refaire le
raisonnement dans $\mathcal{S}_{p}$ pour obtenir la relation à tout rang $p$.

**R** co **é** n **d** ti **a** e **c** n **t** t **io** $X$ **n.** $(\Omega)$ C $=$ as $\left[p0,=n\right]n\backslash$. $\{$ T $n$ ou$-$ te $1$ s $\}$ l)e.s vLaelseuérvsénperimseesnptsar $(XX_{n}$ a $=$ pp $j)$ ar $t_{\left[}$ ien $n_{\right]}$,endteuàx $\left[0$ à$,n$ d $\right]$ eu(Qx 3in6c:ocmeptaetnisbelmesbelet
$n n j\in 0,n$
de réunion l'univers, forment donc un système complet — celui d'indice $j = n-1$ étant l'événement
impossible. Par suite $\bigl(n\bigr)$
$\sum_{j=0}^{n}P(X_{n} = j) = 1 =\Rightarrow \sum_{j=0}^{n} b_{n-j} = n!.$
Q37
$j$

Posons $k = n - j$ : quand $j$ décrit $\left[0,n\right]$, $k$ aussi, et $\bigl(_{j}^{n}\bigr) = \bigl(_{n-j}^{n}\bigr) = \bigl(_{k}^{n}\bigr)$. Donc

$\sum_{k=0}^{n}\bigl(nk\bigr)b_{k} = n!.$

Généralisation. $\bigl(S_{0}\bigr)$ oit $p \in \left[0,n\right]$.
• Si $p = 0$ : $\sum^{0}_{k=0} k b_{k} = b_{0} = 1 = 0!$ (convention de Q37) : la relation est vraie.
• Si $p \geq 1$ : les entiers $b_{0},...,b_{p}$ sont définis indépendamment de $n$ ( $b_{m}$ est le nombre de
permutations sans point fixe d'un ensemble à $m$ éléments). Le raisonnement ci-dessus, mené dans
$\mathcal{S}_{p}$ au lieu de $\mathcal{S}_{n}$ — c'est licite puisque $p \in \mathbb{N}^{\ast}$ — donne exactement $\sum^{p}_{k=0} \bigl(_{k}^{p}\bigr)b_{k} = p!$.

$\forall p \in \left[0,n\right], p! = \sum_{k=0}^{p}\bigl(kp\bigr)b_{k}.$

$\square$

**Commentaire du correcteur.** Le changement d'indice $k = n - j$ est indispensable (la formule
dgdéeénmpéearnandldiesénaettpipooanrst»edessuulg'regn $bé^{k}$ tri,éeeprap $n$ sadrsualrn'ésn $b^{n}$ lo $e^{-}$ n $q^{k}$ cu)éeelnt'oesns'taleppspauasiuerensneucrorénlcaturséryrsem,ndécoterni:cecq $\bigl($' $u^{n}e^{j}\bigr)$ est $=$ lela $\bigl($ cr $a^{n}e^{n -}$ lc $m^{j}$ u $\bigr)$ al,rsqqeuure'ielfqafuaiteutà $b_{0}$ cl$,$'ii$.$ tde$.$ er$.$.n$,$ t $b$ L $i_{p}$ qaun«ee

dans $\mathcal{S}_{p}$. Le cas $p = 0$ se traite séparément, la partie D supposant $n \in \mathbb{N}^{\ast}$.

**Question 39**

**Stratégie.** Dans la relation de Q38, isoler le terme $k = p$ : il fournit $b_{p}$ en fonction de $b_{0},...,b_{p-1}$.
C'est un système triangulaire, donc résoluble de proche en proche.

**R** $\bigl(_{p}\bigr)$ **éd** $=$ **ac** $1$ **t**: **ion.** Détermination. Pour $p \in \left[1,n\right]$, isolons le terme $k = p$ dans $\sum^{p}_{k=0} \bigl(_{k}^{p}\bigr)b_{k} = p!$, sachant

$p$
$b_{p} = p! - \sum_{k=0}^{p-1}\bigl(kp\bigr)b_{k}.$

Avec $b_{0} = 1$ (Q37), cette formule détermine $b_{1}$, puis $b_{2}$ à partir de $b_{0},b_{1}$, etc. Formellement, par
récurrence forte : si $b_{0},...,b_{p-1}$ sont connus, la relation ci-dessus donne $b_{p}$, et ce de façon unique.
Les relations de Q38 permettent donc bien de calculer $b_{0},b_{1},...,b_{n}$, et ces valeurs sont uniquement
déterminées.
Calculs.

$p = 1 : b_{1} = 1! - \bigl(10\bigr)b_{0} = 1 - 1 = 0;$

$p = 2 : b_{2} = 2! - \bigl(20\bigr)b_{0} - \bigl(21\bigr)b_{1} = 2 - 1 - 2 \times 0 = 1;$

$p = 3 : b_{3} = 3! - \bigl(30\bigr)b_{0} - \bigl(31\bigr)b_{1} - \bigl(32\bigr)b_{2} = 6 - 1 - 0 - 3 = 2.$

$b_{1} = 0, b_{2} = 1, b_{3} = 2.$

ssuanrsC $\left[1$ bo$,$ no $2$ ut $\right]$ rc,ôlsleee.udl $b$ ierse $=$ cl'ti.d $2$ e $b$ n$:^{1}$ t $=$ situér $0$ ( $\left[$ d: $1$ e$,$ lua $3$ x $\right]$ s,ebuloelusecsplieexsr)mpeeutrtmlaatuittoranatnidosenpso $\left[1$ ssi$,$ ot $1$ nio $\right]$ tnels'(itudnle'neidtbeitnié-tb,itotéur,ociqlseu)tireaaxniussntpeeonsbtito;iuoucnnlsee.(sc $b$ e $h^{2}$ ual $=$ ecue $1$ nset:

$3$
fixant un point) et deux $3$-cycles ; seuls les deux $3$-cycles sont sans point fixe. $\checkmark \square$

**Commentaire du correcteur.** Le mot important de l'énoncé est « permettent de calculer » : il
faut expliciter la structure triangulaire, c'est-à-dire montrer que $b_{p}$ s'exprime à l'aide des seuls $b_{k}$
d'indices strictement inférieurs. Sans cela, on n'a qu'un système de $n+1$ équations à $n+1$ inconnues,
dont rien ne dit qu'il se résout. Le contrôle direct par énumération est vivement conseillé : il valide
simultanément la convention $b_{0} = 1$ retenue en Q37.

**II — Calcul d'une probabilité par deux méthodes**

**Question 40**

**Stratégie.** Les deux suites $(a_{k})$ et $(b_{k})$ satisfont la même famille de relations triangulaires : celle
de Q25, obtenue par la série entière $s$, et celle de Q38. Comme ces relations déterminent la suite de
façon unique (Q39), les deux suites coïncident. On conclut avec $a_{n} = n!S_{n}$ (Q21).

**Rédaction.** Identification de $(b_{k})$ et $(a_{k})$. La question 25, obtenue par l'étude de la série entière
de somme $s(x) = \frac{e^{-x}}{1-x}$, affirme $\bigl( \bigr)$
$\forall p \in \mathbb{N}, p! = \sum_{k=0}^{p} a_{k},$
$p$
$k$

et la question 38 affirme la même relation avec $b_{k}$ à la place de $a_{k}$ :
$\forall p \in \left[0,n\right], p! = \sum_{k=0}^{p}\bigl(kp\bigr)b_{k}.$

Montrons par récurrence forte que $a_{p} = b_{p}$ pour tout $p \in \left[0,n\right]$.
•• $pp$ So $=$:it $0p$: $\in$ le $\left[$ s $1,$ d $n$ e $\right]$ uxterleqlauteio $an_{k}$ s $=$ en $b_{k}p$ p $=$ ou $0$ rdtoonunte $k$ nt $\in a\left[^{0}0=,p0-! =1\right]$. $1$ Eetn $bs^{0}$ ou $=$ st $0$ r$!$ ay $=$ an $1$ t, dleosndce $au^{0}$ x $=$ re $b$ l $a^{0}$ t.ions au rang

$0 = \sum_{k=0}^{p}\bigl(kp\bigr)(a_{k} - b_{k}) = \bigl(pp\bigr)(a_{p} - b_{p}) + \sum_{k=0}^{p-1}\bigl(kp\bigr)(\{a_{k}\}-\{ b_{k}\}) = a_{p} - b_{p},$

$=0$
donc $a_{p} = b_{p}$.
Ainsi $b_{n} = a_{n}$.
$\vert B$ C $\vert =$ on $b$ clupsiaornd.éLfi'néivtéionne.mDenotnc $B,_{n}$ en(«éqleuigprraopbhaebiclhitoéissiuerst $G$ s $($ a $\mathcal{S}$ ns$)$ bdoeuccalerd»in)aelst $n!$ ex(aQc3t6em) :ent $(X_{n} = 0)$, et
$n n n$
$P(B_{n}) = \frac{b_{n}}{n!} = \frac{a_{n}}{n!} = S_{n}$

d'après Q21 ( $a_{n} = n!S_{n}$). C'est-à-dire

$P(B_{n}) = \sum_{k=0}^{n} \frac{(-1)^{k}}{k!}$

$\square$

$0.4 0_{.367} 0.375$

$)$
$j 0.3$
$=$
$5$
$X( 0.2 0_{.167}$
$P$
$0.1 0^{.083}$

$0 0.008$
$0$
$0 1 2 3 4 5$
$j$ (nombre de boucles)

Figure 6: Loi de $X_{5}$ (nombre de boucles d'un graphe de $G(\mathcal{S}_{5})$ tiré au hasard), calculée par la formule
de Q37 avec $b_{0}..b_{5} = 1,0,1,2,9,44$. La valeur $j = 4 = n - 1$ est de probabilité nulle (Q36). La
première barre vaut $P(B_{5}) = \frac{44}{120} \simeq 0,367$, très proche de $1/e \simeq 0,368$.

**Commentaire du correcteur.** La question dit « à l'aide de la série entière de somme $s(x)$ » :
c'est un renvoi à Q25, qui est le seul fruit de l'étude de $s$ utilisable ici. L'argument d'unicité est
indispensable — sans lui, on aurait deux suites vérifiant la même relation sans pouvoir conclure
qu'elles sont égales. Il ne coûte que la récurrence forte écrite ci-dessus, dont le ressort est que le
csioneoffincliaenftordmeu $a$ l $e_{p} -$ de $bQ_{p}$ 3v7aunte $\bigl(s_{p}^{p}$' $\bigr)$ ap $=$ pl $1$ iq$/=$ ue $0$ p. aDs.ernier point : ne pas oublier de dire que $B_{n} = (X_{n} = 0)$,

**Question 41**

**Stratégie.** Deux lectures de la même matrice colonne. D'un côté, les relations de Q38 s'écrivent
matriciellement $LB = F$ avec $B = (b_{0},...,b_{n})^{\top}$, donc $B = L^{-1}F$. De l'autre, on calcule $L^{-1}F$
explicitement à partir de la formule des coefficients de $L^{-1}$ ; on reconnaît $i!S_{i}$. L'identification des
deux donne $b_{n} = n!S_{n}$ sans jamais utiliser la partie B — c'est la seconde méthode annoncée.

$\left[$ **R** $0$ **é**$,n$ **d** $\right]$ **a**, **c** a **t** v **io** ec **n.** Rappelons (Q7) que $L = U^{\top}$ est inversible, triangulaire inférieure, d'indices dans

$L_{i,j} = U_{j,i} = \bigl(ji\bigr), \bigl(L^{-1}\bigr)_{i,j} = \bigl(U^{-1}\bigr)_{j,i} = (-1)^{i-j}\bigl(ji\bigr).$

Calcul de $L^{-1}F$. Pour $i \in \left[0,n\right]$, en utilisant $F_{j} = j!$ et $\bigl(_{j}^{i}\bigr) = 0$ pour $j > i$ :

$\bigl(L^{-1}F\bigr)_{i} = \sum_{j=0}^{n}(-1)^{i-j}\bigl(ji\bigr)j! = \sum_{j=0}^{i}(-1)^{i-j} \frac{i!}{j!(i - j)!} j! = i!\sum_{j=0}^{i} \frac{(-1)^{i-j}}{(i - j)!}.$

Le changement d'indice $m = i - j$ (qui décrit $\left[0,i\right]$ quand $j$ décrit $\left[0,i\right]$) donne

$\bigl(L^{-1}F\bigr)_{i} = i!\sum_{m=0}^{i} \frac{(-1)^{m}}{m!} = i!S_{i}.$

Donc $\left(0!S_{0}\right)$

$L^{-1}F = \left(\left(1!$... $S^{1}\right)\right).$

$\frac{n!S_{n}}{\top}$

(Pour $n = 5$, cela vaut numériquement $(1,0,1,2,9,44)$ .)
Identification. Notons $B = \bigl(b_{0} b_{1} \cdot\cdot\cdot b_{n}\bigr)^{\top} \in \mathcal{M}_{n+1,1}(\mathbb{R})$. Pour $i \in \left[0,n\right]$,

$(LB)_{i} = \sum_{j=0}^{n}L_{i,j} b_{j} = \sum_{j=0}^{n}\bigl(ji\bigr)b_{j} = \sum_{j=0}^{i}\bigl(ji\bigr)b_{j} = i! = F_{i}$

d $L$' $B$ ap $=$ rès $F$ Q, e3t8c(oamppmliequ $L$ éeesàt i $p$ nv $=$ er $i$ si $\in$ ble $\left[$, $0,n\right]$), la troisième égalité venant de $\bigl(_{j}^{i}\bigr) = 0$ pour $j > i$. Donc

$B = L^{-1}F.$

En comparant les deux expressions de $L^{-1}F$, coordonnée par coordonnée :

$\forall i \in \left[0,n\right], b_{i} = i!S_{i}.$

Conclusion. En particulier $b_{n} = n!S_{n}$, d'où, comme en Q40,

$P(B_{n}) = \frac{b_{n}}{n!} = S_{n} = \sum_{k=0}^{n} \frac{(-1)^{k}}{k!}$

$\square$

**Commentaire du correcteur.** La question réunit les parties A et D : la matrice de Pascal
inférieure est exactement la matrice du système triangulaire de Q38, et son inverse — dont les
coefficients alternent en signe — fabrique les sommes partielles $S_{i}$. Trois points de vigilance. (i) Les
indices de $L$ courent de $0$ à $n$ ; oublier ce décalage produit un résultat décalé d'un cran. (ii) La
dsi'minpdliicfieca $m$ tio $=$ n $\bigl(i_{j}^{i}\bigr)-j!j=$ do $\frac{i!}{(i-j)!}$ it êtreestélceript,ivsoitnodnu lcaalscouml :meelleobsteenvuéreifine'eesnt upnaes lriegcnoen.n(uiiei)cLome cmhean $S$ ge.meOnnt

$i$
remarquera que cette méthode est bien **indépendante** de la partie B : elle n'utilise ni la suite $(a_{n})$,
ni la série entière — seulement $L$, $F$ et Q38. C'est ce que l'énoncé annonçait par « deux méthodes
indépendantes ».

$\diamond$ Fin $\diamond$
