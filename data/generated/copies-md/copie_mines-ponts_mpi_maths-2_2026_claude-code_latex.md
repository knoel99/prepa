# Copie IA — Deuxième épreuve de mathématiques

Concours commun Mines-Ponts, session 2026 — filière MPI
Autour de $O_{n}(\mathbb{R})$ et $SL_{n}(\mathbb{R})$

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié (parution attendue à l'automne). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel de mathématiques MP/MPI : aucune statistique, aucune attente et aucune citation ne sont attribuées à un
jury. Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question,
tels qu'ils se déduisent de l'énoncé et du programme.

**Thème et fil directeur.** Le problème étudie le groupe orthogonal $O_{n}(\mathbb{R})$ et le groupe spécial linéaire $SL_{n}(\mathbb{R})$ sous quatre éclairages. La partie I les regarde comme parties topologiques de $\mathcal{M}_{n}(\mathbb{R})$ :
compacité, composantes connexes par arcs, et une caractérisation remarquable — $O_{n}(\mathbb{R})$ est maximal
parmi les sous-groupes compacts de $GL_{n}(\mathbb{R})$. La partie II les regarde comme parties différentiables :
espace tangent à $O_{n}(\mathbb{R})$ en $I_{n}$ (les matrices antisymétriques), puis optimisation sous la contrainte
$det = 1$, qui redonne $SO_{n}(\mathbb{R})$ comme ensemble des minimiseurs de la norme euclidienne. Les parties III et IV les regardent comme cibles de morphismes : tout morphisme continu du cercle $\mathbb{U}$ dans
$GL_{n}(\mathbb{R})$ est de la forme $z = e^{ix} \mapsto exp(xM)$, et la réduction de $M$ montre qu'à conjugaison près il
n'est fait que de rotations planes $R_{xk}$.
Le fil est constant : une contrainte de compacité force la rigidité. Une partie bornée et stable
par produit ne contient que des éléments de « norme 1 » (questions 8, 9, 18, 19), et c'est ce même
argument, décliné trois fois, qui produit les trois résultats structurels du problème.

**Carte stratégique.** Le sujet compte 30 questions et l'énoncé précise que « en dehors des notations,
les quatre parties de ce problème sont largement indépendantes » — la partie IV autorise même
explicitement à admettre le résultat de la question 23. La structure suggère l'ordre de traitement
suivant.
— **Socle à sécuriser (questions 1, 2, 3, 5, 10, 20, 24, 25, 30).** Ce sont des applications directes
du cours (réduction d'une matrice $2 \times 2$, caractérisation séquentielle des compacts, indice 2 d'un
sous-groupe, différentielle d'une application polynomiale). Elles doivent être expédiées proprement et sans faute.
— **Cœur rentable : la partie II (questions 10 à 17).** Elle suit pas à pas le chapitre « calcul
différentiel et optimisation » : vecteurs tangents (11–13), gradient (15), théorème d'optimisation
sous une contrainte (16), existence d'un extremum par restriction à un compact (17). Un candidat
qui connaît ce chapitre peut la traiter intégralement.
— **Questions techniques et discriminantes : 4, 8–9, 21–23, 27–29.** La question 4 demande
une réduction des isométries qui n'est pas au programme sous forme de théorème et doit donc être
construite; les questions 21–22 reposent sur une astuce de régularisation (une fonction continue
qui vérifie $\Psi(x + y) = \Psi(x)\Psi(y)$ devient $\mathcal{C}^{1}$ par intégration); les questions 27–29 assemblent
sous-espaces caractéristiques, exponentielle et question 24.
— **Intermède probabiliste : la question 6**, isolée dans le sujet et indépendante; elle se traite
en dix lignes une fois vu que « orthogonale à coefficients dans $\{0,1\}$ » signifie « matrice de
permutation ». À ne pas manquer.

**Notations utilisées dans toute la copie.** $E = \mathbb{R}^{n}$ est muni de son produit scalaire canonique et

de la norme euclidienne $\Vert \cdot \Vert$; $\mathcal{M}_{n}(\mathbb{R})$ est muni du produit scalaire canonique

$\langle A,B\rangle = tr(A B) = \sum_{1\leq i,j\leq n}a_{ij}b_{ij}, \Vert A\Vert = ,$
$\top \sqrt{\langle A,A\rangle}$

qui est exactement celui dont le carré de la norme est l'application $g$ de la partie II. Toutes les normes
de $\mathcal{M}_{n}(\mathbb{R})$ étant équivalentes (dimension finie), les énoncés topologiques ne dépendent pas de ce
choix. On note $(e_{1},...,e_{n})$ la base canonique de $E$ et $\mathcal{A}_{n}(\mathbb{R})$ l'ensemble des matrices antisymétriques.
## I. Quelques propriétés de $O_{n}(\mathbb{R})$

**Question 1**

**Stratégie.** On calcule le polynôme caractéristique de $R_{\theta}$ et on discute son discriminant. Sur $\mathbb{R}$,
la diagonalisabilité d'une matrice $2 \times 2$ se lit sur le nombre de racines réelles; sur $\mathbb{C}$, deux valeurs
propres distinctes suffisent à conclure, et le cas dégénéré (racine double) se traite à part.
**Rédaction.** On a

$\chi_{R_{\theta}}(X) = \vert X--sicno\theta s\theta X s-inc\theta os\theta\vert = (X - cos\theta)^{2} + sin^{2} \theta = X^{2} - 2cos(\theta)X + 1.$

Son discriminant vaut $4cos^{2} \theta - 4 = -4sin^{2} \theta$.
Sur $\mathbb{R}$. Si $sin\theta /= 0$, le discriminant est strictement négatif : $\chi_{R_{\theta}}$ n'a aucune racine réelle, donc
$R_{\theta}$ n'a aucune valeur propre réelle et n'est pas diagonalisable dans $\mathcal{M}_{2}(\mathbb{R})$ (elle n'y est même pas
trigonalisable, son polynôme caractéristique n'étant pas scindé sur $\mathbb{R}$). Si $sin\theta = 0$, c'est-à-dire
$\theta \equiv 0 [\pi]$, alors $cos\theta = \pm1$ et $R_{\theta} = \pm I_{2}$ : la matrice est diagonale, donc diagonalisable. Conclusion :

$R_{\theta}$ est diagonalisable sur $\mathbb{R} \Leftarrow\Rightarrow \theta \equiv 0 [\pi],$ et alors $R_{\theta} = (-1)^{\theta/\pi}I_{2}.$

Sur $\mathbb{C}$. Les racines de $\chi_{R_{\theta}}$ sont $e^{i\theta}$ et $e^{-i\theta}$ (en effet $X^{2} - 2cos(\theta)X + 1 = (X - e^{i\theta})(X - e^{-i\theta})$).
Si $sin\theta /= 0$ ces deux racines sont distinctes : une matrice de $\mathcal{M}_{2}(\mathbb{C})$ ayant deux valeurs propres
distinctes est diagonalisable. Si $sin\theta = 0$, $R_{\theta} = \pm I_{2}$ est déjà diagonale. Dans tous les cas :

$R_{\theta}$ est diagonalisable sur $\mathbb{C},$ de valeurs propres $e^{i\theta}$ et $e^{-i\theta}.$

$\square$

**Commentaire du correcteur.** Deux pièges. D'abord, oublier le cas $\theta \equiv 0 [\pi]$ et écrire « $R_{\theta}$
n'est jamais diagonalisable sur $\mathbb{R}$ » : c'est faux pour $\theta = 0$ et $\theta = \pi$, et c'est précisément le cas
dégénéré que le programme demande de traiter avant le cas général. Ensuite, conclure sur $\mathbb{C}$ par «
deux valeurs propres distinctes » sans vérifier qu'elles le sont : $e^{i\theta} = e^{-i\theta}$ équivaut à $sin\theta = 0$. Le
résultat $Sp_{\mathbb{C}}(R_{\theta}) = \{e^{\pm i\theta}\}$ resservira aux questions 26 et 29 : c'est lui qui fait apparaître les entiers
$k_{j}$.

**Question 2**

**Stratégie.** L'énoncé interdit la référence au cours : on part donc de la définition matricielle.
Écrire $M^{\top}M = I_{2}$ revient à dire que les colonnes de $M$ forment une base orthonormée de $\mathbb{R}^{2}$ ; on
paramètre la première par un angle, la seconde est alors déterminée au signe près, et $detM = 1$ lève
l'ambiguïté.
**Rédaction.** Inclusion $\supseteq$. Pour $\theta \in \mathbb{R}$,

$R_{\theta}^{\top}R_{\theta} = \bigl(-cosisn\theta\theta csoins\theta\theta\bigr)\bigl(csoins\theta\theta -cosisn\theta\theta\bigr) = \bigl(cos^{2} \theta +0 sin^{2} \theta cos_{2} \theta +0 sin_{2} \theta\bigr) = I_{2},$

et $detR_{\theta} = cos^{2} \theta + sin^{2} \theta =\bigl(1$. Do $\bigr)$ nc $R_{\theta} \in SO_{2}(\mathbb{R})$.

$a b \top$
Inclusion $\subseteq$. Soit $M = \in SO_{2}(\mathbb{R})$. La relation $M M = I_{2}$ s'écrit coefficient par coeffi-
$c d$
cient
$a^{2} + c^{2} = 1, b^{2} + d^{2} = 1, ab + cd = 0.$

De $a^{2} + c^{2} = 1$ on tire l'existence de $\theta \in \mathbb{R}$ tel que $a = cos\theta$ et $c = sin\theta$ (le point $(a,c)$ est sur
le cercle unité). Le vecteur $(b,d)$ est unitaire et orthogonal à $(a,c)$; or l'orthogonal de la droite
$Vect((a,c))$ dans $\mathbb{R}^{2}$ est la droite engendrée par $(-c,a) = (-sin\theta,cos\theta)$, qui est unitaire. Donc
$(b,d) = \epsilon(-sin\theta,cos\theta)$ avec $\epsilon = \pm1$. Il vient

$detM = ad - bc = \epsilon(cos^{2} \theta + sin^{2} \theta) = \epsilon.$

Comme $detM = 1$, on a $\epsilon = 1$ et $M = R_{\theta}$. D'où

$SO_{2}(\mathbb{R}) = \{R_{\theta}, \theta \in \mathbb{R}\}.$

$\square$

**Remarque.** Le même calcul avec $\epsilon = -1$ donne les éléments de $O_{2}(\mathbb{R})$ de déterminant $-1$ :

$S_{\theta} = \bigl(csoins\theta\theta -sicnos\theta\theta\bigr), S_{\theta}^{\top} = S_{\theta}, S_{\theta}^{2} = I_{2}, tr(S_{\theta}) = 0.$

Le polynôme caractéristique de $S_{\theta}$ est $X^{2}-1$ : $S_{\theta}$ est la matrice, en base orthonormée, d'une réflexion
du plan (valeurs propres $1$ et $-1$, sous-espaces propres orthogonaux par le théorème spectral). Cette
remarque sert aux questions 4 et 7.

**Commentaire du correcteur.** La consigne « autrement que par une simple référence au cours
» impose de partir de $M^{\top}M = I_{2}$ et de tout exploiter : n'utiliser que la première colonne et affirmer la
forme de la seconde sans justification laisse la moitié du raisonnement en blanc. Il faut dire pourquoi
$(b,d)$ est déterminé au signe près (dimension 1 de l'orthogonal d'une droite de $\mathbb{R}^{2}$), puis comment
le déterminant fixe le signe. Enfin, une double inclusion se rédige dans les deux sens : la réciproque,
si elle est brève, ne doit pas être omise.

**Question 3**

**Stratégie.** Pour la compacité, on est en dimension finie : on montre que $O_{n}(\mathbb{R})$ est fermé (image
réciproque d'un fermé par une application continue) et borné (la relation $M^{\top}M = I_{n}$ fixe la norme).
Pour la non-connexité par arcs, on exhibe un invariant continu à valeurs dans $\{-1,1\}$ : le déterminant, auquel on applique le théorème des valeurs intermédiaires.
**Rédaction.** Compacité. L'application $f : M \mapsto M^{\top}M$ est continue sur $\mathcal{M}_{n}(\mathbb{R})$ : chacun de ses
coefficients est une fonction polynomiale des coefficients de $M$. Comme $\{I_{n}\}$ est un fermé de $\mathcal{M}_{n}(\mathbb{R})$,
$O_{n}(\mathbb{R}) = f^{-1}(\{I_{n}\})$ est un fermé. De plus, si $M \in O_{n}(\mathbb{R})$,

$\Vert M\Vert^{2} = tr(M^{\top}M) = tr(I_{n}) = n,$
$\sqrt{n}$
donc $O_{n}(\mathbb{R})$ est borné (inclus dans la sphère de rayon ). Dans l'espace vectoriel normé $\mathcal{M}_{n}(\mathbb{R})$,
qui est de dimension finie, les parties compactes sont exactement les parties fermées et bornées. Donc
$O_{n}(\mathbb{R})$ est compact.
Non-connexité par arcs. Remarquons d'abord que $M \in O_{n}(\mathbb{R})$ entraîne $det(M)^{2} = det(M^{\top})det(M) =$
$det(M^{\top}M) = 1$, donc $detM \in \{-1,1\}$. Posons $S = diag(-1,1,...,1)$ : $S^{\top}S = I_{n}$ et $detS = -1$,
donc $S \in O_{n}(\mathbb{R})$, tandis que $detI_{n} = 1$. Supposons par l'absurde l'existence d'un chemin continu
n $\gamma$ u$:$ e $[$ ( $0$ c$,$ o $1$ m$]$ p $\rightarrow$ osé $Oe^{n}$ d $(\mathbb{R}$ e$)\gamma$ aevtecde $\gamma($ l' $0$ a$)$ pp $=$ lic $Ia^{n}$ tieotn $\gamma$ p $($ o $1$ l$)$ yn $=$ om $S$ i.alLe'a $d$ p $e$ p $t$)li,ceattio $h$ n $(0h) ==1d$, $eht(\circ1\gamma) =: [-0,11$.$]$ P $\rightarrow$ ar $\mathbb{R}$ le etshtéocroènmtie-

des valeurs intermédiaires, il existe $t_{0} \in [0,1]$ tel que $h(t_{0}) = 0$, c'est-à-dire $det(\gamma(t_{0})) = 0$ : c'est
impossible puisque $\gamma(t_{0}) \in O_{n}(\mathbb{R})$ a un déterminant égal à $\pm1$. Donc

$O_{n}(\mathbb{R})$ est compact et n'est pas connexe par arcs.

$\square$

$O_{n}(\mathbb{R}) \backslash SO_{n}(\mathbb{R}) SO_{n}(\mathbb{R})$
$det = -1 det = +1$
$\gamma$ ?
$S In$

$det\circ\gamma$ continue : TVI

$det$
$-1 = detS 0$ : valeur interdite $1 = detI_{n}$
sur $O_{n}(\mathbb{R})$

**Figure 1** – Question 3 : le déterminant sépare $O_{n}(\mathbb{R})$ en deux morceaux. Un chemin continu de $I_{n}$
à $S$ forcerait $det$ à prendre la valeur $0$, exclue sur le groupe orthogonal.

**Commentaire du correcteur.** L'erreur à éviter est de « montrer » la non-connexité en disant
que $det$ prend deux valeurs : ce n'est pas un argument tant qu'on n'a pas invoqué le théorème des
valeurs intermédiaires (ou l'image continue d'un connexe par arcs de $\mathbb{R}$, qui est un intervalle). Autre
point à ne pas escamoter : la caractérisation « fermé et borné $\Rightarrow$ compact » n'est valable qu'en
dimension finie, et il faut le dire. Enfin, la majoration de la norme se lit sur la trace, ce qui évite
tout calcul coefficient par coefficient.

**Question 4**

**Stratégie.** L'indication invite à traiter d'abord $n = 2$, où la question 2 donne un paramétrage
explicite : $t \mapsto R_{t\theta}$ relie $I_{2}$ à $R_{\theta}$. Pour $n$ quelconque, on ramène $M \in SO_{n}(\mathbb{R})$ à une forme diagonale
par blocs de rotations en base orthonormée, puis on « ramène tous les angles à zéro ». Cette réduction
n'étant pas au programme sous forme de théorème (seul le cas d'une isométrie directe de dimension 3
y figure), on l'établit par récurrence.
**Rédaction.** Cas $n = 2$. Soit $M \in SO_{2}(\mathbb{R})$. D'après la question 2, $M = R_{\theta}$ pour un $\theta \in \mathbb{R}$.
L'application $\gamma : t \in [0,1] \mapsto R_{t\theta}$ est continue (ses coefficients sont $t \mapsto cos(t\theta)$ et $t \mapsto \pm sin(t\theta)$), à
valeurs dans $SO_{2}(\mathbb{R})$, et vérifie $\gamma(0) = I_{2}$, $\gamma(1) = M$.
Lemme (réduction en base orthonormée). Soit $u$ l'endomorphisme de $E = \mathbb{R}^{n}$ canoniquement
associé à $M \in O_{n}(\mathbb{R})$. Il existe une base orthonormée de $E$ dans laquelle la matrice de $u$ est diagonale
par blocs, les blocs diagonaux étant des $R_{\theta_{j}} (2 \times 2)$ et des $\pm1 (1 \times 1)$.
Preuve par récurrence forte sur $n = dimE$. Pour $n = 1$, $u$ est une isométrie de $\mathbb{R}$, donc $u = \pm id$.
Soit $n \geq 2$, le résultat étant supposé acquis en dimension $< n$. Le polynôme $\chi_{M}$ admet une racine
$\lambda \in \mathbb{C}$.
— Si $\lambda \in \mathbb{R}$ : il existe un vecteur propre unitaire $e \in E$, et $F = Vect(e)$ est une droite stable par $u$.
— Si $\lambda = a + ib$ avec $b /= 0$ : il existe $X \in \mathbb{C}^{n} \backslash \{0\}$ avec $MX = \lambda X$. Écrivons $X = U + iV$ avec
$U,V \in \mathbb{R}^{n}$. Comme $M$ est réelle, l'identification des parties réelle et imaginaire donne

$MU = aU - bV, MV = bU + aV.$

Ainsi $F = Vect(U,V )$ est stable par $u$. Si la famille $(U,V )$ était liée, disons $V = \mu U$ avec
$U /= 0$, on aurait $MU = (a - b\mu)U$, donc en reportant dans $MX = \lambda X$ (avec $X = (1 + i\mu)U$ et

$1 + i\mu /= 0$) : $\lambda = a - b\mu \in \mathbb{R}$, ce qui contredit $b /= 0$; le cas $U = \mu V$ se traite de même. Donc
$dimF = 2$.
Dans les deux cas, $F$ est un sous-espace stable non nul, et $F /= E$ ou bien $F = E$ avec $n = 2$
(cas traité ci-dessous). Comme $u$ est bijective et $u(F) \subset F$ avec $F$ de dimension finie, $u(F) = F$.
Alors $F^{\perp}$ est stable : pour $y \in F^{\perp}$ et $z \in F$, en écrivant $z = u(z^{\prime})$ avec $z^{\prime} \in F$, on obtient
$\langle u(y),z\rangle = \langle u(y),u(z^{\prime})\rangle = \langle y,z^{\prime}\rangle = 0$, car $u$ conserve le produit scalaire. Si $F /= E$, on applique
l'hypothèse de récurrence à $u_{\vert F}\perp$, qui est une isométrie de $F^{\perp}$ (espace e $u_{\perp}$ clidien de dimension $< n$);
si $F = E$ (ce qui n'arrive que pour $dimF = n$, donc $n = 2$), alors $F = \{0\}$ et il n'y a rien à
bcfa'aeisrseet.osIroltihtreousntnoer $R$ mà ét,ersadoiteiter $F$ u $u$ n $a^{\vert}e^{F}$ ppm:aasrttirie $d$ icn $i$ e $m$ t sà $F$ ym $O=_{2}$ é $($ t $\mathbb{R}$ r $1$ i,q$)$, $u$ ud $e^{\vert F}$ odn $=$ ec,v $\pm$ da'l $i$ ae $d$ up;rrsèssipl $d$ rao $im$ pqru $F$ eesst $=1$ ioen $2$ t,2$-$ lae $1$ tm:laadtrraeincmseacdreequd $u$ e $e^{\vert F}$ rqnuideiarlnacsasusuniltee,

$\theta$
théorème spectral fournit une base orthonormée de $F$ formée de vecteurs propres, et $F$ se scinde en
deux droites stables. En réunissant les bases orthonormées obtenues sur les sous-espaces orthogonaux
successifs, on obtient la base annoncée. $\blacksquare$
Cas général. Soit $M \in SO_{n}(\mathbb{R})$. D'après le lemme, il existe $P \in O_{n}(\mathbb{R})$ (matrice de passage entre
deux bases orthonormées) telle que

$M = P \Delta P^{-1}, \Delta = diag\bigl(R_{\theta1},...,R_{\theta r},1\{,.\}.\{.,1\},-\{ 1,.\}.\{.,-1\}\bigr), 2r + p + q = n.$

$p q$
Alors $1 = detM = det\Delta = (-1)^{q}$, donc $q$ est pair. Comme $diag(-1,-1) = R_{\pi}$, on peut regrouper
les $-1$ deux par deux et récrire

$\Delta = diag\bigl(R_{\theta1},...,R_{\theta s},1,...,1\bigr), s = r + \frac{q}{2}.$

Posons, pour $t \in [0,1]$,
$\gamma(t) = P diag\bigl(R_{t\theta1},...,R_{t\theta s},1,...,1\bigr)P^{-1}.$

Chaque coefficient de $\gamma(t)$ est une combinaison de $cos(t\theta_{j})$ et $sin(t\theta_{j})$ : $\gamma$ est continue sur $[0,1]$.
Elle est à valeurs dans $SO_{n}(\mathbb{R})$ : en notant $\Lambda$ la matrice centrale, $\Lambda_{t}$ est orthogonale (ses colonnes
forment une base orthonormée) et $det\Lambda_{t} = \prod_{j}^{t} detR_{t\theta_{j}} = 1$; comme $P \in O_{n}(\mathbb{R})$, $\gamma(t) = P\Lambda_{t}P^{-1}$

est un produit de matrices orthogonales, donc orthogonale, et $det\gamma(t) = det\Lambda_{t} = 1$ — quel que soit
le signe de $detP$. Enfin $\gamma(0) = I_{n}$ et $\gamma(1) = M$.
Ainsi tout élément de $SO_{n}(\mathbb{R})$ est relié à $I_{n}$ par un chemin tracé dans $SO_{n}(\mathbb{R})$. Pour $M,M^{\prime} \in$
$SO_{n}(\mathbb{R})$, la concaténation du chemin de $M$ à $I_{n}$ (parcouru à l'envers) et du chemin de $I_{n}$ à $M^{\prime}$ relie
$M$ à $M^{\prime}$ dans $SO_{n}(\mathbb{R})$. D'où
$SO_{n}(\mathbb{R})$ est connexe par arcs.

$\square$

$M = R_{\theta}$

$\gamma(t) = R_{t\theta}$
$-I_{2} =$
$\frac{R\pi \theta}{I_{2}}$

$= R_{0}$

**Figure 2** – Question 4, cas $n = 2$ : la question 2 identifie $SO_{2}(\mathbb{R})$ au cercle paramétré par l'angle.
Le chemin $t \mapsto R_{t\theta}$ y relie $I_{2}$ à $R_{\theta}$ ; en dimension $n$, on fait décroître simultanément tous les angles
de la forme réduite.

**Commentaire du correcteur.** C'est la question la plus exigeante de la partie I, parce que
la réduction des isométries en dimension quelconque n'est pas un résultat du programme MP/MPI
(seule figure la réduction d'une isométrie directe en dimension 3). Deux façons de perdre les points :
invoquer cette réduction comme si elle était au cours, ou bien « faire tendre $M$ vers $I_{n}$ » par un
chemin quelconque de $\mathcal{M}_{n}(\mathbb{R})$ (par exemple $t \mapsto (1 - t)I_{n} + tM$), qui ne reste pas dans $SO_{n}(\mathbb{R})$. Le
point technique à ne pas sauter est la parité de $q$ : sans elle, on ne peut pas absorber les $-1$ dans
des blocs de rotation, et le chemin quitte $SO_{n}(\mathbb{R})$. Il faut aussi justifier la stabilité de $F^{\perp}$, qui repose
sur $u(F) = F$ (surjectivité), et non sur la seule inclusion $u(F) \subset F$.

**Question 5**

**Stratégie.** $SO_{n}(\mathbb{R})$ est le noyau du morphisme $det$ restreint à $O_{n}(\mathbb{R})$, dont l'image est $\{-1,1\}$ :
c'est un sous-groupe d'indice 2. On raisonne par disjonction : ou bien $H$ ne contient que des matrices
de déterminant $1$, ou bien il en contient une de déterminant $-1$, et alors la translation par cette
matrice lui donne toutes les autres.
**Rédaction.** Soit $H$ un sous-groupe de $O_{n}(\mathbb{R})$ contenant $SO_{n}(\mathbb{R})$. Rappelons (question 3) que
$det$ prend sur $O_{n}(\mathbb{R})$ ses valeurs dans $\{-1,1\}$.
Premier cas : $det(A) = 1$ pour tout $A \in H$. Alors $H \subset SO_{n}(\mathbb{R})$, et l'inclusion réciproque étant
supposée, $H = SO_{n}(\mathbb{R})$.
Second cas : il existe $A \in H$ avec $det(A) = -1$. Montrons $O_{n}(\mathbb{R}) \subset H$. Soit $B \in O_{n}(\mathbb{R})$.
Si $detB = 1$, alors $B \in SO_{n}(\mathbb{R}) \subset H$. Si $detB = -1$, posons $C = A^{-1}B$. Comme $A,B$ sont
orthogonales, $C$ l'est aussi, et $detC = det(A)^{-1} det(B) = (-1)^{-1} \times (-1) = 1$, donc $C \in SO_{n}(\mathbb{R}) \subset$
$H$. Alors $B = AC$ est un produit de deux éléments de $H$, donc $B \in H$ ( $H$ est un groupe). Ainsi
$H = O_{n}(\mathbb{R})$.

$H = SO_{n}(\mathbb{R})$ ou $H = O_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** La disjonction doit être exhaustive et les deux inclusions écrites :
dans le second cas on ne montre que $O_{n}(\mathbb{R}) \subset H$, l'autre inclusion étant l'hypothèse $H \subset O_{n}(\mathbb{R})$.
Le seul point où l'hypothèse « $H$ est un groupe » sert vraiment est le produit $AC \in H$ et l'inverse
$A^{-1} \in H$ : il faut le signaler explicitement, sans quoi la démonstration ne dit rien.

**Question 6**

**Stratégie.** Trois calculs de nature différente. Pour $GL_{2}(\mathbb{R})$, on remarque que $detZ_{2} = Y_{1,1}Y_{2,2}-$
$Y_{1,2}Y_{2,1}$ est la différence de deux variables de Bernoulli indépendantes. Pour $O_{n}(\mathbb{R})$, la contrainte
$Z_{n}^{\top}Z_{n} = I_{n}$ jointe à des coefficients dans $\{0,1\}$ force $Z_{n}$ à être une matrice de permutation; on
dénombre alors, et le déterminant d'une matrice de permutation étant sa signature, le cas $SO_{n}(\mathbb{R})$
suit.
**Rédaction.** (a) $\mathbf{P}(\mathbf{Z}_{2} \in GL_{2}(\mathbb{R}))$. Posons $U = Y_{1,1}Y_{2,2}$ et $V = Y_{1,2}Y_{2,1}$, de sorte que $detZ_{2} =$
$U - V$ . Les quatre variables $Y_{i,j}$, $1 \leq i,j \leq 2$, étant indépendantes et à valeurs dans $\{0,1\}$, $U$ et $V$
sont indépendantes (fonctions de blocs disjoints de variables indépendantes) et

$P(U = 1) = P(Y_{1,1} = 1)P(Y_{2,2} = 1) = p^{2},$ de même $P(V = 1) = p^{2}.$

Ainsi $U,V \sim \mathcal{B}(p^{2})$. Or $detZ_{2} = 0 \Leftarrow\Rightarrow U = V$ , d'où

$P(Z_{2} \in/ GL_{2}(\mathbb{R})) = P(U = V ) = P(U = 1)P(V = 1) + P(U = 0)P(V = 0) = p^{4} + (1 - p^{2})^{2},$

et donc

$P(Z_{2} \in GL_{2}(\mathbb{R})) = 1 - p^{4} - (1 - p^{2})^{2} = 1 - p^{4} - 1 + 2p^{2} - p^{4} = 2p^{2}(1 - p^{2}) .$

(b) $\mathbf{P}(\mathbf{Z}_{\mathbf{n}} \in O_{\mathbf{n}}(\mathbb{R}))$. Soit $A = (a_{i,j}) \in \mathcal{M}_{n}(\mathbb{R})$ à coefficients dans $\{0,1\}$ telle que $A^{\top}A = I_{n}$.
Notons $C_{1},...,C_{n}$ ses colonnes. Pour tout $j$, $\Vert C_{j}\Vert^{2} = \sum_{i} a_{i,j}^{2} = \sum_{i} a_{i,j} = 1$ : la colonne $j$ contient
leleuxsia-cmdteeêummxeen, $1$ tdsouonniecncutoneseffiurpcielearnmtmuéêtgamatleioànli.g $1$ nR,eéd,cidispoornnoscque $\sigma$ ne $($ m $j$ l$)$ iegnn$/=$ te, $\sigma$ t $\sigma$ o $\left($ u $jj^{\prime}$ t $\right)$ e. :Pm $\sigma$ oauterrsict $j$ eu$/=$ dnee $jp^{\prime}$ i,nej $\langle$ re $C$ m $c^{j}$ tu$,$ ito $C$ an $t^{j^{\prime}}$ iod $\rangle$ ne $=\{$ es $10$ t$,.$ ion$.$ r$.$ tte$,$ hr $n$ od $\}$ gitodnqaaunlees

(ses colonnes forment la base canonique permutée, qui est orthonormée). Les matrices possibles sont
donc exactement les $n!$ matrices de permutation, chacune ayant $n$ coefficients égaux à $1$ et $n^{2} - n$
coefficients nuls. Par indépendance des $Y_{i,j}$, chaque matrice fixée est atteinte avec la probabilité
$n n^{2}-n$
$p (1 - p)$ , et ces $n!$ événements sont deux à deux incompatibles :

$P(Z_{n} \in O_{n}(\mathbb{R})) = n!p^{n}(1 - p)^{n(n-1)}.$

(c) $\mathbf{P}(\mathbf{Z}_{\mathbf{n}} \in SO_{\mathbf{n}}(\mathbb{R}))$. Le déterminant de la matrice de permutation $P_{\sigma}$ vaut $\epsilon(\sigma)$, signature de $\sigma$.
Les matrices recherchées sont donc celles associées aux permutations paires. Pour $n \geq 2$, la signature
p $\epsilon$ a$:$ i $\mathfrak{S}$ r $e_{n}$ s s $\rightarrow$ on $\{$ t$-$ ex $1$ a$,1$ ct $\}$ emesetnutn $n$ m$!/$ o $2$ r.pDh'iosmùe surjectif (une transposition est impaire), donc les permutations

$P(Z_{n} \in SO_{n}(\mathbb{R})) = \frac{n!}{2} p^{n}(1 - p)^{n(n-1)}.$

$\square$

**Remarque.** Cohérence : pour $n = 2$, (b) donne $2p^{2}(1-p)^{2}$ et (c) donne $p^{2}(1-p)^{2}$, ce qui correspond
bien aux deux matrices $I_{2}$ et $(_{1 0}^{0 1})$ d'une part, à la seule $I_{2}$ d'autre part. Enfin $2p^{2}(1-p)^{2} \leq 2p^{2}(1-p^{2})$
pour $p \in]0,1[$, comme il se doit puisque $O_{2}(\mathbb{R}) \subset GL_{2}(\mathbb{R})$.

**Commentaire du correcteur.** Le piège de (a) est de vouloir énumérer les $16$ cas : c'est faisable
mais long et propice aux oublis; passer par $U$ et $V$ demande en revanche de justifier leur indépendance
(lemme des coalitions : elles dépendent de blocs disjoints de la famille indépendante). Le piège de (b)
est d'oublier la réciproque, ou de ne pas justifier que $\sigma$ est bijective. Attention aussi à l'exposant :
il y a $n^{2} - n = n(n - 1)$ coefficients nuls, pas $n^{2}$. En (c), la division par $2$ n'est légitime que parce
que la signature est surjective, ce qui suppose $n \geq 2$ — hypothèse fournie par l'énoncé.

**Question 7**

**Stratégie.** On cherche la réflexion qui échange $x$ et $y$ : géométriquement, c'est la symétrie
orthogonale par rapport à l'hyperplan médiateur de $[x,y]$, c'est-à-dire $(x - y)^{\perp}$. On pose donc
$u = (x - y)/\Vert x - y\Vert$ et $A = I_{n} - 2uu^{\top}$, et il ne reste qu'à vérifier. Le cas dégénéré $x = y$ (où
$x - y = 0$) doit être traité à part.
**Rédaction.** Cas $x /= y$. Posons $u = \frac{x - y}{\Vert x - y\Vert}$ (licite car $x - y /= 0$) et

$A = I_{n} - 2uu^{\top} \in \mathcal{M}_{n}(\mathbb{R}).$

Pour tout $z \in E$, $Az = z - 2\langle u,z\rangle u$ : $A$ est donc la matrice de la symétrie orthogonale par rapport
à l'hyperplan $u^{\perp}$, autrement dit une réflexion. Vérifions-le matriciellement : $A^{\top} = A$ (car $(uu^{\top})^{\top} =$
$uu^{\top}$) et
$A^{\top}A = A^{2} = I_{n} - 4uu^{\top} + 4u(u^{\top}u)u^{\top} = I_{n} - 4uu^{\top} + 4uu^{\top} = I_{n}$

puisque $u^{\top}u = \Vert u\Vert^{2} = 1$; de plus $Au = -u$ et $Az = z$ pour $z \in u^{\perp}$, donc dans une base orthonormée
adaptée à $u^{\perp}\oplus Vect(u)$ la matrice de $A$ est $diag(1,...,1,-1)$ et $detA = -1$ : $A$ est bien une matrice
de réflexion.
Calculons $Ax$. Comme $\Vert x\Vert = \Vert y\Vert$,

$\Vert x - y\Vert^{2} = \Vert x\Vert^{2} - 2\langle x,y\rangle + \Vert y\Vert^{2} = 2\bigl(\Vert x\Vert^{2} - \langle x,y\rangle\bigr) = 2\langle x - y,x\rangle.$

Donc $2\langle u,x\rangle u = \frac{2\langle x - y,x\rangle}{\Vert x - y\Vert^{2}} (x - y) = x - y$, et

$Ax = x - 2\langle u,x\rangle u = x - (x - y) = y.$

Cas $x = y$. Si $x = y = 0$, n'importe quelle réflexion convient (il en existe car $n \geq 2$). Si
$x = y /= 0$, comme $n \geq 2$ l'hyperplan $x^{\perp}$ n'est pas réduit à $\{0\}$ : choisissons $v \in x^{\perp}$ unitaire et posons
$A = I_{n} - 2vv^{\top}$. C'est une réflexion (même vérification que ci-dessus) et $Ax = x - 2\langle v,x\rangle v = x = y$.

Si $\Vert x\Vert = \Vert y\Vert,$ il existe une réflexion $A$ telle que $Ax = y.$
$\square$

sphère $\Vert z\Vert = \Vert x\Vert$

$x$
$u = \frac{x - y}{\Vert x - y\Vert}$

$u^{\perp} A$

$y$

**Figure 3** – Question 7 : $x$ et $y$ ayant même norme, la réflexion par rapport à l'hyperplan médiateur
$(x - y)^{\perp}$ échange $x$ et $y$.

**Commentaire du correcteur.** Trois exigences. (i) Ne pas diviser par $\Vert x-y\Vert$ sans avoir écarté
le cas $x = y$ — c'est le cas dégénéré typique, et il se traite en deux lignes grâce à $n \geq 2$. (ii) Justifier
que $A$ est bien une réflexion (symétrie orthogonale par rapport à un hyperplan), et pas seulement une
matrice orthogonale : $A^{\top}A = I_{n}$ ne suffit pas. (iii) Le calcul de $2\langle u,x\rangle$ utilise exactement l'hypothèse
$\Vert x\Vert = \Vert y\Vert$; c'est là que l'hypothèse sert, il faut le rendre visible.

**Question 8**

**Stratégie.** L'énoncé suggère de commencer par $p = 1$. La question 7 fournit exactement l'outil :
$Gx$ et $\Vert Gx\Vert x$ ont la même norme, donc une réflexion $A$ envoie le premier sur le second; et $A \in$
$O_{n}(\mathbb{R}) \subset \mathcal{G}$. On obtient $G_{1} = AG \in \mathcal{G}$ vérifiant $G_{1}x = \Vert Gx\Vert x$, puis on itère : $x$ étant vecteur propre
de $G_{1}$, les puissances de $G_{1}$ conviennent.
**Rédaction.** Notons $c = \Vert Gx\Vert$. Comme $G \in \mathcal{G} \subset GL_{n}(\mathbb{R})$ et $x /= 0$ (car $\Vert x\Vert = 1$), on a $Gx /= 0$,
donc $c > 0$.
Cas $p = 1$. Les vecteurs $Gx$ et $cx$ vérifient $\Vert cx\Vert = c\Vert x\Vert = c = \Vert Gx\Vert$. D'après la question 7
(appliquée à ces deux vecteurs de même norme), il existe une réflexion $A$ telle que $A(Gx) = cx$.
Comme $A$ est orthogonale, $A \in O_{n}(\mathbb{R}) \subset \mathcal{G}$, et $\mathcal{G}$ est un groupe : $G_{1} := AG \in \mathcal{G}$. Il vérifie

$G_{1}x = A(Gx) = cx = \Vert Gx\Vert^{1} \cdot x.$

$p p$
Cas $p \in \mathbb{N}$. Posons $G_{p} = (G_{1}) \in \mathcal{G}$ ( $\mathcal{G}$ est stable par produit, et $G_{0} = I_{n} \in \mathcal{G}$). Montrons $G_{1}x =$
$p p p p+1 p p p+1$
$c x$ par récurrence : c'est vrai pour $p = 0$; si $G_{1}x = c x$, alors $G_{1} x = G_{1}(c x) = c G_{1}x = c x$
par linéarité.

Cas $p < 0$. $G_{1}$ est inversible et $\mathcal{G}$ est un groupe, donc $G_{1}^{-1} \in \mathcal{G}$. De $G_{1}x_{\prime} = cx$ avec $c /= 0$ on
$-1 -1 -1 -1 -p -p^{\prime}$
tire $G_{1} x = c x$, puis, par la même récurrence appliquée à $G_{1}$ et $c$ , $G_{1} x = c x$ pour tout
$p^{\prime} \in \mathbb{N}$. Finalement, avec $G_{p} = (G_{1})^{p}$ :

$\forall p \in \mathbb{Z}, G_{p} = (AG)^{p} \in \mathcal{G}$ et $G_{p}x = \Vert Gx\Vert^{p} \cdot x.$

$\square$

**Commentaire du correcteur.** La question paraît abstraite mais tient en une idée : rendre
$x$ vecteur propre. Le point à ne pas manquer est l'appartenance $A \in \mathcal{G}$, qui n'a lieu que grâce à
l'hypothèse $O_{n}(\mathbb{R}) \subset \mathcal{G}$ — c'est la seule fois où elle sert dans cette question, et sans elle rien ne
fonctionne. Le cas $p < 0$ exige que $\mathcal{G}$ soit un groupe (et pas seulement stable par produit) et que
$c /= 0$ : les deux justifications sont courtes mais indispensables.

**Question 9**

**Stratégie.** La compacité de $\mathcal{G}$ borne la famille $(G_{p}x)_{p\in\mathbb{Z}}$ ; or $\Vert G_{p}x\Vert = \Vert Gx\Vert^{p}$ explose si $\Vert Gx\Vert =/ 1$,
quand on fait tendre $p$ vers $+\infty$ ou $-\infty$. Donc $\Vert Gx\Vert = 1$ pour tout vecteur unitaire $x$, ce qui signifie
que $G$ conserve la norme, donc $G \in O_{n}(\mathbb{R})$.
$E\Phi($, $\mathcal{G}H$ **R**$)$ **é** e $\mapsto$ **d** st **a** c $H$ **c** o **t** $x$ m **io**,p **n** ea**.** sctStol(iinieménataigr $G$ ee $\in$ ecno $\mathcal{G}$ ntrteeinteu $x$ sep $\in$ adc' $E$ uesnudcneoitmdaiipmraece;tnp)s,oiodsnoonnfiscn $c$ ibe $=$ o,rdn $\Vert$ oé $G$ n $x$:c $\Vert$ ilc $>$ oenx $0$ tiis.ntLeu'ea $R$.pCp $>$ olimc $0$ amttieeolnq $\mathcal{G}$ u $\Phi$ ees$:$ t $\Vert\mathcal{M}H$ c $o^{n}x$ m $(\Vert\mathbb{R}$ p $\leq)$ ac $\rightarrow R$ t,

pour tout $H \in \mathcal{G}$.
D'après la question 8, pour tout $p \in \mathbb{Z}$ il existe $G_{p} \in \mathcal{G}$ avec $G_{p}x = c^{p}x$, donc $c^{p} = \Vert G_{p}x\Vert \leq R$
$p$ ppoo $\rightarrow$ uurr$-v$ to $\infty\in$ ut $E$: c $p$ on $\in$ notnr $\mathbb{Z}$ an.duSilc,it $\Vert$ i $c$ o $G$ n $>v$. $\Vert$ D $1$, $=$ on $c^{p}\Vert$ c $vc\rightarrow\Vert=\cdot\Vert+1G\infty$, $($ c $v$'e$/$ qs $\Vert$ ut $v$ a-à $\Vert$ n-$)$ dd $\Vert$ i $p$ r $=$ e $\rightarrow\Vert\Vert Gv+\Vert x$, $\infty\Vert$ et $=$:l' $\Vert$ éc $x$ goa $\Vert$ nltpirtoaéuderisctttoitournitv. $x$ iSaulien $c$ ipt $<$ oauirr $1$ e,. $v$ P $c=^{p}$ ar $\rightarrow0$ h:o $+G$ m $\infty$ ocgoénqnsuéeairtnvéde,

la norme euclidienne.
L'endomorphisme associé à $G$ est donc une isométrie vectorielle : par polarisation,

$\langle Gu,Gv\rangle = \frac{1}{2}\bigl(\Vert G(u + v)\Vert^{2} - \Vert Gu\Vert^{2} - \Vert Gv\Vert^{2}\bigr) = \frac{1}{2}\bigl(\Vert u + v\Vert^{2} - \Vert u\Vert^{2} - \Vert v\Vert^{2}\bigr) = \langle u,v\rangle,$

d'où $\langle(G^{\top}G - I_{n})u,v\rangle = 0$ pour tous $u,v$, donc $G^{\top}G = I_{n}$ et $G \in O_{n}(\mathbb{R})$. Ainsi $\mathcal{G} \subset O_{n}(\mathbb{R})$;
l'inclusion réciproque étant une hypothèse,

$\mathcal{G} = O_{n}(\mathbb{R}).$

Autrement dit, $O_{n}(\mathbb{R})$ est maximal parmi les sous-groupes compacts de $(GL_{n}(\mathbb{R}),\times)$. $\square$

**Commentaire du correcteur.** Deux précautions. D'abord, « $\mathcal{G}$ compact donc borné » se dit
pour une norme de $\mathcal{M}_{n}(\mathbb{R})$; pour en déduire que $\Vert G_{p}x\Vert$ est borné, le plus propre est de passer par
la continuité de $H \mapsto Hx$ (ce qui évite toute discussion sur une norme d'algèbre ou subordonnée).
(Eroéncuslaueminteai,intvil $p$ ofq $\in$ auua $\mathbb{Z}$ tnvettrlaaniomcnaern $p$ atc $\in$ tleé $\mathbb{N}$ sri.sdEaetnuifioxnnl,idm«eisctoeisnsos $p$ mer $\rightarrow$ évteri $+$ leas $\infty$ nvoerecmttoe $p$ r $\Rightarrow$ i $\rightarrow$ elloe$-$ srt $\infty$ dhuog:cocon'uearslste)»p; ols'uearffijucrsemtlaiefirequspaeanrlsapuoqnluaemrsistoaitotnieosn8t

une lacune.
## II. Calcul différentiel sur $O_{n}(\mathbb{R})$ et $SL_{n}(\mathbb{R})$

**Question 10**

**Stratégie.** $f$ est polynomiale en les coefficients : le caractère $\mathcal{C}^{1}$ s'obtient composante par composante. Pour la différentielle, on développe $f(M + H)$ et on isole la partie linéaire en $H$, le reste
étant un $O(\Vert H\Vert^{2})$.

**Rédaction.** Chaque coefficient de $f(M) = M^{\top}M$ s'écrit $(M^{\top}M)_{ij} = \sum_{k} m_{ki}m_{kj}$ : c'est une
fonction polynomiale des $n^{2}$ coefficients de $M$. Ses dérivées partielles sont donc polynomiales, en
particulier continues sur $\mathcal{M}_{n}(\mathbb{R})$ : $f$ est de classe $\mathcal{C}^{1}$ (et même $\mathcal{C}^{\infty}$).
Pour $M,H \in \mathcal{M}_{n}(\mathbb{R})$,

$f(M + H) = (M + H)^{\top}(M + H) = M^{\top}M + M^{\top}H + H^{\top}M +H^{\top}H.$
$\{ l_{inéai}\}_{re}\{_{en H} \}$

L'application $L_{M} : H \mapsto M^{\top}H+H^{\top}M$ est linéaire. Par l'inégalité de Cauchy–Schwarz appliquée aux
$n$ co $\Vert$ l $H$ on $\Vert n_{2}$ e $=$ s $Co_{i}\left(\Vert HH)\Vert$ d$)$ eq $H$ ua,n $\vert$ d $(HH^{\top}\rightarrow H)0_{ij}$. $\vert$ A $=$ in $\vert$ s $\langle$ i $Cf_{i}(H$ es$)$ t$,$ d $Ci_{j}$ ff $($ é $H$ re$)$ n $\rangle$ t $\vert$ i $\leq$ ab $\Vert$ le $Ce_{i}$ n $(HM)\Vert$ e $\Vert$ t $C_{j}(H)\Vert \leq \Vert H\Vert^{2}$, donc $\Vert H^{\top}H\Vert \leq$

$\forall M,H \in \mathcal{M}_{n}(\mathbb{R}), df(M)(H) = M^{\top}H + H^{\top}M.$

$\square$

**Commentaire du correcteur.** Il faut deux choses distinctes : l'existence de la différentielle (via
le développement, avec le reste contrôlé) et la régularité $\mathcal{C}^{1}$ (via la continuité des dérivées partielles,
ou la continuité de $M \mapsto df(M)$, qui est affine en $M$). Écrire seulement le développement sans dire
un mot du reste $H^{\top}H$, ou l'annoncer « négligeable » sans majoration, laisse la question inachevée.

**Question 11**

**Stratégie.** L'ensemble $T$ est, dans les notations du programme, l'ensemble $T_{In}O_{n}(\mathbb{R})$ des vecteurs tangents à $O_{n}(\mathbb{R})$ en $I_{n}$. On dérive en $0$ la relation $\gamma(t)^{\top}\gamma(t) = I_{n}$, valable pour tout $t$ : le
développement limité à l'ordre 1 de $\gamma$ suffit, sans supposer $\gamma$ dérivable ailleurs qu'en $0$.
déri **R** va **é** b **d** il **a** it **c** é **ti** e **o** n **n** $0$**.** Séqouitiv $H$ au $\in$ t a $T$ uedté $\gamma$ ve$:$ lo$]$ p$-$ p $\epsilon$ e$,$ m $\epsilon$ e $[$ n $\rightarrow$ t l $O$ i $m_{n}$ i $($ t $\mathbb{R}$ é$)$ dérivable en $0$ avec $\gamma(0) = I_{n}$ et $\gamma^{\prime}(0) = H$. La

$\gamma(t) = I_{n} + tH + t\eta(t),$ avec $\eta(t) -_{t\rightarrow}-\rightarrow_{0} 0.$

En transposant (la transposition est linéaire, donc continue en dimension finie) : $\gamma(t)^{\top} = I_{n}+tH^{\top}+$
$t\eta(t)^{\top}$. Par produit,

$I_{n} = \gamma(t)^{\top}\gamma(t) = I_{n} + t\bigl(H + H^{\top}\bigr) + t\epsilon(t), \epsilon(t) -_{t\rightarrow}-\rightarrow_{0} 0$

(les termes restants sont $t\eta(t) + t\eta(t)^{\top} + t^{2}(...)$, tous de la forme $t \times o(1)$). Pour $t /= 0$, on divise
par $t$ : $H + H^{\top} + \epsilon(t) = 0$, puis on fait tendre $t$ vers $0$ :

$H + H^{\top} = 0.$

Donc
$T \subset \mathcal{A}_{n}(\mathbb{R}) = \{H \in \mathcal{M}_{n}(\mathbb{R}), H^{\top} = -H\}.$

$\square$

**Commentaire du correcteur.** L'hypothèse est faible : $\gamma$ n'est dérivable qu'en $0$. Il est donc
incorrect d'écrire « dérivons l'identité $\gamma^{\top}\gamma = I_{n}$ sur tout l'intervalle »; le développement limité à
l'ordre 1 en $0$, qui caractérise la dérivabilité en un point, est la bonne rédaction. Autre piège : $\gamma$ est à
valeurs dans $O_{n}(\mathbb{R})$ pour tout $t$, c'est cette information globale qui donne la contrainte, pas la seule
valeur $\gamma(0) = I_{n}$.

**Question 12**

**Stratégie.** Pour la somme, on multiplie les deux chemins : $O_{n}(\mathbb{R})$ est un groupe, donc le produit
reste dans $O_{n}(\mathbb{R})$, et le développement limité d'un produit fait apparaître la somme des dérivées.
Pour la structure d'espace vectoriel, il reste la stabilité par homothétie, obtenue en reparamétrant
le temps.
**Rédaction.** $T$ est non vide : le chemin constant $\gamma(t) = I_{n}$ est à valeurs dans $O_{n}(\mathbb{R})$, dérivable
en $0$, avec $\gamma(0) = I_{n}$ et $\gamma^{\prime}(0) = 0$; donc $0 \in T$.

Stabilité par somme. Soient $H,K \in T$, associés à $\gamma$ sur $] - \epsilon_{1},\epsilon_{1}[$ et $\delta$ sur $] - \epsilon_{2},\epsilon_{2}[$. Posons
$\epsilon = min(\epsilon_{1},\epsilon_{2})$ et, pour $t \in] - \epsilon,\epsilon[$, $\sigma(t) = \gamma(t)\delta(t)$. Comme $O_{n}(\mathbb{R})$ est un groupe multiplicatif, $\sigma$
est à valeurs dans $O_{n}(\mathbb{R})$, et $\sigma(0) = I_{n}I_{n} = I_{n}$. Avec les développements $\gamma(t) = I_{n} + tH + o(t)$ et
$\delta(t) = I_{n} + tK + o(t)$,

$\sigma(t) = \bigl(I_{n} + tH + o(t)\bigr)\bigl(I_{n} + tK + o(t)\bigr) = I_{n} + t(H + K) + o(t),$

ce qui prouve que $\sigma$ est dérivable en $0$ avec $\sigma^{\prime}(0) = H + K$. Donc $H + K \in T$.
Stabilité par multiplication scalaire. Soient $H \in T$ (chemin $\gamma$ sur $] - \epsilon,\epsilon[$) et $\lambda \in \mathbb{R}$. Si $\lambda = 0$,
$\lambda\gamma\tilde(H0)==0I\in$, e $T$ t. $\gamma\tilde$ S $($ i $t)\lambda=/=I0$, $+$ po $\lambda$ s $t$ o $H$ ns $+\gamma\tilde o((t)t)=$, d $\gamma$ o $($ n $\lambda$ c $t)\gamma\tilde$ peosturdé $t$ r $\in$ iva$]$ b$-$ le $\epsilon/$ en $\vert\lambda0\vert,\epsilon$ d$/$ e $\vert\lambda$ d $\vert$ é $[$ r:iv $\gamma\tilde$ éees $\lambda$ t $H$ à. vDaolenucrs $\lambda H$ dan $\in$ s $TO._{n}(\mathbb{R})$,

$n n$
$T$ est ainsi une partie non vide de $\mathcal{M}_{n}(\mathbb{R})$, stable par somme et par multiplication par un scalaire :

$T$ est un sous-espace vectoriel de $\mathcal{M}_{n}(\mathbb{R}).$

$\square$
**Commentaire du correcteur.** Le point de méthode est que l'ensemble d'arrivée $O_{n}(\mathbb{R})$ est un
groupe : c'est ce qui autorise à multiplier deux chemins. Sans cette remarque, $\sigma$ n'a aucune raison
de rester dans $O_{n}(\mathbb{R})$ et la démonstration s'effondre. Deuxième point : il faut restreindre les chemins
à un intervalle commun (le $min$ des deux $\epsilon$), détail vite oublié. Enfin, un sous-espace vectoriel doit
être non vide : le chemin constant règle la question.

**Question 13**

**Stratégie.** L'inclusion $T \subset \mathcal{A}_{n}(\mathbb{R})$ est acquise (question 11). Pour la réciproque, il faut, à
partir d'une matrice antisymétrique $H$, fabriquer un chemin dans $O_{n}(\mathbb{R})$ de vitesse initiale $H$ :
l'exponentielle matricielle fournit $\gamma(t) = exp(tH)$, dont on vérifie qu'elle est orthogonale précisément
parce que $H$ est antisymétrique.
**Rédaction.** Soit $H \in \mathcal{A}_{n}(\mathbb{R})$, c'est-à-dire $H^{\top} = -H$. Posons $\gamma(t) = exp(tH)$ pour $t \in \mathbb{R}$.
$\gamma$ est à valeurs dans $O_{n}(\mathbb{R})$. La transposition est linéaire et continue sur $\mathcal{M}_{n}(\mathbb{R})$ (dimension finie)
et $(A^{k})^{\top} = (A^{\top})^{k}$ ; en transposant les sommes partielles de la série $\sum(tH)^{k}/k!$ et en passant à la
limite, il vient $exp(tH)^{\top} = exp(tH^{\top}) = exp(-tH)$. Comme $tH$ et $-tH$ commutent,

$\gamma(t)^{\top}\gamma(t) = exp(-tH)exp(tH) = exp(-tH + tH) = exp(0) = I_{n}.$

Donc $\gamma(t) \in O_{n}(\mathbb{R})$.
Vitesse initiale. $\gamma(0) = exp(0) = I_{n}$, et $t \mapsto exp(tH)$ est dérivable sur $\mathbb{R}$ de dérivée $H exp(tH)$
(résultat du cours sur l'exponentielle), d'où $\gamma^{\prime}(0) = H$. Donc $H \in T$, et $\mathcal{A}_{n}(\mathbb{R}) \subset T$.

Avec la question 11 :
$T = \mathcal{A}_{n}(\mathbb{R}), dimT = \frac{n(n - 1)}{2}.$

$\square$

**Commentaire du correcteur.** L'égalité d'ensembles se démontre par double inclusion, et seule
la seconde est à faire ici. Le calcul $exp(A)^{\top} = exp(A^{\top})$ doit être justifié (continuité de la transposition), de même que $exp(A)exp(B) = exp(A + B)$, qui exige $AB = BA$ — hypothèse satisfaite ici,
mais qu'il faut mentionner : sans elle l'identité est fausse en général. On peut ajouter que ce résultat
rend la question 12 rétrospectivement naturelle : l'espace tangent est un espace vectoriel parce qu'il
vaut $\mathcal{A}_{n}(\mathbb{R})$.

**Question 14**

**Stratégie.** Pour réfuter l'existence d'un maximum global, il suffit d'exhiber une suite d'éléments
de $SL_{n}(\mathbb{R})$ le long de laquelle $g$ tend vers $+\infty$ : les matrices diagonales $diag(t,1/t,1,...,1)$ ont un
déterminant égal à $1$ et une norme arbitrairement grande.
**Rédaction.** Pour $t > 0$, posons $D_{t} = diag(t, \frac{1}{t},1,...,1)$. Alors $detD_{t} = t \cdot \frac{1}{t} \cdot 1\cdot\cdot\cdot1 = 1$, donc
$D_{t} \in SL_{n}(\mathbb{R})$ (on utilise $n \geq 2$). De plus

$g(D_{t}) = tr(D_{t}^{\top}D_{t}) = t^{2} + \frac{1}{t^{2}} + (n - 2) -_{t}-_{\rightarrow}-_{+}-_{\infty}\rightarrow +\infty.$

Ainsi $g$ n'est pas majorée sur $SL_{n}(\mathbb{R})$; a fortiori elle n'y atteint pas de maximum global :

$g_{\vert SLn(\mathbb{R})}$ n'a pas de maximum global (elle n'est pas majorée).

$\square$

**Commentaire du correcteur.** La contre-preuve doit être explicite : une famille de matrices, la
vérification de la contrainte $det = 1$, le calcul de $g$. Dire « $SL_{n}(\mathbb{R})$ n'est pas borné donc $g$ n'a pas de
maximum » est un raccourci fautif — une fonction peut être bornée sur une partie non bornée. La
question prépare la 17 : c'est parce que $SL_{n}(\mathbb{R})$ est fermé mais non borné qu'on ne peut pas appliquer
directement le théorème des bornes atteintes, et qu'il faudra restreindre à un compact bien choisi.

**Question 15**

**Stratégie.** Les deux applications sont polynomiales en les coefficients, donc $\mathcal{C}^{1}$. Pour $g$, le développement est immédiat. Pour $det$, on utilise sa $n$-linéarité par rapport aux colonnes, puis le développement de chaque déterminant obtenu selon la colonne modifiée, ce qui fait apparaître les cofacteurs,
c'est-à-dire la comatrice. Le gradient est pris pour le produit scalaire canonique $\langle A,B\rangle = tr(A^{\top}B)$.
**Rédaction.** Régularité. $g(M) = \sum_{i,j} m_{ij}^{2}$ et $det(M) = \sum_{\sigma\in\mathfrak{S}n} \epsilon(\sigma)\prod_{i} m_{\sigma(i)i}$ sont des fonctions
polynomiales des coefficients de $M$ ; leurs dérivées partielles sont polynomiales, donc continues : $g$
et $det$ sont de classe $\mathcal{C}^{1}$ sur $\mathcal{M}_{n}(\mathbb{R})$.
Gradient de $g$. Pour $H \in \mathcal{M}_{n}(\mathbb{R})$,

$g(M + H) = tr\bigl(M^{\top}M + M^{\top}H + H^{\top}M + H^{\top}H\bigr) = g(M) + 2tr(M^{\top}H) + \Vert H\Vert^{2},$

e $2$ n $tr$ u $($ t $M$ il $i_{\top}$ sa $H$ nt$)t=r(H\langle2^{\top}MM,H) \rangle=$, s $t$ o $r\bigl($ it $(H^{\top}M)^{\top}\bigr) = tr(M^{\top}H)$. Comme $\Vert H\Vert^{2} = o(\Vert H\Vert)$, on obtient $dg(M)(H) =$

$\nabla g(M) = 2M.$

Gradient de $det$. Notons $C_{1}(M),...,C_{n}(M)$ les colonnes de $M$. L'application $det$ est $n$-linéaire
par rapport aux colonnes; la différentielle d'une application multilinéaire s'obtient en dérivant «
colonne par colonne » :

$ddet(M)(H) = \sum_{j=1}^{n}det\bigl(C_{1}(M),..., \{C_{j}\}(\{H\}),...,C_{n}(M)\bigr).$

**colonne** $j$

Développons le $j$-ième déterminant selon sa $j$-ième colonne : en notant $c_{ij}$ le cofacteur d'indice
$(i,j)$ de $M$ (qui, par construction, ne dépend pas des coefficients de la colonne $j$ de $M$), il vaut
$\sum_{i=1}^{n} h_{ij} c_{ij}$. Donc

$ddet(M)(H) = \sum_{i,j}c_{ij}h_{ij} = tr\bigl(Com(M)^{\top}H\bigr) = \bigl\langle Com(M),H\bigr\rangle,$

puisque $Com(M) = (c_{ij})_{i,j}$. Par unicité du gradient (représentation d'une forme linéaire dans un
espace euclidien) :
$\nabla det(M) = Com(M).$
$\square$

**Remarque.** On retrouve au passage $\frac{\partial det}{\partial m_{ij}}(M) = c_{ij}$, qui est la lecture « dérivées partielles » du

développement de Laplace $detM = \sum_{j} m_{ij}c_{ij}$ selon la ligne $i$.

**Commentaire du correcteur.** Le mot « gradient » n'a de sens qu'une fois le produit scalaire
fixé : ici $\langle A,B\rangle = tr(A^{\top}B)$, celui-là même dont $g$ est le carré de la norme. L'omettre rend le résultat
$\nabla det(M) = Com(M)$ indéfendable — avec un autre produit scalaire, la formule change. Attention
aussi à l'ordre des indices dans $tr(Com(M)^{\top}H)$ : c'est bien la comatrice, non sa transposée, qui
apparaît comme gradient, alors que c'est $Com(M)^{\top}$ qui intervient dans la formule $M Com(M)^{\top} =$
$det(M)I_{n}$.

**Question 16**

**Stratégie.** C'est exactement le cadre du théorème d'optimisation sous une contrainte du programme : $SL_{n}(\mathbb{R})$ est l'ensemble des zéros de $h = det-1$, application $\mathcal{C}^{1}$ sur l'ouvert $\mathcal{M}_{n}(\mathbb{R})$, et
$dh(M) /= 0$ en tout point de $SL_{n}(\mathbb{R})$. On en déduit la colinéarité des gradients, puis on exploite la
relation $Com(M) = (M^{\top})^{-1}$ et le déterminant pour identifier le coefficient.
sur **R** l'o **é** u **d** v **a** e **c** rt **ti** $\Omega$ **on** $=$**.** P $\mathcal{M}$ o $s_{n}$ o $($ n $\mathbb{R}$ s$)$, $h$ e$:$ t $\mathcal{M}SLn_{n}\left(\mathbb{R}\mathbb{R}\right) =\rightarrow h\mathbb{R}_{-},_{1}(h\{(0N\}\right)$. S $=$ oi $d$ t $eMt(N\in)S-L_{n}1($; $\mathbb{R}h)$ uesnt pdoeinctlaosùse $g_{\vert}\mathcal{C}_{SLn}^{1}(_{(}q_{\mathbb{R}}u_{)}$ easdtimonet1u5n)

extremum local.
La contrainte est régulière en $M$. On a $\nabla h(M) = \nabla det(M) = Com(M)$ et, la formule $M Com(M)^{\top} =$
$det(M)I_{n} = I_{n}$ montrant que $Com(M)^{\top} = M^{-1}$ est inversible, $Com(M) /= 0$, donc $dh(M) /= 0$.
Application du théorème d'optimisation sous une contrainte. $g$ et $h$ sont $\mathcal{C}^{1}$ sur $\Omega$, $M$ appartient
à $\mu$ co $\nabla X$ lin $h$ é $=($ a $M$ i $h$ re$)^{-}$, $s^{1}$,s $($ oa $\{$ iu $0$ t $\}$ t $2$ r$)$ e $M$,m $d$ e $h=$ n $($ t $M\mu$ d $C)$ it $o/=m$ (t $0($ r $M$ aedt$)$ u. $gc^{\vert}$ E $t^{X}$ inoanpdoemsnaenttteur $\lambda$ nm $=$ eesx $\mu$ tdr$/$ ee $2$ mg:urmadileonctasl)einl e $M$ xis:tedo $\mu$ nc $\in dg\mathbb{R}(M$ te$)$ l qetue $dh\nabla(Mg(M)$ s$)$ on $=$ t

$\exists\lambda \in \mathbb{R}, M = \lambda Com(M).$

Identification de $\lambda$ et conclusion. De $M Com(M)^{\top} = I_{n}$ on tire $Com(M) = (M^{-1})^{\top} = (M^{\top})^{-1}$.
La relation $M = \lambda(M^{\top})^{-1}$ donne, en multipliant à gauche par $M^{\top}$ :

$M^{\top}M = \lambda I_{n}.$

En prenant la trace : $n\lambda = tr(M^{\top}M) = g(M) = \Vert M\Vert^{2} > 0$ (car $M$ est inversible donc non nulle),
donc $\lambda > 0$. En prenant le déterminant : $det(M^{\top}M) = det(M)^{2} = 1$ et $det(\lambda I_{n}) = \lambda^{n}$, donc $\lambda^{n} = 1$;
comme $\lambda$ est un réel strictement positif, $\lambda = 1$. Ainsi $M^{\top}M = I_{n}$, c'est-à-dire $M \in O_{n}(\mathbb{R})$, et comme
$detM = 1$ :
$M \in SO_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Le théorème d'optimisation sous une contrainte est au programme, mais avec une hypothèse qu'il ne faut pas oublier : $dh(M) /= 0$. Ici elle est vraie en tout
point de $SL_{n}(\mathbb{R})$ et se vérifie en une ligne; l'invoquer sans la vérifier serait une faute de méthode.
Deuxième piège : de $\lambda^{n} = 1$ on ne peut pas conclure $\lambda = 1$ sans le signe — pour $n$ pair, $\lambda = -1$ vérifie
aussi $\lambda^{n} = 1$. C'est la trace, strictement positive, qui tranche. Enfin, la conclusion $M \in SO_{n}(\mathbb{R})$
demande les deux informations : $M^{\top}M = I_{n}$ et $detM = 1$, cette dernière venant de l'appartenance
à $SL_{n}(\mathbb{R})$.

**Question 17**

**Stratégie.** $SL_{n}(\mathbb{R})$ est fermé mais non borné (question 14) : le théorème des bornes atteintes ne
s'y applique pas directement. On restreint donc la recherche au sous-ensemble $\{M \in SL_{n}(\mathbb{R}), g(M) \leq$
$n\}$, qui est compact et non vide; le minimum y est atteint, et c'est un minimum global. La question 16
identifie alors le point de minimum.
**Rédaction.** Existence. Posons $K = \{M \in SL_{n}(\mathbb{R}), g(M) \leq n\}$.
— $K /= \emptyset$ : $I_{n} \in SL_{n}(\mathbb{R})$ et $g(I_{n}) = tr(I_{n}) = n$.
— $K$ est fermé : $K = SL_{n}(\mathbb{R})\cap g^{-1}(]-\infty,n])$ est l'intersection de deux fermés, $SL_{n}(\mathbb{R}) = det^{-1}(\{1\})$
et $g^{-1}(] - \infty,n])$, images réciproques de fermés par les applications continues $det$ et $g$.
— $K$ est borné : $M \in K$ entraîne $\Vert M\Vert^{2} = g(M) \leq n$.

