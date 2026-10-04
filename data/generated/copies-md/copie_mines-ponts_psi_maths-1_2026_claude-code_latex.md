# Mines-Ponts 2026 — Maths 1 — filière PSI

Sommes d'endomorphismes de carré nul

Copie rédigée intégralement

Session 2026
## En-tête et carte stratégique

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore paru (publication à l'automne). Aucune statistique, aucun taux de réussite, aucun élément de barème n'est donc disponible :
les blocs « Commentaire du correcteur » qui suivent n'attribuent rien au jury. Ils exposent les pièges,
les erreurs prévisibles et les points de vigilance que la seule analyse mathématique du sujet permet
d'identifier.

**Thème et fil directeur.** Le problème étudie les endomorphismes d'un $\mathbb{C}$-espace vectoriel de
dimension finie décomposables en somme d'endomorphismes de carré nul. La partie A réduit un
endomorphisme de carré nul à une forme normale à blocs, ce qui donne d'emblée l'obstruction de
trace. La partie B montre que cette obstruction est la seule si l'on s'autorise un nombre arbitraire
de termes : $\Sigma_{\infty}\mathcal{C}(E) = H(E)$, l'ensemble des endomorphismes de trace nulle; la démonstration est
purement matricielle et repose sur les matrices $F_{i,j}$. La partie C exhibe, en dimension $n \geqslant 5$, un
endomorphisme de trace nulle qui n'est pas somme de trois endomorphismes de carré nul : trois
termes ne suffisent donc pas. Les parties D et E établissent le résultat optimal : quatre termes
suffisent toujours; le levier est un lemme de « complétion spectrale » sur les matrices de Hessenberg
régulières (on peut imposer n'importe quel polynôme caractéristique compatible avec la trace en ne
modifiant que la dernière colonne), combiné à une réduction de toute matrice non scalaire à une
forme presque triangulaire supérieure.

**Ordre de traitement conseillé.** Les cinq parties sont indépendantes, sauf E qui utilise D. Une
progression raisonnable en trois heures :
(1) **Partie A** (questions 1 à 5) : cours de première année et réduction élémentaire, à traiter en
premier et vite; c'est le socle sûr de la copie.
(2) **Partie B** (6 à 8) : calculs matriciels courts, très rentables; la question 7 est la seule qui demande
une idée (faire porter la contrainte de trace par les $F_{i,n}$).
(3) **Partie D** (14 à 18) : c'est le cœur technique, mais chaque question y est autonome et guidée
par une indication. La question 14 rapporte beaucoup à qui sait découper une matrice en blocs;
les questions 16 et 17 sont abordables même si 14 et 15 ne sont pas traitées.
(4) **Partie C** (9 à 13) : chaîne d'implications courte mais serrée, avec un joli argument de comptage
de multiplicités en 13.
(5) **Partie E** (19 à 25) : à ne pas négliger, car les questions 20 et 22 sont indépendantes du reste et
peu coûteuses; la question 25 se rédige en une dizaine de lignes une fois les briques admises.

**Questions discriminantes (analyse personnelle).** 14 (découpage par blocs de la sous-matrice),
15 (reconnaître une famille échelonnée en degré, donc une base de $\mathbb{C}_{n-2}[X]$), 21 (trouver le bon

découpage par parité), 22 (le minimum sur la trigonalisation), 24 (penser à transposer et à retourner
les indices). Les questions 1 à 8, 16, 20 et 25 sont, elles, à la portée de toute copie qui gère son temps.

**Notations.** $E$ désigne un $\mathbb{C}$-espace vectoriel de dimension finie, $\mathcal{C}(E) = \{u \in \mathcal{L}(E) : u^{2} = 0\}$,
$\Sigma_{p}\mathcal{C}(E) = \{u_{1} + \cdot\cdot\cdot + u_{p} \vert (u_{1},...,u_{p}) \in \mathcal{C}(E)^{p}\}$ et $\Sigma_{\infty}\mathcal{C}(E) = \bigcup_{p\geqslant1} \Sigma_{p}\mathcal{C}(E)$. On note $\chi_{A n-}(_{1}X) =$
$det(XI_{n} - A)$ le polynôme caractéristique, unitaire de degré $n$, dont le coefficient sur $X$ vaut
$-tr(A)$ : c'est la convention imposée par l'énoncé de la question 15. On note $rg$ le rang et $tr$ la trace.
## Partie A — Réduction des endomorphismes de carré nul

Dans toute cette partie, $dimE = n > 0$, $u \in \mathcal{L}(E)$ vérifie $u^{2} = 0$ et $u /= 0$, et $r = rg(u)$.

**Question 1**

**Stratégie.** Une valeur propre de $u$ est racine de tout polynôme annulateur : ici $X^{2}$ annule $u$, ce
qui contraint le spectre à $\{0\}$. Comme le corps de base est $\mathbb{C}$, le polynôme caractéristique est scindé,
donc entièrement déterminé par le spectre; la trace, somme des racines comptées avec multiplicité,
s'en déduit.

**Rédaction.** Soit $\lambda$ une valeur propre de $u$ et $x$ un vecteur propre associé, donc $x /= 0$ et $u(x) = \lambda x$.
Alors
$0 = u^{2}(x) = u(\lambda x) = \lambda u(x) = \lambda^{2}x,$

et puisque $x /= 0$, il vient $\lambda^{2} = 0$, c'est-à-dire $\lambda = 0$. La seule valeur propre possible de $u$ est donc
$0$. Comme $E$ est un $\mathbb{C}$-espace vectoriel de dimension $n \geqslant 1$, le polynôme caractéristique $\chi_{u}$ est un
polynôme de degré $n$ scindé sur $\mathbb{C}$, et ses racines sont exactement les valeurs propres de $u$ : on a
donc $\chi_{u}(X) = X^{n}$. En particulier $u$ est trigonalisable et, dans une base de trigonalisation, sa matrice
est triangulaire de coefficients diagonaux tous nuls (ce sont les valeurs propres répétées selon leur
multiplicité). La trace étant invariante par changement de base,

$Sp(u) = \{0\}$ et $tr(u) = 0.$

$\square$

**Commentaire du correcteur.** Question d'ouverture, à traiter en cinq lignes. Deux maladresses
guettent. D'abord conclure « $\lambda^{2} = 0$ donc $\lambda = 0$ » sans avoir écrit $x /= 0$ : c'est précisément
l'hypothèse qui permet de simplifier. Ensuite, et c'est plus grave, passer de « la seule valeur propre
est $0$ » à « la trace est nulle » sans justifier le lien : ce passage exige que le polynôme caractéristique
soit scindé, ce qui est vrai parce que le corps est $\mathbb{C}$ — sur $\mathbb{R}$ l'argument tomberait. Le préambule du
sujet insiste sur le corps de base; c'est ici qu'il sert pour la première fois. Une variante recevable : $u$
est trigonalisable car $\chi_{u}$ scindé, et la diagonale d'une matrice triangulaire porte les valeurs propres.

**Question 2**

**Stratégie.** L'énoncé indique la voie : comparer $Im(u)$ et $ker(u)$. La relation $u^{2} = 0$ signifie exactement que l'image est incluse dans le noyau; le théorème du rang transforme cette inclusion en
inégalité de dimensions.

**Rédaction.** Soit $y \in Im(u)$ : il existe $x \in E$ tel que $y = u(x)$, d'où $u(y) = u^{2}(x) = 0$, c'est-à-dire
$y \in ker(u)$. Ainsi
$Im(u) \subset ker(u).$
En passant aux dimensions, $r = dimIm(u) \leqslant dimker(u)$. Le théorème du rang donne $dimker(u) =$
$n - r$, donc $r \leqslant n - r$, soit
$r \leqslant \frac{n}{2}$

$\square$

**Remarque.** Comme $u /= 0$, on a $r \geqslant 1$, donc $n \geqslant 2$ : la situation étudiée impose déjà $dimE \geqslant 2$.

**Commentaire du correcteur.** Question de cours déguisée; l'erreur à éviter est d'écrire l'inclusion
dans le mauvais sens ( $keru \subset Imu$ est faux en général). Le réflexe à retenir : $u^{2} = 0 \Leftarrow\Rightarrow Im(u) \subset$
$ker(u)$, cette équivalence servira encore aux questions 10 et 11. Ne pas oublier de citer le théorème
du rang par son nom.

**Question 3**

**Stratégie.** L'existence d'un supplémentaire de $ker(u)$ est un résultat de cours en dimension finie;
sa dimension est $r$ par le théorème du rang. La liberté de la famille image s'obtient en repartant
d'une combinaison linéaire nulle et en exploitant que le vecteur correspondant appartient à la fois
au supplémentaire et au noyau.

**Rédaction.** L'espace $E$ étant de dimension finie, le sous-espace $ker(u)$ admet au moins un supplémentaire $S$ dans $E$ : $E = ker(u) \oplus S$. Alors $dimS = n - dimker(u) = n - (n - r) = r$, et $r \geqslant 1$
car $u /= 0$. En choisissant une base $(e_{1},...,e_{r})$ de $S$, on obtient une famille libre de vecteurs de $E$
telle que
$ker(u) \oplus Vect(e_{1},...,e_{r}) = E.$

Montrons que $(u(e_{1}),...,u(e_{r}))$ est libre. Soient $\lambda_{1},...,\lambda_{r} \in \mathbb{C}$ tels que $\sum_{i=1}^{r} \lambda_{i} u(e_{i}) = 0$. Par
linéarité, en posant $x = \sum_{i=1}^{r} \lambda_{i}e_{i}$, on a $u(x) = 0$, donc $x \in ker(u)$. Mais $x \in Vect(e_{1},...,e_{r}) = S$
par construction, donc
$x \in ker(u) \cap S = \{0\},$
la somme étant directe. Ainsi $\sum_{i=1}^{r} \lambda_{i}e_{i} = 0$, et la liberté de $(e_{1},...,e_{r})$ impose $\lambda_{1} = \cdot\cdot\cdot = \lambda_{r} = 0$.
La famille $(u(e_{1}),...,u(e_{r}))$ est donc libre. $\square$

**Commentaire du correcteur.** Le point de vigilance est l'usage de la somme directe : c'est
$ker(u) \cap S = \{0\}$, et non la seule égalité $E = keru + S$, qui fait fonctionner l'argument. Une copie
qui écrit « donc $x = 0$ » sans nommer l'intersection nulle perd le bénéfice de la question. Second
piège, plus discret : conclure la liberté de la famille image en invoquant « $u$ injective sur $S$ » sans
le justifier — c'est exactement ce qu'on est en train de démontrer, et il faut le dire dans ce sens-là
( $ker(u_{\vert S}) = keru \cap S = \{0\}$).

**Question 4**

**Stratégie.** On dispose de $r$ vecteurs $e_{i}$ hors du noyau et de leurs images $f_{i} = u(e_{i})$, qui sont libres
et dans le noyau d'après les questions 2 et 3. Il reste à compléter $(f_{1},...,f_{r})$ en une base du noyau :
la base de $E$ ainsi obtenue, rangée dans l'ordre $e$, puis $f$, puis le complément, donne exactement la
matrice annoncée.

**Rédaction.** Posons $f_{i} = u(e_{i})$ pour $1 \leqslant i \leqslant r$. D'après la question 3, la famille $(f_{1},...,f_{r})$ est
libre; d'après la question 2, chaque $f_{i}$ appartient à $Im(u) \subset ker(u)$. C'est donc une famille libre de
$ker(u)$, qui est de dimension $n - r$ ; par le théorème de la base incomplète, on la complète en une
base
$(f_{1},...,f_{r},g_{1},...,g_{n-2r})$
de $ker(u)$ — le nombre de vecteurs ajoutés est $(n-r)-r = n-2r \geqslant 0$ d'après la question 2. Comme
$E = ker(u) \oplus Vect(e_{1},...,e_{r})$, la concaténation

$\mathcal{B} = (e_{1},...,e_{r}, f_{1},...,f_{r}, g_{1},...,g_{n-2r})$

d'une base de $Vect(e_{1},...,e_{r})$ et d'une base de $ker(u)$ est une base de $E$ (elle compte bien $r + r +$
$(n - 2r) = n$ vecteurs).
Calculons la matrice de $u$ dans $\mathcal{B}$, colonne par colonne :

$u(e_{i}) = f_{i} (1 \leqslant i \leqslant r), u(f_{i}) = 0 ($ car $f_{i} \in keru), u(g_{j}) = 0 ($ car $g_{j} \in keru).$

En découpant lignes et colonnes selon le paquet $(e_{i})$, le paquet $(f_{i})$ puis le paquet $(g_{j})$, de tailles
respectives $r$, $r$ et $n-2r$, la seule contribution non nulle est celle des colonnes $e_{i}$, dont la coordonnée
vaut $1$ sur $f_{i}$ : le bloc situé en position $(2,1)$ vaut $I_{r}$ et tous les autres blocs sont nuls. Autrement
dit $Mat_{\mathcal{B}}(u) = \left(\left((0I0_{r}^{r}) (000_{r}^{r}) 0\left(00\right) \right)\right).$

$n-2r$
$\square$

$E$

$e1 e2 \cdot\cdot\cdot erVect(e1,...,er)$ **: dimension** $r$

$u u u keru$

$Imu$
$f_{1} f_{2} \cdot\cdot\cdot f_{r} g1 \cdot\cdot\cdot$

$keru$ **: dimension** $n - r$ **;** $Imu$ **: dimension** $r$
$u = 0$ **sur** $keru$

**Figure 1** – Structure de $u$ de carré nul : les $r$ vecteurs $e_{i}$ d'un supplémentaire du noyau sont envoyés
sur une famille libre $f_{i} = u(e_{i})$ de $Imu \subset keru$, tout le noyau étant écrasé sur $0$. Les $n-2r$ vecteurs
$g_{j}$ complètent $(f_{i})$ en une base du noyau.

$r r n - 2r$

$0_{r} 0_{r} (0)$ colonnes $ei$ : $u(ei) = fi$

$I_{r} 0_{r} (0)$ colonnes $fi$ : $u(fi) = 0$

$(0) (0) 0_{n-2r}$ colonnes $gj$ : $u(gj) = 0$

**Figure 2** – Forme normale de $u$ dans la base $\mathcal{B} = (e_{1},...,e_{r},f_{1},...,f_{r},g_{1},...,g_{n-2r})$ : seul le bloc
$(2,1)$ est non nul et vaut $I_{r}$.

**Commentaire du correcteur.** La difficulté n'est pas mathématique mais rédactionnelle : il faut
dire pourquoi la concaténation des deux bases est une base de $E$ (somme directe), et pourquoi on
peut compléter $(f_{1},...,f_{r})$ à l'intérieur de $ker(u)$ — c'est là que sert l'inclusion $Imu \subset keru$ de
la question 2. Piège classique : oublier que $u(f_{i}) = 0$ et laisser croire que le bloc central pourrait
être non nul. Autre point de vigilance : vérifier que $n - 2r \geqslant 0$, sans quoi le bloc $0_{n-2r}$ n'a pas de
sens; c'est exactement l'inégalité de la question 2. Enfin, l'ordre des vecteurs dans $\mathcal{B}$ n'est pas libre :
ranger les $f_{i}$ avant les $e_{i}$ donnerait le bloc $I_{r}$ en position $(1,2)$, donc une matrice différente de celle
de l'énoncé.

**Question 5**

**Stratégie.** L'existence est acquise avec $m = r$ par la question 4. Pour l'unicité, on cherche un
invariant de similitude qui lise $m$ sur la matrice : le rang convient, car la matrice proposée est
manifestement de rang $m$.

**Rédaction.** Existence. Posons $m = r$. On a $m = rg(u) \geqslant 1$ car $u /= 0$, donc $m > 0$, et la question 4
fournit une base de $E$ dans laquelle la matrice de $u$ est

$M_{m} = \left(\left((0I0_{m}^{m}) (000_{m}^{m}) 0 \left(00\right) \right)\right).$

$n-2m$

Unicité. Soit $m > 0$ un entier tel que $u$ soit représenté par $M_{m}$ dans une certaine base $\mathcal{B}^{\prime}$. Les
pncouolniosnn $n$ nuel$-$ ss od $m$ ceccu $M$ op $l^{m}$ eonntsnoe $m$ nst,lniugdnlaleensss.dlL'iosetrsidnr $m$ cet,epsler)se,md $m$ oiènrcceosl $r$ o $g$ cn $($ o $M$ nloesnn$)$ dee $=$ s lf $m$ aor.mmOaetrnrtliecuerna $\bigl($ e $n^{0 Im}g^{m}$ fa $\bigr)$ ems(ticloilnemvlapibrléiratenéet(slpeupararsrchcdoaeensffigzecémireoensnt)st,

$m$
de base : $rg(M_{m}) = rg(u) = r$. Donc $m = r$, ce qui prouve l'unicité.

Il existe un unique entier $m > 0$ convenable, à savoir $m = rg(u).$

$\square$

**Commentaire du correcteur.** Question courte, mais qui se perd si l'on oublie de séparer explicitement existence et unicité. Erreur prévisible : « l'unicité est claire par unicité de la réduction »

— affirmation vide, puisque le sujet ne dispose d'aucune théorie de forme normale à ce stade. L'argument doit être un invariant : le rang (ou, plus lourdement, la dimension du noyau). Notons au
passage la conséquence utile pour la suite : deux endomorphismes de carré nul sont semblables si et
seulement s'ils ont même rang.
## Partie B — Somme d'un nombre arbitraire d'endomorphismes de
## carré nul

Ici $dimE = n \geqslant 2$ et $H(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}$, $H_{n} = \{A \in \mathcal{M}_{n}(\mathbb{C}) : tr(A) = 0\}$.
On rappelle la règle de multiplication des matrices élémentaires, utilisée en permanence dans cette
partie et dans la partie E :
$E_{a,b}E_{c,d} = \delta_{b,c} E_{a,d}.$

**Question 6**

**Stratégie.** Tout se calcule avec la règle ci-dessus. Pour $F_{i,j}$, le développement brutal donne seize
produits, mais douze sont nuls; on peut aussi remarquer que $F_{i,j}$ n'agit que sur le plan engendré par
les deux vecteurs de base d'indices $i$ et $j$ et y lire une matrice $2 \times 2$ évidente.

**Rédaction.** Cas des $E_{i,j}$. La règle donne $E_{i,j}^{2} = E_{i,j}E_{i,j} = \delta_{j,i}E_{i,j}$. Si $i /= j$, alors $\delta_{j,i} = 0$ et
$E_{i,j}^{2} = 0$. Si $i = j$, alors $E_{i,i}^{2} = E_{i,i} /= 0$. Donc

$E_{i,j}^{2} = 0 \Leftarrow\Rightarrow i /= j.$

Calcul de $(F_{i,j})^{2}$. Soient $i /= j$. Développons $F_{i,j}^{2} = (E_{i,i} - E_{j,j} + E_{i,j} - E_{j,i})^{2}$ en utilisant
$E_{a,b}E_{c,d} = \delta_{b,c}E_{a,d}$ et $i /= j$ :

$E_{i,i} F_{i,j} = E_{i,i} - 0 + E_{i,j} - 0 = E_{i,i} + E_{i,j},$
$-E_{j,j} F_{i,j} = -(0 - E_{j,j} + 0 - E_{j,i}) = E_{j,j} + E_{j,i},$
$E_{i,j} F_{i,j} = 0 - E_{i,j} + 0 - E_{i,i} = -E_{i,j} - E_{i,i},$
$-E_{j,i} F_{i,j} = -(E_{j,i} - 0 + E_{j,j} - 0) = -E_{j,i} - E_{j,j}.$

La somme de ces quatre lignes est nulle terme à terme :

$(F_{i,j})^{2} = 0_{n}$ pour tous $i /= j.$

$\square$

**R** diff **em** ére **a** n **r** t **qu** de **e.** $i$ Ientte $j$ r,pertétlaatisiosen s:tdabanles lleapblaasne $V$ ca $ec$ n $t$ o $($ n $\epsilon$ iq$,$ u $\epsilon$ e$)$,, $Fo_{i}ù_{,j}$ saannmualetrticoeusesltes $N$ ve $=$ cte $\bigl($ u $r_{1}$ s $d_{1}$ e $\bigr)$ b.aLsee dca'irnrdéicsee
dcaelcCualeyldeyir–eHctaemmieltnotn:( $N$ h $o^{2}$ rs $=$ p $\bigl($ r $o_{-}g_{1}^{1-}r_{+}a_{1}^{1}m_{-}m_{1+}^{1-}e_{1}^{1}$ e $\bigr)$ n $=$ PS $0$ I,).c $e^{i}$ q $u^{j}$ i redonne $F_{i,j}^{2} = 0$ sans pas $s^{-}e^{1}r^{-}p^{1}$ ar le théorème

**Commentaire du correcteur.** Le calcul de $F_{i,j}^{2}$ est le premier vrai test de soin de l'épreuve :
seize produits, des signes, et un unique droit à l'erreur nul puisque le résultat attendu est $0$. Deux
garde-fous. D'abord, ne jamais écrire $E_{i,j}E_{k,l} = E_{i,l}$ sans le facteur $\delta_{j,k}$. Ensuite, l'hypothèse $i /= j$
sert à plusieurs endroits ( $E_{i,j}^{2} = 0$, $E_{i,i}E_{j,j} = 0$) : il faut la mentionner. Le piège de la première
partie de la question est de répondre « les $E_{i,j}$ avec $i /= j$ » sans traiter le cas $i = j$, c'est-à-dire sans
justifier que les autres ne conviennent pas; la question demande une caractérisation, donc les deux
sens.

**Question 7**

**Stratégie.** Une matrice quelconque se décompose sur la base canonique $(E_{i,j})$; seuls les termes
diagonaux posent problème, puisqu'ils ne sont pas de carré nul. L'idée est de faire porter toute la
partie diagonale par les $F_{i,n}$ : la contrainte $tr(A) = 0$ permet précisément de reconstituer le coefficient
$a_{n,n}$ à partir des autres, ce que réalise la combinaison $\sum_{i<n} a_{i,i}F_{i,n}$.

**Rédaction.** Soit $A = (a_{i,j}) \in H_{n}$, de sorte que $\sum_{i=1}^{n} a_{i,i} = 0$. Décomposons $A$ sur la base canonique de $\mathcal{M}_{n}(\mathbb{C})$ :
$A = \sum_{1\leqslant i/=j\leqslant n}a_{i,j}E_{i,j} +\sum_{i=1}^{n}a_{i,i}E_{i,i} .$

**p** $\{_{artie hor}\}_{s}\{_{diagona}\}_{le} \{ =\}_{:}\{_{D} \}$

Il suffit de traiter $D$. Calculons la combinaison des $F_{i,n} = E_{i,i} - E_{n,n} + E_{i,n} - E_{n,i}$ :

$\sum_{i=1}^{n-1}a_{i,i}F_{i,n} = \sum_{i=1}^{n-1}a_{i,i}E_{i,i} - \Bigl(\sum_{i=1}^{n-1}a_{i,i}\Bigr)E_{n,n} + \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr).$

