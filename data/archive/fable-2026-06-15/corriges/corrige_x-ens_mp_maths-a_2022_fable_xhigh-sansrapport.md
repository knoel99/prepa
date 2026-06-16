# Corrigé de référence — Concours X-ENS, épreuve Mathématiques A (XLSR), filière MP, session 2022

**Thème et fil directeur.** Le problème étudie la géométrie des sous-espaces d'un espace euclidien $E$ de dimension $d$. La Partie I construit les *angles principaux* entre deux sous-espaces de même dimension $p$, par maximisations successives de produits scalaires sous contraintes. La Partie II développe l'outil central : les formes $p$-linéaires alternées $\Omega_p(e) = \det \mathrm{Gram}(e,\cdot)$, le $p$-volume d'une famille et l'inégalité de Hadamard. La Partie III munit l'espace $\mathscr{A}_p(E,\mathbb{R})$ d'une structure euclidienne canonique dont $(\Omega_p(e_\alpha))_\alpha$ est une base orthonormée. La Partie IV en déduit un plongement (dit *de Plücker*) de la grassmannienne orientée $\widetilde{\mathrm{Gr}}(p,E)$ dans la sphère unité de $\mathscr{A}_p(E,\mathbb{R})$, dont on étudie la compacité et la connexité par arcs — cette dernière exploitant précisément les angles principaux de la Partie I.

---

## Carte stratégique

**Avertissement.** Le rapport du jury n'étant pas fourni au dossier, aucune statistique, aucun barème et aucun seuil ne peuvent être cités ici ; les indications ci-dessous relèvent exclusivement de l'analyse du correcteur.

- **Architecture logique.** La Partie II (questions 5 à 8) est indépendante de la Partie I et très largement faisable avec le seul cours ; seule la question 9.b fait la synthèse des Parties I et II. La Partie III est autonome modulo la question 6.b. La Partie IV mobilise tout ce qui précède (7.a, 9.a, 10–11, 3.d).
- **Ordre de traitement conseillé.** Commencer par 1.a, 1.b, 2 (compacité + Cauchy-Schwarz, très classiques), puis basculer sur 5, 6, 7, 8 (vérifications calculatoires rentables), revenir à 3 et 4, traiter 9, puis la Partie III (10 et 11 sont les clés de tout le reste), enfin la Partie IV.
- **Questions discriminantes estimées :** 3.b (argument de perturbation et dérivée nulle en un maximum intérieur), 9.b (synthèse I+II via changements de bases orthonormées), 13.a (sens direct, qui exige de fabriquer une famille test), 15 (construction explicite de chemins, cas $p=d$ à traiter séparément).
- **Points de rigueur payants sur l'ensemble de la copie :** justifier que les bornes supérieures sont *atteintes* (compacité + continuité), traiter systématiquement les familles *liées* avant les familles libres (7.b, 7.c, 9.b, 13.a), invoquer nommément les théorèmes (bornes atteintes, image continue d'un compact, équivalence « joints par un chemin »), et séparer clairement les deux sens des équivalences (7.b, 8.c, 13.a, 15).

---

## Partie I

Soient $V$ et $V'$ deux sous-espaces de $E$ de dimension $p \geq 1$.

### Question 1.a

**Stratégie.** L'existence du sup ne suffit pas : il faut qu'il soit atteint. On invoque la compacité du produit des sphères unités (dimension finie) et la continuité du produit scalaire, puis le théorème des bornes atteintes.

