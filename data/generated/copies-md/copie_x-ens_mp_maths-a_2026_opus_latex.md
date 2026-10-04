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
lpuoilyanpopmliqiaulev, iàa turnaevemrsatlraicneourmnietasiurebocrodmopnangéneo $\vert$ n $\vert\vert$. $\cdot \vert$ L $\vert\vert$.a Lpaarptiaert **B** iee **A** n téitraebll'iitnéugnaliptréindceipVeodnuNmeuamxiamnunm:

ippnuotuirsorsdauunnicteeslceo $r$ Hn $(A$ tar $u_{k}$ a$)$ scdt $\leq$ ioornffi $r$, $($ e $A\vert\vert\vert$ n $p)_{k}(\mathcal{H}A$. $()$ L $A\vert\vert\vert$ a$)\leq$ peta $\Vert$ rl $p$ te $\Vert$ i $e^{\mathbb{D}}$ ra, **D** yoobnatsensnueummebéplreiaqrlueeutn $r$ oe $($ u $A$ td$)$ iv,laeetrtastdliaéomncoounnntjiertceatilurareespoduaers-Cmblruoolcutsiz.peliLixcaa $\vert\vert$ t $\vert$ p $p$ iva $($ i $A$ rtté$)$ ie $\vert\vert\vert$ de **C** $\leq$ s

$2\Vert p\Vert_{\mathcal{H}(A)}$.

**Comment lire ce document.** L'énoncé demande de « traiter des portions substantielles » plutôt
qu'un « grappillage » de points, et les rapports des sessions antérieures sont constants sur ce point :
« la stratégie consistant à survoler le sujet en ne répondant qu'aux questions les plus simples ne peut
pas aboutir à une note correcte » (2023, 2024, 2025). On ne trouvera donc ici aucune cartographie
des questions rentables : les trente-quatre questions sont traitées dans l'ordre et intégralement. Les
questions les plus techniques (Q9, Q13, Q16, Q23, Q26b–c, Q29, Q30) sont signalées comme telles
au fil du texte, non pour les sélectionner mais pour indiquer où le raisonnement demande le plus
de soin. On veillera partout à invoquer nommément les outils autorisés (théorème de réduction du
pprroéagmrabmumlee, Cavaauncthyd-eSsc'hewnasrezr,viidr.entité $\langle Ax\vert y\rangle = \langle x\vert A^{\ast}y\rangle$), et à démontrer tout résultat extérieur au
## Préliminaires

**Question 1**

**Stratégie.** La sphère unité de $\mathbb{C}^{n}$ est compacte en dimension finie ; on applique le théorème des
bornes atteintes à une fonction continue.

**Rédaction.** L'application $f : x \mapsto \Vert Ax\Vert$ est continue sur $\mathbb{C}^{n}$ (composée de l'application linéaire
$x \mapsto Ax$, continue en dimension finie, et de la norme $\Vert\cdot\Vert$, continue). La sphère $S = \{x \in \mathbb{C}^{n} : \Vert x\Vert =$
$1\}$ est fermée et bornée dans l'espace de dimension finie $\mathbb{C}^{n}$, donc compacte, et non vide car $n \geq 1$.
eDx'iaspterè(seslet fithnéieo)rèemt eesdteusnbmoranxeismautmte.intes, $f$ y atteint sa borne supérieure : $\vert\vert\vert A\vert\vert\vert = sup_{\Vert x\Vert=1} \Vert Ax\Vert$

Pour $x /= 0$, en posant $x\hat = x/\Vert x\Vert$ (licite car $\Vert x\Vert /= 0$) on a $\Vert x\hat\Vert = 1$ et $\frac{\Vert Ax\Vert}{\Vert x\Vert} = \Vert Ax\hat\Vert$ par

homogénéité de la norme. Ainsi $\bigl\{\frac{\Vert Ax\Vert}{\Vert x\Vert} : x /= 0\bigr\} = \{\Vert Ax\hat\Vert : \Vert x\hat\Vert = 1\}$, d'où

$\vert\vert\vert A\vert\vert\vert = m_{x/=}a_{0}x \frac{\Vert Ax\Vert}{\Vert x\Vert}$

le maximum étant atteint. $\square$

Piège à éviter : écrire « sup » sans justifier qu'il s'agit d'un maximum, ou omettre la compacité
udteil $S$ isé(epsasretnotuietlleens:ueitlele. échoue en dimension infinie). On retiendra $\Vert Ax\Vert \leq \vert\vert\vert A\vert\vert\vert\Vert x\Vert$ pour tout $x$,

**Question 2**

**Stratégie.** Majoration coordonnée par coordonnée, puis exhibition d'un vecteur réalisant l'égalité.

**R** $\bigl($ **édactio** $n_{2}\bigr)$**.** Soit $2D \bigl(= diag(\lambda\bigr)_{1 2},..._{2},\lambda_{n})$. Pour $x = (x_{i})$, $\Vert Dx\Vert^{2} = \sum_{i=1}^{n} \vert\lambda_{i}\vert^{2}\vert x_{i}\vert^{2} \leq$
al $m$ or $a$ s $x\Vert_{i}D\vert\lambda e_{i}\vert \Vert\sum_{i}= \vert\vert\lambda x_{i}\vert\vert ==mamxa\vert x\lambda_{i} \vert\vert\lambda a_{i}$ v $\vert$ ec $\Vert x\Vert e\Vert$ , $\Vert$ d $=$ on $1$ c, $\vert$ d $\vert\vert D$'où $\vert\vert\vert \leq$ l'ég $m$ a $a$ li $x$ t $é_{i}\vert$: $\lambda_{i}\vert$. Soit $i_{0}$ tel que $\vert\lambda_{i0}\vert = max_{i} \vert\lambda_{i}\vert$ ;
$i0 i0 i i$
$\frac{i0}{\vert\vert\vert diag(\lambda_{1},...,\lambda_{n})\vert\vert\vert = max \vert\lambda_{i}\vert .}$

$1\leq i\leq n$
$\square$

**Commentaire du correcteur.** Question de cours ; ne pas oublier de vérifier l'égalité (sans elle
on n'a qu'une majoration).

**Question 3**

**Stratégie.** Enchaîner deux fois l'inégalité $\Vert Mx\Vert \leq \vert\vert\vert M\vert\vert\vert\Vert x\Vert$.

**R** pr **é** e **d** na **a** n **c** t **ti** l **o** e **n** s**.** upPsuorur $\Vert x$ to $\Vert$ u $=$ t $1x$,: $\Vert ABx\Vert \leq \vert\vert\vert A\vert\vert\vert\Vert Bx\Vert \leq \vert\vert\vert A\vert\vert\vert\vert\vert\vert B\vert\vert\vert\Vert x\Vert$ (deux applications de Q1). En

$\vert\vert\vert AB\vert\vert\vert \leq \vert\vert\vert A\vert\vert\vert \cdot \vert\vert\vert B\vert\vert\vert .$
$\square$

**Commentaire du correcteur.** Sous-multiplicativité standard des normes d'opérateur.

**Question 4**

**Stratégie.** Utiliser $\Vert Ux\Vert = \Vert x\Vert$ (caractérisation autorisée de l'unitarité) et le fait que $U$ permute
la sphère unité.

**R** $su$ **é** $p$ **dactio** $\Vert$ **n** $U$**.** $x\Vert$ P $=$ ou $su$ r $pU$ uni $1$ ta $=$ ire $1$,. on a $\Vert Ux\Vert = \Vert x\Vert$ pour tout $x$ (fait admis). Donc $\vert\vert\vert U\vert\vert\vert =$

$\Vert x\Vert=1 \Vert x\Vert=1$
àest $y$ iP $=$ novu $A$ err $x$ s $A$ i.bEl $\in$ en). $\mathcal{M}$ suE $i^{n}$ tne $(\mathbb{C}$,pl$)$ o',asap $\vert\vert\vert$ np $U$ tl $A$ ic $y$ a $\vert\vert\vert=$ t $=$ io $U$ n $sxux$, $p^{\Vert}\mapsto^{x\Vert=}U^{1}x\Vert U$ es $A$ t $x$ u $\Vert$ ne $=$ b $s$ i $u$ je $pc^{\Vert}t^{x}$ i $o^{\Vert=}n^{1}$ d $\Vert$ e $ASx\Vert$ su $=$ r $\vert S\vert\vert A$ ( $\vert\vert\vert$ e,llceaprr $\Vert$ é $U$ se $y$ rv $\Vert$ e $=$ la $\Vert y$ n $\Vert$ orampepleitqu $U$ é

