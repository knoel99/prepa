# Corrigé — Épreuve de Mathématiques A

Banque PT, concours d'admission 2026 — filière PT

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne). Ce document est donc une copie IA, pas un corrigé du jury : chaque bloc « Commentaire
du correcteur » s'appuie uniquement sur le programme officiel et sur les pièges intrinsèques de la
question, jamais sur une statistique ou une remarque de jury.

**Thème et** $\bigl($ **fi** $a$ **l di** $b$ **r** $\bigr)$ **ecteur.** Le sujet tourne tout entier autour d'une même famille de matrices $2 \times 2$,

$M(a,b) =$ , observée sous deux éclairages. Les parties A et B, indépendantes, posent les
$1 1$
outils : réduction (diagonalisabilité, trigonalisabilité) sur des exemples numériques puis sur la famille
paramétrée $M(a,b)$ en partie A; calcul matriciel appliqué à un couple de variables aléatoires discrètes
(loi conjointe, marginales, covariance, indépendance) en partie B. Les parties C et D recombinent
ces deux boîtes à outils : en partie C, $a$ et $b$ deviennent eux-mêmes deux variables aléatoires $A,B$,
et le caractère diagonalisable ou inversible de $M(A,B)$ devient un événement dont on calcule la
probabilité — jusqu'à une étude approfondie (majoration de reste, algorithme, estimation par Monte-
Carlo) d'une série liée à deux lois de Poisson indépendantes; en partie D, on renverse la partie B en
caractérisant l'indépendance de deux variables aléatoires par le rang de leur matrice de loi conjointe.

**Carte stratégique.** Sans rapport de jury disponible, l'ordre de traitement conseillé suit la structure
du sujet lui-même :
— Les parties A et B sont indépendantes l'une de l'autre : les traiter dans l'ordre ou en commençant
par celle où l'on se sent le plus à l'aise (algèbre linéaire pure en A, probabilités sur univers fini
en B) ne change rien à la suite.
— Les parties C et D exploitent explicitement des résultats de A et B (la formule du discriminant
$\Delta(a,b)$ de la partie A sert telle quelle en C; le maniement matriciel $CU$, $U^{\top}C$, $V^{\top}CV$ , $tr(C)$ de
la partie B se généralise en D) : les aborder après avoir consolidé A et B, faute de quoi chaque
question de C ou D demande de rouvrir un résultat antérieur.
— Dans la partie C, la question 6 (majoration de reste, écriture Python) est la plus technique de la
copie : elle est isolée et peut être traitée en dernier sans pénaliser le reste.
— La question 8 de la partie A (tracé sur papier millimétré) est explicitement demandée par l'énoncé
avec un support matériel dédié : elle mérite d'être préparée au brouillon avant la rédaction finale,
une fois les questions 5 à 7 acquises.
## Partie A : Quelques matrices

On pose $M_{1} = \bigl(21 61\bigr)$, $M_{2} = \bigl(13 -12\bigr)$, $M_{3} = \bigl(15 -14\bigr)$, puis $M(a,b) = \bigl(a1 1b\bigr)$ pour

$(a,b) \in \mathbb{R}^{2}$. Pour toute la partie A, on note $\chi_{M(a,b)}$ le polynôme caractéristique de $M(a,b)$; comme
$tr(M(a,b)) = a + 1$ et $det(M(a,b)) = a - b$,

$\chi_{M(a,b)}(X) = X^{2} - (a + 1)X + (a - b).$

**Question 1**

**Stratégie.** Question de cours pure : rappeler le théorème reliant trigonalisabilité et polynôme
caractéristique.
**Rédaction.** Un endomorphisme (ou une matrice carrée) $f$ d'un $\mathbb{K}$-espace vectoriel de dimension
finie est trigonalisable dans $\mathbb{K}$ si et seulement si son polynôme caractéristique $\chi_{f}$ est scindé sur $\mathbb{K}$,
c'est-à-dire s'écrit comme un produit de facteurs de degré $1$ à coefficients dans $\mathbb{K}$. En particulier, sur
$\mathbb{C}$, tout polynôme est scindé (théorème de d'Alembert-Gauss) : toute matrice de $\mathcal{M}_{n}(\mathbb{C})$ est donc
trigonalisable dans $\mathbb{C}$.

$f$ trigonalisable dans $\mathbb{K} \Leftarrow\Rightarrow \chi_{f}$ scindé sur $\mathbb{K}$

$\square$

**Commentaire du correcteur.** Le programme officiel énonce ce critère sans exiger sa démonstration (« la démonstration est hors programme »). Piège classique : confondre ce critère avec celui
de la diagonalisabilité, qui exige en plus l'égalité entre dimension du sous-espace propre et multiplicité de la valeur propre pour chaque valeur propre — ne pas l'ajouter ici serait une erreur, mais
l'invoquer par anticipation en réponse à cette question précise en serait une autre (elle n'est pas
demandée).

**Question 2**

**Stratégie.** On calcule $\chi_{M1}$, on identifie ses racines, puis on tranche la diagonalisabilité sur $\mathbb{C}$ et
sur $\mathbb{R}$ séparément avant de con $\bigl($ struir $\bigr)$ e $P_{1},D_{1}$.

$2 6$
**Rédaction.** Pour $M_{1} =$ , $tr(M_{1}) = 3$ et $det(M_{1}) = 2 - 6 = -4$, donc $\chi_{M1}(X) =$
$1 1$
$X^{2} - 3X - 4 = (X - 4)(X + 1)$. Les valeurs propres $4$ et $-1$ sont réelles et distinctes : $M_{1}$ possède
$2 = dim\mathbb{R}^{2}$ valeurs propres distinctes, donc elle est diagonalisable à la fois dans $\mathcal{M}_{2}(\mathbb{R})$ et dans
$\mathcal{M}_{2}(\mathbb{C})$. $\bigl( \bigr)$

$-2 6$
Pour la valeur propre $4$ : $M_{1} - 4I_{2} =$ , dont le noyau est engendré par $(3,1)$ (car
$1 -3 \bigl( \bigr)$
$3 6$
$-2 \times 3 + 6 \times 1 = 0$). Pour la valeur propre $-1$ : $M_{1} + I_{2} =$ , de noyau engendré par $(-2,1)$
$1 2$
(car $3 \times (-2) + 6 \times 1 = 0$). En posant

$P_{1} = \bigl(13 -12\bigr), D_{1} = \bigl(40 -01\bigr),$

