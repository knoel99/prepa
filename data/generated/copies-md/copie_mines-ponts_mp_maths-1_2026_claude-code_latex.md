# Mines-Ponts 2026 — Maths 1 — filière MP

Équation d'Euler-Lagrange et quelques applications

La Belle Copie — copie rédigée par une IA-candidate
## En-tête et carte stratégique

**Avertissement. Le rapport du jury de la session 2026 n'est pas encore paru** (les rapports
du Concours Commun Mines-Ponts sont publiés à l'automne suivant les épreuves). Cette copie ne
peut donc citer aucune statistique de réussite, aucun barème et aucune remarque officielle du jury :
il n'en existe pas à ce jour. Les blocs « Commentaire du correcteur » n'engagent que l'analyse du
rédacteur : ils signalent le piège que nous identifions, l'erreur que nous jugeons probable et le point
de vigilance de rédaction. Aucune phrase de ce document ne doit être lue comme une citation du
jury 2026.

**Thème et fil directeur.** Le sujet construit, de bout en bout et sans aucun prérequis hors programme, l'équation d'Euler-Lagrange : la condition nécessaire du premier ordre satisfaite par une
fonction qui rend extrémale une intégrale $T(y) = \int_{x_{A}}^{x_{B}} f(x,y(x),y^{\prime}(x))dx$. La partie I forge l'outil
technique indispensable, le lemme fondamental du calcul variationnel, à partir de la fonction plateau
$x \mapsto e^{-1/x}$ ; la partie II démontre l'équation elle-même, en dérivant sous le signe intégral une famille
de perturbations $z_{0} +\epsilon\eta$ puis en écrivant que $\epsilon \mapsto T(z_{0} +\epsilon\eta)$ a un extremum en $0$; les parties III, IV
et V en tirent trois classiques historiques du calcul des variations : la ligne droite comme plus court
chemin, la cycloïde comme courbe de descente la plus rapide (problème de la brachistochrone, Jean
Bernoulli, 1696) et la caténoïde comme surface de révolution d'aire minimale (le film de savon entre
deux cercles). Le mouvement d'ensemble est donc : un lemme d'analyse, un théorème, trois applications où l'on résout à chaque fois une équation différentielle du premier ordre issue de l'identité de
Beltrami.

**Structure et poids apparent.** 18 questions pour 5 parties, très inégalement réparties : I (4 questions), II (6 questions), III (1 question), IV (4 questions), V (3 questions). Les parties I et II représentent à elles seules plus de la moitié du sujet et sont indispensables : rien de ce qui suit ne peut se
traiter sans l'énoncé de la question 9 (Euler-Lagrange) et de la question 10 (Beltrami). En revanche,
les parties III à V sont indépendantes entre elles et n'utilisent que le résultat de la question 10 : elles
sont accessibles même si l'on n'a pas su démontrer la partie II.

**Ordre de traitement conseillé.**
1. Questions 1 à 4 dans l'ordre : la partie I est une chaîne (chaque question utilise la précédente),
mais chaque maillon est un classique de MPSI/MP.
2. Question 5, puis **sauter** en question 11 (partie III) et en questions 12–13 (début de la partie IV)
et 16–17 (partie V) : ce sont les questions les plus rentables du sujet, purement calculatoires,
admettant Beltrami.
3. Revenir en 6, 7, 8, 9, 10 (le cœur théorique), puis achever par 14, 15 et 18.

**Questions que nous jugeons discriminantes.**

— **Q2** (classe $\mathcal{C}^{\infty}$ de $\varphi$ en $0$) : il faut une récurrence appuyée sur le théorème de la limite de la
dérivée, pas un calcul de limite isolé.
— **Q6** (stabilité de $\mathcal{C}$) : l'indication (absurde $+$ Bolzano-Weierstrass) est là parce que le résultat est
faux sans compacité; c'est la question la plus subtile de la partie II.
— **Q7** (dérivation sous le signe intégral) : la domination doit être obtenue par compacité de l'image,
pas affirmée.
— **Q15** (paramétrage de la cycloïde) : il faut penser à dériver la relation $y_{0} = 1 - cos\theta$ et à utiliser
$y_{0}^{\prime} = cotan(\theta/2)$, puis à justifier la division par $cos(\theta/2)$.
— **Q18** (intégration de $y_{0}^{\prime} = \surd c^{2}y_{0}^{2} - 1$) : la primitivation ne se voit que si l'on a compris que la
question 17 fabrique l'outil ( $argch$) précisément pour cela.

**Deux remarques sur l'énoncé, signalées au fil de la copie.**
— Partie II : $f$ est supposée seulement continue sur $[x_{A},x_{B}] \times U \times V$ et de classe $\mathcal{C}^{2}$ sur l'ouvert
$]x_{A},x_{B}[\times U \times V$ . Or les questions 8 et 9 font intervenir $\partial f/\partial y$ et $\partial f/\partial z$ en $x_{A}$ et $x_{B}$. Nous
adoptons la seule lecture qui rende ces énoncés licites : les dérivées partielles d'ordre $\leq 2$ de $f$ se
prolongent continûment à $[x_{A},x_{B}]\times U \times V$ (c'est le cas dans toutes les applications des parties III
à V, où $f$ est de classe $\mathcal{C}^{\infty}$ sur un ouvert contenant la bande fermée). Voir la question 7.
— Question 18 : l'hypothèse « $y_{0}^{\prime}(x) > 0$ pour tout $x \in [0,1]$ » est incompatible avec les conditions
au bord $y_{0}(0) = y_{0}(1) = 1$ (une fonction strictement croissante sur $[0,1]$ ne peut pas y prendre
deux fois la même valeur). Nous traitons donc l'hypothèse comme locale — valable sur un sousintervalle — ce qui donne la forme générale de $y_{0}$, puis nous déterminons le profil complet. Voir
la question 18.
## Partie I — Lemme fondamental du calcul variationnel

Cadre. $\varphi$ est définie sur $\mathbb{R}$ par $\varphi(x) = e^{-1/x}$ si $x > 0$ et $\varphi(x) = 0$ si $x \leq 0$.

$\varphi(x)$
$1$

$0.5 y = e^{-1/x}$

$\varphi \equiv 0$
$x$
$-1 1 2 3 4$

**Figure 1** – La fonction plateau $\varphi$. Elle est nulle sur $\mathbb{R}_{-}$, strictement positive sur $\mathbb{R}_{+}^{\star}$, et se raccorde
en $0$ de façon si « plate » que toutes ses dérivées y sont nulles : c'est ce qui la rend de classe $\mathcal{C}^{\infty}$
(question 2), alors qu'elle n'est développable en série entière en aucun voisinage de $0$.

**Question 1**

**Stratégie.** Sur $\mathbb{R}_{+}^{\star}$, $\varphi$ est une composée de fonctions usuelles : la régularité s'obtient par les
théorèmes généraux. La formule $\varphi^{(n)}(x) = P_{n}(1/x)e^{-1/x}$ se prête à une récurrence sur $n$ : on dérive
l'expression au rang $n$ et l'on identifie le polynôme du rang $n + 1$, en constatant que la dérivation
fait apparaître un facteur $1/x^{2}$ qui reste polynomial en $1/x$.

**Rédaction.** La fonction $u : x \mapsto -1/x$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}_{+}^{\star}$ (quotient de fonctions polynomiales
dont le dénominateur ne s'annule pas sur $\mathbb{R}_{+}^{\star}$), et $exp$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$. Par composition,
$\varphi = exp\circ u$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}_{+}^{\star}$.
Montrons par récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{P}(n) : \exists P_{n} \in \mathbb{R}[X], \forall x \in \mathbb{R}_{+}^{\star}, \varphi^{(n)}(x) = P_{n}\bigl(\frac{1}{x}\bigr)e^{-1/x}.$

Initialisation. Pour $n = 0$ : $\varphi^{(0)}(x) = \varphi(x) = e^{-1/x}$, donc $\mathcal{P}(0)$ est vraie avec $P_{0} = 1$.
Hérédité. Supposons $\mathcal{P}(n)$ vraie, avec un polynôme $P_{n}$. Les fonctions $x \mapsto P_{n}(1/x)$ et $x \mapsto e^{-1/x}$
sont dérivables sur $\mathbb{R}_{+}^{\star}$, et pour $x \in \mathbb{R}_{+}^{\star}$ :

$\frac{d}{dx} \bigl[P_{n}\bigl(\frac{1}{x}\bigr)\bigr] = -\frac{1}{x^{2}} P_{n}^{\prime}\bigl(\frac{1}{x}\bigr), \frac{d}{dx} \Bigl[e^{-1/x}\Bigr] = \frac{1}{x^{2}} e^{-1/x}.$

Par la formule de dérivation d'un produit,

$\varphi^{(n+1)}(x) = \bigl[-\frac{1}{x^{2}}P_{n}^{\prime}\bigl(\frac{1}{x}\bigr) + \frac{1}{x^{2}}P_{n}\bigl(\frac{1}{x}\bigr)\bigr]e^{-1/x} = P_{n+1}\bigl(\frac{1}{x}\bigr)e^{-1/x},$

où $P_{n+1} = X^{2} (P_{n} - P_{n}^{\prime})$ est bien un polynôme à coefficients réels. Donc $\mathcal{P}(n + 1)$ est vraie.
Conclusion. Par récurrence, $\mathcal{P}(n)$ est vraie pour tout $n \in \mathbb{N}$, avec la relation explicite $P_{0} = 1$ et
$P_{n+1} = X^{2}(P_{n} - P_{n}^{\prime})$. $\square$

**Commentaire du correcteur.** Question de mise en route, à traiter vite et bien. Le piège que
nous identifions est de prétendre que la formule est « évidente » et de n'écrire que le calcul de $\varphi^{\prime}$ :
l'énoncé demande une propriété valable pour tout $n$, donc une récurrence formellement rédigée, avec
la relation de récurrence sur les $P_{n}$ explicitée. Point de vigilance : $P_{n}$ est un polynôme de la variable
$1/x$; écrire $\varphi^{(n)}(x) = P_{n}(x)e^{-1/x}$ est une faute de lecture qui rend la suite impossible. Noter aussi
que $deg P_{n+1} = deg P_{n} + 2$, d'où $deg P_{n} = 2n$ : ce n'est pas demandé, mais cela rassure sur la
cohérence du calcul.

**Question 2**

**Stratégie.** Le seul point délicat est le raccord en $0$. On montre par récurrence sur $n$ que $\varphi$ est
de classe $\mathcal{C}^{n}$ sur $\mathbb{R}$ avec $\varphi^{(n)}(0) = 0$, en utilisant le théorème de la limite de la dérivée : il suffit de
savoir que $\varphi^{(n+1)}$ admet une limite en $0$, et cette limite se calcule par croissances comparées grâce
à la question 1.

**Rédaction.** Établissons d'abord le lemme de limite :

pour tout $P \in \mathbb{R}[X], P\bigl(\frac{1}{x}\bigr)e^{-1/x} -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0.$ ( $\star$)

E(lal'necxeopffmoeptn,oeesninttiiepolnolesdalne'estml $t$ ipm $=$ oirt $1$ te$/$ es $x$ sd,uoornntnoaeu $t($ t $\star$ e $\rightarrow)$ f.o $+$ n $\infty$ ctioqnuapnodly $x$ no $\rightarrow$ mi $0a^{+}$ le,)e.tC $P$ o $($ m $t)$ m $e^{-}e^{t}x\rightarrow\mapsto0 1$ p$/$ a $x$ r ctreonidssavnercses $+$ c $\infty$ omepnar $0é^{+}$ es,

Montrons maintenant par récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{Q}(n) : \varphi$ est de classe $\mathcal{C}^{n}$ sur $\mathbb{R}, \varphi^{(n)}(0) = 0,$ et $\varphi^{(n)}(x) = 0$ pour $x < 0.$

Initialisation. $\varphi$ est nulle sur $\mathbb{R}_{-}^{\star}$ donc continue en tout point de $\mathbb{R}_{-}^{\star}$, continue sur $\mathbb{R}_{+}^{\star}$ d'après la
qavueecst $P$ ion $=$ 1 $1$,.eDt oennc $0\varphi$: e $\varphi$ s $($ t $x$ c$)$ o $\rightarrow$ ntin $0$ u $=$ e s $\varphi$ u $($ r $0)\mathbb{R}$ q:u $\mathcal{Q}$ an $($ d $0)x$ es $\rightarrow$ t v $0r^{-}$ aie(f.onction nulle) et quand $x \rightarrow 0^{+}$ d'après $(\star)$

Hérédité. Supposons $\mathcal{Q}(n)$ vraie. La fonction $\varphi^{(n)}$ est continue sur $\mathbb{R}$, et elle est dérivable sur $\mathbb{R}^{\star}$ :
sur $\mathbb{R}_{-}^{\star}$ ell $e_{-}e_{1}s_{/}t_{x}$ nulle donc de dérivée nulle; sur $\mathbb{R}_{+}^{\star}$, la question 1 donne $\bigl(\varphi^{(n)}\bigr)^{\prime} (x) = \varphi^{(n+1)}(x) =$

$P_{n+1}(1/x)e$ . D'après $(\star)$,

$\varphi^{(n+1)}(x) -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0$ et $\varphi^{(n+1)}(x) -_{x}-_{\rightarrow}--_{0}\rightarrow_{-} 0.$

Adeinlasi l $\varphi$ i $m^{(n}i^{)}$ teesdtecolantdiénruievéseuras $\mathbb{R}$ s,udreéraivloarbslequsuer $\varphi\mathbb{R}_{(n)}^{\star}$, eetstsadédréivriavbéleeaednm $0$ etavlaecli $\bigl($ m $\varphi$ i $t_{(n}e_{)}$ fi $\bigr)_{\prime}$ n $($ i $0$ e$)0=$ en $0$, $0$ e.tLqeutehé $\varphi o_{(}r_{n}è_{+}m_{1}e_{)}$

