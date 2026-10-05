# Copie — Mathématiques

CCINP, session 2026 — épreuve spécifique, filière PSI (PSI1M)
Un jeu de pile ou face • Une caractérisation de la fonction Gamma • Étude d'une classe

d'endomorphismes

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié. Ce document a
donc été rédigé à partir du seul énoncé et du programme officiel de mathématiques de la filière PSI
(millésime 2021, programme de première année PCSI inclus). Les blocs « Commentaire du correcteur
» signalent les pièges intrinsèques de chaque question et les exigences du programme; ils n'attribuent
aucune statistique, aucune remarque et aucun barème à un jury.

**Thème et fil directeur.** L'épreuve, de quatre heures, est composée de trois blocs indépendants.
L'exercice 1 construit une loi de probabilité par conditionnement : un premier joueur tire jusqu'au
premier Pile, un second rejoue le même nombre de fois, et c'est la série entière géométrique dérivée $k$
fois — établie en préliminaire — qui permet de sommer la formule des probabilités totales. L'exercice
2 démontre le théorème de Bohr–Mollerup : $\Gamma$ est l'unique fonction de $\mathbb{R}_{+}^{\ast}$ dans $\mathbb{R}_{+}^{\ast}$ vérifiant $f(x+1) =$
$xf(x)$, $f(1) = 1$ et $ln\circ f$ convexe. L'existence mobilise les intégrales à paramètre et l'inégalité de
Cauchy–Schwarz; l'unicité, l'inégalité des pentes appliquée aux entiers, qui enferme $f$ entre deux
suites de même limite. Le problème étudie l'ensemble $\mathcal{D}$ des endomorphismes « diagonalisables par
blocs de taille $1$ ou $2$ » : deux exemples en dimension $3$, la caractérisation $\mathcal{D} \cap \mathcal{N} = \mathcal{N}_{2}$ pour les
nilpotents, puis un critère par polynôme annulateur scindé à racines simples ou doubles — l'exact
analogue, un cran plus haut, du critère de diagonalisabilité du cours.

