# Copie IA — Mathématiques

Concours commun INP (CCINP), session 2026 — filière TSI, épreuve spécifique
Une intégrale trigonométrique par les séries de Fourier; matrices aléatoires

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et du programme officiel
de mathématiques de la filière TSI (millésime 2021) : c'est une copie IA, pas un corrigé du jury.
Aucune statistique de réussite, aucun barème et aucune remarque de jury n'y sont invoqués; les
commentaires signalent les pièges intrinsèques des questions, tels que le rédacteur les identifie.

**Thème et fil directeur.** Le sujet est composé de deux problèmes indépendants.
Le problème 1 calcule les intégrales $\int_{0}^{2\pi} \frac{cos(nt)}{a-cost} dt$ pour $\vert a\vert > 1$. La méthode est un raisonnement
d'unicité : on développe la même fonction $f : t \mapsto \frac{1}{a-cost}$ de deux façons en série trigonométrique —
par le théorème de Dirichlet d'un côté, par la décomposition en éléments simples et la série géométrique de l'autre — puis on identifie les deux développements. L'identification n'est pas gratuite :
elle repose sur un théorème admis, dont l'énoncé exige la convergence absolue de $\sum u_{n}$ ; toute la
question Q17, cœur technique du problème, sert à établir cette hypothèse par deux intégrations par
parties.
Le problème 2 étudie des matrices de $\mathcal{M}_{2}(\mathbb{R})$ dont les coefficients sont des variables aléatoires
discrètes. La partie I installe le produit scalaire canonique $\langle A,B\rangle = Tr(AB^{\top})$ et la décomposition
orthogonale $\mathcal{M}_{2}(\mathbb{R}) = \mathcal{S}_{2}(\mathbb{R}) \oplus \mathcal{A}_{2}(\mathbb{R})$, qui fournit une formule fermée pour la distance à $\mathcal{S}_{2}(\mathbb{R})$;
les parties II, III et IV la font vivre sur trois lois usuelles (Rademacher, géométrique, Poisson), en
mêlant probabilités, réduction, séries entières et analyse numérique.

**Note de lecture.** Le sujet ne porte aucune indication de barème et ne signale aucune question
valorisée; ce qui suit décrit sa structure, pas une hiérarchie de points, et ne recommande en aucun
cas de survoler l'énoncé pour n'en prendre que les questions faciles.
— Le problème 1 est une chaîne : Q1–Q5 (algèbre du second degré) sont autonomes; Q6–Q9 sont du
cours de séries de Fourier; Q10–Q15 forment un calcul suivi où une erreur de signe se propage;
Q16–Q18 concluent. Q17 est la seule question réellement technique.
— Le problème 2 est modulaire : l'énoncé précise que ses parties sont indépendantes, la partie I
n'étant utile qu'à la partie III. La partie II (Q25–Q27) et les rappels de cours Q28 et Q32 se
traitent immédiatement.
— Trois questions concentrent la difficulté : Q17 (intégrations par parties et majoration), Q37b)
(formule de Taylor avec reste intégral, à démontrer par récurrence) et Q39 (existence de $\mu$ par le
théorème des valeurs intermédiaires).
— Convention de l'énoncé et du programme TSI, à fixer une fois pour toutes en Q8 : pour
une fonction $2\pi$-périodique continue par morceaux, $a_{0} = \frac{1}{2\pi} \int_{0}^{2\pi} f$, et pour $n \geq 1$,
$a_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f(t)cos(nt)dt$. Le facteur $2$ de $a_{n}$ est ce qui fait tomber la constante $\pi$ de la
majoration demandée en Q17d) et la formule de Q18.

## Problème 1 — Calcul d'une intégrale via les nombres complexes

Dans tout le problème, $a$ est un réel fixé tel que $\vert a\vert > 1$.

**Partie I — Lemme préliminaire**
### Q1

**Stratégie.** Le polynôme $P(z) = z^{2} - 2az + 1$ est de degré $2$ et unitaire. Un polynôme du second
degré à coefficients complexes admet toujours deux racines dans $\mathbb{C}$ (comptées avec multiplicité) et se
factorise en produit de deux facteurs du premier degré; ici les coefficients sont réels et le discriminant
est strictement positif, donc les racines sont réelles, ce dont on se servira tout au long du problème.

**Rédaction.** Le discriminant de $P(z) = z^{2} - 2az + 1$ vaut

$\Delta = (-2a)^{2} - 4 \times 1 \times 1 = 4(a^{2} - 1).$

Comme $\vert a\vert > 1$, on a $a^{2} > 1$ donc $\Delta > 0$ : $P$ admet deux racines réelles distinctes

$\sqrt{a^{2} - 1}$
$\alpha_{\pm} = \frac{2a \pm 4(a^{2} - 1)}{2} = a \pm \surd .$

En notant $\alpha$ et $\beta$ ces deux racines, la factorisation d'un trinôme du second degré unitaire donne,
pour tout $z \in \mathbb{C}$,

$z^{2} - 2az + 1 = (z - \alpha)(z - \beta), \{\alpha,\beta\} = \bigl\{a - \sqrt{a^{2} - 1}, a + \sqrt{a^{2} - 1}\bigr\}.$

$\square$

**Commentaire du correcteur.** Question de prise en main : deux lignes suffisent. Deux précautions
cependant. D'abord, l'énoncé demande l'égalité pour tout nombre complexe $z$ : il faut donc invoquer
la factorisation du trinôme, pas seulement dire « $\alpha$ et $\beta$ sont racines » (deux polynômes de degré $2$
ayant les mêmes racines ne sont égaux que s'ils ont même coefficient dominant — ici $1$). Ensuite, le
r $1$ céa$-$ elclsu $\alpha$, $l_{2}$ cde $>$ uq $0$ ud)ii.sscimrimpliinfiaenttouesttlel'orecsctaesidoun pdreobnloètmereqeutese $\Delta$ ra $>$ réu $0$ tiglrisâécesaànsl'hceyspsoet(hnèostea $\vert$ m $a\vert$ m $>$ en $1$ t p: o $\alpha$ uretaffi $\beta$ rsmonert
### Q2

**Stratégie.** On développe le membre de droite de Q1 et on identifie les coefficients de deux polynômes égaux.

**Rédaction.** Pour tout $z \in \mathbb{C}$,

$(z - \alpha)(z - \beta) = z^{2} - (\alpha + \beta)z + \alpha\beta.$

Cette expression coïncide avec $z^{2} -2az +1$ pour tout $z$ : par unicité des coefficients d'un polynôme,
on identifie
$\alpha + \beta = 2a$ et $\alpha\beta = 1.$
$\square$

**Commentaire du correcteur.** Ce sont les relations coefficients-racines, qu'on peut aussi citer
directement. Conséquence immédiate à garder en tête : $\alpha\beta = 1$ interdit à $\alpha$ et $\beta$ d'être nuls, et impose
$\beta = 1/\alpha$. C'est cette relation, et non les expressions explicites de Q1, qui sert dans les questions Q3,
Q4 et Q11.
### Q3

**S** de **t** u **ra** x **t** m **ég** o **i** d **e** u**.** lesLà'hyvaplootihrè $1$ s.eO $\alpha$ n $\beta$ e $=$ n $1$ déddounitne $\beta \vert=\alpha\vert\alpha\vert\beta$, $\vert$ p $=$ uis $1$; $2a$ co $=$ mb $\alpha$ in $+$ ée $\alpha$ à $=\vert\alpha2\vert R\geq e(1\alpha)$ e,te $\vert$ t $\beta$ e $\vert$ n $\geq$ fin $1$, $\vert a$ e $\vert$ ll $\leq$ e f $1$ orpcaerlelas

majoration de la partie réelle par le module. On rédige l'argument sans utiliser le fait que $\alpha$ et $\beta$
sont réels, pour qu'il ne repose que sur Q2.

**Rédaction.** D'après Q2, $\alpha\beta = 1$, donc $\vert\alpha\vert\vert\beta\vert = \vert\alpha\beta\vert = 1$.
DonScu $\vert$ p $\alpha$ p $\vert$ o $=$ so $1$ n,se $\vert$ t $\alpha\vert$ p $\geq$ ar $1$ sueitte $\vert\beta\vert\vert\beta\geq\vert =1$. $1$ S$/$ i $\vert\alpha$ l' $\vert$ o $=$ n a $1$ va:it $\vert\alpha\vert > 1$, alors $\vert\beta\vert = 1/\vert\alpha\vert < 1$, ce qui contredit $\vert\beta\vert \geq 1$.

$\vert\alpha\vert = \vert\beta\vert = 1.$

dC'oamprmèseQ $\vert\alpha$ 2 $\vert$, $= 1$, on a $\alpha\alpha = \vert\alpha\vert^{2} = 1$, et comme $\alpha\beta = 1$ avec $\alpha /= 0$, on obtient $\beta = 1/\alpha = \alpha$. Alors,

$2a = \alpha + \beta = \alpha + \alpha = 2Re(\alpha),$

donc $a = Re(\alpha)$. Or pour tout nombre complexe $z$ on a $\vert Re(z)\vert \leq \vert z\vert$; d'où

$\vert a\vert = \vert Re(\alpha)\vert \leq \vert\alpha\vert = 1.$

$\square$

**C** e $\vert\alpha$ t **o** $\vert$ e $\vert$ **m** $\beta$ ll $\vert$ e **m** $=$ se **e** $1$ **n** p **t** $\Rightarrow$ r **a** o **i** u **r** $\vert$ v $\alpha$ **e** e $\vert =$ p **d** r **u** o $\vert\beta$ p **c** $\vert$ r **o** e $=$ m **rr** $1$ e **e** n» **c** t **t** ép **e** va **u** ird **r** e**.** l'natbLeseuaurpdpieèog(ieonutedsetne ndmeeuplctarisopillri'eaécnrlt'iirlmeesp:ilcni'céeagsttaiolpintoéus«rt $\vert\alpha$ a $\vert\alpha$ n $\vert\vert$ t $\geq$ e $\geq$ l $1$ lee $1$ qtue $\vert\beta$'to $\vert$ n $\vert\geq\beta$ d $\vert1$ em $\geq$, caen $1$ qdueet,i

v $a$ dao $=$ lnanb $R$ ele $e1($ u $\alpha=$ n$)$ i;q $\vert$ u $\alpha$ sae $\vert\vert$ nm $\beta$ se $\vert$ cn $\geq$ ettts $\vert\alpha$ eu $\vert$ rh $\geq$ lyepc $1$ oe)tr.hcSèleseecu,onnlaidtécp.oEonicnnlfiutnsdi,oé $a$ nlicetasottmr:béleeelrappiaatsr.shaygepodtehè $\vert\alpha$ se $\vert$, $=$ ce $1$ quài $\beta$ re $=$ nd $\alpha$ léugtitiliimsee $\alpha$ l'é $=$ cri $1$ t$/$ u $\alpha$ re,
### Q4

**Stratégie.** C'est la contraposée de Q3, appliquée à $\vert a\vert > 1$.

**Rédaction.** La question Q3 établit l'implication

$\bigl(\vert\alpha\vert \geq 1$ et $\vert\beta\vert \geq 1\bigr) =\Rightarrow \vert a\vert \leq 1.$

Ppraorbclèomnter,aposition, $\vert a\vert > 1$ entraîne : $\vert\alpha\vert < 1$ ou $\vert\beta\vert < 1$. Comme $\vert a\vert > 1$ par hypothèse générale du

$\vert\alpha\vert < 1$ ou $\vert\beta\vert < 1.$
$\square$

**R** $\vert$ C $\beta$ o **e** $\vert$ m **m** $<$ m **a** $1$ e **r**. **q** $\alpha$ Q **u** u **e** eis**.** tttLereéàseléd(ceQhua1xn)gceeatrsnlneosennpnoeumulvs(eQdn2et) $\alpha$,seoenptrr $\beta$ oe,dtiuoeninrdepresaiumqtuudelotanncésmupenptos:er $\vert\alpha\vert\vert\alpha\vert\beta\vert\vert<=1$, $1$ ceinqteurediftai $\vert$ t $\alpha$ l $\vert$'é $<$ non $1$ ceét.

$\alpha \in ] - 1,1[ \backslash\{0\},$ donc $0 < 1 - \alpha^{2} < 1.$

Cette remarque justifie toutes les divisions par $1 - \alpha^{2}$ des questions Q11 à Q19.

**Commentaire du correcteur.** Une contraposi $\surd$ tion s'annonce. La faute à éviter est de « montrer
» Q4 en repartant des expressions explicites $a \pm a^{2} - 1$ : c'est possible, mais l'énoncé écrit « en
déduire », donc attend l'usage de Q3. En revanche, il est utile de noter séparément — comme cidessus — que $\alpha$ ne peut être nul et que $1 - \alpha^{2} > 0$ : ces deux faits sont utilisés implicitement dans
toute la suite, et les omettre laisse des divisions non justifiées.

$Im$

$\vert z\vert = 1 \alpha + \beta = 2a$, $\alpha\beta = 1$

$\frac{1}{a = 2}\sqrt{3} Re$

$\beta = 2 +$

$\sqrt{3}$
$\alpha = 2 -$

**Figure 1** – Position des deux racines de $z^{2} - 2az + 1$ pour $a = 2$ (question Q5). Elles sont réelles,
inverses l'une de l'autre : l'une est strictement à l'intérieur du disque unité, l'autre strictement à
l'extérieur. La question Q3 dit exactement que le cas « toutes deux hors du disque ouvert » forcerait
les deux racines sur le cercle, donc $\vert a\vert \leq 1$.
### Q5

**Stratégie.** On applique la formule de Q1 avec $a = 2$.

$\sqrt{3}_{2}\sqrt{3}_{2}\sqrt{3}\surd$
**Rédaction.** $\surd$ our $a = 2$, $a -\surd1$ , donc $\surd$ le racines de $z - 4z + 1$ sont $2 -$ et $\surd +$ .
$\frac{P}{3} \frac{=}{3} \frac{s}{3} \frac{2}{3}$
Comme $1 < < 2$, on a $0 < 2 - < 1$ et $2 + > 1$ : la racine de module $< 1$ est $2 -$ . Avec
la convention $\vert\alpha\vert < 1$ de l'énoncé,

$\sqrt{3}\surd$
$\alpha = 2 - 3 \approx 0,27$ et $\beta = 2 + \approx 3,73.$

On vérifie : $\alpha + \beta = 4 = 2a$ et $\alpha\beta = 4 - 3 = 1$, conformément à Q2. $\square$

$\sqrt{3} \sqrt{3}$
**Commentaire du correcteur.** La vérification $\alpha\beta = (2 - )(2 + ) = 1$ coûte une ligne
et sécurise la question; elle $\surd$ rt d'ailleurs de contrôle en Q19. L'erreur à ne pas commettre est
$\frac{se}{3}$
dp'oautrtrtiobuuteer llae snuoimte, $\alpha$ doàn $2$ c $+$ Q19 do:nlanecroanitveunntiroénsu $\vert$ l $\alpha$ ta $\vert$ t $<$ fa $1$ uxes(teptonséégeajtuifs,tpeuaipsqruèse c $1$ e$-$ tte $\beta q_{2}$ u $<$ es $0$ t)io.n et vaut

**Partie II — Calcul d'une intégrale**

**II.1 — Une première expression en série trigonométrique**
### Q6

t **S** r **t** ia **r** n **a** g **té** u **g** la **i** i **e** r**.** e séLpearceosliensudseeusxt ebtorinntéerpdairt l $1$'aennnuvlaalteiuorn.absolue, alors que $\vert a\vert > 1$ : la seconde inégalité

**Rédaction.** Soit $t \in \mathbb{R}$. On a $\vert cost\vert \leq 1$, donc

$\vert a - cost\vert \geq \vert a\vert - \vert cost\vert \geq \vert a\vert - 1 > 0$

puisque $\vert a\vert > 1$. Ainsi
$\mathbb{R}$
$\frac{\forall t \in , a - cost /= 0.}{signe constant : si a >}$

Plus précisément, $a - cost$ garde un $1$, $a - cost \geq a - 1 > 0$; si $a < -1$,
$a - cost \leq a + 1 < 0$. $\square$

**Commentaire du correcteur.** Question de contrôle, mais qui conditionne tout le problème :
c'est elle qui rend $f$ définie sur $\mathbb{R}$ tout entier, et donc les intégrales convergentes. Le piège serait de
ncnaéesgtadrta'iuvitnee,rccoqfu.upela. lerecmaasr $a$ qu $>$ e d $1$ e:Ql'1h8y)p.oLth'éècsreituesrte $\vert$ a $a$ v $\vert$ e $>$ c la $1$,seetco $a$ nd $<$ e $-$ in $1$ égeasltitépotsrsiaibnlgeu(lal'iirnetétgrraaitlee elesst daleourxs
### Q7

**Stratégie.** Trois vérifications indépendantes : continuité par quotient (le dénominateur ne s'annule
pas d'après Q6), parité et périodicité par celles du cosinus.

**Rédaction.** Notons $u : t \mapsto a - cost$.
— Continuité. La fonction $cos$ est continue sur $\mathbb{R}$, donc $u$ l'est aussi; d'après Q6, $u$ ne s'annule pas
sur $\mathbb{R}$. Le quotient $f = 1/u$ de fonctions continues à dénominateur ne s'annulant pas est donc
continu sur $\mathbb{R}$.
— Parité. $\mathbb{R}$ est symétrique par rapport à $0$ et, pour tout $t \in \mathbb{R}$, $f(-t) = \frac{1}{a - cos(-t)} = \frac{1}{a - cost} =$

$f(t)$ car $cos$ est paire. Donc $f$ est paire.
— Périodicité. Pour tout $t \in \mathbb{R}$, $f(t+2\pi) = \frac{1}{a - cos(t + 2\pi)} = f(t)$ car $cos$ est $2\pi$-périodique. Donc

$f$ est $2\pi$-périodique.
$f$ est continue, paire et $2\pi$-périodique sur $\mathbb{R}.$

$\square$

$\frac{1}{a-1} = 1$

$)t($
$f$
$\frac{1}{a+1} = \frac{1}{3}$

$-2\pi -\pi 0 \pi 2\pi$
$t$

**Figure 2** – Graphe de $f : t \mapsto \frac{1}{a-cost}$ pour $a = 2$. La fonction est partout définie (Q6), continue,
paire (symétrie par rapport à l'axe des ordonnées) et $2\pi$-périodique (Q7); elle varie entre $\frac{1}{a+1} = \frac{1}{3}$
(atteint en $t = \pi [2\pi]$) et $\frac{1}{a-1} = 1$ (atteint en $t = 0 [2\pi]$). C'est cette régularité qui autorise le
théorème de Dirichlet en Q9.

**Commentaire du correcteur.** Les trois propriétés sont exactement les hypothèses des questions
suivantes : la continuité et la $2\pi$-périodicité pour appliquer le théorème de Dirichlet (Q9), la parité
pour annuler les coefficients $b_{n}$. Il faut donc les démontrer, pas les affirmer — en particulier la
continuité, dont l'argument (« dénominateur ne s'annulant pas ») est précisément le contenu de Q6.
### Q8

**Stratégie.** On rappelle les définitions du cours pour une fonction $T$-périodique continue par morceaux, avec ici $T = 2\pi$ donc $\omega = 2\pi/T = 1$. On profite de la parité établie en Q7 pour signaler la
nullité des $b_{n}$, qui servira en Q9.

**Rédaction.** La fonction $f$ est $2\pi$-périodique et continue (Q7), donc continue par morceaux : ses
coefficients de Fourier trigonométriques sont définis. Avec $T = 2\pi$ et $\omega = \frac{2\pi}{T} = 1$, le cours donne

$a_{0} = \frac{1}{2\pi} \int_{0}^{2\pi} f(t)dt, \forall n \geq 1, a_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f(t)cos(nt)dt, \forall n \geq 1, b_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f(t)sin(nt)dt.$

( $a_{0}$ est la valeur moyenne de $f$ sur une période.)
Ajoutons une conséquence de la parité, utile ensuite. La fonction $t \mapsto f(t)sin(nt)$ est impaire
(produit d'une fonction paire et d'une fonction impaire) et $2\pi$-périodique; l'intégrale d'une fonction
périodique sur une période ne dépend pas de l'origine choisie, donc

$b_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f(t)sin(nt)dt = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t)sin(nt)dt = 0$ pour tout $n \geq 1.$