Or $tr(A) = 0$ s'écrit $-\sum_{i=1}^{n-1} a_{i,i} = a_{n,n}$, donc les deux premières sommes valent exactement
$\sum_{i=1}^{n-1} a_{i,i}E_{i,i} + a_{n,n}E_{n,n} = D$. On en déduit

$D = \sum_{i=1}^{n-1}a_{i,i}F_{i,n} - \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr),$

où les matrices $E_{i,n}$ et $E_{n,i}$ apparaissant sont bien d'indices distincts puisque $i \leqslant n - 1 < n$.
Finalement
$A = \sum_{1\leqslant i/=j\leqslant n}a_{i,j}E_{i,j} + \sum_{i=1}^{n-1}a_{i,i}F_{i,n} - \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr),$

qui est bien une combinaison linéaire de matrices $E_{i,j}$ avec $i /= j$ et de matrices $F_{i,n}$ avec $1 \leqslant i \leqslant n-1$.
$\square$

**Remarque.** La famille utilisée compte $n(n - 1) + (n - 1) = n^{2} - 1$ matrices, soit exactement
$dimH_{n} = n^{2} - 1$ : c'est donc une base de $H_{n}$ (elle est génératrice de $H_{n}$ d'après ce qui précède, et
incluse dans $H_{n}$ car les $E_{i,j}$, $i /= j$, et les $F_{i,n}$ sont de trace nulle).

hors diagonale : carré nul porte la diagonale, trace nulle

$1 +1 +1$

$\frac{-1 -1}{F , i = 2, n = 6}$

$E_{i,j}$, $i = 2$, $j = 4 i_{,n}$

**Figure 3** – Support des deux familles de générateurs de $H_{n}$ (ici $n = 6$). À gauche une matrice
élémentaire hors diagonale. À droite la « croix » $F_{i,n}$ : deux coefficients diagonaux opposés et deux
coefficients hors diagonale, qui permettent d'atteindre la partie diagonale d'une matrice de trace
nulle.

**Commentaire du correcteur.** C'est la seule question un peu inventive de la partie B. Le piège
consiste à croire qu'il faut décomposer $D$ sur les seuls $F_{i,n}$ : c'est impossible, et l'énoncé ne le
demande pas — il autorise à rajouter des $E_{i,j}$ hors diagonale, ce qui est exactement le rôle des
termes $-a_{i,i}(E_{i,n}-E_{n,i})$ qui corrigent la « bavure » des $F$ . Point de vigilance : n'utiliser l'hypothèse
$tr(A) = 0$ qu'une fois, et au bon endroit (pour identifier $-\sum_{i<n}^{i,n} a_{i,i}$ à $a_{n,n}$). Enfin, il faut vérifier que

les indices des $E_{i,n}$, $E_{n,i}$ produits sont bien distincts, sinon la décomposition sort du cadre autorisé.

**Question 8**

**Stratégie.** Double inclusion. Le sens « facile » vient de la question 1 (chaque terme est de trace
nulle) et de la linéarité de la trace. Le sens réciproque consiste à traduire matriciellement, à appliquer
la question 7 puis la question 6, en n'oubliant pas qu'un multiple scalaire d'une matrice de carré nul
est de carré nul.

**Rédaction.** Inclusion $\Sigma_{\infty}\mathcal{C}(E) \subset H(E)$. Soit $u \in \Sigma_{\infty}\mathcal{C}(E)$ : il existe $p \geqslant 1$ et $u_{1},...,u_{p} \in \mathcal{C}(E)$
tels que $u = u_{1} + \cdot\cdot\cdot + u_{p}$. Pour chaque $k$, ou bien $u_{k} = 0$ et $tr(u_{k}) = 0$, ou bien $u_{k} /= 0$ et la
question 1 (appliquée à $u_{k}$, qui vérifie $u_{k}^{2} = 0$) donne encore $tr(u_{k}) = 0$. Par linéarité de la trace,
$tr(u) = \sum_{k=1}^{p} tr(u_{k}) = 0$, donc $u \in H(E)$.

