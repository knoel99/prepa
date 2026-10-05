# X-ENS – Mathématiques A – Filière MP – 2026

Corrigé rédigé : normes subordonnées, inégalité de Von Neumann,
rayon numérique et conjecture de Crouzeix

Corrigé exemplaire

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le sujet mesure la distance entre une matrice $A$ et les polynômes qu'on
lui applique, à travers la norme subordonnée $\vert\vert\vert \cdot \vert\vert\vert$. La partie **A** établit un principe du maximum
polynomial via une matrice unitaire compagnon. La partie **B** en tire l'inégalité de Von Neumann :
pour une contraction, $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}$, obtenue par une dilatation unitaire par blocs. La partie **C**
introduit le Hausdorffien $\mathcal{H}(A)$ et le rayon numérique $r(A)$, et démontre la sous-multiplicativité des
puissances $r(A^{k}) \leq r(A)^{k}$. La partie **D** assemble le tout vers la conjecture de Crouzeix $\vert\vert\vert p(A)\vert\vert\vert \leq$
$2\Vert p\Vert_{\mathcal{H}(A)}$.

**Comment lire ce document.** L'énoncé demande de « traiter des portions substantielles » plutôt
qu'un « grappillage » de points, et les rapports des sessions antérieures sont constants sur ce point :
« la stratégie consistant à survoler le sujet en ne répondant qu'aux questions les plus simples ne peut
pas aboutir à une note correcte » (2023, 2024, 2025). On ne trouvera donc ici aucune cartographie
des questions rentables : les trente-quatre questions sont traitées dans l'ordre et intégralement. Les
questions les plus techniques (Q9, Q13, Q16, Q23, Q26b–c, Q29, Q30) sont signalées comme telles
au fil du texte, non pour les sélectionner mais pour indiquer où le raisonnement demande le plus
de soin. On veillera partout à invoquer nommément les outils autorisés (théorème de réduction du
préambule, Cauchy-Schwarz, identité $\langle Ax\vert y\rangle = \langle x\vert A^{\ast}y\rangle$), et à démontrer tout résultat extérieur au
programme avant de s'en servir.
## Préliminaires

**Question 1**

**Stratégie.** La sphère unité de $\mathbb{C}^{n}$ est compacte en dimension finie ; on applique le théorème des
bornes atteintes à une fonction continue.

**Rédaction.** L'application $f : x \mapsto \Vert Ax\Vert$ est continue sur $\mathbb{C}^{n}$ (composée de l'application linéaire
$x \mapsto Ax$, continue en dimension finie, et de la norme $\Vert\cdot\Vert$, continue). La sphère $S = \{x \in \mathbb{C}^{n} : \Vert x\Vert =$
$1\}$ est fermée et bornée dans l'espace de dimension finie $\mathbb{C}^{n}$, donc compacte, et non vide car $n \geq 1$.
D'après le théorème des bornes atteintes, $f$ y atteint sa borne supérieure : $\vert\vert\vert A\vert\vert\vert = sup_{\Vert x\Vert=1} \Vert Ax\Vert$
existe (est finie) et est un maximum.
Pour $x /= 0$, en posant $x\hat = x/\Vert x\Vert$ (licite car $\Vert x\Vert /= 0$) on a $\Vert x\hat\Vert = 1$ et $\frac{\Vert Ax\Vert}{\Vert x\Vert} = \Vert Ax\hat\Vert$ par

$\bigl\{ \bigr\}$
homogénéité de la norme. Ainsi $\frac{\Vert Ax\Vert}{\Vert x\Vert} : x /= 0 = \{\Vert Ax\hat\Vert : \Vert x\hat\Vert = 1\}$, d'où

$\vert\vert\vert A\vert\vert\vert = m_{x/=}a_{0}x \frac{\Vert Ax\Vert}{\Vert x\Vert}$

le maximum étant atteint. $\square$

Piège à éviter : écrire « sup » sans justifier qu'il s'agit d'un maximum, ou omettre la compacité
de $S$ (essentielle : elle échoue en dimension infinie). On retiendra $\Vert Ax\Vert \leq \vert\vert\vert A\vert\vert\vert\Vert x\Vert$ pour tout $x$,
utilisé partout ensuite.

**Question 2**

**Stratégie.** Majoration coordonnée par coordonnée, puis exhibition d'un vecteur réalisant l'égalité.

**Rédaction.** Soit $D = diag(\lambda_{1},...,\lambda_{n})$. Pour $x = (x_{i})$, $\Vert Dx\Vert^{2} = \sum_{i=1}^{n} \vert\lambda_{i}\vert^{2}\vert x_{i}\vert^{2} \leq$
$\bigl(max_{i} \vert\lambda_{i}\vert^{2}\bigr)\sum_{i} \vert x_{i}\vert^{2} = \bigl(max_{i} \vert\lambda_{i}\vert\bigr)^{2}\Vert x\Vert^{2}$, donc $\vert\vert\vert D\vert\vert\vert \leq max_{i} \vert\lambda_{i}\vert$. Soit $i_{0}$ tel que $\vert\lambda_{i0}\vert = max_{i} \vert\lambda_{i}\vert$ ;
alors $\Vert De_{i0}\Vert = \vert\lambda_{i0}\vert = max_{i} \vert\lambda_{i}\vert$ avec $\Vert e \Vert = 1$, d'où l'égalité :
$\frac{i0}{\vert\vert\vert diag(\lambda_{1},...,\lambda_{n})\vert\vert\vert = max \vert\lambda_{i}\vert .}$

$1\leq i\leq n$
$\square$

**Commentaire du correcteur.** Question de cours ; ne pas oublier de vérifier l'égalité (sans elle
on n'a qu'une majoration).

**Question 3**

**Stratégie.** Enchaîner deux fois l'inégalité $\Vert Mx\Vert \leq \vert\vert\vert M\vert\vert\vert\Vert x\Vert$.

**Rédaction.** Pour tout $x$, $\Vert ABx\Vert \leq \vert\vert\vert A\vert\vert\vert\Vert Bx\Vert \leq \vert\vert\vert A\vert\vert\vert\vert\vert\vert B\vert\vert\vert\Vert x\Vert$ (deux applications de Q1). En
prenant le sup sur $\Vert x\Vert = 1$ :
$\vert\vert\vert AB\vert\vert\vert \leq \vert\vert\vert A\vert\vert\vert \cdot \vert\vert\vert B\vert\vert\vert .$
$\square$

**Commentaire du correcteur.** Sous-multiplicativité standard des normes d'opérateur.

**Question 4**

**Stratégie.** Utiliser $\Vert Ux\Vert = \Vert x\Vert$ (caractérisation autorisée de l'unitarité) et le fait que $U$ permute
la sphère unité.

**Rédaction.** Pour $U$ unitaire, on a $\Vert Ux\Vert = \Vert x\Vert$ pour tout $x$ (fait admis). Donc $\vert\vert\vert U\vert\vert\vert =$
$sup_{\Vert x\Vert=1} \Vert Ux\Vert = sup_{\Vert x\Vert=1} 1 = 1$.
Pour $A \in \mathcal{M}_{n}(\mathbb{C})$, $\vert\vert\vert UA\vert\vert\vert = sup_{\Vert x\Vert=1} \Vert UAx\Vert = sup_{\Vert x\Vert=1} \Vert Ax\Vert = \vert\vert\vert A\vert\vert\vert$, car $\Vert Uy\Vert = \Vert y\Vert$ appliqué
à $y = Ax$. Ensuite, l'application $x \mapsto Ux$ est une bijection de $S$ sur $S$ (elle préserve la norme et $U$
est inversible). En posant $y = Ux$,

$\vert\vert\vert AU\vert\vert\vert = sup \Vert AUx\Vert = sup \Vert Ay\Vert = \vert\vert\vert A\vert\vert\vert.$
$\Vert \Vert \Vert y\Vert=1$
$\frac{x =1}{\vert\vert\vert U\vert\vert\vert = 1 et \vert\vert\vert UA\vert\vert\vert = \vert\vert\vert AU\vert\vert\vert = \vert\vert\vert A\vert\vert\vert .}$
D'où $\square$

**Commentaire du correcteur.** Pour $\vert\vert\vert AU\vert\vert\vert$, on justifie bien le changement de variable par la
surjectivité de $U$ sur la sphère.

**Question 5**

**Stratégie.** Écrire $p(A) = P p(D)P^{-1}$, calculer $\vert\vert\vert p(D)\vert\vert\vert$ par Q2 ; la majoration vient de la sousmultiplicativité (Q3), la minoration de l'inégalité $\vert\vert\vert M\vert\vert\vert \geq \rho(M)$.

