# Copie IA — Mathématiques

CCINP, session 2026 — épreuve spécifique, filière TPC (code TPC1M)
Trois exercices indépendants : urnes et probabilité de non-arrêt; séries de Fourier et calcul
d'intégrales; noyaux et images des itérés d'un endomorphisme

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
de mathématiques de la filière TPC (millésime 2021) : c'est une copie IA, pas un corrigé du jury.
Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque question et les
exigences du programme; ils n'attribuent aucune statistique, aucune citation et aucun barème à un
rapport.

**Thème et fil directeur.** Les trois exercices sont indépendants et couvrent trois blocs distincts du
programme de seconde année.
L'exercice 1 pose une même question à trois protocoles d'urne : quelle est la probabilité de ne
jamais tirer la boule blanche? Un résultat préliminaire ramène cette probabilité à la limite de $P(E_{n})$,
où $E_{n}$ est l'événement « les $n$ premiers tirages sont tous noirs »; tout l'exercice consiste ensuite à
calculer cette limite pour trois vitesses de croissance du nombre de boules noires : croissance nulle
(loi géométrique), croissance géométrique (le nombre de noires double), croissance arithmétique (on
ajoute $c$ noires). Le fil directeur est le passage du produit à la somme par le logarithme : $-lnP(E_{n})$
est une somme partielle de série, et c'est la nature de cette série — convergente ou divergente — qui
décide si la boule blanche finit par sortir.
u $1)n^{2}$ dLeé'tevx $\sum$ eelor $($ cp$-$ ipc $1$ ee$)m^{n}2^{-}$ e $n^{1}$ d$/$ té $n$ v $e^{2}$ en,lopspéuprieise $x$ rgééi $\mapsto$ novme $\vert x$ éstt $\vert$ irteiqnluaseédrceioernndtièreôrelFéoduparaniresru,lenencraetlscitrueel ledexespsldiocemiutxem.ienLsteédgefirla $\sum$ ldeis $1$ re$/$ gc $n$ é $t^{2}$ ne,éur $\sum$ ralei $1$ sst$/$ ée $($ is $2$ c $n$ ivi $+$ lae

contrôle quantitatif du reste, qui remplace tout théorème d'interversion série/intégrale — absent du
programme TPC.
L'exercice 3 étudie les suites $(kerf^{k})$ et $(Imf^{k})$ : après un cas particulier $3 \times 3$ traité par changement de base, la partie II démontre le lemme du noyau/image stationnaire, c'est-à-dire l'existence
d'un $p$ tel que $1 \leq p \leq n$ tel que $E = ker(f^{p}) \oplus Im(f^{p})$. Le fil directeur est la formule du rang,
utilisée à chaque étape pour transformer une inclusion en égalité.

**Carte stratégique (lecture de la structure de l'énoncé).** Aucun barème n'est publié; les remarques ci-dessous portent sur l'architecture du sujet, pas sur la rentabilité des questions. L'énoncé
demande explicitement d'encadrer les réponses et annonce que « la présentation, la lisibilité, l'orthographe, la qualité de la rédaction, la clarté et la précision des raisonnements » comptent pour
une part importante.
— Trois exercices indépendants, en 4 heures et sans calculatrice : rien n'oblige à les traiter dans
l'ordre, et une partie entamée doit être finie — les questions y sont enchaînées.
— Points d'appui structurels. La question **Q1** sert aux trois parties de l'exercice 1 (elle est réutilisée
en Q3, Q7, Q10.b, Q11.c, Q12.b) : elle doit être écrite proprement une fois pour toutes. De même,
**Q9** conditionne tout ce qui suit dans la partie III, **Q14.b**– **Q15** conditionnent Q16, et **Q16.c**
( $T = \pi^{2}/12$) est la clé de Q18.e puis de Q19. Enfin **Q26.b** est le cœur de l'exercice 3 : Q29 n'en
est qu'une application à $f^{p}$.

— Passages techniques. Q6.c et Q12 reposent sur le même geste (logarithme d'un produit, puis
nature d'une série à termes positifs); Q11.b demande de manipuler des équivalents avec des
puissances et un quotient; Q18.b–d demande de la rigueur sur les intégrales généralisées.
— Deux points de vigilance sur le périmètre du programme TPC. (i) Le programme précise qu'aucun
théorème d'intégration par parties sur un intervalle quelconque n'est au programme : l'intégration
par parties demandée en Q19 doit être faite sur un segment $[0,A]$, puis on passe à la limite. (ii)
Les suites et séries de fonctions ne figurent pas au programme de TPC : la convergence de la
série de Fourier (Q15) se traite par le théorème de Dirichlet, en convergence simple, et non par
une convergence normale.
## Exercice 1 — Rang d'apparition de la première boule blanche

Dans tout l'exercice, $E_{0}$ désigne l'événement certain $\Omega$ (« les $0$ premiers tirages n'ont donné que
des boules noires »), de sorte que $u_{0} = P(E_{0}) = 1$; cette convention rend les formules valables dès
$n = 1$.

avant le tirage $k = 1$ avant le tirage $k = 2$ avant le tirage $k = 3$

Protocole I
$P($ blanche$) = 1_{2} P($ blanche$) = 1_{2} P($ blanche$) = 1_{2}$

Protocole II
$P($ blanche$) = 1_{2} P($ blanche$) = 1_{3} P($ blanche$) = 5^{1}$

Protocole III ( $c = 2$)
$P($ blanche$) = 1_{2} P($ blanche$) = 1_{4} P($ blanche$) = 6^{1}$

**Figure 1** – Composition de l'urne juste avant les trois premiers tirages, sachant que les tirages
précédents ont tous donné une boule noire (cercle blanc : boule blanche; disque noir : boule noire).
Le protocole III est illustré pour $c = 2$. La probabilité de tirer la blanche reste constante au protocole
I, décroît géométriquement au protocole II et seulement comme $1/(kc)$ au protocole III : c'est cette
différence de vitesse qui décide de tout l'exercice.

Préliminaires

**Question Q1.a)**

**Stratégie.** Un système complet d'événements est une famille d'événements deux à deux incompatibles dont la réunion est $\Omega$. On vérifie donc ces deux points séparément, en revenant à la définition
de $X$ : $X = k$ signifie « pr $e_{\ast}$ mière blanche au $k^{e}$ tirage », $X\bigl( = 0$ signifie « jamais de blanche » $\bigr)$.

**Rédaction.** Soit $n \in \mathbb{N}$ . Considérons la famille finie $(X = 1),(X = 2),...,(X = n),E_{n}$ .

Incompatibilité deux à deux. Pour $j /= k$ dans $\{1,...,n\}$, les événements $(X = j)$ et $(X = k)$ sont
incompatibles car $X$ est une application : un même $\omega$ ne peut avoir deux images. Pour $k \in \{1,...,n\}$,
si $\omega \in (X = k)$ alors le $k^{e}$ tirage a donné une boule blanche; comme $k \leq n$, l'un des $n$ premiers
tirages n'est pas noir, donc $\omega \in/ E_{n}$. Ainsi $(X = k) \cap E_{n} = \varnothing$.

Réunion égale à $\Omega$. Soit $\omega \in \Omega$. De deux choses l'une :
— si $X(\omega) \in \{1,...,n\}$, alors $\omega$ appartient à l'un des événements $(X = k)$, $1 \leq k \leq n$;
— sinon, $X(\omega) = 0$ (aucune blanche ne sort jamais) ou $X(\omega) > n$ (la première blanche sort strictement après le rang $n$). Dans les deux cas les $n$ premiers tirages ont bien eu lieu et n'ont donné
que des boules noires, donc $\omega \in E_{n}$.

La réunion des $n + 1$ événements est donc $\Omega$. Par conséquent

$\bigl((X = 1),(X = 2),...,(X = n),E_{n}\bigr)$ est un système complet d'événements.

$\square$

**Commentaire du correcteur.** Les deux points de la définition doivent être écrits : se contenter
de « c'est clair » est le premier piège. Le point réellement subtil est le cas $X(\omega) > n$ : on ne peut
pas se limiter à opposer « une blanche sort » et « aucune blanche ne sort », car une blanche peut
sortir après le rang $n$ — et l'événement $E_{n}$ la récupère. Noter aussi que la définition d'un système
complet n'exige pas que les événements soient de probabilité non nulle : $(X = k)$ peut très bien être
négligeable.

**Question Q1.b)**

**Stratégie.** Application directe de l'additivité de $P$ sur une réunion finie d'événements deux à
deux incompatibles, appliquée au système complet de Q1.a.
**Rédaction.** Soit $n \in \mathbb{N}^{\ast}$. Les événements $(X = 1),...,(X = n),E_{n}$ sont deux à deux incompatibles et de réunion $\Omega$ (Q1.a). L'additivité de la probabilité donne

$1 = P(\Omega) = \sum_{k=1}^{n}P(X = k) + P(E_{n}),$

c'est-à-dire
$\forall n \in \mathbb{N}^{\ast}, \sum_{k=1}^{n}P(X = k) = 1 - P(E_{n}).$

$\square$

**Commentaire du correcteur.** Une ligne suffit, à condition de nommer l'argument (additivité
pour une famille finie d'événements incompatibles). L'erreur à éviter est d'invoquer d'emblée la $\sigma$additivité sur une famille infinie : ici la famille est finie, et c'est précisément ce qui rend l'égalité
valable pour chaque $n$.

**Question Q1.c)**

**Stratégie.** On fait tendre $n$ vers $+\infty$ dans Q1.b. Le membre de gauche est la somme partielle
d'une série à termes positifs, dont la somme vaut $1 - P(X = 0)$ d'après la propriété rappelée.
On obtient donc que $P(E_{n})$ converge, de limite $P(X = 0)$ : l'équivalence demandée en découle
immédiatement.
**Rédaction.** La variable $X$ est à valeurs dans $\mathbb{N}$. La série $\sum_{k\geq0} P(X = k)$ est à termes positifs
et, par hypothèse, $\sum_{k=0}^{+\infty} P(X = k) = 1$; elle converge donc, et

$\sum_{k=1}^{+\infty}P(X = k) = \Bigl(\sum_{k=0}^{+\infty}P(X = k)\Bigr) - P(X = 0) = 1 - P(X = 0).$

D'après Q1.b, pour tout $n \in \mathbb{N}^{\ast}$, $\sum_{k=1}^{n}P(X = k) = 1 - P(E_{n})$. Le membre de gauche converge quand

$n \rightarrow +\infty$ vers $1 - P(X = 0)$; donc le membre de droite converge aussi, et

$n_{\rightarrow}lim_{+\infty}P(E_{n}) = P(X = 0).$

En particulier :
$P(X = 0) = 0 \Leftarrow\Rightarrow n_{\rightarrow}lim_{+\infty}P(E_{n}) = 0.$

$\square$

**Commentaire du correcteur.** On obtient bien plus que l'équivalence demandée : la limite de
$P$ Q7 $(E$. $n$ D$)$ euexxisptieègtoesuj:oujursstiefitervaquuteelxaascuteitmee $\bigl($ n $P$ t $(PE(_{n}X)\bigr)=$ co $0$ n$)$ v.erCg'ees(telclee créosnuvletragterepnafrocrecéquqeuil'aseurtareumtileisméberne

converge, pas par un argument de monotonie qui n'a pas encore été établi), et ne pas oublier de
retrancher le terme $k = 0$ de la somme totale.

**Partie I — Étude d'un premier protocole**

**Question Q2**

**Stratégie.** La boule noire est systématiquement remise : la composition de l'urne est invariante.
On calcule $P(X = k)$ par la formule des probabilités composées et on reconnaît la loi géométrique.
**Rédaction.** À chaque tirage, l'urne contient exactement une boule blanche et une boule noire :
c'est vrai initialement, et si un tirage donne une boule noire elle est remise, ce qui laisse la composition
inchangée (si le tirage donne la blanche, l'expérience s'arrête). Donc, pour tout $k \in \mathbb{N}^{\ast}$, sachant que
les $k - 1$ premiers tirages ont donné des boules noires,

$P_{E_{k-1}}(B_{k}) = \frac{1}{2}, P_{E_{k-1}}(N_{k}) = \frac{1}{2}.$

Soit $k \in \mathbb{N}^{\ast}$. Par définition de $X$, $(X = k) = N_{1}\cap N_{2}\cap\cdot\cdot\cdot\cap N_{k-1}\cap B_{k}$. Les événements $E_{1},...,E_{k-1}$
sont de probabilité non nulle (on le vérifie au fur et à mesure du calcul), donc la formule des
probabilités composées s'applique :

$P(X = k) = P(N_{1})P_{N1}(N_{2})\cdot\cdot\cdot P_{E_{k-2}}(N_{k-1})P_{E_{k-1}}(B_{k}) = \Bigl(\frac{1}{2}\Bigr)^{k-1} \times \frac{1}{2} = \Bigl(\frac{1}{2}\Bigr)^{k}.$

Ag $P$ éi $($ on $X$ msi,é $=$ tpr $k$ ioq$)$ uu,re $k$ td $\in$ oue $\mathbb{N}$ t $r_{\ast}$ a $k$ i:s $\in$ on $\mathbb{N}\frac{1}{2}^{\ast}$),, $P$ d $($ o $X$ nc $=P(kX) ==p0(1) -=p0)^{k-}$ e $t^{1}$ laavelcoi $p$ d $=$ e $X^{\frac{1}{2}}$. eDste epnltuisèr $\sum_{k=1}^{+\infty}$ ement $\bigl(d^{\frac{1}{2}}$ é $\bigr)c^{k}$ ri $=$ te $1$ pa(rsélreies

$X \hookleftarrow\rightarrow \mathscr{G}\bigl(\frac{1}{2}\bigr).$

$\square$

**Commentaire du correcteur.** Il ne suffit pas d'écrire « $X$ compte le rang du premier succès,
donc $X$ est géométrique » : encore faut-il justifier que la composition de l'urne — donc la probabilité
de succès — ne change pas d'un tirage à l'autre, ce qui est exactement ce que le protocole garantit
ici et ce que les protocoles II et III détruiront. La formule des probabilités composées exige des
conditionnements par des événements de probabilité non nulle : le signaler coûte une demi-ligne.

**Question Q3**

**Stratégie.** Deux voies équivalentes : la somme des $P(X = k)$, ou le préliminaire Q1.c. On donne
les deux, la seconde préparant les parties II et III.
**Rédaction.** D'après Q2, $\sum_{k=1}^{+\infty} P(X = k) = \sum_{k=1}^{+\infty} \bigl(\frac{1}{2}\bigr)^{k} = \frac{1/2}{1 - 1/2} = 1$. Comme $\sum_{k=0}^{+\infty} P(X =$

$k) = 1$, il reste
$P(X = 0) = 0.$

Vérification par le préliminaire. Ici $E_{n} = N_{1} \cap \cdot\cdot\cdot \cap N_{n}$ donne $P(E_{n}) = \bigl(\frac{1}{2}\bigr)^{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$, donc

$P(X = 0) = 0$ par Q1.c. $\square$

**Commentaire du correcteur.** Interprétation : avec ce protocole, on finit presque sûrement par
tirer la boule blanche. « Presque sûrement » et « toujours » ne sont pas synonymes : l'événement
$(X = 0)$ n'est pas vide, il est négligeable.

**Question Q4**

**Stratégie.** L'énoncé dispense de justification pour les formules générales; il reste à les appliquer
avec $p = \frac{1}{2}$.

**Rédaction.** Si $Y \hookleftarrow\rightarrow \mathscr{G}(p)$ avec $p \in]0,1[$, alors

$E(Y ) = \frac{1}{p}, V (Y ) = \frac{1 - p}{p^{2}}.$

Avec $p = \frac{1}{2}$ (Q2) :
$\frac{1}{2}$
$E(X) = \frac{1}{1/2} = 2, V (X) = \frac{1 -}{\bigl( \bigr)^{2}} = \frac{1/2}{1/4} = 2,$
$\frac{1}{2}$

soit
$E(X) = 2$ et $V (X) = 2.$
$\square$
**Commentaire du correcteur.** Le seul risque est de confondre la variance $\frac{1 - p}{p^{2}}$ avec l'écart

type ou avec $\frac{1}{p^{2}}$. Contrôle de cohérence : on attend en moyenne deux tirages pour voir la blanche,

ce qui est conforme à l'intuition d'un tirage à pile ou face.

**Partie II — Étude d'un deuxième protocole**

**Question Q5.a)**

