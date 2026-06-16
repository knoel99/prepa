# Corrigé de référence — Concours X-ENS 2022, épreuve de Mathématiques A (XLSR), filière MP

**Thème et fil directeur.** Le problème étudie la géométrie de l'ensemble des sous-espaces vectoriels orientés de dimension $p$ d'un espace euclidien $E$ (la grassmannienne orientée, terminologie hors énoncé). La partie I établit des préliminaires de géométrie euclidienne (angles principaux entre deux sous-espaces, déterminants de Gram). La partie II construit, pour chaque famille $e\in E^p$, une forme $p$-linéaire alternée $\Omega_p(e)$ et la notion de $p$-volume. La partie III munit l'espace $\mathcal A_p(E,\mathbb R)$ d'une structure euclidienne canonique. La partie IV en déduit un plongement $\Psi$ de la grassmannienne orientée dans la sphère unité de $\mathcal A_p(E,\mathbb R)$, dont on étudie la compacité et la connexité par arcs : c'est, sans le dire, le plongement de Plücker.

## Carte stratégique

**Statistiques (rapport du jury).** 2272 copies corrigées ; moyenne 8,06/20, écart type 3,70 pour les candidats français (6,59/20 pour les internationaux, même écart type). Un peu plus d'une centaine de copies au-dessus de 14/20, dont 12 copies à 20/20 — « un peu plus faible que les années précédentes ». Les parties I et II ont été largement traitées, ainsi que le début de la partie III ; la partie IV n'a que peu été abordée.

**Barème et exigences.** Le rapport indique que « la pondération des questions est généralement proportionnelle à leur difficulté » et qu'« il est absolument nécessaire de prendre le temps de fournir une rédaction correcte des réponses données, y compris pour les résultats élémentaires ». La stratégie consistant à survoler le sujet en ne traitant que les questions faciles « ne peut aboutir à une note correcte ». Toute utilisation d'une question antérieure doit être « mentionnée explicitement et précisément ».

**Pièges transversaux signalés par le jury :** confondre $p$ (cardinal des familles) avec $\dim E = d$ ; remplacer l'espace euclidien abstrait $E$ par $\mathbb R^n$ ; utiliser une caractérisation du caractère alterné autre que celle de l'énoncé sans justifier l'équivalence.

**Ordre de traitement conseillé.** Traiter intégralement la partie I (en gardant 3.b, la question difficile de la partie, pour un second passage si elle résiste), puis la partie II où seules 8.b et 9.b sont vraiment délicates ; en partie III, 10.b et 11 sont accessibles une fois 10.a admise. Questions discriminantes : 2, 3.b, 8.b, 9.b, 10.a, 10.c, 12, et toute la partie IV (13.a, 14.b et 15 sont les plus sélectives).

---

## Partie I

Soient $V$ et $V'$ deux sous-espaces de $E$ de dimension $p\geq 1$.

### Question 1.a

**Stratégie.** L'existence d'un maximum ne se décrète pas : il faut montrer que la borne supérieure est atteinte, par compacité du produit des sphères unités et continuité du produit scalaire.

