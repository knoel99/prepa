# Corrigé — Épreuve de Mathématiques B

Banque PT, session 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document est donc une copie IA, rédigée à partir du seul sujet et des programmes
officiels de la filière (PTSI et PT) — pas un corrigé du jury. Le troisième bloc de chaque question,
intitulé « Commentaire du correcteur », signale les points de vigilance et les erreurs classiques que
la question appelle intrinsèquement, sans attribuer aucune remarque à un rapport de jury.

**Thème et fil directeur.** Le sujet comporte deux exercices indépendants d'algèbre et de géométrie.
Le premier exercice construit, dans l'espace $\mathbb{R}_{3}[X]$ des polynômes de degré au plus $3$, un hyperplan
$H$ défini par une relation entre $P(0)$ et $P^{(3)}(0)$, le munit d'un produit scalaire inhabituel (fondé sur
les dérivées successives en $0$), puis étudie un endomorphisme $f$ de $H$ dont la matrice, dans une base
orthonormée bien choisie, se révèle être celle d'une rotation vectorielle — objet introduit en parallèle
dans $\mathbb{R}^{3}$ à partir d'un axe et d'un angle donnés. Le second exercice part de la définition unifiée
d'une conique par foyer, directrice et excentricité, l'exploite en variable complexe pour reconnaître
une hyperbole cachée dans une équation faisant intervenir un module, puis change de repère par
rotation pour en obtenir l'équation réduite et le tracé; sa dernière partie, indépendante, étudie une
quadrique de $\mathbb{R}^{3}$ et une surface de révolution qui lui est associée.

**Carte stratégique.** Le sujet n'ayant pas de rapport de jury associé, cette carte s'appuie uniquement
sur la structure de l'énoncé.
— Premier exercice : les parties A et B sont strictement cumulatives (B utilise la base de $H$ obtenue
en A, puis construit une base orthonormée qui sert dans tout le reste). La partie C (rotation de
$\mathbb{R}^{3}$) est indépendante des parties A et B jusqu'à la question 12; la partie D recombine les deux
fils (matrice de $f$ dans la base orthonormée de B, puis réduction dans une nouvelle base). Un
résultat remarquable, signalé en cours de corrigé : la matrice de $f$ obtenue en question 13 coïncide
numériquement avec la matrice $R$ de la question 11 — coïncidence liée aux choix de signe faits
dans les bases orthonormées des questions 8 et 10, qui ne sont pas les seules compatibles avec
l'énoncé.
— Second exercice : les parties A, B et C forment une progression obligée (chaque question réutilise
la précédente); seule la partie D est indépendante des trois autres. La question 9(a) impose un
tracé sur papier millimétré : les éléments caractéristiques calculés en 8(c) doivent impérativement
être exacts avant de tracer, sous peine de propager une erreur graphique.
— Le sujet ne comporte aucune mention d'un barème par question ni de questions signalées comme
plus difficiles : aucun « ordre de traitement conseillé » ne peut donc être tiré de l'énoncé lui-même,
seulement de la structure logique rappelée ci-dessus.
## Premier exercice