**Carte stratégique** (lecture de la structure de l'énoncé, hors tout barème). Les trois blocs sont
indépendants et de difficulté croissante à l'intérieur de chacun.
— **Exercice 1 (Q1–Q7)**. Les deux préliminaires Q1–Q2 ne servent qu'une fois, en Q7 : les traiter
proprement, puis les réutiliser explicitement. Q3–Q5 sont du cours strict. Q6 refait le calcul de
Q7 avec $k = 0$ — mais la formule de Q7 ne s'étend pas à $k = 0$, et c'est pourquoi l'énoncé sépare
les deux : traiter Q6 d'abord pour roder les indices.
— **Exercice 2 (Q8–Q20)**. Deux moitiés étanches. Q8–Q14 (existence) est une application dirigée
du théorème de régularité sous le signe intégral : la fonction dominante $\varphi$ est fournie par l'énoncé,
ce qui supprime la seule vraie difficulté. Q15–Q20 (unicité) forme une chaîne : chaque question
consomme la précédente, et Q18 est le verrou du sujet — c'est là que l'encadrement de Q17 se
transforme en limite.
— **Problème (Q21–Q43)**. La partie I est calculatoire et concrète en dimension $3$. La partie II
est la brique technique (Q35 fabrique la base). La partie III réinvestit tout : Q37 $\rightarrow$ Q38 $\rightarrow$ Q40
pour la somme directe, Q41 $\rightarrow$ Q42 pour la surjectivité, et Q43 recolle avec Q36. Les indications de
l'énoncé (récurrence sur $q$ en Q40, renvoi à Q36 en Q43) sont des instructions, pas des suggestions.
— **Deux réflexes transverses**. Un sous-espace de la forme $kerQ(u)$ ou $imQ(u)$ est toujours stable
par $u$ (les polynômes en $u$ commutent) : cet argument sert en Q22, Q40, Q42 et Q43. Et une
famille libre de cardinal égal à la dimension est une base : cet argument sert en Q23, Q34, Q37
et Q41.

## Exercice 1 — Un jeu de pile ou face

Préliminaires

**Question 1**

**Stratégie.** La régularité vient de la structure de $f$ (fonction rationnelle à dénominateur ne
s'annulant pas), l'expression de $f^{(k)}$ d'une récurrence sur $k$.
**Rédaction.** La fonction $x \mapsto 1-x$ est polynomiale, donc de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, et elle ne s'annule
pas sur $]-1,1[$ (on y a $1-x > 0$). Le quotient de deux fonctions de classe $\mathcal{C}^{\infty}$ dont le dénominateur
ne s'annule pas est de classe $\mathcal{C}^{\infty}$ : $f$ est donc de classe $\mathcal{C}^{\infty}$, en particulier de classe $\mathcal{C}^{k}$ pour tout
$k \in \mathbb{N}$, sur $] - 1,1[$.

Montrons par récurrence sur $k \in \mathbb{N}$ la propriété $\mathcal{P}(k)$ : « $\forall x \in] - 1,1[, f^{(k)}(x) = \frac{k!}{(1 - x)^{k+1}}$ ».

Initialisation. $f^{(0)} = f$ et $\frac{0!}{(1 - x)^{1}} = \frac{1}{1 - x} = f(x)$ : $\mathcal{P}(0)$ est vraie.

Hérédité. Soit $k \in \mathbb{N}$ tel que $\mathcal{P}(k)$ soit vraie. Pour $x \in] - 1,1[$, on dérive $x \mapsto k!(1 - x)^{-(k+1)}$ :
la dérivée de $x \mapsto (1 - x)^{-(k+1)}$ vaut $-(k + 1)(1 - x)^{-(k+2)} \times (-1) = (k + 1)(1 - x)^{-(k+2)}$. Donc

$f^{(k+1)}(x) = k!(k + 1)(1 - x)^{-(k+2)} = \frac{(k + 1)!}{(1 - x)^{k+2}},$

ce qui est $\mathcal{P}(k + 1)$.

Par principe de récurrence,

$\forall k \in \mathbb{N}, f$ est de classe $\mathcal{C}^{k}$ sur $] - 1,1[$ et $\forall x \in] - 1,1[, f^{(k)}(x) = \frac{k!}{(1 - x)^{k+1}}.$

$\square$

**Commentaire du correcteur.** Le piège est de dériver « en oubliant » la dérivée de $1-x$, c'està-dire le facteur $(-1)$ : on obtient alors un signe alterné et toute la suite du problème s'effondre.
Second point : l'énoncé demande la classe $\mathcal{C}^{k}$ pour tout $k$, il faut donc justifier la régularité avant de
calculer, et non se contenter du calcul formel de la dérivée $k$-ième.

**Question 2**

**Stratégie.** On reconnaît dans la somme la dérivée $k$-ième terme à terme de la série géométrique
$\sum x^{n}$, dont la somme est $f$ sur $]-1,1[$. Le théorème de dérivation terme à terme d'une série entière
sur son intervalle ouvert de convergence, joint à la question **Q1**, conclut.
**Rédaction.** La série entière $\sum_{n\geqslant0} x^{n}$ a pour rayon de convergence $R = 1$ et, pour $x \in] - 1,1[$,
$\sum_{n=0}^{+\infty} x^{n} = \frac{1}{1 - x} = f(x)$.

D'après le théorème du cours, la somme d'une série entière de la variable réelle est de classe $\mathcal{C}^{\infty}$
sur l'intervalle ouvert de convergence $]-R,R[=]-1,1[$, et ses dérivées successives s'obtiennent par
dérivation terme à terme. Or, pour $n \geqslant k$, la dérivée $k$-ième de $x \mapsto x^{n}$ est $n(n - 1)\cdot\cdot\cdot(n - k +$
$1)x^{n-k} = \frac{n!}{(n - k)!} x^{n-k}$, et elle est nulle pour $n < k$. Donc, pour tout $x \in] - 1,1[$ et tout $k \in \mathbb{N}$,

$f^{(k)}(x) = \sum_{n=k}^{+\infty} \frac{n!}{(n - k)!} x^{n-k},$

cette série étant convergente sur $] - 1,1[$. En reportant l'expression de $f^{(k)}$ obtenue en **Q1** :

$\forall k \in \mathbb{N}, \forall x \in] - 1,1[, \sum_{n=k}^{+\infty} \frac{n!}{(n - k)!} x^{n-k} = \frac{k!}{(1 - x)^{k+1}}.$

$\square$

Conséquence utile pour la suite. En divisant par $k!$ et en posant $m = n - k$ :

$\forall k \in \mathbb{N}, \forall x \in] - 1,1[, \sum_{m=0}^{+\infty} x = \frac{1}{(1 - x)^{k+1}}.$ ( $\star$)
$\bigl(m + k\bigr) m$
$k$

**Commentaire du correcteur.** La justification attendue est nommée : dérivation terme à terme
d'une série entière sur l'intervalle ouvert de convergence. Invoquer un théorème de dérivation de
séries de fonctions générales obligerait à vérifier une convergence uniforme de la série des dérivées,
ce qui est inutile ici. Deux erreurs d'indice guettent : faire partir la somme à $n = 0$ (les $k$ premiers
termes ont une dérivée $k$-ième nulle, ils disparaissent) et écrire $x^{n}$ au lieu de $x^{n-k}$.

**Étude d'un jeu de Pile ou Face**

**Question 3**

**Stratégie.** $X$ est le rang du premier succès dans une suite illimitée d'épreuves de Bernoulli
indépendantes de même paramètre $p$ : c'est exactement l'interprétation de la loi géométrique du
cours.
**Rédaction.** Les lancers du joueur 1 sont indépendants et chacun donne Pile avec la probabilité
$p \in]0,1[$. La variable $X$ est le rang du premier Pile; l'énoncé admet que ce rang est fini avec
probabilité $1$, de sorte que $X(\Omega) = \mathbb{N}^{\ast}$. Pour $n \in \mathbb{N}^{\ast}$, l'événement $\{X = n\}$ est réalisé si et seulement
si les $n - 1$ premiers lancers donnent Face et le $n$-ième donne Pile; par indépendance,

$X \sim \mathcal{G}(p) : X(\Omega) = \mathbb{N}^{\ast}$ et $\forall n \in \mathbb{N}^{\ast}, P(X = n) = p(1 - p)^{n-1}.$

$\square$

**Commentaire du correcteur.** « Préciser la loi » exige trois choses : le nom, le support et la
distribution. Attention à la convention : dans le programme PSI, la loi géométrique est le rang du
premier succès, donc à valeurs dans $\mathbb{N}^{\ast}$, et non le nombre d'échecs (à valeurs dans $\mathbb{N}$). Signalons
aussi que $p /= 0$ et $p /= 1$ garantissent $P(X = n) > 0$ pour tout $n$ : ce point servira en **Q5**.

**Question 4**

**Stratégie.** Conditionnellement à $\{X = n\}$, le joueur 2 effectue $n$ lancers indépendants de même
paramètre $p$; $Y$ compte les succès, donc suit la loi binomiale $\mathcal{B}(n,p)$.
**Rédaction.** Soit $n \in \mathbb{N}^{\ast}$. On a $P(X = n) = p(1 - p)^{n-1} > 0$, la probabilité conditionnelle
$P(\cdot \vert X = n)$ est donc bien définie. Sachant $\{X = n\}$, le joueur 2 effectue exactement $n$ lancers,
indépendants entre eux et de la suite des lancers du joueur 1, chacun donnant Pile avec la probabilité
$p$. Le nombre $Y$ de Pile obtenus est donc le nombre de succès dans un schéma de Bernoulli à $n$
répétitions : la loi conditionnelle de $Y$ sachant $\{X = n\}$ est la loi binomiale $\mathcal{B}(n,p)$. En particulier
$Y$ ne peut dépasser $n$. Ainsi, pour $k \in \mathbb{N}$ :

$\bigl(n\bigr) k n_{-k}$
$\left\{ p (1 - p)$ si $0 \leqslant k \leqslant n,$
$P(Y = k \vert X = n) = k$
$\left\{0$ si $k > n.$

$\square$

**Commentaire du correcteur.** Il faut traiter le cas $k > n$ : c'est lui qui, en **Q7**, fera démarrer
la somme à $n = k$. On peut d'ailleurs unifier les deux lignes en adoptant la convention $\bigl(_{k}^{n}\bigr) = 0$ pour
$k > n$, à condition de le dire. Une justification purement calculatoire sans mentionner l'indépendance
des lancers du joueur 2 laisse l'hypothèse cruciale implicite.

**Question 5**

**Stratégie.** La famille $(\{X = n\})_{n\in\mathbb{N}}\ast$ est un système quasi-complet d'événements : on applique
la formule des probabilités totales, version dénombrable.
**Rédaction.** Les événements $\{X = n\}$, $n \in \mathbb{N}^{\ast}$, sont deux à deux incompatibles (la variable $X$
prend une seule valeur) et leur réunion est $\{X \in \mathbb{N}^{\ast}\}$, de probabilité $1$ d'après l'énoncé. La famille
$(\{X = n\})_{n\in\mathbb{N}}\ast$ est donc un système quasi-complet d'événements, et chacun de ces événements est
de probabilité strictement positive ( **Q3**). La formule des probabilités totales donne alors, pour tout
$k \in \mathbb{N}$ :
$P(Y = k) = \sum_{n=1}^{+\infty}P(Y = k \vert X = n)P(X = n),$

la série du second membre étant convergente (ses termes sont positifs et ses sommes partielles
majorées par $1$). $\square$

**Commentaire du correcteur.** Deux vérifications sont exigibles avant d'écrire la formule :
l'incompatibilité deux à deux, et le fait que la réunion soit de probabilité $1$ (c'est précisément ce que
l'énoncé « admet » plus haut — le citer). Écrire la somme sur $\mathbb{N}$ au lieu de $\mathbb{N}^{\ast}$ est une faute : $X$ ne
prend pas la valeur $0$.

**Question 6**

**Stratégie.** On applique **Q5** avec $k = 0$ : la probabilité conditionnelle vaut $(1 - p)^{n}$, et la série
obtenue est géométrique de raison $(1 - p)^{2} \in]0,1[$.
**Rédaction.** Pour $n \in \mathbb{N}^{\ast}$, **Q4** avec $k = 0$ donne $P(Y = 0 \vert X = n) = \bigl(_{0}^{n}\bigr)p^{0}(1 - p)^{n} = (1 - p)^{n}$.
Donc, par **Q5**,
$P(Y = 0) = \sum_{n=1}^{+\infty}(1 - p)^{n} p(1 - p)^{n-1} = \frac{p}{1 - p} \sum_{n=1}^{+\infty}\bigl((1 - p)^{2}\bigr)^{n}.$

Comme $p \in]0,1[$, on a $1 - p \in]0,1[$ donc $q := (1 - p)^{2} \in]0,1[$ : la série géométrique converge et
$\sum_{n\geqslant1} q^{n} = \frac{q}{1 - q}$. Or $1 - (1 - p)^{2} = 1 - (1 - 2p + p^{2}) = 2p - p^{2} = p(2 - p)$, avec $p(2 - p) > 0$. D'où

$P(Y = 0) = \frac{p}{1 - p} \cdot \frac{(1 - p)^{2}}{p(2 - p)} = \frac{1 - p}{2 - p} .$

$\square$

**Commentaire du correcteur.** La simplification $1 - (1 - p)^{2} = p(2 - p)$ est le pivot de tout
l'exercice : elle réapparaît à la puissance $k + 1$ en **Q7**. La division par $1 - p$ est licite car $p /= 1$;
c'est le genre de précaution que l'on doit expliciter. Contrôle de cohérence immédiat : pour $p \rightarrow 1^{-}$,
$P(Y = 0) \rightarrow 0$ (le joueur 1 s'arrête au premier lancer et le joueur 2 obtient Pile presque sûrement),
et pour $p \rightarrow 0^{+}$, $P(Y = 0) \rightarrow 1/2$.

**Question 7**

**Stratégie.** Même schéma qu'en **Q6**, mais la série n'est plus géométrique : après le changement
d'indice $m = n - k$, c'est exactement la relation $(\star)$ déduite de **Q2**, appliquée en $x = (1 - p)^{2}$.

**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. D'après **Q4**, les termes d'indice $n < k$ sont nuls; d'après **Q5**,

$\bigl(n\bigr) k n_{-k} n_{-1} +^{\infty} \bigl(n\bigr) 2_{n-k-1}$
$P(Y = k) = \sum_{n=k}^{+\infty} p (1 - p) \times p(1 - p) = p\sum_{n=k}^{k+1} (1 - p) .$

$k k$

Posons $m = n - k$, de sorte que $n = m + k$ et $2n - k - 1 = 2m + k - 1$ :

$k_{+1} +^{\infty} \bigl(m + k\bigr)\bigl( 2\bigr)m$
$P(Y = k) = p (1 - p)\sum_{m=0}^{k-1} (1 - p) .$
$k$

Le réel $x = (1-p)^{2}$ appartient à $]0,1[\subset]-1,1[$, donc $(\star)$ s'applique : $\sum_{m\geqslant0} \bigl(_{k}^{m+k}\bigr)x^{m} = \frac{1}{(1 - x)^{k+1}}$.

Avec $1 - (1 - p)^{2} = p(2 - p)$, on obtient

$P(Y = k) = p^{k+1}(1 - p)^{k-1} \cdot \frac{1}{p^{k+1}(2 - p)^{k+1}} = \frac{(1 - p)^{k-1}}{(2 - p)^{k+1}} (k \in \mathbb{N}^{\ast}).$

$\square$

Contrôle. On vérifie que l'on a bien décrit une loi de probabilité :

$\sum_{k=0}^{+\infty}P(Y = k) = \frac{1 - p}{2 - p} + \frac{1}{(2 - p)^{2}} \sum_{k=1}^{+\infty} \frac{1 - p}{2 - p} = \frac{1 - p}{2 - p} + \frac{1}{(2 - p)^{2}} \cdot \frac{1}{1 -} = \frac{1 - p}{2 - p} + \frac{1}{2 - p} = 1,$
$\bigl( \bigr)^{k-1}$
$\frac{1-p}{2-p}$

car $1 - \frac{1-p}{2-p} = \frac{1}{2-p}$ et $\frac{1-p}{2-p} \in]0,1[$.

**Commentaire du correcteur.** C'est la question terminale et la seule qui utilise les préliminaires : il faut citer Q2 explicitement et vérifier son hypothèse $x \in] - 1,1[$, ce qui suppose de
remarquer que $(1 - p)^{2} < 1$. Trois écueils de calcul : oublier que la somme démarre à $n = k$ (les
binomiaux $\bigl(_{k}^{n}\bigr)$ sont nuls avant); se tromper sur l'exposant $2n - k - 1$ en additionnant $(n - k)$ et
$(n-1)$; et confondre $\bigl(_{k}^{n}\bigr)$ avec $\frac{n!}{(n-k)!}$, qui diffèrent du facteur $k!$ — c'est justement ce $k!$ qui disparaît
entre **Q2** et $(\star)$. Enfin, la formule n'est valable que pour $k \geqslant 1$ : en $k = 0$ elle donnerait $\frac{1}{(1-p)(2-p)}$,
en contradiction avec **Q6**. Le cas $k = 0$ est bien un cas à part, l'énoncé le sépare pour cette raison.

$0.4$
$)$
$k$
$=$
$Y( 0.2$
$P$

$0$
$0 1 2 3 4 5 6$
$k$

**Figure 1** – Loi de $Y$ pour $p = \frac{1}{2}$ : $P(Y = 0) = \frac{1}{3}$ puis $P(Y = k) = \frac{1/2 k^{-1}}{3/2 k^{+1}}^{\left( \right)}$. À partir de $k = 1$ la

suite est géométrique de raison $\frac{1-p}{2-p} = \frac{1}{3}$ ; le mode est en $k = 1$, et non en $k = 0$.

## Exercice 2 — Une caractérisation de la fonction Gamma

Remarque liminaire de vocabulaire. La notion de fonction convexe ne figure pas au programme de
la filière PSI (ni à celui de PCSI). On utilisera la définition usuelle : une fonction $g$ définie sur un
intervalle $I$ de $\mathbb{R}$ est convexe lorsque

$\forall(x,y) \in I^{2}, \forall\lambda \in [0,1], g\bigl(\lambda x + (1 - \lambda)y\bigr) \leqslant \lambda g(x) + (1 - \lambda)g(y).$

Toute propriété de convexité employée ci-dessous sera soit le **Lemme 1** de l'énoncé (admis), soit
démontrée à partir de cette définition (voir **Q14**).

**Existence : la fonction** $\Gamma$ **vérifie** $(S)$

**Question 8**

**Stratégie.** L'intégrale est doublement impropre : en $0$ à cause de $t^{x-1}$, en $+\infty$ à cause de
l'intervalle. On étudie les deux bords séparément, par comparaison aux intégrales de Riemann.
**Rédaction.** Soit $x > 0$ et $h_{x} : t \mapsto t^{x-1}e^{-t} = e^{(x-1)lnt}e^{-t}$. La fonction $h_{x}$ est continue et
strictement positive sur $\mathbb{R}_{+}^{\ast}$.

Au voisinage de $0$. Comme $e^{-t} \rightarrow 1$, on a $h_{x}(t) \sim_{+} t^{x-1} = \frac{1}{t^{1-x}}$. Les deux fonctions étant
$t\rightarrow0$
positives, l'intégrabilité de $h_{x}$ sur $]0,1]$ équivaut à celle de $t \mapsto t^{-(1-x)}$, c'est-à-dire à $1 - x < 1$, soit
$x > 0$ : vraie par hypothèse.
Au voisinage de $+\infty$. Par croissance comparée, $t^{2}h_{x}(t) = t^{x+1}e^{-t} -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$, donc $h_{x}(t) = o\bigl(\frac{1}{t^{2}}\bigr)$.

Comme $t \mapsto 1/t^{2}$ est intégrable sur $[1,+\infty[$ et que $h_{x} \geqslant 0$, $h_{x}$ est intégrable sur $[1,+\infty[$.
Par recollement, $h_{x}$ est intégrable sur $\mathbb{R}_{+}^{\ast}$ : $\Gamma(x)$ est bien définie.

Stricte positivité. $h_{x}$ est continue et positive sur $\mathbb{R}_{+}^{\ast}$, donc $\Gamma(x) = \int_{0}^{+\infty} h_{x} \geqslant \int_{1}^{2} h_{x}$. Sur le
segment $[1,2]$, $h_{x}$ est continue, positive et non identiquement nulle (elle est strictement positive),
donc $\int_{1}^{2} h_{x} > 0$. Ainsi
$\forall x \in \mathbb{R}_{+}^{\ast}, \Gamma(x)$ est définie et $\Gamma(x) > 0.$

$\square$

**Commentaire du correcteur.** L'erreur classique est de traiter un seul des deux bords, ou
d'écrire « $t^{x-1}e^{-t} \leqslant e^{-t}$ » — faux au voisinage de $0$ dès que $x < 1$, précisément le cas critique.
Pour la positivité stricte, il ne suffit pas de dire que l'intégrande est positif : il faut minorer par
l'intégrale sur un segment, ou invoquer le théorème « fonction continue positive d'intégrale nulle sur
un segment $\Rightarrow$ fonction nulle ».

**Question 9**

**Stratégie.** Intégration par parties sur un segment $[\epsilon,A] \subset \mathbb{R}_{+}^{\ast}$, puis passage à la limite $\epsilon \rightarrow 0^{+}$,
$A \rightarrow +\infty$ : les deux intégrales en jeu convergent d'après **Q8** (appliquée en $x$ et en $x + 1$).
**Rédaction.** Soit $x > 0$. Les fonctions $t \mapsto t^{x}$ et $t \mapsto -e^{-t}$ sont de classe $\mathcal{C}^{1}$ sur $\mathbb{R}_{+}^{\ast}$. Pour
$0 < \epsilon < A$, l'intégration par parties sur le segment $[\epsilon,A]$ donne

$\int_{\epsilon}^{A} t e dt = -t e \epsilon + x\int_{\epsilon}^{A} t e dt = -A e + \epsilon e + x\int_{\epsilon}^{A} t e dt.$
$x -_{t} \Bigl[ x -_{t}\Bigr]^{A} x_{-1} -_{t} x -_{A} x -_{\epsilon} x_{-1} -_{t}$

Or $\epsilon^{x}e^{-\epsilon} ----\rightarrow_{+} 0$ car $x > 0$, et $A^{x}e^{-A} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$ par croissance comparée. Enfin, d'après **Q8**
$\epsilon\rightarrow0$
appliquée à $x + 1 > 0$ et à $x > 0$, les deux intégrales $\int_{\epsilon}^{A} t^{x}e^{-t}dt$ et $\int_{\epsilon}^{A} t^{x-1}e^{-t}dt$ admettent des

limites finies, égales respectivement à $\Gamma(x + 1)$ et $\Gamma(x)$. En passant à la limite :

$\forall x \in \mathbb{R}_{+}^{\ast}, \Gamma(x + 1) = x\Gamma(x).$

De plus $\Gamma(1) = \int_{0}^{+\infty} e^{-t}dt = \bigl[-e^{-t}\bigr]_{0}^{+\infty} = 1$. $\square$

**Commentaire du correcteur.** On ne peut pas intégrer par parties directement sur $]0,+\infty[$
sans précaution : il faut travailler sur un segment puis passer à la limite, ou justifier que le crochet
converge. Le calcul de $\Gamma(1) = 1$, non demandé ici, sera nécessaire en **Q14** pour conclure que $\Gamma$ vérifie
$(S)$ : autant l'écrire tout de suite.

**Question 10**

**Stratégie.** La fonction $s \mapsto t^{s}$ est croissante si $t \geqslant 1$, décroissante si $t \leqslant 1$ : on sépare selon la
position de $t$ par rapport à $1$, ce qui est exactement le découpage de $\varphi$.
**Rédaction.** Soient $x \in [a,b]$ et $t \in \mathbb{R}_{+}^{\ast}$. On écrit $t^{x-1} = e^{(x-1)lnt}$.
Cas $t \in]0,1]$. Alors $lnt \leqslant 0$, et comme $x \geqslant a$ on a $x - 1 \geqslant a - 1$, donc $(x - 1)lnt \leqslant (a - 1)lnt$
et, par croissance de l'exponentielle, $t^{x-1} \leqslant t^{a-1}$. Par ailleurs $t > 0$ donc $e^{-t} \leqslant 1$. Ainsi $t^{x-1}e^{-t} \leqslant$
$t^{a-1} = \varphi(t)$.
Cas $t \in]1,+\infty[$. Alors $lnt > 0$, et comme $x \leqslant b$ on a $(x - 1)lnt \leqslant (b - 1)lnt$, donc $t^{x-1} \leqslant t^{b-1}$.
En multipliant par $e^{-t} > 0$ : $t^{x-1}e^{-t} \leqslant t^{b-1}e^{-t} = \varphi(t)$.

Dans les deux cas :
$\forall(x,t) \in [a,b] \times \mathbb{R}_{+}^{\ast}, t^{x-1}e^{-t} \leqslant \varphi(t).$

$\square$
**Commentaire du correcteur.** La majoration $e^{-t} \leqslant 1$ n'est utilisée que sur $]0,1]$ : sur $]1,+\infty[$
elle serait catastrophique, car elle détruirait l'intégrabilité en $+\infty$. Comprendre pourquoi $\varphi$ est définie
par morceaux est la clé de la question, et de la suivante. Il faut aussi éviter de manipuler $t^{x-1}$ comme
une puissance entière : le passage par $e^{(x-1)lnt}$ et le signe de $lnt$ est le seul raisonnement correct.

**Question 11**

**Stratégie.** $\psi_{k}$ est continue par morceaux et positive; on compare aux intégrales de Riemann en
$0$ et en $+\infty$, la croissance comparée absorbant le facteur logarithmique.
**Rédaction.** Soit $k \in \{0,1,2\}$. La fonction $\psi_{k}$ est continue sur $]0,1]$ et sur $]1,+\infty[$ (produit et
composée de fonctions continues), donc continue par morceaux sur $\mathbb{R}_{+}^{\ast}$ : sur tout segment de $\mathbb{R}_{+}^{\ast}$ elle
n'admet au plus qu'un point de discontinuité, $t = 1$, où elle admet des limites finies à gauche ( $1$) et
à droite ( $e^{-1}$). Elle est de plus positive.
Intégrabilité sur $]0,1]$. Ici $\psi_{k}(t) = \vert lnt\vert^{k} t^{a-1}$. Comme $0 < a < 1$, posons $s = 1- \frac{a}{2} \in]\frac{1}{2},1[$. Alors

$t^{s}\psi_{k}(t) = \vert lnt\vert^{k} t^{a-1+1-\frac{a}{2}} = \vert lnt\vert^{k} t^{a/2} ---\rightarrow_{+} 0$
$t\rightarrow0$

par croissance comparée ( $a/2 > 0$). Donc $\psi_{k}(t) = o\bigl(\frac{1}{t^{s}}\bigr)$ en $0^{+}$, avec $s < 1$ : la fonction $t \mapsto t^{-s}$ est
intégrable sur $]0,1]$ (Riemann), donc $\psi_{k}$ l'est aussi (fonctions positives).
Intégrabilité sur $[1,+\infty[$. Ici $\psi_{k}(t) = (lnt)^{k} t^{b-1}e^{-t}$ et

$t^{2}\psi_{k}(t) = (lnt)^{k} t^{b+1}e^{-t} -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$

par croissance comparée. Donc $\psi_{k}(t) = o\bigl(\frac{1}{t^{2}}\bigr)$, et $t \mapsto 1/t^{2}$ étant intégrable sur $[1,+\infty[$, $\psi_{k}$ l'est
aussi.

Par recollement :
pour $k \in \{0,1,2\}, \psi_{k}$ est intégrable sur $\mathbb{R}_{+}^{\ast}.$

$\square$

**Commentaire du correcteur.** On ne peut pas se contenter de $\psi_{k}(t) \sim t^{a-1}$ en $0$ : le facteur
$\vert lnt\vert^{k}$ n'est pas borné et fait diverger l'équivalent. Il faut « payer » une petite puissance de $t$ pour
l'absorber, d'où le choix d'un exposant $s$ strictement compris entre $1 - a$ et $1$. Le choix $s = 1 - a/2$
est le plus simple; $s = (2 - a)/2$ en est une écriture équivalente. Noter enfin que $\varphi = \psi_{0}$ n'est pas
continue en $1$ : dire « continue » serait faux, il faut dire « continue par morceaux ».

**Question 12**

**Stratégie.** Application du théorème de régularité d'une intégrale à paramètre, version $\mathcal{C}^{2}$ : les
questions **Q10** et **Q11** fournissent exactement les hypothèses de domination sur $[a,b]$, et tout segment
de $\mathbb{R}_{+}^{\ast}$ est contenu dans un tel $[a,b]$.
**Rédaction.** Posons, pour $(x,t) \in \mathbb{R}_{+}^{\ast} \times \mathbb{R}_{+}^{\ast}$, $F(x,t) = t^{x-1}e^{-t} = e^{(x-1)lnt}e^{-t}$, de sorte que
$\Gamma(x) = \int_{\mathbb{R}_{+}}\ast F(x,t)dt$. Vérifions les hypothèses.

— Pour tout $t \in \mathbb{R}_{+}^{\ast}$, $x \mapsto F(x,t)$ est de classe $\mathcal{C}^{2}$ (et même $\mathcal{C}^{\infty}$) sur $\mathbb{R}_{+}^{\ast}$, avec

$\frac{\partial F}{\partial x}(x,t) = lnt \cdot t^{x-1}e^{-t}, \frac{\partial^{2}F}{\partial x^{2}}(x,t) = (lnt)^{2} t^{x-1}e^{-t}.$

— Pour tout $x \in \mathbb{R}_{+}^{\ast}$, les fonctions $t \mapsto \frac{\partial^{j}F}{\partial x^{j}}(x,t)$, $j \in \{0,1,2\}$, sont continues sur $\mathbb{R}_{+}^{\ast}$, donc continues
par morceaux.
— **Domination.** Soit $[c,d]$ un segment de $\mathbb{R}_{+}^{\ast}$. Posons $a = min\bigl(c, \frac{1}{2}\bigr)$ et $b = max(d,2)$ : on a bien
$0 < a < 1 < b$ et $[c,d] \subset [a,b]$. Pour $(x,t) \in [c,d] \times \mathbb{R}_{+}^{\ast}$ et $j \in \{0,1,2\}$, la question **Q10** donne

$\vert\frac{\partial^{j}F}{\partial x^{j}}(x,t)\vert = \vert lnt\vert^{j} t^{x-1}e^{-t} \leqslant \vert lnt\vert^{j}\varphi(t) = \psi_{j}(t),$

et $\psi_{j}$ est intégrable sur $\mathbb{R}_{+}^{\ast}$ d'après **Q11**, indépendamment de $x$. En particulier, pour $j \in \{0,1\}$,
$t \mapsto \frac{\partial^{j}F}{\partial x^{j}}(x,t)$ est intégrable sur $\mathbb{R}_{+}^{\ast}$ pour chaque $x$.

Le théorème de régularité des intégrales à paramètre (extension à la classe $\mathcal{C}^{k}$, ici $k = 2$) montre
que $\Gamma$ est de classe $\mathcal{C}^{2}$ sur tout segment $[c,d]$ de $\mathbb{R}_{+}^{\ast}$. La régularité étant une propriété locale et tout
point de $\mathbb{R}_{+}^{\ast}$ étant intérieur à un tel segment,

$\Gamma$ est de classe $\mathcal{C}^{2}$ sur $\mathbb{R}_{+}^{\ast}, \Gamma^{\prime}(x) = \int_{0}^{+\infty} lnt t^{x-1}e^{-t} dt, \Gamma^{\prime\prime}(x) = \int_{0}^{+\infty}(lnt)^{2} t^{x-1}e^{-t} dt.$

$\square$

**Commentaire du correcteur.** Le point technique, et le seul, est que la domination doit être
**uniforme en** $x$ : elle ne peut donc pas être obtenue sur $\mathbb{R}_{+}^{\ast}$ tout entier (faire tendre $x$ vers $+\infty$
détruirait toute majoration), mais seulement sur des segments — d'où la mention explicite « domination sur tout segment » et le recours au caractère local de la régularité. Il faut aussi ne pas
oublier l'hypothèse d'intégrabilité des dérivées d'ordre $j < k$, distincte de la domination de la dérivée
d'ordre $k$. Enfin, l'intégrande de $\Gamma^{\prime\prime}$ étant positif, on a $\Gamma^{\prime\prime} \geqslant 0$ sur $\mathbb{R}_{+}^{\ast}$ : ce signe resservira en **Q14**.

**Question 13**

**Stratégie.** Vérification des quatre axiomes. Le seul point non immédiat est le caractère défini,
qui repose sur le théorème « fonction continue, positive, d'intégrale nulle sur un segment non réduit
à un point $\Rightarrow$ fonction nulle ».

**Rédaction.** On travaille dans le $\mathbb{R}$-espace vectoriel $\mathcal{C}^{0}([\alpha,\beta])$ des fonctions continues de $[\alpha,\beta]$
dans $\mathbb{R}$, avec $0 < \alpha < \beta$. Soient $u,v,w \in \mathcal{C}^{0}([\alpha,\beta])$ et $\lambda \in \mathbb{R}$. Chaque produit $uv$ est continu sur le
segment $[\alpha,\beta]$, donc intégrable : $\langle u,v\rangle$ est bien défini.
Symétrie. $uv = vu$, donc $\langle u,v\rangle = \langle v,u\rangle$.
Bilinéarité. Par linéarité de l'intégrale, $\langle\lambda u+w,v\rangle = \int_{\alpha}^{\beta}(\lambda u+w)v = \lambda\langle u,v\rangle+\langle w,v\rangle$; la linéarité
à droite s'en déduit par symétrie.
Positivité. $\langle u,u\rangle = \int_{\alpha}^{\beta} u^{2} \geqslant 0$ car $u^{2} \geqslant 0$ et $\alpha < \beta$.

Caractère défini. Supposons $\langle u,u\rangle = 0$. La fonction $u^{2}$ est continue, positive sur le segment $[\alpha,\beta]$
avec $\alpha < \beta$, et d'intégrale nulle : elle est donc identiquement nulle, d'où $u = 0$.
Ainsi
$\langle\cdot,\cdot\rangle$ est un produit scalaire sur $\mathcal{C}^{0}([\alpha,\beta]).$

$\square$

**Commentaire du correcteur.** Le caractère défini est le seul axiome qui utilise réellement les
hypothèses : la continuité de $u$ et $\alpha < \beta$. Sur les fonctions continues par morceaux, ou sur un segment
réduit à un point, la forme resterait bilinéaire symétrique positive mais cesserait d'être définie. C'est
aussi ce qui légitime l'application de Cauchy–Schwarz en **Q14**.

**Question 14**

**Stratégie.** On fabrique deux fonctions $u,v$ continues sur un segment $[\alpha,\beta] \subset \mathbb{R}_{+}^{\ast}$ dont les trois
produits scalaires sont les intégrales tronquées de $\Gamma$, $\Gamma^{\prime}$ et $\Gamma^{\prime\prime}$. Cauchy–Schwarz sur $[\alpha,\beta]$, puis passage
à la limite $\alpha \rightarrow 0^{+}$, $\beta \rightarrow +\infty$. La convexité de $ln\circ\Gamma$ s'en déduit par le signe de sa dérivée seconde.
**Rédaction.** (a) L'inégalité. Soit $x \in \mathbb{R}_{+}^{\ast}$ fixé. Pour $0 < \alpha < \beta$, posons, pour $t \in [\alpha,\beta]$,

$u(t) = t^{\frac{x-1}{2}}e^{-t/2}, v(t) = lnt \cdot t^{\frac{x-1}{2}}e^{-t/2}.$

Ces deux fonctions sont continues sur $[\alpha,\beta]$ (composées et produits de fonctions continues, $t > 0$).
On calcule

$\langle u,u\rangle = \int_{\alpha}^{\beta} t^{x-1}e^{-t}dt, \langle u,v\rangle = \int_{\alpha}^{\beta} lnt t^{x-1}e^{-t}dt, \langle v,v\rangle = \int_{\alpha}^{\beta}(lnt)^{2}t^{x-1}e^{-t}dt.$

D'après **Q13**, $\left\langle\cdot,\cdot\rangle$ est un produit scalaire sur $\mathcal{C}^{0}([\alpha,\beta])$; l'inégalité de Cauchy–Schwarz donne
$\langle u,v\rangle^{2} \leqslant \langle u,u\rangle v,v\rangle$, soit

$\bigl( x_{-1} -_{t} \bigr)^{2} \bigl( x_{-1} -_{t} \bigr)\bigl( 2 x_{-1} -_{t} \bigr)$
$\int_{\alpha}^{\beta} lnt t e dt \leqslant \int_{\alpha}^{\beta} t e dt \int_{\alpha}^{\beta}(lnt) t e dt .$

Prenons $\alpha = 1/m$ et $\beta = m$, puis faisons tendre $m$ vers $+\infty$. Les trois intégrandes sont intégrables
sur $\mathbb{R}_{+}^{\ast}$ ( **Q8** et **Q11**– **Q12**, la domination par $\psi_{1}$ et $\psi_{2}$ garantissant la convergence), donc les trois
intégrales tendent respectivement vers $\Gamma^{\prime}(x)$, $\Gamma(x)$ et $\Gamma^{\prime\prime}(x)$ d'après **Q12**. Le passage à la limite dans
une inégalité large entre suites convergentes donne

$\forall x \in \mathbb{R}_{+}^{\ast}, \bigl(\Gamma^{\prime}(x)\bigr)^{2} \leqslant \Gamma(x)\Gamma^{\prime\prime}(x).$

(b) Convexité de $ln\circ\Gamma$. D'après **Q8**, $\Gamma > 0$ sur $\mathbb{R}_{+}^{\ast}$, et d'après **Q12**, $\Gamma$ y est de classe $\mathcal{C}^{2}$ ; la
fonction $G = ln\circ\Gamma$ est donc de classe $\mathcal{C}^{2}$ sur $\mathbb{R}_{+}^{\ast}$, avec

$G^{\prime} = \frac{\Gamma^{\prime}}{\Gamma}, G^{\prime\prime} = \frac{\Gamma^{\prime\prime}\Gamma - (\Gamma^{\prime})^{2}}{\Gamma^{2}} \geqslant 0$

par l'inégalité précédente et $\Gamma^{2} > 0$.

Montrons alors qu'une fonction $G$ de classe $\mathcal{C}^{2}$ sur un intervalle $I$, de dérivée seconde positive, est
convexe (cette implication n'est pas au programme de la filière : on la démontre). Comme $G^{\prime\prime} \geqslant 0$,
$G^{\prime}$ est croissante sur $I$. Soient $x < y$ dans $I$, $\lambda \in]0,1[$ et $z = \lambda x + (1 - \lambda)y$, de sorte que $x < z < y$,
$z - x = (1 - \lambda)(y - x)$ et $y - z = \lambda(y - x)$. Comme $G^{\prime}$ est croissante et continue,
$G(z) - G(x) = \int_{x}^{z} G^{\prime}(t)dt \leqslant (z - x)G^{\prime}(z), G(y) - G(z) = \int_{z}^{y} G^{\prime}(t)dt \geqslant (y - z)G^{\prime}(z).$

Par conséquent

$\lambda G(x) + (1 - \lambda)G(y) - G(z) = -\lambda\bigl(G(z) - G(x)\bigr) + (1 - \lambda)\bigl(G(y) - G(z)\bigr)$
$\geqslant -\lambda(z - x)G^{\prime}(z) + (1 - \lambda)(y - z)G^{\prime}(z)$
$= G^{\prime}(z)\bigl[-\lambda(1 - \lambda)(y - x) + (1 - \lambda)\lambda(y - x)\bigr] = 0.$

Donc $G(\lambda x + (1 - \lambda)y) \leqslant \lambda G(x) + (1 - \lambda)G(y)$; les cas $\lambda = 0$, $\lambda = 1$ et $x = y$ étant triviaux, $G$ est
convexe.
(c) Conclusion. $\Gamma$ est définie sur $\mathbb{R}_{+}^{\ast}$, à valeurs dans $\mathbb{R}_{+}^{\ast}$ ( **Q8**); elle vérifie $\Gamma(x + 1) = x\Gamma(x)$ et
$\Gamma(1) = 1$ ( **Q9**); et $ln\circ\Gamma$ est convexe. Donc

$\Gamma$ vérifie $(S).$
$\square$

**Commentaire du correcteur.** Trois points de rigueur. Primo, Cauchy–Schwarz ne s'applique
qu'à un produit scalaire, donc sur un segment : on ne peut pas l'écrire directement sur $]0,+\infty\left[$ sans
avoir construit un produit scalaire sur un espace de fonctions intégrables — d'où le détour par $\alpha,\beta]$
imposé par l'énoncé en **Q13**. Secundo, le passage à la limite conserve les inégalités larges seulement;
c'est bien ce qui est demandé. Tertio, l'implication « $G^{\prime\prime} \geqslant 0 \Rightarrow G$ convexe » n'appartient pas au
programme PSI : l'utiliser sans la démontrer serait employer un résultat hors programme sur un point
pivot. La démonstration ci-dessus n'utilise que la croissance de $G^{\prime}$ et la croissance de l'intégrale.

Unicité

**Question 15**

**Stratégie.** Récurrence sur $n$ à partir de la relation fonctionnelle, avec la convention du produit
vide pour $n = 0$; puis spécialisation en $x = 1$.
**Rédaction.** Soit $x \in \mathbb{R}_{+}^{\ast}$. Montrons par récurrence sur $n \in \mathbb{N}$ la propriété $\mathcal{P}(n)$ : « $f(x + n) =$
$x(x + 1)\cdot\cdot\cdot(x + n - 1)f(x)$ », le produit $x(x + 1)\cdot\cdot\cdot(x + n - 1)$ étant vide (donc égal à $1$) pour
$n = 0$.
Initialisation. $\mathcal{P}(0)$ s'écrit $f(x) = 1 \cdot f(x)$ : vraie.
Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{P}(n)$ soit vraie. Le réel $y = x + n$ est strictement positif, donc $(S)$
donne $f(y + 1) = y f\left(y)$, c'est-à-dire $f(x + n + 1) = (x + n)f(x + n) = (x + n)x(x + 1)\cdot\cdot\cdot(x + n -$
$1)f(x) = x(x + 1)\cdot\cdot\cdot x + n)f(x)$, soit $\mathcal{P}(n + 1)$.

Ainsi
$\forall x \in \mathbb{R}_{+}^{\ast}, \forall n \in \mathbb{N}, f(x + n) = x(x + 1)\cdot\cdot\cdot(x + n - 1)f(x).$

Valeurs en les entiers. En prenant $x = 1$ : $f(1 + n) = 1 \cdot 2\cdot\cdot\cdot n \times f(1) = n! \times 1$, d'où

$\mathbb{N}$
$\frac{\forall n \in , f(n + 1) = n! et g(n + 1) = ln(n!).}{sens car f est à valeurs dans \mathbb{R}^{\ast} .)}$

(La seconde égalité a un $+ \square$

**Commentaire du correcteur.** La convention du produit vide doit être annoncée, sans quoi
l'initialisation en $n = 0$ n'a pas de sens. Le passage $x = 1$ suppose que la relation vaut pour tout
$x > 0$ : c'est bien le cas, la récurrence ayant été menée à $x$ fixé mais quelconque. Il faut enfin utiliser
$f(1) = 1$, deuxième ligne de $(S)$, que l'on oublie souvent d'invoquer nommément.

**Question 16**

**Stratégie.** C'est **Q15** au rang $n + 1$, composée par le logarithme, licite car tout est strictement
positif.
**Rédaction.** Soient $x \in \mathbb{R}_{+}^{\ast}$ et $n \in \mathbb{N}$. La question **Q15**, appliquée à l'entier $n + 1$, donne

$f(x + n + 1) = x(x + 1)\cdot\cdot\cdot(x + n)f(x).$

Les réels $f(x+n+ 1)$, $f(x)$ et $x(x+ 1)\cdot\cdot\cdot(x+n)$ sont strictement positifs ( $f$ est à valeurs dans $\mathbb{R}_{+}^{\ast}$
et $x > 0$), on peut donc composer par $ln$, qui transforme le produit en somme :

$\forall x \in \mathbb{R}_{+}^{\ast}, \forall n \in \mathbb{N}, g(x + n + 1) = g(x) + ln\bigl(x(x + 1)\cdot\cdot\cdot(x + n)\bigr).$

$\square$

**Commentaire du correcteur.** Le seul risque est un décalage d'indice : c'est bien $\mathcal{P}(n + 1)$ de
**Q15** qu'il faut invoquer, et le produit compte $n + 1$ facteurs, de $x$ à $x + n$. La stricte positivité de
$f$, qui autorise le logarithme, fait partie de l'énoncé de $(S)$ ( $f : \mathbb{R}_{+}^{\ast} \rightarrow \mathbb{R}_{+}^{\ast}$) : il faut la citer, ce n'est
pas une évidence gratuite.

**Question 17**

**Stratégie.** $g = ln\circ f$ est convexe d'après $(S)$. On applique deux fois le **Lemme 1** avec le point
de base $a = n + 1$, une fois avec le couple $(n, x + n + 1)$, une fois avec le couple $(x + n + 1, n + 2)$.
**Rédaction.** Soient $x \in]0,1]$ et $n \in \mathbb{N}^{\ast}$. Par hypothèse, $g = ln\circ f$ est convexe sur $I = \mathbb{R}_{+}^{\ast}$. On
applique le **Lemme 1** avec $a = n + 1 \in I$.
Première inégalité. Prenons les points $n$ et $x+n+1$ de $I \backslash\{a\}$ : ils sont bien dans $\mathbb{R}_{+}^{\ast}$ (car $n \geqslant 1$
et $x > 0$), distincts de $n+1$ (car $n /= n+1$ et $x+n+1 > n+1$), et $n \leqslant x+n+1$. Le lemme donne

$\frac{g(n) - g(n + 1)}{n - (n + 1)} \leqslant \frac{g(x + n + 1) - g(n + 1)}{(x + n + 1) - (n + 1)},$

c'est-à-dire, après simplification des deux dénominateurs ($-1$ et $x$),

$g(n + 1) - g(n) \leqslant \frac{g(x + n + 1) - g(n + 1)}{x}.$

Seconde inégalité. Prenons les points $x + n + 1$ et $n + 2$ de $I \backslash \{a\}$ : comme $0 < x \leqslant 1$, on a
$n + 1 < x + n + 1 \leqslant n + 2$, donc les deux points sont distincts de $n + 1$ et rangés dans le bon ordre.
Le lemme donne

$\frac{g(x + n + 1) - g(n + 1)}{x} \leqslant \frac{g(n + 2) - g(n + 1)}{(n + 2) - (n + 1)} = g(n + 2) - g(n + 1).$

En réunissant les deux :

$\forall x \in]0,1], \forall n \in \mathbb{N}^{\ast}, g(n + 1) - g(n) \leqslant \frac{g(x + n + 1) - g(n + 1)}{x} \leqslant g(n + 2) - g(n + 1).$

