# Copie — Mathématiques 1

Concours Centrale-Supélec, session 2026 — filière MP-MPI
Sur quelques sous-groupes de $GL_{n}(\mathbb{R})$

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul sujet et des programmes officiels de
MPSI et de MP-MPI (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Les blocs «
Commentaire du correcteur » signalent les pièges intrinsèques de chaque question ; ils n'attribuent
aucune statistique ni aucune remarque à un jury.

**Thème et fil directeur.** Le sujet demande, sous trois éclairages indépendants, ce que « être
un sous-groupe raisonnable de $GL_{n}(\mathbb{R})$ » veut dire. La partie A caractérise les sous-groupes finis
du groupe orthogonal par deux conditions apparemment beaucoup plus faibles — être d'exposant
fini, ou n'avoir qu'un nombre fini de traces — après avoir classé complètement, en dimension $2$, les
sous-groupes finis (cycliques et diédraux). La partie B monte d'un cran : tout sous-groupe compact
de $GL_{n}(\mathbb{R})$ est un groupe orthogonal déguisé, c'est-à-dire conjugué à un sous-groupe de $O_{n}(\mathbb{R})$ ; la
démonstration repose sur l'ellipsoïde de volume maximal inscrit dans un compact invariant, dont
l'unicité vient de la stricte log-concavité du déterminant. La partie C quitte la finitude pour la
croissance : on mesure la vitesse à laquelle un groupe engendré par une partie finie se remplit, et
on montre que le groupe de Heisenberg discret, bien qu'en bijection avec $\mathbb{Z}^{3}$, croît comme $p^{4}$ et non
comme $p^{3}$ — la non-commutativité coûte une dimension.

Le fil conducteur des trois parties est le même geste : on remplace une hypothèse qualitative
(fini, compact, à croissance lente) par une forme quadratique bien choisie — trace, produit scalaire
$\langle\cdot,\cdot\rangle_{A}$, longueur de mots — que le groupe respecte.

**Carte stratégique.** Les trois parties sont indépendantes et de coûts très inégaux ; l'ordre de
traitement conseillé n'est pas l'ordre de l'énoncé.
• **A.I et A.II (Q1 à Q8)** — calculatoires, avec les relations sur $R_{\theta}$ et $S_{\theta}$ fournies par l'énoncé. Q1 à
Q5 relèvent du cours sur les groupes monogènes ; Q6 à Q8 demandent de la rigueur (sous-groupes
de $(\mathbb{R},+)$ engendrés par deux réels, groupe diédral) mais aucun outil nouveau. C'est le socle : il
doit être écrit vite et sans faute.
• **A.III (Q9 à Q14)** — enchaînement court et très rentable, à condition d'avoir vu que $A_{i}^{\top}M \in G$
lorsque $A_{i},M \in G \subset O_{n}(\mathbb{R})$ : c'est la clé unique de Q14, et toute la partie s'écroule sans elle.
• **B.I (Q15 à Q21)** — préliminaires euclidiens, chacun court. Q18 fixe l'outil de toute la partie
(diagonalisation de $A^{-1}B$ dans une base $\langle\cdot,\cdot\rangle_{A}$-orthonormée) ; Q19 et Q23 en sont des corollaires.
• **B.II et B.III (Q22 à Q25)** — Q23 est la question technique de la partie ; la réduction simultanée
$P^{\top}AP = I_{n}$, $P^{\top}BP = D$ la rend élémentaire.
• **B.IV (Q26 à Q29)** — le cœur du problème. Q28 est une question d'optimisation : existence
par compacité, unicité par stricte concavité. Q29 tient en cinq lignes une fois Q28 acquise.
• **C (Q30 à Q41)** — autonome, avec beaucoup de questions courtes (Q30, Q33 à Q37) et deux
questions de dénombrement fin (Q38, Q40) qui portent le résultat.
Trois énoncés de ce sujet ne sont pas littéralement exacts : **Q6.a** (il y manque l'hypothèse $2\pi \in$
$\theta\mathbb{Z} + \theta^{\prime}\mathbb{Z}$), **Q38** et **Q39** (les bornes annoncées valent sous une condition de signe). Ces trois points
sont signalés et traités en place, avec contre-exemple explicite ; dans les trois cas la conclusion visée
par le sujet est démontrée.

**Notations.** On note $(E_{k\ell})_{1\leqslant k,\ell\leqslant n}$ la base cano $\mathcal{M}_{n}(\mathbb{R})$, $I_{n}$ l'identité, et $e$ le neutre d'un
$\frac{nique de}{tr(M^{\top}M)}$
groupe abstrait. Pour $M \in \mathcal{M}_{n}(\mathbb{R})$, $\Vert M\Vert = \surd$ désigne la norme euclidienne canonique
de $\mathcal{M}_{n}(\mathbb{R})$ ; toutes les normes de cet espace, de dimension finie, étant équivalentes, les énoncés
topologiques ne dépendent pas de ce choix.
## Partie A — Sous-groupes finis de $O_{n}(\mathbb{R})$

I — Généralités

**Question 1**

**Stratégie.** Deux conclusions indépendantes. Pour la trace, $trG$ est l'image de l'ensemble fini $G$
par une application : elle est finie sans autre argument. Pour l'exposant, la difficulté est que $m$ doit
être le même pour tous les éléments ; on l'obtient en invoquant le théorème du programme selon
lequel l'ordre d'un élément d'un groupe fini divise le cardinal du groupe.

**Rédaction.** Supposons $G$ fini, de cardinal $N = \vert G\vert \in \mathbb{N}^{\ast}$.

Trace. L'ensemble $trG = \{trA ; A \in G\}$ est l'image directe de $G$ par l'application $tr$ ; l'image
d'un ensemble fini est finie, et $\vert trG\vert \leqslant \vert G\vert = N < +\infty$.

Exposant. Soit $x \in G$. Le sous-groupe $\langle x\rangle$ engendré par $x$ est inclus dans $G$, donc fini : $x$ est
dd'iovrisdereleficnair,ddinisaolndsu $d_{x}$ gr $=$ ou $\vert$ p $\langle x$ e, $\rangle\vert$ d.oDnc'a $d$ prè $\vert$ s $N$ le. tÉhcéroirvèamnte $N$ du $=$ co $d$ ur $q$ s,alv'oercd $q$ re $\in$ d $\mathbb{N}$' $u_{\ast}$ n, iéllévmieenntt d'un groupe fini
$x x$
$x^{N} = \Bigl(x^{dx}\Bigr)^{q} = I_{n}.$

Ceci vaut pour tout $x \in G$ : avec $m = N \in \mathbb{N}^{\ast}$, on a $\forall x \in G, x^{m} = I_{n}$, donc $G$ est d'exposant fini. $\square$

**Commentaire du correcteur.** Le seul vrai piège est la quantification : « tout élément est d'ordre
fini » ne donne pas « $G$ est d'exposant fini » (l'exposant demande un $m$ uniforme). Deux rédactions
sont acceptables : celle ci-dessus, ou bien $m = ppcm$ des ordres des éléments de $G$, licite parce que
$G$ est fini. On prendra garde à ne pas écrire $trG$ pour la trace d'une matrice : ici c'est un ensemble
de réels.

**Question 2**

**Stratégie.** Il faut un sous-groupe infini dont tous les éléments aient la même trace, ou presque :
les matrices de transvection $I_{n} + tE_{1,2}$ conviennent, car $E_{1,2}^{2} = 0$ rend la multiplication additive en
$t$ et la trace vaut $n$ pour tout $t$. On utilise $n \geqslant 2$, qui garantit que $E_{1,2}$ existe.

**Rédaction.** Pour $t \in \mathbb{R}$, posons $M_{t} = I_{n} + tE_{1,2}$, et $G = \{M_{t} ; t \in \mathbb{R}\}$. Comme $E_{1,2}E_{1,2} =$
$\delta_{2,1}E_{1,2} = 0$, on a pour tous $t,s \in \mathbb{R}$

$M_{t}M_{s} = I_{n} + (t + s)E_{1,2} + tsE_{1,2}^{2} = M_{t+s}.$

Ainsi $M_{0} = I_{n} \in G$, $G$ est stable par produit, et $M_{t}M_{-t} = M_{0} = I_{n}$ montre que $M_{t}$ est inversible
d'inverse $M_{-t} \in G$. Donc $G$ est un sous-groupe de $GL_{n}(\mathbb{R})$. L'application $t \mapsto M_{t}$ est injective (les
coefficients d'indice $(1,2)$ diffèrent), donc $G$ est infini. Enfin $M_{t}$ est triangulaire à diagonale unité,
donc $trM_{t} = n$ et

$G = \{I_{n} + tE_{1,2} ; t \in \mathbb{R}\}$ est infini et $trG = \{n\}$ est fini.

$\square$

**Commentaire du correcteur.** Trois vérifications sont attendues et souvent oubliées : que $G$ est
bien un sous-groupe (stabilité et inverses), qu'il est infini, et que sa trace est finie. L'exemple $SO_{2}(\mathbb{R})$
ne convient pas : sa trace est $[-2,2]$. Un contre-emploi fréquent consiste à proposer les matrices
diagonales $diag(t,1,...,1)$, dont la trace $n - 1 + t$ décrit $\mathbb{R}$.

**Question 3**

**Stratégie.** Un groupe d'exposant $2$ suffit ; il faut le prendre infini, donc non matriciel de taille
fixée. Les fonctions de $\mathbb{N}$ dans $\mathbb{Z}/2\mathbb{Z}$, munies de l'addition ponctuelle, forment un tel groupe.

**Rédaction.** Soit $G = \mathcal{F}(\mathbb{N},\mathbb{Z}/2\mathbb{Z})$ l'ensemble des applications de $\mathbb{N}$ dans $\mathbb{Z}/2\mathbb{Z}$, muni de l'addition
ponctuelle $(f +g)(k) = f(k)+g(k)$. C'est un groupe commutatif : l'associativité et la commutativité
se lisent point par point, le neutre est la fonction nulle et $f$ est son propre opposé. Pour $k \in \mathbb{N}$,
notons $\delta_{k}$ la fonction valant $\bar{1}$ en $k$ et $\bar{0}$ ailleurs ; les $\delta_{k}$ sont deux à deux distinctes, donc $G$ est infini.
Enfin, pour tout $f \in G$ et tout $k \in \mathbb{N}$, $(f + f)(k) = 2f(k) = \bar{0}$ dans $\mathbb{Z}/2\mathbb{Z}$, donc $f + f = 0$ : avec
$m = 2$, tout élément vérifie $x^{m} = e$ (en notation multiplicative). Donc

$G = \mathcal{F}(\mathbb{N},\mathbb{Z}/2\mathbb{Z})$ est infini et d'exposant $2.$

$\square$

**Commentaire du correcteur.** L'exemple $(\mathbb{Z},+)$ ne convient évidemment pas (aucun $m$ ne vérifie
$mx = 0$ pour $x = 1$) ; $\mathbb{Z}/2\mathbb{Z}$ seul non plus, car il est fini. La faute à éviter est de proposer un groupe
où chaque élément est d'ordre fini sans que l'exposant le soit, comme $\mathbb{Q}/\mathbb{Z}$ : on y trouve des éléments
d'ordre $m$ arbitrairement grand. L'ensemble des parties finies de $\mathbb{N}$ muni de la différence symétrique
est une variante correcte du même exemple.

**II — Cas particulier : les sous-groupes finis de** $O_{2}(\mathbb{R})$

**Question 4**

**Stratégie.** La première colonne d'une matrice orthogonale est un vecteur unitaire du plan : on la
paramètre par un unique $\theta \in [0,2\pi[$. La seconde colonne est alors contrainte à l'orthogonal de la
première, et le signe est fixé par le déterminant.

**Rédaction.** Existence. Écrivons $A = \bigl(ab dc\bigr) \in SO_{2}(\mathbb{R})$. La relation $A^{\top}A = I_{2}$ signifie que les

lcv'oeeclxotinestunerens $C$ ce $C^{1}$ des' $=$ utnu $\bigl(n^{a}u^{b}\bigr)$ intaieqitrue $C$ e $e^{2}\theta$ t $=\in$ or $\bigl($ t $[0h^{c d},\bigr)$ o $2$ gf $\pi$ oo $[$ nrmatelelànqt $C$ uuen; $a$ eo $=$ fra $($ m $cCo$ il $s$ l$)$ e $\theta_{\perp}$ oe $=$ rtth $b\mathbb{R}$ o $=\bigl(n_{-}$ o $s_{b}$ r $\bigr)i$ m $n$ eé $\theta$ te $\bigl($ (d $p_{-}$ e $a_{b}\bigr)$ r $\mathbb{R}$ ae $m^{2}$ s.tétuDrnaeigt $a$ e $a^{2}$ idr $+$ eu, $b$ c $d^{2}$ eorn $=$ ccle $1C$ uonn $=$ itdé $\lambda$)é. $\bigl(d_{-}$ u $L_{b}$ i $\bigr)$ et

$2 1 1 a a 2 a$
avec $\lambda \in \{-1,1\}$. Enfin
$1 = detA = ad - bc = \lambda(a^{2} + b^{2}) = \lambda,$

donc $\lambda = 1$ et $A = R_{\theta}$.
Unicité. Si $R_{\theta} = R_{\theta}\prime$ avec $\theta,\theta^{\prime} \in [0,2\pi[$, alors $cos\theta = cos\theta^{\prime}$ et $sin\theta = sin\theta^{\prime}$, donc $\theta - \theta^{\prime} \in 2\pi\mathbb{Z}$ ;
comme $\vert\theta - \theta^{\prime}\vert < 2\pi$, il vient $\theta = \theta^{\prime}$. $\square$

**Commentaire du correcteur.** C'est du cours (le programme MP mentionne explicitement la
surjectivité et le noyau du morphisme $t \mapsto R_{t}$ de $\mathbb{R}$ dans $SO_{2}(\mathbb{R})$), mais l'énoncé dit « montrer »
: il faut donc les deux temps. La faute classique est d'oublier l'unicité, ou de la « prouver » sans
utiliser l'intervalle $[0,2\pi[$, qui est exactement ce qui la rend vraie.

**Question 5**

**Stratégie.** Tout repose sur le morphisme $\theta \mapsto R_{\theta}$ : les puissances de $R_{\theta}$ sont les $R_{k\theta}$, et $R_{\varphi} = I_{2}$
équivaut à $\varphi \in 2\pi\mathbb{Z}$. La finitude se ramène donc à une condition arithmétique sur $\theta/\pi$, et la question
e) exploite que la trace $2cos\varphi$ ne perd que le signe de l'angle : elle est « deux pour un ».

**Rédaction.** a) La relation $R_{\theta}R_{\varphi} = R_{\theta+\varphi}$ donne, par récurrence immédiate, $R_{\theta}^{k} = R_{k\theta}$ pour
$k \in \mathbb{N}$ ; comme $R_{\theta}R_{-\theta} = R_{0} = I_{2}$, on a $R_{\theta}^{-1} = R_{-\theta}$, d'où $R_{\theta}^{k} = R_{k\theta}$ pour tout $k \in \mathbb{Z}$. Posons
$H = \{R_{k\theta} ; k \in \mathbb{Z}\}$. Alors $I_{2} = R_{0} \in H$, $R_{k\theta}R_{\ell\theta} = R_{(k+\ell)\theta} \in H$ et $(R_{k\theta})^{-1} = R_{-k\theta} \in H$ : $H$ est
un sous-groupe de $GL_{2}(\mathbb{R})$ contenant $R_{\theta}$, donc $G = \langle R_{\theta}\rangle \subset H$. Réciproquement tout $R_{k\theta} = R_{\theta}^{k}$
appartient à $G$, donc $H \subset G$. Ainsi $G = H$.
b) Soit $\theta = \frac{2\pi}{m}$, $m \in \mathbb{N}^{\ast}$. Pour $k,\ell \in \mathbb{Z}$,

$R_{k\theta} = R_{\ell\theta} \Leftarrow\Rightarrow \frac{2\pi(k-\ell)}{m} \in 2\pi\mathbb{Z} \Leftarrow\Rightarrow m \vert k - \ell.$

L'applicati $o_{\frac{n \mathbb{Z}/m\mathbb{Z}}{\vert G\vert = m}}\rightarrow G$, $\bar{k} \mapsto R_{k\theta}$, est donc bien définie, injective, et surjective d'après a). Par

conséquent .

c) Supposons $\frac{\theta}{\pi} = \frac{a}{b} \in \mathbb{Q}$ avec $a \in \mathbb{Z}$, $b \in \mathbb{N}^{\ast}$. Alors $2b\theta = 2a\pi \in 2\pi\mathbb{Z}$, donc $R_{\theta}^{2b} = I_{2}$ et, pour
tout $k \in \mathbb{Z}$, la division euclidienne $k = 2bq + r$ donne $R_{k\theta} = R_{r\theta}$ avec $0 \leqslant r < 2b$ : $G$ a au plus $2b$
éléments, il est fini.
Réciproquement, si $G$ est fini, l'application $k \mapsto R_{k\theta}$ de $\mathbb{Z}$ dans $G$ n'est pas injective : il existe
$k < \ell$ avec $R_{k\theta} = R_{\ell\theta}$, don dire $(\ell-k)\theta = 2s\pi$ pour un $s \in \mathbb{Z}$, avec $\ell-k \in \mathbb{N}^{\ast}$.
$\frac{c R_{(\ell-k)\theta} = I_{2}, c'est-à-}{G fini \Leftarrow\Rightarrow \theta/\pi \in \mathbb{Q}}$
D'où $\frac{\theta}{\pi} = \frac{2s}{\ell-k} \in \mathbb{Q}$. Ainsi .

d) Supposons $G$ d'exposant fini : il existe $m \in \mathbb{N}^{\ast}$ tel que $x^{m} = I_{2}$ pour tout $x \in G$. En
particulier $R_{\theta}^{m} = R_{m\theta} = I_{2}$, donc $m\theta \in 2\pi\mathbb{Z}$, soit $m\theta = 2s\pi$ et $\frac{\theta}{\pi} = \frac{2s}{m} \in \mathbb{Q}$. D'après c), $G$ est fini.

e) Supposons $trG$ fini. Tout élément de $G$ s'écrit de manière unique $R_{\varphi}$ avec $\varphi \in [0,2\pi[$
(question 4, puisque $G \subset SO_{2}(\mathbb{R})$), et $trR_{\varphi} = 2cos\varphi$. Fixons $t \in trG$ et considérons la fibre
$F_{t} = \{A \in G ; trA = t\}$. Si $R_{\varphi} \in F_{t}$ avec $\varphi \in [0,2\pi[$, alors $cos\varphi = t/2$ ; or l'équation $cos\varphi = t/2$
pCoosmsèmdee a $G$ uepsltulsadreéuuxnisoonludtiisojnosindteandses $[0F,2\pi$ p $[$ o(uàr s $t$ a $\in$ vo $t$ i $r$ r $G\varphi,_{0}$ et $2\pi - \varphi_{0}$ lorsque $\vert t\vert \leqslant 2$). Donc $\vert F_{t}\vert \leqslant 2$.

$\vert G\vert = \sum_{t\in trG}^{t}\vert F_{t}\vert \leqslant 2\vert trG\vert < +\infty,$

et $G$ est fini. $\square$

**C** lqeus **o** e **m** $m$ sti **m** oron **e** t **n** a4 **t** t.i **a** oE **i** n **r** ns **e** c $R$ **d**)$,_{2}u_{k}$ i $l_{\pi}c_{/}$ f $o_{m}$ au **r**, **r** t $0$ **e** b **c** $\leqslant$ i **t** e **e** n $k$ **u** d $<$ **r** e**.** u $m$ xE,inmsopbnl)ti,cdal'itesirtoirnnesuctr;esclala:rsécsc'ieqipsutreoeeqxsuatecdtue'atmiffileisrnemt lecerep $\vert$ q $G$ ruin $\vert$ ec $=$ fipo $m$ uerdnseiatsnlts'iurponriiorcusitvséeorduesqullaae

forme « une application injective de $\mathbb{Z}$ dans un ensemble fini n'existe pas ». En e), le raisonnement
par fibres est plus sûr que tout argument de densité : $cos$ n'est pas injective sur $[0,2\pi[$, mais elle est
« deux pour un », et cette majoration suffit.

**Question 6**

**Stratégie.** Les rotations commutent, donc $G$ est exactement l'ensemble des $R_{\varphi}$ pour $\varphi$ décrivant
le sous-groupe $\Lambda = \theta\mathbb{Z} + \theta^{\prime}\mathbb{Z}$ de $(\mathbb{R},+)$. Passer de $\Lambda$ à $G$ revient à réduire les angles modulo $2\pi$ : le
compte annoncé n'est correct que si $2\pi$ appartient lui-même à $\Lambda$, ce qui est le cas dans b) et c). En
b) et c), $\Lambda$ se calcule par Bézout.

