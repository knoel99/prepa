# Corrigé — Épreuve de Mathématiques C

Banque PT, session 2026 — filière PT
Fonctions homographiques, intégrales à paramètre et un détour par les fonctions de deux variables

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document est donc une copie IA et non un corrigé du jury : il a été rédigé à
partir du seul sujet et des programmes officiels de PTSI et PT. Le troisième bloc de chaque question,
le **Commentaire du correcteur**, ne cite donc aucun rapport; il signale les pièges intrinsèques de
la question — hypothèses à vérifier, cas dégénérés, erreurs de calcul classiques — au vu du seul
énoncé et du programme.

**Thème et fil directeur.** Le sujet part d'un couple de fonctions homographiques $f,g$ associées
à un réel $t_{0} > 0$ (préambule), pour construire, en trois parties largement indépendantes $\bigl($ dans leur $\bigr)$ s
techniques mais reliées par un même objet numérique, une étude complète de la série $\sum ln 1+\frac{(-1)^{n}}{n}$ .
La partie I calcule directement la somme de cette série par un montage d'intégrales et de sommes
partielles télescopiques; la partie II construit, via une famille d'intégrales à paramètre $G_{n}(x)$, une
expression de $e$ comme limite faisant intervenir la même série; la partie III revient sur la même série
par un tout autre biais, celui de l'étude d'un extremum d'une fonction de deux variables, pour montrer
les limites de cette méthode. Le fil directeur explicite, donné par l'énoncé lui-même en conclusion,
est la diversité des notions de convergence (séries entières, séries numériques, combinaisons linéaires
de séries, intégrales à paramètre) et l'usage du calcul différentiel à plusieurs variables pour obtenir
des estimations, pas toujours optimales, de sommes partielles.

**Carte stratégique.** Le sujet est structuré en quatre blocs progressifs :
— Le **préambule** (9 questions) est un exercice classique sur une fonction homographique : dérivabilité, tableau de variations, tangente, tracé, dérivée $n$-ième par récurrence, primitive, formule
de Taylor-Young, développements limités usuels. Il est entièrement du niveau de première année
et conditionne la partie I (les questions 8 e $\bigl($ t 9 y sont $\bigr)$ réutilisées).
— La **partie I** calcule $\sum_{n\geq2} u_{n}$ où $u_{n} = ln 1 + \frac{(-1)^{n}}{n}$ , d'abord en la faisant apparaître comme
somme de deux morceaux (une intégrale trigonométrique et une intégrale de Riemann), puis en
sommant par télescopage. Les questions 3, 6 et 7 sont les plus denses : la question 3 est un
calcul de primitive déguisé, la question 6 demande le bon développement limité, la question 7
une récurrence soignée.
— La **partie II** étudie $G_{n}(x) = \int^{+\infty}_{0} x^{-nt}t^{n} dt$ : convergence, régularité (continuité, dérivabilité
sous le signe intégrale), relation de récurrence en $n$, forme close, série entière associée, puis un
passage à la limite qui réutilise exactement le résultat de télescopage de la partie I via la suite
$\Pi_{N}$.
— Lnesaattiu **p** mr **a** ae **r**,t **t** iop **ie** nui **I** ds **I** e **I** unétue $\vert u$ sdsiae $\vert$ iàle(svpoaelrxottnirrteadmieruecmmestendetxetp $\varphi$ rre $($ ém $x$ se$,$ un $y$ mt$)$ é. $=$ p $x$ a $r^{2} +$ l'é $yn^{2}$ o$-$ nc $l$ é $n$ c $\vert x$ om$-$ m $y$ e $\vert$ :inhseusffisiesnannet), pdo'oinbttecnriitriquunee,

$\sum n$

Il n'y a pas de questions plus ou moins « rentables » à cibler : le sujet est un unique problème filé,
et chaque partie utilise un résultat de la précédente; sauter une question prive les suivantes de leur
point d'appui. L'ordre de traitement conseillé est donc simplement l'ordre de l'énoncé.

## Préambule

**Question 1**

**Stratégie.** On calcule $f^{\prime}$ et $g^{\prime}$ séparément après avoir écrit $f = g - 1$, ce qui rend l'égalité des
dérivées immédiate.
**Rédaction.** Les fonctions $f$ et $g$ sont définies sur $\mathbb{R} \backslash \{t_{0}\}$, quotients de fonctions polynomiales
dont le dénominateur $t_{0} - t$ ne s'annule pas sur cet ensemble : elles y sont donc dérivables, sur le
domaine
$D =] - \infty,t_{0}[\cup]t_{0},+\infty[ .$

On remarque que, pour tout $t \in D$,

$f(t) = \frac{t}{t_{0} - t} = \frac{t - t_{0} + t_{0}}{t_{0} - t} = -1 + \frac{t_{0}}{t_{0} - t} = g(t) - 1.$

Ainsi $f = g - 1$ sur $D$, donc $f^{\prime} = g^{\prime}$ sur $D$. Il reste à expliciter $g^{\prime}$ : en dérivant $t \mapsto (t_{0} - t)^{-1}$,

$g^{\prime}(t) = t_{0} \cdot \frac{1}{(t_{0} - t)^{2}},$ donc $f^{\prime}(t) = g^{\prime}(t) = \frac{t_{0}}{(t_{0} - t)^{2}}$ pour tout $t \in D.$

$\square$

**Commentaire du correcteur.** Le point à ne pas manquer est que $f$ et $g$ ne sont pas égales (elles
diffèrent d'une constante) : c'est cette remarque, et non un calcul indépendant des deux dérivées,
qui rend la question immédiate et évite une erreur de signe dans la dérivation de $g$. Le domaine de
dérivabilité doit être écrit comme réunion de deux intervalles ouverts, jamais comme $\mathbb{R} \backslash \{t_{0}\}$ suivi
d'un calcul global : $f$ et $g$ ne sont pas définies en $t_{0}$.

**Question 2**

**Stratégie.** Le signe de $f^{\prime}$ donne le sens de variation sur chacun des deux intervalles; les limites
aux bornes s'obtiennent en factorisant par le terme dominant.
**Rédaction.** D'après la question 1, $f^{\prime}(t) = t_{0}/(t_{0} - t)^{2} > 0$ pour tout $t \in D$ (le numérateur $t_{0}$
est strictement positif par hypothèse, le dénominateur est un carré non nul). Donc $f$ est strictement
croissante sur $] - \infty,t_{0}[$ et strictement croissante sur $]t_{0},+\infty[$ (ce sont deux affirmations distinctes :
la croissance ne se recolle pas en une seule assertion sur $D$, qui n'est pas un intervalle).
Limites : en écrivant $f(t) = \frac{t}{t_{0} - t} = \frac{1}{- 1}_{\frac{t0}{t}}$ pour $t /= 0$, on a $\frac{t0}{t} \rightarrow 0$ quand $t \rightarrow \pm\infty$, donc

$ff\left(tt\right) \rightarrow\rightarrow+-\infty1$ ;ensi$-t \infty\rightarrow te_{+}$ t,e $t$ n $-+\infty t \rightarrow$. A $0u_{-}$,vdooisninca $f$ g $($ e $t)$ d $\rightarrow$ e $t-_{0}\infty$: s.i $t \rightarrow t_{0}^{-}$, $t_{0} - t \rightarrow 0^{+}$ et $t \rightarrow t_{0} > 0$, donc

$0 0$
$- +$
$\frac{t -\infty t_{0}}{f(t) -1 \nearrow +\infty} \frac{t t_{0} +\infty}{f(t) -\infty \nearrow -1}$

$\square$
**Commentaire du correcteur.** Piège classique : conclure $f$ « croissante sur $\mathbb{R}$ » en oubliant
que $t_{0}$ n'est pas dans le domaine et que les deux branches ne se raccordent pas (la limite à gauche
en $t_{0}$ est $+\infty$, celle à droite $-\infty$, discontinuité de deuxième espèce). La limite $-1$ en $\pm\infty$ doit être
justifiée par un calcul (division par $t$), pas seulement affirmée.

**Question 3**

**Stratégie.** Tangente en un point : $y = f(0) + f^{\prime}(0)(t - 0)$.

**Rédaction.** $f(0) = 0$ et, d'après la question 1, $f^{\prime}(0) = t_{0}/t_{0}^{2} = 1/t_{0}$. L'équation de la tangente
$T$ en $0$ est donc
$T : y = \frac{t}{t_{0}} .$

$\square$

**Commentaire du correcteur.** Ne pas confondre l'équation de la tangente avec celle de la
sécante; ici le calcul est immédiat car $f(0) = 0$, mais il faut tout de même l'écrire (un jury sanctionne
un résultat juste tombé du ciel sans le point de passage).

**Question 4**

**Stratégie.** Pour $t_{0} = 1$, $f(t) = t/(1 - t)$; on trace les deux branches de part et d'autre de
l'asymptote verticale $t = 1$, l'asymptote horizontale $y = -1$, et la tangente $T : y = t$ obtenue à la
question précédente.
**Rédaction.** Pour $t_{0} = 1$ : $f(t) = \frac{t}{1 - t}$, asymptote verticale $t = 1$, asymptote horizontale $y = -1$

