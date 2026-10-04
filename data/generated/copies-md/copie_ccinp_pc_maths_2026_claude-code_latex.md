# Copie — Mathématiques

CCINP, session 2026 — épreuve spécifique, filière PC (sujet PC1M)
Trois exercices indépendants : réduction de matrices par blocs, loi géométrique, équation
différentielle à argument dilaté

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et des programmes officiels de
PCSI et de PC (millésime 2021) : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire
du correcteur » signalent les pièges intrinsèques de chaque question — hypothèses à ne pas oublier,
cas dégénérés, erreurs de calcul classiques — et ne s'appuient sur aucune statistique ni sur aucune
remarque de jury.

**Thème et fil directeur.** Les trois exercices sont indépendants et tiennent en quatre heures sans
calculatrice.
— L' **exercice 1** étudie la diagonalisabilité de matrices $2n\times2n$ écrites par blocs à partir d'une même
smcaintdriécseà $A$ r $\in$ ac $\mathcal{M}$ in $e_{n}$ s $($ s $\mathbb{R}$ im$)$.pLleesfi:lldairpeacrtteiuerIersatmleènlieen $\bigl(e_{A}n_{A}$ tr $\bigr)$ e dàia $\bigl(g_{O}$ o $n_{O}$ al $\bigr)$ isapbairliuténeetcopnojluyngaôimsoens aexnpnluiclaittee,urlas

— LpLa'a **e** r **x** stoi **e** em **r** I **c** mI **ic** me **e** soe **2** nttérrteauiqtdeuieepla $\bigl($ a $r^{A O}$ sfo $o^{A A}$ mn $\bigr)$ cmtnieo'en $S$ s $t_{n}$ gédenitaélgreaotmnraiaclxiesiamebtuled $m^{A}$ éqv $Vu^{A}$ e $e_{n}$ loddpaepne $n$ s $m^{O}$ vle $e^{2}$ a $n^{A}$ rctiaaesbnlteossétargiléeeomemneétntitèrirdqeéu(geoésnniénrredétérp $A$ oeun $=$ vde $O$ aln $a^{n}$ t.elosi.

de Pascal); le maximum se traite par sa fonction de répartition, et la partie III en tire l'équivalent
$ln(n)/ln(1/q)$ de $E(V_{n})$ par comparaison série–intégrale.
— L' **exercice 3** résout l'équation fonctionnelle $f^{\prime}(x) = f(\lambda x)$ pour $\lambda \in [-1,1]$ : cas particuliers
élémentaires en partie I, solutions développables en série entière en partie II, et preuve — par la
formule de Taylor avec reste intégral — que toutes les solutions le sont en partie III. Conclusion :
$dimS_{\lambda} = 1$.

**Note de lecture.** Ce document traite les 37 questions dans l'ordre de l'énoncé et avec sa numérotation; il ne hiérarchise pas les questions par « rentabilité », et ne propose pas d'ordre de traitement
optimal. Ce qu'on peut dire de la structure du sujet, en revanche, est utile : l'énoncé multiplie les
portes d'entrée. Les parties I et II de l'exercice 1 sont indépendantes; dans l'exercice 2, la partie I
est indépendante des parties II et III, et la partie III peut se traiter en admettant les résultats de
la partie II; dans l'exercice 3, les trois parties sont indépendantes sauf la Q37, qui a besoin des
parties II et III. Aucune question n'est donc bloquée par une question antérieure non résolue : la
seule chose qui se perde, en sautant une question, est le droit de l'utiliser sans l'avoir démontrée —
auquel cas il faut écrire « on admet la question Qk » et poursuivre.
Trois nœuds techniques structurent le sujet : la caractérisation « diagonalisable $\Leftarrow\Rightarrow$ polynôme
annulateur scindé à racines simples » (Q7, Q8, Q11, Q12); le calcul par fonction génératrice puis
identification des coefficients d'une série entière (Q16, Q17); l'encadrement d'une série par des
intégrales (Q23, Q25). Ce sont les trois endroits où une hypothèse oubliée coûte tout le raisonnement.

## Exercice 1 — Réduction de matrices par blocs

**Conventions.** On note $\chi_{B} = det(XI_{p}-B)$ le polynôme caractéristique d'une matrice $B \in \mathcal{M}_{p}(\mathbb{R})$ :
c'est la convention imposée par la formule de la Q6 (avec la convention $det(B - XI_{p})$, un facteur
$(-1)^{n}$ parasite apparaîtrait). $Sp$ désigne le spectre réel.

**Partie I — Étude d'une première forme**

**Question 1**

**Stratégie.** $A = diag(1,2)$ est symétrique, donc $M$ l'est aussi : le théorème spectral conclut sans
aucun calcul. C'est la seule justification à donner ici — chercher les valeurs propres à ce stade serait
répondre à la Q2.
**Rédaction.** Ici $\left(1 0 1 0\right)$

$M = \bigl(AA AA\bigr) = \left(01 20 01 20\right) \in \mathcal{M}_{4}(\mathbb{R}).$

$0 2 0 2$

La matrice $A$ est diagonale donc symétrique : $A^{\top} = A$. Par conséquent

$M^{\top} = \bigl(AA_{\top}^{\top} AA_{\top}^{\top}\bigr) = M,$

donc $M$ est une matrice symétrique réelle. D'après la forme matricielle du théorème spectral, toute
matrice symétrique réelle est diagonalisable dans une base orthonormée, en particulier :

$M$ est diagonalisable (théorème spectral).

$\square$