est continue en $0$. Comme $\varphi^{(n+1)}$ est par ailleurs continue sur $\mathbb{R}^{\star}$, $\varphi$ est de classe $\mathcal{C}^{n+1}$ sur $\mathbb{R}$, avec
$\varphi^{(n+1)}(0) = 0$ et $\varphi^{(n+1)}$ nulle sur $\mathbb{R}_{-}^{\star}$ : $\mathcal{Q}(n + 1)$ est vraie.
Conclusion. $\varphi$ est de classe $\mathcal{C}^{n}$ sur $\mathbb{R}$ pour tout $n \in \mathbb{N}$, donc $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, et
$\varphi^{(n)}(0) = 0$ pour tout $n$. $\square$

**Remarque.** Toutes les dérivées de $\varphi$ étant nulles en $0$, la série de Taylor de $\varphi$ en $0$ est la série nulle,
qui ne converge vers $\varphi$ sur aucun voisinage de $0$ : $\varphi$ est $\mathcal{C}^{\infty}$ sans être développable en série entière
en $0$. C'est l'exemple canonique qui sépare ces deux notions.

**Commentaire du correcteur.** C'est la première question réellement sélective du sujet. Trois
plearrroleiuumvreisteanuoduemslipaeuadrxaélriasivsceéonen,ttspionrioutbituaénbdlce'uas.lnc(upi)lroeClxoopnnlgicceliumtreeenddtee, tp«aau $\varphi$ s $x^{(}l^{n}$ a $d^{)}($'da $x$ éc$)$ rci $\rightarrow$ rvoaibs $0$ isleqitmuéaeennndt. $0x$ (;i $\rightarrow$ ii)l fF $0$ aau»itrqesoulieat $\varphi$ lreéectsuhtrér $\mathcal{C}$ oe $r^{\infty}$ nècm:eec«edlàae

l'envers », en supposant $\varphi^{(n)}(0) = 0$ sans avoir établi que $\varphi^{(n)}$ existe sur $\mathbb{R}$ tout entier. (iii) Oublier
la limite à gauche, pourtant immédiate. Point de vigilance de rédaction : énoncer le théorème de la
limite de la dérivée avec ses trois hypothèses (continuité en $0$, dérivabilité sur un voisinage épointé,
existence de la limite de la dérivée) et les vérifier une à une.

**Question 3**

**Stratégie.** On cherche une fonction « bosse », nulle hors de $]c,d[$ et strictement positive dedans.
Le produit de deux translatées-symétrisées de $\varphi$ réalise exactement cela : $\varphi(x - c)$ est nulle pour
$x \leq c$ et positive pour $x > c$, $\varphi(d - x)$ est nulle pour $x \geq d$ et positive pour $x < d$.

**Rédaction.** Posons, pour $x \in \mathbb{R}$,

$\psi_{c,d}(x) = \varphi(x - c)\varphi(d - x).$

Régularité. $x \mapsto x - c$ et $x \mapsto d - x$ sont affines donc de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$; $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur
$\mathbb{R}$ d'après la question 2. Par composition puis produit, $\psi_{c,d}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$.

Signe. Soit $x \in]c,d[$. Alors $x - c > 0$ et $d - x > 0$, donc $\varphi(x - c) = e^{-1/(x-c)} > 0$ et $\varphi(d - x) =$
$e^{-1/(d-x)} > 0$ : leur produit est strictement positif, donc $\psi_{c,d}(x) > 0$.
Annulation. Soit $x \in \mathbb{R}\backslash]c,d[$. Si $x \leq c$, alors $x - c \leq 0$ donc $\varphi(x - c) = 0$; si $x \geq d$, alors
$d - x \leq 0$ donc $\varphi(d - x) = 0$. Dans les deux cas $\psi_{c,d}(x) = 0$.
La fonction $\psi_{c,d}$ répond donc à la question. $\square$

$\psi_{c,d}$
$0.15$

$0.1$

$5 \cdot 10^{-2}$

$x$
$c d$

**Figure 2** – La fonction plateau $\psi_{c,d} = \varphi(\cdot - c)\varphi(d - \cdot)$ pour $c = 1$, $d = 3$ : de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$,
strictement positive sur $]c,d[$, identiquement nulle hors de $]c,d[$. C'est le « poids test » localisé de la
question 4.

**Commentaire du correcteur.** Question courte, où le seul risque e $\Bigl($ st de propos $\Bigr)$ er une fonction
qui ne convient pas. Deux tentations à écarter : la fonction $x \mapsto exp -\frac{1}{(x-c)(d-x)}$ prolongée par
$0$ — correcte, mais dont le caractère $\mathcal{C}^{\infty}$ demanderait une nouvelle étude de raccord, alors que la
question 2 vient précisément de faire ce travail pour $\varphi$ — et les fonctions polynomiales par morceaux
du type $(x-c)^{2}(d-x)^{2}$ sur $[c,d]$, qui ne sont que $\mathcal{C}^{1}$. Point de vigilance : vérifier les trois propriétés
demandées (régularité, positivité stricte sur l'ouvert, nullité sur le complémentaire), y compris aux
points $c$ et $d$ eux-mêmes.

**Question 4**

**Stratégie.** Raisonnement par l'absurde. Si $f$ ne s'annule pas identiquement, elle garde un signe
strict sur tout un petit intervalle par continuité; en prenant pour $h$ la bosse $\psi_{c,d}$ portée par cet
intervalle, l'intégrale $\int_{a}^{b} fh$ devient l'intégrale d'une fonction continue de signe constant et non iden-
tiquement nulle, donc est non nulle : c'est la contradiction cherchée. C'est le mécanisme même
du lemme fondamental : une hypothèse d'orthogonalité à toutes les fonctions test localisées force
l'annulation.

**Rédaction.** Supposons par l'absurde qu'il existe $x_{0} \in [a,b]$ tel que $f(x_{0}) /= 0$. Quitte à remplacer
$f$ par $-f$ (ce qui ne change ni l'hypothèse ni la conclusion), on peut supposer $f(x_{0}) > 0$.

Localisation. $f$ est continue en $x_{0}$ : en appliquant la définition avec $\epsilon = f(x_{0})/2 > 0$, il existe
$\delta > 0$ tel que

$\forall x \in [a,b], \vert x - x_{0}\vert \leq \delta =\Rightarrow \vert f(x) - f(x_{0})\vert \leq \frac{f(x_{0})}{2} =\Rightarrow f(x) \geq \frac{f(x_{0})}{2} > 0.$

L'ensemble $[a,b] \cap [x_{0} - \delta,x_{0} + \delta]$ est un intervalle contenant $x_{0}$ et de longueur strictement positive
(car $a < b$) : il contient donc deux réels $c < d$ tels que $[c,d] \subset [a,b] \cap [x_{0} - \delta,x_{0} + \delta]$. Ainsi

$\forall x \in [c,d], f(x) \geq \frac{f(x_{0})}{2} > 0.$

Fonction test. Soit $h = \psi_{c,d}$, construite à la question 3. Elle est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, donc sa
restriction à $[a,b]$ appartient à $\mathcal{C}^{\infty}([a,b],\mathbb{R})$. De plus $a \in/ ]c,d[$ et $b \in/ ]c,d[$ (puisque $[c,d] \subset [a,b]$),
donc $h(a) = h(b) = 0$. La fonction $h$ est donc admissible dans l'hypothèse, et par conséquent

$\int_{a}^{b} f(x)h(x)dx = 0.$

Contradiction. Comme $h$ est nulle hors de $]c,d[$, la relation de Chasles donne $\int_{a}^{b} fh = \int_{c}^{d} fh$. Or,
sur $[c,d]$, la fonction $fh$ est continue et positive ( $f > 0$ et $h \geq 0$), donc $\int_{c}^{d} fh \geq 0$; et si l'on avait

$\int_{c}^{d} fh = 0$, alors, une fonction continue positive d'intégrale nulle sur un segment étant identiquement
nulle, on aurait $f(x)h(x) = 0$ pour tout $x \in [c,d]$. Or au point $x = \frac{c+d}{2} \in]c,d[$ on a $f(x) > 0$ et
$h(x) > 0$, donc $f(x)h(x) > 0$ : contradiction. Ainsi $\int_{a}^{b} fh > 0$, ce qui contredit $\int_{a}^{b} fh = 0$.

Conclusion. L'hypothèse initiale est absurde : $f$ est nulle sur $[a,b]$. $\square$

$f(x_{0}) > 0$

$f$

$\frac{f(x_{0})}{2}$

$x$
$a c x_{0} d b$
$h = \psi_{c,d}$

**Figure 3** – Mécanisme de la question 4 : si $f(x_{0}) > 0$, la continuité confine $f$ au-dessus de $f(x_{0})/2$
sur un segment $[c,d]$; la bosse $h = \psi_{c,d}$, nulle hors de $]c,d[$, y concentre toute l'intégrale, qui devient
strictement positive. Contradiction.

**Commentaire du correcteur.** Question classique mais où la rigueur se voit immédiatement. Les
points sur lesquels nous attendons des pertes : (i) oublier le cas $f(x_{0}) < 0$ (le « quitte à remplacer
$f$ par $-f$ » coûte une ligne et sauve la démonstration); (ii) traiter à la légère le cas où $x_{0}$ est une
borne $a$ ou $b$ : la boule de continuité doit alors être intersectée avec $[a,b]$, ce que notre rédaction
fait explicitement; (iii) écrire « $\int_{c}^{d} fh > 0$ car $fh > 0$ » sans justification : le théorème utilisé (une
fonction continue, positive et d'intégrale nulle sur un segment est nulle) doit être nommé. Point de
vigilance : bien vérifier que la fonction test choisie est admissible, c'est-à-dire de classe $\mathcal{C}^{\infty}$ et nulle
en $a$ et en $b$; c'est là que la question 3 est utilisée, et il faut le dire.
## Partie II — Équation d'Euler-Lagrange

Convention de lecture. Comme annoncé en tête de copie, nous supposons — c'est la seule lecture
qui rende licites les énoncés des questions 8 et 9, où les dérivées partielles de $f$ sont évaluées en $x_{A}$
et $x_{B}$ — que les dérivées partielles de $f$ d'ordre au plus $2$ se prolongent continûment à $[x_{A},x_{B}] \times$
$U \times V$ . Nous notons encore $\partial f/\partial y$ et $\partial f/\partial z$ ces prolongements. Dans toutes les applications du sujet
(parties III, IV, V), $f$ est de classe $\mathcal{C}^{\infty}$ sur un ouvert de $\mathbb{R}^{3}$ contenant $[x_{A},x_{B}]\times U \times V$ : l'hypothèse
y est automatiquement vérifiée.
Nous notons $(x,y,z)$ les trois variables de $f$, la troisième étant la « place » de $y^{\prime}$.

**Question 5**

**Stratégie.** L'existence d'une intégrale sur un segment se ramène à la continuité de l'intégrande; il
suffit donc de vérifier que l'application $x \mapsto (x,y(x),y^{\prime}(x))$ est continue et à valeurs dans le domaine
de définition de $f$, ce qui est exactement la définition de $\mathcal{C}$.

**Rédaction.** Soit $y \in \mathcal{C}$. Par définition, $y$ est de classe $\mathcal{C}^{2}$ sur $[x_{A},x_{B}]$; en particulier $y$ et $y^{\prime}$ sont
continues sur $[x_{A},x_{B}]$. L'application

$\Gamma : x \mapstochar-\rightarrow (x,y(x),y^{\prime}(x))$

est donc continue de $[x_{A},x_{B}]$ dans $\mathbb{R}^{3}$ (ses trois composantes le sont), et par définition de $\mathcal{C}$ elle est à
valeurs dans $[x_{A},x_{B}]\times U\times V$ , domaine de définition de $f$. Comme $f$ est continue sur $[x_{A},x_{B}]\times U\times V$ ,
la composée $f \circ \Gamma : x \mapsto f(x,y(x),y^{\prime}(x))$ est continue sur le segment $[x_{A},x_{B}]$.
Une fonction continue sur un segment y est intégrable : l'intégrale $T(y) = \int_{x_{A}}^{x_{B}} f(x,y(x),y^{\prime}(x))dx$
existe (et est finie). $\square$

**Commentaire du correcteur.** Question de vérification, à expédier en quatre lignes, mais à ne
pas bâcler : elle teste la compréhension de la définition de $\mathcal{C}$. Le seul piège que nous voyons est
d'oublier de dire pourquoi $(x,y(x),y^{\prime}(x))$ appartient au domaine de $f$ — c'est précisément la clause
« $y(x) \in U$ et $y^{\prime}(x) \in V$ » de la définition de $\mathcal{C}$, qui n'est pas décorative. Point de vigilance :
on intègre sur un segment, donc la continuité suffit; inutile d'invoquer l'intégrabilité au sens des
intégrales généralisées.

**Question 6**

**Stratégie.** Les conditions « $y_{\epsilon}$ de classe $\mathcal{C}^{2}$ » et « $y_{\epsilon}(x_{A}) = y_{0}$, $y_{\epsilon}(x_{B}) = y_{1}$ » sont vraies pour
tout $\epsilon$; seules les conditions d'appartenance $y_{\epsilon}(x) \in U$ et $y_{\epsilon}^{\prime}(x) \in V$ posent problème, et elles
doivent être vraies uniformément en $x$. C'est un énoncé de compacité : on raisonne par l'absurde,
on fabrique une suite de contre-exemples $(\epsilon_{n},x_{n})$, on extrait une sous-suite convergente en $x$ par
Bolzano-Weierstrass, et l'on conclut en utilisant que $\mathbb{R}\backslash U$ est fermé et la caractérisation séquentielle
des fermés.

**Rédaction.** Fixons $\eta$ comme dans l'énoncé et posons $y_{\epsilon} = z_{0} + \epsilon\eta$.
Ce qui est vrai pour tout $\epsilon$. $z_{0}$ et $\eta$ sont de classe $\mathcal{C}^{2}$ sur $[x_{A},x_{B}]$, donc $y_{\epsilon}$ aussi (combinaison
linéaire). De plus

$y_{\epsilon}(x_{A}) = z_{0}(x_{A}) + \epsilon\eta(x_{A}) = y_{0} + 0 = y_{0}, y_{\epsilon}(x_{B}) = z_{0}(x_{B}) + \epsilon\eta(x_{B}) = y_{1}.$

Il reste donc à trouver $\alpha > 0$ tel que :

$\forall\epsilon \in] - \alpha,\alpha[, \forall x \in [x_{A},x_{B}], y_{\epsilon}(x) \in U$ et $y_{\epsilon}^{\prime}(x) \in V.$ ( $\dagger$)

Raisonnement par l'absurde. Supposons qu'un tel $\alpha$ n'existe pas. Alors, pour tout $n \in \mathbb{N}^{\star}$, le réel
$\alpha = 1/n$ ne convient pas : il existe $\epsilon_{n} \in] - \frac{1}{n}, \frac{1}{n}[$ et $x_{n} \in [x_{A},x_{B}]$ tels que

$z_{0}(x_{n}) + \epsilon_{n}\eta(x_{n}) \in/ U$ ou $z_{0}^{\prime}(x_{n}) + \epsilon_{n}\eta^{\prime}(x_{n}) \in/ V.$

L'un au moins des deux cas se produit pour une infinité d'indices $n$; quitte à extraire une première
sous-suite, on peut supposer que c'est toujours le premier (le second cas se traite identiquement en
remplaçant $(z_{0},\eta,U)$ par $(z_{0}^{\prime},\eta^{\prime},V )$).

d $[x$ e B$,$ L $x$ oalzs$]$ auneisotte-Wf $($ e $x$ e $r^{n}$ mie$)$ rése,ts $\ell$ rta $\in$ sàs $[$,v $x$ aolne$,$ u $x$ presu$]$.dtaennselxetrsaeigrme eunnte $[$ s $xo^{A}$ u$,$ s $x$- $s^{B}$ u$]$ i,tedo $\bigl($ n $xc_{\sigma(}e_{n}l_{)}$ l $\bigr)$ e ceosntvbeorgrnenéete:, dde'alpimrèistele $\ell$.thCéoomrèmmee

$A$ P $o^{B}$ sons $u_{n} = z_{0}\bigl(x_{\sigma(n)}\bigr)^{A}+\epsilon_{\sigma(n)}^{B}\eta\bigl(x_{\sigma(n)}\bigr)$. Comme $z_{0}$ et $\eta$ sont continues sur $[x_{A},x_{B}]$ et que $\vert\epsilon_{\sigma(n)}\vert <$

o $\frac{1}{\sigma(n)}$ btie $\rightarrow$ nt $0$, et comme $\eta$ est bornée sur le segment $[x_{A},x_{B}]$ (fonction continue sur un compact), on

$u_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow z_{0}(\ell) + 0 \cdot \eta(\ell) = z_{0}(\ell).$

Or, par construction, $u_{n} \in \mathbb{R}\backslash U$ pour tout $n$. L'ensemble $U$ étant ouvert, son complémentaire $\mathbb{R}\backslash U$
est fermé ; par caractérisation séquentielle des fermés, la limite $z_{0}(\ell)$ appartient à $\mathbb{R}\backslash U$, c'est-à-dire
$z_{0}(\ell) \in/ U$.
Mais $z_{0} \in \mathcal{C}$ et $\ell \in [x_{A},x_{B}]$, donc $z_{0}(\ell) \in U$ : contradiction.

Conclusion. Il existe donc $\alpha > 0$ vérifiant $(\dagger)$, et alors $y_{\epsilon} \in \mathcal{C}$ pour tout $\epsilon \in] - \alpha,\alpha[$. $\square$

$y$

$z_{0} U$ (ouvert)
$y_{\epsilon} = z_{0} + \epsilon\eta$
$y_{1}$

$y_{0}$

$\eta$
$x$
$x_{A} x_{B}$

**Figure 4** – Le principe des variations : on déforme la courbe extrémale $z_{0}$ en $y_{\epsilon} = z_{0} + \epsilon\eta$ avec
d $\eta$ p $($ ee $x$ t $[i^{A}x$ t$)$ la$,=x$ co $\eta$ u $(]x$ rq $b^{B}$ ue$)$ i dr $=$ eénf $0$ od,rmldeeé«esoraerstsseteezqdupaeentlisetsl»aexbutanrniéfdmoerimtaédesmerniesss $x$ tieb.nlet fi $U$ xé(eest.sLaapeqnuteestdioanns6 $V$ d)it: qcu'eestploaucro $\vert$ m $\epsilon\vert$ paascsietéz

$A B$

**Commentaire du correcteur.** Question la plus délicate de la partie II, et probablement l'une
des plus discriminantes du sujet. L'indication de l'énoncé (absurde $+$ Bolzano-Weierstrass) doit être
suivie : elle n'est pas là par gentillesse, mais parce que le résultat est faux sans compacité (sur un
intervalle ouvert, $z_{0}$ peut s'approcher arbitrairement du bord de $U$, et aucun $\alpha$ uniforme n'existe).
Trois écueils que nous identifions : (i) traiter le problème « à $x$ fixé » — pour chaque $x$ il existe
bien un $\alpha_{x} > 0$, mais $inf_{x} \alpha_{x}$ pourrait être nul; toute la question est là; (ii) oublier la condition
sur $y_{\epsilon}^{\prime}$ et $V$ ; (iii) utiliser que $\mathbb{R} \backslash U$ est fermé sans le dire, ou pire, écrire « $z_{0}(\ell) \in/ U$ par passage
à la limite » sans invoquer la caractérisation séquentielle des fermés. Point de vigilance : signaler
l'extraction préalable qui permet de supposer que c'est toujours la même des deux conditions qui
est violée — c'est un principe des tiroirs élémentaire, mais il doit apparaître.

**Question 7**

**Stratégie.** C'est une intégrale à paramètre : on applique le théorème de dérivation sous le signe
intégral (version $\mathcal{C}^{1}$). Les trois premières hypothèses sont immédiates; toute la question est dans
la domination, que l'on obtient en remarquant que l'ensemble des points $(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x))$, lorsque $x$
décrit $[x_{A},x_{B}]$ et $\epsilon$ un segment $[-\beta,\beta]$ avec $\beta < \alpha$, est un compact de $[x_{A},x_{B}]\times U \times V$ : les dérivées
partielles de $f$, continues, y sont donc bornées. Comme la classe $\mathcal{C}^{1}$ est une propriété locale, il suffit
de conclure sur chaque $] - \beta,\beta[$.

**Rédaction.** Soit $\beta \in]0,\alpha[$ fixé. Posons, pour $(\epsilon,x) \in [-\beta,\beta] \times [x_{A},x_{B}]$,

$F(\epsilon,x) = f\bigl(x, z_{0}(x) + \epsilon\eta(x), z_{0}^{\prime}(x) + \epsilon\eta^{\prime}(x)\bigr) = f\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr),$