**Rédaction.** a) Posons $\Lambda = \theta\mathbb{Z}+\theta^{\prime}\mathbb{Z}$, sous-groupe de $(\mathbb{R},+)$. Le groupe $SO_{2}(\mathbb{R})$ étant commutatif,
$R_{\theta}$ et $R_{\theta}\prime$ commutent, et l'ensemble $\{R_{a\theta+b\theta}\prime ; (a,b) \in \mathbb{Z}^{2}\}$ est un sous-groupe (il contient $I_{2} = R_{0}$,
il est stable par produit et par passage à l'inverse d'après $R_{\varphi}R_{\psi} = R_{\varphi+\psi}$) contenant $R_{\theta}$ et $R_{\theta}\prime$ ;
comme tout sous-groupe contenant $R_{\theta}$ et $R_{\theta}\prime$ contient tous les $R_{\theta}^{a}R_{\theta}^{b}\prime = R_{a\theta+b\theta}\prime$, on obtient

$G = \{R_{\varphi} ; \varphi \in \Lambda\}.$

Notons $\Lambda^{\prime} = \Lambda + 2\pi\mathbb{Z}$, encore un sous-groupe de $(\mathbb{R},+)$ ; comme $R_{\varphi+2k\pi} = R_{\varphi}$, on a aussi $G =$
$\{R_{\varphi} ; \varphi \in \Lambda^{\prime}\}$. L'application

