# X–ENS 2026 — Informatique C — Filière MPI

Corrigé : Vérification de systèmes concurrents

Corrigé rédigé

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul sujet et du programme officiel
de la filière : c'est une copie IA, pas un corrigé du jury. Les commentaires signalent les pièges
identifiés par le rédacteur et, lorsque c'est indiqué, les attentes récurrentes des rapports des sessions
antérieures de la même épreuve.

Aucun rapport de jury n'ayant été fourni, les commentaires ci-dessous relèvent de la seule mise en
garde du correcteur, et non d'un rapport officiel.

**Fil directeur.** Le sujet développe la vérification de propriétés d'exécutions infinies d'un système
de transitions. La partie I met en place le vocabulaire (invariants, sûreté, régularité, accessibilité)
et ramène la sûreté à un problème d'inaccessibilité. La partie II traite l'ultime invariance par
l'algorithme des parcours imbriqués (nested DFS), dont la correction repose sur une propriété fine
du postordre d'un parcours en profondeur. La partie III rappelle la programmation **pthread** en C
(courses, mutex). La partie IV modélise les programmes concurrents et introduit l'indépendance,
les ensembles persistants et la mise en veille, techniques de réduction de l'explosion combinatoire,
culminant dans la sélection des minima lexicographiques d'exécutions.

**Carte stratégique.** Les parties I et II (hors Q9, Q11) sont les plus rentables et devraient être
traitées en priorité. Les questions **9, 11, 21, 23, 24** sont discriminantes et coûteuses. La partie III
est courte et abordable ; la partie IV réutilise intensément Q17, Q19, Q21, Q23.
## Partie I — Systèmes de transitions

**Question 1**

**Stratégie.** Double implication. $I^{\omega}$ étant l'ensemble des mots infinis à valeurs dans $I$, satisfaire $P$
signifie « toute exécution reste dans $I$ ». On relie cela à la clôture $\delta(s,\alpha) \in I$ ; l'absence d'état
terminal sert à fabriquer une exécution infinie prolongeant un pas donné.
$\alpha0 \alpha1$
iunnfini **R** niev **é**.a **d** rM **a** ia **c** on **t** nt **i**,t **o** r $s$ **n** on**.** s(ap $=$)a $\Rightarrow$ r $\delta($ r( $s$ ébc)$,$ u. $\alpha$ rSr$)$ eon $\in$ itce $II$.quDuneoin $s$ n $c_{i}$ v $\in$ a $tr$ r $aI$ ia $c$.n $e$ Ot $(\pi$ ne$)$ ta $=ss\in(_{0}s=I)$. $\in s$ S $\in$ o $Ii_{\omega}$ t $I$. $=\pi$ S$:P$ i $ss._{i}^{0}=$ A $\in$ i $s$ n $I$ s$-$,i $\rightarrow$ a $s$ lo $\vert=sr^{1}$ s $P-\alpha\rightarrow._{i} \in\cdot\cdot\mathcal{D}\cdot(su_{i}$ n$)$ eeet,xé $I$ cuéttaionnt

$i+1 i i i$
C $\pi$ oàm(pbma)r $\Rightarrow$ eti $T$ (radn)e.'a $s$ Sacuuopcmpuonmseoéntnaçsta $s$ ntet $\vert$ r $=$ pmai $P$ rna $s$ pl,$-\rightarrow o_{\alpha}\mathcal{D}$ ur $s(x_{\prime}$ t$)$ opuu$/=$ tis $\varnothing s$ pr $\in$ poolo $I$ un.rgtSéoeouitatr $x$ b $s$ i;t $\in$ roan $I$ irceeomtne $\alpha$ snttr $\in$ u(iàt $\mathcal{D}$ cd $($ ho $s$ a$)$ nqc;uuepnoéestoaentxséocn $su^{\prime}$ tci $=$ hooni $\delta$ si $($ int $s$ fi$,$ u $\alpha$ nni$)$ ee.

aincvtaiorniandti.sponible). Puisque $s \vert= P$, on a $trace(\pi) \in I^{\omega}$, donc en particulier $s^{\prime} \in I$. Donc $I$ est u $\square$ n

**Commentaire.** Le seul point technique est d'utiliser explicitement l'absence d'état terminal
dans (b) $\Rightarrow$ (a) pour garantir l'existence d'une exécution infinie ; sans cette hypothèse l'implication
tombe.

**Question 2**

**Stratégie.** Appliquer la définition : $P$ est de sûreté ssi tout mot hors de $P$ possède un préfixe «
fatal » (interdisant toute complétion). On teste chaque propriété.
**Rédaction.** On suppose $\vert S\vert \geq 2$.
tdoaunt $P$ s $w^{1}w_{\prime}=$., C $w\hat\{$ o $wwm_{\prime}:$ mcoe $\exists$ n $s$ t $S$ i$,$ een $\vert$ s $w$ tt $\vert$ c $fi^{s}$ hna $=$ iq, uu $0$ e $\}$ népetsratétfi,dxedeosfinûncrei $\vert$ t $ww\hat$ é $\hat$. $wc_{\prime}$ oS $\vert$ noti $\geq$ tien $w1$ tp $\in$ d$/$ oéu $P$ jà $r^{1}$ ut:onucethoa $s$ cqc:uue $w$ r $\hat$ r $w$ éet $n_{\prime}$ ac $\in$ t$/$ ea $P$ dpep.cah **S** raa **û** qî **r** tu **e** ea **t** u **é** é**.** tmato.inAslournsepfoouirs

