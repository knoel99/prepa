# Mines-Ponts 2026 — Maths 1 — filière MPI

Équation d'Euler-Lagrange et quelques applications

La Belle Copie — copie rédigée intégralement

**Avertissement.** Cette copie ne s'appuie sur aucune source d'autorité extérieure au sujet : elle ne
contient **aucune** statistique de réussite, **aucun** élément de barème et **aucune** citation. Les blocs «
**Commentaire du correcteur** » exposent les pièges, les erreurs probables et les points de vigilance
que **j'identifie** en tant que rédacteur, à partir de la seule structure de l'énoncé et du programme officiel
de la filière.
## En-tête et fil directeur

Le problème construit, en cinq parties et dix-huit questions, la brique de base du calcul des
variations : l'équation d'Euler-Lagrange, condition nécessaire vérifiée par une fonction qui rend extrémale une intégrale de la forme $\int_{\infty}f(x,y,y^{\prime})dx$. La partie I fabrique l'outil technique indispensable
— une fonction plateau de classe $\mathscr{C}$ à support dans un intervalle donné — et en déduit le lemme
fondamental du calcul variationnel : une fonction continue orthogonale à toutes les fonctions test est
nulle. La partie II mène la démonstration centrale : on perturbe l'extrémale en $z_{0} + \epsilon\eta$, on dérive
sous le signe intégrale, on écrit que $\epsilon \mapsto T(z_{0} + \epsilon\eta)$ a un extremum en $0$, on intègre par parties, et
le lemme de la partie I conclut; l'identité de Beltrami en est le corollaire lorsque $f$ ne dépend pas
explicitement de $x$. Les parties III, IV et V sont trois applications de difficulté croissante de cette
seule identité : la ligne droite, la brachistochrone (cycloïde) et la caténoïde du film de savon. Le sujet
est donc **fortement linéaire dans sa partie théorique** (I puis II) mais **ses trois applications**
**sont indépendantes entre elles**, et toutes trois n'ont besoin que du résultat de la question 10,
qui est écrit dans l'énoncé.
## Carte stratégique

Ce qui suit est une analyse de la structure de l'énoncé, et non une statistique de réussite.

— **Questions de cours déguisées, à sécuriser en priorité** : **5** (continuité $\Rightarrow$ intégrabilité
sur un segment), **13** (étude de $cotan$ et théorème de la bijection), **17** (étude de $ch$ et théorème
de la bijection). Elles sont isolées : la 13 et la 17 se traitent sans avoir rien compris au reste
du problème. Les laisser de côté serait une faute stratégique majeure.
— **Questions techniques mais classiques** : **1**, **2**, **3** (la fonction plateau $e^{-1/x}$ est un grand
classique de MPSI/MP), **4** (fonction continue positive d'intégrale nulle).
— **Questions rentables sans la théorie** : **11**, **12**, **16**. L'identité de Beltrami est donnée en
question 10; un candidat bloqué en partie II peut l'admettre (en le signalant) et empocher
ces trois questions, plus la 14.
— **Questions discriminantes** : **6** (raisonnement par l'absurde + Bolzano-Weierstrass, il faut
voir que l'ouverture de $U$ et de $V$ est toute l'hypothèse), **7** (théorème de régularité d'une
intégrale à paramètre, avec domination sur tout segment), **15** (calcul différentiel non guidé),
**18** (intégration d'une équation différentielle non linéaire, plus une incohérence d'énoncé à
repérer).

— 1s **O** i7 **r** n **d** (éd **r** ce **e** eussx **d** a **e** qirue **t** e) **r** s **a** $\rightarrow$ t **i** i **t** o **e** n6 **m** s–1d **e** 0 **n** e( **t** cloe **c** u **o** br **n** lso, **s** c **e** à **i** t **l** hf **l** a **é** éior:eri1qt–ôu4te,,(lelaelleppsalurntseiecchIoeûersteetnnatutretiomennpo)sm) $\rightarrow$ e $\rightarrow$ e1t11r,4a,1s21su,5,r1a16n8t(.eB)e $\rightarrow$ ltra5m $\rightarrow$ i a1d3meist

— **Deux points d'énoncé à signaler sur la copie** (signaler une incohérence puis poursuivre
en expliquant l'initiative prise est la conduite raisonnable, et c'est celle que j'adopte ici) : la
régularité de $f$ n'est supposée $\mathscr{C}^{2}$ que sur l'ouvert $]x_{A},x_{B}[\times U \times V$ , alors que les questions 7
à 9 utilisent $\partial f/\partial y$ et $\partial f/\partial z$ jusqu'aux bornes; et en question 18, l'hypothèse « $y_{0}^{\prime}(x) > 0$
pour tout $x \in [0,1]$ » est incompatible avec les conditions au bord $y_{0}(0) = y_{0}(1) = 1$. Voir les
questions correspondantes.
## Partie I — Lemme fondamental du calcul variationnel

**Question 1**

**Stratégie.** La régularité sur $\mathbb{R}_{+}^{\star}$ est une composition de fonctions usuelles; on n'y passe pas trois
lignes. La forme annoncée des dérivées successives appelle une récurrence sur $n$, dont il faut soigner
l'hérédité : c'est elle qui fournit la relation de récurrence $P_{n+1} = X^{2}(P_{n} - P_{n}^{\prime})$ sur les polynômes,
seule chose réellement demandée.

**Rédaction.** La fonction $x \mapsto -1/x$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}_{+}^{\star}$ (quotient de fonctions polynomiales
dont le dénominateur ne s'annule pas), et $exp$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$. Par composition, $\varphi : x \mapsto e^{-1/x}$
est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}_{+}^{\star}$.
Montrons par récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{P}(n) : \exists P_{n} \in \mathbb{R}[X], \forall x \in \mathbb{R}_{+}^{\star}, \varphi^{(n)}(x) = P_{n}\bigl(\frac{1}{x}\bigr)e^{-1/x}.$

Initialisation. Pour $n = 0$, $P_{0} = 1$ convient.
dér $i_{-}$ H $v_{1}$ a $é_{/}$ b $r_{x}$ éled,itdée. dSéurpivpéoeso$-$ ns $\frac{1}{x^{2}}\mathcal{P}P(_{n}^{\prime}n\bigl()\frac{1}{x}\bigr)$ vr(adiéer,ivaavteiconund'upnoleycnoômmpeo $P$ s $é^{n}$ e.),Seutr $x\mathbb{R}\mapsto^{\star +}$, $e$ l $a^{-1}f^{/}o^{x}$ necsttiodnér $x$ iv $\mapsto$ able $P^{n}$ d $($ e $1/$ d $x$ ér$)$ iveéset

$\frac{1}{x^{2}}e$ . La formule de dérivation d'un produit donne, pour tout $x > 0$ :

$\varphi^{(n+1)}(x) = \bigl(-\frac{1}{x^{2}}P_{n}^{\prime}\bigl(\frac{1}{x}\bigr) + \frac{1}{x^{2}}P_{n}\bigl(\frac{1}{x}\bigr)\bigr)e^{-1/x} = P_{n+1}\bigl(\frac{1}{x}\bigr)e^{-1/x},$ où $P_{n+1} = X^{2} \bigl(P_{n} - P_{n}^{\prime}\bigr).$

Comme $P_{n+1} \in \mathbb{R}[X]$, $\mathcal{P}(n + 1)$ est vraie.
Conclusion. $\varphi$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}_{+}^{\star}$ et pour tout $n \in \mathbb{N}$ il existe une fonction polynomiale $P_{n}$
telle que $\varphi^{(n)}(x) = P_{n}(1/x)e^{-1/x}$ sur $\mathbb{R}_{+}^{\star}$, avec $P_{0} = 1$ et $P_{n+1} = X^{2}(P_{n} - P_{n}^{\prime})$. $\square$

**Commentaire du correcteur.** Question d'entrée, à traiter vite et proprement. Le piège n'est pas
mathématique mais rédactionnel : beaucoup de candidats « voient » le résultat et sautent l'hérédité,
$\prime \prime 2$
ou écrivent $(P_{n}(1/x)) = P_{n}(1/x)$ en oubliant le facteur $-1/x$ . Point de vigilance : la propriété
à démontrer est existentielle ( $\exists P_{n}$); on ne gagne rien à expliciter $P_{n}$, mais on perd tout à ne pas
donner la relation de récurrence, qui est la seule justification de l'existence.

**Question 2**

**Stratégie.** Tout se joue en $0$ : sur $\mathbb{R}_{-}^{\star}$ la fonction est nulle donc $\mathscr{C}^{\infty}$, sur $\mathbb{R}_{+}^{\star}$ c'est la question 1.
On montre par récurrence que $\varphi$ est de classe $\mathscr{C}^{n}$ sur $\mathbb{R}$ avec $\varphi^{(n)}(0) = 0$, l'outil étant à chaque étape
le même : par croissances comparées, $Q(1/x)e^{-1/x} -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0$ pour tout polynôme $Q$. On revient au

taux d'accroissement en $0$ : le théorème de la limite de la dérivée donnerait le même résultat, mais
le calcul direct est aussi court et ne demande aucune précaution.

**Rédaction.** Lemme préliminaire. Pour tout polynôme $Q \in \mathbb{R}[X]$, $Q\bigl(\frac{1}{x}\bigr)e^{-1/x} -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0$. En effet,

