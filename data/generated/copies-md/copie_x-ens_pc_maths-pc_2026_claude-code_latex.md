# Corrigé — Composition de mathématiques

X-ESPCI-ENS, concours d'admission 2026 — filière PC, épreuve $n^{o}$ 1

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.
**Thème et fil directeur.** Le sujet construit, en trois parties, la théorie des modèles d'Ising du
ferromagnétisme. La première partie est un cours d'analyse convexe : inégalités des pentes, stabilité
de la convexité par limite simple, convergence des dérivées, caractérisation hessienne, et l'objet
central de toute la suite — la fonction génératrice des cumulants $\varphi(\lambda) = ln\mathbb{E}[e^{\lambda\cdot X}]$, dont on montre
qu'elle est convexe parce que sa hessienne est une matrice de covariance. La deuxième partie traite
le modèle d'Ising unidimensionnel sur un anneau par la matrice de transfert : l'énergie devient un
produit matriciel, la fonction de partition une trace, et l'énergie libre par site la plus grande valeur
propre. La troisième partie traite le modèle de champ moyen (Curie–Weiss) par grandes déviations
: la fonction de taux $I$ sort de la formule de Stirling, et l'énergie libre est un $sup$ de Legendre. Le fil
directeur est toujours le même : la convexité de l'énergie libre autorise à échanger limite et dérivation
(question 4), et c'est cet échange qui donne l'aimantation. Le sujet culmine sur la transition de phase
: la dérivabilité de $h \mapsto g(\beta,h)$ en $0$ se perd exactement pour $\beta > \frac{1}{2}$.

**Carte stratégique.** Le rapport du jury de cette session n'est pas encore publié ; les commentaires
ci-dessous signalent donc les pièges de la rédaction, sans rien attribuer au jury. Trois remarques
d'ordre général :
• Les questions 1, 2, 4, 8, 10, 20, 22, 27 sont des questions de cours déguisées et doivent être traitées
vite et sans faille : elles portent le socle de points.
• La question 4 (convergence des dérivées) est l'outil du sujet : elle est réemployée telle quelle aux
questions 16, 18 et 30. La négliger coûte trois questions.
• Les questions 24, 25 et 29 demandent de l'unicité, pas seulement de l'existence : la concavité de
$x \mapsto th(2\beta x + h)$ est l'argument attendu.

**Remarque liminaire sur l'énoncé (question 21).** La fonction

$I(x) = \frac{1 + x}{2} ln\Bigl(\frac{1 + x}{2}\Bigr) + \frac{1 - x}{2} ln\Bigl(\frac{1 - x}{2}\Bigr)$

telle qu'elle est définie dans l'énoncé vérifie $I(0) = -ln2$, alors que le calcul de la question 21 conduit
à la limite $I(x) + ln2$ (qui vaut bien $0$ en $x = 0$, comme il se doit puisque $\mathbb{P}[S_{N} = 0]$ ne décroît pas
exponentiellement). La normalisation cohérente avec la formule admise pour $g$ — et avec la valeur
$g(0,0) = 0$ imposée par $G_{N}(0,0) = 0$ — est donc l'entropie relative

$I(x) = I(x) + ln2 = \frac{1 + x}{2} ln(1 + x) + \frac{1 - x}{2} ln(1 - x) \geqslant 0, I(0) = 0.$
$\widetilde \widetilde$

Nous démontrons la question 21 sous la forme exacte $lim-\frac{1}{N} ln\mathbb{P}[S_{N} = u_{N}] = I(x) = I(x) + ln2$,
$\widetilde$
en le signalant, et nous utilisons $I$ dans toute la suite. Cela ne change rien aux questions 23 à 32 :
$I$ et $I$ diffèrent d'une constante, $\widetilde{do}$ nc $I^{\prime} = I^{\prime}$, $I^{\prime\prime} = I^{\prime\prime}$, et les points où le supremum est atteint —
seul $\widetilde{ob}$ jet des questions suivantes — sont i $\widetilde{de}$ ntiques $\widetilde{.}$

## Première partie — convexité et fonction génératrice des cumulants

**Question 1**

**Stratégie.** Tout repose sur le lemme des trois pentes : pour une fonction convexe, le taux
d'accroissement $t \mapsto \frac{g(x+t)-g(x)}{t}$ est croissant. On l'établit d'abord, puis on encadre $g^{\prime}(x)$, qui
est la limite de ce taux en $0$.
**Rédaction.** Montrons d'abord que pour $0 < s \leqslant t$,

$\frac{g(x + s) - g(x)}{s} \leqslant \frac{g(x + t) - g(x)}{t}.$

Posons $\alpha = s/t \in]0,1]$. Alors $x + s = (1 - \alpha)x + \alpha(x + t)$, et la convexité donne $g(x + s) \leqslant$
d $(1$ iv$-$ ise $\alpha)$ p $g$ a $($ r $xs) +>\alpha0$. $g($ L $x$ e $+$ m $t$ ê$)$ m, ce'ecsatl-càu-dl iarvee $g$ c $(xx-+ss)$ e$-$ t $xg(-x)t\leqslant$ do $\alpha$ n $\bigl($ n $g$ e $($, $x$ p $+$ ou $t$ r$) -0 <g(sx)\leqslant\bigr) =t$, $s_{t}\bigl(g(x + t) - g(x)\bigr)$ ; on

$\frac{g(x) - g(x - t)}{t} \leqslant \frac{g(x) - g(x - s)}{s}.$

lSimoititemeanin $0$ t $e_{+}$ naesntts $h$ a $>$ bor $0$ n.eCinofmérmieeur $ge^{\prime}($ s $x$ u$)$ r $=]0,l+im\infty_{s\rightarrow}[ ;_{0}+$ en $\frac{g(x+s)-g(x)}{s}$ particulieret que ce taux est croissant en $s$, sa

$g^{\prime}(x) \leqslant \frac{g(x + h) - g(x)}{h}.$

De même $g^{\prime}\left(x\right) = lim_{s\rightarrow0}+_{\prime}\frac{g(x)-g(x-s)}{s}$ est la borne supérieure du taux $s \mapsto \frac{g(x)-g(x-s)}{s}$ (décroissant
en $s$), d'où $\frac{g x -g(x-h)}{h} \leqslant g (x)$. En regroupant,

$\frac{g(x) - g(x - h)}{h} \leqslant g^{\prime}(x) \leqslant \frac{g(x + h) - g(x)}{h}$

$\square$

pente $\frac{g(x+h)-g(x)}{h}$

pente $g^{\prime}(x)$

pente $\frac{g(x)-g(x-h)}{h}$
$t$
$x - h x x + h$

Figure 1: Question 1 : inégalité des trois pentes. La corde de gauche est moins inclinée que la
tangente, elle-même moins inclinée que la corde de droite — la convexité se lit exactement comme
la croissance de la pente.

**Question 2**

**Stratégie.** La convexité est une famille d'inégalités larges ; les inégalités larges passent à la limite
simple.
**Rédaction.** Soient $\alpha \in [0,1]$ et $x,y \in \mathbb{R}$. Pour tout $n$, la convexité de $f_{n}$ donne

$f_{n}\bigl(\alpha x + (1 - \alpha)y\bigr) \leqslant \alpha f_{n}(x) + (1 - \alpha)f_{n}(y).$

vuLenersesti $f$ nro $($ é $\alpha$ igs $x$ asl $+$ iutié $($ t $1$ elas$-$ rng $\alpha$ ue$)$ m $y$ d$)$ éo,rn $f$ inq $($ eu $x$ e$)f$ s $($ e $\bigl(\alpha$ t $fxf^{n}\left(+y\alpha)(x1$ p $+$ a$-$ r $(\alpha$ h $1$ y$)-y$ p$)$ o $\alpha\leqslant$ t$)$ h $y$ è $\alpha)$ s $\bigr)fe^{n}($ d, $x$ e$)\bigl(f$ c $+o^{n}$ n $((x$ v $1)$ e$-\bigr)r^{n}$ g $\alpha$ een$)$ t $f$ ce $\bigl((yf$ s$)^{n}$ im. $(y$ Cp$)$ le $\bigr)$ e $c^{n}$.iLcvoeanlpavanesrtsgpaegoneutràretlsoapulesicm $\alpha$ tii$,$ vt $x$ eem$,$ d $y$ ae,nn $f$ st

est convexe. $\square$

**Question 3**

**Stratégie.** Régulariser la valeur absolue : c'est le contre-exemple canonique, et il préfigure
exactement ce qui se passera à la question 17.
$\sqrt{x^{2} +}$
**Rédaction.** Posons, pour $n \in \mathbb{N}$, $f_{n}(x) = \frac{1}{n+1}$. Chaque $f_{n}$ est $d_{\prime}e_{\prime}$ classe $\mathcal{C}^{\infty} \bigl($ su $r_{2} \mathbb{R}$
(l'expression sous la racine est minorée par $\frac{1}{n+1} > 0$), et elle est convexe : $f_{n}(x) = \frac{1}{(n+1)} x +$
$n^{\frac{1}{n+1}}$'est $\bigr)^{-}p^{3}a^{/}s^{2}$ d $>$ ér $0$ iv.aPbaler eanill $0$ eu(rtsau $fx^{n}($ d $x$'$)$ ac $\rightarrow$ cro $\sqrt{x^{2}}$ issem $=$ en $\vert x$ t $\vert$ vpaolaunrtt $1$ ouàtd $xr_{n}$. $o_{x}$ iLtea el $i_{-}$ t $m_{n}-i_{x}$ t $1$ eàsigmapulcehees)t. donc $f = \vert \cdot \vert$, qu $\square$ i

**Commentaire.** On peut aussi prendre $f_{n}(x) = \frac{1}{n} ln(e + e )$ ; l'écueil est de proposer une
suite dont la limite n'est pas convexe, ce qui contredirait la question 2.

**Question 4**

**Stratégie.** Encadrer $f_{n}^{\prime}(x)$ par la question 1, passer à la limite en $n$ à $h$ fixé, puis faire tendre $h$
vers $0$ en utilisant la dérivabilité de $f$ en $x$. C'est l'outil réutilisé aux questions 16, 18 et 30.
**Rédaction.** Soit $h > 0$. La question 1 appliquée à $f_{n}$ (convexe et dérivable) donne