$\square$

$g$

pente $= ln(n+1)$

pente $= \frac{g(n+1+x) - g(n+1)}{x}$

pente $= g(n+1) - g(n) = lnn$

$n n + 1 n+1+x n + 2 t$

**Figure 2** – Lemme des pentes appliqué en $a = n + 1$ : pour $g$ convexe, la pente de la corde issue
de $a$ croît avec l'abscisse du second point. Les trois cordes tracées, prises dans l'ordre des abscisses
$n < n + 1 + x \leqslant n + 2$, donnent l'encadrement de **Q17**; les pentes extrêmes valent $lnn$ et $ln(n + 1)$
d'après **Q15**.

**Commentaire du correcteur.** Tout tient au choix du point de base $a = n + 1$ : c'est le
point commun aux trois cordes. L'erreur classique est de prendre $a$ ailleurs, ce qui ne produit pas le
quotient demandé. Il faut aussi vérifier que les points sont **dans** $I \backslash\{a\}$ et rangés par ordre croissant,
deux hypothèses explicites du lemme; le cas limite $x = 1$ (où $x+n+1 = n+2$) est licite, la seconde
inégalité devenant une égalité.

**Question 18**

**Stratégie.** On explicite les trois membres de **Q17** grâce à **Q15** et **Q16** : l'encadrement devient
$lnu_{n}(x) \leqslant g(x) \leqslant lnu_{n}(x) + xln(1 + 1/n)$, où $u_{n}(x)$ est la quantité de l'énoncé. Le théorème
d'encadrement, puis la continuité de l'exponentielle, concluent.
**Rédaction.** Soient $x \in]0,1]$ et $n \in \mathbb{N}^{\ast}$. D'après **Q15**, $g(n) = ln\bigl((n - 1)!\bigr)$, $g(n + 1) = ln(n!)$ et
$g(n + 2) = ln\bigl((n + 1)!\bigr)$, d'où