denupthoséaonrètm $u$ e $=$ de $1$ s$/x$ c,roqiussiatnencedsvceorms $+$ pa $\infty$ réeqsu(aln'edxp $x$ o $\rightarrow$ nen $0t^{+}$ ie,lillesl''aegmitpdoertleasluimrittoeu $Q$ te $(u$ fo$)en^{-}$ c $t^{u}$ io $\rightarrow$ n p $0$,olcyonnosméqiuaelen)c.e

Montrons par récurrence sur $n \in \mathbb{N}$ la propriété

$\mathcal{Q}(n) : \varphi$ est de classe $\mathscr{C}^{n}$ sur $\mathbb{R}, \varphi^{(n)}(x) = \Bigl\{0P^{n}(1/x)e^{-1/x}$ ssii $xx \leq> 00.$

$\varphi(0)$ Inqituiaanlidsa $x$ tio $\rightarrow$ n. $0\varphi_{-}$ e,settc $\varphi$ on $(x$ ti$)$ nu $=$ e $es_{-}u_{1}r_{/}\mathbb{R}_{- x}^{\star}\rightarrow$ (f $0$ on $=$ ct $\varphi$ io $($ n $0)$ nuqullae)ndet $x$ su $\rightarrow$ r $\mathbb{R}0_{+ +}^{\star}$ (pqaurelsetiloenm1m).eEanve $0$ c : $Q\varphi(=x)P\rightarrow=0 =1$.

$0$
Donc $\varphi$ est continue sur $\mathbb{R}$ : $\mathcal{Q}(0)$ est vraie.
Hérédité. Supposons $\mathcal{Q}(n)$. La fonction $\varphi^{(n)}$ est dérivable sur $\mathbb{R}_{-}^{\star}$ (de dérivée nulle) et sur $\mathbb{R}_{+}^{\star}$
(question 1), de dérivée $P_{n+1}(1/x)e^{-1/x}$. Étudions la dérivabilité en $0$ via le taux d'accroissement,
en utilisant $\varphi^{(n)}(0) = 0$ :

$\frac{\varphi^{(n)}(x) - \varphi^{(n)}(0)}{x - 0} = 0 -_{x}-_{\rightarrow}--_{0}\rightarrow_{-} 0,$

$\frac{\varphi^{(n)}(x) - \varphi^{(n)}(0)}{x - 0} = \frac{1}{x} P_{n}\bigl(\frac{1}{x}\bigr)e^{-1/x} = Q\widetilde\bigl(\frac{1}{x}\bigr)e^{-1/x} -_{x}-_{\rightarrow}--_{0}\rightarrow_{+} 0,$

où $Q = X P_{n}$ est un polynôme et où l'on a appliqué le lemme. Les deux limites existent et coïncident,
qduona $\widetilde{c}$ nd $\varphi^{(}x^{n)}\rightarrow$ es $0t_{-}$ dé(rfiovnacbtlieoennn $0$ ulelte) $\varphi e^{(n}t^{+}\varphi_{(n}^{1)}(_{+}0)_{1)}=(x0)$. $=$ En $P$ fin $\varphi(^{(}1^{n}/^{+}x^{1})^{)}ee_{-}s_{1}t_{/}c_{x}$ o $\rightarrow$ nti $0$ nuqeusaunrd $\mathbb{R}x^{\star}\rightarrow$ et, $0e_{+}$ n $0$ (l,e $\varphi m^{(}m^{n+}e^{1)}$ a $($ p $x$ p$)$ li $\rightarrow$ qu $0$ é

$n+1$
à $P_{n+1}$) : $\varphi^{(n+1)}$ est continue en $0$. Ainsi $\varphi$ est de classe $\mathscr{C}^{n+1}$ sur $\mathbb{R}$ et $\mathcal{Q}(n + 1)$ est vraie.
Conclusion. $\varphi$ est de classe $\mathscr{C}^{n}$ sur $\mathbb{R}$ pour tout $n \in \mathbb{N}$, donc $\varphi$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$, avec
$\varphi^{(n)}(0) = 0$ pour tout $n$. $\square$

$\varphi(x)$

**asymptote** $y = 1$
$1$

$\frac{x}{-1 1 2 3}$

**Figure 1** – La fonction $\varphi$ : nulle sur $\mathbb{R}_{-}$, égale à $e^{-1/x}$ sur $\mathbb{R}_{+}^{\star}$. Le raccordement en $0$ est plat :
toutes les dérivées y sont nulles, ce qui interdit à $\varphi$ d'être développable en série entière en $0$ tout en
la laissant $\mathscr{C}^{\infty}$.

**Commentaire du correcteur.** C'est la question où l'on perd le plus de points par précipitation.
$\varphi$ Treosist é $\mathscr{C}$ c $u_{\infty}$ ei»ls—queunj'eidleimntiitfiee.dPe rleamdiéerriv:édeénrievesurffilatfoprams usilel'doenlna'qinuveosqtiuoenp1aestecxopnliccliutreem«en $\varphi t^{(n}$ l $e^{)} \rightarrow$ thé $0$ ordèomnec

de la limite de la dérivée (qui exige la continuité de $\varphi^{(n)}$ en $0$ et l'existence de la limite de $\varphi^{(n+1)}$).
Deuxième : oublier l'hypothèse de récurrence $\varphi^{(n)}(0) = 0$, sans laquelle le taux d'accroissement n'est
pas celui qu'on calcule. Troisième : traiter la limite à gauche comme « évidente » sans écrire que $\varphi$
y est identiquement nulle. Point de vigilance : la récurrence doit porter simultanément sur la classe,
la valeur en $0$ et l'expression sur $\mathbb{R}_{+}^{\star}$ ; une récurrence sur la seule classe $\mathscr{C}^{n}$ ne passe pas.

**Question 3**

**Stratégie.** On cherche une fonction plateau (« bosse ») strictement positive exactement sur $]c,d[$.
Le produit $\varphi(x - c)\varphi(d - x)$ fait exactement cela : le premier facteur allume la fonction à droite de
$c$, le second l'éteint à droite de $d$. Il n'y a plus qu'à vérifier les trois points demandés : régularité,
positivité stricte à l'intérieur, nullité à l'extérieur.

**Rédaction.** Soient $c < d$ deux réels. Posons
$\forall x \in \mathbb{R}, \psi_{c,d}(x) = \varphi(x - c)\varphi(d - x).$

Régularité. Les applications $x \mapsto x - c$ et $x \mapsto d - x$ sont affines donc de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$, et $\varphi$
est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$ d'après la question 2. Par composition puis par produit, $\psi_{c,d}$ est de classe
$\mathscr{C}^{\infty}$ sur $\mathbb{R}$.

et $\varphi$ P $(d$ os$-$ iti $x$ v$)$ ité $=$ s $e$ t $r_{-}i_{1}c_{/}t_{(}e_{d-}$ s $u_{x)}$ r $>]c,0d[$ (.l'Seix $x$ po $\in$ ne$]c$ n$,$ t $d$ ie $[$,llaeloersst $x$ st$-$ ric $c$ t $>$ em $0$ enett $d$ p$-$ os $x$ iti $>$ ve $0$)., dAoinnsci $\varphi\psi(x-(xc\right)>=0e.^{-1/(x-c)} > 0$

$c,d$
Nullité en dehors de $]c,d[$. Si $x \leq c$, alors $x - c \leq 0$ donc $\varphi(x - c) = 0$ et $\psi_{c,d}(x) = 0$. Si $x \geq d$,
alors $d - x \leq 0$ donc $\varphi(d - x) = 0$ et $\psi_{c,d}(x) = 0$. Donc $\psi_{c,d}$ est nulle sur $\mathbb{R}\backslash]c,d[$.
La fonction $\psi_{c,d}$ répond donc à la question. $\square$

$\frac{x}{d}$
$c$

$\psi_{c,d}$
$f$

**Figure 2** – La fonction plateau $\psi_{c,d}$ (trait plein), strictement positive sur $]c,d[$ et nulle ailleurs, et la
fonction $f$ (pointillés) de la question 4, strictement positive sur $]c,d[$. Le produit $f\psi_{c,d}$ est continu,
positif, non identiquement nul : son intégrale est strictement positive.

**C** es **o** t **m** de **m** p **e** r **n** o **t** p **a** o **i** s **r** e **e** r **d** $\psi$ **u c** $($ **o** $x$ **r**$)$ **r** $=$ **ect** $\varphi$ **e** $\bigl($ **u** $($ **r** $x$**.**$-$ Q $c)$ u $($ e $d$ st$-$ ion $x)$ c $\bigr)$ ou: rcteel,ammaaisrcdheeuxauesrsrie,umrsasisonitl pfaruotbaablolerss. jLuastpifireemr iqèuree
$c,d$
c $($ l' $x$ oénn$-$ colnu $c$ c$)$ ré $($ e $d$ dt$-$ reomp $x$ a$)$ vn $>$ idtee $0$ làaslinauentlluistleéluitsléeumr«e $\mathbb{R}$ enn $\backslash$ t$]$ d $c$ s$,$ ie $d$ h $x[$ o,r $\in$ bso$]$ d $c$ re$,$ n $d$ e $\left[$ s $c,$—c $d$ o$]$ mc»'peersnitsecosou,rberlteicactn',etselttepsilrdéfecauiusxtémpleoenidntitrcsee. $c$ dLeoatns $d$ telceaounqxdu-meesêetmsiotends4e:

aura besoin pour obtenir $h(a) = h(b) = 0$. Point de vigilance : traiter les cas $x \leq c$ et $x \geq d$ avec
inégalités larges.

**Question 4**

**Stratégie.** Raisonnement par l'absurde : si $f$ ne s'annule pas en un point, elle garde un signe
strict sur tout un intervalle ouvert par continuité; on y localise une fonction plateau, qui est une
fonction test admissible, et l'intégrale $\int_{a}^{b} fh$ devient l'intégrale d'une fonction continue positive non
identiquement nulle, donc strictement positive. C'est la contradiction cherchée. Le seul soin à prendre
est le cas où le point de non-annulation est une borne de $[a,b]$.

**Rédaction.** Supposons par l'absurde $f$ non identiquement nulle sur $[a,b]$ : il existe $x_{0} \in [a,b]$ tel
que $f(x_{0}) /= 0$. Quitte à remplacer $f$ par $-f$ (ce qui ne change ni les hypothèses, ni la conclusion),
on suppose $f(x_{0}) > 0$.

Localisation. $f$ est continue en $x_{0}$ et $f(x_{0}) > 0$ : il existe $\delta > 0$ tel que

$\forall x \in [a,b], \vert x - x_{0}\vert \leq \delta =\Rightarrow f(x) > 0.$

(On applique la définition de la limite avec $\epsilon = f(x_{0})/2 > 0$.) Posons $c = max(a,x_{0} - \delta)$ et
$d = min(b,x_{0} + \delta)$. Vérifions que $a \leq c < d \leq b$. Les inégalités $a \leq c$ et $d \leq b$ sont immédiates. De
$a \leq x_{0}$ et $x_{0} - \delta \leq x_{0}$ on tire $c \leq x_{0}$, et de $x_{0} \leq b$ et $x_{0} \leq x_{0} + \delta$ on tire $x_{0} \leq d$. Enfin $c < d$ : si
$x_{0} < b$, alors $d = min(b,x_{0} + \delta) > x_{0} \geq c$; si $x_{0} = b$, alors $d = b$ et $c = max(a,b - \delta) < b$ puisque
$a < b$ et $b - \delta < b$. Comme $[c,d] \subset [a,b] \cap [x_{0} - \delta,x_{0} + \delta]$, on a $f > 0$ sur $[c,d]$, donc en particulier
sur $]c,d[$.
Fonction test. Soit $h$ la restriction à $[a,b]$ de la fonction $\psi_{c,d}$ de la question 3. Alors $h \in$
$\mathscr{C}^{\infty}([a,b],\mathbb{R})$; de plus $a \in/ ]c,d[$ et $b \in/ ]c,d[$ (car $c \geq a$ et $d \leq b$), donc $h(a) = h(b) = 0$. La
fonction $h$ est donc une fonction test admissible et, par hypothèse,

$\int_{a}^{b} f(x)h(x)dx = 0.$

Contradiction. La fonction $fh$ est continue sur $[a,b]$. Elle est nulle sur $[a,b]\backslash]c,d[$ (car $h$ y est
nulle) et strictement positive sur $]c,d[$ (produit de deux quantités strictement positives) : elle est
donc positive sur $[a,b]$, et son intégrale est nulle. Or une fonction continue et positive sur un segment,
cdo'innttréegdriatle $f$ n $\bigl(u_{\frac{c+d}{2}}$ lle $\bigr)$, $h$ es $\bigl(t_{\frac{c+d}{2}}$ ide $\bigr)$ nt $>$ iq $0$ ue(mleemntilnieuullaepspuarrtcieenstegàm$]c$ e$,$ n $d$ t. $[$,Oquniaeustranitondovnidce $f$). $h \equiv 0$ sur $[a,b]$, ce qui

Conclusion. L'hypothèse est absurde : $f$ est identiquement nulle sur $[a,b]$. $\square$

**Commentaire du correcteur.** La question est classique, mais deux détails séparent une copie
ccaonmdpidlèatte qdu'uinéecrcitop«iep«arencongtrionsujiutés,te $f$ » $>$. P $0$ resmurierundévtoaiislin:algeec$]$ a $xs_{0}$ o$-$ ù $\delta x,^{0}x_{0}$ es $+$ t $\delta$ u $[$ niencbloursndeadnes $\left[aa,,bb\right]$. »Una

implicitement supposé $x_{0} \in]a,b[$; il faut soit intersecter avec $[a,b]$ comme ci-dessus, soit traiter
$x_{0} = a$ et $x_{0} = b$ à part. Deuxième détail : la vérification $h(a) = h(b) = 0$, qui est la raison d'être de
la question 3 et sans laquelle $h$ n'est pas une fonction test admissible. Point de vigilance : nommer le
théorème utilisé à la fin (« une fonction continue positive d'intégrale nulle sur un segment est nulle
») et ne pas se contenter de « donc $\int fh > 0$, absurde » sans dire pourquoi.
## Partie II — Équation d'Euler-Lagrange

**Remarque** (sur les hypothèses de régularité de $f$, et sur les notations)**.** L'énoncé suppose $f$ continue
sur $[x_{A},x_{B}]\times U \times V$ et seulement de classe $\mathscr{C}^{2}$ sur l'ouvert $]x_{A},x_{B}[\times U \times V$ . Or les questions 7, 8 et 9
font intervenir $\frac{\partial f}{\partial y}$ et $\frac{\partial f}{\partial z}$ sur le segment fermé $[x_{A},x_{B}]$ (l'égalité de la question 9 est même affirmée

pour tout $x \in [x_{A},x_{B}]$, bornes comprises). Je le signale donc explicitement et je lève l'ambiguïté
de la manière la plus favorable : **je suppose que les dérivées partielles de** $f$ **d'ordre** $\leq 2$ **se**
**prolongent par continuité à** $[x_{A},x_{B}]\times U \times V$ , autrement dit que $f$ est de classe $\mathscr{C}^{2}$ sur la bande
fermée. Sans cette hypothèse, les intégrandes des questions 7 et 8 ne seraient définis que sur l'ouvert
et pourraient ne pas être bornés au voisinage des bornes : les intégrales écrites seraient impropres et
il faudrait établir leur convergence, ce que rien dans l'énoncé ne permet. Toutes les démonstrations
ci-dessous s'adaptent sans changement si l'on préfère travailler sur $[x_{A}+\rho, x_{B}-\rho]$ puis faire $\rho \rightarrow 0^{+}$.

Par ailleurs la lettre $\varphi$ est réutilisée par l'énoncé (elle désignait la fonction plateau en partie I,
elle désigne ici $\epsilon \mapsto T(y_{\epsilon})$) : aucun risque de confusion, les deux parties étant disjointes, mais je
garde $\psi_{c,d}$ pour la fonction plateau.

**Question 5**

**Stratégie.** Il s'agit de justifier l'existence d'une intégrale : on montre que l'intégrande est continu
sur un segment, ce qui suffit. Le seul point à écrire est que la fonction $x \mapsto (x,y(x),y^{\prime}(x))$ est à
valeurs dans le domaine de définition de $f$ — c'est exactement ce que codent les contraintes $y(x) \in U$
et $y^{\prime}(x) \in V$ de la définition de $\mathscr{C}$.

**Rédaction.** Soit $y \in \mathscr{C}$. La fonction $y$ est de classe $\mathscr{C}^{2}$ sur $[x_{A},x_{B}]$, donc $y$ et $y^{\prime}$ sont continues
sur $[x_{A},x_{B}]$. L'application

$\Gamma : [x_{A},x_{B}] -\rightarrow \mathbb{R}^{3}, x \mapstochar-\rightarrow (x,y(x),y^{\prime}(x))$

est donc continue (ses trois composantes le sont), et par définition de $\mathscr{C}$ elle est à valeurs dans
$[x_{A},x_{B}] \times U \times V$ , ensemble sur lequel $f$ est continue. Par composition, $x \mapsto f(x,y(x),y^{\prime}(x))$ est
continue sur le segment $[x_{A},x_{B}]$. Or toute fonction continue sur un segment y est intégrable. Donc

$T(y) = \int_{x_{A}}^{x_{B}} f\bigl(x,y(x),y^{\prime}(x)\bigr)dx$

est bien définie (et finie) pour tout $y \in \mathscr{C}$. $\square$

**Commentaire du correcteur.** Trois lignes suffisent, mais elles doivent être écrites : une question
« facile » n'est pas une question dont on peut se dispenser. L'erreur probable est de ne justifier
que la continuité de $f$ en oubliant de dire pourquoi le triplet $(x,y(x),y^{\prime}(x))$ reste dans le domaine
de $f$ — c'est pourtant la seule information non triviale de la question, et c'est la raison d'être des
contraintes « $y(x) \in U$ et $y^{\prime}(x) \in V$ » dans la définition de $\mathscr{C}$. Point de vigilance : dire « $y$ de classe
$\mathscr{C}^{2}$ donc $y^{\prime}$ continue »; la continuité de $y^{\prime}$ est indispensable à la continuité de $\Gamma$.

**Question 6**

**Stratégie.** Les conditions « $y_{\epsilon}$ de classe $\mathscr{C}^{2}$ » et « $y_{\epsilon}(x_{A}) = y_{0}$, $y_{\epsilon}(x_{B}) = y_{1}$ » sont immédiates;
toute la difficulté est de garder $y_{\epsilon}(x) \in U$ et $y_{\epsilon}^{\prime}(x) \in V$ **uniformément en** $x$, avec un même $\alpha$ pour
tous les $x$ du segment. C'est un énoncé de compacité, et l'énoncé nous oriente vers la démonstration
par l'absurde : on suppose que $\alpha = 1/n$ échoue pour tout $n$, on récupère une suite de points $x_{n}$
du segment, et Bolzano-Weierstrass fournit un point d'accumulation où l'ouverture de $U$ (ou de $V$ )
donne la contradiction.

**Rédaction.** Notons d'abord que pour tout $\epsilon \in \mathbb{R}$, la fonction $y_{\epsilon} = z_{0} + \epsilon\eta$ est de classe $\mathscr{C}^{2}$ sur
$[x_{A},x_{B}]$ (combinaison linéaire de deux fonctions de classe $\mathscr{C}^{2}$) et vérifie

$y_{\epsilon}(x_{A}) = z_{0}(x_{A}) + \epsilon\eta(x_{A}) = y_{0}, y_{\epsilon}(x_{B}) = z_{0}(x_{B}) + \epsilon\eta(x_{B}) = y_{1},$

puisque $\eta(x_{A}) = \eta(x_{B}) = 0$ et $z_{0} \in \mathscr{C}$. Il reste donc à trouver $\alpha > 0$ tel que

$\forall\epsilon \in] - \alpha,\alpha[, \forall x \in [x_{A},x_{B}], y_{\epsilon}(x) \in U$ et $y_{\epsilon}^{\prime}(x) \in V.$ ( $\star$)

Supposons par l'absurde qu'un tel $\alpha$ n'existe pas. Alors, pour tout $n \in \mathbb{N}^{\star}$, le réel $\alpha = 1/n$ ne
convient pas : il existe $\epsilon_{n} \in] - \frac{1}{n}, \frac{1}{n}[$ et $x_{n} \in [x_{A},x_{B}]$ tels que

$z_{0}(x_{n}) + \epsilon_{n}\eta(x_{n}) \in/ U$ ou $z_{0}^{\prime}(x_{n}) + \epsilon_{n}\eta^{\prime}(x_{n}) \in/ V.$

L'une au moins des deux éventualités se produit pour une infinité d'indices $n$; quitte à extraire une
première sous-suite, on suppose que c'est la première (le raisonnement est identique dans l'autre
cas, en remplaçant $(U,z_{0},\eta)$ par $(V,z_{0}^{\prime},\eta^{\prime})$). La suite $(x_{n})$ est à valeurs dans $[x_{A},x_{B}]$, donc elle

est bornée : d'après le théorème de Bolzano-Weierstrass, on peut en extraire une sous-suite $(x_{\sigma(n)})$
convergente, de limite $\ell$. Comme $[x_{A},x_{B}]$ est fermé, $\ell \in [x_{A},x_{B}]$.

Les fonctions $\eta$ et $z_{0}$ sont continues sur le segment $[x_{A},x_{B}]$, donc $\eta$ y est bornée : posons
$M = sup_{[x_{A},x_{B}]} \vert\eta\vert < +\infty$. Alors

$\vert z_{0}(x_{\sigma(n)}) + \epsilon_{\sigma(n)}\eta(x_{\sigma(n)}) - z_{0}(\ell)\vert \leq \vert z_{0}(x_{\sigma(n)}) - z_{0}(\ell)\vert + M \vert\epsilon_{\sigma(n)}\vert -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0,$

c $z$ a $($ r $\ell z)._{0}$ est continue en $\ell$, $x_{\sigma(n)} \rightarrow \ell$ et $\vert\epsilon_{\sigma(n)}\vert < 1/\sigma(n) \rightarrow 0$. Ainsi $u_{n} := z_{0}(x_{\sigma(n)}) + \epsilon_{\sigma(n)}\eta(x_{\sigma(n)}) \rightarrow$
$0$
Or $z_{0} \in \mathscr{C}$ donc $z_{0}(\ell) \in U$, et $U$ est un **ouvert** de $\mathbb{R}$ : il existe $r > 0$ tel que $]z_{0}(\ell)-r,z_{0}(\ell)+r[ \subset U$.
Pavaercc $u$ onv $\in/$ er $U$ genpcoeu,riltoeuxitst $n$ e. $N$ tel que pour $n \geq N$, $\vert u_{n} -z_{0}(\ell)\vert < r$, donc $u_{n} \in U$. C'est contradictoire
$n$
Donc $(\star)$ est vraie pour un certain $\alpha > 0$, et pour tout $\epsilon \in] - \alpha,\alpha[$, $y_{\epsilon} \in \mathscr{C}$. $\square$

$y$

$y_{\epsilon} = z_{0} + \epsilon\eta$
$y_{1}$

$y_{0}$

$z_{0}$
$x$
$x_{A} x_{B}$
$\eta$ (nulle en $x_{A}$ et $x_{B}$)

$x$

**Figure 3** – La variation admissible. On perturbe l'extrémale $z_{0}$ en $y_{\epsilon} = z_{0} + \epsilon\eta$ avec $\eta(x_{A}) =$
sp $\eta$ t $($ ea $x$ tt $i^{B}$ ito,$)$ nla $=$ naci $0$ oreu:reblnees $0$ p.eexrttruérmbiéteésre $($ s $x$ t $e^{A},$ d $ya^{0}$ n$)$ selte $($ d $xo^{B}$ m$,$ a $yi^{1}$ n$)$ eraeustteonrtiséfi;xelas.qLuaestqiuoenst8ioenxp6ridmite qquuee p $\epsilon$ o $\mapsto$ ur $T\vert\epsilon(\vert y_{\epsilon}$ a$)$ sseeszt

**Commentaire du correcteur.** Question charnière et sans doute la plus discriminante de la partie II. Le piège central est de croire la conclusion évidente : « $U$ est ouvert donc pour $\epsilon$ petit ça
reste dans $U$ » est faux tel quel, car le « $\epsilon$ petit » dépend **a priori** du point $x$ considéré, et il faut
un argument de compacité pour rendre le choix uniforme. C'est exactement ce que l'indication de
l'énoncé (raisonnement par l'absurde, Bolzano-Weierstrass) permet d'éviter d'écrire sous forme de
recouvrement. Trois points de vigilance : (i) ne pas oublier les conditions au bord et la classe $\mathscr{C}^{2}$ de
$y_{\epsilon}$, qui font partie de l'appartenance à $\mathscr{C}$ ; (ii) gérer proprement l'alternative « $\in/ U$ ou $\in/ V$ » par
une extraction préalable, sinon la sous-suite obtenue peut alterner entre les deux cas; (iii) écrire que
$\ell \in [x_{A},x_{B}]$ car le segment est fermé, faute de quoi on ne peut pas utiliser $z_{0}(\ell) \in U$.

**Question 7**

**Stratégie.** C'est le théorème de régularité d'une intégrale à paramètre (classe $\mathscr{C}^{1}$) : on pose
$g(\epsilon,x) = f(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x))$, on vérifie la régularité en $\epsilon$ à $x$ fixé, l'intégrabilité en $x$ à $\epsilon$ fixé, et
surtout la **domination** de $\partial g/\partial\epsilon$. Comme le domaine d'intégration est un segment et que la domination ne doit être vérifiée que sur tout segment du paramètre, la fonction dominante sera une simple
constante, obtenue en majorant une fonction continue sur un compact.

**Rédaction.** Pour $(\epsilon,x) \in] - \alpha,\alpha[\times[x_{A},x_{B}]$, posons

$g(\epsilon,x) = f\bigl(x, z_{0}(x) + \epsilon\eta(x), z_{0}^{\prime}(x) + \epsilon\eta^{\prime}(x)\bigr) = f\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr),$