$u : \Lambda^{\prime} \cap [0,2\pi[ -\rightarrow G, \varphi \mapstochar-\rightarrow R_{\varphi}$

est injective d'après l'unicité de la question 4, et surjective : si $\varphi \in \Lambda^{\prime}$, le réel $r = \varphi - 2\pi\lfloor\varphi/2\pi\rfloor$
appartient à $[0,2\pi[$, il appartient à $\Lambda^{\prime}$ (car $2\pi\mathbb{Z} \subset \Lambda^{\prime}$) et $R_{r} = R_{\varphi}$. Donc

$\vert G\vert = \vert(\theta\mathbb{Z} + \theta^{\prime}\mathbb{Z} + 2\pi\mathbb{Z}) \cap [0,2\pi[ \vert$

e $[0$ t$,$, $2$ l $\pi$ or $[\vert$ s.que $2\pi \in \theta\mathbb{Z} + \theta^{\prime}\mathbb{Z}$, on a $\Lambda^{\prime} = \Lambda$ et l'on retrouve la formule de l'énoncé $\vert G\vert = \vert(\theta\mathbb{Z} + \theta^{\prime}\mathbb{Z}) \cap$

**Remarque.** L'hypothèse $2\pi \in \Lambda$ ne peut pas être omise. Prenons $\theta = 3\pi$ et $\theta^{\prime} = 0$ : alors $\Lambda = 3\pi\mathbb{Z}$,
donc $\Lambda \cap [0,2\pi[= \{0\}$ est de cardinal $1$, tandis que $G = \langle R_{3\pi}\rangle = \{I_{2},R_{\pi}\}$ est de cardinal $2$ (car
c $\Lambda R$ i$-^{3}\cap d^{\pi}$ e $[=$ s $0$ s$,$ o $R2$ u $\pi^{\pi}$ s $[$;ertelas $R$ tf $e^{2 \pi}$ ori $=$ nmjue $R$ cl $e^{2}t^{\pi}$ ivde $=$ e.l $I$'D $é^{2}$ n)a.onnsLc'léiensyégqeausletistdétioo $\vert$ n $G$ ncs $\vert$ l $\geqslant$ bég) $\vert$ ie $\Lambda$ titm $\cap$ ce) $[$., $0,22\pi\pi$ a $[\vert$ p, peallret,ieenstt tboiuenjouàr $\Lambda$ s ,vrcaoime m: e $u$ ornestlerevinétreifiàe

b) Soient $p,q \in \mathbb{Z}^{\ast}$ premiers entre eux. Comme $R_{\pi/(-p)} = R_{\pi/p}^{-1}$ engendre le même sous-groupe
que $R_{\pi/p}$, on peut supposer $p,q \in \mathbb{N}^{\ast}$. Alors

$\Lambda = \frac{\pi}{p}\mathbb{Z} + \frac{\pi}{q}\mathbb{Z} = \frac{\pi}{pq}\bigl(q\mathbb{Z} + p\mathbb{Z}\bigr) = \frac{\pi}{pq} (p \wedge q)\mathbb{Z} = \frac{\pi}{pq}\mathbb{Z},$

où l'on a utilisé la relation de Bézout $p\mathbb{Z} + q\mathbb{Z} = (p \wedge q)\mathbb{Z} = \mathbb{Z}$. En particulier $2\pi = 2pq \cdot \frac{\pi}{pq} \in \Lambda$, et
a) s'applique : $\Bigl\{ \Bigr\}$
$\vert G\vert = \vert \frac{k\pi}{pq} ; k \in \mathbb{Z} \cap [0,2\pi[\vert = \vert\{k \in \mathbb{Z} ; 0 \leqslant k < 2pq\}\vert,$

soit $\vert\langle R_{\pi/p},R_{\pi/q}\rangle\vert = 2pq$ .

c) Dans le cas général, posons $g = p \wedge q$ (avec toujours $p,q \in \mathbb{N}^{\ast}$, quitte à changer $p$ en $-p$ ou $q$
eDn'o$-$ ù $q$). Le même calcul donne $\Lambda = \frac{\pi}{pq}(p \wedge q)\mathbb{Z} = \frac{\pi g}{pq}\mathbb{Z}$, et $2\pi = \frac{2pq}{g} \cdot \frac{\pi g}{pq} \in \Lambda$ car $g \vert p$ donc $\frac{pq}{g} \in \mathbb{Z}$.

$\vert\langle R_{\pi/p},R_{\pi/q}\rangle\vert = \frac{2pq}{p \wedge q} = 2(p \vee q)$

( $p \vee q$ désignant le ppcm), ce qui redonne $2pq$ lorsque $p \wedge q = 1$. $\square$

$y$
$R_{\pi/2}$
$R_{\pi/3}$

$R_{\pi/6}$

$x$

Figure 1: Question 6.b avec $p = 2$, $q = 3$ : les angles du groupe $\langle R_{\pi/2},R_{\pi/3}\rangle$ sont les multiples de
$\pi/6 = \pi/(pq)$, soit $2pq = 12$ rotations. La relation de Bézout $2\mathbb{Z}+3\mathbb{Z} = \mathbb{Z}$ se lit ici géométriquement
: $\pi/2 - \pi/3 = \pi/6$.

**Commentaire du correcteur.** La question a) est celle où l'on peut perdre le plus de temps : il
faut voir que la commutativité de $SO_{2}(\mathbb{R})$ transforme le sous-groupe engendré en un simple ensemble
de produits $R_{\theta}^{a}R_{\theta}^{b}\prime$, sans mots alternés. Le point délicat, qui n'est pas dans l'énoncé, est le passage
au quotient modulo $2\pi$ : sans $2\pi \in \Lambda$, un angle de $\Lambda$ peut n'avoir aucun représentant dans $\Lambda\cap[0,2\pi[$.
En b) et c), l'erreur la plus fréquente est d'écrire $\frac{\pi}{p}\mathbb{Z} + \frac{\pi}{q}\mathbb{Z} = \frac{\pi}{p\vee q}\mathbb{Z}$ « par symétrie » : c'est faux,
puisque la somme de deux sous-groupes de $(\mathbb{R},+)$ est engendrée par le pgcd des générateurs, ici
$\frac{\pi(p\wedge q)}{pq} = \frac{\pi}{p\vee q}$ — la formule finale $2(p \vee q)$ est bien cohérente avec ce calcul, mais elle se démontre,
elle ne se devine pas.

**Question 7**

**Stratégie.** C'est la transposition, au cercle, de la démonstration classique « tout sous-groupe de
$(\mathbb{Z},+)$ est de la forme $a\mathbb{Z}$ » : on prend le plus petit angle strictement positif réalisé dans $G$ et on
effectue une division euclidienne.

**Rédaction.** Soit $G$ un sous-groupe fini de $SO_{2}(\mathbb{R})$. D'après la question 4, il existe une partie
$\Theta \subset [0,2\pi[$ telle que $G = \{R_{\vartheta} ; \vartheta \in \Theta\}$, l'écriture étant unique ; $\Theta$ est fini et contient $0$ (car
$I_{2} \in G$).
Si $\Theta = \{0\}$, alors $G = \{I_{2}\} = \langle I_{2}\rangle$ est monogène.
Sinon, $\Theta\cap]0,2\pi[$ est une partie finie non vide de $\mathbb{R}$ : elle admet un plus petit élément $\alpha$. Montrons
$G = \langle R_{\alpha}\rangle$. L'inclusion $\langle R_{\alpha}\rangle \subset G$ est claire. Réciproquement, soit $\vartheta \in \Theta$ ; posons $k = \lfloor\vartheta/\alpha\rfloor \in \mathbb{N}$ et
$r = \vartheta - k\alpha$, de sorte que $0 \leqslant r < \alpha$. Alors

$R_{r} = R_{\vartheta}R_{\alpha}^{-k} \in G,$

et $r \in [0,\alpha[\subset [0,2\pi[$, donc $r \in \Theta$. Si l'on avait $r > 0$, la minimalité de $\alpha$ serait contredite ; donc
$r = 0$ et $R_{\vartheta} = R_{\alpha}^{k} \in \langle R_{\alpha}\rangle$. Ainsi

$G = \langle R_{\alpha}\rangle$ est monogène (donc cyclique, car fini).

$\square$

**Commentaire du correcteur.** Deux précautions. D'abord justifier l'existence du minimum : elle
vient de la finitude de $\Theta$, et c'est bien là que sert l'hypothèse. Sur un sous-groupe infini, la borne

inférieure des angles strictement positifs peut valoir $0$ sans être atteinte : la division euclidienne ne
fournit alors plus de générateur, et la démonstration s'arrête. Ensuite traiter à part le cas $G = \{I_{2}\}$,
où il n'existe aucun angle strictement positif.

**Question 8**

**Stratégie.** On suit l'indication : on décrit $\mathcal{D}_{m}$ comme réunion de la partie « rotations » $\mathcal{C} =$
$\langle R_{2\pi/m}\rangle$ et de son translaté $\mathcal{C}S_{\pi/2}$, en n'utilisant que les quatre relations données. Le déterminant
sépare les deux morceaux. Pour b), on ramène $G$ à ce modèle par une **conjugaison** par une rotation
bien choisie : elle envoie $S_{\pi/2}$ sur la symétrie de $G$ et fixe globalement les rotations.

**Rédaction. a)** Posons $\rho = R_{2\pi/m}$, $\sigma = S_{\pi/2}$, $\mathcal{C} = \langle\rho\rangle = \{R_{2k\pi/m} ; 0 \leqslant k \leqslant m - 1\}$, de cardinal $m$
d'après la question 5.b, et $\mathcal{D} = \mathcal{C} \cup\mathcal{C}\sigma$. Les relations de l'énoncé donnent $R_{2k\pi/m}S_{\pi/2} = S_{\pi/2+2k\pi/m}$,
donc $\mathcal{C}\sigma = \{S_{\pi/2+2k\pi/m} ; 0 \leqslant k \leqslant m - 1\}$.

$\mathcal{D}$ **est un sous-groupe.** Il contient $I_{2} = R_{0}$. Pour la stabilité, on utilise les quatre relations :
$R_{\varphi}R_{\psi} = R_{\varphi+\psi}$ reste dans $\mathcal{C}$ si $\varphi,\psi \in \frac{2\pi}{m}\mathbb{Z}$ ; $R_{\varphi}S_{\psi} = S_{\varphi+\psi}$ et $S_{\psi}R_{\varphi} = S_{\psi-\varphi}$ restent dans $\mathcal{C}\sigma$ (les
angles restent dans $\frac{\pi}{2} + \frac{2\pi}{m}\mathbb{Z}$) ; enfin $S_{\varphi}S_{\psi} = R_{\varphi-\psi}$ avec $\varphi,\psi \in \frac{\pi}{2} + \frac{2\pi}{m}\mathbb{Z}$ donne $\varphi - \psi \in \frac{2\pi}{m}\mathbb{Z}$, donc
un élément de $\mathcal{C}$. Pour les inverses : $R_{\varphi}^{-1} = R_{-\varphi}$ et $S_{\varphi}S_{\varphi} = R_{0} = I_{2}$, donc $S_{\varphi}^{-1} = S_{\varphi}$. Comme $\mathcal{D}$
contient $\rho$ et $\sigma$ et que tout sous-groupe les contenant contient $\mathcal{C}$ puis $\mathcal{C}\sigma$, on a $\mathcal{D}_{m} = \mathcal{D}$.
**Cardinal.** On a $detR_{\varphi} = cos^{2} \varphi + sin^{2} \varphi = 1$ et $detS_{\varphi} = -cos^{2} \varphi - sin^{2} \varphi = -1$. Donc
$\mathcal{D}_{m}\cap SO_{2}(\mathbb{R}) = \mathcal{C} = \langle R_{2\pi/m}\rangle$ et $\mathcal{D}_{m}\backslash SO_{2}(\mathbb{R}) = \mathcal{C}\sigma$ : les deux morceaux sont disjoints. L'application
$A \mapsto A\sigma$ est une bijection de $\mathcal{C}$ sur $\mathcal{C}\sigma$, de réciproque $B \mapsto B\sigma$ (car $\sigma^{2} = I_{2}$). Ainsi

$\vert\mathcal{D}_{m}\vert = 2\vert\mathcal{C}\vert = 2m.$

**b)** Soit $G$ un sous-groupe fini de $O_{2}(\mathbb{R})$ non inclus dans $SO_{2}(\mathbb{R})$. Posons $H = G \cap SO_{2}(\mathbb{R})$ :
c'est un sous-groupe fini de $SO_{2}(\mathbb{R})$ (intersection de deux sous-groupes), donc, d'après la question
s7o,i $H$ t $m=$, d $\langle R$ o $n_{\alpha}$ c $\rangle R$; $n_{m}$ ot $=$ on $R$ s $m == \vert IH\vert$ et $\in\alpha\mathbb{N}\in^{\ast}$. $\frac{2\pi}{m}$ L' $\mathbb{Z}$ o.rdPraerdseui $R$ t $e_{\alpha}H$ est $\subset$ le $\langle R$ cardin $\rangle$ a,ledtucosmoums-egrcoeuspdeeuqxu'gilroeunpgeensdornet,

$\alpha m\alpha 2 2\pi/m$
le même cardinal $m$ (question 5.b), $H = \langle R_{2\pi/m}\rangle = \mathcal{C}$.
Choisissons $\tau \in G \backslash SO_{2}(\mathbb{R})$. Comme $\tau \in O_{2}(\mathbb{R})$, $det\tau = \pm1$, donc $det\tau = -1$. Le même
raisonnement qu'à la question 4 (première colonne unitaire $(cos\beta,sin\beta)$, seconde colonne unitaire
orthogonale, signe fixé par $det = -1$) montre qu'il existe $\beta \in \mathbb{R}$ tel que $\tau = S_{\beta}$ ; en particulier
$\tau^{2} = S_{\beta}S_{\beta} = R_{0} = I_{2}$.

Si $g$ **D** $\in$ **éc** $G$ **om** v **p** é **o** ri **s** fi **it** e **io** $d$ **n** $et$ **d** $g$ **e** $=G$**.**$-$ L $1$',aaplpolrisca $d$ t $e$ i $t$ o $($ n $g\tau d)et=: 1G$, d $\rightarrow$ on $\{$ c$-g1\tau,1\in\}H$ estetun $g$ m $=$ o $($ r $g$ p $\tau$ h$)$ i $\tau$ sm $\in$ e $H$ de $\tau$.grAoiunpseis $G$ de $=$ n $H$ oy $\sqcup$ au $HH\tau$..

**Conjugaison.** Posons $\gamma = \frac{\beta-\pi/2}{2}$ et $P = R_{\gamma}$. Les relations données fournissent

$P \sigma P^{-1} = R_{\gamma}S_{\pi/2}R_{-\gamma} = S_{\gamma+\pi/2}R_{-\gamma} = S_{\gamma+\pi/2+\gamma} = S_{2\gamma+\pi/2} = S_{\beta} = \tau.$

Par ailleurs $SO_{2}(\mathbb{R})$ est commutatif, donc $P \mathcal{C} P^{-1} = \mathcal{C} = H$. L'application $\Phi : M \mapsto PMP^{-1}$ est
un morphisme de groupes injectif de $GL_{2}(\mathbb{R})$ dans lui-même, et

$\Phi(\mathcal{D}_{m}) = \Phi(\mathcal{C}) \cup \Phi(\mathcal{C})\Phi(\sigma) = H \cup H\tau = G.$

Donc $\Phi$ induit un isomorphisme de $\mathcal{D}_{m}$ sur $G$ :

$G$ est isomorphe (et même conjugué dans $O_{2}(\mathbb{R}))$ à $\mathcal{D}_{m},$ avec $m = \vert G \cap SO_{2}(\mathbb{R})\vert = \frac{\vert G\vert}{2}.$

$\square$

$\rho$
axes des $S_{\varphi}$

Figure 2: Le groupe diédral $\mathcal{D}_{6}$ comme groupe des isométries d'un hexagone régulier : $m = 6$
rotations d'angles $2k\pi/6$ et $m = 6$ symétries axiales (traits discontinus : axes par deux sommets
opposés ; pointillés : axes par les milieux de deux côtés opposés), soit $\vert\mathcal{D}_{6}\vert = 12$.

**Commentaire du correcteur.** En a), la tentation est de « voir » que $\mathcal{D}_{m}$ a $2m$ éléments ; l'énoncé
demande une preuve, et celle-ci passe par trois points : $\mathcal{C}\cup\mathcal{C}\sigma$ est un sous-groupe (les quatre relations
suffisent, il ne faut pas recalculer les produits matriciels), $det$ sépare les deux moitiés, et $A \mapsto A\sigma$
est une bijection entre elles. En b), l'erreur de fond serait de conclure « $G$ contient $m$ rotations et
$m$ symétries, donc $G \simeq \mathcal{D}_{m}$ » : un isomorphisme doit être exhibé, et la conjugaison par la rotation
d'angle $\frac{\beta-\pi/2}{2}$ est le choix naturel — c'est la « demi-différence » des angles des deux symétries,
exactement comme la composée de deux réflexions est la rotation du double de l'angle entre leurs
axes.

**III — Une caractérisation des sous-groupes finis de** $O_{n}(\mathbb{R})$

**Question 9**

**Stratégie.** Il s'agit d'un rappel de cours (réduction des isométries en base orthonormée) ; on
l'énonce sous ses deux formes, géométrique et matricielle, car c'est la forme matricielle qui servira à
la question 10.

**Rédaction.** Théorème de réduction des isométries. Soit $E$ un espace euclidien de dimension $n$ et
$u$ une isométrie vectorielle de $E$. Il existe une base orthonormée de $E$ dans laquelle la matrice de $u$
est diagonale par blocs, de la forme

$\left(I_{p} \right)$
$\left(\left( -I^{q} R\theta1$ .. $\right)\right), R_{\theta_{i}} = \bigl(csoins\theta\theta_{i}^{i} -cosisn\theta\theta_{i}^{i}\bigr), \theta_{i} \in]0,\pi[,$

.
$R_{\theta r}$

avec $p + q + 2r = n$ ; les entiers $p = dimker(u - id)$ et $q = dimker(u + id)$ et les angles $\theta_{i}$ (à l'ordre
près) sont déterminés par $u$.
Traduction matricielle. Pour toute $M \in O_{n}(\mathbb{R})$, il existe $P \in O_{n}(\mathbb{R})$ telle que $P^{\top}MP = P^{-1}MP$
soit de la forme ci-dessus. En particulier

$trM = p - q + 2\sum_{i=1}^{r}cos\theta_{i}.$

**Commentaire du correcteur.** Un rappel doit être complet : la base est orthonormée, les blocs
$2\times2$ sont des blocs de rotation, et la somme des tailles vaut $n$. Le piège serait d'énoncer le théorème

spectral (valable pour les matrices symétriques) à la place : une matrice orthogonale n'est en général
pas diagonalisable sur $\mathbb{R}$ — $R_{\pi/2}$ ne l'est pas.

**Question 10**

**Stratégie.** La trace d'une matrice orthogonale ne dépend que des entiers $p,q,r$ et des angles $\theta_{i}$
de sa forme réduite. L'hypothèse $M^{m} = I_{n}$ contraint chaque $\theta_{i}$ à vivre dans l'ensemble fini $\frac{2\pi}{m}\mathbb{Z}$
modulo $2\pi$ ; il ne reste qu'un nombre fini de traces possibles.

**Rédaction.** Soit $m \in \mathbb{N}^{\ast}$ tel que $M^{m} = I_{n}$ pour tout $M \in G$. Fixons $M \in G$ et reprenons les
notations de la question 9 : $P \in O_{n}(\mathbb{R})$ et $D = P^{\top}MP = diag(I_{p},-I_{q},R_{\theta1},...,R_{\theta r})$. Alors

$D^{m} = (P^{\top}MP)^{m} = P^{\top}M^{m}P = P^{\top}P = I_{n},$

et le calcul par blocs donne $R_{\theta_{i}}^{m} = R_{m\theta_{i}} = I_{2}$ pour tout $i$, donc $m\theta_{i} \in 2\pi\mathbb{Z}$, c'est-à-dire

$\theta_{i} \in \Bigl\{\frac{2k\pi}{m} ; k \in \mathbb{Z}\Bigr\} =\Rightarrow cos\theta_{i} \in C_{m} := \Bigl\{cos \frac{2k\pi}{m} ; 0 \leqslant k \leqslant m - 1\Bigr\},$

ensemble de cardinal au plus $m$. Comme $trM = p - q + 2\sum_{i=1}^{r} cos\theta_{i}$ avec $p + q + 2r = n$, la trace
de $M$ appartient à

$T = \Bigl\{p - q + 2\sum_{i=1}^{r}c_{i} ; (p,q,r) \in \mathbb{N}^{3}, p + q + 2r = n, (c_{1},...,c_{r}) \in C_{m}^{r}\Bigr\}.$

Lleennoommbbrreeddee ftarmipilleltess $\left(pc,)q,$ e $r$ s$)$ ttmelasjqourée p $p$ a $+$ r $qm+_{r} 2\leqslant r =m_{n}n$ :es $T$ t fiensit (fimnai,jodreé cpaarrd $($ in $n$ a $+$ l a $1$ u$)^{2}$)p,luest p $(n$ ou $+$ r c $1$ h$)_{2}$ a $m$ c $u_{n}$ n.

$i$
Comme $trG \subset T$,
$trG$ est fini.
$\square$

**Commentaire du correcteur.** Il faut bien élever la forme réduite à la puissance $m$, et non $M$
:tracv'easitl :lalecuornjcuognatirsiobnutpioanr $Pp -$ qu $q$ i àtrlaanstpraocreteesl'thyupnoetnhtèiseer. dLee $\left[$ s$-$ b $n$ lo$,$ c $n$ s $\right]$, $I^{p}$ doentc$-$ p $Ir^{q}$ ennde udnemnaonmdbernet fianuicudne

valeurs quelle que soit l'hypothèse. C'est uniquement pour les angles $\theta_{i}$ que la finitude doit être
démontrée. Enfin la majoration du cardinal n'est pas demandée ; il suffit d'exhiber un ensemble fini
contenant $trG$.

**Question 11**

**Stratégie.** $G$ engendre $\mathcal{F}$ : on extrait une base d'une famille génératrice. Comme $G$ peut être
infini, on formalise l'extraction en considérant une sous-famille libre de cardinal maximal.

**Rédaction.** L'espace $\mathcal{F} = Vect(G)$ est de dimension finie $d \leqslant n^{2}$, et $d \geqslant 1$ car $I_{n} \in G$. Les familles
libres d'éléments de $G$ ont un cardinal majoré par $d$ ; considérons-en une de cardinal maximal $s \leqslant d$,
notée $(A_{1},...,A_{s})$.
Soit $M \in G$. Si $M \in/ Vect(A_{1},...,A_{s})$, la famille $(A_{1},...,A_{s},M)$ serait libre — car une relation
$\lambda M + \sum_{i}\lambda_{i}A_{i} = 0$ avec $\lambda /= 0$ donnerait $M \in Vect(A_{i})$, et avec $\lambda = 0$ la liberté des $A_{i}$ donnerait
tous les $\lambda$ nuls — et serait formée d'éléments de $G$, contredisant la maximalité de $s$. Donc $G \subset$
$Vect(A_{1},...,A_{s})$, puis
$\mathcal{F} = Vect(G) \subset Vect(A_{1},...,A_{s}) \subset \mathcal{F}.$

La famille $(A_{1},...,A_{s})$ est donc libre et génératrice de $\mathcal{F}$ : c'est une base de $\mathcal{F}$, et $s = d$. Ainsi

il existe $\mathcal{B} = (A_{i})_{i\in}\left[_{1,d}\right] \in G^{d}$ formant une base de $\mathcal{F}.$

$\square$

**Commentaire du correcteur.** Le théorème de la base extraite s'énonce d'ordinaire pour une
famille génératrice finie ; comme $G$ peut être infini, l'argument de cardinal maximal ci-dessus est la
rédaction propre. Le détail à ne pas sauter est l'appartenance des $A_{i}$ à $G$ lui-même (et pas seulement
à $\mathcal{F}$) : c'est cette appartenance qui rendra la question 14 possible.

**Question 12**

**S** ca **t** n **r** o **a** n **t** i **é** q **g** u **i** e **e.** deL $\mathcal{M}$ e p $($ r $\mathbb{R}$ od$)$,uiqtusiceasltaiorreth $(A$ on $\vert B$ or$)$ m $=$ ée $t$: $rA$ l $a^{\top}$ m $B$ atersitceledperGodraumit s $B$ cadlaeisre $A$ caensotndiqonuce $C$ l $u_{\top}$ d $C$ a.nsL'léagbalaisteé

$n i$
des rangs se démontre par égalité des noyaux.

**R** Chaque $A_{i}$ a $n^{2}$ coordonnées dans la base canonique de $\mathcal{M}_{n}(\mathbb{R})$, et il y a $d$ matrices
$\frac{édaction. a)}{C \in \mathcal{M}_{n}2_{,d}(\mathbb{R})}$
: .

b) La base canonique $(E_{k\ell})$ est orthonormée pour $(\cdot\vert\cdot)$ :

$(E_{k\ell}\vert E_{k}\prime_{\ell}\prime) = tr\bigl(E_{\ell k}E_{k}\prime_{\ell}\prime\bigr) = \delta_{kk}\prime tr(E_{\ell\ell}\prime) = \delta_{kk}\prime\delta_{\ell\ell}\prime.$

Notons $c_{1i},...,c_{n}2_{i}$ les coordonnées de $A_{i}$ (c'est-à-dire la $i$-ème colonne de $C$). Alors, par bilinéarité
et orthonormalité,
$(A_{i}\vert A_{j}) = \sum_{k=1}^{n^{2}}c_{ki}c_{kj} = \sum_{k=1}^{n^{2}}(C^{\top})_{ik}C_{kj} = (C^{\top}C)_{ij},$

donc $B = C^{\top}C$ .
c) Montrons $kerC = ker(C^{\top}C)$ (noyaux dans $\mathcal{M}_{d,1}(\mathbb{R})$). Si $CX = 0$ alors $C^{\top}CX = 0$.
Réciproquement, si $C^{\top}CX = 0$, alors

$0 = X^{\top}C^{\top}CX = (CX)^{\top}(CX) = \Vert CX\Vert^{2},$

donc $CX = 0$. Les matrices $C$ et $B = C^{\top}C$ ayant toutes deux $d$ colonnes, le théorème du rang
donne
$rg B = d - dimkerB = d - dimkerC = rgC.$

Enfin les colonnes de $C$ sont les vecteurs de coordonnées des $A_{i}$, qui forment une famille libre de
$\mathcal{F}$ (question 11) ; l'application « coordonnées dans une base » étant un isomorphisme, ces colonnes
sont libres et $rg C = d$. Donc $rg B = d$ et, $B$ étant carrée d'ordre $d$,

$B$ est inversible.

$\square$

**Commentaire du correcteur.** L'égalité $rg(C^{\top}C) = rg C$ est spécifique au corps $\mathbb{R}$ (elle est fausse
sur $\mathbb{C}$ sans conjugaison) : la preuve doit passer par $\Vert CX\Vert^{2} = X^{\top}C^{\top}CX$, pas par une pseudo-formule
sur le rang d'un produit. On peut aussi conclure par le fait que $B$ est la matrice de Gram d'une
famille libre pour un produit scalaire, donc inversible ; c'est le même argument déguisé.

**Question 13**

**Stratégie.** Il suffit de projeter la décomposition de $M$ sur chaque $A_{i}$ : on obtient un système
linéaire de matrice $B$, inversible d'après la question 12.

**R** va **é** ri **d** a **a** b **c** le **ti** d **o** o **n** n**.** neSoit $M = \sum_{j=1}^{d} x_{j}A_{j}$. Pour $i \in \left[1,d\right]$, la linéarité du produit scalaire en sa seconde

$(A_{i}\vert M) = \Bigl(A_{i} \vert \sum_{j=1}^{d}x_{j}A_{j}\Bigr) = \sum_{j=1}^{d}(A_{i}\vert A_{j})x_{j} = \sum_{j=1}^{d}B_{ij}x_{j} = (BX_{M})_{i}.$

Autrement dit $Y_{M} = BX_{M}$. La matrice $B$ étant inversible (question 12.c),

$X_{M} = B^{-1}Y_{M}.$

$\square$

**Commentaire du correcteur.** Rien de plus qu'une lecture matricielle du système de Gram ; la
seule chose à ne pas escamoter est la citation de l'inversibilité de $B$, qui vient d'être établie et sans
laquelle l'écriture $B^{-1}$ n'a pas de sens.

**Question 14**

**Stratégie.** La clé tient en une ligne : pour $A_{i},M \in G \subset O_{n}(\mathbb{R})$, on a $A_{i}^{\top} = A_{i}^{-1} \in G$, donc
$A$ u $n_{i}^{\top}M$ ense $\in$ m $G$ bleetfi $($ n $A$ i$,_{i}\vert$ e $M$ t $M) =$ se $tr$ r $($ e $A$ c $o_{i}^{\top}$ n $M$ str$)$ u $\in$ it $t$ à $rG$ pa,retinrsedme b $Y$ le .fini par hypothèse. Chaque $Y_{M}$ vit donc dans

$M$

**R** ap **é** p **d** a **a** rt **c** i **t** e **i** n **o** t **n** à**.** $G$ Spouitis $M$ que $\in GG$ estetun $i \in$ gro $\left[$ u $1$ p$,d$ e $\right]$;. dConocm $Am_{\top}$ e $MA_{i}\in\in GG$, etet $G \subset O_{n}(\mathbb{R})$, on a $A_{i}^{\top} = A_{i}^{-1}$, qui

$i$
$(A_{i}\vert M) = tr\bigl(A_{i}^{\top}M\bigr) \in trG.$

Chaque coordonnée de $Y_{M}$ appartient donc à l'ensemble fini $trG$, d'où

$\{Y_{M} ; M \in G\} \subset (trG)^{d},$

qui est fini, de cardinal au plus $\vert trG\vert^{d}$. $-_{1}$

Montrons enfin que $M \mapsto Y_{M}$ est injective sur $G$. Si $Y_{M} = Y_{M}\prime$, alors $X_{M} = B Y_{M} =$
$B^{-1}Y_{M}\prime = X_{M}\prime$ (question 13), et comme $M = \sum_{j} x_{j}A_{j}$ est déterminée par $X_{M}$, on obtient $M = M^{\prime}$.
Une injection de $G$ dans un ensemble fini montre que

$G$ est fini, avec $\vert G\vert \leqslant \vert trG\vert^{d} (d = dim\mathcal{F} \leqslant n^{2}).$

$\square$

**Synthèse de la partie A.III.** Pour $G$ sous-groupe de $O_{n}(\mathbb{R})$, la question 1 donne $G$ fini $\Rightarrow G$
d'exposant fini et $trG$ fini ; la question 10 donne $G$ d'exposant fini $\Rightarrow trG$ fini ; les questions 11 à
14 donnent $trG$ fini $\Rightarrow G$ fini. La boucle est fermée :

$G$ fini $\Leftarrow\Rightarrow G$ d'exposant fini $\Leftarrow\Rightarrow trG$ fini$.$

On notera que l'hypothèse $G \subset O_{n}(\mathbb{R})$ est indispensable : la question 2 fournit un sous-groupe infini
de $GL_{n}(\mathbb{R})$ de trace réduite à $\{n\}$, qui n'est d'ailleurs pas d'exposant fini.

**Commentaire du correcteur.** Toute la question tient dans la stabilité de $G$ par transposition,
elle-même conséquence de $G \subset O_{n}(\mathbb{R})$ et du fait que $G$ est un groupe : oublier l'un des deux, et
$($ l' $A$ i $n_{i}$ j $\vert$ e $M$ ct$)$ ivnit'éa dpelu $M$ s a $\mapsto$ ucu $Y$ ne,rsaaisnosnladq'uêterleleulanefintriatucededd'éelélm'enensetmdbele $G$ d.esSe $Y$ conndepdoiitntrieànnseurpa $G$ s.omettre :
$M M$
## Partie B — Sous-groupes compacts de $GL_{n}(\mathbb{R})$

I — Quelques propriétés utiles

**Question 15**

**Stratégie.** Vérification directe des quatre points de la définition d'un produit scalaire ; la symétrie
utilise $A^{\top} = A$ et le caractère défini positif est exactement la définition de $\mathcal{S}_{n}^{++}(\mathbb{R})$. Pour la question
annexe, la boule $\mathcal{B}(0,r)$ est la boule unité de la norme $\Vert\cdot\Vert/r$, qui provient du produit scalaire associé
à $r^{-2}I_{n}$.

**Rédaction.** Pour $X,Y \in \mathcal{M}_{n,1}(\mathbb{R})$, $\langle X,Y \rangle_{A} =_{\top}(AX\vert Y ) = X^{\top}A^{\top}Y = X^{\top}AY$ .

Bilinéarité : l'application $(X,Y ) \mapsto X AY$ est linéaire en chaque variable (composée
d'applications linéaires et du produit matriciel).
Symétrie : $X^{\top}AY$ est un scalaire, donc égal à sa transposée $Y^{\top}A^{\top}X = Y^{\top}AX$ puisque $A \in$
$\mathcal{S}_{n}(\mathbb{R})$ ; d'où $\langle X,Y \rangle_{A} = \langle Y,X\rangle_{A}$.

définPiotsioitnivditeé $A$ et $\in$ ca $\mathcal{S}r_{+}a_{+}$ ct $($ è $\mathbb{R}$ re$)$.défini : $\langle X,X\rangle_{A} = (AX\vert X) > 0$ pour tout $X /= 0$, et $\langle0,0\rangle_{A} = 0$, par

$n$
Donc $\langle\cdot,\cdot\rangle_{A}$ est un produit scalaire sur $\mathcal{M}_{n,1}(\mathbb{R})$.
Question annexe. Soit $r > 0$ et $A = \frac{1}{r^{2}}I_{n} \in \mathcal{S}_{n}^{++}(\mathbb{R})$. Alors $\Vert X\Vert_{A}^{2} = \frac{1}{r^{2}}\Vert X\Vert^{2}$, donc

$\mathcal{B}_{A} = \{X ; \Vert X\Vert_{A} \leqslant 1\} = \{X ; \Vert X\Vert \leqslant r\} = \mathcal{B}(0,r).$

En revanche, pour $r = 0$, $\mathcal{B}(0,0) = \{0\}$ n'est la boule unité d'aucune norme (une boule unité contient
toujours des vecteurs non nuls, par exemple $X/\Vert X\Vert_{A}$). Ainsi

$\mathcal{B}(0,r) = \mathcal{B}_{A}$ avec $A = r^{-2}I_{n}$ si $r > 0;$ aucune matrice ne convient si $r = 0.$

$\square$

**Commentaire du correcteur.** Le seul point qui se démontre vraiment est la symétrie : elle
utilise $A \in \mathcal{S}_{n}(\mathbb{R})$, et une copie qui l'omet perd le caractère de produit scalaire. Sur la question
annexe, répondre « oui, $A = I_{n}$ » est insuffisant : il faut le facteur $r^{-2}$ et l'exclusion du cas $r = 0$.

**Question 16**

**Stratégie.** On calcule les deux membres de la définition de l'auto-adjonction ; tout se ramène
à $X^{\top}BY$ . Le théorème spectral, appliqué à l'espace euclidien $(\mathcal{M}_{n,1}(\mathbb{R}),\langle\cdot,\cdot\rangle_{A})$, donne alors la
diagonalisabilité de $A^{-1}B$.

**Rédaction.** Notons $u : X \mapsto A^{-1}BX$, endomorphisme de $\mathcal{M}_{n,1}(\mathbb{R})$. Pour tous $X,Y$ :

$\langle u(X),Y \rangle_{A} = \bigl(AA^{-1}BX \vert Y \bigr) = (BX\vert Y ) = X^{\top}B^{\top}Y = X^{\top}BY,$

$\langle X,u(Y )\rangle_{A} = \bigl(AX \vert A^{-1}BY \bigr) = (AX)^{\top}A^{-1}BY = X^{\top}A^{\top}A^{-1}BY = X^{\top}BY,$

en utilisant $B^{\top} = B$ puis $A^{\top} = A$. Donc $\langle u(X),Y \rangle_{A} = \langle X,u(Y\bigl()\rangle_{A}$ : $u$ est auto $\bigr)$ adjoint pour $\langle\cdot,\cdot\rangle_{A}$.
D'après le théorème spectral appliqué à l'espace euclidien $\mathcal{M}_{n,1}(\mathbb{R}),\langle\cdot,\cdot\rangle_{A}$ , il existe une base
$(\epsilon_{1},...,\epsilon_{n})$ orthonormée pour ce produit scalaire, formée de vecteurs propres de $u$, et les valeurs
propres sont réelles. Matriciellement :

$A^{-1}B$ est diagonalisable dans $\mathcal{M}_{n}(\mathbb{R})$ et son spectre est réel.

Plus précisément, ses vecteurs propres peuvent être choisis $\langle\cdot,\cdot\rangle_{A}$-orthonormés, ce qui servira aux
questions 18 et 23. $\square$

**Commentaire du correcteur.** Attention à ne pas conclure trop vite que $A^{-1}B$ est symétrique :
elle ne l'est pas en général (le produit de deux matrices symétriques ne l'est que si elles commutent).
C'est l'endomorphisme associé qui est autoadjoint, mais pour le produit scalaire tordu $\langle\cdot,\cdot\rangle_{A}$ ; la
bnuasaencoertehsotnloermpiéveotfoduersnqieupesatriolensth1é8o,r1èm9 eetsp23ec.tral est orthonormée pour $\langle\cdot,\cdot\rangle_{A}$, pas pour $(\cdot\vert\cdot)$. Cette

**Question 17**

**Stratégie.** Traduction immédiate de la définition, à condition de remarquer que $A - B$ est
symétrique.

**Rédaction.** $A$ et $B$ étant symétriques, $A - B$ l'est aussi. Pour tout $X \in \mathcal{M}_{n,1}(\mathbb{R})$,

$\bigl((A - B)X \vert X\bigr) = (AX\vert X) - (BX\vert X).$

D(laonscym: é $B$ tr $\preccurlyeq$ ie $A$ de $\Leftarrow A\Rightarrow- B\forall X$ ét$,$ an $(B$ t a $X$ cq $\vert X$ ui$)$ se $\leqslant$). $(AX\vert X) \Leftarrow\Rightarrow \forall X, ((A - B)X\vert X) \geqslant 0 \Leftarrow\Rightarrow A - B \in \mathcal{S}_{n}^{+}(\mathbb{R}\square)$

**Commentaire du correcteur.** Une équivalence se rédige dans les deux sens, même lorsqu'ils se
lisent sur la même ligne de calcul ; et il faut dire que $A-B$ est symétrique, sans quoi l'appartenance
à $\mathcal{S}_{n}^{+}(\mathbb{R})$ n'a pas de sens.

**Question 18**

**S** va **t** u **r** t **at** a **é** lo **g** r **i** s **e.** la vLaelesuenrspdriorpercet.s'Loabtriéecnitpernoqéuvealdueamntasnudreudnevceocmtepuarrperrodpereux: lfeorqmuoetsieqnuta $($ d $B$ ra $X$ ti $\vert$ q $X$ ue$)/$ s $($; $A$ o $X$ n $\vert$ l $X$ es$)$

diagonalise simultanément en travaillant dans la base $\langle\cdot,\cdot\rangle_{A}$-orthonormée de vecteurs propres de
$A^{-1}B$ fournie par la question 16.

**Rédaction.** Soient $A,B \in \mathcal{S}_{n}^{++}(\mathbb{R})$ et $u : X \mapsto A^{-1}BX$. D'après la question 16, $u$ est
diagonalisable et son spectre est réel. Notons d'abord une identité utile : pour tous $X,Y$ ,

$(BX\vert Y ) = \bigl(AA^{-1}BX \vert Y \bigr) = \langle u(X),Y \rangle_{A}.$ ( $\ast$)

Positivité des valeurs propres. Soit $\lambda \in Sp(A^{-1}B)$ et $X /= 0$ tel que $BX = \lambda AX$. En prenant
le produit sc $a_{+}l_{+}$ aire canonique avec $X$ : $(B_{\left(}X\vert X\right) = \lambda(AX\vert X)$. O $r_{-}(_{1}BX\vert X) > 0$ et $(AX\vert X) > 0$
car $A,B \in \mathcal{S}_{n} (\mathbb{R})$ et $X /= 0$ ; donc $\lambda = \frac{BX\vert X}{AX\vert X)} > 0$. Ainsi $Sp(A B) \subset]0,+\infty[$ sans hypothèse
supplémentaire.
Sens direct. Supposons $B \preccurlyeq A$. A $v_{-}e_{1}$ c les notations ci-dessus, $\lambda = \frac{BX\vert X}{AX\vert X}^{\left( \right)} \leqslant 1$ puisque $(BX\vert X) \leqslant$

$(AX\vert X)$ et $(AX\vert X) > 0$. Donc $Sp(A B) \subset]0,1]$.

Réciproque. Supposons $Sp(A^{-1}B) \subset]0,1]$. D'après la question 16, il existe une base $(\epsilon_{1},...,\epsilon_{n})$,
orthonormée pour $\langle\cdot,\cdot\rangle_{A}$, telle que $u(\epsilon_{i}) = \lambda_{i}\epsilon_{i}$ avec $\lambda_{i} \in]0,1]$. Soit $X = \sum_{i=1}^{n} x \epsilon_{i}$. Alors
$(AX\vert X) = \langle X,X\rangle_{A} = \sum_{i=1}^{2}^{n}x_{i}, (BX\vert X)^{(}=^{\ast)} \langle u(X),X\rangle_{A} = \Bigl\langle\sum_{i}\lambda_{i}x_{i}\epsilon_{i},\sum_{j}^{i}x_{j}\epsilon_{j}\Bigr\rangle_{A} = \sum_{i=1}^{n}\lambda_{i}x_{i}^{2}.$

