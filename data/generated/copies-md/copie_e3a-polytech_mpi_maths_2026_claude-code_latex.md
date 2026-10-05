# Corrigé — Épreuve spécifique de Mathématiques, filière MPI

e3a Polytech, session 2026

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels
de la filière MPI (tronc commun MP2I/MPSI puis MP/MPI) : c'est une copie IA, pas un corrigé du
jury. Chaque commentaire signale les pièges intrinsèques de la question — hypothèse oubliée, cas
dégénéré, interversion non justifiée — et non une statistique ou une remarque de correction réelle.

**Thème et fil directeur.** Le sujet est composé de trois exercices indépendants, de longueur comparable. L'exercice 1 part d'un problème de probabilités discrètes (loi du nombre de résultats jamais
obtenus en $n$ épreuves indépendantes), calcule une espérance, puis en cherche le minimum sous
contrainte par deux voies complémentaires : l'analyse à plusieurs variables (gradient, matrice hessienne) et la convexité (inégalité de Jensen). Les questions préliminaires sur la matrice $J$ (tous
coefficients égaux à $1$) ne sont pas un hors-d'œuvre gratuit : elles fournissent exactement la matrice
hessienne rencontrée en fin d'exercice, et leur seul but est de préparer la preuve du caractère défini
positif de cette hessienne. L'exercice 2 construit, à partir d'une série de fonctions, la famille $(E_{k})_{k\geq1}$
— une construction classique liée à $\pi cot(\pi x)$ — et enchaîne dérivation terme à terme, relation de
récurrence, puis développement en série entière faisant apparaître la fonction $\zeta$ de Riemann : c'est
une progression strictement cumulative, où chaque question s'appuie sur la précédente. L'exercice 3
étudie la diagonalisabilité d'une matrice symétrique « en bordure » (« arrow matrix »), d'abord sur $\mathbb{R}$
où le caractère symétrique règle la question, puis sur $\mathbb{C}$ où il faut revenir au polynôme caractéristique
explicite.

**Carte stratégique.** Les trois exercices étant indépendants, l'ordre de traitement est libre; en voici
un raisonné, fondé sur la structure du sujet et non sur un barème (absent de ce document).
— **Exercice 3, partie 1 (** $\mathbb{K} = \mathbb{R}$**)** est le bloc le plus mécanique : rang, noyau, équation du second
degré, base de vecteurs propres — chaque question découle presque automatiquement de la
précédente si l'on garde la relation $Mx = \lambda x$ écrite composante par composante sous les yeux.
C'est le meilleur point d'entrée pour sécuriser des points sûrs en début d'épreuve.
— **Exercice 1** est auto-suffisant et bien architecturé : les questions 1 à 3 (convexité, Jensen, matrice
$J$) ne servent qu'à l'avant-dernière question (5.6.2) et à la dernière (5.6.3) — les repérer comme
telles évite de les traiter comme un exercice à part.
— **Exercice 2** est le plus long et le plus fragile : c'est une chaîne de dix questions où une erreur de
signe ou d'indice à la question 8 se répercute jusqu'à la question 10. Les questions 8 et 9 (identité
de sommation double, puis interversion des sommes) sont le point technique le plus exigeant du
sujet : elles méritent le temps de rédaction le plus long et la vérification la plus soigneuse des
hypothèses du théorème invoqué.
— **Exercice 3, partie 2 (** $\mathbb{K} = \mathbb{C}$**)** est courte (deux questions) mais conceptuelle : elle demande
de calculer explicitement le polynôme caractéristique (la symétrie réelle ne suffit plus) puis de
croiser multiplicités algébrique et géométrique. À traiter en fin de composition, au calme.

## Exercice 1

Questions préliminaires

**Question 1**

**Stratégie.** La convexité d'une fonction deux fois dérivable se lit sur le signe de sa dérivée seconde;
c'est la voie la plus directe ici, $\varphi$ étant polynomiale.
**Rédaction.** Soit $n \in \mathbb{N}$, $n \geq 2$. La fonction $\varphi : t \mapsto t^{n}$ est de classe $C^{2}$ sur $\mathbb{R}$ (fonction
polynomiale), donc en particulier sur $]0,1[$, avec
$\forall t \in]0,1[, \varphi^{\prime\prime}(t) = n(n - 1)t^{n-2}.$

Puisque $n \geq 2$, on a $n(n - 1) \geq 2 > 0$; et pour $t \in]0,1[$, $t > 0$ donc $t^{n-2} > 0$ (que $n - 2$ soit nul,
auquel cas $t^{n-2} = 1$, ou strictement positif). Ainsi $\varphi^{\prime\prime}(t) > 0$ pour tout $t \in]0,1[$ : $\varphi$ est (strictement)
convexe sur $]0,1[$.

$\varphi^{\prime\prime}(t) = n(n - 1)t^{n-2} > 0$ sur $]0,1[ =\Rightarrow \varphi$ convexe (strictement) sur $]0,1[$

$\square$

**Commentaire du correcteur.** Question de prise en main : l'écueil serait de ne vérifier la
convexité qu'en un point, ou d'oublier que $n \geq 2$ est indispensable (pour $n = 1$, $\varphi$ est affine,
ni strictement convexe ni concave). Noter dès ici le caractère strict de la convexité ( $\varphi^{\prime\prime} > 0$, pas
seulement $\geq 0$) : c'est ce qui servira à la question 5.6.3 pour obtenir un cas d'égalité.

**Question 2**

**Stratégie.** Il s'agit de recopier l'énoncé général de l'inégalité de Jensen pour une fonction
convexe, sans démonstration (elle est de cours).
**Rédaction.** Soit $\varphi$ une fonction convexe sur un intervalle $I$ de $\mathbb{R}$. Pour tout entier $m \geq 1$, tous
réels $t_{1},...,t_{m} \in I$ et tous réels $\lambda_{1},...,\lambda_{m} \in [0,1]$ tels que $\sum_{i=1}^{m} \lambda_{i} = 1$, l'inégalité de convexité de
Jensen s'écrit :
$\varphi \sum_{i=1}^{m}\lambda_{i}t_{i} \leq \sum_{i=1}^{m}\lambda_{i} \varphi(t_{i})$
$\Bigl( \Bigr)$

Appliquée à $\varphi : t \mapsto t^{n}$ sur $]0,1[$ (question 1), elle donne, pour tous $t_{1},...,t_{m} \in]0,1[$ et poids $(\lambda_{i})$
comme ci-dessus :
$\sum_{i=1}^{m}\lambda_{i}t_{i} \leq \sum_{i=1}^{m}\lambda_{i} t_{i} .$
$\Bigl( \Bigr)^{n} n$

$\square$

**Commentaire du correcteur.** Piège classique : inverser le sens de l'inégalité (il est correct
pour une fonction convexe, inversé pour une fonction concave), ou omettre la condition $\sum\lambda_{i} = 1$
sans laquelle l'énoncé n'a pas de sens. C'est cette forme, avec des poids égaux $\lambda_{i} = 1/r$, qui sera
réutilisée à la question 5.6.3.

**Question 3.1**

**Stratégie.** $J$ étant la matrice « tout à $1$ », $J^{2}$ se calcule directement et fait apparaître un multiple
de $J$ : c'est la voie la plus rapide vers un polynôme annulateur de degré $2$.
**Rédaction.** Soit $p \geq 2$ et $J = (1)_{1\leq i,j\leq p} \in \mathscr{M}_{p}(\mathbb{R})$. Pour tous $i,j \in \left[1,p\right]$,

$(J^{2})_{i,j} = \sum_{k=1}^{p}J_{i,k}J_{k,j} = \sum_{k=1}^{p}1 \times 1 = p = pJ_{i,j}.$

Donc $J^{2} = pJ$, soit $J^{2}-pJ = 0_{p}$. Le polynôme $X^{2}-pX = X(X-p)$, de degré $2$, est donc annulateur
de $J$.
$J^{2} = pJ$ i.e. $X(X - p)$ annule $J$

$\square$

**Commentaire du correcteur.** Attention à ne pas confondre $J^{2}$ (produit matriciel) avec le
carré terme à terme : chaque coefficient de $J^{2}$ est une somme de $p$ termes égaux à $1$, d'où le facteur
$p$. On vérifie a posteriori (question 3.2) que ce polynôme est en fait le polynôme minimal de $J$ :
comme $J /= 0$ et $J /= pI_{p}$, aucun polynôme de degré $1$ ne peut annuler $J$.

**Question 3.2**

**Stratégie.** Un polynôme annulateur contraint le spectre à être inclus dans l'ensemble de ses
racines : c'est le théorème à invoquer, sans recalculer les valeurs propres de $J$ directement.
**Rédaction.** Le polynôme $X(X - p)$ annule $J$ (question 3.1); toute valeur propre $\mu$ de $J$ est
donc racine de $X(X -p)$, c'est-à-dire $\mu \in \{0,p\}$. Si $Jv = \mu v$ avec $v /= 0$, alors $(I_{p} +J)v = (1+\mu)v$ :
les valeurs propres de $I_{p} + J$ sont donc de la forme $1 + \mu$ avec $\mu \in \{0,p\}$, soit

$Sp(I_{p} + J) \subset \{1, 1 + p\}$

$\square$

**Commentaire du correcteur.** Le raisonnement donne une inclusion du spectre dans $\{1,1+p\}$,
pas l'égalité des deux ensembles ni l'affirmation que les deux valeurs sont effectivement atteintes;
c'est suffisant pour la question 3.3; qui ne demande que le signe des valeurs propres possibles.

**Question 3.3**

**Stratégie.** $I_{p} + J$ est symétrique réelle; il suffit de vérifier que toute valeur propre possible,
trouvée en 3.2, est strictement positive.
**Rédaction.** La matrice $I_{p} + J$ est symétrique réelle : $I_{p}$ l'est, et $J$ l'est puisque $J_{i,j} = 1 = J_{j,i}$
pour tous $i,j$. D'après la question 3.2, ses valeurs propres appartiennent à $\{1, 1+p\}$. Or $p \geq 2$ donne
$1 > 0$ et $1 + p \geq 3 > 0$ : toutes les valeurs propres (quelles que soient celles réellement atteintes) de
$I_{p} +J$ sont strictement positives. Une matrice symétrique réelle dont toutes les valeurs propres sont
strictement positives est définie positive (dans une base orthonormée de vecteurs propres, $x^{T}(I_{p} +$
$J)x = \sum_{i} \mu_{i}\langle x,e_{i}\rangle^{2} > 0$ pour $x /= 0$). Donc

$I_{p} + J \in \mathscr{S}_{p}^{++}(\mathbb{R})$

$\square$

**Commentaire du correcteur.** On retiendra ce résultat sous cette forme précise : il sera invoqué
tel quel à la question 5.6.2 avec $p = r - 1$, sans qu'il soit besoin de refaire le calcul. Le piège serait
d'oublier de vérifier la symétrie (nécessaire pour parler de $\mathscr{S}_{p}^{++}$) avant de conclure sur le signe des
valeurs propres.

**Une expression de l'espérance de** $X$