P $\mathcal{M}$ o $s_{n}$ oI $($ nn $\mathbb{C}$ cs$)$ lu, $A$ s $v$ io $=\mapsto$ n $\Phi HM(u(aE)t,_{\mathcal{B}})($ d $v\subset$ e$)$ t: $\Sigma$ ra $c^{\infty}$ c'ee $\mathcal{C}$ s $($ tn $E$ uu$)$ lnl.e,iSsoco'imetsot $u$ r-pà $\in$-hdis $H$ irme $($ e $EA$ d$)$.' $\in$ aFlg $H$ ièxbo.rnesDs,'uadnpoernèbcsa $\Phi$ lsae $(v$ q $\mathcal{B}^{2}$ u$)$ eds $=$ etio $\Phi E$ n $(v$ e7$)$ t$,^{2}$ nielotetxo $tr$ ins $($ st $\Phi$ e $\Phi(vN):)\geqslant\mathcal{L}=(E1t$, $r)($ d $v\rightarrow$ e$)$ s.

$n$
scalaires $\lambda_{1},...,\lambda_{N}$ et des matrices $M_{1},...,M_{N}$, chacune de la forme $E_{i,j}$ avec $i /= j$ ou $F_{i,n}$ avec
$i$ ch $\leqslant$ aq $n$ u$-$ e $\lambda1_{k}$, $M$ t $e_{k}$ lleesstqudee $A$ ca $=$ rré $\sum_{k=1}^{N}$ nul. $\lambda E^{k}$ n $Mp^{k}$ o.saDn'tap $ur_{k}$ ès $=$ la $\Phi$ q$-$ u $1$ e $($ s $\lambda$ t $i_{k}$ o $Mn_{k}$ 6 $\right)$,, $M$ o $n^{2 k}$ o $=$ bt $0$ i,endton $u$ c $2_{k} (=\lambda^{k}\Phi M-^{k}1)\bigl(^{2}(\lambda=_{k}M\lambda_{k}^{2 k}M)2^{2 k}\bigr)==00$:,

donc $u_{k} \in \mathcal{C}(E)$, et $u = u_{1} + \cdot\cdot\cdot + u_{N} \in \Sigma_{N}\mathcal{C}(E) \subset \Sigma_{\infty}\mathcal{C}(E$ .

Par double inclusion,

$\Sigma_{\infty}\mathcal{C}(E) = H(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}.$

$\square$

**Remarque.** Le nombre de termes fourni par cette démonstration est de l'ordre de $n^{2}$. Toute la fin
du problème consiste à le ramener à $4$, et la partie C montre qu'on ne peut pas descendre à $3$.

**Commentaire du correcteur.** Question de synthèse : elle ne coûte rien à qui a traité 6 et
7, mais elle exige de la discipline. Trois points de vigilance. Premièrement, l'égalité d'ensembles
se démontre par double inclusion clairement séparée. Deuxièmement, l'application de la question 1
suppose $u_{k} /= 0$ : il faut évacuer le cas nul en une ligne plutôt que de laisser un trou. Troisièmement, le
passage matrices/endomorphismes doit être justifié : c'est parce que $\Phi$ est un isomorphisme d'algèbres
qu'il transporte la condition $v^{2} = 0$; une copie qui identifie tacitement $\mathcal{L}(E)$ et $\mathcal{M}_{n}(\mathbb{C})$ sans le dire
prend un risque inutile. On notera enfin que la décomposition obtenue est explicite : elle fournit, si
on veut, une majoration effective du nombre de termes.
## Partie C — Somme de trois endomorphismes de carré nul

Ici $dimE = n \geqslant 5$. On admet le théorème de Wang et Wu : $u \in \Sigma_{2}\mathcal{C}(E)$ si et seulement s'il
existe $\varphi \in GL(E)$ tel que $-u = \varphi \circ u \circ \varphi^{-1}$.

**Question 9**

**Stratégie.** On construit $u$ diagonal dans une base : les contraintes sont alors immédiates à lire
sur les coefficients diagonaux. Il faut $d$ valeurs propres égales à $1$ avec $d > 3n/4$, les autres valeurs
propres différentes de $1$ (pour que le sous-espace propre soit exactement de dimension $d$) et de somme
opposée à $d$ pour annuler la trace. Le choix $d = n - 1$ est le plus économe et c'est là que $n \geqslant 5$
intervient.

**Rédaction.** Posons $d = n - 1$. Comme $n \geqslant 5$, on a $4(n - 1) > 3n \Leftarrow\Rightarrow n > 4$, donc

$d = n - 1 > \frac{3n}{4}.$

Fixons une base $\mathcal{B} = (\epsilon_{1},...,\epsilon_{n})$ de $E$ et soit $u \in \mathcal{L}(E)$ l'unique endomorphisme défini par

$u(\epsilon_{i}) = \epsilon_{i} (1 \leqslant i \leqslant n - 1), u(\epsilon_{n}) = -(n - 1)\epsilon_{n},$

c'est-à-dire $Mat_{\mathcal{B}}(u) = d\bigl(iag(1,...,1\bigr),-(n - 1))$. Alors :
— $tr(u) = (n - 1) \cdot 1 + - (n - 1) = 0$;
— $u - id_{E}$ a pour matrice $diag(0,...,0,-n)$, de rang $1$ car $-n /= 0$; par le théorème du rang,
$dimker(u - id_{E}) = n - 1 = d$. En particulier $d \geqslant 1$, donc $1$ est bien valeur propre de $u$, et le
sous-espace propre associé est de dimension $d = n - 1 > \frac{3n}{4}$.
Un tel endomorphisme existe donc bien. $\square$

**R** en **e** ti **m** er **a**, **r** e **q** t **u** u **e** n**.** eLn'dhoympootrhpèhsiesm $n$ e $\geqslant$ d $5$ e etsrtacinedniusplleenasvaebcle $k$: $e$ p $r($ o $u$ u$-$ r $nid\leqslant) =4$, $E$ l'insteerravital $i$ l $d$ e $\bigr]$, $\frac{3n}{4}$ d$,$ e $n$ t $\bigl[$ ranceec $n$ on$/=$ tie $0$ n.t aucun

$E$

**Commentaire du correcteur.** Question d'apparence anodine dont l'enjeu est la rigueur des
vérifications. Trois exigences : la trace nulle, la dimension exacte du sous-espace propre (et non une
simple minoration), et l'inégalité stricte $d > 3n/4$, qui doit être démontrée et non affirmée. L'erreur
la plus probable est de proposer une matrice diagonale avec $d$ coefficients $1$ et $n - d$ coefficients $\mu$
sans vérifier que $\mu /= 1$ : si $\mu = 1$ le sous-espace propre grossit et l'endomorphisme est $id_{E}$, de trace
non nulle. La rédaction gagne à choisir $d = n - 1$, cas où tout se vérifie en deux lignes.

**Question 10**

**Stratégie.** L'énoncé impose de développer $(w - v)^{2}$ ; l'hypothèse $v^{2} = 0$ fait disparaître un terme
et les trois qui restent ont tous leur image contenue dans $Im(w)$ ou dans $v(Im(w))$. On majore alors
le rang par une somme de deux fois $rg(w)$, et l'hypothèse $d > 3n/4$ conclut.

**Rédaction.** Rappelons $w = u-id_{E}$ ; comme $ker(w) = ker(u-id_{E})$ est de dimension $d$, le théorème
du rang donne
$rg(w) = n - d.$
Soit $v \in \mathcal{C}(E)$. En développant, et puisque $v^{2} = 0$ :

$(w - v)^{2} = w^{2} - w \circ v - v \circ w + v^{2} = w \circ (w - v) - v \circ w.$

Pour tout $x \in E$,

$(w - v)^{2}(x) = w\bigl((w - v)(x)\bigr) - v\bigl(w(x)\bigr) \in Im(w) + v\bigl(Im(w)\bigr),$

sdoounsc-e $I$ s $m$ pa $\bigl($ c $($ e $w$ p$-$ ar $v$ u$)n^{2}$ e $\bigr)$ a $\subset$ pp $I$ l $m$ ica $(w$ tio$)$ n $+$ li $v$ n $\bigl($ éa $Im$ ire $(w$),$)$ e $\bigr)$ t. $d$ O $im$ r $(dFim+vG(I)m\leqslant(wd)i)m\leqslant F d+imdiImmG(w$.$)$ A $=$ ins $r$ i $g(w)$ (image d'un

$rg \bigl((w - v)^{2}\bigr) \leqslant 2rg(w) = 2(n - d).$

Enfin $d > \frac{3n}{4}$ donne $n - d < \frac{n}{4}$, d'où

$rg \bigl((w - v)^{2}\bigr) \leqslant 2(n - d) < \frac{n}{2}.$

$\square$

**Commentaire du correcteur.** Le développement de $(w - v)^{2}$ n'est pas $w^{2} - 2wv + v^{2}$ : $w$ et
$v$ ne commutent pas, et écrire un double produit est ici l'erreur fatale — elle fait disparaître la
structure qu'on veut exploiter. Deuxième point de vigilance : la majoration doit passer par les
images. L'inégalité « $rg(a + b) \leqslant rg(a) + rg(b)$ » est certes vraie, mais appliquée aux trois termes
$w^{2}$, $w \circ v$ et $v \circ w$ elle ne suffit pas : on majore chacun par $rg(w) = n - d$ (respectivement parce que
$rg(w^{2}) \leqslant rg(w)$, $rg(w \circ v) \leqslant rg(w)$ et $rg(v \circ w) \leqslant rg(w)$), et la somme des trois majorants donne
$3(n-d) < \frac{3n}{4}$, ce qui ne permet pas de conclure à $rg((w-v)^{2}) < \frac{n}{2}$. Le regroupement $w\circ(w-v)-v\circ w$
est donc l'idée de la question. Enfin, l'inégalité finale est stricte parce que l'hypothèse $d > 3n/4$ l'est.

**Question 11**

**Stratégie.** On restreint $w - v$ au noyau $N$ de son carré : la restriction est de carré nul, donc
nilpotente, donc de polynôme caractéristique $X^{dimN}$ (question 1). Comme $u - v = (w - v) + id$, la
restriction de $u - v$ à $N$ a pour polynôme caractéristique $(X - 1)^{dimN}$ ; il ne reste qu'à invoquer
la divisibilité du polynôme caractéristique par celui d'un endomorphisme induit sur un sous-espace
stable.

**Rédaction.** Posons $N = ker\bigl((w - v)^{2}\bigr)$ et $q = dimN$. Par le théorème du rang,

$q = n - rg \bigl((w - v)^{2}\bigr),$

et $q > \frac{n}{2} > 0$ d'après la question 10. $2\bigl( \bigr) \bigl( 2 \bigr)$

$0$, d $N$ onces $($ t $w$ st$-$ ab $v$ le$)($ p $x$ a$)$ r $\in wN-$. $v$ C:osmi $x$ m $\in$ e $Nu -$, a $v$ lo $=$ rs $\left(ww--vv\right) +(wid-_{E}v$ e$)$ t $(x$ q$)$ ue $=N(w$ es$-$ t é $v$ v$)$ id $($ e $w$ m$-$ m $v$ e$)$ n $($ t $x$ s$)$ tab $=$ le $(w$ pa$-$ r $vi)d(_{E}0$,$)N=$

est aussi stable par $u - v$.
Notons $s$ l'endomorphisme de $N$ induit par $w - v$. Pour $x \in N$ on a $s^{2}(x) = (w - v)^{2}(x) = 0$,
donc $s^{2} = 0$. L'argument de la question 1, appliqué à $s$ dans le $\mathbb{C}$-espace vectoriel $N$ (de dimension
$q \geqslant 1$), montre que la seule valeur propre possible de $s$ est $0$ — cet argument ne réclame pas $s /= 0$,
et il couvre donc aussi le cas dégénéré $s = 0$, où la conclusion est immédiate. Comme $\chi_{s}$ est scindé
sur $\mathbb{C}$ et n'a que $0$ pour racine, son polynôme caractéristique est $\chi_{s}(X) = X^{q}$. L'endomorphisme de
$N$ induit par $u - v$ est $s + id_{N}$, dont le polynôme caractéristique vaut

$\chi_{s+id_{N}}(X) = det\bigl(X id_{N} -s - id_{N} \bigr) = \chi_{s}(X - 1) = (X - 1)^{q}.$

Enfin, $N$ étant stable par $u-\bigl(Sv$, co $\ast$ m $\bigr)$ plétons une base de $N$ en une base $\mathcal{B}$ de $E$ : la matrice de $u-v$
y est triangulaire par blocs, avec $S$ matrice de $s+id_{N}$, d'où $\chi_{u-v} = \chi_{S} \cdot\chi_{T} = (X -1)^{q} \chi_{T}$.
$0 T$
Ainsi $(X - 1)^{q}$ divise $\chi_{u-v}$ :

$1$ est valeur propre de $u - v,$ de multiplicité $\geqslant q = n - rg \bigl((w - v)^{2}\bigr).$

