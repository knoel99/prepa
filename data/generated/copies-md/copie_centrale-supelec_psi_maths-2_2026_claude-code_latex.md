# Concours Centrale-Supélec 2026 — Mathématiques 2 — filière PSI

Polynômes de Jacobi

Copie rédigée

**Avertissement.** Le rapport du jury de la session 2026 ne paraîtra qu'à l'automne. Aucune
statistique, aucune remarque et aucune citation de jury ne figurent donc dans ce document. Les blocs
Commentaire du correcteur s'appuient exclusivement sur le programme officiel de mathématiques de
la filière PSI et sur les pièges intrinsèques de chaque question.
## Thème et fil directeur

Le problème construit, sur $\mathbb{R}[X]$, la famille des poids de Jacobi $w_{\alpha,\beta}(t) = (1 - t)^{\alpha}(1 + t)^{\beta}$ avec
$\alpha,\beta > -1$, et le produit scalaire qui s'en déduit. La partie A justifie que ce produit scalaire existe :
c'est une question d'intégrabilité aux deux bornes $\pm1$, réglée par les intégrales de Riemann. La partie
B, indépendante, démontre la formule de Vandermonde par dénombrement et introduit le coefficient
binomial généralisé $B_{\ell}^{\lambda}$, qui permettra plus loin de dériver $\ell$ fois une puissance non entière.

La partie C est le cœur théorique : on y établit, pour toute base orthonormale échelonnée en degré,
les trois propriétés structurelles des familles de polynômes orthogonaux — le degré, l'orthogonalité à
$\mathbb{R}_{k-1}[X]$, la relation de récurrence à trois termes, et la localisation des racines (toutes réelles, toutes
dans $] - 1,1[$). La partie D produit une formule explicite, dite de Rodrigues, pour ces polynômes
: on dérive $k$ fois le poids $g_{k} = (1 - x)^{\alpha+k}(1 + x)^{\beta+k}$ et l'on montre par intégrations par parties
successives que le résultat est orthogonal à $\mathbb{R}_{k-1}[X]$.

La partie E spécialise à $\alpha = \beta = 0$ : on retrouve les polynômes de Legendre, dont on calcule
$[$ le$-$ s $1$ p$,$ r $1$ e$]$,mliaerrséctuerrmreensc,eladepaBroitnén,elte,sevtaelenufirns leanf $\pm$ on $1$ c,tli'oénqugaétniéornatdriiffceérentie $L$ lle $($, $x$ l$)$ a $t_{k}$ m $=$ aj $($ o $1$ ra$-$ ti $2$ o $t$ n $x\vert+L_{k}t\vert_{2})\leqslant_{-1}1_{/2}$ s.ur
$\sum_{k} k$
## Carte stratégique du sujet

Le sujet est un problème unique de $42$ questions, très fortement structuré : chaque partie prépare
la suivante, mais deux d'entre elles sont autonomes et se traitent d'emblée.

Partie Questions Notions du programme PSI mobilisées Dépendances
A Q1–Q8 intégrales impropres, Riemann en $0^{+}$, produit scalaire —
B Q9–Q10 dénombrement, coefficients binomiaux aucune
C Q11–Q19 préhilbertien réel, $F^{\perp}$, racines et multiplicité Q4
D Q20–Q28 Leibniz, dérivées $p$-ièmes, IPP sur intervalle ouvert A, B
E Q29–Q42 Rodrigues, EDO linéaire, séries entières C, D

**Lecture de la structure.** Les questions Q1 à Q10 sont de pure application du cours : elles se
traitent en une trentaine de minutes et fournissent tout le vocabulaire de la suite. La partie C
est abstraite mais ne demande aucun calcul ; elle n'utilise de la partie A que l'existence du produit
scalaire (Q4), et peut donc être rédigée même si les calculs de Q5–Q8 n'ont pas abouti. La partie E I
à E III (Q29 à Q37) est explicite et n'exige, de la partie D, rien d'autre que la formule de Rodrigues
rappelée par l'énoncé : elle est accessible à qui aurait renoncé aux questions techniques Q21–Q26.

**Points de bascule.** Trois questions verrouillent le reste du problème et méritent qu'on y consacre
le temps nécessaire : **Q22–Q23** (la double application de Leibniz, qui donne la forme factorisée
$(k)$
de $g_{k}$ et sert ensuite partout), **Q25** (l'intégration par parties sur un intervalle ouvert, dont le
point délicat est l'annulation des termes de bord), et **Q36** (le calcul de $f_{k}^{\prime}$, qui n'aboutit que si l'on
réinjecte l'équation différentielle de Q35). Les questions Q18–Q19 et Q41–Q42 sont les deux beaux
raisonnements du sujet : un argument de signe, puis une équation différentielle linéaire du premier
ordre.

**O** En'e **r** Vn **d**. **r** dL **e** éap **d** ep **e** nadr **t** t **r** pi **a** ea **i** s **t** D, **e** e **m** exsp **e** to **n** lsa **t** ep **c** àl **o** un **n** se **s** cj **e** ao **i** mû **ll** t **é** ae**.** iussaeAtteen(i $\rightarrow$ ntdermQep8les),seBqtu,leaCstpielounnssetneetxcipherlni,ciqiptuueesis;sEularIlp–elEsapcIeoIrlIy,anpvôaumnistesDEd,Iep–LuEiesgIIeEIn,dIqVrue–.i

Cet ordre ne dispense évidemment pas de traiter l'intégralité du sujet : chaque partie s'appuie sur
les précédentes, et une copie qui sélectionne des questions isolées se prive des résultats dont elle a
besoin.
## Partie A — Un produit scalaire
### Q1

**Stratégie.** C'est le résultat de cours sur les intégrales de Riemann en $0^{+}$ : on l'énonce, avec la
valeur obtenue par primitivation.

**Rédaction.** La fonction $t \mapsto t^{-\delta}$ est continue sur $]0,1]$. Si $\delta \leqslant 0$ elle se prolonge par continuité en
$0$ et l'intégrale est une intégrale de fonction continue sur un segment. Dans tous les cas, l'intégrale
de Riemann $\int_{0}^{1} \frac{dt}{t^{\delta}}$ converge si et seulement si $\delta < 1$, et alors

$\int_{0}^{1} \frac{dt}{t^{\delta}} = \bigl[\frac{t^{1-\delta}}{1 - \delta}\bigr]_{0}^{1} = \frac{1}{1 - \delta}.$

$\square$

**Commentaire du correcteur.** L'énoncé dit « sans démonstration » : rédiger la comparaison
serait du temps perdu. En revanche la valeur $\frac{1}{1 - \delta}$ est demandée, et l'oublier coûte la moitié de la

question. Piège de signe : l'exposant de $t$ dans l'intégrande est $-\delta$, la condition porte sur $\delta < 1$ et
non sur $\delta > 1$ — c'est l'inverse du critère en $+\infty$, qu'il ne faut pas confondre.
### Q2

**Stratégie.** Un changement de variable affine ramène la singularité de $t = a$ en $t = 0$ ; le programme
autorise à appliquer sans justification les changements de variable usuels sur les intégrales impropres,
la nature étant conservée.

**Rédaction.** Supposons d'abord $a > 0$. La fonction $t \mapsto (a - t)^{-\delta}$ est continue sur $[0,a[$ et
l'intégrale est impropre en $a^{-}$ seulement. Le changement de variable $u = a-t$, bijection strictement
décroissante et de classe $\mathcal{C}^{1}$ de $]0,a[$ sur $]0,a[$, donne

$\int_{0}^{a} \frac{dt}{(a - t)^{\delta}} = \int_{0}^{a} \frac{du}{u^{\delta}},$

les deux intégrales étant de même nature. Or, par le même raisonnement qu'en Q1 (ou en posant
$u = av$), $\int_{0}^{a} \frac{du}{u^{\delta}}$ converge si et seulement si $\delta < 1$, avec alors la valeur $\frac{a^{1-\delta}}{1 - \delta}$.

Cas dégénérés. Si $a = 0$ l'intégrale est nulle pour tout $\delta$. Si $a < 0$, alors $a-t \leqslant 0$ pour tout $t$ entre $a$
et $0$ et la quantité $(a - t)^{\delta}$ n'est pas définie pour $\delta$ non entier : l'énoncé n'a de sens que pour $a > 0$.

Pour $a > 0$ : convergence $\Leftarrow\Rightarrow \delta < 1$, et alors $\int_{0}^{a} \frac{dt}{(a - t)^{\delta}} = \frac{a^{1-\delta}}{1 - \delta}$. $\square$

**Commentaire du correcteur.** La question dit « condition nécessaire et suffisante » : il faut donc
une équivalence, ce que garantit le théorème de changement de variable du programme (« les deux
intégrales sont de même nature »), et non une simple implication. Deuxième point de vigilance : la
singularité est en $a$, pas en $0$ ; écrire « intégrale de Riemann en $0$ » sans changement de variable est
un contresens. Le cas $a \leqslant 0$ n'est pas exigé, mais le signaler en une ligne montre qu'on a lu l'énoncé.
### Q3

**Stratégie.** L'intégrale est impropre aux deux bornes. On coupe en $0$, on majore en valeur absolue
le facteur continu et borné, et l'on se ramène à Q2 à chaque extrémité. Comme les majorations
portent sur $\vert f\vert$, on obtient en fait la convergence absolue.