de sorte que $\varphi(\epsilon) =_{1}\int_{x_{A}}^{x_{B}} g(\epsilon,x)dx$. D'après la question 6, $y_{\epsilon} \in \mathscr{C}$ pour $\vert\epsilon\vert < \alpha$, donc $g$ est bien définie.

Comme la classe $\mathscr{C}$ est une propriété locale, il suffit de démontrer le résultat sur $]-\beta,\beta[$ pour tout
$A\beta \in=\right]0-,\alpha\beta[,$ fi $\beta$ x $[$ ée.tV $I$ ér $=$ ifi $[$ o $x$ ns$,x$ les$]$.hypothèses du théorème de dérivation d'une intégrale à paramètre sur
$\epsilon\mathscr{C}\eta_{1}^{\prime}($ (( $x$ ia$)$)u $\bigr)$ Resésegtnusalffiadreniteléaeenrne $\epsilon$ m $\epsilon,^{A}$ adàroqn $xu^{B}$ cefidxleiémc.liSansoasiitere $\mathscr{C}x$)$.^{1}\in$ P, ea $[x$ t $r^{A}$ àc$,$ ov $x$ m $a^{B}$ lpe$]$ uofirsxsitédi.oanLn,'sa $\epsilon$ p $[x\mapsto p_{A}$ li$,$ c $gx$ a $(_{B}$ t $\epsilon$ i$],$ o $\times x$ n$)U\epsilon$ e $\times$ s $\mapsto$ t $V$ d $\bigl($ e $x$ su$,$ c $z$ rl $a^{0}$ ls $($ es $x$ qe$)$ u $\mathscr{C}$ e $+l_{1}f\epsilon\eta$ seu $($ s $x$ rt$)]$ d$,z-e^{\prime 0}$ c $(\beta$ l $x$ a$,)$ s $\beta$ s $+[$ e,

et la règle de la chaîne donne

$\frac{\partial g}{\partial\epsilon}(\epsilon,x) = \eta(x) \frac{\partial f}{\partial y}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr) + \eta^{\prime}(x) \frac{\partial f}{\partial z}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr)$

(la première variable de $f$ ne dépend pas de $\epsilon$, sa dérivée partielle n'intervient donc pas).
(ii) Intégrabilité en $x$ à $\epsilon$ fixé. Pour $\epsilon$ fixé, $x \mapsto g(\epsilon,x)$ est continue sur le segment $[x_{A},x_{B}]$
(question 5 appliquée à $y_{\epsilon} \in \mathscr{C}$), donc intégrable sur $[x_{A},x_{B}]$. De même $x \mapsto \frac{\partial g}{\partial\epsilon}(\epsilon,x)$ est continue
sur $[x_{A},x_{B}]$ (composée et produits de fonctions continues).
(iii) Domination. L'application

$\Phi : [-\beta,\beta] \times [x_{A},x_{B}] -\rightarrow \mathbb{R}^{3}, (\epsilon,x) \mapstochar-\rightarrow \bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr)$

e $\Phi$ s $\bigl($ t $[-$ co $\beta$ n$,$ t $\beta$ in$]$ u $\times$ e $[x$ sur$,x$ le $]$ c $\bigr)$ omesptaucnte $[-$ pa $\beta$ r$,$ t $\beta$ ie$]$ c $\times$ om $[xp_{A}$ a$,$ c $x$ t $e_{B}]$ de(pr $x$ od$,$ u $x$ it d $\times$ e $U$ de $\times$ ux $V$ se(gimmaegnetsc)o, ndtoinnucesdon'unimcaogmep $K$ act $=$).
L $K$ es: fiolnecxtiisotnes $M\partial^{A}f\geq/\partial^{B}0y$ teetl $\partial$ q $f$ u$/$ e $\partial z$ étant continues sur $\left[x_{A}^{A},x_{B}^{B}\right]\times U \times V$ , elles sont bornées sur le compact

$\forall(x,y,z) \in K, \vert\frac{\partial f}{\partial y}(x,y,z)\vert \leq M$ et $\vert\frac{\partial f}{\partial z}(x,y,z)\vert \leq M.$

D $Me_{\prime}$ p $=$ lu $s$ s $u\eta p\vert$ e $\eta t_{\prime}\vert$. $\eta A^{\prime}$ lsoornst, pcoounrtitnouuess $\epsilon$ su $\in$ r$]$ l$-$ e $\beta$ se$,$ g $\beta$ m $[$ eetnt $x[\in x_{A}[x,x_{B},x]$, d$]$,onc bornées : notons $M_{\eta} = sup\vert\eta\vert$ et

$\eta A B$
$\vert\frac{\partial g}{\partial\epsilon}(\epsilon,x)\vert \leq M (M_{\eta} + M_{\eta}\prime) =: \kappa,$

et la fonction constante $x \mapsto \kappa$ est intégrable sur le segment $[x_{A},x_{B}]$. L'hypothèse de domination
est vérifiée sur $] - \beta,\beta[$, indépendamment de $\epsilon$.
Conclusion. Le théorème de dérivation sous le signe intégrale s'applique : $\varphi$ est de classe $\mathscr{C}^{1}$ sur
$] - \beta,\beta[$ pour tout $\beta < \alpha$, donc sur $] - \alpha,\alpha[$, et

$\forall\epsilon \in] - \alpha,\alpha[, \varphi^{\prime}(\epsilon) = \int_{x_{A}}^{x_{B}} \bigl(\eta(x)\frac{\partial f}{\partial y}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr) + \eta^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,y_{\epsilon}(x),y_{\epsilon}^{\prime}(x)\bigr)\bigr)dx.$

$\square$