**Rédaction.** Comme $A = PDP^{-1}$ avec $D = diag(\lambda_{1},...,\lambda_{n})$ et $\sigma(A) = \{\lambda_{i}\}$, on a $p(A) =$
$P p(D)P^{-1}$ et $p(D) = diag(p(\lambda_{1}),...,p(\lambda_{n}))$. Par Q2, $\vert\vert\vert p(D)\vert\vert\vert = max_{i} \vert p(\lambda_{i})\vert = \Vert p\Vert_{\sigma(A)}$.
Majoration. Par Q3, $\vert\vert\vert p(A)\vert\vert\vert \leq \vert\vert\vert P\vert\vert\vert\vert\vert\vert p(D)\vert\vert\vert\vert\vert\vert P^{-1}\vert\vert\vert = cond(P)\Vert p\Vert_{\sigma(A)}.$

Minoration. Pour toute matrice $M$ et toute valeur propre $\mu$ de vecteur propre unitaire $v$,
$\vert\vert\vert M\vert\vert\vert \geq \Vert Mv\Vert = \vert\mu\vert$ ; donc $\vert\vert\vert M\vert\vert\vert \geq \rho(M)$. Or les valeurs propres de $p(A)$ sont les $p(\lambda_{i})$ (car $A$
est diagonalisable), donc $\vert\vert\vert p(A)\vert\vert\vert \geq max_{i} \vert p(\lambda_{i})\vert = \Vert p\Vert_{\sigma(A)}$. Finalement

$\Vert p\Vert_{\sigma(A)} \leq \vert\vert\vert p(A)\vert\vert\vert \leq cond(P)\Vert p\Vert_{\sigma(A)} .$

$\square$

**Commentaire du correcteur.** Erreur classique : tenter la minoration par sous-multiplicativité
(elle redonne un facteur $cond(P)$ parasite) ; il faut passer par $\vert\vert\vert\cdot\vert\vert\vert \geq \rho$. Cet encadrement est réutilisé
aux Q8 et Q11.
## A – Principe du maximum pour les polynômes

**Question 6**

**Stratégie.** On montre que les colonnes de $U$ forment une base orthonormale (critère d'unitarité
autorisé).

**Rédaction.** Notons $C_{1},...,C_{n}$ les colonnes de $U$. On lit : $C_{1} = z e_{1} + se_{n}$, $C_{2} = se_{1} - \bar{z}e_{n}$ et
$C_{j} = e_{j-1}$ pour $3 \leq j \leq n$ (avec $s = \surd1 - \vert z\vert^{2} \geq 0$ réel).
Normes : $\Vert C_{1}\Vert^{2} = \vert z\vert^{2} + s^{2} = \vert z\vert^{2} + (1 - \vert z\vert^{2}) = 1$ ; $\Vert C_{2}\Vert^{2} = s^{2} + \vert\bar{z\vert}^{2} = 1$ ; les $C_{j} = e_{j-1}$
( $3 \leq j \leq n$) sont de norme $1$.
Orthogonalités : $\langle C_{1}\vert C_{2}\rangle = z \bar{s}+ s(-\bar{z}) = zs - sz = 0$ (car $\bar{s} = s$). Pour $3 \leq j \leq n$, la colonne
$C_{j}$ porte son unique coefficient non nul en ligne $j - 1$ : $C_{j} = e_{j-1}$, d'indice $j - 1 \in \{2,...,n - 1\}$.
Ces $n - 2$ vecteurs sont donc orthonormés entre eux, tandis que $C_{1},C_{2}$ n'ont de coordonnées non
nulles qu'aux indices $1$ et $n$ : ils sont donc orthogonaux à tous les $C_{j}$ ( $3 \leq j \leq n$), et ces derniers
deux à deux orthonormaux.
Les colonnes forment une base orthonormale, donc $U$ est unitaire . $\square$

**Commentaire du correcteur.** Bien traiter le $\bar{s} = s$ (réel positif) : c'est ce qui annule $\langle C_{1}\vert C_{2}\rangle$.

**Question 7**

**Stratégie.** Comprendre l'action de $U$ sur $e_{1}$ : elle produit une « translation » avec facteur $z$, tant
qu'on ne « reboucle » pas sur $e_{1}$. On calcule le premier coefficient de $U^{k}e_{1}$.

**Rédaction.** On note que $e_{1}^{\ast}v = \langle v\vert e_{1}\rangle = v_{1}$ (première coordonnée de $v$). L'action de $U$ sur la base
est : $Ue_{1} = z e_{1} + se_{n}$, $Ue_{2} = se_{1} - \bar{z}e_{n}$, et $Ue_{j} = e_{j-1}$ pour $3 \leq j \leq n$. Posons $v_{k} = U^{k}e_{1}$. Une
récurrence donne, pour $0 \leq k \leq n - 1$,

$k-1$
$v_{k} = z^{k}e_{1} + s\sum_{j=0}^{k-1-j}z e_{n-j}.$

En effet $v_{0} = e_{1}$ et, si la formule vaut au rang $k \leq n - 2$, alors $v_{k+1} = Uv_{k} = z^{k}Ue_{1} +$
$s\sum_{j=0}^{k-1} z^{k-1-j}Ue_{n-j}$. Or $Ue_{1} = ze_{1} + se_{n}$, et $Ue_{n-j} = e_{n-j-1}$ tant que $n - j \geq 3$, c'est-à-dire
tant que $j \leq n - 3$ ; comme $j \leq k - 1 \leq n - 3$, aucun terme ne rencontre $e_{2}$ ni $e_{1}$ : on obtient
$v_{k+1} = z^{k+1}e_{1} + s\sum_{j=0}^{k} z^{k-j}e_{n-j}$, soit la formule au rang $k + 1$. En particulier le seul terme en $e_{1}$
est $z^{k}e_{1}$, donc $(v_{k})_{1} = z^{k}$.
Par linéarité, pour $p = \sum_{k=0}^{n-1} p_{k}X^{k}$, $\bigl(p(U)e_{1}\bigr)_{1} = \sum_{k=0}^{n-1} p_{k} (v_{k})_{1} = \sum_{k=0}^{n-1} p_{k}z^{k} = p(z)$. Comme
$e_{1}^{\ast}p(U)e_{1} = \bigl(p(U)e_{1}\bigr)_{1}$,
$p(z) = e_{1}^{\ast} p(U)e_{1} .$

$\square$

**Commentaire du correcteur.** Le point délicat est de justifier que le « rebouclage » sur $e_{1}$ (via
$Ue_{2}$) n'intervient qu'à l'étape $k = n$ : c'est exactement l'hypothèse $deg p = n - 1$ qui garantit
$k \leq n - 1$.

**Question 8**

**Stratégie.** Cauchy-Schwarz pour la première inégalité, puis Q5 avec $U$ unitaire ( $cond = 1$) et
valeurs propres de module $1$.

**Rédaction.** Par Q7 et Cauchy-Schwarz (fait admis),

$\vert p(z)\vert = \vert\langle p(U)e_{1} \vert e_{1}\rangle\vert \leq \Vert p(U)e_{1}\Vert\Vert e_{1}\Vert \leq \vert\vert\vert p(U)\vert\vert\vert$

car $\Vert e_{1}\Vert = 1$ et $\Vert p(U)e_{1}\Vert \leq \vert\vert\vert p(U)\vert\vert\vert$. Par le théorème du préambule, $U$ unitaire s'écrit
$U = W diag(\mu_{1},...,\mu_{n})W^{-1}$ avec $W$ unitaire et $\vert\mu_{i}\vert = 1$. Comme $W$ est unitaire,
$cond(W) = \vert\vert\vert W\vert\vert\vert\vert\vert\vert W^{-1}\vert\vert\vert = 1$ (Q4). Par Q5, $\vert\vert\vert p(U)\vert\vert\vert \leq cond(W)\Vert p\Vert_{\sigma(U)} = \Vert p\Vert_{\sigma(U)}$. Or
$\sigma(U) \subset \partial\mathbb{D}$, donc $\Vert p\Vert_{\sigma(U)} = max_{\alpha\in\sigma(U)} \vert p(\alpha)\vert \leq sup_{\vert w\vert=1} \vert p(w)\vert = \Vert p\Vert_{\partial\mathbb{D}}$. Ainsi

$\vert p(z)\vert \leq \vert\vert\vert p(U)\vert\vert\vert \leq \Vert p\Vert_{\partial\mathbb{D}} .$

$\square$

**Commentaire du correcteur.** Ne pas oublier de justifier $cond(W) = 1$ : c'est ce qui élimine la
constante dans Q5.

**Question 9**

**Stratégie.** L'inégalité stricte vient du cas d'égalité de Cauchy-Schwarz : si $\vert p(z)\vert = \Vert p\Vert_{\partial\mathbb{D}}$, alors
$p(U)e_{1}$ serait colinéaire à $e_{1}$, ce que $s > 0$ et $deg p = n - 1$ interdisent.