**Rédaction.** Notons $S_V = \{a \in V : \|a\|=1\}$ et $S_{V'} = \{a' \in V' : \|a'\|=1\}$. Comme $\dim V = p \geq 1$, $S_V$ est non vide ; il en va de même de $S_{V'}$. Dans l'espace $E$ de dimension finie, $S_V$ est fermée (image réciproque de $\{1\}$ par l'application continue $a \mapsto \|a\|$, intersectée avec le fermé $V$, sous-espace de dimension finie donc fermé) et bornée, donc compacte. Le produit $S_V \times S_{V'}$ est compact comme produit d'une famille finie de compacts (cours MP). L'application $(a,a') \mapsto \langle a,a'\rangle$ est bilinéaire sur $E \times E$ de dimension finie, donc continue (cours MP : continuité des applications multilinéaires en dimension finie). D'après le **théorème des bornes atteintes**, elle atteint sa borne supérieure sur le compact non vide $S_V\times S_{V'}$ : il existe $u_1 \in V$, $u'_1 \in V'$ de norme $1$ tels que
$$\boxed{\;\langle u_1,u'_1\rangle = \sup\{\langle a,a'\rangle \mid (a,a')\in V\times V',\ \|a\|=\|a'\|=1\}.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Points de vigilance : ne pas oublier la non-vacuité du compact ($p\geq1$), et justifier la continuité du produit scalaire (bilinéarité en dimension finie ou inégalité de Cauchy-Schwarz) — affirmer « le sup existe car la fonction est bornée » sans dire qu'il est *atteint* est l'écueil typique.

### Question 1.b

**Stratégie.** On suit l'indication : récurrence forte sur $k$. À chaque étape, l'ensemble des contraintes est un produit de sphères unités de sous-espaces de dimension $\geq 1$, donc un compact non vide ; on rejoue l'argument de 1.a.

**Rédaction.** On construit $(u_1,\dots,u_p)$ et $(u'_1,\dots,u'_p)$ par récurrence. L'initialisation $k=1$ est la question 1.a. Supposons construits, pour un $k \in [\![2,p]\!]$, des vecteurs $u_1,\dots,u_{k-1}\in V$ orthonormés et $u'_1,\dots,u'_{k-1}\in V'$ orthonormés vérifiant (i) et (ii) jusqu'au rang $k-1$. Posons
$$V_k = V \cap \mathrm{Vect}(u_1,\dots,u_{k-1})^\perp, \qquad V'_k = V' \cap \mathrm{Vect}(u'_1,\dots,u'_{k-1})^\perp.$$
$\mathrm{Vect}(u_1,\dots,u_{k-1})$ est un sous-espace de dimension $k-1$ de $V$ (famille orthonormée donc libre), et $V_k$ est son supplémentaire orthogonal *dans* $V$ : $\dim V_k = p-(k-1) \geq 1$ car $k \leq p$. De même $\dim V'_k \geq 1$. L'ensemble des couples admissibles au rang $k$ est exactement $S_{V_k}\times S_{V'_k}$, produit de sphères unités de sous-espaces non nuls de dimension finie : c'est un **compact non vide**, et $(a,a')\mapsto\langle a,a'\rangle$ y est continue. Par le théorème des bornes atteintes, il existe $(u_k,u'_k)\in S_{V_k}\times S_{V'_k}$ réalisant le sup de la condition (ii).

Par construction, $u_k\in V$ est unitaire et orthogonal à $u_1,\dots,u_{k-1}$ : la famille $(u_1,\dots,u_k)$ est orthonormée ; de même pour $(u'_1,\dots,u'_k)$. La récurrence fournit donc deux familles orthonormées $u$ et $u'$ vérifiant (i) et (ii). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Le point délicat est la **non-vacuité** de l'ensemble des contraintes au rang $k$ : elle repose sur le calcul de dimension $\dim V_k = p-k+1 \geq 1$, qui doit figurer explicitement. Identifier l'ensemble des contraintes comme $S_{V_k}\times S_{V'_k}$ rend la compacité immédiate.

### Question 2

**Stratégie.** Récurrence sur $k \leq m := \dim(V\cap V')$ : à chaque étape, un vecteur unitaire de $V\cap V'$ orthogonal aux précédents fournit un couple admissible de produit scalaire $1$ ; Cauchy-Schwarz majore le sup par $1$, et son cas d'égalité force $u_k=u'_k$.

**Rédaction.** Posons $m=\dim(V\cap V')\geq1$. Montrons par récurrence forte sur $k\in[\![1,m]\!]$ : « $u_l=u'_l$ et $u_l\in V\cap V'$ pour tout $l\leq k$ ».

Soit $k\in[\![1,m]\!]$ ; supposons la propriété vraie jusqu'au rang $k-1$ (hypothèse vide si $k=1$). Alors $u_1,\dots,u_{k-1}$ est une famille orthonormée de $V\cap V'$, donc $W=(V\cap V')\cap\mathrm{Vect}(u_1,\dots,u_{k-1})^\perp$ est de dimension $m-(k-1)\geq1$ : choisissons $w\in W$ unitaire. Le couple $(a,a')=(w,w)$ vérifie toutes les contraintes du rang $k$ : $w\in V$, $w\in V'$, $\|w\|=1$, $\langle w,u_l\rangle=0$ et $\langle w,u'_l\rangle=\langle w,u_l\rangle=0$ pour $l<k$ (car $u'_l=u_l$). Donc $\langle u_k,u'_k\rangle\geq\langle w,w\rangle=1$. Par l'**inégalité de Cauchy-Schwarz**, $\langle u_k,u'_k\rangle\leq\|u_k\|\,\|u'_k\|=1$. D'où $\langle u_k,u'_k\rangle=1$ : c'est le **cas d'égalité** de Cauchy-Schwarz, donc $u'_k=\lambda u_k$ avec $\lambda\in\mathbb{R}$, et $\lambda=\langle u_k,u'_k\rangle=1$, soit $u_k=u'_k$. Enfin $u_k\in V$ et $u_k=u'_k\in V'$, donc $u_k\in V\cap V'$, ce qui achève la récurrence.

$$\boxed{\;u_k=u'_k\ \text{pour tout } 1\leq k\leq\dim(V\cap V').\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Deux exigences : (1) vérifier *toutes* les contraintes d'admissibilité de $(w,w)$, ce qui nécessite l'hypothèse de récurrence $u'_l=u_l$ ; (2) énoncer et exploiter le **cas d'égalité** de Cauchy-Schwarz (vecteurs colinéaires, puis $\lambda=1$ par les normes), conformément à la règle de rigueur sur les cas d'égalité.

### Question 3.a

**Stratégie.** Une famille orthonormée de $p$ vecteurs dans un espace de dimension $p$ est une base orthonormée.

**Rédaction.** Par construction (question 1.b), $u=(u_1,\dots,u_p)$ est une famille orthonormée de vecteurs de $V$ : chaque $u_k$ est unitaire et orthogonal aux $u_l$, $l<k$. Une famille orthonormée est libre (cours MPSI). Une famille libre de cardinal $p=\dim V$ dans $V$ est une base de $V$. Donc **$u$ est une base orthonormée de $V$** (et, de même, $u'$ est une base orthonormée de $V'$). $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Question de cours immédiate ; noter au passage le résultat symétrique pour $u'$, utile dès 3.d.

### Question 3.b

**Stratégie.** C'est l'argument variationnel du sujet : la fonction $t\mapsto\langle u_k(t),u'_k\rangle$ admet un maximum en $t=0$ point *intérieur* de $\mathbb{R}$ (car $u_k(t)$ reste admissible), donc sa dérivée s'y annule, et cette dérivée vaut $\langle u_l,u'_k\rangle$.

**Rédaction.** Soient $k\in[\![1,p-1]\!]$ et $l\in[\![k+1,p]\!]$. Pour $t\in\mathbb{R}$, comme $u_k\perp u_l$ et $\|u_k\|=\|u_l\|=1$, on a $\|u_k+tu_l\|^2=1+t^2>0$ : le vecteur $u_k(t)=\dfrac{u_k+tu_l}{\sqrt{1+t^2}}$ est bien défini, unitaire, élément de $V$. De plus, pour $m<k$, $\langle u_k+tu_l,u_m\rangle=0$ (orthonormalité de $u$, avec $m<k<l$). Le couple $(u_k(t),u'_k)$ vérifie donc toutes les contraintes du sup définissant $\langle u_k,u'_k\rangle$ à la question 1.b, d'où, pour tout $t\in\mathbb{R}$ :
$$\varphi(t):=\langle u_k(t),u'_k\rangle=\frac{\langle u_k,u'_k\rangle+t\,\langle u_l,u'_k\rangle}{\sqrt{1+t^2}}\;\leq\;\langle u_k,u'_k\rangle=\varphi(0).$$
La fonction $\varphi$ est dérivable sur $\mathbb{R}$ (quotient de fonctions dérivables, dénominateur ne s'annulant pas) et admet un **maximum en $t=0$, point intérieur** de $\mathbb{R}$ : par la condition nécessaire d'extremum (cours MPSI), $\varphi'(0)=0$. Or un calcul direct donne $\varphi'(0)=\langle u_l,u'_k\rangle$. Donc $\langle u'_k,u_l\rangle=0$ pour tout $l\in[\![k+1,p]\!]$, soit par linéarité :
$$\boxed{\;u'_k\in\mathrm{Vect}(u_{k+1},\dots,u_p)^\perp.\;}$$
**Remarque (symétrie des rôles).** Le même argument appliqué à $u'_k(t)=\dfrac{u'_k+tu'_l}{\|u'_k+tu'_l\|}$, le couple $(u_k,u'_k(t))$ étant admissible, donne $\langle u_k,u'_l\rangle=0$ pour $l>k$, c'est-à-dire $u_k\in\mathrm{Vect}(u'_{k+1},\dots,u'_p)^\perp$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Trois vérifications sont incontournables et souvent omises : (1) $u_k+tu_l\neq0$ pour *tout* $t$ (norme $\sqrt{1+t^2}$), avant toute division ; (2) l'**admissibilité** de $(u_k(t),u'_k)$ pour le sup, sans quoi l'inégalité $\varphi(t)\leq\varphi(0)$ n'a aucune raison d'être ; (3) le caractère *intérieur* du point de maximum avant d'annuler la dérivée. La remarque de symétrie prépare 3.d et 4.b — la signaler ici fait gagner du temps.

### Question 3.c

**Stratégie.** L'orthogonalité $u_{k+1}\perp u_l$ ($l\leq k$) vient de la construction ; l'orthogonalité $u_{k+1}\perp u'_l$ ($l\leq k$) est une relecture de 3.b.

**Rédaction.** Soit $k\in[\![1,p-1]\!]$. D'une part, $u_{k+1}\perp u_l$ pour $l\leq k$ par orthonormalité de $u$. D'autre part, pour $l\leq k$, la question 3.b appliquée au rang $l$ donne $u'_l\in\mathrm{Vect}(u_{l+1},\dots,u_p)^\perp$ ; comme $k+1\geq l+1$, on a $\langle u'_l,u_{k+1}\rangle=0$. Par bilinéarité du produit scalaire, $u_{k+1}$ est orthogonal à toute combinaison linéaire des $u_l$ et $u'_l$, $l\leq k$ :
$$\boxed{\;u_{k+1}\in\big(\mathrm{Vect}(u_1,\dots,u_k)+\mathrm{Vect}(u'_1,\dots,u'_k)\big)^\perp.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Question d'assemblage : il faut citer 3.b *au bon rang* ($l$ et non $k$) et conclure par bilinéarité sur la somme des deux sous-espaces.

### Question 3.d

**Stratégie.** Pour $k<l$, les quatre produits scalaires entre générateurs de $W_k$ et $W_l$ sont nuls : deux par orthonormalité de $u$ et $u'$, un par 3.b, un par sa version symétrique.

**Rédaction.** Soient $k<l$ dans $[\![1,p]\!]$. Alors :
- $\langle u_k,u_l\rangle=0$ et $\langle u'_k,u'_l\rangle=0$ (familles $u$ et $u'$ orthonormées, question 1.b) ;
- $\langle u'_k,u_l\rangle=0$ par la question 3.b ($l\geq k+1$) ;
- $\langle u_k,u'_l\rangle=0$ par la remarque symétrique établie en 3.b.

Tout générateur de $W_k=\mathrm{Vect}(u_k,u'_k)$ est donc orthogonal à tout générateur de $W_l=\mathrm{Vect}(u_l,u'_l)$ ; par bilinéarité, $W_k\perp W_l$. **Les sous-espaces $W_1,\dots,W_p$ sont deux à deux orthogonaux.** $\square$

[Figure : dans $\mathbb{R}^3$, deux plans $V$ et $V'$ se coupant suivant une droite ; $u_1=u'_1$ dirige cette droite ($\theta_1=0$, $W_1$ est la droite d'intersection), tandis que $u_2$ et $u'_2$ font l'angle $\theta_2$ dans le plan $W_2=W_1^\perp$.]

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Piège principal : 3.b ne fournit que $\langle u'_k,u_l\rangle=0$ pour $l>k$ ; la relation croisée $\langle u_k,u'_l\rangle=0$ exige l'argument symétrique (perturbation de $u'_k$), qui ne se déduit ni de 3.b ni de 3.c telles quelles.

### Question 4.a

**Stratégie.** Chaque $c_k=\langle u_k,u'_k\rangle$ est dans $[0,1]$ ($\geq0$ par symétrie $a\mapsto-a$ de l'ensemble admissible, $\leq1$ par Cauchy-Schwarz), et la suite $(c_k)$ décroît car les ensembles de contraintes sont emboîtés ; on conclut avec $\arccos$.

**Rédaction.** Notons $c_k=\langle u_k,u'_k\rangle$ et $A_k$ l'ensemble des couples admissibles au rang $k$ (question 1.b), de sorte que $c_k=\sup_{(a,a')\in A_k}\langle a,a'\rangle$.

*Encadrement.* Par Cauchy-Schwarz, $c_k\leq1$. Soit $(a,a')\in A_k$ (non vide) : alors $(-a,a')\in A_k$ également (les contraintes sont préservées), donc $c_k\geq\max(\langle a,a'\rangle,-\langle a,a'\rangle)\geq0$. Ainsi $c_k\in[0,1]$.

*Décroissance.* Les contraintes au rang $k+1$ contiennent celles du rang $k$ : $A_{k+1}\subseteq A_k$, avec $A_{k+1}\neq\varnothing$. Donc $c_{k+1}=\sup_{A_{k+1}}\langle\cdot,\cdot\rangle\leq\sup_{A_k}\langle\cdot,\cdot\rangle=c_k$.

La fonction $\arccos:[-1,1]\to[0,\pi]$ est une bijection strictement décroissante ; posons $\theta_k=\arccos(c_k)$. Comme $c_k\in[0,1]$, on a $\theta_k\in[0,\pi/2]$, et $c_1\geq\cdots\geq c_p$ donne $\theta_1\leq\cdots\leq\theta_p$ :
$$\boxed{\;0\leq\theta_1\leq\cdots\leq\theta_p\leq\frac{\pi}{2},\qquad\cos\theta_k=\langle u_k,u'_k\rangle.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). La positivité de $c_k$ (par symétrie $a\mapsto-a$) et l'emboîtement $A_{k+1}\subseteq A_k$ sont les deux arguments à expliciter ; le sens de variation de $\arccos$ doit être invoqué pour transformer la décroissance des $c_k$ en croissance des $\theta_k$.

### Question 4.b

**Stratégie.** Les relations d'orthogonalité de 3.b (et de sa version symétrique) montrent que $\mathrm{Gram}(u,u')$ est diagonale.

**Rédaction.** Pour $i\neq j$ : si $i<j$, $\langle u_i,u'_j\rangle=0$ par la remarque symétrique de 3.b ; si $i>j$, $\langle u_i,u'_j\rangle=0$ par 3.b. La matrice $\mathrm{Gram}(u,u')$ est donc diagonale, de coefficients diagonaux $\langle u_k,u'_k\rangle=\cos\theta_k$. D'où
$$\boxed{\;\det\big(\mathrm{Gram}(u,u')\big)=\prod_{k=1}^{p}\cos\theta_k.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Question courte si l'on a bien dégagé en 3.b les *deux* familles de relations d'orthogonalité ($i<j$ et $i>j$).

### Question 4.c

**Stratégie.** Produit de réels de $[0,1]$. Le cas d'égalité force tous les $\cos\theta_k=1$, donc $u_k=u'_k$ (égalité dans Cauchy-Schwarz) et $V=V'$ ; la réciproque vient de la question 2.

**Rédaction.** Chaque $\cos\theta_k\in[0,1]$ (question 4.a), donc $\det(\mathrm{Gram}(u,u'))=\prod_k\cos\theta_k\leq1$.

*Cas d'égalité, double implication.*
$(\Rightarrow)$ Si $\prod_k\cos\theta_k=1$ avec chaque facteur dans $[0,1]$, alors $\cos\theta_k=1$ pour tout $k$, i.e. $\langle u_k,u'_k\rangle=1$ : cas d'égalité de Cauchy-Schwarz avec vecteurs unitaires, donc $u_k=u'_k$. Alors $V=\mathrm{Vect}(u)=\mathrm{Vect}(u')=V'$ (question 3.a).
$(\Leftarrow)$ Si $V=V'$, alors $\dim(V\cap V')=p$ et la question 2 donne $u_k=u'_k$ pour tout $k\in[\![1,p]\!]$, d'où $\cos\theta_k=1$ pour tout $k$ et $\det(\mathrm{Gram}(u,u'))=1$.

$$\boxed{\;\det\big(\mathrm{Gram}(u,u')\big)\leq1,\ \text{avec égalité si et seulement si } V=V'.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). La caractérisation du cas d'égalité doit être traitée **par double implication** : le sens $V=V'\Rightarrow$ égalité, souvent oublié, est exactement la question 2.

---

## Partie II

### Question 5.a

**Stratégie.** On vérifie directement sur la formule la linéarité par rapport à chaque colonne, puis la relation de signature par un changement d'indice de sommation dans $\mathfrak{S}_p$.

**Rédaction.** *Linéarité partielle.* Fixons $i_0\in[\![1,p]\!]$ et les colonnes $x_j$, $j\neq i_0$. Dans $[x_1,\dots,x_p]=\sum_{\sigma\in\mathfrak{S}_p}\epsilon(\sigma)\prod_{i=1}^px_{\sigma(i),i}$, chaque terme contient exactement un facteur issu de la colonne $i_0$, à savoir $x_{\sigma(i_0),i_0}$ : chaque terme est une fonction linéaire de $x_{i_0}$, donc la somme aussi.

*Relation de signature.* Soient $\sigma\in\mathfrak{S}_p$ et $y_j=x_{\sigma(j)}$, de sorte que $y_{i,j}=x_{i,\sigma(j)}$. Alors
$$[y_1,\dots,y_p]=\sum_{\tau\in\mathfrak{S}_p}\epsilon(\tau)\prod_{i=1}^p x_{\tau(i),\sigma(i)}=\sum_{\tau\in\mathfrak{S}_p}\epsilon(\tau)\prod_{j=1}^p x_{\tau(\sigma^{-1}(j)),j},$$
où l'on a réindexé le produit par $j=\sigma(i)$. En posant $\rho=\tau\circ\sigma^{-1}$, qui parcourt $\mathfrak{S}_p$ quand $\tau$ le parcourt, et en utilisant la multiplicativité de la signature ($\epsilon(\tau)=\epsilon(\rho)\epsilon(\sigma)$) :
$$[x_{\sigma(1)},\dots,x_{\sigma(p)}]=\epsilon(\sigma)\sum_{\rho\in\mathfrak{S}_p}\epsilon(\rho)\prod_{j=1}^p x_{\rho(j),j}=\epsilon(\sigma)\,[x_1,\dots,x_p].$$
Donc $(x_1,\dots,x_p)\mapsto[x_1,\dots,x_p]$ appartient à $\mathscr{A}_p(\mathbb{R}^p,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). On peut aussi citer le cours (le déterminant des colonnes est $p$-linéaire et changé en son opposé par transposition, puis décomposer $\sigma$ en transpositions) ; la vérification directe ci-dessus, autonome, évite toute discussion sur la portée exacte du résultat de cours.

### Question 5.b

**Stratégie.** Composition : la linéarité de $f$ se combine à la $p$-linéarité alternée de $[\cdot]$ établie en 5.a.

**Rédaction.** Pour $i_0$ fixé et les $u_j$, $j\neq i_0$, fixés : $y\mapsto g(u_1,\dots,y,\dots,u_p)=[f(u_1),\dots,f(y),\dots,f(u_p)]$ est composée de l'application linéaire $f$ et d'une application linéaire en la $i_0$-ième variable (question 5.a) : elle est linéaire. De plus, pour $\sigma\in\mathfrak{S}_p$,
$$g(u\cdot\sigma)=[f(u_{\sigma(1)}),\dots,f(u_{\sigma(p)})]=\epsilon(\sigma)\,[f(u_1),\dots,f(u_p)]=\epsilon(\sigma)\,g(u),$$
d'après la question 5.a appliquée à la famille $(f(u_1),\dots,f(u_p))$. Donc $g\in\mathscr{A}_p(F,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Vérification immédiate ; il suffit de citer 5.a au bon endroit.

### Question 6.a

**Stratégie.** On identifie la $j$-ième colonne de $\mathrm{Gram}(e,u)$ comme $f(u_j)$ pour l'application linéaire $f:x\mapsto(\langle e_i,x\rangle)_{1\leq i\leq p}$, et on applique 5.b.

**Rédaction.** Soit $e\in E^p$. Définissons $f:E\to\mathbb{R}^p$, $x\mapsto(\langle e_1,x\rangle,\dots,\langle e_p,x\rangle)$ : $f$ est linéaire par linéarité du produit scalaire en sa seconde variable. La $j$-ième colonne de $\mathrm{Gram}(e,u)$ est $(\langle e_i,u_j\rangle)_{1\leq i\leq p}=f(u_j)$, donc
$$\Omega_p(e)(u)=\det\big(\mathrm{Gram}(e,u)\big)=[f(u_1),\dots,f(u_p)].$$
D'après la question 5.b (avec $F=E$), $\Omega_p(e)\in\mathscr{A}_p(E,\mathbb{R})$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Toute la question tient dans l'identification colonne $j$ $=f(u_j)$ : la rédiger explicitement.

### Question 6.b

**Stratégie.** Transposition de la matrice de Gram et invariance du déterminant par transposition.

**Rédaction.** Par symétrie du produit scalaire réel, $\mathrm{Gram}(u,e)_{i,j}=\langle u_i,e_j\rangle=\langle e_j,u_i\rangle=\mathrm{Gram}(e,u)_{j,i}$, soit $\mathrm{Gram}(u,e)={}^{t}\mathrm{Gram}(e,u)$. Comme $\det({}^tA)=\det(A)$ (cours MPSI),
$$\boxed{\;\Omega_p(e)(u)=\Omega_p(u)(e)\quad\text{pour tout }(e,u)\in E^p\times E^p.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Deux lignes, mais cette symétrie est le pivot de 6.c, 7.c, 11 et 12 : la garder en mémoire.

### Question 6.c

**Stratégie.** $\mathscr{A}_p(E,\mathbb{R})$ est un espace vectoriel ; la linéarité en chaque $e_i$ et la relation de signature pour $\Omega_p$ se testent point par point en $u$, en faisant jouer 6.a et 6.b.

**Rédaction.** D'abord, $\mathscr{A}_p(E,\mathbb{R})$ est un sous-espace vectoriel de l'espace des applications $E^p\to\mathbb{R}$ : il contient l'application nulle, et les deux conditions définissantes (linéarité partielle, relation de signature) sont stables par combinaison linéaire. Par 6.a, $\Omega_p$ est bien à valeurs dans $\mathscr{A}_p(E,\mathbb{R})$.

*Linéarité en chaque variable.* Fixons $i$, $\lambda\in\mathbb{R}$, $e=(e_1,\dots,e_p)$ et $e_i''\in E$ ; notons $\tilde e$ la famille obtenue en remplaçant $e_i$ par $\lambda e_i+e_i''$. Pour tout $u\in E^p$, par 6.b puis linéarité partielle de $\Omega_p(u)\in\mathscr{A}_p(E,\mathbb{R})$ (question 6.a) :
$$\Omega_p(\tilde e)(u)=\Omega_p(u)(\tilde e)=\lambda\,\Omega_p(u)(e)+\Omega_p(u)(e_1,\dots,e_i'',\dots,e_p)=\big(\lambda\,\Omega_p(e)+\Omega_p(e_1,\dots,e_i'',\dots,e_p)\big)(u).$$
L'égalité valant pour tout $u$, elle vaut dans $\mathscr{A}_p(E,\mathbb{R})$.

*Relation de signature.* Pour $\sigma\in\mathfrak{S}_p$ et tout $u\in E^p$ : $\Omega_p(e\cdot\sigma)(u)=\Omega_p(u)(e\cdot\sigma)=\epsilon(\sigma)\,\Omega_p(u)(e)=\epsilon(\sigma)\,\Omega_p(e)(u)$, en utilisant 6.b deux fois et le caractère alterné de $\Omega_p(u)$ (6.a). D'où $\Omega_p(e\cdot\sigma)=\epsilon(\sigma)\Omega_p(e)$.

Donc $\boxed{\Omega_p\in\mathscr{A}_p\big(E,\mathscr{A}_p(E,\mathbb{R})\big)}$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Deux pièges : oublier de justifier que $\mathscr{A}_p(E,\mathbb{R})$ est un espace vectoriel (sans quoi l'énoncé n'a pas de sens), et confondre une égalité de réels (valable pour tout $u$) avec l'égalité de fonctions qu'il faut conclure.

### Question 7.a

**Stratégie.** Calcul matriciel : $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$, puis multiplicativité du déterminant.

**Rédaction.** Pour tous $i,j$ :
$$\mathrm{Gram}(e',u)_{i,j}=\Big\langle\sum_{k=1}^pM_{ik}e_k,\,u_j\Big\rangle=\sum_{k=1}^pM_{ik}\,\mathrm{Gram}(e,u)_{k,j}=\big(M\,\mathrm{Gram}(e,u)\big)_{i,j}.$$
Donc $\mathrm{Gram}(e',u)=M\,\mathrm{Gram}(e,u)$ et, par multiplicativité du déterminant, $\det\mathrm{Gram}(e',u)=\det(M)\det\mathrm{Gram}(e,u)$ pour tout $u\in E^p$, soit
$$\boxed{\;\Omega_p(e')=\det(M)\,\Omega_p(e).\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Le calcul matriciel est plus sûr qu'un développement par multilinéarité ; surveiller la position des indices ($e'_i=\sum_jM_{ij}e_j$ donne bien une multiplication *à gauche* par $M$).

### Question 7.b

**Stratégie.** Équivalence par double implication. Si $e$ est liée, une relation linéaire entre les $e_i$ se reporte sur les lignes de toute matrice $\mathrm{Gram}(e,u)$. Si $e$ est libre, on se ramène par 7.a à une base orthonormée $b$ de $\mathrm{Vect}(e)$, pour laquelle $\Omega_p(b)(b)=\det I_p=1\neq0$.

**Rédaction.** $(\Rightarrow$ par contraposée$)$ Supposons $e$ liée : il existe $i_0$ et des scalaires $(\lambda_j)_{j\neq i_0}$ tels que $e_{i_0}=\sum_{j\neq i_0}\lambda_je_j$. Alors pour tout $u\in E^p$, la ligne $i_0$ de $\mathrm{Gram}(e,u)$ vaut $\sum_{j\neq i_0}\lambda_j\times(\text{ligne }j)$ : le déterminant est nul (lignes liées). Donc $\Omega_p(e)=0$.

$(\Leftarrow)$ Supposons $e$ libre. Alors $V=\mathrm{Vect}(e)$ est de dimension $p$ ; par le procédé de Gram-Schmidt (cours MPSI), $V$ admet une base orthonormée $b=(b_1,\dots,b_p)$. Écrivons $e_i=\sum_jM_{ij}b_j$ : $M$ est la transposée de la matrice de passage de $b$ à $e$, donc inversible ($e$ et $b$ sont deux bases de $V$). Par la question 7.a, $\Omega_p(e)=\det(M)\,\Omega_p(b)$ avec $\det(M)\neq0$. Or $\Omega_p(b)(b)=\det\mathrm{Gram}(b,b)=\det I_p=1$, donc $\Omega_p(b)\neq0$, donc $\Omega_p(e)\neq0$.

$$\boxed{\;\Omega_p(e)\neq0\iff e\text{ est libre}.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Conformément à la règle, **traiter le cas dégénéré (famille liée) en premier** et séparer nettement les deux sens. L'argument $\Omega_p(b)(b)=1$ évite tout recours au théorème spectral.

### Question 7.c

**Stratégie.** Cas liée : nul par 7.b. Cas libre : avec les notations de 7.b et la symétrie 6.b, $\Omega_p(e)(e)=\det(M)^2\geq0$.

**Rédaction.** Si $e$ est liée, $\Omega_p(e)=0$ (question 7.b), donc $\Omega_p(e)(e)=0\geq0$.

Si $e$ est libre, reprenons $b$ et $M$ comme en 7.b. En appliquant deux fois 7.a (une fois directement, une fois après échange des arguments via 6.b) :
$$\Omega_p(e)(e)=\det(M)\,\Omega_p(b)(e)\overset{6.b}{=}\det(M)\,\Omega_p(e)(b)=\det(M)^2\,\Omega_p(b)(b)=\det(M)^2\geq0.$$
$$\boxed{\;\Omega_p(e)(e)\geq0\ \text{pour toute famille }e\in E^p.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). La factorisation $\Omega_p(e)(e)=\det(M)^2$ resservira mot pour mot en 9.a : c'est la rédaction la plus rentable.

### Question 8.a

**Stratégie.** Gram d'une famille orthonormée $=I_p$.

**Rédaction.** Si $b$ est orthonormée, $\mathrm{Gram}(b,b)=I_p$, donc $\Omega_p(b)(b)=\det I_p=1$ et
$$\boxed{\;\mathrm{vol}_p(b)=1.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Immédiat.

### Question 8.b

**Stratégie.** Décomposer $e_1=\mathrm{pr}(e_1)+w$ avec $w\in F=\mathrm{Vect}(e_2,\dots,e_p)$ ; les opérations élémentaires sur la première ligne et la première colonne de $\mathrm{Gram}(e,e)$ remplacent $e_1$ par $\mathrm{pr}(e_1)$, et la matrice devient diagonale par blocs.

**Rédaction.** Posons $F=\mathrm{Vect}(e_2,\dots,e_p)$, $h=\mathrm{pr}(e_1)\in F^\perp$ et $w=e_1-h\in F$ : écrivons $w=\sum_{j=2}^p\lambda_je_j$. Dans $\det\mathrm{Gram}(e,e)$, l'opération $L_1\leftarrow L_1-\sum_{j\geq2}\lambda_jL_j$ puis $C_1\leftarrow C_1-\sum_{j\geq2}\lambda_jC_j$ ne change pas le déterminant (effet des opérations élémentaires, cours MPSI) et, par bilinéarité du produit scalaire, transforme la matrice en $\mathrm{Gram}\big((h,e_2,\dots,e_p),(h,e_2,\dots,e_p)\big)$. Comme $h\perp e_j$ pour $j\geq2$, cette matrice est diagonale par blocs :
$$\begin{pmatrix}\|h\|^2&0\\0&\mathrm{Gram}(e_2^p,e_2^p)\end{pmatrix},$$
et le déterminant d'une matrice triangulaire par blocs est le produit des déterminants des blocs diagonaux (cours MPSI). D'où $\mathrm{vol}_p(e)^2=\|h\|^2\,\mathrm{vol}_{p-1}(e_2^p)^2$ et, les deux membres étant positifs,
$$\boxed{\;\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\;\mathrm{vol}_{p-1}(e_2^p).\;}\qquad\square$$

[Figure : pour $p=2$, parallélogramme construit sur $e_1,e_2$ : l'aire vaut $\|e_2\|\times h$ où $h=\|\mathrm{pr}(e_1)\|$ est la hauteur issue de $e_1$ relativement à la base $\mathrm{Vect}(e_2)$ — interprétation « base × hauteur » du $p$-volume.]

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Attention : la famille $e$ n'est **pas supposée libre** ; l'argument par opérations élémentaires reste valable dans tous les cas (si $h=0$ ou si $e_2^p$ est liée, les deux membres sont nuls). Ne pas oublier la prise de racine carrée avec positivité des deux membres.

### Question 8.c

**Stratégie.** Inégalité de Hadamard : récurrence sur $p$ avec 8.b, en utilisant $\|\mathrm{pr}(e_1)\|\leq\|e_1\|$ (Pythagore). Le cas d'égalité se traite en exploitant la stricte positivité de tous les facteurs (famille libre).

**Rédaction.** Récurrence sur $p$.

*Initialisation $p=1$ :* $\mathrm{vol}_1(e_1)=\sqrt{\langle e_1,e_1\rangle}=\|e_1\|$ : il y a toujours égalité, et la condition « vecteurs deux à deux orthogonaux » est vide pour une famille à un élément.

*Hérédité.* Soit $p\geq2$ et $e$ libre. Par Pythagore ($e_1=h+w$, $h\perp w$) : $\|e_1\|^2=\|h\|^2+\|w\|^2$, donc $\|h\|=\|\mathrm{pr}(e_1)\|\leq\|e_1\|$, avec égalité si et seulement si $w=0$, i.e. $e_1\perp F$, i.e. $e_1\perp e_j$ pour tout $j\geq2$. La sous-famille $e_2^p$ d'une famille libre est libre ; par hypothèse de récurrence, $\mathrm{vol}_{p-1}(e_2^p)\leq\prod_{i=2}^p\|e_i\|$, avec égalité ssi $e_2,\dots,e_p$ sont deux à deux orthogonaux. Avec 8.b :
$$\mathrm{vol}_p(e)=\|\mathrm{pr}(e_1)\|\,\mathrm{vol}_{p-1}(e_2^p)\;\leq\;\prod_{i=1}^p\|e_i\|.$$

*Cas d'égalité.* Comme $e$ est libre, $\mathrm{vol}_p(e)=|\det M|>0$ (calcul de 7.c avec $M$ inversible), donc les deux facteurs $\|\mathrm{pr}(e_1)\|$ et $\mathrm{vol}_{p-1}(e_2^p)$ sont strictement positifs, de même que tous les $\|e_i\|$. Posons $a=\|\mathrm{pr}(e_1)\|\leq A=\|e_1\|$ et $b=\mathrm{vol}_{p-1}(e_2^p)\leq B=\prod_{i\geq2}\|e_i\|$, avec $a,b>0$. Si $ab=AB$, alors $ab\leq Ab\leq AB$ force $Ab=AB$, d'où $b=B$ (car $A>0$), puis $ab=Ab$ donne $a=A$ (car $b>0$). Donc l'égalité équivaut à : $e_1\perp e_j$ pour $j\geq2$ **et** $e_2,\dots,e_p$ deux à deux orthogonaux (hypothèse de récurrence), c'est-à-dire à l'orthogonalité deux à deux de $e$. La réciproque est claire : si $e$ est deux à deux orthogonale, $\mathrm{pr}(e_1)=e_1$ et l'hypothèse de récurrence donne l'égalité.
$$\boxed{\;\mathrm{vol}_p(e)\leq\prod_{i=1}^p\|e_i\|,\ \text{avec égalité ssi $e$ est deux à deux orthogonale.}\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). C'est l'inégalité de Hadamard. Le piège du cas d'égalité : un produit d'inégalités ne donne l'égalité terme à terme que si tous les facteurs sont **strictement positifs** — ce que garantit l'hypothèse de liberté, à invoquer explicitement.

### Question 9.a

**Stratégie.** C'est le calcul de 7.c : $\Omega_p(e)(e)=\det(M)^2$ avec $M={}^tP^e_b$.

**Rédaction.** La relation $e_j=\sum_i(P^e_b)_{ij}b_i$ se réécrit $e_i=\sum_jM_{ij}b_j$ avec $M={}^tP^e_b$. Le calcul mené à la question 7.c (qui s'applique : $b$ est une base orthonormée de $\mathrm{Vect}(e)$, de dimension $p$ car $e$ est libre) donne $\Omega_p(e)(e)=\det(M)^2=\det(P^e_b)^2$, puisque $\det({}^tP)=\det(P)$. D'où
$$\boxed{\;\mathrm{vol}_p(e)=\sqrt{\det(P^e_b)^2}=|\det(P^e_b)|.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Seule difficulté : la transposition entre la convention du sujet ($P^e_b$ en colonnes) et celle de 7.a ($M$ en lignes) — une erreur d'indices y est sans conséquence sur le résultat (valeur absolue), mais pas sur la note.

### Question 9.b

**Stratégie.** C'est la synthèse des Parties I et II. Cas dégénérés d'abord ($e$ ou $e'$ liée : membre de gauche nul). Cas libre : on factorise $\mathrm{Gram}(e,e')=M\,\mathrm{Gram}(b,b')\,{}^tM'$ via des bases orthonormées $b$ de $V=\mathrm{Vect}(e)$ et $b'$ de $V'=\mathrm{Vect}(e')$, puis on majore $|\det\mathrm{Gram}(b,b')|$ par $1$ grâce à la Partie I, en passant des bases orthonormées quelconques $b,b'$ aux familles $u,u'$ par des matrices orthogonales.

**Rédaction.** *Cas dégénérés.* Si $e$ est liée, $\Omega_p(e)=0$ (question 7.b) : le membre de gauche est nul et le membre de droite est positif (7.c). Si $e'$ est liée, $\Omega_p(e)(e')=\Omega_p(e')(e)=0$ par 6.b et 7.b. L'inégalité est acquise.

*Cas où $e$ et $e'$ sont libres.* Posons $V=\mathrm{Vect}(e)$, $V'=\mathrm{Vect}(e')$, de dimension $p$ : la Partie I s'applique et fournit les familles $u$ (base orthonormée de $V$, question 3.a) et $u'$ (base orthonormée de $V'$). Soient $b$, $b'$ des bases orthonormées quelconques de $V$, $V'$, et $M,M'$ définies par $e_i=\sum_jM_{ij}b_j$, $e'_i=\sum_jM'_{ij}b'_j$. Par bilinéarité :
$$\mathrm{Gram}(e,e')_{ij}=\sum_{k,l}M_{ik}M'_{jl}\langle b_k,b'_l\rangle=\big(M\,\mathrm{Gram}(b,b')\,{}^tM'\big)_{ij},$$
d'où $|\Omega_p(e)(e')|=|\det M|\,|\det M'|\,|\det\mathrm{Gram}(b,b')|=\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\,|\det\mathrm{Gram}(b,b')|$, en utilisant la question 9.a ($|\det M|=|\det P^e_b|=\mathrm{vol}_p(e)$, idem pour $e'$).

Il reste à montrer $|\det\mathrm{Gram}(b,b')|\leq1$. Comme $b$ et $u$ sont deux bases orthonormées de $V$, la matrice $Q$ définie par $b_i=\sum_jQ_{ij}u_j$ est orthogonale (matrice de changement de bases orthonormées, cours MPSI), donc $|\det Q|=1$ ; de même pour $Q'$ avec $b'$ et $u'$. Le même calcul que ci-dessus donne $\mathrm{Gram}(b,b')=Q\,\mathrm{Gram}(u,u')\,{}^tQ'$, d'où, par les questions 4.b et 4.c :
$$|\det\mathrm{Gram}(b,b')|=|\det\mathrm{Gram}(u,u')|=\prod_{k=1}^p\cos\theta_k\in[0,1].$$
Finalement :
$$\boxed{\;|\Omega_p(e)(e')|\leq\mathrm{vol}_p(e)\,\mathrm{vol}_p(e')\quad\text{pour tous }e,e'\in E^p.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Question charnière du problème. Deux écueils : (1) oublier les **cas liés**, pourtant exigés par l'énoncé « pour tous $e,e'\in E^p$ » ; (2) appliquer 4.c directement à $b,b'$ : la Partie I ne porte que sur les familles $u,u'$ *construites*, et le passage à des bases orthonormées quelconques exige l'argument des matrices orthogonales ($|\det Q|=1$).

---

## Partie III

### Question 10.a

**Stratégie.** Une forme $p$-linéaire alternée est déterminée par ses valeurs sur les $e_\alpha$, $\alpha\in\mathcal{I}_p$ (développement par multilinéarité, annulation sur les répétitions, tri par signature). On vérifie ensuite la relation de dualité $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$.

**Rédaction.** *Lemme (annulation sur les répétitions).* Si $f\in\mathscr{A}_p(F,G)$ et si $u\in F^p$ a deux composantes égales $u_i=u_j$ ($i\neq j$), alors pour la transposition $\tau=(i\;j)$ on a $u\cdot\tau=u$, donc $f(u)=f(u\cdot\tau)=\epsilon(\tau)f(u)=-f(u)$ et $f(u)=0$.

*Lemme de détermination.* Soit $\omega\in\mathscr{A}_p(E,\mathbb{R})$ telle que $\omega(e_\alpha)=0$ pour tout $\alpha\in\mathcal{I}_p$ ; montrons $\omega=0$. Soit $u=(u_1,\dots,u_p)\in E^p$, $u_j=\sum_{i=1}^da_{ij}e_i$. Par $p$-linéarité (sommes finies) :
$$\omega(u)=\sum_{(j_1,\dots,j_p)\in[\![1,d]\!]^p}a_{j_1,1}\cdots a_{j_p,p}\;\omega(e_{j_1},\dots,e_{j_p}).$$
Si deux indices $j_k$ coïncident, le terme est nul (premier lemme). Sinon, il existe une unique permutation $\sigma\in\mathfrak{S}_p$ triant $(j_1,\dots,j_p)$ en un élément $\alpha\in\mathcal{I}_p$, et $\omega(e_{j_1},\dots,e_{j_p})=\pm\,\omega(e_\alpha)=0$. Donc $\omega(u)=0$ pour tout $u$ : $\omega=0$.

*Relation de dualité.* Pour $\alpha=(i_1,\dots,i_p)$ et $\beta=(j_1,\dots,j_p)$ dans $\mathcal{I}_p$ :
$$\Omega_p(e_\alpha)(e_\beta)=\det\big(\langle e_{i_k},e_{j_l}\rangle\big)_{k,l}=\det\big(\delta_{i_k,j_l}\big)_{k,l}.$$
Si $\alpha=\beta$, c'est $\det I_p=1$. Si $\alpha\neq\beta$, comme $\alpha$ et $\beta$ sont strictement croissants de même longueur, ils diffèrent en tant qu'ensembles : il existe $k$ avec $i_k\notin\{j_1,\dots,j_p\}$, et la ligne $k$ est nulle, d'où déterminant nul. Donc $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$.

*Conclusion.* Posons $\tilde\omega=\sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha)\in\mathscr{A}_p(E,\mathbb{R})$ (espace vectoriel, cf. 6.c). Pour tout $\beta\in\mathcal{I}_p$ : $\tilde\omega(e_\beta)=\sum_\alpha\omega(e_\alpha)\delta_{\alpha\beta}=\omega(e_\beta)$. Le lemme de détermination appliqué à $\omega-\tilde\omega$ donne
$$\boxed{\;\omega=\sum_{\alpha\in\mathcal{I}_p}\omega(e_\alpha)\,\Omega_p(e_\alpha).\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Trois étapes à rédiger toutes les trois : l'annulation sur les répétitions (qui découle de la définition « antisymétrique » du sujet et utilise $2\neq0$ dans $\mathbb{R}$), le lemme de détermination, et la dualité $\Omega_p(e_\alpha)(e_\beta)=\delta_{\alpha\beta}$, où l'argument « ligne nulle » repose sur la stricte croissance des multi-indices.

### Question 10.b

**Stratégie.** La formule (1) est visiblement bilinéaire symétrique positive ; le caractère défini vient de 10.a. La dualité de 10.a fait des $\Omega_p(e_\alpha)$ une famille orthonormée génératrice.

**Rédaction.** L'application $(\omega,\omega')\mapsto\sum_\alpha\omega(e_\alpha)\omega'(e_\alpha)$ est bilinéaire (linéarité de l'évaluation $\omega\mapsto\omega(e_\alpha)$) et symétrique. Elle est positive : $\langle\omega,\omega\rangle=\sum_\alpha\omega(e_\alpha)^2\geq0$. Elle est définie : si $\langle\omega,\omega\rangle=0$ alors $\omega(e_\alpha)=0$ pour tout $\alpha$, et la question 10.a donne $\omega=0$. C'est donc un **produit scalaire** sur $\mathscr{A}_p(E,\mathbb{R})$.

Par 10.a, la famille $(\Omega_p(e_\alpha))_{\alpha\in\mathcal{I}_p}$ engendre $\mathscr{A}_p(E,\mathbb{R})$. De plus, par la relation de dualité de 10.a :
$$\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle=\sum_{\gamma\in\mathcal{I}_p}\delta_{\alpha\gamma}\delta_{\beta\gamma}=\delta_{\alpha\beta} :$$
la famille est orthonormée, donc libre, donc c'est une **base orthonormée** de $\mathscr{A}_p(E,\mathbb{R})$. Enfin $|\mathcal{I}_p|$ est le nombre de parties à $p$ éléments de $[\![1,d]\!]$ :
$$\boxed{\;\dim\mathscr{A}_p(E,\mathbb{R})=\binom{d}{p}.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Le seul point non routinier est le caractère **défini**, qui est exactement la force de 10.a ; ne pas oublier de conclure sur la dimension, demandée par l'énoncé.

### Question 10.c

**Stratégie.** Pour $p=d-1$, $\mathcal{I}_{d-1}$ est en bijection avec $[\![1,d]\!]$ (un indice omis). L'application linéaire envoyant la base orthonormée $(e_j)$ de $E$ sur la base orthonormée $(\Omega_{d-1}(e_{\hat\jmath}))$ de $\mathscr{A}_{d-1}(E,\mathbb{R})$ est une isométrie.

**Rédaction.** (Ici $p=d-1\geq1$, donc $d\geq2$.) Pour $j\in[\![1,d]\!]$, notons $\hat\jmath=(1,\dots,j-1,j+1,\dots,d)\in\mathcal{I}_{d-1}$ : l'application $j\mapsto\hat\jmath$ est une bijection de $[\![1,d]\!]$ sur $\mathcal{I}_{d-1}$. Définissons $\varphi:E\to\mathscr{A}_{d-1}(E,\mathbb{R})$ comme l'unique application linéaire telle que $\varphi(e_j)=\Omega_{d-1}(e_{\hat\jmath})$ pour tout $j$ (définition sur une base).

Par la question 10.b, $(\Omega_{d-1}(e_{\hat\jmath}))_{1\leq j\leq d}$ est une base orthonormée de $\mathscr{A}_{d-1}(E,\mathbb{R})$. Montrons que $\varphi$ conserve le produit scalaire : pour $x=\sum_jx_je_j$ et $y=\sum_jy_je_j$,
$$\langle\varphi(x),\varphi(y)\rangle=\sum_{j,k}x_jy_k\,\big\langle\Omega_{d-1}(e_{\hat\jmath}),\Omega_{d-1}(e_{\hat k})\big\rangle=\sum_{j}x_jy_j=\langle x,y\rangle.$$
En particulier $\varphi$ conserve la norme, donc est injective ; comme $\dim\mathscr{A}_{d-1}(E,\mathbb{R})=\binom{d}{d-1}=d=\dim E$, $\varphi$ est bijective. **$\varphi$ est une isométrie (linéaire, bijective, conservant le produit scalaire) entre $E$ et $\mathscr{A}_{d-1}(E,\mathbb{R})$.** $\square$

*Remarque.* On peut décrire une telle isométrie de façon plus intrinsèque (au signe près sur chaque vecteur de base) : $x\mapsto\big[(u_1,\dots,u_{d-1})\mapsto\det_e(u_1,\dots,u_{d-1},x)\big]$, qui envoie $e_j$ sur $(-1)^{d-j}\Omega_{d-1}(e_{\hat\jmath})$ ; les signes ne modifient pas l'orthonormalité de la base image.

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). La construction « base orthonormée sur base orthonormée » est la plus économique ; la conservation du produit scalaire doit être *vérifiée par bilinéarité* et non simplement affirmée (la caractérisation du cours porte sur les isométries d'un même espace).

### Question 11

**Stratégie.** Décomposer $\Omega_p(u)$ dans la base $(\Omega_p(e_\alpha))$ via 10.a, évaluer en $v$, et utiliser la symétrie 6.b.

**Rédaction.** La question 10.a appliquée à $\omega=\Omega_p(u)\in\mathscr{A}_p(E,\mathbb{R})$ (question 6.a) donne $\Omega_p(u)=\sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(e_\alpha)$. En évaluant en $v$ puis en utilisant la question 6.b ($\Omega_p(e_\alpha)(v)=\Omega_p(v)(e_\alpha)$) :
$$\Omega_p(u)(v)=\sum_{\alpha\in\mathcal{I}_p}\Omega_p(u)(e_\alpha)\,\Omega_p(v)(e_\alpha)=\langle\Omega_p(u),\Omega_p(v)\rangle.$$
$$\boxed{\;\Omega_p(u)(v)=\langle\Omega_p(u),\Omega_p(v)\rangle\quad\text{pour tous }u,v\in E^p.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Quatre lignes, mais c'est l'identité maîtresse de la fin du problème (14.a, 12) : formule dite *de Cauchy-Binet* sous forme intrinsèque.

### Question 12

**Stratégie.** Les démonstrations de 10.a, 10.b et 11 n'utilisent que le caractère orthonormé de la base : elles valent pour toute autre base orthonormée $f$. Sur la famille génératrice $(\Omega_p(u))_{u\in E^p}$, les deux produits scalaires coïncident avec $(u,v)\mapsto\det\mathrm{Gram}(u,v)$, qui ne dépend que du produit scalaire de $E$ ; on conclut par bilinéarité.

**Rédaction.** Soit $f=(f_1,\dots,f_d)$ une autre base orthonormée de $E$ et $\langle\cdot,\cdot\rangle_f$ le produit défini par la formule (1) relative à $f$. Les preuves des questions 10.a et 11 n'ont utilisé de la base $e$ que son caractère orthonormé : la question 11 vaut donc aussi pour $f$, soit, pour tous $u,v\in E^p$ :
$$\langle\Omega_p(u),\Omega_p(v)\rangle_e=\Omega_p(u)(v)=\langle\Omega_p(u),\Omega_p(v)\rangle_f. \tag{$\ast$}$$
Soient maintenant $\omega,\omega'\in\mathscr{A}_p(E,\mathbb{R})$ quelconques. Par la question 10.a, $\omega=\sum_\alpha\lambda_\alpha\Omega_p(e_\alpha)$ et $\omega'=\sum_\beta\mu_\beta\Omega_p(e_\beta)$ (avec $\lambda_\alpha=\omega(e_\alpha)$, $\mu_\beta=\omega'(e_\beta)$) — décomposition qui est une identité dans l'espace vectoriel $\mathscr{A}_p(E,\mathbb{R})$, indépendante de tout produit scalaire. Par bilinéarité des deux formes et $(\ast)$ appliqué aux couples $(e_\alpha,e_\beta)$ :
$$\langle\omega,\omega'\rangle_f=\sum_{\alpha,\beta}\lambda_\alpha\mu_\beta\,\langle\Omega_p(e_\alpha),\Omega_p(e_\beta)\rangle_f=\sum_{\alpha,\beta}\lambda_\alpha\mu_\beta\,\Omega_p(e_\alpha)(e_\beta)=\langle\omega,\omega'\rangle_e.$$
Les deux produits scalaires coïncident, et leur valeur commune sur les générateurs, $\langle\Omega_p(u),\Omega_p(v)\rangle=\det\mathrm{Gram}(u,v)$, ne fait intervenir que le produit scalaire de $E$ :
$$\boxed{\;\text{le produit scalaire (1) ne dépend pas du choix de la base orthonormée }e.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Le réflexe correct est de remarquer que 11 vaut *pour toute* base orthonormée — il faut le **dire**, en signalant que ses prémisses (10.a) ne dépendent que de l'orthonormalité. Conclure par bilinéarité sur une famille génératrice est la règle des « égalités de formes bilinéaires ».

---

## Partie IV

### Question 13.a

**Stratégie.** $(\Leftarrow)$ est 7.a avec une matrice de passage inversible. $(\Rightarrow)$ par contraposée : si $V\neq V'$, on fabrique une famille test $v$ annulant $\Omega_p(e')$ mais pas $\Omega_p(e)$, en partant d'un vecteur $v_1\in V'^\perp\setminus V^\perp$ (qui existe car l'orthogonal renverse les inclusions).

**Rédaction.** Notons $V=\mathrm{Vect}(e)$, $V'=\mathrm{Vect}(e')$ ; $e$ et $e'$ étant libres de cardinal $p$, ce sont des bases de $V$ et $V'$, et $\Omega_p(e)\neq0$, $\Omega_p(e')\neq0$ (question 7.b).

$(\Leftarrow)$ Si $V=V'$ : $e$ et $e'$ sont deux bases de $V$, donc $e'_i=\sum_jM_{ij}e_j$ avec $M$ inversible (transposée de la matrice de passage). Par 7.a, $\Omega_p(e')=\det(M)\,\Omega_p(e)$ avec $\det(M)\neq0$ : les deux formes sont colinéaires.

$(\Rightarrow$ par contraposée$)$ Supposons $V\neq V'$. Comme $\dim V=\dim V'=p$, on a $V\subseteq V'\iff V=V'$ ; donc $V\not\subseteq V'$, et en passant aux orthogonaux (l'orthogonal renverse les inclusions et $(V^\perp)^\perp=V$ en dimension finie) : $V'^\perp\not\subseteq V^\perp$. Choisissons $v_1\in V'^\perp\setminus V^\perp$.

— D'une part, pour toute famille $(w_2,\dots,w_p)\in E^{p-1}$, la première colonne de $\mathrm{Gram}(e',(v_1,w_2,\dots,w_p))$ est nulle (car $e'_i\in V'$ et $v_1\perp V'$), donc $\Omega_p(e')(v_1,w_2,\dots,w_p)=0$.

— D'autre part, soit $\pi_V$ la projection orthogonale sur $V$ : $\pi_V(v_1)\neq0$ car $v_1\notin V^\perp$. Par le théorème de la base incomplète, complétons $\pi_V(v_1)$ en une base $(\pi_V(v_1),w_2,\dots,w_p)$ de $V$. Posons $v=(v_1,w_2,\dots,w_p)$. Comme $e_i\in V$ et $v_1-\pi_V(v_1)\perp V$, on a $\langle e_i,v_1\rangle=\langle e_i,\pi_V(v_1)\rangle$, donc $\Omega_p(e)(v)=\Omega_p(e)\big(\pi_V(v_1),w_2,\dots,w_p\big)$. Or, en développant la forme alternée $\Omega_p(e)$ par multilinéarité (comme en 7.a, côté second argument) : si $(\pi_V(v_1),w_2,\dots,w_p)$ a pour matrice de coordonnées $N$ (inversible) dans la base $e$ de $V$, alors $\Omega_p(e)\big(\pi_V(v_1),w_2,\dots,w_p\big)=\det(N)\,\Omega_p(e)(e)=\det(N)\,\mathrm{vol}_p(e)^2\neq0$ (7.c, $e$ libre).

S'il existait $\lambda$ avec $\Omega_p(e')=\lambda\,\Omega_p(e)$, alors $\lambda\neq0$ (car $\Omega_p(e')\neq0$) et $0=\Omega_p(e')(v)=\lambda\,\Omega_p(e)(v)\neq0$ : contradiction ; le cas symétrique $\Omega_p(e)=\mu\,\Omega_p(e')$ se traite de même. Donc $\Omega_p(e)$ et $\Omega_p(e')$ ne sont pas colinéaires.
$$\boxed{\;\Omega_p(e)\ \text{et}\ \Omega_p(e')\ \text{colinéaires}\iff\mathrm{Vect}(e)=\mathrm{Vect}(e').\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). C'est la question la plus inventive de la Partie IV. L'argument clé du sens direct est l'existence de $v_1\in V'^\perp\setminus V^\perp$, qu'il faut justifier par le renversement des inclusions par orthogonalité (et non par un dessin) ; ne pas oublier de vérifier $\Omega_p(e)(v)\neq0$, ce qui passe par la projection orthogonale et la multilinéarité.

### Question 13.b

**Stratégie.** Existence : toute orientation $C$ contient une base orthonormée $b$ (quitte à changer $b_1$ en $-b_1$) ; on pose $\Psi(V,C)=\Omega_p(b)$ et on vérifie la formule via 7.a et 9.a, le déterminant de passage étant *positif* dans la classe. Unicité : évaluer la relation sur $b$.

**Rédaction.** *Existence d'une base orthonormée dans $C$.* Soit $b^0$ une base orthonormée de $V$ (Gram-Schmidt). Si $b^0\in C$, posons $b=b^0$. Sinon, $b^1=(-b^0_1,b^0_2,\dots,b^0_p)$ est une base orthonormée de $V$ avec $\det_{b^0}(b^1)=-1<0$ : $b^1$ n'est pas dans la classe de $b^0$, donc (les deux classes formant une partition) $b^1\in C$ ; posons $b=b^1$.

*Existence de $\Psi(V,C)$.* Posons $\Psi(V,C)=\Omega_p(b)$. Soit $e\in C$ : c'est une base de $V$ avec $\det_b(e)>0$ (relation d'équivalence, $e$ et $b$ dans la même classe). Écrivons $e_i=\sum_jM_{ij}b_j$, soit $M={}^tP^e_b$ : $\det M=\det P^e_b=\det_b(e)>0$. Par la question 7.a, $\Omega_p(e)=\det(M)\,\Omega_p(b)$, et par la question 9.a, $\mathrm{vol}_p(e)=|\det P^e_b|=\det M$. D'où $\Omega_p(e)=\mathrm{vol}_p(e)\,\Omega_p(b)=\mathrm{vol}_p(e)\,\Psi(V,C)$.

*Unicité.* Si $\Psi_1$ et $\Psi_2$ conviennent, on évalue la relation en $e=b\in C$ : $\Omega_p(b)=\mathrm{vol}_p(b)\,\Psi_i=\Psi_i$ ($\mathrm{vol}_p(b)=1$, question 8.a), donc $\Psi_1=\Psi_2=\Omega_p(b)$. $\square$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Deux points sensibles : justifier qu'une orientation contient une base **orthonormée** (le changement de signe d'un vecteur change de classe), et le fait que $\det M=\mathrm{vol}_p(e)$ *sans valeur absolue* précisément parce que $e\in C$ — c'est là que l'orientation intervient.

### Question 14.a

**Stratégie.** Norme $1$ via la question 11. Injectivité : $\Psi(V,C)=\Psi(V',C')$ donne des $\Omega_p$ colinéaires (égaux), donc $V=V'$ par 13.a ; puis le déterminant de passage vaut $1>0$, donc $C=C'$.

**Rédaction.** *Image dans la sphère unité.* $\Psi(V,C)=\Omega_p(b)$ pour une base orthonormée $b\in C$ (question 13.b). Par la question 11 puis 8.a :
$$\|\Omega_p(b)\|^2=\langle\Omega_p(b),\Omega_p(b)\rangle=\Omega_p(b)(b)=\det\mathrm{Gram}(b,b)=1.$$

*Injectivité.* Supposons $\Psi(V,C)=\Psi(V',C')$, i.e. $\Omega_p(b)=\Omega_p(b')$ pour des bases orthonormées $b\in C$, $b'\in C'$. Ces deux formes, égales et non nulles, sont colinéaires : la question 13.a (familles libres de cardinal $p$) donne $V=\mathrm{Vect}(b)=\mathrm{Vect}(b')=V'$. Alors $b'_i=\sum_jM_{ij}b_j$ avec $M$ inversible et, par 7.a, $\Omega_p(b')=\det(M)\,\Omega_p(b)$ ; comme $\Omega_p(b')=\Omega_p(b)\neq0$, $\det M=1>0$, soit $\det_b(b')>0$ : $b$ et $b'$ sont dans la même classe d'orientation, donc $C=C'$. Ainsi $(V,C)=(V',C')$ :
$$\boxed{\;\Psi\ \text{est une injection de }\widetilde{\mathrm{Gr}}(p,E)\ \text{dans la sphère unité de }\mathscr{A}_p(E,\mathbb{R}).\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). L'injectivité se décompose en deux étages — égalité des sous-espaces (13.a), puis égalité des orientations (signe du déterminant de passage) — qu'il faut bien séparer.

### Question 14.b

**Stratégie.** On écrit l'image comme $\Omega_p(K)$ où $K$ est l'ensemble (compact) des familles orthonormées de $p$ vecteurs de $E$, et on invoque la continuité de $\Omega_p$ (multilinéaire en dimension finie) et l'image continue d'un compact.

**Rédaction.** Posons $K=\{b\in E^p\mid\langle b_i,b_j\rangle=\delta_{ij}\ \forall i,j\}$, l'ensemble des familles orthonormées à $p$ éléments de $E$ (non vide car $p\leq d$).

*$K$ est compact.* $E^p$ est de dimension finie. $K$ est borné : $\|b_i\|=1$ pour tout $i$. $K$ est fermé : c'est l'image réciproque du fermé $\{(\delta_{ij})\}$ par l'application continue $b\mapsto(\langle b_i,b_j\rangle)_{i,j}$ (chaque composante est bilinéaire en dimension finie, donc continue). Fermé borné en dimension finie : **compact** (cours MP).

*$\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(K)$, par double inclusion.* $(\subseteq)$ Tout $\Psi(V,C)$ s'écrit $\Omega_p(b)$ avec $b\in C\cap K$ (question 13.b). $(\supseteq)$ Soit $b\in K$ ; posons $V=\mathrm{Vect}(b)$ (dimension $p$) et $C$ la classe d'orientation de $b$ : par 13.b et 8.a, $\Psi(V,C)=\mathrm{vol}_p(b)^{-1}\Omega_p(b)=\Omega_p(b)$.

*Conclusion.* L'application $\Omega_p:E^p\to\mathscr{A}_p(E,\mathbb{R})$ est $p$-linéaire (question 6.c) entre espaces de dimension finie, donc continue (cours MP : continuité des applications multilinéaires en dimension finie). Par le théorème « l'image d'une partie compacte par une application continue est compacte »,
$$\boxed{\;\Psi(\widetilde{\mathrm{Gr}}(p,E))=\Omega_p(K)\ \text{est une partie compacte de }\mathscr{A}_p(E,\mathbb{R}).\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). L'identification $\Psi(\widetilde{\mathrm{Gr}})=\Omega_p(K)$ doit être prouvée **par double inclusion** ; tenter de montrer directement que l'image est fermée (par suites) est nettement plus laborieux.

### Question 15

**Stratégie.** Équivalence par double implication. Si $p=d$ : l'image est une paire $\{\pm\omega_0\}$, non connexe par arcs (théorème des valeurs intermédiaires). Si $p\leq d-1$ : on relie deux points quelconques de l'image par concaténation de trois chemins de familles orthonormées — deux « demi-tours » du premier vecteur à travers une direction de $V^\perp$ (possibles car $p<d$) pour ajuster les orientations, et la rotation simultanée $u_k\rightsquigarrow u'_k$ dans les plans deux à deux orthogonaux $W_k$ fournis par la question 3.d.

**Rédaction.**

**Cas $p=d$ : l'image n'est pas connexe par arcs.** Le seul sous-espace de dimension $d$ est $E$, muni de ses deux orientations : $\widetilde{\mathrm{Gr}}(d,E)=\{(E,C_1),(E,C_2)\}$. Si $b\in C_1$ et $b'\in C_2$ sont des bases orthonormées, $\Omega_d(b')=\det(M)\Omega_d(b)$ avec $M$ orthogonale (changement de bases orthonormées de $E$) et $\det M<0$ (classes opposées), donc $\det M=-1$ : l'image est $\{\omega_0,-\omega_0\}$ avec $\omega_0=\Omega_d(b)$ de norme $1$ (question 14.a), donc $\omega_0\neq-\omega_0$. Supposons qu'il existe un chemin continu $\gamma:[0,1]\to\{\omega_0,-\omega_0\}$ avec $\gamma(0)=\omega_0$, $\gamma(1)=-\omega_0$. La fonction $g=\langle\gamma(\cdot),\omega_0\rangle$ est continue sur $[0,1]$ (composée de $\gamma$ et d'une forme linéaire sur un espace de dimension finie, continue), à valeurs dans $\{1,-1\}$, avec $g(0)=1$ et $g(1)=-1$ : par le **théorème des valeurs intermédiaires**, $g$ s'annulerait, ce qui est exclu. Donc $\Psi(\widetilde{\mathrm{Gr}}(d,E))$ n'est pas connexe par arcs.

**Cas $p\leq d-1$ : l'image est connexe par arcs.** Rappelons (question 14.b) que l'image est $\Omega_p(K)$ et que $\Omega_p$ est continue. Notons que la relation « être joints par un chemin continu dans une partie $A$ » est une relation d'équivalence (cours MP) : il suffit donc d'exhiber des chemins élémentaires et de conclure par transitivité.

*Chemin 1 (changement d'orientation à $V$ fixé).* Soient $b\in K$, $V=\mathrm{Vect}(b)$. Comme $\dim V=p\leq d-1$, $V^\perp\neq\{0\}$ : choisissons $z\in V^\perp$ unitaire. Posons, pour $t\in[0,1]$,
$$\gamma_1(t)=\big(\cos(\pi t)\,b_1+\sin(\pi t)\,z,\;b_2,\dots,b_p\big).$$
Comme $b_1\perp z$, $\|\cos(\pi t)b_1+\sin(\pi t)z\|=1$, et ce vecteur est orthogonal à $b_2,\dots,b_p$ (qui sont orthogonaux à $b_1$ et à $z\in V^\perp$) : $\gamma_1(t)\in K$ pour tout $t$, $\gamma_1$ est continue, $\gamma_1(0)=b$ et $\gamma_1(1)=(-b_1,b_2,\dots,b_p)$. Donc $\Omega_p(b)$ et $\Omega_p(-b_1,b_2,\dots,b_p)=-\Omega_p(b)$ sont joints par le chemin continu $\Omega_p\circ\gamma_1$ dans $\Omega_p(K)$.

*Chemin 2 (d'un sous-espace à un autre).* Soient $V,V'$ deux sous-espaces de dimension $p$, et $u,u'$ les familles de la Partie I : bases orthonormées de $V$ et $V'$ (question 3.a), avec $\langle u_k,u'_k\rangle=\cos\theta_k$, $\theta_k\in[0,\pi/2]$ (question 4.a), et les plans $W_k=\mathrm{Vect}(u_k,u'_k)$ deux à deux orthogonaux (question 3.d). Pour chaque $k$ : si $\theta_k=0$, on a $u'_k=u_k$ (cas d'égalité de Cauchy-Schwarz) et on pose $u_k(t)=u_k$ ; si $\theta_k\in\;]0,\pi/2]$, le vecteur $w_k=\dfrac{u'_k-\cos\theta_k\,u_k}{\sin\theta_k}\in W_k$ est unitaire et orthogonal à $u_k$ (calcul direct : $\|u'_k-\cos\theta_k u_k\|^2=1-\cos^2\theta_k=\sin^2\theta_k$), et on pose
$$u_k(t)=\cos(t\theta_k)\,u_k+\sin(t\theta_k)\,w_k\in W_k,\qquad t\in[0,1].$$
Alors $u_k(0)=u_k$, $u_k(1)=\cos\theta_k u_k+\sin\theta_k w_k=u'_k$, $\|u_k(t)\|=1$, et pour $k\neq l$, $\langle u_k(t),u_l(t)\rangle=0$ puisque $u_k(t)\in W_k\perp W_l\ni u_l(t)$ (question 3.d). Donc $\gamma_2:t\mapsto(u_1(t),\dots,u_p(t))$ est un chemin continu **dans $K$** de $u$ vers $u'$, et $\Omega_p\circ\gamma_2$ joint $\Omega_p(u)$ à $\Omega_p(u')$ dans $\Omega_p(K)$.

*Conclusion.* Soient deux points quelconques de l'image, $\Psi(V,C)=\Omega_p(b)$ et $\Psi(V',C')=\Omega_p(b')$ avec $b\in C$, $b'\in C'$ orthonormées. Le chemin 1 permet de joindre $\Omega_p(b)$ à $\Omega_p(u)$ : en effet $\Omega_p(b)=\pm\Omega_p(u)$ (les deux formes sont colinéaires par 13.a, de même norme $1$), et si le signe est $-$, on passe par $(-u_1,u_2,\dots,u_p)$ dont l'image par $\Omega_p$ est $-\Omega_p(u)=\Omega_p(b)$, jointe à $\Omega_p(u)$ par le chemin 1. De même, $\Omega_p(b')$ est joint à $\Omega_p(u')$. Enfin le chemin 2 joint $\Omega_p(u)$ à $\Omega_p(u')$. Par transitivité de la relation « être joints par un chemin », $\Psi(V,C)$ et $\Psi(V',C')$ sont joints par un chemin continu dans $\Omega_p(K)=\Psi(\widetilde{\mathrm{Gr}}(p,E))$.

$$\boxed{\;\Psi(\widetilde{\mathrm{Gr}}(p,E))\ \text{est connexe par arcs si et seulement si }p\leq d-1.\;}\qquad\square$$

**Commentaire du correcteur.** Le rapport ne commente pas cette question (rapport non fourni au dossier). Question de synthèse, la plus longue du sujet. Points de vigilance : (1) le cas $p=d$ doit être traité **séparément et complètement** (deux points distincts + impossibilité d'un chemin via le TVI — affirmer qu'« un ensemble fini n'est pas connexe par arcs » sans argument est insuffisant) ; (2) le chemin 1 utilise de façon **essentielle** l'hypothèse $p\leq d-1$ ($V^\perp\neq\{0\}$) : c'est exactement là que l'équivalence se joue ; (3) la vérification que les chemins restent **dans $K$** (normes, orthogonalités via 3.d) est le cœur de la preuve et ne doit pas être escamotée ; (4) la concaténation des chemins se justifie proprement par la relation d'équivalence du cours, sans recollement explicite.