façoOnnuntriqauvaeil $P$ le $=$ da $a$ n $+$ s $b\mathbb{R}X_{3}[+Xc]$, $Xm_{2}$ u $+$ n $d$ i $X$ d $e_{3}$ asvaebca $($ s $a$ e$,b$ c$,$ a $c$ n$,$ o $d$ n$)$ iq $\in$ u $\mathbb{R}e_{4}($, $1$ e$,$ t $X$ a$,$ l $X$ o $r^{2}$ s$,PX(^{3}0\right)$ : $=$ to $a$ u,t $PP_{\prime}(0\in) =\mathbb{R}_{3}[X]$ s'é$)$ cr $=$ it $2$ d $c$ e,
$(_{3)} (_{3)} \frac{b, P^{\prime\prime}(0}{a = d}$
$P (0) = 6d$. L'ensemble $H$ est défini par $6P(0) = P (0)$, soit $6a = 6d$, c'est-à-dire : c'est
la seule contrainte sur les coefficients.

Partie A

**Question 1**

**Stratégie.** $H$ est le noyau d'une forme linéaire sur $\mathbb{R}_{3}[X]$; on en tire à la fois la structure
d'espace vectoriel et la dimension par le théorème du rang, puis on exhibe une base explicite pour
être totalement convaincant.
fi $P$ xé $\mapsto$) **R**, **é** d $P$ **d** $o^{(}$ n $a^{3)}$ c **c** $($ **t** $0\varphi$ **i**$)$ **o**, **n** soc**.** noSmtobliitinn $\varphi$ éa $a^{0}$ iis$:$ roe $\mathbb{R}$ n $s^{3}$ l( $[$ i $X$ énvé$]$ aal $\rightarrow$ iurae $\mathbb{R}$ tdio,en $P$ ced $\mapsto$ s'udn $6$ ee $P$ uxf $($ o $0$ ar$)$ pm$-$ pel $P$ ic $l^{(}$ i $a^{3}n^{)}$ té $($ ioa $0$ ni$)$ r.se,L—e'astplplailnidcéaaétririiovena. tP $P$ ioanr $\mapsto$ dité $P$ éfir $($ né $0$ iet$)$ i—oetn,le' $H$ anpup $=$ nlic $k$ pa $e$ ot $r$ ii $\varphi$ onnt

$0 0$
est donc un sous-espace vectoriel de $\mathbb{R}_{3}[X]$, donc lui-même un $\mathbb{R}$-espace vectoriel.

D'après ce qui précède, $P = a + bX + cX^{2} + dX^{3} \in H \Leftarrow\Rightarrow a = d$, donc

$P \in H \Leftarrow\Rightarrow P = a(1 + X^{3}) + bX + cX^{2}, (a,b,c) \in \mathbb{R}^{3}.$

La famille $(1 + X^{3}, X, X^{2})$ engendre donc $H$. Elle est libre : si $a(1 + X^{3}) + bX + cX^{2} = 0$, l'identification des coefficients (terme constant, $X$, $X^{2}$, $X^{3}$) donne $a = 0$, $b = 0$, $c = 0$, $a = 0$ — donc
$a = b = c = 0$. C'est donc une base de $H$ :

$H = Vect(1 + X^{3}, X, X^{2}), dimH = 3.$

On retrouve la dimension par le théorème du rang : $\varphi_{0} /= 0$ (car $\varphi_{0}(1) = 6 /= 0$), donc $\varphi_{0}$ est
surjective sur $\mathbb{R}$, de rang $1$, et $dimH = dim\mathbb{R}_{3}[X] - 1 = 4 - 1 = 3$.

**Commentaire du correcteur.** Le seul piège ici est de croire, à tort, que $H$ impose une
contrainte sur $b$ ou $c$ : la définition ne porte que sur $P(0)$ et $P^{(3)}(0)$, donc uniquement sur $a$ et
$d$. Une rédaction qui se contente de « on vérifie que $H$ est stable par combinaison linéaire » sans
expliciter que $H$ est un noyau de forme linéaire perd la justification la plus rapide de la structure
d'espace vectoriel; il est en revanche indispensable d'exhiber une base et pas seulement une famille
génératrice, la question le demandant explicitement.

**Question 2**

**Stratégie.** $h(P) = P^{\prime}(0)$ est l'évaluation en $0$ de la dérivée : composée de deux applications
linéaires (dérivation, puis évaluation en un point), donc linéaire. Il reste à identifier précisément
l'espace d'arrivée.
**Rédaction.** Pour $P,Q \in H$ et $\lambda \in \mathbb{R}$ : $(\lambda P + Q)^{\prime} = \lambda P^{\prime} + Q^{\prime}$ (linéarité de la dérivation), donc
$(\lambda P + Q)^{\prime}(0) = \lambda P^{\prime}(0) + Q^{\prime}(0)$, c'est-à-dire $h(\lambda P + Q) = \lambda h(P) + h(Q)$. L'application $h$ est donc
linéaire.
Pour tout $P \in H$, $P^{\prime}(0)$ est un réel — l'évaluation d'un polynôme dérivé en un point est un
nombre, non un polynôme. Ainsi $h$ prend ses valeurs dans $\mathbb{R}$ :

$h : H -\rightarrow \mathbb{R}, h \in H^{\ast} ($ forme linéaire sur $H).$

De plus $h$ est non nulle : pour $P = X \in H$, $h(X) = 1 /= 0$, donc $h$ est surjective sur $\mathbb{R}$ (une forme
linéaire non nulle sur un espace réel a pour image $\mathbb{R}$ tout entier).

**Commentaire du correcteur.** Le réflexe fautif consiste à répondre « $h$ prend ses valeurs dans
$\mathbb{R}_{3}[X]$ » en confondant $h(P) = P^{\prime}(0)$, un nombre, avec la fonction dérivée $P^{\prime}$, un polynôme de $\mathbb{R}_{2}[X]$.
La précision demandée par l'énoncé est justement de ne pas s'arrêter à « $h$ est à valeurs réelles »
sans le dire explicitement : $h$ est un élément du dual $H^{\ast}$.

**Question 3**

**Stratégie.** La linéarité de $f$ est admise; il reste à montrer $f(H) \subset H$. On calcule $f(P)$ pour
$P = a(1 + X^{3}) + bX + cX^{2} \in H$ générique, en utilisant $P(0) = a$, $P^{\prime}(0) = b$, $P^{\prime\prime}(0) = 2c$, et on
vérifie que le résultat vérifie la contrainte définissant $H$ (terme constant = coefficient de $X^{3}$).
**Rédaction.** Soit $P = a(1 + X^{3}) + bX + cX^{2} \in H$ ( $a,b,c \in \mathbb{R}$). Alors $P(0) = a$, $P^{\prime}(0) = b$,
$P^{\prime\prime}(0) = 2c$, et

$f(P) = (X + X^{2})a - \frac{1}{2}\bigl(X^{3} + X^{2} - X + 1\bigr)b - \frac{1}{4}\bigl(X^{3} - X^{2} + X + 1\bigr)(2c).$

En développant et en regroupant par degré :

$f(P) = -\frac{b+c}{2} + \Bigl(a + \frac{b-c}{2}\Bigr)X + \Bigl(a - \frac{b-c}{2}\Bigr)X^{2} - \frac{b+c}{2}X^{3}.$

Le terme constant et le coefficient de $X^{3}$ sont tous deux égaux à $-\frac{b+c}{2}$ : la relation « terme constant
= coefficient de $X^{3}$ » caractérisant $H$ est automatiquement vérifiée, quels que soient $a,b,c$. Donc
$f(P) \in H$ pour tout $P \in H$. Comme $f$ est linéaire (admis) et $H$-stable, $f$ est un endomorphisme de
$H$. $\square$

**Commentaire du correcteur.** L'énoncé sépare volontairement « $f$ est linéaire » (admis) de « $f$
est un endomorphisme de $H$ » (à démontrer) : la seule chose à établir est la stabilité $f(H) \subset H$, pas
la linéarité. Une rédaction qui redémontre la linéarité répond à côté; une rédaction qui se contente
de vérifier la stabilité sur un exemple particulier (au lieu du triplet générique $(a,b,c)$) ne prouve rien
pour tout $H$.

Partie B

**Question 4**

**Stratégie.** Question de cours : rappeler les quatre propriétés qui définissent un produit scalaire.
**Rédaction.** Un produit scalaire sur $\mathbb{R}_{3}[X]$ est une application $\varphi : \mathbb{R}_{3}[X]\times\mathbb{R}_{3}[X] \rightarrow \mathbb{R}$ telle que :

1. $\varphi$ est bilinéaire : linéaire par rapport à chacune des deux variables, l'autre étant fixée;
2. $\varphi$ est symétrique : $\varphi(P,Q) = \varphi(Q,P)$ pour tous $P,Q$;
3. $\varphi$ est positive : $\varphi(P,P) \geqslant 0$ pour tout $P$ ;
4. $\varphi$ est définie : $\varphi(P,P) = 0 =\Rightarrow P = 0$.

**Commentaire du correcteur.** Le piège classique est d'omettre le caractère défini (propriété
4), en ne retenant que « bilinéaire symétrique positive » (ce qui ne définit qu'une forme quadratique
positive, éventuellement dégénérée) : c'est précisément le caractère défini qui distingue un produit
scalaire d'une simple forme bilinéaire symétrique positive et qui permettra, plus loin, de justifier
qu'une famille de vecteurs de norme non nulle est libre.

**Question 5**

**Stratégie.** On dispose de la linéarité par rapport à la première variable et de la symétrie; il faut
en déduire la linéarité par rapport à la seconde, sans admettre le résultat.
**Rédaction.** Soit $\varphi$ linéaire par rapport à sa première variable et symétrique. Soient $Q \in \mathbb{R}_{3}[X]$,
$P_{1},P_{2} \in \mathbb{R}_{3}[X]$, $\lambda \in \mathbb{R}$. Par symétrie,

$\varphi(Q,\lambda P_{1} + P_{2}) = \varphi(\lambda P_{1} + P_{2}, Q).$

Par linéarité de $\varphi$ par rapport à la première variable,

$\varphi(\lambda P_{1} + P_{2}, Q) = \lambda\varphi(P_{1},Q) + \varphi(P_{2},Q).$

Par symétrie à nouveau, $\varphi(P_{1},Q) = \varphi(Q,P_{1})$ et $\varphi(P_{2},Q) = \varphi(Q,P_{2})$, donc

$\varphi(Q,\lambda P_{1} + P_{2}) = \lambda\varphi(Q,P_{1}) + \varphi(Q,P_{2}).$

Ceci est exactement la linéarité de $\varphi$ par rapport à sa seconde variable, pour tout $Q$ fixé. Combinée
à la linéarité par rapport à la première variable (hypothèse), $\varphi$ est donc bilinéaire. $\square$

**Commentaire du correcteur.** L'énoncé demande une démonstration « soigneuse » : le piège
est de considérer l'implication comme évidente et de l'énoncer sans la dérouler — alors qu'elle tient
en trois lignes une fois qu'on a compris qu'il faut appliquer la symétrie deux fois (avant et après
avoir utilisé la linéarité en première variable), et non une seule.

**Question 6**

**Stratégie.** Deux démonstrations réellement distinctes sont demandées : l'une par identification
directe des coefficients, l'autre par un argument de multiplicité de racine — plus conceptuelle — qui
repose sur le degré de $P$.

**Rédaction.**
Méthode 1 (identification des coefficients). Écrivons $P = a + bX + cX^{2} + dX^{3}$. Alors $P(0) = a$,
$P^{\prime}(0) = b$, $P^{\prime\prime}(0) = 2c$, $P^{(3)}(0) = 6d$. Si ces quatre quantités sont nulles, alors $a = 0$, $b = 0$,
$2c = 0 \Rightarrow c = 0$, $6d = 0 \Rightarrow d = 0$. Donc $P = 0$.

Méthode 2 (multiplicité de racine). Rappelons que $0$ est racine de $P$ de multiplicité au moins $4$
si et seulement si $P(0) = P^{\prime}(0) = P^{\prime\prime}(0) = P^{(3)}(0) = 0$ (caractérisation de l'ordre d'annulation par
les dérivées successives). Si ces quatre égalités sont vérifiées, $X^{4}$ divise $P$. Or $deg P \leqslant 3 < 4$ : le
seul multiple de $X^{4}$ de degré $\leqslant 3$ est le polynôme nul (un polynôme non nul multiple de $X^{4}$ a degré
$\geqslant 4$). Donc $P = 0$. $\square$

**Commentaire du correcteur.** La méthode 1 est la plus rapide mais la plus mécanique; la
méthode 2 est plus riche car elle isole la vraie raison structurelle du résultat (un polynôme de degré
$\leqslant 3$ ne peut avoir une racine de multiplicité $4$ sans être nul) et se généraliserait immédiatement à
$\mathbb{R}_{n}[X]$ et un ordre $n + 1$. Le piège est de présenter deux fois la même démonstration reformulée : il
faut que les deux arguments soient de nature véritablement différente, comme ci-dessus.

**Question 7**

**Stratégie.** On vérifie d'abord que $X,X^{2} \in H$ (cas particulier $a = d = 0$ de la Question 1),
puis on calcule $\varphi(X,X)$, $\varphi(X^{2},X^{2})$ et $\varphi(X,X^{2})$ à partir de la définition de $\varphi$, terme à terme selon
$k = 0,...,3$.
**Rédaction.** Pour $P = X$ : $(P(0),P^{\prime}(0),P^{\prime\prime}(0),P^{(3)}(0)) = (0,1,0,0)$. Pour $P = X^{2}$ : $(0,0,2,0)$.
Les deux vérifient $a = d = 0$, donc $X,X^{2} \in H$.

$\varphi(X,X) = \frac{0^{2}}{(0!)^{2}} + \frac{1^{2}}{(1!)^{2}} + \frac{0^{2}}{(2!)^{2}} + \frac{0^{2}}{(3!)^{2}} = 1, \varphi(X^{2},X^{2}) = 0 + 0 + \frac{2^{2}}{(2!)^{2}} + 0 = \frac{4}{4} = 1.$

$\varphi(X,X^{2}) = 0 \cdot 0 + 1 \cdot 0 + 0 \cdot 2 + 0 \cdot 0 = 0.$
$\{\}\{\} \{\}\{\} \{\}\{\} \{\}\{\}$
$\frac{k=0 k=1 k=2 k=3}{X,X^{2} \in H, \Vert X\Vert = \Vert X^{2}\Vert = 1, \varphi(X,X^{2}) = 0.}$

$X$ et $X^{2}$ sont donc deux vecteurs orthogonaux et unitaires de $H$. $\square$

**Commentaire du correcteur.** Le piège arithmétique est de diviser par $k!$ au lieu de $(k!)^{2}$, ce
qui fausserait tous les calculs de norme sans les rendre absurdes pour autant (donc sans alerter).
Il faut aussi penser à vérifier l'appartenance à $H$ avant de parler d'orthogonalité dans $H$, ce que
l'énoncé souligne en écrivant « deux vecteurs [...] de $H$ ».

**Question 8**

**Stratégie.** $H$ est de dimension $3$ et contient déjà les deux vecteurs orthonormés $X$, $X^{2}$ (Q7) :
il suffit de trouver un troisième vecteur de $H$, orthogonal aux deux premiers et de norme $1$, degré
décroissant imposant qu'il ait le degré le plus élevé, donc $3$. Le seul candidat naturel est $1 + X^{3}$
(troisième générateur de $H$ trouvé en Q1); on vérifie qu'il est déjà orthogonal à $X$ et $X^{2}$, il ne reste
qu'à le normer.
**Rédaction.** Pour $P = 1 + X^{3}$ : $(P(0),P^{\prime}(0),P^{\prime\prime}(0),P^{(3)}(0)) = (1,0,0,6)$. Comme $\varphi$ somme des
produits terme à terme des dérivées successives en $0$, et que $X$ n'a de terme non nul qu'à l'ordre
$k = 1$ tandis que $1 + X^{3}$ n'en a qu'aux ordres $k = 0$ et $k = 3$ :

$\varphi(1 + X^{3},X) = 1 \cdot 0 + 0 \cdot 1 + 0 \cdot 0 + 6 \cdot 0 = 0, \varphi(1 + X^{3},X^{2}) = 1 \cdot 0 + 0 \cdot 0 + 0 \cdot 2 + 6 \cdot 0 = 0.$

$1 + X^{3}$ est donc déjà orthogonal à $X$ et $X^{2}$. Sa norme :

$3 3 3 \sqrt{2}$
$\varphi(1 + X ,1 + X ) = \frac{1^{2}}{1} + 0 + 0 + \frac{6^{2}}{36} = 1 + 1 = 2, \Vert1 + X \Vert = .$

La famille $\bigl(^{1+}\surd\frac{X}{2}^{3}, X^{2}, X\bigr)$ est donc une famille orthonormée de $3$ vecteurs de $H$ (espace de dimension

$3$) : c'est une base orthonormée de $H$, classée par degré décroissant ( $3,2,1$) :

$\mathcal{B} = \Bigl(e_{1} = 1^{+}\surd\frac{X}{2}^{3}, e_{2} = X^{2}, e_{3} = X \Bigr).$

**Commentaire du correcteur.** Le piège est de se lancer dans un procédé de Gram-Schmidt
complet sur $(1 + X^{3},X,X^{2})$ sans remarquer d'abord que le produit scalaire $\varphi$, défini terme à terme
selon l'ordre de dérivation $k$, annule automatiquement le produit scalaire de deux polynômes dont
les termes non nuls (au sens des dérivées en $0$) portent sur des ordres $k$ disjoints — ici $\{0,3\}$ contre
$\{1\}$ et $\{2\}$ : l'orthogonalité est immédiate, seule la normalisation demande un calcul.

**Question 9**

**Stratégie.** (a) Le projeté orthogonal de $1$ sur $H$ s'obtient en sommant, sur la base orthonormée
$\mathcal{B}$ de la question précédente, les produits $\varphi(1,e_{i})e_{i}$. (b) Comme $dimH = 3$ et $dim\mathbb{R}_{3}[X] = 4$, $H^{\perp}$
est une droite; le vecteur $1 - p_{H}(1)$, orthogonal à $H$ par caractérisation du projeté orthogonal, en
fournit une base dès qu'il est non nul.

**Rédaction.**
(a) Pour $P = 1$ : $(P(0),P^{\prime}(0),P^{\prime\prime}(0),P^{(3)}(0)) = (1,0,0,0)$.

$\varphi(1,e_{1}) = \varphi\Bigl(1,^{1+}\sqrt{2}\frac{X}{2}^{3}\Bigr) = 1\frac{\surd}{1}\cdot \frac{1}{2} + 0 + 0 + 0 = \surd1 ,$

$\varphi(1,e_{2}) = \varphi(1,X^{2}) = 1 \cdot 0 + 0 = 0,$

$\varphi(1,e_{3}) = \varphi(1,X) = 1 \cdot 0 + 0 = 0.$

Le projeté orthogonal de $1$ sur $H$ vaut donc

$1 1 + 3$
$p_{H}(1) = \varphi(1,e_{1})e_{1} + \varphi(1,e_{2})e_{2} + \varphi(1,e_{3})e_{3} = \sqrt{2} \cdot \surd_{\frac{X}{2}} = \frac{1 + X^{3}}{2}.$

$p_{H}(1) = \frac{1 + X^{3}}{2}.$

(b) Par caractérisation du projeté orthogonal, $1 - p_{H}(1) \in H^{\perp}$. Ici

$1 - p_{H}(1) = 1 - \frac{1 + X^{3}}{2} = \frac{1 - X^{3}}{2}.$

Comme $dim\mathbb{R}_{3}[X] = 4$ et $dimH = 3$ (et que $\mathbb{R}_{3}[X] = H \oplus H^{\perp}$ pour le produit scalaire $\varphi$),
$dimH^{\perp} = 1$. Le vecteur $\frac{1-X^{3}}{2}$ (ou, plus simplement, $1 - X^{3}$) est non nul et appartient à $H^{\perp}$ : il en
constitue donc, à lui seul, une base.

$H^{\perp} = Vect(1 - X^{3}).$

V $k$ éqruifi'ecnatQio8n),deirte $\varphi$ ct $($ e $1$:$-\varphi X(1_{3}-,1X+^{3},XX_{3}\right)==01$, $\cdot\varphi1(+1-0X+^{3}0,X+^{2}()-=6)0\cdot 6$ (m$/3$ ê $6$ m $=$ es $1$ r$-$ ais $1$ on $=$ s $0$ d.e disjonction des ordre $\square$ s

**Commentaire du correcteur.** Le piège en (b) est de chercher $H^{\perp}$ à l'intérieur de $H$ (ce qui
donnerait $\{0\}$) au lieu de le chercher dans $\mathbb{R}_{3}[X]$ tout entier, comme l'exige la donnée de $\varphi$ sur $\mathbb{R}_{3}[X]$
et non sur $H$ seul; c'est bien pour cela que la question 9 précède la question 9(b) par le calcul d'un
projeté d'un vecteur hors de $H$, à savoir la constante $1$.