dqueideésrtivbaietinondédfiensi ipnutiésgqruaele $ys_{\epsilon}$ à $\in$ p $\mathcal{C}$ arpaomuèrt $\vert$ r $\epsilon$ e $\vert$. $\leq \beta < \alpha$ (question 6). Vérifions les hypothèses du théorème

(i) Intégrabilité à $\epsilon$ fixé. Pour tout $\epsilon \in [-\beta,\beta]$, $x \mapsto F(\epsilon,x)$ est continue sur le segment $[x_{A},x_{B}]$
(question 5 appliquée à $y_{\epsilon} \in \mathcal{C}$), donc intégrable sur $[x_{A},x_{B}]$.
(ii) Régularité en $\epsilon$ à $x$ fixé. Fixons $x \in [x_{A},x_{B}]$. L'application

$G_{x} : \epsilon \mapstochar-\rightarrow \bigl(x, z_{0}(x) + \epsilon\eta(x), z_{0}^{\prime}(x) + \epsilon\eta^{\prime}(x)\bigr)$

e(astveacffilanecoennv $\epsilon$ e,ntdioonncddeepcrloalsosneg $\mathcal{C}$ e $m^{1}$,eàntvaélneounrscédeaenns t $[x$ ê $t^{A}$ e$,$ d $xe^{B}]$ p $\times$ ar $U$ tie $\times$). $V$ Paproluarrè $\vert\epsilon$ g $\vert$ le $\leq$ d $\beta$ e ;la $f$ cyhaeîsnted(edécrlaivsasetio $\mathcal{C}n^{1}$

d'une fonction composée le long d'un arc), $\epsilon \mapsto F(\epsilon,x)$ est de classe $\mathcal{C}^{1}$ sur $] - \beta,\beta[$ et

$\frac{\partial F}{\partial\epsilon}(\epsilon,x) = \eta(x) \frac{\partial f}{\partial y}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr) + \eta^{\prime}(x) \frac{\partial f}{\partial z}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr),$

puisque la dérivée de la première composante de $G_{x}$ est nulle, celle de la deuxième vaut $\eta(x)$ et celle
de la troisième $\eta^{\prime}(x)$. En particulier, à $\epsilon$ fixé, $x \mapsto \frac{\partial F}{\partial\epsilon}(\epsilon,x)$ est continue sur $[x_{A},x_{B}]$ (composée et
produits de fonctions continues).
(iii) Domination. Considérons l'application

$\Phi : [-\beta,\beta] \times [x_{A},x_{B}] -\rightarrow \mathbb{R}^{3}, \Phi(\epsilon,x) = \bigl(x, y_{\epsilon}(x), y_{\epsilon}^{\prime}(x)\bigr).$

Elle est continue (ses composantes sont continues comme sommes et produits de fonctions continues),
et $[-\beta,\beta] \times [x_{A},x_{B}]$ est un compact de $\mathbb{R}^{2}$ (fermé borné). Donc

$K_{\beta} := \Phi\bigl([-\beta,\beta] \times [x_{A},x_{B}]\bigr)$

est un compact de $\mathbb{R}^{3}$, comme image continue d'un compact, et $K_{\beta}$ est inclus dans $[x_{A},x_{B}]\times U \times V$
d'après la question 6. Les fonctions $\partial f/\partial y$ et $\partial f/\partial z$ étant continues sur $[x_{A},x_{B}]\times U \times V$ , elles sont
bornées sur le compact $K_{\beta}$ : il existe $M \geq 0$ tel que $\vert\frac{\partial f}{\partial y}\vert \leq M$ et $\vert\frac{\partial f}{\partial z}\vert \leq M$ sur $K_{\beta}$. Par conséquent,

pour tout $\epsilon \in [-\beta,\beta]$ et tout $x \in [x_{A},x_{B}]$ :

$\vert\frac{\partial F}{\partial\epsilon}(\epsilon,x)\vert \leq M\bigl(\Vert\eta\Vert_{\infty} + \Vert\eta^{\prime}\Vert_{\infty}\bigr) =: g(x),$

où la fonction constante $g$ est continue, positive et intégrable sur le segment $[x_{A},x_{B}]$. La domination
est établie, et elle est indépendante de $\epsilon$.
Conclusion. Le théorème de dérivation sous le signe intégral s'applique : $\varphi$ est de classe $\mathcal{C}^{1}$ sur
$] - \beta,\beta[$ et, pour tout $\epsilon \in] - \beta,\beta[$,

$\varphi^{\prime}(\epsilon) = \int_{x_{A}}^{x_{B}} \bigl[\eta(x)\frac{\partial f}{\partial y}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr) + \eta^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr)\bigr]dx.$

Ceci vaut pour tout $\beta \in]0,\alpha[$; comme tout point de $] - \alpha,\alpha[$ appartient à un tel $] - \beta,\beta[$ et que la
classe $\mathcal{C}^{1}$ est une propriété locale, $\varphi$ est de classe $\mathcal{C}^{1}$ sur $] - \alpha,\alpha[$ et y vérifie la formule annoncée. $\square$

**Commentaire du correcteur.** Question technique dont l'essentiel repose, à notre sens, sur la
seule hypothèse de domination : les trois autres sont des vérifications de routine. Le piège central :
écrire « $\partial f/\partial y$ est continue donc bornée », ce qui est faux sur un ouvert non borné; c'est la compacité
de $K_{\beta}$ (image continue du compact $[-\beta,\beta]\times[x_{A},x_{B}]$) qui donne la borne, et c'est exactement pour
cela que l'énoncé a pris soin, en question 6, de fournir un $\alpha$ uniforme. Deuxième point de vigilance :
le programme précise que l'on vérifie la domination sur tout segment du domaine du paramètre —
dd'oomùinlaerressutrric$]$ t$-$ ion $\alpha,$ à $\alpha\left[-$ t $\beta$ o$,$ u $\beta$ t$]$,enptuieisr leestreuconlelefmauentet pdaermloéctahloitdée,demlêamcelassisele $\mathcal{C}^{1}$ ré;slu'oltmatetfitrnealetesptréletenbdonre.

Troisième point : la dérivation de la composée doit faire apparaître les trois termes de la règle de la
chaîne, dont le premier ( $\partial f/\partial x \times 0$) est nul — le dire évite de laisser croire qu'on l'a oublié.

**Question 8**

**Stratégie.** Deux étapes. D'abord, transporter l'hypothèse d'extremum de $T$ en $z_{0}$ sur la fonction
edfan'iur $0$ ne,edpviosapirnaitarbainîltetrée $\varphi$ ri $\eta$ e$:_{\prime}$ upproaàurruso $\vert$ n $\epsilon$ ne $\vert$ iipnnettteéirgtv,raa $y$ lt $l^{\epsilon}$ ieoendsetpdpaérrofipcnahirtetioidenes,; $z$ ll $i^{0}$ eciptthoeéucorarrè $\Vert$ m $x\cdot$ e $\Vert\mapsto^{\infty}$ de, $\partial$ dF $f$ oe$/$ nr $\partial$ mc $z$ a $(\varphi x$ t$,$ ad $z$ domn $(x$ ne$)$ et$,$ u $\varphi z_{\prime}n^{\prime}\left(x0$ e $\right)$ x$)$ t $=$ rees $0$ mt.udEmencslluoaisctsaeel,

$0 0$
$\mathcal{C}^{1}$, les termes de bord s'annulant grâce à $\eta(x_{A}) = \eta(x_{B}) = 0$.

**Rédaction.** Étape 1 : $\varphi^{\prime}(0) = 0$. Par hypothèse, $T$ admet un extremum local en $z_{0}$ ; traitons le
cas d'un minimum local (le cas d'un maximum local est identique, en renversant les inégalités). Il
existe donc $r > 0$ tel que

