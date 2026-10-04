# Copie — Mathématiques 2

Concours Centrale-Supélec, session 2026 — filière PC
Une introduction aux distributions, jusqu'au théorème d'unicité de Cantor

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul sujet et du programme officiel
de mathématiques de la filière PC (millésime 2021) : c'est une copie IA, pas un corrigé du jury.
Aucune statistique, aucune attente et aucune citation ne sont attribuées à un rapport. Les blocs «
Commentaire du correcteur » signalent les pièges intrinsèques de chaque question — hypothèses à
vérifier, cas dégénérés, erreurs de calcul classiques.

**Thème et fil directeur.** Le sujet construit, en quatre heures et à la main, la théorie élémentaire
des distributions sur $\mathbb{R}$. La partie A fabrique la brique de base : une fonction $\mathcal{C}^{\infty}$ non nulle à support
borné, obtenue à partir de $x \mapsto e^{-1/x}$, puis une approximation de l'unité $\rho_{\epsilon}$. La partie B définit
les distributions comme les formes linéaires sur $\mathcal{D}(\mathbb{R})$ localement contrôlées par un nombre fini de
dérivées de la fonction test, et en donne trois exemples : la masse de Dirac $\delta_{a}$, la distribution $T_{f}$
associée à une fonction, et la valeur principale $V$ de $1/x$. La partie C dérive les distributions —
toute distribution est dérivable, et la dérivée de l'échelon de Heaviside est $\delta_{0}$ — puis identifie les
distributions de dérivée nulle. La partie D définit la convergence des suites de distributions. La
partie E récolte : le théorème d'unicité de Cantor (1870), selon lequel une série trigonométrique qui
converge en tout point vers $0$ est la série nulle.
Le fil directeur tient en une phrase : on transfère à un objet peu régulier les opérations qu'il ne
supporte pas, en les faisant porter par une fonction test très régulière. Toute la partie C n'est que
cette bascule appliquée à la dérivation, via une intégration par parties ; la partie E n'est que cette
bascule appliquée deux fois à une série qu'on ne peut pas dériver terme à terme.

**Note de lecture.** Le sujet est très fortement chaîné : ce n'est pas un sujet où l'on peut piocher.
La question **Q7** (b) sert à démontrer **Q11**, qui sert à **Q19**, qui sert à **Q20**, qui est le pivot de **Q31**
; la question **Q12** est écrite uniquement pour **Q13** ; **Q15** est réutilisée dans toutes les questions de
la partie C ; **Q28** (le lemme de Cantor–Lebesgue) est ce qui rend **Q30** possible, et **Q29** est ce qui
clôt **Q34**. La bonne stratégie de lecture est donc de traiter les parties dans l'ordre en soignant les
quelques résultats qui servent de charnières ( **Q7**, **Q11**, **Q15**, **Q18**, **Q20**, **Q29**), quitte à admettre
une question intermédiaire pour continuer : une question admise proprement, réutilisée correctement,
vaut mieux qu'un abandon.
Trois points techniques reviennent d'un bout à l'autre et méritent d'être installés une fois pour
toutes :
• toute $\varphi \in \mathcal{D}(\mathbb{R})$ est nulle hors d'un segment $[-A,A]$, donc toutes les intégrales sur $\mathbb{R}$ qui
apparaissent sont en réalité des intégrales sur $[-A,A]$ : c'est ce qui règle, à chaque fois, la question
de l'existence ;
• toutes les dérivées $\varphi^{(i)}$ sont continues à support borné, donc bornées : les quantités $\Vert\varphi^{(i)}\Vert_{\infty}$ sont
bien définies et finies ;
• si $\varphi$ est nulle hors de $[-A,A]$, alors $\varphi(\pm A) = \varphi^{\prime}(\pm A) = 0$ : tous les crochets d'intégration par
parties s'annulent.

## Partie A — Construction d'une fonction test
### Q1