Partie C

On munit $\mathbb{R}^{3}$ de sa structure euclidienne usuelle orientée et de la base canonique $(\vec i,\vec j,\vec k)$. On
considère la rotation $r$ d'axe $\Delta$ dirigé et orienté par $\vec{u} = \vec j -\vec k$ et d'angle $\theta = -\frac{\pi}{2}$.

**Question 10**

**Stratégie.** On norme $\vec{u}$ pour obtenir $\vec{u}^{\prime}$ colinéaire et de même sens que $\vec{u}$, on complète en une
base orthonormée directe par un vecteur $\vec{v}^{\prime}$ orthogonal à $\vec{u}$ (le plus simple possible), puis $\vec{w}^{\prime} = \vec{u}^{\prime}\wedge\vec{v}^{\prime}$
assure le caractère direct. La matrice $R^{\prime}$ dans une telle base « adaptée » à l'axe est le résultat de
cours sur les rotations vectorielles en dimension 3.
$\sqrt{2}$
**Rédaction.** $\Vert\vec{u}\Vert = \Vert\vec j -\vec k\Vert =$ , donc

$\vec{u}^{\prime} = \sqrt{2}\vec{u} = \sqrt{2}1 (\vec j -\vec k).$

Le vecteur $\vec i$ est orthogonal à $\vec{u}$ (car $\vec i \cdot \vec j = \vec i \cdot \vec k = 0$) et unitaire : on choisit $\vec{v}^{\prime} = \vec i$. Pour que
$(\vec{u}^{\prime},\vec{v}^{\prime},\vec{w}^{\prime})$ soit directe, on pose $\vec{w}^{\prime} = \vec{u}^{\prime} \wedge \vec{v}^{\prime}$ :

$\vec{w}^{\prime} = \sqrt{2}\frac{1}{2}(\vec j -\vec k) \wedge\vec i = \sqrt{2}\frac{1}{2}\bigl(\vec j \wedge\vec i -\vec k \wedge\vec i\bigr) = \surd1 (-\vec k -\vec j) = -\surd1 (\vec j +\vec k).$

On vérifie $\Vert\vec{w}^{\prime}\Vert = 1$ et $\vec{w}^{\prime} \cdot \vec{u}^{\prime} = \vec{w}^{\prime} \cdot\vec{v}^{\prime} = 0$ : la base $\mathcal{B}^{\prime} = (\vec{u}^{\prime},\vec{v}^{\prime},\vec{w}^{\prime})$ est bien orthonormée, directe
par construction ( $\vec{w}^{\prime} = \vec{u}^{\prime} \wedge \vec{v}^{\prime}$).

D'après le cours sur les rotations vectorielles d'axe orienté et d'angle donnés, dans une base
orthonormée directe $(\vec{u}^{\prime},\vec{v}^{\prime},\vec{w}^{\prime})$ dont le premier vecteur dirige et oriente l'axe, la matrice de $r$ est

$R^{\prime} = \left(\left(100 csoin0s\theta\theta -cos0isn\theta\theta\right)\right).$

Avec $\theta = -\frac{\pi}{2}$ : $cos\theta = 0$, $sin\theta = -1$, donc

$R^{\prime} = \left(\left(100 -001 010\right)\right).$

$\vec{w}^{\prime}$

$\frac{\vec v^{\prime}}{\prime, sortant du plan)} \vec{v}^{\prime}$

**axe** $\Delta$ **(dirigé par** $\vec{u}$
$\theta = -\frac{\pi}{2}$
$r(\vec{v}^{\prime}) = -\vec{w}^{\prime}$

**Figure 1** – Action de $r$ dans le plan $(\vec{v}^{\prime},\vec{w}^{\prime})$ orthogonal à l'axe $\Delta$ : rotation d'angle $\theta = -\pi/2$,
donc $r(\vec{v}^{\prime}) = cos\theta\vec{v}^{\prime} + sin\theta \vec{w}^{\prime} = -\vec{w}^{\prime}$.

**Commentaire du correcteur.** Le choix de $\vec{v}^{\prime}$ n'est pas unique : n'importe quel vecteur unitaire
orthogonal à $\vec{u}$ convient, et un autre choix (par exemple $-\vec i$, ou une combinaison de $\vec j + \vec k$ normée)
donnerait une matrice $R^{\prime}$ identique à cette forme près, mais des vecteurs $\vec{v}^{\prime},\vec{w}^{\prime}$ différents. Le piège
est d'oublier de vérifier le caractère direct de la base obtenue (ne pas se contenter d'une famille
orthonormée quelconque) : c'est cette condition qui fixe le signe de $sin\theta$ dans la matrice $R^{\prime}$ rappelée
ci-dessus.

**Question 11**

**Stratégie.** On calcule $R$ (matrice de $r$ dans la base canonique) par la formule de Rodrigues, en
fonction du vecteur unitaire $\vec{u}^{\prime}$ dirigeant l'axe et de l'angle $\theta$ ; on vérifie le résultat par un contrôle
indépendant ( $R\vec{u}^{\prime} = \vec{u}^{\prime}$, axe fixe).

**Rédaction.** La formule de Rodrigues donne, pour une rotation d'angle $\theta$ autour de l'axe unitaire
$\vec{n} = (n_{1},n_{2},n_{3})$ :