$\square$

**Commentaire du correcteur.** Deux facteurs à ne pas confondre : $\frac{1}{2\pi}$ pour $a_{0}$, $\frac{1}{\pi}$ pour $a_{n}$ avec
$n \geq 1$. C'est la convention du programme TSI ( $a_{0}$ = valeur moyenne, $a_{n} = \frac{2}{T} \int_{0}^{T} f cos(n\omega t)$), et
c'est elle qui rend cohérentes la majoration de Q17d) et la formule de Q18 — avec la convention «
$a_{0} = \frac{1}{\pi} \int$ », le résultat de Q18 serait faux d'un facteur $2$ pour $n = 0$. Il vaut la peine d'écrire dès
ici $b_{n} = 0$ : cela évite d'y revenir en Q9 et montre qu'on a lu la parité comme une information, pas
comme un ornement.
### Q9

**Stratégie.** On applique le théorème de Dirichlet. Il faut vérifier ses hypothèses : $f$ est $2\pi$-périodique
et de classe $\mathcal{C}^{1}$ par morceaux — elle est même de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$. Comme $f$ est de plus continue,
sa régularisée est $f$ elle-même, et la série de Fourier converge vers $f$ en tout point. Les $b_{n}$ étant nuls
(Q8), il ne reste que les cosinus.

**Rédaction.** La fonction $u : t \mapsto a - cost$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ et ne s'y annule pas (Q6); donc
$f = 1/u$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$. En particulier $f$ est continue et de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$, donc a fortiori
de classe $\mathcal{C}^{1}$ par morceaux, et elle est $2\pi$-périodique (Q7).
la réLgeutlahréiosréèe $m_{\frac{1}{2}}$ e $li$ d $me_{h}D_{\rightarrow}i_{0}$ r $\bigl($ ic $f$ h $($ l $t$ e $+$ t s $h$'a$)$ p $+$ pl $f$ iq $($ u $t$ e$-$: $h$ la$)\bigr)$ s,éqriueidveauFtou $f$ r $($ i $t$ e$)$ r pdueis $f$ quceon $f$ veersgteceonnttionuute.pAoiunttre $t$ m $\in$ en $\mathbb{R}$ tvdeirts,

pour tout $t \in \mathbb{R}$,

$f(t) =_{N\rightarrow}lim_{+\infty}S_{N}(f)(t) =_{N\rightarrow}lim_{+\infty}\Bigl(a_{0} + \sum_{n=1}^{N}\bigl(a_{n} cos(nt) + b_{n} sin(nt)\bigr)\Bigr).$

Or $b_{n} = 0$ pour tout $n \geq 1$ (Q8, parité de $f$). Il reste, en convenant que le terme d'indice $n = 0$ de
la somme est $a_{0} cos(0 \cdot t) = a_{0}$,

$\forall t \in \mathbb{R}, f(t) = \sum_{n=0}^{+\infty}a_{n} cos(nt).$

$\square$

**Commentaire du correcteur.** Trois écueils. Premièrement, le théorème de Dirichlet exige la
classe $\mathcal{C}^{1}$ par morceaux : l'affirmer sans le justifier, alors que la justification tient en une ligne
(quotient de fonctions $\mathcal{C}^{\infty}$ à dénominateur non nul), c'est perdre l'hypothèse pivot. Deuxièmement,
la conclusion du théorème porte sur la régularisée ; on ne peut écrire « la série converge vers $f(t)$ »
qu'après avoir dit que $f$ est continue. Troisièmement, l'écriture $\sum_{n\geq0} a_{n} cos(nt)$ compacte le terme
constant $a_{0}$ dans la somme : c'est légitime car $cos(0) = 1$, mais il faut avoir en tête que $a_{0}$ n'est pas
donné par la même formule intégrale que les autres (Q8).

**II.2 — Une seconde expression en série trigonométrique**
### Q10

**Stratégie.** On exprime $cost$ par les formules d'Euler et on multiplie numérateur et dénominateur
par $2e^{it}$, qui est non nul, pour faire apparaître le trinôme de la partie I évalué en $z = e^{it}$.

**Rédaction.** Soit $t \in \mathbb{R}$. La formule d'Euler donne $cost = \frac{e^{it}+e^{-it}}{2}$, donc

$2e^{it}\bigl(a - cost\bigr) = 2ae^{it} - e^{it}\bigl(e^{it} + e^{-it}\bigr) = 2ae^{it} - e^{2it} - 1 = -\Bigl(\bigl(e^{it}\bigr)^{2} - 2ae^{it} + 1\Bigr).$

Le nombre $a-cost$ est non nul (Q6) et $2e^{it} /= 0$; le membre de gauche est donc non nul, et le trinôme
$(e^{it})^{2} - 2ae^{it} + 1$ aussi. En inversant l'égalité ci-dessus :

$\frac{1}{2e^{it} (a - cost)} = \frac{-1}{(e^{it})^{2} - 2ae^{it} + 1},$

puis en multipliant par $2e^{it}$ :

$\forall t \in \mathbb{R}, \frac{1}{a - cost} = \frac{-2e^{it}}{(e^{it})^{2} - 2ae^{it} + 1}.$

$\square$

**Commentaire du correcteur.** Le signe est le seul enjeu : $2ae^{it} - e^{2it} - 1$ est l'opposé de $e^{2it} -$
$2ae^{it} + 1$, d'où le $-2$ au numérateur. Une erreur ici se propage jusqu'à Q19 et donne une intégrale
négative alors que, pour $a = 2$, la fonction intégrée est positive : c'est le contrôle de cohérence à
garder en tête. Il faut aussi justifier que le dénominateur de droite ne s'annule pas — ce qui découle
de Q6 — sinon l'écriture n'a pas de sens.
### Q11

**Stratégie.** La première égalité s'obtient en appliquant la factorisation de Q1 au nombre complexe
$z = e^{it}$. Pour la seconde, on décompose la fraction rationnelle $z \mapsto \frac{-2z}{(z-\alpha)(z-\beta)}$ en éléments simples,
en utilisant $\beta = 1/\alpha$ (Q2) pour n'écrire le résultat qu'en fonction de $\alpha$; on substitue ensuite $z = e^{it}$
et on multiplie le premier terme par $e^{-it}/e^{-it}$ pour retrouver la forme demandée.

**Rédaction.** Première égalité. D'après Q1 appliqué à $z = e^{it}$, $(e^{it})^{2} -2ae^{it} +1 = (e^{it} -\alpha)(e^{it} -\beta)$;
en reportant dans Q10,
$\forall t \in \mathbb{R}, \frac{1}{a - cost} = \frac{-2e^{it}}{(e^{it} - \alpha)(e^{it} - \beta)}.$

Seconde égalité. D'après Q2, $\alpha /= 0$ et $\beta = \frac{1}{\alpha}$. Pour $z \in \mathbb{C}$ tel que $z /= \alpha$ et $z /= \beta$,

$(z-\alpha)(z-\beta) = (z-\alpha)\Bigl(z-\frac{1}{\alpha}\Bigr) = \frac{(z - \alpha)(\alpha z - 1)}{\alpha},$ donc $\frac{-2z}{(z - \alpha)(z - \beta)} = \frac{-2\alpha z}{(z - \alpha)(\alpha z - 1)}.$

Cherchons $A,B \in \mathbb{C}$ tels que $\frac{-2\alpha z}{(z - \alpha)(\alpha z - 1)} = \frac{A}{z - \alpha} + \frac{B}{\alpha z - 1}$, c'est-à-dire $-2\alpha z = A(\alpha z - 1) +$

$B(z-\alpha)$ pour tout $z$. En $z = \alpha$ : $-2\alpha^{2} = A(\alpha^{2}-1)$, donc $A = \frac{-2\alpha^{2}}{\alpha^{2} - 1} = \frac{2\alpha^{2}}{1 - \alpha^{2}}$ (licite car $1-\alpha^{2} /= 0$,

cf. remarque de Q4). En $z = \frac{1}{\alpha}$ : $-2 = B\Bigl(\frac{1}{\alpha} - \alpha\Bigr) = B \frac{1 - \alpha^{2}}{\alpha}$, donc $B = \frac{-2\alpha}{1 - \alpha^{2}}$. Ainsi

$\frac{-2z}{(z - \alpha)(z - \beta)} = \frac{2\alpha^{2}}{(1 - \alpha^{2})(z - \alpha)} - \frac{2\alpha}{(1 - \alpha^{2})(\alpha z - 1)} = \frac{2\alpha}{1 - \alpha^{2}} \bigl(\frac{\alpha}{z - \alpha} + \frac{1}{1 - \alpha z}\bigr).$

OEnnfipnr,eenndm $z$ u $=$ lti $ep^{i}l^{t}$ ia:nct'ensutmliécriatetecuarre $\vert$ t $e^{i}d^{t}$ é $\vert$ n $=$ om $1$ intaanteduisr qduuep $\vert$ r $\alpha$ e $\vert$ m $<$ ier $1$ teetrm $\vert\beta$ e $\vert$ p $>$ ar $1e,^{-}d^{i}o^{t}$ n(cno $en^{it}$ n$/=$ ul $\alpha$), et $e^{it} /= \beta$.

$\frac{\alpha}{e^{it} - \alpha} = \frac{\alpha e^{-it}}{1 - \alpha e^{-it}}.$

D'où, pour tout $t \in \mathbb{R}$,

$\frac{1}{a - cost} = \frac{2\alpha}{1 - \alpha^{2}} \bigl(\frac{\alpha e^{-it}}{1 - \alpha e^{-it}} + \frac{1}{1 - \alpha e^{it}}\bigr).$

$\square$

**Commentaire du correcteur.** La décomposition en éléments simples est le seul point technique.
Trois précautions : ne pas oublier de justifier $1 - \alpha^{2} /= 0$ (Q4) avant de diviser; vérifier que $e^{it}$ n'est
n $t$ i $=\alpha0$ npio $\beta$ urav $a$ an $=$ t $2$ d,e $\alpha$ su $=$ bs $2$ ti$-$ tu $\surd e_{\frac{r,}{3}}$ c:elequmeemdobnrneed $\vert$ e $\alpha$ g $\vert$ a $<$ uc $1$ he $<$ v $\vert$ a $\beta$ u $\vert$ t; $1$ e,tlceomntermôlberrelederédsuroltiatet$,_{\frac{2\alpha}{1-\alpha^{2}}}$ par e $\cdot x_{\frac{\alpha+1-\alpha}{1-\alpha}}$ emple $\cdot$ e $n_{\frac{1}{1}}$

— le calcul se mène en trois lignes et vaut bien $1$. Ce contrôle numérique coûte peu et détecte
immédiatement une erreur de signe.
### Q12

**Stratégie.** Question de cours sur la série géométrique, cas particulier de série entière.

e $($ **R** $z$ st $é_{n}$ **d**$)$ b **a** no **c** r'en **t** s **i** ét **o** e **n** pe**.** atslbaLoasrénsrééireei.ecSoeonnnvtierèrargeyeo $\sum_{n\geq0}$ n(sédreiec $z$ o $g^{n}$ névoaemrtgéoteurnsicqesueeessdtceoderoffianiccsioenntdseégmaoudxuàle $1<$. P $1$ o)u;rp $\vert$ o $z$ u $\vert$ r $<\vert z1\vert$ l $>$ a s $1$ uiltaes $($ u $zi^{n}$ te$)$

$R = 1,$

et pour tout $z \in \mathbb{C}$ tel que $\vert z\vert < 1$, $+_{\infty}$

$\sum_{n=0}^{n}z = \frac{1}{1 - z}.$

$\square$

**Commentaire du correcteur.** Il faut donner les deux réponses demandées — le rayon et la
sg $z$ or $=$ âmcme $\alpha e$ e $à_{it}$— $\vert\alpha$ n $e$'e $e^{\pm}$ s $t^{i}t^{t}$ p $\vert$ pr $=$ aécs $\vert$ i $\alpha$ sreé $\vert$ re $<$ l.le $1$ d. oSmiganianleerdqeuv'iallisd'aitgéit $\vert z$ d $\vert$'u $<$ ne $1$ s:érci'eesdtecveattreiacbolendciotmiopnleqxuei essetrautviélerifiicéie, peunisQqu13e
### Q13

**Stratégie.** On applique Q12 aux deux nombres complexes $z_{1} = \alpha e^{-it}$ et $z_{2} = \alpha e^{it}$, tous deux de
dmeoudxu:leo $\vert$ n $\alpha\vert$ so $<$ m $1$ m.ePuteisrmone ràegterromupeeeltesonderuexcosnénriaeîsto $eb_{in}t_{t}$ en $+$ u $e$ e $s_{-},_{in}c_{t}$ e $=$ qu $2$ i $c$ e $o$ st $s($ l $n$ ic $t$ i$)$ t.e car elles convergent toutes

**Rédaction.** Soit $t \in \mathbb{R}$. On a $\vert\alpha e^{-it}\vert = \vert\alpha e^{it}\vert = \vert\alpha\vert < 1$, donc Q12 s'applique aux deux :

$+\infty +\infty$
$\frac{1}{1 - \alpha e^{-it}} = \sum_{n=0}^{n}\alpha e^{-int}$ et $\frac{1}{1 - \alpha e^{it}} = \sum_{n=0}^{n}\alpha e^{int},$

lmesuldteipulxiasnétrileaspérteamntièarebséoglaulmitéenptacro $\alpha$ n $ev_{-}$ e $r_{it}$ ge:ntes (série géométrique de raison de module $\vert\alpha\vert < 1$). En

$+\infty$
$\frac{\alpha e^{-it}}{1 - \alpha e^{-it}} = \sum_{n=0}^{n+1}\alpha e^{-i(n+1)t}.$

D'où la première égalité demandée :

$+\infty +\infty$
$\frac{\alpha e^{-it}}{1 - \alpha e^{-it}} + \frac{1}{1 - \alpha e^{it}} = \sum_{n=0}^{n+1}\alpha e^{-i(n+1)t} + \sum_{n=0}^{n}\alpha e^{int}.$

Les deux séries convergent; leur somme est donc la limite de la somme des sommes partielles, et on
peut réindexer la première par $m = n + 1$ :

$+\infty +\infty +\infty +\infty$
$\sum_{n=0}^{n+1}\alpha e^{-i(n+1)t} = \sum_{m=1}^{m}\alpha e^{-imt}, \sum_{n=0}^{n}\alpha e^{int} = 1 + \sum_{m=1}^{m}\alpha e^{imt}.$

En additionnant (linéarité de la limite, les deux séries étant convergentes) :

$+\infty +\infty +\infty +\infty$
$\sum_{m=1}^{m}\alpha e^{-imt} + 1 + \sum_{m=1}^{m}\alpha e^{imt} = 1 + \sum_{m=1}^{m}\alpha \bigl(e^{imt} + e^{-imt}\bigr) = 1 + 2\sum_{m=1}^{m}\alpha cos(mt).$

Finalement, pour tout $t \in \mathbb{R}$,

$+\infty +\infty +\infty$
$\frac{\alpha e^{-it}}{1 - \alpha e^{-it}} + \frac{1}{1 - \alpha e^{it}} = \sum_{n=0}^{n+1}\alpha e^{-i(n+1)t} + \sum_{n=0}^{n}\alpha e^{int} = 1 + 2\sum_{n=1}^{n}\alpha cos(nt).$

$\square$

**Commentaire du correcteur.** Le point à ne pas escamoter est le regroupement des deux séries :
additionner terme à terme deux séries n'est licite que si l'on sait déjà qu'elles convergent (ici : séries
gsoémomméetrcioqmuems edneceraaiusornandge $m$ mo $=$ du $1$ leap $\vert\alpha$ rè $\vert$ s $<$ réi $1$ n)d. eLxeatsieocno,nlda speicèognedeestcolentdieénctaluangetedr'minediccoens:tlaantpr $1$ em(riaènrge

$n = 0$) — c'est de là que vient le « $1+$ » du membre de droite, et non d'une simplification miraculeuse.
Enfin, $\alpha$ est réel : c'est ce qui permet d'écrire $\alpha^{m}(e^{imt} + e^{-imt}) = 2\alpha^{m} cos(mt)$ sans conjuguer $\alpha$.

### Q14

**Stratégie.** On reporte Q13 dans Q11 et on distribue la constante $\frac{2\alpha}{1-\alpha^{2}}$.

**Rédaction.** D'après Q11 puis Q13, pour tout $t \in \mathbb{R}$,

$f(t) = \frac{1}{a - cost} = \frac{2\alpha}{1 - \alpha^{2}} \Bigl(1 + 2\sum_{n=1}^{n}^{+\infty}\alpha cos(nt)\Bigr) = \frac{2\alpha}{1 - \alpha^{2}} + \sum_{n=1}^{+\infty} \frac{4\alpha^{n+1}}{1 - \alpha^{2}} cos(nt),$

la multiplication d'une série convergente par une constante étant licite (linéarité). En posant

$\gamma_{n} = \left\{\right\}\frac{4\alpha^{n+1}}{1 - \alpha^{2}}$ si $n \geq 1,$