**Stratégie.** $\mathbb{R}^{\ast}$ est la réunion des deux ouverts disjoints $]-\infty,0[$ et $]0,+\infty[$, sur chacun desquels $\varphi$
est donnée par une formule explicite. Le caractère $\mathcal{C}^{\infty}$ étant une propriété locale, il suffit de traiter
chaque ouvert séparément.

**Rédaction.** Sur $]0,+\infty[$, la fonction $x \mapsto -1/x$ est de classe $\mathcal{C}^{\infty}$ (quotient de fonctions
polynomiales dont le dénominateur ne s'annule pas sur cet intervalle), et $exp$ est de classe $\mathcal{C}^{\infty}$ sur
$\mathbb{R}$ ; par composition, $\varphi : x \mapsto e^{-1/x}$ est de classe $\mathcal{C}^{\infty}$ sur $]0,+\infty[$.

Sur $] - \infty,0[$, $\varphi$ est la fonction nulle, donc de classe $\mathcal{C}^{\infty}$.
Ces deux intervalles sont ouverts et leur réunion est $\mathbb{R}^{\ast}$ ; comme le caractère $\mathcal{C}^{\infty}$ en un point ne
dépend que du comportement de la fonction au voisinage de ce point, $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{\ast}$. $\square$

**Commentaire du correcteur.** Question de mise en route, à expédier en trois lignes. Le seul
piège est de conclure trop vite : le point $0$ est exclu de $\mathbb{R}^{\ast}$, et rien ici ne dit quoi que ce soit en $0$
— c'est tout l'objet de **Q3**. L'argument « $\varphi$ est $\mathcal{C}^{\infty}$ à gauche et à droite donc partout » est faux en
général (penser à $x \mapsto \vert x\vert$) : il ne vaut que parce que le point de recollement a été retiré du domaine.
### Q2

**Stratégie.** Récurrence sur $n$. Dériver $x \mapsto P_{n}(1/x)e^{-1/x}$ fait apparaître deux fois le facteur $1/x^{2}$
: c'est ce facteur $X^{2}$ qui garantit que l'objet obtenu est encore un polynôme en $1/x$.

**Rédaction.** Montrons par récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{H}_{n} : \exists P_{n} \in \mathbb{R}[X], \forall x \in \mathbb{R}_{+}^{\ast}, \varphi^{(n)}(x) = P_{n}\bigl(\frac{1}{x}\bigr)e^{-1/x}.$

Initialisation. Pour $x > 0$, $\varphi(x) = e^{-1/x}$ : $\mathcal{H}_{0}$ est vraie avec $P_{0} = 1$.
Hérédité. Supposons $\mathcal{H}_{n}$ vraie. D'après **Q1**, $\varphi^{(n)}$ est dérivable sur $\mathbb{R}_{+}^{\ast}$ et, pour $x > 0$, en dérivant
le produit :

$\varphi^{(n+1)}(x) = -\frac{1}{x^{2}}P_{n}^{\prime}\bigl(\frac{1}{x}\bigr) e^{-1/x} + P_{n}\bigl(\frac{1}{x}\bigr) \frac{1}{x^{2}} e^{-1/x} = \frac{1}{x^{2}} \bigl[P_{n}\bigl(\frac{1}{x}\bigr) - P_{n}^{\prime}\bigl(\frac{1}{x}\bigr)\bigr]e^{-1/x}.$

$d_{é}\{_{rivée d}\}_{e}\{_{Pn(1/}\}_{x)} d_{ér}\{_{ivée}\}_{d}\{_{e e^{-}}\}_{1/x}$

En posant $P_{n+1} = X^{2} (P_{n} - P_{n}^{\prime})$, qui est bien un polynôme de $\mathbb{R}[X]$, on obtient $\varphi^{(n+1)}(x) =$
$P_{n+1}(1/x)e^{-1/x}$ pour tout $x > 0$ : $\mathcal{H}_{n+1}$ est vraie.
Par récurrence, $\mathcal{H}_{n}$ est vraie pour tout $n \in \mathbb{N}$, avec

$P_{0} = 1, P_{n+1} = X^{2} (P_{n} - P_{n}^{\prime})$

On note au passage que $deg P_{n+1} = deg P_{n} + 2$, donc $deg P_{n} = 2n$ ; par exemple $P_{1} = X^{2}$, $P_{2} =$
$X^{4} - 2X^{3}$. $\square$

**Commentaire du correcteur.** Deux erreurs classiques. La première est d'oublier la dérivée de
$x \mapsto 1/x$ dans la dérivation de $P_{n}(1/x)$ : c'est le facteur $-1/x^{2}$, et son signe $-$ est ce qui produit le
$-P_{n}^{\prime}$ de la formule. La seconde est de se contenter d'écrire « on voit que c'est encore un polynôme »
: la relation de récurrence explicite $P_{n+1} = X^{2}(P_{n}-P_{n}^{\prime})$ est la réponse attendue, et elle ne coûte pas
une ligne de plus. Vérification de cohérence utile : $\varphi^{\prime}(x) = e^{-1/x}/x^{2}$, ce que donne bien $P_{1} = X^{2}$.

### Q3

**Stratégie.** Tout est dit sur $\mathbb{R}^{\ast}$ ; il reste le point $0$. On établit d'abord le lemme de croissances
sdcuoémrriv $\mathbb{R}$ péaearvé»eescn $Q$ e $\varphi\left(fi^{n}1g^{)}/$ u $(x0$ r $\right)$ e $e=^{-}$ p $a^{1}0^{/}s^{x}$,ae $\rightarrow$ unp $0$ rreoqvguernaaanmndtm $x$ ae $\rightarrow$ uetta $0$ o $u^{+}$ nx, spd'u'eanisccporanosimsseso.enmterentpa—r rléecuthrréeonrècme qeudeit $\varphi$ «esdte $n$ lafoliismdiétreivdaebllae

**Rédaction.** Lemme. Pour tout $Q \in \mathbb{R}[X]$, $xl_{\rightarrow}im_{0^{+}} Q\bigl(\frac{1}{x}\bigr)e^{-1/x} = 0$.

$Q$ pa $($ r $u$ E$)$ c $e$ r $n_{-}$ oi $e_{u}$ sffs $\rightarrow$ aetn,c $0$ ee.sncpoomsapnatré $u$ es, $=u^{k}1e/^{-}x^{u}$, o $\rightarrow$ n $0$ a q $u$ ua $\rightarrow$ nd $+u\infty\rightarrow$ q $+$ ua $\infty$ ndp $x$ ou $\rightarrow$ r to $0u^{+}$ t, $k$ et $\in Q\mathbb{N}(1$;$/$ p $x$ a$)er^{-}c^{1}o^{/}m^{x}$ b $=$ in $Q$ ai $($ s $u$ on$)e^{-}$ li $n^{u}$.éaOir $\square$ er,,

Montrons maintenant par récurrence sur $n \in \mathbb{N}$ :

$\mathcal{K}_{n} : \varphi$ est $n$ fois dérivable sur $\mathbb{R},$ et $\varphi^{(n)}(x) = \Bigl\{0P^{n}(1/x)e^{-1/x}$ ssii $xx \leqslant> 00,.$

Initialisation. $\mathcal{K}_{0}$ est la définition de $\varphi$, avec $P_{0} = 1$.
Hérédité. Supposons $\mathcal{K}_{n}$. D'après **Q1** et **Q2**, $\varphi^{(n)}$ est dérivable sur $\mathbb{R}^{\ast}$, avec $\varphi^{(n+1)}(x) =$
$P_{n+1}(1/x)e^{-1/x}$ pour $x > 0$ et $\varphi^{(n+1)}(x) = 0$ pour $x < 0$. Reste le point $0$ : comme $\varphi^{(n)}(0) = 0$, le
taux d'accroissement de $\varphi^{(n)}$ en $0$ vaut

$\frac{\varphi^{(n)}(x) - \varphi^{(n)}(0)}{x} = \frac{\varphi^{(n)}(x)}{x} = \left\{\frac{1}{x} P_{n}\bigl(\frac{1}{x}\bigr)e^{-1/x}$ si $x > 0,$

$\left\{0$ si $x < 0.$

À gauche, ce taux est nul, donc tend vers $0$. À droite, il vaut $Q(1/x)e^{-1/x}$ avec $Q = X P_{n} \in \mathbb{R}[X]$,
donc tend vers $0$ d'après le lemme. Les deux limites existent et coïncident : $\varphi^{(n)}$ est dérivable en $0$
et $\varphi^{(n+1)}(0) = 0$. $\mathcal{K}_{n+1}$ est vraie.
Ainsi $\varphi$ est $n$ fois dérivable sur $\mathbb{R}$ pour tout $n$. En particulier, pour tout $n$, $\varphi^{(n)}$ est dérivable
donc continue sur $\mathbb{R}$ : $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, avec $\varphi^{(n)}(0) = 0$ pour tout $n \in \mathbb{N}$. $\square$
$\frac{y = 1}{y}$

$0.5$

$\frac{x}{-1 1 2 3}$

Figure 1: La fonction $\varphi$ : nulle sur $\mathbb{R}_{-}$, égale à $e^{-1/x}$ sur $\mathbb{R}_{+}^{\ast}$. Le contact avec l'axe en $0$ est plat :
toutes les dérivées y sont nulles, ce qui est exactement le contenu de **Q3**. La courbe croît vers son
asymptote $y = 1$.

**Commentaire du correcteur.** C'est la question de méthode de la partie A, et c'est là que se
pdauoerndpceo $\varphi$ nin $t^{(}t^{n}l^{)}$ eqseusectopdpaéierrisvleapbrtelheséseoénreès $0$ m. »eT.rdCoitiesldapeinèlegaepslri.mouPitvreeemdrieieenlra:pdliaéèrglieivmé:eit,ienqvduo'iuqnnueeerfidgé«rui $\varphi$ rve $é^{(n}$ e $p^{)}($ an $x$ se$)$ ad $\rightarrow$ uonpn $0$ reoqgluaraadmnédrmiv $x$ eabd $\rightarrow$ ielitl $0$ aé,

filière. Le taux d'accroissement, lui, est toujours disponible et ne coûte pas plus cher. Deuxième

piège : oublier le facteur $1/x$ dans le taux d'accroissement, c'est-à-dire appliquer le lemme à $P_{n}$
au lieu de $X P_{n}$. Le lemme vaut pour tout polynôme, donc cela ne change pas la conclusion, mais
l'erreur est visible. Troisième piège : conclure « $\varphi$ est $\mathcal{C}^{\infty}$ » alors qu'on a seulement montré qu'elle
est indéfiniment dérivable. Ici les deux coïncident, mais il faut le dire : une fonction dérivable est
continue, donc toutes les dérivées sont continues.
### Q4

**Stratégie.** Il faut une fonction strictement positive exactement sur $]a,b[$ et plate aux deux bords.
$\varphi$ fournit le bord gauche (elle « démarre » en $0$) et $x \mapsto \varphi(-x)$ le bord droit : on multiplie.

**Rédaction.** Posons, pour tout $x \in \mathbb{R}$,

$\psi_{a,b}(x) = \varphi(x - a)\varphi(b - x).$

Régularité. $x \mapsto x - a$ et $x \mapsto b - x$ sont affines donc $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ ; $\varphi$ est $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ d'après **Q3**.
Par composition puis par produit, $\psi_{a,b} \in \mathcal{C}^{\infty}(\mathbb{R})$.

Signe. Soit $x \in]a,b[$ : alors $x - a > 0$ et $b - x > 0$, donc $\varphi(x - a) = e^{-1/(x-a)} > 0$ et
$\varphi(b - x) = e^{-1/(b-x)} > 0$ ; le produit est strictement positif.
Annulation. Soit $x \in/ ]a,b[$. Si $x \leqslant a$, alors $x-a \leqslant 0$ donc $\varphi(x-a) = 0$ ; si $x \geqslant b$, alors $b-x \leqslant 0$
donc $\varphi(b - x) = 0$. Dans les deux cas $\psi_{a,b}(x) = 0$.
Ainsi $\psi_{a,b}$ convient. Elle est de plus nulle hors du segment $[a,b]$, donc $\psi_{a,b} \in \mathcal{D}(\mathbb{R})$ : c'est la
première fonction test explicite du sujet, et elle prouve au passage que $\mathcal{D}(\mathbb{R}) /= \{0\}$. $\square$

**Remarque.** Pour $a = -1$, $b = 1$, on obtient $u_{2}$ ne forme close commode pour la suite : pour
$\psi\vert x\vert <(10$,$) \psi=_{-}e_{1,1 -2}(x>) 0=$ e $et^{-}\psi^{1/(1+x}\geqslant^{)}e0^{-}.^{1/(1-x)} = e^{-2/(1-x} )$, et $\psi_{-1,1}(x) = 0$ pour $\vert x\vert \geqslant 1$. En particulier

$-1,1 -1,1$

**Commentaire du correcteur.** Le piège est de vouloir construire la fonction « à la main » par
recollement de morceaux ( $0$, puis une bosse, puis $0$) et de devoir alors prouver le caractère $\mathcal{C}^{\infty}$ aux
deux points de raccord — c'est refaire **Q3** deux fois. Le produit $\varphi(x-a)\varphi(b-x)$ hérite gratuitement
de tout le travail déjà fait. Attention aussi à traiter séparément les deux cas $x \leqslant a$ et $x \geqslant b$ : écrire
« hors de $]a,b[$, l'un des deux facteurs est nul » sans dire lequel est une justification incomplète, et
les bornes $a$ et $b$ elles-mêmes doivent être couvertes (elles le sont, avec des inégalités larges).
### Q5

**Stratégie.** « Bien définie » signifie ici : l'intégrale du dénominateur existe et est non nulle.
L'existence vient du support borné, la non-nullité du fait qu'une fonction continue positive d'intégrale
nulle est nulle.

**Rédaction.** L'intégrale existe. $\psi_{-1,1}$ est continue sur $\mathbb{R}$ et nulle hors de $[-1,1]$ ; elle est donc
intégrable sur $\mathbb{R}$ et
$I := \int_{-\infty}^{+\infty} \psi_{-1,1}(u)du = \int_{-1}^{1} \psi_{-1,1}(u)du,$

intégrale d'une fonction continue sur un segment.
L'intégrale est non nulle. La fonction $\psi_{-1,1}$ est continue et positive sur $[-1,1]$. Si l'on avait
$I = 0$, alors $\psi_{-1,1}$ serait identiquement nulle sur $[-1,1]$ (une fonction continue positive d'intégrale

nulle sur un segment est nulle), ce qui contredit $\psi_{-1,1}(0) = e^{-2} > 0$. Donc $I > 0$, et $\epsilon I /= 0$ pour
tout $\epsilon > 0$ : $\rho_{\epsilon}$ est bien définie, avec

$\rho_{\epsilon}(x) = \frac{1}{\epsilon I} \psi_{-1,1}\Bigl(\frac{x}{\epsilon}\Bigr).$

$\rho_{\epsilon} \in \mathcal{D}(\mathbb{R})$**.** L'application $x \mapsto x/\epsilon$ est linéaire donc $\mathcal{C}^{\infty}$, et $\psi_{-1,1} \in \mathcal{C}^{\infty}(\mathbb{R})$ : par composition et
petro $\rho$ du $(x$ it$)$ p $=$ ar $0$ l.aEconnpstraennatent $1/A(\epsilon=I)\epsilon$, $\rho>_{\epsilon} \in0$, $\mathcal{C}$ l $a^{\infty}$ d $(\mathbb{R}$ éfi$)$ n. iDtioenpldues, $\mathcal{D}$ si $(\mathbb{R}\vert x)\vert$ e $>$ st $\epsilon$ saaltoirssfa $\vert$ i $x$ te$/\epsilon$: $\vert \rho> 1\in$, d $\mathcal{D}$ o $($ n $\mathbb{R}$ c$)$. $\psi_{-}E_{1}n_{,1}$ fi $($ n $x/\rho\epsilon)\geqslant=00$,

$\epsilon \epsilon \epsilon$
ce qui servira en **Q7**. $\square$

**Commentaire du correcteur.** « Justifier que $\rho_{\epsilon}$ est bien définie » est une consigne précise : c'est
la non-nullité du dénominateur qu'on attend, pas seulement la convergence de l'intégrale. Passer
sous silence l'argument « continue, positive, d'intégrale nulle $\Rightarrow$ nulle » revient à diviser par une
quantité dont on n'a pas vérifié qu'elle n'est pas nulle — la faute que le sujet cherche précisément à
faire apparaître ici. Second point : le support de $\rho_{\epsilon}$ est $[-\epsilon,\epsilon]$, pas $[-1,1]$ ; c'est cette contraction
qui fait toute la partie A.
### Q6

**Stratégie.** Changement de variable affine $x = \epsilon u$, licite car $\epsilon > 0$ ; la normalisation a été choisie
exactement pour cela.

**Rédaction.** La fonction $\rho_{\epsilon}$ est continue et nulle hors de $[-\epsilon,\epsilon]$, donc intégrable sur $\mathbb{R}$ avec $\int_{\mathbb{R}} \rho_{\epsilon} =$
$\int_{-\epsilon}^{\epsilon} \rho_{\epsilon}$. Le changement de variable $x = \epsilon u$ ( $dx = \epsilon du$), bijection de classe $\mathcal{C}^{1}$ de $[-1,1]$ sur $[-\epsilon,\epsilon]$,
donne $\Bigl( \Bigr)$
$\int_{-\epsilon}^{\epsilon} \rho_{\epsilon}(x)dx = \frac{1}{\epsilon I} \int^{\epsilon} \psi_{-1,1} \frac{x}{\epsilon} dx = \frac{1}{\epsilon I} \int^{1} \psi_{-1,1}(u)\epsilon du = \frac{\epsilon I}{\epsilon I} = 1.$

$\frac{-\epsilon -1}{+\infty}$
$\forall\epsilon > 0, \int_{-\infty} \rho_{\epsilon}(x)dx = 1.$

$\square$

$\rho_{1} y$
$\rho_{1/2} 4$
$\rho_{1/4}$
$3$

$2$

$1$

$\frac{x}{1}$
$-1 \frac{1}{2}$

Figure 2: Les fonctions $\rho_{\epsilon}$ pour $\epsilon = 1, \frac{1}{2}, \frac{1}{4}$. Chacune est $\mathcal{C}^{\infty}$, positive, nulle hors de $[-\epsilon,\epsilon]$, et
d'intégrale $1$ ( **Q6**) : la bosse se resserre et s'élève à aire constante. C'est une **approximation de**
**l'unité** : elle « converge » vers $\delta_{0}$, ce que traduit exactement **Q7** (a).

**Commentaire du correcteur.** Question de calcul, à ne pas rater : le facteur $\epsilon$ du changement
de variable est précisément celui qui compense le $1/\epsilon$ de la définition. Une erreur fréquente est
de changer de variable en oubliant d'adapter les bornes ( $[-\epsilon,\epsilon]$ devient $[-1,1]$), ce qui donne un
résultat dépendant de $\epsilon$ et ruine **Q7**.

### Q7 (a)

**Stratégie.** On utilise $\int \rho_{\epsilon} = 1$ pour écrire $g(0)$ comme une intégrale contre $\rho_{\epsilon}$, puis on majore la
différence en exploitant deux faits : $\rho_{\epsilon} \geqslant 0$ et $\rho_{\epsilon}$ est nulle hors de $[-\epsilon,\epsilon]$. La continuité de $g$ en $0$
suffit.

**Rédaction.** Soit $\epsilon > 0$. La fonction $\rho_{\epsilon} g$ est continue sur $\mathbb{R}$ et nulle hors de $[-\epsilon,\epsilon]$, donc intégrable,
et $\int_{\mathbb{R}} \rho_{\epsilon}g = \int_{-\epsilon}^{\epsilon} \rho_{\epsilon}g$. D'après **Q6**,

$\int_{-\infty}^{+\infty} \rho_{\epsilon}(x)g(x)dx - g(0) = \int_{-\epsilon}^{\epsilon} \rho_{\epsilon}(x)\bigl(g(x) - g(0)\bigr)dx.$

$x$ Co $\mapsto$ mm $\vert g$ e $(x\rho)_{\epsilon}-\geqslant g0(0$,$)$ i $\vert$ l evsitencto,netninnuoetsaunrtl $\omega$ e $($ s $\epsilon$ e$)$ gm $=$ e $s$ n $u$ t $p[_{\vert}-_{x\vert\leqslant}\epsilon_{\epsilon},\epsilon\vert g]$) $(x$:$) - g(0)\vert$ (borne supérieure atteinte et finie :

$\vert\int_{-\infty}^{+\infty} \rho_{\epsilon}g - g(0)\vert \leqslant \int_{-\epsilon}^{\epsilon} \rho_{\epsilon}(x)\vert g(x) - g(0)\vert dx \leqslant \omega(\epsilon)\int_{-\epsilon}^{\epsilon} \rho_{\epsilon} = \omega(\epsilon).$

S $\omega$ o $(\epsilon$ it$)\eta\leqslant>\eta0$ d.èsPaqrueco $0$ nt $<$ in $\epsilon$ ui $\leqslant$ té $\alpha$ d.eD $g$ oennc, $0$ p, oiluerx $0$ is $<$ te $\epsilon\alpha\leqslant>\alpha0$, t $\vert$ e $\int$ l $\rho$ qu $g$ e$-\vert xg\vert(\leqslant0)\alpha\vert \leqslant\Rightarrow\eta\vert$. $g(x) - g(0)\vert \leqslant \eta$, c'est-à-dire

$\epsilon$

$\int_{\epsilon\rightarrow0^{+} -\infty}^{+\infty}lim \rho_{\epsilon}(x)g(x)dx = g(0).$

$\square$

**Commentaire du correcteur.** Le réflexe malheureux est ici le théorème de convergence dominée
:f $($ a $\rho$ i $u_{\epsilon}$ l $g$ tn$)$ en.osC'maepmqpeulriiqm:ue $\int$ arp $\rho$ cahse, $=$ ceas $1$ tr(l $\rho$ a $Q^{\epsilon}($ m **6** $0$)a$)$,j $=$ o $\rho$ r $e$ a $\geqslant^{-}$ t $i^{2}$ o$/0$ n $(\epsilon$ (és $I$ laé$)$ mn $\rightarrow$ senq $+$ tuao $\infty$ iireoencti-andueecsupsneuues,tfoeptnacestlliseoonrretipinrotélseger $\omega$ sau $($ br $\epsilon$ le$)$ trndoeeisdli'oninmgtriééngderiaelalnet)fsa,mqetuil'llieel

$\epsilon \epsilon$
support $[-\epsilon,\epsilon]$ (sans quoi la continuité en $0$ ne servirait à rien). Noter aussi qu'on n'utilise que la
continuité en $0$ : $g$ pourrait être discontinue ailleurs.
### Q7 (b)

**Stratégie.** Translation : on se ramène au (a) en changeant de variable $t = x - a$, ce qui remplace
$g$ par $g(a + \cdot)$, encore continue.

**Rédaction.** Soit $a \in \mathbb{R}$. La fonction $x \mapsto \rho_{\epsilon}(x - a)g(x)$ est continue et nulle hors de $[a - \epsilon,a + \epsilon]$,
donc intégrable. Le changement de variable affine $t = x - a$ donne

$\int_{-\infty}^{+\infty} \rho_{\epsilon}(x - a)g(x)dx = \int_{-\infty}^{+\infty} \rho_{\epsilon}(t)g(a + t)dt.$

La fonction $h : t \mapsto g(a + t)$ est continue sur $\mathbb{R}$ comme composée de $g$ et d'une application affine.
D'après **Q7** (a) appliquée à $h$,

$\int_{-\infty}^{+\infty} \rho_{\epsilon}(t)h(t)dt -_{\epsilon}-_{\rightarrow}-_{0}-\rightarrow_{+} h(0) = g(a).$

$\forall a \in \mathbb{R}, \int_{\epsilon\rightarrow0^{+} -\infty}^{+\infty}lim \rho_{\epsilon}(x - a)g(x)dx = g(a).$

$\square$

**Commentaire du correcteur.** Question courte, mais c'est la charnière de tout le sujet : c'est
elle, et elle seule, qui permettra de démontrer **Q11** (l'injectivité de $f \mapsto T_{f}$), donc **Q19**, **Q20**,
et finalement **Q31**. Le « En déduire » interdit de refaire la démonstration du (a) : on attend la
translation. Ne pas oublier de dire que $t \mapsto g(a + t)$ est continue — c'est l'hypothèse du (a).
## Partie B — Distribution sur $\mathbb{R}$
### Q8

**Stratégie.** $\mathcal{D}^{\prime}(\mathbb{R})$ est une partie de l'espace vectoriel $\mathcal{F}(\mathcal{D}(\mathbb{R}),\mathbb{R})$ des applications de $\mathcal{D}(\mathbb{R})$ dans $\mathbb{R}$ :
on montre que c'est un sous-espace vectoriel. Le seul point à soigner est la stabilité par combinaison
linéaire des estimations : il faut additionner les constantes et prendre le maximum des ordres.

**Rédaction.** L'ensemble $\mathcal{F}(\mathcal{D}(\mathbb{R}),\mathbb{R})$ des applications de $\mathcal{D}(\mathbb{R})$ dans $\mathbb{R}$, muni de l'addition et de la
multiplication externe usuelles, est un $\mathbb{R}$-espace vectoriel, et $\mathcal{D}^{\prime}(\mathbb{R}) \subset \mathcal{F}(\mathcal{D}(\mathbb{R}),\mathbb{R})$. Montrons que
$\mathcal{D}^{\prime}(\mathbb{R})$ en est un sous-espace vectoriel.

Elle contient l'application nulle. L'application nulle est linéaire, et pour tout segment $K$ et tout
D $\varphi$ o $\in$ nc $\mathcal{D}0(K\in)\mathcal{D}o_{\prime}($ n $\mathbb{R}$ a$)$, $\vert$ q $0$ u $\vert$ i $\leqslant$ es $1$ t $\cdot$ n $m$ on $axv_{0}$ i $d_{\leqslant}e_{i\leqslant}._{0} \Vert\varphi^{(i)}\Vert_{\infty}$ : les constantes $C_{K} = 1 > 0$ et $N_{K} = 0$ conviennent.

Stabilité. Soient $T,S \in \mathcal{D}^{\prime}(\mathbb{R})$ et $\lambda \in \mathbb{R}$. L'application $T + \lambda S$ est linéaire comme combinaison
linéaire de formes linéaires. Soit $K$ un segment de $\mathbb{R}$ : il existe $C_{K} > 0$, $N_{K} \in \mathbb{N}$ pour $T$ et $C_{K}^{\prime} > 0$,
$N_{K}^{\prime} \in \mathbb{N}$ pour $S$ tels que, pour tout $\varphi \in \mathcal{D}(K)$,

$\vert T(\varphi)\vert \leqslant C_{K 0\leqslant}m_{i\leqslant}a_{N}x_{K} \Vert\varphi^{(i)}\Vert_{\infty}, \vert S(\varphi)\vert \leqslant C_{K 0\leqslant}^{\prime}m_{i\leqslant}a_{N}x_{\prime K} \Vert\varphi^{(i)}\Vert_{\infty}.$

tPmooausjtoon $\varphi$ rés $\in$ p $N$ a $\mathcal{D}$ r $=($ l $K$ e $m)$ m, $a$ a $x$ x $($ i $Nm^{K}$ um$,Ns^{\prime K}$ ur$) \{$ e $0$ t$,C...=,NC\}^{K}$ (e $+$ t d $\vert\lambda$ e $\vert$ m $C^{\prime K}$ êm $>$ e p $0$ o.urC $N$ o $m_{K}^{\prime}$ m),el'ilneémgaalxitiémturmiansguurla $\{$ i $0$ re$,.$ d$.$ o$.$ n$,N$ n $e^{K}$, $\}$ poeusrt

$\vert(T + \lambda S)(\varphi)\vert \leqslant \vert T(\varphi)\vert + \vert\lambda\vert\vert S(\varphi)\vert \leqslant \bigl(C_{K} + \vert\lambda\vert C_{K}^{\prime}\bigr)_{0}m_{\leqslant i}a_{\leqslant}x_{N} \Vert\varphi^{(i)}\Vert_{\infty} = C_{0}m_{\leqslant i}a_{\leqslant}x_{N} \Vert\varphi^{(i)}\Vert_{\infty}.$

Donc $T + \lambda S \in \mathcal{D}^{\prime}(\mathbb{R})$.
Ainsi $\mathcal{D}^{\prime}(\mathbb{R})$ est un sous-espace vectoriel de $\mathcal{F}(\mathcal{D}(\mathbb{R}),\mathbb{R})$, donc un $\mathbb{R}$-espace vectoriel. $\square$

**Remarque.** Toutes les quantités $\Vert\varphi^{(i)}\Vert_{\infty}$ écrites ici sont finies : $\varphi^{(i)}$ est continue sur $\mathbb{R}$ et nulle hors
d'un segment, donc bornée. On ne le redira plus.

**Commentaire du correcteur.** Deux points de rigueur qui distinguent une copie soignée.
D'abord, la structure d'espace vectoriel se démontre par sous-espace : il faut nommer l'espace
ambiant, et l'ensemble des applications de $\mathcal{D}(\mathbb{R})$ dans $\mathbb{R}$ est le choix naturel. Ensuite et surtout,
$C$ l $e_{K}$ s c $+$ on $\vert$ s $\lambda$ t $\vert$ a $Cn_{K}t_{\prime}$ es(l:esuncoenmstaanjotreastiso'najoéucrtietnet)aveetc $mmaaxx\left(NC_{K}K,,NC_{K}K_{\prime}^{\prime}\right)$ (eotn $m$ p $in$ re $($ n $N$ d $K,$ l' $N$ or $K^{\prime}$ d$)$ reseleraiptlufasugssrea.ndC, 'ceasrt

augmenter le nombre de dérivées ne peut qu'augmenter le maximum). Enfin, la contrainte $C_{K} > 0$
de l'énoncé impose de vérifier que la constante produite est strictement positive — c'est gratuit ici,
mais pas en **Q10**.
### Q9

**Stratégie.** $\delta_{a}$ ne fait qu'évaluer : la majoration est immédiate avec $N_{K} = 0$, et les constantes ne
dépendent même pas de $K$.

**Rédaction.** Linéarité. Pour $f,g \in \mathcal{D}(\mathbb{R})$ et $\lambda \in \mathbb{R}$, $\delta_{a}(f + \lambda g) = (f + \lambda g)(a) = f(a) + \lambda g(a) =$
$\delta_{a}(f) + \lambda\delta_{a}(g)$ : $\delta_{a}$ est une forme linéaire sur $\mathcal{D}(\mathbb{R})$.

Estimation. Soit $K$ un segment et $\varphi \in \mathcal{D}(K)$. Alors

$\vert\delta_{a}(\varphi)\vert = \vert\varphi(a)\vert \leqslant \Vert\varphi\Vert_{\infty} =_{0}m_{\leqslant i}a_{\leqslant}x_{0}\Vert\varphi^{(i)}\Vert_{\infty}.$

Les constantes $C_{K} = 1 > 0$ et $N_{K} = 0$ conviennent, pour tout segment $K$.
Donc $\delta_{a} \in \mathcal{D}^{\prime}(\mathbb{R})$ : $\delta_{a}$ est une distribution, appelée masse de Dirac en $a$. $\square$

**Commentaire du correcteur.** Question de vérification, en cinq lignes. Le seul écueil est de croire
qu'il faut une majoration fine : ici $N_{K} = 0$, la distribution est dite « d'ordre $0$ ». On comparera
avec **Q13**, où $N_{K} = 1$ est nécessaire : c'est la raison d'être de l'entier $N_{K}$ dans la définition, et une
copie qui le souligne montre qu'elle a compris la définition plutôt que de l'avoir recopiée.
### Q10

**Stratégie.** L'existence de l'intégrale ne vient pas d'une hypothèse sur $f$ (qui n'est même pas
smsuoaiptjposortasréitceiotenimnste'éongbtrtapibeonlesti)taimvloera.sisavdeuc $C$ s $u_{K}$ ppcoorntstbruoirtnàé pdaert $\varphi$ ir d:e l $\int_{K}$ e p $\vert$ r $f$ o $\vert$ d—uitenesvteinlluanl thàorcse qdu'uencestetgemcoennts.tanLtae

**R** fdo'nu **é** c **d** nte **a** io **c** fno **t** n **io** $f$ c **n** t $\varphi$ i**.** oens $T$ t $c^{f}$ ocnoetnsinttiunbeiu)eenetpdanérufilnmleieoh.rcoerSasouidtxe $\varphi$ s $[-$ u $\in$ r $A\mathbb{R},\mathcal{D}A($ ($]\mathbb{R}$ p;$)$ reoeldlteu $A$ ietstd $>$'duo $0$ nnectefilonnqtécugteiroa $\varphi$ nb $($ l $x$ ceo$)$ snu $=$ trin $\mathbb{R}0$ u,epaopvuaerrc $\vert$ m $x\vert$ or $>$ cea $A$ u.xLeat

$T_{f}(\varphi) = \int_{-\infty}^{+\infty} f(t)\varphi(t)dt = \int_{-A}^{A} f(t)\varphi(t)dt,$

intégrale d'une fonction continue par morceaux sur un segment. L'application $T_{f}$ est donc bien
définie, et elle est linéaire par linéarité de l'intégrale.
Estimation. Soit $K$ un segment et $\varphi \in \mathcal{D}(K)$. Alors $f\varphi$ est nulle hors de $K$, donc

$\vert T_{f}(\varphi)\vert = \vert\int_{K} f(t)\varphi(t)dt\vert \leqslant \Vert\varphi\Vert_{\infty} \int_{K} \vert f(t)\vert dt.$

En posant $C_{K} =_{\prime}1 + \int_{K} \vert f\vert > 0$ et $N_{K} = 0$, on obtient $\vert T_{f}(\varphi)\vert \leqslant C_{K} max_{0\leqslant i\leqslant N_{K}} \Vert\varphi^{(i)}\Vert_{\infty}$.
Donc $T_{f} \in \mathcal{D} (\mathbb{R})$. $\square$

**Commentaire du correcteur.** Trois pièges, tous évitables. Un : justifier la convergence de $\int_{\mathbb{R}} f\varphi$
en invoquant une hypothèse d'intégrabilité de $f$ — il n'y en a pas, et il n'en faut pas : c'est $\varphi$ qui
eqmsuoteràcle'ésanuuopxnp,codérotenxbciogqreuneé $C$. $f_{K}\varphi$ D $>$ elu'e $0$ xst;:aleupsr $1$ se $+$ ind—rrèegcl' $C$ ee $s^{K}$ ltas $=$ uquffi $\int_{K}$ essat $\vert$ ni $f$ otn $\vert$,p.qoTuuriropli'seinu:ttéogêurtarbebliienlirutélqus(useir $ff$ unne'ssetesgtnmuqluelneetsc.uornt $K$ in)uealpoarrs
### Q11

**Stratégie.** Tout est déjà fait en **Q7** (b) : les fonctions $x \mapsto \rho_{\epsilon}(x - a)$ sont des fonctions test, et
tester $T_{f1} = T_{f2}$ contre elles fait apparaître $f_{1}(a)$ et $f_{2}(a)$ à la limite.

**Rédaction.** Soit $a \in \mathbb{R}$ et $\epsilon > 0$. Posons $\theta_{\epsilon} : x \mapsto \rho_{\epsilon}(x - a)$. Comme $\rho_{\epsilon} \in \mathcal{D}(\mathbb{R})$ ( **Q5**), $\theta_{\epsilon}$ est de
c $\theta$ la $\in$ sse $\mathcal{D}\mathcal{C}(\mathbb{R}^{\infty})$.(composée avec une translation) et nulle dès que $\vert x - a\vert > \epsilon$, donc dès que $\vert x\vert > \vert a\vert + \epsilon$ :

$\epsilon$
L'hypothèse $T_{f1} = T_{f2}$ donne alors, pour tout $\epsilon > 0$,

$\int_{-\infty}^{+\infty} f_{1}(x)\rho_{\epsilon}(x - a)dx = \int_{-\infty}^{+\infty} f_{2}(x)\rho_{\epsilon}(x - a)dx.$

Les fonctions $f_{1}$ et $f_{2}$ étant continues sur $\mathbb{R}$, **Q7** (b) s'applique à chacune d'elles : le membre
d $f$ e $(a$ g$)$ au $=$ ch $f$ e $($ t $a$ e$)$ n.d vers $f_{1}(a)$ et celui de droite vers $f_{2}(a)$ quand $\epsilon \rightarrow 0^{+}$. Par unicité de la limite,

$1 2$
Ceci valant pour tout $a \in \mathbb{R}$, on conclut $f_{1} = f_{2}$. $\square$

**Commentaire du correcteur.** La question est courte à condition d'avoir vu que **Q7** (b) est faite
pour elle ; sinon on peut aussi raisonner par l'absurde avec $\psi_{a-\eta,a+\eta}$ de **Q4**, ce qui est correct mais
plus long. Deux mises en garde. D'abord, il faut vérifier que $x \mapsto \rho_{\epsilon}(x - a)$ appartient bien à
$\mathcal{D}(\mathbb{R})$ : c'est immédiat, mais c'est la seule chose qui autorise à tester l'égalité contre elle. Ensuite,
l'hypothèse de continuité est essentielle et ne doit pas être escamotée : deux fonctions continues
par morceaux qui ne diffèrent qu'en un point définissent la même distribution, donc l'énoncé serait
faux sans elle. Ce résultat est ce qui autorise à voir les fonctions continues comme des distributions
particulières : c'est lui qui donne un sens à toute la partie C.
### Q12 (a)

**Stratégie.** Reconnaître une primitive : $t \mapsto \varphi(tx)/x$ est une primitive de $t \mapsto \varphi^{\prime}(tx)$ sur $[0,1]$
lorsque $x /= 0$. Le cas $x = 0$ se calcule directement.

**Rédaction.** Cas $x /= 0$. La fonction $t \mapsto \varphi(tx)/x$ est de classe $\mathcal{C}^{1}$ sur $[0,1]$, de dérivée $t \mapsto \varphi^{\prime}(tx)$.
Donc $\bigl[ \bigr]_{t=1}$
$\int_{0}^{1} \varphi^{\prime}(tx)dt = \frac{\varphi(tx)}{x} = \frac{\varphi(x) - \varphi(0)}{x} = \psi(x).$

$t=0$
Cas $x = 0$. $\int_{0}^{1} \varphi^{\prime}(0)dt = \varphi^{\prime}(0) = \psi(0)$.

Dans les deux cas, $\forall x \in \mathbb{R}, \psi(x) = \int_{0}^{1} \varphi^{\prime}(tx)dt$ . $\square$

**Commentaire du correcteur.** Il faut impérativement séparer les deux cas, car la formule
$[\varphi(tx)/x]_{0}^{1}$ n'a pas de sens en $x = 0$ : c'est exactement le point que la question teste. Ne pas oublier
non plus que la variable d'intégration est $t$ et que $x$ est un paramètre : la dérivée de $t \mapsto \varphi(tx)$ est
$t \mapsto x\varphi^{\prime}(tx)$, d'où la division par $x$.
### Q12 (b)

**Stratégie.** La formule intégrale du (a) est une intégrale à paramètre sur le segment $[0,1]$ : on
applique le théorème de dérivation sous le signe intégral, dans sa version « classe $\mathcal{C}^{k}$ », pour tout $k$.
La domination est immédiate et globale, car les dérivées de $\varphi$ sont bornées sur $\mathbb{R}$.

**Rédaction.** Posons $A = \mathbb{R}$, $I = [0,1]$ et $F(x,t) = \varphi^{\prime}(tx)$ pour $(x,t) \in A \times I$. Soit $k \in \mathbb{N}^{\ast}$.
Vérifions les hypothèses du théorème de dérivation sous le signe intégral, à l'ordre $k$ :
• pour tout $t \in [0,1]$, $x \mapsto \varphi^{\prime}(tx)$ est de classe $\mathcal{C}^{k}$ sur $\mathbb{R}$ (composée de $\varphi^{\prime} \in \mathcal{C}^{\infty}(\mathbb{R})$ et de la fonction
linéaire $x \mapsto tx$), avec $\frac{\partial^{j}F}{\partial x^{j}}(x,t) = t^{j} \varphi^{(j+1)}(tx)$ pour $0 \leqslant j \leqslant k$ ;

• pour tout $x \in \mathbb{R}$ et tout $0 \leqslant j \leqslant k$, la fonction $t \mapsto t^{j}\varphi^{(j+1)}(tx)$ est continue sur le segment $[0,1]$,
donc intégrable ;
• **domination** : pour tout $(x,t) \in \mathbb{R} \times [0,1]$,

$\vert\frac{\partial^{k}F}{\partial x^{k}}(x,t)\vert = \vert t^{k}\varphi^{(k+1)}(tx)\vert \leqslant \Vert\varphi^{(k+1)}\Vert_{\infty},$

et la fonction constante $t \mapsto \Vert\varphi^{(k+1)}\Vert_{\infty}$ est intégrable sur le segment $[0,1]$. (Cette borne est finie
: $\varphi^{(k+1)}$ est continue et nulle hors d'un segment.)
Le théorème s'applique : $\psi$ est de classe $\mathcal{C}^{k}$ sur $\mathbb{R}$, avec $\psi^{(k)}(x) = \int_{0}^{1} t^{k}\varphi^{(k+1)}(tx)dt$. Ceci valant
pour tout $k \in \mathbb{N}^{\ast}$,
$\psi \in \mathcal{C}^{\infty}(\mathbb{R}).$

$\square$

o **R** n **em** a $\psi$ **ar** $($ **q** $x$ **u**$)$ **e** $=$**.** $-$ En $\varphi($ r $0$ e$)$ v$/$ a $x$ n,chqeui $\psi$ n' $\in/$ es $\mathcal{D}$ t $($ n $\mathbb{R}$ u$)$ lleenqugeénséir $\varphi$ al $(0$:$)$ si $=\varphi0$ e.stCneuplloeinhtoresstdiem $[$ p$-$ o $A$ rt$,$ a $A$ n$]$ t, aploourrs p **Q** o **1** u **3** r $\vert$: $x$ o $\vert$ n $>$ n $A$ e

pourra pas appliquer $V$ ou $T$ à $\psi$.

**Commentaire du correcteur.** L'erreur de méthode est de vouloir dériver directement la
définition par morceaux de $\psi$ et de recoller en $0$ : on retombe sur le travail de **Q3**, en pire. Toute
la vertu du (a) est de fournir **une seule** formule, valable partout, à laquelle un théorème du cours
s'applique. Deux exigences de rédaction : nommer le théorème (dérivation sous le signe intégral,
extension à la classe $\mathcal{C}^{k}$) et écrire la domination explicitement — c'est l'hypothèse cruciale, et elle
est ici particulièrement confortable puisque la borne ne dépend ni de $x$ ni de $t$.
### Q13 (a)

**Stratégie.** L'obstruction est la singularité de $1/x$ en $0$, qui n'est pas intégrable. On écrit $\varphi(x) =$
$\varphi(0)+x\psi(x)$ avec le $\psi$ de **Q12** : la partie $\varphi(0)/x$ est **impaire**, donc ses deux contributions symétriques
se détruisent exactement, et il reste $\int \psi$, qui est une intégrale ordinaire.

o **R** n **éd** a **a** p **c** o **t** u **io** r **n** to**.** utS $x$ oi$/=$ t $\varphi0 \in \mathcal{D}(\mathbb{R})$ et $A > 0$ tel que $\varphi(x) = 0$ pour $\vert x\vert > A$. Par définition de $\psi$ ( **Q12**),

$\varphi(x) = \varphi(0) + x\psi(x),$ donc $\frac{\varphi(x)}{x} = \frac{\varphi(0)}{x} + \psi(x).$

Soit $0 < \epsilon < A$. Comme $\varphi$ est nulle hors de $[-A,A]$,

$J(\epsilon) := \int_{-\infty}^{-\epsilon} \frac{\varphi(x)}{x} dx + \int_{\epsilon}^{+\infty} \frac{\varphi(x)}{x} dx = \int_{-A}^{-\epsilon} \frac{\varphi(x)}{x} dx + \int_{\epsilon}^{A} \frac{\varphi(x)}{x} dx.$

(Les intégrandes sont continus sur $]-\infty,-\epsilon]$ et $[\epsilon,+\infty[$, et nuls hors de $[-A,A]$ : les deux intégrales
existent.) En scindant,

$\int_{\epsilon}^{A} \frac{\varphi(0)}{x} dx = \varphi(0)ln \frac{A}{\epsilon}, \int_{-A}^{-\epsilon} \frac{\varphi(0)}{x} dx = \varphi(0)\bigl[ln\vert x\vert\bigr]_{-A}^{-\epsilon} = \varphi(0)ln \frac{\epsilon}{A},$

dont la somme est nulle. Il reste donc

$J(\epsilon) = \int_{-A}^{-\epsilon} \psi(x)dx + \int_{\epsilon}^{A} \psi(x)dx = \int_{-A}^{A} \psi(x)dx - \int_{-\epsilon}^{\epsilon} \psi(x)dx.$

Or $\psi$ est continue sur $\mathbb{R}$ ( **Q12** (b)), donc bornée sur $[-A,A]$, d'où $\vert\int_{-\epsilon}^{\epsilon} \psi\vert \leqslant 2\epsilon sup_{[-A,A]} \vert\psi\vert -_{\epsilon}-_{\rightarrow}-_{0}-\rightarrow_{+} 0$.

La limite existe donc, et

$V (\varphi) =_{\epsilon}l_{\rightarrow}im_{0^{+}} J(\epsilon) = \int_{-A}^{A} \psi(x)dx = \int_{-A}^{A} \bigl(\int_{0}^{1} \varphi^{\prime}(tx)dt\bigr)dx$

pour tout $A > 0$ tel que $\varphi$ soit nulle hors de $[-A,A]$. $\square$

$x = -_{\epsilon} y x = \epsilon$
$4$

$2$ aire $+$
$\frac{x}{-2 -1 1 2}$

$a^{ire} - -2$

$-4$

sFmuiagbiussirseetle3le:qsuVseaollneatucrooppnprtoirnisbcéueipstaioleent ddseee $1\psi$ c$/$ o $(x$ m $x)$:p $=$ ecnhs $($ ae $\varphi$ cn $($ ut $x$ n$)$ eex$-$ dae $\varphi$ cst $($ e $0$ dm$)$ e$)$ ue$/$ nx $x$ t,apiqrauerisceeessttqucinoenfiltnaiineduqéec.uoaunpde $\epsilon$ e $\rightarrow$ st s $0y^{+}$ m(éetnriq $ln$ u $($ e $1$.$/\epsilon$ N$)$)e,

**Commentaire du correcteur.** C'est la question la plus technique de la partie B, et elle exige
de la précision. Piège 1 : croire que $x \mapsto \varphi(x)/x$ est intégrable au voisinage de $0$. Elle ne l'est pas
dès que $\varphi(0) /= 0$ ( $\varphi(x)/x \sim \varphi(0)/x$), et c'est précisément pourquoi l'énoncé passe par une limite
symétrique. Piège 2 : traiter les deux logarithmes sans soin. C'est la symétrie de la découpe qui
fait la compensation : avec $\int_{-\infty}^{-2\epsilon} +\int_{\epsilon}^{+\infty}$, la limite n'existerait plus (il resterait $\varphi(0)ln2$). Piège 3 :
o $\psi$ dua,bndlsoienlrecds **Q** uej **1** eju **2** t.s,tqifiueirlequdeonlnese.inStaéngsra **Q** le **1** s **2** t,rolanqquuéeesstieoxnisnt'eenstt,peatsqfuaeisa $\int_{-\epsilon}^{\epsilon}$ ble $\psi$; c $\rightarrow$'es $0$ t l—e secn'esstdelasocnonptliancueimtéednet
### Q13 (b)

**Stratégie.** La linéarité s'obtient en passant à la limite dans une expression déjà linéaire. Pour
lr'eepsrtéimseanttiaotni,ononinptaérgtradlee ldaefo **Q** rm **12** ul(ea)fe:rmc'éeestdulà(qau)'eatppoanrmaîtajuonree bdréuritvaéleem, deonntc $\vert\psi N\vert$ pa $=$ r $\Vert1\varphi$. $\prime\Vert_{\infty}$ grâce à la

$K$

**Rédaction.** Linéarité. Pour $\epsilon > 0$ fixé, l'application $\varphi \mapsto J_{\epsilon}(\varphi) = \int_{-\infty}^{-\epsilon} \frac{\varphi}{x} +\int_{\epsilon}^{+\infty} \frac{\varphi}{x}$ est linéaire sur
$\varphi\mathcal{D}(\in\mathbb{R}\mathcal{D})$ p $(\mathbb{R}$ ar$)$ l;indéoanrci,tépoduerl' $\varphi$ int$,$ é $\varphi$ gra $\in$ le $\mathcal{D}$. $($ D $\mathbb{R}$'$)$ apertè $\lambda$ s l $\in$ e $\mathbb{R}$ (a,), $J_{\epsilon}(\varphi)$ admet une limite quand $\epsilon \rightarrow 0^{+}$ pour tout

$1 2$

$V (\varphi_{1} + \lambda\varphi_{2}) =_{\epsilon}l_{\rightarrow}im_{0^{+}}\bigl(J_{\epsilon}(\varphi_{1}) + \lambda J_{\epsilon}(\varphi_{2})\bigr) = V (\varphi_{1}) + \lambda V (\varphi_{2})$

par linéarité de la limite. $V$ est une forme linéaire sur $\mathcal{D}(\mathbb{R})$.

$K$ s'ap $\subset$ Epsl $[$ i$-$ tqimu $a$ e$,$ a $a$ ta$]$ iv.oenSc.o $A$ iSto $=\varphi$ it $a\in K$: $\mathcal{D}=(K[\alpha),$: $\beta\varphi]$ uenstsnegumlleenhtordsed $\mathbb{R}$ e $K$ et,pdoosnocnsnu $a$ ll $=$ e p $m$ ou $ax$ r $(\vert1x,\vert\vert\alpha>\vert,a\vert\beta$, $\vert$ e$)$ t $>$ la $0$ f,ordmeusloerdteuq(uae)

$V (\varphi) = \int_{-a}^{a} \psi(x)dx.$

Or, par **Q12** (a), pour tout $x \in \mathbb{R}$, $\vert\psi(x)\vert = \vert\int_{0}^{1} \varphi^{\prime}(tx)dt\vert \leqslant \int_{0}^{1} \vert\varphi^{\prime}(tx)\vert dt \leqslant \Vert\varphi^{\prime}\Vert_{\infty}$. Donc

$\vert V (\varphi)\vert \leqslant \int_{-a}^{a} \vert\psi(x)\vert dx \leqslant 2a\Vert\varphi^{\prime}\Vert_{\infty} \leqslant 2a_{0}m_{\leqslant i}a_{\leqslant}x_{1}\Vert\varphi^{(i)}\Vert_{\infty}.$

Les constantes $C_{K} = 2a > 0$ et $N_{K} = 1$ conviennent. Donc $V \in \mathcal{D}^{\prime}(\mathbb{R})$ : c'est la valeur principale
de $1/x$. $\square$

**Commentaire du correcteur.** La question demande deux choses (linéarité et estimation) et les
copies n'en traitent souvent qu'une. Pour la linéarité, le passage à la limite est le chemin le plus
court ; il faut simplement signaler que les limites existent, ce qu'assure le (a). Pour l'estimation,
le point remarquable est que $N_{K} = 1$ : contrairement à $\delta_{a}$ ( **Q9**) et à $T_{f}$ ( **Q10**), la majoration ne
peut pas se faire avec $\Vert\varphi\Vert_{\infty}$ seul — c'est la première distribution du sujet qui ne soit pas d'ordre $0$,
e $m$ t $a$ e $x$ l $($ le $\vert\alpha$ j $\vert$ u$,$ s $\vert\beta$ ti $\vert$ fi$)$ eévàiteellleesceausledélagéfnoérrmée $K$ de $=$ la $\{0$ d $\}$ é,fionùitli'oonn. aEunrafiint, $C$ pre $=$ nd $0$ re, i $a$ nt $=$ erd $m$ it $a$ p $x$ a $(1$ r$,$ l $\vert$' $\alpha$ én $\vert,$ o $\vert$ n $\beta$ c $\vert)$ é.plutôt que
$K$
## Partie C — Dérivation d'une distribution
### Q14

**Stratégie.** Deux choses à établir : $T^{\prime}$ est bien définie et linéaire (il faut que $\varphi^{\prime}$ soit encore une
fonction test, et même une fonction test portée par le même segment), puis l'estimation, qui s'obtient
à partir de celle de $T$ au prix d'un ordre augmenté de $1$.

**Rédaction.** Soit $T \in \mathcal{D}^{\prime}(\mathbb{R})$.
$T^{\prime}$ est bien définie et linéaire. Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors d'un segment $[-A,A]$. Alors $\varphi^{\prime} \in \mathcal{C}^{\infty}(\mathbb{R})$
et, $\mathbb{R} \backslash [-A,A]$ étant un ouvert sur lequel $\varphi$ est identiquement nulle, $\varphi^{\prime}$ y est nulle également :
$\varphi^{\prime} \in \mathcal{D}(\mathbb{R})$, et $T(\varphi^{\prime})$ a un sens. L'application $\varphi \mapsto \varphi^{\prime}$ étant linéaire et $T$ aussi, $T^{\prime} = -T \circ (\varphi \mapsto \varphi^{\prime})$
est une forme linéaire sur $\mathcal{D}(\mathbb{R})$.

Estimation. Soit $K$ un segment et $\varphi \in \mathcal{D}(K)$. Le même argument montre que $\varphi^{\prime}$ est nulle hors
de $K$ ( $\mathbb{R} \backslash K$ est ouvert), donc $\varphi^{\prime} \in \mathcal{D}(K)$ : l'estimation de $T$ associée au segment $K$, de constantes
$C_{K} > 0$ et $N_{K} \in \mathbb{N}$, s'applique à $\varphi^{\prime}$ et

$\vert T^{\prime}(\varphi)\vert = \vert T(\varphi^{\prime})\vert \leqslant C_{K 0\leqslant}m_{i\leqslant}a_{N}x_{K}\Vert(\varphi^{\prime})^{(i)}\Vert_{\infty} = C_{K 1\leqslant i}m_{\leqslant N}a_{K}x_{+1}\Vert\varphi^{(i)}\Vert_{\infty} \leqslant C_{K 0\leqslant i}m_{\leqslant N}a_{K}x_{+1}\Vert\varphi^{(i)}\Vert_{\infty}.$

Les constantes $C_{K}^{\prime} = C_{K} > 0$ et $N_{K}^{\prime} = N_{K} + 1$ conviennent. Donc $T^{\prime} \in \mathcal{D}^{\prime}(\mathbb{R})$ . $\square$

**Commentaire du correcteur.** Le point à ne pas sauter est l'implication $\varphi \in \mathcal{D}(K) \Rightarrow \varphi^{\prime} \in \mathcal{D}(K)$
: sans elle, on appliquerait à $\varphi^{\prime}$ une estimation qui n'est garantie que sur $\mathcal{D}(K)$. La justification
tient en un mot : le complémentaire d'un segment est ouvert, et une fonction nulle sur un ouvert y
a une dérivée nulle. On retiendra le phénomène : toute distribution est dérivable, et autant de fois
qu'on veut — c'est ce qui rend la théorie utile, au prix d'une augmentation de l'ordre $N_{K}$ à chaque
dérivation.

### Q15

**Stratégie.** Une intégration par parties sur un segment contenant le support de $\varphi$ : les crochets
s'annulent, et le signe $-$ de la définition est exactement celui que produit l'intégration par parties.

**Rédaction.** Soit $f \in \mathcal{C}^{1}(\mathbb{R},\mathbb{R})$ et $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$. Les fonctions $f$ et $\varphi$ sont de
classe $\mathcal{C}^{1}$ sur le segment $[-A,A]$, donc l'intégration par parties y est licite :

$T_{f}^{\prime}(\varphi) = -T_{f}(\varphi^{\prime}) = -\int_{-A}^{A} f(t)\varphi^{\prime}(t)dt = -\Bigl(\bigl[f\varphi\bigr]_{-A}^{A} - \int_{-A}^{A} f^{\prime}(t)\varphi(t)dt\Bigr) = \int_{-A}^{A} f^{\prime}(t)\varphi(t)dt,$

car $\varphi(A) = \varphi(-A) = 0$. Enfin $f^{\prime}$ est continue, donc continue par morceaux, et $f^{\prime}\varphi$ est nulle hors de
$[-A,A]$ : la dernière intégrale vaut $\int_{-\infty}^{+\infty} f^{\prime}\varphi = T_{f}\prime(\varphi)$. Ceci valant pour toute $\varphi \in \mathcal{D}(\mathbb{R})$,

$T_{f}^{\prime} = T_{f}\prime.$

$\square$

**Commentaire du correcteur.** C'est la question qui légitime toute la construction : sur les
fonctions de classe $\mathcal{C}^{1}$, la dérivation des distributions prolonge la dérivation usuelle. C'est aussi
elle qui explique le signe $-$ de la définition : il est choisi pour que ce prolongement ait lieu. Deux
exigences de rédaction : se ramener à un segment avant d'intégrer par parties (sur $\mathbb{R}$, les crochets
en $\pm\infty$ demanderaient une justification), et dire pourquoi les termes de bord disparaissent — c'est
le support compact de $\varphi$, pas une hypothèse sur $f$.
### Q16 (a)

**Rédaction.** Le taux d'accroissement de $f : x \mapsto \vert x\vert$ en $0$ vaut

$\frac{f(x) - f(0)}{x - 0} = \frac{\vert x\vert}{x} = \Bigl\{1$ si $x > 0,$

$-1$ si $x < 0,$

et admet donc en $0$ une limite à droite égale à $1$ et une limite à gauche égale à $-1$. Ces deux limites
étant distinctes, le taux d'accroissement n'a pas de limite en $0$ :

$f$ n'est pas dérivable en $0,$ donc pas dérivable sur $\mathbb{R}.$

$\square$

dp **C** éa **o** rsi **m** vdé **m** éeri **e** $s$ v $g$ **n** a $n$ **t** b **a** l:e **i**, **r** c **e**'ce'se **d** ts **u** tceb **c** ir **o** eén **r** s **r** uc **e** lot **c** an **t** tn **e** u **u** p **r** a»**.** rtnieeIllvqfaauuuittrerenixedhnipbsluearruslueibnpleeocilonaptriéedp.eoNdnéosfetaedurutqe(utbe)f. $f$ aireestledécrailvcaubll:e «sur $\vert x\mathbb{R}\vert \ast$ n,'edset
### Q16 (b)

**Stratégie. Q15** ne s'applique pas ( $f$ n'est pas $\mathcal{C}^{1}$) : on revient à la définition et on coupe l'intégrale
en $0$, là où l'expression de $\vert x\vert$ change, pour intégrer par parties sur chaque morceau.

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$ avec $A > 0$. Par définition, $T_{f}^{\prime}(\varphi) =$
$-\int_{-A}^{A} \vert x\vert\varphi^{\prime}(x)dx$, et l'on scinde en $0$ :

$\int_{-A}^{A} \vert x\vert\varphi^{\prime}(x)dx = \int_{-A}^{0}(-x)\varphi^{\prime}(x)dx + \int_{0}^{A} x\varphi^{\prime}(x)dx.$

Sur chacun des deux segments, $x \mapsto \pm x$ et $\varphi$ sont de classe $\mathcal{C}^{1}$ :

$\int_{-A}^{0}(-x)\varphi^{\prime}(x)dx = \bigl[-x\varphi(x)\bigr]_{-A}^{0} + \int_{-A}^{0} \varphi(x)dx = \int_{-A}^{0} \varphi,$

$\int_{0}^{A} x\varphi^{\prime}(x)dx = \bigl[x\varphi(x)\bigr]_{0}^{A} - \int_{0}^{A} \varphi(x)dx = -\int_{0}^{A} \varphi,$

les crochets étant nuls en $0$ (facteur $x$) et en $\pm A$ (car $\varphi(\pm A) = 0$). Donc

$\prime \bigl( \bigr) \left\{\right\}1 x > 0,$
$T_{f}(\varphi) = - \int_{-A}^{0} \varphi - \int_{0}^{A} \varphi = \int_{0}^{A} \varphi - \int_{-A}^{0} \varphi = \int_{-\infty}^{+\infty} sgn(x)\varphi(x)dx, sgn(x) = \right\}-1 x < 0,$

$\left\{0 x = 0.$

La fonction $sgn$ est continue par morceaux sur $\mathbb{R}$ (une seule discontinuité, avec limites finies de part
et d'autre), donc $T_{sgn}$ est une distribution ( **Q10**) et

$T_{f}^{\prime} = T_{sgn} : \forall\varphi \in \mathcal{D}(\mathbb{R}), T_{f}^{\prime}(\varphi) = \int_{-\infty}^{+\infty} sgn(x)\varphi(x)dx.$

$\square$

**Commentaire du correcteur.** « Déterminer » veut dire : identifier la distribution obtenue, donc
reconnaître une distribution $T_{g}$ et dire qui est $g$. La valeur de $sgn$ en $0$ est indifférente : modifier une
fonction continue par morceaux en un point ne change aucune intégrale, donc pas la distribution —
c'est d'ailleurs pourquoi **Q11** exige la continuité. Piège de signe : les deux morceaux donnent des
contributions opposées, et le $-$ global de la définition les renverse ; une erreur de signe conduit à
$-sgn$, qui est incompatible avec le fait que $\vert x\vert$ est croissante sur $\mathbb{R}_{+}$.
### Q17

**Rédaction.** $H$ est continue par morceaux. $H$ est constante sur $] - \infty,0[$ et sur $[0,+\infty[$, donc
continue sur $\mathbb{R} \backslash \{0\}$ ; en $0$ elle admet une limite à gauche ( $0$) et une limite à droite ( $1$), toutes deux
finies. Sur tout segment, $H$ admet donc une subdivision adaptée : elle est continue par morceaux
sur $\mathbb{R}$, et $T_{H}$ est une distribution d'après **Q10**.
Calcul de $T_{H}^{\prime}$. Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$. Comme $H = 0$ sur $\mathbb{R}_{-}^{\ast}$ et $H = 1$ sur $\mathbb{R}_{+}$,

$T_{H}^{\prime}(\varphi) = -\int_{-\infty}^{+\infty} H(x)\varphi^{\prime}(x)dx = -\int_{0}^{A} \varphi^{\prime}(x)dx = -\bigl[\varphi(x)\bigr]_{0}^{A} = -\bigl(\varphi(A) - \varphi(0)\bigr) = \varphi(0) = \delta_{0}(\varphi),$

puisque $\varphi(A) = 0$. Ceci valant pour toute $\varphi \in \mathcal{D}(\mathbb{R})$,

$T_{H}^{\prime} = \delta_{0}.$

$\square$

$\vert x\vert \delta0$ (masse $1$)
$H$
$sgn$
$x x$

$T_{\vert\cdot\vert}^{\prime} = Tsgn T_{H}^{\prime} = \delta0$

F(a **Q** ipg **1** uo **6** urer(a4d):é)r,LivaeéspeodlueaurmxdaédrséisvreiévedaeatiuDonsiresan«cs $\delta$ dime,spqdouissistinrbi'lbeesustt»iaosnrsesoncldaiéufeeosànclaitcuiioctneusns.iegÀnfoeng.caÀtuicodhnre.oi:Ltea $\vert x$:fl $\vert$, $H$ ècn,hoednivsdceéorrtniitvciaanlbueleefiegennur $00$ e,

$0$
une masse ponctuelle égale au saut ( $1$ ici), pas une valeur infinie.

**Commentaire du correcteur.** L'exemple emblématique de la théorie : la dérivée d'un saut est
une masse de Dirac, d'amplitude égale au saut. Il vaut la peine de signaler que $\delta_{0}$ n'est de la forme $T_{g}$
pour aucune fonction $g$ continue par morceaux : sinon on aurait $\int g\varphi = \varphi(0)$ pour toute $\varphi \in \mathcal{D}(\mathbb{R})$,
donc en particulier $\int g\varphi = 0$ pour toutes les $\varphi$ nulles au voisinage de $0$. En testant contre $\rho_{\epsilon}(\cdot - a)$
adveelca $a$ fo$/=$ nc $0$ tioetn $\epsilon$ au $<$ p $\vert$ o $a$ i $\vert$ n, tetcoennsirdeéprréen—antonlaodbétmienodnrsatritat $g$ io $(a$ n$)$ d $=$ e **Q** $0$ **7** en(ato)u—t pqouinitn' $a$ ut$/=$ ili $0$ seoqùu $g$ e elastccoonntitninuuiteé,

donc $g$ nulle sauf en des points isolés, donc $T_{g} = 0$ ; mais $T_{g} = \delta_{0}$ donne $\varphi(0) = 0$ pour toute fonction
test, ce qui est absurde. Les distributions sont donc strictement plus nombreuses que les fonctions.
### Q18 (a)

**Rédaction.** Dire que $T^{\prime} = 0$, c'est dire que la forme linéaire $T^{\prime}$ est l'application nulle de $\mathcal{D}(\mathbb{R})$
dans $\mathbb{R}$. Or, pour toute $\varphi \in \mathcal{D}(\mathbb{R})$, $T^{\prime}(\varphi) = -T(\varphi^{\prime})$ par définition. Donc $-T(\varphi^{\prime}) = 0$, c'est-à-dire

$\forall\varphi \in \mathcal{D}(\mathbb{R}), T(\varphi^{\prime}) = 0.$

$\square$

**Commentaire du correcteur.** Autrement dit : $T$ s'annule sur l'ensemble des dérivées de
fonctions test. Toute la question **Q18** consiste à identifier cet ensemble ; la réponse, donnée par (b)
et (c), est : exactement les fonctions test d'intégrale nulle.
### Q18 (b)

**Stratégie.** D'après (a), il suffit d'écrire $\varphi$ comme la dérivée d'une fonction test. La primitive
naturelle est celle qui part de $-\infty$ ; l'hypothèse $\int \varphi = 0$ sert exactement à garantir qu'elle redevient
nulle en $+\infty$, donc qu'elle est à support borné.

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$ d'intégrale nulle et $A > 0$ tel que $\varphi = 0$ hors de $[-A,A]$. Posons,
comme le suggère l'énoncé, $\psi(x) = \int_{-\infty}^{x} \varphi(t)dt$ ; cette intégrale existe car $\varphi$ est continue et nulle
hors d'un segment.
$\psi$ est de classe $\mathcal{C}^{\infty}$. Pour tout $x \in \mathbb{R}$, $\psi(x) = \int_{-A}^{x} \varphi(t)dt$ dès que $x \geqslant -A$, et $\psi$ est la primitive de
la fonction continue $\varphi$ qui s'annule en $-A$ : $\psi$ est dérivable sur $\mathbb{R}$ avec $\psi^{\prime} = \varphi$. Comme $\varphi \in \mathcal{C}^{\infty}(\mathbb{R})$,
une récurrence immédiate donne $\psi \in \mathcal{C}^{\infty}(\mathbb{R})$.
$\psi$ est à support borné. Si $x \leqslant -A$, l'intégrande est nulle sur $] - \infty,x]$, donc $\psi(x) = 0$. Si $x \geqslant A$,
alors $\psi(x) = \int_{-\infty}^{+\infty} \varphi(t)dt = 0$ par hypothèse. Donc $\psi$ est nulle hors de $[-A,A]$ et $\psi \in \mathcal{D}(\mathbb{R})$.

Ainsi $\varphi = \psi^{\prime}$ avec $\psi \in \mathcal{D}(\mathbb{R})$, et (a) donne

$T(\varphi) = T(\psi^{\prime}) = 0.$

$\square$

**Commentaire du correcteur.** L'hypothèse $\int \varphi = 0$ sert ici, et nulle part ailleurs : sans elle, $\psi$
vaut la constante non nulle $\int \varphi$ au voisinage de $+\infty$ et n'est plus une fonction test. Il faut donc
vérifier explicitement les deux extrémités du support, pas seulement celle de gauche — c'est le seul
vrai point de la question.
### Q18 (c)

**Rédaction.** La partie A fournit exactement une telle fonction : d'après **Q5**, $\rho_{1} \in \mathcal{D}(\mathbb{R})$, et d'après
**Q6**, $\int_{-\infty}^{+\infty} \rho_{1}(t)dt = 1$. On peut donc poser

$\varphi_{0} = \rho_{1} \in \mathcal{D}(\mathbb{R}), \int_{-\infty}^{+\infty} \varphi_{0}(t)dt = 1.$

(N'importe quel $\rho_{\epsilon}$ conviendrait, ou encore $\psi_{-1,1}/\int_{\mathbb{R}} \psi_{-1,1}$.) $\square$

**Commentaire du correcteur.** Deux lignes — à condition d'avoir compris que la partie A n'était
pas un hors-d'œuvre : c'est la seule façon, dans ce sujet, d'exhiber une fonction test explicite. Une
copie qui aurait « admis » l'existence de fonctions plateau se retrouve ici sans munition. Noter qu'il
faut une fonction d'intégrale $1$, donc non nulle : la normalisation de **Q6** est faite pour cela.
### Q18 (d)

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$. Posons $\alpha = \int_{-\infty}^{+\infty} \varphi(t)dt$ et $\chi = \varphi-\alpha\varphi_{0}$, de sorte que, conformément
à l'indication,
$\varphi = \alpha\varphi_{0} + \chi.$
La fonction $\chi$ appartient à $\mathcal{D}(\mathbb{R})$ (qui est un espace vectoriel) et

$\int_{-\infty}^{+\infty} \chi(t)dt = \alpha - \alpha\int_{-\infty}^{+\infty} \varphi_{0}(t)dt = 0.$

$\{ =\}\{_{1} \}$

D'après (b), $T(\chi) = 0$. Par linéarité de $T$,

$T(\varphi) = \alpha T(\varphi_{0}) + T(\chi) = \alpha T(\varphi_{0}),$ soit $T(\varphi) = T(\varphi_{0})\int_{-\infty}^{+\infty} \varphi(t)dt.$

$\square$

**C** de **o** $\varphi$ **m** s **m** ur **en** la **ta** d **i** r **r** o **e** it **d** e **u** $\mathbb{R}\varphi c_{0}$ **or** p **r** a **e** r **c** a **t** ll **e** è **u** le **r** m**.** enLtaàdl'éhcyopmeprpolsaitnio $\bigl\{$ n $\int$ p $\varphi$ ro $=$ po $0$ s $\bigr\}$ ée, nno'eysaturdieenlad'faourmtree lqiuneéaliarepnroonjecntuiollne

$\varphi \mapsto \int \varphi$. Il faut vérifier que $\chi$ est bien une fonction test avant de lui appliquer (b) : c'est immédiat,
mais c'est une hypothèse du résultat invoqué.

### Q18 (e)

**Rédaction.** Posons $c = T(\varphi_{0}) \in \mathbb{R}$ et notons $h$ la fonction constante égale à $c$ sur $\mathbb{R}$. Elle est
continue, donc continue par morceaux, et $T_{h}$ est une distribution ( **Q10**). Pour toute $\varphi \in \mathcal{D}(\mathbb{R})$,

$T_{h}(\varphi) = \int_{-\infty}^{+\infty} c\varphi(t)dt = c\int_{-\infty}^{+\infty} \varphi(t)dt = T(\varphi).$
**(d)**

Les deux formes linéaires coïncident sur $\mathcal{D}(\mathbb{R})$ :

$T = T_{h}$ avec $h \equiv T(\varphi_{0})$ constante$.$

$\square$

**Remarque.** On vient de démontrer, au sens des distributions, le théorème « dérivée nulle $\Rightarrow$ fonction
constante », mais sans aucune hypothèse de dérivabilité ni même de continuité sur l'objet de départ.
C'est le résultat le plus réutilisé du sujet : **Q19**, **Q20**, **Q22**, **Q23** et **Q31** en dépendent toutes.

**Commentaire du correcteur.** Attention à la formulation de la conclusion : ce n'est pas « $T$ est
une constante » (une distribution n'est pas un nombre) mais « $T$ est la distribution associée à une
fonction constante ». C'est exactement la distinction que **Q11** permet ensuite de manipuler sans
driesqluaes.uLiveanfitle(.a) $\rightarrow$ (b) $\rightarrow$ (c) $\rightarrow$ (d) $\rightarrow$ (e) doit être cité pas à pas : chaque sous-question est l'hypothèse
### Q19

**Stratégie.** Analyse par **Q18** (e) puis **Q11** ; synthèse par **Q15**. Le mot « déterminer » impose les
deux sens.

**Rédaction.** Analyse. Soit $f$ continue sur $\mathbb{R}$ telle que $T_{f}^{\prime} = 0$. La question **Q18** (e), appliquée à la
distribution $T = T_{f}$, fournit une fonction constante $h$ telle que $T_{f} = T_{h}$. Les fonctions $f$ et $h$ étant
continues, **Q11** donne $f = h$ : $f$ est constante.
Synthèse. Réciproquement, si $f$ est constante, elle est de classe $\mathcal{C}^{1}$ avec $f^{\prime} = 0$, donc **Q15** donne
$T_{f}^{\prime} = T_{f}\prime = T_{0} = 0$.

$\bigl\{f \in \mathcal{C}^{0}(\mathbb{R},\mathbb{R}) : T_{f}^{\prime} = 0\bigr\} = \bigl\{$ fonctions constantes $\bigr\}.$

$\square$

**Commentaire du correcteur.** Le maillon indispensable est **Q11** : sans l'injectivité de $f \mapsto T_{f}$,
on saurait seulement que $T_{f}$ est la distribution d'une constante, pas que $f$ en est une. Omettre la
synthèse est une faute d'énoncé : « déterminer les fonctions telles que... » demande une description
exacte de l'ensemble solution.
### Q20

**Stratégie.** On applique **Q18** (e) à la distribution $T_{f}^{\prime}$, dont la dérivée est nulle : il existe une
constante $c$ avec $T_{f}^{\prime} = T_{c}$. On retranche alors une fonction explicite ayant cette dérivée, à savoir
$x \mapsto cx$, pour se ramener à **Q19**.

**Rédaction.** Analyse. Soit $f$ continue sur $\mathbb{R}$ telle que $T_{f}^{\prime\prime} = 0$, c'est-à-dire $(T_{f}^{\prime})^{\prime} = 0$. Comme
$T_{f}^{\prime} \in \mathcal{D}^{\prime}(\mathbb{R})$ ( **Q14**), **Q18** (e) fournit une constante $c \in \mathbb{R}$ telle que $T_{f}^{\prime} = T_{c}$, où $c$ désigne aussi la
fonction constante égale à $c$.
Posons $g : x \mapsto cx$, de classe $\mathcal{C}^{1}$ avec $g^{\prime} = c$. D'après **Q15**, $T_{g}^{\prime} = T_{g}\prime = T_{c}$. Par linéarité de
$u \mapsto T_{u}$ et de la dérivation des distributions (conséquence immédiate des définitions),

$\bigl(T_{f-g}\bigr)^{\prime} = \bigl(T_{f} - T_{g}\bigr)^{\prime} = T_{f}^{\prime} - T_{g}^{\prime} = T_{c} - T_{c} = 0.$

La fonction $f -g$ est continue, donc **Q19** s'applique : $f -g$ est une constante $d$. Ainsi $f(x) = cx+d$
pour tout $x$ : $f$ est affine.
Synthèse. Si $f : x \mapsto cx+d$, alors $f$ est de classe $\mathcal{C}^{1}$ de dérivée constante $c$, et $f^{\prime}$ est de classe $\mathcal{C}^{1}$
de dérivée nulle ; deux applications de **Q15** donnent $T_{f}^{\prime\prime} = (T_{f}\prime)^{\prime} = T_{f}\prime\prime = T_{0} = 0$.

$\bigl\{f \in \mathcal{C}^{0}(\mathbb{R},\mathbb{R}) : T_{f}^{\prime\prime} = 0\bigr\} = \bigl\{x \mapsto cx + d : (c,d) \in \mathbb{R}^{2}\bigr\}$ (fonctions affines)$.$

$\square$

**Commentaire du correcteur.** Le geste « je connais une fonction explicite ayant la bonne dérivée,
je la retranche » est le mouvement central de la partie C ; il resservira mot pour mot en **Q21**– **Q23**.
Erreur à éviter absolument : déduire de $T_{f}^{\prime} = T_{c}$ que « $f^{\prime} = c$ » — on ne sait pas encore que $f$ est
dérivable, et c'est précisément l'objet de **Q23** de l'établir. Cette question est le pivot de la partie E
: elle sera appliquée à la fonction $F$ en **Q31**.
### Q21

**Rédaction.** La fonction $g$ est continue sur l'intervalle $\mathbb{R}$. D'après le théorème fondamental de
l'analyse, elle admet des primitives sur $\mathbb{R}$ ; par exemple

$G : x \mapstochar-\rightarrow \int_{0}^{x} g(t)dt$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$, avec $G^{\prime} = g.$

$\square$

**Commentaire du correcteur.** Une ligne, mais il faut nommer le théorème et vérifier son
hypothèse : $g$ continue sur un intervalle. Pour une fonction seulement continue par morceaux, $G$
serait continue et $\mathcal{C}^{1}$ par morceaux seulement, ce qui casserait **Q22** (qui utilise **Q15**, réservée aux
fonctions $\mathcal{C}^{1}$).
### Q22

**Rédaction.** La fonction $G$ est de classe $\mathcal{C}^{1}$, donc **Q15** donne $T_{G}^{\prime} = T_{G}\prime = T_{g}$. Par linéarité de la
dérivation des distributions et par hypothèse $T_{f}^{\prime} = T_{g}$ :

$\bigl(T_{f} - T_{G}\bigr)^{\prime} = T_{f}^{\prime} - T_{G}^{\prime} = T_{g} - T_{g} = 0,$ soit $\bigl(T_{f} - T_{G}\bigr)^{\prime} = 0.$

$\square$
### Q23

**Rédaction.** Par linéarité de $u \mapsto T_{u}$, $T_{f} - T_{G} = T_{f-G}$, et la fonction $f - G$ est continue sur $\mathbb{R}$ ( $f$
l:'e $f$ st$-$ p $G$ arehsytpuontehèfsoen,c $G$ tioenstcodnesctlaanstsee $c\mathcal{C}.^{1}$). La question **Q22** donne $\bigl(T_{f-G}\bigr)^{\prime} = 0$, donc **Q19** s'applique

Ainsi $f = G + c$, somme d'une fonction de classe $\mathcal{C}^{1}$ et d'une constante :

$f \in \mathcal{C}^{1}(\mathbb{R},\mathbb{R})$ et $f^{\prime} = G^{\prime} = g.$

$\square$

**Remarque.** Le résultat mérite d'être énoncé pour lui-même : si la dérivée au sens des distributions
d'une fonction continue est (la distribution associée à) une fonction continue, alors la fonction était
déjà de classe $\mathcal{C}^{1}$, et les deux notions de dérivée coïncident. C'est un théorème de régularité : on
dérive d'abord, on découvre la régularité ensuite. C'est exactement ce mécanisme qui sera exploité
en **Q31**.

ld **C**'he **o** yz **m** péor **m** oth. **e** è **n** s **t** e **a** d **ir** e **eQd19u** (f **c** o **o** n **r** c **r** t **e** io **c** n **te** c **u** o **r** n**.** tinuLea) cvhéariîfinéee **Q** po **2** u **1** r $\rightarrow f$ **Q**$-$ **2** $G$ **2** $\rightarrow$. L **Q** e **2** « **3** ednoditédêutirree »citinéeterpdaits dàe rpeapsa,rteirt
## Partie D — Suite de distributions
### Q24

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$. D'après **Q14**, $\varphi^{\prime} \in \mathcal{D}(\mathbb{R})$ : on peut donc appliquer l'hypothèse de
convergence à la fonction test $\varphi^{\prime}$, ce qui donne $T_{n}(\varphi^{\prime}) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow T(\varphi^{\prime})$. Par définition de la dérivée

d'une distribution,
$T_{n}^{\prime}(\varphi) = -T_{n}(\varphi^{\prime}) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow -T(\varphi^{\prime}) = T^{\prime}(\varphi).$

Ceci valant pour toute $\varphi \in \mathcal{D}(\mathbb{R})$, et $T^{\prime}$ étant bien une distribution ( **Q14**),

$\prime \mathcal{D} \prime$
$n_{\rightarrow}lim_{+\infty}T_{n} = T .$

$\square$

**Commentaire du correcteur.** Trois lignes, un résultat spectaculaire : la dérivation est continue
pour la convergence des distributions, alors qu'elle ne l'est pour aucune des convergences usuelles
de fonctions (une suite de fonctions peut converger uniformément alors que ses dérivées divergent
— penser à $sin(nx)/n$). C'est ce qui permettra, en **Q31**, de dériver deux fois une série que rien
n'autorisait à dériver terme à terme. Le seul point de rédaction est de dire que $\varphi^{\prime}$ est une fonction
test licite.
### Q25

**Stratégie.** Il faut une suite qui oscille de plus en plus vite : la divergence simple vient de
l'oscillation, l'annulation des intégrales vient de la compensation entre alternances, que l'on quantifie
par une intégration par parties.

**Rédaction.** Posons $f_{n} : x \mapsto sin(nx)$ pour $n \in \mathbb{N}$ : ces fonctions sont continues sur $\mathbb{R}$.
$0,1,(0f,^{n}-) 1$ n$,$ e $0,$ co $1$ n$,.$ v$.$ e$.$ rgLeepsassuistiemspelxemtreanittessu $\bigl($ r $f_{4}\mathbb{R}_{k+}._{1}$ E $(\pi$ n$/x2)=\bigr)_{k}\pi$ e$/$ t $2\bigl($, $ff_{4k+}^{n}(\pi_{3}/(\pi2)/2=)\bigr)s_{k}in$ s $($ o $n$ n $\pi$ t$/$ c $2$ o$)$ nsvtaaunttessucécgeaslseisveàm $1$ enett

$-1$ : elles ont des limites distinctes, donc $\bigl(f_{n}(\pi/2)\bigr)_{n}$ diverge.

$(T_{fn})$ converge vers la distribution nulle. Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$, et $n \geqslant 1$. Les
fonctions $x \mapsto -cos(nx)/n$ et $\varphi$ sont de classe $\mathcal{C}^{1}$ sur $[-A,A]$ ; l'intégration par parties donne, avec
$\varphi(\pm A) = 0$,

$T_{fn}(\varphi) = \int_{-A}^{A} sin(nx)\varphi(x)dx = \bigl[-\frac{cos(nx)}{n}\varphi(x)\bigr]_{-A}^{A} +\frac{1}{n} \int_{-A}^{A} cos(nx)\varphi^{\prime}(x)dx,$

$\{ =\}\{_{0} \}$

d'où $\prime$
$\vert T_{fn}(\varphi)\vert \leqslant \frac{1}{n} \int_{-A}^{A} \vert\varphi^{\prime}(x)\vert dx \leqslant \frac{2A\Vert\varphi \Vert_{\infty}}{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Donc $T_{fn}(\varphi) \rightarrow 0$ pour toute $\varphi \in \mathcal{D}(\mathbb{R})$ :

$\mathcal{D}$
$f_{n} : x \mapsto sin(nx)$ convient : $(f_{n})$ ne converge pas simplement, et $n_{\rightarrow}lim_{+\infty}T_{fn} = 0.$

$\square$

$y \varphi$
$1$

$\frac{x}{-2 -1 1 2}$

$s_{in(nx)} -1$

Figure 5: **Q25** : la fonction test $\varphi$ (trait épais) varie lentement à l'échelle des oscillations de $sin(nx)$
(trait fin). Sur deux alternances consécutives, les aires positives et négatives se compensent à un
défaut d'ordre $1/n$ près — c'est exactement ce que quantifie l'intégration par parties. La convergence
au sens des distributions est donc bien plus faible que la convergence simple, qui ici n'a pas lieu.

**Commentaire du correcteur.** L'exemple doit être validé dans les deux sens : donner $sin(nx)$
sans exhiber un point de divergence, ou sans majorer l'intégrale, ne répond qu'à moitié à la question.
Le point $x = \pi/2$ est le plus commode. On peut aussi proposer $f_{n}(x) = cos(nx)$, qui diverge en
$x = \pi$ (la suite $((-1)^{n})$ n'a pas de limite) et pour laquelle la même intégration par parties donne
$\vert T_{fn}(\varphi)\vert \leqslant 2A\Vert\varphi^{\prime}\Vert_{\infty}/n$. L'oscillation de plus en plus rapide est le mécanisme à retenir.
### Q26

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$. Pour tout $n$, la fonction $(f_{n} -f)\varphi$ est continue
et nulle hors de $[-A,A]$, donc

$\vert T_{fn}(\varphi) - T_{f}(\varphi)\vert = \vert\int_{-A}^{A}\bigl(f_{n}(t) - f(t)\bigr)\varphi(t)dt\vert \leqslant \int_{-A}^{A} \vert f_{n} - f\vert\vert\varphi\vert \leqslant 2A\Vert\varphi\Vert_{\infty} \Vert f_{n} - f\Vert_{\infty}.$

Par convergence uniforme de $(f_{n})$ vers $f$ sur $\mathbb{R}$, la quantité $\Vert f_{n} - f\Vert_{\infty}$ est finie à partir d'un certain
r $\varphi$ an $\in$ g $\mathcal{D}$ e $($ t $\mathbb{R}$ t$)$ e,nd vers $0$ ; le majorant tend donc vers $0$ et $T_{fn}(\varphi) \rightarrow T_{f}(\varphi)$. Ceci valant pour toute

$\mathcal{D}$
$n_{\rightarrow}lim_{+\infty}T_{fn} = T_{f}.$

$\square$

**Commentaire du correcteur.** C'est le support compact de $\varphi$ qui rend la majoration possible :
s $\varphi$ u.rC $\mathbb{R}$'etsotulteesnetuielrr,élseupltraotddueitla $\Vert f$ p $n$ a$-$ rt $f$ ie $\Vert\infty$ D $\int_{\mathbb{R}}$ uti $\vert$ l $\varphi$ is $\vert$ énd'aaunrsaliat ppaasrtdiee Esen(esnsa **Q** ns **31** hy),peotthilèsmeédr'iitnetédgornacbiulintéssouinr

particulier.
### Q27

**Stratégie.** Même schéma qu'en **Q26**, mais la majoration par $\Vert f_{n} -f\Vert_{\infty}$ n'est plus disponible : on
applique l'inégalité de Cauchy-Schwarz fournie par l'énoncé, sur le segment qui porte $\varphi$.

**Rédaction.** Soit $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$. Les fonctions $f_{n} - f$ et $\varphi$ sont continues sur le
segment $[-A,A]$ : l'inégalité de Cauchy-Schwarz donnée par l'énoncé s'y applique et

$\vert T_{fn}(\varphi) - T_{f}(\varphi)\vert \leqslant \int_{-A}^{A} \vert f_{n} - f\vert\vert\varphi\vert \leqslant \bigl(\int_{-A}^{A}(f_{n} - f)^{2}\bigr)^{1/2} \bigl(\int_{-A}^{A} \varphi^{2}\bigr)^{1/2} .$

Comme $(f_{n}-f)^{2} \geqslant 0$ est intégrable sur $\mathbb{R}$ par hypothèse, $\int_{-A}^{A}(f_{n}-f)^{2} \leqslant \int_{-\infty}^{+\infty}(f_{n}-f)^{2} = \Vert f_{n}-f\Vert_{2}^{2}$.
En posant $M_{\varphi} = \bigl(\int_{-A}^{A} \varphi^{2}\bigr)^{1/2}$, constante finie indépendante de $n$,

$\vert T_{fn}(\varphi) - T_{f}(\varphi)\vert \leqslant M_{\varphi} \Vert f_{n} - f\Vert_{2} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0,$ donc $n_{\rightarrow}lim_{+\infty}T_{fn} =^{\mathcal{D}} T_{f}.$

$\square$

**Commentaire du correcteur.** Deux précautions. L'inégalité fournie porte sur un segment $[a,b]$
: il faut s'y ramener grâce au support de $\varphi$, et non l'appliquer telle quelle sur $\mathbb{R}$. Et la majoration
$\int_{-A}^{A}(f_{n} - f)^{2} \leqslant \Vert f_{n} - f\Vert_{2}^{2}$ utilise la positivité de l'intégrande, qu'il faut mentionner. Bilan de la
partie D : convergence uniforme ( **Q26**) et convergence en norme $2$ ( **Q27**) entraînent toutes deux
la convergence au sens des distributions, tandis que la convergence simple ne l'entraîne pas et n'en
découle pas ( **Q25**).
## Partie E — Une application, le théorème d'unicité de Cantor

Dans toute cette partie, on note, pour $n \in \mathbb{N}^{\ast}$ et $x \in \mathbb{R}$,

$u_{n}(x) = a_{n} cos(nx) + b_{n} sin(nx), S_{N}(x) = \sum_{n=1}^{N}u_{n}(x),$

de sorte que l'hypothèse de l'énoncé s'écrit : pour tout $x \in \mathbb{R}$, $S_{N}(x) \rightarrow 0$ quand $N \rightarrow +\infty$.

**Hypothèse :** $\sum un(x) = 0$ Q33 **:** $\int_{0}^{2\pi} F = 0 \Rightarrow F = 0$
**pour tout** $x \in \mathbb{R}$

Q28 **(C:a** $a$ **n** $n$ **tor** $\rightarrow$**–L** $0$ **ebeetsg** $b$ **u** $n$ **e)** $\rightarrow 0$ Q32 **:** $F$ **bornée** Q **à** 34 $(a:_{n}/$ Q $n2_{2}$ 9$)$**, a** $(bp_{n}$ **p**$/$ **li** $nq_{2}$ **u**$)$ **ée**
$\Rightarrow F$ **constante** $\Rightarrow a_{n} = b_{n} = 0$

Q30 **:** $F = \sum u^{n}/n^{2}$ Q31 **:** $T^{\prime\prime} = 0$ **(via** Q26**,** Q24**,**
**converge normalement** Q15**)**$,^{F}$ **puis** Q20 **:** $F$ **affine**
**;** $F$ **continue et bornée**

Figure 6: Architecture de la partie E. L'idée maîtresse est de régulariser la série en divisant par $n^{2}$
— ce qui revient à l'intégrer deux fois — puis à récupérer l'information perdue en dérivant deux fois
au sens des distributions, opération toujours licite ( **Q14**) et compatible avec les limites ( **Q24**).

### Q28 (a)

**Rédaction.** En $x = 0$ : $u_{n}(0) = a_{n} cos0+b_{n} sin0 = a_{n}$. L'hypothèse dit que la série $\sum_{n\geqslant1} u_{n}(0) =$
$\sum_{n\geqslant1} a_{n}$ converge (sa somme vaut même $0$). Le terme général d'une série convergente tend vers $0$,
donc
$n_{\rightarrow}lim_{+\infty}a_{n} = 0.$

$\square$
### Q28 (b)

**Rédaction.** Soit $x \in [0,2\pi]$. Par hypothèse, la série $\sum u_{n}(x)$ converge, donc son terme général
tend vers $0$ : $a_{n} cos(nx) + b_{n} sin(nx) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$. Par ailleurs $\vert a_{n} cos(nx)\vert \leqslant \vert a_{n}\vert \rightarrow 0$ d'après (a),

donc $a_{n} cos(nx) \rightarrow 0$. Par différence,

$b_{n} sin(nx) = \bigl(a_{n} cos(nx) + b_{n} sin(nx)\bigr) - a_{n} cos(nx) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0,$

soit
$\forall x \in [0,2\pi], n_{\rightarrow}lim_{+\infty}b_{n} sin(nx) = 0.$

$\square$

**Commentaire du correcteur.** L'argument vaut en réalité pour tout réel $x$ ; l'énoncé restreint à
$[0,2\pi]$ parce que c'est le segment sur lequel se fera l'intégration du (d). Attention à ne pas confondre
les deux énoncés : ce n'est pas $b_{n}$ qui tend vers $0$ (c'est la conclusion visée, et on raisonne par
l'absurde), mais le produit $b_{n} sin(nx)$, à $x$ fixé.
### Q28 (c)

**Rédaction.** On suppose que $(b_{n})$ ne converge pas vers $0$. La négation de « $\forall\epsilon > 0, \exists N \in \mathbb{N}^{\ast}, \forall n \geqslant$
$N, \vert b^{n}\vert < \epsilon$ » s'écrit $\exists\epsilon > 0, \forall N \in \mathbb{N}^{\ast}, \exists n \geqslant N, \vert b_{n}\vert \geqslant \epsilon.$

Fonixponosseu $\varphi$ n $($ t $1$ e$)$ l $=\epsilon >n 0$. eStic $\varphi$ o $($ n $1$ s$)$ tr $<$ ui $\cdot$ so $\cdot\cdot$ n $<$ s $\varphi\varphi$ p $(k$ a$)$ r rséocnutrcroenncsetr.uPitosuarv $N$ ec $=\vert b1$, i $\vert$ l $\geqslant$ exi $\epsilon$ stpeo $nu_{1}$ r $\geqslant j \leqslant1$ t $k$ e,l oqnueap $\vert bp_{n}l_{1}$ i $\vert$ qu $\geqslant$ e $\epsilon$ la:

$1 \varphi(j)$
pLr'aopppriléictéataivoenc $\varphi N$ a $=$ ins $\varphi$ i $($ c $k$ o$)$ n $+$ st $1$ ru:itileeexsitstàe v $n$ a $\geqslant$ leu $\varphi$ rs $(k$ d$)$ a $+$ n $1$ s $\mathbb{N}>_{\ast}\varphi$ e $($ t $k$ s$)$ ttreicltqeumee $\vert$ n $bt_{n}\vert$ c $\geqslant$ roi $\epsilon$ s,saenttle'o:n pose $\varphi(k+1) = n$.

$\exists\epsilon > 0, \exists\varphi : \mathbb{N}^{\ast} \rightarrow \mathbb{N}^{\ast}$ strictement croissante$, \forall n \in \mathbb{N}^{\ast}, \vert b_{\varphi(n)}\vert \geqslant \epsilon.$

$\square$

**Commentaire du correcteur.** La question ne demande rien d'autre que d'écrire correctement
une négation de quantificateurs, puis de construire l'extractrice par récurrence : c'est cette
construction, et non la seule négation, qui garantit la stricte croissance. Aucun théorème
d'extraction n'est nécessaire — et le théorème de Bolzano-Weierstrass est d'ailleurs explicitement
hors programme dans la filière. Noter que $\varphi$ désigne ici une extractrice, et non une fonction test :
c'est un télescopage de notations de l'énoncé, sans conséquence puisque les parties A à D ne sont
pas utilisées ici.

### Q28 (d)

**Stratégie.** On veut faire tendre une intégrale vers $0$ à partir d'une information ponctuelle : c'est
le cadre exact du théorème de convergence dominée, la domination étant ici immédiate ( $sin^{2} \leqslant 1$
s $s$ u $inr_{2}($ u $\varphi$ n $(n$ se$)$ g $x$ m$) \rightarrow$ ent $0$).».L'inégalité $\vert b_{\varphi(n)}\vert \geqslant \epsilon$ sert à transformer l'information « $b_{n} sin(nx) \rightarrow 0$ » en «

**Rédaction.** Posons $g_{n} : x \mapsto sin^{2}\bigl(\varphi(n)x\bigr)$ sur $[0,2\pi]$ ; ces $\bigl($ fonctions so $\bigr)$ nt continues.

Convergence simple vers $0$. Soit $x \in_{\ast}[0,2\pi]$. $\ast$ La suite $\bigl(b_{m} sin(mx) m$ te $\bigr)$ nd vers $0$ d'après (b) ;
comme $\varphi$ est stricteme $\vert$ nt cro $\vert$ issante de $\mathbb{N}$ dans $\mathbb{N}$ , la suite $b_{\varphi(n)} sin(\varphi(n)x) n$ en est extraite, donc
tend aussi vers $0$. Or $b_{\varphi(n)} \geqslant \epsilon > 0$, donc

$0 \leqslant g_{n}(x) = sin^{2}\bigl(\varphi(n)x\bigr) \leqslant \frac{b_{\varphi(n)} sin \varphi(n)x}{\epsilon^{2}}^{2 2}\bigl( \bigr) = \bigl(\frac{b_{\varphi(n)} sin(\varphi(n)x)}{\epsilon^{2}}\bigr)^{2} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0.$

Par encadrement, $g_{n}(x) \rightarrow 0$ : $(g_{n})$ converge simplement vers la fonction nulle sur $[0,2\pi]$.
et inDtoégmrianbalteiosnu.r lPeosuergmtoeuntt $n[0$ e$,$ t $2\pi$ to$]$.ut $x \in [0,2\pi]$, $\vert g_{n}(x)\vert \leqslant 1$, et la fonction constante $1$ est continue

Les hypothèses du théorème de convergence dominée sont réunies (fonctions continues
par morceaux, limite simple continue par morceaux, domination par une fonction intégrable
indépendante de $n$), donc

$\int_{n\rightarrow+\infty 0}^{2\pi}lim sin^{2}\bigl(\varphi(n)x\bigr)dx = \int_{0}^{2\pi} 0dx = 0.$

$\square$

**Commentaire du corre** $\bigl($ **cteur.** Tro $\bigr)$ is points sont attendus. Il faut dire que $\bigl(b_{\varphi(n)} sin(\varphi(n)x)\bigr)_{n}$
est une suite extraite de $b_{m} sin(mx) m$ : c'est ce qui autorise à hériter de la limite du (b). La
division par $\epsilon^{2}$ n'est licite que parce que $\epsilon > 0$, ce que garantit le (c). Enfin, la domination doit être
indépendante de $n$ : la constante $1$ convient, et elle n'est intégrable que parce qu'on travaille sur un
segment — sur $\mathbb{R}$ l'argument tomberait.
### Q28 (e)

**Rédaction.** Calculons directement l'intégrale du (d). Pour tout $k \in \mathbb{N}^{\ast}$, la linéarisation $sin^{2}(kx) =$
$\frac{1 - cos(2kx)}{2}$ donne

$\int_{0}^{2\pi} sin^{2}(kx)dx = \frac{1}{2} \int_{0}^{2\pi} dx - \frac{1}{2} \int_{0}^{2\pi} cos(2kx)dx = \pi - \frac{1}{2} \bigl[\frac{sin(2kx)}{2k}\bigr]_{0}^{2\pi} = \pi,$

car $sin(4k\pi) = sin0 = 0$. La suite considérée au (d) est donc constante, égale à $\pi$ : sa limite vaut
$\pi /= 0$, ce qui contredit le (d).

L'hypothèse « $(b_{n})$ ne converge pas vers $0$ » est donc absurde. Avec (a) :

$n_{\rightarrow}lim_{+\infty}a_{n} = 0$ et $n_{\rightarrow}lim_{+\infty}b_{n} = 0.$

$\square$

**Commentaire du correcteur.** C'est le lemme de Cantor–Lebesgue. La chute repose sur un
calcul d'une ligne, mais il doit être écrit : affirmer « $\int_{0}^{2\pi} sin^{2} /= 0$ » sans donner la valeur $\pi$ laisse
la contradiction en suspens. Noter que $\varphi(n) \in \mathbb{N}^{\ast}$ est essentiel : pour un réel $\lambda > 0$ quelconque,
$\int_{0}^{2\pi} sin^{2}(\lambda x)dx$ ne vaut pas $\pi$ en général.
### Q29

**Stratégie.** Sous l'hypothèse de convergence absolue des coefficients, la série de fonctions converge
normalement sur $\mathbb{R}$ : on a le droit de l'intégrer terme à terme sur un segment. Les relations
d'orthogonalité des fonctions trigonométriques font alors tomber tous les termes sauf un.

$\Vert$ d **R** $u$ o **é** $n_{n}$ **d** $\Vert$ c $a_{\infty}$ u **c** n **t** $\leqslant$ i **i** f **o** o $\vert$ **n** $a$ rm$._{n}\vert$ é $+$ mC $\vert b$ e $o_{n}$ nn $\vert$ tv;,elsraugesrén $\mathbb{R}$ rciee. $\sum$ Snao $($ r $\vert$ sm $ao_{n}$ ma $\vert$ l $+$ em. $\vert$ e $bP_{n}$ e $\vert$ os$)$ tucrloantovfouenrtgc $n$ teiop $\in$ nar $\mathbb{N}$ nh $u^{\ast}$ ylpleeto,ttphoaèursteh, $x$ ydpo $\in$ ontc $\mathbb{R}$ h $\sum^{n}$ è,s $\vert$ e $uud_{n}($ ec $x$ ol$)$'n $\vert$ évn $\leqslant$ eorn $\vert$ g $a$ ce $é^{n}$ n. $\vert$ o $+$ rm $\vert ba^{n}$ l $\vert$ e,mdeonntc,

Relations d'orthogonalité. Pour $m \in \mathbb{Z}$, $\int_{0}^{2\pi} cos(mx)dx = 2\pi$ si $m = 0$ et $0$ sinon, et
$\int_{0}^{2\pi} sin(mx)dx = 0$ dans tous les cas. Les formules de linéarisation donnent alors, pour $n,k \in \mathbb{N}^{\ast}$
(en remarquant que $n + k \geqslant 2$ ne s'annule jamais) :

$\int_{0}^{2\pi} cos(nx)cos(kx)dx = \frac{1}{2} \int_{0}^{2\pi}\bigl(cos((n - k)x) + cos((n + k)x)\bigr)dx = \pi \delta_{n,k},$

$\int_{0}^{2\pi} sin(nx)cos(kx)dx = \frac{1}{2} \int_{0}^{2\pi}\bigl(sin((n + k)x) + sin((n - k)x)\bigr)dx = 0,$

$\int_{0}^{2\pi} sin(nx)sin(kx)dx = \frac{1}{2} \int_{0}^{2\pi}\bigl(cos((n - k)x) - cos((n + k)x)\bigr)dx = \pi \delta_{n,k},$

où $\delta_{n,k}$ vaut $1$ si $n = k$ et $0$ sinon.
Conclusion. Soit $k \in \mathbb{N}^{\ast}$. La série $\sum u_{n}$ converge uniformément sur le segment $[0,2\pi]$ et $x \mapsto$
$cos(kx)$ y est continue et bornée par $1$ : la série $\sum u_{n} cos(k\cdot)$ converge donc uniformément sur
$[0,2\pi]$, et ses termes sont continus. Le théorème d'intégration terme à terme d'une série de fonctions
continues uniformément convergente sur un segment s'applique :
$0 = \int_{0}^{2\pi} \Bigl(\sum_{n=1}^{+\infty}u_{n}(x)\Bigr)cos(kx)dx = \sum_{n=1 0}^{+\infty}\int^{2\pi} u_{n}(x)cos(kx)dx = \sum_{n=1}^{+\infty}\bigl(\pi a_{n}\delta_{n,k} + 0\bigr) = \pi a_{k}.$

De même, en intégrant contre $sin(kx)$, on obtient $0 = \pi b$ . Donc
$\frac{k}{\forall k \in \mathbb{N}^{\ast}, a = b = 0.}$

$k k$
$\square$

**C** puan **o** re **m** lian **m** vc **e** oo **n** cna **t** vt **a** ei **i** or **r** gn **e** env **d** ca **u** eguu **c** en **o**.i **r** f **r** oA **e** r **c** mu **t** te **e** re **u** s **r** ue**.** rxiglLee'nisncetegemr:veenlretssio(ornebl $\sum$ taetnio $\leftrightarrow$ unes $\int$ icdie'osprtathlreocgpooonnivnaetlritgnéeontdécoe:ivneeonllrtemdêatolreiet),êétetratebnljiuoesnstippfiaaéerr

linéarisation, en trois lignes, et non importées de la théorie des séries de Fourier, qui ne figure
pas au programme de la filière. Enfin, le cas $n = k$ doit être isolé — c'est lui qui produit le facteur
$\pi$ — et il faut vérifier que $n + k$ ne s'annule jamais, sans quoi un second terme apparaîtrait.
### Q30

$M$ **Ré** $>$ **da** $0$ **ct** t **i** e **o** l **n** q**.** ueD $\vert a$'a $\vert$ p $+$ rès $\vert b$ **Q** $\vert$ **2** $\leqslant$ **8**, $Ma_{n}$ po $\rightarrow$ ur $0$ toeutt $bn_{n}\in\rightarrow\mathbb{N}_{\ast}0$. :Alcoerss,dpeouuxrstuoiutets $x$ s $\in$ on $\mathbb{R}$ t ,donc bornées, et il existe
$n n$
$\vert f_{n}(x)\vert = \vert\frac{a_{n}}{n^{2}} cos(nx) + \frac{b_{n}}{n^{2}} sin(nx)\vert \leqslant \frac{\vert a_{n}\vert + \vert b_{n}\vert}{n^{2}} \leqslant \frac{M}{n^{2}},$ donc $\Vert f_{n}\Vert_{\infty} \leqslant \frac{M}{n^{2}}.$

La série de Riemann $\sum1/n^{2}$ converge ( $2 > 1$), donc $\sum\Vert f_{n}\Vert_{\infty}$ converge :

$\sum_{n\geqslant1}f_{n}$ converge normalement sur $\mathbb{R}.$

En particulier la convergence est uniforme sur $\mathbb{R}$ ; les $f_{n}$ étant continues, la somme $F$ est continue
sur $\mathbb{R}$, et $\Vert F\Vert_{\infty} \leqslant \sum_{n\geqslant1} M/n^{2} = M\pi^{2}/6 < +\infty$ : $F$ est bornée. $\square$

**Commentaire du correcteur.** Sans **Q28**, la question tombe : rien dans l'énoncé initial ne borne
$(a_{n})$ et $(b_{n})$, et c'est leur convergence vers $0$ qui fournit le majorant $M$. Il faut donc citer **Q28**
explicitement. On note au passage les deux conséquences qui serviront ensuite : $F$ est continue
(utilisé en **Q31**, où **Q20** l'exige) et $F$ est bornée (utilisé en **Q32**).
### Q31

**Stratégie.** Les sommes partielles $F_{N} = \sum_{n\leqslant N} f_{n}$ sont $\mathcal{C}^{\infty}$ et vérifient $F_{N}^{\prime\prime} = -S_{N}$ ; elles convergent
uniformément vers $F$ ( **Q30**). On transporte donc cette convergence au niveau des distributions par
**Q** do **2** n **6** n,eo $Tn_{\prime\prime}$ d $=$ éri $0$ v.eLdaeuqxuefostisiognrâ **Q** ce **20** à c **Q** o **2** nc **4** lu—t. c'est tout l'intérêt de la théorie — et l'hypothèse $S_{N} \rightarrow 0$

$F$

**Rédaction.** Posons $F_{N} = \sum_{n=1}^{N} f_{n}$ pour $N \in \mathbb{N}^{\ast}$.

1. Calcul de $T_{F_{N}}^{\prime\prime}$. Chaque $f_{n}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, donc $F_{N}$ aussi, et

$F_{N}^{\prime\prime}(x) = \sum_{n=1}^{N}\bigl(-\frac{a_{n}}{n^{2}} n^{2} cos(nx) - \frac{b_{n}}{n^{2}} n^{2} sin(nx)\bigr) = -\sum_{n=1}^{N}u_{n}(x) = -S_{N}(x).$

C(lionméamrieté $F_{N}$ dee $u$ t $F\mapsto_{N}^{\prime} T$ son).t de classe $\mathcal{C}^{1}$, deux applications de **Q15** donnent $T_{F_{N}}^{\prime\prime} = \bigl(T_{F_{N}}\prime \bigr)^{\prime} = T_{F_{N}}\prime\prime = -T_{S_{N}}$

$u$
2. Passage à la limite. D'après **Q30**, $F_{N} \rightarrow_{\mathcal{D}}F$ uniformément sur $\mathbb{R}$, toutes ces fonctions

étant continues. La question **Q26** donne $lim_{N} T_{F_{N}} = T_{F}$, puis deux applications de **Q24** donnent
$\prime\prime \mathcal{D} \prime\prime$
$lim_{N} T_{F_{N}} = T_{F}$, c'est-à-dire : pour toute $\varphi \in \mathcal{D}(\mathbb{R})$, nulle hors de $[-A,A]$,

$T_{F}^{\prime\prime}(\varphi) = -\int_{N\rightarrow+\infty -A}^{A}lim S_{N}(x)\varphi(x)dx.$

3. La limite est nulle. Par hypothèse, $(S_{N})$ converge simplement vers la fonction nulle sur
$\mathbb{R}$, donc $(S_{N}\varphi)$ converge simplement vers $0$ sur le segment $[-A,A]$. En passant à la limite sous
l'intégrale — c'est l'interversion que l'énoncé attend ici, licite par le théorème de convergence dominée
appliqué aux sommes partielles dès que celles-ci sont majorées sur $[-A,A]$ par une fonction intégrable
tinoduétepe $\varphi$ nd $\in$ an $\mathcal{D}$ t $($ e $\mathbb{R}$ d$)$ e, s $N$ oit; $T$ v $o_{\prime\prime}$ ir $=$ la $0$.remarque ci-dessous — on obtient $\int_{-A}^{A} S_{N}\varphi \rightarrow 0$, donc $T_{F}^{\prime\prime}(\varphi) = 0$ pour

$F$
4. Conclusion. $F$ est continue sur $\mathbb{R}$ ( **Q30**) et $T_{F}^{\prime\prime} = 0$ : la question **Q20** s'applique et

$F$ est affine : $\exists(c,d) \in \mathbb{R}^{2}, \forall x \in \mathbb{R}, F(x) = cx + d.$

$\square$

**Remarque.** L'étape 3 est le point délicat de toute la partie E, et il vaut mieux le nommer que le
maquiller. La convergence simple de $(S_{N})$ vers $0$ ne suffit pas, à elle seule, à faire passer la limite
suonuifsolr'minétémgernaltee:nle $N$ t,heétorlè'émneondceécno'nevnerfgoeunrnceitdpoamsi(nléees rséocmlammeesupnaertfioenllcetsiodn'uinnetésgérraibeltermigoanjoormanéttr $\vert$ i $S$ q $u^{N}$ e $\vert$

convergeant en tout point peuvent n'être localement pas bornées). La justification complète de cette
étape — lemme de Riemann sur les différences secondes, puis théorème de Schwarz sur les fonctions
continues à dérivée seconde généralisée nulle — dépasse largement le programme de la filière ; c'est
historiquement le cœur du théorème de Cantor. Rien de faux n'est affirmé pour autant : dès que l'on
ddiesp **Q** o **2** se **9**,d'ouùne $\vert S$ ma $\vert$ j $\leqslant$ oratio $($ n $\vert a\vert S\vert_{N}+\vert\vert\leqslant b g\vert)$ s—ur $[$ l$-$ a $A$ dé$,$ m $A]$ onavsterca $g$ tioinntécgi-rdaebslseu—s epstarcoemxepmlèptlee ;soeutsalepsohsyteproiothriè,selas
$N \sum n n$
conclusion de **Q34** montre que $S_{N}$ est identiquement nulle, de sorte que la domination est finalement
triviale.

**Commentaire du correcteur.** La force de la méthode mérite d'être soulignée : on ne dérive
jamais la série $\sum_{F}u_{n}$, dont rien ne garantit qu'elle définisse une fonction régulière ; on dérive la
distribution $T$ , opération toujours licite ( **Q14**) et compatible avec les limites ( **Q24**). Deux erreurs
de méthode à éviter : dériver terme à term $\sum_{\prime}$ e $f_{n}$ au sens des fonctions — le théorème correspondant
exigerait la convergence uniforme de $\sum f_{n}$, dont on ne sait rien — et oublier de vérifier que $F$ est
continue avant d'invoquer **Q20**, qui ne s'applique qu'aux fonctions continues.
### Q32

**Rédaction.** $F$ est bornée. La convergence de $\sum f_{n}$ est normale sur $\mathbb{R}$ ( **Q30**), donc pour tout
$x \in \mathbb{R}$
$\vert F(x)\vert = \vert\sum_{n=1}^{+\infty}f_{n}(x)\vert \leqslant \sum_{n=1}^{+\infty}\Vert f_{n}\Vert_{\infty} \leqslant M \sum_{n=1}^{+\infty} \frac{1}{n^{2}} = \frac{M\pi^{2}}{6} < +\infty,$

majorant indépendant de $x$ : $F$ est bornée sur $\mathbb{R}$.

$F$ est constante. D'après **Q31**, $F(x) = cx + d$. Si $c /= 0$, alors $\vert F(x)\vert = \vert cx + d\vert -_{x}-_{\rightarrow}-_{+}-_{\infty}\rightarrow +\infty$, ce
qui contredit le caractère borné de $F$. Donc $c = 0$ et

$F$ est constante, égale à $d.$
$\square$

**Commentaire du correcteur.** Le caractère borné ne tombe pas du ciel : c'est le sous-produit
direct de la convergence normale établie en **Q30** (la convergence uniforme seule ne donnerait pas
aussi immédiatement une borne explicite). Le raisonnement par l'absurde sur la pente est plus sûr
qu'un « donc $c = 0$ » elliptique.
### Q33

**Stratégie.** Une constante se lit sur une moyenne : on intègre $F$ sur une période complète $[0,2\pi]$,
où chaque $cos(n\cdot)$ et chaque $sin(n\cdot)$ est de moyenne nulle.

**Rédaction.** La série $\sum f_{n}$ converge uniformément sur le segment $[0,2\pi]$ (convergence normale,
**Q30**) et les $f_{n}$ y sont continues : le théorème d'intégration terme à terme sur un segment s'applique.
Or, pour $n \in \mathbb{N}^{\ast}$,

$\int_{0}^{2\pi} f_{n}(x)dx = \frac{a_{n}}{n^{2}} \int_{0}^{2\pi} cos(nx)dx+\frac{b_{n}}{n^{2}} \int_{0}^{2\pi} sin(nx)dx = 0,$

$\{ =\}\{_{0} \} \{ =\}\{_{0} \}$

donc $\int_{0}^{2\pi} F(x)dx = \sum_{n=1 0}^{+\infty}\int^{2\pi} f_{n}(x)dx = 0$. Mais $F$ est la constante $d$ ( **Q32**), donc $\int_{0}^{2\pi} F = 2\pi d$.

Ainsi $2\pi d = 0$, d'où $d = 0$ et
$F = 0$ sur $\mathbb{R}.$

$\square$

**Commentaire du correcteur.** La longueur $2\pi$ n'est pas un choix esthétique : c'est la seule pour
laquelle toutes les fonctions $cos(n\cdot)$ et $sin(n\cdot)$, $n \geqslant 1$, ont simultanément une intégrale nulle. Sur
$[0,\pi]$ par exemple, $\int_{0}^{\pi} sin(nx)dx /= 0$ pour $n$ impair, et l'argument s'effondre.
### Q34

**Stratégie.** Après division par $n^{2}$, les coefficients sont devenus absolument sommables : la série
$\sum f_{n}$ relève donc de **Q29**, dont toutes les hypothèses sont maintenant vérifiées grâce à **Q30** et **Q33**.

**Rédaction.** Posons $\alpha_{n} = \frac{a_{n}}{n^{2}}$ et $\beta_{n} = \frac{b_{n}}{n^{2}}$ pour $n \in \mathbb{N}^{\ast}$, de sorte que $f_{n}(x) = \alpha_{n} cos(nx) +$

$\beta_{n} sin(nx)$. Vérifi $\bigl($ ons que les suites $(\alpha_{n})$ e $\bigr)$ t $(\beta )$ satisfont les hypothèses de **Q29** :
• la série $\sum_{n\geqslant1} \alpha_{n} cos(nx) + \beta_{n} sin(nx) =\sum_{n\geqslant1}^{n} f_{n}(x)$ converge pour tout réel $x$ ( **Q30**) et sa

somme $F$ est la fonction nulle ( **Q33**) ;
• acovnecvelreg $M$ entd.e **Q30**, $\vert\alpha_{n}\vert \leqslant M/n^{2}$ et $\vert\beta_{n}\vert \leqslant M/n^{2}$, et $\sum1/n^{2}$ converge : les séries $\sum\vert\alpha_{n}\vert$ et $\sum\vert\beta_{n}\vert$

La démonstration de **Q29** s'applique donc mot pour mot aux suites $(\alpha_{n})$ et $(\beta_{n})$ et donne $\alpha_{n} =$
$\beta_{n} = 0$ pour tout $n \in \mathbb{N}^{\ast}$. En multipliant par $n^{2} /= 0$ :

$\forall n \in \mathbb{N}^{\ast}, a_{n} = b_{n} = 0.$

$\sum_{n\geqslant1}$ On $\bigl(a_{n}$ a $co$ a $s$ i $($ n $n$ s $x$ i $)$ d $+$ ém $bo_{n}$ n $s$ t $i$ r $n$ é $(nx$ le$)\bigr)$ thcéoonrvèemrgee de'nuntiocuitté pdoeintCadneto $\mathbb{R}$ r v:erssi $0$,uanleorssétroieustrsiegsoncoomeffiétcriieqnutes

sont nuls — sans aucune hypothèse de convergence absolue, ni même de convergence uniforme. En
particulier, par différence, deux séries trigonométriques convergeant en tout point vers une même
somme ont les mêmes coefficients : le développement trigonométrique d'une fonction, lorsqu'il existe
et converge partout, est unique. $\square$

**Commentaire du correcteur.** « Conclure » invite à énoncer le théorème obtenu, et pas seulement
à écrire $a_{n} = b_{n} = 0$ : c'est le point d'arrivée annoncé par le titre de la partie E. Deux vérifications
sont indispensables avant d'appliquer **Q29** : la convergence en tout point de $\sum f_{n}$ vers $0$ (elle
vient de **Q30** pour la convergence, de **Q33** pour la valeur $0$) et l'absolue sommabilité des nouveaux
coefficients. Enfin, la division par $n^{2}$ est réversible puisque $n \geqslant 1$ : c'est ce détail qui rend toute la
stratégie de régularisation opérante, et c'est pour cela que l'énoncé a choisi le poids $1/n^{2}$ — assez
fort pour rendre la série normalement convergente, assez inoffensif pour être annulé à la fin.