$s 1$
(l'poons $P$ s $é^{2}$ inbu $=$ lem, $\{$ è $\vert w$ r $S$ e $\vert:$ i $\geq$ nd $\forall2$ é $s$)fi$,$ n: $\vert$ i $w$ m $\vert w\vert e^{s}\vert n_{b}=$ t $=$ t $+$ o $0$ u $\infty$ sdl $\}$ oensnc'éet $w$ satt $\in/$ spaa $P$ s $p_{2}$ pd.aeMrtsiaûeirnsettpéào. $P$ uSro.tiotAuu $b$ tc $\in$ purn $S$ éfip;xréepfir $w$ x $\hat$ eendonen'es $w$ st $w$, flae $=$ tam $a$ lo $a$:t $a$ **p** $w\cdot\hat$ **a** $\cdot$ **s** $(\cdot sd_{1}$ a $s$ **e** $v_{2}$ e **s** c $\cdot$ **û** $\cdot a\cdot$ **r**$)$ **e**$/=$ **t** o **é** ù $b$**.**

$2$
é $w$ ta $\in/$ t $P$ q $P^{3}u_{3}=$ e(lcc $\{$ oh $w$ naqq$:$ uu $\exists$ ee) $s$ é$,$ otna $\vert w$ to $\vert$ i $b^{s}$ nt $<$ fiienn $+$ imt $\infty w$ e $\hat$ n $\}w$ t $n_{\prime}$ s'doeaustnvsepnalets)q.dueePlsoûuurnretatéou.utOrtenpératéafi $S$ t $x^{\omega}b$ e $\backslash/=$ fi $P$ n $a^{3}$ i $=$ n $w\hat$',a $\{$ pe $w$ npa$:$ pr $\forall$ ar $s$ eî$,$ tnaq $\vert w$ nut $\vert e^{s}w$ d $=a^{\prime}$ n $=+$ s $\infty aw\hat^{\omega}\}$ (( $=$ fianv $P$ ie $m^{2}$ c.e $a$ nStou)int:

donc $w\hat w^{\prime} \in P_{3}$. Aucun préfixe fatal : **pas de sûreté.**
Conclusion : **seule** $P_{1}$ **est une propriété de sûreté.** $\square$

**Commentaire.** Piège : l'hypothèse $\vert S\vert \geq 2$ est indispensable ( $P_{2}$ et $P_{3}$ sont triviales si $\vert S\vert = 1$).

**Question 3**

**Stratégie.** Ici $\Sigma = S = \{a,b\}$. Chaque propriété est une invariance sur les préfixes, donc de sûreté.
DOFnAcaqlcuualned $\hat{P_{i}}$ il (rpersétefixbeosrninét.erdits minimaux) via le « déséquilibre » $d = \vert u\vert_{a} - \vert u\vert_{b}$ et on construit un

**Rédaction.**
$b_{n}a$. $PD_{1}=$ on $\{$ c $w\hat{P}: =\forall ub_{\ast}\preceq a$, $w$ **r**$,$ **ég** $\vert u$ **u** $\vert l_{a}$ **ie** $=$ **r**. $0\} = \{b^{\omega}\}$. Un préfixe est interdit ssi il contient un $a$ ; le minimal est

$1$
est b $Po_{2}$ n $=$; $\{$ il $w$ d$:$ ev $\forall$ ie $u$ nt $\preceq$ in $w$ t$,$ er $\vert$ d $\vert u$ it $\vert_{a}$ d$-$ ès $\vert u$ qu $\vert_{b}$ e $\vert \leq\vert d\vert1=\}$. $2$ L,ecedéqsuéiqduoilnibnreeu $d$ nrDesFteAdfiannis. $\{$ **R**$-$ **é** $1$ **g**$,$ **u** $0,$ **li** $1$ **e** $\}$ **r.** tant que le préfixe

Un $P$ p $r_{4}$ é $=$ fix $\{$ e $w$ es$:$ t i $\forall$ n $u$ te $\preceq$ rd $w$ it$,$ d $\vert$ è $u$ s $\vert_{a}$ qu $\leq$ e $\vert eu\vert=_{b}\leq-1\vert u$ o $\vert_{a}$ u $+e =1\}$. $2$ P: obsoornnsé, $e$ **r** $=$ **ég** $\vert$ **u** $u\vert l_{b}$ **ie**$-$ **r**. $\vert u\vert_{a}$ ; la contrainte est $e \in \{0,1\}$.

mdein $wP$ i $m^{3}$ va $=$ élreifi $\{$ st $w$ e a $d:$ tt $\leq$ e $\forall$ in $u0$ t. $\preceq$ laS $w$ pur$,$ pepm $\vert u$ ois $\vert è^{a}$ orne $\leq$ sfo $\hat{P}\vert$ i $u$ s $\vert^{b}$ qr $\}$ uégenu' $d$ elise $=$ tr,p $1$ ad,sec'rleéosgntu-glàiu-èedrueir.redIlecesi p $d$ moom $\leq$ tps $0$ a $w$ ge $a$ esto $p$ ùr.eq $d$ Lu $($ e $w$ is$)$ m; $=$ olte $0z$ pert $=$ éfitox $b$ u $e_{p}$ t $ai_{p}$ n $p_{+}$ t $r_{1}$ eérfidexsiett

$3$
dans $\hat{P}_{3}$ (car $b^{p}a^{p}$ garde $d \leq 0$ et $d = 0$, puis un dernier $a$ fait $d = 1$ pour la première fois). Une
dp **N** ér **o** écfio **n** mxe **r** p **é** so **g** as **u** nits **l** i **i** o **e** lan **r.** d $z$ e $=$ rni $x$ è $y$ re $z^{\prime}$ leatvterce $\vert$ e $x$ s $y$ t $\vert b\leq^{p+}p^{k}$, $a\vert^{p}y$ a $\vert$ v $\geq$ ec $1d$ d $=$ on$-$ ne $ky<=0b:^{k}$ c(e $k$ n $\geq$'es $1$ t) p; laulsorusn $x$ p $yr^{2}$ é $zfi^{\prime}$ x $=$ e $b$ i $n^{p+}$ t $e^{k}$ r $ad^{p}i^{+}t^{1}$ m, idnoinmta $\square$ lle.

$a$
$a$
$-1 b 0 1$

$b$
$b a$

$\pm2$

Fdeig $\hat{P}$ uree1st: $bD_{\ast}$ F $a$ A; creecluoindneai $\hat{P}$ ssanetst $\hat{P}a_{2}$ n:aléotgaute=avdeécsé $e$ q $\in$ uil $\{$ ib $0,$ re $1\}d$.) $\in \{-1,0,1\}$, acceptation dès $\vert d\vert = 2$. (Celui

$1 4$

**Commentaire.** Le piège classique est de croire $P_{3}$ régulière : détecter $\vert u\vert_{a} \leq \vert u\vert_{b}$ sur tous les

préfixes exige un compteur non borné (langage de type Dyck).

**Question 4**

**Stratégie.** Relier $F$ (préfixes interdits) et $\hat{P}$ (interdits minimaux) par des opérations rationnelles :
$F = \hat{P} \cdot \Sigma^{\ast}$ et $\hat{P} = F \backslash F\Sigma^{+}$.

**Rédaction.** On note $F$ l'ensemble des préfixes interdits. $F$ est clos par extension : si $u \in F$
alors pour tout $x$, $ux$ vérifie $(ux)v = u(xv) \in/ P$, donc $ux \in F$ ; ainsi $u\Sigma^{\ast} \subseteq F$.
$F = \hat{P} \Sigma^{\ast}$. Si $u \in F$, son plus court préfixe interdit $p$ existe et est minimal ( $p \in \hat{P}$), avec $u \in p\Sigma^{\ast}$.
Réciproquement $\hat{P} \subseteq F$ et $F$ est clos par extension, donc $\hat{P}\Sigma^{\ast} \subseteq F$.
$\hat{P} = F \backslash F\Sigma^{+}$. Un $u \in F$ est non minimal ssi un préfixe strict de $u$ est interdit, i.e. $u = pv$ avec
$p \in F$, $\vert v\vert \geq 1$, i.e. $u \in F\Sigma^{+}$. D'où $\hat{P} = F \backslash F\Sigma^{+}$.
Les langages réguliers sont clos par concaténation, union et différence. Donc : si $\hat{P}$ est régulier,
$F = \hat{P}\Sigma^{\ast}$ l'est ; si $F$ est régulier, $F\Sigma^{+}$ l'est et $\hat{P} = F \backslash F\Sigma^{+}$ l'est. Les deux régularités sont
équivalentes. $\square$
**Commentaire.** Point clé : $F$ est clos par extension, ce qui donne $F = \hat{P}\Sigma^{\ast}$ ; sans cette remarque
la preuve s'enlise.

**Question 5**

**Stratégie.** Simple parcours en profondeur depuis $s_{0}$ avec un tableau de marquage (taille `t.size`),
en s'arrêtant dès qu'un état accessible vérifie `target`.

**Rédaction.**

`exception Found`
```
let reachable (t:trans_sys) (s0:state) (target:state->bool) : bool =
let visited = Array.make t.size false in
let rec dfs s =
if not visited.(s) then begin
visited.(s) <- true;
if target s then raise Found;
List.iter (fun (_, s') -> dfs s') (t.next s)
end
in
try dfs s0; false with Found -> true
```
Correction. `dfs` n'explore que des états accessibles depuis $s_{0}$ (invariant : tout $s$ passé à `dfs`
est accessible), et tout état accessible finit par être visité (parcours standard). `Found` est levée
exactement quand un état visité — donc accessible, y compris $s_{0}$ lui-même (exécution de longueur
$0$) — vérifie `target`. Le résultat est donc correct.
Terminaison. Chaque état est marqué au plus une fois avant récurrence ; le nombre d'états étant
fini et `visited.(s)` bloquant les revisites, il n'y a pas de boucle infinie.
parcCooumrtplseaxiltiés.te `A` d `r` e `r` t `a` r `y` a`.` n `m` s `a` it `k` i `e` oncso(û `t` t`.` e `n` $O$ `ex` $($ `t` $\vert S$ e $\vert)$ n. $O$ C $($ h $1)$ a)q.ueEnétantoteasnttt $m$ rait $=$ é une $\vert\mathcal{D}$ fo $($ i $s$ s$)\vert$ etl,e pnooumrbcrheatcoutna,l odne
$\sum_{s}$
transitions, le coût est $O(\vert S\vert + m)$, soit $O(\vert S\vert \cdot \vert A\vert)$ au pire. $\square$

**Commentaire.** Deux étourderies fréquentes : oublier le tableau `visited` (non-terminaison en
présence de cycles) et exclure $s_{0}$ de la cible. On n'a utilisé que `Array.make`, `List.iter` et une
exception, tous au programme.

**Question 6**

**Stratégie.** Faire le produit de $T$ avec l'automate $\mathcal{A}$ (déterministe, complet, sur l'alphabet $S$) qui
lit la trace. Détecter un état acceptant de $\mathcal{A}$ revient à trouver un préfixe interdit de la trace.
$(S_{\prime},$ **R** $A$ **é**$,$ **d** $\mathcal{D}a_{\prime},$ **c** $\delta t_{\prime}$ **i**$)$ **o**: **n.** Notons $\mathcal{A} = (Q,S,q_{init},F,\delta_{\mathcal{A}})$, avec $\delta_{\mathcal{A}} : Q \times S \rightarrow Q$ totale. On pose $T_{\mathcal{A}} =$

$S^{\prime} = S \times Q, \mathcal{D}^{\prime}\bigl((s,q)\bigr) = \mathcal{D}(s), \delta^{\prime}\bigl((s,q),\alpha\bigr) = \bigl(\delta(s,\alpha), \delta_{\mathcal{A}}(q,\delta(s,\alpha))\bigr),$

$\iota(s) = \bigl(s, \delta_{\mathcal{A}}(q_{init},s)\bigr), C = S \times F.$

$\alpha0$
Avaiuntsi $\delta l_{\ast}$ a $($ c $q$ om$,$ p $s$ os $s$ an $\cdot$ t $\cdot$ e $\cdot sQ)$ «alpitrè»s l $k$ apsausit.eOdnesséutpaptossveis $P$ ité$/=$ s : $\varnothing$ le(il.oen. g $\epsilon$ d $\in/$'u $\hat{P}$ ne, dexoénccu $q$ tion $\in/s_{0}F-$) $\rightarrow$; $s$ s $i_{1}$ n $\cdot$ o $\cdot$ n $\cdot$,toelulet
$\mathcal{A} init 0 1 k init$
état à partir duquel une exécution infinie existe est trivialement $/\vert= P$.
Équivalence. Rappelons $P = \{w :$ aucun préfixe de $w$ n'est dans $\hat{P}\}$, donc $w \in/ P$ ssi un préfixe
$u$ de $w$ vérifie $u \in \hat{P} = L(\mathcal{A})$.

$($ tr $s$ ac$,($ e $\delta\Rightarrow_{\ast}$ e $()$ s $q$ tSdi a $s,$ n $u/\vert$ s $=))LP\in(\mathcal{A}$, $C$ u$)$,n: ed $C$'eoxùeéstc $\delta u_{\mathcal{A}}^{\ast}$ atc $($ i $q$ c $o_{i}$ e $n_{n}s_{it}$ si$,$ inb $u$ fil$)$ eni $\in$ dee $\pi F$ pu.diseLp $\iota$'u $($ e $s$ ixs$)$ é.c $s$ uatio $t$ n $rac$ c $e$ o $($ r $\pi$ re$)$ sp $\in/$ o $P$ nda; nutne pdraénfisxe $T_{\mathcal{A}}u$ m $=$ è $sn^{0}$ e $\cdot$ d $\cdot\cdot$ e $s^{k}\iota(sd_{0}$ e$)$ laà

$k \mathcal{A} init$
$(\Leftarrow)$ Si $C$ est accessible depuis $\iota(s)$, une exécution finie de $T_{\mathcal{A}}$ mène de $\iota(s)$ à un $(s_{k},q)$ avec
$q \in F$ ; le mot $u = s_{0} \cdot\cdot\cdot s_{k} \in L(\mathcal{A}) = \hat{P}$ est un préfixe interdit. Comme $T$ n'a pas d'état terminal,
on prolonge cette exécution finie en une exécution infinie $\pi$ depuis $s$, dont la trace admet $u$ comme
préfixe interdit, donc $trace(\pi) \in/ P$ : $s /\vert= P$. $\square$

**Commentaire.** Piège : bien faire lire à l'automate l'état d'arrivée de chaque transition (et
l'état initial $s$ dans $\iota$), et poser $C = S \times F$. Le cas dégénéré $P = \varnothing$ mérite une phrase.
## Partie II — Ultime invariance

$\beta$

$s_{1} s_{4}$
$\alpha \alpha \alpha$
$\alpha \alpha$
$s_{0} s_{3} s_{6}$
$\beta$
$\beta \beta \beta$
$s_{2} s_{5}$

$\alpha \alpha$

Figure 2: Lecture retenue du système de la figure 2 (comptage des étiquettes : $7 \alpha$, $5 \beta$).

**Question 7**

**S** su **t** r **ra** u **t** n **ég** cy **ie** c**.** le $s$ n $\vert$' $=$ est $\Phi a^{\omega}$ cc(Qes1si)b $\Leftrightarrow$ le ( $s$ Qe8s)t. dans un invariant $\subseteq \Phi$ ; $s \vert= EA\Phi \Leftrightarrow$ aucun état hors de $\Phi$ situé

**Rédaction.** $\Phi = \{s_{2},s_{4},s_{5},s_{6}\}$ ; hors de $\Phi$ : $s_{0},s_{1},s_{3}$.
$\Phi^{\omega}$. Le p $l_{\beta}$ us grand invariant incl $u_{\omega}$ s dans $\Phi$ est $\{s_{4},s_{5},s_{6}\}$ ( $s_{4} \rightarrow s_{6} \rightarrow s_{4}$, $s_{5} \rightarrow s_{5},s_{6}$) ; $s_{2}$ en est

exclu car $s_{2} -\rightarrow s_{3} \in/ \Phi$. Donc $s \vert= \Phi \Leftarrow\Rightarrow s \in \{s_{4},s_{5},s_{6}\}$.

$\beta$
r $s$ e $\vert$ v $=$ i $E$ e $E$ n $AA$ t $\Phi\Phi$ j.amL $\Leftarrow$ ea $\Rightarrow$ siséstu $s$ art $\in$ sluh $\{$ i $s$ o-mr$,$ sê $s$ dme$,$ e $s\Phi$. $,$ Ds $s$ uo$,$ nr $s$ cun $s\}$.$/\vert$ c $=$ yc $E$ l $A$ e $\Phi$: $s\Leftarrow^{1}$ ( $\Rightarrow$ bou $sc_{1}$ lees $st^{1}$ a$-\rightarrow$ cce $ss^{1}$ si)b;le $s^{0}$ denp'uaispa $s$ s, id.ee.p $s$ ré $\in$ dé $\{$ c $se_{0}$ s$,$ s $se_{1}$ u $\}$ r., A $s^{3}$ inn $\square$ sei

$2 3 4 5 6$
**Commentaire.** Cohérence attendue : $\{s_{4},s_{5},s_{6}\} \subseteq \{s_{2},...,s_{6}\}$ ( $\Phi^{\omega} \Rightarrow EA\Phi$). Le graphe ayant
été reconstitué à partir du dessin, on l'a explicité.

**Question 8**

**Stratégie.** Double sens. Le sens direct fabrique une exécution qui boucle sur un mauvais état ; le
sens réciproque utilise la finitude de $S$ (pigeonhole) pour extraire un cycle.
**Rédaction.** $(\Leftarrow)$ Soit $s^{\prime}$ accessible depuis $s$, $s^{\prime} \in/ \Phi$, avec une exécution non nulle de $s^{\prime}$ à $s^{\prime}$.
On construit l'exécution infinie : aller de $s$ à $s^{\prime}$, puis répéter le cycle. La trace visite $s^{\prime} \in/ \Phi$ à une
infinité de positions, donc ne vérifie pas $\exists i\forall j \geq i, w_{j} \in \Phi$ : elle n'est pas dans $EA\Phi$. D'où $s /\vert= EA\Phi$.
dl'eexpé $(\Rightarrow$ cousi$)$ ttiioSonins $s$ qu $p/\vert=$ itt $<E$ e $A\Phi p\Phi$,in $<$ ufinn $\cdot$ ei $\cdot$ m $\cdot$ exe;néctilusteoisuotnveaincntcfi.ens $S$ sieibé $\pi$ lteadndeteppfiuuniisis, $ss$ u,nae $t$ mt $ra$ êlem $ce$ se $($ e $\pi$ gé$)$ mta $\in/$ etn $Est^{\prime}A$ d $\in/\Phi$ e, $\Phi\pi$ i.aee.pnpt $\forall$ rae $i$ r $\exists$ a $pj$ ît $\geq$ àetu $ip,$ ne $s^{j}$ eins $\in$ t$/$ finu $\Phi$ intée:

$1 2 1 2$
exécution non nulle de $s^{\prime}$ à $s^{\prime}$. $\square$

**Commentaire.** Il faut invoquer explicitement la finitude de $S$ pour le tiroir des états.

**Question 9**

**Stratégie.** L'énumération postfixe respectant l'ordre des fils coïncide avec l'ordre croissant des
dates de fin $f(\cdot)$ d'un parcours en profondeur. On utilise deux propriétés du parcours en profondeur.
Le programme MPI (§4.5) ne mentionne ni les dates de découverte et de fin, ni les théorèmes qui
les gouvernent : conformément à ce qu'exige le jury (« tout résultat hors programme ne peut être
utilisé sans démonstration préalable »), on les démontre ici avant de s'en servir.

Notons $d(x)$ et $f(x)$ les dates d'entrée et de sortie de l'appel récursif sur $x$, de sorte que
l'intervalle $J_{x} = [d(x),f(x)]$ est exactement la durée de vie de cet appel sur la pile.
(P1) Théorème des parenthèses : pour $x /= y$, $J_{x}$ et $J_{y}$ sont disjoints ou emboîtés, et
$J_{y} \subset J_{x}$ équivaut à « $y$ est un descendant de $x$ dans l'arbre du parcours ». Les appels
récursifs sont gérés par une pile : deux appels sont soit imbriqués, soit successifs, jamais
entrelacés — c'est la définition même d'une pile d'exécution. D'où la dichotomie. Si
$J_{y} \subset J_{x}$, l'appel sur $y$ est déclenché pendant celui sur $x$, donc par une chaîne d'appels
récursifs partant de $x$ : $y$ est un descendant de $x$. Réciproquement, si $y$ est un descendant
de $x$, l'appel sur $y$ a lieu à l'intérieur de celui sur $x$.
(P2) Théorème du chemin blanc : si $y$ est atteignable depuis $x$ par un chemin dont tous
les sommets (hors $x$) sont non découverts à l'instant $d(x)$, alors $y$ est un descendant de
$x$ d $z$ e.sRceéencsdutarurnentndcdeeeslsucueir-nmldaêalmnotne.gduPeeou $x$ ur,r $\ell$ d $\ell$ od $\geq$ nucc $1$ h $J$:empainr $\subset$ h $x$ y $J=$ po $z$ t $p^{0}$ haè $\rightarrow$ rse( $\cdot$ Pd $\cdot$ e1 $\cdot$) $\rightarrow$ r.écL $zu^{\ell}$'rar $=$ recn $y$ c $z$.ePaopup $\rightarrow$ rliq $\ell z$ u $=$ éee $0$ sa,tu $y$ ep $=$ xraém $x$ fiixenseét,

$\ell-1 z_{\ell-1} x \ell-1 \ell$
pendant l'appel sur $z_{\ell-1}$. Or $z_{\ell}$ n'est pas découvert à l'instant $d(x) \leq d(z_{\ell-1})$ ; il l'est
donc soit pendant $J_{z_{\ell-1}}$ — et il en est alors un descendant, donc un descendant de $x$ —
soit à l'examen de cet arc même, qui le rend fils de $z_{\ell-1}$. Dans les deux cas $z_{\ell}$ est un
descendant de $x$.

**Rédaction.** Le parcours produit un arbre couvrant les états accessibles ; notons $d,f$ les dates
de découverte et de fin. L'énumération postfixe avec la condition (b) énumère les états dans l'ordre
c $y$ ro $=$ iss $s$ antdadness $Tf$.: « $s_{1}$ avant $s_{2}$ » $\Leftarrow\Rightarrow f(s_{1}) < f(s_{2})$. Soit une exécution $s_{1} = y_{0} \rightarrow y_{1} \rightarrow \cdot\cdot\cdot \rightarrow$
$k 2$

Comme $f(s_{2}) > f(s_{1})$, $s_{2}$ n'est pas un descendant de $s_{1}$ (un descendant finit avant son ancêtre).
Par le théorème des parenthèses, deux cas.
cyclCeapsar(i) $s$ :. $s_{1}$ descendant de $s_{2}$. Il existe un chemin d'arbre $s_{2} \rightsquigarrow s_{1}$ ; avec $s_{1} \rightsquigarrow s_{2}$, on obtient un

$1$
Cas (ii) : intervalles disjoints. Alors $f(s_{1}) < d(s_{2})$, donc $s_{2}$ est blanc à l'instant $d(s_{1})$. Si tous
les $y_{1},...,y_{k}$ étaient blancs en $d(s_{1})$, le théorème du chemin blanc ferait de $s_{2}$ un descendant de
$sP^{1}$ r,endo'onùs $jf($ m $s^{2}$ a$)$ xi $<$ ma $f$ l $(sa^{1}$ v$)$ ec: caebttseurpdreo.prDiéotnéc; uconm $ym^{j}$ e( $js_{2}\geq$ es $1$ t)belsatndcéejnà $d$ d $($ é $sc_{1}$ o$)$ u,voenrtae $j$ n $<d(kse^{1}$ t$) d$: $(dy_{j}(_{+}y_{1}^{j}\right) <> dd\left(ss_{1}^{1}\right)$..

$y$ Coesntsibdléarnocnsenl'a $\tau$ r,c i $yl_{j}$ d $\rightarrow$ evie $yn_{j+}t_{1}$ d,eesxceanmdiannétpdeend $y$ anettl' $d$ ex $y$ plor$)$ at $<$ ion $f($ d $y$ e $)y_{j}$;,sàinuonn i $d$ n $($ s $y$ tant$) \tau<\leq\tau f\leq(yf_{j})($. $y$ S$)$ i.
Dp $d^{j}$ a **e** $a^{+}$ r **s** $n^{1}$ **c** sl **e** e **n** let **d** sh **a** édo **n** er **t** uèmx **de** ecad $y$ se.s $f$ I $($ pl $ya^{j}$ er$)$ xein $>$ stthe $d$ èa $($ sl $y$ eo $s^{j}r^{+}$, $s^{1}$ l'u$)$ inn $>$ tcehr $d$ ve $($ am $sl^{1}$ lie$)$ n.ddeA$'^{j}$ av $s$ re $b_{1}$ cree $d$ s $\left($ t $yy^{j}e^{+ j}\rightsquigarrow$ m$)^{1}$ b $<s$ oî,t $d$ é $($ e $s$ t $d^{1}$ la$)e^{j}$,npsorncéefialxuei $d(s$ d $ye^{j})=y_{j}<^{j}y,^{+1}$ d $d\rightarrow$ o $($ n $s^{1}$ c $\cdot)\cdot s\cdot<_{1}\rightarrow$ **e** $f$ **s** $y($ **t** $y^{j}$ ( **u**$)^{j}$ d **n** e:

$j j 1 1 0 j$
longueur $j \geq 1$) est un chemin $s_{1} \rightsquigarrow y_{j}$. Composés, ils donnent un cycle non nul par $s_{1}$.
Dans tous les cas, $s_{1}$ fait un cycle sur lui-même. $\square$

**Commentaire.** C'est la question la plus dure de la partie. Erreur à éviter : croire que «
$f$ ra $($ c $si^{1}$ n$)$ e $<$ du $f($ p $sa^{2}$ r$)$ coeutrcshiemmpionrt $se^{1}$) $\rightsquigarrow$; se $su^{2}$ l»«f $so_{1}$ rcseur«u $sn^{2}$ cayncclêetr»eedste v $sr^{1}$ a»i, e—t cc''eessttcfeauqxu'eilnfaguétnévriasler(.le sommet

**Question 10**

**Stratégie.** DFS avec marquage ; appeler `f` après avoir récursivement traité les fils (postordre), les
fils étant traités dans l'ordre de la liste `t.next` (ordre de découverte, condition (b)).

**Rédaction.**
```
let outer_iter (t:trans_sys) (s0:state) (f:state->unit) : unit =
let visited = Array.make t.size false in
let rec visit s =
if not visited.(s) then begin
visited.(s) <- true;
List.iter (fun (_, s') -> visit s') (t.next s);
f s (* postordre : après les descendants *)
end
in
visit s0
```
`f` est appelée une fois par état accessible ; l'appel se fait après le retour des appels récursifs sur les
successeurs, donc en ordre postfixe (a), et la boucle `List.iter` traite les fils dans l'ordre de la liste
d'adjacence, i.e. l'ordre de découverte du parcours (b). $\square$

**Commentaire.** L'unique subtilité est la place de `f s` (après `List.iter`).

**Question 11**

**Stratégie.** Spécifier `cycle_check` relativement au tableau partagé `marked` (clôture par accessibilité,
caractérisation de `Found`), puis conclure sur `verify` via Q8 et Q9.
**Rédaction.** Notons $M$ l'ensemble des états marqués. On maintient l'invariant :

$(\mathcal{C}) M$ est clos par accessibilité : $z \in M$ et $z \rightarrow z^{\prime} \Rightarrow z^{\prime} \in M.$

Spécification de `cycle_check start`.

• **Précondition :** $(\mathcal{C})$.

• **Effet :** `inner_visit` marque `start` puis, récursivement, tout état accessible depuis `start` par
des états non marqués ; il lève `Found` exactement lorsqu'un état atteint possède un arc vers `start`.

• **Postcondition (sans** `Found`**) :** $M$ devient $M \cup \{$ états accessibles depuis $start\}$, toujours clos
$(\mathcal{C})$.

• **Levée de** `Found` **:** `Found` est levée pendant l'appel si et seulement si (i) `start` n'était pas
marqué au début de l'appel, et (ii) il existe un chemin de longueur $\geq 1$ de `start` vers `start`
dont tous les états intermédiaires étaient non marqués au début de l'appel. La condition (i) est
indispensable : le tableau `marked` étant partagé entre tous les parcours (l'énoncé précise qu'« un
état ne sera traité par `inner_visit` qu'au plus une fois lors de tous les appels à `cycle_check` »),
si `marked.(start)` vaut déjà `true` le corps de `inner_visit` est entièrement sauté et l'appel est
utdrnaivnnisaoll-aeompper—neutvyseactdoisemfacpiotrreirs.eclEotrniosqnpuaderet `s` ic `vt` u `ea` l `rr` ie `it` r `f`,p `yF` o, `o` rqt `u` ue `n` i `d` un $\Rightarrow$ n'ees `s` bt `t` od `a` uo `r` cn `t` lece `s` ps `t` at `a` ss `r` ua `t` rff $\rightarrow$ eucnt `s` éce `t` y. `a` c `r` le `t`,;cca'sesotùle(isi)euelstsevnidseutdiolinséc

Correction de `cycle_check`. `inner_visit` n'atteint que des états accessibles depuis `start` ; grâce
à $(\mathcal{C})$, s'arrêter sur un état déjà marqué ne fait rien perdre (tout son accessible est déjà marqué).
L'arc testé « `s'=start` » détecte précisément le retour vers `start`. Sans `Found`, tout accessible
depuis `start` finit marqué, d'où $(\mathcal{C})$ préservée.
`phi` C $s$ o $=$ rre `t` c `r` t `u` io `e` n $\}$.de `verify`. On montre : `verify t phi s0` $=$ `true` $\Leftarrow\Rightarrow s_{0} \vert= EA\varphi$, où $\varphi = \{s :$

aétcacte $($ ss $\Leftarrow$)s.ibPil.eaer.dle `F` ap `o` us `u` pi `n` sé `d` c $s\Rightarrow i_{0}$ ficea $s$ t $t^{0}$ io $\neg/\vert=$ n `p`, `h` $E$ `si` $A$ `t` $(s$ `a` $\varphi t$ `r` $a)$ `t` $r$: $\in/t)$ `F` $\varphi$ ( `o` c `u` eas `n` rt `d` a `c` ec `y` sc `c` te `l` sl `e` sei `_` vb `c` él `h` ee `e` ep `c` te `k` nsudnra'enustnt uacnypcp `c` lee `y` l,é `c` de `l` o `e` pn `_` ac `c` r `h` p `eo` a `cu` r `kt` Q `esr` 8 `t_`, `ai` $s$ `rtte`$/\vert=$ `r` où $E$ qu $A$ `s` e $\varphi$ `ta`.s `r` u `t` r ceesst

$0$
aacpcpe $($ es $\Rightarrow$ lsliebil `c`.ee `y`,. `c` s `l` ua `e` rb `_` s `c` ue `h` nn `e` c `c` cey `k` dc $($ l $s$ e $e_{\star}$,$)$ `F`.e `o` x `u` Mi `n` s `d` toe $\Rightarrow$ n.trP $so^{0}$ nars $\vert=$ mqiu $E$'c $A$ aeus $\varphi$ c$)$ éutn:atéssut,apstpooditsuo $s$ n $c^{\star}$ sylce $sl^{0}$ ep$/\vert$ dr $=$ eem $Esi_{\star}A$ er $\varphi$ n.d'easPntasmrl'aQorrq8d,uréeunàpoécstetatfitxinhes.otras `v` n `e` dt `r` e `i`: `f` $\varphi$ s `y` i,

$z$ (sur le cycle) était marqué, il l'aurait été pendant un `cycle_check` $(start^{\prime})$ antérieur (donc $start^{\prime}$
ePétnaurémn **Q** uém **9** réé(ar(év $s$ a $t$ a $a$ nv $r$ ta $tsn^{\star \prime}$ ta)v, $sa_{\star}$ dn':toù $sc^{\star}$ eu)lanectcohcnehtmermeindiin $s$ t) $t$,l $a$ a $rsttm^{\prime}a\rightsquigarrow r$ in $t^{\prime}$ im $z$ esa;tlcitsoéumrdmuene $s_{\star}z$ c.y $\rightsquigarrow$ cDleo $sn^{\star}$; co(lrlee $s$ l $t$ co $a$ yn $r$ cg $t$ l $e^{\prime}$ deudsetcy $s$ a $c_{\star}$ clceee)ss,tsoiebnnletaièe $s$ rt $t$ e $a$ hm $r$ o $t$ e $r^{\prime}$ ns $\rightsquigarrow$ tdne $so^{\star}\varphi$ n.

marqué, `inner_visit` le parcourt et trouve l'arc de retour : `Found` est levée, contradiction. Donc
$s_{0} \vert= EA\varphi$. $\square$

**Commentaire.** Difficile : la clé est l'invariant de clôture $(\mathcal{C})$ (qui justifie le partage de `marked`)
et l'emploi de Q9 pour garantir qu'un cycle « mauvais » n'est jamais masqué par un marquage
antérieur.

**Question 12**

**Stratégie.** La correction repose sur Q9, propre au postordre. En préfixe elle tombe : un contreexemple à 3 états suffit.
**Rédaction. Non**, `verify` n'est plus correcte en ordre préfixe. Prenons $S = \{0,1,2\}$, transitions
$0 \rightarrow 1$, $1 \rightarrow 2$, $2 \rightarrow 1$, $\varphi = \varnothing$ (donc $\neg$ `phi` partout), $s_{0} = 0$.

$0 1 2$

Figure 3: Contre-exemple à l'ordre préfixe. Réponse correcte : `false` ( $1$ est sur un cycle).

E $0,$ n $1,$ Lp $2$'rééstfiaaxntes, $1$ ja `o` (hm `u` o `t` ar `e` is `r` s `_` dt `i` er `t` o $\varphi$ `e` u `r`,vearacpcdep'saesrlilcbelvede)'raesbst $0$ ors(ducra `c` rl `y` e $0$ `c` c `l` ny `e`'c `_` el `c` set `h` $1$ `e` s `c` u $\rightarrow$ `k` r $($ a $02$ u$)\rightarrow$ c:un $1$ le,cdypocalnercc),oluadrorsnépcinoatneusrcenuecnoedrer `F` ep `o` cu `u` tie `n` s `d` e $0$.stEm `f` na `a` sr `l` uq `s` iut `e` ee.

`cycle_check` $(1)$ et `cycle_check` $(2)$ ne font rien ( $1,2$ déjà marqués). `verify` renvoie `true` : incorrect.
eds'utnElenvcyépeco,lesr,téfipaxlooenr,ssle'é $s$ `f` n $ta$ `a` u $r$ `l` m $ts_{\prime}$ é `e` rsaoctoiitrornleuceit-smet.ê $2$ Lm$,1$'ea$,$ r $0$ sguu:rm `c` u `y` en `c` n `l` tc `e` dy `_` ec `c` le `h` Q `e` 9; `ck` ce' $($ xe $2$ isg$)$ teavtqrtuaeeiinestni $1s$ p $t$ po $a$ us $r$ it $t$ s $o^{\prime}$ lr('datrrreac,i $1$ tféa $\rightarrow$ utôx $2$ t)e $=$ nat $s$ pt $t$ er $a$ ién $r$ fi $t$ tx:uen `F` ( `o` iéc `u` ti `n` a `d` $0$ t

atteint le cycle sans être dessus). $\square$

**Commentaire.** Le contre-exemple minimal doit faire marquer prématurément le cycle par un
état qui n'est pas dessus.
## Partie III — Programmation multi-threads en C

**Question 13**

**Stratégie.** Identifier la course : l'opération « lire `m`, calculer le max, réécrire `m` » (lignes 6–7) n'est
pas atomique. Énumérer les entrelacements.
**Rédaction.** a. Chaque thread calcule un max local déterministe : $20$ (thread 1, sur $\{10,20\}$)
et $40$ (thread 2, sur $\{30,40\}$). Puis il exécute `m3=max(m2,m)` (lecture de `m`) puis `m=m3` (écriture).
Thread 2 écrit toujours $max(40,$ `m`$) = 40$ (car `m` $\leq 40$). Thread 1 écrit $max(20,$ `m`$) \in \{20,40\}$. La
valeur finale est la dernière écriture.

• Si thread 1 lit `m` $= -1$ (avant l'écriture de thread 2) puis écrit $20$ en dernier : `m == 20`.

• Dans tous les autres cas : `m == 40`.

Affichages possibles : `m == 40` ou `m == 20` . Le résultat $20$ provient de l'entrelacement : les deux
threads lisent `m` $= -1$, thread 2 écrit $40$, puis thread 1 écrase avec $20$.

b. Correction canonique : rendre atomique la section critique lignes 6–7 par exclusion mutuelle.
On déclare globalement un `pthread_mutex_t mutex` (initialisé), et dans `max2` :
```
/* ... m1, m2 comme avant ... */
pthread_mutex_lock(&mutex); /* verrou avant lecture de m */
int m3 = max(m2, m);
m = m3;
pthread_mutex_unlock(&mutex); /* déverrou après écriture de m */
```
Ainsi « lire–comparer–écrire `m` » ne peut plus être entrelacé, et le résultat vaut toujours le max
global. $\square$

**Commentaire.** Bien voir que thread 2 écrit toujours $40$ : seul $20$ (résultat erroné) et $40$ sont
possibles ; ne pas inventer d'autres valeurs.

**Question 14**

**Stratégie.** Allouer `array` et le tableau de descripteurs sur le tas (leurs tailles ne sont pas des
constantes littérales), lancer/joindre les threads, libérer.

**Rédaction.**

`int main(void) {`
```
int total = nb_threads * items_per_thread;
```

```
int* array = malloc(total * sizeof(int));
assert(array != NULL);
for (int i = 0; i < total; i++)
array[i] = rand() % max_item;
```
`pthread_attr_t attr;`
`pthread_attr_init(&attr);`
```
pthread_t* threads = malloc(nb_threads * sizeof(pthread_t));
assert(threads != NULL);
for (int k = 0; k < nb_threads; k++)
pthread_create(&threads[k], &attr, local_max,
&(array[k * items_per_thread]));
```
```
for (int k = 0; k < nb_threads; k++)
pthread_join(threads[k], NULL);
```
`printf("m == %d` $\$ `n", m);`

`free(threads);`
`free(array);`
`return 0;`
`}`

Chaque thread $k$ reçoit l'adresse du sous-tableau commençant à l'indice $k \cdot$ `items_per_thread` ; ces
sous-tableaux partitionnent `array`, donc chaque valeur est traitée par exactement un thread. Les
`pthread_join` garantissent que `m` est affichée après terminaison de tous les threads. Aucune fuite :
`array` et `threads` sont libérés. $\square$

**Commentaire.** `nb_threads` n'étant pas une constante littérale, le tableau de `pthread_t` doit
être alloué dynamiquement (et libéré). On n'a pas à corriger la course (consigne).
## Partie IV — Systèmes de transitions concurrents

**Question 15**

**Stratégie.** Une exécution de longueur $8$ exécute les $4$ instructions de chaque thread, dans l'ordre
propre à chaque thread : c'est un entrelacement de deux suites de longueur $4$. Aucune instruction
ne bloque, donc tout entrelacement est valide.
**Rédaction.** Une exécution de longueur $8$ correspond au choix des $4$ positions occupées par les
instructions du thread $j1$ parmi $8$ (les autres étant celles du thread $2$), soit $\bigl(_{4}^{8}\bigr) = 70$ exécutions
distinctes (les actions $t_{i}$ étant deux à deux distinctes, deux entrelacements différents donnent des
mots d'actions différents). $\square$

**Commentaire.** Justifier que tout entrelacement est réalisable (pas de blocage).

**Question 16**

**Stratégie.** Appliquer la définition d'indépendance aux paires d'actions disponibles. Le critère décisif
est la commutation ; deux lectures d'une même variable commutent, une lecture et une écriture non.
**Rédaction.** Les instructions sont : $j=1$ ( `m1=pair[0]`, local), $j=2$ ( `m2=max(m1,pair[1])`, local),
$j=3$ ( `m3=max(m2,m)`, lit `m`), $j=4$ ( `m=m3`, écrit `m`).

• En $s_{0}$ : actions $t_{1}^{1},t_{2}^{1}$, purement locales (variables distinctes, ne touchent pas `m`) : elles commutent
et ne modifient pas leur disponibilité mutuelle. **Indépendantes.**
• En $s^{\prime}$ : actions $t_{1}^{1}$ (local) et $t_{2}^{2}$ (local) : **indépendantes**.

• En $s_{1}$ : actions $t_{1}^{3},t_{2}^{3}$, toutes deux lectures de `m` (chacune n'écrit que sa propre variable locale `m3`)
: l'ordre est indifférent, `m` inchangée. **Indépendantes.**
• En $s^{\prime\prime}$ : actions $t_{1}^{4}$ (écrit `m`) et $t_{2}^{3}$ (lit `m`). Ce sont une écriture et une lecture de `m` : elles **ne sont**
**pas indépendantes**. En effet, prenons un état où `m3` de thread 1 vaut $c$, `m2` de thread 2 vaut $b$
et `m` $= v$. Exécuter $t_{1}^{4}$ puis $t_{2}^{3}$ donne `m` $3_{2} = max(b,c)$ ; dans l'ordre inverse `m` $3_{2} = max(b,v)$. Pour
$c /= v$ (avec $max(b,c) /= max(b,v)$) les états d'arrivée diffèrent : la condition de commutation
échoue.

$\square$

**Commentaire.** Le contraste $s_{1}$ (lecture/ lecture, indépendantes) vs $s^{\prime\prime}$ (écriture/lecture,
dépendantes) est l'objectif ; on donne un état témoin de non-commutation.

**Question 17**

**Stratégie.** Récurrence sur $i$, en utilisant (A2) (les $\alpha_{i}$ sont indépendantes de $X$, donc de $\alpha$) et la
conservation de disponibilité par une action indépendante.
$\alpha0 \alpha n$
$\alpha \leftrightarrow$ **Ré** $X$ **da** p **c** o **t** u **i** r **on** to**.** utL $i$'e $\leq$ xé $n$ cu;ticoonm $sm_{0}$ e$-\alpha\rightarrow\in\cdot X\cdot\cdot$,$-$ o$-\rightarrow$ n a $s_{n}\alpha_{+1}\leftrightarrow$ a $\alpha$ to(uette $\alpha$ s s$/=$ es $\alpha$ a)c.tions hors de $X$, donc par (A2)
$i i i$
c $\alpha$ la $\in$ uRs $\mathcal{D}$ eé $($ cd $\delta$ u $($'ri $s$ nred$,$ n $\alpha$ écpe$)$ e$)$ n: $=$ d $\alpha$ a $\mathcal{D}$ n $\in$ c $($ e $sX$ « $\subseteq$ e$)$ x, $\mathcal{D}$ édc $($'u $s$ o $t^{0}$ ùe$)$ r. $\alpha\alpha$ S $\in u_{i}$ p $\mathcal{D}$ npe $($ o $s$ cshona$)$ ns.g $\alpha$ eD $\in$ opna $\mathcal{D}$ cs $(\alpha$ l $sa^{i}\in)$ di( $\mathcal{D}$ s $i$ p $(\leq$ o $s$ n$)n$ ibp)i.oliutCérotdmoeum $\alpha$ te $i$ » $\alpha\leq^{i}$ d $\in n$ on $+\mathcal{D}$ ne $(1s$. $\alpha^{i}) \in$ et $\mathcal{D}\alpha(^{i}s\leftrightarrow_{i}) \alpha\Leftarrow$, $\Rightarrow\square$ la

$i i i+1 i+1 i$
non **C** ce **o** l **m** le **m** de **en** co **t** m **ai** m **re** u**.** taBtiieonn)u.tiliser la symétrie de $\leftrightarrow$ et la clause de conservation de disponibilité (et

**Question 18**

**Stratégie.** Tester si un singleton est persistant ; sinon $\mathcal{D}(s)$ tout entier est minimal (car il n'y a
pas d'exécution évitant toutes ses actions).
**Rédaction.** En $s_{0}$ : $\mathcal{D}(s_{0}) = \{t_{1}^{1},t_{2}^{1}\}$. L'action $t_{1}^{1}$ est purement locale au thread 1, donc
indépendante de toutes les actions du thread 2 ( $t_{2}^{1},t_{2}^{2},t_{2}^{3},t_{2}^{4}$). Une exécution depuis $s_{0}$ évitant $t_{1}^{1}$
n **p**' **e** e **r** m **s** p **is** l **t** o **a** ie **nt** qu **m** e **i** d **n** e **i** s **m** a **a** c **l** ti(osninsgdluetothnr)e.aPda2r,styomuétetrsie $\leftrightarrow\{tt_{1 1}^{1}\}$:l'(eAst2)auesssti.satisfaite, (A1) aussi. Donc $\{t_{1}^{1}\}$ est

$2$
$3 3 3 t^{3 2} t^{4 2} 3 4$
p(éecrrsEiitsnutar $s$ e $n^{1}$ td.:eE $\mathcal{D}$ `m` n) $(s$ n $r^{1}$ e'$)$ evsa $=$ tncp $\{$ h $ta^{1}$ es$,\mathcal{D}t$ i $n^{2}(\}$ d $s$.ép$)\{$ e $t=n^{1}\}$ d $\{$ an $t$ n$'_{3}$ te$,$ es $tt_{3}$ d $\}$ peaes $ts_{1}^{3}$ tp(pelreescritssuitsratenatndte: :l `m`'e)t,xoéuvctiuoeltaaioncnttio( $s$ A $n^{1}$ 2$-$ d $\rightarrow$)i.sp $\cdot$ Do$-$ en $\rightarrow$ imb $\cdot$ lêe $\cdot$ m $\cdot$ eenév $\{s$ i $tt_{2}^{3}$ e $\}$ é $tt^{1}$ na'nmetsatdisapna $t^{2}$ ss

$1 1 2 1$
$\mathcal{D}(s_{1})$, il n'existe aucune exécution non vide depuis $s_{1}$ n'employant que des actions hors de $\mathcal{D}(s_{1})$
; (A2) est vide. Aucun sous-ensemble propre non vide n'étant persistant, $\{t_{1}^{3},t_{2}^{3}\}$ est **persistant**
**minimal**. $\square$

**Commentaire.** La vacuité de (A2) en $s_{1}$ est l'argument clé.

**Question 19**

**Stratégie.** Argument d'échange : partant d'une exécution quelconque de $s_{0}$ à $s_{t}$, on fait « remonter
» en tête une action de $X(s_{0})$ ; l'impossibilité du cas contraire vient de Q17 (sinon une action de
$X(s_{0})$ serait disponible en $s_{t}$ terminal). Puis récurrence.

**Rédaction.** Récurrence sur la longueur $m$ d'une exécution de $s_{0}$ à $s_{t}$.
$m = 0$ : $s_{0} = s_{t}$, exécution vide, $\alpha_{i} \in X(s_{i})$ vide vraie.
$\beta_{0} \beta m-1$
$\mathcal{D}$ qu $($ e $sm_{0}s) \geq/=$ est $1\varnothing$ t,:er(smAoi1itn)a $\rho$ dl.o$:$ nD $sn^{0}$ oen$-$ c $\rightarrow X$ u $($ n $s\cdot_{0}\cdot\beta)\cdot -/=-\in-\varnothing\rightarrow X$; $(sso^{t}$ n.$)$ Sp; irseoaniutdc $k$ u $\alpha$ nm $\in\beta$ i $n^{i}X$ im $\in($ a $sXl_{0}$,$)($ d $s$ e $e^{0}$ t$)$ s,Qoar1lt7oerdsqoutnoenu $\beta$ es $,$ l $\alpha$ e$.$ s$.\in.\beta,^{i}\mathcal{D}\beta\in/(s_{t}X)$, $\in(/sc^{0}X$ o$)$ n $($ t; $s$ rec$)$ do.misPamnaetr

$t k 0 0 k-1 0$
g(dAaeu2cc)hh,ae $\beta q^{j}$ (ud $\leftrightarrow$ eia $\beta$ m $X_{j}$ a( $($ n $jst^{0}<)$ d $\ni$' $k$ in) $\beta d^{k}$ eétppdeoniusdrpao $j$ nnc $<$ ieb) $k$ le:, teootnuptoabdrtuQieln1ot7ng $\beta,^{k}$ o $\in$ n $\mathcal{D}$ pe $(su^{i}$ t$)$ lpaofuarir $i$ e $\leq$ co $k$ m.mCuotmermseuc $\beta c^{k}$ esessitveinmdeénptenvderasntlae

$\beta_{k} \prime \beta_{0} \beta k-1 \beta k+1 \beta m-1$
$s_{0} -\rightarrow s_{0} -\rightarrow \cdot\cdot\cdot ---\rightarrow---\rightarrow \cdot\cdot\cdot ---\rightarrow s_{t},$

exécution de même longueur $m$, atteignant le même $s_{t}$, dont la première action $\beta_{k} \in X(s_{0})$. Elle
$\beta^{k} \prime \prime$
s'écrit $s_{0} -\rightarrow s_{0} \rightsquigarrow s_{t}$ où le suffixe est de longueur $m -_{\prime}1$ et $s_{t}$ reste terminal accessible dep $u_{\beta}i_{k}$ s $s_{0 \prime}$.

P(aavrechy $\beta$ po $\in$ th $X$ èse $(s$ de$)$)r,éocnurorbenticeen,till'eexxiésctuetuionne vexoéucluueti.on de $s_{0}$ à $s_{t}$ suivant $X$ ; en préfixant par $s_{0} -\rightarrow s\square_{0}$
$k 0$
**Commentaire.** Difficile : l'exclusion du cas « aucune action de $X(s_{0})$ » repose entièrement sur
Q17 et sur le caractère terminal de $s_{t}$.

**Question 20**

**Stratégie.** Appliquer la définition (relation induite = clôture transitive des paires $u_{i} /\leftrightarrow u_{j}$, $i < j$).
**Rédaction.** a. Dépendances : $\beta /\leftrightarrow \alpha$, $\beta /\leftrightarrow \gamma$, $\alpha \leftrightarrow \gamma$.

• $u = \alpha\beta\gamma$ : $\alpha <_{u} \beta$, $\beta <_{u} \gamma$, donc par transitivité $\alpha <_{u} \gamma$ : ordre total $\alpha < \beta < \gamma$.

• $v = \alpha\gamma\beta$ : $\alpha <_{v} \beta$ et $\gamma <_{v} \beta$ ; $\alpha,\gamma$ incomparables.

• $w = \gamma\alpha\beta$ : $\gamma <_{w} \beta$ et $\alpha <_{w} \beta$ ; $\alpha,\gamma$ incomparables ( $= <_{v}$).

b. Dépendances : $\alpha /\leftrightarrow \beta$, $\alpha^{\prime} /\leftrightarrow \beta^{\prime}$ (toutes les autres paires indépendantes).

• $u = \alpha\alpha^{\prime}\beta\beta^{\prime}$ : $\alpha <_{u} \beta$ et $\alpha^{\prime} <_{u} \beta^{\prime}$.

• $v = \alpha\beta\alpha^{\prime}\beta^{\prime}$ : $\alpha <_{v} \beta$ et $\alpha^{\prime} <_{v} \beta^{\prime}$ ( $= <_{u}$).

• $w = \beta\alpha\alpha^{\prime}\beta^{\prime}$ : $\beta <_{w} \alpha$ et $\alpha^{\prime} <_{w} \beta^{\prime}$.

$\square$

**Commentaire.** On observe déjà que $u \sim v$ donne $<_{u} = <_{v}$ (annonce de Q21).

**Question 21**

**Stratégie.** Double sens. Sens direct : un échange adjacent d'actions indépendantes ne change pas
les relations directes. Sens réciproque : récurrence, en montrant que la première lettre de $u$ est
minimale pour $<_{u}$ et peut donc être remontée en tête de $v$.
nauecmu **R** no **é** ed **d** irfi **a** ee **c** la **t** lt' **i** oi **o** or **n** nd**.** rde $($ i $\Rightarrow$ rreecl$)$ at $\sim$ teifdedas'ntasuelnc'uugnennecdporaméiermepeadredalleenststérlce'ahsu,atnsrageuefsm $(x$ o $a$ t $a,$. $bb)$ L $y$ e;s $\rightsquigarrow$ orre $xa$ la $b\leftrightarrow$ t $a$ io $yb$ n,sadvdoeinrcecc $a$ ctee $\leftrightarrow$ tst(e $b$ d.poUanicnrelteneulerépccrlhôoatdnuugrieet

transitive) coïncident : $<_{u} = <_{v}$. Par transitivité de l'égalité, $u \sim v \Rightarrow <_{u} = <_{v}$.
$(\Leftarrow)$ Récurrence sur $n$. Cas $n \leq 1$ trivial. Soit $n \geq 1$, $<_{u} = <_{v}$, mêmes lettres. La première
lettre $a := u_{0}$ est minimale pour $<_{u}$ : les relations directes issues de la position $0$ sont toutes de la

$v$ faolor $\leftrightarrow$ mrse $ava_{i}$ p $<<o_{v}u^{u}$ r $au$ t( $o^{j}$ r,uetdlao $i$ tni $<$ ocn $p$ ri,deienrtencl't'oeens,t $i$ p $<<$ e $u^{u}$ t $pa$)r,.emdSooonnictte $vpr_{i}$ l $a<$ a $e_{u}$ pn $a$ otspêittaieorndheydp $v$ eop $a$ thadèrsaéencsh: a $v$ inm.gpePososdusi'rbalcteotiu(o $a$ tns $i$ mi $<$ nindi $p$ ém,paeslined) $v$. $a^{i}$ nD$/\leftrightarrow$ toesn $a$ c:,

$i$
$v \sim a \cdot v^{\prime}$, où $v^{\prime}$ est $v$ privé de $a$. Écrivons $u = a \cdot u^{\prime\prime}$. Les mots $u^{\prime\prime}$ et $v^{\prime}$ ont mêmes lettres, longueur
$n - 1$, et $<_{u}\prime\prime$ (resp. $<_{v}\prime$) est la restriction de $<_{u}$ (resp. $<_{v}$) aux lettres $/= a$ ; comme $<_{u} = <_{v}$, on
a $<_{u}\prime\prime = <_{v}\prime$. Par récurrence $u^{\prime\prime} \sim v^{\prime}$, donc $u = au^{\prime\prime} \sim av^{\prime} \sim v$. $\square$

**Commentaire.** La minimalité de $u_{0}$ pour $<_{u}$ est l'observation qui débloque le sens réciproque.

**Question 22**

**Stratégie.** Énumérer les $6$ entrelacements des deux fois deux instructions en calculant $a,b,v$. Pour
$T^{<}$, déterminer les paires indépendantes (seule $\{t_{1}^{1},t_{2}^{1}\}$, les deux lectures de `v`) et appliquer la règle
de la veille.
**Rédaction.** Instructions : $t_{1}^{1}$ ( `a=v`), $t_{1}^{2}$ ( `v=a+1`), $t_{2}^{1}$ ( `b=v+2`), $t_{2}^{2}$ ( `v=3*b`). État initial $v = 0$.

a. Les $14$ états atteignables (avec les valeurs de $a,b,v$) et les transitions :

$1 s0 1$
$t_{1} t_{2}$

$A B$
$t_{1}^{2} t_{2}^{1} t_{1}^{1} t_{2}^{2}$

$C D E$
$t_{2}^{1} t_{1}^{2} t_{2}^{2} t_{1}^{1}$

$F G H I$
$t_{2}^{2} t_{2}^{2} t_{1}^{2} t^{1}1$

$J K L M$

sFuigpuprreim4é: dSaynsstè $Tm_{<}$ e. $T$. Valeurs finales : $J(v=9), K(v=6), L(v=1), M(v=7)$. Arc rouge $B \rightarrow D$ :

Valeurs : $A(a=0,v=0)$, $B(b=2,v=0)$, $C(a=0,v=1)$, $D(a=0,b=2,v=0)$, $E(b=2,v=6)$,
$FJ\left(va==90),$, $bK=3(,vv==61)$,$)$, $L(Gv(=a1=)0$, $,Mb=(v2=,v7=)$. $1)$, $H(a=0,b=2,v=6)$, $I(a=6,b=2,v=6)$, puis les terminaux

b. Indépendance : $t_{1}^{1},t_{1}^{2}$ (même thread) dépendantes ; $t_{2}^{1},t_{2}^{2}$ dépendantes ; toute paire contenant
une écriture de `v` ( $t_{1}^{2}$ ou $t_{2}^{2}$) et une autre action touchant `v` est dépendante. **Seule paire**
**indépendante :** $\{t_{1}^{1},t_{2}^{1}\}$ (les deux lectures). Ordre $t_{1}^{1} < t_{1}^{2} < t_{2}^{1} < t_{2}^{2}$.
Partant de $(s_{0},\varnothing)$, tous les états gardent $Z = \varnothing$ sauf $B$. En effet, depuis $(s_{0},\varnothing)$ :

sur $t_{1}^{1} : Z^{\prime} = \varnothing (t_{1}^{1}$ minimal$) \Rightarrow (A,\varnothing);$ sur $t_{2}^{1} : Z^{\prime} = \{t_{1}^{1}\} \Rightarrow (B,\{t_{1}^{1}\}),$

ca $r_{t}t_{11}^{1} \leftrightarrow t_{2}^{1}$ et $t_{1}^{1} < t_{2}^{1}$ : $t_{1}^{1}$ est mis en veille. En $(B,\{t_{1}^{1}\})$, $\mathcal{D}^{<} = \mathcal{D}(B) \backslash \{t_{1}^{1}\} = \{t_{2}^{2}\}$ : l $a_{t^{2}}$ transition

$B$ Tou$-\rightarrow$ s le $D$ s a **d** u **i** t **s** r **p** es **ar** é **a** ta **ît** ts(caorcnsreoruvegne)t.leCurosmtmraens $ti_{2}$ tio$/\leftrightarrow$ ns $t_{1}$ a,velca $Z$ ve $=$ ille $\varnothing$ s.e vide ensuite : $(B,\{t_{1}\}) -\rightarrow (E,\varnothing)$.
$1 2 1 1 2$

Conséquence : les $6$ entrelacements de $T$ sont réduits aux $4$ exécutions

$t_{1}^{1}t_{1}^{2}t_{2}^{1}t_{2}^{2} (\rightarrow J), t_{1}^{1}t_{2}^{1}t_{1}^{2}t_{2}^{2} (\rightarrow K), t_{1}^{1}t_{2}^{1}t_{2}^{2}t_{1}^{2} (\rightarrow L), t_{2}^{1}t_{2}^{2}t_{1}^{1}t_{1}^{2} (\rightarrow M),$

les deux entrelacements commençant par $t_{2}^{1}t_{1}^{1}$ (redondants) étant coupés par la veille. $\square$

**Commentaire.** Deux exécutions redondantes disparaissent, mais les $4$ états terminaux restent
atteignables (cohérent avec Q19).

**Question 23**

**S** flea **t** ir **r** pe **a** re **t** gm **é** li **g** sie **i** s **e** er**.** rp $\alpha$ Doioànutgbadlueecshdeeéns:sacovcnioarodQbt2ai1evn.etcUu $u$ n $n_{<}$ emdfooéutcor $\sim$ nmit $u$ pousstnirteiicottneelml $u$ e $e^{1}$ n $\beta$ dt $u$ é $c^{2}$ po $\alpha$ lmu $us^{3}$ ppoaesvtiteitico.n $\alpha$ R, é $<$ lcaip $\beta$ cr,ooï $\alpha$ qnuc $\leftrightarrow$ iedme $\beta$ nen $u$ ct $e^{2}$, dpsieesr $u$ mo$/=$ erdt $u$ r $d^{<}$ ees,

induits (Q21) forçant les indépendances.
Eobnti **R** fean **é** its **d** a $u$ **a** nt **c** $\sim$ **t** c **i** o **o** $u$ m **n** $\alpha$**.** m $\beta$ u $(u\Rightarrow$ te $u$ rp $\alpha$ a $=$ rv$:$ ecr $u$ os $n_{\prime}$.tlarOagprao $u$ usécehet$)$ e $u$ S $à_{\prime}$ utporpnatovseloresnps $ur_{2}u$ éfip $=$ xuei $u$ s $c^{1}$ o $\beta\beta$ m $u$ (m $é^{2}$ c $\alpha$ uh $u$ n $a^{3}$ n $u$ gaev,sepcdu' $\alpha$ iasc $<$ t $\beta$ ioc $\beta$ nosnetitnre $\alpha$ dé $\alpha$ p $\leftrightarrow$ eanv $\beta$ de,acn $\alpha\alpha$ te $\leftrightarrow$ s $<$), $u\beta o^{2}$ n:.

$1 2 3 1$
$u^{\prime} < u$ lexicographiquement. Donc $u /= u^{<}$.
$(\Leftarrow$ par contraposée$)$ Supposons $u /= u^{<}$ ; soit $w = u^{<} < u$, $w \sim u$. Au premier indice $k$ de
désaccord, $w_{k} < u_{k}$ ; posons $\alpha = w_{k}$, $\beta = u_{k}$ ( $\alpha < \beta$). Dans $u$, la lettre $\alpha$ apparaît en une position
$m > k$, d'où $u = u_{1}\beta u_{2}\alpha u_{3}$ avec $u_{1} = u_{0} \cdot\cdot\cdot u_{k-1}$, $\beta = u_{k}$, $u_{2} = u_{k+1} \cdot\cdot\cdot u_{m-1}$, $\alpha = u_{m}$. Montrons
m( $\alpha$ siê $\leftrightarrow$ tmuée $\beta$ e, teaotpur $\alpha$ tèes $\leftrightarrow$ l $k$ et) $u$ t. $r^{2}$ eS. i $c$ P $\beta$ daer$/\leftrightarrow u$ Q $\alpha$ 2e1,s,ot $<$ ne $n^{u}$ atu $=$ rrea $<\beta$ i $t^{w}$ e $\beta$ t. $\alpha<D_{u}$ dana $\alpha$ nsse $u$ t $u$, $\beta\alpha$ (d $<$ por $n_{w}$ écc $\beta$ èadv,aecno $\alpha$ tnt $\alpha$;r)ed,daeinstsaan $w$ ptr,è $<\alpha s_{u}$ l(a $=$ epno $<$ p $s_{w}$ iotsi;iotndioo $k$ nndc $k$ a) $\alpha$ nps $\leftrightarrow$ r $w$ éc $\beta$ (èd.doeDn $\beta$ ce

$2$
vaopurèluse $\alpha$ e)x;isstie. $c /\leftrightarrow \alpha$, on aurait $c <_{u} \alpha$ et $\alpha <_{w} c$ : contradiction. Donc $\alpha \leftrightarrow u_{2}$. La décompositio $\square$ n

**Commentaire.** L'usage de Q21 ( $<_{u}=<_{v}$) est le levier des deux sens.

**Question 24**

**Stratégie.** Traduire l'obstruction de Q23 dans la dynamique de $T^{<}$ : mettre $\beta$ en tête « endort
» une action $\alpha < \beta$ indépendante, et cette action reste endormie tant que l'on n'exécute que des
actions indépendantes d'elle (les lettres de $u_{2}$).
$u \prime \prime < <$
; pa **R** r Q **éd** 2 **a** 3 **c**, **t** $u$ **io** $=$ **n.** $u$ a $\beta$. $u$ So $\alpha$ it $u(s$ a$,$ v $Z$ e$)$ c $-\rightarrow\alpha <(s\beta,$, $Z\alpha)\leftrightarrow$ da $\beta$ n,s $\alpha T \leftrightarrow$, $uu=$. S $uo_{0}$ i $\cdot$ t $\cdot k\cdot u=_{n-}\vert_{1}u$. $\vert$ Slu'éptpaopseonosùp $\beta$ ar $=$ l' $u$ abseusrtdeex $u$ éc$/=$ ut $u$ ée,
$1 2 3 2 1 k$
à $\alpha$ lé'étatantt $($ e $sx_{k}$ é$,$ c $Zu_{k}$ té$)$ e. jCuosmtemaepr $\alpha$ ès $\leftrightarrow u \beta$, $u$ e $l_{2}$ l,eeexsétcduitsepro $\beta$ nibplueisen $u_{2}s$ ne: m $\alpha$ o $\in$ di $\mathcal{D}$ fi $($ e $s$ p$)$ a.sOlar,deisnpeoxnéibcuiltitaéntde $\beta$, $\alpha$ (Q17) ;
$2 k k$

$Z_{k+1} = \{\gamma \in Z_{k} \vert \beta \leftrightarrow \gamma\} \cup \{\gamma \in \mathcal{D}(s_{k}) \vert \beta \leftrightarrow \gamma, \gamma < \beta\} \ni \alpha,$

cdaarns $\beta$ l $\leftrightarrow$ a v $\alpha$ eiellte $\alpha$ ( $\alpha< \in\beta$. $\{$ E $\gamma n_{\prime}$ s $\in$ uit $Z$ e, à $\vert \gamma$ cha $\leftrightarrow$ qu $\gamma e_{\prime}$ e $\}$ x).écuDtoionnc,d'auunemloemttreent $\gamma$ dd'eex $ué_{2}$ cu(atevrec $\alpha\gamma$, $\leftrightarrow\alpha$ e $\alpha$ s)t, d $\alpha$ aensst lcaonvseeirllveée:

$\alpha \in/ \mathcal{D}^{<} = \mathcal{D} \backslash Z$, ce qui interdit sa transition. Contradiction. Donc $u = u^{<}$.

$u \prime < u^{<} \prime$
$T$. bM. oSnotriton $s$ s $-\rightarrow$ que $su_{<}$ daensst $T$ ex. écCuotambmleed $u$ ans $\sim T_{<}u$ deetpquuise $(\sim s,\varnothing$ pr$)$ é.seNrvoetolenss e $w$ xtr $=$ ém $ui_{<}$ tés;, o $s$ n$--$ a $\rightarrow ws=$ da $wn_{<}$ s

(idempotence). Supposons qu'une lettre $w_{j}$ soit bloquée par la veille, i.e. $w_{j} \in Z_{j}$. Comme $Z_{0} = \varnothing$,
$w$ e $wt^{j}$ e $\leftrightarrow$ yllee $w$ syte.esntAtrrineésestiéà $w$ eua $=$ nuex $\cdot$ é $\cdot$ ét $\cdot$ ta $w$ appe $w$ es $i i<+\cdot1j\cdot,\cdot$ ($.w$ e$.$ x$.$ é$,$ c $j$ u$-w$ t $1$ io, $\cdot$ nc $\cdot$ h $\cdot$ daesq'ué $w$ c $e^{i}$ r)ietxvé $u$ iacu $\beta$ ltai $u$ osne $\alpha$ cdo $u$ end $w$ e $a_{\ell}$ vc(el $i$ ca $<$ u $\beta$ se $\ell=<$: $wwj)^{j}$, l $u\leftrightarrow$ a c $=w$ o $n^{i}w$ seetrv $w$ a $\cdot n^{j}\cdot$ t $\cdot<$, $w$ d $w$ o $n^{i}$ c,;

$j \ell i i+1 j-1 j 1 2 3 i 2 i+1 j-1$
$\alpha = w_{j u},_{<}\alpha <_{\prime}\beta$ et $\alpha \leftrightarrow \beta u_{2 <}$. Par Q23, $w /= w^{<}$ : contradiction. Donc aucune lettre n'est bloquée, et
$(s,\varnothing) --\rightarrow (s ,Z)$ dans $T$ pour un certain $Z$. $\square$

**Commentaire.** Aboutissement du sujet : la mise en veille garde exactement un représentant
(le minimum lexicographique) par classe d'équivalence $\sim$, tout en préservant les états atteignables
(partie a $=$ « pas de sur-exploration », partie b $=$ « pas de perte »).

Fin du corrigé.