**Stratégie.** Récurrence sur $k$ : on suit le nombre de boules noires, qui est remis puis doublé à
chaque échec.
**Rédaction.** Notons $m_{k}$ le nombre de boules noires présentes dans l'urne juste avant le $k^{e}$ tirage
(sachant que ce tirage a lieu, c'est-à-dire que les précédents ont tous donné une boule noire). Le
nombre de boules blanches, lui, vaut toujours $1$ : aucune boule blanche n'est jamais ajoutée ni
retirée tant que l'expérience continue.
Montrons par récurrence que $m_{k} = 2^{k-1}$ pour tout $k \in \mathbb{N}^{\ast}$.

— Initialisation. $m_{1} = 1 = 2^{0}$ : l'urne contient initialement une blanche et une noire.
— Hérédité. Supposons $m_{k} = 2^{k-1}$ pour un $k \in \mathbb{N}^{\ast}$. Si le $k^{e}$ tirage a lieu et donne une boule noire,
celle-ci est remise (l'urne contient de nouveau $2^{k-1}$ noires), puis le nombre de noires est multiplié
par deux : $m_{k+1} = 2 \times 2^{k-1} = 2^{k}$.

Conclusion :

juste avant le $k^{e}$ tirage, l'urne contient $1$ boule blanche et $2^{k-1}$ boules noires, soit $1 + 2^{k-1}$ boules.

$\square$

**Commentaire du correcteur.** Deux lectures fautives guettent : multiplier par deux avant de
remettre la noire (on trouverait $2^{k}-1$ noires), ou doubler le nombre total de boules (la blanche serait
dupliquée). L'énoncé est explicite : on multiplie par deux « le nombre de boules noires présentes
dans l'urne après la remise de la boule noire ».

**Question Q5.b)**

**Stratégie.** Écrire $E_{n}$ comme intersection des $N_{i}$, puis appliquer la formule des probabilités
composées avec les probabilités conditionnelles lues sur Q5.a.
**Rédaction.** Par définition, pour $n \in \mathbb{N}^{\ast}$,

$E_{n} = N_{1} \cap N_{2} \cap \cdot\cdot\cdot \cap N_{n} = \bigcap_{i=1}^{n}N_{i}.$

D'après Q5.a, sachant $E_{k-1}$, l'urne contient $1$ blanche et $2^{k-1}$ noires avant le $k^{e}$ tirage, et le tirage
se fait uniformément parmi ces $1 + 2^{k-1}$ boules :

$P_{E_{k-1}}(N_{k}) = \frac{2^{k-1}}{1 + 2^{k-1}} (k \in \mathbb{N}^{\ast}).$

Ces quantités étant strictement positives, tous les $P(E_{k})$ sont strictement positifs et la formule des
probabilités composées s'applique :

$u_{n} = P(E_{n}) = P(N_{1})P_{N1}(N_{2})P_{E2}(N_{3})\cdot\cdot\cdot P_{En-1}(N_{n}) = \prod_{k=1}^{n} \frac{2^{k-1}}{1 + 2^{k-1}}.$

Le changement d'indice $i = k - 1$ donne enfin

$u_{n} = P(E_{n}) = \prod_{i=0}^{n-1} \frac{2^{i}}{1 + 2^{i}} .$

$\square$

**Commentaire du correcteur.** L'énoncé demande explicitement d'« exprimer $E_{n}$ en fonction de
certains événements $B_{i}$ ou $N_{i}$ » : cette phrase fait partie de la réponse et ne doit pas être escamotée.
Le piège classique est d'écrire $P(E_{n}) = \prod P(N_{k})$ : les tirages ne sont pas indépendants ici, puisque
la composition de l'urne au $k^{e}$ tirage dépend de tout ce qui précède. C'est bien la formule des
probabilités composées, avec conditionnements emboîtés, qu'il faut invoquer. Contrôle : pour $n = 1$,
on retrouve $u_{1} = \frac{1}{2}$.

**Question Q6.a)**

**Stratégie.** Le quotient $u_{n+1}/u_{n}$ se lit directement sur le produit; il est strictement compris entre
$0$ et $1$.
**Rédaction.** Tous les facteurs $\frac{2^{i}}{1 + 2^{i}}$ sont strictement positifs, donc $u_{n} > 0$ pour tout $n \in \mathbb{N}^{\ast}$.

De plus
$\frac{u_{n+1}}{u_{n}} = \frac{2^{n}}{1 + 2^{n}} \in]0,1[ (n \in \mathbb{N}^{\ast}),$

puisque $0 < 2^{n} < 1 + 2^{n}$. Donc $u_{n+1} < u_{n}$ pour tout $n$ :

la suite $(u_{n})_{n\geq1}$ est strictement décroissante.

$\square$

**Commentaire du correcteur.** Le quotient n'a de sens que $\Bigl($ parce que $\Bigr)u_{n} > 0$ : le dire avant de
diviser. On peut aussi conclure par la différence $u_{n+1} - u_{n} = u_{n} \frac{2^{n}}{1+2^{n}} - 1 = -\frac{u_{n}}{1 + 2^{n}} < 0$, ce qui

évite la division.

**Question Q6.b)**

**Stratégie.** La décroissance et la positivité fournissent l'encadrement et, par le théorème de la
limite monotone, la convergence.
**Rédaction.** Pour tout $n \in \mathbb{N}^{\ast}$, $u_{n} > 0$; et comme $(u_{n})$ est décroissante (Q6.a), $u_{n} \leq u_{1} =$
$\frac{2^{0}}{1 + 2^{0}} = \frac{1}{2}$. Donc

$\forall n \in \mathbb{N}^{\ast}, 0 < u_{n} \leq \frac{1}{2},$

et $(u_{n})$ est bornée. Décroissante et minorée par $0$, elle converge d'après le théorème de la limite
monotone, vers un réel $\ell$. Le passage à la limite dans l'inégalité large $0 < u_{n} \leq \frac{1}{2}$ donne

$(u_{n})$ converge vers $\ell$ avec $0 \leq \ell \leq \frac{1}{2}.$

$\square$

**Commentaire du correcteur.** Le passage à la limite transforme l'inégalité stricte $u_{n} > 0$ en
inégalité large $\ell \geq 0$ : écrire $\ell > 0$ ici serait une faute — et ce serait d'ailleurs anticiper sur Q6.c.iii,
qui demande précisément un travail pour l'établir. C'est le point de rigueur de la question.

**Question Q6.c) i)**

**Rédaction.** Le développement limité $ln(1 + x) = x + o(x)$ en $0$ donne

$ln(1 + x)_{x}\sim_{\rightarrow0} x.$

$\square$

**Commentaire du correcteur.** L'équivalent n'est valable qu' **en** $0$; il sera appliqué en Q6.c.ii à
c $x$ e $=$ tte $2^{-}$ t $e^{i}$ nqduaintceenvderbsie $0$ nfvaeitrsp $0$ arqtiueadned l $i$'a $\rightarrow$ rgu $+$ m $\infty$ en, te.t en Q12.b à $x = \frac{1}{1+kc}$ qui tend aussi vers $0$. Vérifier

**Question Q6.c) ii)**

**Stratégie.** Le logarithme transforme le produit de Q5.b en somme; on reconnaît une somme
partielle, et l'équivalent de Q6.c.i ramène la nature de la série à celle d'une série géométrique.
**Rédaction.** Pour $n \in \mathbb{N}^{\ast}$, $u_{n} > 0$ donc $v_{n} = -ln(u_{n})$ est bien défini, et

$v_{n} = -ln\Bigl(\prod_{i=0}^{n-1} \frac{2^{i}}{1 + 2^{i}}\Bigr) = \sum_{i=0}^{n-1}ln\bigl(\frac{1 + 2^{i}}{2^{i}}\bigr) = \sum_{i=0}^{n-1}ln\bigl(1 + 2^{-i}\bigr).$

Ainsi

$v_{n} = \sum_{i=0}^{n-1}w_{i}$ est la somme partielle d'ordre $n$ de la série $\sum_{i\geq0}w_{i}, w_{i} = ln\bigl(1 + 2^{-i}\bigr).$

Étudions la nature de cette série. Pour tout $i \in \mathbb{N}$, $2^{-i} > 0$ donc $w_{i} > 0$ : la série est à termes
strictement positifs. De plus $2^{-i} -_{i}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0$, donc par Q6.c.i

$w_{i} = ln\bigl(1 + 2^{-i}\bigr)_{i\rightarrow}\sim_{+\infty} 2^{-i}.$

La série $\sum_{i\geq0} 2^{-i}$ est une série géométrique de raison $\frac{1}{2} \in]0,1[$ : elle converge. Par le théorème
de comparaison des séries à termes positifs (sous l'hypothèse d'équivalence), $\sum_{i\geq0} w_{i}$ converge. Ses
sommes partielles convergent, c'est-à-dire

$(v_{n})$ converge, vers $v = \sum_{i=0}^{+\infty}ln\bigl(1 + 2^{-i}\bigr) \in \mathbb{R}_{+}.$

$\square$

**Commentaire du correcteur.** Le théorème de comparaison par équivalence ne s'applique
qu'aux séries à termes positifs : la positivité de $w_{i}$ doit être écrite, ce n'est pas un détail de style.
Autre point : « la suite $(v_{n})$ converge » et « la série $\sum w_{i}$ converge » sont ici la même affirmation
— encore faut-il avoir identifié $v_{n}$ comme somme partielle, ce que l'énoncé demande explicitement.

**Question Q6.c) iii)**

**Stratégie.** On revient de $v_{n}$ à $u_{n}$ par l'exponentielle, continue et à valeurs strictement positives.
**Rédaction.** Par définition $v_{n} = -ln(u_{n})$, donc $u_{n} = e^{-vn}$ pour tout $n \in \mathbb{N}^{\ast}$. D'après Q6.c.ii,
$v_{n} \rightarrow v \in \mathbb{R}$. La fonction $exp$ étant continue sur $\mathbb{R}$,

$\ell =_{n\rightarrow}lim_{+\infty}u_{n} =_{n\rightarrow}lim_{+\infty}e^{-vn} = e^{-v}.$

Or l'exponentielle ne s'annule pas : $e^{-v} > 0$. Donc

$\ell = e^{-v} > 0,$ en particulier $\ell /= 0,$ et $0 < \ell \leq \frac{1}{2}.$

$\square$

**Commentaire du correcteur.** Tout repose sur la finitude de $v$ : si la série avait divergé, on
aLstuarricacotitemmepueanr $v$ t $a^{n}$ ips $\rightarrow$ oonsi $+$ tdi $\infty$ vese dàeetlu' $\ell$ éxv $=$ séint $0$ eum—ateinocnt'es«stejseatxmlaeacictseœmdueernbdtleacnle'ceqhxueeir»cs,iecuepn:reousdnéueriirseaédreiienvecQrogn1ev2ne.tbregpelanotuderéltlareiuspistre.outonceomleaIsIsIe.

**Question Q7**

**Stratégie.** Le préliminaire Q1.c relie $P(X = 0)$ à la limite de $P(E_{n})$, laquelle vaut $\ell$ d'après Q6.
plirméli **R** itme **é** iv **d** na **a** aui **c** tr **t** e $\ell$ **io** Q$/=$ **n** 1**.** $0$.c,Dao'affinprcrmoènsecQlquu5te.b $P$, $P(X(E=^{n})0)==u0^{n}$,seitetd'saepurleèms eQn6t.bsie $l$ t $imQ_{n}6_{\rightarrow}$. $c_{+}._{\infty}$ iii, $Pu(E_{n}^{n}\rightarrow) =\ell 0$ a.vCecom $\ell$ m$/=$ e $0$ c.etLtee

$P(X = 0) = \ell /= 0.$

Interprétation. Avec ce protocole, il y a une probabilité strictement positive de ne jamais tirer la
boule blanche : l'expérience peut se poursuivre indéfiniment sans jamais s'arrêter, et cela n'est pas
un événement négligeable. La raison est quantitative : la probabilité de tirer la blanche au $k^{e}$ tirage
vaut $\frac{1}{1 + 2^{k-1}}$, qui décroît géométriquement ; la somme $\sum_{k} \frac{1}{1+2^{k-1}}$ converge, et les chances cumulées

de succès restent bornées. Numériquement, $\ell = \prod_{i\geq0} \frac{2^{i}}{1+2^{i}} \approx 0,21$ : environ une expérience sur cinq
ne s'arrête jamais. $\square$

**Commentaire du correcteur.** Ici $X$ n'est pas une variable géométrique et $\sum_{k\geq1} P(X = k) =$
$1 - \ell < 1$ : la loi de $X$ charge véritablement la valeur $0$. C'est l'occasion de rappeler que rien
n'impose à une variable aléatoire discrète de « valoir quelque chose de fini presque sûrement »
lorsque l'expérience elle-même peut ne pas s'arrêter. La valeur numérique $0,21$ n'est évidemment pas
exigible sans calculatrice; seul $\ell \in]0, \frac{1}{2}]$ l'est.

**Partie III — Étude d'un troisième protocole**

**Question Q8**

**Stratégie.** On décrit la composition de l'urne avant chacun des trois premiers tirages, puis on
applique la formule des probabilités composées à $(X = 3) = N_{1} \cap N_{2} \cap B_{3}$.

**Rédaction.** Avec ce protocole, chaque échec ajoute $c$ boules noires (la noire tirée étant remise).
Donc :
— avant le $1^{er}$ tirage : $1$ blanche, $1$ noire, soit $2$ boules;
— avant le $2^{e}$ tirage (sachant $N_{1}$) : $1$ blanche, $1 + c$ noires, soit $2 + c$ boules;
— avant le $3^{e}$ tirage (sachant $N_{1} \cap N_{2}$) : $1$ blanche, $1 + 2c$ noires, soit $2 + 2c$ boules.

Comme $(X = 3) = N_{1} \cap N_{2} \cap B_{3}$ et que $P(N_{1}) > 0$, $P(N_{1} \cap N_{2}) > 0$, la formule des probabilités
composées donne

$P(X = 3) = P(N_{1})P_{N1}(N_{2})P_{N1\cap N2}(B_{3}) = \frac{1}{2} \times \frac{1 + c}{2 + c} \times \frac{1}{2 + 2c} = \frac{1 + c}{2(2 + c) \times 2(1 + c)}.$

Comme $c \in \mathbb{N}^{\ast}$, $1 + c /= 0$ et on peut simplifier :

$P(X = 3) = \frac{1}{4(2 + c)}.$

$\square$

**Commentaire du correcteur.** Le facteur $2+2c = 2(1+c)$ est ce qui autorise la simplification :
l'oublier laisse une expression non simplifiée qui ne correspond pas à la forme imposée. Contrôle de
cohérence : pour $c = 1$ on trouve $\frac{1}{12} = \frac{1}{3\times4}$, conforme à la formule $P(X = n) = \frac{1}{n(n+1)}$ démontrée
en Q10.c.

**Question Q9**