$R = cos\theta I_{3} + sin\theta [\vec{n}]_{\times} + (1 - cos\theta)\vec{n}\vec{n}^{\top}, [\vec{n}]_{\times} = \left(\left(-n0n_{3} -n0n^{3} -n0n_{1}^{2}\right)\right).$

$2 1$

Ici $\vec{n} = \vec{u}^{\prime} = (0, \surd\frac{1}{2},-\surd\frac{1}{2})$, $cos\theta = 0$, $sin\theta = -1$, $1 - cos\theta = 1$. Donc $R = -[\vec{n}]_{\times} + \vec{n}\vec{n}^{\top}$, avec

$\left( 0_{\surd} \surd\frac{1}{2} \surd\frac{1}{2}\right) \top \left(0 0 0 \right)$
$[\vec{n}]_{\times} = \left(-_{\surd}\frac{1}{2} 0 0 \right), \vec{n}\vec{n} = \left(00 -\frac{1}{2}_{\frac{1}{2}} -_{\frac{1}{2}}\frac{1}{2}\right).$
$- \frac{1}{2} 0 0$

En sommant : $\left( \sqrt{2} \sqrt{2}\right)$
$- 2 - 2$
$\frac{0}{2}$
$R = \left(\frac{\surd}{\surd}_{\frac{2}{2}} \frac{1}{2} -\frac{1}{2} \right).$

$-\frac{1}{2} \frac{1}{2}$
$\frac{2}{\prime \prime} \sqrt{2} \sqrt{2}$
Vérification. L'axe doit être fixe : $R\vec{u}$ doit valoir $\vec{u}$ . Calcul direct : première ligne, $- 2 \cdot \frac{1}{2} - \frac{\surd}{2} \cdot$

$(-\surd\frac{1}{2}) = -\frac{1}{2} + \frac{1}{2} = 0$; deuxième ligne, $\frac{1}{2} \cdot \surd\frac{1}{2} - \frac{1}{2} \cdot(-\surd\frac{1}{2}) = \surd\frac{1}{2}$ ; troisième ligne, $-\frac{1}{2} \cdot \surd\frac{1}{2} + \frac{1}{2} \cdot(-\surd\frac{1}{2}) =$
$-\surd\frac{1}{2}$. On retrouve bien $\vec{u}^{\prime} = (0, \surd\frac{1}{2},-\surd\frac{1}{2})$. $\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de calcul est un défaut
de signe dans $[\vec{n}]_{\times}$ (mauvais ordre des indices) ou l'oubli du facteur $(1 - cos\theta)$ devant $\vec{n}\vec{n}^{\top}$ quand
$cos\theta /= 1$. Une méthode alternative, tout aussi valable, consiste à calculer $R = P R^{\prime} P^{\top}$ où $P$ est
la matrice de passage de la base canonique à $\mathcal{B}^{\prime}$ (colonnes $\vec{u}^{\prime},\vec{v}^{\prime},\vec{w}^{\prime}$) : elle redonne exactement la
même matrice, ce qui constitue une bonne vérification croisée.

**Question 12**

**Stratégie.** $R$ étant orthogonale, $R^{\top} = R^{-1}$ est la matrice de $r^{-1}$. Pour les puissances, on
remarque que $r$ est d'ordre $4$ (rotation d'angle $-\pi/2$, et $4\theta = -2\pi \equiv 0 [2\pi]$), donc $r^{k} = r^{k mod 4}$ ; il
suffit de réduire $2025$ et $2026$ modulo $4$.
**Rédaction.** Comme $R$ est la matrice d'une rotation dans une base orthonormée, $R$ est orthogonale : $R^{\top}R = I_{3}$, donc $R^{\top} = R^{-1}$. Si $u$ désigne l'endomorphisme de matrice $M$ dans la base
canonique, l'endomorphisme de matrice $M^{-1}$ est $u^{-1}$ (car $Mat(u) \cdot Mat(u^{-1}) = Mat(u \circ u^{-1}) =$
$Mat(id) = I_{3}$). Donc $R^{\top}$ **est la matrice de** $r^{-1}$, c'est-à-dire de la rotation d'axe $\Delta$ (orienté par $\vec{u}$,
inchangé) et d'angle $-\theta = \frac{\pi}{2}$.

Puisque $4\theta = 4\times\bigl(- \frac{\pi}{2}\bigr) = -2\pi \equiv 0 [2\pi]$, on a $r^{4} = id$, donc $R^{4} = I_{3}$ et plus généralement $r^{k}$ ne

dépend que de $k mod 4$.

$2025 = 4 \times 506 + 1 =\Rightarrow 2025 \equiv 1 [4], 2026 = 4 \times 506 + 2 =\Rightarrow 2026 \equiv 2 [4].$

Donc $R^{2025} = R$ **est la matrice de** $r^{2025} = r$, la rotation d'axe $\Delta$ et d'angle $\theta = -\frac{\pi}{2}$ elle-même.

Pour $R^{2026}$ : $r^{2026} = r^{2}$, rotation d'angle $2\theta = -\pi \equiv \pi [2\pi]$ autour de $\Delta$. Deux descriptions
distinctes de ce même endomorphisme :
— c'est la **rotation d'angle** $\pi$ **(un demi-tour) d'axe** $\Delta$;
— c'est aussi la **symétrie orthogonale par rapport à la droite** $\Delta$ : en effet, une rotation d'angle
$\pi$ fixe les vecteurs de $\Delta$ et envoie tout vecteur orthogonal à $\Delta$ sur son opposé — exactement la
définition de la symétrie (le « retournement ») par rapport à la droite $\Delta$.

$R_{202}^{\top}\leftrightarrow_{5} r^{-1} ($ rotation d'angle $\pi/2,$ d'axe $\Delta),$

$R_{2026} = R 2\leftrightarrow r,$
$R \leftrightarrow r =$ demi-tour d'axe $\Delta =$ symétrie par rapport à la droite $\Delta.$

**Commentaire du correcteur.** L'erreur la plus probable est d'oublier de réduire l'exposant
modulo l'ordre de la rotation (ici $4$, et non $2$ ou $3$) : $2025$ et $2026$ sont de grands entiers, mais la
rotation étant d'ordre $4$, seul le reste dans la division euclidienne par $4$ compte. La double réponse
demandée pour $R^{2026}$ n'est pas un hasard : elle vérifie que l'élève sait qu'un demi-tour autour d'une
droite, en dimension 3, est à la fois une rotation et une symétrie orthogonale — deux vocabulaires
pour un seul et même endomorphisme.

Partie D

**Question 13**

**Stratégie.** On calcule $f(e_{1})$, $f(e_{2})$, $f(e_{3})$ directement par la formule de $f$ (plus sûr que de
repasser par les coordonnées $(a,b,c)$ de la question 3, pour éviter toute erreur de changement de
base), puis on exprime chaque image dans la base $\mathcal{B} = (e_{1},e_{2},e_{3})$.
$1+\surd 3 2$
**Rédaction.** Rappelons $e_{1} = \frac{X}{2}$ , $e_{2} = X$ , $e_{3} = X$.

Image de $e_{1}$. $e_{1}(0) = \surd\frac{1}{2}$, $e_{1}^{\prime}(0) = 0$, $e_{1}^{\prime\prime}(0) = 0$. Donc

$f(e_{1}) = (X + X^{2}) \cdot \surd\frac{1}{2} = \surd\frac{1}{2}X^{2} + \surd\frac{1}{2}X = \surd\frac{1}{2} e_{2} + \surd\frac{1}{2} e_{3}.$

Image de $e_{2} = X^{2}$. $e_{2}(0) = 0$, $e_{2}^{\prime}(0) = 0$, $e_{2}^{\prime\prime}(0) = 2$. Donc

$f(X^{2}) = -\frac{1}{4}(X^{3} - X^{2} + X + 1) \cdot 2 = -\frac{1}{2}(X^{3} - X^{2} + X + 1) = -\frac{1}{2} - \frac{1}{2}X + \frac{1}{2}X^{2} - \frac{1}{2}X^{3}.$

En regroup nt terme constant et $X^{3}$ (qui coïncident, $-\frac{1}{2}$ chacun) : $f(X^{2}) = -\frac{1}{2}(1 + X^{3}) - \frac{1}{2}X +$
$2 \frac{a}{2}$
$\frac{1}{2}X = -\frac{\surd}{2}e_{1} - \frac{1}{2}e_{3} + \frac{1}{2}e_{2}$.

Image de $e_{3} = X$. $e_{3}(0) = 0$, $e_{3}^{\prime}(0) = 1$, $e_{3}^{\prime\prime}(0) = 0$. Donc

$3 2 3 2 \sqrt{2}$
$f(X) = -\frac{1}{2}(X + X - X + 1) = -\frac{1}{2} - \frac{1}{2}X - \frac{1}{2}X + \frac{1}{2}X = - 2 e_{1} - \frac{1}{2}e_{2} + \frac{1}{2}e_{3}.$

D'où la matrice de $f$ dans la base $\mathcal{B} = (e_{1},e_{2},e_{3})$ (colonnes = images de $e_{1},e_{2},e_{3}$) :

$\left(_{\frac{0}{2}}^{\sqrt{2}}-^{\sqrt{2}} -_{2}^{\sqrt{2}}\right)$

$Mat_{\mathcal{B}}(f) = \left( \frac{2}{2} \frac{1}{2} -\frac{1}{2} \right).$
$\frac{\surd}{2} -\frac{1}{2} \frac{1}{2}$