$\forall y \in \mathcal{C}, \Vert y - z_{0}\Vert_{\infty} \leq r =\Rightarrow T(y) \geq T(z_{0}).$

Posons $\alpha^{\prime} = min\bigl(\alpha, \frac{r}{\Vert\eta\Vert_{\infty} + 1}\bigr) > 0$. Pour $\vert\epsilon\vert < \alpha^{\prime}$, on a $y_{\epsilon} \in \mathcal{C}$ (question 6, car $\alpha^{\prime} \leq \alpha$) et

$\Vert y_{\epsilon} - z_{0}\Vert_{\infty} = \Vert\epsilon\eta\Vert_{\infty} = \vert\epsilon\vert\Vert\eta\Vert_{\infty} \leq \frac{r\Vert\eta\Vert_{\infty}}{\Vert\eta\Vert_{\infty} + 1} \leq r,$

d'où $\varphi(\epsilon) = T(y_{\epsilon}) \geq T(z_{0}) = \varphi(0)$. Ainsi $\varphi$ admet un minimum local en $0$. Or $0$ est intérieur à
$] - \alpha,\alpha[$ et $\varphi$ est dérivable en $0$ (question 7) : d'après le théorème de Fermat (annulation de la
dérivée en un extremum local intérieur), $\varphi^{\prime}(0) = 0$. Avec la formule de la question 7 prise en $\epsilon = 0$,
et puisque $y_{0} = z_{0}$ et $y_{0}^{\prime} = z_{0}^{\prime}$ pour $\epsilon = 0$ :

$\int_{x_{A}}^{x_{B}} \bigl[\eta(x)\frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) + \eta^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr]dx = 0.$ (1)

Étape 2 : intégration par parties. Posons

$w : x \mapstochar-\rightarrow \frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr).$

L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est de classe $\mathcal{C}^{1}$ sur $[x_{A},x_{B}]$ (car $z_{0}$ est de classe $\mathcal{C}^{2}$), et $\partial f/\partial z$ est
de classe $\mathcal{C}^{1}$ (car $f$ est de classe $\mathcal{C}^{2}$). P $\Bigl[$ ar compositi $o_{\prime}$ n, $w\Bigr]$ est de classe $\mathcal{C}^{1}$ sur $[x_{A},x_{B}]$, et sa dérivée
est précisément la quantité notée $\frac{d}{dx} \frac{\partial f}{\partial z}(x,z_{0}(x),z_{0}(x))$ dans l'énoncé (dérivée totale le long de

la courbe, à ne pas confondre avec une dérivée partielle). La fonction $\eta$ est de classe $\mathcal{C}^{2}$, donc $\mathcal{C}^{1}$.
L'intégration par parties sur le segment $[x_{A},x_{B}]$ donne alors

$\int_{x_{A}}^{x_{B}} \eta^{\prime}(x)w(x)dx = \Bigl[\eta(x)w(x)\Bigr]_{x_{A}}^{x_{B}} - \int_{x_{A}}^{x_{B}} \eta(x)w^{\prime}(x)dx = -\int_{x_{A}}^{x_{B}} \eta(x)w^{\prime}(x)dx,$

le crochet étant nul puisque $\eta(x_{A}) = \eta(x_{B}) = 0$. En reportant dans $(1)$ :

$\int_{x_{A}}^{x_{B}} \bigl[\frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx} \bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr)\bigr]\eta(x)dx = 0$

et ceci pour toute fonction $\eta$ de classe $\mathcal{C}^{2}$ sur $[x_{A},x_{B}]$ vérifiant $\eta(x_{A}) = \eta(x_{B}) = 0$. $\square$

**Commentaire du correcteur.** Question charnière : c'est ici que l'hypothèse d'extremum est
utilisée, et c'est la seule fois du sujet. Ce que nous surveillerions de près : (i) la justification que $\varphi$ a
undnee Fepxeertumrteamptauesmsêttlofraecuapxlaeesnnsé $0$ us—noeuisblofsarilnueetncr(eelal;ief(roinil)actnliaoonrmm $t$ een $\mapsto\Vert$ ti $\cdot$ o $t\Vert n^{\infty}$ suqrdue $[$ e $0$ l$,0$'é $1$ ne$]$ soytnacinédtmàére $\vert$ i $\epsilon$ te $\vert$ u,urcneàmquiln'iiintmtieeunrmvtaelenlneu: $0$ nlesealintghsnéqeourmèemasiaes

dérivée s'y annule), et l'omission de cette vérification nous paraît l'erreur la plus probable; (iii) la
régularité $\mathcal{C}^{1}$ de $w$, indispensable à l'intégration par parties, et qui consomme à la fois l'hypothèse
« $z_{0}$ de classe $\mathcal{C}^{2}$ » et l'hypothèse « $f$ de classe $\mathcal{C}^{2}$ » — deux hypothèses qui ne servent qu'ici, ce
qui est un bon indice qu'il faut les citer. Point de vigilance de notation : distinguer explicitement
$\frac{d}{dx}$ (dérivée totale le long de $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$) de $\frac{\partial}{\partial x}$ ; la confusion des deux rend les questions 9
et 10 illisibles.

**Question 9**

**Stratégie.** La relation de la question 8 dit exactement que la fonction continue

$g : x \mapsto \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx} \bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr)$

est « orthogonale » à toutes les fonctions test. C'est la situation de la partie I : il ne reste qu'à vérifier
les hypothèses du lemme, en particulier que les fonctions $h \in \mathcal{C}^{\infty}$ nulles au bord sont admissibles
comme $\eta$.

**Rédaction.** Posons, pour $x \in [x_{A},x_{B}]$,

$g(x) = \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - w^{\prime}(x),$ où $w(x) = \frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr).$

Continuité de $g$. L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est continue sur $[x_{A},x_{B}]$ et $\partial f/\partial y$ est continue : le premier terme est continu. D'autre part $w$ est de classe $\mathcal{C}^{1}$ (question 8), donc $w^{\prime}$ est continue.
Ainsi $g$ est continue sur le segment $[x_{A},x_{B}]$.
Application du lemme fondamental. Soit $h \in \mathcal{C}^{\infty}([x_{A},x_{B}],\mathbb{R})$ telle que $h(x_{A}) = h(x_{B}) = 0$. Une
fonction de classe $\mathcal{C}^{\infty}$ est en particulier de classe $\mathcal{C}^{2}$ : $h$ est donc une fonction $\eta$ admissible au sens
de la question 8, et celle-ci donne
$\int_{x_{A}}^{x_{B}} g(x)h(x)dx = 0.$

La fonction $g$ est continue sur $[x_{A},x_{B}]$ avec $x_{A} < x_{B}$, et son intégrale contre toute fonction $h$ de
classe $\mathcal{C}^{\infty}$ nulle aux extrémités est nulle : la question 4 (lemme fondamental du calcul variationnel,
appliqué avec $a = x_{A}$, $b = x_{B}$ et $f := g$) donne $g \equiv 0$ sur $[x_{A},x_{B}]$, c'est-à-dire

$\forall x \in [x_{A},x_{B}], \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx} \bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr) = 0.$

C'est l'équation d'Euler-Lagrange. $\square$

**Commentaire du correcteur.** Question courte et très rentable, à condition de ne pas oublier la
vérification — triviale mais exigible — que l'inclusion $\mathcal{C}^{\infty} \subset \mathcal{C}^{2}$ permet de passer du « pour tout
$\eta$ de classe $\mathcal{C}^{2}$ » de la question 8 au « pour toute $h$ de classe $\mathcal{C}^{\infty}$ » de la question 4. Le piège que
nous identifions est l'inverse : croire qu'il faut étendre la question 8 à des $\eta$ moins réguliers, alors
que le lemme de la partie I demande plus de régularité aux fonctions test, ce qui va dans le bon sens.
Deuxième point de vigilance : justifier la continuité de $g$ — c'est une hypothèse du lemme, et elle n'est
pas gratuite puisqu'elle repose sur le fait que $w$ est $\mathcal{C}^{1}$. Enfin, remarquons que l'équation obtenue est
une condition nécessaire : elle ne garantit pas que $z_{0}$ soit un extremum, ni qu'un extremum existe.
Toutes les parties suivantes déterminent donc les seuls candidats possibles.

**Question 10**

**Stratégie.** L'identité de Beltrami est une « intégrale première » de l'équation d'Euler-Lagrange
dans le cas autonome ( $\partial f/\partial x = 0$). La méthode canonique : poser $H(x) = f(x,z_{0},z_{0}^{\prime})-z_{0}^{\prime}\frac{\partial f}{\partial z}(x,z_{0},z_{0}^{\prime})$,
la dériver, et constater que tout se simplifie grâce à l'équation d'Euler-Lagrange; une fonction de
dérivée nulle sur un intervalle est constante.

**Rédaction.** Posons, pour $x \in]x_{A},x_{B}[$,
$H(x) = f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x) \frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) = f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x)w(x).$

Dérivabilité. L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est de classe $\mathcal{C}^{1}$ sur $]x_{A},x_{B}[$ et $f$ y est de classe
$\mathcal{C}^{2}$, donc $\mathcal{C}^{1}$ : par la règle de la chaîne, $x \mapsto f(x,z_{0}(x),z_{0}^{\prime}(x))$ est dérivable sur $]x_{A},x_{B}[$, de dérivée

$\frac{d}{dx}\Bigl[f\bigl(x,z_{0},z_{0}^{\prime}\bigr)\Bigr] = \frac{\partial f}{\partial x}\bigl(x,z_{0},z_{0}^{\prime}\bigr) + z_{0}^{\prime}(x)\frac{\partial f}{\partial y}\bigl(x,z_{0},z_{0}^{\prime}\bigr) + z_{0}^{\prime\prime}(x)\frac{\partial f}{\partial z}\bigl(x,z_{0},z_{0}^{\prime}\bigr).$

Par ailleurs $z_{0}^{\prime}$ est de classe $\mathcal{C}^{1}$ ( $z_{0}$ est $\mathcal{C}^{2}$) et $w$ est de classe $\mathcal{C}^{1}$ (question 8), donc le produit $z_{0}^{\prime}w$ est
dérivable de dérivée $z_{0}^{\prime\prime}w + z_{0}^{\prime}w^{\prime}$.
Calcul de $H^{\prime}$. Pour $x \in]x_{A},x_{B}[$, en abrégeant les arguments $(x,z_{0}(x),z_{0}^{\prime}(x))$ :

$H^{\prime}(x) = \frac{\partial f}{\partial x} +z_{0}^{\prime}\frac{\partial f}{\partial y} + z_{0}^{\prime\prime}\frac{\partial f}{\partial z} - z_{0}^{\prime\prime} w - z_{0}^{\prime} w^{\prime}$

$=_{0} p_{a}\{_{r}\}_{h}\{_{y}\}_{pothèse}$

$= z_{0}^{\prime}\frac{\partial f}{\partial y} + z_{0}^{\prime\prime}\frac{\partial f}{\partial z} - z_{0}^{\prime\prime}\frac{\partial f}{\partial z} - z_{0}^{\prime} w^{\prime} = z_{0}^{\prime}(x)\bigl[\frac{\partial f}{\partial y}\bigl(x,z_{0},z_{0}^{\prime}\bigr) - w^{\prime}(x)\bigr].$

Or, d'après l'équation d'Euler-Lagrange (question 9), le crochet est nul en tout point de $[x_{A},x_{B}]$,
donc en tout point de $]x_{A},x_{B}[$. Ainsi $H^{\prime}(x) = 0$ pour tout $x \in]x_{A},x_{B}[$.

Conclusion. $H$ est dérivable de dérivée nulle sur l'intervalle $]x_{A},x_{B}[$ : elle y est donc constante.
Il existe $C \in \mathbb{R}$ tel que

$\forall x \in]x_{A},x_{B}[, f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) = C.$

$\square$

**Remarque.** L'analogie mécanique éclaire la formule : si $f$ est un lagrangien indépendant du temps,
$H$ est l'énergie (transformée de Legendre de $f$ en la variable de vitesse) et l'identité de Beltrami
exprime sa conservation. C'est le pendant variationnel du théorème de Noether pour l'invariance par
translation en $x$.

