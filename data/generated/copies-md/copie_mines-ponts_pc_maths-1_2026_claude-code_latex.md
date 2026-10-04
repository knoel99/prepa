# Mines-Ponts 2026 — Maths 1 — filière PC

La Belle Copie — copie IA

Sommes d'endomorphismes de carré nul
## En-tête et avertissement

**Épreuve.** Concours commun Mines-Ponts, session 2026, première épreuve de mathématiques,
filière PC (référence de l'énoncé : A2026 – MATH I PC). Durée 3 heures, calculatrice interdite. Énoncé
de 6 pages, 25 questions réparties en cinq parties A à E.
**Sources.** Cette copie a été rédigée à partir de deux documents seulement : l'énoncé de l'épreuve
et le programme officiel de mathématiques de la filière PC (millésime 2021, applicable à la session
2026). Aucune source émanant du concours autre que l'énoncé n'a été utilisée : on ne trouvera ici
**aucune** statistique de réussite, **aucun** élément de barème, **aucune** attente attribuée aux correcteurs.
Les blocs « Commentaire du correcteur » n'engagent que l'analyse de l'auteur de cette copie : ils
signalent le piège tel que je l'identifie, l'erreur que je juge probable, et le point de vigilance de
rédaction. Ils sont à lire comme une relecture experte, et rien de plus.
**Thème et fil directeur.** Le problème étudie les endomorphismes d'un $\mathbb{C}$-espace vectoriel de
dimension finie qui s'écrivent comme somme de $p$ endomorphismes de carré nul. La partie A réduit
un endomorphisme de carré nul à une forme normale par blocs, ce qui fournit la seule obstruction
évidente à une telle décomposition : la trace nulle. La partie B montre que cette obstruction est
la seule si l'on s'autorise un nombre arbitraire de termes : $\Sigma_{\infty}\mathcal{C}(E)$ est exactement l'hyperplan des
endomorphismes de trace nulle. La partie C exhibe, en dimension $n \geqslant 5$, un endomorphisme de trace
nulle qui n'est **pas** somme de trois carrés nuls : trois termes ne suffisent donc pas. Les parties D et E
ferment l'étau : après un intermède technique sur les matrices de Hessenberg (partie D, qui fournit
un « théorème de complétion du polynôme caractéristique »), la partie E établit que quatre termes
suffisent toujours. Le résultat final est donc net : pour $n \geqslant 5$,

$\Sigma_{3}\mathcal{C}(E) \subsetneq \Sigma_{4}\mathcal{C}(E) = \Sigma_{\infty}\mathcal{C}(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}.$
## Carte stratégique

**Ce qui est indépendant.** L'énoncé le dit lui-même : les cinq parties sont largement indépendantes, seule la partie E utilise pleinement la partie D. En pratique :

— **A (Q1–Q5)** : pure réduction de première/deuxième année. Aucune dépendance. C'est la partie
à traiter en premier, tête reposée, sans y passer plus de 35 minutes.

— **B (Q6–Q8)** : calcul matriciel élémentaire sur les $E_{i,j}$, puis un argument de famille génératrice.
Indépendante de A, sauf la trace nulle de Q1 réutilisée en Q8. Très rentable.

— **C (Q9–Q13)** : la partie la plus « raisonnement », avec un théorème admis (Wang et Wu). Q10
et Q12 sont les deux verrous.

— **D (Q14–Q18)** : technique, mais mécanique une fois le bon découpage par blocs trouvé (Q14).
Q15 est le cœur du problème et sert deux fois en partie E.

— **E (Q19–Q25)** : assemblage. Q19–Q21 sont accessibles dès que D est faite; Q22–Q24 forment
un bloc de réduction autonome; Q25 est la synthèse.

**Ordre de traitement conseillé** (3 heures, pas de calculatrice) :

A $-\rightarrow$ B $-\rightarrow$ D $-\rightarrow$ E (Q19–Q21, puis Q25 en admettant Q24) $-\rightarrow$ E (Q22–Q24) $-\rightarrow$ C$.$

Deux remarques sur cet ordre. D'abord, Q25 est parfaitement rédigeable en admettant Q24 : c'est
un assemblage de Q19, Q20, Q21 et Q24, et l'énoncé invite explicitement à « combiner plusieurs
résultats antérieurs ». Ne pas la laisser blanche sous prétexte que Q24 résiste. Ensuite, la partie C
se suffit à elle-même et rapporte des points sur Q9 et Q13 même si Q10–Q12 ne sont pas terminées :
Q9 est une simple construction explicite.
**Questions que je juge discriminantes** (analyse personnelle, fondée sur la seule structure
mathématique du problème) :

— **Q5** — l'unicité de $m$, que l'on oublie de traiter;

— **Q10** — il faut regrouper $(w - v)^{2}$ en $w(w - v) - vw$ pour obtenir $2rg(w)$ et non $3rg(w)$;

— **Q12** — le passage « $-a$ semblable à $a$ » $\Rightarrow$ « le spectre est symétrique avec multiplicités »;

— **Q14** — trouver le découpage par blocs de la sous-matrice extraite;
— **Q15** — reconnaître que $(P_{1},...,P_{n-1})$ est échelonnée en degrés, donc une base de $\mathbb{C}_{n-2}[X]$;

— **Q21** — la construction explicite, avec l'argument de parité;

— **Q24** — la récurrence, et surtout le choix du vecteur propre.

**Coquille de l'énoncé.** À la question 14, l'énoncé imprime « Présiser » pour « Préciser ».
Coquille purement typographique, sans incidence.
## Partie A — Réduction des endomorphismes de carré nul

Cadre : $E$ de dimension finie $n > 0$, $u \in \mathcal{L}(E)$, $u^{2} = 0$, $u /= 0$, $r = rg(u)$.

**Question 1**

**Stratégie.** Une valeur propre de $u$ est annulée par le polynôme $X^{2}$, qui annule $u$. Comme on
travaille sur $\mathbb{C}$, le polynôme caractéristique est scindé : la trace, somme des valeurs propres comptées
avec multiplicité, s'en déduit immédiatement.

**Rédaction.** Soit $\lambda \in \mathbb{C}$ une valeur propre de $u$ et $x$ un vecteur propre associé, donc $x /= 0$ et
$u(x) = \lambda x$. Alors
$0 = u^{2}(x) = u(\lambda x) = \lambda u(x) = \lambda^{2}x.$

Comme $x /= 0$, on obtient $\lambda^{2} = 0$, c'est-à-dire $\lambda = 0$. Réciproquement, $E$ étant de dimension $n > 0$
sur $\mathbb{C}$, le polynôme caractéristique $\chi_{u}$ est de degré $n \geqslant 1$ et scindé sur $\mathbb{C}$ : il admet au moins une
racine, donc $u$ admet au moins une valeur propre. Par ce qui précède,

$Sp(u) = \{0\}.$

Le polynôme caractéristique $\chi_{u}$ est unitaire, de degré $n$, scindé sur $\mathbb{C}$, et sa seule racine est $0$ : donc
$\chi_{u} = X^{n}$. Or le coefficient de $X^{n-1}$ dans $\chi$ vaut $-tr(u)$; ici il est nul, donc
$\frac{u}{Sp(u) = \{0\} et tr(u) = 0.}$

$\square$

**Commentaire du correcteur.** Question d'ouverture, à traiter en cinq lignes. Deux pièges, tous
deux de rigueur et non de technique. Le premier : écrire « $\lambda^{2} = 0$ donc $\lambda = 0$ » suppose d'avoir
simplifié par $x /= 0$ — il faut l'écrire. Le second, plus coûteux : conclure $tr(u) = 0$ « puisque la seule
valeur propre est $0$ » sans dire pourquoi la trace est la somme des valeurs propres avec multiplicité.
Sur $\mathbb{C}$ c'est licite car $\chi_{u}$ est scindé (théorème au programme de PC : expression de la trace d'une
matrice trigonalisable à l'aide de ses valeurs propres); sur $\mathbb{R}$ l'argument tomberait. Variante tout
aussi acceptable : $u$ est nilpotent d'indice $\leqslant 2$, donc trigonalisable de diagonale nulle, donc de trace
nulle. Une troisième voie, purement matricielle, consiste à utiliser $Im(u) \subset Ker(u)$ et la forme obtenue
en Q4 — mais elle est circulaire si l'on n'a pas encore Q4 : je la déconseille ici.

**Question 2**

**Stratégie.** L'hypothèse $u^{2} = 0$ se traduit exactement par l'inclusion $Im(u) \subset Ker(u)$. Le théorème
du rang transforme cette inclusion en une inégalité de dimensions.

**Rédaction.** Soit $y \in Im(u)$ : il existe $x \in E$ tel que $y = u(x)$, et alors $u(y) = u^{2}(x) = 0$, donc
$y \in Ker(u)$. Ainsi
$Im(u) \subset Ker(u).$
En passant aux dimensions (inclusion de sous-espaces d'un espace de dimension finie) : $rg(u) \leqslant$
$dimKer(u)$. Le théorème du rang donne $dimKer(u) = n - r$, d'où $r \leqslant n - r$, c'est-à-dire

$r \leqslant \frac{n}{2}.$

$\square$

**Commentaire du correcteur.** Question de cours déguisée, à ne pas rater. Le seul écueil que je
vois : démontrer l'inclusion dans le mauvais sens ( $Ker \subset Im$, qui est fausse en général — prendre
$n = 3$ et $r = 1$, où $dimKer(u) = 2 > 1 = dimIm(u)$). Noter que l'énoncé souffle l'inclusion («
en comparant noyau et image pour l'inclusion ») : il faut la démontrer quand même, en une ligne,
plutôt que de l'invoquer.

**Question 3**

**Stratégie.** L'existence d'un supplémentaire du noyau est acquise en dimension finie; sa dimension
vaut $r$ par le théorème du rang. La liberté de la famille image se lit alors dans le fait qu'un vecteur
du supplémentaire annulé par $u$ est nul.

**Rédaction.** Existence. $E$ est de dimension finie, donc le sous-espace $Ker(u)$ admet un supplé-
$d$ m $i$ e $m$ nt $S$ ai $=$ re $nS-$ d $d$ a $i$ n $m$ s $KEer$: $(uE) == nK-er\left(un)-\oplus rS)$ . $=$ P $r$ a.rClaomfomrme u $u$ le$/=$ d $0$ e, Gonraass $r$ m $\geqslant$ an $1$ n;(uonuelebatsheéo $(e$ rè$,$ m$.$ e$..$ d$,e$ u $)$ radneg) $S$,
$1 r$
est une famille libre de $E$ et vérifie bien

$Ker(u) \oplus Vect(e_{1},...,e_{r}) = E.$

$\Bigl($ Liberté de $\Bigr)$ la famille image. Soient $\lambda_{1},...,\lambda_{r} \in \mathbb{C}$ tels que $\sum_{i=1}^{r} \lambda_{i} u(e_{i}) = 0$. Par linéarité,
$u \sum_{i=1}^{r} \lambda_{i}e_{i} = 0$, donc le vecteur $x = \sum_{i=1}^{r} \lambda_{i}e_{i}$ appartient à $Ker(u)$. Mais $x$ appartient aussi à

$S = Vect(e_{1},...,e_{r})$, et la somme $Ker(u) \oplus S$ est directe : donc $x = 0$. La famille $(e_{1},...,e_{r})$ étant
libre, tous les $\lambda_{i}$ sont nuls. Ainsi

$(u(e_{1}),...,u(e_{r}))$ est une famille libre de $E.$

$\square$

**Commentaire du correcteur.** Question charnière : c'est elle qui prépare la base de Q4. Le piège
de rédaction est classique et coûte cher : conclure $x \in Ker(u) \cap S = \{0\}$ sans avoir dit que $x$ est
aussi dans $S$. Il faut les deux appartenances. Autre vigilance : ne pas oublier de justifier $r \geqslant 1$ (donc
que la famille n'est pas vide) — c'est là que sert l'hypothèse $u /= 0$, qui n'a servi à rien jusqu'ici.
Enfin, la famille $(u(e_{1}),...,u(e_{r}))$ est libre et de cardinal $r = rg(u)$ : c'est donc une base de $Im(u)$,
remarque qu'il est rentable de faire dès maintenant, car Q4 en a besoin.

**Question 4**

**Stratégie.** On construit une base adaptée à la chaîne $Im(u) \subset Ker(u) \subset E$ : les $e_{i}$ du supplémentaire de $Ker(u)$, leurs images $u(e_{i})$ qui forment une base de $Im(u)$, et une base d'un supplémentaire
de $Im(u)$ dans $Ker(u)$. La matrice se lit alors colonne par colonne.

$I$ **R** $m$ **é** $($ **d** $u$ **a**$)$, **ct** d **i** e **on** di**.** meDn'saiopnrè $r$ s :lac'qesutesdtoionnc u3n, elabafasme dilele $Im(u\left(ue)_{1}$.$),...,u(e_{r}))$ est libre; elle est contenue dans

D'après la question 2, $Im(u) \subset Ker(u)$. Soit $T$ un supplémentaire de $Im(u)$ dans $Ker(u)$ : $Ker(u) =$
$Im(u) \oplus T$, avec $dimT = (n - r) - r = n - 2r \geqslant 0$ (question 2). Soit $(f_{1},...,f_{n-2r})$ une base de $T$
(famille vide si $n = 2r$). On a alors

$E = Ker(u) \oplus S = Im(u)\oplus T \oplus S ,$
$\{ \}\{ \} d_{im}\{\}_{n}\{_{-}\}_{2r} \{_{di}\}_{m}\{\}_{r}$
$dimr$

donc la famille $\mathcal{B} = \bigl(e_{1},...,e_{r}, u(e_{1}),...,u(e_{r}), f_{1},...,f_{n-2r}\bigr)$

est une base de $E$ (concaténation de bases de trois sous-espaces en somme directe, de cardinal total
$r + r + (n - 2r) = n$).
Calculons les images des vecteurs de $\mathcal{B}$ :
— pour $1 \leqslant i \leqslant r$ : $u(e_{i})$ est le $(r + i)$-ième vecteur de $\mathcal{B}$ ;

— pour $1 \leqslant i \leqslant r$ : $u(u(e_{i})) = u^{2}(e_{i}) = 0$;

— pour $1 \leqslant j \leqslant n - 2r$ : $f_{j} \in T \subset Ker(u)$ donc $u(f_{j}) = 0$.

En écrivant les coordonnées de ces images en colonnes, on obtient exactement

$Mat_{\mathcal{B}}(u) = \left(\left((0I0_{r}^{r}) (000_{r}^{r}) 0\left(00\right) \right)\right).$

$n-2r$
$\square$

$S = Vect(e_{1},...,e_{r})$

$u$ bijectif
$E$
$Im(u)$, base $(u(e_{i}))$
$dimn$
$Ker(u)$, $dim = n - r$
$0$
$T$

**Figure 1** – La chaîne $Im(u) \subset Ker(u) \subset E$. L'endomorphisme $u$ envoie bijectivement $S$ sur $Im(u)$
et annule $Ker(u) = Im(u) \oplus T$ : c'est toute la structure d'un endomorphisme de carré nul.

$r r n - 2r$

$r 0_{r} 0_{r} (0)$

$r I_{r} 0_{r} (0)$

$n - 2r (0) (0) 0n-2r$

**Figure 2** – Forme normale d'un endomorphisme de carré nul : le seul bloc non nul est le bloc $I_{r}$,
situé sous la diagonale. Le rang $r$ est le seul invariant.