$\vert\vert\vert AU\vert\vert\vert =_{\Vert}su_{\Vert}p \Vert AUx\Vert =_{\Vert}s_{y}u_{\Vert=}p_{1}\Vert Ay\Vert = \vert\vert\vert A\vert\vert\vert.$
$\frac{x =1}{\vert\vert\vert U\vert\vert\vert = 1 et \vert\vert\vert UA\vert\vert\vert = \vert\vert\vert AU\vert\vert\vert = \vert\vert\vert A\vert\vert\vert .}$
D'où $\square$

s **C** u **o** rj **m** ec **m** tiv **e** i **n** té **ta** d **i** e **re** $U$ **d** s **u** ur **c** la **or** s **r** p **e** h **c** è **t** r **e** e **u**. **r.** Pour $\vert\vert\vert AU\vert\vert\vert$, on justifie bien le changement de variable par la

**Question 5**

**S** m **t** u **r** l **a** ti **t** p **é** l **g** ic **i** a **e** t**.** iviÉtécr(iQre3) $p$, $($ l $A$ a$)$ m $=$ in $P$ ora $p$ t $($ i $D$ on$)P$ d $e^{-1}$ l',incéaglcaulilteér $\vert\vert\vert\vert\vert\vert Mp(D\vert\vert\vert \geq)\vert\vert\vert\rho$ p $($ a $M$ r $)$ Q. 2 ; la majoration vient de la sous-

**Rédaction.** Comme $A = PDP^{-1}$ avec $D = diag(\lambda_{1},...,\lambda_{n})$ et $\sigma(A) = \{\lambda_{i}\}$, on a $p(A) =$
$P p(D)P^{-1}$ et $p(D) = diag(p(\lambda_{1}),...,p(\lambda_{n}))$. Pa $r_{-}Q_{1}$ 2, $\vert\vert\vert p(D)\vert\vert\vert = max_{i} \vert p(\lambda_{i})\vert = \Vert p\Vert_{\sigma(A)}$.

Majoration. Par Q3, $\vert\vert\vert p(A)\vert\vert\vert \leq \vert\vert\vert P\vert\vert\vert\vert\vert\vert p(D)\vert\vert\vert\vert\vert\vert P \vert\vert\vert = cond(P)\Vert p\Vert_{\sigma(A)}.$