C $B$ o $\preccurlyeq$ mm $A$ e. $\lambda_{i} \leqslant 1$ pour tout $i$, il vient $(BX\vert X) = \sum\lambda_{i}x_{i}^{2} \leqslant \sum x_{i}^{2} = (AX\vert X)$, et ce pour tout $X$ :

$B \preccurlyeq A \Leftarrow\Rightarrow Sp(A^{-1}B) \subset]0,1].$
$\square$

**Commentaire du correcteur.** Le piège est de vouloir « diagonaliser $A$ et $B$ dans une même
base orthonormée usuelle » : c'est faux en général, deux matrices symétriques ne commutant pas
n'ont pas de base propre commune. La base $\langle\cdot,\cdot\rangle_{A}$-orthonormée de vecteurs propres de $A^{-1}B$ règle
élegaplreombelènmt enepapracse oquub'elileler rdeendpr $A$ ouv«eérg $\lambda$ ale $>$ à $0$ l,'iqdueni teistté v»ra:i $($ i $A$ nd $X$ é $\vert$ p $X$ en$)$ d $=$ am $\sum$ m $x$ e $n_{i}^{2}$ tddaens $B$ ce $\preccurlyeq$ tte $A$ beatsed.oInlnfeaulet

crochet ouvert en $0$.

**Question 19**

**Stratégie.** Le rapport des déterminants est le déterminant de $A^{-1}B$, donc le produit des valeurs
propres, toutes dans $]0,1]$ : le produit est $\leqslant 1$, avec égalité seulement si toutes valent $1$, c'est-à-dire
si $u = id$.

**Rédaction.** Soient $A,B \in \mathcal{S}_{n}^{++}(\mathbb{R})$ avec $B \preccurlyeq A$. D'abord $detA > 0$ : $A$ est symétrique définie
positive, donc ses valeurs propres sont strictement positives et $detA$ en est le produit. D'après
la question 16, $A^{-1}B$ est diagonalisable ; notons $\lambda_{1},...,\lambda_{n}$ ses valeurs propres comptées avec
multiplicité. Alors
$\frac{detB}{detA} = det(A^{-1}B) = \prod_{i=1}^{n}\lambda_{i},$

et la question 18 donne $\lambda_{i} \in]0,1]$ pour tout $i$. Donc $\prod\lambda_{i} \leqslant 1$ et $detB \leqslant detA$.
Cas d'égalité. Si $detB = detA$, alors $\prod_{i=1}^{n} \lambda_{i} = 1$ avec $0 < \lambda_{i} \leqslant 1$. S'il existait $i_{0}$ tel que $\lambda_{i0} < 1$,
on aurait $\prod_{-1}\lambda_{i} \leqslant \lambda_{i0} < 1$ (les autres facteurs étant $\leqslant 1$ et $> 0$), ce qui est exclu. Donc $\lambda_{i} = 1$ pour
tout $i$ ; $A B$ étant diagonalisable avec la seule valeur propre $1$, elle est semblable à $I_{n}$, donc égale
à $I_{n}$, d'où $B = A$. Réciproquement $A = B$ donne évidemment $detA = detB$. Ainsi
$B \preccurlyeq A =\Rightarrow detB \leqslant detA,$ avec égalité si et seulement si $A = B.$

$\square$

**Commentaire du correcteur.** Deux points sont à écrire explicitement : que $det(A^{-1}B)$ est le
produit des valeurs propres comptées avec multiplicité (ce qui suppose la diagonalisabilité, acquise
en question 16), et l'argument du cas d'égalité — un produit de nombres de $]0,1]$ vaut $1$ seulement
s'ils valent tous $1$. Conclure « $A^{-1}B$ a toutes ses valeurs propres égales à $1$ donc $A^{-1}B = I_{n}$ » sans
invoquer la diagonalisabilité serait une faute : une matrice non diagonalisable de spectre $\{1\}$ (une
matrice unipotente non triviale) n'est pas $I_{n}$.

**Question 20**

**Stratégie.** Un sens est immédiat. Pour l'autre, on normalise : pour $X /= 0$ donné, le vecteur
$X/\Vert X\Vert_{A}$ est sur la sphère unité de $\Vert \cdot \Vert_{A}$, donc dans $\mathcal{B}_{A} \subset \mathcal{B}_{B}$, ce qui donne exactement l'inégalité
voulue.

**Rédaction.** On suppose $A,B \in \mathcal{S}_{n}^{++}(\mathbb{R})$, de sorte que $\mathcal{B}_{A}$ et $\mathcal{B}_{B}$ sont définies. Rappelons $\mathcal{B}_{A} =$
$\{X ; (AX\vert X) \leqslant 1\}$.
( $\Rightarrow$) Si $B \preccurlyeq A$ et $X \in \mathcal{B}_{A}$, alors $(BX\vert X) \leqslant (AX\vert X) \leqslant 1$, donc $X \in \mathcal{B}_{B}$ : $\mathcal{B}_{A} \subset \mathcal{B}_{B}$.
( $\Leftarrow$) Sup $\bigl($ posons $\mathcal{B}\bigr)_{A -1}\subset_{/2}\mathcal{B}_{B}$. L'inégalité $(BX\vert X) \leqslant (AX\vert X)\bigl($ est claire po $\bigr)$ ur $X_{2} = 0$. Soit $X /= 0$ ;
p $tX$ oso $\in$ n $\mathcal{B}$ s $t =\subset \mathcal{B}(A$, $X$ d $\vert$' $X$ où$) t_{2}(BX>\vert X0 )$ (l $\leqslant$ ici $1$ te, cc'aerst $($- $A$ à- $X$ di $\vert$ r $X$ e $)(B>X0$) $\vert X$. A$)$ l $\leqslant$ or $ts_{-2}A=(t(XA)X\vert\vert tXX)$. $=$ Do $t$ n $($ c $ABX\preccurlyeq\vert XA)$. $= 1$, donc

$A B$

$B \preccurlyeq A \Leftarrow\Rightarrow \mathcal{B}_{A} \subset \mathcal{B}_{B}.$

$\square$

$\mathcal{B}_{B}$
$\mathcal{B}_{A}$

Figure 3: Question 20 : $B \preccurlyeq A$ signifie que la forme quadratique associée à $A$ est la plus grande,
donc que sa boule unité $\mathcal{B}_{A}$ est la plus petite. L'inclusion des boules est renversée par rapport à
l'ordre $\preccurlyeq$.

**Commentaire du correcteur.** Le renversement du sens de l'inclusion est le point que l'on écrit
à l'envers une fois sur deux : plus $A$ est « grande », plus $\mathcal{B}_{A}$ est petite. Dans la réciproque, il est
indispensable de normaliser avec $\Vert \cdot \Vert_{A}$ (et non $\Vert \cdot \Vert$) pour tomber exactement sur le bord de $\mathcal{B}_{A}$.

**Question 21**

**Stratégie.** Dans les deux sens, on relie la norme d'une matrice symétrique positive à ses valeurs
pdroonpcrelas,nvoiramlee;trhéécoirpèrmoqeusepmeecntrta, ll.'inUégnalmitaéjdoreaCntauucnhiyfo-Srmchewdaerzs b $(A$ or $X$ ne $\vert X(A) X$ bo $\vert X$ rn$)$ e pleasr v $\Vert$ a $A$ le $\Vert$ u $\Vert$ r $X$ s $\Vert p_{2}$ r.opres,

**Rédaction.** On munit $\mathcal{M}_{n}(\mathbb{R})$ de la norme $\Vert M\Vert =$ ; toutes les normes étant
$\sqrt{tr(M^{\top}M)}$
équivalentes en dimension finie, le caractère borné ne dépend pas de ce choix. Observons d'abord
que, pour $\alpha > 0$, la relation $A \preccurlyeq \alpha I_{n} s_{\ast}$ ignifie $(AX\vert X) \leqslant \alpha\Vert X\Vert^{2}$ pour tout $X$. $+$
( $\Leftarrow$) Supposons qu'il existe $\alpha \in \mathbb{R}_{+}$ tel que $A \preccurlyeq \alpha I_{n}$ pour tout $A \in \mathcal{K}$. Soit $A \in \mathcal{K} \subset \mathcal{S}_{n} (\mathbb{R})$ :
d'après le théorème spectral, il existe une base orthonormée $(e_{1},...,e_{n})$ de vecteurs propres de $A$,
de valeurs propres $\mu_{1},...,\mu_{n} \geqslant 0$. Pour chaque $i$,

$\mu_{i} = \mu_{i}\Vert e_{i}\Vert^{2} = (Ae_{i}\vert e_{i}) \leqslant \alpha\Vert e_{i}\Vert^{2} = \alpha,$

donc $\mu_{i} \in [0,\alpha]$. Comme $A$ est orthogonalement semblable à $diag(\mu_{1},...,\mu_{n})$ et que $\Vert \cdot \Vert$ est
invariante par similitude orthogonale,

$n$
$\Vert A\Vert^{2} = tr(A^{\top}A) = tr(A^{2}) = \sum_{i=1}^{2}\mu_{i} \leqslant n\alpha^{2},$

$\sqrt{n}$
donc $\Vert A\Vert \leqslant \alpha$ : $\mathcal{K}$ est bornée.
( $\Rightarrow$) Supposons $\mathcal{K}$ bornée : il existe $R > 0$ tel que $\Vert A\Vert \leqslant R$ pour tout $A \in \mathcal{K}$. Pour $A \in \mathcal{K}$ et
$X \in \mathcal{M}_{n,1}(\mathbb{R})$, l'inégalité de Cauchy-Schwarz appliquée dans $\mathbb{R}^{n}$ à chaque ligne donne

$\Vert AX\Vert^{2} = \sum_{i=1 j=1}^{n n}\Bigl(\sum a_{ij}x_{j}\Bigr)^{2} \leqslant \sum_{i=1 j=1}^{n n}\Bigl(\sum^{2}a_{ij}\Bigr)\Vert X\Vert^{2} = \Vert A\Vert^{2}\Vert X\Vert^{2},$

puis, de nouveau par Cauchy-Schwarz dans $\mathcal{M}_{n,1}(\mathbb{R})$,

$(AX\vert X) \leqslant \Vert AX\Vert\Vert X\Vert \leqslant \Vert A\Vert\Vert X\Vert^{2} \leqslant R\Vert X\Vert^{2} = (RI_{n}X\vert X).$

Donc $A \preccurlyeq \alpha I_{n}$ avec $\alpha = R > 0$, indépendant de $A \in \mathcal{K}$.

$\mathcal{K} \subset \mathcal{S}_{n}^{+}(\mathbb{R})$ est bornée $\Leftarrow\Rightarrow \exists\alpha \in \mathbb{R}_{+}^{\ast}, \forall A \in \mathcal{K}, A \preccurlyeq \alpha I_{n}.$

$\square$

**Commentaire du correcteur.** L'implication « borné $\Rightarrow$ dominé » vaut pour toute partie de
$\mathcal{S}$ Ls $e^{n}$ e $($ ct $\mathbb{R}$ ahl$)$ écou;rlceè'messuetrsllpaeesrcévtcraialpelrudoroqsiutperêoqtprueriecusi.ttiél,iseetlalapboassietivdietév,evcitaeu $\mu r^{i}$ s $\geqslant$ pr $0$ op:ressanpsrieselleo,r $\mu$ t $h^{i}$ o $\leqslant$ no $\alpha$ rmnéeebpoorunre qpuaes $\Vert\vert\mu A^{i}\vert\Vert$.

**II — Stricte log-concavité de l'application** $det$

**Question 22**

**Stratégie.** Vérification directe : une combinaison convexe de deux matrices symétriques est
symétrique, et la forme quadratique associée est la combinaison convexe des deux formes, strictement
positive dès que l'un des deux coefficients l'est.

**Rédaction.** Soient $A,B \in \mathcal{S}_{n}^{++}(\mathbb{R})$ et $t \in [0,1]$. La matrice $M = tA + (1 - t)B$ est symétrique
comme combinaison linéaire de matrices symétriques. Pour $X /= 0$,

$(MX\vert X) = t(AX\vert X) + (1 - t)(BX\vert X).$

LpDoeossnitcdief $M$ suxd $\in$ eqsu $\mathcal{S}$ o $a_{+}$ m $n_{+}$ tmi $($ t $\mathbb{R}$ eés$)1$, $($ e $A$ td $X$ on $\vert$ c $X$ l$)$'uenta $($ u $B$ m $X$ o $\vert X$ in$)$ s seostntstsrtircitcetmemenetntpopsoistiitfiv: elsaestomlems ceoeesffit csiternicttse $t$ meetnt $1$ p$-$ os $t$ itsiovnet.

$n$
$\mathcal{S}_{n}^{++}(\mathbb{R})$ est convexe.

$\square$

**Commentaire du correcteur.** Le détail qui compte est « $t$ et $1 - t$ ne sont pas tous deux nuls
» : c'est lui qui donne l'inégalité stricte, donc le caractère défini positif, y compris aux extrémités
$t = 0$ et $t = 1$.

**Question 23**

**Stratégie.** Suivant l'indication, on utilise la question 16 : dans une base $\langle\cdot,\cdot\rangle_{A}$-orthonormée de
vecteurs propres de $A^{-1}B$, les deux formes quadratiques se lisent simultanément, ce qui fournit une
matrice inversible $P$ telle que $P^{\top}AP = I_{n}$ et $P^{\top}BP = D$ diagonale. Le problème matriciel se réduit
alors à l'inégalité scalaire $t + (1 - t)\lambda \geqslant \lambda^{1-t}$, que l'on démontre par une étude de fonction.