**Rédaction.** Comme $deg 1 \geq 1$ (car $n \geq 2$), $p$ n'est pas constant : $p_{n-1} /= 0$. Supposons
$\frac{p = n -}{1 - \vert z\vert^{2}}$
$\vert z\vert < 1$, de sorte que $s = \surd > 0$. D'après Q7,

$k-1$
$p(U)e_{1} = p(z)e_{1} + sw, w = \sum_{k=1}^{n-1}p_{k} \sum_{j=0}^{k-1-j}z e_{n-j} \in Vect(e_{2},...,e_{n}).$

La coordonnée de $w$ sur $e_{2}$ (c'est-à-dire $n - j = 2$, soit $j = n - 2$) vaut, après sommation, le seul
terme $k = n - 1$ : $p_{n-1}z^{0} = p_{n-1} /= 0$. Donc $w /= 0$, et comme $s > 0$, $p(U)e_{1}$ n'est pas colinéaire à
$e_{1}$. Le cas d'égalité de Cauchy-Schwarz étant exclu,

$\vert p(z)\vert = \vert\langle p(U)e_{1} \vert e_{1}\rangle\vert < \Vert p(U)e_{1}\Vert\Vert e_{1}\Vert \leq \vert\vert\vert p(U)\vert\vert\vert \leq \Vert p\Vert_{\partial\mathbb{D}},$

la dernière ligne reprenant Q8. D'où $\vert p(z)\vert < \Vert p\Vert_{\partial\mathbb{D}}$ pour $\vert z\vert < 1$. $\square$

**Commentaire du correcteur.** Piège majeur : l'énoncé serait faux pour $p$ constant ( $\vert p(z)\vert =$
$\Vert p\Vert_{\partial\mathbb{D}}$). C'est l'hypothèse $deg p = n - 1$ ( $p_{n-1} /= 0$) qui sauve la stricte inégalité — il faut l'exhiber.

**Question 10**

**Stratégie.** $S$ compact : $\vert p\vert$ atteint son max en un point $x_{0}$. Si $x_{0}$ était intérieur, Q9 appliqué à
un petit disque contenu dans $S$ produirait un point de $S$ où $\vert p\vert$ dépasse le max — absurde. Donc
$x_{0} \in \partial S$.

$S$

$x_{1}$
$x_{0}$ (intérieur ?)
$\mathbb{D}(x_{0},\delta) \subset S$

Figure 1: Si le maximum de $\vert p\vert$ est atteint en un point intérieur $x_{0}$, le principe du maximum (Q9)
fournit sur le cercle $\partial\mathbb{D}(x_{0},\delta)$ un point $x_{1} \in S$ où $\vert p(x_{1})\vert > \vert p(x_{0})\vert$ : contradiction. Le maximum est
donc au bord $\partial S$.

**Rédaction.** On a $\Vert p\Vert_{\partial S} \leq \Vert p\Vert_{S}$ car $\partial S \subset S$. Montrons l'inégalité inverse. $S$ étant fermé borné
non vide, il est compact, et $\vert p\vert$ continue y atteint son maximum $M = \Vert p\Vert_{S}$ en un point $x_{0} \in S$.
Cas $p$ constant ( $p = c$). Alors $\Vert p\Vert_{S} = \vert c\vert$, et il suffit de savoir que $\partial S /= \emptyset$. Argument élémentaire
(la connexité topologique n'est pas au programme MP) : $S$ est compact non vide, donc $\vert\cdot\vert$ y atteint
son maximum en un point $x_{1} \in S$. Aucun disque $\mathbb{D}(x_{1},\delta)$ n'est inclus dans $S$, car il contiendrait
le point $x_{1}(1 + \delta/\vert x_{1}\vert)$ de module strictement plus grand si $x_{1} /= 0$, et si $x_{1} = 0$ alors $S = \{0\}$ et
$\partial S = \{0\}$. Donc $x_{1} \in \partial S$ et $\partial S /= \emptyset$, d'où $\Vert p\Vert_{\partial S} = \vert c\vert = \Vert p\Vert_{S}$.
Cas $deg p \geq 1$. Supposons $x_{0} \in/ \partial S$ : par définition il existe $\delta > 0$ avec $\mathbb{D}(x_{0},\delta) \subset S$ (disque
fermé). Posons $p\tilde(w) = p(x_{0} + \delta w)$ ; son coefficient dominant est $p_{degp} \delta^{degp} /= 0$, donc $deg p\tilde =$
$deg p \geq 1$. Par Q9 (avec $w = 0$, $\vert w\vert < 1$) :

$M = \vert p(x_{0})\vert = \vert p\tilde(0)\vert < \Vert p\tilde\Vert_{\partial\mathbb{D}} = max \vert p(x)\vert \leq \Vert p\Vert_{S} = M,$
$\vert x-x0\vert=\delta$
la dernière majoration car $\{\vert x - x_{0}\vert = \delta\} \subset \mathbb{D}(x_{0},\delta) \subset S$. C'est absurde. Donc $x_{0} \in \partial S$, et
$\Vert p\Vert_{\partial S} \geq \vert p(x_{0})\vert = M = \Vert p\Vert_{S}$. Finalement

$\Vert p\Vert_{S} = \Vert p\Vert_{\partial S} .$

$\square$

**Commentaire du correcteur.** Deux pièges : traiter le cas constant (où Q9 ne s'applique pas) ;
et vérifier que $\partial S$ coïncide bien avec la frontière topologique de $S$ fermé. On utilisera ce résultat en
Q30-b.
## B – Inégalité de Von Neumann

**Question 11**

**Stratégie.** Réduction unitaire de $A$ et Q5 avec $cond = 1$.

**Rédaction.** $A$ unitaire s'écrit $A = U diag(\lambda_{i})U^{-1}$ avec $U$ unitaire (théorème du préambule) et
$\vert\lambda_{i}\vert = 1$. Comme $con$ Q5 donne $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\sigma(A)}$. Or $\sigma(A) \subset \partial\mathbb{D} \subset \mathbb{D}$, donc
$\frac{d(U) = 1 (Q4),}{\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}}$
$\Vert p\Vert_{\sigma(A)} \leq \Vert p\Vert_{\mathbb{D}}$. Ainsi pour $A$ unitaire. $\square$

**Commentaire du correcteur.** C'est le socle : le cas général se ramènera à une dilatation unitaire.

**Question 12**

**Stratégie.** $I - A^{\ast}A$ et $I - AA^{\ast}$ sont hermitiennes positives ; on prend leur racine carrée positive
via le théorème spectral.

**Rédaction.** $M := I - A^{\ast}A$ vérifie $M^{\ast} = M$ (hermitienne) et, pour $\Vert x\Vert = 1$, $\langle Mx\vert x\rangle = \Vert x\Vert^{2} -$
$\Vert Ax\Vert^{2} \geq 1-\vert\vert\vert A\vert\vert\vert^{2} \geq 0$ car $\vert\vert\vert A\vert\vert\vert \leq 1$. Ses valeurs propres (réelles) sont donc $\geq 0$. De plus $A^{\ast}A$ et $AA^{\ast}$
ont le même spectre. On l'établit sans invoquer l'identité $\chi_{AB} = \chi_{BA}$, qui n'est pas au programme :
si $A^{\ast}Ax = \lambda x$ avec $\lambda /= 0$ et $x /= 0$, alors $Ax /= 0$ (sinon $\lambda x = 0$) et $AA^{\ast}(Ax) = A(A^{\ast}Ax) = \lambda(Ax)$,
donc $\lambda \in Sp(AA^{\ast})$ ; l'échange de rôles entre $A$ et $A^{\ast}$ donne l'inclusion réciproque, et pour $\lambda = 0$
on conclut par $det(A^{\ast}A) = \vert detA\vert^{2} = det(AA^{\ast})$. Ces valeurs propres communes sont situées dans
$[0,\vert\vert\vert A\vert\vert\vert^{2}] \subset [0,1]$ ; ainsi $M^{\prime} = I - AA^{\ast}$ est aussi hermitienne à valeurs propres $\geq 0$.
Par l héorème du préambule, $M = V diag(\mu_{i})V^{-1}$ avec unitaire, $\mu_{i} \geq 0$. Posons $A =$
$V diag(\surd^{\frac{e t}{i}}\mu )V^{-1}$ : elle est hermitienne (car $V^{-1} = V^{\ast}$ et les $\surd^{\frac{V}{i}}\mu$ réels), à valeurs propres $\surd^{\frac{D}{i}}\mu \geq 0$,

et $D_{A}^{2} = V diag(\mu_{i})V^{-1} = I - A^{\ast}A$. On construit $D_{A}\ast$ de même à partir de $M^{\prime}$.

$\exists D_{A},D_{A}\ast$ hermitiennes$,$ v.p. réelles $\geq 0, D_{A}^{2} = I - A^{\ast}A, D_{A}^{2}\ast = I - AA^{\ast}.$

$\square$