**Stratégie.** Même schéma qu'en Q5.b : composition de l'urne par récurrence, puis probabilités
composées.
**Rédaction.** Montrons d'abord par récurrence que, pour tout $k \in \mathbb{N}^{\ast}$, l'urne contient $1$ boule
blanche et $1 + (k - 1)c$ boules noires juste avant le $k^{e}$ tirage (sachant que ce tirage a lieu), soit
$2 + (k - 1)c$ boules au total.

— Initialisation. Pour $k = 1$ : $1$ blanche et $1 + 0 = 1$ noire, c'est la composition initiale.
— Hérédité. Si l'urne contient $1 + (k - 1)c$ noires avant le $k^{e}$ tirage et que celui-ci donne une noire,
on la remet et on ajoute $c$ noires : il y en a alors $1+(k -1)c+c = 1+kc$ avant le $(k +1)^{e}$ tirage.
Le nombre de blanches reste $1$.
Le tirage étant uniforme, on en déduit, pour tout $k \in \mathbb{N}^{\ast}$,

$P_{E_{k-1}}(N_{k}) = \frac{1 + (k - 1)c}{2 + (k - 1)c} > 0.$

Tous les $P(E_{k})$ sont donc strictement positifs, et la formule des probabilités composées appliquée à
$E_{n} = \bigcap_{k=1}^{n} N_{k}$ donne $n_{-1}$
$P(E_{n}) = \prod_{k=1}^{n} \frac{1 + (k - 1)c}{2 + (k - 1)c} \prod_{k=0}^{k =k-1}= \frac{1 + kc}{2 + kc},$
$\prime$

soit
$\forall n \in \mathbb{N}^{\ast}, P(E_{n}) = \prod_{k=0}^{n-1} \frac{1 + kc}{2 + kc}.$

$\square$

**Commentaire du correcteur.** Le décalage d'indice est la seule difficulté formelle : le facteur
d'indice $k$ correspond au tirage numéro $k + 1$. Un contrôle immédiat : pour $n = 1$, le produit vaut
$\frac{1}{2}$, ce qui est bien $P(N_{1})$; et $P(E_{2}) \times P_{E2}(B_{3})$ redonne la valeur de Q8.

**Question Q10.a)**

**Stratégie.** Pour $c = 1$, le produit est télescopique.
**Rédaction.** Pour $c = 1$, la formule de Q9 s'écrit

$P(E_{n}) = \prod_{k=0}^{n-1} \frac{1 + k}{2 + k} = \frac{1}{2} \times \frac{2}{3} \times \frac{3}{4} \times \cdot\cdot\cdot \times \frac{n}{n + 1}.$

Le numérateur du facteur d'indice $k$ est le dénominateur du facteur d'indice $k - 1$ : tous les termes
se simplifient sauf le premier numérateur et le dernier dénominateur. Plus formellement,

$\prod_{k=0}^{n-1} \frac{k + 1}{k + 2} = \frac{\prod_{k=0}(k + 1)}{n-1 (k + 2)} = \frac{n!}{(n + 1)!/1!} = \frac{n!}{(n + 1)!} = \frac{1}{n + 1},$
$n-1$

$\prod_{k=0}$

soit
$\forall n \in \mathbb{N}^{\ast}, P(E_{n}) = \frac{1}{n + 1} (c = 1).$

$\square$

**Commentaire du correcteur.** La rédaction par quotient de factorielles vaut mieux que les
points de suspension : elle est exacte et vérifiable. Contrôle : $P(E_{1}) = \frac{1}{2}$, $P(E_{2}) = \frac{1}{3}$, ce qui est bien
$\frac{1}{2} \times \frac{2}{3}$.

**Question Q10.b)**

**Rédaction.** D'après Q10.a, $P(E_{n}) = \frac{1}{n + 1} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$. Le préliminaire Q1.c donne alors

$P(X = 0) = 0 (c = 1).$
$\square$

**Commentaire du correcteur.** Contraste à retenir : avec une seule boule noire ajoutée à chaque
échec, la blanche finit presque sûrement par sortir, alors que le doublement de la partie II laissait
une probabilité $\ell > 0$ de ne jamais la voir.

**Question Q10.c)**

**Stratégie.** On applique la formule des probabilités composées à $(X = n) = E_{n-1} \cap B_{n}$, en
utilisant Q10.a pour $P(E_{n-1})$ et la composition de l'urne pour la probabilité conditionnelle.
**Rédaction.** Soit $n \in \mathbb{N}^{\ast}$. Avec la convention $E_{0} = \Omega$, la formule de Q10.a vaut aussi pour $n = 0$ :
$P(E_{0}) = \frac{1}{0+1} = 1$. On a $(X = n) = E_{n-1} \cap B_{n}$ et $P(E_{n-1}) = \frac{1}{n} > 0$, donc

$P(X = n) = P(E_{n-1}) \times P_{En-1}(B_{n}).$
D'après Q9 avec $c = 1$, avant le $n^{e}$ tirage l'urne contient $1$ blanche et $1 + (n - 1)$ noires, soit $n + 1$
boules; donc $P_{En-1}(B_{n}) = \frac{1}{n + 1}$. Ainsi

$\forall n \in \mathbb{N}^{\ast}, P(X = n) = \frac{1}{n} \times \frac{1}{n + 1} = \frac{1}{n(n + 1)}.$

Contrôle. $\sum_{n=1}^{N} \frac{1}{n(n + 1)} = \sum_{n=1}^{N}\bigl(\frac{1}{n} - \frac{1}{n + 1}\bigr) = 1 - \frac{1}{N + 1} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1$ : la somme des $P(X = n)$ vaut

$1$, en accord avec $P(X = 0) = 0$ (Q10.b). $\square$

**Commentaire du correcteur.** Le cas $n = 1$ mérite une mention : il faut $E_{0} = \Omega$ et $P(E_{0}) = 1$,
et l'on retrouve bien $P(X = 1) = \frac{1}{2}$. Le contrôle par la somme télescopique n'est pas demandé mais
il valide d'un coup Q10.a, Q10.b et Q10.c.

**Question Q10.d)**

**Stratégie.** Par définition, $X$ admet une espérance si la série $\sum_{n} nP(X = n)$ converge absolument. Les termes étant positifs, cela revient à sa convergence.
**Rédaction.** $X$ est à valeurs dans $\{0\}\cup\mathbb{N}^{\ast}$ et le terme correspondant à la valeur $0$ est nul. La série
à étudier est donc $\sum_{n\geq1} nP(X = n)$, à termes positifs (donc convergence et convergence absolue
coïncident). D'après Q10.c,

$nP(X = n) = \frac{n}{n(n + 1)} = \frac{1}{n + 1} (n \in \mathbb{N}^{\ast}).$

Or $\frac{1}{n + 1} n_{\rightarrow}\sim_{+\infty} \frac{1}{n}$, terme général de la série de Riemann d'exposant $\alpha = 1$, qui diverge. Par le

théorème de comparaison des séries à termes positifs, $\sum_{n\geq1} \frac{1}{n+1}$ diverge. Conclusion :

$X$ n'admet pas d'espérance $(c = 1).$

$\square$

**Commentaire du correcteur.** Répondre « oui, $E(X) = +\infty$ » serait inexact au sens du
programme : l'espérance est définie comme la somme d'une série absolument convergente, sans quoi
la variable n'a pas d'espérance. On peut aussi invoquer directement la série harmonique, à condition
de justifier le décalage d'indice. Résultat frappant : la blanche sort presque sûrement (Q10.b), mais
le temps d'attente moyen est infini.

**Question Q11.a)**

**Stratégie.** Pour $c = 2$, le produit fait apparaître les entiers impairs au numérateur et les pairs
au dénominateur; on les exprime avec des factorielles.
**Rédaction.** Pour $c = 2$ et $n \in \mathbb{N}^{\ast}$, la formule de Q9 donne

$P(E_{n}) = \prod_{k=0}^{n-1} \frac{1 + 2k}{2 + 2k} = \frac{1 \times 3 \times 5 \times \cdot\cdot\cdot \times (2n - 1)}{2 \times 4 \times 6 \times \cdot\cdot\cdot \times (2n)}.$

Au dénominateur, on met $2$ en facteur dans chacun des $n$ facteurs :

$\prod_{k=1}^{n}(2k) = 2^{n} n!.$

Au numérateur, on complète le produit des impairs par celui des pairs :

$\Bigl(\prod_{k=1}^{n}(2k - 1)\Bigr) \times \Bigl(\prod_{k=1}^{n}(2k)\Bigr) = (2n)! =\Rightarrow \prod_{k=1}^{n}(2k - 1) = \frac{(2n)!}{2^{n} n!}.$

Par quotient,
$P(E_{n}) = \frac{(2n)!}{2^{n} n!} \times \frac{1}{2^{n} n!}$

soit
$\forall n \in \mathbb{N}^{\ast}, P(E_{n}) = \frac{(2n)!}{2^{2n} (n!)^{2}} (c = 2).$

$\square$
**Commentaire du correcteur.** L'identité « produit des impairs $= \frac{(2n)!}{2^{n}n!}$ » se redémontre en deux
lignes comme ci-dessus; l'invoquer sans preuve, c'est utiliser un résultat qui n'est pas au programme.
Contrôle : $n = 1$ donne $\frac{2!}{4\times1} = \frac{1}{2}$ ; $n = 2$ donne $\frac{24}{16\times4} = \frac{3}{8}$, ce qui est bien $\frac{1}{2} \times \frac{3}{4}$.

**Question Q11.b)**

**Stratégie.** On substitue l'équivalent admis dans $(2n)!$ et dans $(n!)^{2}$, puis on fait le quotient. Les
opérations utilisées — produit, quotient, puissances — sont précisément celles que le programme
autorise sur les équivalents.
$n+_{2}^{1} -n$
**Rédaction.** L'hypothèse est $n!_{n\rightarrow}\sim_{+\infty} K n e$ . Comme $n! > 0$ et que l'équivalence conserve
le signe, $K > 0$.
Numérateur. L'équivalence $\frac{n!}{Kn^{n+1/2}e^{-n}} \rightarrow 1$ appliquée à la suite extraite d'indices pairs donne

$2n+_{2}^{1} -2n$
$(2n)!_{n\rightarrow}\sim_{+\infty} K (2n) e .$

Dénominateur. Par compatibilité de l'équivalence avec les puissances,

$(n!)^{2} n_{\rightarrow}\sim_{+\infty} K^{2} n^{2n+1} e^{-2n},$ donc $2^{2n}(n!)^{2} n_{\rightarrow}\sim_{+\infty} 2^{2n}K^{2}n^{2n+1}e^{-2n}.$

Par compatibilité de l'équivalence avec le quotient (les termes ne s'annulent pas),

$1 1 1 1 1$
$P(E_{n})_{n\rightarrow}\sim_{+\infty} \frac{K (2n)^{2n+}2 e^{-2n}}{2^{2n} K^{2} n^{2n+1} e^{-2n}} = \frac{K 2^{2n+}2 n^{2n+}2}{2^{2n} K^{2} n^{2n+1}} = \frac{22}{K} n^{-}2,$

c'est-à-dire
$\sqrt{2}$
$P(E_{n})_{n\rightarrow}\sim_{+\infty} K\sqrt{n}$ et donc $n_{\rightarrow}lim_{+\infty}P(E_{n}) = 0 (c = 2).$

$\square$
$2n+_{2}^{1} 2n+_{2}^{1}$
**Co** $m_{1}$ **mentai** $r_{1}$ **e du** $c_{1}$ **orrecteur.** Trois écueils. (i) $(2n)$ n'est pas $2n$ : il faut développer
$(2n)^{2n+}2 = 2^{2n+}2n^{2n+}2$, et c'est le $2^{2n}$ ainsi produit qui annule celui du dénominateur. (ii) Les
exponentielles $e^{-2n}$ se simplifient exactement — ne pas les « négliger », les simplifier. (iii) La limite
se déduit de l'équiva $\surd$ lent parce que l'équivalence conserve la limite. Pour information (hors sujet
ici) : la valeur $K = 2\pi$ de la formule de Stirling donne $P(E_{n}) \sim \surd\frac{1}{\pi n}$, ce qui est cohérent avec les
valeurs numériques de la figure ci-dessous; l'énoncé n'exige aucune connaissance de $K$.

**Question Q11.c)**

**Rédaction.** D'après Q11.b, $lim_{n\rightarrow+\infty} P(E_{n}) = 0$. Le préliminaire Q1.c donne alors

$P(X = 0) = 0 (c = 2).$

$\square$

**Commentaire du correcteur.** La décroissance vers $0$ est ici bien plus lente qu'au cas $c = 1$
( $\sim n^{-1/2}$ contre $\sim n^{-1}$), mais la conclusion probabiliste est la même : ce qui compte n'est pas la
vitesse, c'est le fait que la limite soit nulle.

$0,5$ protocole II (doublement)
protocole III, $c = 2$
$0,4$ protocole III, $c = 1$
$\ell \approx 0,21$
$)_{n}$
$0,3$
$E($
$P$
$0,2$

$0,1$

$0$
$1 2 3 4 5 6 7 8 9 10 11 12$
$n$

**Figure 2** – Les douze premières valeurs de $P(E_{n})$ pour les protocoles II et III. Le protocole II
(doublement des noires) stagne au-dessus de la valeur $\ell > 0$ : l'événement « jamais de blanche
» garde une probabilité strictement positive. Les deux courbes du protocole III tendent vers $0$,
$\surd$
lentement ( $\sim 1/ \pi n$ pour $c = 2$, $\sim 1/n$ pour $c = 1$).

**Question Q12.a)**

**Stratégie.** Même transformation qu'en Q6.c.ii : logarithme du produit de Q9, puis mise sous la
forme $ln(1 + \cdot)$. $\ast \bigl( \bigr)$
**Rédaction.** Soit $n \in \mathbb{N}$ . D'après Q9, $P(E_{n}) > 0$, donc $S_{n} = -ln P(E_{n})$ est bien défini et

$S_{n} = -ln\Bigl(\prod_{k=0}^{n-1} \frac{1 + kc}{2 + kc}\Bigr) = \sum_{k=0}^{n-1}ln\bigl(\frac{2 + kc}{1 + kc}\bigr).$

Or, pour tout $k \in \mathbb{N}$ (et $c \in \mathbb{N}^{\ast}$, donc $1 + kc \geq 1 > 0$),

$\frac{2 + kc}{1 + kc} = \frac{(1 + kc) + 1}{1 + kc} = 1 + \frac{1}{1 + kc}.$

D'où $\bigl( \bigr)$
$\forall n \in \mathbb{N}^{\ast}, S_{n} = \sum_{k=0}^{n-1}ln 1 + \frac{1}{1 + kc} .$

$\square$

**Commentaire du correcteur.** La décomposition $\frac{2+kc}{1+kc} = 1 + \frac{1}{1+kc}$ est le geste attendu : elle
prépare exactement l'emploi de l'équivalent $ln(1 + x) \sim x$ de Q6.c.i. Il faut aussi dire pourquoi le
logarithme est licite : $P(E_{n}) > 0$ et $1 + kc > 0$.

**Question Q12.b)**

**Stratégie.** Série à termes positifs, équivalent en $\frac{1}{ck}$, comparaison à la série harmonique : divergence, donc $S_{n} \rightarrow +\infty$ et $P(E_{n}\Bigl() = e^{-Sn} \Bigr)\rightarrow 0$.

**Rédaction.** Posons $t = ln 1 + \frac{1}{1+kc}$ pour $k \in \mathbb{N}$, de sorte que $S_{n} = \sum_{k=0}^{n-1} t_{k}$. Comme $\frac{1}{1+kc} > 0$,
on a $t_{k} > 0$ : la série $\sum_{k\geq0}^{k} t_{k}$ est à termes strictement positifs.

Quand $k \rightarrow +\infty$, $\frac{1}{1+kc} \rightarrow 0$, donc par Q6.c.i