$\frac{f_{n}(x) - f_{n}(x - h)}{h} \leqslant f_{n}^{\prime}(x) \leqslant \frac{f_{n}(x + h) - f_{n}(x)}{h}.$

On conclut en $\epsilon$, sans recourir à $liminf$/ $limsup$ : la notion de valeur d'adhérence, dont ces deux objets
relèvent, est déclarée **hors programme** en PCSI, de même que le théorème de Bolzano–Weierstrass.
Soit $\epsilon > 0$. Comme $f$ est dérivable en $x$, on peut **d'abord** fixer $h > 0$ tel que

$\frac{f(x) - f(x - h)}{h} \geqslant f^{\prime}(x) - \epsilon$ et $\frac{f(x + h) - f(x)}{h} \leqslant f^{\prime}(x) + \epsilon.$

Cune r $h$ anégta $n$ nt dteélsoqrume,aipso **fi** u **g** r **é** $n$, l $\geqslant$ a c $n$ on,vergence simple $f_{n} \rightarrow f$ en les trois points $x - h$, $x$, $x + h$ fournit
$0 0$

$\frac{f_{n}(x) - f_{n}(x - h)}{h} \geqslant \frac{f(x) - f(x - h)}{h} - \epsilon$ et $\frac{f_{n}(x + h) - f_{n}(x)}{h} \leqslant \frac{f(x + h) - f(x)}{h} + \epsilon.$

En combinant avec l'encadrement de la question 1, il vient pour tout $n \geqslant n_{0}$

$f^{\prime}(x) - 2\epsilon \leqslant f_{n}^{\prime}(x) \leqslant f^{\prime}(x) + 2\epsilon,$

c'est-à-dire $\vert f_{n}^{\prime}(x) - f^{\prime}(x)\vert \leqslant 2\epsilon$. Donc $f_{n}^{\prime}(x) \rightarrow f^{\prime}(x)$. $\square$

**Commentaire.** Le piège est d'échanger d'emblée $lim_{n}$ et $lim_{h}$ : il faut impérativement figer $h$
**a** sa **v** i **a** t **n** p **t** adseenfaciorreetqenuder $\bigl($ e $fn_{\prime}($ v $x$ e$)$ r $\bigr)$ s lc'ionnfivneir.geC,'eesttl'aounssnieppoeuurtqudooinlcapraésdaécctriioren $l$ e $i$ n $m\epsilon fe_{\prime}$ s $($ t $x$ i$)$ ci;llae bqounannetifi:coantenuer
$n n n n$
« pour tout $n \geqslant n_{0}$ » dispense de nommer une limite qui n'existe pas encore.

**Question 5**

**Stratégie.** Se ramener à la dimension $1$ le long d'une droite : la restriction d'une fonction convexe
à une droite est convexe, et en dimension $1$ convexité $\Rightarrow$ dérivée seconde positive.

**Rédaction.** La matrice hessienne de $g$ en $x$ est symétrique par le théorème de Schwarz, $g$
étant de classe $\mathcal{C}^{2}$. Soit $u \in \mathbb{R}^{d}$ et $\psi : t \mapsto g(x + tu)$, de classe $\mathcal{C}^{2}$ sur $\mathbb{R}$. Pour $\alpha \in [0,1]$ et
$s\psi$ p$,$ o $(t\alpha$ in $s\in$ ts $+s\mathbb{R}(<$, $1 x-t$, $+\alpha)(t\alpha) s\leqslant+\alpha\psi(1(s-) +\alpha)(t1)u-=\alpha)\psi\alpha\left(tx) +$: $\psi su$ e$)$ st $+$ co $(1$ nv$-$ ex $\alpha$ e.$)($ P $x$ a $+$ r l $t$ a $u$ q$)$,uedsotniocnl1a acpopnlviqexuiéteé àde $\psi g$ enddoneunxe

$\psi^{\prime}(s) \leqslant \frac{\psi(t) - \psi(s)}{t - s} \leqslant \psi^{\prime}(t),$

donc $\psi^{\prime}$ est croissante et $\psi^{\prime\prime} \geqslant 0$. Or la règle de dérivation composée donne

$\psi^{\prime}(t) = \sum_{i=1}^{d}u_{i} \frac{\partial g}{\partial x_{i}}(x + tu), \psi^{\prime\prime}(t) = \sum_{i,j=1}^{d}u_{i}u_{j} \frac{\partial^{2}g}{\partial x_{i}\partial x_{j}}(x + tu) =^{t}u\nabla^{2}g(x + tu)u.$

En $t = 0$ : $tu\nabla^{2}g(x)u = \psi^{\prime\prime}(0) \geqslant 0$. Ceci valant pour tout $u \in \mathbb{R}^{d}$, la hessienne $\nabla^{2}g(x)$ est
symétrique positive. $\square$

**Question 6**

**Stratégie.** La réciproque par le même segment : on paramètre le segment $[x,y]$ et on applique le
critère de convexité en dimensi $o_{d}$ n $1$. $\bigl( \bigr) 2$
**Rédaction.** Soient $x,y \in \mathbb{R}$ et $\psi(t) = g x+t(y -x)$ pour $t \in [0,1]$, de classe $\mathcal{C}$ . Le calcul de
la question 5 donne
$\psi^{\prime\prime}(t) =^{t}(y - x)\nabla^{2}g\bigl(x + t(y - x)\bigr)(y - x) \geqslant 0$

puisque la hessienne est positive en tout point. Donc $\psi^{\prime}$ est croissante sur $[0,1]$, et $\psi$ y est convexe
(en dimension $1$, $\psi^{\prime}$ croissante $\Rightarrow \psi$ convexe : pour $\alpha \in [0,1]$ et $t_{0} = \alpha \cdot 1 + (1 - \alpha) \cdot 0 = \alpha$,
l'inégalité des accroissements finis donne $\psi(\alpha) - \psi(0) = \alpha\psi^{\prime}(c_{1})$ et $\psi(1) - \psi(\alpha) = (1 - \alpha)\psi^{\prime}(c_{2})$
avec $c_{1} < \alpha < c_{2}$, d'où $\frac{\psi(\alpha)-\psi(0)}{\alpha} \leqslant \frac{\psi(1)-\psi(\alpha)}{1-\alpha}$, ce qui se réécrit $\psi(\alpha) \leqslant \alpha\psi(1) + (1 - \alpha)\psi(0)$). En
traduisant :

$g\bigl(\alpha y + (1 - \alpha)x\bigr) = \psi(\alpha) \leqslant \alpha\psi(1) + (1 - \alpha)\psi(0) = \alpha g(y) + (1 - \alpha)g(x).$

Donc $g$ est convexe. $\square$

**Question 7**

**Stratégie.** $X$ ne prend qu'un nombre fini de valeurs : l'espérance est une somme finie, donc
$\lambda \mapsto \mathbb{E}[e^{\lambda\cdot X}]$ est une combinaison finie d'exponentielles, de classe $\mathcal{C}^{\infty}$ et strictement positive. On
dérive sous une somme finie, ce qui ne demande aucun théorème.
**Rédaction.** Notons $V \subset \mathbb{R}^{d}$ l'ensemble fini des valeurs prises par $X$ et $p_{v} = \mathbb{P}[X = v]$. Alors

$Z(\lambda) := \mathbb{E}[e^{\lambda\cdot X}] = \sum_{v\in V} p_{v} e^{\lambda\cdot v}.$

C'est une somme finie de fonctions de classe $\mathcal{C}^{\infty}$ de $\lambda$, donc $Z$ est $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{d}$ ; de plus $Z(\lambda) > 0$
(somme de termes positifs dont la somme des poids vaut $1$). Comme $ln$ est $\mathcal{C}^{\infty}$ sur $]0,+\infty[$, $\varphi = ln\circ Z$
est de classe $\mathcal{C}^{\infty}$, en particulier $\mathcal{C}^{2}$.
En dérivant terme à terme la somme finie, $\frac{\partial Z}{\partial\lambda_{i}}(\lambda) = \sum_{v} p_{v}v_{i}e^{\lambda\cdot v} = \mathbb{E}[X_{i}e^{\lambda\cdot X}]$, d'où

$\frac{\partial\varphi}{\partial\lambda_{i}}(\lambda) = \frac{1}{Z(\lambda)} \frac{\partial Z}{\partial\lambda_{i}}(\lambda) = \frac{\mathbb{E}[X_{i}e ]}{\mathbb{E}[e^{\lambda\cdot X}]}$
$\lambda\cdot X$

En dérivant encore, avec $\frac{\partial^{2}Z}{\partial\lambda_{i}\partial\lambda_{j}} = \mathbb{E}[X_{i}X_{j}e^{\lambda\cdot X}]$ et la formule $\partial_{j}\bigl(\frac{\partial_{i}Z}{Z}\bigr) = \frac{\partial_{ij}Z}{Z}^{2} - \frac{\partial_{i}Z \partial_{j}Z}{Z^{2}}$ :

$\frac{\partial^{2}\varphi}{\partial\lambda_{i}\partial\lambda_{j}}(\lambda) = \frac{\mathbb{E}[X_{i}X_{j}e ]}{\mathbb{E}[e^{\lambda\cdot X}]} - \frac{\mathbb{E}[X_{i}e ]}{\mathbb{E}[e^{\lambda\cdot X}]} \cdot \frac{\mathbb{E}[X_{j}e ]}{\mathbb{E}[e^{\lambda\cdot X}]}$
$\lambda\cdot X \lambda\cdot X \lambda\cdot X$

$\square$

**Commentaire.** Il faut dire explicitement que $X$ est à valeurs dans un ensemble fini : c'est ce
qui dispense de tout théorème de dérivation sous le signe espérance, et c'est le seul point de rigueur
de la question.

**Question 8**

**Stratégie.** Reconnaître dans la hessienne de la question 7 une matrice de covariance sous la loi
inclinée (tiltée) par $e^{\lambda\cdot X}$ ; une covariance est positive, et la question 6 conclut.
**Rédaction.** Fixons $\lambda \in \mathbb{R}^{d}$ et définissons, pour toute fonction $f$ sur $V$ ,

$\mathbb{E}$
$\mathbb{E}[f(X)] := \frac{\bigl[f(X)e^{\lambda\cdot X}\bigr]}{\mathbb{E}\bigl[e\lambda\cdot X\bigr]}.$
$\widetilde$

C'est bien une espérance : elle correspond à la loi de probabilité $p_{v} = p_{v}e^{\lambda\cdot v}/Z(\lambda)$ sur $V$ , dont les
poids sont positifs et de somme $1$. La question 7 se réécrit $\frac{\partial^{2}\varphi}{\partial\lambda_{i}\partial\lambda_{j}}(\lambda\widetilde{)}= \mathbb{E}[X_{i}X_{j}]-\mathbb{E}[X_{i}]\mathbb{E}[X_{j}]$. Donc,
$d \widetilde \widetilde \widetilde$
pour $u \in \mathbb{R}$ , par bilinéarité,

$tu\nabla^{2}\varphi(\lambda)u = \sum_{i,j}u_{i}u_{j}\Bigl(\mathbb{E}\widetilde[X_{i}X_{j}] - \mathbb{E}\widetilde[X_{i}]\mathbb{E}\widetilde[X_{j}]\Bigr) = \mathbb{E}\widetilde\bigl[(u \cdot X)^{2}\bigr] - \Bigl(\mathbb{E}\widetilde[u \cdot X]\Bigr)^{2} = V\widetilde ar(u \cdot X) \geqslant 0,$

une variance étant toujours positive. La hessienne de $\varphi$ est donc symétrique positive en tout point
; $\varphi$ étant de classe $\mathcal{C}^{2}$ (question 7), la question 6 donne la convexité de $\varphi$. $\square$

**Commentaire.** C'est le résultat pivot : toutes les énergies libres du sujet ( $F_{N}$, $G_{N}$) sont des $\varphi$
déguisées, donc convexes sans nouveau calcul. Écrire la forme quadratique comme une variance est
plus sûr que de tenter Cauchy–Schwarz coordonnée par coordonnée.
## Deuxième partie — Ising unidimensionnel et matrice de transfert

**Question 9**

**Stratégie.** À $\beta = 0$ les spins sont découplés : l'espérance d'un produit de variables indépendantes
est le produit des espérances.
**Rédaction.** Pour $\beta = 0$, $H_{N}(0,h,a) = h\sum_{i=1}^{N} a_{i}$, donc

$Z_{N}(0,h) = \mathbb{E}\Bigl[exp\Bigl(h\sum_{i=1}^{N}\sigma_{i}\Bigr)\Bigr] = \mathbb{E}\Bigl[\prod_{i=1}^{h\sigma}^{N}e i\Bigr] = \prod_{i=1}^{N}\mathbb{E}\bigl[e^{h\sigma_{i}}\bigr],$

l'échange étant licite car les $\sigma_{i}$ sont mutuellement indépendantes (et toutes les variables sont
bornées). Or $\mathbb{E}[e^{h\sigma_{i}}] = \frac{1}{2}e^{h} + \frac{1}{2}e^{-h} = ch(h)$. Donc $Z_{N}(0,h) = ch(h)^{N}$, ce qui donne immédiatement