(La multiplicité est bien $\geqslant 1$ puisque $q > n/2 > 0$, donc $1$ est effectivement valeur propre.) $\square$

**Commentaire du correcteur.** Question charnière, et la plus technique de la partie. Trois pièges.
(i) Confondre multiplicité algébrique (ordre de la racine dans $\chi$) et dimension du sous-espace propre :
c'est la première qui est en jeu, et l'inégalité $dimker(u - v - id) \geqslant q$ serait fausse en général. (ii)
Oublier de justifier que $N$ est stable, alors que l'énoncé le suggère explicitement — la vérification
tient en une ligne mais repose sur le fait que $w - v$ commute avec $(w - v)^{2}$. (iii) Utiliser sans le
dire que le polynôme caractéristique d'un endomorphisme induit divise celui de l'endomorphisme :
c'est un résultat qui se redémontre en deux lignes avec une base adaptée et le déterminant d'une
matrice triangulaire par blocs, et il vaut mieux l'écrire. On remarquera enfin l'élégance du décalage
$u-v = (w-v)+id$ : toute l'information nilpotente est concentrée dans $w-v$, et l'ajout de l'identité
translate le spectre de $0$ vers $1$.

**Question 12**

**Stratégie.** La question 11 combinée à la question 10 donne déjà la multiplicité de $1$. Pour $-1$, on
exploite la relation de similitude : deux matrices semblables ont le même polynôme caractéristique,
et le polynôme caractéristique de $-a$ se déduit de celui de $a$ par le changement de variable $X \mapsto -X$,
qui échange les rôles de $1$ et $-1$.

**Rédaction.** Notons $a = u-v$ et $\mu_{\lambda}$ la multiplicité de $\lambda$ comme racine de $\chi_{a}$. D'après les questions 10
et 11,
$\mu_{1} \geqslant n - rg \bigl((w - v)^{2}\bigr) > n - \frac{n}{2} = \frac{n}{2}.$

Supposons qu'il existe $\varphi \in GL(E)$ tel que $-a = \varphi \circ a \circ \varphi^{-1}$. Alors $-a$ et $a$ sont semblables, donc
$\chi_{-a} = \chi_{a}$. Or, pour tout $x \in \mathbb{C}$,

$\chi_{-a}(x) = det\bigl(xid+a\bigr) = det\Bigl( - \bigl((-x)id-a\bigr)\Bigr) = (-1)^{n} det\bigl((-x)id-a\bigr) = (-1)^{n}\chi_{a}(-x).$

Écrivons $\chi_{a}(X) = (X - 1)^{\mu1}Q(X)$ avec $Q(1) /= 0$. Alors

$\chi_{a}(X) = \chi_{-a}(X) = (-1)^{n}\chi_{a}(-X) = (-1)^{n}(-X - 1)^{\mu1}Q(-X) = (-1)^{n+\mu1}(X + 1)^{\mu1}Q(-X),$

et $Q(-X)$ ne s'annule pas en $-1$ puisque $Q(1) /= 0$. Donc $(X + 1)^{\mu1}$ divise $\chi_{a}$ sans que $(X + 1)^{\mu1+1}$
ne le divise : la multiplicité de $-1$ vaut exactement $\mu_{-1} = \mu_{1}$. Par conséquent

$\mu_{1} > \frac{n}{2}$ et $\mu_{-1} = \mu_{1} > \frac{n}{2}$

et $1$ comme $-1$ sont valeurs propres de $u - v$. $\square$

**Commentaire du correcteur.** Le point délicat est le calcul de $\chi_{-a}$ : le facteur $(-1)^{n}$ est incontournable et son oubli conduit à des conclusions fausses en dimension impaire. Une variante correcte
et plus rapide : $\varphi$ réalise une bijection linéaire entre les espaces caractéristiques, mais cette notion est
hors programme en PSI — on lui préfère le calcul ci-dessus, purement polynomial. Autre approche
recevable : $\chi_{a}$ et $\chi_{-a}$ coïncident, et $\lambda$ est racine de $\chi_{-a}$ de multiplicité $m$ si et seulement si $-\lambda$
est racine de $\chi_{a}$ de multiplicité $m$. Enfin, il faut penser à conclure que $-1$ est bien valeur propre,
c'est-à-dire que sa multiplicité est non nulle : cela résulte de $\mu_{1} > n/2 > 0$.

**Question 13**

**Stratégie.** Raisonnement par l'absurde. Si $u$ était somme de trois éléments de $\mathcal{C}(E)$, en isolant l'un
d'eux on ferait apparaître un élément de $\Sigma_{2}\mathcal{C}(E)$, auquel le théorème de Wang et Wu s'applique; les
questions 11 et 12 donneraient alors deux multiplicités dépassant chacune $n/2$, ce qui est incompatible
avec le degré $n$ du polynôme caractéristique.

**Rédaction.** Supposons par l'absurde $u \in \Sigma_{3}\mathcal{C}(E)$ : il existe $v_{1},v_{2},v_{3} \in \mathcal{C}(E)$ tels que $u = v_{1} +$
$v_{2} + v_{3}$. Posons $v = v_{3} \in \mathcal{C}(E)$; alors

$u - v = v_{1} + v_{2} \in \Sigma_{2}\mathcal{C}(E).$

Le théorème de Wang et Wu, appliqué à l'endomorphisme $u-v$, fournit $\varphi \in GL(E)$ tel que $-(u-v) =$
$\varphi \circ (u - v) \circ \varphi^{-1}$. Les hypothèses de la question 12 sont réunies (avec ce même $v \in \mathcal{C}(E)$) : $1$ et $-1$
sont valeurs propres de $u - v$, de multiplicités respectives $\mu_{1} > \frac{n}{2}$ et $\mu_{-1} > \frac{n}{2}$.
Or $\chi_{u-v}$ est un polynôme de degré $n$ scindé sur $\mathbb{C}$, donc la somme des multiplicités de ses racines
vaut $n$. Comme $1 /= -1$, ces deux racines sont distinctes et
$n \geqslant \mu_{1} + \mu_{-1} > \frac{n}{2} + \frac{n}{2} = n,$

ce qui est absurde. Par conséquent
$\frac{u \in/ \Sigma_{3}\mathcal{C}(E).}{\Sigma_{\infty}\mathcal{C}(E) : l'en}$

Comme $tr(u) = 0$, la question 8 donne $u \in$ domorphisme construit à la question 9 est
somme d'endomorphismes de carré nul sans être somme de trois d'entre eux. $\square$

dépassement

$\mu1 > n/2 \mu-1 > n/2$ contradiction

$0 n$

somme de toutes les multiplicités des racines de $\chi_{u-v}$

**Figure 4** – Argument de comptage de la question 13 : deux valeurs propres distinctes de multiplicité
strictement supérieure à $n/2$ ne peuvent coexister dans un polynôme caractéristique de degré $n$.

**Commentaire du correcteur.** Le mécanisme est limpide une fois posé, mais il faut faire attention à quel endomorphisme on applique Wang et Wu : c'est à $u - v_{3}$, et non à $u$. Erreur prévisible :
appliquer le théorème à $u$ lui-même, ce qui n'a aucun sens ici puisque $u \in/ \Sigma_{2}\mathcal{C}(E)$ a priori. Deuxième
vigilance : la contradiction repose sur le fait que le polynôme caractéristique est scindé, donc à nouveau sur le corps $\mathbb{C}$; sur $\mathbb{R}$, la somme des multiplicités pourrait être $< n$ et l'argument s'effondrerait
— mais l'inégalité $\mu_{1} + \mu_{-1} \leqslant n$ resterait vraie, ce qui suffit. Il est enfin élégant de conclure en
rappelant que ce même $u$ appartient à $\Sigma_{\infty}\mathcal{C}(E)$ : c'est ce contraste qui donne son sens à la partie.
## Partie D — Intermède : matrices de Hessenberg

On fixe $n \geqslant 2$. Une matrice $A = (a_{i,j}) \in \mathcal{M}_{n}(\mathbb{C})$ est de Hessenberg lorsque $a_{i,j} = 0$ dès que
$i > j + 1$; elle est régulière lorsque de plus $a_{i+1,i} /= 0$ pour tout $i \in \{1,...,n - 1\}$.

$\ast$ sous-diagonale : $a_{i+1,i} /= 0$ (régularité)

au-dessus : coefficients quelconques

$0$ en dessous de la sous-diagonale : nuls

**Figure 5** – Profil d'une matrice de Hessenberg régulière ( $n = 6$) : tout est nul strictement en dessous
de la sous-diagonale, et la sous-diagonale (en gris foncé) ne s'annule nulle part.

**Question 14**

**Stratégie.** On suit l'indication : dans $xI_{n} -A$, supprimer la ligne $k$ et la colonne $n$ fait apparaître
un bloc nul en bas à gauche, car les coefficients concernés sont strictement sous la sous-diagonale.
La matrice obtenue est triangulaire par blocs; son déterminant est le produit d'un polynôme caractéristique de taille $k - 1$ (unitaire, donc de degré $k - 1$) par le déterminant d'un bloc triangulaire
dont la diagonale est faite de coefficients sous-diagonaux de $A$, tous non nuls.

**Rédaction.** Notons $M(x) = xI_{n} - A = (m_{i,j}(x))$, de sorte que $m_{i,j}(x) = x\delta_{i,j} - a_{i,j}$. Comme $A$
est de Hessenberg, $m_{i,j}(x) = 0$ dès que $i > j + 1$, et $m_{i+1,i}(x) = -a_{i+1,i} /= 0$ est constant en $x$.
$(k,n)$
Fixons $k \in \{1,...,n\}$ et considérons $\widetilde{M(x)}$ , matrice carrée de taille $n - 1$ dont les lignes

sont indexées par $\{1,...,n\} \backslash \{k\}$ et les colonnes par $\{1,...,n - 1\}$. Découpons les lignes en $L_{1} =$
$\{1,...,k - 1\}$ (de cardinal $k - 1$) et $L_{2} = \{k + 1,...,n\}$ (de cardinal $n - k$), et les colonnes en
$C_{1} = \{1,...,k-1\}$ et $C_{2} = \{k,...,n-1\}$ (de cardinaux $k-1$ et $n-k$) : les tailles sont compatibles
puisque $(k - 1) + (n - k) = n - 1$.
Bloc $(L_{2},C_{1})$ : pour $i \geqslant k + 1$ et $j \leqslant k - 1$, on a $i - j \geqslant 2$, donc $i > j + 1$ et $m_{i,j}(x) = 0$. Ce
bloc est nul.
Bloc $(L_{1},C_{1})$ : c'est $(m_{i,j}(x))_{1\leqslant i,j\leqslant k-1} = xI_{k-1} - A_{k-1}$, où $A_{k-1} = (a_{i,j})_{1\leqslant i,j\leqslant k-1}$ est le bloc
principal de tête de $A$.
e $(k$ st $+\ell$ B $p$ l$)$ oc $(-x\left()Lk=^{2}-,mC1^{2}+) q$:$)$ n $=$ oto $p$ n$-($ s $x$- $q$ l$)$ e $+=L1(-x\geqslant)a2=$, d $(\ell o^{p}n^{,q}$ c $(x\ell_{p})._{,})_{q}^{1}(^{\leqslant}x^{p})^{,q}=^{\leqslant n}0^{-}:^{k}L$ a $($ v $x$ ec$)$ e $\ell s^{p}t^{,q}($ t $x$ ri$)$ an $=$ gu $m$ l $a^{k}i^{+}r^{p}e^{,k}$ s $u^{-}p^{1+}$ é $r^{q}$ i $($ e $x$ u$)$ r.eS. iS $p$ a $>$ dia $q$ g,oanloarles

$L^{p}a^{,p}$ matric $e^{k}\widetilde{M(x)}^{+p,k+p-1 (k,n)} = \bigl(xI^{k+p k-1}-0^{,k+}A^{p-1 k-1} L(\ast x)\bigr)$ étant triangulaire par blocs, son déterminant

est le produit des déterminants des blocs diagonaux, et celui de $L(x)$, triangulaire, est le produit de
ses coefficients diagonaux :

$det\Bigl((x\widetilde{I_{n} -}A)^{(k,n)}\Bigr) = det\bigl(xI_{k-1} - A_{k-1}\bigr) \times \prod_{p=1}^{n-k} \bigl( - a_{k+p,k+p-1}\bigr) = \chi_{A_{k-1}}(x)\prod_{i=k}^{n-1}\bigl( - a_{i+1,i}\bigr),$

après le changement d'indice $i = k + p - 1$. Posons donc

$P_{k} = \Bigl(\prod_{i=k}^{n-1}(-a_{i+1,i})\Bigr)\chi_{A_{k-1}}$ avec $\chi_{A_{k-1}}(X) = det\bigl(XI_{k-1} - A_{k-1}\bigr).$

Le polynôme $\chi_{A_{k-1}}$ est unitaire de degré $k-1$, et le scalaire $\prod_{i=k}^{n-1}(-a_{i+1,i})$ est non nul par régularité
de $A$; donc $P_{k}$ est de degré exactement $k - 1$ et son coefficient dominant vaut

$n-1$
$cd(P_{k}) = \prod_{i=k}^{n-1}(-a_{i+1,i}) = (-1)\prod_{i=k}^{n-k} a_{i+1,i} /= 0.$