on a $M_{1} = P_{1}D_{1}P^{-1}$ (le calcul de $P^{-1}$ n'est pas demandé).
$\frac{1 1}{\chi = (X - 4)(X + 1), M = P D P^{-1} diagonalisable dans \mathcal{M} (\mathbb{R}) et \mathcal{M} (\mathbb{C})}$

$M_{1} 1 1 1 1 2 2$
$\square$

**Commentaire du correcteur.** Piège d'inattention : $P_{1}$ ressemble à s'y méprendre à la matrice
$M_{2}$ qui apparaît juste après dans l'énoncé — pure coïncidence numérique de ce sujet, sans lien de
cause à effet, qu'il ne faut pas laisser dérouter la rédaction. Erreur classique par ailleurs : écrire $P_{1}$
en rangeant les colonnes dans le mauvais ordre par rapport à $D_{1}$ (la colonne $i$ de $P_{1}$ doit être un
vecteur propre associé au coefficient diagonal $i$ de $D_{1}$).

**Question 3**

**Stratégie.** Même méthode que la question 2 : discriminant du polynôme caractéristique, puis
nature réelle ou complexe des valeurs propres.

**Rédaction.** Pour $M_{2} = \bigl(31 -12\bigr)$, $tr(M_{2}) = 4$ et $det(M_{2}) = 3 + 2 = 5$, donc $\chi_{M2}(X) = X^{2} -$

$4X+5$, de discriminant $16-20 = -4 < 0$. Les racines complexes conjuguées sont $\lambda_{\pm} = \frac{4 \pm 2i}{2} = 2\pm i$ :

elles sont non réelles.
Sur $\mathbb{C}$, $M_{2}$ possède deux valeurs propres distinctes $2+i$ et $2-i$, donc $M_{2}$ est diagonalisable dans
$\mathcal{M}_{2}(\mathbb{C})$. Sur $\mathbb{R}$, une matrice réelle diagonalisable aurait nécessairement des valeurs propres réelles
(les coefficients diagonaux d'une matrice diagonale réelle) : $M_{2}$ n'est donc pas diagonalisable dans
$\mathcal{M}_{2}(\mathbb{R})$.

Pour un vecteur propre associé à $\lambda = 2 + i$, on résout $(M_{2} - \lambda I_{2})X = 0$; la première ligne
donne $(3 - \lambda)x - 2y = 0$, soit $y = \frac{3 - \lambda}{2}x = \frac{1 - i}{2}x$. Le vecteur $(2, 1 - i)$ convient (en prenant

$x = 2$), et par conjugaison $(2, 1 + i)$ convient pour $\lambda = 2 - i$. On vérifie sur la seconde ligne :
$x + (1 - \lambda)y = 2 + (-1 - i)(1 - i) = 2 + (-1 - i + i + i^{2}\cdot(-1))$; en développant $(-1 - i)(1 - i) =$
$-1 + i - i + i^{2} = -1 - 1 = -2$, on obtient $2 - 2 = 0$. Donc, en posant

$P_{2} = \bigl(1 -2 i 1 +2 i\bigr), D_{2} = \bigl(2 +0 i 2 -0 i\bigr),$

on a $M_{2} = P_{2}D_{2}P_{2}^{-1}$.

$\chi_{M2} = X^{2} - 4X + 5, M_{2}$ diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$ seulement

$\square$

**Commentaire du correcteur.** L'erreur la plus fréquente sur ce type de question est d'affirmer
la diagonalisabilité réelle en confondant « valeurs propres complexes conjuguées » et « diagonalisable
dans $\mathbb{C}$ donc dans $\mathbb{R}$ » : ce sont deux affirmations distinctes, la seconde étant fausse dès que les
valeurs propres ne sont pas réelles. La vérification de $P_{2}^{-1}M_{2}P_{2} = D_{2}$ n'étant pas demandée, il suffit
de vérifier que les colonnes de $P_{2}$ sont bien dans $ker(M_{2} - \lambda I_{2})$, ce qui a été fait ci-dessus.

**Question 4**

**Stratégie.** (a) Même méthode : discriminant nul signale une valeur propre double, qu'il faut
examiner de près pour la diagonalisabilité, alors que la trigonalisabilité découle immédiatement de
la question 1. (b) On construi $\bigl($ t une ba $\bigr)$ se de Jordan à partir d'un vecteur hors du noyau de $M_{3} -3I_{2}$.
$5 -4 2$
**Rédaction.** Pour $M_{3} =$ , $tr(M_{3}) = 6$, $det(M_{3}) = 5 + 4 = 9$, donc $\chi_{M3}(X) = X -$
$1 1$
$6X + 9 = (X - 3)^{2}$ : valeur propre d $\bigl($ ouble $3\bigr)$.

$2 -4$
Diagonalisabilité. $M_{3} - 3I_{2} =$ est de rang $1$ (la seconde ligne est la moitié de la
$1 -2$
première), donc $dimker(M_{3} - 3I_{2}) = 2 - 1 = 1 < 2$ : le sous-espace propre associé à l'unique valeur
propre $3$ est de dimension $1$, strictement inférieure à la multiplicité $2$ de cette valeur propre dans
$\chi_{M3}$. Par le critère de la question 1 (version diagonalisabilité), $M_{3}$ n'est pas diagonalisable dans
$\mathcal{M}_{2}(\mathbb{R})$ (ni, par le même argument, dans $\mathcal{M}_{2}(\mathbb{C})$).
Trigonalisabilité. $\chi_{M3} = (X - 3)^{2}$ est scindé sur $\mathbb{R}$ : par le critère de la question 1, $M_{3}$ est
trigonalisable dans $\mathcal{M}_{2}(\mathbb{R})$.

$M_{3}$ non diagonalisable, trigonalisable dans $\mathcal{M}_{2}(\mathbb{R})$

(b) On cherche une base $(e_{1},e_{2})$ dans laquelle la matrice de $f_{3}$ est $T_{3} = \bigl(30 13\bigr)$, ce qui signifie

$f_{3}(e_{1}) = 3e_{1}$ et $f_{3}(e_{2}) = e_{1}+3e_{2}$, soit $e_{1} \in ker(M_{3}-3I_{2})$ et $(M_{3}-3I_{2})e_{2} = e_{1}$ avec $e_{2} \in/ ker(M_{3}-3I_{2})$.

On prend $e_{2} = (1,0)$ : $(M_{3} - 3I_{2})e_{2} = \bigl(12 --24\bigr)\bigl(10\bigr) = (2,1) /= (0,0)$, donc $e_{2} \in/ ker(M_{3} - 3I_{2})$.

On pose $e_{1} = (2,1)$; c'est bien un vecteur propre : $(M_{3}-3I_{2})e_{1} = (2\times2-4\times1, 1\times2-2\times1) = (0,0)$.
Vérifions l'image de $e_{2}$ par $f_{3}$ dans la base $(e_{1},e_{2})$ : $M_{3}e_{2} = (5,1)$, et $(5,1) = 1\cdot(2,1)+3\cdot(1,0)$ (en
résolvant $\alpha \cdot 2 + \beta \cdot 1 = 5$ et $\alpha \cdot 1 + \beta \cdot 0 = 1$, soit $\alpha = 1$, $\beta = 3$). Donc $f_{3}(e_{2}) = e_{1} + 3e_{2}$, ce qui est
bien la seconde colonne de $T_{3}$. $\bigl( \bigr)$
$(e_{1},e_{2}) = (2,1), (1,0)$

$\square$

**Commentaire du correcteur.** Piège classique de ce type de question : oublier de vérifier que
$e_{1}$ est effectivement dans le noyau (une erreur de signe dans $M_{3} - 3I_{2}$ passe alors inaperçue). Autre
piège : construire $e_{1}$ et $e_{2}$ dans le mauvais ordre — c'est $e_{2}$ qu'on choisit en dehors du noyau, puis
$e_{1} := (M_{3} - 3I_{2})e_{2}$, et non l'inverse.

**Question 5**

**Stratégie.** $M(a,b)$ est inversible si et seulement si son déterminant est non nul; il suffit de le
calculer.
**Rédaction.** $det(M(a,b)) = a\times1-b\times1 = a-b$. Une matrice carrée est inversible si et seulement
si son déterminant est non nul, donc :

$M(a,b)$ inversible $\Leftarrow\Rightarrow a /= b$

$\square$

**Commentaire du correcteur.** Question de prise en main, mais elle fixe une condition ( $a /= b$,
la droite $a = b$ du plan) qui reviendra en filigrane dans toute la suite du sujet (parties C et D) : bien
la garder en tête plutôt que la considérer comme close.

**Question 6**

**Stratégie.** On calcule directement $tr(M(a,b))$ et $det(M(a,b))$ pour écrire le discriminant du
trinôme $\chi_{M(a,b)}$.
**Rédaction.** $\chi_{M(a,b)}(X) = X^{2} - tr(M(a,b))X + det(M(a,b)) = X^{2} - (a + 1)X + (a - b)$. Le
discriminant de ce trinôme du second degré en $X$ vaut :

$\Delta(a,b) = (a + 1)^{2} - 4(a - b) = a^{2} + 2a + 1 - 4a + 4b = a^{2} - 2a + 1 + 4b = (a - 1)^{2} + 4b.$

$\Delta(a,b) = (a - 1)^{2} + 4b$

$\square$

**Commentaire du correcteur.** Le calcul est court mais chaque signe compte : une erreur de
signe isolée ici se propage à toute la suite de la partie A et à la partie C (où $\Delta(A,B)$ redevient une
variable aléatoire). Vérification rapide et gratuite : sur $M_{1}$ ( $a = 2,b = 6$), $\Delta = 1 + 24 = 25 = 5^{2}$,
cohérent avec les valeurs propres réelles distinctes $4$ et $-1$ trouvées en question 2 (racines $\frac{3\pm5}{2}$).

**Question 7**

**7.(a)**

**Stratégie.** Si $\Delta(a,b) = 0$, $\chi_{M(a,b)}$ a une racine double réelle $\lambda_{0} = \frac{a+1}{2}$. On raisonne par l'absurde :
si $M(a,b)$ était diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$ avec une seule valeur propre, elle serait scalaire — ce
que son coefficient en position $(2,1)$, égal à $1$, interdit.

**Rédaction.** Supposons $\Delta(a,b) = 0$. Alors $\chi_{M(a,b)} = (X - \lambda_{0})^{2}$ avec $\lambda_{0} = \frac{a+1}{2} \in \mathbb{R}$. Si $M(a,b)$
était diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$, il existerait $P \in GL_{2}(\mathbb{C})$ telle que $M(a,b) = P (\lambda_{0}I_{2})P^{-1} = \lambda_{0}I_{2}$
(l'unique valeur propre étant $\lambda_{0}$ avec multiplicité $2$, la matrice diagonale semblable à $M(a,b)$ est
nécessairement $\lambda_{0}I_{2}$). Or le coefficient en position $(2,1)$ de $M(a,b)$ vaut $1 /= 0$, alors que celui de
$\lambda_{0}I_{2}$ vaut $0$ : contradiction. Donc $M(a,b)$ n'est pas diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$.

$\Delta(a,b) = 0 =\Rightarrow M(a,b)$ non diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$

$\square$

**Commentaire du correcteur.** L'argument clé — une matrice diagonalisable à valeur propre
unique est nécessairement scalaire — est un résultat de cours qu'il faut savoir mobiliser sans le
redémontrer intégralement, mais en le justifiant explicitement (ne pas se contenter d'un « donc
non diagonalisable » sans expliciter pourquoi la multiplicité double empêche la diagonalisation ici
précisément).

**7.(b)**

tsiuqru **S** leem **tr** se **a** ign **t** nt **é** e **g** d **i** di **e** ae**.** g $\Delta$ oSni $($ a $a\Delta$ l$,$ is $b($ a$)a$ b$,$ (l $b$ re$)$ éed$/=$ la).n $0$ s, $\mathcal{M}M(_{2}a(\mathbb{C},b\right)$. aRedsetuexàvtarlaenucrhseprrloaprreésalditiéstdinecstevsaldeuanrss p $\mathbb{C}$ ro:perellse, ecsetqauuitosemlait-

$\sqrt{\Delta(a,b)}$
**Rédaction.** Supposons $\Delta(a,b) /= 0$. Les racines de $\chi_{M(a,b)}$ sont $\lambda_{\pm} = \frac{(a + 1) \pm}{2}$ si

$\sqrt{-\Delta(a,b)}$
$\Delta(a,b) > 0$ (au sens réel), ou $\lambda_{\pm} = \frac{(a + 1) \pm i}{2}$ si $\Delta(a,b) < 0$; dans les deux cas ce sont

deux valeurs propres distinctes de $M(a,b)$ (car $\Delta(a,b) /= 0$). Une matrice $2 \times 2$ possédant deux
valeurs propres distinctes dans $\mathbb{C}$ est diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$.
Si $\Delta(a,b) > 0$ : $\lambda_{+},\lambda_{-}$ sont réelles et distinctes, donc $M(a,b)$ est diagonalisable dans $\mathcal{M}_{2}(\mathbb{R})$ (et
donc dans $\mathcal{M}_{2}(\mathbb{C})$).

Si $\Delta(a,b) < 0$ : $\lambda_{\pm}$ sont complexes conjuguées non réelles. Une matrice réelle diagonalisable dans
$\mathbb{R}$ aurait des valeurs propres réelles; ce n'est pas le cas ici, donc $M(a,b)$ n'est diagonalisable que
dans $\mathcal{M}_{2}(\mathbb{C})$, pas dans $\mathcal{M}_{2}(\mathbb{R})$.

$\Delta(a,b) > 0 :$ diag. dans $\mathbb{R}$ et $\mathbb{C} ; \Delta(a,b) < 0 :$ diag. dans $\mathbb{C}$ seulement

$\square$

**Commentaire du correcteur.** Cette question complète exactement la question 7.(a) : les trois
cas $\Delta(a,b) > 0$, $\Delta(a,b) = 0$, $\Delta(a,b) < 0$ recouvrent tout $\mathbb{R}^{2}$ et sont mutuellement exclusifs, ce que
la question 8 demande précisément de représenter. Bien distinguer le rôle du signe de $\Delta(a,b)$ (réalité
des valeurs propres) de sa nullité (caractère diagonalisable ou non) : ce sont deux critères de nature
différente qui se combinent ici.

**Question 8**

**Stratégie.** On combine les questions 5, 6, 7 : la droite $a = b$ (non-inversibilité), la parabole
$\Delta(a,b) = 0$, c'est-à-dire $b = -\frac{(a-1)^{2}}{4}$ (frontière entre les deux régimes de diagonalisabilité), puis on
plante les trois points $M_{1},M_{2},M_{3}$ dont les coordonnées $(a,b)$ ont été lues en tête de partie.
**Rédaction.** Le plan $(a,b)$ se partage, d'après les questions 5 à 7, en :
— la droite $a = b$ : ensemble des $\left(a,b)$ tels que $M(a,b)$ n'est pas inversible;
— la parabole d'équation $b = -\frac{a - 1)^{2}}{4}$ (sommet $(1,0)$, ouverte vers le bas) : ensemble des $(a,b)$

tels que $\Delta(a,b) = 0$, c'est-à-dire (question 7.a) tels que $M(a,b)$ n'est diagonalisable ni dans
$\mathcal{M}_{2}(\mathbb{R})$ ni dans $\mathcal{M}_{2}(\mathbb{C})$;

— la région strictement au-dessus de cette parabole ( $\Delta(a,b) > 0$) : $M(a,b)$ diagonalisable dans
$\mathcal{M}_{2}(\mathbb{R})$ (et donc $\mathcal{M}_{2}(\mathbb{C})$);
— la région strictement en dessous ( $\Delta(a,b) < 0$) : $M(a,b)$ diagonalisable dans $\mathcal{M}_{2}(\mathbb{C})$ mais pas
dans $\mathcal{M}_{2}(\mathbb{R})$.

Pour les trois points : $M_{1} = (2,6)$ a $\Delta = 25 > 0$, situé au-dessus de la parabole, loin de la droite
$a = b$ (case $\mathbb{R}$ et $\mathbb{C}$). $M_{2} = (3,-2)$ a $\Delta = -4 < 0$, situé en dessous de la parabole (case $\mathbb{C}$ seulement).
$M_{3} = (5,-4)$ a $\Delta = 0$, exactement sur la parabole (vérification : $-\frac{(5-1)^{2}}{4} = -4$), cohérent avec la
non-diagonalisabilité trouvée en question 4.a. Aucun des trois points n'est sur la droite $a = b$ (leurs
trois matrices sont inversibles, de déterminants respectifs $-4$, $5$, $9$).

$b$

$M_{1}$

$a = b$ **(non inv.)**

**diag.** $\mathbb{R}$ **et** $\mathbb{C}$

$0 a$

$M_{2}$

$M_{3}$

$\Delta(a,b) = 0$ **diag.** $\mathbb{C}$ **seul.**

**Figure 1** – Plan $(a,b)$ : la parabole $b = -\frac{(a-1)^{2}}{4}$ (bleu) sépare la région où $M(a,b)$ est diagonalisable
dans $\mathbb{R}$ (vert, au-dessus) de celle où elle ne l'est que dans $\mathbb{C}$ (orange, en dessous); la droite $a = b$
(rouge tireté) est le lieu de non-inversibilité; $M_{1},M_{2},M_{3}$ sont placés à leurs coordonnées.

$\square$

**Commentaire du correcteur.** Le piège matériel de cette question (feuille de papier millimétré
à rendre séparément) est de perdre en rigueur ce qu'on gagne en liberté de tracé : la parabole doit
être positionnée avec son sommet exact en $(1,0)$ et son ouverture vers le bas justifiée par le signe
$-\frac{1}{4}$ devant $(a-1)^{2}$, pas dessinée « à main levée ». Deuxième piège : oublier que la droite $a = b$ et la
parabole se coupent en un unique point, $(-1,-1)$ (ici $\Delta(-1,-1) = (-1-1)^{2} +4(-1) = 4-4 = 0$),
qui appartient donc simultanément aux deux frontières.
## Partie B : Un couple de variables aléatoires

On pose $C = \frac{1}{12} \left(\left(121 121 211\right)\right)$, de coefficients $c_{i,j} = P(X = x_{i},Y = x_{j})$ pour $1 \leqslant i,j \leqslant 3$, avec

$x_{1} = -1$, $x_{2} = 0$, $x_{3} = 1$. On note $U = (1,1,1)^{\top}$ et $V = (x_{1},x_{2},x_{3})^{\top} = (-1,0,1)^{\top}$, et on confond
toute matrice de $\mathcal{M}_{1}(\mathbb{R})$ avec son unique coefficient.

**Question 1.(a)**

**Stratégie.** Le produit $CU$ somme chaque ligne de $C$ ; il s'agit de justifier que cette somme est
bien la loi marginale de $X$, par la formule des probabilités totales.
**Rédaction.** Pour $i \in \{1,2,3\}$, les événements $(Y = x_{1}),(Y = x_{2}),(Y = x_{3})$ forment un système
complet d'événements (ils sont deux à deux incompatibles et leur réunion est l'univers, puisque
$Y (\Omega) = \{x_{1},x_{2},x_{3}\}$). Par la formule des probabilités totales,