$t_{k} k_{\rightarrow}\sim_{+\infty} \frac{1}{1 + kc}.$

De plus $\frac{1/(1 + kc)}{1/(ck)} = \frac{ck}{1 + ck} -_{k}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 1$, donc $\frac{1}{1 + kc} k_{\rightarrow}\sim_{+\infty} \frac{1}{ck}$ et, par transitivité,

$t_{k} k_{\rightarrow}\sim_{+\infty} \frac{1}{c} \cdot \frac{1}{k}.$

La série $\sum_{k\geq1} \frac{1}{k}$ est la série de Riemann d'exposant $1$ : elle diverge, donc $\sum_{k\geq1} \frac{1}{ck}$ diverge aussi
( $c > 0$). Par le théorème de comparaison des séries à termes positifs, $\sum_{k\geq0} t_{k}$ diverge. Ses sommes
partielles étant croissantes (termes positifs) et non majorées,

$S_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow +\infty.$

Par composition avec $exp$, $P(E_{n}) = e^{-Sn} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$, et le préliminaire Q1.c donne

$P(X = 0) = 0$ pour tout $c \in \mathbb{N}^{\ast}.$

Cohérence. Pour $c = 1$, Q10.b donnait $P(X = 0) = 0$; pour $c = 2$, Q11.c donnait $P(X = 0) = 0$. Le
résultat général les contient tous deux :

oui, ce résultat est cohérent avec Q10 et Q11.

$\square$

c $+$ e $\infty$ q **C** u(i **o** e **m** ellxe **m** isges **e** o **n** dn **t** et **a** dc **ir** riro **e** eis **d** sq **u** aune **c** te **o** les **r** s **r** e **e** sto **c** nm **t** o **e** mn **u** e **r** ms**.** aLpjaaorrctéoieensllc)e.lsuLsdieo'uncno«ent $($ sr $S$ éa $r^{n}$ sit$)$ eeddaiivvveeercrggeQen»6t.enc.eàiistmueffirémrtitepesadsp'o:êstiilrtefiafséucttrei $S$ n $t^{n}$ d:e $\rightarrow$ dnatn $+$ vs $\infty$ erles,

protocole II le terme général était $ln(1+2^{-i}) \sim 2^{-i}$, sommable, alors qu'ici il est $\sim \frac{1}{ck}$, non sommable.
Toute la différence entre « l'expérience peut ne jamais s'arrêter » et « elle s'arrête presque sûrement
» tient à ce changement de vitesse. Enfin, on remarquera que la constante $c$ n'intervient pas dans la
conclusion : ajouter mille boules noires à chaque échec ne suffit pas, il faudrait les multiplier.
## Exercice 2 — Série de Fourier de $x \mapsto \vert x\vert$ et calcul d'intégrales

**Partie I — Décomposition en série de Fourier, sommes de séries numériques**

**Question Q13**

**Stratégie.** La fonction est affine par morceaux sur une période; on la reproduit par $2\pi$périodicité. La parité se vérifie d'abord sur $[-\pi,\pi]$, puis se propage à $\mathbb{R}$ par périodicité.

àà $\left(0-$ **R**$,\pi0$ **é**$,)$ **d** $\pi$ e **a**$)$ t, **c** $($ e **t** $0$ t **i**$,$ **o** $0$ s **n** u$)$**.** ràS $[(\pi$ u $\pi,$ r$,2[\pi\pi-)]\pi$.i$,$ Ll $\pi$ ajo$]$, $2$ in $f\pi$ t $($-p $x(\pi$ é$)$ r$,=$ i $\pi$ o$)$ d $\vert x$ iàc $\vert$ i $($:t $2$ éle $\pi$ r$,$ ge $0$ pr$)$ ar.poOdhuenietoscbtetliamenroéttuiufnni:ossnuigrdne $[$ a$-$ sl $2$ d« $\pi$ eut$,$ r$-$ xia $\pi$ sne$]$ gglumelageinrratesp»hj,oeicgjoonniantnitnt $($ u$-(-$ s $2$ u $\pi\pi$ r$,,\mathbb{R}\pi0\right)$,

de valeur maximale $\pi$ atteinte en les points $\pi + 2k\pi$ et de valeur minimale $0$ atteinte en les points
$2k\pi$ ( $k \in \mathbb{Z}$).

$y$

$\pi$

$y = f(x)$

$x$
$-2\pi -\pi 0 \pi 2\pi$

**Figure 3** – Graphe de $f$ sur $[-2\pi,2\pi]$ : signal triangulaire, continu sur $\mathbb{R}$, de période $2\pi$, de
maximum $\pi$ en $\pm\pi$ et de minimum $0$ en $0$ et $\pm2\pi$. Le graphe est symétrique par rapport à l'axe des
ordonnées : $f$ est paire.

$x$ pa $\in$ rP $2\mathbb{R}$ a $\pi$ r-qiputééer.licoPodoniuqcriuteé $x$,: $\in$ il $[$ e$-$ x $\pi$ is$,$ t $\pi$ e$]$, $k$ o $\in$ n $\mathbb{Z}$ a t$-$ el $x$ q $\in$ ue $[-y\pi=,\pi x] -$ et $2fk(\pi-\in x)] -=\pi\vert,-\pi]x$. $\vert$ A $=$ lor $\vert$ s $x\vert-=y \in f([x-)$. $\pi,$ S $\pi$ o $[$ it $\subset$ m $[-$ ai $\pi$ nt$,$ e $\pi$ n$]$ aentt,

$f(-x) = f(-x + 2k\pi) = f(-y) = \vert - y\vert = \vert y\vert = f(y) = f(x - 2k\pi) = f(x).$

Donc
$f$ est paire sur $\mathbb{R}.$

Elle n'est pas impaire : si elle l'était, on aurait $f(x) = -f(-x) = -f(x)$ pour tout $x$, donc $f \equiv 0$,
ce qui est faux car $f(\pi) = \pi /= 0$. Donc

$f$ n'est pas impaire.

$\square$

**Commentaire du correcteur.** Deux exigences de tracé : nommer les axes et faire figurer les
points remarquables ( $\pm\pi$, $\pm2\pi$, la valeur $\pi$). Deux exigences de raisonnement : la parité doit être
éettalbalineosnu-rim $\mathbb{R}$ ptaoruittéensetiedré(mlaonfotrrme uplaer $\vert x$ u $\vert$ nnceovnaturet-eqxueemsuprleu,npeapsépraiord«e,oilnfaleutvpoiatssseurrplaerdlaespsiénrio»d. iPciitèég)e,

de vocabulaire : une fonction paire non nulle ne peut pas être impaire, mais l'argument correct est
celui écrit ci-dessus.

**Question Q14.a)**

**Stratégie.** L'intégrande est pair, ce qui divise le travail par deux; puis intégration par parties
sur un segment (elle est au programme dans ce cadre).
et c **R** on **é** t **d** in **a** u **c** e **ti** s **o** u **n** r**.** $[-$ So $\pi$ i$,$ t $\pi n]$, $\in$ do $\mathbb{N}n^{\ast}$ c. La fonction $x \mapsto \vert x\vert cos(nx)$ est paire (produit de deux fonctions paires)

$\int_{-\pi}^{\pi} \vert x\vert cos(nx)dx = 2\int_{0}^{\pi} xcos(nx)dx.$

Les fonctions $x \mapsto x$ et $x \mapsto \frac{sin(nx)}{n}$ sont de classe $\mathscr{C}^{1}$ sur le segment $[0,\pi]$; l'intégration par parties
donne $\bigl[ \bigr]_{\pi}$
$\int_{0}^{\pi} xcos(nx)dx = x \frac{sin(nx)}{n} - \int_{0}^{\pi} \frac{sin(nx)}{n} dx.$

$0$
Comme $sin(n\pi) = 0$, le crochet est nul, et

$-\frac{1}{n} \int_{0}^{\pi} sin(nx)dx = -\frac{1}{n} \bigl[-\frac{cos(nx)}{n}\bigr]_{0}^{\pi} = \frac{1}{n^{2}}\bigl(cos(n\pi) - cos0\bigr) = \frac{(-1)^{n} - 1}{n^{2}}.$

En multipliant par $2$ :

$\forall n \in \mathbb{N}^{\ast}, \int_{-\pi}^{\pi} \vert x\vert cos(nx)dx = \frac{2\bigl((-1)^{n} - 1\bigr)}{n^{2}}.$

$\square$

**Commentaire du correcteur.** L'intégration par parties porte ici sur un segment, cadre où
le théorème est au programme; ce point deviendra crucial en Q19. Erreurs classiques : oublier le
facteur $2$ issu de la parité, ou se tromper de signe dans $\int_{2} sin(nx)dx = -\frac{cos(nx)}{n}$. Contrôle : pour $n$
rpeasisreml'ibnlteég»raàle $\pi$ e$/$ s $2$ tmnuoilnles, upnoucros $n$ iniums.pair elle vaut $-4/n$ , ce qui est cohérent avec le fait que $\vert x\vert$ «

**Question Q14.b)**

**Stratégie.** On applique les définitions du programme : $a_{0}$ est la valeur moyenne sur une période,
et $a_{k},b_{k}$ les coefficients trigonométriques avec le facteur $2/T$. La parité de $f$ annule tous les $b_{k}$.
**Rédaction.** Ici $T = 2\pi$ et $\omega = \frac{2\pi}{T} = 1$. La fonction $f$ est continue par morceaux (elle est même
continue) et $2\pi$-périodique : ses coefficients de Fourier sont définis.
Terme constant. $a_{0}$ est la valeur moyenne de $f$ sur une période :

$a_{0} = \frac{1}{2\pi} \int_{-\pi}^{\pi} \vert x\vert dx = \frac{1}{2\pi} \times 2\int_{0}^{\pi} xdx = \frac{1}{\pi} \times \frac{\pi^{2}}{2} = \frac{\pi}{2}.$

Coefficients en cosinus. Pour $n \in \mathbb{N}^{\ast}$, d'après Q14.a,

$a_{n} = \frac{2}{2\pi} \int_{-\pi}^{\pi} \vert x\vert cos(nx)dx = \frac{1}{\pi} \cdot \frac{2\bigl((-1)^{n} - 1\bigr)}{n^{2}} = \frac{2\bigl((-1)^{n} - 1\bigr)}{\pi n^{2}}.$

dC'ouenffiecfioenncttsioennimsinpuaisr.e)Peoturco $n$ nt $\in$ inu $\mathbb{N}e^{\ast}$ s,u $x$ r l $\mapsto$ e se $\vert x$ gm $\vert s$ e $in$ n $($ t $n$ s $x$ y$)$ meésttriiqmupea $[$ i$-$ re $\pi,$ ( $\pi$ p$]$ r,oddounitc dso'unnientféognrcatlieonesptaniurelleet:

$b_{n} = \frac{1}{\pi} \int_{-\pi}^{\pi} \vert x\vert sin(nx)dx = 0$.

En distinguant selon la parité de $n$ ( $(-1)^{n} - 1$ vaut $0$ si $n$ est pair, $-2$ si $n$ est impair) :

$a_{0} = \frac{\pi}{2}, a_{2p} = 0 (p \in \mathbb{N}^{\ast}), a_{2p+1} = -\frac{4}{\pi(2p + 1)^{2}} (p \in \mathbb{N}), b_{n} = 0 (n \in \mathbb{N}^{\ast}).$

La série de Fourier de $f$ s'écrit donc

$\frac{\pi}{2} - \frac{4}{\pi} \sum_{p\geq0} \frac{cos\bigl((2p + 1)x\bigr)}{(2p + 1)^{2}}.$

$\square$

défin **C** it **om** $a$ **m** co **e** m **nt** m **ai** e **re** la **d** v **u** ale **c** u **o** r **rr** m **e** o **c** y **t** e **e** n **u** n **r** e**.** eLteppoosient $S$ à $($ s $f$ u$)$ r $($ v $t)$ ei $=$ lle $a$ r es $+$ t la conv $\bigl($ e $a$ nt $c$ i $o$ o $s$ n $(k$: $\omega$ le $t)$ p $+$ ro $b$ gra $si$ m $n$ m $(k$ e $\omega$ d $t)$ e $\bigr)$ T—PCil
$0 n 0 \sum_{k=1}^{n} k k$
n'y a donc pas de $a_{0}/2$ dans la somme. Avec la convention « $a_{0}/2$ » d'autres ouvrages, on obtiendrait
$a_{0} = \pi$ ; le développement final serait le même, mais mélanger les deux conventions fait une erreur
d'un facteur $2$ sur le terme constant, et donc une valeur fausse pour $S$ en Q16.a. L'annulation des
$b_{n}$ doit être justifiée par la parité, pas par un calcul.

**Question Q15**

**Stratégie.** On vérifie les hypothèses du théorème de Dirichlet : $2\pi$-périodicité, classe $\mathscr{C}^{1}$ par
morceaux. Comme $f$ est de surcroît continue, la régularisée coïncide avec $f$.
p $\mathbb{R}$ é.ri **R** od **é** i **d** ci **a** t **c** é **t** e **i** s **o** t **n** c**.** oCmopnattiinbuleitéa.veSculres $[-$ v $\pi$ al$,$ e $\pi$ u$]$ r,s $f$ a $($ u $x$ x$)$ b $=$ ord $\vert x$ s $\vert$:e $f$ st $(-$ c $\pi$ on$)$ t $=$ inu $\pi$ e. $=$ A $f$ u $($ x $\pi)$ p. oDinotnscd $f$ eersatcccoonrdti,nluae $2$ su $\pi$ r-

Classe $\mathscr{C}^{1}$ par morceaux. La subdivision $-\pi < 0 < \pi$ de la période convient : la restriction de $f$
à $] - \pi,0[$ est $x \mapsto -x$ et celle à $]0,\pi[$ est $x \mapsto x$; toutes deux se prolongent en des fonctions affines,
$1 1,m$
donc de classe $\mathscr{C}$ , sur les segments fermés correspondants. Donc $f \in \mathscr{C}_{2\pi} (\mathbb{R})$.

Conclusion. Le théorème de Dirichlet s'applique : la série de Fourier de $f$ converge en tout point
$t \in \mathbb{R}$, et $\bigl( \bigr)$
$n_{\rightarrow}lim_{+\infty}S_{n}(f)(t) = \frac{1}{2}_{h}li_{\rightarrow}m_{0} f(t + h) + f(t - h) = f(t),$

la dernière égalité venant de la continuité de $f$ en $t$. Donc

la série de Fourier de $f$ converge simplement sur $\mathbb{R}$ vers $f : \forall x \in \mathbb{R}, f(x) = \frac{\pi}{2} - \frac{4}{\pi} \sum_{p=0}^{+\infty} \frac{cos\bigl((2p + 1)x\bigr)}{(2p + 1)^{2}}.$

En particulier, pour $x \in [-\pi,\pi]$ : $\vert x\vert = \frac{\pi}{2} - \frac{4}{\pi} \sum_{p=0}^{+\infty} \frac{cos\bigl((2p + 1)x\bigr)}{(2p + 1)^{2}}$. $\square$

$\pi$

$y \pi/2$

$f$
$0 S_{5}(f)$ (trois harmoniques)

$-2\pi -\pi 0 \pi 2\pi$
$x$

**Figure 4** – La somme partielle de Fourier d'ordre $5$ (termes $p = 0,1,2$) superposée à $f$. La convergence simple garantie par le théorème de Dirichlet se lit déjà sur trois harmoniques; c'est la valeur
en $x = 0$, où $f$ s'annule, qui donnera la somme $S$ en Q16.a.

**Commentaire du correcteur.** Le programme de TPC ne comporte pas de chapitre sur les
suites et séries de fonctions : parler ici de convergence normale ou uniforme utiliserait des notions
hors programme. Le seul théorème disponible — et il suffit — est celui de Dirichlet, qui donne la
convergence simple vers la régularisée. Il faut donc vérifier ses deux hypothèses (périodicité, classe
$\mathscr{C}^{1}$ par morceaux) et invoquer la continuité pour identifier la régularisée à $f$. Négliger le raccord
$f(-\pi) = f(\pi)$ serait passer à côté de la continuité, qui est ici le point décisif.

**Question Q16.a)**