Unicité. Si $P$ et $Q$ sont deux polynômes tels que $P(x) = Q(x)$ pour tout $x \in \mathbb{C}$, alors $P - Q$ admet
une infinité de racines, donc $P - Q = 0$ : le polynôme $P_{k}$ est unique. $\square$

**Remarque.** Les cas extrêmes se lisent avec les conventions usuelles : pour $k = 1$ le bloc $L_{1}$ est vide
et $P_{1} = \prod_{i=1}^{n-1}(-a_{i+1,i})$ est une constante non nulle (degré $0$); pour $k = n$ le bloc $L_{2}$ est vide et
$P_{n} = \chi_{An-1}$ est unitaire de degré $n - 1$. Une copie prudente traite ces deux cas séparément en une
ligne.

$k - 1 n - k$

$xI_{n} - A$
$xI_{k-1} - A_{k-1} \ast$

ligne $k$ on retire

$L(x)$
$(0)$
triangulaire sup.

col. $n$

**Figure 6** – Question 14 : après suppression de la ligne $k$ et de la colonne $n$, le caractère de Hessenberg
force la nullité du bloc en bas à gauche. Le déterminant se factorise en $\chi_{A_{k-1}}(x)$ (degré $k-1$, unitaire)
fois le produit des coefficients sous-diagonaux restants, tous non nuls.

**Commentaire du correcteur.** C'est la question la plus rentable de la partie D et sans doute
la plus discriminante du sujet. Points de vigilance. (i) Le découpage doit être justifié par un calcul
d'indices : la nullité du bloc en bas à gauche vient de $i \geqslant k + 1$ et $j \leqslant k - 1$, donc $i - j \geqslant 2$. Écrire
« c'est clair par Hessenberg » ne vaut rien ici, car les indices de la sous-matrice sont décalés. (ii) Le
bloc $L(x)$ est triangulaire supérieure et non diagonale : il contient des $x$ au-dessus de sa diagonale,
mais son déterminant n'en dépend pas. C'est le cœur de la question, et l'erreur la plus probable est
de croire que le déterminant dépendrait de ces coefficients. (iii) Le degré exact de $P_{k}$ exige que le
coefficient dominant soit non nul : c'est là et seulement là que sert la régularité. (iv) L'unicité se
démontre — un polynôme est déterminé par sa fonction polynomiale sur $\mathbb{C}$, corps infini; ce n'est
pas une évidence typographique.

**Question 15**

c **S** $d$ o $e$ **t** r $t$ **r** r **a** $\bigl($ e $x$ **t** c **é** $I$ t $i_{n}$ **g** f$-$ **i** s **e** u $($**.** $A$ iv $+$ aLn $E$ a $t_{C}$ lma$)\bigr)$ amtpraêicmreme $E$ ucl $o^{C}$ tliolninnenéeam,riootdnéipfifaaeirtqraauppepplaoarratdîàterrceneiteètxreaeccotceloomlnoennnnetep.lueEissnmenidndéevéuverlesolopdppepalananttqllueeeddstééittoeenrrmm14iinn.aaLnnatt

condition $\chi_{A+E_{C}} = P$ devient alors une équation linéaire dans $\mathbb{C}_{n-2}[X]$, dont les $P_{k}$ forment une
base car leurs degrés sont échelonnés.

**Rédaction.** Soit $C = t(c_{1},...,c_{n-1}) \in \mathbb{C}^{n-1}$. La matrice $E_{C}$ a tous ses coefficients nuls sauf,
éventuellement, ceux de la dernière colonne aux lignes $1,...,n - 1$, égaux à $c_{1},...,c_{n-1}$. Ainsi les
colonnes de $xI_{n} -(A+E_{C})$ et de $xI_{n} -A$ coïncident sauf la dernière, celle de $xI_{n} -(A+E_{C})$ étant
obtenue en retranchant le vecteur $\gamma =^{t}(c_{1},...,c_{n-1},0)$. Par linéarité du déterminant par rapport à
la dernière colonne,

$\chi_{A+E_{C}}(x) = det\bigl(xI_{n} - A\bigr) - detD(x) = \chi_{A}(x) - detD(x),$

où $D(x)$ désigne la matrice dont les $n - 1$ premières colonnes sont celles de $xI_{n} - A$ et la dernière
est $\gamma$. Développons $detD(x)$ suivant sa dernière colonne :

$detD(x) = \sum_{k=1}^{n}(-1)^{k+n} \gamma_{k} det\Bigl(\widetilde{D(x)}^{(k,n)}\Bigr) = \sum_{k=1}^{n-1}(-1)^{k+n}c_{k} det\Bigl((x\widetilde{I_{n} -}A)^{(k,n)}\Bigr),$

car $\gamma_{n} = 0$ et car supprimer la colonne $n$ efface la seule colonne où $D(x)$ et $xI_{n}-A$ diffèrent. D'après
la question 14,
$\chi_{A+E_{C}}(X) = \chi_{A}(X) - \sum_{k=1}^{n-1}(-1)^{k+n}c_{k} P_{k}(X).$ ( $\ast$)

Soit maintenant $P$ unitaire de degré $n$ dont le coefficient sur $X^{n-1}$ vaut $-tr(A)$. Comme $\chi_{A}$ est
lui aussi unitaire de degré $n$ de coefficient $-tr(A)$ sur $X^{n-1}$, la différence

$R = \chi_{A} - P$

appartient à $\mathbb{C}_{n-2}[X]$. D'après $(\ast)$,

$\chi_{A+E_{C}} = P \Leftarrow\Rightarrow \sum_{k=1}^{n-1}(-1)^{k+n}c_{k} P_{k} = R.$

Or la famille $(P_{1},...,P_{n-1})$ est constituée de polynômes de degrés respectifs $0,1,...,n - 2$, deux à
deux distincts : c'est une famille échelonnée en degré, donc libre. Elle compte $n - 1 = dim\mathbb{C}_{n-2}[X]$
éléments de $\mathbb{C} [X]$ : c'est une base de $\mathbb{C}_{n-2}[X]$. Il existe donc un unique $(\mu_{1},...,\mu_{n-1}) \in \mathbb{C}^{n-1}$
tel que $R = \sum_{k}^{n-2}\mu_{k}P_{k}$, et l'équation ci-dessus équivaut à $(-1)^{k+n}c_{k} = \mu_{k}$ pour tout $k$, c'est-à-dire

$c_{k} = (-1)^{k+n}\mu_{k}$. D'où

il existe un unique $C \in \mathbb{C}^{n-1}$ tel que $\chi_{A+E_{C}} = P.$

$\square$

**Commentaire du correcteur.** Deux mécanismes doivent être maîtrisés. Le premier est le « développement par rapport à la dernière colonne », employé deux fois de suite mais dans deux sens
différents : d'abord la multilinéarité (pour séparer $A$ et $E_{C}$), ensuite le développement en mineurs
(pour faire apparaître les $P_{k}$). Confondre les deux fait perdre la question. Le second est l'argument
de base échelonnée : c'est la seule justification acceptable du « il existe un unique », et elle réclame
de vérifier à la fois la liberté (degrés distincts) et la dimension. Point de vigilance sur les degrés :
l'hypothèse portant sur le coefficient de $X^{n-1}$ de $P$ n'est pas décorative, c'est elle qui garantit
$deg(\chi_{A} - P) \leqslant n - 2$, condition nécessaire pour que le système ait une solution. Autrement dit,
la trace est le seul obstacle : dès qu'elle est respectée, on peut imposer n'importe quel polynôme
caractéristique en ne touchant qu'à la dernière colonne.

**Question 16**

**Stratégie.** $J_{n}$ est de Hessenberg régulière et de trace nulle, donc la question 15 s'applique avec
$P = X^{n}$ et fournit l'unicité. Il suffit alors d'exhiber une solution, et $C = 0$ saute aux yeux puisque
$J_{n}$ est déjà nilpotente.

**Rédaction.** La matrice $J_{n} = (\delta_{i,j+1})$ est de Hessenberg (ses seuls coefficients non nuls sont sousdiagonaux) et régulière (ses coefficients sous-diagonaux valent $1 /= 0$), et $tr(J_{n}) = 0$ car sa diagonale
est nulle. Le polynôme $P = X^{n}$ est unitaire de degré $n$ et son coefficient sur $X^{n-1}$ vaut $0 = -tr(J_{n})$ :
la question 15 s'applique et garantit l'existence et l'unicité de $C \in \mathbb{C}^{n-1}$ tel que $\chi_{Jn+E_{C}} = X^{n}$.

Or la matrice $xI_{n} -J_{n}$ est triangulaire inférieure, de coefficients diagonaux tous égaux à $x$, donc

$\chi_{Jn}(x) = det(xI_{n} - J_{n}) = x^{n}.$

Ainsi $C = 0_{\mathbb{C}}n-1$ convient, et par unicité c'est la seule solution :

$C = 0 \in \mathbb{C}^{n-1}.$

$\square$

**Commentaire du correcteur.** Question courte, et c'est un cadeau — à condition de ne pas se
lancer dans le calcul de la décomposition de $R = \chi_{Jn} - X^{n}$ sur la base $(P_{k})$ : ce polynôme est nul,
tous les $\mu_{k}$ le sont, donc $C = 0$. Le seul point de rédaction qui compte est de justifier l'unicité
en vérifiant les hypothèses de la question 15 (Hessenberg, régularité, compatibilité du coefficient de
$X^{n-1}$ avec la trace) : sans elle, on aurait seulement exhibé une solution parmi d'autres possibles.
La leçon à retenir pour la partie E : la seule perturbation de la dernière colonne qui préserve la
nilpotence de $J_{n}$ est la perturbation nulle.

**Question 17**

**Stratégie.** L'indication invite à écrire la matrice de la famille $(u^{k}(e_{1}))_{0\leqslant k\leqslant n-1}$ dans la base
$(e_{1},...,e_{n})$. Une récurrence montre que $u^{k}(e_{1})$ vit dans $Vect(e_{1},...,e_{k+1})$ avec une coordonnée non
nulle sur $e_{k+1}$ : la matrice obtenue est triangulaire supérieure à diagonale non nulle, donc inversible.

**Rédaction.** Notons $A = (a_{i,j})$ la matrice de $u$ dans $(e_{1},...,e_{n})$, supposée de Hessenberg régulière.
Ainsi, pour tout $j$,
$u(e_{j}) = \sum_{i=1}^{n}a_{i,j}e_{i} = \sum_{i=1}^{min(j+1,n)}a_{i,j}e_{i},$

puisque $a_{i,j} = 0$ dès que $i > j + 1$.
Affirmation. Pour tout $k \in \{0,...,n - 1\}$,

$u^{k}(e_{1}) \in Vect(e_{1},...,e_{k+1})$ et la coordonnée de $u^{k}(e_{1})$ sur $e_{k+1}$ vaut $\pi_{k} := \prod_{i=1}^{k}a_{i+1,i} /= 0.$

Démonstration par récurrence. Pour $k = 0$ : $u^{0}(e_{1}) = e_{1}$, de coordonnée $1 = \pi_{0}$ sur $e_{1}$ (produit vide).
Supposons l'affirmation vraie pour un $k \leqslant n - 2$ et écrivons $u^{k}(e_{1}) = \sum_{i=1}^{k+1} \lambda_{i}e_{i}$ avec $\lambda_{k+1} = \pi_{k}$.
Alors
$u^{k+1}(e_{1}) = \sum_{i=1}^{k+1}\lambda_{i} u(e_{i}), u(e_{i}) \in Vect(e_{1},...,e_{i+1}) \subset Vect(e_{1},...,e_{k+2}),$

donc $u^{k+1}(e_{1}) \in Vect(e_{1},...,e_{k+2})$. De plus, seul le terme $i = k +1$ peut contribuer à la coordonnée
sur $e_{k+2}$ (les $u(e_{i})$ pour $i \leqslant k$ sont dans $Vect(e_{1},...,e_{k+1})$), et cette contribution vaut $\lambda_{k+1}a_{k+2,k+1} =$
$\pi_{k} a_{k+2,k+1} = \pi_{k+1}$, non nul par régularité. L'affir $\bigl($ mation est dé $m_{n}o_{-}n_{1}$ trée. $\bigr)$
Par conséquent, la matrice $G$ de la famille $e_{1},u(e_{1}),...,u (e_{1})$ dans la base $(e_{1},...,e_{n})$
e $d$ s $e$ t $tG$ tria $=$ ngulaire $\pi$ sup$/=$ ér $0$ ieu:rela, dfaemciolleeffi $\bigl($ c $u$ i $e_{k}$ n $(e$ ts$)\bigr)$ diagonauxes $\pi t_{0}$ li $=$ bre $1$,$,$ e $\pi t_{1},$ c$.$ o$.$ m$.,$ m $\pi_{n}e_{-}e_{1}$ l,letocuosmpntoen $n$ nu $=$ ls. $d$ D $im$ on $E$ c
$\prod_{k=0}^{n-1} k 1 0_{\leqslant k\leqslant n-1}$
vecteurs,
$\bigl(u^{k}(e_{1})\bigr)_{0\leqslant k\leqslant n-1}$ est une base de $E.$

$\square$