On fixe $n \geq 2$, $r \geq 3$ entiers, une épreuve aléatoire à $r$ résultats $(\alpha_{j})_{j\in}\left[_{1,r}\right]$ de probabilités $(x_{j})_{j\in}\left[_{1,r}\right] \in$
$]0,1[^{r}$ (avec, puisqu'il s'agit des probabilités des $r$ issues d'une même épreuve, $\sum_{j=1}^{r} x_{j} = 1$), répétée
$n$ fois de façon indépendante. Pour $j \in \left[1,r\right]$, $X_{j} = 1$ si $\alpha_{j}$ n'est obtenu à aucune des $n$ épreuves,
$X_{j} = 0$ sinon; et $X$ est le nombre de résultats jamais obtenus.

**Question 4.1**

**Stratégie.** $X_{j}$ est à valeurs dans $\{0,1\}$ : c'est une variable de Bernoulli, il suffit de calculer
$\mathbb{P}(X_{j} = 1)$ en utilisant l'indépendance des $n$ épreuves.

**Rédaction.** Fixons $j \in \left[1,r\right]$. L'événement $(X_{j} = 1)$ signifie que $\alpha_{j}$ n'est obtenu à aucune des
$n$ épreuves indépendantes; à chaque épreuve, $\alpha_{j}$ n'est pas obtenu avec probabilité $1 - x_{j}$, et les
épreuves sont indépendantes, donc

$\mathbb{P}(X_{j} = 1) = (1 - x_{j})^{n}, \mathbb{P}(X_{j} = 0) = 1 - (1 - x_{j})^{n}.$

$X_{j} \hookleftarrow\rightarrow \mathcal{B}\bigl((1 - x_{j})^{n}\bigr)$

$\square$

**Commentaire du correcteur.** Bien identifier que $X_{j} = 1$ code l'absence de $\alpha_{j}$ (et non son
obtention) : une inversion ici fausserait toute la suite de l'exercice.

**Question 4.2**

**Stratégie.** $X$ compte le nombre d'indices $j$ pour lesquels $\alpha_{j}$ n'a jamais été obtenu, c'est-à-dire
le nombre de $X_{j}$ valant $1$ : c'est une somme d'indicatrices.
**Rédaction.** Par définition de $X$ (nombre de résultats jamais obtenus) et des $X_{j}$ (indicatrice de
« $\alpha_{j}$ jamais obtenu »),
$X = \sum_{j=1}^{r}X_{j}$

$\square$

**Commentaire du correcteur.** Aucune hypothèse d'indépendance entre les $X_{j}$ n'est utilisée ni
nécessaire ici (et de fait, les $X_{j}$ ne sont pas indépendants entre eux) : c'est une pure réécriture de
définitions.

**Question 4.3**

**Stratégie.** La linéarité de l'espérance permet de sommer les espérances des $X_{j}$ sans avoir besoin
de leur indépendance mutuelle.
**Rédaction.** Par linéarité de l'espérance (valable pour toute famille finie de variables aléatoires
réelles, indépendantes ou non) appliquée à $X = \sum_{j=1}^{r} X_{j}$ (question 4.2), puis la question 4.1 :

$\mathbb{E}(X) = \sum_{j=1}^{r}\mathbb{E}(X_{j}) = \sum_{j=1}^{r}(1 - x_{j})^{n}.$

$\mathbb{E}(X) = \sum_{j=1}^{r}(1 - x_{j})^{n}$

$\square$

**Commentaire du correcteur.** Le piège le plus fréquent sur ce type de question est de croire,
à tort, que la linéarité de l'espérance exige l'indépendance des variables sommées : ce n'est jamais
le cas, l'indépendance ne sert qu'au calcul de la loi d'une somme ou d'un produit, jamais à celui de
l'espérance d'une somme.

**Recherche du minimum de** $\mathbb{E}(X)$

On cherche à minimiser $f : (x_{1},...,x_{r}) \mapsto \sum_{j=1}^{r}(1-x_{j})^{n}$ sous la contrainte $\forall k, x_{k} > 0$ et $\sum_{j=1}^{r} x_{j} =$
$1$, et l'on pose

$U = \Bigl\{(x_{1},...,x_{r-1}) \in \mathbb{R}^{r-1} : \forall k \in \left[1,r - 1\right], x_{k} > 0$ et $\sum_{j=1}^{r-1}x_{j} < 1\Bigr\}.$

**Question 5.1**

**Stratégie.** Pour $r = 3$, $U$ est un sous-ensemble de $\mathbb{R}^{2}$ défini par trois inégalités strictes : un
triangle ouvert.
**Rédaction.** Pour $r = 3$, $U = \{(x_{1},x_{2}) \in \mathbb{R}^{2} : x_{1} > 0, x_{2} > 0, x_{1} + x_{2} < 1\}$ : c'est l'intérieur du
triangle de sommets $(0,0)$, $(1,0)$, $(0,1)$, bords exclus (représentés en tirets sur la figure).

$x_{2}$

$1$

$U$

$x_{1}$
$0 1$

**Figure 1** – Le domaine $U$ pour $r = 3$ : intérieur du triangle, frontière exclue (tirets).

$\square$

**Commentaire du correcteur.** La frontière (les trois tirets) n'appartient pas à $U$ : c'est essentiel, $U$ doit être ouvert pour que la question 5.4 (caractère $C^{2}$) et la recherche de points critiques
par annulation du gradient aient un sens.

**Question 5.2**