$Z_{N+1}(0,h) = ch(h)Z_{N}(0,h)$ et $F_{N}(0,h) = \frac{1}{N} ln\bigl(ch(h)^{N}\bigr) = lnch(h)$

$\square$

**Question 10**

**Stratégie.** Faire apparaître $Z_{N}$ comme un $\mathbb{E}[e^{\lambda\cdot Y} ]$ avec $\lambda = (\beta,h) \in \mathbb{R}^{2}$ : la question 8 s'applique
alors telle quelle.
**Rédaction.** Posons

$Y^{(N)} = \Bigl(\sum_{i=1}^{N-1}\sigma_{i}\sigma_{i+1} + \sigma_{N}\sigma_{1} , \sum_{i=1}^{N}\sigma_{i}\Bigr) \in \mathbb{R}^{2}.$

C'est une variable aléatoire à valeurs dans un ensemble fini de $\mathbb{R}^{2}$ (les $\sigma_{i}$ ne prennent que les valeurs
$\pm1$, donc $Y^{(N)}$ prend au plus $2^{N}$ valeurs). Avec $\lambda = (\beta,h)$, on a exactement $H_{N}(\beta,h,X^{(N)}) =$
$\lambda \cdot Y^{(N)}$, donc $(_{N)}$
$lnZ_{N}(\beta,h) = ln\mathbb{E}\bigl[e^{\lambda\cdot Y} \bigr] = \varphi_{Y}(N)(\lambda),$

qui est convexe sur $\mathbb{R}^{2}$ par la question 8. Enfin $F_{N} = \frac{1}{N}\varphi_{Y}(N)$ est convexe, la multiplication par la
constante $\frac{1}{N} > 0$ préservant la convexité. $\square$

**Commentaire.** Recalculer une hessienne ici serait une perte de temps : tout l'intérêt de la
première partie est qu'elle a été faite une fois pour toutes. Il faut en revanche justifier la finitude de
l'ensemble des valeurs.

**Question 11**

**Stratégie.** Calculer trace et déterminant, écrire le polynôme caractéristique, et simplifier le
discriminant : c'est cette simplification qui prouve qu'il est strictement positif.
**Rédaction.** La matrice $A = \bigl(ee_{-\beta-h}^{\beta-h} ee_{\beta+h}^{-\beta+h}\bigr)$ vérifie

$trA = e^{\beta-h} + e^{\beta+h} = 2e^{\beta} ch(h), detA = e^{\beta-h}e^{\beta+h} - e^{-\beta+h}e^{-\beta-h} = e^{2\beta} - e^{-2\beta} = 2sh(2\beta).$

Son polynôme caractéristique est donc $\chi(t) = t^{2} - 2e^{\beta} ch(h)t + 2sh(2\beta)$, de discriminant

$\Delta = 4e^{2\beta} ch^{2}(h) - 8sh(2\beta) = 4\Bigl(e^{2\beta} ch^{2}(h) - \bigl(e^{2\beta} - e^{-2\beta}\bigr)\Bigr)$

$= 4\Bigl(e^{2\beta}\bigl(ch^{2}(h) - 1\bigr) + e^{-2\beta}\Bigr) = 4\Bigl(e^{2\beta} sh^{2}(h) + e^{-2\beta}\Bigr),$

en utilisant $ch^{2} -sh^{2} = 1$. Comme $e^{-2\beta} > 0$, on a $\Delta > 0$ : $A$ admet deux valeurs propres réelles
distinctes. La plus grande est

$\sqrt{e^{2\beta} sh^{2}(h) + e^{-2\beta}}$
$\lambda(\beta,h) = e^{\beta} ch(h) + e^{2\beta} ch^{2}(h) - 2sh(2\beta) = e^{\beta} ch(h) + \surd$

la seconde écriture, obtenue ci-dessus, étant celle qu'on utilisera aux questions 15 et 17. $\square$

**Commentaire.** Affirmer $\Delta > 0$ sans la simplification $e^{2\beta} sh^{2} h + e^{-2\beta}$ est une faute : sous la
forme brute, le signe de $e^{2\beta} ch^{2} h - 2sh(2\beta)$ n'a rien d'évident. Noter aussi $detA = 2sh(2\beta) \geqslant 0$
pour $\beta \geqslant 0$ : les deux valeurs propres sont alors positives, ce qui servira en 14.

**Question 12**

**Stratégie.** Développer le produit et regrouper les exposants ; il suffit de compter correctement les
termes en $h$.
**Rédaction.** Par définition $B_{s,t} = exp(\beta st + hs)$, donc

$\Bigl(\prod_{i=1}^{N-1}B_{a_{i},a_{i+1}}\Bigr)B_{a_{N},a1} = exp\Bigl(\sum_{i=1}^{N-1}\bigl(\beta a_{i}a_{i+1} + ha_{i}\bigr) + \beta a_{N}a_{1} + ha_{N}\Bigr).$

Le premier indice de chaque facteur fournit un terme $ha_{i}$ : les $N - 1$ premiers facteurs donnent
$h(a_{1} + \cdot\cdot\cdot + a_{N-1})$ et le dernier facteur $B_{a_{N},a1}$ donne $ha_{N}$. Au total l'exposant vaut

$\beta\Bigl(\sum_{i=1}^{N-1}a_{i}a_{i+1}\Bigr) + \beta a_{N}a_{1} + h\sum_{i=1}^{N}a_{i} = H_{N}(\beta,h,a),$

d'où $exp\bigl(H_{N}(\beta,h,a)\bigr) = \Bigl(\prod_{i=1}^{N-1} B_{a_{i},a_{i+1}}\Bigr)B_{a_{N},a1}$. $\square$

$\sigma_{1}$

$\sigma_{N} \sigma_{2}$

**couplage**
$\sigma_{7} \beta \sigma i\sigma i+1 \sigma_{3}$
**champ** $h\sigma_{i}$

$\sigma_{5}$

Figure 2: Questions 12–13 : la chaîne d'Ising est refermée sur elle-même — le terme $\beta a_{N}a_{1}$ ajoute
l'arête entre le dernier et le premier spin. C'est cette condition périodique qui transforme le produit
des $B_{a_{i},a_{i+1}}$ en une trace et non en un simple produit matriciel.

**Question 13**

**Stratégie.** Sommer sur toutes les configurations : la somme cyclique d'un produit de coefficients
est, par définition du produit matriciel, la trace de la puissance $N$-ième.
**Rédaction.** Les $\sigma_{i}$ étant indépendantes et uniformes sur $\{-1,1\}$, chaque configuration $a \in$
$\{-1,1\}^{N}$ a probabilité $2^{-N}$, donc

$Z_{N}(\beta,h) = \mathbb{E}\bigl[e^{H_{N}(\beta,h,X^{(N)})}\bigr] = 2^{-N} \sum_{a\in\{-1,1\}^{N}} e^{H_{N}(\beta,h,a)} (^{Q}=^{12)} 2^{-N} \sum_{a\in\{-1,1\}^{N}} \Bigl(\prod_{i=1}^{N-1}B_{a_{i},a_{i+1}}\Bigr)B_{a_{N},a1}.$

Indexons lignes et colonnes par $(-1,+1)$ dans cet ordre, et notons $B$ la matrice de coefficients
$(B_{s,t})_{s,t\in\{-1,1\}}$ :
$B = \bigl(BB_{+1,-1}^{-1,-1} BB_{+1,+1}^{-1,+1}\bigr) = \bigl(ee_{-\beta+h}^{\beta-h} ee_{\beta+h}^{-\beta-h}\bigr) =^{t}A.$