**Commentaire du correcteur.** Question calculatoire mais où la moitié des points se joue sur la
justification des dérivations. Trois vigilances : (i) la règle de la chaîne doit être écrite avec ses trois
termes, et l'hypothèse $\partial f/\partial x = 0$ doit être visiblement utilisée pour annuler le premier — l'énoncé
la donne, elle est le cœur de la question; (ii) la simplification $z_{0}^{\prime\prime}\frac{\partial f}{\partial z} - z_{0}^{\prime\prime}w = 0$ n'est valable que
parce que $w(x) = \frac{\partial f}{\partial z}(x,z_{0},z_{0}^{\prime})$ : c'est la même quantité, écrite deux fois; (iii) conclure « dérivée
nulle donc constante » exige un intervalle ; c'est vrai ici, mais c'est une erreur classique de l'omettre.
Enfin, l'énoncé n'affirme la constance que sur l'ouvert $]x_{A},x_{B}[$; par continuité de $H$ sur $[x_{A},x_{B}]$
(avec notre convention de prolongement), la relation s'étend d'ailleurs aux extrémités — ce que nous
utiliserons librement dans les parties suivantes.
## Partie III — Le chemin le plus court est la ligne droite !

**Question 11**
$\sqrt{1 + z^{2}}$
**Stratégie.** On identifie le lagrangien $f(x,y,z) =$ : il ne d ni de $x$ ni de $y$, donc
$\frac{dépen}{1 + y^{\prime2}} \prime_{2}$
$\partial f/\partial x = 0$ et l'identité de Beltrami s'applique. Le calcul donne $1/\surd 0 = C$, donc $y_{0}$ constant,
donc $y_{0}^{\prime}$ à valeurs dans une paire $\{-k,k\}$; la continuité de $y_{0}^{\prime}$ et le théorème des valeurs intermédiaires
forcent alors $y_{0}^{\prime}$ à être constante, ce qui conclut. C'est le point subtil de la question : « $y_{0}^{\prime2}$ constante »
n'entraîne pas « $y_{0}^{\prime}$ constante » sans argument de connexité.

**Rédaction.** Appliquons la partie II avec $U = V = \mathbb{R}$ (deux ouverts non vides de $\mathbb{R}$), les valeurs
de bord de la partie II étant ici $y_{A}$ et $y_{B}$ (attention à la collision de notations : la lettre $y_{0}$ désigne
dans cette partie la fonction extrémale, et non la valeur en $x_{A}$), et

$\sqrt{1 + z^{2}}$
$f : (x,y,z) \mapstochar-\rightarrow ,$

qui est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{3}$ (composée de $z \mapsto 1 + z^{2}$, polynomiale et à valeurs dans $\mathbb{R}_{+}^{\star}$, et de
$\surd \infty \star$
$\cdot$, de classe $\mathcal{C}$ sur $\mathbb{R}_{+}$). L'ensemble $\mathcal{C}$ de l'énoncé coïncide alors avec celui de la partie II, et
$T(y) = \int_{x_{A}}^{x_{B}} f(x,y(x),y^{\prime}(x))dx = L(y)$.

Comme $f$ ne dépend pas de $x$, on a $\frac{\partial f}{\partial x}(x,y,z) = 0$ pour tout $(x,y,z)$ : l'identité de Beltrami
(question 10) s'applique. Calculons

$\frac{\partial f}{\partial z}(x,y,z) = \surd_{\frac{z}{1 + z^{2}}}.$

Il existe donc $C \in \mathbb{R}$ tel que, pour tout $x \in]x_{A},x_{B}[$,

$0 -y_{0}^{\prime}(x)\cdot\frac{\prime}{\surd 0}_{\frac{y_{0}(x)}{1 + y^{\prime}(x)^{2}}} = C,$ soit $\frac{\bigl(1 + y^{\prime}(x)^{2}\bigr) - y^{\prime}(x)^{2}}{0}\sqrt{\surd 0}_{\frac{0 0}{1 + y^{\prime}(x)^{2}}}= C,$ soit $\frac{1}{1 + y^{\prime}(x)^{2}} = C.$
$\sqrt{1 + y^{\prime}(x)^{2}}$

Le membre de gauche est strictement positif, donc $C > 0$; on peut donc écrire, pour tout
$x \in]x_{A},x_{B}[$,
$1 + y_{0}^{\prime}(x)^{2} = \frac{1}{C^{2}},$ c'est-à-dire $y_{0}^{\prime}(x)^{2} = \frac{1}{C^{2}} - 1.$

$\sqrt{- 1}$
En particulier $\frac{1}{C^{2}} - 1 \geq 0$; posons $k = \frac{1}{C^{2}} \geq 0$. Alors

$\forall x \in]x_{A},x_{B}[, y_{0}^{\prime}(x) \in \{-k, k\}.$

Constance de $y_{0}^{\prime}$. Si $k = 0$, alors $y_{0}^{\prime}$ est identiquement nulle sur $]x_{A},x_{B}[$, donc constante. Si
$k > 0$ : $y_{0}^{\prime}$ est continue sur l'intervalle $]x_{A},x_{B}[$ (car $y_{0}$ est de classe $\mathcal{C}^{2}$), donc, d'après le théorème
des valeurs intermédiaires, son image $y_{0}^{\prime}(]x_{A},x_{B}[)$ est un intervalle. Cet intervalle est contenu dans
$\{-k,k\}$; or les seuls intervalles contenus dans une paire de réels distincts sont $\varnothing$, $\{-k\}$ et $\{k\}$ (un
intervalle contenant $-k$ et $k$ contiendrait $0 \in/ \{-k,k\}$). L'image étant non vide, $y_{0}^{\prime}$ est constante sur
$]x_{A},x_{B}[$.
Conclusion. Notons $m$ la valeur constante de $y_{0}^{\prime}$ sur $]x_{A},x_{B}[$. La fonction $x \mapsto y_{0}(x) - mx$ a une
dérivée nulle sur l'intervalle $]x_{A},x_{B}[$ : elle y est constante, égale à un réel $p$. Ainsi $y_{0}(x) = mx + p$
pour tout $x \in]x_{A},x_{B}[$, et par continuité de $y_{0}$ sur $[x_{A},x_{B}]$, l'égalité s'étend aux extrémités. Donc

$y_{0}$ est affine sur $[x_{A},x_{B}].$

Les conditions $y_{0}(x_{A}) = y_{A}$ et $y_{0}(x_{B}) = y_{B}$ déterminent alors entièrement $y_{0}$ : $m = \frac{y_{B} - y_{A}}{x_{B} - x_{A}}$ et

$p = y_{A} - mx_{A}$. Le graphe de $y_{0}$ est le segment $[AB]$. $\square$

$y$
**un concurrent** $y \in \mathcal{C}$**,** $L(y) > L(y_{0})$
$B(x_{B},y_{B})$

$y^{\prime}dx$
$dx \sqrt{1 + y^{\prime2}}$
$ds = dx$

$A(x_{A},y_{A})$ **graphe de** $y0$ **:** $L$ **minimale**

$x$
$x_{A} x_{B}$

**Figure 5** – Partie III : parmi toutes les courbes de classe $\mathcal{C}^{2}$ joignant $A$ à $B$, la seule qui puisse
rendre extrémale la longueur $L(y) = \int \surd1 + y^{\prime2} dx$ est la fonction affine, dont le graphe est le
segment $[AB]$. Le petit triangle rappelle l'origine de l'intégrande : $ds^{2} = dx^{2} + dy^{2}$.

**Commentaire du correcteur.** Question très rentable : le calcul tient en trois lignes, et elle est
indépendante de toute la partie II (on n'y utilise que le résultat de la question 10). Deux pièges, que
nous jugeons responsables de la majorité des pertes. (i) Conclure de $y_{0}^{\prime2} =$ cte que $y_{0}^{\prime} =$ cte sans
justification : c'est faux en général (une fonction à valeurs dans $\{-1,1\}$ n'est pas constante), et la
continuité de $y_{0}^{\prime}$ jointe au théorème des valeurs intermédiaires est l'argument attendu. (ii) Ne pas
remarquer que $C /= 0$ avant de diviser — ici le signe de $1/\surd1 + y_{0}^{\prime2} > 0$ règle la question, mais il faut
l'écrire. Point de vigilance de fond : cette question ne démontre pas que la ligne droite minimise la
longueur. Elle démontre que si un extremum existe dans $\surd\mathcal{C}$, c'est nécessairement la droite. L'existence
$2 \frac{la fonction t \mapsto 1 + t^{2} é}{(x_{B} - x_{A})^{2} + (y_{B} - y_{A})^{2}} \prime$
du minimum, elle, se voit $\surd$ autrement : tant convexe, l'inégalité de Jensen
donne $L(y) \geq (x_{B} - x_{A}) 1 + m = \surd$ avec $m = \frac{y_{B}-y_{A}}{x_{B}-x_{A}} = \frac{1}{x_{B}-x_{A}} \int_{x_{A}}^{x_{B}} y$ ,
c'est-à-dire exactement la longueur du segment $[AB]$. Le signaler en une phrase montre que l'on a
compris la portée de la partie II; le titre exclamatif de l'énoncé est, de ce point de vue, un peu
optimiste.
## Partie IV — Le chemin le plus rapide est la cycloïde

Cadre et convention. Le lagrangien est ici

$\surd$
$f : (x,y,z) \mapstochar-\rightarrow \frac{1 + z^{2}}{y},$

de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}\times\mathbb{R}_{+}^{\star} \times\mathbb{R}$ : on applique donc la partie II avec $U = \mathbb{R}_{+}^{\star}$ et $V = \mathbb{R}$. Les contraintes
supplémentaires imposées à $\mathcal{C}$ dans cette partie ( $y > 0$ et $y^{\prime} < 0$ sur $]x_{A},x_{B}]$) sélectionnent la
branche de solution; nous supposons, comme l'énoncé y invite en affirmant que $y_{0}$ minimise $T$, que
$y_{0}$ réalise un extremum local de $T$ sur l'ensemble $\mathcal{C}$ de la partie II associé à ces $U$ et $V$ , de sorte que
les questions 9 et 10 s'appliquent.

**Remarque.** Interprétation physique : pour un point matériel lâché sans vitesse initiale et glissant
$\surd$
sans frottement, la conservation de l'énergie donne $v = 2g h$ où $h$ est la hauteur de chute. Le
temps de parcours vaut $\int ds/v = \sqrt{2g}\frac{1}{2g} \int \surd\frac{1+y^{\prime2}}{y} dx$ : à la constante multiplicative $1/\surd$ près (qui

ne change ni les extremums ni leur localisation), c'est bien la fonctionnelle $T$ de l'énoncé, la variable
$y$ mesurant la profondeur de chute.

**Question 12**

**Stratégie.** Même mécanique qu'en question dépend pas de $x$, donc Beltrami s'applique;
$\frac{11 : f ne}{y(1 + z^{2})}$
le calcul de $f - z \partial f/\partial z$ se simplifie en $1/\surd$ , d'où la relation demandée après passage à
l'inverse et élévation au carré.

**Rédaction.** Pour $(x,y,z) \in \mathbb{R} \times \mathbb{R}_{+}^{\star} \times \mathbb{R}$, on a $f(x,y,z) = (1 + z^{2})^{1/2}y^{-1/2}$, donc $\partial f/\partial x = 0$ et

$\frac{\partial f}{\partial z}(x,y,z) = \surd_{\frac{z}{1 + z^{2}}} \cdot \surd\frac{1}{y}.$

L'identité de Beltrami (question 10) fournit un réel $K$ tel que, pour tout $x \in]x_{A},x_{B}[$, en notant
$y_{0} = y_{0}(x)$ et $y_{0}^{\prime} = y_{0}^{\prime}(x)$ :

$\sqrt{\prime2}$
$\prime \prime2 \prime2$
$K = \frac{1 + y_{0}}{y_{0}} - y_{0} \cdot \frac{\prime}{0 y}\sqrt{0}_{\frac{y_{0}}{1 + y^{\prime2}}}\sqrt{0}= \frac{(1 + y_{0}}{y \surd 0}\sqrt{\surd 0}_{\frac{) - y_{0}}{1 + y^{\prime2}}}= \frac{1}{y_{0}(1 + y^{\prime2})}.$

Lélaevqeuraanutictaérr $yé_{0}($ p $x$ u$)$ i $\bigl($ s $1$ i $+$ nve $yr_{0}^{\prime}$ s $($ e $x$ r$)^{2}$: $\bigr)$ est strictement positive (car $y_{0}(x) > 0$), donc $K > 0$ et l'on peut

$\forall x \in]x_{A},x_{B}[, y_{0}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) = \frac{1}{K^{2}} =: C.$

Econnfisnta,nlatefoégnaclteioàn $Cx$ s $\mapsto$ ur $y]^{0}x(_{A}x,)x\bigl(1_{B}+[$, e $yl^{\prime 0}$ le $(x$ v$)a^{2}$ u $\bigr)$ teesntccoornet $C$ inueens $xu_{A}$ r $[$ e $xt^{A}$ e$,$ n $x^{B}x]_{B}$ (pcaarr $yp^{0}$ asessatgdeeàcllaaslsime i $\mathcal{C}$ t $e^{2}$). D: oétnacnt

$\exists C \in \mathbb{R}, \forall x \in [x_{A},x_{B}], y_{0}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) = C$

(et de plus $C > 0$). $\square$