En dimension finie, $K$ est donc compact et non vide; $g$ y est continue, donc, par le théorème des
b $g($ o $M$ rn$)$ es $>$ a $n$ tte $=$ in $g$ te $(I$ s, $)g_{\vert}\geq_{K} g$ a $($ t $M$ tein$)$ t, dsaonbco $M$ rne riénafélirsieeuleremeinniumnumpoidnet $gM$ s $u_{0}$ r $\in SKL$ . $($ P $\mathbb{R}$ o$)$ utrou $M$ t e $\in$ nt $S$ ie $Lr_{n}$: $($ c $\mathbb{R}$ e$)$ m $\backslash$ i $K$ nimonuma

$n 0 0 n$
global existe.
Valeur et points de minimum. Un minimum global est en particulier un extremum local; la
question 16 donne donc $M_{0} \in SO_{n}(\mathbb{R})$, et alors

$g(M_{0}) = tr(M_{0}^{\top}M_{0}) = tr(I_{n}) = n.$

Réciproquement, tout $M \in SO_{n}(\mathbb{R})$ vérifie $M \in SL_{n}(\mathbb{R})$ et $g(M) = n = g(M_{0})$ : c'est donc aussi un
point de minimum global. D'où

$Sm_{Ln}i_{(}n_{\mathbb{R})}g = n, \bigl\{M \in SL_{n}(\mathbb{R}), g(M) = n\bigr\} = SO_{n}(\mathbb{R}).$