Or, par définition du produit matriciel itéré, pour tout $s \in \{-1,1\}$,
$(B^{N})_{s,s} = \sum_{a2,...,a_{N}} B_{s,a2}B_{a2,a3} \cdot\cdot\cdot B_{a_{N},s},$

si $\bigl($ b $i_{t}$ en $q_{N}$ u $\bigr)$'en so $\bigl(m_{t}$ m $a_{N}$ nt $\bigr)$ sur $s =_{N}a_{1}$ : $tr(B^{N}) = \sum_{a\in\{-1,1\}}N \bigl(\prod_{i=1}^{N-1} B_{a_{i},a_{i+1}}\bigr)B_{a_{N},a1}$. Enfin $tr(B^{N}) =$

$tr ( A) = tr (A ) = tr(A )$. D'où

$Z_{N}(\beta,h) = 2^{-N} tr\bigl(A^{N}\bigr)$

$\square$

**Commentaire.** La matrice $A$ de l'énoncé est la transposée de la matrice de transfert dans la
base ordonnée $(-1,+1)$ ; comme $tr(^{t}M) = tr(M)$, cela ne change rien — mais il faut le dire plutôt
que de forcer une identification fausse.

**Question 14**

**Stratégie.** La trace est la somme des valeurs propres ; celle qui est strictement dominante impose
sa croissance exponentielle, l'autre s'efface.
**Rédaction.** Notons $\lambda = \lambda(\beta,h)$ et $\mu$ les deux valeurs propres de $A$, réelles et distinctes (Q11),
avec $\lambda > \mu$. $A$ étant diagonalisable (deux valeurs propres distinctes en dimension $2$), $tr(A^{N}) =$
$\lambda^{N} + \mu^{N}$. Pour $\beta \geqslant 0$, $\lambda\mu = detA = 2sh(2\beta) \geqslant 0$ et $\lambda > 0$ (somme de $e^{\beta} chh > 0$ et d'une racine
positive), donc $\mu \geqslant 0$, et ainsi $0 \leqslant \mu < \lambda$, c'est-à-dire $\vert\mu/\lambda\vert < 1$. Alors

$F_{N}(\beta,h) = \frac{1}{N} ln\Bigl(2^{-N}\lambda^{N}\Bigl(1 + \bigl(\frac{\mu}{\lambda}\bigr)^{N}\Bigr)\Bigr) = -ln2 + ln\lambda + \frac{1}{N} ln\Bigl(1 + \bigl(\frac{\mu}{\lambda}\bigr)^{N}\Bigr).$

Comme $(\mu/\lambda)^{N} \rightarrow 0$, le dernier terme tend vers $\frac{1}{N} ln(1) = 0$ (et même $O(1/N)$). D'où

$N_{\rightarrow}lim_{+\infty}F_{N}(\beta,h) = ln\bigl(\lambda(\beta,h)\bigr) - ln2$

$\square$
$\sqrt{sh^{2} h + 1}$
**Commentaire.** Vérification de cohérence utile : pour $\beta = 0$, $\lambda(0,h) = chh + =$
$2chh$, et la limite vaut $lnchh$, ce qui redonne bien la question 9.

**Question 15**

**Stratégie.** Écrire $\lambda$ sous la forme simplifiée de la question 11 et vérifier que la quantité sous la
racine ne s'annule jamais.
**Rédaction.** D'après la question 11,

$\beta \sqrt{R(\beta,h)} 2_{\beta} 2 -_{2\beta}$
$\lambda(\beta,h) = e ch(h) + , R(\beta,h) = e sh (h) + e .$

La fonction $R$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$ (produits, sommes et composées de fonc $\surd$ ti s $\mathcal{C}^{\infty}$), et $R(\beta,h) \geqslant$
$-_{2\beta} \infty \frac{on}{R} \infty 2$
$e > 0$ partout. La racine carrée étant $\mathcal{C}$ sur $]0,+\infty[$, la composée est $\mathcal{C}$ sur $\mathbb{R}$ , et
$(\beta,h) \mapsto e^{\beta} ch(h)$ l'est aussi. Donc $\lambda$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$, a fortiori sur $[0,+\infty[\times\mathbb{R}$. $\square$

**Question 16**

e **S** t **tr** d **a** é **t** ri **é** v **g** a **i** b **e** l**.** esR $\bigl($ e $F$ con $($ n $\beta$ a$,$ î $\cdot$ t$)$ r $\bigr)$ e $m$, $d_{N}$ on $=$ t l $\partial a_{h}F$ li $m_{N}$,itpeusiismapplepleiqstuedrérlaivaqbuleestpioanr l4a àqulaesstuiointe1d5e. fonctions convexes
$N N$
**Rédaction.** À $\beta$ fixé, $Z_{N}(\beta,h) = \mathbb{E}\bigl[e^{H_{N}(\beta,h,X^{(N)})}\bigr]$ est une somme finie et $\partial_{h}H_{N}(\beta,h,a) =$
$\sum_{i=1}^{N} a_{i}$, donc, en dérivant sous la somme finie,

$\frac{\partial Z_{N}}{\partial h}(\beta,h) = \mathbb{E}\Bigl[\Bigl(\sum_{i=1}^{N}\sigma_{i}\Bigr)e^{H_{N}(\beta,h,X^{(N)})}\Bigr],$ d'où $\frac{\partial F_{N}}{\partial h}(\beta,h) = \frac{1}{N} \frac{\partial_{h}Z_{N}}{Z_{N}} = m_{N}(\beta,h).$

P $f$ en $($ ot $h$ sro$)$ anî $=$ nse $fl$ l $n^{N}$ a $\lambda$ c $(=$ o $\beta$ n$,$ v $Fh$ e$)^{N}$ x$-$ i $($ t $\beta$ é $l,n\cdot$ d$)2$ e $:$ c(hq $\mathbb{R}$ auqe $\rightarrow$ suteior $\mathbb{R}$ nes.1tr4iC)c.thiaoLqnauàequu $f$ e $n^{N}$ setiedosrntoi1ct5eo)navesetsxuderéer(iqqvuuaebeslte $f$ i,oneestt1 $f$ 0 $d_{N}$ é:r $\rightarrow$ ivlaa $f$ blcesoinmevnpelxteiomtuéetns $h$ tu.rav $\mathbb{R}$ Lea $c^{2}$

question 4 donne alors $f_{N}^{\prime}(h) \rightarrow f^{\prime}(h)$, c'est-à-dire

$N_{\rightarrow}lim_{+\infty}m_{N}(\beta,h) = \frac{\partial}{\partial h} ln\bigl(\lambda(\beta,h)\bigr)$

$\square$

**Commentaire.** C'est le cœur du sujet : l'aimantation est la dérivée de l'énergie libre, et
l'échange $lim_{N}$/ $\partial_{h}$ n'est **pas** gratuit — il est offert par la convexité, via la question 4. Un candidat
qui dérive « sous la limite » sans invoquer la question 4 perd l'essentiel.

**Question 17**

**Stratégie.** Factoriser $e^{\beta}$ dans $\lambda$ : le $-\beta$ de $g_{\beta}$ est exactement là pour cela, et il ne reste qu'un $e^{-4\beta}$
qui s'évanouit.
**Rédaction.** D'après la question 11,

$g_{\beta}(h) = ln\lambda(\beta,h) - \beta = ln\Bigl(e^{-\beta}\lambda(\beta,h)\Bigr) = ln\Bigl(ch(h) + \sqrt{sh^{2}(h) + e^{-4\beta}}\Bigr),$

$-_{\beta}\sqrt{sh^{2} h + e^{-4\beta}}_{2}$
cpeenustiisfeqoruns)ec,t $e$ i $eo^{-}n^{4}s^{\beta}$ s $\rightarrow$ o $en^{2\beta}$ t $0s$,c $h$ oent $h$ tpina $+$ ure $e$ c $s^{-}$ o$,^{2}$ n $l^{\beta}$ t'ainr $=$ guuit $\surd$ mé ednet $\surd$ du $\cdot$ p $ln$ uisétda.ent $l$ F $n$ mix(ilonenossraé $h$ rpgua $\in$ rm $c\mathbb{R}$ e $h$ n.t $h$ sQ $\geqslant$ reus $1$ at)nad:nt $\beta$ da $\rightarrow$ ns $+$ de $\infty$ s v(oliesinloanggesdoeùs

$g_{\beta}(h) -_{\beta}-_{\rightarrow}--_{+}-_{\infty}\rightarrow ln\Bigl(ch(h) + \sqrt{sh^{2}(h)}\Bigr) = ln\bigl(ch(h) + \vert sh(h)\vert\bigr).$

$l$ O $n$ r $\bigl(ec_{\vert}h_{h}(_{\vert}\bigr)h)=+\vert h\vert\vert s$: $h(h)\vert = ch(\vert h\vert) + sh(\vert h\vert) = e^{\vert h\vert}$ (le $ch$ est pair, et $\vert shh\vert = sh\vert h\vert$). Donc $g_{\beta}(h) \rightarrow$

$(g_{\beta})_{\beta\in\mathbb{N}}$ converge simplement vers $h \mapsto \vert h\vert$

$\square$

**Question 18**

**S** 4 **t** d **r** o **a** n **t** n **ég** e **i** l **e** a**.** lCimhiatqeueen $gt_{\beta}$ ouestt $h$ co$/=$ nv $0$ ex. eEent d $0$ é,rilvaapbaler,itléa tlrimanitcehe $\vert$. $\cdot \vert$ Leastnodnér-iuvnaibfolermhiotrés vdieen $0$ t :enlasuqitueesdt'iuonn

argument de continuité.
**Rédaction.** Chaque $g_{\beta}$ est dérivable (question 15) et convexe : en effet $h \mapsto ln\lambda(\beta,h)$ est, par
la question 14, la limite simple des fonctions convexes $h \mapsto F_{N}(\beta,h) + ln2$, donc est convexe par la
question 2 ; retrancher la constante $\beta$ ne change rien.
quesLtiimonite4 ednon $h$ ne$/=$ d $0$ o.ncL $ga_{\prime} ($ li $h$ m$)$ i $\rightarrow$ te s $s$ i $g$ m $n($ p $h$ le$)$. $h \mapsto \vert h\vert$ est dérivable en tout $h /= 0$, de dérivée $sgn(h)$. La