**Commentaire du correcteur.** C'est la question technique de la partie. Trois points de vigilance.
Premier : justifier que $\mathcal{B}$ est bien une base — il ne suffit pas de dire « on complète », il faut exhiber
la somme directe $S \oplus Im(u)\oplus T = E$ et compter les dimensions. Deuxième : l'ordre des vecteurs. La
matrice imposée a le bloc $I_{r}$ sous la diagonale, ce qui impose de placer les $e_{i}$ avant les $u(e_{i})$; inverser
l'ordre donne la transposée, et donc une réponse fausse au sens strict de l'énoncé. Troisième : le cas
dégénéré $n = 2r$, où $T = \{0\}$ et la troisième ligne/colonne de blocs est vide. Il faut le mentionner
— une famille vide est libre et engendre $\{0\}$ — plutôt que de raisonner comme si $n - 2r \geqslant 1$.

**Question 5**

**Stratégie.** L'existence est acquise par la question 4, avec $m = r$ : il suffit de vérifier $m > 0$. Pour
l'unicité, on remarque que l'entier $m$ se lit sur la matrice comme son rang, et que le rang est un
invariant de similitude.

**Rédaction.** Pour $m \in \left[1,\lfloor n/2\rfloor\right]$, notons

$M_{m} = \left(\left((0I0_{m}^{m}) (000_{m}^{m}) 0 \left(00\right) \right)\right) \in \mathcal{M}_{n}(\mathbb{C}).$

$n-2m$

Existence. La question 4 fournit une base dans laquelle $u$ est représenté par $M_{r}$, et $r = rg(u) > 0$
puisque $u /= 0$. L'entier $m = r$ convient.
Unicité. Supposons que $u$ soit représenté par $M_{m}$ dans une certaine base $\mathcal{B}^{\prime}$. Les colonnes de
$M_{m}$ sont : les $m$ premières, qui forment la famille échelonnée $(\epsilon_{m+1},...,\epsilon_{2m})$ de la base canonique
de $\mathbb{C}^{n}$, donc libres; les $n - m$ suivantes, nulles. Donc $rg(M_{m}) = m$. Or le rang d'un endomorphisme
est celui de sa matrice dans n'importe quelle base (deux matrices semblables ont même rang), donc
$m = rg(u) = r$. L'entier $m$ est donc unique, égal à $r$ :

$m = r = rg(u).$

$\square$

**Remarque.** On a au passage démontré que deux endomorphismes de carré nul d'un même espace
sont semblables si et seulement s'ils ont même rang : la forme $M_{m}$ est une forme normale complète
pour $\mathcal{C}(E)$. (L'étude générale des classes de similitude est hors programme en PC; ici elle est obtenue
« à la main » sur ce cas particulier, ce qui est parfaitement légitime.)

**Commentaire du correcteur.** Le piège est net : l'énoncé demande « il existe un unique entier $m$
» et beaucoup de copies ne traiteront que l'existence, en renvoyant à Q4. La démonstration d'unicité

tient en deux lignes (le rang de $M_{m}$ vaut $m$, le rang est invariant par changement de base) mais ces
deux lignes-là sont l'essentiel de la question. Vigilance de rédaction : ne pas confondre « $M_{m}$ est de
rang $m$ » avec « $M_{m}$ a $m$ coefficients non nuls » — c'est vrai ici mais ce n'est pas un argument; il
faut invoquer la liberté des colonnes.
## Partie B — Somme d'un nombre arbitraire d'endomorphismes de
## carré nul

Cadre : $E$ de dimension finie $n \geqslant 2$, $H(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}$, $F_{i,j} = E_{i,i}-E_{j,j}+E_{i,j}-E_{j,i}$
pour $i /= j$.

**Question 6**

**Stratégie.** Tout repose sur la règle de multiplication des matrices élémentaires, $E_{i,j}E_{k,l} = \delta_{j,k}E_{i,l}$.
Pour $F_{i,j}$, on remarque que cette matrice est nulle en dehors des lignes et colonnes $i$ et $j$ : le calcul
se ramène à un carré $2 \times 2$.

**Rédaction.** Les $E_{i,j}$ de carré nul. On rappelle $E_{i,j}E_{k,l} = \delta_{j,k}E_{i,l}$, donc

$(E_{i,j})_{2} = \delta_{j,i} E_{i,j} = \Bigl\{E_{i,i} /= 0$ si $i = j,$

$0$ si $i /= j.$

Ainsi
$(E_{i,j})^{2} = 0 \Leftarrow\Rightarrow i /= j.$

Calcul de $(F_{i,j})^{2}$. Soient $i /= j$. On développe en utilisant la règle ci-dessus, en notant que les
seuls produits non nuls sont ceux dont l'indice de colonne du facteur gauche coïncide avec l'indice
de ligne du facteur droit. En posant $F = E_{i,i} - E_{j,j} + E_{i,j} - E_{j,i}$ :

$F^{2} = E_{i,i}E_{i,i} - E_{i,i}E_{j,j} + E_{i,i}E_{i,j} - E_{i,i}E_{j,i}$

$- E_{j,j}E_{i,i} + E_{j,j}E_{j,j} - E_{j,j}E_{i,j} + E_{j,j}E_{j,i}$
$+ E_{i,j}E_{i,i} - E_{i,j}E_{j,j} + E_{i,j}E_{i,j} - E_{i,j}E_{j,i}$
$- E_{j,i}E_{i,i} + E_{j,i}E_{j,j} - E_{j,i}E_{i,j} + E_{j,i}E_{j,i}.$

Comme $i /= j$, on a $E_{i,i}E_{j,j} = E_{j,j}E_{i,i} = E_{i,i}E_{j,i} = E_{j,j}E_{i,j} = E_{i,j}E_{i,i} = E_{i,j}E_{i,j} = E_{j,i}E_{j,j} =$
$E_{j,i}E_{j,i} = 0$, et il reste

$F^{2} = E_{i,i} + E_{j,j} + E_{i,j} - E_{i,j} - E_{j,i} + E_{j,i} - E_{i,i} - E_{j,j} = 0.$

(Détail des huit termes survivants, signe compris : $+E_{i,i}E_{i,i} = +E_{i,i}$, $+E_{j,j}E_{j,j} = +E_{j,j}$, $+E_{i,i}E_{i,j} =$
$+E_{i,j}$, $+E_{j,j}E_{j,i} = +E_{j,i}$, $-E_{i,j}E_{j,j} = -E_{i,j}$, $-E_{i,j}E_{j,i} = -E_{i,i}$, $-E_{j,i}E_{i,i} = -E_{j,i}$, $-E_{j,i}E_{i,j} =$
$-E_{j,j}$ ; les huit se compensent deux à deux.)

$\forall i /= j, (F_{i,j})^{2} = 0_{n}.$

$\square$

**Remarque.** Lecture géométrique, plus rapide et plus sûre : $F_{i,j}$ est nulle hors des lignes et colonnes
$i$ et $j$, donc l'endomorphisme asso $\bigl($ cié $1$ stab $1$ ili $\bigr)$ se le plan $P\bigl(=0 V0ec\bigr)t(\epsilon_{i},\epsilon_{j})$, annule un supplémentaire de

$P$, et sa matrice dans $(\epsilon_{i},\epsilon_{j})$ est , de carré . D'où $(F_{i,j})^{2} = 0$.
$-1 -1 0 0$

$i j$

$i +1 +1$

$j -1 -1$

**Figure 3** – Support de $F_{i,j}$ (ici $n = 6$, $i = 2$, $j = 5$) : quatre coefficients seulement, aux quatre
coins du « rectangle » découpé par les lignes et colonnes $i$ et $j$. La diagonale est en pointillé : $F_{i,j}$ y
porte $+1$ en $(i,i)$ et $-1$ en $(j,j)$, d'où une trace nulle.

**Commentaire du correcteur.** Question de calcul, sans difficulté conceptuelle, mais où l'on perd
du temps si l'on développe les seize produits sans méthode. Le piège est le contre-sens sur la première
demande : « parmi les matrices de la forme $E_{i,j}$, lesquelles sont de carré nul » attend la réponse «
exactement celles avec $i /= j$ », donc les **deux** sens, y compris le fait que les $E_{i,i}$ ne conviennent pas.
Point de vigilance : les $E_{i,i}$ sont des projecteurs de rang 1, jamais de carré nul. Je recommande la
lecture $2 \times 2$ donnée en remarque : elle est plus courte, et elle prépare la partie E, où l'on cherchera
systématiquement des décompositions « par blocs $2 \times 2$ ».

**Question 7**

**Stratégie.** On part de la décomposition canonique $A = \sum_{i/=j} a_{i,j}E_{i,j} +\sum_{i} a_{i,i}E_{i,i}$ : seule la partie
diagonale pose problème. La combinaison $\sum_{i<n} a_{i,i}F_{i,n}$ reconstitue exactement cette partie diagonale, à des termes hors-diagonale près — et c'est précisément là que sert l'hypothèse $tr(A) = 0$, sous
la forme $\sum_{i<n} a_{i,i} = -a_{n,n}$.

**Rédaction.** Soit $A = (a_{i,j}) \in H_{n}$, c'est-à-dire $\sum_{i=1}^{n} a_{i,i} = 0$. Posons

$G = \sum_{i=1}^{n-1}a_{i,i} F_{i,n} = \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,i} - E_{n,n} + E_{i,n} - E_{n,i}\bigr).$

En regroupant les termes diagonaux :

$G = \sum_{i=1}^{n-1}a_{i,i}E_{i,i} - \Bigl(\sum_{i=1}^{n-1}a_{i,i}\Bigr)E_{n,n} + \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr).$

Or $tr(A) = 0$ donne $\sum_{i=1}^{n-1} a_{i,i} = -a_{n,n}$, donc

$G = \sum_{i=1}^{n-1}a_{i,i}E_{i,i} + a_{n,n}E_{n,n} + \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr) = \sum_{i=1}^{n}a_{i,i}E_{i,i} +\sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr),$

$\{ =\}\{_{D} \}$

où $D$ désigne la partie diagonale de $A$. Notons que dans la dernière somme, tous les $E_{i,n}$ et $E_{n,i}$ ont
$i \leqslant n - 1 /= n$ : ce sont des matrices élémentaires **hors diagonale**. On en tire

$D = G - \sum_{i=1}^{n-1}a_{i,i}\bigl(E_{i,n} - E_{n,i}\bigr),$

puis, en revenant à $A = \sum_{i/=j} a_{i,j}E_{i,j} + D$ :

$A = \sum_{i=1}^{n-1}a_{i,i} F_{i,n} + \sum_{i/=j}a_{i,j} E_{i,j} - \sum_{i=1}^{n-1}a_{i,i} E_{i,n} + \sum_{i=1}^{n-1}a_{i,i} E_{n,i}.$

L $F$ e maevmecbr $i$ e $\in$ d $\left[$ e $1,$ d $n$ ro$-$ ite $1\right]$ e.st bien une combinaison linéaire de matrices $E_{i,j}$ avec $i /= j$ et de matrice $\square$ s
$i,n$
**Remarque.** La famille utilisée compte $n(n - 1)$ matrices $E_{i,j}$ ( $i /= j$) et $n - 1$ matrices $F_{i,n}$, soit
$n^{2} - 1$ éléments; elle est contenue dans $H_{n}$ ( $tr(E_{i,j}) = 0$ pour $i /= j$ et $tr(F_{i,n}) = 1 - 1 = 0$) et
engendre $H_{n}$, qui est de dimension $n^{2} -1$ (noyau de la forme linéaire non nulle $tr$ sur $\mathcal{M}_{n}(\mathbb{C})$). C'est
donc une base de $H_{n}$.