**Commentaire du correcteur.** L'égalité des spectres de $A^{\ast}A$ et $AA^{\ast}$ est le point à ne pas
escamoter pour la positivité de $I - AA^{\ast}$.

**Question 13**

$\ast \ast \sqrt{1 - \lambda_{j}}$
**Stratégie.** $A A$ et $AA$ ayant les mêmes valeurs propres $\lambda_{j}$, on interpole $q$ par $q(\lambda_{j}) =$ ;
le **même** $q$ convient pour les deux.

**Rédaction.** Soient $\lambda_{1},...,\lambda_{m}$ les valeurs propres distinctes, communes à $A^{\ast}A$ et $AA^{\ast}$ (Q12) ; elles
sont dans $[0,1]$. Par interpolation de Lagrange, il existe $q \in \mathbb{C}[X]$ tel que $q(\lambda_{j}) = \surd1 - \lambda_{j}$ pour
$1 \leq j \leq m$ (bien défini car $1 - \lambda_{j} \geq 0$).
$A^{\ast}A$ étant hermitienne, $A diag(...)V^{\ast}$ ; alors $q(A^{\ast}A)$ est diagonale dans la même base,
$\frac{\ast A = V}{1 - \lambda_{j}} \ast 2 2 \ast$
de valeurs propres $q(\lambda_{j}) = \surd \geq 0$, et $q(A A) = (q )(A A)$ a pour valeurs propres $1 - \lambda_{j}$ :
c'est $I - A^{\ast}A$. Il reste à justifier l'unicité de la racine carrée hermitienne positive, qui n'est pas au
programme et que l'on démontre donc :

Lemme. Si $H$ et $K$ sont hermitiennes à valeurs propres $\geq 0$ et $H^{2} = K^{2}$, alors $H = K$.

Preuve. Par le théorème de réduction du préambule, $H$ et $K$ sont diagonalisables en
base orthonormale, à valeurs propres réelles $\geq 0$. Pour $\mu \geq 0$, l'application $t \mapsto t^{2}$
étant injective sur $[0,+\infty[$, on a $ker(H - \mu I) = ker(H^{2} - \mu^{2}I)$ : l'inclusion directe
est immédiate, et si $H x = \mu^{2}x$ on décompose $x = \sum_{i} x_{i}$ sur les sous-espaces propres
$ker(H - \nu_{i}I)$, d'où $\sum_{i}^{2}(\nu_{i}^{2} - \mu^{2})x_{i} = 0$, donc $x_{i} = 0$ dès que $\nu_{i} /= \mu$. Le même énoncé

vaut pour $K$. Comme $H^{2} = K^{2}$, on obtient pour tout $\mu \geq 0$

$ker(H - \mu I) = ker(H^{2} - \mu^{2}I) = ker(K^{2} - \mu^{2}I) = ker(K - \mu I).$

$H$ étant diagonalisable, $\mathbb{C}^{n}$ est somme directe de ces sous-espaces, sur chacun desquels
$H$ et $K$ agissent tous deux par $\mu id$ : donc $H = K$. $\square$

$q(A^{\ast}A)$ et $D_{A}$ étant toutes deux hermitiennes à valeurs propres $\geq 0$ et de carré $I - A^{\ast}A$, le lemme
donne $q(A^{\ast}A) = D_{A}$. Le raisonnement identique avec $AA^{\ast}$ (mêmes $\lambda_{j}$) donne $q(AA^{\ast}) = D_{A}\ast$. D'où

$D_{A} = q(A^{\ast}A)$ et $D_{A}\ast = q(AA^{\ast}) .$

$\square$

**Commentaire du correcteur.** Question charnière : l'unicité du même polynôme $q$ repose
entièrement sur l'égalité des spectres de $A^{\ast}A$ et $AA^{\ast}$. Ne pas confondre « racine carrée » avec la
racine positive (unicité indispensable).

**Question 14**

**Stratégie.** La relation d'entrelacement $A(A^{\ast}A)^{k} = (AA^{\ast})^{k}A$ passe aux polynômes.

**Rédaction.** Par récurrence immédiate $A(A^{\ast}A)^{k} = (AA^{\ast})^{k}A$ pour tout $k \in \mathbb{N}$ (le cas $k = 1$ :
$A(A^{\ast}A) = (AA^{\ast})A$). Donc pour tout polynôme $q$, $Aq(A^{\ast}A) = q(AA^{\ast})A$. Avec Q13 : $AD_{A} =$
$Aq(A^{\ast}A) = q(AA^{\ast})A = D_{A}\ast A$. De même $A^{\ast}(AA^{\ast})^{k} = (A^{\ast}A)^{k}A^{\ast}$ donne $A^{\ast}q(AA^{\ast}) = q(A^{\ast}A)A^{\ast}$,
soit $A^{\ast}D_{A}\ast = D_{A}A^{\ast}$. D'où

$A^{\ast}D_{A}\ast = D_{A}A^{\ast}$ et $AD_{A} = D_{A}\ast A .$

$\square$

**Commentaire du correcteur.** Court, mais crucial pour l'annulation des blocs hors-diagonaux
en Q15.

**Question 15**

**Stratégie.** Calcul de $U^{\ast}U$ par blocs, en utilisant $D_{A}^{2} = I - A^{\ast}A$, $D_{A}^{2}\ast = I - AA^{\ast}$ et les relations
Q14.

$\ast \ast \bigl( A^{\ast} -D_{A}\bigr)$
**Rédaction.** Comme $D_{A},D_{A}$ sont hermitiennes, $U = \ast$ . Alors
$D_{A} A$

$\ast \bigl( A^{\ast} -D_{A}\bigr)\bigl( A D_{A}\ast\bigr) \Bigl( A^{\ast}A + D_{A}^{2} A^{\ast}D_{A}\ast - D_{A}A^{\ast}\Bigr)$
$U U = \ast \ast = 2 \ast .$
$DA A -DA A D_{A}\ast A - AD_{A} D_{A}\ast + AA$

Bloc $\left(1,1\right)$ : $A^{\ast}A + D_{A}^{2} = A^{\ast}A + (I - A^{\ast}A) = I$. Bloc $(2,2)$ : $D_{A}^{2}\ast + AA^{\ast} = (I - AA^{\ast}) + AA^{\ast} = I$.
Bloc $1,2$ : $A^{\ast}D_{A}\ast - D_{A}A^{\ast} = 0$ (Q14). Bloc $(2,1)$ : $D_{A}\ast A - AD_{A} = 0$ (Q14). Donc $U^{\ast}U = I_{2n}$ et
$U$ est unitaire . $\square$

**Commentaire du correcteur.** Attention aux conjugués : $(-D_{A})^{\ast} = -D_{A}$ car $D_{A}$ hermitienne.

**Question 16**

**Stratégie.** Comme en A, on montre que $U_{k}$ est unitaire et que le bloc supérieur gauche de $p(U_{k})$
est $p(A)$ pour $deg p \leq k + 1$ ; puis on applique Q11 à $U_{k}$ unitaire.

$A$
bloc $1$ bloc $2$ bloc $3 \cdot\cdot\cdot$ bloc $k+1$ bloc $k+2$
$\bullet D_{A^{\ast}} \bullet \bullet \bullet \bullet \bullet$

$I_{n} I_{n} I_{n} I_{n}$

$A^{\ast}$
$-D_{A}$

Figure 2: Action par blocs de $U_{k}$ : une « chaîne de décalage » ( $I_{n}$) transporte l'information du bloc
$k+2$ vers le bloc $2$ en $k$ étapes ; ce n'est qu'à l'étape $k+2$ que le retour vers le bloc $1$ (via $D_{A}\ast$) se
$j j$
produit. D'où $(U_{k} E_{1})_{bloc 1} = A$ pour $j \leq k + 1$.

**Rédaction.** $U_{k}$ est unitaire. $U_{k} \in \mathcal{M}_{(k+2)n}(\mathbb{C})$ agit par blocs sur $V = (V_{1},...,V_{k+2})$ :

$(U_{k}V )_{1} = AV_{1} + D_{A}\ast V_{2}, (U_{k}V )_{i} = V_{i+1} (2 \leq i \leq k + 1), (U_{k}V )_{k+2} = -D_{A}V_{1} + A^{\ast}V_{2}.$

Ses colonnes-blocs sont $C_{1} = (A,0,...,0,-D_{A})^{\top}$, $C_{2} = (D_{A}\ast,0,...,0,A^{\ast})^{\top}$ et $C_{j}$ ( $3 \leq j \leq k + 2$)
qui portent un $I_{n}$ sur la ligne-bloc $j - 1 \in \{2,...,k + 1\}$. Le même calcul par blocs qu'en Q15
donne $C_{1}^{\ast}C_{1} = A^{\ast}A + D_{A}^{2} = I$, $C_{2}^{\ast}C_{2} = D_{A}^{2}\ast + AA^{\ast} = I$, $C_{1}^{\ast}C_{2} = A^{\ast}D_{A}\ast - D_{A}A^{\ast} = 0$, et les $C_{j}$
( $j \geq 3$) sont orthonormaux entre eux et orthogonaux à $C_{1},C_{2}$ (supports de lignes-blocs disjoints).
Donc $U_{k}^{\ast}U_{k} = I_{(k+2)n}$ : $U_{k}$ est unitaire.

Bloc supérieur gauche de $p(U_{k})$. Notons $E_{1} : \mathbb{C}^{n} \rightarrow (\mathbb{C}^{n})^{k+2}$, $E_{1}x = (x,0,...,0)$. Posons
$(j) j (0)$
$W = U_{k} E_{1}x$. Alors $W = (x,0,...,0)$ et, tant que le bloc $2$ reste nul, $(U_{k}W)_{1} = AW_{1}$. Le seul
terme « perturbateur » $-D_{A}x$ apparaît au bloc $k +2$ à l'étape $1$ et remonte d'un bloc par étape : il
occupe le bloc $k +2-m$ à l'étape $1+m$, donc atteint le bloc $2$ à l'étape $k +1$ et le bloc $1$ seulement
à l'étape $k + 2$. L'invariant correct est donc : le bloc $2$ de $W^{(j)}$ est nul pour $0 \leq j \leq k$. Il s'ensuit
$(j) (j-1) \ast (j-1) (j-1)$
que $W_{1} = AW_{1} + D_{A} W_{2} = AW_{1}$ pour $1 \leq j \leq k + 1$ (le bloc $2$ utilisé est celui du
$(j) j$
rang $j -1 \leq k$, donc nul), et par récurrence immédiate $W_{1} = A x$ pour $0 \leq j \leq k +1$ — y compris
au rang $k + 1$, où le bloc $2$ est déjà pollué mais où le bloc $1$ ne l'est pas encore. C'est bien ce dont
on a besoin. Ainsi, pour $p = \sum_{j=0}^{k+1} p_{j}X^{j}$ ( $deg p \leq k + 1$),

$\bigl(p(U_{k})E_{1}x\bigr)_{bloc 1} = \sum_{j=0}^{k+1}p_{j}W_{1}^{(j)} = \sum_{j=0}^{k+1}p_{j}A^{j}x = p(A)x,$

donc le premier bloc de $p(U_{k})$ est $p(A)$.
**Conclusion.** Pour $x \in \mathbb{C}^{n}$ unitaire, $E_{1}x$ est unitaire dans $\mathbb{C}^{(k+2)n}$ ; $E_{1}^{\ast}$ (extraction du premier
bloc) est $1$-lipschitzienne. Donc

$\Vert p(A)x\Vert = \Vert E_{1}^{\ast}p(U_{k})E_{1}x\Vert \leq \Vert p(U_{k})E_{1}x\Vert \leq \vert\vert\vert p(U_{k})\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}},$