$P(X = x_{i}) = \sum_{j=1}^{3}P(X = x_{i},Y = x_{j}) = \sum_{j=1}^{3}c_{i,j}.$

Or $(CU)_{i} = \sum_{j=1}^{3} c_{i,j} \times 1 = \sum_{j=1}^{3} c_{i,j}$ : c'est exactement la même somme. Donc $CU$ est le vecteur
colonne des $P(X = x_{i})$, $i = 1,2,\left(3$. $\right) \left( \right)$
$1 + 1 + 2 4$
Numériquement : $CU = \frac{1}{12} \left(21 ++ 21 ++ 11\right) = \frac{1}{12} \left(53\right)$.

$P(X = -1) = \frac{1}{3}, P(X = 0) = \frac{5}{12}, P(X = 1) = \frac{1}{4}$

(on vérifie $\frac{1}{3} + \frac{5}{12} + \frac{1}{4} = \frac{4+5+3}{12} = 1$). $\square$

**Commentaire du correcteur.** La justification est le cœur de la question — un simple « $CU$
donne les sommes de lignes donc la loi de $X$ » sans invoquer la formule des probabilités totales
sur un système complet d'événements ne rapporterait rien sur une vraie copie, l'énoncé demandant
explicitement une justification « soigneuse ».

**Question 1.(b)**

**Stratégie.** On développe $V^{\top}(CU)$ en utilisant le résultat de la question précédente, puis on
reconnaît la définition de l'espérance.
**Rédaction.** D'après la question 1.(a), $CU = (P(X = x_{1}),P(X = x_{2}),P(X = x_{3}))^{\top}$, donc

$V^{\top}CU = \sum_{i=1}^{3}x_{i} P(X = x_{i}) = E(X)$

par définition de l'espérance d'une variable aléatoire discrète à valeurs finies. Numériquement,

$V^{\top}CU = (-1) \times \frac{1}{3} + 0 \times \frac{5}{12} + 1 \times \frac{1}{4} = -\frac{1}{3} + \frac{1}{4} = -\frac{4}{12} + \frac{3}{12} = -\frac{1}{12}.$

$E(X) = -\frac{1}{12}$

$\square$

**Commentaire du correcteur.** Aucun piège de fond ici, mais une vigilance de calcul : l'espérance est négative bien que $X$ prenne des valeurs symétriques $-1,0,1$, parce que la loi de $X$ n'est
pas symétrique (le poids $\frac{5}{12}$ sur $Y = 0$... plutôt $X = 0$ dépasse celui, $\frac{1}{4}$, sur $X = 1$).

**Question 2**

**Stratégie.** Argument symétrique de la question 1 en échangeant les rôles des lignes et des
colonnes : $U^{\top}C$ somme les colonnes de $C$, ce qui donne la loi de $Y$ , et $U^{\top}CV$ donne $E(Y )$.

**Rédaction.** Par symétrie du raisonnement de la question 1 (les lignes de $C$ deviennent les
colonnes), les produits matriciels demandés sont $U^{\top}C$ pour la loi de $Y$ et $U^{\top}CV$ pour $E(Y )$.
Numériquement,
$U^{\top}C = \frac{1}{12}(1 + 2 + 1, 1 + 2 + 1, 2 + 1 + 1) = \frac{1}{12}(4,4,4),$

$U^{\top}CV = \frac{1}{12}\bigl[(-1) \times 4 + 0 \times 4 + 1 \times 4\bigr] = \frac{1}{12} \times 0 = 0.$

$P(Y = -1) = P(Y = 0) = P(Y = 1) = \frac{1}{3}, E(Y ) = 0$

$\square$

**Commentaire du correcteur.** La loi de $Y$ est uniforme sur $\{-1,0,1\}$ : c'est une propriété
remarquable de cette matrice $C$ précise, pas un résultat général — il ne faut pas en tirer de conclusion
hâtive sur l'indépendance de $X$ et $Y$ (voir question 5), la symétrie d'une seule loi marginale ne dit
rien sur la loi conjointe.

**Question 3**