**Stratégie.** On évalue en $x = 0$ l'identité de Q15 : les cosinus valent tous $1$ et il ne reste que $S$.

**Rédaction.** Les trois séries $R$, $S$ et $T$ convergent (séries de Riemann d'exposant $2$, à un extraction
et un signe près); l'énoncé dispense de l'établir. En prenant $x = 0$ dans l'identité de Q15, et puisque
$cos(0) = 1$ et $f(0) = \vert0\vert = 0$ :

$0 = f(0) = \frac{\pi}{2} - \frac{4}{\pi} \sum_{p=0}^{+\infty} \frac{1}{(2p + 1)^{2}} = \frac{\pi}{2} - \frac{4}{\pi} S.$

D'où $\frac{4}{\pi}S = \frac{\pi}{2}$, c'est-à-dire

$S = \sum_{n=0}^{+\infty} \frac{1}{(2n + 1)^{2}} = \frac{\pi^{2}}{8}.$

$\square$

**Commentaire du correcteur.** Le choix du point $x = 0$ est dicté par l'énoncé; il est aussi le
plus économique, car $f(0) = 0$ élimine un terme. Une erreur de convention sur $a_{0}$ (cf. Q14.b) se
paierait exactement ici, en donnant $S = \pi^{2}/4$ — valeur absurde puisque $S \leq R$ et que $R$ vaudra
$\pi^{2}/6 < \pi^{2}/4$. Ce contrôle de vraisemblance mérite d'être fait : $S \approx 1,23$ et le premier terme de la
série vaut déjà $1$.

**Question Q16.b)**

**Stratégie.** On sépare les indices pairs et impairs au niveau des sommes partielles, ce qui évite
tout théorème de sommation par paquets, puis on passe à la limite.
**Rédaction.** Soit $N \in \mathbb{N}^{\ast}$. En séparant, dans la somme partielle d'ordre $2N$, les indices pairs
$n = 2p$ ( $1 \leq p \leq N$) des indices impairs $n = 2p + 1$ ( $0 \leq p \leq N - 1$) :

$\sum_{n=1}^{2N} \frac{1}{n^{2}} = \sum_{p=1}^{N} \frac{1}{(2p)^{2}} + \sum_{p=0}^{N-1} \frac{1}{(2p + 1)^{2}} = \frac{1}{4} \sum_{p=1}^{N} \frac{1}{p^{2}} + \sum_{p=0}^{N-1} \frac{1}{(2p + 1)^{2}}.$

Les trois séries en jeu convergent; en faisant tendre $N$ vers $+\infty$ (la suite des sommes partielles
d'ordre $2N$ est extraite de la suite convergente des sommes partielles, donc converge vers la même
somme $R$) :
$R = \frac{R}{4} + S =\Rightarrow \frac{3R}{4} = S.$

Donc, avec $S = \frac{\pi^{2}}{8}$ (Q16.a) :

$R = \frac{4}{3} S = \frac{4}{3} \times \frac{\pi^{2}}{8} = \sum_{n=1}^{+\infty} \frac{1}{n^{2}} = \frac{\pi^{2}}{6}.$

$\square$

**Commentaire du correcteur.** Le passage par les sommes partielles n'est pas une coquetterie :
il rend la séparation pair/impair licite sans invoquer de théorème de regroupement. Le facteur $\frac{1}{4}$
vient de $(2p)^{2} = 4p^{2}$ — l'oublier donne $R = 2S$, donc $\pi^{2}/4$. Contrôle numérique : $\pi^{2}/6 \approx 1,64$, et
les cinq premiers termes de la série valent déjà $1,46$.

**Question Q16.c)**

**Stratégie.** Même découpage pair/impair, cette fois sur la série alternée : les indices impairs
portent le signe $+$, les pairs le signe $-$.

**Rédaction.** Dans $T = \sum_{n\geq1} \frac{(-1)^{n-1}}{n^{2}}$, le signe $(-1)^{n-1}$ vaut $+1$ si $n$ est impair et $-1$ si $n$ est
pair. Pour $N \in \mathbb{N}^{\ast}$,

$\sum_{n=1}^{2N} \frac{(-1)^{n-1}}{n^{2}} = \sum_{p=0}^{N-1} \frac{1}{(2p + 1)^{2}} - \sum_{p=1}^{N} \frac{1}{(2p)^{2}} = \sum_{p=0}^{N-1} \frac{1}{(2p + 1)^{2}} - \frac{1}{4} \sum_{p=1}^{N} \frac{1}{p^{2}}.$

En faisant tendre $N$ vers $+\infty$ (mêmes justifications qu'en Q16.b) :

$T = S - \frac{R}{4}.$

Avec $S = \frac{\pi^{2}}{8}$ et $R = \frac{\pi^{2}}{6}$ :

$T = \frac{\pi^{2}}{8} - \frac{\pi^{2}}{24} = \frac{3\pi^{2} - \pi^{2}}{24} = \frac{2\pi^{2}}{24},$

soit
$T = \sum_{n=1}^{+\infty} \frac{(-1)^{n-1}}{n^{2}} = \frac{\pi^{2}}{12}.$

Variante demandée par l'énoncé (« en fonction de $R$ ») : puisque $S = \frac{3}{4}R$, on a aussi $T = \frac{3}{4}R- \frac{1}{4}R =$
$\frac{R}{2} = \frac{\pi^{2}}{12}$. $\square$

**Commentaire du correcteur.** La relation $T = \frac{R}{2}$ est élégante et sert de contrôle immédiat.
Attention au signe : c'est $(-1)^{n-1}$, donc le terme $n = 1$ est positif ; inverser la convention donnerait
$-\pi^{2}/12$. Contrôle de vraisemblance : $T$ est la somme d'une série alternée dont le premier terme vaut
$1$ et le deuxième $-\frac{1}{4}$, donc $T$ est compris entre $0,75$ et $1$; $\pi^{2}/12 \approx 0,82$ convient. Cette valeur est le
résultat qui sera réutilisé en Q18.e et Q19.

**Partie II — Application au calcul d'intégrales**

**Question Q17.a)**

**Stratégie.** Revenir à la définition d'une intégrale généralisée : primitive sur $[x,A]$, puis limite
quand $A \rightarrow +\infty$. $\ast -_{kt}$
**Rédaction.** Soient $x \in \mathbb{R}_{+}$ et $k \in \mathbb{N}$ . La fonction $t \mapsto e$ est continue sur $[x,+\infty[$. Pour
$A > x$,
$\int_{x}^{A} e^{-kt} dt = \bigl[-\frac{e^{-kt}}{k}\bigr]_{x}^{A} = \frac{e^{-kx} - e^{-kA}}{k}.$

Comme $k > 0$, $e^{-kA} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$, donc cette quantité admet une limite finie :

$\int_{x}^{+\infty} e^{-kt} dt$ converge et vaut $\frac{e^{-kx}}{k}.$

$\square$

**Commentaire du correcteur.** La convergence et le calcul se font d'un seul geste ici, mais il
faut écrire la limite : « l'intégrale converge » n'est pas un préalable qu'on suppose, c'est la conclusion
de l'existence de cette limite. Cas particulier utile plus loin : $x = 0$ donne $\int_{0}^{+\infty} e^{-kt}dt = \frac{1}{k}$.

**Question Q17.b)**

**Stratégie.** Fonction positive : théorème de comparaison. L'inégalité $ln(1 + u) \leq u$ ramène à
l'intégrale de référence $\int_{0}^{+\infty} e^{-t}dt$.

cont **R** in **é** u **d** e **a** s, **ct** l' **i** a **o** r **n** gu**.** mLaenftodnuctiloonga $g$ rit$:$ h $t$ m $\mapsto$ e ét $ln$ an $\bigl(1$ t $+>e1^{-}>^{t}\bigr)0$ e)stetcopnotsiintiuvee,scuarr $[10,++e\infty_{-}[_{t} \geq$ (co $1$ m. posée de fonctions

Montrons que $ln(1 + u) \leq u$ pour $u \geq 0$ : la fonction $\varphi : u \mapsto u - ln(1 + u)$ est dérivable sur $\mathbb{R}_{+}$
avec $\varphi^{\prime}(u) = 1 - \frac{1}{1+u} = \frac{u}{1+u} \geq 0$; $\varphi$ est donc croissante et $\varphi(u) \geq \varphi(0) = 0$.

Avec $u = e^{-t} \geq 0$, il vient

$0 \leq ln\bigl(1 + e^{-t}\bigr) \leq e^{-t} (t \geq 0).$

Or $\int_{0}^{+\infty} e^{-t} dt$ converge (intégrale de référence, ou Q17.a avec $k = 1$, $x = 0$). Par le théorème de
comparaison des intégrales de fonctions continues positives,

$\int_{0}^{+\infty} ln\bigl(1 + e^{-t}\bigr)dt$ converge.

$\square$

**Commentaire du correcteur.** Le théorème de comparaison exige la positivité de la fonction
majorée autant que la majoration : les deux doivent être écrites. Justifier $ln(1+u) \leq u$ par une étude
de fonction, plutôt que par un équivalent, est indispensable : un équivalent en $0$ ne donne aucune
majoration valable sur tout $\mathbb{R}_{+}$.

**Question Q18.a)**