**Rédaction.** Soient $A,B \in \mathcal{S}_{n}^{++}(\mathbb{R})$ et $t \in]0,1[$ (les cas $t = 0$ et $t = 1$ sont des égalités triviales).
Étape 1 : réduction simultanée. D'après la question 16, il existe une base $(\epsilon_{1},...,\epsilon_{n})$ de $\mathcal{M}_{n,1}(\mathbb{R})$,
orthonormée pour $\langle\cdot,\cdot\rangle_{A}$, formée de vecteurs propres de $u : X \mapsto A^{-1}BX$, de valeurs propres
$\lambda_{1},...,\lambda_{n}$, toutes strictement positives (question 18, premier point). Soit $P$ la matrice dont les
colonnes sont les $\epsilon_{i}$ ; $P$ est inversible car $(\epsilon_{i})$ est une base. Alors

$(P^{\top}AP)_{ij} = \epsilon_{i}^{\top}A\epsilon_{j} = \langle\epsilon_{i},\epsilon_{j}\rangle_{A} = \delta_{ij}, (P^{\top}BP)_{ij} = \epsilon_{i}^{\top}B\epsilon_{j} = \langle\epsilon_{i},u(\epsilon_{j})\rangle_{A} = \lambda_{j}\delta_{ij},$

la seconde égalité venant de $(BY \vert X) = \langle u(Y ),X\rangle_{A}$ et de la symétrie de $\langle\cdot,\cdot\rangle_{A}$. Donc

$P^{\top}AP = I_{n}, P^{\top}BP = D = diag(\lambda_{1},...,\lambda_{n}).$

ci-dÉestsaupse :2 $c$: $d$ c $e$ a $t$ lc $A$ ul $=$ des $1$ tertois $cd$ d $e$ é $t$ te $B$ rm $=$ inants $\lambda$. .PoDsoenpsl $c$ us $=P(_{\top}de\bigl(ttAP)+^{2} >(10-$. E $t)$ n $B\bigr)$ p $P$ ren $=$ ant $tI$ les $+$ d $($ é $1$ te$-$ rm $t$ i$)$ n $D$ ant $=$ s
$diag\bigl(t + (1 - t)\lambda_{i}\bigr)$, donc $\prod_{i} i n$

$c det\bigl(tA + (1 - t)B\bigr) = \prod_{i=1}^{n}\bigl(t + (1 - t)\lambda_{i}\bigr).$

Toutes ces quantités sont strictement positives ( $tA + (1 - t)B \in \mathcal{S}_{n}^{++}(\mathbb{R})$ d'après la question 22). Il
vient $-_{1} \bigl( \bigr)$
$\frac{det\bigl(tA + (1 - t)B\bigr)}{(detA)^{t}(detB)^{1-t}} = \frac{c \prod_{i} t + (1 - t)\lambda_{i}}{\bigl( -1\bigr)^{t}\bigl( -1 \bigr)^{1-t}} = \prod_{i=1}^{n} \frac{t + (1 - t)\lambda_{i}}{\lambda^{1-t}}.$

$c c \prod_{i} \lambda_{i} i$

Étape 3 : l'inégalité scalaire. Montrons que pour tout $\lambda > 0$ et $t \in]0,1[$,

$t + (1 - t)\lambda \geqslant \lambda^{1-t},$ avec égalité si et seulement si $\lambda = 1.$

P $(1$ o$-$ so $t$ n$)$ s $\bigl(1g(-\lambda\lambda)_{-}=_{t}\bigr)t$. $+$ C $($ o $1$ m$-$ m $t)$ e $\lambda1--\lambda t^{1-}>^{t} 0$ suert $\mathbb{R}q_{+}^{\ast}$ ue. L $\lambda$ a $\mapsto$ fo $\lambda n_{-}$ c $t_{t}$ ioenst $g$ stersitctdeémrievnatbdleécerto $g$ i $s^{\prime}($ s $\lambda$ a$)$ nt $=$ e s $($ u $1$ r$-\mathbb{R}t)_{\ast}-$ a $($ v $1$ ec$-1t_{-})\lambda_{t}^{-}=^{t} =1$,

$\prime \prime +$
ovdaneupata $gg$ r $\left($ t $1\lambda$ e$)$ t$)=<$ d' $t$ a $0+$ ust $($ ur $1$ er$-$)$]$. $0t,)1-[ 1$ et $=g0($. $\lambda)$ A $>$ ins $0$ i s $g$ u $\geqslant$ r $]10,$, $+$ av $\infty$ ec $[$. $g$ D $(\lambda$ o$)$ n $=$ c $g0$ asitteetinsteusloenmmenitnismi $\lambda$ um $=$ e $1$ n( $1$ st,reicttceemmoinnoimtounmie

Conclusion. Chaque facteur du produit de l'étape 2 est $\geqslant 1$, donc

$det\bigl(tA + (1 - t)B\bigr) \geqslant (detA)^{t}(detB)^{1-t},$

et en passant au logarithme (croissant) : $\varphi\bigl(tA + (1 - t)B\bigr) \geqslant t\varphi(A) + (1 - t)\varphi(B)$.

Cas d'égalité. Pour $t \in]0,1[$, il y a égalité si et seulement si chaque facteur vaut $1$, c'est-à-dire
$\lambda_{i} = 1$ pour tout $i$, soit $D = I_{n}$, soit $P^{\top}BP = P^{\top}AP$, soit enfin $B = A$ ( $P$ étant inversible). Pour
$t = 0$ ou $t = 1$ l'égalité est automatique. Donc

$\varphi : A \mapsto ln(detA)$ est strictement concave sur $\mathcal{S}_{n}^{++}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Trois écueils. Le premier : croire que l'on peut diagonaliser $A$ et
$B$ dans une même base orthonormée — c'est faux ; ici $P$ est seulement inversible, et c'est suffisant
puisque seuls les déterminants comptent, le facteur $(detP)^{2}$ se simplifiant. Le deuxième : utiliser
la concavité de $ln$ ou l'inégalité arithmético-géométrique pondérée sans la démontrer ; l'étude de $g$
ci-dessus tient en trois lignes et évite toute discussion. Le troisième : traiter le cas d'égalité à la
légère — l'énoncé impose « égalité si et seulement si $A = B$ ou $t \in \{0,1\}$ », donc les deux sens.

**III — Groupe orthogonal associé à une matrice symétrique définie positive**

**Question 24**

**Stratégie.** On écrit $A = B^{\top}B$ grâce au théorème spectral (racine carrée diagonale), puis on vérifie
que la conjugaison $N \mapsto B^{-1}NB$ échange $O_{n}(\mathbb{R})$ et $O(A)$ : c'est un morphisme injectif, il reste à
voir qu'il est surjectif sur $O(A)$.

$O_{n}(\mathbb{R})$ et $\Delta = diag(\mu_{1},...,\mu_{n})$ avec $\mu_{i} > 0$ tels que $A = Q\Delta Q^{\top}$. Posons $\Delta^{1/2} = diag(\surd^{\frac{al}{1}}\mu ,...,\surd^{\frac{Q \in}{n}}\mu )$
**Rédaction.** Existence de $B$. $A$ étant symétrique définie positive, le théorème spectr donne

et $B = \Delta^{1/2}Q^{\top}$. Alors
$B^{\top}B = Q\Delta^{1/2}\Delta^{1/2}Q^{\top} = Q\Delta Q^{\top} = A,$
$\sqrt{i}$
et $B$ est inversible car $detB = detQ\prod_{i} \mu /= 0$.
$O(A)$ est un sous-groupe de $GL_{n}(\mathbb{R})$. Si $M^{\top}AM = A$, alors $(detM)^{2} detA = detA$ avec $detA /=$
$0$, donc $(detM)^{2} = 1$ et $M$ est inversible : $O(A) \subset GL_{n}(\mathbb{R})$. De plus $I_{n}^{\top}AI_{n} = A$ ; si $M,N \in O(A)$
alors $(MN)^{\top}A(MN) = N^{\top}(M^{\top}AM)N = N^{\top}AN = A$ ; enfin, en multipliant $M^{\top}AM = A$ à
gauche par $(M^{\top})^{-1} = (M^{-1})^{\top}$ et à droite par $M^{-1}$, on obtient $A = (M^{-1})^{\top}AM^{-1}$, donc $M^{-1} \in$
$O(A)$.
Isomorphisme. Posons $\Psi : N \mapsto B^{-1}NB$. C'est un morphisme de groupes injectif de $GL_{n}(\mathbb{R})$
dans lui-même. Montrons que, pour $N \in GL_{n}(\mathbb{R})$,

$N \in O_{n}(\mathbb{R}) \Leftarrow\Rightarrow \Psi(N) \in O(A).$

En effet, avec $M = B^{-1}NB$,

$M^{\top}AM = B^{\top}N^{\top}(B^{-1})^{\top} B^{\top}B B^{-1}NB = B^{\top}N^{\top}NB,$

donc $M^{\top}AM = A = B^{\top}B$ équivaut à $B^{\top}(N^{\top}N - I_{n})B = 0$, c'est-à-dire, $B$ étant inversible, à
$N^{\top}N = I_{n}$. Ainsi $\Psi$ réalise une bijection de $O_{n}(\mathbb{R})$ sur $O(A)$ ; comme c'est un morphisme de
groupes,
$\Psi : N \mapsto B^{-1}NB$ est un isomorphisme de $O_{n}(\mathbb{R})$ sur $O(A).$

$\square$

**Commentaire du correcteur.** Il faut d'abord justifier que $O(A)$ est formé de matrices inversibles
: l'énoncé le définit dans $\mathcal{M}_{n}(\mathbb{R})$, et c'est le déterminant qui l'assure. Ensuite, l'équivalence doit
être écrite dans les deux sens pour obtenir la surjectivité de $\Psi$ sur $O(A)$ ; une simple inclusion ne
donnerait qu'un isomorphisme sur un sous-groupe. Enfin, $B$ n'est pas unique (on peut la multiplier
à gauche par n'importe quelle matrice orthogonale) : ce n'est pas gênant, aucun énoncé ne dépend
du choix.

**Question 25**

**Stratégie.** $O_{n}(\mathbb{R})$ est compact (fermé borné en dimension finie), et $O(A)$ en est l'image par
l'application linéaire $\Psi$, continue en dimension finie : l'image continue d'un compact est compacte.

**Rédaction.** $O_{n}(\mathbb{R})$ est compact. L'application $f : M \mapsto M^{\top}M$ est continue (ses coefficients sont
polynomiaux en ceux de $M$) et $O_{n}(\mathbb{R}) = f^{-1}(\{I_{n}\})$ est donc fermé comme image réciproque d'un
fermé. Il est borné : $\Vert M\Vert^{2} = tr(M^{\top}M) = tr(I_{n}) = n$ pour $M \in O_{n}(\mathbb{R})$. Fermé et borné dans
l'espace de dimension finie $\mathcal{M}_{n}(\mathbb{R})$, il est compact.

(adpipmClieconanstciioolunnsificoonnni.et)iLn.'uaDep,'padlpiocrnaècstiolanq $\Psi$ ue$:$ s $N$ tio $\mapsto$ n 2 $B$ 4$,^{-}O^{1}N(AB)$ e $=$ st $\Psi$ lin $\bigl(O$ é $a_{n}$ ir $($ e $\mathbb{R}$ d$)\bigr)$ e $\mathcal{M}$: $c^{n}$'e $($ s $\mathbb{R}$ t$)$ l'dimanasgleudi-'munêmceo,mdpoancctcpoanrtiunnuee

$O(A)$ est une partie compacte de $\mathcal{M}_{n}(\mathbb{R}).$

$\square$

**Commentaire du correcteur.** On peut aussi montrer directement que $O(A)$ est fermé (image
réciproque de $\{A\}$ par $M \mapsto M^{\top}AM$, continue) et borné ; mais le caractère borné demande alors
une majoration de $\Vert M\Vert$, et l'argument par image continue l'évite. Dans les deux cas, il faut invoquer
explicitement le théorème « fermé borné $\Leftrightarrow$ compact », valable parce que l'on est en dimension finie.

**IV — Sous-groupes compacts de** $GL_{n}(\mathbb{R})$

**Question 26**

**S** d $\vert d$ a **t** $e$ n **r** $t$ **a** s $M$ **t** $G$ **ég** $\vert.^{k}$ **ie** (**.** ou $d$ c $e$ e $t$ lleesdtecsopnutiinsusaen, cdeosndce $dMet(^{-}G^{1}$)$)$ nes'etsbtopranséb;oorrnései, $\vert$ a $d$ l $e$ o $t$ rs $M$ q $\vert$ u$/=$ e t $1$ o,ultaessucietsemdeastr $\vert$ ic $d$ e $e$ s $t$ r $M$ e $s^{k}$ t $\vert$ en $=$ t

pb **R** oo **é** ur **d** nr **a** éte **c** o **t** u: **i** t **o** il **n** $k$ e**.** $\in$ xis $\mathbb{Z}$ Ste,oie $R$ tt $M\vert>de\in0tM$ t $G$ e $l^{k}$ eq $\vert$ tu $=a$ e $=aa_{k}^{k}\vert$. $d\leqslant$ L $e$' $tR$ a $M$ ppp $\vert$ oli $>$ ucra $0$ ttioo(u $M$ nt $Mk$ es $\in$ t $\mapsto$ i $\mathbb{Z}$ n $\vert$ v. $d$ e $e$ rs $t$ i $M$ ble $\vert$)e.sCt coomnmtineu $G$ e seustr ulencgormouppaec,t $MG,^{k}$ d $\in$ on $G$ c

$k \rightarrow$ Si$-a\infty>$, co $1$ n, tarlaodrisct $a$ i $o^{k}$ n $\rightarrow$. D $+$ on $\infty$ c quand $k \rightarrow +\infty$, contradiction. Si $a < 1$, alors $a^{k} \rightarrow +\infty$ quand

$\forall M \in G, \vert detM\vert = 1.$
$\square$

**Commentaire du correcteur.** Il faut utiliser les puissances négatives aussi (ou passer à $M^{-1}$)
: la seule bornitude des $a^{k}$ pour $k \in \mathbb{N}$ n'exclut pas $a < 1$. Le fait que $G$ soit un groupe est ici
essentiel, autant que sa compacité.

**Question 27**

**Stratégie.** $\mathcal{C}$ est l'image du compact $G \times \mathcal{B}$ par l'application bilinéaire $(M,X) \mapsto MX$, continue
en dimension finie. Pour le point intérieur, il suffit de se souvenir que $I_{n} \in G$ : $\mathcal{C}$ contient alors la
boule unité tout entière.

**Rédaction.** Compacité. La boule fermée $\mathcal{B}$ est fermée et bornée dans $\mathcal{M}_{n,1}(\mathbb{R})$, espace de
dimension finie : elle est compacte. Le produit d'une famille finie de compacts étant compact, $G\times\mathcal{B}$
est une partie compacte de $\mathcal{M} (\mathbb{R}) \times \mathcal{M}_{n,1}(\mathbb{R})$. L'application $\Theta : (M,X) \mapsto MX$ est continue, car
chacune de s $\bigl($ es coor $\bigr)$ données, $\sum_{j}^{n} m_{ij}x_{j}$, est une fonction polynomiale des coordonnées de $(M,X)$.

Donc $\mathcal{C} = \Theta G \times \mathcal{B}$ est compacte, comme image continue d'un compact.
$0$ est intérieur à $\mathcal{C}$. $G$ est un sous-groupe de $GL_{n}(\mathbb{R})$, donc $I_{n} \in G$. Par conséquent

$\mathcal{B} = \{I_{n}X ; X \in \mathcal{B}\} \subset \mathcal{C},$

c'est-à-dire $\mathcal{B}(0,1) \subset \mathcal{C}$ : $\mathcal{C}$ contient une boule ouverte de centre $0$ et de rayon $1$, donc

$\mathcal{C}$ est compact et $0$ est un point intérieur à $\mathcal{C}.$
$\square$

**Commentaire du correcteur.** La compacité ne s'obtient pas en montrant séparément que $\mathcal{C}$ est
fermé (ce serait pénible) : l'image continue d'un compact est le bon outil, et il faut dire pourquoi
$G\times\mathcal{B}$ est compact. Le second point paraît anodin, mais il est utilisé de manière décisive en question
28, où il donne le caractère borné de $\mathcal{E}$ : sans lui, l'ensemble $\mathcal{E}$ pourrait contenir des matrices de
norme arbitrairement grande.

**Question 28**

**Stratégie.** Programme d'optimisation classique : on montre que l'ensemble admissible $\mathcal{E}$ est non
vide, compact et convexe ; le déterminant, continu, y atteint son maximum (existence) ; ce maximum
est strictement positif, ce qui force le maximiseur à être défini positif ; enfin la stricte concavité de
$ln\circ det$ (question 23) interdit deux maximiseurs distincts, dont le milieu ferait strictement mieux.

**R** (d **é** é **d** fin **a** i **c** t **t** io **io** n **n** q**.** ui Pporoulron $A$ ge $\in$ c $\mathcal{S}e^{+ n}$ lle $(\mathbb{R}$ d$)$ e, loanppaorsteiecIomaumceasdapnossilt'éifnnoonncén $\mathcal{B}$ é $c^{A}$ es $=$ sa $\{$ ir $X$ em $\in$ en $\mathcal{M}$ t $d^{n,}é^{1}$ fi $($ n $\mathbb{R}$ i$)$),$;$ e $($ t $AX\vert X) \leqslant 1\}$

$\mathcal{E} = \{A \in \mathcal{S}_{n}^{+}(\mathbb{R}) ; \mathcal{C} \subset \mathcal{B}_{A}\}.$

$\mathcal{E}$ est non vide. $\mathcal{C}$ est compact (question 27) donc borné : il existe $R > 0$ tel que $\mathcal{C} \subset \mathcal{B}(0,R)$.
D'après la question 15, $\mathcal{B}(0,R) = \mathcal{B}_{A0}$ avec $A_{0} = R^{-2}I_{n} \in \mathcal{S}_{n}^{++}(\mathbb{R}) \subset \mathcal{S}_{n}^{+}(\mathbb{R})$. Donc $A_{0} \in \mathcal{E}$.

$\mathcal{E}$ est convexe. Soient $A,A^{\prime} \in \mathcal{E}$ et $t \in [0,1]$. La matrice $tA + (1 - t)A^{\prime}$ est symétrique positive
(même calcul qu'en question 22, avec des inégalités larges), et pour $X \in \mathcal{C}$,

$\bigl((tA + (1 - t)A^{\prime})X \vert X\bigr) = t(AX\vert X) + (1 - t)(A^{\prime}X\vert X) \leqslant t + (1 - t) = 1,$

donc $tA + (1 - t)A^{\prime} \in \mathcal{E}$.
$\mathcal{E}$ est fermé. $\mathcal{S}_{n}(\mathbb{R})$ est un sous-espace vectoriel de $\mathcal{M}_{n}(\mathbb{R})$, donc fermé ; pour $X$ fixé,
$A\{A \in\mapsto\mathcal{S} \left(A\mathbb{R}X) ;\vert X(A) X$ es $\vert X$ t $)$ li $\leqslant$ néa $1$ i $\}$ resodntonfecrmcoéns.tiOnure, si bien que $\{A \in \mathcal{S}_{n}(\mathbb{R}) ; (AX\vert X) \geqslant 0\}$ et

$n$
$\mathcal{E} = \Bigl(\bigcap_{X\in\mathcal{M}n,1(\mathbb{R})}\{A \in \mathcal{S}_{n}(\mathbb{R}) ; (AX\vert X) \geqslant 0\}\Bigr) \cap \Bigl(\bigcap_{X\in\mathcal{C}}\{A \in \mathcal{S}_{n}(\mathbb{R}) ; (AX\vert X) \leqslant 1\}\Bigr),$

intersection quelconque de fermés : $\mathcal{E}$ est fermé.
$\mathcal{E}$ est borné. D'après la question 27, il existe $r > 0$ tel que $\mathcal{B}(0,r) \subset \mathcal{C}$ (on peut prendre $r = 1$).
Soient $A \in \mathcal{E}$ et $Y /= 0$ ; le vecteur $X = \frac{r}{\Vert Y \Vert}Y$ vérifie $\Vert X\Vert = r$, donc $X \in \mathcal{C}$ et $(AX\vert X) \leqslant 1$,
c'est-à-dire $\frac{r^{2}}{\Vert Y \Vert^{2}}(AY \vert Y ) \leqslant 1$, soit

$(AY \vert Y ) \leqslant \frac{1}{r^{2}}\Vert Y \Vert^{2} = \Bigl(\frac{1}{r^{2}}I_{n}Y \vert Y \Bigr).$

Ainsi $A \preccurlyeq r^{-2}I_{n}$ pour tout $A \in \mathcal{E}$, et la question 21 montre que $\mathcal{E}$ est bornée.

Fermé et borné en dimension finie, $\mathcal{E}$ est **compact**, non vide et convexe.
Existence d'un maximum. L'application $det$ est continue sur $\mathcal{M}_{n}(\mathbb{R})$ (fonction polynomiale des
coefficients) ; sur le compact non vide $\mathcal{E}$, elle atteint sa borne supérieure en une matrice $A_{1} \in \mathcal{E}$.
Comme $A_{0} \in \mathcal{E}$ avec $detA_{0} = R^{-2n} > 0$, on a $detA_{1} \geqslant R^{-2n} > 0$. Or $A_{1} \in \mathcal{S}_{n}^{+}(\mathbb{R})$ a toutes ses
valeurs propres $\geqslant 0$ et leur produit $detA_{1}$ est non nul : elles sont toutes $> 0$, donc $A_{1} \in \mathcal{S}_{n}^{++}(\mathbb{R})$.

Unicité. Supposons que $A_{1},A_{2} \in \mathcal{E}$ vérifient $detA_{1} = detA_{2} = max_{\mathcal{E}} det =: m > 0$ et $A_{1} /= A_{2}$.
Par ce qui précède, $A_{1},A_{2} \in \mathcal{S}_{n}^{++}(\mathbb{R})$. Posons $A_{3} = \frac{1}{2}(A_{1} + A_{2})$ : $A_{3} \in \mathcal{E}$ par convexité, et
$A_{3} \in \mathcal{S}_{n}^{++}(\mathbb{R})$ (question 22). La stricte concavité de $\varphi = ln\circ det$ (question 23), appliquée avec $t = \frac{1}{2}$
et $A_{1} /= A_{2}$, donne l'inégalité stricte

$lndetA_{3} > \frac{1}{2} lndetA_{1} + \frac{1}{2} lndetA_{2} = lnm,$

donc $detA_{3} > m$, ce qui contredit la maximalité de $m$ sur $\mathcal{E}$. Donc $A_{1} = A_{2}$.
est aEunsfisni ,letomuateximmuatmricseur $A\mathcal{E}\in\cap\mathcal{S}\mathcal{S}_{n ++}^{++}\left(\mathbb{R}\mathbb{R}\right)$,teeltleilqeuset a $\mathcal{C}$ tt $\subset$ ein $\mathcal{B}t_{A}$ enapupnarutnieinqtueàp $\mathcal{E}$ oi:ntl.e Amianxsiimum de $det$ sur $\mathcal{E}$

$n$
il existe une unique $A \in \mathcal{S}_{n}^{++}(\mathbb{R})$ telle que $\mathcal{C} \subset \mathcal{B}_{A}$ et $detA$ maximal.

$\square$

$\mathcal{B}_{A}$

$\mathcal{B}$

$\mathcal{C}$

Figure 4: Question 28 : le compact $\mathcal{C}$ contient la boule unité $\mathcal{B}$ (car $I_{n} \in G$) et l'on cherche, parmi
les ellipsoïdes $\mathcal{B}_{A}$ qui le contiennent, celui de « volume » minimal — c'est-à-dire de déterminant
$detA$ maximal. La stricte log-concavité du déterminant assure qu'il n'y en a qu'un.

**Commentaire du correcteur.** Question longue, mais dont chaque étape est courte ; l'erreur
serait d'en oublier une. Trois points sont réellement délicats. (i) Le caractère borné de $\mathcal{E}$ vient du
fait que $0$ est intérieur à $\mathcal{C}$ : sans boule autour de $0$ dans $\mathcal{C}$, une matrice $A$ de norme énorme mais
très plate pourrait rester admissible. (ii) Le maximiseur est a priori seulement dans $\mathcal{S}_{n}^{+}(\mathbb{R})$ ; c'est
la stricte positivité du maximum, comparée à $det(R^{-2}I_{n})$, qui le fait basculer dans $\mathcal{S}_{n}^{++}(\mathbb{R})$. (iii)
L'unicité n'utilise la stricte concavité que par son cas d'égalité : c'est pour cela que la question
23 demandait « avec égalité si et seulement si ». Géométriquement, $\mathcal{B}_{A}$ est l'ellipsoïde de volume
minimal contenant $\mathcal{C}$ (ellipsoïde de John).

**Question 29**

**Stratégie.** Pour $M \in G$, la matrice $M^{\top}AM$ est encore admissible — car $M\mathcal{C} \subset \mathcal{C}$, $G$ étant un
g $M$ r $o_{\top}$ u $A$ p $M$ e — $=$ e $A$ t .a le même déterminant que $A$, car $\vert detM\vert = 1$. L'unicité de la question 28 force alors

**Rédaction.** Soit $A$ la matrice fournie par la question 28 et $M \in G$. Posons $A^{\prime} = M^{\top}AM$.
$A^{\prime} \in \mathcal{S}_{n}^{++}(\mathbb{R})$ : $(A^{\prime})^{\top} = M^{\top}A^{\top}M = A^{\prime}$, et pour $X /= 0$, $MX /= 0$ ( $M$ est inversible) donc
$(A^{\prime}X\vert X)_{\prime}= (AMX\vert MX)_{\prime}> 0$. $2$

$detA = detA$ : $detA = (detM) detA = detA$ d'après la question 26 ( $\vert detM\vert = 1$).
$\mathcal{C} \subset \mathcal{B}_{A}\prime$ : soit $Y \in \mathcal{C}$, écrit $Y = NX$ avec $N \in G$ et $X \in \mathcal{B}$. Alors $MY = (MN)X$ avec
$M(AN_{\prime}Y \vert\in Y )G=$ (s $($ t $A$ ab $M$ ili $Y$ té $\vert M$ du $Y$ g$)$ r,oduopnec) $($ e $At_{\prime}XY \vert Y\in)\mathcal{B}\leqslant$, d $1$ oentc $YM\in Y\mathcal{B}\in_{\prime}$. $\mathcal{C} \subset \mathcal{B}_{A}$, c'est-à-dire $(AMY \vert MY ) \leqslant 1$. Or

$A$
Ainsi $A^{\prime}$ est une matrice de $\mathcal{S}_{n}^{++}(\mathbb{R})$ vérifiant $\mathcal{C} \subset \mathcal{B}_{A}\prime$ et de déterminant maximal (égal à $detA$)
: l'unicité de la question 28 donne $A^{\prime} = A$, c'est-à-dire $M^{\top}AM = A$, soit $M \in O(A)$.

Donc $G \subset O(A)$ ; comme $G$ est un groupe pour la même loi,

$G$ est un sous-groupe de $O(A).$

qsouuessC-tgoiornoncul2up4esi,ocoonnmdpoeabctltaiednpeta $G$ rqtu $L$ iee $($ B $G\mathbb{R}$.$)$ eEestsntisccooomnmjouprgopushaéenàtauuanvsesocouusl's-ig-sgroromouuoppreeph $\Psi$ diu $s^{-}m^{1}$ g $($ re $G$ ou $\Psi)p^{-}=e^{1}$ o $B$ r$:$ t $G$ h $O$ o $B$ g $(Ao^{-}n^{1})$ adl $\rightarrow$.eC $OOo_{n}m^{n}\left($ b $\mathbb{R}\mathbb{R}$ i $\right)$ né:edteàoullaat

$n$
partie A, cette conclusion redonne au passage : un sous-groupe compact de $GL_{n}(\mathbb{R})$ dont la trace
est finie est fini. $\square$

**Commentaire du correcteur.** Tout tient dans l'invariance de $\mathcal{C}$ : $M\mathcal{C} \subset \mathcal{C}$ pour $M \in G$, qui
n'est vraie que parce que $\mathcal{C}$ a été construit en faisant agir $G$ tout entier sur $\mathcal{B}$. C'est le seul endroit
où la structure de groupe de $G$ resert, et l'oublier revient à ne rien démontrer. Noter aussi que l'on
n'a pas besoin de $detA^{\prime} \leqslant detA$ : l'égalité des déterminants et l'admissibilité suffisent, l'unicité
faisant le reste.
## Partie C — Croissance du groupe de Heisenberg discret

**I — Croissance d'un groupe**

**Question 30**

**Stratégie.** Les deux propriétés se lisent sur les écritures : inverser une écriture la retourne en
changeant les signes des exposants (même poids), et concaténer deux écritures en donne une du
produit (poids ajoutés). On conclut à chaque fois par la définition de $\ell_{\mathcal{S}}$ comme minimum.

$a_{1} a_{k}$
**R** $sa_{i}$ d **é** m $\in$ **d** e **a** $\mathcal{S}$ t **c** ue **t** t **i** n **o** $a$ **n** $p_{i}$ l**.** u $\in$ s $\mathbb{Z}$ Cp,oemteittmlé'eelén $\mathcal{S}$ mseeemnntbg,leednoddnreecs $G\ell$ po, $($ id $g$ to$)$ sue $\sum_{i}$ tst $g$ b $\vert\in a$ i $e_{i}\vert G$ ncdoaérdrfimensiept(oanavdueacmn $\ell$ tosi $($ ne $e$ ss$)$ tu $=$ unne $0$ eéppcararirttcuiorenenv $g$ oenn $=$ tivo $s$ in $d^{1}$)e. $\cdot$ d $\cdot$ e $\cdot s\mathbb{N}^{k}$ :aevlelec

$\mathcal{S} \mathcal{S}$
$a_{1} a_{k}$
Inverse. Soit $g = s_{1} \cdot\cdot\cdot s_{k}$ une écriture de poids $\sum_{-a}\vert a_{i}\vert = \ell_{\mathcal{S}}(g)$. Alors

$-1 -ak 1$
$g = s_{k} \cdot\cdot\cdot s_{1}$

ec $\ell$ sett $($ t $g$ ue$)$ n.ine(éPégcoaruliitrtué $g$ ràe $=gd^{-}ee^{1}$: $ge^{-}et_{-}^{1}e_{1}$ snu $=$ urt $e\mathcal{S}$ ili,estdanelatpc $($ o $g$ o $i^{-}$ nd $v^{1}$ s$)$ e $\sum_{i}^{-}$ n $t^{1}$ io $=\vert$ n$-g$ d, $a$ o $o^{i}$ n $\vert$ nn $=$ oeb $\sum_{i}0$ ti $=$ en $\vert a0t^{i}$. $\ell\vert$)$._{\mathcal{S}}($ D $g$ o$)$ n $\leqslant$ c $\ell\ell_{\mathcal{S}}^{\mathcal{S}}\left(gg^{-1 -1}\right)$, $\leqslant$ d'o $\ell^{\mathcal{S}}$ ù $($ l $g$'é$)$ g. aElintéa $\ell p_{\mathcal{S}}$ p $($ l $g$ i $q^{-}u^{1})$ an $=$ t

$\mathcal{S}$
$a_{1} a_{k} b_{1} b_{\ell}$
Sous-additivité. Soient $g,h \in G$, d'écritures minimales $g = s_{1} \cdot\cdot\cdot s_{k}$ et $h = t_{1} \cdot\cdot\cdot t_{\ell}$ (écritures
vides si $g = e$ ou $h = e$). La concaténation