**Commentaire du correcteur.** La question consiste à nommer le théorème et à vérifier ses trois
hypothèses, dans l'ordre. L'erreur la plus probable est de dériver sous l'intégrale sans un mot de
justification, ou de se contenter d'invoquer « la domination » sans produire la fonction dominante :
ici, la production de $\kappa$ passe par un argument de compacité (image continue d'un compact) qui est
le vrai contenu de la question. Deuxième piège : croire qu'il faut dominer sur $] - \alpha,\alpha[$ tout entier;
le programme précise que la domination se vérifie « sur tout segment » du domaine du paramètre,
d'où le détour par $\beta < \alpha$ — détour indispensable, car $\Phi$ n'est pas définie sur un compact si l'on
garde $\epsilon$ dans l'intervalle ouvert. Point de vigilance : ne pas faire apparaître $\partial f/\partial x$ dans la dérivée;
la variable $x$ est la variable d'intégration, pas le paramètre.

**Question 8**

**Stratégie.** Deux temps. D'abord traduire l'hypothèse « $T$ admet un extremum local en $z_{0}$ » en «
$\varphi$ admet un extremum local en $0$ », ce qui exige de contrôler $\Vert y_{\epsilon} - z_{0}\Vert_{\infty}$ ; comme $0$ est intérieur à
$] - \alpha,\alpha[$ et que $\varphi$ est dérivable, le théorème de Fermat donne $\varphi^{\prime}(0) = 0$. Ensuite, faire disparaître $\eta^{\prime}$
par une intégration par parties, dont les termes de bord s'annulent grâce à $\eta(x_{A}) = \eta(x_{B}) = 0$.

**Rédaction.** Étape 1 : $\varphi^{\prime}(0) = 0$. Supposons que $T$ admette un minimum local en $z_{0}$ (le cas d'un
maximum local est identique en renversant les inégalités) : il existe $r > 0$ tel que

$\forall y \in \mathscr{C}, \Vert y - z_{0}\Vert_{\infty} \leq r =\Rightarrow T(y) \geq T(z_{0}).$

Posons $M_{\eta} = sup_{[x_{A},x_{B}]} \vert\eta\vert$ et $\alpha_{0} = min\bigl(\frac{\alpha}{2}, \frac{r}{1 + M_{\eta}}\bigr) > 0$. Pour $\vert\epsilon\vert \leq \alpha_{0}$, on a $y_{\epsilon} \in \mathscr{C}$ (question 6)

et
$\Vert y_{\epsilon} - z_{0}\Vert_{\infty} = \vert\epsilon\vert\Vert\eta\Vert_{\infty} = \vert\epsilon\vert M_{\eta} \leq r,$

donc $\varphi(\epsilon) = T(y_{\epsilon}) \geq T(z_{0}) = \varphi(0)$. Ainsi $\varphi$ admet un minimum local en $0$, qui est un point intérieur
à l'intervalle ouvert $] - \alpha,\alpha[$, et $\varphi$ est dérivable en $0$ d'après la question 7. Le théorème de Fermat
(condition nécessaire d'extremum local en un point intérieur) donne $\varphi^{\prime}(0) = 0$, c'est-à-dire, en faisant
$\epsilon = 0$ (donc $y_{\epsilon} = z_{0}$ et $y_{\epsilon}^{\prime} = z_{0}^{\prime}$) dans la formule de la question 7 :

$\int_{x_{A}}^{x_{B}} \bigl(\eta(x)\frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) + \eta^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr)dx = 0.$ (1)

Étape 2 : intégration par parties. Posons

$G : x \mapstochar-\rightarrow \frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr).$

L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est de classe $\mathscr{C}^{1}$ sur $[x_{A},x_{B}]$ car $z_{0}$ est de classe $\mathscr{C}^{2}$, et $\partial f/\partial z$
est de classe $\mathscr{C}^{1}$ sur $[x_{A},x_{B}] \times U \times V$ car $f$ y est de classe $\mathscr{C}^{2}$ ; par composition, $G$ est de classe $\mathscr{C}^{1}$
sur $[x_{A},x_{B}]$. Comme $\eta$ est de classe $\mathscr{C}^{2}$, donc $\mathscr{C}^{1}$, l'intégration par parties est licite :

$\int_{x_{A}}^{x_{B}} \eta^{\prime}(x)G(x)dx = \Bigl[\eta(x)G(x)\Bigr]_{x_{A}}^{x_{B}} -\int_{x_{A}}^{x_{B}} \eta(x)G^{\prime}(x)dx = -\int_{x_{A}}^{x_{B}} \eta(x) \frac{d}{dx}\bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr)dx,$

le crochet étant nul puisque $\eta(x_{A}) = \eta(x_{B}) = 0$. En reportant dans $(1)$ :

$\int_{x_{A}}^{x_{B}} \bigl(\frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx}\bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr)\bigr)\eta(x)dx = 0.$

$\square$

**Commentaire du correcteur.** Le piège n'est pas le calcul, c'est la justification de $\varphi^{\prime}(0) = 0$.
ÉlDacersuiexrueièle«md $T$ eiffipaicèuugneltée:xo:turcbe'mleiseutrmidceienvqéu $z$ r $e^{0}$ ifisdeeorrntqculae $\varphi G$ paréuecsntisedioxentrceldamususpemr $\mathscr{C}$ ée $a_{1}$ nma $0$ bvua»nlestasdne'slionrnteélgliaerrqeru $\Vert$ ep $yl^{\epsilon}$ aler$-$ pla $za^{0}$ rn $\Vert t^{\infty}$ oiersmà—e $\vert\epsilon$ e $\vert$ cs'etessc $\Vert$ talm $\cdot$ à $\Vert$, $o_{\infty}$ etet.

là seulement, que sert l'hypothèse $f$ de classe $\mathscr{C}^{2}$ (et non seulement $\mathscr{C}^{1}$) et $z_{0}$ de classe $\mathscr{C}^{2}$ (et non
seulement $\mathscr{C}^{1}$). Troisième piège : oublier que $\epsilon = 0$ doit être intérieur au domaine pour appliquer le
théorème de Fermat. Point de vigilance : traiter d'un mot le cas du maximum local, l'énoncé parlant
d'extremum.

**Question 9**

**Stratégie.** La partie I a été construite pour cette question : l'égalité de la question 8 vaut pour
toute fonction $\eta$ de classe $\mathscr{C}^{2}$ nulle aux bords, donc en particulier pour toute fonction de classe $\mathscr{C}^{\infty}$
nulle aux bords. Il ne reste qu'à vérifier que le facteur entre parenthèses est une fonction continue
de $x$ sur $[x_{A},x_{B}]$ pour appliquer la question 4 telle quelle.

**Rédaction.** Posons, pour $x \in [x_{A},x_{B}]$,

$F(x) = \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx}\bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr) = \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - G^{\prime}(x),$

avec les notations de la question 8.
Continuité de $F$. L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est continue sur $[x_{A},x_{B}]$ et $\partial f/\partial y$ est
continue sur $[x_{A},x_{B}] \times U \times V$ : le premier terme est continu. Le second terme est $G^{\prime}$, et $G$ est de
classe $\mathscr{C}^{1}$ (question 8), donc $G^{\prime}$ est continue. Ainsi $F$ est continue sur $[x_{A},x_{B}]$.
Application du lemme fondamental. Soit $h \in \mathscr{C}^{\infty}([x_{A},x_{B}],\mathbb{R})$ telle que $h(x_{A}) = h(x_{B}) = 0$. Une
telle fonction est en particulier de classe $\mathscr{C}^{2}$ et s'annule aux deux bornes : elle est donc un choix
licite de $\eta$ dans la construction des questions 6 à 8 (le réel $\alpha$ obtenu à la question 6 dépend de $\eta$,
ce qui est sans importance puisque la conclusion de la question 8 n'en dépend pas). La question 8
donne alors
$\int_{x_{A}}^{x_{B}} F(x)h(x)dx = 0.$

Ceci vaut pour toute fonction $h$ de classe $\mathscr{C}^{\infty}$ sur $[x_{A},x_{B}]$ nulle en $x_{A}$ et en $x_{B}$. La fonction $F$ étant
continue sur $[x_{A},x_{B}]$ avec $x_{A} < x_{B}$, la question 4 (appliquée avec $a = x_{A}$, $b = x_{B}$ et $f = F$) affirme
que $F$ est identiquement nulle :

$\forall x \in [x_{A},x_{B}], \frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - \frac{d}{dx}\bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\bigr) = 0.$

C'est l'équation d'Euler-Lagrange. $\square$

**Commentaire du correcteur.** Question courte à condition d'avoir vu qu'elle est le branchement
de la partie I sur la partie II; sans cela, on ne sait pas quoi faire. Deux points de vigilance. Premier :
la partie I demande l'hypothèse « pour toute $h$ de classe $\mathscr{C}^{\infty}$ » alors que la partie II fournit l'égalité
pour toute $\eta$ de classe $\mathscr{C}^{2}$ ; l'inclusion $\mathscr{C}^{\infty} \subset \mathscr{C}^{2}$ va dans le bon sens, mais il faut l'écrire (l'inverse
serait faux). Second : la continuité de $F$ n'est pas gratuite, elle repose sur la régularité $\mathscr{C}^{2}$ de $f$ et
$\mathscr{C}^{2}$ de $z_{0}$ ; un candidat qui applique la question 4 sans vérifier la continuité applique un théorème
dont l'hypothèse principale n'est pas contrôlée. J'ajoute que le résultat est une condition nécessaire :
une solution de l'équation d'Euler-Lagrange n'est pas nécessairement un extremum, ce qui pèsera
sur l'interprétation des parties III à V.

**Question 10**

**Stratégie.** On pose $B(x) = f(x,z_{0},z_{0}^{\prime})-z_{0}^{\prime} \partial f/\partial z(x,z_{0},z_{0}^{\prime})$ et on dérive : c'est un calcul de dérivée
composée où les termes en $z_{0}^{\prime\prime}$ se détruisent, et où l'hypothèse $\partial f/\partial x = 0$ élimine le terme restant,
le facteur qui subsiste étant exactement l'équation d'Euler-Lagrange. Une fonction de dérivée nulle
sur un intervalle est constante : c'est la conclusion.

**Rédaction.** Supposons $\frac{\partial f}{\partial x}(x,y,z) = 0$ pour tout $(x,y,z) \in]x_{A},x_{B}[\times U \times V$ . Posons, pour $x \in$

$]x_{A},x_{B}[$,

$B(x) = f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x) \frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) = f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x)G(x).$

Dérivabilité. L'application $x \mapsto (x,z_{0}(x),z_{0}^{\prime}(x))$ est de classe $\mathscr{C}^{1}$ sur $]x_{A},x_{B}[$ ( $z_{0}$ est $\mathscr{C}^{2}$) et $f$ est
de classe $\mathscr{C}^{2}$, donc $\mathscr{C}^{1}$, sur $]x_{A},x_{B}[\times U \times V$ : par composition $x \mapsto f(x,z_{0}(x),z_{0}^{\prime}(x))$ est de classe
$\mathscr{C}^{1}$. De même $G$ est de classe $\mathscr{C}^{1}$ (question 8) et $z_{0}^{\prime}$ aussi. Donc $B$ est de classe $\mathscr{C}^{1}$ sur $]x_{A},x_{B}[$.
Calcul de $B^{\prime}$. La règle de la chaîne pour une fonction de trois variables composée avec $x \mapsto$
$(x,z_{0}(x),z_{0}^{\prime}(x))$ donne

$\frac{d}{dx}\Bigl[f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr)\Bigr] = \frac{\partial f}{\partial x}\bigl(x,z_{0},z_{0}^{\prime}\bigr)+z_{0}^{\prime}(x) \frac{\partial f}{\partial y}\bigl(x,z_{0},z_{0}^{\prime}\bigr) + z_{0}^{\prime\prime}(x) \frac{\partial f}{\partial z}\bigl(x,z_{0},z_{0}^{\prime}\bigr),$

$\{ =\}\{_{0} \}$

tandis que la dérivée d'un produit donne $\frac{d}{dx}\bigl[z_{0}^{\prime}(x)G(x)\bigr] = z_{0}^{\prime\prime}(x)G(x)+z_{0}^{\prime}(x)G^{\prime}(x)$. En soustrayant,

et puisque $G(x) = \frac{\partial f}{\partial z}(x,z_{0},z_{0}^{\prime})$, les termes en $z_{0}^{\prime\prime}$ se simplifient :

$B^{\prime}(x) = z_{0}^{\prime}(x)\bigl(\frac{\partial f}{\partial y}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - G^{\prime}(x)\bigr) = z_{0}^{\prime}(x)\bigl(\frac{\partial f}{\partial y}\bigl(x,z_{0},z_{0}^{\prime}\bigr) - \frac{d}{dx}\bigl(\frac{\partial f}{\partial z}\bigl(x,z_{0},z_{0}^{\prime}\bigr)\bigr)\bigr).$

D'après la question 9 (équation d'Euler-Lagrange, valable en particulier sur $]x_{A},x_{B}[$), la parenthèse
est nulle en tout point. Donc $B^{\prime} = 0$ sur $]x_{A},x_{B}[$.

Conclusion. $B$ est dérivable de dérivée nulle sur l'intervalle $]x_{A},x_{B}[$, donc $B$ y est constante : il
existe $C \in \mathbb{R}$ tel que

$\forall x \in]x_{A},x_{B}[, f\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) - z_{0}^{\prime}(x)\frac{\partial f}{\partial z}\bigl(x,z_{0}(x),z_{0}^{\prime}(x)\bigr) = C.$

C'est l'identité de Beltrami. $\square$