$\square$

$d$

$3$
$g = 6,76$

$2$

$g = 2 I_{2}$
$1$

$a$
$-3 -2 -1 1 2 3$

$-1$
$-I_{2}$

$-2$

$-3$

**Figure 4** – Questions 14 et 17, illustrées sur la « tranche diagonale » $M = diag(a,d)$ de $SL_{2}(\mathbb{R})$ :
la contrainte $detM = ad = 1$ est l $\surd$'h perbole (trait plein), les lignes de niveau de $g(M) = a^{2} + d^{2}$
$\frac{y}{2}$
sont les cercles. Le cercle de rayon est tangent à l'hyperbole en $I_{2}$ et $-I_{2}$ (minimum $g = 2 = n$),
tandis que l'hyperbole s'échappe à l'infini : pas de maximum.

**Commentaire du correcteur.** L'existence ne se décrète pas : $SL_{n}(\mathbb{R})$ n'étant pas compact,
il faut la technique de restriction à un sous-niveau compact — c'est un savoir-faire explicitement
visé par le programme. Le second piège est de conclure « le minimum vaut $n$ » sans décrire tous
les points où il est atteint : la question demande « les points », au pluriel, et la réponse est un
ensemble, $SO_{n}(\mathbb{R})$, qu'il faut obtenir par double inclusion (la 16 donne un sens, le calcul direct
l'autre). Lecture géométrique : parmi les matrices de déterminant 1, celles de norme euclidienne
minimale sont exactement les rotations.
## III. Morphismes continus de $\mathbb{U}$ dans $GL_{n}(\mathbb{R})$

