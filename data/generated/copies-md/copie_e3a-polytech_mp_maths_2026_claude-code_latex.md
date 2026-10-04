# Copie de concours — Mathématiques

e3a-Polytech, session 2026 — épreuve spécifique, filière MP (code MP8M)
Opérateur de translation sur les polynômes; $\zeta(2)$ par deux chemins; transformée de Cramér d'une
variable finie

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié (parution attendue à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et des programmes officiels de MPSI
et de MP (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du
correcteur » ne citent aucun rapport; ils signalent les pièges intrinsèques de chaque question et les
exigences du programme.

**Thème et fil directeur.** Le sujet est fait de trois exercices indépendants qui, chacun à leur manière,
transforment un objet analytique en objet algébrique. L' **exercice 1** étudie l'opérateur de translation
$P \mapsto P(X + 1)$ sur $\mathbb{C}_{n-1}[X]$ : sa matrice est la matrice de Pascal, son spectre est réduit à $1$, et le
fait que $u - Id$ abaisse le degré fournit à la fois sa nilpotence et, par la formule du binôme, une
relation de récurrence linéaire universelle entre les $n + 1$ translatées d'un polynôme. L' **exercice 2**
calcule $\int_{0}^{+\infty} \frac{sin(at)}{e^{t}-1} dt$ en développant $\frac{1}{e^{t}-1}$ en série géométrique, en tire le développement en série
entière de cette fonction de $a$ — dont les coefficients sont les $\zeta(2n + 2)$ — puis recalcule $\zeta(2)$ par
une seconde intégrale, $\int_{0}^{1} \frac{lnt}{t-1} dt$. L'outil est le même des deux côtés : le théorème d'intégration
terme à terme. L' **exercice 3** introduit $\Phi_{X}(t) = \frac{1}{t} ln\mathbb{E}(e^{tX})$ pour une variable finie positive; un
développement limité à l'ordre $1$ en $0$ y fait apparaître l'espérance puis la moitié de la variance, et
les comportements à l'infini restituent le minimum et le maximum de $X$.

**Note de lecture (structure du sujet).** Aucune information de barème n'est disponible; ce qui
suit ne décrit que l'architecture logique de l'énoncé, pour lire la copie dans le bon ordre.
— Exercice 1. Tout repose sur deux faits établis très tôt : la matrice est triangulaire supérieure à
diagonale de $1$ (Q1.3) et $\Delta = u - Id$ abaisse strictement le degré (Q2.1). Les questions 1.4 à 1.7
en découlent directement; la question 3, terminale, est la traduction de $\Delta^{n} = 0$ par la formule
du binôme.
— Exercice 2. Deux blocs jumeaux. Q1–Q6 : convergence, série géométrique, intégration terme à
terme, continuité d'une somme de série de fonctions. Q7 : passage au développement en série entière, qui exige une interversion de deux sommes (familles sommables). Q8–Q12 rejouent
exactement le même schéma sur $\int_{0}^{1} \frac{lnt}{t-1}$ et concluent par $\zeta(2) = \pi^{2}/6$.
— Exercice 3. La question de cours (Q1) est l'outil des questions 2.2.2 et 3.1 : sans les deux développements limités demandés, rien ne se fait. Les questions 3.3 à 3.6 sont des lectures du
développement limité de la Q3.1 ou des limites de la Q3.5; les questions 4 et 5 sont probabilistes
et indépendantes de l'analyse qui précède.
## Exercice 1

(LneusmDinéardnoisctaetstoiuodtnelu'leisgxuneerelclseicedet,ed $n1$ e $\geqslant$ àco $n5$ l)o,né $E$ tnaen $=$ std $\mathbb{C}$ ce $e^{n}$ s $l^{-}$ le $m^{1}[$ da $X$ etsr$]$,icc $d$ oes $i$ o $m$ rsdo $E$ onnt $=$ npée $n$ rsi,sdedeta $u\mathscr{B}$ n $($ s $P=\left[0,(nP).^{0}-,.1..\right]$,$,P$ l $a^{n-}c^{1}$ o$)$ loanvneec $P$ n $u^{j}$ m $=$ ér $Xo^{j}\ell$.

$\ell-1$

**Question 1.1**

**Rédaction.** Soit $P \in E$, de degré $d \leqslant n - 1$, écrit $P = \sum_{j=0}^{d} c_{j}X^{j}$ avec $c_{d} /= 0$ si $P /= 0$. Alors
$u(P) = \sum_{j=0}^{d} c_{j}(X + 1)^{j}$ est bien un polynôme, et comme $(X + 1)^{j} = X^{j} + \cdot\cdot\cdot$ est de degré $j$, le
coefficient de $X^{d}$ dans $u(P)$ vaut $c_{d}$ : donc $deg u(P) = degP \leqslant n - 1$. Ainsi $u$ est une application
de $E$ dans $E$.
Linéarité : pour $\lambda,\mu \in \mathbb{C}$ et $P,Q \in E$, la fonction polynomiale associée à $u(\lambda P + \mu Q)$ vaut, en
tout point $x$,

$(\lambda P + \mu Q)(x + 1) = \lambda P(x + 1) + \mu Q(x + 1) = \bigl(\lambda u(P) + \mu u(Q)\bigr)(x),$

donc $u(\lambda P +\mu Q) = \lambda u(P)+\mu u(Q)$ (deux polynômes dont les fonctions polynomiales coïncident sur
$\mathbb{C}$ infini sont égaux). Par conséquent $u \in \mathcal{L}(E)$ . $\square$

**Commentaire du correcteur.** La question a deux volets et beaucoup de copies n'en traitent
qu'un : il faut la stabilité de $E$ (c'est-à-dire le contrôle du degré, seul point où l'hypothèse « degré
$\leqslant n-1$ » sert) et la linéarité. L'énoncé précise « on confondra un polynôme et sa fonction polynomiale
associée » : c'est ce qui autorise à raisonner sur les valeurs, comme ci-dessus.

**Question 1.2**

**Rédaction.** Soit $j \in \left[0,n - 1\right]$. La formule du binôme de Newton donne

$u(P_{j}) = (X + 1)^{j} = \sum_{i=0}^{j}\bigl(ji\bigr)X^{i},$ c'est-à-dire $u(P_{j}) = \sum_{i=0}^{j}\bigl(ji\bigr)P_{i} .$

$\square$

**Commentaire du correcteur.** Rien de plus n'est demandé : c'est l'expression dans la base $\mathscr{B}$,
donc une combinaison linéaire des $P_{i}$, et non un simple $(X + 1)^{j}$. Écrire la somme jusqu'à $j$ (et pas
jusqu'à $n - 1$) évite l'ambiguïté sur les coefficients nuls.

**Question 1.3**

**Rédaction.** D'après la question 1.2, la colonne de $M$ associée à $P_{j}$ a pour coefficient de ligne $i$
le nombre $\bigl(_{i}^{j}\bigr)$, avec la convention $\bigl(_{i}^{j}\bigr) = 0$ pour $i > j$. Donc

$\left(1 1 1 1 \cdot\cdot\cdot \bigl(_{n-}1_{1}\bigr)\right)$
$\left(0 1 2 3 \cdot\cdot\cdot \bigl(_{1 n-1}\bigr)\right)$
$M = \Bigl(\bigl(_{i}^{j}\bigr)\Bigr)_{0\leqslant i,j\leqslant n-1} = \left(00 00 10 31 \cdot\cdot\cdot\cdot\cdot\cdot \bigl(n-_{3}^{2}1\bigr)\right).$

$\left($... ... ... ... ... ... $\right)$

$0 0 0 0 \cdot\cdot\cdot 1$

C'est la matrice de Pascal : triangulaire supérieure, à diagonale constante égale à $1$.

Les colonnes demandées, écrites en colonnes de $\mathbb{C}^{n}$ (numérotation de $1$ à $n$) :

$\left(\bigl(k-_{0}1\bigr)\right) \left(k -1 1\right)$

$\left(1\right) \left(1\right) \left(\bigl(_{1}^{k-}.^{1}\bigr)\right) \left(\bigl(_{2}^{k-}.^{1}\bigr)\right)$

$C_{1} = \left(\left(00$.. $\right)\right), C_{2} = \left(\left(10$.. $\right)\right), C_{k} = \left(\left(\bigl(k_{k}-_{-}$.. $1_{1}\bigr)\right)\right) = \left(\left(k -1$.. $1\right)\right) (k \in \left[3,n - 2\right]),$

$0$. $0$. $\left(\left( 0$... $\right)\right) \left(\left( 0$.. $\right)\right)$

.
$0$
$0$

la colonne $C_{k}$ portant ses $k$ coefficients non nuls sur les lignes $1$ à $k$ et des zéros sur les lignes $k + 1$
à $n$. $\square$

**colonnes** $j = 0,...,n - 1 -\rightarrow$

$\rightarrow \bigl(j_{i}\bigr)$
$-$
$1$ **diagonale : des** $1$
$-n$
$,..$
$.,$
$0$
$=i$
$n_{g} 0$
**se**
**il**

**colonne** $k$

**Figure 1** – Structure de $M$ : triangulaire supérieure, coefficient $\bigl(_{i}^{j}\bigr)$ au- $\bigl(d_{k}e_{-}s_{1}$ s $\bigr)$ us de la dia $\left[$ gonale, $1\right]$ sur
la diagonale, $0$ en dessous. La colonne $k$ (grisée) porte les coefficients $i$ pour $i \in 0,k - 1$ , et
des zéros au-dessous.

**Commentaire du correcteur.** Le piège est l'inversion des indices : la colonne indexe l'antécéu1d.ne4netemt $Pa^{j}$ 1t,.r5il,caemlitgarniiaseneginnudlraeeixnreedaliennftvéerlacietuequrueresedtteiofbnaau1sse.s7e $P$ t $i^{i}$ nocudotahnléesrerlenesqtteue.edlLeo'énln'eodxnéeccréocmidcepemo—saen.sdaÉencsreicxrhpeali $M$ ncgitee $=$ rmle $\bigl($ es $\bigl(n^{i j}$ tq $\bigr)$ u $\bigr)$ deedstofianoinnrees

apparaître trois colonnes : il faut les écrire, en indiquant où s'arrêtent les coefficients non nuls.

**Question 1.4**

**Rédaction.** $M$ est triangulaire supérieure, de coefficients diagonaux tous égaux à $1$. Le polynôme
caractéristique d'une matrice triangulaire est le produit des $X - m_{ii}$ ; le polynôme caractéristique
d'un endomorphisme en dimension finie est celui de sa matrice dans une base quelconque. Donc

$\chi_{u} = \chi_{M} = (X - 1)^{n} .$

$\square$

**Commentaire du correcteur.** On utilise ici la convention du programme, pour laquelle $\chi_{u}$ est
unitaire : $\chi_{u} = det(X Id - u)$. Avec la convention $det(u - X Id)$ on trouverait $(1 - X)^{n}$, qui n'est
unitaire que si $n$ est pair : mieux vaut annoncer la convention employée.

**Question 1.5**

**Rédaction.** Les valeurs propres de $u$ sont les racines de $\chi_{u}$, donc $Sp(u) = \{1\}$. Si $u$ était
diagonalisable, $E$ serait la somme de ses sous-espaces propres, c'est-à-dire $E = ker(u-Id)$, autrement
dit $u = Id$. Or $n - 1 \geqslant 4 \geqslant 1$, donc $P_{1} = X \in E$, et $u(X) = X + 1 /= X$. Donc $u /= Id$ et

$u$ n'est pas diagonalisable.

$\square$

**Commentaire du correcteur.** L'argument correct est « une seule valeur propre $\lambda$ + diagonalisable $\Rightarrow u = \lambda Id$ »; il faut alors exhiber un polynôme sur lequel $u$ diffère de l'identité, et non se
contenter d'une affirmation. Invoquer une prétendue non-scindabilité serait une faute : $\chi_{u}$ est scindé
sur $\mathbb{C}$, $u$ est même trigonalisable — il est déjà triangulaire.

**Question 1.6**

**Rédaction.** $M$ est triangulaire, donc $detM = 1 /= 0$ : $M$ est inversible, donc $u$ est bijectif,
c'est-à-dire un automorphisme de $E$. (De façon équivalente, $0 \in/ Sp(u)$.)
a $x$ p, pSlioqiuté $v$ à$:$ l $E$ a t $\rightarrow$ ran $E$ sladtéifionniedepa$-$ r $1v$, $($ m $P$ o$)$ n $=$ tre $R$ qouùe $vR$ e $(X$ st$)$ u $=$ n e $P$ n $($ d $X$ om$-$ or $1$ p$)$.hiLsemreadiseon $E$ n.ePmoeunrttdoeutla $P$ qu $\in$ e $E$ stieotnt1o.u1t,

$\bigl(\bigl(u \circ v\bigr)\bigr)(P)(x) = v(P)(x + 1) = P(x + 1 - 1) = P(x),$
$v \circ u (P)(x) = u(P)(x - 1) = P(x - 1 + 1) = P(x),$

donc $u \circ v = v \circ u = Id$ et

$u^{-1} : P \mapstochar-\rightarrow Q$ où $Q(X) = P(X - 1).$

$\square$

**Commentaire du correcteur.** Deux justifications de la bijectivité sont acceptables (déterminant non nul, ou $0$ non valeur propre); une troisième, tout aussi correcte, consiste à exhiber
directement l'inverse, ce que fait la seconde partie de la question. En revanche « $u$ est injectif donc
bijectif » exige de rappeler que $E$ est de dimension finie — c'est là que sert $dimE = n < \infty$.

**Question 1.7**

**Rédaction.** $M^{-1}$ est la matrice de $u^{-1}$ dans $\mathscr{B}$. Pour $j \in \left[0,n-1\right]$, la formule du binôme donne

$u^{-1}(P_{j}) = (X - 1)^{j} = \sum_{i=0}^{j}\bigl(ji\bigr)(-1)^{j-i}X^{i},$

d'où $\left(01 -11 -12 -31 \cdot\cdot\cdot\cdot\cdot\cdot\right)$

$M^{-1} = \Bigl((-1)^{j-i}\bigl(_{i}^{j}\bigr)\Bigr)_{0\leqslant i,j\leqslant n-1} = \left(\left(00 00 10 -13 \cdot\cdot\cdot\cdot\cdot\cdot\right)\right).$

... ... ... ... ...

$\square$

**Commentaire du correcteur.** On obtient $M^{-1}$ sans aucun pivot de Gauss : c'est tout l'intérêt
d'avoir identifié $u^{-1}$ à la question précédente. Le seul risque est le signe : c'est $(-1)^{j-i}$ (exposant
p $j$ r$-$ em $i$,ièlr'eéclaigrnteendtere $Mc_{-}o_{1}$ lodnoniet eêttrelig $($ n $1$ e$,$)$-$, $1$ e$,$ t $1,$ n$-$ on $1,(.-..1\right),^{i}$ pnuiis $($ q$-$ u $1$ e$)(^{j}x$. U$-$ n $1$ e$)_{j}$ vvéraiufitca $($ t$-$ io $1$ n$)_{j}$ àenm $x$ oi $=$ nd $0$ re. frais : la

**Question 1.8**

**Stratégie.** On devine le résultat sur $k = 1,2$ et on le démontre par récurrence sur $k$, l'hérédité
étant une simple composition.
**Rédaction.** Montrons par récurrence sur $k \in \mathbb{N}$ la propriété $\mathcal{H}_{k}$ : « pour tout $P \in E$, $u^{k}(P) = Q_{k}$
où $Q_{k}(X) = P(X + k)$ ».
Initialisation. $u^{0} = Id$ et $P(X + 0) = P(X)$ : $\mathcal{H}_{0}$ est vraie.
AlorHsér $ué_{k}d_{+}$ i $t_{1}$ é $($. $P$ Sup $=$ po $u$ s $\bigl($ o $un_{k}$ s $(\mathcal{H}P_{k})\bigr)$ vr $=$ aie $u$ e $($ t $R$ s$)$ o,itet $P$ p $\in$ ou $E$ r. tPoouston $x$ s, $Ru(=R)u(^{k}x()P)=$, d $R$ e $($ s $x$ or $+$ te $1$ q$)$ ue $=R(PX(x) =+P1(+Xk+)k=)$.
$P\bigl(x + (k + 1)\right)$. Donc $\mathcal{H}_{k+1}$ est vraie.

Par récurrence,

$\forall k \in \mathbb{N}, \forall P \in E, u^{k}(P) = Q$ où $Q(X) = P(X + k).$

$\square$

**Remarque.** La même récurrence, menée avec $u^{-1}$, montre que la formule vaut en fait pour tout $k \in$
$\mathbb{Z}$. Matriciellement, $M^{k} = \bigl(k^{j-i}\bigl(_{i}^{j}\bigr)\bigr)_{0\leqslant i,j\leqslant n-1}$, ce qu'on lit directement sur $(X+k)^{j} = \sum_{i} \bigl(_{i}^{j}\bigr)k^{j-i}X^{i}$.

**Commentaire du correcteur.** L'énoncé rappelle la définition $v^{m} = v \circ v^{m-1}$ précisément pour
qu'on procède par récurrence : « on itère, donc $u^{k}(P) = P(X + k)$ » n'est pas une démonstration.
Attention aussi à l'ordre de composition dans l'hérédité : on applique $u$ au résultat $u^{k}(P)$, ce qui
translate encore de $1$.

**Question 2.1**

**Stratégie.** Tout vient du fait que $\Delta$ abaisse strictement le degré. On établit ce lemme précisément
(avec le degré exact, dont on se resservira), puis on itère $n$ fois sur un espace de polynômes de degré
$\leqslant n - 1$.

**Rédaction.** Pour $P \in E$, $\Delta(P) = P(X + 1) - P(X)$.
Lemme. Si $P \in E$ est de degré $d \geqslant 1$ et de coefficient dominant $c_{d}$, alors $\Delta(P)$ est de degré
exactement $d - 1$, de coefficient dominant $dc_{d}$. Si $deg P \leqslant 0$ (c'est-à-dire $P$ constant), $\Delta(P) = 0$.
Preuve du lemme. Si $P = c$ est constant, $\Delta(P) = c-c = 0$. Sinon, écrivons $P = \sum_{j=0}^{d} c_{j}X^{j}$ avec
$c_{d} /= 0$. Pour $j \geqslant 1$, la formule du binôme donne

$(X + 1)^{j} - X^{j} = \sum_{i=0}^{j-1}\bigl(ji\bigr)X^{i} = j X^{j-1} + \bigl($ degré $\leqslant j - 2\bigr),$

et pour $j = 0$ cette di $ff_{d}é_{-}$ r $e_{1}$ nce est nulle. Donc $\Delta(P) = \sum_{j=1}^{d} c_{j}\bigl((X +1)^{j} -X^{j}\bigr)$ est de degré $\leqslant d-1$,
et son coefficient de $X$ vaut $dc_{d} /= 0$ (seul $j = d$ y contribue). D'où le lemme. $\square$
Avec la convention $deg 0 = -\infty$, le lemme donne : $\forall P \in E$, $deg \Delta(P) \leqslant deg P -1$. Une récurrence
immédiate sur $m$ fournit alors

$\forall m \in \mathbb{N}, \forall P \in E, deg \Delta^{m}(P) \leqslant deg P - m.$

Soit $P \in E = \mathbb{C}_{n-1}[X]$ : $deg P \leqslant n - 1$, donc $deg \Delta^{n}(P) \leqslant -1 < 0$, c'est-à-dire $\Delta^{n}(P) = 0$. Ceci
valant pour tout $P$,
$\Delta^{n} = 0,$ donc $\Delta$ est nilpotent.

$\square$

De plus, par la partie « degré exact » du lemme, $deg \Delta^{m}(X^{n-1}) = n-1-m$ pour tout $m \leqslant n-1$;
en particulier $\Delta^{n-1}(X^{n-1})$ est un polynôme constant non nul (égal à $(n - 1)!$), donc $\Delta^{n-1} /= 0$ :
l'indice de nilpotence de $\Delta$ vaut exactement $n$. Ce point servira à la question 3.

$\Delta \Delta \Delta \Delta \Delta$
$\mathbb{C}_{n-1}[X] \mathbb{C}_{n-2}[X] \mathbb{C}_{n-3}[X] \cdot\cdot\cdot \mathbb{C}_{0}[X] \{0\}$

**Figure 2** – $\Delta = u - Id$ fait descendre le degré d'exactement une unité : partant de $\mathbb{C}_{n-1}[X]$, il
faut $n$ applications pour atteindre $\{0\}$, et pas moins. C'est la lecture géométrique de $\Delta^{n} = 0$ et
$\Delta^{n-1} /= 0$.

**Remarque.** Une seconde démonstration, plus courte, tient en une ligne : le théorème de Cayley–
Hamilton donne $\chi_{u}(u) = 0$, or $\chi_{u} = (X -1)^{n}$ d'après la question 1.4, donc $(u-Id)^{n} = \Delta^{n} = 0$. Elle
ne fournit toutefois pas l'indice exact, que le lemme de degré donne gratuitement.

**Commentaire du correcteur.** L'écueil est de croire que $\Delta$ abaisse le degré « parce que les
termes de plus haut degré se simplifient » sans le vérifier : c'est vrai, mais il faut l'écrire, et surtout
identifier le coefficient dominant $dc_{d}$ pour obtenir le degré exact. Il faut aussi ne pas oublier la
convention $deg 0 = -\infty$, sans quoi l'inégalité $deg \Delta^{m}(P) \leqslant deg P - m$ n'a pas de sens au moment
où le polynôme devient nul.

**Question 2.2**

**Rédaction.** Soit $\lambda$ une valeur propre de $\Delta$ et $x /= 0$ un vecteur propre associé. Alors $\Delta^{n}(x) =$
$\lambda^{n}x$, or $\Delta^{n} = 0$ et $x /= 0$, donc $\lambda^{n} = 0$, soit $\lambda = 0$. Ainsi $Sp(\Delta) \subset \{0\}$.

Si $\Delta$ était diagonalisable, $E$ serait somme de ses sous-espaces propres, donc $E = ker\Delta$, c'est-àdire $\Delta = 0$. Or $X \in E$ (car $n - 1 \geqslant 1$) et $\Delta(X) = (X + 1) - X = 1 /= 0$. Donc $\Delta /= 0$ et

$\Delta$ n'est pas diagonalisable.

$\square$

**Commentaire du correcteur.** C'est le résultat de cours « un endomorphisme nilpotent non
nul n'est jamais diagonalisable »; l'énoncé attend qu'on le redémontre ou au moins qu'on l'invoque
avec ses deux ingrédients : spectre réduit à $\{0\}$, puis diagonalisable $\Rightarrow$ nul. Ne pas oublier de vérifier
$\Delta /= 0$ : c'est la seule chose qui empêche la réponse « oui » (l'endomorphisme nul est diagonalisable).

**Question 3**

**Stratégie.** La relation cherchée porte sur les translatées $P(X +k) = u^{k}(P)$ : c'est donc l'écriture
d'un polynôme annulateur de $u$, unitaire de degré $n$. Or on en connaît un, et un seul : $(X -1)^{n}$, par
la question 2.1. Il suffit de développer par la formule du binôme.
**Rédaction.** D'après la question 2.1, $\Delta^{n} = (u-Id)^{n} = 0$. Les endomorphismes $u$ et $Id$ commutent,
donc la formule du binôme est licite dans l'algèbre $\mathcal{L}(E)$ :

$0 = (u - Id)^{n} = \sum_{k=0}^{n}\bigl(nk\bigr)u^{k} (-Id)^{n-k} = \sum_{k=0}^{n}(-1)^{n-k}\bigl(nk\bigr)u^{k}.$

Le terme $k = n$ vaut $u^{n}$ (coefficient $(-1)^{0}\bigl(_{n}^{n}\bigr) = 1$), donc

$u^{n} + \sum_{k=0}^{n-1}(-1)^{n-k}\bigl(nk\bigr)u^{k} = 0.$

Appliquons cette égalité d'endomorphismes à un $P \in \mathbb{C}_{n-1}[X]$ quelconque, en utilisant la question
1.8 ( $u^{k}(P) = P(X + k)$, valable pour tout $k \in \mathbb{N}$, en particulier $k = n$) :

$\forall P \in \mathbb{C}_{n-1}[X], P(X + n) + \sum_{k=0}^{n-1}(-1)^{n-k}\bigl(nk\bigr)P(X + k) = 0, a_{k} = (-1)^{n-k}\bigl(nk\bigr) \in \mathbb{Z}.$

$\square$

Unicité. La famille $(a_{k})$ est de plus unique. En effet, si $(a_{k})$ et $(a_{k}^{\prime})$ conviennent toutes deux, la
différence membre à membre donne $\sum_{k=0}^{n-1}(a_{k}-a_{k}^{\prime})u^{k} = 0$, donc le polynôme $A = \sum_{k=0}^{n-1}(a_{k}-a_{k}^{\prime})X^{k}$,
de degré $\leqslant n-1$, annule $u$; il est donc multiple du polynôme minimal $\mu_{u}$. Or $\mu_{u}$ divise $\chi_{u} = (X-1)^{n}$,
donc $\mu_{u} = (X - 1)^{m}$ avec $m$ minimal tel que $\Delta^{m} = 0$; la question 2.1 donne $m = n$, donc $deg \mu_{u} =$
$n > deg A$. Un multiple non nul de $\mu_{u}$ étant de degré $\geqslant n$, on a nécessairement $A = 0$, c'est-à-dire
$a_{k} = a_{k}^{\prime}$ pour tout $k$.

Vérification sur le plus petit cas autorisé, $n = 5$ :

$P(X + 5) - 5P(X + 4) + 10P(X + 3) - 10P(X + 2) + 5P(X + 1) - P(X) = 0,$

c'est-à-dire la différence finie d'ordre $5$ d'un polynôme de degré $\leqslant 4$, nulle comme attendu.

**Commentaire du correcteur.** Trois vigilances. (i) La formule du binôme dans $\mathcal{L}(E)$ n'est
valable que pour des endomorphismes qui commutent : il faut le dire, même si ici l'un des deux est
ldc'eiodnqenuneitriet$-$ sét. $n$ i(.mii()miiLié)edLisa'iétgnnmoena:cisé $af^{k}$ daei $=$ tmp $($ aa$-$ nrd $1$ tie$)e^{n}d^{-}$ d $e^{k}$ es $\bigl(l^{n k}$ ea $\bigr)$ n,triéeeptrosnnrosenel.a $($ t$-$ ifs $1):^{k}$ i $\bigl(l^{n k}$ f $\bigr)$ a;uotndolenccocnotnrsôtlaetesrurqu $k$ e $=(-n1-)^{n-}1,^{k}\bigl(q_{k}^{n}$ u $\bigr)$ i $\in$ do $\mathbb{Z}$ it,
## Exercice 2

**Question 1**

**Rédaction.** Pour $n \geqslant 1$, $n^{2} + a^{2} \geqslant n^{2} > 0$, donc $u_{n}$ est bien défini et

$0 < u_{n} = \frac{1}{n^{2} + a^{2}} \leqslant \frac{1}{n^{2}}.$

La série de Riemann $\sum1/n^{2}$ converge ( $\alpha = 2 > 1$). Par comparaison de séries à termes positifs,

$\sum_{n\geqslant1} \frac{1}{n^{2} + a^{2}}$ converge.

$\square$

**Commentaire du correcteur.** On peut aussi dire $u_{n} \sim 1/n^{2}$ (équivalent de termes positifs,
donc transfert de nature licite). Le seul point à ne pas escamoter est que le dénominateur ne s'annule
pas : c'est vrai pour $n \geqslant 1$ quel que soit $a$ réel, y compris $a = 0$.

**Question 2**

**Stratégie.** On étudie séparément les deux bouts de l'intervalle : en $0$ la fonction se prolonge
par continuité, en $+\infty$ elle est dominée par une exponentielle décroissante. Il n'y a pas d'autre
singularité, $e^{t} - 1$ ne s'annulant que en $t = 0$.
**Rédaction.** Posons $f(t) = \frac{sin(at)}{e^{t} - 1}$ pour $t > 0$. La fonction $f$ est continue sur $]0,+\infty[$ comme

quotient de fonctions continues dont le dénominateur ne s'annule pas ( $e^{t} > 1$ pour $t > 0$).

Au voisinage de $0^{+}$. On écrit $f(t) = \frac{sin(at)}{t} \cdot \frac{t}{e^{t} - 1}$. Or $\frac{sin(at)}{t} \rightarrow a$ et $\frac{t}{e^{t} - 1} \rightarrow 1$ quand

$t$ el $\rightarrow$ le e $0s^{+}$ t,indtoéngcra $f$ b $($ le $t)$ s $\rightarrow$ ur $a]0$.$,$ A $1]$ i.nsi $f$ est bornée au voisinage de $0^{+}$ et se prolonge par continuité en $0$ :

Au voisinage de $+\infty$. Pour $t \geqslant 1$ on a $e^{t-1} \geqslant 1$, donc $e^{t} - e^{t-1} \leqslant e^{t} - 1$, c'est-à-dire $e^{t} - 1 \geqslant$
$(1 - e^{-1})e^{t}$. D'où
$\vert f(t)\vert \leqslant \frac{1}{e^{t} - 1} \leqslant \frac{1}{1 - e^{-1}} e^{-t} (t \geqslant 1),$

et $t \mapsto e^{-t}$ est intégrable sur $[1,+\infty[$. Par comparaison, $f$ est intégrable sur $[1,+\infty[$.

Finalement $f$ est intégrable sur $]0,+\infty[$, donc

$\int_{0}^{+\infty} \frac{sin(at)}{e^{t} - 1} dt$ existe (et converge absolument).

$\square$

$f(t)$

$1$

$0.5$

$0$
$0 2 4 6 8$
$t$

**Figure 3** – Allure de $f(t) = \frac{sin(at)}{e^{t}-1}$ pour $a = 1$. La fonction se prolonge par continuité en $0$ avec
la valeur $a = 1$ (point marqué); elle change de signe en $t = \pi \simeq 3,14$, mais l'amplitude y est déjà
inférieure à $0,02$ : la décroissance exponentielle assure l'intégrabilité en $+\infty$.

**Commentaire du correcteur.** Deux fautes fréquentes. La première : traiter la borne $0$ comme
si $sin(at) \sim at$ suffisait, sans dire que c'est le quotient qui a une limite finie (et en oubliant le cas
$a = 0$, où $sin(at)$ n'est équivalent à rien). La seconde : majorer $e^{t} - 1$ par $e^{t}$ dans le mauvais sens;
l'inégalité utile est une minoration du dénominateur, valable seulement à partir d'un certain rang,
ici $t \geqslant 1$.

**Question 3**

**Rédaction.** Soit $t > 0$. Alors $0 < e^{-t} < 1$, donc la série géométrique de raison $e^{-t}$ converge, et

$\sum_{k=1}^{-kt}^{+\infty}e = \sum_{k=1}^{-t}^{+\infty}\bigl(e \bigr)^{k} = \frac{e^{-t}}{1 - e^{-t}} = \frac{e^{-t} e^{t}}{\bigl(1 - e^{-t}\bigr)e^{t}} = \frac{1}{e^{t} - 1}.$

D'où
$+\infty$
$\forall t > 0, \frac{1}{e^{t} - 1} = \sum_{k=1}^{-kt}e .$

$\square$
**Commentaire du correcteur.** La somme commence à $k = 1$ : c'est $\frac{q}{1-q}$ et non $\frac{1}{1-q}$. Il faut
séégraileemdievnetrgjeu.stifier $\vert e^{-t}\vert < 1$, ce qui utilise l'hypothèse $t > 0$ — l'égalité est fausse pour $t < 0$, où la

**Question 4**

**Stratégie.** On passe par l'exponentielle complexe : $sin(at) = Im(e^{iat})$ et $t \mapsto e^{\lambda t}$ s'intègre
explicitement dès que $\lambda /= 0$, la convergence étant assurée par $Re\lambda < 0$.
$e^{-kt}$ **R**, **é** in **d** t **a** ég **c** r **t** a **io** b **n** le**.** sSuorit $[0k,+\in\infty\mathbb{N}[^{\ast}$.:Leallefoenscttdioonnc $t \mapsto$ inté $s$ g $in$ r $($ a $a$ b $t$ l$)$ e $e^{-}$ e $t^{kt}$ l'einsttécgornatleincuoensvuerrg $[0$ e$,$ a $+$ b $\infty$ so $[$ luemt e $\vert$ n $si$ t $n$. $(at)e^{-kt}\vert \leqslant$

Posons $\lambda = ia - k$, de sorte que $Re\lambda = -k < 0$ et $\lambda /= 0$. Pour $A > 0$,

$\int_{0}^{A} e^{\lambda t} dt = \bigl[\frac{e^{\lambda t}}{\lambda}\bigr]_{0}^{A} = \frac{e^{\lambda A} - 1}{\lambda},$ avec $\vert e^{\lambda A}\vert = e^{-kA} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Donc
$\int_{0}^{+\infty} e^{(ia-k)t} dt = \frac{-1}{ia - k} = \frac{1}{k - ia} = \frac{k + ia}{k^{2} + a^{2}}.$

Ctioonmmà eva $s$ l $i$ e $n$ u $($ r $a$ s $t)$ c $eo^{-}m^{k}p^{t}$ l $=$ ex $I$ e $m$ s $\bigl($ in $et^{(}é^{ia}g^{-}r^{k}a^{)}b^{t}\bigr)$ le,etonquoebtlaienptartie imaginaire commute avec l'intégrale d'une fonc-

$\forall k \in \mathbb{N}^{\ast}, \int_{0}^{+\infty} sin(at)e^{-kt} dt = \frac{a}{a^{2} + k^{2}}.$

$\square$

**Commentaire du correcteur.** La double intégration par parties est une alternative correcte,
mais il faut alors mener le calcul jusqu'au bout sur $[0,A]$ et faire tendre $A$ vers $+\infty$, sans oublier les
c $c_{\frac{a}{a^{2}+k^{2}}}$ r'eoscthel.àtsq. uAevescerlt'e $k$ xp $\geqslant$ on $1$ e.ntOienllecocnotmrôplelexlee,rélesuplotainttpàarjulsatipfiaerriteést: $\vert$ l $e$' $i^{\lambda}n^{A}$ t $\vert$ ég $\rightarrow$ ra $0$ le, eqsuti irmeppoasieresuenr $Ra$, $e\lambda$ co $<$ mm $0$ e:

**Question 5**

**Stratégie.** On injecte le développement de la question 3 sous l'intégrale et on intervertit somme
e $\vert$ t $sin$ in $x$ té $\vert$ g $\leqslant$ ra $\vert$ l $x$ e. $\vert$ Lpeertmhéeot,rèemnegadg'innaténgtruatniofnactteerumre $1/$ à $kt_{2}$ ersmome mdeamblaen—de dlaemmaajjoorraetrio $\int$ n $\vert fb_{k}$ r $\vert$ u,tcaeleq $\vert$ u $s$ e $in$ l' $($ i $a$ n $t$ é$)$ g $\vert$ a $\leqslant$ lit $1$ é

ne donnerait que $1/k$, non sommable.
$x \geqslant$ **R** $0$. **éd** P **a** o **c** u **t** r **io** $x$ **n** $\geqslant$**.** P $0$,re $s$ u $in$ ve $x$ d $=$ e $\int_{0}^{x}$ l'in $c$ é $o$ g $s$ a $u$ li $d$ té $u$., Ldaonfconction $sin$ est impaire et $\vert \cdot \vert$ paire : il suffit de traiter

$\vert sinx\vert \leqslant \int_{0}^{x} \vert cosu\vert du \leqslant \int_{0}^{x} 1du = x = \vert x\vert.$

Donc $\vert sinx\vert \leqslant \vert x\vert$ pour tout $x \in \mathbb{R}$. $\square$

Application du théorème d'intégration terme à terme. Posons, sur $I = ]0,+\infty[$, $f_{k}(t) =$
$sin(at)e^{-kt}$ pour $k \geqslant 1$. Vérifions les hypothèses du théorème (version « série de fonctions
intégrables à somme des normes finie ») :
— chaque $f$ est continue sur $I$ et intégrable sur $I$ (question 4);
— la série $\sum_{k\geqslant1}^{k} f_{k}$ converge simplement sur $I$ : pour $t > 0$ fixé, la question 3 donne $\sum_{k\geqslant1} e^{-kt} =$

$\frac{1}{e^{t}-1}$, donc, en multipliant par le facteur constant $sin(at)$, $\sum_{k\geqslant1} f_{k}(t) = \frac{sin(at)}{e^{t}-1} = f(t)$;
— la somme $f$ est continue sur $I$ (question 2);
— enfin, grâce à $\vert sin(at)\vert \leqslant \vert a\vert t$,

$\int_{I} \vert f_{k}(t)\vert dt \leqslant \vert a\vert\int_{0}^{+\infty} te^{-kt} dt = \vert a\vert\bigl(\Bigl[\frac{-te^{-kt}}{k}\Bigr]_{0}^{+\infty} + \frac{1}{k} \int_{0}^{+\infty} e^{-kt}dt\bigr) = \frac{\vert a\vert}{k^{2}},$

et $\sum_{k\geqslant1} \frac{\vert a\vert}{k^{2}}$ converge, donc $\sum_{k\geqslant1} \int_{I} \vert f_{k}\vert < +\infty$.

Le théorème s'applique : $f$ est intégrable sur $I$ et

$\int_{0}^{+\infty} \frac{sin(at)}{e^{t} - 1} dt = \sum_{k=1 0}^{+\infty}\int^{+\infty} sin(at)e^{-kt} dt = \sum_{k=1}^{+\infty} \frac{a}{a^{2} + k^{2}},$

soit, en sortant le facteur constant $a$ (licite, la série convergeant par la question 1),

$\int_{0}^{+\infty} \frac{sin(at)}{e^{t} - 1} dt = a\sum_{k=1}^{+\infty} \frac{1}{a^{2} + k^{2}} = H(a).$

$\square$

**Commentaire du correcteur.** L'énoncé exige explicitement que « le théorème utilisé soit cité
avec précision » et ses hypothèses vérifiées : les quatre points ci-dessus doivent figurer. Deux pièges.
D'abord, la version « positive » du théorème ne s'applique pas ici : $f_{k}$ change de signe, il faut la
vsdéeerrisleaioddniévamevroegncetn $\sum$ rteer $\int$.: $\vert$ c $f$' $e^{k}$ s $\vert$ t $<$ pr $+$ éc $\infty$ is.émEennsutipteo,ulraqumoai jlo'érnaotinocné $\vert$ s $s$ o $i$ u $n$ ffl $(a$ e $t)$ l $\vert$'i $\leqslant$ nég $1$ acliotnéd $\vert$ u $s$ i $i$ t $n$ à $x\vert\int\leqslant\vert f\vert^{k}x\vert\vert\leqslant$— $1$ e$/$ t $k$ deetmàanudnee

**Question 6**

**Rédaction.** Pour $k \geqslant 1$, posons $g_{k} : \mathbb{R} \rightarrow \mathbb{R}$, $g_{k}(a) = \frac{1}{a^{2} + k^{2}}$. Chaque $g_{k}$ est continue sur $\mathbb{R}$

(dénominateur $\geqslant k^{2} > 0$), et

$\forall a \in \mathbb{R}, 0 < g_{k}(a) \leqslant \frac{1}{k^{2}},$ donc $\Vert g_{k}\Vert_{\infty,\mathbb{R}} = \frac{1}{k^{2}}$

(la borne est atteinte en $a = 0$). Comme $\sum_{k\geqslant1} \frac{1}{k^{2}}$ converge, la série $\sum g_{k}$ converge **normalement** sur
$\mathbb{R}$, donc uniformément. Par le théorème de continuité de la somme d'une série de fonctions (série de
fonctions continues convergeant uniformément sur $\mathbb{R}$), la somme $S : a \mapsto \sum_{k=1}^{+\infty} \frac{1}{a^{2}+k^{2}}$ est continue
sur $\mathbb{R}$. En particulier elle est continue en $0$, d'où

$\sum_{a\rightarrow0}^{+\infty}lim \frac{1}{a^{2} + k^{2}} = S(0) = \sum_{k=1}^{+\infty} \frac{1}{k^{2}} = \zeta(2) = \frac{\pi^{2}}{6}.$

$k=1$
$\square$

**Commentaire du correcteur.** Ici encore le théorème doit être nommé : c'est la continuité
de la somme, et l'hypothèse à vérifier est la convergence **uniforme** (qu'on obtient par convergence
normale, plus facile à établir). Passer à la limite terme à terme sans justification — « chaque terme
tend vers $1/k^{2}$, donc la somme aussi » — est exactement l'erreur que ce type de question sanctionne :
c'est une interversion limite/somme.

**Question 7.1**

**Rédaction.** Soient $a \in ]-1,1[$ et $k \geqslant 1$. Posons $q = -\Bigl(\frac{a}{k}\Bigr)^{2}$. Alors

$\vert q\vert = \frac{a^{2}}{k^{2}} \leqslant a^{2} < 1,$

donc la série géométrique $\sum_{n\geqslant0} q^{n}$ converge, de somme $\frac{1}{1-q}$. Ainsi

$\frac{1}{k^{2}} \sum_{n=0}^{+\infty}(-1)^{n} \Bigl(\frac{a}{k}\Bigr)^{2n} = \frac{1}{k^{2}} \sum_{n=0}^{n}^{+\infty}q = \frac{1}{k^{2}} \cdot \frac{1}{1 +}_{\frac{a^{2}}{k^{2}}} = \frac{1}{k^{2} + a^{2}},$

c'est-à-dire
$\forall a \in ]-1,1[, \forall k \geqslant 1, \frac{1}{a^{2} + k^{2}} = \frac{1}{k^{2}} \sum_{n=0}^{+\infty}(-1)^{n} \Bigl(\frac{a}{k}\Bigr)^{2n} .$

$\square$
**Commentaire du correcteur.** La raison $\bigl($ d $\bigr)e_{2}$ la série géométrique est $-\bigl(\frac{a}{k}\bigr)^{2}$, négative : il faut
dquonec $\vert a$ m $\vert <$ ajo $1$ reert s $k$ on $\geqslant$ m $1$ oddounlne,enett $\vert$ n $\frac{a}{k}$ o $\vert$ n $\leqslant$ éc $\vert a$ ri $\vert$ r $<$ e « $1 -$: c' $e^{\frac{a}{k}}$ st u $<$ ne $1$ m»a,joceraqtiuoinsuernaiiftorvmraeiemna $k$ i,s qinusiurffiesssaenrvt.irNa oàtelar

question suivante.

**Question 7.2**

**Stratégie.** On reporte la question 7.1 dans la question 5 : il apparaît une somme double, sur $k$
puis sur $n$, qu'il faut intervertir. L'outil au programme est le théorème de sommation par paquets
(Fubini) pour les familles sommables; il faut donc établir la sommabilité de la famille double, ce qui
se fait en calculant $\sum_{k} \sum_{n} \vert c_{k,n}\vert$. $\ast$
**Rédaction.** Soit $a \in ]-1,1[$ fixé. Posons, pour $(k,n) \in \mathbb{N} \times \mathbb{N}$,

$c_{k,n} = (-1)^{n} \frac{a^{2n}}{k^{2n+2}}$ de sorte que $\vert c_{k,n}\vert = \frac{1}{k^{2}} \bigl(\frac{a^{2}}{k^{2}}\bigr)^{n} .$

Sommabilité. À $k$ fixé, comme $\frac{a^{2}}{k^{2}} \leqslant a^{2} < 1$,

$\sum_{n=0}^{+\infty}\vert c_{k,n}\vert = \frac{1}{k^{2}} \cdot \frac{1}{1 -}_{\frac{a^{2}}{k^{2}}} = \frac{1}{k^{2} - a^{2}} ($ fini, car $k^{2} - a^{2} \geqslant 1 - a^{2} > 0).$

Ensuite, pour $k \geqslant 2$ on a $k^{2} - a^{2} \geqslant k^{2} - 1 \geqslant \frac{3}{4}k^{2}$, donc $\frac{1}{k^{2}-a^{2}} \leqslant \frac{4}{3k^{2}}$ ; la série $\sum_{k\geqslant2} \frac{4}{3k^{2}}$ converge, et
le terme $k = 1$ est fini. Donc
$\sum_{k=1 n=0}^{+\infty +\infty}\sum\vert c_{k,n}\vert < +\infty :$

la famille $(c_{k,n})_{(k,n)\in\mathbb{N}}\ast_{\times\mathbb{N}}$, indexée par un ensemble dénombrable, est sommable.
Interversion. Le théorème de sommation par paquets pour les familles sommables (théorème de
Fubini) autorise alors le calcul de la somme de la famille en groupant selon $k$ ou selon $n$, avec le
même résultat :
$\sum_{k=1 n=0}^{+\infty +\infty}\sum c_{k,n} = \sum_{n=0 k=1}^{+\infty +\infty}\sum c_{k,n}.$

Le membre de gauche vaut, par la question 7.1, $\sum_{k\geqslant1} \frac{1}{a^{2}+k^{2}}$. Le membre de droite vaut, en sortant
les facteurs indépendants de $k$ (licite, chaque série en $k$ étant convergente puisque $2n + 2 \geqslant 2 > 1$),

$+\infty$
$\sum_{n=0}^{+\infty}(-1)^{n}a\sum_{k=1}^{2n} \frac{1}{k^{2n+2}} = \sum_{n=0}^{+\infty}(-1)^{n}\zeta(2n + 2)a^{2n}.$

En multipliant par $a$ et en utilisant la question 5 :

$\forall a \in ]-1,1[, H(a) = \int_{0}^{+\infty} \frac{sin(at)}{e^{t} - 1} dt = \sum_{n=0}^{+\infty}(-1)^{n}\zeta(2n + 2)a^{2n+1}.$

$\square$

**Commentaire du correcteur.** Trois points de rigueur. (i) L'interversion de deux sommes
infinies ne se fait pas « par linéarité » : elle exige la sommabilité de la famille double, qu'il faut

calculer. (ii) La majoration $\frac{1}{k^{2}-a^{2}} \leqslant \frac{4}{3k^{2}}$ n'est valable qu'à partir de $k = 2$ : le terme $k = 1$ se traite
à part, faute de quoi la majoration est fausse pour $a$ proche de $1$. (iii) $\zeta(2n + 2)$ n'a de sens que
parce que $2n+2 > 1$ pour tout $n \geqslant 0$; c'est immédiat mais mérite d'être dit, puisque $\zeta$ n'est définie
ici que sur $]1,+\infty[$. Contrôle : en $a = 0$, les deux membres sont nuls.

**Question 7.3**

**Rédaction.** Posons $b_{m} = 0$ si $m$ est pair et $b_{2n+1} = (-1)^{n}\zeta(2n + 2)$ pour $n \in \mathbb{N}$. La question
7.2 s'écrit
$\forall a \in ]-1,1[, H(a) = \sum_{m=0}^{+\infty}b_{m} a^{m},$

et cette série entière converge en tout point de $]-1,1[$ (la question 7.2 en établit précisément la
convergence). Son rayon de convergence $R$ vérifie donc $R \geqslant 1$.

Or la somme d'une série entière est de classe $\mathcal{C}^{\infty}$ sur l'intervalle ouvert de convergence $]-R,R[$, et
ses dérivées s'obtiennent par dérivation terme à terme. Comme $]-1,1[ \subset ]-R,R[$ et que $H$ coïncide
avec cette somme sur $]-1,1[$,

$H$ est de classe $\mathcal{C}^{\infty}$ sur $]-1,1[.$

$\square$

**Commentaire du correcteur.** Il faut passer par le rayon de convergence : le théorème de
régularité ne porte que sur l'intervalle ouvert de convergence, et l'on ne sait rien a priori du comportement en $\pm1$. Une preuve alternative par le théorème de régularité des intégrales à paramètre est
$p$
possible, mais coûteuse (il faudrait dominer toutes les dérivées $\partial a$ ); le titre de la question 7 indique
clairement la voie attendue.

**Question 7.4**

**Rédaction.** Pour une série entière de rayon de convergence $R > 0$ et de somme $H$, les coefficients
s'expriment par les dérivées en $0$ : $b_{m} = \frac{H^{(m)}(0)}{m!}$, c'est-à-dire $H^{(m)}(0) = m!b_{m}$. Avec les $b_{m}$ de la

question 7.3 :

$(p) (p) \frac{p-1}{2}$
$\frac{H (0) = 0 si p est pair; H (0) = (-1) p! \zeta(p + 1) si p est impair.}{(2n+1) n (2n)}$

Autrement dit, en posant $p = 2n + 1$, $H (0) = (-1) (2n + 1)!\zeta(2n + 2)$, et $H (0) = 0$. $\square$
Contrôle. Pour $p = 0$ : $H(0) = 0$, ce qui est exact puisque $H(0) = \int_{0}^{+\infty} 0dt = 0$. Pour
$p = 1$ : $H^{\prime}(0) = \zeta(2) = \frac{\pi^{2}}{6}$. On retrouve bien la question 6, car $H(a) = aS(a)$ donne $H^{\prime}(0) =$
$lim_{a\rightarrow0} \frac{H(a)-H(0)}{a} = lim_{a\rightarrow0} S(a) = \frac{\pi^{2}}{6}$.

**Commentaire du correcteur.** L'annulation des dérivées d'ordre pair traduit l'imparité de $H$
(visible sur l'intégrale : $sin(-at) = -sin(at)$); le signaler est un bon contrôle. L'erreur classique
consiste à écrire $H^{(p)}(0) = p!(-1)^{p}\zeta(p + 1)$ en oubliant que l'indice de sommation $n$ n'est pas $p$ : la
relation est $p = 2n + 1$, d'où l'exposant $\frac{p-1}{2}$.

**Question 8**

**Rédaction.** Posons $\varphi(t) = \frac{lnt}{t - 1}$ pour $t \in ]0,1[$; $\varphi$ y est continue (le dénominateur ne s'annule

pas) et positive (numérateur et dénominateur sont tous deux strictement négatifs).
de $1E_{-}$ n, e $1t^{-}$ i.nEténgrpaobslaenstu $t$ r $=\bigl[_{\frac{1}{2}},11+\bigl[$. $h$ avec $h \rightarrow 0^{-}$, $\varphi(t) = \frac{ln(1+h)}{h} \rightarrow 1$. Donc $\varphi$ est bornée au voisinage

**En** $0^{+}$**.** On a $\surd$
$\surd$
$t\varphi(t) = \frac{t lnt}{t - 1} -_{t\rightarrow}--_{0}\rightarrow_{+} \frac{0}{-1} = 0,$

p $\bigr]0$ a$,r_{\frac{1}{2}}$ c $\bigr]$ ro(iRssieamncaensnc,o $\alpha$ mp $=$ a $r_{\frac{1}{2}}$ ée $<$ s ( $1\surd$). $t$ C $ln$ om $t \rightarrow$ me $0\varphi$). $\geqslant$ Do $0$ n,cla $\varphi($ c $t$ o$)$ m $=$ pa $o$ r $\bigl($ a $ti^{-}$ s $o^{1/}n^{2}\bigr)$ doennn $0e^{+}$ l,'ientté $t$ g $\mapsto$ rab $t^{-}$ il $i^{1}t^{/}é^{2}$ deset $\varphi$ instuégrr $\bigr]$ a $0$ b$,$ l $e_{\frac{1}{2}}\bigr]$ s.ur

Donc $\varphi$ est intégrable sur $]0,1[$ et

$\int_{0}^{1} \frac{lnt}{t - 1} dt$ converge.

$\square$

$\varphi(t)$

$4$

$3$

$2$

$1$

$0$
$0 0.25 0.5 0.75 1$
$t$

**Figure 4** – Allure de $\varphi(t) = \frac{lnt}{t-1}$ sur $]0,1[$ : positive, décroissante, de limite finie $1$ en $1^{-}$ (point
marqué, asymptote pointillée) et divergence seulement logarithmique en $0^{+}$ — donc intégrable. L'aire
sous la courbe vaut $\pi^{2}/6 \simeq 1,645$ (questions 11 et 12).

**Commentaire du correcteur.** La singularité en $1$ est **apparente** : c'est le premier point à
établir, faute de quoi on cherche à traiter un faux problème. En $0$, la comparaison à $t^{-1/2}$ est plus
sûre que l'affirmation « $\int_{0}^{1} \vert lnt\vert dt$ converge », qui est vraie mais qu'il faudrait alors justifier.

**Question 9**

**Rédaction.** Soit $p \in \mathbb{N}$. La fonction $h_{p} : t \mapsto t^{p} lnt$ est continue sur $]0,1]$. Par croissances
comparées,
$\surd p_{+^{1}}$
$t \vert h_{p}(t)\vert = t 2 \vert lnt\vert -_{t\rightarrow}--_{0}\rightarrow_{+} 0 ($ car $p + \frac{1}{2} > 0),$

sduornc$]0\vert,h1_{p}](t$:$)\vert = o\bigl(t^{-1/2}\bigr)$ en $0^{+}$, et $t \mapsto t^{-1/2}$ est intégrable sur $]0,1]$. Par comparaison, $h_{p}$ est intégrable

$\forall p \in \mathbb{N}, I_{p} = \int_{0}^{1} t^{p} lntdt$ converge (absolument).

$\square$

**Commentaire du correcteur.** L'unique singularité est en $0$ ( $h_{p}$ est prolongeable par continuité
en $1$, où elle vaut $0$). L'exposant $\frac{1}{2}$ n'a rien de magique : n'importe quel $\alpha \in ]0,1[$ convient, mais il
faut en choisir un et vérifier $p + 1 - \alpha > 0$.