$a_{1} a_{k} b_{1} b_{\ell}$
$gh = s_{1} \cdot\cdot\cdot s_{k} t_{1} \cdot\cdot\cdot t_{\ell}$

eàscteupneoiédcsriptaurrteicdueli $g$ er $h$, sur $\mathcal{S}$, de poids $\sum_{i} \vert a_{i}\vert+\sum_{j} \vert b_{j}\vert = \ell_{\mathcal{S}}(g)+\ell_{\mathcal{S}}(h)$. Le minimum étant inférieur

$\ell_{\mathcal{S}}(g^{-1}) = \ell_{\mathcal{S}}(g)$ et $\ell_{\mathcal{S}}(gh) \leqslant \ell_{\mathcal{S}}(g) + \ell_{\mathcal{S}}(h).$

$\square$

**Commentaire du correcteur.** Il faut d'abord justifier que $\ell_{\mathcal{S}}$ est bien définie (l'ensemble dont
on prend le minimum est une partie non vide de $\mathbb{N}$) ; c'est là qu'intervient l'hypothèse « $\mathcal{S}$ engendre
$G$ ». Pour l'égalité sur l'inverse, une seule inégalité ne suffit pas : il faut la réappliquer à $g^{-1}$. Enfin
le cas $g = e$ ou $h = e$ mérite une parenthèse, la convention $\ell_{\mathcal{S}}(e) = 0$ étant extérieure à la formule
du minimum.

**Question 31**

**Stratégie.** Chaque générateur de $\mathcal{S}$ s'écrit avec les éléments de $\Sigma$, et il n'y en a qu'un nombre fini :
le maximum de leurs longueurs fournit la constante $C^{\prime}$ par sous-additivité. Le rôle des deux parties
étant symétrique, on obtient l'autre inégalité en les échangeant. Pour la conséquence, on encadre
$\mathcal{V}_{\Sigma}(p)$ entre deux boules pour $\ell_{\mathcal{S}}$ de rayons proportionnels à $p$.

**Rédaction.** Encadrement des longueurs. Posons

$C^{\prime} = max\Bigl(1, m_{s\in}a_{\mathcal{S}}x\ell_{\Sigma}(s)\Bigr), D = max\Bigl(1, m_{\sigma\in}a_{\Sigma}x\ell_{\mathcal{S}}(\sigma)\Bigr),$

maxima portant sur des ensembles finis non vides, donc bien définis, et $C^{\prime},D \in \mathbb{R}_{+}^{\ast}$. D'après la
q $\vert a$ u $\vert$ e $C$ s $t_{\prime}$.ion 30 (sous-additivité et invariance par inverse), pour $s \in \mathcal{S}$ et $a \in \mathbb{Z}$ : $\ell_{\Sigma}(s^{a}) \leqslant \vert a\vert\ell_{\Sigma}(s) \leqslant$

$a_{1} a_{k}$
Soit $g \in G$ et $g = s_{1} \cdot\cdot\cdot s_{k}$ une écriture minimale sur $\mathcal{S}$ ( $\sum_{i} \vert a_{i}\vert = \ell_{\mathcal{S}}(g)$). Par sous-additivité,

$k$
$\ell_{\Sigma}(g) \leqslant \sum_{i=1}^{k}\ell_{\Sigma}\bigl(s_{i}^{a_{i}}\bigr) \leqslant C\sum_{i=1}^{\prime}\vert a_{i}\vert = C^{\prime} \ell_{\mathcal{S}}(g).$

En échangeant les rôles de $\mathcal{S}$ et $\Sigma$ : $\ell_{\mathcal{S}}(g) \leqslant D \ell_{\Sigma}(g)$, c'est-à-dire $\ell_{\Sigma}(g) \geqslant \frac{1}{D}\ell_{\mathcal{S}}(g)$. Avec $C = \frac{1}{D} > 0$
:
$\forall g \in G, C \ell_{\mathcal{S}}(g) \leqslant \ell_{\Sigma}(g) \leqslant C^{\prime} \ell_{\mathcal{S}}(g).$

pouCr otonusétq $p$ ue $\geqslant$ nc $1$ e. sSuoritla $p$ c $\geqslant$ ro $1$ isusannecnet.ieSr.upposons qu'il existe $\alpha,\beta > 0$ tels que $\alpha p^{d} \leqslant \vert\mathcal{V}_{\mathcal{S}}(p)\vert \leqslant \beta p^{d}$

$max$ M $\bigl(1$ a$,$ jo $\lfloor p$ ra$/$ t $C$ io $\rfloor$ n $\bigr)$. $\geqslant$ S $1$ i. $\ell D_{\Sigma}$ o $(g$ n$)$ c $\mathcal{V}\leqslant (pp$,$)$ a $\subset$ lor $\mathcal{V}$ s $(\ell q_{\mathcal{S}})(g$ e$)$ t $\leqslant \frac{p}{C}$ ; comme $\ell_{\mathcal{S}}(g) \in \mathbb{N}$, on a $\ell_{\mathcal{S}}(g) \leqslant q$ avec $q =$

$\Sigma \mathcal{S}$

$\vert\mathcal{V}_{\Sigma}(p)\vert \leqslant \beta q^{d} \leqslant \beta\Bigl(1 + \frac{1}{C}\Bigr)^{d}p^{d},$

car $q \leqslant max(1,p/C) \leqslant \bigl(1 + \frac{1}{C}\bigr)p$ pour $p \geqslant_{\prime} 1$. $\prime \prime \prime$
$\mathcal{V} \bigl($ M $\lfloor p$ i$/$ n $C$ o $r_{\prime}\rfloor$ a $\bigr)$ ti $\subset$ on $\mathcal{V}$. P $(p$ o$)$ s.onPsou $Pr_{0} p=\geqslant mPax$, $($ o $1$ n$,2$ a $Cp)/$. $CS_{\prime}$ i $\geqslant\ell2_{\mathcal{S}}($ d $g$ o$)$ n $\leqslant$ c $\lfloor\lfloor pp//CC_{\prime}\rfloor\rfloor\geqslant$ a $l_{\frac{p}{2C^{\prime}}}$ ors $\geqslant\ell_{\Sigma}1(g$ e$)$ t $\leqslant C \lfloor p/C \rfloor \leqslant p$, donc

$\mathcal{S} \Sigma 0$

$\vert\mathcal{V}_{\Sigma}(p)\vert \geqslant \alpha\Bigl(\frac{p}{2C^{\prime}}\Bigr)^{d}.$

Petou $\beta r_{\prime} =1 \leqslant\beta(p1<+ P_{0 \frac{1}{C}}),_{d}$ o, nonaosbimtipenletm $\alpha e_{\prime}$ n $pt_{d} \vert\leqslant\mathcal{V}_{\Sigma}\vert\mathcal{V}(p)(\vert p\geqslant)\vert 1\leqslant\geqslant\beta_{\prime}(pp_{d}/P$ p $o_{0})u^{d}$ r. tEountp $p$ os $\geqslant$ an $1$ t: $\alpha^{\prime} = min\bigl(\alpha(2C^{\prime})^{-d},P_{0}^{-d}\bigr) > 0$

$\Sigma$

être à croissance polynomiale de degré $d$ ne dépend pas de la partie génératrice finie choisie.

$\square$

**Commentaire du correcteur.** Deux précautions de rédaction. D'abord, les constantes doivent
être strictement positives : d'où les $max(1,\cdot)$, qui évitent le cas dégénéré $G = \{e\}$. Ensuite, le
passage des longueurs aux cardinaux demande des parties entières et une petite vérification aux
pEentfiitne,slevadleeugrrsé d $d$ ee $p$ st:bli'ehnypdoéttehrèmsein $\alpha$ é $pp^{d}$ a $\leqslant$ r l $\vert$ e $\mathcal{V}g_{\mathcal{S}}$ r $($ o $p$ u$)\vert$ pen':essti u $\alpha$ t $p$ i $l_{d}$ is $\leqslant$ abl $\vert$ e $\mathcal{V}($ q $p$ u$)$ e $\vert \leqslant$ si $\beta$ le $p_{d}r_{\prime}$ ayaovnecco $d$ n $>$ sid $dé_{\prime}$ r,éoenstau $\geqslant$ ra $1$ it.

$d-d^{\prime}$
$\alpha p \leqslant \beta$ pour tout $p$, ce qui est absurde.

**Question 32**

**Stratégie.** On dénombre par tranches $x+y +z = s$, puis on somme par télescopage de la formule
de Pascal. Pour $\mathbb{Z}^{3}$, la longueur relative à la base canonique est la norme $\ell^{1}$, et la boule entière se
compare à son huitième « positif ».

**Rédaction.** Dénombrement. Pour $s \in \mathbb{N}$, le nombre de $(x,y,z) \in \mathbb{N}^{3}$ tels que $x + y + z = s$ vaut

$\sum_{x=0}^{s}\#\{y \in \mathbb{N} ; y \leqslant s - x\} = \sum_{x=0}^{s}(s - x + 1) = \sum_{u=1}^{s+1}u = \frac{(s + 1)(s + 2)}{2} = \bigl(s +2 2\bigr).$

Par la formule de Pascal, $\bigl(_{2}^{s+2}\bigr) = \bigl(_{3}^{s+3}\bigr) - \bigl(_{3}^{s+2}\bigr)$, donc la somme télescope :

$N(p) := \#\{(x,y,z) \in \mathbb{N}^{3} ; x+y+z \leqslant p\} = \sum_{s=0}^{p}\bigl(s +2 2\bigr) = \bigl(p +3 3\bigr)-\bigl(23\bigr) = \frac{(p + 1)(p + 2)(p + 3)}{6} .$

Croissance de $(\mathbb{Z}^{3},+)$. Prenons $\mathcal{S} = \{e_{1},e_{2},e_{3}\}$, base canonique de $\mathbb{Z}^{3}$ (en notation additive,
r $s$ d $é^{a}$ ocnispcigr $\vert$ on $x$ qi $\vert$ fiu $+$ eem $\vert ay$ e $s\vert$ n) $+$.t, $\vert$ Ps $z$ i $\vert$ o $g\leqslant$ ur $=g\sum_{i=1}^{k}=\vert a(\vert x$. $a,A_{i}ye,i_{j}$ n $z_{i}$,s$)$ i,allo'érscr $x$ ituesrte l $g$ a s $=$ om $x$ m $e^{1}$ e $+$ de $y$ s $ea_{i}^{2}+$ te $z$ ls $e^{3}$ qudeon $j_{i}$ n $=$ e $\ell1^{\mathcal{S}}$, $($ e $g$ t$)$ d $\leqslant$ e m $\vert x$ ê $\vert$ m $+$ e $\vert$ p $y$ o $\vert$ u $+$ r $y\vert z,\vert z$;,