**Question 18**

**Stratégie.** Un sous-groupe borné de $\mathbb{R}^{\ast}$ ne peut contenir aucun élément de module $/= 1$, sans
quoi ses puissances (positives ou négatives) sortent de toute partie bornée. Il reste $\{1\}$ et $\{-1,1\}$.
On applique ensuite ce résultat à $det\circ\varphi$, dont l'image est un sous-groupe borné, puis on élimine la
valeur $-1$ par un argument de continuité.
**Rédaction.** Sous-groupes bornés de $(\mathbb{R}^{\ast},\times)$. Soit $H$ un sous-groupe borné de $\mathbb{R}^{\ast}$ et $x \in H$.
Cquoamnmd e $kH\rightarrow$ es $+$ t $\infty$ un;gsrio $\vert$ u $x$ p $\vert$ e $<$, $x1^{k}$, $\in\vert xH\vert_{k}$ p $\rightarrow$ ou $+$ r $\infty$ touqtu $k$ an $\in$ d $\mathbb{Z}k$, d $\rightarrow$ on$-$ c $\infty(\vert x\vert:^{k})$ l $e_{k}s_{\in\mathbb{Z}}$ deeustxbcoarsnséoen. tSie $\vert$ x $x$ c $\vert$ lu $>$ s, $1$ d, o $\vert x$ n $\vert c^{k} \vert\rightarrow x\vert +=\infty1$