**Rédaction.** Posons $h(t) = (1 - t)^{\alpha}(1 + t)^{\beta}f(t)$, continue sur $] - 1,1[$ comme produit de fonctions
continues ( $1 - t > 0$ et $1 + t > 0$ sur cet intervalle). L'intégrale est impropre en $-1$ et en $1$ ; on la
coupe en $0$.
Au voisinage de $1$. La fonction $t \mapsto (1 + t)^{\beta}f(t)$ est continue sur le segment $[0,1]$, donc bornée :
il existe $M_{1} \geqslant 0$ tel que $\vert(1 + t)^{\beta}f(t)\vert \leqslant M_{1}$ pour $t \in [0,1]$. Alors

$\forall t \in [0,1[, \vert h(t)\vert \leqslant \frac{M_{1}}{(1 - t)^{-\alpha}}.$

Comme $\alpha > -1$, on a $-\alpha < 1$, et Q2 (avec $a = 1$ et $\delta = -\alpha$) assure la convergence de $\int_{0}^{1}(1 - t)^{\alpha}dt$.
Par comparaison de fonctions positives, $\int_{0}^{1} \vert h\vert$ c $o_{\alpha}$ nverge.

Au voisinage de $-1$. De même, $t \mapsto (1 - t) f(t)$ est continue sur $[-1,0]$ donc bornée par un
$M_{2} \geqslant 0$, d' $o_{\beta}$ ù $\vert h(t)\vert \leqslant M_{2}(1+t)^{\beta}$ sur $]-1,0]$. Le changement de variable $u = -t$ ramène $\int_{-1}^{0}(1+t)^{\beta}dt$
à $\int_{0}^{1}(1 - u) du$, convergente par Q2 puisque $-\beta < 1$. Donc $\int_{-1}^{0} \vert h\vert$ converge.

Ainsi $h$ est intégrable sur $] - 1,1[$ ; la convergence absolue entraînant la convergence, $\int_{-1}^{1}(1 -$

$t)^{\alpha}(1 + t)^{\beta}f(t)dt$ converge. $\square$

**Commentaire du correcteur.** Trois exigences se cumulent ici et chacune est sanctionnée si elle
manque : couper l'intégrale en un point intérieur (une intégrale doublement impropre ne s'étudie pas
d'un bloc), utiliser la continuité sur un segment pour borner — et non « $f$ est bornée car continue »,
ffaounxctisounrsupnoosiutviveerst.—C,'eesttepnrfiénciseémmpelnotyelr'h $\vert$ y $f$ p $\vert$ optohuèrseco $\alpha$ n $>$ clu$-$ re $1$,p $\beta$ ar $>$ co$-$ m $1$ pqaruaiisroennd, vlaelsadbeleuxseeuxlepmoseannttesn$-$ tr $\alpha$ e

et $-\beta$ strictement inférieurs à $1$ : elle doit être invoquée explicitement.
### Q4

**Stratégie.** Quatre points à vérifier : bonne définition (c'est Q3 appliquée à $f = PQ$), bilinéarité,
symétrie, et caractère défini positif. Le seul point réellement délicat est le caractère défini :

l'argument « fonction continue positive d'intégrale nulle » est un théorème de segment, il faut
donc l'appliquer sur des segments inclus dans $] - 1,1[$.

**Rédaction.** Bonne définition. Pour $(P,Q) \in (\mathbb{R}[X])^{2}$, la fonction $t \mapsto P(t)Q(t)$ est continue
sur $[-1,1]$ ; d'après Q3, $\langle P,Q\rangle$ est un réel bien défini. On dispose donc d'une application $\langle\cdot,\cdot\rangle :$
$(\mathbb{R}[X])^{2} \rightarrow \mathbb{R}$.

Symétrie. Immédiate car $P(t)Q(t) = Q(t)P(t)$.
Bilinéarité. Par symétrie, il suffit de la linéarité à gauche. Pour $P_{1},P_{2},Q \in \mathbb{R}[X]$ et $\lambda \in \mathbb{R}$,
les trois intégrales concernées convergent (Q3), donc par linéarité de l'intégrale sur un intervalle
quelconque,

$\langle\lambda P_{1} + P_{2}, Q\rangle = \lambda\int_{-1}^{1} w(t)P_{1}(t)Q(t)dt + \int_{-1}^{1} w(t)P_{2}(t)Q(t)dt = \lambda\langle P_{1},Q\rangle + \langle P_{2},Q\rangle,$

où l'on a posé $w(t) = (1 - t)^{\alpha}(1 + t)^{\beta}$.
Positivité. Pour $P \in \mathbb{R}[X]$, $w(t)P(t)^{2} \geqslant 0$ sur $] - 1,1[$ car $w > 0$ ; donc $\langle P,P\rangle \geqslant 0$ par positivité
de l'intégrale.
Caractère défini. Supposons $\langle P,P\rangle = 0$ et soit $[c,d] \subset] - 1,1[$. La fonction $t \mapsto w(t)P(t)^{2}$ étant
positive sur $] - 1,1[$,
$0 \leqslant \int_{c}^{d} w(t)P(t)^{2}dt \leqslant \int_{-1}^{1} w(t)P(t)^{2}dt = 0,$

donc $\int_{c}^{d} w(t)P(t)^{2}dt = 0$. Or $t \mapsto w(t)P(t)^{2}$ est continue et positive sur le segment $[c,d]$ : elle y est
donc identiquement nulle. Comme $w(t) > 0$ sur $] - 1,1[$, on en déduit $P(t) = 0$ pour tout $t \in [c,d]$.
Ceci valant pour tout segment $[c,d] \subset]-1,1[$, le polynôme $P$ admet une infinité de racines : $P = 0$.
L'application $\langle\cdot,\cdot\rangle$ est donc une forme bilinéaire symétrique définie positive sur $\mathbb{R}[X]$ :
c'est un produit scalaire sur $\mathbb{R}[X]$. $\square$

$\alpha = \beta = -1/2 \alpha = \beta = 0$
$\alpha = \beta = 1 \alpha = 1, \beta = -1/2$
$4$

$3$

$)t($
$\beta,_{\alpha} 2$
$w$
$1$

$0$
$-1 -0.8 -0.6 -0.4 -0.2 0 0.2 0.4 0.6 0.8 1$
$t$

Figure 1: Le poids $w_{\alpha,\beta}(t) = (1-t)^{\alpha}(1+t)^{\beta}$ pour quatre couples $(\alpha,\beta)$. Il est strictement positif sur
$]-1,1[$ (d'où le caractère défini du produit scalaire) et peut diverger en $\pm1$ ; la condition $\alpha,\beta > -1$
garantit que cette divergence reste intégrable.

**Commentaire du correcteur.** Deux fautes classiques. La première est de traiter le caractère
défini par « une fonction continue positive d'intégrale nulle est nulle » appliqué directement sur
$] - 1,1[$ : cet énoncé du programme concerne un segment, et le passage par $[c,d] \subset] - 1,1[$ coûte
deux lignes. La seconde est d'oublier la bonne définition : sur $\mathbb{R}[X]$, espace de dimension infinie, rien

ne garantit a priori que l'intégrale converge — c'est tout l'objet de Q3, et l'y renvoyer explicitement
est attendu. Enfin, $\mathbb{R}[X]$ est ici un espace préhilbertien réel de dimension infinie : parler d'« espace
euclidien » serait un abus, la dimension finie n'apparaît qu'en partie C avec $E = \mathbb{R}_{n}[X]$.
### Q5

**Stratégie.** Cas $\alpha = \beta = -1/2$. L'intégrande admet une primitive explicite ; le calcul direct est
plus sûr qu'un argument de parité, mais celui-ci confirme le résultat.

**Rédaction.** Ici $\langle1,X\rangle = \int_{-1}^{1} \surd_{\frac{t}{1 - t^{2}}}dt$, intégrale convergente d'après Q3. La fonction $t \mapsto$

$\sqrt{1 - t^{2}}$
$-$ est une primitive de $t \mapsto \surd_{\frac{t}{1 - t^{2}}}$ sur $] - 1,1[$, et elle admet des limites finies en $\pm1$,

toutes deux nulles. Donc $\Bigl[ \sqrt{1 - t^{2}}\Bigr]_{1}$
$\langle1,X\rangle = - -_{1} = 0 - 0 = 0.$

On pouvait aussi conclure par imparité de l'intégrande sur l'intervalle symétrique $] -$
$\frac{\langle1,X\rangle = 0.}{1,1[, l'intégr}$
ale étant convergente. $\square$

**Commentaire du correcteur.** L'argument de parité est légitime, mais à la condition expresse
d'avoir d'abord établi la convergence : sur un intervalle non borné ou avec une intégrale divergente,
« c'est impair donc nul » est faux. Renvoyer à Q3 est donc obligatoire.
### Q6

**Stratégie.** $\Vert1\Vert^{2}$ se calcule par la primitive $arcsin$ ; $\Vert X\Vert^{2}$ par le changement de variable $t = sinu$,
qui est un $\mathcal{C}^{1}$-difféomorphisme croissant de $] - \pi/2,\pi/2[$ sur $] - 1,1[$, puis par linéarisation.

**Rédaction.** D'une part
$\Vert1\Vert^{2} = \int_{-1}^{1} \surd_{\frac{dt}{1 - t^{2}}} = \Bigl[arcsint\Bigr]_{-1}^{1} = \frac{\pi}{2} - \Bigl(-\frac{\pi}{2}\Bigr) = \pi.$

$\sqrt{1 - t^{2}}$
D'autre part, avec $t = sinu$ ( $dt = cosudu$ et $= cosu > 0$ sur $] - \pi/2,\pi/2[$),

$\Vert X\Vert^{2} = \int_{-1}^{1} \surd_{\frac{t}{1 - t^{2}}}^{2}dt = \int_{-\pi/2}^{\pi/2} sin^{2} udu = \int_{-\pi/2}^{\pi/2} \frac{1 - cos2u}{2}du = \frac{\pi}{2} - \bigl[\frac{sin2u}{4}\bigr]_{-\pi/2}^{\pi/2} = \frac{\pi}{2}.$

$\sqrt{2\pi}\surd$
$\sqrt{\pi}$
$\Vert1\Vert =$ et $\Vert X\Vert = \frac{\pi}{2} =$ . $\square$
$2$

**Commentaire du correcteur.** On demande les normes, pas leurs carrés : oublier la racine est
l'erreur la plus fréquente sur ce type de question. Vérification d'ordre de grandeur immédiate :
$\Vert$ ds' $1$'ai $\Vert$ n $p^{2}$ tpél $=$ giqrau $\pi$ tei $\approx$ osann $3$.$,$ s $1$ Ej $4$ unsefittnifi $\Vert$ cl $X$ eat $\Vert$ cih $o^{2}$ na $=$ nsgu $\pi$ epm$/$ p $2$ elén $\approx$ mt e $1$ dn$,$ e $5$ ta $7$ vi,arerai,vamebclae $\Vert$ is $Xt$ il $=\Vert$ fa $<s$ u $i$ t $n\Vert$ v $1u$ é $\Vert$ re,isficteor«h $c$ éu $o$ re $s$ snu $u$ te $>$ lp»u $0$ iaspquouuseren $\vert$ é $t$ sc $\vert$ r $\leqslant$ dirue $1\surd$ psr $1$ uorg$-$ rla' $t$ i $m_{2}$ nt $=$ mere $c$ v $o$ a: $s$ ll $u$ iel

et non $\vert cosu\vert$.
### Q7

**Stratégie.** Cas $\alpha = \beta = 0$ : le poids vaut $1$, l'intégrande est $t^{i+j}$, et tout se joue sur la parité de
$i + j$.

**Rédaction.** Pour $(i,j) \in \mathbb{N}^{2}$, $\langle X^{i},X^{j}\rangle = \int_{-1}^{1} t^{i+j}dt$, intégrale d'une fonction continue sur un

segment. Si $i + j$ est impair, l'intégrande est impaire sur $[-1,1]$ et l'intégrale est nulle. Si $i + j$ est
pair,
$\int^{1} t^{i+j}dt = \bigl[\frac{t^{i+j+1}}{i + j + 1}\bigr]^{1} = \frac{1 - (-1)^{i+j+1}}{i + j + 1} = \frac{2}{i + j + 1}.$

$\frac{-1 -1}{i j}$
$\langle X ,X \rangle = \frac{2}{i + j + 1}$ si $i + j$ est pair, $0$ si $i + j$ est impair. $\square$

**Commentaire du correcteur.** La question restreint à $i /= j$, ce qui n'ôte rien au calcul : $i /= j$
n'impose pas la parité de $i + j$, et répondre « $0$ car $i /= j$ » serait faux — $\langle1,X^{2}\rangle = 2/3 /= 0$.
Autrement dit la base canonique $(1,X,X^{2},...)$ n'est pas orthogonale, ce qui justifie précisément la
construction de Gram-Schmidt de la partie C.
### Q8

**Stratégie.** Cas particulier de Q7 avec $j = i$, donc $i + j = 2i$ toujours pair.

**Rédaction.** $\Vert X \Vert = \langle X ,X \rangle = \int_{-1}^{1} t dt = \frac{2}{2i + 1}$, d'où $\Vert X \Vert = \frac{2}{2i + 1}$. $\square$
$i 2 i i 2_{i} i \surd$

**Commentaire du correcteur.** Contrôle : $\Vert1\Vert^{2} = 2$ pour $i = 0$, ce qui est bien la longueur de
$[$ O$-$ n $1,$ r $1$ et$]$ ie;nedtr $\Vert$ a $X\Vert1^{i}\Vert\Vert^{2}\rightarrow=02$ q$/=$ ua $1$ n:dle $i$ s $\rightarrow X+^{i}$ n $\infty$ e,soconhtépraesntunaviteacirlees,farietmqaurequ $t^{2}e^{i}$ q $\rightarrow$ ui $0$ reessnertvoiurta penoinptardteie$]$ E$-$. $1,1[$.
## Partie B — Autour des coefficients binomiaux
### Q9

**Stratégie.** L'énoncé impose la méthode : un dénombrement par double comptage. On compte les
parties à $k$ éléments d'un ensemble à $m + p$ éléments de deux manières, la seconde en les classant
selon le nombre d'éléments pris dans l'un des deux blocs d'une partition.

**Rédaction.** Soient $(m,p) \in \mathbb{N}^{2}$ et $k \in \{0,...,m + p\}$. Soit $\mathcal{F}$ un ensemble à $m + p$ éléments
;Noctoomnms e $\mathcal{P}_{k}\vert\mathcal{F}\left(\mathcal{F}m\vert)=+$ l'e $pm$ n $\bigr)$ se $+$ m $p$ b,leodnespepuatrtéiecsrirdee $\mathcal{F}\mathcal{F} =$ de $M$ car $\cup$ din $P$ ala $k$ ve:c p $M$ ar $\cap$ dé $P$ fin $=$ itio $\varnothing$ n, d $\vert M$ u c $\vert$ o $=$ effi $m$ cienett b $\vert P$ in $\vert$ om $=$ ia $p$ l,.

$\vert\mathcal{P}_{k}(\mathcal{F})\vert = k$ .

$0$ pa $\leqslant$ rtPi $\vert$ to $A$ iuo $\cap$ rn $jP$ (c $\vert$ e $\in$ r $\leqslant$ ta $\{\vert$ i $0A$ n$,$ s$.\vert.$ p $=.$ o$,$ u $kk$ v, $\}$ a,dnoptnoêcstorlneessv $\mathcal{A}$ i $\mathcal{A}d_{j}^{j}$ e,s) $=$ d.euD $\{$ x $A$'oàù $\in$ de $\mathcal{P}u^{k}$ x $(\mathcal{F}$ di$)$ sjo$:$ ints $\vert A$, r $\cap$ eco $P$ u $\vert$ v $=$ ren $j$ t $\}\mathcal{P}$. $k$ T $(\mathcal{F}$ ou$)$ t: $A$ ils $\in$ en $\mathcal{P}f^{k}$ o $($ r $\mathcal{F}$ m$)$ envtéruinfiee

$\bigl(mk+ p\bigr) = \sum_{j=0}^{k}\vert\mathcal{A}_{j}\vert.$

Fixons $j$. Se donner $A \in \mathcal{A}_{j}$ revient à se donner $A\cap P$, partie de $P$ à $j$ éléments, et $A\cap M = A\backslash P$,
partie de $M$ à $k - j$ éléments, ces deux choix étant indépendants $\bigl($ ( $p$ e $\bigr)$ t $\bigl(A$ é $m$ tan $\bigr)$ t déterminé par eux

puisque $A = (A\cap M)\cup(A\cap P)$). Par le principe multiplicatif, $\vert\mathcal{A}_{j}\vert = j k - j$ , avec la convention

usuelle $\bigl(km- j\bigr) = 0$ si $k - j > m$ et $\bigl(pj\bigr) = 0$ si $j > p$, conventions qui correspondent exactement

au cas $\mathcal{A}_{j} = \varnothing$.

Finalement
$\bigl(m + p\bigr) = \sum_{j=0}^{k}\bigl( m \bigr)\bigl(p\bigr)$

$k k - j j$

pour tous $(k,m,p) \in \mathbb{N}^{3}$ avec $k \leqslant m + p$. $\square$

$\mathcal{F}$
$M P$
$k - j$ él. $j$ él.
$A \cap M A \cap P$

$\vert M\vert = m A$, $\vert A\vert = k \vert P\vert = p$

Figure 2: Le double comptage de la formule de Vandermonde : on partitionne $\mathcal{F}$ en $M$ et $P$, puis
on classe les parties $A$ à $k$ éléments selon $j = \vert A \cap P\vert$.

**Commentaire du correcteur.** Le point qui distingue une rédaction complète d'une rédaction
approximative est la justification que les $\mathcal{A}_{j}$ forment bien une partition : c'est l'application $A \mapsto$
$\vert$ d $A$ oi $\cap$ t $P$ êt $\vert$ r,eàévnaolneucérse,dsaannss $\{$ q $0$ u$,.$ o$.$ i$.$ l$,$ a $k\}$ s,omqumi eleégcarritaentdita.nsSelc'éonnodnpcéoinnt'a: plaascodnevesenntisondè $\bigl(s_{r}^{m}$ q $\bigr)$ u $=$ e $0k$ p $>$ ou $m$ r . $r >$ Un $m$ e

démonstration algébrique par identification des coefficients dans $(1+X)^{m}(1+X)^{p} = (1+X)^{m+p}$ est
parfaitement correcte, mais l'énoncé oriente explicitement vers le dénombrement : suivre l'indication
est ici la voie la plus courte.
### Q10

**Stratégie.** Il s'agit simplement de reconnaître, dans $B_{k}^{n}$, la forme « produit descendant divisé par
$k!$ » du coefficient binomial.

**Rédaction.** Soient $k,n \in \mathbb{N}$ avec $k \leqslant n$. Si $k = 0$, $B_{0}^{n} = 1$ et $\bigl(n0\bigr) = 1$. Si $k > 0$, alors par

définition $n \bigl(n\bigr)$
$B_{k} = \frac{n(n - 1)\cdot\cdot\cdot(n - k + 1)}{k!} = \frac{1}{k!} \cdot \frac{n!}{(n - k)!} = ,$
$k$
la deuxième égalité étant licite car $n - k + 1 \geqslant 1$, de sorte que le produit $n(n - 1)\cdot\cdot\cdot(n - k + 1)$
compte exactement $k$ facteurs entiers et vaut $\frac{n!}{(n - k)!}$.

$\forall(k,n) \in \mathbb{N}^{2}, k \leqslant n =\Rightarrow B_{k}^{n} = \bigl(nk\bigr)$

$\square$

**Commentaire du correcteur.** La notation $B_{\ell}^{\lambda}$ prolonge le coefficient binomial à un « haut » réel
quelconque : c'est ce prolongement qui rendra possible, en Q21, la dérivation $p$-ième de $x \mapsto (1-x)^{j}$
pour $j$ non entier. La restriction $k \leqslant n$ est essentielle : pour $k > n$ entiers, $B_{k}^{n} = 0$ (un des facteurs
du produit est nul) et $\bigl(_{k}^{n}\bigr) = 0$ aussi, donc l'égalité subsiste, mais pour $\lambda$ réel non entier $B_{\ell}^{\lambda}$ ne

s'annule jamais — c'est la différence de nature entre les deux objets, qu'il faut avoir en tête pour la
suite.
## Partie C — Une famille de polynômes

Dans toute cette partie, $E = \mathbb{R}_{n}[X]$ muni du produit scalaire de Q4, et $\mathcal{B} = (P_{0},...,P_{n})$ est la base
orthonormale fournie par l'énoncé, vérifiant

$(i) \forall k \in \{0,...,n\}, Vect(P_{0},...,P_{k}) = Vect(1,X,...,X^{k})$ et $(ii) \langle P_{k},X^{k}\rangle > 0.$

On notera $\mathbb{R}_{k}[X] = Vect(1,X,...,X^{k})$, de dimension $k + 1$.
### Q11

**Stratégie.** La condition $(i)$ enferme $P_{k}$ dans $\mathbb{R}_{k}[X]$ et l'exclut de $\mathbb{R}_{k-1}[X]$ ; c'est un argument de
dimension, la famille $\mathcal{B}$ étant libre comme famille orthonormale.

**Rédaction.** Soit $k \in \{0,...,n\}$. D'après $(i)$, $P_{k} \in Vect(P_{0},...,P_{k}) = \mathbb{R}_{k}[X]$, donc $deg P_{k} \leqslant k$.
Supposons $k \geqslant 1$ et $deg P_{k} \leqslant k - 1$, c'est-à-dire $P_{k} \in \mathbb{R}_{k-1}[X]$. D'après $(i)$ appliqué au rang
$k - 1$, $\mathbb{R}_{k-1}[X] = Vect(P_{0},...,P_{k-1})$, donc $Vect(P_{0},...,P_{k}) \subset \mathbb{R}_{k-1}[X]$. Or, toujours par $(i)$,
$Vect(P_{0},...,P_{k}) = \mathbb{R}_{k}[X]$, qui est de dimension $k + 1$, tandis que $\mathbb{R}_{k-1}[X]$ est de dimension $k$ :
contradiction. Donc $deg P_{k} = k$.
Pour $k = 0$ : $P_{0} \in Vect(1)$ et $P_{0} /= 0$ (c'est un vecteur d'une famille orthonormale, donc de
norme $1$), d'où $deg P_{0} = 0$.
$\forall k \in \{0,...,n\}, deg P_{k} = k$
$\square$

**Commentaire du correcteur.** L'erreur à éviter est de « déduire » le degré du seul procédé
de Gram-Schmidt sans utiliser $(i)$ : l'énoncé ne décrit pas la construction, il en donne les deux
propriétés caractéristiques, et c'est sur elles seules qu'il faut raisonner. Le raisonnement par l'absurde
avec la dimension est court et complet ; on peut aussi invoquer directement le fait qu'une famille
orthonormale est libre, donc que $(P_{0},...,P_{k})$ est une base de $\mathbb{R}_{k}[X]$, et qu'une base de $\mathbb{R}_{k}[X]$ ne
peut être contenue dans $\mathbb{R}_{k-1}[X]$.
### Q12

**Stratégie.** On traduit $Vect(1,...,X^{k-1})$ à l'aide de $(i)$ en $Vect(P_{0},...,P_{k-1})$ ; l'orthogonalité
devient alors celle de la famille $\mathcal{B}$, et il suffit d'être orthogonal aux générateurs.

**Rédaction.** Soit $k \in \{1,...,n\}$. D'après $(i)$ au rang $k - 1$,

$Vect(1,X,...,X^{k-1}) = Vect(P_{0},...,P_{k-1}).$

La famille $\mathcal{B}$ étant orthonormale, $\langle P_{k},P_{j}\rangle = 0$ pour tout $j \in \{0,...,k - 1\}$ (car $j /= k$). Or
l'orthogonal d'une partie est un sous-espace vectoriel, et un vecteur orthogonal à chacun des
générateurs d'un sous-espace est orthogonal à ce sous-espace tout entier (par bilinéarité). Donc

$P_{k} \in \bigl(Vect(1,X,...,X^{k-1})\bigr)^{\perp} = \mathbb{R}_{k-1}[X]^{\perp}$

$\square$

**Commentaire du correcteur.** Question de cours déguisée ; le seul point à ne pas sauter est le
passage « orthogonal aux générateurs $\Rightarrow$ orthogonal au sous-espace », qui repose sur la bilinéarité
du produit scalaire. Attention aussi à ce que l'orthogonal est pris dans $E = \mathbb{R}_{n}[X]$ : c'est dans cet
espace de dimension finie que travaillera Q13.
### Q13

**Stratégie.** On décompose $Q$ dans la base orthonormale $\mathcal{B}$ ; les coordonnées sont les produits
scalaires $\langle Q,P_{j}\rangle$, et l'hypothèse d'orthogonalité tue toutes celles d'indice $\leqslant k-1$, tandis que le degré
tue celles d'indice $\geqslant k + 1$.

**Rédaction.** Soit $k \in \{1,...,n\}$ et $Q \in \mathbb{R}_{k-1}[X]^{\perp}$ (orthogonal pris dans $E$) avec $deg Q = k$.
Comme $deg Q = k \leqslant n$, on a $Q \in \mathbb{R}_{k}[X]$, donc d'après $(i)$, $Q \in Vect(P_{0},...,P_{k})$ : il existe
$(\lambda_{0},...,\lambda_{k}) \in \mathbb{R}^{k+1}$ tel que $Q = \sum_{j=0}^{k} \lambda_{j}P_{j}$.

La famille $(P_{0},...,P_{k})$ étant orthonormale, $\lambda_{j} = \langle Q,P_{j}\rangle$ pour tout $j$. Or, pour $j \in \{0,...,k-1\}$,
on a $deg P_{j} = j \leqslant k - 1$ (Q11), donc $P_{j} \in \mathbb{R}_{k-1}[X]$, et comme $Q \in \mathbb{R}_{k-1}[X]^{\perp}$, $\lambda_{j} = \langle Q,P_{j}\rangle = 0$.

Il reste $Q = \lambda_{k}P_{k}$ : le réel $\alpha_{k} = \lambda_{k}$ convient. De plus $\alpha_{k} /= 0$ puisque $deg Q = k$ et $Q /= 0$.

$\exists\alpha_{k} \in \mathbb{R}^{\ast}$ tel que $Q = \alpha_{k}P_{k}$

$\square$

**Remarque.** Cette question établit l'unicité à un scalaire près du polynôme de degré $k$ orthogonal
à $\mathbb{R}_{k-1}[X]$. C'est elle qui permettra, en Q28, d'identifier la famille normalisée des polynômes de
Jacobi à la famille $(P_{k})$ de cette partie.

**Commentaire du correcteur.** Il faut utiliser les deux hypothèses : $deg Q = k$ (pour écrire la
décomposition dans $\mathbb{R}_{k}[X]$) et $Q \perp \mathbb{R}_{k-1}[X]$ (pour annuler les coordonnées). Une rédaction qui
n'exploite que l'orthogonalité ne peut pas conclure, car elle ne borne pas le degré. Signaler $\alpha_{k} /= 0$
n'est pas exigé par l'énoncé mais sera utilisé implicitement plus loin.
### Q14

**Stratégie.** $P_{k+1}$ et $XP_{k}$ sont deux polynômes de degré $k + 1$ ; on annule le coefficient dominant
de la différence en choisissant $a_{k}$ comme quotient des coefficients dominants.

**Rédaction.** Soit $k \in \{1,...,n - 1\}$. Notons $\lambda_{j}$ le coefficient dominant de $P_{j}$ ; d'après Q11,
$deg P_{j} = j$, donc $\lambda_{j} /= 0$ pour tout $j$.

Le polynôme $XP_{k}$ est de degré $k + 1$, de coefficient dominant $\lambda_{k}$, et $P_{k+1}$ est de degré $k + 1$, de
coefficient dominant $\lambda_{k+1}$. Posons

$a_{k} = \frac{\lambda_{k+1}}{\lambda_{k}} ($ licite car $\lambda_{k} /= 0).$

Alors $P_{k+1} -a_{k}XP_{k}$ est combinaison linéaire de polynômes de degré $\leqslant k+1$, donc de degré $\leqslant k+1$,
et son coefficient de $X^{k+1}$ vaut $\lambda_{k+1} - a_{k}\lambda_{k} = 0$. Par conséquent

$deg \bigl(P_{k+1} - a_{k}XP_{k}\bigr) \leqslant k$ avec $a_{k} = \frac{\lambda_{k+1}}{\lambda_{k}}$

$\square$

**Commentaire du correcteur.** Le mot juste est « inférieur ou égal à $k$ » et non « égal à $k$ » :
rien n'interdit à la différence d'être de degré strictement plus petit (c'est d'ailleurs ce qui se produira
pour les polynômes de Legendre, où le terme en $X^{k}$ disparaît par parité, cf. Q39). Il faut par ailleurs
justifier $\lambda_{k} /= 0$ avant de diviser : c'est Q11 qui le fournit.
### Q15

**Stratégie.** Le polynôme $R = P_{k+1} - a_{k}XP_{k}$ vit dans $\mathbb{R}_{k}[X]$ ; on le décompose dans la base
orthonormale $(P_{0},...,P_{k})$ et l'on montre que ses coordonnées d'indice $\leqslant k - 2$ sont nulles. L'outil
décisif est la symétrie de la multiplication par $X$ pour ce produit scalaire : $\langle XA,B\rangle = \langle A,XB\rangle$.

**Rédaction.** Soit $k \in \{1,...,n - 1\}$ et $R = P_{k+1} - a_{k}XP_{k}$. D'après Q14, $deg R \leqslant k$, donc
$R \in \mathbb{R}_{k}[X] = Vect(P_{0},...,P_{k})$ et
$R = \sum_{j=0}^{k}\langle R,P_{j}\rangle P_{j}.$

Symétrie de la multiplication par $X$. Pour $A,B \in \mathbb{R}[X]$, les intégrales convergent (Q3) et

$\langle XA,B\rangle = \int_{-1}^{1} w(t)tA(t)B(t)dt = \langle A,XB\rangle.$

Annulation des coordonnées d'indice $j \leqslant k - 2$. Soit $j \in \{0,...,k - 2\}$ (l'ensemble est vide si
$k = 1$, auquel cas il n'y a rien à démontrer). Alors

$\langle R,P_{j}\rangle = \langle P_{k+1},P_{j}\rangle - a_{k}\langle XP_{k},P_{j}\rangle = 0 - a_{k}\langle P_{k},XP_{j}\rangle,$

la première parenthèse étant nulle par orthonormalité de $\mathcal{B}$ ( $j /= k+1$). Or $deg(XP_{j}) = j+1 \leqslant k-1$,
donc $XP_{j} \in \mathbb{R}_{k-1}[X]$ ; d'après Q12, $P_{k} \in \mathbb{R}_{k-1}[X]^{\perp}$, donc $\langle P_{k},XP_{j}\rangle = 0$. Ainsi $\langle R,P_{j}\rangle = 0$.

Il ne subsiste que les indices $k - 1$ et $k$ :

$R = \langle R,P_{k}\rangle P_{k} + \langle R,P_{k-1}\rangle P_{k-1}.$

En posant $b_{k} = \langle R,P_{k}\rangle$ et $c_{k} = \langle R,P_{k-1}\rangle$, il vient

$P_{k+1} = (a_{k}X + b_{k})P_{k} + c_{k}P_{k-1}, (b_{k},c_{k}) \in \mathbb{R}^{2}$

$\square$

**Remarque.** La démonstration n'utilise de $\mathcal{B}$ que deux choses : l'orthogonalité et $deg P_{j} = j$.
Elle vaut donc, mot pour mot, pour toute base orthogonale échelonnée en degré (les coordonnées
s'écrivant alors $\langle R,P_{j}\rangle/\Vert P_{j}\Vert^{2}$). Ce sera utilisé en partie E.

**Commentaire du correcteur.** Le pivot est la symétrie $\langle XA,B\rangle = \langle A,XB\rangle$ : sans elle, on ne
peut pas transformer $\langle XP_{k},P_{j}\rangle$ en un produit scalaire où $P_{k}$ rencontre un polynôme de degré $\leqslant k-1$.
Elle tient au fait que le poids ne dépend pas de $A$ ni de $B$ ; c'est une propriété spécifique des produits
scalaires « à poids » de ce type, et il faut l'écrire, pas la supposer connue. Attention également au
cas $k = 1$, où l'ensemble des indices $j \leqslant k - 2$ est vide : la relation reste vraie, mais l'argument est
alors sans objet et il faut le dire.
### Q16

**Stratégie.** Le nombre total de racines d'un polynôme non nul, comptées avec multiplicité, est
majoré par son degré ; celles de $] - 1,1[$ n'en sont qu'une partie.

**Rédaction.** Soit $k \in \{1,...,n\}$. D'après Q11, $P_{k}$ est de degré $k$, donc $P_{k} /= 0$. Un polynôme
non nul de degré $k$ admet au plus $k$ racines réelles comptées avec leur ordre de multiplicité. Les $m$
racines de $\mathcal{R}$ étant en particulier des racines réelles de $P_{k}$, comptées avec multiplicité, on a

$m \leqslant k$

$\square$

**Commentaire du correcteur.** Il faut préciser « comptées avec multiplicité », car c'est la
convention de l'énoncé, et justifier $P_{k} /= 0$ (sans quoi la majoration du nombre de racines est fausse).
La question est volontairement facile : elle installe l'une des deux inégalités dont la conjonction
donnera $m = k$ en Q19.
### Q17

**Stratégie.** Comme $S$ rassemble exactement les racines de $P_{k}$ situées dans $] - 1,1[$ avec leurs
multiplicités, $S$ divise $P_{k}$ et le quotient ne s'annule pas sur $] - 1,1[$ : par le théorème des valeurs
intermédiaires il y garde un signe constant. Le produit $P_{k}S = S^{2} \times ($ quotient$)$ hérite de ce signe.

**Rédaction.** Si $\mathcal{R} = \varnothing$, alors $S = 1$ et $P_{k}S = P_{k}$ ne s'annule pas sur $]-1,1[$ ; la fonction $x \mapsto P_{k}(x)$
étant continue sur l'intervalle $] - 1,1[$ et ne s'y annulant pas, elle y garde un signe constant strict
d'après le théorème des valeurs intermédiaires.
Supposons $m \geqslant 1$. Par définition de $\mathcal{R}$, les racines de $P_{k}$ appartenant à $]-1,1[$ sont exactement
$x_{1},...,x_{m}$, répétées selon leur multiplicité. Donc $S = \prod_{i=1}^{m}(X -x_{i})$ divise $P_{k}$ dans $\mathbb{R}[X]$ et il existe
$T \in \mathbb{R}[X]$ tel que
$P_{k} = S T,$

où $T$ n'admet aucune racine dans $] - 1,1[$ (toute racine de $P_{k}$ dans $] - 1,1[$ a été « consommée
» par $S$ à l'ordre exact de sa multiplicité). La fonction polynomiale $x \mapsto T(x)$ est continue sur
l'intervalle $] - 1,1[$ et ne s'y annule pas : si elle y prenait une valeur strictement positive et une
valeur strictement négative, le théorème des valeurs intermédiaires lui imposerait de s'annuler. Elle
garde donc un signe constant strict $\epsilon \in \{-1,+1\}$ sur $] - 1,1[$.
Par conséquent, pour tout $x \in] - 1,1[$,

$P_{k}(x)S(x) = S(x)^{2} T(x),$

avec $S(x)^{2} \geqslant 0$. Donc :

la fonction $x \mapsto P_{k}(x)S(x)$ garde un signe constant sur $] - 1,1[,$
à savoir celui de $T,$ et ne s'annule qu'aux points $x_{1},...,x_{m}.$

$\square$

$P_{k}(x)S(x)$

$-1 x1 x3 1 x$

Figure 3: Illustration sur le cas $k = 3$ de la partie E ( $P_{3}$ proportionnel à $\frac{1}{2}(5X^{3}-3X)$, $S = X(X^{2}-\frac{3}{5})$)
: le produit $P_{k}S$ est de signe constant sur $] - 1,1[$ et ne s'annule qu'aux racines $x_{1},x_{2},x_{3}$.

**Commentaire du correcteur.** Deux justifications sont indispensables et souvent omises : que
$S$ divise $P_{k}$ — ce qui exige que les multiplicités soient respectées, d'où l'insistance de l'énoncé sur
« comptées autant de fois que leur ordre de multiplicité » — et que le quotient $T$ garde un signe
constant, ce qui n'est pas gratuit et se démontre par le théorème des valeurs intermédiaires sur
l'intervalle $] - 1,1[$. Répondre « $P_{k}S \geqslant 0$ » sans plus serait de surcroît inexact : le signe peut être
négatif, c'est celui de $T$.
### Q18

**Stratégie.** On intègre une fonction de signe constant qui n'est pas identiquement nulle : l'intégrale
ne peut être nulle. On reprend l'argument de segment déjà utilisé en Q4.

**Rédaction.** Notons $\epsilon \in \{-1,+1\}$ le signe constant de $T$ sur $] - 1,1[$ (Q17) et $\varphi(t) =$
$\epsilon w(t)P_{k}(t)S(t) = \epsilon w(t)S(t)^{2}T(t)$, où $w(t) = (1 - t)^{\alpha}(1 + t)^{\beta} > 0$. Alors $\varphi$ est continue et positive
sur $] - 1,1[$, et $\epsilon\langle P_{k},S\rangle = \int_{-1}^{1} \varphi(t)dt$, intégrale convergente d'après Q3.

Supposons par l'absurde $\langle P_{k},S\rangle = 0$. Pour tout segment $[c,d] \subset]-1,1[$, la positivité de $\varphi$ donne
$0 \leqslant \int_{c}^{d} \varphi \leqslant \int_{-1}^{1} \varphi = 0$, donc $\int_{c}^{d} \varphi = 0$ ; comme $\varphi$ est continue et positive sur le segment $[c,d]$, elle y
est identiquement nulle. Ceci valant pour tout tel segment, $\varphi \equiv 0$ sur $]-1,1[$, donc, $w$ ne s'annulant
pas, $P_{k}(t)S(t) = 0$ pour tout $t \in] - 1,1[$. Le polynôme $P_{k}S$ aurait alors une infinité de racines :
$P_{k}S = 0$, donc $P_{k} = 0$ ( $\mathbb{R}[X]$ est intègre et $S /= 0$), ce qui contredit $deg P_{k} = k \geqslant 1$.

$\langle P_{k},S\rangle =/ 0$

$\square$

**Commentaire du correcteur.** On ne peut pas se contenter d'écrire « l'intégrale d'une fonction
positive non nulle est strictement positive » : cet énoncé n'est vrai que pour une fonction continue
positive non identiquement nulle, et sur un intervalle ouvert il faut redescendre sur un segment.
C'est le même schéma qu'en Q4, et le réutiliser explicitement est la rédaction la plus économique.
Ne pas oublier non plus le facteur de poids $w > 0$, qui ne change pas le signe mais fait partie de
l'intégrande.
### Q19

**Stratégie.** Q18 interdit à $S$ d'être orthogonal à $P_{k}$ ; or Q12 rend $P_{k}$ orthogonal à tout polynôme
de degré $\leqslant k - 1$. Donc $deg S = m$ ne peut être $\leqslant k - 1$.

**Rédaction.** Le polynôme $S$ est de degré $m$ (produit de $m$ facteurs unitaires de degré $1$, ou $S = 1$
de degré $0$ si $m = 0$). Supposons $m \leqslant k - 1$. Alors $S \in \mathbb{R}_{k-1}[X] = Vect(1,X,...,X^{k-1})$ et, d'après
Q12, $P_{k} \in \mathbb{R}_{k-1}[X]^{\perp}$, d'où $\langle P_{k},S\rangle = 0$ : cela contredit Q18. Donc $m \geqslant k$. Avec Q16, $m \leqslant k$, il vient

$m = k$

Autrement dit : toutes les racines de $P_{k}$ sont réelles et appartiennent à $]-1,1[$, et il y en a exactement
$k$ en comptant les multiplicités. $\square$

**Remarque.** On peut préciser que ces racines sont simples. Soient en effet $y_{1},...,y_{r}$ les racines
distinctes de $P_{k}$ dans $] - 1,1[$ dont la multiplicité est impaire, et $U = \prod_{i=1}^{r}(X - y_{i})$ (avec $U = 1$ si
$r = 0$). Alors $P_{k} = U V$ où $V$ garde un signe constant sur $] - 1,1[$ : ses racines dans cet intervalle
sont toutes de multiplicité paire, et les facteurs restants n'y ont pas de racine. Le raisonnement de
Q17 et Q18, appliqué à $U$ au lieu de $S$, donne $\langle P_{k},U\rangle =/ 0$, donc $r \geqslant k$ par Q12. Comme $r$ est un
nombre de racines distinctes, $r \leqslant k$, donc $r = k$ : $P_{k}$ possède $k$ racines distinctes, nécessairement
toutes simples puisque la somme des multiplicités vaut $k$.

**Commentaire du correcteur.** La question est ouverte (« que peut-on conclure ? ») : il faut
conclure explicitement $m = k$ et en donner l'interprétation, à savoir que toutes les racines de $P_{k}$
sont réelles et dans l'intervalle d'orthogonalité. Le piège consiste à croire que Q17–Q18 démontrent
la simplicité des racines : avec le $S$ de l'énoncé, qui compte les multiplicités, on n'obtient que $m = k$
; la simplicité demande de changer de polynôme auxiliaire, comme ci-dessus. Ne pas l'affirmer sans
preuve.
## Partie D — Polynômes de Jacobi
### Q20

**Stratégie.** Application directe des définitions ; la seule difficulté est la dérivée du produit $g_{1}$, où
l'on factorise le poids $(1-x)^{\alpha}(1+x)^{\beta}$ pour le simplifier avec celui qui figure au dénominateur de $J_{1}$.

**Rédaction.** Par définition, pour $x \in] - 1,1[$ :

$g_{0}(x) = (1 - x)^{\alpha}(1 + x)^{\beta}, g_{1}(x) = (1 - x)^{\alpha+1}(1 + x)^{\beta+1}.$

$(0)$
Calcul de $J_{0}$. Avec $k = 0$ : $g_{0} = g_{0}$ et

$J_{0}(x) = \frac{(-1)^{0}}{2^{0} 0!(1 - x)^{\alpha}(1 + x)^{\beta}} g_{0}(x) = 1.$

Calcul de $J_{1}$. Les fonctions $x \mapsto (1 - x)^{\alpha+1}$ et $x \mapsto (1 + x)^{\beta+1}$ sont dérivables sur $] - 1,1[$ et

$g_{1}^{\prime}(x) = -(\alpha + 1)(1 - x)^{\alpha}\Bigl[(1 + x)^{\beta+1} + (\beta + 1)(1 - x)^{\alpha+1}(1 +\Bigr]x)^{\beta}$

$= (1 - x)^{\alpha}(1 + x)^{\beta} - (\alpha + 1)(1 + x) + (\beta + 1)(1 - x) .$

Le crochet vaut $(\beta - \alpha) - (\alpha + \beta + 2)x$. D'où

$J_{1}(x) = \frac{-1}{2(1 - x)^{\alpha}(1 + x)^{\beta}} g_{1}^{\prime}(x) = \frac{(\alpha + \beta + 2)x - (\beta - \alpha)}{2}.$

$J_{0} = 1, J_{1} = \frac{(\alpha + \beta + 2)X + (\alpha - \beta)}{2}$

$\square$

**Commentaire du correcteur.** Le facteur $(1-x)^{\alpha}(1+x)^{\beta}$ se factorise dans $g_{1}^{\prime}$ précisément parce
que les deux exposants ont été augmentés de $1$ ; c'est le mécanisme de toute la partie et il faut le
voir dès ici. Vérification utile : pour $\alpha = \beta$, $J_{1} = (\alpha + 1)X$ est impair, ce qui est cohérent avec la
symétrie du poids lorsque $\alpha = \beta$ ; et pour $\alpha = \beta = 0$, $J_{1} = X = L_{1}$, ce que confirmera Q29.
### Q21

**Stratégie.** On dérive une fois, on conjecture, on démontre par récurrence sur $p$. Le signe $(-1)^{p}$
$j$
vient de la dérivation de $1 - x$ ; le produit descendant $j(j - 1)\cdot\cdot\cdot(j - p + 1)$ est exactement $p!Bp$.

**Rédaction.** Soit $j \in \mathbb{R}$ et $u_{j} : x \mapsto (1 - x)^{j}$, de classe $\mathcal{C}^{\infty}$ sur $] - 1,1[$ car $1 - x > 0$. Montrons
par récurrence sur $p \in \mathbb{N}$ la propriété

$(p) p j j-p$
$\mathcal{H}_{p} : \forall x \in] - 1,1[, u_{j} (x) = (-1) p!B_{p} (1 - x) .$

$j j$
Initialisation. Pour $p = 0$ : $B_{0} = 1$ et $0! = 1$, donc le membre de droite vaut $(1 - x) = u_{j}(x)$.
Hérédité. Supposons $\mathcal{H}_{p}$. En dérivant,

$(p+1) p j j-p-1 p+1 j j-(p+1)$
$u_{j} (x) = (-1) p!B_{p} \cdot (j - p) \cdot (-1)(1 - x) = (-1) p!(j - p)B_{p} (1 - x) .$

$j$
Or, par définition de $B_{\ell}$,

$(p + 1)!B_{p+1}^{j} = j(j - 1)\cdot\cdot\cdot(j - p) = \bigl(j(j - 1)\cdot\cdot\cdot(j - p + 1)\bigr)(j - p) = p!B_{p}^{j} (j - p),$

$j j (p+1) p+1$
(l'égalité valant aussi pour $p = 0$, où elle se lit $1!B_{1} = j = 0!B_{0} \cdot j$). Donc $u_{j} (x) = (-1) (p +$
$j j-(p+1)$
$1)!B_{p+1}(1 - x)$ , ce qui est $\mathcal{H}_{p+1}$.

$\forall p \in \mathbb{N}, \forall x \in] - 1,1[, \frac{d^{p}}{dx^{p}}\bigl[(1 - x)^{j}\bigr] = (-1)^{p} p!B_{p}^{j} (1 - x)^{j-p}$

$\square$

**Remarque.** Le même calcul, sans le facteur $(-1)^{p}$, donne pour tout $j \in \mathbb{R}$ et tout $p \in \mathbb{N}$

$\frac{d^{p}}{dx^{p}}\bigl[(1 + x)^{j}\bigr] = p!B_{p}^{j} (1 + x)^{j-p}$ sur $] - 1,1[,$

formule utilisée dès la question suivante.

**Commentaire du correcteur.** La récurrence est ici obligatoire : « on dérive $p$ fois » n'est pas
$j j$
une démonstration. Le point technique est l'identité $(p + 1)!B_{p+1} = p!Bp(j - p)$, qui articule la
$j j$
définition de $B_{\ell}$ à l'hérédité ; il faut vérifier qu'elle vaut aussi pour $p = 0$, où la définition de $B_{\ell}$
echntainegr,eedtec'bersatntcohuet. l'Oinntéprêrtendderalagnaortdaetiàonnientpraosduécitreireen $\bigl(p_{p}^{j}\bigr)$ aràtielaBp.lace de $Bp^{j}$ : $j$ n'est pas supposé
### Q22

**Stratégie.** $g_{k}$ est un produit de deux fonctions de classe $\mathcal{C}^{\infty}$ sur $] - 1,1[$ : on applique la formule
de Leibniz, puis Q21 et sa remarque pour chacun des deux facteurs. On factorise ensuite le poids
$(1 - x)^{\alpha}(1 + x)^{\beta}$, qui se simplifiera dans $J_{k}$.

**Rédaction.** Soit $k \in \{0,...,n\}$ et, plus généralement, $p \in \{0,...,k\}$. La formule de Leibniz
appliquée au produit $g_{k}(x) = (1 - x)^{\alpha+k} (1 + x)^{\beta+k}$ donne

$g_{k}^{(p)}(x) = \sum_{i=0}^{p}\bigl(pi\bigr)\Bigl[\frac{d^{i}}{dx^{i}}(1 - x)^{\alpha+k}\Bigr]\Bigl[\frac{d^{p-i}}{dx^{p-i}}(1 + x)^{\beta+k}\Bigr].$

D'après Q21 et sa remarque,

$\frac{d^{i}}{dx^{i}}(1 - x) = (-1) i!B_{i} (1 - x) , \frac{d^{p-i}}{dx^{p-i}}(1 + x) = (p - i)!B_{p-i} (1 + x) .$
$\alpha+k i \alpha+k \alpha+k-i \beta+k \beta+k \beta+k-p+i$

Comme $\bigl(_{i}^{p}\bigr)i!(p - i)! = p!$, il vient

$g_{k}^{(p)}(x) = p!\sum_{i=0}^{p}(-1)^{i}B_{i}^{\alpha+k}B_{p-i}^{\beta+k}(1 - x)^{\alpha+k-i}(1 + x)^{\beta+k-p+i}.$

Pour $i \in \{0,...,p\}$ on a $\alpha + k - i = (\alpha + k - p) + (p - i)$ et $\beta + k - p + i = (\beta + k - p) + i$, ce qui
permet de factoriser :

$(p) \alpha+k-p \beta+k-p$
$\forall p \in \{0,...,k\}, g_{k} (x) = (1 - x) (1 + x) h_{p}(x),$
avec $h_{p}(x) = p!\sum_{i=0}^{p}(-1)^{i}B_{i}^{\alpha+k}B_{p-i}^{\beta+k}(1 - x)^{p-i}(1 + x)^{i}$

où $h_{p}$ est une fonction polynomiale de degré au plus $p$. En particulier, pour $p = k$ :

$g_{k}^{(k)}(x) = (1 - x)^{\alpha}(1 + x)^{\beta} k!\sum_{i=0}^{k}(-1)^{i}B_{i}^{\alpha+k}B_{k-i}^{\beta+k}(1 - x)^{k-i}(1 + x)^{i}.$

$\square$

**Commentaire du correcteur.** Trois points de vigilance. D'abord, les deux facteurs ne se dérivent
pas avec la même formule : le signe $(-1)^{i}$ n'apparaît que sur $(1 - x)^{\alpha+k}$, et l'oublier fausse tout
lfeorrmesutlee dfienallae preasrtteie.illiEsinbslue.iteE,nlfians,imlapmlifiisceateinonfa $\bigl(c_{i}^{p}$ t $\bigr)$ e $i$ u$!($ r $p$ d$-$ e $(i1)!-=xp)_{\alpha}!_{+}d_{k}o_{-}$ i $t_{p}($ ê $1$ tr $+$ e $x$ é$)c_{\beta}r_{+}$ i $t_{k}e_{-},_{p}$ fanu'teestdleicqitueoqi ulae

parce que les exposants restants, $p - i$ et $i$, sont des entiers positifs ; c'est elle qui montre que $h_{p}$
est **polynomiale**, propriété que Q24 et Q25 utiliseront de façon décisive. Établir la formule pour un
$p$ quelconque plutôt que pour $p = k$ seul ne coûte rien et évite de la redémontrer en Q25.
### Q23

$(k)$
**Stratégie.** On reporte l'expression de $g_{k}$ obtenue en Q22 dans la définition de $J_{k}$, on simplifie le
pdoonidnse, plauifsoromneabdseolr'béneolenscés.ignes : $(-1)^{k-i}(1-x)^{k-i} = (x-1)^{k-i}$. Un changement d'indice $i \leftrightarrow k-i$

**Rédaction.** Soit $k \geqslant 2$ (le calcul vaut en fait pour tout $k \in \{0,...,n\}$). D'après la définition de
$J_{k}$ et Q22,

$J_{k}(x) = \frac{(-1)^{k}}{2^{k}k!(1 - x)^{\alpha}(1 + x)^{\beta}} (1 - x)^{\alpha}(1 + x)^{\beta} k!\sum_{i=0}^{k}(-1)^{i}B_{i}^{\alpha+k}B_{k-i}^{\beta+k}(1 - x)^{k-i}(1 + x)^{i}$

soit, après simplification du poids et de $k!$,

$J_{k}(x) = \frac{1}{2^{k}} \sum_{i=0}^{k}(-1)^{k+i}B_{i}^{\alpha+k}B_{k-i}^{\beta+k}(1 - x)^{k-i}(1 + x)^{i}.$

Or $(-1)^{k+i} = (-1)^{k-i}$ (les entiers $k + i$ et $k - i$ ont même parité), donc $(-1)^{k+i}(1 - x)^{k-i} =$
$\bigl( - (1 - x)\bigr)^{k-i} = (x - 1)^{k-i}$. Ainsi

$k$
$J_{k}(x) = \frac{1}{2^{k}} \sum_{i}^{\alpha+k}B B_{k-i}^{\beta+k}(x - 1)^{k-i}(x + 1)^{i}.$

$i=0$
Le changement d'indice $i \mapsto k - i$ (bijection de $\{0,...,k\}$ sur lui-même) donne enfin

$k$
$\forall x \in] - 1,1[, J_{k}(x) = \frac{1}{2^{k}} \sum_{k-i}^{k+\alpha}B B_{i}^{k+\beta} (x - 1)^{i}(x + 1)^{k-i}$

$i=0$
$\square$

$R_{1}e_{+}m_{\beta}$ **arque.** $\bigr]$ La fo $\bigl[$ rmule reste valable pou $\bigr]$ r $k = 0$ et $k = 1$ : pour $k = 1$ elle donne $\frac{1}{2}\bigl[B_{1}^{1+\alpha}(x + 1) +$
$B_{1} (x - 1) = \frac{1}{2} (\alpha + \beta + 2)x + (\alpha - \beta)$ , ce qui redonne exactement le $J_{1}$ de Q20. La restriction
$k \geqslant 2$ de l'énoncé n'est donc pas une restriction de validité ; elle prendra son sens à la question
suivante, où l'application de la formule de Vandermonde généralisée exige $k \leqslant 2k + \alpha + \beta$.

**Commentaire du correcteur.** L'égalité $(-1)^{k+i} = (-1)^{k-i}$ est le seul point subtil ; la traiter en
écrivant $(-1)^{k+i} = (-1)^{k}(-1)^{i}$ puis en cherchant à faire apparaître $(x - 1)^{k-i}$ conduit à des erreurs
de signe. Le changement d'indice final n'est pas facultatif : l'énoncé impose une forme précise, et
une réponse « à l'ordre des indices près » sans le dire ne répond pas à la question posée.
### Q24

**Stratégie.** Chaque terme de la somme de Q23 est un polynôme de degré exactement $k$ ; le
coefficient dominant de $J_{k}$ est donc la somme des coefficients dominants, que la formule de
$2k+\alpha+\beta$
Vandermonde généralisée resomme en un unique $B_{k}$ . Il reste à vérifier que ce nombre n'est
pas nul pour conclure au degré.

**Rédaction.** Caractère polynomial et degré. Pour chaque $i \in \{0,...,k\}$, la fonction $x \mapsto (x -$
$1)^{i}(x + 1)^{k-i}$ est polynomiale de degré $i + (k - i) = k$ et de coefficient dominant $1$. Donc, d'après
Q23, $J_{k}$ coïncide sur $] - 1,1[$ avec une fonction polynomiale de degré au plus $k$, dont le coefficient
de $X^{k}$ vaut $k$
$\lambda_{k} = \frac{1}{2^{k}} \sum_{k-i}^{k+\alpha}B B_{i}^{k+\beta}.$

$i=0$

Application de Vandermonde généralisée. On applique la formule admise avec $s = k + \alpha$ et
$t = k + \beta$ ; l'hypothèse $k \leqslant s + t$ s'écrit $k \leqslant 2k + \alpha + \beta$, c'est-à-dire $k + \alpha + \beta \geqslant 0$, ce qui est vrai
pour $k \geqslant 2$ puisque $\alpha + \beta > -2$. Alors $\sum_{i=0}^{k} B_{k-i}^{s}B_{i}^{t} = B_{k}^{s+t}$ et

$\lambda_{k} = \frac{B_{k}}{2^{k}}^{2k+\alpha+\beta} = \frac{1}{2^{k} k!} \prod_{r=0}^{k-1}\bigl(2k + \alpha + \beta - r\bigr).$

Non-nullité. Chacun des $k$ facteurs du produit est minoré par $2k+\alpha+\beta-(k-1) = k+\alpha+\beta+1 >$
$k - 1 \geqslant 1 > 0$ pour $k \geqslant 2$. Donc $\lambda_{k} > 0$ et $J_{k}$ est polynomiale de degré exactement $k$.

$2k+\alpha+\beta$
$deg J_{k} = k$ et coefficient dominant de $J_{k} = \frac{B_{k}}{2^{k}} > 0$

$\alpha+\beta 2+\alpha+\beta$
Les cas $k = 0$ et $k = 1$ se lisent sur Q20 : $\lambda_{0} = 1 = B_{0} /2^{0}$ et $\lambda_{1} = \frac{\alpha + \beta + 2}{2} = \frac{B_{1}}{2} > 0$ ; la

formule encadrée vaut donc pour tout $k \in \{0,...,n\}$. $\square$

**Commentaire du correcteur.** Deux exigences distinctes sont formulées : « démontrer que $J_{k}$ est
polynomiale de degré $k$ » et « proposer une expression simple du coefficient dominant ». La première
n'est acquise que si l'on prouve $\lambda_{k} /= 0$ — sinon on n'a majoré le degré que par $k$. Cette non-nullité
n'est pas automatique : elle tient à ce que tous les facteurs $2k + \alpha + \beta - r$, pour $0 \leqslant r \leqslant k - 1$,
sont strictement positifs, ce qui se vérifie en une ligne grâce à $\alpha,\beta > -1$. Vérification sur le cas
ppaorlytincôumlieers $\alpha$ de $=$ Le $\beta$ gen $=$ dr $0$ e :ca $\lambda$ l $c_{k}$ ul $=$ é i $B$ n $d_{k}^{2}é^{k}$ p$/2$ e $n^{k}$ d $=$ am $\bigl(m_{k}^{2k}$ e $\bigr)$ n$/$ t $2^{k}$ en(QQ1301)., qui est bien le coefficient dominant des

### Q25

**Stratégie.** La forme factorisée de Q22 donne l'intégrabilité : les deux intégrandes s'écrivent «
poids de Jacobi $\times$ fonction continue sur $[-1,1]$ », ce qui relève de Q3. L'identité s'obtient par
intégration par parties sur un segment $[u,v] \subset] - 1,1[$, suivie d'un passage à la limite : le terme de
bord tend vers $0$ parce que les exposants du poids ont été augmentés d'une unité.

**Rédaction.** Soient $k \in \{1,...,n\}$ et $i \in \{0,...,k - 1\}$.

$-1 (k-1)$
Remarque préalable sur l'énoncé. Pour $i = 0$, la seconde intégrale s'écrit $\int_{-1}^{1} x g_{k} (x)dx$ ; or
$(k-1) (0)$
$g_{k}$ ne s'annule pas en $0$ en général (pour $k = 1$, $g_{1} (0) = 1$), de sorte que l'intégrande est
équivalent à $c/x$ en $0$ avec $c /= 0$ : cette intégrale diverge. Le facteur $-i$ qui la multiplie étant nul,
$(k)$
on traite le cas $i = 0$ séparément, où l'identité annoncée se réduit à $\int_{-1}^{1} g_{k} = 0$.

Convergence. D'après Q22 avec $p = k$ puis $p = k - 1$ :

$(k) \alpha \beta (k-1) \alpha+1 \beta+1$
$g_{k} (x) = (1 - x) (1 + x) h_{k}(x), g_{k} (x) = (1 - x) (1 + x) h_{k-1}(x),$

avec $h_{k},h_{k-1}$ polynomiales. Donc :

• $x \mapsto x^{i}g_{k}^{(k)}(x) = (1 - x)^{\alpha}(1 + x)^{\beta}\bigl[x^{i}h_{k}(x_{i})\bigr]_{(k}e_{)}$ st du type étudié en Q3, avec $f = X^{i}h_{k}$ continue
sur $[-1,1]$ et $\alpha,\beta > -1$ : l'intégrale $\int_{-1}^{1} x g_{k} (x)dx$ converge ;

• apvoeucr $l_{i}ie_{-}\geqslant s_{1}$ e $1_{(}x_{k}$, $p_{-}xo_{1}s_{)}\mapsto$ ant $xs^{i-}\alpha^{1}g+^{(k k}1^{-1}>^{)}(x-)1=$ et $(1\beta-+x1)^{\alpha}>^{+1}-(11+$ e $x$ t$)f^{\beta+}=^{1}\bigl[Xx^{i-1 i-1}hh_{k-1}^{k-1}(x$ c$)$ o $\bigr]$ netsintuéegasluerm $[$ e$-$ n $1$ t$,$ d $1$ u$]$ :tylp'ientdéegrQa3le,

$\int_{-1}^{1} x g_{k} (x)dx$ converge.

$i (k-1) 1$
Intégration par parties. Soit $[u,v] \subset] - 1,1[$. Les fonctions $x \mapsto x$ et $g_{k}$ sont de classe $\mathcal{C}$ sur
$[u,v]$, donc
$\int_{u}^{v} x^{i}g_{k}^{(k)}(x)dx = \Bigl[x^{i}g_{k}^{(k-1)}(x)\Bigr]_{u}^{v} - i\int_{u}^{v} x^{i-1}g_{k}^{(k-1)}(x)dx.$

Termes de bord. Comme $\alpha+1 > 0$ et $\beta+1 > 0$, et comme $h_{k-1}$ est continue sur $[-1,1]$ donc bornée,

$\vert v^{i}g_{k}^{(k-1)}(v)\vert \leqslant (1 - v)^{\alpha+1}(1 + v)^{\beta+1} \Vert h_{k-1}\Vert_{\infty} -_{v}-_{\rightarrow}-_{1}-\rightarrow_{-} 0, \vert u^{i}g_{k}^{(k-1)}(u)\vert -_{u}-_{\rightarrow}-_{-}--_{1}\rightarrow_{+} 0$

ld(apaonsuescrlo'lénagdpaelr)iet.mé,Liècereseqdluiemiuxditoein,nnt $($ é $1$ eg,$-$ rpa $v$ oleu$)s^{\alpha}r^{+}$ c $i^{1}$ i- $\geqslant$ d $\rightarrow$ e $1$ s $0$ s:ucsarco $\alpha$ nv $+$ er $1$ g $>$ ean $0$ te,to $($ n $1$ p $+$ e $v$ u$)t^{\beta}f^{+}a^{1}$ ir $\rightarrow$ e t $2e^{\beta}n^{+}d^{1}$ re; $u$ sy $\rightarrow$ mét$-$ ri $1q^{+}$ ueemte $v$ nt $\rightarrow$ po $1u^{-}$ r

$\int^{1} x g_{k} (x)dx = -i\int^{1} x g_{k} (x)dx$
$i (k) i-1 (k-1)$
Panonuorn $i$ c $=$ ée $0$ dlaanms cêemcealsim. ite d $a^{\frac{-1 -1}{v (k) (k-1) v 1 (k)}}$ ns $\int_{u} g_{k} = \bigl[g_{k} \bigr]_{u}$ donne $\int_{-1} g_{k} (x)dx = 0$, ce qui est bien l'identit $\square$ é

**Commentaire du correcteur.** L'intégration par parties sur un intervalle ouvert ne s'écrit pas
directement : le programme la donne sur un segment, et le passage à la limite doit être explicite, avec
justification séparée de la convergence de chaque intégrale et de l'annulation des termes de bord.
C'est là que se joue la question, et c'est là que le fait d'avoir augmenté les exposants d'une unité
$(k-1)$
( $\alpha + 1 > 0$ au lieu de $\alpha > -1$) devient décisif : sans cette augmentation, $g_{k}$ pourrait diverger
en $\pm1$ et le terme de bord ne tendrait pas vers $0$. Signaler enfin le défaut d'énoncé pour $i = 0$ est
attendu : on ne peut pas « démontrer la convergence » d'une intégrale divergente, et le traitement
séparé du cas $i = 0$ est la seule lecture cohérente.

### Q26

**Stratégie.** Le poids de $\langle\cdot,\cdot\rangle$ se simplifie exactement avec celui du dénominateur de $J_{k}$ : $\langle J_{k},X^{i}\rangle$
$i (k)$
est proportionnel à $\int_{-1}^{1} x g_{k}$ . On itère alors Q25 jusqu'à faire disparaître la puissance de $x$, et l'on
conclut par le cas $i = 0$.

**Rédaction.** Soient $k \in \{1,...,n\}$ et $i \in \{0,...,k - 1\}$. Par définition de $J_{k}$, pour $t \in] - 1,1[$,
$(1 - t) (1 + t) J_{k}(t)t = \frac{(-1)^{k}}{2^{k}k!} t g_{k} (t),$
$\alpha \beta i i (k)$

d'où, les deux intégrales convergeant (Q25 et Q3),
$\langle J_{k},X \rangle = \frac{(-1)^{k}}{2^{k}k!} \int_{-1}^{1} t g_{k} (t)dt.$
$i i (k)$

Généralisation de Q25. Pour tous $p \in \{1,...,k\}$ et $j \geqslant 1$, le même raisonnement qu'en Q25 —
intégration par parties sur $[u,v] \subset] - 1,1[$ puis passage à la limite — donne
$\int_{-1}^{1} x g_{k} (x)dx = -j \int_{-1}^{1} x g_{k} (x)dx,$ ( $\star$)
$j (p) j-1 (p-1)$

$(p-1) \alpha+k-p+1 \beta+k-p+1$
les termes de bord s'annulant car, d'après Q22, $g_{k} (x) = (1 - x) (1 + x) h_{p-1}(x)$
avec $\alpha+k-p+1 \geqslant \alpha+1 > 0$ et $\beta+k-p+1 \geqslant \beta+1 > 0$, et car les intégrales concernées convergent
(même argument qu'en Q25, les exposants du poids restant $> -1$).
Itération. Une récurrence immédiate sur $r \in \{0,...,i\}$ à partir de $(\star)$ donne
$\int_{-1}^{1} x g_{k} (x)dx = (-1) \frac{i!}{(i - r)!} \int_{-1}^{1} x g_{k} (x)dx,$
$i (k) r i-r (k-r)$

chaque application de $(\star)$ étant licite car l'ordre de dérivation $k - r + 1$ reste dans $\{1,...,k\}$ et
l'exposant $i - r + 1$ reste $\geqslant 1$. Pour $r = i$ :

$\int_{-1}^{1} x g_{k} (x)dx = (-1) i!\int_{-1}^{1} g_{k} (x)dx.$
$i (k) i (k-i)$

Conclusion. Comme $i \leqslant k -1$, on a $k -i \geqslant 1$, et le cas $i = 0$ de Q25 appliqué à l'ordre $k -i$ (les
mêmes termes de bord s'annulant, l'exposant du poids valant $\alpha + i + 1 > 0$ et $\beta + i + 1 > 0$) donne
$\int_{-1}^{1} g_{k}^{(k-i)}(x)dx = \bigl[g_{k}^{(k-i-1)}\bigr]^{1} = 0$. Donc
$\frac{-1}{\forall k \in \{1,...,n\}, \forall i \in \{0,...,k - 1\}, \langle J ,X^{i}\rangle = 0}$

$k$
$\square$

$(k-i-1)$
$\int_{-1}^{1} x g_{k} (-1) i!\int_{-1}^{1} g_{k} 0$
$i (k) i$ IPP successives $i (k-i)$ primitive $gk$
$(\star)$ bords nuls

Figure 4: Le mécanisme de la question 26 : chaque intégration par parties abaisse d'une unité la
puissance de $x$ et l'ordre de dérivation ; comme $i \leqslant k - 1$, on atteint une dérivée d'ordre $\geqslant 1$ dont
l'intégrale est un crochet à termes de bord nuls.

**Commentaire du correcteur.** L'énoncé n'énonce Q25 que pour l'ordre $k$ ; il faut donc dire
explicitement que le même argument vaut à tout ordre $p \leqslant k$ — avec la vérification que les exposants
du poids restent $> -1$ et les termes de bord nuls — puis mener une vraie récurrence. Deuxième
point : la condition $i \leqslant k - 1$ est indispensable, car c'est elle qui garantit $k - i \geqslant 1$, donc l'existence
$(k-i-1)$
d'une primitive $g_{k}$ dont les valeurs aux bornes sont nulles. Pour $i = k$ le résultat est faux : on
verra à la remarque de Q28 que $\langle J_{k},X^{k}\rangle = \Vert J_{k}\Vert^{2}/\lambda_{k} > 0$.

### Q27

**Stratégie.** La liberté vient de l'échelonnement des degrés (Q24), le caractère générateur d'un
argument de cardinal, et l'orthogonalité de Q26 par linéarité.

**Rédaction.** C'est une base. D'après Q24, $deg J_{k} = k$ pour tout $k \in \{0,...,n\}$ : la famille
$(J_{0},...,J_{n})$ est une famille de polynômes non nuls de degrés deux à deux distincts, donc échelonnée
en degré, donc libre. Elle compte $n + 1$ vecteurs de $E = \mathbb{R}_{n}[X]$, espace de dimension $n + 1$ : c'est
une base de $E$.
Elle est orthogonale. Soient $0 \leqslant i < k \leqslant n$. Le polynôme $J_{i}$ est de degré $i \leqslant k - 1$, donc s'écrit
$J_{i} = \sum_{r=0}^{k-1} \mu_{r}X^{r}$. Par bilinéarité et d'après Q26,

$\langle J_{k},J_{i}\rangle = \sum_{r=0}^{k-1}\mu_{r}\langle J_{k},X^{r}\rangle = 0.$

Comme de plus chaque $J_{k}$ est non nul, la famille $(J_{0},...,J_{n})$ est

une base orthogonale de $E = \mathbb{R}_{n}[X].$

$\square$

**Commentaire du correcteur.** Il faut les deux volets : « base » et « orthogonale ». Pour le
premier, l'argument correct est l'échelonnement des degrés (une famille de polynômes non nuls de
degrés deux à deux distincts est libre) suivi du compte des vecteurs ; invoquer l'orthogonalité pour
obtenir la liberté est possible, mais exige de signaler que les vecteurs sont non nuls, ce qui repose
de toute façon sur Q24. Pour le second, on n'oubliera pas de traiter la décomposition de $J_{i}$ dans la
base canonique : Q26 ne parle que des monômes.
### Q28

**Stratégie.** Une base orthogonale se normalise en divisant chaque vecteur par sa norme, non nulle
puisque le produit scalaire est défini.

**Rédaction.** D'après Q27, $(J_{0},...,J_{n})$ est une base orthogonale de $E$ ; en particulier $J_{k} /= 0$ pour
tout $k$, donc $\Vert J_{k}\Vert > 0$ car $\langle\cdot,\cdot\rangle$ est défini positif (Q4). La famille

$\Bigl(J\widetilde_{k}\Bigr)_{0\leqslant k\leqslant n}$ avec $J\widetilde_{k} = \frac{J_{k}}{\Vert J_{k}\Vert} = \surd_{\frac{J_{k}}{\langle J_{k},J_{k}\rangle}}$

est alors orthonormale : $\langle J_{k},J_{i}\rangle = 0$ pour $k /= i$ par bilinéarité, et $\Vert J_{k}\Vert = 1$. Étant obtenue à partir
d'une base par multiplica $\widetilde{tio}$ n $\widetilde{d}$ e chaque vecteur par un scalaire no $\widetilde{n n}$ ul, c'est encore une base.

$\Bigl(\frac{J0}{\Vert J0\Vert},..., \frac{Jn}{\Vert Jn\Vert}\Bigr)$ est une base orthonormale de $E,$ obtenue sans calcul par normalisation.

$\square$

**Remarque.** Cette base orthonormale est exactement la base $\mathcal{B} = (P_{0},...,P_{n})$ de la partie C. En
effet $J_{k}$ est de degré $k$ (Q24) et orthogonal à $\mathbb{R}_{k-1}[X]$ (Q26), donc d'après Q13 il existe $\alpha_{k} /= 0$ tel
$\widetilde$
que $J_{k} = \alpha_{k}P_{k}$ ; comme $\Vert J_{k}\Vert = \Vert P_{k}\Vert = 1$, on a $\alpha_{k} = \pm1$. Enfin, en notant $\lambda_{k} > 0$ le coefficient
dom $\widetilde{ina}$ nt de $J_{k}$ (Q24) et $\widetilde{en}$ écrivant $X^{k} = \frac{1}{\lambda_{k}}J_{k} + ($ polynôme de degré $\leqslant k - 1)$, la question Q26

donne $\langle J_{k},X^{k}\rangle = \Vert J_{k}\Vert^{2}/\lambda_{k} > 0$, donc $\langle J_{k},X^{k}\rangle > 0$ : la condition $(ii)$ impose $\alpha_{k} = +1$. Ainsi
$\widetilde$
$J_{k} = P_{k}$ pour tout $k$.
$\widetilde$

**Commentaire du correcteur.** L'énoncé dit « sans faire les calculs » : il ne s'agit donc pas de
calculer $\Vert J_{k}\Vert$ (ce qui est long), mais d'expliquer le procédé et de justifier qu'il est licite, c'est-àdire que $\Vert J_{k}\Vert =/ 0$. La remarque d'identification ci-dessus n'est pas demandée, mais elle justifie
l'affirmation que la partie E se contentera d'admettre.
## Partie E — Le cas particulier $(\alpha,\beta) = (0,0)$

**Remarque** (Statut exact de la famille $(L_{k})$)**.** Pour $\alpha = \beta = 0$ on a $g_{k}(x) = (1 - x)^{k}(1 + x)^{k} =$
$(1 - x^{2})^{k} = (-1)^{k}(x^{2} - 1)^{k}$, donc

$J_{k}(x) = \frac{(-1)^{k}}{2^{k}k!} g_{k}^{(k)}(x) = \frac{(-1)^{k}(-1)^{k}}{2^{k}k!}\bigl[(x^{2} - 1)^{k}\bigr]^{(k)} = \frac{1}{2^{k}k!}\bigl[(X^{2} - 1)^{k}\bigr]^{(k)} = L_{k}(x).$

Les $L_{k}$ de l'énoncé sont donc les polynômes de Jacobi eux-mêmes, c'est-à-dire la base **orthogonale**
de Q27 — et non la base orthonormale de Q28 : par exemple $\Vert L_{0}\Vert^{2} = \Vert1\Vert^{2} = 2 /= 1$ d'après Q8.
Cela ne gêne en rien la suite : les résultats Q14 et Q15 de la partie C, invoqués en Q38 et Q39, ne
reposent que sur l'orthogonalité de la famille et sur l'échelonnement des degrés (cf. la remarque de
Q15), tous deux acquis pour $(L_{k})$ par Q24 et Q27. Les conditions $(i)$ et $(ii)$ sont d'ailleurs satisfaites
par $(L_{k})$ : $(i)$ résulte de $deg L_{k} = k$, et $(ii)$ de $\langle L_{k},X^{k}\rangle = \Vert L_{k}\Vert^{2}/\lambda_{k} > 0$ (remarque de Q28).
### Q29

**Stratégie.** Calcul direct : on développe $(X^{2} - 1)^{k}$ puis on dérive $k$ fois.

**Rédaction.** Pour $k = 0$ : $L_{0} = \frac{1}{2^{0} 0!}(X^{2} - 1)^{0} = 1$.

Pour $k = 1$ : $L_{1} = \frac{1}{2}\bigl[(X^{2} - 1)\bigr]^{\prime} = \frac{1}{2} \cdot 2X = X$.

Pour $k = 2$ : $(X^{2} - 1)^{2} = X^{4} - 2X^{2} + 1$, dont la dérivée seconde est $12X^{2} - 4$, d'où

$L_{2} = \frac{1}{2^{2} 2!}\bigl(12X^{2} - 4\bigr) = \frac{12X^{2} - 4}{8} = \frac{3X^{2} - 1}{2}.$

Pour $k = 3$ : $(X^{2} -1)^{3} = X^{6} -3X^{4} +3X^{2} -1$, dont la dérivée troisième est $120X^{3} -72X$, d'où

$L_{3} = \frac{1}{2^{3} 3!}\bigl(120X^{3} - 72X\bigr) = \frac{120X^{3} - 72X}{48} = \frac{5X^{3} - 3X}{2}.$

$L_{0} = 1, L_{1} = X, L_{2} = \frac{3X^{2} - 1}{2}, L_{3} = \frac{5X^{3} - 3X}{2}$

$\square$

$L_{k}(x)$

$1$

$0.5$

$-1 -0.5 0.5 1 x$
$-0.5$

$-1$

$L_{0} L_{1} L_{2} L_{3}$

Figure 5: Les quatre premiers polynômes de Legendre sur $[-1,1]$. Toutes les courbes restent dans
Qla3b0a)n. de $\vert y\vert \leqslant 1$ (Q37) et passent par $(1,1)$ ; $L_{k}$ possède exactement $k$ racines dans $] - 1,1[$ (Q19 et

**Commentaire du correcteur.** Aucune difficulté, mais le facteur $\frac{1}{2^{k}k!}$ est une source d'erreurs
numériques : $2^{3} \cdot 3! = 48$ et non $24$. Contrôle immédiat et gratuit : $L_{k}(1) = 1$ pour chacun des
quatre polynômes obtenus ( $1$, $1$, $(3 - 1)/2 = 1$, $(5 - 3)/2 = 1$), ce que Q33 démontrera en général.
Second contrôle : la parité de $L_{k}$ est celle de $k$ (Q32), visible sur les quatre expressions.
### Q30

**Stratégie.** Résolution directe ; on compare ensuite au résultat $m = k$ de Q19.

**Rédaction.**

• $L_{1} = X$ : unique racine $0$, simple, et $0 \in] - 1,1[$. Donc $m = 1 = k$.

• $L_{2} = \frac{3X^{2} - 1}{2}$ : $L_{2}(x) = 0 \Leftarrow\Rightarrow x = \frac{1}{3} \Leftarrow\Rightarrow x = \pm\sqrt{3}$. Or $\sqrt{3} \approx 0,577 \in] - 1,1[$ : les deux
$2 1 1$

racines sont simples et dans $] - 1,1[$, donc $m = 2 = k$.

• $L_{3} = \frac{5X^{3} - 3X}{2} = \frac{X(5X^{2} - 3)}{2}$ : racines $0$ et $\pm \frac{3}{5}$. Or $\surd \approx 0,775 \in] - 1,1[$ : les trois
$\sqrt{3/5}$

racines sont simples et dans $] - 1,1[$, donc $m = 3 = k$.

Racines : $\{0\}, \Bigl\{\pm\surd\frac{1}{3}\Bigr\}, \bigl\{0,\pm\surd\frac{3}{5}\bigr\}$ pour $k = 1,2,3,$ et dans les trois cas $m = k.$

La conclusion de Q19 est donc vérifiée sur ces trois cas. $\square$

**Commentaire du correcteur.** L'énoncé demande explicitement de « vérifier la conclusion de la
question 19 » : il ne suffit pas de donner les racines, il faut constat $\surd$ e qu'elles sont toutes réelles,
$\frac{r}{3}$
toutes dans $] - 1,1[$ et au nombre de $k$. Les valeurs numériques $1/ \approx 0,577$ et $\surd3/5 \approx 0,775$
méritent d'être écrites : c'est ce qui prouve l'appartenance à $] - 1,1[$.
### Q31

**Stratégie.** On raisonne uniquement sur la formule de Rodrigues : $(X^{2} - 1)^{k}$ est de degré $2k$, et
dériver $k$ fois abaisse le degré de $k$. Le coefficient dominant se lit sur le seul monôme $X^{2k}$.

**Rédaction.** Soit $k \in \{0,...,n\}$. Le polynôme $(X^{2}-1)^{k}$ est de degré $2k$ et de coefficient dominant
$1$ ; écrivons $(X^{2} - 1)^{k} = X^{2k} + \sum_{r=0}^{2k-1} c_{r}X^{r}$. La dérivation $k$-ième d'un polynôme de degré $d \geqslant k$
produit un polynôme de degré $d - k$ ; appliquée à $X^{2k}$ elle donne

$\bigl(X^{2k}\bigr)^{(k)} = 2k(2k - 1)\cdot\cdot\cdot(2k - k + 1)X^{k} = \frac{(2k)!}{k!}X^{k},$

tandis que les monômes $X^{r}$ avec $r \leqslant 2k - 1$ contribuent en degré au plus $k - 1$ (ou disparaissent si
$r < k$). Donc
$\bigl[(X^{2} - 1)^{k}\bigr]^{(k)} = \frac{(2k)!}{k!}X^{k} + ($ degré $\leqslant k - 1),$

et comme $\frac{(2k)!}{k!} /= 0$,

$deg L_{k} = k$ et le coefficient dominant de $L_{k}$ vaut $\lambda_{k} = \frac{(2k)!}{2^{k} (k!)^{2}} = \frac{1}{2^{k}}\bigl(2kk\bigr)$

$\square$

**Remarque.** On retrouve bien la valeur $\bigl(_{4}$ d $\bigr)$ onnée par Q24 pour $\alpha = \beta = 0 :_{2}\lambda_{k} = B_{k}^{2k}/2_{2}^{k} = \bigl(_{k}^{2k}\bigr)/2^{k}$
d'après Q10. Contrôle sur Q29 : $\lambda_{2} = 2 /4 = 6/4 = 3/2$, coefficient de $X$ dans $(3X - 1)/2$ ; et
$\lambda_{3} = \bigl(_{3}^{6}\bigr)/8 = 20/8 = 5/2$, coefficient de $X^{3}$ dans $(5X^{3} - 3X)/2$.

**Commentaire du correcteur.** L'énoncé interdit d'invoquer la partie C : il faut donc travailler
sur la formule de Rodrigues et non dire « $deg L_{k} = k$ d'après Q11 ». Il faut aussi justifier que les
termes de degré $< 2k$ ne contribuent pas au coefficient de $X^{k}$ après $k$ dérivations, ce qui tient au
fait que la dérivation abaisse le degré d'exactement $1$ tant que le polynôme n'est pas constant.
### Q32

**Stratégie.** $(X^{2} - 1)^{k}$ est pair ; on montre que la dérivée $p$-ième d'un polynôme pair a la parité de
$p$, par récurrence.

**Rédaction.** Soit $Q \in \mathbb{R}[X]$ tel que $Q(-X) = Q(X)$ (polynôme pair). Montrons par récurrence
sur $p \in \mathbb{N}$ que $Q^{(p)}(-X) = (-1)^{p}Q^{(p)}(X)$.

Initialisation. $p = 0$ : c'est l'hypothèse.
memHbérreédditeé.gaSuich $Qe^{(p}a^{)}(-$ p $X$ ou$)$ r $=$ dér $($ i$-$ vé $1$ e$)^{p}Q-^{(}Q^{p)}\left(_{p}X_{+1}\right)$, $(-$ dé $X$ ri$)$ vo(ndsérciveattteionégadl'iuténedecofmonpcotsioéensavpeocly $x$ no $\mapsto$ mia$-$ le $x$ s):, llee

membre de droite $(-1)^{p}Q^{(p+1)}(X)$. Donc $Q^{(p+1)}(-X) = (-1)^{p+1}Q^{(p+1)}(X)$.
$(-1$ A$)_{k}$ p $R$ p $($ li $X$ qu$)$.onEsncdeciviiàsa $Q$ nt $=$ par $(X$ l $a^{2}$ c$-$ on $1$ s$)t^{k}$ a,ntqeui $2_{k}$ e $k$ st$!$ :pair, avec $p = k$ : $\bigl[(X^{2} - 1)^{k}\bigr]^{(k)}$ vérifie $R(-X) =$

$\forall k \in \{0,...,n\}, L_{k}(-X) = (-1)^{k}L_{k}(X) : L_{k}$ a la parité de $k.$

Autrement dit, $L_{k}$ est pair si $k$ est pair, impair si $k$ est impair. $\square$

**Commentaire du correcteur.** La récurrence est indispensable : « dériver change la parité » est
vrai mais doit être écrit une fois, et le signe $-$ issu de la dérivation de $x \mapsto -x$ est exactement ce
qui produit le facteur $(-1)^{p}$. Vérification sur Q29 : $L_{2}$ est pair, $L_{3}$ est impair. Conséquence utile
pour Q39 : $\int_{-1}^{1} tL_{k}(t)^{2}dt = 0$, l'intégrande étant impair.

### Q33

**S** le **t** s **r** t **a** e **t** r **é** m **g** e **i** s **e.** conOtennfaancttoernicseor $($ e $Xu^{2}$ n$-$ fa $1$ c$)t^{k}$ eu $=$ r $\left(xX--11))s^{k}$' $($ a $X$ nn $+$ ule $1$ n$)t^{k}$,eett lu'onnsaeuplpltieqrumeeLseuibrvniitz. : en $x = 1$, tous

**Rédaction.** Écrivons $(X^{2} - 1)^{k} = (X - 1)^{k}(X + 1)^{k}$. La formule de Leibniz donne

$\bigl[(X^{2} - 1)^{k}\bigr]^{(k)} = \sum_{i=0}^{k}\bigl(ki\bigr)\bigl[(X - 1)^{k}\bigr]^{(i)}\bigl[(X + 1)^{k}\bigr]^{(k-i)}.$

Pour $i \in \{0,...,k - 1\}$, $\bigl[(X - 1)^{k}\bigr]^{(i)} = \frac{k!}{(k - i)!}(X - 1)^{k-i}$ avec $k - i \geqslant 1$ : ce polynôme s'annule

en $1$. Pour $i = k$, $\bigl[(X - 1)^{k}\bigr]^{(k)} = k!$. En évaluant en $x = 1$, seul le terme $i = k$ subsiste :

$\bigl[(X^{2} - 1)^{k}\bigr]^{(k)}(1) = \bigl(kk\bigr)k!(1 + 1)^{k} = k!2^{k}.$

Donc $L_{k}(1) = \frac{k!2^{k}}{2^{k}k!} = 1$. D'après Q32, $L_{k}(-1) = (-1)^{k}L_{k}(1)$, d'où

$L_{k}(1) = 1$ et $L_{k}(-1) = (-1)^{k}$

$\square$

**Commentaire du correcteur.** Utiliser la parité (Q32) pour obtenir $L_{k}(-1)$ évite de refaire un
calcul symétrique : c'est la rédaction attendue, et elle demande de citer la question. Le piège du
calcul en $x = 1$ est de croire que seuls les termes de rang élevé s'annulent : c'est bien l'inverse, tous
les termes s'annulent sauf $i = k$, celui où $(X - 1)^{k}$ a été dérivé exactement $k$ fois. Contrôle sur Q29
: $L_{3}(-1) = (-5 + 3)/2 = -1 = (-1)^{3}$.
### Q34

**Stratégie.** Dérivation directe de $g_{k}(x) = (1 - x^{2})^{k}$ et reconnaissance de $g_{k}$ dans le résultat.

**Rédaction.** La fonction $g_{k} : x \mapsto (1-x^{2})^{k}$ est dérivable sur $]-1,1[$ et $g_{k}^{\prime}(x) = k(1-x^{2})^{k-1}\cdot(-2x) =$
$-2kx(1 - x^{2})^{k-1}$ pour $k \geqslant 1$. Donc

$(1 - x^{2})g_{k}^{\prime}(x) = -2kx(1 - x^{2})^{k} = -2kxg_{k}(x).$

Pour $k = 0$, $g_{0} = 1$ et $g_{0}^{\prime} = 0$ : l'égalité $(1 - x^{2})g_{0}^{\prime}(x) = 0 = -2 \cdot 0 \cdot xg_{0}(x)$ est encore vraie. D'où,
pour tout $k \in \{0,...,n\}$,

$\forall x \in] - 1,1[, (1 - x^{2})g_{k}^{\prime}(x) = -2kxg_{k}(x)$

$\square$

**Commentaire du correcteur.** Question de mise en route ; le seul point à surveiller est le cas
$k = 0$, où la formule $g_{k}^{\prime} = -2kx(1-x^{2})^{k-1}$ ferait apparaître $(1-x^{2})^{-1}$ — inoffensif ici car multiplié
par $k = 0$, mais qu'il vaut mieux traiter à part. Le multiplier par $(1 - x^{2})$ plutôt que d'écrire $g_{k}^{\prime}/g_{k}$
est essentiel : on obtient ainsi une relation **polynomiale**, seule forme dérivable $k + 1$ fois par Leibniz
à la question suivante.

### Q35

**Stratégie.** On dérive $k+1$ fois la relation de Q34 par la formule de Leibniz. Les facteurs $1-x^{2}$ et
$x$ étant polynomiaux de degrés $2$ et $1$, seuls trois (resp. deux) termes subsistent dans chaque somme.
$(k) k$
On reconnaît alors $g_{k} = 2 k!L_{k}$.

**Rédaction.** Soit $k \in \{0,...,n\}$ et $u = g_{k}$, de classe $\mathcal{C}^{\infty}$ sur $]-1,1[$. D'après Q34, $(1-x^{2})u^{\prime}(x)+$
$2kxu(x) = 0$ sur $] - 1,1[$. Dérivons $k + 1$ fois.
Premier terme. La formule de Leibniz appliquée au produit $(1 - x^{2}) \cdot u^{\prime}$ donne

$\bigl[(1 - x^{2})u^{\prime}\bigr]^{(k+1)} = \sum_{j=0}^{k+1}\bigl(k +j 1\bigr)\bigl(1 - x^{2}\bigr)^{(j)}u^{(k+2-j)}.$

Comme $(1 - x^{2})^{(j)} = 0$ pour $j \geqslant 3$, avec $(1 - x^{2})^{\prime} = -2x$ et $(1 - x^{2})^{\prime\prime} = -2$, il reste

$\bigl[(1 - x^{2})u^{\prime}\bigr]^{(k+1)} = (1 - x^{2})u^{(k+2)} - 2(k + 1)xu^{(k+1)} - 2\bigl(k +2 1\bigr)u^{(k)}$

$= (1 - x^{2})u^{(k+2)} - 2(k + 1)xu^{(k+1)} - k(k + 1)u^{(k)},$

puisque $2\bigl(_{2}^{k+1}\bigr) = k(k + 1)$.

Second terme. De même, $x^{(j)} = 0$ pour $j \geqslant 2$, donc

$\bigl[2kxu\bigr]^{(k+1)} = 2k\Bigl(xu^{(k+1)} + (k + 1)u^{(k)}\Bigr).$

Somme. En additionnant et en regroupant,

$(1 - x^{2})u^{(k+2)} + \bigl( - 2(k + 1) + 2k\bigr)xu^{(k+1)} + \bigl( - k(k + 1) + 2k(k + 1)\bigr)u^{(k)} = 0,$

c'est-à-dire $\prime_{\prime} \prime$
$(1 - x^{2})\bigl(u^{(k)}\bigr) - 2x\bigl(u^{(k)}\bigr) + k(k + 1)u^{(k)} = 0.$

Or $L_{k} = \frac{(-1)^{k}}{2^{k}k!} g_{k}$ d'après la remarque liminaire de cette partie (pour $\alpha = \beta = 0$, $J_{k} = L_{k}$), soit
$(k)$

$u^{(k)} = (-1)^{k}2^{k}k!L_{k}$ : en divisant la relation ci-dessus par la constante non nulle $(-1)^{k}2^{k}k!$, on
obtient
$2 \prime\prime \prime$
$\frac{\forall x \in] - 1,1[, (1 - x )L_{k}(x) - 2xL_{k}(x) + k(k + 1)L_{k}(x) = 0}{ution sur ] - 1,1[ de l'équation différentielle proposée.}$

$L_{k}$ est donc sol $\square$

**Commentaire du correcteur.** Il faut dériver $k + 1$ fois (et non $k$) : c'est ce décalage qui fait
apparaître $u^{(k+2)}$, $u^{(k+1)}$ et $u^{(k)}$, donc $L_{k}^{\prime\prime}$, $L_{k}^{\prime}$ et $L_{k}$. Les deux coefficients binomiaux à ne pas rater
sont $\bigl(_{1}^{k+1}\bigr) = k +1$ et $2\bigl(_{2}^{k+1}\bigr) = k(k +1)$ : c'est d $e_{(k}l_{)}$ eur com $b_{k}$ in $a_{k}$ ison avec le second terme que sortent

exactement $-2x$ et $+k(k + 1)$. Enfin le lien $g_{k} = (-1) 2 k!L_{k}$ doit être écrit : sans lui, on a
$(k) 2 \prime$
démontré une équation sur $g_{k}$ , pas sur $L_{k}$. Contrôle sur $k = 2$ : $L_{2} = (3x - 1)/2$, $L_{2} = 3x$,
$L_{2}^{\prime\prime} = 3$, et $(1 - x^{2}) \cdot 3 - 2x \cdot 3x + 6 \cdot \frac{3x^{2}-1}{2} = 3 - 3x^{2} - 6x^{2} + 9x^{2} - 3 = 0$.
### Q36

**Stratégie.** On dérive $f_{k}$, puis on élimine $L_{k}^{\prime\prime}$ grâce à l'équation différentielle de Q35 : les termes
en $L_{k}L_{k}^{\prime}$ se compensent exactement et il ne reste qu'un terme de signe constant sur $[0,1]$.

**Rédaction.** La fonction $f_{k}$ n'est définie que pour $k \geqslant 1$ (le dénominateur $k(k + 1)$ s'annule pour
$k = 0$) ; on suppose donc $k \in \{1,...,n\}$. Comme $L_{k}$ est polynomiale, $f_{k}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, et
pour $x \in [0,1]$ :
$f_{k}^{\prime}(x) = 2L_{k}(x)L_{k}^{\prime}(x) + \frac{1}{k(k + 1)}\Bigl( - 2xL_{k}^{\prime}(x)^{2} + 2(1 - x^{2})L_{k}^{\prime}(x)L_{k}^{\prime\prime}(x)\Bigr)$

$= 2L_{k}L_{k}^{\prime} + \frac{2L_{k}}{k(k + 1)}^{\prime}\Bigl[(1 - x^{2})L_{k}^{\prime\prime} - xL_{k}^{\prime}\Bigr].$

D'après Q35, valable sur $] - 1,1[$ et donc, par continuité des deux membres (ce sont des fonctions
polynomiales), sur $[-1,1]$ tout entier :
$(1 - x^{2})L_{k}^{\prime\prime}(x) = 2xL_{k}^{\prime}(x) - k(k + 1)L_{k}(x),$

d'où $(1 - x^{2})L_{k}^{\prime\prime} - xL_{k}^{\prime} = xL_{k}^{\prime} - k(k + 1)L_{k}$. En reportant :

$f_{k}^{\prime}(x) = 2L_{k}L_{k}^{\prime} + \frac{2L_{k}}{k(k + 1)}^{\prime}\Bigl(xL_{k}^{\prime} - k(k + 1)L_{k}\Bigr) = 2L_{k}L_{k}^{\prime} + \frac{2xL_{k}(x)}{k(k + 1)}^{\prime 2} - 2L_{k}^{\prime}L_{k} = \frac{2x}{k(k + 1)} L_{k}^{\prime}(x)^{2}.$

Or $k(k + 1) > 0$ et, pour $x \in [0,1]$, $x \geqslant 0$ : donc $f^{\prime}(x) \geqslant 0$.
$\frac{k}{\prime \prime 2}$
$f_{k}(x) = \frac{2x}{k(k + 1)}L_{k}(x) \geqslant 0$ sur $[0,1] : f_{k}$ est croissante sur $[0,1].$

$\square$

**Remarque.** Le cas $k = 0$ est exclu par la définition même de $f_{k}$ ; la majoration de Q37 y est
immédiate puisque $L_{0} = 1$.

**Commentaire du correcteur.** Tout repose sur la substitution de $(1-x^{2})L_{k}^{\prime\prime}$ par $2xL_{k}^{\prime}-k(k+1)L_{k}$
: sans elle, $f_{k}^{\prime}$ garde un terme en $L_{k}^{\prime\prime}$ dont le signe est inconnu. Il faut aussi noter que l'équation de
Q35 a été établie sur l'intervalle ouvert $]-1,1[$ alors que $f_{k}$ est étudiée sur $[0,1]$, borne $1$ comprise :
l'extension par continuité (égalité de deux fonctions polynomiales sur un intervalle non trivial) doit
être mentionnée, faute de quoi la croissance ne serait établie que sur $[0,1[$ — ce qui suffit d'ailleurs
pour Q37, mais mieux vaut être net. Enfin, on conclut à la croissance au sens large : $f_{k}^{\prime}$ s'annule en
$0$ et aux racines de $L_{k}^{\prime}$.
### Q37

**Stratégie.** La croissance de $f_{k}$ donne $f_{k}(x) \leqslant f_{k}(1)$, et $f_{k}(1)$ se calcule grâce à Q33 : le terme
en $L_{k}^{\prime}$ y est annulé par le facteur $1 - x^{2}$. On conclut par minoration de $f_{k}$ par $L_{k}^{2}$, puis on étend à
$[-1,0]$ par parité.

**Rédaction.** Le cas $k = 0$ est immédia $t_{2}$ : $L_{0} = 1$ et $\vert L_{0}(x)\vert = 1 \leqslant 1$. Supposons $k \geqslant 1$.
Sur $[0,1]$. Pour $x \in [0,1]$, on a $1 - x \geqslant 0$ et $k(k + 1) > 0$, donc

$L_{k}(x)^{2} \leqslant L_{k}(x)^{2} + \frac{1 - x^{2}}{k(k + 1)}L_{k}^{\prime}(x)^{2} = f_{k}(x).$

D'après Q36, $f_{k}$ est croissante sur $[0,1]$, donc $f_{k}(x) \leqslant f_{k}(1)$. Or, d'après Q33,

$f_{k}(1) = L_{k}(1)^{2} + \frac{1 - 1^{2}}{k(k + 1)}L_{k}^{\prime}(1)^{2} = 1^{2} + 0 = 1.$

Donc $L_{k}(x)^{2} \leqslant 1$, c'est-à-dire $\vert L_{k}(x)\vert \leqslant 1$ pour tout $x \in [0,1]$. $k$

$\vert L ($ S$-$ u $x$ r$)[\vert-\leqslant1,10$.$]$. Soit $x \in [-1,0]$ ; alors $-x \in [0,1]$ et, d'après Q32, $\vert L_{k}(x)\vert = \vert(-1) L_{k}(-x)\vert =$
$k$
$\forall k \in \{0,...,n\}, \forall x \in [-1,1], \vert L_{k}(x)\vert \leqslant 1$
$\square$

**Commentaire du correcteur.** La chaîne d'inégalités doit être écrite dans le bon ordre : $L_{k}^{2} \leqslant$
$f_{k} \leqslant f_{k}(1) = 1$. Deux erreurs guettent. D'abord oublier que la minoration $L_{k}^{2} \leqslant f_{k}$ n'est vraie que
là où $1 - x^{2} \geqslant 0$, c'est-à-dire sur $[-1,1]$ — ailleurs le second terme est négatif. Ensuite négliger
l'extension à $[-1,0]$ : la croissance de $f_{k}$ n'a été établie que sur $[0,1]$, et c'est la parité de $L_{k}$ (Q32)
qui permet de conclure sur l'autre moitié ; sans elle la question n'est traitée qu'à moitié. Le graphe
dvaeleQu2r9 $1$ ialluuxsterxetlraémmitaéjso.ration : les quatre courbes restent dans la bande $\vert y\vert \leqslant 1$ et atteignent la
### Q38

**Stratégie.** D'après Q14, $a_{k}$ est le quotient des coefficients dominants de $L_{k+1}$ et $L_{k}$, tous deux
calculés en Q31.

**Rédaction.** Soit $k \in \{1,...,n - 1\}$. La famille $(L_{j})$ joue le rôle de la famille $(P_{j})$ de la partie C
(cf. la remarque liminaire de cette partie). D'après Q14, $a_{k} = \frac{\lambda_{k+1}}{\lambda_{k}}$ où $\lambda_{j} = \frac{(2j)!}{2^{j}(j!)^{2}}$ est le coefficient

dominant de $L_{j}$ (Q31). Donc

$a_{k} = \frac{(2k + 2)!}{k+1\bigl( \bigr)^{2}} \cdot \frac{2^{k}(k!)^{2}}{(2k)!} = \frac{(2k + 2)(2k + 1)}{2} \cdot \frac{(k!)^{2}}{\bigl( \bigr)^{2}} = \frac{2(k + 1)(2k + 1)}{2(k + 1)^{2}},$

$2 (k + 1)! (k + 1)!$

d'où
$a_{k} = \frac{2k + 1}{k + 1}$

$\square$

**Commentaire du correcteur.** Le calcul se mène en simplifiant successivement $\frac{(2k + 2)!}{(2k)!} = (2k+$

$2)(2k + 1)$, $\frac{2^{k}}{2^{k+1}} = \frac{1}{2}$ et $\frac{(k!)^{2}}{((k + 1)!)^{2}} = \frac{1}{(k + 1)^{2}}$ : écrire ces trois quotients séparément évite l'erreur

classique consistant à perdre un facteur $2$. Contrôle sur $k = 1$ : $a_{1} = 3/2$, et de fait $L_{2} = \frac{3}{2}X \cdot X - \frac{1}{2}$
tandis que $L_{2} - \frac{3}{2}XL_{1} = -\frac{1}{2}$ est bien de degré $\leqslant 1$.
### Q39

**Stratégie.** On part de la relation à trois termes de Q15 avec $a_{k}$ donné par Q38, puis on identifie
$b_{k}$ et $c_{k}$ : $b_{k}$ par un argument de parité, $c_{k}$ en évaluant en $x = 1$ à l'aide de Q33.

**Rédaction.** Soit $k \in \{1,...,n - 1\}$. D'après Q15 appliqué à la famille orthogonale échelonnée
$(L_{j})$ (remarque de Q15 et remarque liminaire de la partie E), il existe $(b_{k},c_{k}) \in \mathbb{R}^{2}$ tel que

$L_{k+1} = (a_{k}X + b_{k})L_{k} + c_{k}L_{k-1}, a_{k} = \frac{2k + 1}{k + 1}$ (Q38)$.$

Calcul de $b_{k}$. Posons $R = L_{k+1} - a_{k}XL_{k} = b_{k}L_{k} + c_{k}L_{k-1}$. Comme $\langle L_{k},L_{k-1}\rangle = 0$ (Q27), on a
$\langle R,L_{k}\rangle = b_{k}\Vert L_{k}\Vert^{2}$. Or

$\langle R,L_{k}\rangle = \langle L_{k+1},L_{k}\rangle-a_{k}\langle XL_{k},L_{k}\rangle = -a_{k} \int_{-1}^{1} tL_{k}(t)^{2}dt = 0,$

$\{_{=0} \}_{(Q}\{_{27)}\}$

car $t \mapsto tL_{k}(t)^{2}$ est impaire (Q32 donne $L_{k}(-t)^{2} = L_{k}(t)^{2}$) et intégrée sur le segment symétrique
$[-1,1]$. Comme $\Vert L_{k}\Vert^{2} > 0$, il vient $b_{k} = 0$.

Calcul de $c_{k}$. Évaluons la relation en $x = 1$. D'après Q33, $L_{j}(1) = 1$ pour tout $j$, donc
$1 = \bigl(\frac{2k + 1}{k + 1} \cdot 1 + 0\bigr) \cdot 1 + c_{k} \cdot 1 =\Rightarrow c_{k} = 1 - \frac{2k + 1}{k + 1} = \frac{k + 1 - 2k - 1}{k + 1} = -\frac{k}{k + 1}.$

Conclusion.
$\forall k \in \{1,...,n - 1\}, L_{k+1} = \frac{2k + 1}{k + 1} X L_{k} - \frac{k}{k + 1} L_{k-1}$

$\square$
**Remarque.** Vérification sur $k = 1$ : la formule donne $L_{2} = \frac{3}{2}XL_{1} - \frac{1}{2}L_{0} = \frac{3}{2}X^{2} - \frac{1}{2} = \frac{3X^{2}-1}{3 2}$,
conforme à Q29. Sur $k = 2$ : $L_{3} = \frac{5}{3}XL_{2} - \frac{2}{3}L_{1} = \frac{5}{3} \cdot \frac{3X^{3}-X}{2} - \frac{2}{3}X = \frac{5X^{3}}{2} - \frac{5X}{6} - \frac{2X}{3} = \frac{5X -3X}{2}$,
conforme également. La relation vaut aussi pour $k = 0$ avec la convention $0 \cdot L_{-1} = 0$ : elle se lit
$L_{1} = XL_{0}$, c'est-à-dire $X = X$.

**Commentaire du correcteur.** La nullité de $b_{k}$ est le point de la question ; la démontrer par
parité est plus rapide et plus sûr que par un calcul de $\langle XL_{k},L_{k}\rangle$ explicite. On peut aussi l'obtenir
en comparant les parités des trois termes de la relation ( $L_{k+1}$, $XL_{k}$ et $L_{k-1}$ ont toutes la parité
de $k + 1$, tandis que $b_{k}L_{k}$ a celle de $k$), ce qui force $b_{k}L_{k} = 0$. Pour $c_{k}$, l'évaluation en $x = 1$ est
immédiate grâce à Q33 : chercher $c_{k}$ par un produit scalaire est un détour coûteux. Attention enfin
à ne pas appliquer Q15 sans dire pourquoi elle vaut pour la famille $(L_{j})$, qui est orthogonale mais
non normée.
### Q40

**S** gsué **t** op **r** mé **a** r **t** éi **é** et **g** urir **i** q **e** eu**.** dee;sLoa $r$ ntmceolasnjocqlruuaetti $($ po $a$ nar $ru_{k}$ cn$)$ oimefosptrambraeoirsn $\vert$ o $L$ é $n^{k}$ e,. $(x$ ou$)\vert$ d $\leqslant$ irec $1$ tedmeenQt3p7arrelnaddélafinsiétiroien ddoumrainyéoen pcoamr muneebsoérrniee

$k$

**Rédaction.** Fixons $x \in [-1,1]$ et notons $R_{x}$ le rayon de convergence de la série entière
$\sum_{k\geqslant0}$ tout $kL\in_{k}(\mathbb{N}x$.$)t^{k}$. D'après Q37 (étendue à tout $k \in \mathbb{N}$ comme l'autorise l'énoncé), $\vert L_{k}(x)\vert \leqslant 1$ pour

qrauyeoSn $($ o $a$ idt $r$ e $r_{k}$ c$)\in$ oens $[$ vt $0$ e$,$ br $1$ go $[$ er.nncéAeel,ocoronsm $\vert$ om $Lb^{k}$ et $($ ie $x$ bn$)$ ot $rr^{k}$ n $R\vert$ e $\leqslant$ s $\geqslant$ u $r$ p $r^{k}$ érp $\leqslant$ ieouu $1$ rre:tdoluaantss $r$ u $[$ i $<0$ te$,1+\bigl($, $\infty Ld^{k}$ o$]($ n $x$ dc$)$ e $r^{k}$ l' $\bigr)e^{k}$ nseesmtbbloerdneése.réPelasrpdoésfiitniiftsio $r$ ntdelus

$k x$
$R_{x} \geqslant 1$

En particulier, pour tout $t \in]-1,1[$, la série $\sum_{k} L_{k}(x)t^{k}$ converge absolument (elle est dominée par
la série géométrique convergente $\sum\vert t\vert^{k}$) et $S(t) = \sum_{k=0}^{+\infty} L_{k}(x)t^{k}$ est bien définie. $\square$

**Commentaire du correcteur.** Il faut citer Q37, et signaler qu'on l'utilise pour tout $k \in \mathbb{N}$ —
ce que l'énoncé autorise explicitement en prolongeant la définition des $L_{k}$. La conclusion correcte
est $R \geqslant 1$ et non $R = 1$ : la question ne demande qu'une minoration, et affirmer l'égalité exigerait
un travail supplémentaire (pour $x = 1$, $S(t) = \sum^{k}t$ a pour rayon exactement $1$, mais ce n'est pas
demandé). Enfin, on prendra garde à ce que $x$ est ici un paramètre et $t$ la variable de la série : le
rayon dépend a priori de $x$.
### Q41

**Stratégie.** On dérive $S$ terme à terme (licite à l'intérieur du disque de convergence), on écrit $S^{\prime}$
comme $\sum(k+1)L_{k+1}t^{k}$, et on y injecte la relation de récurrence de Q39. Les trois sommes obtenues
se ré-expriment en fonction de $S$ et $S^{\prime}$ par des décalages d'indice.

**Rédaction.** Fixons $x \in [-1,1]$. D'après Q40, $R_{x} \geqslant 1$, donc la somme $S$ d'une série entière est de
classe $\mathcal{C}^{\infty}$ sur $] - R_{x},R_{x}[\supset] - 1,1[$ et sa dérivée s'obtient par dérivation terme à terme :

$\forall t \in] - 1,1[, S^{\prime}(t) = \sum_{k=1}^{+\infty}kL_{k}(x)t^{k-1} = \sum_{k=0}^{+\infty}(k + 1)L_{k+1}(x)t^{k},$

toutes ces séries ayant le même rayon $R_{x} \geqslant 1$.

La relation de Q39, écrite sous la forme

$(k + 1)L_{k+1}(x) = (2k + 1)xL_{k}(x) - k L_{k-1}(x),$

est valable pour tout $k \geqslant 1$, et aussi pour $k = 0$ où elle se réduit à $L_{1}(x) = xL_{0}(x)$, vraie puisque
$L_{1} = X$ et $L_{0} = 1$ (le terme $kL_{k-1}$ étant nul). Donc, pour $t \in] - 1,1[$,

$S^{\prime}(t) = \sum_{k=0}^{+\infty}\Bigl[(2k + 1)xL_{k}(x) - kL_{k-1}(x)\Bigr]t^{k} = 2x\sum_{k=0}^{+\infty}kL_{k}(x)t^{k} + x\sum_{k=0}^{+\infty}L_{k}(x)t^{k} - \sum_{k=1}^{+\infty}kL_{k-1}(x)t^{k},$

la décomposition étant licite car les trois séries convergent absolument sur $] - 1,1[$ (elles ont toutes
un rayon $\geqslant R_{x} \geqslant 1$, la multiplication par $k$ ne modifiant pas le rayon).

Or :
$\sum_{k=0}^{+\infty}kL_{k}(x)t^{k} = t\sum_{k=1}^{+\infty}kL_{k}(x)t^{k-1} = tS^{\prime}(t), \sum_{k=0}^{+\infty}L_{k}(x)t^{k} = S(t),$

et, par le changement d'indice $j = k - 1$,

$\sum_{k=1}^{+\infty}kL_{k-1}(x)t^{k} = \sum_{j=0}^{+\infty}(j + 1)L_{j}(x)t^{j+1} = t\left[\left[\sum_{j=1}^{+\infty}jL_{j}(x)t^{j} + \sum_{j=0}^{+\infty}L_{j}(x)t^{j}\right]\right] = t\bigl[tS^{\prime}(t) + S(t)\bigr].$

En reportant :
$S^{\prime}(t) = 2xtS^{\prime}(t) + xS(t) - t^{2}S^{\prime}(t) - tS(t),$

soit, en regroupant,

$\forall t \in] - 1,1[, (1 - 2tx + t^{2})S^{\prime}(t) + (t - x)S(t) = 0$

$\square$

**Commentaire du correcteur.** Trois justifications sont indispensables et aucune ne peut être
passée sous silence : la dérivation terme à terme (théorème sur la régularité de la somme d'une série
entière sur l'intervalle ouvert de convergence), la validité de la relation de Q39 au rang $k = 0$ (sans
quoi la somme ne peut pas commencer à $k = 0$), et la séparation en trois séries, qui suppose leur
convergence individuelle. Le changement d'indice $j = k - 1$ est l'étape où les erreurs de bornes se
produisent : on vérifiera sur le terme constant que l'identité obtenue est cohérente ( $t = 0$ donne
$S^{\prime}(0) = xS(0)$, soit $L_{1}(x) = x$, ce qui est exact).
### Q42

**Stratégie.** L'équation de Q41 est une équation différentielle linéaire d $\surd$ u premier ordre en $S$. Plutôt
que de la résoudre formellement, on montre que la fonction $t \mapsto S(t) 1 - 2tx + t^{2}$ est de dérivée
nulle, donc constante, et l'on identifie la constante en $t = 0$. Cela évite toute discussion sur la
primitive d'un logarithme et impose seulement de vérifier que le trinôme reste strictement positif.

**Rédaction.** Fixons $x \in [-1,1]$ et posons $\varphi(t) = 1 - 2tx + t^{2}$ pour $t \in] - 1,1[$.
Positivité de $\varphi$. Le discriminant du trinôme $t \mapsto t^{2} - 2xt + 1$ vaut $4x^{2} - 4 = 4(x^{2} - 1) \leqslant 0$
puisque $\vert x\vert \leqslant 1$.

• S $\varphi$ i $>\vert x0\vert <$ sur $1$, $\mathbb{R}$ le. discriminant est strictement négatif : $\varphi$ ne s'annule pas et, comme $\varphi(0) = 1 > 0$,

• Si $x = 1$, $\varphi(t) = (t - 1)^{2} > 0$ pour $t /= 1$, donc en particulier sur $] - 1,1[$.

• Si $x = -1$, $\varphi(t) = (t + 1)^{2} > 0$ pour $t /= -1$, donc sur $] - 1,1[$.

Dans tous les cas, $\varphi(t) > 0$ pour tout $t \in]-1,1[$, et $\surd\varphi$ est dérivable sur $]-1,1[$ avec $\bigl(\surd\varphi\bigr)^{\prime} = \frac{\varphi^{\prime}}{2 \varphi}\surd$

et $\varphi^{\prime}(t) = 2t - 2x = 2(t - x)$.

$\sqrt{\varphi(t)}$
Une fonction constante. Posons $H(t) = S(t)$ sur $] - 1,1[$. La fonction $S$ est dérivable
$\surd$
(Q41) et $\varphi$ aussi, donc $H$ l'est et

$H^{\prime}(t) = S^{\prime}(t)\sqrt{\varphi(t)} + S(t)\frac{\varphi^{\prime}}{2}\sqrt{\surd}_{\frac{(t)}{\varphi(t)}}= \frac{1}{\varphi(t)}\Bigl[S^{\prime}(t)\varphi(t) + (t - x)S(t)\Bigr] = 0$

d'après Q41. Comme $] - 1,1[$ est un intervalle, $H$ est constante sur $] - 1,1[$.
$\sqrt{\varphi(0)} k$
Identification de la constante. $= S(0) = S(0)$, et $S(0) = \sum_{k\geqslant0} L_{k}(x) \cdot 0 = L_{0}(x) =$
$\frac{H(0)}{\varphi(t)}$
$1$. Donc $H \equiv 1$, c'est-à-dire $S(t)\surd = 1$, soit

$\forall x \in [-1,1], \forall t \in] - 1,1[, \sum_{k=0}^{+\infty}L_{k}(x)t^{k} = \surd_{\frac{1}{1 - 2tx + t^{2}}}$

$\square$
**Remarque** (Contrôles)**.** Pour $x = 1$ : $L_{k}(1) = 1$ (Q33) donne $\sum_{k} t^{k} = \frac{1}{1 - t}$, et le membre de

droite vaut $\frac{1}{(1 - t)^{2}} = \frac{1}{1 - t}$ car $1-t > 0$ sur $]-1,1[$ : cohérent. Pour $x = -1$ : $L_{k}(-1) = (-1)^{k}$
$\surd$
donne $\sum_{k}(-t)^{k} = \frac{1}{1 + t}$, et le membre de droite vaut $\frac{1}{(1 + t)^{2}} = \frac{1}{1 + t}$ : cohérent également.
$\surd$
Enfin, pour $x = 0$, le développement en série entière de $(1+t^{2})^{-1/2}$ ne comporte que des puissances
paires de $t$, ce qui redonne $L_{k}(0) = 0$ pour $k$ impair, conforme à Q32.

$S(t) = (1 - 2tx + t^{2})^{-1/2}$, $x = 1_{2}$
$2 1 k$
somme partielle $\sum_{k=0}^{3} L_{k}(_{2})t$

$1$

$0$
$-1 -0.8 -0.6 -0.4 -0.2 0 0.2 0.4 0.6 0.8 1$
$t$

Figure 6: La fonction génératrice des polynômes de Legendre pour $x = \frac{1}{2}$, comparée à la somme
partielle d'ordre $3$ construite avec $L_{0}(\frac{1}{2}) = 1$, $L_{1}(\frac{1}{2}) = \frac{1}{2}$, $L_{2}(\frac{1}{2}) = -\frac{1}{8}$ et $L_{3}(\frac{1}{2}) = -\frac{7}{16}$ (valeurs
issues de Q29). L'écart entre les deux courbes se creuse au voisinage de $t = -1$, où la convergence
de la série est la plus lente.

**Commentaire du correcteur.** La méthode « je résous $S^{\prime}/S = -\varphi^{\prime}/(2\varphi)$ donc $S = C\varphi^{-1/2}$ » est
$\surd$
correcte mais suppose $S$ non nulle pour diviser par elle : le passage par $H = S \varphi$ évite entièrement
cette discussion et ne coûte pas une ligne de plus. Deux vérifications sont attendues et souvent
oubliées : que $1 - 2tx + t^{2} > 0$ sur $] - 1,1[$ — il faut traiter à part les cas $x = \pm1$, où le trinôme
s'annule, mais en dehors de l'intervalle considéré — et que la constante vaut $1$, ce qui demande
d'évaluer $S(0) = L_{0}(x) = 1$. Enfin, la conclusion doit être écrite avec la racine au dénominateur,
comme le demande l'énoncé, et non sous la forme $S^{2}\varphi = 1$ qui laisserait une ambiguïté de signe.
## Bilan

Le problème dessine, en deux mouvements, le portrait complet d'une famille de polynômes
orthogonaux. Le premier mouvement est abstrait (partie C) : à partir de la seule donnée d'une
base orthonormale échelonnée en degré, on obtient le degré, l'orthogonalité à $\mathbb{R}_{k-1}[X]$, la relation
à trois termes $P_{k+1} = (a_{k}X + b_{k})P_{k} + c_{k}P_{k-1}$, et le fait que toutes les racines sont réelles, simples
et dans l'intervalle d'orthogonalité — ce dernier point par un pur argument de signe. Le second
mouvement est explicite (parties D et E) : la formule de Rodrigues $J_{k} = \frac{(-1)^{k}}{2^{k}k!}w^{-1}(w \rho^{k})^{(k)}$ fournit
ces polynômes, l'orthogonalité se lisant alors comme $k$ intégrations par parties dont les termes de
bord s'annulent grâce à l'élévation des exposants du poids.
Trois techniques structurent la copie et méritent d'être retenues : la comparaison aux intégrales
de Riemann pour l'intégrabilité aux bornes singulières ; la formule de Leibniz appliquée à un produit
dont un facteur est polynomial, qui tronque la somme à deux ou trois termes (Q35) ; et l'usage d'une
équation différentielle pour éliminer une dérivée seconde d'un calcul de signe (Q36) ou pour identifier
une somme de série entière (Q41–Q42).