**Stratégie.** On développe $V^{\top}CV$ terme à terme pour reconnaître la définition de $E(XY )$, puis
on calcule.
**Rédaction.** En notant $CV = (\sum_{j} c_{i,j}x_{j})_{i}$, on a

$V^{\top}CV = \sum_{i=1}^{3}x_{i} \sum_{j=1}^{3}c_{i,j}x_{j} = \sum_{i=1 j=1}^{3 3}\sum x_{i}x_{j} P(X = x_{i},Y = x_{j}) = E(XY )$

par la formule de transfert appliquée au couple $(X,Y )$ et à la fonction $(u,v) \mapsto uv$. Calculons $CV$ :

$CV = \frac{1}{12} \left(\left(121 \times\times\times (\left(---111)\right) +++ 121 \times\times\times 000 +++ 112 \times\times\times 111\right)\right) = \frac{1}{12} \left(\left(-101\right)\right),$

puis
$V^{\top}CV = (-1) \times \frac{1}{12} + 0 \times \bigl( - \frac{1}{12}\bigr) + 1 \times 0 = -\frac{1}{12}.$

$V^{\top}CV = E(XY ) = -\frac{1}{12}$

$\square$

**Commentaire du correcteur.** La justification « c'est $E(XY )$ » doit être écrite explicitement
(formule de transfert, sommation double), pas laissée implicite : c'est exactement ce que demande
l'énoncé (« une justification est attendue »).

**Question 4**

**Stratégie.** On applique directement la formule de König-Huygens pour la covariance, avec les
valeurs déjà calculées.
**Rédaction.** Par définition, $Cov(X,Y ) = E(XY )-E(X)E(Y )$. D'après les questions 1.(b), 2 et
3, $E(X) = -\frac{1}{12}$, $E(Y ) = 0$, $E(XY ) = -\frac{1}{12}$, donc

$Cov(X,Y ) = -\frac{1}{12} - \bigl( - \frac{1}{12}\bigr) \times 0 = -\frac{1}{12}.$

$Cov(X,Y ) = -\frac{1}{12}$

$\square$

**Commentaire du correcteur.** Puisque $E(Y ) = 0$, on a ici $Cov(X,Y ) = E(XY )$ : piège
possible si l'on croit ce raccourci valable en général (il ne l'est que parce que $E(Y )$ est nul dans ce
cas précis, pas par une propriété générale de la covariance).

**Question 5**

**Stratégie.** Deux justifications indépendantes sont demandées : l'une via la covariance (question
4), l'autre par un contre-exemple direct sur la loi conjointe comparée au produit des lois marginales.
**Rédaction.** Première justification. Si $X$ et $Y$ étaient indépendantes, elles seraient en particulier
non corrélées, c'est-à-dire $Cov(X,Y ) = 0$. Or $Cov(X,Y ) = -\frac{1}{12} /= 0$ (question 4). Par contraposée,
$X$ et $Y$ ne sont pas indépendantes.
Seconde justification. Si $X$ et $Y$ étaient indépendantes, on aurait pour tout $(i,j)$, $P(X = x_{i},Y =$
$x_{j}) = P(X = x_{i})P(Y = x_{j})$. Or, pour $i = j = 1$ :

$P(X = -1,Y = -1) = c_{1,1} = \frac{1}{12}, P(X = -1)P(Y = -1) = \frac{1}{3} \times \frac{1}{3} = \frac{1}{9}.$

Comme $\frac{1}{12} /= \frac{1}{9}$ (au même dénominateur $36$ : $\frac{3}{36} /= \frac{4}{36}$), l'égalité requise par l'indépendance échoue
sur ce seul couple $(x_{1},x_{1})$.

$X$ et $Y$ ne sont pas indépendantes

$\square$

**Commentaire du correcteur.** Il faut bien produire deux arguments de nature différente comme
demandé, pas deux variantes du même calcul : la covariance non nulle est une condition nécessaire
violée (argument global), le contre-exemple ponctuel sur un couple de valeurs est une violation
directe de la définition (argument local). Se limiter à un seul des deux, même juste, ne répond qu'à
moitié à la question.

**Question 6**

**Stratégie.** La trace de $C$ additionne les termes diagonaux $c_{i,i} = P(X = Y = x_{i})$; on identifie
l'union disjointe qu'elle représente avant de calculer.
**Rédaction.** Les événements $(X = Y = x_{1})$, $(X = Y = x_{2})$, $(X = Y = x_{3})$ sont deux à deux
incompatibles, et leur réunion est exactement l'événement $(X = Y )$, car $X$ et $Y$ prennent toutes
deux leurs valeurs dans $\{x_{1},x_{2},x_{3}\}$ : si $X = Y$ , cette valeur commune est nécessairement l'un des
$x_{i}$. Donc
$P(X = Y ) = \sum_{i=1}^{3}P(X = x_{i},Y = x_{i}) = \sum_{i=1}^{3}c_{i,i} = tr(C).$

Numériquement, $tr(C) = \frac{c_{1,1} \cdot 12 + c_{2,2} \cdot 12 + c_{3,3} \cdot 12}{12} = \frac{1 + 2 + 1}{12} = \frac{4}{12} = \frac{1}{3}$.

$tr(C) = P(X = Y ) = \frac{1}{3}$

$\square$

**Commentaire du correcteur.** Attention à ne pas invoquer ici une formule de type $P(X =$
$Y ) = \sum_{k} P(X = k)P(Y = k)$ (valable uniquement si $X \perp\perp Y$ , cf. partie C question 2) : $X$ et $Y$ ne
sont pas indépendantes (question 5), donc seul le calcul direct par événements disjoints, mené cidessus, est valide. Le fait que la valeur numérique $\frac{1}{3}$ coïncide ici avec $\sum_{i} P(X = x_{i})P(Y = x_{i})$ est une
coïncidence propre à cette matrice $C$ (due à la loi de $Y$ uniforme), pas une preuve d'indépendance.

$0.4$
$)_{j} 0^{.33} 0^{.33} 0^{.33}$
$x$
$=$
$Y( 0.2$
$P$

$0$
-1 0 1
$x_{j}$ (valeur de $Y$ )

**Figure 2** – Loi marginale de $Y$ (question 2) : uniforme sur $\{-1,0,1\}$, propriété particulière à cette
matrice $C$ et non le signe d'une indépendance avec $X$.
## Partie C : Des variables aléatoires dans une matrice

On considère deux variables aléatoires $A,B$ et $M(A,B) = \bigl(A1 B1\bigr)$.

**Question 1.(a)**

**Stratégie.** D'après la question 5 de la partie A, $M(A,B)$ est inversible si et seulement si $A /= B$ ;
il suffit de reprendre le résultat de la partie B question 6.
**Rédaction.** On suppose ici $A = X$, $B = Y$ (variables de la partie B). Par la question 5 de la
partie A, $M(A,B)$ inversible $\Leftarrow\Rightarrow A /= B$, donc

$P\bigl(M(A,B)$ inversible $\bigr) = P(A /= B) = 1 - P(A = B) = 1 - tr(C) = 1 - \frac{1}{3} = \frac{2}{3}$

en utilisant la question 6 de la partie B.

$P\bigl(M(A,B)$ inversible $\bigr) = \frac{2}{3}$

$\square$

**Commentaire du correcteur.** Cette question est un pont explicite entre les parties A et B : la
reconnaître comme telle (plutôt que refaire le calcul de $P(A = B)$ à partir de zéro) évite un travail
redondant et sécurise la cohérence de la copie.

**Question 1.(b)**

**Stratégie.** D'après la question 7.(a) de la partie A, $M(a,b)$ n'est diagonalisable ni dans $\mathbb{R}$ ni
dans $\mathbb{C}$ exactement quand $\Delta(a,b) = 0$; il reste à repérer les couples $(a,b) \in \{-1,0,1\}^{2}$ annulant $\Delta$
et à sommer leurs probabilités via la matrice $C$.
**Rédaction.** D'après la partie A (questions 6 et 7.a), $M(A,B)$ n'est diagonalisable ni dans $\mathcal{M}_{2}(\mathbb{R})$
nvéirdifiaannst $\mathcal{M}(a_{2}-(\mathbb{C}1\right)_{2}$ si $=$ et$-$ s $4$ e $b$ ul:ement si $\Delta(A,B) = (A - 1)^{2} + 4B = 0$. Cherchons les $(a,b) \in \{-1,0,1\}^{2}$

— $a = -1$ : $(a - 1)^{2} = 4$, donc $b = -1$ : le couple $(-1,-1)$ convient.
—— $aa == 01$ :: $\left(aa -- 11\right)_{2}^{2} == 10$,, ddoonncc $bb == -0 :^{\frac{1}{4}}$ l $\in$ e$/$ c $\{$ o$-$ u $1$ p$,$ le $0,(11\},0$:$)$ acuocnuvniecnotu.ple.

Avec les notations de la matrice $C$ ( $x_{1} = -1,x_{2} = 0,x_{3} = 1$), ces deux couples correspondent à
$(X,Y ) = (x_{1},x_{1})$ et $(X,Y ) = (x_{3},x_{2})$, de probabilités $c_{1,1} = \frac{1}{12}$ et $c_{3,2} = \frac{1}{12}$. Ces deux événements
sont incompatibles, donc

$P\bigl(\Delta(A,B) = 0\bigr) = c_{1,1} + c_{3,2} = \frac{1}{12} + \frac{1}{12} = \frac{1}{6}.$

$P\bigl(M(A,B)$ non diagonalisable ni dans $\mathbb{R}$ ni dans $\mathbb{C}\bigr) = \frac{1}{6}$

$\square$

**Commentaire du correcteur.** Piège principal : oublier l'un des deux couples solutions (en
particulier $(1,0)$, moins immédiat que $(-1,-1)$), ou confondre les indices de ligne et de colonne
de $C$ en relisant la matrice — relire attentivement quel indice ( $i$ ou $j$) correspond à $X$ et lequel
correspond à $Y$ .

**Question 2**

**Stratégie.** $A = B$ se décompose comme une réunion dénombrable disjointe d'événements $(A =$
$k,B = k)$ pour $k$ parcourant $H$ ; l'indépendance transforme chaque probabilité jointe en produit.
**Rédaction.** Les événements $(A = k,B = k)$, pour $k \in H$, sont deux à deux incompatibles (si
$k /= k^{\prime}$, on ne peut avoir simultanément $A = k$ et $A = k^{\prime}$). Leur réunion est exactement l'événement
$(A = B)$ : en effet, si $\omega$ vérifie $A(\omega) = B(\omega)$, en posant $k = A(\omega) \in H$ (car $A$ est à valeurs dans $H$),
$\omega$ appartient à $(A = k,B = k)$; réciproquement tout élément de $(A = k,B = k)$ vérifie $A = B = k$.
Ainsi $(A = B) = \bigsqcup_{k\in H}(A = k,B = k)$ (réunion au plus dénombrable, disjointe)$.$