**Remarque.** Comme $B$ se prolonge par continuité à $[x_{A},x_{B}]$ (les fonctions en jeu sont continues
jusqu'aux bornes, cf. la remarque liminaire), l'identité vaut en fait sur le segment fermé. C'est sous
cette forme qu'elle sera utilisée aux questions 12 et 16.

**Commentaire du correcteur.** Calcul court, mais où l'on peut se noyer. Trois pièges. Le premier
est de confondre $\frac{d}{dx}$ (dérivée totale le long de la courbe) et $\frac{\partial}{\partial x}$ (dérivée partielle en la première
variable) : c'est toute la question, et une copie qui écrit $\frac{d}{dx}[f(x,z_{0},z_{0}^{\prime})] = \frac{\partial f}{\partial x}$ a tout perdu. Le
deuxième est d'oublier le terme $z_{0}^{\prime\prime} \partial f/\partial z$ dans la dérivée composée, sans lequel la simplification n'a
pas lieu. Le troisième est de conclure « dérivée nulle donc constante » sans dire que l'on travaille
sur un intervalle — inoffensif ici, mais la justification tient en trois mots et l'omettre laisse une faille
dans le raisonnement. Point de vigilance : signaler que la constante $C$ dépend de $z_{0}$ (et donc des
conditions au bord), ce qui la rendra calculable dans les parties suivantes.
## Partie III — Le chemin le plus court est la ligne droite !

**Question 11**
$\sqrt{1 + z^{2}}$
**Stratégie.** On identifie le lagrangien $f(x,y,z) =$ , on vérifie qu'il vérifie les hypothèses
de la partie II avec $U = V = \mathbb{R}$ et qu'il ne dépend pas explicitement de $x$ : l'identité de Beltrami
s'applique et se simplifie remarquablement en $\surd\frac{1}{1+y_{0}^{\prime2}} = C$. On en tire $y_{0}^{\prime2}$ constant, puis — et c'est

le point à ne pas bâcler — $y_{0}^{\prime}$ constant, par un argument de continuité (une fonction continue à
valeurs dans une paire $\{-k,k\}$ est constante).

$\sqrt{1 + z^{2}}$
**Rédaction.** Posons $f(x,y,z) =$ pour $(x,y,z) \in [x_{A},x_{B}] \times \mathbb{R} \times \mathbb{R}$, de sorte que $T(y) =$
$\int_{x_{A}}^{x_{B}} f(x,y(x),y^{\prime}(x))dx$ pour $y \in \mathscr{C}$.

Vérification des hypothèses. Les ensembles $U = \mathbb{R}$ et $V = \mathbb{R}$ sont des ouverts non vides de $\mathbb{R}$, et
l'ensemble $\mathscr{C}$ de la partie III coïncide avec celui de la partie II (les contraintes $y\surd($ et $y^{\prime}(x) \in V$
$\frac{x) \in U}{1 + z^{2}}$
y sont automatiquement satisfaites), avec $y_{0} = y_{A}$ et $y_{1} = y_{B}$. La fonction $z \mapsto$ est de classe
$\infty 2 \star \surd \infty \star$
$\mathscr{C}$ sur $\mathbb{R}$ (composée de $z \mapsto 1 + z$ , à valeurs dans $\mathbb{R}_{+}$, et de , de classe $\mathscr{C}$ sur $\mathbb{R}_{+}$), donc $f$
est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}^{3}$ ; en particulier elle est continue sur $[x_{A},x_{B}] \times U \times V$ et de classe $\mathscr{C}^{2}$ sur
$]x_{A},x_{B}[\times U \times V$ . Enfin $\frac{\partial f}{\partial x} = 0$ identiquement, puisque $f$ ne dépend pas de $x$. Toutes les hypothèses

de la question 10 sont réunies.
Identité de Beltrami. On a $\frac{\partial f}{\partial z}(x,y,z) = \surd_{\frac{z}{1 + z^{2}}}$, donc pour tout $x \in]x_{A},x_{B}[$ :

$f\bigl(x,y_{0},y_{0}^{\prime}\bigr)-y_{0}^{\prime}\frac{\partial f}{\partial z}\bigl(x,y_{0},y_{0}^{\prime}\bigr) = 0 -\sqrt{\surd 0}\frac{\prime 2}{0}_{\frac{y_{0}(x)}{1 + y^{\prime}(x)^{2}}} = \frac{(1 + y^{\prime} 2 \prime(x)^{2}}{\surd 0}_{\frac{0(x) ) - y_{0}}{1 + y^{\prime}(x)^{2}}} = \frac{1}{1 + y^{\prime}(x)^{2}}.$
$\sqrt{1 + y^{\prime}(x)^{2}}$

La question 10 fournit donc $C \in \mathbb{R}$ tel que

$\forall x \in]x_{A},x_{B}[, \frac{1}{1 + y^{\prime}(x)^{2}} = C.$
$\surd 0$

Le membre de gauche est strictement positif (et même $\leq 1$), donc $C \in]0,1]$, et l'on peut inverser :