$g(n + 1) - g(n) = ln \frac{n!}{(n - 1)!} = lnn, g(n + 2) - g(n + 1) = ln \frac{(n + 1)!}{n!} = ln(n + 1).$

D'après **Q16**, $g(x + n + 1) - g(n + 1) = g(x) + ln\bigl(x(x + 1)\cdot\cdot\cdot(x + n)\bigr) - ln(n!)$. L'encadrement de
**Q17**, multiplié par $x > 0$, devient donc

$\bigl( \bigr)$
$xlnn \leqslant g(x) + ln \frac{x(x + 1)\cdot\cdot\cdot(x + n)}{n!} \leqslant xln(n + 1).$

Posons
$u_{n}(x) = \frac{n^{x} n!}{x(x + 1)\cdot\cdot\cdot(x + n)} > 0,$ de sorte que $lnu_{n}(x) = xlnn - ln \frac{x(x + 1)\cdot\cdot\cdot(x + n)}{n!} .$
$\bigl( \bigr)$

L'encadrement se réécrit
$\bigl( \bigr)$
$lnu_{n}(x) \leqslant g(x) \leqslant lnu_{n}(x) + xln \frac{n + 1}{n},$ soit $0 \leqslant g(x) - lnu_{n}(x) \leqslant xln 1 + \frac{1}{n} .$

Comme $0 < x \leqslant 1$, on a $0 \leqslant g(x) - lnu_{n}(x) \leqslant ln\bigl(1 + \frac{1}{n}\bigr) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$. Par le théorème d'encadrement,

$lnu_{n}(x) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow g(x)$. La fonction $exp$ étant continue sur $\mathbb{R}$, $u_{n}(x) = exp\bigl(lnu_{n}(x)\bigr) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow e^{g(x)} =$

$f(x)$. Ainsi
$\forall x \in]0,1], f(x) =_{n\rightarrow}lim_{+\infty} \frac{n^{x} n!}{x(x + 1)\cdot\cdot\cdot(x + n)}.$

$\square$

**Commentaire du correcteur.** C'est la question charnière de l'exercice. Trois points de vigilance : la multiplication par $x$ conserve le sens des inégalités parce que $x > 0$ (l'énoncé restreint à
$]0,1]$, il faut s'en servir); la majoration $xln(1+1/n) \leqslant ln(1+1/n)$ utilise $x \leqslant 1$, seconde exploitation
de l'intervalle; et l'on conclut sur $lnu_{n}(x)$, pas directement sur $u_{n}(x)$ — le retour à $u_{n}(x)$ passe par
la continuité de $exp$, qu'il faut nommer. Noter enfin que le dénominateur compte $n + 1$ facteurs, de
$x$ à $x + n$, alors que $n!$ en compte $n$ : c'est cette asymétrie qui produit le terme $n^{x}$.

**Question 19**

**Stratégie.** $\Gamma$ vérifie $(S)$ d'après **Q14**. Or les questions **Q15** à **Q18** n'ont utilisé de $f$ que le fait
qu'elle vérifie $(S)$ : elles s'appliquent donc à $\Gamma$, et fournissent la même limite.
**Rédaction.** D'après **Q14**, la fonction $\Gamma$ est une application de $\mathbb{R}_{+}^{\ast}$ dans $\mathbb{R}_{+}^{\ast}$ vérifiant $(S)$. Les
questions **Q15** à **Q18** ont été établies pour une fonction quelconque de $\mathbb{R}_{+}^{\ast}$ dans $\mathbb{R}_{+}^{\ast}$ vérifiant $(S)$;
on peut donc les appliquer à $\Gamma$. En particulier, **Q18** appliquée à $\Gamma$ donne
$\forall x \in]0,1], \Gamma(x) =_{n\rightarrow}lim_{+\infty} \frac{n^{x} n!}{x(x + 1)\cdot\cdot\cdot(x + n)}.$

Comme **Q18** appliquée à $f$ donne exactement la même limite, et qu'une suite convergente de réels
a une limite unique,
$\forall x \in]0,1], f(x) = \Gamma(x).$
$\square$

**Commentaire du correcteur.** L'argument à formuler explicitement est celui-ci : la formule (1)
ne dépend pas de $f$, seulement de $x$ et $n$. C'est donc une formule de représentation : toute solution
de $(S)$ est déterminée sur $]0,1]$. Le rôle de **Q14** est de garantir que $\Gamma$ est bien une telle solution —
sans elle, on saurait seulement que $(S)$ a au plus une solution, pas qu'elle en a une.

**Question 20**

**Stratégie.** La relation $f(x + n) = x(x + 1)\cdot\cdot\cdot(x + n - 1)f(x)$ de **Q15** propage l'égalité de $]0,1]$
à $\mathbb{R}_{+}^{\ast}$ tout entier : tout réel strictement positif s'écrit $y + n$ avec $y \in]0,1]$ et $n \in \mathbb{N}$.
**Rédaction.** Soit $x \in \mathbb{R}_{+}^{\ast}$. Posons $n = \lceil x\rceil - 1$. Comme $x > 0$, on a $\lceil x\rceil \geqslant 1$, donc $n \in \mathbb{N}$; et
par définition de la partie entière supérieure, $n < x \leqslant n + 1$, donc $y := x - n$ appartient à $]0,1]$ et
$x = y + n$.
D'après **Q15** appliquée à $f$ : $f(x) = f(y + n) = y(y + 1)\cdot\cdot\cdot(y + n - 1)f(y)$.
D'après **Q14**, $\Gamma$ vérifie $(S)$, donc **Q15** s'applique aussi à $\Gamma$ : $\Gamma(x) = \Gamma(y + n) = y(y + 1)\cdot\cdot\cdot(y +$
$n - 1)\Gamma(y)$.
Or $y \in]0,1]$, donc $f(y) = \Gamma(y)$ d'après **Q19**. Les deux membres de droite sont égaux, d'où
$f(x) = \Gamma(x)$. Ceci valant pour tout $x \in \mathbb{R}_{+}^{\ast}$ :

$f = \Gamma : \Gamma$ est l'unique fonction de $\mathbb{R}_{+}^{\ast}$ dans $\mathbb{R}_{+}^{\ast}$ vérifiant $(S)$ (théorème de Bohr–Mollerup).

$\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est l'existence de l'entier $n$ : il faut
l'exhiber (partie entière) et vérifier $y = x - n \in]0,1]$, borne $1$ incluse — la translation ramène à
l'intervalle semi-ouvert de **Q19**, pas à $]0,1[$. Le cas $n = 0$ (c'est-à-dire $x \in]0,1]$) est couvert par la
convention du produit vide. Enfin, l'exercice démontre bien les deux moitiés du théorème : l'existence
( **Q8**– **Q14**) et l'unicité ( **Q15**– **Q20**); il serait faux de conclure « $f = \Gamma$ » sans avoir établi que $\Gamma$ est
solution.

## Problème — Étude d'une classe d'endomorphismes

**Rappel des notations.** $\mathcal{D}$ désigne l'ensemble des $u \in \mathcal{L}(E)$ pour lesquels $E$ est somme directe de
sous-espaces stables par $u$, de dimension $1$ ou $2$ — de façon équivalente, pour lesquels il existe une
base où la matrice de $u$ est diagonale par blocs de taille $1$ ou $2$. Les deux formulations (i) et (ii) sont
admises équivalentes par l'énoncé; on utilisera librement l'une ou l'autre.

**Partie I — Deux exemples**

**Question 21**

**Stratégie.** Calcul des images des trois vecteurs de la base canonique $(1,X,X^{2})$, puis étude de
la diagonalisabilité par comparaison entre multiplicités algébriques et dimensions des sous-espaces
propres.
**Rédaction.** On a $u(P) = X^{2}P^{\prime\prime} + P^{\prime}$. Donc

$u(1) = 0, u(X) = X^{2} \cdot 0 + 1 = 1, u(X^{2}) = X^{2} \cdot 2 + 2X = 2X^{2} + 2X.$

En notant $\mathcal{B}_{0} = (1,X,X^{2})$ la base canonique de $\mathbb{K}_{2}[X]$ :

$\left(0 1 0\right)$
$A := Mat_{\mathcal{B}0}(u) = \left(0 0 2\right).$
$0 0 2$

La matrice $A$ est triangulaire supérieure, de coefficients diagonaux $0,0,2$ : son polynôme caractéristique est $\chi_{A} = X^{2}(X - 2)$ (au signe près selon la convention), les valeurs propres de $u$ sont $0$, de
multiplicité algébrique $2$, et $2$, de multiplicité algébrique $1$.
Déterminons $keru$. Pour $P = a+bX+cX^{2}$, $P^{\prime} = b+2cX$ et $P^{\prime\prime} = 2c$, donc $u(P) = 2cX^{2}+2cX+b$.
Ainsi $u(P) = 0 \Leftarrow\Rightarrow b = 0$ et $c = 0$, c'est-à-dire $keru = Vect(1)$, de dimension $1$.

La dimension du sous-espace propre associé à la valeur propre $0$ ( $1$) est strictement inférieure à
sa multiplicité algébrique ( $2$) : $u$ n'est pas diagonalisable.

$u$ n'est pas diagonalisable.

$\square$

**Commentaire du correcteur.** La faute de calcul à éviter est $u(X) = 0$ : le terme $P^{\prime}$ ne
disparaît pas. Pour la diagonalisabilité, deux rédactions sont acceptables : la comparaison multiplicité
algébrique / dimension du sous-espace propre, ou le calcul direct $dimkeru + dimker(u - 2Id) =$
$1 + 1 = 2 < 3$. Invoquer « $A$ est triangulaire non diagonale donc non diagonalisable » serait une
faute grossière : une matrice triangulaire peut très bien être diagonalisable.

**Question 22**