**Commentaire du correcteur.** Question de calcul, à réussir intégralement. Trois points de vigilance. (i) Le calcul de $\partial f/\partial z$ : on dérive par rapport à $z$ seulement, la variable $y$ étant un paramètre;
l'erreur classique consiste à dériver $\surd(1 + z^{2})/y$ com $y$ dépendait de $z$. (ii) La simplification
$\surd\frac{me si}{1 + z^{2}}$
$\frac{(1+z^{2})-z^{2}}{...}$ : il faut réduire au même dénominateur , ce qui est exactement le même calcul
$\surd$
qu'en question 11 à un facteur $1/ y$ près — le signaler fait gagner du temps. (iii) L'énoncé demande
la relation sur le segment fermé $[x_{A},x_{B}]$ alors que la question 10 ne la donne que sur l'ouvert : le
passage à la limite par continuité est une ligne, mais c'est une ligne demandée. Piège de forme :
l'énoncé note $C$ la constante de cette question et $\surd$ i ose ensuite $C = 2$; ne pas la confondre avec la
$\frac{mp}{C}$
constante $C$ de la question 10, qui est ici $K = 1/$ .

**Question 13**

**Stratégie.** Étude de fonction élémentaire : domaine de définition (annulation du dénominateur),
stricte monotonie par le signe de la dérivée, calcul des limites aux bornes, puis théorème de la
bijection. La dérivée de la réciproque s'obtient par la formule usuelle, et l'on exprime $sin^{2}$ en fonction
de $cotan$ grâce à l'identité $1 + cotan^{2} = 1/sin^{2}$.

**Rédaction.** Domaine de définition. $cotan(x) = cos(x)/sin(x)$ est définie si et seulement si $sin(x) /=$
$0$, c'est-à-dire $x \in/ \pi\mathbb{Z}$. Donc
$\mathcal{D}_{cotan} = \mathbb{R} \backslash \pi\mathbb{Z}.$

Bijectivité sur $]0,\pi[$. Sur $]0,\pi[$, $sin$ ne s'annule pas : $cotan$ y est de classe $\mathcal{C}^{\infty}$ (quotient de fonctions
$\mathcal{C}^{\infty}$ à dénominateur non nul) et

$cotan^{\prime}(x) = \frac{-sin^{2}(x) - cos^{2}(x)}{sin^{2}(x)} = -\frac{1}{sin^{2}(x)} < 0.$

D $co$ o $s$ n $(x$ c$)co\rightarrow tan1$ eestt $s$ c $i$ o $n$ n $($ t $x$ i$)$ nu $\rightarrow$ e e $0t_{+}$ s,trdicotnecm $c$ e $o$ n $t$ t $a$ d $n$ é $($ c $x$ r$)$ o $\rightarrow$ issa $+$ nt $\infty$ e s;uqru$]$ a $0$ n$,\pi$ d $[$. $x$ S $\rightarrow$ es l $\pi$ i $m_{-}$ i,te $c$ s $os$ a $($ u $x$ x$)$ b $\rightarrow$ orn$-$ e $1$ s :eqtu $s$ a $in$ n $($ d $xx) \rightarrow\rightarrow 00_{+}^{+}$,,

dsuorncun $co$ i $t$ n $a$ t $n$ e $($ r $x$ va$)$ l $\rightarrow$ le),$-c\infty ot$. $a$ D $n$'raéparlèisseleutnheéobrièjemcteiodne ldaeb$]$ i $0$ je$,$ c $\pi$ t $[$ iosnur(flo'innctteirovnalcloenitminaugeeet strictement monotone

$\bigr]_{x}l_{\rightarrow}im_{\pi^{-}} cotan(x), xl_{\rightarrow}im_{0^{+}} cotan(x)\bigl[ = ] - \infty,+\infty[ = \mathbb{R}.$

On note $arccotan : \mathbb{R} \rightarrow]0,\pi[$ sa bijection réciproque; elle est continue et str $i_{2}$ ctement décroissante.

Dérivée de la réciproque. $cotan$ est dérivable sur $]0,\pi[$ et sa dérivée $-1/sin$ ne s'annule en aucun
point de $]0,\pi[$. Donc $arccotan$ est dérivable en tout point de $\mathbb{R}$, et pour $t \in \mathbb{R}$ :

$arccotan^{\prime}(t) = \frac{1}{cotan^{\prime} \bigl(arccotan(t)\bigr)} = -sin^{2} \bigl(arccotan(t)\bigr).$

Posons $\theta = arccotan(t) \in]0,\pi[$, de sorte que $cotan(\theta) = t$. L'identité $1 + cotan^{2}(\theta) = \frac{sin^{2} \theta+cos^{2} \theta}{sin^{2} \theta} =$
$\frac{1}{sin^{2} \theta}$ donne $sin^{2} \theta = \frac{1}{1+t^{2}}$. D'où

$\forall t \in \mathbb{R}, arccotan^{\prime}(t) = -\frac{1}{1 + t^{2}}.$

$\square$

$+\infty$ **en** $0^{+}$
$4$

$2 y = cotan(x)$

$x$
$\frac{\pi}{2} \pi$

$-2$

$-4 -$
$-\infty$ **en** $\pi$

**Figure 6** – La fonction $cotan$ sur $]0,\pi[$ : continue, strictement décroissante, de limites $+\infty$ en $0^{+}$
et $-\infty$ en $\pi^{-}$. Elle réalise donc une bijection de $]0,\pi[$ sur $\mathbb{R}$, ce qui définit $arccotan$.

**Commentaire du correcteur.** Question de cours déguisée — $arccotan$ n'est pas au programme,
l'énoncé la construit — et donc entièrement rédigeable. Les points où nous attendons des pertes :
(i) un domaine de définition écrit « $\mathbb{R} \backslash \{0,\pi\}$ » au lieu de $\mathbb{R} \backslash \pi\mathbb{Z}$; (ii) un intervalle image mal
orienté : $cotan$ étant décroissante, l'image de $]0,\pi[$ s'écrit $]lim_{\pi}-,lim_{0}+[$, et non l'inverse — ici cela ne
se voit pas puisque l'image est $\mathbb{R}$, mais l'ordre des bornes doit être correct; (iii) la réponse « $arccotan$
est dérivable sauf en certains points » — non : la dérivée de $cotan$ ne s'annule nulle part sur $]0,\pi[$,
donc la réciproque est dérivable partout sur $\mathbb{R}$; le « lorsque cela est possible » de l'énoncé est ici une
invitation à vérifier, pas un indice qu'il y a des exceptions (contrairement à la question 17, où il y en
a une). Point de vigilance : exprimer le résultat en fonction de $t$, et non laisser $-sin^{2}(arccotan(t))$,
qui n'est pas une réponse exploitable en question 15.

**Question 14**

**Stratégie.** La question 12 avec $C = 2$ donne $y_{0} = \frac{2}{1 + y^{\prime2}}$. Il suffit donc d'exprimer $1 - cos\theta$

$\prime 0 2$
en fonction de $cotan(\theta/2) = y_{0}$ : la formule de duplication $1 - cos\theta = 2sin (\theta/2)$ et l'identité
$1 + cotan^{2} = 1/sin^{2}$ font le lien immédiatement.

**R** (q **é** u **d** es **a** t **c** io **t** n **io** 1 **n** 3**.**) :Soit $x \in [x_{A},x_{B}]$. Posons $\theta = \theta(x) = 2arccotan\bigl(y_{0}^{\prime}(x)\bigr)$. Par définition de $arccotan$

$\frac{\theta}{2} = arccotan\bigl(y_{0}^{\prime}(x)\bigr) \in]0,\pi[$ et $cotan\bigl(\frac{\theta}{2}\bigr) = y_{0}^{\prime}(x).$

En particulier $\theta(x) \in]0,2\pi[$ et $sin(\theta/2) /= 0$.
D'une part, la formule de duplication $cos(2u) = 1 - 2sin^{2} u$ appliquée à $u = \theta/2$ donne

$1 - cos\theta = 2sin^{2}\bigl(\frac{\theta}{2}\bigr).$

D'autre part, l'identité $1 + cotan^{2}(u) = \frac{1}{sin^{2} u}$ (valable car $sinu /= 0$), appliquée à $u = \theta/2$, donne

$sin^{2}\bigl(\frac{\theta}{2}\bigr) = \frac{1}{1 + cotan^{2}(\theta/2)} = \frac{1}{1 + y^{\prime}(x)^{2}}_{0},$ d'où $1 - cos\bigl(\theta(x)\bigr) = \frac{2}{1 + y^{\prime}(x)^{2}}_{0}.$

Enfin, la question 12 avec $C = 2$ s'écrit $y_{0}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) = 2$, et comme $1 + y_{0}^{\prime}(x)^{2} /= 0$ :

$y_{0}(x) = \frac{2}{1 + y^{\prime}(x)^{2}}.$

$0$
En comparant les deux dernières égalités :

$\forall x \in [x_{A},x_{B}], y_{0}(x) = 1 - cos\bigl(\theta(x)\bigr).$

$\square$

**Remarque.** Comme l'énoncé impose $y_{0}^{\prime}(x) < 0$ pour $x \in]x_{A},x_{B}]$, on a $cotan(\theta/2) < 0$ avec $\theta/2 \in$
$]0,\pi[$, donc $\theta(x)/2 \in]\pi/2,\pi[$, c'est-à-dire $\theta(x) \in]\pi,2\pi[$. C'est la deuxième moitié d'une arche de
cycloïde qui est décrite : celle où l'ordonnée décroît de $2$ vers $0$. Nous réutiliserons ce fait à la
question 15.

**Commentaire du correcteur.** Question courte pour qui a le réflexe des formules de duplication;
bloquante sinon. Le piège que nous identifions : vouloir calculer $\theta(x)$ explicitement, ou dériver la
relation $\theta = 2arccotan(y_{0}^{\prime})$ — ce qui fait apparaître $y_{0}^{\prime\prime}$ et n'aboutit pas. Tout est ici algébrique. Deux
points de vigilance : (i) justifier $sin(\theta/2) /= 0$ avant d'utiliser $1+cotan^{2} = 1/sin^{2}$ et avant de diviser
— cela découle de $\theta/2 \in]0,\pi[$, image de $arccotan$; (ii) ne pas confondre $1 - cos\theta = 2sin^{2}(\theta/2)$ avec
$1 + cos\theta = 2cos^{2}(\theta/2)$ : l'erreur d'une formule sur l'autre donne $y_{0} = 2/(1 + tan^{2})$ et fait échouer
toute la suite.

**Question 15**

**S** rqiu **t** ve **r** és **a** et **t** ie **é** os **g** nt **ie** n1**.** 4ull—eO,ncc'eechsqte-uràci-hddeioreànnqmeuoe $yn_{\prime}\theta$ t $r^{\prime}=($ e $x$ r$)\theta$ q $\bigl(_{\prime}1$ u $s$ e $i-nx\theta co\mapsto$— $s\theta(\theta$ e $x($ t $x)\right)$ on$-=$ l $s1$ a $i$. $n$ c $($ Po $\theta$ on $($ u $x$ frr$)$ o$)$ nl'$-$ toeb $x$ tàeen $y$ sit $r_{\prime}$,c $=$ oonn $c$ sd $o$ taé $ta$ nri $n$ tve $($ e, $\theta/$ lda $2$ o$)$ nr,ecleanqtuiouentsiladiseadnléat-

$0 0$
$sin\theta = 2sin(\theta/2)cos(\theta/2)$. La division par $cos(\theta/2)$ doit être justifiée : c'est ici qu'intervient l'hypothèse $y_{0}^{\prime} < 0$.

**Rédaction.** Régularité de $\theta$. $y_{0}$ est de classe $\mathcal{C}^{2}$, donc $y_{0}^{\prime}$ est de classe $\mathcal{C}^{1}$ sur $[x_{A},x_{B}]$; $arccotan$
est dérivable sur $\mathbb{R}$, de dérivée $t \mapsto -1/(1 + t^{2})$ continue (question 13), donc de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$. Par
composition, $\theta = 2arccotan\circ y_{0}^{\prime}$ est de classe $\mathcal{C}^{1}$ sur $[x_{A},x_{B}]$.
Une relation entre $\theta^{\prime}$ et $\theta$. Dérivons l'égalité $y_{0}(x) = 1 - cos(\theta(x))$ de la question 14 : pour tout
$x \in [x_{A},x_{B}]$, $\bigl( \bigr) \bigl( \bigr)$
$y_{0}^{\prime}(x) = \theta^{\prime}(x) sin\bigl(\theta(x)\bigr) = 2\theta^{\prime}(x) sin \frac{\theta(x)}{2} cos \frac{\theta(x)}{2} .$

Par ailleurs, par définition de $\theta$, $y_{0}^{\prime}(x) = cotan\Bigl(\frac{\theta(x)}{2}\Bigr) = \frac{cos(\theta(x)/2)}{sin(\theta(x)/2)}$. En égalant et en multipliant

les deux membres par $sin(\theta(x)/2) /= 0$ :

$cos\bigl(\frac{\theta(x)}{2}\bigr) = 2\theta^{\prime}(x) sin^{2}\bigl(\frac{\theta(x)}{2}\bigr)cos\bigl(\frac{\theta(x)}{2}\bigr).$ (2)

Simplification par $cos(\theta/2)$. Soit $x \in]x_{A},x_{B}]$. L'énoncé impose $y_{0}^{\prime}(x) < 0$, donc $cotan(\theta(x)/2) < 0$
avec $\theta(x)/2 \in]0,\pi[$ : comme $sin(\theta(x)/2) > 0$ sur $]0,\pi[$, on en déduit $cos(\theta(x)/2) < 0$, en particulier
$cos(\theta(x)/2) /= 0$. On peut donc simplifier $(2)$ par $cos(\theta(x)/2)$ :

$1 = 2\theta^{\prime}(x)sin^{2}\bigl(\frac{\theta(x)}{2}\bigr) = \theta^{\prime}(x)\bigl(1 - cos\theta(x)\bigr),$

en réutilisant $1 - cos\theta = 2sin^{2}(\theta/2)$. $\bigl( \bigr) 1$

Conclusion. Posons $\Lambda(x) = \theta(x) - sin \theta(x) - x$, fonction de classe $\mathcal{C}$ sur $[x_{A},x_{B}]$. Pour $x \in$
$]x_{A},x_{B}]$ :