$\forall x \in]x_{A},x_{B}[, 1 + y_{0}^{\prime}(x)^{2} = \frac{1}{C^{2}},$ c'est-à-dire $y_{0}^{\prime}(x)^{2} = \frac{1 - C^{2}}{C^{2}} =: k^{2}, k \geq 0.$

De $y_{0}^{\prime2}$ constant à $y_{0}^{\prime}$ constant. Pour tout $x \in]x_{A},x_{B}[$, $y_{0}^{\prime}(x) \in \{-k,k\}$. Si $k = 0$, alors $y_{0}^{\prime}$ est
nulle donc constante. Si $k > 0$ : $y_{0}^{\prime}$ est continue sur l'intervalle $]x_{A},x_{B}[$, donc d'après le théorème
des valeurs intermédiaires son image est un intervalle; cet intervalle est contenu dans $\{-k,k\}$, or les
seuls intervalles contenus dans une paire de réels distincts sont les singletons (un intervalle contenant
$-k$ et $k$ contiendrait $0$, qui n'est pas dans $\{-k,k\}$). Donc $y_{0}^{\prime}$ est constante sur $]x_{A},x_{B}[$, égale à un
certain $m \in \{-k,k\}$, et par continuité de $y_{0}^{\prime}$ sur $[x_{A},x_{B}]$, $y_{0}^{\prime} \equiv m$ sur $[x_{A},x_{B}]$.
Conclusion. $y_{0}^{\prime}$ est constante sur $[x_{A},x_{B}]$ : $y_{0}$ est une fonction affine. Les conditions $y_{0}(x_{A}) = y_{A}$
et $y_{0}(x_{B}) = y_{B}$ l'identifient complètement :

$\forall x \in [x_{A},x_{B}], y_{0}(x) = y_{A} + \frac{y_{B} - y_{A}}{x_{B} - x_{A}} (x - x_{A}),$

c'est-à-dire que le graphe de $y_{0}$ est le segment $[AB]$. $\square$

$y$
graphes concurrents $y \in \mathscr{C}$
$B$

$y_{0}$ affine

$A$

$x$
$x_{A} x_{B}$

**Figure 4** – Partie III. Parmi tous les graphes de classe $\mathscr{C}^{2}$ joignant $A$ à $B$ (en pointillés), l'équation
d'Euler-Lagrange ne laisse subsister qu'un seul candidat : le segment $[AB]$ (trait épais).

**Remarque** (l'extremum est bien un minimum)**.** La question 10 ne fournit qu'une condition nécessaire : elle dit que si $T$ admet un extremum, celui-ci est atteint en une fonction affine. On
peut vérifier directement que la fonction affine réalise le minimum de $L$, par l'inégalité de Cauchy-
Schwarz dans $\mathbb{R}^{2}$. Notons $\vec{u} = \frac{1}{\Vert AB\Vert}-\rightarrow (x_{B} - x_{A}, y_{B} - y_{A})$, qui est unitaire. Pour toute $g \in \mathscr{C}^{1}$ avec

$g\langle\left(1x,_{A}g)_{\prime}(=x)y),_{A}\vec{u}$, $\rangle g\leq(x\surd_{B \frac{) = y_{B}, l'in}{1 + g^{\prime}(x)^{2}}}$,édg'aolùitéendeinCtéagurcahnyt-S:chwarz appliquée aux vecteurs $(1,g^{\prime}(x))$ et $\vec{u}$ donne

$L(g) = \int_{x_{A}}^{x_{B}}\sqrt{1 + g^{\prime}(x)^{2}}dx \geq \int_{x_{A}}^{x_{B}}\langle(1,g^{\prime}(x)),\vec{u}\rangle dx = \frac{(x_{B} - x_{A}) + (y_{B} - y_{A})}{\Vert AB\Vert}^{2}--\rightarrow 2 = \Vert-A-\rightarrow B\Vert,$

avec égalité si et seulement si $(1,g^{\prime}(x))$ est positivement colinéaire à $\vec{u}$ pour tout $x$, c'est-à-dire si et
seulement si $g$ est la fonction affine trouvée. Le chemin le plus court est bien la ligne droite, et c'est
un minimum global.

**Commentaire du correcteur.** Question très rentable : elle ne demande que la question 10, qui
est écrite dans l'énoncé, et un calcul de trois lignes. Le piège que j'identifie est le passage « $y_{0}^{\prime2}$
constante $\Rightarrow y_{0}^{\prime}$ constante » : c'est faux sans argument de continuité (la fonction valant $-1$ sur $[0,1[$
et $1$ sur $[1,2]$ a un carré constant sans être constante, et c'est bien sa discontinuité qui le permet), et
c'est probablement là que se joue la différence entre les copies. Deuxième point de vigilance : vérifier
que le cadre de la partie II s'applique, c'est-à-dire exhiber $U$ et $V$ ouverts et non vides; un candidat
qui applique Beltrami sans un mot sur les hypothèses saute la seule difficulté conceptuelle. Enfin, il
est de bonne politique de signaler que l'énoncé ne démontre pas que le minimum existe : l'énoncé
suppose l'existence d'un extremum, et la démonstration est une analyse, pas une synthèse.
## Partie IV — Le chemin le plus rapide est la cycloïde

**Question 12**

**Stratégie.** Même mécanique qu'en partie III, avec le lagrangien $f(x,y,z) = \surd\frac{1+z^{2}}{y}$, défini pour

$y > 0$ : on prend $U = \mathbb{R}_{+}^{\star}$ et $V = \mathbb{R}_{-}^{\star}$ (imposés par les contraintes de $\mathscr{C}$), on vérifie $\partial f/\partial x = 0$ et
on calcule $f -z \partial f/\partial z$, qui se simplifie en $\sqrt{y}\surd\frac{1}{1+z^{2}}$. Il reste à inverser la relation obtenue, ce qui est

licite car cette quantité ne s'annule pas.

**Rédaction.** Posons, pour $(x,y,z) \in [x_{A},x_{B}] \times \mathbb{R}_{+}^{\star} \times \mathbb{R}_{-}^{\star}$,

$\sqrt{1 + z^{2}}\surd$
$f(x,y,z) = \frac{1 + z^{2}}{y} = \surd .$
$y$

Cadre. $U = \mathbb{R}_{+}^{\star}$ et $V = \mathbb{R}_{-}^{\star}$ sont deux ouverts non vides de $\mathbb{R}$, et $f$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}\times U \times V$
$\infty \surd$
(quotient et composée de fonctions $\mathscr{C}$ , le dénominateur $y$ ne s'annulant pas sur $U$). L'ensemble $\mathscr{C}$
de la partie IV est bien celui de la partie II pour ces ouverts, avec les conditions au bord $y(x_{A}) = y_{A}$
et $y(x_{B}) = y_{B}$. Enfin $f$ ne dépend pas de $x$, donc $\partial f/\partial x = 0$ sur $]x_{A},x_{B}[\times U \times V$ .

**Remarque** (une précision d'énoncé)**.** L'énoncé n'impose $y^{\prime}(x) < 0$ que pour $x \in]x_{A},x_{B}]$, alors que
le cadre de la partie II demande $y^{\prime}(x) \in V$ pour tout $x \in [x_{A},x_{B}]$. Par continuité de $y_{0}^{\prime}$, on a de toute
façon $y_{0}^{\prime}(x_{A}) \leq 0$; je traite le cas $y_{0}^{\prime}(x_{A}) < 0$, c'est-à-dire je lis la contrainte sur le segment fermé.
Si l'on tient à $y_{0}^{\prime}(x_{A}) = 0$, on applique ce qui suit sur $[x_{A} + \rho,x_{B}]$ pour tout $\rho > 0$ et l'on conclut
pcoaïrncciodnatnintusiutér uenn ifnatisearvnatll $\rho$ e c $\rightarrow$ om $0m^{+}$ u, nlancoonnvstidaentseonotbtéegnaulees)n.e dépendant pas de $\rho$ (deux constantes

Identité de Beltrami. On calcule, pour $y > 0$ et $z < 0$ :

$\frac{\partial f}{\partial z}(x,y,z) = \surd\frac{1}{y} \cdot \surd_{\frac{z}{1 + z^{2}}},$

puis

$f(x,y,z) - z\frac{\partial f}{\partial z}(x,y,z) = \sqrt{1 + z^{2}}\frac{1}{y} \bigl(\sqrt{y}- \surd_{\frac{z}{1 + z^{2}}}^{2}\bigr) = \surd \surd_{\frac{1}{1 + z^{2}}}.$

D'après la question 10 appliquée à l'extrémale $y_{0}$, il existe $C_{1} \in \mathbb{R}$ tel que

$\forall x \in]x_{A},x_{B}[, \sqrt{y_{0}(x)} \frac{1}{1 + y^{\prime}(x)^{2}} = C_{1}.$
$\surd 0$

Le membre de gauche est strictement positif (car $y_{0}(x) > 0$), donc $C_{1} > 0$. En élevant au carré et
en inversant (ce qui est licite puisque $C_{1} /= 0$) :

$\forall x \in]x_{A},x_{B}[, y_{0}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) = \frac{1}{C^{2}}_{1} =: C > 0.$

Enfin la fonction $x \mapsto y_{0}(x)(1 + y_{0}^{\prime}(x)^{2})$ est continue sur $[x_{A},x_{B}]$ ( $y_{0}$ est de classe $\mathscr{C}^{2}$), et elle est
constante égale à $C$ sur $]x_{A},x_{B}[$ : par passage à la limite en $x_{A}$ et en $x_{B}$, elle vaut encore $C$ en ces
points. Donc
$\forall x \in [x_{A},x_{B}], y_{0}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) = C$ avec $C > 0.$

$\square$

$\surd$
**Commentaire du correcteur.** Le calcul est le même qu'en question 11 à un facteur $1/ y$ près;
le seul vrai travail est de nommer les ouverts $U$ et $V$ et de vérifier que $f$ y est bien régulière — c'està-dire d'expliquer pourquoi l'énoncé impose $y > 0$ (le lagrangien n'est pas défini sinon) et $y^{\prime} < 0$
(contrainte de monotonie qui rend l'ouvert $V$ disponible et qui servira aux questions 14 et 15).
Deux points de vigilance : justifier $C > 0$, qui sera indispensable en question 14 (l'énoncé normalise
ensuite $C = 2$, ce qui n'aurait aucun sens si $C$ pouvait être négatif); et prolonger l'identité aux
bornes, l'énoncé demandant l'égalité sur le segment fermé alors que la question 10 ne la donne que
sur l'ouvert.

**Question 13**

**Stratégie.** Pure question de cours de première année, à trois temps : domaine de définition (annulation de $sin$), théorème de la bijection (continuité + stricte monotonie sur un intervalle) avec
calcul des limites aux bornes, puis dérivation de la bijection réciproque en un point où la dérivée ne
s'annule pas. Le calcul final se conduit joliment avec la relation $cotan^{\prime} = -(1 + cotan^{2})$.

**Rédaction.** Domaine de définition. $cotan(x) = \frac{cosx}{sinx}$ est définie si et seulement si $sinx /= 0$, c'està-dire si et seulement si $x \in/ \pi\mathbb{Z}$. Donc

$\mathcal{D}_{cotan} = \mathbb{R} \backslash \pi\mathbb{Z} = \bigcup_{k\in\mathbb{Z}}]k\pi,(k + 1)\pi[.$

Bijectivité sur $]0,\pi[$. Sur $]0,\pi[$, $sin$ ne s'annule pas, donc $cotan$ y est définie et de classe $\mathscr{C}^{\infty}$
(quotient de fonctions $\mathscr{C}^{\infty}$ à dénominateur non nul), de dérivée

$cotan^{\prime}(x) = \frac{-sin^{2} x - cos^{2} x}{sin^{2} x} = -\frac{1}{sin^{2} x} = -\bigl(1 + cotan^{2}(x)\bigr) < 0.$

Donc $cotan$ est continue et strictement décroissante sur l'intervalle $]0,\pi[$. Ses limites aux bornes
valent

$xl_{\rightarrow}im_{0^{+}} cotan(x) = +\infty \bigl(cosx \rightarrow 1 > 0, sinx \rightarrow 0^{+}\bigr), xl_{\rightarrow}im_{\pi^{-}} cotan(x) = -\infty \bigl(cosx \rightarrow -1 < 0, sinx \rightarrow 0^{+}\bigr).$

D'après le théorème de la bijection, $cotan$ réalise une bijection décroissante de $]0,\pi[$ sur l'intervalle
image $\bigr] \bigl[$
$lim_{-}cotan, lim_{+}cotan = \mathbb{R}.$
$\pi 0$
On note $arccotan : \mathbb{R} \rightarrow]0,\pi[$ sa bijection réciproque; elle est continue et strictement décroissante.
Dérivée de $arccotan$. Soit $t \in \mathbb{R}$ et $u = arccotan(t) \in]0,\pi[$. La fonction $cotan$ est dérivable en $u$
et $cotan^{\prime}(u) = -(1+cotan^{2} u) = -(1+t^{2}) /= 0$ : le théorème de dérivation de la bijection réciproque
s'applique en tout point $t$ de $\mathbb{R}$ (la dérivée de $cotan$ ne s'annule jamais), et

$\forall t \in \mathbb{R}, arccotan^{\prime}(t) = \frac{1}{cotan^{\prime} \bigl(arccotan(t)\bigr)} = \frac{-1}{1 + t^{2}}$

La fonction $arccotan$ est donc dérivable sur $\mathbb{R}$ tout entier (et même de classe $\mathscr{C}^{\infty}$, $cotan^{\prime}$ étant $\mathscr{C}^{\infty}$
et non nulle).

**Remarque.** On retiendra pour la suite la relation, valable pour tout $t \in \mathbb{R}$ : $sin^{2} \bigl(arccotan(t)\bigr) =$
$\frac{1}{1 + t^{2}}$. En effet, en posant $u = arccotan(t) \in]0,\pi[$, on a $cotanu = t$ et $1+ cotan^{2} u = \frac{sin^{2} u+cos^{2} u}{sin^{2} u} =$

$\frac{1}{sin^{2} u}$.

$\square$

$cotan(x)$

$2$

$\frac{x}{\pi}$
$\frac{\pi}{2}$
$-2$

**Figure 5** – Restriction de $cotan$ à $]0,\pi[$ : continue, strictement décroissante, de limites $+\infty$ en $0^{+}$
et $-\infty$ en $\pi^{-}$. C'est donc une bijection de $]0,\pi[$ sur $\mathbb{R}$, dont la réciproque $arccotan$ est décroissante
de $\mathbb{R}$ sur $]0,\pi[$. Noter que $cotan(x) < 0 \Leftarrow\Rightarrow x \in]\frac{\pi}{2},\pi[$ : c'est ce qui localisera $\theta$ dans $]\pi,2\pi[$ à la
question 14.

**Commentaire du correcteur.** Question « cadeau », qui doit être traitée intégralement et sans
faute : c'est du cours de MPSI appliqué à une fonction que le programme ne nomme pas. Trois
erreurs probables. Une : donner le domaine sous la forme $\mathbb{R}\backslash\{k\pi\}$ sans quantifier sur $k \in \mathbb{Z}$, ou pire
écrire $\mathbb{R} \backslash \{\frac{\pi}{2} + k\pi\}$ par réflexe conditionné par la tangente. Deux : annoncer que l'intervalle image
est $\mathbb{R}$ sans calculer les deux limites, alors que c'est exactement ce que le théorème de la bijection
demande de vérifier. Trois : au moment de dériver la réciproque, oublier de vérifier que $cotan^{\prime}$ ne
s'annule pas, ce qui est précisément ce qui justifie le « lorsque cela est possible » de l'énoncé — ici,
c'est possible partout, et il faut le dire. Point de vigilance : le signe de $arccotan^{\prime}$ doit être négatif,
cohérent avec la décroissance; un résultat en $+\frac{1}{1+t^{2}}$ est immédiatement détectable comme faux.

**Question 14**

**Stratégie.** Tout est déjà là : la question 12 avec $C = 2$ donne $y_{0} = \frac{2}{1+y_{0}^{\prime2}}$, et la relation $sin^{2}(arccotant) =$
$\frac{1}{1+t^{2}}$ de la question 13 transforme ce quotient en $2sin^{2}(\theta/2)$, que la formule de duplication $1-cos\theta =$
$2sin^{2}(\theta/2)$ convertit en $1 - cos\theta$.

**Rédaction.** Soit $x \in [x_{A},x_{B}]$. D'après la question 12 avec $C = 2$, et puisque $1 + y_{0}^{\prime}(x)^{2} \geq 1 > 0$,

$y_{0}(x) = \frac{2}{1 + y^{\prime}(x)^{2}}.$

$0$
Plaorseomnsar $u$ q $($ u $x$ e$)$ d $=$ e $a$ l $r$ a $cc$ q $o$ u $t$ e $a$ s $n$ ti $\bigl($ o $yn_{0}^{\prime}($ 1 $x$ 3$)$, $\bigr) \in]0,\pi[$, de sorte que $\theta(x) = 2u(x)$ et $cotan\bigl(u(x)\bigr) = y_{0}^{\prime}(x)$. D'après

$sin^{2} \bigl(u(x)\bigr) = \frac{1}{1 + cotan^{2}(u(x))} = \frac{1}{1 + y^{\prime}(x)^{2}}_{0},$

d'où $y_{0}(x) = 2sin^{2} \bigl(u(x)\bigr) = 2sin^{2}\bigl(\frac{\theta(x)}{2}\bigr) = 1 - cos\bigl(\theta(x)\bigr),$

la dernière égalité étant la formule de duplication $cos(2a) = 1 - 2sin^{2} a$ appliquée à $a = \theta(x)/2$.
Donc $\forall x \in [x_{A},x_{B}], y_{0}(x) = 1 - cos\bigl(\theta(x)\bigr).$

$\square$

**Remarque** (localisation de $\theta$)**.** Pour $x \in]x_{A},x_{B}]$ on a $y_{0}^{\prime}(x) < 0$, donc $cotan(u(x)) < 0$ avec $u(x) \in$
$]0,\pi[$, ce qui impose $u(x) \in]\frac{\pi}{2},\pi[$, c'est-à-dire $\theta(x) \in]\pi,2\pi[$. La trajectoire décrite à la question 15
est donc la branche descendante de l'arche de cycloïde, ce qui est cohérent avec $y_{0}$ strictement
décroissante.

**Commentaire du correcteur.** Question de calcul, courte, à condition d'avoir préparé la relation
$sin^{2}(arccotant) = \frac{1}{1+t^{2}}$ à la question 13 — si on ne l'a pas dégagée, on tourne en rond. L'erreur
probable est un faux pas trigonométrique : écrire $1 - cos\theta = 2cos^{2}(\theta/2)$ au lieu de $2sin^{2}(\theta/2)$,
ou perdre le facteur $2$. Point de vigilance : préciser que $\theta(x)/2 = u(x) \in]0,\pi[$, ce qui garantit
$sin(u(x)) /= 0$ et rend licite le calcul de $sin^{2}(u(x))$ à partir de $1 + cotan^{2}$ ; et la remarque ci-dessus,
qui localise $\theta$ dans $]\pi,2\pi[$, montre qu'on a compris quelle portion de cycloïde on décrit.

**Question 15**

à **St** m **ra** o **t** n **é** t **g** re **ie** r**.** $\theta_{\prime}$ O $y$ n $=$ veu $1$ t. $\frac{d}{dx}$ On $\bigl[\theta$ o$-$ bt $s$ i $i$ e $n$ n $\theta$ t $\bigr]\theta=_{\prime}$ e $1$ n. Odrér $\theta i^{\prime}$ v $($ a $1$ n$-$ t $\theta cos=\theta)2=ar\theta c^{\prime}cyo_{0}ta$ d $n$' $($ a $yp_{\prime}$ r$)$ ès(qlaueqsuteiostnio1n31),4e:ttolautrreelavtieionnt

$0 0$
manquante entre $y_{0}$, $y_{0}^{\prime}$ et $y_{0}^{\prime\prime}$ s'obtient en dérivant l'identité de la question 12 — c'est le seul point
d'astuce, et il est naturel : une relation conservée se dérive.

**Rédaction.** Dérivabilité de $\theta$. $y_{0}$ est de classe $\mathscr{C}^{2}$ sur $[x_{A},x_{B}]$, donc $y_{0}^{\prime}$ est de classe $\mathscr{C}^{1}$ ; et
$arccotan$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$ (question 13). Par composition, $\theta = 2arccotan(y_{0}^{\prime})$ est de classe $\mathscr{C}^{1}$
sur $[x_{A},x_{B}]$, et
$\theta^{\prime}(x) = 2y_{0}^{\prime\prime}(x) arccotan^{\prime} \bigl(y_{0}^{\prime}(x)\bigr) = \frac{-2y_{0}(x)}{1 + y^{\prime}(x)^{2}}_{0}^{\prime\prime}.$ (2)

Dérivation de l'identité de la question 12. La fonction $x \mapsto y_{0}(x)(1 + y_{0}^{\prime}(x)^{2})$ est constante égale
à $2$ sur $[x_{A},x_{B}]$ et dérivable ( $y_{0}$ de classe $\mathscr{C}^{2}$); sa dérivée est donc nulle :

$\forall x \in [x_{A},x_{B}], y_{0}^{\prime}(x)\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) + y_{0}(x) \cdot 2y_{0}^{\prime}(x)y_{0}^{\prime\prime}(x) = 0,$

soit $y_{0}^{\prime}(x)\Bigl[\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr) + 2y_{0}(x)y_{0}^{\prime\prime}(x)\Bigr] = 0.$

Pour $x \in]x_{A},x_{B}]$, $y_{0}^{\prime}(x) < 0$ donc $y_{0}^{\prime}(x) /= 0$, et l'on peut simplifier :

$\forall x \in]x_{A},x_{B}], 2y_{0}(x)y_{0}^{\prime\prime}(x) = -\bigl(1 + y_{0}^{\prime}(x)^{2}\bigr),$ d'où $\frac{-2y_{0}(x)}{1 + y^{\prime}(x)^{2}}_{0}^{\prime\prime} = \frac{1}{y_{0}(x)},$

la division par $y_{0}(x)$ étant licite car $y_{0}(x) > 0$. En comparant avec $(2)$ :

$\forall x \in]x_{A},x_{B}], \theta^{\prime}(x) = \frac{1}{y_{0}(x)},$ c'est-à-dire $\theta^{\prime}(x)y_{0}(x) = 1.$