et $x \in \{-1,1\}$. Ainsi $H \subset \{-1,1\}$. Réciproquement $\{1\}$ et $\{-1,1\}$ sont des sous-groupes bornés de
$\mathbb{R}^{\ast}$, et ce sont les seules parties de $\{-1,1\}$ contenant l'élément neutre et stables. D'où

Les sous-groupes bornés de $(\mathbb{R}^{\ast},\times)$ sont $\{1\}$ et $\{-1,1\}.$

dcoen $\varphi$ tCinoeuntesdsé.uquSmeonnocreipmhpaiosgumere $D\varphi d$. $e=$ L $t$'da $d$ ep $e$ p $t(($ l $G$ i $\varphi$ c $L$ a $(\mathbb{U}_{n}$ ti $()$ o $\mathbb{R})$ n$)$ e$,d$ s $\times e$ t $t)$ u $\circ$ dn $\varphi$ asn$:$ osu $\mathbb{U}($ s $\mathbb{R}$- $\rightarrow g^{\ast}$ r$,$ o $\times$ u $\mathbb{R}$ p$)^{\ast}$)e,edcstoenu $\mathbb{R}$ tni $n_{\ast}$ um(iocmorpamhgmeisemd'ceuondmegprgoorsuoéupepede'psaap(rpcoluimcnaptmoiosonéres-

phisme); c'est aussi l'image du compact $\mathbb{U}$ par une application continue, donc une partie compacte,
en particulier bornée. D'après ce qui précède, $D \subset \{-1,1\}$.