**Commentaire du correcteur.** On observe que cette matrice coïncide, terme à terme, avec
la matrice $R$ trouvée à la question 11. Il ne s'agit toutefois pas d'un résultat général : c'est une
conséquence des choix précis (et non uniques) de signes faits dans la base orthonormée $\mathcal{B}$ de $H$
(question 8) et dans la base $\mathcal{B}^{\prime}$ de $\mathbb{R}^{3}$ (question 10) — un autre choix légitime de $\vec{v}^{\prime}$ à la question 10,
ou de l'ordre des vecteurs à la question 8, aurait changé $R$ sans que $Mat_{\mathcal{B}}(f)$ ne soit affectée de la
même façon. Le piège calculatoire principal est d'oublier que $e_{2} = X^{2}$ et $e_{3} = X$ sont permutés par
rapport à l'ordre $(g_{1},g_{2},g_{3}) = (1+X^{3},X,X^{2})$ utilisé en question 3 : une conversion de coordonnées
bâclée à ce stade inverse silencieusement deux lignes de la matrice.

**Question 14**

**Stratégie.** On cherche la structure propre de $f$ : un vecteur propre pour la valeur propre $1$, et
un plan stable sur lequel $f$ agit comme un « carré $= -id$ » (structure de rotation algébrique), ce
qui donnera exactement le gabarit demandé. On exhibe ensuite une base explicite réalisant cette
matrice — la construction explicite est la meilleure justification d'existence.
**Rédaction.** Reprenons les coordonnées $(a,b,c)$ de la question 3 (avec $g_{1} = 1+X^{3},g_{2} = X,g_{3} =$
$X^{2}$) : pour $P = ag_{1} + bg_{2} + cg_{3}$,

$f(P) = -\frac{b+c}{2} g_{1} + \Bigl(a + \frac{b-c}{2}\Bigr)g_{2} + \Bigl(a - \frac{b-c}{2}\Bigr)g_{3}.$

Vecteur propre. Cherchons $P = bg_{2} - bg_{3} = b(X - X^{2})$ (soit $a = 0$, $b - c = 2b$ avec $c = -b$) : alors
$\frac{b-c}{2} = b$, et $f(P) = -\frac{b-b}{2}g_{1} + (0 + b)g_{2} + (0 - b)g_{3} = bg_{2} - bg_{3} = P$. Ainsi

$h_{1} := X - X^{2}$ vérifie $f(h_{1}) = h_{1}.$

Plan complémentaire. Posons $h_{2} := g_{1} = 1+X^{3}$ (i.e. $a = 1,b = c = 0$) : $f(h_{2}) = -0\cdot g_{1}+1\cdot g_{2}+1\cdot g_{3} =$
$g_{2} + g_{3} = X + X^{2}$. Posons
$h_{3} := -f(h_{2}) = -(X + X^{2}).$

dAolonrcs $ff\left(hh_{3}\right)==--(f-(gg_{2})+=g_{3}g)$. O $=$ r $h$, p.our $Q = g_{2}+g_{3}$ ( $a = 0,b = 1,c = 1$), $f(Q) = -\frac{1+1}{2}g_{1}+0+0 = -g_{1}$,

$3 1 1 2$

En résumé, dans la base $\mathcal{B}^{\prime\prime} = (h_{1},h_{2},h_{3}) = \bigl(X - X^{2}, 1 + X^{3}, -(X + X^{2})\bigr)$ :

$f(h_{1}) = h_{1}, f(h_{2}) = -h_{3}, f(h_{3}) = h_{2},$

soit exactement $\left(1 0 0\right)$

$Mat_{\mathcal{B}}\prime\prime(f) = \left(00 -01 10\right).$

$\mathcal{B}^{\prime\prime}$ est bien une base de $H$ (les coordonnées de $h_{1},h_{2},h_{3}$ dans $(g_{1},g_{2},g_{3})$ sont $(0,1,-1)$, $(1,0,0)$,
$(0,-1,-1)$ : le déterminant de ces trois colonnes vaut $2 /= 0$, la famille est libre, donc c'est une base
de $H$ puisque $dimH = 3$). Ceci justifie l'existence de $\mathcal{B}^{\prime\prime}$ par construction explicite.
$\mathcal{B}^{\prime\prime}$ est-elle orthogonale pour $\varphi$? Calculons les dérivées successives en $0$ : $h_{1} = X - X^{2}$ donne
$(0,1,-2,0)$; $h_{2} = 1 + X^{3}$ donne $(1,0,0,6)$; $h_{3} = -X - X^{2}$ donne $(0,-1,-2,0)$.

$\varphi(h_{1},h_{2}) = 0 \cdot 1 + 1 \cdot 0 + (-2) \cdot 0/4 + 0 \cdot 6/36 = 0,$

$\varphi(h_{1},h_{3}) = 0 \cdot 0 + 1 \cdot (-1) + (-2)(-2)/4 + 0 = -1 + 1 = 0,$

$\varphi(h_{2},h_{3}) = 1 \cdot 0 + 0 \cdot (-1) + 0 \cdot (-2)/4 + 6 \cdot 0/36 = 0.$
Les trois vecteurs de $\mathcal{B}^{\prime\prime}$ sont deux à deux orthogonaux pour $\varphi$ :

Oui, $\mathcal{B}^{\prime\prime}$ est une base orthogonale pour $\varphi.$

**Commentaire du correcteur.** La base $\mathcal{B}^{\prime\prime}$ n'est pas unique : $h_{1}$ est fixé à un scalaire près (c'est
l'unique droite propre associée à la valeur propre $1$), mais $h_{2}$ peut être choisi comme n'importe quel
vecteur non nul du plan $Vect(g_{1},g_{2} + g_{3})$ (sur lequel $f^{2} = -id$), $h_{3} = -f(h_{2})$ étant alors imposé.
On peut montrer, en développant $\varphi(v,f(v))$ pour $v = \alpha g_{1} + \beta(g_{2} + g_{3})$ à l'aide de $\varphi(g_{1},g_{1}) =$
$\varphi(g_{2} +g_{3},g_{2} +g_{3}) = 2$ et $\varphi(g_{1},g_{2} +g_{3}) = 0$, que $\varphi(v,f(v)) = -2\alpha\beta +2\alpha\beta = 0$ pour tout choix de $v$ :
l'orthogonalité de $\mathcal{B}^{\prime\prime}$ trouvée ci-dessus n'est donc pas un hasard de calcul mais tient pour n'importe
quel représentant valide de $h_{2}$. Le piège serait de conclure trop vite à l'unicité de $\mathcal{B}^{\prime\prime}$, ou à l'inverse
de ne vérifier l'orthogonalité que pour une seule paire de vecteurs sur les trois.
## Deuxième exercice

Partie A

Dans les trois premières parties, $\mathbb{R}^{2}$ est muni d'un repère orthonormé direct $(O;\vec{e}_{1},\vec{e}_{2})$.

**Question 1**

**Stratégie.** Question de cours sur les paramétrages usuels des coniques à centre.
**Rédaction.** (a) La conique d'équation $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ ( $a,b > 0$) est une **ellipse** de centre $O$, de

sommets $(\pm a,0)$ et $(0,\pm b)$ (un **cercle** de rayon $a$ si $a = b$). Son paramétrage usuel est

$M(\theta) = (acos\theta, bsin\theta), \theta \in \mathbb{R} (2\pi$-périodique$).$

(b) La conique d'équation $\frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} = 1$ ( $a,b > 0$) est une **hyperbole** de centre $O$, de sommets

$(\pm a,0)$, d'asymptotes $y = \pm\frac{b}{a}x$, à deux branches ( $x \geqslant a$ et $x \leqslant -a$). Paramétrage usuel de chaque
branche, à l'aide des fonctions hyperboliques :

branche $x > 0 : M(t) = (acht, b$ sh $t),$ branche $x < 0 : M(t) = (-acht, b$ sh $t), t \in \mathbb{R}.$

(On a bien $ch^{2}t -$ s $h^{2}t = 1$ dans les deux cas, donc $\frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} = 1$; et $cht \geqslant 1$ assure $\vert x\vert \geqslant a$ sur

chaque branche.)
**Commentaire du correcteur.** Le piège en (b) est d'oublier qu'il y a `deux` branches disjointes
et donc deux paramétrages, un par branche (le paramétrage $x = acht$ seul ne couvre que la branche
$x > 0$); c'est ce que demande explicitement l'énoncé en écrivant « paramétrage usuel de `chaque`
branche ».

**Question 2**

**Stratégie.** Rappel de la définition unifiée bifocale-directrice d'une conique, puis discussion de
sa nature selon $\epsilon$.
**Rédaction.** `(a)` La conique de foyer $F$, de directrice $\mathcal{D}$ (droite ne passant pas par $F$) et d'excentricité $\epsilon > 0$ est l'ensemble des points $M$ du plan tels que

$MF = \epsilon \cdot d(M,\mathcal{D}),$

où $d(M,\mathcal{D})$ désigne la distance de $M$ à la droite $\mathcal{D}$.

`(b)` La nature de cette conique dépend de la position de $\epsilon$ par rapport à $1$ :

$0 < \epsilon < 1 :$ ellipse$; \epsilon = 1 :$ parabole$; \epsilon > 1 :$ hyperbole$.$

$\mathcal{D}$

$\frac{M H}{MH}$

$MF$

$F$

$M$ décrit la conique $\Leftarrow\Rightarrow MF = \epsilon \cdot MH$

**Figure 2** – Définition monofocale d'une conique par foyer $F$, directrice $\mathcal{D}$ et excentricité $\epsilon$ : $H$ est
le projeté orthogonal de $M$ sur $\mathcal{D}$.