$\Lambda^{\prime}(x) = \theta^{\prime}(x) - \theta^{\prime}(x)cos\bigl(\theta(x)\bigr) - 1 = \theta^{\prime}(x)\bigl(1 - cos\theta(x)\bigr) - 1 = 1 - 1 = 0.$

$\Lambda^{\prime}$ est donc nulle sur l'intervalle $]x_{A},x_{B}]$, sur lequel $\Lambda$ est par conséquent constante, égale à un réel
$-c$. Enfin, $\Lambda$ est continue sur $[x_{A},x_{B}]$, donc $\Lambda(x_{A}) = lim_{x\rightarrow x}+_{A} \Lambda(x) = -c$ : la constance vaut sur
$[x_{A},x_{B}]$ tout entier. Ainsi

$\exists c \in \mathbb{R}, \forall x \in [x_{A},x_{B}], x = \theta(x) - sin\bigl(\theta(x)\bigr) + c.$

Adeutcryecmloeïndet.dit, la courbe cherchée admet le paramétrage $\theta \mapsto \bigl(\theta -sin\theta +c, 1-cos\theta\bigr)$ : c'est un ar $\square$ c

$y$

$2 \theta \in]0,\pi[ A$

**roue de rayon** $1$

$\theta \in]\pi,2\pi[$ : $y^{\prime} < 0 B$
$\frac{0}{c 2\pi + c} x$

**Figure 7** – L'arche de cycloïde $\theta \mapsto (\theta-sin\theta+c, 1-cos\theta)$, trajectoire d'un point fixé sur une roue
de rayon $1$ roulant sans glisser. La contrainte $y_{0}^{\prime} < 0$ de l'énoncé sélectionne la branche descendante
( $\theta \in]\pi,2\pi[$, en rouge), sur laquelle se placent $A$ et $B$.

**Commentaire du correcteur.** Question la plus exigeante de la partie IV, et à notre avis l'une
des trois questions décisives du sujet. Le déclic — dériver $y_{0} = 1-cos\theta$ plutôt que la définition de $\theta$
— n'est pas donné par l'énoncé. Points de vigilance : (i) établir d'abord que $\theta$ est dérivable (via la
question 13, qui montre que $arccotan$ l'est partout); sans cela toute la question est bancale; (ii) justifier la division par $cos(\theta/2)$ : c'est le seul endroit du problème où l'hypothèse $y_{0}^{\prime} < 0$ sur $]x_{A},x_{B}]$
sert vraiment, et l'énoncé ne l'a pas mise là par hasard. Une copie qui divise sans commentaire perd
le bénéfice de l'argument; (iii) traiter le point $x_{A}$ à part, par continuité : l'hypothèse de signe n'y est
pas donnée. Enfin, une vérification qui rassure et coûte deux lignes : en reportant $x = \theta - sin\theta + c$
et $y_{0} = 1-cos\theta$ dans $y_{0}(1+y_{0}^{\prime2}) = 2$, on retrouve bien une identité, ce qui confirme le paramétrage.
## Partie V — Une application à une structure optimale : la caténoïde

$\sqrt{1 + z^{2}} \infty 3$
Cadre. Le lagrangien est $f : (x,y,z) \mapsto y$ , de classe $\mathcal{C}$ sur $\mathbb{R}$ : on applique la partie II
avec $U = V = \mathbb{R}$, l'ensemble $\mathcal{C}$ de cette partie coïncidant alors avec celui de la partie II (avec $x_{A} = 0$,
$x_{B} = 1$, $y_{0} = y_{1} = 1$). Le facteur constant $2\pi > 0$ ne modifie ni les extremums ni leur nature : $y_{0}$
rend extrémale $y \mapsto \int_{0}^{1} y\surd1 + y^{\prime2} dx$ si et seulement si elle rend extrémale $T$.

$y_{0}(x) = 1_{c} ch(c(x - 1_{2}))$
$1$

$1c$

$x$

$x = 0 x = 1$

**F** adue **ig** tso **u** auv **r** ro **e** nd,e **8** dl'–'aaxiLreea $(2O$ c $\pi$ a $x$ t $\int_{0}^{1})$ é,nso $y$'ï $\surd$ adpe $1$ p:u $+$ ys $y$ u $a_{\prime}$ n $r_{2}$ fta $d$ sc $x$ uermelniengsiemdnedaulrexée(cqepuracerlsetlsiaounrnsoitt1aé6tdieo'tnab1d8sce)i.slLsaeescrh $0$ aayeîontne $1$ t.mteCin' $x$ eims $\mapsto$ tall $a^{\frac{1}{c}}1$ f$/c$ o $hc$ rm $\bigl($ e $c$ se $($ t $x$ dau$-$ ttfi $e^{\frac{1}{2}}$ iln$)$ m $\bigr)$ t

au col, en $x = 1/2$, par symétrie.

**Question 16**

**Stratégie.** Une $\surd$ troisième fois, $f$ ne dépend pas de $x$ : Beltrami s'applique et le calcul de $f-z \partial f/\partial z$
se simplifie en $y/ 1 + z^{2}$. Reste à montrer que la constante obtenue est non nulle, ce que donne
l'évaluation en $x = 0$ où $y_{0}(0) = 1$.

$\sqrt{1 + z^{2}}$
**Rédaction.** Posons $f(x,y,z) = y$ (le facteur $2\pi$ est mis de côté, comme expliqué ci-dessus).
Alors $\frac{\partial f}{\partial x} = 0$ et

$\frac{\partial f}{\partial z}(x,y,z) = \surd_{\frac{yz}{1 + z^{2}}}.$

L'identité de Beltrami (question 10) fournit $K \in \mathbb{R}$ tel que, pour tout $x \in]0,1[$ :

$\sqrt{1 + y^{\prime2}} \prime_{2} \prime_{2}$
$K = y_{0} 0 - y_{0}^{\prime} \cdot \frac{\prime}{\surd 0}_{\frac{y_{0} y_{0}}{1 + y^{\prime2}}} = y_{0} \frac{(1 + y_{0}}{0}\sqrt{\surd 0}_{\frac{y_{0} ) -}{1 + y^{\prime2}}}= \frac{y_{0}(x)}{1 + y^{\prime}(x)^{2}}.$

La fonction $x \mapsto \frac{y_{0}(x)}{1 + y^{\prime}(x)^{2}}$ est continue sur $[0,1]$ ( $y_{0}$ est de classe $\mathcal{C}^{2}$ et le dénominateur ne
$\surd 0$
s'annule pas) : constante égale à $K$ sur $]0,1[$, elle vaut encore $K$ en $0$ et en $1$ par continuité. En
particulier, en $x = 0$ où $y_{0}(0) = 1$ :

$K = \sqrt{\surd 0}_{\frac{y_{0}(0)}{1 + y^{\prime}(0)^{2}}}= \frac{1}{1 + y^{\prime}(0)^{2}} > 0.$

$0$
Donc $K /= 0$; posons $c = \frac{1}{K}$, réel non nul (et même $c \geq 1$, puisque $K \in]0,1]$). La relation

$\sqrt{1 + y^{\prime}(x)^{2}}_{\prime 2}$
$y_{0}(x) = K 1 + y_{0}(x)$ s'écrit alors $\surd 0 = cy_{0}(x)$, et en élevant au carré :

$\exists c \in \mathbb{R}^{\star}, \forall x \in [0,1], 1 + y_{0}^{\prime}(x)^{2} = c^{2} y_{0}(x)^{2}.$

$\square$

$\sqrt{1 + y^{\prime2}}$
**Remarque.** Au passage, la relation $y_{0} = K 0$ avec $K > 0$ montre que $y_{0}(x) > 0$ pour tout
$x \in [0,1]$ : le film de savon ne traverse pas l'axe de révolution, ce qui est rassurant. On a même
$y_{0} \geq K = 1/c$, avec égalité exactement là où $y_{0}^{\prime}$ s'annule.

**Commentaire du correcteur.** Question jumelle des questions 11 et 12 : le même calcul, pour
la troisième fois. Le seul point réellement demandé en plus est la non-nullité de $c$, c'est-à-dire de $K$
— et c'est là que nous attendons les pertes : beaucoup de copies poseront $c = 1/K$ sans justifier
$K /= 0$, alors que l'énoncé insiste (« il existe un réel $c$ non nul »). L'argument est immédiat une fois
qu'on pense à évaluer en $x = 0$, où la condition au bord $y_{0}(0) = 1$ donne la valeur de $K$. Deuxième
po vigilance : l'élévation au carré est ici licite sans discussion de signe car les deux membres
$\frac{int de}{1 + y^{\prime2}}$
$\surd 0$ et $cy_{0}$ sont positifs — mais il faut avoir établi $y_{0} > 0$, ce que la relation elle-même fournit.
Troisième point : ne pas oublier de traiter le facteur $2\pi$ (le dire en une phrase suffit); l'appliquer à
l'intérieur de Beltrami donnerait $K^{\prime} = 2\pi K$ et le même résultat, mais avec $c = 2\pi/K^{\prime}$.

**Question 17**

**Stratégie.** Étude de fonction, en tout point analogue à la question 13 : monotonie stricte par le
signe de $sh$, limites aux bornes, théorème de la bijection, puis dérivée de la réciproque. La différence
essentielle : $ch^{\prime}(0) = sh(0) = 0$, donc $argch$ n'est pas dérivable en $1$ — c'est le sens du « lorsque cela
est possible ».

**Rédaction.** La fonction $ch : x \mapsto \frac{e^{x}+e^{-x}}{2}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, de dérivée $ch^{\prime} = sh : x \mapsto \frac{e^{x}-e^{-x}}{2}$.