vSaiuetIllle $d$ r $e$ ep $t$ sr $($ te $\varphi$ en $($ aà $1$ i$)$ té$)$ claa $=$ rvt $d$ ear $e$ le $t-$ u $(I$ r $1_{n}$.$-)$ L $1=$'aep $1$ npeulninca $\theta\theta$ ti $=$ o,nle $0\theta$ t(h $\in$ uéno $\mathbb{R}$ rmè $\mapsto$ morep $d$ hd $et$ iess $\bigl($ m $\varphi$ ve $($ a $e$ ld $e^{i\theta}$ eu$)$ r $\bigr)$ gsreoisnuttpeceromsneétindnviuaoeiireeàslevfaonlueeruunrtisrreadisatun $\theta$ rs l $\{$ ee$-$ nnt $1$ er$,$ ue $1$ t $\}0$ reee)tt.

$1 2$
$\theta_{1}$ avec $det(\varphi(e^{i\theta2})) = 0$, ce qui est impossible car $\varphi(e^{i\theta2}) \in GL_{n}(\mathbb{R})$. Donc $det(\varphi(z)) = 1$ pour tout
$z \in \mathbb{U}$ (tout $z \in \mathbb{U}$ s'écrit $e^{i\theta}$), c'est-à-dire

$\varphi(\mathbb{U}) \subset SL_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Deux étapes bien distinctes, à ne pas fondre en une : la classification des sous-groupes bornés donne $det\varphi(z) \in \{-1,1\}$, mais pas $det\varphi(z) = 1$; il faut un second
argument, de connexité (ou le théorème des valeurs intermédiaires, plus élémentaire). Le mécanisme
« borné $+$ stable par puissances $\Rightarrow$ module 1 » est le même qu'aux questions 8–9 : c'est le fil du
problème.

**Question 19**

**Stratégie.** Même mécanisme, transporté sur un vecteur propre : si $\lambda$ est valeur propre de $\varphi(z)$
de vecteur propre $X$, alors $\lambda^{k}$ est valeur propre de $\varphi(z^{k}) = \varphi(z)^{k}$ avec le même vecteur propre, et
la compacité de $\varphi(\mathbb{U})$ borne $\vert\lambda\vert^{k}$ pour tout $k \in \mathbb{Z}$. $n$
**Rédaction.** Soit $z \in \mathbb{U}$ et $\lambda \in Sp_{\mathbb{C}}(\varphi(z))$; soit $X \in \mathbb{C} \backslash \{0\}$ tel que $\varphi(z)X = \lambda X$. Comme $\varphi(z)$
erdésoctnuinnrerveenrcseibilme,m $\lambda$ é$/=$ dia $0$ t.eP(oeutrs $k$ on $\in$ a $\mathbb{Z}$ n,al $zo^{k}$ g $\in$ ue $\mathbb{U}$ poetu,r $\varphi$ leéstaexnptousnanmtsornpéhgiastmifes,dàe pgarortuipredse, $\varphi\varphi\left(zz^{k}\right)^{-}=^{1}X\varphi(=z)\lambda^{k -};^{1}$ u $X$ ne)

$\varphi(z^{k})X = \varphi(z)^{k}X = \lambda^{k}X, k \in \mathbb{Z}.$

L'ensemble $\varphi(\mathbb{U})$ est compact (image du compact $\mathbb{U}$ par l'application continue $\varphi$), et l'application
$\mathcal{M}$ bo $r_{n}$ n $($ é $\mathbb{R}$ p$)$ a $\rightarrow$ r u $\mathbb{C}n^{n}$ r,é $A$ el $\mapsto R A>X0$., Cesotmlimnéeai $\varphi$ re $(zd_{k}$ o$)$ n $\in$ c $\varphi$ co $($ n $\mathbb{U}$ t$)$ inpuoeu:rl'teonustem $k$ b $\in$ le $\mathbb{Z}\{$, $AX, A \in \varphi(\mathbb{U})\}$ est compact, donc

$\vert\lambda\vert^{k} \Vert X\Vert = \Vert\lambda^{k}X\Vert = \Vert\varphi(z^{k})X\Vert \leq R, k \in \mathbb{Z}.$

Avec $\Vert X\Vert > 0$, la suite $(\vert\lambda\vert^{k})_{k\in\mathbb{Z}}$ est bornée, ce qui, comme à la question 18, impose $\vert\lambda\vert = 1$. Donc

$Sp_{\mathbb{C}}(\varphi(z)) \subset \mathbb{U}.$

$\square$

**Commentaire du correcteur.** Le vecteur propre $X$ est complexe alors que $\varphi(z)$ est réelle : la
norme utilisée est celle de $\mathbb{C}^{n}$, et il faut le dire. Il faut aussi les exposants négatifs — se limiter à
$k \in \mathbb{N}$ ne donne que $\vert\lambda\vert \leq 1$. Enfin, $\lambda /= 0$ doit être signalé avant de manipuler $\lambda^{-1}$.

**Question 20**

**Stratégie.** Application directe du fait que $x \mapsto e^{ix}$ est un morphisme de $(\mathbb{R},+)$ dans $(\mathbb{U},\times)$,
composé avec le morphisme $\varphi$.
**Rédaction.** Pour $(x,y) \in \mathbb{R}^{2}$, $e^{i(x+y)} = e^{ix}e^{iy}$, et $\varphi$ est un morphisme de groupes de $(\mathbb{U},\times)$ dans
$(GL_{n}(\mathbb{R}),\times)$, donc

$\Psi(x + y) = \varphi\bigl(e^{i(x+y)}\bigr) = \varphi\bigl(e^{ix}e^{iy}\bigr) = \varphi(e^{ix})\varphi(e^{iy}) = \Psi(x)\Psi(y).$

$\forall(x,y) \in \mathbb{R}^{2}, \Psi(x + y) = \Psi(x)\Psi(y).$

Notons pour la suite trois conséquences immédiates : $\Psi$ est continue sur $\mathbb{R}$ (composée de $x \mapsto e^{ix}$ et
de $\varphi$, continues), $\Psi(0) = \varphi(1) = I_{n}$, et $\Psi$ est $2\pi$-périodique, à valeurs dans $GL_{n}(\mathbb{R})$ (et même dans
$SL_{n}(\mathbb{R})$ d'après la question 18). $\square$

**Commentaire du correcteur.** Question de transition, à traiter en trois lignes. Le seul vrai
enjeu est d'en tirer, dès maintenant, la continuité de $\Psi$ et la valeur $\Psi(0) = I_{n}$ : ces deux faits sont
utilisés sans arrêt dans les questions 21 à 23, et les oublier oblige à des justifications rétroactives.

**Question 21**

**Stratégie.** $\Psi$ est continue, donc $F$, primitive de $\Psi$ nulle en $0$, est $\mathcal{C}^{1}$ (théorème fondamental,
valable pour les fonctions à valeurs dans un espace normé de dimension finie). Comme $F^{\prime}(0) =$
$\Psi(0) = I_{n}$, on a $F(x) \sim xI_{n}$ au voisinage de $0$ : la matrice $F(x)/x$ tend vers $I_{n}$, qui est dans l'ouvert
$GL_{n}(\mathbb{R})$, d'où l'inversibilité pour $x$ petit et non nul.
dcoendt **R** iinm **é** u **d** een **a**.s **c** Di **t** oo **i** n **o** n **n** cfi**.** n $FF$ ieee:sstlt'da $\mathcal{C}$ p $e^{1}$ p.cll $\Psi$ iacsa$:$ ste $\mathbb{R}$ io $\mathcal{C}$ n $\rightarrow_{1}$, $F\mathcal{M}$ av$:e^{n}x$ c $(\mathbb{R}\mapsto F)(0$ e $\int_{0}^{x})$ st $=\Psi$ co $0($ n $t)$ teit $d$ n $tF$ ue $e_{\prime}($ s( $0$ tq$)$ ud $=$ eosnt $\Psi$ cio $($ dn $0$ é$)$ 2r $=$ i0v)a $I$ ebtl.e $\mathcal{M}$ s $u^{n}$ r $(\mathbb{R}\mathbb{R})$,edset udnéreivspéeac $Fe^{\prime}$ n $=$ orm $\Psi$ é,

$n$
$GL_{n}(\mathbb{R})$ est un ouvert. $det$ est continue sur $\mathcal{M}_{n}(\mathbb{R})$ (fonction polynomiale des coefficients) et
$GL_{n}(\mathbb{R}) = det^{-1} \bigl(\mathbb{R} \backslash \{0\}\bigr)$ est l'image réciproque de l'ouvert $\mathbb{R} \backslash \{0\}$ : c'est un ouvert de $\mathcal{M}_{n}(\mathbb{R})$.

$xF_{\prime}$ I $($ n $0$ v$)$ e $+$ rs $x$ ib $\eta$ il $($ i $x$ té$) =$ prè $x$ s $\bigl(I$ de $+0$. $\eta($ L $x$ e$)\bigr)$ daévveeclo $\eta$ p $($ p $x$ e$)$ m $\rightarrow$ ent $0$ lqiumaintéd d $x$ e $\rightarrow F0$ à. Cl'oomrdmree1 $G$ e $L$ n $(0\mathbb{R})$ s'eésctriotu $F$ ve $($ r $x$ t$)$ e $=$ t c $F$ on $($ t $0$ i$)$ en $+$ t
$n n$
$I_{n}$, il existe $r > 0$ tel que toute matrice $A$ vérifiant $\Vert A - I_{n}\Vert < r$ soit inversible. Par définition de la
l $F$ im $(x$ it$)$ ee,silteaxliosrtsel $\alpha$ e p $>$ ro $0$ dtueiltqduue $\vert$ s $x$ c $\vert$ al $\leq$ air $\alpha$ e $\Rightarrow$ non $\Vert\eta$ n $($ u $x$ l$)\Vert x<$ pa $r$ r, udnonecm $Ia_{n}$ t $+$ ri $\eta$ ce $(x$ i$)$ nv $\in$ er $G$ si $Lb_{n}$ le $(\mathbb{R}$: $)$. Pour $x \in [-\alpha;\alpha]\backslash\{0\}$,

$F$ est $\mathcal{C}^{1}$ sur $\mathbb{R},$ et il existe $\alpha > 0$ tel que $F(x) \in GL_{n}(\mathbb{R})$ pour $x \in [-\alpha;\alpha] \backslash \{0\}.$

$\square$

**Commentaire du correcteur.** Le raisonnement repose sur trois briques du cours qu'il faut
nommer : intégrale d'une fonction vectorielle continue et dérivation de sa borne supérieure; caractère
ouvert de $GL_{n}(\mathbb{R})$ (l'énoncé demande explicitement de le justifier); et le développement limité à
l'ordre 1. L'erreur à éviter est de croire que $F(x)$ est inversible « parce que proche de $I_{n}$ » : c'est
$F(x)/x$ qui est proche de $I_{n}$, et l'exclusion de $x = 0$ est indispensable puisque $F(0) = 0$ n'est pas
inversible.

**Question 22**

soubrti **S** lean **tr** tfe **a** an **t** iê **é** nt **g** sri **i** e **e** $\Psi$ t**.** rLacon'imsdlaemntéeteitpé $[$ r $x$ of$,$ do $x$ un $+$ ictti $\alpha$ do'$]$ nu,nnceeellqfeoun $\Psi$ icf $($ ta $x$ iiot $+$ na $\mathcal{C}$ p $t)_{1}$ pa $=$ (rdai $\Psi$ îfftér $($ re $x$ e$)F$ n $\Psi$ c $($ e $(\alpha t$ d $\right)$,epindevremeurxesitvbadleleedus'roasrptdrieèrs $F\Psi$ la) $(x$ pq$)$ uaredseutniole'ninmt2éa1gt.rrOaiclnee

constante : c'est le gain de régularité recherché.
**Rédaction.** Soit $x \in \mathbb{R}$. Le changement de variable affine $t = x + s$ (licite pour une fonction
continue à valeurs vectorielles) donne

$\int_{x}^{x+\alpha} \Psi(t)dt = \int_{0}^{\alpha} \Psi(x + s)ds = \int_{0}^{\alpha} \Psi(x)\Psi(s)ds = \Psi(x)\int_{0}^{\alpha} \Psi(s)ds = \Psi(x)F(\alpha),$

où l'on a utilisé la question 20 puis la linéarité de l'intégrale vis-à-vis de l'application linéaire
$A \mapsto \Psi(x)A$ (le coefficient $(i,j)$ de $\Psi(x)\Psi(s)$ est $\sum_{k} \Psi(x)_{ik}\Psi(s)_{kj}$, dont l'intégrale en $s$ vaut
$\sum_{k} \Psi(x)_{ik}F(\alpha)_{kj}$). Comme $\alpha \in [-\alpha;\alpha] \backslash \{0\}$ et $\alpha > 0$, la question 21 assure que $F(\alpha)$ est inversible, d'où $\bigl( \bigr)$
$\forall x \in \mathbb{R}, \Psi(x) = \int^{x+\alpha} \Psi(t)dt \bigl(F(\alpha)\bigr)^{-1}.$

$\frac{x}{x+\alpha}$

Régularité. Par la relation de Chasles, $\int_{x} \Psi(t)dt = F(x+\alpha)-F(x)$. Or $F$ est $\mathcal{C}^{1}$ (question 21),
donc $x \mapsto F(x + \alpha) - F(x)$ l'est aussi, et $\Psi$, produit de cette application par la matrice constante

$F(\alpha)^{-1}$ (application linéaire, donc $\mathcal{C}^{\infty}$), est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$, avec

$\Psi^{\prime}(x) = \bigl(\Psi(x + \alpha) - \Psi(x)\bigr)F(\alpha)^{-1}.$

$\Psi$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}.$

$\square$

$F(\alpha) = \int_{0}^{\alpha} \Psi \int_{x}^{x+\alpha} \Psi = \Psi(x)F(\alpha)$

$t$
$0 \alpha x x + \alpha$

translation de $x$

**Figure 5** – Question 22 : la fenêtre d'intégration de largeur $\alpha$ translatée de $x$. La relation $\Psi(x+s) =$
$\Psi(x)\Psi(s)$ transforme la translation en multiplication à gauche par $\Psi(x)$; comme $F(\alpha)$ est inversible,
$\Psi$ hérite de la régularité de $F$.

**Commentaire du correcteur.** C'est le ressort de toute la partie III : une identité purement
algébrique ( $\Psi(x + y) = \Psi(x)\Psi(y)$) plus la continuité donnent la classe $\mathcal{C}^{1}$. Deux justifications ne
doivent pas sauter : sortir $\Psi(x)$ de l'intégrale (linéarité de l'intégrale composée avec une application
linéaire — ce n'est pas une « constante » scalaire, l'ordre des facteurs compte), et l'inversibilité de
$F(\alpha)$, qui vient de la question 21 avec $\alpha /= 0$.

**Question 23**

**Stratégie.** La relation $\Psi(x + h) = \Psi(x)\Psi(h)$ montre que $\Psi$ est solution du système différentiel
linéaire $Y^{\prime} = Y M$ avec $Y (0) = I_{n}$, où $M = \Psi^{\prime}(0)$. On identifie $\Psi$ à $x \mapsto exp(xM)$ en dérivant le
produit $\Psi(x)exp(-xM)$, dont on montre qu'il est constant.
**Rédaction.** Équation différentielle. Soit $x \in \mathbb{R}$. Pour $h /= 0$,

$\frac{\Psi(x + h) - \Psi(x)}{h} = \frac{\Psi(x)\Psi(h) - \Psi(x)\Psi(0)}{h} = \Psi(x) \cdot \frac{\Psi(h) - \Psi(0)}{h} -_{h}-_{\rightarrow}-\rightarrow_{0} \Psi(x)\Psi^{\prime}(0) = \Psi(x)M,$

en utilisant $\Psi(0) = I_{n}$ et la continuité de $A \mapsto \Psi(x)A$. Donc

$\forall x \in \mathbb{R}, \Psi^{\prime}(x) = \Psi(x)M.$

dériIvdéeen$-$ tifi $M$ ca $e$ t $x$ io $p$ n $($.$-$ P $x$ o $M$ so$)$ n $=$ s $\Theta-(exx)p=(-\Psi xM(x\right)Mexp$ ( $($ c$-$ ou $x$ r $M$ s s$)$ u.rLl''aexpppolinceantitoienll $x$ e; $\mapsto Me$ c $x$ o $p$ m $(-$ m $x$ u $M$ te$)$ aveesct $e$ d $x$ é $p$ ri $($ v$-$ a $x$ b $M$ le $)$ d)e.

Par dérivation d'un produit d'applications à valeurs matricielles (application bilinéaire) :

$\Theta^{\prime}(x) = \Psi^{\prime}(x)exp(-xM) + \Psi(x)\bigl( - M exp(-xM)\bigr) = \Psi(x)M exp(-xM) - \Psi(x)M exp(-xM) = 0.$

$\Theta$ est donc constante sur l'intervalle $\mathbb{R}$, égale à $\Theta(0) = \Psi(0)exp(0) = I_{n}$. En multipliant à droite
par $exp(xM)$, inverse de $exp(-xM)$ :

$\forall x \in \mathbb{R}, \Psi(x) = \varphi\bigl(e^{ix}\bigr) = exp(xM), M = \Psi^{\prime}(0).$

$\square$

**Commentaire du correcteur.** La multiplication matricielle n'étant pas commutative, il faut
respecter les côtés : $\Psi^{\prime}(x) = \Psi(x)M$ et non $M\Psi(x)$ (ici les deux sont d'ailleurs vrais, car $\Psi(x) =$
$exp(xM)$ commute avec $M$, mais rien ne le dit avant la conclusion). La dérivée de $x \mapsto exp(-xM)$
est un résultat du cours à citer, non à redémontrer. Enfin, l'argument « dérivée nulle sur un intervalle
$\Rightarrow$ constante » vaut pour une fonction à valeurs vectorielles définie sur un intervalle : $\mathbb{R}$ en est un,
il suffit de le signaler.

## IV. Morphismes de $(\mathbb{R},+)$ dans $(GL_{n}(\mathbb{R}),\times)$

**Question 24**

**Stratégie.** Si $P = R + iS$ conjugue $A$ et $B$ dans $\mathcal{M}_{n}(\mathbb{C})$, l'égalité $AP = PB$ se scinde en
$AR = RB$ et $AS = SB$ par parties réelle et imaginaire. Il suffit alors de trouver $t \in \mathbb{R}$ tel que $R+tS$
soit inversible : le polynôme $t \mapsto det(R + tS)$ n'est pas nul (il vaut $detP /= 0$ en $t = i$), donc il n'a
qu'un nombre fini de racines.
**Rédaction.** Par hypothèse il existe $P \in GL_{n}(\mathbb{C})$ telle que $A = PBP^{-1}$, soit $AP = PB$. Écrivons
$P = R + iS$ avec $R,S \in \mathcal{M}_{n}(\mathbb{R})$ (parties réelle et imaginaire coefficient par coefficient). Comme $A$
et $B$ sont réelles,
$AP = AR + iAS, PB = RB + iSB,$

et l'identification des parties réelle et imaginaire (unique décomposition d'une matrice complexe)
donne
$AR = RB$ et $AS = SB.$
Par conséquent, pour tout $t \in \mathbb{C}$, $A(R + tS) = (R + tS)B$.

Considérons $\pi(t) = det(R + tS)$. C'est une fonction polynomiale de $t$ à coefficients réels (le
déterminant est un polynôme en les coefficients, eux-mêmes affines en $t$), de degré au plus $n$. Vue
comme polynôme de $\mathbb{C}[t]$, elle vérifie $\pi(i) = det(R+iS) = detP /= 0$ : $\pi$ n'est donc pas le polynôme
nul. Un polynôme non nul de degré $\leq n$ possède au plus $n$ racines; comme $\mathbb{R}$ est infini, il existe
$t_{0} \in \mathbb{R}$ tel que $\pi(t_{0}) /= 0$. Posons $Q = R+t_{0}S \in \mathcal{M}_{n}(\mathbb{R})$ : $detQ /= 0$, donc $Q \in GL_{n}(\mathbb{R})$, et $AQ = QB$
donne
$A = QBQ^{-1}$ avec $Q \in GL_{n}(\mathbb{R}) : A$ et $B$ sont semblables dans $\mathcal{M}_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Le point délicat est de ne pas confondre « $\pi$ est un polynôme
à coefficients réels » et « $\pi$ ne s'annule pas sur $\mathbb{R}$ » : c'est justement parce qu'on l'évalue en $t = i$,
hors de $\mathbb{R}$, qu'on sait qu'il est non nul, et c'est ensuite la finitude de l'ensemble de ses racines qui
fournit un $t_{0}$ réel convenable. Écrire directement « $R$ ou $S$ est inversible » est faux en général.

