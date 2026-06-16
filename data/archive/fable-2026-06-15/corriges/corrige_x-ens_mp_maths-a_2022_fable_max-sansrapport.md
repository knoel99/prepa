# Concours X–ENS 2022 — Mathématiques A (XLSR) — Filière MP
## Corrigé de référence

**Thème et fil directeur.** Le problème construit, pour un espace euclidien $E$ de dimension $d$, le *plongement de Plücker* de la grassmannienne orientée $\widetilde{\mathrm{Gr}}(p,E)$ (ensemble des sous-espaces orientés de dimension $p$) dans la sphère unité de l'espace $\mathcal{A}_p(E,\mathbb{R})$ des formes $p$-linéaires alternées. La partie I établit, par une cascade de problèmes d'optimisation sur des compacts, l'existence des *angles principaux* $\theta_1\le\cdots\le\theta_p$ entre deux sous-espaces de dimension $p$. La partie II développe le calcul des déterminants de Gram : $p$-volumes, inégalité de Hadamard, et une inégalité de type Cauchy–Schwarz $|\Omega_p(e)(e')|\le\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')$ qui réinvestit la partie I. La partie III munit $\mathcal{A}_p(E,\mathbb{R})$ d'un produit scalaire canonique de dimension $\binom dp$. La partie IV en déduit que l'image de la grassmannienne orientée est une partie compacte de la sphère unité, connexe par arcs si et seulement si $p\le d-1$.

## Carte stratégique

**Avertissement.** Le rapport du jury de cette épreuve ne figure pas dans le dossier fourni : aucune statistique officielle (moyenne, barème, taux de réussite, seuils) ne peut donc être citée ici, et aucune ne le sera. Les indications stratégiques ci-dessous relèvent de l'analyse du correcteur sur le seul texte du sujet.

- **Physionomie.** Quinze questions en quatre parties, de difficulté très graduée : beaucoup de questions en « Vérifier » ou « Calculer » (5, 6.b, 7.c, 8.a, 14.a) qui doivent être traitées vite et juste, et quelques questions de véritable synthèse.
- **Dépendances.** (4) repose sur (3.d) ; (9.b) réinvestit toute la partie I ; (11) et (12) reposent sur (10.a) ; (15) mobilise (3.d), (13), (14). Les parties II et III sont largement indépendantes de la partie I (à l'exception de 9.b) : un candidat bloqué en I peut engranger l'essentiel de II–III.
- **Questions discriminantes** (à mon analyse) : 1.b (récurrence avec compacité, à rédiger sans approximation), 2 (cas d'égalité de Cauchy–Schwarz itéré), 3.b (argument variationnel « dérivée nulle au maximum »), 3.d (symétrie des rôles, à justifier explicitement), 9.b (assemblage I + II), 10.a (détermination d'une forme alternée par ses valeurs sur les $p$-uplets croissants de la base), 13.a (lecture du sous-espace engendré sur $\Omega_p(e)$), 15 (synthèse topologique finale).
- **Ordre conseillé.** Traitement linéaire, en sécurisant d'abord les questions proches du cours (1.a, 3.a, 4.b–c, 5–8, 10–12) ; ne pas s'enliser sur 3.b–3.d (les résultats peuvent être admis pour avancer, en le signalant). La partie IV récompense ceux qui ont compris la mécanique « $\Omega_p$ et matrices de passage » de la partie II.

---

# Partie I

Dans toute la partie, $V$ et $V'$ sont deux sous-espaces de $E$ de dimension $p\ge1$.

### Question 1.a

**Stratégie.** Une borne supérieure n'est un maximum que si elle est atteinte : on l'obtient ici par compacité du produit des sphères unité (fermées bornées en dimension finie) et continuité du produit scalaire, sans oublier la non-vacuité.

**Rédaction.** Notons $S=\{a\in V:\|a\|=1\}$ et $S'=\{a'\in V':\|a'\|=1\}$. Comme $\dim V=\dim V'=p\ge1$, ces sphères sont non vides. $S$ est une partie bornée de $V$ et fermée (image réciproque du fermé $\{1\}$ par l'application continue $a\mapsto\|a\|$) ; $V$ étant de dimension finie, $S$ est compacte (caractérisation des compacts en dimension finie), de même que $S'$. Le produit $S\times S'$ est donc compact (produit fini de compacts) et non vide. L'application $(a,a')\mapsto\langle a,a'\rangle$ est bilinéaire sur le produit $E\times E$ d'espaces de dimension finie, donc continue. D'après le théorème des bornes atteintes, elle atteint sa borne supérieure sur $S\times S'$ :