$\right\}\left\{\frac{2\alpha}{1 - \alpha^{2}}$ si $n = 0,$

et en notant que le terme constant s'écrit $\gamma_{0} cos(0 \cdot t)$, on obtient

$\forall t \in \mathbb{R}, f(t) = \sum_{n=0}^{+\infty}\gamma_{n} cos(nt).$

$\square$

**Commentaire du correcteur.** Le facteur $2$ qui distingue $\gamma_{0}$ des autres $\gamma_{n}$ vient du regroupement
$e^{int} + e^{-int} = 2cos(nt)$, valable pour $n \geq 1$ seulement : le terme d'indice $0$ n'est présent qu'une fois.
C'est le pendant exact de la dissymétrie $a_{0}$/ $a_{n}$ de Q8, et c'est ce qui fait que la formule de Q18
vaut pour tout $n \in \mathbb{N}$ sans exception. Vérificatio $n_{\surd}$ tile : pour $n = 0$, $\gamma_{0} = \frac{2\alpha}{1-\alpha^{2}}$ est bien la valeur
moyenne annoncée, et pour $a = 2$ elle vaut $\frac{2 2-}{1- 7-4 )}^{\left( \frac{u}{\surd3}}\frac{)}{3} = \surd\frac{1}{3} \approx 0,577$, compatible avec le graphe de

Q7 (moyenne entre $1/3$ et $1$).
### Q15

**Stratégie.** $\vert\gamma_{n}\vert$ est, à une constante près, le terme général d'une série géométrique de raison $\vert\alpha\vert < 1$.

**Rédaction.** D'après la remarque de Q4, $0 < \vert\alpha\vert < 1$ et $1 - \alpha^{2} > 0$. Pour $n \geq 1$,

$\vert\gamma_{n}\vert = \frac{4\vert\alpha\vert^{n+1}}{1 - \alpha^{2}} = \frac{4\vert\alpha\vert}{1 - \alpha^{2}} \vert\alpha\vert^{n}.$

La série $\sum_{n\geq1} \vert\alpha\vert^{n}$ est une série géométrique de raison $\vert\alpha\vert \in [0,1[$, donc convergente. Par produit
pnaartulrae.coDnosntacnte $\frac{4\vert\alpha\vert}{1-\alpha^{2}}$, la série $\sum_{n\geq1} \vert\gamma \vert$ converge; l'ajout du terme $\vert\gamma_{0}\vert$ (un réel) ne change pas la
$\sum_{n\geq0}^{n}\gamma_{n}$ converge absolument.

$\square$

**Commentaire du correcteur.** Question courte, mais c'est la moitié de l'hypothèse du théorème
admis : sans elle, l'identification des deux développements en Q16–Q18 est impossible. On veillera
àmoédcruilrees. $\vert\alpha\vert$ et non $\alpha$ : $\alpha$ peut être négatif (cas $a < -1$), et la convergence absolue porte sur les

**II.3 — Conclusion**
### Q16

**Stratégie.** Les deux développements de Q9 et Q14 convergent en tout point vers le même réel
$f(t)$; on soustrait les sommes partielles, ce qui est licite pour deux séries convergentes, et on passe
à la limite.

**Rédaction.** Soit $t \in \mathbb{R}$ fixé. D'après Q9, la série $\sum_{n\geq0} a_{n} cos(nt)$ converge et sa somme vaut $f(t)$;
d'après Q14, la série $\sum_{n\geq0} \gamma_{n} cos(nt)$ converge et sa somme vaut $f(t)$. Pour tout $N \in \mathbb{N}$,

$\sum_{n=0}^{N}u_{n} cos(nt) = \sum_{n=0}^{N}a_{n} cos(nt) - \sum_{n=0}^{N}\gamma_{n} cos(nt).$

Llimesitdee,ulax ssuoimtemdeesspsaormtimelelesspdaurtmielelmesbdrue dmeemdrborietedceognavuercgheenctoqnuvaerngde $N$ et $\rightarrow +\infty$; par linéarité de la

$\sum_{n=0}^{+\infty}u_{n} cos(nt) = f(t) - f(t) = 0.$

Ceci vaut pour tout réel $t$ :
$\forall t \in \mathbb{R}, \sum_{n=0}^{+\infty}u_{n} cos(nt) = 0.$

$\square$

**Commentaire du correcteur.** On ne peut soustraire deux séries que si l'on sait qu'elles
convergent — c'est le cas ici, mais il faut le dire, et citer Q9 et Q14 comme sources. Noter aussi que
la conclusion est valable **pour tout** $t$ : c'est la seconde hypothèse du théorème admis, et l'oubli du
quantificateur en fait une affirmation vide.
### Q17 a)

**Stratégie.** On dérive la relation de périodicité, ce qui est possible puisque la fonction est de classe
$\mathcal{C}^{1}$.

**Rédaction.** Soit $g : \mathbb{R} \rightarrow \mathbb{R}$ de classe $\mathcal{C}^{1}$ et $T$-périodique, $T > 0$. Par hypothèse,

$\forall t \in \mathbb{R}, g(t + T) = g(t).$

Les deux membres sont des fonctions dérivables de $t$; en dérivant, et en appliquant la règle de
dérivation d'une composée au membre de gauche ( $t \mapsto t + T$ a pour dérivée $1$),

$\forall t \in \mathbb{R}, g^{\prime}(t + T) \times 1 = g^{\prime}(t).$

Donc $g^{\prime}$ est $T$-périodique sur $\mathbb{R}$.

La dérivée d'une fonction $\mathcal{C}^{1}$ et $T$-périodique est $T$-périodique.

$\square$

**Commentaire du correcteur.** Question très courte, dont l'unique difficulté est de ne pas oublier
la dérivée de la fonction intérieure $t \mapsto t + T$ (qui vaut $1$, d'où l'absence de facteur parasite).
L'hypothèse $\mathcal{C}^{1}$ sert à garantir que $g^{\prime}$ existe partout; la conclusion sera appliquée à $f^{\prime}$ et $f^{\prime\prime}$ en
Q17c) pour annuler les termes tout intégrés.
### Q17 b)

**Stratégie.** $f$ est le quotient de deux fonctions de classe $\mathcal{C}^{\infty}$ dont le dénominateur ne s'annule pas
(Q6).

**Rédaction.** La fonction $u : t \mapsto a - cost$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ comme somme d'une constante
et de $-cos$. D'après Q6, $u(t) /= 0$ pour tout $t \in \mathbb{R}$. Le théorème sur les opérations : l'inverse d'une
fonction de classe $\mathcal{C}^{k}$ ne s'annulant pas est de classe $\mathcal{C}^{k}$. Donc

$f = \frac{1}{u}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R},$ en particulier de classe $\mathcal{C}^{2}.$

Pour mémoire, un calcul direct donne $f^{\prime}(t) = \frac{-sint}{(a - cost)^{2}}$, expression bien définie sur $\mathbb{R}$, et $f^{\prime\prime}$ s'en

déduit de même; $f^{\prime\prime}$ est continue sur $\mathbb{R}$. $\square$

**Commentaire du correcteur.** On demande $\mathcal{C}^{2}$ ; démontrer $\mathcal{C}^{\infty}$ ne coûte pas plus cher et évite
d'avoir à dériver deux fois explicitement. L'argument repose entièrement sur Q6 : sans la nonannulation du dénominateur, $f$ ne serait même pas définie. La continuité de $f^{\prime\prime}$ (incluse dans « $\mathcal{C}^{2}$
») sera utilisée en Q17e) pour affirmer que $\int_{0}^{2\pi} \vert f^{\prime\prime}\vert$ est un réel fini.
### Q17 c)

**Stratégie.** Deux intégrations par parties successives sur $\int_{0}^{2\pi} f^{\prime\prime}(t)cos(nt)dt$, en dérivant à chaque
fois le facteur trigonométrique et en primitivant $f^{\prime\prime}$ puis $f^{\prime}$. Les termes tout intégrés s'annulent grâce
à la $2\pi$-périodicité de $f$ et de $f^{\prime}$ (Q17a)). Le cas $n = 0$ se traite à part.

**Rédaction.** La fonction $f$ est de classe $\mathcal{C}^{2}$ (Q17b)) et $2\pi$-périodique (Q7); d'après Q17a) appliqué
à $f$ puis à $f^{\prime}$, les fonctions $f^{\prime}$ et $f^{\prime\prime}$ sont également $2\pi$-périodiques. En particulier

$f(2\pi) = f(0)$ et $f^{\prime}(2\pi) = f^{\prime}(0).$ ( $\ast$)

Cas $n = 0$. Le membre de gauche est nul. Pour le membre de droite, $\int_{0}^{2\pi} f^{\prime\prime}(t)dt = f^{\prime}(2\pi) -$
$f^{\prime}(0) = 0$ d'après $(\ast)$. L'égalité est donc vérifiée.
Cas $n \geq 1$. On part du membre de droite. Les fonctions $f^{\prime}$ et $t \mapsto cos(nt)$ sont de classe $\mathcal{C}^{1}$ sur
le segment $[0,2\pi]$; l'intégration par parties avec $u = cos(nt)$, $u^{\prime} = -nsin(nt)$, $v^{\prime} = f^{\prime\prime}$, $v = f^{\prime}$ donne

$\int_{0}^{2\pi} f^{\prime\prime}(t)cos(nt)dt = \Bigl[f^{\prime}(t)cos(nt)\Bigr]_{0}^{2\pi} + n\int_{0}^{2\pi} f^{\prime}(t)sin(nt)dt.$

Le terme tout intégré vaut $f^{\prime}(2\pi)cos(2n\pi) - f^{\prime}(0)cos0 = f^{\prime}(2\pi) - f^{\prime}(0) = 0$ d'après $(\ast)$ (on utilise
$cos(2n\pi) = 1$ car $n$ est entier). Une seconde intégration par parties, avec $u = sin(nt)$, $u^{\prime} = ncos(nt)$,
$v^{\prime} = f^{\prime}$, $v = f$ (toutes deux $\mathcal{C}^{1}$ sur $[0,2\pi]$), donne

$\int_{0}^{2\pi} f^{\prime}(t)sin(nt)dt = \Bigl[f(t)sin(nt)\Bigr]_{0}^{2\pi} - n\int_{0}^{2\pi} f(t)cos(nt)dt = -n\int_{0}^{2\pi} f(t)cos(nt)dt,$

le terme tout intégré étant nul car $sin(2n\pi) = sin0 = 0$. En combinant,

$\prime\prime 2\pi$
$\int_{0}^{2\pi} f (t)cos(nt)dt = -n\int_{0}^{2} f(t)cos(nt)dt,$

c'est-à-dire
$2\pi \prime\prime$
$\forall n \in \mathbb{N}, n\int_{0}^{2} f(t)cos(nt)dt = -\int_{0}^{2\pi} f (t)cos(nt)dt.$

$\square$

**Commentaire du correcteur.** Trois points sensibles. (i) Les termes tout intégrés ne s'annulent
pas « parce que $sin$ et $cos$ sont périodiques » : celui de la première intégration par parties vaut
$f^{\prime}(2\pi) - f^{\prime}(0)$ et n'est nul que par la périodicité de $f^{\prime}$, c'est-à-dire par Q17a) — c'est précisément
l'objet de la question précédente, et l'oublier rend la démonstration fausse. (ii) Le cas $n = 0$ doit
être traité : le membre de gauche est alors nul, et il faut vérifier que le membre de droite l'est aussi.
(iii) L'intégration par parties exige des fonctions de classe $\mathcal{C}^{1}$ sur le segment d'intégration; c'est
acquis par Q17b).
### Q17 d)

**Stratégie.** On relie $\int_{0}^{2\pi} f cos(nt)dt$ au coefficient $a_{n}$ par Q8, puis on majore l'intégrale du membre
de droite de Q17c) par l'inégalité triangulaire intégrale, en utilisant $\vert cos(nt)\vert \leq 1$.

**Rédaction.** Soit $n \geq 1$. D'après Q8, $a_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f(t)cos(nt)dt$, donc $\int_{0}^{2\pi} f(t)cos(nt)dt = \pi a_{n}$.
La relation de Q17c) s'écrit alors

$n^{2}\pi a_{n} = -\int_{0}^{2\pi} f^{\prime\prime}(t)cos(nt)dt.$

La fonction $f^{\prime\prime}$ est continue sur $[0,2\pi]$ (Q17b)), donc l'intégrale ci-dessous est bien définie, et l'inégalité triangulaire intégrale (valable car $0 \leq 2\pi$) donne

$n^{2}\pi \vert a_{n}\vert = \vert\int_{0}^{2\pi} f^{\prime\prime}(t)cos(nt)dt\vert \leq \int_{0}^{2\pi}\vert f^{\prime\prime}(t)cos(nt)\vert dt \leq \int_{0}^{2\pi} \vert f^{\prime\prime}(t)\vert dt,$

epnarm $na_{2}$ j $\pi$ or $>$ an $0$ t : $\vert cos(nt)\vert \leq 1$ et en utilisant la croissance de l'intégrale. Comme $n \geq 1$, on peut diviser

$\forall n \geq 1, \vert a_{n}\vert \leq \frac{1}{n^{2}\pi} \int_{0}^{2\pi} \vert f^{\prime\prime}(t)\vert dt.$

$\square$

**Commentaire du correcteur.** Le facteur $\pi$ de la majoration est la signature de la convention
$a_{n} = \frac{1}{\pi} \int_{0}^{2\pi} f cos(nt)$ : c'est le contrôle qui confirme qu'on a pris la bonne définition en Q8. Deux
ppaorin $n$ t $s_{2}$ dsueprpigouseeu $n$ r $\geq$: $\vert1co$— $s(n$ c $t$ e$)\vert$ q $\leq$ ue $1$ l'édnooitncêétrperééccrisite,(ce'tesqtuilaexspeulilqeume apjoourraqtuiooni ldaumcaajlcoural)t,ioent nlae ddiivtisriioenn

de $a_{0}$.
### Q17 e)

c **S** o **t** n **r** v **a** e **t** r **é** g **g** e **i** n **e** t**.** e. PLuaism $\vert$ a $u$ jo $\vert$ ra $\leq$ ti $\vert$ o $a$ n $\vert$ d $+$ e $\vert$ Q $\gamma$ 1 $\vert$ 7edt)Qco1m5 pcaornecl $\sum$ uen $\vert at_{n}$ p $\vert$ aàr uconme pséarriaeisdoen.Riemann d'exposant $2$, donc
$n n n$

**R** $M$ **éd** es **a** t **c** u **t** n **io** r **n** é**.** el pPoossiotnifsfi $M$ ni. $=$ D' $\int_{0}^{2\pi}$ aprè $\vert fs^{\prime}Q^{\prime}(t$ 1$)$ 7 $\vert d$ d $t$)., Lpaoufrontoctuiton $n\vert\geq f^{\prime\prime}1\vert$,est continue sur le segment $[0,2\pi]$, donc

$0 \leq \vert a_{n}\vert \leq \frac{M}{\pi} \cdot \frac{1}{n^{2}}.$

La série $\sum_{n\geq1} \frac{1}{n^{2}}$ est une série de Riemann d'exposant $2 > 1$, donc convergente; par comparaison
de séri $a$ es àcotnevremrgees apbossoitliufsm,e $\sum_{n\geq1}$ nt. $\vert a_{n}\vert$ converge. L'ajout du terme $\vert a_{0}\vert$ ne change rien à la nature :
$\sum_{n\geq0} n$
Enfin, pour tout $n \in \mathbb{N}$, $u_{n} = a_{n} - \gamma_{n}$ donc, par inégalité triangulaire,

$0 \leq \vert u_{n}\vert \leq \vert a_{n}\vert + \vert\gamma_{n}\vert.$

Ldeessésréireisesà $\sum$ ter $\vert am_{n}$ e $\vert$ s(pcio-sdietsifssu,s) et $\sum\vert\gamma_{n}\vert$ (Q15) convergent, donc leur somme aussi; par comparaison

$\sum_{n\geq0}a_{n}$ et $\sum_{n\geq0}u_{n}$ convergent absolument.

$\square$

**Commentaire du correcteur.** La comparaison à une série de Riemann exige des termes positifs :
dc'ees $ft_{\prime\prime}$ posuurrquunoisoengmtreanvtaisluleffistur— $\vert a_{n}$ si $\vert$ neotnnolanmsuarjo $ar_{n}$ a.tIiol nfauesttavuisdsei.juLsatifiseercoqnudee $M$ paersttiefidnei —la lqauceosntitoinnueitsét

immédiate mais indispensable : c'est $\sum u_{n}$, pas $\sum a_{n}$, dont le théorème admis a besoin.
### Q18

**Stratégie.** Le théorème admis, dont les hypothèses ont été vérifiées en Q16 (nullité de la somme
pour tout $t$) et Q17e) (convergence absolue), donne $u_{n} = 0$ donc $a_{n} = \gamma_{n}$ pour tout $n$. On revient
alors à la définition intégrale de $a_{n}$ (Q8) en distinguant $n = 0$ et $n \geq 1$, et on constate que la formule
annoncée couvre les deux cas.

**Rédaction.** D'après Q17e) la série $\sum u_{n}$ converge absolument, et d'après Q16 on a
$\sum_{n\geq0} u_{n} cos(nt) = 0$ pour tout réel $t$. Le théorème admis donne alors

$\forall n \in \mathbb{N}, u_{n} = 0,$ c'est-à-dire $a_{n} = \gamma_{n}.$

Cas $n \geq 1$. D'après Q8, $\int_{0}^{2\pi} \frac{cos(nt)}{a-cost} dt = \pi a_{n} = \pi\gamma_{n}$, et $\gamma_{n} = \frac{4\alpha^{n+1}}{1-\alpha^{2}}$ (Q14), d'où

$\int_{0}^{2\pi} \frac{cos(nt)}{a - cost} dt = \frac{4\pi\alpha^{n+1}}{1 - \alpha^{2}}.$

Cas $n = 0$. D'après Q8, $\int_{0}^{2\pi} \frac{dt}{a-cost} = 2\pi a_{0} = 2\pi\gamma_{0}$, et $\gamma_{0} = \frac{2\alpha}{1-\alpha^{2}}$ (Q14), d'où

$\int_{0}^{2\pi} \frac{dt}{a - cost} = 2\pi \cdot \frac{2\alpha}{1 - \alpha^{2}} = \frac{4\pi\alpha}{1 - \alpha^{2}} = \frac{4\pi\alpha^{0+1}}{1 - \alpha^{2}},$

ce qui est bien la formule annoncée pour $n = 0$. Finalement

$\forall n \in \mathbb{N}, \int_{0}^{2\pi} \frac{cos(nt)}{a - cost} dt = \frac{4\pi\alpha^{n+1}}{1 - \alpha^{2}} ,$

$\sqrt{a^{2} - 1}$
o $\alpha$ ù $=\alpha a$ d$-$ és $\surd$ ig $an_{2}$ e,$-$ c $1$ omsim $a$ e $>$ co $1$ n,veetnu $\alpha =$ dep $a$ u $+$ is $\surd$ Q $a4_{2}$,$-$ ce $1$ llesid $a$ es $<$ d$-$ eu $1$ x. racines $a \pm$ qui vérifie $\vert\alpha\vert < 1\square$:

**Remarque.** Contrôles de cohérence. (i) Si $a > 1$ alors $\alpha \in]0,1[$ et l'intégrale est strictement positive
pour $n = 0$, ce qui est conforme au fait que $f > 0$ dans ce cas (Q6); si $a < -1$ alors $\alpha \in] - 1,0[$ et
l'intégrale est strictement négative pour $n = 0$, conforme à $f < 0$. (ii) La suite des intégrales tend
plveeerstsshié $0$ mogirsèétmoem,ecéaetdrqimquuiisenma'evesantittp,baàesslgaoêinvni.atnetss—e $\vert\alpha$ el $\vert l^{n}$ e :sulaffimsaaitjoàraéttiaobnliernla $1/$ c $n$ o $n^{2}$ voebrtgeennucee eanbsQol1u7e,ds)eéutlaeitchdoosnecdtornèts

**Commentaire du correcteur.** La subtilité de la question est le cas $n = 0$ : le facteur devant
$a_{0}$ n'est pas $\pi$ mais $2\pi$, et c'est exactement compensé par le fait que $\gamma_{0}$ vaut $\frac{2\alpha}{1-\alpha^{2}}$ et non $\frac{4\alpha}{1-\alpha^{2}}$.
Une copie qui traite seulement « le cas général » sans vérifier $n = 0$ affirme une formule qu'elle n'a
pas démontrée pour tous les $n \in \mathbb{N}$ demandés. Second point : il faut citer explicitement les deux
hypothèses du théorème admis et dire où elles ont été établies (Q16 et Q17e)) — c'est tout l'objet
de la partie II.3.
### Q19
$\sqrt{3}$
**Stratégie.** On applique Q18 avec $n\surd 0$ et $a = 2$, pour lequel Q5 donne $\alpha = 2 -$ . Le calcul de
$2 \frac{=}{3}_{2}$
$1 - \alpha$ demande de développer $(2 - )$ , puis on rationalise le dénominateur.

$\sqrt{3}$
**R** la **é** r **d** ac **a** i **c** n **t** e **io** d **n** e**.** moPdruelneo $<$ ns $1a$). $=$ A $2$ lo:rsl'hypothèse $\vert a\vert > 1$ est vérifiée, et d'après Q5, $\alpha = 2-$ (c'est bien

$\alpha^{2} = (2-\sqrt{3}3)\sqrt{3}^{2}= 4-\sqrt{12}4\sqrt{3}3+3 = 7-4\sqrt{3}3,$ donc $1-\alpha^{2} = 1-7+4\surd = 4\surd -6 = 2\bigl(2\surd -3\bigr).$

Notons que $2 = > 3$, donc $1 - \alpha^{2} > 0$, conformément à la remarque de Q4. D'après Q18
avec $n = 0$ : $\sqrt{3} \sqrt{3}$
$\int_{0}^{2\pi} \frac{dt}{2 - cost} = \frac{4\pi\alpha}{1 - \alpha^{2}} = \frac{4\pi(2 )}{2(2 - 3)}\surd_{\frac{-}{3}} = \frac{2\pi(2 )}{2 - 3}\surd_{\frac{-}{3}} .$

$\sqrt{3}$
On $\surd$ tionalise en multipliant numérateur et dénominateur par $2 + 3$; le dénominateur devient
$\frac{ra}{3}_{2} 2$
$(2 ) - 3 = 12 - 9 = 3$, et le numérateur
$2\pi(2 - \sqrt{3}3)(2\sqrt{3}3 + 3) = 2\pi\bigl(4\sqrt{3}3 + 6 - 2 \cdot 3 - 3\sqrt{3}\bigr) = 2\pi\bigl(4\surd + 6 - 6 - 3\surd \bigr) = 2\pi\surd .$

D'où
$\sqrt{3}$
$\int_{0}^{2\pi} \frac{dt}{2 - cost} = \frac{2\pi}{3} = \surd_{\frac{\pi}{3}} \approx 3,63.$
$2$

$\square$

**Commentaire du correcteur.** Deux contrôles gratuits, à faire sur la copie. D'abord le signe :
la fonction intégrée est comprise entre $\frac{1}{3}$ et $1$ (graphe de Q7), donc l'intégrale est comprise entre
$\frac{2\pi}{3} \approx 2,1$ et $2\pi \approx 6,3$; la valeur $\surd^{2}\frac{\pi}{3} \approx 3,63$ est bien dans cet encadrement. Ensuite, la valeur
moyenne $\frac{1}{2\pi} \int_{0}^{2\pi} f = \frac{1}{3} \approx 0,58$ redonne $\gamma_{0}$ calculé en Q14. L'erreur classique est ici arithmétique :
$\sqrt{3} 2 \sqrt{3}\sqrt{3}\surd 2$
$(2 - ) = 7 - 4$ (et non $7 - 2$ ), et le signe de $1 - \alpha$ doit être vérifié avant de conclure. Les
calculatrices étant interdites, la rationalisation du dénominateur est le seul chemin propre.
## Problème 2 — Matrices aléatoires

On reprend les notations de l'énoncé : $\mathcal{M}_{2}(\mathbb{R})$ est l'espace vectoriel des matrices carrées réelles
d'ordre $2$, $\mathcal{S}_{2}(\mathbb{R})$ le sous-espace des matrices symétriques, et l'on notera $\mathcal{A}_{2}(\mathbb{R})$ le sous-espace des
matrices antisymétriques.

Partie I — Généralités sur l'espace vectoriel $\mathcal{M}_{2}(\mathbb{R})$
### Q20

**Stratégie.** Calcul direct : on écrit $B^{\top}$, on effectue le produit $AB^{\top}$ et on somme les deux coefficients
diagonaux.

**Rédaction.** On a $B^{\top} = \bigl(bb_{2}^{1} bb_{4}^{3}\bigr)$, donc

$AB_{\top} = \bigl(aa_{1} aa_{2}\bigr)\bigl(bb_{1} bb_{3}\bigr) = \bigl(aa_{1}bb_{1} ++ aa_{2}bb_{2} aa_{1}bb_{3} ++ aa_{2}bb_{4}\bigr).$

$3 4 2 4 3 1 4 2 3 3 4 4$

La trace est la somme des coefficients diagonaux :

$\langle A,B\rangle = Tr(AB^{\top}) = a_{1}b_{1} + a_{2}b_{2} + a_{3}b_{3} + a_{4}b_{4} = \sum_{k=1}^{4}a_{k}b_{k}.$

$\square$

**Commentaire du correcteur.** Il faut effectuer le produit, pas seulement l'annoncer : les deux
coefficients hors diagonale n'interviennent pas et il est tentant de les omettre, mais c'est justement
leur calcul qui montre que la trace fait apparaître tous les $a_{k}b_{k}$. Le résultat est le point de vue à
retenir : $\langle\cdot,\cdot\rangle$ n'est rien d'autre que le produit scalaire canonique de $\mathbb{R}^{4}$ lu dans la base canonique
$(E_{11},E_{12},E_{21},E_{22})$ de $\mathcal{M}_{2}(\mathbb{R})$. Toutes les questions Q21 à Q24 en découlent.
### Q21

**Stratégie.** On vérifie les quatre propriétés de la définition — symétrie, bilinéarité, positivité,
caractère défini — sur l'expression en coordonnées obtenue en Q20, qui les rend immédiates.

**Rédaction.** L'application $\varphi : \mathcal{M}_{2}(\mathbb{R}) \rightarrow \mathbb{R}^{4}$ qui à $A = \bigl(aa_{3}^{1} aa_{4}^{2}\bigr)$ associe $(a_{1},a_{2},a_{3},a_{4})$ est un

isomorphisme d'espaces vectoriels, et d'après Q20, $\langle A,B\rangle$ est le produit scalaire canonique de $\varphi(A)$
et $\varphi(B)$ dans $\mathbb{R}^{4}$. Reprenons néanmoins les quatre points.
— Symétrie. $\langle B,A\rangle = \sum_{k=1}^{4} b_{k}a_{k} = \sum_{k=1}^{4} a_{k}b_{k} = \langle A,B\rangle$ (commutativité du produit dans $\mathbb{R}$).
— Bilinéarité. Pour $A,A^{\prime},B \in \mathcal{M}_{2}(\mathbb{R})$ et $\lambda \in \mathbb{R}$, en notant $a_{k}^{\prime}$ les coefficients de $A^{\prime}$, les coefficients
de $A + \lambda A^{\prime}$ sont $a_{k} + \lambda a_{k}^{\prime}$, donc

$4$
$\langle A + \lambda A^{\prime},B\rangle = \sum_{k=1}^{4}(a_{k} + \lambda a_{k}^{\prime})b_{k} = \sum_{k=1}^{4}a_{k}b_{k} + \lambda\sum_{k=1}^{\prime}a_{k}b_{k} = \langle A,B\rangle + \lambda\langle A^{\prime},B\rangle.$

L'application est donc linéaire à gauche; par symétrie, elle l'est aussi à droite : elle est bilinéaire.
— Positivité. $\langle A,A\rangle = \sum_{k=1}^{4} a_{k}^{2} \geq 0$ comme somme de carrés de réels.
— Caractère défini. Si $\langle A,A\rangle = 0$, alors $\sum_{k=1}^{4} a_{k}^{2} = 0$; une somme de réels positifs est nulle si et
seulement si chacun l'est, donc $a_{k}^{2} = 0$ puis $a_{k} = 0$ pour tout $k$, c'est-à-dire $A = 0$. Réciproquement $\langle0,0\rangle = 0$.
Ainsi $\langle\cdot,\cdot\rangle$ est une forme bilinéaire symétrique définie positive sur le $\mathbb{R}$-espace vectoriel $\mathcal{M}_{2}(\mathbb{R})$ :

$\langle\cdot,\cdot\rangle$ est un produit scalaire sur $\mathcal{M}_{2}(\mathbb{R}),$ qui est donc un espace euclidien (de dimension 4).

$\square$

**Commentaire du correcteur.** L'expression en coordonnées de Q20 rend la question mécanique;
la seule faute possible est d'oublier une des quatre propriétés — le plus souvent le caractère défini,
qui est pourtant le seul point où le raisonnement dit quelque chose (« une somme de carrés est nulle
si et seulement si tous les termes le sont »). On peut aussi travailler intrinsèquement ( $Tr(AB^{\top}) =$
$Tr(BA^{\top})$ car $Tr(M) = Tr(M^{\top})$, et $Tr(AA^{\top}) = \sum_{i,j} a_{ij}^{2}$), mais le passage par Q20 est plus court et
l'énoncé l'appelle.
### Q22

**Stratégie.** Pour la symétrie et l'antisymétrie, on transpose en utilisant $(A^{\top})^{\top} = A$ et la linéarité
de la transposition. Pour l'orthogonalité, on développe $\langle A+A^{\top},A-A^{\top}\rangle$ par bilinéarité et on utilise
$\Vert A^{\top}\Vert = \Vert A\Vert$.

**Rédaction.** Posons $M = \frac{A+A^{\top}}{2}$ et $N = \frac{A-A^{\top}}{2}$.

$M$ est symétrique. La transposition est linéaire et involutive, donc $M^{\top} = \frac{A^{\top}+(A^{\top})^{\top}}{2} = \frac{A^{\top}+A}{2} =$
$M$.
$N$ est antisymétrique. De même, $N^{\top} = \frac{A^{\top}-(A^{\top})^{\top}}{2} = \frac{A^{\top}-A}{2} = -N$.

Orthogonalité. Remarquons d'abord que, pour toute matrice $C \in \mathcal{M}_{2}(\mathbb{R})$,

$\Vert C^{\top}\Vert^{2} = Tr\bigl(C^{\top}(C^{\top})^{\top}\bigr) = Tr(C^{\top}C) = Tr(CC^{\top}) = \Vert C\Vert^{2},$

où l'on a utilisé $Tr(XY ) = Tr(Y X)$. Par bilinéarité et symétrie du produit scalaire (Q21),

$4\langle M,N\rangle = \langle A + A^{\top}, A - A^{\top}\rangle = \langle A,A\rangle - \langle A,A^{\top}\rangle + \langle A^{\top},A\rangle - \langle A^{\top},A^{\top}\rangle = \Vert A\Vert^{2} - \Vert A^{\top}\Vert^{2} = 0,$

les deux termes croisés se compensant par symétrie. Donc

$M = \frac{A+A^{\top}}{2} \in \mathcal{S}_{2}(\mathbb{R}), N = \frac{A-A^{\top}}{2} \in \mathcal{A}_{2}(\mathbb{R}), \langle M,N\rangle = 0.$

$\square$

**Remarque.** Plus généralement, toute matrice symétrique $S$ est orthogonale à toute matrice antis $\langle T$ ym$,S$ é $\rangle$ tr $=$ iqu $\langle$ e $S,TT$: $\rangle$ e $=$ n $T$ eff $r($ e $S$ t $T\langle T_{\top},)S=\rangle =-TTrr\left(STTS)^{\top})==-TTrr((TTSS))$ t;adn'doiùs q $T$ u $r($ e $T$, $S$ pa$)$ r $=$ sy$-$ m $T$ ét $r$ r $($ i $T$ e $S$ d$)$ u, ppruoisdu $\langle$ i $T$ t$,$ s $S$ c $\rangle$ al $=$ air $0$ e,.

Autrement dit $\mathcal{A}_{2}(\mathbb{R}) \subset \mathcal{S}_{2}(\mathbb{R})^{\perp}$. Ce fait, plus fort que celui demandé, servira en Q24.

$\bigl($ **C** $a$ **omm** $a$ **e** $\bigr)$ **ntaire du cor** $\bigl($ **re** $a$ **cteu** $c$ **r** $\bigr)$**.** L'orthog $\bigl($ on $0$ alité $d$ p $\bigr)$ eut aussi se vérifier en coordonnées : avec $A =$
$1 2$ , on a $M = 1$ et $N =$ avec $c = \frac{a2+a3}{2}$ et $d = \frac{a2-a3}{2}$, d'où par Q20
$a_{3} a_{4} c a_{4} -d 0$
$\langle M,N\rangle = a_{1} \cdot 0 + cd + c(-d) + a_{4} \cdot 0 = 0$. Les deux voies sont acceptables; l'argument par la trace
a l'avantage de valoir en toute dimension et de préparer la remarque ci-dessus, dont Q24 a besoin.
Le piège serait de conclure Q24 à partir de la seule orthogonalité de ces deux matrices : c'est de
l'orthogonalité de $N$ à tout $\mathcal{S}_{2}(\mathbb{R})$ qu'on aura besoin.
### Q23

**Stratégie.** Existence : les matrices de Q22 conviennent puisque $M +N = A$. Unicité : on suppose
une décomposition $A = M^{\prime} +N^{\prime}$ et on transpose pour obtenir un système linéaire de deux équations
en $M^{\prime}$ et $N^{\prime}$, qu'on résout.

**Rédaction.** Existence. Avec $M = \frac{A+A^{\top}}{2}$ et $N = \frac{A-A^{\top}}{2}$, on a bien $M + N = \frac{(A+A^{\top})+(A-A^{\top})}{2} = A$,
et $M \in \mathcal{S}_{2}(\mathbb{R})$, $N \in \mathcal{A}_{2}(\mathbb{R})$ d'après Q22.
Unicité. Soit $(M^{\prime},N^{\prime}) \in \mathcal{S}_{2}(\mathbb{R}) \times \mathcal{A}_{2}(\mathbb{R})$ tel que $A = M^{\prime} + N^{\prime}$. En transposant et en utilisant
$M^{\prime\top} = M^{\prime}$, $N^{\prime\top} = -N^{\prime}$ :
$A^{\top} = M^{\prime\top} + N^{\prime\top} = M^{\prime} - N^{\prime}.$

En additionnant puis en soustrayant les relations $A = M^{\prime} + N^{\prime}$ et $A^{\top} = M^{\prime} - N^{\prime}$ :

$A + A^{\top} = 2M^{\prime}$ et $A - A^{\top} = 2N^{\prime},$ donc $M^{\prime} = \frac{A + A^{\top}}{2} = M, N^{\prime} = \frac{A - A^{\top}}{2} = N.$

La décomposition est donc unique, et

$\forall A \in \mathcal{M}_{2}(\mathbb{R}), A = M + N$ avec $M = \frac{A + A^{\top}}{2} \in \mathcal{S}_{2}(\mathbb{R})$ et $N = \frac{A - A^{\top}}{2} \in \mathcal{A}_{2}(\mathbb{R}),$

cette écriture étant unique. Autrement dit $\mathcal{M}_{2}(\mathbb{R}) = \mathcal{S}_{2}(\mathbb{R}) \oplus \mathcal{A}_{2}(\mathbb{R})$. $\square$

**Commentaire du correcteur.** Un énoncé « somme d'une manière unique » réclame deux démonstrations distinctes : l'existence (déjà faite en Q22) et l'unicité. Cette dernière ne se prouve pas
en disant « la formule donne $M$ » — c'est justement ce qu'il faut établir : on part d'une décomposition quelconque et on montre qu'elle coïncide nécessairement avec celle-là. La transposition est
l'outil, parce qu'elle échange les rôles en changeant un seul signe.

$\mathcal{A}_{2}(\mathbb{R}) = \mathcal{S}_{2}(\mathbb{R})^{\perp}$ **(dim. 1)**

$A$
$N = \frac{A-A^{\top}}{2}$

$\Vert N\Vert = d(A,\mathcal{S}_{2}(\mathbb{R}))$

$M = \frac{A+A^{\top}}{2}$
$0$
$\mathcal{S}_{2}(\mathbb{R})$ **(dim. 3)**

**Figure 3** – Décomposition orthogonale $\mathcal{M}_{2}(\mathbb{R}) = \mathcal{S}_{2}(\mathbb{R})\oplus\mathcal{A}_{2}(\mathbb{R})$ (Q22–Q23) et lecture géométrique
de Q24 : $M$ est le projeté orthogonal de $A$ sur $\mathcal{S}_{2}(\mathbb{R})$, donc la distance de $A$ à $\mathcal{S}_{2}(\mathbb{R})$ est la longueur
de la composante antisymétrique $N$, soit $\frac{1}{2}\Vert A - A^{\top}\Vert$.
### Q24

**Stratégie.** $\mathcal{S}_{2}(\mathbb{R})$ est un sous-espace de dimension finie de l'espace euclidien $\mathcal{M}_{2}(\mathbb{R})$ : la distance
de $A$ à $\mathcal{S}_{2}(\mathbb{R})$ est atteinte au projeté orthogonal $p(A)$ et vaut $\Vert A - p(A)\Vert$. Il suffit donc d'identifier
$p(A) = M$, ce qui revient à vérifier $M \in \mathcal{S}_{2}(\mathbb{R})$ et $A - M \in \mathcal{S}_{2}(\mathbb{R})^{\perp}$.

**Rédaction.** Soit $A \in \mathcal{M}_{2}(\mathbb{R})$ et soient $M,N$ comme en Q23. L'espace $\mathcal{M}_{2}(\mathbb{R})$ est euclidien (Q21) et
$\mathcal{S}_{2}(\mathbb{R})$ en est un sous-espace de dimension finie; le cours donne alors l'existence du projeté orthogonal
$p(A)$ de $A$ sur $\mathcal{S}_{2}(\mathbb{R})$, caractérisé par