la dernière inégalité par Q11 ( $U_{k}$ unitaire). En prenant $k = max(0,deg p - 1)$, on couvre tout $p$ et

$\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}$ pour toute contraction $A.$

$\square$

**Commentaire du correcteur.** C'est la question phare de la partie B. Deux points à soigner : (i)
l'unitarité de $U_{k}$ (calcul par blocs identique à Q15) ; (ii) l'argument de « retard » du décalage, qui
fixe la borne $deg p \leq k + 1$ — d'où le choix de $k$ selon $deg p$.

**Question 17**

**Stratégie.** Normaliser $A$ par $\vert\vert\vert A\vert\vert\vert$ pour se ramener à une contraction et dilater la variable du
polynôme.

**Rédaction.** Si $A = 0$, $\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert p(0)I\vert\vert\vert = \vert p(0)\vert = \Vert p\Vert_{\mathbb{D}(0,0)}$, l'inégalité est vraie. Sinon posons
$\rho = \vert\vert\vert A\vert\vert\vert > 0$ et $B = A/\rho$ : $\vert\vert\vert B\vert\vert\vert = 1$, $B$ est une contraction. Soit $p\tilde(X) = p(\rho X)$ ; alors $p\tilde(B) =$
$p(\rho B) = p(A)$. Par Q16,

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert p\tilde(B)\vert\vert\vert \leq \Vert p\tilde\Vert_{\mathbb{D}} = sup \vert p(\rho w)\vert = sup \vert p(u)\vert = \Vert p\Vert_{\mathbb{D}(0,\rho)}.$
$\vert w\vert\leq1 \vert u\vert\leq\rho$

D'où $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}(0,\vert\vert\vert A\vert\vert\vert)}$ . $\square$

**Commentaire du correcteur.** Bien traiter $A = 0$ à part (division par $\vert\vert\vert A\vert\vert\vert$). Ce procédé de
renormalisation resservira en D.
## C – Hausdorffien et rayon numérique

**Question 18**

**Rédaction.** Soit $\lambda \in \sigma(A)$ de vecteur propre $x$ pris unitaire ( $Ax = \lambda x$, $\Vert x\Vert = 1$). Alors
$\langle A = \lambda\langle x\vert x\rangle = \lambda$ (linéarité en la première variable, $\Vert x\Vert^{2} = 1$). Donc $\lambda \in \mathcal{H}(A)$,
$\frac{x\vert x\rangle = \langle\lambda x\vert x\rangle}{\sigma(A) \subset \mathcal{H}(A)}$
et . $\square$

**Commentaire du correcteur.** Deux lignes ; ne pas oublier de normaliser le vecteur propre.

**Question 19**

**Stratégie.** Le calcul $\langle Dx\vert x\rangle = \sum\vert x_{i}\vert^{2}\lambda_{i}$ identifie $\mathcal{H}(D)$ aux combinaisons convexes des $\lambda_{i}$ ; double
inclusion.

**Rédaction.** Pour $D = diag(\lambda_{1},...,\lambda_{n})$ et $\Vert x\Vert = 1$, $\langle Dx\vert x\rangle = \sum_{i=1}^{n} \lambda_{i}x_{i}\bar{x}_{i} = \sum_{i} \lambda_{i}\vert x_{i}\vert^{2}$. En
posant $\alpha_{i} = \vert x_{i}\vert^{2} \geq 0$, on a $\sum_{i} \alpha_{i} = \Vert x\Vert^{2} = 1$, donc $\langle Dx\vert x\rangle$ est une combinaison conve des $\lambda_{i}$ :
$\surd \surd_{\frac{xe}{\alpha_{n}}}$
$\mathcal{H}(D) \subset conv\{\lambda_{i}\}$. Réciproquement, pour $\alpha_{i} \geq 0$, $\sum\alpha_{i} = 1$, le vecteur $x = ( \alpha_{1},..., )$ vérifie
$\Vert x\Vert^{2} = \sum\alpha = 1$ et $\langle Dx\vert x\rangle = \sum\alpha \lambda$ . D'où
$\frac{i i i}{\Bigl\{ n \Bigr\}}$

$\mathcal{H}(diag(\lambda_{1},...,\lambda_{n})) = \sum_{i=1} \alpha_{i}\lambda_{i} : \alpha_{i} \geq 0, \sum_{i} \alpha_{i} = 1 = conv\{\lambda_{1},...,\lambda_{n}\}.$

$\square$

**Commentaire du correcteur.** Bien rédiger les deux inclusions.

**Question 20**

**Stratégie.** Ramener $A$ à sa forme diagonale par un changement unitaire, qui laisse $\mathcal{H}$ invariant.

**Rédaction.** Si $A = UDU^{-1}$ avec $U$ unitaire ( $U^{-1} = U^{\ast}$) et $D = diag(\lambda_{i})$, alors, en posant $y = U^{\ast}x$
(bijection de la sphère unité sur elle-même car $U$ unitaire), $\langle Ax\vert x\rangle = \langle UDy\vert Uy\rangle = \langle Dy\vert U^{\ast}Uy\rangle =$
$\langle Dy\vert y\rangle$. Donc $\mathcal{H}(A) = \mathcal{H}(D) = conv\{\lambda_{i}\}$ (Q19). Par le théorème du préambule, une telle réduction
unitaire existe pour $A$ unitaire (resp. hermitienne) :

$\mathcal{H}(A) = conv(\sigma(A)),$

polygone inscrit dans $\partial\mathbb{D}$ si $A$ unitaire (valeurs propres de module $1$), segment $[min\sigma(A),max\sigma(A)] \subset$
$\mathbb{R}$ si $A$ hermitienne (valeurs propres réelles). $\square$

**Commentaire du correcteur.** L'invariance $\mathcal{H}(UDU^{\ast}) = \mathcal{H}(D)$ mérite d'être écrite ; c'est le
cœur de la question.

**Question 21**

**Stratégie.** Calcul direct de $\langle Ax\vert x\rangle$ suivant l'indication.

$Im$

$\mathcal{H}(A) = \mathbb{D}(0, \frac{1}{2})$