(d'après la question 2), tangente en $0$ d'équation $y = t$ (question 3, avec $t_{0} = 1$). Le graphe est reporté
en figure 1, à l'échelle demandée (une unité pour un centimètre dans la version manuscrite; l'échelle
est respectée dans les proportions du tracé ci-dessous).

$f(t)$
$6$

$4$

$2$
$\frac{t}{-4 -3 -2 -1 1 2 3 4 5 6}$

$-2$

$-4$

$-6 f$ sur les deux branches
tangente $T : y = t$

**Figure 1** – Graphe de $f(t) = t/(1 - t)$ ( $t_{0} = 1$), tangente $T$ en $0$ (droite $y = t$), asymptotes $t = 1$
et $y = -1$.

$\square$

**Commentaire du correcteur.** Le tracé doit montrer la branche de gauche croissante de $-1$
(exclu) vers $+\infty$, et la branche de droite croissante de $-\infty$ vers $-1$ (exclu) : un tracé qui ferait
passer une seule courbe continue par $t_{0}$ contredirait la question 2. La tangente $T$ est sécante à la
courbe uniquement en $0$ ici (pas de point d'inflexion sur cette branche), il ne faut pas la dessiner
tangente ailleurs.

**Question 5**

**Stratégie.** On utilise $f = g-1$ (question 1) pour ramener le calcul de $f^{(n)}$ à celui de $g^{(n)}$, obtenu
par récurrence sur $n$.
**Rédaction.** Puisque $f = g - 1$ sur $D$ et que la fonction constante $-1$ est de dérivée nulle à
tout ordre, $f^{(n)} = g^{(n)}$ sur $D$ pour tout $n \geq 1$. Montrons par récurrence sur $n \geq 1$ que $g$ est $n$ fois

dérivable sur $D$ et que
$g^{(n)}(t) = \frac{n!t_{0}}{(t_{0} - t)^{n+1}} (t \in D).$ ( $H_{n}$)

Initialisation ( $n = 1$) : $g^{\prime}(t) = t_{0}/(t_{0} - t)^{2}$ (question 1), soit $(H_{1})$ avec $1! = 1$.
Hérédité. Supposons $(H_{n})$ vraie pour un $n \geq 1$. La fonction $t \mapsto (t_{0} - t)^{-(n+1)}$ est dérivable sur
$D$ (composée de $t \mapsto t_{0} - t$, affine, et de $u \mapsto u^{-(n+1)}$, dérivable sur $\mathbb{R}^{\ast}$), donc $g^{(n)}$ est dérivable sur
$D$, c'est-à-dire $g$ est $(n + 1)$ fois dérivable sur $D$, et

$g^{(n+1)}(t) = \frac{d}{dt}\Bigl[n!t_{0} (t_{0} - t)^{-(n+1)}\Bigr] = n!t_{0} \cdot \bigl( - (n + 1)\bigr)(t_{0} - t)^{-(n+2)} \cdot (-1) = \frac{(n + 1)!t_{0}}{(t_{0} - t)^{n+2}},$

ce qui est $(H_{n+1})$. Par récurrence, $(H_{n})$ est vraie pour tout $n \geq 1$, donc $f$ est $n$ fois dérivable sur
$] - \infty,t_{0}[$ et sur $]t_{0},+\infty[$ et

$f^{(n)}(t) = g^{(n)}(t) = \frac{n!t_{0}}{(t_{0} - t)^{n+1}} (n \geq 1, t \in D).$

$\square$

**Commentaire du correcteur.** La récurrence porte sur l'existence de la dérivée $(n + 1)$-ième
et sa formule simultanément : il faut le dire explicitement (une récurrence qui ne prouverait que la
formule, en admettant l'existence, serait incomplète). L'erreur de signe est le piège classique de ce
type de calcul : deux dérivations successives de $(t_{0} - t)^{-k}$ font apparaître deux facteurs $(-1)$ qui se
compensent, mais une seule dérivation en laisse un — le vérifier explicitement à chaque pas évite
l'erreur.

**Question 6**

**Stratégie.** Primitive de $g$ par changement de variable affine $w = t_{0} - t$; primitive de $f$ par
$f = g - 1$.
**Rédaction.** Sur chacun des deux intervalles de $D$, en posant $w = t_{0} - t$ (donc $dw = -dt$),

$\int \frac{t_{0}}{t_{0} - t} dt = \int \frac{t_{0}}{w} (-dw) = -t_{0} ln\vert w\vert + C = -t_{0} ln\vert t_{0} - t\vert + C.$

On choisit la constante nulle :
$\frac{G(t) = -t_{0} ln\vert t_{0} - t\vert}{f est G moins une primi}$
$.$

Puisque $f = g - 1$, une primitive de tive de la fonction constante $1$, soit

$F(t) = -t_{0} ln\vert t_{0} - t\vert - t .$

$\square$

$t >$ **C** $t$ **o**, **m** $t$ **m**$-$ **e** $t$ **n** $<$ **ta** $0$ **ir**, **e** et **d** $l$ **u** $n($ **c** $t$ **o**$-$ **rre** $t)$ **ct** n **e**'e **u** x **r** i**.** stIel pfaaust. Lécariprerim $ln$ it $\vert t$ i $v_{0}$ e$-Ft\vert$ saevdecédluaitvadleeu $G$ r asbansosluneou:vseuarulacablcrualncdhèes
$0 0 0$
qu'on a vu $f = g - 1$ à la question 1; recalculer $F$ indépendamment fait perdre du temps et risque
une erreur de signe.

**Question 7**

**Stratégie.** Énoncé du cours, à restituer avec les hypothèses exactes.
**Rédaction.** Formule de Taylor-Young à l'ordre $n$ : si $\psi$ est une fonction de classe $\mathscr{C}^{n}$ sur $I$ (ou
seulement au voisinage de $x_{0} \frac{0}{n (k)}$ dans $I$), alors, quand $h \rightarrow 0$ (avec $x + h \in I$),

$\psi(x_{0} + h) = \sum_{k=0} \frac{\psi (x_{0})}{k!} h^{k} + o(h^{n}) .$

$\square$

**Commentaire du correcteur.** Deux points de vigilance, sanctionnés dans ce type de restitution
de cours : ne pas oublier le facteur $1/k!$ dans chaque terme, et préciser l'hypothèse de régularité ( $\psi$
de classe $\mathscr{C}^{n}$ au voisinage de $x_{0}$) — c'est elle qui distingue Taylor-Young de la simple existence d'un
développement limité formel.

**Question 8**