**Question 10**

**Rédaction.** Soit $p \in \mathbb{N}$ et $\epsilon \in ]0,1[$. Sur le segment $[\epsilon,1]$, une intégration par parties avec
$u(t) = lnt$ (de classe $\mathcal{C}^{1}$) et $v(t) = \frac{t^{p+1}}{p+1}$ (de classe $\mathcal{C}^{1}$, primitive de $t^{p}$) donne

$\int_{\epsilon}^{1} t^{p} lntdt = \bigl[\frac{t^{p+1}}{p + 1} lnt\bigr]_{\epsilon}^{1} - \int_{\epsilon}^{1} \frac{t^{p+1}}{p + 1} \cdot \frac{1}{t} dt = -\frac{\epsilon^{p+1} ln\epsilon}{p + 1} - \frac{1}{p + 1} \bigl[\frac{t^{p+1}}{p + 1}\bigr]_{\epsilon}^{1} .$

Soit
$\int_{\epsilon}^{1} t^{p} lntdt = -\frac{\epsilon^{p+1} ln\epsilon}{p + 1} - \frac{1 - \epsilon^{p+1}}{(p + 1)^{2}}.$

C9)o,monmepa $p$ ss $+$ e $1$ à $\geqslant$ la $1$ lim $>$ it $0$ e, : $\epsilon^{p+1} ln\epsilon \rightarrow 0$ et $\epsilon^{p+1} \rightarrow 0$ quand $\epsilon \rightarrow 0^{+}$. L'intégrale convergeant (question