**Stratégie.** La somme est géométrique de raison $q = -e^{-t}$ ; on applique la formule fermée puis
on réorganise pour obtenir la forme imposée.
**Rédaction.** Soient $n \in \mathbb{N}^{\ast}$ et $t \in \mathbb{R}_{+}$. Posons $q = -e^{-t}$. Comme $e^{-t} \in]0,1]$, on a $q \in [-1,0[$,
donc $q /= 1$ et la formule de la somme géométrique s'applique :

$\sum_{k=1}^{n}(-1)^{k}e^{-kt} = \sum_{k=1}^{k}q = q \frac{1 - q^{n}}{1 - q} = \frac{-e^{-t} \bigl(1 - (-1)^{n}e^{-nt}\bigr)}{1 + e^{-t}}.$
$n$

En développant le numérateur :

$\sum_{k=1}^{n}(-1)^{k}e^{-kt} = \frac{-e^{-t}}{1 + e^{-t}} + (-1)^{n} \frac{e^{-(n+1)t}}{1 + e^{-t}}.$

Enfin $(-1)^{n} = -(-1)^{n+1}$, d'où la forme demandée :

$\sum_{k=1}^{n}(-1)^{k}e^{-kt} = \frac{-e^{-t}}{1 + e^{-t}} - (-1)^{n+1} \frac{e^{-(n+1)t}}{1 + e^{-t}}.$

$\square$

**Commentaire du correcteur.** Vérifier $q /= 1$ avant d'appliquer la formule est obligatoire, et
ici c'est immédiat puisque $q < 0$. Le seul risque est le jeu de signes final; un contrôle sur $n = 1$ le
lève : à gauche la somme se réduit à $-e^{-t}$, à droite

$\frac{-e^{-t}}{1 + e^{-t}} - (-1)^{2}\frac{e^{-2t}}{1 + e^{-t}} = \frac{-e^{-t} \bigl(1 + e^{-t}\bigr)}{1 + e^{-t}} = -e^{-t} :$

les deux membres coïncident. Second contrôle, en $t = 0$ et $n = 2$ : à gauche $-1 + 1 = 0$, à droite
$-\frac{1}{2} - (-1)^{3} \times \frac{1}{2} = 0$.

**Question Q18.b)**

**Stratégie.** On intègre l'égalité de Q18.a sur $[x,+\infty[$. Il faut au préalable vérifier que chacune
des trois intégrales converge, pour pouvoir utiliser la linéarité de l'intégrale généralisée; on calcule
ensuite explicitement les deux premières.
**Rédaction.** Fixons $x \in \mathbb{R}_{+}$ et $n \in \mathbb{N}^{\ast}$. Chacune des fonctions apparaissant dans l'égalité de
Q18.a est continue sur $[x,+\infty[$, et :
— pour $1 \leq k \leq n$, $\int_{x}^{+\infty} e^{-kt}dt$ converge et vaut $\frac{e^{-kx}}{k}$ (Q17.a);
— $0 \leq \frac{e^{-t}}{1 + e^{-t}} \leq e^{-t}$ et $0 \leq \frac{e^{-(n+1)t}}{1 + e^{-t}} \leq e^{-(n+1)t}$ (car $1 + e^{-t} \geq 1$), et les intégrales majo-

rantes convergent (Q17.a) : par comparaison de fonctions continues positives, ces deux intégrales
convergent.
La linéarité de l'intégrale généralisée s'applique donc. En intégrant l'égalité de Q18.a sur $[x,+\infty[$ :

$\sum_{k=1}^{n}(-1) \frac{e^{-kx}}{k} = -\int_{x}^{+\infty} \frac{e^{-t}}{1 + e^{-t}} dt - (-1)\int_{x}^{n+1} \frac{e^{-(n+1)t}}{1 + e^{-t}} dt.$ ( $\ast$)
$k +\infty$

Le membre de gauche vaut $-h_{n}(x)$, puisque

$h_{n}(x) = \sum_{k=1}^{n}(-1)^{k-1}\frac{e^{-kx}}{k} = -\sum_{k=1}^{n}(-1)^{k}\frac{e^{-kx}}{k}.$

Calcul de la première intégrale. La fonction $t \mapsto -ln\bigl(1 + e^{-t}\bigr)$ est de classe $\mathscr{C}^{1}$ sur $\mathbb{R}$, de dérivée
$\frac{e^{-t}}{1 + e^{-t}}$. Pour $A > x$,

$\int_{x}^{A} \frac{e^{-t}}{1 + e^{-t}} dt = \Bigl[ - ln\bigl(1 + e^{-t}\bigr)\Bigr]_{x}^{A} = ln\bigl(1 + e^{-x}\bigr) - ln\bigl(1 + e^{-A}\bigr) -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow ln\bigl(1 + e^{-x}\bigr),$

car $e^{-A} \rightarrow 0$ et $ln$ est continue en $1$.

En reportant dans $(\ast)$ et en multipliant par $-1$ :

$\forall x \in \mathbb{R}_{+}, h_{n}(x) = ln\bigl(1 + e^{-x}\bigr) + (-1)\int_{x}^{n+1}^{+\infty} \frac{e^{-(n+1)t}}{1 + e^{-t}} dt.$

$\square$

**Commentaire du correcteur.** La faute à ne pas commettre est d'« intégrer terme à terme
» sans avoir vérifié la convergence de chaque morceau : la linéarité de l'intégrale généralisée n'est
légitime que lorsque toutes les intégrales en jeu convergent. Ici la somme est finie, donc aucun
théorème d'interversion série/intégrale n'est nécessaire — et c'est heureux, car il n'y en a pas au
programme de TPC. C'est précisément le rôle du terme de reste : il transforme une série en somme
finie plus erreur contrôlée.

**Question Q18.c)**

**Stratégie.** La différence est exactement le terme intégral de Q18.b, positif; il suffit de le majorer
en négligeant le dénominateur, puis de comparer $\frac{1}{n+1}$ à $\frac{1}{n}$.

**Rédaction.** Soit $x \in \mathbb{R}_{+}$. D'après Q18.b, comme $\vert(-1)^{n+1}\vert = 1$,

$\vert ln\bigl(1 + e^{-x}\bigr) - h_{n}(x)\vert = \int_{x}^{+\infty} \frac{e^{-(n+1)t}}{1 + e^{-t}} dt,$

la valeur absolue disparaissant car l'intégrande est positif, donc l'intégrale aussi. Puisque $1+e^{-t} \geq 1$,
on a $\frac{e^{-(n+1)t}}{1 + e^{-t}} \leq e^{-(n+1)t}$ ; par croissance de l'intégrale (les deux intégrales convergent, Q17.a) et par

Q17.a,
$\vert ln\bigl(1 + e^{-x}\bigr) - h_{n}(x)\vert \leq \int_{x}^{+\infty} e^{-(n+1)t} dt = \frac{e^{-(n+1)x}}{n + 1}.$

Enfin $x \geq 0$ donne $e^{-(n+1)x} \leq e^{-nx}$, et $n + 1 > n$ donne $\frac{1}{n+1} \leq \frac{1}{n}$. D'où

$\forall x \in \mathbb{R}_{+}, \vert ln\bigl(1 + e^{-x}\bigr) - h_{n}(x)\vert \leq \frac{e^{-nx}}{n}.$

$\square$
**Commentaire du correcteur.** La majoration obtenue, $\frac{e^{-(n+1)x}}{n+1}$, est plus fine que celle deman-
dée : l'énoncé se contente de $\frac{e^{-nx}}{n}$, forme qui s'intègre commodément en Q18.d. Le point de rigueur
est la disparition de la valeur absolue : elle n'est licite que parce que l'intégrande est positif, ce qu'il
faut dire. L'hypothèse $x \geq 0$ sert deux fois — sans elle, $e^{-(n+1)x} \leq e^{-nx}$ serait faux.

**Question Q18.d)**

**Stratégie.** On intègre l'inégalité de Q18.c sur $[0,+\infty[$, après avoir calculé $\int_{0}^{+\infty} h_{n}$ à l'aide de
Q17.a. L'inégalité triangulaire intégrale conclut.
**Rédaction.** Calcul de $\int_{0}^{+\infty} h_{n}$. $h_{n}$ est une combinaison linéaire finie des fonctions $x \mapsto e^{-kx}$,
$1 \leq k \leq n$, dont les intégrales sur $[0,+\infty[$ convergent (Q17.a avec $x = 0$) et valent $\frac{1}{k}$. Par linéarité,
$\int_{0}^{+\infty} h_{n}(x)dx$ converge et

$\int_{0}^{+\infty} h_{n}(x)dx = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k} \times \frac{1}{k} = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k^{2}}.$

Intégrabilité de la différence. Posons $\psi_{n}(x) = ln(1 + e^{-x}) - h_{n}(x)$, continue sur $[0,+\infty[$. D'après
ciQno1tné8vg.ecrr,agl $\vert$ ee $\psi s^{n}$: $\int_{0}^{+\infty}($ l $x$'i$)$ n $\vert$ té $\leq l$ g $n$ r $(a^{\frac{e^{-nx}}{n}}1$ le $+$ d $e$, $e_{-}d_{x}\psi$ o$)n_{n}d$ t $x$ e,ls'tcinoatnbévgseorralguleemnsteuenrtd $[$'c $0$ ao$,$ pn $+$ rvè $\infty$ esrQg $[$ ec1no7tn.ebv,,edreogtne $\int_{0}^{+\infty}$ c(Qco1n7 $h$ v.aer)cg;oenpnvateerr.gcPoenamrtp)lai:nraéiasrointé, ( $\int_{0}^{+\infty}$ les d $\vert$ e $\psi u^{n}$ x $\vert$

$n$

$\int_{0}^{+\infty} \psi_{n}(x)dx = \int_{0}^{+\infty} ln\bigl(1 + e^{-x}\bigr)dx - \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k^{2}}.$

Majoration. Pour une intégrale absolument convergente, $\vert\int_{I} \psi_{n}\vert \leq \int_{I} \vert\psi_{n}\vert$; donc

$\vert\int_{0}^{+\infty} ln\bigl(1 + e^{-x}\bigr)dx - \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k^{2}}\vert \leq \int_{0}^{+\infty} \frac{e^{-nx}}{n} dx = \frac{1}{n} \times \frac{1}{n},$

soit
$\forall n \in \mathbb{N}^{\ast}, \vert\int_{0}^{+\infty} ln\bigl(1 + e^{-x}\bigr)dx - \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k^{2}}\vert \leq \frac{1}{n^{2}}.$

$\square$
**Commentaire du correcteur.** Le calcul $\int_{0}^{+\infty} h_{n}$ fait apparaître le carré $\frac{1}{k^{2}}$ : un facteur $\frac{1}{k}$ vient
du coefficient de $h_{n}$, l'autre de l'intégration de $e^{-kx}$. C'est là que la série $T$ de la partie I fait son
apparition. Deux justifications à ne pas sauter : la convergence absolue de $\int \psi_{n}$ (sans quoi l'inégalité
triangulaire intégrale ne s'applique pas) et le fait que $\int_{0}^{+\infty} \frac{e^{-nx}}{n}dx = \frac{1}{n^{2}}$, et non $\frac{1}{n}$.

$ln(1 + e^{-x})$
$0.6 h_{1}(x) = e^{-x}$
$h_{2}(x) = e^{-x} - \frac{1}{2}e^{-2x}$
$0.4$
$y$

$0.2$

$0$
$0 0.5 1 1.5 2 2.5 3 3.5 4$
$x$

**Figure 5** – Les fonctions $h_{n}$ encadrent alternativement $ln(1+e^{-x})$ : $h_{1}$ par-dessus, $h_{2}$ par-dessous.
L'écart, majoré par $e^{-nx}/n$ (Q18.c), tend uniformément vers $0$; c'est ce contrôle explicite du reste
qui remplace, ici, tout théorème d'interversion.

**Question Q18.e)**

**Stratégie.** On fait tendre $n$ vers $+\infty$ dans Q18.d : la somme partielle tend vers $T$, calculée en
Q16.c, et la majoration tend vers $0$.
**Rédaction.** Notons $I = \int_{0}^{+\infty} ln(1 + e^{-x})dx$, qui existe d'après Q17.b, et $T_{n} = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k^{2}}$.

D'après Q18.d,
$\forall n \in \mathbb{N}^{\ast}, \vert I - T_{n}\vert \leq \frac{1}{n^{2}}.$

Comme $\frac{1}{n^{2}} \rightarrow 0$, on en déduit $T_{n} \rightarrow I$ par encadrement. Or $(T_{n})$ est la suite des sommes partielles
de la série $\sum_{k\geq1} \frac{(-1)^{k-1}}{k^{2}}$, qui converge de somme $T = \frac{\pi^{2}}{12}$ (Q16.c). Par unicité de la limite,

$\int_{0}^{+\infty} ln\bigl(1 + e^{-x}\bigr)dx = T = \frac{\pi^{2}}{12}.$

$\square$

**Commentaire du correcteur.** L'énoncé renvoie « aux résultats de différentes questions » : ce
sont Q16.c (valeur de $T$), Q17.b (existence de $I$) et Q18.d (la majoration). Contrôle de vraisemblance :
$I \leq \int_{0}^{+\infty} e^{-x}dx = 1$ (Q17.b) et $\pi^{2}/12 \approx 0,82$ : c'est compatible.

**Question Q19**

**Stratégie.** On reconnaît $\frac{e^{-x}}{1 + e^{-x}}$ comme la dérivée de $-ln(1 + e^{-x})$ (calculée en Q18.b) et on

intègre par parties. Le programme de TPC ne comporte aucun théorème d'intégration par parties sur
un intervalle quelconque : on travaille donc sur le segment $[0,A]$, puis on fait tendre $A$ vers $+\infty$.
**Rédaction.** Convergence. La fonction $G : x \mapsto \frac{xe^{-x}}{1 + e^{-x}}$ est continue et positive sur $[0,+\infty[$, et

$G(x) \leq xe^{-x}$ car $1 + e^{-x} \geq 1$. Par croissances comparées, $xe^{-x} = xe^{-x/2} \cdot e^{-x/2} x_{\rightarrow}=_{+\infty} o\bigl(e^{-x/2}\bigr)$, et

$\int_{0}^{+\infty} e^{-x/2}dx$ converge (Q17.a en adaptant, ou intégrale de référence $\int_{0}^{+\infty} e^{-\alpha x}dx$ avec $\alpha = \frac{1}{2} > 0$).
Par comparaison de fonctions continues positives, $\int_{0}^{+\infty} xe^{-x}dx$ converge, puis $\int_{0}^{+\infty} G$ converge.

Intégration par parties sur un segment. Posons $u(x) = x$ et $v(x) = -ln(1 + e^{-x})$ : $u$ et $v$ sont de

classe $\mathscr{C}^{1}$ sur $[0,A]$, avec $u^{\prime}(x) = 1$ et $v^{\prime}(x) = \frac{e^{-x}}{1 + e^{-x}}$ (Q18.b). Donc, pour $A > 0$,

$\int_{0}^{A} \frac{xe^{-x}}{1 + e^{-x}} dx = \Bigl[-xln\bigl(1 + e^{-x}\bigr)\Bigr]_{0}^{A}+\int_{0}^{A} ln\bigl(1 + e^{-x}\bigr)dx = -Aln\bigl(1 + e^{-A}\bigr)+\int_{0}^{A} ln\bigl(1 + e^{-x}\bigr)dx.$

$A$ Pa $l$ s $n$ s $\bigl($ a $1$ g $+$ e à $e-$ l $A$ a $\bigr)$ li $\leq$ mi $A$ te $e$.$-$ D $A$'u$-_{A}-n_{\rightarrow}-$ e$-_{+}$ p$-_{\infty}\rightarrow$ art $0$, $0$ pa $\leq$ r c $l$ r $n$ o $\bigl($ i $1$ ss $+$ an $ec^{-}$ e $s^{A}\bigr)$ co $\leq$ mp $ea^{-}r^{A}$ ées(i:nélegaclriotéchéettabtelinedevnerQs1 $0$ 7..bD)',aduotrnecp $0$ ar $\leq$ t,

$\int_{0}^{A} ln(1 + e^{-x})dx -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{\pi^{2}}{12}$ d'après Q18.e. Le membre de gauche converge donc, et

$\int_{0}^{+\infty} \frac{xe^{-x}}{1 + e^{-x}} dx = \frac{\pi^{2}}{12}.$

$\square$

**Commentaire du correcteur.** C'est la question où le périmètre du programme se joue : écrire
directement une intégration par parties « entre $0$ et $+\infty$ » utiliserait un théorème qui n'est pas au
programme de la filière. Le détour par $[0,A]$ coûte deux lignes et rend la copie irréprochable. Deux
autres points : justifier la convergence avant de manipuler l'intégrale, et traiter le crochet en $A$ par
croissances comparées et non par une formule vague. Remarque de cohérence : l'intégrande vaut
$\frac{x}{e^{x}+1}$ après multiplication du numérateur et du dénominateur par $e^{x}$ — écriture équivalente, souvent
plus lisible.
## Exercice 3 — Noyaux et images des itérés d'un endomorphisme

**Partie I — Étude d'un cas particulier**

Dans cette partie $n = 3$, $E = \mathbb{R}^{3}$ et $f$ est canoniquement associé à $A = \left(\left(--141 -631 110\right)\right)$.

**Question Q20.a)**

**Stratégie.** On résout le système homogène $AX = 0$ par la méthode du pivot; l'ensemble des
solutions est une droite vectorielle dont on exhibe un vecteur directeur.
**Rédaction.** Soit $x = (x_{1},x_{2},x_{3}) \in \mathbb{R}^{3}$. Alors $x \in ker(f)$ si et seulement si

$\left\{ -x_{1} + 3xx_{2} +- xx_{3} == 00$

$\left\{ -4x_{1} + 6x_{2}^{1} + x_{3}^{2} = 0$

La deuxième équation donne $x_{1} = x_{2}$. En reportant dans la première : $-x_{1} + 3x_{1} + x_{3} = 0$, soit
$x_{3} = -2x_{1}$. La troisième équation devient alors $-4x_{1} + 6x_{1} + x_{3} = 2x_{1} + x_{3} = 0$, c'est-à-dire
$x_{3} = -2x_{1}$ : elle est automatiquement vérifiée. Ainsi

$ker(f) = \bigl\{(x_{1},x_{1},-2x_{1}) ; x_{1} \in \mathbb{R}\bigr\} = Vect\bigl((1,1,-2)\bigr).$

Le vecteur $(1,1,-2)$ est non nul, donc la famille qu'il forme est libre et génératrice de $ker(f)$ :

$\bigl((1,1,-2)\bigr)$ est une base de $ker(f), dimker(f) = 1.$

$\square$

**Commentaire du correcteur.** Une base, ce n'est pas seulement une famille génératrice : il
faut dire que le vecteur est non nul (donc la famille est libre). Le fait que la troisième équation soit
redondante indique déjà que $rg(A) = 2$, ce qui sera confirmé par la formule du rang en Q20.b.

**Question Q20.b)**

**Stratégie.** Deux sous-espaces supplémentaires sont d'intersection réduite à $\{0\}$. Il suffit donc
d'exhiber un vecteur non nul du noyau qui soit dans l'image.
**Rédaction.** D'après la formule du rang, $dimker(f) + rg(f) = dimE = 3$, donc $rg(f) =$
$dimIm(f) = 2$ (Q20.a). Les dimensions sont donc compatibles ( $1 + 2 = 3$), mais cela ne suffit
pas : il faut examiner l'intersection.
Or $A\left(21\right) = \left(-22-+13++00\right) = \left( 11 \right),$

$\left(0\right) \left(-8 + 6 + 0\right) \left(-2\right)$

desotnncolne vneucl.teDuorn $ec_{1}^{\prime} k=er\left(1f,)1\cap,-Im2)(f$ a$)$ pp$/=$ ar $\{$ t $0$ ien $\}$ teàt $I$ la $m$ s $($ o $f$ m$)$.mIleanp'pesatrtpieanstdairuescstieà: $ker(f)$ d'après Q20.a, et il

$E$

$ker(f)$ et $Im(f)$ ne sont pas supplémentaires dans $E.$

$\square$

**Commentaire du correcteur.** L'égalité des dimensions $dimker+dimIm = dimE$ est toujours
vraie (formule du rang) et ne prouve donc jamais la supplémentarité : c'est le piège classique de la
question. Il faut tester l'intersection, et un seul vecteur explicite suffit à conclure par la négative.
On notera que ce phénomène est exactement celui que la partie II va analyser : $ker(f) /= ker(f^{2})$ ici,
d'où l'échec.

**Question Q21**

**Stratégie.** Calcul du polynôme caractéristique $\chi_{A}(X) = det(XI_{3} - A)$ (convention du programme : polynôme unitaire), puis comparaison entre multiplicité et dimension du sous-espace
propre.
**Rédaction.** Pour $X \in \mathbb{R}$,

$XI_{3} - A = \left(\left(X-4+11 X--+631 X-0-11\right)\right).$

Développons selon la deuxième ligne :

$\chi_{A}(X) = (-1) \times (-1)^{2+1} \vert--63 X--11\vert + (X + 1) \times (-1)^{2+2} \vert X 4+ 1 X--11\vert + 0.$

Or $\vert--36 X--11\vert = -3(X-1)-6 = -3X-3 = -3(X+1)$ et $\vert X 4+ 1 X--11\vert = (X+1)(X-1)+4 =$

$X^{2} + 3$. Donc

$\chi_{A}(X) = \bigl( - 3(X + 1)\bigr) + (X + 1)\bigl(X^{2} + 3\bigr) = (X + 1)\bigl(X^{2} + 3 - 3\bigr) = X^{2}(X + 1).$

Les valeurs propres sont les racines de $\chi_{A}$ :

$Sp(A) = \{0, -1\}, 0$ de multiplicité $2, -1$ de multiplicité $1.$

Le polynôme caractéristique est scindé sur $\mathbb{R}$. Mais le sous-espace propre associé à la valeur propre $0$
est $E_{0}(A) = ker(f)$, de dimension $1$ d'après Q20.a, alors que la multiplicité de $0$ vaut $2$ : la dimension
du sous-espace propre est strictement inférieure à la multiplicité. Le critère de diagonalisabilité n'est
donc pas vérifié :
$A$ n'est pas diagonalisable.

$\square$

**Commentaire du correcteur.** Contrôles immédiats du calcul : $\chi_{A}(X) = X^{3}-Tr(A)X^{2}+\cdot\cdot\cdot+$
$(-1)^{3} det(A)$, et ici $Tr(A) = -1$ (le coefficient de $X^{2}$ dans $X^{2}(X+1) = X^{3}+X^{2}$ vaut $+1 = -Tr(A)$,
correct) et $det(A) = 0$ (terme constant nul, cohérent avec $ker(f) /= \{0\}$). L'erreur fréquente est de
conclure à la non-diagonalisabilité au seul vu de « deux valeurs propres pour une matrice $3 \times 3$ » :
c'est la comparaison multiplicité/dimension propre qui tranche, et il faut l'écrire.

**Question Q22.a)**

**Stratégie.** Trois vecteurs de $\mathbb{R}^{3}$ forment une base si et seulement si la famille est libre, ce qui
équivaut à la non-nullité de leur déterminant dans la base canonique.
**Rédaction.** Puisque $dimE = 3$, la famille $(e_{1}^{\prime},e_{2}^{\prime},e_{3}^{\prime})$ de trois vecteurs est une base si et seulement
si elle est libre, c'est-à-dire si et seulement si son déterminant dans la base canonique $\mathcal{B}_{0}$ est non
nul. On calcule, en développant selon la troisième colonne :

$det_{\mathcal{B}0}(e_{1}^{\prime},e_{2}^{\prime},e_{3}^{\prime}) = \vert-12 01 0b\vert = a\vert-12 01\vert - 0 + b\vert11 21\vert = a(0 + 2) + b(1 - 2) = 2a - b.$
$1 2 a$

Donc
$(e_{1}^{\prime},e_{2}^{\prime},e_{3}^{\prime})$ est une base de $E \Leftarrow\Rightarrow 2a - b /= 0.$

$\square$

**Commentaire du correcteur.** Le passage « famille de $3$ vecteurs libre dans un espace de
dimension $3 \Rightarrow$ base » doit être écrit : c'est lui qui évite d'avoir à vérifier séparément le caractère
générateur. Attention aux signes des cofacteurs lors du développement.

**Question Q22.b)**

**Stratégie.** La matrice de $f$ dans $\mathcal{B}^{\prime}$ a pour colonnes les coordonnées des images $f(e_{j}^{\prime})$ dans $\mathcal{B}^{\prime}$.
On lit les trois conditions sur les colonnes de $T$ et on résout.
**Rédaction.** Dire que $Mat_{\mathcal{B}}\prime(f) = T$ équivaut aux trois égalités lues sur les colonnes de $T$ :

$f(e_{1}^{\prime}) = 0_{E}, f(e_{2}^{\prime}) = e_{1}^{\prime}, f(e_{3}^{\prime}) = e_{1}^{\prime} - e_{3}^{\prime}.$

Première condition. $e_{1}^{\prime} = (1,1,-2)$ engendre $ker(f)$ (Q20.a), donc $f(e_{1}^{\prime}) = 0_{E}$ : elle est vérifiée, quels
que soient $a$ et $b$.
Deuxième condition. Le calcul de Q20.b donne $f(e_{2}^{\prime}) = A(2,1,0)^{\top} = (1,1,-2) = e_{1}^{\prime}$ : elle est
vérifiée elle aussi, sans condition.
Troisième condition. Avec $e_{3}^{\prime} = (a,0,b)$,

$f(e_{3}^{\prime}) = A\left(\left(a0b\right)\right) = \left(\left(--4aaa++bb\right)\right), e_{1}^{\prime} - e_{3}^{\prime} = \left(\left(-112---a0b\right)\right).$

L'égalité coordonnée par coordonnée équivaut au système

$\left\{ -a +ab == 11 - a \Leftarrow\Rightarrow \left\{ ab == 11$

$\left\{ -4a + b = -2 - b \left\{ -4a + 2b = -2$

La deuxième équation donne $a = 1$, la première $b = 1$, et la troisième est alors vérifiée : $-4+2 = -2$.
Enfin $2a - b = 2 - 1 = 1 /= 0$, donc $(e^{\prime} ,e^{\prime} ,e^{\prime} )$ est bien une base d'après Q22.a. Conclusion :
$\frac{1 2 3}{a = 1 et b = 1, c'est-à-dire e^{\prime} = (1,0,1), et alors Mat \prime(f) = T.}$

$3 \mathcal{B}$

$\square$

**Commentaire du correcteur.** Deux vérifications sont indispensables et souvent oubliées : (i) le
système à trois équations est surdéterminé pour deux inconnues — il faut contrôler que la troisième
équation est compatible, sinon aucun couple $(a,b)$ ne conviendrait; (ii) une fois $(a,b)$ trouvé, il faut
revenir à Q22.a et vérifier $2a - b /= 0$, sans quoi $\mathcal{B}^{\prime}$ ne serait pas une base et parler de « la matrice
de $f$ dans $\mathcal{B}^{\prime}$ » n'aurait pas de sens. Autre écueil : lire les colonnes de $T$ comme des lignes, ce qui
donnerait $f(e_{3}^{\prime}) = -e_{3}^{\prime}$ au lieu de $e_{1}^{\prime} - e_{3}^{\prime}$.

**Question Q22.c)**

**Stratégie.** Calcul direct de $T^{2}$ et $T^{3}$, puis récurrence : on constate $T^{3} = -T^{2}$, d'où $T^{p} = (-1)^{p}T^{2}$
pour $p \geq 2$.

**Rédaction.** Calculons :

$T^{2} = \left(\left(000 100 -101\right)\right)\left(\left(000 100 -101\right)\right) = \left(\left(000 000 -011\right)\right), T^{3} = T^{2}T = \left(\left(000 000 -101\right)\right).$

(Détail pour $T^{2}$ : la première ligne de $T^{2}$ est $0 \cdot L_{1} + 1 \cdot L_{2} + 1 \cdot L_{3} = (0,0,-1)$; la deuxième est
nulle; la troisième est $-1 \cdot L_{3} = (0,0,1)$, où $L_{i}$ désigne la $i$-ème ligne de $T$. Même méthode pour
$T^{3}$.)
On observe $T^{3} = -T^{2}$. Montrons par récurrence que

$\forall p \geq 2, T^{p} = (-1)^{p} T^{2}.$

Initialisation. Pour $p = 2$ : $(-1)^{2}T^{2} = T^{2}$. Hérédité. Si $T^{p} = (-1)^{p}T^{2}$ pour un $p \geq 2$, alors
$T^{p+1} = T^{p}T = (-1)^{p}T^{2}T = (-1)^{p}T^{3} = (-1)^{p}(-T^{2}) = (-1)^{p+1}T^{2}$.
Conclusion, pour $p \in \mathbb{N}$ :

$T^{0} = I_{3}, T^{1} = T, \forall p \geq 2, T^{p} = (-1)^{p}T^{2} = \left(\left(000 000 (-(-101)^{p})_{p}^{+1}\right)\right).$

Autrement dit, pour $p \geq 2$ : $T^{p} = T^{2}$ si $p$ est pair, $T^{p} = T^{3} = -T^{2}$ si $p$ est impair. $\square$

**Commentaire du correcteur.** L'énoncé demande « les différentes expressions de $T^{p}$ » : la
réponse comporte donc bien plusieurs cas, et il ne faut oublier ni $p = 0$ (où $T^{0} = I_{3}$ par convention
rappelée dans l'énoncé) ni $p = 1$ — ces deux cas ne rentrent pas dans la formule $(-1)^{p}T^{2}$. La
récurrence est courte mais nécessaire : constater $T^{3} = -T^{2}$ ne suffit pas à conclure pour tout $p$.

**Question Q23**

**Stratégie.** On travaille dans la base $\mathcal{B}^{\prime}$, où la matrice de $f^{2}$ est $T^{2}$, dont la forme est très
simple : on lit noyau et image sur les coordonnées, puis on vérifie que l'intersection est nulle et que
les dimensions se somment à $3$. $\left( \right)$
$0 0 -1$
**Rédaction.** Comme $Mat_{\mathcal{B}}\prime(f) = T$, on a $Mat_{\mathcal{B}}\prime(f^{2}) = T^{2} = \left(00 00 01 \right)$.

Soit $u \in E$ de coordonnées $(\alpha,\beta,\gamma)$ dans $\mathcal{B}^{\prime}$. Alors les coordonnées de $f^{2}(u)$ sont

$2 \left(\alpha\right) \left(-\gamma\right)$
$T \left(\beta\gamma\right) = \left( \gamma0 \right).$

Noyau. $f^{2}(u) = 0_{E} \Leftarrow\Rightarrow \gamma = 0$. Donc $ker(f^{2}) = Vect(e_{1}^{\prime},e_{2}^{\prime})$, de dimension $2$ (la famille $(e_{1}^{\prime},e_{2}^{\prime})$ est
libre comme sous-famille d'une base).
Image. $f^{2}(u) = \gamma (-e_{1}^{\prime}+e_{3}^{\prime})$ pour tout $u$, et $\gamma$ décrit $\mathbb{R}$; donc $Im(f^{2}) = Vect(w)$ avec $w = -e_{1}^{\prime}+e_{3}^{\prime}$,
non nul (ses coordonnées $(-1,0,1)$ dans $\mathcal{B}^{\prime}$ ne sont pas toutes nulles). Donc $dimIm(f^{2}) = 1$, ce qui
est cohérent avec la formule du rang : $2 + 1 = 3$.
Intersection. Soit $z \in ker(f^{2}) \cap Im(f^{2})$. Comme $z \in Im(f^{2})$, il existe $\lambda \in \mathbb{R}$ tel que $z = \lambda w$, de
coordonnées $(-\lambda,0,\lambda)$ dans $\mathcal{B}^{\prime}$. Comme $z \in ker(f^{2})$, sa troisième coordonnée est nulle : $\lambda = 0$, donc
$z = 0_{E}$. Ainsi $ker(f^{2}) \cap Im(f^{2}) = \{0_{E}\}$ : la somme est directe.
Enfin $dimker(f^{2}) + dimIm(f^{2}) = 2 + 1 = 3 = dimE$, donc

$2 2$
Dans la base canonique : $ker(f^{2}) = V^{\frac{E = ker(f ) \oplus Im(f ).}{\bigl( \bigr)}}ect (1,1,-2),(2,1,0)$ et $Im(f^{2}) = Vect\bigl((0,-1,3)\bigr)$. $\square$

$2 u$
$Im(f )$ : droite
dirigée par $w = -e_{1}^{\prime} + e_{3}^{\prime}$

$0_{E}$
$e_{2}^{\prime}$

$e^{\prime}1 ker(f^{2})$ : plan

**Figure 6** – La décomposition $E = ker(f^{2}) \oplus Im(f^{2})$ dans $\mathbb{R}^{3}$ : le noyau de $f^{2}$ est le plan engendré
par $e_{1}^{\prime}$ et $e_{2}^{\prime}$, son image la droite dirigée par $w = -e_{1}^{\prime} + e_{3}^{\prime}$, qui perce ce plan en $0_{E}$ seulement. Tout
vecteur $u$ se décompose de manière unique en une composante dans le plan et une composante sur
la droite. Pour $f$ elle-même, cette décomposition échoue (Q20.b) : $ker(f)$ est contenu dans $Im(f)$.

**Commentaire du correcteur.** Passer par la base $\mathcal{B}^{\prime}$ transforme un calcul pénible ( $A^{2}$ et deux
systèmes) en lecture directe : c'est tout l'intérêt de Q22. Il ne faut pas se contenter de l'argument
dimensionnel $2 + 1 = 3$ — il ne prouve rien sans l'intersection nulle (cf. Q20.b, où les dimensions
étaient également compatibles alors que la somme n'était pas directe). Ce résultat est le cas $p = 2$
du théorème général démontré en partie II : ici $ker(f) \subsetneq ker(f^{2}) = ker(f^{3})$, la suite des noyaux
stationne à partir du rang $2$.

**Partie II — Suites des noyaux et des images des itérés de** $f$

**Question Q24**

**Stratégie.** Caractérisation d'un endomorphisme bijectif en dimension finie : injectif et surjectif.
**Rédaction.** Si $f$ est bijectif, alors $f$ est injectif, donc $ker(f) = \{0_{E}\}$; et $f$ est surjectif, donc
$Im(f) = E$ :
$\frac{ker(f) = \{0_{E}\} et Im(f) = E.}{Im(f^{1}) = \{0 \} + E = E et ker(f^{1})}$

Prenons $p = 1$. Alors $ker(f^{1}) + E \cap Im(f^{1}) = \{0_{E}\} \cap E = \{0_{E}\}$ :
la somme est directe et vaut $E$. Donc

$p = 1$ convient : $E = ker(f) \oplus Im(f).$

Et $1 \leq p = 1 \leq n$ puisque $n \geq 2$. $\square$

**Commentaire du correcteur.** La question est courte mais elle règle un cas que la suite de la
partie II exclut explicitement (« $f$ désigne désormais un endomorphisme qui n'est pas bijectif ») :

sans elle, le théorème annoncé ne serait démontré que pour les endomorphismes non bijectifs. Il faut
donc l'écrire, et vérifier au passage la contrainte $1 \leq p \leq n$.

**Question Q25.a)**

**Rédaction.** Soient $k \in \mathbb{N}$ et $u \in ker(f^{k})$, c'est-à-dire $f^{k}(u) = 0_{E}$. Alors, en utilisant $f^{k+1} = f\circ f^{k}$
et la linéarité de $f$ (qui donne $f(0_{E}) = 0_{E}$) :

$f^{k+1}(u) = f\bigl(f^{k}(u)\bigr) = f(0_{E}) = 0_{E}.$

Donc $u \in ker(f^{k+1})$, et
$ker(f^{k}) \subset ker(f^{k+1}) (k \in \mathbb{N}).$

$\square$

**Commentaire du correcteur.** $f(0_{E}) = 0_{E}$ n'est pas un axiome mais une conséquence de la
linéarité : le mentionner en trois mots suffit. Le cas $k = 0$ est licite avec la convention $f^{0} = id$ de
l'énoncé : il donne $\{0_{E}\} \subset ker(f)$.

**Question Q25.b)**

**Rédaction.** Soient $k \in \mathbb{N}$ et $v \in Im(f^{k+1})$ : il existe $w \in E$ tel que $v = f^{k+1}(w)$. En utilisant
$f^{k+1} = f^{k} \circ f$,
$v = f^{k}\bigl(f(w)\bigr),$

donc $v$ est l'image par $f^{k}$ du vecteur $f(w) \in E$ : $v \in Im(f^{k})$. Ainsi

$Im(f^{k+1}) \subset Im(f^{k}) (k \in \mathbb{N}).$

$\square$

**Commentaire du correcteur.** Les deux écritures $f^{k+1} = f \circ f^{k} = f^{k} \circ f$ fournies par l'énoncé
ne sont pas interchangeables du point de vue de la commodité : la première sert pour les noyaux
(Q25.a), la seconde pour les images. Choisir la bonne évite tout détour. Par récurrence immédiate,
on obtient les chaînes $ker(f^{k}) \subset ker(f^{q})$ et $Im(f^{q}) \subset Im(f^{k})$ pour $k \leq q$, qui serviront en Q28 et
Q29.

suite stationnaire à partir du rang $p$

**noyaux**
$\subset \subset \subset = =$

$\{0_{E}\} kerf kerf^{2} kerf^{p} kerf^{p+1} kerf^{q}$

suite stationnaire à partir du rang $p$

**images**
$\supset \supset \supset = =$

$E Imf Imf^{2} Imf^{p} Imf^{p+1} Imf^{q}$

**Figure 7** – Les deux chaînes de sous-espaces de l'exercice (Q25) : les noyaux croissent, les images
décroissent. Les dimensions étant des entiers bornés par $n$, les deux chaînes stationnent — et à
partir du même rang $p$ (Q27, Q28). C'est à ce rang que la somme $ker(f^{p}) + Im(f^{p})$ devient directe
et remplit $E$ (Q29).

**Question Q26.a)**

**Stratégie.** Double implication, comme le suggère l'énoncé. Dans chaque sens, la formule du rang
transforme l'égalité des dimensions de noyaux en égalité des rangs (ou l'inverse); l'inclusion de Q25
conclut, deux sous-espaces emboîtés de même dimension finie étant égaux.
**Rédaction.** Rappelons la formule du rang, appliquée à $f$ et à $f^{2}$, endomorphismes de $E$ de
dimension finie $n$ :

$dimker(f) + rg(f) = n, dimker(f^{2}) + rg(f^{2}) = n.$ (R)

S $rg$ e $($ n $fs_{2})$ d,irseocitt. $d$ S $i$ u $m$ pp $Im$ os $($ o $f$ n$)$ s $=kerd(ifm)I=m(kfe_{2}r)($. $fO^{2})$ r. A $Im$ lo $($ r $fs_{2}d)i\subset mkIemr\left(ff\right) =$ (Q $d$ 2 $i$ 5 $m$.b $k$ a $er$ v $($ e $fc^{2}k)$, $=$ don $1$)c.(DRe)udxosnonues- $r$ e $g$ s $($ p $f$ a$)$ ce $=$ s

emboîtés de même dimension finie sont égaux, donc $Im(f) = Im(f^{2})$.
Sens réciproque. Supposons $Im(f) = Im(f^{2})$. Alors $rg(f) = rg(f^{2})$, donc (R) donne $dimker(f) =$
$dimker(f^{2})$. Or $ker(f) \subset ker(f^{2})$ (Q25.a avec $k = 1$), d'où $ker(f) = ker(f^{2})$ par le même argument.

Conclusion :
$ker(f) = ker(f^{2}) \Leftarrow\Rightarrow Im(f) = Im(f^{2}).$

$\square$

**Commentaire du correcteur.** L'argument décisif, à énoncer explicitement, est : si $F \subset G$ et
$dimF = dimG < +\infty$, alors $F = G$. Sans lui, l'égalité des dimensions ne donnerait rien. C'est aussi
ce qui rend la dimension finie indispensable : en dimension infinie l'énoncé est faux.

**Question Q26.b) i)**

**Stratégie.** On décompose $u$ selon la somme directe, on montre que la composante dans l'image
est en fait nulle, en exploitant deux fois l'intersection triviale.
**Rédaction.** Supposons $E = ker(f) \oplus Im(f)$ et soit $u \in ker(f^{2})$.

Existence de la décomposition. Par définition d'une somme directe égale à $E$, tout vecteur de $E$
s'écrit de manière unique comme somme d'un élément de $ker(f)$ et d'un élément de $Im(f)$ : il existe
donc (un unique) couple $(u_{0},u_{1}) \in ker(f) \times Im(f)$ tel que $u =_{2} u_{0} + u_{1}$. $\bigl( \bigr)$
La composante $u_{1}$ est nulle. Comme $u_{0} \in ker(f)$, on a $f (u_{0}) = f f(u_{0}) = f(0_{E}) = 0_{E}$. Par
linéarité de $f^{2}$ et puisque $f^{2}(u) = 0_{E}$ :

$0_{E} = f^{2}(u) = f^{2}(u_{0}) + f^{2}(u_{1}) = f^{2}(u_{1}),$

d $Im$ on $(f$ c$)f$ ( $\bigl($ Q $f$ 2 $(u5_{1}$.b$)\bigr)$). $=$ Ai $0n_{E}$ si, c'est-à-dire $f(u_{1}) \in ker(f)$. Par ailleurs $u_{1} \in Im(f)$, donc $f(u_{1}) \in Im(f^{2}) \subset$

$f(u_{1}) \in ker(f) \cap Im(f) = \{0_{E}\}$

(la somme étant directe), donc $f(u_{1}) = 0_{E}$, c'est-à-dire $u_{1} \in ker(f)$. Mais $u_{1}$ appartient aussi à
$Im(f)$, donc $u_{1} \in ker(f) \cap Im(f) = \{0_{E}\}$ : $u_{1} = 0_{E}$.
Conclusion. $u = u_{0} \in ker(f)$. On a donc montré $ker(f^{2}) \subset ker(f)$; l'inclusion réciproque est celle
de Q25.a (avec $k = 1$). Donc

$E = ker(f) \oplus Im(f) =\Rightarrow ker(f) = ker(f^{2}).$

$\square$

**Commentaire du correcteur.** L'intersection $ker(f) \cap Im(f) = \{0_{E}\}$ sert deux fois : une
première fois sur $f(u_{1})$, une seconde sur $u_{1}$ lui-même. Sauter la première étape et écrire directement
« $u_{1} \in kerf$ » est un raccourci non justifié. Ne pas oublier non plus l'inclusion réciproque : l'énoncé
demande une égalité de noyaux, pas une inclusion.

**Question Q26.b) ii)**

