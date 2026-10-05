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
**Rédaction.** (a) $\Rightarrow$ (b). Soit $I$ un invariant et $s \in I$. Soit $\pi : s_{0}=s -\rightarrow s_{1} -\rightarrow \cdot\cdot\cdot$ une exécution
infinie. Montrons par récurrence que $s_{i} \in I$. On a $s_{0} = s \in I$. Si $s_{i} \in I$, alors $\alpha_{i} \in \mathcal{D}(s_{i})$ et, $I$ étant
un invariant, $s_{i+1} = \delta(s_{i},\alpha_{i}) \in I$. Donc $trace(\pi) = (s_{i}) \in I^{\omega} = P$. Ainsi $s \vert= P$.
(b) $\Rightarrow$ (a). Supposons $s \vert= P$ pour tout $s \in I$. Soit $s \in I$ et $\alpha \in \mathcal{D}(s)$ ; posons $s^{\prime} = \delta(s,\alpha)$.
Comme $T$ n'a aucun état terminal$,_{\alpha}\mathcal{D}(x) /= \varnothing$ pour tout $x$ ; on construit donc une exécution infinie
$\pi$ à partir de $s$ commençant par $s -\rightarrow s^{\prime}$ puis prolongée arbitrairement (à chaque état on choisit une
action disponible). Puisque $s \vert= P$, on a $trace(\pi) \in I^{\omega}$, donc en particulier $s^{\prime} \in I$. Donc $I$ est un
invariant. $\square$

**Commentaire.** Le seul point technique est d'utiliser explicitement l'absence d'état terminal
dans (b) $\Rightarrow$ (a) pour garantir l'existence d'une exécution infinie ; sans cette hypothèse l'implication
tombe.

**Question 2**

**Stratégie.** Appliquer la définition : $P$ est de sûreté ssi tout mot hors de $P$ possède un préfixe «
fatal » (interdisant toute complétion). On teste chaque propriété.
**Rédaction.** On suppose $\vert S\vert \geq 2$.
$P_{1} = \{w : \exists s, \vert w\vert_{s} = 0\}$ est de sûreté. Soit $w \in/ P_{1}$ : chaque état apparaît au moins une fois
dans $w$. Comme $S$ est fini, un préfixe fini $w\hat$ contient déjà une occurrence de chaque état. Alors pour
tout $w^{\prime}$, $w\hat w^{\prime}$ contient chaque état, donc $\vert w\hat w^{\prime}\vert_{s} \geq 1$ pour tout $s$ : $w\hat w^{\prime} \in/ P_{1}$. **Sûreté.**

$P_{2} = \{w : \forall s, \vert w\vert_{s} = +\infty\}$ n'est pas de sûreté. Soit $b \in S$ ; prenons $w = aaa\cdot\cdot\cdot$ avec $a /= b$
(possible, $\vert S\vert \geq 2$) : $\vert w\vert_{b} = 0$ donc $w \in/ P_{2}$. Mais pour tout préfixe $w\hat$ de $w$, le mot $w\hat (s_{1}s_{2} \cdot\cdot\cdot)$ où
l'on énumère indéfiniment tous les états appartient à $P_{2}$. Aucun préfixe n'est fatal : **pas de sûreté.**
$P_{3} = \{w : \exists s, \vert w\vert_{s} < +\infty\}$ n'est pas de sûreté. On a $S^{\omega} \backslash P_{3} = \{w : \forall s, \vert w\vert_{s} = +\infty\} = P_{2}$. Soit
$w \in/ P_{3}$ (chaque état infiniment souvent). Pour tout préfixe fini $w\hat$, en prenant $w^{\prime} = a^{\omega}$ (avec $a$ un
état quelconque) on obtient $w\hat w^{\prime}$ dans lequel un autre état $b /= a$ n'apparaît que dans $w\hat$ (finiment) :
donc $w\hat w^{\prime} \in P_{3}$. Aucun préfixe fatal : **pas de sûreté.**
Conclusion : **seule** $P_{1}$ **est une propriété de sûreté.** $\square$

**Commentaire.** Piège : l'hypothèse $\vert S\vert \geq 2$ est indispensable ( $P_{2}$ et $P_{3}$ sont triviales si $\vert S\vert = 1$).

**Question 3**

**Stratégie.** Ici $\Sigma = S = \{a,b\}$. Chaque propriété est une invariance sur les préfixes, donc de sûreté.
On calcule $\hat{P_{i}}$ (préfixes interdits minimaux) via le « déséquilibre » $d = \vert u\vert_{a} - \vert u\vert_{b}$ et on construit un
DFA quand il reste borné.

**Rédaction.**
$P_{1} = \{w : \forall u \preceq w, \vert u\vert_{a} = 0\} = \{b^{\omega}\}$. Un préfixe est interdit ssi il contient un $a$ ; le minimal est
$b^{n}a$. Donc $\hat{P}_{1} = b^{\ast}a$, **régulier**.