**Commentaire du correcteur.** La question ne fixe pas $\epsilon$ : répondre par une seule nature (par
exemple « c'est une ellipse ») sans discuter les trois cas serait incomplet — c'est précisément cette
discussion générale qui sera appliquée au cas particulier $\epsilon = 2$ en question 6.

**Question 3**

**Stratégie.** Reconnaître l'écriture complexe d'une transformation usuelle du plan.
**Rédaction.** Pour $\theta \in \mathbb{R}$ fixé, l'application $z \mapsto e^{i\theta}z$ est, par définition même de l'écriture
complexe des isométries du plan, la

rotation de centre $O$ et d'angle $\theta.$

E$-$ n$-\rightarrow$ effe$--$ t$-\rightarrow\vert e_{\prime}^{i\theta}z\vert = \vert z\vert$ (donc $OM^{\prime} = OM$) et $arg(z^{\prime}) \equiv arg(z) + \theta [2\pi]$ lorsque $z /= 0$ (donc l'angle
$(OM,OM ) \equiv \theta [2\pi]$), ce qui caractérise la rotation de centre $O$ et d'angle $\theta$. $\square$

**Commentaire du correcteur.** Piège à éviter : ne pas confondre avec une translation (qui
s'écrirait $z^{\prime} = z + b$) ni avec une homothétie (qui s'écrirait $z^{\prime} = kz$, $k \in \mathbb{R}$) — c'est le module $1$
de $e^{i\theta}$ qui garantit qu'il s'agit bien d'une isométrie, et son argument non nul (en général) l'angle de
rotation.

Partie B

On considère $\mathcal{C} = \{M(z) : \vert z\vert = \vert z + z\bar e^{i\pi/3} - 3e^{i\pi/6}\vert\}$.

**Question 4**
$\prime \sqrt{3}$
**Stratégie.** On calcule le projeté orthogonal $M$ de $M$ sur la droite $\mathcal{D} : x + y = 3$ par la
formule usuelle utilisant un vecteur normal à $\mathcal{D}$, puis on traduit en écriture complexe.
$\sqrt{3} \sqrt{3}$
**Rédaction.** (a) Un vecteur normal à $\mathcal{D} : x + y - 3 = 0$ est $\vec{n} = ( ,1)$, de norme $\Vert\vec{n}\Vert = 2$.
La formule du projeté orthogona $\sqrt{3}$ l sur une droite d'équation $\vec{n} \cdot -O-M\rightarrow = k$ (ici $k = 3$) est

$\prime \sqrt{3}\surd$
$M = M - \frac{3x + y - 3}{\Vert\vec n\Vert^{2}} \vec{n} = (x,y) - \frac{x + y - 3}{4}( ,1).$

D'où
$\sqrt{3}\sqrt{3}\surd$
$x^{\prime} = \frac{x - 3y + 3}{4}, y^{\prime} = \frac{- x + 3y + 3}{4}.$

$\sqrt{3} \prime \prime$
(Vérification : si $(x,y) \in \mathcal{D}$, $x + y - 3 = 0$ et $(x ,y ) = (x,y)$, comme il se doit.)
$i\pi/3 \sqrt{3} i\pi/6 \sqrt{3}$
(b) Avec $z = x + iy$, $z\bar = x - iy$, $e = \frac{1}{2} + i 2$ , $e = 2 + i\frac{1}{2}$ :
$z\bar e^{i\pi/3} = \Bigl(\frac{x}{2} + \sqrt{3}2 y\Bigr) + i\Bigl(\sqrt{3}2 x - \frac{y}{2}\Bigr),$

donc $i_{\pi/3} i_{\pi/6} \Bigl( \sqrt{3} \sqrt{3}\Bigr) \Bigl( \sqrt{3} \Bigr)$
$z - z\bar e + 3e = \frac{x}{2} - y + \frac{3}{2} + i \frac{3y}{2} - x + \frac{3}{2} .$
$2 2$
$\sqrt{3} \sqrt{3} \sqrt{3}$
En divisant par $2$, la partie réelle vaut $\frac{x - y + 3}{4} = x^{\prime}$ et la partie imaginaire $\frac{- x + 3y + 3}{4} =$

$y^{\prime}$, ce qui donne exactement $\Bigl( \Bigr)$
$z^{\prime} = \frac{1}{2} z - z\bar e^{i\pi/3} + 3e^{i\pi/6} .$

$\square$

**Commentaire du correcteur.** Le piège le plus fréquent en (a) est un défaut de signe dans la
formule du projeté orthogonal (utiliser le vecteur directeur au lieu du vecteur normal, ou oublier de
diviser par $\Vert\vec{n}\Vert^{2}$ et non $\Vert\vec{n}\Vert$); on gagne à vérifier son résultat sur un point particulier (un point de
$\mathcal{D}$ doit être fixe par la projection), comme fait ci-dessus.

**Question 5**

**Stratégie.** Soustraire les expressions de $z$ et $z^{\prime}$ obtenues en Q4(b).

**Rédaction.**
$z - z^{\prime} = z - \frac{1}{2}\Bigl(z - z\bar e^{i\pi/3} + 3e^{i\pi/6}\Bigr) = \frac{1}{2}z + \frac{1}{2}z\bar e^{i\pi/3} - \frac{3}{2}e^{i\pi/6},$

soit $\Bigl( \Bigr)$
$z - z^{\prime} = \frac{1}{2} z + z\bar e^{i\pi/3} - 3e^{i\pi/6} .$

**Commentaire du correcteur.** On remarque que le membre de droite est, au facteur $\frac{1}{2}$ près,
exactement l'expression qui figure dans la définition de $\mathcal{C}$ : c'est précisément ce rapprochement
qu'exploite la question suivante, et il n'est pas fortuit — c'est le fil directeur de la partie B.

**Question 6**

**Stratégie.** Traduire l'équation de $\mathcal{C}$ à l'aide du résultat de la question 5 en une relation $MF =$
$\epsilon \cdot d(M,\mathcal{D})$, puis appliquer la Question 2.
**Rédaction.** D'après la question 5, $z + z\bar e^{i\pi/3} - 3e^{i\pi/6} = 2(z - z^{\prime})$, donc

$\vert z + z\bar e^{i\pi/3} - 3e^{i\pi/6}\vert = 2\vert z - z^{\prime}\vert = 2MM^{\prime},$

où $M^{\prime}$ est le projeté orthogonal de $M$ sur $\mathcal{D}$ (question 4), donc $MM^{\prime} = d(M,\mathcal{D})$. Par ailleurs
$\vert z\vert = OM$. L'équation définissant $\mathcal{C}$, $\vert z\vert = \vert z + z\bar e^{i\pi/3} - 3e^{i\pi/6}\vert$, devient donc

$OM = 2 \cdot d(M,\mathcal{D}).$

C'est exactement la définition d'un $\surd$ e onique de foyer $F = O$, de directrice $\mathcal{D}$ et d'excentricité $\epsilon = 2$
$\frac{c}{3}$
(Question 2(a)), avec $O \in/ \mathcal{D}$ (car $\cdot 0 + 0 = 0 /= 3$). Comme $\epsilon = 2 > 1$, d'après la question 2(b) :

$\sqrt{3}$
$\mathcal{C}$ est une hyperbole de foyer $O,$ de directrice $\mathcal{D} : x + y = 3,$ d'excentricité $\epsilon = 2.$

dceisqta **C** uni **o** cp **m** ee **m** $M$ rm **e** $M$ e **n** t $t^{\prime}$ d **a** (' **i** mi **r** d **e** oend **d** tui **u** lfiee **c** rd **o**' $2$ u **r** $\vert$ n **r** $z$ **e**$-$ a **c** ffi **t** $z$ **e** $x_{\prime}$ **u** $\vert$ e **r** à=**.** $2$ Ln $d$ eo $(M$ rpmo$,$ ie $\mathcal{D}$ ntd$)$ utseavcnhescntideqiuusrceuaessssstioocdnieéd)be,ieestingnnroeen.counnneaîqtrueanqtuieté $\vert z$ sig$-$ né $ze^{\prime}\vert$:ecst'eslat

Partie C

Soit $\vec{u}$ un vecteur normal à $\mathcal{D}$ d'abscisse positive.

**Question 7**
$\sqrt{3}\sqrt{3}\surd$
**Stratégie.** Le vecteur $( 3,1)$ est normal à $\mathcal{D} : x + y = 3$ et son abscisse est positive :
c'est (à un facteur positif près, qui ne change pas l'angle) le vecteur $\vec{u}$ cherché.
**Rédaction.** Normalisons $\sqrt{3}$: $\vec{u} = \Vert(\sqrt{3}_{\frac{1}{3}},1)\Vert(\sqrt{3}3,1) = \bigl(\frac{\surd}{2}, \frac{1}{2}\bigr) = (cos \frac{\pi}{6},sin \frac{\pi}{6})$. L'abscisse $\frac{\surd}{2} > 0$

convient (le choix opposé $-( ,1)$ aurait une abscisse négative, exclu). Donc

$\alpha = (\vec{e}_{1},\vec{u}) = \frac{\pi}{6} [2\pi].$

**Commentaire du correcteur.** Il faut vérifier que le vecteur normal choisi a bien une abscisse
strictement positive avant de lire l'angle : c'est cette condition qui élimine l'ambiguïté de signe
inhérente à tout vecteur normal (défini à un scalaire non nul près).

**Question 8**

**Stratégie.** (a) On calcule $z + z\bar e^{i\pi/3} - 3e^{i\pi/6}$ en fonction de $Z$ via $z = e^{i\alpha}Z$, en factorisant par
$e^{i\alpha}$ ; le module s'en déduit immédiatement. (b) On pose $Z = x + iy$ et on développe le module au
carré. (c) On met l'équation sous forme canonique par complétion du carré. (d) On utilise la règle
de dédoublement des termes pour la tangente à une conique en un point de la conique.

**Rédaction.**

(a) Avec $\alpha = \pi/6$ (réel), $z = e^{i\alpha}Z$ entraîne $z\bar = e^{-i\alpha}\bar{Z}$. Donc

$z + z\bar e^{i\pi/3} - 3e^{i\pi/6} = e^{i\pi/6}Z + e^{-i\pi/6}e^{i\pi/3}\bar{Z} - 3e^{i\pi/6} = e^{i\pi/6}Z + e^{i(\pi/3-\pi/6)}\bar{Z} - 3e^{i\pi/6}.$