$\vert$ e $\vert\vert$ s $M$ t dM $\vert\vert\vert$ iai $\geq$ ngoo $\Vert$ rna $M$ atlii $v$ os $\Vert$ nab. $=$ le)P $\vert$, $\mu$ odu $\vert$ or;nctdoo $\vert$ u $\vert\vert$ n $p$ tc $($ e $A\vert\vert\vert$ m$)M\vert\vert\vert$ a $\geq$ t $\vert\vert\vert$ ri $\geq$ c $m$ e $a\rho xM(M\vert p$ e$)($ t. $\lambda$ t$)$ Oo $\vert$ ur $=$ tlee $\Vert$ s $p$ v $\Vert$ avlaelueur.rpsFriponrpaorlpeerme $\mu$ senddtee $p$ v $($ e $A$ ct$)$ eusronptrolepsre $p($ u $\lambda n_{i})$ ita(ciraer $vA$,

$i i \sigma(A)$

$\Vert p\Vert_{\sigma(A)} \leq \vert\vert\vert p(A)\vert\vert\vert \leq cond(P)\Vert p\Vert_{\sigma(A)} .$

$\square$

**Commentaire du correcteur.** Erreur classique : tenter la minoration par sous-multiplicativité
(aeulxleQre8doetnnQe1u1n. facteur $cond(P)$ parasite) ; il faut passer par $\vert\vert\vert\cdot\vert\vert\vert \geq \rho$. Cet encadrement est réutilisé
## A – Principe du maximum pour les polynômes

**Question 6**

**Stratégie.** On montre que les colonnes de $U$ forment une base orthonormale (critère d'unitarité
autorisé).

**Rédaction.** Notons $C_{1},...,C_{n}$ les colonnes de $U$. On lit : $C_{1} = z e_{1} + se_{n}$, $C_{2} = se_{1} - z\bar e_{n}$ et
$C_{j} = e_{j-1}$ pour $3 \leq_{2}j \leq n_{2}$ (ave $c_{2}s = \surd_{2}1 - \vert z\vert^{2} \geq 0_{2}$ réel). $2 2 2$

( $3 \leq$ N $j$ or $\leq$ me $n$ s) :so $\Vert$ n $Ct_{1}$ d $\Vert$ e n $=$ orm $\vert z$ e $\vert 1+$. $s = \vert z\vert + (1 - \vert z\vert ) = 1$ ; $\Vert C_{2}\Vert = s + \vert z\bar\vert = 1$ ; les $C_{j} = e_{j-1}$

$CC_{j}$ espO $n$ orrt$-$ theo $2$ sgoovnnecautlnietuiéqrsus:eso $\langle$ c $C$ not $e^{1}$ ffi $\vert$ d $C$ o $c^{2}$ in $\rangle$ ecn $=$ torn $z$ to $s$ h $\bar$ no $+$ nno $s$ url $($ m$-$ eén $z\bar$ s$)$ lei $=$ gnnt $z$ ree $sj-$ e$-$ u $s$ x $1z$, t: $=$ a $C$ n $0d_{j}$ (i $=$ scaq $e$ r $u_{j}s\bar_{-}e_{1}=C$, d $s,$') $C$ i.ndPinoc'ueorn $j$ t $3-$ d $\leq1$ e $j\in$ co $\leq\{$ o $2$ r $n$ d$,$,$.$ o$.$ lna$.$ n$,$ éc $n$ eosl$-$ onn $1$ on $\}$ ne.

$1 2$
nulles qu'aux indices $1$ et $n$ : ils sont donc orthogonaux à tous les $C_{j}$ ( $3 \leq j \leq n$), et ces derniers
deux à deux orthonormaux.
Les colonnes forment une base orthonormale, donc $U$ est unitaire . $\square$

**Commentaire du correcteur.** Bien traiter le $s\bar = s$ (réel positif) : c'est ce qui annule $\langle C_{1}\vert C_{2}\rangle$.

**Question 7**

**Stratégie.** Comprendre l'action de $U$ sur $e_{1}$ : elle produit une « translation » avec facteur $z$, tant
qu'on ne « reboucle » pas sur $e_{1}$. On calcule le premier coefficient de $U^{k}e_{1}$.

**R** est **éd**: **a** $U$ **ct** $e$ **io** $=$ **n.** $z e$ On $+$ n $s$ o $e$ te,q $U$ ue $e e_{1}^{\ast}=v s=e\langle v-\vert e_{1}z\bar\rangle e=$, $ve_{1}$ t ( $U$ p $e$ rem $=$ iè $e$ re cooproduorn $3$ né $\leq$ e d $j$ e $\leq v$) $n$..LP'aocstoinons $v$ de $=U U$ s $u_{k}$ r $e$ la. bUansee

$1 1 n 2 1 n j j-1 k 1$
récurrence donne, pour $0 \leq k \leq n - 1$,

$k-1$
$v_{k} = z^{k}e_{1} + s\sum_{j=0}^{k-1-j}z e_{n-j}.$

En effet $v_{0} = e_{1}$ et, si la formule vaut au rang $k \leq n - 2$, alors $v_{k+1} = Uv_{k} = z^{k}Ue_{1} +$
$s\sum_{j=0}^{k-1} z^{k-1-j}Ue_{n-j}$. Or $Ue_{1} = ze_{1} + se_{n}$, et $Ue_{n-j} = e_{n-j-1}$ tant que $n - j \geq 3$, c'est-à-dire
tant que $j \leq n - 3$ ; comme $j \leq k - 1 \leq n - 3$, aucun terme ne rencontre $e_{2}$ ni $e_{1}$ : on obtient
$v_{k+1} = z^{k+1}e_{1} + s\sum_{j=0}^{k} z^{k-j}e_{n-j}$, soit la formule au rang $k + 1$. En particulier le seul terme en $e_{1}$
est $z^{k}e_{1}$, donc $(v_{k})_{1} = z^{k}$. $k \bigl( \bigr) k$
$\ast$ Par linéa $\bigl($ rité, po $\bigr)$ ur $p = \sum_{k=0}^{n-1} p_{k}X$ , $p(U)e_{1} 1 = \sum_{k=0}^{n-1} p_{k} (v_{k})_{1} = \sum_{k=0}^{n-1} p_{k}z = p(z)$. Comme
$e_{1}p(U)e_{1} = p(U)e_{1} 1$,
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

c $U$ ar $=\Vert e_{1}\Vert W=diag1(\mu$ et$,.\Vert.p.(,U\mu)e)_{1}W\Vert_{-}\leq_{1}$ a $\vert\vert$ v $\vert p$ e $($ c $U)W\vert\vert\vert$. uPniatrairlee tehtéo $\vert$ r $\mu$ èm $\vert$ e $=$ du $1$ p. réamCbomulme,e $UW$ uneitsatireunsit'éacirreit,
$1 n i$
$c\sigma o(nUd)(W\subset \partial) \mathbb{D}=$, do $\vert\vert\vert$ n $W$ c $\vert\vert\Vert\vert p\vert\vert\vert\Vert W^{-1}\vert\vert\vert==ma1x$ (Q4). $\vert p($ P $\alpha$ a$)\vert$ r $\leq$ Q $s$ 5 $u$, $p\vert\vert\vert p(U\vert)p\vert\vert\vert(w\leq)\vert =co\Vert npd\Vert(W$.$)$ A $\Vert p$ in $\Vert_{\sigma}$ s $i_{(U)} = \Vert p\Vert_{\sigma(U)}$. Or
$\sigma(U) \alpha\in\sigma(U) \vert w\vert=1 \partial\mathbb{D}$

$\vert p(z)\vert \leq \vert\vert\vert p(U)\vert\vert\vert \leq \Vert p\Vert_{\partial\mathbb{D}} .$

$\square$

**Commentaire du correcteur.** Ne pas oublier de justifier $cond(W) = 1$ : c'est ce qui élimine la
constante dans Q5.

**Question 9**

**S** $p($ **t** $U$ **ra**$)e$ **tég** s **i** e **e** r**.** aitLc'oilninégéaaliirteéàst $e$ ric,tceevqiuenet $s$ d $>$ u $0$ caestd $d$' $e$ é $g$ ga $p$ li $=$ té $n$ d$-$ e C $1$ aiunctehryd-iSscehnwt.arz : si $\vert p(z)\vert = \Vert p\Vert_{\partial\mathbb{D}}$, alors
$1 1$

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

**C** $\Vert p$ **o** $\Vert m_{\partial\mathbb{D}}$ **m**). **e** C **n**' **t** e **a** s **i** t **r** l **e**'h **d** yp **u** ot **c** h **o** è **r** s **r** e **e** $d$ **c** $e$ **t** $g$ **eu** $p$ **r** $=$**.** $n$ P$-$ iè $1$ ge( $pm_{n-}a_{1}$ je$/=$ ur $0$:) ql'uéinsoanucvéeslearasittricfateuxinpégoaulrité $p$ —conilstfaauntt l(' $\vert$ e $p$ x $($ h $z$ i$)$ b $\vert$ e $=$ r.

**Question 10**

u $x$ **S** n **tr** $\in$ p **a** e **t** $\partial$ t **é** $S$ i **g** t. **i** d **e** i**.** squ $S$ eccoomntpeancut d: a $\vert$ n $p$ s $\vert$ a $S$ ttperinotdusoirnaimt uaxn epnoiunnt dpeoi $S$ nto $xù^{0}$. $\vert p\vert$ Sid $x$ é $p^{0}$ aéstsaeitleinmtéarxie—ur,aQbs9uardpep.liqDuoénàc

$0$

$S$

$x_{1}$
$x_{0}$ (intérieur ?)
$\mathbb{D}(x_{0},\delta) \subset S$

Ffdooiugnrucnrieatu1su:broSrliedlec $\partial$ em $S$ rc.alexi $\partial$ m $\mathbb{D}$ u $($ m $x_{0}$ d$,\delta$ e$)\vert$ u $p\vert$ nepstoianttt $x$ e $i_{1}$ nt $\in$ e $S$ n ouùn $\vert$ p $p($ o $x$ i $n_{1}$ t$)\vert$ i $>$ nté $\vert p$ ri $($ e $xu_{0}$ r$)\vert x:^{0}$,colentprraidniccitpieond.uLme amxaimxiummum(Qe9st)

**Rédaction.** On a $\Vert p\Vert_{\partial S} \leq \Vert p\Vert_{S}$ car $\partial S \subset S$. Montrons l'inégalité inverse. $S$ étant fermé borné
non vide, il est compact, et $\vert p\vert$ continue y atteint son maximum $M = \Vert p\Vert_{S}$ en un point $x_{0} \in S$.
(sloancCmoanasnx $p$ eixmciotuénmsttoaepnnotluo(ng $p$ iqp $=$ uoei $c$ n)nt. 'Ae $x$ slto $\in$ rpsa $S\Vert$ s $p$.a $\Vert$ u $A^{S}$ pu $=$ rcou $\vert$ g $c$ nr $\vert$,admeitsmqilueseuM $\mathbb{D}$ ffiP $($ t) $x$ d:e$,S\delta$ s$)$ aevnsot'iercsotqmuinepca $\partial$ lcu $S$ tsn$/=$ doan $\emptyset$ n.svAi $S$ dre,g,ucdamoreninclt $\vert$ céo $\cdot$ l $\vert$ némtyieeanntdtteariainriett

$1 1$
l $\partial$ e $S$ p $=$ oin $\{$ t $0\}x._{1}($ D $1$ o $+$ nc $\delta x/\vert x\in_{1}\vert)\partial S$ deemt $\partial$ o $S$ du$/=$ le $\emptyset$ s,trdic'otùem $\Vert$ e $p$ n $\Vert$ t pl $=$ us $\vert c$ g $\vert$ r $=$ an $\Vert$ d $p\Vert$ si . $x_{1} /= 0$, et si $x_{1} = 0$ alors $S = \{0\}$ et
$1 \partial S S$
Cas $deg p \geq 1$. Supposons $x_{0} \in/ \partial S$ : par définition il existe $\delta > 0$ avec $\mathbb{D}(x_{0},\delta) \subset S$ (disque
fermé). Posons $p\tilde(w) = p(x_{0} + \delta w)$ ; son coefficient dominant est $p_{degp} \delta^{degp} /= 0$, donc $deg p\tilde =$
$deg p \geq 1$. Par Q9 (avec $w = 0$, $\vert w\vert < 1$) :

$M = \vert p(x_{0})\vert = \vert p\tilde(0)\vert < \Vert p\tilde\Vert_{\partial\mathbb{D}} =_{\vert x-}m_{x}a_{0}x_{\vert=\delta} \vert p(x)\vert \leq \Vert p\Vert_{S} = M,$

$\Vert$ la $p\Vert$ dern $\geq$ iè $\vert$ r $p$ e $(x$ ma$)\vert$ jo $=$ ra $M$ tio $=$ n c $\Vert$ a $p$ r $\Vert \{$. $\vert x$ Fi$-$ na $x$ l $e_{0}$ m $\vert =$ ent $\delta\} \subset \mathbb{D}(x_{0},\delta) \subset S$. C'est absurde. Donc $x_{0} \in \partial S$, et

$\partial S 0 S$

$\Vert p\Vert_{S} = \Vert p\Vert_{\partial S} .$

$\square$

**Commentaire du correcteur.** Deux pièges : traiter le cas constant (où Q9 ne s'applique pas) ;
et vérifier que $\partial S$ coïncide bien avec la frontière topologique de $S$ fermé. On utilisera ce résultat en
Q30-b.
## B – Inégalité de Von Neumann

**Question 11**

**Stratégie.** Réduction unitaire de $A$ et Q5 avec $cond = 1$.

**R** $\vert\lambda$ **é** $\vert$ **d** $=$ **act** $1$ **i**. **on** C**.** om $A$ muen $c$ i $o$ ta $n$ ire s'écrit $A = U$ Q $di$ 5 $ag$ d $($ o $\lambda n_{i})$ n $Ue^{-}\vert\vert\vert^{1}p($ a $A$ v$)$ e $\vert\vert$ c $\vert \leq U \Vert$ u $p$ n $\Vert$ itaire. (tOhréo $\sigma$ rè $(A$ m$)$ e $\subset$ du $\partial$ p $\mathbb{D}$ réa $\subset$ m $\mathbb{D}$ bu,led)onect
$\frac{d(U) = 1 (Q4),}{\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}}}$
$i \sigma(A)$
$\Vert p\Vert_{\sigma(A)} \leq \Vert p\Vert_{\mathbb{D}}$. Ainsi pour $A$ unitaire. $\square$

**Commentaire du correcteur.** C'est le socle : le cas général se ramènera à une dilatation unitaire.

**Question 12**

**Stratégie.** $I - A^{\ast}A$ et $I - AA^{\ast}$ sont hermitiennes positives ; on prend leur racine carrée positive
via le théorème spectral.

$\Vert$ o **R** n $A$ **é** t $x$ **d** l $\Vert$ e $a^{2}$ **c** m $\geq$ **ti** ê **o** m $1$ **n**$-$ e**.** $\vert$ s $\vert\vert$ p $AM$ e $\vert\vert$ c $\vert^{2}$ tr$:\geq=$ e. $0I$ Oc$-$ narl $A$' $\vert$ é $\vert\vert^{\ast}A$ t $A$ a $\vert\vert$ b $\vert$ vl $\leq$ iétr $1$ sifi.aneSse $M$ sin $v^{\ast}$ vao $=$ lqeuu $M$ resrpl('rhiodepernmretsiitt(iéerné $\chi$ enlele)s $=$)ets, $\chi$ opntoud,roqn $\Vert$ uc $x$ i $\Vert\geq$ n' $=$ e $0$ s.t $1$ Dp, ae $\langle$ s $M$ palu $x$ us $\vert x$ p $A\rangle$ r $o^{\ast}=$ g $A$ ra $\Vert$ emt $x\Vert Am^{2}A$ e$-^{\ast}$:

$AB BA$
si $A^{\ast}Ax = \lambda x$ avec $\lambda /= 0$ et $x /= 0$, alors $Ax /= 0$ (sinon $\lambda x = 0$) et $AA^{\ast}(Ax) = A(A^{\ast}Ax) = \lambda(Ax)$,
donc $\lambda \in Sp(AA^{\ast})$ ; l'échange de rôles entre $A$ et $A^{\ast}$ donne l'inclusion réciproque, et pour $\lambda = 0$
o $[0$ n$,\vert\vert$ c $\vert A$ on $\vert\vert\vert c_{2}$ l$]$ u $\subset$ t p $[0$ a$,$ r $1d] e$; $t$ a $($ i $An^{\ast}$ s $A$ i $M) =_{\prime}=\vert dIet-AA\vert^{2}A=_{\ast}$ e $d$ s $e$ t $t$ a $(A$ us $A$ s $i^{\ast})$ h.erCmeistiveanlneueràs vparloepurresspcroomprmesun $\geq$ es $0$.sont situées dans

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

**Rédaction.** Comme $D_{A},D_{A}\ast$ sont hermitiennes, $U^{\ast} = \bigl(DA_{A^{\ast}}^{\ast} -AD^{A}\bigr)$. Alors

$U_{\ast}U = \bigl( A^{\ast} -D_{A}\bigr)\bigl( A D_{A \ast}\ast\bigr) = \Bigl( A^{\ast}A + D_{A}^{2} A^{\ast}D_{A 2}\ast - D_{A \ast}A^{\ast}\Bigr).$
$DA^{\ast} A -DA A D_{A}\ast A - AD_{A} D_{A}\ast + AA$

BBlloocc $\left(11,,21\right)$ :: $AA\ast^{\ast}DA_{A}+_{\ast} D-^{2 A}D=_{A}AA\ast^{\ast}A=+0$ ( $($ Q $I$ 1$-$ 4) $A.^{\ast}$ B $A$ l$)$ oc $=(I2$.$,1$ B$)$ lo: c $D(_{A}2_{\ast},A2)-$: $ADD_{A}^{2_{\ast} A}+=A0A(^{\ast}$ Q $=$ 14 $($) $I$. $-$ Do $A$ n $Ac^{\ast}U) \ast+UA=A^{\ast}I_{2}=_{n}$ e $I$ t.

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

$W$ te $r^{(}m^{j}B^{)}$ el $=$ o«c $U$ p $s_{k}$ e $u^{j}$ r $E$ pté $u_{1}$ r $x$ ribe.auAtrelougrrasu» $W$ ch$-e^{(}D^{0)}$ d $=$ e $xp($ a $x($ p $U,$ p $0^{k}$ a$,)$ r$.$.a$.$ î$.$ tN$,$ a $0$ ou$)$ toebntl,sotc $E$ a $kn^{1}$ t $+:$ q $2$ u $\mathbb{C}$ e $à^{n}$ lle' $\rightarrow$ ébtalop $($ c $\mathbb{C}$ e $2^{n}1)r^{k}$ e $e^{+}$ t $s^{2}$ tr,eem $E$ no $u^{1}$ nl $x$,te $(=Ud_{k}$'u $W(x$ n$,)$ b $0_{1},$ l $=$ o$.$ c$.A.$ p$,W$ a $0$ r$)_{1}$.é.taLPpeoessoe:nuisll

$A$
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

**S** po **t** l **r** y **a** n **t** ô **é** m **gi** e **e**.**.** Normaliser $A$ par $\vert\vert\vert A\vert\vert\vert$ pour se ramener à une contraction et dilater la variable du

$\rho$ **Ré** $=$ **da** $\vert\vert\vert A$ **ct** $\vert\vert$ **i** $\vert$ **o** $>$ **n.** $0$ eSti $BA == 0A$,$/\vert\vert\rho\vert p($: $A\vert\vert\vert)B\vert\vert\vert\vert\vert=\vert =\vert\vert\vert p1($, $0B)I\vert\vert\vert$ es $=$ t u $\vert p$ n $($ e $0)$ c $\vert$ o $=$ ntr $\Vert$ a $p$ c $\Vert t_{\mathbb{D}}$ i $o_{(0}n_{,0}._{)}$,Slo'iinté $p\tilde$ g $($ a $X$ lit$)$ é $=$ es $p$ t $($ v $\rho$ r $X$ ai$)$ e.; Salionrosn $p\tilde$ p $(B$ os$)$ on $=$ s