$p(A) \in \mathcal{S}_{2}(\mathbb{R})$ et $A - p(A) \in \mathcal{S}_{2}(\mathbb{R})^{\perp},$

et affirme que $p(A)$ est l'unique élément de $\mathcal{S}_{2}(\mathbb{R})$ minimisant $\Vert A - B\Vert$ pour $B \in \mathcal{S}_{2}(\mathbb{R})$, de sorte
que $d(A,\mathcal{S}_{2}(\mathbb{R})) = \Vert A - p(A)\Vert$.

Vérifions que $M$ convient. D'une part $M \in \mathcal{S}_{2}(\mathbb{R})$ (Q22). D'autre part $A-M = N$ est antisymé-
trique (Q22) et, d'après la remarque de Q22, toute matrice antisymétrique est orthogonale à toute
matrice symétrique : $N \in \mathcal{S}_{2}(\mathbb{R})^{\perp}$. Par unicité de la caractérisation, $p(A) = M$. Par conséquent

$d(A,\mathcal{S}_{2}(\mathbb{R})) = \Vert A - M\Vert = \Vert N\Vert = \Vert\frac{A - A^{\top}}{2}\Vert = \frac{1}{2}\Vert A - A^{\top}\Vert,$

la dernière égalité utilisant l'homogénéité de la norme ( $\Vert\lambda C\Vert = \vert\lambda\vert\Vert C\Vert$) avec $\lambda = \frac{1}{2} > 0$. D'où

$\forall A \in \mathcal{M}_{2}(\mathbb{R}), d\bigl(A,\mathcal{S}_{2}(\mathbb{R})\bigr) = \frac{1}{2}\Vert A - A^{\top}\Vert.$

$\square$

**Commentaire du correcteur.** Le point à ne pas sauter est que la borne inférieure définissant
$d(A,\mathcal{S}_{2}(\mathbb{R}))$ est atteinte : c'est le théorème de projection orthogonale sur un sous-espace de dimension
finie qui le garantit, et sans lui on n'a le droit d'écrire qu'une inégalité $d(A,\mathcal{S}_{2}(\mathbb{R})) \leq \Vert N\Vert$. Second
point : la minoration exige $N \perp \mathcal{S}_{2}(\mathbb{R})$ tout entier, pas seulement $N \perp M$ ; c'est pourquoi la
remarque générale de Q22 était nécessaire. Une variante correcte consiste à écrire, pour $B \in \mathcal{S}_{2}(\mathbb{R})$
quelconque, $A-B = (M -B)+N$ avec $M -B \in \mathcal{S}_{2}(\mathbb{R})$ et $N \in \mathcal{S}_{2}(\mathbb{R})^{\perp}$, puis à appliquer le théorème
de Pythagore : $\Vert A - B\Vert^{2} = \Vert M - B\Vert^{2} + \Vert N\Vert^{2} \geq \Vert N\Vert^{2}$, avec égalité pour $B = M$.

**Partie II — Matrice de Rademacher**
### Q25

**Stratégie.** Application directe des définitions de l'espérance et de la variance pour une variable
aléatoire finie, avec la formule de Koenig-Huygens.

**Rédaction.** La variable $X_{1}$ prend les valeurs $-1$ et $1$ avec probabilité $\frac{1}{2}$ chacune; elle est finie,
donc admet une espérance et une variance. Par définition,

$E(X_{1}) = (-1) \times \frac{1}{2} + 1 \times \frac{1}{2} = 0.$

La variable $X_{1}^{2}$ vaut $1$ presque sûrement (car $(-1)^{2} = 1^{2} = 1$), donc $E(X_{1}^{2}) = 1$, et la formule de
Koenig-Huygens donne $2$
$V (X_{1}) = E(X^{2}) - \bigl(E(X )\bigr) = 1 - 0 = 1.$
$\frac{1 1}{E(X_{1}) = 0, V (X_{1}) = 1.}$

$\square$

**Commentaire du correcteur.** Rien de plus que le cours; l'astuce à signaler est que $X_{1}^{2} = 1$
identiquement, ce qui évite de repasser par le théorème de transfert. On notera que $V (X_{1}) = 1$ n'est
pas un hasard : $X_{1}$ est la variable centrée réduite associée à une épreuve de Bernoulli équilibrée, et
c'est ce qui rend la loi de Rademacher commode.
### Q26

**Stratégie.** $T_{1} = X_{1}+Y_{1}$ prend au plus trois valeurs. On calcule chaque probabilité en décomposant
l'événement en réunion disjointe d'intersections, dont on calcule la probabilité par indépendance. On
en déduit espérance et variance par les définitions.

**Rédaction.** Comme $X_{1}(\Omega) = Y_{1}(\Omega) = \{-1,1\}$, on a $T_{1}(\Omega) \subset \{-2,0,2\}$. Les variables $X_{1}$ et $Y_{1}$
étant indépendantes et de même loi de Rademacher :

$P(T_{1} = -2) = P\bigl([X_{1} = -1] \cap [Y_{1} = -1]\bigr) = P(X_{1} = -1)P(Y_{1} = -1) = \frac{1}{2} \times \frac{1}{2} = \frac{1}{4},$

$P(T_{1} = 2) = P\bigl([X_{1} = 1] \cap [Y_{1} = 1]\bigr) = \frac{1}{4},$

et, l'événement $[T_{1} = 0]$ étant la réunion disjointe de $[X_{1} = -1] \cap [Y_{1} = 1]$ et $[X_{1} = 1] \cap [Y_{1} = -1]$,

$P(T_{1} = 0) = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}.$

Ces trois probabilités sont non nulles et de somme $1$ : $T_{1}(\Omega) = \{-2,0,2\}$ et la loi est

$P(T_{1} = -2) = \frac{1}{4}, P(T_{1} = 0) = \frac{1}{2}, P(T_{1} = 2) = \frac{1}{4}.$

Espérance et variance :

$E(T_{1}) = (-2) \times \frac{1}{4} + 0 \times \frac{1}{2} + 2 \times \frac{1}{4} = 0, E(T_{1}^{2}) = 4 \times \frac{1}{4} + 0 \times \frac{1}{2} + 4 \times \frac{1}{4} = 2,$

d'où, par Koenig-Huygens,

$E(T_{1}) = 0, V (T_{1}) = 2 - 0^{2} = 2.$

$\square$

**Remarque.** On retrouve $E(T_{1}) = E(X_{1})+E(Y_{1}) = 0$ par linéarité, et $V (T_{1}) = V (X_{1})+V (Y_{1}) = 2$
puisque $X_{1}$ et $Y_{1}$ sont indépendantes. Ce contrôle est immédiat et confirme le calcul direct.

**Commentaire du correcteur.** Deux points de méthode. D'abord, la décomposition de $[T_{1} =$
$0]$ doit être annoncée comme une réunion disjointe avant d'additionner les probabilités. Ensuite,
l'indépendance est l'hypothèse qui autorise $P(A\cap B) = P(A)P(B)$ : c'est une hypothèse de l'énoncé,
il faut la citer. Enfin, « déterminer la loi » signifie donner l'ensemble des valeurs et les probabilités
associées, et il est prudent de vérifier que celles-ci somment à $1$.
### Q27

**Stratégie.** $Z_{1} = X_{1}Y_{1}$ est à valeurs dans $\{-1,1\}$; on identifie l'événement $[Z_{1} = 1]$ comme « $X_{1}$
et $Y_{1}$ ont le même signe », réunion disjointe de deux intersections.

**Rédaction.** Le produit de deux éléments de $\{-1,1\}$ appartient à $\{-1,1\}$, donc $Z_{1}(\Omega) \subset \{-1,1\}$.
L'événement $[Z_{1} = 1]$ est la réunion disjointe de $[X_{1} = 1] \cap [Y_{1} = 1]$ et $[X_{1} = -1] \cap [Y_{1} = -1]$; par
indépendance,

$P(Z_{1} = 1) = \frac{1}{2} \times \frac{1}{2} + \frac{1}{2} \times \frac{1}{2} = \frac{1}{2},$ donc $P(Z_{1} = -1) = 1 - \frac{1}{2} = \frac{1}{2}.$

$Z$ suit la loi de Rademacher : $P(Z = -1) = P(Z = 1) = \frac{1}{2}.$
$\frac{1 1 1}{2}$

Il s'ensuit, comme en Q25 (avec $Z_{1} = 1$) :

$E(Z_{1}) = (-1) \times \frac{1}{2} + 1 \times \frac{1}{2} = 0, E(Z_{1}) = 0, V (Z_{1}) = E(Z_{1}^{2}) - 0 = 1.$

$\square$

$P(T_{1} = k) P(Z_{1} = k)$

$12 12$

$14$

$k k$
$-2 0 2 -1 1$

loi de $T_{1} = X_{1} + Y_{1}$ loi de $Z_{1} = X_{1}Y_{1}$

**Figure 4** – Lois de la trace $T_{1}$ et du déterminant $Z_{1}$ de la matrice de Rademacher $\Sigma_{1}$ (Q26, Q27).
La trace est symétrique et concentrée en $0$ ( $V (T_{1}) = 2$); le déterminant suit à nouveau une loi de
Rademacher, de sorte que $\Sigma_{1}$ est inversible avec probabilité $1$.

**C** dreo **o** mn **m** cen $d$ **m** t $e$ **e** à $t($ **n** $\Sigma$ la $t_{1}$ **a** m$)$ **ir**$/=$ a **e** tr $0$ **d** ic **u** teo **c** ud **o** jeo **r** ul **r**'r **e** esx **c** e— **t** m **eu** pla **r** le**.** mdaeLtral'iéccneoondncecluRés.aiLodneemmpiaéècrghieteedrde $\Sigma$'c $ê_{1}$ atrelcesutsloineuvsltiegrdnsi'éboeule:b $\vert$ al $Z$ iv $e^{1}$ er $\vert$ cl $=$ eprc $1$ oabspar $($ be$-$ silq $1$ itu$)$ ée $\times1$ s, $($ û$-$ creo $1$ mn$)$ te $=$ rnati $1$-,

et d'annoncer $P(Z_{1} = 1) = \frac{1}{4}$ ; la vérification que les probabilités somment à $1$ le détecte immédiatement.

**Partie III — Matrice géométrique**
### Q28

**Stratégie.** Question de cours sur la loi géométrique.

**Rédaction.** $X_{2}$ suit la loi géométrique de paramètre $p \in]0,1[$. Le cours donne

$E(X_{2}) = \frac{1}{p}, V (X_{2}) = \frac{1 - p}{p^{2}}.$

$\square$

**Commentaire du correcteur.** La convention est ici celle du programme : $X_{2}(\Omega) = \mathbb{N}^{\ast}$ et $P(X_{2} =$
$k) = p(1-p)^{k-1}$ (rang du premier succès). Il existe une autre convention, à valeurs dans $\mathbb{N}$ (nombre
d'échecs avant le premier succès) d'espérance $\frac{1-p}{p}$ : confondre les deux fausse tout le reste de la
$\frac{,}{2}$
partie, notamment la constante $\frac{\surd}{p}$ de Q30.
### Q29 a)

**Stratégie.** On applique la formule de Q24 à $A = \Sigma_{2}$. Le calcul de $\Sigma_{2} - \Sigma_{2}^{\top}$ fait disparaître $X_{2}$ et
ne laisse que $Y_{2}$ ; on calcule ensuite la norme au moyen de Q20, en prenant garde au fait que $Y_{2}$ est
à valeurs strictement positives.

**Rédaction.** Fixons $\omega \in \Omega$ et écrivons, pour alléger, $X_{2} = X_{2}(\omega)$, $Y_{2} = Y_{2}(\omega)$. On a

$\Sigma_{2} = \bigl(X_{2} +0 Y_{2} X^{2} -0 Y^{2}\bigr), \Sigma_{2}^{\top} = \bigl(X_{2} -0 Y_{2} X^{2} +0 Y^{2}\bigr),$

donc $\Sigma_{2} - \Sigma_{\top 2} = \bigl((X + Y ) -0 (X - Y ) (X_{2} - Y_{2}) -0 (X_{2} + Y_{2})\bigr) = \bigl(2Y0 -20Y_{2}\bigr).$

$2 2 2 2 2$
D'après Q20 (avec $A = B = \Sigma_{2} - \Sigma_{2}^{\top}$),

$\top 2 2 2 2 2 2 \top \sqrt{2} \sqrt{2}$
$\Vert\Sigma_{2} - \Sigma_{2} \Vert = 0 + (-2Y_{2}) + (2Y_{2}) + 0 = 8Y_{2} ,$ d'où $\Vert\Sigma_{2} - \Sigma_{2} \Vert = 2 \vert Y_{2}\vert = 2 Y_{2},$

car $Y_{2}$ est à valeurs dans $\mathbb{N}^{\ast}$, donc $Y_{2} \geq 1 > 0$. La formule de Q24 donne alors

$T_{2} = d\bigl(\Sigma_{2},\mathcal{S}_{2}(\mathbb{R})\bigr) = \frac{1}{2}\Vert\Sigma_{2} - \Sigma_{2}^{\top}\Vert = \frac{1}{2} \times 2\sqrt{2}Y_{2},$

c'est-à-dire, l'égalité valant pour tout $\omega \in \Omega$,

$\sqrt{2}$
$T_{2} = Y_{2}.$

$\square$

**Commentaire du correcteur.** Deux points. (i) La variable $X_{2}$ disparaît : c'est la partie antisymétrique de $\Sigma_{2}$ qui gouverne la distance, et elle ne dépend que de $Y_{2}$. Une erreur de signe dans
d $\Sigma$ m $e^{2}$ étQ$-$ iq2 $\Sigma$ u9 $e^{\top 2}$ b):feidlreaumittialanispdepea $Y$ ra $r_{2}$ ai $($ tî $\Omega$ tur$)$ en $=X$ ar $\mathbb{N}^{2}g^{\ast}$ ue.mtSreaunnitnssecureaptiptteléQmr2ee9mnbat)arqiàrueQe.,3 $T1_{2}$. ( $=$ ii) $\surd^{\frac{Le}{2}}\vert Yp_{2}$ a $\vert$ ssreasgteerdaeit $\vert Y$ j $u^{2}\vert$ stàe $Ym^{2}$ anis'els'tesppaésracnocse-
### Q29 b)
$\sqrt{2}$
**Stratégie.** $T_{2}$ est le produit de $Y_{2}$ par la constante : on applique la linéarité de l'espérance et
la formule $V (\lambda Y ) = \lambda^{2}V (Y )$.

$\sqrt{2}$
**R** un **é** e **d** v **a** a **c** r **t** ia **io** n **n** ce**.** (QD2'a8p),rèdsonQc29 $T$ a)a,u $Ts_{2}$ si, $=$ et $Y_{2}$ avec $Y_{2} \hookleftarrow\rightarrow \mathcal{G}(p)$. La variable $Y_{2}$ admet une espérance et
$2$
$E(T_{2}) = 2E(Y_{2}) = \sqrt{2}p , V (T_{2}) = \bigl(\surd \bigr)^{2}V (Y_{2}) = 2 \frac{1 - p}{p^{2}}.$
$\sqrt{2}$

$\sqrt{2}$
$E(T_{2}) = , V (T_{2}) = \frac{2(1 - p)}{p^{2}}.$
$p$
$\square$

$\surd$ **C mmentaire du correcteur.** L'unique piège est le carré dans $V (\lambda Y ) = \lambda^{2}V (Y )$ : écrire $V (T_{2}) =$
$\frac{o}{2}$
$V (Y_{2})$ est l'erreur classique, et elle se détecte en compa $\surd$ r nt à la majoration demandée en Q30,
$\frac{a}{2} 2$
dont la constante $2$ au numérateur ne s'explique que par $( ) = 2$.
### Q30

**Stratégie.** C'est l'inégalité de Bienaymé-Tchebychev appliquée à $T_{2}$, dont on connaît l'espérance
et la variance par Q29b).

$\sqrt{2}$
**Rédaction.** La variable $T_{2} = Y_{2}$ admet une variance finie (Q29b)); l'inégalité de Bienaymé-
Tchebychev s'applique donc : pour tout $\delta > 0$,

$P\Bigl(\vert T_{2} - E(T_{2})\vert \geq \delta\Bigr) \leq \frac{V (T_{2})}{\delta^{2}}.$

$\sqrt{2}$
En reportant $E(T_{2}) = p$ et $V (T_{2}) = \frac{2(1-p)}{p^{2}}$ :

$\forall\delta > 0, P \Bigl(\vert T_{2} - \sqrt{2}p \vert \geq \delta\Bigr) \leq \frac{2(1 - p)}{\delta^{2}p^{2}}.$

$\square$

**Commentaire du correcteur.** Il faut nommer l'inégalité et vérifier son hypothèse (existence
d'une variance finie) : c'est le seul contenu de la question. On prendra g rde à écrire $E(T_{2})$ et non
$\frac{a}{2}$
$E(Y_{2})$ à l'intérieur de la valeur absolue — la constante recentrante est $\frac{\surd}{p}$, pas $\frac{1}{p}$.
### Q31 a)

**Stratégie.** On spécialise Q30 en $p = \frac{1}{2 1}$, ce qui donne une majoration explicite en $\delta$, et on cherche
$\delta$ rendant cette majoration inférieure à $4$.

$\sqrt{2} \sqrt{2}$
**Rédaction.** Pour $p = \frac{1}{2}$, on a $p = 2$ et

$\frac{1}{2}$
$\frac{2(1 - p)}{\delta^{2}p^{2}} = \frac{2 \times}{\delta^{2} \times} = \frac{4}{\delta^{2}}.$
$\frac{1}{4}$

tLeal qmuaej $o_{\frac{4}{\delta^{2}}}$ rat $\leq$ io $n_{\frac{1}{4}}$,dce'eQst3-à0-ddierveie $\delta n_{2}$ t $\geq$: p $1$ o $6$ u, rsotiotu $\delta$ t $\geq\delta >4$. $0$ P,r $P$ en $\bigl($ o $\vert Tn_{2}$ s$-\delta 2=\sqrt{2}4 \vert$: $\geq \delta\bigr) \leq \frac{4}{\delta^{2}}$. Il suffit donc de choisir $\delta$

pour $\delta = 4, P\bigl(\vert T_{2} - 2\sqrt{2}\vert \geq 4\bigr) \leq \frac{4}{16} = \frac{1}{4}.$

$\square$

**Commentaire du correcteur.** Tout $\delta \geq 4$ convient; l'énoncé n'en demande qu'un, et $\delta = 4$ est
le plus petit. L'inégalité $\frac{4}{\delta^{2}} \leq \frac{1}{4}$ s'inverse en prenant garde au sens : comme $\delta > 0$, elle équivaut à
$\delta^{2} \geq 16$ puis $\delta \geq 4$ (et non $\delta \leq 4$). Une réponse sans justification du choix ne montre pas qu'on a su
résoudre l'inéquation.
### Q31 b)

**Stratégie.** On passe à l'événement contraire dans Q31a) et on réécrit $T_{2}$ comme la distance de
l'énoncé.