**Stratégie.** On applique la question 5 (et donc la question 7) au cas particulier $t_{0} = 1$, $x_{0} = 0$ :
la fonction $t \mapsto 1/(1 - t)$ n'est autre que $g$ pour $t_{0} = 1$.
**Rédaction.** La fonction $t \mapsto \frac{1}{1 - t}$ est définie sur $\mathbb{R}$ . C'est la fonction $g$ de l'énoncé avec
$\frac{\backslash \{1\}}{\mathscr{C}^{\infty} (en p} n$
$t_{0} = 1$; elle est donc, d'après la question 5, de classe articulier $\mathscr{C}$ ) sur un voisinage de $0$
(qui appartient à $] - \infty,1[$), avec, pour tout $k \geq 1$,

$g^{(k)}(0) = \frac{k! \cdot 1}{(1 - 0)^{k+1}} = k!,$

et $g(0) = 1$. Par la formule de Taylor-Young (question 7) appliquée en $x_{0} = 0$ à l'ordre $n$,

$\frac{1}{1 - t} = g(0) + \sum_{k=1}^{n} \frac{g^{(k)}(0)}{k!} t^{k} + o(t^{n}) = 1 + \sum_{k=1}^{n} \frac{k!}{k!} t^{k} + o(t^{n}),$

soit
$\frac{1}{1 - t} = \sum_{k=0}^{n k}t + o(t^{n}) (t \rightarrow 0).$

$\square$

**Commentaire du correcteur.** L'énoncé demande de « détailler » : la valeur ajoutée attendue
ici est précisément de réutiliser la dérivée $n$-ième déjà calculée à la question 5 plutôt que de la
recalculer indépendamment (ce que ferait un candidat qui n'aurait pas repéré que $1/(1 - t) = g(t)$
pour $t_{0} = 1$). Le domaine de définition $\mathbb{R} \backslash \{1\}$ doit précéder le développement limité, qui lui n'est
valable qu'au voisinage de $0$.

**Question 9**

**Stratégie.** On intègre terme à terme le développement limité de la question 8, appliqué à l'ordre
$n - 1$ à la dérivée de $ln(1 - t)$.

**Rédaction.** La fonction $t \mapsto ln(1 - t)$ est définie sur $] - \infty,1[$ (il faut $1 - t > 0$). Sa dérivée
est $t \mapsto -\frac{1}{1 - t}$, de classe $\mathscr{C}^{\infty}$ au voisinage de $0$. D'après la question 8, à l'ordre $n - 1$,

$-\frac{1}{1 - t} = -\sum_{k=0}^{n-1 k}t + o(t^{n-1}).$

La primitive de $t \mapsto ln(1-t)$ qui s'annule en $0$ (car $ln(1-0) = 0$) est obtenue en primitivant terme à
terme ce développement limité (résultat licite pour une fonction $\mathscr{C}^{\infty}$, la primitivation d'un $o$ d'ordre
$n - 1$ donnant un $o$ d'ordre $n$) :

$ln(1 - t) = -\sum_{k=1}^{n} \frac{t^{k}}{k} + o(t^{n}) (t \rightarrow 0).$

$\square$

**Commentaire du correcteur.** Erreur fréquente : oublier le signe global devant la somme, ou
décaler l'indice (écrire $\sum^{n}_{k=0}$ au lieu de $\sum^{n}_{k=1}$ : le terme $k = 0$ de $-1/(1 - t)$ contribue, après
primitivation, au terme $k = 1$ de $ln(1 - t)$, pas au terme constant qui est nul). Le domaine $] - \infty,1[$
(et non $\mathbb{R} \backslash \{1\}$) doit être justifié par la présence du logarithme.
## Partie I

**Question 1**

**Stratégie.** Décomposition en éléments simples de $h(t) = 1/(t + t^{2}) = 1/(t(1 + t))$.
**Rédaction.** Pour $t > 0$, $t(1 + t) /= 0$ et la décomposition en éléments simples s'écrit $\frac{1}{t(1+t)} =$
$\frac{1}{t} - \frac{1}{1+t}$ (immédiat en réduisant au même dénominateur : le numérateur $(1+t)-t = 1$ redonne bien
$1$). Une primitive de $h$ sur $\mathbb{R}_{+}^{\ast}$ est donc

$H(t) = lnt - ln(1 + t) = ln\bigl(\frac{t}{1 + t}\bigr) .$

$\square$

**Commentaire du correcteur.** La décomposition en éléments simples est immédiate ici (pôles
simples $0$ et $-1$, mais seul $t > 0$ nous intéresse); l'écriture compacte $ln(t/(1+t))$ sera réutilisée telle
quelle à la question suivante, il est donc utile de la garder sous cette forme plutôt que sous la forme
séparée $lnt - ln(1 + t)$.

**Question 2**

**Stratégie.** Convergence par équivalent en $+\infty$ (référence de Riemann), puis calcul direct via la
primitive $H$.
**Rédaction.** Pour $n \geq 2$ fixé, $h$ est continue et positive sur $[n,+\infty[$, et $h(t) = \frac{1}{t + t^{2}} t_{\rightarrow}\sim_{+\infty} \frac{1}{t^{2}}$. Or

$t \mapsto 1/t^{2}$ est intégrable en $+\infty$ (intégrale de Riemann, exposant $2 > 1$). Par équivalence de fonctions
positives, $h$ est donc intégrable sur $[n,+\infty[$ : l'intégrale $\int^{+\infty}_{n} h$ converge (absolument, $h \geq 0$).

Pour la valeur, d'après la question 1, pour tout $T > n$,

$\int_{n}^{T} \frac{dt}{t + t^{2}} = H(T) - H(n) = ln\bigl(\frac{T}{1 + T}\bigr) - ln\bigl(\frac{n}{1 + n}\bigr).$

Quand $T \rightarrow +\infty$, $\frac{T}{1 + T} \rightarrow 1$ donc $ln\bigl(\frac{T}{1+T}\bigr) \rightarrow 0$. Ainsi

$\int_{n}^{+\infty} \frac{dt}{t + t^{2}} = -ln\bigl(\frac{n}{1 + n}\bigr) = ln\bigl(\frac{n + 1}{n}\bigr) .$

$\square$

**Commentaire du correcteur.** Il faut distinguer les deux temps : d'abord justifier la convergence (par un argument qualitatif, l'équivalent en $+\infty$), ensuite seulement calculer la valeur par
passage à la limite dans une primitive explicite. Sauter l'étape de convergence pour se jeter sur le
calcul est le défaut le plus fréquemment relevé sur ce type de question.

**Question 3**

**Stratégie.** On calcule séparément l'intégrale trigonométrique par changement de variable $s = nt$
puis primitive $s \mapsto -ln(n + coss)$, on additionne le résultat de la question 2, puis on simplifie le
logarithme obtenu.
**Rédaction.** Posons $I_{n} = \int_{0}^{\pi} \frac{sin(nt)}{n + cos(nt)} dt$. Le changement de variable $s = nt$ (donc $ds = ndt$,

$t : 0 \rightarrow \pi \Leftrightarrow s : 0 \rightarrow n\pi$) donne
$I_{n} = \frac{1}{n} \int_{0}^{n\pi} \frac{sins}{n + coss} ds.$

La fonction $s \mapsto -ln(n + coss)$ est bien définie et dérivable sur $\mathbb{R}$ car $n \geq 2 > 1 \geq \vert coss\vert$ donc
$n + coss > 0$; sa dérivée est $s \mapsto \frac{sins}{n + coss}$. Donc

$\int_{0}^{n\pi} \frac{sins}{n + coss} ds = \bigl[ - ln(n + coss)\bigr]_{0}^{n\pi} = ln(n + 1) - ln\bigl(n + cos(n\pi)\bigr) = ln\bigl(\frac{n + 1}{n + (-1)^{n}}\bigr),$

en utilisant $cos(n\pi) = (-1)^{n}$. D'où

$-nI_{n} = -ln\bigl(\frac{n + 1}{n + (-1)^{n}}\bigr) = ln\bigl(\frac{n + (-1)^{n}}{n + 1}\bigr).$

En ajoutant le résultat de la question 2,

$u_{n} = ln\bigl(\frac{n + (-1)^{n}}{n + 1}\bigr) + ln\bigl(\frac{n + 1}{n}\bigr) = ln\bigl(\frac{n + (-1)^{n}}{n + 1} \cdot \frac{n + 1}{n}\bigr) = ln\bigl(\frac{n + (-1)^{n}}{n}\bigr),$

soit $\bigl( \bigr)$
$u_{n} = ln 1 + \frac{(-1)^{n}}{n} (n \geq 2).$

$\square$

**Commentaire du correcteur.** La difficulté est purement calculatoire mais s'enchaîne mal si
l'on ne pose pas $I_{n}$ explicitement avant de commencer : le changement de variable $s = nt$ fait
apparaître une borne $n\pi$ qui dépend de $n$, ce qui est correct mais surprend si on ne l'a pas anticipé.
Il faut vérifier $n + coss > 0$ avant d'écrire le logarithme (sinon la primitive $-ln(n + coss)$ n'a pas
de sens) : c'est automatique ici puisque $n \geq 2$, mais cela doit être dit.

**Question 4**

**Stratégie.** Composition de limites dans l'e $\bigl($ xpression $\bigr)$ obtenue à la question 3.
et $ln$ **R** e **é** s **d** t **a** c **c** o **t** n **i** t **o** i **n** nu**.** eDe'anp $1$ rèasvleacq $l$ u $n$ e $1$ st $=$ ion $0$,3p, a $ur_{n}$ c $=$ om $ln$ po $1$ s $+$ iti $\frac{(-1)^{n}}{n}$ on de.liCmoimtems,e $\vert\frac{(-1)^{n}}{n}\vert = \frac{1}{n} \rightarrow 0$ quand $n \rightarrow +\infty$,

$n_{\rightarrow}lim_{+\infty}u_{n} = 0 .$

$\square$

**Commentaire du correcteur.** Cette limite nulle est une condition nécessaire de convergence
de $\sum u_{n}$ (le terme général d'une série convergente tend vers $0$) : elle ne dit rien sur la nature de
la série, question traitée seulement à la question 6. Il ne faut pas conclure ici, à tort, que la série
converge.

**Question 5**

**Stratégie.** Linéarité de la limite des sommes partielles.
**Rédaction.** Notons, pour $N \geq 0$, $A_{N} = \sum_{N}^{N}_{n=0} a_{n}$ et $B_{N} = \sum^{N}_{n=0} b_{n}$ (en adaptant l'indice de
départ si besoin). Par hypothèse, $(A_{N})$ et $(B )$ convergent, vers des réels $A$ et $B$ respectivement.
Notons $C_{N} = \sum^{N}_{n=0}(a_{n} + \lambda b_{n})$. Par linéarité de la somme finie, $C_{N} = A_{N} + \lambda B_{N}$ pour tout $N$.
P $N$ ar $\rightarrow$ op $+$ é $\infty$ ra.tiDonosncsu $($ r $C$ les$)$ lciomnivteersg(ec,ocm'ebstin-àa-idsoirne linéaire de suites convergentes), $C_{N} \rightarrow A + \lambda B$ quand
$N$

$\sum(a_{n} + \lambda b_{n})$ converge, et $\sum(a_{n} + \lambda b_{n}) = \sum a_{n} + \lambda\sum b_{n} .$

$\square$

**Commentaire du correcteur.** Le résultat est élémentaire mais sa rédaction complète exige de
nommer explicitement les suites de sommes partielles : c'est ce formalisme qui sera invoqué tel quel
à la question 6 pour sommer un développement limité terme à terme.

**Question 6**

**Stratégie.** On développe $u_{n}$ à l'aide d'un développement limité en $h = 1/n$ (indication de
l'énoncé), on identifie une partie « série alternée » et une partie « reste absolument convergent »,
puis on invoque la question 5.
**Rédaction.** Pour $n \rightarrow +\infty$, posons $\epsilon_{n} = (-1)^{n}/n \rightarrow 0$. D'après le développement limité usuel
$ln_{2}(1 + \epsilon)_{2}= \epsilon - \frac{\epsilon^{2}}{2} + o(\epsilon^{2})$ quand $\epsilon \rightarrow 0_{n}$ (cas $n = 2$ de la question 9 du préambule), et comme

$\epsilon_{n} = 1/n$ ne dépend pas du signe de $(-1)$ ,

$u_{n} = \frac{(-1)^{n}}{n} - \frac{1}{2n^{2}} + o\bigl(\frac{1}{n^{2}}\bigr) = \frac{(-1)^{n}}{n} + v_{n}, v_{n} := u_{n} - \frac{(-1)^{n}}{n} = O\bigl(\frac{1}{n^{2}}\bigr).$

Convergence. La série $\sum \frac{(-1)^{n}}{n}$ converge (série alternée : terme général de signe alterné, $\bigl(\frac{1}{n}\bigr)$ dé-

croissante et tendant vers $0$, critère spécial des séries alternées). La série $\sum v_{n}$ converge absolument :
$v$ c $o^{n}$ n $=$ ver $O$ g $($ e $1/$ (R $n^{2}$ ie$)$ mdaonnnc,, àexppaorstairntd' $2$ un $>$ ce $1$ r)t,aidnornacng $\sum$, $\vert\vert vv^{n}\vert\vert \leq$ co $C$ nv$/$ e $nr^{2}$ gepop $\bigl($ uarr ucnoemcpoanrsa $\bigr)$ tiasonnted $C$ e $>$ sér $0$ ie,setà $\sum$ ter $1$ m$/ne^{2}$ s

positifs. D'après la question 5 (avec $\lambda = 1$), la série $\sum^{n}u_{n} = \sum \frac{(-1)^{n}}{n} + v_{n}$ **converge**.

Convergence absolue. On a $\vert u_{n}\vert = \vert\frac{(-1)^{n}}{n} + v_{n}\vert n_{\rightarrow}\sim_{\infty} \frac{1}{n}$ (car $v_{n} = o(1/n)$), donc $\sum\vert u_{n}\vert$ est de

même nature que $\sum1/n$ (équivalence de séries à termes positifs), qui **diverge** (série harmonique).
Donc
$\sum u_{n}$ converge, mais ne converge pas absolument (série semi-convergente).
$\square$

**Commentaire du correcteur.** Le point technique est de bien isoler, dans le développement
limité, un terme en $(-1)^{n}/n$ (dont on connaît la nature par le critère spécial) et un reste $O(1/n^{2})$
(absolument convergent) : sommer directement le développement limité sans cette décomposition,
ou oublier que $\epsilon_{n}^{2} = 1/n^{2}$ ne change pas de signe, sont les deux erreurs les plus probables. Pour la
acobnsovleureg)endcéejàabétsaobluliee, sle'érqauitivcaolnetnrtad $\vert u$ i $c^{n}$ t $\vert$ o $\sim$ ire $1/$ a $n$ veecslt'élneopnociéntquciléd;elmeacnodnefodn'dérteudaiveerclelas dcoeunvxesrégpeanrcéem(ennotn.

**Question 7**

**(a) Stratégie.** On établit la formule par récurrence sur $N$, en distinguant à chaque étape le
terme d'indice pair ajouté et le terme impair qui le précède, via l'expression explicite de $u_{n}$ selon la
parité de $n$ obtenue à la question 3.

$(-1$ **R**$)_{n}$ **é** $=$ **da**$-$ **ct** $1$ **io** d **n** on**.** cD $u$'ap $=$ rès $ln$ l $\bigl(a_{\frac{n-1}{n}}$ que $\bigr)$ s.tiMonon3t,ropnosurpa $n$ r préaciru,r $($ r$-$ en $1$ c$)e^{n}$ s $=$ ur $1N$ do $\geq$ nc $1 u:_{n} = ln\bigl(\frac{n+1}{n}\bigr)$; pour $n$ impair,

$n$

$S_{2N} = ln\bigl(\frac{2N + 1}{2N}\bigr).$ ( $P_{N}$)

$l$ I $n$ n $\bigl($ i $t_{\frac{2\cdot1+1}{2\cdot1}}$ ialisa $\bigr)$ t.ion ( $N = 1$) : $S_{2} = u_{2} = ln\bigl(\frac{3}{2}\bigr)$ (terme pair, formule ci-dessus avec $n = 2$), qui est bien

Hérédité. Supposons $(P_{N})$ vraie. Alors

$S_{2(N+1)} = S_{2N} + u_{2N+1} + u_{2N+2}.$

LDe'otùe,rmaveec $2N$ l'hy $+$ p $1$ otehsètseimdpeariércu: r $ur_{2}e_{N}$ n $c_{+}e_{1}$, $= ln\bigl(\frac{2N}{2N+1}\bigr)$. Le terme $2N + 2$ est pair : $u_{2N+2} = ln\bigl(\frac{2N+3}{2N+2}\bigr)$.

$S_{2(N+1)} = ln\bigl(\frac{2N + 1}{2N}\bigr)+ln\bigl(\frac{2N}{2N + 1}\bigr)+ln\bigl(\frac{2N + 3}{2N + 2}\bigr) = ln\bigl(\frac{2N + 1}{2N} \cdot \frac{2N}{2N + 1} \cdot \frac{2N + 3}{2N + 2}\bigr) = ln\bigl(\frac{2N + 3}{2N + 2}\bigr),$

les deux premiers facteurs se simplifiant en $1$. C'est bien $(P_{N+1})$. Par récurrence, pour tout $N \geq 1$,

$S_{2N} = ln \frac{2N + 1}{2N} .$

$\square$

**(b) Stratégie.** Comparaison directe à partir des expressions explicites de $u_{2n}$ et $u_{2n+1}$ selon
la parité, déjà établies au (a).
**Rédaction.** Pour $n \geq 1$, $2n$ est pair et $2n + 1$ est impair, donc, d'après les expressions de la
question (a),

$u_{2n} = ln\bigl(\frac{2n + 1}{2n}\bigr), u_{2n+1} = ln\bigl(\frac{2n}{2n + 1}\bigr) = -ln\bigl(\frac{2n + 1}{2n}\bigr) = -u_{2n}.$

$u_{2n+1} = -u_{2n} (n \geq 1).$
$\square$

**Commentaire du correcteur.** Cette identité est plus forte qu'une simple comparaison de signe
(l'un est positif, l'autre négatif, ce qui se voit déjà sur les expressions du (a)) : c'est l'égalité exacte
$u_{2n+1} = -u_{2n}$ qui permet le télescopage complet utilisé au (c).

**(c) Stratégie.** On regroupe les termes de $S_{2N-1}$ deux par deux, $u_{2n} + u_{2n+1}$, en utilisant le
(b).
**Rédaction.** Pour $N \geq 2$, la somme $S_{2N-1} = \sum^{2N-1}_{k=2} u_{k}$ comporte $2N - 2 = 2(N - 1)$ termes,
d'indices $2,3,...,2N - 1$, que l'on regroupe en $N - 1$ paires consécutives $(u_{2n},u_{2n+1})$ pour $n =$
$1,...,N - 1$ :
$S_{2N-1} = \sum_{n=1}^{N-1}\bigl(u_{2n} + u_{2n+1}\bigr).$

D'après le (b), chaque parenthèse est nulle. Donc

$S_{2N-1} = 0 (N \geq 2).$

$\square$

**Commentaire du correcteur.** On peut aussi retrouver ce résultat à partir du (a) : $S_{2N-1} =$
$S_{2N} - u_{2N} = ln \frac{2N+1}{2N} - ln \frac{2N+1}{2N} = 0$, ce qui est une vérification de cohérence utile entre les deux
questions mais ne dispense pas de la justifier par le regroupement du (b), qui est la méthode attendue
par l'indication de l'énoncé.

**(d) Stratégie.** La suite des sommes partielles $(S_{N})_{N\geq2}$ a ses deux sous-suites extraites (indices
pairs, indices impairs) qui convergent vers l $\bigl($ a mêm $\bigr)$ e limite.
e $St_{2N}(SR_{-1}$ **éd** $=$ **ac** $0)$ **ti** p **o** o **n** u,**.** rqDtuoi'aurpterc $N$ èosuv $\geq$ lere $2$ (n,at)d,too $S$ nu $c^{2}s^{N}$ elens $=$ pina $l$ d $n$ rtici $c^{\frac{2N+1}{2N}}$ eusl $N$ ier $\geq S\rightarrow_{2}2_{N}à_{-}ln_{1}$ p $1$ a $\rightarrow$ rt $=$ i $0$ r. $0$ dL'uqenusacdneedrutxa $N$ insu $\rightarrow$ ritaens $+$ g,e $\infty$ xcto.rnaDvite'erasgper $($ nè $S$ t $s_{2N}$ vlee$)r_{N}$ s( $c_{\geq}$ l) $a_{1}$,

$2N-1 N\geq2$
même limite $0$; donc $(S_{N})_{N\geq2}$ converge vers $0$ (ce qui redémontre au passage la convergence déjà
établie à la question 6, et en donne cette fois la valeur exacte). Donc

$\sum_{n=2}^{+\infty}u_{n} = 0 .$

$\square$

**Commentaire du correcteur.** Il faut justifier que les deux sous-suites (pairs, impairs) suffisent
à conclure sur la suite entière : c'est un argument classique (toute suite dont les sous-suites des termes
pairs et impairs convergent vers une même limite converge vers cette limite), qu'il ne faut pas laisser
implicite. Le résultat est remarquable : la série harmonique alternée « perturbée » $\sum ln(1+(-1)^{n}/n)$
a une somme exactement nulle, pas seulement convergente.

$SN = \sum^{N}_{k=2} uk$
$0.4$

$0.3$

$N 0.2$
$S$
$0.1$

$0$

$2 3 4 5 6 7 8 9 10 11 12 13 14$
$n$

**Figure 2** – Sommes partielles $S_{N}$ : nullité aux rangs impairs (question 7(c)) et décroissance vers $0$
aux rangs pairs (question 7(a)), conformément à la question 7(d).
## Partie II

**Question 1**

**Stratégie.** Comparaison à une exponentielle décroissante : à $x > 1$ et $n \geq 1$ fixés, l'intégrande
décroît exponentiellement vite devant la croissance polynomiale de $t^{n}$.
**Rédaction.** Soit $x > 1$ et $n \geq 1$ fixés. Posons $\varphi_{n}(t) = x^{-nt}t^{n} = t^{n}e^{-ntlnx}$ pour $t \geq 0$, continue
et positive sur $[0,+\infty[$. Puisque $x > 1$, $lnx > 0$, donc $nlnx > 0$, et par croissances comparées,
$o$ i $tn^{n}$) $t^{+}$. $é^{2}$ Eg $e$ r $n^{-}a^{n}$ b $0^{t}$, $l^{l}e^{n}\varphi^{x}$ en $\rightarrow$ e $+$ st $\infty0$ co(nqRtuiianenumdeadn $t$ onn $\rightarrow$),c $\varphi$ l $+'_{n}$ in $\infty$ etés,tgrcian'eltesétgn-rà'ay-dbpilreoeseen $\varphi p^{n}+$ a $($ s $t\infty)$ de $=$ (cpor $o$ mo $($ b $1$ p$/$ laè $t$ r $m^{2}$ a$)$ ies.oeDnnod $+$ nec $\infty$ fo.nCctoiomnms epo $t$ sit $\mapsto$ ive $1$ s$/$ v $ti^{2}$ a eusnt

$n$

$G_{n}(x) = \int_{0}^{+\infty} x^{-nt}t^{n} dt$ converge (absolument) pour tout $x > 1.$

$\square$

**Commentaire du correcteur.** Il ne faut pas oublier de traiter séparément le comportement
en $0$ (ici trivial, l'intégrande y est continue et bornée) et celui en $+\infty$ (où toute la difficulté se
concentre) : un rédacteur pressé qui écrirait directement « l'intégrale converge car l'exponentielle
l'emporte » sans preciser la borne concernée serait pénalisé pour justification incomplète.

**Question 2**

**Stratégie.** Théorème de continuité des intégrales à paramètre, avec domination uniforme sur
$[a,+\infty[$ obtenue en comparant $x^{-nt}$ à $a^{-nt}$.
**Rédaction.** Soit $a > 1$ fixé, et $n \geq 1$ fixé. Posons $\varphi(x,t) = x^{-nt}t^{n}$ sur $[a,+\infty[\times[0,+\infty[$.

—— ppoouurr ttoouutt $tx\geq\geq0a$,, $xt \mapsto\mapsto \varphi\varphi\left(xx,,tt\right)$ eesstt ccoonnttiinnuuee ssuurr $\left[a0,,++\infty\infty\left[$;(composée usuelle);

— domination : pour $x \geq a > 1$ et $t \geq 0$, $lnx \geq lna > 0$ donc $-ntlnx \leq -ntlna$, d'où $x^{-nt} =$
$e^{-ntlnx} \leq e^{-ntlna} = a^{-nt}$. Ainsi

$\vert\varphi(x,t)\vert \leq t^{n}a^{-nt} =: \psi(t),$

et $\psi$ est intégrable sur $[0,+\infty[$ d'après la question 1 (c'est $t \mapsto \varphi_{n}(t)$ évaluée en $x = a$).

Les hypothèses du théorème de continuité des intégrales à paramètre sont réunies : la fonction

$x \mapsto G_{n}(x) = \int_{0}^{+\infty} \varphi(x,t)dt$

est donc
continue sur $[a,+\infty[.$
$\square$

**Commentaire du correcteur.** La domination doit être obtenue par une fonction $\psi$ indépendante de $x$ : c'est le point que beaucoup de candidats bâclent, en écrivant une majoration qui dépend
encore de $x$ (donc inutilisable). Ici l'inégalité $x^{-nt} \leq a^{-nt}$, valable précisément parce que $x \geq a$ (et
$t \geq 0$), est la clé et doit être justifiée en toutes lettres.

**Question 3**

**Stratégie.** Théorème de dérivation sous le signe intégral, avec une domination de la dérivée
partielle analogue à celle de la question 2.
**Rédaction.** Soit $a > 1$ fixé, $n \geq 1$ fixé. La fonction $\varphi$ de la question 2 admet, pour tout $t \geq 0$,
une dérivée partielle par rapport à $x$ sur $]0,+\infty[$ :

$\frac{\partial\varphi}{\partial x}(x,t) = t^{n} \cdot (-nt)x^{-nt-1} = -nt^{n+1}x^{-nt-1}.$

Elle est continue en $x$ pour $t$ fixé et continue en $t$ pour $x$ fixé. Domination sur $[a,+\infty[$ : pour $x \geq a > 1$
et $t \geq 0$, on a $x^{-nt} \leq a^{-nt}$ (question 2) et $1/x \leq 1/a$, donc $x^{-nt-1} = x^{-nt}/x \leq a^{-nt}/a = a^{-nt-1}$,
d'où
$\vert\frac{\partial\varphi}{\partial x}(x,t)\vert \leq nt^{n+1}a^{-nt-1} =: \chi(t),$

et $\chi$ est intégrable sur $[0,+\infty[$ (même argument de croissances comparées qu'à la question 1, avec
$n+1$ à la place de $n$). Les hypothèses du théorème de dérivation sous le signe intégral sont réunies :
$G_{n}$ est donc dérivable (de classe $\mathscr{C}^{1}$) sur $[a,+\infty[$, et

$G_{n}^{\prime}(x) = \int_{0}^{+\infty} \bigl(-nt^{n+1}x^{-nt-1}\bigr)dt = -\frac{n}{x} \int_{0}^{+\infty} t^{n+1}x^{-nt} dt .$

$\square$

**Commentaire du correcteur.** Le programme précise que, dans l'application pratique de ce
théorème, on se limite à vérifier les hypothèses cruciales (régularité en $x$, domination), sans insister
sur la continuité en $t$ : il n'est donc pas fautif d'aller vite sur ce dernier point, mais la domination
de la dérivée partielle, elle, doit être écrite explicitement — c'est elle qui légitime l'interversion
dérivée/intégrale.

**Question 4**

**Stratégie.** On applique le changement de variable indiqué $u = (n+1)t/n$ à l'intégrale définissant
$G_{n+1}(x)$, ce qui fait apparaître une intégrale en $u^{n+1}$ que l'on ramène à $G_{n}(x)$ par une intégration
par parties.
**Rédaction.** Fixons $x > 1$ et $n \geq 1$. Dans $G_{n+1}(x) = \int^{+\infty}_{0} x^{-(n+1)t}t^{n+1} dt$, posons $u = \frac{(n + 1)t}{n}$,

soit $t = \frac{nu}{n + 1}$ et $dt = \frac{n}{n + 1} du$; quand $t : 0 \rightarrow +\infty$, $u : 0 \rightarrow +\infty$. Alors $(n + 1)t = nu$, donc

$x^{-(n+1)t} = x^{-nu}$, et $t^{n+1} = \Bigl(\frac{n}{n + 1}\Bigr)^{n+1}u^{n+1}$. D'où

$G_{n+1}(x) = \bigl(\frac{n}{n + 1}\bigr)^{n+1} \frac{n}{n + 1} \int_{0 +\infty}^{+\infty} u^{n+1}x^{-nu} du = \bigl(\frac{n}{n + 1}\bigr)\int_{0}^{n+2 +\infty} u^{n+1}x^{-nu} du.$

Il reste à faire apparaître $G_{n}(x) = \int_{n}_{0} u^{n}x^{-nu} du$ dans l'intégrale restante, par intégration par
parties : avec $w = u^{n+1}$ ( $dw = (n + 1)u du$) et $dv = x^{-nu} du$ (soit $v = -\frac{x^{-nu}}{nlnx}$),

$\int_{0}^{+\infty} u^{n+1}x^{-nu} du = \Bigl[ - \frac{u^{n+1}x^{-nu}}{nlnx}\Bigr]_{0}^{+\infty} + \frac{n + 1}{nlnx} \int_{0}^{+\infty} u^{n}x^{-nu} du.$

Le crochet est nul aux deux bornes (en $0$ car $u^{n+1} = 0$, en $+\infty$ par croissances comparées, l'exponentielle l'emportant sur le polynôme, comme à la question 1). Donc

$\int_{0}^{+\infty} u^{n+1}x^{-nu} du = \frac{n + 1}{nlnx} G_{n}(x).$

En reportant,

$G_{n+1}(x) = \bigl(\frac{n}{n + 1}\bigr)^{n+2} \cdot \frac{n + 1}{nlnx} G_{n}(x) = \frac{1}{lnx} \cdot \frac{n^{n+2}}{(n + 1)^{n+2}} \cdot \frac{n + 1}{n} G_{n}(x) = \frac{1}{lnx} \bigl(\frac{n}{n + 1}\bigr)^{n+1} G_{n}(x),$

soit
$G_{n+1}(x) = \frac{1}{lnx} \bigl(\frac{n}{n + 1}\bigr)^{n+1} G_{n}(x) .$

$\square$

**Commentaire du correcteur.** Le changement de variable seul, comme le suggère l'énoncé,
ne suffit pas : il transforme $G_{n+1}(x)$ en une intégrale portant sur $u^{n+1}x^{-nu}$, qui n'est pas $G_{n}(x)$
(l'exposant de $u$ est $n + 1$, pas $n$); c'est l'intégration par parties supplémentaire, qui fait baisser cet
exposant de $n+1$ à $n$ en dérivant $u^{n+1}$, qui referme le calcul. Oublier cette seconde étape est l'erreur
la plus probable sur cette question.

**Question 5**

**Stratégie.** Calcul direct de $G_{1}(x)$ par une intégrale de référence (moment d'ordre $1$ d'une exponentielle).

**Rédaction.** $G_{1}(x) = \int_{0}^{+\infty} tx^{-t} dt \int_{0 -ct}^{+\infty}= te^{-tlnx} dt$. Avec $c = lnx > 0$ (car $x > 1$), une

intégration par parties classique $\int_{+\infty}^{+\infty}$ ( $0 te dt$, primitive $-te^{-ct}/c$ puis $\int e^{-ct}/cdt = 1/c^{2}$, crochets
nuls aux deux bornes) donne $\int_{0} te^{-ct}dt = \frac{1}{c^{2}}$. Donc

$G_{1}(x) = \frac{1}{(lnx)^{2}} .$

$\square$

**Commentaire du correcteur.** C'est un calcul de cours (moment d'ordre $1$ de la loi exponentielle, à une renormalisation près) qu'il faut savoir refaire en deux lignes par intégration par
parties, sans invoquer prématurément la formule générale de la question 6 (qui, elle, se démontre
par récurrence à partir de ce cas de base).

**Question 6**

**Stratégie.** Récurrence sur $n$, utilisant le cas de base de la question 5 et la relation de récurrence
de la question 4.
**Rédaction.** Montrons par récurrence sur $n \geq 1$, pour $x > 1$ fixé :

$G_{n}(x) = \frac{n!}{(nlnx)^{n+1}}.$ ( $Q_{n}$)

Initialisation ( $n = 1$) : $\frac{1!}{(1 \cdot lnx)^{2}} = \frac{1}{(lnx)^{2}} = G_{1}(x)$ d'après la question 5. C'est $(Q_{1})$.

Hérédité. Supposons $(Q_{n})$ vraie pour un $n \geq 1$. D'après la question 4,

$G_{n+1}(x) = \frac{1}{lnx} \bigl(\frac{n}{n + 1}\bigr)^{n+1} G_{n}(x) = \frac{1}{lnx} \cdot \frac{n^{n+1}}{(n + 1)^{n+1}} \cdot \frac{n!}{n^{n+1}(lnx)^{n+1}} = \frac{n!}{(n + 1)^{n+1}(lnx)^{n+2}}.$

Or $\frac{(n + 1)!}{\bigl( \bigr)^{n+2}} = \frac{(n + 1) \cdot n!}{(n + 1)^{n+2}(lnx)^{n+2}} = \frac{n!}{(n + 1)^{n+1}(lnx)^{n+2}}$, qui est exactement l'expression
$(n + 1)lnx$
obtenue pour $G_{n+1}(x)$. C'est donc $(Q_{n+1})$. Par récurrence, pour tout $n \geq 1$ et tout $x > 1$,

$G_{n}(x) = \frac{n!}{(nlnx)^{n+1}} .$

$\square$

**Commentaire du correcteur.** La récurrence est courte mais purement calculatoire : l'erreur
la plus fréquente consiste à mal simplifier $\bigl(\frac{n}{n+1}\bigr)^{n+1} \cdot \frac{n!}{n^{n+1}}$ en oubliant que les puissance $s_{n+}n_{1}^{n+1}$

du numérateur et du dénominateur se compensent intégralement, laissant seulement $(n + 1)$ au
dénominateur. Vérifier l'identité obtenue en $(Q_{n+1})$ en revenant à $(n+1)! = (n+1)\cdot n!$, comme fait
ci-dessus, est le moyen le plus sûr d'éviter l'erreur.

**Question 7**

**Stratégie.** On simplifie d'abord le terme général grâce à la forme close de $G_{n}(x)$ (question 6),
qui fait apparaître une série géométrique.
**Rédaction.** Pour $n \geq 1$ et $x > 1$, d'après la question 6,

$n$
$\frac{n G_{n}(x)}{(n - 1)!} = \frac{n^{n}}{(n - 1)!} \cdot \frac{n!}{n^{n+1}(lnx)^{n+1}} = \frac{n^{n} \cdot n}{n^{n+1}} \cdot \frac{1}{(lnx)^{n+1}} = \frac{1}{(lnx)^{n+1}},$

en utilisant $n!/(n - 1)! = n$. La série $\sum_{n\geq1 2 3}\frac{1}{(lnx)^{n+1}}$ est une série géométrique de raison $r = \frac{1}{lnx}$ (les

t $x$ er $>$ m $1$ e,s $l$ v $n$ a $x$ la $>$ nt $0rd^{n+}$ o $n^{1}$ cp $r$ ou $>$ r $0n$, e $\geq$ t l $1$ a, cdoonndcit $r$ io$,$ n $r$ es$,$ t$...$); elle converge si et seulement si $\vert r\vert < 1$. Comme

$r = \frac{1}{lnx} < 1 \Leftarrow\Rightarrow lnx > 1 \Leftarrow\Rightarrow x > e .$

Lorsque $x > e$, la somme d'une série géométrique de raison $r \in ]0,1[$ démarrant au rang $2$ vaut

$S(x) = \sum_{n\geq1}^{n+1}r = \sum_{k\geq2}^{k}r = \frac{r^{2}}{1 - r}.$

Avec $r = 1/lnx$, $r^{2} = 1/(lnx)^{2}$ et $1 - r = (lnx - 1)/lnx$, donc $r^{2}/(1 - r) = \frac{1}{lnx(lnx - 1)}$. Ainsi

$S(x) = \frac{1}{lnx(lnx - 1)} (x > e) .$

$\square$

**Commentaire du correcteur.** La condition nécessaire et suffisante $x > e$ est stricte : en $x = e$
( $lnx = 1$, $r = 1$), le terme général vaut $1$ et ne tend pas vers $0$, la série diverge grossièrement (cas
limite à ne pas oublier de vérifier séparément, un candidat pressé pourrait ne tester que $r < 1$ sans
regarder le cas d'égalité). La simplification du terme général est le point de passage obligé : sans
elle, la série entière apparente en $G_{n}(x)$ (qui dépend aussi de $x$ dans la base) masque le fait qu'il
s'agit en réalité d'une série géométrique simple en $1/lnx$.

**Question 8**

2té)l.es **S** c **t** o **r** p **a** i **t** q **é** u **g** e **ie** $S._{2N}$ Ondceallacuplaer $l$ t $i$ i $me^{N}I^{\rightarrow}$ ( $q^{\infty}$ ue $\Pi$ s $t^{N}$ ioennIr.e7c(oan))n;aiosnsacnotn,cdlauntselnespuritoedupiatr, lc'oexnptionnueitnétidelele $Gd_{n}$ e l(aqusoemstimone

**Rédaction.** Pour $k \geq 2$, $1 + \frac{(-1)^{k}}{k} > 0$ (car $k \geq 2$), donc on peut prendre le logarithme du
produit : $\bigl( \bigr) \bigl( \bigr)$
$ln\prod_{k=2}^{2N} 1 + \frac{(-1)^{k}}{k} = \sum_{k=2}^{2N}ln 1 + \frac{(-1)^{k}}{k} = \sum_{k=2}^{2N}u_{k} = S_{2N} = ln \frac{2N + 1}{2N}$

d'après la question I.7(a). Donc $\prod_{k=2}^{2N}\bigl(1 + \frac{(-1)^{k}}{k}\bigr) = \frac{2N + 1}{2N}$, et

$\Pi_{N} = e \cdot \frac{2N + 1}{2N}.$

Quand $N \rightarrow +\infty$, $\frac{2N + 1}{2N} = 1 + \frac{1}{2N} \rightarrow 1$, donc

$\Pi_{N} N-_{\rightarrow}\rightarrow_{+\infty} e.$

De plus $\Pi_{N} = e \cdot \frac{2N+1}{2N} > e > 1$ pour tout $N \geq 2$ : la suite $(\Pi_{N})$ reste dans le domaine $]1,+\infty[$ de
$G_{n}$, et converge vers $e > 1$. Choisissons $1 < a < e$ : pour $N$ assez grand, $\Pi_{N} \in [a,+\infty[$, et $G_{n}$ y est
continue (question 2). Par caractérisation séquentielle de la continuité,

$N_{\rightarrow}lim_{+\infty}G_{n}(\Pi_{N}) = G_{n}(e) = \frac{n!}{(nlne)^{n+1}} = \frac{n!}{n^{n+1}}$

d'après la question 6 et $lne = 1$. Donc

$N_{\rightarrow}lim_{+\infty}G_{n}(\Pi_{N}) = \frac{n!}{n^{n+1}} .$

$\square$

**Commentaire du correcteur.** Cette question est le point d'orgue de la partie II : elle recycle
explicitement le résultat central de la partie I (la question I.7(a), et implicitement I.7(d) qui garant $\Pi$ issa $\rightarrow$ it q $e$ uàe $G$ la $($ s $\Pi$ érie$) \rightarrow$ con $G$ ver $($ g $e$ e$)$ nb'ieesnt lviecritse $0$ q,uceophaérrceentquaeve $G$ c $\Pi e_{N}$ st $\rightarrow$ con $e$ tin $\cdot$ u $1$ e $=$ en $e$) $e$.—Lec'peastsslaagqeudeestiloanli2mqiutei
$N n N n n$
le garantit, et il faut le rappeler explicitement plutôt que de permuter limite et $G_{n}$ sans justification
(permutation qui, pour une fonction non continue, serait fausse).

$x = e G1(x)$
$6 G_{2}(x)$
$G3(x)$

$)x 4$
$(_{n}$
$G$

$2$

$0$
$1.5 2 2.5 3 3.5 4 4.5$
$x$

**Figure 3** – $G_{n}(x) = n!/(nlnx)^{n+1}$ pour $n = 1,2,3$ : décroissance sur $]1,+\infty[$, la valeur en $x = e$
(question 8) vaut $n!/n^{n+1}$.
## Partie III

**Question 1**

**Stratégie.** Calcul direct des dérivées partielles premières puis secondes, sur chacun des deux
ouverts $\{x > y\}$ et $\{x < y\}$ où $\varphi$ est de classe $\mathscr{C}^{2}$.
**Rédaction.** Sur $\{(x,y) \in \mathbb{R}^{2} : x /= y\}$, réunion des deux ouverts $\{x > y\}$ et $\{x < y\}$, $\varphi(x,y) =$
$x$ d $é^{2}$ r $+$ ivé $ye^{2}$ s$-$ pa $ln$ rt $\vert$ i $x$ ell$-$ es $y$ p $\vert$ reesmtidèreesclsaosnset $\mathscr{C}^{\infty}$ (composée et somme de fonctions usuelles, $\vert x - y\vert > 0$). Les

$\frac{\partial\varphi}{\partial x}(x,y) = 2x - \frac{1}{x - y}, \frac{\partial\varphi}{\partial y}(x,y) = 2y + \frac{1}{x - y}$

(veanlabdléeriqvuanet $xln-\vert xy -$ soi $y$ t $\vert$,pdosointitf loaudnéérgivaéteif)e.stL $e^{\frac{1}{x-y}}$ s dépriavréersapppaortritelàles $x$ seetco$-$ n $d^{\frac{1}{x-y}}$ es sp'eanr draédpupiosretntà: $y$, formule

$\frac{\partial^{2}\varphi}{\partial x^{2}} = 2 + \frac{1}{(x - y)^{2}}, \frac{\partial^{2}\varphi}{\partial y^{2}} = 2 + \frac{1}{(x - y)^{2}}, \frac{\partial^{2}\varphi}{\partial x\partial y} = -\frac{1}{(x - y)^{2}}.$

Donc, pour tout $(x,y)$ avec $x /= y$,

$H_{\varphi}(x,y) = \left(\left(2-+_{\frac{1}{(x - y)^{2}}}^{\frac{1}{(x - y)^{2}}} 2-+_{\frac{1}{(x - y)^{2}}}^{\frac{1}{(x - y)^{2}}}\right)\right) .$

$\square$

**Commentaire du correcteur.** Le théorème de Schwarz (dérivées croisées égales) est implicitement utilisé pour affirmer que la matrice est symétrique : elle l'est ici de façon visible sur le calcul
direct des deux dérivées croisées, qui coïncident. Il faut absolument garder $(x-y)^{2}$ (positif que $x > y$
ou $x < y$) et non $x - y$ dans les termes diagonaux et extra-diagonaux : une confusion de signe ici
fausserait toute l'étude du signe de la hessienne à la question 4.

**Question 2**

**Stratégie.** Un point critique annule les deux dérivées partielles premières; on résout le système
$2 \times 2$ ainsi obtenu.
**Rédaction.** $(x_{0},y_{0})$ (avec $x_{0} /= y_{0}$) est un point critique de $\varphi$ si et seulement si

$2x_{0} - \frac{1}{x_{0} - y_{0}} = 0$ et $2y_{0} + \frac{1}{x_{0} - y_{0}} = 0,$

c'est-à-dire
$2x_{0} = \frac{1}{x_{0} - y_{0}}$ et $2y_{0} = -\frac{1}{x_{0} - y_{0}}.$

En additionnant ces deux égalités, $2x_{0}+2y_{0} = 0$, soit $y_{0} = -x_{0}$. En reportant dans la première égalité,
$x_{0} - y_{0} = x_{0} - (-x_{0}) = 2x_{0}$, donc elle devient $2x_{0} = \frac{1}{2x_{0}}$, soit $x_{0} = \frac{1}{4x_{0}} = \frac{1}{2(2x_{0})} = \frac{1}{2(x_{0} - y_{0})}$.

Réciproquement, si $y_{0} = -x_{0}$ et $x_{0} = \frac{1}{2(x_{0} - y_{0})}$, on remonte immédiatement aux deux équations

de départ. Donc
$(x_{0},y_{0})$ point critique $\Leftarrow\Rightarrow x_{0} = -y_{0} = \frac{1}{2(x_{0} - y_{0})} .$

$\square$

**Commentaire du correcteur.** La démonstration de l'équivalence doit être menée dans les
deux sens (le passage direct par addition des deux équations, puis la réciproque, immédiate ici par
remontée des mêmes calculs) : l'énoncer comme une simple manipulation algébrique à sens unique
serait incomplet pour un « si et seulement si ».

**Question 3**

**Stratégie.** L'équation $x_{0} = 1/(4x_{0})$ obtenue à la question précédente se résout directement.
**Rédaction.** D'après la question 2, un point critique vérifie $y_{0} = -x_{0}$ et $4x_{0}^{2} = 1$ (en multipliant
$x_{0} = 1/(4x_{0})$ par $4x_{0} /= 0$; on a bien $x_{0} /= 0$ car sinon $x_{0} - y_{0} = 0$, exclu du domaine). Donc
$x_{0} = \pm\frac{1}{2}$, et $y_{0} = -x_{0}$. Les deux points critiques possibles sont

$(x_{0},y_{0}) = \bigl(\frac{1}{2},-\frac{1}{2}\bigr)$ ou $(x_{0},y_{0}) = \bigl(-\frac{1}{2}, \frac{1}{2}\bigr).$

Les deux vérifient bien $x_{0} /= y_{0}$. $\square$

**Commentaire du correcteur.** Il faut vérifier $x_{0} /= 0$ avant de diviser par $x_{0}$ (sans quoi l'équation $4x_{0}^{2} = 1$ n'est pas licite); c'est un cas dégénéré trivial mais qui doit être écarté explicitement,
l'énoncé du domaine de $\varphi$ l'exigeant ( $x /= y$, donc en particulier $x_{0} /= 0$ puisque $y_{0} = -x_{0}$ et
$x_{0} = y_{0} = 0$ serait exclu de toute façon).

**Question 4**

**Stratégie.** On évalue la hessienne en chacun des deux points critiques et on applique le critère
de classification par déterminant et trace du programme.
**Rédaction.** Aux deux points critiques de la question 3, $(x_{0} - y_{0})^{2} = 1$ (car $x_{0} - y_{0} = \pm1$ dans
les deux cas). D'après la question 1, la hessienne y vaut

$H_{\varphi}(x_{0},y_{0}) = \bigl(-31 -31\bigr).$

Son déterminant est $detH_{\varphi} = 3\times3-(-1)\times(-1) = 9-1 = 8 > 0$ et sa trace est $trH_{\varphi} = 3+3 = 6 > 0$.
D'après le critère de classification du programme (déterminant et trace de la hessienne), $detH_{\varphi} > 0$
et $trH_{\varphi} > 0$ caractérisent un minimum local strict. Donc $\varphi$ admet, en chacun des deux points
$(x_{0},y_{0}) = (\pm\frac{1}{2},\mp\frac{1}{2})$,

un minimum local (strict).

On calcule au passage la valeur commune, utile à la question suivante :

$\varphi\bigl(\frac{1}{2},-\frac{1}{2}\bigr) = \frac{1}{4} + \frac{1}{4} - ln\vert\frac{1}{2} - \Bigl( - \frac{1}{2}\Bigr)\vert = \frac{1}{2} - ln1 = \frac{1}{2}.$

$\square$

**Commentaire du correcteur.** Le critère du déterminant et de la trace (plutôt que le calcul
direct des deux valeurs propres) est explicitement au programme et suffit ici; il faut cependant
vérifier les deux conditions ( $det > 0$ et $tr > 0$) et pas seulement l'une des deux (un déterminant
positif avec une trace négative donnerait un maximum, pas un minimum). Ce résultat ne fournit
qu'un renseignement local — un voisinage des points critiques où $\varphi \geq 1/2$ — ce qui sera précisément
la limite exploitée à la question 5.

**Question 5**

**Stratégie.** On construit, pour $n \geq 2$, un point $(x_{n},y_{n})$ qui tend vers le point critique $(\frac{1}{2},-\frac{1}{2})$
q $l$ d $n$ ue $($ a $1u$ n $+$ d) $($ a$-n$ v $1\rightarrow$ e$)c^{n}$ u$/\infty$ n $n)$ eedntacdanodsnr $\varphi$ etm $($ l $x$'e $é_{n}$ nc$,$ at $yr_{n}$ dt$)$ ir $x$; $e^{n}$ ocnt$-$ ect $yo^{n}$ mélébvmainueetnetenaxisaruecitt(eemmlaiennmotrian $1$ toi $+$ oran $($ t$-$ idoe $1$ n$)u^{n}$ lo$/$ c) $n$ ap,leoaufidrneoldabetqeufnaeiirsrtelieoancpap4raa(rcmatîèatrjreoerba $u$ o $t^{n}$ rion $=$ né

$n n$
de $u_{n}$, donc l'estimation demandée.
**Rédaction.** Pour $n \geq 2$, posons $a_{n} = \frac{1}{2}\Bigl(1 + \frac{(-1)^{n}}{n}\Bigr)$ (qui est strictement positif, car $1 +$

$(-1)^{n}/n \geq 1-\frac{1}{2} = \frac{1}{2} > 0$ pour $n \geq 2$), et $(x_{n},y_{n}) = (a_{n},-a_{n})$. Alors $x_{n}-y_{n} = 2a_{n} = 1+\frac{(-1)^{n}}{n} > 0$,

donc $(x_{n},y_{n})$ est bien dans le domaine de $\varphi$, et

$\varphi(x_{n},y_{n}) = x_{n}^{2} + y_{n}^{2} - ln(x_{n} - y_{n}) = 2a_{n}^{2} - ln\bigl(1 + \frac{(-1)^{n}}{n}\bigr) = 2a_{n}^{2} - u_{n}.$

Comme $\frac{(-1)^{n}}{n} \rightarrow 0$, on a $a_{n} \rightarrow \frac{1}{2}$ et $-a_{n} \rightarrow -\frac{1}{2}$, donc $(x_{n},y_{n}) \rightarrow \bigl(\frac{1}{2},-\frac{1}{2}\bigr)$ : par définition du

mleivnoimisiunmagleocoaùl $\varphi$ ét $($ a $x$ bl$,$ i $y$ à $)$ la $\geq$ q $\varphi$ ue $\bigl(s_{\frac{1}{2}}$ t$,$ io$-n_{\frac{1}{2}}$ 4 $\bigr)$, $=$ il $\frac{1}{2}$ ex. iPstoeur $Nu_{0}$ n $\geq$ te $2$ l t $n$ e,l que, pour tout $n \geq N_{0}$, $(x_{n},y_{n})$ soit dans
$n n$
$2a_{n}^{2} - u_{n} \geq \frac{1}{2} =\Rightarrow u_{n} \leq 2a_{n}^{2} - \frac{1}{2} = \frac{1}{2}\Bigl(1 + \frac{(-1)^{n}}{n}\Bigr)^{2} - \frac{1}{2} = \frac{(-1)^{n}}{n} + \frac{1}{2n^{2}}.$

Cette dernière quantité est majorée par $\frac{1}{2} + \frac{1}{8} < 1$ pour tout $n \geq 2$. Ainsi

$u_{n} \leq 1$ pour tout $n \geq N_{0},$ (i)

et, pour les $2 \leq n < N_{0}$ (nombre fini de termes), $u_{n}$ est trivialement majoré par un réel $M_{0}$
(maximum d'un nombre fini de réels). Donc $u_{n}$ est majoré par $M := max(1,M_{0})$ pour tout $n \geq 2$.
$\bigl[$ P $\bigr]$ our une minoration de $u_{n},_{\ast}$ on utilise directement la continuité de $ln$ : pour $n \geq 2$, $1 + \frac{(-1)^{n}}{n} \in$

$\frac{1}{2}, \frac{3}{2}$ , intervalle compact de $\mathbb{R}_{+}$ sur lequel $ln$ est continue donc bornée, minorée en particulier par
$ln \frac{1}{2} = -ln2$. Ainsi $u_{n} \geq -ln2$ pour tout $n \geq 2$.

$N \geq$ En $2$,combinant les deux bornes, $\vert u_{n}\vert \leq M^{\prime} := max(M,ln2)$ pour tout $n \geq 2$. Donc, pour tout

$\sum_{n=2}^{N}\vert u_{n}\vert \leq (N - 1)M^{\prime} \leq M^{\prime} N,$

c'est-à-dire $\bigl( \bigr)$
$\sum_{n=2}^{N}\vert ln 1 + \frac{(-1)^{n}}{n} \vert = O(N).$

Insuffisance de cette minoration. Le majorant $O(N)$ obtenu ne provient, in fine, que du caractère borné des termes $u_{n}$ : n'importe quelle suite bornée fournirait la même estimation grossière,
qu'elle définisse une série convergente ou divergente — un $O(N)$ est compatible aussi bien avec des
sommes partielles qui restent bornées (série absolument convergente) qu'avec des sommes partielles
qui croissent comme $N$, ou moins vite. Il ne permet donc, par lui-même, de trancher ni la convergence ni la divergence de $\sum\vert u_{n}\vert$. Or on sait, par la question 6 de la partie I, que $\vert u_{n}\vert n_{\rightarrow}\sim_{\infty} \frac{1}{n}$ :

llcoeegstatseroimtehsmmtimeiqsuapteia,ornbtiieefilnnleesp,l $\sum^{N}$ uob $s^{n}$ t $l^{=}$ ee $n^{2}$ nu $\vert$ t $u$ e $e^{n}$ pq $\vert$ uacrerodliesésv $O$ eenl $($ ot $N$ pep$)$ ne(mrléienanléitatéilriecm)oimtoébmteeenn $l$ u $n$ un $N$ pear(sseléuarlieemvhianarorimraabotlineoinq(pulaeor)ct,aiuelenIe)d,ecer $\varphi$ toi.nssCoan'necsleet

dDéotnocur par le calcul différentiel à deux variables, qui permet de conclure à la divergence de $\sum\vert u_{n}\vert$.

la minoration de $\varphi$ obtenue à la question 4 n'est pas suffisante pour établir la nature de $\sum\vert u_{n}\vert.$

$\square$

**Commentaire du correcteur.** C'est la question la plus délicate du sujet, et son enjeu est
autant méthodologique que calculatoire : la minoration de la question 4 n'est valable que localement
(au voisinage du point critique), ce qui interdit déjà de l'appliquer telle quelle pour tout $n \geq 2$
sans le relais, pour les petits indices, d'un argument direct de continuité sur un compact. Même
complétée ainsi, l'estimation qui en résulte, un $O(N)$, est d'un ordre de grandeur bien supérieur à la
croissance réelle en $lnN$ : elle est vraie mais très loin d'être optimale, exactement comme l'annonce
la conclusion de l'énoncé. Une erreur fréquente serait de croire, à tort, qu'un $O(N)$ obtenu pour la
saoumcumneemdeesntvalaleucorsnvaebrsgoelnucees.prouverait la divergence de $\sum\vert u_{n}\vert$ : ce n'est pas le cas, un $O(N)$ n'exclut

$y$

$y = x$ (exclu)
$\{x < y\}$

minimum local, $\varphi = 1_{2}$

$\bigl( - \frac{1}{2}, \frac{1}{2}\bigr)$

traje $\rightarrow$ cto $\bigl(i_{1}$ re$,-(x_{1}n\bigr),yn)$
$2 2$
$x$

$\bigl(\frac{1}{2},-\frac{1}{2}\bigr)$

minimum local, $\varphi = 1_{2}$

$\{x > y\}$

**Figure 4** – Les deux points critiques de $\varphi$, un dans chaque demi-plan $\{x > y\}$ et $\{x < y\}$ séparés par
la droite exclue $y = x$; courbes de niveau schématiques autour de chaque minimum local (question
4), et trajectoire $(x_{n},y_{n}) = (a_{n},-a_{n}) \rightarrow (\frac{1}{2},-\frac{1}{2})$ utilisée à la question 5.