**Rédaction.** Notons $S_V=\{a\in V,\ \|a\|=1\}$ et $S_{V'}=\{a'\in V',\ \|a'\|=1\}$. Comme $\dim V=\dim V'=p\geq1$, ces sphères sont non vides. Chacune est fermée (image réciproque du fermé $\{1\}$ par l'application continue $\|\cdot\|$) et bornée dans un espace de dimension finie, donc compacte ; $S_V\times S_{V'}$ est compact comme produit fini de compacts. L'application $(a,a')\mapsto\langle a,a'\rangle$ est bilinéaire sur un produit d'espaces de dimension finie, donc continue (résultat de cours MP sur la continuité des applications multilinéaires en dimension finie). D'après le théorème des bornes atteintes, elle atteint son maximum sur $S_V\times S_{V'}$ en un couple $(u_1,u'_1)$ : 
$$\langle u_1,u'_1\rangle=\sup\{\langle a,a'\rangle\mid (a,a')\in V\times V',\ \|a\|=\|a'\|=1\}.\quad\square$$

**Commentaire du correcteur.** Question abordée dans toutes les copies. Le rapport indique que la majorité a invoqué « la compacité des sphères unités et la continuité du produit scalaire à bon escient », mais que certaines copies se sont « malheureusement contentées de justifier l'existence d'une borne supérieure sans justifier qu'elle était atteinte » : c'est précisément ce qu'il fallait éviter.

### Question 1.b

**Stratégie.** On construit les familles par récurrence finie, en appliquant à chaque étape l'argument de la question 1.a aux sphères unités des sous-espaces obtenus en imposant les contraintes d'orthogonalité — le rapport insiste sur la nécessité de préciser ces sous-espaces.

**Rédaction.** Montrons par récurrence finie sur $k\in\{0,\dots,p\}$ l'existence de familles orthonormées $(u_1,\dots,u_k)$ de $V$ et $(u'_1,\dots,u'_k)$ de $V'$ vérifiant (i) et (ii) jusqu'au rang $k$. Le cas $k=0$ est vide. Supposons les familles construites jusqu'au rang $k-1$, avec $1\le k\le p$. Posons
$$V_k=V\cap\mathrm{Vect}(u_1,\dots,u_{k-1})^{\perp},\qquad V'_k=V'\cap\mathrm{Vect}(u'_1,\dots,u'_{k-1})^{\perp}.$$
Comme $(u_1,\dots,u_{k-1})$ est une famille orthonormée de l'espace euclidien $V$, $V_k$ est le supplémentaire orthogonal de $\mathrm{Vect}(u_1,\dots,u_{k-1})$ **dans $V$** (cours MPSI), donc $\dim V_k=p-(k-1)\geq 1$ ; de même $\dim V'_k\geq1$. L'ensemble des couples admissibles à l'étape $k$ est exactement $S_{V_k}\times S_{V'_k}$, produit de deux sphères unités non vides de sous-espaces de dimension finie : il est compact et non vide. Comme en 1.a, le théorème des bornes atteintes appliqué à $(a,a')\mapsto\langle a,a'\rangle$ fournit $(u_k,u'_k)\in S_{V_k}\times S_{V'_k}$ réalisant le supremum (ii) (et (i) si $k=1$). Par construction $u_k$ est unitaire et orthogonal à $u_1,\dots,u_{k-1}$ : la famille $(u_1,\dots,u_k)$ reste orthonormée, de même pour $(u'_1,\dots,u'_k)$. La récurrence aboutit pour $k=p$. $\square$

**Commentaire du correcteur.** Question abordée dans la majorité des copies, « à la rédaction parfois trop rapide ou bâclée » selon le rapport : « il suffisait essentiellement de reprendre la question précédente mais il fallait faire attention à préciser sur quels sous-espaces vectoriels on le faisait ». La justification de $\dim V_k\geq1$ (qui assure la non-vacuité des sphères) est le point payant.

### Question 2

**Stratégie.** Le rapport décrit la méthode attendue : une récurrence, la minoration du supremum par 1 (en testant un couple $(a,a)$ avec $a\in V\cap V'$), la majoration par 1 via Cauchy–Schwarz, puis le cas d'égalité de Cauchy–Schwarz.

**Rédaction.** Posons $m=\dim(V\cap V')\geq1$. Montrons par récurrence sur $k\in\{1,\dots,m\}$ : $u_l=u'_l\in V\cap V'$ pour tout $l\leq k$.

Soit $k\leq m$, supposons la propriété vraie jusqu'au rang $k-1$ (hypothèse vide si $k=1$). Posons
$$D_k=\{x\in V\cap V'\mid \langle x,u_l\rangle=0\ \text{pour tout } l<k\}.$$
$D_k$ est le noyau de l'application linéaire $x\mapsto(\langle x,u_l\rangle)_{l<k}$ de $V\cap V'$ dans $\mathbb R^{k-1}$ ; par le théorème du rang, $\dim D_k\geq m-(k-1)\geq1$. Soit $a\in D_k$ unitaire. Comme $u'_l=u_l$ pour $l<k$ (hypothèse de récurrence), le couple $(a,a)$ vérifie toutes les contraintes du supremum de l'étape $k$ : $a\in V$, $a\in V'$, $\|a\|=1$, $\langle a,u_l\rangle=\langle a,u'_l\rangle=0$ pour $l<k$. Donc
$$\langle u_k,u'_k\rangle\geq\langle a,a\rangle=1.$$
Par ailleurs, pour tout couple admissible $(b,b')$, l'inégalité de Cauchy–Schwarz donne $\langle b,b'\rangle\leq\|b\|\,\|b'\|=1$, donc le supremum vaut exactement $1$ : $\langle u_k,u'_k\rangle=1=\|u_k\|\,\|u'_k\|$. C'est le cas d'égalité de Cauchy–Schwarz avec des vecteurs non nuls : $u'_k=\lambda u_k$, et $\lambda=\langle u_k,u'_k\rangle=1$ puisque $\|u_k\|=1$. Donc $u_k=u'_k$, et ce vecteur appartient à $V\cap V'$ (car $u_k\in V$, $u'_k\in V'$). La récurrence est achevée. $\square$

**Commentaire du correcteur.** Le rapport la signale comme « la première question où bon nombre de candidats n'ont soit pas fourni de réponse soit présenté une rédaction manquant de soin » ; il fallait comprendre que l'égalité devait être démontrée *pour toute* famille construite en 1.b, « ce qui pouvait se faire par récurrence, l'utilisation de la condition d'égalité dans Cauchy–Schwarz et un argument pour justifier que le maximum valait bien 1 ». Les trois ingrédients doivent figurer explicitement.

### Question 3.a

**Stratégie.** Le caractère orthonormé est acquis en 1.b ; il ne reste qu'un argument de cardinal.

**Rédaction.** Par construction (question 1.b), $u=(u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$ : elle est donc libre (cours). Comme elle compte $p=\dim V$ vecteurs, c'est une base orthonormée de $V$. Le même argument montre que $u'$ est une base orthonormée de $V'$ (remarque utile pour la suite). $\square$

**Commentaire du correcteur.** Question « beaucoup plus facile » selon le rapport, « le caractère orthonormé de la famille étant assuré par les questions précédentes ; il suffisait de justifier que le cardinal de la famille était bien celui de la dimension de $V$ ».

### Question 3.b

**Stratégie.** C'est la question difficile de la partie I. L'idée, donnée par l'indication, est de perturber $u_k$ dans la direction $u_l$ ($l>k$) en restant dans l'ensemble admissible de l'étape $k$ : la fonction $t\mapsto\langle u_k(t),u'_k\rangle$ admet alors un maximum intérieur en $t=0$, donc sa dérivée s'y annule — c'est elle qui porte l'information $\langle u_l,u'_k\rangle=0$.

**Rédaction.** Soient $k\in\{1,\dots,p-1\}$ et $l\in\{k+1,\dots,p\}$. Comme $(u_k,u_l)$ est orthonormée, pour tout $t\in\mathbb R$ : $\|u_k+tu_l\|^2=1+t^2>0$, donc
$$u_k(t)=\frac{u_k+tu_l}{\sqrt{1+t^2}}$$
est bien défini, unitaire, et appartient à $V$. Pour $j<k$, $\langle u_k,u_j\rangle=\langle u_l,u_j\rangle=0$ (famille $u$ orthonormée), donc $\langle u_k(t),u_j\rangle=0$. Ainsi, pour tout $t$, le couple $(u_k(t),u'_k)$ vérifie toutes les contraintes du supremum définissant $\langle u_k,u'_k\rangle$ à l'étape $k$ (les contraintes sur $u'_k$ étant vérifiées par construction). Par maximalité :
$$\forall t\in\mathbb R,\qquad \varphi(t):=\langle u_k(t),u'_k\rangle=\frac{\langle u_k,u'_k\rangle+t\,\langle u_l,u'_k\rangle}{\sqrt{1+t^2}}\;\leq\;\langle u_k,u'_k\rangle=\varphi(0).$$
La fonction $\varphi$ est dérivable sur $\mathbb R$ (quotient de fonctions dérivables, dénominateur strictement positif) et un calcul direct donne
$$\varphi'(t)=\frac{\langle u_l,u'_k\rangle-t\,\langle u_k,u'_k\rangle}{(1+t^2)^{3/2}},\qquad\text{donc}\qquad \varphi'(0)=\langle u_l,u'_k\rangle.$$
$\varphi$ atteint en $t=0$ un maximum en un point intérieur de l'intervalle ouvert $\mathbb R$ : par la condition nécessaire d'extremum (cours MPSI), $\varphi'(0)=0$, soit $\langle u_l,u'_k\rangle=0$.

Ceci valant pour tout $l\in\{k+1,\dots,p\}$, et l'orthogonalité à une famille génératrice entraînant l'orthogonalité au sous-espace engendré (linéarité du produit scalaire), on conclut :
$$u'_k\in\mathrm{Vect}(u_{k+1},\dots,u_p)^{\perp}.\quad\square$$

[Figure : dans le plan $\mathrm{Vect}(u_k,u_l)$, le point $u_k(t)$ décrit un arc du cercle unité passant par $u_k$ en $t=0$ ; la fonction $t\mapsto\langle u_k(t),u'_k\rangle$ y atteint son maximum, d'où une « tangente horizontale » en $t=0$.]

**Commentaire du correcteur.** « Question difficile traitée correctement dans peu de copies » (rapport). Elle exigeait d'avoir compris le « caractère maximal » des familles $u_k,u'_k$ et de conclure « par un argument d'annulation de la dérivée en un extremum ». Le jury déplore que « beaucoup de copies ont cherché à calculer une dérivée, sans avoir réfléchi à l'utilisation qui pourrait en être faite » : le calcul de $\varphi'(0)$ n'a de valeur que précédé de la vérification que $(u_k(t),u'_k)$ est admissible et suivi de l'argument d'extremum intérieur.

### Question 3.c

**Stratégie.** L'orthogonalité à $u_1,\dots,u_k$ vient de la construction ; celle à $u'_1,\dots,u'_k$ se lit dans 3.b en y prenant l'indice $l\le k$.

**Rédaction.** Soit $k\in\{1,\dots,p-1\}$. D'une part, $u_{k+1}\perp u_l$ pour $l\leq k$ car $u$ est orthonormée. D'autre part, pour $l\leq k$, la question 3.b appliquée à l'indice $l$ (licite car $l\leq p-1$) donne $u'_l\in\mathrm{Vect}(u_{l+1},\dots,u_p)^{\perp}$ ; comme $k+1\geq l+1$, on a $u_{k+1}\in\mathrm{Vect}(u_{l+1},\dots,u_p)$, donc $\langle u_{k+1},u'_l\rangle=0$. Ainsi $u_{k+1}$ est orthogonal à tous les générateurs de $\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u'_1,\dots,u'_k)$, donc à ce sous-espace :
$$u_{k+1}\in\big(\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u'_1,\dots,u'_k)\big)^{\perp}.\quad\square$$

**Commentaire du correcteur.** « Question souvent bien traitée à partir du résultat de la précédente » (rapport). Il faut citer 3.b avec l'indice exact auquel on l'applique.

### Question 3.d

**Stratégie.** Il manque l'orthogonalité $u_j\perp u'_k$ pour $j<k$ : on l'obtient par la version symétrique de 3.b, légitime car la construction de la partie I est totalement symétrique en $(V,u)\leftrightarrow(V',u')$ — c'est l'argument de « symétrie des rôles » attendu par le jury.

**Rédaction.** La définition des familles $u,u'$ est symétrique : le produit scalaire est symétrique et les contraintes portent symétriquement sur $a$ et $a'$. Le raisonnement de 3.b, mené avec $u'_k(t)=\dfrac{u'_k+tu'_l}{\|u'_k+tu'_l\|}$ et le couple admissible $(u_k,u'_k(t))$, donne donc de même :
$$\forall k\in\{1,\dots,p-1\},\qquad u_k\in\mathrm{Vect}(u'_{k+1},\dots,u'_p)^{\perp}.\tag{3.b$'$}$$
Soient alors $1\leq j<k\leq p$. On a :
- $\langle u_j,u_k\rangle=0$ et $\langle u'_j,u'_k\rangle=0$ (familles orthonormées, question 1.b) ;
- $\langle u'_j,u_k\rangle=0$ par 3.b appliquée à l'indice $j$ (car $k\geq j+1$) ;
- $\langle u_j,u'_k\rangle=0$ par (3.b$'$) appliquée à l'indice $j$.

Tout générateur de $W_j=\mathrm{Vect}(u_j,u'_j)$ est donc orthogonal à tout générateur de $W_k=\mathrm{Vect}(u_k,u'_k)$ ; par bilinéarité du produit scalaire, $W_j\perp W_k$. Les sous-espaces $W_1,\dots,W_p$ sont orthogonaux deux à deux. $\square$

**Commentaire du correcteur.** « Question souvent traitée, mais parfois avec une rédaction insuffisante » : le rapport précise qu'il fallait « utiliser les résultats des questions précédentes et la symétrie des rôles de $u_k$ et $u'_k$ ». Les quatre produits scalaires doivent être traités, chacun avec sa justification.

### Question 4.a

**Stratégie.** Il faut trois faits : $\langle u_k,u'_k\rangle\leq1$ (Cauchy–Schwarz), $\langle u_k,u'_k\rangle\geq0$ (en exploitant la stabilité de l'ensemble admissible par $a\mapsto-a$, qui requiert de se souvenir que les contraintes portent sur des vecteurs **de norme 1**), et la décroissance en $k$ (emboîtement des ensembles admissibles).

**Rédaction.** Notons $S_k$ l'ensemble des couples admissibles à l'étape $k$ (avec $S_1$ sans contrainte d'orthogonalité), de sorte que $\langle u_k,u'_k\rangle=\sup_{S_k}\langle a,a'\rangle$.

*Majoration.* Pour $(a,a')\in S_k$, Cauchy–Schwarz donne $\langle a,a'\rangle\leq\|a\|\,\|a'\|=1$, donc $\langle u_k,u'_k\rangle\leq1$.

*Positivité.* $S_k$ est non vide (question 1.b) et stable par $(a,a')\mapsto(-a,a')$ : en effet $\|-a\|=1$ et $\langle-a,u_l\rangle=0$ pour $l<k$. Si $(a,a')\in S_k$, alors $\langle u_k,u'_k\rangle\geq\max(\langle a,a'\rangle,\langle-a,a'\rangle)=|\langle a,a'\rangle|\geq0$.

*Décroissance.* Les contraintes de l'étape $k+1$ contiennent celles de l'étape $k$ : $S_{k+1}\subseteq S_k$, donc $\langle u_{k+1},u'_{k+1}\rangle=\sup_{S_{k+1}}\leq\sup_{S_k}=\langle u_k,u'_k\rangle$.

Ainsi $1\geq\langle u_1,u'_1\rangle\geq\cdots\geq\langle u_p,u'_p\rangle\geq0$. La fonction $\cos$ réalise une bijection continue strictement décroissante de $[0,\pi/2]$ sur $[0,1]$ ; en posant $\theta_k=\arccos\langle u_k,u'_k\rangle\in[0,\pi/2]$, la décroissance des produits scalaires donne $0\leq\theta_1\leq\cdots\leq\theta_p\leq\pi/2$, avec $\cos\theta_k=\langle u_k,u'_k\rangle$. $\square$

**Commentaire du correcteur.** Question souvent traitée. Le rapport demande de « soigneusement justifier que les produits scalaires étaient positifs, en utilisant à bon escient la définition des familles $u_k,u'_k$ », et signale comme erreur classique « d'oublier que la propriété les caractérisant était définie sur des familles de vecteurs de norme 1 » : l'argument de symétrie $a\mapsto-a$ n'est valable que parce que $-a$ reste admissible (unitaire et orthogonal aux $u_l$).

### Question 4.b

**Stratégie.** La question 3.d rend la matrice de Gram diagonale.

**Rédaction.** Pour $i\neq j$ : $u_i\in W_i$, $u'_j\in W_j$ et $W_i\perp W_j$ (question 3.d), donc $\mathrm{Gram}(u,u')_{i,j}=\langle u_i,u'_j\rangle=0$. Les coefficients diagonaux valent $\langle u_k,u'_k\rangle=\cos\theta_k$ (question 4.a). La matrice $\mathrm{Gram}(u,u')$ est donc diagonale et
$$\det(\mathrm{Gram}(u,u'))=\prod_{k=1}^{p}\cos\theta_k.\quad\square$$

**Commentaire du correcteur.** « Question facile souvent bien traitée » selon le rapport — à condition de citer 3.d pour la nullité des coefficients extra-diagonaux.

### Question 4.c

**Stratégie.** Le produit de réels de $[0,1]$ est majoré par 1 ; le cas d'égalité se ramène, via le cas d'égalité de Cauchy–Schwarz, à $u_k=u'_k$ pour tout $k$, d'où $V=V'$. On démontre l'équivalence par double implication, la réciproque utilisant la question 2.

**Rédaction.** Par 4.a, chaque $\cos\theta_k\in[0,1]$, donc $\det(\mathrm{Gram}(u,u'))=\prod_k\cos\theta_k\leq1$.

*Cas d'égalité.* Supposons $\prod_k\cos\theta_k=1$. Si un facteur était $<1$, le produit des autres étant $\leq1$, on aurait $\prod_k\cos\theta_k<1$ ; donc $\cos\theta_k=1$ pour tout $k$, soit $\langle u_k,u'_k\rangle=1=\|u_k\|\,\|u'_k\|$. Le cas d'égalité de Cauchy–Schwarz (vecteurs unitaires, coefficient de colinéarité $=\langle u_k,u'_k\rangle=1>0$) donne $u_k=u'_k$ pour tout $k$. Comme $u$ est une base de $V$ et $u'$ une base de $V'$ (question 3.a), $V=\mathrm{Vect}(u)=\mathrm{Vect}(u')=V'$.

*Réciproquement,* si $V=V'$, alors $\dim(V\cap V')=p$ et la question 2 donne $u_k=u'_k$ pour tout $k\leq p$ : $\mathrm{Gram}(u,u')=I_p$ et le déterminant vaut $1$.

**Conclusion : $\det(\mathrm{Gram}(u,u'))\leq1$, avec égalité si et seulement si $V=V'$.** $\square$

**Commentaire du correcteur.** « Question assez souvent bien traitée qui ne présentait pas de difficulté particulière si on se rappelait des questions précédentes ou de la condition d'égalité dans l'inégalité de Cauchy–Schwarz » (rapport). Ne pas oublier le sens réciproque de l'équivalence.

---

## Partie II

### Question 5.a

**Stratégie.** L'énoncé impose une définition précise du caractère alterné ($f(u\cdot\sigma)=\epsilon(\sigma)f(u)$) : on vérifie la multilinéarité sur la formule explicite, puis la propriété de permutation par une réindexation soigneuse de la somme de Leibniz — le rapport signale que c'est là que les erreurs ont été les plus fréquentes.

**Rédaction.** Notons $f(x_1,\dots,x_p)=[x_1,\dots,x_p]=\sum_{\sigma\in S_p}\epsilon(\sigma)\prod_{i=1}^p x_{\sigma(i),i}$.

*Multilinéarité.* Fixons $i$ et les colonnes $x_j$, $j\neq i$. Pour chaque $\sigma$, le terme $\epsilon(\sigma)\prod_k x_{\sigma(k),k}$ ne dépend de $x_i$ que par sa coordonnée $x_{\sigma(i),i}$, qui y figure linéairement (les autres facteurs sont des constantes). Une somme finie d'applications linéaires en $x_i$ est linéaire en $x_i$ : $f$ est linéaire en chaque variable.

*Caractère alterné.* Soit $\sigma\in S_p$ et $u=(x_1,\dots,x_p)$. La $i$-ème composante de $u\cdot\sigma$ est $x_{\sigma(i)}$, de coordonnées $(x_{m,\sigma(i)})_m$. Donc
$$f(u\cdot\sigma)=\sum_{\tau\in S_p}\epsilon(\tau)\prod_{i=1}^p x_{\tau(i),\,\sigma(i)}.$$
Dans le produit, posons $j=\sigma(i)$ : lorsque $i$ parcourt $\{1,\dots,p\}$, $j$ aussi, et $\prod_i x_{\tau(i),\sigma(i)}=\prod_j x_{\tau(\sigma^{-1}(j)),\,j}$. Donc
$$f(u\cdot\sigma)=\sum_{\tau\in S_p}\epsilon(\tau)\prod_{j=1}^p x_{(\tau\circ\sigma^{-1})(j),\,j}.$$
Le changement de variable $\rho=\tau\circ\sigma^{-1}$ est une bijection de $S_p$ (à $\sigma$ fixé), et $\epsilon(\tau)=\epsilon(\rho\circ\sigma)=\epsilon(\rho)\epsilon(\sigma)$ ($\epsilon$ est un morphisme de groupes). D'où
$$f(u\cdot\sigma)=\epsilon(\sigma)\sum_{\rho\in S_p}\epsilon(\rho)\prod_{j=1}^p x_{\rho(j),j}=\epsilon(\sigma)\,f(u).$$
**Ainsi $(x_1,\dots,x_p)\mapsto[x_1,\dots,x_p]\in\mathcal A_p(\mathbb R^p,\mathbb R)$.** $\square$

**Commentaire du correcteur.** Question traitée par quasiment toutes les copies « mais pas toujours soigneusement rédigée ». Le rapport admet l'interprétation en termes de déterminant (cours), mais exige sinon « les définitions précises de multilinéarité et d'alterné données dans l'énoncé » ; il signale des « erreurs récurrentes malheureuses dans l'écriture de l'action d'une permutation sur les coefficients » : la double réindexation ($j=\sigma(i)$ puis $\rho=\tau\sigma^{-1}$) doit être écrite, pas seulement évoquée. Toute caractérisation alternative d'« alterné » devait être justifiée.

### Question 5.b

**Stratégie.** Composer 5.a avec $f$ ; le jury exige de localiser exactement où sert la linéarité de $f$.

**Rédaction.** Posons $x_j=f(u_j)$ pour $u=(u_1,\dots,u_p)\in F^p$, de sorte que $g(u)=[x_1,\dots,x_p]$.

*Linéarité en chaque variable.* Fixons $i$ et les $u_j$, $j\neq i$. L'application $y\mapsto g(u_1,\dots,y,\dots,u_p)=[f(u_1),\dots,f(y),\dots,f(u_p)]$ est la composée de $f$ (**linéaire** par hypothèse) et de $z\mapsto[f(u_1),\dots,z,\dots,f(u_p)]$, linéaire d'après la question 5.a : elle est linéaire.

*Caractère alterné.* Pour $\sigma\in S_p$ : $g(u\cdot\sigma)=[f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})]=[x_{\sigma(1)},\dots,x_{\sigma(p)}]=\epsilon(\sigma)[x_1,\dots,x_p]=\epsilon(\sigma)g(u)$, d'après 5.a.

**Donc $g\in\mathcal A_p(F,\mathbb R)$.** $\square$

**Commentaire du correcteur.** « Question souvent bien traitée. Il fallait cependant faire apparaître clairement où la linéarité de $f$ intervenait » (rapport) : ici, dans la composition pour la linéarité en chaque variable ; le caractère alterné, lui, ne l'utilise pas.

### Question 6.a

**Stratégie.** Le rapport recommande d'appliquer 5.b « à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait » : on exhibe $f_e:x\mapsto(\langle e_i,x\rangle)_i$.

**Rédaction.** Soit $e=(e_1,\dots,e_p)\in E^p$. Définissons $f_e:E\to\mathbb R^p$, $x\mapsto(\langle e_1,x\rangle,\dots,\langle e_p,x\rangle)$ : elle est linéaire par linéarité du produit scalaire en sa seconde variable. Pour $u\in E^p$, la $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_{1\le i\le p}=f_e(u_j)$, donc
$$\Omega_p(e)(u)=\det(\mathrm{Gram}(e,u))=[f_e(u_1),\dots,f_e(u_p)].$$
La question 5.b, appliquée avec $F=E$ et $f=f_e$, donne **$\Omega_p(e)\in\mathcal A_p(E,\mathbb R)$**. $\square$

**Commentaire du correcteur.** Le rapport indiquait deux voies : « refaire un raisonnement similaire » ou « utiliser la précédente à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait ». L'explicitation de $f_e$ est la clé de la seconde.

### Question 6.b

**Stratégie.** La symétrie du produit scalaire donne $\mathrm{Gram}(u,e)={}^t\mathrm{Gram}(e,u)$, et on conclut par l'invariance du déterminant par transposition — le rapport souligne que la symétrie seule « n'était en rien suffisante ».

**Rédaction.** Pour tous $i,j$ : $\mathrm{Gram}(u,e)_{i,j}=\langle u_i,e_j\rangle=\langle e_j,u_i\rangle=\mathrm{Gram}(e,u)_{j,i}$ par symétrie du produit scalaire, donc $\mathrm{Gram}(u,e)={}^t\,\mathrm{Gram}(e,u)$. Comme $\det({}^tA)=\det(A)$ (cours MPSI),
$$\Omega_p(u)(e)=\det(\mathrm{Gram}(u,e))=\det(\mathrm{Gram}(e,u))=\Omega_p(e)(u).\quad\square$$

**Commentaire du correcteur.** « Question souvent traitée. La symétrie du produit scalaire était un des arguments mais n'était en rien suffisant. Il fallait utiliser que le déterminant d'une matrice est égal à celui de sa transposée » (rapport). Les deux arguments doivent figurer.

### Question 6.c

**Stratégie.** La difficulté, soulignée par le jury, est conceptuelle : $\Omega_p$ est à valeurs dans un espace de formes. La symétrie 6.b permet de transférer slot par slot les propriétés de 6.a.

**Rédaction.** Notons d'abord que $\mathcal A_p(E,\mathbb R)$ est un $\mathbb R$-espace vectoriel : c'est un sous-espace de $\mathcal F(E^p,\mathbb R)$ (la fonction nulle convient ; une combinaison linéaire de fonctions $p$-linéaires alternées vérifie encore les deux propriétés, par linéarité de l'évaluation). Par 6.a, $\Omega_p$ envoie bien $E^p$ dans $\mathcal A_p(E,\mathbb R)$.

*Linéarité en chaque variable.* Fixons $i\in\{1,\dots,p\}$, les vecteurs $e_j$ ($j\neq i$), $\lambda\in\mathbb R$ et $y,z\in E$. Pour tout $u\in E^p$ :
$$\Omega_p(e_1,\dots,\lambda y+z,\dots,e_p)(u)\overset{6.b}{=}\Omega_p(u)(e_1,\dots,\lambda y+z,\dots,e_p)\overset{6.a}{=}\lambda\,\Omega_p(u)(\dots,y,\dots)+\Omega_p(u)(\dots,z,\dots)$$
$$\overset{6.b}{=}\big(\lambda\,\Omega_p(\dots,y,\dots)+\Omega_p(\dots,z,\dots)\big)(u),$$
où l'on a utilisé en 6.a la $p$-linéarité de la forme $\Omega_p(u)$. Cette égalité valant pour tout $u$, elle vaut entre fonctions, c'est-à-dire dans $\mathcal A_p(E,\mathbb R)$.

*Caractère alterné.* Pour $\sigma\in S_p$ et tout $u\in E^p$ :
$$\Omega_p(e\cdot\sigma)(u)\overset{6.b}{=}\Omega_p(u)(e\cdot\sigma)\overset{6.a}{=}\epsilon(\sigma)\,\Omega_p(u)(e)\overset{6.b}{=}\epsilon(\sigma)\,\Omega_p(e)(u),$$
d'où $\Omega_p(e\cdot\sigma)=\epsilon(\sigma)\Omega_p(e)$ dans $\mathcal A_p(E,\mathbb R)$.

**Donc $\Omega_p\in\mathcal A_p\big(E,\mathcal A_p(E,\mathbb R)\big)$.** $\square$

**Commentaire du correcteur.** Le rapport situe la difficulté dans « le fait que l'on regardait une application à valeurs dans l'espace des formes multilinéaires alternées » ; une fois le problème posé (égalité de *fonctions*, vérifiée point par point), tout découle « des deux questions précédentes ». Il faut donc bien conclure par « pour tout $u$ », pas seulement écrire des égalités de réels.

### Question 7.a

**Stratégie.** Le piège (signalé par le jury) est de raisonner par matrices de passage : $M$ n'est pas supposée inversible et $E$ est abstrait. L'identité matricielle $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$, valable sans aucune hypothèse, et la multiplicativité du déterminant suffisent.

**Rédaction.** Soit $u\in E^p$ quelconque. Pour tous $i,j$ :
$$\mathrm{Gram}(e',u)_{i,j}=\Big\langle\sum_{k=1}^p M_{ik}e_k,\;u_j\Big\rangle=\sum_{k=1}^p M_{ik}\langle e_k,u_j\rangle=\big(M\,\mathrm{Gram}(e,u)\big)_{i,j},$$
par bilinéarité du produit scalaire. Donc $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$ et, par multiplicativité du déterminant (cours MPSI) :
$$\Omega_p(e')(u)=\det(M)\det(\mathrm{Gram}(e,u))=\det(M)\,\Omega_p(e)(u).$$
Ceci valant pour tout $u$ : **$\Omega_p(e')=\det(M)\,\Omega_p(e)$**. $\square$

**Commentaire du correcteur.** « Question qui nécessitait de faire attention à l'énoncé pour éviter de se tromper » : le rapport rappelle que « la matrice [n'était] pas nécessairement inversible, ce qui rendait les arguments de matrice de passage délicats, et possiblement faux ». Le calcul direct ci-dessus contourne entièrement l'écueil (l'autre voie acceptée utilisait le caractère alterné du produit mixte).

### Question 7.b

**Stratégie.** Équivalence par double implication. Sens « liée ⇒ $\Omega_p(e)=0$ » : dépendance linéaire des lignes de Gram. Sens « libre ⇒ $\Omega_p(e)\neq0$ » : la méthode du rapport — introduire une base orthonormée $b$ de $\mathrm{Vect}(e)$ (attention, $p$ n'est pas $\dim E$), appliquer 7.a, et constater $\Omega_p(b)\neq0$ par calcul direct.

**Rédaction.** *Si $e$ est liée*, écrivons $e_{i_0}=\sum_{i\neq i_0}\mu_i e_i$. Pour tout $u\in E^p$, la ligne $i_0$ de $\mathrm{Gram}(e,u)$, à savoir $(\langle e_{i_0},u_j\rangle)_j$, vaut $\sum_{i\neq i_0}\mu_i(\langle e_i,u_j\rangle)_j$ : combinaison linéaire des autres lignes. Le déterminant est nul (cours : déterminant nul si les lignes sont liées). Donc $\Omega_p(e)=0$.

*Si $e$ est libre*, posons $W=\mathrm{Vect}(e_1,\dots,e_p)$, de dimension $p$ (donc $p\leq d$). Le procédé de Gram–Schmidt (cours MPSI) fournit une base orthonormée $b=(b_1,\dots,b_p)$ de $W$. Chaque $e_i\in W$ se décompose dans la base orthonormée $b$ : $e_i=\sum_{j=1}^p\langle e_i,b_j\rangle\,b_j$. Posons $M_{ij}=\langle e_i,b_j\rangle$ : alors ${}^tM$ est la matrice de passage de $b$ à $e$, deux bases de $W$, donc $M$ est inversible et $\det M\neq0$. La question 7.a donne $\Omega_p(e)=\det(M)\,\Omega_p(b)$. Or $\Omega_p(b)(b)=\det(\mathrm{Gram}(b,b))=\det(I_p)=1\neq0$, donc $\Omega_p(b)\neq0$, et $\Omega_p(e)=\det(M)\Omega_p(b)\neq0$.

**Conclusion : $\Omega_p(e)\neq0\iff e$ libre.** $\square$

**Commentaire du correcteur.** Traitée « dans une bonne moitié des copies mais pas toujours parfaitement ». Le rapport insiste : « il fallait notamment faire attention que $p$ n'était pas nécessairement égal à $n$ », et décrit exactement la voie suivie ici (base orthonormée $b$ du sous-espace engendré, 7.a, et $\Omega_p(b)\neq0$ « par un calcul direct »).

### Question 7.c

**Stratégie.** Distinguer le cas dégénéré (famille liée), puis utiliser la chaîne 7.a / 6.b pour faire apparaître un carré.

**Rédaction.** Si $e$ est liée, $\Omega_p(e)=0$ (question 7.b) donc $\Omega_p(e)(e)=0\geq0$. Si $e$ est libre, reprenons $b$ et $M$ de la question 7.b ($e_i=\sum_j M_{ij}b_j$, $M$ inversible) :
$$\Omega_p(e)(e)\overset{7.a}{=}\det(M)\,\Omega_p(b)(e)\overset{6.b}{=}\det(M)\,\Omega_p(e)(b)\overset{7.a}{=}\det(M)^2\,\Omega_p(b)(b)=\det(M)^2\geq0.$$
**Dans tous les cas, $\Omega_p(e)(e)\geq0$** (et $>0$ si $e$ est libre, fait utile pour la suite). $\square$

**Commentaire du correcteur.** « Question régulièrement bien traitée » selon le rapport. Le cas liée doit être traité avant de manipuler $M$.

### Question 8.a

**Stratégie.** Calcul immédiat.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b)_{i,j}=\langle b_i,b_j\rangle=\delta_{ij}$, donc $\mathrm{Gram}(b,b)=I_p$ et
$$\mathrm{vol}_p(b)=\det(I_p)^{1/2}=1.\quad\square$$

**Commentaire du correcteur.** « Question très facile » d'après le rapport, qui en note la parenté avec la question 4.b.

### Question 8.b

**Stratégie.** C'est l'interprétation « volume $=$ base $\times$ hauteur ». La méthode du rapport : décomposer $e_1=\mathrm{pr}(e_1)+w$ avec $w\in\mathrm{Vect}(e_2,\dots,e_p)$, éliminer $w$ par linéarité (question 6.c) et nullité de $\Omega_p$ sur les familles liées (question 7.b), puis calculer un déterminant diagonal par blocs.

**Rédaction.** Posons $F=\mathrm{Vect}(e_2,\dots,e_p)$, sous-espace de dimension finie de $E$, de sorte que $E=F\oplus F^{\perp}$ (cours MPSI). Notons $g=\mathrm{pr}(e_1)\in F^{\perp}$ et $w=e_1-g\in F$.

La famille $(w,e_2,\dots,e_p)$ est liée : si $w=0$ elle contient le vecteur nul ; sinon $w\in F$ fournit une relation non triviale. Par la question 7.b, $\Omega_p(w,e_2,\dots,e_p)=0$. La linéarité de $\Omega_p$ en sa première variable (question 6.c) donne alors, avec $e'=(g,e_2,\dots,e_p)$ :
$$\Omega_p(e)=\Omega_p(g,e_2,\dots,e_p)+\Omega_p(w,e_2,\dots,e_p)=\Omega_p(e').$$
On en déduit, en utilisant deux fois la question 6.b :
$$\Omega_p(e)(e)=\Omega_p(e')(e)\overset{6.b}{=}\Omega_p(e)(e')=\Omega_p(e')(e').$$
Calculons $\mathrm{Gram}(e',e')$ : $\langle g,g\rangle=\|g\|^2$ ; pour $j\geq2$, $\langle g,e_j\rangle=0$ car $g\in F^{\perp}$ et $e_j\in F$ (et de même $\langle e_j,g\rangle=0$). La matrice est donc diagonale par blocs :
$$\mathrm{Gram}(e',e')=\begin{pmatrix}\|g\|^2 & 0\\ 0 & \mathrm{Gram}(e_2^p,e_2^p)\end{pmatrix},\qquad \det=\|g\|^2\,\det(\mathrm{Gram}(e_2^p,e_2^p))$$
(déterminant d'une matrice triangulaire par blocs, cours MPSI). D'où $\mathrm{vol}_p(e)^2=\|g\|^2\,\mathrm{vol}_{p-1}(e_2^p)^2$ et, ces quantités étant positives :
$$\boxed{\ \mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\;\mathrm{vol}_{p-1}(e_2^p).\ }\quad\square$$

[Figure : parallélotope engendré par $e$ ; $\mathrm{vol}_{p-1}(e_2^p)$ est l'aire de la « base » et $\|\mathrm{pr}(e_1)\|$ la « hauteur » de $e_1$ au-dessus de $\mathrm{Vect}(e_2,\dots,e_p)$.]

**Commentaire du correcteur.** « Question plus difficile et peu souvent bien rédigée » (rapport), qui décrit exactement ce schéma : « écrire soigneusement la décomposition du projeté orthogonal de $e_1$ », utiliser « la linéarité du produit mixte par rapport à sa première colonne » et le fait qu'« une colonne combinaison linéaire des autres » annule le produit mixte. La double application de 6.b pour traiter aussi le second argument est le point que beaucoup ont escamoté.

### Question 8.c

**Stratégie.** Inégalité de Hadamard, par récurrence sur $p$ via 8.b et Pythagore ; le rapport exige de « préciser soigneusement les cas d'égalité », ce que permet la stricte positivité des facteurs (famille libre).

**Rédaction.** Récurrence sur $p\geq1$.

*Initialisation.* $\mathrm{vol}_1(e_1)=\langle e_1,e_1\rangle^{1/2}=\|e_1\|$ : égalité, et une famille à un vecteur est trivialement orthogonale deux à deux.

*Hérédité.* Soit $p\geq2$, supposons le résultat pour $p-1$, et soit $e$ libre. La sous-famille $e_2^p$ est libre. Avec les notations de 8.b ($F=\mathrm{Vect}(e_2^p)$, $g=\mathrm{pr}(e_1)$, $w=e_1-g\in F$), le théorème de Pythagore donne $\|e_1\|^2=\|g\|^2+\|w\|^2$, donc
$$\|g\|\leq\|e_1\|,\quad\text{avec égalité si et seulement si } w=0,\text{ i.e. } e_1\in F^{\perp},\text{ i.e. } e_1\perp e_j\ (j\geq2).$$
De plus $g\neq0$ : sinon $e_1=w\in F$ contredirait la liberté de $e$. Par hypothèse de récurrence, $0<\mathrm{vol}_{p-1}(e_2^p)\leq\prod_{i=2}^p\|e_i\|$ avec égalité si et seulement si $e_2,\dots,e_p$ sont orthogonaux deux à deux (la stricte positivité venant de la question 7.c, cas libre). La question 8.b donne alors
$$\mathrm{vol}_p(e)=\|g\|\,\mathrm{vol}_{p-1}(e_2^p)\leq\prod_{i=1}^p\|e_i\|.$$
*Cas d'égalité.* Les deux facteurs de gauche sont strictement positifs. Si l'une des deux inégalités $\|g\|\leq\|e_1\|$ ou $\mathrm{vol}_{p-1}(e_2^p)\leq\prod_{i\geq2}\|e_i\|$ était stricte, le produit serait strictement inférieur à $\prod_i\|e_i\|$ (produit d'inégalités entre réels strictement positifs). L'égalité équivaut donc à l'égalité dans chacune, c'est-à-dire : $e_1\perp e_j$ pour $j\geq2$ **et** $e_2,\dots,e_p$ orthogonaux deux à deux — soit exactement : $e$ orthogonale deux à deux. $\square$

**Commentaire du correcteur.** Le rapport confirme la méthode (« par une récurrence ») et insiste : la question « nécessitait de préciser soigneusement les cas d'égalité » — d'où l'argument de stricte positivité, indispensable pour remonter de l'égalité du produit à l'égalité de chaque facteur.

### Question 9.a

**Stratégie.** Même mécanique qu'en 7.c, en reliant la matrice $M$ de 7.a à la matrice de passage $P^e_b$ par transposition.

**Rédaction.** Par hypothèse $e_j=\sum_i(P^e_b)_{ij}b_i$, soit $e_i=\sum_j M_{ij}b_j$ avec $M={}^tP^e_b$ ; et $\det(M)=\det(P^e_b)$ (invariance du déterminant par transposition). Comme $b$ est orthonormée, $\Omega_p(b)(b)=\det(I_p)=1$ et :
$$\Omega_p(e)(e)\overset{7.a}{=}\det(P^e_b)\,\Omega_p(b)(e)\overset{6.b}{=}\det(P^e_b)\,\Omega_p(e)(b)\overset{7.a}{=}\det(P^e_b)^2\,\Omega_p(b)(b)=\det(P^e_b)^2.$$
D'où $\mathrm{vol}_p(e)=\sqrt{\det(P^e_b)^2}=\boxed{|\det(P^e_b)|}$. $\square$

**Commentaire du correcteur.** « Question traitée dans un nombre significatif de copies, et souvent bien » ; le rapport signale qu'elle « pouvait se faire d'une manière analogue à la question 7c ». Attention à la transposition entre la convention de 7.a et celle de la matrice de passage.

### Question 9.b

**Stratégie.** C'est la question de synthèse de la partie : traiter d'abord le cas dégénéré (famille liée) via 7.b, puis, pour deux familles libres, se ramener via 7.a et 9.a aux familles $u,u'$ de la partie I, et conclure par $\det\mathrm{Gram}(u,u')\in[0,1]$ (questions 4.b–4.c). On établit au passage une **identité** $(\star)$ qui resservira en 13.a.

**Rédaction.** *Cas dégénéré.* Si $e$ est liée, $\Omega_p(e)=0$ (question 7.b) et le membre de gauche est nul ; si $e'$ est liée, $\Omega_p(e)(e')=\Omega_p(e')(e)=0$ (questions 6.b puis 7.b). Le membre de droite étant positif (question 7.c), l'inégalité est acquise.

*Cas général.* Supposons $e$ et $e'$ libres, et posons $V=\mathrm{Vect}(e)$, $V'=\mathrm{Vect}(e')$, tous deux de dimension $p$ (donc $p\leq d$ et la partie I s'applique). Soient $u,u'$ les familles de la partie I associées à $(V,V')$ : par la question 3.a, $u$ est une base orthonormée de $V$ et $u'$ de $V'$. Écrivons $e_i=\sum_j Q_{ij}u_j$ et $e'_i=\sum_j Q'_{ij}u'_j$. Alors :
$$\Omega_p(e)(e')\overset{7.a}{=}\det(Q)\,\Omega_p(u)(e')\overset{6.b}{=}\det(Q)\,\Omega_p(e')(u)\overset{7.a}{=}\det(Q)\det(Q')\,\Omega_p(u')(u)\overset{6.b}{=}\det(Q)\det(Q')\,\Omega_p(u)(u').$$
Par la question 9.a (appliquée aux bases orthonormées $u$ de $\mathrm{Vect}(e)$ et $u'$ de $\mathrm{Vect}(e')$, avec $P^e_u={}^tQ$) : $|\det Q|=\mathrm{vol}_p(e)$ et $|\det Q'|=\mathrm{vol}_p(e')$. Enfin $\Omega_p(u)(u')=\det(\mathrm{Gram}(u,u'))=\prod_k\cos\theta_k$ par la question 4.b. D'où l'identité :
$$(\star)\qquad |\Omega_p(e)(e')|=\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\,\det(\mathrm{Gram}(u,u')).$$
Comme $\det(\mathrm{Gram}(u,u'))\in[0,1]$ (questions 4.a et 4.c), on conclut :
$$\boxed{\ |\Omega_p(e)(e')|\leq\mathrm{vol}_p(e)\,\mathrm{vol}_p(e').\ }\quad\square$$

**Commentaire du correcteur.** « Question peu traitée et dont la rédaction a de plus été fréquemment insuffisante » (rapport). Le schéma attendu est exactement celui-ci : « distinguer le cas d'une famille non libre en utilisant 7b », puis « des bases orthonormales […], un argument similaire à 7a et la fin de la partie 1 pour majorer ». L'identité $(\star)$, plus précise que l'inégalité demandée, est l'investissement qui rend la question 13.a abordable.

---

## Partie III

On fixe une base orthonormée $e=(e_1,\dots,e_d)$ de $E$ et $1\leq p\leq d$.

### Question 10.a

**Stratégie.** On développe $\omega(u)$ par multilinéarité dans la base $e$, on élimine les multi-indices à répétition grâce à un lemme d'annulation (conséquence de la définition d'« alterné » de l'énoncé), puis on regroupe les multi-indices injectifs par leur réarrangement croissant : la somme intérieure est exactement $\Omega_p(e_\alpha)(u)$ par la formule du produit mixte. C'est la « justification combinatoire précise » réclamée par le jury.

**Rédaction.** *Lemme.* Si $f\in\mathcal A_p(F,G)$ et si $u_k=u_l$ avec $k\neq l$, alors $f(u)=0$. En effet, pour la transposition $\tau=(k\ l)$, $u\cdot\tau=u$, donc $f(u)=f(u\cdot\tau)=\epsilon(\tau)f(u)=-f(u)$, d'où $2f(u)=0$ puis $f(u)=0$.

Soit $\omega\in\mathcal A_p(E,\mathbb R)$ et $u=(u_1,\dots,u_p)\in E^p$. Décomposons chaque $u_k=\sum_{j=1}^d\langle e_j,u_k\rangle\,e_j$ (base orthonormée). En développant successivement par linéarité en chacune des $p$ variables (sommes finies, aucune interversion délicate) :
$$\omega(u)=\sum_{(j_1,\dots,j_p)\in\{1,\dots,d\}^p}\Big(\prod_{k=1}^p\langle e_{j_k},u_k\rangle\Big)\,\omega(e_{j_1},\dots,e_{j_p}).$$
Par le lemme, seuls subsistent les $p$-uplets $(j_1,\dots,j_p)$ d'indices **deux à deux distincts**. Un tel uplet s'écrit de manière unique $j_k=i_{\sigma(k)}$ où $\alpha=(i_1<\cdots<i_p)\in\mathcal I_p$ est le réarrangement croissant des valeurs et $\sigma\in S_p$ l'unique permutation associée ; alors $(e_{j_1},\dots,e_{j_p})=e_\alpha\cdot\sigma$, donc $\omega(e_{j_1},\dots,e_{j_p})=\epsilon(\sigma)\,\omega(e_\alpha)$. La sommation se réindexe par $(\alpha,\sigma)\in\mathcal I_p\times S_p$ :
$$\omega(u)=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\sum_{\sigma\in S_p}\epsilon(\sigma)\prod_{k=1}^p\langle e_{i_{\sigma(k)}},u_k\rangle.$$
Or $\mathrm{Gram}(e_\alpha,u)_{m,k}=\langle e_{i_m},u_k\rangle$, et la formule définissant le produit mixte (rappelée dans l'énoncé) donne précisément
$$\Omega_p(e_\alpha)(u)=\det(\mathrm{Gram}(e_\alpha,u))=\sum_{\sigma\in S_p}\epsilon(\sigma)\prod_{k=1}^p\langle e_{i_{\sigma(k)}},u_k\rangle.$$
Donc $\omega(u)=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)(u)$ pour tout $u$, soit
$$\boxed{\ \omega=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\,\Omega_p(e_\alpha).\ }\quad\square$$

**Commentaire du correcteur.** « Question peu traitée » selon le rapport : elle « nécessitait, à partir de la formule définissant $\omega(u)$, une justification combinatoire précise utilisant le caractère alterné pour vérifier que l'ensemble d'indexation était bien $\mathcal I_p$ ». Les trois étapes à ne pas escamoter : le lemme d'annulation (qui se *déduit* de la définition de l'énoncé), l'unicité de la factorisation $(\alpha,\sigma)$, et l'identification de la somme intérieure avec $\Omega_p(e_\alpha)(u)$.

### Question 10.b

**Stratégie.** Les axiomes de produit scalaire sont immédiats sauf le caractère défini, qui découle de 10.a. L'orthonormalité de la famille repose sur le calcul $\Omega_p(e_\alpha)(e_\gamma)=\delta_{\alpha\gamma}$ — le point subtil étant la nullité pour $\alpha\neq\gamma$ via une colonne nulle de la matrice de Gram.

**Rédaction.** *Produit scalaire.* L'application $(\omega,\omega')\mapsto\sum_\alpha\omega(e_\alpha)\omega'(e_\alpha)$ est bilinéaire (chaque évaluation $\omega\mapsto\omega(e_\alpha)$ est linéaire) et symétrique. Elle est positive : $\langle\omega,\omega\rangle=\sum_\alpha\omega(e_\alpha)^2\geq0$. Elle est définie : si $\langle\omega,\omega\rangle=0$, alors $\omega(e_\alpha)=0$ pour tout $\alpha$, et la question 10.a donne $\omega=0$. C'est donc un produit scalaire sur $\mathcal A_p(E,\mathbb R)$.

*Orthonormalité.* Pour $\alpha,\gamma\in\mathcal I_p$, calculons $\Omega_p(e_\alpha)(e_\gamma)=\det(\mathrm{Gram}(e_\alpha,e_\gamma))$. Si $\alpha=\gamma$, $\mathrm{Gram}(e_\alpha,e_\alpha)=I_p$ et le déterminant vaut 1. Si $\alpha\neq\gamma$, ces deux uplets strictement croissants n'ont pas le même ensemble de valeurs : il existe un indice $\gamma_k\notin\{\alpha_1,\dots,\alpha_p\}$, et la colonne $k$ de $\mathrm{Gram}(e_\alpha,e_\gamma)$, à savoir $(\langle e_{\alpha_m},e_{\gamma_k}\rangle)_m$, est nulle ($e$ orthonormée) : le déterminant est nul. Donc $\Omega_p(e_\alpha)(e_\gamma)=\delta_{\alpha\gamma}$, et
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle=\sum_{\gamma\in\mathcal I_p}\delta_{\alpha\gamma}\delta_{\beta\gamma}=\delta_{\alpha\beta}.$$
La famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal I_p}$ est orthonormée, donc libre ; elle est génératrice par 10.a : c'est une **base orthonormée** de $\mathcal A_p(E,\mathbb R)$.

*Dimension.* Un élément de $\mathcal I_p$ est déterminé par son ensemble de valeurs, partie à $p$ éléments de $\{1,\dots,d\}$ : $|\mathcal I_p|=\binom dp$, donc
$$\boxed{\ \dim\mathcal A_p(E,\mathbb R)=\binom dp.\ }\quad\square$$

**Commentaire du correcteur.** « Question souvent traitée sans difficulté majeure » selon le rapport, qui identifie le point subtil : « remarquer que si $\alpha\neq\beta$, l'une au moins des colonnes de la matrice $\mathrm{Gram}(e_\alpha,e_\beta)$ était nulle ». Il signale aussi que « le cardinal de $\mathcal I_p$ n'a pas toujours été calculé correctement » : c'est $\binom dp$, et non $\binom dp p!$ ni $d^p$.

### Question 10.c

**Stratégie.** Pour $p=d-1$, un élément de $\mathcal I_{d-1}$ est déterminé par l'unique indice manquant : on a une bijection naturelle avec $\{1,\dots,d\}$, et l'application linéaire envoyant une base orthonormée sur une base orthonormée est une isométrie.

**Rédaction.** (Ici $p=d-1$, donc $d\geq2$.) Pour $i\in\{1,\dots,d\}$, notons $\alpha_i\in\mathcal I_{d-1}$ l'unique $(d-1)$-uplet strictement croissant énumérant $\{1,\dots,d\}\setminus\{i\}$ ; l'application $i\mapsto\alpha_i$ est une bijection de $\{1,\dots,d\}$ sur $\mathcal I_{d-1}$ (un élément de $\mathcal I_{d-1}$ omet exactement un indice). Par la question 10.b, $\big(\Omega_{d-1}(e_{\alpha_i})\big)_{1\leq i\leq d}$ est une base orthonormée de $\mathcal A_{d-1}(E,\mathbb R)$, espace de dimension $\binom d{d-1}=d=\dim E$.

Soit $\varphi$ l'unique application linéaire de $\mathcal A_{d-1}(E,\mathbb R)$ dans $E$ définie par $\varphi\big(\Omega_{d-1}(e_{\alpha_i})\big)=e_i$ pour tout $i$. Pour $\omega=\sum_i\lambda_i\,\Omega_{d-1}(e_{\alpha_i})$ :
$$\|\varphi(\omega)\|^2=\Big\|\sum_i\lambda_i e_i\Big\|^2=\sum_i\lambda_i^2=\|\omega\|^2,$$
les deux égalités extrêmes résultant du théorème de Pythagore dans chacune des deux bases orthonormées. Ainsi $\varphi$ est linéaire et conserve la norme, donc est injective ; les dimensions étant égales, elle est bijective. Elle conserve le produit scalaire par l'identité de polarisation : **$\varphi$ est une isométrie de $\mathcal A_{d-1}(E,\mathbb R)$ sur $E$**. $\square$

**Commentaire du correcteur.** « Question très peu traitée » : le rapport indique qu'il fallait remarquer qu'un élément de $\mathcal I_p$ était déterminé par « le seul indice manquant », construire la bijection entre les deux familles orthonormées, puis conclure « soit par un calcul, soit par un résultat de cours » que l'application est une isométrie.

### Question 11

**Stratégie.** Appliquer 10.a à $\omega=\Omega_p(u)$, évaluer en $v$, et faire apparaître la définition (1) via la symétrie 6.b. Le jury attend des références explicites à chaque étape.

**Rédaction.** Par la question 6.a, $\Omega_p(u)\in\mathcal A_p(E,\mathbb R)$. La question 10.a lui appliquée donne
$$\Omega_p(u)=\sum_{\alpha\in\mathcal I_p}\Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha).$$
En évaluant en $v\in E^p$ et en utilisant la question 6.b ($\Omega_p(e_\alpha)(v)=\Omega_p(v)(e_\alpha)$) :
$$\Omega_p(u)(v)=\sum_{\alpha\in\mathcal I_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha)=\langle\Omega_p(u),\Omega_p(v)\rangle,$$
la dernière égalité étant la définition (1). $\square$

**Commentaire du correcteur.** Le rapport juge la question « trop souvent mal rédigée, notamment sans donner de détails sur les calculs faits ni référence aux questions précédentes justifiant ces calculs » : trois lignes suffisent, mais avec les références 10.a et 6.b au point exact d'emploi.

### Question 12

**Stratégie.** L'idée du rapport : sur la famille génératrice $\{\Omega_p(u)\}_{u\in E^p}$, le produit scalaire vaut $\Omega_p(u)(v)=\det(\mathrm{Gram}(u,v))$, quantité intrinsèque ; deux formes bilinéaires coïncidant sur une famille génératrice coïncident partout.

**Rédaction.** Soit $f$ une autre base orthonormée de $E$, et notons $\langle\cdot,\cdot\rangle_e$, $\langle\cdot,\cdot\rangle_f$ les deux produits scalaires définis par (1) à partir de $e$ et $f$. La démonstration de la question 11 n'utilise de la base que son caractère orthonormé : elle vaut donc verbatim pour $f$, et pour tous $u,v\in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e=\Omega_p(u)(v)=\langle\Omega_p(u),\Omega_p(v)\rangle_f,$$
où $\Omega_p(u)(v)=\det(\mathrm{Gram}(u,v))$ ne dépend que du produit scalaire de $E$.

Par la question 10.b, la famille $\{\Omega_p(u)\mid u\in E^p\}$ contient la base $(\Omega_p(e_\alpha))_\alpha$ : elle engendre $\mathcal A_p(E,\mathbb R)$. Soient alors $\omega=\sum_i\lambda_i\Omega_p(u^i)$ et $\omega'=\sum_j\mu_j\Omega_p(v^j)$ (sommes finies) : par bilinéarité des deux formes,
$$\langle\omega,\omega'\rangle_e=\sum_{i,j}\lambda_i\mu_j\,\Omega_p(u^i)(v^j)=\langle\omega,\omega'\rangle_f.$$
**Les deux produits scalaires coïncident : (1) ne dépend que du produit scalaire de $E$.** $\square$

**Commentaire du correcteur.** « Question traitée majoritairement dans les meilleures copies » ; le rapport situe la difficulté dans « une bonne compréhension du produit scalaire introduit » et valide précisément l'idée suivie ici : « réécrire le produit scalaire $\langle\Omega_p(u),\Omega_p(v)\rangle$ en termes de $\Omega(u)(v)$ et justifier que ce dernier terme ne dépendait que du produit scalaire choisi sur $E$ ».

---

## Partie IV

Soit $p\in\{1,\dots,d\}$. On utilisera librement la conséquence suivante de la question 7.a : **si $e$ et $e'$ sont deux bases d'un même sous-espace $V$ de dimension $p$, alors $\Omega_p(e')=\det{}_e(e')\,\Omega_p(e)$** — en effet, $e'_i=\sum_j M_{ij}e_j$ avec $M={}^tP^{e'}_e$, et $\det M=\det P^{e'}_e=\det_e(e')$.

### Question 13.a

**Stratégie.** Équivalence par double implication. Le sens direct (« même espace ⇒ colinéaires ») est une application de 7.a. Le sens réciproque est, comme l'indique le rapport, « bien plus délicat » : la colinéarité force le cas d'égalité dans l'inégalité de la question 9.b — via l'identité $(\star)$ — donc $\det\mathrm{Gram}(u,u')=1$, et la question 4.c conclut $V=V'$.

**Rédaction.** Notons $V=\mathrm{Vect}(e)$ et $V'=\mathrm{Vect}(e')$, de dimension $p$ (familles libres). Par la question 7.b, $\Omega_p(e)\neq0$ et $\Omega_p(e')\neq0$.

*($\Leftarrow$)* Si $V=V'$, alors $e$ et $e'$ sont deux bases de $V$ et la remarque liminaire donne $\Omega_p(e')=\det_e(e')\,\Omega_p(e)$ : les deux formes sont colinéaires.

*($\Rightarrow$)* Supposons $\Omega_p(e)$ et $\Omega_p(e')$ colinéaires ; étant toutes deux non nulles, il existe $\lambda\neq0$ avec $\Omega_p(e')=\lambda\,\Omega_p(e)$. Évaluons :
- en $e'$ : $\mathrm{vol}_p(e')^2=\Omega_p(e')(e')=\lambda\,\Omega_p(e)(e')$ ;
- en $e$ : $\Omega_p(e')(e)=\lambda\,\mathrm{vol}_p(e)^2$, et $\Omega_p(e')(e)=\Omega_p(e)(e')$ par la question 6.b.

En combinant : $\mathrm{vol}_p(e')^2=\lambda^2\,\mathrm{vol}_p(e)^2$, d'où $|\lambda|=\mathrm{vol}_p(e')/\mathrm{vol}_p(e)$ (les volumes sont $>0$ pour des familles libres, question 7.c), puis
$$|\Omega_p(e)(e')|=|\lambda|\,\mathrm{vol}_p(e)^2=\mathrm{vol}_p(e)\,\mathrm{vol}_p(e').$$
Or l'identité $(\star)$ établie dans la rédaction de la question 9.b donne, avec les familles $u,u'$ de la partie I associées à $(V,V')$ :
$$|\Omega_p(e)(e')|=\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\,\det(\mathrm{Gram}(u,u')).$$
En divisant par $\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')>0$ : $\det(\mathrm{Gram}(u,u'))=1$. Le cas d'égalité de la question 4.c donne alors $V=V'$. $\square$

**Commentaire du correcteur.** « Question très peu traitée dans son intégralité, essentiellement dans les meilleures copies » (rapport). « L'une des implications était une conséquence facile de la question 7a. L'autre implication était bien plus délicate, notamment car elle nécessitait d'utiliser des résultats des différentes parties du sujet qu'il fallait avoir assimilés » : ici, 6.b, 7.b, 7.c, l'identité de 9.b et le cas d'égalité de 4.c. C'est l'exemple type de question récompensant une lecture cumulative du sujet.

### Question 13.b

**Stratégie.** Existence : pour une base orthonormée $b$ de $V$ appartenant à $C$, $\Omega_p(b)$ convient (car $\mathrm{vol}_p=1$ et $\det_b(e)=\mathrm{vol}_p(e)$ pour $e\in C$). Unicité : tester sur cette base.

**Rédaction.** Soit $b$ une base orthonormée de $V$ (Gram–Schmidt). Si $b\notin C$, remplaçons $b$ par $\bar b=(-b_1,b_2,\dots,b_p)$, base orthonormée de $V$ vérifiant $\det_b(\bar b)=-1<0$ : $b$ et $\bar b$ ne sont pas en relation, donc sont dans les deux classes distinctes ; l'une des deux appartient à $C$. On peut donc supposer $b\in C$ orthonormée.

*Existence.* Posons $\Psi(V,C)=\Omega_p(b)$. Soit $e\in C$ : c'est une base de $V$, et par la remarque liminaire $\Omega_p(e)=\det_b(e)\,\Omega_p(b)$. Comme $b$ et $e$ sont dans la même classe $C$, $\det_b(e)>0$, et la question 9.a donne $\mathrm{vol}_p(e)=|\det(P^e_b)|=|\det_b(e)|=\det_b(e)$. Donc
$$\Omega_p(e)=\mathrm{vol}_p(e)\,\Psi(V,C)\qquad\text{pour tout } e\in C.$$
*Unicité.* Si $\Psi_1$ et $\Psi_2$ conviennent, l'égalité testée sur $e=b\in C$ donne $\Omega_p(b)=\mathrm{vol}_p(b)\,\Psi_i=\Psi_i$ pour $i=1,2$ (car $\mathrm{vol}_p(b)=1$, question 8.a). Donc $\Psi_1=\Psi_2$. $\square$

**Commentaire du correcteur.** « Question peu traitée » ; le rapport décrit exactement ce schéma : « l'unicité était une conséquence du fait que, pour une base orthonormale $e$ du sous-espace $V$, on avait $\mathrm{vol}_p(e)=1$ », et pour l'existence « il suffisait de remarquer que, pour une telle famille $e$ dans $C$, $\Omega_p(e)$ convenait ». Le seul soin supplémentaire : justifier qu'une base orthonormée peut être choisie **dans la classe** $C$.

### Question 14.a

**Stratégie.** Norme : via la question 11 et $\mathrm{Gram}(b,b)=I_p$. Injectivité : 13.a donne l'égalité des sous-espaces, puis un argument de signe (le déterminant de passage vaut $+1$) donne l'égalité des orientations.

**Rédaction.** *Norme.* Soit $(V,C)\in\widetilde{\mathrm{Gr}}(p,E)$ et $b\in C$ orthonormée, de sorte que $\Psi(V,C)=\Omega_p(b)$ (question 13.b). Alors
$$\|\Psi(V,C)\|^2=\langle\Omega_p(b),\Omega_p(b)\rangle\overset{Q11}{=}\Omega_p(b)(b)=\det(\mathrm{Gram}(b,b))=\det(I_p)=1.$$
Donc $\Psi$ est à valeurs dans la sphère unité de $\mathcal A_p(E,\mathbb R)$.

*Injectivité.* Supposons $\Psi(V,C)=\Psi(V',C')$ et choisissons $b\in C$, $b'\in C'$ orthonormées : $\Omega_p(b)=\Omega_p(b')$. Ces deux formes non nulles sont colinéaires, donc par la question 13.a, $V=\mathrm{Vect}(b)=\mathrm{Vect}(b')=V'$. Les familles $b,b'$ sont alors deux bases du même $V$, et la remarque liminaire donne $\Omega_p(b')=\det_b(b')\,\Omega_p(b)$ ; comme $\Omega_p(b')=\Omega_p(b)\neq0$, on obtient $\det_b(b')=1>0$ : $b$ et $b'$ sont en relation, donc dans la même classe, soit $C=C'$. $\square$

**Commentaire du correcteur.** « Question très rarement traitée » (rapport) : « la condition sur la norme découlait des calculs de $\det(\mathrm{Gram}(e,e))$ pour une famille orthonormale » et « l'injectivité était une conséquence de 13a et d'un argument de signe garantissant que les orientations coïncidaient ». Ne pas oublier ce dernier argument : 13.a seule ne donne que $V=V'$.

### Question 14.b

**Stratégie.** Méthode séquentielle (Bolzano–Weierstrass), recommandée par le rapport : représenter chaque point de l'image par une base orthonormée, extraire une sous-suite convergente dans le compact $S^p$ (produit fini de compacts), vérifier que la limite est orthonormée, et conclure par continuité de $\Omega_p$ — continuité qu'on établit en lisant ses coordonnées dans la base orthonormée de la question 10.b.

**Rédaction.** *Continuité de $\Omega_p:E^p\to\mathcal A_p(E,\mathbb R)$.* Fixons la base orthonormée $e$ de $E$ et la base orthonormée $(\Omega_p(e_\alpha))_{\alpha\in\mathcal I_p}$ de $\mathcal A_p(E,\mathbb R)$ (question 10.b). Par la question 10.a, la coordonnée de $\Omega_p(c)$ sur $\Omega_p(e_\alpha)$ est $\Omega_p(c)(e_\alpha)=\det(\mathrm{Gram}(c,e_\alpha))$ : c'est une fonction polynomiale des réels $\langle c_i,e_j\rangle$, eux-mêmes fonctions continues de $c$ (formes bilinéaires en dimension finie, donc continues — cours MP). Chaque coordonnée de $\Omega_p(c)$ dépend donc continûment de $c$ et, en dimension finie, la convergence équivaut à la convergence coordonnée par coordonnée : $\Omega_p$ est continue.

*Compacité.* Soit $(\omega_n)_{n}$ une suite de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$. Écrivons $\omega_n=\Psi(V_n,C_n)$ et choisissons une base orthonormée $b^{(n)}=(b^{(n)}_1,\dots,b^{(n)}_p)\in C_n$, de sorte que $\omega_n=\Omega_p(b^{(n)})$ (question 13.b). Chaque $b^{(n)}_i$ appartient à la sphère unité $S$ de $E$, compacte (fermée bornée en dimension finie) ; $S^p$ est compact comme produit fini de compacts. Par la propriété de Bolzano–Weierstrass, il existe une extraction $\varphi$ telle que $b^{(\varphi(n))}\to b=(b_1,\dots,b_p)\in S^p$. Par continuité du produit scalaire :
$$\langle b_i,b_j\rangle=\lim_n\langle b^{(\varphi(n))}_i,b^{(\varphi(n))}_j\rangle=\delta_{ij},$$
donc $b$ est orthonormée, en particulier libre. Posons $V=\mathrm{Vect}(b)$ (dimension $p$) et $C$ l'orientation de $V$ contenant $b$ : par la question 13.b, $\Omega_p(b)=\Psi(V,C)\in\Psi(\widetilde{\mathrm{Gr}}(p,E))$. Enfin, par continuité de $\Omega_p$ :
$$\omega_{\varphi(n)}=\Omega_p(b^{(\varphi(n))})\xrightarrow[n\to\infty]{}\Omega_p(b)=\Psi(V,C).$$
Toute suite de $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ admet donc une sous-suite convergeant **dans** $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ : par définition (propriété de Bolzano–Weierstrass), **cet ensemble est compact**. $\square$

*(Variante, mentionnée par le jury : montrer que l'image est fermée et bornée — le caractère borné résultant de la question 14.a — dans l'espace de dimension finie $\mathcal A_p(E,\mathbb R)$.)*

**Commentaire du correcteur.** « Question difficile très rarement traitée » (rapport), qui décrit la voie suivie : « un critère séquentiel, en choisissant des bases orthonormales $e^{(n)}$ […] en utilisant la compacité de la sphère unité de $E$ » — l'extraction « diagonale » évoquée se réduit ici à la compacité du produit fini $S^p$, au programme. La continuité de $\Omega_p$ doit être justifiée, pas seulement affirmée.

### Question 15

**Stratégie.** Double implication. Pour $p=d$, l'image est une paire $\{\omega_0,-\omega_0\}$, non connexe par arcs (théorème des valeurs intermédiaires) — c'est, selon le rapport, « la partie la plus accessible ». Pour $p\leq d-1$, on relie deux points quelconques par concaténation de deux types de chemins de bases orthonormées : la rotation simultanée des $u_k$ vers les $u'_k$ dans les plans deux à deux orthogonaux $W_k$ (question 3.d, suivant l'indication), et le retournement d'orientation par rotation de $b_1$ à travers un vecteur unitaire de $V^{\perp}$ — possible précisément parce que $d-p\geq1$.

**Rédaction.** Notons $\mathcal G=\Psi(\widetilde{\mathrm{Gr}}(p,E))$. On rappelle (question 13.b) que pour toute famille orthonormée $c$ de $p$ vecteurs, $\Omega_p(c)=\Psi(\mathrm{Vect}(c),\,\mathrm{cl}(c))\in\mathcal G$, où $\mathrm{cl}(c)$ est l'orientation contenant $c$ ; et (question 14.b) que $\Omega_p$ est continue sur $E^p$.

**Cas $p=d$ : $\mathcal G$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, muni de ses deux orientations : $\widetilde{\mathrm{Gr}}(d,E)$ a deux éléments. Soit $b$ une base orthonormée de $E$ et $\bar b=(-b_1,b_2,\dots,b_d)$ : par la question 7.a (avec $M=\mathrm{diag}(-1,1,\dots,1)$), $\Omega_d(\bar b)=-\Omega_d(b)$. Donc $\mathcal G=\{\omega_0,-\omega_0\}$ avec $\omega_0=\Omega_d(b)$, $\|\omega_0\|=1$ (question 14.a), et ces deux points sont distincts. Supposons qu'un chemin continu $\gamma:[0,1]\to\mathcal G$ relie $\omega_0$ à $-\omega_0$. La fonction $h:t\mapsto\langle\gamma(t),\omega_0\rangle$ est continue (composée de $\gamma$ et d'une forme linéaire en dimension finie, continue), avec $h(0)=1$, $h(1)=-1$ : par le théorème des valeurs intermédiaires, $h$ s'annule. Or $h$ ne prend que les valeurs $\pm1$ sur $\mathcal G$ : contradiction. Donc $\mathcal G$ n'est pas connexe par arcs.

**Cas $p\leq d-1$ : $\mathcal G$ est connexe par arcs.** La relation « être reliés par un chemin continu à valeurs dans $\mathcal G$ » est une relation d'équivalence sur $\mathcal G$ (cours MP : symétrie par renversement du paramètre, transitivité par concaténation). Soient $(V,C)$ et $(V',C')$ dans $\widetilde{\mathrm{Gr}}(p,E)$.

*Étape 1 (retournement d'orientation).* Soit $b\in C$ orthonormée. Comme $\dim V^{\perp}=d-p\geq1$, choisissons $w\in V^{\perp}$ unitaire et posons, pour $t\in[0,1]$ :
$$c(t)=\big(\cos(\pi t)\,b_1+\sin(\pi t)\,w,\;b_2,\dots,b_p\big).$$
Pour chaque $t$, $c(t)$ est orthonormée : $\|c_1(t)\|^2=\cos^2(\pi t)+\sin^2(\pi t)=1$ (car $b_1\perp w$, unitaires) et $\langle c_1(t),b_j\rangle=0$ pour $j\geq2$ (car $b_1\perp b_j$ et $w\in V^{\perp}$). Le chemin $t\mapsto\Omega_p(c(t))$ est continu (composée de $t\mapsto c(t)$, continue, et de $\Omega_p$), à valeurs dans $\mathcal G$, et relie $\Omega_p(b)=\Psi(V,C)$ à $\Omega_p(-b_1,b_2,\dots,b_p)=\Psi(V,\bar C)$, où $\bar C$ est l'autre orientation de $V$ (car $\det_b(-b_1,b_2,\dots,b_p)=-1<0$). **Ainsi $\Psi(V,C)\sim\Psi(V,\bar C)$ pour tout $(V,C)$.**

[Figure : rotation de $b_1$ vers $-b_1$ dans le plan $\mathrm{Vect}(b_1,w)$, le vecteur $w$ unitaire orthogonal à $V$ servant de « dimension de dégagement » — c'est ici qu'intervient $p\leq d-1$.]

*Étape 2 (rotation entre les deux sous-espaces).* Soient $u,u'$ les familles de la partie I associées à $(V,V')$ ; ce sont des bases orthonormées de $V$ et $V'$ (question 3.a), avec $\langle u_k,u'_k\rangle=\cos\theta_k$, $\theta_k\in[0,\pi/2]$ (question 4.a), et les plans $W_k=\mathrm{Vect}(u_k,u'_k)$ deux à deux orthogonaux (question 3.d). Pour chaque $k$ : si $\theta_k=0$, alors $\langle u_k,u'_k\rangle=1$ et le cas d'égalité de Cauchy–Schwarz donne $u'_k=u_k$ ; on pose $u_k(t)=u_k$. Si $\theta_k>0$, posons
$$w_k=\frac{u'_k-\cos\theta_k\,u_k}{\sin\theta_k}\in W_k :$$
on vérifie $\langle w_k,u_k\rangle=\frac{\cos\theta_k-\cos\theta_k}{\sin\theta_k}=0$ et $\|u'_k-\cos\theta_k u_k\|^2=1-\cos^2\theta_k=\sin^2\theta_k$, donc $w_k$ est unitaire et $u'_k=\cos\theta_k\,u_k+\sin\theta_k\,w_k$. Posons alors $u_k(t)=\cos(t\theta_k)\,u_k+\sin(t\theta_k)\,w_k\in W_k$ pour $t\in[0,1]$.

Pour chaque $t$, la famille $u(t)=(u_1(t),\dots,u_p(t))$ est orthonormée : $\|u_k(t)\|=1$ (combinaison $\cos/\sin$ de deux vecteurs unitaires orthogonaux) et, pour $k\neq l$, $u_k(t)\in W_k\perp W_l\ni u_l(t)$ (question 3.d). De plus $u(0)=u$ et $u(1)=u'$. Le chemin $t\mapsto\Omega_p(u(t))$ est continu, à valeurs dans $\mathcal G$, et relie $\Omega_p(u)=\Psi(V,\mathrm{cl}(u))$ à $\Omega_p(u')=\Psi(V',\mathrm{cl}(u'))$.

*Conclusion.* En notant que $\mathrm{cl}(u)\in\{C,\bar C\}$ et $\mathrm{cl}(u')\in\{C',\bar C'\}$, la chaîne
$$\Psi(V,C)\ \sim\ \Psi(V,\mathrm{cl}(u))\ \sim\ \Psi(V',\mathrm{cl}(u'))\ \sim\ \Psi(V',C')$$
(étape 1, étape 2, étape 1) montre que deux points quelconques de $\mathcal G$ sont reliés par un chemin continu dans $\mathcal G$ : **$\mathcal G$ est connexe par arcs.**

**Bilan : $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est connexe par arcs si et seulement si $p\leq d-1$.** $\square$

**Commentaire du correcteur.** « Question très peu traitée et difficile » (rapport) : « le fait que $p=d$ implique la non-connexité par arcs était la partie la plus accessible de la preuve » — un candidat pressé devait au moins la rédiger. Le sens direct exploite l'indication (question 3.d) : l'orthogonalité des plans $W_k$ est exactement ce qui permet de faire tourner *simultanément* les $u_k$ vers les $u'_k$ en restant orthonormé ; et l'hypothèse $p\leq d-1$ ne sert qu'au retournement d'orientation, ce qui éclaire la dichotomie de l'énoncé.