**Question 25**

**Stratégie.** On raisonne par contraposée : si $kerN = kerN^{2}$, une récurrence montre que $kerN^{k} =$
$kerN$ pour tout $k \geq 1$; la nilpotence donne alors $kerN = \mathbb{C}^{n}$, donc $N = 0$.

**Rédaction.** L'inclusion $kerN \subset kerN^{2}$ est toujours vraie ( $Nx = 0$ entraîne $N^{2}x = N(0) = 0$).
Supposons $kerN^{2} = kerN$ et montrons par récurrence sur $k \geq 1$ que $kerN^{k} = kerN$.

— $k = 1$ : évident.
— Hérédité : supposons $kerN^{k} = kerN$ pour un $k \geq 1$, et soit $x \in kerN^{k+1}$. Alors $N^{k}(Nx) =$
$N^{k+1}x = 0$, donc $Nx \in kerN^{k} = kerN$, c'est-à-dire $N^{2}x = 0$, donc $x \in kerN^{2} = kerN$. Ainsi
$kerN^{k+1} \subset kerN$, et l'inclusion réciproque est immédiate.
Comme $N$ est nilpotente, il existe $m \geq 1$ tel que $N^{m} = 0$, donc $kerN = kerN^{m} = \mathbb{C}^{n}$, ce qui signifie
$N = 0$. Par contraposée, si $N$ est nilpotente et non nulle, alors

$ker(N) /= ker(N^{2}).$

$\square$

**Commentaire du correcteur.** La contraposée est ici bien plus rapide qu'un raisonnement
direct. Deux détails qui coûtent : préciser que l'inclusion $kerN \subset kerN^{2}$ est acquise (une égalité
d'ensembles se prouve par double inclusion), et utiliser l'existence d'un indice de nilpotence $m$ —
que le programme majore par $n$, mais dont on n'a besoin ici que de l'existence.

**Question 26**

**Stratégie.** $exp(2\pi M) = \Psi(2\pi) = \varphi(e^{2i\pi}) = \varphi(1) = I_{n}$ : la $2\pi$-périodicité de $x \mapsto e^{ix}$ se
transporte en une équation sur $M$. On la lit ensuite sur un vecteur propre : $\lambda$ valeur propre de $M$
donne $e^{2\pi\lambda}$ valeur propre de $exp(2\pi M) = I_{n}$.
**Rédaction.** D'après la question 23, $\Psi(x) = exp(xM)$ pour tout $x \in \mathbb{R}$. En particulier, $\varphi$ étant
un morphisme de groupes,

$exp(2\pi M) = \Psi(2\pi) = \varphi\bigl(e^{2i\pi}\bigr) = \varphi(1) = I_{n}.$

Soit $\lambda \in Sp_{\mathbb{C}}(M)$ et $X \in \mathbb{C}^{n}\backslash\{0\}$ tel que $MX = \lambda X$. Alors $M^{k}X = \lambda^{k}X$ pour tout $k \in \mathbb{N}$, donc,
en appliquant l'application linéaire continue $A \mapsto AX$ aux sommes partielles de la série définissant
$exp(2\pi M)$ et en passant à la limite,

$exp(2\pi M)X = \sum_{k=0}^{+\infty} \frac{(2\pi)^{k}}{k!}M^{k}X = \Bigl(\sum_{k=0}^{+\infty} \frac{(2\pi\lambda)^{k}}{k!}\Bigr)X = e^{2\pi\lambda}X.$

Or $exp(2\pi M)X = I_{n}X = X$ et $X /= 0$, donc $e^{2\pi\lambda} = 1$. L'équation $e^{w} = 1$ d'inconnue $w \in \mathbb{C}$ équivaut
à $w \in 2i\pi\mathbb{Z}$ : il existe donc $k \in \mathbb{Z}$ tel que $2\pi\lambda = 2i\pi k$, soit $\lambda = ik$. D'où

$Sp_{\mathbb{C}}(M) \subset \{ik, k \in \mathbb{Z}\}.$

$\square$

**Remarque.** On peut aussi invoquer le résultat du cours $Sp_{\mathbb{C}}(exp(A)) = \{e^{\lambda}, \lambda \in Sp_{\mathbb{C}}(A)\}$ :
$Sp_{\mathbb{C}}(I_{n}) = \{1\}$ donne aussitôt $e^{2\pi\lambda} = 1$.

**Commentaire du correcteur.** Le calcul $exp(2\pi M)X = e^{2\pi\lambda}X$ doit être justifié : on ne «
remplace » pas $M$ par $\lambda$ dans une série sans dire que l'on applique une application linéaire continue
aux sommes partielles. Attention également à résoudre correctement $e^{2\pi\lambda} = 1$ dans $\mathbb{C}$ : la solution
générale est $\lambda \in i\mathbb{Z}$, non $\lambda = 0$.

**Question 27**

**Stratégie.** C'est la décomposition en sous-espaces caractéristiques, au programme : sur $\mathbb{C}$, le
polynôme caractéristique est scindé, le théorème de Cayley–Hamilton et le lemme de décomposition
dbdeleoslcans,opycaharuatqixeudsetorbnilcnotecenmétte $\mathbb{C}$ an $n^{n}$ ttt $=$ trriia $\bigoplus_{i}$ annggu $k$ ul $e$ la $r$ ai $($ ir $M$ ree. à$-$ t $\lambda$ e $r^{i}Im^{n}$ e$)s^{m}d^{i}$,iaegtodnaanusxuéngeaubxa.seOandsaépptaéree $M$ alodrsevliaenptardtiiaegdoinaagloenpaaler

**Rédaction.** Sur $\mathbb{C}$, $\chi_{M}$ est scindé : $\chi_{M} = \prod_{i=1}^{r}(X - \lambda_{i})^{m_{i}}$ avec $\lambda_{1},...,\lambda_{r}$ les valeurs propres
complexes distinctes de $M$ et $\sum_{i} m_{i} = n$. Le théorème de Cayley–Hamilton donne $\chi_{M}(M) = 0$, et
les polynômes $(X - \lambda_{i})^{m_{i}}$ sont deux à deux premiers entre eux (racines distinctes) : le lemme de
décomposition des noyaux fournit

$\mathbb{C}^{n} = \bigoplus_{i=1}^{r}F_{i}, F_{i} = ker\bigl((M - \lambda_{i}I_{n})^{m_{i}}\bigr), dimF_{i} = m_{i}.$

Chaque $F_{i}$ est stable par l'endomorphisme $u$ canoniquement associé à $M$, car $u$ commute avec
$(uu --\lambda\lambda_{i}idid)^{m}e^{i}$ s.tSnuirlp $F$ o $t_{i}$,enl'te.ndomorphisme induit vérifie $(u_{\vert F_{i}} - \lambda_{i} id)^{m_{i}} = 0$ : l'endomorphisme $\nu_{i} =$

$\vert F_{i} i n$
Choisissons une base $\mathcal{B}_{i}$ de chaque $F_{i}$ et concaténons-les en une base $\mathcal{B}$ de $\mathbb{C}$ . Dans $\mathcal{B}$, la matrice
de $u$ est diagonale par blocs :

$P^{-1}MP = diag\bigl(\lambda_{1}I_{m1} + N_{1}, ..., \lambda_{r}I_{mr} + N_{r}\bigr),$

où $N_{i} = Mat_{\mathcal{B}_{i}}(\nu_{i})$ est nilpotente et $P \in GL_{n}(\mathbb{C})$ est la matrice de passage. Posons

$D = diag\bigl(\lambda_{1}I_{m1},...,\lambda_{r}I_{mr}\bigr), N = diag\bigl(N_{1},...,N_{r}\bigr).$

Alors :
— $D$ est diagonale, et $Sp_{\mathbb{C}}(D) = \{\lambda_{1},...,\lambda_{r}\} = Sp_{\mathbb{C}}(M)$;
— $N$ est nilpotente : $N^{k} = diag(N_{1}^{k},...,N_{r}^{k})$ est nulle dès que $k$ dépasse tous les indices de nilpotence des $N_{i}$ ;
— $DN = ND$ : le produit se calcule bloc par bloc, et $(\lambda_{i}I_{m_{i}})N_{i} = N_{i}(\lambda_{i}I_{m_{i}})$ puisqu'une matrice
scalaire commute avec toute matrice.
$M$ est semblable dans $\mathcal{M}_{n}(\mathbb{C})$ à $D + N$ avec $D$ diagonale, $N$ nilpotente, $DN = ND, Sp_{\mathbb{C}}(D) = Sp_{\mathbb{C}}(M).$

$\square$

**Commentaire du correcteur.** La décomposition en sous-espaces caractéristiques est au programme, y compris sa traduction matricielle (« similitude à une matrice diagonale par blocs, chaque
bloc diagonal étant triangulaire et à termes diagonaux égaux ») : on peut donc la citer. Ce qui
reste à faire, et qui est l'objet réel de la question, c'est la séparation $D + N$ et la vérification des
trois propriétés demandées, en particulier la commutation — c'est elle qui autorisera $exp(D +N) =$
$exp(D)exp(N)$ à la question suivante, et elle n'est vraie que parce que chaque bloc de $D$ est scalaire. Une décomposition « partie diagonale $+$ partie hors-diagonale » d'une matrice triangulaire
quelconque ne commuterait pas.