$12$
$Re$

Figure 3: Le Hausdorffien de $(_{0 0}^{0 1})$ est le disque fermé de centre $0$ et de rayon $\frac{1}{2}$.

**Rédaction.** Pour $A = (_{0 0}^{0 1})$ et $x = (x_{1},x_{2})$, $Ax = (x_{2},0)$, donc $\langle Ax\vert x\rangle = x_{2}\bar{x}_{1}$. Écrivons
$x_{1} = ae^{i\varphi1}$, $x_{2} = be^{i\varphi2}$ avec $a,b \geq 0$, $a^{2} + b^{2} = \Vert x\Vert^{2} = 1$. Alors $\langle Ax\vert x\rangle = abe^{i(\varphi2-\varphi1)}$, de module $ab$
et d'argument arbitraire (on ajuste $\varphi_{2} - \varphi_{1}$). Quand $(a,b)$ décrit le quart de cercle unité, $ab$ décrit
$[0, \frac{1}{2}]$ (maximum $\frac{1}{2}$ en $a = b = \surd\frac{1}{2}$, par $ab \leq \frac{a^{2}+b^{2}}{2}$). Donc $\mathcal{H}(A) = \{re^{i\psi} : 0 \leq r \leq \frac{1}{2}, \psi \in \mathbb{R}\}$ :

$\bigl(\bigl(0 1\bigr)\bigr)$
$\mathcal{H} = \mathbb{D}\bigl(0, \frac{1}{2}\bigr).$
$0 0$

$\square$

**Commentaire du correcteur.** Ne pas oublier la surjectivité (tout module $r \in [0, \frac{1}{2}]$ est atteint).

**Question 22**

**Rédaction.** $f : x \mapsto \langle Ax\vert x\rangle$ est continue sur $\mathbb{C}^{n}$ (composée de l'application linéaire $x \mapsto Ax$ et de
la forme sesquilinéaire $(u,x) \mapsto \langle u\vert x\rangle$, continue en dimension finie). La sphère unité $S$ est compacte
(Q1). L'image continue d'un compact est compacte, donc $\mathcal{H}(A) = f(S)$ est un fermé borné de $\mathbb{C}$ .
$\square$

**Commentaire du correcteur.** C'est ce qui légitime $r(A) = max_{\mathcal{H}(A)} \vert z\vert$ comme **maximum**
atteint.

**Question 23**

**Stratégie.** Majoration par Cauchy-Schwarz ; minoration par l'identité de polarisation et l'identité
du parallélogramme.

**Rédaction. Majoration.** Pour $\Vert x\Vert = 1$, $\vert\langle Ax\vert x\rangle\vert \leq \Vert Ax\Vert\Vert x\Vert = \Vert Ax\Vert \leq \vert\vert\vert A\vert\vert\vert$, d'où $r(A) \leq \vert\vert\vert A\vert\vert\vert$.
**Minoration.** Si $A = 0$, tout est nul. Sinon soit $x$ unitaire avec $\Vert Ax\Vert = \vert\vert\vert A\vert\vert\vert > 0$ (Q1), et
$y = Ax/\Vert Ax\Vert$ (unitaire) ; alors $\langle Ax\vert y\rangle = \Vert Ax\Vert = \vert\vert\vert A\vert\vert\vert$ est réel $> 0$. Notons que pour tout $u /=$
$0$, $\langle Au\vert u\rangle = \Vert u\Vert^{2} \langle Au\hat\vert u\hat\rangle$ avec $u\hat = u/\Vert u\Vert$ unitaire, donc $\vert\langle Au\vert u\rangle\vert \leq r(A)\Vert u\Vert^{2}$. Par polarisation
(fournie),

$4\vert\vert\vert A\vert\vert\vert = 4\langle Ax\vert y\rangle = \langle A(x+y)\vert x+y\rangle - \langle A(x-y)\vert x-y\rangle + i\langle A(x+iy)\vert x+iy\rangle - i\langle A(x-iy)\vert x-iy\rangle,$

d'où, par inégalité triangulaire,

$4\vert\vert\vert A\vert\vert\vert \leq r(A)\bigl(\Vert x+y\Vert^{2} + \Vert x-y\Vert^{2} + \Vert x+iy\Vert^{2} + \Vert x-iy\Vert^{2}\bigr).$

L'identité du parallélogramme donne $\Vert x+y\Vert^{2}+\Vert x-y\Vert^{2} = 2\Vert x\Vert^{2}+2\Vert y\Vert^{2} = 4$ et de même $\Vert x+iy\Vert^{2}+$
$\Vert x-iy\Vert^{2} = 4$. Donc $4\vert\vert\vert A\vert\vert\vert \leq 8r(A)$, soit $\frac{1}{2}\vert\vert\vert A\vert\vert\vert \leq r(A)$. Finalement

$\frac{1}{2}\vert\vert\vert A\vert\vert\vert \leq r(A) \leq \vert\vert\vert A\vert\vert\vert .$

$\square$

**Commentaire du correcteur.** Le choix de $y = Ax/\Vert Ax\Vert$ (qui rend $\langle Ax\vert y\rangle$ réel égal à $\vert\vert\vert A\vert\vert\vert$) est
l'astuce ; sans lui, la polarisation ne se referme pas. Bien invoquer le parallélogramme.

**Question 24**

**Rédaction.** $r$ est à valeurs finies : $0 \leq r(A) \leq \vert\vert\vert A\vert\vert\vert < \infty$ (Q23). **Séparation** : si $r(A) = 0$,
Q23 donne $\vert\vert\vert A\vert\vert\vert \leq 2r(A) = 0$, donc $A = 0$ ; et $r(0) = 0$. **Homogénéité** : $\mathcal{H}(\lambda A) = \{\langle\lambda Ax\vert x\rangle\} =$
$\lambda\mathcal{H}(A)$, donc $r(\lambda A) = max_{z\in\mathcal{H}(A)} \vert\lambda z\vert = \vert\lambda\vert r(A)$. **Sous-additivité** : pour $\Vert x\Vert = 1$, $\vert\langle(A+B\right)x\vert x\rangle\vert \leq$
$+ r(B)$, d'où en passant au max $r(A + B) \leq r(A) + r(B$ . Ainsi
$\frac{\vert\langle Ax\vert x\rangle\vert + \vert\langle Bx\vert x\rangle\vert \leq r(A)}{r est une norme sur \mathcal{M}_{n}(\mathbb{C})}$
. $\square$

**Commentaire du correcteur.** La séparation utilise Q23 : c'est là que l'équivalence $r \sim \vert\vert\vert\cdot\vert\vert\vert$ sert.

**Question 25**