**Commentaire du correcteur.** L'indication de l'énoncé est précieuse et il faut la suivre : c'est le
déterminant de la matrice de passage qui conclut, pas une vérification directe de liberté. Deux pièges.
(i) La récurrence doit porter sur deux informations simultanément (l'appartenance au sous-espace et
la valeur exacte du coefficient de tête); ne prouver que l'appartenance ne donne aucune information
sur la liberté. (ii) La régularité sert exactement une fois, mais de façon décisive : c'est elle qui rend
$\pi_{k}$ non nul. Une copie qui oublie de signaler que le produit est non nul n'a rien démontré. Notons que
ce résultat exprime que $e_{1}$ est un vecteur cyclique pour $u$; le vocabulaire n'est pas au programme,
la propriété si.

**Question 18**

**Stratégie.** La question 17 fournit une base formée des itérés de $e_{1}$ ; dans cette base, la matrice
de $u$ est presque $J_{n}$ — il reste à savoir où va le dernier vecteur, c'est-à-dire à établir $u^{n}(e_{1}) = 0$.
C'est ici qu'intervient l'hypothèse $\chi_{A} = X^{n}$ : elle donne la nilpotence de $A$, que l'on obtient par
trigonalisation.

**Rédaction.** Hors programme signalé. Le théorème de Cayley–Hamilton donnerait immédiatement
$A^{n} = \chi_{A}(A) = 0$, mais il ne figure pas au programme de PSI; on le remplace par l'argument de
trigonalisation ci-dessous, qui, lui, est au programme.
Soit $u \in \mathcal{L}(\mathbb{C}^{n})$ l'endomorphisme canoniquement associé à $A$, de matrice $A$ dans la base canonique
$(e_{1},...,e_{n})$.
Étape 1 : $u^{n} = 0$. Le polynôme caractéristique $\chi_{A} = X^{n}$ est scindé sur $\mathbb{C}$, donc $A$ est trigonalisable : il existe $Q \in GL_{n}(\mathbb{C})$ et $T$ triangulaire supérieure telles que $A = QTQ^{-1}$. Les coefficients
diagonaux de $T$ sont les valeurs propres de $A$ répétées avec multiplicité, et $\chi_{T} = \chi_{A} = X^{n}$ impose
qu'ils soient tous nuls : $T$ est triangulaire supérieure stricte. Notons $(\varepsilon_{1},...,\varepsilon_{n})$ la base canonique
et $G_{k} = Vect(\varepsilon_{1},...,\varepsilon_{k})$ (avec $G_{0} = \{0\}$); la stricte triangularité signifie $T\varepsilon_{k} \in G_{k-1}$ pour tout $k$,
donc $TG_{k} \subset G_{k-1}$, puis par récurrence immédiate $T^{n}G_{n} \subset G_{0} = \{0\}$, c'est-à-dire $T^{n} = 0$. Il vient
$A^{n} = QT^{n}Q^{-1} = 0$, donc $u^{n} = 0$ et en particulier $u^{n}(e_{1}) = 0$.

canoÉntiaqpuee2: $\mathcal{B}:_{\prime}$ la $=$ b $\bigl($ a $e$ se$,$ d $u$ e $($ s $e$ i$)$ t$,$ é$.$ ré$.$ s$.$.$,uA_{n-}é_{1}$ ta $(e$ nt$)\bigr)$ deesHt eusnseenbbaesregdreé $\mathbb{C}$ g $u_{n}$ l.ièNroe,tolansq $f$ ues $=$ tio $un_{k}($ 1 $e$ 7$)$ sp'aopuprli $0$ qu $\leqslant$ e $k$ à $\leqslant$ la $n$ b$-$ as $1$ e.
$1 1 1 k 1$
Alors
$u(f_{k}) = f_{k+1} (0 \leqslant k \leqslant n - 2), u(f_{n-1}) = u^{n}(e_{1}) = 0.$

Dans la base $\mathcal{B}^{\prime} = (f_{0},...,f_{n-1})$, la colonne d'indice $k + 1$ de la matrice de $u$ est donc le vecteur
colonne dont le seul coefficient non nul, égal à $1$, est en ligne $k + 2$ (pour $k \leqslant n - 2$), et la dernière
colonne est nulle : c'est exactement $J_{n} = (\delta_{i,j+1})$. Ainsi $Mat_{\mathcal{B}}\prime(u) = J_{n}$, et comme $Mat_{(e_{i})}(u) = A$,
la formule de changement de base donne

$A$ est semblable à $J_{n}.$

$\square$

**Commentaire du correcteur.** La question est courte si l'on dispose de Cayley–Hamilton, mais
celui-ci est hors programme en PSI : il faut donc écrire l'argument de trigonalisation, qui coûte cinq
lignes et rapporte la question. Erreur prévisible : affirmer « $\chi_{A} = X^{n}$ donc $A$ est nilpotente » sans
justification — c'est vrai, mais c'est un résultat à établir, pas une définition. Deuxième point de
vigilance : la nilpotence donne $u^{n}(e_{1}) = 0$, ce qui est exactement l'information manquante pour la
dernière colonne; il ne faut pas croire qu'il faut davantage. Enfin, il est prudent de conclure par la
formule de changement de base plutôt que d'affirmer la similitude : deux matrices représentant le
même endomorphisme dans deux bases sont semblables.
## Partie E — Somme de quatre endomorphismes de carré nul

On conserve les notations de la partie D, $n \geqslant 2$. Une matrice $A$ est presque triangulaire supérieure
lorsque $a_{i,j} = 0$ pour tout $(i,j)$ avec $i > j$, sauf pour $(n,n - 1)$ où l'on impose $a_{n,n-1} /= 0$. Enfin
$V = (\delta_{i,j+1}1_{i/=n})$ est la matrice $J_{n}$ privée de sa dernière ligne.

**Question 19**

**Stratégie.** On vérifie que $A + V$ est de Hessenberg régulière — c'est précisément le rôle de $V$ , qui
remplit la sous-diagonale là où $A$ est nulle, sans toucher au seul coefficient sous-diagonal non nul de
$A$ — puis que sa trace est nulle. La question 15 avec $P = X^{n}$ fournit $C_{0}$, et la question 18 conclut
à la similitude avec $J_{n}$.

**Rédaction.** Soit $A = (a_{i,j})$ presque triangulaire supérieure de trace nulle.
$A + V$ est de Hessenberg. Si $i > j + 1$, alors $i > j$ et $(i,j) /= (n,n - 1)$ (car $n > (n - 1) + 1$ est
faux), donc $a_{i,j} = 0$; de plus $V_{i,j} = \delta_{i,j+1}1_{i/=n} = 0$ puisque $i /= j + 1$. Donc $(A + V )_{i,j} = 0$.
$A + V$ est régulière. Pour $1 \leqslant i \leqslant n - 2$ : $(i + 1,i) /= (n,n - 1)$ et $i + 1 > i$, donc $a_{i+1,i} = 0$; et
$V_{i+1,i} = 1$ car $i + 1 /= n$. Donc $(A + V )_{i+1,i} = 1 /= 0$. Pour $i = n - 1$ : $V_{n,n-1} = 0$ (dernière ligne
nulle), donc $(A + V )_{n,n-1} = a_{n,n-1} /= 0$ par hypothèse.
Trace. La diagonale de $V$ est nulle, donc $tr(A + V ) = tr(A) + tr(V ) = 0$.
Le polynôme $P = X^{n}$ est unitaire de degré $n$, de coefficient $0 = -tr(A + V )$ sur $X^{n-1}$ : la
question 15, appliquée à la matrice de Hessenberg régulière $A + V$ , fournit $C_{0} \in \mathbb{C}^{n-1}$ tel que
$\chi_{A+V +E_{C0}} = X^{n}$.
Enfin, $E_{C0}$ n'a de coefficients non nuls qu'en positions $(i,n)$ avec $i \leqslant n-1$, c'est-à-dire strictement
au-dessus de la diagonale : ajouter $E_{C0}$ ne modifie ni le caractère de Hessenberg ni les coefficients
sous-diagonaux. Donc $A + V + E_{C0}$ est encore de Hessenberg régulière, de polynôme caractéristique
$X^{n}$ : la question 18 donne
$A + V + E_{C0}$ est semblable à $J_{n}.$
$\square$

**Remarque.** Pour $n = 2$ on a $V = 0$ et l'énoncé reste valable : $A$ est alors elle-même de Hessenberg
régulière.

**Commentaire du correcteur.** Question de vérification pure, mais qui exige un examen scrupuleux des cas d'indices : le coefficient $(n,n - 1)$ appartient à la sous-diagonale et non à la zone
strictement inférieure, distinction que l'énoncé exploite et qu'une lecture rapide manque. Piège symétrique : croire que $V$ complète la sous-diagonale partout ; sa dernière ligne est nulle, précisément
pour ne pas écraser $a_{n,n-1}$ — si $V$ valait $J_{n}$, la sous-diagonale en position $(n,n - 1)$ deviendrait
$a_{n,n-1} + 1$, qui pourrait être nulle, et la régularité tomberait. Enfin, il faut penser à revérifier que
$E_{C0}$ ne détruit pas la régularité avant d'appliquer la question 18.

**Question 20**

**Stratégie.** L'indication impose des supports disjoints : chaque coefficient de $J_{n}$ va dans $B_{1}$ ou
dans $B_{2}$. Comme le produit $E_{i+1,i}E_{j+1,j}$ n'est non nul que si $i = j + 1$, c'est-à-dire si deux indices
consécutifs sont dans le même paquet, il suffit de séparer les indices selon leur parité.

**Rédaction.** Écrivons $J_{n} = \sum_{i=1}^{n-1} E$ et posons
$B_{1} = \sum_{1\leqslant i\leqslant n-1}^{i+1,i}E_{i+1,i}, B_{2} = \sum_{1\leqslant i\leqslant n-1}E_{i+1,i},$

$i$ impair $i$ pair

de sorte que $B_{1} + B_{2} = J_{n}$. Calculons $B_{1}^{2}$ à l'aide de $E E = \delta_{b,c}E_{a,d}$ :
$B_{1}^{2} = \sum_{i,j impairs}E_{i+1,i}E_{j+1,j} = \sum_{i,j impairs}^{a,b c,d}\delta_{i,j+1} E_{i+1,j}.$

Or $i = j + 1$ avec $i$ et $j$ tous deux impairs est impossible (deux entiers consécutifs sont de parités
différentes) : tous les $\delta_{i,j+1}$ sont nuls et $B_{1}^{2} = 0$. Le même calcul avec $i,j$ pairs donne $B_{2}^{2} = 0$. Donc

$J_{n} = B_{1} + B_{2}$ avec $B_{1}^{2} = B_{2}^{2} = 0,$ c'est-à-dire $J_{n} \in \Sigma_{2}\mathcal{C}(\mathbb{C}^{n}).$

$\square$

**Commentaire du correcteur.** Question accessible à toute copie qui accepte de regarder $J_{n}$
comme une chaîne $e_{1} \mapsto e_{2} \mapsto \cdot\cdot\cdot \mapsto e_{n}$ : couper une chaîne en deux paquets alternés interdit
tout enchaînement de deux flèches dans le même paquet, donc annule le carré. Le piège consiste à
proposer une coupure « en deux moitiés » ( $i \leqslant n/2$ et $i > n/2$) : le carré n'est alors pas nul, car
deux flèches consécutives restent ensemble. Point de vigilance de rédaction : justifier $B_{1}^{2} = 0$ par un
calcul de supports, et non par un exemple en petite dimension.

**Question 21**

**Stratégie.** Même principe qu'à la question 20 : on découpe le support de $V +E_{C}$ de façon qu'aucun
ppaoquure $i$ t $\leqslant$ ne $n$ c$-$ on $2$ tieentn $E$ e deleusxfl«ècflhèecshe $n$ s » $\rightarrow$ co $j$ m. Cpoomsamblees $V$. Enn'ate **a** r **u** m **c** e **u** s **n** d **e** eflgèrcahpehaer,r $V$ ivafonutrennit $n$ le(ssflaèdcehrensiè $i$ r $\rightarrow$ e li $i$ g $+$ n $1$ e
$C$
erèsgtlneutloleu)t,.il suffit de placer la flèche $n \rightarrow j$ dans le paquet qui ne contient pas $j \rightarrow j + 1$ : la parité

**Rédaction.** Écrivons
$V = \sum_{i=1}^{n-2}E_{i+1,i}, E_{C} = \sum_{j=1}^{n-1}c_{j} E_{j,n},$

et posons

$B_{1} = \sum_{1\leqslant i\leqslant n-2}E_{i+1,i} +\sum_{1\leqslant j\leqslant n-1}c_{j} E_{j,n}, B_{2} = \sum_{1\leqslant i\leqslant n-2}E_{i+1,i} +\sum_{1\leqslant j\leqslant n-1}c_{j} E_{j,n}.$

$i$ impair $j$ pair $i$ pair $j$ impair

Par construction $B_{1} + B_{2} = V + E_{C}$.
**Calcul de** $B_{1}^{2}$**.** Les quatre familles de produits se traitent séparément, avec $E_{a,b}E_{c,d} = \delta_{b,c}E_{a,d}$,
$i,i^{\prime}$ impairs et $j,j^{\prime}$ pairs, $i,i^{\prime} \leqslant n - 2$, $j,j^{\prime} \leqslant n - 1$ :

$E_{i+1,i} E_{i}\prime_{+1,i}\prime = \delta_{i,i}\prime_{+1}E_{i+1,i}\prime = 0$ ( $i$ et $i^{\prime}$ impairs, donc $i /= i^{\prime} + 1),$