$\mathscr{C}_{1}$ Ient,tépgorautrio $x$ n $\in$. P$]x$ oso$,$ n $x$ s $]\Lambda$, $($ e $x$ n$)$ u $=$ til $\theta$ i $($ s $x$ an$)$ t$-$ la $si$ q $n$ u $\bigl($ e $\theta$ s $($ t $x$ io$)\bigr)$ n$-$ 14 $x$:pour $x \in [x_{A},x_{B}]$. La fonction $\Lambda$ est de classe

$A B$

$\Lambda^{\prime}(x) = \theta^{\prime}(x)\bigl(1 - cos\theta(x)\bigr) - 1 = \theta^{\prime}(x)y_{0}(x) - 1 = 0.$

Donc $\Lambda$ est constante sur l'intervalle $]x_{A},x_{B}]$; étant continue sur $[x_{A},x_{B}]$, elle est constante sur
$[x_{A},x_{B}]$ tout entier (passage à la limite en $x_{A}^{+}$). En notant $-c$ cette constante, on obtient

$\exists c \in \mathbb{R}, \forall x \in [x_{A},x_{B}], x = \theta(x) - sin\bigl(\theta(x)\bigr) + c.$

Ainsi la courbe cherchée est paramétrée par $\theta \mapsto \bigl(\theta - sin\theta + c, 1 - cos\theta\bigr)$ : c'est une cycloïde. $\square$

$y$