**Commentaire du correcteur.** Le piège est de se lancer dans le calcul du polynôme caractéristique d'une matrice $4\times4$ alors qu'une ligne suffit. Deux points de rigueur : il faut vérifier la symétrie
de $M$ (elle vient de celle de $A$, ce n'est pas automatique pour une matrice par blocs), et le théorème
spectral s'applique aux matrices réelles symétriques — pour une matrice complexe symétrique, il est
faux.

**Question 2**

**Stratégie.** Plutôt que de développer $\chi_{M}$, on exploite la structure par blocs : les sous-espaces
$F = \{(x,x); x \in \mathbb{R}^{2}\}$ et $G = \{(x,-x); x \in \mathbb{R}^{2}\}$ sont stables, $M$ y agit respectivement comme $2A$
et comme l'application nulle, et $\mathbb{R}^{4} = F \oplus G$ pour des raisons de dimension. Cette lecture anticipe
exactement la Q5.
**Rédaction.** Pour $x,y \in \mathbb{R}^{2}$, en écrivant les vecteurs de $\mathbb{R}^{4}$ par blocs,

$M \bigl(xy\bigr) = \bigl(AA\left(xx ++ yy\right)\bigr).$

(i) Si $y = -x$, ce vecteur est nul : $G = \{(x,-x)\}$, de dimension $2$, est contenu dans $kerM$. Comme
$rg(M) = 2$ (les colonnes $1$ et $3$ de $M$ sont égales, de même que les colonnes $2$ et $4$, et les colonnes $1$
et $2$ sont libres), le théorème du rang donne $dimkerM = 4 - 2 = 2$, donc $kerM = G$ et $0$ est valeur
propre d'ordre géométrique $2$.

(ii) Si $y = x$, on obtient $M(x,x) = (2Ax,2Ax)$. Donc $(x,x)$ est vecteur propre de $M$ pour la
valeur propre $\mu$ si et seulement si $x$ est vecteur propre de $A$ pour $\mu/2$. Comme $A = diag(1,2)$ a pour
valeurs propres $1$ et $2$, associées à $e_{1} = (1,0)$ et $e_{2} = (0,1)$, on obtient les vecteurs propres

$u_{1} = (1,0,1,0)$ pour la valeur propre $2, u_{2} = (0,1,0,1)$ pour la valeur propre $4.$

(Vérification directe : $Mu_{1} = (1 + 1,0,1 + 1,0) = 2u_{1}$ et $Mu_{2} = (0,2 + 2,0,2 + 2) = 4u_{2}$.)
Les sous-espaces propres trouvés ont pour dimensions $2 + 1 + 1 = 4$ : on les a donc tous.

$Sp(M) = \{0, 2, 4\}, dimE_{0}(M) = 2, dimE_{2}(M) = dimE_{4}(M) = 1.$

$\square$

$x_{2}$
$G = kerM$

$Mu = 2u$
$u$

$x_{1}$
$Mv = 0$
$v$

$F = Vect(1,1)$

**Figure 1** – Action de $M = (_{a a}^{a a})$ dans le cas modèle $n = 1$, $A = (a)$ avec $a = 1$ : la droite $F$ des
vecteurs $(x,x)$ est dilatée d'un facteur $2a$, la droite $G$ des vecteurs $(x,-x)$ est écrasée sur $0$. C'est
le mécanisme des questions 2 et 5 : $\mathbb{R}^{2n} = F \oplus G$, $M_{\vert F} \simeq 2A$ et $M_{\vert G} = 0$.

**Commentaire du correcteur.** Deux erreurs guettent. D'abord affirmer que $kerM$ est de dimension $2$ sans le justifier : il faut le rang, ou bien exhiber deux vecteurs indépendants du noyau
et compter les dimensions à la fin. Ensuite oublier de vérifier que la somme des dimensions des
sous-espaces propres vaut $4$ : sans ce décompte, rien ne garantit qu'on a trouvé toutes les valeurs
propres. Le facteur $2$ (et non $1$) devant $A$ est le point de vigilance numérique : $2$ et $4$, pas $1$ et $2$.

**Question 3**

**Stratégie.** On peut conclure par la caractérisation spectrale (les valeurs propres trouvées en Q2
sont positives, l'une est nulle), mais le calcul direct de la forme quadratique est plus court et donne
du même coup le vecteur qui met en défaut le carac $\bigl($ tèr $\bigr)$ e défini.
$x 2 \top$
**Rédaction.** $M$ est symétrique (Q1). Soit $X =$ avec $x,y \in \mathbb{R}$ . En utilisant $A = A$ :
$y$

$X^{\top}MX = \bigl(x^{\top} y^{\top}\bigr)\bigl(AA\left(xx ++ yy\right)\bigr) = x^{\top}A(x + y) + y^{\top}A(x + y) = (x + y)^{\top}A(x + y).$

En posant $z = x + y = (z_{1},z_{2})$ et puisque $A = diag(1,2)$ :

$X^{\top}MX = z_{1}^{2} + 2z_{2}^{2} \geqslant 0.$

Ceci vaut pour tout $X \in \mathbb{R}^{4}$, donc $M$ est symétrique positive : $M \in \mathcal{S}_{4}^{+}(\mathbb{R})$ .

En revanche, $M$ n'est pas définie positive : pour $X_{0} = \bigl(-xx\bigr)$ avec $x = (1,0) /= 0$, on a $X_{0} /= 0$

et $z = x + (-x) = 0$, donc $X_{0}^{\top}MX_{0} = 0$.

$M$ est positive mais non définie positive ( $kerM /= \{0\}$).

$\square$

**Commentaire du correcteur.** Le contrôle de cohérence est immédiat : d'après la caractérisation spectrale, une matrice symétrique est positive si et seulement si son spectre est inclus dans
$\mathbb{R}_{+}$, et définie positive si et seulement s'il est inclus dans $\mathbb{R}_{+}^{\ast}$. La Q2 donne $Sp(M) = \{0,2,4\} \subset \mathbb{R}_{+}$
mais $0 \in Sp(M)$ : les deux réponses concordent. Deux fautes classiques : donner un contre-exemple
$X_{0}$ sans vérifier qu'il est non nul, et confondre « positive » et « à coefficients positifs ».

**Partie I.2 — Réduction de la matrice** $M$

**Question 4**

**Stratégie.** Pour établir qu'une matrice est inversible d'inverse donné, le plus sûr est de vérifier
le produit. En dimension finie, une seule des deux égalités $PQ = I$ ou $QP = I$ suffit; on donne les
deux, le calcul par blocs coûtant $\bigl($ deux lign $\bigr)$ es.
**Rédaction.** Posons $Q = \frac{1}{2}$ . Les blocs sont tous dans $\mathcal{M}_{n}(\mathbb{R})$, donc les tailles sont
$I_{n} -I_{n}$
$I_{n} I_{n}$
compatibles et le produit par blocs est licite. On calcule :

$QP = \frac{1}{2} \bigl(II_{n}^{n} -II_{n}^{n}\bigr)\bigl(-II_{n}^{n} II_{n}^{n}\bigr) = \frac{1}{2} \bigl(II_{n}^{n} +- II_{n}^{n} II_{n}^{n} -+ II_{n}^{n}\bigr) = \frac{1}{2} \bigl(2OI_{n}^{n} 2OI_{n}^{n}\bigr) = I_{2n},$

$PQ = \frac{1}{2} \bigl(-II_{n}^{n} II_{n}^{n}\bigr)\bigl(II_{n}^{n} -II_{n}^{n}\bigr) = \frac{1}{2} \bigl(-II_{n}^{n}++II_{n}^{n} -II_{n}^{n}++II_{n}^{n}\bigr) = I_{2n}.$

Donc $P$ est inversible et $\bigl(I -I \bigr)$
$P = \frac{1}{2} .$
$-1 n n$
$I_{n} I_{n}$

$\square$

**Commentaire du correcteur.** Question de vérification pure : toute la difficulté est de ne pas
se tromper de signe ni d'ordre des blocs (les blocs sont des matrices, elles ne commutent pas en
général — ici tout commute parce que ce sont des multiples de $I_{n}$, mais il ne faut pas en prendre
l'habitude). Écrire simplement « $detP /= 0$ donc $P$ inversible » ne répond pas : l'énoncé demande
aussi la valeur de $P^{-1}$.

**Question 5**

**Stratégie.** Il s'agit de vérifier $P^{-1}MP = D$. On calcule d'abord $MP$, puis on multiplie à gauche
par $P^{-1}$ : c'est plus court que de calculer $PD$ et de comparer.

**Rédaction.** D'abord

$MP = \bigl(AA AA\bigr)\bigl(-II_{n} II_{n}\bigr) = \bigl(AA -- AA AA ++ AA\bigr) = \bigl(OO_{n} 22AA\bigr).$

$n n n$

Puis $P^{-1}(MP) = \frac{1}{2} \bigl(II_{n}^{n} -II_{n}^{n}\bigr)\bigl(OO_{n}^{n} 22AA\bigr) = \frac{1}{2} \bigl(OO_{n}^{n} 22AA +- 22AA\bigr) = \bigl(OO_{n}^{n} O2A^{n}\bigr) = D.$

Comme $P$ est inversible (Q4), on a bien $M = PDP^{-1}$ :

$P^{-1}MP = D = \bigl(OO_{n}^{n} O2A^{n}\bigr),$ donc $M$ est semblable à $D.$

$\square$

**Remarque.** Les colonnes de $P$ s'interprètent : les $n$ premières engendrent $G = \{(x,-x)\} \subset kerM$,
les $n$ dernières engendrent $F = \{(x,x)\}$ sur lequel $M$ agit comme $2A$ — c'est exactement la figure 1,
en dimension quelconque.

**Commentaire du correcteur.** Le piège de rédaction est de « montrer » la similitude en écrivant
$M \sim D$ sans exhiber la relation de conjugaison, ou en confondant $P^{-1}MP$ et $PMP^{-1}$ : ici c'est
bien $P^{-1}MP = D$, l'autre produit ne donne pas $D$. Il faut par ailleurs rappeler que $P$ est inversible
(Q4) pour avoir le droit de parler de similitude.

**Question 6**

**Stratégie.** Deux matrices semblables ont même polynôme caractéristique : on calcule donc
$\chi_{D}$ plutôt que $\chi_{M}$. La matrice $\lambda I_{2n} - D$ est diagonale par blocs, avec $\lambda I_{n}$ en haut à gauche : $n$
développements successifs par rapport à la première colonne font sortir $\lambda^{n}$.
**Rédaction.** Comme $M$ et $D$ sont semblables (Q5), $\chi_{M} = \chi_{D}$. Soit $\lambda \in \mathbb{R}$ :

$\lambda I_{2n} - D = \bigl(\lambda OI_{n}^{n} \lambda I_{n}O-^{n}2A\bigr).$

Chacune des $n$ premières colonnes de cette matrice n'a qu'un coefficient non nul, le coefficient
diagonal $\lambda$. En développant successivement le déterminant par rapport à sa première colonne, $n$ fois
de suite, on obtient
$\chi_{M}(\lambda) = det(\lambda I_{2n} - D) = \lambda^{n} det(\lambda I_{n} - 2A).$

Or $\lambda I_{n}-2A = 2\bigl(\frac{\lambda}{2}I_{n} - A\bigr)$, et le dé $t_{n}$ ermi $\bigl($ nant est h $\bigr)$ omo $g_{n}$ ène $\bigl($ de $\bigr)$ degré $n$ en les colonnes d'une matrice
de $\mathcal{M}_{n}(\mathbb{R})$, donc $det(\lambda I_{n} - 2A) = 2 det \frac{\lambda}{2}I_{n} - A = 2 \chi_{A} \frac{\lambda}{2}$ . Finalement

$\forall\lambda \in \mathbb{R}, \chi_{M}(\lambda) = \lambda^{n} 2^{n} \chi_{A}\bigl(\frac{\lambda}{2}\bigr).$

Spectre. Un réel $\lambda$ est valeur propre de $M$ si et seulement si $\chi_{M}(\lambda) = 0$, c'est-à-dire (puisque
$2^{n} /= 0$) si et seulement si $\lambda = 0$ ou $\chi_{A}(\lambda/2) = 0$, soit $\lambda/2 \in Sp(A)$. Comme $n \geqslant 1$, le facteur $\lambda^{n}$ est
effectivement présent et $0$ est toujours valeur propre de $M$ :

$Sp(M) = \{0\} \cup 2Sp(A) = \{0\} \cup \{2\mu ; \mu \in Sp(A)\}.$

$\square$

**Commentaire du correcteur.** Trois points de vigilance. (a) La convention : avec $\chi_{A} = det(A-$
$XI)$, la formule de l'énoncé serait fausse d'un facteur $(-1)^{n}$ ; il faut donc annoncer $\chi_{A} = det(XI-A)$.
(b) Le facteur $2^{n}$ vient de l'homogénéité du déterminant, $det(2B) = 2^{n} detB$ pour $B \in \mathcal{M}_{n}(\mathbb{R})$ :
écrire $det(2B) = 2detB$ est l'erreur la plus fréquente sur ce genre de calcul. (c) Ne pas oublier le
$0$ dans le spectre, y compris quand $A$ est inversible : la réunion $\{0\} \cup 2Sp(A)$ n'est pas toujours
disjointe, mais $0$ y figure toujours.

**Question 7**

**Stratégie.** Tout repose sur une seule identité : pour $R \in \mathbb{R}[X]$, $R(D) = \Bigl(_{On}^{R(0)In} R_{(2A)}^{On}\Bigr)$, car $D$

est diagonale par blocs avec un bloc nul. On l'applique à $R = Q(X/2)$, ce qui traduit $R(D) = O_{2n}$
en exactement les deux conditions de (i). Chaque étape étant une équivalence, les deux implications
sont établies simultanément.
**Rédaction.** Étape 1 : puissances de $D$. Pour $k \geqslant 1$,

$D^{k} = \bigl(OO_{n}^{n} (2OA^{n})_{k}\bigr)$

(récurr $\bigl($ e $n_{I}$ c $e_{O}$ im $\bigr)$ médiate : $D^{k+1} = D^{k}D = \Bigl(_{On}^{On} (_{2A)}^{On}k \Bigr)\bigl(_{On}^{On} O_{2A}^{n} \bigr) = \Bigl(_{On}^{On} (_{2A)}^{On}k+1 \Bigr)$), tandis que $D^{0} =$

$I_{2n} = O_{n}^{n} I_{n}^{n}$ .
Étape 2 : polynôme en $D$. Soit $R = \sum_{k=0}^{d} r_{k}X^{k} \in \mathbb{R}[X]$. Alors

$R(D) = r_{0}I_{2n} + \sum_{k=1}^{d}r_{k}D^{k} = \bigl(rO^{0}I_{n}^{n} r_{0}I_{n} + \sum_{k=1}^{d}O^{n} r_{k}(2A)_{k}\bigr) = \bigl(R(O0)_{n}I^{n} RO(2^{n}A)\bigr).$ ( $\star$)

Étape 3 : application à $R =_{k} Q(X/2)$. Po $s_{k}$ ons $R = Q\bigl(\frac{X}{2}\bigr) = \sum_{k=0}^{d} \frac{q_{k}}{2^{k}}X^{k} \in \mathbb{R}[X]$. On a $R(0) =$
$Q(0)$ et $R(2A) = \sum_{k=0}^{d} \frac{q_{k}}{2^{k}}(2A) = \sum_{k=0}^{d} q_{k}A = Q(A)$. La relation $(\star)$ donne donc

$Q\bigl(\frac{X}{2}\bigr)(D) = \bigl(Q(O0)_{n}I^{n} QO(A^{n})\bigr).$

Une matrice par blocs est nulle si et seulement si tous ses blocs le sont, et comme $n \geqslant 1$, $Q(0)I_{n} =$
$O_{n} \Leftarrow\Rightarrow Q(0) = 0$. Par conséquent

(ii) $\Leftarrow\Rightarrow \Bigl(Q(0) = 0$ et $Q(A) = O_{n}\Bigr) \Leftarrow\Rightarrow$ (i)$.$

Chacune de ces deux étapes est une équivalence, donc (i) $\Rightarrow$ (ii) et (ii) $\Rightarrow$ (i) sont toutes deux établies.

(i) $\Leftarrow\Rightarrow$ (ii) $: \bigl[Q(A) = O_{n}$ et $Q(0) = 0\bigr] \Leftarrow\Rightarrow Q\bigl(\frac{X}{2}\bigr)(D) = O_{2n}.$

$\square$

eqtuin **C** porn **o** o **m** d $\bigl(u_{O}^{O}$ **m** i $t_{I}^{O}$ **e** l **n** a $\bigr)$, **t** c **a** co **i** en **r** d **e** qiut **d** iio **u** fnai **c** $Q$ t **o** $($ a **r** $0$ p **r**$)$ **e** p **c** $=$ a **t** r **e** a $0$ î **u**,t **r** rsea**.** nL $R$ sa $($ l $0$ af$)$ aq $I$ u $u_{n}$ teeldledanel'séfqoleunidbvalsoleecrnasciutepdtéo'romiuebuberli.egIral ulfeacuhtteeram—uesscci'oetsnrtasitptaernrétclie:séc $D$ m $a^{0}$ se $=$ n $k$ t $=Il^{2}u^{n}0$ i

à part dans la récurrence de l'étape 1, et ne pas écrire « $Q(X/2)$ est un polynôme » sans le vérifier :
la substitution $X \mapsto X/2$ envoie bien $\mathbb{R}[X]$ dans $\mathbb{R}[X]$.

**Question 8**

**Stratégie.** Diagonalisable $\Leftarrow\Rightarrow$ il existe un polynôme annulateur scindé à racines simples. La
Q7 fait passer un tel polynôme de $A$ à $D$ et réciproquement, à condition de s'assurer que $0$ est bien
racine du polynôme employé (sens direct) et que les racines restent simples après le changement de
variable $X \mapsto X/2$, ce qui est le cas car $X \mapsto 2X$ est une bijection.

**Rédaction.** $M$ et $D$ étant semblables (Q5), $M$ est diagonalisable si et seulement si $D$ l'est. Il
suffit donc de montrer : $D$ diagonalisable $\Leftarrow\Rightarrow A$ diagonalisable.
Sens $\Leftarrow$. Supposons $A$ diagonalisable et posons $\pi = \prod_{\mu\in Sp(A)}(X - \mu)$ : c'est un polynôme
annulateur de $A$, scindé à racines simples (caractérisation de la diagonalisabilité). Posons

$Q = \Bigl\{\pi$ si $0 \in Sp(A),$

$X \pi$ sinon.

Dans les deux cas $Q$ est scindé à racines simples (dans le second, $0$ n'est pas racine de $\pi$, donc la
racine $0$ ajoutée reste simple), $Q(A) = O_{n}$ et $Q(0) = 0$. L'assertion (i) est vérifiée, donc par la Q7
le polynôme $Q(X/2)$ annule $D$. Or si $Q = c\prod_{i}(X - \alpha_{i})$ avec les $\alpha_{i}$ deux à deux distincts et $c /= 0$,
alors $Q(X/2) = \frac{c}{2^{deg Q}} \prod_{i}(X - 2\alpha_{i})$ est scindé à racines simples (les $2\alpha_{i}$ sont deux à deux distincts).
Donc $D$ est diagonalisable.
Sens $\Rightarrow$. Supposons $D$ diagonalisable et posons $R = \prod_{\nu\in Sp(D)}(X - \nu)$ : polynôme annulateur
de $D$, scindé à racines simples. Posons $Q = R(2X) \in \mathbb{R}[X]$, de sorte que $Q(X/2) = R(X)$ annule
$D$ : l'assertion (ii) est vérifiée, donc par la Q7, $Q(A)\bigl(= O_{n}$. E $\bigr)$ nfin, si $R = c\prod_{j}(X - \nu_{j})$ avec les $\nu_{j}$
deux à deux distincts, alors $Q = R(2X) = c2\prod_{j}^{degR} X - \frac{\nu_{j}}{2}$ est scindé à racines simples. Donc $A$
admet un polynôme annulateur scindé à racines simples : $A$ est diagonalisable.

$M$ est diagonalisable $\Leftarrow\Rightarrow A$ est diagonalisable.

$\square$

**Remarque.** On peut aussi conclure directement : $D = diag(O_{n},2A)$ est diagonalisable si et seulement si $2A$ l'est, c'est-à-dire si et seulement si $A$ l'est. L'énoncé impose toutefois la voie polynomiale,
qui est celle que prépare la Q7.

**Commentaire du correcteur.** Deux erreurs de logique classiques. (a) Utiliser $\pi$ tel quel dans
le sens $\Leftarrow$ sans vérifier $\pi(0) = 0$ : si $A$ est inversible, $\pi(0) /= 0$ et la Q7 ne s'applique pas — il
faut multiplier par $X$, et justifier que la racine $0$ ajoutée est simple. (b) Dans le sens $\Rightarrow$, prendre
le polynôme annulateur de $D$ « quelconque » : il faut un polynôme scindé à racines simples, et il
faut vérifier que $Q = R(2X)$ le reste. Enfin, ne pas oublier la première ligne : c'est $D$, pas $M$, qu'on
manipule, et c'est la similitude de la Q5 qui autorise le transfert.

**Partie II — Étude d'une seconde forme**

**Question 9**

**Stratégie.** Récurrence sur $k$, en utilisant le produit par blocs. Le seul point délicat est l'initialisation : la formule doit être vraie pour $k = 0$, avec la convention $A^{0} = I_{n}$.
**Rédaction.** Notons $\mathcal{P}(k)$ : « $M^{k} = \bigl(OA_{n}^{k} kAA_{k}^{k}\bigr)$ ».

Initialisation. Pour $k = 0$ : $M^{0} = I_{2n} = \bigl(OI_{n}^{n} OI_{n}^{n}\bigr)$ et la formule donne $\bigl(OA_{n}^{0} 0A\cdot A_{0}^{0}\bigr) =$

$\bigl(OI_{n}^{n} OI_{n}^{n}\bigr)$ : $\mathcal{P}(0)$ est vraie.

Hérédité. Soit $k \in \mathbb{N}$ tel que $\mathcal{P}(k)$ soit vraie. Alors

$M_{k+1} = M_{k}M = \bigl(OA^{k} kAA_{k}^{k}\bigr)\bigl(OA AA\bigr) = \bigl(AO^{k}AA++kAA_{k}^{k}OO_{n} AO^{k}AA++kAA_{k}^{k}AA\bigr),$

$n n n n n$

c'est-à-dire $k_{+1} \bigl(A_{k+1} (k + 1)A_{k+1}\bigr)$
$M = k_{+1} ,$
$O_{n} A$

ce qui est $\mathcal{P}(k + 1)$.

Par récurrence :
$\forall k \in \mathbb{N}, M^{k} = \bigl(OA_{n}^{k} kAA_{k}^{k}\bigr).$

$\square$

**Commentaire du correcteur.** La récurrence doit être écrite comme telle (prédicat, initialisation, hérédité, conclusion) : « on voit que » ne vaut rien ici. Le calcul de l'hérédité doit être fait par
blocs en respectant l'ordre des facteurs — $A^{k}A = A^{k+1}$ est licite car une matrice commute avec ses
propres puissances, mais on n'a le droit à aucune autre commutation.

**Question 10**

**Stratégie.** On somme la formule de la Q9 pondérée par les coefficients de $Q$, et on reconnaît
$\sum_{k} kq_{k}A^{k} = AQ^{\prime}(A)$.

**Rédaction.** Écrivons $Q = \sum_{k=0}^{d} q_{k}X^{k}$. Par linéarité de l'écriture par blocs et d'après la Q9 :

$k \left(\left(\sum_{k=0}^{d}q_{k}A^{k} \sum_{k=0}^{d}kq_{k}A^{k}\right)\right) \left(Q(A) \sum_{k=1}^{d}kq_{k}A_{k}\right)$
$Q(M) = \sum_{k=0}^{d}q_{k}M = \left( k \right) = \left( \right).$
$O_{n} \sum_{k=0}^{d}q_{k}A O_{n} Q(A)$

Or $Q^{\prime} = \sum_{k=1}^{d} kq_{k}X^{k-1}$, donc $AQ^{\prime}(A) = \sum_{k=1}^{d} kq_{k} AA^{k-1} = \sum_{k=1}^{d} kq_{k}A^{k}$. D'où

$\forall Q \in \mathbb{R}[X], Q(M) = \bigl(QO(A_{n}) AQQ(^{\prime}A(A) )\bigr).$

$\square$

**Commentaire du correcteur.** Le terme $k = 0$ disparaît de la somme de droite (il est nul) mais
pas de celles de gauche et du bas : c'est là qu'on se trompe en décalant les indices. Noter aussi que
$AAQQ_{\prime}^{\prime}\left(AA\right)$, $=$ on $Q$ l $a^{\prime}($ c $A$ o$)$ n $A$ serivcei,. puisque $A$ commute avec tout polynôme en $A$; l'énoncé impose l'écriture

**Question 11**

**Stratégie.** La Q10 appliquée à $S$ transforme l'hypothèse $S(M) = O_{2n}$ en deux informations :
$S(A) = O_{n}$ (donc $A$ est diagonalisable, car $S$ est scindé à racines simples) et $AS^{\prime}(A) = O_{n}$ (qui
servira en Q12). Une fois $A$ diagonalisable, tout polynôme en $A$ est diagonalisable et son spectre
s'obtient en composant.
**Rédaction.** Par hypothèse $S(M) = O_{2n}$ ; d'après la Q10,

$\bigl(SO(A_{n}) ASS(^{\prime}A(A) )\bigr) = O_{2n} =\Rightarrow S(A) = O_{n}$ et $AS^{\prime}(A) = O_{n}.$ ( $\dagger$)

Ainsi $S$ est un polynôme annulateur de $A$, scindé à racines simples sur $\mathbb{R}$ : $A$ est diagonalisable.
Il existe donc $P \in GL_{n}(\mathbb{R})$ et $\Delta = diag(\mu_{1},...,\mu_{n})$, où $\mu_{1},...,\mu_{n}$ sont les valeurs propres de $A$
répétées avec multiplicité, telles que $A = P\Delta P^{-1}$.
avecP $T$ ou $($ r $\Delta$ t$)$ o $=$ ut $dkia\in g\bigl(\mathbb{N}T$, $(\mu A^{k}),=..P.,\Delta T^{k}(\mu P^{-})^{1}\bigr)$,. dAopnpclipqaurélàin $T$ éa $=$ rit $S$ é$,_{\prime}$ p:our tout $T \in \mathbb{R}[X]$, $T(A) = P T(\Delta)P^{-1}$

$1 n$

$S^{\prime}(A) = P diag\bigl(S^{\prime}(\mu_{1}),...,S^{\prime}(\mu_{n})\bigr)P^{-1}.$

La matrice $S^{\prime}(A)$ est donc semblable à une matrice diagonale : $S^{\prime}(A)$ est diagonalisable , et son
spectre est l'ensemble des coefficients diagonaux :

$Sp\bigl(S^{\prime}(A)\bigr) = \bigl\{S^{\prime}(\mu) ; \mu \in Sp(A)\bigr\} = S^{\prime}\bigl(Sp(A)\bigr).$

$\square$

**Commentaire du correcteur.** Deux précautions. (a) L'implication $(\dagger)$ utilise le fait qu'une
matrice par blocs est nulle si et seulement si chacun de ses blocs l'est; c'est immédiat, mais il faut
l'écrire, car c'est de là que sortent les deux relations dont la Q12 a besoin. (b) Le spectre de $T(A)$
e $T$ s $($ t $STp\left(ASp))(A\subset))S$ p $p$ a $($ r $T$ c $($ e $A$ q$)$ u$)$ ed $A$ anesstundisaegnosneatlisl'aébglael;itséapnesudtiatgoomnbaelirsaebnilditééfaount nsu'ar e $\mathbb{R}$ n. gIcéinélaradliqaguoenla'ilniscalubsiliiotné

de $A$ vient d'être démontrée : on peut s'en servir.

**Question 12**

**Stratégie.** $S$ est scindé à racines simples : en une racine simple, la dérivée ne s'annule pas.
Comme $Sp(A)$ est contenu dans l'ensemble des racines de $S$, le spectre de $S^{\prime}(A)$ ne contient pas $0$ :
$S^{\prime}(A)$ est inversible. La relation $AS^{\prime}(A) = O_{n}$ force alors $A = O_{n}$, et la réciproque est immédiate.
$O_{n}$ **R** (Q **é** 1 **d** 1 **a**) **c** o **t** n **io** t **n** ir**.** e $SS^{\prime}\left(AA\right)x$ es $=$ t i $0$ n,voerrs $S$ ib $($ l $A$ e.$)x$ So $=$ it $S\mu(\mu\in)xS$, $p$ d $(A$ on$)$ cet $S(x\mu/=) =0 0$ un: tvoeuctteeuvralperuorppreroapsrseocdieé. $A$ Deest $S$ r $($ a $A$ c$)$ in $=$ e

de $S$. Comme $S$ est scindé à racines simples, écrivons $S = c\prod_{i=1}^{r}(X - \alpha_{i})$ avec $c /= 0$ et les $\alpha_{i}$ deux
à deux distincts. Pour $j$ fixé,
$S^{\prime}(\alpha_{j}) = c\prod_{i/=j}(\alpha_{j} - \alpha_{i}) /= 0,$

car les $\alpha_{i}$ sont deux à deux distincts. Donc $S^{\prime}(\mu) /= 0$ pour toute valeur propre $\mu$ de $A$, c'est-à-dire
$0 \in/ Sp(S^{\prime}(A))$ d'après la Q11 :
$S^{\prime}(A)$ est inversible.

Condition nécessaire et suffisante. Supposons $M$ diagonalisable. La relation $AS^{\prime}(A) = O_{n}$ de
la Q11 donne, en multipliant à droite par $S^{\prime}(A)^{-1}$ : $A = O_{n}$. Réciproquement, si $A = O_{n}$ alors
$M = \bigl(_{On}^{On} O_{On}^{n} \bigr) = O_{2n}$, qui est diagonale donc diagonalisable. D'où

$M = \bigl(OA_{n} AA\bigr)$ est diagonalisable $\Leftarrow\Rightarrow A = O_{n}.$

$\square$

$M$ diagonalisable
$\exists S$ scindé à racines simples, $S(M) = O_{2n}$

Q10 : $S(M) = \bigl(SO(A_{n}) ASS(^{\prime}A(A) )\bigr)$

$S(A) = O_{n} \prime$
$AS (A) = O_{n}$
$\Rightarrow A$ diagonalisable

$S$ à racines simples $\Rightarrow S^{\prime}(\mu) /= 0$
$\Rightarrow S^{\prime}(A) \in GL_{n}(\mathbb{R})$

$A = O_{n}$

**Figure 2** – Enchaînement logique de la partie II : la Q10 scinde l'hypothèse en deux, la branche
gauche fournit la diagonalisabilité de $A$ (donc l'inversibilité de $S^{\prime}(A)$), la branche droite fournit
l'équation $AS^{\prime}(A) = O_{n}$ ; leur conjonction donne $A = O_{n}$.

**Commentaire du correcteur.** L'inclusion $Sp(A) \subset \{$ racines de $S\}$ n'est pas décorative : sans
elle, rien n'interdirait à $S^{\prime}$ de s'annuler en une valeur propre de $A$. Le calcul $S^{\prime}(\alpha_{j}) = c\prod_{i/=j}(\alpha_{j} -\alpha_{i})$
est la traduction exacte de « racine simple » et mérite d'être écrit. Enfin, la question demande une
condition nécessaire et suffisante : la réciproque, si triviale soit-elle, doit figurer sur la copie. On
notera que le résultat est cohérent avec l'intuition : pour $A /= O_{n}$, la matrice $M$ contient un « bloc
de Jordan » $\bigl(_{0 \mu}^{\mu \ast}\bigr)$ qui interdit la diagonalisabilité.
## Exercice 2 — Autour de la loi géométrique

$]$ **C** $0,$ **o** $1$ **n** $[$ **v**. **entions.** $X \hookleftarrow\rightarrow \mathcal{G}(p)$ signifie $X(\Omega) = \mathbb{N}^{\ast}$ et $P(X = k) = pq^{k-1}$ pour $k \in \mathbb{N}^{\ast}$, avec $q = 1 - p \in$

**Partie I — Étude de la variable aléatoire** $S_{n}$

**Question 13**

**Stratégie.** Double inclusion : la minoration $X_{k} \geqslant 1$ donne $S_{n} \geqslant n$, et tout entier $k \geqslant n$ est
effectivement atteint avec probabilité strictement positive.
**Rédaction.** Chaque $X_{k}$ est à valeurs dans $\mathbb{N}^{\ast}$, donc $S_{n} = \sum_{k=1}^{n} X_{k}$ est à valeurs entières et
$S_{n} \geqslant n$ : $S_{n}(\Omega) \subset \{k \in \mathbb{N} ; k \geqslant n\}$.
Réciproquement, soit $k \geqslant n$. L'événement $(X_{1} = k - n + 1) \cap (X_{2} = 1) \cap \cdot\cdot\cdot \cap (X_{n} = 1)$ est
inclus dans $(S_{n} = k)$ et, par indépendance, sa probabilité vaut $pq^{k-n} \times p^{n-1} = p^{n}q^{k-n} > 0$. Donc
$P(S_{n} = k) > 0$ et $k \in S_{n}(\Omega)$.

$S_{n}(\Omega) = \{k \in \mathbb{N} ; k \geqslant n\} = \left[n,+\infty\left[.$

$\square$

**Commentaire du correcteur.** Le piège est de répondre $\mathbb{N}^{\ast}$ ou $\mathbb{N}$ : la loi géométrique choisie ici
commence à $1$ (« rang du premier succès »), pas à $0$. La double inclusion est attendue : il ne suffit
pas de dire « $S_{n} \geqslant n$ », il faut vérifier que toutes les valeurs $\geqslant n$ sont prises.

**Question 14**

**Stratégie.** Résultats de cours pour $X_{1}$, puis linéarité de l'espérance (sans hypothèse) et additivité
de la variance (avec indépendance deux à deux, qui découle de l'indépendance mutuelle).
**Rédaction.** Pour $X_{1} \hookleftarrow\rightarrow \mathcal{G}(p)$, le cours donne

$E(X_{1}) = \frac{1}{p}, V (X_{1}) = \frac{q}{p^{2}}.$

Toutes les $X_{k}$ suivent la même loi, donc ont ces mêmes espérance et variance, toutes deux finies. Par
linéarité de l'espérance (aucune hypothèse d'indépendance requise) :

$E(S_{n}) = \sum_{k=1}^{n}E(X_{k}) = E(S_{n}) = \frac{n}{p} .$

Les variables $X_{1},...,X_{n}$ sont mutuellement indépendantes, donc deux à deux indépendantes, et de
variance finie; la variance d'une somme finie de variables deux à deux indépendantes est la somme
des variances :
$V (S_{n}) = \sum_{k=1}^{n}V (X_{k}) = V (S_{n}) = \frac{nq}{p^{2}} = \frac{n(1 - p)}{p^{2}} .$

$\square$

**Commentaire du correcteur.** L'erreur récurrente est d'écrire $V (S_{n}) = nV (X_{1})$ sans mentionner l'indépendance — c'est précisément l'hypothèse qui fait tomber les covariances. À l'inverse,
i $S$ nvo $\rightarrow$ qu $n$ erplr'einsqduéepesnûdreamnceentp,oeutrl'lo'enspréertaronucveee $E$ st $($ i $S$ nu$)$ ti $\rightarrow$ le. $n$ C,o $V$ n $($ t $S$ rôl$)$ e $\rightarrow$ de $0$ c.ohérence : avec $p \rightarrow 1$ ( $q \rightarrow 0$),
$n n n$

**Question 15**

**Stratégie.** Le rayon de convergence est la borne supérieure des $r \geqslant 0$ tels que $(a_{k}r^{k})$ soit bornée.
Il suffit donc d'exhiber la bornitude en $r = 1$, immédiate puisque les $P(Y = k)$ sont des probabilités.
**Rédaction.** Posons $a_{k} = P(Y = k)$ pour $k \in \mathbb{N}$. Pour tout $k$, $0 \leqslant a_{k} \leqslant 1$, donc la suite
$(a_{k} \cdot 1^{k})_{k\in\mathbb{N}} = (a_{k})_{k\in\mathbb{N}}$ est bornée (par $1$).
Par définition, le rayon de convergence $R$ de $\sum_{k\geqslant0} a_{k}t^{k}$ est la borne supérieure dans $[0,+\infty]$ de
l'ensemble des réels $r \geqslant 0$ tels que $(a_{k}r^{k})$ soit bornée. Comme $1$ appartient à cet ensemble, $R \geqslant 1$.

$R \geqslant 1,$ donc $G_{Y}$ est définie au moins sur $] - 1,1[.$

$\square$

**Remarque.** On peut aussi invoquer la convergence de $\sum_{k} P(Y = k) = 1$ (le système complet
d'événements $(Y = k)_{k\in\mathbb{N}}$ est de probabilité totale $1$), qui donne la convergence en $t = 1$, donc
$R \geqslant 1$.

**Commentaire du correcteur.** Il ne faut surtout pas conclure $R = 1$ : le rayon peut être
strictement plus grand (pour $Y$ bornée, $R = +\infty$), et l'énoncé ne demande qu'une minoration. La
justification par « $(a_{k})$ est bornée » est plus économique que par la convergence en $1$, mais les deux
sont recevables.

**Question 16**

**Stratégie.** La fonction génératrice d'une somme de deux variables indépendantes à valeurs dans
$\mathbb{N}$ est le produit des fonctions génératrices; on l'étend à $n$ variables par récurrence, en s'appuyant
sur le lemme des coalitions pour l'indépendance de $S_{n-1}$ et $X_{n}$. Reste à calculer $G_{X1}$, somme d'une
série géométrique.
**Rédaction.** Soit $t \in] - 1,1[$.
Étape 1 : produit des fonctions génératrices. Montrons par récurrence sur $m$ que $G_{Sm} = \prod_{k=1}^{m} G_{X_{k}}$
sur $] - 1,1[$. Pour $m = 1$ c'est immédiat. Supposons la propriété au rang $m - 1$ ( $2 \leqslant m \leqslant n$).
Les variables $X_{1},...,X_{n}$ étant mutuellement indépendantes, le lemme des coalitions assure que
$S_{m-1} = X_{1} + \cdot\cdot\cdot + X_{m-1}$ et $X_{m}$ sont indépendantes. Comme elles sont à valeurs dans $\mathbb{N}$, le cours
donne $G_{Sm} = G_{Sm-1+Xm} = G_{Sm-1}G_{Xm}$, d'où le résultat. Ainsi

$G_{Sn}(t) = \prod_{k=1}^{n}G_{X_{k}}(t) = \bigl(G_{X1}(t)\bigr)^{n}$

(la dernière égalité car les $X_{k}$ ont toutes la même loi, donc la même fonction génératrice).
convÉetragpeee2t : calcul de $G_{X1}$. Pour $\vert t\vert < 1$, on a $\vert qt\vert \leqslant \vert t\vert < 1$, donc la série géométrique de raison $qt$

$G_{X1}(t) = \sum_{k=1}^{+\infty}P(X_{1} = k)t^{k} = \sum_{k=1}^{+\infty}pq^{k-1}t^{k} = pt\sum_{k=1}^{+\infty}(qt)^{k-1} = \frac{pt}{1 - qt}.$

(Le terme $k = 0$ est nul puisque $P(X_{1} = 0) = 0$.) En reportant :

$\forall t \in] - 1,1[, G_{Sn}(t) = \bigl(\frac{pt}{1 - qt}\bigr)^{n} .$

$\square$

**Commentaire du correcteur.** Trois points. (a) L'indépendance de $S_{m-1}$ et $X_{m}$ n'est pas
donnée par l'énoncé : elle se déduit de l'indépendance mutuelle par le lemme des coalitions, qu'il
feasuttancqoumismeecr.ar(b $0$) $<$ La $q$ co $<$ nd $1$ itieotn $\vert t\vert\vert qt<\vert <1$. $1$ (dco)itLêetrfaecvtéeruirfié $t$ eaauvannutmdéerasotemumr evrielnatsdéruiedgéécoamlaégteri $X$ que $\geqslant$; el $1$ le;
$1$
avec la convention « nombre d'échecs » ( $X \geqslant 0$) on trouverait $p/(1 - qt)$. Un contrôle immédiat :
$G_{Sn}(1) = (p/(1 - q))^{n} = 1$.

**Question 17**

**Stratégie.** On développe $(1-qt)^{-n}$ grâce au développement en série entière usuel de $(1+x)^{\alpha}$ avec
$\alpha = -n$, on multiplie par $(pt)^{n}$ (décalage d'indice), puis on identifie avec $G_{Sn}(t) = \sum_{k} P(S_{n} = k)t^{k}$
par unicité du développement en série entière.
**Rédaction.** Développement. Pour $\alpha \in \mathbb{R}$ et $\vert x\vert < 1$, le cours donne

$(1 + x)^{\alpha} = \sum_{j=0}^{+\infty} \frac{\alpha(\alpha - 1)\cdot\cdot\cdot(\alpha - j + 1)}{j!} x^{j}.$

Prenons $\alpha = -n$ et $x = -qt$, licite car $\vert qt\vert < 1$ pour $t \in] - 1,1[$. Le coefficient d'indice $j$ vaut

$\frac{(-n)(-n - 1)\cdot\cdot\cdot(-n - j + 1)}{j!}(-q)^{j} = \frac{(-1)^{j} n(n + 1)\cdot\cdot\cdot(n + j - 1)}{j!}(-1)^{j}q^{j} = \bigl(n +jj - 1\bigr)q^{j},$

car $n(n + 1)\cdot\cdot\cdot(n + j - 1) = \frac{(n + j - 1)!}{(n - 1)!}$. Donc, pour $t \in] - 1,1[$,

$(1 - qt)^{-n} = \sum_{j=0}^{+\infty}\bigl(n +jj - 1\bigr)q^{j}t^{j},$ puis $(pt)^{n}(1 - qt)^{-n} = \sum_{j=0}^{+\infty}\bigl(n +jj - 1\bigr)p^{n}q^{j} t^{n+j}.$

obtiIednetntification. Posons $k = n + j$, c'est-à-dire $j = k - n$; comme $\bigl(_{j}^{n+j-1}\bigr) = \bigl(_{k-n}^{k-1}\bigr) = \bigl(_{n-1}^{k-1}\bigr)$, on

$G_{Sn}(t) = \sum_{k=n}^{+\infty}\bigl(nk -- 11\bigr)p^{n}q^{k-n} t^{k}.$

Par ailleurs $G_{Sn}(t) = \sum_{k=0}^{+\infty} P(S_{n} = k)t^{k}$ sur $] - 1,1[$ (Q15, $R \geqslant 1$). Deux séries entières de rayon
$\geqslant 1$ ayant la même somme sur $] - 1,1[$, l'unicité du développement en série entière donne l'égalité
des coefficients : $\bigl(k - 1\bigr)$
$\forall k \geqslant n, P(S_{n} = k) = p^{n} q^{k-n}$
$n - 1$
(et $P(S_{n} = k) = 0$ pour $k < n$, conformément à la Q13). $\square$

$n = 3$, $p = 0,3$ : loi de Pascal (binomiale négative)

$0.1 E(S3) = n/p = 10$

$)k 7.5 \cdot 10^{-2}$
$=$
$S^{3} 5 \cdot 10^{-2}$
$($
$P -_{2}$
$2.5 \cdot 10$

$0$
$3 4 5 6 7 8 9 10 11 12 13 14 15$
$k$

$k$ **F** po **i** $=$ **g** ly **u** n $7$ **r** o, **e** mesi **3** palé–rpaLrnèocsi.ed $n$ e$/Sp^{n}=$ po $1$ u $0$ r(Q $n$ 1 $=$ 4) $3$. Leta $p$ dé $=$ cr $0$ o$,$ i $3$ ss:ansuceppeostrtg $\left[$ éo $3$ m$,+$ é $\infty$ tri $\left[$ qu(eQ1d3e),ramisaoxnim $q$ u $=$ m $0$ a$,7$ u àvouisninfaagceteduer

$\bigl(_{n+j}$ **C** $\bigr)$ **ommentaire du correcteur.** Le point technique est le coefficient binomial : $\bigl(_{j}^{n+j-1}\bigr)\bigl(_{k}e_{-}t_{1}$ n $\bigr)$ on

$j$ , et il faut opérer proprement le changement d'indice $k = n + j$ ainsi que la symétrie $k_{-n} =$
$\bigl($ a $C^{k n}$ u $o^{- -}$ tn $o^{1 1}$ t $\bigr)$ rri.ôsLeleeà:pipdooeinuntrtidfi $n$ ee $=$ rrilge $1$ usoecunorerffieestctriole'unuvtnesic— $P$ it $($ é $S$ ladsu $=$ imd $k$ ép$)$ vlee $=$ loég $p$ pa $q$ p $l_{k}$ e $i_{-}$ tm $é_{1}$ e,dnleatselsonoimsgéémroieemseénntteriièsqruueffie:.rca'ietstpalessseaunlsacreguthméeonrtèmque.i

$1$

**Partie II — Loi de la variable aléatoire** $V_{n}$

**Question 18**

**Stratégie.** Somme d'une série géométrique, ou passage au complémentaire. On rédige la première.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. La famille $(X_{1} = j)_{j\geqslant k+1}$ est constituée d'événements deux à deux
incompatibles, donc, par $\sigma$-additivité,
$+\infty$
$P(X_{1} > k) = \sum_{j=k+1}^{+\infty}P(X_{1} = j) = \sum_{j=k+1}^{+\infty}pq^{j-1} = pq\sum_{i=0}^{k i}q = \frac{pq^{k}}{1 - q} = \frac{pq^{k}}{p} = q^{k},$

la série géométrique de raison $q \in]0,1[$ étant convergente.

$\forall k \in \mathbb{N}^{\ast}, P(X_{1} > k) = q^{k}$ (et aussi pour $k = 0$)$.$

$\square$

**Commentaire du correcteur.** Le décalage d'indice $j - 1 = k + i$ est l'endroit où l'on perd un
facteur $q$. Interprétation utile pour la suite : $q^{k} = P($ les $k$ premières épreuves sont des échecs$)$, ce qui
est la propriété d'absence de mémoire. La formule vaut également pour $k = 0$ ( $P(X_{1} > 0) = 1 = q^{0}$),
ce dont la Q20 aura besoin.

**Question 19**

**Stratégie.** $(V_{n} \leqslant k)$ est l'intersection des $(X_{i} \leqslant k)$ : c'est tout l'intérêt de passer par le maximum.
L'indépendance mutuelle donne le produit.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. Par définition du maximum,

$(V_{n} \leqslant k) = \bigcap_{i=1}^{n}(X_{i} \leqslant k).$

Les variables $X_{1},...,X_{n}$ étant mutuellement indépendantes, les événements $(X_{i} \leqslant k)$, $1 \leqslant i \leqslant n$, le
sont aussi, donc

$P(V_{n} \leqslant k) = \prod_{i=1}^{n}P(X_{i} \leqslant k) = \bigl(P(X_{1} \leqslant k)\bigr)^{n} = \bigl(1 - P(X_{1} > k)\bigr)^{n}.$

D'après la Q18, $P(X_{1} > k) = q^{k}$, d'où

$\forall k \in \mathbb{N}^{\ast}, P(V_{n} \leqslant k) = \Bigl(1 - q^{k}\Bigr)^{n} .$

$\square$
luaneq **C** uine **o** ts **m** etiros **m** nec **e** t: **n** ioi **t** ln **a**.f **i** a **r** Lu **e**'tin **d** ld **u**'éécp **c** rei **o** rn **r** ed **r**,a **e** en **c** tc **t** e **e** n **u** ees **r** pt**.** aiLns'déliagsapcleiotnnésfaodbn'éldevrépenoeaumvreecfnatclasto $($ rr $V$ eis $l^{n}$ aetr $\leqslant$ i;ont $k$ o$)$ up $=$ toeus $\bigcap$ rle $\left($ s $XV_{n}X^{i}\leqslant\geqslant$ a $k$ y $k$ a $\right)$ n,etsqtmuliêemnc'eœeslutori **p**,d **a** lee **s**

$i$
produit devient une puissance $n$-ième.

**Question 20**

**Stratégie.** On établit d'abord la majoration $1 - (1 - q^{k})^{n} \leqslant nq^{k}$ (factorisation de $1 - u^{n}$), qui
donne la convergence. Puis on démontre la formule des queues $E(V_{n}) = \sum_{k\geqslant0} P(V_{n} > k)$ à partir
d'une double somme **finie**, ce qui évite tout théorème d'interversion.
**Rédaction.** Notons, pour $k \in \mathbb{N}$, $\varphi_{n}(k) = 1 - (1 - q^{k})^{n}$. D'après la Q19 (et pour $k = 0$ : $V_{n} \geqslant 1$
donc $P(V_{n} \leqslant 0) = 0 = (1 - q^{0})^{n}$), on a pour tout $k \in \mathbb{N}$

$P(V_{n} > k) = 1 - P(V_{n} \leqslant k) = 1 - (1 - q^{k})^{n} = \varphi_{n}(k).$

**Étape 1 : majoration.** Pour $u \in [0,1]$, $1-u^{n} = (1-u)\sum_{j=0}^{n-1} u^{j} \leqslant n(1-u)$. Avec $u = 1-q^{k} \in [0,1]$,
il vient
$0 \leqslant \varphi_{n}(k) \leqslant nq^{k}.$ ( $\ast$)

La série géométrique $\sum_{k} q^{k}$ converge ( $0 < q < 1$), donc $\sum_{k\geqslant0} \varphi_{n}(k)$ converge, de somme majorée
par $n/(1 - q) = n/p$.

Étape 2 : espérance finie. $V_{n}$ est à valeurs dans $\mathbb{N}^{\ast}$. Pour $N \geqslant 1$, en échangeant deux sommes
finies :

$\sum_{k=1}^{N}k P(V_{n} = k) = \sum_{k=1 j=0}^{N k-1}\sum P(V_{n} = k) = \sum_{j=0 k=j+1}^{N-1}\sum^{N} P(V_{n} = k) = \sum_{j=0}^{N-1}\Bigl(P(V_{n} > j) - P(V_{n} > N)\Bigr),$

c'est-à-dire
$\sum_{k=1}^{N}k P(V_{n} = k) = \sum_{j=0}^{N-1}\varphi_{n}(j) - N \varphi_{n}(N).$ ( $\ast\ast$)

Comme $\varphi_{n}(N) \geqslant 0$, on en déduit $\sum_{k=1}^{N} kP(V_{n} = k) \leqslant \sum_{j=0}^{N-1} \varphi_{n}(j) \leqslant n/p$ : la séri $\bigl($ e à termes po $\bigr)$ sitifs
$\sum_{k} kP(V_{n} = k)$ a ses sommes partielles majorées, donc elle converge. La famille $kP(V_{n} = k) k_{\in\mathbb{N}^{\ast}}$
est donc sommable : $V_{n}$ est d'espérance finie.
(croÉistsaapnece3s:cpoamspsaagreéeàs,l $0$ a $<$ lim $q$ it $<$ e. $1$ D).'aEpnrèfsai $($ s $\ast$ a$)$ n,t $0N\leqslant\rightarrow N\varphi+^{n}\infty(N$ d$)$ a $\leqslant$ ns $n(N\ast\ast q),^{N}$ l,esetd $N$ eu $qx^{N}$ m $\rightarrow$ em $0$ brqeusacnodnv $N$ er $\rightarrow$ gen $+$ t $\infty$ et

$V_{n}$ est d'espérance finie et $E(V_{n}) = \sum_{k=0}^{+\infty}\Bigl(1 - \bigl(1 - q^{k}\bigr)^{n}\Bigr).$

$\square$

**Commentaire du correcteur.** L'erreur à éviter est d'admettre la « formule des queues »
$E(V ) = \sum_{k\geqslant0} P(V > k)$ sans la justifier, alors qu'elle est exactement ce que la question demande
d'établir. La rédaction ci-dessus ne manipule que des sommes finies avant le passage à la limite :
aucun théorème d'interversion n'est requis. Attention aussi au terme $k = 0$ de la somme : il vaut
$1 - (1 - q^{0})^{n} = 1$, il ne s'annule pas. Enfin, la majoration $1 - u^{n} \leqslant n(1 - u)$ sur $[0,1]$ resservira à la
question 22, pour l'intégrabilité de $\varphi_{n}$ : elle mérite d'être isolée.

**Question 21**

**Stratégie.** L'indication de l'énoncé donne la marche à suivre : $(V_{n} \leqslant k - 1)$ est inclus dans
$(V_{n} \leqslant k)$, et $(V_{n} = k)$ est la différence des deux. On applique ensuite la Q19.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$. Comme $(V_{n} \leqslant k - 1) \subset (V_{n} \leqslant k)$ et

$(V_{n} \leqslant k) = (V_{n} \leqslant k - 1) \sqcup (V_{n} = k)$ (réunion disjointe)$,$

l'additivité donne $P(V_{n} = k) = P(V_{n} \leqslant k) - P(V_{n} \leqslant k - 1)$.
D'après la Q19, $P(V_{n} \leqslant k) = (1 - q^{k})^{n}$ pour $k \geqslant 1$, et $P(V_{n} \leqslant 0) = 0 = (1 - q^{0})^{n}$. Donc, pour
tout $k \in \mathbb{N}^{\ast}$,
$\bigl( k\bigr)^{n} \bigl( k-1\bigr)^{n} \mathbb{N}\ast$
$\frac{P(V_{n} = k) = 1 - q - 1 - q , V_{n}(\Omega) = .}{= 1) = (1 - q)^{n} = p^{n}, et P(V = k) = 0 pour k \in/ \mathbb{N}^{\ast}.}$

En particulier $P(V_{n} n \square$

$n = 3$**,** $q = 0,7$ **: loi du maximum de trois lois géométriques**

$0.15$
$)$
$k$
$= 0.1$
$3$
$V($
$P 5 \cdot 10^{-2}$

$0$
$1 2 3 4 5 6 7 8 9 10 11 12 13 14 15$
$k$

**Figure 4** – Loi de $V_{n}$ pour $n = 3$, $q = 0,7$ (Q21). Le mode est en $k = 4$; la queue reste géométrique
de raison $q$, ce qui explique que $E(V_{n})$ ne croisse que logarithmiquement en $n$ (Q25).

**Commentaire du correcteur.** La faute serait d'écrire directement $P(V_{n} = k) = P(V_{n} \leqslant$
$k$ fa$)$ u$-$ t a $P$ u $($ s $Vs^{n}$ i t $\leqslant$ ra $k$ ite$-$ r $1k)=$ sa $1$ ns(ljausctoifinevrenl'tiinocnlu $qs_{0}$ io $=$ n $1(Vd^{n}$ o $\leqslant$ nn $k$ e $-$ bi $1$ en$) \subset P\left(VV_{n}^{n} \leqslant\leqslant0k\right)$, $=$ qu $0$ i),aeuttocroinseclluaresoquusetrlaactfaiomni.llIel

obtenue est bien une loi : on vérifie que $\sum_{k=1}^{K} P(V_{n} = k) = (1 - q^{K})^{n} \rightarrow 1$ par télescopage.

**Partie III — Équivalent de l'espérance de** $V_{n}$

**Question 22**

**Stratégie.** $\varphi_{n}$ est la composée de $x \mapsto q^{x}$ (décroissante) et de $v \mapsto 1 - (1 - v)^{n}$ (croissante
sur $[0,1]$); le calcul de la dérivée est tout aussi rapide. L'intégrabilité vient de la même majoration
$\varphi_{n}(x) \leqslant nq^{x}$ qu'en Q20, $x \mapsto q^{x}$ étant intégrable puisque $lnq < 0$.
**Rédaction.** Pour $x \geqslant 0$, $q^{x} = e^{xlnq} \in]0,1]$, donc $1 - q^{x} \in [0,1[$ et $\varphi_{n}(x) = 1 - (1 - q^{x})^{n}$ est
bien définie; $\varphi_{n}$ est de classe $\mathcal{C}^{1}$ sur $[0,+\infty[$ comme composée de fonctions usuelles.
Décroissance. Pour $x \geqslant 0$,

$\varphi_{n}^{\prime}(x) = -n\bigl(1 - q^{x}\bigr)^{n-1} \times \bigl( - q^{x} lnq\bigr) = n ln(q)q^{x}\bigl(1 - q^{x}\bigr)^{n-1}.$

Or $q \in]0,1[$ donc $lnq < 0$, tandis que $n > 0$, $q^{x} > 0$ et $(1 - q^{x})^{n-1} \geqslant 0$. Donc $\varphi_{n}^{\prime} \leqslant 0$ :
$\varphi_{n}$ est décroissante sur $[0,+\infty[$ .

Intégrabilité. $\varphi_{n}$ est continue et positive sur $[0,+\infty[$. Avec $u = 1 - q^{x} \in [0,1]$, la factorisation
$1 - u^{n} = (1 - u)\sum_{j=0}^{n-1} u^{j} \leqslant n(1 - u)$ donne

$\forall x \geqslant 0, 0 \leqslant \varphi_{n}(x) \leqslant nq^{x} = ne^{xlnq}.$

La fonction $x \mapsto e^{xlnq}$ est intégrable sur $[0,+\infty[$ car $lnq < 0$ ( $\int_{0}^{+\infty} e^{xlnq}dx = -1/lnq$). Par le
théorème de comparaison des fonctions positives,

$\varphi_{n}$ est intégrable sur $[0,+\infty[,$ et $0 \leqslant \int_{0}^{+\infty} \varphi_{n}(x)dx \leqslant \frac{-n}{lnq}.$

$\square$

**Commentaire du correcteur.** Deux pièges de signe. (a) Dans le calcul de $\varphi_{n}^{\prime}$, la dérivée de
$x \mapsto q^{x} = e^{xlnq}$ est $q^{x} lnq$, négative : les deux signes moins se compensent et $\varphi_{n}^{\prime}$ est du signe de $lnq$,
donc négative. (b) L'intégrabilité exige une domination valable au voisinage de $+\infty$; la majoration
brutale $\varphi_{n} \leqslant 1$ ne suffit évidemment pas. Le cas $n = 1$ ( $\varphi_{1}(x) = q^{x}$) est un bon contrôle : tout est
explicite.

**Question 23**

**Stratégie.** $\varphi_{n}$ est décroissante et positive : sur $[k,k+1]$, elle est encadrée par $\varphi_{n}(k+1)$ et $\varphi_{n}(k)$.
On intègre, on somme, et on reconnaît $E(V_{n}) = \sum_{k\geqslant0} \varphi_{n}(k)$ (Q20).
**Rédaction.** D'après la Q20, $E(V_{n}) = \sum_{k=0}^{+\infty} \varphi_{n}(k)$, la série étant convergente.

**Minoration.** $\varphi_{n}$ étant décroissante, pour $k \in \mathbb{N}$ et $x \in [k,k + 1]$ on a $\varphi_{n}(x) \leqslant \varphi_{n}(k)$, donc en
intégrant sur $[k,k + 1]$ (segment de longueur $1$) :

$\int_{k}^{k+1} \varphi_{n}(x)dx \leqslant \varphi_{n}(k).$

Econnvseormgemnat,nlt'inptoéugrra $k$ ledpear $0$ laà Q $K$ 22(,rlealastéiorine pdaerClahaQsl2e0s)) :puis en faisant $K \rightarrow +\infty$ (les deux suites

$\int_{0}^{+\infty} \varphi_{n}(x)dx \leqslant \sum_{k=0}^{+\infty}\varphi_{n}(k) = E(V_{n}).$

**Majoration.** De même, pour $k \geqslant 1$ et $x \in [k -1,k]$, $\varphi_{n}(k) \leqslant \varphi_{n}(x)$, donc $\varphi_{n}(k) \leqslant \int_{k-1}^{k} \varphi_{n}(x)dx$.
En sommant pour $k$ de $1$ à $K$ puis en passant à la limite :

$\sum_{k=1}^{+\infty}\varphi_{n}(k) \leqslant \int_{0}^{+\infty} \varphi_{n}(x)dx.$

Comme $\varphi_{n}(0) = 1 - (1 - q^{0})^{n} = 1$, on obtient $E(V_{n}) = 1 + \sum_{k\geqslant1} \varphi_{n}(k) \leqslant 1 + \int_{0}^{+\infty} \varphi_{n}$. Finalement

$\int_{0}^{+\infty} \varphi_{n}(x)dx \leqslant E(V_{n}) \leqslant 1 + \int_{0}^{+\infty} \varphi_{n}(x)dx.$

$\square$

$n = 3$, $q = 0,7$ : comparaison série–intégrale

$x^{n}) 1$
$q$ rectangles : $\sum_{k\geqslant0} \varphi n(k) = E(Vn)$
$- 0.75$ courbe : $\int_{0}^{+\infty} \varphi n$
$1($
$-$
$1 0.5$
$=$
$)$
$x(_{n} 0.25$
$\varphi$
$0$
$0 1 2 3 4 5 6 7 8 9 10 11 12$
$x$

**Figure 5** – Question 23 : la fonction $\varphi_{n}$ étant décroissante, le rectangle $[k,k+1]\times[0,\varphi_{n}(k)]$ recouvre
l'aire sous la courbe sur $[k,k + 1]$, d'où $\int_{0}^{+\infty} \varphi_{n} \leqslant E(V_{n})$. En décalant les rectangles d'un cran vers
la gauche (et en isolant $\varphi_{n}(0) = 1$), on obtient la majoration $E(V_{n}) \leqslant 1 + \int_{0}^{+\infty} \varphi_{n}$.

**Commentaire du correcteur.** La décroissance de $\varphi_{n}$ (Q22) est l'hypothèse cruciale : sans elle,
aucun des deux encadrements n'a lieu. Deux vigilances : l'écart d'un cran entre les deux sommes (à
gauche on part de $k = 0$, à droite de $k = 1$) est exactement ce qui produit le « $+1$ » du membre
de droite, et il faut justifier le passage à la limite dans les inégalités entre sommes partielles, ce qui
suppose la convergence des deux côtés — acquise en Q20 et Q22.

**Question 24**

**Stratégie.** On effectue le changement de variable sur un segment $[0,A]$, où tout est licite, puis
on fait tendre $A$ vers $+\infty$ : cela établit simultanément la convergence de $\int_{0}^{1} \frac{1-u^{n}}{1-u}du$ et l'égalité
demandée. On observe au passage que $\frac{1-u^{n}}{1-u} = \sum_{j=0}^{n-1} u^{j}$ est un polynôme, donc l'intégrale de gauche
est faussement impropre.
**Rédaction.** Convergence. Pour $u \in [0,1[$,

$n-1$
$\frac{1 - u^{n}}{1 - u} = \sum_{j=0}^{j}u ,$

qui est une fonction polynomiale, donc continue sur $[0,1]$ tout entier. L'intégrale $\int_{0}^{1} \frac{1-u^{n}}{1-u}du$ est donc
faussement impropre en $1$ : elle converge, et

$\int_{0}^{1} \frac{1 - u^{n}}{1 - u} du = \sum_{j=0 0}^{n-1}\int^{1} u^{j} du = \sum_{j=0}^{n-1} \frac{1}{j + 1} = \sum_{k=1}^{n} \frac{1}{k}.$ ( $\#$)

Changement de variable. Soit $A > 0$. Posons $\psi(x) = 1 - q^{x} = 1 - e^{xlnq}$ ; $\psi$ est de classe $\mathcal{C}^{1}$ et
strictement croissante sur $[0,A]$, avec $\psi(0) = 0$, $\psi(A) = 1 - q^{A}$, et

$\psi^{\prime}(x) = -ln(q)q^{x} = -ln(q)\bigl(1 - \psi(x)\bigr).$

Avec $u = \psi(x)$, donc $du = -ln(q)(1 - u)dx$, et comme $\varphi_{n}(x) = 1 - \psi(x)^{n}$ :

$A A$
$\int_{0}^{A} \varphi_{n}(x)dx = \int_{0}^{1-q} \bigl(1 - u^{n}\bigr) \frac{du}{-ln(q)(1 - u)} = \frac{-1}{lnq} \int_{0}^{1-q} \frac{1 - u^{n}}{1 - u} du.$

(Le changement de variable est licite : $\psi$ est une bijection de classe $\mathcal{C}^{1}$ de $[0,A]$ sur $[0,1-q^{A}] \subset [0,1[$,
et l'intégrande est continue.)
Quand $A \rightarrow +\infty$, $1 - q^{A} \rightarrow 1$; le me $m_{j}$ bre de droite tend vers $\frac{-1}{lnq} \int_{0}^{1} \frac{1-u^{n}}{1-u}du$ par continuité de
l'intégrale de la fonction continue $\sum_{j<n} u$ sur $[0,1]$, et le membre de gauche tend vers $\int_{0}^{+\infty} \varphi_{n}$
(Q22). D'où

$\int_{0}^{+\infty} \varphi_{n}(x)dx = \frac{-1}{lnq} \int_{0}^{1} \frac{1 - u^{n}}{1 - u} du,$ soit $\int_{0}^{1} \frac{1 - u^{n}}{1 - u} du = -ln(q)\int_{0}^{+\infty} \varphi_{n}(x)dx.$

En combinant avec $(\#)$ :

$\int_{0}^{+\infty} \varphi_{n}(x)dx = \frac{1}{-lnq} \sum_{k=1}^{n} \frac{1}{k} = \frac{H_{n}}{ln(1/q)}.$

$\square$

**Commentaire du correcteur.** Trois points. (a) Le signe : $lnq < 0$, donc $-1/lnq > 0$ — un
résultat négatif pour une intégrale de fonction positive signalerait une erreur. (b) Travailler sur $[0,A]$
puis passer à la limite évite d'avoir à invoquer un théorème de changement de variable pour intégrale
impropre; c'est la rédaction la plus sûre. (c) La reconnaissance de $\frac{1-u^{n}}{1-u}$ comme somme géométrique
finie règle d'un coup la convergence et le calcul : c'est le cadeau de la question, et c'est elle qui fait
apparaître $H_{n} = \sum_{k=1}^{n} 1/k$, dont l'énoncé vient de donner l'équivalent.

**Question 25**

**Stratégie.** La Q24 donne la valeur exacte de l'intégrale, la Q23 l'encadrement, et le résultat
admis $H_{n} \sim lnn$ conclut : l'intégrale tendant vers $+\infty$, le « $+1$ » du membre de droite devient
négligeable.
**Rédaction.** Notons $I_{n} = \int_{0}^{+\infty} \varphi_{n}(x)dx$. D'après la Q24,

$I_{n} = \frac{1}{-lnq} \sum_{k=1}^{n} \frac{1}{k},$

et le résultat admis donne $\sum_{k=1}^{n} \frac{1}{k} \sim lnn$, donc $I_{n} \sim \frac{lnn}{-lnq}$. En particulier $I_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow +\infty$, et $I_{n} > 0$

pour tout $n \geqslant 1$.
L'encadrement de la Q23 s'écrit $I_{n} \leqslant E(V_{n}) \leqslant 1 + I_{n}$, d'où, en divisant par $I_{n} > 0$ :

$1 \leqslant \frac{E(V_{n})}{I_{n}} \leqslant 1 + \frac{1}{I_{n}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1.$

Par le théorème d'encadrement, $\frac{E(V_{n})}{I_{n}} \rightarrow 1$, c'est-à-dire $E(V_{n}) \sim I_{n}$. Par transitivité de la relation

d'équivalence :
$E(V_{n}) n_{\rightarrow}\sim_{+\infty} \frac{lnn}{-lnq} = \frac{lnn}{ln(1/q)} = \frac{lnn}{-ln(1 - p)}.$

$\square$

$1 1$
**Remarque.** Contrôle numérique (hors copie) : pour $p = 0,3$ et $n = 3$, on a $I_{3} = \frac{1+_{2}+_{3}}{-ln0,7} \approx 5,14$
et $E(V_{3}) \approx 5,64$, bien situé entre $I_{3}$ et $1 + I_{3} \approx 6,14$. Le résultat est cohérent avec l'intuition : le
maximum de $n$ variables à queue géométrique ne croît que logarithmiquement, alors que la somme
$S_{n}$ croît linéairement (Q14).

**Commentaire du correcteur.** L'erreur de méthode consiste à conclure « $E(V_{n}) \sim I_{n}$ car
éé $E$ qc $($ ru $V$ ii $r^{n}$ vea$)E$ l$-$ en $(V$ t $Ie^{n}$ s$)$ q $\leqslant\sim$ ue $l1n$ si $n$ »e$/$ ls $l$ la $n$ ens $q$ st,eqdnuidrieesneqtruaveietr $I$ s $n^{n}$ lé'gi $\rightarrow$ nafitinf $+$.i. $\infty$ ELn'efi:rnrdee«uur $\sim$ xd $l$ se $n$ uci $n$ atel»csusdlaocnnosntlsaliastceodniàffstéoaruenbntleciee $1$ r$/$ eles $l$ t $n$ s $($ ib $1$ go$/$ nr $q$ en$)$ déneee $l$ n $n$ reé $q$ pseootnndàt

$n$
pas : l'énoncé demande un équivalent simple, pas un ordre de grandeur.
## Exercice 3 — Résolution d'une équation différentielle non ordinaire

Rn $\lambda$' $x$ ae.pstpepladseuln'éenéoqnucaét:io $\lambda$ n $\in$ di $[$ ff$-$ é $1$ r$,$ e $1$ n$]$ t,ieeltle $S^{\lambda}$ or $=$ din $\{$ a $f$ ir$:$ e $\mathbb{R}$: $\rightarrow f^{\prime}(\mathbb{R}x)$ dyéreisvtabrelelié$;$ e $\forall$ à $x$ l $\in$ a $\mathbb{R}$ va$,$ le $fu^{\prime}$ r $(x$ d$)$ e $=ff$ e $($ n $\lambda x$ u$)$ n $\}$.auLt'réequpaotiinotn,

Partie I — Généralités

**Question 26**

**Stratégie.** Caractérisation d'un sous-espace vectoriel : partie non vide (elle contient la fonction
nulle) et stable par combinaison linéaire.
**Rédaction.** Inclusion. Par définition, $S_{\lambda} \subset \mathcal{D}(\mathbb{R},\mathbb{R})$.

Non-vacuité. La fonction nulle $0$ est dérivable et vérifie $0^{\prime}(x) = 0 = 0(\lambda x)$ pour tout $x$, donc
$\widetilde \widetilde \widetilde$
$0 \in S_{\lambda}$.
$\widetilde$

Stabilité. Soient $f,g \in S_{\lambda}$ et $(\alpha,\beta) \in \mathbb{R}^{2}$. La fonction $h = \alpha f+\beta g$ est dérivable sur $\mathbb{R}$ (combinaison
linéaire de fonctions dérivables) et, pour tout $x \in \mathbb{R}$,

$h^{\prime}(x) = \alpha f^{\prime}(x) + \beta g^{\prime}(x) = \alpha f(\lambda x) + \beta g(\lambda x) = h(\lambda x).$

Donc $h \in S_{\lambda}$.
$S_{\lambda}$ est un sous-espace vectoriel de $\mathcal{D}(\mathbb{R},\mathbb{R}).$

$\square$

**Commentaire du correcteur.** Question de cours : la seule chose à ne pas oublier est de vérifier
que $h$ est dérivable (c'est une condition d'appartenance à $S_{\lambda}$, pas seulement l'équation) et de traiter
la combinaison linéaire d'un coup plutôt qu'en deux temps.

**Question 27**

**Stratégie.** Pour $\lambda = 1$, $(E_{1})$ est l'équation différentielle linéaire du premier ordre $y^{\prime} = y$ : le
cours donne l'ensemble des solutions.
**Rédaction.** Pour $\lambda = 1$, $f \in S_{1}$ signifie : $f$ est dérivable sur $\mathbb{R}$ et $f^{\prime}(x) = f(x)$ pour tout
$x \in \mathbb{R}$, c'est-à-dire $f^{\prime} - f = 0$. C'est l'équation différentielle linéaire homogène du premier ordre à
coefficients constants $y^{\prime}-y = 0$, dont l'ensemble des solutions sur $\mathbb{R}$ est la droite vectorielle engendrée
par $x \mapsto e^{x}$ :
$S_{1} = \bigl\{x \mapsto Ce^{x} ; C \in \mathbb{R}\bigr\} = Vect(exp), dimS_{1} = 1.$

$\square$

**Commentaire du correcteur.** Aucune subtilité, à une réserve près : l'énoncé ne suppose $f$ que
dérivable, ce qui est exactement l'hypothèse du théorème de résolution de $y^{\prime} = ay$ — inutile donc de
supposer $f$ de classe $\mathcal{C}^{1}$. Répondre « $f = exp$ » sans la constante multiplicative, ou oublier de dire
qu'il s'agit de toutes les solutions, serait incomplet.

**Question 28**

**Stratégie.** Pour $\lambda = 0$, le membre de droite est la constante $f(0)$ : la dérivée de $f$ est constante,
donc $f$ est affine. Il reste à écrire la condition sur les coefficients (analyse puis synthèse).
**Rédaction.** Analyse. Soit $f$ vérifiant $(E_{0})$ : pour tout $x \in \mathbb{R}$, $f^{\prime}(x) = f(0 \times x) = f(0)$. Ainsi $f^{\prime}$
est constante, égale au réel $c = f(0)$. La fonction $x \mapsto f(x) - cx$ est dérivable sur l'intervalle $\mathbb{R}$, de
dérivée nulle, donc constante : il existe $b \in \mathbb{R}$ tel que $f(x) = cx + b$ pour tout $x$. Donc $f$ est affine.
De plus $b = f(0) = c$, d'où
$\forall x \in \mathbb{R}, f(x) = c(x + 1).$

Synthèse. Réciproquement, soit $c \in \mathbb{R}$ et $f : x \mapsto c(x + 1)$. Elle est dérivable, $f^{\prime}(x) = c$ et
$f(0 \times x) = f(0) = c$ : $f$ vérifie bien $(E_{0})$.

$S_{0} = \bigl\{x \mapsto c(x + 1) ; c \in \mathbb{R}\bigr\} = Vect(x \mapsto x + 1), dimS_{0} = 1.$

$\square$

**Commentaire du correcteur.** Deux étourderies fréquentes : conclure $S_{0} =$ {fonctions affines}
(faux : la condition $b = c$ élimine une dimension sur les deux), et justifier « $f^{\prime}$ constante donc $f$ affine
» sans invoquer le fait que $\mathbb{R}$ est un intervalle — sur une réunion d'intervalles disjoints, une dérivée
nulle n'impose pas une constante globale. La synthèse est indispensable : c'est elle qui prouve que
l'ensemble décrit est exactement $S_{0}$.

**Question 29**

**Stratégie.** Pour $\lambda = -1$, $f^{\prime}(x) = f(-x)$ : le membre de droite est dérivable (composée de $f$
et de $x \mapsto -x$), donc $f^{\prime}$ l'est aussi, et une seconde dérivation fait apparaître $f^{\prime\prime} = -f$. On résout
ensuite l'équation linéaire du second ordre, puis on sélectionne par synthèse.
**Rédaction.** $f$ est deux fois dérivable. Soit $f$ vérifiant $(E_{-1})$. La fonction $g : x \mapsto f(-x)$ est
dérivable sur $\mathbb{R}$ (composée de $x \mapsto -x$, dérivable, et de $f$, dérivable), de dérivée $g^{\prime}(x) = -f^{\prime}(-x)$.
Or $f^{\prime} = g$, donc $f^{\prime}$ est dérivable : $f$ est deux fois dérivable, et pour tout $x \in \mathbb{R}$,

$f^{\prime\prime}(x) = g^{\prime}(x) = -f^{\prime}(-x) = -f\bigl( - (-x)\bigr) = -f(x),$

où l'on a réutilisé $(E_{-1})$ au point $-x$. Ainsi $\prime^{\prime}$ .
$\prime_{\prime} \frac{f + f = 0}{+ y = 0 a po} 2$

Résolution puis synthèse. L'équation $y$ ur équation caractéristique $r + 1 = 0$, de
racines $\pm i$ : ses solutions réelles sur $\mathbb{R}$ sont les $x \mapsto \alpha cosx + \beta sinx$, $(\alpha,\beta) \in \mathbb{R}^{2}$. Une telle fonction
appartient à $S_{-1}$ si et seulement si, pour tout $x \in \mathbb{R}$,

$f^{\prime}(x) = f(-x) \Leftarrow\Rightarrow -\alpha sinx + \beta cosx = \alpha cosx - \beta sinx \Leftarrow\Rightarrow (\beta - \alpha)cosx + (\beta - \alpha)sinx = 0.$

En évaluant en $x = 0$, on obtient $\beta - \alpha = 0$; réciproquement, si $\beta = \alpha$ la relation est vérifiée pour
tout $x$. D'où

$S_{-1} = \bigl\{x \mapsto \alpha(cosx + sinx) ; \alpha \in \mathbb{R}\bigr\} = Vect(cos+sin), dimS_{-1} = 1.$

$\square$

**Commentaire du correcteur.** La faute majeure serait de conclure $S_{-1} =$ {solutions de $y^{\prime\prime}+y =$
$0$} : l'implication démontrée n'est qu'un sens, et la condition $\alpha = \beta$ divise la dimension par deux. La
deuxième subtilité est le calcul de $f^{\prime\prime}$ : la dérivée de $x \mapsto f(-x)$ vaut $-f^{\prime}(-x)$ (le signe de la dérivée
de la composée), et il faut ensuite réappliquer $(E_{-1})$ au point $-x$ pour faire réapparaître $f(x)$.
Contrôle : $f = cos+sin$ donne $f^{\prime}(x) = cosx - sinx$ et $f(-x) = cosx - sinx$ : les deux coïncident.

**Partie II — Solutions développables en série entière**

Dans toute cette partie, $\lambda /= 0$ (et $\vert\lambda\vert \leqslant 1$).

**Question 30**

**Stratégie.** Les coefficients sont tous non nuls (car $\lambda /= 0$) : la règle de d'Alembert s'applique
directement, et le rapport tend vers $0$.
$\frac{n(n-1)}{2}$
**Rédaction.** Posons $a_{n} = \frac{\lambda}{n!}$ pour $n \in \mathbb{N}$. Comme $\lambda /= 0$, on a $a_{n} /= 0$ pour tout $n$. Alors

$\vert\frac{a_{n+1}}{a_{n}}\vert = \frac{\vert\lambda\vert}{(n + 1)!}^{\frac{(n+1)n}{2}} \times \frac{n!}{\vert\lambda\vert}_{\frac{n(n-1)}{2}} = \frac{\vert\lambda\vert}{n + 1}^{\frac{n(n+1)-n(n-1)}{2}} = \frac{\vert\lambda\vert^{n}}{n + 1},$

puisque $\frac{n(n+1)}{2} - \frac{n(n-1)}{2} = n$. Or $\vert\lambda\vert \leqslant 1$, donc $0 \leqslant \frac{\vert\lambda\vert^{n}}{n+1} \leqslant \frac{1}{n+1} \rightarrow 0$.

La règle de d'Alembert pour les séries entières donne alors un rayon de convergence $R = +\infty$
(limite du rapport nulle) :

$R = +\infty :$ la série entière $\sum_{n\geqslant0}\lambda^{\frac{n(n-1)}{2}} \frac{x^{n}}{n!}$ converge pour tout $x \in \mathbb{R}.$

$\square$

**Commentaire du correcteur.** La règle de d'Alembert exige $a_{n} /= 0$ à partir d'un certain rang :
c'est ici que sert l'hypothèse $\lambda /= 0$, et il faut le dire. Le calcul de l'exposant $\frac{n(n+1)}{2} - \frac{n(n-1)}{2} = n$ est
le seul endroit où l'on peut se tromper. On peut aussi conclure sans d'Alembert, par la majoration
$\vert a_{n}x^{n}\vert \leqslant \frac{\vert x\vert^{n}}{n!}$ (valable car $\vert\lambda\vert \leqslant 1$) et la convergence de la série exponentielle.

**Question 31**

**Stratégie.** On dérive terme à terme (licite sur l'intervalle ouvert de convergence, ici $\mathbb{R}$), et
on compare avec la série de $\varphi(\lambda x)$ : les deux ont le même coefficient général, grâce à l'identité
$\frac{m(m-1)}{2} + m = \frac{m(m+1)}{2}$.

**Rédaction.** La série entière définissant $\varphi$ a un rayon infini (Q30), donc $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur
$\mathbb{R}$ — en particulier dérivable — et sa dérivée s'obtient par dérivation terme à terme :

$\varphi^{\prime}(x) = \sum_{n\geqslant1}\lambda^{\frac{n(n-1)}{2}} \frac{nx^{n-1}}{n!} = \sum_{n\geqslant1}\lambda^{\frac{n(n-1)}{2}} \frac{x^{n-1}}{(n - 1)!} \sum_{m\geqslant0}^{m=n-1}= \lambda^{\frac{(m+1)m}{2}} \frac{x^{m}}{m!}.$

Par ailleurs, pour tout $x \in \mathbb{R}$ (la série converge en $\lambda x$ puisque $R = +\infty$),

$\varphi(\lambda x) = \sum_{m\geqslant0}\lambda^{\frac{m(m-1)}{2}} \frac{(\lambda x)^{m}}{m!} = \sum_{m\geqslant0}\lambda^{\frac{m(m-1)}{2}+m}\frac{x^{m}}{m!} = \sum_{m\geqslant0}\lambda^{\frac{m(m+1)}{2}} \frac{x^{m}}{m!},$

car $\frac{m(m-1)}{2} + m = \frac{m(m-1)+2m}{2} = \frac{m(m+1)}{2}$.

Les deux sommes coïncident terme à terme, donc $\varphi^{\prime}(x) = \varphi(\lambda x)$ pour tout $x \in \mathbb{R}$ :

$\varphi \in S_{\lambda}.$

$\square$

**Commentaire du correcteur.** La dérivation terme à terme doit être justifiée par le théorème
sur la somme d'une série entière (valable sur l'intervalle ouvert de convergence, ici $\mathbb{R}$ tout entier).
Le changement d'indice $m = n - 1$ et l'identité $\frac{m(m-1)}{2} + m = \frac{m(m+1)}{2}$ sont le cœur du calcul : c'est
cette identité qui explique le choix, à première vue mystérieux, de l'exposant $\frac{n(n-1)}{2}$.

**Question 32**

**Stratégie.** On écrit les deux membres de $(E_{\lambda})$ comme sommes de séries entières de rayon infini,
puis on identifie les coefficients par unicité du développement en série entière.
**Rédaction.** Supposons $f = \sum_{n\geqslant0} a x^{n}$ (rayon infini) solution de $(E_{\lambda})$. Par dérivation terme à
$f^{\prime}(x) = \sum_{n\geqslant1}^{n}na_{n}x^{n-1} = \sum_{n\geqslant0}(n + 1)a_{n+1}x^{n},$
terme sur $\mathbb{R}$,

série entière de rayon infini. D'autre part, pour tout $x \in \mathbb{R}$,

$f(\lambda x) = \sum_{n\geqslant0}a_{n}\lambda^{n}x^{n},$

série entière de rayon infini elle aussi (elle converge pour tout $x$ puisque celle de $f$ converge en $\lambda x$).
L'égalité $f^{\prime}(x) = f(\lambda x)$ pour tout $x \in \mathbb{R}$ signifie que ces deux séries entières ont la même somme
sur $\mathbb{R}$; par unicité du développement en série entière, leurs coefficients sont égaux :

$\forall n \in \mathbb{N}, (n + 1)a_{n+1} = \lambda^{n}a_{n}.$

$\square$

**Commentaire du correcteur.** Le décalage d'indice dans $f^{\prime}$ est l'unique difficulté calculatoire :
le coefficient de $x^{n}$ dans $f^{\prime}$ est $(n + 1)a_{n+1}$, pas $na_{n}$. Le point de rigueur est l'invocation explicite
de l'unicité du développement en série entière; sans elle, l'identification des coefficients n'est pas
justifiée.

**Question 33**

**Stratégie.** Double implication. Le sens direct résout la récurrence de la Q32, qui détermine tous
les $a_{n}$ à partir de $a_{0}$ et donne $f = a_{0}\varphi$. Le sens réciproque découle de la Q31 et du fait que $S_{\lambda}$ est
un espace vectoriel (Q26).
**Rédaction.** Sens $\Rightarrow$. Supposons $f$ solution de $(E_{\lambda})$. Montrons par récurrence sur $n \in \mathbb{N}$ que
$\frac{n(n-1)}{2}$
$a_{n} = a_{0} \frac{\lambda}{n!}$. C'est vrai pour $n = 0$ (les deux membres valent $a_{0}$). Si c'est vrai au rang $n$, la Q32

donne
$\frac{n(n-1)}{2} \frac{n(n-1)}{2} \frac{n(n+1)}{2}$
$a_{n+1} = \frac{\lambda^{n}}{n + 1}a_{n} = \frac{\lambda^{n}}{n + 1} \cdot a_{0}\frac{\lambda}{n!} = a_{0} \frac{\lambda +^{n}}{(n + 1)!} = a_{0} \frac{\lambda}{(n + 1)!},$

ce qui est la formule au rang $n + 1$. Par conséquent, pour tout $x \in \mathbb{R}$,

$f(x) = \sum_{n\geqslant0}a_{n}x^{n} = a_{0} \sum_{n\geqslant0}\lambda^{\frac{n(n-1)}{2}} \frac{x^{n}}{n!} = a_{0} \varphi(x),$

donc $f = a_{0}\varphi \in Vect(\varphi)$.
Sens $\Leftarrow$. D'après la Q31, $\varphi \in S_{\lambda}$ ; d'après la Q26, $S_{\lambda}$ est un sous-espace vectoriel, donc stable
par multiplication par un scalaire : $Vect(\varphi) \subset S_{\lambda}$. Toute fonction de $Vect(\varphi)$ est donc solution de
$(E_{\lambda})$.
$f$ est solution de $(E_{\lambda}) \Leftarrow\Rightarrow f \in Vect(\varphi).$
$\square$

**Commentaire du correcteur.** L'équivalence demande vraiment les deux sens : le sens direct
seul ne prouve pas que $\varphi$ est solution. Dans la récurrence, l'identité $\frac{n(n-1)}{2} + n = \frac{n(n+1)}{2}$ réapparaît
(comme en Q31); c'est le même mécanisme. Noter enfin que ce résultat ne conclut pas encore
l'exercice : il ne concerne que les solutions développables en série entière, ce que la partie III va lever.

Partie III — Détermination de toutes les solutions

Dans toute cette partie, $\lambda /= 0$, $\vert\lambda\vert \leqslant 1$, et $f \in S_{\lambda}$.

**Question 34**

**Stratégie.** Récurrence sur $n$. L'hérédité consiste à dériver l'identité $f^{(n)}(t) = \lambda^{\frac{n(n-1)}{2}}f(\lambda^{n}t)$ : la
dérivée de $t \mapsto f(\lambda^{n}t)$ fait sortir un facteur $\lambda^{n}$ et, par $(E_{\lambda})$, transforme $f^{\prime}$ en $f$ évaluée en $\lambda^{n+1}t$.

**Rédaction.** Notons $\mathcal{P}(n)$ : « $f$ est de classe $\mathcal{C}^{n}$ sur $\mathbb{R}$ et $\forall t \in \mathbb{R}, f^{(n)}(t) = \lambda^{\frac{n(n-1)}{2}}f(\lambda^{n}t)$ ».

Initialisation ( $n = 0$). $f$ est dérivable donc continue : $f$ est de classe $\mathcal{C}^{0}$. Et $f^{(0)}(t) = f(t) =$
$\lambda^{0}f(\lambda^{0}t)$, l'exposant valant $\frac{0\times(-1)}{2} = 0$. Donc $\mathcal{P}(0)$ est vraie.

Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{P}(n)$ soit vraie. La fonction $t \mapsto f(\lambda^{n}t)$ est dérivable sur $\mathbb{R}$ (composée
de $t \mapsto \lambda^{n}t$, dérivable, et de $f$, dérivable), de dérivée

$t \mapstochar-\rightarrow \lambda^{n}f^{\prime}(\lambda^{n}t)^{(E}=^{\lambda)} \lambda^{n}f\bigl(\lambda \cdot \lambda^{n}t\bigr) = \lambda^{n}f\bigl(\lambda^{n+1}t\bigr),$

où $(E_{\lambda})$ a été appliquée au point $\lambda^{n}t$. Donc $f^{(n)}$ est dérivable et

$f^{(n+1)}(t) = \lambda^{\frac{n(n-1)}{2}} \cdot \lambda^{n}f\bigl(\lambda^{n+1}t\bigr) = \lambda^{\frac{n(n-1)}{2}+n}f\bigl(\lambda^{n+1}t\bigr) = \lambda^{\frac{n(n+1)}{2}}f\bigl(\lambda^{n+1}t\bigr),$

ce qui est la formule voulue au rang $n + 1$ (l'exposant $\frac{(n+1)n}{2}$ est bien celui de $\mathcal{P}(n + 1)$). Enfin
$f^{(n+1)}$ est continue, comme composée et produit de fonctions continues, donc $f$ est de classe $\mathcal{C}^{n+1}$ :
$\mathcal{P}(n + 1)$ est vraie.

Par récurrence :

$\frac{\forall n \in , f est de classe \mathcal{C} sur et \forall t \in , f (t) = \lambda f \lambda t .}{\infty}\mathbb{N} n \mathbb{R} \mathbb{R} (^{n)} \frac{n(n-1)}{2} \bigl( n \bigr)$

En particulier $f$ est de classe $\mathcal{C}$ sur $\mathbb{R}$, ce qui autorise l'emploi de la formule de Taylor admise par
l'énoncé. $\square$

**Commentaire du correcteur.** Le prédicat doit contenir les deux affirmations (régularité et
formule) : c'est la régularité qui se propage, et c'est elle dont la Q36 a besoin pour appliquer la
formule de Taylor. Le facteur $\lambda^{n}$ produit par la dérivation de la composée est l'endroit où l'on perd
le résultat si l'on va trop vite. Écrire « $f$ est $\mathcal{C}^{\infty}$ car $f^{(n)}$ existe pour tout $n$ » sans récurrence ne
constitue pas une preuve.

**Question 35**

cpoamr **S** $s$ p $u$ **t** a **r** $p$ r **a** $é_{[-}$ e **t** $s_{a}$ **é**$._{,}g_{a]}$ **ie** $\vert f$**.** $\vert$ O(cnarm $\vert$ a $\lambda$ j $\vert$ o $\leqslant$ re $1\Vert gr^{n}$ a $\Vert m^{\infty}$ è $n^{,[-}e^{a}\lambda^{,a] n+}$ i $n^{1}t$ dédpaennsd $[$ a$-$ m $a$ m$,a$ e$]$ n),tedte $\vert xt -$: l $t$ a $\vert$ f $\leqslant$ or $2$ m $a$ u.lOe ndecolancQlu3t4pbaorrcnreoi $\vert$ s $fs^{(}a^{n}n^{+}c^{1}e^{)}$ s $\vert$

**Rédaction.** Soient $a > 0$ et $x \in [-a,a]$ fixés. La fonction $f$ est continue sur le segment $[-a,a]$
(imQp34o)r,ted)o.nc y est bornée : posons $M_{a} = sup_{[-a,a]} \vert f\vert < +\infty$ (le sup est atteint, mais seule la finitude

$n_{+}S_{1}$ oit $t \in [-a,a]$ et $n_{n}\in_{+1}\mathbb{N}$. D'après la Q3 $4_{n},_{+}f_{1}^{(n+1)}(t) = \lambda^{\frac{(n+1)n}{2}}f(\lambda_{\frac{(n+1)n}{2}}^{n+1}t)$. Comme $\vert\lambda\vert \leqslant 1$, on a

$\vert\lambda t\vert \leqslant \vert t\vert \leqslant a$, donc $\lambda t \in [-a,a]$ et $\vert f(\lambda t)\vert \leqslant M_{a}$ ; de plus $\vert\lambda \vert \leqslant 1$. Donc

$\vert f^{(n+1)}(t)\vert \leqslant M_{a}.$

Par ailleurs $x,t \in [-a,a]$ donne $\vert x - t\vert \leqslant 2a$. Par conséquent

$\forall t \in [-a,a], \vert g_{n}(t)\vert = \frac{\vert x - t\vert^{n}}{n!}\vert f^{(n+1)}(t)\vert \leqslant \frac{(2a)^{n}}{n!} M_{a},$

d'où
$\Vert g_{n} - 0\Vert_{\infty,[-a,a]} \leqslant \frac{(2a)^{n}}{n!} M_{a}.$

Or, à $a$ fixé, $\frac{(2a)^{n}}{n!} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$ (croissances comparées : c'est le terme général de la série exponentielle,

convergente). Le majorant tend vers $0$ et ne dépend pas de $t$ :

$(g_{n})_{n\in\mathbb{N}}$ converge uniformément vers la fonction nulle sur $[-a,a].$

$\square$

$n$ bo:rn **C** cé' **o** ee.s **m** tS **m** la'nh **e** sy **n** p **t** co **a** ett **i** h **r** te **e** èshe **d** y **u** $\vert$ p $\lambda$ o **c** $\vert$ t **o** $\leqslant$ h **r** è **r** s $1$ **e** e **c** q( **t** pu **e** a **u** ir **r** la**.** exLdeeomnppnoleien, t $\lambda$ encl $=$ écoe $2$ ns)tfi,nqlauanetdléa $\lambda m^{n}$ m $o^{+}$ n $a^{1}$ sj $t$ otrrdaaattniioosnnleds'eceoff $\vert$ m $fo^{(}$ n $p^{n}$ d $a^{+}$ r $c^{1}$ e $t^{)}\vert$— $[$ e$-$ st $a$ e$,$ tu $a$ nl$]$ eifoorùréms $f$ uelteeasntt

aussi. Deuxième point : la borne $M_{a}$ existe parce que $f$ est continue sur un segment ; il faut le dire,
la seule dérivabilité sur $\mathbb{R}$ ne donne pas la bornitude sur $\mathbb{R}$.

**Question 36**

**Stratégie.** La formule de Taylor admise exprime l'écart entre $f(x)$ et sa somme de Taylor d'ordre
$nf$ ecnomtomuet $\int_{0}^{x}$ poi $gn_{n}$ t.. La Q35 majore cet écart par $\vert x\vert\Vert g_{n}\Vert_{\infty} \rightarrow 0$ : la série de Taylor converge donc vers

**Rédaction.** $f$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ (Q34), donc la formule de Taylor admise s'applique : pour
tout $x \in \mathbb{R}$ et tout $n \in \mathbb{N}$,

$f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}x^{k} = \int_{0}^{x} \frac{(x - t)^{n}}{n!}f^{(n+1)}(t)dt = \int_{0}^{x} g_{n}(t)dt.$

Fapixpoanrtsie $x$ nt $\in$ à $\mathbb{R}[-$ e $a$ t$,a$ p$]$ o,sdoonnsc, $a$ d $=$'ap $\vert x$ rè $\vert$ s $+$ la $1$ Q $>$ 35 $0$,, de sorte que $x \in [-a,a]$. Tout $t$ compris entre $0$ et $x$

$\vert\int_{0}^{x} g_{n}(t)dt\vert \leqslant \vert x\vert \times \Vert g_{n}\Vert_{\infty,[-a,a]} \leqslant \vert x\vert \frac{(2a)^{n}}{n!}M_{a} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Donc $\sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}x^{k} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow f(x)$ : la série $\sum_{k\geqslant0} \frac{f^{(k)}(0)}{k!}x^{k}$ converge, de somme $f(x)$. Ceci vaut pour

tout $x \in \mathbb{R}$ :

$f$ est développable en série entière sur $\mathbb{R}, f(x) = \sum_{k=0}^{+\infty} \frac{f^{(k)}(0)}{k!}x^{k} (x \in \mathbb{R}).$

De plus, la Q34 en $t = 0$ donne $f^{(k)}(0) = \lambda^{\frac{k(k-1)}{2}}f(0)$, donc

$f = f(0)\varphi.$

$\square$

**Commentaire du correcteur.** Le raisonnement doit être mené à $x$ fixé, en choisissant ensuite
$a$ traevnafiollnecqtiuoensduer $x$ un(icsieg $a$ m $=$ en $\vert x$ t. $\vert+$ La $1$)m:acj'oersatticoenq $\vert$ u $\int_{0}^{x}$ i p $g$ erm $\vert \leqslant$ et $\vert$ d $x$ e $\vert\Vert$ c $g$ ou $\Vert$ vrirv $\mathbb{R}$ auttoauutsesnitpieoruarlo $x$ rs $<$ q $0$ ue(ll'ainQté3g5ranlee

$n n \infty$
est alors orientée à l'envers), d'où la valeur absolue. Enfin, « la série de Taylor converge » ne suffit
pas : il faut qu'elle converge vers $f$, et c'est exactement ce que dit la nullité de la limite du reste.

**Question 37**

**Stratégie.** La partie III montre que toute solution est développable en série entière sur $\mathbb{R}$; la
partie II montre que les solutions développables en série entière sont exactement les multiples de $\varphi$.
La conjonction donne $S_{\lambda} = Vect(\varphi)$, et $\varphi /= 0$ donne la dimension.
**Rédaction.** Supposons $\lambda /= 0$ (hypothèse des parties II et III).
Inclusion $S_{\lambda} \subset Vect(\varphi)$. Soit $f \in S_{\lambda}$. D'après la Q36, $f$ est développable en série entière sur $\mathbb{R}$,
c'est-à-dire somme d'une série entière de rayon de convergence infini; d'après la Q33 (appliquée à
ce développement), $f$ est solution de $(E_{\lambda})$ si et seulement si $f \in Vect(\varphi)$ — ici $f$ est solution, donc
$f \in Vect(\varphi)$. (La Q36 le donne d'ailleurs explicitement : $f = f(0)\varphi$.)
Inclusion réciproque. $Vect(\varphi) \subset S_{\lambda}$ par les Q31 et Q26.
Donc $S_{\lambda} = Vect(\varphi)$. Enfin $\varphi(0) = 1 /= 0$, donc $\varphi$ n'est pas la fonction nulle et la famille $(\varphi)$ est
libre : c'est une base de $S_{\lambda}$.

Pour $\lambda \in [-1,1] \backslash \{0\} : S_{\lambda} = Vect(\varphi)$ et $dimS_{\lambda} = 1.$

$\square$

**Remarque.** Le cas $\lambda = 0$, exclu des parties II et III, a été traité en Q28 : $S_{0} = Vect(x \mapsto x+1)$ est
également de dimension $1$. La conclusion $dimS_{\lambda} = 1$ vaut donc pour tout $\lambda \in [-1,1]$. Deux contrôles
de cohérence avec la partie I : pour $\lambda = 1$, $\varphi(x) = \sum x^{n}/n! = e^{x}$, on retrouve $S_{1} = Vect(exp)$ (Q27);
pour $\lambda = -1$, les exposants $(-1)^{n(n-1)/2}$ suivent le motif $+,+,-,-,+,+,...$ et

$\varphi(x) = 1 + x - \frac{x^{2}}{2!} - \frac{x^{3}}{3!} + \frac{x^{4}}{4!} + \frac{x^{5}}{5!} - \cdot\cdot\cdot = cosx + sinx,$

on retrouve $S_{-1} = Vect(cos+sin)$ (Q29).

$\lambda = 1$ : $\varphi = exp 4 y$

$\lambda = 1_{2}$ : $\varphi$ (série tronquée)
$3$
$\lambda = 0$ : $x \mapsto x + 1$ (Q28)
$\lambda = -1$ : $cos+sin 2$

$1$
$\frac{x}{-3 -2 -1 1}$

$-1$

**Figure 6** – Le générateur $\varphi$ de $S_{\lambda}$ pour quatre valeurs de $\lambda$. Toutes ces fonctions valent $1$ en $0$ et
ont une dérivée valant $1$ en $0$ (car $\varphi^{\prime}(0) = \varphi(0) = 1$). Quand $\lambda$ décroît de $1$ à $-1$, on passe de la
croissance exponentielle à l'oscillation, en passant par la droite affine $x \mapsto x + 1$ ( $\lambda = 0$, cas exclu
des parties II et III mais traité en Q28). La courbe $\lambda = \frac{1}{2}$ est tracée à partir des six premiers termes
de la série, suffisants sur cet intervalle.

**Commentaire du correcteur.** Il faut articuler explicitement les deux parties : la partie II
à elle seule ne donne que la dimension de l'espace des solutions développables en série entière, et
rien n'assure a priori qu'il n'existe pas de solution non analytique — c'est précisément l'objet de la
partie III. Justifier $\varphi /= 0$ (par $\varphi(0) = 1$) est la dernière ligne indispensable : sans elle, on ne peut
pas affirmer que la dimension vaut $1$ plutôt que $0$.

**FIN**