**Stratégie.** $U$ est une intersection finie d'ensembles définis par des inégalités strictes portant sur
des fonctions continues (coordonnées, somme) : ouverture immédiate; le caractère borné se lit en
majorant chaque coordonnée par $1$.
**Rédaction.** Ouvert. Pour $k \in \left[1,r - 1\right]$, l'application $(x_{1},...,x_{r-1}) \mapsto x_{k}$ est continue (projection), donc $\{x_{k} > 0\}$ est l'image réciproque de l'ouvert $]0,+\infty[$ : c'est un ouvert de $\mathbb{R}^{r-1}$. De même,
$(x_{1},...,x_{r-1}) \mapsto \sum_{j=1}^{r-1} x_{j}$ est continue (linéaire), donc $\{\sum x_{j} < 1\}$ est un ouvert. $U$ est l'intersection
de ces $r$ ouverts (les $r - 1$ demi-espaces et l'ouvert de la somme), donc $U$ est un ouvert de $\mathbb{R}^{r-1}$.

Borné. Soit $(x_{1},...,x_{r-1}) \in U$. Pour tout $k$, les autres coordonnées $x_{j}$ ( $j /= k$, $j \leq r - 1$) sont
strictement positives, donc $x_{k} < x_{k} + \sum_{j/=k} x_{j} = \sum_{j=1}^{r-1} x_{j} < 1$. Avec $x_{k} > 0$, on obtient $0 < x_{k} < 1$
pour tout $k$, donc $U \subset]0,1[^{r-1}$ : $U$ est borné.

$U$ est un ouvert borné de $\mathbb{R}^{r-1}$

$\square$

**Commentaire du correcteur.** Le point à ne pas expédier est la majoration $x_{k} < 1$ : elle utilise
la stricte positivité de toutes les autres coordonnées, pas seulement la contrainte globale $\sum x_{j} < 1$
prise isolément.

**Question 5.3**

**Stratégie.** On élimine $x_{r}$ grâce à la contrainte $\sum_{j=1}^{r} x_{j} = 1$ et on réinjecte dans $f$.

**Rédaction.** Sur $U$, posons $x_{r} = 1-\sum_{j=1}^{r-1} x_{j}$ (qui appartient bien à $]0,1[$ puisque $\sum_{j=1}^{r-1} x_{j} \in]0,1[$
sur $U$, d'après 5.2). Alors, pour $(x_{1},...,x_{r-1}) \in U$,

$h(x_{1},...,x_{r-1}) := \mathbb{E}(X) = \sum_{j=1}^{r-1}(1 - x_{j}) + (1 - x_{r}) = \sum_{j=1}^{r-1}(1 - x_{j}) + \sum_{j=1}^{r-1}x_{j} .$
$n n n \Bigl( \Bigr)^{n}$

$h(x_{1},...,x_{r-1}) = \sum_{j=1}^{r-1}(1 - x_{j}) + \sum_{j=1}^{r-1}x_{j}$
$n \Bigl( \Bigr)^{n}$

$\square$

**Commentaire du correcteur.** Ne pas oublier le terme d'indice $r$ : il ne disparaît pas, il se
réexprime seulement en fonction des $r - 1$ autres variables via $1 - x_{r} = \sum_{j=1}^{r-1} x_{j}$.

**Question 5.4**

**Stratégie.** $h$ est composée de la fonction polynomiale $t \mapsto t^{n}$ (donc $C^{\infty}$ sur $\mathbb{R}$ tout entier, sans
restriction de domaine) et d'applications affines : c'est immédiat.
**Réda** $\surd$ **ction.** La fonction $t \mapsto t^{n}$ est polynomiale, donc de classe $C^{\infty}$ sur $\mathbb{R}$ — à la différence
de $t \mapsto t$ ou $t \mapsto lnt$, elle ne pose aucune condition de signe sur son argument. Pour chaque
$j \in \left[1,r-1\right]$, les applications $(x_{1},...,x_{r-1}) \mapsto 1-x_{j}$ et $(x_{1},...,x_{r-1}) \mapsto \sum_{k=1}^{r-1} x_{k}$ sont affines, donc
$C^{\infty}$ sur $\mathbb{R}^{r-1}$. Par composition de fonctions $C^{\infty}$, $h$, somme de $r$ termes tous $C^{\infty}$ sur $\mathbb{R}^{r-1}$, est de
classe $C^{\infty}$ sur $\mathbb{R}^{r-1}$, donc en particulier de classe $C^{2}$ sur $U$.

$h \in C^{\infty}(\mathbb{R}^{r-1}) =\Rightarrow h \in C^{2}(U)$

$\square$

**Commentaire du correcteur.** Piège à éviter : chercher une restriction de domaine (comme on
le ferait pour $t^{1/2}$) alors qu'ici l'exposant $n$ est un entier naturel, donc $t \mapsto t^{n}$ est définie et lisse sur
$\mathbb{R}$ entier — la question ne demande $C^{2}$ que sur $U$ mais on a en fait bien mieux, $C^{\infty}$ sur $\mathbb{R}^{r-1}$ tout
entier.

**Question 5.5.1**

**Straté** $g_{n}$ **ie.** On dérive terme à terme la somme définissant $h$; seul le terme en $x_{j}$ isolé et le terme
en $\bigl(\sum x_{k}\bigr)$ (qui dépend de tous les $x_{i}$) contribuent à $\partial h/\partial x_{j}$.
**Rédaction.** Notons $s = \sum_{k=1}^{r-1} x_{k}$. Pour $j \in \left[1,r - 1\right]$ et $m = (x_{1},...,x_{r-1}) \in U$,

$\frac{\partial h}{\partial x_{j}}(m) = -n(1 - x_{j}) + ns = n s - (1 - x_{j}) .$
$n_{-1} n_{-1} \Bigl[ n_{-1} n_{-1}\Bigr]$

$\nabla h(m) j = n \sum_{k=1}^{r-1}x_{k} - (1 - x_{j})$
$\bigl( \bigr) \Bigl[\Bigl( \Bigr)^{n-1} n_{-1}\Bigr]$

$\square$

**Commentaire du correcteur.** Erreur fréquente : ne dériver que le terme $(1 - x_{j})^{n}$ et oublier
que $s = \sum_{k} x_{k}$ dépend elle aussi de $x_{j}$ (avec $\partial s/\partial x_{j} = 1$), donc que $s^{n}$ contribue au gradient pour
chaque $j$, pas seulement de manière globale.

**Question 5.5.2**

**Stratégie.** Annuler chaque coordonnée du gradient donne $(1 - x_{j})^{n-1} = s^{n-1}$ pour tout $j$ ;
comme $t \mapsto t$ est injective sur $\mathbb{R}_{+}$ (car $n - 1 \geq 1$), tous les $x_{j}$ ( $j \leq r - 1$) sont égaux, et la
contrainte $\sum^{n-1}x_{j} = 1$ fixe leur valeur commune.

**Rédaction.** Sur $U$, $s \in]0,1[$ et $1 - x_{j} \in]0,1[$ pour tout $j$ (question 5.2) : ce sont des réels
strictement positifs. L'application $t \mapsto t^{n-1}$ est strictement croissante sur $\mathbb{R}_{+}$ (car $n - 1 \geq 1$), donc
injective sur $\mathbb{R}_{+}$. Ainsi, $\nabla h(m) = 0$ équivaut à

$\forall j \in \left[1,r - 1\right], (1 - x_{j})^{n-1} = s^{n-1} \Leftarrow\Rightarrow 1 - x_{j} = s.$

Tous les $x_{j}$ ( $j \in \left[1,r - 1\right]$) sont donc égaux à une valeur commune $c = 1 - s$. Alors $s = \sum_{k=1}^{r-1} x_{k} =$
$(r - 1)c$, et $1 - c = s = (r - 1)c$ donne $1 = rc$, soit $c = 1/r$. Réciproquement, $x_{1} = \cdot\cdot\cdot = x_{r-1} = 1/r$
vérifie bien $s = (r - 1)/r = 1 - 1/r = 1 - x$ pour chaque $j$ : c'est un point critique, et le seul.
$\frac{j}{\Bigl( \Bigr) r_{-1}}$
$b = \frac{1}{r},..., \frac{1}{r} \in \mathbb{R}$ est l'unique point critique de $h$ sur $U$

$\square$
**Commentaire du correcteur.** L'injectivité de $t \mapsto t^{n-1}$ sur $\mathbb{R}_{+}$ (et non sur $\mathbb{R}$ tout entier, où
elle échouerait pour $n - 1$ pair) est le point technique à justifier explicitement, pas à admettre en
silence.

**Question 5.6.1**

**Stratégie.** On dérive une seconde fois l'expression de $\partial h/\partial x_{j}$ obtenue en 5.5.1; la structure de
la matrice hessienne va faire apparaître exactement la matrice $I_{r-1} + J_{r-1}$ de la question 3 — c'est
l'articulation de tout l'exercice.
**Rédaction.** En dérivant $\frac{\partial h}{\partial x_{j}} = ns^{n-1} - n(1 - x_{j})^{n-1}$ (avec $s = \sum_{k=1}^{r-1} x_{k}$) par rapport à $x_{i}$ :

$\frac{\partial^{2}h}{\partial x_{i}\partial x_{j}}(m) = n(n - 1)s^{n-2} + n(n - 1)(1 - x_{j})^{n-2} \delta_{i,j},$

où $\delta_{i,j} = 1$ si $i = j$, $0$ sinon (seul le terme $-n(1-x_{j})^{n-1}$ dépend de $x_{j}$ seul, donc ne contribue qu'à la
dérivée diagonale). Au point critique $b$ (question 5.5.2), $s = (r-1)/r$ et $1-x_{j} = 1-1/r = (r-1)/r = s$
pour tout $j$. En notant $A = n(n-1)\Bigl(\frac{r - 1}{r}\Bigr)^{n-2} > 0$ (car $n(n-1) > 0$ et $\bigl(\frac{r-1}{r}\bigr)^{n-2} > 0$), on obtient

$\frac{\partial^{2}h}{\partial x_{i}\partial x_{j}}(b) = A + A\delta_{i,j} = A(1 + \delta_{i,j}),$

c'est-à-dire, avec $p = r - 1 \geq 2$ (car $r \geq 3$),

$Hessh(b) = A(I_{p} + J_{p}), A = n(n - 1) \frac{r - 1}{r} > 0, p = r - 1$
$\Bigl( \Bigr)^{n-2}$

où $J_{p}$ est exactement la matrice de la question 3 (tous coefficients égaux à $1$). $\square$

**Commentaire du correcteur.** C'est le moment de reconnaître explicitement la matrice $I_{p}+J_{p}$
des questions préliminaires : c'est la clé de voûte de l'exercice, qui explique a posteriori pourquoi le
sujet a introduit $J$ dès la question 3. Une hessienne calculée juste mais non reconnue comme telle
prive la question 5.6.2 de son raccourci naturel.

**Question 5.6.2**

**Stratégie.** La question suggère explicitement de réutiliser une question préliminaire : c'est le
résultat 3.3 ( $I_{p} + J_{p}$ définie positive), combiné à la condition suffisante du second ordre pour un
minimum local (point critique + hessienne définie positive).
**Rédaction.** $A > 0$ (question 5.6.1) et $I_{p} + J_{p} \in \mathscr{S}_{p}^{++}(\mathbb{R})$ (question 3.3, avec $p = r - 1 \geq 2$ car
$r \geq 3$); un multiple par un scalaire strictement positif d'une matrice définie positive reste définie
positive (pour $x /= 0$, $x^{T}\bigl(A(I_{p} + J_{p})\bigr)x = Ax^{T}(I_{p} + J_{p})x > 0$). Donc $Hessh(b) = A(I_{p} + J_{p})$ est
définie positive. Or $b$ est un point critique de $h$ (question 5.5.2) et $h$ est $C^{2}$ sur $U$, ouvert (question
5.4, 5.2) : la condition suffisante du second ordre (point critique à hessienne définie positive) assure
que $b$ est un minimum local strict de $h$ sur $U$. Comme $h = \mathbb{E}(X)$ sur $U$ (question 5.3),

$\mathbb{E}(X)$ admet un minimum local (strict) pour $x_{1} = \cdot\cdot\cdot = x_{r} = \frac{1}{r}$

$\square$

**Commentaire du correcteur.** C'est l'aboutissement voulu par l'architecture du sujet : sans la
question 3.3 déjà acquise, il faudrait ici redémontrer que $I_{p} +J_{p}$ est définie positive — la reconnaître
comme telle est un gain de temps décisif.

**Question 5.6.3**

**Stratégie.** On applique l'inégalité de Jensen (question 2) à $\varphi : t \mapsto t^{n}$ (convexe stricte sur $]0,1[$,
question 1), avec des poids égaux $1/r$ et les points $u_{j} = 1 - x_{j} \in]0,1[$ : cela donne directement une
minoration globale de $\mathbb{E}(X)$, avec égalité si et seulement si tous les $u_{j}$ (donc tous les $x_{j}$) sont égaux.
**Rédaction.** Soit $(x_{1},...,x_{r}) \in]0,1[^{r}$ avec $\sum_{j=1}^{r} x_{j} = 1$. Posons $u_{j} = 1 - x_{j} \in]0,1[$ pour tout $j$.
D'après la question 2 (Jensen, appliquée avec $m = r$, $\lambda_{j} = 1/r$, $t_{j} = u_{j}$) :
$n r$
$\frac{1}{r} \sum_{j=1}^{r}u_{j} \leq \frac{1}{r} \sum_{j=1}^{n}u_{j} .$
$\Bigl( \Bigr)$

Or $\sum_{j=1}^{r} u_{j} = \sum_{j=1}^{r}(1 - x_{j}) = r - \sum_{j=1}^{r} x_{j} = r - 1$. D'où

$\frac{r - 1}{r} \leq \frac{1}{r} \sum_{j=1}^{r}(1 - x_{j}) = \frac{1}{r} \mathbb{E}(X),$
$\Bigl( \Bigr)^{n} n$

c'est-à-dire $n$
$\mathbb{E}(X) \geq r \frac{r - 1}{r} = r (r - 1) .$
$\Bigl( \Bigr) 1_{-n} n$

Cette minorati $o_{n}$ n est atteinte pour $x_{1} = \cdot\cdot\cdot = x_{r} = 1/r$ : en effet, dans ce cas, $\mathbb{E}(X) = r (1 -$
$1/r)^{n} = r\bigl(\frac{r-1}{r}\bigr)$ , exactement la borne ci-dessus. Réciproquement, $\varphi$ est strictement convexe sur $]0,1[$
(question 1) : l'égalité dans l'inégalité de Jensen pour une fonction strictement convexe équivaut à
l'égalité de tous les points pondérés, ici $u_{1} = \cdot\cdot\cdot = u_{r}$, c'est-à-dire $x_{1} = \cdot\cdot\cdot = x_{r}$ ; combiné à
$\sum x_{j} = 1$, cela impose $x_{1} = \cdot\cdot\cdot = x_{r} = 1/r$. Ainsi la borne $r^{1-n}(r - 1)^{n}$ n'est atteinte que dans ce
cas unique.
$\mathbb{E}(X)$ est minimale si et seulement si $x_{1} = \cdot\cdot\cdot = x_{r} = \frac{1}{r}$

$\square$

**Commentaire du correcteur.** Cette question dépasse la 5.6.2 : elle ne donne pas seulement
un minimum local, mais le minimum global sur tout le domaine de contrainte, sans recourir au calcul
différentiel — c'est la force de l'argument de convexité. Le point à ne pas bâcler est le cas d'égalité :
il exige la stricte convexité de $\varphi$ (acquise à la question 1), une convexité simplement large ne suffirait
qu'à l'inégalité, pas à l'unicité du minimiseur. Les deux résultats (5.6.2 et 5.6.3) ne se contredisent
pas : le second, plus fort, confirme et prolonge le premier.

## Exercice 2

**Question de cours**

**Question 1 (cours)**

**Rédaction.** Pour $x \in \mathbb{R}$, la série de Riemann $\sum_{n\geq1} \frac{1}{n^{x}}$ converge si et seulement si $x > 1$ (elle

diverge pour $x \leq 1$, en particulier au sens grossier pour $x \leq 0$ et vers $+\infty$ par comparaison à
l'intégrale de $t \mapsto t^{-x}$ pour $0 < x \leq 1$). Lorsque $x > 1$, on note $\zeta(x) = \sum_{n=1}^{+\infty} \frac{1}{n^{x}}$ sa somme.

$\sum_{n\geq1} \frac{1}{n^{x}}$ converge $\Leftarrow\Rightarrow x > 1$

$\square$

**Commentaire du correcteur.** Résultat de cours à restituer sans démonstration (l'énoncé le
précise) : seule la valeur du seuil ( $x = 1$, exclu) compte ici.

**Question 2 (cours)**

**Rédaction.** La série entière $\sum_{n\geq0} t^{n}$ converge si et seulement si $\vert t\vert < 1$, c'est-à-dire sur l'intervalle ouvert $] - 1,1[$ (rayon de convergence $1$), et sa somme y vaut $\frac{1}{1 - t}$ :

$+\infty$
$\forall t \in] - 1,1[, \sum_{n=0}^{n}t = \frac{1}{1 - t}$

$\square$

**Commentaire du correcteur.** Résultat de cours immédiat (série géométrique); il sera réutilisé,
avec $t = x/n$, à la question 7.

**Fonctions** $E_{k}$

On rappelle que pour $f$ infiniment dérivable sur une partie $I$ de $\mathbb{R}$ et $p \in \mathbb{N}$, $f^{(p)}$ désigne la dérivée
d'ordre $p$ (avec $f^{(0)} = f$). Pour $k \in \mathbb{N}^{\ast}$ et $x \in \mathbb{R} \backslash \mathbb{Z}$, on pose, lorsque cela existe :

$E_{1}(x) = \frac{1}{x} + \sum_{n=1}^{+\infty} \frac{1}{x - n} + \frac{1}{x + n} , E_{k}(x) = \frac{1}{x^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(x - n)^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(x + n)^{k}} (k \geq 2).$
$\Bigl( \Bigr)$

$x + 2$
$x - 2$
$x + 1$
$x - 1$

$\frac{x}{-3 -2 -1 0 1 2 3}$

**Figure 2** – Construction de $E_{k}(x)$ : chaque entier $n \geq 1$ contribue par la paire symétrique $(x -$
$n, x + n)$, jamais par un terme isolé.

**Question 3**

**Stratégie.** Le terme général regroupé $\frac{1}{x - n} + \frac{1}{x + n}$ se réduit au même dénominateur et se com-

pare à $1/n^{2}$ : c'est ce regroupement, imposé par l'écriture même de la série, qui rend la convergence
possible (chaque terme isolé $1/(x - n)$, lui, ne donnerait pas une série convergente).
**Rédaction.** Soit $x \in \mathbb{R} \backslash \mathbb{Z}$. Pour tout $n \geq 1$ tel que $n /= \pm x$ (ce qui est automatique dès que $n$
est un entier $\geq 1$ puisque $x \in/ \mathbb{Z}$), $x - n /= 0$ et $x + n /= 0$, et

$\frac{1}{x - n} + \frac{1}{x + n} = \frac{(x + n) + (x - n)}{(x - n)(x + n)} = \frac{2x}{x^{2} - n^{2}}.$

Or, à $x$ fixé, $\frac{2x}{x^{2} - n^{2}} \sim \frac{-2x}{n^{2}}$, terme général d'une série absolument convergente (comparaison
à la série de Riemann $\sum^{n\rightarrow+\infty}1/n^{2}$, convergente car exposant $2 > 1$, question 1). Donc, par comparaison

de séries à termes de signe constant pour $n$ assez grand (ou directement par équivalence de séries
absolument convergentes), la série $\sum_{n\geq1} \frac{1}{x - n} + \frac{1}{x + n}$ converge absolument. Ainsi $E_{1}(x) =$
$\Bigl( \Bigr)$

$\frac{1}{x} + \sum_{n=1}^{+\infty} \frac{1}{x - n} + \frac{1}{x + n}$ existe pour tout $x \in \mathbb{R} \backslash \mathbb{Z}$.
$\Bigl( \Bigr)$

$\frac{1}{x - n} + \frac{1}{x + n} = \frac{2x}{x^{2} - n^{2}} = O \frac{1}{n^{2}} =\Rightarrow E_{1}(x)$ existe $\forall x \in \mathbb{R} \backslash \mathbb{Z}$
$\Bigl( \Bigr)$

$\square$

**Commentaire du correcteur.** Le piège central de cette question — et de tout l'exercice —
est de vouloir étudier séparément $\sum1/(x - n)$ et $\sum1/(x + n)$ : chacune de ces deux séries diverge
(elles se comportent comme la série harmonique, à un décalage d'indice près). C'est seulement le
regroupement en une seule série, dont le terme général est la somme des deux, qui converge (et même
absolument). Toute manipulation ultérieure de $E_{1}$ devra respecter ce regroupement par paires, sous
peine de manipuler des quantités mal définies.

**Question 4.1**

**Stratégie.** Même principe de comparaison à une série de Riemann, mais ici chaque série (en
$1/(x - n)^{k}$ ou en $1/(x + n)^{k}$) converge séparément dès que $k \geq 2$, sans qu'il soit besoin de les
regrouper.
**Rédaction.** Soit $x \in \mathbb{R} \backslash \mathbb{Z}$ et $k \geq 2$. Pour $n \geq 1$, $x - n /= 0$ (car $x \in/ \mathbb{Z}$) et

$\vert\frac{1}{(x - n)^{k}}\vert = \frac{1}{\vert x - n\vert^{k}} n_{\rightarrow}\sim_{+\infty} \frac{1}{n^{k}}.$

Comme $k \geq 2 > 1$, $\sum_{n\geq1} 1/n^{k}$ converge (question 1), donc par équivalence de séries à termes positifs,
$\sum_{n\geq1} \vert1/(x - n)^{k}\vert$ converge : la série $\sum_{n\geq1} 1/(x - n)^{k}$ converge absolument. Le même argument,
avec $x + n /= 0$ et $\vert x + n\vert_{n\rightarrow}\sim_{\infty} n$, donne la convergence absolue de $\sum_{n\geq1} 1/(x + n)^{k}$.

$\sum_{n\geq1} \frac{1}{(x - n)^{k}}$ et $\sum_{n\geq1} \frac{1}{(x + n)^{k}}$ convergent absolument pour $k \geq 2$

$\square$

**Commentaire du correcteur.** Contrairement à la question 3 ( $k = 1$), aucun regroupement
n'est nécessaire dès que $k \geq 2$ : c'est exactement l'exposant $2$ qui fait passer d'une série harmonique
divergente à une série de Riemann convergente.

**Question 4.2**

**Stratégie.** $E_{k}(x)$ est somme d'une constante et de deux séries convergentes : son existence en
découle immédiatement.
**Rédaction.** D'après la question 4.1, pour $x \in \mathbb{R}\backslash\mathbb{Z}$ et $k \geq 2$, les deux séries $\sum_{n\geq1} 1/(x-n)^{k}$ et
$\sum_{n\geq1} 1/(x + n)^{k}$ convergent. Le terme $1/x^{k}$ est bien défini ( $x /= 0$ car $0 \in \mathbb{Z}$). Donc $E_{k}(x)$, somme
de ces trois termes, existe pour tout $x \in \mathbb{R} \backslash \mathbb{Z}$ et tout $k \geq 2$.

$E_{k}(x)$ existe pour tout $k \geq 2, x \in \mathbb{R} \backslash \mathbb{Z}$

$\square$

**Commentaire du correcteur.** Question de synthèse directe; aucune difficulté propre au-delà
de celle déjà réglée en 4.1.

**Question 5.1**

**Stratégie.** La périodicité s'établit sur les sommes partielles symétriques $S_{N}(x) =$
$\frac{1}{x^{k}} + \sum_{n=1}^{N} \frac{1}{(x - n)^{k}} + \frac{1}{(x + n)^{k}}$ — c'est la seule manipulation légitime tant que $k = 1$
$\Bigl( \Bigr)$

(où les séries séparées divergent); un décalage d'indice fait apparaître deux termes de bord qui
s'annulent à la limite.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$ et $x \in \mathbb{R} \backslash \mathbb{Z}$ tel que $x + 1 \in \mathbb{R} \backslash \mathbb{Z}$ (automatique, car $\mathbb{Z} + 1 = \mathbb{Z}$). Pour
$N \in \mathbb{N}^{\ast}$, posons
$S_{N}(x) = \frac{1}{x^{k}} + \sum_{n=1}^{N} \frac{1}{(x - n)^{k}} + \frac{1}{(x + n)^{k}} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow E_{k}(x)$
$\Bigl( \Bigr)$

(convergence établie aux questions 3 et 4.2). Alors, en substituant $x + 1$ à $x$ :

$S_{N}(x + 1) = \frac{1}{(x + 1)^{k}} + \sum_{n=1}^{N} \frac{1}{(x + 1 - n)^{k}} + \sum_{n=1}^{N} \frac{1}{(x + 1 + n)^{k}}.$

Dans la première somme, le changement d'indice $m = n - 1$ (bijection $\left[1,N\right] \rightarrow \left[0,N - 1\right]$)
donne $\sum_{n=1}^{N} \frac{1}{(x + 1 - n)^{k}} = \sum_{m=0}^{N-1} \frac{1}{(x - m)^{k}} = \frac{1}{x^{k}} + \sum_{m=1}^{N-1} \frac{1}{(x - m)^{k}} = \frac{1}{x^{k}} + \sum_{m=1}^{N} \frac{1}{(x - m)^{k}} -$

$\frac{1}{(x - N)^{k}}$. Dans la seconde, $m = n + 1$ (bijection $\left[1,N\right] \rightarrow \left[2,N + 1\right]$) donne $\sum_{n=1}^{N} \frac{1}{(x + 1 + n)^{k}} =$

$\sum_{m=2}^{N+1} \frac{1}{(x + m)^{k}} = \sum_{m=1}^{N} \frac{1}{(x + m)^{k}} - \frac{1}{(x + 1)^{k}} + \frac{1}{(x + N + 1)^{k}}$. En sommant ces deux réécritures

et le terme $1/(x + 1)^{k}$ :

$S_{N}(x+1) = \frac{1}{x^{k}}+\sum_{m=1}^{N} \frac{1}{(x - m)^{k}}+\frac{1}{(x + m)^{k}} -\frac{1}{(x - N)^{k}}+\frac{1}{(x + N + 1)^{k}} = S_{N}(x)-\frac{1}{(x - N)^{k}}+\frac{1}{(x + N + 1)^{k}}.$
$\Bigl( \Bigr)$

Quand $N \rightarrow +\infty$, $\frac{1}{(x - N)^{k}} \rightarrow 0$ et $\frac{1}{(x + N + 1)^{k}} \rightarrow 0$ (dénominateurs de module tendant vers

$+\infty$). Donc $S_{N}\left(x + 1) - S_{N}(x) \rightarrow 0$; comme $S_{N}(x) \rightarrow E_{k}(x)$ et $S_{N}(x + 1) \rightarrow E_{k}(x + 1)$, on obtient
$E_{k}(x + 1) = E_{k} x)$.
$\forall k \in \mathbb{N}^{\ast}, \forall x \in \mathbb{R} \backslash \mathbb{Z}, E_{k}(x + 1) = E_{k}(x)$

$\square$
**Commentaire du correcteur.** L'erreur à ne pas commettre est de scinder $\sum_{n=1}^{N} 1/(x+1-n)^{k}$
en deux séries infinies séparées avant de passer à la limite : pour $k = 1$, ces séries séparées divergent,

et l'argument ne serait valable que sur des sommes partielles finies, exactement comme rédigé cidessus. Pour $k \geq 2$, la convergence absolue (question 4.1) permettrait un raccourci (réindexation
terme à terme directe), mais la rédaction par sommes partielles reste valable uniformément en $k$ et
évite de distinguer les deux cas.