**Réd** $\bigl[$ **action** $\sqrt{2}$**.** D'ap $\bigr]$ rès Q31a), $P\bigl(\vert T_{2} - 2\sqrt{2}\vert \geq 4\bigr) \leq \frac{1}{4}$. L'événement contraire de $\bigl[\vert T_{2} - 2\sqrt{2}\vert \geq 4\bigr]$

est $\vert T_{2} - 2 \vert < 4$ , donc

$P\bigl(\vert T_{2} - 2\sqrt{2}2\vert < 4\bigr) = 1 - P\bigl(\vert T_{2} - 2\surd \vert \geq 4\bigr) \geq 1 - \frac{1}{4} = \frac{3}{4}.$

Comme $T_{2} = d\bigl(\Sigma_{2},\mathcal{S}_{2}(\mathbb{R})\bigr)$ par définition,

$P\Bigl(\vert d(\Sigma_{2},\mathcal{S}_{2}(\mathbb{R})) - 2\sqrt{2}\vert < 4\Bigr) \geq \frac{3}{4} :$

$\sqrt{2}$
avec une probabilité d'au moins $\frac{3}{4}$, la distance de $\Sigma_{2}$ à $\mathcal{S}_{2}(\mathbb{R})$ diffère de $2$ de moins de $4$. $\square$

$\sqrt{2}\surd$
$P(T2 = x) \vert x - 2 2\vert < 4$, soit $x < 2 + 4 \approx 6,83$

$12$

$14$

$\sqrt{2}\sqrt{2}\sqrt{2}\sqrt{2}\surd x$
$2 2 3 4 5$

$\sqrt{2}$
$E(T_{2}) = 2$
$\sqrt{2}_{-k}\surd$
**Figure 5** – Loi de $T_{2} = 2Y_{2}$ pour $p = \frac{1}{2}$ (Q29 à Q31) : masses $2$ aux points $k$. L'inégalité de
Bienaymé-Tchebychev garantit une probabilité au moins $\frac{3}{4}$ pour l'intervalle tracé; celui-ci contient
en fait les valeurs $k = 1,2,3,4$, de probabilité totale $\frac{15}{16}$.

**Commentaire du correcteur.** La question est un simple passage au complémentaire, mais elle
demande de ne pas se tromper d'inégalité : le contraire de « $\geq 4$ » est « $<\surd$ », strict. Il vaut
la peine de $\surd_{\frac{me}{2}}$ surer combien la borne de Tchebychev est lâche ici : $\vert T_{2}\bigl(-\bigr)2_{4} \frac{4}{2}\vert < 4$ équivaut à

$\vert$ ps $Y$ u $a^{2}$ ps$-$ ésrai $2$ ep $\vert$ ur $<$ réec $2$ aisuio $\frac{3}{4}$ n $\approx$.ga $2$ r$,$ a $8$ n $3$ t,i.soBitie $Yn^{2}$ ay $\in$ m $\{$ é $1$-T$,2$ c$,$ h $3$ e$,$ b $4$ y $\}$ c,héevvénneemsuepnptodsee prireonbasbuirliltaél $1$ oi$-$: s $a^{\frac{1}{2}}$ for $=$ c $e^{\frac{15}{16}}$ est $=$ sa $0,$ g $9$ é $3$ n $7$ é $5$ r,abliiteén,

**Partie IV — Matrice de Poisson**
### Q32

**Stratégie.** Question de cours sur la loi de Poisson.

**Rédaction.** $X_{3}$ suit la loi de Poisson de paramètre $\lambda > 0$. Le cours donne

$E(X_{3}) = \lambda, V (X_{3}) = \lambda.$

$\square$

**Commentaire du correcteur.** L'égalité de l'espérance et de la variance est la propriété caractéristique de la loi de Poisson; elle sert de contrôle en Q34b), où la loi de $T_{3}$ doit avoir pour espérance
$E(X_{3}) + E(Y_{3}) = 2\lambda$ et pour variance $2\lambda$ — ce que confirme le paramètre $2\lambda$ trouvé.
### Q33 a)

**Stratégie.** L'événement $[Z_{3} = 0]$ est la réunion (non disjointe) de $[X_{3} = 0]$ et $[Y_{3} = 0]$ : on applique
la formule du crible pour deux événements, puis l'indépendance.

**Rédaction.** Un produit de réels est nul si et seulement si l'un des facteurs l'est, donc

$[Z_{3} = 0] = [X_{3}Y_{3} = 0] = [X_{3} = 0] \cup [Y_{3} = 0].$

Cette réunion n'est pas disjointe; la formule du crible pour deux événements donne

$P(Z_{3} = 0) = P(X_{3} = 0) + P(Y_{3} = 0) - P\bigl([X_{3} = 0] \cap [Y_{3} = 0]\bigr).$

Or $P(X_{3} = 0) = P(Y_{3} = 0) = e^{-\lambda}\frac{\lambda^{0}}{0!} = e^{-\lambda}$, et par indépendance de $X_{3}$ et $Y_{3}$, $P([X_{3} = 0] \cap [Y_{3} =$
$0]) = e^{-\lambda} \times e^{-\lambda} = e^{-2\lambda}$. D'où

$P(Z_{3} = 0) = 2e^{-\lambda} - e^{-2\lambda} = 2exp(-\lambda) - exp(-2\lambda).$

$\square$

**Commentaire du correcteur.** L'erreur à éviter est d'additionner les deux probabilités sans retrancher l'intersection : les événements $[X_{3} = 0]$ et $[Y_{3} = 0]$ ne sont pas incompatibles (ils sont indceépqeunideasnttcso, hcéerqenuti e—st ptoouutr a $\lambda$ utpreeticth,oleses)d. eCuoxntvraôrlieabdleespvlaaulesnibtil $0$ itaév:eqcugarnadnd $\lambda$ e $\rightarrow$ pro $0b^{+}$ a,b $2$ i $e$ l $i^{-}$ t $é^{\lambda}$.$-e^{-2\lambda} \rightarrow 1$,
### Q33 b)

**Stratégie.** $\Sigma_{3}$ est triangulaire inférieure, donc son déterminant est $X_{3}Y_{3} = Z_{3}$ ; la matrice est
inversible si et seulement si ce déterminant est non nul. On passe au complémentaire.

**Rédaction.** Le déterminant de $\Sigma_{3} = \bigl(X1^{3} Y0_{3}\bigr)$ vaut $X_{3}Y_{3} - 0 \times 1 = X_{3}Y_{3} = Z_{3}$. Une matrice

carrée est inversible si et seulement si son déterminant est non nul, donc l'événement « $\Sigma_{3}$ est
inversible » est exactement $[Z_{3} /= 0]$, contraire de $[Z_{3} = 0]$. D'après Q33a),

$P(\Sigma_{3}$ inversible$) = 1 - P(Z_{3} = 0) = 1 - 2e^{-\lambda} + e^{-2\lambda} = \bigl(1 - e^{-\lambda}\bigr)^{2}.$

$P\bigl(\Sigma_{3} \in GL_{2}(\mathbb{R})\bigr) = \bigl(1 - e^{-\lambda}\bigr)^{2}.$

$\square$

**Commentaire du correcteur.** La forme factorisée $(1 - e^{-\lambda})^{2}$ n'est pas un ornement : elle s'interprète comme $P(X_{3} /= 0)P(Y_{3} /= 0)$, ce qui est cohérent avec l'indépendance, et fournit une
vérification indépendante du calcul de Q33a). C'est aussi un contrôle de signe : la quantité obtenue
est un carré, donc positive, et tend vers $1$ quand $\lambda \rightarrow +\infty$.
### Q34 a)

**Stratégie.** Pour $T_{3}(\Omega) = \mathbb{N}$, on montre les deux inclusions : la somme de deux entiers naturels est
un entier naturel, et réciproquement tout $n \in \mathbb{N}$ est atteint car l'événement $[X_{3} = n] \cap [Y_{3} = 0]$ est
de probabilité non nulle, donc non vide. Pour la formule, on partitionne $[T_{3} = n]$ selon la valeur de
$X_{3}$.

**Rédaction.** Ensemble des valeurs. Pour tout $\omega$, $X_{3}(\omega)$ et $Y_{3}(\omega)$ sont dans $\mathbb{N}$, donc $T_{3}(\omega) \in \mathbb{N}$ :
$T_{3}(\Omega) \subset \mathbb{N}$. Réciproquement, soit $n \in \mathbb{N}$. Par indépendance,

$P\bigl([X_{3} = n] \cap [Y_{3} = 0]\bigr) = P(X_{3} = n)P(Y_{3} = 0) = e^{-\lambda}\frac{\lambda^{n}}{n!} \times e^{-\lambda} > 0$

(car $\lambda > 0$), donc cet événement est non vide : il existe $\omega \in \Omega$ tel que $X_{3}(\omega) = n$ et $Y_{3}(\omega) = 0$, d'où
$T_{3}(\omega) = n$. Ainsi $\mathbb{N} \subset T_{3}(\Omega)$ et
$T_{3}(\Omega) = \mathbb{N}.$

Formule. Soit $n \in \mathbb{N}$. Les événements $[X_{3} = k]$, pour $k \in \mathbb{N}$, forment un système complet
d'événements. Comme $Y_{3} \geq 0$, l'événement $[T_{3} = n]$ n'est réalisé que si $X_{3} \leq n$; plus précisément

$[T_{3} = n] = \bigcup_{k=0}^{n}\bigl([X_{3} = k] \cap [Y_{3} = n - k]\bigr),$

réunion disjointe (deux valeurs distinctes de $X_{3}$ donnent des événements incompatibles). Par additivité finie puis par indépendance de $X_{3}$ et $Y_{3}$ :

$\forall n \in \mathbb{N}, P(T_{3} = n) = \sum_{k=0}^{n}P\bigl([X_{3} = k] \cap [Y_{3} = n - k]\bigr) = \sum_{k=0}^{n}P(X_{3} = k)P(Y_{3} = n - k).$

$\square$

**Commentaire du correcteur.** Deux exigences souvent négligées. (i) L'égalité $T_{3}(\Omega) = \mathbb{N}$ est
une égalité d'ensembles : elle réclame les deux inclusions, et l'inclusion $\mathbb{N} \subset T_{3}(\Omega)$ demande de
produire une réalisation — l'argument « la probabilité est $> 0$ donc l'événement est non vide » est
le plus économique. (ii) La somme s'arrête à $k = n$ parce que $Y_{3}$ est à valeurs positives : écrire une
somme sur tout $\mathbb{N}$ serait inexact, les termes d'indice $k > n$ n'ayant pas de sens ( $Y_{3} = n - k < 0$ est
l'événement impossible).
### Q34 b)

**Stratégie.** On injecte les expressions des lois de Poisson dans la formule de Q34a), on factorise
$e^{-2\lambda}\frac{\lambda^{n}}{n!}$ et on reconnaît la formule du binôme de Newton.

**Rédaction.** Soit $n \in \mathbb{N}$. D'après Q34a),

$n n$
$P(T_{3} = n) = \sum_{k=0}^{-\lambda}e \frac{\lambda^{k}}{k!} \times e^{-\lambda}\frac{\lambda^{n-k}}{(n - k)!} = e\sum_{k=0}^{-2\lambda} \frac{\lambda^{n}}{k!(n - k)!} = e^{-2\lambda}\frac{\lambda^{n}}{n!} \sum_{k=0}^{n} \frac{n!}{k!(n - k)!},$

où l'on a utilisé $\lambda^{k}\lambda^{n-k} = \lambda^{n} \bigl(p_{n}$ u $\bigr)$ is multipli $é_{n}$ et d $i_{n}$ visé par $n!$. Or $\frac{n!}{k!(n-k)!} = \bigl(_{k}^{n}\bigr)$ et, d'après la formule
du binôme de Newton, $\sum_{k=0}^{n} k = (1 + 1) = 2$ . Donc

$P(T_{3} = n) = e^{-2\lambda}\frac{\lambda^{n}}{n!} 2^{n} = e^{-2\lambda}\frac{(2\lambda)^{n}}{n!}.$

Comme $T_{3}(\Omega) = \mathbb{N}$ et que cette expression est exactement celle de la loi de Poisson de paramètre
$2\lambda$ :
$T_{3} \hookleftarrow\rightarrow \mathcal{P}(2\lambda).$
$\square$

**Commentaire du correcteur.** Le regroupement $\lambda^{k}\lambda^{n-k} = \lambda^{n}$ est le geste décisif; ensuite tout
est dans la reconnaissance du binôme. Contrôle immédiat avec Q32 : $E(T_{3})$ devrait valoir $E(X_{3}) +$
$E(Y_{3}) = 2\lambda$, ce qui est bien l'espérance d'une $\mathcal{P}(2\lambda)$. Piège fréquent : conclure « $T_{3}$ suit une loi
de Poisson de paramètre $\lambda^{2}$ » en confondant somme et produit — l'espérance suffit à écarter cette
réponse.
### Q35 a)

**Stratégie.** Vérification directe par le calcul du produit matrice-vecteur, en notant que le vecteur
proposé n'est jamais nul.

**Rédaction.** Fixons $\omega \in \Omega$ et posons $x = X_{3}(\omega)$, $y = Y_{3}(\omega)$, ainsi que $V = \bigl(x -1 y\bigr)$. Le vecteur

$V$ est non nul, sa seconde composante valant $1$. Or

$\Sigma_{3}V = \bigl(x1 y0\bigr)\bigl(x -1 y\bigr) = \bigl(x(x(x--y)y)++0y\times 1\bigr) = \bigl(x(xx- y)\bigr) = x\bigl(x -1 y\bigr) = xV.$

Donc $V$ est un vecteur propre de $\Sigma_{3}$ :

$\bigl(X^{3} -1 Y^{3}\bigr)$ est vecteur propre de $\Sigma_{3}$ associé à la valeur propre $X_{3}.$

$\square$

**Commentaire du correcteur.** Un vecteur propre est par définition **non nul** : il faut le dire, et ici
c'est gratuit puisqu $\bigl($ e $X$ la s$-$ eco $Y$ nd $\bigr)$ e coordonnée vaut $1$. C'est d'ailleurs pour cela que l'énoncé propose ce
$3 3$
vecteur plutôt que normalisé autrement : la propriété reste vraie même quand $X_{3} = Y_{3}$,
cas où le vecteur devient $\ast\bigl(01\bigr)$.
### Q35 b)

**Stratégie.** $\Sigma_{3}$ est triangulaire inférieure : ses valeurs propres sont ses coefficients diagonaux. On
le justifie par le déterminant, puis on résout le système $(\Sigma_{3} - Y_{3}I_{2})W = 0$ pour exhiber un vecteur
propre.

**Rédaction.** Avec les notations de Q35a), la matrice $\Sigma_{3} - y I_{2}$ est triangulaire inférieure, donc

$det\bigl(\Sigma_{3} - y I_{2}\bigr) = det\bigl(x -1 y 00\bigr) = (x - y) \times 0 - 0 \times 1 = 0.$

La matrice $\Sigma_{3} - y I_{2}$ n'est donc pas inversible : $y = Y_{3}\bigl($ est $\bigr)$ valeur propre de $\Sigma_{3}$.
$0$
Cherchons un vecteur propre associé. Posons $W =$ , qui est non nul. Alors
$1$

$\Sigma_{3}W = \bigl(x1 y0\bigr)\bigl(01\bigr) = \bigl(y0\bigr) = y \bigl(01\bigr) = y W.$

$Y_{3}$ est valeur propre de $\Sigma_{3},$ de vecteur propre associé $\bigl(01\bigr).$

$\square$

**Commentaire du correcteur.** La résolution du système donne d'ailleurs tous les vecteurs propres
associés à $Y_{3}$ : $(\Sigma_{3} - yI_{2})\bigl(_{w2}^{w1}\bigr) = 0$ s'écrit $(x - y)w_{1} = 0$ et $w_{1} = 0$, donc $w_{1}\bigl(=_{0}\bigr)0$ et $w_{2}$ quelconque

— le sous-espace propre associé à $Y_{3}$ est toujours la droite engendrée par $1$ , y compris lorsque
$X_{3} = Y_{3}$. C'est exactement ce qui empêchera la diagonalisation dans ce cas (Q36b)). Le calcul du
déterminant est le seul argument recevable pour « montrer que $Y_{3}$ est valeur propre » : exhiber le
vecteur propre le montre aussi, et c'est même suffisant à soi seul.
### Q36 a)