**Question 28**

Com **S** m **tr** e **at** $D$ **ég** e **i** t **e** $N$**.** Lcaoqmumesuttioennt,26 $ex$ d $p$ o $($ n $2$ n $\pi$ e $(DSp+_{\mathbb{C}}(ND\right) \subset= ie\mathbb{Z}x$, $p($ d $2$ o $\pi$ n $D$ c $)eexxpp(2(2\pi\pi DN))=$, e $It_{n}ex$ p $p$ u $($ is $2$ q $\pi$ u $($ e $DD+$ e $N$ st$))$ di $=$ ag $I$ onaplaer.

$n$
similitude : il reste $exp(2\pi N) = I_{n}$. On en déduit $kerN^{2} \subset kerN$, puis on conclut par la question 25.
**Rédaction.** Soit $P \in GL_{n}(\mathbb{C})$ telle que $M = P(D + N)P^{-1}$ (question 27).

Calcul de $exp(2\pi D)$. $D$ est diagonale, de coefficients diagonaux $\mu_{1},...,\mu_{n}$ appartenant à $Sp_{\mathbb{C}}(D) =$
$Sp_{\mathbb{C}}(M) \subset \{ik,k \in \mathbb{Z}\}$ (question 26). L'exponentielle d'une matrice diagonale étant la matrice dia-
gonale des exponentielles,

$exp(2\pi D) = diag\bigl(e^{2\pi\mu1},...,e^{2\pi\mu n}\bigr) = diag\bigl(e^{2i\pi k1},...,e^{2i\pi kn}\bigr) = I_{n}$

puisque $e^{2i\pi k} = 1$ pour $k \in \mathbb{Z}$. $\bigl($

c $N$ o$)$ m $\bigr)$ C $P$ m $a^{-}$ ulc $t^{1}$ ue(nletdx,epo $e$ n $x$ e $p$ n $($ t $2$ i $\pi$ el $N$ le$)$ d. eDm'aaptrrèiscelsasqeumebstlaiobnles2)6,,d $e$ o $x$ n $p$ c $(2e\pi xMp(2)\pi=(DI^{n}+$; $N$ or$))ex=p(I2_{n}\pi$. $M$ Co$)$ m $=$ m $P$ e $e2x\pi pD 2$ e $\pi$ t $(2D\pi N+$

$I_{n} = exp\bigl(2\pi D + 2\pi N\bigr) = exp(2\pi D)exp(2\pi N) = exp(2\pi N),$

d'où
$exp(2\pi D) = I_{n}$ et $exp(2\pi N) = I_{n}.$

Nullité de $N$. $N$ étant nilpotente, la série définissant $exp(2\pi N)$ est une somme finie et

$0 = exp(2\pi N) - I_{n} = 2\pi N + \sum_{k\geq2} \frac{(2\pi)^{k}}{k!}N^{k} = 2\pi N + N^{2}T, T = \sum_{k\geq2} \frac{(2\pi)^{k}}{k!}N^{k-2},$

où $T$ est un polynôme en $N$, donc commute avec $N$. Soit $x \in kerN^{2}$ : alors

$2\pi Nx = -N^{2}Tx = -TN^{2}x = 0,$

donc $Nx = 0$ et $x \in kerN$. Ainsi $kerN^{2} \subset kerN$, et l'inclusion réciproque étant toujours vraie,
$kerN = kerN^{2}$. D'après la question 25 (contraposée), une matrice nilpotente vérifiant $kerN =$
$kerN^{2}$ est nulle :
$N = 0,$ donc $M$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{C}).$

$\square$

**Commentaire du correcteur.** Trois vérifications à ne pas sauter : la commutation de $2\pi D$ et
$2\pi N$ (sans elle, $exp(A + B) = exp(A)exp(B)$ est faux); le fait que $T$ commute avec $N$, qui vient de
ce que $T$ est un polynôme en $N$ ; et le passage par la question 25, qui est manifestement la raison
de sa présence dans le sujet. Une variante correcte consiste à noter que $2\pi I_{n} + NT^{\prime}$ est inversible
(matrice scalaire non nulle plus nilpotente) et à simplifier; l'itinéraire par la question 25 est celui
que l'énoncé prépare.

**Question 29**

**Stratégie.** On sait maintenant que $M$ est diagonalisable sur $\mathbb{C}$, de valeurs propres dans $i\mathbb{Z}$.
COonmcmonest $M$ ruietsatlroéreslllea,mlesatvraicleeurrésepllreo $B$ pr,edsinagoonnraéleellpeasrvbonlotcpsa $k$ r $J$ pa(iarevsecco $J$ nj $=$ ug $\bigl(u_{0}$ é $e_{-}s_{1}$ d $\bigr)$ e) emtê $0$ m, equmiualtleipmlicêimtée.
$j 1 0$
polynôme caractéristique que $M$ et est diagonalisable : $M$ et $B$ sont semblables sur $\mathbb{C}$, donc sur $\mathbb{R}$
par la question 24. Il ne reste qu'à calculer $exp(xB)$, et $exp(xkJ) = R_{xk}$.
**Rédaction.** Structure du spectre. D'après les questions 26 et 28, $M$ est diagonalisable dans
$\mathcal{M}_{n}(\mathbb{C})$ et $Sp_{\mathbb{C}}(M) \subset i\mathbb{Z}$. Comme $M$ est réelle, $\chi_{M}$ est à coefficients réels, donc $\chi_{M}(z\bar) = \chi_{M}(z)$ : les
racines non réelles de $\chi_{M}$ vont par paires conjuguées de même multiplicité. Notons $K$ l'ensemble des
entiers $k > 0$ tels que $ik \in Sp_{\mathbb{C}}(M)$, $m_{k} \geq 1$ la multiplicité de $ik$ (égale à celle de $-ik$), et $m_{0} \geq 0$
la multiplicité de la valeur propre $0$. Alors, en posant $p = \sum_{k\in K} m_{k}$ :

$\chi_{M} = X^{m0} \prod_{k\in K} \bigl((X - ik)(X + ik)\bigr)^{m_{k}} = X^{m0} \prod_{k\in K}(X^{2} + k^{2})^{m_{k}}, n = 2p + m_{0}.$

Construction d'un modèle réel. Posons $J = \bigl(10 -01\bigr)$ et notons $k_{1},...,k_{p}$ la liste des entiers de

$K$, chacun répété $m_{k}$ fois. Soit

$B = diag\bigl(k_{1}J, ..., k_{p}J, 0\{,.\}.\{.,0\}\bigr) \in \mathcal{M}_{n}(\mathbb{R}).$

$m0$

Pour $k /= 0$, $\chi_{kJ} = X^{2} + k^{2}$ a deux racines distinctes $\pm ik$, donc $kJ$ est diagonalisable sur $\mathbb{C}$; les
blocs nuls le sont aussi. Une matrice diagonale par blocs diagonalisables est diagonalisable (réunion
de bases de vecteurs propres), donc $B$ est diagonalisable sur $\mathbb{C}$, et

$\chi_{B} = \prod_{j=1}^{p}(X^{2} + k_{j}^{2}) \cdot X^{m0} = \chi_{M}.$

Deux matrices diagonalisables ayant le même polynôme caractéristique sont semblables à une même
matrice diagonale (celle des valeurs propres répétées selon leurs multiplicités), donc semblables entre
elles : $M$ et $B$ sont semblables dans $\mathcal{M}_{n}(\mathbb{C})$. Elles sont toutes deux réelles, donc, d'après la question 24, il existe $Q \in GL_{n}(\mathbb{R})$ telle que $M = QBQ^{-1}$.
Exponentielle. Comme $J^{2} = -I_{2}$, pour $\theta \in \mathbb{R}$ :

$exp(\theta J) = \sum_{m\geq0} \frac{(-1)^{m}\theta^{2m}}{(2m)!}I_{2} + \sum_{m\geq0} \frac{(-1)^{m}\theta^{2m+1}}{(2m + 1)!}J = cos(\theta)I_{2} + sin(\theta)J = R_{\theta}.$

Donc $exp(xk_{j}J) = R_{xk_{j}}$. L'exponentielle d'une matrice diagonale par blocs étant diagonale par blocs
(les puissances le sont, et on passe à la limite bloc par bloc), il vient enfin, grâce à la question 23 :

$\Psi(x) = exp(xM) = Qexp(xB)Q^{-1} = Qdiag\bigl(R_{xk1},...,R_{xkp},1,...,1\bigr)Q^{-1}.$

$\exists Q \in GL_{n}(\mathbb{R}), p \in \mathbb{N}, k_{1},...,k_{p} \in \mathbb{Z} \backslash \{0\} : \forall x \in \mathbb{R}, \Psi(x) = Qdiag\bigl(R_{xk1},...,R_{xkp},1,...,1\bigr)Q^{-1}.$

$\square$

$Im$
$3i ik_{2} = 3i$

$2i ik_{1} = 2i$

conjugaison $i$

$Re$
$0$ (multiplicité $m_{0}$)
$-i$

$-2i$

$-3i$

**Figure 6** – Questions 26 à 29 : le spectre de $M = \Psi^{\prime}(0)$ est contenu dans $i\mathbb{Z}$ et, $M$ étant réelle,
il est symétrique par rapport à l'axe réel. Chaque paire $\{ik,-ik\}$ produit un bloc de rotation $R_{xk}$,
chaque valeur propre nulle un coefficient $1$.

**Commentaire du correcteur.** Le passage de « $M$ diagonalisable sur $\mathbb{C}$ » à une forme réelle
est le cœur de la question, et c'est là que la question 24 sert : sans elle, on obtiendrait seulement
$Q \in GL_{n}(\mathbb{C})$, ce qui ne convient pas. Trois vérifications sont exigibles : la symétrie du spectre (qui
découle du caractère réel de $\chi_{M}$), la diagonalisabilité de $B$ (deux valeurs propres distinctes par bloc
$k_{j}J$, avec $k_{j} /= 0$), et l'égalité des polynômes caractéristiques — c'est elle, jointe à la diagonalisabilité
des deux matrices, qui donne la similitude; l'égalité des spectres seule ne suffirait pas.

**Question 30**

**Stratégie.** Il s'agit de la réciproque : on part de la formule et on vérifie les deux points d'un
morphisme — les valeurs sont bien dans $GL_{n}(\mathbb{R})$, et $\Psi(x+y) = \Psi(x)\Psi(y)$. Tout repose sur $R_{\theta}R_{\theta}\prime =$
$R_{\theta+\theta}\prime$, à établir par les formules d'addition.
**Rédaction.** Soient $Q \in GL_{n}(\mathbb{R})$, $p \in \mathbb{N}$, $k_{1},...,k_{p} \in \mathbb{Z} \backslash \{0\}$ et $m_{0} = n - 2p \geq 0$. Posons, pour
$x \in \mathbb{R}$,
$B(x) = diag\bigl(R_{xk1},...,R_{xkp},1,...,1\bigr), \Psi(x) = QB(x)Q^{-1}.$

Les valeurs sont dans $GL_{n}(\mathbb{R})$. $B(x)$ est réelle et, le déterminant d'une matrice diagonale par
blocs étant le produit des déterminants des blocs, $detB(x) = \prod_{j=1}^{p} det(R_{xk_{j}}) = 1 /= 0$ (question 2).
Donc $B(x) \in GL_{n}(\mathbb{R})$, puis $\Psi(x) = QB(x)Q^{-1} \in GL_{n}(\mathbb{R})$ comme produit de matrices inversibles
réelles.
Morphisme. Pour $\theta,\theta^{\prime} \in \mathbb{R}$, les formules d'addition donnent

$R_{\theta}R_{\theta^{\prime}} = \bigl(csoins\theta\theta -cosisn\theta\theta\bigr)\bigl(csoins\theta\theta_{\prime}^{\prime} -cosisn\theta\theta_{\prime}^{\prime}\bigr) = \bigl(csoins\left(\theta\theta ++\theta\theta_{\prime}^{\prime}\right) -cosisn(\theta(\theta++\theta\theta_{\prime})^{\prime})\bigr) = R_{\theta+\theta^{\prime}}.$

Le produit de deux matrices diagonales par blocs de même découpage se calcule bloc par bloc, donc,
pour $(x,y) \in \mathbb{R}^{2}$,

$B(x)B(y) = diag\bigl(R_{xk1}R_{yk1},...,R_{xkp}R_{ykp},1,...,1\bigr) = diag\bigl(R_{(x+y)k1},...,R_{(x+y)kp},1,...,1\bigr) = B(x+y).$

Par conséquent

$\Psi(x)\Psi(y) = QB(x)Q^{-1}QB(y)Q^{-1} = QB(x)B(y)Q^{-1} = QB(x + y)Q^{-1} = \Psi(x + y).$

$\Psi$ est un morphisme de groupes de $(\mathbb{R},+)$ dans $(GL_{n}(\mathbb{R}),\times).$

$\square$

**Remarque.** La boucle se referme avec la partie III : $\Psi$ ainsi définie est continue et $2\pi$-périodique
(car $R_{(x+2\pi)k_{j}} = R_{xk_{j}+2\pi k_{j}} = R\bigl(_{xk_{j} ix}\bigr)$ pour $k_{j} \in \mathbb{Z}$). Si $e^{ix} = e^{iy}$, alors $x - y \in 2\pi\mathbb{Z}$ et $\Psi(x)\Psi(y)^{-1} =$
$\Psi(x - y) = I_{n}$ : l'application $\phi e = \Psi(x)$ est donc bien définie sur $\mathbb{U}$, et c'est un morphisme de
groupes continu de $\mathbb{U}$ dans $GL_{n}(\mathbb{R})$. Les questions 29 et 30 décrivent ainsi exactement l'ensemble
des morphismes continus de $\mathbb{U}$ dans $GL_{n}(\mathbb{R})$ : à conjugaison réelle près, ce sont les sommes directes
de rotations planes d'angles entiers et de coefficients $1$.

**Commentaire du correcteur.** Question de vérification, à ne pas bâcler pour autant : un
morphisme demande deux choses, l'appartenance des valeurs au groupe d'arrivée et l'identité multiplicative. La formule $R_{\theta}R_{\theta}\prime = R_{\theta+\theta}\prime$ se justifie par les formules d'addition (ou par l'identification
de $R_{\theta}$ à la multiplication par $e^{i\theta}$ dans $\mathbb{C} \simeq \mathbb{R}^{2}$); l'écrire sans justification serait la seule vraie lacune
possible ici. Le rôle de $\mathbb{Z}$ n'intervient pas dans cette question — n'importe quels réels $k_{j}$ donneraient
un morphisme de $(\mathbb{R},+)$; c'est la $2\pi$-périodicité, donc le passage au quotient sur $\mathbb{U}$, qui impose
$k_{j} \in \mathbb{Z}$.

Fin du problème