**Question 5.2**

**Stratégie.** On calcule $E_{k}(-x)$ en factorisant $(-1)^{k}$ dans chaque terme.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$ et $x \in \mathbb{R} \backslash \mathbb{Z}$ (donc $-x \in \mathbb{R} \backslash \mathbb{Z}$).

$E_{k}(-x) = \frac{1}{(-x)^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(-x - n)^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(-x + n)^{k}} = \frac{(-1)^{k}}{x^{k}} + \sum_{n=1}^{+\infty} \frac{(-1)^{k}}{(x + n)^{k}} + \sum_{n=1}^{+\infty} \frac{(-1)^{k}}{(x - n)^{k}}$

en écrivant $-x - n = -(x + n)$ et $-x + n = -(x - n)$. En factorisant $(-1)^{k}$ (licite, chaque série
étant convergente, cf. questions 3 et 4.2) :

$E_{k}(-x) = (-1) \frac{1}{x^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(x - n)^{k}} + \sum_{n=1}^{+\infty} \frac{1}{(x + n)^{k}} = (-1) E_{k}(x).$
$k\Bigl[ \Bigr] k$

$E_{k}(-x) = (-1)^{k}E_{k}(x)$ : $E_{k}$ paire si $k$ pair, impaire si $k$ impair.

$\square$