**S** $k]$ **t** $\bigr)$ **raté**, **g** p **ie** u**.** is oOnnutdiélicsoemlapo $\sigma$ s-eadl'déivtéivnietmé eenttl'i $[$ n $Xd_{3}$ ép $=$ en $Yd_{3}$ a$]$ nsceel.on le système complet dénombrable $\bigl([Y_{3} =$

$k\in\mathbb{N}$

d **R** e **é** u **d** x **a** à **ct** d **i** e **o** u **n** x**.** inLcoamfapmatiilblele $\bigl($ s $[Y$ e $t_{3}$ l $=$ eu $k$ r$]$ r $\bigr)é_{k}u_{\in}n_{\mathbb{N}}$ ioensteustn $\Omega$ sy,sptuèmisqeuceom $Y$ p $($ l $\Omega$ et$) =$ d'é $\mathbb{N}$ v)é.nDemonencts (les événements sont

$3$

$[X_{3} = Y_{3}] = \bigsqcup_{k=0}^{+\infty}\bigl([X_{3} = k] \cap [Y_{3} = k]\bigr),$

réunion dénombrable d'événements deux à deux incompatibles. Par $\sigma$-additivité puis par indépendance de $X_{3}$ et $Y_{3}$ (qui ont de plus la même loi) :

$P(X_{3} = Y_{3}) = \sum_{k=0}^{+\infty}P\bigl([X_{3} = k] \cap [Y_{3} = k]\bigr) = \sum_{k=0}^{+\infty}P(X_{3} = k)P(Y_{3} = k),$

et comme $P(Y_{3} = k) = P(X_{3} = k)$,

$P(X_{3} = Y_{3}) = \sum_{k=0}^{+\infty}P(X_{3} = k)^{2}.$

(La série converge : ses termes sont positifs et ses sommes partielles majorées par $1$, étant les
probabilités d'événements croissants.) $\square$

**Commentaire du correcteur.** La question demande une manipulation de série, donc de la $\sigma$additivité : ce n'est licite que pour une réunion dénombrable d'événements deux à deux incompatibles,
et les deux points doivent être écrits. Le carré vient de l'égalité des lois de $X_{3}$ et $Y_{3}$ (hypothèse de
l'énoncé); sans elle on n'obtiendrait que $\sum_{k} P(X_{3} = k)P(Y_{3} = k)$.
### Q36 b)

**Stratégie.** Double implication. Si $X_{3} /= Y_{3}$, la matrice $2 \times 2$ possède deux valeurs propres réelles
distinctes (Q35), donc est diagonalisable. Si $X_{3} = Y_{3} = c$, la seule valeur propre est $c$ et une matrice
diagonalisable n'ayant que $c$ pour valeur propre serait semblable à $cI_{2}$, donc égale à $cI_{2}$ — ce que
$\Sigma_{3}$ n'est pas, à cause du coefficient $1$.

**Rédaction.** Fixons $\omega$ et posons $x = X_{3}(\omega)$, $y = Y_{3}(\omega)$.
$(\Leftarrow)$ Supposons $x /= y$. D'après Q35, $x$ et $y$ sont deux valeurs propres réelles de $\Sigma_{3}$, distinctes par
hypothèse. Une matrice carrée d'ordre $2$ admettant $2$ valeurs propres distinctes dans $\mathbb{R}$ est diagonalisable dans $\mathbb{R}$ (le nombre de valeurs propres distinctes égale la taille). Donc $\Sigma_{3}$ est diagonalisable
dans $\mathbb{R}$.

$(\Rightarrow)$ Supposons $x = y$ et notons $c$ cette valeur commune. Alors $\Sigma_{3} = \bigl(1c 0c\bigr)$ est triangulaire

inférieure, donc son unique valeur propre est $c$ (de multiplicité $2$). Si $\Sigma_{3}$ était diagonalisable, il
existerait $P \in GL_{2}(\mathbb{R})$ et une matrice diagonale $D$ semblable à $\Sigma_{3}$ ; les coefficients diagonaux de
$D$ étant les valeurs propres de $\Sigma_{3}$, on aurait $D = cI_{2}$, puis $\Sigma_{3} = PcI_{2}P^{-1} = cI_{2}$. Or le coefficient
d'indice $(2,1)$ de $\Sigma_{3}$ vaut $1 /= 0$ : contradiction. Donc $\Sigma_{3}$ n'est pas diagonalisable dans $\mathbb{R}$.

Par contraposée de $(\Rightarrow)$ et avec $(\Leftarrow)$ :

$\Sigma_{3}$ est diagonalisable dans $\mathbb{R} \Leftarrow\Rightarrow X_{3} /= Y_{3}.$

$\square$

**Commentaire du correcteur.** Le sens délicat est le cas $X_{3} = Y_{3}$ : il ne suffit pas de dire « la
valeur propre est double donc ce n'est pas diagonalisable » — une matrice peut être diagonalisable
avec une valeur propre double (par exemple $cI_{2}$). L'argument correct est celui donné : une matrice
diagonalisable dont l'unique valeur propre est $c$ vaut nécessairement $cI_{2}$. On peut aussi conclure par
ldeimsoeunss-ieosnpsadceespsrooupsr-ees:pdac'aepsrpèrsoQpr3e5sbv)a,u $Et_{c}1=/= V2$. $ect\bigl(_{1}^{0}\bigr)$ est de dimension $1 < 2$, donc la somme des
### Q36 c)

**Stratégie.** On combine Q36b) (traduction de l'événement $D_{\lambda}$), Q36a) (calcul de $P(X_{3} = Y_{3})$) et
l'expression de la loi de Poisson.

**Rédaction.** D'après Q36b), $D_{\lambda} = [X_{3} /= Y_{3}]$, événement contraire de $[X_{3} = Y_{3}]$; donc $P(D_{\lambda}) =$
$1 - P(X_{3} = Y_{3})$. D'après Q36a),

$P(X_{3} = Y_{3}) = \sum_{k=0}^{+\infty}P(X_{3} = k)^{2} = \sum_{k=0}^{+\infty}\bigl(e^{-\lambda}\frac{\lambda^{k}}{k!}\bigr)^{2} = \sum_{k=0}^{-2\lambda}^{+\infty}e \frac{\lambda^{2k}}{(k!)^{2}} = e\sum_{k=0}^{-2\lambda}^{+\infty} \frac{\lambda^{2k}}{(k!)^{2}},$

la constante $e^{-2\lambda}$ pouvant être sortie de la somme d'une série convergente. D'où

$+\infty$
$P(D_{\lambda}) = 1 - e\sum_{k=0}^{-2\lambda} \frac{\lambda^{2k}}{(k!)^{2}} .$

$\square$

**C** $e$ ( $o^{-}$ **o** $u^{2}m^{\lambda}$ p $\lambda$ a $m^{2}r^{k}$ **e**$/$ Q **n** $($ 3 $k$ **t** 8$!$ **a**$)$ a $i^{2}$ **r**)— **e**, q **d** ule **u** i cda **c** or **o** nr **r** né **r** ep **e** ou **c** rn **t** t **e** er **u** as **r** yu**.** ornleLinfaaficnsteio)ur.lieCelodaniuffitsrcsôuil.eltL:éapecosoutnrvd $\lambda$ eergpbeeinetnicte,éd $P$ lee $($ v $D$ lears$)$ aéru $\approx$ iec $1$ ea$-$ srtré $($ a $1$ c:q $+\bigl($ u $\lambda e$ i $s_{2}^{-}$ e$)^{\lambda}e$ p $\lambda_{-}a_{2}^{k}$ r$/_{\lambda}k$ Q $\approx!\bigr)3^{2}$ 6 $2$ a $\lambda=$),

$\lambda$
dvaornicabllaespvraolbeanbtil $0$ itpéredsequdeiasgûorneamliesnatb,ilditoénctesnodntvéegrsale $0$ s.— cohérent, puisque pour $\lambda \rightarrow 0^{+}$ les deux
### Q37 a)

**Stratégie.** Une somme finie se programme par une boucle **for** : on initialise un accumulateur à $0$
et on lui ajoute le terme général pour $k$ allant de $0$ à $N$ inclus. On prend garde à **range(N+1)**, qui
s'arrête à $N$.

**Rédaction.**

`import math`

`def Approx_Sum(N):`
```
"""Renvoie la somme des e^(-2)/(k!)^2 pour k allant de 0 a N."""
S = 0.0
for k in range(N + 1):
S = S + math.exp(-2) / math.factorial(k)**2
return S
```
`Approx_Sum(N)` renvoie $\sum^{N} \frac{e^{-2}}{(k!)^{2}} .$

$\frac{k=0}{voie e^{-2} \approx 0,135, Approx_Sum(4) ren}$
Exécution : `Approx_Sum(0)` ren voie $\approx 0,3085$, conformément à
la valeur $\simeq 0,31$ annoncée par l'énoncé en Q37f). $\square$

**Commentaire du correcteur.** Trois fautes classiques : écrire `range(N)`, qui omet le terme $k = N$ ;
oublier le carré au dénominateur, `math.factorial(k)**2` et non `math.factorial(k)`; initialiser `S`
à $1$ « pour le terme $k = 0$ », alors que la boucle le traite déjà. On notera aussi que la division est
une division flottante (`/` et non `//`) : avec `//`, la fonction renverrait $0$, le numérateur $e^{-2}$ étant plus
petit que tous les dénominateurs.
### Q37 b)

**Stratégie.** On raisonne par récurrence sur $n$, à $x \geq 0$ fixé. L'initialisation est un calcul de primitive;
l'hérédité s'obtient par une intégration par parties qui fait baisser l'exposant de $(x - t)$ d'une unité.

**Rédaction.** Soit $x \geq 0$ fixé. Pour $n \in \mathbb{N}$, posons

$R_{n} = \frac{1}{n!} \int_{0}^{x}(x - t)^{n} exp(t)dt$ et $\mathcal{P}(n) : exp(x) - \sum_{k=0}^{n} \frac{x^{k}}{k!} = R_{n}.$

Toutes les intégrales écrites portent sur des fonctions continues sur le segment $[0,x]$, donc sont bien
définies.
$e_{x} -$ In $1$ i.tiDaloisnacti $\mathcal{P}$ on $(0$ ($)n$ e $=$ st $0$ v)r.ai $R$ e$._{0} = \frac{1}{0!} \int_{0}^{x}(x-t)^{0}e^{t} dt = \int_{0}^{x} e^{t} dt = \bigl[e^{t}\bigr]_{0}^{x} = e^{x}-1$. Or $exp(x)-\sum_{k=0}^{0} \frac{x^{k}}{k!} =$

Hérédité. Soit $n \in \mathbb{N}$ tel que $\mathcal{P}(n)$ soit vraie. Les fonctions $t \mapsto (x-t)^{n+1}$ et $t \mapsto e^{t}$ sont de classe
$\mathcal{C}^{1}$ sur $[0,x]$; l'intégration par parties avec $u(t) = (x - t)^{n+1}$, $u^{\prime}(t) = -(n + 1)(x - t)^{n}$, $v^{\prime}(t) = e^{t}$,
$v(t) = e^{t}$ donne

$\int_{0}^{x}(x - t)^{n+1}e^{t} dt = \Bigl[(x - t)^{n+1}e^{t}\Bigr]_{0}^{x} + (n + 1)\int_{0}^{x}(x - t)^{n}e^{t} dt = -x^{n+1} + (n + 1)\int_{0}^{x}(x - t)^{n}e^{t} dt,$

le terme tout intégré valant $0 \cdot e^{x} - x^{n+1} \cdot e^{0} = -x^{n+1}$. En divisant par $(n + 1)!$ et en utilisant
$\frac{n+1}{(n+1)!} = \frac{1}{n!}$ :
$R_{n+1} = -\frac{x^{n+1}}{(n + 1)!} + \frac{1}{n!} \int_{0}^{x}(x - t)^{n}e^{t} dt = -\frac{x^{n+1}}{(n + 1)!} + R_{n}.$

Par hypothèse de récurrence, $R_{n} = exp(x) - \sum_{k=0}^{n} \frac{x^{k}}{k!}$, donc

$R_{n+1} = exp(x) - \sum_{k=0}^{n} \frac{x^{k}}{k!} - \frac{x^{n+1}}{(n + 1)!} = exp(x) - \sum_{k=0}^{n+1} \frac{x^{k}}{k!},$

ce qui est $\mathcal{P}(n + 1)$.
**Conclusion.** Par récurrence, pour tout $n \in \mathbb{N}$ et tout $x \geq 0$ :

$exp(x) - \sum_{k=0}^{n} \frac{x^{k}}{k!} = \frac{1}{n!} \int_{0}^{x}(x - t)^{n} exp(t)dt.$

$\square$

**Commentaire du correcteur.** C'est la formule de Taylor avec reste intégral appliquée à l'exponentielle; l'énoncé attend qu'on l'établisse, donc une récurrence complète, avec initialisation, hérédité
et conclusion. Deux points de rigueur : l'intégration par parties se fait sur le segment $[0,x]$ avec des
fonctions $\mathcal{C}^{1}$ (ce qui suppose $x \geq 0$, hypothèse de l'énoncé), et le terme tout intégré doit être évalué
explicitement — c'est lui qui produit le terme $\frac{x^{n+1}}{(n+1)!}$ qu'on ajoute à la somme. On peut aussi mener
l'hérédité « dans l'autre sens », en partant de $R_{n}$ ; le résultat est le même.
### Q37 c)

**Stratégie.** On majore $e^{t}$ par $e^{x}$ sur $[0,x]$ (croissance de l'exponentielle), puis on calcule l'intégrale
restante, élémentaire.

**Rédaction.** Soient $n \in \mathbb{N}$ et $x \geq 0$. Pour $t \in [0,x]$, on a $t \leq x$ donc $e^{t} \leq e^{x}$ (croissance de $exp$), et
$(x - t)^{n} \geq 0$. Par croissance de l'intégrale sur $[0,x]$ (avec $0 \leq x$) :

$n t x n$
$0 \leq \int_{0}^{x}(x - t) e dt \leq e\int_{0}^{x} (x - t) dt.$

Or une primitive de $t \mapsto (x - t)^{n}$ est $t \mapsto -\frac{(x-t)^{n+1}}{n+1}$, donc

$\int_{0}^{x}(x - t)^{n} dt = \bigl[-\frac{(x - t)^{n+1}}{n + 1}\bigr]_{0}^{x} = 0 + \frac{x^{n+1}}{n + 1} = \frac{x^{n+1}}{n + 1}.$

En divisant par $n! > 0$ et en utilisant Q37b) :

$\forall n \in \mathbb{N}, \forall x \geq 0, 0 \leq exp(x) - \sum_{k=0}^{n} \frac{x^{k}}{k!} \leq \frac{x^{n+1}}{(n + 1)!} exp(x).$

$\square$

**Commentaire du correcteur.** La minoration par $0$ n'est pas demandée mais elle est gratuite et
sert en Q37e) : elle traduit que les sommes partielles de la série exponentielle sous-estiment $e^{x}$ pour
$x \geq 0$. Attention au calcul de $\int_{0}^{x}(x - t)^{n} dt$ : la $\bigl($ dérivée $\bigr)$ de $t \mapsto (x - t)^{n+1}$ est $-(n + 1)(x - t)^{n}$, d'où
le signe $-$ dans la primitive et l'évaluation $0 - -\frac{x^{n+1}}{n+1}$ aux bornes.
### Q37 d)

**Stratégie.** On spécialise Q37c) en $x = 1$ et on identifie le membre de gauche à un reste de la série
exponentielle, dont on sait qu'elle converge vers $e$.

**Rédaction.** La série entière $\sum_{k\geq0} \frac{x^{k}}{k!}$ a pour somme $exp(x)$ sur $\mathbb{R}$ (développement en série entière
usuel); en $x = 1$, $\sum_{k=0}^{+\infty} \frac{1}{k!} = e$, série convergente. Pour $n \in \mathbb{N}$, le reste d'ordre $n$ vaut donc

$\sum_{k=n+1}^{+\infty} \frac{1}{k!} = e - \sum_{k=0}^{n} \frac{1}{k!}.$

Or Q37c) appliqué à $x = 1$ donne exactement $e - \sum_{k=0}^{n} \frac{1}{k!} \leq \frac{1^{n+1}}{(n+1)!}e = \frac{e}{(n+1)!}$. D'où

$\forall n \in \mathbb{N}, \sum_{k=n+1}^{+\infty} \frac{1}{k!} \leq \frac{e}{(n + 1)!} .$

$\square$

**Commentaire du correcteur.** Il faut justifier que le reste existe, c'est-à-dire que la série $\sum \frac{1}{k!}$
converge : c'est le développement en série entière de l'exponentielle, de rayon infini. Le passage de «
$e$ moins la somme partielle » au « reste » est la définition même du reste d'une série convergente;
l'écrire évite de donner l'impression d'un changement d'objet.
### Q37 e)

**Stratégie.** La différence demandée est le reste de la série $\sum \frac{e^{-2}}{(k!)^{2}}$. On le majore terme à terme en
utilisant $(k!)^{2} \geq k!$ (car $k! \geq 1$), puis on applique Q37d).

**Rédaction.** La série $\sum_{k\geq0} \frac{e^{-2}}{(k!)^{2}}$ converge : ses termes sont positifs et majorés par $\frac{e^{-2}}{k!}$, terme
général d'une série convergente. Sa somme et ses sommes partielles vérifient, pour tout $n \in \mathbb{N}$,

$\sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}} - \sum_{k=0}^{n} \frac{e^{-2}}{(k!)^{2}} = \sum_{k=n+1}^{+\infty} \frac{e^{-2}}{(k!)^{2}} \geq 0,$

comme somme d'une série à termes positifs. Pour la majoration : pour tout $k \in \mathbb{N}$, $k! \geq 1$ donc
$(k!)^{2} \geq k!$, d'où $\frac{1}{(k!)^{2}} \leq \frac{1}{k!}$. Par comparaison de séries à termes positifs, puis par Q37d) :

$\sum_{k=n+1}^{+\infty} \frac{e^{-2}}{(k!)^{2}} \leq e^{-2} \sum_{k=n+1}^{+\infty} \frac{1}{k!} \leq e^{-2} \times \frac{e}{(n + 1)!} = \frac{e^{-1}}{(n + 1)!}.$

Finalement
$\forall n \in \mathbb{N}, 0 \leq \sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}} - \sum_{k=0}^{n} \frac{e^{-2}}{(k!)^{2}} \leq \frac{e^{-1}}{(n + 1)!} .$

$\square$

**Commentaire du correcteur.** L'inégalité $(k!)^{2} \geq k!$ tient à $k! \geq 1$ pour tout $k \in \mathbb{N}$ (y compris
$k = 0$ et $k = 1$, où $k! = 1$) : c'est le seul point à vérifier, et il est vite expédié à tort. La constante
finale est $e^{-2} \times e = e^{-1}$ : c'est elle qui rend la question Q37f) calculable sans machine, grâce à
l'encadrement de $100e^{-1}$ fourni par l'énoncé.
### Q37 f)

**Stratégie.** On cherche $N_{0}$ tel que la majoration de Q37e) soit inférieure à $10^{-2}$, c'est-à-dire
$\frac{e^{-1}}{(N0+1)!} \leq 10^{-2}$, soit $(N_{0} + 1)! \geq 100e^{-1}$. On utilise l'encadrement $100e^{-1} \in [36,37]$ et la table des
factorielles.

**Rédaction.** D'après Q37e), la quantité $\Delta_{n} = \sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}} - \sum_{k=0}^{n} \frac{e^{-2}}{(k!)^{2}}$ est positive, donc $\vert\Delta_{n}\vert =$
$\Delta_{n} \leq \frac{e^{-1}}{(n+1)!}$. Il suffit donc de trouver $n$ tel que

$\frac{e^{-1}}{(n + 1)!} \leq 10^{-2} \Leftarrow\Rightarrow (n + 1)! \geq 100e^{-1}.$

L'énoncé donne $100e^{-1} \in [36,37]$, donc il suffit que $(n + 1)! \geq 37$. Or

$4! = 24 < 37$ et $5! = 120 \geq 37.$

Le choix $n + 1 = 5$, c'est-à-dire $n = 4$, convient :

$\frac{e^{-1}}{5!} \leq \frac{0,37}{120} < \frac{37}{100 \times 120} = \frac{37}{12000} < 10^{-2}.$

$N_{0} = 4$ convient $: \vert\sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}} - \sum_{k=0}^{4} \frac{e^{-2}}{(k!)^{2}}\vert \leq 10^{-2}.$

(C'est le plus petit entier convenant via cette majoration : pour $n = 3$, $(n+1)! = 24 < 36 \leq 100e^{-1}$.)
$\square$

**Commentaire du correcteur.** L'inéquation $\frac{e^{-1}}{(n+1)!} \leq 10^{-2}$ doit être transformée en une com-
paraison de factorielles à $100e^{-1}$ : c'est précisément pour cela que l'énoncé fournit l'encadrement
$[36,37]$, et une copie qui écrit « $e^{-1} \approx 0,37$ » sans s'appuyer sur la donnée n'utilise pas l'indication
(les calculatrices étant interdites). Il faut utiliser la borne supérieure $37$ pour conclure que $5!$ suffit,
et la borne inférieure $36$ si l'on veut affirmer que $N_{0} = 3$ ne convient pas.
### Q37 g)

**Stratégie.** On combine la valeur numérique fournie par l'énoncé, `Approx_Sum` $(4) \simeq 0,31$, et l'erreur
d'au plus $10^{-2}$ de Q37f). L'encadrement obtenu est assez fin pour donner une valeur à $10^{-1}$ près,
puis on reporte dans Q36c) avec $\lambda = 1$.

