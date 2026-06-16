# Corrigé — Concours X-ENS 2022, Mathématiques A (XLSR), filière MP

**Thème et fil directeur.** Le problème étudie la géométrie des sous-espaces vectoriels orientés de dimension $p$ d'un espace euclidien $E$ (la *grassmannienne orientée*, terminologie absente du sujet). La partie I établit des préliminaires euclidiens : construction de bases « adaptées » à un couple de sous-espaces et calcul du déterminant de leur matrice de Gram via des angles principaux. La partie II développe les formes $p$-linéaires alternées $\Omega_p(e) = \det(\mathrm{Gram}(e,\cdot))$ et la notion de $p$-volume. La partie III munit $\mathcal{A}_p(E,\mathbb{R})$ d'une structure euclidienne intrinsèque. La partie IV construit une injection $\Psi$ de l'ensemble des sous-espaces orientés dans la sphère unité de $\mathcal{A}_p(E,\mathbb{R})$ et démontre que son image est compacte, et connexe par arcs si et seulement si $p \leq d-1$.

## Carte stratégique

D'après le rapport du jury : 2272 copies corrigées, moyenne **8,06/20** (écart type 3,70) pour les candidats français, 6,59/20 pour les internationaux. Un peu plus d'une centaine de copies au-dessus de 14/20, dont 12 copies à 20/20, « un peu plus faible que les années précédentes ». Les parties I et II ont été « largement traitées », ainsi que les premières questions de la III ; la partie IV « n'a que peu été touchée ». Le jury indique que la pondération des questions est « généralement proportionnelle à leur difficulté » mais avertit que « la stratégie de survoler le sujet en ne répondant qu'aux questions les plus simples ne peut aboutir à une note correcte » : il faut rédiger correctement, y compris l'élémentaire, et **citer explicitement les questions antérieures utilisées**.

**Ordre de traitement conseillé.** Traiter dans l'ordre : le sujet est très linéaire et la partie IV recycle tout ce qui précède. Sécuriser intégralement I et II (cœur du barème accessible). Questions discriminantes pour franchir la moyenne : **2, 3b, 8b, 8c, 9b** ; pour viser plus de 14/20 : **10a, 12, 13a, 14, 15**. La principale difficulté du sujet est, selon le jury, « la lourdeur des notations » et la nature des objets (« espace d'espaces, application à valeurs dans des applications ») : ne pas confondre $p$ (cardinal des familles) et $d = \dim E$, ne pas remplacer $E$ par $\mathbb{R}^n$, et n'utiliser que la définition d'application alternée donnée par l'énoncé (ou justifier toute caractérisation équivalente).

---

# Partie I

Soient $V$ et $V'$ deux sous-espaces de $E$ de dimension $p \geq 1$.

### Question 1.a

**Stratégie.** L'existence du maximum n'est pas gratuite : il faut que la borne supérieure soit atteinte. Compacité du produit des sphères unités (dimension finie) et continuité du produit scalaire concluent par le théorème des bornes atteintes.