$P_{2} = \{w : \forall u \preceq w, \vert\vert u\vert_{a} - \vert u\vert_{b}\vert \leq 1\}$. Le déséquilibre $d$ reste dans $\{-1,0,1\}$ tant que le préfixe
est bon ; il devient interdit dès que $\vert d\vert = 2$, ce qui donne un DFA fini. **Régulier.**
$P_{4} = \{w : \forall u \preceq w, \vert u\vert_{a} \leq \vert u\vert_{b} \leq \vert u\vert_{a} + 1\}$. Posons $e = \vert u\vert_{b} - \vert u\vert_{a}$ ; la contrainte est $e \in \{0,1\}$.
Un préfixe est interdit dès que $e = -1$ ou $e = 2$ : borné, **régulier**.
$P_{3} = \{w : \forall u \preceq w, \vert u\vert_{a} \leq \vert u\vert_{b}\}$ n'est pas régulière. Ici $d \leq 0$ est requis ; le préfixe interdit
minimal est atteint la première fois que $d = 1$, c'est-à-dire les mots $wa$ où $d(w) = 0$ et tout préfixe
de $w$ vérifie $d \leq 0$. Supposons $\hat{P}_{3}$ régulier, de longueur de pompage $p$. Le mot $z = b^{p}a^{p+1}$ est
dans $\hat{P}_{3}$ (car $b^{p}a^{p}$ garde $d \leq 0$ et $d = 0$, puis un dernier $a$ fait $d = 1$ pour la première fois). Une
décomposition $z = xyz^{\prime}$ avec $\vert xy\vert \leq p$, $\vert y\vert \geq 1$ donne $y = b^{k}$ ( $k \geq 1$) ; alors $xy^{2}z^{\prime} = b^{p+k}a^{p+1}$, dont le
préfixe sans la dernière lettre est $b^{p+k}a^{p}$ avec $d = -k < 0$ : ce n'est plus un préfixe interdit minimal.
**Non régulier.** $\square$

$a$
$a$
$-1 b 0 1$

$b$
$b a$

$\pm2$

Figure 1: DFA reconnaissant $\hat{P}_{2}$ : état = déséquilibre $d \in \{-1,0,1\}$, acceptation dès $\vert d\vert = 2$. (Celui
de $\hat{P}_{1}$ est $b^{\ast}a$ ; celui de $\hat{P}_{4}$ est analogue avec $e \in \{0,1\}$.)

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
Complexité. `Array.make` coûte $O(\vert S\vert)$. Chaque état est traité une fois et, pour chacun, on
parcourt sa liste de transitions ( `t.next` en $O(1)$). En notant $m = \sum_{s} \vert\mathcal{D}(s)\vert$ le nombre total de
transitions, le coût est $O(\vert S\vert + m)$, soit $O(\vert S\vert \cdot \vert A\vert)$ au pire. $\square$

**Commentaire.** Deux étourderies fréquentes : oublier le tableau `visited` (non-terminaison en
présence de cycles) et exclure $s_{0}$ de la cible. On n'a utilisé que `Array.make`, `List.iter` et une
exception, tous au programme.

**Question 6**

**Stratégie.** Faire le produit de $T$ avec l'automate $\mathcal{A}$ (déterministe, complet, sur l'alphabet $S$) qui
lit la trace. Détecter un état acceptant de $\mathcal{A}$ revient à trouver un préfixe interdit de la trace.
**Rédaction.** Notons $\mathcal{A} = (Q,S,q_{init},F,\delta_{\mathcal{A}})$, avec $\delta_{\mathcal{A}} : Q \times S \rightarrow Q$ totale. On pose $T_{\mathcal{A}} =$
$(S^{\prime},A,\mathcal{D}^{\prime},\delta^{\prime})$ :

$S^{\prime} = S \times Q, \mathcal{D}^{\prime}\bigl((s,q)\bigr) = \mathcal{D}(s), \delta^{\prime}\bigl((s,q),\alpha\bigr) = \bigl(\delta(s,\alpha), \delta_{\mathcal{A}}(q,\delta(s,\alpha))\bigr),$

$\iota(s) = \bigl(s, \delta_{\mathcal{A}}(q_{init},s)\bigr), C = S \times F.$