Or $\pi/3 - \pi/6 = \pi/6$, donc

$z + z\bar e^{i\pi/3} - 3e^{i\pi/6} = e^{i\pi/6}\bigl(Z + \bar{Z} - 3\bigr).$

Cà o $\vert Z$ m $\vert$ m $=$ e $\vert\vert Ze^{i\pi}+^{/6}\bar{Z}\vert =-13\vert$ e.tD $\vert z$ o $\vert$ n $=$ c $\vert e^{i\pi/6}Z\vert = \vert Z\vert$, l'équation $\vert z\vert = \vert z+z\bar e^{i\pi/3}-3e^{i\pi/6}\vert$ définissant $\mathcal{C}$ équivaut

$N \in \mathcal{C}^{\prime} \Leftarrow\Rightarrow \vert Z\vert = \vert Z + \bar{Z} - 3\vert.$

$\square$
$4$ L $x$' $é_{2}$ q($-$ ub)a $1$ tP $2$ io $x$ ons $+$ o $\vert$ n $Z9$ s, $\vert Z$ s $=$ o $=$ it $\vert Zx++i\bar{Z}y$.$-$ A $3$ lo $\vert$ résq $Z$ ui $+$ va $\bar{Z}$ ut$-$, l $3$ es $=$ d $2$ e $x$ ux$-$ m $3$ e(rmébelr)e,s $\vert Z$ ét $+$ an $\bar{Z}$ t $-$ po $3$ s $\vert$ it $=$ ifs $\vert$, $2x$ à$-x^{2}3\vert+$ et $y^{2}\vert Z=\vert =(2x - 3)^{2} =$.
$\sqrt{x^{2} + y^{2}}$

$3x^{2} - 12x - y^{2} + 9 = 0.$

(c) $3x^{2} - 12x = 3(x - 2)^{2} - 12$, donc l'équation devient $3(x - 2)^{2} - 12 - y^{2} + 9 = 0$, soit

$(x - 2)^{2} - \frac{y^{2}}{3} = 1.$

$\sqrt{3} \sqrt{a^{2} + b^{2}}$
C'est une hyperbole de centre $\Omega(2,0)$, d'axe transverse horizontal, $a = 1$, $b =$ , $c = = 2$ :

$\sqrt{3}$
centre $(2,0),$ sommets $(1,0)$ et $(3,0),$ asymptotes $y = \pm (x - 2).$

(d) La tangente en un point $(x_{0},y_{0})$ de la conique $Ax^{2} + Cy^{2} + Dx + Ey + F = 0$ s'obtient
p $0,$ a $F$ r d $=$ éd $9$ o,uebtle $G$ m $=$ en $($ t $0$ ($,x3^{2}) \rightarrow$ (on $x$ v $xé_{0}$ r,ifi $ye^{2} 3\rightarrow\cdot 0yy-_{0}$, $1x2 \cdot\rightarrow0 -\frac{x+x0}{2}9 +$, $9y=\rightarrow0 \frac{y+y0}{2}$: $G \in$). $\mathcal{C}$ I $c_{\prime}$)i : $A = 3,C = -1,D = -12,E =$

$3 \cdot x \cdot 0 - y \cdot 3 - 12 \cdot \frac{x + 0}{2} + 9 = 0 \Leftarrow\Rightarrow -3y - 6x + 9 = 0,$

soit, après division par $-3$ :
$\frac{\mathcal{T} : 2x + y = 3.}{2}$

Vérification par gradient. $\nabla(3x^{2} - 12x - y + 9) = (6x - 12,-2y)$, en $(0,3)$ : $(-12,-6)$, colinéaire
à $(2,1)$ : la tangente $2x + y = 3$ est bien orthogonale à ce vecteur normal au point $G$. $\square$

**Commentaire du correcteur.** En (b), l'étape « les deux membres étant positifs » justifie qu'on
peut élever au carré sans perdre ni ajouter de solutions : un module est toujours $\geqslant 0$, l'équivalence
est donc licite sans discussion de signe supplémentaire. En (d), le piège est d'appliquer la règle de
dédoublement sans avoir vérifié au préalable que le point donné appartient bien à la conique — sans
quoi la droite obtenue n'est pas une tangente mais une simple polaire.

**Question 9**

**Stratégie.** (a) On trace $\mathcal{C}^{\prime}$ à partir des éléments de 8(c) : centre, sommets, asymptotes, puis les
deux branches. (b) La transformation cherchée est directement celle utilisée pour définir $\mathcal{C}^{\prime}$ à partir
de $\mathcal{C}$ en question 8 : c'est la rotation réciproque.

**Rédaction.**
(a) Voir figure c dessous : hyperbole $(x - 2)^{2} - \frac{y^{2}}{3} = 1$, centre $\Omega(2,0)$, sommets $(1,0)$ et $(3,0)$,
$\surd\frac{i-}{3}$
asymptotes $y = \pm (x - 2)$.

$3 y$

$2$

$1$

$\Omega(2,0)$
$\frac{x}{1 2 3 4}$

$(1,0) (3,0)$

$-1$

$-2$

$-3$

**Fi** $\surd$ **g re 3** – Tracé de $\mathcal{C}^{\prime}$ : hyperbole de centre $(2,0)$, sommets $(1,0)$ et $(3,0)$, asymptotes $y =$
$\frac{u}{3}$
$\pm (x - 2)$ (en pointillés).

(b) Par construction (Question 8), $z = e^{i\alpha}Z$ avec $\alpha = \pi/6$ relie l'affixe $Z$ d'un point $N$ de $\mathcal{C}^{\prime}$ à
l'affixe $z$ du point $M = r_{\alpha}(N)$, et $N \in \mathcal{C}^{\prime} \Leftarrow\Rightarrow M \in \mathcal{C}$. Donc la rotation $r_{\alpha}$ envoie $\mathcal{C}^{\prime}$ sur $\mathcal{C}$ :

$\mathcal{C}$ s'obtient à partir de $\mathcal{C}^{\prime}$ par la rotation de centre $O$ et d'angle $\alpha = \frac{\pi}{6}.$

**Commentaire du correcteur.** Le tracé doit impérativement respecter l'unité minimale d'un
centimètre imposée par l'énoncé et faire apparaître les asymptotes en pointillés avant de tracer les
branches, ces dernières s'en approchant sans les toucher : un tracé qui coupe les asymptotes trahit
une hyperbole mal comprise. Pour (b), le piège est d'inverser le sens de la rotation (angle $-\alpha$ au lieu
de $\alpha$) : c'est bien $z = e^{i\alpha}Z$, donc $M = r_{\alpha}(N)$ et non l'inverse.

Partie D

Cette partie est indépendante des trois précédentes. On munit $\mathbb{R}^{3}$ d'un repère orthonormé direct
$(O;\vec{e}_{1},\vec{e}_{2},\vec{e}_{3})$, de coordonnées $(x,y,z)$.

**Question 10**

**Stratégie.** Substitution directe : un point de $\mathcal{C}^{\prime\prime}$ vérifie $z = 1$ et $3x^{2} - y^{2} = 3$; on injecte ces
deux relations dans l'équation de $S$.
**Rédaction.** Soit $(x,y,1) \in \mathcal{C}^{\prime\prime}$, donc $3x^{2} - y^{2} = 3$, i.e. $y^{2} = 3x^{2} - 3$. Alors

$-3x^{2} + y^{2} + 3 \times 1^{2} = -3x^{2} + (3x^{2} - 3) + 3 = 0.$

Le point vérifie donc l'équation de $S$ : $\mathcal{C}^{\prime\prime} \subset S$. $\square$

**Commentaire du correcteur.** Une simple substitution suffit ici; le seul piège serait d'oublier
la valeur fixée $z = 1$ et de laisser $z$ comme variable libre dans le calcul.

**Question 11**

**Stratégie.** (a) Les points réguliers de $S = \{F = 0\}$ (avec $F(x,y,z) = -3x^{2} + y^{2} + 3z^{2}$) sont
ceux où $\nabla F /= \vec0$; on cherche donc les zéros du gradient et on vérifie s'ils appartiennent à $S$. (b) Le

plan tangent en un point régulier a pour vecteur normal $\nabla F$ en ce point (ou, plus rapidement, par
dédoublement).

**Rédaction.**
**(a)** $\nabla F(x,y,z) = (-6x, 2y, 6z)$. $\nabla F = \vec0 \Leftarrow\Rightarrow x = y = z = 0$. Le point $(0,0,0)$ vérifie
$F(0,0,0) = 0$ : il appartient à $S$ — c'est le sommet du cône (équation homogène de degré $2$, donc
$S$ est réunion de droites vectorielles passant par $O$). Tout autre point de $S$ a un gradient non nul,
donc est régulier :
les points réguliers de $S$ sont $S \backslash \{(0,0,0)\}.$

**(b)** $J = (2,-3,-1)$ : $F(J) = -3(4)+9+3(1) = -12+9+3 = 0$, donc $J \in S$, et $J /= O$ donc $J$ est
régulier. $\nabla F(J) = (-12,-6,-6)$. Le plan tangent en $J$ a pour équation $\nabla F(J)\cdot(x-2,y+3,z+1) =$
$0$ :
$-12(x - 2) - 6(y + 3) - 6(z + 1) = 0 \Leftarrow\Rightarrow 2x + y + z = 0$

(après division par $-6$ et développement : $-12x+24-6y-18-6z-6 = 0 \Leftarrow\Rightarrow -12x-6y-6z+0 = 0$).

plan tangent en $J : 2x + y + z = 0.$

**Vérification par dédoublement** (forme $Ax^{2} + By^{2} + Cz^{2} = 0$, $A = -3,B = 1,C = 3$) : tangente
en $(x_{0},y_{0},z_{0})$ donnée par $Axx_{0} + Byy_{0} + Czz_{0} = 0$, soit $-3 \cdot 2x + 1 \cdot (-3)y + 3 \cdot (-1)z = 0 \Leftarrow\Rightarrow$
$-6x - 3y - 3z = 0 \Leftarrow\Rightarrow 2x + y + z = 0$. $\square$