$\beta$
Limite en $h = 0$. La fonction $\lambda(\beta,\cdot)$ est paire ( $ch$ est paire et $sh^{2}$ aussi), donc $g_{\beta}$ est paire et
dérivable en $0$ : $g_{\beta}^{\prime}(0) = 0$ pour tout $\beta$. La limite en $0$ vaut donc $0$.
Ainsi $(g_{\beta}^{\prime})_{\beta\in\mathbb{N}}$ converge simplement vers

$\left\{\right\}-1$ si $h < 0,$
$\ell : h \mapsto \right\} 0$ si $h = 0,$
$\left\{ 1$ si $h > 0.$

La convergence n'est pas uniforme : chaque $g_{\beta}^{\prime}$ est continue sur $\mathbb{R}$ (car $g_{\beta}$ est de classe $\mathcal{C}^{\infty}$ par la
question 15) ; si la convergence était uniforme, la limite $\ell$ serait continue comme limite uniforme de
fonctions continues. Or $\ell$ est discontinue en $0$ ( $lim_{0}+ \ell = 1 /= 0 = \ell(0)$). Contradiction. $\square$

$2 h \mapsto \vert hg\vert_{0}$ (limite)

$g_{1}$
$g_{3}$

$1$

$0$
$-2.5 -2 -1.5 -1 -0.5 0 0.5 1 1.5 2 2.5$
$h$

Fqcouigiinusra»eust3ee:fdQoerum$-$ ees $1$ teioànn $+0$ s $1$ 1:.7c–Ch1a'8eqsu:te $g$ p $g^{\beta}r_{\beta}($ é $h$ cyi$)$ sée $=$ mst $l$ e $n$ pnl $\bigl($ ta $c$ tc $h$ ee $h$ (q $g$ u $+_{\beta}^{\prime}$ i $(\sqrt{sh^{2} h + e^{-4\beta}}0$ in$)$ t $=$ erd $0$ itpalar cpoanrvi $\bigr)$ teécr)og,neanvlceoerrgsueqnsuiifemorlpamleleimmdeeintsetdyvéerarisvué $\vert$ ne $h$ es $\vert$..pLenet«e
## Troisième partie — champ moyen (Curie–Weiss) et transition de
## phase

**Question 19**

**Stratégie.** Le seul point délicat est $uln_{-}u \rightarrow 0$ quan $d_{+}u \rightarrow 0^{+}$ ; l'autre terme tend vers $1 \cdot ln1 = 0$.

**Rédaction.** Étudions la limite en $1$ (celle en $-1$ s'en déduit car $I$ est paire : $I(-x) = I(x)$).
Pp $x$ ao $\rightarrow$ rsocn$-$ rso $1$ i $p_{+}$ ss.a $=$ nLc $a^{\frac{1+x}{2}}$ efcoonemcttpi $q$ oanr $=$ é $I$ e$,^{\frac{1-x}{2}}$ s $q$ e $l$ p $n$.r $q$ oQl $\rightarrow$ ounagn $0$ ed. dA $x$ oin $\rightarrow$ ncsip $1Ia^{-}$ r $($, $x$ c$)p$ on $\rightarrow\rightarrow$ tin $01$ uqidtuéoanencnd $p$ p $xl$ o $n$ s $\rightarrow$ a $p$ n $\rightarrow$ t $1^{-}$, $1$ e $\cdot$ t $ln$ d $1$ e m $=$ ê $0$ m;e e $I$ t $(xq)\rightarrow\rightarrow00^{+}$ qduoanncd,

$I(-1) = I(1) = 0$

(et de même $I(\pm1) = ln2$ pour la normalisation relative, cf. la remarque liminaire). $\square$
$\widetilde$

**Question 20**

**Stratégie.** Compter les configurations : $S_{N} = x$ impose le nombre de spins $+1$.
**Rédaction.** Si $m$ désigne le nombre d'indices $i \leqslant N$ tels que $\sigma_{i} = 1$, alors $\sum_{i=1}^{N} \sigma_{i} = m - (N -$
$m) = 2m - N$ et $S_{N} = \frac{2m-N}{N}$. Quand $m$ parcourt $\{0,1,...,N\}$, $S_{N}$ parcourt exactement $M_{N}$.
Ainsi, pour $x \in/ M_{N}$, $\mathbb{P}[S_{N} = x] = 0$, et pour $x \in M_{N}$, en posant $m = \frac{N(1+x)}{2} \in \{0,...,N\}$, il y a
$\bigl(D_{m}^{N}$ o $\bigr)$ ncconfigurations réalisant $\{S_{N} = x\}$, chacune de probabilité $2^{-N}$ (indépendance et uniformité).