$I_{p} = -\frac{1}{(p + 1)^{2}} (p \in \mathbb{N}).$

$\square$
Contrôle. $I_{0} = \int_{0}^{1} lntdt = [tlnt - t]_{0}^{1} = -1 = -\frac{1}{1^{2}}$. Le signe est cohérent : $lnt \leqslant 0$ sur $]0,1]$,
donc $I_{p} \leqslant 0$.

**Commentaire du correcteur.** L'intégration par parties doit se faire sur un segment $[\epsilon,1]$ puis
passer à la limite : écrire directement les crochets en $0$ revient à manipuler la forme indéterminée
$0 \times \infty$. Le contrôle de signe ( $I_{p} < 0$) élimine en une seconde une erreur de signe dans le crochet.

**Question 11**

**Stratégie.** Même schéma qu'à la question 5 : développement en série géométrique de $\frac{1}{1-t}$ sous
l'intégrale, puis intégration terme à terme. Ici les fonctions sont de signe constant, ce qui rend la
vérification des hypothèses plus légère.
**Rédaction.** Posons, sur $J = ]0,1[$, $g_{p}(t) = -t^{p} lnt$ pour $p \in \mathbb{N}$. Vérifions les hypothèses du
théorème d'intégration terme à terme :
— chaque $g_{p}$ est continue sur $J$, positive (car $lnt \leqslant 0$ sur $J$) et intégrable sur $J$ (question 9), avec
$\int_{J} g_{p} = -I_{p} = \frac{1}{(p + 1)^{2}}$ (question 10);

— $\sum_{p\geqslant0}$ multip $gl_{p}$ iancotnpvaerrglae csoimnsptlaenmteen$-$ t $l$ s $n$ u $t$ r, $J$ : pour $t \in ]0,1[$ fixé, $\vert t\vert < 1$ donc $\sum_{p\geqslant0} t^{p} = \frac{1}{1-t}$, et en

$\sum_{p=0}^{+\infty}g_{p}(t) = \frac{-lnt}{1 - t} = \frac{lnt}{t - 1} = \varphi(t);$

— la somme $\varphi$ est continue sur $J$ (question 8);
— enfin $\sum_{p=0 J}^{+\infty}\int \vert g_{p}\vert = \sum_{p=0}^{+\infty} \frac{1}{(p + 1)^{2}} < +\infty$ (série de Riemann convergente).

Le théorème d'intégration terme à terme donne donc

$\int_{0}^{1} \frac{lnt}{t - 1} dt = \sum_{p=0 0}^{+\infty}\int^{1}\bigl(-t^{p} lnt\bigr)dt = \sum_{p=0}^{+\infty} \frac{1}{(p + 1)^{2}},$

et le changement d'indice $p \leftarrow p + 1$ donne

$\int_{0}^{1} \frac{lnt}{t - 1} dt = \sum_{p=1}^{+\infty} \frac{1}{p^{2}}.$

$\square$

**Commentaire du correcteur.** Comme à la question 5, l'énoncé demande le nom du théorème
et la vérification de ses hypothèses. Le signe est le piège : $\frac{lnt}{t-1}$ est positive sur $]0,1[$ alors que $t lnt$
est négative, d'où le $-$ dans la définition de $g_{p}$ ; le résultat final est positif, comme la somme $\sum^{p}1/p^{2}$

— c'est le contrôle à faire. Le décalage d'indice ( $p + 1$ au lieu de $p$) est la seconde source d'erreur.

**Question 12**

**Rédaction.** Par la question 11 et la valeur rappelée dans l'énoncé,

$\int_{0}^{1} \frac{lnt}{t - 1} dt = \zeta(2) = \frac{\pi^{2}}{6} \simeq 1,645.$

$\square$
**Commentaire du correcteur.** La valeur $\zeta(2) = \frac{\pi^{2}}{6}$ est **donnée** par l'énoncé : il ne faut ni
chercher à la redémontrer, ni feindre de l'ignorer. Le résultat est positif, cohérent avec la positivité
de l'intégrande établie en question 8, et avec l'aire lue sur la figure. On notera que les deux moitiés
de l'exercice se rejoignent : $H^{\prime}(0) = \zeta(2)$ (question 7.4) et $\int_{0}^{1} \frac{lnt}{t-1}dt = \zeta(2)$; deux intégrales sans
rapport apparent valent la même constante.
## Exercice 3

**Question 1 (question de cours)**

**Rédaction.** Soient $a \in \mathbb{R}^{\ast}$ et $n \in \mathbb{N}^{\ast}$. Par composition des développements limités usuels en $0$ :

$e^{at} = \sum_{j=0}^{n} \frac{a^{j}t^{j}}{j!} + o(t^{n}) = 1 + at + \frac{a^{2}t^{2}}{2!} + \cdot\cdot\cdot + \frac{a^{n}t^{n}}{n!} + o(t^{n})$

$ln(1 + at) = at - \frac{a^{2}t^{2}}{2} + o(t^{2}).$

$\square$

**Commentaire du correcteur.** Ce sont deux développements du cours, à écrire sans démonsetrllaetitorna.nLsfeorsmeuel $o$ p $($ o $ui_{n}$ n$)$ t teench $o$ n $(ti_{n}$ q$)$ uepuesistqluaesu $a$ bessttituuntieonco $u$ ns $=$ ta $a$ n $t$ te: nelolenensutllliec.itAetctaenrt $a$ io $t$ n $\rightarrow$ au $0$ sqiugannedd $t$ u $\rightarrow$ sec $0$ o,nedt

terme de $ln(1 + u)$, qui est $-u^{2}/2$.

**Notations pour la suite.** Pour $t \in \mathbb{R}$ on pose

$G(t) = \sum_{i=1}^{k}p_{i} e^{x_{i}t},$ de sorte que $\Phi_{X}(t) = \frac{lnG(t)}{t} (t /= 0).$

Comme les $p_{i}$ sont $> 0$ et les exponentielles aussi, $G(t) > 0$ pour tout $t$ : le logarithme est bien
défini. De plus $G$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ (somme **finie** de fonctions $\mathcal{C}^{\infty}$) et $G(0) = \sum_{i} p_{i} = 1$.

**Question 2.1**

**Rédaction.** Si $X$ est certaine, elle prend une unique valeur $c \in \mathbb{R}_{+}$ avec probabilité $1$ : $k = 1$,
$x_{1} = c$, $p_{1} = 1$. Alors, pour tout $t \in \mathbb{R}^{\ast}$,

$\Phi_{X}(t) = \frac{1}{t} ln\bigl(1 \cdot e^{ct}\bigr) = \frac{ct}{t} = c.$

Donc
$\Phi_{X}$ est la fonction constante égale à $c = X(\Omega)$ sur $\mathbb{R}^{\ast}.$

$\square$

**Commentaire du correcteur.** Question de mise en route : le seul risque est d'oublier que «
certaine » impose $k = 1$ (et donc $p_{1} = 1$), ce qui fait disparaître le logarithme. On remarquera que
le résultat est cohérent avec la question 3.3, puisque $\mathbb{E}(X) = c$, et avec la question 3.5, puisque
$minX = maxX = c$.

**Question 2.2.1**

**Rédaction.** Ici $k = 2$, $x_{1} = 0$, $x_{2} = 1$, $p_{1} = p_{2} = \frac{1}{2}$. Pour $t \in \mathbb{R}^{\ast}$,

$\Phi_{Z}(t) = \frac{1}{t} ln\bigl(\frac{1}{2} + \frac{e^{t}}{2}\bigr) = \frac{1}{t} ln\bigl(\frac{1 + e^{t}}{2}\bigr).$

$\square$

**Question 2.2.2**

**Stratégie.** $\Phi_{Z}(t) = \psi(t)/t$ où $\psi(t) = ln \frac{1+e^{t}}{2}$ s'annule en $0$ : la singularité est donc apparente.
Pour obtenir la dérivabilité en $0$ du prolongé, un développement limité de $\psi$ à l'ordre $2$ suffit — il
fournit un développement limité d $\Bigl($ e $\Phi_{Z} \Bigr)$ à l'ordre $1$.
**Rédaction.** Posons $\psi(t) = ln \frac{1+e^{t}}{2}$ . Comme $\frac{1+e^{t}}{2} > 0$ pour tout $t$, $\psi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$,

et $\psi(0) = ln1 = 0$.
Développement limité à l'ordre $2$. Avec la question 1 ( $a = 1$, $n = 2$), $e^{t} = 1 + t + \frac{t^{2}}{2} + o(t^{2})$, donc

$\frac{1 + e^{t}}{2} = 1 + \frac{t}{2} + \frac{t^{2}}{4} + o(t^{2}) = 1 + w, w = \frac{t}{2} + \frac{t^{2}}{4} + o(t^{2}) -_{t\rightarrow}-\rightarrow_{0} 0.$

Comme $w^{2} = \frac{t^{2}}{4} + o(t^{2})$, le développement $ln(1 + w) = w - \frac{w^{2}}{2} + o(w^{2})$ donne

$\psi(t) = \frac{t}{2} + \frac{t^{2}}{4} - \frac{t^{2}}{8} + o(t^{2}) = \frac{t}{2} + \frac{t^{2}}{8} + o(t^{2}).$

Par conséquent, pour $t /= 0$,
$\Phi_{Z}(t) = \frac{\psi(t)}{t} = \frac{1}{2} + \frac{t}{8} + o(t).$

Prolongement. Définissons $\Phi\widetilde_{Z} : \mathbb{R} \rightarrow \mathbb{R}$ par $\Phi\widetilde_{Z}(t) = \Phi_{Z}(t)$ si $t /= 0$ et $\Phi\widetilde_{Z}(0) = \frac{1}{2}$. Alors
$\Phi_{Z}(t) = \frac{1}{2} + \frac{t}{8} +o(t)$ au voisinage de $0$ : $\Phi_{Z}$ admet un développement limité d'ordre $1$ en $0$, donc elle
$\widetilde \widetilde{\prime} \ast$
est dérivable en $0$, avec $\Phi_{Z}(0) = \frac{1}{2}$ et $\Phi_{Z}(0) = \frac{1}{8}$. Sur $\mathbb{R}$ , $\Phi_{Z} = \psi/id$ est un quotient de fonctions
de classe $\mathcal{C}^{\infty}$ à dénomin $\widetilde{at}$ eur non nul, $\widetilde{d}$ onc de classe $\mathcal{C}^{\infty}$, e $\widetilde{n}$ particulier dérivable. Ainsi

$\Phi_{Z}$ est dérivable sur $\mathbb{R},$ avec $\Phi_{Z}(0) = \frac{1}{2}$ et $\Phi_{Z}^{\prime}(0) = \frac{1}{8}.$
$\widetilde \widetilde \widetilde$

$\square$

$1$

$0.5$

$-10 -5 5 10 t$

**Figure 5** – Graphe de $\Phi_{Z}$. Le point marqué est la valeur du prolongement, $\Phi_{Z}(0) = \frac{1}{2} = \mathbb{E}(Z)$;
$\widetilde \widetilde$
la pente y vaut $\frac{1}{8} = \frac{V (Z)}{2}$. Les deux asymptotes horizontales sont $y = 0 = minZ$ en $-\infty$ et

$y = 1 = maxZ$ en $+\infty$ (question 3.5). La courbe est strictement croissante et reste dans $[0,1]$ : $\Phi_{Z}$
$\widetilde$
ne peut être impaire (question 3.6).

**Commentaire du correcteur.** L'erreur à éviter est de conclure à la dérivabilité par un «
théorème de prolongement » appliqué à la limite de $\Phi_{Z}^{\prime}$ : c'est possible, mais c'est la voie longue
(il faut calculer $\Phi_{Z}^{\prime}$ et lever une forme indéterminée). Le développement limité d'ordre $1$ suffit et
caractérise la dérivabilité en un point. Attention : un développement limité d'ordre $1$ en $0$ donne la
dérivabilité en $0$ seulement, pas au voisinage — d'où la nécessité de traiter $\mathbb{R}^{\ast}$ séparément.

**Question 3.1**

**Rédaction.** On suppose $k \geqslant 2$. Par la question 1 appliquée à chaque $x_{i}$ (avec $n = 2$; pour $x_{i} = 0$
le développement $e^{0} = 1$ est trivialement valable),

$x t 2 2 2$
$e i = 1 + x_{i}t + \frac{x_{i}t}{2} + o(t ).$

La somme portant sur un nombre fini $k$ de termes, on peut sommer les développements :

$G(t) = \sum_{i=1}^{k}p_{i} e^{x_{i}t} = \sum_{i=1}^{k}p_{i} +\Bigl(\sum_{i=1}^{k}p_{i}x_{i}\Bigr)t + \frac{1}{2}\Bigl(\sum_{i=1}^{k}p_{i}x_{i}^{2}\Bigr)t^{2} + o(t^{2}),$

$\{_{=}\}\{_{1} \} \{_{=\mathbb{E}}\}_{(}\{_{X)}\} \{_{=\mathbb{E}}\}_{(}\{_{X^{2})}\}$

les identifications venant de la définition de l'espérance d'une variable finie et de la formule de
transfert appliquée à $x \mapsto x^{2}$. Notons $m_{1} = \mathbb{E}(X)$ et $m_{2} = \mathbb{E}(X^{2})$; ainsi $G(t) = 1 + w$ avec
$w = m_{1}t + \frac{m2}{2}t^{2} + o(t^{2}) \rightarrow 0$ et $w^{2} = m_{1}^{2}t^{2} + o(t^{2})$. La question 1 donne alors

$lnG(t) = w - \frac{w^{2}}{2} + o(w ) = m_{1}t + \frac{m_{2}}{2}t - \frac{m_{1}}{2}t + o(t ) = \mathbb{E}(X)t + \frac{m_{2} - m_{1}}{2} t + o(t ).$
$2 2 2 2 2 2 2 2$

Or $m_{2} - m_{1}^{2} = \mathbb{E}(X^{2}) - \mathbb{E}(X)^{2} = V (X)$ (formule de König–Huygens). En divisant par $t /= 0$ :

$\Phi_{X}(t) = \mathbb{E}(X) + \frac{V (X)}{2} t + o(t) (t \rightarrow 0).$

$\square$

**Commentaire du correcteur.** Il faut un développement de $G$ à l'ordre $2$ pour obtenir $\Phi_{X}$ à
l'ordre $1$ : la division par $t$ fait perdre un ordre. Deux justifications à ne pas sauter : la somme est
finie (sinon on ne peut pas sommer des $o(t^{2})$), et $G(0) = 1$ (sinon $lnG$ n'a pas le développement
$ln(1 + w)$). Enfin, $l_{2}$ a variance apparaît naturellement : c'est le signe que le calcul est juste, puisque
le coefficient $\frac{m2-m_{1}}{2}$ doit être positif.

**Question 3.2**

**Rédaction.** Définissons $\Phi\widetilde_{X} : \mathbb{R} \rightarrow \mathbb{R}$ par $\Phi\widetilde_{X}(t) = \Phi_{X}(t)$ pour $t /= 0$ et $\Phi\widetilde_{X}(0) = \mathbb{E}(X)$.

En $0$. La question 3.1 s'écrit $\Phi_{X}(t) = \Phi_{X}(0)+ \frac{V (X)}{2}t+o(t)$ : $\Phi_{X}$ admet un développement limité
$\widetilde \widetilde \widetilde$
d'ordre $1$ en $0$, donc elle est dérivable en $0$ (et a fortiori continue en $0$), de nombre dérivé $\frac{V (X)}{2}$.

Sur $\mathbb{R}^{\ast}$. $G$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ et strictement positive, donc $lnG$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$; le
quotient $t \mapsto \frac{lnG(t)}{t}$ est donc de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{\ast}$, en particulier dérivable.

Donc
$\Phi_{X}$ est dérivable sur $\mathbb{R}.$
$\widetilde$
$\square$

**Commentaire du correcteur.** Le mot « prolongée » suppose que l'on donne explicitement la
valeur en $0$ : c'est cette valeur, et elle seule, qui rend le prolongement continu. Traiter $\mathbb{R}^{\ast}$ à part est
indispensable : la question 3.1 ne dit rien de la dérivabilité ailleurs qu'en $0$.

**Question 3.3**

**Rédaction.** Par construction du prolongement (question 3.2) et par la question 3.1,

$\Phi\widetilde_{X}(0) =_{t}l_{\rightarrow}im_{0}\Phi_{X}(t) =_{t}l_{\rightarrow}im_{0}\Bigl(\mathbb{E}(X) + \frac{V (X)}{2}t + o(t)\Bigr) = \mathbb{E}(X).$

Rappelons que $X$ est finie, donc d'espérance finie, et que $\mathbb{E}(X) = \sum_{i=1}^{k} x_{i} \mathbb{P}(X = x_{i}) = \sum_{i=1}^{k} p_{i}x_{i}$.
Donc
$\Phi_{X}(0) = \mathbb{E}(X).$
$\widetilde$
$\square$

**Commentaire du correcteur.** La réponse tient en une ligne parce que tout le travail a été
fait en 3.1; il faut néanmoins écrire le lien, c'est-à-dire dire que le terme constant du développement
limité est la limite en $0$, donc la valeur du prolongement. Vérification sur l'exemple de la question
2.2 : $\mathbb{E}(Z) = \frac{1}{2}$, qui est bien la valeur trouvée en 2.2.2.

**Question 3.4**

**Rédaction.** Le coefficient du terme de degré $1$ du développement limité obtenu en 3.1 est le
nombre dérivé en $0$ du prolongement :

$\Phi_{X}^{\prime}(0) = \frac{V (X)}{2} = \frac{\mathbb{E}(X^{2}) - \mathbb{E}(X)^{2}}{2}$
$\widetilde$

c'est-à-dire la moitié de la variance de $X$. $\square$

**Commentaire du correcteur.** Le facteur $\frac{1}{2}$ est le piège de la question : il vient de ce que le
coefficient de $t^{2}$ dans $lnG$ est $\frac{V (X)}{2}$, et non $V (X)$. Contrôle sur l'exemple : $V (Z) = \frac{1}{4}$ pour $Z \sim \mathcal{B}(\frac{1}{2})$,
et l'on avait trouvé $\Phi_{Z}^{\prime}(0) = \frac{1}{8} = \frac{V (Z)}{2}$.
$\widetilde$

**Question 3.5**

ccoelrur **S** eic **t** dt **r** ei **a** fp **t** p **é** lru **g** ès **i** s **e**,p**.** peÀtuiitsl' $x$ io $n_{i}$ nfiqnduiia,vnuisdne $t$ spe $\rightarrow$ aurl $-$ t $t$.e $\infty$ rm.eOdne lleafsaocmtomriesed,ocmeiqnuei:rceenlduiledelopglaursitghrmaneda $xffi^{i}$ nqeueannd $t t$ au $\rightarrow$ te $+$ r $\infty$ me,

**Rédaction.** Limite en $+\infty$. Factorisons le terme $i = k$ :

$G(t) = p_{k} e^{x_{k}t} \Bigl(1 + \sum_{i=1}^{k-1} \frac{p_{i}}{p_{k}} e^{(x_{i}-x_{k})t}\Bigr) = p_{k} e^{x_{k}t} \bigl(1 + \epsilon(t)\bigr).$

Plaosuorm $i$ m $\leqslant$ e $k$ é$-$ ta $1$ ntonfinaie $x,_{i}\epsilon-(tx)_{k}\rightarrow<00$. P(laers $x$ c $o_{i}$ nssoénqtureanntgés strictement), donc $e^{(x_{i}-x_{k})t} \rightarrow 0$ quand $t \rightarrow +\infty$;

$\Phi_{X}(t) = \frac{lnG(t)}{t} = \frac{x_{k}t + lnp_{k} + ln 1 + \epsilon(t)}{t}\bigl( \bigr) = x_{k} + \frac{lnp_{k} + ln 1 + \epsilon(t)}{t}\bigl( \bigr).$

Le numérateur de la fraction tend vers $lnp_{k}$ (fini) et $t \rightarrow +\infty$, donc la fraction tend vers $0$ :

$t_{\rightarrow}li_{+}m_{\infty}\Phi\widetilde_{X}(t) = x_{k} = max\bigl(X(\Omega)\bigr).$

Limite en $-\infty$. On factorise cette fois le terme $i = 1$ :

$G(t) = p_{1} e^{x1t} \Bigl(1 + \sum_{i=2}^{k} \frac{p_{i}}{p_{1}} e^{(x_{i}-x1)t}\Bigr) = p_{1} e^{x1t} \bigl(1 + \eta(t)\bigr).$

$\eta$ P $($ o $t$ u$)$ r $\rightarrow i \geqslant0$. $2$ L,e $xm_{i}-$ êm $xe_{1}$ c $>$ al $0$ cueltd $t$ o $\rightarrow$ nne$-\infty$, donc $(x_{i} - x_{1})t \rightarrow -\infty$ et $e^{(x_{i}-x1)t} \rightarrow 0$; la somme étant finie,

$\Phi_{X}(t) = x_{1} + \frac{lnp_{1} + ln 1 + \eta(t)}{t}\bigl( \bigr) -_{t}-_{\rightarrow}-_{-}-_{\infty}\rightarrow x_{1},$

soit $\bigl( \bigr)$
$lim \Phi_{X}(t) = x_{1} = min X(\Omega) .$
$t\rightarrow-\infty \widetilde$
$\square$

**Commentaire du correcteur.** La factorisation doit changer de terme selon le signe de $t$ : c'est
l'unique difficulté, et l'oublier conduit à annoncer $x_{k}$ des deux côtés. Il faut aussi remarquer que
$\frac{lnp_{k}}{t} \rightarrow 0$ parce que $p_{k}$ est une constante strictement positive fixée — c'est l'hypothèse $p_{i} > 0$ de

l'énoncé qui sert ici. Le résultat est conforme à l'intuition : $\Phi_{X}$ interpole entre le minimum et le
$\widetilde$
maximum de $X$, en passant par $\mathbb{E}(X)$ en $t = 0$.

**Question 3.6**

**Rédaction.** Réponse : non, $\Phi_{X}$ ne peut pas être impaire lorsque $k \geqslant 2$.
$\widetilde$
Supposons $\Phi_{X}$ impaire. Comme elle est définie en $0$, l'imparité donne $\Phi_{X}(0) = -\Phi_{X}(0)$, donc
$\widetilde \widetilde$
$\Phi_{X}(0) = 0$; d'a $\widetilde{p}$ rès la question 3.3, cela signifie $\mathbb{E}(X) = 0$, c'est-à-dire
$\widetilde$
$\sum_{i=1}^{k}p_{i}x_{i} = 0.$

Or tous les termes $p_{i}x_{i}$ sont positifs ou nuls ( $p_{i} > 0$ et $x_{i} \geqslant 0$ car $X$ est à valeurs dans $\mathbb{R}_{+}$) : une
somme finie de réels positifs est nulle si et seulement si chacun est nul. Donc $p_{i}x_{i} = 0$ pour tout $i$,
puis $x_{i} = 0$ pour tout $i$ puisque $p_{i} > 0$. Les $x_{i}$ seraient alors tous égaux, ce qui contredit $x_{1} < x_{2}$
(possible car $k \geqslant 2$). Contradiction.

Pour $k \geqslant 2, \Phi_{X}$ n'est jamais impaire.
$\widetilde$
$\square$

Second argument, indépendant. Si $\Phi_{X}$ était impaire, ses limites en $\pm\infty$ seraient opposées, donc,
par la question 3.5, $x_{1} = -x_{k}$. Or $0 \leqslant\widetilde{x}_{1} < x_{k}$ entraîne $x_{k} > 0$, donc $-x_{k} < 0 \leqslant x_{1}$ : contradiction.

**Remarque.** L'hypothèse $k \geqslant 2$ est essentielle : pour $k = 1$ et $x_{1} = 0$ (variable certaine nulle), la
question 2.1 donne $\Phi_{X} \equiv 0$, qui est bel et bien impaire. C'est le seul cas, et il est exclu ici.

**Commentaire du correcteur.** L'énoncé demande de « justifier soigneusement » : répondre «
non, car la courbe est croissante entre $x_{1}$ et $x_{k}$ » n'est pas une preuve. Le raisonnement en deux temps
— imparité $\Rightarrow$ valeur nulle en $0 \Rightarrow$ espérance nulle $\Rightarrow$ variable nulle — utilise de façon décisive que $X$
est à valeurs positives : sans cette hypothèse, une variable centrée non nulle existerait et l'argument
tomberait (l'imparité resterait néanmoins fausse en général, mais pour d'autres raisons).

**Question 4**

**Rédaction.** Soit $t \in \mathbb{R}^{\ast}$. La variable aléatoire $e^{tX}$ est l'image de $X$ par la fonction continue
$x \mapsto e^{tx}$ : c'est une variable aléatoire discrète finie, donc d'espérance finie. La formule de transfert
donne $k$
$\mathbb{E}\bigl(e^{tX}\bigr) = \sum_{i=1}^{tx}e i \mathbb{P}(X = x_{i}) = \sum_{i=1}^{k}p_{i} e^{x_{i}t} = G(t) > 0.$

Par définition de $\Phi_{X}$ :

$\forall t \in \mathbb{R}^{\ast}, \Phi_{X}(t) = \frac{1}{t} ln\mathbb{E}\bigl(e^{tX}\bigr),$ c'est-à-dire $\mathbb{E}\bigl(e^{tX}\bigr) = e^{t\Phi_{X}(t)}.$

$\square$

**Commentaire du correcteur.** La question est courte mais demande de nommer la formule de
transfert et de constater que $\mathbb{E}(e^{tX}) > 0$, sans quoi le logarithme n'aurait pas de sens. C'est cette
écriture qui donne son nom à l'objet : $\Phi_{X}$ est le logarithme de la fonction génératrice des moments,
normalisé par $t$.

**Question 5**

**Stratégie.** On passe par la question 4 : la relation cherchée est une relation entre logarithmes
d'espérances, et l'indépendance transforme l'espérance d'un produit en produit d'espérances — donc
le logarithme en somme.
**Rédaction.** $X$ et $Y$ étant discrètes finies à valeurs dans $\mathbb{R}_{+}$, la variable $X+Y$ est encore discrète
finie à valeurs dans $\mathbb{R}_{+}$ (son ensemble de valeurs est inclus dans $\{x_{i}+y_{j}\}$, fini, et contenu dans $\mathbb{R}_{+}$) :
$\Phi_{X+Y}$ est donc bien définie sur $\mathbb{R}^{\ast}$ et la question 4 lui est applicable.
Soit $t \in \mathbb{R}^{\ast}$. Comme $X$ et $Y$ sont indépendantes, les variables $e^{tX} = f(X)$ et $e^{tY} = g(Y )$ le sont
aussi (fonctions de variables indépendantes, avec $f = g : x \mapsto e^{tx}$). Elles sont finies, donc d'espérance
finie; le théorème sur l'espérance du produit de deux variables indépendantes de $L^{1}$ donne

$\mathbb{E}\bigl(e^{t(X+Y )}\bigr) = \mathbb{E}\bigl(e^{tX}e^{tY} \bigr) = \mathbb{E}\bigl(e^{tX}\bigr)\mathbb{E}\bigl(e^{tY} \bigr).$

Ces trois espérances étant strictement positives, on peut prendre le logarithme :

$t\Phi_{X+Y} (t) = ln\mathbb{E}\bigl(e^{t(X+Y )}\bigr) = ln\mathbb{E}\bigl(e^{tX}\bigr) + ln\mathbb{E}\bigl(e^{tY} \bigr) = t\Phi_{X}(t) + t\Phi_{Y} (t),$

puis, en divisant par $t /= 0$ :

$\forall t \in \mathbb{R}^{\ast}, \Phi_{X+Y} (t) = \Phi_{X}(t) + \Phi_{Y} (t).$

$\square$

Contrôle. En prolongeant en $0$ (question 3.2), on retrouve deux identités connues : $\Phi_{X+Y} (0) =$
$\mathbb{E}(X + Y ) = \mathbb{E}(X) + \mathbb{E}(Y )$ par linéarité de l'espérance, et $\Phi_{X+Y}^{\prime} (0) = \frac{V (X+Y )}{2} = \frac{V_{(X)+V}\widetilde_{(Y )}}{2}$, ce qui
est exactement l'additivité de la variance pour des variabl $\widetilde{es}$ indépendantes.

**Commentaire du correcteur.** Deux justifications sont attendues et souvent omises : $e^{tX}$ et $e^{tY}$
sont indépendantes (« si $X \perp Y$ alors $f(X) \perp g(Y )$ »), et $\mathbb{E}(UV ) = \mathbb{E}(U)\mathbb{E}(V )$ n'est vrai que sous
cette indépendance — c'est la seule étape où l'hypothèse sert. Écrire directement $\Phi_{X+Y} = \Phi_{X} +\Phi_{Y}$
« par additivité du logarithme » sans passer par l'espérance du produit revient à supposer le résultat.

**FIN**