$E_{i+1,i} E_{j,n} = \delta_{i,j}E_{i+1,n} = 0$ ( $i$ impair, $j$ pair, donc $i /= j),$
$E_{j,n} E_{i}\prime_{+1,i}\prime = \delta_{n,i}\prime_{+1}E_{j,i}\prime = 0$ ( $i^{\prime} + 1 \leqslant n - 1 < n$)$,$
$E_{j,n} E_{j}\prime_{,n} = \delta_{n,j}\prime E_{j,n} = 0$ ( $j^{\prime} \leqslant n - 1 < n$)$.$

Tous les produits sont nuls, donc $B_{1}^{2} = 0$. Le calcul pour $B_{2}$ est identique : les deux premières lignes
utilisent cette fois « $i,i^{\prime}$ pairs » et « $i$ pair, $j$ impair », les deux dernières sont inchangées. Donc
$B_{2}^{2} = 0$ et
$V + E_{C} = B_{1} + B_{2}$ avec $B_{1}^{2} = B_{2}^{2} = 0.$

$\square$

$= n$
$1 1\rightarrow2 2 2\rightarrow3 3 3\rightarrow4 4 4\rightarrow5 5$ **pas** $5$ **d** $\rightarrow$ **e fl** $6$ **èche** $6$

**rboleuuge: :** $BB_{1 2}$ **(fl(èflcèhcehses** $i i\rightarrow\rightarrow i i++11$ **ppouorur** $i i$ **paimirp, aeitr,** $n$ **e** $\rightarrow$ **t** $nj\rightarrow$ **po** $j$ **urpo** $j$ **uirm** $j$ **papiari)r)**

**F** dpeo **ig** smi **u** tiê **r** om **e** ne $($ **7** $i$ c$,$–o $j$ uQ$)$ l.euAuerustc:iuocnnhea2qfl1uè(ce $n$ hce $=$ onu $6$'lae)ru:rrilveeesgternadpo $n$ hn,ecedtdelee $V$ cca $+$ orlro $E$ é $r^{C}$ ina,guoelù.puanrepflarèicthéein $j$ t $\rightarrow$ erd $i$ itredperuéxseflnètcehleesccooenffiséccieunttiveens

**Commentaire du correcteur.** La question paraît être une simple copie de la question 20; elle
demande en réalité une observation supplémentaire, décisive : aucune flèche n'arrive au sommet
$nn$ po, $\rightarrow$ upraq $j$ ruccoeriéqelauraepitalarutndieeprErnoidtèrruaeivtlaniiglonlneeandvueelce $V$ t $V$ leesedtténncuoonullpea.avgSeeacné $J$ cshco.euDleaer,aulixati.èflOmèncehcpeoom $n$ inp$-$ tred $1$ ned $\rightarrow$ vaigin $n$ ilsaisnrucéietvri:oeslepde'ducéntcievoeuflmpèacehgneet

$n$
pld'rionoitvdeucrristoesis,peyrrocldeousmiptpaurrinistéplesrso(lpderusoifltdèunciohtnsescnr $n$ uoli $\rightarrow$.séEsn $j$ qfivunoe,nltla'odvnaénersisfitlcetaeptniaotqénude $B$'t $o_{i}^{2}$ ou $=$ pbpli $0$ oesrdé.oàitceexluaimqiuniercolenstiqeuntat $j$ re $\rightarrow$ ty $j$ p $+$ es $1$ d)e;

**Question 22**

**Stratégie.** On suit l'indication : dans une base de trigonalisation, les sous-espaces $F_{k}$ engendrés
par les $k$ premiers vecteurs sont stables. On considère le premier indice $k$ pour lequel la restriction
de $v$ à $F_{k}$ n'est pas une homothétie — il existe puisque $v$ n'en est pas une — et l'on fabrique à partir
de $\epsilon_{k}$ un plan stable adapté. Le lemme sous-jacent : sur un sous-espace stable, « tout vecteur non
nul est propre » équivaut à « la restriction est une homothétie ».

**Rédaction.** Lemme. Soit $F$ un sous-espace de dimension $\geqslant 1$ stable par $v$. Si tout vecteur non
nnuull $x$ ded $F$ e $F$ estvévreificteeu $v$ r $(x$ p$)$ ro $=$ pr $\lambda$ e d $x$ e. S $v$,i a $d$ l $i$ o $m$ rs $Fv_{\vert}=_{F} 1$ es,tduisnoensho $F$ m $=$ oth $\mathbb{C}$ é $x$ tie, adleor $F$ s. $v$ Pre $=$ uv $\lambda$ e. C $id$ haqpuaervleicntéeaurriténoent
c $\lambda$'e $x$ st $+$ fi $\lambda$ ni. $y$ S $=$ up $v$ p $(x$ os $+$ on $y$ s$) =dim\lambda F^{x}\geqslant(x2+$ e $y$ t$)$,sdoi'eonùtp $x$ a$,$ r $y$ li $\in$ be $F$ rténdoen $($ n $x$ u$,y$ ls$)$ e$:^{0}$ t $\lambda$ no $=$ n $\lambda$ co $l^{\vert}i^{F}$ né $=$ air $\lambda e^{x}$ s$.^{0}$;Aa $i^{F}$ lnosrisd $x$ eu $+$ x $y$ ve$/=$ cte $0$ uerst

$x y x+y x x+y y$
non colinéaires de $F$ portent le même scalaire; en particulier tous les vecteurs d'une base de $F$ ont
le même $\lambda$, et par linéarité $v_{\vert F} = \lambda id_{F}$. $\square$
Venons-en à la question. Comme $v$ n'est pas une homothétie, $n \geqslant 2$. Le corps étant $\mathbb{C}$, $v$ est
trigonalisable : il existe une base $(\epsilon_{1},...,\epsilon_{n})$ de $\mathbb{C}^{n}$ dans laquelle la matrice $T = (t )$ de $v$ est
triangulaire supérieure. Posons $F_{k} = Vect(\epsilon_{1},...,\epsilon_{k})$; la triangularité s'écrit $v(\epsilon_{j}) =\sum_{i\leqslant j}^{i,j} t_{i,j}\epsilon_{i}$,

donc chaque $F_{k}$ est stable par $v$.
admLe'tenusnemplbulsep $\{$ e $j$ ti $\in$ t é $\{$ l $1$ ém$,.$ e$.$ n$.$ t$,nk\}$. C$: vo^{\vert}m^{F_{j}}$ mne'e $vs_{\vert}t_{F1}$ peasstuunneehhoommootthhééttiieeddee $F$ l $a^{j}\}$ drcoointeti $F$ e $n_{1}$ t( $n$ on(caa $v$ r $(v\epsilon_{1}^{\vert F})^{n}==t_{1}v_{,1}$) $\epsilon:_{1}$)il,

on a $k \geqslant 2$, et par minimalité $v_{\vert F_{k-1}} = \lambda id_{F_{k-1}}$ pour un certain $\lambda \in \mathbb{C}$. Écrivons

$v(\epsilon_{k}) = z + t_{k,k}\epsilon_{k}, z = \sum_{i=1}^{k-1}t_{i,k}\epsilon_{i} \in F_{k-1}.$

Cas 1 : $z /= 0$. Posons $P = Vect(z,\epsilon_{k})$. Comme $z \in F_{k-1}$ et $\epsilon_{k} \in/ F_{k-1}$, la famille $(z,\epsilon_{k})$ est libre
et $P$ est un plan. Il est stable : $v(z) = \lambda z \in P$ et $v(\epsilon_{k}) = z + t_{k,k}\epsilon_{k} \in P$. Enfin $\epsilon_{k} \in P$ n'est pas

vecteur propre de $v$ : pour tout $\mu \in \mathbb{C}$, $v(\epsilon_{k}) - \mu\epsilon_{k} = z + (t_{k,k} - \mu)\epsilon_{k} /= 0$ puisque $z /= 0$ et que
$(z,\epsilon_{k})$ est libre.
Cas 2 : $z = 0$. Alors $v(\epsilon_{k}) = t_{k,k}\epsilon_{k}$. Si l'on avait $t_{k,k} = \lambda$, alors $v$ vaudrait $\lambda id$ sur $F_{k-1}$ et sur $\mathbb{C}\epsilon_{k}$,
donc sur $F_{k} = F_{k-1} \oplus \mathbb{C}\epsilon_{k}$, contredisant la définition de $k$. Donc $t_{k,k} /= \lambda$. Posons $P = Vect(\epsilon_{1},\epsilon_{k})$ :
c'est un plan, stable car $v(\epsilon_{1}) = \lambda\epsilon_{1}$ et $v(\epsilon_{k}) = t_{k,k}\epsilon_{k}$. Le vecteur $x = \epsilon_{1} + \epsilon_{k} \in P$ est non nul et
n'est pas vecteur propre : $v(x) = \lambda\epsilon_{1} + t_{k,k}\epsilon_{k}$, et $v(x) = \mu x$ imposerait $\mu = \lambda$ et $\mu = t_{k,k}$, donc
$\lambda = t_{k,k}$, exclu.
Dans les deux cas :

il existe un plan $P$ stable par $v$ contenant un vecteur non nul qui n'est pas vecteur propre de $v.$

$\square$

**Commentaire du correcteur.** Question la plus subtile de la partie E. L'erreur naturelle est de
prendre le plan $F_{2}$ de la base de trigonalisation et d'espérer qu'il convienne : c'est faux dès que $v$ agit
sur $F_{2}$ comme une homothétie (par exemple si $v$ est diagonale avec deux premiers coefficients égaux
et un troisième différent). Symétriquement, il est tentant de partir d'un vecteur $x$ tel que $(x,v(x))$
soit libre — un tel $x$ existe bien — mais rien ne garantit qu'un plan stable le contienne : pour $v = J_{3}$
et $x = e_{1}$, l'unique plan stable est $Vect(e_{2},e_{3})$, qui ne contient pas $e_{1}$. Le bon mouvement est donc de
descendre le long du drapeau de trigonalisation jusqu'au premier étage où l'homothétie casse. Point
de vigilance annexe : le lemme « tout vecteur non nul est propre $\Rightarrow$ homothétie » doit être démontré
(c'est un classique, mais il n'est pas au programme comme tel).

**Question 23**

**Stratégie.** La question 22 fournit un plan stable $P$ et un vecteur $x \in P$ non propre; alors $(x,v(x))$
uleesntbeulobncaes $C$ eb,adcseee $\mathbb{C}$ q $d^{n}$ ue,' $P$ ulanedstacanobsnijlliuatgqéaudieselolen $P$ lpadaoprnrunenmeeliaèmrfeaotrcrmoicleoentdnriieaagndogenulalaaleimrpeaaptrraibrclebocldosecrs $vé^{\vert}$ a $v^{P}$ loiuseelsutsea $\bigl($. $n^{0 1}$ I $\bigr)$ sl.trEoesuntcehcoàermtarpiulgéobtnaloancltis $B$ eenr.

**Rédaction.** Soit $M \in \mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$ et $v$ l'endomorphisme de $\mathbb{C}^{n}$ canoniquement associé. Si
$v$ était une homothétie $\lambda id$, on aurait $M = \lambda I_{n} \in Vect(I_{n})$ : donc $v$ n'est pas une homothétie et la
question 22 fournit un plan $P$ stable par $v$ et un vecteur $x \in P$, $x /= 0$, qui n'est pas vecteur propre
de $v$.
La famille $(x,v(x))$ est libre : sinon, $x$ étant non nul, on aurait $v(x) = \alpha x$ pour un $\alpha \in \mathbb{C}$,
c'est-à-dire $x$ vecteur propre. Comme $P$ est stable et $x \in P$, on a $v(x) \in P$ ; la famille libre
$(f_{1},f_{2}) = (x,v(x))$ de $P$, de cardinal $2 = dimP$, en est donc une base. Complétons-la en une base
$\mathcal{B} = (f_{1},f_{2},f_{3},...,f_{n})$ de $\mathbb{C}^{n}$.

Comme $P = Vect(f_{1},f_{2})$ est stable par $v$, les colonnes $1$ et $2$ de $Mat_{\mathcal{B}}(v)$ n'ont de coefficients
non nuls que sur les deux premières lignes :

$Mat_{\mathcal{B}}(v) = \bigl((B0) C\ast_{\prime}\bigr), B = Mat_{(f1,f2)}(v_{\vert P}), C^{\prime} \in \mathcal{M}_{n-2}(\mathbb{C}).$

De plus $v(f_{1 \prime}) = v(x) = f_{2}$, donc la première colonne de $B$ est $\bigl(_{1}^{0}\bigr)$ et $b_{2,1} = 1 /= 0$.

Enfin $C \in \mathcal{M}_{n-2}(\mathbb{C})$ est trigonalisable sur $\bigl(\mathbb{C}I$: il e $($ x $0$ i$)$ s $\bigr)$ te $Q \in GL_{n-2}(\mathbb{C})$ et $C\bigl($ tr $I$ iangu $(0$ la$)$ ir $\bigr)$ e su-

$-1 \prime 2 2$
périeure telles que $Q C Q = C$. Posons $R = \in GL_{n}(\mathbb{C})$, d'inverse $-_{1}$ . Le
$(0) Q (0) Q$
produit par blocs donne

$R^{-1} \bigl((B0) C\ast_{\prime}\bigr)R = \bigl((B0) Q_{-}\ast_{1}QC_{\prime}Q\bigr) = \bigl((B0) C\ast\bigr).$

Par transitivité de la similitude (M est semblable à $Mat_{\mathcal{B}}(v)$ par changement de base) :