$p(\rho B) = p(A)$. Par Q16,

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert p\tilde(B)\vert\vert\vert \leq \Vert p\tilde\Vert_{\mathbb{D}} =_{\vert w}su_{\vert\leq}p_{1}\vert p(\rho w)\vert =_{\vert}s_{u}u_{\vert\leq}p_{\rho}\vert p(u)\vert = \Vert p\Vert_{\mathbb{D}(0,\rho)}.$

D'où $\vert\vert\vert p(A)\vert\vert\vert \leq \Vert p\Vert_{\mathbb{D}(0,\vert\vert\vert A\vert\vert\vert)}$ . $\square$

**C** re **o** no **m** rm **m** a **e** l **n** is **t** a **a** ti **i** o **r** n **e** r **d** e **u** sse **c** r **o** vi **r** r **r** a **e** e **c** n **te** D **u**. **r.** Bien traiter $A = 0$ à part (division par $\vert\vert\vert A\vert\vert\vert$). Ce procédé de
## C – Hausdorffien et rayon numérique

**Question 18**

**Rédaction.** Soit $\lambda \in \sigma(A)$ de vecteur propre $x$ pris unitaire ( $Ax = \lambda x$, $\Vert x\Vert = 1$). Alors
$\langle A_{\frac{x\vert x\rangle = \langle\lambda x\vert x\rangle}{\sigma(A) \subset \mathcal{H}(A)}}= \lambda\langle x\vert x\rangle = \lambda$ (linéarité en la première variable, $\Vert x\Vert^{2} = 1$). Donc $\lambda \in \mathcal{H}(A)$,
et . $\square$

**Commentaire du correcteur.** Deux lignes ; ne pas oublier de normaliser le vecteur propre.

**Question 19**

**S** in **t** c **r** l **a** us **t** i **é** o **g** n **i**. **e.** Le calcul $\langle Dx\vert x\rangle = \sum\vert x_{i}\vert^{2}\lambda_{i}$ identifie $\mathcal{H}(D)$ aux combinaisons convexes des $\lambda_{i}$ ; double

**R** p $\mathcal{H}$ o **é** $($ s $D$ **d** an **a**$)$ t **c** $\subset$ **t** $\alpha$ **io** $c_{i}o$ **n** $=n$**.** $v\vert\{x$ P $\lambda_{i}\vert o^{2}\}$ u. $\geq$ rR $D0$ é,coi $=$ pnro $d$ aq $ia$ u $\sum_{i}g$ e $($ m $\lambda\alpha e_{i}^{1}$ n$,.$ t $=$,$..$ p $\Vert,$ o $x\lambda$ u $\Vert^{n}r^{2})\alpha=$ et $\geq1\Vert$, $x0$ d $\Vert$,on $=$ c $\alpha\langle1D$, $=x\langle D\vert x1x\rangle$, $\vert$ le $x$ es $\rangle$ tv $=$ eucnte $\sum_{i=1}^{n}$ eucrom $x \lambda$ b $=i^{i}$ n $x(a^{i}\surd x\bar$ i $s^{i}\alpha$ on $=,.$ c$.\sum_{i}$ o$.$ n$,$ v $\surd$ e $\lambda_{\frac{xe}{\alpha_{n}}}^{i}\vert x^{i})$ d $\vert e^{2}$ v.sér $\lambda$ iE $fi_{i}$ ne:

$i i \sum i 1$
$\Vert x\Vert^{2} = \sum_{\frac{i i i}{\Bigl\{ n \Bigr\}}}\alpha = 1$ et $\langle Dx\vert x\rangle = \sum\alpha \lambda$ . D'où

$\mathcal{H}(diag(\lambda_{1},...,\lambda_{n})) = \sum_{i=1} \alpha_{i}\lambda_{i} : \alpha_{i} \geq 0, \sum_{i} \alpha_{i} = 1 = conv\{\lambda_{1},...,\lambda_{n}\}.$

$\square$

**Commentaire du correcteur.** Bien rédiger les deux inclusions.

**Question 20**

**Stratégie.** Ramener $A$ à sa forme diagonale par un changement unitaire, qui laisse $\mathcal{H}$ invariant.

**Rédaction.** Si $A = UDU^{-1}$ avec $U$ unitaire ( $U^{-1} = U^{\ast}$) et $D = diag(\lambda_{i})$, alors, en posant $y = U^{\ast}x$
u( $\langle$ b $D$ niij $y$ tea $\vert$ c $y$ itr $\rangle$ ie.onDexodinsetcela $\mathcal{H}$ pso $($ p $A$ uhr$)$ è $A=$ reu $\mathcal{H}$ unn $($ i $D$ ittaé$)$ ir $=$ seu(r $c$ r $o$ ee $n$ sllp $v$ e. $\{$-m $\lambda h_{i}$ eê $\}$ rmm(eQitc1iae9nr).n $U$ eP)au:rnlietatihreé)o,rè $\langle$ m $Ax$ e $\vert$ d $x$ u $\rangle =$ pré $\langle$ a $U$ m $D$ b $y$ u $\vert$ l $U$ e, $y$ u $\rangle$ n $=$ e t $\langle$ e $D$ ll $y$ e $\vert$ r $Ué^{\ast}$ d $U$ uc $y$ t $\rangle$ io $=$ n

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

$x$ **Ré** $=$ **da** $a$ **c** $et_{i}i_{\varphi}o_{1}$ **n**, **.** $x$ P $=$ o $b$ u $er_{i\varphi}A_{2}$ a $=$ vec $(a_{0}^{0},_{0}^{1}b)\geq$ et $0$, $xa_{2}=+(bx_{1 2}=,x\Vert_{2}x)$, $\Vert_{2}A=x 1=$. A $(x$ l $o_{2}$ r$,$ s $0\langle)A$, $x$ d $\vert$ o $x$ n $\rangle$ c $=\langle Aabxe\vert x_{i(}\rangle_{\varphi2}=_{-\varphi1}x_{)},_{2}x\bar d_{1}$ e. mÉodcruilveo $a$ n $b$ s

$1 2$
et d'argument arbitraire (on ajuste $\varphi_{2} - \varphi_{1}$). Quand $(a,b)$ décrit le quart de cercle unité, $ab$ décrit
$[0, \frac{1}{2}]$ (maximum $\frac{1}{2}$ en $a = b = \surd\frac{1}{2}$, par $ab \leq \frac{a^{2}+b^{2}}{2}$). Donc $\mathcal{H}(A) = \{re^{i\psi} : 0 \leq r \leq \frac{1}{2}, \psi \in \mathbb{R}\}$ :

$\mathcal{H}\bigl(\bigl(00 10\bigr)\bigr) = \mathbb{D}\bigl(0, \frac{1}{2}\bigr).$

$\square$

**Commentaire du correcteur.** Ne pas oublier la surjectivité (tout module $r \in [0, \frac{1}{2}]$ est atteint).

**Question 22**