$\alpha0$
Ainsi la composante $Q$ « lit » la suite des états visités : le long d'une exécution $s_{0} -\rightarrow s_{1} \cdot\cdot\cdot$, elle
vaut $\delta_{\mathcal{A}}^{\ast}(q_{init},s_{0}s_{1} \cdot\cdot\cdot s_{k})$ après $k$ pas. On suppose $P /= \varnothing$ (i.e. $\epsilon \in/ \hat{P}$, donc $q_{init} \in/ F$) ; sinon tout
état à partir duquel une exécution infinie existe est trivialement $/\vert= P$.
Équivalence. Rappelons $P = \{w :$ aucun préfixe de $w$ n'est dans $\hat{P}\}$, donc $w \in/ P$ ssi un préfixe
$u$ de $w$ vérifie $u \in \hat{P} = L(\mathcal{A})$.

$(\Rightarrow)$ Si $s /\vert= P$, une exécution infinie $\pi$ depuis $s$ a $trace(\pi) \in/ P$ ; un préfixe $u = s_{0} \cdot\cdot\cdot s_{k}$ de la
trace est dans $L(\mathcal{A})$, d'où $\delta_{\mathcal{A}}^{\ast}(q_{init},u) \in F$. L'exécution correspondante dans $T_{\mathcal{A}}$ mène de $\iota(s_{0})$ à
$(s_{k},\delta_{\mathcal{A}}^{\ast}(q_{init},u)) \in C$ : $C$ est accessible depuis $\iota(s)$.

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

**Stratégie.** $s \vert= \Phi^{\omega}$ (Q1) $\Leftrightarrow s$ est dans un invariant $\subseteq \Phi$ ; $s \vert= EA\Phi \Leftrightarrow$ aucun état hors de $\Phi$ situé
sur un cycle n'est accessible (Q8).
**Rédaction.** $\Phi = \{s_{2},s_{4},s_{5},s_{6}\}$ ; hors de $\Phi$ : $s_{0},s_{1},s_{3}$.
$\Phi^{\omega}$. Le plus grand invariant inclus dans $\Phi$ est $\{s_{4},s_{5},s_{6}\}$ ( $s_{4} \rightarrow s_{6} \rightarrow s_{4}$, $s_{5} \rightarrow s_{5},s_{6}$) ; $s_{2}$ en est
$\beta \omega$
exclu car $s_{2} -\rightarrow s_{3} \in/ \Phi$. Donc $s \vert= \Phi \Leftarrow\Rightarrow s \in \{s_{4},s_{5},s_{6}\}$.

$\beta$
$EA\Phi$. Les états hors de $\Phi$ sur un cycle : $s_{1}$ (boucle $s_{1} -\rightarrow s_{1}$) ; $s_{0}$ n'a pas de prédécesseur, $s_{3}$ ne
revient jamais sur lui-même. Donc $s /\vert= EA\Phi \Leftarrow\Rightarrow s_{1}$ est accessible depuis $s$, i.e. $s \in \{s_{0},s_{1}\}$. Ainsi
$s \vert= EA\Phi \Leftarrow\Rightarrow s \in \{s_{2},s_{3},s_{4},s_{5},s_{6}\}$. $\square$

**Commentaire.** Cohérence attendue : $\{s_{4},s_{5},s_{6}\} \subseteq \{s_{2},...,s_{6}\}$ ( $\Phi^{\omega} \Rightarrow EA\Phi$). Le graphe ayant
été reconstitué à partir du dessin, on l'a explicité.

**Question 8**

**Stratégie.** Double sens. Le sens direct fabrique une exécution qui boucle sur un mauvais état ; le
sens réciproque utilise la finitude de $S$ (pigeonhole) pour extraire un cycle.
**Rédaction.** $(\Leftarrow)$ Soit $s^{\prime}$ accessible depuis $s$, $s^{\prime} \in/ \Phi$, avec une exécution non nulle de $s^{\prime}$ à $s^{\prime}$.
On construit l'exécution infinie : aller de $s$ à $s^{\prime}$, puis répéter le cycle. La trace visite $s^{\prime} \in/ \Phi$ à une
infinité de positions, donc ne vérifie pas $\exists i\forall j \geq i, w_{j} \in \Phi$ : elle n'est pas dans $EA\Phi$. D'où $s /\vert= EA\Phi$.
$(\Rightarrow)$ Si $s /\vert= EA\Phi$, une exécution infinie $\pi$ depuis $s$ a $trace(\pi) \in/ EA\Phi$, i.e. $\forall i\exists j \geq i, s_{j} \in/ \Phi$ :
l'exécution quitte $\Phi$ infiniment souvent. $S$ étant fini, un même état $s^{\prime} \in/ \Phi$ apparaît à une infinité
de positions $p_{1} < p_{2} < \cdot\cdot\cdot$ ; il est accessible depuis $s$, et le segment de $\pi$ entre $p_{1}$ et $p_{2}$ est une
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
$x$. Récurrence sur la longueur $\ell$ du chemin $x = z_{0} \rightarrow \cdot\cdot\cdot \rightarrow z_{\ell} = y$. Pour $\ell = 0$, $y = x$ est
descendant de lui-même. Pour $\ell \geq 1$ : par hypothèse de récurrence appliquée au préfixe,
$z_{\ell-1}$ est un descendant de $x$, donc $J_{z_{\ell-1}} \subset J_{x}$ par (P1). L'arc $z_{\ell-1} \rightarrow z_{\ell}$ est examiné
pendant l'appel sur $z_{\ell-1}$. Or $z_{\ell}$ n'est pas découvert à l'instant $d(x) \leq d(z_{\ell-1})$ ; il l'est
donc soit pendant $J_{z_{\ell-1}}$ — et il en est alors un descendant, donc un descendant de $x$ —
soit à l'examen de cet arc même, qui le rend fils de $z_{\ell-1}$. Dans les deux cas $z_{\ell}$ est un
descendant de $x$.

**Rédaction.** Le parcours produit un arbre couvrant les états accessibles ; notons $d,f$ les dates
de découverte et de fin. L'énumération postfixe avec la condition (b) énumère les états dans l'ordre
croissant des $f$ : « $s_{1}$ avant $s_{2}$ » $\Leftarrow\Rightarrow f(s_{1}) < f(s_{2})$. Soit une exécution $s_{1} = y_{0} \rightarrow y_{1} \rightarrow \cdot\cdot\cdot \rightarrow$
$y_{k} = s_{2}$ dans $T$.

Comme $f(s_{2}) > f(s_{1})$, $s_{2}$ n'est pas un descendant de $s_{1}$ (un descendant finit avant son ancêtre).
Par le théorème des parenthèses, deux cas.
Cas (i) : $s_{1}$ descendant de $s_{2}$. Il existe un chemin d'arbre $s_{2} \rightsquigarrow s_{1}$ ; avec $s_{1} \rightsquigarrow s_{2}$, on obtient un
cycle par $s_{1}$.
Cas (ii) : intervalles disjoints. Alors $f(s_{1}) < d(s_{2})$, donc $s_{2}$ est blanc à l'instant $d(s_{1})$. Si tous
les $y_{1},...,y_{k}$ étaient blancs en $d(s_{1})$, le théorème du chemin blanc ferait de $s_{2}$ un descendant de
$s_{1}$, d'où $f(s_{2}) < f(s_{1})$ : absurde. Donc un $y_{j}$ ( $j \geq 1$) est déjà découvert en $d(s_{1})$ : $d(y_{j}\right) < d\left(s_{1}\right)$.
Prenons $j$ maximal avec cette propriété ; comme $s_{2}$ est blanc en $d(s_{1})$, on a $j < k$ et $d(y_{j+1} > d s_{1}$ .
Considérons l'arc $y_{j} \rightarrow y_{j+1}$, examiné pendant l'exploration de $y_{j}$, à un instant $\tau \leq f(y_{j})$. Si
$y_{j+1}$ est blanc en $\tau$, il devient descendant de $y_{j}$ et $d\left(y_{j+1}) < f(y_{j})$ ; sinon $d(y_{j+1}) < \tau \leq f(y_{j})$.
Dans les deux cas $f(y_{j}) > d(y_{j+1}) > d(s_{1})$. Avec $d y_{j}) < d(s_{1})$, on a $d(y_{j}) < d(s_{1}) < f(y_{j})$ :
par le théorème des parenthèses, l'intervalle de $s_{1}$ est emboîté dans celui de $y_{j}$, donc $s_{1}$ **est un**
**descendant de** $y_{j}$. Il existe alors un chemin d'arbre $y_{j} \rightsquigarrow s_{1}$, et le préfixe $s_{1} = y_{0} \rightarrow \cdot\cdot\cdot \rightarrow y_{j}$ (de
longueur $j \geq 1$) est un chemin $s_{1} \rightsquigarrow y_{j}$. Composés, ils donnent un cycle non nul par $s_{1}$.
Dans tous les cas, $s_{1}$ fait un cycle sur lui-même. $\square$