**Rédaction.** Posons $K = S_V \times S_{V'}$ où $S_V = \{a \in V : \|a\| = 1\}$ et $S_{V'} = \{a' \in V' : \|a'\| = 1\}$. L'ensemble $S_V$ est fermé (image réciproque de $\{1\}$ par l'application continue $\|\cdot\|$, intersectée avec le sous-espace $V$, fermé car de dimension finie) et borné dans $E$, espace de dimension finie : $S_V$ est donc compact, de même $S_{V'}$, et $K$ est compact comme produit de deux compacts. $K$ est non vide : $p \geq 1$ donc $V$ et $V'$ contiennent des vecteurs unitaires. L'application $(a,a') \mapsto \langle a,a'\rangle$ est continue sur $E \times E$ (application bilinéaire sur un produit d'espaces de dimension finie), donc sur $K$. Par le **théorème des bornes atteintes** sur le compact non vide $K$, elle y atteint sa borne supérieure : il existe $(u_1,u'_1) \in S_V \times S_{V'}$ tel que
$$\langle u_1,u'_1\rangle = \sup\{\langle a,a'\rangle \mid (a,a') \in V\times V',\ \|a\|=\|a'\|=1\}. \qquad \square$$

**Commentaire du correcteur.** Question abordée dans toutes les copies ; « la majorité des copies ont invoqué la compacité des sphères unités et la continuité du produit scalaire à bon escient ». L'écueil sanctionné : se contenter « de justifier l'existence d'une borne supérieure sans justifier qu'elle était atteinte ». Quelques lignes suffisent — mais ces lignes-là.

### Question 1.b

**Stratégie.** On construit $(u_k, u'_k)$ par récurrence forte sur $k$, en réappliquant l'argument de la question 1.a au produit des sphères unités des sous-espaces $V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$ et $V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp$, dont il faut vérifier qu'ils sont non réduits à $\{0\}$ (argument de dimension).

**Rédaction.** Construisons par récurrence sur $k \in [\![1,p]\!]$ des vecteurs $u_1,\dots,u_k \in V$ et $u'_1,\dots,u'_k \in V'$ unitaires, deux à deux orthogonaux dans chaque famille, vérifiant (i) et (ii).

*Initialisation* : la question 1.a fournit $(u_1,u'_1)$.

*Hérédité* : soit $k \in [\![2,p]\!]$, supposons $u_1,\dots,u_{k-1}$ et $u'_1,\dots,u'_{k-1}$ construits, orthonormés. Posons
$$F_k = V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp, \qquad F'_k = V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp.$$
Dans l'espace euclidien $V$ de dimension $p$, $F_k$ est l'orthogonal (relatif à $V$) d'un sous-espace de dimension $k-1 \leq p-1$, donc $\dim F_k \geq p - (k-1) \geq 1$ ; de même $\dim F'_k \geq 1$. L'ensemble
$$A_k = \{(a,a') \in V\times V' : \|a\|=\|a'\|=1,\ \langle a,u_l\rangle = \langle a',u'_l\rangle = 0 \text{ pour } l \in [\![1,k-1]\!]\}$$
est exactement $S_{F_k} \times S_{F'_k}$, produit des sphères unités de $F_k$ et $F'_k$ : il est non vide, compact (même argument qu'en 1.a, les $F_k, F'_k$ étant des sous-espaces de dimension finie). Par continuité du produit scalaire et le théorème des bornes atteintes, il existe $(u_k,u'_k) \in A_k$ réalisant
$$\langle u_k,u'_k\rangle = \sup\{\langle a,a'\rangle \mid (a,a') \in A_k\},$$
ce qui est exactement la condition (ii). Par construction, $u_k$ est unitaire et orthogonal à $u_1,\dots,u_{k-1}$, de même pour $u'_k$ : les familles restent orthonormées.

Au rang $k=p$, on obtient deux familles orthonormées $u = (u_1,\dots,u_p)$ de $V$ et $u' = (u'_1,\dots,u'_p)$ de $V'$ vérifiant (i) et (ii). $\square$

**Commentaire du correcteur.** Question abordée dans la majorité des copies « mais à la rédaction parfois trop rapide ou bâclée ». Le jury attendait précisément que l'on indique « sur quels sous-espaces vectoriels » on réapplique 1.a : la vérification de dimension $\dim F_k \geq 1$ (qui légitime la non-vacuité du compact) est le point payant.

### Question 2

**Stratégie.** Récurrence sur $k \leq m = \dim(V\cap V')$. Si $u_l = u'_l$ pour $l < k$, on exhibe un couple admissible $(a,a)$ avec $a$ unitaire dans $V\cap V'$ orthogonal aux $u_l$ : le sup vaut alors $1$ (Cauchy-Schwarz le majore par $1$), et le **cas d'égalité de Cauchy-Schwarz** force $u_k = u'_k$.

**Rédaction.** Posons $m = \dim(V\cap V') \geq 1$ et montrons par récurrence forte sur $k \in [\![1,m]\!]$ que $u_k = u'_k$.

Soit $k \in [\![1,m]\!]$ et supposons $u_l = u'_l$ pour tout $l < k$ (hypothèse vide si $k=1$). Alors $u_1,\dots,u_{k-1} \in V \cap V'$ et le sous-espace
$$G_k = (V\cap V') \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$$
vérifie $\dim G_k \geq m - (k-1) \geq 1$. Choisissons $a \in G_k$ unitaire. Le couple $(a,a)$ vérifie toutes les contraintes du sup définissant $\langle u_k,u'_k\rangle$ : $a \in V$, $a \in V'$, $\|a\|=1$, et $\langle a, u_l\rangle = \langle a, u'_l\rangle = 0$ pour $l<k$ (puisque $u_l = u'_l$). Donc
$$\langle u_k, u'_k\rangle \geq \langle a,a\rangle = 1.$$
Par ailleurs, l'**inégalité de Cauchy-Schwarz** donne pour tout couple admissible $\langle a,a'\rangle \leq \|a\|\,\|a'\| = 1$, donc $\langle u_k,u'_k\rangle \leq 1$. Ainsi $\langle u_k,u'_k\rangle = 1 = \|u_k\|\,\|u'_k\|$ : c'est le **cas d'égalité de Cauchy-Schwarz**, donc $u_k$ et $u'_k$ sont colinéaires, $u'_k = \lambda u_k$, et $1 = \langle u_k, \lambda u_k\rangle = \lambda$ donne $u_k = u'_k$. $\square$

**Commentaire du correcteur.** Première question sélective : « bon nombre de candidats n'ont soit pas fourni de réponse soit présenté une rédaction manquant de soin ». Le jury attendait exactement les trois ingrédients ci-dessus : récurrence, argument montrant que « le maximum valait bien 1 », et condition d'égalité dans Cauchy-Schwarz. Attention : le résultat doit valoir pour *les* familles fixées en 1.b, d'où la nécessité de l'hypothèse de récurrence pour montrer que $(a,a)$ est admissible.

### Question 3.a

**Stratégie.** La famille $u$ est orthonormée par construction (1.b), donc libre ; son cardinal $p$ égale $\dim V$.

**Rédaction.** D'après la question 1.b, $u = (u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$. Une famille orthonormée est libre (résultat de cours). Or elle compte $p = \dim V$ vecteurs : c'est donc une base de $V$, orthonormée. $\square$

**Commentaire du correcteur.** Question « beaucoup plus facile » selon le rapport : le caractère orthonormé est acquis par 1.b, « il suffisait de justifier que le cardinal de la famille était bien celui de la dimension de $V$ ».

### Question 3.b

**Stratégie.** C'est la question difficile de la partie. La maximalité de $\langle u_k, u'_k\rangle$ doit être exploitée *variationnellement* : la fonction $t \mapsto \langle u_k(t), u'_k\rangle$, où $u_k(t)$ est la perturbation unitaire suggérée par l'énoncé, atteint son maximum sur $\mathbb{R}$ en $t=0$, donc sa dérivée s'y annule — et cette dérivée vaut précisément $\langle u_l, u'_k\rangle$.

**Rédaction.** Soit $k \in [\![1,p-1]\!]$ et $l \in [\![k+1,p]\!]$. Montrons $\langle u'_k, u_l\rangle = 0$.

Comme $u_k \perp u_l$ et $\|u_k\|=\|u_l\|=1$, on a pour tout $t \in \mathbb{R}$ : $\|u_k + t u_l\|^2 = 1+t^2 > 0$, ce qui légitime la définition
$$u_k(t) = \frac{u_k + t u_l}{\sqrt{1+t^2}} \in V.$$
Vérifions que $(u_k(t), u'_k)$ est admissible dans le sup définissant $\langle u_k,u'_k\rangle$ (question 1.b (ii), ou (i) si $k=1$) : $u_k(t) \in V$, $\|u_k(t)\| = 1$, et pour $j < k$, $\langle u_k(t), u_j\rangle = \frac{1}{\sqrt{1+t^2}}(\langle u_k,u_j\rangle + t\langle u_l,u_j\rangle) = 0$ car la famille $u$ est orthonormée ; enfin $u'_k$ vérifie ses propres contraintes par construction. Par maximalité,
$$\varphi(t) := \langle u_k(t), u'_k\rangle = \frac{\langle u_k,u'_k\rangle + t\,\langle u_l,u'_k\rangle}{\sqrt{1+t^2}} \;\leq\; \langle u_k, u'_k\rangle = \varphi(0) \quad \text{pour tout } t \in \mathbb{R}.$$
La fonction $\varphi$ est dérivable sur $\mathbb{R}$ (quotient de fonctions dérivables à dénominateur ne s'annulant pas) et atteint en $0$, point *intérieur* de $\mathbb{R}$, un maximum : donc $\varphi'(0) = 0$. Or
$$\varphi'(t) = \frac{\langle u_l,u'_k\rangle\sqrt{1+t^2} - \big(\langle u_k,u'_k\rangle + t\langle u_l,u'_k\rangle\big)\frac{t}{\sqrt{1+t^2}}}{1+t^2}, \quad \text{d'où} \quad \varphi'(0) = \langle u_l, u'_k\rangle.$$
Ainsi $\langle u'_k, u_l\rangle = 0$ pour tout $l \in [\![k+1,p]\!]$, c'est-à-dire
$$u'_k \in \mathrm{Vect}(u_{k+1},\dots,u_p)^\perp. \qquad \square$$

**Commentaire du correcteur.** « Question difficile traitée correctement dans peu de copies. » Le rapport souligne que beaucoup « ont cherché à calculer une dérivée, sans avoir réfléchi à l'utilisation qui pourrait en être faite » : l'argument décisif est *l'annulation de la dérivée en un extremum intérieur*, après avoir vérifié que la perturbation reste admissible (point que le jury attendait explicitement : compréhension du « caractère maximal » des familles).

### Question 3.c

**Stratégie.** Deux types d'orthogonalités : avec les $u_l$ ($l\leq k$) par orthonormalité de $u$, avec les $u'_l$ ($l\leq k$) par la question 3.b.

**Rédaction.** Soit $k \in [\![1,p-1]\!]$. Pour $l \in [\![1,k]\!]$ : $\langle u_{k+1}, u_l\rangle = 0$ car $u$ est orthonormée (question 1.b). Pour $l \in [\![1,k]\!]$ : d'après la question 3.b appliquée à l'indice $l$ (avec $k+1 \in [\![l+1,p]\!]$), $u'_l \perp u_{k+1}$. Par linéarité du produit scalaire, $u_{k+1}$ est orthogonal à toute combinaison linéaire des $u_1,\dots,u_k,u'_1,\dots,u'_k$ :
$$u_{k+1} \in \big(\mathrm{Vect}(u_1,\dots,u_k) + \mathrm{Vect}(u'_1,\dots,u'_k)\big)^\perp. \qquad \square$$

**Commentaire du correcteur.** Question « souvent bien traitée à partir du résultat de la précédente » — il faut citer 3.b avec le bon indice.

### Question 3.d

**Stratégie.** Pour $k < m$, quatre orthogonalités à vérifier. Trois viennent des questions précédentes ; la quatrième ($u_k \perp u'_m$) exige de remarquer que la construction de 1.b est *symétrique* en $(u, u')$, donc que 3.b vaut aussi avec les rôles échangés.

**Rédaction.** Remarquons d'abord que les contraintes de la question 1.b sont symétriques en les couples $(a,a')$ : en échangeant les rôles de $V$ et $V'$, les familles $u'$ et $u$ vérifient les mêmes conditions (i) et (ii) avec $\langle a',a\rangle = \langle a,a'\rangle$. L'argument de la question 3.b s'applique donc verbatim en échangeant $u$ et $u'$ et donne :
$$(\star)\qquad u_k \in \mathrm{Vect}(u'_{k+1},\dots,u'_p)^\perp \quad \text{pour } k \in [\![1,p-1]\!].$$
Soient maintenant $1 \leq k < m \leq p$. Alors :
- $\langle u_k, u_m\rangle = 0$ ($u$ orthonormée, question 1.b) ;
- $\langle u'_k, u'_m\rangle = 0$ ($u'$ orthonormée, question 1.b) ;
- $\langle u'_k, u_m\rangle = 0$ (question 3.b, car $m > k$) ;
- $\langle u_k, u'_m\rangle = 0$ (par $(\star)$, car $m > k$).

Tout vecteur de $W_k = \mathrm{Vect}(u_k,u'_k)$ est donc orthogonal à tout vecteur de $W_m = \mathrm{Vect}(u_m,u'_m)$ par bilinéarité : les sous-espaces $W_1,\dots,W_p$ sont deux à deux orthogonaux. $\square$

**Commentaire du correcteur.** Question « souvent traitée, mais parfois avec une rédaction insuffisante ». Le rapport pointe exactement l'argument attendu : « les résultats des questions précédentes et la symétrie des rôles de $u_k$ et $u'_k$ ». La quatrième orthogonalité ne découle d'aucune question écrite telle quelle : il faut justifier la symétrie.

### Question 4.a

**Stratégie.** Il faut montrer que la suite $c_k = \langle u_k,u'_k\rangle$ est à valeurs dans $[0,1]$ et décroissante. La positivité s'obtient en testant le couple admissible $(-u_k, u'_k)$ ; la décroissance vient de l'emboîtement des ensembles de contraintes.

**Rédaction.** Posons $c_k = \langle u_k, u'_k\rangle$ et notons $A_k$ l'ensemble des couples admissibles à l'étape $k$ (cf. question 1.b), de sorte que $c_k = \max_{A_k}\langle\cdot,\cdot\rangle$.

*Majoration* : par Cauchy-Schwarz, $c_k \leq \|u_k\|\,\|u'_k\| = 1$.

*Positivité* : le couple $(-u_k, u'_k)$ appartient à $A_k$ : en effet $-u_k \in V$, $\|-u_k\| = 1$, et $\langle -u_k, u_l\rangle = 0$ pour $l<k$ ; les contraintes sur $u'_k$ sont inchangées. Par maximalité, $c_k \geq \langle -u_k, u'_k\rangle = -c_k$, donc $c_k \geq 0$.

*Décroissance* : les contraintes définissant $A_{k+1}$ contiennent celles définissant $A_k$ (on ajoute l'orthogonalité à $u_k$ et $u'_k$), donc $A_{k+1} \subset A_k$. Comme $(u_{k+1},u'_{k+1}) \in A_{k+1} \subset A_k$, la maximalité de $c_k$ sur $A_k$ donne $c_{k+1} \leq c_k$.

Ainsi $1 \geq c_1 \geq c_2 \geq \dots \geq c_p \geq 0$. La fonction $\cos$ réalise une bijection strictement décroissante de $[0,\pi/2]$ sur $[0,1]$ ; en posant $\theta_k = \arccos(c_k) \in [0,\pi/2]$, on obtient
$$0 \leq \theta_1 \leq \dots \leq \theta_p \leq \pi/2 \quad \text{et} \quad \cos\theta_k = \langle u_k,u'_k\rangle. \qquad \square$$

**Commentaire du correcteur.** « Il fallait soigneusement justifier que les produits scalaires étaient positifs, en utilisant à bon escient la définition des familles. » L'erreur classique relevée par le jury : « oublier que la propriété les caractérisant était définie sur des familles de vecteurs de norme 1 » — tout couple test doit être vérifié admissible (norme 1 et contraintes d'orthogonalité).

### Question 4.b

**Stratégie.** La question 3.d rend la matrice $\mathrm{Gram}(u,u')$ diagonale.

**Rédaction.** Pour $i \neq j$, $u_i \in W_i$ et $u'_j \in W_j$ avec $W_i \perp W_j$ (question 3.d), donc $\mathrm{Gram}(u,u')_{i,j} = \langle u_i, u'_j\rangle = 0$. Les coefficients diagonaux valent $\langle u_k, u'_k\rangle = \cos\theta_k$ (question 4.a). La matrice $\mathrm{Gram}(u,u')$ est donc diagonale et
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k. \qquad \square$$

**Commentaire du correcteur.** « Question facile souvent bien traitée. »

### Question 4.c

**Stratégie.** Chaque facteur est dans $[0,1]$. Le cas d'égalité force $\cos\theta_k = 1$ pour tout $k$, donc $u_k = u'_k$ (égalité dans Cauchy-Schwarz), donc $V = V'$ ; la réciproque suit de la question 2.

**Rédaction.** Pour tout $k$, $\theta_k \in [0,\pi/2]$ donc $\cos\theta_k \in [0,1]$, et par la question 4.b,
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k \leq 1.$$
*Cas d'égalité.* Si $\det(\mathrm{Gram}(u,u')) = 1$, alors, chaque facteur étant dans $[0,1]$, on a $\cos\theta_k = 1$ pour tout $k$, soit $\langle u_k,u'_k\rangle = 1 = \|u_k\|\,\|u'_k\|$ : le cas d'égalité de Cauchy-Schwarz (vecteurs unitaires) donne $u_k = u'_k$ pour tout $k$. Comme $u$ est une base de $V$ (question 3.a) et $u'$ une base de $V'$ (par symétrie, cf. 3.d), il vient $V = \mathrm{Vect}(u) = \mathrm{Vect}(u') = V'$.

Réciproquement, si $V = V'$, alors $\dim(V\cap V') = p$ et la question 2 donne $u_k = u'_k$ pour tout $k \in [\![1,p]\!]$, d'où $\cos\theta_k = 1$ et $\det(\mathrm{Gram}(u,u')) = 1$.

**Conclusion : $\det(\mathrm{Gram}(u,u')) \leq 1$, avec égalité si et seulement si $V = V'$.** $\square$

**Commentaire du correcteur.** Question « assez souvent bien traitée », sans difficulté « si on se rappelait des questions précédentes ou de la condition d'égalité dans l'inégalité de Cauchy-Schwarz ». L'équivalence du cas d'égalité doit être traitée dans les deux sens.

---

# Partie II

Pour tout $e \in E^p$, $\Omega_p(e) : E^p \to \mathbb{R}$ est définie par $\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u))$.

> **Lemme préliminaire** (utilisé en 7.a, 7.b, 8.b, 10.a). *Soient $F, G$ deux $\mathbb{R}$-espaces vectoriels et $f \in \mathcal{A}_p(F,G)$.*
> *(i) Si $u \in F^p$ vérifie $u_i = u_j$ pour des indices $i \neq j$, alors $f(u) = 0$.*
> *(ii) Si $u$ est une famille liée, alors $f(u) = 0$.*
> *(iii) Si $e \in F^p$, $M \in \mathcal{M}_p(\mathbb{R})$ et $e'_i = \sum_{j=1}^p M_{ij}e_j$ pour tout $i$, alors $f(e') = \det(M)\,f(e)$.*
>
> *Preuve.* (i) Soit $\tau$ la transposition échangeant $i$ et $j$ : $u\cdot\tau = u$, donc $f(u) = \epsilon(\tau)f(u) = -f(u)$, d'où $f(u) = 0$.
> (ii) Si $u$ est liée, l'un des vecteurs, disons $u_i$, s'écrit $u_i = \sum_{j\neq i}\lambda_j u_j$ ; par linéarité en la $i$-ème variable, $f(u) = \sum_{j\neq i}\lambda_j f(u_1,\dots,u_j,\dots,u_p)$ où le vecteur $u_j$ figure aux places $i$ et $j$ : chaque terme est nul par (i).
> (iii) Par $p$-linéarité, $f(e') = \sum_{j_1,\dots,j_p \in [\![1,p]\!]} \Big(\prod_{i=1}^p M_{i,j_i}\Big) f(e_{j_1},\dots,e_{j_p})$. Par (i), seuls subsistent les $p$-uplets $(j_1,\dots,j_p)$ injectifs, c'est-à-dire de la forme $j_i = \sigma(i)$, $\sigma \in \mathfrak{S}_p$. Comme $(e_{\sigma(1)},\dots,e_{\sigma(p)}) = e\cdot\sigma$, le caractère alterné donne $f(e\cdot\sigma) = \epsilon(\sigma)f(e)$, d'où
> $$f(e') = \Big(\sum_{\sigma\in\mathfrak{S}_p}\epsilon(\sigma)\prod_{i=1}^p M_{i,\sigma(i)}\Big) f(e) = \det({}^t M)\,f(e) = \det(M)\,f(e),$$
> par la formule de Leibniz $\det(A) = \sum_\sigma \epsilon(\sigma)\prod_i A_{\sigma(i),i}$ et l'invariance du déterminant par transposition. $\square$

### Question 5.a

**Stratégie.** L'énoncé rappelle que $[x_1,\dots,x_p] = \det((x_1|\cdots|x_p))$ : on invoque les propriétés du déterminant en les colonnes (cours de MPSI), en vérifiant qu'elles correspondent exactement à la définition de l'énoncé.

**Rédaction.** Notons $\Delta : (x_1,\dots,x_p) \mapsto \det((x_1|\cdots|x_p)) = [x_1,\dots,x_p]$.

*Multilinéarité* : d'après le cours, le déterminant est une forme $p$-linéaire des colonnes de la matrice ; pour tout $i$ et tous $x_1,\dots,x_{i-1},x_{i+1},\dots,x_p$ fixés, $y \mapsto \Delta(x_1,\dots,y,\dots,x_p)$ est donc linéaire de $\mathbb{R}^p$ dans $\mathbb{R}$.

*Caractère alterné au sens de l'énoncé* : pour $\sigma \in \mathfrak{S}_p$, $\Delta(x\cdot\sigma) = \det((x_{\sigma(1)}|\cdots|x_{\sigma(p)}))$. D'après le cours (effet d'une permutation des colonnes sur le déterminant), ce déterminant vaut $\epsilon(\sigma)\det((x_1|\cdots|x_p))$, soit $\Delta(x\cdot\sigma) = \epsilon(\sigma)\Delta(x)$.

Donc $\Delta = [\,\cdot\,,\dots,\cdot\,] \in \mathcal{A}_p(\mathbb{R}^p,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Traitée par « quasiment toutes les copies mais pas toujours soigneusement rédigée ». Le jury accepte l'interprétation déterminant ; sinon, il fallait manipuler la formule avec les permutations, source d'« erreurs récurrentes malheureuses ». Toute caractérisation du caractère alterné autre que celle de l'énoncé devait être « justifiée un minimum ».

### Question 5.b

**Stratégie.** Composer : la linéarité de $f$ rend $g$ linéaire en chaque variable, le caractère alterné du produit mixte (5.a) se transporte tel quel.

**Rédaction.** *Linéarité en la $i$-ème variable* : fixons $u_1,\dots,u_{i-1},u_{i+1},\dots,u_p \in F$ et soient $y, z \in F$, $\lambda \in \mathbb{R}$. **Par linéarité de $f$**, $f(\lambda y + z) = \lambda f(y) + f(z)$, puis par linéarité de $[\,\cdot\,]$ en sa $i$-ème variable (question 5.a) :
$$g(\dots,\lambda y + z,\dots) = [\dots, \lambda f(y) + f(z), \dots] = \lambda\,[\dots,f(y),\dots] + [\dots,f(z),\dots] = \lambda\, g(\dots,y,\dots) + g(\dots,z,\dots).$$
*Caractère alterné* : pour $\sigma \in \mathfrak{S}_p$ et $u \in F^p$, en notant $v = (f(u_1),\dots,f(u_p))$, on a $g(u\cdot\sigma) = [f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})] = \Delta(v\cdot\sigma) = \epsilon(\sigma)\Delta(v) = \epsilon(\sigma)g(u)$ par 5.a.

Donc $g \in \mathcal{A}_p(F,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Souvent bien traitée ; le jury demandait de « faire apparaître clairement où la linéarité de $f$ intervenait » — c'est le passage souligné ci-dessus.

### Question 6.a

**Stratégie.** On reconnaît la situation de 5.b avec $f : x \mapsto (\langle e_i, x\rangle)_{1\leq i\leq p}$, dont la linéarité vient de celle du produit scalaire en sa seconde variable.

**Rédaction.** Fixons $e \in E^p$ et définissons $f : E \to \mathbb{R}^p$ par $f(x) = (\langle e_1,x\rangle,\dots,\langle e_p,x\rangle)$. Par linéarité du produit scalaire en sa seconde variable, $f$ est linéaire. Pour $u \in E^p$, la $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_{1\leq i\leq p} = f(u_j)$, donc
$$\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u)) = [f(u_1),\dots,f(u_p)].$$
D'après la question 5.b appliquée à cette application linéaire $f$, $\Omega_p(e) \in \mathcal{A}_p(E,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le rapport valide cette voie « à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait ».

### Question 6.b

**Stratégie.** $\mathrm{Gram}(u,e)$ est la transposée de $\mathrm{Gram}(e,u)$ (symétrie du produit scalaire), et le déterminant est invariant par transposition — la seule symétrie du produit scalaire ne suffit pas.

**Rédaction.** Pour tous $i,j \in [\![1,p]\!]$ :
$$\mathrm{Gram}(u,e)_{i,j} = \langle u_i, e_j\rangle = \langle e_j, u_i\rangle = \mathrm{Gram}(e,u)_{j,i} = \big({}^t\mathrm{Gram}(e,u)\big)_{i,j},$$
par symétrie du produit scalaire. Donc $\mathrm{Gram}(u,e) = {}^t\mathrm{Gram}(e,u)$, et comme le déterminant d'une matrice est égal à celui de sa transposée (cours) :
$$\Omega_p(u)(e) = \det(\mathrm{Gram}(u,e)) = \det(\mathrm{Gram}(e,u)) = \Omega_p(e)(u). \qquad \square$$

**Commentaire du correcteur.** Souvent traitée, mais le jury insiste : « la symétrie du produit scalaire était un des arguments mais n'était en rien suffisant. Il fallait utiliser que le déterminant d'une matrice est égal à celui de sa transposée. »

### Question 6.c

**Stratégie.** La subtilité est l'espace d'arrivée : $\Omega_p$ va de $E^p$ dans l'espace vectoriel $\mathcal{A}_p(E,\mathbb{R})$. On vérifie linéarité et caractère alterné *ponctuellement*, grâce à la symétrie 6.b et à 6.a.

**Rédaction.** Notons d'abord que $\mathcal{A}_p(E,\mathbb{R})$ est un sous-espace vectoriel de l'espace des applications de $E^p$ dans $\mathbb{R}$ : il est non vide (application nulle) et stable par combinaison linéaire (les conditions de linéarité partielle et $f(u\cdot\sigma) = \epsilon(\sigma)f(u)$ passent aux combinaisons linéaires). Par la question 6.a, $\Omega_p$ est bien à valeurs dans $\mathcal{A}_p(E,\mathbb{R})$.

*Linéarité en la $i$-ème variable* : soient $e \in E^p$, $y,z \in E$, $\lambda \in \mathbb{R}$, et notons $e^{[x]}$ la famille $e$ où $e_i$ est remplacé par $x$. Pour tout $u \in E^p$, par la question 6.b puis le fait que $\Omega_p(u) \in \mathcal{A}_p(E,\mathbb{R})$ (question 6.a) est linéaire en sa $i$-ème variable :
$$\Omega_p(e^{[\lambda y + z]})(u) = \Omega_p(u)(e^{[\lambda y+z]}) = \lambda\,\Omega_p(u)(e^{[y]}) + \Omega_p(u)(e^{[z]}) = \big(\lambda\,\Omega_p(e^{[y]}) + \Omega_p(e^{[z]})\big)(u).$$
Cette égalité valant pour tout $u$, on a l'égalité d'applications $\Omega_p(e^{[\lambda y+z]}) = \lambda\,\Omega_p(e^{[y]}) + \Omega_p(e^{[z]})$.

*Caractère alterné* : pour $\sigma \in \mathfrak{S}_p$ et tout $u \in E^p$, par 6.b et le caractère alterné de $\Omega_p(u)$ (6.a) :
$$\Omega_p(e\cdot\sigma)(u) = \Omega_p(u)(e\cdot\sigma) = \epsilon(\sigma)\,\Omega_p(u)(e) = \epsilon(\sigma)\,\Omega_p(e)(u),$$
d'où $\Omega_p(e\cdot\sigma) = \epsilon(\sigma)\,\Omega_p(e)$.

Donc $\Omega_p \in \mathcal{A}_p(E, \mathcal{A}_p(E,\mathbb{R}))$. $\square$

**Commentaire du correcteur.** Le rapport situe la difficulté dans la nature de l'objet : « une application à valeurs dans l'espace des formes multilinéaires alternées ». Une fois le problème posé (égalités d'*applications*, vérifiées point par point), tout découle de 6.a et 6.b.

### Question 7.a

**Stratégie.** $M$ n'est pas supposée inversible : tout argument de matrice de passage est interdit. On applique le lemme préliminaire (iii) — c'est-à-dire l'expansion multilinéaire alternée — à $f = \Omega_p$, légitime par la question 6.c.

**Rédaction.** D'après la question 6.c, $\Omega_p \in \mathcal{A}_p(E,\mathcal{A}_p(E,\mathbb{R}))$, où $G = \mathcal{A}_p(E,\mathbb{R})$ est un $\mathbb{R}$-espace vectoriel. Le point (iii) du lemme préliminaire (démontré uniquement à partir de la multilinéarité et du caractère alterné, sans hypothèse d'inversibilité sur $M$) s'applique donc avec $f = \Omega_p$ :
$$\Omega_p(e') = \det(M)\,\Omega_p(e). \qquad \square$$

**Commentaire du correcteur.** Le jury met en garde : « la matrice [n'était] pas nécessairement inversible ce qui rendait les arguments de matrice de passage délicats, et possiblement faux ». La voie attendue est bien l'usage du caractère $p$-linéaire alterné, dont l'expansion est rédigée intégralement dans le lemme préliminaire.

### Question 7.b

**Stratégie.** Équivalence par double implication. Sens direct par contraposée (famille liée $\Rightarrow$ forme nulle, lemme (ii)). Sens réciproque : on introduit une base orthonormée $b$ de $\mathrm{Vect}(e)$ — attention, $p$ n'est pas $\dim E$ — et on combine 7.a avec le calcul direct $\Omega_p(b)(b) = 1$.

**Rédaction.** *Si $e$ est liée, alors $\Omega_p(e) = 0$.* C'est le point (ii) du lemme préliminaire appliqué à $\Omega_p \in \mathcal{A}_p(E,\mathcal{A}_p(E,\mathbb{R}))$ (question 6.c).

*Si $e$ est libre, alors $\Omega_p(e) \neq 0$.* Le sous-espace $V = \mathrm{Vect}(e)$ est de dimension $p$ ; par le procédé de Gram-Schmidt, il admet une base orthonormée $b = (b_1,\dots,b_p)$. Comme $b$ est une base de $V$, chaque $e_i$ s'écrit $e_i = \sum_{j=1}^p M_{ij} b_j$, et la matrice $M$ est inversible : en effet $^tM$ est la matrice de passage de la base $b$ à la base $e$ de $V$. Par la question 7.a,
$$\Omega_p(e) = \det(M)\,\Omega_p(b), \qquad \det(M) \neq 0.$$
Or $\mathrm{Gram}(b,b) = I_p$ (famille orthonormée), donc $\Omega_p(b)(b) = \det(I_p) = 1$, et $\Omega_p(b) \neq 0$. Ainsi $\Omega_p(e) = \det(M)\,\Omega_p(b) \neq 0$.

**Conclusion : $\Omega_p(e) \neq 0 \iff e$ est libre.** $\square$

**Commentaire du correcteur.** Traitée « dans une bonne moitié des copies mais pas toujours parfaitement ». Le piège signalé : « $p$ n'était pas nécessairement égal à $n$ » — on ne peut pas prendre une base orthonormée de $E$ tout entier ; c'est bien une base de $\mathrm{Vect}(e)$ qu'il faut, et la méthode décrite ici est celle du rapport.

### Question 7.c

**Stratégie.** Cas dégénéré (famille liée) d'abord, puis cas libre où l'on montre $\Omega_p(e)(e) = \det(M)^2$ par double application de 7.a et la symétrie 6.b.

**Rédaction.** Si $e$ est liée, $\Omega_p(e) = 0$ (question 7.b), donc $\Omega_p(e)(e) = 0 \geq 0$.

Si $e$ est libre, reprenons les notations de la question 7.b : $b$ base orthonormée de $\mathrm{Vect}(e)$, $e_i = \sum_j M_{ij}b_j$, $\Omega_p(e) = \det(M)\,\Omega_p(b)$ (question 7.a). Alors, en utilisant la question 6.b puis de nouveau 7.a :
$$\Omega_p(e)(e) = \det(M)\,\Omega_p(b)(e) = \det(M)\,\Omega_p(e)(b) = \det(M)^2\,\Omega_p(b)(b) = \det(M)^2 \geq 0,$$
puisque $\Omega_p(b)(b) = \det(I_p) = 1$. $\square$

**Commentaire du correcteur.** « Question régulièrement bien traitée. » Le calcul $\Omega_p(e)(e) = \det(M)^2$ resservira tel quel en 8.c, 9.a et 13.b : il vaut la peine d'être mis en évidence.

### Question 8.a

**Stratégie.** Calcul immédiat de la matrice de Gram d'une famille orthonormée.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b)_{i,j} = \langle b_i,b_j\rangle = \delta_{ij}$, donc $\mathrm{Gram}(b,b) = I_p$ et
$$\mathrm{vol}_p(b) = \big(\det(I_p)\big)^{1/2} = 1. \qquad \square$$

**Commentaire du correcteur.** « Question très facile », apparentée au calcul de 4.b.

### Question 8.b

**Stratégie.** On écrit $e_1 = \mathrm{pr}(e_1) + w$ avec $w \in \mathrm{Vect}(e_2,\dots,e_p)$, puis on effectue sur $\det(\mathrm{Gram}(e,e))$ des opérations élémentaires (ajout aux première ligne et première colonne de combinaisons des autres), qui font apparaître une structure diagonale par blocs.

**Rédaction.** Posons $H = \mathrm{Vect}(e_2,\dots,e_p)$ et $n = \mathrm{pr}(e_1) \in H^\perp$. Par définition de la projection orthogonale sur $H^\perp$ (associée à la décomposition $E = H^\perp \oplus H$), on a $e_1 = n + w$ avec $w \in H$ ; écrivons $w = \sum_{j=2}^p \lambda_j e_j$ (les $\lambda_j$ existent, $w \in H$).

Considérons $G = \mathrm{Gram}(e,e)$, de colonnes $C_1,\dots,C_p$ et lignes $L_1,\dots,L_p$. L'opération $C_1 \leftarrow C_1 + \sum_{j\geq 2}\lambda_j C_j$ ne change pas le déterminant et transforme la première colonne en $(\langle e_i, e_1 + w\rangle)_i = (\langle e_i, n\rangle)_i$. Puis l'opération $L_1 \leftarrow L_1 + \sum_{i\geq 2}\lambda_i L_i$ (déterminant inchangé) transforme la première ligne : son premier coefficient devient $\langle e_1 + w, n\rangle = \langle n,n\rangle = \|n\|^2$, et pour $j \geq 2$ son $j$-ème coefficient devient $\langle e_1 + w, e_j\rangle = \langle n, e_j\rangle = 0$ car $n \in H^\perp$. De même, pour $i \geq 2$, le coefficient $(i,1)$ vaut $\langle e_i, n\rangle = 0$. On obtient donc une matrice diagonale par blocs :
$$\det(\mathrm{Gram}(e,e)) = \det\begin{pmatrix} \|n\|^2 & 0 \\ 0 & \mathrm{Gram}(e_2^p, e_2^p)\end{pmatrix} = \|n\|^2 \,\det(\mathrm{Gram}(e_2^p,e_2^p)),$$
par le déterminant d'une matrice triangulaire (ici diagonale) par blocs. Les deux membres étant des carrés de réels positifs ($\mathrm{vol}$ est bien défini par les questions 7.c), en prenant la racine carrée :
$$\mathrm{vol}_p(e) = \|\mathrm{pr}(e_1)\|\;\mathrm{vol}_{p-1}(e_2^p). \qquad \square$$

**Commentaire du correcteur.** « Question plus difficile et peu souvent bien rédigée. » Le rapport propose une voie équivalente : décomposer le projeté et utiliser la linéarité du produit mixte en sa première colonne, jointe à la nullité quand une colonne est combinaison des autres. La voie par opérations élémentaires sur le déterminant, au programme de MPSI, est tout aussi recevable ; dans tous les cas, la décomposition $e_1 = n + w$ doit être écrite « soigneusement ». Noter que la formule vaut sans hypothèse de liberté.

### Question 8.c

**Stratégie.** Récurrence sur $p$ via la question 8.b et l'inégalité $\|\mathrm{pr}(e_1)\| \leq \|e_1\|$ (Pythagore). Le cas d'égalité exige un soin particulier : les deux facteurs étant strictement positifs (famille libre), l'égalité dans le produit force l'égalité dans chaque facteur.

**Rédaction.** Montrons par récurrence sur $p \geq 1$ : pour toute famille **libre** $e = (e_1,\dots,e_p) \in E^p$, $\mathrm{vol}_p(e) \leq \prod_{i=1}^p\|e_i\|$, avec égalité si et seulement si les $e_i$ sont deux à deux orthogonaux.

*Cas $p=1$* : $\mathrm{vol}_1(e) = \sqrt{\langle e_1,e_1\rangle} = \|e_1\|$ : égalité, et la condition d'orthogonalité deux à deux est vide. ✓

*Hérédité* : soit $p \geq 2$ et $e$ libre. La sous-famille $e_2^p$ est libre. Avec les notations de 8.b ($H = \mathrm{Vect}(e_2,\dots,e_p)$, $n = \mathrm{pr}(e_1)$), le théorème de Pythagore appliqué à $e_1 = n + w$, $n \perp w$, donne $\|e_1\|^2 = \|n\|^2 + \|w\|^2$, donc $\|n\| \leq \|e_1\|$. Par la question 8.b puis l'hypothèse de récurrence :
$$\mathrm{vol}_p(e) = \|n\|\,\mathrm{vol}_{p-1}(e_2^p) \leq \|e_1\| \prod_{i=2}^p \|e_i\|.$$
*Cas d'égalité.* Comme $e$ est libre, $e_1 \notin H$ donc $n = e_1 - w \neq 0$ : $\|n\| > 0$ ; et $e_2^p$ libre donne $\mathrm{vol}_{p-1}(e_2^p) = |\det M'| > 0$ (calcul de la question 7.c). De même $\|e_i\| > 0$ pour tout $i$. L'égalité $\|n\|\,\mathrm{vol}_{p-1}(e_2^p) = \|e_1\|\prod_{i\geq 2}\|e_i\|$ entre produits de facteurs strictement positifs, où l'on a terme à terme $\|n\| \leq \|e_1\|$ et $\mathrm{vol}_{p-1}(e_2^p) \leq \prod_{i\geq2}\|e_i\|$, force les deux égalités :
- $\|n\| = \|e_1\|$, soit $\|w\| = 0$ (Pythagore), soit $e_1 = n \in H^\perp$, c'est-à-dire $e_1 \perp e_j$ pour tout $j \geq 2$ ;
- $\mathrm{vol}_{p-1}(e_2^p) = \prod_{i\geq 2}\|e_i\|$, soit, par l'hypothèse de récurrence, $e_2,\dots,e_p$ deux à deux orthogonaux.

Ces deux conditions équivalent à : les $e_i$ sont deux à deux orthogonaux. Réciproquement, si les $e_i$ sont deux à deux orthogonaux, alors $e_1 \perp H$ donc $n = e_1$, et l'hypothèse de récurrence (sens égalité) donne $\mathrm{vol}_p(e) = \|e_1\|\prod_{i\geq 2}\|e_i\|$. $\square$

**Commentaire du correcteur.** Le rapport : récurrence attendue, et il fallait « préciser soigneusement les cas d'égalité ». Le point fin est la stricte positivité des facteurs (qui requiert la liberté de $e$, via 7.b/7.c) : sans elle, l'égalité du produit n'entraîne pas celle des facteurs.

### Question 9.a

**Stratégie.** C'est le calcul de la question 7.c, en identifiant la matrice $M$ du lemme avec la transposée de la matrice de passage $P_b^e$.

**Rédaction.** Par hypothèse $e_j = \sum_{i=1}^p (P_b^e)_{ij}\, b_i$ pour tout $j$, soit, en posant $M = {}^t P_b^e$ : $e_i = \sum_{j=1}^p M_{ij}\, b_j$ pour tout $i$. La famille $e$ étant libre et $b$ orthonormée, le calcul de la question 7.c donne exactement
$$\mathrm{vol}_p(e)^2 = \Omega_p(e)(e) = \det(M)^2 = \det({}^tP_b^e)^2 = \det(P_b^e)^2,$$
d'où, par positivité, $\mathrm{vol}_p(e) = |\det(P_b^e)|$. $\square$

**Commentaire du correcteur.** Question « traitée dans un nombre significatif de copies, et souvent bien », « d'une manière analogue à la question 7c ». Seul piège : la transposition entre l'écriture en lignes de 7.a et la convention de matrice de passage.

### Question 9.b

**Stratégie.** Cas dégénérés d'abord ($e$ ou $e'$ liée : tout est nul d'un côté, positif de l'autre). Cas libre : on se ramène par 7.a et 6.b à $|\Omega_p(b)(b')| = |\det(\mathrm{Gram}(b,b'))|$ pour des bases orthonormées $b, b'$ de $\mathrm{Vect}(e), \mathrm{Vect}(e')$, que l'on majore par $1$ grâce à la fin de la partie I, après passage aux familles $u, u'$ par des matrices orthogonales.

**Rédaction.** *Cas dégénéré.* Si $e$ est liée, $\Omega_p(e) = 0$ (question 7.b), donc $|\Omega_p(e)(e')| = 0 \leq \mathrm{vol}_p(e)\mathrm{vol}_p(e')$ (le membre de droite est positif). Si $e'$ est liée, $\Omega_p(e)(e') = \Omega_p(e')(e) = 0$ par les questions 6.b et 7.b : même conclusion.

*Cas général : $e$ et $e'$ libres.* Posons $V = \mathrm{Vect}(e)$, $V' = \mathrm{Vect}(e')$, sous-espaces de dimension $p$, et choisissons (Gram-Schmidt) des bases orthonormées $b$ de $V$ et $b'$ de $V'$. Écrivons $e_i = \sum_j M_{ij}b_j$ et $e'_i = \sum_j M'_{ij}b'_j$. Par la question 7.a, $\Omega_p(e) = \det(M)\Omega_p(b)$, donc, en évaluant en $e'$ puis en utilisant 6.b et de nouveau 7.a :
$$\Omega_p(e)(e') = \det(M)\,\Omega_p(b)(e') = \det(M)\,\Omega_p(e')(b) = \det(M)\det(M')\,\Omega_p(b')(b).$$
Par la question 9.a (et $\det({}^tM) = \det M$), $\mathrm{vol}_p(e) = |\det M|$ et $\mathrm{vol}_p(e') = |\det M'|$. Il reste donc à montrer
$$|\Omega_p(b')(b)| = |\det(\mathrm{Gram}(b',b))| \leq 1.$$
Appliquons la partie I au couple $(V,V')$ : elle fournit des bases orthonormées $u$ de $V$ et $u'$ de $V'$ (questions 1.b et 3.a) avec $\det(\mathrm{Gram}(u,u')) = \prod_k\cos\theta_k \in [0,1]$ (questions 4.b et 4.c). Comme $b$ et $u$ sont deux bases orthonormées de $V$, la matrice $A$ définie par $b_i = \sum_k A_{ki}u_k$ (matrice de passage de $u$ à $b$) est **orthogonale**, donc $\det A = \pm 1$ ; de même $b'_j = \sum_l A'_{lj}u'_l$ avec $A'$ orthogonale. Par bilinéarité du produit scalaire :
$$\mathrm{Gram}(b,b')_{ij} = \sum_{k,l} A_{ki}A'_{lj}\langle u_k,u'_l\rangle, \quad \text{soit} \quad \mathrm{Gram}(b,b') = {}^tA\;\mathrm{Gram}(u,u')\;A'.$$
D'où $|\det(\mathrm{Gram}(b,b'))| = |\det A|\,|\det A'|\,\det(\mathrm{Gram}(u,u')) = \prod_k\cos\theta_k \leq 1$, et de même pour $\mathrm{Gram}(b',b)$ (transposée, question 6.b). Finalement
$$|\Omega_p(e)(e')| = |\det M|\,|\det M'|\,|\Omega_p(b')(b)| \leq \mathrm{vol}_p(e)\,\mathrm{vol}_p(e'). \qquad \square$$

**Commentaire du correcteur.** « Question peu traitée et dont la rédaction a de plus été fréquemment insuffisante. » La méthode est exactement celle du rapport : cas lié via 7.b, puis bases orthonormales, argument type 7.a, et « la fin de la partie 1 » pour majorer $|\Omega_p(b)(b')|$. Le passage par les matrices orthogonales $A, A'$ est ce qui relie les bases arbitraires $b,b'$ aux familles particulières $u,u'$ de la partie I : c'est lui qui manquait dans la plupart des copies.

---

# Partie III

$e = (e_1,\dots,e_d)$ base orthonormée de $E$, $1 \leq p \leq d$, $\mathcal{I}_p$ l'ensemble des $p$-uplets strictement croissants de $[\![1,d]\!]$, et $\langle\omega,\omega'\rangle = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\omega'(e_\alpha)$.

### Question 10.a

**Stratégie.** Décomposer chaque $u_j$ dans la base $e$, développer $\omega(u)$ par multilinéarité, éliminer les uplets non injectifs (lemme préliminaire (i)), et regrouper chaque uplet injectif sous la forme $\alpha\circ\sigma$ avec $\alpha\in\mathcal{I}_p$ et $\sigma\in\mathfrak{S}_p$ uniques ; on reconnaît alors la formule de Leibniz pour $\Omega_p(e_\alpha)(u)$.

**Rédaction.** Soit $\omega \in \mathcal{A}_p(E,\mathbb{R})$ et $u = (u_1,\dots,u_p) \in E^p$. Comme $e$ est une base orthonormée de $E$, $u_j = \sum_{i=1}^d \langle e_i,u_j\rangle\, e_i$ pour tout $j$. Par $p$-linéarité de $\omega$ :
$$\omega(u) = \sum_{(i_1,\dots,i_p)\in[\![1,d]\!]^p}\Big(\prod_{j=1}^p\langle e_{i_j},u_j\rangle\Big)\,\omega(e_{i_1},\dots,e_{i_p}).$$
Si $(i_1,\dots,i_p)$ n'est pas injectif, deux des vecteurs $e_{i_j}$ coïncident et $\omega(e_{i_1},\dots,e_{i_p}) = 0$ par le point (i) du lemme préliminaire. Si $(i_1,\dots,i_p)$ est injectif, notons $\alpha = (\alpha_1 < \dots < \alpha_p) \in \mathcal{I}_p$ le réordonnement croissant de $\{i_1,\dots,i_p\}$ : il existe une **unique** $\sigma \in \mathfrak{S}_p$ telle que $i_j = \alpha_{\sigma(j)}$ pour tout $j$. Alors $(e_{i_1},\dots,e_{i_p}) = e_\alpha\cdot\sigma$, donc $\omega(e_{i_1},\dots,e_{i_p}) = \epsilon(\sigma)\,\omega(e_\alpha)$. La correspondance $(i_1,\dots,i_p) \leftrightarrow (\alpha,\sigma)$ étant bijective entre uplets injectifs et $\mathcal{I}_p\times\mathfrak{S}_p$ :
$$\omega(u) = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\sum_{\sigma\in\mathfrak{S}_p}\epsilon(\sigma)\prod_{j=1}^p\langle e_{\alpha_{\sigma(j)}},u_j\rangle.$$
Or $\mathrm{Gram}(e_\alpha,u)_{i,j} = \langle e_{\alpha_i},u_j\rangle$, et la formule de Leibniz $\det A = \sum_\sigma\epsilon(\sigma)\prod_j A_{\sigma(j),j}$ donne précisément
$$\Omega_p(e_\alpha)(u) = \sum_{\sigma\in\mathfrak{S}_p}\epsilon(\sigma)\prod_{j=1}^p\langle e_{\alpha_{\sigma(j)}},u_j\rangle.$$
Donc $\omega(u) = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)(u)$ pour tout $u \in E^p$, c'est-à-dire
$$\omega = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha). \qquad \square$$

**Commentaire du correcteur.** « Question peu traitée. » Le jury exigeait « une justification combinatoire précise utilisant le caractère alterné pour vérifier que l'ensemble d'indexation était bien $\mathcal{I}_p$ » : la bijection (uplets injectifs) $\leftrightarrow \mathcal{I}_p\times\mathfrak{S}_p$ et l'élimination des uplets non injectifs sont les deux points payants.

### Question 10.b

**Stratégie.** Bilinéarité et symétrie sont immédiates ; le caractère défini positif découle de 10.a. Pour l'orthonormalité, le point subtil est $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$ : si $\alpha\neq\beta$, une ligne de $\mathrm{Gram}(e_\alpha,e_\beta)$ est nulle. La dimension est $\binom{d}{p}$.

**Rédaction.** *Produit scalaire.* L'application $(\omega,\omega')\mapsto\langle\omega,\omega'\rangle = \sum_\alpha\omega(e_\alpha)\omega'(e_\alpha)$ est bilinéaire (linéarité de l'évaluation $\omega\mapsto\omega(e_\alpha)$) et symétrique. Elle est positive : $\langle\omega,\omega\rangle = \sum_\alpha\omega(e_\alpha)^2 \geq 0$. Elle est définie : si $\langle\omega,\omega\rangle = 0$, alors $\omega(e_\alpha) = 0$ pour tout $\alpha\in\mathcal{I}_p$, et la question 10.a donne $\omega = 0$. C'est donc un produit scalaire sur $\mathcal{A}_p(E,\mathbb{R})$.

*Orthonormalité de $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$.* Calculons $\Omega_p(e_\alpha)(e_\beta) = \det(\mathrm{Gram}(e_\alpha,e_\beta))$ pour $\alpha,\beta\in\mathcal{I}_p$. Si $\alpha = \beta$, $\mathrm{Gram}(e_\alpha,e_\alpha) = I_p$ ($e$ orthonormée), déterminant $1$. Si $\alpha\neq\beta$, il existe un indice $\alpha_i \notin\{\beta_1,\dots,\beta_p\}$ ; alors la $i$-ème ligne de $\mathrm{Gram}(e_\alpha,e_\beta)$, de coefficients $\langle e_{\alpha_i},e_{\beta_j}\rangle$, est nulle ($e$ orthonormée), donc le déterminant est nul. Ainsi $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$, et
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle = \sum_{\gamma\in\mathcal{I}_p}\delta_{\alpha\gamma}\delta_{\beta\gamma} = \delta_{\alpha\beta}.$$
La famille $(\Omega_p(e_\alpha))_\alpha$ est donc orthonormée, en particulier libre ; elle est génératrice par la question 10.a : c'est une **base orthonormée** de $\mathcal{A}_p(E,\mathbb{R})$.

*Dimension.* $\dim\mathcal{A}_p(E,\mathbb{R}) = \mathrm{Card}(\mathcal{I}_p) = \dbinom{d}{p}$ (nombre de parties à $p$ éléments de $[\![1,d]\!]$, chacune ordonnée d'une unique façon croissante). $\square$

**Commentaire du correcteur.** Souvent traitée ; « le point le plus subtil était sans doute de remarquer que si $\alpha\neq\beta$, l'une au moins des colonnes [ou lignes] de la matrice $\mathrm{Gram}(e_\alpha,e_\beta)$ était nulle ». Le jury note que « le cardinal de $\mathcal{I}_p$ n'a pas toujours été calculé correctement » : c'est $\binom{d}{p}$, pas $\binom{d}{p}p!$.

### Question 10.c

**Stratégie.** Pour $p = d-1$, un élément de $\mathcal{I}_{d-1}$ est déterminé par l'unique indice manquant : on envoie la base orthonormée $(\Omega_{d-1}(e_{\alpha^{(i)}}))_i$ sur la base orthonormée $(e_i)_i$, et une application linéaire envoyant une base orthonormée sur une base orthonormée conserve le produit scalaire.

**Rédaction.** Pour $i \in [\![1,d]\!]$, notons $\alpha^{(i)} = (1,\dots,i-1,i+1,\dots,d) \in \mathcal{I}_{d-1}$ : l'application $i \mapsto \alpha^{(i)}$ est une bijection de $[\![1,d]\!]$ sur $\mathcal{I}_{d-1}$ (un $(d-1)$-uplet strictement croissant de $[\![1,d]\!]$ est déterminé par son unique indice manquant). En particulier $\dim\mathcal{A}_{d-1}(E,\mathbb{R}) = \binom{d}{d-1} = d = \dim E$.

Définissons l'application linéaire $\varphi : \mathcal{A}_{d-1}(E,\mathbb{R}) \to E$ par son action sur la base orthonormée de la question 10.b :
$$\varphi\big(\Omega_{d-1}(e_{\alpha^{(i)}})\big) = e_i, \qquad i \in [\![1,d]\!],$$
étendue par linéarité (définition légitime sur une base). Pour $\omega = \sum_i x_i\,\Omega_{d-1}(e_{\alpha^{(i)}})$ et $\omega' = \sum_i y_i\,\Omega_{d-1}(e_{\alpha^{(i)}})$, on a, les deux familles étant orthonormées dans leurs espaces respectifs :
$$\langle\varphi(\omega),\varphi(\omega')\rangle = \Big\langle\sum_i x_ie_i,\sum_i y_ie_i\Big\rangle = \sum_{i=1}^d x_iy_i = \langle\omega,\omega'\rangle.$$
$\varphi$ conserve le produit scalaire (donc la norme) et envoie une base sur une base : c'est une **isométrie linéaire bijective** entre $\mathcal{A}_{d-1}(E,\mathbb{R})$ et $E$. $\square$

**Commentaire du correcteur.** « Question très peu traitée. » L'idée clef est exactement celle du rapport : l'indice manquant. (Pour la culture : $\varphi^{-1}$ est, au signe près, l'opérateur de Hodge — hors programme, aucune référence n'était attendue.)

### Question 11

**Stratégie.** Appliquer la formule de décomposition 10.a à $\omega = \Omega_p(u)$, évaluer en $v$, et utiliser la symétrie 6.b pour reconnaître le produit scalaire.

**Rédaction.** Par la question 6.a, $\Omega_p(u) \in \mathcal{A}_p(E,\mathbb{R})$ ; la question 10.a donne donc
$$\Omega_p(u) = \sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha).$$
En évaluant en $v \in E^p$, puis en utilisant $\Omega_p(e_\alpha)(v) = \Omega_p(v)(e_\alpha)$ (question 6.b) :
$$\Omega_p(u)(v) = \sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha)(v) = \sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha) = \langle\Omega_p(u),\Omega_p(v)\rangle,$$
par définition (1) du produit scalaire. $\square$

**Commentaire du correcteur.** Question « trop souvent mal rédigée, notamment sans donner de détails sur les calculs faits ni référence aux questions précédentes » : les citations de 6.a, 6.b et 10.a sont précisément ce qui était valorisé.

### Question 12

**Stratégie.** Les deux produits scalaires (construits sur deux bases orthonormées $e$ et $f$) coïncident sur la famille génératrice $(\Omega_p(u))_{u\in E^p}$ d'après la question 11, puisque $\Omega_p(u)(v) = \det(\mathrm{Gram}(u,v))$ ne dépend que du produit scalaire de $E$. La bilinéarité conclut.

**Rédaction.** Soit $f = (f_1,\dots,f_d)$ une autre base orthonormée de $E$, et notons $\langle\cdot,\cdot\rangle_e$ et $\langle\cdot,\cdot\rangle_f$ les deux formes définies par (1) à partir de $e$ et de $f$ : ce sont deux produits scalaires sur $\mathcal{A}_p(E,\mathbb{R})$ (question 10.b, dont la preuve n'utilise que l'orthonormalité de la base).

La question 11, valable pour **toute** base orthonormée, donne pour tous $u,v \in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e = \Omega_p(u)(v) = \langle\Omega_p(u),\Omega_p(v)\rangle_f,$$
et la quantité centrale $\Omega_p(u)(v) = \det\big((\langle u_i,v_j\rangle)_{i,j}\big)$ ne dépend que du produit scalaire de $E$.

Or, d'après la question 10.b, la famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ — formée d'éléments de la forme $\Omega_p(u)$, $u \in E^p$ — engendre $\mathcal{A}_p(E,\mathbb{R})$. Soient $\omega, \omega' \in \mathcal{A}_p(E,\mathbb{R})$ : décomposons $\omega = \sum_\alpha\lambda_\alpha\Omega_p(e_\alpha)$ et $\omega' = \sum_\beta\mu_\beta\Omega_p(e_\beta)$. Par bilinéarité des deux formes :
$$\langle\omega,\omega'\rangle_e = \sum_{\alpha,\beta}\lambda_\alpha\mu_\beta\,\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle_e = \sum_{\alpha,\beta}\lambda_\alpha\mu_\beta\,\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle_f = \langle\omega,\omega'\rangle_f.$$
Les deux produits scalaires coïncident : **le produit scalaire (1) ne dépend que du produit scalaire de $E$, et non du choix de la base orthonormée.** $\square$

**Commentaire du correcteur.** « Traitée majoritairement dans les meilleures copies. » L'idée attendue est celle du rapport : « réécrire le produit scalaire $\langle\Omega_p(u),\Omega_p(v)\rangle$ en termes de $\Omega_p(u)(v)$ et justifier que ce dernier terme ne dépendait que du produit scalaire choisi sur $E$ », puis conclure par densité linéaire (famille génératrice) et bilinéarité.

---

# Partie IV

### Question 13.a

**Stratégie.** Équivalence par double implication. ($\Leftarrow$) : conséquence directe de 7.a. ($\Rightarrow$) : montrer que $\Omega_p(e)$ *détermine* $\mathrm{Vect}(e)$, via la caractérisation $x \perp \mathrm{Vect}(e) \iff \Omega_p(e)(x,w_2,\dots,w_p) = 0$ pour tous $w_2,\dots,w_p$.

**Rédaction.** Notons que $\Omega_p(e) \neq 0$ et $\Omega_p(e') \neq 0$ (question 7.b, familles libres) ; la colinéarité signifie donc $\Omega_p(e') = \lambda\,\Omega_p(e)$ avec $\lambda \neq 0$.

**($\Leftarrow$)** Supposons $V := \mathrm{Vect}(e) = \mathrm{Vect}(e')$. Les deux familles, libres de cardinal $p$, sont des bases de $V$ : chaque $e'_i$ s'écrit $e'_i = \sum_j M_{ij}e_j$ avec $M$ inversible. La question 7.a donne $\Omega_p(e') = \det(M)\,\Omega_p(e)$ avec $\det M \neq 0$ : les deux formes sont colinéaires.

**($\Rightarrow$)** Établissons d'abord, pour toute famille libre $e$ de sous-espace engendré $V$ :
$$(\ast)\qquad \forall x \in E,\quad \Big(x \in V^\perp \iff \forall (w_2,\dots,w_p)\in E^{p-1},\ \Omega_p(e)(x,w_2,\dots,w_p) = 0\Big)$$
(pour $p = 1$, lire : $\Omega_1(e)(x) = \langle e_1,x\rangle = 0$, et $(\ast)$ est immédiat ; supposons $p \geq 2$).

*Sens direct de $(\ast)$* : si $x \perp V$, la première colonne de $\mathrm{Gram}(e,(x,w_2,\dots,w_p))$, de coefficients $\langle e_i,x\rangle$, est nulle, donc le déterminant est nul.

*Sens réciproque, par contraposée* : soit $x \notin V^\perp$ ; décomposons $x = x_V + x_\perp$ avec $x_V \in V\setminus\{0\}$, $x_\perp \in V^\perp$. Complétons $x_V$ en une base $v = (x_V,v_2,\dots,v_p)$ de $V$ (théorème de la base incomplète). Comme $\langle e_i,x\rangle = \langle e_i,x_V\rangle$ pour tout $i$, la linéarité de $\Omega_p(e)$ en la première variable (question 6.a) donne $\Omega_p(e)(x,v_2,\dots,v_p) = \Omega_p(e)(x_V,v_2,\dots,v_p) = \Omega_p(e)(v)$. Or $e$ et $v$ sont deux bases de $V$ : écrivons $v_i = \sum_j N_{ij}e_j$, $N$ inversible ; alors par les questions 6.b puis 7.a :
$$\Omega_p(e)(v) = \Omega_p(v)(e) = \det(N)\,\Omega_p(e)(e) = \det(N)\,\mathrm{vol}_p(e)^2 \neq 0,$$
puisque $\det N \neq 0$ et $\mathrm{vol}_p(e)^2 = \det(M)^2 > 0$ ($e$ libre, calcul de 7.c avec $M$ inversible). Donc il existe $(w_2,\dots,w_p)$ avec $\Omega_p(e)(x,w_2,\dots,w_p) \neq 0$, ce qui prouve $(\ast)$.

Concluons : si $\Omega_p(e') = \lambda\,\Omega_p(e)$ avec $\lambda \neq 0$, les ensembles d'annulation des deux formes au sens de $(\ast)$ coïncident, donc $\mathrm{Vect}(e')^\perp = \mathrm{Vect}(e)^\perp$, et en prenant l'orthogonal (en dimension finie, $(F^\perp)^\perp = F$) :
$$\mathrm{Vect}(e) = \mathrm{Vect}(e'). \qquad \square$$

**Commentaire du correcteur.** « Question très peu traitée dans son intégralité, essentiellement dans les meilleures copies. » Le rapport confirme la dissymétrie : un sens est « une conséquence facile de la question 7a », l'autre « bien plus délicate » et mobilise plusieurs parties du sujet. La caractérisation $(\ast)$ de $V^\perp$ par les zéros de $\Omega_p(e)$ est le cœur de la preuve ; les deux sens de l'équivalence et les deux sens de $(\ast)$ doivent être clairement séparés.

### Question 13.b

**Stratégie.** Existence : $\Psi(V,C) = \Omega_p(b)$ pour $b \in C$ orthonormée (une telle base existe : Gram-Schmidt préserve l'orientation). Unicité : tester en $e = b$, où $\mathrm{vol}_p(b) = 1$.

**Rédaction.** *Existence d'une base orthonormée dans $C$.* Soit $e^0 \in C$ une base de $V$. Le procédé de Gram-Schmidt fournit une base orthonormée $b$ de $V$ dont la matrice de passage depuis $e^0$ est triangulaire supérieure à coefficients diagonaux strictement positifs, donc de déterminant $> 0$ : $\det_{e^0}(b) > 0$, donc $b \in C$.

*Existence de $\Psi(V,C)$.* Posons $\Psi(V,C) = \Omega_p(b)$. Soit $e \in C$ quelconque : $e$ et $b$ sont deux bases de $V$, écrivons $e_i = \sum_j M_{ij}b_j$. Par la question 7.a, $\Omega_p(e) = \det(M)\,\Omega_p(b)$. Or $\det M = \det({}^tM) = \det(P_b^e) = \det\nolimits_b(e) > 0$ car $b$ et $e$ sont dans la même classe $C$ ; et par la question 9.a, $\mathrm{vol}_p(e) = |\det(P_b^e)| = \det(P_b^e) = \det M$. Donc
$$\Omega_p(e) = \mathrm{vol}_p(e)\,\Omega_p(b) = \mathrm{vol}_p(e)\,\Psi(V,C).$$

*Unicité.* Si $\Psi'$ convient aussi, l'égalité pour $e = b \in C$ donne, avec $\mathrm{vol}_p(b) = 1$ (question 8.a) : $\Psi' = \Omega_p(b) = \Psi(V,C)$. $\square$

**Commentaire du correcteur.** « Question peu traitée. » Le rapport décrit exactement ce schéma : unicité via $\mathrm{vol}_p(b) = 1$ pour une base orthonormale, existence via $\Omega_p(b)$. Ne pas oublier de justifier qu'une base orthonormée *de la classe $C$* existe (Gram-Schmidt préserve l'orientation : déterminant triangulaire positif).

### Question 14.a

**Stratégie.** Norme $1$ : par la question 11, $\|\Omega_p(b)\|^2 = \Omega_p(b)(b) = 1$. Injectivité : l'égalité $\Psi(V,C) = \Psi(V',C')$ donne la colinéarité, donc $V = V'$ par 13.a, puis un argument de signe ($\det M = 1 > 0$) identifie les orientations.

**Rédaction.** Soit $(V,C) \in \widetilde{\mathrm{Gr}}(p,E)$ et $b \in C$ une base orthonormée de $V$ (question 13.b), de sorte que $\Psi(V,C) = \Omega_p(b)$.

*Norme.* Par la question 11 puis 8.a :
$$\|\Psi(V,C)\|^2 = \langle\Omega_p(b),\Omega_p(b)\rangle = \Omega_p(b)(b) = \det(\mathrm{Gram}(b,b)) = 1.$$
Donc $\Psi$ est à valeurs dans la sphère unité de $\mathcal{A}_p(E,\mathbb{R})$.

*Injectivité.* Supposons $\Psi(V,C) = \Psi(V',C')$, soit $\Omega_p(b) = \Omega_p(b')$ pour des bases orthonormées $b \in C$, $b' \in C'$. Ces deux formes non nulles (question 7.b) sont en particulier colinéaires : la question 13.a donne $V = \mathrm{Vect}(b) = \mathrm{Vect}(b') = V'$. Alors $b$ et $b'$ sont deux bases de $V$ : $b'_i = \sum_j M_{ij}b_j$, et la question 7.a donne $\Omega_p(b') = \det(M)\,\Omega_p(b)$. Comme $\Omega_p(b') = \Omega_p(b) \neq 0$, on a $\det M = 1 > 0$, donc $\det_b(b') = \det({}^tM) = \det M > 0$ : $b$ et $b'$ sont dans la même classe d'orientation, c'est-à-dire $C = C'$. Donc $(V,C) = (V',C')$ : $\Psi$ est injective. $\square$

**Commentaire du correcteur.** « Question très rarement traitée. » Schéma conforme au rapport : « la condition sur la norme découlait des calculs de $\det(\mathrm{Gram}(e,e))$ pour une famille orthonormale. L'injectivité était une conséquence de 13a et d'un argument de signe garantissant que les orientations coïncidaient. »

### Question 14.b

**Stratégie.** $\mathcal{A}_p(E,\mathbb{R})$ est de dimension finie : on montre la compacité par la propriété de Bolzano-Weierstrass. D'une suite de l'image, on extrait — par extractions successives, en nombre fini $p$, grâce à la compacité de la sphère unité de $E$ — des bases orthonormées convergeant vecteur par vecteur ; la limite est encore orthonormée (continuité du produit scalaire), et la continuité de $\Omega_p$ (application multilinéaire en dimension finie) conclut.

**Rédaction.** Posons $X = \Psi(\widetilde{\mathrm{Gr}}(p,E)) \subset \mathcal{A}_p(E,\mathbb{R})$, espace de dimension finie $\binom{d}{p}$ (question 10.b). Montrons que toute suite de $X$ admet une suite extraite convergeant dans $X$ (propriété de Bolzano-Weierstrass).

Soit $(x_n)$ une suite de $X$ : pour chaque $n$, $x_n = \Psi(V_n,C_n) = \Omega_p(b^{(n)})$ où $b^{(n)} = (b^{(n)}_1,\dots,b^{(n)}_p)$ est une base orthonormée de $V_n$ appartenant à $C_n$ (question 13.b). Chaque suite $(b^{(n)}_i)_n$ est à valeurs dans la sphère unité de $E$, compacte (fermée bornée en dimension finie). Procédons par **extractions successives** : une première extraction $\varphi_1$ rend $(b^{(\varphi_1(n))}_1)$ convergente vers un $b_1$ ; une extraction $\varphi_2$ de $\varphi_1$ rend de plus $(b_2^{(\cdot)})$ convergente vers $b_2$ ; après $p$ extractions (en nombre **fini**, l'argument est légitime), on obtient une extractrice $\varphi$ telle que $b^{(\varphi(n))}_i \xrightarrow[n\to\infty]{} b_i$ pour tout $i \in [\![1,p]\!]$.

*La famille limite $b = (b_1,\dots,b_p)$ est orthonormée* : le produit scalaire étant continu (bilinéaire en dimension finie), $\langle b_i,b_j\rangle = \lim_n\langle b^{(\varphi(n))}_i,b^{(\varphi(n))}_j\rangle = \delta_{ij}$. En particulier $b$ est libre ; posons $V = \mathrm{Vect}(b)$, de dimension $p$, et $C$ l'orientation de $V$ contenant $b$. Par la question 13.b, $\Omega_p(b) = \mathrm{vol}_p(b)\Psi(V,C) = \Psi(V,C) \in X$.

*Convergence* : l'application $\Omega_p : E^p \to \mathcal{A}_p(E,\mathbb{R})$ est $p$-linéaire (question 6.c) entre espaces de dimension finie, donc **continue** (continuité des applications multilinéaires en dimension finie, cours). Ainsi
$$x_{\varphi(n)} = \Omega_p\big(b^{(\varphi(n))}\big) \xrightarrow[n\to\infty]{} \Omega_p(b) = \Psi(V,C) \in X.$$
Toute suite de $X$ a une valeur d'adhérence dans $X$ : $X$ est **compact**. $\square$

**Commentaire du correcteur.** « Question difficile très rarement traitée. » La méthode est celle du rapport : « critère séquentiel, en choisissant des bases orthonormales $e^{(n)}$ [...] puis en faisant une extraction diagonale [ici : extractions successives, en nombre fini] en utilisant la compacité de la sphère unité de $E$ ». Le rapport admet aussi fermé + borné, le caractère borné venant de 14.a — mais le caractère fermé exige de toute façon l'argument séquentiel ci-dessus. Ne pas oublier de justifier la continuité de $\Omega_p$ ni l'orthonormalité de la famille limite.

### Question 15

**Stratégie.** Équivalence par double implication. Si $p = d$ : l'image est une paire $\{\omega,-\omega\}$, non connexe par arcs (image continue d'un connexe par arcs dans $\mathbb{R}$ = intervalle). Si $p \leq d-1$ : on relie deux points quelconques par concaténation de trois chemins, en exploitant (i) la rotation simultanée des plans deux à deux orthogonaux $W_k$ de la partie I (questions 3.d et 4.a) pour passer d'un sous-espace à l'autre, (ii) la rotation d'un vecteur de base à travers un vecteur normal unitaire (qui existe car $\dim V^\perp = d-p \geq 1$) pour renverser une orientation.

**Rédaction.** Notons $X = \Psi(\widetilde{\mathrm{Gr}}(p,E))$.

**Cas $p = d$ : $X$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, qui possède exactement deux orientations $C^+$ et $C^-$. Soit $b \in C^+$ une base orthonormée et $\tilde b = (-b_1,b_2,\dots,b_d)$ : $\tilde b$ est une base orthonormée avec $\det_b(\tilde b) = -1 < 0$, donc $\tilde b \in C^-$, et par linéarité de $\Omega_d$ en la première variable (question 6.c),
$$\Psi(E,C^-) = \Omega_d(\tilde b) = -\Omega_d(b) = -\Psi(E,C^+).$$
Donc $X = \{\omega,-\omega\}$ avec $\omega = \Omega_d(b) \neq 0$ (question 7.b) : deux points distincts. Supposons qu'un chemin continu $\gamma : [0,1] \to X$ joigne $\omega$ à $-\omega$. L'application $t \mapsto \langle\gamma(t),\omega\rangle$ est continue sur $[0,1]$, connexe par arcs, donc son image est connexe par arcs dans $\mathbb{R}$, c'est-à-dire un **intervalle** (cours). Or cette image est incluse dans $\{\|\omega\|^2,-\|\omega\|^2\}$ et contient ces deux valeurs : un intervalle les contenant contiendrait $0$, contradiction. Donc $X$ n'est pas connexe par arcs.

**Cas $p \leq d-1$ : $X$ est connexe par arcs.** La relation « être joints par un chemin continu dans $X$ » étant une relation d'équivalence (cours), il suffit de relier deux points quelconques par concaténation.

*Chemin de retournement (utilise $p \leq d-1$).* Soit $b$ une base orthonormée d'un sous-espace $V$ de dimension $p$. Comme $\dim V^\perp = d-p \geq 1$, choisissons $n \in V^\perp$ unitaire, et posons, pour $t \in [0,1]$,
$$\beta(t) = \big(\cos(\pi t)\,b_1 + \sin(\pi t)\,n,\ b_2,\dots,b_p\big).$$
Pour chaque $t$, $\beta(t)$ est orthonormée : son premier vecteur est unitaire ($b_1 \perp n$, Pythagore) et orthogonal aux $b_j$, $j\geq 2$ (car $b_1 \perp b_j$ et $n \perp V \ni b_j$). Donc $\Omega_p(\beta(t)) \in X$ pour tout $t$ (question 13.b, comme en 14.b). L'application $t\mapsto\beta(t)$ est continue, et $\Omega_p$ est continue (multilinéaire en dimension finie, cf. 14.b) : $t\mapsto\Omega_p(\beta(t))$ est un chemin continu dans $X$, d'extrémités $\Omega_p(b)$ et $\Omega_p(-b_1,b_2,\dots,b_p) = -\Omega_p(b)$. **Tout point $\omega_0$ de $X$ est donc relié à $-\omega_0$ dans $X$.**

*Chemin entre sous-espaces.* Soient $(V,C)$ et $(V',C')$ deux sous-espaces orientés, et $u$, $u'$ les familles de la partie I associées au couple $(V,V')$ : $u$ est une base orthonormée de $V$ (question 3.a), $u'$ de $V'$ (par symétrie, cf. 3.d), les plans $W_k = \mathrm{Vect}(u_k,u'_k)$ sont deux à deux orthogonaux (question 3.d) et $\langle u_k,u'_k\rangle = \cos\theta_k$, $\theta_k \in [0,\pi/2]$ (question 4.a). Pour chaque $k$ : si $\theta_k = 0$, alors $u'_k = u_k$ (cas d'égalité de Cauchy-Schwarz) et on pose $u_k(t) = u_k$ pour tout $t$ ; sinon $\sin\theta_k \neq 0$ et le vecteur
$$w_k = \frac{u'_k - \cos\theta_k\,u_k}{\sin\theta_k} \in W_k$$
est unitaire et orthogonal à $u_k$ (calculs directs : $\|u'_k-\cos\theta_k u_k\|^2 = 1 - \cos^2\theta_k = \sin^2\theta_k$ et $\langle w_k,u_k\rangle = (\cos\theta_k - \cos\theta_k)/\sin\theta_k = 0$) ; on pose alors
$$u_k(t) = \cos(t\theta_k)\,u_k + \sin(t\theta_k)\,w_k \in W_k, \qquad t \in [0,1].$$
Pour tout $t$, chaque $u_k(t)$ est unitaire (combinaison de deux vecteurs orthonormés de $W_k$), et $u_k(t) \perp u_l(t)$ pour $k \neq l$ car $u_k(t) \in W_k \perp W_l \ni u_l(t)$ (question 3.d) : la famille $u(t) = (u_1(t),\dots,u_p(t))$ est **orthonormée**. De plus $u(0) = u$ et $u(1) = u'$ (car $\cos\theta_k u_k + \sin\theta_k w_k = u'_k$). Comme ci-dessus, $t \mapsto \Omega_p(u(t))$ est un chemin continu dans $X$ reliant $\Omega_p(u) = \Psi(V,C_u)$ à $\Omega_p(u') = \Psi(V',C_{u'})$, où $C_u$, $C_{u'}$ désignent les orientations définies par $u$ et $u'$.

*Conclusion.* Soient $x = \Psi(V,C)$ et $x' = \Psi(V',C')$ deux points de $X$. On a $x = \pm\Omega_p(u)$ (selon que $C = C_u$ ou non) et $x' = \pm\Omega_p(u')$. Par le chemin de retournement, $x$ est relié à $\Omega_p(u)$ dans $X$ (chemin constant si $x = \Omega_p(u)$) ; $\Omega_p(u)$ est relié à $\Omega_p(u')$ ; et $\Omega_p(u')$ est relié à $x'$. Par transitivité, $x$ et $x'$ sont reliés dans $X$ : $X$ est connexe par arcs.

**Conclusion : $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est connexe par arcs si et seulement si $p \leq d-1$.** $\square$

[Figure : pour $p=1$, $d=2$, les deux vecteurs unitaires $u_1$ et $u'_1$ dirigeant deux droites orientées de $\mathbb{R}^2$, et l'arc de cercle $u_1(t)$ tournant de l'un vers l'autre dans le plan $W_1$ ; à côté, le retournement de $b_1$ en $-b_1$ à travers un vecteur normal $n$, impossible si $p=d$.]

**Commentaire du correcteur.** « Question très peu traitée et difficile. Le fait que $p=d$ implique la non-connexité par arcs était la partie la plus accessible de la preuve. » Même un candidat pressé pouvait donc engranger des points en traitant le seul cas $p = d$ (deux points $\{\omega,-\omega\}$, non connexe par arcs via le théorème des valeurs intermédiaires/intervalles). Le sens difficile mobilise toute la mécanique de la partie I — c'est l'objet de l'indication renvoyant à la question 3.d : l'orthogonalité deux à deux des plans $W_k$ est exactement ce qui garantit que la famille tournée reste orthonormée à chaque instant.