**il existe $u_1\in V$, $u'_1\in V'$ unitaires tels que $\langle u_1,u'_1\rangle=\sup\{\langle a,a'\rangle\mid (a,a')\in V\times V',\ \|a\|=\|a'\|=1\}$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Les trois points qui valent les points sont précisément : non-vacuité, compacité justifiée (fermé **et** borné **et** dimension finie), continuité justifiée. Affirmer « le sup existe car la fonction est bornée » sans dire qu'il est *atteint* est l'écueil type.

### Question 1.b

**Stratégie.** Récurrence sur $k$ : au rang $k$, on optimise sur les sphères unité des orthogonaux, dans $V$ et $V'$, des vecteurs déjà construits ; ces sphères sont des sphères de sous-espaces de dimension $p-(k-1)\ge1$, donc compactes non vides, et l'on rejoue la question 1.a.

**Rédaction.** Montrons par récurrence sur $k\in\{1,\dots,p\}$ la propriété $H_k$ : « il existe des familles orthonormées $(u_1,\dots,u_k)$ dans $V$ et $(u'_1,\dots,u'_k)$ dans $V'$ vérifiant (i), et (ii) pour tous les rangs $2,\dots,k$ ».

*Initialisation.* $H_1$ est la question 1.a (une famille réduite à un vecteur unitaire est orthonormée).

*Hérédité.* Soit $2\le k\le p$ ; supposons $H_{k-1}$. Posons $F_k=\mathrm{Vect}(u_1,\dots,u_{k-1})$ et $F'_k=\mathrm{Vect}(u'_1,\dots,u'_{k-1})$, sous-espaces de $V$ et $V'$ de dimension $k-1$ (familles orthonormées, donc libres). Posons $V_k=V\cap F_k^{\perp}$ : c'est l'orthogonal de $F_k$ dans l'espace euclidien $V$, donc (dimension de l'orthogonal en dimension finie) $\dim V_k=p-(k-1)\ge1$ ; de même $\dim V'_k=p-(k-1)\ge1$ avec $V'_k=V'\cap F_k'^{\perp}$. L'ensemble des couples admissibles du rang $k$,
$$\mathcal C_k=\{(a,a')\in V\times V' : \|a\|=\|a'\|=1,\ \langle a,u_l\rangle=\langle a',u'_l\rangle=0,\ 1\le l\le k-1\},$$
est exactement $S_k\times S'_k$, produit des sphères unité de $V_k$ et $V'_k$ : il est compact non vide, comme en 1.a. Le théorème des bornes atteintes appliqué à $(a,a')\mapsto\langle a,a'\rangle$, continue, fournit $(u_k,u'_k)\in\mathcal C_k$ réalisant le supremum du rang $k$ : c'est la condition (ii). Par construction, $u_k\in V$ est unitaire et orthogonal à $u_1,\dots,u_{k-1}$ : la famille $(u_1,\dots,u_k)$ est orthonormée ; de même $(u'_1,\dots,u'_k)$. D'où $H_k$.

**$H_p$ fournit les familles orthonormées $u$ et $u'$ demandées.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Le point névralgique est l'identification de l'ensemble des contraintes à un produit de sphères de sous-espaces *de dimension $\ge1$* : sans la minoration $\dim V_k\ge1$, le supremum porte potentiellement sur l'ensemble vide et l'argument s'effondre (règle des cas dégénérés).

### Question 2

**Stratégie.** Sur les vecteurs unitaires, $\langle a,a'\rangle\le1$ avec égalité si et seulement si $a=a'$ (identité $\|a-a'\|^2=2-2\langle a,a'\rangle$). On exhibe, par récurrence, un vecteur unitaire de $V\cap V'$ admissible au rang $k$ : le supremum vaut alors $1$ et le cas d'égalité conclut.

**Rédaction.** Notons $m=\dim(V\cap V')\ge1$ et $s_k=\langle u_k,u'_k\rangle$ le supremum du rang $k$. Pour tous $a,a'$ unitaires, Cauchy–Schwarz donne $\langle a,a'\rangle\le1$, et $\|a-a'\|^2=2-2\langle a,a'\rangle$ montre que $\langle a,a'\rangle=1\iff a=a'$ ; en particulier $s_k\le1$ pour tout $k$.

Montrons par récurrence sur $k\in\{1,\dots,m\}$ : $P(k)$ : « $u_l=u'_l\in V\cap V'$ pour tout $l\le k$ ».

Soit $1\le k\le m$, et supposons $P(k-1)$ (assertion vide si $k=1$). Posons $G_k=(V\cap V')\cap\mathrm{Vect}(u_1,\dots,u_{k-1})^{\perp}$. Par $P(k-1)$, $(u_1,\dots,u_{k-1})$ est une famille orthonormée de $V\cap V'$, donc $G_k$ est l'orthogonal dans $V\cap V'$ d'un sous-espace de dimension $k-1$ : $\dim G_k=m-(k-1)\ge1$. Choisissons $w\in G_k$ unitaire. Alors $w\in V$, $w\in V'$, $\|w\|=1$, $\langle w,u_l\rangle=0$ et $\langle w,u'_l\rangle=\langle w,u_l\rangle=0$ pour $l<k$ (hypothèse $u'_l=u_l$) : le couple $(w,w)$ est admissible au rang $k$, donc $s_k\ge\langle w,w\rangle=1$. Ainsi $s_k=1=\langle u_k,u'_k\rangle$, et comme $u_k,u'_k$ sont unitaires, $u_k=u'_k$ ; ce vecteur appartient à $V$ et à $V'$, donc à $V\cap V'$. D'où $P(k)$.

**Conclusion : $u_k=u'_k$ pour tout $1\le k\le\dim(V\cap V')$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Deux pièges : oublier de vérifier que $(w,w)$ satisfait *toutes* les contraintes du rang $k$ (dont $\langle w,u'_l\rangle=0$, qui exige l'hypothèse de récurrence $u'_l=u_l$) ; et conclure $u_k=u'_k$ depuis $\langle u_k,u'_k\rangle=1$ sans invoquer le cas d'égalité (vecteurs unitaires).

### Question 3.a

**Stratégie.** Famille orthonormée donc libre, de cardinal $p=\dim V$.

**Rédaction.** Par construction (question 1.b), $u=(u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$ ; elle est donc libre. Comme elle compte $p=\dim V$ vecteurs, **$u$ est une base orthonormée de $V$.** Par le même argument, $u'$ est une base orthonormée de $V'$ (remarque utile pour la suite). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Question immédiate ; noter au passage le résultat symétrique pour $u'$ évite de devoir y revenir en 4.c.

### Question 3.b

**Stratégie.** Argument variationnel : la famille perturbée $u_k(t)=\frac{u_k+tu_l}{\|u_k+tu_l\|}$ reste admissible dans le problème d'optimisation du rang $k$, donc $t\mapsto\langle u_k(t),u'_k\rangle$ admet un maximum global en $t=0$, point intérieur de $\mathbb{R}$ : sa dérivée en $0$, qui vaut $\langle u_l,u'_k\rangle$, est nulle.

**Rédaction.** Fixons $k\in\{1,\dots,p-1\}$ et $l\in\{k+1,\dots,p\}$. Comme $u_k\perp u_l$ et $\|u_k\|=\|u_l\|=1$, on a $\|u_k+tu_l\|^2=1+t^2>0$ pour tout $t\in\mathbb{R}$ : le vecteur $u_k(t)=\dfrac{u_k+tu_l}{\sqrt{1+t^2}}$ est bien défini, appartient à $V$ et est unitaire. Pour $1\le j\le k-1$ :
$$\langle u_k(t),u_j\rangle=\frac{\langle u_k,u_j\rangle+t\langle u_l,u_j\rangle}{\sqrt{1+t^2}}=0,$$
car $u$ est orthonormée et $j<k<l$. Comme $u'_k$ vérifie ses propres contraintes par construction, le couple $(u_k(t),u'_k)$ est admissible au rang $k$, donc pour tout $t\in\mathbb{R}$ :
$$\varphi(t):=\langle u_k(t),u'_k\rangle=\frac{\langle u_k,u'_k\rangle+t\,\langle u_l,u'_k\rangle}{\sqrt{1+t^2}}\ \le\ \langle u_k,u'_k\rangle=\varphi(0).$$
[Figure : sur le cercle unité du plan $\mathrm{Vect}(u_k,u_l)$, le point $u_k(t)$ décrit un arc passant par $u_k$ en $t=0$ ; la fonction « produit scalaire avec $u'_k$ » y est maximale en $u_k$.]

La fonction $\varphi$ est dérivable sur $\mathbb{R}$ (opérations sur fonctions dérivables, dénominateur strictement positif) et admet en $0$, point intérieur de $\mathbb{R}$, un maximum global : la condition nécessaire d'extremum donne $\varphi'(0)=0$. Or, du développement limité $(1+t^2)^{-1/2}=1+o(t)$ on tire $\varphi(t)=\varphi(0)+t\,\langle u_l,u'_k\rangle+o(t)$, donc $\varphi'(0)=\langle u_l,u'_k\rangle$. Ainsi $\langle u_l,u'_k\rangle=0$ pour tout $l\in\{k+1,\dots,p\}$ et, par linéarité du produit scalaire,

**$u'_k\in\mathrm{Vect}(u_{k+1},\dots,u_p)^{\perp}$ pour tout $k\in\{1,\dots,p-1\}$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Trois vérifications indispensables : la non-annulation du dénominateur (exclure le zéro avant de diviser), l'*admissibilité* complète du couple perturbé (sans elle, l'inégalité $\varphi(t)\le\varphi(0)$ n'a aucune raison de valoir), et le fait que $0$ est intérieur au domaine pour annuler la dérivée.

### Question 3.c

**Stratégie.** L'orthogonalité à $u_j$ vient de l'orthonormalité de $u$ ; celle à $u'_j$ se lit dans 3.b appliquée au rang $j\le k$.

**Rédaction.** Soit $k\in\{1,\dots,p-1\}$ et $j\in\{1,\dots,k\}$. D'une part $\langle u_{k+1},u_j\rangle=0$ ($u$ orthonormée, question 3.a). D'autre part, la question 3.b appliquée au rang $j$ (licite : $1\le j\le k\le p-1$) donne $u'_j\perp\mathrm{Vect}(u_{j+1},\dots,u_p)$ ; or $k+1\ge j+1$, donc $u_{k+1}\in\mathrm{Vect}(u_{j+1},\dots,u_p)$ et $\langle u_{k+1},u'_j\rangle=0$. Tout vecteur de $\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u'_1,\dots,u'_k)$ étant combinaison linéaire des $u_j$ et $u'_j$ ($j\le k$), la bilinéarité du produit scalaire donne

**$u_{k+1}\in\big(\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u'_1,\dots,u'_k)\big)^{\perp}$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. La seule subtilité est d'appliquer 3.b *au bon rang* ($j$, et non $k$) et de vérifier que $j\le p-1$.

### Question 3.d

**Stratégie.** Il manque les orthogonalités « croisées » dans l'autre sens ($u'_k\perp u_j$ pour $j<k$) : on les obtient en échangeant les rôles de $u$ et $u'$, échange légitime car la construction de 1.b est symétrique en $(V,V')$.

**Rédaction.** *Symétrie des rôles.* Les conditions (i)–(ii) de la question 1.b sont invariantes par l'échange simultané $V\leftrightarrow V'$, $u\leftrightarrow u'$, puisque $\langle a,a'\rangle=\langle a',a\rangle$ : le couple $(u',u)$ est donc un couple de familles associé à $(V',V)$ au sens de 1.b, et tout énoncé démontré pour $(u,u')$ vaut après échange. En particulier, la version symétrique de 3.c s'écrit : pour $k\le p-1$, $u'_{k+1}\in\big(\mathrm{Vect}(u'_1,\dots,u'_k)+\mathrm{Vect}(u_1,\dots,u_k)\big)^{\perp}$.

Soient alors $1\le j<k\le p$. On a les quatre orthogonalités :
$$\langle u_j,u_k\rangle=0,\quad \langle u'_j,u'_k\rangle=0\quad(\text{familles orthonormées}),$$
$$\langle u'_j,u_k\rangle=0\quad(\text{3.c au rang }k-1\ge j),\qquad \langle u_j,u'_k\rangle=0\quad(\text{version symétrique de 3.c au rang }k-1).$$
Tout vecteur de $W_j=\mathrm{Vect}(u_j,u'_j)$ est combinaison linéaire de $u_j,u'_j$, tout vecteur de $W_k$ de $u_k,u'_k$ : par bilinéarité,

**les sous-espaces $W_k=\mathrm{Vect}(u_k,u'_k)$, $1\le k\le p$, sont deux à deux orthogonaux.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. L'erreur classique consiste à croire que 3.b/3.c donnent les quatre orthogonalités : elles n'en donnent que deux ; la symétrie des rôles doit être *énoncée et justifiée*, pas seulement sous-entendue par un « de même ».

### Question 4.a

**Stratégie.** Les $s_k=\langle u_k,u'_k\rangle$ sont dans $[0,1]$ ($\le1$ par Cauchy–Schwarz, $\ge0$ en remplaçant $a'$ par $-a'$) et décroissent (contraintes emboîtées) ; $\cos$ est une bijection décroissante de $[0,\pi/2]$ sur $[0,1]$.

**Rédaction.** Notons $s_k=\langle u_k,u'_k\rangle$, valeur du supremum du rang $k$.

*Encadrement.* Cauchy–Schwarz sur des vecteurs unitaires donne $s_k\le1$. Pour la positivité : il existe un couple admissible $(a,a')$ au rang $k$ (cf. 1.b) ; le couple $(a,-a')$ l'est aussi (les contraintes $-a'\in V'$, $\|-a'\|=1$, $\langle -a',u'_l\rangle=0$ sont préservées), donc $s_k\ge\max(\langle a,a'\rangle,\langle a,-a'\rangle)=|\langle a,a'\rangle|\ge0$. Ainsi $s_k\in[0,1]$.

*Décroissance.* Tout couple admissible au rang $k+1$ satisfait en particulier les contraintes du rang $k$ : l'ensemble d'optimisation du rang $k+1$ est inclus dans celui du rang $k$, donc $s_{k+1}\le s_k$.

*Conclusion.* La fonction $\cos$ est continue et strictement décroissante sur $[0,\pi/2]$, avec $\cos0=1$ et $\cos(\pi/2)=0$ : elle réalise une bijection de $[0,\pi/2]$ sur $[0,1]$ (théorème de la bijection). Pour chaque $k$, il existe donc un unique $\theta_k\in[0,\pi/2]$ tel que $\cos\theta_k=s_k$ ; la décroissance de $(s_k)$ et celle de $\cos$ donnent $\theta_1\le\cdots\le\theta_p$.

**Il existe $0\le\theta_1\le\cdots\le\theta_p\le\pi/2$ avec $\cos\theta_k=\langle u_k,u'_k\rangle$ pour tout $k$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. La positivité de $s_k$ (astuce du couple $(a,-a')$) et la décroissance par emboîtement des contraintes sont les deux points souvent escamotés ; sans eux, ni l'existence de $\theta_k\in[0,\pi/2]$ ni leur croissance ne sont acquises.