**Commentaire du correcteur.** Le cœur de la partie B, et à mon sens la question où se joue la
différence entre une copie qui « voit » et une copie qui tâtonne. L'erreur probable : ne pas repérer
que l'hypothèse $tr(A) = 0$ ne sert qu'une seule fois, pour remplacer $\sum_{i<n} a_{i,i}$ par $-a_{n,n}$, et essayer
de forcer la décomposition sans elle — c'est impossible, puisque toutes les matrices proposées sont
de trace nulle. Point de vigilance : il faut vérifier que les termes parasites $E_{i,n}$ et $E_{n,i}$ produits par
les $F_{i,n}$ sont bien hors diagonale (c'est le cas car $i \leqslant n - 1$), sinon on tourne en rond. Une rédaction
par argument de dimension seule (« la famille a $n^{2} - 1$ éléments libres donc c'est une base ») ne
répond pas à la question posée telle qu'elle est formulée, sauf à démontrer la liberté — ce qui est
plus long que le calcul direct.

**Question 8**

**Stratégie.** Double inclusion. L'inclusion $\Sigma_{\infty} \subset H$ est la linéarité de la trace jointe à la question
1. L'inclusion réciproque est la question 7 lue matriciellement : les générateurs fournis sont tous
de carré nul (question 6), et la propriété « être de carré nul » est stable par multiplication par un
scalaire.

**R** $\mathcal{M}$ **éd** $($ **a** $\mathbb{C}$ **c**$)$ **ti** a **o** s **n** so**.** ciéF. ixons une base $\mathcal{B}$ de $E$ et notons $u \mapsto Mat_{\mathcal{B}}(u)$ l'isomorphisme d'algèbres $\mathcal{L}(E) \rightarrow$
$n$
Inclusion $\Sigma_{\infty}\mathcal{C}(E) \subset H(E)$. Soit $u \in \Sigma_{\infty}\mathcal{C}(E)$ : il existe $p \geqslant 1$ et $u_{1},...,u_{p} \in \mathcal{C}(E)$ tels que
$u = u_{1} + \cdot\cdot\cdot + u_{p}$. Pour chaque $k$, soit $u_{k} = 0$ et alors $tr(u_{k}) = 0$, soit $u_{k} /= 0$ et la question 1
(applicable car $u_{k}^{2} = 0$ et $u_{k} /= 0$) donne $tr(u_{k}) = 0$. Par linéarité de la trace, $tr(u) = \sum_{k} tr(u_{k}) = 0$,
donc $u \in H(E)$.
Inclusion $H(E) \subset \Sigma_{\infty}\mathcal{C}(E)$. Soit $u \in H(E)$ et $A = Mat_{\mathcal{B}}(u)$. Alors $tr(A) = tr(u) = 0$, donc
$A \in H_{n}$. D'après la question 7, il existe des scalaires $(\alpha_{i,j})_{i/=j}$ et $(\beta_{i})_{1\leqslant i\leqslant n-1}$ tels que

$A = \sum_{i/=j}\alpha_{i,j}E_{i,j} + \sum_{i=1}^{n-1}\beta_{i}F_{i,n}.$

D $M$'aapvreècs $M$ l $a_{2}$ qu $=$ es $0$ t,ioonn6a, $\left(\lambda EM_{i,j}\right)_{2}^{2} ==\lambda0_{2}M$ p $o_{2}$ ur $=i0/=$. D $j$ oentc $(AF_{i,}e_{n}$ s$)t^{2}$ s $=$ om $0$ m;eetdepo $p$ u $=$ r t $n$ o $($ u $n$ t$-\lambda 1\in) +\mathbb{C} ($ e $n$ t $-$ to $1$ u$)$ te $=$ m $na_{2}$ tr$-$ ic $1$ e

matrices de carré nul (certaines éventuellement nulles, ce qui est sans importance puisque $0^{2} = 0$).
En repassant aux endomorphismes, il existe $u_{1},...,u_{p} \in \mathcal{C}(E)$ avec $u = u_{1} + \cdot\cdot\cdot + u_{p}$, c'est-à-dire
$u \in \Sigma_{p}\mathcal{C}(E) \subset \Sigma_{\infty}\mathcal{C}(E)$.

Par double inclusion,

$\Sigma_{\infty}\mathcal{C}(E) = H(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}.$

$\square$

**Remarque.** Comme $0 \in \mathcal{C}(E)$, la suite d'ensembles $(\Sigma_{p}\mathcal{C}(E))_{p\geqslant1}$ est croissante pour l'inclusion :
$\Sigma_{p} \subset \Sigma_{p+1}$ en complétant par des termes nuls. La démonstration ci-dessus donne donc au passage la
majoration grossière $H(E) = \Sigma_{n}2_{-1}\mathcal{C}(E)$ : c'est exactement ce que la partie E raffinera en $H(E) =$
$\Sigma_{4}\mathcal{C}(E)$.

**Commentaire du correcteur.** Question de synthèse, courte si les deux précédentes sont faites.
Deux points de vigilance. Un : le sens facile utilise la question 1, qui suppose $u_{k} /= 0$ — il faut
isoler le cas $u_{k} = 0$, en une incise. Deux : il faut dire explicitement que la propriété « de carré nul
» se transporte de $\mathcal{M}_{n}(\mathbb{C})$ vers $\mathcal{L}(E)$ (l'application $u \mapsto Mat_{\mathcal{B}}(u)$ est un isomorphisme d'algèbres,
donc respecte les carrés) et qu'elle est stable par homothétie. L'erreur que je redoute : conclure « $A$
est combinaison linéaire de matrices de carré nul donc $A$ est de carré nul », qui est un contre-sens
majeur — l'ensemble $\mathcal{C}(E)$ n'est pas un sous-espace vectoriel, et c'est tout l'intérêt du problème.
## Partie C — Somme de trois endomorphismes de carré nul

Cadre : $E$ de dimension finie $n \geqslant 5$; $u \in \mathcal{L}(E)$ de trace nulle, $1 \in Sp(u)$, $d = dimKer(u-id_{E}) >$
$\frac{3n}{4}$ ; $w = u - id_{E}$ ; théorème de Wang et Wu admis.

**Question 9**

**Stratégie.** On construit l'exemple le plus simple possible : un endomorphisme diagonal, avec $1$
répété autant de fois que possible et une seule autre valeur propre, choisie pour annuler la trace.
Il reste à vérifier les trois contraintes, dont l'inégalité $d > 3n/4$, qui est exactement là où $n \geqslant 5$
intervient.

**Rédaction.** Fixons une base $\mathcal{B} = (\epsilon_{1},...,\epsilon_{n})$ de $E$ et soit $u \in \mathcal{L}(E)$ défini par

$Mat_{\mathcal{B}}(u) = D = diag\bigl(\{1,1,\}.\{..,1\}, -(n - 1)\bigr).$

$n-1$ fois

Vérifions les trois contraintes. $\bigl( \bigr)$
Trace nulle. $tr(u) = (n - 1) \times 1 + - (n - 1) = 0$.
$1$ est valeur propre et $d = n-1$. La matrice $D$ est diagonale, donc $u(\epsilon_{i}) = \epsilon_{i}$ pour $1 \leqslant i \leqslant n-1$ : le
sous-espace propre $Ker(u-id_{E})$ contient $Vect(\epsilon_{1},...,\epsilon_{n-1})$, de dimension $n-1$. Il ne peut être plus
geestrta $d$ ndd $=$ e :d $n$ cimo$-$ me $1$ nm.seio $n$ n $\geqslant$ ex $5$ a,ctoenmae$-$ nt $(nn--11) \leqslant$ (le$-$ r $4$ an$/=$ g $1$ d,ed $D$ on$-$ c $\epsilon I_{n}^{n} \in=/ Kdiearg(u(0-,.id..^{E},)0$,$,$ e$-$ t $nK)er$ v $($ a $u$ u$-$ t $i1d)^{E}$. $)$ A $=$ ins $K$ i $e1r(\in DS-p(Iu^{n}\right)$

L'inégalité $d > 3n/4$. On a

$d > \frac{3n}{4} \Leftarrow\Rightarrow n - 1 > \frac{3n}{4} \Leftarrow\Rightarrow 4n - 4 > 3n \Leftarrow\Rightarrow n > 4,$

ce qui est vrai puisque $n \geqslant 5$.
Un tel endomorphisme existe donc bien. $\square$

**Commentaire du correcteur.** Question « cadeau », mais qui n'est un cadeau que si l'on répond
aux trois contraintes et qu'on les vérifie toutes. Deux pièges. Le premier : donner $d = n - 1$ sans
justifier que le sous-espace propre n'est pas plus grand, c'est-à-dire sans vérifier $-(n - 1) /= 1$ —
c'est exactement le genre de vérification qui distingue une copie sérieuse. Le second : oublier de dire

où sert $n \geqslant 5$. L'inégalité $d > 3n/4$ est fausse pour $n = 4$ avec cette construction ( $d = 3 = 3n/4$,
l'inégalité est stricte), ce qui montre que l'hypothèse $n \geqslant 5$ n'est pas décorative. On peut évidemment
proposer d'autres exemples (par exemple $diag(1,...,1,\lambda,\mu)$ avec $\lambda + \mu = -(n - 2)$ et $\lambda,\mu /= 1$),
mais le plus simple est le meilleur.

**Question 10**

**Stratégie.** On développe $(w - v)^{2}$ en utilisant $v^{2} = 0$, puis — c'est le point technique — on
raeignrsoiulapemlaesjotreartmioens $r$ r $g$ e $\bigl($ st $($ a $w$ n$-$ ts $v$ d$)e_{2}\bigr)$ fa $\leqslant$ ço $2$ n $rg$ q $($ u $w$ e$)w$, etap $rg$ p $($ a $w$ ra$)$ is $=$ se $n$ e$-$ n $d$ fa $<$ cte $n$ u$/$ r $4$ dcaonnsclcuhta.cun d'eux. On obtient

**Rédaction.** Comme $Ker(w) = Ker(u - id_{E})$ est de dimension $d$, le théorème du rang donne

$rg(w) = n - d < n - \frac{3n}{4} = \frac{n}{4}.$

Développons, en utilisant $v^{2} = 0$ :

$(w - v)^{2} = w^{2} - w \circ v - v \circ w + v^{2} = w^{2} - w \circ v - v \circ w = w \circ (w - v) - v \circ w.$

Majoro $\bigl($ ns chaque te $\bigr)$ rme. $\bigl( \bigr)$
— $Im w \circ (w - v) \subset Im(w)$, donc $rg w \circ (w - v) \leqslant rg(w)$;

— $Irmg((wv)\circ$, d $w$ o$)$ nc $=rgv(\bigl(vI\circ mw(w) )\leqslant\bigr) r$ e $g$ s $($ t $w$ l$)$'i.mage par l'application linéaire $v$ d'un sous-espace de dimension

La sous-additivité du rang ( $rg(f + g) \leqslant rg(f) + rg(g)$, conséquence de $Im(f + g) \subset Im(f) + Im(g)$)
donne alors
$rg \bigl((w - v)^{2}\bigr) \leqslant rg \bigl(w \circ (w - v)\bigr) + rg(v \circ w) \leqslant 2rg(w) < 2 \times \frac{n}{4},$

c'est-à-dire
$rg \bigl((w - v)^{2}\bigr) < \frac{n}{2}.$

$\square$

**Commentaire du correcteur.** C'est le premier vrai verrou du sujet. Le piège est parfaitement
identifiable : si l'on majore naïvement

$rg(w^{2} - wv - vw) \leqslant rg(w^{2}) + rg(wv) + rg(vw) \leqslant 3rg(w) < \frac{3n}{4},$

on obtient une majoration vraie mais inutilisable : la suite du raisonnement (questions 11 et 12)
exige le seuil $n/2$. Il faut donc absolument regrouper deux des trois termes, par exemple $w^{2} - wv =$
$w \circ (w - v)$. Point de vigilance : l'hypothèse $v^{2} = 0$ sert exactement une fois, pour supprimer le
quatrième terme du développement; et $w$ et $v$ ne commutent pas, donc $(w - v)^{2} /= w^{2} - 2wv + v^{2}$.
Erreur que je juge la plus probable sur cette question : écrire l'identité remarquable comme si l'anneau
$\mathcal{L}(E)$ était commutatif. Enfin, la majoration $rg(v \circ w) \leqslant rg(w)$ mérite sa ligne de justification : on
ne majore pas un rang de composée « par évidence ».

**Question 11**

**Stratégie.** On restreint $w-v$ au noyau $K$ de $(w-v)^{2}$, qui est stable : l'endomorphisme induit $g$ y
le'setnddeomcaorrrpéhniusml,edoinndcudiet ppoalryn $u$ ô$-$ me $v$ casurarc $K$ tériessttiq $g$ ue $+Xid^{dim},^{K}$ de(qpuoelsytnioônm1e).cCaroamctméreis $u$ ti$-$ qu $v$ e $=(X(w--v1\right)_{d}+_{im}id_{E K}$,;

$K$
et le polynôme caractéristique d'un endomorphisme induit sur un sous-espace stable divise celui de
l'endomorphisme, ce qui donne la multiplicité annoncée.

$n$ **R**$-$ **éd** $\rho$ **a**, **c** e **t** t **io** $\rho$ **n** $<$**.** $n$ P$/$ o $2$ so(qnuse $\rho$ st $=$ ion $rg$ 1 $\bigl($ 0 $($) $w$ d$-$ on $v$ n$)^{2}$ e $\bigr)d$ e $i$ t $mKK=>Kne/r2\bigl((>w0-$. $v)^{2}\bigr)$. Le théorème du rang donne $dimK =$

$(w -Kv)$ e $($ s $0$ t$)$ s $=$ tab $0$ l,edpoanrc $w(w--vv$.$)$ S $(x$ o$)$ it $\in xK\in$. $K$. Alors $(w - v)^{2}\bigl((w - v)(x)\bigr) = (w - v)\bigl((w - v)^{2}(x)\bigr) =$

L'endomorphisme induit est de carré nul. Notons $g \in \mathcal{L}(K)$ l'endomorphisme induit par $w - v$
sur $K$. Pour $x \in K$, on a $g^{2}(x) = (w - v)^{2}(x) = 0$ par définition de $K$ ; donc $g^{2} = 0$.
Polynôme caractéristique de $g$. $K$ est un $\mathbb{C}$-espace vectoriel de dimension $dimK \geqslant 1$ et $g^{2} = 0$ :
d'après la question 1 (appliquée à $g$ si $g /= 0$, et trivialement si $g = 0$), $Sp(g) = \{0\}$; comme $\chi_{g}$ est
unitaire, de degré $dimK$ et scindé sur $\mathbb{C}$, on obtient $\chi_{g} = X^{dimK}$.

Passage à $u - v$. On a $u - v = (u - id_{E}) + id_{E} - v = (w - v) + id_{E}$. Le sous-espace $K$ est stable
par $w - v$ et par $id_{E}$, donc par $u - v$, et l'endomorphisme induit par $u - v$ sur $K$ est $g + id_{K}$. Son
polynôme caractéristique vaut

$\chi_{g+id_{K}}(X) = det\bigl(X id_{K} - g - id_{K}\bigr) = det\bigl((X - 1)id_{K} - g\bigr) = \chi_{g}(X - 1) = (X - 1)^{dimK}.$

Enfin, en c $\bigl($ o $G$ mplé $\ast$ ta $\bigr)$ nt une base de $K$ en une base $\mathcal{B}^{\prime}$ de $E$, la matrice de $u-v$ dans $\mathcal{B}^{\prime}$ est triangulaire

par blocs $\prime$ où $G$ est la matrice de $g+id_{K}$ ; en calculant le déterminant de $XI_{n}-Mat(u-v)$
$0 G$
par blocs, on obtient
$\chi_{u-v} = \chi_{g+id_{K}} \times \chi_{G}\prime = (X - 1)^{dimK} \chi_{G}\prime.$

Donc $(X -1)^{dimK}$ divise $\chi_{u-v}$ : $1$ est racine de $\chi_{u-v}$ de multiplicité au moins $dimK$, autrement dit

$1 \in Sp(u - v)$ de multiplicité $\geqslant n - rg \bigl((w - v)^{2}\bigr).$

$\square$

**Commentaire du correcteur.** Question exigeante de rédaction plus que d'idée : l'énoncé souffle
la stabilité de $K$, tout le travail consiste à en tirer une information sur la multiplicité. Trois points
de vigilance. Un : ne pas confondre multiplicité algébrique (celle du polynôme caractéristique, qui
est celle demandée ici, et la seule qui rende la question vraie) et dimension du sous-espace propre.
Deux : il faut justifier $dimK \geqslant 1$, sans quoi « $1$ est valeur propre » n'a pas de sens; c'est la question
10 qui le donne. Trois : le fait que le polynôme caractéristique d'un endomorphisme induit divise le
polynôme caractéristique est au programme de MP, mais je préfère ici le redémontrer en deux lignes
par la matrice triangulaire par blocs — c'est immédiat et cela met la copie à l'abri. Erreur que je
juge probable : affirmer que $g + id_{K}$ a $1$ pour seule valeur propre sur $E$ tout entier, ce qui est faux;
l'information ne porte que sur $K$, et c'est la divisibilité qui la fait remonter à $E$.

**Question 12**

**Stratégie.** L'hypothèse dit que $-(u - v)$ et $u - v$ sont semblables, donc ont le même polynôme
caractéristique. Or le polynôme caractéristique de $-a$ se déduit de celui de $a$ par $X \mapsto -X$ : le
spectre de $a$, avec ses multiplicités, est donc symétrique par rapport à $0$. On applique cela à la valeur
propre $1$, dont la multiplicité est minorée par la question 11, elle-même par la question 10.

**Rédaction.** Posons $a = u - v$ et supposons qu'il existe $\varphi \in GL(E)$ tel que $-a = \varphi \circ a \circ \varphi^{-1}$.

Étape 1 : minoration de la multiplicité de $1$. D'après les questions 10 et 11, en notant $\mu$ la
multiplicité de $1$ comme racine de $\chi_{a}$ :

$\mu \geqslant n - rg \bigl((w - v)^{2}\bigr) > n - \frac{n}{2} = \frac{n}{2}.$

Étape 2 : le spectre de $a$ est symétrique. Deux endomorphismes semblables ont le même polynôme
caractéristique, donc $\chi_{-a} = \chi_{a}$. Par ailleurs, si $A$ désigne la matrice de $a$ dans une base quelconque,
celle de $-a$ est $-A$ et

$\chi_{-a}(X) = det(XI_{n} + A) = det\bigl( - (-XI_{n} - A)\bigr) = (-1)^{n} det\bigl((-X)I_{n} - A\bigr) = (-1)^{n}\chi_{a}(-X).$

On obtient donc l'identité polynomiale

$\chi_{a}(X) = (-1)^{n} \chi_{a}(-X).$

Étape 3 : transfert de la multiplicité. Écrivons $\chi_{a} = (X - 1)^{\mu}R$ avec $R \in \mathbb{C}[X]$ et $R(1) /= 0$
(définition de la multiplicité). Alors

$\chi_{a}(X) = (-1)^{n}\chi_{a}(-X) = (-1)^{n}(-X - 1)^{\mu}R(-X) = (-1)^{n+\mu}(X + 1)^{\mu} R(-X),$

et le polynôme $X \mapsto R(-X)$ ne s'annule pas en $-1$ puisque $R(1) /= 0$. Donc $-1$ est racine de $\chi_{a}$ de
multiplicité exactement $\mu$.
En conclusion, $1$ et $-1$ sont tous deux valeurs propres de $u - v$, de même multiplicité $\mu$, et

$\mu > \frac{n}{2}.$

$\square$

**Commentaire du correcteur.** Deuxième verrou de la partie C. Le piège est subtil : il est facile de
voir que « le spectre de $a$ est symétrique » (si $\lambda$ est valeur propre de $a$, alors $-\lambda$ est valeur propre de
$-a$, donc de $a$), mais l'énoncé demande l'égalité des multiplicités, ce que l'argument ensembliste ne
donne pas. Il faut passer par le polynôme caractéristique et l'identité $\chi_{a}(X) = (-1)^{n}\chi_{a}(-X)$. Point
de vigilance sur le signe : oublier le facteur $(-1)^{n}$ n'a ici aucune conséquence sur les multiplicités
(une constante non nulle ne change pas les racines), mais écrire $\chi_{-a}(X) = \chi_{a}(-X)$ est faux et se
voit. Autre vigilance : la question dit « strictement supérieure à $n/2$ »; c'est la stricte inégalité de
la question 10 qui la produit, ne pas la relâcher.

**Question 13**

**Stratégie.** Par l'absurde. Si $u$ était somme de trois éléments de $\mathcal{C}(E)$, alors $u$ moins l'un d'eux
serait somme de deux éléments de $\mathcal{C}(E)$, donc appartiendrait à $\Sigma_{2}\mathcal{C}(E)$ : le théorème de Wang et Wu
fournit exactement l'hypothèse de la question 12, dont la conclusion contredit le fait que la somme
des multiplicités des racines d'un polynôme de degré $n$ vaut $n$.

**Rédaction.** Raisonnons par l'absurde et supposons $u \in \Sigma_{3}\mathcal{C}(E)$ : il existe $v_{1},v_{2},v_{3} \in \mathcal{C}(E)$ tels
que $u = v_{1} + v_{2} + v_{3}$. Posons $v = v_{3} \in \mathcal{C}(E)$; alors

$u - v = v_{1} + v_{2} \in \Sigma_{2}\mathcal{C}(E).$

Le théorème de Wang et Wu (admis dans cette partie), appliqué à l'endomorphisme $u-v \in \Sigma_{2}\mathcal{C}(E)$,
fournit $\varphi \in GL(E)$ tel que
$-(u - v) = \varphi \circ (u - v) \circ \varphi^{-1}.$

Comme $v \in \mathcal{C}(E)$, les questions 10, 11 et 12 s'appliquent : $1$ et $-1$ sont valeurs propres de $u - v$, de
multiplicités respectives $\mu_{1}$ et $\mu_{-1}$ toutes deux strictement supérieures à $n/2$.
Or $\chi_{u-v}$ est un polynôme unitaire de degré $n$, scindé sur $\mathbb{C}$ : la somme des multiplicités de ses
racines vaut exactement $n$. Comme $1 /= -1$, on a
$n \geqslant \mu_{1} + \mu_{-1} > \frac{n}{2} + \frac{n}{2} = n,$

c'est-à-dire $n > n$ : contradiction.
Par conséquent
$\frac{u \in/ \Sigma_{3}\mathcal{C}(E).}{2, la question}$

Comme par ailleurs $tr(u) = 0$ et $n \geqslant 5 \geqslant$ 8 donne $u \in \Sigma_{\infty}\mathcal{C}(E)$ : l'endomorphisme
$u$ de la question 9 est bien somme d'endomorphismes de carré nul sans être somme de trois d'entre
eux. $\square$

$\mu > n/2$
$\frac{-1}{\mu > n/2} \mu_{1} + \mu_{-1} > n$

$1$ impossible

somme des multiplicités des racines de $\chi$
$\frac{u-v}{0 n}$

$n/2$

**Figure 4** – Le mécanisme de la contradiction (Q13) : deux valeurs propres distinctes occupent
chacune plus de la moitié du degré $n$ du polynôme caractéristique.

**Commentaire du correcteur.** Question de conclusion, courte, mais qui exige de voir la bonne
décomposition : c'est $u - v_{3}$, et non $u$, qui appartient à $\Sigma_{2}\mathcal{C}(E)$. Le piège que je redoute le plus :
appliquer le théorème de Wang et Wu à $u$ lui-même, ce qui n'a aucun sens ici. Point de vigilance : le
théorème admis est une équivalence, mais on n'en utilise qu'un sens (« il faut »), à savoir $\Sigma_{2}\mathcal{C}(E) \Rightarrow$
existence de $\varphi$; il est bon de le dire. Deuxième vigilance : la contradiction demande $1 /= -1$, c'està-dire que le corps n'est pas de caractéristique $2$ — inutile de le dire sur $\mathbb{C}$, mais il faut bien écrire
que les deux multiplicités s'ajoutent, ce qui suppose des racines distinctes. Enfin, il est très rentable
de terminer en rappelant, via la question 8, que $u$ est bien somme d'endomorphismes de carré nul :
c'est l'objectif annoncé de la partie, et l'oublier laisse la démonstration à moitié faite.
## Partie D — Intermède : matrices de Hessenberg

Cadre : $n \geqslant 2$. $A = (a_{i,j}) \in \mathcal{M}_{n}(\mathbb{C})$ est de Hessenberg si $a_{i,j} =\bigl(00$ dès q $C$ ue $\bigr)i > j + 1$; régulière si

de plus $a_{i+1,i} /= 0$ pour tout $i \in \left[1,n - 1\right]$. Pour $C \in \mathbb{C}^{n-1}$, $E_{C} = (^{n}0^{-})^{1} 0$ ; $J_{n} = (\delta_{i,j+1})_{1\leqslant i,j\leqslant n}$.

matrice de Hessenberg régulière

$/= 0$
$\frac{0 /= 0}{0 0 /= 0}$

$\frac{0 0 0 /= 0}{0 0 0 0 /= 0}$

**Figure 5** – Profil d'une matrice de Hessenberg régulière ( $n = 6$) : nulle strictement sous la sousdiagonale, et sous-diagonale entièrement non nulle. La diagonale est en pointillé; la partie au-dessus
(incluse) est quelconque.

**Question 14**

$(k,n)$
**Stratégie.** On suit l'indication : on découpe la sous-matrice $(x\widetilde{I_{n} -}A)$ par blocs. La structure

de Hessenberg fait apparaître un bloc nul en bas à gauche et un bloc triangulaire supérieur en bas
à droite, dont la diagonale est constituée des coefficients sous-diagonaux de $-A$. Le déterminant se
factorise, et le facteur restant est le polynôme caractéristique d'un bloc extrait de $A$ : d'où le degré
et le coefficient dominant.

**Rédaction.** Coquille de l'énoncé : « Présiser » est à lire « Préciser ».
Fixons $k \in \left[1,n\right]$ et posons $M_{(k}(x_{,n}\right) = xI_{n} - A$, dont les coefficients sont $m_{i,j}(x) = x\delta_{i,j} - a_{i,j}$.
Notons $N(x)$ la sous-matrice $\widetilde{M(x)}$ : ses lignes sont, dans l'ordre, les lignes $1,...,k-1,k+1,...,n$

de $M(x)$, et ses colonnes les colonnes $1,...,n - 1$.
de cDelélceosuipssaugeespdaer $\left[$ b $k$ lo $+$ cs. $1,$ D $n$ é $\right]$ c,oeutploenssco $N$ lo $($ n $x$ n$)$ eesn $\left[$ q $1,$ u $k$ at$-$ re $1$ b $\right]$ lodcesc,eelnlessédpear $\left[$ a $k$ n$,$ t $n$ l$-$ es $1$ li $\right]$ g:nes issues de $\left[1,k - 1\right]$

$N(x) = \bigl(M^{1}Z(x) T\ast\bigr), M_{1}(x) \in \mathcal{M}_{k-1}(\mathbb{C}), T \in \mathcal{M}_{n-k}(\mathbb{C}).$

Le bloc $Z$ est nul. Son coefficient générique est $m_{k+i,j}(x)$ avec $1 \leqslant i \leqslant n - k$ et $1 \leqslant j \leqslant k - 1$.
Alors $k + i \geqslant k + 1 \geqslant j + 2 > j + 1$, donc $m_{k+i,j}(x) = -a_{k+i,j} = 0$ par Hessenberg (et le terme
diagonal $x\delta_{k+i,j}$ est nul puisque $k + i /= j$).
Le bloc $T$ est triangulaire supérieur. Son coefficient générique est $m_{k+i,k-1+j}(x)$ pour $1 \leqslant i,j \leqslant$
$n - k$.
— Si $i > j$ : $k + i \geqslant k + j + 1 = (k - 1 + j) + 2 > (k - 1 + j) + 1$, donc le coefficient est nul
(Hessenberg).

— S $k$ i $+i i=-j1$:plaerccooeuffirtc $\left[$ ie $k$ n$,$ t $n$ v$-$ au $1$ t $\right] m\subset_{k}\left[_{+}1_{i},_{,}n_{k+}-_{i-}1_{1}\right]($) $x$.$) = -a_{k+i,k+i-1}$, non nul car $A$ est régulière (l'indice

Ddeon $x$ c. $T$ est triangulaire supérieure de diagonale $\bigl( - a_{k+1,k},-a_{k+2,k+1},...,-a_{n,n-1}\bigr)$, indépendante

c'estL-eà-bdliorce $MM_{1}\left(xx\right)$. $=$ C $x$'e $I$ st la$-$ s $A$ o $u_{[k}s_{-}-_{1}m_{]}$,aotrùic $Ae_{[k}d_{-}e_{1]}x$ d $Ié_{n}$ si$-$ gn $A$ e lefobrmloécesudpeésrileigunregsauetchceoldoentnaeislle $1,k.-..,1k$ d$-$ e $A1$.,
$1 k-1$
Conclusion. Le déterminant d'une matrice triangulaire par blocs est le produit des déterminants
des blocs diagonaux, donc

$detN(x) = det\bigl(xI_{k-1} - A^{[k-1]}\bigr) \times \prod_{i=k}^{n-1}\bigl( - a_{i+1,i}\bigr) = \chi_{A}[k-1](x) \prod_{i=k}^{n-1}\bigl( - a_{i+1,i}\bigr).$

Posons donc
$P_{k} = \chi_{A}[k-1] \times \prod_{i=k}^{n-1}\bigl( - a_{i+1,i}\bigr) \in \mathbb{C}[X].$

Le polynôme caractéristique $\chi_{A}[k-1]$ est unitaire de degré $k - 1$, et le produit est une constante
non nulle ( $A$ est régulière; pour $k = n$ le produit est vide, donc égal à $1$). Ainsi $P_{k}$ est de degré
exactement $k - 1$ et
$\forall x \in \mathbb{C}, det\Bigl((x\widetilde{I_{n} -}A)^{(k,n)}\Bigr) = P_{k}(x).$

Unicité. Si $P$ et $Q$ sont deux polynômes de $\mathbb{C}[X]$ coïncidant sur $\mathbb{C}$ tout entier, alors $P -Q$ admet
une infinité de racines, donc $P - Q = 0$ : le polynôme $P_{k}$ est unique.

Coefficient dominant.

$deg P_{k} = k - 1,$ coefficient dominant de $P_{k} = \prod_{i=k}^{n-1}\bigl( - a_{i+1,i}\bigr) = (-1)\prod_{i=k}^{n-k}^{n-1}a_{i+1,i} /= 0.$

$\square$

$k - 1 n - k$

$k - 1xI_{k-1} - A^{[k-1}\ast^{]}$ (quelconque)

$T$ triangulaire sup.
$n - k Z = (0)$
**diagonale** $-a_{i+1,i} /= 0$

$(k,n)$
**Figure 6** – Découpage de $(x\widetilde{I_{n} -}A)$ (Q14) : le bloc en bas à gauche est nul par la structure

de Hessenberg, le bloc en bas à droite est triangulaire supérieur de diagonale non nulle. Seul le bloc
supérieur gauche dépend de $x$, d'où le degré $k - 1$.

**Commentaire du correcteur.** Question technique la plus dense de la partie D, et à mon sens
le vrai passage obligé : tout le reste (Q15, Q16, puis Q19) en découle. Le piège numéro un est de
mal indexer la sous-matrice extraite : après suppression de la ligne $k$, la ligne « $k +i$ » de $A$ devient
la ligne « $k - 1 + i$ » de $N(x)$, et si l'on oublie ce décalage, le bloc $T$ paraît décalé d'un cran et
l'on ne voit plus la diagonale sous-diagonale. Je conseille de raisonner, comme ci-dessus, avec les
indices d'origine et de ne jamais renuméroter. Deuxième piège : oublier le cas $k = n$ (produit vide,
$P_{n} = \chi_{A}[n-1]$, coefficient dominant $1$) et le cas $k = 1$ (bloc $M_{1}$ vide, déterminant $1$, $P_{1}$ constant).
Ce sont les cas dégénérés à traiter avant le cas général. Point de vigilance : la régularité de $A$ sert
exactement ici, à garantir que le coefficient dominant est non nul — donc que $deg P_{k}$ vaut $k - 1$
exactement, ce qui sera l'argument clé de Q15.

**Question 15**

**Stratégie.** On développe $det(xI_{n} - A - E_{C})$ par rapport à sa dernière colonne : les cofacteurs
ne font pas intervenir la colonne $n$, donc pas $E_{C}$, et sont donnés par la question 14. On obtient
$\chi0$ ex$,^{A}1i^{+}$ s$,t^{E}.$ e$.^{C}$ n$.$ c$,=$ e $n$ e $\chi-t^{A}2$ u$-$ ndiec $\Phi$ uit $($ xé $C$.à$)$ doeùu $\Phi$ x deissttilnincétas,irielsefnor $C$ m,eàntvualneeurbsasdeandse $\mathbb{C}\mathbb{C}_{n-2}^{n-2}\left[XX\right]$.:C $\Phi$ omesmt eunleisso $Pm^{k}$ oornpthdisemsed,edg'roéùs

**Rédaction.** Préliminaires sur $E_{C}$. La matrice $E_{C}$ n'a de coefficients non nuls que dans sa dernière
colonne, aux lignes $1,...,n - 1$ : son coefficient $(i,j)$ vaut $c_{i}$ si $j = n$ et $i \leqslant n - 1$, et $0$ sinon. En
particulier :
— $E_{C}$ est de diagonale nulle, donc $tr(A + E_{C}) = tr(A)$;

— $A + E_{C}$ est encore de Hessenberg (la condition $i > j + 1$ n'est jamais réalisée pour $j = n$) et
régulière (les coefficients $a_{i+1,i}$, $i \leqslant n - 1$, ne sont pas modifiés puisque $i /= n$).

Développement par rapport à la dernière colonne. Posons $M = xI_{n} - A - E_{C}$. Ses coefficients de
la colonne $n$ sont $m_{k,n} = -a_{k,n} - c_{k}$ pour $k \leqslant n - 1$, et $m_{n,n} = x - a_{n,n}$. La sous-matrice $M^{(k,n)}$ ne
$\widetilde$

contient pas la colonne $n$, donc ne dépend pas de $C$ :

$(k,n) (k,n) (k,n)$
$M = (x\widetilde{I_{n} -}A) , detM = P_{k}(x)$
$\widetilde \widetilde$

d'après la question 14 (applicable car $A$ est de Hessenberg régulière). Le développement du déterminant par rapport à la $n$-ième colonne donne alors

$\chi_{A+E_{C}}(x) = detM = \sum_{k=1}^{n-1}(-1)^{k+n}\bigl( - a_{k,n} - c_{k}\bigr)P_{k}(x) + (x - a_{n,n})P_{n}(x).$

En appliquant cette formule au cas particulier $C = 0$, on obtient

$\chi_{A}(x) = \sum_{k=1}^{n-1}(-1)^{k+n}\bigl( - a_{k,n}\bigr)P_{k}(x) + (x - a_{n,n})P_{n}(x),$

d'où, par différence, l'identité fondamentale

$\chi_{A+E_{C}} = \chi_{A} - \Phi(C),$ où $\Phi(C) = \sum_{k=1}^{n-1}(-1)^{k+n} c_{k} P_{k}.$

$\Phi$ est un isomorphisme de $\mathbb{C}^{n-1}$ sur $\mathbb{C}_{n-2}[X]$. L'application $\Phi$ est clairement linéaire, et à valeurs
dans $\mathbb{C}_{n-2}[X]$ puisque $deg P_{k} = k-1 \leqslant n-2$ pour $k \leqslant n-1$. La famille $(P_{1},...,P_{n-1})$ est composée
de polynômes de degrés respectifs $0,1,...,n-2$, deux à deux distincts : c'est une famille échelonnée
eLnesdesgcarélas,irdeosn $($ c$-$ l $1$ ib$)r_{k}e_{+};_{n}$ coétmamnteneollne cnoumlsp,tlea $n$ fa$-$ m $1$ il $=$ le $d\bigl(i(m-\mathbb{C}1)_{n-2 k+n}[PX]\bigr)$ éléments,ecn'eeststunenecboareseudnee $\mathbb{C}b_{n}a_{-}s_{2}$ e $[X$; $\Phi]$.

$k 1\leqslant k\leqslant n-1$
transforme la base canonique de $\mathbb{C}^{n-1}$ en cette base, c'est donc un isomorphisme.

Conclusion. Soit $P$ unitaire de degré $n$ dont le coefficient sur $X^{n-1}$ vaut $-tr(A)$. Le polynôme
$\chi_{A}$ est lui aussi unitaire de degré $n$ et son coefficient sur $X^{n-1}$ vaut $-tr(A)$ : la différence $\chi_{A} - P$
a donc ses coefficients de degrés $n$ et $n - 1$ nuls, autrement dit $\chi_{A} - P \in \mathbb{C}_{n-2}[X]$. Comme $\Phi$ est
bijective de $\mathbb{C}^{n-1}$ sur $\mathbb{C}_{n-2}[X]$ :

$\chi_{A+E_{C}} = P \Leftarrow\Rightarrow \Phi(C) = \chi_{A} - P \Leftarrow\Rightarrow C = \Phi^{-1}\bigl(\chi_{A} - P\bigr),$

ce qui prouve l'existence et l'unicité de $C$ :

$\exists! C \in \mathbb{C}^{n-1}$ tel que $\chi_{A+E_{C}} = P.$

$\square$

**Remarque.** La condition sur le coefficient de $X^{n-1}$ n'est pas une commodité : elle est nécessaire.
En effet $tr(A + E_{C}) = tr(A)$ pour tout $C$, donc le coefficient de $X^{n-1}$ de $\chi_{A+E_{C}}$ vaut toujours
$-tr(A)$. On ne peut pas ajuster la trace avec $E_{C}$ ; on ajuste tout le reste.

**Commentaire du correcteur.** C'est la question centrale du problème : elle énonce que, à trace
fixée, on peut imposer n'importe quel polynôme caractéristique à une matrice de Hessenberg régulière en ne touchant qu'à sa dernière colonne. Trois points de vigilance. Un : bien voir que les
cofacteurs relatifs à la colonne $n$ ne dépendent pas de $C$ — c'est ce qui rend le problème linéaire
en $C$ ; c'est l'observation décisive. Deux : justifier que $(P_{1},...,P_{n-1})$ est une base par l'argument
d'échelonnement des degrés, seul endroit où l'on utilise que $deg P_{k} = k - 1$ exactement (donc la régularité de $A$, via Q14). Trois : ne pas oublier de vérifier que $\chi_{A} -P$ est bien de degré $\leqslant n-2$, faute
de quoi l'antécédent n'existe pas. L'erreur que je juge la plus probable : chercher $C$ par un calcul
explicite coefficient par coefficient, ce qui est possible mais bien plus long et fragile que l'argument
d'isomorphisme.

**Question 16**

**Stratégie.** On applique la question 15 à $A = J_{n}$, qui est de Hessenberg régulière et de trace nulle.
On peut soit invoquer directement l'unicité (puisque $\chi_{Jn} = X^{n}$ déjà), soit — et c'est plus instructif
— expliciter les $P_{k}$ pour $J_{n}$ et calculer $\chi_{Jn+E_{C}}$ en toute généralité.

**Rédaction.** La matrice $J_{n}$ est de Hessenberg régulière (ses coefficients sous-diagonaux valent tous
$10$) $=$ et$-ttrr\left(JJ_{n}^{n}\right)=$: la $0$.qLueestpioolnyn1ô5ms'eap $P$ pl $=$ iqu $Xe^{n}$ etegsatruanntititailr'eexdisetednecgeréet $n$ l'uetniscoitné cdoeeffi $C$ c.ient sur $X^{n-1}$ vaut

Calcul explicite. Appliquons la question 14 à $A = J_{n}$ : le bloc supérieur gauche de taille $k-1$ de $J_{n}$
est $J_{k-1}$, strictement triangulaire inférieure, donc $\chi_{J_{k-1}} = X^{k-1}$ ; et les coefficients sous-diagonaux
valent $1$. Donc $n_{-1}$

$P_{k}(x) = x\prod_{i=k}^{k-1}(-1) = (-1)^{n-k} x^{k-1}, 1 \leqslant k \leqslant n.$

Par ailleurs $\chi_{Jn} = X^{n}$ (la matrice $xI_{n} - J_{n}$ est triangulaire inférieure de diagonale $(x,...,x)$).
L'identité de la question 15 donne alors, pour $C = (c_{1},...,c_{n-1})$ :

$\chi_{Jn+E_{C}}(X) = X^{n} - \sum_{k=1}^{n-1}(-1)^{k+n}c_{k} (-1)^{n-k}X^{k-1} = X^{n} - \sum_{k=1}^{n-1}(-1)^{2n} c_{k}X^{k-1} = X^{n} - \sum_{k=1}^{n-1}c_{k}X^{k-1}.$

Ce polynôme vaut $X^{n}$ si et seulement si tous les $c_{k}$ sont nuls (unicité des coefficients d'un polynôme).
D'où
$C = 0_{\mathbb{C}}n-1$ : c'est la matrice $J_{n}$ elle-même.
$\square$

**Remarque.** Le calcul ci-dessus est plus riche que la réponse : il montre que $J_{n} + E_{C}$ est la matrice
compagnon (au transposé près, dans cette écriture) du polynôme $X^{n} - \sum_{k=1}^{n-1} c_{k}X^{k-1}$. C'est la clé
de lecture de toute la partie D : $E_{C}$ sert à « écrire à la main » le polynôme caractéristique voulu.

**Commentaire du correcteur.** Question courte et un peu piégeuse, précisément parce que la
réponse est $C = 0$. Le piège : croire qu'il y a un calcul à faire et fabriquer un $C$ non nul par
erreur de signe. La réponse tient en deux lignes — $\chi_{Jn} = X^{n}$ car $xI_{n} - J_{n}$ est triangulaire, et
l'unicité de Q15 conclut — mais je recommande vivement d'expliciter en plus les $P_{k}$ et la formule
$\chi_{Jn+E_{C}} = X^{n} - \sum c_{k}X^{k-1}$ : c'est un excellent test de cohérence de la question 15 (signes compris),
et cette formule éclaire les questions 19 et 25. Point de vigilance : vérifier que les hypothèses de Q15
sont réunies (Hessenberg régulière, coefficient sur $X^{n-1}$ égal à $-tr$) avant d'invoquer l'unicité; sans
cette vérification, l'argument d'unicité n'a pas lieu d'être.

**Question 17**

**Stratégie.** On suit l'indication : on calcule la matrice de la famille $(u^{k}(e_{1}))_{0\leqslant k\leqslant n-1}$ dans la base
$(e_{1},...,e_{n})$. Par récurrence, la structure de Hessenberg fait que $u^{k}(e_{1})$ ne « descend » que d'un cran
à chaque application de $u$ : la matrice obtenue est triangulaire supérieure, de coefficients diagonaux
les produits des coefficients sous-diagonaux — non nuls par régularité.

**Rédaction.** Notons $A = (a_{i,j})$ la matrice de $u$ dans $\mathcal{B} = (e_{1},...,e_{n})$, de Hessenberg régulière. Par
définition, $u(e_{j}) = \sum_{i=1}^{n} a_{i,j}e_{i}$, et la condition de Hessenberg ( $a_{i,j} = 0$ pour $i > j + 1$) donne

$\forall j \in \left[1,n\right], u(e_{j}) \in Vect(e_{1},...,e_{min(j+1,n)}).$ ( $\star$)

Récurrence. Montrons par récurrence sur $k \in \left[0,n - 1\right]$ la propriété

$k$
$\mathcal{P}(k) : u^{k}(e_{1}) = \pi_{k} e_{k+1} + \sum_{i}^{(k)}\lambda e_{i}$ avec $\pi_{k} = \prod_{i=1}^{k}a_{i+1,i} /= 0.$

$i=1$

Initialisation. $u^{0}(e_{1}) = e_{1}$, et $\pi_{0} = 1$ (produit vide) : $\mathcal{P}(0)$ est vraie.

Hérédité. Soit $k \in \left[0,n - 2\right]$ tel que $\mathcal{P}(k)$ soit vraie. Alors

$k$
$u^{k+1}(e_{1}) = \pi_{k} u(e_{k+1}) + \sum_{i}^{(k)}\lambda u(e_{i}).$

$i=1$
aDu'acupnrèesco $(\star$ m$)$,po $u$ s $($ a $en_{i})$ te $\in$ su $V$ r $eect(e._{1}$ E$,.$ t$.u.,(ee_{i+1}\right) =\subset Vect(ea_{1},...e,e,_{k}d_{+}o_{1}$ n$)$ tplaoucrom $i$ p $\leqslant$ osa $k$ n:tecseusrt $e$ ermevsanu'ta $a$ pportent.
$k+2 k+1 \sum_{i=1}^{k+2} i,k+1 i k+2 k+2,k+1$
Donc la composante de $u^{k+1}(e_{1})$ sur $e_{k+2}$ vaut

$\pi_{k} a_{k+2,k+1} = \prod_{i=1}^{k+1}a_{i+1,i} = \pi_{k+1},$

non nul car $A$ est régulière et $k + 1 \leqslant n - 1$; et $u^{k+1}(e_{1})$ appartient à $Vect(e_{1},...,e_{k+2})$. D'où
$\mathcal{P}(k + 1)$. $\bigl( n_{-1} \bigr)$
Conclusion. La matrice de la famille $e_{1},u(e_{1}),...,u (e_{1})$ dans la base $\mathcal{B}$ est donc triangulaire
supérieure, de coefficients diagonaux $\pi_{0} = 1,\pi_{1},...,\pi_{n-1}$, tous non nuls. Son déterminant vaut
$\prod_{k=0}^{n-1} \pi_{k} /= 0$ : la matrice est inversible, donc la famille est une base de $E$ (famille de $n = dimE$
vecteurs, de matrice inversible dans une base).

$\bigl(u^{k}(e_{1})\bigr)_{0\leqslant k\leqslant n-1}$ est une base de $E.$

$\square$

colonnes : $e_{1}, u(e_{1}), ..., u^{5}(e_{1})$

$\frac{1}{0 \pi1}$

$\frac{0 0 \pi2}{0 0 0 \pi3}$

$\frac{0 0 0 0 \pi4}{0 0 0 0 0 \pi5}$

**Figure 7** – Matrice de la famille $(u^{k}(e_{1}))_{0\leqslant k\leqslant n-1}$ dans $(e_{1},...,e_{n})$, pour $n = 6$ (Q17) : triangulaire
supérieure de diagonale $\pi_{k} = \prod_{i=1}^{k} a_{i+1,i} /= 0$. Le vecteur $e_{1}$ est donc cyclique.

**Commentaire du correcteur.** Question de récurrence bien balisée par l'indication, mais où
la rédaction fait toute la différence. Le piège principal : se contenter d'affirmer « $u^{k}(e_{1})$ a une
composante non nulle sur $e_{k+1}$ » sans identifier cette composante — il faut la calculer, car c'est le
produit $\prod_{i\leqslant k} a_{i+1,i}$ et c'est là que sert la régularité. Un simple argument de « degré » ne suffit pas.
Deuxième point de vigilance : l'hérédité s'arrête à $k = n - 2$; pour $k = n - 1$, le vecteur $u^{n-1}(e_{1})$
existe encore mais l'énoncé n'en demande rien de plus, et écrire $\pi_{n}$ n'aurait pas de sens (l'indice
$a_{n+1,n}$ n'existe pas). Ne pas dépasser. Enfin, conclure : famille de $n$ vecteurs, matrice triangulaire à
diagonale non nulle donc inversible, donc base — les trois maillons doivent être écrits.

**Question 18**

**Stratégie.** L'hypothèse $\chi_{A} = X^{n}$ dit que $A$ est nilpotente. Combinée à la question 17, qui fournit
une base « cyclique » $(e_{1},u(e_{1}),...,u^{n-1}(e_{1}))$, elle donne immédiatement la matrice de $u$ dans cette
base : chaque vecteur est envoyé sur le suivant, le dernier sur $0$. C'est exactement $J_{n}$.

**Rédaction.** Soit $u$ l'endomorphisme de $\mathbb{C}^{n}$ canoniquement associé à $A$, de matrice $A$ dans la base
canonique $\mathcal{B} = (e_{1},...,e_{n})$, qui est de Hessenberg régulière.
Étape 1 : $u^{n} = 0$. On a $\chi_{u} = \chi_{A} = X^{n}$, scindé sur $\mathbb{C}$ : donc $u$ est trigonalisable, et il existe
une base $\mathcal{B}^{\prime\prime}$ dans laquelle la matrice $T$ de $u$ est triangulaire supérieure. Les coefficients diagonaux
de $T$ sont les valeurs propres de $u$ comptées avec multiplicité, c'est-à-dire les racines de $\chi_{u} = X^{n}$ :
elles sont toutes nulles, donc $T$ est triangulaire supérieure stricte. En notant $\mathcal{B}^{\prime\prime} = (h_{1},...,h_{n})$ et
$H_{k} = Vect(h_{1},...,h_{k})$ (avec $H_{0} = \{0\}$), la stricte triangularité donne $u(H_{k}) \subset H_{k-1}$ pour tout
$k \in \left[1,n\right]$, d'où par composition $u^{n}(E) = u^{n}(H_{n}) \subset H_{0} = \{0\}$ : $u^{n} = 0$.

lièreÉ),talpaefa2m:illaleb $\mathcal{B}a_{\prime}$ se $=$ c $\bigl($ y $f$ cli$,$ q$.$ u$.$ e$.$.$,f$ D' $\bigr)$ aporùès $f$ la $=$ qu $ue_{k}s_{-}t_{1}$ io $($ n $e$ 1$)$ 7es(tapupnleicbaabslee pduei $\mathbb{C}$ s $q_{n}$ u.e $A$ est de Hessenberg régu-
$1 n k 1$
ppaoruÉrl'té $k$ atap $\leqslant$ epe $n$ 31:$-$.mL $1$ aa,te $k$ rti-cileèamddeee $u$ crondlioèanrnensee $\mathcal{B}$ sd $t^{\prime}$.enP $M$ uol $a$ ule $t$ r$._{\mathcal{B}}k\prime$ A $(\in u$ u$)$ t $\left[$ re $1$ es$,$ mt $n$ de$-$ no $1$ tn $\right]$ cd:ilte $u($ v $fe^{k}$ c$)$ te $=$ ur $uc^{k}$ o $($ l $eo^{1}$ n$)$ n $=$ e d $fe^{k+}$ c $o^{1}$.oErdto $u$ n $($ n $fé^{n}$ e$)$ s $=(\delta_{i}u_{,k+}^{n}(_{1}e)_{1}^{1})_{\leqslant}=_{i\leqslant n}0$

$Mat_{\mathcal{B}}\prime(u) = \bigl(\delta_{i,j+1}\bigr)_{1\leqslant i,j\leqslant n} = J_{n}.$

Les matrices $A$ et $J_{n}$ représentent le même endomorphisme $u$ dans deux bases : elles sont semblables.

$A \sim J_{n}.$

$\square$

**Remarque** (Un outil écarté)**.** Le théorème de Cayley–Hamilton donnerait immédiatement $u^{n} =$
$\chi_{u}(u) = 0$; il n'est pas au programme de PC (il figure au programme de MP). L'étape 1 le remplace
par l'argument de trigonalisation, qui, lui, est explicitement au programme de PC (« toute matrice
de $\mathcal{M}_{n}(\mathbb{C})$ est trigonalisable »). De même, la réduction de Jordan et la notion de polynôme minimal,
qui rendraient cette question immédiate, sont hors programme : on s'en passe entièrement.

**Commentaire du correcteur.** Belle question de synthèse de la partie D. Le piège : croire qu'il
faut « calculer » quelque chose. Tout est déjà là, à condition de voir que $\chi_{A} = X^{n}$ sert uniquement
veàsigtoibllaatenntcrieirgmo $un^{n}$ aa $($ j $e$ el $i^{1}$ us$)$ ar,t $=$ iponr $0$ o,p(car'ueesàpt-ràloa-gdrfiiarlemièràmeefeP,rCamvee:rcjullaestcrihfiésaeurînlt $u$ e $a^{n}$ t $e^{1}=$ « $\rightarrow$ t $0$ ou $u$ sta $($ e $en^{1}$ sm$)$ Ca $\rightarrow$ taryi $\cdot$ cl $\cdot$ ee $\cdot$ yc– $\rightarrow$ oHma $u$ p $m^{n}l^{-}$ eil $x^{1}$ te $($ o $e$ n $e^{1}$.s$)$ tL $\rightarrow$ atriv $0$ go.oinPeaopliinrsoatpbdrleee

» explicitement énoncé), suivie de l'argument de drapeau $u(H_{k}) \subset H_{k-1}$. Une copie qui invoque
Cayley–Hamilton hors programme prend un risque inutile alors que la voie licite tient en trois lignes.
Deuxième vigilance : l'énoncé demande une similitude entre matrices ; conclure « $u$ est représenté
par $J_{n}$ » sans dire que deux matrices d'un même endomorphisme dans deux bases sont semblables
laisse la question à moitié faite.
## Partie E — Somme de quatre endomorphismes de carré nul

$a$ C $=$ a $0$ drpeou:r $n$ to $\geqslant$ ut $2(i$,$,$ n $j)$ otaavteicon $i$ s $>$ d $j$ e,lsaaupfaprtoiuerD $(n,$ co $n$ n$-$ se $1$ r$)$ voéeùs $a$. $A$ est$/=$ p $0$ r.esEqnufient $V$ ria $=$ ng $\bigl($ u $\delta$ laire $1$ supé $\bigr)$ rieure si:

$i,j n,n-1 i,j+1 i/=n 1\leqslant i,j\leqslant n$
c'est $J_{n}$ privée de sa dernière ligne.

presque triangulaire supérieure ( $n = 6$)

$0$
$\frac{0 0}{0 0 0}$

$\frac{0 0 0 0}{0 0 0 0 /= 0}$
position $(n,n - 1)$

**Figure 8** – Profil d'une matrice presque triangulaire supérieure : triangulaire supérieure, sauf un
unique coefficient non nul en $(n,n - 1)$. C'est le « défaut minimal » de triangularité, et c'est exactement ce qu'il faut pour que $A + V$ soit de Hessenberg régulière.

**Question 19**

**Stratégie.** L'ajout de $V$ complète la sous-diagonale de $A$ : $A$ fournit le dernier coefficient sousdiagonal (non nul par hypothèse), $V$ fournit tous les autres. La matrice $A+V$ est donc de Hessenberg
régulière, et de trace nulle. La question 15 avec $P = X^{n}$ fournit $C_{0}$, et la question 18 conclut à la
similitude avec $J_{n}$.

**Rédaction.** $A+V$ est de Hessenberg. La matrice $A$ l'est : si $i > j+1$ alors $i > j$ et $(i,j) /= (n,n-1)$
(car $n > (n-1)+1$ est faux), donc $a_{i,j} = 0$. La matrice $V$ l'est aussi : ses seuls coefficients non nuls
sont en position $(j + 1,j)$, pour lesquelles $i = j + 1$. Donc $A + V$ est de Hessenberg.
$\left[1,nA-+1\right]V$. est régulière. Calculons ses coefficients sous-diagonaux, en position $(i + 1,i)$ pour $i \in$

— Si $i \leqslant n - 2$ : $(i + 1,i) /= (n,n - 1)$ et $i + 1 > i$, donc $a_{i+1,i} = 0$; et $v_{i+1,i} = 1$ car $i + 1 /= n$. Le
coefficient de $A + V$ vaut $1 /= 0$.

— Si $i = n - 1$ : $v_{n,n-1} = 0$ (la dernière ligne de $V$ est nulle) et $a_{n,n-1} /= 0$ par hypothèse. Le
coefficient vaut $a_{n,n-1} /= 0$.
Donc $A + V$ est de Hessenberg régulière.
Trace. La matrice $V$ est de diagonale nulle (ses coefficients non nuls sont en position $(j + 1,j)$
avec $j + 1 /= j$), donc $tr(A + V ) = tr(A) = 0$.
Application de Q15. Le polynôme $P = X^{n}$ est unitaire de degré $n$ et son coefficient sur $X^{n-1}$
vaut $0 = -tr(A+V )$. La question 15, appliquée à la matrice de Hessenberg régulière $A+V$ , fournit
un (unique) $C_{0} \in \mathbb{C}^{n-1}$ tel que
$\chi_{A+V +E_{C0}} = X^{n}.$

Application de Q18. La matrice $A + V + E_{C0}$ est encore de Hessenberg régulière (l'ajout de $E_{C0}$
ne modifie que la dernière colonne, aux lignes $1,...,n-1$ : ni la condition $i > j +1$ ni les coefficients
sous-diagonaux, comme vu en Q15), et son polynôme caractéristique est $X^{n}$. La question 18 donne
donc
$A + V + E_{C0} \sim J_{n}.$
$\square$

**Commentaire du correcteur.** Question « de montage » : rien de nouveau, tout est dans la
vérification soignée des hypothèses. C'est précisément là que je vois le risque : enchaîner Q15 puis
Q18 sans vérifier la régularité de $A+V$ , ni la nullité de la trace, ni le fait que $E_{C0}$ préserve la structure
de Hessenberg régulière. Ces trois vérifications sont la question. Point de vigilance particulier : le

rôle de l'hypothèse $a_{n,n-1} /= 0$ dans la définition de « presque triangulaire supérieure ». Sans elle,
le dernier coefficient sous-diagonal de $A + V$ serait nul (car $V$ a sa dernière ligne nulle) et rien ne
fonctionnerait. Réciproquement, c'est aussi ce qui explique le choix de $V$ : $J_{n}$ tout entier surchargerait
la position $(n,n - 1)$ et pourrait l'annuler si $a_{n,n-1} = -1$.

**Question 20**

**Stratégie.** $J_{n}$ décrit la chaîne $e_{1} \mapsto e_{2} \mapsto \cdot\cdot\cdot \mapsto e_{n}$. Si l'on veut scinder cette chaîne en deux
morceaux de carré nul, il faut éviter que deux flèches consécutives appartiennent au même morceau :
la coloration alternée (indices impairs d'un côté, pairs de l'autre) est la solution naturelle, et elle
satisfait la contrainte de support demandée par l'énoncé.

**Rédaction.** On a $J_{n} = \sum_{j=1}^{n-1} E$ . Posons
$B_{1} = \sum_{1\leqslant j\leqslant n-1}^{j+1,j}E_{j+1,j}, B_{2} = \sum_{1\leqslant j\leqslant n-1}E_{j+1,j}.$

$j$ impair $j$ pair

Ces deux matrices ont des supports disjoints (chaque position $(j + 1,j)$ n'apparaît que dans l'une
d'elles, selon la parité de $j$) et
$B_{1} + B_{2} = \sum_{j=1}^{n-1}E_{j+1,j} = J_{n}.$

Carré de $B_{1}$. En utilisant $E E = \delta_{j,k}E_{i,l}$ :
$B_{1}^{2} = \sum_{j,j^{\prime} impairs}^{i,j k,l}E_{j+1,j}E_{j}\prime_{+1,j}\prime = \sum_{j,j^{\prime} impairs}\delta_{j,j}\prime_{+1} E_{j+1,j}\prime.$

Le symbole $\delta_{j,j}\prime_{+1}$ n'est non nul que si $j = j^{\prime} + 1$; or $j$ et $j^{\prime}$ sont tous deux impairs, donc $j - j^{\prime}$ est
pair et ne peut valoir $1$. Tous les termes sont nuls : $B_{1}^{2} = 0$. Le même argument, avec « pairs » à la
place de « impairs », donne $B_{2}^{2} = 0$.

$J_{n} = B_{1} + B_{2}$ avec $B_{1}^{2} = B_{2}^{2} = 0.$

$\square$

$B_{1} B_{2} B_{1} B_{2} B_{1}$
$e_{1} e_{2} e_{3} e_{4} e_{5} e_{6}$

$B_{1}$ : flèches issues d'un indice impair $B_{2}$ : flèches issues d'un indice pair

**F** adle **i** t **g** ecr **u** anr **r** ar **e** téivn **9** euml–.enDté.cAomucpuonseitidoens ddeeu $Jx^{n}$ co(uQle2u0r,s $n$ ne $=$ co $6$ n)ti:enlta dcehuaxînfleèc $eh^{1}$ es $\rightarrow$ co $en^{2}$ sé $\rightarrow$ cuti $\cdot$ v $\cdot$ e $\cdot$ s, $\rightarrow$ do $en^{n}$ c cehstaccuonleoreiéset

**Commentaire du correcteur.** Question courte et élégante, dont l'indication de l'énoncé (« imposer qu'en toute position $(i,j)$ on ait $(B_{1})_{i,j} = 0$ ou $(B_{2})_{i,j} = 0$ ») réduit fortement l'espace de
recherche : les deux matrices sont alors nécessairement obtenues en partageant les $n - 1$ coefficients
de $J_{n}$ en deux paquets. Le seul piège est de proposer un partage qui laisse deux flèches consécutives
dans le même paquet : par exemple « la moitié gauche et la moitié droite » ne marche pas, car $B_{1}$
contiendrait $E_{2,1}$ et $E_{3,2}$, dont le produit vaut $E_{3,1} /= 0$. Point de vigilance : rédiger le calcul de $B_{1}^{2}$
avec l'argument de parité plutôt que « on voit que c'est nul »; c'est deux lignes et c'est ce qui est
demandé. Une lecture géométrique (chaque $B_{i}$ envoie chaque vecteur de base soit sur $0$, soit sur un
vecteur que $B_{i}$ annule) est tout aussi acceptable et souvent plus lisible.

**Question 21**

**Stratégie.** On reprend la coloration alternée de la question 20 pour la partie $V$ (dont la chaîne
s'arrête à $e_{n-1}$), et il reste à répartir les flèches de $E_{C}$, qui partent toutes de $e_{n}$ et arrivent sur
$eq_{1}$ u$,$ i$.$ **a**$.$ **n**$.,$ **n** $eu_{n}l_{-}e_{1}e$. P:oduornqcu $c$ e $B$ v $a_{i}^{2}$ d $=$ an $0$,si $B$ l susffii t $i$ qesuteplaaiflr,ècdhaens $e_{n}B\rightarrow$ s $ei_{i}i$ seositt irmanpgaéire.dans celui des deux paquets

$i i 1 2$

**Rédaction.** On a $V = \sum_{j=1}^{n-2} E_{j+1,j}$ (les coefficients $(j + 1,j)$ de $V$ valent $1$ sauf pour $j + 1 = n$)
et $E_{C} = \sum_{i=1}^{n-1} c E$ . Posons
$B_{1} = \sum_{1\leqslant j\leqslant n-2}^{i i,n}E_{j+1,j} + \sum_{1\leqslant i\leqslant n-1}c_{i} E_{i,n}, B_{2} = \sum_{1\leqslant j\leqslant n-2}E_{j+1,j} + \sum_{1\leqslant i\leqslant n-1}c_{i} E_{i,n} .$

$j$ impair $i$ pair $j$ pair $i$ impair
$\{ =\}_{B}\{_{\prime} \} \{ =\}_{D}\{_{1} \} \{ =\}_{B}\{_{\prime} \} \{ =\}_{D}\{_{2} \}$
$1 2$

**Somme.** $B_{1}^{\prime} +B_{2}^{\prime} = \sum_{j=1}^{n-2} E_{j+1,j} = V$ et $D_{1} +D_{2} = \sum_{i=1}^{n-1} c_{i}E_{i,n} = E_{C}$, donc $B_{1} +B_{2} = V +E_{C}$.

**Carré de** $B_{1}$**.** Lisons $B_{1}$ comme un endomorphisme de $\mathbb{C}^{n}$ dans la base canonique $(\epsilon_{1},...,\epsilon_{n})$ :

$B_{1}\epsilon_{j} = \Bigl\{\epsilon_{j+1}$ si $j \leqslant n - 2$ et $j$ impair$, B_{1}\epsilon_{n} = \sum_{i\leqslant n-1}c_{i} \epsilon_{i}.$
$0$ si $j \leqslant n - 1$ et $j$ pair, ou $j = n - 1$ impair$,$
$i$ pair
(Le cas $j = n$ pair ou impair est traité à part par la dernière formule.) Calculons $B_{1}^{2}\epsilon_{j}$ pour tout $j$.
— Si $j \leqslant n - 2$ est impair : $B_{1}^{2}\epsilon_{j} = B_{1}\epsilon_{j+1} = 0$, car $j + 1$ est **pair** et $j + 1 \leqslant n - 1$, donc $\epsilon_{j+1}$ est
annulé par $B_{1}$.
— Si $j \leqslant n - 1$ et $B_{1}\epsilon = 0$ : alors $B_{1}^{2}\epsilon_{j} = 0$.
— Pour $j = n$ : $B_{1}^{2}\epsilon_{n} =\sum_{i\leqslant n-1,}^{j} i p_{air} c_{i} B_{1}\epsilon_{i} = 0$, car chaque indice $i$ intervenant est pair et $\leqslant n-1$,

donc $B_{1}\epsilon_{i} = 0$.
Donc $B_{1}^{2} = 0$.

**Carré de** $B_{2}$**.** Symétriquement :

$B_{2}\epsilon_{j} = \Bigl\{\epsilon_{j+1}$ si $j \leqslant n - 2$ et $j$ pair$, B_{2}\epsilon_{n} = \sum_{i\leqslant n-1} c_{i} \epsilon_{i}.$
$0$ sinon, pour $j \leqslant n - 1,$
$i$ impair
Si $j \leqslant n - 2$ est pair, $B_{2}^{2}\epsilon_{j} = B_{2}\epsilon_{j+1} = 0$ car $j + 1$ est impair et $\leqslant n - 1$. Et $B_{2}^{2}\epsilon_{n} =$
$\sum_{i impair,i\leqslant n-1} c_{i}B_{2}\epsilon_{i} = 0$ pour la même raison. Donc $B_{2}^{2} = 0$.

$V + E_{C} = B_{1} + B_{2}, B_{1}^{2} = B_{2}^{2} = 0.$

$\square$

$B_{1} B_{2} B_{1} B_{2} \times$
$e_{1} e_{2} e_{3} e_{4} e_{5} e_{6}$

$c_{5}$
$c_{4}$
$c_{3}$
$c_{2}$
$c_{1}$
trait plein $= B_{1}$ tirets $= B_{2}$

**Figure 10** – Décomposition de $V + E_{C}$ (Q21, $n = 6$). La chaîne de $V$ s'arrête en $e_{n-1}$ (la flèche
$ed_{5}$ e $\rightarrow$ sor $et_{6}$ e eqsut'aaubcsuenntee)co;ulelesuflrèncheecsodnetiernetnoeudre $eu_{n}$ x $\rightarrow$ flè $ec_{i}$ hepsorctoénessécpuatriv $Ee_{C}$ s. sont rangées selon la parité de $i$,

**Commentaire du correcteur.** La question la plus astucieuse de la partie E, et celle où je vois le
plus de copies s'égarer. Le réflexe naturel — « je mets tout $E_{C}$ dans $B_{1}$ » — échoue : si $B_{1} = B_{1}^{\prime}+E_{C}$,
alors $B_{1}^{2} = B_{1}^{\prime}E_{C} /= 0$ dès qu'un $c_{i}$ d'indice impair $\leqslant n - 2$ est non nul. Il faut donc répartir les
$c_{i}$, et le critère est limpide dès qu'on raisonne sur les vecteurs de base plutôt que sur les produits
vml'iiganitdlraiicnceicee $i$ ls:d:e(il) $E$ alflaèncchehaedîné $e$ p $e^{n}$ ads $\rightarrow$ ese $Vep^{i}$ assd'ao $n$ rirt$-$ êtae $1$ tt,àecre $j$ rirq $=$ usiu $n$ rg$-$ aurn $2$ a,nvtiiletcntqeeuuferaulqetuspe $D$ alse lsmaonêpmtroeeluopxnagaqeuursesptiaadrnednciusaltrerr.aécPtnoiuoinnl;t;s((idiiiie))

$C k$
traiter le cas $n = 2$ (où $V = 0_{2}$ et $E_{C} = c_{1}E_{1,2}$, d'où $B_{1} = 0$ et $B_{2} = c_{1}E_{1,2}$) comme cas dégénéré :
la formule générale le couvre, mais il est prudent de le dire. Enfin, la vérification $B_{i}^{2} = 0$ doit être
écrite sur tous les vecteurs de base, y compris $\epsilon_{n}$, qui est le seul cas non trivial.

**Question 22**

**Stratégie.** On distingue selon le spectre. Si $v$ a deux valeurs propres distinctes, le plan engendré
par deux vecteurs propres associés est stable et la somme des deux vecteurs propres n'est pas vecteur
propre. Sinon, $v$ n'a qu'une valeur propre $\lambda$ et $N = v-\lambda id$ est nilpotent non nul (c'est ici que sert la
trigonalisation suggérée par l'énoncé) : on prend $x$ tel que $Nx /= 0$ et $N^{2}x = 0$, et le plan $Vect(x,Nx)$
convient.

**Rédaction.** Remarquons d'abord que $n \geqslant 2$ : en dimension $1$, tout endomorphisme est une homothétie, donc l'hypothèse impose $n \geqslant 2$.

Premier cas : $v$ admet deux valeurs propres distinctes $\lambda /= \mu$. Soient $x_{\lambda}$ et $x_{\mu}$ des vecteurs
propres associés. Ils sont non nuls et associés à des valeurs propres distinctes, donc libres : le plan
$P = Vect(x_{\lambda},x_{\mu})$ est bien de dimension $2$. Il est stable par $v$ car $v(x_{\lambda}) = \lambda x_{\lambda} \in P$ et $v(x_{\mu}) = \mu x_{\mu} \in$
$P$. Enfin le vecteur $y = x_{\lambda} + x_{\mu} \in P$ est non nul (les deux vecteurs sont libres) et n'est pas vecteur
propre de $v$ : si $v(y) = \nu y$ pour un $\nu \in \mathbb{C}$, alors

$\lambda x_{\lambda} + \mu x_{\mu} = \nu x_{\lambda} + \nu x_{\mu},$

et la liberté de $(x_{\lambda},x_{\mu})$ donne $\nu = \lambda$ et $\nu = \mu$, donc $\lambda = \mu$ : contradiction.
Second cas : $v$ n'admet qu'une seule valeur propre $\lambda$. Comme $\mathbb{C}$ est algébriquement clos, $\chi_{v}$ est
scindé et sa seule racine est $\lambda$ : $\chi_{v} = (X - \lambda)^{n}$. Donc $v$ est trigonalisable, et dans une base de
trigonalisation $(h_{1},...,h_{n})$ sa matrice est triangulaire supérieure de diagonale $(\lambda,...,\lambda)$. Posons
$N = v - \lambda id$ : sa matrice dans cette base est triangulaire supérieure stricte, donc, en notant $H_{k} =$
$Vect(h_{1},...,h_{k})$ et $H_{0} = \{0\}$, on a $N(H_{k}) \subset H_{k-1}$, d'où $N^{n} = 0$ : $N$ est nilpotent. De plus $N /= 0$,
sans quoi $v = \lambda id$ serait une homothétie.
Choisissons $y$ tel que $Ny /= 0$, et soit $k \geqslant 1$ le plus grand entier tel que $N^{k}y /= 0$ (il existe car
$N^{n} = 0$, l'ensemble des $j$ avec $N^{j}y /= 0$ est non vide, fini et majoré par $n - 1$). Posons

$x = N^{k-1}y,$ de sorte que $Nx = N^{k}y /= 0$ et $N^{2}x = N^{k+1}y = 0.$

La famille $(x,Nx)$ est libre : si $Nx = \alpha x$ pour un $\alpha \in \mathbb{C}$, alors $0 = N^{2}x = \alpha Nx = \alpha^{2}x$, donc
$\alpha = 0$ (car $x /= 0$, puisque $Nx /= 0$), donc $Nx = 0$, contradiction; et $x /= 0$. Posons $P = Vect(x,Nx)$,
plan vectoriel.
$P$ est stable par $v$ : $v(x) = \lambda x + Nx \in P$ et $v(Nx) = \lambda Nx + N^{2}x = \lambda Nx \in P$.

Enfin $x \in P$ est non nul et n'est pas vecteur propre de $v$ : si $v(x) = \nu x$, alors $Nx = v(x) - \lambda x =$
$(\nu - \lambda)x$, ce qui contredit la liberté de $(x,Nx)$.

Dans les deux cas, il existe un plan $P$ stable par $v$ contenant un vecteur non nul qui n'est pas
vecteur propre de $v$. $\square$

$x^{\mu} Nx$
$y = x\lambda + x\mu v(x) = \lambda x + Nx$

$v(y) = \lambda x_{\lambda} + \mu x_{\mu}$

$x\lambda x$

deux valeurs propres distinctes une seule valeur propre : $N$ nilpotent

**Figure 11** – Les deux configurations de la question 22. À gauche, la somme de deux vecteurs propres
« sort » de sa propre droite. À droite, $v(x)$ sort de $\mathbb{C}x$ parce que $Nx /= 0$ : dans les deux cas le plan
dessiné est stable et contient un vecteur non propre.

**Commentaire du correcteur.** Question de réduction pure, où la disjonction de cas est le point
de méthode. Le piège classique : croire qu'il suffit de prendre un vecteur $x$ qui n'est pas vecteur
propre (il en existe, sinon $v$ serait une homothétie) et de poser $P = Vect(x,v(x))$ — ce plan contient
bien un vecteur non propre, mais il n'a aucune raison d'être stable. Il faut à la fois la stabilité et la
présence d'un vecteur non propre, et c'est leur conjonction qui oblige à discuter. Points de vigilance :
(i) justifier que $N$ est nilpotent sans Cayley–Hamilton, donc par trigonalisation — c'est exactement
l'indication de l'énoncé; (ii) démontrer la liberté de $(x,Nx)$, souvent expédiée alors qu'elle sert deux
fois (dimension du plan, et non-propriété de $x$); (iii) traiter le cas $n = 2$, où la construction fournit
$P = \mathbb{C}^{2}$ tout entier — ce qui est licite, un plan de $\mathbb{C}^{2}$ étant $\mathbb{C}^{2}$.

**Question 23**

**Stratégie.** Le plan $P$ de la question 22 fournit les deux premiers vecteurs de la base : $f_{1}$ un vecteur
non propre de $P$, et $f_{2} = v(f_{1})$, qui est dans $P$ par stabilité et non colinéaire à $f_{1}$. On obtient un
bloc $B$ avec $b_{2,1} = 1 /= 0$ et un bloc nul en bas à gauche. Il reste à trigonaliser le bloc $C^{\prime}$ restant, ce
qui se fait par conjugaison par $diag(I_{2},Q)$.

**Rédaction.** Soit $M \in \mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$ et $v$ l'endomorphisme de $\mathbb{C}^{n}$ canoniquement associé.
Comme $M$ n'est pas de la forme $\lambda I_{n}$, $v$ n'est pas une homothétie; en particulier $n \geqslant 2$.

Construction des deux premiers vecteurs. D'après la question 22, il existe un plan $P$ stable par $v$
et $f_{1} \in P \backslash \{0\}$ qui n'est pas vecteur propre de $v$. Posons $f_{2} = v(f_{1})$. Par stabilité de $P$, $f_{2} \in P$ ; et
$(f_{1},f_{2})$ est libre, car $f_{2} = \alpha f_{1}$ ferait de $f_{1}$ un vecteur propre. La famille $(f_{1},f_{2})$ est donc une base
du plan $P$.
Complétion et forme par blocs. Complétons $(f_{1},f_{2})$ en une base $\mathcal{F} = (f_{1},f_{2},f_{3},...,f_{n})$ de $\mathbb{C}^{n}$
(théorème de la base incomplète). Comme $P = Vect(f_{1},f_{2})$ est stable par $v$, les images $v(f_{1})$ et
$v(f_{2})$ appartiennent à $P$ : leurs coordonnées sur $f_{3},...,f_{n}$ sont nulles. Donc

$Mat_{\mathcal{F}}(v) = \bigl((B0) CD_{\prime}\bigr), B \in \mathcal{M}_{2}(\mathbb{C}), C^{\prime} \in \mathcal{M}_{n-2}(\mathbb{C}),$

où $B$ est la matrice de l'endomorphisme ind $\bigl($ ui $0$ t $\bigr)$ par $v$ sur $P$ dans la base $(f_{1},f_{2})$. Or $v(f_{1}) = f_{2} =$

$0 \cdot f_{1} + 1 \cdot f_{2}$ : la première colonne de $B$ est , donc
$1$

$b_{2,1} = 1 /= 0.$

Trigonalisation du bloc $C^{\prime}$. La matrice $C^{\prime} \in \mathcal{M}_{n-2}(\mathbb{C})$ est trigonalisable (toute matrice de
$\mathcal{M}_{m}(\mathbb{C})$ l'est, son polynôme caractéristique étant scindé sur $\mathbb{C}$) : il existe $Q \in GL_{n-2}(\mathbb{C})$ et $C \in$

$\mathcal{M}_{n-2}(\mathbb{C})$ triangulaire supérieure telles que $Q^{-1}C^{\prime}Q = C$. Posons $R = \bigl(I0^{2} Q0\bigr) \in GL_{n}(\mathbb{C})$, d'in-

verse $\bigl(I0^{2} Q0_{-1}\bigr)$. Le produit par blocs donne

$R^{-1} \bigl((B0) CD_{\prime}\bigr)R = \bigl(I0^{2} Q0_{-1}\bigr)\bigl((B0) CD_{\prime}\bigr)\bigl(I0^{2} Q0\bigr) = \bigl((B0) Q_{-}D_{1}CQ_{\prime}Q\bigr) = \bigl((B0) DCQ\bigr).$

Enfin $M$ est semblable à $Mat_{\mathcal{F}}(v)$ (deux matrices d'un même endomorphisme), elle-même semblable
à la matrice ci-dessus : par transitivité de la similitude,

$M \sim \bigl((B0) (C?)\bigr), b_{2,1} /= 0, C$ triangulaire supérieure$.$

$\square$

**Commentaire du correcteur.** Question d'assemblage, où le seul obstacle réel est de savoir comment trigonaliser le bloc $C^{\prime}$ sans casser la structure déjà obtenue. La réponse est la conjugaison
par $diag(I_{2},Q)$, dont il faut écrire le calcul par blocs — c'est court et cela emporte la conviction.
Le piège que je redoute : chercher à interpréter $C^{\prime}$ comme « la matrice de $v$ sur un supplémentaire
de $P$ », ce qui est faux en général (un supplémentaire de $P$ n'a aucune raison d'être stable); $C^{\prime}$
n'est pas la matrice d'une restriction, seulement un bloc. Il faut donc raisonner matriciellement, pas
géométriquement, sur cette étape. Point de vigilance : dire que $b_{2,1} /= 0$ vient de $f_{2} = v(f_{1})$ et non
d'un choix arbitraire; c'est le choix $f_{2} = v(f_{1})$ qui fait tout le travail.

**Question 24**

**Stratégie.** Une récurrence sur $n$. Pour $n = 2$, c'est exactement la question 23. Pour $n \geqslant 3$, on «
épluche » u $\bigl($ n $\lambda$ e dro $L$ it $\bigr)$ e propre : si $g_{1}$ est un vecteur propre, la matrice de $v$ dans une base commençant

par $g_{1}$ est , et il suffit d'appliquer l'hypothèse de récurrence à $C_{1}$ — à condition que $C_{1}$
$0 C_{1}$
ne soit pas scalaire. Le cœur de la question est donc le choix du vecteur propre : on montre qu'il en
existe toujours un pour lequel $C_{1}$ n'est pas scalaire.

**Rédaction.** Montrons par récurrence sur $n \geqslant 2$ la propriété

toute matrice de $\mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$
$\mathcal{H}(n) :$
est semblable à une matrice presque triangulaire supérieure.

Initialisation ( $n = 2$). Soit $M \in \mathcal{M}_{2}(\mathbb{C})\backslash Vect(I_{2})$. La question 23 donne $M \sim B$ avec $B \in \mathcal{M}_{2}(\mathbb{C})$
vérifiant $b_{2,1} /= 0$ (le bloc $C$ est ici de taille $0$). Or, pour $n = 2$, le seul couple $(i,j)$ avec $i > j$ est
$(2,1) = (n,n - 1)$ : une matrice de $\mathcal{M}_{2}(\mathbb{C})$ est presque triangulaire supérieure si et seulement si son
coefficient $(2,1)$ est non nul. Donc $\mathcal{H}(2)$ est vraie.
Hérédité. Soit $n \geqslant 3$ tel que $\mathcal{H}(n - 1)$ soit vraie, et soit $M \in \mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$; notons $v$
l'endomorphisme de $\mathbb{C}^{n}$ canoniquement associé, qui n'est pas une homothétie.
Étape 1 : une droite propre bien choisie. Le polynôme $\chi_{v}$ est scindé sur $\mathbb{C}$ et de degré $n \geqslant 1$ : $v$
admet au moins un vecteur propre. Distinguons.
— Cas (a) : pour tout $\mu \in \mathbb{C}$, $rg(v - \mu id) \geqslant 2$. On choisit alors pour $g_{1}$ n'importe quel vecteur
propre de $v$.
— Cas (b) : il existe $\mu \in \mathbb{C}$ tel que $rg(v -\mu id) \leqslant 1$. Posons $w = v -\mu id$. On a $w /= 0$ (sinon $v$ serait
l'homothétie de rapport $\mu$), donc $rg(w) = 1$ et $dimKer(w) = n-1 \geqslant 2$. Le sous-espace $Ker(w)$, de
dimension $\geqslant 2$, contient au moins deux droites distinctes : on peut donc choisir $g_{1} \in Ker(w)\backslash\{0\}$
tel que $\mathbb{C}g_{1} /= Im(w)$. Un tel $g_{1}$ vérifie $v(g_{1}) = \mu g_{1}$ : c'est un vecteur propre de $v$.

Étape 2 : mise sous forme par blocs. Notons $\lambda$ la valeur propre associée à $g_{1}$ et complétons $g_{1}$
en une base $\mathcal{G} = (g_{1},x_{2},...,x_{n})$ de $\mathbb{C}^{n}$. Comme $v(g_{1}) = \lambda g_{1}$, la première colonne de la matrice de $v$
dans $\mathcal{G}$ est $(\lambda,0,...,0)^{\top}$, donc

$Mat_{\mathcal{G}}(v) = \bigl((\lambda0) CL_{1}\bigr), L \in \mathcal{M}_{1,n-1}(\mathbb{C}), C_{1} \in \mathcal{M}_{n-1}(\mathbb{C}).$

Étape 3 : $C_{1}$ n'est pas scalaire. Supposons par l'absurde $C_{1} = \mu^{\prime}I_{n-1}$ pour un $\mu^{\prime} \in \mathbb{C}$. Alors,
pour $j \geqslant 2$, $v(x_{j}) = \mu^{\prime}x_{j} + ($ multiple de $g_{1})$, et $v(g_{1}) = \lambda g_{1}$ : dans tous les cas $(v - \mu^{\prime} id)(x) \in \mathbb{C}g_{1}$
pour tout vecteur $x$ de la base $\mathcal{G}$, donc par linéarité

$Im(v - \mu^{\prime} id) \subset \mathbb{C}g_{1},$ d'où $rg(v - \mu^{\prime} id) \leqslant 1.$

Ceci exclut le cas (a). Plaçons-nous donc dans le cas (b) et posons $w^{\prime} = v - \mu^{\prime} id$. Comme $v$ n'est
pas une homothétie, $w^{\prime} /= 0$, donc $rg(w^{\prime}) = 1$ et $Im(w^{\prime}) = \mathbb{C}g_{1}$. Par ailleurs

$w^{\prime} - w = (v - \mu^{\prime} id) - (v - \mu id) = (\mu - \mu^{\prime})id,$

dsoointcn $r$ u $g$ ll $\bigl($ e $($, $\mu$ so$-$ it $\mu d^{\prime})$ e $id$ r $\bigr)$ an $\leqslant$ g $rng($: $wn^{\prime}$ é$)$ c $+$ es $r$ s $g$ a $($ ir $w$ e$)$ m $=$ en $2$ t $<\mu_{\prime}n=$ p $\mu$ u,isdqounec $nw\geqslant_{\prime}=3$. $w$ Oertl'homothétie de rapport $\mu - \mu^{\prime}$ est

$\mathbb{C}g_{1} = Im(w^{\prime}) = Im(w),$

ce qui contredit le choix de $g_{1}$ fait à l'étape 1, cas (b). Donc $C_{1} \in/ Vect(I_{n-1})$.
Étape 4 : application de l'hypothèse de récurrence. Par $\mathcal{H}(n-1)$, il existe $Q \in\bigl(G1L_{n}0_{-}\bigr)_{1}(\mathbb{C})$ telle que

$A_{1} = Q^{-1}C_{1}Q$ soit presque triangulaire supérieure (de taille $n-1$). Posons $R = \in GL_{n}(\mathbb{C})$;
$0 Q$
le calcul par blocs donne $\bigl( \lambda L \bigr) \bigl( \lambda LQ\bigr)$
$R^{-1} R = =: A.$
$(0) C_{1} (0) A_{1}$

Vérifions que $A$ est presque triangulaire supérieure. Soit $(i,j)$ avec $i > j$.
— Si $j = 1$ : $a_{i,1} = 0$ (première colonne).
— Si $j \geqslant 2$ : $a_{i,j} = (A_{1})_{i-1,j-1}$ avec $i - 1 > j - 1$, donc ce coefficient est nul sauf si $(i - 1,j - 1) =$
$(n - 1,n - 2)$, c'est-à-dire $(i,j) = (n,n - 1)$, auquel cas $a_{n,n-1} = (A_{1})_{n-1,n-2} /= 0$.
Donc $A$ est presque triangulaire supérieure, et $M \sim Mat_{\mathcal{G}}(v) \sim A$. D'où $\mathcal{H}(n)$.
Par récurrence, la propriété est vraie pour tout $n \geqslant 2$ :

toute $M \in \mathcal{M}_{n}(\mathbb{C}) \backslash Vect(I_{n})$ est semblable à une matrice presque triangulaire supérieure.

$\square$

$\lambda L \lambda LQ$

récurrence
$)0 C_{1} A_{1}$ presque tri. sup.
$($

$/= 0$

**Figure 12** – Le pas de récurrence de la question 24 : on épluche une droite propre bien choisie, puis
on applique l'hypothèse de récurrence au bloc $C_{1}$. Le coefficient non nul de $A_{1}$, situé en position
$(n - 1,n - 2)$ du bloc, se retrouve en position $(n,n - 1)$ de la grande matrice.

**Commentaire du correcteur.** La question la plus difficile de l'épreuve à mon sens, et pour une
raison précise : la question 23 place le bloc $2 \times 2$ « non triangulaire » en haut à gauche, alors que la
définition de « presque triangulaire supérieure » l'exige en bas à droite. On ne passe pas de l'une à
l'autre par une permutation de la base : conjuguer par la matrice de retournement échange bien les
positions $(2,1)$ et $(n-1,n)$, mais transforme « triangulaire supérieure » en « triangulaire inférieure
». Il faut donc reconstruire, et la récurrence par épluchage d'une droite propre est la voie naturelle :
elle place le bloc récalcitrant au bout de la récurrence, donc en bas à droite. Le point délicat, et le
vrai contenu de la question, est l'étape 3 : tout vecteur propre ne convient pas. Si $v = \mu id + w$ avec
$rg(w) = 1$ et qu'on choisit malencontreusement $g_{1}$ engendrant $Im(w)$, le bloc $C_{1}$ est scalaire et la
récurrence casse. Point de vigilance : justifier qu'un tel choix malheureux est évitable, ce qui repose
sur $dimKer(w) = n - 1 \geqslant 2$ — donc sur $n \geqslant 3$. Une copie qui applique la récurrence sans discuter
le choix du vecteur propre a une démonstration incomplète, même si le résultat est juste.

**Question 25**

**Stratégie.** Synthèse. On écarte d'abord le cas des homothéties (une homothétie de trace nulle
est nulle). Sinon, la question 24 ramène $u$ à une matrice presque triangulaire supérieure $A$ de trace
nulle; la question 19 écrit $A + V + E_{C0} = QJ_{n}Q^{-1}$, donc $A = QJ_{n}Q^{-1} - V - E_{C0}$ ; les questions 20
et 21 décomposent chacun des deux morceaux en deux matrices de carré nul. Total : quatre.

**Rédaction.** Soit $E$ de dimension finie $n$ et $u \in \mathcal{L}(E)$ avec $tr(u) = 0$.
Cas dégénérés. Si $n = 0$, alors $u = 0 \in \Sigma_{4}\mathcal{C}(E)$ (somme de quatre endomorphismes nuls, et
$0^{2} = 0$). Si $u$ est une homothétie, $u = \lambda id_{E}$, alors $0 = tr(u) = n\lambda$; si $n \geqslant 1$ cela donne $\lambda = 0$, donc
$u = 0 \in \Sigma_{4}\mathcal{C}(E)$. En particulier le cas $n = 1$ est réglé (tout endomorphisme y est une homothétie).
Cas général. Supposons désormais $n \geqslant 2$ et $u$ non homothétique. Soit $M$ la matrice de $u$ dans
une base fixée de $E$ ; alors $M \in/ Vect(I_{n})$ et $tr(M) = 0$.
(i) Réduction à la forme presque triangulaire supérieure. D'après la question 24, il existe $S \in$
$GL_{n}(\mathbb{C})$ et $A$ presque triangulaire supérieure telles que $M = SAS^{-1}$. La trace étant invariante par
similitude, $tr(A) = tr(M) = 0$.
(ii) Décomposition de $A$ en deux morceaux. D'après la question 19 (applicable : $A$ est presque
triangulaire supérieure de trace nulle, $n \geqslant 2$), il existe $C_{0} \in \mathbb{C}^{n-1}$ tel que $A+V +E_{C0}$ soit semblable
à $J_{n}$ : il existe $Q \in GL_{n}(\mathbb{C})$ avec $A + V + E_{C0} = QJ_{n}Q^{-1}$. D'où

$A = QJ_{n}Q^{-1} - \bigl(V + E_{C0}\bigr).$

(iii) Chaque morceau est somme de deux matrices de carré nul. D'après la question 20, $J_{n} =$
$B_{1} + B_{2}$ avec $B_{1}^{2} = B_{2}^{2} = 0$, donc

$QJ_{n}Q^{-1} = QB_{1}Q^{-1} + QB_{2}Q^{-1}, \bigl(QB_{k}Q^{-1}\bigr)^{2} = QB_{k}^{2}Q^{-1} = 0.$

D'après la question 21 appliquée à $C = C_{0}$, $V + E_{C0} = B_{3} + B_{4}$ avec $B_{3}^{2} = B_{4}^{2} = 0$, donc

$-\bigl(V + E_{C0}\bigr) = (-B_{3}) + (-B_{4}), (-B_{k})^{2} = B_{k}^{2} = 0.$

Ainsi
$A = QB_{1}Q^{-1} + QB_{2}Q^{-1} + (-B_{3}) + (-B_{4})$

est somme de quatre matrices de carré nul.
(iv) Retour à $u$. Enfin $M = SAS^{-1}$, et pour toute matrice $N$ avec $N^{2} = 0$ on a $(SNS^{-1})^{2} =$
$SN^{2}S^{-1} = 0$. Donc

$M = \bigl(SQB_{1}Q^{-1}S^{-1}\bigr) + \bigl(SQB_{2}Q^{-1}S^{-1}\bigr) + \bigl( - SB_{3}S^{-1}\bigr) + \bigl( - SB_{4}S^{-1}\bigr)$

eeisstot $u$ msoo $=$ mrp $u$ mhies $+$ md $u$ ee dq $+$ u'aa $u$ ltgrèe $+$ brm $u$ esa,.trlDeicsoensqcudaetrcearernédnouml.orLp'hapispmliecsatcioornre $\mathcal{L}$ sp $(E$ on$)$ d $\rightarrow$ ant $\mathcal{M}$ s $u_{1}^{n}(,\mathbb{C}u)_{2}$,$,fu_{3}\mapsto,u_{4}M$ v $a$ é $t$ r $($ i $f$ fie$)$,ntét $ua_{k}^{2}$ nt $=$ un $0$

$1 2 3 4$
$u \in \Sigma_{4}\mathcal{C}(E).$
$\square$

$u$**,** $tr(u) = 0$ **Q24** $A$ **presque Q19** $-_{1}$
$A = QJ_{n}Q - (V + E_{C_{0}})$
**non homothétie tri. sup.,** $trA = 0$

$QJ_{n}Q^{-1} = QB_{1}Q^{-1} + QB_{2}Q^{-1} -(V + E_{C_{0}}) = (-B_{3}) + (-B_{4})$
(Q20) (Q21)

$u = u_{1} + u_{2} + u_{3} + u_{4}$**,** $u_{k}^{2} = 0$

**Figure 13** – Architecture de la question 25 : deux réductions (Q24 puis Q19) puis deux décompositions en deux termes (Q20 et Q21). Le compte final est bien $2 + 2 = 4$.

**Remarque** (Bilan du problème)**.** En rassemblant les parties B, C et E, on obtient, pour $E$ de
dimension $n \geqslant 5$ sur $\mathbb{C}$ :

$\Sigma_{1}\mathcal{C}(E) \subset \Sigma_{2}\mathcal{C}(E) \subset \Sigma_{3}\mathcal{C}(E) \subsetneq \Sigma_{4}\mathcal{C}(E) = \Sigma_{5}\mathcal{C}(E) = \cdot\cdot\cdot = \Sigma_{\infty}\mathcal{C}(E) = \{u \in \mathcal{L}(E) : tr(u) = 0\}.$

L'inclusion stricte au rang $3$ est l'objet de la partie C (question 13), l'égalité à partir du rang $4$ celui
de la partie E (question 25), et l'identification à l'hyperplan des traces nulles celui de la partie B
(question 8). Le nombre $4$ est donc optimal en dimension $\geqslant 5$.

**Commentaire du correcteur.** Question de synthèse, très rentable : elle est rédigeable en admettant la question 24, et je conseille vivement de le faire si le temps manque — l'énoncé invite
d'ailleurs explicitement à « combiner plusieurs résultats antérieurs ». Trois points de vigilance. Un :
traiter le cas des homothéties avant d'invoquer la question 24, dont l'hypothèse est précisément
$M \in/ Vect(I_{n})$; oublier ce cas dégénéré est l'erreur que je juge la plus probable ici, d'autant qu'il
se règle en une ligne (une homothétie de trace nulle est nulle). Deux : justifier que la propriété «
de carré nul » est stable par conjugaison et par passage à l'opposé — deux vérifications d'une ligne
chacune, mais qui sont le liant de tout l'assemblage. Trois : bien compter. On obtient $2 + 2 = 4$
termes, et non $5$ : le signe $-$ devant $V + E_{C0}$ ne coûte aucun terme supplémentaire. Enfin, terminer
par le bilan (inclusion stricte au rang 3, égalité au rang 4) montre que l'on a compris l'architecture
du problème; c'est peu coûteux et cela achève la copie sur la bonne note.
## Fin du problème

Rappel : les blocs « Commentaire du correcteur » de cette copie relèvent de la seule analyse de
son auteur. Ils ne reprennent aucune source officielle du concours autre que l'énoncé lui-même.