$M$ est semblable à $\bigl((B0) C\ast\bigr), b_{2,1} /= 0, C$ triangulaire supérieure$.$

$\square$

**Commentaire du correcteur.** Trois étapes, trois pièges. (i) Justifier que $v$ n'est pas une homothétie : c'est exactement la traduction de $M \in/ Vect(I_{n})$, et il faut l'écrire pour appliquer la
q $($ re $2$ us$,$ et $1$ se$)$ ti;:olnl'ao2rcd2or.nej(uiiing)vaCeisrhosneoislpeiraprllaaucnbeearsameita $($ te $x$ rn$,$ ic $v\left($ e $1x$ d$,)2$ i $\right)$ ag.do(eniiai $P$)leLdpaaantrsribgcleootncasolri $d$ ds $i$ ar $a$ et $g$ io $($: $I$ nc$,$'de $Q$ ust$)$ blclaoeicsqs $C$ eu $i^{\prime}B$ mneientdcholeiatn $1$ pgéaensetcpalosessiebtriloolnce

$2$
nul nul, ce qui se vérifie par un produit par blocs — étape que beaucoup de copies escamotent alors
qu'elle est la seule justification propre.

**Question 24**

**Stratégie.** La question 23 donne une matrice triangulaire supérieure à un accident près, situé en
position $(2,1)$; il faut le déplacer en $(n,n - 1)$. Deux opérations élémentaires y parviennent : la
transposition, qui envoie la position $(2,1)$ sur $(1,2)$ et échange triangulaire supérieure et inférieure,
puis le retournement des indices $i \mapsto n+1-i$ (conjugaison par la matrice de permutation associée),
qui renvoie $(1,2)$ sur $(n,n-1)$ et rétablit la triangularité supérieure. On applique donc la question 23
à $tM$.

**Rédaction.** Soit $M \in \mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$. Alors $tM \in/ Vect(I_{n})$ : si $tM = \lambda I_{n}$, alors $M = \lambda I_{n}$ par
transposition. D'après la question 23, il existe $Q \in GL_{n}(\mathbb{C})$ tel que

$tM = QN Q^{-1}, N = \bigl((B0) C\ast\bigr), b_{2,1} /= 0, C$ triangulaire supérieure$.$

La matrice $N$ est donc triangulaire supérieure, sauf en position $(2,1)$ où son coefficient $b_{2,1}$ est non
nul : $N_{i,j} = 0$ pour $i > j$ sauf $(i,j) = (2,1)$.
Étape 1 : transposition. De $tM = QNQ^{-1}$ on tire, en transposant, $M = t(Q^{-1})^{t}N^{t}Q =$
$\bigl(o^{t}$ ù $Q$ s $\bigr)o^{-}n^{1}c^{t}N$ oe $ffi^{t}Q$ cie:n $M$ t vaeustt $b$ sem$/=$ bla $0$ b.le à $tN$. Et $tN$ est triangulaire inférieure sauf en position $(1,2)$,

$2,1$
Étape 2 : retournement. Soit $K = (\delta_{i,n+1-j})_{1\leqslant i,j\leqslant n}$ la matrice de permutation qui envoie le
$j$-ième vecteur de la base canonique sur le $(n + 1 - j)$-ième. Elle est inversible et $K^{2} = I_{n}$, donc
$K^{-1} = K$. Pour toute matrice $S$,

$(KSK)_{i,j} = \sum_{k,l}K_{i,k}S_{k,l}K_{l,j} = S_{n+1-i, n+1-j},$

puisque $K_{i,k} = 1$ si et seulement si $k = n+1-i$, et $K_{l,j} = 1$ si et seulement si $l = n+1-j$. Posons
$A^{\prime} = K^{t}N K^{-1}$, semblable à $tN$ donc à $M$. Alors :

— si $i > j$ et $(i,j) /= (n,n - 1)$, alors $n + 1 - i < n + 1 - j$ et $(n + 1 - i,n + 1 - j) /= (1,2)$, donc
$A_{i,j}^{\prime} = (^{t}N)_{n+1-i,n+1-j} = 0$ (car $tN$ est triangulaire inférieure hors de la position $(1,2)$);
— $A_{n,n-1}^{\prime} = (^{t}N)_{1,2} = b_{2,1} /= 0$.
Autrement dit $A^{\prime}$ est presque triangulaire supérieure, et $M$ lui est semblable :

toute matrice de $\mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$ est semblable à une matrice presque triangulaire supérieure.

$\square$

transposition
puis $i \mapsto n + 1 - i$

question 23 : accident en $(2,1)$ presque triangulaire sup. : accident en $(n,n - 1)$

**Figure 8** – Question 24 ( $n = 6$) : la forme obtenue à la question 23 est triangulaire supérieure à
un coefficient près, situé en $(2,1)$. Transposer puis retourner l'ordre des indices ramène cet unique
accident en position $(n,n - 1)$ sans détruire la triangularité.

**Commentaire du correcteur.** C'est la question où l'on peut perdre beaucoup de temps faute
d'avoir identifié la bonne symétrie. Deux remarques. D'abord, on ne peut pas se contenter du retournement seul : celui-ci transforme « triangulaire supérieure avec accident en $(2,1)$ » en « triangulaire
inférieure avec accident en $(n - 1,n)$ », ce qui n'est pas la forme voulue; la transposition est indispensable pour échanger les deux triangles. Ensuite, il faut bien appliquer la question 23 à $tM$ et non
à $M$, sans quoi on obtient une matrice semblable à $tM$ et non à $M$ — la propriété « toute matrice
est semblable à sa transposée » est vraie mais hors programme, et on n'en a pas besoin ici : il suffit
de transposer une relation de similitude, ce qui est licite car $t(QNQ^{-1}) = (^{t}Q)^{-1 t}N^{t}Q$. Point de
vigilance calculatoire : la formule $(KSK)_{i,j} = S_{n+1-i,n+1-j}$ mérite d'être établie, et non devinée.

**Question 25**

**Stratégie.** Il suffit d'assembler : on écarte d'abord les cas dégénérés (dimension $\leqslant 1$, matrice
scalaire), puis, pour une matrice non scalaire de trace nulle, on la rend presque triangulaire supérieure
(question 24), on lui ajoute $V + E_{C0}$ pour tomber sur une matrice semblable à $J_{n}$ (question 19), on
décompose cette dernière en deux carrés nuls (question 20) et $V +E_{C0}$ en deux autres (question 21).
Le tout fait quatre termes, la conjugaison et le passage à l'opposé préservant la condition « de carré
nul ».

**Rédaction.** Soit $E$ de dimension finie $n$ et $u \in \mathcal{L}(E)$ de trace nulle.
Cas dégénérés. Si $n = 0$, alors $u = 0$ et $u = 0 + 0 + 0 + 0$ convient. Si $n = 1$, alors $u$ est une
homothétie $\lambda id$ de trace $\lambda = 0$, donc $u = 0$ et la même écriture convient. On suppose désormais
$n \geqslant 2$.

Fixons une base $\mathcal{B}$ de $E$ et posons $A = Mat_{\mathcal{B}}(u)$, de trace nulle.
Cas scalaire. Si $A \in Vect(I_{n})$, écrivons $A = \lambda I_{n}$ ; alors $0 = tr(A) = n\lambda$ donne $\lambda = 0$, donc
$u = 0 = 0 + 0 + 0 + 0$ et $u \in \Sigma_{4}\mathcal{C}(E)$.
Cas général. Supposons $A \in/ Vect(I_{n})$. D'après la question 24, il existe $R \in GL_{n}(\mathbb{C})$ et $A^{\prime}$
presque triangulaire supérieure telles que $A = RA^{\prime}R^{-1}$. La trace étant invariante par similitude,
$tr(A^{\prime}) = tr(A) = 0$. La question 19 fournit alors $C_{0} \in \mathbb{C}^{n-1}$ et $Q \in GL_{n}(\mathbb{C})$ tels que

$A^{\prime} + V + E_{C0} = QJ_{n} Q^{-1}.$

D'après la question 20, $J_{n} = D_{1}+D_{2}$ avec $D_{1}^{2} = D_{2}^{2} = 0$; d'après la question 21, $V +E_{C0} = B_{1}+B_{2}$
avec $B_{1}^{2} = B_{2}^{2} = 0$. Donc

$A^{\prime} = Q(D_{1} + D_{2})Q^{-1} - (B_{1} + B_{2}) = QD_{1}Q^{-1} +QD_{2}Q^{-1} +(-B_{1})+(-B_{2}),$
$\{ \}_{S}\{_{1} \} \{ \}_{S}\{_{2} \} \{ \}_{S}\{_{3} \} \{ \}_{S}\{_{4} \}$

et chacune des quatre matrices est de carré nul : $(QD_{i}Q^{-1})^{2} = QD_{i}^{2}Q^{-1} = 0$ et $(-B_{i})^{2} = B_{i}^{2} = 0$.
En conjuguant par $R$,

$A = RA^{\prime}R^{-1} = \sum_{k=1}^{4}RS_{k}R^{-1}, (RS_{k}R^{-1})^{2} = RS_{k}^{2}R^{-1} = 0.$

oEnnfionb,tieenntno $ut_{2}$ an $=$ t $\Phi\Phi_{-}:_{1}\mathcal{L}\bigl(\left(RES) \rightarrow R_{-}\mathcal{M}_{1})_{n 2}\bigr)(\mathbb{C}=)$ l $0$',isdoomnocrp $u$ his $\in$ m $\mathcal{C}$ e $($ d $E$'a$)$,lgeètb $u$ re $=$ s $vu\mapsto+Muat+_{\mathcal{B}}(uv)$ e $+$ t $uu_{k}$. $=$ Ai $\Phi n^{-}$ s $i^{1}(RS_{k}R^{-1})$,

$k k k 1 2 3 4$

$tr(u) = 0 =\Rightarrow u \in \Sigma_{4}\mathcal{C}(E).$

$\square$

**Remarque.** En combinant avec la question 1, on obtient l'égalité, pour tout espace $E$ de dimension
finie :
$\Sigma_{4}\mathcal{C}(E) = \Sigma_{\infty}\mathcal{C}(E) = H(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\},$

(l'inclusion $\Sigma_{4}\mathcal{C}(E) \subset H(E)$ venant de la nullité de la trace de chaque terme). Et comme $0 \in \mathcal{C}(E)$,
la suite $\Sigma_{1} \subset \Sigma_{2} \subset \Sigma_{3} \subset \Sigma_{4}$ est croissante; la partie C montre que l'inclusion $\Sigma_{3} \subsetneq \Sigma_{4}$ est stricte
dès que $dimE \geqslant 5$. Le nombre $4$ est donc optimal en dimension au moins $5$.

$u$ de trace nulle Q25 : $A^{\prime} = QD_{1}Q^{-1} + QD_{2}Q^{-1} - B_{1} - B_{2}$
matrice $A$ non scalaire quatre matrices de carré nul

Q24 : $A \sim A^{\prime}$ Q20 : $J_{n} = D_{1} + D_{2}$
presque triangulaire sup. $D_{i}^{2} = 0$

$\prime$ Q21 : $V + E_{C_{0}} = B_{1} + B_{2}$
Q19 : $A + V + E_{C_{0}} \sim J_{n} 2$
$B_{i} = 0$

**Figure 9** – Architecture de la question 25 : chaque brique des questions 19 à 24 fournit un terme,
et la somme des quatre reconstitue $u$.

**Commentaire du correcteur.** Question de synthèse, courte à rédiger mais exigeante sur trois
points. (i) Les cas dégénérés : la question 24 ne s'applique qu'aux matrices non scalaires et la
partie E suppose $n \geqslant 2$; il faut donc traiter à part $n \leqslant 1$ et $A = \lambda I_{n}$ — c'est là qu'une copie perd
des points sans s'en rendre compte, d'autant que l'hypothèse de trace nulle rend ces cas triviaux. (ii)
La stabilité de la condition $X^{2} = 0$ par conjugaison et par passage à l'opposé doit être écrite : c'est
ce qui autorise à transporter les décompositions le long des similitudes. (iii) Le signe : $V + E_{C0}$ est
retranché, donc ce sont $-B_{1}$ et $-B_{2}$ qui interviennent; l'oubli du signe ne change pas la conclusion
(puisque $(-B)^{2} = B^{2}$) mais rend le calcul faux. On soulignera pour finir que le résultat obtenu est
optimal : la partie C interdit de descendre à trois termes.
## Bilan de la copie

Le problème est une belle progression : une obstruction évidente (la trace), une réciproque facile
mais coûteuse en nombre de termes ( $\Sigma_{\infty} = H$), une borne inférieure ( $3$ termes ne suffisent pas),
et enfin la valeur exacte ( $4$ termes suffisent toujours). Les outils mobilisés sont exclusivement ceux
du programme de PSI : théorème du rang, sous-espaces stables, matrices par blocs, déterminants et
développement en mineurs, polynôme caractéristique, trigonalisation sur $\mathbb{C}$, familles échelonnées en

degré. Deux notions naturelles ont été écartées parce qu'elles sont hors programme et remplacées par
des arguments équivalents : le théorème de Cayley–Hamilton (question 18, remplacé par la trigonalisation) et la similitude d'une matrice à sa transposée (question 24, remplacée par la transposition
d'une relation de similitude). Le polynôme minimal et les sous-espaces caractéristiques, également
hors programme en PSI, n'ont jamais été nécessaires.