**Rédaction.** Prenons $A = (_{0 0}^{0 1})$, $B = A^{\ast} = (_{1 0}^{0 0})$. Par Q21, $r(A) = \frac{1}{2}$. Comme $\langle A^{\ast}x\vert x\rangle = \langle Ax\vert x\rangle$,
on a $\mathcal{H}(B) = \mathcal{H}\left(A) = \mathbb{D}(0, \frac{1}{2})$, donc $r(B) = \frac{1}{2}$ et $r(A)r(B) = \frac{1}{4}$. Or $AB = (_{0 0}^{1 0}) = diag(1,0)$,
$,1]$ et $r(AB) = 1$. Comme $1 = r(AB) > r(A)r(B) = \frac{1}{4}$,
$\frac{donc par Q19 \mathcal{H} AB) = conv\{1,0\} = [0}{l'inégalité r(AB) \leq r(A)r(B) est fausse}$
. $\square$

**Commentaire du correcteur.** Contre-exemple à connaître : le rayon numérique n'est pas sousmultiplicatif (contrairement à $\vert\vert\vert \cdot \vert\vert\vert$).

**Question 26-a**

**Stratégie.** Substitution $X \mapsto 1/X$ pour la première identité ; interpolation (degré/valeurs) pour
la seconde.

**Rédaction.** À partir de $X^{k} -1 = \prod_{\ell=1}^{k}(X -\omega_{k}^{\ell})$, en remplaçant $X$ par $1/X$ et en multipliant par
$X^{k}$ : $X^{k}\bigl(X^{-k} - 1\bigr) = X\prod_{\ell}^{k} \bigl(\frac{1}{X} - \omega_{k}^{\ell}\bigr) = \prod_{\ell} \bigl(1 - \omega_{k}^{\ell}X\bigr)$, c'est-à-dire (identité polynomiale)

$1 - X^{k} = \prod_{\ell=1}^{k}(1 - \omega_{k}^{\ell}X) .$

Pour la seconde, posons $S(X) = \sum_{j=1}^{k} Q_{j}(X)$ avec $Q_{j}(X) = \prod_{\ell/=j}(1 - \omega_{k}^{\ell}X)$ ; $deg S \leq k - 1$.
$-j0 j0$
Évaluons en $X_{0} = \omega_{k}$ : tout terme $j /= j_{0}$ contient le facteur $(1 - \omega_{k} X_{0}) = 0$ et s'annule, d'où
$S(\omega_{k} ) = \prod_{\ell/=j0}(1 - \omega_{k} ) = \prod_{m=1}^{k-1}(1 - \omega_{k} )$. Or $\prod_{m=1}^{k-1}(X - \omega_{k} ) = \frac{X^{k}-1}{X-1} = 1 + X + \cdot\cdot\cdot + X$ ,
$-j0 \ell-j0 m m k-1$
$m -j0$
qui vaut $k$ en $X = 1$ : $\prod_{m=1}^{k-1}(1 - \omega_{k} ) = k$. Donc $S$ prend la valeur $k$ en les $k$ points distincts $\omega_{k}$
; étant de degré $\leq k - 1$, $S \equiv k$. D'où

$1 = \frac{1}{k} \sum_{j=1 \ell=1}^{k k}\prod_{\ell/=j}(1 - \omega_{k}^{\ell}X) .$

$\square$

**Commentaire du correcteur.** Pour la seconde identité, l'argument « polynôme de degré $\leq k-1$
prenant $k$ fois la même valeur » est décisif.

**Question 26-b**

$j k j k$
**Stratégie.** L'observation clef : $(1 - \omega_{k}X)Q_{j}(X) = 1 - X$ , donc $(I - \omega_{k}A)x_{j} = (I - A )x$
indépendamment de $j$ ; puis $\frac{1}{k} \sum_{j} Q_{j}(A) = I$.

$\ell j$
**Rédaction.** Posons $x_{j} = Q_{j}(A)x$ avec $Q_{j}(X) = \prod_{\ell/=j}(1 - \omega_{k}X)$. Comme $(1 - \omega_{k}X)Q_{j}(X) =$
$\prod_{\ell=1}^{k}(1 - \omega_{k}^{\ell}X) = 1 - X^{k}$ (Q26-a), on a

$j j k$
$(I - \omega_{k}A)x_{j} = (I - \omega_{k}A)Q_{j}(A)x = (I - A )x$ pour tout $j.$

$2 j j k$
Par linéarité en la première variable, $\Vert x_{j}\Vert - \langle\omega_{k}Ax_{j}\vert x_{j}\rangle = \langle(I - \omega_{k}A)x_{j} \vert x_{j}\rangle = \langle(I - A )x\vert x_{j}\rangle$.
Sommons et utilisons la linéarité (additivité) de $\langle\cdot\vert\cdot\rangle$ dans la seconde variable (coefficients réels $1/k$)

:
$\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}\Vert^{2} - \langle\omega_{k}^{j}Ax_{j}\vert x_{j}\rangle\bigr] = \Bigl\langle(I - A^{k})x \vert \frac{1}{k} \sum_{j=1}^{k}x_{j}\Bigr\rangle = \bigl\langle(I - A^{k})x\vert x\bigr\rangle,$

car $\frac{1}{k} \sum_{j} x_{j} = \bigl(\frac{1}{k} \sum_{j} Q_{j}(A)\bigr)x = I x = x$ (Q26-a). Comme $\Vert x\Vert = 1$, $\langle(I - A^{k})x\vert x\rangle = \Vert x\Vert^{2} -$
$\langle A^{k}x\vert x\rangle = 1 - \langle A^{k}x\vert x\rangle$. D'où

$\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}\Vert^{2} - \langle\omega_{k}^{j}Ax_{j}\vert x_{j}\rangle\bigr] = 1 - \langle A^{k}x\vert x\rangle .$

$\square$

$j k$
**Commentaire du correcteur.** Tout repose sur l'égalité $(I - \omega_{k}A)x_{j} = (I - A )x$ (constante en
$j$) : c'est elle qui permet de sortir $(I - A^{k})x$ de la somme, laquelle se replie via $\frac{1}{k} \sum Q_{j}(A) = I$.
Bien surveiller la semi-linéarité (les coefficients $1/k$ sont réels, donc pas de conjugaison).

**Question 26-c**

**Stratégie.** Réécrire 26-b pour $e^{i\theta}A$ (qui a même rayon numérique) ; chaque terme du membre de
gauche est de partie réelle $\geq 0$ car $r(A) \leq 1$.

**Rédaction.** Soit $B = e^{i\theta}A$. Alors $r(B) = \vert e^{i\theta}\vert r(A) = r(A) \leq 1$ (Q24) et $B^{k} = e^{ik\theta}A^{k}$. En posant
$x_{j}^{\prime} = \prod_{\ell/=j}(I - \omega_{k}^{\ell}B)x$, la formule 26-b appliquée à $B$ donne

$\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}^{\prime}\Vert^{2} - \langle\omega_{k}^{j}Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle\bigr] = 1 - \langle B^{k}x\vert x\rangle = 1 - e^{ik\theta}\langle A^{k}x\vert x\rangle.$

Pour chaque $j$, $\vert\langle Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle\vert \leq r(B)\Vert x_{j}^{\prime}\Vert^{2} \leq \Vert x_{j}^{\prime}\Vert^{2}$ (car $\langle Bx\hat_{j}^{\prime}\vert x\hat_{j}^{\prime}\rangle \in \mathcal{H}(B)$ pour $x_{j}^{\prime} /= 0$), donc
$Re\bigl(\omega_{k}^{j}\langle Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle\bigr) \leq \vert\langle Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle\vert \leq \Vert x_{j}^{\prime}\Vert^{2}$ et le crochet $\Vert x_{j}^{\prime}\Vert^{2} - Re(\omega_{k}^{j}\langle Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle) \geq 0$. En prenant
la partie réelle de l'égalité,
$\Bigl( i_{k\theta} k \Bigr)$
$0 \leq Re 1 - e \langle A x\vert x\rangle .$

Fixons $w = \langle A^{k}x\vert x\rangle \in \mathcal{H}(A^{k})$. L'inégalité $Re(e^{ik\theta}w) \leq 1$ vaut pour tout $\theta$ ; comme $k \geq 1$, $e^{ik\theta}$
parcourt tout le cercle unité : en choisissant $\theta$ tel que $e^{ik\theta}w = \vert w\vert$, on obtient $\vert w\vert \leq 1$. Ceci pour
tout $x$ unitaire : $r(A^{k}) \leq 1$ (lorsque $r(A) \leq 1$, $k \geq 1$). $\square$

**Commentaire du correcteur.** Astuce à retenir : la liberté sur $\theta$ transforme « $Re(e^{ik\theta}w) \leq 1$
pour tout $\theta$ » en « $\vert w\vert \leq 1$ ». C'est le mécanisme de « rotation » typique des estimations sur le
rayon numérique.

**Question 26-d**

**Rédaction.** Pour $k = 0$ : $A^{0} = I$, $r(I) = max_{\Vert x\Vert=1} \vert\langle x\vert x\rangle\vert = 1 = r(A)^{0}$. Pour $k \geq 1$ : si
$r(A) = 0$ alors $A = 0$ (Q24), $A^{k} = 0$, $r(A^{k}) = 0 = r(A)^{k}$. Si $r(A) > 0$, posons $B = A/r(A)$ ; par
homogénéité $r(B) = 1 \leq 1$, donc $r(B^{k}) \leq 1$ (Q26-c). Comme $B^{k} = A^{k}/r(A)^{k}$, l'homogénéité donne
$r(A^{k})/r(A)^{k} = r(B^{k}) \leq 1$. Ainsi, pour tout $k \in \mathbb{N}$ et tout $A \in \mathcal{M}_{n}(\mathbb{C})$,

$r(A^{k}) \leq r(A)^{k} .$

$\square$

**Commentaire du correcteur.** Traiter $k = 0$ et $r(A) = 0$ séparément (division par $r(A)$).
## D – Conjecture de Crouzeix

**Question 27**

**Rédaction.** Soit $A = (_{0 0}^{0 1})$, pour lequel $\mathcal{H}(A) = \mathbb{D}(0, \frac{1}{2})$ (Q21) et $\vert\vert\vert A\vert\vert\vert = 1$ (car $\Vert Ax\Vert = \vert x_{2}\vert \leq \Vert x\Vert$,
avec égalité en $x = e_{2}$). Prenons $p(X) = X$ : $p(A) = A$, donc $\vert\vert\vert p(A)\vert\vert\vert = 1$, tandis que $\Vert p\Vert_{\mathcal{H}(A)} =$
$sup_{\vert z\vert\leq1/2} \vert z\vert = \frac{1}{2}$. Alors
$\vert\vert\vert p(A)\vert\vert\vert = 1 = 2 \cdot \frac{1}{2} = 2\Vert p\Vert_{\mathcal{H}(A)}.$

L'inégalité (1) est donc une égalité pour ce couple : aucune constante $c < 2$ ne peut convenir
universellement. La constante $2$ est optimale. $\square$