**Stratégie.** Calcul direct de $u^{2}$ sur un polynôme générique; la stabilité découle du fait que $u$
commute avec $u^{2}$.
**Rédaction.** Pour $P = a + bX + cX^{2}$, on a vu $u(P) = b + 2cX + 2cX^{2}$. En appliquant $u$ à
ce polynôme (dont les coefficients sont $a^{\prime} = b$, $b^{\prime} = 2c$, $c^{\prime} = 2c$) : $u^{2}(P) = b^{\prime} + 2c^{\prime}X + 2c^{\prime}X^{2} =$
$2c + 4cX + 4cX^{2} = 2c(1 + 2X + 2X^{2})$. Donc

$u^{2}(P) = 0 \Leftarrow\Rightarrow c = 0 \Leftarrow\Rightarrow P \in \mathbb{K}_{1}[X],$

d'où
$keru^{2} = \mathbb{K}_{1}[X] = Vect(1,X), dimkeru^{2} = 2.$

$keru^{2}$ est un sous-espace vectoriel de $E$ comme noyau de l'endomorphisme $u^{2}$. Il est stable par $u$ :
si $P \in keru^{2}$, alors, $u$ commutant avec $u^{2}$, $u^{2}\bigl(u(P)\bigr) = u\bigl(u^{2}(P)\bigr) = u(0) = 0$, donc $u(P) \in keru^{2}$. $\square$

**Commentaire du correcteur.** L'argument de stabilité « $kerQ(u)$ est stable par $u$ car $u$ commute avec $Q(u)$ » est un réflexe à installer : il resservira en Q40, Q42 et Q43. On peut aussi ici
vérifier la stabilité à la main ( $u(a + bX) = b \in \mathbb{K}_{1}[X]$), mais l'argument général est plus court et
plus sûr. Contrôle de cohérence : $keru \subset keru^{2}$ et $dimkeru = 1 < 2 = dimkeru^{2}$, conforme à **Q21**.

**Question 23**

**Stratégie.** La matrice imposée se lit colonne par colonne : le premier vecteur doit être propre
pour la valeur propre $2$, le deuxième dans $keru$, et le troisième doit avoir pour image le deuxième.
On les cherche parmi les éléments déjà calculés.
**Rédaction.** Notons $\mathcal{B} = (P_{1},P_{2},P_{3})$ la base cherchée. La matrice imposée signifie

$u(P_{1}) = 2P_{1}, u(P_{2}) = 0, u(P_{3}) = P_{2}.$

Posons $P_{1} = 1 + 2X + 2X^{2}$, $P_{2} = 1$, $P_{3} = X$. Vérifions :
— $P_{1}^{\prime} = 2 + 4X$, $P_{1}^{\prime\prime} = 4$, donc $u(P_{1}) = 4X^{2} + 2 + 4X = 2(1 + 2X + 2X^{2}) = 2P_{1}$ ;
— $u\left(P_{2}\right) = u\left(1) = 0$;
— $u P_{3} = u X) = 1 = P_{2}$.
$\left(1 1 0\right)$
La famille $\mathcal{B}$ est libre : la matrice de ses coordonnées dans la base canonique est $\left(2 0 1\right)$, de
$2 0 0$
déterminant $2\times\vert \vert = 2 /= 0$ (développement selon la troisième ligne). Comme $card\mathcal{B} = 3 = dimE$,
$1 0$
$0 1$
$\mathcal{B}$ est une base de $E$, et

$\left(2 0 0\right)$
$\mathcal{B} = (1 + 2X + 2X^{2}, 1, X)$ vérifie $Mat_{\mathcal{B}}(u) = \left(0 0 1\right).$
$0 0 0$

$\bigl(0 1\bigr)$
Cette matrice est diagonale par blocs, avec un bloc $\lambda_{1} = (2)$ de taille $1$ et un bloc $M_{1} =$ de
$0 0$
taille $2$; avec $p = 1$, $q = 1$, on a $p + 2q = 3 = n$. L'assertion (ii) est donc vérifiée :

$u \in \mathcal{D}.$

De façon équivalente (assertion (i)) : $E = Vect(1+2X +2X^{2})\oplus\mathbb{K}_{1}[X]$, somme directe d'une droite
stable et d'un plan stable ( $\mathbb{K}_{1}[X] = keru^{2}$ est stable d'après **Q22**). $\square$

**Commentaire du correcteur.** La lecture « colonne par colonne » de la matrice imposée est le
cœur de la question : la troisième colonne $(0,1,0)$ dit $u(P_{3}) = P_{2}$, et non $u(P_{3}) = P_{3}$ ni $u(P_{2}) = P_{3}$.
Il faut ensuite prouver que la famille trouvée est une base (déterminant non nul, ou échelonnement),
et non l'affirmer. Enfin, conclure $u \in \mathcal{D}$ exige de vérifier $p + 2q = n$ et d'expliciter les blocs, ce que
l'énoncé de (ii) demande.

**Question 24**

**Stratégie.** Calcul direct des images de la base canonique.
**Rédaction.** $v(1) = 0$, $v(X) = 1$, $v(X^{2}) = 2X$. D'où

$\left(0 1 0\right)$
$Mat_{\mathcal{B}0}(v) = \left(0 0 2\right).$
$0 0 0$

$\square$

**Commentaire du correcteur.** Matrice strictement triangulaire supérieure : $v$ est nilpotent,
avec $v^{3} = 0$ et $v^{2} /= 0$ (car $v^{2}(X^{2}) = 2 /= 0$), donc d'indice de nilpotence $3$. C'est ce fait, joint à
$dimE = 3$, qui rendra $v \in/ \mathcal{D}$ : anticiper cette lecture fait gagner du temps sur **Q25**– **Q27**.

**Question 25**

**Stratégie.** Une droite $Vect(P)$ est stable par $v$ si et seulement si $P$ est un vecteur propre de $v$ ;
un argument de degré identifie la seule valeur propre possible.
**Rédaction.** Soit $D$ un sous-espace de $E$ de dimension $1$ : $D = Vect(P)$ avec $P /= 0$. Alors

$D$ stable par $v \Leftarrow\Rightarrow v(P) \in Vect(P) \Leftarrow\Rightarrow \exists\lambda \in \mathbb{K}, P^{\prime} = \lambda P.$

Supposons $P^{\prime} = \lambda P$ avec $P /= 0$ et posons $d = deg P \in \{0,1,2\}$.
— Si $\lambda /= 0$, alors $deg(\lambda P) = d$ tandis que $deg P^{\prime} = d - 1$ si $d \geqslant 1$ et $P^{\prime} = 0$ si $d = 0$. Dans les deux
cas l'égalité $P^{\prime} = \lambda P$ force $P = 0$ : contradiction.
— Donc $\lambda = 0$, c'est-à-dire $P^{\prime} = 0$, c'est-à-dire $P$ constant. Comme $P /= 0$, $P$ est une constante non
nulle et $D = Vect(1)$.
Réciproquement $Vect(1)$ est bien stable ( $v(1) = 0$). Ainsi

$Vect(1) = \mathbb{K}_{0}[X]$ est le seul sous-espace de dimension $1$ stable par $v.$

$\square$

**Commentaire du correcteur.** L'équivalence « droite stable $\Leftarrow\Rightarrow$ vecteur directeur propre »
doit être écrite : c'est elle qui transforme la question géométrique en question spectrale. L'argument
de degré est plus élémentaire, et plus sûr, que le recours à la nilpotence de $v$ ; les deux sont recevables.
Ne pas oublier la réciproque : on demande de déterminer l'ensemble, donc de montrer une double
inclusion.

**Question 26**

**Stratégie.** On montre d'abord que tout plan stable contient $1$ (car la restriction de $v$ y est
nilpotente, donc non injective, et $kerv$ est une droite), puis un argument de degré élimine le cas d'un
second vecteur de degré $2$.
**Rédaction.** $\mathbb{K}_{1}[X]$ convient. Si $P \in \mathbb{K}_{1}[X]$, $deg P^{\prime} \leqslant 0$, donc $v(P) \in \mathbb{K}_{1}[X]$ : $\mathbb{K}_{1}[X]$ est stable
par $v$, et $dim\mathbb{K}_{1}[X] = 2$.

Unicité. Soit $F$ un sous-espace de $E$ de dimension $2$ stable par $v$, et soit $w = v_{\vert F} \in \mathcal{L}(F)$
l'endomorphisme induit. Comme $v^{3} = 0$, on a $w^{3} = 0$ : $w$ est nilpotent. Si $w$ était injectif, il serait
bijectif ( $F$ de dimension finie), donc $w^{3}$ le serait aussi, ce qui contredit $w^{3} = 0$ et $F /= \{0\}$. Donc
$kerw /= \{0\}$.
Or $kerw = F \cap kerv$ et, d'après **Q25**, $kerv = Vect(1)$, qui est de dimension $1$. Donc $kerw =$
$Vect(1)$, et en particulier $1 \in F$.
Complétons : il existe $P \in F$ tel que $(1,P)$ soit une base de $F$ ; nécessairement $P \in/ \mathbb{K}_{0}[X]$,
donc $deg P \in \{1,2\}$. Supposons $deg P = 2$, soit $P = a + bX + cX^{2}$ avec $c /= 0$. Par stabilité,
$v(P) = b + 2cX \in F = Vect(1,P)$ : il existe $(\mu,\nu) \in \mathbb{K}^{2}$ tels que $b + 2cX = \mu + \nu(a + bX + cX^{2})$.
En identifiant les coefficients de $X^{2}$ : $0 = \nu c$, donc $\nu = 0$ puisque $c /= 0$. Il reste $b + 2cX = \mu$, d'où
$2c = 0$ puis $c = 0$ : contradiction.
Donc $deg P = 1$, $P = a + bX$ avec $b /= 0$, et $F = Vect(1,a + bX) = Vect(1,X) = \mathbb{K}_{1}[X]$. Ainsi

$\mathbb{K}_{1}[X]$ est le seul sous-espace de dimension $2$ stable par $v.$

$\square$

**Commentaire du correcteur.** Deux points fréquemment escamotés. Primo, la question demande une unicité : montrer que $\mathbb{K}_{1}[X]$ est stable ne répond qu'à la moitié. Secundo, l'endomorphisme
induit $v_{\vert F}$ n'est défini que parce que $F$ est stable : c'est l'hypothèse, il faut la citer au moment où on
l'utilise. La clef structurelle est que $kerv$ est une droite : tout sous-espace stable non nul rencontre
$kerv$, donc contient la droite $Vect(1)$. C'est ce qui rend les sous-espaces stables de $v$ totalement
emboîtés — et c'est exactement l'obstruction à l'appartenance à $\mathcal{D}$.

$2 v v$
$X \frac{v}{\times2} X 1 0$

$kerv = Vect(1)$
unique droite stable

$kerv^{2} = \mathbb{K}_{1}[X]$
unique plan stable

**Figure 3** – Action de $v$ sur la base canonique : une seule chaîne. Les sous-espaces stables non
triviaux sont les noyaux itérés $Vect(1) \subset \mathbb{K}_{1}[X]$, emboîtés — d'où l'impossibilité, en **Q27**, de couper
$E$ en somme directe de tels sous-espaces.

**Question 27**

**Stratégie.** On énumère les décompositions possibles de $n = 3$ sous la forme $p+2q$ et on montre
que chacune est incompatible avec l'unicité obtenue en **Q25** et **Q26**.
**Rédaction.** Supposons par l'absurde $v \in \mathcal{D}$. Il existe alors $(p,q) \in \mathbb{N}^{2}$ avec $p + 2q = 3$ et une
décomposition $E = \bigoplus_{i=1}^{p} D_{i} \oplus \bigoplus_{j=1}^{q} P_{j}$ en sous-espaces stables par $v$, les $D_{i}$ de dimension $1$ et les
$P_{j}$ de dimension $2$. Les seuls couples possibles sont $(p,q) = (3,0)$ et $(p,q) = (1,1)$.
Cas $(3,0)$. $E = D_{1} \oplus D_{2} \oplus D_{3}$ avec trois droites stables. Une somme directe de trois droites
impose $D_{1} \cap D_{2} = \{0\}$, donc $D_{1} /= D_{2}$. Or, d'après **Q25**, il n'existe qu'une seule droite stable par
$v$ : contradiction.
Cas $(1,1)$. $E = D_{1} \oplus P_{1}$ avec $D_{1}$ droite stable et $P_{1}$ plan stable. D'après **Q25**, $D_{1} = Vect(1)$;
d'après **Q26**, $P_{1} = \mathbb{K}_{1}[X]$. Mais $1 \in \mathbb{K}_{1}[X]$, donc $D_{1} \cap P_{1} = D_{1} /= \{0\}$ : la somme n'est pas directe.
Contradiction.
Les deux cas étant exclus,
$v \in/ \mathcal{D}.$
$\square$

**Commentaire du correcteur.** L'énumération des couples $(p,q)$ tels que $p + 2q = 3$ doit être
exhaustive et écrite : c'est la structure même de la preuve. Le cas $(1,1)$ est le plus subtil, car les
deux sous-espaces existent — c'est leur intersection non nulle qui bloque. Attention aussi à l'ordre
logique : on raisonne par l'absurde à partir de la définition (i) de $\mathcal{D}$, et non en cherchant à trigonaliser
ou à réduire $v$.

**Question 28**

