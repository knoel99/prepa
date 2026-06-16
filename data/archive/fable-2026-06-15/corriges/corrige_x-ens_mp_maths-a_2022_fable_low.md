# Corrigé de référence — X-ENS, Mathématiques A (XLSR), filière MP, session 2022

**Thème et fil directeur.** Le sujet étudie la grassmannienne orientée $\widetilde{\mathrm{Gr}}(p,E)$ des sous-espaces orientés de dimension $p$ d'un espace euclidien $E$, via son plongement (de Plücker) dans la sphère unité de l'espace $\mathscr{A}_p(E,\mathbb{R})$ des formes $p$-linéaires alternées. La partie I établit des préliminaires de géométrie euclidienne (angles principaux entre deux sous-espaces, déterminants de Gram) ; la partie II construit les formes $\Omega_p(e) = \det(\mathrm{Gram}(e,\cdot))$ et le $p$-volume ; la partie III munit $\mathscr{A}_p(E,\mathbb{R})$ d'une structure euclidienne intrinsèque ; la partie IV en déduit que l'image de la grassmannienne orientée est compacte, et connexe par arcs si et seulement si $p \le d-1$. Aucune notion hors programme n'est nécessaire : tout repose sur l'algèbre multilinéaire, les espaces euclidiens et la topologie des espaces normés de dimension finie.

**Carte stratégique.** Le rapport indique : 2272 copies corrigées, moyenne 8,06/20 (écart-type 3,70) pour les candidats français, 6,59/20 pour les internationaux ; une centaine de copies au-dessus de 14/20, dont 12 notes 20/20. Les parties I et II ont été « largement traitées », ainsi que les premières questions de la III ; la partie IV « n'a que peu été touchée » car elle « nécessitait d'avoir bien assimilé les résultats et notations des premières parties ». Ordre de traitement conseillé : sécuriser intégralement I et II (questions 1a, 3a, 4b, 5, 7c, 8a sont des points quasi gratuits), traiter 10b et 11 en III, puis investir le temps restant dans 3b, 9b, 10a et la partie IV, questions très discriminantes. Le jury insiste : « l'utilisation des questions précédentes nécessite de les mentionner explicitement et précisément pour être valorisée » et « la stratégie de survoler le sujet en ne répondant qu'aux questions les plus simples ne peut aboutir à une note correcte ».

---

## Partie I

### Question 1a

**Stratégie.** Le point n'est pas l'existence de la borne supérieure mais le fait qu'elle est *atteinte* : compacité du produit des sphères unités (dimension finie) et continuité du produit scalaire, puis théorème des bornes atteintes.