**R** la **é** f **d** or **a** m **ct** e **io** se **n** s**.** qui $f$ lin$:$ é $x$ ai $\mapsto$ re $(\langle uA,xx\vert)x\rangle\mapsto$ es $\langle$ t $u$ c $\vert x$ o $\rangle$ n,ticnounetisnuure $\mathbb{C}$ e $n^{n}$ d(cimomenpsoisoénefidneiel')a.pLpalicsapthioèrneluinnéiatéire $Sx$ es $\mapsto$ t c $A$ om $x$ peatcdtee

(Q1). L'image continue d'un compact est compacte, donc $\mathcal{H}(A) = f(S)$ est un fermé borné de $\mathbb{C}$ .
$\square$

**C** at **o** te **m** in **m** t. **entaire du correcteur.** C'est ce qui légitime $r(A) = max_{\mathcal{H}(A)} \vert z\vert$ comme **maximum**

**Question 23**

**Stratégie.** Majoration par Cauchy-Schwarz ; minoration par l'identité de polarisation et l'identité
du parallélogramme.

**Rédaction. Majoration.** Pour $\Vert x\Vert = 1$, $\vert\langle Ax\vert x\rangle\vert \leq \Vert Ax\Vert\Vert x\Vert = \Vert Ax\Vert \leq \vert\vert\vert A\vert\vert\vert$, d'où $r(A) \leq \vert\vert\vert A\vert\vert\vert$.
$y0$, $=\langle$ **M** $AAu$ **in** $x\vert u$ **o**$/$ **r** $\rangle\Vert$ **a** $A=$ **ti** $x$ **o** $\Vert$ **n** $\Vert$**.** $u$ ( $\Vert u_{2}$ Sni $\langle$ it $AA$ a $u\hat$ ir $\vert$ e $=u\hat$) $\rangle$ ; $0$ a,vaeltocorus $u\hat$ t $\langle=$ e $A$ s $x$ t $u\vert y$ n$/\rangle$ u $\Vert$ l $u=$. $\Vert$ S $\Vert$ u $A$ inn $x$ iot $\Vert$ nai $=$ rseo,i $\vert$ t $\vert\vert$ d $A$ o $x\vert\vert$ n $\vert$ ucens $\vert$ ti $\langle$ t $A$ aréi $u$ re $\vert$ el $u\rangle>$ a $\vert$ ve $\leq0$ c. $r\Vert$ N $(AA$ o $x$ t$)\Vert$ o $\Vert$ n $u=$ s $\Vert_{2}$ q. $\vert\vert\vert$ u $A$ eP $\vert\vert\vert$ apro $>$ upr $0$ olta(orQuist1a) $u$ t,ioe$/=$ nt

(fournie),

$4\vert\vert\vert A\vert\vert\vert = 4\langle Ax\vert y\rangle = \langle A(x+y)\vert x+y\rangle - \langle A(x-y)\vert x-y\rangle + i\langle A(x+iy)\vert x+iy\rangle - i\langle A(x-iy)\vert x-iy\rangle,$

d'où, par inégalité triangulaire,

$4\vert\vert\vert A\vert\vert\vert \leq r(A)\bigl(\Vert x+y\Vert^{2} + \Vert x-y\Vert^{2} + \Vert x+iy\Vert^{2} + \Vert x-iy\Vert^{2}\bigr).$

L'identité du parallélogramme donne $\Vert x+y\Vert^{2}+\Vert x-y\Vert^{2} = 2\Vert x\Vert^{2}+2\Vert y\Vert^{2} = 4$ et de même $\Vert x+iy\Vert^{2}+$
$\Vert x-iy\Vert^{2} = 4$. Donc $4\vert\vert\vert A\vert\vert\vert \leq 8r(A)$, soit $\frac{1}{2}\vert\vert\vert A\vert\vert\vert \leq r(A)$. Finalement

$\frac{1}{2}\vert\vert\vert A\vert\vert\vert \leq r(A) \leq \vert\vert\vert A\vert\vert\vert .$

$\square$

**C** l'a **o** s **m** tu **m** ce **e**; **n** s **t** a **a** n **i** s **re** lu **d** i, **u** la **c** p **o** o **r** l **r** a **e** r **c** is **t** a **e** t **u** io **r** n**.** neLesechreofiexrmdee $y$ pa $=$ s. $A$ B $x$ ie$/$ n $\Vert A$ in $x$ v $\Vert$ oq(quueir rleenpdar $\langle$ a $A$ ll $x$ é $\vert$ l $y$ o $\rangle$ grraémelmége.al à $\vert\vert\vert A\vert\vert\vert$) est

**Question 24**

**R** Q2 **é** 3 **da** d **c** o **t** n **i** n **o** e **n.** $\vert\vert\vert Ar\vert\vert\vert$ e $\leq$ st $2$ à $r(A$ va$)$ le $=$ urs $0$,fidnoiensc : $A0=\leq0 r$; $(A$ et$)r\leq(0)\vert\vert\vert A=\vert\vert\vert0$. $<$ **H** $\infty$ **om** ( **o** Q **gé** 2 **n** 3) **é**. **itéSé**: **p** $\mathcal{H}$ **ar** $($ **a** $\lambda$ **ti** $A$ **on**$) =$: $\{$ si $\langle\lambda rA(Ax\vert)x\rangle=\} =0$,

$\lambda\mathcal{H}(A)$, donc $r(\lambda A) = max_{z\in}+_{\mathcal{H}(}r_{A}(_{)}B\vert\lambda)z$, $\vert$ d $=$'où $\vert\lambda\vert$ e $r$ n $(A$ p$)$ a.ss **S** a **o** n **u** t **s-** a **a** u **dd** m **it** a **iv** x **ité** $r($: $A$ p $+$ ou $B$ r $)\Vert x\leq\Vert =r(1A$,$)\vert\langle+(Ar+(BB\right)$. $x\vert x$ A $\rangle$ i $\vert$ n $\leq$ si
$\frac{\vert\langle Ax\vert x\rangle\vert + \vert\langle Bx\vert x\rangle\vert \leq r(A)}{r est une norme sur \mathcal{M}_{n}(\mathbb{C})}$
. $\square$

**Commentaire du correcteur.** La séparation utilise Q23 : c'est là que l'équivalence $r \sim \vert\vert\vert\cdot\vert\vert\vert$ sert.

**Question 25**

**Rédaction.** Prenons $A = (_{0 0}^{0 1})$, $B = A^{\ast} = (_{1 0}^{0 0})$. Par Q21, $r(A) = \frac{1}{2}$. Comme $\langle_{1}A_{0}^{\ast}x\vert x\rangle = \langle Ax\vert x\rangle$,
on a $\mathcal{H}(B) = \mathcal{H}\left(A) = \mathbb{D}(0, \frac{1}{2})$, donc $r(B,1)]=$ et $\frac{1}{2}r($ e $A$ t $Br)(A=)r1($. $B)$ Co $=$ mm $\frac{1}{4}$.e O $1$ r $=ArB(A=B)(>_{0 0}r)(A=)rd(iBag)(1=,0_{\frac{1}{4}})$,,
$\frac{donc par Q19 \mathcal{H} AB) = conv\{1,0\} = [0}{l'inégalité r(AB) \leq r(A)r(B) est fausse}$
. $\square$

**Commentaire du correcteur.** Contre-exemple à connaître : le rayon numérique n'est pas sousmultiplicatif (contrairement à $\vert\vert\vert \cdot \vert\vert\vert$).

**Question 26-a**

**Stratégie.** Substitution $X \mapsto 1/X$ pour la première identité ; interpolation (degré/valeurs) pour
la seconde.

**R** $Xé_{k}$ **d**: **a** $X$ **c** $t_{k}$ **i** $\bigl($ **o** $X$ **n**$._{-k}$ À$-$ p $1$ a $\bigr)$ r $=$ tir $X$ de $X^{k}\bigl(-_{\frac{1}{X}}1-=\omega\prod_{\ell=1}^{k}_{\ell}\bigr) =(X -\bigl(1\omega-_{k}^{\ell})\omega$, $\ell$ e $X$ n r $\bigr)$ e,mc'pelsatç-àa-ndtir $X$ e (pidaren $1$ t$/$ it $X$ é petoleynnommuilatliep)liant par
$\prod_{\ell}^{k} k \prod_{\ell} k$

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
PSoamr mlinoénasriettéuetnililsaonpsrelamliiènréeavriatréia(balded,it $\Vert$ i $xv^{j}$ it $\Vert$ é)$-$ de $\langle\omega\langle\cdot^{k}\vert A\cdot\rangle xd^{j}$ a $\vert xn^{j}$ s $\rangle$ la $=$ se $\langle$ c $($ o $I$ n$-$ de $\omega v^{k}$ a $A$ ri$)$ a $xb^{j}$ l $\vert$ e $x(^{j}$ c $\rangle$ oe $=$ ffi $\langle$ c $($ i $I$ en$-$ ts $A$ rée$)$ l $x$ s $\vert1x/^{j}k\rangle$).

: $\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}\Vert^{2} - \langle\omega_{k}^{j}Ax_{j}\vert x_{j}\rangle\bigr] = \Bigl\langle(I - A^{k})x \vert \frac{1}{k} \sum_{j=1}^{k}x_{j}\Bigr\rangle = \bigl\langle(I - A^{k})x\vert x\bigr\rangle,$

