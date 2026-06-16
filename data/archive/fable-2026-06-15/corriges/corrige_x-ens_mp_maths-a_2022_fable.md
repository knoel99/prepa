# Concours X-ENS 2022 — Épreuve de Mathématiques A (XLSR) — Filière MP — Corrigé de référence

**Thème et fil directeur.** Le sujet étudie la géométrie et la topologie de l'ensemble des sous-espaces vectoriels orientés de dimension $p$ d'un espace euclidien $E$ — la grassmannienne orientée — sans jamais en prononcer le nom. La partie I établit des préliminaires de géométrie euclidienne (angles principaux entre deux sous-espaces, déterminants de matrices de Gram). La partie II relie matrices de Gram et formes $p$-linéaires alternées via les applications $\Omega_p(e)$, et introduit le $p$-volume. La partie III munit $\mathcal{A}_p(E,\mathbb{R})$ d'une structure euclidienne canonique. La partie IV construit une injection $\Psi$ de la grassmannienne orientée dans la sphère unité de $\mathcal{A}_p(E,\mathbb{R})$ (le plongement de Plücker) et démontre la compacité de son image, puis sa connexité par arcs si et seulement si $p \leqslant d-1$. Tous les outils sont au programme : algèbre multilinéaire, espaces euclidiens, topologie des espaces vectoriels normés de dimension finie.

## Carte stratégique

D'après le rapport du jury : sur 2272 copies corrigées, la moyenne des candidats français est de **8,06/20** (écart-type 3,70), celle des candidats internationaux de **6,59/20** (écart-type 3,70). Un peu plus d'une centaine de copies ont dépassé 14/20, dont 12 copies à 20/20, « ce qui est un peu plus faible que les années précédentes ». Le jury indique que « la pondération des questions est généralement proportionnelle à leur difficulté », mais avertit : « la stratégie de survoler le sujet en ne répondant qu'aux questions les plus simples ne peut aboutir à une note correcte ».

**Constat du jury sur le traitement :** les parties I et II ont été largement traitées, ainsi que les premières questions de la partie III ; la partie IV « n'a que peu été touchée » car elle « nécessitait d'avoir bien assimilé les résultats et notations des premières parties ».

**Ordre de traitement conseillé :** traiter les parties I et II dans l'ordre et *complètement*, avec une rédaction soignée (questions accessibles : 1a, 3a, 3c, 4b, 4c, 5, 6, 7, 8a, 9a) ; les questions **2, 3b, 8b, 8c, 9b** sont les discriminantes de cette zone. En partie III, 10b et 11 sont accessibles une fois les notations assimilées ; **10a, 10c, 12** départagent les bonnes copies. La partie IV (**13 à 15**) est réservée aux meilleurs et fait la différence au-dessus de 14/20. Pièges transversaux signalés par le jury : confondre $p$ avec $\dim E$, remplacer $E$ par $\mathbb{R}^n$, utiliser une caractérisation du caractère alterné autre que celle de l'énoncé sans justifier l'équivalence, et omettre de citer explicitement les questions antérieures utilisées.

Dans tout le corrigé, $E$ est un espace euclidien de dimension $d \geqslant 1$ et $p \geqslant 1$.

---

# Partie I

Soient $V$ et $V'$ deux sous-espaces de $E$ de dimension $p$.

## Question 1a

**Stratégie.** L'existence d'un maximum n'est pas gratuite : il faut montrer que la borne supérieure est *atteinte*. On invoque la compacité du produit des sphères unités de $V$ et $V'$ (fermées bornées en dimension finie) et la continuité du produit scalaire, puis le théorème des bornes atteintes.