$\sum_{i} i$

$\ell_{\mathcal{S}}\bigl((x,y,z)\bigr) = \vert x\vert + \vert y\vert + \vert z\vert.$

P $\mathbb{N}a_{3}$ r$;$ c $x$ on $+$ sé $y$ q $+$ ue $z$ nt $\leqslant\mathcal{V}p_{\mathcal{S}}\}($, $p$ d$)$ o $=$ nc $\{(x,y,z) \in \mathbb{Z}^{3} ; \vert x\vert + \vert y\vert + \vert z\vert \leqslant p\}$. Cet ensemble contient $\{(x,y,z) \in$

$\vert\mathcal{V}_{\mathcal{S}}(p)\vert \geqslant N(p) \geqslant \frac{p^{3}}{6}.$

Pchaarqauiellefiubrrsel'aaypapnlticaautiopnlu $($ s $x2,_{3}y,=z)8\mapsto$ élé $($ m $\vert x$ e $\vert,$ n $\vert$ t $y$ s $\vert,$ ( $\vert$ c $z$ h $\vert$ o$)$ iexndvoesies $\mathcal{V}$ i $g_{\mathcal{S}}$ n $($ e $p$ s$)$) d;adnosn $\{$ c, $(u$ p$,$ o $v$ u$,$ r $wp) \geqslant\in \mathbb{N}1,^{3} ; u+v +w \leqslant p\}$,

$\vert\mathcal{V}_{\mathcal{S}}(p)\vert \leqslant 8N(p) = \frac{8(p + 1)(p + 2)(p + 3)}{6} \leqslant \frac{8 \cdot 2p \cdot 3p \cdot 4p}{6} = 32p^{3}.$

Avec $\alpha = \frac{1}{6}$ et $\beta = 32$ :

$(\mathbb{Z}^{3},+)$ est à croissance polynomiale de degré $d = 3.$

(Le degré ne dépend pas du système générateur, d'après la question 31.) $\square$

**Commentaire du correcteur.** Le dénombrement se fait proprement par tranches ; la formule
l $\bigl(\ell e_{\mathcal{S}}^{p}s^{+ 3}=s^{3}$ i $\bigr)$ g $\Vert$ nn $\cdot$ ees $\Vert$, $d_{1}$ loa(ilt'binpoéuagslaeêli $\ell$ t $t_{1}$ réedfeaécc $\mathbb{Z}$ ril $i_{3}$ etenes'sétatna $\leqslant$ snt;pprl'eaausuvt $\mathbb{N}$ er. $e_{3}$.dPeomuranladecrdoeispsraonjceet,erdesuurx cohuabqluise fcroéoqrudeonntsné:e)é,teatbltirraqitueer

**II — Le groupe de Heisenberg discret**

**Question 33**

**Stratégie.** Les trois matrices sont de la forme $I_{3} + E$ avec $E^{2} = 0$ : leurs puissances entières
se calculent immédiatement. Les produits croisés des $E$ concernés sont nuls, sauf $E_{1,2}E_{2,3}$ — qui
n'apparaît pas dans cet ordre-là.

**Rédaction.** On a $S = I_{3}+E_{2,3}$, $T = I_{3}+E_{1,2}$, $U = I_{3}+E_{1,3}$. Comme $E_{2,3}^{2} = E_{1,2}^{2} = E_{1,3}^{2} = 0$, une
récurrence immédiate donne, pour $m \in \mathbb{N}$, $(I_{3} + E)^{m} = I_{3} + mE$, et comme $(I_{3} + E)(I_{3} - E) = I_{3}$,
la formule vaut pour tout $m \in \mathbb{Z}$ :

$S^{i} = I_{3} + iE_{2,3}, T^{j} = I_{3} + jE_{1,2}, U^{k} = I_{3} + kE_{1,3} (i,j,k \in \mathbb{Z}).$

En utilisant $E_{ab}E_{cd} = \delta_{bc}E_{ad}$ : $E_{1,2}E_{1,3} = 0$, $E_{2,3}E_{1,2} = 0$ et $E_{2,3}E_{1,3} = 0$. D'où

$T^{j}U^{k} = I_{3} + jE_{1,2} + kE_{1,3}, S^{i}T^{j}U^{k} = I_{3} + iE_{2,3} + jE_{1,2} + kE_{1,3},$

c'est-à-dire $\left(1 j k\right)$

$S^{i}T^{j}U^{k} = M(i,j,k) := \left(00 10 1i\right)$

(notation utilisée dans toute la suite). $\square$

**Commentaire du correcteur.** L'ordre des facteurs est essentiel : $E_{1,2}E_{2,3} = E_{1,3} /= 0$, de sorte
que $T^{j}S^{i}$ ne se calcule pas comme $S^{i}T^{j}$ — c'est précisément ce décalage qui fait toute la partie C.
On prendra garde à valider les exposants négatifs, l'énoncé demandant $(i,j,k) \in \mathbb{Z}^{3}$.

**Question 34**

**Stratégie.** Multiplication matricielle directe des formes normales obtenues en question 33, puis
lecture des trois coefficients.

**Rédaction.** Avec la notation $M(i,j,k)$ de la question 33 :

$M(i,j,k)M(i^{\prime},j^{\prime},k^{\prime}) = \left(\left(010 01j k1i\right)\right)\left(\left(100 j10^{\prime} ki1^{\prime \prime}\right)\right) = \left(\left(001 j +10 j^{\prime} k^{\prime} +i +j1i^{\prime}i^{\prime}+ k\right)\right),$

le coefficient $(1,3)$ valant $1 \cdot k^{\prime} + j \cdot i^{\prime} + k \cdot 1$. Donc

$i j k i^{\prime} j^{\prime} k^{\prime} i^{\prime\prime} j^{\prime\prime} k^{\prime\prime} \prime\prime \prime\prime \prime\prime \prime \prime \prime \prime$
$S T U S T U = S T U$ avec $(i ,j ,k ) = (i + i , j + j , k + k + ji ).$

Conséquence (description de $\mathbb{H}$). Notons $K = \{M(i,j,k) ; (i,j,k) \in \mathbb{Z}^{3}\}$. La formule ci-dessus
m $M$ o $($ n $0$ t$,$ r $0$ e$,k$ qu $+$ e $iKj -$ es $k$ t $+$ st $j$ a $($ b$-$ le $i))$ pa $=$ r p $M$ ro $($ d $0,$ u $0$ it$,0$;$) M=(I0,$, $0$ d$,0$ o$)$ nc $=MI(_{3}i,\in j,kK)_{-};_{1}$ e $=$ t $MM\left(-i,ij,,-k)jM,ij(--i,k-) j\in,ijK-$. A $k)$ in $=$ si
$3$
$K$ est un sous-groupe de $GL_{3}(\mathbb{R})$ contenant $S = M(1,0,0)$, $T = M(0,1,0)$ et $U = M(0,0,1)$, donc
$\mathbb{H} \subset K$ ; réciproquement $M(i,j,k) = S^{i}T^{j}U^{k} \in \mathbb{H}$. Donc

$\mathbb{H} = \bigl\{M(i,j,k) ; (i,j,k) \in \mathbb{Z}^{3}\bigr\}.$

$\square$

**Commentaire du correcteur.** Le terme croisé $ji^{\prime}$ (et non $ij^{\prime}$) est l'unique difficulté : c'est
l'exposant de $T$ du premier facteur qui rencontre l'exposant de $S$ du second. Une erreur de place ici se
propage jusqu'à la question 40. La description de $\mathbb{H}$, non demandée explicitement, est indispensable
à partir de la question 35 : autant l'établir tout de suite.

**Question 35**

**Stratégie.** Les deux vérifications se font par la formule de la question 34, en utilisant la description
de $\mathbb{H}$ que celle-ci fournit.

**Rédaction.** $U$ est central. Soit $M = M(i,j,k) \in \mathbb{H}$ (question 34). Comme $U = M(0,0,1)$, la
formule de la question 34 donne

$M(i,j,k)M(0,0,1) = M(i, j, k + 1 + j \cdot 0) = M(i,j,k + 1),$

$M(0,0,1)M(i,j,k) = M(i, j, 1 + k + 0 \cdot i) = M(i,j,k + 1).$
Les deux produits coïncident : $U$ commute avec tous les éléments de $\mathbb{H}$.
Relation de commutation. Pour $(i,j) \in \mathbb{Z}^{2}$ :

$T^{j}S^{i} = M(0,j,0)M(i,0,0) = M(0 + i, j + 0, 0 + 0 + j i) = M(i,j,ij),$

et par la question 33, $S^{i}T^{j}U^{ij} = M(i,j,ij)$. Donc

$S^{i}T^{j}U^{ij} = T^{j}S^{i}$ pour tout $(i,j) \in \mathbb{Z}^{2}.$

$\square$

**Commentaire du correcteur.** On peut aussi vérifier $U$ central en calculant $MUM^{-1}$, mais
l'usage de la formule de la question 34 est plus court et plus sûr. La relation $S^{i}T^{j}U^{ij} = T^{j}S^{i}$ est
le « prix » du transport d'un bloc $S^{i}$ à travers un bloc $T^{j}$ : c'est elle qui, aux questions 38 et 39,
transforme $p$ générateurs en un exposant de $U$ de taille $p^{2}$.

**Question 36**

**Stratégie.** Il suffit d'un contre-exemple pour la commutativité, et la relation de la question 35
avec $i = j = 1$ montre que $U$ appartient déjà à $\langle S,T\rangle$.

**Rédaction.** Avec la question 34 : $ST = M(1,0,0)M(0,1,0) = M(1,1,0)$ et $TS =$
$M(0,1,0)M(1,0,0) = M(1,1,1)$. Comme $M(1,1,0) /= M(1,1,1)$,

$ST /= TS =\Rightarrow \mathbb{H}$ n'est pas commutatif.

La relation de la question 35 avec $i = j = 1$ s'écrit $STU = TS$, donc

$U = (ST)^{-1}(TS) = T^{-1}S^{-1}TS \in \langle S,T\rangle.$

Le sous-groupe $\langle S,T\rangle$ contient donc $S$, $T$ et $U$, donc contient $\mathbb{H} = \langle S,T,U\rangle$ ; l'inclusion réciproque
étant évidente,
$\langle S,T\rangle = \mathbb{H}.$

$\square$

**Commentaire du correcteur.** La seconde partie de la question se traite en une ligne à condition
d'avoir remarqué que $U$ est le commutateur $T^{-1}S^{-1}TS$ de $S$ et $T$ : c'est la structure même du
groupe de Heisenberg (son groupe dérivé est engendré par $U$). Répondre « oui, $\langle S,T\rangle = \mathbb{H}$ » sans
exhiber $U$ comme mot en $S$ et $T$ ne vaut rien.

**Question 37**

**Stratégie.** La bijectivité se lit sur la forme normale $M(i,j,k)$ : les trois coefficients $(2,3)$, $(1,2)$,
$(1,3)$ redonnent $(i,j,k)$. Ce n'est pas un morphisme pour la structure usuelle, sinon $\mathbb{H}$ serait
commutatif ; en revanche on peut transporter la loi de $\mathbb{H}$ sur $\mathbb{Z}^{3}$, ce qui donne la loi lue en question
34.

**Rédaction.** $f$ est bien définie et bijective. Pour tout $(i,j,k) \in \mathbb{Z}^{3}$, $f(i,j,k) = S^{i}T^{j}U^{k}$ est un
produit d'éléments de $\mathbb{H}$, donc appartient à $\mathbb{H}$ : $f$ est bien définie. D'après la question 33, $f(i,j,k) =$
$M(i,j,k)$ ; d'après la question 34, tout élément de $\mathbb{H}$ est de cette forme, donc $f$ est surjective. Elle
est injective car $M(i,j,k)$ détermine $i$ (coefficient $(2,3)$), $j$ (coefficient $(1,2)$) et $k$ (coefficient $(1,3)$).
Ce n'est pas un morphisme pour la structure usuelle. Si $f$ était un morphisme de $(\mathbb{Z}^{3},+)$ dans
$\mathbb{H}$, comme $f$ est surjective et $(\mathbb{Z}^{3},+)$ commutatif, $\mathbb{H}$ serait commutatif, ce qui contredit la question
36. Concrètement,

$f\bigl((0,1,0) + (1,0,0)\bigr) = f(1,1,0) = ST, f(0,1,0)f(1,0,0) = TS /= ST.$

Transport de structure. Définissons sur $\mathbb{Z}^{3}$ la loi

$(i,j,k) \ast (i^{\prime},j^{\prime},k^{\prime}) = (i + i^{\prime}, j + j^{\prime}, k + k^{\prime} + ji^{\prime}),$

sq $(i$ uu$,$ ri $j,\mathbb{Z}$ e $ks^{3}$ t$)$:aelxd'aamscestotemcpiaoetnuitrvis $f$ ty $é^{-}m^{1}$ ré $\bigl($ és $f$ tur $($ il $i$ qt$,$ eu $j,$ ed $k$ e $()-$ c $f$ e $i(,$ l $i$ l$-e^{\prime},jj$ d$,^{\prime}$ e$,ijk\mathbb{H}^{\prime}-)\bigr)$ v $k$ iad$)$' $f$ (aqpburièejssetclitaoinvqe3u,4e $($)s $0$.t$,$ i $0$ oP$,$ na $0$ r3$)$ c4eo.sntAsntlreouurctstrie $\ast$ on(ecsa $f$ tr $\bigl($ u $af$ n $\ast($ e $0b,\bigr)$ l $0$ o$,=$ i $0$ d$)f$ e $=(a$ g$)$ r $Ifo_{3}$ u) $(b$ pe$)$ et,

donc
$f : (\mathbb{Z}^{3},\ast) -\rightarrow_{\prime}\mathbb{H}_{\prime}$ es $t_{\prime}$ un isom $o_{\prime}$ rphis $m_{\prime}$ e de gr $o_{\prime}$ upe $s_{\prime}$, avec

$(i,j,k) \ast (i ,j ,k ) = (i + i , j + j , k + k + ji ).$

$\square$

**Commentaire du correcteur.** Trois questions en une, et la troisième est la plus intéressante : «
peut-on munir $\mathbb{Z}^{3}$ d'une structure de groupe » se résout toujours par transport de structure dès qu'on
dispose d'une bijection sur un groupe. Il faut alors dire que les axiomes se transportent, et donner la
loi explicitement — la réponse « oui, par transport » sans la formule est incomplète. Attention enfin
à ne pas conclure que $f$ n'est pas un morphisme à partir du seul exemple : l'argument structurel
(une image commutative d'un groupe commutatif) est plus solide, l'exemple venant l'illustrer.

**Question 38**

**Stratégie.** On met un mot quelconque sous forme normale $S^{i}T^{j}U^{m}$ en poussant tous les blocs $S$
à gauche : chaque fois qu'un bloc $T^{j_{\ell}}$ franchit un bloc $S^{i_{\ell}\prime}$, la relation de la question 35 laisse un
facteur $U^{j_{\ell}i_{\ell}\prime}$. On obtient une formule close pour le produit de $r$ blocs, d'où les majorations. Pour
le dénombrement, on remarque que l'élément ne dépend que de $(i,j,m)$ avec $m = k + z$ : deux
paramètres de taille $p$ et un de taille $p^{2}$, soit $O(p^{4})$.

**Rédaction.** Lemme (produit de $r$ blocs). Pour tout $r \geqslant 1$ et tous $(i_{\ell},j_{\ell},k_{\ell}) \in \mathbb{Z}^{3}$,

$\prod_{\ell=1}^{r}M(i_{\ell},j_{\ell},k_{\ell}) = M\Bigl(\sum_{\ell}i_{\ell}, \sum_{\ell}j_{\ell}, \sum_{\ell}k_{\ell} + \sum_{1\leqslant\ell<\ell^{\prime}\leqslant r} j_{\ell} i_{\ell}\prime\Bigr).$

Preuve. Récurrence sur $r$. Le cas $r = 1$ est trivial et le cas $r = 2$ est la question 34. Si la formule
vaut au rang $r$, en notant $I = \sum_{\ell\leqslant r} i_{\ell}$, $J = \sum_{\ell\leqslant r} j_{\ell}$, $K = \sum_{\ell\leqslant r} k_{\ell} + \sum_{\ell<\ell \leqslant r}\prime j_{\ell}i_{\ell}\prime$, la question 34
donne $M(I,J,K)M(i_{r+1},j_{r+1},k_{r+1}) = M\bigl(I + i_{r+1}, J + j_{r+1}, K + k_{r+1} + J i_{r+1}\bigr),$

et $J i_{r+1} = \sum_{\ell\leqslant r} j_{\ell}i_{r+1}$ est exactement la somme des nouveaux termes croisés $\ell < \ell^{\prime} = r + 1$. La
formule vaut au rang $r + 1$. $\diamond$
Forme normale d'un mot court. Soit $M \in \mathbb{H}$ avec $\ell_{\mathcal{A}}(M) \leqslant p$, et soit $M = X_{1}^{a1} \cdot\cdot\cdot X_{r}^{ar}$ une
écriture minimale ( $X_{\ell} \in \mathcal{A} = \{S,T,U\}$, $a_{\ell} \in \mathbb{Z}$, $\sum_{\ell} \vert a_{\ell}\vert = \ell_{\mathcal{A}}(M) \leqslant p$). D'après la question 33,

cdhoanqnueeaflaocrtse $M$ ur v $=$ au $M$ t $(Mi,j(a,k_{\ell},+0,z0\right)$,a $M$ vec $(0,a_{\ell},0)$ ou $M(0,0,a_{\ell})$ selon que $X_{\ell}$ vaut $S$, $T$ ou $U$. Le lemme

$i =\sum_{\ell:X_{\ell}=S}a_{\ell}, j =\sum_{\ell:X_{\ell}=T}a_{\ell}, k =\sum_{\ell:X_{\ell}=U}a_{\ell}, z =\sum_{1\leqslant\ell<\ell^{\prime}\leqslant r}j_{\ell} i_{\ell}\prime.$

Par inégalité triangulaire,
$\vert i\vert + \vert j\vert + \vert k\vert \leqslant \sum_{\ell=1}^{r}\vert a_{\ell}\vert \leqslant p.$

De plus, en posant $\hat\imath = \sum_{X_{\ell}=S} \vert a_{\ell}\vert$ et $\jmath\hat= \sum_{X_{\ell}=T} \vert a_{\ell}\vert$ (de sorte que $\hat\imath + \jmath\hat\leqslant p$),

$\vert z\vert \leqslant \sum_{\ell<\ell^{\prime}} \vert j_{\ell}\vert\vert i_{\ell}\prime\vert \leqslant \jmath\hat\hat\imath \leqslant \Bigl(\frac{\hat\imath + \jmath\hat}{2}\Bigr)^{2} \leqslant \frac{p^{2}}{4}.$

Ainsi
$M = S^{i}T^{j}U^{k+z}$ avec $\vert i\vert + \vert j\vert + \vert k\vert \leqslant p$ et $\vert z\vert \leqslant \hat\imath\jmath\hat\leqslant \frac{p^{2}}{4}.$

**R** mEnê **e** m **m** geé **a** ns **r** éi **q** gr **u** anle **e** ce('tseustrtoulfasaumcxeau,jxocradaretsiloebnslo $\vert$ e $z$ cx $\vert$ sp $\leqslant T$ os $\vert$ aé $ij$ ng $\vert$ atsdleemple'euénnvtoe,nnotcnés)ae**.** $\hat\imath$ Lc $=$ oomr $\vert$ s $i$ pq $\vert$ euenetste $\jmath\hat$ or $=$ u. s $\vert$ Pl $j$ e $\vert$ rs,eeenxtopnl'ososna $a$ notb $=$ stide $b$ ens $=$ tbbloi $1$ e $0$ cnse $\vert Sz$ t $\vert$ sl $\leqslant$ oenmt $\vert ij$ do $\vert$ et.

$S^{a}T^{b}S^{-a}$, de poids $2a + b = 30 =: p$ : le lemme donne $S^{a}T^{b}S^{-a} = M(0,b,-ab) = M(0,10,-100)$.
C $\vert$ n $i$' $j$ oe $\vert$ ms $=$ tmd $0$ eo,n $f$ dcoepnsacts $z$ bai $=$ tjetec $0$ itgievntea $k$ b(lq $=$ eute$-$ esl $1$ tli $0$ eo $0$ nq;u3me7ll)ae,is;toalaulotmresaé $\vert$ jc $i$ o $\vert$ r $+$ ritau $\vert$ t $j$ rio $\vert$ e $+$ n $M\vert\vert kz\vert\vert=\leqslant=Sp1_{2}^{i}1T/0^{j}4U>d^{k}$ é $3^{+}$ m $0^{z}$ o $=$ inmt $p$ rp.éoeLseacic $i$-do $=$ enscs $0$ luusestiloa $j$ nr $=$ deem $1$ lp' $0$ él,ancdoeonnceéct

suffit intégralement pour la suite.

$M(i$ D$,j$ é$,$ n $m$ om$)$ barveemce $m$ nt $=$: $k\vert\mathcal{V}+_{\mathcal{A}}z(p$, $)\vert = O(p^{4})$. Soit $p \geqslant 1$ et $M \in \mathcal{V}_{\mathcal{A}}(p)$. D'après ce qui précède, $M =$

$\vert i\vert \leqslant p, \vert j\vert \leqslant p, \vert m\vert \leqslant \vert k\vert + \vert z\vert \leqslant p + \frac{p^{2}}{4}.$

L'application $f$ étant injective (question 37), $M$ est déterminée par le triplet $(i,j,m)$, donc

$\vert\mathcal{V}_{\mathcal{A}}(p)\vert \leqslant (2p + 1)^{2}\Bigl(2p + \frac{p^{2}}{2} + 1\Bigr) \leqslant 9p^{2} \cdot \frac{7p^{2}}{2} \leqslant 32p^{4},$

où l'on a utilisé $2p + 1 \leqslant 3p$ et $2p + \frac{p^{2}}{2} + 1 \leqslant \bigl(2 + \frac{1}{2} + 1\bigr)p^{2}$ pour $p \geqslant 1$. Donc

$\vert\mathcal{V}_{\mathcal{A}}(p)\vert = O(p^{4}) (p \rightarrow +\infty),$ avec $\vert\mathcal{V}_{\mathcal{A}}(p)\vert \leqslant 32p^{4}$ pour tout $p \geqslant 1.$

$\square$

**Commentaire du correcteur.** Le point qui décide de la question est de comprendre que l'élément
final ne dépend que de $(i,j,k + z)$, et non du quadruplet : sinon, en comptant séparément $k$ et $z$,
on obtient $O(p^{5})$ et le résultat est manqué. Le second point est l'ordre de grandeur des deux
contributions : les exposants de $S$ et $T$ restent $O(p)$, tandis que celui de $U$ peut atteindre $p^{2}/4$ —
c'est cette asymétrie, et elle seule, qui produit le degré $4$ au lieu de $3$. Enfin, une écriture minimale
doit être introduite explicitement : la conclusion porte sur toutes les écritures de poids $\leqslant p$.

**Question 39**

**Stratégie.** Réciproque de la question 38 : il faut fabriquer, pour $k$ prescrit, un mot de poids
$\vert$ be $i$ ul $\vert$ oc $+$ clisd $\vert j$ eie $\vert$ tnd $T$ no $e^{j}$ ntdenele $k$ dteepuraxmr,e $j$ lecsdroopniosnéseit $\sum_{\ell<\ell}$ iloends $é^{\prime}$ rc $j$ e $o^{\ell}$ lua $i^{\ell}$ p $t^{\prime}$ iavvgeaesu.rtéegxlaancttefimneenmte $k$ n.t Olanvyalepuarrvdieuntteermn edéccroouispéa;ntun $Se^{i}$ deinvitsriooins

**Rédaction.** Traitons d'abord le cas $i,j,k \in \mathbb{N}$, avec $i + j \leqslant p$ et $k \leqslant ij$.
Cas $j = 0$. Alors $ij = 0$ donc $k = 0$, et $S^{i}T^{0}U^{0} = S^{i}$ s'écrit avec le poids $i \leqslant p$.
Cas $j \geqslant 1$. Effectuons la division euclidienne $k = jq + r$ avec $0 \leqslant r < j$ ; comme $k \leqslant ij$, on a
$q = \lfloor k/j\rfloor \leqslant i$. Posons

$(u,v) = \Bigl\{((qi,+i)1, q)$ ssii $qq <= ii,, a = i - u, b = u - v, c = v,$

de sorte que $a,b,c \in \mathbb{N}$ et $a + b + c = i$. (Si $q = i$, alors $k = ij + r$ avec $r < j$ et $k \leqslant ij$ imposent
$r = 0$ et $k = ij$.) Considérons le mot
$W = S^{a} T^{r} S^{b} T^{j-r} S^{c},$

de poids $a + b + c + r + (j - r) = i + j \leqslant p$. Le lemme de la question 38, appliqué aux cinq blocs
$(a,0,0)$, $(0,r,0)$, $(b,0,0)$, $(0,j - r,0)$, $(c,0,0)$, donne $W = M(i,j,z)$ avec

$z = r (b + c) + (j - r)c = r u + (j - r)v.$

Si $q < i$ : $z = r(q+1)+(j -r)q = jq+r = k$. Si $q = i$ (donc $r = 0$, $k = ij$) : $z = 0\cdot i+j \cdot i = ij = k$.
Dans les deux cas $W = M(i,j,k) = S^{i}T^{j}U^{k}$ et donc $\ell_{\mathcal{A}}(S^{i}T^{j}U^{k}) \leqslant i + j \leqslant p$.

Cas général avec $k$ du signe de $ij$. Considérons les applications

$\psi_{1} : M(i,j,k) \mapsto M(-i,j,-k), \psi_{2} : M(i,j,k) \mapsto M(i,-j,-k).$
La formule de la question 34 montre que ce sont des morphismes de groupes de $\mathbb{H}$ dans lui-même :
par exemple pour $\psi_{1}$,
$\psi_{1}\bigl(M(i,j,k)\bigr)\psi_{1}\bigl(M(i^{\prime},j^{\prime},k^{\prime})\bigr) = M(-i,j,-k)M(-i^{\prime},j^{\prime},-k^{\prime}) = M\bigl(-(i+i^{\prime}), j +j^{\prime}, -(k +k^{\prime} +ji^{\prime})\bigr),$

$\psi$ lqe $u_{1}$ siddv'eauuunxtes $\psi$ ée $c^{1}$ nr $\bigl($ si $M$ tsu' $($ or $i$ eb$,$ t $j$ si$,$ ue $k$ nr$)$ t $\mathcal{A}M$ en $($ e $i$ s $u^{\prime}$ t$,$ t $j$ ui $l^{\prime}$ n$,$ is $k$ e $a^{\prime}$ n$)$ é $\bigr)$ tc.r $\psi$ itDue $\circ$ re $\psi$ psluu $=$ sr $\psi\mathcal{A}id^{1}($)d $S$.e$)$ Ilm $=$ eênm $Sv^{-}$ e $a^{1}$ p,do $\psi$ ei $d^{1}$ ms $($, $T$ êmd$)$ oe $=$ npc $T$ o $\ell$ u$,_{\mathcal{A}}$ r $\psi\circ\psi^{1}(\psi U._{1})==\ell_{\mathcal{A}}U^{-}$ ( $l^{1}$'in: élg'iamliatégedapnasr

$1 1 2$
plounigsSuo $\psi$ ei $u_{2}$ tra(l—soir $j$ son $(<i,$ s $j$ e $0,$) $k$ ra$)$—m $\in$ èon $\mathbb{Z}$ p $e^{3}$ éàraav $i$ teic $\geqslant$ on $\vert i$ s $0\vert +$ qetu $\vert$ i $jj\vert$ c $\geqslant$ o $\leqslant$ n $0$ s $p$ e,;rv $\vert$ l $k$ ae $\vert$ nc $\leqslant$ ton $\vert\vert ii$ d $\vert j$,i $\vert$ t $\vert$ i $j$ eot $\vert$ n, $k\vert kkiij\vert j$, $\geqslant$ l $\geqslant$ a $00$ c.odQnoduniitntiteoenaàldoaerpsps $k$ ilgiqn $\geqslant$ uee $0k$ r( $i\psi$ e $jt^{1} \geqslant$ s(isi $i0ji$ e $<=$ t $00$ la),

$\vert k\vert \leqslant 0$ donc $k = 0$). Le cas positif traité ci-dessus s'applique :

$\vert i\vert + \vert j\vert \leqslant p, \vert k\vert \leqslant \vert ij\vert$ et $k ij \geqslant 0 =\Rightarrow \ell_{\mathcal{A}}\bigl(S^{i}T^{j}U^{k}\bigr) \leqslant \vert i\vert + \vert j\vert \leqslant p.$

$\square$

**R** $(i,$ **e** $j$ **m**$,k$ **a**$)$ **r** $=$ **qu** $($ **e** $1,$ ( $1$ s$,$ u$-$ r $1$ l$)$ aecto $p$ nd $=$ it $2$ io:nodneasbigienne) $\vert$**.** $i\vert+$ Sa $\vert j$ n $\vert$ s $=$ co $2$ n $\leqslant$ dit $p$ ioent $\vert$ d $k$ e $\vert =$ sig $1$ ne $\leqslant$, $\vert$ l $i$'é $j$ n $\vert$ o $=$ nc $1$ é, mesatisen $\ell$ d $\bigl($ é $S$ f $T$ au $U$ t$._{-1}$ P $\bigr)$ r $=$ en $3$ on $>$ s
$a \mathcal{A}$
$p$. En effet, soit $W = X_{1}^{1} \cdot\cdot\cdot X_{r}^{ar}$ une écriture de $M(1,1,-1)$ de poids $\leqslant 2$ ; les blocs d'exposant
nul se suppriment, et le lemme de la question 38 impose $\sum_{X_{\ell}=S} a_{\ell} = 1$ et $\sum_{X_{\ell}=T} a_{\ell} = 1$, donc
$\sum_{X_{\ell}=S} \vert a_{\ell 1}\vert \geqslant 1$ et $\sum_{X_{\ell}=T} \vert a_{\ell}\vert \geqslant 1$ : le poids vaut exactement $2$ et $W$ se réduit à un bloc $S^{1}$ et
un bloc $T$ , sans bloc $U$. Les deux mots possibles sont $ST = M(1,1,0)$ et $TS = M(1,1,1)$, dont
aucun ne vaut $M(1,1,-1)$. Donc $\ell_{\mathcal{A}}(M(1,1,-1)) \geqslant 3$, et l'écriture $STU^{-1}$ montre l'égalité. Cette
restriction est sans effet sur la suite : la question 40 ne fait intervenir que des triplets de $\mathbb{N}^{3}$, pour
lesquels la condition de signe est automatiquement vérifiée.

**Commentaire du correcteur.** La question demande une construction explicite, pas une
majoration abstraite : il faut produire le mot et calculer sa valeur. Le découpage $S^{a}T^{r}S^{b}T^{j-r}S^{c}$
est le plus économique ; on peut aussi raisonner par récurrence sur $k$ en remarquant que remplacer
$S^{a}T^{j}S^{b}$ par $S^{a-1}T^{j}S^{b+1}$ augmente l'exposant de $U$ de $j$, et que le découpage de $T^{j}$ en deux
morceaux permet d'ajuster le reste. Le contrôle du poids, invariant égal à $i + j$, est le point à
surveiller : c'est lui qui donne la conclusion.

**Question 40**

**Stratégie.** On dénombre à $(i,j)$ fixé (il y a $ij + 1$ valeurs de $k$), on minore $(p - i)(p - i + 1)$ par
$(p - i)^{2}$, puis on reconnaît une somme de Riemann de la fonction $t \mapsto t(1 - t)^{2}$ sur $[0,1]$.

**Rédaction.** Minoration. Pour $(i,j) \in \mathbb{N}^{2}$, le nombre d'entiers $k \in \mathbb{N}$ tels que $k \leqslant ij$ vaut $ij + 1$.
Donc

$\mathcal{N}_{p} := card\{(i,j,k) \in \mathbb{N}^{3} ; i+j \leqslant p, k \leqslant ij\} = \sum_{i=0 j=0}^{p p-i}\sum(ij+1) \geqslant \sum_{i=0 j=0}^{p p-i}i\sum j = \sum_{i=0}^{p}i \frac{(p - i)(p - i + 1)}{2}.$

Comme $p - i + 1 \geqslant p - i \geqslant 0$ pour $0 \leqslant i \leqslant p$, il vient

$\mathcal{N}_{p} \geqslant \frac{1}{2} \sum_{i=0}^{p}i(p - i)^{2} = \frac{1}{2} \sum_{i=0}^{p}p \cdot \frac{i}{p} \cdot p^{2}\Bigl(1 - \frac{i}{p}\Bigr)^{2} = \frac{p^{3}}{2} \sum_{i=0}^{p} \frac{i}{p}\Bigl(1 - \frac{i}{p}\Bigr)^{2}$

(pour $p \geqslant 1$, ce qui permet de diviser par $p$). $\Bigl( \Bigr)$

Équivalent. Posons $f(t) = t(1 - t)^{2}$, continue sur $[0,1]$, et $\Sigma_{p} = \sum_{i=0}^{p} f \frac{i}{p}$ . Comme $f(1) = 0$,

$\frac{1}{p}\Sigma_{p} = \frac{1}{p} \sum_{i=0}^{p-1}f\bigl(\frac{i}{p}\bigr),$

qui est la somme de Riemann de $f$ associée à la subdivision régulière de $[0,1]$ en $p$ segments (points
de gauche). $f$ étant continue sur le segment $[0,1]$, cette somme converge vers

$\int_{0}^{1} t(1 - t)^{2} dt = \int_{0}^{1}\bigl(t - 2t^{2} + t^{3}\bigr)dt = \frac{1}{2} - \frac{2}{3} + \frac{1}{4} = \frac{6 - 8 + 3}{12} = \frac{1}{12} /= 0.$

Donc $\Sigma_{p} \sim \frac{p}{12}$ et

$\frac{p^{3}}{2} \sum_{i=0}^{p} \frac{i}{p}\Bigl(1 - \frac{i}{p}\Bigr)^{2} p_{\rightarrow}\sim_{+\infty} \frac{p^{3}}{2} \cdot \frac{p}{12} = \frac{p^{4}}{24}.$

$\square$

$j$

$p$

$ij = c$
$\{i + j \leqslant p\}$
$i$
$p$

Figure 5: Question 40 : le domaine de sommation $\{i+j \leqslant p\}$ (triangle grisé, ici $p = 60$) et quelques
lignes de niveau $ij = c$. Au-dessus de chaque point entier du triangle on empile $ij + 1$ valeurs de $k$
: les $\Theta(p^{2})$ points du triangle portent en moyenne $\Theta(p^{2})$ valeurs, d'où un total d'ordre $p^{4}$.

$0.15$
$2)t$
$-$
$1 0.1$
$(t$
$=$
$)t( 5 \cdot 10^{-2}$
$f$

$0$
$0 0.2 0.4 0.6 0.8 1$
$t = i/p$

Figure 6: Question 40 : la somme $\frac{1}{p} \sum_{i=0}^{p-1} f(i/p)$ est une somme de Riemann de $f(t) = t(1 - t)^{2}$ sur
$[0,1]$ (ici $p = 5$), qui converge vers $\int_{0}^{1} f = \frac{1}{12}$. Le facteur $p^{3}/2$ donne l'équivalent $p^{4}/24$.

**Commentaire du correcteur.** L'inégalité $(p - i)(p - i + 1) \geqslant (p - i)^{2}$ n'est légitime que parce
que $p-i \geqslant 0$ : il faut le dire. Pour l'équivalent, la somme proposée n'est **pas** exactement une somme
de Riemann (elle comporte $p + 1$ termes et n'est pas divisée par $p$) : c'est en factorisant $\frac{1}{p}$ et en
observant que le terme $i = p$ est nul que l'on tombe sur la somme de Riemann standard. Enfin, un
équivalent s'énonce avec une constante non nulle — d'où la vérification $\int_{0}^{1} f = \frac{1}{12} /= 0$.

**Question 41**

**Stratégie.** La majoration vient de la question 38, la minoration de la question 39 combinée au
dénombrement de la question 40 ; il reste à ajuster les constantes pour que l'encadrement vaille pour
**tout** $p \geqslant 1$, comme l'exige la définition.

**Rédaction. Majoration.** La q $u_{3}$ estion 38 donne $\vert\mathcal{V}_{\mathcal{A}}(p)\vert \leqslant 32p^{4}$ pour tout $p \geqslant 1$ : on prend $\beta = 32$.
et $k$ **M** $ij$ **in** $\geqslant$ **or** $0$ **a**, **ti** d **o** o **n** n**.** cSloaitqu $(i$ e$,$ s $j$ t$,$ io $k$ n$) \in$ 39 $\mathbb{N}$ donavneec $\ell i_{\mathcal{A}}+\bigl(Sji\leqslant TjpU$ e $k$ t $\bigr)k\leqslant\leqslant p$, $ij$ c.'eCste-sà-ednitrieer $f$ s $($ v $i,$ é $j$ ri$,$ fi $k$ e$)$ n $\in$ t $\vert\mathcal{V}i\vert_{\mathcal{A}}+(p\vert j)\vert$. $\leqslant$ L' $p$ a,p $\vert$ p $k$ l $\vert$ ic $\leqslant$ at $\vert$ i $i$ o $j$ n $\vert$

$f$ étant injective (question 37), ces éléments sont deux à deux distincts, donc

$\vert\mathcal{V}_{\mathcal{A}}(p)\vert \geqslant \mathcal{N}_{p} \geqslant \frac{p^{3}}{2}\Sigma_{p} p_{\rightarrow}\sim_{+\infty} \frac{p^{4}}{24}$

d'après la question 40. Il existe donc $\bigl(p_{1} \geqslant\bigr)1_{4}$ tel que, pour $p \geqslant p_{1}$, $\bigl(\frac{p^{3}}{2}\Sigma_{p -}\geqslant_{4}\bigr)\frac{p^{4}}{25}$, donc $\vert\mathcal{V}_{\mathcal{A}}(p)\vert \geqslant \frac{1}{25}p^{4}$.
Pour $1 \leqslant p < p_{1}$, on a $\vert\mathcal{V}_{\mathcal{A}}(p)\vert \geqslant 1 \geqslant p/p_{1}$ . En posant $\alpha = min \frac{1}{25},p_{1} > 0$, on obtient

$\forall p \geqslant 1, \alpha p^{4} \leqslant \vert\mathcal{V}_{\mathcal{A}}(p)\vert \leqslant \beta p^{4}.$

D'après la question 31, cette propriété ne dépend pas de la partie génératrice finie choisie. Donc

$\mathbb{H}$ est un groupe à croissance polynomiale de degré $4.$

$\square$

**Conclusion de la partie C.** $\mathbb{H}$ est en bijection avec $\mathbb{Z}^{3}$ (question 37), mais sa croissance est de
degré $4$ alors que celle de $(\mathbb{Z}^{3},+)$ est de degré $3$ (question 32) : les deux groupes ne sont donc pas
isomorphes. La différence tient entièrement à la relation $S^{i}T^{j}U^{ij} = T^{j}S^{i}$ : avec $p$ générateurs on
atteint des exposants de $U$ d'ordre $p^{2}$, et non $p$ — la direction « centrale » compte double.

**Commentaire du correcteur.** La définition de la croissance polynomiale exige l'encadrement
pour tout $p \geqslant 1$, pas seulement asymptotiquement : il faut donc ajuster $\alpha$ sur les premières valeurs
ddee $pf$,,cseanqsuilasqeufealilteelne udnéneolimgnbereamveenct $\vert\mathcal{V}d_{\mathcal{A}}$ e $($ l $p$ a$)\vert$ q $\geqslant$ ue $1$ st.ioLne 4se0cmonadjoproerinatitàunnenpoams besrceadm'éoctreirtuersetsl,'ientjencotniviutné

nombre d'éléments.