ca $r_{k} \frac{1}{k} \sum_{j} x_{j} = \bigl(\frac{1}{k}_{k} \sum_{j} Q_{j}(A)\bigr)x = I x = x$ (Q26-a). Comme $\Vert x\Vert = 1$, $\langle(I - A^{k})x\vert x\rangle = \Vert x\Vert^{2} -$
$\langle A x\vert x\rangle = 1 - \langle A x\vert x\rangle$. D'où

$\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}\Vert^{2} - \langle\omega_{k}^{j}Ax_{j}\vert x_{j}\rangle\bigr] = 1 - \langle A^{k}x\vert x\rangle .$

$\square$

$j k$
**Commentaire du correcteur.** Tout repose sur l'égalité $(I - \omega_{k}A)x_{j} = (I - A )x$ (constante en
$j$) : c'est elle qui permet de sortir $(I - A^{k})x$ de la somme, laquelle se replie via $\frac{1}{k} \sum Q_{j}(A) = I$.
Bien surveiller la semi-linéarité (les coefficients $1/k$ sont réels, donc pas de conjugaison).

**Question 26-c**

**Stratégie.** Réécrire 26-b pour $e^{i\theta}A$ (qui a même rayon numérique) ; chaque terme du membre de
gauche est de partie réelle $\geq 0$ car $r(A) \leq 1$.

$xR_{\prime}$ **é** $=$ **daction** $(I$**.** $-$ S $\omega o_{\ell}$ it $BB)x=$, la $e^{i\theta}$ fo $A$ r.mAulleor2s6 $r$-b $(B$ a$)$ p $=$ pli $\vert$ q $eu^{i\theta}$ é $\vert$ e $r$ à $(AB) =$ do $r$ n $($ n $A$ e$) \leq 1$ (Q24) et $B^{k} = e^{ik\theta}A^{k}$. En posant
$j \prod_{\ell/=j} k$

$\frac{1}{k} \sum_{j=1}^{k}\bigl[\Vert x_{j}^{\prime}\Vert^{2} - \langle\omega_{k}^{j}Bx_{j}^{\prime}\vert x_{j}^{\prime}\rangle\bigr] = 1 - \langle B^{k}x\vert x\rangle = 1 - e^{ik\theta}\langle A^{k}x\vert x\rangle.$

Pou $\bigl(r_{j}$ cha $q_{\prime}$ u $e_{\prime}j\bigr)$, $\vert\langle Bx_{j}^{\prime}\vert x_{j \prime}^{\prime}\rangle\vert \prime\leq r(B)\Vert_{\prime}x_{j 2}^{\prime}\Vert^{2} \leq \Vert x_{j}^{\prime}\Vert^{2}$ (ca $r_{\prime}\langle B_{2}x\hat_{j}^{\prime}\vert x\hat_{j}^{\prime}\rangle \in_{j} \mathcal{H}(_{\prime}B)_{\prime}$ pour $x_{j}^{\prime} /= 0$), donc
l $R$ a $e$ p $\omega$ a $r_{k}$ t $\langle$ i $B$ e $x$ r $é_{j}$ e $\vert x$ l $l_{j}$ e $\rangle$ de $\leq$ l'é $\vert$ g $\langle$ a $B$ li $x$ t $é_{j}\vert$, $x_{j}\rangle\vert \leq \Vert x_{j}\Vert$ et le crochet $\Vert x_{j}\Vert - Re(\omega_{k}\langle Bx_{j}\vert x_{j}\rangle) \geq 0$. En prenant

$0 \leq Re\Bigl(1 - e^{ik\theta}\langle A^{k}x\vert x\rangle\Bigr).$

Fpaixrcoonusr $w$ t to $=$ ut $\langle A$ l $e^{k}x$ ce $\vert x$ rc $\rangle$ le $\in_{k}$ u $\mathcal{H}$ ni $($ t $Aé^{k}$:$)$.enLc'ihnoéigsaislsitaént $R\theta e($ t $ee^{i}l^{k\theta}$ q $w$ u$)$ e $\leq e^{ik}1^{\theta}w$ va $=$ ut $\vert w$ p $\vert$ o,uorntooubttie $\theta$ nt; c $\vert w$ om $\vert \leq$ me $1$. $k$ C $\geq$ ec $1$ i,p $eo^{i}u^{k\theta}$ r

tout $x$ unitaire : $r(A ) \leq 1$ (lorsque $r(A) \leq 1$, $k \geq 1$). $\square$

**Commentaire du correcteur.** Astuce à retenir : la liberté sur $\theta$ transforme « $Re(e^{ik\theta}w) \leq 1$
praoyuorntnouumt $\theta$ éri»queen. « $\vert w\vert \leq 1$ ». C'est le mécanisme de « rotation » typique des estimations sur le

**Question 26-d**

**Rédaction.** Pour $k = 0$ : $A_{k}^{0} = I$, $r(I_{k}) = max_{\Vert x\Vert=1 k}\vert\langle x\vert x\rangle\vert = 1 = r(A)^{0}$. Pour $k \geq 1$ : si
$r(A) = 0$ alors $A = 0$ (Q24), $A = 0$, $r(A ) = 0 = r(A)$ . Si $r(A) > 0$, posons $B = A/r(A)$ ; par
homogénéité $r(B) = 1 \leq 1$, donc $r(B^{k}) \leq 1$ (Q26-c). Comme $B^{k} = A^{k}/r(A)^{k}$, l'homogénéité donne
$r(A^{k})/r(A)^{k} = r(B^{k}) \leq 1$. Ainsi, pour tout $k \in \mathbb{N}$ et tout $A \in \mathcal{M}_{n}(\mathbb{C})$,

$r(A^{k}) \leq r(A)^{k} .$

$\square$

**Commentaire du correcteur.** Traiter $k = 0$ et $r(A) = 0$ séparément (division par $r(A)$).
## D – Conjecture de Crouzeix

**Question 27**