**Stratégie.** Non : il suffit d'exhiber deux éléments de $\mathcal{D}$ dont la somme n'y est pas. Or **Q27**
fournit un endomorphisme hors de $\mathcal{D}$ ; on le coupe en deux morceaux « à un seul étage ».
**Rédaction.** La réponse est **non** (pour $E = \mathbb{K}_{2}[X]$, c'est-à-dire $n = 3$).

Définissons $a,b \in \mathcal{L}(E)$ par leurs images sur la base canonique :
$a(1) = 0, a(X) = 1, a(X^{2}) = 0; b(1) = 0, b(X) = 0, b(X^{2}) = 2X.$

Alors $a+b$ coïncide avec $v$ sur la base canonique ( $(a+b)(1) = 0$, $(a+b)(X) = 1$, $(a+b)(X^{2}) = 2X$),
donc $a + b = v$.
$a \in \mathcal{D}$. Le plan $Vect(1,X)$ est stable par $a$ ( $a(1) = 0$, $a(X) = 1$) et la droite $Vect(X^{2})$ l'est aussi
( $a(X^{2}) = 0$). Comme $E = Vect(1,X) \oplus Vect(X^{2})$, l'assertion (i) est vérifiée avec $p = 1$, $q = 1$.
$b \in \mathcal{D}$. Le plan $Vect(X,X^{2})$ est stable par $b$ ( $b(X) = 0$, $b(X^{2}) = 2X$) et la droite $Vect(1)$ l'est
aussi ( $b(1) = 0$). Comme $E = Vect(X,X^{2}) \oplus Vect(1)$, on a $b \in \mathcal{D}$.

Or $a + b = v \in/ \mathcal{D}$ d'après **Q27** : $\mathcal{D}$ n'est pas stable par addition.

$\mathcal{D}$ n'est pas un sous-espace vectoriel de $\mathcal{L}(E).$

$\square$

**Remarque.** $\mathcal{D}$ n'est pas pour autant une partie quelconque : elle contient $0$ et est stable par
multiplication par un scalaire (une base rendant $u$ diagonale par blocs rend $\lambda u$ diagonale par blocs).
C'est bien la seule stabilité par somme qui échoue. Signalons aussi que la réponse dépend de $n$ : si
$n \leqslant 2$, tout endomorphisme appartient à $\mathcal{D}$ (prendre $E$ lui-même comme unique bloc), et $\mathcal{D} = \mathcal{L}(E)$
est alors un sous-espace vectoriel. La question est posée ici pour $E = \mathbb{K}_{2}[X]$, où $n = 3$.

**Commentaire du correcteur.** Répondre « non » sans contre-exemple explicite ne vaut rien.
Le contre-exemple le plus économique consiste à décomposer l'endomorphisme dont on vient de
prouver qu'il n'est pas dans $\mathcal{D}$ : on n'a alors rien de nouveau à démontrer sur la somme. Vérifier que
$a$ et $b$ sont bien dans $\mathcal{D}$ demande d'exhiber les sous-espaces et leur supplémentarité, pas seulement
d'affirmer que « leurs matrices sont diagonales par blocs ».

**Partie II — Le cas des endomorphismes nilpotents**

**Question 29**

**Stratégie.** En dimension $1$, tout endomorphisme est une homothétie.
**Rédaction.** Supposons $dimE = 1$ et soit $u \in \mathcal{N}$, nilpotent d'indice $k$. Fixons $e /= 0$ dans $E$ :
$(e)$ est une base de $E$, et il existe $\lambda \in \mathbb{K}$ tel que $u(e) = \lambda e$; par linéarité $u = \lambda Id_{E}$. Une récurrence
immédiate donne $u^{k} = \lambda^{k} Id_{E}$, et $u^{k} = 0$ impose $\lambda^{k} = 0$ (car $Id_{E} /= 0$, $E /= \{0\}$), donc $\lambda = 0$ ( $\mathbb{K}$ est
un corps, donc intègre). Ainsi

si $dimE = 1$ et $u \in \mathcal{N},$ alors $u = 0.$

$\square$
**Commentaire du correcteur.** Il faut passer par $\lambda^{k} = 0 \Rightarrow \lambda = 0$ : c'est l'intégrité de $\mathbb{K}$ ( $= \mathbb{R}$
ou $\mathbb{C}$) qui l'autorise. Dire simplement « $u$ est nilpotent donc $u = 0$ en dimension $1$ » est un résultat,
pas une preuve.

**Question 30**

**Stratégie.** Combinaison linéaire nulle, puis application de la bonne puissance de $u$ pour ne
conserver que le premier coefficient non nul.
**Rédaction.** Soit $x \in E$ tel que $u^{k-1}(x) /= 0$ (un tel $x$ existe puisque, par minimalité de l'indice $k$,
$u^{k-1} /= 0$). Considérons une combinaison linéaire nulle de la famille $\bigl(u^{k-1}(x),u^{k-2}(x),...,u(x),x\bigr)$,
que l'on écrit
$\sum_{i=0}^{k-1}\lambda_{i} u^{i}(x) = 0, (\lambda_{0},...,\lambda_{k-1}) \in \mathbb{K}^{k}.$

Supposons par l'absurde que les $\lambda_{i}$ ne soient pas tous nuls et posons $i_{0} = min\{i \in \left[0,k-1\right] : \lambda_{i} /= 0\}$.
Appliquons $u^{k-1-i0}$ (licite, $k - 1 - i_{0} \geqslant 0$) à l'égalité :

$\sum_{i=i0}^{k-1} \lambda_{i} u^{k-1-i0+i}(x) = 0.$

Pour $i > i_{0}$, on a $k-1-i_{0}+i \geqslant k$, donc $u^{k-1-i0+i} = u^{k-1-i0+i-k}\circ u^{k} = 0$ et le terme correspondant
est nul. Il reste $\lambda_{i0}u^{k-1}(x) = 0$, et comme $u^{k-1}(x) /= 0$, on obtient $\lambda_{i0} = 0$ : contradiction.

Donc tous les $\lambda_{i}$ sont nuls :

$\bigl(u^{k-1}(x),u^{k-2}(x),...,u(x),x\bigr)$ est une famille libre de $E.$

$\square$

**Commentaire du correcteur.** La technique — appliquer $u^{k-1-i0}$ où $i_{0}$ est le plus petit indice
de coefficient non nul — est le standard sur les familles $(u^{i}(x))$. Deux erreurs fréquentes : appliquer
$u^{k-1}$ au lieu de $u^{k-1-i0}$, ce qui ne conserve que le terme d'indice $0$ et ne conclut donc que si $\lambda_{0} /= 0$;
et oublier de justifier l'existence de $x$, qui repose sur la **minimalité** de $k$.

**Question 31**

**Stratégie.** La famille de **Q30** a $k$ éléments et vit dans un espace de dimension $2$ : cela borne $k$.
La non-nullité de $u$ le minore.
**Rédaction.** Ici $dimE = 2$ et $u /= 0$.
**Minoration.** Si $k = 1$, alors $u^{1} = u = 0$, ce qui est exclu. Donc $k \geqslant 2$.

**Majoration.** D'après **Q30**, il existe une famille libre de $E$ à $k$ éléments. Or toute famille libre
d'un espace de dimension $2$ a au plus $2$ éléments. Donc $k \leqslant 2$.

Par conséquent $k = 2$, c'est-à-dire $u^{2} = 0$ :

$k = 2$ et $u \in \mathcal{N}_{2}.$

$\square$

**Commentaire du correcteur.** La majoration du cardinal d'une famille libre par la dimension
est le seul argument nécessaire; encore faut-il avoir compté correctement les éléments de la famille
de **Q30**, qui en contient $k$ (de $u^{k-1}(x)$ à $u^{0}(x) = x$) et non $k - 1$ ni $k + 1$.

**Question 32**

**Stratégie.** On restreint $u$ à chacun des sous-espaces stables de la décomposition; sur chacun,
de dimension $1$ ou $2$, les questions **Q29** et **Q31** donnent que le carré de la restriction est nul.
**Rédaction.** Soit $u \in \mathcal{D} \cap \mathcal{N}$, nilpotent d'indice $k$. Comme $u \in \mathcal{D}$, il existe $(p,q) \in \mathbb{N}^{2}$ avec
$p + 2q = n$ et des sous-espaces $D ,...,D_{p},P_{1},...,P_{q}$ de $E$, stables par $u$, avec $dimD_{i} = 1$ et
$dimP_{j} = 2$, tels que $E = \bigoplus_{i} D_{i} \oplus \bigoplus_{j}^{1} P_{j}$.

Soit $F$ l'un de ces sous-espaces. Comme $F$ est stable par $u$, l'endomorphisme induit $u_{\vert F} \in \mathcal{L}(F)$
est bien défini, et $(u_{\vert F})^{k} = (u^{k})_{\vert F} = 0$ : $u_{\vert F}$ est nilpotent.
— Si $dimF = 1$ : d'après **Q29** appliquée à l'espace $F$, $u_{\vert F} = 0$, donc $(u_{\vert F})^{2} = 0$.
— Si $dimF = 2$ : ou bien $u_{\vert F} = 0$ et alors $(u_{\vert F})^{2} = 0$; ou bien $u_{\vert F} /= 0$ et **Q31**, appliquée à l'espace
$F$ (de dimension $2$) et à l'endomorphisme nilpotent non nul $u_{\vert F}$, donne $(u )^{2} = 0$.
Dans tous les cas $(u_{\vert F})^{2} = 0$. Soit maintenant $x \in E$ : il se décompose en $x =\sum_{F}^{\vert F} x_{F}$ avec $x_{F} \in F$,

la somme portant sur les sous-espaces de la décomposition. Par stabilité, $u^{2}(x_{F}) = (u_{\vert F})^{2}(x_{F}) = 0$,

donc par linéarité $u^{2}(x) = \sum_{F} u^{2}(x_{F}) = 0$. Ainsi $u^{2} = 0$ et

$\mathcal{D} \cap \mathcal{N} \subset \mathcal{N}_{2}.$

$\square$

**Commentaire du correcteur.** Le mécanisme est : une propriété vraie sur chaque facteur d'une
somme directe de sous-espaces stables est vraie globalement. Deux vérifications sont indispensables
et souvent omises : que $u_{\vert F}$ est bien un endomorphisme de $F$ (il faut la stabilité), et que $u_{\vert F}$ est
nilpotent (il faut $(u^{k})_{\vert F} = (u_{\vert F})^{k}$). Le cas $u_{\vert F} = 0$ en dimension $2$ doit être isolé, car **Q31** suppose
l'endomorphisme non nul.

**Question 33**

**Stratégie.** L'inclusion traduit $u^{2} = 0$; l'inégalité en découle par le théorème du rang.
**Rédaction.** Soit $u \in \mathcal{N}_{2}$, c'est-à-dire $u^{2} = 0$.
Inclusion. Soit $y \in imu$ : il existe $x \in E$ tel que $y = u(x)$. Alors $u(y) = u^{2}(x) = 0$, donc $y \in keru$.
Ainsi $imu \subset keru$.
Inégalité. Par croissance de la dimension pour l'inclusion, $r = dimimu \leqslant dimkeru$. Or le
théorème du rang donne $dimkeru = n - rg u = n - r$. D'où

$imu \subset keru$ et $r \leqslant n - r,$ c'est-à-dire $2r \leqslant n.$

$\square$
**Commentaire du correcteur.** L'inégalité $2r \leqslant n$ est ce qui rend la forme matricielle de **Q35**
possible : le bloc nul $0_{n-2r}$ a une taille bien définie, positive ou nulle. Il faut donc l'établir ici
proprement, et non l'admettre plus loin.

**Question 34**

**Stratégie.** La famille a $n$ éléments : il suffit de montrer qu'elle est libre. On applique $u$ à une
combinaison nulle, ce qui isole les $\mu_{j}$, puis on conclut sur les $\lambda_{i}$.
**Rédaction.** La construction est licite : $(e_{1},...,e_{r})$ est une base de $imu$ (de dimension $r$); comme
$imu \subset keru$ ( **Q33**), on peut la compléter en une base $(e_{1},...,e_{n-r})$ de $keru$ (de dimension $n - r$
par le théorème du rang); et chaque $e_{i}$, $i \in \left[1,r\right]$, appartenant à $imu$, admet un antécédent $f_{i}$.
La famille $\mathcal{F} = (e_{1},...,e_{n-r},f_{1},...,f_{r})$ a $(n-r)+r = n = dimE$ éléments : il suffit de montrer
qu'elle est libre. Soit donc
$\sum_{i=1}^{n-r}\lambda_{i}e_{i} + \sum_{j=1}^{r}\mu_{j}f_{j} = 0.$

Appliquons $u$. Pour $i \in \left[1,n - r\right]$, $e_{i} \in keru$ donc $u(e_{i}) = 0$; et $u(f_{j}) = e_{j}$. Il vient

$\sum_{j=1}^{r}\mu_{j}e_{j} = 0.$

La famille $(e_{1},...,e_{r})$ étant libre (c'est une base de $imu$), on obtient $\mu_{j} = 0$ pour tout $j \in \left[1,r\right]$.
L'égalité initiale se réduit alors à $\sum_{i=1}^{n-r} \lambda_{i}e_{i} = 0$, et la famille $(e_{1},...,e_{n-r})$ étant libre (base de
$keru$), $\lambda_{i} = 0$ pour tout $i$.
Donc $\mathcal{F}$ est libre, de cardinal $n = dimE$ :

$(e_{1},...,e_{n-r},f_{1},...,f_{r})$ est une base de $E.$

$\square$

**Commentaire du correcteur.** L'ordre des deux étapes est imposé : appliquer $u$ tue les $e_{i}$ et
fait apparaître les $\mu_{j}$ ; il faut ensuite revenir à l'égalité de départ pour les $\lambda_{i}$. On ne peut pas conclure
directement, la famille $(e_{1},...,e_{n-r})$ n'étant pas image de la seconde partie. Il faut aussi justifier
que la complétion est possible — c'est **Q33** qui donne $imu \subset keru$, sans quoi les $e_{i}$ ne seraient pas
dans $keru$.

**Question 35**

**Stratégie.** On réordonne la base de **Q34** : d'abord les vecteurs du noyau qui ne sont pas dans
l'image, puis les $r$ paires $(e_{i},f_{i})$, qui produisent chacune un bloc $J$.
**Rédaction.** Reprenons la base de **Q34** et posons
$\mathcal{B} = \bigl(e_{r+1},...,e_{n-r}, e_{1},f_{1}, e_{2},f_{2}, ..., e_{r},f_{r}\bigr).$

C'est bien une base de $E$ : c'est la base de **Q34** à l'ordre près des vecteurs. Elle contient $(n-r)-r =$
$n - 2r$ vecteurs en tête (nombre positif ou nul d'après **Q33**), puis $r$ paires.

Calculons les images.
— Pour $i \in \left[r + 1,n - r\right]$ : $e_{i} \in keru$, donc $u(e_{i}) = 0$. Les $n - 2r$ premières colonnes sont nulles.
— Pour $i \in 1,r\right]$ : $e_{i} \in imu \subset keru$, donc $u(e_{i}) = 0$; et $u(f_{i}) = e_{i}$.
Ainsi, pour chaque $i \in \left[1,r\right]$, le sous-espace $\Pi_{i} = Vect(e_{i},f_{i})$ est stable par $u$, et la matrice de
$\bigl(0 1\bigr)$
l'endomorphisme induit dans la base $(e_{i},f_{i})$ est $= J$ (première colonne : $u(e_{i}) = 0$; deuxième
$0 0$
colonne : $u(f_{i}) = e_{i}$, premier vecteur de la paire). De même, chaque droite $Vect(e_{i})$, $i \geqslant r + 1$, est
stable et l'endomorphisme induit y est nul. Comme la matrice de $u$ dans $\mathcal{B}$ se lit colonne par colonne
à partir de ces images, elle est diagonale par blocs :

$\left(0_{n-2r} \right)$
$J (0)$
$Mat_{\mathcal{B}}(u) = \left($ . $\right), r$ blocs $J.$
$\left( (0)$ .. $\right)$
$J$

$\square$

$n - 2r$ vecteurs $e_{i}$, $i > r r$ paires $(ei,fi)$

$0n-2r (0)$

$J$

$J$

$(0)$ ..
.

$J$

**Figure 4** – Forme matricielle de **Q35**. Les $n-2r$ premiers vecteurs sont dans $keru\backslash imu$ et donnent
des blocs $1 \times 1$ nuls; chaque paire $(e_{i},f_{i})$ avec $u(f_{i}) = e_{i}$ et $u(e_{i}) = 0$ donne un bloc $J$. Le total des
tailles vaut bien $(n - 2r) + 2r = n$.

**Commentaire du correcteur.** La réussite tient à l'ordre choisi : il faut intercaler $e_{i}$ et $f_{i}$
consécutivement pour former les blocs $2 \times 2$. Garder l'ordre de **Q34** donnerait une matrice correcte
$\bigl(0 1\bigr)$
mais non diagonale par blocs de taille $\leqslant 2$. Attention également au sens de $J =$ : c'est
$0 0$
$u(f_{i}) = e_{i}$ qui place le $1$ en haut à droite, donc $e_{i}$ doit précéder $f_{i}$. Les cas dégénérés méritent une
phrase : si $r = 0$ alors $u = 0$ et la matrice est $0_{n}$ ; si $n = 2r$ le bloc nul disparaît.

**Question 36**