**Stratégie.** On détermine d'abord l'intersection, puis on conclut par un argument de dimension
fondé sur la formule du rang.
**Rédaction.** Supposons $ker(f) = ker(f^{2})$.

Intersection. Soit $y \in ker(f) \cap Im(f)$. Comme $y \in Im(f)$, il existe $x \in E$ tel que $y = f(x)$;
comme $y \in ker(f)$, on a $f(y) = 0_{E}$, c'est-à-dire $f^{2}(x) = 0_{E}$, donc $x \in ker(f^{2}) = ker(f)$. Alors
$y = f(x) = 0_{E}$. L'inclusion réciproque $\{0_{E}\} \subset ker(f) \cap Im(f)$ étant évidente,

$ker(f) \cap Im(f) = \{0_{E}\}.$

Somme directe et dimension. L'intersection étant réduite au vecteur nul, la somme $ker(f) + Im(f)$
est directe. De plus, la formule du rang donne

$dim\bigl(ker(f) \oplus Im(f)\bigr) = dimker(f) + dimIm(f) = dimker(f) + rg(f) = n = dimE.$

Un sous-espace de $E$ de dimension $dimE$ est égal à $E$, donc

$ker(f) = ker(f^{2}) =\Rightarrow E = ker(f) \oplus Im(f).$