**R** av **é** e **d** c **a** é **c** g **t** a **i** l **o** it **n** é**.** enS $x$ oit $=Ae=$). $(_{0}^{0}P_{0}^{1}$ re$)$ n, opnosur $p$ l $($ e $X$ qu$)$ e $=$ l $\mathcal{H}X(A$:$)p=(A\mathbb{D})(0=, \frac{1}{2}A)$,(Qdo2n1c) e $\vert\vert\vert$ t $p\vert(\vert\vert AA)\vert\vert\vert\vert\vert\vert==11$ (,catarn $\Vert$ d $A$ is $x\Vert$ qu $=$ e $\vert\Vert xp_{2}\Vert\vert \leq \Vert x=\Vert$,

$2 \mathcal{H}(A)$
$sup_{\vert z\vert\leq1/2} \vert z\vert = \frac{1}{2}$. Alors
$\vert\vert\vert p(A)\vert\vert\vert = 1 = 2 \cdot \frac{1}{2} = 2\Vert p\Vert_{\mathcal{H}(A)}.$

L'inégalité (1) est donc une égalité pour ce couple : aucune constante $c < 2$ ne peut convenir
universellement. La constante $2$ est optimale. $\square$

**Commentaire du correcteur.** Le cas d'égalité prouve l'optimalité — c'est exactement ce qu'on
demande.

**Question 28**

P **R** a **é** r **d** Q **ac** 2 **t** 3 **io** p **n** u**.** is QP2o6u-rd, $p(X) = X^{k}$ ( $k \geq 0$), $\Vert X^{k}\Vert_{\mathcal{H}(A)} = sup_{z\in\mathcal{H}(A)} \vert z\vert^{k} = \bigl(max_{z\in\mathcal{H}(A)} \vert z\vert\bigr)^{k} = r(A)^{k}$.

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert A^{k}\vert\vert\vert \leq 2r(A^{k}) \leq 2r(A)^{k} = 2\Vert p\Vert_{\mathcal{H}(A)}.$

Donc (1) est vérifiée pour tout monôme $p(X) = X^{k}$ . $\square$

**C** $r($ **o** $Am_{k})$ **m** $\leq$ **e** $r$ **n** $($ **t** $A$ **ai**$)r_{k}$ **e** (Q **du** 26 **c**) **o**. **rrecteur.** Assemblage direct de $\vert\vert\vert\cdot\vert\vert\vert \leq 2r$ (Q23) et de la sous-multiplicativité

**Question 29**

**S** ré **t** a **r** l **a** is **t** e **é** e **g** x **ie** a**.** ctemMeanjotr $\vert$ e $p$ r $(z\vert\vert\vert)p\vert(=A)\vert\vert\vert$ p $\vert$ a $c$ r $\vert$ l $r$ a $(A$ so$)m_{k}$ mgreâcdeeasu $2$ x $\vert cp_{k}$ h $\vert r$ a $($ s $A$ es$).^{k}$ (Q28), puis reconnaître que le point $z$
$\sum_{k} k$

**Rédaction.** Par inégalité triangulaire et Q28 (appliqué à chaque monôme),

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\sum_{k=0}^{r}c_{k}A^{k}\vert\vert \leq \sum_{k=0}^{r}\vert c_{k}\vert\vert\vert\vert A^{k}\vert\vert\vert \leq \sum_{k=0}^{r}\vert c_{k}\vert \cdot 2r(A)^{k} = 2\sum_{k=0}^{r}\vert c_{k}\vert r(A)^{k}.$

Évaluons $p$ en $z = r(A)e^{i\theta} \in \mathcal{H}(A)$, avec $c_{k} = \vert c_{k}\vert e^{i(\varphi-k\theta)}$ :

$k r$
$p(z) = \sum_{k=0}^{r}c_{k}\bigl(r(A)e^{i\theta}\bigr) = \sum_{k=0}^{r}\vert c_{k}\vert e^{i(\varphi-k\theta)}r(A)^{k}e^{ik\theta} = e\sum_{k=0}^{i\varphi}\vert c_{k}\vert r(A)^{k}.$

Dcoomnbcin $\vert p$ a $($ n $z$ t$)$, $\vert = \sum_{k=0}^{r} \vert c_{k}\vert r(A)^{k}$, et comme $z \in \mathcal{H}(A)$, $\Vert p\Vert_{\mathcal{H}(A)} \geq \vert p(z)\vert = \sum_{k} \vert c_{k}\vert r(A)^{k}$. En

$\vert\vert\vert p(A)\vert\vert\vert \leq 2\sum_{k=0}^{r}\vert c_{k}\vert r(A)^{k} = 2\vert p(z)\vert \leq 2\Vert p\Vert_{\mathcal{H}(A)},$

soit (1) pour le couple $(A,p)$ . $\square$

**C** léecs **o** h **m** otue **m** remra **e** ei **n** st **t**.d **a** e **ire** $p($ **d** $z)$ **u**: **co** s **r** a **r** n **e** s **c** e **t** l **e** le **u** s **r.** $\vert p($ L $z)$ e $\vert$ rsôelreaditesstprhicatseemse $cn^{k}$ t $=$ pl $\vert$ u $c^{k}$ s $\vert ep^{i}e^{(\varphi}t^{-}$ i $t^{k\theta}q^{)}$ ueest $\sum$ de $\vert cf_{k}$ a $\vert$ i $r$ r $($ e $A$ «$)^{k}$ s'aetligln'aerrgu»mtoeunst

**Question 30-a**

**Stratégie.** Se ramener à $r(B) \leq 1$ via $B = A/r(A)$, appliquer Okubo-Ando pour obtenir une
contraction similaire $C$, puis Von Neumann (Q16) et $cond(X) \leq 2$.

**R** ipnov **é** se **d** orn **a** sis **c** b **t** $B$ l **i** e **o**, **n** $=c$**.** $onAd$ S$/(r$ i $X(rA)(A)\leq)$; $2=$ p,atr $0$ el,hleaolqmouroesg $C$ é $A$ né $==$ it $X$ é $0r_{-}$ ( $(_{1}$ Q $BB$ 2$)X$ 4 $=$) seo $1$ tit $\vert\leq\vert\vert$ u $p$ n $(1A$ e. $)$ c $\vert$ P $\vert$ o $\vert$ na $=$ rtrla $\vert$ e $p$ c $($ tr $0$ iéo$)$ sn $\vert$ u $=$ l(t $\vert\vert$ a $\vert C\Vert$ t $p\vert\vert$ d $\vert\Vert$' $\leq^{\mathbb{D}}O^{(0}$ k $1^{,0}$ u$)^{)}$.b $\leq$ Po-oA $2$ u $\Vert$ nr $p$ dt $\Vert$ o $o^{\mathbb{D}}$, $u^{(}$ t $i^{0}l^{,}q^{0}e^{)}\in$ x. is $\mathbb{C}$ Stie $[$ n $X$ o $X]$ n,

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

**R**: p **é** o **d** u **a** r **c** $\Vert$ **t** $x$ **io** $\Vert$ **n** $=$**.** $1$,S $\langle$ o $B$ it $x\mathbb{D}\vert x(c\rangle,=\delta)\langle$ u $A$ n $x$ d $\vert x$ is $\rangle$ q$-$ u $c$ e,fderomncé $\mathcal{H}$ co $($ n $B$ te$)$ n $=$ an $\mathcal{H}$ t $\mathcal{H}(A()A-)$, $c$ d $\subset$ e b $\mathbb{D}$ o $($ r $0$ d$,\delta\mathcal{C})$, $=$ d' $\partial$ o $\mathbb{D}$ ù $(rc(,B\delta\right)$. $=$ Po $m$ so $a$ n $x$ s $B =\vert zA\vert \leq-c\delta I$.

$\mathcal{H}(B)$
Appliquons 30-a à $B$ et au polynôme $p\tilde(X) = p(X + c)$ (alors $p\tilde(B) = p(B + cI) = p(A)$) :

$\vert\vert\vert p(A)\vert\vert\vert = \vert\vert\vert p\tilde(B)\vert\vert\vert \leq 2\Vert p\tilde\Vert_{\mathbb{D}(0,r(B))} = 2 \vert_{w\vert}s_{\leq}u_{r}p_{(B)}\vert p(w + c)\vert = 2\Vert p\Vert_{\mathbb{D}(c,r(B))}.$

Comme $r(B) \leq \delta$, $\mathbb{D}(c,r(B)) \subset \mathbb{D}(c,\delta)$, donc $\Vert p\Vert_{\mathbb{D}(c,r(B))} \leq \Vert p\Vert_{\mathbb{D}(c,\delta)}$. Enfin, par le principe du
maximum (Q10) appliqué au disque fermé $S = \mathbb{D}(c,\delta)$, dont le bord $\partial S$ est le cercle $\mathcal{C}$, $\Vert p\Vert_{\mathbb{D}(c,\delta)} =$
$\Vert p\Vert_{\mathcal{C}}$. On conclut

$\vert\vert\vert p(A)\vert\vert\vert \leq 2\Vert p\Vert_{\mathcal{C}}$ pour tout disque de bord $\mathcal{C}$ contenant $\mathcal{H}(A).$

$\square$

Commentaire du correcteur. Aboutissement du problème : la translation ramène le cas d'un
disque quelconque au cas centré de 30-a, et le principe du maximum (Q10) convertit le sup sur le
disque plein en sup sur le cercle $\mathcal{C}$. C'est la version « inconditionnelle » (via Okubo-Ando) de la
majoration de Crouzeix pour un disque contenant le Hausdorffien.