### Question 4.b

**Stratégie.** D'après 3.d, les coefficients hors diagonale de $\mathrm{Gram}(u,u')$ sont nuls.

**Rédaction.** Pour $i\ne j$, on a $u_i\in W_i$ et $u'_j\in W_j$ avec $W_i\perp W_j$ (question 3.d) : $\mathrm{Gram}(u,u')_{i,j}=\langle u_i,u'_j\rangle=0$. La matrice $\mathrm{Gram}(u,u')$ est donc diagonale, de coefficients diagonaux $\langle u_k,u'_k\rangle=\cos\theta_k$ (question 4.a). D'où

$$\boxed{\ \det\big(\mathrm{Gram}(u,u')\big)=\prod_{k=1}^{p}\cos\theta_k\ }\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Application directe de 3.d ; citer explicitement la question utilisée.

### Question 4.c

**Stratégie.** Produit de réels de $[0,1]$ ; le cas d'égalité force chaque facteur à valoir $1$, donc $u_k=u'_k$ pour tout $k$, donc $V=V'$ ; la réciproque vient de la question 2.

**Rédaction.** Chaque $\cos\theta_k\in[0,1]$ (4.a) : en multipliant terme à terme ces inégalités entre réels positifs, $\det(\mathrm{Gram}(u,u'))=\prod_k\cos\theta_k\le1$.

*Cas d'égalité.* S'il existe $k_0$ avec $\cos\theta_{k_0}<1$, alors $\prod_k\cos\theta_k\le\cos\theta_{k_0}\cdot 1<1$ (le produit des autres facteurs est dans $[0,1]$ et $\cos\theta_{k_0}\ge0$). L'égalité équivaut donc à $\cos\theta_k=1$, c'est-à-dire $\langle u_k,u'_k\rangle=1$, pour tout $k$ ; comme $u_k,u'_k$ sont unitaires, $\|u_k-u'_k\|^2=2-2\langle u_k,u'_k\rangle=0$, soit $u_k=u'_k$ pour tout $k$. Alors $V=\mathrm{Vect}(u)=\mathrm{Vect}(u')=V'$ (question 3.a et sa version symétrique). Réciproquement, si $V=V'$, la question 2 (avec $\dim(V\cap V')=p$) donne $u=u'$, donc $\mathrm{Gram}(u,u')=\mathrm{Gram}(u,u)=I_p$ et le déterminant vaut $1$.

**Conclusion : $\det(\mathrm{Gram}(u,u'))\le1$, avec égalité si et seulement si $V=V'$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Le cas d'égalité d'un produit de facteurs de $[0,1]$ doit être argumenté (un facteur $<1$ tue l'égalité) ; et c'est le cas d'égalité de Cauchy–Schwarz, sous sa forme quantitative $\|u_k-u'_k\|^2=2-2\langle u_k,u'_k\rangle$, qui permet de conclure $u_k=u'_k$.

---

# Partie II

Pour $e\in E^p$, on pose $\Omega_p(e):u\in E^p\mapsto\det(\mathrm{Gram}(e,u))$.

### Question 5.a

**Stratégie.** Le produit mixte est le déterminant des colonnes ; ses propriétés ($p$-linéarité, effet d'une permutation des vecteurs) sont au programme de MPSI et coïncident exactement avec la définition d'« alternée » donnée par l'énoncé.

**Rédaction.** D'après les rappels du sujet, $[x_1,\dots,x_p]=\det\big((x_1|\cdots|x_p)\big)$ : c'est le déterminant de la famille $(x_1,\dots,x_p)$ dans la base canonique de $\mathbb{R}^p$. Le cours (déterminants, MPSI) assure que cette application est $p$-linéaire par rapport aux colonnes et que, pour toute $\sigma\in\mathfrak{S}_p$,
$$[x_{\sigma(1)},\dots,x_{\sigma(p)}]=\epsilon(\sigma)\,[x_1,\dots,x_p]$$
(effet d'une permutation des vecteurs). Ce sont exactement les deux conditions définissant $\mathcal{A}_p(\mathbb{R}^p,\mathbb{R})$ dans l'énoncé (avec $u\cdot\sigma=(x_{\sigma(i)})_i$). **Donc $(x_1,\dots,x_p)\mapsto[x_1,\dots,x_p]\in\mathcal{A}_p(\mathbb{R}^p,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. « Vérifier » autorise l'appel au cours, à condition de nommer précisément les propriétés invoquées et de constater qu'elles correspondent *mot pour mot* à la définition (d'antisymétrie) du sujet. Qui préfère l'autonomie peut refaire le changement d'indice $\sigma\mapsto\sigma\tau^{-1}$ dans la somme sur $\mathfrak{S}_p$.

### Question 5.b

**Stratégie.** Composer la linéarité de $f$ avec les propriétés de 5.a.

**Rédaction.** *Linéarité partielle.* À $u_j$ ($j\ne i$) fixés, $y\mapsto g(u_1,\dots,y,\dots,u_p)=[f(u_1),\dots,f(y),\dots,f(u_p)]$ est la composée de l'application linéaire $f$ et de l'application linéaire $z\mapsto[f(u_1),\dots,z,\dots,f(u_p)]$ (5.a) : elle est linéaire.

*Antisymétrie.* Posons $y_i=f(u_i)$. Pour $\sigma\in\mathfrak{S}_p$ :
$$g(u\cdot\sigma)=[f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})]=[y_{\sigma(1)},\dots,y_{\sigma(p)}]=\epsilon(\sigma)\,[y_1,\dots,y_p]=\epsilon(\sigma)\,g(u),$$
d'après 5.a appliquée à la famille $(y_1,\dots,y_p)$. **Donc $g\in\mathcal{A}_p(F,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Vérification de routine ; le réflexe « poser $y_i=f(u_i)$ » rend la rédaction limpide.

### Question 6.a

**Stratégie.** La $j$-ème colonne de $\mathrm{Gram}(e,u)$ est l'image de $u_j$ par l'application linéaire $x\mapsto(\langle e_i,x\rangle)_i$ : on est exactement dans la situation de 5.b.

**Rédaction.** Soit $f_e:E\to\mathbb{R}^p$, $x\mapsto(\langle e_1,x\rangle,\dots,\langle e_p,x\rangle)$ : elle est linéaire (linéarité du produit scalaire en sa seconde variable). La $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_{1\le i\le p}=f_e(u_j)$, donc
$$\Omega_p(e)(u)=\det\big(\mathrm{Gram}(e,u)\big)=[f_e(u_1),\dots,f_e(u_p)].$$
La question 5.b appliquée à $F=E$ et $f=f_e$ conclut : **$\Omega_p(e)\in\mathcal{A}_p(E,\mathbb{R})$ pour tout $e\in E^p$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Tout l'art est d'identifier les *colonnes* de la matrice de Gram comme images par une application linéaire, ce qui rend 5.b directement applicable.

### Question 6.b

**Stratégie.** $\mathrm{Gram}(u,e)$ est la transposée de $\mathrm{Gram}(e,u)$.

**Rédaction.** Par symétrie du produit scalaire, $\mathrm{Gram}(u,e)_{i,j}=\langle u_i,e_j\rangle=\langle e_j,u_i\rangle=\mathrm{Gram}(e,u)_{j,i}$ : $\mathrm{Gram}(u,e)={}^{t}\mathrm{Gram}(e,u)$. Comme $\det({}^{t}A)=\det A$ (cours), **$\Omega_p(u)(e)=\Omega_p(e)(u)$ pour tout $(e,u)\in E^p\times E^p$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Deux lignes ; cette symétrie est la cheville ouvrière de toute la suite (7.c, 8.b, 9, 11).

### Question 6.c

**Stratégie.** Vérifier d'abord que $\mathcal{A}_p(E,\mathbb{R})$ est un espace vectoriel (pour que l'énoncé ait un sens), puis transférer la $p$-linéarité alternée *en la deuxième famille* (6.a) vers la première via la symétrie 6.b.

**Rédaction.** *Structure.* $\mathcal{A}_p(E,\mathbb{R})$ contient la fonction nulle et est stable par combinaison linéaire (les conditions de linéarité partielle et $f(u\cdot\sigma)=\epsilon(\sigma)f(u)$ le sont) : c'est un sous-espace vectoriel de $\mathcal{F}(E^p,\mathbb{R})$, donc un $\mathbb{R}$-espace vectoriel. Par 6.a, $\Omega_p$ est bien une application de $E^p$ dans $\mathcal{A}_p(E,\mathbb{R})$.

*Linéarité en la $i$-ème variable.* Fixons $e\in E^p$, $x,y\in E$, $\lambda\in\mathbb{R}$, et notons $e^{z}$ la famille $e$ où la $i$-ème composante est remplacée par $z$. Pour tout $u\in E^p$, en utilisant 6.b puis la $p$-linéarité de $\Omega_p(u)$ (question 6.a appliquée à $u$) puis 6.b :
$$\Omega_p(e^{x+\lambda y})(u)=\Omega_p(u)(e^{x+\lambda y})=\Omega_p(u)(e^{x})+\lambda\,\Omega_p(u)(e^{y})=\big(\Omega_p(e^{x})+\lambda\,\Omega_p(e^{y})\big)(u).$$
Cette égalité valant pour tout $u$, on a l'égalité de fonctions $\Omega_p(e^{x+\lambda y})=\Omega_p(e^{x})+\lambda\,\Omega_p(e^{y})$.

*Antisymétrie.* Pour $\sigma\in\mathfrak{S}_p$ et tout $u\in E^p$ :
$$\Omega_p(e\cdot\sigma)(u)=\Omega_p(u)(e\cdot\sigma)=\epsilon(\sigma)\,\Omega_p(u)(e)=\epsilon(\sigma)\,\Omega_p(e)(u),$$
d'où $\Omega_p(e\cdot\sigma)=\epsilon(\sigma)\,\Omega_p(e)$.

**Conclusion : $\Omega_p\in\mathcal{A}_p\big(E,\mathcal{A}_p(E,\mathbb{R})\big)$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Deux écueils : oublier de dire que l'espace d'arrivée est un espace vectoriel, et confondre égalité de *valeurs* et égalité de *fonctions* — la quantification « pour tout $u$ » avant de conclure est indispensable.

### Question 7.a

**Stratégie.** Tout se voit matriciellement : $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$, puis multiplicativité du déterminant.

**Rédaction.** Pour tout $u\in E^p$ et tous $i,j$ :
$$\mathrm{Gram}(e',u)_{i,j}=\Big\langle\sum_{k=1}^{p}M_{ik}e_k,\ u_j\Big\rangle=\sum_{k=1}^{p}M_{ik}\,\langle e_k,u_j\rangle=\big(M\,\mathrm{Gram}(e,u)\big)_{i,j},$$
donc $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$. Par multiplicativité du déterminant (cours), $\Omega_p(e')(u)=\det(M)\,\Omega_p(e)(u)$ pour tout $u$, d'où l'égalité de fonctions :

**$\Omega_p(e')=\det(M)\,\Omega_p(e)$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. La preuve matricielle en trois lignes évite le développement multilinéaire (possible mais long, et exigeant le lemme « alternée $\Rightarrow$ nulle sur répétition », qui sera prouvé en 10.a).

### Question 7.b

**Stratégie.** Équivalence par double implication. Si $e$ est liée, les lignes de toute matrice $\mathrm{Gram}(e,u)$ héritent de la relation de liaison. Si $e$ est libre, on montre que $\mathrm{Gram}(e,e)$ est inversible par l'argument du noyau.

**Rédaction.** $(\Rightarrow$ par contraposée$)$ Supposons $e$ liée : il existe $(\lambda_1,\dots,\lambda_p)\ne(0,\dots,0)$ avec $\sum_i\lambda_ie_i=0$. Pour tout $u\in E^p$, les lignes $L_1,\dots,L_p$ de $\mathrm{Gram}(e,u)$ vérifient $\sum_i\lambda_iL_i=\big(\langle\sum_i\lambda_ie_i,u_j\rangle\big)_j=0$ : les lignes sont liées, donc $\det\mathrm{Gram}(e,u)=0$. Ainsi $\Omega_p(e)=0$.

$(\Leftarrow)$ Supposons $e$ libre et montrons $\Omega_p(e)(e)\ne0$. Soit $X={}^{t}(x_1,\dots,x_p)\in\mathbb{R}^p$ tel que $\mathrm{Gram}(e,e)\,X=0$, et posons $w=\sum_jx_je_j$. Pour tout $i$ : $0=\sum_j\langle e_i,e_j\rangle x_j=\langle e_i,w\rangle$ ; donc $\|w\|^2=\big\langle\sum_ix_ie_i,w\big\rangle=\sum_ix_i\langle e_i,w\rangle=0$, soit $w=0$, puis $X=0$ par liberté de $e$. La matrice $\mathrm{Gram}(e,e)$ est donc inversible : $\Omega_p(e)(e)=\det\mathrm{Gram}(e,e)\ne0$, et a fortiori $\Omega_p(e)\ne0$.

**Conclusion : $\Omega_p(e)\ne0$ si et seulement si $e$ est libre** (et l'on retient : la matrice de Gram d'une famille libre est inversible). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Bien séparer les deux sens ; l'argument du noyau de la matrice de Gram est un grand classique qu'il faut savoir rédiger sans trou (le passage $\langle e_i,w\rangle=0\Rightarrow\|w\|^2=0$).

### Question 7.c

**Stratégie.** Cas lié : tout est nul. Cas libre : exprimer $e$ dans une base orthonormée de $\mathrm{Vect}(e)$ et faire apparaître un carré via 7.a et 6.b.

**Rédaction.** Si $e$ est liée, $\Omega_p(e)=0$ (question 7.b), donc $\Omega_p(e)(e)=0\ge0$. Si $e$ est libre, $\mathrm{Vect}(e)$ est de dimension $p$ et possède une base orthonormée $b=(b_1,\dots,b_p)$ (cours). Chaque $e_i\in\mathrm{Vect}(b)$ : il existe $M\in\mathcal{M}_p(\mathbb{R})$ avec $e_i=\sum_jM_{ij}b_j$. La question 7.a donne $\Omega_p(e)=\det(M)\,\Omega_p(b)$, d'où, en évaluant en $e$ puis en utilisant 6.b puis en évaluant en $b$ :
$$\Omega_p(e)(e)=\det(M)\,\Omega_p(b)(e)=\det(M)\,\Omega_p(e)(b)=\det(M)^2\,\Omega_p(b)(b)=\det(M)^2\,\det(I_p)=\det(M)^2\ \ge 0,$$
car $\mathrm{Gram}(b,b)=I_p$ ($b$ orthonormée). **Dans tous les cas, $\Omega_p(e)(e)\ge0$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Traiter le cas lié d'abord est obligatoire (la décomposition sur une base orthonormée de $\mathrm{Vect}(e)$ exige $\dim\mathrm{Vect}(e)=p$). Une variante : $\mathrm{Gram}(e,e)$ est symétrique positive (${}^tX\,\mathrm{Gram}(e,e)X=\|\sum x_ie_i\|^2$), donc de déterminant $\ge0$ par le théorème spectral — correcte mais moins dans l'esprit du sujet.

### Question 8.a

**Stratégie.** Calcul immédiat.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b)=I_p$, donc **$\mathrm{vol}_p(b)=\sqrt{\det I_p}=1$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Une ligne.

### Question 8.b

**Stratégie.** Remplacer $e_1$ par $\mathrm{pr}(e_1)$ ne change pas le volume (opération élémentaire de déterminant $1$, via 7.a et 6.b), et rend la matrice de Gram diagonale par blocs.

**Rédaction.** Posons $F=\mathrm{Vect}(e_2,\dots,e_p)$. La décomposition orthogonale $E=F\oplus F^{\perp}$ ($F$ de dimension finie, cours) écrit $e_1=y+\mathrm{pr}(e_1)$ avec $y=e_1-\mathrm{pr}(e_1)\in F$ : il existe donc $\lambda_2,\dots,\lambda_p$ (non nécessairement uniques) tels que $e_1=\mathrm{pr}(e_1)+\sum_{j\ge2}\lambda_je_j$.

Posons $\tilde e=(\mathrm{pr}(e_1),e_2,\dots,e_p)$. On a $\tilde e_i=\sum_jM_{ij}e_j$ avec $M$ définie par $M_{11}=1$, $M_{1j}=-\lambda_j$ ($j\ge2$), $M_{ij}=\delta_{ij}$ sinon : matrice triangulaire de diagonale $(1,\dots,1)$, donc $\det M=1$. La question 7.a donne $\Omega_p(\tilde e)=\Omega_p(e)$, d'où, avec la question 6.b :
$$\mathrm{vol}_p(e)^2=\Omega_p(e)(e)=\Omega_p(\tilde e)(e)=\Omega_p(e)(\tilde e)=\Omega_p(\tilde e)(\tilde e)=\mathrm{vol}_p(\tilde e)^2.$$
Or $\mathrm{pr}(e_1)\in F^{\perp}$, donc $\langle\mathrm{pr}(e_1),e_j\rangle=0$ pour $j\ge2$, et
$$\mathrm{Gram}(\tilde e,\tilde e)=\begin{pmatrix}\|\mathrm{pr}(e_1)\|^2&0\\0&\mathrm{Gram}(e_2^p,e_2^p)\end{pmatrix},$$
matrice triangulaire par blocs : $\det\mathrm{Gram}(\tilde e,\tilde e)=\|\mathrm{pr}(e_1)\|^2\,\det\mathrm{Gram}(e_2^p,e_2^p)$ (cours). Les quantités étant positives (question 7.c), on peut prendre les racines carrées :

**$\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\;\mathrm{vol}_{p-1}(e_2^p)$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Le point fin est que remplacer $e_1$ par $\mathrm{pr}(e_1)$ doit se faire *dans les deux arguments* de $\Omega_p$ : la chaîne d'égalités via 6.b (et non un seul remplacement) est ce qui rend le calcul rigoureux. Noter qu'aucune hypothèse de liberté n'est nécessaire.

### Question 8.c

**Stratégie.** Inégalité de Hadamard : récurrence sur $p$ via 8.b, l'inégalité $\|\mathrm{pr}(e_1)\|\le\|e_1\|$ venant de Pythagore. Pour le cas d'égalité, on multiplie des inégalités entre réels strictement positifs : l'égalité du produit force l'égalité de chaque facteur.

**Rédaction.** Récurrence sur $p\ge1$.

*Cas $p=1$.* $\mathrm{vol}_1(e_1)=\sqrt{\langle e_1,e_1\rangle}=\|e_1\|$ : égalité, et une famille à un vecteur est (vide de paires) orthogonale deux à deux : l'équivalence est vraie.

*Hérédité.* Soit $p\ge2$, le résultat supposé au rang $p-1$, et $e=(e_1,\dots,e_p)$ libre. Alors $e_2^p$ est libre. Avec les notations de 8.b :
- $\|\mathrm{pr}(e_1)\|>0$ : sinon $e_1=e_1-\mathrm{pr}(e_1)\in F$, contredisant la liberté de $e$ ; et par Pythagore ($e_1=\mathrm{pr}(e_1)+(e_1-\mathrm{pr}(e_1))$, termes orthogonaux) :
$$\|e_1\|^2=\|\mathrm{pr}(e_1)\|^2+\|e_1-\mathrm{pr}(e_1)\|^2\ \ge\ \|\mathrm{pr}(e_1)\|^2,$$
avec **égalité si et seulement si** $e_1=\mathrm{pr}(e_1)\in F^{\perp}$, c'est-à-dire $e_1\perp e_j$ pour tout $j\ge2$ ;
- $\mathrm{vol}_{p-1}(e_2^p)>0$ ($e_2^p$ libre : questions 7.b et 7.c donnent $\det\mathrm{Gram}(e_2^p,e_2^p)>0$), et par hypothèse de récurrence $\mathrm{vol}_{p-1}(e_2^p)\le\prod_{i\ge2}\|e_i\|$, **avec égalité si et seulement si** $e_2^p$ est orthogonale deux à deux.

En multipliant ces deux inégalités entre réels **strictement positifs**, la question 8.b donne
$$\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p)\ \le\ \prod_{i=1}^{p}\|e_i\|,$$
avec égalité si et seulement si chacune des deux inégalités est une égalité (si $0<a<A$ et $0<\beta\le B$, alors $a\beta<A\beta\le AB$). Donc égalité si et seulement si $e_1\perp e_j$ pour tout $j\ge2$ **et** $e_2^p$ orthogonale deux à deux, c'est-à-dire si et seulement si $e$ est orthogonale deux à deux.

**Pour toute famille libre $e$ : $\mathrm{vol}_p(e)\le\prod_{i=1}^p\|e_i\|$, avec égalité si et seulement si les $e_i$ sont deux à deux orthogonaux.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. L'erreur typique : conclure le cas d'égalité d'un produit d'inégalités sans avoir vérifié la stricte positivité des facteurs — c'est exactement ce que garantit la liberté de $e$ (et c'est pourquoi l'énoncé la suppose).

### Question 9.a

**Stratégie.** La famille $e$ s'exprime dans $b$ via $M={}^{t}P^e_b$ : 7.a, 6.b et 8.a font apparaître $\det(P^e_b)^2$.

**Rédaction.** Par définition de la matrice de passage, $e_j=\sum_i(P^e_b)_{ij}b_i$, soit $e_i=\sum_j\big({}^{t}P^e_b\big)_{ij}b_j$. La question 7.a, appliquée avec $M={}^{t}P^e_b$, donne, puisque $\det({}^tA)=\det A$ :
$$\Omega_p(e)=\det(P^e_b)\,\Omega_p(b).$$
Notons $\delta=\det(P^e_b)$. En évaluant en $e$, puis en utilisant 6.b, puis en évaluant en $b$ :
$$\mathrm{vol}_p(e)^2=\Omega_p(e)(e)=\delta\,\Omega_p(b)(e)=\delta\,\Omega_p(e)(b)=\delta^2\,\Omega_p(b)(b)=\delta^2,$$
car $\Omega_p(b)(b)=\det(I_p)=1$ ($b$ orthonormée, question 8.a). Donc

**$\mathrm{vol}_p(e)=|\det(P^e_b)|$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Attention au sens des indices : la matrice $M$ de 7.a est la *transposée* de la matrice de passage — bénin pour le déterminant, mais à signaler pour ne pas écrire de formule fausse.

### Question 9.b

**Stratégie.** C'est ici que la partie I sert : après les cas dégénérés, on factorise $\Omega_p(e)(e')$ à travers les familles $u,u'$ de la partie I pour $V=\mathrm{Vect}(e)$ et $V'=\mathrm{Vect}(e')$ ; le facteur restant est $\prod\cos\theta_k\in[0,1]$ (questions 4.b–4.c), et les autres facteurs sont les volumes (question 9.a).

**Rédaction.** *Cas dégénérés.* Si $e$ est liée, $\Omega_p(e)=0$ (7.b) et $\mathrm{vol}_p(e)=0$ : les deux membres sont nuls. Si $e'$ est liée, $\Omega_p(e)(e')=\Omega_p(e')(e)=0$ (6.b et 7.b) et $\mathrm{vol}_p(e')=0$ : idem.

*Cas général.* Supposons $e$ et $e'$ libres. Alors $V=\mathrm{Vect}(e)$ et $V'=\mathrm{Vect}(e')$ sont de dimension $p$ : la partie I s'applique et fournit des familles $u$, $u'$ (bases orthonormées de $V$ et $V'$ par 3.a) et des angles $\theta_1\le\cdots\le\theta_p$ (4.a). Comme $e$ est une base de $V$ et $u$ une base orthonormée de $V$, il existe $M$ inversible avec $e_i=\sum_jM_{ij}u_j$, et $|\det M|=\mathrm{vol}_p(e)$ (question 9.a, $M$ étant la transposée de $P^e_u$) ; de même $e'_i=\sum_jM'_{ij}u'_j$ avec $|\det M'|=\mathrm{vol}_p(e')$. Alors, par 7.a et 6.b :
$$\Omega_p(e)(e')=\det(M)\,\Omega_p(u)(e')=\det(M)\,\Omega_p(e')(u)=\det(M)\det(M')\,\Omega_p(u')(u).$$
Or $\Omega_p(u')(u)=\det\mathrm{Gram}(u',u)=\det{}^{t}\mathrm{Gram}(u,u')=\prod_{k=1}^p\cos\theta_k\in[0,1]$ d'après 4.b et 4.c. D'où
$$|\Omega_p(e)(e')|=\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\,\prod_{k=1}^p\cos\theta_k\ \le\ \mathrm{vol}_p(e)\,\mathrm{vol}_p(e').$$

**Pour tous $e,e'\in E^p$ : $|\Omega_p(e)(e')|\le\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Question charnière du problème : il faut (i) penser à appliquer la partie I à $V=\mathrm{Vect}(e)$, $V'=\mathrm{Vect}(e')$ en *vérifiant ses hypothèses* (dimension $p$ : d'où le traitement préalable des familles liées), (ii) factoriser proprement par 7.a/6.b. C'est une inégalité de Cauchy–Schwarz avant la lettre — la partie III la rendra transparente via la question 11.

---

# Partie III

$e=(e_1,\dots,e_d)$ est une base orthonormée de $E$, $1\le p\le d$, et $\langle\omega,\omega'\rangle=\sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\omega'(e_\alpha)$.

### Question 10.a

**Stratégie.** Une application $p$-linéaire est déterminée par ses valeurs sur les $p$-uplets de vecteurs de base (développement multilinéaire) ; l'alternance ramène ces $p$-uplets aux $p$-uplets *strictement croissants*. Il reste à calculer $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$.

**Rédaction.** *Lemme 1 (nullité sur répétition).* Si $f\in\mathcal{A}_p(F,G)$ et $u\in F^p$ vérifie $u_a=u_b$ avec $a\ne b$, alors $f(u)=0$. En effet, pour la transposition $\tau=(a\,b)$, $u\cdot\tau=u$, donc $f(u)=f(u\cdot\tau)=\epsilon(\tau)f(u)=-f(u)$, d'où $f(u)=0$.

*Lemme 2 (détermination).* Si $\eta\in\mathcal{A}_p(E,\mathbb{R})$ vérifie $\eta(e_\beta)=0$ pour tout $\beta\in\mathcal{I}_p$, alors $\eta=0$. En effet, soit $u\in E^p$ ; en base orthonormée, $u_k=\sum_{j=1}^d\langle u_k,e_j\rangle e_j$, et le développement par linéarité en chacune des $p$ variables (sommes finies) donne
$$\eta(u)=\sum_{(j_1,\dots,j_p)\in\{1,\dots,d\}^p}\langle u_1,e_{j_1}\rangle\cdots\langle u_p,e_{j_p}\rangle\ \eta(e_{j_1},\dots,e_{j_p}).$$
Si deux indices $j_k$ coïncident, $\eta(e_{j_1},\dots,e_{j_p})=0$ (Lemme 1). Sinon, notons $\beta=(i_1<\cdots<i_p)\in\mathcal{I}_p$ le réarrangement croissant des $j_k$ et $\sigma\in\mathfrak{S}_p$ l'unique permutation telle que $j_k=i_{\sigma(k)}$ : alors $(e_{j_1},\dots,e_{j_p})=e_\beta\cdot\sigma$ et $\eta(e_{j_1},\dots,e_{j_p})=\epsilon(\sigma)\,\eta(e_\beta)=0$. Donc $\eta(u)=0$ pour tout $u$.

*Calcul clé.* Pour $\alpha=(i_1<\cdots<i_p)$ et $\beta=(i'_1<\cdots<i'_p)$ dans $\mathcal{I}_p$ : $\mathrm{Gram}(e_\alpha,e_\beta)_{k,l}=\langle e_{i_k},e_{i'_l}\rangle=\delta_{i_k,i'_l}$. Si $\alpha=\beta$, c'est $I_p$, de déterminant $1$. Si $\alpha\ne\beta$, les ensembles $\{i_1,\dots,i_p\}$ et $\{i'_1,\dots,i'_p\}$ sont distincts (unicité du réarrangement croissant) et de même cardinal $p$ : il existe $k_0$ avec $i_{k_0}\notin\{i'_1,\dots,i'_p\}$, et la ligne $k_0$ de la matrice est nulle : déterminant nul. Donc
$$\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}.$$

*Conclusion.* Soit $\omega\in\mathcal{A}_p(E,\mathbb{R})$ et $\eta=\omega-\sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)$, élément de l'espace vectoriel $\mathcal{A}_p(E,\mathbb{R})$ (cf. 6.c). Pour tout $\beta\in\mathcal{I}_p$ : $\eta(e_\beta)=\omega(e_\beta)-\sum_\alpha\omega(e_\alpha)\delta_{\alpha\beta}=0$. Le Lemme 2 donne $\eta=0$ :

**$\displaystyle\omega=\sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)$ pour tout $\omega\in\mathcal{A}_p(E,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. C'est la question structurante de la partie III. Trois maillons, chacun à démontrer : nullité sur répétition (qui ne découle de la définition « antisymétrique » que parce que $\mathbb{R}$ n'est pas de caractéristique $2$), détermination par les valeurs sur les $p$-uplets de base, et le calcul $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$ — où l'argument « même cardinal donc non-inclusion » mérite une ligne.

### Question 10.b

**Stratégie.** La forme est visiblement bilinéaire symétrique positive ; le caractère défini est exactement 10.a. L'orthonormalité de $(\Omega_p(e_\alpha))_\alpha$ résulte du calcul clé de 10.a, le caractère générateur de la formule de 10.a.

**Rédaction.** La bilinéarité résulte de la linéarité de $\omega\mapsto\omega(e_\alpha)$ et de la structure de somme finie de produits ; la symétrie est évidente ; la positivité vient de $\langle\omega,\omega\rangle=\sum_\alpha\omega(e_\alpha)^2\ge0$. Enfin, si $\langle\omega,\omega\rangle=0$, alors $\omega(e_\alpha)=0$ pour tout $\alpha\in\mathcal{I}_p$, et la question 10.a donne $\omega=0$ : la forme est définie. **C'est un produit scalaire sur $\mathcal{A}_p(E,\mathbb{R})$.**

La famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ est génératrice (formule de 10.a) et orthonormée :
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle=\sum_{\gamma\in\mathcal{I}_p}\Omega_p(e_\alpha)(e_\gamma)\,\Omega_p(e_\beta)(e_\gamma)=\sum_{\gamma}\delta_{\alpha\gamma}\delta_{\beta\gamma}=\delta_{\alpha\beta},$$
donc libre : **c'est une base orthonormée de $\mathcal{A}_p(E,\mathbb{R})$.** Enfin, $\alpha\mapsto\{i_1,\dots,i_p\}$ est une bijection de $\mathcal{I}_p$ sur l'ensemble des parties à $p$ éléments de $\{1,\dots,d\}$, donc

$$\boxed{\ \dim\mathcal{A}_p(E,\mathbb{R})=\binom{d}{p}\ }\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Le seul point non routinier est le caractère *défini*, qui repose entièrement sur 10.a — à citer.

### Question 10.c

**Stratégie.** Pour $p=d-1$, $\mathcal{I}_{d-1}$ est en bijection avec $\{1,\dots,d\}$ (un uplet croissant omet exactement un indice) : on définit l'application linéaire envoyant la base orthonormée $(e_j)$ de $E$ sur la base orthonormée $(\Omega_{d-1}(e_{\alpha_j}))_j$.

**Rédaction.** Pour $j\in\{1,\dots,d\}$, notons $\alpha_j\in\mathcal{I}_{d-1}$ le $(d-1)$-uplet croissant formé des éléments de $\{1,\dots,d\}\setminus\{j\}$ : $j\mapsto\alpha_j$ est une bijection de $\{1,\dots,d\}$ sur $\mathcal{I}_{d-1}$. Soit $\Phi:E\to\mathcal{A}_{d-1}(E,\mathbb{R})$ l'unique application linéaire telle que $\Phi(e_j)=\Omega_{d-1}(e_{\alpha_j})$ pour tout $j$ (une application linéaire est définie par l'image d'une base). D'après 10.b, $(\Omega_{d-1}(e_{\alpha_j}))_{1\le j\le d}$ est une base orthonormée de $\mathcal{A}_{d-1}(E,\mathbb{R})$, de cardinal $\binom{d}{d-1}=d$. Pour $x=\sum_jx_je_j$ :
$$\|\Phi(x)\|^2=\Big\|\sum_jx_j\,\Omega_{d-1}(e_{\alpha_j})\Big\|^2=\sum_jx_j^2=\|x\|^2$$
(calcul de la norme d'une combinaison de vecteurs orthonormés, des deux côtés). $\Phi$ conserve la norme, donc le produit scalaire (identité de polarisation), est injective ($\|\Phi(x)\|=0\Rightarrow x=0$), et est surjective par égalité des dimensions ($d$ de part et d'autre, question 10.b).

**$\Phi$ est une isométrie (linéaire bijective conservant le produit scalaire) de $E$ sur $\mathcal{A}_{d-1}(E,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. « Construire » exige une application explicite : envoyer base orthonormée sur base orthonormée et le justifier en une ligne de calcul est la voie la plus courte. Variante intrinsèque (culturelle, à signaler hors barème) : $x\mapsto\big[(v_1,\dots,v_{d-1})\mapsto\det_e(v_1,\dots,v_{d-1},x)\big]$, qui ne diffère de $\Phi$ que par des signes $(-1)^{d-j}$ — c'est l'opérateur « étoile de Hodge », hors programme.

### Question 11

**Stratégie.** Décomposer $\Omega_p(v)$ dans la base $(\Omega_p(e_\alpha))$ via 10.a, évaluer en $u$, et symétriser chaque terme par 6.b.

**Rédaction.** La question 10.a appliquée à $\omega=\Omega_p(v)$ donne $\Omega_p(v)=\sum_{\alpha\in\mathcal{I}_p}\Omega_p(v)(e_\alpha)\,\Omega_p(e_\alpha)$. En évaluant en $u$ :
$$\Omega_p(v)(u)=\sum_{\alpha\in\mathcal{I}_p}\Omega_p(v)(e_\alpha)\,\Omega_p(e_\alpha)(u).$$
La question 6.b donne $\Omega_p(v)(u)=\Omega_p(u)(v)$ et $\Omega_p(e_\alpha)(u)=\Omega_p(u)(e_\alpha)$, d'où
$$\Omega_p(u)(v)=\sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha)=\langle\Omega_p(u),\Omega_p(v)\rangle$$
par définition (1) du produit scalaire. **$\Omega_p(u)(v)=\langle\Omega_p(u),\Omega_p(v)\rangle$ pour tous $u,v\in E^p$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Quatre lignes si 10.a et 6.b sont cités au bon endroit. Noter que 9.b devient alors l'inégalité de Cauchy–Schwarz pour ce produit scalaire, jointe à $\|\Omega_p(e)\|=\mathrm{vol}_p(e)$.

### Question 12

**Stratégie.** Si $f$ est une autre base orthonormée, la famille $(\Omega_p(f_\beta))_\beta$ est, pour le produit scalaire construit avec $e$, orthonormée (question 11 + calcul clé de 10.a, valable pour toute base orthonormée) et génératrice (10.a version $f$) : la valeur de $\langle\omega,\omega'\rangle_e$ se calcule alors par la même formule qu'avec $f$.

**Rédaction.** Soient $e$ et $f$ deux bases orthonormées de $E$, et $\langle\cdot,\cdot\rangle_e$, $\langle\cdot,\cdot\rangle_f$ les formes définies par (1) relativement à $e$ et $f$ : ce sont deux produits scalaires (question 10.b, dont la preuve vaut pour toute base orthonormée).

Le calcul clé de 10.a, valable pour toute base orthonormée, donne $\Omega_p(f_\beta)(f_\gamma)=\delta_{\beta\gamma}$ pour $\beta,\gamma\in\mathcal{I}_p$. La question 11, appliquée au produit scalaire $\langle\cdot,\cdot\rangle_e$ et aux familles $u=f_\beta$, $v=f_\gamma$ de $E^p$, donne alors
$$\langle\Omega_p(f_\beta),\Omega_p(f_\gamma)\rangle_e=\Omega_p(f_\beta)(f_\gamma)=\delta_{\beta\gamma}.$$
Par ailleurs, 10.a appliquée à la base $f$ décompose $\omega=\sum_\beta\omega(f_\beta)\,\Omega_p(f_\beta)$ et $\omega'=\sum_\gamma\omega'(f_\gamma)\,\Omega_p(f_\gamma)$. Par bilinéarité de $\langle\cdot,\cdot\rangle_e$ :
$$\langle\omega,\omega'\rangle_e=\sum_{\beta,\gamma}\omega(f_\beta)\,\omega'(f_\gamma)\,\delta_{\beta\gamma}=\sum_{\beta\in\mathcal{I}_p}\omega(f_\beta)\,\omega'(f_\beta)=\langle\omega,\omega'\rangle_f.$$

**Les produits scalaires associés à deux bases orthonormées coïncident : la formule (1) ne dépend que du produit scalaire de $E$** (les quantités $\mathrm{Gram}$, $\Omega_p$, et donc tous les termes du calcul, ne font intervenir que lui). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. L'astuce est de constater que les énoncés 10.a et 11 sont valables *pour toute base orthonormée* (leur preuve n'utilise rien d'autre), puis de les croiser : 11 « côté $e$ », 10.a « côté $f$ ».

---

# Partie IV

Soit $p\in\{1,\dots,d\}$.

### Question 13.a

**Stratégie.** Le sens facile est 7.a. Pour le sens difficile, on montre que $\mathrm{Vect}(e)^{\perp}$ se *lit* sur la forme $\Omega_p(e)$ : c'est l'ensemble des $x$ qui annulent $\Omega_p(e)(x,v_2,\dots,v_p)$ pour tous $v_i$. Deux formes colinéaires non nulles ont les mêmes zéros, donc les mêmes orthogonaux, donc les mêmes sous-espaces.

**Rédaction.** *Lemme (lecture du support).* Soit $f=(f_1,\dots,f_p)\in E^p$ libre et $W=\mathrm{Vect}(f)$. Pour $x\in E$ :
$$x\in W^{\perp}\iff \forall(v_2,\dots,v_p)\in E^{p-1},\quad \Omega_p(f)(x,v_2,\dots,v_p)=0$$
(pour $p=1$, lire : $\Omega_1(f)(x)=0$).

*Preuve.* $(\Rightarrow)$ Si $x\perp W$, la première colonne de $\mathrm{Gram}\big(f,(x,v_2,\dots,v_p)\big)$, à savoir $(\langle f_i,x\rangle)_i$, est nulle : le déterminant est nul.
$(\Leftarrow)$ Par contraposée : supposons $x\notin W^{\perp}$. Soit $\pi$ la projection orthogonale sur $W$ et $y=\pi(x)$ ; comme $x-y\in W^{\perp}$ et $x\notin W^{\perp}$, on a $y\ne0$. Complétons $y$ en une base $g=(y,v_2,\dots,v_p)$ de $W$ (théorème de la base incomplète dans $W$, $\dim W=p$). Pour tout $i$, $\langle f_i,x\rangle=\langle f_i,y\rangle$ (car $f_i\in W$ et $x-y\perp W$), donc
$$\Omega_p(f)(x,v_2,\dots,v_p)=\Omega_p(f)(y,v_2,\dots,v_p)=\det\mathrm{Gram}(f,g).$$
Or $g$ et $f$ sont deux bases de $W$ : en écrivant $g_j=\sum_kM_{jk}f_k$ avec $M$ inversible, on a $\mathrm{Gram}(f,g)_{ij}=\sum_kM_{jk}\langle f_i,f_k\rangle$, soit $\mathrm{Gram}(f,g)=\mathrm{Gram}(f,f)\,{}^{t}M$, donc $\det\mathrm{Gram}(f,g)=\det\mathrm{Gram}(f,f)\cdot\det M\ne0$ (matrice de Gram d'une famille libre inversible, cf. 7.b, et $M$ inversible). D'où $\Omega_p(f)(x,v_2,\dots,v_p)\ne0$. $\;\diamond$

*Preuve de l'équivalence demandée.*

$(\Leftarrow)$ Si $\mathrm{Vect}(e)=\mathrm{Vect}(e')=:V$ : $e$ et $e'$ sont deux bases de $V$ (familles libres de cardinal $p=\dim V$), donc il existe $M$ avec $e'_i=\sum_jM_{ij}e_j$, et la question 7.a donne $\Omega_p(e')=\det(M)\,\Omega_p(e)$ : les deux formes sont colinéaires.

$(\Rightarrow)$ Supposons $\Omega_p(e)$ et $\Omega_p(e')$ colinéaires. Comme elles sont toutes deux non nulles (familles libres, question 7.b), il existe $\lambda\ne0$ avec $\Omega_p(e')=\lambda\,\Omega_p(e)$. Pour $x\in E$, les conditions « $\Omega_p(e)(x,v_2,\dots,v_p)=0$ pour tous $v_i$ » et « $\Omega_p(e')(x,v_2,\dots,v_p)=0$ pour tous $v_i$ » sont alors équivalentes. Le lemme donne $\mathrm{Vect}(e)^{\perp}=\mathrm{Vect}(e')^{\perp}$, et en passant à l'orthogonal, puisque $W^{\perp\perp}=W$ pour tout sous-espace $W$ de $E$ ($W\subseteq W^{\perp\perp}$ et $\dim W^{\perp\perp}=d-\dim W^{\perp}=\dim W$, cours), il vient $\mathrm{Vect}(e)=\mathrm{Vect}(e')$.

**Conclusion : $\Omega_p(e)$ et $\Omega_p(e')$ sont colinéaires si et seulement si $\mathrm{Vect}(e)=\mathrm{Vect}(e')$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Question la plus conceptuelle de la partie IV : il faut inventer une caractérisation de $\mathrm{Vect}(e)$ *invariante par multiplication de $\Omega_p(e)$ par un scalaire non nul*. La double implication doit être nettement séparée, et la non-nullité des deux formes (7.b) est indispensable pour écrire la colinéarité avec un coefficient non nul.

### Question 13.b

**Stratégie.** Prendre une base orthonormée $b$ dans la classe $C$ (quitte à changer le signe d'un vecteur d'une base orthonormée quelconque de $V$) et poser $\Psi(V,C)=\Omega_p(b)$ : la formule pour tout $e\in C$ résulte de 7.a et 9.a, le déterminant de passage étant strictement positif. L'unicité se teste sur $e=b$.

**Rédaction.** *Existence.* Soit $b_0$ une base orthonormée de $V$ (cours). Si $b_0\in C$, posons $b=b_0$ ; sinon, $b=(-b_{0,1},b_{0,2},\dots,b_{0,p})$ est encore une base orthonormée de $V$ avec $\det_{b_0}(b)=-1<0$, donc $b$ n'est pas dans la classe de $b_0$ : comme il y a exactement deux classes, $b\in C$. Posons $\Psi(V,C)=\Omega_p(b)$.

Soit $e\in C$ : c'est une base de $V$, donc $e_i=\sum_jM_{ij}b_j$ avec $M={}^{t}P^e_b$, et la question 7.a donne $\Omega_p(e)=\det(M)\,\Omega_p(b)$ avec $\det M=\det P^e_b=\det_b(e)$. Comme $e$ et $b$ sont dans la même classe $C$, $\det_b(e)>0$ ; la question 9.a ($b$ base orthonormée de $\mathrm{Vect}(e)=V$) donne alors $\mathrm{vol}_p(e)=|\det_b(e)|=\det_b(e)$. D'où
$$\Omega_p(e)=\mathrm{vol}_p(e)\,\Omega_p(b)=\mathrm{vol}_p(e)\,\Psi(V,C).$$

*Unicité.* Si $\Psi'$ vérifie aussi la propriété, le choix $e=b\in C$ donne $\Omega_p(b)=\mathrm{vol}_p(b)\,\Psi'=\Psi'$ puisque $\mathrm{vol}_p(b)=1$ (question 8.a). Donc $\Psi'=\Omega_p(b)=\Psi(V,C)$.

**Il existe une unique $\Psi(V,C)\in\mathcal{A}_p(E,\mathbb{R})$ telle que $\Omega_p(e)=\mathrm{vol}_p(e)\,\Psi(V,C)$ pour tout $e\in C$ ; de plus $\Psi(V,C)=\Omega_p(b)$ pour toute base orthonormée $b\in C$** (conséquence de l'unicité et de $\mathrm{vol}_p(b)=1$). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Ne pas oublier de justifier l'existence d'une base **orthonormée** dans la classe $C$ (le retournement d'un vecteur change de classe car il y en a exactement deux — fait admis par l'énoncé). La remarque finale (formule valable pour *toute* BON de $C$) est précieuse pour 14 et 15.

### Question 14.a

**Stratégie.** La norme vaut $1$ par 11 et 8.a. Pour l'injectivité : l'égalité des images force la colinéarité, donc l'égalité des sous-espaces (13.a), puis l'égalité des orientations en regardant le signe du déterminant de passage (7.a).

**Rédaction.** *Image dans la sphère.* Soit $(V,C)\in\widetilde{\mathrm{Gr}}(p,E)$ et $b$ une base orthonormée de $V$ appartenant à $C$ : $\Psi(V,C)=\Omega_p(b)$ (13.b). Par la question 11 puis 8.a :
$$\|\Psi(V,C)\|^2=\langle\Omega_p(b),\Omega_p(b)\rangle=\Omega_p(b)(b)=\mathrm{vol}_p(b)^2=1.$$

*Injectivité.* Supposons $\Psi(V,C)=\Psi(V',C')$. Choisissons des bases orthonormées $b\in C$, $b'\in C'$ : $\Omega_p(b)=\Omega_p(b')\ne0$. Ces deux formes étant (égales donc) colinéaires et les familles libres, la question 13.a donne $V=\mathrm{Vect}(b)=\mathrm{Vect}(b')=V'$. Alors $b$ et $b'$ sont deux bases de $V$ : $b'_i=\sum_jM_{ij}b_j$ et, par 7.a, $\Omega_p(b')=\det(M)\,\Omega_p(b)$ ; l'égalité $\Omega_p(b')=\Omega_p(b)\ne0$ force $\det M=1>0$, soit $\det_b(b')>0$ : $b$ et $b'$ sont dans la même classe, donc $C=C'$ (deux classes qui partagent un élément sont égales). Ainsi $(V,C)=(V',C')$.

**$\Psi$ est une injection de $\widetilde{\mathrm{Gr}}(p,E)$ dans la sphère unité de $\mathcal{A}_p(E,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. L'injectivité se joue en deux temps (sous-espace, *puis* orientation) ; conclure $V=V'$ sans traiter l'orientation ne prouve que la moitié.

### Question 14.b

**Stratégie.** Écrire l'image comme $\Omega_p(\mathcal{B})$, où $\mathcal{B}$ est l'ensemble (compact) des familles orthonormées de $p$ vecteurs, et invoquer la continuité de l'application $p$-linéaire $\Omega_p$ entre espaces de dimension finie : l'image continue d'un compact est compacte.

**Rédaction.** Posons $\mathcal{B}=\{b\in E^p:\mathrm{Gram}(b,b)=I_p\}$, ensemble des familles orthonormées de $p$ vecteurs de $E$ (non vide car $p\le d$).

*Égalité $\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(\mathcal{B})$ (double inclusion).* Si $(V,C)\in\widetilde{\mathrm{Gr}}(p,E)$, alors $\Psi(V,C)=\Omega_p(b)$ pour une base orthonormée $b\in C$ (13.b) : inclusion $\subseteq$. Réciproquement, si $b\in\mathcal{B}$, posons $V=\mathrm{Vect}(b)$ (de dimension $p$) et $C$ la classe de $b$ : la remarque finale de 13.b donne $\Psi(V,C)=\Omega_p(b)$ : inclusion $\supseteq$.

*$\mathcal{B}$ est compact.* $E^p$ est un espace vectoriel normé de dimension finie $dp$ (norme produit $\|b\|_\infty=\max_i\|b_i\|$). $\mathcal{B}$ est borné ($\|b\|_\infty\le1$). L'application $G:b\mapsto\mathrm{Gram}(b,b)$ est continue : chaque coefficient $b\mapsto\langle b_i,b_j\rangle$ est la composée de la projection continue $b\mapsto(b_i,b_j)$ et du produit scalaire, bilinéaire donc continu en dimension finie, et une application à valeurs dans $\mathcal{M}_p(\mathbb{R})$ (dimension finie) est continue si et seulement si ses coordonnées le sont. Alors $\mathcal{B}=G^{-1}(\{I_p\})$ est fermé (image réciproque d'un fermé par une application continue). Fermé borné en dimension finie : $\mathcal{B}$ est compact.

*$\Omega_p$ est continue.* $\Omega_p$ est $p$-linéaire (question 6.c) sur le produit $E\times\cdots\times E$ d'espaces de dimension finie, à valeurs dans $\mathcal{A}_p(E,\mathbb{R})$, de dimension finie $\binom dp$ (question 10.b) : elle est continue (continuité des applications multilinéaires sur un produit d'espaces vectoriels normés de dimensions finies, cours).

*Conclusion.* $\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(\mathcal{B})$ est l'image d'une partie compacte par une application continue :

**$\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est une partie compacte de $\mathcal{A}_p(E,\mathbb{R})$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Le schéma « image continue d'un compact » est le seul raisonnable : prouver directement que l'image est fermée serait laborieux. Deux justifications souvent omises : la fermeture de $\mathcal{B}$ (via la continuité de $b\mapsto\mathrm{Gram}(b,b)$) et la continuité de $\Omega_p$ (par le théorème *au programme* sur les applications multilinéaires en dimension finie — la borne explicite n'est pas exigée).

### Question 15

**Stratégie.** Double implication. Si $p=d$, l'image est une paire de points opposés : pas connexe par arcs (composer par une forme linéaire continue et invoquer que les connexes par arcs de $\mathbb{R}$ sont les intervalles). Si $p\le d-1$, on relie deux points quelconques par trois chemins : un retournement d'orientation en faisant tourner un vecteur *hors* de $V$ (possible car $V^{\perp}\ne\{0\}$), puis des rotations simultanées dans les plans $W_k$ de la partie I — l'orthogonalité deux à deux des $W_k$ (question 3.d) garantit que la famille reste orthonormée tout au long du chemin.

**Rédaction.** Notons $X=\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(\mathcal{B})$ (question 14.b, dont on réutilise les notations et la continuité de $\Omega_p$).

**Premier sens : si $p=d$, $X$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ de $E$ est $E$, qui a exactement deux orientations $C$ et $\bar C$ : $\widetilde{\mathrm{Gr}}(d,E)=\{(E,C),(E,\bar C)\}$. Soit $b\in C$ une base orthonormée et $\omega_0=\Psi(E,C)=\Omega_d(b)$. La famille $b^-=(-b_1,b_2,\dots,b_d)$ est une base orthonormée avec $\det_b(b^-)=-1<0$, donc $b^-\in\bar C$, et par linéarité de $\Omega_d$ en sa première variable (6.c) : $\Psi(E,\bar C)=\Omega_d(b^-)=-\omega_0$. Ainsi $X=\{\omega_0,-\omega_0\}$ avec $\|\omega_0\|=1$ (14.a), donc $\omega_0\ne-\omega_0$. L'application $h:\omega\mapsto\langle\omega,\omega_0\rangle$ est linéaire sur un espace de dimension finie, donc continue, et $h(X)=\{1,-1\}$. Si $X$ était connexe par arcs, $h(X)$ le serait (image continue d'une partie connexe par arcs), donc serait un intervalle de $\mathbb{R}$ (cours) : contradiction, car $0\notin\{1,-1\}$. Donc $X$ n'est pas connexe par arcs.

**Second sens : si $p\le d-1$, $X$ est connexe par arcs.** Notons $\mathcal{R}$ la relation « être joints par un chemin continu à valeurs dans $X$ » : c'est une relation d'équivalence sur $X$ (cours) ; il suffit de montrer que deux points quelconques de $X$ sont en relation.

*Fait préliminaire.* Si $c$ et $c'$ sont deux bases orthonormées d'un même sous-espace $V$ de dimension $p$, alors $\Omega_p(c')=\pm\Omega_p(c)$. En effet, $c'_i=\sum_jQ_{ij}c_j$ et $\delta_{ik}=\langle c'_i,c'_k\rangle=\sum_jQ_{ij}Q_{kj}=(Q\,{}^tQ)_{ik}$ : $Q$ est orthogonale, $\det Q=\pm1$, et 7.a conclut.

*Lemme A (retournement d'orientation).* Pour tout $b\in\mathcal{B}$, on a $\Omega_p(b)\;\mathcal{R}\;\big(-\Omega_p(b)\big)$. En effet, $V=\mathrm{Vect}(b)$ vérifie $\dim V^{\perp}=d-p\ge1$ : choisissons $z\in V^{\perp}$ unitaire et posons, pour $t\in[0,1]$ :
$$\beta(t)=\big(\cos(\pi t)\,b_1+\sin(\pi t)\,z,\ b_2,\dots,b_p\big).$$
Le premier vecteur est unitaire ($b_1\perp z$, tous deux unitaires) et orthogonal à chaque $b_j$, $j\ge2$ ($b_1\perp b_j$ et $z\perp V\ni b_j$) : $\beta(t)\in\mathcal{B}$ pour tout $t$. L'application $t\mapsto\Omega_p(\beta(t))$ est continue ($\beta$ continue composante par composante, $\Omega_p$ continue) à valeurs dans $X=\Omega_p(\mathcal{B})$, et relie $\Omega_p(\beta(0))=\Omega_p(b)$ à $\Omega_p(\beta(1))=\Omega_p(-b_1,b_2,\dots,b_p)=-\Omega_p(b)$ (linéarité en la première variable, 6.c). $\;\diamond$

*Lemme B (rotations principales).* Soient $b,b'\in\mathcal{B}$, $V=\mathrm{Vect}(b)$, $V'=\mathrm{Vect}(b')$, et $u,u'$ des familles associées à $(V,V')$ par la partie I. Alors $\Omega_p(u)\;\mathcal{R}\;\Omega_p(u')$. En effet, pour chaque $k$ : si $u'_k=u_k$, posons $w_k(t)=u_k$ ; sinon, $\cos\theta_k=\langle u_k,u'_k\rangle\in[0,1)$ (question 4.a et cas d'égalité), donc $\theta_k\in\,]0,\pi/2]$ et $\sin\theta_k>0$ : posons $v_k=\dfrac{u'_k-\cos\theta_k\,u_k}{\sin\theta_k}\in W_k$. On vérifie $\langle v_k,u_k\rangle=0$ et $\|v_k\|^2=\dfrac{1-2\cos^2\theta_k+\cos^2\theta_k}{\sin^2\theta_k}=1$, puis l'on pose
$$w_k(t)=\cos(t\theta_k)\,u_k+\sin(t\theta_k)\,v_k\in W_k,\qquad t\in[0,1],$$
vecteur unitaire ($(u_k,v_k)$ orthonormée) avec $w_k(0)=u_k$ et $w_k(1)=\cos\theta_k\,u_k+\sin\theta_k\,v_k=u'_k$. Pour $j\ne k$ et tout $t$ : $w_j(t)\in W_j$ et $w_k(t)\in W_k$, or $W_j\perp W_k$ **par la question 3.d** : $\langle w_j(t),w_k(t)\rangle=0$. Donc $w(t)=(w_1(t),\dots,w_p(t))\in\mathcal{B}$ pour tout $t$, et $t\mapsto\Omega_p(w(t))$ est un chemin continu dans $X$ reliant $\Omega_p(u)$ à $\Omega_p(u')$. $\;\diamond$

[Figure : les plans $W_1,\dots,W_p$ deux à deux orthogonaux ; dans chaque $W_k$, le vecteur $u_k$ tourne d'un angle $\theta_k$ vers $u'_k$ ; les rotations simultanées préservent l'orthonormalité. Pour le Lemme A, le vecteur $b_1$ tourne d'un demi-tour dans le plan $\mathrm{Vect}(b_1,z)$ avec $z\perp V$.]

*Conclusion.* Soient $\omega,\omega'\in X$ : par 14.b, $\omega=\Omega_p(b)$ et $\omega'=\Omega_p(b')$ avec $b,b'\in\mathcal{B}$. Avec les notations du Lemme B : $u$ est une base orthonormée de $V$ (question 3.a), donc $\Omega_p(u)=\pm\omega$ (Fait préliminaire), et de même $\Omega_p(u')=\pm\omega'$. Par le Lemme A, $\omega\;\mathcal{R}\;(-\omega)$, donc dans tous les cas $\omega\;\mathcal{R}\;\Omega_p(u)$ ; par le Lemme B, $\Omega_p(u)\;\mathcal{R}\;\Omega_p(u')$ ; par le Lemme A encore (et la symétrie de $\mathcal{R}$), $\Omega_p(u')\;\mathcal{R}\;\omega'$. Par transitivité, $\omega\;\mathcal{R}\;\omega'$ : $X$ est connexe par arcs.

**Conclusion : $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est connexe par arcs si et seulement si $p\le d-1$.** $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question. Question de synthèse, à structurer en deux sens bien séparés. Trois points décisifs : (i) pour $p=d$, ne pas se contenter de « deux points ne sont pas reliés » — composer par une application continue et utiliser que les connexes par arcs de $\mathbb{R}$ sont les intervalles ; (ii) pour $p\le d-1$, c'est l'existence d'une direction $z$ **orthogonale à $V$** qui permet de retourner l'orientation — c'est exactement là que l'hypothèse $p\le d-1$ intervient ; (iii) le rôle de 3.d (suggéré par l'énoncé) : sans l'orthogonalité deux à deux des $W_k$, la famille en rotation ne resterait pas orthonormée et le chemin sortirait de $\Omega_p(\mathcal{B})$. À titre culturel (hors programme) : $\Psi$ est le plongement de Plücker de la grassmannienne orientée, et le résultat traduit le fait que, pour $p=d$, les deux orientations de $E$ sont des points isolés de l'image.