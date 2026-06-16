# Corrigé — Concours X-ENS 2022, Épreuve de Mathématiques A (XLSR), filière MP

**Thème et fil directeur.** Le sujet étudie les propriétés topologiques de l'ensemble des sous-espaces vectoriels orientés de dimension $p$ d'un espace euclidien $E$ (la grassmannienne orientée), via une application explicite à valeurs dans la sphère unité de l'espace des formes $p$-linéaires alternées (le plongement de Plücker, jamais nommé dans l'énoncé). La partie I établit des préliminaires de géométrie euclidienne (angles principaux entre deux sous-espaces, déterminants de Gram) ; la partie II construit les formes $\Omega_p(e)$ et le $p$-volume ; la partie III munit $\mathcal A_p(E,\mathbb R)$ d'une structure euclidienne intrinsèque ; la partie IV en déduit la compacité de l'image de la grassmannienne orientée et caractérise sa connexité par arcs. Aucun outil hors programme n'est nécessaire : tout repose sur l'algèbre multilinéaire, les espaces euclidiens et la topologie des espaces vectoriels normés de dimension finie.

## Carte stratégique

- **Statistiques (rapport du jury).** 2272 copies corrigées ; moyenne 8,06/20 et écart-type 3,70 pour les candidats français (6,59/20 pour les internationaux). Un peu plus d'une centaine de copies au-dessus de 14/20, dont 12 notes de 20/20 — « un peu plus faible que les années précédentes ».
- **Barème.** Le rapport indique que « la pondération des questions est généralement proportionnelle à leur difficulté », mais avertit qu'« il est absolument nécessaire de prendre le temps de fournir une rédaction correcte des réponses données, y compris pour les résultats élémentaires » et que « la stratégie de survoler le sujet en ne répondant qu'aux questions les plus simples ne peut aboutir à une note correcte ».
- **Ordre de traitement conseillé.** Les parties I et II ont été « largement traitées » ainsi que le début de la partie III : c'est là que se gagne le cœur des points, à condition d'une rédaction irréprochable (les questions 1a, 3a, 4b, 5a, 7c, 8a sont quasi gratuites mais notées sur la rigueur). Les questions discriminantes sont 3b, 8b, 9b, 10a, 12, puis toute la partie IV, « peu touchée dans l'ensemble », qui « nécessitait d'avoir bien assimilé les résultats et notations des premières parties ».
- **Pièges signalés transversalement par le jury.** Confondre $p$ (cardinal des familles) et $d=\dim E$ ; remplacer l'espace euclidien abstrait $E$ par $\mathbb R^n$ ; utiliser une autre caractérisation du caractère alterné que celle de l'énoncé « sans prendre la peine de justifier leur équivalence » ; ne pas citer explicitement les questions antérieures utilisées.

---

# Partie I

Soient $V$ et $V'$ deux sous-espaces de $E$ de dimension $p\geq 1$.

### Question 1a

**Stratégie.** Existence d'un maximum : la borne supérieure doit être *atteinte*. On invoque la compacité des sphères unités en dimension finie et la continuité du produit scalaire, puis le théorème des bornes atteintes.