**Rédaction.** Notons $S = \sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}}$. D'après Q37e) et Q37f), $0 \leq S -$ `Approx_Sum` $(4) \leq 10^{-2}$, et

l'énoncé donne `Approx_Sum` $(4) \simeq 0,31$. Donc

$0,31 \lesssim S \lesssim 0,32,$ d'où $S = \sum_{k=0}^{+\infty} \frac{e^{-2}}{(k!)^{2}} \approx 0,3$ à $10^{-1}$ près.

D'après Q36c) avec $\lambda = 1$,
$+\infty$
$P(D_{1}) = 1 - e\sum_{k=0}^{-2} \frac{1^{2k}}{(k!)^{2}} = 1 - S,$

donc $P(D_{1})$ appartient approximativement à $[0,68;0,69]$ et

$P(D_{1}) \approx 0,7$ à $10^{-1}$ près.

$\square$

**Commentaire du correcteur.** L'enchaînement à respecter est : erreur de troncature (Q37e)) $+$
choix de $N_{0}$ (Q37f)) $+$ valeur numérique fournie $\Rightarrow$ encadrement, et seulement ensuite l'arrondi. Le
report dans Q36c) demande de voir que pour $\lambda = 1$ la série $\sum \frac{\lambda^{2k}}{(k!)^{2}}$ vaut $\bigl(\sum_{3}\frac{1}{(k!)^{2}}$ e $\bigr)$ t que le facteur

$-_{2\lambda} -_{2} X 0$
$e = e$ se recombine exactement en $S$. Interprétation : une matrice de Poisson de
$1 Y_{3}$
paramètre $1$ est diagonalisable environ sept fois sur dix.
### Q37 h)

**Stratégie.** On évalue le coût de `math.factorial(k)` à chaque tour de boucle, et on le compare à
la mise à jour incrémentale $k! = (k - 1)! \times k$. On conclut ensuite sur le cas particulier $N_{0} = 4$.

**Rédaction.** Ce n'est pas judicieux en général. À chaque tour de boucle, `math.factorial(k)` recalcule le produit $1\times2\times\cdot\cdot\cdot\times k$ à partir de zéro, soit de l'ordre de $k$ multiplications; le coût total de la
boucle est donc de l'ordre de $\sum_{k=0}^{N} k = \frac{N(N+1)}{2}$ multiplications, c'est-à-dire quadratique en $N$. Or les
factorielles successives se déduisent l'une de l'autre par une seule multiplication ( $k! = (k -1)!\times k$) :
en conservant la valeur précédente dans une variable, on ramène le coût à $N$ multiplications, donc
à un coût linéaire. À cela s'ajoute que les entiers $k!$ deviennent très grands (Python les gère en
précision arbitraire, si bien que chaque multiplication devient elle-même de plus en plus coûteuse).
Version améliorée :

`def Approx_Sum_bis(N):`
```
S, f = 0.0, 1 # f contient k! au debut de chaque tour
for k in range(N + 1):
if k > 0:
f = f * k # une seule multiplication par tour
S = S + math.exp(-2) / f**2
return S
```
Pourquoi cela ne pose pas de problème ici. Le choix retenu est $N_{0} = 4$ (Q37f)) : la boucle ne
fait que $5$ tours, et les factorielles calculées sont $0! = 1$, $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$ — des
entiers minuscules. Le surcoût, de l'ordre de $\frac{4\times5}{2} = 10$ multiplications au lieu de $4$, est totalement
négligeable.

Appel dans la boucle : coût quadratique, non judicieux en général; sans effet ici car $N_{0} = 4.$

$\square$

**Commentaire du correcteur.** La question comporte deux volets et attend deux réponses distinctes : le principe (non, c'est un recalcul redondant, de coût quadratique) et le cas d'espèce (oui,
c'est sans conséquence pour $N_{0} = 4$). Répondre seulement « non, ce n'est pas optimal » laisse la
seconde moitié de la question sans réponse. Le raisonnement doit porter sur le nombre d'opérations,
pas sur une impression de lenteur.
### Q38 a)

**Stratégie.** La règle de d'Alembert appliquée à la série numérique $\sum \frac{x^{k}}{(k!)^{2}}$ pour $x /= 0$ : le quotient
de deux termes consécutifs tend vers $0$, donc la série converge absolument pour tout $x$, et le rayon
est infini.

**Rédaction.** Notons $a_{k} = \frac{1}{(k!)^{2}}$ et fixons $x \in \mathbb{R}^{\ast}$. Les termes $u_{k} = a_{k}x^{k}$ sont tous non nuls et

$\vert\frac{u_{k+1}}{u_{k}}\vert = \frac{(k!)^{2}}{\bigl( \bigr)^{2}}(k + 1)! \vert x\vert = \frac{\vert x\vert}{(k + 1)^{2}} -_{k}-_{\rightarrow}-_{+}-_{\infty}\rightarrow 0 < 1.$

D'après la règle de d'Alembert, la série $\sum u_{k}$ converge absolument, et ce pour tout $x \in \mathbb{R}^{\ast}$ (le cas
$x = 0$ étant trivial). La série entière converge donc absolument en tout point de $\mathbb{R}$; son rayon de
convergence, borne supérieure des $r \geq 0$ tels que $(a_{k}r^{k})$ est bornée, vaut

$R = +\infty.$

$\square$

**Commentaire du correcteur.** La règle de d'Alembert porte sur des séries numériques : on
fixe $x$ d'abord, on écarte $x = 0$ (pour que le quotient ait un sens), puis on conclut. Le calcul
$\frac{(k!)^{2}}{((k+1)!)^{2}} = \frac{1}{(k+1)^{2}}$ est le point technique : le carré au dénominateur donne $(k + 1)^{2}$, non $(k + 1)$. On

peut aussi majorer $\frac{1}{(k!)^{2}} \leq \frac{1}{k!}$ et invoquer le rayon infini de la série exponentielle avec le théorème de
comparaison des rayons.
### Q38 b)

**Stratégie.** La somme d'une série entière est de classe $\mathcal{C}^{\infty}$ sur son intervalle ouvert de convergence,
qui est ici $\mathbb{R}$ tout entier.

**Rédaction.** D'après Q38a), le rayon de convergence de $\sum_{k\geq0} \frac{x^{k}}{(k!)^{2}}$ vaut $R = +\infty$; l'intervalle
ouvert de convergence est donc $] - R,R[= \mathbb{R}$, et la fonction somme

$S : x \mapstochar-\rightarrow \sum_{k=0}^{+\infty} \frac{x^{k}}{(k!)^{2}}$

est définie sur $\mathbb{R}$. Le cours affirme que la somme d'une série entière est de classe $\mathcal{C}^{\infty}$ sur son intervalle
ouvert de convergence; donc $S$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$, en particulier

$x \mapstochar-\rightarrow \sum_{k=0}^{+\infty} \frac{x^{k}}{(k!)^{2}}$ est continue sur $\mathbb{R}.$

$\square$

**Commentaire du correcteur.** Le théorème invoqué porte sur l'intervalle ouvert de convergence :
c'est parce que $R = +\infty$ que cet intervalle est $\mathbb{R}$ tout entier et qu'aucune question de bord ne se
pose. Sans Q38a), la question n'a pas de réponse; il faut donc citer le rayon.
### Q38 c)

**Stratégie.** $g$ est obtenue par composition et produit de fonctions continues : $\lambda \mapsto \lambda^{2}$ (polynomiale),
$S$ (Q38b)) et $\lambda \mapsto e^{-2\lambda}$.

**Rédaction.** Avec $S$ définie comme en Q38b), on a pour tout $\lambda \geq 0$

$+\infty$
$g(\lambda) = 1 - e\sum_{k=0}^{-2\lambda} \frac{\lambda^{2k}}{(k!)^{2}} = 1 - e^{-2\lambda} S\bigl(\lambda^{2}\bigr),$

car $\lambda^{2k} = (\lambda^{2})^{k}$. Or :
— $\lambda \mapsto \lambda^{2}$ est continue sur $[0,+\infty[$ (fonction polynomiale), à valeurs dans $\mathbb{R}$;
— $S$ est continue sur $\mathbb{R}$ (Q38b)); donc $\lambda \mapsto S(\lambda^{2})$ est continue sur $[0,+\infty[$ comme composée de
fonctions continues;
— $\lambda \mapsto e^{-2\lambda}$ est continue sur $[0,+\infty[$ (composée de $\lambda \mapsto -2\lambda$ et de $exp$).

Par produit et somme de fonctions continues,

$+\infty$
$g : \lambda \mapstochar-\rightarrow 1 - e\sum_{k=0}^{-2\lambda} \frac{\lambda^{2k}}{(k!)^{2}}$ est continue sur $[0,+\infty[.$

$\square$

**Commentaire du correcteur.** Le geste à ne pas manquer est la réécriture $\lambda^{2k} = (\lambda^{2})^{k}$, qui transforme la série en $S$ évaluée en $\lambda^{2}$ et ramène tout à Q38b); sans elle, il faudrait justifier directement
la continuité d'une somme de série de fonctions, ce qui sort du cadre. On remarquera que $g$ est en
fait continue sur $\mathbb{R}$ tout entier; l'énoncé se restreint à $[0,+\infty[$ parce que $\lambda$ y est un paramètre de loi
de Poisson.
### Q39

**Stratégie.** D'après Q36c), la probabilité cherchée est $g(\lambda)$, où $g$ est la fonction de Q38c). Il
s'agit donc de résoudre $g(\mu) = \frac{1}{2}$ avec $\mu > 0$. La fonction $g$ étant continue sur $[0,1]$, il suffit
d'encadrer $\frac{1}{2}$ entre $g(0)$ et $g(1)$ et d'appliquer le théorème des valeurs intermédiaires; la majoration
$\sum \frac{1}{(k!)^{2}} \leq \sum \frac{1}{k!} = e$ de Q37e) fournit la minoration de $g(1)$ sans calcul numérique.

**R** $\bigl(X$ **édact** $0$ **io** $\bigr)$ **n.** Pour $\lambda > 0$, si $X_{3}$ et $Y_{3}$ sont indépendantes et suivent la loi $\mathcal{P}(\lambda)$, la probabilité que
$3$
soit diagonalisable dans $\mathbb{R}$ vaut, d'après Q36c), $P(D_{\lambda}) = g(\lambda)$ avec
$1 Y_{3}$

$+\infty$
$g(\lambda) = 1 - e\sum_{k=0}^{-2\lambda} \frac{\lambda^{2k}}{(k!)^{2}}.$

Il s'agit donc de montrer qu'il existe $\mu > 0$ tel que $g(\mu) = \frac{1}{2}$.

Valeur en $0$. Pour $\lambda = 0$, tous les termes de la série sont nuls sauf celui d'indice $k = 0$, qui vaut
$1$; donc $g(0) = 1 - e^{0} \times 1 = 0$.
Minoration en $1$. Pour tout $k \in \mathbb{N}$, $k! \geq 1$ donc $\frac{1}{(k!)^{2}} \leq \frac{1}{k!}$, d'où

$\sum_{k=0}^{+\infty} \frac{1}{(k!)^{2}} \leq \sum_{k=0}^{+\infty} \frac{1}{k!} = e,$

et par conséquent
$+\infty$
$g(1) = 1 - e\sum_{k=0}^{-2} \frac{1}{(k!)^{2}} \geq 1 - e^{-2} \times e = 1 - e^{-1}.$

L'énoncé donne $100e^{-1} \leq 37$, donc $e^{-1} \leq 0,37$ et

$g(1) \geq 1 - 0,37 = 0,63 > \frac{1}{2}.$

Application du théorème des valeurs intermédiaires. La fonction $g$ est continue sur $[0,+\infty[$
(Q38c)), donc en particulier sur le segment $[0,1]$. On a $g(0) = 0 < \frac{1}{2} < 0,63 \leq g(1)$. Le théorème
des valeurs intermédiaires assure l'existence d'un réel $\mu \in]0,1[$ tel que $g(\mu) = \frac{1}{2}$ ; $\mu$ est strictement
positif, puisque $g(0) = 0 /= \frac{1}{2}$ (et $\mu /= 1$ pour la même raison).

Pour ce $\mu > 0$, les variables $X$ et $Y$ indépendantes de loi $\mathcal{P}(\mu)$ vérifient
$\frac{3 3}{\bigl(\bigl(X_{3} 0 \bigr) \bigr)}$

$P$ diagonalisable dans $\mathbb{R} = g(\mu) = \frac{1}{2}.$
$1 Y_{3}$

$\square$

**Remarque.** La fonction $g$ prolonge en $\lambda = 0$ une quantité qui n'est une probabilité que pour
$\lambda > 0$ (la loi de Poisson est définie pour $\lambda > 0$) : la valeur $g(0) = 0$ est celle de la fonction $g$, pas
une probabilité. C'est légitime, car le théorème des valeurs intermédiaires ne porte que sur $g$, et la
conclusion $\mu > 0$ garantit qu'on revient dans le domaine probabiliste.

**Commentaire du correcteur.** Trois points décident de la question. (i) Il faut identifier la probabilité demandée à $g(\mu)$ — c'est Q36c) — sinon on ne sait pas quelle équation résoudre. (ii) Le
théorème des valeurs intermédiaires exige la continuité sur un segment et un encadrement strict de
la valeur visée : la continuité vient de Q38c) et il faut citer cette question. (iii) La minoration de $g(1)$
doit être démontrée, pas empruntée à une valeur numérique : la majoration $\frac{1}{(k!)^{2}} \leq \frac{1}{k!}$ (déjà utilisée en
Q37e)) et la donnée $100e^{-1} \leq 37$ suffisent. On peut aussi partir de la valeur approchée $P(D_{1}) \approx 0,7$
obtenue en Q37g), qui donne $g(1) \geq 0,68$ : c'est correct, mais la voie ci-dessus est indépendante de
la valeur fournie par l'ordinateur. Enfin, il faut conclure sur $\mu > 0$, exigé par l'énoncé.

$1$

$)_{\lambda} 0,75$
$D( 1 - e^{-1} g(1) \geq 1 - e^{-1} > 1_{2}$
$P \frac{1}{2}$
$=$
$)$
$\lambda( g$
$g 0,25$ niveau $\frac{1}{2}$

$0$
$0 \mu 1 2 3 4 5$
$\lambda$

**Figure 6** – Graphe de $\lambda \mapsto g(\lambda) = P(D_{\lambda})$ (Q36c), Q38c)), tracé à partir de valeurs numériques
de la série. Il part de $g(0) = 0$ et croît vers $1$ : plus le paramètre de Poisson est grand, plus il est
probable que $X_{3} /= Y_{3}$, donc que $\Sigma_{3}$ soit diagonalisable. Le niveau $\frac{1}{2}$ est traversé une fois entre $0$ et
$1$ (Q39), au point $\mu$ que la dichotomie de Q40 localise ( $\mu \approx 0,44$).
### Q40

**Stratégie.** On dispose d'une fonction continue $h = g - \frac{1}{2}$ changeant de signe entre deux points
connus : c'est la situation type de la recherche d'un zéro par dichotomie. On décrit l'algorithme et,
ce qui est spécifique ici, la façon d'évaluer $g$ — dont la valeur est la somme d'une série, qu'il faut
tronquer avec une erreur contrôlée.

**Rédaction.** Posons $h(\lambda) = g(\lambda) - \frac{1}{2}$. D'après Q38c) et Q39, $h$ est continue sur $[0,1]$, avec $h(0) =$
$-\frac{1}{2} < 0$ et $h(1) \geq 0,13 > 0$, et $\mu \in]0,1[$ vérifie $h(\mu) = 0$. On propose la **méthode de dichotomie**
sur $[0,1]$ :
1. Initialiser $u_{0} = 0$, $v_{0} = 1$ (on a $h(u_{0}) < 0 < h(v_{0})$).
2. À l'étape $j$, calculer le milieu $m = \frac{u_{j}+v_{j}}{2}$ puis (une valeur approchée de) $h(m)$.
3. Si $h(m) < 0$, poser $u_{j+1} = m$ et $v_{j+1} = v_{j}$ ; sinon poser $u_{j+1} = u_{j}$ et $v_{j+1} = m$.
4. Répéter tant que $v_{j} - u_{j} > \epsilon$, où $\epsilon$ est la précision voulue; renvoyer $\frac{u_{j}+v_{j}}{2}$.

Validité. L'invariant $h(u_{j}) < 0 \leq h(v_{j})$ est conservé par construction; le théorème des valeurs
intermédiaires appliqué à $h$ continue sur $[u_{j},v_{j}]$ garantit donc qu'à chaque étape l'intervalle $[u_{j},v_{j}]$
contient une solution de $h = 0$. La longueur $v_{j} - u_{j} = 2^{-j}$ tend vers $0$, donc l'algorithme s'arrête
et renvoie une valeur approchée de $\mu$ à $\epsilon$ près; il faut $j = \lceil log_{2}(1/\epsilon)\rceil$ étapes, soit une dizaine pour
$\epsilon = 10^{-3}$.

Évaluation de $h$. La valeur $g(m)$ est la somme d'une série : on la calcule en tronquant,

$K$
$g(m) \simeq 1 - e\sum_{k=0}^{-2m} \frac{m^{2k}}{(k!)^{2}},$

l'erreur commise étant majorée, pour $m \in [0,1]$, par $e\sum_{k>K}^{-2m} \frac{m^{2k}}{(k!)^{2}} \leq \sum_{k>K} \frac{1}{k!} \leq \frac{e}{(K+1)!}$ (mêmes
arguments qu'en Q37d) et Q37e)). Prendre $K = 8$ donne une erreur inférieure à $\frac{e}{9!} < 10^{-5}$, largement
ientfélericeaulrceuàl dlae lparéscoimsiomnevsieséfeai:tlceotmesmtedeensiQgn3e7hes)t, ednonmcefittaabnlet $k$ ta$!$ nàt jqouuer $\vert$ p $h$ a $($ r $m$ u$)$ n $\vert$ edmépualstsipelciceatttieoner.reur,

Dichotomie sur $[0,1]$ appliquée à $h = g - \frac{1}{2},$ chaque évaluation de $g$ se faisant par troncature contrôlée de la série.

$\square$

**Commentaire du correcteur.** La question demande une méthode pertinente et une justification
de sa pertinence, pas seulement un nom. Trois éléments font la réponse : le changement de signe
de $h$ sur un intervalle explicite (acquis en Q39), la convergence garantie de la dichotomie pour une
fonction continue changeant de signe, et — point propre à ce sujet — le fait que $g$ n'est pas calculable
exactement, ce qui impose de majorer l'erreur de troncature de la série. Une méthode de Newton
serait plus rapide mais exigerait la dérivée de $g$ et un point de départ assez proche, sans garantie de
convergence : la dichotomie est ici le choix robuste. À titre indicatif, elle donne $\mu \approx 0,44$.

**FIN**