**Commentaire.** C'est la question la plus dure de la partie. Erreur à éviter : croire que «
$f(s_{1}) < f(s_{2})$ et chemin $s_{1} \rightsquigarrow s_{2}$ » force « $s_{2}$ ancêtre de $s_{1}$ » — c'est faux en général (le sommet
racine du parcours importe) ; seul « $s_{1}$ sur un cycle » est vrai, et c'est ce qu'il faut viser.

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
un no-op — y compris lorsque `start` porte une boucle `start` $\rightarrow$ `start`, cas où (ii) est vide donc
trivialement satisfaite. En particulier, `Found` $\Rightarrow$ `start` est sur un cycle ; c'est le seul sens utilisé
dans la preuve de correction de `verify`, qui n'est donc pas affectée.

Correction de `cycle_check`. `inner_visit` n'atteint que des états accessibles depuis `start` ; grâce
à $(\mathcal{C})$, s'arrêter sur un état déjà marqué ne fait rien perdre (tout son accessible est déjà marqué).
L'arc testé « `s'=start` » détecte précisément le retour vers `start`. Sans `Found`, tout accessible
depuis `start` finit marqué, d'où $(\mathcal{C})$ préservée.
Correction de `verify`. On montre : `verify t phi s0` $=$ `true` $\Leftarrow\Rightarrow s_{0} \vert= EA\varphi$, où $\varphi = \{s :$
`phi` $s =$ `true` $\}$.
$(\Leftarrow$ i.e. `Found` $\Rightarrow s_{0} /\vert= EA\varphi)$ : `Found` est levée pendant un `cycle_check start` où `start` est
accessible depuis $s_{0}$ et $\neg$ `phi` $(start)$ (car `cycle_check` n'est appelée par `outer_iter` que sur ces
états). Par la spécification, `start` $\in/ \varphi$ est accessible et sur un cycle, donc par Q8, $s_{0} /\vert= EA\varphi$.
$(\Rightarrow$ i.e. absence de `Found` $\Rightarrow s_{0} \vert= EA\varphi)$ : supposons $s_{0} /\vert= EA\varphi$. Par Q8, un état hors de $\varphi$,
accessible, sur un cycle, existe. Parmi ces états, soit $s^{\star}$ le premier dans l'ordre postfixe. `verify`
appelle `cycle_check` $(s^{\star})$. Montrons qu'aucun état du cycle de $s^{\star}$ n'est marqué à cet instant : si
$z$ (sur le cycle) était marqué, il l'aurait été pendant un `cycle_check` $(start^{\prime})$ antérieur (donc $start^{\prime}$
énuméré avant $s^{\star}$), d'où un chemin $start^{\prime} \rightsquigarrow z$ ; comme $z \rightsquigarrow s^{\star}$ (le long du cycle), on a $start^{\prime} \rightsquigarrow s^{\star}$.
Par **Q9** (( $start^{\prime}$ avant $s^{\star}$) et chemin), $start^{\prime}$ est sur un cycle ; or $start^{\prime}$ est accessible et hors de $\varphi$
et énuméré avant $s^{\star}$ : cela contredit la minimalité de $s^{\star}$. Donc le cycle de $s^{\star}$ est entièrement non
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

L'état $1$ (hors de $\varphi$, accessible) est sur le cycle $1 \rightarrow 2 \rightarrow 1$, donc la réponse correcte est `false`.
En préfixe, `outer_iter` appelle d'abord `cycle_check` $(0)$ : le parcours interne depuis $0$ marque
$0,1,2$ sans jamais trouver d'arc vers $0$ (car $0$ n'est sur aucun cycle), donc aucune `Found`. Ensuite
`cycle_check` $(1)$ et `cycle_check` $(2)$ ne font rien ( $1,2$ déjà marqués). `verify` renvoie `true` : incorrect.
En postfixe, l'énumération est $2,1,0$ : `cycle_check` $(2)$ atteint $1$ puis l'arc $1 \rightarrow 2 = start$ : `Found`
est levée, réponse `false` correcte. L'argument de Q9 exige que si $start^{\prime}$ (traité tôt) atteint un état
d'un cycle, alors $start^{\prime}$ soit lui-même sur un cycle ; c'est vrai en postordre, faux en préfixe (ici $0$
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
`printf("m == %d\n", m);`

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
instructions du thread $1$ parmi $8$ (les autres étant celles du thread $2$), soit $\bigl(_{4}^{8}\bigr) = 70$ exécutions
$j$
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
**Rédaction.** L'exécution $s_{0} -\rightarrow \cdot\cdot\cdot --\rightarrow s_{n+1}$ a toutes ses actions hors de $X$, donc par (A2)
$\alpha_{i} \leftrightarrow X$ pour tout $i \leq n$ ; comme $\alpha \in X$, on a $\alpha_{i} \leftrightarrow \alpha$ (et $\alpha /= \alpha_{i}$).
Récurrence : $\alpha \in X \subseteq \mathcal{D}(s_{0})$. Supposons $\alpha \in \mathcal{D}(s_{i})$ ( $i \leq n$). Comme $\alpha_{i} \in \mathcal{D}(s_{i})$ et $\alpha_{i} \leftrightarrow \alpha$, la
clause d'indépendance « exécuter $\alpha_{i}$ ne change pas la disponibilité de $\alpha$ » donne $\alpha \in \mathcal{D}(s_{i}) \Leftarrow\Rightarrow$
$\alpha \in \mathcal{D}(\delta(s_{i},\alpha_{i})) = \mathcal{D}(s_{i+1})$, d'où $\alpha \in \mathcal{D}(s_{i+1})$. Donc $\alpha \in \mathcal{D}(s_{i})$ pour tout $i \leq n + 1$. $\square$

**Commentaire.** Bien utiliser la symétrie de $\leftrightarrow$ et la clause de conservation de disponibilité (et
non celle de commutation).

**Question 18**

**Stratégie.** Tester si un singleton est persistant ; sinon $\mathcal{D}(s)$ tout entier est minimal (car il n'y a
pas d'exécution évitant toutes ses actions).
**Rédaction.** En $s_{0}$ : $\mathcal{D}(s_{0}) = \{t_{1}^{1},t_{2}^{1}\}$. L'action $t_{1}^{1}$ est purement locale au thread 1, donc
indépendante de toutes les actions du thread 2 ( $t_{2}^{1},t_{2}^{2},t_{2}^{3},t_{2}^{4}$). Une exécution depuis $s_{0}$ évitant $t_{1}^{1}$
n'emploie que des actions du thread 2, toutes $\leftrightarrow t_{1}^{1}$ : (A2) est satisfaite, (A1) aussi. Donc $\{t_{1}^{1}\}$ est
**persistant minimal** (singleton). Par symétrie $\{t_{2}^{1}\}$ l'est aussi.

$3 3 3 t^{3 2} t^{4 2} 3 4$
En $s_{1}$ : $\mathcal{D}(s_{1}) = \{t_{1},t_{2}\}$. $\{t_{1}\}$ n'est pas persistant : l'exécution $s_{1} -\rightarrow \cdot -\rightarrow \cdot\cdot\cdot$ évite $t_{1}$ mais $t_{2}$
(écriture de `m`) n'est pas indépendante de $t_{1}^{3}$ (lecture de `m`), violant (A2). De même $\{t_{2}^{3}\}$ n'est pas
persistant. En revanche $\mathcal{D}(s_{1}) = \{t_{1}^{3},t_{2}^{3}\}$ est persistant : toute action disponible en $s_{1}$ étant dans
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
$m \geq 1$ : soit $\rho : s_{0} -\rightarrow \cdot\cdot\cdot ---\rightarrow s_{t}$. Si aucun $\beta_{i} \in X(s_{0})$, alors tous les $\beta_{i} \in/ X(s_{0})$ ; comme
$\mathcal{D}(s_{0}) /= \varnothing$, (A1) donne $X(s_{0}) /= \varnothing$ ; on prend $\alpha \in X(s_{0})$ et Q17 donne $\alpha \in \mathcal{D}(s_{t})$, contredisant
que $s_{t}$ est terminal. Donc un $\beta_{k} \in X(s_{0})$ ; soit $k$ minimal, de sorte que $\beta_{0},...,\beta_{k-1} \in/ X(s_{0})$. Par
(A2), $\beta_{j} \leftrightarrow X(s_{0}) \ni \beta_{k}$ pour $j < k$, et par Q17 $\beta_{k} \in \mathcal{D}(s_{i})$ pour $i \leq k$. Comme $\beta_{k}$ est indépendante
de chaque $\beta_{j}$ ( $j < k$) et disponible tout du long, on peut la faire commuter successivement vers la
gauche (diamant d'indépendance) : on obtient

$\beta_{k} \prime \beta_{0} \beta k-1 \beta k+1 \beta m-1$
$s_{0} -\rightarrow s_{0} -\rightarrow \cdot\cdot\cdot ---\rightarrow---\rightarrow \cdot\cdot\cdot ---\rightarrow s_{t},$

exécution de même longueur $m$, atteignant le même $s_{t}$, dont la première action $\beta_{k} \in X(s_{0})$. Elle
$\beta^{k} \prime \prime$
s'écrit $s_{0} -\rightarrow s_{0} \rightsquigarrow s_{t}$ où le suffixe est de longueur $m - 1$ et $s_{t}$ reste terminal accessible depuis $s_{0}$.
$\prime \beta^{k} \prime$
Par hypothèse de récurrence, il existe une exécution de $s_{0}$ à $s_{t}$ suivant $X$ ; en préfixant par $s_{0} -\rightarrow s_{0}$
(avec $\beta_{k} \in X(s_{0})$), on obtient l'exécution voulue. $\square$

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
**Rédaction.** $(\Rightarrow) \sim$ est engendrée par les échanges $xaby \rightsquigarrow xbay$ avec $a \leftrightarrow b$. Un tel échange
ne modifie l'ordre relatif d'aucune paire de lettres, sauf $(a,b)$ ; or $a \leftrightarrow b$, donc cette paire ne produit
aucune relation directe dans l'un comme dans l'autre mot. Les relations directes (donc leur clôture
transitive) coïncident : $<_{u} = <_{v}$. Par transitivité de l'égalité, $u \sim v \Rightarrow <_{u} = <_{v}$.
$(\Leftarrow)$ Récurrence sur $n$. Cas $n \leq 1$ trivial. Soit $n \geq 1$, $<_{u} = <_{v}$, mêmes lettres. La première
lettre $a := u_{0}$ est minimale pour $<_{u}$ : les relations directes issues de la position $0$ sont toutes de la

forme $a <_{u} u_{j}$, donc rien n'est $<_{u} a$. Soit $p$ la position de $a$ dans $v$. Pour tout $i < p$, si $v_{i} /\leftrightarrow a$,
alors $v_{i} <_{v} a$ (relation directe, $i < p$), donc $v_{i} <_{u} a$ par hypothèse : impossible ( $a$ minimale). Donc
$v_{i} \leftrightarrow a$ pour tout $i < p$, et l'on peut remonter $a$ en tête de $v$ par échanges d'actions indépendantes :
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

Figure 4: Système $T$. Valeurs finales : $J(v=9), K(v=6), L(v=1), M(v=7)$. Arc rouge $B \rightarrow D$ :
supprimé dans $T^{<}$.

Valeurs : $A(a=0,v=0)$, $B(b=2,v=0)$, $C(a=0,v=1)$, $D(a=0,b=2,v=0)$, $E(b=2,v=6)$,
$F\left(a=0,b=3,v=1)$, $G(a=0,b=2,v=1)$, $H(a=0,b=2,v=6)$, $I(a=6,b=2,v=6)$, puis les terminaux
$J v=9)$, $K(v=6)$, $L(v=1)$, $M(v=7)$.
b. Indépendance : $t_{1}^{1},t_{1}^{2}$ (même thread) dépendantes ; $t_{2}^{1},t_{2}^{2}$ dépendantes ; toute paire contenant
une écriture de `v` ( $t_{1}^{2}$ ou $t_{2}^{2}$) et une autre action touchant `v` est dépendante. **Seule paire**
**indépendante :** $\{t_{1}^{1},t_{2}^{1}\}$ (les deux lectures). Ordre $t_{1}^{1} < t_{1}^{2} < t_{2}^{1} < t_{2}^{2}$.
Partant de $(s_{0},\varnothing)$, tous les états gardent $Z = \varnothing$ sauf $B$. En effet, depuis $(s_{0},\varnothing)$ :

sur $t_{1}^{1} : Z^{\prime} = \varnothing (t_{1}^{1}$ minimal$) \Rightarrow (A,\varnothing);$ sur $t_{2}^{1} : Z^{\prime} = \{t_{1}^{1}\} \Rightarrow (B,\{t_{1}^{1}\}),$

car $t_{1}^{1} \leftrightarrow t_{2}^{1}$ et $t_{1}^{1} < t_{2}^{1}$ : $t_{1}^{1}$ est mis en veille. En $(B,\{t_{1}^{1}\})$, $\mathcal{D}^{<} = \mathcal{D}(B) \backslash \{t_{1}^{1}\} = \{t_{2}^{2}\}$ : la transition
$t^{1 1} 2 1 1 t^{2 2}$
$B -\rightarrow D$ **disparaît** (arc rouge). Comme $t_{2} /\leftrightarrow t_{1}$, la veille se vide ensuite : $(B,\{t_{1}\}) -\rightarrow (E,\varnothing)$.
Tous les autres états conservent leurs transitions avec $Z = \varnothing$.

Conséquence : les $6$ entrelacements de $T$ sont réduits aux $4$ exécutions

$t_{1}^{1}t_{1}^{2}t_{2}^{1}t_{2}^{2} (\rightarrow J), t_{1}^{1}t_{2}^{1}t_{1}^{2}t_{2}^{2} (\rightarrow K), t_{1}^{1}t_{2}^{1}t_{2}^{2}t_{1}^{2} (\rightarrow L), t_{2}^{1}t_{2}^{2}t_{1}^{1}t_{1}^{2} (\rightarrow M),$

les deux entrelacements commençant par $t_{2}^{1}t_{1}^{1}$ (redondants) étant coupés par la veille. $\square$

**Commentaire.** Deux exécutions redondantes disparaissent, mais les $4$ états terminaux restent
atteignables (cohérent avec Q19).

**Question 23**

**Stratégie.** Double sens via Q21. Une décomposition $u_{1}\beta u_{2}\alpha u_{3}$ avec $\alpha < \beta$, $\alpha \leftrightarrow \beta u_{2}$ permet de
faire glisser $\alpha$ à gauche : on obtient un mot $\sim u$ strictement plus petit. Réciproquement, si $u /= u^{<}$,
le premier point de désaccord avec $u^{<}$ fournit une telle décomposition, la coïncidence des ordres
induits (Q21) forçant les indépendances.
**Rédaction.** $(\Rightarrow$ par contraposée$)$ Supposons $u = u_{1}\beta u_{2}\alpha u_{3}$ avec $\alpha < \beta$ et $\alpha \leftrightarrow \beta$, $\alpha \leftrightarrow u_{2}$.
En faisant commuter $\alpha$ vers la gauche à travers $u_{2}$ puis $\beta$ (échanges d'actions indépendantes), on
obtient $u \sim u_{1}\alpha\beta u_{2}u_{3} =: u^{\prime}$. Or $u$ et $u^{\prime}$ ont le préfixe commun $u_{1}$, puis $\beta$ contre $\alpha$ avec $\alpha < \beta$ :
$u^{\prime} < u$ lexicographiquement. Donc $u /= u^{<}$.
$(\Leftarrow$ par contraposée$)$ Supposons $u /= u^{<}$ ; soit $w = u^{<} < u$, $w \sim u$. Au premier indice $k$ de
désaccord, $w_{k} < u_{k}$ ; posons $\alpha = w_{k}$, $\beta = u_{k}$ ( $\alpha < \beta$). Dans $u$, la lettre $\alpha$ apparaît en une position
$m > k$, d'où $u = u_{1}\beta u_{2}\alpha u_{3}$ avec $u_{1} = u_{0} \cdot\cdot\cdot u_{k-1}$, $\beta = u_{k}$, $u_{2} = u_{k+1} \cdot\cdot\cdot u_{m-1}$, $\alpha = u_{m}$. Montrons
$\alpha \leftrightarrow \beta$ et $\alpha \leftrightarrow u_{2}$. Par Q21, $<_{u} = <_{w}$. Dans $u$, $\beta$ précède $\alpha$ ; dans $w$, $\alpha$ (en position $k$) précède $\beta$
(située après $k$). Si $\beta /\leftrightarrow \alpha$, on aurait $\beta <_{u} \alpha$ et $\alpha <_{w} \beta$, contredisant $<_{u} = <_{w}$ ; donc $\alpha \leftrightarrow \beta$. De
même, toute lettre $c$ de $u_{2}$ est entre $\beta$ et $\alpha$ dans $u$ (donc avant $\alpha$), et après la position $k$ dans $w$ (donc
après $\alpha$) ; si $c /\leftrightarrow \alpha$, on aurait $c <_{u} \alpha$ et $\alpha <_{w} c$ : contradiction. Donc $\alpha \leftrightarrow u_{2}$. La décomposition
voulue existe. $\square$

**Commentaire.** L'usage de Q21 ( $<_{u}=<_{v}$) est le levier des deux sens.

**Question 24**

**Stratégie.** Traduire l'obstruction de Q23 dans la dynamique de $T^{<}$ : mettre $\beta$ en tête « endort
» une action $\alpha < \beta$ indépendante, et cette action reste endormie tant que l'on n'exécute que des
actions indépendantes d'elle (les lettres de $u_{2}$).
$u \prime \prime < <$
**Rédaction.** a. Soit $(s,Z) -\rightarrow (s ,Z )$ dans $T$ , $u = u_{0} \cdot\cdot\cdot u_{n-1}$. Supposons par l'absurde $u /= u$
; par Q23, $u = u_{1}\beta u_{2}\alpha u_{3}$ avec $\alpha < \beta$, $\alpha \leftrightarrow \beta$, $\alpha \leftrightarrow u_{2}$. Soit $k = \vert u_{1}\vert$ l'étape où $\beta = u_{k}$ est exécutée,
à l'état $(s_{k},Z_{k})$. Comme $\alpha \leftrightarrow \beta u_{2}$, exécuter $\beta$ puis $u_{2}$ ne modifie pas la disponibilité de $\alpha$ (Q17) ;
$\alpha$ étant exécutée juste après $u_{2}$, elle est disponible en $s_{k}$ : $\alpha \in \mathcal{D}(s_{k})$. Or, en exécutant $\beta$,

$Z_{k+1} = \{\gamma \in Z_{k} \vert \beta \leftrightarrow \gamma\} \cup \{\gamma \in \mathcal{D}(s_{k}) \vert \beta \leftrightarrow \gamma, \gamma < \beta\} \ni \alpha,$

car $\beta \leftrightarrow \alpha$ et $\alpha < \beta$. Ensuite, à chaque exécution d'une lettre $\gamma$ de $u_{2}$ (avec $\gamma \leftrightarrow \alpha$), $\alpha$ est conservée
dans la veille ( $\alpha \in \{\gamma^{\prime} \in Z \vert \gamma \leftrightarrow \gamma^{\prime}\}$). Donc, au moment d'exécuter $\alpha$, $\alpha$ est dans la veille :
$\alpha \in/ \mathcal{D}^{<} = \mathcal{D} \backslash Z$, ce qui interdit sa transition. Contradiction. Donc $u = u^{<}$.

$u \prime < u^{<} \prime$
b. Soit $s -\rightarrow s$ dans $T$. Comme $u \sim u$ et que $\sim$ préserve les extrémités, $s --\rightarrow s$ dans
$T$. Montrons que $u^{<}$ est exécutable dans $T^{<}$ depuis $(s,\varnothing)$. Notons $w = u^{<}$ ; on a $w = w^{<}$
(idempotence). Supposons qu'une lettre $w_{j}$ soit bloquée par la veille, i.e. $w_{j} \in Z_{j}$. Comme $Z_{0} = \varnothing$,
$w_{j}$ y est entrée à une étape $i < j$ (exécution de $w_{i}$) via la seconde clause : $w_{j} \leftrightarrow w_{i}$ et $w_{j} < w_{i}$ ;
et elle y est restée aux étapes $i+1,...,j-1$, chaque exécution de $w_{\ell}$ ( $i < \ell < j$) la conservant, donc
$w_{j} \leftrightarrow w_{\ell}$. Ainsi $w = \cdot\cdot\cdot w_{i} w_{i+1} \cdot\cdot\cdot w_{j-1} w_{j} \cdot\cdot\cdot$ s'écrit $u_{1} \beta u_{2} \alpha u_{3}$ avec $\beta = w_{i}$, $u_{2} = w_{i+1} \cdot\cdot\cdot w_{j-1}$,
$\alpha = w_{j}$, $\alpha < \beta$ et $\alpha \leftrightarrow \beta u_{2}$. Par Q23, $w /= w^{<}$ : contradiction. Donc aucune lettre n'est bloquée, et
$u^{<} \prime <$
$(s,\varnothing) --\rightarrow (s ,Z)$ dans $T$ pour un certain $Z$. $\square$

**Commentaire.** Aboutissement du sujet : la mise en veille garde exactement un représentant
(le minimum lexicographique) par classe d'équivalence $\sim$, tout en préservant les états atteignables
(partie a $=$ « pas de sur-exploration », partie b $=$ « pas de perte »).

Fin du corrigé.