**Rédaction.** Notons $S = \{a \in V : \|a\| = 1\}$ et $S' = \{a' \in V' : \|a'\| = 1\}$ les sphères unités de $V$ et $V'$. Comme $p \geqslant 1$, $S$ et $S'$ sont non vides. $S$ est une partie fermée (image réciproque du fermé $\{1\}$ par l'application continue $a \mapsto \|a\|$) et bornée du sous-espace $V$ de dimension finie : $S$ est donc compacte, de même que $S'$. Le produit $S \times S'$ est compact comme produit fini de compacts.

L'application $(a,a') \mapsto \langle a, a'\rangle$ est bilinéaire sur l'espace $E \times E$ de dimension finie, donc continue (continuité des applications multilinéaires en dimension finie). D'après le **théorème des bornes atteintes**, sa restriction au compact non vide $S \times S'$ atteint sa borne supérieure : il existe $(u_1, u'_1) \in S \times S'$ tel que
$$\langle u_1, u'_1 \rangle = \sup\{\, \langle a,a'\rangle \mid (a,a') \in V \times V',\ \|a\| = \|a'\| = 1 \,\}. \qquad \square$$

**Commentaire du correcteur.** Question « abordée dans toutes les copies ». Le jury note que « la majorité des copies ont invoqué la compacité des sphères unités et la continuité du produit scalaire à bon escient », mais que certaines « se sont malheureusement contentées de justifier l'existence d'une borne supérieure sans justifier qu'elle était atteinte » : c'est l'écueil sanctionné. Quelques lignes suffisent — mais celles-là.

## Question 1b

**Stratégie.** On itère la question 1a par récurrence : à l'étape $k$, on remplace les sphères de $V$ et $V'$ par les sphères des sous-espaces obtenus en imposant l'orthogonalité aux vecteurs déjà construits. Le point que le jury exige : préciser *sur quels sous-espaces* on travaille et vérifier qu'ils sont non réduits à $\{0\}$.

**Rédaction.** Construisons les vecteurs par récurrence finie sur $k \in [\![1,p]\!]$, avec l'hypothèse de récurrence : « $(u_1,\dots,u_k)$ et $(u'_1,\dots,u'_k)$ sont des familles orthonormées de $V$ et $V'$ respectivement, vérifiant (i) et (ii) jusqu'au rang $k$ ».

*Initialisation* : la question 1a fournit $(u_1, u'_1)$, familles orthonormées à un élément (vecteurs unitaires) vérifiant (i).

*Hérédité* : soit $k \in [\![2,p]\!]$, et supposons $u_1,\dots,u_{k-1}$, $u'_1,\dots,u'_{k-1}$ construits. Posons
$$V_k = V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp, \qquad V'_k = V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp.$$
Comme $(u_1,\dots,u_{k-1})$ est une famille orthonormée de vecteurs de $V$, $V_k$ est le supplémentaire orthogonal de $\mathrm{Vect}(u_1,\dots,u_{k-1})$ *dans $V$*, donc $\dim V_k = p - (k-1) \geqslant 1$ ; de même $\dim V'_k \geqslant 1$. L'ensemble
$$A_k = \{(a,a') \in V\times V' : \|a\|=\|a'\|=1,\ \langle a,u_l\rangle = \langle a',u'_l\rangle = 0 \ \forall l \in [\![1,k-1]\!]\}$$
est exactement le produit $S_k \times S'_k$ des sphères unités de $V_k$ et $V'_k$ : il est non vide, et compact par le même argument qu'en 1a (fermés bornés en dimension finie, produit de compacts). Le produit scalaire étant continu, le théorème des bornes atteintes fournit $(u_k, u'_k) \in S_k \times S'_k$ réalisant le supremum (ii). Par construction $u_k$ est unitaire et orthogonal à $u_1,\dots,u_{k-1}$ ; de même pour $u'_k$ : les familles agrandies sont encore orthonormées, ce qui achève la récurrence. $\square$

**Commentaire du correcteur.** Question abordée dans la majorité des copies « mais à la rédaction parfois trop rapide ou bâclée ». Le jury insiste : « il fallait faire attention à préciser sur quels sous-espaces vectoriels on le faisait ». La vérification $\dim V_k \geqslant 1$ (qui assure que les sphères sont non vides) est précisément ce qui distingue une rédaction complète.

## Question 2

**Stratégie.** Première question discriminante. On montre par récurrence que $u_l = u'_l \in V \cap V'$ pour $l \leqslant m := \dim(V\cap V')$. L'idée : tant que $k \leqslant m$, le couple $(w,w)$ avec $w$ unitaire dans $V\cap V'$ orthogonal aux $u_l$ précédents est admissible, ce qui force le maximum à valoir $1$ ; le cas d'égalité de Cauchy–Schwarz conclut.

**Rédaction.** Posons $m = \dim(V \cap V') \geqslant 1$. Montrons par récurrence finie sur $k \in [\![1,m]\!]$ la propriété $P(k)$ : « $u_l = u'_l \in V \cap V'$ pour tout $l \in [\![1,k]\!]$ ».

Soit $k \in [\![1,m]\!]$ ; supposons $P(k-1)$ (vide si $k=1$). Posons $G_k = (V\cap V') \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$. Par hypothèse de récurrence, $u_1,\dots,u_{k-1} \in V \cap V'$, donc $\mathrm{Vect}(u_1,\dots,u_{k-1}) \subset V\cap V'$ et $G_k$ en est le supplémentaire orthogonal dans $V \cap V'$ :
$$\dim G_k = m - (k-1) \geqslant 1.$$
Soit $w \in G_k$ unitaire. Le couple $(w,w)$ est admissible pour le supremum de l'étape $k$ : $w \in V$, $w \in V'$, $\|w\| = 1$, $\langle w, u_l\rangle = 0$ et $\langle w, u'_l\rangle = \langle w, u_l\rangle = 0$ pour $l < k$ (en utilisant $u'_l = u_l$). Donc
$$\langle u_k, u'_k\rangle \geqslant \langle w, w\rangle = 1.$$
Par ailleurs, l'**inégalité de Cauchy–Schwarz** donne $\langle u_k, u'_k\rangle \leqslant \|u_k\|\,\|u'_k\| = 1$. D'où $\langle u_k, u'_k\rangle = 1 = \|u_k\|\,\|u'_k\|$ : c'est le **cas d'égalité de Cauchy–Schwarz**, donc $u'_k = \lambda u_k$ pour un $\lambda \in \mathbb{R}$ ; alors $1 = \langle u_k, \lambda u_k\rangle = \lambda$, soit $u'_k = u_k$. Enfin $u_k \in V$ et $u_k = u'_k \in V'$, donc $u_k \in V\cap V'$ : $P(k)$ est établie.

On conclut : $u_k = u'_k$ pour tout $1 \leqslant k \leqslant \dim(V\cap V')$. $\square$

**Commentaire du correcteur.** « Première question où bon nombre de candidats n'ont soit pas fourni de réponse soit présenté une rédaction manquant de soin et justification. » Le jury décrit exactement la trame attendue : « récurrence, utilisation de la condition d'égalité dans Cauchy–Schwarz et un argument pour justifier que le maximum valait bien 1 ». Ne pas oublier de vérifier $u_l \in V\cap V'$ dans l'hypothèse de récurrence : c'est elle qui rend $(w,w)$ admissible.

## Question 3a

**Stratégie.** L'orthonormalité est acquise par construction ; il reste à compter : famille orthonormée donc libre, de cardinal $p = \dim V$.

**Rédaction.** Par construction (question 1b), $u = (u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$. Toute famille orthonormée est libre (résultat de cours). C'est donc une famille libre de cardinal $p = \dim V$ dans $V$ : c'est une **base orthonormée de $V$**. $\square$

*(Par le même argument, $u'$ est une base orthonormée de $V'$ ; on l'utilisera en 4c et 9b.)*

**Commentaire du correcteur.** « Question beaucoup plus facile » : « il suffisait de justifier que le cardinal de la famille était bien celui de la dimension de $V$ ».

## Question 3b

**Stratégie.** Question difficile, la clé de toute la partie. On exploite le caractère *maximal* de $\langle u_k, u'_k\rangle$ : la perturbation $u_k(t) = \frac{u_k + tu_l}{\|u_k + tu_l\|}$ reste admissible pour le supremum de l'étape $k$, donc $\varphi(t) = \langle u_k(t), u'_k\rangle$ atteint son maximum en $t = 0$, point intérieur de $\mathbb{R}$ : sa dérivée s'y annule, et $\varphi'(0) = \langle u_l, u'_k\rangle$.

**Rédaction.** Soient $k \in [\![1,p-1]\!]$ et $l \in [\![k+1,p]\!]$. Comme $u$ est orthonormée (question 3a), $\|u_k + t u_l\|^2 = 1 + t^2 > 0$ pour tout $t \in \mathbb{R}$, ce qui légitime la définition
$$u_k(t) = \frac{u_k + t u_l}{\sqrt{1+t^2}} \in V.$$
Vérifions que pour tout $t$, le couple $(u_k(t), u'_k)$ est admissible pour le supremum définissant $\langle u_k, u'_k\rangle$ à l'étape $k$ (condition (i) si $k = 1$, condition (ii) sinon) :
- $u_k(t) \in V$, $\|u_k(t)\| = 1$ ;
- pour $j \in [\![1,k-1]\!]$ : $\langle u_k(t), u_j\rangle = \frac{1}{\sqrt{1+t^2}}\big(\langle u_k,u_j\rangle + t \langle u_l, u_j\rangle\big) = 0$ car $u$ est orthonormée et $j < k < l$ ;
- $u'_k$ vérifie ses propres contraintes par construction.

Donc, en posant $c = \langle u_k, u'_k\rangle$ et $s = \langle u_l, u'_k\rangle$ :
$$\forall t \in \mathbb{R}, \qquad \varphi(t) := \langle u_k(t), u'_k\rangle = \frac{c + ts}{\sqrt{1+t^2}} \leqslant c = \varphi(0).$$
La fonction $\varphi$ est dérivable sur $\mathbb{R}$ (quotient de fonctions dérivables à dénominateur non nul) et atteint un maximum en $t = 0$, point intérieur de l'intervalle ouvert $\mathbb{R}$ : d'après la condition nécessaire d'extremum intérieur, $\varphi'(0) = 0$. Or
$$\varphi'(t) = \frac{s(1+t^2) - t(c+ts)}{(1+t^2)^{3/2}}, \qquad \text{donc} \quad \varphi'(0) = s = \langle u_l, u'_k\rangle.$$
Ainsi $\langle u'_k, u_l\rangle = 0$ pour tout $l \in [\![k+1,p]\!]$ ; par bilinéarité du produit scalaire, $u'_k$ est orthogonal à toute combinaison linéaire des $u_l$, $l > k$ :
$$u'_k \in \mathrm{Vect}(u_{k+1},\dots,u_p)^\perp. \qquad \square$$

[Figure : dans le plan $\mathrm{Vect}(u_k, u_l)$, le vecteur unitaire $u_k(t)$ décrit un arc du cercle unité passant par $u_k$ en $t=0$ ; la fonction $t \mapsto \langle u_k(t), u'_k\rangle$ est maximale en $t=0$, ce qui force $u'_k$ à être orthogonal à la direction de déplacement $u_l$.]

**Commentaire du correcteur.** « Question difficile traitée correctement dans peu de copies. » Le jury attendait précisément « un argument d'annulation de la dérivée en un extremum », et déplore que « beaucoup de copies ont cherché à calculer une dérivée, sans avoir réfléchi à l'utilisation qui pourrait en être faite ». La vérification d'admissibilité du couple $(u_k(t), u'_k)$ — qui justifie l'inégalité $\varphi(t) \leqslant \varphi(0)$ — est le cœur de la preuve, pas le calcul.

## Question 3c

**Stratégie.** Combinaison directe : orthogonalité à $u_1,\dots,u_k$ par construction, orthogonalité à $u'_1,\dots,u'_k$ par la question 3b.

**Rédaction.** Soit $k \in [\![1,p-1]\!]$. D'une part, $u_{k+1}$ est orthogonal à $u_1,\dots,u_k$ puisque $u$ est orthonormée (question 3a). D'autre part, pour $j \in [\![1,k]\!]$, la question 3b appliquée au rang $j$ donne $u'_j \in \mathrm{Vect}(u_{j+1},\dots,u_p)^\perp$ ; comme $k+1 \geqslant j+1$, on a $\langle u'_j, u_{k+1}\rangle = 0$. Par bilinéarité, $u_{k+1}$ est orthogonal à tout élément de $\mathrm{Vect}(u_1,\dots,u_k) + \mathrm{Vect}(u'_1,\dots,u'_k)$ :
$$u_{k+1} \in \big(\mathrm{Vect}(u_1,\dots,u_k) + \mathrm{Vect}(u'_1,\dots,u'_k)\big)^\perp. \qquad \square$$

**Commentaire du correcteur.** « Question souvent bien traitée à partir du résultat de la précédente. »

## Question 3d

**Stratégie.** Il faut quatre orthogonalités : $u_k \perp u_j$, $u'_k \perp u'_j$, $u_k \perp u'_j$ et $u'_k \perp u_j$ pour $j \neq k$. Les deux dernières viennent de 3b et de sa version symétrique en échangeant les rôles de $V$ et $V'$, que le jury attendait explicitement.

**Rédaction.** La construction de la question 1b est symétrique en $(V, u)$ et $(V', u')$ : la démonstration de 3b, en perturbant $u'_k$ en $u'_k(t) = \frac{u'_k + t u'_l}{\|u'_k + t u'_l\|} \in V'$ (admissible pour le supremum de l'étape $k$, mêmes vérifications), donne de même
$$\forall k \in [\![1,p-1]\!], \quad u_k \in \mathrm{Vect}(u'_{k+1},\dots,u'_p)^\perp. \tag{3b'}$$
Soient alors $1 \leqslant j < k \leqslant p$. On a :
- $\langle u_j, u_k\rangle = 0$ et $\langle u'_j, u'_k\rangle = 0$ ($u$ et $u'$ orthonormées, question 3a) ;
- $\langle u'_j, u_k\rangle = 0$ par la question 3b au rang $j$ (car $k > j$) ;
- $\langle u_j, u'_k\rangle = 0$ par (3b') au rang $j$ (car $k > j$).

Tout générateur de $W_j = \mathrm{Vect}(u_j, u'_j)$ est donc orthogonal à tout générateur de $W_k = \mathrm{Vect}(u_k, u'_k)$ ; par bilinéarité, $W_j \perp W_k$. Les sous-espaces $W_1,\dots,W_p$ sont **deux à deux orthogonaux**. $\square$

**Commentaire du correcteur.** « Question souvent traitée, mais parfois avec une rédaction insuffisante. Essentiellement, il fallait utiliser les résultats des questions précédentes et la symétrie des rôles de $u_k$ et $u'_k$. » Énoncer et invoquer explicitement la version symétrique (3b') est ce qui manquait aux rédactions incomplètes : la question 3b seule ne donne que deux des quatre orthogonalités.

## Question 4a

**Stratégie.** Il faut établir trois points : $\langle u_k, u'_k\rangle \leqslant 1$ (Cauchy–Schwarz), $\langle u_k, u'_k\rangle \geqslant 0$ (symétrie $a' \mapsto -a'$ de l'ensemble admissible), et la décroissance de la suite $(\langle u_k, u'_k\rangle)_k$ (emboîtement des ensembles admissibles). Le jury signale comme erreur classique l'oubli que les suprema portent sur des vecteurs *de norme 1*.

**Rédaction.** Pour $k \in [\![1,p]\!]$, notons $c_k = \langle u_k, u'_k\rangle$ et $A_k$ l'ensemble (non vide, il contient $(u_k,u'_k)$) des couples admissibles à l'étape $k$ :
$$A_k = \{(a,a') \in V \times V' : \|a\|=\|a'\|=1,\ \langle a, u_l\rangle = \langle a', u'_l\rangle = 0,\ \forall l \in [\![1,k-1]\!]\},$$
de sorte que $c_k = \sup_{(a,a') \in A_k} \langle a,a'\rangle$.

*Majoration.* Pour $(a,a') \in A_k$, Cauchy–Schwarz donne $\langle a,a'\rangle \leqslant \|a\|\,\|a'\| = 1$ (c'est ici que la condition de norme 1 est essentielle) ; donc $c_k \leqslant 1$.

*Positivité.* Les contraintes définissant $A_k$ sont invariantes par $a' \mapsto -a'$ (la norme et les conditions linéaires $\langle a', u'_l\rangle = 0$ le sont). Donc si $(a,a') \in A_k$, alors $(a,-a') \in A_k$, et $c_k \geqslant \max(\langle a,a'\rangle, -\langle a,a'\rangle) \geqslant 0$.

*Décroissance.* Pour $k \in [\![1,p-1]\!]$, les contraintes définissant $A_{k+1}$ contiennent celles de $A_k$ : $A_{k+1} \subset A_k$, donc $c_{k+1} = \sup_{A_{k+1}} \langle a,a'\rangle \leqslant \sup_{A_k}\langle a,a'\rangle = c_k$.

Ainsi $1 \geqslant c_1 \geqslant c_2 \geqslant \dots \geqslant c_p \geqslant 0$. La fonction $\arccos : [-1,1] \to [0,\pi]$ étant une bijection décroissante, on pose $\theta_k = \arccos(c_k)$ : alors $\theta_k \in [0, \pi/2]$ (car $c_k \in [0,1]$), $\cos\theta_k = \langle u_k, u'_k\rangle$, et la décroissance des $c_k$ donne
$$0 \leqslant \theta_1 \leqslant \dots \leqslant \theta_p \leqslant \pi/2. \qquad \square$$

**Commentaire du correcteur.** « Question souvent traitée. Il fallait soigneusement justifier que les produits scalaires étaient positifs, en utilisant à bon escient la définition des familles $u_k, u'_k$. Une erreur classique a été d'oublier que la propriété les caractérisant était définie sur des familles de vecteurs de norme 1 » — sans la norme 1, ni la majoration par 1 ni l'argument de symétrie ne fonctionnent tels quels.

## Question 4b

**Stratégie.** La question 3d rend la matrice $\mathrm{Gram}(u,u')$ diagonale.

**Rédaction.** Pour $k \neq l$, $u_k \in W_k$ et $u'_l \in W_l$ avec $W_k \perp W_l$ (question 3d), donc $\mathrm{Gram}(u,u')_{k,l} = \langle u_k, u'_l\rangle = 0$. La matrice $\mathrm{Gram}(u,u')$ est donc diagonale, de coefficients diagonaux $\langle u_k, u'_k\rangle = \cos\theta_k$ (question 4a). D'où
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k. \qquad \square$$

**Commentaire du correcteur.** « Question facile souvent bien traitée. »

## Question 4c

**Stratégie.** Produit de réels de $[0,1]$, donc $\leqslant 1$ ; le cas d'égalité force $\cos\theta_k = 1$ pour tout $k$, donc $u_k = u'_k$ (cas d'égalité de Cauchy–Schwarz), donc $V = V'$. La réciproque utilise la question 2.

**Rédaction.** Chaque $\cos\theta_k$ appartient à $[0,1]$ (question 4a), donc
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k \leqslant 1.$$

*Cas d'égalité (sens direct).* Si le produit vaut $1$, chaque facteur de $[0,1]$ vaut $1$ : $\langle u_k, u'_k\rangle = 1 = \|u_k\|\,\|u'_k\|$ pour tout $k$. Comme à la question 2 (cas d'égalité de Cauchy–Schwarz avec vecteurs unitaires), $u_k = u'_k$ pour tout $k$. Alors, $u$ étant une base de $V$ et $u'$ une base de $V'$ (question 3a et sa version symétrique), $V = \mathrm{Vect}(u) = \mathrm{Vect}(u') = V'$.

*Réciproque.* Si $V = V'$, alors $\dim(V\cap V') = p$ et la question 2 donne $u_k = u'_k$ pour tout $k \in [\![1,p]\!]$, d'où $\cos\theta_k = \|u_k\|^2 = 1$ et $\det(\mathrm{Gram}(u,u')) = 1$.

**Conclusion : $\det(\mathrm{Gram}(u,u')) \leqslant 1$, avec égalité si et seulement si $V = V'$.** $\square$

**Commentaire du correcteur.** « Question assez souvent bien traitée qui ne présentait pas de difficulté particulière si on se rappelait des questions précédentes ou de la condition d'égalité dans l'inégalité de Cauchy–Schwarz. » Les deux sens de l'équivalence doivent apparaître.

---

# Partie II

Pour $e \in E^p$, on pose $\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u))$.

## Question 5a

**Stratégie.** L'énoncé rappelle $[x_1,\dots,x_p] = \det((x_1|\cdots|x_p))$ : on s'appuie sur les propriétés de cours du déterminant (forme $p$-linéaire alternée des colonnes), en vérifiant qu'elles correspondent exactement à la définition de l'énoncé.

**Rédaction.** D'après l'énoncé, $[x_1,\dots,x_p] = \det((x_1|\cdots|x_p))$ où $\det$ est le déterminant usuel sur $\mathcal{M}_p(\mathbb{R})$.

*Multilinéarité.* Le déterminant est une forme $p$-linéaire des colonnes de la matrice (cours) : pour tout $i$, à $x_1,\dots,x_{i-1},x_{i+1},\dots,x_p$ fixés, $y \mapsto [x_1,\dots,x_{i-1},y,x_{i+1},\dots,x_p]$ est linéaire de $\mathbb{R}^p$ dans $\mathbb{R}$.

*Caractère alterné au sens de l'énoncé.* Pour $\sigma \in \mathfrak{S}_p$ et $u = (x_1,\dots,x_p)$, on a $u\cdot\sigma = (x_{\sigma(1)},\dots,x_{\sigma(p)})$ et, par la propriété de cours du déterminant sous permutation des colonnes,
$$[x_{\sigma(1)},\dots,x_{\sigma(p)}] = \det\big((x_{\sigma(1)}|\cdots|x_{\sigma(p)})\big) = \varepsilon(\sigma)\det\big((x_1|\cdots|x_p)\big) = \varepsilon(\sigma)\,[x_1,\dots,x_p].$$
Les deux conditions de la définition de l'énoncé sont vérifiées : $(x_1,\dots,x_p) \mapsto [x_1,\dots,x_p] \in \mathcal{A}_p(\mathbb{R}^p,\mathbb{R})$. $\square$

**Commentaire du correcteur.** « Question traitée par quasiment toutes les copies mais pas toujours soigneusement rédigée. » Le jury accepte l'interprétation en termes de déterminant ; sinon, « il fallait utiliser les définitions précises de multilinéarité et d'alterné données dans l'énoncé », et il signale « des erreurs récurrentes malheureuses dans l'écriture de l'action d'une permutation sur les coefficients » des sommes. Toute caractérisation alternative du caractère alterné (annulation sur les familles à répétition, etc.) devait être *justifiée*.

## Question 5b

**Stratégie.** Composer la linéarité de $f$ avec la $p$-linéarité alternée du crochet (question 5a). Le jury exige que l'on montre *où* la linéarité de $f$ intervient.

**Rédaction.** *Linéarité partielle.* Soient $i \in [\![1,p]\!]$ et $u_1,\dots,u_{i-1},u_{i+1},\dots,u_p \in F$ fixés. Pour $y, z \in F$ et $\lambda \in \mathbb{R}$ :
$$g(u_1,\dots,\lambda y + z,\dots,u_p) = [f(u_1),\dots, f(\lambda y + z),\dots,f(u_p)] = [f(u_1),\dots, \lambda f(y) + f(z),\dots,f(u_p)],$$
**par linéarité de $f$** ; puis, par linéarité du crochet en sa $i$-ième variable (question 5a), cette quantité vaut $\lambda\, g(u_1,\dots,y,\dots,u_p) + g(u_1,\dots,z,\dots,u_p)$.

*Caractère alterné.* Pour $u = (u_1,\dots,u_p) \in F^p$ et $\sigma \in \mathfrak{S}_p$ :
$$g(u\cdot\sigma) = [f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})] = [(f(u_1),\dots,f(u_p))\cdot\sigma\,] = \varepsilon(\sigma)\,[f(u_1),\dots,f(u_p)] = \varepsilon(\sigma)\,g(u),$$
d'après la question 5a. Donc $g \in \mathcal{A}_p(F,\mathbb{R})$. $\square$

**Commentaire du correcteur.** « Question souvent bien traitée. Il fallait cependant faire apparaître clairement où la linéarité de $f$ intervenait dans la réponse. »

## Question 6a

**Stratégie.** Appliquer la question 5b avec $F = E$ et $f : x \mapsto (\langle e_i, x\rangle)_{1\leqslant i \leqslant p}$, après avoir identifié les colonnes de $\mathrm{Gram}(e,u)$. Le jury demandait d'« écrire précisément quelles applications $f$ et $g$ on utilisait ».

**Rédaction.** Fixons $e = (e_1,\dots,e_p) \in E^p$ et posons
$$f : E \to \mathbb{R}^p, \qquad f(x) = \big(\langle e_1, x\rangle, \dots, \langle e_p, x\rangle\big).$$
L'application $f$ est linéaire par linéarité du produit scalaire en sa seconde variable. Pour $u = (u_1,\dots,u_p) \in E^p$, la $j$-ième colonne de $\mathrm{Gram}(e,u)$ est $\big(\langle e_i, u_j\rangle\big)_{1\leqslant i\leqslant p} = f(u_j)$, donc
$$\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u)) = [f(u_1),\dots,f(u_p)].$$
D'après la **question 5b** (appliquée à $F = E$ et à cette application linéaire $f$), $\Omega_p(e) \in \mathcal{A}_p(E,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le jury validait deux voies : « refaire un raisonnement similaire aux questions précédentes, soit utiliser la précédente à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait ». C'est cette précision qui était notée.

## Question 6b

**Stratégie.** Symétrie du produit scalaire **et** invariance du déterminant par transposition : le jury souligne que la symétrie seule « n'était en rien suffisante ».

**Rédaction.** Pour tous $i,j \in [\![1,p]\!]$, par symétrie du produit scalaire,
$$\mathrm{Gram}(u,e)_{i,j} = \langle u_i, e_j\rangle = \langle e_j, u_i\rangle = \mathrm{Gram}(e,u)_{j,i},$$
c'est-à-dire $\mathrm{Gram}(u,e) = {}^t\mathrm{Gram}(e,u)$. Comme $\det({}^tM) = \det(M)$ pour toute $M \in \mathcal{M}_p(\mathbb{R})$ (cours), on obtient
$$\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u)) = \det(\mathrm{Gram}(u,e)) = \Omega_p(u)(e). \qquad \square$$

**Commentaire du correcteur.** « La symétrie du produit scalaire était un des arguments mais n'était en rien suffisant. Il fallait utiliser que le déterminant d'une matrice est égal à celui de sa transposée. »

## Question 6c

**Stratégie.** La difficulté est conceptuelle : il s'agit de montrer que l'application $e \mapsto \Omega_p(e)$, *à valeurs dans l'espace vectoriel $\mathcal{A}_p(E,\mathbb{R})$*, est elle-même $p$-linéaire alternée. La symétrie $\Omega_p(e)(u) = \Omega_p(u)(e)$ (question 6b) permet de transférer les propriétés de la question 6a : on vérifie les égalités de formes en les évaluant en tout $u$.

**Rédaction.** D'après la question 6a, $\Omega_p$ est bien à valeurs dans $\mathcal{A}_p(E,\mathbb{R})$, qui est un $\mathbb{R}$-espace vectoriel.

*Linéarité partielle.* Soient $i \in [\![1,p]\!]$, $e_1,\dots,e_{i-1},e_{i+1},\dots,e_p \in E$ fixés, $y,z \in E$, $\lambda \in \mathbb{R}$. Pour **tout** $u \in E^p$, en utilisant la question 6b puis le fait que $\Omega_p(u) \in \mathcal{A}_p(E,\mathbb{R})$ (question 6a), donc est linéaire en sa $i$-ième variable :
$$\Omega_p(e_1,\dots,\lambda y + z,\dots,e_p)(u) = \Omega_p(u)(e_1,\dots,\lambda y+z,\dots,e_p) = \lambda\,\Omega_p(u)(\dots,y,\dots) + \Omega_p(u)(\dots,z,\dots)$$
$$= \big(\lambda\,\Omega_p(e_1,\dots,y,\dots,e_p) + \Omega_p(e_1,\dots,z,\dots,e_p)\big)(u),$$
en réutilisant la question 6b. Deux éléments de $\mathcal{A}_p(E,\mathbb{R})$ qui coïncident en tout $u \in E^p$ sont égaux : la linéarité partielle est établie.

*Caractère alterné.* Pour $e \in E^p$, $\sigma \in \mathfrak{S}_p$ et tout $u \in E^p$, par la question 6b et le caractère alterné de $\Omega_p(u)$ (question 6a) :
$$\Omega_p(e\cdot\sigma)(u) = \Omega_p(u)(e\cdot\sigma) = \varepsilon(\sigma)\,\Omega_p(u)(e) = \varepsilon(\sigma)\,\Omega_p(e)(u),$$
d'où $\Omega_p(e\cdot\sigma) = \varepsilon(\sigma)\,\Omega_p(e)$. Conclusion : $\Omega_p \in \mathcal{A}_p\big(E, \mathcal{A}_p(E,\mathbb{R})\big)$. $\square$

**Commentaire du correcteur.** « La difficulté reposait sur le fait que l'on regardait une application à valeurs dans l'espace des formes multilinéaires alternées, dont on voulait montrer qu'elle était elle-même alternée et multilinéaire. Ce qui pouvait se vérifier, une fois le problème clairement posé, en utilisant les deux questions précédentes. » Le réflexe à acquérir : prouver une égalité de *formes* en les évaluant en un argument arbitraire.

## Question 7a

**Stratégie.** Piège signalé par le jury : $M$ n'est **pas** supposée inversible, ce qui interdit tout argument de « matrice de passage ». La voie sûre : montrer que $\mathrm{Gram}(e',u) = M\,\mathrm{Gram}(e,u)$ et utiliser la multiplicativité du déterminant.

**Rédaction.** Soit $u \in E^p$ quelconque. Pour tous $i,j$, par linéarité du produit scalaire :
$$\mathrm{Gram}(e',u)_{i,j} = \langle e'_i, u_j\rangle = \Big\langle \sum_{k=1}^p M_{ik}e_k,\ u_j\Big\rangle = \sum_{k=1}^p M_{ik}\,\langle e_k, u_j\rangle = \big(M\,\mathrm{Gram}(e,u)\big)_{i,j}.$$
Donc $\mathrm{Gram}(e',u) = M\,\mathrm{Gram}(e,u)$, et par multiplicativité du déterminant :
$$\Omega_p(e')(u) = \det(M)\det(\mathrm{Gram}(e,u)) = \det(M)\,\Omega_p(e)(u).$$
Ceci valant pour tout $u \in E^p$ : $\boxed{\Omega_p(e') = \det(M)\,\Omega_p(e)}$. $\square$

**Commentaire du correcteur.** « Question qui nécessitait de faire attention à l'énoncé pour éviter de se tromper. La matrice était à coefficients réels, mais l'espace vectoriel $E$ quelconque et la matrice pas nécessairement inversible, ce qui rendait les arguments de matrice de passage délicats, et possiblement faux. » Le calcul matriciel direct ci-dessus évite tout l'écueil.

## Question 7b

**Stratégie.** Équivalence par double implication. Si $e$ est liée, une ligne de $\mathrm{Gram}(e,u)$ est combinaison des autres pour tout $u$. Si $e$ est libre, on introduit (méthode indiquée par le jury) une base orthonormée $b$ de $\mathrm{Vect}(e)$ — qui existe car $\mathrm{Vect}(e)$ est de dimension $p$, **pas nécessairement égale à $d$** — et on applique 7a.

**Rédaction.** *Si $e$ est liée, $\Omega_p(e) = 0$.* Il existe $i_0$ et des scalaires $(\lambda_j)_{j\neq i_0}$ tels que $e_{i_0} = \sum_{j\neq i_0}\lambda_j e_j$. Pour tout $u \in E^p$, la ligne $i_0$ de $\mathrm{Gram}(e,u)$ vaut alors $\sum_{j\neq i_0}\lambda_j \times (\text{ligne } j)$ par linéarité du produit scalaire : les lignes sont liées, donc $\det(\mathrm{Gram}(e,u)) = 0$. Ainsi $\Omega_p(e) = 0$.

*Si $e$ est libre, $\Omega_p(e) \neq 0$.* Le sous-espace $\mathrm{Vect}(e)$ est de dimension $p$ ; le procédé d'orthonormalisation de Gram–Schmidt fournit une base orthonormée $b = (b_1,\dots,b_p)$ de $\mathrm{Vect}(e)$. Comme $e$ et $b$ sont deux bases de $\mathrm{Vect}(e)$, il existe $M \in \mathcal{M}_p(\mathbb{R})$ **inversible** telle que $e_i = \sum_j M_{ij}b_j$ pour tout $i$. D'après la **question 7a**, $\Omega_p(e) = \det(M)\,\Omega_p(b)$ avec $\det(M) \neq 0$. Or
$$\Omega_p(b)(b) = \det(\mathrm{Gram}(b,b)) = \det(I_p) = 1 \neq 0,$$
donc $\Omega_p(b) \neq 0$, et $\Omega_p(e) = \det(M)\,\Omega_p(b) \neq 0$.

Par contraposée des deux implications : $\Omega_p(e) \neq 0 \iff e$ libre. $\square$

**Commentaire du correcteur.** « Traitée dans une bonne moitié des copies mais pas toujours parfaitement. Il fallait notamment faire attention que $p$ n'était pas nécessairement égal à $n$ » (la dimension de $E$) : la base orthonormée est une base de $\mathrm{Vect}(e)$, pas de $E$. La méthode ci-dessus est exactement celle décrite par le rapport.

## Question 7c

**Stratégie.** Cas dégénéré (famille liée) puis cas libre via le calcul de la question 7b : on obtient $\Omega_p(e)(e) = \det(M)^2$.

**Rédaction.** Si $e$ est liée, $\Omega_p(e) = 0$ (question 7b) et $\Omega_p(e)(e) = 0 \geqslant 0$.

Si $e$ est libre, reprenons $b$ et $M$ inversible comme à la question 7b : $\Omega_p(e) = \det(M)\,\Omega_p(b)$. Alors, en utilisant la **question 6b** puis de nouveau 7a :
$$\Omega_p(e)(e) = \det(M)\,\Omega_p(b)(e) = \det(M)\,\Omega_p(e)(b) = \det(M)^2\,\Omega_p(b)(b) = \det(M)^2 > 0.$$
Dans tous les cas, $\Omega_p(e)(e) \geqslant 0$ — **avec stricte positivité si $e$ est libre**, fait que nous réutiliserons (8c, 13a). $\square$

**Commentaire du correcteur.** « Question régulièrement bien traitée. » Le sous-produit « $\Omega_p(e)(e) > 0$ si $e$ libre » vaut la peine d'être énoncé : il sert plusieurs fois ensuite.

## Question 8a

**Stratégie.** Calcul immédiat : la matrice de Gram d'une famille orthonormée est l'identité.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b) = I_p$, donc $\mathrm{vol}_p(b) = \big(\det I_p\big)^{1/2} = \boxed{1}$. $\square$

**Commentaire du correcteur.** « Question très facile qui n'était pas sans rappeler la question 4b. »

## Question 8b

**Stratégie.** Décomposer $e_1 = \mathrm{pr}(e_1) + w$ avec $w \in F := \mathrm{Vect}(e_2,\dots,e_p)$, puis remplacer $e_1$ par $\mathrm{pr}(e_1)$ dans les *deux* arguments de $\Omega_p$, grâce à la multilinéarité (6a, 6c) et à la nullité sur les familles liées (7b). La matrice de Gram devient alors diagonale par blocs.

**Rédaction.** Notons $F = \mathrm{Vect}(e_2,\dots,e_p)$, de sorte que $\mathrm{pr}$ est la projection orthogonale sur $F^\perp$. Écrivons $e_1 = \mathrm{pr}(e_1) + w$ avec $w \in F$ (décomposition $E = F^\perp \oplus F$). Posons $\tilde e = (\mathrm{pr}(e_1), e_2,\dots,e_p)$.

La famille $(w, e_2, \dots, e_p)$ est liée car $w \in F$ ; donc, d'après la **question 7b**, $\Omega_p\big((w,e_2,\dots,e_p)\big) = 0$. Par linéarité de $\Omega_p$ en sa première variable (**question 6c**) :
$$\Omega_p(e) = \Omega_p(\tilde e) + \Omega_p\big((w,e_2,\dots,e_p)\big) = \Omega_p(\tilde e).$$
De même, par linéarité de $\Omega_p(\tilde e)$ en sa première variable (**question 6a**) et par la **question 6b** :
$$\Omega_p(\tilde e)(e) = \Omega_p(\tilde e)(\tilde e) + \Omega_p(\tilde e)\big((w,e_2,\dots,e_p)\big) = \Omega_p(\tilde e)(\tilde e) + \underbrace{\Omega_p\big((w,e_2,\dots,e_p)\big)}_{=\,0}(\tilde e) = \Omega_p(\tilde e)(\tilde e).$$
D'où $\Omega_p(e)(e) = \Omega_p(\tilde e)(\tilde e) = \det(\mathrm{Gram}(\tilde e,\tilde e))$. Or $\mathrm{pr}(e_1) \in F^\perp$ donc $\langle \mathrm{pr}(e_1), e_j\rangle = 0$ pour $j \geqslant 2$ : la première ligne et la première colonne de $\mathrm{Gram}(\tilde e,\tilde e)$ sont $\big(\|\mathrm{pr}(e_1)\|^2, 0, \dots, 0\big)$. En développant par rapport à la première ligne :
$$\Omega_p(e)(e) = \|\mathrm{pr}(e_1)\|^2 \det\big(\mathrm{Gram}(e_2^p, e_2^p)\big) = \|\mathrm{pr}(e_1)\|^2\, \mathrm{vol}_{p-1}(e_2^p)^2.$$
Les deux membres étant positifs (question 7c), on prend la racine carrée :
$$\mathrm{vol}_p(e) = \|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p). \qquad \square$$

**Commentaire du correcteur.** « Question plus difficile et peu souvent bien rédigée. » Le rapport décrit la méthode : « écrire soigneusement la décomposition du projeté orthogonal de $e_1$ », puis utiliser « la linéarité du produit mixte par rapport à sa première colonne et que le caractère alterné impliquait que si une colonne était combinaison linéaire des autres, ce produit mixte était nul ». La substitution doit être faite *dans les deux arguments*, en citant 6a, 6b, 6c et 7b.

## Question 8c

**Stratégie.** Inégalité de Hadamard par récurrence sur $p$, en utilisant 8b et $\|\mathrm{pr}(e_1)\| \leqslant \|e_1\|$ (Pythagore). Le jury exige de « préciser soigneusement les cas d'égalité » : on les propage dans la récurrence en notant que tous les facteurs sont strictement positifs.

**Rédaction.** Montrons par récurrence sur $p \geqslant 1$ : pour toute famille **libre** $e = (e_1,\dots,e_p)$, $\mathrm{vol}_p(e) \leqslant \prod_{i=1}^p \|e_i\|$, avec égalité si et seulement si les $e_i$ sont deux à deux orthogonaux.

*Initialisation ($p=1$).* $\mathrm{vol}_1(e) = \sqrt{\langle e_1,e_1\rangle} = \|e_1\|$ : égalité, et la condition d'orthogonalité deux à deux est vide donc vérifiée.

*Hérédité.* Soit $p \geqslant 2$, supposons le résultat au rang $p-1$, et soit $e$ libre. Avec les notations de la question 8b, écrivons $e_1 = \mathrm{pr}(e_1) + w$, $w \in F$, somme orthogonale ; le théorème de Pythagore donne
$$\|e_1\|^2 = \|\mathrm{pr}(e_1)\|^2 + \|w\|^2, \quad \text{donc} \quad \|\mathrm{pr}(e_1)\| \leqslant \|e_1\|. \tag{$*$}$$
La sous-famille $e_2^p$ est libre (sous-famille d'une famille libre) ; par hypothèse de récurrence et par la **question 8b** :
$$\mathrm{vol}_p(e) = \|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p) \leqslant \|e_1\| \prod_{i=2}^p \|e_i\|.$$

*Cas d'égalité.* Comme $e$ est libre, $\mathrm{vol}_{p-1}(e_2^p) > 0$ (question 7c, stricte positivité pour une famille libre) et $\|e_i\| > 0$ pour tout $i$. L'égalité $\mathrm{vol}_p(e) = \prod \|e_i\|$ équivaut donc à la conjonction :
$$\|\mathrm{pr}(e_1)\| = \|e_1\| \quad \text{et} \quad \mathrm{vol}_{p-1}(e_2^p) = \prod_{i=2}^p\|e_i\|.$$
Par $(*)$, la première condition équivaut à $w = 0$, c'est-à-dire $e_1 \in F^\perp$, c'est-à-dire $e_1 \perp e_j$ pour tout $j \geqslant 2$. Par hypothèse de récurrence, la seconde équivaut à : $e_2,\dots,e_p$ deux à deux orthogonaux. La conjonction équivaut donc à : $e_1,\dots,e_p$ deux à deux orthogonaux, ce qui achève la récurrence. $\square$

**Commentaire du correcteur.** « Question qui pouvait se résoudre par une récurrence et nécessitait de préciser soigneusement les cas d'égalité. » Le point délicat : pour propager l'équivalence dans le cas d'égalité, il faut la stricte positivité de $\mathrm{vol}_{p-1}(e_2^p)$ et des normes — d'où l'intérêt d'avoir noté en 7c que $\Omega_p(e)(e) > 0$ pour $e$ libre.

## Question 9a

**Stratégie.** Même calcul qu'en 7c : exprimer $\Omega_p(e)$ en fonction de $\Omega_p(b)$ via 7a (en gérant la transposition due à la convention de la matrice de passage), puis évaluer en $e$.

**Rédaction.** La relation $e_j = \sum_{i=1}^p (P^e_b)_{ij} b_i$ se réécrit $e_i = \sum_{j=1}^p ({}^tP^e_b)_{ij}\, b_j$ : c'est la situation de la **question 7a** avec $M = {}^tP^e_b$, d'où
$$\Omega_p(e) = \det({}^tP^e_b)\,\Omega_p(b) = \det(P^e_b)\,\Omega_p(b).$$
En évaluant en $e$ et en utilisant la **question 6b** puis de nouveau la relation ci-dessus :
$$\Omega_p(e)(e) = \det(P^e_b)\,\Omega_p(b)(e) = \det(P^e_b)\,\Omega_p(e)(b) = \det(P^e_b)^2\,\Omega_p(b)(b) = \det(P^e_b)^2,$$
car $\Omega_p(b)(b) = \det(I_p) = 1$ ($b$ orthonormée). Donc
$$\mathrm{vol}_p(e) = \sqrt{\det(P^e_b)^2} = |\det(P^e_b)|. \qquad \square$$

**Commentaire du correcteur.** « Question traitée dans un nombre significatif de copies, et souvent bien. Cette question pouvait se faire d'une manière analogue à la question 7c. » Attention au sens de la convention $e_j = \sum_i (P^e_b)_{ij} b_i$ : la transposition n'affecte pas le déterminant, mais doit être signalée.

## Question 9b

**Stratégie.** Cas dégénérés d'abord (famille liée : tout est nul d'un côté, positif de l'autre). Dans le cas libre, c'est exactement la synthèse voulue par l'énoncé : on exprime $e$ et $e'$ dans les bases $u$ et $u'$ de la **partie I** appliquée à $V = \mathrm{Vect}(e)$, $V' = \mathrm{Vect}(e')$ ; la matrice $\mathrm{Gram}(e,e')$ se factorise, et $|\det \mathrm{Gram}(u,u')| = \prod\cos\theta_k \leqslant 1$ (questions 4b–4c) conclut.

**Rédaction.** *Cas où $e$ ou $e'$ est liée.* Si $e$ est liée, $\Omega_p(e) = 0$ (question 7b), donc $|\Omega_p(e)(e')| = 0$ ; si $e'$ est liée, $\Omega_p(e)(e') = \Omega_p(e')(e) = 0$ (questions 6b puis 7b). Dans les deux cas le membre de gauche est nul, et le membre de droite est positif ($\mathrm{vol}_p \geqslant 0$ par la question 7c) : l'inégalité est vraie.

*Cas où $e$ et $e'$ sont libres.* Posons $V = \mathrm{Vect}(e)$ et $V' = \mathrm{Vect}(e')$, sous-espaces de dimension $p$. Appliquons-leur la **partie I** : on dispose de familles $u$ et $u'$ qui sont des bases orthonormées de $V$ et $V'$ respectivement (question 3a et sa version symétrique), avec, par les **questions 4b et 4c**,
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k \in [0,1]. \tag{$\star$}$$
Écrivons $e_j = \sum_i P_{ij}u_i$ et $e'_j = \sum_i P'_{ij}u'_i$ ($P, P'$ inversibles). Par la **question 9a**, $\mathrm{vol}_p(e) = |\det P|$ et $\mathrm{vol}_p(e') = |\det P'|$. Par bilinéarité du produit scalaire :
$$\mathrm{Gram}(e,e')_{i,j} = \Big\langle \sum_k P_{ki}u_k,\ \sum_l P'_{lj}u'_l\Big\rangle = \sum_{k,l} P_{ki}\,\mathrm{Gram}(u,u')_{k,l}\,P'_{lj},$$
soit $\mathrm{Gram}(e,e') = {}^tP\,\mathrm{Gram}(u,u')\,P'$. En prenant les déterminants et en utilisant $(\star)$ :
$$|\Omega_p(e)(e')| = |\det P|\cdot|\det P'|\cdot \prod_{k=1}^p\cos\theta_k \leqslant |\det P|\,|\det P'| = \mathrm{vol}_p(e)\,\mathrm{vol}_p(e'). \qquad \square$$

**Commentaire du correcteur.** « Question peu traitée et dont la rédaction a de plus été fréquemment insuffisante. » Le rapport décrit la voie suivie ici : « distinguer le cas d'une famille non libre en utilisant 7b » puis, pour le cas général, « des bases orthonormales des sous-espaces engendrés, un argument similaire à 7a et la fin de la partie 1 pour majorer ». C'est une inégalité de type Cauchy–Schwarz pour $\Omega_p$ — elle préfigure la question 11.

---

# Partie III

Soient $e = (e_1,\dots,e_d)$ une base orthonormée de $E$, $1 \leqslant p \leqslant d$, et $\mathcal{I}_p$ l'ensemble des $p$-uplets strictement croissants de $[\![1,d]\!]$.

## Question 10a

**Stratégie.** Question peu traitée, exigeant la « justification combinatoire précise » réclamée par le jury : on développe $\omega(u)$ par multilinéarité sur la base $e$, on élimine les uplets à répétition grâce au caractère alterné, on regroupe les uplets d'indices distincts par leur réarrangement croissant, et on reconnaît la formule de Leibniz pour $\det(\mathrm{Gram}(e_\alpha, u))$.

**Rédaction.** *Lemme préliminaire.* Si $f \in \mathcal{A}_p(F,G)$ et si $u \in F^p$ a deux composantes égales, $u_i = u_j$ ($i\neq j$), alors $f(u) = 0$. En effet, pour la transposition $\tau = (i\ j)$, on a $u\cdot\tau = u$, donc $f(u) = f(u\cdot\tau) = \varepsilon(\tau)f(u) = -f(u)$, d'où $f(u) = 0$. *(Cette propriété n'est pas la définition de l'énoncé : on la démontre.)*

Soient $\omega \in \mathcal{A}_p(E,\mathbb{R})$ et $u = (u_1,\dots,u_p) \in E^p$. Comme $e$ est une base orthonormée de $E$, $u_j = \sum_{i=1}^d \langle e_i, u_j\rangle\, e_i$. Par $p$-linéarité de $\omega$ :
$$\omega(u) = \sum_{(i_1,\dots,i_p) \in [\![1,d]\!]^p} \Big(\prod_{j=1}^p \langle e_{i_j}, u_j\rangle\Big)\, \omega(e_{i_1},\dots,e_{i_p}).$$
Par le lemme, les termes dont le uplet $(i_1,\dots,i_p)$ comporte une répétition sont nuls. Tout uplet $(i_1,\dots,i_p)$ d'indices **deux à deux distincts** s'écrit de manière unique $i_j = \alpha_{\sigma(j)}$ où $\alpha = (\alpha_1 < \dots < \alpha_p) \in \mathcal{I}_p$ est le réarrangement croissant et $\sigma \in \mathfrak{S}_p$ : l'application $(\alpha,\sigma) \mapsto (\alpha_{\sigma(1)},\dots,\alpha_{\sigma(p)})$ est une bijection de $\mathcal{I}_p \times \mathfrak{S}_p$ sur l'ensemble des uplets injectifs. Avec $(e_\alpha)\cdot\sigma = (e_{\alpha_{\sigma(j)}})_{1\leqslant j\leqslant p}$ et le caractère alterné de $\omega$ :
$$\omega(u) = \sum_{\alpha \in \mathcal{I}_p}\sum_{\sigma\in\mathfrak{S}_p} \Big(\prod_{j=1}^p \langle e_{\alpha_{\sigma(j)}}, u_j\rangle\Big)\, \varepsilon(\sigma)\,\omega(e_\alpha).$$
Or, par la **formule de Leibniz** appliquée à la matrice $\mathrm{Gram}(e_\alpha, u)$ de coefficient $(k,j)$ égal à $\langle e_{\alpha_k}, u_j\rangle$ :
$$\Omega_p(e_\alpha)(u) = \det(\mathrm{Gram}(e_\alpha,u)) = \sum_{\sigma\in\mathfrak{S}_p}\varepsilon(\sigma)\prod_{j=1}^p \langle e_{\alpha_{\sigma(j)}}, u_j\rangle.$$
En reportant : $\omega(u) = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)(u)$ pour tout $u \in E^p$, c'est-à-dire
$$\omega = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha). \qquad \square$$

**Commentaire du correcteur.** « Question peu traitée. Elle nécessitait, à partir de la formule définissant $\omega(u)$, une justification combinatoire précise utilisant le caractère alterné pour vérifier que l'ensemble d'indexation était bien $\mathcal{I}_p$. » Les deux points notés : la démonstration (et non l'invocation) de l'annulation sur les familles à répétition, et la bijection $(\alpha,\sigma) \leftrightarrow$ uplet injectif.

## Question 10b

**Stratégie.** Le calcul-clé est $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$ : si $\alpha \neq \beta$, une colonne de $\mathrm{Gram}(e_\alpha,e_\beta)$ est nulle (le point « subtil » du rapport). Avec 10a, on obtient produit scalaire, base orthonormée et dimension.

**Rédaction.** *Calcul de $\Omega_p(e_\alpha)(e_\beta)$ pour $\alpha,\beta \in \mathcal{I}_p$.* On a $\mathrm{Gram}(e_\alpha,e_\beta)_{k,j} = \langle e_{\alpha_k}, e_{\beta_j}\rangle = \delta_{\alpha_k,\beta_j}$ ($e$ orthonormée). Si $\alpha = \beta$, c'est $I_p$, de déterminant $1$. Si $\alpha \neq \beta$ : les ensembles $\{\alpha_1,\dots,\alpha_p\}$ et $\{\beta_1,\dots,\beta_p\}$, de même cardinal $p$, sont distincts (deux $p$-uplets strictement croissants égaux en tant qu'ensembles sont égaux), donc il existe $j_0$ avec $\beta_{j_0} \notin \{\alpha_1,\dots,\alpha_p\}$ : la colonne $j_0$ de $\mathrm{Gram}(e_\alpha,e_\beta)$ est nulle et le déterminant est nul. Donc
$$\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}. \tag{$\dagger$}$$

*Produit scalaire.* La formule (1) définit une application bilinéaire (chaque $\omega \mapsto \omega(e_\alpha)$ est linéaire) et symétrique. Positivité : $\langle\omega,\omega\rangle = \sum_\alpha \omega(e_\alpha)^2 \geqslant 0$. Caractère défini : si $\langle\omega,\omega\rangle = 0$, alors $\omega(e_\alpha) = 0$ pour tout $\alpha \in \mathcal{I}_p$, et la **question 10a** donne $\omega = 0$. C'est donc un produit scalaire sur $\mathcal{A}_p(E,\mathbb{R})$.

*Base orthonormée et dimension.* Par $(\dagger)$ : $\langle \Omega_p(e_\alpha), \Omega_p(e_\beta)\rangle = \sum_{\gamma\in\mathcal{I}_p} \delta_{\alpha\gamma}\delta_{\beta\gamma} = \delta_{\alpha\beta}$ : la famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ est orthonormée, donc libre ; elle est génératrice par la **question 10a**. C'est donc une base orthonormée de $\mathcal{A}_p(E,\mathbb{R})$, et
$$\dim \mathcal{A}_p(E,\mathbb{R}) = \mathrm{Card}(\mathcal{I}_p) = \binom{d}{p},$$
car $\mathcal{I}_p$ est en bijection avec l'ensemble des parties à $p$ éléments de $[\![1,d]\!]$ (un $p$-uplet strictement croissant est déterminé par son ensemble de valeurs). $\square$

**Commentaire du correcteur.** « Question souvent traitée sans difficulté majeure autre qu'avoir assimilé les notations… Le point le plus subtil était sans doute de remarquer que si $\alpha\neq\beta$, l'une au moins des colonnes de la matrice $\mathrm{Gram}(e_\alpha,e_\beta)$ était nulle. » Le jury ajoute : « le cardinal de $\mathcal{I}_p$ n'a pas toujours été calculé correctement » — c'est $\binom{d}{p}$, pas $\binom{d}{p}p!$.

## Question 10c

**Stratégie.** Pour $p = d-1$, un élément de $\mathcal{I}_{d-1}$ est déterminé par l'unique indice manquant : on envoie la base orthonormée $(\Omega_{d-1}(e_\alpha))_\alpha$ sur la base orthonormée $(e_i)_i$ de $E$, et une application linéaire envoyant une base orthonormée sur une base orthonormée préserve le produit scalaire.

**Rédaction.** Pour $i \in [\![1,d]\!]$, notons $\alpha^{(i)} = (1,\dots,i-1,i+1,\dots,d) \in \mathcal{I}_{d-1}$ : l'application $i \mapsto \alpha^{(i)}$ est une bijection de $[\![1,d]\!]$ sur $\mathcal{I}_{d-1}$ (un $(d-1)$-uplet strictement croissant de $[\![1,d]\!]$ est déterminé par son unique indice manquant). On a donc $\dim\mathcal{A}_{d-1}(E,\mathbb{R}) = \binom{d}{d-1} = d = \dim E$ (question 10b).

Définissons $\Phi : \mathcal{A}_{d-1}(E,\mathbb{R}) \to E$ comme l'unique application linéaire telle que
$$\Phi\big(\Omega_{d-1}(e_{\alpha^{(i)}})\big) = e_i \quad \text{pour tout } i \in [\![1,d]\!]$$
(licite : on prescrit l'image de la base $(\Omega_{d-1}(e_\alpha))_\alpha$, question 10b). $\Phi$ envoie une base sur la base $(e_i)$ de $E$, donc est un isomorphisme. Vérifions qu'elle préserve le produit scalaire : pour $\omega = \sum_i c_i\, \Omega_{d-1}(e_{\alpha^{(i)}})$ et $\omega' = \sum_i c'_i\, \Omega_{d-1}(e_{\alpha^{(i)}})$, l'orthonormalité des deux bases (questions 10b et hypothèse sur $e$) donne
$$\langle \Phi(\omega), \Phi(\omega')\rangle_E = \Big\langle \sum_i c_i e_i, \sum_i c'_i e_i\Big\rangle = \sum_{i=1}^d c_i c'_i = \langle \omega, \omega'\rangle.$$
$\Phi$ est donc une **isométrie** (bijection linéaire conservant le produit scalaire, donc la norme) entre $\mathcal{A}_{d-1}(E,\mathbb{R})$ et $E$. $\square$

**Commentaire du correcteur.** « Question très peu traitée. Il fallait remarquer que pour $p = d-1$, un élément de $\mathcal{I}_p$ était déterminé par … le seul indice manquant », puis conclure « soit par un calcul, soit par un résultat de cours ». Le calcul en deux lignes ci-dessus évite toute discussion sur la portée du résultat de cours (énoncé en MPSI pour les endomorphismes).

## Question 11

**Stratégie.** Appliquer la décomposition de la question 10a à $\omega = \Omega_p(u)$, évaluer en $v$, et utiliser la symétrie 6b pour reconnaître la définition (1). Le jury sanctionne les calculs sans référence aux questions utilisées.

**Rédaction.** Par la **question 6a**, $\Omega_p(u) \in \mathcal{A}_p(E,\mathbb{R})$ ; la **question 10a** appliquée à $\omega = \Omega_p(u)$ donne
$$\Omega_p(u) = \sum_{\alpha\in\mathcal{I}_p} \Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha).$$
En évaluant en $v \in E^p$, puis en utilisant la **question 6b** ($\Omega_p(e_\alpha)(v) = \Omega_p(v)(e_\alpha)$) :
$$\Omega_p(u)(v) = \sum_{\alpha\in\mathcal{I}_p} \Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha)(v) = \sum_{\alpha\in\mathcal{I}_p} \Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha) = \langle \Omega_p(u), \Omega_p(v)\rangle,$$
la dernière égalité étant la définition (1) du produit scalaire. $\square$

**Commentaire du correcteur.** « Question qui découlait des calculs explicites à partir des formules données et obtenues dans les parties précédentes, mais trop souvent mal rédigée, notamment sans donner de détails sur les calculs faits ni référence aux questions précédentes justifiant ces calculs. » Trois lignes suffisent — avec les citations 6a, 6b, 10a.

## Question 12

**Stratégie.** Question des meilleures copies. L'idée du rapport : la question 11, valable pour *toute* base orthonormée, montre que sur les paires $(\Omega_p(u), \Omega_p(v))$, le produit scalaire vaut $\Omega_p(u)(v) = \det(\mathrm{Gram}(u,v))$, quantité intrinsèque. Comme les $\Omega_p(e_\alpha)$ engendrent $\mathcal{A}_p(E,\mathbb{R})$, deux formes bilinéaires qui coïncident sur ces paires sont égales.

**Rédaction.** Soient $e$ et $f$ deux bases orthonormées de $E$, et $\langle\cdot,\cdot\rangle_e$, $\langle\cdot,\cdot\rangle_f$ les produits scalaires sur $\mathcal{A}_p(E,\mathbb{R})$ définis par la formule (1) relativement à $e$ et à $f$. Les questions 10a, 10b, 11 ont été démontrées pour une base orthonormée *quelconque* : elles valent pour $e$ comme pour $f$. En particulier, par la **question 11** appliquée deux fois :
$$\forall u,v \in E^p, \qquad \langle \Omega_p(u), \Omega_p(v)\rangle_e = \Omega_p(u)(v) = \langle \Omega_p(u), \Omega_p(v)\rangle_f. \tag{$\ddagger$}$$
Or $\Omega_p(u)(v) = \det(\mathrm{Gram}(u,v))$ ne dépend que du produit scalaire de $E$ (et de $u, v$), pas d'une base.

Par la **question 10b** appliquée à $f$, la famille $\big(\Omega_p(f_\alpha)\big)_{\alpha\in\mathcal{I}_p}$ est une base de $\mathcal{A}_p(E,\mathbb{R})$. En spécialisant $(\ddagger)$ à $u = f_\alpha$, $v = f_\beta$, les deux formes bilinéaires $\langle\cdot,\cdot\rangle_e$ et $\langle\cdot,\cdot\rangle_f$ coïncident sur tous les couples d'éléments de cette base ; par bilinéarité, elles coïncident sur $\mathcal{A}_p(E,\mathbb{R})^2$ tout entier :
$$\langle\cdot,\cdot\rangle_e = \langle\cdot,\cdot\rangle_f.$$
Le produit scalaire (1) ne dépend donc que du produit scalaire de $E$, et la formule intrinsèque est $\langle \Omega_p(u),\Omega_p(v)\rangle = \det(\mathrm{Gram}(u,v))$. $\square$

**Commentaire du correcteur.** « Question traitée majoritairement dans les meilleures copies. La difficulté principale résidait dans une bonne compréhension du produit scalaire introduit. » Le rapport valide précisément l'idée : « réécrire le produit scalaire $\langle\Omega_p(u),\Omega_p(v)\rangle$ en termes de $\Omega_p(u)(v)$ et justifier que ce dernier terme ne dépendait que du produit scalaire choisi sur $E$. » Le passage des paires $(\Omega_p(u),\Omega_p(v))$ à toutes les paires exige l'argument de génération (10b) : ne pas l'omettre.

---

# Partie IV

## Question 13a

**Stratégie.** Équivalence par double implication. ($\Leftarrow$) : conséquence facile de 7a (changement de base). ($\Rightarrow$) : la plus délicate ; on montre que $\Omega_p(e)$ *détermine* $\mathrm{Vect}(e)$, via la caractérisation $\mathrm{Vect}(e)^\perp = \{x \in E : \Omega_p(e)(x,u_2,\dots,u_p) = 0 \ \forall u_2,\dots,u_p\}$, puis on conclut par double orthogonal.

**Rédaction.** Notons que $e$ et $e'$ étant libres, $\Omega_p(e) \neq 0$ et $\Omega_p(e') \neq 0$ (**question 7b**) ; la colinéarité équivaut donc à l'existence de $\lambda \in \mathbb{R}^*$ tel que $\Omega_p(e') = \lambda\,\Omega_p(e)$.

**($\Leftarrow$)** Supposons $\mathrm{Vect}(e) = \mathrm{Vect}(e')$. Alors $e$ et $e'$ sont deux bases de ce sous-espace de dimension $p$, donc il existe $M \in \mathcal{M}_p(\mathbb{R})$ inversible avec $e'_i = \sum_j M_{ij}e_j$. Par la **question 7a**, $\Omega_p(e') = \det(M)\,\Omega_p(e)$ avec $\det(M) \neq 0$ : les deux formes sont colinéaires.

**($\Rightarrow$)** *Lemme.* Pour toute famille libre $e$, en notant $V = \mathrm{Vect}(e)$ :
$$V^\perp = N(e) := \{x \in E : \forall (u_2,\dots,u_p) \in E^{p-1},\ \Omega_p(e)(x,u_2,\dots,u_p) = 0\}.$$
- *$V^\perp \subset N(e)$* : si $x \perp V$, la première colonne de $\mathrm{Gram}(e,(x,u_2,\dots,u_p))$, à savoir $(\langle e_i,x\rangle)_i$, est nulle, donc le déterminant est nul.
- *$N(e) \subset V^\perp$* (par contraposée) : soit $x \notin V^\perp$. Décomposons $x = a + n$ avec $a \in V$, $n \in V^\perp$ (projection orthogonale) ; alors $a \neq 0$. Par le théorème de la base incomplète, complétons $a$ en une base $(a, a_2,\dots,a_p)$ de $V$. Par linéarité en la première variable de $\Omega_p(e)$ (**question 6a**) et l'inclusion déjà prouvée ($n \in V^\perp$) :
$$\Omega_p(e)(x, a_2,\dots,a_p) = \Omega_p(e)(a,a_2,\dots,a_p).$$
La famille $(a,a_2,\dots,a_p)$ étant une base de $V$, il existe $N$ inversible l'exprimant dans $e$ ; par les **questions 6b, 7a puis 7c** :
$$\Omega_p(e)(a,a_2,\dots,a_p) = \Omega_p\big((a,a_2,\dots,a_p)\big)(e) = \det(N)\,\Omega_p(e)(e) \neq 0,$$
car $\det(N) \neq 0$ et $\Omega_p(e)(e) > 0$ ($e$ libre, question 7c). Donc $x \notin N(e)$. Le lemme est prouvé.

Supposons maintenant $\Omega_p(e') = \lambda\,\Omega_p(e)$, $\lambda \neq 0$. Alors $N(e') = N(e)$ (les conditions d'annulation sont les mêmes à un facteur non nul près), donc par le lemme $\mathrm{Vect}(e')^\perp = \mathrm{Vect}(e)^\perp$, et en prenant l'orthogonal (en dimension finie, $(F^\perp)^\perp = F$) :
$$\mathrm{Vect}(e) = \mathrm{Vect}(e'). \qquad \square$$

**Commentaire du correcteur.** « Question très peu traitée dans son intégralité, essentiellement dans les meilleures copies. L'une des implications était une conséquence facile de la question 7a. L'autre implication était bien plus délicate, notamment car elle nécessitait d'utiliser des résultats des différentes parties du sujet qu'il fallait avoir assimilé. » La caractérisation de $V^\perp$ par annulation est l'argument structurant : c'est elle qui dit que la « droite de Plücker » $\mathbb{R}\,\Omega_p(e)$ code le sous-espace.

## Question 13b

**Stratégie.** Existence : pour une base orthonormée $b \in C$ (obtenue par Gram–Schmidt, qui préserve l'orientation), $\Omega_p(b)$ convient. Unicité : tester sur une telle base, où $\mathrm{vol}_p(b) = 1$.

**Rédaction.** *Existence d'une base orthonormée dans $C$.* Soit $e \in C$ une base de $V$. Le procédé de Gram–Schmidt fournit une base orthonormée $b$ de $V$ telle que la matrice $T$ définie par $e_j = \sum_i T_{ij} b_i$ soit triangulaire supérieure à coefficients diagonaux strictement positifs ($T_{jj} = \langle b_j, e_j\rangle > 0$). Donc $\det_b(e) = \det T > 0$ : $b$ et $e$ sont dans la même classe d'équivalence, soit $b \in C$.

*Existence de $\Psi(V,C)$.* Posons $\Psi(V,C) = \Omega_p(b) \in \mathcal{A}_p(E,\mathbb{R})$ (question 6a). Soit $e \in C$ quelconque, et $P$ la matrice définie par $e_j = \sum_i P_{ij}b_i$. Comme à la **question 9a**, $\Omega_p(e) = \det(P)\,\Omega_p(b)$ et $\mathrm{vol}_p(e) = |\det P|$. Or $\det P = \det_b(e) > 0$ puisque $e$ et $b$ appartiennent à la même classe $C$ (la relation admise étant une relation d'équivalence dont $C$ est une classe). Donc $\det P = |\det P| = \mathrm{vol}_p(e)$ et
$$\Omega_p(e) = \mathrm{vol}_p(e)\,\Psi(V,C).$$

*Unicité.* Si $\Psi$ et $\Psi'$ conviennent toutes deux, alors en testant sur $e = b \in C$, pour laquelle $\mathrm{vol}_p(b) = 1$ (**question 8a**) :
$$\Psi = \Omega_p(b) = \Psi'. \qquad \square$$

**Commentaire du correcteur.** « Question peu traitée. L'unicité était une conséquence du fait que, pour une base orthonormale $e$ du sous-espace $V$, on avait $\mathrm{vol}_p(e) = 1$. Pour établir l'existence, il suffisait de remarquer que, pour une telle famille $e$ dans $C$, $\Omega_p(e)$ convenait. » Le point souvent omis : justifier qu'il *existe* une base orthonormée dans la classe $C$ (Gram–Schmidt et signe du déterminant de transition).

## Question 14a

**Stratégie.** Norme 1 : calcul de $\langle\Omega_p(b),\Omega_p(b)\rangle$ via la question 11 et la matrice de Gram d'une famille orthonormée. Injectivité : 13a donne l'égalité des sous-espaces, puis un argument de signe sur le déterminant de transition donne l'égalité des orientations.

**Rédaction.** *Norme.* Soit $(V,C) \in \widetilde{\mathrm{Gr}}(p,E)$ et $b \in C$ orthonormée (question 13b) : $\Psi(V,C) = \Omega_p(b)$. Par la **question 11** puis la **question 8a** :
$$\|\Psi(V,C)\|^2 = \langle \Omega_p(b), \Omega_p(b)\rangle = \Omega_p(b)(b) = \det(I_p) = 1.$$
$\Psi$ est donc à valeurs dans la sphère unité de $\mathcal{A}_p(E,\mathbb{R})$.

*Injectivité.* Supposons $\Psi(V,C) = \Psi(V',C')$, et soient $b \in C$, $b' \in C'$ des bases orthonormées : $\Omega_p(b) = \Omega_p(b')$. Ces deux formes sont en particulier colinéaires et non nulles ; comme $b$ et $b'$ sont libres, la **question 13a** donne $V = \mathrm{Vect}(b) = \mathrm{Vect}(b') = V'$. Soit alors $Q$ la matrice (inversible) telle que $b'_j = \sum_i Q_{ij} b_i$ : comme en 9a, $\Omega_p(b') = \det(Q)\,\Omega_p(b)$. Puisque $\Omega_p(b') = \Omega_p(b) \neq 0$ (question 7b), on obtient $\det(Q) = 1 > 0$, c'est-à-dire $\det_b(b') > 0$ : $b$ et $b'$ définissent la même orientation de $V$, donc $C = C'$. Ainsi $\Psi$ est injective. $\square$

**Commentaire du correcteur.** « Question très rarement traitée. La condition sur la norme découlait des calculs de $\det(\mathrm{Gram}(e,e))$ pour une famille orthonormale. L'injectivité était une conséquence de 13a et d'un argument de signe garantissant que les orientations coïncidaient. » La rédaction ci-dessus suit exactement ce schéma.

## Question 14b

**Stratégie.** On utilise la définition de la compacité du programme (propriété de Bolzano–Weierstrass) : toute suite de l'image s'écrit $\Omega_p(b^{(n)})$ avec $b^{(n)}$ famille orthonormée ; la suite $(b^{(n)})$ vit dans le compact $S^p$ ($S$ sphère unité de $E$, produit fini de compacts — pas besoin d'extraction diagonale), on extrait, la limite est encore orthonormée par continuité du produit scalaire, et la continuité de $e \mapsto \Omega_p(e)$ permet de conclure que la limite reste dans l'image.

**Rédaction.** *Continuité de $\Omega_p : E^p \to \mathcal{A}_p(E,\mathbb{R})$.* Fixons la base orthonormée $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ de $\mathcal{A}_p(E,\mathbb{R})$ (question 10b). Par les questions 11 et 10a, la coordonnée d'indice $\alpha$ de $\Omega_p(u)$ est $\Omega_p(u)(e_\alpha) = \det(\mathrm{Gram}(u,e_\alpha))$, fonction continue de $u$ (chaque coefficient $u \mapsto \langle u_i, (e_\alpha)_j\rangle$ est continu — application bilinéaire en dimension finie — et $\det$ est polynomiale donc continue). En dimension finie, la continuité coordonnée par coordonnée équivaut à la continuité : $\Omega_p$ est continue.

*Compacité de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$.* Soit $(\omega_n)_{n\in\mathbb{N}}$ une suite d'éléments de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$. Par la question 13b, pour chaque $n$ il existe une famille orthonormée $b^{(n)} = (b^{(n)}_1,\dots,b^{(n)}_p) \in E^p$ avec $\omega_n = \Omega_p(b^{(n)})$. La suite $(b^{(n)})_n$ est à valeurs dans $S^p$, où $S$ est la sphère unité de $E$ : $S$ est compacte (fermée bornée en dimension finie) et $S^p$ est compact comme produit fini de compacts. Par la propriété de **Bolzano–Weierstrass**, il existe une extraction $\varphi$ et $b = (b_1,\dots,b_p) \in S^p$ tels que $b^{(\varphi(n))} \to b$.

La limite $b$ est orthonormée : par continuité du produit scalaire, pour tous $i \neq j$, $\langle b_i, b_j\rangle = \lim_n \langle b_i^{(\varphi(n))}, b_j^{(\varphi(n))}\rangle = 0$, et $\|b_i\| = 1$. La famille $b$ est donc libre ; posons $V = \mathrm{Vect}(b)$ (dimension $p$) et $C$ l'orientation de $V$ contenant $b$. Par la question 13b et $\mathrm{vol}_p(b) = 1$ (question 8a), $\Omega_p(b) = \Psi(V,C) \in \Psi(\widetilde{\mathrm{Gr}}(p,E))$. Enfin, par continuité de $\Omega_p$ :
$$\omega_{\varphi(n)} = \Omega_p(b^{(\varphi(n))}) \xrightarrow[n\to\infty]{} \Omega_p(b) = \Psi(V,C) \in \Psi(\widetilde{\mathrm{Gr}}(p,E)).$$
Toute suite de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ admet une valeur d'adhérence **dans** $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ : par définition (Bolzano–Weierstrass), cette partie est **compacte**. $\square$

**Commentaire du correcteur.** « Question difficile très rarement traitée. » Le rapport propose le « critère séquentiel, en choisissant des bases orthonormales $e^{(n)}$ … en utilisant la compacité de la sphère unité de $E$ », ou bien le caractère « fermé et borné » (borné par 14a). Ici, la compacité du produit fini $S^p$ dispense de l'extraction diagonale évoquée par le rapport. Ne pas oublier les deux vérifications de passage à la limite : l'orthonormalité de $b$ **et** la continuité de $\Omega_p$.

## Question 15

**Stratégie.** Équivalence par double implication, $p$ parcourant $[\![1,d]\!]$. *Si $p = d$* : l'image est une paire $\{\omega_0, -\omega_0\}$, non connexe par arcs (théorème des valeurs intermédiaires). *Si $p \leqslant d-1$* : on relie deux points quelconques de l'image par concaténation de chemins continus, en utilisant (i) la rotation simultanée de $u_k$ vers $u'_k$ dans les plans $W_k$ deux à deux orthogonaux de la **question 3d** — l'indication de l'énoncé —, et (ii) un demi-tour à travers un vecteur de $V^\perp$ (qui existe car $p \leqslant d-1$) pour changer d'orientation.

**Rédaction.** **Premier sens : si $p = d$, l'image n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, qui possède exactement deux orientations $C^+$ et $C^-$. Soit $b$ une base orthonormée de $E$ avec $b \in C^+$, et $\omega_0 = \Psi(E,C^+) = \Omega_d(b)$. La famille $\tilde b = (-b_1, b_2,\dots,b_d)$ est une base orthonormée avec $\det_b(\tilde b) = -1 < 0$, donc $\tilde b \in C^-$, et par la question 7a (matrice $\mathrm{diag}(-1,1,\dots,1)$), $\Psi(E,C^-) = \Omega_d(\tilde b) = -\omega_0$. Ainsi
$$\Psi(\widetilde{\mathrm{Gr}}(d,E)) = \{\omega_0, -\omega_0\}, \qquad \omega_0 \neq -\omega_0 \ \text{car}\ \|\omega_0\| = 1 \ (\text{question 14a}).$$
Supposons qu'il existe un chemin continu $\gamma : [0,1] \to \{\omega_0,-\omega_0\}$ avec $\gamma(0) = \omega_0$, $\gamma(1) = -\omega_0$. La fonction $h : t \mapsto \langle \gamma(t), \omega_0\rangle$ est continue sur $[0,1]$ (composée de $\gamma$ et d'une forme linéaire, continue en dimension finie), à valeurs dans $\{1,-1\}$, avec $h(0) = 1$ et $h(1) = -1$. Par le **théorème des valeurs intermédiaires**, $h$ devrait s'annuler : contradiction. L'image n'est pas connexe par arcs.

**Second sens : si $p \leqslant d-1$, l'image est connexe par arcs.** Soient $(V,C)$ et $(V',C')$ dans $\widetilde{\mathrm{Gr}}(p,E)$. Appliquons la **partie I** à $V$ et $V'$ : on obtient $u$, $u'$, bases orthonormées de $V$ et $V'$ (question 3a), les plans $W_k = \mathrm{Vect}(u_k,u'_k)$ deux à deux orthogonaux (**question 3d**), et $\cos\theta_k = \langle u_k,u'_k\rangle$, $\theta_k \in [0,\pi/2]$ (question 4a). Notons $C_u$ (resp. $C_{u'}$) l'orientation de $V$ (resp. $V'$) contenant $u$ (resp. $u'$). Rappelons (continuité de $\Omega_p$, établie en 14b) que pour toute application continue $t \mapsto b(t)$ à valeurs dans les familles orthonormées de $E^p$, le chemin $t \mapsto \Omega_p(b(t))$ est continu et reste dans $\Psi(\widetilde{\mathrm{Gr}}(p,E))$, car $\Omega_p(b(t)) = \Psi\big(\mathrm{Vect}(b(t)), C_{b(t)}\big)$ par la question 13b ($\mathrm{vol}_p(b(t)) = 1$ par 8a).

*Chemin 1 : de $\Psi(V,C)$ à $\Psi(V,C_u) = \Omega_p(u)$.* Si $C = C_u$, le chemin constant convient. Sinon, $C$ est l'autre orientation de $V$ et $\Psi(V,C) = \Omega_p\big((-u_1,u_2,\dots,u_p)\big) = -\Omega_p(u)$ (comme dans le premier sens). Comme $p \leqslant d-1$, $\dim V^\perp = d - p \geqslant 1$ : choisissons $w \in V^\perp$ unitaire, et posons pour $t \in [0,1]$ :
$$b(t) = \big(\cos(\pi t)\,u_1 + \sin(\pi t)\,w,\ u_2,\dots,u_p\big).$$
Pour chaque $t$, $b(t)$ est orthonormée : $\|\cos(\pi t)u_1 + \sin(\pi t)w\|^2 = \cos^2 + \sin^2 = 1$ (car $u_1 \perp w$, unitaires), et ce vecteur est orthogonal à $u_2,\dots,u_p$ (car $u_1 \perp u_j$ et $w \in V^\perp$). Le chemin $t \mapsto \Omega_p(b(t))$ est continu, reste dans l'image, et joint $\Omega_p(u)$ ($t=0$) à $\Omega_p((-u_1,u_2,\dots,u_p)) = -\Omega_p(u) = \Psi(V,C)$ ($t=1$).

*Chemin 2 : de $\Omega_p(u) = \Psi(V,C_u)$ à $\Omega_p(u') = \Psi(V',C_{u'})$.* Pour chaque $k$ : si $\theta_k = 0$, alors $\langle u_k,u'_k\rangle = 1$ et le cas d'égalité de Cauchy–Schwarz (comme en question 2) donne $u'_k = u_k$ ; on pose $u_k(t) = u_k$ pour tout $t$. Si $\theta_k > 0$, posons $w_k = \dfrac{u'_k - \cos\theta_k\, u_k}{\sin\theta_k} \in W_k$ : $w_k$ est unitaire et orthogonal à $u_k$ (calcul direct : $\langle w_k,u_k\rangle = \frac{\cos\theta_k - \cos\theta_k}{\sin\theta_k} = 0$, $\|w_k\|^2 = \frac{1 - 2\cos^2\theta_k + \cos^2\theta_k}{\sin^2\theta_k} = 1$), et l'on pose
$$u_k(t) = \cos(t\theta_k)\,u_k + \sin(t\theta_k)\,w_k \in W_k, \qquad t \in [0,1],$$
de sorte que $u_k(0) = u_k$ et $u_k(1) = \cos\theta_k\,u_k + \sin\theta_k\,w_k = u'_k$. Pour tout $t$, la famille $u(t) = (u_1(t),\dots,u_p(t))$ est orthonormée : chaque $u_k(t)$ est unitaire (base orthonormée $(u_k,w_k)$ de son plan), et pour $k \neq l$, $u_k(t) \in W_k$ et $u_l(t) \in W_l$ avec $W_k \perp W_l$ (**question 3d**). L'application $t \mapsto u(t)$ est continue, donc $t \mapsto \Omega_p(u(t))$ est un chemin continu dans l'image joignant $\Omega_p(u)$ à $\Omega_p(u')$.

[Figure : dans chaque plan $W_k$, le vecteur $u_k(t)$ tourne de $u_k$ vers $u'_k$ d'un angle $t\theta_k$ ; les plans $W_1,\dots,W_p$ étant deux à deux orthogonaux, la famille reste orthonormée à chaque instant.]

*Chemin 3 : de $\Psi(V',C_{u'})$ à $\Psi(V',C')$.* Identique au chemin 1, appliqué à $V'$ (toujours possible car $\dim V'^\perp \geqslant 1$).

La concaténation de chemins continus d'extrémités concordantes est un chemin continu (cours : la relation « être joints par un chemin » est transitive). Tout couple de points de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est donc joint par un chemin continu dans cette partie : elle est **connexe par arcs**.

**Conclusion.** Comme $p \in [\![1,d]\!]$, la négation de $p \leqslant d-1$ est $p = d$ ; les deux sens établis donnent :
$$\Psi(\widetilde{\mathrm{Gr}}(p,E)) \text{ est connexe par arcs} \iff p \leqslant d-1. \qquad \square$$

**Commentaire du correcteur.** « Question très peu traitée et difficile. Le fait que $p = d$ implique la non-connexité par arcs était la partie la plus accessible de la preuve » : même une copie pressée devait au minimum traiter ce sens (TVI sur une paire de points). Le sens direct utilise l'indication de l'énoncé (question 3d) : c'est l'orthogonalité deux à deux des plans $W_k$ qui permet la rotation *simultanée* en restant orthonormé ; et c'est l'hypothèse $p \leqslant d-1$ (existence d'un vecteur unitaire dans $V^\perp$) qui permet de renverser une orientation par un demi-tour continu — exactement le point qui tombe en défaut pour $p = d$.