$\square$

**Commentaire du correcteur.** La formule du rang est ici irremplaçable : elle fournit gratuitement l'égalité des dimensions, si bien qu'il suffit de prouver l'intersection nulle. Erreur classique :
croire qu'il faut en plus démontrer que la somme est égale à $E$ en exhibant une décomposition
explicite — c'est inutile, et beaucoup plus long.

**Question Q26.b) iii)**

**Rédaction.** La question Q26.b.i établit l'implication $E = ker(f)\oplus Im(f) \Rightarrow ker(f) = ker(f^{2})$; la
question Q26.b.ii établit la réciproque $ker(f) = ker(f^{2}) \Rightarrow E = ker(f)\oplus Im(f)$. Les deux implications
étant démontrées,
$E = ker(f) \oplus Im(f) \Leftarrow\Rightarrow ker(f) = ker(f^{2}).$

En combinant avec Q26.a, on dispose même d'une triple équivalence :

$E = ker(f) \oplus Im(f) \Leftarrow\Rightarrow ker(f) = ker(f^{2}) \Leftarrow\Rightarrow Im(f) = Im(f^{2}).$

$\square$

**Commentaire du correcteur.** La question ne demande qu'une phrase de synthèse, mais elle a
une vraie fonction : rappeler qu'une équivalence ne se démontre que par deux implications explicitement séparées. Vérification sur la partie I : pour la matrice $A$, on a $ker(f) /= ker(f^{2})$ (dimensions $1$
et $2$), et de fait $ker(f)$ et $Im(f)$ ne sont pas supplémentaires (Q20.b) — l'équivalence est cohérente
avec le cas particulier.

**Question Q27**

**Stratégie.** Croissance par Q25.a, majoration par $n$ puisque tous ces noyaux sont des sous-espaces
de $E$, puis théorème de la limite monoton $\bigl($ e. $k \bigr) k$
**Rédaction.** Pour $k \in \mathbb{N}$, $a_{k} = dim ker(f )$ est bien défini car $ker(f )$ est un sous-espace
vectoriel de l'espace de dimension finie $E$.
Croissance. D'après Q25.a, $ker(f^{k}) \subset ker(f^{k+1})$ pour tout $k \in \mathbb{N}$; la dimension étant croissante
pour l'inclusion des sous-espaces (en dimension finie), $a_{k} \leq a_{k+1}$. La suite $(a_{k})_{k\in\mathbb{N}}$ est donc croissante.

Majoration. Pour tout $k$, $ker(f^{k}) \subset E$, donc $a_{k} \leq dimE = n$ : la suite est majorée par $n$.

Conclusion. Croissante et majorée, la suite $(a_{k})_{k\in\mathbb{N}}$ converge d'après le théorème de la limite
monotone :
$(a_{k})_{k\in\mathbb{N}}$ est croissante, majorée par $n,$ donc convergente.
$\square$

**Commentaire du correcteur.** La majoration par $n$ est le point à ne pas omettre : sans elle,
la croissance seule n'assure pas la convergence. Comme le souligne l'énoncé juste après, une suite
d'entiers croissante et majorée est en fait stationnaire — c'est plus fort que la convergence, et c'est
ce dont la suite de l'exercice a besoin.

**Question Q28**

**Stratégie.** On dispose d'une inclusion (Q25.a itérée) et d'une égalité de dimensions (stationnarité) : deux sous-espaces emboîtés de même dimension finie sont égaux.
**Rédaction.** Soit $q \in \mathbb{N}^{\ast}$ avec $q \geq p$. En appliquant Q25.a successivement aux rangs $p,p +$
$1,...,q - 1$, on obtient la chaîne d'inclusions

$ker(f^{p}) \subset ker(f^{p+1}) \subset \cdot\cdot\cdot \subset ker(f^{q}),$ donc $ker(f^{p}) \subset ker(f^{q}).$

Par ailleurs, la propriété de stationnarité rappelée par l'énoncé donne $a_{q} = a_{p}$, c'est-à-dire
$dimker(f^{q}) = dimker(f^{p})$. Ces deux sous-espaces de $E$ sont de dimension finie, emboîtés et de
même dimension : ils sont donc égaux.

$\forall q \in \mathbb{N}^{\ast}, q \geq p =\Rightarrow ker(f^{q}) = ker(f^{p}).$

$\square$

**Commentaire du correcteur.** Le raisonnement est celui, déjà utilisé en Q26.a, du « sousespace emboîté de même dimension ». Il faut noter que la stationnarité de la suite des dimensions ne
donne pas directement celle des sous-espaces : c'est l'inclusion qui fait le lien, et elle vient de Q25.a.

**Question Q29**

**Stratégie.** Appliquer l'équivalence de Q26.b à l'endomorphisme $g = f^{p}$, ce qui suppose de
vérifier son hypothèse : $ker(g) = ker(g^{2})$. C'est exactement ce que fournit Q28, puisque $g^{2} = f^{2p}$ et
$2p \geq p$.
**Rédaction.** Posons $g = f^{p}$ : c'est un endomorphisme de $E$, espace vectoriel réel de dimension
finie $n$. La démonstration de Q26 n'utilise que la formule du rang et les inclusions de Q25, valables
pour tout endomorphisme de $E$ ; elle s'applique donc à $g$.
Or $g^{2} = f^{p} \circ f^{p} = f^{2p}$ et $2p \geq p$ (car $p \geq 1$), donc Q28 donne

$ker(g^{2}) = ker(f^{2p}) = ker(f^{p}) = ker(g).$

L'hypothèse de l'équivalence Q26.b est donc vérifiée pour $g$, ce qui donne $E = ker(g) \oplus Im(g)$,
c'est-à-dire
$E = ker(f^{p}) \oplus Im(f^{p}).$

$\square$

**Remarque. La contrainte** $1 \leq p \leq n$**.** L'énoncé de la partie II annonce l'existence d'un entier $p$
vérifiant à la fois $1 \leq p \leq n$ et la décomposition. Prenons pour $p$ le plus petit entier $\geq 1$ tel que
$a_{q} = a_{p}$ pour tout $q \geq p$ (il en existe d'après le rappel de l'énoncé, donc il en existe un plus petit).

edton $k$ Mc $er$ o $(ff$ n $(t^{k}x$ r $\right)$ o $\subset$ n $\in$ s $k$ d $ke$' $er$ a $(r$ b $f($ o $f^{k}r_{k}^{+}d_{+}^{1}u_{1}))$ ndol $=$ enmn $k$ me $e$ n $r$ et $(f$: $ks_{k}e$ i$)r$, $a(f^{k}d^{k}=$ o$)$ n $=$ c $a^{k}f^{+}k_{k}^{1}e_{+}r$ p $(_{1}f$ o $($ u $x^{k+}$ r$)^{1}$ u$)=$ n; $k$ s $f$ o $\in_{k}$ it $\bigl(\mathbb{N}f$ a $($,l $x$ oar$)$ ls $\bigr)$ or $x$ s $=a\in^{k}0^{+}k^{1}e$, $r=($ s $f$ o $a^{k}i^{+}t^{k+ 2}x)^{2}$.: $\in$ E $fn^{k}k^{+}$ e $eff^{1}r\bigl($ e $(ff$ t$,_{k}(ax_{+}^{k})_{1}\bigr))=$. $=$ D $a^{k}0$' $o_{E}^{+}ù^{1}$,

$E$
$ker(f^{k+2}) = ker(f^{k+1})$ et $a_{k+2} = a_{k+1}$. Par récurrence, la suite est constante à partir du rang $k$.

Par conséquent, si l'on avait $a_{k} = a_{k+1}$ pour un $k < p$, la suite serait constante à partir de
$k$, ce qui contredirait la minimalité de $p$. Donc $a_{0} < a_{1} < \cdot\cdot\cdot < a_{p}$. Ce sont des entiers, donc
$a_{p} \geq a_{0} + p = p$ (car $a_{0} = dimker(f^{0}) = dim\{0_{E}\} = 0$). Comme $a_{p} \leq n$ (Q27), on conclut

$1 \leq p \leq n.$

Ce $p$ vérifie la propriété de stationnarité, donc Q29 s'y applique : l'objectif de la partie II est atteint.

**Commentaire du correcteur.** Le point technique est d'avoir le droit d'appliquer Q26 à $g = f^{p}$ :
l'énoncé y parlait de « $f$ », mais la démonstration ne repose que sur des propriétés valables pour
n'importe quel endomorphisme d'un espace de dimension finie. Le signaler en une phrase est la bonne
façon d'éviter le reproche de raisonnement circulaire. Sur le cas particulier de la partie I, on a $p = 2$ :
la suite des dimensions est $a_{0} = 0 < a_{1} = 1 < a_{2} = 2 = a_{3} = \cdot\cdot\cdot$, et l'on retrouve exactement Q23.
Enfin la borne $p \leq n$ est optimale : pour un endomorphisme nilpotent d'indice $n$, la suite $(a_{k})$ croît
d'une unité à chaque rang jusqu'à $n$.

**FIN**