**Commentaire du correcteur.** Le piège en (a) est de répondre « les points où $\nabla F = 0$ » sans
vérifier qu'ils appartiennent effectivement à $S$ (ici c'est le cas, $O \in S$, mais ce n'est pas automatique
en général) et sans préciser que ce point est justement retiré de l'ensemble des points réguliers. La
cohérence entre les deux méthodes de calcul du plan tangent en (b) — gradient et dédoublement —
est un bon test d'auto-vérification.

**Question 12**

**Stratégie.** On exploite l'identité fournie pour réécrire l'équation de $S$ restreinte au plan $P_{\lambda}$ sous
forme d'une équation de sphère (complétion du carré), puis on observe que le centre de cette sphère
appartient toujours au plan $P_{\lambda}$ : l'intersection sphère-plan est alors, par un résultat de cours, un
cercle (le plan passant par le centre) ou un point.

**Rédaction.**
$\sqrt{2}$
**(a)** Sur $P_{\lambda}$ : $2x + z = \lambda$, donc, avec l'identité fournie,
$2 2 2 2 2 2 \sqrt{2} \sqrt{2} 2 2 2 \sqrt{2}$
$-3x + y + 3z = x + y + z - (2x - z)(2x + z) = x + y + z - \lambda(2x - z).$

L'équation de $S$ restreinte à $P_{\lambda}$ s'écrit donc
$2 2 2 \sqrt{2}$
$x - 2\lambda x + y + z + \lambda z = 0.$

En complétant les carrés en $x$ et en $z$ :

$(x - \lambda)^{2} - \lambda^{2} + y^{2} + \Bigl(z + \sqrt{2}\lambda \Bigr)^{2} - \frac{\lambda^{2}}{2} = 0,$

soit $2$
$(x - \lambda)^{2} + y^{2} + \Bigl(z + \sqrt{2}\lambda \Bigr) = \frac{3}{2}\lambda^{2}.$

C'est l'équation d'une sphère de centre $\Omega_{\lambda} = \bigl(\lambda, 0, -^{\sqrt{3/2}}\frac{\lambda}{2}\bigr)$ et de rayon $R_{\lambda} = \vert\lambda\vert\surd$ (si $\lambda /= 0$; si
$\lambda = 0$, la « sphère » est réduite au point $O$).

Le point $\Omega_{\lambda}$ appartient-il à $P_{\lambda}$ ? On calcule $2\lambda + \sqrt{2}\bigl( - \surd\frac{\lambda}{2}\bigr) = 2\lambda - \lambda = \lambda$ : oui, pour **tout** $\lambda$,

$\Omega_{\lambda} \in P_{\lambda}$.
Ainsi $C_{\lambda} = S \cap P_{\lambda}$ est l'intersection de la sphère de centre $\Omega_{\lambda}$ et de rayon $R_{\lambda}$ avec un plan
passant par son centre : c'est donc, par définition, un **grand cercle** de cette sphère, de rayon $R_{\lambda}$,
sauf si $\lambda = 0$ où la sphère est réduite au point $O$ (cas limite, un « cercle » de rayon nul). Dans tous
les cas,

$C_{\lambda}$ est un cercle (éventuellement réduit à un point, si $\lambda = 0$); il n'est jamais vide.

$\square$

**(b) Non**, cela ne permet pas de conclure que $S$ est une surface de révolution. Pour qu'une famille
de cercles témoigne d'une révolution autour d'un axe $\Delta$, il faut que leurs centres soient al $\surd$ ig és sur
$\frac{n}{2}$
$\Delta$ **et** que chaque plan porteur soit **perpendiculaire** à $\Delta$. Ici, les $\surd$ c tres $\Omega_{\lambda} = (\lambda,0,-\lambda/ )$ sont
$\frac{en}{2}$
bien $\surd$ a gnés sur une droite $\Delta$ passant par $O$, de vecteur dir $\surd$ e eur $( ,0,-1)\surd$ ( tenu en multipliant
$\frac{li}{2} \frac{ct}{2} \frac{ob}{2}$
par ), mais les plans $P_{\lambda}$ ont pour vecteur normal $(2,0, )$, colinéaire à $( ,0,1)$. Or
$\sqrt{2}\surd$
$( 2,0,-1) \cdot ( ,0,1) = 2 + 0 - 1 = 1 /= 0 :$

la droite $\Delta$ n'est **pas** orthogonale aux plans $P_{\lambda}$. La condition de perpendicularité fait défaut : cette
famille de cercles ne prouve donc pas que $S$ est une surface de révolution autour de $\Delta$.
De fait, on vérifie directement qu' **aucun** axe ne convient : si $S$ était de révolution autour d'un
axe dirigé par $\vec{w} = (w_{1},w_{2},w_{3})$ (unitaire), on aurait, pour des constantes $a,b$, $F(x,y,z) = (a -$
$b)(w_{1}x + w_{2}y + w_{3}z)^{2} + b(x^{2} + y^{2} + z^{2})$. Comme $F = -3x^{2} + y^{2} + 3z^{2}$ ne comporte **aucun** terme
croisé ( $xy$, $xz$, $yz$), il faut $w_{1}w_{2} = w_{1}w_{3} = w_{2}w_{3} = 0$ (dès que $a /= b$, ce qui est nécessaire car les
coefficients $-3,1,3$ de $F$ sont distincts), donc $\vec{w}$ est l'un des trois vecteurs de base. Les trois cas
donnent respectivement (coefficient de $x^{2}$, de $y^{2}$, de $z^{2}$) des égalités incompatibles avec $(-3,1,3)$
(par exemple $\vec{w} = \vec{e}_{1}$ imposerait le même coefficient pour $y^{2}$ et $z^{2}$, alors qu'ils valent $1$ et $3$). Aucun
axe ne convient :
Non $: S$ n'est pas une surface de révolution.

**Commentaire du correcteur.** C'est le piège central de cette question : l'existence de sections
planes circulaires est une condition nécessaire mais non suffisante pour la révolution, et l'énoncé
invite précisément à vérifier si la condition manquante (perpendicularité entre l'axe des centres et
les plans sécants) est satisfaite. Un cône elliptique peut parfaitement admettre des sections circulaires
obliques sans être un cône de révolution : c'est exactement le phénomène illustré ici.

**Question 13**

**Stratégie.** On paramètre $\mathcal{C}_{+}^{\prime\prime}$ (branche d'abscisse positive de l'hyperbole $3x^{2} - y^{2} = 3$, $z = 1$),
on exprime le rayon du cercle balayé par révolution autour de $(Ox)$ en fonction de l'abscisse, puis
on élimine le paramètre — sans oublier la restriction de domaine imposée par la branche choisie.
**Rédaction.** $\mathcal{C}^{\prime\prime}$ : $3x^{2} - y^{2} = 3$ (soit $x^{2} - y^{2}/3 = 1$), $z = 1$ : hyperbole de sommets $x = \pm1$ dans
le plan $z = 1$. La branche $\mathcal{C}_{+}^{\prime\prime}$ (abscisse positive) se paramètre par
$\sqrt{3}$
$x = cht, y =$ sh $t, z = 1, t \in \mathbb{R} ($ donc $x \geqslant 1).$
$\sqrt{3}$
En faisant tourner le point $(x_{0},y_{0},1) = (cht,$ sh $t,1)$ autour de $(Ox)$, on obtient le cercle de centre
$(x_{0},0,0)$ et de rayon $\sqrt{y^{2} + 1^{2}}$
$\sqrt{3sh^{2}t + 1}$
$r_{0} = 0 = .$

Comme $ch^{2}t -$ s $h^{2}t = 1$, s $h^{2}t = x_{0}^{2} - 1$, donc $r_{0}^{2} = 3(x_{0}^{2} - 1) + 1 = 3x_{0}^{2} - 2$. La surface $\Sigma$ balayée
est donc l'ensemble des points $(x,y,z)$ tels que $y^{2} + z^{2} = 3x^{2} - 2$, pour $x = x_{0} = cht \geqslant 1$ (borne
atteinte en $t = 0$, point $(1,0,1)$, qui donne le cercle de rayon $1$ dans le plan $x = 1$) :

$\Sigma : 3x^{2} - y^{2} - z^{2} = 2, x \geqslant 1.$

$3 r$

$2$

$1$

$\frac{x}{(^{1}1^{,0)} 2 3}$

**Figure 4** – Méridienne de $\Sigma$ dans le demi-plan $(x,r)$ ( $r$ = distance à l'axe $(Ox)$) : $r =$
$\sqrt{3(x^{2} - 1)}$
pour $x \geqslant 1$; la révolution de cette courbe autour de $(Ox)$ engendre $\Sigma$.

**Commentaire du correcteur.** Le piège est de donner l'équation $3x^{2} - y^{2} - z^{2} = 2$ sans
la restriction $x \geqslant 1$ : l'équation algébrique seule décrit t un nappe de l'hyperboloïde à deux
$\frac{out}{2/3}$
nappes de révolution (dont le sommet réel serait en $x = \surd < 1$), alors que la surface réellement
engendrée par la révolution de $\prime^{\prime}$ 'arrête au cercle de rayon $1$ obtenu en $x = 1$ (image du sommet de
$\frac{\mathcal{C}_{+} s}{2/3}$
la branche) : la calotte $x \in [\surd ,1)$ n'appartient pas à $\Sigma$. C'est exactement le type d'inattention
aux bornes que le sujet sanctionne implicitement en imposant « $\mathcal{C}_{+}^{\prime\prime}$, l'ensemble des points de $\mathcal{C}^{\prime\prime}$
d'abscisse positive » plutôt que de faire tourner la courbe entière.