Par $\sigma$-additivité de $P$,
$P(A = B) = \sum_{k\in H} P(A = k,B = k).$

Enfin, par indépendance de $A$ et $B$, $P(A = k,B = k) = P(A = k)P(B = k)$ pour chaque $k$, d'où

$P(A = B) = \sum_{k\in H} P(A = k)P(B = k)$

$\square$

**Commentaire du correcteur.** Le point technique à ne pas escamoter est la justification du
caractère disjoint et de la réunion exacte (souvent bâclée), ainsi que la référence explicite à la $\sigma$additivité pour sommer sur un ensemble $H$ potentiellement infini (le programme autorise ce passage
aux sommes indexées sur une partie de $\mathbb{N}$ « sans soulever de difficulté », mais il faut néanmoins
l'invoquer).

**Question 3.(a)**

**Stratégie.** Rappel de cours pur sur la loi binomiale.
**Rédaction.** $A(\Omega) = \{0,1,...,n\}$ et, pour $k \in \{0,1,...,n\}$,

$P(A = k) = \bigl(nk\bigr)p^{k}(1 - p)^{n-k}$

$\square$

**Commentaire du correcteur.** Résultat de première année à restituer sans démonstration;
bien préciser l'univers-image $\{0,1,...,n\}$, souvent omis alors qu'il est explicitement demandé.

**Question 3.(b)**

**Stratégie.** Rappel de cours pur sur la loi géométrique.
**Rédaction.** $B(\Omega) = \mathbb{N}^{\star}$ et, pour $k \in \mathbb{N}^{\star}$,

$P(B = k) = r(1 - r)^{k-1}$

$\square$

**Commentaire du correcteur.** Convention du programme PT : la loi géométrique est définie
sur $\mathbb{N}^{\star}$ (rang du premier succès dans une suite illimitée d'épreuves de Bernoulli indépendantes de
paramètre $r$), pas sur $\mathbb{N}$ : une erreur d'indexation ici décale tout le calcul de la question suivante.

**Question 3.(c)**

**Stratégie.** $M(A,B)$ non inversible équivaut à $A = B$ (question 5, partie A); on applique la
formule de la question 2 avec $H = \mathbb{N}^{\star}\cap\{0,1,...,n\} = \{1,...,n\}$ (puisque $B \geqslant 1$ toujours, $A = B = 0$
est impossible), puis on reconnaît un binôme de Newton après factorisation.
**Rédaction.** D'après la question 5 (partie A), $M(A,B)$ non inversible $\Leftarrow\Rightarrow A = B$. Comme
$B(\Omega) = \mathbb{N}^{\star}$, la valeur commune ne peut être $0$; par la question 2 (avec $H = \{1,...,n\}$),

$P(A = B) = \sum_{k=1}^{n}P(A = k)P(B = k) = \sum_{k=1}^{n}\bigl(nk\bigr)p^{k}(1 - p)^{n-k} \times r(1 - r)^{k-1}.$

On factorise $\frac{r}{1 - r}$ (licite car $r \in]0,1[$, donc $1 - r /= 0$) :

$P(A = B) = \frac{r}{1 - r} \sum_{k=1}^{n}\bigl(nk\bigr)\bigl(p(1 - r)\bigr)^{k}(1 - p)^{n-k}.$

On complète la somme en $k = 0$ pour reconnaître un binôme de Newton, puis on retranche ce terme
ajouté (qui vaut $(1 - p)^{n}$) :

$\sum_{k=1}^{n}\bigl(nk\bigr)\bigl(p(1 - r)\bigr)^{k}(1 - p)^{n-k} = \Bigl[\sum_{k=0}^{n}\bigl(nk\bigr)\bigl(p(1 - r)\bigr)^{k}(1 - p)^{n-k}\Bigr] - (1 - p)^{n}$

$= \bigl(p(1 - r) + (1 - p)\bigr)^{n} - (1 - p)^{n}.$

Or $p(1 - r) + (1 - p) = p - pr + 1 - p = 1 - pr$. D'où

$P\bigl(M(A,B)$ non inversible $\bigr) = \frac{r}{1 - r}\Bigl[(1 - pr)^{n} - (1 - p)^{n}\Bigr]$

$\square$

**Commentaire du correcteur.** La difficulté est entièrement dans la manipulation algébrique
(compléter la somme en $k = 0$ pour faire apparaître un binôme de Newton) : il faut soigner la
parenthèse « on ajoute puis on retranche le terme $k = 0$ » plutôt que de sauter directement au
résultat, sous peine de perdre les points de méthode même si le résultat final est juste par ailleurs.

**Question 4.(a)**

**Stratégie.** Rappel de cours pur sur la loi de Poisson.
**Rédaction.** $A(\Omega) = \mathbb{N}$ et, pour $k \in \mathbb{N}$,

$P(A = k) = e^{-\lambda}\frac{\lambda^{k}}{k!}$

$\square$

**Commentaire du correcteur.** Restitution directe du programme, sans piège.

**Question 4.(b)**

**Stratégie.** On calcule la fonction génératrice de $A$, celle de $C$ (Poisson de paramètre $\mu$ également
puisque $C = -B$ suit $\mathcal{P}(\mu)$), puis on utilise l'indépendance et le théorème de caractérisation d'une
loi sur $\mathbb{N}$ par sa fonction génératrice.
**Rédaction.** Pour une variable aléatoire $Z \sim \mathcal{P}(\theta)$, la fonction génératrice est, pour $\vert t\vert \leqslant 1$,

$+\infty +\infty$
$G_{Z}(t) = E(t^{Z}) = \sum_{k=0}^{-\theta}e \frac{\theta^{k}}{k!}t^{k} = e\sum_{k=0}^{-\theta} \frac{(\theta t)^{k}}{k!} = e^{-\theta}e^{\theta t} = e^{\theta(t-1)}.$

Ici $A \sim \mathcal{P}(\lambda)$ et $C = -B \sim \mathcal{P}(\mu)$, donc $G_{A}(t) = e^{\lambda(t-1)}$ et $G_{C}(t) = e^{\mu(t-1)}$. Comme $C = -B$ est
fonction de $B$, l'indépendance de $A$ et $B$ entraîne celle de $A$ et $C$. Pour deux variables aléatoires
indépendantes à valeurs dans $\mathbb{N}$, la fonction génératrice de leur somme est le produit des fonctions
génératrices :

$G_{A+C}(t) = G_{A}(t)G_{C}(t) = e^{\lambda(t-1)}e^{\mu(t-1)} = e^{(\lambda+\mu)(t-1)} = G_{Z}(t)$ pour $Z \sim \mathcal{P}(\lambda + \mu).$

La loi d'une variable aléatoire à valeurs dans $\mathbb{N}$ étant caractérisée par sa fonction génératrice, on
conclut :
$A + C \sim \mathcal{P}(\lambda + \mu)$
$\square$

**Commentaire du correcteur.** Point à ne pas omettre : justifier que $A$ et $C = -B$ restent indépendantes (immédiat mais doit être écrit, car c'est cette indépendance qui autorise la factorisation
$G_{A+C} = G_{A} G_{C}$). Le calcul de $G_{A},G_{C}$ lui-même est un classique du programme (« les étudiants
doivent savoir calculer rapidement la fonction génératrice d'une variable [...] de Poisson »).

**Question 4.(c)**

**Stratégie.** $M(A,B)$ inversible $\Leftarrow\Rightarrow A /= B \Leftarrow\Rightarrow A /= -C \Leftarrow\Rightarrow A + C /= 0$; on applique la loi
de $A + C$ trouvée à la question précédente.
**Rédaction.** D'après la question 5 (partie A), $M(A,B)$ inversible $\Leftarrow\Rightarrow A /= B$. Comme $B = -C$,
cela équivaut à $A /= -C$, c'est-à-dire $A + C /= 0$. Or $A + C \sim \mathcal{P}(\lambda + \mu)$ (question précédente), donc
$P(A + C = 0) = e^{-(\lambda+\mu)}$. D'où

$P\bigl(M(A,B)$ inversible $\bigr) = 1 - e^{-(\lambda+\mu)}$

$\square$

**Commentaire du correcteur.** Question courte mais qui exige de bien retraduire $A /= B$ en
termes de $A+C$ via $B = -C$ : une confusion de signe ( $A-C /= 0$ au lieu de $A+C /= 0$) est l'erreur
la plus probable ici.

**Question 5**

**Stratégie.** On repart de $M(A,B)$ non inversible $\Leftarrow\Rightarrow A = B$ (question 5, partie A), avec cette
fois $A,B$ indépendantes de Poisson $(\lambda),(\mu)$; on applique directement la formule de la question 2
avec $H = \mathbb{N}$.

**Rédaction.** Par la question 5 de la partie A, $M(A,B)$ non inversible $\Leftarrow\Rightarrow A = B$. Par la
question 2 (avec $H = \mathbb{N} = A(\Omega) = B(\Omega)$),

$+\infty +\infty$
$P(A = B) = \sum_{k=0}^{+\infty}P(A = k)P(B = k) = \sum_{k=0}^{-\lambda}e \frac{\lambda^{k}}{k!} e^{-\mu}\frac{\mu^{k}}{k!} = e\sum_{k=0}^{-(\lambda+\mu)} \frac{(\lambda\mu)^{k}}{(k!)^{2}}.$

$P\bigl(M(A,B)$ non inversible $\bigr) = I = \sum_{k=0}^{+\infty} \frac{(\lambda\mu)^{k}}{(k!)^{2}}e^{-(\lambda+\mu)}$

$\square$

**Commentaire du correcteur.** La convergence de cette série ne fait aucun doute (série entière
en $\lambda\mu$ de rayon infini, comparable à $e^{\lambda\mu}$), mais il est prudent de le mentionner d'une phrase avant
de conclure, plutôt que de manipuler une somme infinie sans commentaire sur son existence.

**Question 6.(a)**

**Stratégie.** Pour $k \geqslant n+1$, on minore $(k!)^{2}$ par $(n+1)!k!$ (car $k! \geqslant (n+1)!$ dès que $k \geqslant n+1$), ce
qui fait apparaître, après factorisation, une série exponentielle tronquée majorée par $e^{\lambda\mu}$ tout entier.
**Rédaction.** Pour $k \geqslant n+1$, on a $k! \geqslant (n+1)!$ (le factoriel est croissant), donc $(k!)^{2} = k!\times k! \geqslant$
$(n + 1)! \times k!$, d'où, tous les termes étant positifs,

$\frac{(\lambda\mu)^{k}}{(k!)^{2}} \leqslant \frac{(\lambda\mu)^{k}}{(n + 1)!k!}.$

En sommant pour $k$ de $n + 1$ à $+\infty$ :

$R_{n} = e^{-(\lambda+\mu)} \sum_{k=n+1}^{+\infty} \frac{(\lambda\mu)^{k}}{(k!)^{2}} \leqslant \frac{e^{-(\lambda+\mu)}}{(n + 1)!} \sum_{k=n+1}^{+\infty} \frac{(\lambda\mu)^{k}}{k!} \leqslant \frac{e^{-(\lambda+\mu)}}{(n + 1)!} \sum_{k=0}^{+\infty} \frac{(\lambda\mu)^{k}}{k!} = \frac{e^{-(\lambda+\mu)} e^{\lambda\mu}}{(n + 1)!}.$

Comme $R_{n}$ est une somme de termes positifs, $\vert R_{n}\vert = R_{n}$, d'où

$\forall n \geqslant 0, \vert R_{n}\vert \leqslant \frac{1}{(n + 1)!}e^{\lambda\mu-(\lambda+\mu)}$

$\square$
**Commentaire du correcteur.** L'étape à ne pas sauter est la minoration $(k!)^{2} \geqslant (n + 1)!k!$
pour $k \geqslant n + 1$ : c'est elle qui permet de factoriser $(n + 1)!$ hors de la somme et de reconnaître
ensuite la série exponentielle complète $\sum_{k}(\lambda\mu)^{k}/k! = e^{\lambda\mu}$, en étendant la sommation de $n + 1$ à $0$
(majoration licite car tous les termes ajoutés sont positifs).

**Question 6.(b)**

**Stratégie.** On additionne les termes de la série de $I$ un par un tant que le majorant de la
question 6.(a) dépasse `eps`; dès qu'il lui devient inférieur ou égal, la somme partielle courante est
une valeur approchée de $I$ à `eps` près.

**Rédaction.**
```
from math import exp, factorial
```
`def val_app(eps):`
```
"""Renvoie une valeur approchee de I = P(M(A,B) non inversible) a eps
```

```
pres, en sommant les termes de la serie jusqu'a ce que le majorant
du reste (question 6.a) soit inferieur ou egal a eps."""
n = 0
S = exp(-(la + mu)) # somme partielle S_0 (terme k = 0)
majorant = exp(la * mu - (la + mu)) / factorial(n + 1) # majorant de |R_0|
while majorant > eps:
n = n + 1
S = S + (la * mu) ** n / factorial(n) ** 2 * exp(-(la + mu))
majorant = exp(la * mu - (la + mu)) / factorial(n + 1)
return S
```
$\square$

**Commentaire du correcteur.** Point de correction important : la boucle doit tester le **majorant**
de $R_{n}$ contre `eps`, pas $R_{n}$ lui-même (inconnu, c'est justement ce qu'on cherche à approcher) —
c'est tout l'intérêt de la question 6.(a). Ce code a été exécuté ( `la=1`, `mu=2`, `eps=1e-8`) et produit
$0,21171208...$, en accord au huitième chiffre avec une sommation directe de référence poussée à $60$
termes : l'algorithme converge bien vers $I$.

**Question 6.(c)**

**Stratégie.** Il suffit d'appeler la fonction avec le seuil demandé et d'afficher le résultat.
**Rédaction.**

`print(val_app(1e-5))`

$\square$

**Commentaire du correcteur.** Aucune difficulté; s'assurer seulement que le `print` porte bien
sur l'appel de la fonction `val_app`, et non sur une variable non définie.

**Question 7.(a)**

**Stratégie.** $J_{i}$ ne prend que les valeurs $0$ et $1$; il s'agit de reconnaître la loi de Bernoulli et
d'identifier son paramètre comme la probabilité de l'événement qu'ell $\bigl($ e indique. $\bigr)$
**Rédaction.** Par construction, $J_{i}(\Omega) = \{0,1\}$ et $P(J_{i} = 1) = P M(A,B)$ non inversible $= I$
(question 5). C'est la définition même de la loi de Bernoulli.

$J_{i} \sim \mathcal{B}(I)$

$\square$

**Commentaire du correcteur.** Bien nommer le paramètre : c'est $I$ elle-même, pas une estimation de $I$, qui est le paramètre exact de cette loi de Bernoulli (théorique).

**Question 7.(b)**

**Stratégie.** $K_{N}$ est une somme de $N$ variables de Bernoulli $(I)$ indépendantes (les simulations
sont indépendantes par hypothèse) : c'est la définition de la loi binomiale.
**Rédaction.** Les simulations étant indépendantes, $J_{1},...,J_{N}$ sont des variables aléatoires indépendantes et identiquement distribuées, de loi $\mathcal{B}(I)$ (question 7.a). Par définition, une somme de $N$
variables de Bernoulli indépendantes et de même paramètre suit une loi binomiale de paramètres $N$

et $I$ :
$K_{N} = \sum_{k=1}^{N}J_{k} \sim \mathcal{B}(N,I)$

$\square$

**Commentaire du correcteur.** La justification attendue ici est la définition même de la loi
binomiale comme somme de Bernoulli i.i.d. : il suffit de vérifier les hypothèses (indépendance, même
loi $\mathcal{B}(I)$) et de conclure, sans repasser par un calcul de loi terme à terme qui serait hors sujet.

**Question 7.(c)**

**Stratégie.** On utilise l'espérance et la variance connues de la loi binomiale, puis les propriétés
de linéarité (espérance) et d'homogénéité de degré 2 (variance) pour passer de $K_{N}$ à $K_{N} = \frac{1}{N}K_{N}$.

**Rédaction** mme $K_{N} \sim \mathcal{B}(N,I)$, $E(K_{N}) = NI$ et $V (K_{N}) = NI(1$ . Par linéarité de
$\frac{. Co}{K_{N}} 2 \frac{- I)}{K_{N}}$
l'espérance, $E( ) = \frac{1}{N}E(K_{N}) = I$. Par la relation $V (aX) = a V (X)$, $V ( ) = \frac{1}{N^{2}}V (K_{N}) =$
$\frac{I(1 - I)}{N}$.

$E(K_{N}) = I, V (K_{N}) = \frac{I(1 - I)}{N}$

$\square$

**Commentaire du correcteur.** Piège d'inattention classique : diviser la variance par $N$ au lieu
de $N^{2}$ en confondant la mise à l'échelle de l'espérance (facteur $\frac{1}{N}$) et celle de la variance (facteur
$\frac{1}{N^{2}}$).

**Question 7.(d)**

**Stratégie.** On applique l'inégalité de Bienaymé-Tchebychev à $K_{N}$, puis on majore $I(1 - I)$ par
$\frac{1}{4}$ (maximum de $x \mapsto x(1 - x)$ sur $[0,1]$, atteint en $x = \frac{1}{2}$).

**Rédaction.** L'inégalité de Bienaymé-Tchebychev appliquée à $K_{N}$, de moyenne $I$ et de variance
$\frac{I(1-I)}{N}$ (question précédente), donne pour tout $\epsilon > 0$ :

$P\bigl(\vert K_{N} - I\vert \geqslant \epsilon\bigr) \leqslant \frac{V (K_{N})}{\epsilon^{2}} = \frac{I(1 - I)}{N\epsilon^{2}}.$

Or $I \in [0,1]$ (c'est une probabilité), et la fonction $x \mapsto x(1 - x)$ sur $[0,1]$ est un trinôme du second
degré de racines $0$ et $1$, atteignant son maximum en son sommet $x = \frac{1}{2}$, valeur $\frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$ : donc
$I(1 - I) \leqslant \frac{1}{4}$ pour tout $I \in [0,1]$. D'où

$\forall\epsilon > 0, P\bigl(\vert K_{N} - I\vert \geqslant \epsilon\bigr) \leqslant \frac{1}{4N\epsilon^{2}}$

$\square$

**Commentaire du correcteur.** L'étape non triviale (et souvent bâclée) est la majoration $I(1-$
$I) \leqslant \frac{1}{4}$ : elle doit être justifiée (étude du trinôme ou inégalité arithmético-géométrique $I(1 - I) \leqslant$
$\bigl(\frac{I+(1-I)}{2}\bigr)^{2} = \frac{1}{4}$), pas seulement affirmée.

**Question 7.(e)**

**Stratégie.** On passe à l'événement complémentaire dans l'inégalité de la question précédente.

**Rédaction.** L'événement $\bigl(\vert K_{N} - I\vert < \epsilon\bigr)$ est le complémentaire de $\bigl(\vert K_{N} - I\vert \geqslant \epsilon\bigr)$, donc

$P\bigl(\vert K_{N} - I\vert < \epsilon\bigr) = 1 - P\bigl(\vert K_{N} - I\vert \geqslant \epsilon\bigr) \geqslant 1 - \frac{1}{4N\epsilon^{2}}$

p $P$ a $\bigl($ r $I$ la $\in$ q $[K$ uest$-$ ion $\epsilon;$ 7 $K$.(d). $+$ O $\epsilon$ r$]\bigr)\vert K\geqslant_{N}P-\bigl(\vert_{\frac{I\vert <}{K_{N}}}-\epsilon I\Leftarrow\vert \Rightarrow< \epsilon I\bigr)$. $\in$ D$]$' $K$ o $ù_{N} -\epsilon;K_{N} +\epsilon[\subset [K_{N} -\epsilon;K_{N} +\epsilon]$, donc a fortiori
$N N$

$\forall\epsilon > 0, P\bigl(I \in [K_{N} - \epsilon;K_{N} + \epsilon]\bigr) \geqslant 1 - \frac{1}{4N\epsilon^{2}}$

$\square$

**Commentaire du correcteur.** Bien noter l'inclusion large de l'intervalle fermé $[K_{N} -\epsilon;K_{N} +$
$\epsilon]$ dans le résultat demandé, alors que l'inégalité stricte apparaît naturellement dans le passage
au complémentaire : l'inclusion d'événements (intervalle ouvert dans l'intervalle fermé) permet ce
passage sans perte.

Question 7.(f)

**Stratégie.** On calcule $K_{N}$ à partir des données numériques, puis on applique l'inégalité de la
question 7.(e) pour les deux valeurs de $\epsilon$, en étant attentif au cas où le majorant du membre de
droite dépasse $1$ (information alors vide).
**Rédaction.** Ici $N = 100000$ et $K_{N} = 21357$, donc $K_{N} = \frac{21357}{100000} = 0,21357$.

Pour $\epsilon = 10^{-2}$ : $\frac{1}{4N\epsilon^{2}} = \frac{1}{4 \times 10^{5} \times 10^{-4}} = \frac{1}{40} = 0,025$. L'inégalité de la question 7.(e) donne

$P\bigl(I \in [0,20357; 0,22357]\bigr) \geqslant 1 - 0,025 = 0,975.$

Avec une confiance d'au moins $97,5\%$, $I$ appartient à l'intervalle $[0,204; 0,224]$ (arrondi au millième).
Pour $\epsilon = 10^{-3}$ : $\frac{1}{4N\epsilon^{2}} = \frac{1}{4 \times 10^{5} \times 10^{-6}} = \frac{1}{0,4} = 2,5$. L'inégalité donnerait $P\bigl(I \in$

$[\geqslant0,021>25-71;,05,$) $2$: $1$ **l** $4$**'** $5$ **in** $7]$ **é** $\bigr)$ **ga** $\geqslant$ **lité** $1$ **n**$-$ **e** $2$ **fo**$,5$ **urn** $=$ **it**$-$ **ic** $1$ **i**$,5$ **a**, **uc** c **u** e **n** q **e** u **i** i **nf** e **o** st **rm** tr **a** i **t** v **i** i **o** al **n** em **e** e **x** n **p** t **lo** v **it** ra **a** i **bl** ( **e** tosuutrelapproobsaitbioilnitédee $I$ st.

$\epsilon = 10^{-2} : I \in [0,204; 0,224]$ avec confiance $\geqslant 97,5\%; \epsilon = 10^{-3} :$ aucune information

$\square$

**Commentaire du correcteur.** Le point le plus important de cette question est de reconnaître
le second cas comme vide de sens, plutôt que d'écrire mécaniquement « $P(\cdot\cdot\cdot) \geqslant -1,5$ » sans
commentaire : une probabilité étant toujours positive, un minorant négatif ne dit rigoureusement
rien. C'est l'illustration numérique concrète de la faiblesse de l'inégalité de Bienaymé-Tchebychev
pour de petits $\epsilon$ à $N$ fixé — loin de l'estimation directe $I \approx 0,21171$ obtenue par le calcul exact de
la question 6.(b).
## Partie D : Un deuxième couple de variables aléatoires

Pour $n \in \mathbb{N}^{\star}$, $X,Y$ deux variables aléatoires avec $X(\Omega) = \{x_{1},...,x_{n}\}$, $Y (\Omega) = \{y_{1},...,y_{n}\}$, on
note $Q = (q_{i,j})_{1\leqslant i,j\leqslant n} \in \mathcal{M}_{n}(\mathbb{R})$ définie par $q_{i,j} = P(X = x_{i},Y = y_{j})$.

**Question 1.(a)**

**Stratégie.** On généralise l'argument de la partie B (question 1.a) : sous indépendance, chaque
ligne de $Q$ est la ligne de la précédente multipliée par un scalaire (le rapport des probabilités de $X$),
donc toutes les lignes sont colinéaires entre elles.
**Rédaction.** Sous l'hypothèse d'indépendance, $q_{i,j} = P(X = x_{i})P(Y = y_{j})$ pour tout $(i,j)$.
Notons $\alpha_{i} = P(X = x_{i}) > 0$ (par hypothèse) et $\beta_{j} = P(Y = y_{j})$; alors $Q = \alpha\beta^{\top}$ où $\alpha =$
$(\alpha_{1},...,\alpha_{n})^{\top}$ et $\beta = (\beta_{1},...,\beta_{n})^{\top}$ : la ligne $i$ de $Q$ est $\alpha_{i} \beta^{\top}$. Comme tous les $\alpha$ sont non nuls,
toutes les lignes de $Q$ sont colinéaires à la même ligne non nulle $\beta^{\top}$ (non nulle car $\sum_{j}^{i} \beta_{j} = 1 /= 0$) :

l'espace engendré par les lignes de $Q$ est de dimension $1$, donc $rang(Q) = 1$ (et $Q /= 0$ puisque $\beta /= 0$
et au moins un $\alpha_{i} /= 0$).
$rang(Q) = 1$
$\square$

**Commentaire du correcteur.** La partie B a traité l'exemple $n = 3$ avec $X \perp\perp Y$ ... en réalité
$X,Y$ n'y étaient pas indépendantes, mais la mécanique matricielle ( $CU$, $U^{\top}C$) se généralise ici sans
difficulté : c'est explicitement suggéré par l'énoncé de la partie D. Piège à éviter : oublier de justifier
que $\beta /= 0$ (sans quoi $Q$ serait la matrice nulle, de rang $0$, pas $1$).

**Question 1.(b)**

**Stratégie.** On applique le théorème du rang à $Q$ pour obtenir la dimension du noyau, qui est la
dimension du sous-espace propre associé à la valeur propre $0$.
**Rédaction.** Par le théorème du rang, $dimkerQ = n - rang(Q) = n - 1$. Comme $Q /= 0$,
$kerQ /= \mathbb{R}^{n}$, donc $Q$ n'est pas l'endomorphisme nul : le noyau non trivial ( $n - 1 \geqslant 0$, et même
$n - 1 \geqslant 1$ dès que $n \geqslant 2$) montre que $0$ est valeur propre de $Q$ dès que $n \geqslant 2$, de sous-espace propre
$kerQ$ de dimension exactement $n-1$. Comme la dimension d'un sous-espace propre est majorée par
la multiplicité de la valeur propre correspondante dans le polynôme caractéristique, la multiplicité
de la valeur propre $0$ est au moins $n - 1$. Le polynôme caractéristique étant de degré $n$, il reste au
plus une unique autre valeur propre (éventuellement confondue avec $0$), de multiplicité au plus $1$.

$0$ est valeur propre de $Q,$ de multiplicité $\geqslant n - 1 ;$
au plus une autre valeur propre, de multiplicité $\leqslant 1$

$\square$

**Commentaire du correcteur.** Il faut distinguer soigneusement multiplicité géométrique (dimension du sous-espace propre, ici exactement $n - 1$) et multiplicité algébrique (celle du polynôme
caractéristique, seulement minorée par $n - 1$ à ce stade) : la question 1.(c) precisera que ces deux
multiplicités coïncident bien ici.

**Question 1.(c)**

**Stratégie.** On explicite les deux facteurs $u = \alpha$ (probabilités de $X$, toutes strictement positives
par hypothèse) et $v = \beta$ (probabilités de $Y$ ), on montre que $tr(Q) = \beta^{\top}\alpha > 0$, ce qui fournit un
vecteur propre pour la valeur propre $tr(Q) /= 0$ hors du noyau, et on conclut par somme directe.
**Rédaction.** On a montré $Q = \alpha\beta^{\top}$ (question 1.a), avec $\alpha_{i} = P(X = x_{i}) > 0$ pour tout $i$ et
$\beta_{j} = P(Y = y_{j}) \geqslant 0$, $\sum_{j} \beta_{j} = 1$.
Trace strictement positive. $tr(Q) = \sum_{i=1}^{n} q_{i,i} = \sum_{i=1}^{n} \alpha_{i}\beta_{i}$. Chaque terme $\alpha_{i}\beta_{i}$ est positif ou nul;
comme $\sum_{i} \beta_{i} = 1 > 0$, il existe (au moins) un indice $i_{0}$ avec $\beta_{i0} > 0$, et pour cet indice $\alpha_{i0}\beta_{i0} > 0$
(car $\alpha_{i0} > 0$ par hypothèse). Donc $tr(Q) = \sum_{i} \alpha_{i}\beta_{i} > 0$.

Un vecteur propre hors du noyau. $Q\alpha = \alpha(\beta^{\top}\alpha) = tr(Q)\alpha$ (car $\beta^{\top}\alpha = \sum_{i} \beta_{i}\alpha_{i} = tr(Q)$, un
scalaire) : $\alpha$ est un vecteur propre de $Q$ pour la valeur propre $tr(Q)$. Comme $tr(Q) /= 0$ (ci-dessus)
et $\alpha /= 0$ (car tous les $\alpha_{i} > 0$), $\alpha \in/ kerQ$ : en effet, si $\alpha \in kerQ$, on aurait $Q\alpha = 0 = tr(Q)\alpha$, donc
$tr(Q) = 0$ (car $\alpha /= 0$), contredisant $tr(Q) > 0$.
Somme directe. $kerQ$ est de dimension $n - 1$ (question 1.b) et ne contient pas $Vect(\alpha)$ (droite,
(dpliremospedrniemssioepnnosu $1$ ior)n,lasdosv'naaclded $k$ ui $e$ rt $r$ ipo $Q$ rnon $\cap$ per $V$ net $e0c$:) $t\left(n$ e $\alpha$ t$-)$ le $=1)$ v $+\{$ e $0$ c $1$ t $\}$ e $=$ uetr $n$, $\alpha$)p.a(Ervnelcartéefuournrmispusraloenptdreuesnpedouibmrase $t$ en $r($ sd $Q$ ieo$)$ n $k$)s $e$,, $r$ o $kQ$ n $er$ o( $Q$ fbotri $\oplus$ men $V$ éte $e$ u $c$ dn $t$ e $($ e $\alpha$ vbe$)$ ac $=$ tseeu $\mathbb{R}$ d $r^{n}$ es

$\mathbb{R}^{n}$ constituée de vecteurs propres de $Q$.

$Q$ est diagonalisable, de valeurs propres $0 ($ multiplicité $n - 1)$ et $tr(Q) > 0 ($ multiplicité $1)$

$\square$

**Commentaire du correcteur.** C'est la question la plus délicate de la partie D : l'argument
décisif est que $tr(Q)$ est ici strictement positive (grâce à l'hypothèse $\forall i, P(X = x_{i}) /= 0$), ce qui
garantit que le vecteur propre $\alpha$ associé n'est pas dans le noyau. Sans cette hypothèse, l'argument
s'effondre — c'est précisément ce qu'exploite la question 1.(d) pour construire un contre-exemple.

**Question 1.(d)**

**Stratégie.** On cherche $Q = uv^{\top}$ non nulle avec $tr(Q) = v^{\top}u = 0$ (nécessairement rendu possible
en autorisant certains $u_{i} = 0$, ce que la question autorise en supprimant l'hypothèse $\forall i,P(X = x_{i}) /=$
$0$) : une telle matrice de rang $1$ est alors nilpotente non nulle, donc non diagonalisable.
**Rédaction.** Prenons $n = 4$ et $X(\Omega) = \{x_{1},x_{2},x_{3},x_{4}\}$, $Y (\Omega) = \{y_{1},y_{2},y_{3},y_{4}\}$ (valeurs distinctes
arbitraires), avec les lois marginales

$P(X = x_{1}) = 0, P(X = x_{2}) = \frac{1}{2}, P(X = x_{3}) = \frac{1}{2}, P(X = x_{4}) = 0,$

$P(Y = y_{1}) = \frac{1}{2}, P(Y = y_{2}) = 0, P(Y = y_{3}) = 0, P(Y = y_{4}) = \frac{1}{2},$

et $X,Y$ indépendantes, de sorte que $q_{i,j} = P(X = x_{i})P(Y = y_{j})$. Ni $X$ (elle prend les valeurs $x_{2}$ et
$x_{3}$ chacune avec probabilité $\frac{1}{2}$) ni $Y$ (valeurs $y_{1},y_{4}$, chacune $\frac{1}{2}$) ne sont constantes. On obtient

$\left(0 0 0 0\right)$
$Q = \left(\left(_{\frac{1}{4}}^{\frac{1}{4}} 00 00 \frac{1}{4}_{\frac{1}{4}}\right)\right),$

$0 0 0 0$

matrice dont la somme des coefficients vaut $1$ (loi conjointe valide), de rang $1$ (les lignes $2$ et $3$ sont
identiques et non nulles, les lignes $1$ et $4$ sont nulles) et de trace nulle : $tr(Q) = 0 + 0 + 0 + 0 = 0$.
Puisque $Q = \alpha\beta^{\top}$ avec $\alpha = (0, \frac{1}{2}, \frac{1}{2},0)^{\top}$, $\beta = (\frac{1}{2},0,0, \frac{1}{2})^{\top}$, on a $\beta^{\top}\alpha = 0 = tr(Q)$, donc
$Q^{2} = \alpha(\beta^{\top}\alpha)\beta^{\top} = 0$ : $Q$ est nilpotente. Or $Q /= 0$. Si $Q$ était diagonalisable, elle serait semblable
à une matrice diagonale $D$ avec $D^{2}$ semblable à $Q^{2} = 0$, donc $D^{2} = 0$, donc $D = 0$ (une matrice
diagonale de carré nul est nulle), donc $Q = 0$ : contradiction. Donc $Q$ n'est pas diagonalisable.

$Q$ (exemple ci-dessus, $n = 4)$ n'est pas diagonalisable

$\square$

**Commentaire du correcteur.** Le mécanisme profond de ce contre-exemple est que $tr(Q) =$
$\sum_{i} \alpha_{i}\beta_{i}$ peut s'annuler dès que les indices $i$ où $\alpha_{i} > 0$ et ceux où $\beta_{i} > 0$ sont disjoints — exactement
ce que l'hypothèse retirée ( $\forall i, P(X = x_{i}) /= 0$) interdisait à la question 1.(c). Piège à éviter :
proposer un exemple où $X$ ou $Y$ est en réalité constante (l'énoncé l'exclut explicitement) — ici les
deux variables prennent bien deux valeurs distinctes avec probabilité $\frac{1}{2}$ chacune.

**Question 2**

**Stratégie.** On généralise la construction de la question 1.(a) : rang $1$ signifie que $Q$ s'écrit comme
un produit extérieur $uv^{\top}$ de deux vecteurs colonnes; on détermine leurs signes grâce à la positivité
des coefficients de $Q$, puis on les renormalise par les sommes de lignes et de colonnes (qui sont les
lois marginales) pour retrouver exactement $q_{i,j} = P(X = x_{i})P(Y = y_{j})$.
**Rédaction.** Comme $rang(Q) = 1$, l'image de $Q$ est une droite vectorielle, engendrée par un
vecteur non nul $u = (u_{1},...,u_{n})^{\top}$. Pour chaque $j$, le vecteur colonne $Qe_{j}$ (où $e_{j}$ est le $j$-ième
vecteur de la base canonique) appartient à $Im(Q)$, donc s'écrit $Qe_{j} = v_{j}u$ pour un unique scalaire
$v_{j}$. Ainsi, pour tout $(i,j)$, $q_{i,j} = (Qe_{j})_{i} = v_{j} u_{i}$ : c'est-à-dire $Q = uv^{\top}$ avec $v = (v_{1},...,v_{n})^{\top} /= 0$
(car $Q /= 0$, $rang(Q) = 1$).
Signes. Il existe un indice $i_{0}$ avec $u_{i0} /= 0$ (car $u /= 0$); quitte à remplacer $(u,v)$ par $(-u,-v)$ (ce
qui laisse $Q = uv^{\top}$ inchangé), on peut supposer $u_{i0} > 0$. Pour tout $j$, $q_{i0,j} = u_{i0}v_{j} \geqslant 0$ (coefficient
de $Q$, qui est une probabilité) et $u_{i0} > 0$, donc $v_{j} \geqslant 0$ pour tout $j$. De même, il existe $j_{0}$ avec
$v_{j0} > 0$ (car $v /= 0$ et $v \geqslant 0$, donc au moins une coordonnée est strictement positive); pour tout $i$,
$q_{i,j0} = u_{i}v_{j0} \geqslant 0$ et $v_{j0} > 0$ donnent $u_{i} \geqslant 0$ pour tout $i$.

Renormalisation. Comme à la question 1.(a) de la partie B, en sommant sur $j$ : $\alpha := P(X =$
$x_{i}) = \sum_{j} q_{i,j} = u_{i} \sum_{j} v_{j} = u_{i} S$ où $S := \sum_{j} v_{j} \geqslant 0$. En sommant sur $i$ : $\sum_{i} \alpha = S \sum_{i}^{i}u = 1$, donc
$S /= 0$ (donc $S > 0$, car $S \geqslant 0$), d'où $u_{i} = \frac{\alpha_{i}}{S}$. De même $\beta_{j} := P(Y = y_{j}) = \sum_{i}^{i}q_{i,j} = v_{j} \sum_{i}^{i} u_{i} = v_{j}\cdot\frac{1}{S}$

(car $\sum_{i} u_{i} = \sum_{i} \alpha_{i}/S = 1/S$), d'où $v_{j} = \beta_{j} S$. Enfin,

$q_{i,j} = u_{i} v_{j} = \frac{\alpha_{i}}{S} \times \beta_{j} S = \alpha_{i}\beta_{j} = P(X = x_{i})P(Y = y_{j}).$

Cette égalité, valable pour tout $(i,j)$, est exactement la caractérisation de l'indépendance de $X$ et
$Y$ .
$rang(Q) = 1 =\Rightarrow X$ et $Y$ indépendantes
$\square$

**Commentaire du correcteur.** C'est la réciproque exacte de la question 1.(a), et la question la plus longue à rédiger proprement de la partie D : le point le plus souvent escamoté est
la détermination des signes de $u$ et $v$ (sans elle, on ne peut pas garantir $u,v \geqslant 0$ et donc pas
normaliser par des sommes de type « loi marginale »). La généralisation suggérée par l'énoncé («
généraliser sans démonstration certains résultats de la partie B ») porte précisément sur les identités
$\sum_{j} q_{i,j} = P(X = x_{i})$ et $\sum_{i} q_{i,j} = P(Y = y_{j})$, utilisées ici sans nouvelle preuve.