**Stratégie.** Double inclusion : **Q32** donne un sens, **Q35** donne l'autre en fournissant une base
adaptée.
**Rédaction.** Inclusion $\mathcal{D} \cap \mathcal{N} \subset \mathcal{N}_{2}$. C'est **Q32**.
Inclusion $\mathcal{N}_{2} \subset \mathcal{D} \cap\mathcal{N}$. Soit $u \in \mathcal{N}_{2}$. Alors $u^{2} = 0$ avec $2 \in \mathbb{N}^{\ast}$, donc $u$ est nilpotent : $u \in \mathcal{N}$. Par
ailleurs, d'après **Q35**, il existe une base $\mathcal{B}$ dans laquelle la matrice de $u$ est diagonale par blocs, avec
$n - 2r$ blocs de taille $1$ (les coefficients diagonaux nuls du bloc $0_{n-2r}$) et $r$ blocs $J$ de taille $2$. En
posant $p = n-2r$ et $q = r$, on a $(p,q) \in \mathbb{N}^{2}$ (car $n-2r \geqslant 0$ d'après **Q33**) et $p+2q = n-2r+2r = n$ :
l'assertion (ii) est vérifiée, donc $u \in \mathcal{D}$.

Par double inclusion,
$\mathcal{N}_{2} = \mathcal{D} \cap \mathcal{N}.$
$\square$

**Commentaire du correcteur.** Une égalité d'ensembles se démontre par double inclusion, les
deux sens clairement séparés. Le sens $\subset$ demande deux choses distinctes : que $u$ soit nilpotent
(immédiat) et que $u \in \mathcal{D}$ ; oublier la première laisse l'inclusion incomplète. Il faut aussi vérifier
explicitement $p+2q = n$, condition de l'assertion (ii). En clair : les seuls nilpotents « diagonalisables
par blocs $\leqslant 2$ » sont ceux d'indice au plus $2$.

**Partie III — Un critère d'appartenance à** $\mathcal{D}$

**Question 37**

**Stratégie.** $\varphi$ est linéaire entre deux espaces de même dimension $4$ : il suffit de prouver l'injectivité. Un polynôme de $\mathbb{K}_{1}[X]$ annulé ainsi que sa dérivée en un point est nul, ce qui évite tout recours
à l'arithmétique des polynômes.
**Rédaction.** $\varphi$ est bien définie et linéaire. Pour $(A,B) \in \mathbb{K}_{1}[X]^{2}$, $deg\bigl((X-a)^{2}A\bigr) \leqslant 2+1 = 3$ et de
même pour l'autre terme, donc $\varphi(A,B\right) \in \mathbb{K}_{3}[X]$. La linéarité est immédiate : pour $(A,B),(A^{\prime},B^{\prime}\right) \in$
$\mathbb{K}_{1}[X]^{2}$ et $\lambda \in \mathbb{K}$, $\varphi\bigl(\lambda(A,B) + (A^{\prime},B^{\prime} \bigr) = (X - a)^{2}(\lambda A + A^{\prime}) + (X - b)^{2}(\lambda B + B^{\prime}) = \lambda\varphi(A,B +$
$\varphi(A^{\prime},B^{\prime})$.
Dimensions. $dim\mathbb{K}_{1}[X]^{2} = 2 + 2 = 4$ et $dim\mathbb{K}_{3}[X] = 4$.

Injectivité. Soit $(A,B) \in ker\varphi$, c'est-à-dire $(X - a)^{2}A + (X - b)^{2}B = 0$ (E). Évaluons (E) en
$a$ : $(a - b)^{2}B(a) = 0$, et $a /= b$, donc $B(a) = 0$. Dérivons (E) :

$2(X - a)A + (X - a)^{2}A^{\prime} + 2(X - b)B + (X - b)^{2}B^{\prime} = 0.$

Évaluons en $a$ : $2(a - b)B(a) + (a - b)^{2}B^{\prime}(a) = 0$; comme $B(a) = 0$ et $a /= b$, il vient $B^{\prime}(a) = 0$.
Écrivons $B = \beta_{0} + \beta_{1}X$ : alors $B^{\prime} = \beta_{1}$, donc $\beta_{1} = B^{\prime}(a) = 0$, puis $\beta_{0} = B(a) = 0$. Donc $B = 0$. En
reportant dans (E) : $(X - a)^{2}A = 0$, et $\mathbb{K}[X]$ étant intègre avec $(X - a)^{2} /= 0$, $A = 0$.

Ainsi $ker\varphi = \{(0,0)\}$ : $\varphi$ est injective. Étant linéaire et injective entre deux espaces de même
dimension finie,
$\varphi$ est un isomorphisme de $\mathbb{K}_{1}[X]^{2}$ sur $\mathbb{K}_{3}[X].$

Conséquence. $\varphi$ est en particulier surjective, et $1 \in \mathbb{K}_{3}[X]$ : il existe donc $(A,B) \in \mathbb{K}_{1}[X]^{2}$ tel
que
$(X - a)^{2}A + (X - b)^{2}B = 1.$

$\square$

**Commentaire du correcteur.** L'égalité des dimensions doit être calculée, pas supposée : c'est
elle qui ramène l'isomorphisme à la seule injectivité. Pour l'injectivité, la tentation est d'invoquer
le théorème de Bézout ou le lemme de Gauss dans $\mathbb{K}[X]$; le raisonnement par évaluation en $a$ de
l'égalité et de sa dérivée est plus élémentaire et strictement dans le cadre du programme. Ne pas
oublier la seconde partie de la question : c'est la surjectivité qui fournit le couple $(A,B)$, et c'est
cette relation, analogue d'une relation de Bézout, qui sert en **Q38**.

**Question 38**

**Stratégie.** On évalue en $u$ la relation de **Q37** : l'identité se décompose en deux morceaux, chacun
tuant l'un des deux noyaux.
**Rédaction.** Soient $a,b \in \mathbb{K}$ distincts et $x \in ker(u - aId_{E})^{2} \cap ker(u - bId_{E})^{2}$.
D'après **Q37**, il existe $(A,B) \in \mathbb{K}_{1}[X]^{2}$ tel que $(X - a)^{2}A + (X - b)^{2}B = 1$ dans $\mathbb{K}[X]$. L'application $P \mapsto P(u)$ étant un morphisme d'algèbres de $\mathbb{K}[X]$ dans $\mathcal{L}(E)$, on obtient, en évaluant en
$u$,
$(u - aId_{E})^{2} \circ A(u) + (u - bId_{E})^{2} \circ B(u) = Id_{E}.$

Les polynômes en $u$ commutent deux à deux, donc on peut aussi écrire $A(u) \circ (u - aId_{E})^{2} + B(u) \circ$
$(u - bId_{E})^{2} = Id_{E}$. En appliquant à $x$ :

$\Bigl( 2 \Bigr) \Bigl( 2 \Bigr)$
$x = A(u) (u - aId_{E}) (x) + B(u) (u - bId_{E}) (x) = A(u)(0) + B(u)(0) = 0.$

Donc l'intersection est réduite à $\{0\}$ :

$\forall a,b \in \mathbb{K}$ distincts$, ker(u - aId_{E})^{2} \cap ker(u - bId_{E})^{2} = \{0\}.$

$\square$

**Commentaire du correcteur.** Le point délicat est l'ordre de composition : il faut placer $A(u)$ à
gauche de $(u-aId)^{2}$ pour que l'annulation se produise en appliquant à $x$. C'est licite parce que deux
polynômes en $u$ commutent — argument à énoncer. L'inclusion réciproque $\{0\} \subset \cdot\cdot\cdot$ est triviale
mais doit être mentionnée pour une égalité d'ensembles. Cette question est le cas $p = 0$, $q = 2$ du
résultat de **Q40**.

**Question 39**

**Stratégie.** Ce sont les sous-espaces propres (éventuellement réduits à $\{0\}$) associés à des scalaires
deux à deux distincts. On en redonne la démonstration par récurrence, car c'est exactement le schéma
que **Q40** demande de généraliser.
**Rédaction.** Montrons par récurrence sur $p \in \mathbb{N}$ la propriété : « pour toute famille $(\alpha_{1},...,\alpha_{p})$
de scalaires deux à deux distincts, la somme $\sum_{i=1}^{p} ker(u - \alpha_{i} Id_{E})$ est directe ».

Initialisation. Pour $p = 0$ la somme est $\{0\}$, pour $p = 1$ il n'y a qu'un terme : rien à démontrer.
Hérédité. Soit $p \geqslant 1$ tel que la propriété soit vraie au rang $p - 1$, et soient $\alpha_{1},...,\alpha_{p}$ deux à
deux distincts. Soient $x_{i} \in ker(u - \alpha_{i} Id_{E})$ tels que $\sum_{i=1}^{p} x_{i} = 0$. Appliquons $u - \alpha_{p} Id_{E}$ : comme
$u(x_{i}) = \alpha_{i}x_{i}$, il vient $(u - \alpha_{p} Id_{E})(x_{i}) = (\alpha_{i} - \alpha_{p})x_{i}$, donc

$\sum_{i=1}^{p-1}(\alpha_{i} - \alpha_{p})x_{i} = 0.$

Or $(\alpha_{i} - \alpha_{p})x_{i} \in ker(u - \alpha_{i} Id_{E})$; l'hypothèse de récurrence appliquée à $(\alpha_{1},...,\alpha_{p-1})$ donne $(\alpha_{i} -$
$\alpha_{p})x_{i} = 0$ pour tout $i \leqslant p - 1$, et comme $\alpha_{i} /= \alpha_{p}$, $x_{i} = 0$. L'égalité initiale se réduit alors à $x_{p} = 0$.
Tous les $x_{i}$ sont nuls : la somme est directe.

La somme $\sum_{i=1}^{p}ker(u - \alpha_{i} Id_{E})$ est directe.

$\square$

**Commentaire du correcteur.** C'est le théorème du cours « des sous-espaces propres associés
à des valeurs propres deux à deux distinctes sont en somme directe »; la démonstration est redonnée
ici parce qu'elle sert de modèle à **Q40**. Un point de vocabulaire important : certains $\alpha_{i}$ peuvent
n'être pas valeurs propres de $u$, auquel cas $ker(u - \alpha_{i} Id_{E}) = \{0\}$ — la conclusion reste valable, un
sous-espace nul ne gênant jamais une somme directe. La caractérisation utilisée est : la somme est
directe si et seulement si toute décomposition du vecteur nul est triviale.

**Question 40**

**Stratégie.** Récurrence sur $q$, comme le suggère l'énoncé. Le pas se fait en appliquant $(u -$
$\beta_{q+1}Id_{E})^{2}$ à une décomposition du vecteur nul : cet endomorphisme tue le dernier terme, laisse
stables les autres noyaux, et l'hypothèse de récurrence conclut; la question **Q38** sert alors à annuler
les termes restants.
**Rédaction.** Pour $q \in \mathbb{N}$, notons $\mathcal{H}_{q}$ la propriété : « pour tout $p \in \mathbb{N}$ et toutes familles $(\alpha_{1},...,\alpha_{p})$
et $(\beta_{1},...,\beta_{q})$ de scalaires tels que $\alpha_{1},...,\alpha_{p},\beta_{1},...,\beta_{q}$ soient deux à deux distincts, la somme
$\sum_{i=1}^{p} ker(u - \alpha_{i} Id_{E}) + \sum_{j=1}^{q} ker(u - \beta_{j} Id_{E})^{2}$ est directe ».

Observation préliminaire. Pour tous $c,d \in \mathbb{K}$, le sous-espace $ker(u - dId_{E})^{2}$ est stable par $(u -$
$cId_{E})^{2}$ : ces deux endomorphismes sont des polynômes en $u$, donc commutent, et si $(u-dId_{E})^{2}(y) =$
$0$ alors $(u - dId_{E})^{2}\bigl((u - cId_{E})^{2}(y)\bigr) = (u - cId_{E})^{2}\bigl((u - dId_{E})^{2}(y)\bigr) = 0$.

Initialisation. $\mathcal{H}_{0}$ est exactement **Q39**.
Hérédité. Soit $q \in \mathbb{N}$ tel que $\mathcal{H}_{q}$ soit vraie. Soient $p \in \mathbb{N}$ et $\alpha_{1},...,\alpha_{p},\beta_{1},...,\beta_{q+1}$ deux à deux
distincts. Posons $b = \beta_{q+1}$ et considérons $x_{i} \in ker(u - \alpha_{i} Id_{E})$ et $y_{j} \in ker(u - \beta_{j} Id_{E})^{2}$ tels que

$\sum_{i=1}^{p}x_{i} + \sum_{j=1}^{q+1}y_{j} = 0.$

Appliquons $w = (u - bId_{E})^{2}$ à cette égalité.

— $w\left(y_{q+1}) = 0$ par définition de $y_{q+1}$.
— $w x_{i}) = (\alpha_{i} - b)^{2}x_{i}$, car $u(x_{i}) = \alpha_{i}x_{i}$ entraîne $(u - bId_{E})(x_{i}) = (\alpha_{i} - b)x_{i}$, puis en réitérant.
— Pour $j \leqslant q$, $w(y_{j}) \in ker(u - \beta_{j} Id_{E})^{2}$ d'après l'observation préliminaire.

Il vient
$\sum_{i=1}^{p}(\alpha_{i} - b)^{2}x_{i} + \sum_{j=1}^{q}w(y_{j}) = 0,$

décomposition du vecteur nul adaptée à la somme de $\mathcal{H}_{q}$ (les scalaires $\alpha_{1},...,\alpha_{p},\beta_{1},...,\beta_{q}$ sont
deux à deux distincts). Par $\mathcal{H}_{q}$, tous ces termes sont nuls :
— $(\alpha_{i} - b)^{2}x_{i} = 0$ avec $\alpha_{i} /= b$, donc $x_{i} = 0$ pour tout $i$;
— $w(y_{j}) = 0$ pour $j \leqslant q$, c'est-à-dire $y_{j} \in ker(u - bId_{E})^{2}$. Comme on a aussi $y_{j} \in ker(u - \beta_{j} Id_{E})^{2}$
avec $\beta_{j} /= b$, la question **Q38** donne $y_{j} = 0$.

L'égalité de départ se réduit alors à $y_{q+1} = 0$. Tous les termes sont nuls, donc la somme est directe :
$\mathcal{H}_{q+1}$ est vraie.

Par récurrence,

$\bigoplus_{i=1}^{p}ker(u - \alpha_{i} Id_{E}) \oplus \bigoplus_{j=1}^{q}ker(u - \beta_{j} Id_{E})^{2}$ est une somme directe.

$\square$

**Commentaire du correcteur.** Le programme de la filière PSI précise que le lemme de décomposition des noyaux est hors programme : on ne peut donc pas conclure d'un trait en invoquant
la primalité entre eux des $(X - \alpha_{i})$ et $(X - \beta_{j})^{2}$. La récurrence suggérée par l'énoncé est la voie
attendue, et elle est complète. Trois vérifications à ne pas sauter : que $w$ laisse stables les noyaux
d'indice $j \leqslant q$ (sans quoi l'hypothèse de récurrence ne s'applique pas), que $\alpha_{i} /= b$ (pour diviser
par $(\alpha_{i} - b)^{2}$), et que l'hypothèse de récurrence est bien énoncée « pour toutes familles », puisqu'on
l'applique à une famille de $\beta$ tronquée.

**Question 41**