Monotonie. Pour $x > 0$, $e^{x} > 1 > e^{-x}$ donc $sh(x) > 0$; et $sh(0) = 0$. Ainsi $ch^{\prime} > 0$ sur $\mathbb{R}_{+}^{\star}$ : $ch$
est continue sur $\mathbb{R}_{+}$ et strictement croissante sur $\mathbb{R}_{+}$ (sa dérivée est strictement positive sauf en un
point isolé).
Bornes. $ch(0) = 1$ et $ch(x) \geq \frac{e^{x}}{2} \rightarrow +\infty$ quand $x \rightarrow +\infty$. $\bigl[ \bigl[$

D'après le théorème de la bijection, $ch$ réalise une bijection de $\mathbb{R}_{+}$ sur l'intervalle $ch(0),lim_{+\infty} ch =$
$[1,+\infty[$. On note $argch : [1,+\infty[\rightarrow \mathbb{R}_{+}$ sa réciproque, continu $e_{\prime}$ et strictement croissante.
Dérivabilité de la réciproque. $ch$ est dérivable sur $\mathbb{R}_{+}$ et $ch = sh$ ne s'annule sur $\mathbb{R}_{+}$ qu'en $0$,
dont l'image est $ch(0) = 1$. Donc $argch$ est dérivable en tout point de $]1,+\infty[$, et n'est pas dérivable
en $1$ : son taux d'accroissement en $1$ tend vers $+\infty$, puisque $ch^{\prime}(0) = 0$ (la courbe de $argch$ y admet
une demi-tangente verticale). Pour $t > 1$, en posant $u = argch(t) > 0$ :

$argch^{\prime}(t) = \frac{1}{sh\bigl(argch(t)\bigr)} = \frac{1}{sh(u)}.$

L'identit $\surd$ é $) - sh^{2}(u) = 1$ donne $sh^{2}(u) = t^{2} - 1$, et comme $u > 0$ on a $sh(u) > 0$, donc
$\frac{ch^{2}(u}{t^{2} - 1}$
$sh(u) =$ . D'où
$\forall t > 1, argch^{\prime}(t) = \surd_{\frac{1}{t^{2} - 1}}.$

$\square$

$3 ch y = x$

$2 argch$

$1$

$x$
$1 2 3$

**Figure 9** – $ch$ restreinte à $\mathbb{R}_{+}$ et sa réciproque $argch$, symétriques par rapport à la droite $y = x$. La
tangente horizontale de $ch$ en $0$ devient une demi-tangente verticale de $argch$ en $1$ : c'est pourquoi
$argch$ n'est dérivable que sur $]1,+\infty[$.

**Commentaire du correcteur.** Question de cours — à ceci près que les fonctions hyperboliques
réciproques sont hors programme en MP : l'énoncé les construit, et il faut donc tout démontrer, sans
invoquer un quelconque « résultat connu » sur $argch$. Points de vigilance : (i) l'intervalle image est
$[1,+\infty[$, fermé en $1$ (la borne est atteinte, en $x = 0$); écrire $]1,+\infty[$ est une faute qui se paie ensuite
en question 18; (ii) la non-dérivabilité en $1$ doit être signalé $\surd$ e st exactement ce que demande
$\frac{— c'e}{t^{2} - 1}$
lq $e_{2}u_{u}$ e« dloornsn $q_{u}$ eue $u$ c $>$ ela $0$.eSstigpnoaslosinbsleau»s;si(iqiui)e lle'ocnalpceuultdeexp $sh$ li $($ c $u$ it$)$ er $=argch(t) =$ ex $ln$ ig $\bigl($ e $t +$ de $\surd$ t $t$ r $2$ an$-$ ch $1$ e $\bigr)$ relne rséigsonlev,ancet

$e - 2te + 1 = 0$; ce n'est pas demandé, mais c'est une vérification indépendante utile.

**Question 18**

**Stratégie.** La relation de la question 16 se résout ne équation différentielle autonome du
$\prime \frac{comme u}{c^{2}y^{2} - 1}$
premier ordre : sous les hypothèses données, $y_{0} = \surd 0$ . Plutôt que de séparer les variables et
d'intégrer « à la physicienne », on remarque directement que la fonction $x \mapsto argch(cy_{0}(x))$ a pour
dérivée la constante $c$ : c'est précisément l'usage de la question 17. On intègre, puis on inverse.

**Remarque préalable sur l'énoncé.** L'hypothèse « $y_{0}^{\prime}(x) > 0$ pour tout $x \in [0,1]$ » est incompatible avec les conditions au bord $y_{0}(0) = y_{0}(1) = 1$ : une fonction strictement croissante sur $[0,1]$
vérifie $y_{0}(1) > y_{0}(0)$. Nous menons donc le calcul sur un intervalle $I \subset [0,1]$ non trivial sur lequel les
hypothèses $y_{0}^{\prime} > 0$ et $c^{2}y_{0}^{2} > 1$ sont satisfaites — ce qui donne l'expression demandée — puis nous
déterminons le profil complet sur $[0,1]$, sans hypothèse de signe.

**Rédaction.** Quitte à changer $c$ en $-c$ (seul $c^{2}$ intervient dans la relation de la question 16), on
suppose $c > 0$; c'est d'ailleurs le cas avec la normalisation $c = 1/K$ obtenue en question 16.
Signe et équation. D'après la remarque de la question 16, $y_{0} > 0$ sur $[0,1]$. Soit $I$ un intervalle
non trivial de $[0,1]$ sur lequel $y_{0}^{\prime} > 0$ et $c^{2}y_{0}^{2} > 1$. Comme $c > 0$ et $y_{0} > 0$, la condition $c^{2}y_{0}^{2} > 1$
équivaut à $cy_{0}(x) > 1$. La relation de la question 16 donne $y_{0}^{\prime}(x)^{2} = c^{2}y_{0}(x)^{2} - 1 > 0$, et comme
$y_{0}^{\prime}(x) > 0$ : $\sqrt{c^{2}y_{0}(x)^{2} - 1}$
$\forall x \in I, y_{0}^{\prime}(x) = > 0.$

d $c$ é $yr_{0}$ i $($ Iv $x$ na$)$ tbélg $\in$ era$]$ e $1$ tt$,$ io $+$ dne $\infty$. $a$ P $[r$,o $g$ ds $c$ o $h$ on,ms $u$ a $u$ ien $($ s $x$ et$)$ dd $=$ eérd $a$ iv $r$ éa $g$ rbi $c$ vl $h$ ea $\bigl($ bs $c$ iul $y$ ir $t^{0}$ é $(Ix$ de$)$ et $\bigr) a$ p $r$ o $g$ u $c$ r $hx$ (q $\in$ ue $I$ st:ioc'nes1t7l)i.ciPtearcacrom $cyp^{0}$ o $($ s $x$ i$)$ ti $>$ on $1$ d $\geq$'un $1$ e, eftonmctêimone

$u^{\prime}(x) = \sqrt{c^{2}y_{0}(x)^{2} - 1}\frac{\prime}{cy (x) - 1}_{\frac{cy_{0}(x)}{\bigl( \bigr)^{2}}} = \frac{c}{\surd} = c.$
$\sqrt{c^{2}y_{0}(x)^{2} - 1}$

$0$

$u$ rAé $($ ic $x$ ni$)$ psir $=$ o $uq^{\prime}c$ u $x-$ e $+$, $c$ e $b$ t $=$ p $cx$ o $0$ u $+$ rsut $b$ ro $=$ ul'ti $u$ n $x($ t $x$ e $\in$ r$)$ v $I\geq$ a,ll $0$ ce')e $I$ s:,t-dào-dnicre $xar\mapsto gchu\left(xc)y_{0}-(xc)x\bigr) =$ y e $c$ s $x$ t $+$ co $b$ n. sEtnanctoem:piolseaxnitstpea $b$ r $c\in h \mathbb{R}$ (bitjeelctqioune

$\forall x \in I, y_{0}(x) = \frac{1}{c} ch(cx + b) = \frac{e^{cx+b} + e^{-(cx+b)}}{2c}, (b,c) \in \mathbb{R} \times \mathbb{R}_{+}^{\star}.$

Vérification. Réciproquement, pour une telle fonction, $y_{0}^{\prime} = sh(cx+b)$ et $1+y_{0}^{\prime2} = 1+sh^{2}(cx+b) =$
$ch^{2}(cx + b) = c^{2}y_{0}^{2}$ : la relation de la question 16 est bien satisfaite. La courbe obtenue est une
chaînette, et la surface de révolution associée la caténoïde annoncée.
Confirmation de l'incompatibilité des hypothèses. Si l'on prenait les hypothèses de l'énoncé à la
lettre, on aurait $I = [0,1]$ et $y_{0} = \frac{1}{c} ch(cx+b)$ sur $[0,1]$; les conditions au bord s'écriraient $ch(b) = c$
eàcto $x$ m $ch$ m $=($ e $c1+c//=2b$,$)0$ d, $=$ oinl $c$ cr,edsdté'ecorù $b$ o $=$ i $c$ s $h$ s$-$ a $(b$ n $c)$ t$/$ e $2=$.pLu $ch$ ias $($ f $c$ corn $+$ ocits $b$ is$)$ oa,nndtsoeenr:ac,ietl $c$ la $h$ elocérotsan $x$ ntrt $\mapsto$ edpiat $\frac{1}{c}$ ir $cy$ e $h_{\prime}\bigl($ e $>c$ t $(x$ in $0-$ jescu $\frac{1}{2}$ tr$)$ i $\bigr)$ v $[$,e $0$ s$,$ ys $1$ um$]$ r.éL $\mathbb{R}$ tr $e^{+}$ isq,uh $\vert$ ey $b\vert$ ppoa $=$ trhr $\vert$ è $c$ aspe $+$ pso $b$ dr $\vert$ et;

$0$
l'énoncé sont donc bien contradictoires, et l'expression encadrée ci-dessus est la réponse attendue,
valable sur tout sous-intervalle où elles sont satisfaites.
Le profil complet de la caténoïde (hors énoncé). On peut déterminer $y_{0}$ sur $[0,1]$ sans l'hypothèse
de signe. La relation de la question 16 est dérivable ( $y_{0}$ est de classe $\mathcal{C}^{2}$) : $2y_{0}^{\prime}y_{0}^{\prime\prime} = 2c^{2}y_{0}y_{0}^{\prime}$, soit

$\forall x \in [0,1], y_{0}^{\prime}(x)\bigl(y_{0}^{\prime\prime}(x) - c^{2}y_{0}(x)\bigr) = 0.$

Notons $Z = \{x \in [0,1], y_{0}^{\prime}(x) = 0\}$. Si $Z$ est d'intérieur vide, l'ouvert $[0,1]\backslash Z$ est dense, la fonction
continue $y_{0}^{\prime\prime} -c^{2}y_{0}$ y est nulle, donc nulle sur $[0,1]$ tout entier. On a alors $y_{0}^{\prime\prime} = c^{2}y_{0}$ sur $[0,1]$, si bien
qpavueeremc $yxe^{0}$ teds $=$ t'éd $u$ cer$/$ i $c$ lra.efS $A$ oirma $=$ ue $\frac{1}{c}$ c $A$ o $ch$ n $c(h$ t $u$ r $($ a $c)$ i $x$ ree$)$ t $+ZBB$ c $=s$ o $h$ n$-($ t $c$ i $\frac{1}{c}$ e $x$ n $s)h$ t; $($ lu $u$ en$)$ rei(npàtoeurrntvdasalilgnensne $1$ og $+$ nlo $y$ t $b^{\prime 0}r^{2}$ aivl $=$ ipar $c$ l, $è^{2}$ s $yy)^{2 0}$, ddyooennsncte $y$ c $c_{0}o^{2}($ n $(x$ s $A)$ t $a^{2}=-$ nt $\frac{1}{c}B$ e $c^{2}$ e $h)$ t $\bigl(=$ l $c$ a $(x1$ r,e$-$ lcae $x$ tq $i_{0}$ o$)$ un $\bigr)$ i

$0 0$
de la question 16 y impose $y_{0} \equiv 1/c$; un tel palier ne peut se raccorder de façon $\mathcal{C}^{2}$ à un arc de
chaînette (la dérivée seconde vaudrait $0$ du côté du palier et $c /= 0$ de l'autre), donc $y_{0}$ est constante
sur $[0,1]$ entier. Il reste donc deux possibilités : la chaînette $y_{0} = \frac{1}{c} ch(c(x - x_{0}))$ sur $[0,1]$, ou la
fonction constante $y_{0} \equiv 1/c$, c'est-à-dire $y_{0} \equiv 1$ et $c = 1$ (le cylindre) — cette dernière vérifie
bien la relation de la question 16 mais pas l'équation d'Euler-Lagrange ( $\partial f/\partial y = \surd1 + y_{0}^{\prime2} = 1$ et
$\frac{d}{dx}(\partial f/\partial z) = 0$), ce qui rappelle que Beltrami est une conséquence de l'équation d'Euler-Lagrange
et non un équivalent. Pour la chaînette, les conditions $y_{0}(0) = y_{0}(1) = 1$ donnent $x_{0} = 1/2$ par le
calcul ci-dessus, et il reste l'équation $ch(c/2) = c$ d'inconnue $c > 0$ :

$y_{0}(x) = \frac{1}{c} ch\bigl(c\bigl(x - \frac{1}{2}\bigr)\bigr),$ avec $ch\Bigl(\frac{c}{2}\Bigr) = c.$

Cette dernière équation admet exactement deux solutions strictement positives (l'étude de $c \mapsto$
$ch(c/2) - c$, convexe, de dérivée $\frac{1}{2} sh(c/2) - 1$ s'annulant en un unique point, montre qu'elle décroît
puis croît, avec une valeur $1 > 0$ en $c = 0^{+}$, un minimum strictement négatif et une limite $+\infty$);
numériquement $c \simeq 1,18$ et $c \simeq 4,25$. Le profil est symétrique par rapport à $x = 1/2$, où il atteint
son rayon minimal $1/c$ : la courbe décroît sur $[0,1/2]$ puis croît sur $[1/2,1]$, ce qui confirme que
l'hypothèse « $y_{0}^{\prime} > 0$ sur $[0,1]$ » de l'énoncé ne peut valoir que sur $[1/2,1]$. $\square$

**Commentaire du corre** Dernière question, et de loin la plus riche. Trois niveaux de ré-
$\prime \frac{cteur.}{c^{2}y^{2} - 1}$
ponse : (a) écrire $y_{0} = \surd 0$ (le signe!), (b) reconnaître que $argch(cy_{0})$ a pour dérivée $c$ —
c'est tout l'objet de la question 17, et le candidat qui ne fait pas le lien reste bloqué, (c) conclure par
$y_{0} = \frac{1}{c} ch(cx+b)$. Points de vigilance : (i) vérifier $cy_{0} > 1$ strictement avant d'invoquer la dérivabilité
de $argch$, qui échoue en $1$ — c'est exactement pourquoi l'énoncé ajoute l'hypothèse $c^{2}y_{0}^{2} > 1$; (ii) ne
pas séparer les variables sans précaution (« $dy/\surd c^{2}y^{2} - 1 = dx$ ») : la rédaction par composition
avec $argch$ est irréprochable et aussi rapide; (iii) signaler l'incompatibilité de l'hypothèse $y_{0}^{\prime} > 0$
sur $[0,1]$ avec les conditions au bord. Une copie qui repère cette contradiction, la traite proprement
et donne tout de même la forme générale nous paraît meilleure qu'une copie qui applique mécaniquement l'énoncé. Signalons enfin, pour la culture, le phénomène physique sous-jacent : l'équation
$ch(c/2) = c$ n'a de solution que si les cercles ne sont pas trop éloignés l'un de l'autre (ici, distance
$1$ pour un rayon $1$); au-delà d'un rapport critique, le film de savon se rompt et laisse place à deux
disques séparés. Des deux solutions, seule celle de plus petit $c$ (le col le plus large) correspond à un
minimum stable.
## Bilan

Le sujet est d'une grande cohérence : un unique fil (la condition nécessaire du premier ordre en
calcul des variations) parcouru de la construction de l'outil (parties I et II) à trois applications de
difficulté croissante (parties III, IV, V). Les techniques mobilisées sont strictement au programme
de MPSI–MP : récurrence et théorème de la limite de la dérivée (Q1–Q2), continuité et compacité
(Q4, Q6, Q7), théorème de dérivation sous le signe intégral (Q7), théorème de Fermat et intégration
par parties (Q8), règle de la chaîne et fonctions de plusieurs variables (Q7, Q10), théorème de la
bijection et dérivée de la réciproque (Q13, Q17), équations différentielles du premier ordre résolues
par primitivation (Q15, Q18). Aucun outil hors programme n'a été nécessaire : en particulier, nous
n'avons utilisé ni différentielle de Fréchet, ni théorème de Cauchy-Lipschitz, ni fonction hyperbolique
réciproque « du cours » — $arccotan$ et $argch$ étant intégralement construites par les questions 13
et 17.
Les trois questions sur lesquelles se creusent, selon nous, les écarts sont la **Q6** (uniformité par
compacité), la **Q7** (domination) et la **Q15** (paramétrage de la cycloïde). Les questions 11, 12, 13,
16 et 17, elles, sont accessibles à toute copie ayant compris l'énoncé de Beltrami, même sans avoir
démontré la partie II : c'est là que se joue l'essentiel du rendement.