$\theta \in]0,\pi[$ **: branche montante** $\theta \in]\pi,2\pi[$
$2$
$M$

$x$
$\pi 2\pi$

**Figure 6** – Une arche de cycloïde $\theta \mapsto (\theta - sin\theta + c, 1 - cos\theta)$ (ici $c = 0$), décrite par un point $M$
du bord d'une roue de rayon $1$ roulant sans glisser. La contrainte $y_{0}^{\prime} < 0$ de l'énoncé sélectionne la
**branche descendante** $\theta \in]\pi,2\pi[$ (trait épais), conformément à la remarque de la question 14.

**Commentaire du correcteur.** C'est la question la plus exigeante de la partie IV, parce qu'elle
n'est pas guidée : rien n'indique qu'il faut dériver l'identité de la question 12. Le réflexe à avoir est
celui-ci : on cherche une information sur $y_{0}^{\prime\prime}$ et la seule relation disponible est celle de la question 12;
on la dérive. Pièges. Un : simplifier par $y_{0}^{\prime}(x)$ sans dire pourquoi c'est non nul — l'hypothèse $y^{\prime} < 0$
sur $]x_{A},x_{B}]$ de l'énoncé n'est pas décorative, elle sert exactement ici (et c'est aussi pour cela que la
conclusion est d'abord établie sur $]x_{A},x_{B}]$, puis étendue par continuité). Deux : oublier le facteur $2$
dans $\theta = 2arccotan(y_{0}^{\prime})$, ou le signe de $arccotan^{\prime}$. Trois : conclure « $\Lambda^{\prime} = 0$ donc $\Lambda$ constante » sur
un ensemble qui ne serait pas un intervalle. Point de vigilance : la constante d'intégration $c$ n'est pas
déterminée par les données de l'énoncé — elle l'est, avec $C$, par les conditions au bord $y_{0}(x_{A}) = y_{A}$
et $y_{0}(x_{B}) = y_{B}$ ; le sujet a normalisé $C = 2$ « pour simplifier », ce qui revient à fixer le rayon de la
roue.

$\sqrt{(1 + y^{\prime2})/y}$
**Remarque** (cohérence physique)**.** Le modèle fourni par l'énoncé, $T(y) = \int dx$, est
$\surd$
celui du temps de parcours d'un point pesant partant sans vitesse initiale, la vitesse valant $2g \delta$
où $\delta$ est la dénivellation parcourue; l'énoncé n'en demande pas la justification (« les lois de la
mécanique montrent que »). Le résultat, lui, est le fameux théorème de Jean Bernoulli (1696) : la
brachistochrone est un arc de cycloïde, et non le segment $[AB]$ — la partie III et la partie IV donnent
donc bien deux réponses différentes à deux questions différentes.

## Partie V — Une application à une structure optimale : la caténoïde

**Question 16**
$\sqrt{1 + z^{2}}$
**Stratégie.** Troisième et dernière ap $\surd$ plication de l'identité de Beltrami, avec $f(x,y,z) = 2\pi y$ .
Le calcul de $f-z \partial f/\partial z$ donne $2\pi y/ 1 + z^{2}$. La seule finesse est de justifier que la constante obtenue
est non nulle, ce qui se lit sur la condition au bord $y_{0}(0) = 1$.

$\sqrt{1 + z^{2}}$
**Rédaction.** Posons $f(x,y,z) = 2\pi y$ pour $(x,y,z) \in [0,1] \times \mathbb{R} \times \mathbb{R}$, de sorte que $T(y) =$
$\int_{0}^{1} f(x,y(x),y^{\prime}(x))dx$.

Cadre. $U = V = \mathbb{R}\surd$ sont ouverts et non vides; $f$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}^{3}$ (produit de $y$ et de
la composée $\mathscr{C}^{\infty} z \mapsto 1 + z^{2}$) donc en particulier continue sur $[0,1] \times U \times V$ et de classe $\mathscr{C}^{2}$ sur
$]0,1[\times U \times V$ ; enfin $\partial f/\partial x = 0$, $f$ ne dépendant pas de $x$. L'ensemble $\mathscr{C}$ de la partie V est celui de
la partie II avec $x_{A} = 0$, $x_{B} = 1$, $y_{0} = y_{1} = 1$.
Identité de Beltrami. On a $\frac{\partial f}{\partial z}(x,y,z) = 2\pi y \surd_{\frac{z}{1 + z^{2}}}$, donc

$f(x,y,z) - z\frac{\partial f}{\partial z}(x,y,z) = 2\pi y \bigl(\sqrt{1 + z^{2}} - \surd_{\frac{z}{1 + z^{2}}}^{2}\bigr) = \surd_{\frac{2\pi y}{1 + z^{2}}}.$

La question 10 fournit donc une constante $K \in \mathbb{R}$ telle que

$\forall x \in]0,1[, \frac{2\pi y_{0}(x)}{1 + y^{\prime}(x)^{2}} = K,$
$\surd 0$

et par continuité de $x \mapsto y_{0}(x)/ 0$ sur $[0,1]$, cette égalité s'étend à $[0,1]$. Posons $k = \frac{K}{2\pi}$,
$\sqrt{1 + y^{\prime}(x)^{2}}$
de sorte que
$\forall x \in [0,1], \frac{y_{0}(x)}{1 + y^{\prime}(x)^{2}} = k.$ (3)
$\surd 0$

Non-nullité de $k$. En évaluant $(3)$ en $x = 0$ et en utilisant $y_{0}(0) = 1$ :

$k = \frac{1}{1 + y^{\prime}(0)^{2}} > 0.$
$\surd 0$

$E_{2}$ n $\bigl($ part $i_{\prime}$ culi $e_{2}$ r $\bigr) k /= 0$ : on peut poser $c = \frac{1}{k} /= 0$. En élevant $(3)$ au carré, il vient $y_{0}(x)^{2} =$

$k 1 + y_{0}(x)$ , c'est-à-dire

$\exists c \in \mathbb{R}^{\star}, \forall x \in [0,1], 1 + y_{0}^{\prime}(x)^{2} = c^{2} y_{0}(x)^{2}.$

$\square$

$y$
profil du film de savon
$y = y_{0}(x)$

$1c$

$x$

cercle $x = 0$ cercle $x = 1$

**Figure 7** – Partie V. Le film de savon s'appuie sur deux cercles de rayon $1$ situés dans les plans
u $x$ n $=$ e c $0$ haeîtn $x$ ett $=$ e $y1_{0}$. $($ S $x$ o$)$ n $=$ p $\frac{1}{c}$ ro $c$ fi $h$ l $\bigl(yc^{0}(x$ m$-$ in $\frac{1}{2}$ im$)\bigr)$ i,sedol'natirlea $2$ s $\pi$ ur $\int_{0}^{1}$ fac $y$ e $\surd$ de $1 +$ rév $yo^{\prime2}$ lu $d$ t $x$ io:nlsa'aqpupeesltlieonun1e8cmatoénntorïedeq.ue c'est

**Commentaire du correcteur.** Question jumelle des questions 11 et 12 : après deux répétitions,
le calcul doit être automatique. Deux pièges tout de même. Le premier : justifier $c /= 0$, ce que
l'énoncé demande explicitement (« il existe un réel $c$ non nul ») et qui n'est vrai que grâce à la
condition au $y_{0}(0) = 1$; sans elle, $k = 0$ donnerait $y_{0} \equiv 0$. Le second : le passage au carré.
$\frac{bord}{1 + y^{\prime2}} 2 2 \prime_{2}$
De $y_{0} = k\surd 0$ on tire $y_{0} = k (1 + y_{0} )$ sans difficulté, mais la réciproque exige de connaître le
signe de $y_{0}$ — inutile ici puisque l'énoncé ne demande que le sens direct, mais il faudra y revenir en
question 18. Point de vigilance : ne pas oublier le facteur $2\pi$ dans le lagrangien (il ne change rien, la
constante l'absorbe, mais l'écrire montre qu'on n'a pas modifié la fonctionnelle).

**Question 17**

**Stratégie.** Rigoureusement la même trame qu'à la question 13, sur une fonction cette fois-ci strictement croissante : monotonie stricte par le signe de $sh$, limites aux bornes de $\mathbb{R}_{+}$, théorème de la
bijection, puis dérivation de la réciproque en excluant le point où $ch^{\prime}$ s'annule — ici $x = 0$, ce qui
explique le « lorsque cela est possible ».

**Rédaction.** Bijectivité. La fonction $ch$ est de classe $\mathscr{C}^{\infty}$ sur $\mathbb{R}$, de dérivée $ch^{\prime} = sh$. Or $sh(x) =$
$\frac{e^{x}-e^{-x}}{2} > 0$ pour $x > 0$ (car $e^{x} > 1 > e^{-x}$), et $sh(0) = 0$. Donc $ch$ est continue sur $\mathbb{R}_{+}$, strictement
croissante sur $\mathbb{R}_{+}$ (sa dérivée y est positive et ne s'annule qu'en un point). De plus $ch(0) = 1$ et

$x_{\rightarrow}lim_{+\infty}ch(x) =_{x\rightarrow}lim_{+\infty} \frac{e^{x} + e^{-x}}{2} = +\infty.$

D'après le théorème de la bijection, la restriction de $ch$ à $\mathbb{R}_{+}$ réalise une bijection strictement
ccroonitsisnauneteetdsetr $\mathbb{R}$ i $c_{+}$ tesmuren $[$ t $ch$ c $($ r $0$ o$)$ is$,$ s $+$ a $\infty$ nte $[$. $= [1,+\infty[$. On note $argch : [1,+\infty[\rightarrow \mathbb{R}_{+}$ sa réciproque; elle est

Dérivée. Soit $t \in]1,+\infty[$ et $u = argch(t) \in]0,+\infty[$ (car $argch$ est strictement croissante et
$argch(1) = 0$). Alors $ch$ est dérivable en $u$ et $ch^{\prime}(u) = sh(u) > 0$ : le théorème de dérivation de la
réciproque s'applique et
$argch^{\prime}(t) = \frac{1}{sh\bigl(argch(t)\bigr)}.$

$2 2 2 2 2 \sqrt{t^{2} - 1}$
Or $ch -sh = 1$ donne $sh(u) = ch(u) - 1 = t - 1$, et $sh(u) > 0$, donc $sh(u) =$ . Ainsi

$\forall t \in]1,+\infty[, argch^{\prime}(t) = \surd_{\frac{1}{t^{2} - 1}}$

En $t = 1$, ce calcul est impossible : $ch^{\prime}(0) = sh(0) = 0$, et le théorème de dérivation de la réciproque
nqdue'aaxsn'eadp $y$ p $t=$ l $\rightarrow$ iq $x$ u $1$ e $d^{+}$ epal(asla.tDacnoeguferanbittee, d $a$ he $r$ o $g$ r $ac$ i $rh$ z $g$ o $c$ nn $h$'teasylteppdraeéss $c$ ed $h$ nétereinvua $0$ nb)e.ledeenm $1$ i-,tpanugiseqnutee $\frac{argch(t)-argch(1)}{t-1}$ verticale, image $=p^{\frac{argch(t)}{t-1}}$ ar la sy $\rightarrow$ mé $+$ tr $\infty\square$ ie

**Remarque.** Les fonctions hyperboliques réciproques sont hors programme en MPSI/MPI : c'est
précisément pourquoi l'énoncé fait construire $argch$ ici, comme $\surd$ il a fait construire $arccotan$ à la
question 13. Il serait donc maladroit d'écrire « $argch(t) = ln(t + t^{2} - 1)$, c'est du cours » : ce n'en
est pas. On peut en revanche démontrer cette ex $\surd$ pression en résolvant $ch\surd$ comme une équation
$u u 2 \frac{(u) = t}{t^{2} - 1}$
du second degré en $e$ , ce qui $\surd$ d $= t + t - 1$ (la racine $t - \leq 1$ correspondant à
$u \leq 0$), soit $argch(t) = ln\bigl(t + \frac{onne e}{t^{2} - 1}\bigr)$; on retrouve alors la dérivée par un calcul direct.

**Commentaire du correcteur.** Deuxième question de cours du sujet, à ne manquer sous aucun
prétexte. Le point qui distingue les copies est le traitement du bord $t = 1$ : l'énoncé prend s $\surd$ oin d'écrire
« lorsque cela est possible », signe qu'il attend une discussion. Répondre « $argch^{\prime}(t) = 1/ t^{2} - 1$ sur
$[1,+\infty[$ » est une faute (la formule n'a pas de sens en $1$); répondre « sur $]1,+\infty[$ » sans expliquer
pourquoi $1$ est exclu répond à moitié. Autre piège : justifier la stricte croissance de $ch$ sur $\mathbb{R}_{+}$ par
« $sh > 0$ sur $\mathbb{R}_{+}$ », ce qui est faux en $0$; la formulation correcte est que $sh \geq 0$ sur $\mathbb{R}_{+}$ et ne
s'annule qu'en un point isolé, ou plus simplement qu'on travaille avec $sh > 0$ sur $\mathbb{R}_{+}^{\star}$ et que la stricte
croissance sur $\mathbb{R}_{+}$ s'en déduit par continuité.

**Question 18**

**Stratégie.** L'éq $y_{0}^{\prime2} = c^{2}y_{0}^{2}$ est du premier ordre non linéaire; avec $y_{0}^{\prime} > 0$ on peut extraire
$\prime \frac{uation 1+}{c^{2}y^{2} - 1}$
la racine : $y_{0} = \surd 0$ , ce qui sépare les variables. Plutôt que d'invoquer une « séparation des
vqaureia $x$ ble $\mapsto$ s » $a$, $r$ o $g$ n $ch$ re $\bigl($ c $c$ o $y$ nn $($ a $x$ î$)$ t $\bigr)$ dairepcotuemr ednétriuvnéee d $c$.érUivnéee :plraimqiuteivsteioent 1u7nae éintéveprosisoéne pdoounrnqenute l $y$'o.nIrlemfaaurtqauue
$0 0$
préalable fixer le signe de $c$ et établir $cy_{0} > 1$, faute de quoi $argch$ n'est pas applicable. Avertissement
de lecture : les deux hypothèses ajoutées par l'énoncé sont incompatibles avec les conditions au bord
$y_{0}(0) = y_{0}(1) = 1$; on les lit donc comme locales, valables sur un sous-intervalle $J \subset [0,1]$, et c'est
sur $J$ que se conduisent les étapes 1 et 2 ci-dessous. La justification complète de cette lecture, ainsi
que le prolongement à $[0,1]$, figurent dans la remarque qui clôt la question.

**Rédaction.** Étape 0 : normalisation du signe de $c$ et localisation. La relation de la question 16 ne
fait intervenir que $c^{2}$ : quitte à remplacer $c$ par $-c$, on suppose $c > 0$. En évaluant cette relation en
$x = 0$ (où $y_{0}(0) = 1$) on obtient $c^{2} = 1 + y_{0}^{\prime}(0)^{2} \geq 1$; et l'hypothèse $c^{2}y_{0}(x)^{2} > 1$ en $x = 0$ donne
$c^{2} > 1$, donc $c > 1$. La fonction $x \mapsto cy_{0}(x)$ est continue sur $[0,1]$, ne prend jamais une valeur de
$[$ p$-$ eu $1,$ t $1$ p$]$ a(scacrha $\vert c$ n $yg_{0}$ e $\vert$ r $>$ de $1$)sigetnevasuatns $c$ t $>$ ra $1$ veernse $x$ r $[=-10,$; $1$ d$]$,'adpornècs le théorème des valeurs intermédiaires elle ne

$\forall x \in [0,1], cy_{0}(x) > 1.$

Étape 1 : intégration. D'après la question 16, $y_{0}^{\prime}(x)^{2} = c^{2}y_{0}(x)^{2} -1 > 0$, et comme $y_{0}^{\prime}(x) > 0$ par
hypothèse : $\sqrt{c^{2}y_{0}(x)^{2} - 1}$
$\forall x \in [0,1], y_{0}^{\prime}(x) = .$

iPnotseorvnasll $\Psi$ e $($ s $x$ u$)$ r $=$ leq $a$ u $r$ e $g$ l $cahr\bigl(gcchy^{0}$ e $($ s $x$ t$)\bigr)$ d.érLivaafbolnec(tqiounest $x$ io $\mapsto$ n 1 $c$ 7 $y)^{0}$: $(x\Psi)$ eessttddéerivcalabslsees $\mathscr{C}$ u $r^{1}[0$ à$,1$ va$]$ leeturs dans $]1,+\infty[$,

$\Psi (x) = \frac{\prime}{\surd}_{\frac{cy_{0}(x)}{c^{2}y_{0}(x)^{2} - 1}} = \frac{cy_{0}(x)}{y^{\prime}(x)} = c.$
$\prime \prime$

$0$

Donc $\Psi(x) - cx$ est de dérivée nulle sur l'intervalle $[0,1]$ : il existe $K \in \mathbb{R}$ tel que $\Psi(x) = cx + K$
pour tout $x \in [0,1]$. En appliquant $ch$ (qui est la réciproque de $argch$ sur $\mathbb{R}_{+}$, et $\Psi(x) \geq 0$) :

$cy_{0}(x) = ch(cx + K),$ c'est-à-dire $\forall x \in [0,1], y_{0}(x) = \frac{1}{c} ch\bigl(cx + K\bigr),$

où $K$ est la constante d'intégration. Réciproquement, toute fonction de cette forme vérifie bien
$1 + y_{0}^{\prime2} = sh^{2}(cx + K) + 1 = ch^{2}(cx + K) = c^{2}y_{0}^{2}$, en vertu de $ch^{2} -sh^{2} = 1$ : la famille obtenue est
exactement l'ensemble des solutions de l'équation différentielle.
Étape 2 : détermination des constantes par les conditions au bord. Les contraintes $y_{0}(0) = y_{0}(1) =$
$1$ injiemcptiovseensutr $ch\mathbb{R}(_{+}K$,$)$ l'é $=$ ga $c$ liteét $cchh\left(ac)+=Kc)h(=b)c$ é,qduoivnacu $c$ t $h$ à $(Kb)==\pm cah$; $(c$ ic $+$ i $cK+)$. $K$ La $=$ fo $K$ ncetsiotnex $c$ c $h$ luét(a $c$ n $>$ t p $1$ ai$/=$ re $0$ e)t,

donc $c + K = -K$, soit $K = -\frac{c}{2}$, et

$\forall x \in [0,1], y_{0}(x) = \frac{1}{c} ch\bigl(c\bigl(x - \frac{1}{2}\bigr)\bigr),$ avec $ch\Bigl(\frac{c}{2}\Bigr) = c.$

Le profil du film de savon est donc une **chaînette**, symétrique par rapport au plan médian $x = \frac{1}{2}$,
et la surface de révolution qu'elle engendre est la caténoïde.

Étape 3 : existence de la constante $c$. L'équation $ch(c/2) = c$ s'écrit, en posant $u = c/2 > 0$ :
$ch(u) = 2u$. Posons $G(u) = ch(u) - 2u$ sur $\mathbb{R}_{+}$. Alors $G$ est de classe $\mathscr{C}^{\infty}$, $G^{\prime\prime} = ch > 0$ donc $G$
est strictement convexe : $G$ s'annule au plus deux fois. Par ailleurs $G(1/2) = ch(1/2) - 1 > 0$ (car
$ch(t) > 1$ pour $t /= 0$), $G(ln2) = \frac{5}{4}-2ln2 < 0$ — en effet $e < 3$ donne $e^{5} < 3^{5} = 243 < 256 = 2^{8}$, donc
L $ue^{5}e^{/8}\in$ th $<]$ é $l$ o $n2$ r, $2$ èd$,$ m $+$ oen $\infty$ cd $[$ e $l$, $n$ sd $2$ v'ao $>$ lùe $u^{\frac{5}{8}}$ dr,esduoixnntvcear $2$ lme $l$ u $n$ érd $2$ sia $>$ piro $e^{\frac{5}{4}}$ sss—ibfolueesrtn $cG$ it $=(u$ d$)$ o $2$ n $u\rightarrow$ c $>+$ **ex** $\infty1$ **a**: **c** q **t** du **e** ea **m** unx **e** d **n** c $u$ a **t** t $\rightarrow$ é **d** n **e** o $+$ **u** ïd $\infty$ **x** ess(ocsl'ruaotpiisopsnuasinecn $u$ e $t_{1}$ ss $\in$ cuor$]$ m $\frac{1}{2}$ l$,$ pe $l$ sa $n$ rd $2$ ée $[$ euse)xt.

$2$
cercles (physiquement, seule celle de plus petite aire est stable).

**Remarque** (incohérence de l'énoncé, et lecture correcte de la question)**.** L'hypothèse supplémentaire
« pour tout $x \in [0,1]$, $y_{0}^{\prime}(x) > 0$ » est **incompatible** avec les conditions au bord $y_{0}(0) = y_{0}(1) = 1$ :
une fonction dérivable de dérivée strictement positive sur $[0,1]$ y est strictement croissante, donc
vérifie $y_{0}(0) < y_{0}(1)$, ce qui contredit $y_{0}(0) = y_{0}(1)$. De même, l'hypothèse $c^{2}y_{0}(x)^{2} > 1$ pour tout
$x \in [0,1]$ est incompatible avec le résultat, puisque $c^{2}y_{0}(x)^{2} = ch^{2} \bigl(c(x - \frac{1}{2})\bigr)$ vaut $1$ en $x = \frac{1}{2}$.

Je signale donc le point et j'explique l'initiative prise : je lis les deux hypothèses comme locales,
c'est-à-dire valables sur un sous-intervalle $[\lambda,\mu] \subset [0,1]$ sur lequel $y_{0}^{\prime} > 0$ et $cy_{0} > 1$ (par exemple
$[\frac{1}{2} +\rho,1]$). Le calcul de l'étape 1 y est valable mot pour mot et donne $y_{0}(x) = \frac{1}{c} ch(cx+K)$ sur $[\lambda,\mu]$;
comme les deux membres sont des fonctions de classe $\mathscr{C}^{2}$ sur $[0,1]$ solutions de la même équation,
et comme le raisonnement symétrique s'applique là où $y_{0}^{\prime} < 0$ (en remplaçant $argch$ par $-argch$),
on obtient l'expression sur $[0,1]$ tout entier. L'étape 2 n'utilise, elle, que les conditions au bord, et
fournit la réponse attendue.
Cette incohérence n'est d'ailleurs pas fortuite : la caténoïde doit être symétrique et présenter un
col en $x = \frac{1}{2}$, où $y_{0}^{\prime}$ s'annule. C'est le prix à payer pour une hypothèse ajoutée « pour simplifier »
l'extraction de la racine carrée.

$\square$

$u \mapsto ch(u)$
$u \mapsto 2u$

$1$
$\frac{u}{u_{1} u_{2}}$

**Figure 8** – Détermination de la constante $c = 2u$ : l'équation $ch(u) = 2u$ possède exactement deux
solutions $u_{1} < ln2 < u_{2}$, par stricte convexité de $u \mapsto ch(u) - 2u$ et changements de signe. Il existe
donc deux caténoïdes s'appuyant sur les deux cercles.

**Commentaire du correcteur.** Dernière question, la plus difficile, et celle où une copie se distingue vraiment. Trois niveaux de réponse. Niveau 1 : reconnaître que la question 17 n'a pas été posée
par hasard et écrire $\frac{d}{dx} argch(cy_{0}) = c$; c'est l'essentiel de la question, et cela suppose d'avoir vérifié
$cy_{0} > 1$ (sinon $argch$ n'est pas dérivable, voire pas définie). Niveau 2 : utiliser les deux conditions
au bord pour obtenir $K = -c/2$ et l'équation $ch(c/2) = c$; le sujet dit « dépendant éventuellement
d'une constante d'intégration », donc l'étape 1 suffit à répondre, mais l'étape 2 est un bonus naturel.
Niveau 3 : signaler l'incompatibilité des hypothèses avec les conditions au bord, puis poursuivre
en explicitant la lecture retenue. Signaler et poursuivre est toujours mieux que se bloquer ou faire
semblant de ne rien voir. Piège annexe : oublier de fixer le signe de $c$; l'énoncé n'en dit rien, et sans
la normalisation $c > 0$ on ne peut ni écrire $cy_{0} > 1$ ni identifier $argch$.
## Bilan méthodologique

— **Le sujet en une phrase.** Une fonction plateau $\mathscr{C}^{\infty}$ (partie I) permet de « tester » une
fonction continue en tout point; une perturbation $z_{0}+\epsilon\eta$ ramène l'optimisation d'une intégrale
à l'annulation d'une dérivée en un point (partie II); les trois applications ne sont que le calcul
de $f - z \partial_{z}f$ pour trois lagrangiens.
— **Le geste à retenir.** Trois fois de suite (questions 11, 12, 16), la quantité de Beltrami $f -$
$\sqrt{1 + z^{2}}$
$z \partial f/\partial z$ se simplifie parce que le lagrangien est de la forme $g(y)$ : on obtient $\surd_{\frac{g(y)}{1 + z^{2}}}$.

C'est une reconnaissance de forme qui fait gagner beaucoup de temps le jour J.
— **Les deux relectures d'énoncé.** La régularité de $f$ jusqu'au bord (partie II) et l'hypothèse
$y_{0}^{\prime} > 0$ sur $[0,1]$ (question 18) méritent toutes deux une phrase sur la copie : signaler un tel
point puis poursuivre, c'est montrer qu'on lit un énoncé au lieu de le subir.
— **Les théorèmes réellement mobilisés.** Croissances comparées; fonction continue positive
d'intégrale nulle; Bolzano-Weierstrass; image continue d'un compact; régularité d'une intégrale à paramètre (domination sur tout segment); condition nécessaire d'extremum local
en un point intérieur; intégration par parties; théorème de la bijection et dérivation de la
réciproque; dérivée nulle sur un intervalle. Rien qui ne soit au programme de MPSI-MPI.