**Commentaire du correcteur.** Le cas d'égalité prouve l'optimalité — c'est exactement ce qu'on
demande.

**Question 28**

**Rédaction.** Pour $p(X) = X^{k}$ ( $k \geq 0$), $\Vert X^{k}\Vert_{\mathcal{H}(A)} = sup_{z\in\mathcal{H}(A)} \vert z\vert^{k} = \bigl(max_{z\in\mathcal{H}(A)} \vert z\vert\bigr)^{k} = r(A)^{k}$.
Par Q23 puis Q26-d,

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert A^{k}\vert\vert\vert \leq 2r(A^{k}) \leq 2r(A)^{k} = 2\Vert p\Vert_{\mathcal{H}(A)}.$

Donc (1) est vérifiée pour tout monôme $p(X) = X^{k}$ . $\square$

**Commentaire du correcteur.** Assemblage direct de $\vert\vert\vert\cdot\vert\vert\vert \leq 2r$ (Q23) et de la sous-multiplicativité
$r(A^{k}) \leq r(A)^{k}$ (Q26).

**Question 29**

**Stratégie.** Majorer $\vert\vert\vert p(A)\vert\vert\vert$ par la somme des $2\vert c_{k}\vert r(A)^{k}$ (Q28), puis reconnaître que le point $z$
réalise exactement $\vert p(z)\vert = \sum_{k} \vert c_{k}\vert r(A)^{k}$ grâce aux phases.

**Rédaction.** Par inégalité triangulaire et Q28 (appliqué à chaque monôme),

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\sum_{k=0}^{r}c_{k}A^{k}\vert\vert \leq \sum_{k=0}^{r}\vert c_{k}\vert\vert\vert\vert A^{k}\vert\vert\vert \leq \sum_{k=0}^{r}\vert c_{k}\vert \cdot 2r(A)^{k} = 2\sum_{k=0}^{r}\vert c_{k}\vert r(A)^{k}.$

Évaluons $p$ en $z = r(A)e^{i\theta} \in \mathcal{H}(A)$, avec $c_{k} = \vert c_{k}\vert e^{i(\varphi-k\theta)}$ :

$k r$
$p(z) = \sum_{k=0}^{r}c_{k}\bigl(r(A)e^{i\theta}\bigr) = \sum_{k=0}^{r}\vert c_{k}\vert e^{i(\varphi-k\theta)}r(A)^{k}e^{ik\theta} = e\sum_{k=0}^{i\varphi}\vert c_{k}\vert r(A)^{k}.$

Donc $\vert p(z)\vert = \sum_{k=0}^{r} \vert c_{k}\vert r(A)^{k}$, et comme $z \in \mathcal{H}(A)$, $\Vert p\Vert_{\mathcal{H}(A)} \geq \vert p(z)\vert = \sum_{k} \vert c_{k}\vert r(A)^{k}$. En
combinant,
$\vert\vert\vert p(A)\vert\vert\vert \leq 2\sum_{k=0}^{r}\vert c_{k}\vert r(A)^{k} = 2\vert p(z)\vert \leq 2\Vert p\Vert_{\mathcal{H}(A)},$

soit (1) pour le couple $(A,p)$ . $\square$

**Commentaire du correcteur.** Le rôle des phases $c_{k} = \vert c_{k}\vert e^{i(\varphi-k\theta)}$ est de faire « s'aligner » tous
les termes de $p(z)$ : sans elles $\vert p(z)\vert$ serait strictement plus petit que $\sum\vert c_{k}\vert r(A)^{k}$ et l'argument
échouerait.

**Question 30-a**

**Stratégie.** Se ramener à $r(B) \leq 1$ via $B = A/r(A)$, appliquer Okubo-Ando pour obtenir une
contraction similaire $C$, puis Von Neumann (Q16) et $cond(X) \leq 2$.

**Rédaction.** Si $r(A) = 0$, alors $A = 0$ (Q24) et $\vert\vert\vert p(A)\vert\vert\vert = \vert p(0)\vert = \Vert p\Vert_{\mathbb{D}(0,0)} \leq 2\Vert p\Vert_{\mathbb{D}(0,0)}$. Sinon
posons $B = A/r(A)$ ; par homogénéité $r(B) = 1 \leq 1$. Par le résultat d'Okubo-Ando, il existe $X$
inversible, $cond(X) \leq 2$, telle que $C = X^{-1}BX$ soit une contraction ( $\vert\vert\vert C\vert\vert\vert \leq 1$). Pour tout $q \in \mathbb{C}[X]$,
$q(B) = X q(C)X^{-1}$, donc par Q3

$\vert\vert\vert q(B)\vert\vert\vert \leq \vert\vert\vert X\vert\vert\vert\vert\vert\vert q(C)\vert\vert\vert\vert\vert\vert X^{-1}\vert\vert\vert = cond(X)\vert\vert\vert q(C)\vert\vert\vert \leq 2\vert\vert\vert q(C)\vert\vert\vert \leq 2\Vert q\Vert_{\mathbb{D}},$

la dernière par l'inégalité de Von Neumann (Q16, $C$ contraction). Prenons $q(X) = p(r(A)X)$ : alors
$q(B) = p(r(A)B) = p(A)$ et $\Vert q\Vert_{\mathbb{D}} = sup_{\vert w\vert\leq1} \vert p(r(A)w)\vert = \Vert p\Vert_{\mathbb{D}(0,r(A))}$. D'où

$\vert\vert\vert p(A)\vert\vert\vert \leq 2\Vert p\Vert_{\mathbb{D}(0,r(A))} .$

$\square$

**Commentaire du correcteur.** C'est ici que se combinent Okubo-Ando (le « $2$ » vient de
$cond(X) \leq 2$) et Von Neumann (Q16). Bien renormaliser par $r(A)$ et traiter $r(A) = 0$.

**Question 30-b**

**Stratégie.** Translation par le centre du disque pour centrer $\mathcal{H}$, application de 30-a, puis principe
du maximum (Q10) pour remonter du disque au cercle-bord.

$Im$

$\mathcal{C} = \partial\mathbb{D}(c,\delta)$

$c$
$\mathcal{H}(A)$
$Re$

$\mathbb{D}(c,r(B))$

Figure 4: $\mathcal{H}(A)$ est contenu dans le disque $\mathbb{D}(c,\delta)$ de bord $\mathcal{C}$. Après translation $B = A-cI$, le disque
$\mathbb{D}(c,r(B))$ (pointillés) contient $\mathcal{H}(A)$ et est inclus dans $\mathbb{D}(c,\delta)$ ; le principe du maximum ramène le
sup à $\mathcal{C}$.

**Rédaction.** Soit $\mathbb{D}(c,\delta)$ un disque fermé contenant $\mathcal{H}(A)$, de bord $\mathcal{C} = \partial\mathbb{D}(c,\delta\right)$. Posons $B = A-cI$
: pour $\Vert x\Vert = 1$, $\langle Bx\vert x\rangle = \langle Ax\vert x\rangle-c$, donc $\mathcal{H}(B) = \mathcal{H}(A)-c \subset \mathbb{D}(0,\delta)$, d'où $r(B = max_{\mathcal{H}(B)} \vert z\vert \leq \delta$.
Appliquons 30-a à $B$ et au polynôme $p\tilde(X) = p(X + c)$ (alors $p\tilde(B) = p(B + cI) = p(A)$) :

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert p\tilde(B)\vert\vert\vert \leq 2\Vert p\tilde\Vert_{\mathbb{D}(0,r(B))} = 2 sup \vert p(w + c)\vert = 2\Vert p\Vert_{\mathbb{D}(c,r(B))}.$
$\vert w\vert\leq r(B)$

Comme $r(B) \leq \delta$, $\mathbb{D}(c,r(B)) \subset \mathbb{D}(c,\delta)$, donc $\Vert p\Vert_{\mathbb{D}(c,r(B))} \leq \Vert p\Vert_{\mathbb{D}(c,\delta)}$. Enfin, par le principe du
maximum (Q10) appliqué au disque fermé $S = \mathbb{D}(c,\delta)$, dont le bord $\partial S$ est le cercle $\mathcal{C}$, $\Vert p\Vert_{\mathbb{D}(c,\delta)} =$
$\Vert p\Vert_{\mathcal{C}}$. On conclut

$\vert\vert\vert p(A)\vert\vert\vert \leq 2\Vert p\Vert_{\mathcal{C}}$ pour tout disque de bord $\mathcal{C}$ contenant $\mathcal{H}(A).$

$\square$

Commentaire du correcteur. Aboutissement du problème : la translation ramène le cas d'un
disque quelconque au cas centré de 30-a, et le principe du maximum (Q10) convertit le sup sur le
disque plein en sup sur le cercle $\mathcal{C}$. C'est la version « inconditionnelle » (via Okubo-Ando) de la
majoration de Crouzeix pour un disque contenant le Hausdorffien.