$\mathbb{P}[S_{N} = x] = \left\{\bigl(_{\frac{N(1+x)}{2}}N \bigr)2^{-N}$ si $x \in M_{N},$

$\left\{0$ sinon.

$\square$

**Question 21**

**Stratégie.** For $\surd$ m de Stirling sur les trois factorielles du coefficient binomial ; les facteurs
$\frac{ule}{2\pi n}$
polynomiaux et disparaissent après division par $N$.

**Rédaction.** (Avec la normalisation $I = I + ln2$, cf. la remarque liminaire : c'est elle qui rend
l'énoncé cohérent avec la formule admise $\widetilde{p}$ our $g$.)

Posons $m_{N} = \frac{N(1+u_{N})}{2}$, de sorte que $\mathbb{P}[S_{N} = u_{N}] = \bigl(_{m_{N}}^{N}\bigr)2^{-N}$. Notons $p_{N} = \frac{m_{N}}{N} = \frac{1+u_{N}}{2} \rightarrow p =$
$N\frac{1+x}{2}-\in m]0,1\rightarrow[$ e $+$ t $\infty q_{N}$, c $=$ e q $1$ u$-$ i a $pu_{N}$ to $\rightarrow$ ris $q$ e $=$ Sti $\frac{1-x}{2}$ rling $\in$ s$]$ u $0$ r$,1$ le $[$.s Etrnoispafartcitcourliieelrl,esp:our $N$ assez grand, $m_{N} \rightarrow +\infty$ et

$N$
$\bigl(mNN\bigr) = \frac{N!}{m_{N}!(N - m_{N})!} \sim \frac{(N/e)^{N}}{m_{N} \bigl( \bigr)^{N-m}N}\sqrt{2\pi m_{N}}(m_{N}/e) \sqrt{2\pi(N - m_{N})}\sqrt{2\pi N} (N - m_{N})/e .$

Les puissances de $e$ se compensent ( $e^{-N}$ au numérateur contre $e^{-m_{N}}e^{-(N-m_{N})}$ au dénominateur).
En prenant le logarithme et en divisant par $N$ :
$\frac{1}{N} ln\bigl(mN_{N}\bigr) = lnN - p_{N} lnm_{N} - q_{N} ln(N - m_{N}) + O\Bigl(\frac{lnN}{N}\Bigr) ,$

$t_{e}\{_{rmes}\}_{e}\{_{n} \sqrt{2\pi\cdot}\}$

où l'on a utilisé $\frac{m_{N}}{N} = p_{N}$ et $\frac{N-m_{N}}{N} = q_{N}$. Or $lnm_{N} = lnN + lnp_{N}$ et $ln(N - m_{N}) = lnN + lnq_{N}$,
donc, puisque $p_{N} + q_{N} = 1$,
$\frac{1}{N} ln\bigl(mN_{N}\bigr) = lnN - (p_{N} + q_{N})lnN - p_{N} lnp_{N} - q_{N} lnq_{N} + o(1) = -p_{N} lnp_{N} - q_{N} lnq_{N} + o(1).$

C$-$ o $p$ m $ln$ m $p$ e$-p_{N}q ln\rightarrow q p=\in-]0I,(x1[)$.etP $qa_{N}$ r c $\rightarrow$ ons $q$ éq $\in$ u$]$ e $0$ n$,$ t $1[$, la continuité de $u \mapsto ulnu$ sur $]0,1[$ donne $\frac{1}{N} ln\bigl(_{m_{N}}^{N}\bigr) \rightarrow$

$-\frac{1}{N} ln\mathbb{P}[S_{N} = u_{N}] = -\frac{1}{N} ln\bigl(mN_{N}\bigr) + ln2 -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow I(x) + ln2 = I\widetilde(x).$

$lim -\frac{1}{N} ln\mathbb{P}[S_{N} = u_{N}] = I(x) = I(x) + ln2$
$N\rightarrow+\infty \widetilde$
$\square$

**Commentaire.** La constante $ln2$ est le point sensible de la question (cf. la remarque liminaire)
: le contrôle immédiat est $x = 0$, où $\mathbb{P}[S_{N} = 0] \sim \surd2/(\pi N)$ ne décroît pas exponentiellement, donc
la limite doit être nulle — ce que donne $I(0) = 0$ et non $I(0) = -ln2$. Signaler l'écart et poursuivre
avec la normalisation cohérente est la co $\widetilde{n}$ duite attendue ; la suite du sujet n'en dépend pas, $I$ et $I$
$\widetilde$
ayant mêmes dérivées et mêmes points de maximum.

**Question 22**

**Stratégie.** Minorer une somme de termes positifs par l'un d'eux.
**Rédaction.** La variable $S_{N}$ est à valeurs dans l'ensemble fini $M_{N}$, donc par la formule de
transfert $2 2$
$Y_{N}(\beta,h) = \mathbb{E}\bigl[e^{\beta NS_{N}+hNS_{N}}\bigr] = \sum_{y\in M_{N}} \mathbb{P}[S_{N} = y]e^{\beta Ny} +^{hNy}.$

Tous les termes sont positifs ; en ne gardant que celui d'indice $y = x \in M_{N}$,
$\beta Nx^{2}+hNx$
$Y_{N}(\beta,h) \geqslant \mathbb{P}[S_{N} = x]e .$

En passant au logarithme (croissant) puis en divisant par $N > 0$ :

$G_{N}(\beta,h) \geqslant \beta x^{2} + hx + \frac{1}{N} ln\mathbb{P}[S_{N} = x]$

$\square$
**Commentaire.** Combinée à la question 21, cette minoration donne $G_{N}(\beta,h) \geqslant \beta x^{2} + hx -$
$I(x) - \epsilon$ pour tout $\epsilon > 0$ et tout $N$ assez grand, pour tout $x$, donc $\geqslant sup_{x} \psi_{\beta,h}(x)$ : c'est la moitié
$\widetilde{«}$ facile » du résultat admis, et elle explique d'où sort la formule pour $g$.

**Question 23**

**Stratégie.** Calculer $I^{\prime\prime}$, qui ne dépend pas de la normalisation, puis résoudre l'inéquation $\psi^{\prime\prime} \leqslant 0$.

**Rédaction.** Sur $] - 1,1[$, avec $p = \frac{1+x}{2}$ et $q = \frac{1-x}{2}$,

$I^{\prime}(x) = \frac{1}{2}(lnp + 1) - \frac{1}{2}(lnq + 1) = \frac{1}{2} ln \frac{1 + x}{1 - x}, I^{\prime\prime}(x) = \frac{1}{2}\Bigl(\frac{1}{1 + x} + \frac{1}{1 - x}\Bigr) = \frac{1}{1 - x^{2}}.$

(Ces expressions sont inchangées si l'on remplace $I$ par $I = I + ln2$.) Donc
$\widetilde$
$\psi_{\beta,h}^{\prime\prime}(x) = 2\beta - I^{\prime\prime}(x) = 2\beta - \frac{1}{1 - x^{2}}.$

$\bullet$ Si $\beta = 0$ : $\psi^{\prime\prime}(x) = -\frac{1}{1-x^{2}} < 0$ pour tout $x \in] - 1,1[$.

$\bullet$ Si $\beta > 0$ : $\psi^{\prime\prime}(x) \leqslant 0 \Leftarrow\Rightarrow \frac{1}{1-x^{2}} \geqslant 2\beta \Leftarrow\Rightarrow 1 - x^{2} \leqslant \frac{1}{2\beta} \Leftarrow\Rightarrow x^{2} \geqslant 1 - \frac{1}{2\beta}$.

– Si $\beta \in]0, \frac{1}{2}]$, alors $1 - \frac{1}{2\beta} \leqslant 0$ et l'inégalité $x^{2} \geqslant 1 - \frac{1}{2\beta}$ est vérifiée par tout $x \in] - 1,1[$.

$\sqrt{1 -}$
– Si $\beta > \frac{1}{2}$, alors $x_{c} := \frac{1}{2\beta} \in]0,1[$ et

$\psi_{\beta,h}^{\prime\prime}(x) \leqslant 0 \Leftarrow\Rightarrow \vert x\vert \geqslant x_{c}.$

En résumé :

$\beta \in \Bigl[0, \frac{1}{2}\Bigr] : \psi^{\prime\prime} \leqslant 0$ sur $] - 1,1[ (\psi$ concave$); \beta > \frac{1}{2} : \psi^{\prime\prime} \leqslant 0 \Leftarrow\Rightarrow \vert x\vert \geqslant \sqrt{1 -}\frac{1}{2\beta}$

$\square$

**Commentaire.** Le seuil $\beta = \frac{1}{2}$ apparaît ici pour la première fois, et c'est lui qui gouverne tout
le reste : pour $\beta > \frac{1}{2}$, $\psi$ devient convexe au voisinage de $0$, donc $0$ cesse d'être un maximum — c'est
la naissance de la transition de phase.

**Question 24**

**Stratégie.** Symétrie pour localiser le maximum dans $]0,1[$ ; concavité de $x \mapsto th(2\beta x + h)$ pour
l'unicité du point critique.
**Rédaction.** $\psi_{\beta,h}$ est continue sur le compact $[-1,1]$ (question 19), donc elle atteint son
maximum.
Le maximum est dans $]0,1[$. Comme $x \mapsto \beta x^{2}$ et $I$ sont paires,

$\psi_{\beta,h}(x) - \psi_{\beta,h}(-x) = 2hx > 0$ pour tout $x > 0$ (car $h > 0).$

Aucun point $x < 0$ ne peut donc être maximum (il est strictement battu par $-x > 0$). Le point $0$
non plus : $\psi_{\beta,h}^{\prime}(0) = h > 0$, donc $\psi$ est strictement croissante au voisinage de $0$. Enfin $x = 1$ est
eaxucvluoicsainra $\psi$ g $e^{\prime \beta,h}$ d $($ e $x1)$. $=$ Le $2\beta$ m $x$ a $+$ xi $m_{\prime}h$ u$-m^{\frac{1}{2}}$ e $ln$ s $t^{\frac{1+x}{1-x}}$ don $\rightarrow$ c a$-$ tt $\infty$ eintqueannudn $x$ p $\rightarrow$ oin $1t^{-}$ in, tdéorniecu $\psi$ r deest$]0$ st$,$ r $1$ i $[$ c,toemù e $\psi n^{\prime}$ tsd'aéncnrouilses.ante

Unicité. Sur $] - 1,1[$, $\psi_{\beta,h}(x) = 0 \Leftarrow\Rightarrow \frac{1}{2} ln \frac{1+x}{1-x} = 2\beta x + h \Leftarrow\Rightarrow argth(x) = 2\beta x + h \Leftarrow\Rightarrow x =$
$th(2\beta x + h)$. Posons $u(x) = th(2\beta x + h) - x$ sur $[0,1]$. Pour $x \geqslant 0$ et $h > 0$, l'argument $2\beta x + h$ est
$> 0$ ; or $th$ est concave sur $[0,+\infty[$ ( $th^{\prime\prime} = -2th(1 - th^{2}) \leqslant 0$ sur $[0,+\infty[$), donc $x \mapsto th(2\beta x + h)$
est concave sur $[0,1]$ (composée d'une fonction concave croissante avec une fonction affine), et $u$ est
concave sur $[0,1]$. On a $u(0) = th(h) > 0$ et $u(1) = th(2\beta + h) - 1 < 0$. L'ensemble $\{u \geqslant 0\}$ est
un intervalle (concavité) contenant $0$, donc de la forme $[0,c]$ avec $c \in]0,1[$ ; et pour $t \in [0,c[$, la
concavité donne $u(t) \geqslant \frac{c-t}{c}u(0) + c^{t}u(c) > 0$. Ainsi $u$ ne s'annule qu'en $c$ : il y a un unique point
critique dans $]0,1[$, qui est donc le maximum. On le note $x^{\ast}(\beta,h)$ :

pour $h > 0, \psi_{\beta,h}$ atteint son maximum en un unique $x^{\ast}(\beta,h) \in]0,1[$

Cas $h < 0$. La parité de $\beta x^{2}$ et de $I$ donne $\psi_{\beta,-h}(x) = \psi_{\beta,h}(-x)$. Donc $\psi_{\beta,h}$ atteint son
maximum en un unique point, situé cette fois dans $] - 1,0[$, à savoir $x^{\ast}(\beta,h) = -x^{\ast}(\beta,-h)$. $\square$

$1$

$0.5$

$y = x$
$th(2\beta x + h)$, $\beta = 0,3$
$0$
$th(2\beta x)$, $\beta = 1,5$, $h = 0$
$th(2\beta x)$, $\beta = 0,3$, $h = 0$

$0 0.2 0.4 0.6 0.8 1$
$x$

Figure 4: Questions 24, 25 et 31 : le point critique est l'intersection de $y = x$ avec $y = th(2\beta x + h)$.
Pour $h > 0$ la courbe part au-dessus de la diagonale ( $th(h) > 0$) et, étant concave, la recoupe une
seule fois. Pour $h = 0$ les deux courbes partent du même point $0$ : c'est la pente initiale $2\beta$ qui
décide — une seconde intersection $x^{\ast} > 0$ n'apparaît que si $2\beta > 1$.

**Question 25**

**Stratégie.** À $h = 0$, $\psi$ est paire. Pour $\beta \leqslant \frac{1}{2}$ la concavité stricte (Q23) donne l'unicité en $0$ ; pour
$\beta > \frac{1}{2}$, $0$ devient un minimum local et l'étude de $u(x) = th(2\beta x) - x$ fournit le maximum positif.

**Rédaction.** Ici $\psi_{\beta,0}(x) = \beta x^{2} - I(x)$ est paire, et $\psi_{\beta,0}^{\prime}(0) = 0$.

$\bullet$ Cas $\beta \in \bigl[0, \frac{1}{2}\bigr]$. Par la question 23, $\psi_{\beta,0 \prime}^{\prime\prime}(x) = 2\beta - \frac{1}{1-x^{2}} \leqslant 2\beta - 1 \leqslant 0$ sur $] - 1,1[$, avec
égalité seulement si $\beta = \frac{1}{2}$ et $x = 0$. Donc $\psi_{\beta,0}$ est décroissante, et même strictement décroissante
(sa dérivée est $< 0$ sauf en au plus un point). Comme $\psi_{\beta,0}^{\prime}(0) = 0$, on a $\psi^{\prime} > 0$ sur $]-1,0[$ et $\psi^{\prime} < 0$
sur $]0,1[$ : $\psi_{\beta,0}$ est strictement croissante puis strictement décroissante, donc atteint son maximum
en $0$ et seulement en $0$. On pose $x^{\ast}(\beta,0) = 0$.
$\bullet$ Cas $\beta > \frac{1}{2}$. On a $\psi_{\beta,0}^{\prime\prime}(0) = 2\beta - 1 > 0$ : le point critique $0$ est un minimum local strict,
donc n'est pas un maximum global (il existe des $x$ voisins de $0$ avec $\psi(x) > \psi(0)$). Par ailleurs
nL $\psi$ u $e^{\prime \beta}l^{,0}$,m $($ o $x$ aù$)$ xi $\rightarrow$ m $\psi_{\prime}$ um$-$ s'a, $\infty$ nantqutueleiann:tdp $xx$ ar $=\rightarrow$ co $t$ n $h1$ t $(^{-}$ i $2$ n, $\beta$ ud $x$ ito$)$ én. csuÉlretulmediaocxonimsmpu $u$ am $($ c $x$ t$)$ n $[$' $=-$ es $1$ t $t,h1$ p $(]$ a, $2$ s $\beta$ l' $x$ aets$)$ tt$-$ eidno $x$ tncesnuern $1[0$ u($,$ nn $1$ i$]$ pe:onine$-$ tll $1$ einpetséatrriecpuoarnrcintaéov)ne.

(même argument qu'en Q24 : $th$ est concave sur $[0,+\infty[$), avec $u(0) = 0$, $u^{\prime}(0) = 2\beta - 1 > 0$ et
$u(1) = th(2\beta)-1 < 0$. Comme $u$ est concave, $u^{\prime}$ est décroissante ; $u$ est donc strictement croissante
puis strictement décroissante, ce qui, joint à $u(0) = 0$ et $u(1) < 0$, montre que $u$ s'annule sur $]0,1[$
en un unique point, noté $x^{\ast}(\beta,0) \in]0,1[$. C'est donc l'unique point critique strictement positif, donc
le maximum sur $[0,1]$, et par parité :

$\beta > \frac{1}{2} : \psi_{\beta,0}$ atteint son maximum exactement en $x^{\ast}(\beta,0)$ et $- x^{\ast}(\beta,0)$

$\square$

$0.4$

$)x 0.2$
$(_{0,}$
$\beta$
$\psi 0$

$-0.2 \beta = 0,3 < 1_{2}$ **: maximum unique en** $0$
$\beta = 1,2 > 1_{2}$ **: double puits, maxima en** $\pm x^{\ast}$
$-0.4$
$-1 -0.8-0.6-0.4-0.2 0 0.2 0.4 0.6 0.8 1$
$x$

Figure 5: Questions 23 et 25 : le paysage $\psi_{\beta,0} = \beta x^{2} - I(x)$. En dessous du seuil $\beta = \frac{1}{2}$, un unique
maximum en $0$ — pas d'aimantation spontanée. Au-d $\widetilde{es}$ sus, $0$ devient un minimum local et deux

maxima symétriques $\pm x^{\ast}$ apparaissent : le matériau s'aimante, dans un sens ou dans l'autre.

**Question 26**

**Stratégie.** Passer à la limite dans l'inégalité de maximalité, en utilisant la continuité conjointe de
$(v,x) \mapsto \psi_{\beta,v}(x)$, puis invoquer l'unicité de la question 24.
**Rédaction.** Notons $\ell = lim_{n} x^{\ast}(\beta,v_{n})$. Comme $x^{\ast}(\beta,v_{n}) \in [-1,1]$ pour tout $n$ et que $[-1,1]$
est fermé, $\ell \in [-1,1]$. Par définition du maximum, pour tout $n$ et tout $y \in [-1,1]$,

$\beta x^{\ast}(\beta,v_{n})^{2} + v_{n} x^{\ast}(\beta,v_{n}) - I\widetilde\bigl(x^{\ast}(\beta,v_{n})\bigr) \geqslant \beta y^{2} + v_{n}y - I\widetilde(y).$

rLdeaasnpfsoencctecittvtieoemni $\widetilde{né}$ e $I$ nget)as,tliotcénonloatbirngtuieeen(tlse,usrpdo $[-$ euur $1$ x$,$ t $1$ om$]$ ue(tmq $y$ ube $\in$ rset $[$ si$-$ osn $1$ o$,$ n1 $1$ t9$]$,)deest f $vo^{n}$ nc $\rightarrow$ tio $h$ ns; ecnonptainssuaenstdàe l $($ a $v_{n}$ li$,$ m $xi^{\ast}$ t $($ e $\beta$ q$,$ u $v_{n}$ an$))$ de $n$ t d $\rightarrow$ e $v\infty_{n}$

$\beta\ell^{2} + h\ell - I(\ell) \geqslant \beta y^{2} + hy - I(y),$ i.e. $\psi_{\beta,h}(\ell) \geqslant \psi_{\beta,h}(y).$
$\widetilde \widetilde$

Donc $\ell$ est un maximum de $\psi_{\beta,h}$ sur $[-1,1]$. Comme $h > 0$, la question 24 assure l'unicité de ce
maximum, d'où
$nl_{\rightarrow}im_{\infty}x^{\ast}(\beta,v_{n}) = x^{\ast}(\beta,h)$

$\square$

**Question 27**

**Stratégie.** Le supremum d'une famille de fonctions affines de $h$ est convexe et au-dessus de chacune
: il suffit d'évaluer $g(\beta,h^{\prime})$ en le point optimal de $\bigl(h,_{\ast}$ et réc $\bigr)$ iproquement. $\prime$
**Rédaction.** Par définition, $g(\beta,h) = \psi_{\beta,h} x (\beta,h)$ et, pour tout $x \in [-1,1]$, $g(\beta,h ) \geqslant$
$\beta x^{2} + h^{\prime}x - I(x)$.
$\widetilde$
Inégalité de gauche. En prenant $x = x^{\ast}(\beta,h)$ : Allégeons la notation en posant $x^{\ast} = x^{\ast}(\beta,h)$ :

$g(\beta,h^{\prime}) \geqslant \beta(x^{\ast})^{2} + h^{\prime}x^{\ast} - I(x^{\ast})$
$= \Bigl(\beta(x^{\ast})^{2} + hx^{\ast} -\widetilde I\widetilde(x^{\ast})\Bigr)+(h^{\prime} - h)x^{\ast},$

$\{ =_{g}\}_{(\beta}\{_{,h)} \}$

soit $g(\beta,h^{\prime}) - g(\beta,h) \geqslant (h^{\prime} - h)x^{\ast}(\beta,h)$.

Inégalité de droite. Le même argument en échangeant les rôles de $h$ et $h^{\prime}$ donne $g(\beta,h)-g(\beta,h^{\prime}) \geqslant$
$(h - h^{\prime})x^{\ast}(\beta,h^{\prime})$, c'est-à-dire $g(\beta,h^{\prime}) - g(\beta,h) \leqslant (h^{\prime} - h)x^{\ast}(\beta,h^{\prime})$. D'où

$(h^{\prime} - h)x^{\ast}(\beta,h) \leqslant g(\beta,h^{\prime}) - g(\beta,h) \leqslant (h^{\prime} - h)x^{\ast}(\beta,h^{\prime})$

$\square$

**Commentaire.** C'est l'inégalité de sous-gradient de l'analyse convexe : $x^{\ast}(\beta,h)$ est la pente
d'une droite d'appui de $g(\beta,\cdot)$ en $h$. Les deux inégalités ne demandent qu'une évaluation du $sup$ en
un point bien choisi — il ne faut surtout pas chercher à dériver.

**Question 28**

**Stratégie.** Encadrer le taux d'accroissement et faire tendre $h^{\prime}$ vers $h$, en utilisant la continuité
admise de $h \mapsto x^{\ast}(\beta,h)$.
**Rédaction.** Soit $h > 0$ et $h^{\prime} \geqslant 0$, $h^{\prime} /= h$.

$\bullet$ Si $h^{\prime} > h$, on divise l'encadrement de la question 27 par $h^{\prime} - h > 0$ :

$x^{\ast}(\beta,h) \leqslant \frac{g(\beta,h^{\prime}) - g(\beta,h)}{h^{\prime} - h} \leqslant x^{\ast}(\beta,h^{\prime}).$

$\bullet$ Si $0 \leqslant h^{\prime} < h$, on divise par $h^{\prime} - h < 0$, ce qui renverse les inégalités :

$x^{\ast}(\beta,h^{\prime}) \leqslant \frac{g(\beta,h^{\prime}) - g(\beta,h)}{h^{\prime} - h} \leqslant x^{\ast}(\beta,h).$

Dans les deux cas le taux d'accroissement est compris entre $x^{\ast}(\beta,h)$ et $x^{\ast}(\beta,h^{\prime})$. Or, par la continuité
add'amccisreoidsseem $h^{\prime}$ e $\mapsto$ nt $xa^{\ast}$ d $($ m $\beta$ e$,$ t $h^{\prime}$ u$)$ nseurlim $[0$ i$,$ t $+$ e $\infty$ en $[$, $hx,^{\ast}$ é $($ g $\beta$ a$,$ l $he^{\prime})$ à $\rightarrow x_{\ast}(x\beta^{\ast},(h\beta),h$:$)$ quand $h^{\prime} \rightarrow h$. Par encadrement, le taux

$h^{\prime} \mapsto g(\beta,h^{\prime})$ est dérivable en $h > 0$ et $\frac{\partial g}{\partial h}(\beta,h) = x^{\ast}(\beta,h)$

$\square$

**Question 29**

**Stratégie.** Par parité, seul $h = 0$ pose problème ; la dérivée à droite y vaut $x^{\ast}(\beta,0^{+})$ et la dérivée
à gauche son opposée. Elles coïncident si et seulement si $x^{\ast}(\beta,0) = 0$, c'est-à-dire (question 25) si
et seulement si $\beta \leqslant \frac{1}{2}$.

**Rédaction.** Parité. Comme $\psi_{\beta,-h}(x) = \psi_{\beta,h}(-x)$ et que le supremum sur $[-1,1]$ est invariant
par $x \mapsto -x$, on a $g(\beta,-h) = g(\beta,h)$ : la fonction $g(\beta,\cdot)$ est paire. Elle est dérivable en tout $h > 0$
(question 28), donc aussi en tout $h < 0$ par parité, avec $\partial_{h}g(\beta,h) = -x^{\ast}(\beta,-h)$. Reste $h = 0$.
Dérivées à droite et à gauche en $0$. Par la question 27 avec $h = 0$ et $h^{\prime} > 0$,

$x^{\ast}(\beta,0) \leqslant \frac{g(\beta,h^{\prime}) - g(\beta,0)}{h^{\prime}} \leqslant x^{\ast}(\beta,h^{\prime}),$

et la continuité admise de $h^{\prime} \mapsto x^{\ast}(\beta,h^{\prime})$ sur $[0,+\infty[$ donne, par encadrement, une dérivée à droite
$g_{d}^{\prime}(\beta,0) = x^{\ast}(\beta,0)$. Par parité, la dérivée à gauche vaut $g_{g}^{\prime}(\beta,0) = -x^{\ast}(\beta,0)$.
D'apCroènscllausqiuones.ti $g$ o $($ n $\beta$ 2$,\cdot$ 5$)$, e $xs_{\ast}$ t $(\beta$ dé$,$ r $0$ i$)$ va $=$ bl $0$ eleonrsq $0$ usei $\beta$ et $\in$ se $\bigl[$ u $0$ l$,e_{\frac{1}{2}}$ m $\bigr]$ e,nett s $xi_{\ast}x(\beta^{\ast}(,\beta0,)0>) =0$ l$-$ or $xs^{\ast}$ q $($ u $\beta$ e$,\beta0)>$, s $o_{\frac{1}{2}}$ i.t D $x^{\ast}$ o $($ n $\beta$ c$,0) = 0$.

$h \mapsto g(\beta,h)$ est dérivable sur $\mathbb{R} \Leftarrow\Rightarrow \beta \in \Bigl[0, \frac{1}{2}\Bigr]$

$\square$

**Commentaire.** C'est la traduction mathématique de la transition de phase : au-dessus du
seuil, l'énergie libre présente un **point anguleux** en $h = 0$, et l'aimantation $\partial_{h}g$ saute de $-x^{\ast}(\beta,0)$
àc'e $+$ st $x^{\ast}$ le $(\beta$ m$,0$ êm$)$.eLceoipna.rallèle avec la question 18 (où $\vert h\vert$ apparaissait comme limite des $g_{\beta}$) est exact :

$x^{\ast}(\beta,h) x^{\ast}(\beta,h)$

$x^{\ast}(\beta,0)$

$h h$

$-x^{\ast}(\beta,0)$

$\beta \leqslant \frac{1}{2}$ : aimantation continue $\beta > \frac{1}{2}$ : saut d'aimantation

Figure 6: Question 29 : l'aimantation $\partial_{h}g(\beta,h) = x^{\ast}(\beta,h)$ en fonction du champ. À haute
température ( $\beta \leqslant \frac{1}{2}$) elle traverse $0$ continûment ; à basse température ( $\beta > \frac{1}{2}$) elle saute, et
$g(\beta,\cdot)$ cesse d'être dérivable en $0$.

**Question 30**

**Stratégie.** Reconnaître $\partial_{h}G_{N}$, puis appliquer une troisième fois la question 4 — $G_{N}(\beta,\cdot)$ convexe
et dérivable, de limite $g(\beta,\cdot)$ dérivable en $h > 0$ par la question 28.

**Rédaction.** Remarquons d'abord que

$\frac{\beta}{N} \sum_{i=1 j=1}^{N N}\sum\sigma_{i}\sigma_{j} = \frac{\beta}{N}\Bigl(\sum_{i=1}^{N}\sigma_{i}\Bigr)^{2} = \beta NS_{N}^{2}, h\sum_{i=1}^{N}\sigma_{i} = hNS_{N},$

dperospoorstéeeqvuaeutl'exponentielle qui apparaît est exactement $exp\bigl(\beta NS_{N}^{2} + hNS_{N}\bigr)$ et que la quantité

$\frac{1}{Y_{N}(\beta,h)}\mathbb{E}\Bigl[S_{N} exp\bigl(\beta NS_{N}^{2} + hNS_{N}\bigr)\Bigr].$

$\mathbb{E}$ O $\bigl[$ r $NYS_{N}(\beta e,xhp)(\beta=NS\mathbb{E}_{2}\bigl[e+xph(N\beta NSS_{N}^{2})\bigr]$, $+$ et $hNS_{N})\bigr]$ est une somme finie, donc dérivable en $h$ avec $\partial_{h}Y_{N} =$

$N N N$
$\frac{\partial G_{N}}{\partial h}(\beta,h) = \frac{1}{N} \frac{\partial_{h}Y_{N}}{Y_{N}} = \frac{1}{Y_{N}(\beta,h)}\mathbb{E}\bigl[S_{N} exp(\beta NS_{N}^{2} + hNS_{N})\bigr] :$

la quantité ét $u_{(N}$ d $i_{)}$ ée e $\bigl($ st $\partial_{h 2}G_{N}(\beta,h\bigr))$. $2$
Posons $W = NS_{N}, NS_{N}$ , variable aléatoire à valeurs dans un ensemble **fini** de $\mathbb{R}$ ; avec
$\lambda = (\beta,h)$, $lnY_{N}(\beta,h) = \varphi_{W}(N)(\lambda)$ est convexe (question 8), donc $G_{N} = \frac{1}{N} lnY_{N}$ est convexe, et
$G_{N}(\beta,\cdot)$ est convexe et dérivable sur $\mathbb{R}$. Elle converge simplement vers $g(\beta,\cdot)$ (résultat admis), qui
est dérivable en tout $h > 0$ (question 28). La question 4 donne alors $\partial_{h}G_{N}(\beta,h) \rightarrow \partial_{h}g(\beta,h)$, soit

$N_{\rightarrow}lim_{+\infty} \frac{1}{Y_{N}(\beta,h)}\mathbb{E}\Bigl[\Bigl(\frac{1}{N} \sum_{i}\sigma_{i}\Bigr)exp\Bigl(\frac{\beta}{N} \sum_{i,j}\sigma_{i}\sigma_{j} + h\sum_{i}\sigma_{i}\Bigr)\Bigr] = \frac{\partial g}{\partial h}(\beta,h) = x^{\ast}(\beta,h)$

$\square$

**Commentaire.** Le point de départ — la « complétion du carré » $\sum_{i,j} \sigma_{i}\sigma_{j} = (\sum_{i} \sigma_{i})^{2}$ — est ce
qui distingue le modèle de champ moyen du modèle unidimensionnel : ici **tous** les spins interagissent
entre eux, ce qui fait de $S_{N}$ la seule variable pertinente.

**Question 31**

**Stratégie.** Le maximum est intérieur (question 24) donc annule la dérivée ; il ne reste qu'à
reconnaître $argth$.
**Rédaction.** D'après la question 24, pour $\beta \geqslant 0$ et $h > 0$, le maximum $x^{\ast} = x^{\ast}(\beta,h)$ appartient
à l'ouvert $]0,1[$ ; $\psi_{\beta,h}$ y étant dérivable, on a $\psi_{\beta,h}^{\prime}(x^{\ast}) = 0$, soit, avec l'expression de $I^{\prime}$ obtenue en
question 23,
$2\beta x^{\ast} + h - \frac{1}{2} ln \frac{1 + x^{\ast}}{1 - x^{\ast}} = 0.$

Or, pour $x \in] - 1,1[$, $\frac{1}{2} ln \frac{1+x}{1-x} = argth(x)$ : en effet, si $x = th(t)$ alors $\frac{1+x}{1-x} = \frac{cht+sht}{cht-sht} = \frac{e^{t}}{e^{-t}} = e^{2t}$,
d'où $t = \frac{1}{2} ln \frac{1+x}{1-x}$. L'équation devient $argth(x^{\ast}) = h + 2\beta x^{\ast}$, et en appliquant $th$ (bijection de $\mathbb{R}$ sur
$] - 1,1[$) :
$x^{\ast}(\beta,h) = th\bigl(h + 2\beta x^{\ast}(\beta,h)\bigr)$

$\square$

**Question 32**

**Stratégie.** À $\beta = \frac{1}{2}$, l'équation devient $x = th(h+x)$ : le terme d'ordre $1$ se compense exactement,
et c'est le terme cubique du développement de $th$ qui donne l'exposant $\frac{1}{3}$. Il faut d'abord établir
$x \rightarrow 0$. $\ast\bigl( \bigr)$
**Rédaction.** Notons $x_{h} = x \frac{1}{2},h$ pour $h > 0$. Comme $\beta = \frac{1}{2}$, la question 31 donne

$x_{h} = th(h + x_{h}).$

**É** ad **ta** m **p** i **e** se **1** d**:** e $xh_{h}\mapsto\rightarrow x_{\ast}0\bigl(_{\frac{1}{2}}$ **qu**$,h$ **an** $\bigr)$ **d** su $h$ r $\rightarrow[0,+0^{+}\infty$**.** $[$ Pdaornnlae $x$ que $\rightarrow$ stio $xn_{\ast}(2_{\frac{1}{2}}$ 5$,$, $0)x=^{\ast}\bigl(\frac{1}{2}0,$. $0\bigr) = 0$ (cas $\beta \leqslant \frac{1}{2}$), et la continuité

$h$
**Étape 2 : développement.** Posons $t_{h} = h + x_{h} \rightarrow 0^{+}$ (somme de deux quantités stricteme $n_{3}$ t
positives tendant vers $0$ ; $x_{h} > 0$ par la question 24). Le développement limité $th(t) = t- \frac{t^{3}}{3} + o(t )$
en $0$ donne $3 3$
$x_{h} = th(t_{h}) = t_{h} - \frac{t_{h}}{3} + o(t_{h}^{3}) = h + x_{h} - \frac{t_{h}}{3} + o(t_{h}^{3}),$

d'où, en simplifiant $x_{h}$ des deux côtés,

$3 3 3 1/3$
$h = \frac{t_{h}}{3} + o(t_{h}),$ c'est-à-dire $t_{h} \sim 3h,$ donc $t_{h} \sim (3h)$

(la fonction $t \mapsto t^{1/3}$ étant continue et $t_{h} > 0$).
**Étape 3 : conclusion.** Comme $t_{h} = h + x_{h}$ et $t_{h} \sim (3h)^{1/3}$, on a

$\frac{x_{h}}{(3h)^{1/3}} = \frac{t_{h} - h}{(3h)^{1/3}} = \frac{t_{h}}{(3h)^{1/3}} - \frac{h}{(3h)^{1/3}} -_{h}-_{\rightarrow}--_{0}\rightarrow_{+} 1 - 0 = 1,$

car $\frac{h}{(3h)^{1/3}} = 3^{-1/3}h^{2/3} \rightarrow 0$. D'où

$\frac{1}{2}$
$hli_{\rightarrow}m_{0} \frac{x^{\ast}\bigl( ,h\bigr)}{(3h)^{1/3}} = 1$

$h>0$
$\square$

**Commentaire.** L'exposant critique $\frac{1}{3}$ (au lieu du comportement linéaire $x^{\ast} \sim \frac{h}{1-2\beta}$ valable
pour $\beta < \frac{1}{2}$) est la signature du point critique $\beta = \frac{1}{2}$ : c'est là, et là seulement, que le terme linéaire
de $th$ se compense exactement et que le cubique prend le relais. L'erreur à éviter est de négliger $h$
devant $x_{h}$ **avant** d'avoir établi $x_{h} \sim (3h)^{1/3}$ : c'est le résultat qui justifie la négligence, pas l'inverse.