**Rédaction.** Soit $K = \{(a,a') \in V \times V' : \|a\| = \|a'\| = 1\} = S_V \times S_{V'}$, où $S_V$ (resp. $S_{V'}$) est la sphère unité de $V$ (resp. $V'$). Comme $p \ge 1$, $S_V$ et $S_{V'}$ sont non vides. $S_V$ est fermée (image réciproque de $\{1\}$ par l'application continue $\|\cdot\|$ restreinte au fermé $V$) et bornée dans $E$ de dimension finie, donc compacte ; de même $S_{V'}$. Le produit $K$ de deux compacts est compact, non vide. L'application $(a,a') \mapsto \langle a,a'\rangle$ est bilinéaire sur $E \times E$ de dimension finie, donc continue. Par le théorème des bornes atteintes, elle atteint sa borne supérieure sur $K$ : il existe $(u_1, u_1') \in S_V \times S_{V'}$ tel que
$$\langle u_1, u_1'\rangle = \sup\{\langle a,a'\rangle \mid (a,a') \in V \times V',\ \|a\| = \|a'\| = 1\}. \qquad \square$$

**Commentaire du correcteur.** Question abordée dans toutes les copies ; « la majorité des copies ont invoqué la compacité des sphères unités et la continuité du produit scalaire à bon escient ». L'écueil sanctionné : justifier l'existence d'une borne supérieure « sans justifier qu'elle était atteinte ».

### Question 1b

**Stratégie.** Récurrence finie : à l'étape $k$, on applique 1a aux sous-espaces $V_k = V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$ et $V'_k = V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp$, en vérifiant qu'ils sont non nuls — c'est le point que le jury demandait de préciser.

**Rédaction.** On construit $(u_k, u'_k)$ par récurrence sur $k \in \llbracket 1,p\rrbracket$. Pour $k=1$, la question 1a fournit $(u_1,u'_1)$. Supposons construits $u_1,\dots,u_{k-1}$ orthonormés dans $V$ et $u'_1,\dots,u'_{k-1}$ orthonormés dans $V'$, avec $2 \le k \le p$. Posons
$$V_k = V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp, \qquad V'_k = V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp.$$
Dans l'espace euclidien $V$, $\mathrm{Vect}(u_1,\dots,u_{k-1})$ est de dimension $k-1$ et $V_k$ en est le supplémentaire orthogonal dans $V$, donc $\dim V_k = p - (k-1) \ge 1$ ; de même $\dim V'_k \ge 1$. L'ensemble des couples $(a,a')$ admissibles à l'étape $k$ — c'est-à-dire $a \in V$, $a' \in V'$ unitaires avec $\langle a, u_l\rangle = \langle a', u'_l\rangle = 0$ pour $l < k$ — est exactement $S_{V_k} \times S_{V'_k}$, compact non vide par l'argument de 1a. Le théorème des bornes atteintes appliqué au produit scalaire (continu) sur ce compact fournit $(u_k, u'_k)$ réalisant le supremum (ii). Par construction, $u_k \perp u_l$ et $u'_k \perp u'_l$ pour $l < k$, et $\|u_k\| = \|u'_k\| = 1$ : les familles $u$ et $u'$ ainsi obtenues sont orthonormées et satisfont (i) et (ii). $\square$

**Commentaire du correcteur.** Question majoritairement abordée, « à la rédaction parfois trop rapide ou bâclée » : il fallait expliciter les sous-espaces $V_k, V'_k$ sur lesquels on applique 1a, et justifier qu'ils sont non nuls.

### Question 2

**Stratégie.** Récurrence sur $k \le m = \dim(V\cap V')$ : à chaque étape, un vecteur unitaire de $V \cap V' \cap \{u_1,\dots,u_{k-1}\}^\perp$ est admissible et montre que le supremum vaut $1$ ; le cas d'égalité de Cauchy-Schwarz force alors $u_k = u'_k$. C'est exactement le schéma indiqué par le rapport.

**Rédaction.** Posons $m = \dim(V \cap V') \ge 1$. Montrons par récurrence forte sur $k \in \llbracket 1,m\rrbracket$ que $u_k = u'_k$ et $u_k \in V \cap V'$.

*Initialisation et hérédité simultanées.* Soit $k \le m$, et supposons $u_l = u'_l \in V \cap V'$ pour tout $l < k$ (hypothèse vide si $k=1$). L'espace $F_k = (V\cap V') \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$ vérifie, puisque $u_1,\dots,u_{k-1}$ appartiennent à $V \cap V'$ :
$$\dim F_k \ge \dim(V\cap V') - (k-1) = m - k + 1 \ge 1.$$
Soit $w \in F_k$ unitaire. Le couple $(w,w)$ est admissible dans le supremum (ii) de la question 1b (car $\langle w, u_l\rangle = \langle w, u'_l\rangle = 0$ pour $l<k$), donc $\langle u_k, u'_k\rangle \ge \langle w,w\rangle = 1$. Par l'inégalité de Cauchy-Schwarz, $\langle u_k, u'_k\rangle \le \|u_k\|\,\|u'_k\| = 1$. Donc $\langle u_k, u'_k\rangle = 1 = \|u_k\|\,\|u'_k\|$ : c'est le cas d'égalité de Cauchy-Schwarz, donc $u_k$ et $u'_k$ sont colinéaires, $u'_k = \lambda u_k$ avec $\lambda = \langle u_k,u'_k\rangle = 1$, soit $u_k = u'_k \in V \cap V'$. $\square$

**Commentaire du correcteur.** Première question filtre : « bon nombre de candidats n'ont soit pas fourni de réponse soit présenté une rédaction manquant de soin ». Les trois ingrédients valorisés : récurrence, justification que le maximum vaut $1$, cas d'égalité de Cauchy-Schwarz.

### Question 3a

**Stratégie.** Famille orthonormée donc libre, de cardinal égal à $\dim V$.

**Rédaction.** La famille $u = (u_1,\dots,u_p)$ est orthonormée par construction (question 1b), donc libre. Elle est constituée de $p$ vecteurs de $V$ avec $\dim V = p$ : c'est donc une base orthonormée de $V$. $\square$

**Commentaire du correcteur.** Question « beaucoup plus facile » ; il suffisait de relever que le cardinal coïncide avec la dimension.

### Question 3b

**Stratégie.** Pour $l > k$, la courbe $t \mapsto u_k(t) = \frac{u_k + t u_l}{\|u_k + t u_l\|}$ reste *admissible* dans le problème de maximisation définissant $u_k$ ; la fonction $t \mapsto \langle u_k(t), u'_k\rangle$ admet donc un maximum en $t=0$, point intérieur de $\mathbb{R}$ : sa dérivée s'y annule, et ce calcul donne exactement $\langle u_l, u'_k\rangle = 0$. Le jury souligne que c'est l'*usage* de la dérivée (annulation en un extremum intérieur) qui était attendu.

**Rédaction.** Soient $k \in \llbracket 1, p-1\rrbracket$ et $l \in \llbracket k+1, p\rrbracket$. Comme $u$ est orthonormée, $\|u_k + t u_l\|^2 = 1 + t^2 > 0$ pour tout $t \in \mathbb{R}$ : la fonction
$$u_k(t) = \frac{u_k + t u_l}{\sqrt{1+t^2}}$$
est définie sur $\mathbb{R}$, à valeurs dans $V$, de norme $1$. Pour $j < k$, $\langle u_k, u_j\rangle = \langle u_l, u_j\rangle = 0$, donc $\langle u_k(t), u_j\rangle = 0$ : le couple $(u_k(t), u'_k)$ est admissible dans le supremum (ii) définissant $\langle u_k, u'_k\rangle$ (avec $u'_k$ unitaire dans $V'$ orthogonal aux $u'_j$, $j<k$). Par conséquent, la fonction
$$\varphi : t \mapsto \langle u_k(t), u'_k\rangle = \frac{\langle u_k, u'_k\rangle + t\,\langle u_l, u'_k\rangle}{\sqrt{1+t^2}}$$
vérifie $\varphi(t) \le \varphi(0)$ pour tout $t \in \mathbb{R}$ : $\varphi$ atteint son maximum en $t=0$. Or $\varphi$ est dérivable sur $\mathbb{R}$ (quotient de fonctions dérivables à dénominateur non nul), et $0$ est intérieur à $\mathbb{R}$ : donc $\varphi'(0) = 0$. Le calcul donne
$$\varphi'(t) = \frac{\langle u_l, u'_k\rangle\sqrt{1+t^2} - \big(\langle u_k,u'_k\rangle + t\langle u_l,u'_k\rangle\big)\frac{t}{\sqrt{1+t^2}}}{1+t^2}, \quad \text{d'où} \quad \varphi'(0) = \langle u_l, u'_k\rangle.$$
Ainsi $\langle u'_k, u_l\rangle = 0$ pour tout $l \in \llbracket k+1,p\rrbracket$, c'est-à-dire
$$u'_k \in \mathrm{Vect}(u_{k+1},\dots,u_p)^\perp. \qquad \square$$

**Commentaire du correcteur.** « Question difficile traitée correctement dans peu de copies. » Le jury attendait l'argument d'annulation de la dérivée en un extremum intérieur, après vérification soigneuse que $u_k(t)$ est admissible — beaucoup ont « cherché à calculer une dérivée, sans avoir réfléchi à l'utilisation qui pourrait en être faite ».

### Question 3c

**Stratégie.** Pour $u_{k+1} \perp u_j$ ($j \le k$) : orthonormalité de $u$. Pour $u_{k+1} \perp u'_j$ ($j \le k$) : c'est exactement la conclusion de 3b appliquée avec $l = k+1 > j$.

**Rédaction.** Soit $k \in \llbracket 1, p-1\rrbracket$. D'une part, $u$ est orthonormée donc $\langle u_{k+1}, u_j\rangle = 0$ pour tout $j \le k$. D'autre part, pour $j \le k$, on a $k+1 \in \llbracket j+1, p\rrbracket$, donc la question 3b (appliquée au rang $j$) donne $\langle u'_j, u_{k+1}\rangle = 0$. Par bilinéarité du produit scalaire, $u_{k+1}$ est orthogonal à toute combinaison linéaire des $u_j$ et $u'_j$, $j \le k$ :
$$u_{k+1} \in \big(\mathrm{Vect}(u_1,\dots,u_k) + \mathrm{Vect}(u'_1,\dots,u'_k)\big)^\perp. \qquad \square$$

**Commentaire du correcteur.** « Souvent bien traitée à partir du résultat de la précédente. »

### Question 3d

**Stratégie.** Quatre orthogonalités à vérifier pour $k < l$ ; deux viennent de l'orthonormalité, une de 3b, et la dernière de 3b appliquée *aux rôles échangés* de $u$ et $u'$ — symétrie soulignée par le rapport, qu'il faut justifier.

**Rédaction.** Observons d'abord que la définition des familles $u, u'$ (question 1b) est symétrique en $(V,u)$ et $(V',u')$ : le supremum (ii) est invariant par l'échange $(a,a') \mapsto (a',a)$ joint à l'échange des contraintes. La démonstration de 3b s'applique donc à l'identique en échangeant les rôles, et donne aussi :
$$u_k \in \mathrm{Vect}(u'_{k+1},\dots,u'_p)^\perp \quad \text{pour tout } k \in \llbracket 1,p-1\rrbracket. \tag{3b'}$$
Soient $k < l$ dans $\llbracket 1,p\rrbracket$. Alors :
- $\langle u_k, u_l\rangle = 0$ et $\langle u'_k, u'_l\rangle = 0$ ($u$ et $u'$ orthonormées) ;
- $\langle u'_k, u_l\rangle = 0$ (question 3b, car $l > k$) ;
- $\langle u_k, u'_l\rangle = 0$ (relation (3b'), car $l > k$).

Ainsi tout vecteur de $W_k = \mathrm{Vect}(u_k, u'_k)$ est orthogonal à tout vecteur de $W_l = \mathrm{Vect}(u_l, u'_l)$ : les sous-espaces $W_1,\dots,W_p$ sont deux à deux orthogonaux. $\square$

**Commentaire du correcteur.** Question souvent traitée « mais parfois avec une rédaction insuffisante » : les quatre orthogonalités, et la justification de la symétrie des rôles, devaient apparaître.

### Question 4a

**Stratégie.** Il faut établir $\langle u_k, u'_k\rangle \in [0,1]$ (Cauchy-Schwarz pour la majoration, et positivité par un argument de symétrie $a' \mapsto -a'$ sur des vecteurs *de norme 1*, point signalé par le jury) ainsi que la décroissance de la suite des produits scalaires (les contraintes s'accumulent).

**Rédaction.** *Encadrement.* Par Cauchy-Schwarz, $\langle u_k, u'_k\rangle \le \|u_k\|\|u'_k\| = 1$. Par ailleurs, si $(a,a')$ est admissible dans le supremum (ii) au rang $k$, alors $(a, -a')$ l'est aussi : $-a'$ est encore unitaire dans $V'$, et les contraintes $\langle -a', u'_l\rangle = 0$ sont conservées. En prenant $(a,a') = (u_k, u'_k)$, on obtient $\langle u_k, u'_k\rangle \ge \langle u_k, -u'_k\rangle = -\langle u_k,u'_k\rangle$, d'où $\langle u_k, u'_k\rangle \ge 0$. Donc $\langle u_k, u'_k\rangle \in [0,1]$ pour tout $k$.

*Décroissance.* Pour $k \ge 2$, tout couple admissible au rang $k$ est admissible au rang $k-1$ (les contraintes du rang $k$ contiennent celles du rang $k-1$). Le supremum au rang $k$ est donc inférieur ou égal à celui du rang $k-1$ :
$$1 \ge \langle u_1, u'_1\rangle \ge \langle u_2, u'_2\rangle \ge \cdots \ge \langle u_p, u'_p\rangle \ge 0.$$
La fonction $\cos$ est une bijection strictement décroissante de $[0, \pi/2]$ sur $[0,1]$ : en posant $\theta_k = \arccos\langle u_k, u'_k\rangle \in [0,\pi/2]$, on obtient $\cos\theta_k = \langle u_k, u'_k\rangle$ et, par décroissance de $\arccos$, $0 \le \theta_1 \le \theta_2 \le \cdots \le \theta_p \le \pi/2$. $\square$

**Commentaire du correcteur.** Question souvent traitée. Il fallait « soigneusement justifier que les produits scalaires étaient positifs » ; erreur classique relevée : oublier que la propriété de maximalité ne porte que sur des couples de vecteurs *de norme 1* (on ne peut pas tester avec des vecteurs quelconques).

### Question 4b

**Stratégie.** L'orthogonalité deux à deux des $W_k$ (question 3d) rend la matrice $\mathrm{Gram}(u,u')$ diagonale.

**Rédaction.** Pour $k \ne l$, $u_k \in W_k$ et $u'_l \in W_l$ avec $W_k \perp W_l$ (question 3d), donc $\mathrm{Gram}(u,u')_{k,l} = \langle u_k, u'_l\rangle = 0$. Les coefficients diagonaux valent $\langle u_k, u'_k\rangle = \cos\theta_k$ (question 4a). La matrice $\mathrm{Gram}(u,u')$ est donc diagonale et
$$\det(\mathrm{Gram}(u,u')) = \prod_{k=1}^p \cos\theta_k. \qquad \square$$

**Commentaire du correcteur.** « Question facile souvent bien traitée. »

### Question 4c

**Stratégie.** Chaque facteur est dans $[0,1]$. En cas d'égalité, chaque $\cos\theta_k = 1$, et le cas d'égalité de Cauchy-Schwarz donne $u_k = u'_k$, d'où $V = V'$.

**Rédaction.** D'après 4a, $\cos\theta_k \in [0,1]$ pour tout $k$, donc $\det(\mathrm{Gram}(u,u')) = \prod_k \cos\theta_k \le 1$.

Si $\det(\mathrm{Gram}(u,u')) = 1$, chaque facteur étant dans $[0,1]$, on a $\cos\theta_k = 1$ pour tout $k$, soit $\langle u_k, u'_k\rangle = 1 = \|u_k\|\|u'_k\|$ : par le cas d'égalité de Cauchy-Schwarz, $u'_k = u_k$ pour tout $k$. D'après 3a (et sa version symétrique), $u$ est une base de $V$ et $u'$ une base de $V'$, donc
$$V = \mathrm{Vect}(u_1,\dots,u_p) = \mathrm{Vect}(u'_1,\dots,u'_p) = V'.$$
Ainsi $\det(\mathrm{Gram}(u,u')) \le 1$, avec égalité si et seulement si $V = V'$ (réciproque immédiate : si $V = V'$, la question 2 donne $u_k = u'_k$ pour tout $k$ et le déterminant vaut $1$). $\square$

**Commentaire du correcteur.** « Assez souvent bien traitée », sans difficulté pour qui se rappelait la condition d'égalité dans Cauchy-Schwarz.

---

## Partie II

### Question 5a

**Stratégie.** L'énoncé rappelle que $[x_1,\dots,x_p] = \det((x_1|\cdots|x_p))$ : on invoque les propriétés du déterminant comme forme $p$-linéaire alternée des colonnes (cours de MPSI), en vérifiant qu'elles correspondent bien à la *définition* d'alternée donnée par l'énoncé.

**Rédaction.** D'après le rappel de l'énoncé, $[x_1,\dots,x_p] = \det\big((x_1|\cdots|x_p)\big)$. Le cours établit que le déterminant est une forme $p$-linéaire des colonnes : pour chaque $i$, $y \mapsto [x_1,\dots,x_{i-1},y,x_{i+1},\dots,x_p]$ est linéaire. Le cours établit également que pour toute permutation $\sigma \in \mathfrak{S}_p$, le déterminant de la matrice dont les colonnes sont permutées vérifie
$$\det\big((x_{\sigma(1)}|\cdots|x_{\sigma(p)})\big) = \varepsilon(\sigma)\det\big((x_1|\cdots|x_p)\big),$$
c'est-à-dire $[x\cdot\sigma] = \varepsilon(\sigma)[x]$ avec les notations de l'énoncé. C'est exactement la définition donnée : $(x_1,\dots,x_p) \mapsto [x_1,\dots,x_p]$ appartient à $\mathscr{A}_p(\mathbb{R}^p, \mathbb{R})$. $\square$

**Commentaire du correcteur.** Traitée par quasiment toutes les copies « mais pas toujours soigneusement » : le jury sanctionnait l'usage d'une autre caractérisation d'« alternée » sans justification, et a relevé des « erreurs récurrentes » dans l'écriture de l'action d'une permutation sur les sommes.

### Question 5b

**Stratégie.** Composer la $p$-linéarité alternée de $[\cdot]$ (5a) avec la linéarité de $f$ — en faisant *apparaître* où la linéarité de $f$ sert, comme l'exige le rapport.

**Rédaction.** *Linéarité en chaque variable.* Soient $i \in \llbracket 1,p\rrbracket$, $u_1,\dots,u_p \in F$, $y, z \in F$ et $\lambda \in \mathbb{R}$. Par linéarité de $f$, $f(y + \lambda z) = f(y) + \lambda f(z)$, puis par linéarité de $[\cdot]$ en sa $i$-ème variable (question 5a) :
$$g(u_1,\dots,y+\lambda z,\dots,u_p) = [\dots, f(y)+\lambda f(z), \dots] = g(\dots,y,\dots) + \lambda\, g(\dots,z,\dots).$$
*Caractère alterné.* Pour $\sigma \in \mathfrak{S}_p$ :
$$g(u\cdot\sigma) = [f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})] = [(f(u_1),\dots,f(u_p))\cdot\sigma] = \varepsilon(\sigma)\,[f(u_1),\dots,f(u_p)] = \varepsilon(\sigma)\,g(u),$$
en appliquant 5a à la famille $(f(u_1),\dots,f(u_p))$ de $\mathbb{R}^p$. Donc $g \in \mathscr{A}_p(F,\mathbb{R})$. $\square$

**Commentaire du correcteur.** « Souvent bien traitée » ; le point de barème : situer précisément l'intervention de la linéarité de $f$.

### Question 6a

**Stratégie.** Reconnaître que la $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $f(u_j)$ pour l'application linéaire $f : x \mapsto (\langle e_i, x\rangle)_{1\le i\le p}$, puis appliquer 5b — en explicitant $f$ et $g$, comme le demande le rapport.

**Rédaction.** Soit $e = (e_1,\dots,e_p) \in E^p$ fixé. Définissons $f : E \to \mathbb{R}^p$ par $f(x) = (\langle e_1, x\rangle, \dots, \langle e_p, x\rangle)$ : $f$ est linéaire par linéarité du produit scalaire en sa seconde variable. Pour $u = (u_1,\dots,u_p) \in E^p$, la $j$-ème colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i, u_j\rangle)_{1\le i\le p} = f(u_j)$, donc
$$\Omega_p(e)(u) = \det(\mathrm{Gram}(e,u)) = [f(u_1),\dots,f(u_p)].$$
D'après la question 5b appliquée à $F = E$ et à cette application $f$, $\Omega_p(e) \in \mathscr{A}_p(E,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le jury acceptait un raisonnement direct ou l'usage de 5b, « à condition d'écrire précisément quelles applications $f$ et $g$ on utilisait ».

### Question 6b

**Stratégie.** $\mathrm{Gram}(u,e)$ est la transposée de $\mathrm{Gram}(e,u)$, et le déterminant est invariant par transposition — la seule symétrie du produit scalaire ne suffit pas, comme le rappelle le jury.

**Rédaction.** Par symétrie du produit scalaire, pour tous $i,j$ : $\mathrm{Gram}(u,e)_{i,j} = \langle u_i, e_j\rangle = \langle e_j, u_i\rangle = \mathrm{Gram}(e,u)_{j,i}$, donc $\mathrm{Gram}(u,e) = {}^t\mathrm{Gram}(e,u)$. Le déterminant d'une matrice étant égal à celui de sa transposée (cours), on conclut :
$$\Omega_p(u)(e) = \det(\mathrm{Gram}(u,e)) = \det\big({}^t\mathrm{Gram}(e,u)\big) = \det(\mathrm{Gram}(e,u)) = \Omega_p(e)(u). \qquad \square$$

**Commentaire du correcteur.** Souvent traitée. « La symétrie du produit scalaire était un des arguments mais n'était en rien suffisant » : il fallait $\det(A) = \det({}^tA)$.

### Question 6c

**Stratégie.** $\Omega_p$ est une application de $E^p$ dans l'espace vectoriel $G = \mathscr{A}_p(E,\mathbb{R})$ : la difficulté (soulignée par le jury) est de poser clairement le problème, puis tout découle de 6a et 6b en travaillant *point par point*.

**Rédaction.** L'ensemble $\mathscr{A}_p(E,\mathbb{R})$ est un sous-espace vectoriel de l'espace des applications de $E^p$ dans $\mathbb{R}$ (stable par combinaison linéaire, vérification immédiate sur les définitions). D'après 6a, $\Omega_p$ est bien à valeurs dans $G = \mathscr{A}_p(E,\mathbb{R})$. Montrons que $\Omega_p \in \mathscr{A}_p(E, G)$.

*Linéarité en chaque variable.* Soient $i \in \llbracket 1,p\rrbracket$, $e \in E^p$, $y,z \in E$, $\lambda \in \mathbb{R}$. Pour tout $u \in E^p$, d'après 6b puis le caractère $p$-linéaire de $\Omega_p(u)$ (question 6a appliquée à $u$) :
$$\Omega_p(e_1,\dots,y+\lambda z,\dots,e_p)(u) = \Omega_p(u)(e_1,\dots,y+\lambda z,\dots,e_p) = \Omega_p(u)(\dots,y,\dots) + \lambda\,\Omega_p(u)(\dots,z,\dots),$$
ce qui, en réutilisant 6b, vaut $\big[\Omega_p(\dots,y,\dots) + \lambda\,\Omega_p(\dots,z,\dots)\big](u)$. Cette égalité valant pour tout $u$, les deux éléments de $G$ sont égaux : $\Omega_p$ est linéaire en sa $i$-ème variable.

*Caractère alterné.* Pour $\sigma \in \mathfrak{S}_p$ et tout $u \in E^p$, par 6b et le caractère alterné de $\Omega_p(u)$ (6a) :
$$\Omega_p(e\cdot\sigma)(u) = \Omega_p(u)(e\cdot\sigma) = \varepsilon(\sigma)\,\Omega_p(u)(e) = \varepsilon(\sigma)\,\Omega_p(e)(u),$$
d'où $\Omega_p(e\cdot\sigma) = \varepsilon(\sigma)\,\Omega_p(e)$ dans $G$. Donc $\Omega_p \in \mathscr{A}_p(E, \mathscr{A}_p(E,\mathbb{R}))$. $\square$

**Commentaire du correcteur.** La difficulté « reposait sur le fait que l'on regardait une application à valeurs dans l'espace des formes multilinéaires alternées » ; une fois le problème posé, 6a et 6b concluent.

### Question 7a

**Stratégie.** Attention au piège relevé par le jury : $M$ n'est pas supposée inversible, et $E$ est abstrait — pas d'argument de matrice de passage. On développe $\Omega_p(e')$ par multilinéarité (6c), on annule les termes à indices répétés grâce au caractère alterné, et on regroupe les termes restants selon les permutations : il sort exactement $\det(M)$.

**Rédaction.** Établissons d'abord un lemme : *si $f \in \mathscr{A}_p(F, G)$ et si $x_1 = x_2$ par exemple (deux arguments égaux), alors $f(x) = 0$.* En effet, pour la transposition $\tau = (1\ 2)$, $x\cdot\tau = x$ et la définition donne $f(x) = f(x\cdot\tau) = \varepsilon(\tau)f(x) = -f(x)$, d'où $f(x) = 0$. Le même argument vaut pour toute paire d'indices.

D'après 6c, $\Omega_p \in \mathscr{A}_p(E, G)$ avec $G = \mathscr{A}_p(E,\mathbb{R})$. En développant par $p$-linéarité, avec $e'_i = \sum_{j=1}^p M_{ij}e_j$ :
$$\Omega_p(e') = \sum_{j_1=1}^p \cdots \sum_{j_p=1}^p \Big(\prod_{i=1}^p M_{i,j_i}\Big)\,\Omega_p(e_{j_1},\dots,e_{j_p}).$$
Si l'application $i \mapsto j_i$ n'est pas injective, deux arguments sont égaux et le terme est nul par le lemme. Les termes restants correspondent aux bijections de $\llbracket 1,p\rrbracket$, c'est-à-dire aux $\sigma \in \mathfrak{S}_p$ avec $j_i = \sigma(i)$. Or $(e_{\sigma(1)},\dots,e_{\sigma(p)}) = e\cdot\sigma$, donc $\Omega_p(e\cdot\sigma) = \varepsilon(\sigma)\Omega_p(e)$ et :
$$\Omega_p(e') = \sum_{\sigma \in \mathfrak{S}_p} \Big(\prod_{i=1}^p M_{i,\sigma(i)}\Big)\varepsilon(\sigma)\,\Omega_p(e) = \det({}^tM)\,\Omega_p(e) = \det(M)\,\Omega_p(e),$$
où l'on a reconnu la formule du déterminant (et utilisé $\det({}^tM) = \det(M)$). $\square$

**Commentaire du correcteur.** Question piège : « la matrice pas nécessairement inversible, ce qui rendait les arguments de matrice de passage délicats, et possiblement faux ». La voie sûre est le développement multilinéaire ci-dessus.

### Question 7b

**Stratégie.** Double implication. Si $e$ est liée, le caractère alterné annule $\Omega_p(e)$. Si $e$ est libre, on introduit une base orthonormée $b$ de $\mathrm{Vect}(e)$ (qui n'est pas $E$ en général : $p \le d$, point signalé par le jury), on relie $\Omega_p(e)$ à $\Omega_p(b)$ par 7a, et $\Omega_p(b)(b) = \det(I_p) = 1 \ne 0$.

**Rédaction.** *Sens direct (contraposée).* Supposons $e$ liée : il existe $i$ et des scalaires $(\lambda_j)_{j\ne i}$ tels que $e_i = \sum_{j\ne i}\lambda_j e_j$. Soit $M \in \mathcal{M}_p(\mathbb{R})$ la matrice définie par : lignes $k \ne i$ égales à celles de $I_p$, et ligne $i$ donnée par $M_{ij} = \lambda_j$ pour $j \ne i$, $M_{ii} = 0$. Alors $e'_k = \sum_j M_{kj}e_j = e_k$ pour tout $k$, c'est-à-dire $e' = e$, et $\det(M) = 0$ (développement par rapport à la ligne $i$ : c'est le déterminant d'une matrice dont la colonne $i$ est nulle après opérations élémentaires ; plus directement, la famille des lignes de $M$ est de rang $\le p-1$ puisque la ligne $i$ est combinaison des lignes des $e_j$… on peut aussi conclure sans matrice : par $p$-linéarité de $\Omega_p$ en la $i$-ème variable et le lemme de 7a,
$$\Omega_p(e) = \Omega_p\big(e_1,\dots,\textstyle\sum_{j\ne i}\lambda_j e_j,\dots,e_p\big) = \sum_{j \ne i}\lambda_j\,\Omega_p(e_1,\dots,e_j,\dots,e_p) = 0,$$
chaque terme ayant deux arguments égaux). Donc $e$ liée $\Rightarrow \Omega_p(e) = 0$.

*Sens réciproque.* Supposons $e$ libre. Le sous-espace $W = \mathrm{Vect}(e)$ est de dimension $p$ ; par le procédé de Gram-Schmidt, il admet une base orthonormée $b = (b_1,\dots,b_p)$. Écrivons $e_i = \sum_{j=1}^p M_{ij}b_j$ ; la matrice $M$ est inversible ($e$ et $b$ sont deux bases de $W$, $M$ est la transposée de la matrice de passage). Par la question 7a, $\Omega_p(e) = \det(M)\,\Omega_p(b)$. Or $\mathrm{Gram}(b,b) = I_p$ ($b$ orthonormée), donc $\Omega_p(b)(b) = \det(I_p) = 1$, et $\Omega_p(b) \ne 0$. Comme $\det(M) \ne 0$, on conclut $\Omega_p(e) \ne 0$.

Ainsi : $\Omega_p(e) \ne 0 \iff e$ libre. $\square$

**Commentaire du correcteur.** Traitée dans une bonne moitié des copies « mais pas toujours parfaitement » : ne pas confondre $p$ et $\dim E$ — la base orthonormée doit être prise dans $\mathrm{Vect}(e)$, pas dans $E$.

### Question 7c

**Stratégie.** Cas liée : nul. Cas libre : ramener à $b$ orthonormée par 7a appliqué *aux deux arguments* (via 6b) ; il sort un carré.

**Rédaction.** Si $e$ est liée, $\Omega_p(e) = 0$ (question 7b) et $\Omega_p(e)(e) = 0 \ge 0$. Si $e$ est libre, reprenons $b$ et $M$ inversible comme en 7b : $e_i = \sum_j M_{ij}b_j$. Par 7a, $\Omega_p(e) = \det(M)\Omega_p(b)$ ; en évaluant en $e$, puis en utilisant 6b et de nouveau 7a :
$$\Omega_p(e)(e) = \det(M)\,\Omega_p(b)(e) = \det(M)\,\Omega_p(e)(b) = \det(M)^2\,\Omega_p(b)(b) = \det(M)^2 > 0.$$
Dans tous les cas, $\Omega_p(e)(e) \ge 0$. $\square$

**Commentaire du correcteur.** « Question régulièrement bien traitée. »

### Question 8a

**Stratégie.** Calcul immédiat : matrice de Gram identité.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b) = I_p$, donc
$$\mathrm{vol}_p(b) = \det(I_p)^{1/2} = 1. \qquad \square$$

**Commentaire du correcteur.** « Question très facile », analogue à 4b.

### Question 8b

**Stratégie.** Décomposer $e_1 = \mathrm{pr}(e_1) + w$ avec $w \in \mathrm{Vect}(e_2,\dots,e_p)$ (projection orthogonale), développer $\Omega_p(e)(e)$ par bilinéarité en les premiers arguments : les termes contenant $w$ s'annulent (familles liées, question 7b). Reste une matrice de Gram diagonale par blocs.

**Rédaction.** Notons $F = \mathrm{Vect}(e_2,\dots,e_p)$, $\pi = \mathrm{pr}$ la projection orthogonale sur $F^\perp$, $q = \pi(e_1)$ et $w = e_1 - q \in F$ (décomposition $E = F^\perp \oplus F$ ; $q \perp F$). Posons $\tilde e = (q, e_2,\dots,e_p)$.

La famille $(w, e_2,\dots,e_p)$ est liée puisque $w \in F$ ; d'après la question 7b, $\Omega_p(w,e_2,\dots,e_p) = 0$, et de même, en évaluant n'importe quelle forme : pour tout $v \in E^p$, $\Omega_p(v)(w,e_2,\dots,e_p) = 0$ (via 6b). Par linéarité de $\Omega_p$ en sa première variable (question 6c) puis de $\Omega_p(\cdot)$ en son premier argument (6a), en écrivant $e_1 = q + w$ dans les deux occurrences :
$$\Omega_p(e)(e) = \Omega_p(\tilde e)(\tilde e) + \underbrace{\Omega_p(\tilde e)(w,e_2^p)}_{=0} + \underbrace{\Omega_p(w,e_2^p)(\tilde e)}_{=0} + \underbrace{\Omega_p(w,e_2^p)(w,e_2^p)}_{=0} = \Omega_p(\tilde e)(\tilde e).$$
Or $q \perp e_j$ pour $j \ge 2$, donc la matrice $\mathrm{Gram}(\tilde e, \tilde e)$ est diagonale par blocs :
$$\mathrm{Gram}(\tilde e,\tilde e) = \begin{pmatrix} \|q\|^2 & 0 \\ 0 & \mathrm{Gram}(e_2^p, e_2^p)\end{pmatrix}, \quad\text{d'où}\quad \Omega_p(\tilde e)(\tilde e) = \|q\|^2\,\det(\mathrm{Gram}(e_2^p,e_2^p)).$$
En prenant les racines carrées (quantités positives par 7c) :
$$\mathrm{vol}_p(e) = \|\mathrm{pr}(e_1)\|\;\mathrm{vol}_{p-1}(e_2^p). \qquad \square$$

**Commentaire du correcteur.** « Question plus difficile et peu souvent bien rédigée » : la décomposition $e_1 = \mathrm{pr}(e_1) + w$, la linéarité en la première colonne et l'annulation pour familles liées sont les trois points de barème.

### Question 8c

**Stratégie.** Récurrence sur $p$ via 8b : $\|\mathrm{pr}(e_1)\| \le \|e_1\|$ (Pythagore), avec égalité si et seulement si $e_1 \perp \mathrm{Vect}(e_2,\dots,e_p)$. C'est l'inégalité d'Hadamard ; le jury exigeait le soin sur les cas d'égalité.

**Rédaction.** Récurrence sur $p \ge 1$. Pour $p=1$ : $\mathrm{vol}_1(e_1) = \|e_1\|$, inégalité et égalité triviales (une famille à un vecteur est orthogonale par convention).

Soit $p \ge 2$ ; supposons le résultat au rang $p-1$. Soit $e$ libre ; alors $e_2^p = (e_2,\dots,e_p)$ est libre. Avec les notations de 8b, $e_1 = q + w$ avec $q \perp w$, donc par le théorème de Pythagore $\|e_1\|^2 = \|q\|^2 + \|w\|^2 \ge \|q\|^2$, soit $\|\mathrm{pr}(e_1)\| \le \|e_1\|$, avec égalité si et seulement si $w = 0$, c'est-à-dire $e_1 \perp \mathrm{Vect}(e_2,\dots,e_p)$. Par 8b et l'hypothèse de récurrence :
$$\mathrm{vol}_p(e) = \|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p) \le \|e_1\| \prod_{i=2}^p \|e_i\| = \prod_{i=1}^p \|e_i\|.$$
*Cas d'égalité.* Les $\|e_i\|$ sont non nuls ($e$ libre) et $\mathrm{vol}_{p-1}(e_2^p) > 0$ (questions 7b et 7c, famille libre). Il y a donc égalité si et seulement si $\|\mathrm{pr}(e_1)\| = \|e_1\|$ **et** $\mathrm{vol}_{p-1}(e_2^p) = \prod_{i\ge 2}\|e_i\|$, c'est-à-dire (hypothèse de récurrence) : $e_1 \perp \mathrm{Vect}(e_2,\dots,e_p)$ et $e_2,\dots,e_p$ deux à deux orthogonaux — soit exactement : $e$ est une famille de vecteurs deux à deux orthogonaux. $\square$

**Commentaire du correcteur.** Récurrence attendue ; le rapport insiste sur la nécessité de « préciser soigneusement les cas d'égalité » (les deux conditions doivent être réunies, et les facteurs strictement positifs pour pouvoir raisonner facteur par facteur).

### Question 9a

**Stratégie.** Même mécanique qu'en 7c : double application de 7a via 6b, avec $M = {}^tP^e_b$.

**Rédaction.** Posons $P = P^e_b$, de sorte que $e_j = \sum_i P_{ij}b_i$, soit $e_i = \sum_j ({}^tP)_{ij}b_j$ : la question 7a s'applique avec $M = {}^tP$ et donne $\Omega_p(e) = \det({}^tP)\,\Omega_p(b) = \det(P)\,\Omega_p(b)$. Alors, comme en 7c (en utilisant 6b entre les deux applications de 7a) :
$$\mathrm{vol}_p(e)^2 = \Omega_p(e)(e) = \det(P)\,\Omega_p(b)(e) = \det(P)\,\Omega_p(e)(b) = \det(P)^2\,\Omega_p(b)(b) = \det(P)^2,$$
car $\Omega_p(b)(b) = 1$ ($b$ orthonormée). Donc $\mathrm{vol}_p(e) = |\det(P^e_b)|$. $\square$

**Commentaire du correcteur.** Traitée « dans un nombre significatif de copies, et souvent bien », de manière analogue à 7c.

### Question 9b

**Stratégie.** Cas dégénéré d'abord ($e$ ou $e'$ liée : tout est nul par 7b). Cas libre : bases orthonormées $b, b'$ de $\mathrm{Vect}(e)$ et $\mathrm{Vect}(e')$, réduction par 7a et 9a, puis majoration $|\Omega_p(b)(b')| \le 1$ par la partie I (questions 4b–4c via les familles extrémales $u, u'$).

**Rédaction.** *Cas dégénéré.* Si $e$ est liée, $\Omega_p(e) = 0$ (question 7b) et $\mathrm{vol}_p(e) = 0$ : les deux membres sont nuls. De même si $e'$ est liée, car $\Omega_p(e)(e') = \Omega_p(e')(e)$ (question 6b).

*Cas général.* Supposons $e$ et $e'$ libres, et posons $V = \mathrm{Vect}(e)$, $V' = \mathrm{Vect}(e')$, de dimension $p$. Soient $b, b'$ des bases orthonormées de $V, V'$ (Gram-Schmidt). Comme en 9a, $\Omega_p(e) = \det(P)\,\Omega_p(b)$ et $\Omega_p(e') = \det(P')\,\Omega_p(b')$ avec $|\det P| = \mathrm{vol}_p(e)$, $|\det P'| = \mathrm{vol}_p(e')$ (question 9a). En évaluant et en utilisant 6b :
$$|\Omega_p(e)(e')| = |\det P|\,|\det P'|\,|\Omega_p(b)(b')| = \mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\,|\det(\mathrm{Gram}(b,b'))|.$$
Il reste à montrer $|\det(\mathrm{Gram}(b,b'))| \le 1$. Soient $u, u'$ les familles de la partie I associées à $V, V'$. D'après 3a, $u$ est une base orthonormée de $V$, donc la matrice $Q$ exprimant $b$ en fonction de $u$ est orthogonale et $|\det Q| = 1$ ; de même $|\det Q'| = 1$ pour $b'$ en fonction de $u'$. Par 7a (appliqué deux fois, via 6b) :
$$|\Omega_p(b)(b')| = |\det Q|\,|\det Q'|\,|\Omega_p(u)(u')| = |\det(\mathrm{Gram}(u,u'))| = \prod_{k=1}^p \cos\theta_k \le 1,$$
d'après les questions 4b et 4a. D'où $|\Omega_p(e)(e')| \le \mathrm{vol}_p(e)\,\mathrm{vol}_p(e')$. $\square$

**Commentaire du correcteur.** Question « peu traitée » à la « rédaction fréquemment insuffisante ». Le schéma valorisé est exactement celui-ci : cas non libre par 7b, puis bases orthonormées, argument type 7a, et la fin de la partie I pour majorer $|\Omega_p(b)(b')|$.

---

## Partie III

### Question 10a

**Stratégie.** Les deux membres sont des formes $p$-linéaires : il suffit de les comparer sur toutes les familles $(e_{j_1},\dots,e_{j_p})$ de vecteurs de la base $e$. Le caractère alterné élimine les indices répétés et ramène, à un signe $\varepsilon(\sigma)$ près, aux familles strictement croissantes, c'est-à-dire à l'ensemble d'indexation $\mathcal{I}_p$ — la « justification combinatoire précise » exigée par le rapport. Le calcul clé est $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$.

**Rédaction.** Posons $\omega' = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\Omega_p(e_\alpha)$. C'est un élément de $\mathscr{A}_p(E,\mathbb{R})$ (combinaison linéaire, espace vectoriel).

*Lemme : $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$ pour $\alpha,\beta\in\mathcal{I}_p$.* La matrice $\mathrm{Gram}(e_\alpha,e_\beta)$ a pour coefficients $\langle e_{i_k}, e_{j_l}\rangle = \delta_{i_k j_l}$ ($e$ orthonormée). Si $\alpha = \beta$, c'est $I_p$, de déterminant $1$. Si $\alpha \ne \beta$, il existe $i_k \in \alpha$ avec $i_k \notin \beta$ (les deux $p$-uplets strictement croissants sont distincts donc d'ensembles distincts, de même cardinal $p$) : la $k$-ème ligne de $\mathrm{Gram}(e_\alpha,e_\beta)$ est nulle, et le déterminant est nul.

*Comparaison.* Soit $(j_1,\dots,j_p) \in \llbracket 1,d\rrbracket^p$ quelconque et $v = (e_{j_1},\dots,e_{j_p})$.
- Si deux indices sont égaux, $\omega(v) = 0 = \omega'(v)$ (lemme de 7a : une forme alternée s'annule sur une famille à deux arguments égaux).
- Sinon, il existe une unique permutation $\sigma \in \mathfrak{S}_p$ telle que $(j_{\sigma(1)},\dots,j_{\sigma(p)}) = \beta \in \mathcal{I}_p$ (réordonnement croissant) ; alors $v\cdot\sigma = e_\beta$ et, par le caractère alterné des deux formes, $\omega(v) = \varepsilon(\sigma)\omega(e_\beta)$ et $\omega'(v) = \varepsilon(\sigma)\omega'(e_\beta)$. Or, par le lemme,
$$\omega'(e_\beta) = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)(e_\beta) = \omega(e_\beta).$$
Donc $\omega(v) = \omega'(v)$ pour toute famille $v$ de vecteurs de la base $e$. Comme $\omega$ et $\omega'$ sont $p$-linéaires et que $e$ engendre $E$, en développant chaque argument sur la base $e$ on obtient $\omega(u) = \omega'(u)$ pour tout $u \in E^p$. Ainsi
$$\omega = \sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha). \qquad \square$$

**Commentaire du correcteur.** Question « peu traitée », demandant la justification combinatoire (annulation des indices répétés, réordonnement par une permutation et facteur $\varepsilon(\sigma)$) pour réduire l'indexation à $\mathcal{I}_p$.

### Question 10b

**Stratégie.** Bilinéarité et symétrie évidentes ; le caractère défini-positif vient de 10a ($\omega(e_\alpha) = 0$ pour tout $\alpha$ force $\omega = 0$). L'orthonormalité de $(\Omega_p(e_\alpha))$ découle du lemme $\Omega_p(e_\alpha)(e_\beta) = \delta_{\alpha\beta}$ — point « le plus subtil » selon le rapport — et la dimension est $\binom{d}{p}$.

**Rédaction.** L'application $(\omega,\omega') \mapsto \sum_{\alpha}\omega(e_\alpha)\omega'(e_\alpha)$ est bilinéaire (linéarité de l'évaluation $\omega \mapsto \omega(e_\alpha)$) et symétrique. Elle est positive : $\langle\omega,\omega\rangle = \sum_\alpha \omega(e_\alpha)^2 \ge 0$. Elle est définie : si $\langle\omega,\omega\rangle = 0$, alors $\omega(e_\alpha) = 0$ pour tout $\alpha \in \mathcal{I}_p$, et la question 10a donne $\omega = 0$. C'est donc un produit scalaire sur $\mathscr{A}_p(E,\mathbb{R})$.

Pour $\alpha, \beta \in \mathcal{I}_p$, le lemme de 10a donne
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle = \sum_{\gamma\in\mathcal{I}_p}\Omega_p(e_\alpha)(e_\gamma)\,\Omega_p(e_\beta)(e_\gamma) = \sum_\gamma \delta_{\alpha\gamma}\delta_{\beta\gamma} = \delta_{\alpha\beta} :$$
la famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ est orthonormée, donc libre ; elle est génératrice par 10a : c'est une base orthonormée de $\mathscr{A}_p(E,\mathbb{R})$. Enfin $\mathcal{I}_p$ est en bijection avec l'ensemble des parties à $p$ éléments de $\llbracket 1,d\rrbracket$, donc
$$\dim \mathscr{A}_p(E,\mathbb{R}) = |\mathcal{I}_p| = \binom{d}{p}. \qquad \square$$

**Commentaire du correcteur.** Souvent traitée ; le rapport relève que « le cardinal de $\mathcal{I}_p$ n'a pas toujours été calculé correctement » et que le point subtil était l'annulation de $\det\mathrm{Gram}(e_\alpha,e_\beta)$ pour $\alpha \ne \beta$.

### Question 10c

**Stratégie.** Pour $p = d-1$, un élément $\alpha \in \mathcal{I}_{d-1}$ est déterminé par son unique indice manquant $i(\alpha)$ : l'application linéaire envoyant la base orthonormée $(\Omega_{d-1}(e_\alpha))_\alpha$ sur la base orthonormée $(e_{i(\alpha)})_\alpha$ de $E$ est une isométrie (cours).

**Rédaction.** Pour $p = d-1$, l'application $\alpha \mapsto i(\alpha)$, où $i(\alpha)$ est l'unique élément de $\llbracket 1,d\rrbracket$ n'apparaissant pas dans $\alpha$, est une bijection de $\mathcal{I}_{d-1}$ sur $\llbracket 1,d\rrbracket$ (la réciproque associe à $i$ le $(d-1)$-uplet croissant des autres indices). Définissons $\varphi : \mathscr{A}_{d-1}(E,\mathbb{R}) \to E$ comme l'unique application linéaire telle que
$$\varphi\big(\Omega_{d-1}(e_\alpha)\big) = e_{i(\alpha)}, \qquad \alpha \in \mathcal{I}_{d-1},$$
ce qui est licite car $(\Omega_{d-1}(e_\alpha))_\alpha$ est une base de $\mathscr{A}_{d-1}(E,\mathbb{R})$ (question 10b). $\varphi$ envoie une base orthonormée (question 10b) sur la base orthonormée $(e_{i(\alpha)})_{\alpha} = (e_1,\dots,e_d)$ de $E$ (réindexation par la bijection). Or une application linéaire entre espaces euclidiens qui transforme une base orthonormée en une base orthonormée est une isométrie vectorielle (caractérisation du cours). Les deux espaces étant de même dimension $\binom{d}{d-1} = d$, $\varphi$ est l'isométrie cherchée. $\square$

**Commentaire du correcteur.** « Très peu traitée » : l'idée de l'indice manquant suffisait, suivie de la caractérisation de cours des isométries par l'image d'une base orthonormée.

### Question 11

**Stratégie.** Appliquer la décomposition 10a à $\omega = \Omega_p(v)$, évaluer en $u$, et utiliser la symétrie 6b. Le rapport reproche aux copies l'absence de référence aux questions utilisées : on cite tout.

**Rédaction.** Appliquons la question 10a à $\omega = \Omega_p(v) \in \mathscr{A}_p(E,\mathbb{R})$ (question 6a) :
$$\Omega_p(v) = \sum_{\alpha\in\mathcal{I}_p}\Omega_p(v)(e_\alpha)\,\Omega_p(e_\alpha).$$
En évaluant en $u \in E^p$ puis en utilisant deux fois la question 6b ($\Omega_p(e_\alpha)(u) = \Omega_p(u)(e_\alpha)$ et $\Omega_p(v)(u) = \Omega_p(u)(v)$) :
$$\Omega_p(u)(v) = \Omega_p(v)(u) = \sum_{\alpha\in\mathcal{I}_p}\Omega_p(v)(e_\alpha)\,\Omega_p(u)(e_\alpha) = \langle \Omega_p(u), \Omega_p(v)\rangle,$$
par définition (1) du produit scalaire. $\square$

**Commentaire du correcteur.** Question « trop souvent mal rédigée, notamment sans donner de détails sur les calculs faits ni référence aux questions précédentes » : les renvois explicites à 10a et 6b sont le cœur du barème.

### Question 12

**Stratégie.** Les $\Omega_p(e_\alpha)$ engendrent $\mathscr{A}_p(E,\mathbb{R})$ (10a) ; par bilinéarité, le produit scalaire est entièrement déterminé par ses valeurs sur les couples $(\Omega_p(u),\Omega_p(v))$, qui valent $\Omega_p(u)(v)$ (question 11), quantité définie sans référence à $e$.

**Rédaction.** Soient $e$ et $f$ deux bases orthonormées de $E$, et $\langle\cdot,\cdot\rangle_e$, $\langle\cdot,\cdot\rangle_f$ les deux produits scalaires définis par (1). D'après la question 11 (valable pour chacune des deux constructions), pour tous $u, v \in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e = \Omega_p(u)(v) = \langle\Omega_p(u),\Omega_p(v)\rangle_f,$$
où $\Omega_p(u)(v) = \det(\mathrm{Gram}(u,v))$ ne dépend que du produit scalaire de $E$. Or, d'après la question 10a, tout élément de $\mathscr{A}_p(E,\mathbb{R})$ est combinaison linéaire des $\Omega_p(e_\alpha)$, donc d'éléments de la forme $\Omega_p(u)$, $u \in E^p$. Soient $\omega = \sum_i \lambda_i\,\Omega_p(u^{(i)})$ et $\omega' = \sum_j \mu_j\,\Omega_p(v^{(j)})$ deux telles décompositions (finies). Par bilinéarité des deux formes :
$$\langle\omega,\omega'\rangle_e = \sum_{i,j}\lambda_i\mu_j\,\langle\Omega_p(u^{(i)}),\Omega_p(v^{(j)})\rangle_e = \sum_{i,j}\lambda_i\mu_j\,\langle\Omega_p(u^{(i)}),\Omega_p(v^{(j)})\rangle_f = \langle\omega,\omega'\rangle_f.$$
Les deux produits scalaires coïncident : le produit scalaire (1) ne dépend que du produit scalaire de $E$. $\square$

**Commentaire du correcteur.** « Traitée majoritairement dans les meilleures copies » ; l'idée valorisée est précisément la réécriture de $\langle\Omega_p(u),\Omega_p(v)\rangle$ en $\Omega_p(u)(v)$ via la question 11.

---

## Partie IV

### Question 13a

**Stratégie.** Équivalence par double implication. ($\Leftarrow$) est une conséquence de 7a (changement de base, déterminant non nul). ($\Rightarrow$), « bien plus délicate » selon le jury : on caractérise $\mathrm{Vect}(e)^\perp$ comme un « noyau » de $\Omega_p(e)$, ce qui force l'égalité des sous-espaces si les formes sont colinéaires.

**Rédaction.** ($\Leftarrow$) Supposons $V := \mathrm{Vect}(e) = \mathrm{Vect}(e')$. Les familles $e$ et $e'$, libres de cardinal $p = \dim V$, sont deux bases de $V$ : il existe $M \in \mathcal{M}_p(\mathbb{R})$ inversible telle que $e'_i = \sum_j M_{ij}e_j$. Par la question 7a, $\Omega_p(e') = \det(M)\,\Omega_p(e)$ : les deux formes sont colinéaires.

($\Rightarrow$) Supposons $\Omega_p(e)$ et $\Omega_p(e')$ colinéaires. Comme $e$ et $e'$ sont libres, $\Omega_p(e) \ne 0$ et $\Omega_p(e') \ne 0$ (question 7b) : il existe $\lambda \ne 0$ tel que $\Omega_p(e') = \lambda\,\Omega_p(e)$.

*Lemme.* Pour toute famille libre $f \in E^p$ et $V = \mathrm{Vect}(f)$ :
$$V^\perp = N(f) := \{x \in E \mid \forall (v_2,\dots,v_p) \in E^{p-1},\ \Omega_p(f)(x,v_2,\dots,v_p) = 0\}.$$
- *Inclusion $\subset$ :* si $x \perp V$, la première colonne de $\mathrm{Gram}(f,(x,v_2,\dots,v_p))$, à savoir $(\langle f_i, x\rangle)_i$, est nulle, donc le déterminant est nul.
- *Inclusion $\supset$ :* soit $x \notin V^\perp$ ; écrivons $x = x_V + x_\perp$ avec $x_V \in V \setminus\{0\}$ (projection orthogonale). Complétons $x_V$ en une base $(x_V, v_2,\dots,v_p)$ de $V$. Alors, par linéarité en le premier argument et l'inclusion $\subset$ déjà établie :
$$\Omega_p(f)(x, v_2,\dots,v_p) = \Omega_p(f)(x_V, v_2,\dots,v_p) = \Omega_p(x_V,v_2,\dots,v_p)(f) \quad (\text{question 6b}),$$
et cette quantité est non nulle : $(x_V,v_2,\dots,v_p)$ et $f$ sont deux bases de $V$, donc par 7a, $\Omega_p(x_V,v_2,\dots,v_p) = \mu\,\Omega_p(f)$ avec $\mu \ne 0$, et $\Omega_p(f)(f) = \mathrm{vol}_p(f)^2 > 0$ (question 7c, famille libre). Donc $x \notin N(f)$, ce qui prouve $N(f) \subset V^\perp$.

L'égalité $\Omega_p(e') = \lambda\,\Omega_p(e)$ avec $\lambda \ne 0$ entraîne $N(e) = N(e')$, donc $\mathrm{Vect}(e)^\perp = \mathrm{Vect}(e')^\perp$ par le lemme, et enfin $\mathrm{Vect}(e) = \mathrm{Vect}(e')$ (l'orthogonal détermine le sous-espace en dimension finie : $(F^\perp)^\perp = F$). $\square$

**Commentaire du correcteur.** « Très peu traitée dans son intégralité, essentiellement dans les meilleures copies. » Le sens direct ($\Leftarrow$ ici) est « une conséquence facile de la question 7a » ; l'autre implication mobilise plusieurs résultats des parties précédentes.

### Question 13b

**Stratégie.** Existence : prendre une base orthonormée $e$ de $V$ dans la classe $C$ (Gram-Schmidt préserve l'orientation) et poser $\Psi(V,C) = \Omega_p(e)$ ; la formule pour $f \in C$ quelconque résulte de 7a et 9a, avec $\det > 0$ par définition de l'orientation. Unicité : tester sur cette base ($\mathrm{vol}_p(e) = 1$).

**Rédaction.** *Existence.* Soit $f_0 \in C$ une base de $V$. Le procédé de Gram-Schmidt fournit une base orthonormée $e$ de $V$ dont la matrice de passage depuis $f_0$ est triangulaire supérieure à coefficients diagonaux strictement positifs, donc de déterminant $> 0$ : $\det_{f_0}(e) > 0$, soit $e \in C$. Posons $\Psi(V,C) = \Omega_p(e) \in \mathscr{A}_p(E,\mathbb{R})$. Soit $f \in C$ quelconque ; notons $P = P^f_e$ la matrice de passage de $e$ à $f$. Comme $f$ et $e$ sont dans la même classe, $\det_e(f) = \det(P) > 0$. Par les questions 7a (avec $M = {}^tP$) et 9a :
$$\Omega_p(f) = \det(P)\,\Omega_p(e) = |\det(P)|\,\Omega_p(e) = \mathrm{vol}_p(f)\,\Psi(V,C).$$
*Unicité.* Si $\Psi' \in \mathscr{A}_p(E,\mathbb{R})$ vérifie aussi $\Omega_p(f) = \mathrm{vol}_p(f)\Psi'$ pour tout $f \in C$, alors en prenant $f = e$ (base orthonormée de $C$) : $\mathrm{vol}_p(e) = 1$ (question 8a), donc $\Psi' = \Omega_p(e) = \Psi(V,C)$. $\square$

**Commentaire du correcteur.** « Peu traitée. » Le rapport valide exactement ce schéma : unicité par $\mathrm{vol}_p(e) = 1$ pour $e$ orthonormale, existence en posant $\Psi = \Omega_p(e)$.

### Question 14a

**Stratégie.** Norme $1$ : question 11 et $\Omega_p(e)(e) = 1$ pour $e$ orthonormée. Injectivité : 13a donne $V = V'$, puis un argument de signe sur le déterminant de passage donne $C = C'$.

**Rédaction.** *Norme.* Soit $(V,C) \in \widetilde{\mathrm{Gr}}(p,E)$ et $e \in C$ orthonormée (construite en 13b), de sorte que $\Psi(V,C) = \Omega_p(e)$. Par la question 11 :
$$\|\Psi(V,C)\|^2 = \langle\Omega_p(e),\Omega_p(e)\rangle = \Omega_p(e)(e) = \det(\mathrm{Gram}(e,e)) = \det(I_p) = 1.$$
Donc $\Psi$ est à valeurs dans la sphère unité de $\mathscr{A}_p(E,\mathbb{R})$.

*Injectivité.* Supposons $\Psi(V,C) = \Psi(V',C')$, et soient $e \in C$, $e' \in C'$ orthonormées : $\Omega_p(e) = \Omega_p(e') \ne 0$ (question 7b). Ces formes étant colinéaires, la question 13a donne $V = \mathrm{Vect}(e) = \mathrm{Vect}(e') = V'$. Alors $e$ et $e'$ sont deux bases de $V$ : par la question 7a, $\Omega_p(e') = \det(P)\,\Omega_p(e)$ où $P$ exprime $e'$ dans $e$. L'égalité $\Omega_p(e) = \Omega_p(e') \ne 0$ force $\det(P) = 1 > 0$ : $e$ et $e'$ définissent la même orientation, donc $C = C'$. Ainsi $\Psi$ est injective. $\square$

**Commentaire du correcteur.** « Très rarement traitée » ; le rapport indique exactement ces deux ingrédients : calcul de $\det(\mathrm{Gram}(e,e))$ pour une famille orthonormale, puis 13a et « un argument de signe garantissant que les orientations coïncidaient ».

### Question 14b

**Stratégie.** Critère séquentiel de Bolzano-Weierstrass (au programme) : à une suite d'éléments de l'image, on associe des bases orthonormées ; chaque vecteur vit dans la sphère unité compacte de $E$, et $p$ extractions successives donnent une sous-suite convergeant vers une famille orthonormée limite ; la continuité de $e \mapsto \Omega_p(e)$ conclut.

**Rédaction.** Montrons que $K = \Psi(\widetilde{\mathrm{Gr}}(p,E))$ vérifie la propriété de Bolzano-Weierstrass. Soit $(\omega_n)$ une suite de $K$ ; écrivons $\omega_n = \Psi(V_n, C_n) = \Omega_p(e^{(n)})$ où $e^{(n)} = (e^{(n)}_1,\dots,e^{(n)}_p)$ est une base orthonormée de $V_n$ appartenant à $C_n$ (question 13b).

Chaque suite $(e^{(n)}_i)_n$ est à valeurs dans la sphère unité de $E$, compacte ($E$ de dimension finie, sphère fermée bornée). Par $p$ extractions successives (extraction « diagonale » finie), il existe une extractrice commune $\varphi$ et des vecteurs $e_1,\dots,e_p \in E$ tels que $e^{(\varphi(n))}_i \to e_i$ pour tout $i$. Par continuité du produit scalaire, $\langle e_i, e_j\rangle = \lim_n \langle e^{(\varphi(n))}_i, e^{(\varphi(n))}_j\rangle = \delta_{ij}$ : la famille limite $e = (e_1,\dots,e_p)$ est orthonormée, donc libre. Posons $V = \mathrm{Vect}(e)$ (dimension $p$) et $C$ l'orientation de $V$ contenant $e$.

L'application $E^p \to \mathscr{A}_p(E,\mathbb{R})$, $f \mapsto \Omega_p(f)$, est continue : dans la base orthonormée $(\Omega_p(\mathbf{e}_\alpha))_\alpha$ de la partie III (pour une base orthonormée fixée $\mathbf{e}$ de $E$), ses coordonnées sont les $f \mapsto \Omega_p(f)(\mathbf{e}_\alpha) = \det(\mathrm{Gram}(f,\mathbf{e}_\alpha))$ (questions 10a et 6b), fonctions polynomiales des produits scalaires $\langle f_i, \mathbf{e}_j\rangle$, donc continues ; la convergence coordonnée par coordonnée en dimension finie donne la continuité. Par suite,
$$\omega_{\varphi(n)} = \Omega_p\big(e^{(\varphi(n))}\big) \xrightarrow[n\to\infty]{} \Omega_p(e) = \mathrm{vol}_p(e)\,\Psi(V,C) = \Psi(V,C) \in K,$$
car $\mathrm{vol}_p(e) = 1$ (question 8a). Toute suite de $K$ admet donc une valeur d'adhérence dans $K$ : $K$ est compacte. $\square$

**Commentaire du correcteur.** « Question difficile très rarement traitée. » Le rapport décrit exactement cette méthode (critère séquentiel, bases orthonormées, extraction diagonale, compacité de la sphère de $E$) ; la variante « fermé borné » était également acceptée, le borné venant de 14a.

### Question 15

**Stratégie.** Double implication. Si $p = d$ : l'image est la paire $\{\omega, -\omega\}$, non connexe par arcs (théorème des valeurs intermédiaires). Si $p \le d-1$ : on relie deux points de l'image en deux temps — une rotation simultanée dans les plans $W_k$ deux à deux orthogonaux de la partie I (les angles $\theta_k \in [0,\pi/2]$ excluent le cas dégénéré $u'_k = -u_k$), puis, si les orientations ne se raccordent pas, une rotation d'un vecteur de base dans un plan utilisant un vecteur $w \perp V'$, qui existe précisément parce que $p < d$.

**Rédaction.** Notons $K = \Psi(\widetilde{\mathrm{Gr}}(p,E))$.

**Cas $p = d$ : $K$ n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, qui possède exactement deux orientations $C_+$ et $C_-$ : $\widetilde{\mathrm{Gr}}(d,E) = \{(E,C_+),(E,C_-)\}$. Si $e \in C_+$ est orthonormée, alors $e^- = (-e_1, e_2,\dots,e_d)$ est orthonormée et d'orientation opposée ($\det_e(e^-) = -1 < 0$), et par linéarité en la première variable (question 6c), $\Omega_d(e^-) = -\Omega_d(e)$. Donc $K = \{\omega, -\omega\}$ avec $\omega = \Psi(E,C_+)$, $\|\omega\| = 1$. Supposons qu'il existe un chemin continu $\gamma : [0,1] \to K$ avec $\gamma(0) = \omega$, $\gamma(1) = -\omega$. La fonction $t \mapsto \langle\gamma(t),\omega\rangle$ est continue (continuité du produit scalaire), à valeurs dans $\{1,-1\}$ (car $\gamma(t) \in \{\omega,-\omega\}$ et $\|\omega\|^2 = 1$), et passe de $1$ à $-1$ : par le théorème des valeurs intermédiaires elle devrait prendre la valeur $0$, contradiction. Donc $K$ n'est pas connexe par arcs.

**Cas $p \le d-1$ : $K$ est connexe par arcs.** Soient $(V,C)$ et $(V',C')$ deux éléments de $\widetilde{\mathrm{Gr}}(p,E)$.

*Étape 0 : continuité.* On réutilise la continuité de $f \mapsto \Omega_p(f)$ sur $E^p$ établie en 14b. De plus, si $t \mapsto f(t)$ est un chemin continu de familles **orthonormées**, alors $t \mapsto \Omega_p(f(t))$ est un chemin continu **dans $K$** : en effet $\Omega_p(f(t)) = \Psi(\mathrm{Vect}(f(t)), C_t)$ où $C_t$ est l'orientation définie par $f(t)$ (question 13b, $\mathrm{vol}_p(f(t)) = 1$).

*Étape 1 : on relie $\Psi(V,C)$ à $\pm\Psi(V',C')$.* Appliquons la partie I à $V$ et $V'$ : on obtient des bases orthonormées $u$ de $V$ et $u'$ de $V'$ (question 3a et sa symétrique), des plans $W_k = \mathrm{Vect}(u_k,u'_k)$ deux à deux orthogonaux (question 3d) et des angles $\theta_k \in [0,\pi/2]$ avec $\langle u_k,u'_k\rangle = \cos\theta_k$ (question 4a). Pour chaque $k$, définissons $u_k(t)$, $t \in [0,1]$, par : $u_k(t) = u_k$ si $\theta_k = 0$ (alors $u_k = u'_k$ par le cas d'égalité de Cauchy-Schwarz), et sinon
$$u_k(t) = \frac{\sin\big((1-t)\theta_k\big)}{\sin\theta_k}\,u_k + \frac{\sin(t\theta_k)}{\sin\theta_k}\,u'_k,$$
licite car $\theta_k \in \,]0,\pi/2]$ donc $\sin\theta_k \ne 0$. Un calcul direct donne, avec $s = (1-t)\theta_k$, $r = t\theta_k$, $s + r = \theta_k$ :
$$\|u_k(t)\|^2 = \frac{\sin^2 s + \sin^2 r + 2\sin s\,\sin r\,\cos\theta_k}{\sin^2\theta_k} = \frac{\big(\sin s\cos r + \cos s\sin r\big)^2 + \sin^2 s\sin^2 r - \dots}{\sin^2\theta_k} = \frac{\sin^2(s+r)}{\sin^2\theta_k} = 1,$$
(développement de $\sin(s+r)$ : $\sin^2 s + \sin^2 r + 2\sin s\sin r\cos(s+r) = \sin^2(s+r)$, identité trigonométrique élémentaire). Donc chaque $u_k(t)$ est unitaire ; il appartient à $W_k$, et les $W_k$ étant deux à deux orthogonaux, la famille $u(t) = (u_1(t),\dots,u_p(t))$ est orthonormée pour tout $t$, et $t \mapsto u(t)$ est continue, avec $u(0) = u$, $u(1) = u'$. Par l'étape 0, $t \mapsto \Omega_p(u(t))$ est un chemin continu dans $K$ reliant $\Omega_p(u)$ à $\Omega_p(u')$.

Or $u$ est une base orthonormée de $V$, donc $\Omega_p(u) = \varepsilon\,\Psi(V,C)$ avec $\varepsilon \in \{+1,-1\}$ selon que $u \in C$ ou non (questions 13b et 7a : deux bases orthonormées de $V$ diffèrent par une matrice orthogonale, de déterminant $\pm 1$). Quitte à remplacer **simultanément** $u_1$ par $-u_1$ — ce qui laisse $u$ orthonormée, ne change pas $W_1$, préserve toutes les orthogonalités de 3d, et change $\theta_1$ en $\pi - \theta_1 \in [\pi/2, \pi[\,$ ; pour éviter cette complication, on procède plutôt ainsi : on garde la famille $u$ telle quelle, et on absorbe les signes à la fin. Le chemin de l'étape 1 relie donc $\varepsilon\,\Psi(V,C)$ à $\varepsilon'\,\Psi(V',C')$ pour certains signes $\varepsilon, \varepsilon'$. Si $\varepsilon = -1$, on remplace le chemin $t\mapsto u(t)$ par $t \mapsto (-u_1(t), u_2(t),\dots,u_p(t))$, encore continu et orthonormé, qui relie $-\Omega_p(u)$ à $-\Omega_p(u')$ (linéarité en la première variable, question 6c). Dans tous les cas, on dispose d'un chemin continu dans $K$ reliant $\Psi(V,C)$ à $\sigma\,\Psi(V',C')$ pour un signe $\sigma \in \{+1,-1\}$, et l'on note que $-\Psi(V',C') = \Psi(V',-C')$ où $-C'$ est l'orientation opposée (calcul du cas $p=d$ ci-dessus, valable en toute dimension).

*Étape 2 : on relie $\Psi(V',-C')$ à $\Psi(V',C')$ lorsque $\sigma = -1$.* C'est ici qu'intervient $p \le d-1$ : comme $\dim V' = p < d$, on a $V'^\perp \ne \{0\}$ ; soit $w \in V'^\perp$ unitaire. Soit $e' = (e'_1,\dots,e'_p) \in C'$ orthonormée. Posons, pour $t \in [0,1]$ :
$$f(t) = \big(\cos(\pi t)\,e'_1 + \sin(\pi t)\,w,\ e'_2,\dots,e'_p\big).$$
Comme $w \perp e'_j$ pour tout $j$, la famille $f(t)$ est orthonormée pour tout $t$, et $t \mapsto f(t)$ est continue, avec $f(0) = e'$ et $f(1) = (-e'_1, e'_2,\dots,e'_p)$. Par l'étape 0, $t \mapsto \Omega_p(f(t))$ est un chemin continu dans $K$, reliant $\Omega_p(e') = \Psi(V',C')$ à $\Omega_p(-e'_1,e'_2,\dots,e'_p) = -\Psi(V',C') = \Psi(V',-C')$.

En concaténant les chemins des étapes 1 et 2 (la concaténation de chemins continus est continue), tout couple de points de $K$ est relié par un chemin continu dans $K$ : $K$ est connexe par arcs.

**Conclusion.** $\Psi(\widetilde{\mathrm{Gr}}(p,E))$ est connexe par arcs si et seulement si $p \le d-1$. $\square$

[Figure : pour $p=1$, $d=2$ — la grassmannienne orientée des droites orientées du plan est le cercle unité (connexe par arcs) ; pour $p=d$, l'image est réduite à deux points antipodaux $\{\omega,-\omega\}$ de la sphère, visiblement non reliables dans cette paire.]

**Commentaire du correcteur.** « Question très peu traitée et difficile. Le fait que $p = d$ implique la non-connexité par arcs était la partie la plus accessible de la preuve. » L'indication de l'énoncé renvoyait à la question 3d : c'est l'orthogonalité deux à deux des plans $W_k$ qui permet la rotation simultanée de l'étape 1 en restant dans les familles orthonormées ; le fait que les angles principaux soient dans $[0,\pi/2]$ (question 4a) garantit que la rotation est bien définie. L'hypothèse $p \le d-1$ ne sert qu'à l'étape 2, pour retourner l'orientation à sous-espace fixé en passant par l'extérieur de $V'$.