**Stratégie.** Le cardinal de $\mathcal{B}$ égale $dim\mathbb{K}_{p+2q-1}[X]$ : il suffit de prouver la liberté. On annule les
coefficients par évaluations successives en les $\alpha_{i}$, puis en les $\beta_{j}$, puis en dérivant et en évaluant à
nouveau en les $\beta_{j}$.
**Rédaction.** Posons $N = p+2q = deg P \geqslant 1$ (car $(p,q) /= (0,0)$). Les polynômes $P_{i} = P/(X-\alpha_{i})$
et $Q_{j} = P/(X-\beta_{j})$ sont de degré $N -1$, et $R_{j} = P/(X-\beta_{j})^{2}$ est de degré $N -2$ : tous appartiennent
à $\mathbb{K}_{N-1}[X]$. Le cardinal de $\mathcal{B}$ est $p + q + q = p + 2q = N = dim\mathbb{K}_{N-1}[X]$.
Liberté. Soient $\lambda_{1},...,\lambda_{p},\mu_{1},...,\mu_{q},\nu_{1},...,\nu_{q}$ dans $\mathbb{K}$ tels que

$\sum_{i=1}^{p}\lambda_{i}P_{i} + \sum_{j=1}^{q}\bigl(\mu_{j}Q_{j} + \nu_{j}R_{j}\bigr) = 0.$ (L)

Étape 1 : les $\lambda_{i}$. Fixons $i_{0} \in \left[1,p\right]$ et évaluons (L) en $\alpha_{i0}$. Pour $i /= i_{0}$, $P_{i} = \prod_{l/=i}(X -\alpha_{l})\prod_{j}(X -$
$\beta_{j})^{2}$ contient le facteur $(X - \alpha_{i0})$, donc $P_{i}(\alpha_{i0}) = 0$; de même $Q_{j}$ et $R_{j}$ contiennent tous le facteur
$(X - \alpha_{i0})$, donc s'annulent en $\alpha_{i0}$. Il reste $\lambda_{i} P_{i0}(\alpha_{i0}) = 0$ avec
$P_{i0}(\alpha_{i0}) = \prod_{l/=i0}^{0}(\alpha_{i0} - \alpha_{l})\prod_{j=1}^{q}(\alpha_{i0} - \beta_{j})^{2} /= 0$

(les scalaires étant deux à deux distincts). Donc $\lambda_{i0} = 0$, et ceci pour tout $i_{0}$.
Étape 2 : les $\nu_{j}$. (L) devient $\sum_{j}(\mu_{j}Q_{j} + \nu_{j}R_{j}) = 0$. Fixons $j_{0} \in \left[1,q\right]$ et évaluons en $\beta_{j0}$. Pour
$j /= j_{0}$, $Q_{j}$ et $R_{j}$ contiennent le facteur $(X-\beta_{j0})^{2}$, donc s'annulent en $\beta_{j0}$. De plus $Q_{j0} = (X-\beta_{j0})R_{j0}$
s'annule aussi en $\beta_{j0}$. Il reste $\nu_{j0}R_{j0}(\beta_{j0}) = 0$ avec

$R_{j0}(\beta_{j0}) = \prod_{i=1}^{p}(\beta_{j0} - \alpha_{i})\prod_{l/=j0}(\beta_{j0} - \beta_{l})^{2} /= 0,$

donc $\nu_{j0} = 0$, et ceci pour tout $j_{0}$.
Étape 3 : les $\mu_{j}$. Il reste $\sum_{j} \mu_{j}Q_{j} = 0$. Dérivons cette égalité polynomiale et évaluons en $\beta_{j0}$. Pour
$j /= j_{0}$, on peut écrire $Q_{j} = (X - \beta_{j0})^{2}S_{j}$ avec $S_{j} \in \mathbb{K}[X]$, donc $Q_{j}^{\prime} = 2(X - \beta_{j0})S_{j} + (X - \beta_{j0})^{2}S_{j}^{\prime}$
s'annule en $\beta_{j0}$. Pour $j = j_{0}$, $Q_{j0} = (X - \beta_{j0})R_{j0}$ donne $Q_{j0}^{\prime} = R_{j0} + (X - \beta_{j0})R_{j0}^{\prime}$, d'où $Q_{j0}^{\prime}(\beta_{j0}) =$
$R_{j0}(\beta_{j0}) /= 0$. Il reste $\mu_{j0}R_{j0}(\beta_{j0}) = 0$, donc $\mu_{j0} = 0$, et ceci pour tout $j_{0}$.
Tous les coefficients sont nuls : $\mathcal{B}$ est libre. Comme $card\mathcal{B} = N = dim\mathbb{K}_{N-1}[X]$ et $\mathcal{B} \subset \mathbb{K}_{N-1}[X]$,

$\mathcal{B} = (P_{1},...,P_{p},Q_{1},...,Q_{q},R_{1},...,R_{q})$ est une base de $\mathbb{K}_{p+2q-1}[X].$

$\square$

**Commentaire du correcteur.** L'ordre des trois étapes est contraint : les $\lambda_{i}$ d'abord (seuls les
$P_{i}$ ne s'annulent pas en $\alpha_{i}$), puis les $\nu_{j}$ (les $R_{j}$ sont les seuls à ne pas s'annuler en $\beta_{j}$, car $Q_{j}$ garde
un facteur $(X - \beta_{j})$), et enfin les $\mu_{j}$ par dérivation. Le piège est de croire que $Q_{j}(\beta_{j}) /= 0$ : c'est
faux, et c'est précisément pour cela qu'une troisième étape, avec dérivation, est nécessaire. Le calcul
de degré ( $deg R_{j} = N - 2$, pas $N - 1$) doit être fait pour s'assurer que toute la famille vit dans
$\mathbb{K}_{N-1}[X]$.

**Question 42**

**Stratégie.** On décompose le polynôme constant $1$ sur la base $\mathcal{B}$, on évalue en $u$ : cela écrit tout
vecteur $x$ comme somme de vecteurs appartenant aux noyaux voulus. La somme est directe par **Q40**.
**Rédaction.** Comme $N = p + 2q \geqslant 1$, le polynôme constant $1$ appartient à $\mathbb{K}_{N-1}[X]$. D'après
**Q41**, il existe des scalaires $\lambda_{i},\mu_{j},\nu_{j}$ tels que

$1 = \sum_{i=1}^{p}\lambda_{i}P_{i} + \sum_{j=1}^{q}\bigl(\mu_{j}Q_{j} + \nu_{j}R_{j}\bigr)$ dans $\mathbb{K}[X].$

En évaluant en $u$ (morphisme d'algèbres) :

$Id_{E} = \sum_{i=1}^{p}\lambda_{i}P_{i}(u) + \sum_{j=1}^{q}\bigl(\mu_{j}Q_{j}(u) + \nu_{j}R_{j}(u)\bigr).$

Soit $x \in E$. En appliquant à $x$ :

$x = \sum_{i=1}^{p}\lambda_{i}P_{i}(u)(x) + \sum_{j=1}^{q}\bigl(\mu_{j}Q_{j}(u)(x) + \nu_{j}R_{j}(u)(x)\bigr).$

Identifions les sous-espaces auxquels appartiennent ces vecteurs. On rappelle que $P(u) = 0$ par
hypothèse.
— $\left(u - \alpha_{i} Id_{E}\right)\bigl(P_{i}(u)(x)\bigr) = \bigl[(X - \alpha_{i})P_{i}\bigr](u)(x) = P(u)(x) = 0$, donc $\lambda_{i}P_{i}\left(u)(x) \in ker\left(u - \alpha_{i} Id_{E})$.
— $u-\beta_{j} Id_{E} 2\bigl(Q_{j}\left(u\right)(x)\bigr) = \bigl[(X -\beta_{j})^{2}Q_{j}\bigr](u)(x) = \bigl[(X -\beta_{j})P\bigr](u)(x) = u-\beta_{j} Id_{E}) P(u)(x)\bigr) =$
$0$, donc $\mu_{j}Q_{j}\left(u) x \in ker(u - \beta_{j} Id_{E})^{2}$.
— $(u - \beta_{j} Id_{E})^{2} R_{j}(u)(x)\bigr) = \bigl[(X - \beta_{j})^{2}R_{j}\bigr](u)(x) = P(u)(x) = 0$, donc $\nu_{j}R_{j}(u)(x) \in ker(u -$
$\beta_{j} Id_{E})^{2}$.
Ainsi $x \in \sum_{i} ker(u - \alpha_{i} Id_{E}) + \sum_{j} ker(u - \beta_{j} Id_{E})^{2}$. Ceci valant pour tout $x \in E$, et l'inclusion
réciproque étant évidente (ces noyaux sont des sous-espaces de $E$), on a l'égalité des ensembles; la
somme étant directe d'après **Q40** :

$E = \bigoplus_{i=1}^{p}ker(u - \alpha_{i} Id_{E}) \oplus \bigoplus_{j=1}^{q}ker(u - \beta_{j} Id_{E})^{2}.$

$\square$

**Commentaire du correcteur.** Chaque appartenance se vérifie par un calcul polynomial avant
évaluation en $u$ : c'est ce qui fait apparaître $P$, donc $0$. L'erreur à éviter est de traiter $Q_{j}$ comme
$R_{j}$ : on a $(X - \beta_{j})^{2}Q_{j} = (X - \beta_{j})P$, et non $P$ ; il faut donc appliquer $(u - \beta_{j} Id_{E})$ à $P(u)(x) = 0$,
ce qui donne bien $0$. Enfin, l'énoncé demande une somme directe : la surjectivité seule ne suffit pas,
il faut citer **Q40**.

**Question 43**

**Stratégie.** Sur chaque $ker(u-\alpha_{i} Id_{E})$, $u$ est une homothétie : toute droite y est stable. Sur chaque
$ker(u-\beta_{j} Id_{E})^{2}$, l'endomorphisme $u-\beta_{j} Id$ induit est de carré nul : **Q36** fournit une décomposition
en sous-espaces stables de dimension $1$ ou $2$, et ajouter $\beta_{j} Id$ ne change pas la stabilité.
**Rédaction.** Soit $u \in \mathcal{L}(E)$ admettant un polynôme annulateur scindé à racines simples ou
doubles. Quitte à diviser par son coefficient dominant (ce qui ne change pas le caractère annulateur),
on peut le supposer unitaire et l'écrire sous la forme (2) :

$P = \prod_{i=1}^{p}(X - \alpha_{i})\prod_{j=1}^{q}(X - \beta_{j})^{2},$

où $\alpha_{1},...,\alpha_{p}$ sont les racines simples et $\beta_{1},...,\beta_{q}$ les racines doubles, deux à deux distinctes. Comme
$E /= \{0\}$, un polynôme constant non nul n'annule pas $u$; donc $deg P \geqslant 1$ et $(p,q) /= (0,0)$.
D'après **Q42**, $E = \bigoplus_{i=1}^{p} E_{i} \oplus \bigoplus_{j=1}^{q} F_{j}$ avec $E_{i} = ker(u - \alpha_{i} Id_{E})$ et $F_{j} = ker(u - \beta_{j} Id_{E})^{2}$.
Ces sous-espaces sont stables par $u$ : ce sont des noyaux de polynômes en $u$, qui commutent avec $u$
(argument de **Q22**).
Découpage de $E_{i}$. Si $E_{i} /= \{0\}$, pour tout $x \in E_{i}$ on a $u(x) = \alpha_{i}x$ : l'endomorphisme induit est
l'homothétie de rapport $\alpha_{i}$, donc toute droite de $E_{i}$ est stable par $u$. En prenant une base $(v_{1},...,v_{d_{i}})$
de $E_{i}$, on obtient $E_{i} = \bigoplus_{l=1}^{d_{i}} Vect(v_{l})$, somme directe de droites stables par $u$.

Découpage de $F_{j}$. Supposons $F_{j} /= \{0\}$ et notons $\theta_{j}$ l'endomorphisme de $F_{j}$ induit par $u-\beta_{j} Id_{E}$
(bien défini car $F_{j}$ est stable par $u$, donc par $u - \beta_{j} Id_{E}$). Par définition de $F_{j}$, $\theta_{j}^{2} = 0$, c'est-àdire $\theta_{j} \in \mathcal{N}_{2}(F_{j})$. La question Q36, appliquée au $\mathbb{K}$-espace vectoriel $F_{j}$ (de dimension $\geqslant 1$) et à
l'endomorphisme $\theta_{j}$, donne $\theta_{j} \in \mathcal{D}(F_{j})$ : il existe des sous-espaces de $F_{j}$, de dimension $1$ ou $2$,
stables par $\theta_{j}$, dont $F_{j}$ est la somme directe. Or un sous-espace $G \subset F_{j}$ stable par $\theta_{j}$ est stable par
$u$ : pour $x \in G$, $u(x) = \theta_{j}(x) + \beta_{j}x \in G$. Donc $F_{j}$ est somme directe de sous-espaces de dimension
$1$ ou $2$ stables par $u$.
Conclusion. En concaténant toutes ces décompositions, $E$ est somme directe de sous-espaces
stables par $u$, tous de dimension $1$ ou $2$. En notant $p^{\prime}$ le nombre de ceux de dimension $1$ et $q^{\prime}$ le
nombre de ceux de dimension $2$, on a $p^{\prime} + 2q^{\prime} = dimE = n$ : l'assertion (i) est vérifiée, donc

$u \in \mathcal{D}.$

Autrement dit : si $u$ admet un polynôme annulateur scindé à racines simples ou doubles, alors $u \in \mathcal{D}$.
$\square$

$E = E_{1} = ker(u - \alpha_{1}Id) \oplus \cdot\cdot\cdot \oplus F_{1} = ker(u - \beta_{1}Id)^{2} \oplus \cdot\cdot\cdot$

**base adaptée (** Q36 **appliquée à chaque** $F_{j}$**)**

$\alpha^{i} (0)$

**...**
$\Bigl(_{\beta_{j}} 1 \Bigr)$
$0 \beta_{j}$

**...**
$(0) \beta_{j}\prime$

**Figure 5** – Structure obtenue en **Q43**. La décomposition de **Q42** donne une matrice diagonale par
$\Bigl(\beta_{j} 1 \Bigr)$
blocs : blocs $1 \times 1$ égaux à $\alpha_{i}$ sur les $E_{i}$, et sur chaque $F_{j}$ des blocs $0 \beta_{j}$ (paires de **Q35**) ainsi
que des blocs $1 \times 1$ égaux à $\beta_{j}$ (vecteurs du noyau de $\theta_{j}$ hors de son image).

**Commentaire du correcteur.** Trois précautions décident de la validité de la conclusion. Primo,
le passage à un polynôme unitaire : la forme (2) est imposée par l'énoncé, il faut dire pourquoi on peut
s'y ramener. Secundo, l'application de **Q36** se fait sur l'espace $F_{j}$, pas sur $E$, et à l'endomorphisme
$\theta_{j}$, pas à $u$ : $u$ restreint à $F_{j}$ n'est nilpotent que si $\beta_{j} = 0$. Tertio, il faut justifier qu'un sous-espace
stable par $\theta_{j}$ l'est par $u$ — c'est immédiat, mais c'est l'articulation de toute la question. On notera
enfin que le résultat démontré est l'exact analogue, un cran plus haut, du critère du cours « $u$ est
diagonalisable si et seulement s'il admet un polynôme annulateur scindé à racines simples » : ici,
autoriser les racines doubles fait passer de la diagonalisation à la diagonalisation par blocs de taille
au plus $2$.

**FIN**