**Rédaction.** Notons $S=\{a\in V : \|a\|=1\}$ et $S'=\{a'\in V' : \|a'\|=1\}$. Dans l'espace $E$ de dimension finie, $S$ et $S'$ sont fermés (images réciproques de $\{1\}$ par l'application continue $\|\cdot\|$, intersectées avec les fermés $V$, $V'$ — sous-espaces de dimension finie, donc fermés) et bornés, donc compacts ; $S\times S'$ est compact comme produit fini de compacts. L'application $(a,a')\mapsto \langle a,a'\rangle$ est bilinéaire sur un produit d'espaces de dimension finie, donc continue (résultat du programme). Par le **théorème des bornes atteintes**, elle atteint son maximum sur le compact non vide $S\times S'$ (non vide car $\dim V=\dim V'=p\geq 1$) : il existe $(u_1,u'_1)\in S\times S'$ tel que
$$\langle u_1,u'_1\rangle=\sup\{\langle a,a'\rangle \mid (a,a')\in V\times V',\ \|a\|=\|a'\|=1\}. \qquad\square$$

**Commentaire du correcteur.** Question abordée dans toutes les copies ; la majorité a invoqué « la compacité des sphères unités et la continuité du produit scalaire à bon escient ». Le piège sanctionné : « certaines copies se sont malheureusement contentées de justifier l'existence d'une borne supérieure sans justifier qu'elle était atteinte ».

### Question 1b

**Stratégie.** Récurrence sur $k$ : à chaque étape, l'ensemble des couples admissibles est le produit des sphères unités de deux sous-espaces dont il faut *préciser* la dimension (point exigé par le jury), pour garantir qu'il est non vide et compact, puis on rejoue la question 1a.

**Rédaction.** Construisons $(u_k,u'_k)$ par récurrence forte sur $k\in[\![1,p]\!]$, en imposant à chaque étape $u_k\in V$, $u'_k\in V'$, $\|u_k\|=\|u'_k\|=1$ et $\langle u_k,u_l\rangle=\langle u'_k,u'_l\rangle=0$ pour $l<k$.

*Initialisation* : la question 1a fournit $(u_1,u'_1)$.

*Hérédité* : soit $k\in[\![2,p]\!]$, supposons $u_1,\dots,u_{k-1}$ et $u'_1,\dots,u'_{k-1}$ construits, familles orthonormées de $V$ et $V'$ respectivement. Posons
$$V_k = V\cap \operatorname{Vect}(u_1,\dots,u_{k-1})^{\perp}, \qquad V'_k = V'\cap \operatorname{Vect}(u'_1,\dots,u'_{k-1})^{\perp}.$$
Comme $(u_1,\dots,u_{k-1})$ est une famille orthonormée de $V$, $V_k$ est le supplémentaire orthogonal dans $V$ de $\operatorname{Vect}(u_1,\dots,u_{k-1})$, donc $\dim V_k = p-(k-1)\geq 1$ ; de même $\dim V'_k\geq 1$. L'ensemble des couples admissibles à l'étape $k$ est exactement $S_k\times S'_k$, où $S_k$ (resp. $S'_k$) est la sphère unité de $V_k$ (resp. $V'_k$) : c'est un compact non vide, par le même argument qu'en 1a. Le théorème des bornes atteintes appliqué à $(a,a')\mapsto\langle a,a'\rangle$, continue, fournit $(u_k,u'_k)\in S_k\times S'_k$ réalisant le supremum (ii). Par construction $u_k\perp u_l$ et $u'_k\perp u'_l$ pour $l<k$, et tous les vecteurs sont unitaires : les familles $u$ et $u'$ obtenues à l'issue sont orthonormées et satisfont (i) et (ii). $\square$

**Commentaire du correcteur.** Question abordée dans la majorité des copies « mais à la rédaction parfois trop rapide ou bâclée ». Le jury attendait explicitement qu'on précise « sur quels sous-espaces vectoriels on le faisait » : l'identification de l'ensemble des contraintes comme produit de sphères unités de $V_k$ et $V'_k$, avec le calcul de dimension garantissant la non-vacuité, est le cœur de la note.

### Question 2

**Stratégie.** Récurrence sur $k\leq m:=\dim(V\cap V')$ : si $u_l=u'_l$ pour $l<k$, un vecteur unitaire de $V\cap V'$ orthogonal aux $u_l$ existe (argument de dimension) et donne un couple admissible de produit scalaire $1$ ; comme Cauchy–Schwarz majore le sup par $1$, le maximum vaut $1$, et le cas d'égalité de Cauchy–Schwarz force $u_k=u'_k$. C'est exactement le schéma indiqué par le rapport.

**Rédaction.** Posons $m=\dim(V\cap V')\geq 1$. Montrons par récurrence forte sur $k\in[\![1,m]\!]$ que $u_k=u'_k$ et $u_k\in V\cap V'$.

Soit $k\in[\![1,m]\!]$ ; supposons $u_l=u'_l\in V\cap V'$ pour tout $l<k$ (hypothèse vide si $k=1$). Posons
$$F_k=(V\cap V')\cap\operatorname{Vect}(u_1,\dots,u_{k-1})^{\perp}.$$
Comme $u_1,\dots,u_{k-1}\in V\cap V'$, $\operatorname{Vect}(u_1,\dots,u_{k-1})$ est un sous-espace de dimension $k-1$ de $V\cap V'$, donc $\dim F_k = m-(k-1)\geq 1$ : il existe $a\in F_k$ avec $\|a\|=1$. Le couple $(a,a)$ est admissible pour le supremum définissant $\langle u_k,u'_k\rangle$ : en effet $a\in V$, $a\in V'$, $\|a\|=1$, $\langle a,u_l\rangle=0$ et $\langle a,u'_l\rangle=\langle a,u_l\rangle=0$ pour $l<k$ (puisque $u'_l=u_l$). Donc
$$\langle u_k,u'_k\rangle \geq \langle a,a\rangle = 1.$$
Par ailleurs, l'**inégalité de Cauchy–Schwarz** donne, pour tout couple admissible $(a,a')$, $\langle a,a'\rangle\leq\|a\|\,\|a'\|=1$, donc $\langle u_k,u'_k\rangle\leq 1$. Ainsi $\langle u_k,u'_k\rangle=1=\|u_k\|\,\|u'_k\|$ : c'est le **cas d'égalité de Cauchy–Schwarz**, la famille $(u_k,u'_k)$ est liée, $u'_k=\lambda u_k$ avec, par $\langle u_k,u'_k\rangle=\lambda\|u_k\|^2=1$, $\lambda=1$. Donc $u_k=u'_k$, et $u_k\in V$, $u'_k\in V'$ donnent $u_k\in V\cap V'$, ce qui clôt la récurrence. $\square$

**Commentaire du correcteur.** « Première question où bon nombre de candidats n'ont soit pas fourni de réponse soit présenté une rédaction manquant de soin et justification. » Le rapport valide précisément la méthode ci-dessus : récurrence, cas d'égalité de Cauchy–Schwarz, « et un argument pour justifier que le maximum valait bien 1 » — c'est l'exhibition du couple $(a,a)$ admissible qui fait cet argument, et qui requiert le calcul de dimension de $F_k$.

### Question 3a

**Stratégie.** Une famille orthonormée est libre ; il reste à comparer son cardinal à $\dim V$.

**Rédaction.** Par construction (question 1b), $u=(u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$, donc libre (résultat de cours). Elle compte $p=\dim V$ vecteurs : c'est une famille libre de cardinal maximal, donc une **base orthonormée de $V$**. $\square$

**Commentaire du correcteur.** Question « beaucoup plus facile » : le caractère orthonormé venait des questions précédentes, « il suffisait de justifier que le cardinal de la famille était bien celui de la dimension de $V$ » — ne pas oublier cette phrase.

### Question 3b

**Stratégie.** C'est la question difficile de la partie. Suivant l'indication, on perturbe $u_k$ en $u_k(t)=\frac{u_k+tu_l}{\|u_k+tu_l\|}$ pour $l>k$ : le couple $(u_k(t),u'_k)$ reste admissible pour le supremum de l'étape $k$, donc $t\mapsto\langle u_k(t),u'_k\rangle$ admet un **maximum intérieur en $t=0$** ; sa dérivée s'y annule, ce qui donne $\langle u_l,u'_k\rangle=0$. Le jury souligne que le calcul de dérivée n'a de valeur que couplé à cet argument d'extremum.

**Rédaction.** Soient $k\in[\![1,p-1]\!]$ et $l\in[\![k+1,p]\!]$. Comme $u$ est orthonormée, $\|u_k+tu_l\|^2=1+t^2>0$ pour tout $t\in\mathbb R$ : l'application
$$\varphi : t\mapsto \langle u_k(t),u'_k\rangle = \frac{\langle u_k,u'_k\rangle + t\,\langle u_l,u'_k\rangle}{\sqrt{1+t^2}}$$
est définie et dérivable sur $\mathbb R$ (quotient de fonctions dérivables à dénominateur non nul).

Pour tout $t$, le couple $(u_k(t),u'_k)$ est admissible pour le supremum définissant $\langle u_k,u'_k\rangle$ : en effet $u_k(t)\in V$ (combinaison linéaire de $u_k,u_l\in V$), $\|u_k(t)\|=1$, et pour $j<k$, $\langle u_k(t),u_j\rangle=0$ car $u_k\perp u_j$ et $u_l\perp u_j$ (famille $u$ orthonormée, $j<k<l$) ; les contraintes sur $u'_k$ sont inchangées. Par maximalité de $\langle u_k,u'_k\rangle$ :
$$\forall t\in\mathbb R,\quad \varphi(t)\leq \varphi(0).$$
La fonction dérivable $\varphi$ admet donc un maximum local (en fait global) au point *intérieur* $t=0$ de l'intervalle ouvert $\mathbb R$ : par la condition nécessaire d'extremum, $\varphi'(0)=0$. Or
$$\varphi'(t)=\frac{\langle u_l,u'_k\rangle\sqrt{1+t^2}-\big(\langle u_k,u'_k\rangle+t\langle u_l,u'_k\rangle\big)\frac{t}{\sqrt{1+t^2}}}{1+t^2},\qquad \varphi'(0)=\langle u_l,u'_k\rangle.$$
Donc $\langle u_l,u'_k\rangle=0$ pour tout $l\in[\![k+1,p]\!]$, c'est-à-dire
$$\boxed{u'_k\in\operatorname{Vect}(u_{k+1},\dots,u_p)^{\perp}.}\qquad\square$$

**Commentaire du correcteur.** « Question difficile traitée correctement dans peu de copies. » Le rapport pointe que « beaucoup de copies ont cherché à calculer une dérivée, sans avoir réfléchi à l'utilisation qui pourrait en être faite » : le point décisif est la vérification de l'*admissibilité* de $u_k(t)$ (caractère maximal de $\langle u_k,u'_k\rangle$), qui légitime l'annulation de la dérivée en un extremum.

### Question 3c

**Stratégie.** L'orthogonalité à $u_1,\dots,u_k$ vient de l'orthonormalité de $u$ ; celle à $u'_1,\dots,u'_k$ est exactement la question 3b relue dans l'autre sens.

**Rédaction.** Soit $k\in[\![1,p-1]\!]$. Pour $l\leq k$, $\langle u_{k+1},u_l\rangle=0$ puisque $u$ est orthonormée. Pour $l\leq k$, la question 3b appliquée au rang $l$ donne $u'_l\in\operatorname{Vect}(u_{l+1},\dots,u_p)^{\perp}$ ; comme $k+1\geq l+1$, $u_{k+1}\in\operatorname{Vect}(u_{l+1},\dots,u_p)$, donc $\langle u_{k+1},u'_l\rangle=0$. Par linéarité du produit scalaire, $u_{k+1}$ est orthogonal à toute combinaison linéaire des $u_1,\dots,u_k,u'_1,\dots,u'_k$ :
$$u_{k+1}\in\big(\operatorname{Vect}(u_1,\dots,u_k)+\operatorname{Vect}(u'_1,\dots,u'_k)\big)^{\perp}.\qquad\square$$

**Commentaire du correcteur.** « Question souvent bien traitée à partir du résultat de la précédente » — citer 3b explicitement, comme l'exige le rapport pour toute utilisation de question antérieure.

### Question 3d

**Stratégie.** Il faut quatre orthogonalités $\langle u_j,u_k\rangle$, $\langle u_j,u'_k\rangle$, $\langle u'_j,u_k\rangle$, $\langle u'_j,u'_k\rangle$ pour $j\neq k$. Deux viennent de l'orthonormalité, une de 3b, et la dernière de la **symétrie des rôles de $u$ et $u'$** dans la définition (point souligné par le jury) : l'argument de 3b vaut mot pour mot en perturbant $u'_k$.

**Rédaction.** La définition des couples $(u_k,u'_k)$ (question 1b) est symétrique en les deux familles : l'argument de la question 3b, appliqué en perturbant la *seconde* composante par $u'_k(t)=\frac{u'_k+tu'_l}{\|u'_k+tu'_l\|}$ ($l>k$), couple admissible avec $u_k$, donne de même
$$\forall k\in[\![1,p-1]\!],\quad u_k\in\operatorname{Vect}(u'_{k+1},\dots,u'_p)^{\perp}. \tag{3b$'$}$$
Soient alors $j<k$ dans $[\![1,p]\!]$. On a :
- $\langle u_j,u_k\rangle = 0$ et $\langle u'_j,u'_k\rangle=0$ (familles orthonormées, question 1b) ;
- $\langle u_k,u'_j\rangle=0$ : question 3b au rang $j$, car $k>j$ ;
- $\langle u_j,u'_k\rangle=0$ : relation (3b$'$) au rang $j$, car $k>j$.

Tout générateur de $W_j=\operatorname{Vect}(u_j,u'_j)$ est donc orthogonal à tout générateur de $W_k=\operatorname{Vect}(u_k,u'_k)$ ; par bilinéarité, $W_j\perp W_k$ : les sous-espaces $W_1,\dots,W_p$ sont **deux à deux orthogonaux**. $\square$

**Commentaire du correcteur.** Question « souvent traitée, mais parfois avec une rédaction insuffisante » : il fallait « utiliser les résultats des questions précédentes et la symétrie des rôles de $u_k$ et $u'_k$ ». L'omission fréquente est la quatrième orthogonalité $\langle u_j,u'_k\rangle$, qui n'est *pas* la question 3b telle quelle.

### Question 4a

**Stratégie.** Deux points à établir : $\langle u_k,u'_k\rangle\in[0,1]$ (positivité via la symétrie $a\mapsto-a$ de l'ensemble des contraintes — qui porte sur des vecteurs de *norme 1*, point signalé par le jury — et majoration par Cauchy–Schwarz), et la décroissance en $k$ (emboîtement des ensembles de contraintes). On conclut avec la bijection décroissante $\cos:[0,\pi/2]\to[0,1]$.

**Rédaction.** Notons $S_k\times S'_k$ l'ensemble des couples admissibles à l'étape $k$ (notations de 1b), et $c_k=\langle u_k,u'_k\rangle=\max_{S_k\times S'_k}\langle a,a'\rangle$.

*Majoration.* Par Cauchy–Schwarz, $\langle a,a'\rangle\leq\|a\|\|a'\|=1$ sur $S_k\times S'_k$, donc $c_k\leq 1$.

*Positivité.* Si $(a,a')\in S_k\times S'_k$, alors $(-a,a')\in S_k\times S'_k$ : en effet $-a\in V$, $\|-a\|=\|a\|=1$ et $\langle -a,u_l\rangle=0$ pour $l<k$. Donc $c_k\geq\max(\langle a,a'\rangle,\langle -a,a'\rangle)=|\langle a,a'\rangle|\geq 0$.

*Décroissance.* Les contraintes de l'étape $k+1$ contiennent celles de l'étape $k$ (orthogonalité à $u_1,\dots,u_k$ au lieu de $u_1,\dots,u_{k-1}$, idem pour les $u'_l$), donc $S_{k+1}\times S'_{k+1}\subset S_k\times S'_k$ et $c_{k+1}\leq c_k$.

La fonction $\cos$ réalise une bijection continue strictement décroissante de $[0,\pi/2]$ sur $[0,1]$. Posons $\theta_k=\arccos(c_k)\in[0,\pi/2]$ : alors $\cos\theta_k=c_k=\langle u_k,u'_k\rangle$, et la décroissance de $(c_k)$ jointe à la décroissance de $\arccos$ donne $\theta_1\leq\theta_2\leq\dots\leq\theta_p$. $\square$

*[Figure : dans chaque plan $W_k$, les vecteurs unitaires $u_k$ et $u'_k$ formant l'angle principal $\theta_k$, les plans $W_1,\dots,W_p$ étant deux à deux orthogonaux.]*

**Commentaire du correcteur.** « Il fallait soigneusement justifier que les produits scalaires étaient positifs, en utilisant à bon escient la définition des familles $u_k,u'_k$. Une erreur classique a été d'oublier que la propriété les caractérisant était définie sur des familles de vecteurs de norme 1 » : c'est ce qui rend licite la substitution $a\mapsto -a$.

### Question 4b

**Stratégie.** Les orthogonalités de 3b, (3b$'$) et 3d montrent que $\operatorname{Gram}(u,u')$ est diagonale.

**Rédaction.** Pour $i\neq j$, $\operatorname{Gram}(u,u')_{i,j}=\langle u_i,u'_j\rangle=0$ : si $i>j$ c'est la question 3b au rang $j$, si $i<j$ c'est la relation (3b$'$) établie en 3d. Les coefficients diagonaux valent $\langle u_k,u'_k\rangle=\cos\theta_k$ (question 4a). La matrice $\operatorname{Gram}(u,u')$ est donc diagonale et
$$\boxed{\det(\operatorname{Gram}(u,u'))=\prod_{k=1}^{p}\cos(\theta_k).}\qquad\square$$

**Commentaire du correcteur.** « Question facile souvent bien traitée. »

### Question 4c

**Stratégie.** Chaque facteur est dans $[0,1]$. Le cas d'égalité force chaque cosinus à valoir $1$, et le cas d'égalité de Cauchy–Schwarz identifie alors les bases, donc les sous-espaces.

**Rédaction.** Par 4a, $\cos\theta_k\in[0,1]$ pour tout $k$, donc $\det(\operatorname{Gram}(u,u'))=\prod_k\cos\theta_k\leq 1$.

*Cas d'égalité.* Si $\prod_k\cos\theta_k=1$ avec chaque facteur dans $[0,1]$, alors $\cos\theta_k=1$ pour tout $k$, i.e. $\langle u_k,u'_k\rangle=1=\|u_k\|\|u'_k\|$. Le cas d'égalité de Cauchy–Schwarz (vecteurs unitaires, produit scalaire $>0$) donne $u_k=u'_k$ pour tout $k$, comme en question 2. Comme $u$ est une base de $V$ (question 3a) et, par le même argument, $u'$ une base de $V'$, on conclut
$$V=\operatorname{Vect}(u_1,\dots,u_p)=\operatorname{Vect}(u'_1,\dots,u'_p)=V'.$$
Réciproquement si $V=V'$, la question 2 (avec $\dim(V\cap V')=p$) donne $u=u'$ et $\det(\operatorname{Gram}(u,u'))=\det(I_p)=1$. **L'égalité a lieu si et seulement si $V=V'$.** $\square$

**Commentaire du correcteur.** « Question assez souvent bien traitée », sans difficulté « si on se rappelait des questions précédentes ou de la condition d'égalité dans l'inégalité de Cauchy-Schwarz ».

---

# Partie II

Pour $e\in E^p$, $\Omega_p(e):E^p\to\mathbb R$ est définie par $\Omega_p(e)(u)=\det(\operatorname{Gram}(e,u))$.

### Question 5a

**Stratégie.** Le produit mixte est le déterminant en les colonnes : on invoque la $p$-linéarité du déterminant par rapport aux colonnes et l'effet d'une permutation des colonnes (cours de MPSI), en vérifiant que cela correspond exactement à la définition d'« alternée » donnée par l'énoncé.

**Rédaction.** Pour $x=(x_1,\dots,x_p)\in(\mathbb R^p)^p$, $[x_1,\dots,x_p]=\det\big((x_1|\cdots|x_p)\big)$.

*Multilinéarité.* D'après le cours, le déterminant est une forme $p$-linéaire des colonnes de la matrice : pour $i$ fixé et $x_1,\dots,x_{i-1},x_{i+1},\dots,x_p$ fixés, $y\mapsto[x_1,\dots,x_{i-1},y,x_{i+1},\dots,x_p]$ est linéaire. (On peut aussi le lire directement sur la formule : chaque terme $\epsilon(\sigma)\prod_i x_{\sigma(i),i}$ est linéaire en la colonne $j$, car $x_{\sigma(j),j}$ y figure exactement une fois.)

*Caractère alterné au sens de l'énoncé.* Pour $\sigma\in\mathfrak S_p$, $(x\cdot\sigma)$ a pour $i$-ième colonne $x_{\sigma(i)}$ ; d'après le cours (effet d'une permutation des colonnes sur le déterminant),
$$[x_{\sigma(1)},\dots,x_{\sigma(p)}]=\det\big((x_{\sigma(1)}|\cdots|x_{\sigma(p)})\big)=\epsilon(\sigma)\det\big((x_1|\cdots|x_p)\big)=\epsilon(\sigma)[x_1,\dots,x_p].$$
Donc $(x_1,\dots,x_p)\mapsto[x_1,\dots,x_p]\in\mathcal A_p(\mathbb R^p,\mathbb R)$. $\square$

**Commentaire du correcteur.** Question traitée par quasiment toutes les copies « mais pas toujours soigneusement rédigée ». Le jury insiste : il fallait utiliser « les définitions précises de multilinéarité et d'alterné données dans l'énoncé » (ou l'interprétation déterminant), et il a constaté « des erreurs récurrentes malheureuses dans l'écriture de l'action d'une permutation sur les coefficients ». Toute caractérisation alternative du caractère alterné devait être justifiée.

### Question 5b

**Stratégie.** Composer chaque slot par $f$ linéaire préserve la $p$-linéarité (c'est *là* que la linéarité de $f$ sert, point exigé par le jury) ; le caractère alterné se transporte car permuter les $u_i$ permute les $f(u_i)$.

**Rédaction.** Soit $i\in[\![1,p]\!]$ et $u_1,\dots,u_{i-1},u_{i+1},\dots,u_p\in F$ fixés. L'application
$$y\mapsto g(u_1,\dots,y,\dots,u_p)=[f(u_1),\dots,f(y),\dots,f(u_p)]$$
est la composée de $y\mapsto f(y)$, **linéaire par hypothèse**, et de $z\mapsto[f(u_1),\dots,z,\dots,f(u_p)]$, linéaire d'après la question 5a : elle est linéaire.

Pour $\sigma\in\mathfrak S_p$ et $u\in F^p$, en notant $v=(f(u_1),\dots,f(u_p))\in(\mathbb R^p)^p$, on a $\big(f(u_{\sigma(i)})\big)_{1\leq i\leq p}=v\cdot\sigma$, donc d'après la question 5a :
$$g(u\cdot\sigma)=[v\cdot\sigma]=\epsilon(\sigma)[v]=\epsilon(\sigma)g(u).$$
Ainsi $g\in\mathcal A_p(F,\mathbb R)$. $\square$

**Commentaire du correcteur.** « Question souvent bien traitée. Il fallait cependant faire apparaître clairement où la linéarité de $f$ intervenait dans la réponse. »

### Question 6a

**Stratégie.** La $j$-ième colonne de $\operatorname{Gram}(e,u)$ est l'image de $u_j$ par l'application linéaire $f_e:x\mapsto(\langle e_i,x\rangle)_{1\leq i\leq p}$ : on applique 5b avec $f=f_e$, en explicitant $f$ et $g$ comme le demande le rapport.

**Rédaction.** Fixons $e\in E^p$ et posons
$$f_e : E\to\mathbb R^p,\qquad f_e(x)=\big(\langle e_1,x\rangle,\dots,\langle e_p,x\rangle\big).$$
L'application $f_e$ est linéaire par linéarité du produit scalaire en sa seconde variable. Pour $u\in E^p$, la $j$-ième colonne de $\operatorname{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_{1\leq i\leq p}=f_e(u_j)$, donc
$$\Omega_p(e)(u)=\det\big((f_e(u_1)|\cdots|f_e(u_p))\big)=[f_e(u_1),\dots,f_e(u_p)].$$
La question 5b, appliquée à $F=E$ et $f=f_e$, donne $\Omega_p(e)\in\mathcal A_p(E,\mathbb R)$. $\square$

**Commentaire du correcteur.** « On pouvait soit refaire un raisonnement similaire aux questions précédentes, soit utiliser la précédente à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait. »

### Question 6b

**Stratégie.** $\operatorname{Gram}(u,e)$ est la transposée de $\operatorname{Gram}(e,u)$ ; la symétrie du produit scalaire seule ne suffit pas (avertissement du jury) : il faut l'invariance du déterminant par transposition.

**Rédaction.** Pour tous $i,j$, par symétrie du produit scalaire,
$$\operatorname{Gram}(u,e)_{i,j}=\langle u_i,e_j\rangle=\langle e_j,u_i\rangle=\operatorname{Gram}(e,u)_{j,i},$$
donc $\operatorname{Gram}(u,e)={}^t\operatorname{Gram}(e,u)$. Comme le déterminant d'une matrice est égal à celui de sa transposée (cours),
$$\Omega_p(u)(e)=\det\big({}^t\operatorname{Gram}(e,u)\big)=\det\big(\operatorname{Gram}(e,u)\big)=\Omega_p(e)(u).\qquad\square$$

**Commentaire du correcteur.** « La symétrie du produit scalaire était un des arguments mais n'était en rien suffisant. Il fallait utiliser que le déterminant d'une matrice est égal à celui de sa transposée. »

### Question 6c

**Stratégie.** La difficulté, pointée par le jury, est conceptuelle : $\Omega_p$ est à valeurs dans l'espace vectoriel $\mathcal A_p(E,\mathbb R)$. On vérifie linéarité par slot et alternance *en évaluant en tout $u\in E^p$*, grâce à la symétrie 6b qui ramène tout à 6a.

**Rédaction.** Remarquons d'abord que $\mathcal A_p(E,\mathbb R)$ est un sous-espace vectoriel de l'espace des applications de $E^p$ dans $\mathbb R$ (les conditions de linéarité par slot et $f(u\cdot\sigma)=\epsilon(\sigma)f(u)$ sont stables par combinaison linéaire) ; sa structure vectorielle est celle des opérations point par point.

*Linéarité par slot.* Soient $i\in[\![1,p]\!]$, $e_1,\dots,e_{i-1},e_{i+1},\dots,e_p\in E$ fixés, $y,z\in E$, $\lambda\in\mathbb R$. Pour tout $u\in E^p$, en utilisant la question 6b puis le fait que $\Omega_p(u)\in\mathcal A_p(E,\mathbb R)$ (question 6a appliquée à $u$) est linéaire en son $i$-ième argument :
$$\Omega_p(e_1,\dots,\lambda y+z,\dots,e_p)(u)=\Omega_p(u)(e_1,\dots,\lambda y+z,\dots,e_p)=\lambda\,\Omega_p(u)(\dots,y,\dots)+\Omega_p(u)(\dots,z,\dots),$$
soit, en réutilisant 6b, $=\lambda\,\Omega_p(\dots,y,\dots)(u)+\Omega_p(\dots,z,\dots)(u)$. Ceci valant pour tout $u$, l'égalité a lieu dans $\mathcal A_p(E,\mathbb R)$ : $e\mapsto\Omega_p(e)$ est linéaire en chaque argument.

*Alternance.* Pour $\sigma\in\mathfrak S_p$, $e\in E^p$ et tout $u\in E^p$ :
$$\Omega_p(e\cdot\sigma)(u)\overset{6b}{=}\Omega_p(u)(e\cdot\sigma)\overset{6a}{=}\epsilon(\sigma)\,\Omega_p(u)(e)\overset{6b}{=}\epsilon(\sigma)\,\Omega_p(e)(u),$$
donc $\Omega_p(e\cdot\sigma)=\epsilon(\sigma)\Omega_p(e)$. Enfin $\Omega_p(e)\in\mathcal A_p(E,\mathbb R)$ pour tout $e$ (question 6a). Donc $\Omega_p\in\mathcal A_p\big(E,\mathcal A_p(E,\mathbb R)\big)$. $\square$

**Commentaire du correcteur.** « La difficulté reposait sur le fait que l'on regardait une application à valeurs dans l'espace des formes multilinéaires alternées » ; une fois le problème posé, tout découle de 6a et 6b — qu'il faut citer.

### Question 7a

**Stratégie.** Piège signalé par le jury : $M$ n'est **pas nécessairement inversible**, ce qui interdit les arguments de matrice de passage. On démontre le lemme classique : si $f$ est $p$-linéaire alternée et $e'_i=\sum_j M_{ij}e_j$, alors $f(e')=\det(M)f(e)$, en notant qu'une application alternée au sens de l'énoncé s'annule sur les familles à répétition.

**Rédaction.** *Lemme préliminaire.* Si $f\in\mathcal A_p(F,G)$ et si $u\in F^p$ comporte deux vecteurs égaux $u_i=u_j$ ($i\neq j$), alors $f(u)=0$. En effet, pour la transposition $\tau=(i\ j)$, on a $u\cdot\tau=u$ et $\epsilon(\tau)=-1$, donc $f(u)=f(u\cdot\tau)=-f(u)$, d'où $f(u)=0$.

Fixons $u\in E^p$ et posons $f=\Omega_p(\cdot)(u):e\mapsto\Omega_p(e)(u)$ ; d'après 6b et 6a, $f=\Omega_p(u)\in\mathcal A_p(E,\mathbb R)$. Par $p$-linéarité, en développant chaque $e'_i=\sum_{j}M_{ij}e_j$ :
$$f(e'_1,\dots,e'_p)=\sum_{(j_1,\dots,j_p)\in[\![1,p]\!]^p}\Big(\prod_{i=1}^p M_{i j_i}\Big)\,f(e_{j_1},\dots,e_{j_p}).$$
Si $(j_1,\dots,j_p)$ n'est pas injectif, le terme est nul par le lemme. Si $(j_1,\dots,j_p)$ est injectif (donc bijectif, application de $[\![1,p]\!]$ dans lui-même), il s'écrit $j_i=\sigma(i)$ pour un unique $\sigma\in\mathfrak S_p$, et $f(e_{\sigma(1)},\dots,e_{\sigma(p)})=f(e\cdot\sigma)=\epsilon(\sigma)f(e)$. Donc
$$f(e')=\Big(\sum_{\sigma\in\mathfrak S_p}\epsilon(\sigma)\prod_{i=1}^p M_{i\sigma(i)}\Big)f(e)=\det(M)\,f(e),$$
la dernière égalité étant la formule du déterminant développée par lignes (formule équivalente, car $\det M=\det{}^tM$). Ainsi, pour tout $u\in E^p$, $\Omega_p(e')(u)=\det(M)\,\Omega_p(e)(u)$, c'est-à-dire
$$\boxed{\Omega_p(e')=\det(M)\,\Omega_p(e).}\qquad\square$$

**Commentaire du correcteur.** « Question qui nécessitait de faire attention à l'énoncé pour éviter de se tromper » : $E$ est quelconque et $M$ pas nécessairement inversible, « ce qui rendait les arguments de matrice de passage délicats, et possiblement faux ». La voie validée est celle ci-dessus, par le caractère alterné.

### Question 7b

**Stratégie.** Sens facile : si $e$ est liée, multilinéarité + alternance annulent $\Omega_p(e)$. Sens réciproque : suivant le rapport, on introduit une base orthonormée $b$ de $\operatorname{Vect}(e)$ (de dimension $p$, attention $p\neq d$ en général), on relie $\Omega_p(e)$ à $\Omega_p(b)$ par 7a, et on calcule $\Omega_p(b)(b)\neq 0$.

**Rédaction.** *Si $e$ est liée*, l'un des vecteurs s'écrit $e_{i_0}=\sum_{j\neq i_0}\lambda_j e_j$. Pour tout $u\in E^p$, la forme $\Omega_p(u)\in\mathcal A_p(E,\mathbb R)$ (questions 6a–6b) donne, par linéarité en le $i_0$-ième argument puis par le lemme de 7a (deux arguments égaux) :
$$\Omega_p(e)(u)=\Omega_p(u)(e)=\sum_{j\neq i_0}\lambda_j\,\Omega_p(u)(e_1,\dots,\underset{i_0}{e_j},\dots,e_p)=0.$$
Donc $\Omega_p(e)=0$.

*Si $e$ est libre*, $\operatorname{Vect}(e)$ est de dimension $p$ ; le procédé de **Gram–Schmidt** fournit une base orthonormée $b=(b_1,\dots,b_p)$ de $\operatorname{Vect}(e)$. Écrivons $e_i=\sum_{j=1}^p M_{ij}b_j$ : $M$ est inversible (c'est la transposée de la matrice de passage entre deux bases de $\operatorname{Vect}(e)$), donc $\det M\neq 0$. La question 7a donne $\Omega_p(e)=\det(M)\,\Omega_p(b)$. Or $\operatorname{Gram}(b,b)=I_p$ ($b$ orthonormée), donc $\Omega_p(b)(b)=\det(I_p)=1\neq 0$, et $\Omega_p(b)\neq 0$. Ainsi $\Omega_p(e)=\det(M)\Omega_p(b)\neq 0$.

**Conclusion : $\Omega_p(e)\neq 0$ si et seulement si $e$ est libre.** $\square$

**Commentaire du correcteur.** Traitée « dans une bonne moitié des copies mais pas toujours parfaitement » ; il fallait « faire attention que $p$ n'était pas nécessairement égal à $n$ » : la base orthonormée se prend dans $\operatorname{Vect}(e)$, pas dans $E$.

### Question 7c

**Stratégie.** Cas liée : nul. Cas libre : deux applications de 7a (une par argument, via 6b) ramènent à $\Omega_p(b)(b)=1$ et font apparaître un carré.

**Rédaction.** Si $e$ est liée, $\Omega_p(e)=0$ (question 7b) et $\Omega_p(e)(e)=0\geq 0$. Si $e$ est libre, reprenons $b$ et $M$ comme en 7b. Alors, en utilisant successivement 7a, 6b, encore 7a, et $\Omega_p(b)(b)=1$ :
$$\Omega_p(e)(e)=\det(M)\,\Omega_p(b)(e)=\det(M)\,\Omega_p(e)(b)=\det(M)^2\,\Omega_p(b)(b)=\det(M)^2\geq 0.$$
Dans tous les cas, $\Omega_p(e)(e)\geq 0$. $\square$

**Commentaire du correcteur.** « Question régulièrement bien traitée. »

### Question 8a

**Stratégie.** Calcul immédiat de la matrice de Gram d'une famille orthonormée.

**Rédaction.** Si $b$ est orthonormée, $\operatorname{Gram}(b,b)_{i,j}=\langle b_i,b_j\rangle=\delta_{i,j}$, donc $\operatorname{Gram}(b,b)=I_p$ et
$$\operatorname{vol}_p(b)=\big(\det I_p\big)^{1/2}=1.\qquad\square$$

**Commentaire du correcteur.** « Question très facile qui n'était pas sans rappeler la question 4b. »

### Question 8b

**Stratégie.** Méthode du rapport : décomposer $e_1=\operatorname{pr}(e_1)+w$ avec $w\in\operatorname{Vect}(e_2^p)$, utiliser la linéarité en premier argument (des deux côtés, via 6b) et la nullité de $\Omega_p$ sur les familles liées (7b) pour remplacer $e_1$ par $\operatorname{pr}(e_1)$ ; la matrice de Gram devient alors diagonale par blocs.

**Rédaction.** Notons $F=\operatorname{Vect}(e_2,\dots,e_p)$, de sorte que $\operatorname{pr}$ est la projection orthogonale sur $F^\perp$. Décomposons $e_1=\operatorname{pr}(e_1)+w$ avec $w=e_1-\operatorname{pr}(e_1)\in F$ (décomposition $E=F^\perp\oplus F$). La famille $(w,e_2,\dots,e_p)$ est liée ($w\in F$), donc $\Omega_p(w,e_2,\dots,e_p)=0$ d'après la question 7b, et pour tout $v\in E^p$, $\Omega_p(v)(w,e_2,\dots,e_p)=\Omega_p(w,e_2,\dots,e_p)(v)=0$ par 6b.

Posons $f=(\operatorname{pr}(e_1),e_2,\dots,e_p)$. En développant par linéarité en le premier argument de chacune des deux familles (questions 6a et 6c, citées via 6b), les trois termes contenant $w$ s'annulent et il reste
$$\Omega_p(e)(e)=\Omega_p\big(\operatorname{pr}(e_1)+w,\,e_2^p\big)\big(\operatorname{pr}(e_1)+w,\,e_2^p\big)=\Omega_p(f)(f).$$
Calculons $\operatorname{Gram}(f,f)$ : comme $\operatorname{pr}(e_1)\in F^\perp$, on a $\langle \operatorname{pr}(e_1),e_j\rangle=0$ pour $j\geq 2$, donc
$$\operatorname{Gram}(f,f)=\begin{pmatrix}\|\operatorname{pr}(e_1)\|^2 & 0\\ 0 & \operatorname{Gram}(e_2^p,e_2^p)\end{pmatrix},$$
matrice diagonale par blocs, de déterminant $\|\operatorname{pr}(e_1)\|^2\,\det\big(\operatorname{Gram}(e_2^p,e_2^p)\big)$. Ainsi
$$\operatorname{vol}_p(e)^2=\|\operatorname{pr}(e_1)\|^2\,\operatorname{vol}_{p-1}(e_2^p)^2,$$
et, les deux membres étant positifs (question 7c), en prenant la racine carrée :
$$\boxed{\operatorname{vol}_p(e)=\|\operatorname{pr}(e_1)\|\,\operatorname{vol}_{p-1}(e_2^p).}\qquad\square$$

**Commentaire du correcteur.** « Question plus difficile et peu souvent bien rédigée. » La méthode validée est exactement celle-ci : décomposition soignée du projeté, linéarité en la première colonne, et nullité du produit mixte « si une colonne était combinaison linéaire des autres ».

### Question 8c

**Stratégie.** Récurrence sur $p$ via 8b et l'inégalité $\|\operatorname{pr}(e_1)\|\leq\|e_1\|$ (Pythagore). Le rapport exige de « préciser soigneusement les cas d'égalité » : on les suit facteur par facteur, en notant que tous les facteurs sont strictement positifs pour une famille libre.

**Rédaction.** Récurrence sur $p\geq 1$.

*Cas $p=1$* : $\operatorname{vol}_1(e)=\sqrt{\langle e_1,e_1\rangle}=\|e_1\|$, avec égalité, et la condition d'orthogonalité deux à deux est vide : le résultat est vrai.

*Hérédité* : soit $p\geq 2$, supposons le résultat au rang $p-1$, et soit $e=(e_1,\dots,e_p)$ libre. Avec les notations de 8b, le théorème de Pythagore dans $E=F^\perp\oplus F$ donne $\|e_1\|^2=\|\operatorname{pr}(e_1)\|^2+\|w\|^2$, donc $\|\operatorname{pr}(e_1)\|\leq\|e_1\|$. La sous-famille $e_2^p$ est libre, donc par hypothèse de récurrence $\operatorname{vol}_{p-1}(e_2^p)\leq\prod_{i=2}^p\|e_i\|$. Par la question 8b :
$$\operatorname{vol}_p(e)=\|\operatorname{pr}(e_1)\|\,\operatorname{vol}_{p-1}(e_2^p)\leq\prod_{i=1}^p\|e_i\|.$$

*Cas d'égalité.* Tous les facteurs sont strictement positifs : $\|e_i\|>0$ ($e$ libre), $\operatorname{vol}_{p-1}(e_2^p)>0$ ($e_2^p$ libre, questions 7b, 7c, 9a ou calcul $\det(M)^2>0$ de 7c) et $\|\operatorname{pr}(e_1)\|>0$ (sinon $e_1\in F$ et $e$ serait liée). L'égalité dans le produit équivaut donc à l'égalité dans *chacune* des deux majorations :
- $\|\operatorname{pr}(e_1)\|=\|e_1\|$, i.e. $w=0$ (Pythagore), i.e. $e_1\perp F=\operatorname{Vect}(e_2,\dots,e_p)$ ;
- $\operatorname{vol}_{p-1}(e_2^p)=\prod_{i=2}^p\|e_i\|$, i.e. (hypothèse de récurrence) $e_2,\dots,e_p$ deux à deux orthogonaux.

Ces deux conditions réunies équivalent à : $e_1,\dots,e_p$ deux à deux orthogonaux. (Réciproquement, si $e$ est orthogonale deux à deux, $\operatorname{Gram}(e,e)$ est diagonale de coefficients $\|e_i\|^2$ et $\operatorname{vol}_p(e)=\prod_i\|e_i\|$.) $\square$

**Commentaire du correcteur.** « Question qui pouvait se résoudre par une récurrence et nécessitait de préciser soigneusement les cas d'égalité » — d'où l'argument de stricte positivité des facteurs, sans lequel le passage « égalité du produit ⟹ égalité de chaque facteur » est faux.

### Question 9a

**Stratégie.** C'est le calcul de 7c rendu explicite : $\Omega_p(e)(e)=\det(P^e_b)^2$.

**Rédaction.** La relation $e_j=\sum_i(P^e_b)_{ij}b_i$ se réécrit $e_i=\sum_j M_{ij}b_j$ avec $M={}^t P^e_b$, et $\det M=\det P^e_b\neq 0$ ($P^e_b$ matrice de passage entre deux bases de $\operatorname{Vect}(e)$). Par le calcul de la question 7c (qui utilise 7a et 6b) et $\Omega_p(b)(b)=1$ (question 8a) :
$$\operatorname{vol}_p(e)^2=\Omega_p(e)(e)=\det(M)^2\,\Omega_p(b)(b)=\det(P^e_b)^2.$$
Comme $\operatorname{vol}_p(e)\geq 0$, on conclut $\boxed{\operatorname{vol}_p(e)=|\det(P^e_b)|.}$ $\square$

**Commentaire du correcteur.** « Question traitée dans un nombre significatif de copies, et souvent bien », « d'une manière analogue à la question 7c ».

### Question 9b

**Stratégie.** Méthode du rapport : éliminer le cas lié par 7b, puis introduire des bases orthonormées $b,b'$ de $\operatorname{Vect}(e)$ et $\operatorname{Vect}(e')$, se ramener à $|\Omega_p(b)(b')|=|\det\operatorname{Gram}(b,b')|$, et majorer ce dernier par $1$ grâce à la **partie I** : un changement de bases orthonormées (déterminant $\pm1$) ramène aux familles $u,u'$ de la question 4c.

**Rédaction.** *Cas dégénéré.* Si $e$ est liée, $\Omega_p(e)=0$ (question 7b) : les deux membres valent respectivement $0$ et $\operatorname{vol}_p(e)\operatorname{vol}_p(e')=0\cdot\operatorname{vol}_p(e')\geq 0$ — l'inégalité est vraie. Si $e'$ est liée, on conclut de même via $\Omega_p(e)(e')=\Omega_p(e')(e)$ (question 6b).

*Cas général : $e$ et $e'$ libres.* Posons $V=\operatorname{Vect}(e)$, $V'=\operatorname{Vect}(e')$, tous deux de dimension $p$, et choisissons (Gram–Schmidt) des bases orthonormées $b$ de $V$ et $b'$ de $V'$. Avec $M={}^tP^e_b$ et $M'={}^tP^{e'}_{b'}$, la question 7a (appliquée deux fois, en passant d'un argument à l'autre par 6b) donne :
$$\Omega_p(e)(e')=\det(M)\,\Omega_p(b)(e')=\det(M)\,\Omega_p(e')(b)=\det(M)\det(M')\,\Omega_p(b')(b)=\det(M)\det(M')\,\Omega_p(b)(b').$$
Soient maintenant $u,u'$ les familles construites dans la partie I pour les sous-espaces $V,V'$ : $u$ et $u'$ sont des bases orthonormées de $V$ et $V'$ (question 3a). Les matrices $Q,Q'$ exprimant $b$ en fonction de $u$ et $b'$ en fonction de $u'$ sont des matrices de passage entre bases orthonormées, donc orthogonales, de déterminant $\pm1$. Par le même calcul (7a, 6b) :
$$|\Omega_p(b)(b')|=|\det Q|\,|\det Q'|\,|\Omega_p(u)(u')|=|\det(\operatorname{Gram}(u,u'))|=\prod_{k=1}^p\cos\theta_k\leq 1,$$
en utilisant les questions 4b et 4a ($\cos\theta_k\in[0,1]$). Enfin, d'après la question 9a, $|\det M|=\operatorname{vol}_p(e)$ et $|\det M'|=\operatorname{vol}_p(e')$. En combinant :
$$\boxed{|\Omega_p(e)(e')|\leq\operatorname{vol}_p(e)\,\operatorname{vol}_p(e').}\qquad\square$$

**Commentaire du correcteur.** « Question peu traitée et dont la rédaction a de plus été fréquemment insuffisante. » Le rapport décrit exactement ce plan : cas non libre par 7b, puis bases orthonormales $b,b'$, « un argument similaire à 7a et la fin de la partie 1 » pour majorer $|\Omega_p(b)(b')|$.

---

# Partie III

$e=(e_1,\dots,e_d)$ base orthonormée de $E$, $1\leq p\leq d$, $\mathcal I_p$ l'ensemble des $p$-uplets strictement croissants de $[\![1,d]\!]$, et $\langle\omega,\omega'\rangle=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\omega'(e_\alpha)$.

### Question 10a

**Stratégie.** On évalue les deux membres en $u\in E^p$ quelconque : on développe chaque $u_j$ dans la base orthonormée $e$, l'alternance élimine les uplets à répétition, et le regroupement des uplets injectifs par leur réarrangement croissant fait apparaître exactement le développement de $\det(\operatorname{Gram}(e_\alpha,u))$. C'est la « justification combinatoire précise » exigée par le rapport.

**Rédaction.** Soit $\omega\in\mathcal A_p(E,\mathbb R)$ et $u=(u_1,\dots,u_p)\in E^p$. Dans la base orthonormée $e$, $u_j=\sum_{i=1}^d\langle e_i,u_j\rangle e_i$. Par $p$-linéarité de $\omega$ :
$$\omega(u)=\sum_{(i_1,\dots,i_p)\in[\![1,d]\!]^p}\Big(\prod_{j=1}^p\langle e_{i_j},u_j\rangle\Big)\,\omega(e_{i_1},\dots,e_{i_p}).$$
Si le uplet $(i_1,\dots,i_p)$ a une répétition, $\omega(e_{i_1},\dots,e_{i_p})=0$ (lemme de la question 7a, valable pour toute application alternée). Tout uplet *injectif* $(i_1,\dots,i_p)$ s'écrit de manière unique $i_j=\alpha_{\sigma(j)}$ où $\alpha=(\alpha_1<\dots<\alpha_p)\in\mathcal I_p$ est le réarrangement croissant et $\sigma\in\mathfrak S_p$ ; alors $(e_{i_1},\dots,e_{i_p})=e_\alpha\cdot\sigma$ et $\omega(e_{i_1},\dots,e_{i_p})=\epsilon(\sigma)\,\omega(e_\alpha)$. D'où
$$\omega(u)=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\sum_{\sigma\in\mathfrak S_p}\epsilon(\sigma)\prod_{j=1}^p\langle e_{\alpha_{\sigma(j)}},u_j\rangle.$$
Or $\operatorname{Gram}(e_\alpha,u)_{k,j}=\langle e_{\alpha_k},u_j\rangle$, et la formule du déterminant donne précisément
$$\Omega_p(e_\alpha)(u)=\det\big(\operatorname{Gram}(e_\alpha,u)\big)=\sum_{\sigma\in\mathfrak S_p}\epsilon(\sigma)\prod_{j=1}^p\langle e_{\alpha_{\sigma(j)}},u_j\rangle.$$
Donc $\omega(u)=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)(u)$ pour tout $u$, soit
$$\boxed{\omega=\sum_{\alpha\in\mathcal I_p}\omega(e_\alpha)\,\Omega_p(e_\alpha).}\qquad\square$$

**Commentaire du correcteur.** « Question peu traitée. Elle nécessitait, à partir de la formule définissant $\omega(u)$, une justification combinatoire précise utilisant le caractère alterné pour vérifier que l'ensemble d'indexation était bien $\mathcal I_p$. » Ne pas escamoter l'unicité de l'écriture $(α,σ)$ d'un uplet injectif.

### Question 10b

**Stratégie.** Bilinéarité et symétrie sont claires ; le caractère défini vient de 10a. Le « point le plus subtil » (jury) est l'orthonormalité : pour $\alpha\neq\beta$, une colonne de $\operatorname{Gram}(e_\alpha,e_\beta)$ est nulle. La dimension est $\binom{d}{p}$.

**Rédaction.** L'application $(\omega,\omega')\mapsto\langle\omega,\omega'\rangle$ est bilinéaire (chaque terme l'est) et symétrique. Positivité : $\langle\omega,\omega\rangle=\sum_\alpha\omega(e_\alpha)^2\geq 0$. Caractère défini : si $\langle\omega,\omega\rangle=0$, alors $\omega(e_\alpha)=0$ pour tout $\alpha\in\mathcal I_p$, et la question 10a donne $\omega=0$. C'est donc un **produit scalaire** sur $\mathcal A_p(E,\mathbb R)$.

Calculons $\Omega_p(e_\alpha)(e_\beta)=\det(\operatorname{Gram}(e_\alpha,e_\beta))$, de coefficients $\langle e_{\alpha_k},e_{\beta_j}\rangle=\delta_{\alpha_k,\beta_j}$ ($e$ orthonormée). Si $\alpha=\beta$, c'est $\det(I_p)=1$. Si $\alpha\neq\beta$, les ensembles $\{\alpha_1,\dots,\alpha_p\}$ et $\{\beta_1,\dots,\beta_p\}$ sont distincts et de même cardinal $p$, donc il existe $j$ avec $\beta_j\notin\{\alpha_1,\dots,\alpha_p\}$ : la $j$-ième colonne de $\operatorname{Gram}(e_\alpha,e_\beta)$ est nulle et le déterminant est nul. Ainsi $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha,\beta}$, d'où
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle=\sum_{\gamma\in\mathcal I_p}\Omega_p(e_\alpha)(e_\gamma)\,\Omega_p(e_\beta)(e_\gamma)=\delta_{\alpha,\beta}.$$
La famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal I_p}$ est orthonormée, donc libre, et génératrice de $\mathcal A_p(E,\mathbb R)$ par la question 10a : c'est une **base orthonormée** de $\mathcal A_p(E,\mathbb R)$, et
$$\dim\mathcal A_p(E,\mathbb R)=\operatorname{Card}(\mathcal I_p)=\binom{d}{p}$$
(nombre de parties à $p$ éléments de $[\![1,d]\!]$, chacune correspondant à un unique uplet strictement croissant). $\square$

**Commentaire du correcteur.** Question « souvent traitée sans difficulté majeure », mais « le point le plus subtil était sans doute de remarquer que si $\alpha\neq\beta$, l'une au moins des colonnes de la matrice $\operatorname{Gram}(e_\alpha,e_\beta)$ était nulle » ; et « le cardinal de $\mathcal I_p$ n'a pas toujours été calculé correctement » — c'est $\binom{d}{p}$, pas $\binom{d}{p}p!$.

### Question 10c

**Stratégie.** Pour $p=d-1$, $\alpha\in\mathcal I_{d-1}$ est déterminé par son unique indice manquant : on envoie linéairement la base orthonormée $(\Omega_{d-1}(e_\alpha))_\alpha$ sur la base orthonormée $(e_k)_k$, et une application linéaire transformant une base orthonormée en base orthonormée est une isométrie (cours).

**Rédaction.** Pour $\alpha=(i_1<\dots<i_{d-1})\in\mathcal I_{d-1}$, notons $c(\alpha)$ l'unique élément de $[\![1,d]\!]\setminus\{i_1,\dots,i_{d-1}\}$. L'application $c:\mathcal I_{d-1}\to[\![1,d]\!]$ est bijective (la réciproque associe à $k$ le réarrangement croissant de $[\![1,d]\!]\setminus\{k\}$). En particulier $\dim\mathcal A_{d-1}(E,\mathbb R)=\binom{d}{d-1}=d=\dim E$.

Définissons $\varphi:\mathcal A_{d-1}(E,\mathbb R)\to E$ comme l'unique application linéaire vérifiant $\varphi\big(\Omega_{d-1}(e_\alpha)\big)=e_{c(\alpha)}$ pour tout $\alpha\in\mathcal I_{d-1}$ (définition sur la base de la question 10b). Alors $\varphi$ envoie la base orthonormée $(\Omega_{d-1}(e_\alpha))_{\alpha}$ (question 10b) sur la base orthonormée $(e_k)_{1\leq k\leq d}$ de $E$ : d'après le cours, une application linéaire qui transforme une base orthonormée en une base orthonormée conserve le produit scalaire — c'est une **isométrie vectorielle** de $\mathcal A_{d-1}(E,\mathbb R)$ sur $E$. $\square$

**Commentaire du correcteur.** « Question très peu traitée. » Le rapport valide exactement cette construction : bijection par l'indice manquant, puis isométrie « soit par un calcul, soit par un résultat de cours ».

### Question 11

**Stratégie.** On applique la décomposition 10a à $\omega=\Omega_p(v)$, on évalue en $u$, et on symétrise chaque terme par 6b — en citant chaque question, comme le réclame le rapport.

**Rédaction.** Soient $u,v\in E^p$. D'après les questions 6a–6c, $\Omega_p(u)$ et $\Omega_p(v)$ appartiennent à $\mathcal A_p(E,\mathbb R)$. Appliquons la question 10a à $\omega=\Omega_p(v)$ et évaluons en $u$ :
$$\Omega_p(v)(u)=\sum_{\alpha\in\mathcal I_p}\Omega_p(v)(e_\alpha)\,\Omega_p(e_\alpha)(u).$$
D'après la question 6b, $\Omega_p(v)(u)=\Omega_p(u)(v)$ et $\Omega_p(e_\alpha)(u)=\Omega_p(u)(e_\alpha)$. Donc
$$\Omega_p(u)(v)=\sum_{\alpha\in\mathcal I_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha)=\langle\Omega_p(u),\Omega_p(v)\rangle,$$
par définition (1) du produit scalaire. $\square$

**Commentaire du correcteur.** Question « trop souvent mal rédigée, notamment sans donner de détails sur les calculs faits ni référence aux questions précédentes justifiant ces calculs » : ici, 10a et 6b doivent être nommées.

### Question 12

**Stratégie.** Méthode du rapport : les deux produits scalaires (associés à deux bases orthonormées $e$ et $f$) coïncident sur la famille génératrice $(\Omega_p(u))_{u\in E^p}$, car la question 11 les identifie tous deux à $\Omega_p(u)(v)=\det\operatorname{Gram}(u,v)$, quantité intrinsèque ; on conclut par bilinéarité.

**Rédaction.** Soient $e$ et $f$ deux bases orthonormées de $E$, et $\langle\cdot,\cdot\rangle_e$, $\langle\cdot,\cdot\rangle_f$ les formes définies par (1) relativement à $e$ et $f$. D'abord, $\Omega_p(u)(v)=\det(\operatorname{Gram}(u,v))$ ne dépend que des produits scalaires $\langle u_i,v_j\rangle$, donc uniquement du produit scalaire de $E$ — pas d'une base. La question 11, démontrée pour *toute* base orthonormée, donne alors, pour tous $u,v\in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e=\Omega_p(u)(v)=\langle\Omega_p(u),\Omega_p(v)\rangle_f. \tag{$\ast$}$$
Par la question 10a (appliquée avec la base $e$), tout $\omega\in\mathcal A_p(E,\mathbb R)$ est combinaison linéaire des $\Omega_p(e_\alpha)$, donc la famille $(\Omega_p(u))_{u\in E^p}$ engendre $\mathcal A_p(E,\mathbb R)$. Deux formes bilinéaires sur $\mathcal A_p(E,\mathbb R)$ qui coïncident sur tous les couples d'éléments d'une famille génératrice coïncident partout (développer $\omega=\sum_i\lambda_i\Omega_p(u^{(i)})$, $\omega'=\sum_j\mu_j\Omega_p(v^{(j)})$ par bilinéarité et appliquer $(\ast)$ terme à terme). Donc $\langle\cdot,\cdot\rangle_e=\langle\cdot,\cdot\rangle_f$ : le produit scalaire (1) **ne dépend que du produit scalaire de $E$**. $\square$

**Commentaire du correcteur.** « Question traitée majoritairement dans les meilleures copies. » Le rapport valide cette idée : « réécrire le produit scalaire $\langle\Omega_p(u),\Omega_p(v)\rangle$ en termes de $\Omega_p(u)(v)$ et justifier que ce dernier terme ne dépendait que du produit scalaire choisi sur $E$ ». Ne pas oublier l'argument de famille génératrice pour conclure.

---

# Partie IV

### Question 13a

**Stratégie.** Équivalence : double implication. (⇐) est une conséquence directe de 7a (les bases d'un même espace s'échangent par une matrice inversible). (⇒), « bien plus délicate » selon le jury, demande de *reconstruire* $\operatorname{Vect}(e)$ à partir de la forme $\Omega_p(e)$ : on montre que $\operatorname{Vect}(e)^\perp$ est l'ensemble des vecteurs annulant $\Omega_p(e)$ en première position.

**Rédaction.** $(\Leftarrow)$ Supposons $\operatorname{Vect}(e)=\operatorname{Vect}(e')=:V$. Alors $e$ et $e'$ sont deux bases de $V$ ($p$ vecteurs libres en dimension $p$) : il existe $M\in\mathcal M_p(\mathbb R)$ inversible avec $e'_i=\sum_j M_{ij}e_j$. La question 7a donne $\Omega_p(e')=\det(M)\,\Omega_p(e)$ : les deux formes sont colinéaires.

$(\Rightarrow)$ Montrons d'abord le lemme : *pour toute famille libre $e$, en posant $V=\operatorname{Vect}(e)$,*
$$V^\perp=\big\{x\in E\ \big|\ \forall(u_2,\dots,u_p)\in E^{p-1},\ \Omega_p(e)(x,u_2,\dots,u_p)=0\big\}=:N(e)$$
(pour $p=1$, lire $N(e)=\{x : \Omega_1(e)(x)=0\}$).
- Si $x\in V^\perp$ : la première colonne de $\operatorname{Gram}(e,(x,u_2,\dots,u_p))$ est $(\langle e_i,x\rangle)_i=0$, donc le déterminant est nul : $x\in N(e)$.
- Si $x\notin V^\perp$ : notons $\pi$ la projection orthogonale de $x$ sur $V$ ; alors $\pi\neq 0$. Complétons $\pi$ en une base $f=(\pi,f_2,\dots,f_p)$ de $V$ (théorème de la base incomplète dans $V$). Comme $x-\pi\in V^\perp$, le point précédent et la linéarité de $\Omega_p(e)$ en son premier argument (question 6a) donnent
$$\Omega_p(e)(x,f_2,\dots,f_p)=\Omega_p(e)(\pi,f_2,\dots,f_p)=\Omega_p(e)(f).$$
Or, $f$ étant une base de $V$, en écrivant $f_i=\sum_j M_{ij}e_j$ avec $M$ inversible : $\Omega_p(e)(f)=\Omega_p(f)(e)=\det(M)\,\Omega_p(e)(e)=\det(M)\operatorname{vol}_p(e)^2\neq 0$ (questions 6b, 7a, et 7b–7c : $e$ libre). Donc $x\notin N(e)$.

Supposons maintenant $\Omega_p(e')=\lambda\,\Omega_p(e)$ ; comme $e'$ est libre, $\Omega_p(e')\neq 0$ (question 7b), donc $\lambda\neq 0$ et les deux formes ont le même ensemble $N$ : $N(e)=N(e')$. Par le lemme, $\operatorname{Vect}(e)^\perp=\operatorname{Vect}(e')^\perp$, et en prenant l'orthogonal (en dimension finie, $(F^\perp)^\perp=F$) : $\operatorname{Vect}(e)=\operatorname{Vect}(e')$. $\square$

**Commentaire du correcteur.** « Question très peu traitée dans son intégralité, essentiellement dans les meilleures copies. L'une des implications était une conséquence facile de la question 7a. L'autre implication était bien plus délicate » et nécessitait d'avoir assimilé les résultats des différentes parties — ici le lemme de reconstruction de $V^\perp$, qui mobilise 6a, 6b, 7a, 7b, 7c.

### Question 13b

**Stratégie.** Plan du rapport : l'existence s'obtient en posant $\Psi(V,C)=\Omega_p(b)$ pour une base orthonormée $b\in C$ (Gram–Schmidt préserve l'orientation) ; l'unicité vient de $\operatorname{vol}_p(b)=1$ pour une telle base.

**Rédaction.** *Existence.* Partons d'une base quelconque $e^0\in C$ de $V$ ; le procédé de Gram–Schmidt produit une base orthonormée $b$ de $V$ telle que la matrice exprimant $b$ dans $e^0$ soit triangulaire à coefficients diagonaux strictement positifs, donc $\det_{e^0}(b)>0$ : $b\in C$. Posons $\Psi(V,C)=\Omega_p(b)\in\mathcal A_p(E,\mathbb R)$ (question 6a). Soit $e\in C$ quelconque : $e$ et $b$ sont deux bases de $V$, et $\det_b(e)=\det(P^e_b)>0$ puisque $e$ et $b$ sont dans la même classe $C$. Par le calcul des questions 7a et 9a (avec $M={}^tP^e_b$) :
$$\Omega_p(e)=\det(P^e_b)\,\Omega_p(b)=|\det(P^e_b)|\,\Omega_p(b)=\operatorname{vol}_p(e)\,\Psi(V,C),$$
en utilisant la question 9a ($\operatorname{vol}_p(e)=|\det P^e_b|$) et la positivité de $\det P^e_b$.

*Unicité.* Si $\Psi$ et $\Psi'$ conviennent toutes deux, prenons $e=b$ (base orthonormée de $C$) : $\operatorname{vol}_p(b)=1$ (question 8a), donc $\Psi(V,C)=\Omega_p(b)=\Psi'(V,C)$. $\square$

**Commentaire du correcteur.** « Question peu traitée. L'unicité était une conséquence du fait que, pour une base orthonormale $e$ du sous-espace $V$, on avait $\operatorname{vol}_p(e)=1$. Pour établir l'existence, il suffisait de remarquer que, pour une telle famille $e$ dans $C$, $\Omega_p(e)$ convenait. » Le point que beaucoup omettent : justifier que $C$ *contient* une base orthonormée (Gram–Schmidt et signe du déterminant).

### Question 14a

**Stratégie.** Norme $1$ : question 11 et $\det\operatorname{Gram}(b,b)=1$. Injectivité : 13a identifie les sous-espaces, puis un « argument de signe » (rapport) identifie les orientations.

**Rédaction.** *Norme.* Soit $(V,C)\in\widetilde{\operatorname{Gr}}(p,E)$ et $b\in C$ orthonormée (question 13b). D'après la question 11 puis 8a :
$$\|\Psi(V,C)\|^2=\langle\Omega_p(b),\Omega_p(b)\rangle=\Omega_p(b)(b)=\det(\operatorname{Gram}(b,b))=1.$$
Donc $\Psi$ est à valeurs dans la sphère unité de $\mathcal A_p(E,\mathbb R)$ (le produit scalaire ne dépendant pas de la base par la question 12).

*Injectivité.* Supposons $\Psi(V,C)=\Psi(V',C')$, i.e. $\Omega_p(b)=\Omega_p(b')$ pour des bases orthonormées $b\in C$, $b'\in C'$. Ces formes sont non nulles et colinéaires, donc $V=\operatorname{Vect}(b)=\operatorname{Vect}(b')=V'$ par la question 13a. Alors $b$ et $b'$ sont deux bases (orthonormées) de $V$ : avec $M={}^tP^{b'}_{b}$, la question 7a donne $\Omega_p(b')=\det(M)\,\Omega_p(b)$ ; comme $\Omega_p(b')=\Omega_p(b)\neq 0$ (question 7b), $\det(M)=\det_b(b')=1>0$, donc $b'$ est dans la même orientation que $b$ : $C'=C$. Donc $\Psi$ est injective. $\square$

**Commentaire du correcteur.** « Question très rarement traitée. La condition sur la norme découlait des calculs de $\det(\operatorname{Gram}(e,e))$ pour une famille orthonormale. L'injectivité était une conséquence de 13a et d'un argument de signe garantissant que les orientations coïncidaient. »

### Question 14b

**Stratégie.** En dimension finie, compact ⟺ fermé et borné ; borné par 14a. Pour la fermeture, on suit le critère séquentiel du rapport : extraire (extractions successives sur les $p$ vecteurs, la sphère unité de $E$ étant compacte) des bases orthonormées convergentes, et passer à la limite grâce à la continuité de $\Omega_p$ (application $p$-linéaire entre espaces de dimension finie).

**Rédaction.** L'espace $\mathcal A_p(E,\mathbb R)$ est de dimension finie $\binom dp$ (question 10b). D'après la question 14a, $\Psi(\widetilde{\operatorname{Gr}}(p,E))$ est inclus dans la sphère unité : il est **borné**. Montrons qu'il est **fermé** par la caractérisation séquentielle.

Soit $(\omega_n)$ une suite de $\Psi(\widetilde{\operatorname{Gr}}(p,E))$ convergeant vers $\omega\in\mathcal A_p(E,\mathbb R)$. Écrivons $\omega_n=\Psi(V_n,C_n)=\Omega_p(b^{(n)})$ où $b^{(n)}=(b^{(n)}_1,\dots,b^{(n)}_p)$ est une base orthonormée de $V_n$ dans $C_n$ (question 13b). Chaque suite $(b^{(n)}_i)_n$ est à valeurs dans la sphère unité de $E$, compacte (dimension finie). Par $p$ **extractions successives** (propriété de Bolzano–Weierstrass appliquée $p$ fois, en composant les extractrices), on obtient une extractrice $\varphi$ telle que $b^{(\varphi(n))}_i\xrightarrow[n\to\infty]{}b_i$ pour tout $i\in[\![1,p]\!]$. Par continuité du produit scalaire (bilinéaire en dimension finie),
$$\langle b_i,b_j\rangle=\lim_n\langle b^{(\varphi(n))}_i,b^{(\varphi(n))}_j\rangle=\delta_{i,j},$$
donc $b=(b_1,\dots,b_p)$ est une famille orthonormée : c'est une base orthonormée de $V:=\operatorname{Vect}(b)$, de dimension $p$.

L'application $\Omega_p:E^p\to\mathcal A_p(E,\mathbb R)$ est $p$-linéaire (question 6c) entre espaces de dimensions finies, donc **continue** (continuité des applications multilinéaires sur un produit d'espaces de dimension finie, résultat du programme). Ainsi
$$\omega=\lim_n\omega_{\varphi(n)}=\lim_n\Omega_p\big(b^{(\varphi(n))}\big)=\Omega_p(b).$$
En notant $C$ l'orientation de $V$ contenant $b$, on a $\operatorname{vol}_p(b)=1$ et donc $\omega=\Omega_p(b)=\Psi(V,C)\in\Psi(\widetilde{\operatorname{Gr}}(p,E))$ (question 13b, unicité).

L'image est fermée et bornée dans un espace de dimension finie : elle est **compacte**. $\square$

**Commentaire du correcteur.** « Question difficile très rarement traitée. » Les deux voies du rapport : critère séquentiel avec « extraction diagonale des vecteurs $e^{(n)}_i$ en utilisant la compacité de la sphère unité de $E$ », ou fermé + borné, « ce dernier point étant donné par la question précédente ». L'oubli classique : la continuité de $e\mapsto\Omega_p(e)$, qui doit être justifiée par la multilinéarité en dimension finie.

### Question 15

**Stratégie.** Équivalence par double implication. *Si $p=d$* (partie « la plus accessible » selon le jury) : l'image est une paire de points opposés non nuls, jamais connexe par arcs (TVI). *Si $p\leq d-1$* : on connecte (i) deux sous-espaces quelconques en faisant tourner simultanément les paires $(u_k,u'_k)$ de la partie I dans les plans deux à deux orthogonaux $W_k$ (question 3d, comme le suggère l'indication), puis (ii) les deux orientations d'un même sous-espace en faisant tourner un vecteur de base à travers une direction de $V^\perp$ — c'est ici que $p\leq d-1$ est indispensable. On exploite la symétrie $\Psi(V,-C)=-\Psi(V,C)$ de l'image.

**Rédaction.** Notons $\mathcal G=\Psi(\widetilde{\operatorname{Gr}}(p,E))$. Observons d'abord que si $C$ est une orientation de $V$ et $-C$ l'autre, alors pour $b=(b_1,\dots,b_p)\in C$ orthonormée, $\tilde b=(-b_1,b_2,\dots,b_p)$ est orthonormée avec $\det_b(\tilde b)=-1<0$, donc $\tilde b\in -C$, et par linéarité de $\Omega_p$ en son premier argument (question 6c) :
$$\Psi(V,-C)=\Omega_p(\tilde b)=-\Omega_p(b)=-\Psi(V,C). \tag{$\sharp$}$$
En particulier $\mathcal G$ est stable par $\omega\mapsto-\omega$, et l'opposé d'un chemin continu dans $\mathcal G$ est un chemin continu dans $\mathcal G$.

**Cas $p=d$ : $\mathcal G$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, muni de ses deux orientations $C_+$ et $C_-=-C_+$ : par injectivité de $\Psi$ (question 14a) et $(\sharp)$, $\mathcal G=\{\omega_0,-\omega_0\}$ avec $\omega_0=\Psi(E,C_+)$ de norme $1$, donc $\omega_0\neq-\omega_0$. Supposons qu'il existe un chemin continu $\gamma:[0,1]\to\mathcal G$ avec $\gamma(0)=\omega_0$, $\gamma(1)=-\omega_0$. La fonction $t\mapsto\langle\gamma(t),\omega_0\rangle$ est continue sur l'intervalle $[0,1]$, vaut $1$ en $0$ et $-1$ en $1$ : par le **théorème des valeurs intermédiaires**, elle s'annule en un point $t_0$ ; or elle ne prend que les valeurs $\pm\|\omega_0\|^2=\pm1$ — contradiction. Donc $\mathcal G$ n'est pas connexe par arcs.

**Cas $p\leq d-1$ : $\mathcal G$ est connexe par arcs.** Soient $(V,C)$ et $(V',C')$ deux éléments de $\widetilde{\operatorname{Gr}}(p,E)$.

*Étape (i) : on relie $\Psi(V,C_u)$ à $\Psi(V',C_{u'})$ pour certaines orientations.* Appliquons la partie I à $V$ et $V'$ : on obtient des bases orthonormées $u$ de $V$ et $u'$ de $V'$ (question 3a et son analogue pour $u'$), des angles $\theta_k\in[0,\pi/2]$ avec $\cos\theta_k=\langle u_k,u'_k\rangle$ (question 4a), et des plans $W_k=\operatorname{Vect}(u_k,u'_k)$ deux à deux orthogonaux (**question 3d**, suivant l'indication). Pour chaque $k$ : si $u'_k=u_k$, posons $u_k(t)=u_k$ pour tout $t$. Sinon, $\cos\theta_k<1$, le vecteur $u'_k-\cos\theta_k\,u_k$ est non nul, de norme $\sqrt{1-\cos^2\theta_k}=\sin\theta_k$ ; posons $w_k=\frac{u'_k-\cos\theta_k\,u_k}{\sin\theta_k}\in W_k$, unitaire et orthogonal à $u_k$, de sorte que $u'_k=\cos\theta_k\,u_k+\sin\theta_k\,w_k$, et
$$u_k(t)=\cos(t\theta_k)\,u_k+\sin(t\theta_k)\,w_k,\qquad t\in[0,1].$$
Alors $u_k(0)=u_k$, $u_k(1)=u'_k$, $\|u_k(t)\|=1$ (car $u_k\perp w_k$ unitaires) et $u_k(t)\in W_k$. Comme les $W_k$ sont deux à deux orthogonaux, la famille $u(t)=(u_1(t),\dots,u_p(t))$ est **orthonormée pour tout $t$** ; c'est une base orthonormée de $V(t)=\operatorname{Vect}(u(t))$, de dimension $p$. L'application $t\mapsto u(t)$ est continue de $[0,1]$ dans $E^p$, et $\Omega_p$ est continue (question 14b), donc
$$\gamma : t\mapsto\Omega_p\big(u(t)\big)$$
est un chemin continu ; pour chaque $t$, $\operatorname{vol}_p(u(t))=1$ donc $\gamma(t)=\Psi\big(V(t),C_{u(t)}\big)\in\mathcal G$, où $C_{u(t)}$ est l'orientation contenant $u(t)$. Ce chemin relie $\Psi(V,C_u)$ à $\Psi(V',C_{u'})$ **dans $\mathcal G$**.

*Étape (ii) : on relie $\Psi(V,C)$ à $\Psi(V,-C)$ pour tout $V$.* C'est ici qu'intervient $p\leq d-1$ : $\dim V^\perp=d-p\geq 1$, donc il existe $v\in V^\perp$ unitaire. Soit $b=(b_1,\dots,b_p)\in C$ orthonormée. Pour $t\in[0,1]$, posons $b_1(t)=\cos(\pi t)\,b_1+\sin(\pi t)\,v$ : c'est un vecteur unitaire ($b_1\perp v$) orthogonal à $b_2,\dots,b_p$ (qui sont dans $V\perp v$ et orthogonaux à $b_1$). La famille $(b_1(t),b_2,\dots,b_p)$ est donc orthonormée pour tout $t$, et le chemin continu $t\mapsto\Omega_p(b_1(t),b_2,\dots,b_p)$ reste dans $\mathcal G$ (même argument qu'en (i)), reliant $\Omega_p(b)=\Psi(V,C)$ à $\Omega_p(-b_1,b_2,\dots,b_p)=-\Omega_p(b)=\Psi(V,-C)$ par $(\sharp)$.

*Conclusion.* $V$ n'a que deux orientations, donc $C_u\in\{C,-C\}$. Si $C_u=C$, le chemin de l'étape (i) relie $\Psi(V,C)$ à $\Psi(V',C_{u'})$ ; si $C_u=-C$, le chemin opposé $-\gamma$, qui reste dans $\mathcal G$, relie $-\Psi(V,C_u)=\Psi(V,C)$ à $\Psi(V',-C_{u'})$ par $(\sharp)$. Dans les deux cas, $\Psi(V,C)$ est relié dans $\mathcal G$ à $\Psi(V',C'')$ pour une orientation $C''$ de $V'$ ; si $C''\neq C'$, on concatène le chemin de l'étape (ii) appliqué à $(V',C'')$. La concaténation de chemins continus étant continue, $\Psi(V,C)$ et $\Psi(V',C')$ sont reliés dans $\mathcal G$.

**Conclusion : $\Psi(\widetilde{\operatorname{Gr}}(p,E))$ est connexe par arcs si et seulement si $p\leq d-1$.** $\square$

*[Figure : pour $p=1$, $d=2$ : les deux orientations d'une droite tournent l'une vers l'autre sur le cercle unité ; pour $p=d$, l'image se réduit à deux points antipodaux de la sphère, non reliables.]*

**Commentaire du correcteur.** « Question très peu traitée et difficile. Le fait que $p=d$ implique la non-connexité par arcs était la partie la plus accessible de la preuve. » L'indication de l'énoncé renvoyait à la question 3d : c'est l'orthogonalité deux à deux des plans $W_k$ qui garantit que la rotation simultanée préserve l'orthonormalité, donc que le chemin reste dans l'image. Le rôle exact de l'hypothèse $p\leq d-1$ — l'existence d'une direction orthogonale permettant de retourner l'orientation — doit être mis en évidence.