**Commentaire du correcteur.** La factorisation de $(-1)^{k}$ dans une somme infinie est ici légitime
terme à terme puisque chaque série concernée converge déjà (contrairement à la question 5.1, aucun
passage par les sommes partielles n'est nécessaire); le seul point à soigner est le réarrangement des
deux sommes en $n$ ($-x - n \leftrightarrow x + n$ et $-x + n \leftrightarrow x - n$), qui échange simplement leurs rôles sans
changer l'ensemble des termes sommés.

**Question 6.1**

**Stratégie.** On dérive terme à terme; la justification repose sur le théorème de dérivation terme
à terme d'une série de fonctions, dont l'hypothèse clé (convergence normale de la série des dérivées
sur tout compact) se vérifie par comparaison à une série de Riemann d'exposant $k + 1 \geq 2$.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. Posons, pour $x \in \mathbb{R} \backslash \mathbb{Z}$ et $n \geq 1$, $u_{n}(x) = \frac{1}{(x - n)^{k}} + \frac{1}{(x + n)^{k}}$, de

sorte que $E_{k}(x) = x^{-k} + \sum_{n\geq1} u_{n}(x)$. Chaque $u_{n}$ est de classe $C^{1}$ sur $\mathbb{R} \backslash \mathbb{Z}$, avec

$u_{n}^{\prime}(x) = -\frac{k}{(x - n)^{k+1}} - \frac{k}{(x + n)^{k+1}}.$

Soit $K$ un compact de $\mathbb{R} \backslash \mathbb{Z}$; $K$ est borné, disons $K \subset [-M,M]$, et il existe $n_{0} \in \mathbb{N}$ tel que pour
$n \geq n_{0}$ et $x \in K$, $\vert x - n\vert \geq n/2$ et $\vert x + n\vert \geq n/2$ (car $\vert x\vert \leq M$ fixe alors que $n \rightarrow +\infty$). Alors pour
$n \geq n_{0}$,
$sup \vert u_{n}(x)\vert \leq k \frac{2}{n} + k \frac{2}{n} = \frac{2^{k+2}k}{n^{k+1}}.$
$\prime \Bigl( \Bigr)^{k+1} \Bigl( \Bigr)^{k+1}$

$x\in K$
Comme $k + 1 \geq 2$, $\sum_{n\geq1} \frac{1}{n^{k+1}}$ converge (question 1) : la série des dérivées $\sum u_{n}^{\prime}$ converge nor-

malement, donc uniformément, sur tout compact de $\mathbb{R} \backslash \mathbb{Z}$. Par le théorème de dérivation terme à
terme (série de fonctions $C^{1}$, convergeant simplement — questions 3–4.2 — dont la série des dérivées
converge normalement sur tout compact), $E_{k}$ est de classe $C^{1}$ sur $\mathbb{R} \backslash \mathbb{Z}$ et

$+\infty$
$E_{k}(x) = -k x + \sum_{n=1}^{\prime}u_{n}(x) = -k \frac{1}{x^{k+1}} + \sum_{n=1}^{+\infty} \frac{1}{(x - n)^{k+1}} + \frac{1}{(x + n)^{k+1}} = -k E_{k+1}(x).$
$\prime -_{(k+1)} \Bigl[ \Bigl( \Bigr)\Bigr]$

$\forall x \in \mathbb{R} \backslash \mathbb{Z}, E_{k}^{\prime}(x) = -k E_{k+1}(x)$
$\square$

**Commentaire du correcteur.** Le nom exact du théorème et la vérification précise de ses
hypothèses (convergence simple de $\sum u_{n}$, classe $C^{1}$ des $u_{n}$, convergence normale sur tout compact
— pas nécessairement sur $\mathbb{R}\backslash\mathbb{Z}$ tout entier, où la convergence ne serait pas uniforme au voisinage des
entiers) sont ce qui distingue une copie qui « sait dériver terme à terme » d'une copie qui le justifie.
Noter que la relation vaut aussi pour $k = 1$ : $E_{1}^{\prime} = -E_{2}$, avec $E_{2}$ définie par une série absolument
convergente sans ambiguïté.

**Question 6.2**

**Stratégie.** Récurrence sur l'ordre de dérivation de $E_{1}$, en réappliquant la question 6.1 à chaque
étape.
**Rédaction.** Montrons par récurrence sur $p \in \mathbb{N}$ que $E_{1}$ est de classe $C^{p}$ sur $\mathbb{R} \backslash \mathbb{Z}$ et que
$(p) p$
$E_{1} = (-1) p!E_{p+1}$.
$(0) 0$
Initialisation ( $p = 0$) : $E_{1} = E_{1} = (-1) 0!E_{1}$, vrai.
$p (p) p$
Hérédité. Supposons $E_{1}$ de classe $C$ avec $E_{1} = (-1) p!E_{p+1}$. D'après la question 6.1 appliquée
$1 \prime (p) p$
à $k = p + 1$, $E_{p+1}$ est de classe $C$ sur $\mathbb{R} \backslash \mathbb{Z}$, avec $E_{p+1} = -(p + 1)E_{p+2}$. Donc $E_{1} = (-1) p!E_{p+1}$
est dérivable, c'est-à-dire $E_{1}$ est de classe $C^{p+1}$, et

$E_{1}^{(p+1)} = (-1)^{p}p!E_{p+1}^{\prime} = (-1)^{p}p! \times \bigl( - (p + 1)\bigr)E_{p+2} = (-1)^{p+1}(p + 1)!E_{p+2}.$

$p (p) p$
Ceci achève la récurrence : pour tout $p \in \mathbb{N}$, $E_{1}$ est $C$ et $E_{1} = (-1) p!E_{p+1}$. Comme ceci vaut
pour tout $p$, $E_{1}$ est de classe $C^{\infty}$ sur $\mathbb{R} \backslash \mathbb{Z}$. En posant $p = k - 1$ (pour $k \in \mathbb{N}^{\ast}$) :

$E_{1} = (-1) (k - 1)!E_{k} \Leftarrow\Rightarrow E_{k} = \frac{(-1)^{k-1}}{(k - 1)!} E_{1} .$
$(k-1) k-1 (k-1)$

Enfin, chaque $E_{k}$ ( $k \geq 1$) est, à une constante multiplicative près, une dérivée de la fonction $C^{\infty} E_{1}$
(d'ordre $k - 1$), donc $E$ elle-même est de classe $C^{\infty}$ sur $\mathbb{R} \backslash \mathbb{Z}$.
$\frac{k}{\ast \infty (k-1)}$
$\forall k \in \mathbb{N} , E_{k} \in C (\mathbb{R} \backslash \mathbb{Z}), E_{k} = \frac{(-1)^{k-1}}{(k - 1)!} E_{1}$

$\square$

**Commentaire du correcteur.** La récurrence porte sur l'ordre de dérivation, pas sur $k$ directement : c'est ce glissement d'indice ( $p \leftrightarrow k - 1$) qu'il faut mener sans erreur pour obtenir la formule
dans le bon sens (et non son inverse).

**Question 7**

**Stratégie.** $\sum_{k\geq0} x^{k}/n^{k+1}$ est, à un facteur $1/n$ près, une série géométrique de raison $x/n$ : on
applique directement la question 2.
**Rédaction.** Soit $x \in] - 1,1[$ et $n \in \mathbb{N}^{\ast}$. Alors
$\vert\frac{x}{n}\vert \leq \vert x\vert < 1$

(car $n \geq 1$). D'après la question 2, la série géométrique $\sum_{k\geq0}(x/n)^{k}$ converge, de somme $\frac{1}{1 - x/n} =$

$\frac{n}{n - x}$. Donc la série $\sum_{k\geq0} x^{k}/n^{k+1} = \frac{1}{n} \sum_{k\geq0}(x/n)^{k}$ converge, et

$\sum_{k=0}^{+\infty} \frac{x^{k}}{n^{k+1}} = \frac{1}{n} \times \frac{n}{n - x} = \frac{1}{n - x}.$

$\forall x \in] - 1,1[, \forall n \in \mathbb{N}^{\ast}, \sum_{k=0}^{+\infty} \frac{x^{k}}{n^{k+1}} = \frac{1}{n - x}$

$\square$

**Commentaire du correcteur.** Bien vérifier $n - x /= 0$ (ici $n \geq 1$ et $\vert x\vert < 1$ donnent $n - x \geq$
$n - 1 \geq 0$, avec égalité seulement possible si $n = 1$ et $x \rightarrow 1$, exclu puisque $x < 1$ strictement) : le
résultat est donc valable sans restriction sur $\mathbb{N}^{\ast}$ tout entier.

**Question 8**

**Stratégie.** On applique la question 7 deux fois, en $x$ puis en $-x$, on soustrait, et seuls les termes
de puissance impaire survivent (les pairs s'annulent); il ne reste plus qu'à sommer sur $n$.
**Rédaction.** Soit $x \in] - 1,1[$ (donc $-x \in] - 1,1[$ aussi). D'après la question 7 appliquée à $x$,
puis à $-x$, pour tout $n \geq 1$ :

$\frac{1}{n - x} = \sum_{k=0}^{+\infty} \frac{x^{k}}{n^{k+1}}, \frac{1}{n + x} = \frac{1}{n - (-x)} = \sum_{k=0}^{+\infty} \frac{(-x)^{k}}{n^{k+1}}.$

En soustrayant (licite, les deux séries convergent) :

$\frac{1}{n - x} - \frac{1}{n + x} = \sum_{k=0}^{+\infty} \frac{x^{k} - (-x)^{k}}{n^{k+1}} = \sum_{k=0}^{+\infty} \frac{\bigl(1 - (-1)^{k}\bigr)x^{k}}{n^{k+1}}.$

Or $1-(-1)^{k} = 0$ si $k$ est pair, et $= 2$ si $k$ est impair. En ne gardant que les indices impairs $k = 2s-1$
( $s \geq 1$) :
$\frac{1}{n - x} - \frac{1}{n + x} = \sum_{s=1}^{+\infty} \frac{2x^{2s-1}}{n^{2s}}.$

Cette égalité, valable pour chaque $n \geq 1$ fixé, se somme sur $n \geq 1$ (la série en $n$ du membre de
gauche existe, puisque $\frac{1}{n - x} - \frac{1}{n + x} = \frac{2x}{n^{2} - x^{2}} = O(1/n^{2})$ — même argument qu'à la question

3) :
$\sum_{n=1}^{+\infty} \frac{1}{n - x} - \frac{1}{n + x} = \sum_{n=1 s=1}^{+\infty +\infty}\sum \frac{2}{n^{2s}} x$
$\Bigl( \Bigr) 2_{s-1}$

$\square$

**Commentaire du correcteur.** À ce stade, aucune interversion de l'ordre de sommation n'est
nécessaire : on somme sur $n$ une égalité déjà établie pour chaque $n$, ce qui reproduit exactement la
double somme itérée « $n$ à l'extérieur, $s$ à l'intérieur » annoncée par l'énoncé. C'est l'étape suivante
(question 9) qui exigera d'échanger l'ordre des deux sommes — ne pas anticiper cette interversion
ici évite de invoquer un théorème hors de propos.

**Question 9**

**Stratégie.** La question 8 donne $\frac{1}{x} - E_{1}(x)$ comme une somme double itérée ( $n$ extérieur, $s$

intérieur); il faut l'échanger en « $s$ extérieur, $n$ intérieur » pour faire apparaître $\zeta(2s) = \sum_{n} 1/n^{2s}$.
L'outil est le théorème d'interversion des sommes pour une famille sommable (Fubini pour les séries
doubles), dont l'hypothèse à vérifier est la convergence de la somme double des valeurs absolues.

**Rédaction.** D'abord, relions le membre de gauche de la question 8 à $E_{1}$ : pour $n \geq 1$, $\frac{1}{n - x} =$

$-\frac{1}{x - n}$ et $\frac{1}{n + x} = \frac{1}{x + n}$, donc

$\sum_{n=1}^{+\infty} \frac{1}{n - x} - \frac{1}{n + x} = -\sum_{n=1}^{+\infty} \frac{1}{x - n} + \frac{1}{x + n} = - E_{1}(x) - \frac{1}{x} = \frac{1}{x} - E_{1}(x).$
$\Bigl( \Bigr) \Bigl( \Bigr) \bigl( \bigr)$

Ainsi, d'après la question 8,

$\frac{1}{x} - E_{1}(x) = \sum_{n=1 s=1}^{+\infty +\infty}\sum a_{n,s}, a_{n,s} = \frac{2}{n^{2s}} x^{2s-1}.$

Vérification de la sommabilité de la famille $(a_{n,s})_{n\geq1,s\geq1}$. Pour $s \geq 1$ fixé, $\sum_{n=1}^{+\infty}\vert a_{n,s}\vert =$

$+\infty$
$2\vert x\vert\sum_{n=1}^{2s-1} \frac{1}{n^{2s}} = 2\vert x\vert^{2s-1}\zeta(2s)$ (série convergente car $2s \geq 2 > 1$, question 1). Comme $\zeta$

est décroissante sur $]1,+\infty[$ (chaque terme $1/n^{2s}$ décroît quand $2s$ croît, pour $n \geq 2$), $\zeta(2s) \leq \zeta(2)$
pour tout $s \geq 1$. Donc

$\sum_{s=1 n=1}^{+\infty +\infty}\sum\vert a_{n,s}\vert = 2\sum_{s=1}^{+\infty}\vert x\vert^{2s-1}\zeta(2s) \leq 2\zeta(2)\sum_{s=1}^{+\infty}\vert x\vert^{2s-1} = 2\zeta(2) \frac{\vert x\vert}{1 - x^{2}} < +\infty$

(série géométrique de raison $x^{2} \in [0,1[$, sommée à partir de $s = 1$). La famille $(a_{n,s})$ est donc
sommable (absolument convergente en double somme).
Théorème invoqué : pour une famille sommable $(a_{n,s})_{(n,s)\in\mathbb{N}}\ast_{\times\mathbb{N}}\ast$, les deux sommes itérées
$\sum_{n} \sum_{s} a_{n,s}$ et $\sum_{s} \sum_{n} a_{n,s}$ existent et sont égales, toutes deux égales à la somme de la famille
(théorème de Fubini pour les séries doubles / sommation par paquets). Les hypothèses étant
vérifiées ci-dessus, on peut donc intervertir l'ordre de sommation :

$\frac{1}{x} - E_{1}(x) = \sum_{s=1 n=1}^{+\infty +\infty}\sum a_{n,s} = \sum_{s=1}^{+\infty}2x\sum_{n=1}^{2s-1} \frac{1}{n^{2s}} = 2\sum_{s=1}^{+\infty}\zeta(2s)x^{2s-1}.$
$+\infty$

D'où, pour $x \in] - 1,1[$, $x /= 0$ :

$E_{1}(x) = \frac{1}{x} - 2\sum_{s=1}^{+\infty}\zeta(2s)x^{2s-1}$

$\square$

**Commentaire du correcteur.** C'est la question la plus discriminante du sujet : la tentation
est d'intervertir les deux sommes de la question 8 sans justification, ce qui donne le bon résultat
par chance mais ne rapporte rien sans la vérification de sommabilité. Le point technique fin est de
majorer $\zeta(2s)$ uniformément en $s \geq 1$ (par $\zeta(2)$) avant de sommer en $s$ : sans cette majoration, la
convergence de $\sum_{s} \vert x\vert^{2s-1}\zeta(2s)$ resterait à établir séparément. Une vérification numérique directe
(calcul des deux membres pour une valeur de $x$ fixée, sommes tronquées à un grand rang) confirme
l'identité obtenue.

**Question 10**

**Stratégie.** On dérive $(k - 1)$ fois, terme à terme, la formule de la question 9 pour $E_{1}$, puis
on utilise la relation $E_{k} = \frac{(-1)^{k-1}}{(k - 1)!}E_{1}$ (question 6.2). La dérivation terme à terme d'une série
$(k-1)$

entière, à l'intérieur de son rayon de convergence, est licite à tout ordre.

**Rédaction.** La série entière $\sum_{s\geq1} \zeta(2s)x^{2s-1}$ a un rayon de convergence $R \geq 1$ : en effet $\zeta(2s) \rightarrow$
$1$ quand $s \rightarrow +\infty$ (chaque terme de la série définissant $\zeta(2s)$ au-delà du premier tend vers $0$), donc
$\zeta(2s)^{1/(2s-1)} \rightarrow 1$, et par la règle de Cauchy le rayon de convergence de $\sum\zeta(2s)x^{2s-1}$ vaut $1$ (la
convergence sur $] - 1,1[$ tout entier, déjà utilisée à la question 9, le confirme). Une série entière est
de classe $C^{\infty}$ à l'intérieur de son intervalle ouvert de convergence, et s'y dérive terme à terme à tout
ordre. Fixons $k \in \mathbb{N}^{\ast}$ et dérivons $(k - 1)$ fois, sur $] - 1,1[\backslash\{0\}$, l'égalité de la question 9 :

Pour le terme $1/x$ : $\frac{d^{k-1}}{dx^{k-1}}\bigl(x^{-1}\bigr) = (-1)^{k-1}(k - 1)!x^{-k}$ (formule usuelle de dérivation d'une

puissance négative).
Pour le terme $x^{2s-1}$ ( $s \geq 1$) : si $2s - 1 \geq k - 1$ (c'est-à-dire $2s \geq k$),

$\frac{d^{k-1}}{dx^{k-1}} x = (2s - 1)(2s - 2)\cdot\cdot\cdot(2s - k + 1)x = \frac{(2s - 1)!}{(2s - k)!} x = (k - 1)! x ,$
$\bigl( 2_{s-1}\bigr) 2_{s-k} 2_{s-k} \bigl(2s - 1\bigr) 2_{s-k}$
$k - 1$

et si $2s < k$, cette dérivée est nulle — ce que rend compte exactement la convention $\bigl(_{k-1}^{2s-1}\bigr) = 0$ si
$k - 1 > 2s - 1$ donnée par l'énoncé. Ainsi, en dérivant terme à terme (licite dans l'intervalle ouvert
de convergence) l'égalité $E_{1}(x) = \frac{1}{x} - 2\sum_{s\geq1} \zeta(2s)x^{2s-1}$ :

$E_{1} (x) = (-1) (k - 1)!x - 2(k - 1)!\sum_{s=1}^{+\infty}\zeta(2s) x .$
$(_{k-1)} k_{-1} -_{k} \bigl(2s - 1\bigr) 2_{s-k}$
$k - 1$

D'après la question 6.2, $E_{k} = \frac{(-1)^{k-1}}{(k - 1)!}E_{1}$ , donc
$(k-1)$

$E_{k}(x) = \frac{(-1)^{k-1}}{(k - 1)!} (-1) (k - 1)!x - 2(k - 1)!\sum_{s\geq1}\zeta(2s) x$
$\Bigl[ k_{-1} -_{k} \bigl(2s - 1\bigr) 2_{s-k}\Bigr]$
$k - 1$

$-_{k} +^{\infty} \bigl(2s - 1\bigr) 2_{s-k} +^{\infty} \bigl(2s - 1\bigr) 2_{s-k}$
$= x - 2(-1)\sum_{s=1}^{k-1}\zeta(2s) x = \frac{1}{x^{k}} + 2(-1)\sum_{s=1}^{k} \zeta(2s)x$
$k - 1 k - 1$

(en utilisant $-(-1)^{k-1} = (-1)^{k}$). Soit finalement :

$\ast +^{\infty} \bigl(2s - 1\bigr) 2_{s-k}$
$\forall k \in \mathbb{N} , \forall x \in] - 1,1[\backslash\{0\}, E_{k}(x) = \frac{1}{x^{k}} + 2(-1)\sum_{s=1}^{k} \zeta(2s)x$
$k - 1$

$\square$
**Commentaire du correcteur.** La convention $\bigl(_{p}^{m}\bigr) = 0$ si $p > m$ fournie par l'énoncé n'est
pas cosmétique : elle encode exactement le fait que la dérivée $(k - 1)$-ième d'un monôme de degré
strictement inférieur à $k - 1$ est nulle. Un test numérique (par exemple $k = 2$ : la formule redonne
$E_{2} = -E_{1}^{\prime}$ terme à terme, avec $\bigl(_{1}^{2s-1}\bigr) = 2s - 1$) confirme la cohérence de la formule obtenue avec la
relation de récurrence de la question 6.1.
## Exercice 3

Dans cet exercice, $\mathbb{K}$ désigne $\mathbb{R}$ ou $\mathbb{C}$, $n \geq 3$ entier. À tout $n$-uplet $(a_{1},...,a_{n}) \in \mathbb{K}^{\ast} \times \mathbb{K}^{n-1}$ (donc
$a_{1} /= 0$), on associe la matrice « en bordure »

$\left( 0 0 \cdot\cdot\cdot 0 a_{1} \right)$
$0 0 \cdot\cdot\cdot 0 a_{2}$
$\left($ .. .. .. .. $\right)$
$M =$ . . . . $\in \mathscr{M}_{n}(\mathbb{K}).$
$\left( 0 0 \cdot\cdot\cdot 0 a_{n-1}\right)$

$a_{1} a_{2} \cdot\cdot\cdot a_{n-1} a_{n}$

bloc nul $(n - 1) \times (n - 1)$

$0 0 0 a1$
$0 0 0 a2$
$0 0 0 a3$ dernière colonne $=$ dernière ligne

$a_{1} a_{2} a_{3} a_{n}$

**Figure 3** – Structure de $M$ : un bloc nul de taille $n - 1$, bordé par la dernière ligne et la dernière
colonne, égales et de coefficients $(a_{1},...,a_{n-1},a_{n})$ — $M$ est symétrique.

**1. Cas** $\mathbb{K} = \mathbb{R}$

**Question 1.1**

**Stratégie.** $M$ est symétrique réelle par construction; le théorème spectral conclut immédiatement, sans calcul.
**Rédaction.** Pour $i,j \in \left[1,n-1\right]$ distincts, $M_{i,j} = 0 = M_{j,i}$. Pour $i \in \left[1,n-1\right]$, $M_{i,n} = a_{i} = M_{n,i}$
(dernière colonne et dernière ligne coïncident par construction). Enfin $M_{n,n} = a_{n}$. Donc $M = M^{T}$ : $M$
est symétrique réelle. D'après le théorème spectral (toute matrice symétrique réelle est diagonalisable
en base orthonormée), $M$ est diagonalisable.

$M = M^{T} =\Rightarrow M$ diagonalisable (théorème spectral)

$\square$

**Commentaire du correcteur.** Le seul point à vérifier explicitement est l'égalité $M_{i,n} = M_{n,i}$
pour $i < n$ : c'est elle qui distingue $M$ d'une matrice « en bordure » quelconque (qui n'aurait aucune
raison d'être diagonalisable).

**Question 1.2**

**Stratégie.** Les $n - 1$ premières colonnes de $M$ sont toutes multiples du vecteur $e_{n}$ ; la dernière
colonne, elle, ne l'est pas puisque $a_{1} /= 0$. On en déduit le rang par un argument de dimension directe,
sans calcul de déterminant.
**Rédaction.** Notons $(e_{1},...,e_{n})$ la base canonique de $\mathbb{R}^{n}$ et $C_{1},...,C_{n}$ les colonnes de $M$. Pour
$j \in \left[1,n - 1\right]$, $C_{j} = a_{j} e_{n}$ (seule la dernière coordonnée est non nulle, égale à $a_{j}$) : ces colonnes sont
toutes colinéaires à $e_{n}$. La dernière colonne est $C_{n} = (a_{1},...,a_{n-1},a_{n})^{T}$ ; comme $a_{1} /= 0$, $C_{n}$ n'est
**pas** colinéaire à $e_{n}$ (sa première coordonnée $a_{1}$ est non nulle). Ainsi :
— $Vect(C_{1},...,C_{n}) \supset Vect(e_{n}, C_{n})$, et ces deux vecteurs sont indépendants (l'un colinéaire à $e_{n}$
seul, l'autre non), donc $rg(M) \geq 2$;
— réciproquement, $C_{1},...,C_{n-1}$ sont tous dans $Vect(e_{n})$ (dimension $1$) et $C_{n}$ ajoute au plus une
dimension, donc $rg(M) \leq 2$.

$rg(M) = 2$
$\square$

**Commentaire du correcteur.** C'est ici, et seulement ici, qu'intervient l'hypothèse $a_{1} /= 0$ :
sans elle, la dernière colonne pourrait redevenir colinéaire à $e_{n}$ (si tous les $a_{j}$, $j < n$, étaient nuls) et
le rang chuterait à $1$ voire $0$. Noter que le rang ne dépend d'aucune façon des valeurs de $a_{2},...,a_{n-1}$,
seulement de $a_{1} /= 0$.

**Question 1.3**

**Stratégie.** $rg(M) = 2 < n$ (car $n \geq 3$) donne $detM = 0$, donc $0$ est valeur propre; sa multiplicité s'obtient par le théorème du rang, la diagonalisabilité acquise en 1.1 assurant l'égalité des
multiplicités algébrique et géométrique.
**Rédaction.** D'après la question 1.2, $rg(M) = 2 < n$ (car $n \geq 3$), donc $M$ n'est pas inversible :
$detM = 0$, donc $0 \in Sp(M)$. Par le théorème du rang, $dimkerM = n - rg(M) = n - 2$. Comme
$M$ est diagonalisable (question 1.1), la multiplicité algébrique de la valeur propre $0$ est égale à sa
multiplicité géométrique $dimkerM$.

$0 \in Sp(M),$ multiplicité de $0$ égale à $n - 2$
$\square$

**Commentaire du correcteur.** L'égalité multiplicité algébrique = multiplicité géométrique
n'est pas automatique en général; elle découle ici spécifiquement de la diagonalisabilité de $M$ établie
en 1.1 — un rappel utile de cette dépendance évite de la présenter comme un fait gratuit.

**Question 1.4**

**Stratégie.** $M$ diagonalisable de taille $n$ avec la valeur propre $0$ de multiplicité exactement $n-2$ :
il reste, en sommant les multiplicités à $n$, exactement deux valeurs propres non nulles (comptées avec
multiplicité).
**Rédaction.** $M$ étant diagonalisable, la somme des multiplicités algébriques de ses valeurs propres
vaut $n$ (taille de la matrice). La valeur propre $0$ a multiplicité exactement $n-2$ (question 1.3, ni plus
ni moins car $dimkerM = n-2$ exactement). Les valeurs propres restantes, non nulles par définition
de ce complément, ont donc une multiplicité totale $n - (n - 2) = 2$ : il existe donc exactement deux
valeurs propres non nulles, comptées avec multiplicité (éventuellement confondues), que l'on note $\lambda_{1}$
et $\lambda_{2}$.

$M$ possède exactement deux valeurs propres non nulles $\lambda_{1},\lambda_{2}$ (comptées avec multiplicité)
$\square$

**Commentaire du correcteur.** Le raisonnement utilise crucialement que la multiplicité de $0$ est
exactement $n - 2$ (pas seulement $\geq n - 2$) : c'est bien ce qu'a établi la question 1.3 via le théorème
du rang, valable précisément parce que $M$ est diagonalisable.

**Question 1.5**

**Stratégie.** On résout directement $Mx = 0$ ligne par ligne : les $n - 1$ premières lignes forcent
$x_{n} = 0$ (car $a_{1} /= 0$), et la dernière ligne devient une unique équation linéaire sur les $n-1$ premières
coordonnées.
**Rédaction.** Soit $x = (x_{1},...,x_{n}) \in \mathbb{R}^{n}$. Pour $i \in \left[1,n - 1\right]$, la $i$-ième ligne de $Mx = 0$
s'écrit $a_{i}x_{n} = 0$. Comme $a_{1} /= 0$, cela impose $x_{n} = 0$ (dès $i = 1$; les autres lignes, $i \geq 2$, sont alors
automatiquement satisfaites, que $a_{i}$ soit nul ou non). La dernière ligne s'écrit $\sum_{j=1}^{n-1} a_{j}x_{j} +a_{n}x_{n} = 0$,
soit, avec $x_{n} = 0$ : $\sum_{j=1}^{n-1} a_{j}x_{j} = 0$. Donc

$kerM = x \in \mathbb{R} : x_{n} = 0, \sum_{j=1}^{n-1}a_{j}x_{j} = 0 .$
$\Bigl\{ n \Bigr\}$

Puisque $a_{1} /= 0$, on paramètre par $x_{2},...,x_{n-1}$ libres et $x_{1} = -\frac{1}{a_{1}} \sum_{j=2}^{n-1} a_{j}x_{j}$ : une base de $kerM$

(de dimension $n - 2$, conforme à la question 1.3) est donnée par les $n - 2$ vecteurs
$v_{k} = -\frac{a_{k}}{a_{1}} e_{1} + e_{k} (k = 2,...,n - 1),$

c'est-à-dire $v_{k} = ( -\{ a\}_{k}\{/a\}_{1} ,0,...,0, \{\}1\{\} ,0,...,0, \{\}0\{\} )$. Ces $n - 2$ vecteurs sont clairement indé-
$k$-ième $n$-ième
$1$ ère coord.
pendants (chacun porte un $1$ dans une coordonnée $k \in \left[2,n - 1\right]$ qu'aucun autre ne partage).

$kerM = Vect\bigl(v_{2},...,v_{n-1}\bigr), v_{k} = -\frac{a_{k}}{a_{1}}e_{1} + e_{k}$

$\square$

**Commentaire du correcteur.** Le cas $n = 3$ est le plus resserré : un seul vecteur de base,
$v_{2} = (-a_{2}/a_{1}, 1, 0)$ — vérifier que la formule générale s'y réduit correctement évite une erreur
d'indice pour les petites valeurs de $n$.

**Question 1.6**

**Stratégie.** On écrit $MX = \lambda X$ composante par composante : les $n-1$ premières lignes expriment
chaque $x_{i}$ ( $i < n$) en fonction de $x_{n}$ (car $\lambda /= 0$), qu'on réinjecte dans la dernière ligne pour obtenir
une équation du second degré en $\lambda$.
**Rédaction.** Soit $\lambda \in \mathbb{R}^{\ast}$ et $X = (x_{1},...,x_{n}) /= 0$ tel que $MX = \lambda X$. Pour $i \in \left[1,n - 1\right]$, la
$i$-ième ligne donne $a_{i}x_{n} = \lambda x_{i}$, soit, puisque $\lambda /= 0$,

$x_{i} = \frac{a_{i}x_{n}}{\lambda} (i = 1,...,n - 1).$

Si $x_{n} = 0$, alors tous les $x_{i}$ ( $i < n$) seraient nuls aussi d'après cette relation, donc $X = 0$, exclu.
Donc $x_{n} /= 0$. La dernière ligne de $MX = \lambda X$ s'écrit $\sum_{j=1}^{n-1} a_{j}x_{j} + a_{n}x_{n} = \lambda x_{n}$ ; en substituant
$x_{j} = a_{j}x_{n}/\lambda$ :

$n-1$
$\sum_{j=1}^{n-1}a_{j} \cdot \frac{a_{j}x_{n}}{\lambda} + a_{n}x_{n} = \lambda x_{n} \Leftarrow\Rightarrow x_{n} \frac{1}{\lambda} \sum_{j=1}^{2}a_{j} + a_{n} - \lambda = 0.$
$\Bigl[ \Bigr]$

Comme $x_{n} /= 0$, le crochet est nul; en multipliant par $\lambda /= 0$ :

$n-1 n-1$
$\sum_{j=1}^{2}a_{j} + a_{n}\lambda - \lambda^{2} = 0,$ soit $\lambda^{2} - \lambda a_{n} - \sum_{j=1}^{2}a_{j} = 0.$

Les deux valeurs propres non nulles $\lambda_{1},\lambda_{2}$ (question 1.4) sont donc racines de cette équation du
second degré (qui en a au plus deux) :

$n-1$
$\lambda_{1},\lambda_{2}$ sont solutions de $\lambda^{2} - \lambda a_{n} - \sum_{j=1}^{2}a_{j} = 0$

$\square$
**Commentaire du correcteur.** Le discriminant de cette équation vaut $\Delta = a^{2} 4\sum_{j=1}^{n-1} a_{j}^{2} \geq$
$4a_{1}^{2} > 0$ (strictement, car $a_{1} /= 0$) : dans le cas réel, les deux racines $\lambda_{1,2} = \bigl(a_{n} \pm \surd^{\frac{n +}{\Delta}}\bigr)/2$ sont donc

toujours distinctes. Ce point, non demandé explicitement ici, éclaire la question 1.7 : les deux espaces
propres associés seront chacun de dimension $1$.

**Question 1.7**

**Stratégie.** L'analyse de la question 1.6 fournit, pour chaque $\lambda_{i}$ non nul, la forme d'un vecteur
propre associé; il suffit de choisir $x_{n} = \lambda_{i}$ pour obtenir une expression sans dénominateur.

**Rédaction.** D'après la question 1.6, pour $\lambda \in \{\lambda_{1},\lambda_{2}\}$ (non nuls), tout vecteur propre associé
vérifie $x_{i} = a_{i}x_{n}/\lambda$ pour $i \in \left[1,n - 1\right]$ et $x_{n} /= 0$. En choisissant $x_{n} = \lambda$ (choix licite, $\lambda /= 0$), on
obtient $x_{i} = a_{i}$ pour $i < n$, soit le vecteur

$w = (a_{1},...,a_{n-1},\lambda).$

Vérifions $Mw = \lambda w$ : pour $i < n$, $(Mw)_{i} = a_{i}\lambda = \lambda a_{i} = \lambda w_{i}$ (bien); et $(Mw)_{n} = \sum_{j=1}^{n-1} a_{j}^{2} + a_{n}\lambda$,
qui vaut $\lambda^{2}$ car $\lambda$ est racine de $\lambda^{2} - a_{n}\lambda - \sum_{j}^{2}a = 0$, donc $(Mw)_{n} = \lambda^{2} = \lambda w_{n}$ (bien). Comme
$\lambda_{1} /= \lambda_{2}$ (remarque de la question 1.6) et que les deux valeurs propres non nulles ont multiplicité
totale $2$ (question 1.4), chacune des deux est simple : son sous-espace propre est de dimension $1$,
engendré par le vecteur ci-dessus.

$Vect\bigl(a_{1},...,a_{n-1},\lambda_{i}\bigr)$ est le sous-espace propre associé à $\lambda_{i} (i = 1,2)$

$\square$

**Commentaire du correcteur.** Le choix $x_{n} = \lambda$ (plutôt que $x_{n} = 1$, qui ferait apparaître
des $a_{i}/\lambda$) simplifie l'écriture sans perte de généralité, puisqu'un vecteur propre n'est défini qu'à un
scalaire multiplicatif non nul près.

**Question 1.8**

**Stratégie.** On rassemble les bases des trois sous-espaces propres (dimensions $n-2$, $1$, $1$, somme
$n$) en une base de vecteurs propres de $\mathbb{R}^{n}$ ; la matrice de passage est celle formée de ces vecteurs en
colonnes.
**Rédaction.** Posons

$\Bigl( T T \Bigr)$
$P = v_{2} \vert \cdot\cdot\cdot \vert v_{n-1} \vert (a_{1},...,a_{n-1},\lambda_{1}) \vert (a_{1},...,a_{n-1},\lambda_{2}) \in \mathscr{M}_{n}(\mathbb{R}),$

où $v_{2},...,v_{n-1}$ est la base de $kerM$ trouvée en 1.5. Ces $n$ vecteurs sont issus de trois sous-espaces
propres associés à des valeurs propres deux à deux distinctes ( $0$, $\lambda_{1}$, $\lambda_{2}$) : des vecteurs propres associés
à des valeurs propres distinctes sont indépendants entre eux, et chaque famille interne ( $v_{2},...,v_{n-1}$)
est déjà libre (question 1.5); la famille globale de $n$ vecteurs est donc libre dans $\mathbb{R}^{n}$, donc une base,
et $P$ est inversible. Par construction, $P^{-1}MP$ est diagonale, avec sur la diagonale les valeurs propres
dans l'ordre des colonnes choisi :

$P^{-1}MP = diag(\{0,.\}.\{.,0\}, \lambda_{1}, \lambda_{2})$

$n-2$

$\square$

**Commentaire du correcteur.** L'argument « vecteurs propres de valeurs propres distinctes =
famille libre » est un résultat de cours à citer explicitement plutôt qu'à appliquer silencieusement :
c'est lui qui autorise à assembler les trois familles sans vérification supplémentaire d'indépendance
croisée.

**2. Étude du cas** $\mathbb{K} = \mathbb{C}$

**Question 2.1**

**Stratégie.** Sur $\mathbb{C}$, $M$ est symétrique mais pas nécessairement hermitienne (les $a_{j}$ sont com-
plexes) : le théorème spectral ne s'applique plus. Il faut calculer explicitement le polynôme caractéristique de $M$ (déterminant d'une matrice « en bordure », via un complément de Schur), puis
comparer multiplicités algébrique et géométrique de chaque valeur propre.

**Rédaction.** Calcul du polynôme caractéristique. Pour $X /= 0$, la matrice $M - XI_{n}$ s'écrit par
$\bigl(-X I_{n-1} b \bigr) T$
blocs $T$ où $b = (a_{1},...,a_{n-1})$ . La matrice $-X I_{n-1}$ est inversible (pour $X /= 0$),
$b a_{n} - X$
d'inverse $-\frac{1}{X}I_{n-1}$ ; par la formule du complément de Schur,

$n-1$
$det(M - XI_{n}) = det(-X I_{n-1}) \times (a_{n} - X) - b - \frac{1}{X}I_{n-1} b = (-X) (a_{n} - X) + \frac{1}{X} \sum_{j=1}^{2}a_{j} .$
$\Bigl[ T\bigl( \bigr) \Bigr] n_{-1}\Bigl[ \Bigr]$

En développant :

$n-1 n-1$
$n_{-1} n_{-2} n_{-2} n_{-2}\Bigl( 2 \Bigr)$
$det(M -XI_{n}) = (-X) (a_{n}-X)+(-X) \times(-1)\times\sum_{j=1}^{2}a_{j} = (-1) X X -a_{n}X-\sum_{j=1}^{2}a_{j} ,$

(après factorisation, ce qui prolonge par continuité en $X = 0$, les deux membres étant polynomiaux).
Le polynôme caractéristique $\chi_{M}(X) = det(XI_{n} - M) = (-1)^{n} det(M - XI_{n})$ vaut donc, puisque
$(-1)^{n}(-1)^{n-2} = 1$,
$n-1$
$n_{-2}\Bigl( 2 \Bigr)$
$\chi_{M}(X) = X X - a_{n}X - \sum_{j=1}^{2}a_{j} .$

Cette factorisation reste valable, telle quelle, sur $\mathbb{C}$ (l'analyse de la question 1.6 — résolution ligne
par ligne — ne dépend pas non plus du corps, et redonne le même facteur quadratique).
Multiplicités. La multiplicité géométrique de $0$ reste $dimkerM = n-2$ (question 1.5, valable sur
$\mathbb{C}$ sans changement, puisque $a_{1} /= 0$ y suffit). La multiplicité algébrique de $0$, elle, dépend des racines
du facteur quadratique $Q(X) = X^{2} - a_{n}X - \sum_{j=1}^{n-1} a_{j}^{2}$ :

— si $\sum_{j=1}^{n-1} a_{j}^{2} = 0$, alors $Q(X) = X(X -a_{n})$ admet $0$ comme racine supplémentaire : la multiplicité
algébrique de $0$ dans $\chi_{M}$ devient $n-2+1 = n-1 > n-2$, strictement supérieure à la multiplicité
géométrique. $M$ n'est alors pas diagonalisable.
— si $\sum_{j=1}^{n-1} a_{j}^{2} /= 0$ mais $\Delta := a_{n}^{2} + 4\sum_{j=1}^{n-1} a_{j}^{2} = 0$ : $Q$ a une racine double $\lambda = a_{n}/2$, qui est non
nulle (sinon $a_{n} = 0$ et $\Delta = 0$ donneraient $\sum_{j}^{2}a = 0$, exclu dans ce cas). Cette racine double a
multiplicité algébrique $2$ dans $\chi_{M}$. Or, exactement comme en question 1.7 (l'argument, valable
sur tout corps où $\lambda /= 0$, ne dépend pas de $\lambda_{1} /= \lambda_{2}$), le sous-espace propre associé à $\lambda$ est de
dimension $1$ (engendré par $(a_{1},...,a_{n-1},\lambda)$, seule solution à un scalaire près de $Mx = \lambda x$ avec
$\lambda /= 0$) : multiplicité géométrique $1 <$ multiplicité algébrique $2$. $M$ n'est alors pas diagonalisable
non plus.
— si $\sum_{j=1}^{n-1} a_{j}^{2} /= 0$ et $\Delta /= 0$ : $0$ garde multiplicité algébrique exactement $n-2$ (égale à sa multiplicité
géométrique); $Q$ a deux racines distinctes $\lambda_{1} /= \lambda_{2}$, chacune de multiplicité algébrique $1$, donc
automatiquement de multiplicité géométrique $1$ (toute valeur propre simple a un espace propre de
dimension exactement $1$). Les dimensions des trois espaces propres totalisent $(n-2)+1+1 = n$ :
$M$ est diagonalisable.
En résumé, $M$ n'est pas diagonalisable exactement dans les deux premiers cas, c'est-à-dire :

$n-1 n-1$
$M$ n'est pas diagonalisable $\Leftarrow\Rightarrow \sum_{j=1}^{2}a_{j} = 0$ ou $a_{n}^{2} + 4\sum_{j=1}^{2}a_{j} = 0$

$\square$

**Commentaire du correcteur.** Question la plus délicate de l'exercice : la difficulté n'est pas
de calculer $\chi_{M}$ (le complément de Schur le donne mécaniquement) mais de croiser correctement
multiplicité algébrique et multiplicité géométrique dans les deux scénarios distincts de dégénérescence
— un facteur $X$ supplémentaire venu du terme quadratique (premier cas), ou une racine double du
terme quadratique lui-même (second cas) — sans en oublier un. Le cas limite où les deux conditions
sont simultanément vérifiées ( $a_{n} = 0$ et $\sum_{j}^{2}a = 0$, où $\chi_{M} = X^{n}$ et $M$ est nilpotente non nulle) est
absorbé sans difficulté par la première condition seule.

**Question 2.2**

**Stratégie.** On choisit $n = 3$ et des $a_{j}$ complexes vérifiant la condition la plus simple des deux,
$\sum_{j=1}^{2} a_{j}^{2} = 0$, par exemple $a_{1} = 1$, $a_{2} = i$ (car $1^{2} + i^{2} = 0$), et $a_{3} = 0$.

**Rédaction.** Prenons $n = 3$, $a_{1} = 1$, $a_{2} = i$, $a_{3} = 0$ (bien $a_{1} /= 0$). Alors

$\left(0 0 1\right)$
$M = \left(0 0 i\right).$
$1 i 0$

D'après la question 2.1 (avec $\sum_{j=1}^{2} a_{j}^{2} = 1^{2} +i^{2} = 1-1 = 0$), $\chi_{M}(X) = X^{n-2}\bigl(X^{2} -a_{n}X -\sum_{j}^{2}a \bigr) =$
$X\cdot(X^{2}-0-0) = X^{3}$ : $M$ est nilpotente, et son unique valeur propre (complexe) est $0$, de multiplicité
algébrique $3$. Or $M /= 0$ (par exemple $M_{1,3} = 1 /= 0$). Un calcul direct confirme la nilpotence : en
notant $L_{1},L_{2},L_{3}$ les lignes de $M$,

$\left(1 i 0\right)$
$M^{2} = \left(i -1 0\right) /= 0, M^{3} = M^{2} \cdot M = 0.$
$0 0 0$

(Par exemple, la première ligne de $M^{3}$ est $1\cdot(0,0,1)+i\cdot(0,0,i) = (0,0,1-1) = (0,0,0)$, et de même
pour les deux autres lignes.) Ainsi $M$ est nilpotente d'indice $3$ exactement ( $M^{2} /= 0$, $M^{3} = 0$). Une
matrice nilpotente non nulle n'est jamais diagonalisable (une matrice diagonalisable et nilpotente est
nécessairement la matrice nulle, car ses valeurs propres, toutes nulles, redonneraient $M$ semblable à
$0$).
$\left(0 0 1\right)$
$M = \left(0 0 i\right), \chi_{M}(X) = X^{3}, M^{2} /= 0, M^{3} = 0 =\Rightarrow M$ non diagonalisable
$1 i 0$

$\square$
**Commentaire du correcteur.** Le choix $a_{2} = i$ (plutôt qu'un réel) est essentiel : sur $\mathbb{R}$, $a_{1}^{2}+a_{2}^{2} =$
$0$ forcerait $a_{1} = a_{2} = 0$, incompatible avec $a_{1} /= 0$ — c'est exactement pourquoi la question 2.1 (et
cet exemple) n'a de sens que sur $\mathbb{C}$. La vérification $M^{2} /= 0$ est nécessaire : elle seule distingue une
matrice nilpotente d'indice $3$ (non diagonalisable, seul le vecteur nul est absorbé en un pas) d'une
matrice nulle.
