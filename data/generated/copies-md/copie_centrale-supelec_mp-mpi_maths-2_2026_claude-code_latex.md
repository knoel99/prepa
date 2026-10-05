# Copie — Mathématiques 2

Concours Centrale-Supélec, session 2026 — filière MP-MPI
Fonction $\zeta$, fonctions de Beurling et critère de non-annulation

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et des programmes officiels
de MPSI et de MP-MPI : c'est une copie IA, pas un corrigé du jury. Les blocs « Commentaire du
correcteur » signalent les pièges intrinsèques de chaque question — hypothèses à ne pas oublier, cas
dégénérés, erreurs de calcul classiques — et n'attribuent aucune statistique ni aucune appréciation
à un jury.

**Thème et fil directeur.** Le sujet construit, en quatre parties, un critère suffisant pour que $\zeta$ ne
s'annule pas dans le demi-plan $Re(s) > \frac{1}{2}$. La partie A rassemble les préliminaires : la fonction $\zeta$
sur $]1,+\infty[$, le produit eulérien par les familles sommables (qui donne déjà la non-annulation sur
$Re(s) > 1$), une intégrale de référence et une famille de disques du plan complexe. La partie B
étudie, pour $k \geqslant 2$, la fonction $f_{k}(t) = \frac{1}{k}\lfloor\frac{1}{t}\rfloor-\lfloor\frac{1}{kt}\rfloor$ : sa transformée de Mellin vaut $\frac{1}{s}\bigl(\frac{1}{k} - \frac{1}{k^{s}}\bigr)\zeta(s)$, ce
qui fabrique un zéro de $\zeta$ en chaque $f_{k}$, et un prolongement de $\zeta$ à $Re(s) > 0$ donne $\int_{0}^{1} f_{k} = \frac{lnk}{k}$. La
partie C munit l'espace des fonctions de carré intégrable sur $]0,1]$ d'un produit scalaire, montre que
la famille $(f_{k})_{k\geqslant2}$ est libre, et introduit la distance $d_{n}$ de la fonction constante $1$ à $Vect(f_{2},...,f_{n})$.
La partie D fait la soudure : si $\zeta(s) = 0$ avec $Re(s) > \frac{1}{2}$, l'inégalité de Cauchy-Schwarz force
$d_{n}^{2}\vert s\vert^{2} \geqslant 2Re(s)-1$ ; si $d_{n} \rightarrow 0$, c'est absurde. Le lecteur reconnaîtra le critère de Nyman-Beurling,
dont l'énoncé rappelle qu'il est une forme de l'hypothèse de Riemann.

**Carte stratégique (structure du sujet, non barème).** Les dépendances réelles, à repérer avant
de commencer :
• **A-I** (Q1–Q3) et **A-III** (Q11) sont des questions de cours autonomes ; **A-IV** (Q12–Q14) est un
exercice de géométrie du plan complexe entièrement indépendant du reste, réutilisé seulement en
**Q38**.
• **A-II** (Q4–Q10) est une chaîne : Q6 (sommabilité) $\rightarrow$ Q7 (limite) $\rightarrow$ Q8 (convergence de $\sum_{i}^{-x}p$ )
$\rightarrow$ Q9 $\rightarrow$ Q10. Une erreur en Q6 se propage jusqu'à Q10.
• **B-I** repose sur un unique calcul, celui de Q20 ; Q21 s'en déduit par la même technique appliquée
à $\lfloor1/(kt)\rfloor$. Q16 est la question technique de la partie : tout le reste de B et de C s'appuie sur
l'encadrement qu'elle établit.
• **B-II** (Q22–Q24) est une comparaison série-intégrale classique, indépendante de B-I ; elle sert
uniquement à produire le pôle $\frac{1}{s-1}$ utilisé en Q26 puis en Q38.
• **C-II** (Q30–Q33) est le cœur algébrique : l'astuce est d'évaluer la relation de liaison en $t = 1/\ell$,
ce qui transforme une identité de fonctions en un système triangulaire. Q34–Q36 sont du cours
d'espaces préhilbertiens.
• **D** (Q37–Q38) n'utilise que Q11, Q21 (admise pour $s$ complexe), Q35 et Q14 ; elle est abordable
même si la partie B n'a pas été traitée intégralement.
Deux résultats servent de charnière et méritent d'être encadrés sur la copie même si leur
démonstration a échoué : l'égalité de Q21 et l'estimation $\zeta(s) = \frac{1}{s-1} + O(1)$ de Q24.

**Conventions.** Sauf mention contraire, $x$ désigne la partie réelle de $s$, et $\lfloor\cdot\rfloor$ la partie entière,
caractérisée par $\lfloor u\rfloor \in \mathbb{Z}$ et $\lfloor u\rfloor \leqslant u < \lfloor u\rfloor+1$. Les intégrales sur $]0,1]$ sont des intégrales généralisées
de fonctions continues par morceaux.

## Partie A — Questions préliminaires

**I — La fonction** $\zeta$ **sur l'intervalle** $]1,+\infty[$

**Question 1**

**Stratégie.** La convergence normale sur un intervalle $I$ se teste en calculant $sup_{s\in I} \vert u_{k}(s)\vert$ et en
regardant la nature de la série numérique obtenue. Ici le sup se prend au voisinage de la borne $1$, là
où $1/k^{s}$ est le plus grand.
**Rédaction.** Pour $k \geqslant 1$ fixé, $s \mapsto k^{-s} = e^{-slnk}$ est décroissante sur $\mathbb{R}$ (car $lnk \geqslant 0$), donc

$\Vert u_{k}\Vert_{\infty,]1,+\infty[} = sup \frac{1}{k^{s}} = lim_{+} \frac{1}{k^{s}} = \frac{1}{k}.$
$s>1 s\rightarrow1$

La série $\sum_{k\geqslant1} \frac{1}{k}$ est la série harmonique : elle diverge. Donc $\sum\Vert u_{k}\Vert_{\infty,]1,+\infty[}$ diverge et

la série $\sum_{k\geqslant1}u_{k}$ ne converge pas normalement sur $]1,+\infty[.$

En revanche, pour tout $a > 1$, $\Vert u_{k}\Vert_{\infty,[a,+\infty[} = \frac{1}{k^{a}}$ et $\sum \frac{1}{k^{a}}$ converge (série de Riemann, $a > 1$) : la
convergence est normale sur tout $[a,+\infty[$ avec $a > 1$. $\square$

**Commentaire du correcteur.** La question est une invitation à ne pas confondre convergence
normale sur un intervalle et convergence normale sur tout segment (ou tout $[a,+\infty[$) de cet intervalle.
Deux fautes guettent : répondre « oui » en majorant $1/k^{s}$ par $1/k^{s0}$ pour un $s_{0}$ fixé — ce qui n'est
pas une majoration uniforme sur $]1,+\infty[$ — et oublier que le sup n'a pas à être atteint pour exister.
Il faut conclure par la nature de $\sum1/k$, pas par un vague « la majoration est trop grossière ».

**Question 2**

**Stratégie.** La continuité est une propriété locale : il suffit d'établir la convergence uniforme sur un
voisinage de chaque point de $]1,+\infty[$, ce que la Q1 fournit sous la forme d'une convergence normale
sur $[a,+\infty[$.
**Rédaction.** Soit $s_{0} > 1$. Posons $a = \frac{1+s0}{2}$, de sorte que $1 < a < s_{0}$. Sur $[a,+\infty[$ :
• chaque $u_{k} : s \mapsto k^{-s}$ est continue ;
• $\Vert u_{k}\Vert_{\infty,[a,+\infty[} = k^{-a}$ et $\sum^{-a}k$ converge car $a > 1$, donc $\sum u_{k}$ converge normalement, donc
uniformément, sur $[a,+\infty[$.

D'après le théorème de continuité de la somme d'une série de fonctions (convergence uniforme sur
$[a,+\infty[$ d'une série de fonctions continues), $\zeta$ est continue sur $[a,+\infty[$, donc en $s_{0}$ qui est intérieur
à cet intervalle. Comme $s_{0} > 1$ est quelconque et que la continuité est une propriété locale,

$\zeta$ est continue sur $]1,+\infty[.$

$\square$

**Commentaire du correcteur.** L'erreur classique consiste à invoquer la convergence uniforme
sur $]1,+\infty[$ — que la Q1 vient précisément de mettre en défaut sous sa forme normale — au lieu de
localiser. Il faut écrire explicitement le $a$ choisi et dire pourquoi la continuité en un point ne dépend
que d'un voisinage de ce point.

**Question 3**

**Stratégie.** Tous les termes sont strictement positifs et le premier vaut $1$ : la minoration par une
somme partielle suffit.

**Rédaction.** Soit $s > 1$. Pour tout $k \geqslant 1$, $\frac{1}{k^{s}} > 0$. La série $\sum^{-s}k$ converge (Riemann, $s > 1$) et
ses sommes partielles croissent, donc sa somme majore toute somme partielle :

$\zeta(s) = \sum_{k=1}^{+\infty} \frac{1}{k^{s}} \geqslant \frac{1}{1^{s}} = 1.$

Ainsi $\zeta(s) \geqslant 1 > 0$ pour tout $s > 1$ : $\zeta$ ne s'annule pas sur $]1,+\infty[$ et y est strictement positive.
$\square$

**Commentaire du correcteur.** Question de trois lignes ; l'unique piège serait d'affirmer $\zeta(s) >$
$0$ « car c'est une somme de termes positifs » sans exhiber la minoration stricte : une somme de
termes positifs peut valoir $0$ si tous sont nuls. Le premier terme, égal à $1$, règle la question.

**II — Cas de la variable complexe**

**Question 4**

**Stratégie.** On revient à la définition $t^{s} = e^{slnt}$ et à la propriété $\vert e^{z}\vert = e^{Re(z)}$ de l'exponentielle
complexe.
**Rédaction.** Soit $t > 0$ et $s = x + iy$ avec $x = Re(s)$, $y = Im(s)$. Comme $lnt \in \mathbb{R}$,

$slnt = xlnt + iy lnt, Re(slnt) = xlnt.$

Or pour tout $z \in \mathbb{C}$, $\vert e^{z}\vert = e^{Re(z)}$. Donc

$\vert t^{s}\vert = e^{xlnt} = t^{Re(s)}$

et ce module ne dépend pas de $Im(s)$ : le facteur $e^{iy lnt}$ est de module $1$. $\square$

**Commentaire du correcteur.** L'énoncé demande le module « à l'aide de $t$ et du couple
$(Re(s),Im(s))$ » : la réponse attendue est bien $t^{Re(s)}$, et il faut dire que $Im(s)$ n'intervient pas —
c'est le point qui sera utilisé partout ensuite. Écrire $\vert t^{s}\vert = t^{\vert s\vert}$ ou $\vert t^{s}\vert = \vert t\vert^{s}$ est une faute de fond.

**Question 5**

**Stratégie.** L'absolue convergence se ramène à une série de Riemann via la Q4.
**Rédaction.** Soit $s$ tel que $x = Re(s) > 1$. Pour $k \geqslant 1$, $k > 0$ et, d'après la Q4, $\vert k^{s}\vert = k^{x}$, d'où

$\vert\frac{1}{k^{s}}\vert = \frac{1}{k^{x}}.$

La série $\sum_{k\geqslant1} k^{-x}$ est une série de Riemann d'exposant $x > 1$ : elle converge. Donc
$\sum_{k\geqslant1} \frac{1}{k^{s}}$ converge absolument , et en particulier converge, puisque $\mathbb{C}$ est complet (toute série

absolument convergente de nombres complexes converge). $\square$

**Commentaire du correcteur.** Rien de subtil, à condition de citer la Q4 pour le module :
c'est le seul endroit où l'on quitte le réel. Ne pas oublier la phrase « absolument convergente $\Rightarrow$
convergente », qui légitime la notation $\zeta(s)$ introduite juste après.

**Question 6**

**Stratégie.** La famille est un produit de $n$ familles géométriques. On vérifie que chacune est
sommable (raison de module $< 1$) et on applique le théorème sur le produit d'un nombre fini

de familles sommables, qui donne à la fois la sommabilité et la valeur de la somme comme produit
des sommes.
**Rédaction.** Fixons $n \geqslant 1$ et $s$ avec $x = Re(s) > 1$. Pour $a,b > 0$, $e^{sln(ab)} = e^{slna}e^{slnb}$, donc
$(ab)^{s} = a^{s}b^{s}$ ; de même $(p^{m})^{s} = e^{smlnp} = (p^{s})^{m}$. Par conséquent, en posant $q_{i} = p_{i}^{-s}$,

$n$
$\frac{1}{(p^{m1} \cdot\cdot\cdot p^{mn})^{s}} = \prod_{i}^{m}q i$ pour tout $(m_{1},...,m_{n}) \in \mathbb{N}^{n}.$

$1 n i=1$

D'après la Q4, $\vert q_{i}\vert = p_{i}^{-x}$, et $p_{i} \geqslant 2$, $x > 1 > 0$ donnent $0 < \vert q_{i}\vert = p_{i}^{-x} \leqslant 2^{-x} < 1$. La famille
géométrique $(q_{i}^{m})_{m\in\mathbb{N}}$ est donc sommable, de somme

$\sum_{m\in\mathbb{N}}^{m}q_{i} = \frac{1}{1 - q_{i}} = \frac{1}{1 -}$ car $\sum_{m} \vert q_{i}\vert = \frac{1}{1-p^{-x}} < +\infty .$
$\Bigl( m \Bigr)$
$\frac{1}{p_{i}^{s}} i$

Le théorème sur le produit d'un nombre fini de familles sommables (extension du cas de deux familles,
au programme) s'applique : la famille $\bigl(\prod_{i=1}^{n} q_{i}^{m_{i}}\bigr)_{(m1,...,mn)\in\mathbb{N}^{n}}$ est sommable et

$S_{n}(s) = \sum_{(m1,...,mn)\in\mathbb{N}^{n}} \frac{1}{(p^{m1} \cdot\cdot\cdot p^{mn})^{s}} = \prod_{i=1 m\in\mathbb{N}}^{n}\sum^{m}q_{i} = \prod_{i=1}^{n} \frac{1}{1 -} .$
$1 n \frac{1}{p_{i}^{s}}$

$\square$

**Commentaire du correcteur.** Trois points sont attendus et sont trois occasions de perdre la
question : (i) la factorisation du terme général en produit, qui utilise $(p^{m})^{s} = (p^{s})^{m}$ et n'est pas
une évidence typographique ; (ii) la vérification $\vert p_{i}^{-s}\vert < 1$, qui exige $x > 0$ et seulement cela —
mais qui doit être écrite, sans quoi la série géométrique n'a pas de somme ; (iii) le nom du théorème
employé. Se contenter d'un « on développe le produit » sans invoquer la sommabilité laisserait la
manipulation d'une famille infinie non justifiée.

**Question 7**

**Stratégie.** Le théorème fondamental de l'arithmétique identifie l'ensemble d'indices $\mathbb{N}^{n}$ à $\mathbb{N}_{n}$ ; la
somme $S_{n}(s)$ devient alors une somme partielle « en vrac » de la famille sommable $(1/k^{s})_{k\geqslant1}$, et le
reste se majore par une queue de série convergente puisque tout entier absent de $\mathbb{N}_{n}$ dépasse $p_{n}$.

**Rédaction.** (a) Réindexation. D'après le théorème fondamental de l'arithmétique (existence et
unicité de la décomposition en facteurs premiers), l'application

$\varphi : (m_{1},...,m_{n}) \in \mathbb{N}^{n} \mapstochar-\rightarrow p_{1}^{m1} \cdot\cdot\cdot p_{n}^{mn}$

est une bijection de $\mathbb{N}^{n}$ sur $\mathbb{N}_{n}$. La somme d'une famille sommable ne dépendant pas de l'indexation,
la Q6 donne : la famille $\bigl(\frac{1}{k^{s}}\bigr)_{k\in\mathbb{N}n}$ est sommable et

$S_{n}(s) = \sum_{k\in\mathbb{N}n} \frac{1}{k^{s}}.$

(b) Passage à la limite. La famille $\bigl(\frac{1}{k^{s}}\bigr)_{k\in\mathbb{N}^{\ast}}$ est sommable (Q5 : $\sum\vert k^{-s}\vert = \sum^{-x}k < +\infty$).
Comme $\mathbb{N}^{\ast}$ est réunion disjointe de $\mathbb{N}_{n}$ et de son complémentaire, le théorème de sommation par
paquets donne

$\zeta(s) - S_{n}(s) = \sum_{k\in\mathbb{N}^{\ast}\backslash\mathbb{N}n} \frac{1}{k^{s}},$ d'où $\vert\zeta(s) - S_{n}(s)\vert \leqslant \sum_{k\in\mathbb{N}^{\ast}\backslash\mathbb{N}n} \frac{1}{k^{x}}.$

Si $k \leqslant p_{n}$, tous les facteurs premiers de $k$ sont $\leqslant k \leqslant p_{n}$, donc appartiennent à $\{p_{1},...,p_{n}\}$ et
$k \in \mathbb{N}_{n}$ (c'est aussi vrai pour $k = 1$, produit vide). Par contraposée, $k \in/ \mathbb{N}_{n} \Rightarrow k > p_{n}$, donc

$\vert\zeta(s) - S_{n}(s)\vert \leqslant \sum_{k>pn} \frac{1}{k^{x}}.$

Le membre de droite est le reste d'ordre $\lfloor p_{n}\rfloor$ d'une série convergente, et $p_{n} \rightarrow +\infty$ : il tend vers $0$.
Finalement
$n_{\rightarrow}lim_{+\infty}S_{n}(s) = \zeta(s) .$

$\square$

**Commentaire du correcteur.** C'est la formule du produit eulérien ; la difficulté n'est pas
le calcul mais la justification du passage à la limite. Deux écueils : majorer le reste par $\sum_{k\geqslant n} k^{-x}$
(faux : l'indice de coupure est $p_{n}$, pas $n$ — ici l'erreur est sans conséquence puisque $p_{n} \geqslant n$, mais elle
traduit une confusion entre les deux indexations), et oublier de dire pourquoi tout $k \leqslant p_{n}$ appartient
à $\mathbb{N}_{n}$, qui est le seul argument arithmétique de la question.

**Question 8**

**Stratégie.** On travaille avec $s = x$ réel $> 1$. La suite $(S_{n}(x))$ converge vers $\zeta(x) > 0$ ; en passant
au logarithme, on transforme le produit en une série à termes positifs convergente, puis on compare
$-ln(1 - u)$ à $u$.
**Rédaction.** D'après la Q6 appliquée à $s = x$ réel, $S_{n}(x) = \prod_{i=1}^{n}(1 - p_{i}^{-x})^{-1} > 0$, et d'après la
Q7, $S_{n}(x) \rightarrow \zeta(x)$, avec $\zeta(x) \geqslant 1 > 0$ (Q3). La fonction $ln$ étant continue en $\zeta(x) > 0$,

$lnS_{n}(x) -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow ln\zeta(x) \in \mathbb{R}.$

Or, le logarithme transformant le produit fini en somme,

$lnS_{n}(x) = \sum_{i=1}^{n}-ln 1 - \frac{1}{p^{x}} .$
$\Bigl( \Bigr)$
$i$

Posons $u_{i} = p_{i}^{-x} \in]0,1[$. Alors $-ln(1-u_{i}) > 0$ : $lnS_{n}(x)$ est la somme partielle d'une série à termes
positifs, et cette suite de sommes partielles converge. Donc la série $\sum_{i} -ln(1 - u_{i})$ converge.
Enfin, pour $u \in [0,1[$, la fonction $\psi(u) = -ln(1 - u) - u$ vérifie $\psi(0) = 0$ et $\psi^{\prime}(u) = \frac{1}{1-u} - 1 =$
$\frac{u}{1-u} \geqslant 0$, donc $\psi \geqslant 0$ :
$0 \leqslant u \leqslant -ln(1 - u_{i}).$
Par comparaison de séries à termes positifs, $\sum_{i}^{i} u_{i}$ converge :

la série $\sum_{i\geqslant1 i}\frac{1}{p^{x}}$ converge (pour $x > 1).$

$\square$

**Commentaire du correcteur.** Le point délicat est de ne pas écrire « $ln$ d'un produit infini
» avant d'avoir un produit fini : on prend le logarithme de $S_{n}(x)$, qui est un produit fini, puis on
passe à la limite. L'inégalité $u \leqslant -ln(1-u)$ doit être démontrée (étude de fonction ou concavité de
$ln$), pas assénée. Signalons que le résultat est spécifique à $x > 1$ : pour $x = 1$, $\sum1/p_{i}$ diverge.

**Question 9**

**Stratégie.** Comme l'indique l'énoncé, on passe au logarithme : $lna_{n}$ est la somme partielle d'une
série à termes de signe constant, dominée par $\sum_{i}^{-x}p$ , convergente d'après la Q8. La limite de $a_{n}$
s'obtient par continuité de $exp$ et est strictement positive car $lna_{n}$ converge dans $\mathbb{R}$.
$x$
**Rédaction.** Pour tout $i$, $\frac{p_{i}}{p_{i}^{x}+1} = \frac{1}{1+p^{-x}} \in]0,1[$, donc $a_{n} > 0$ et
$i$
$lna_{n} = -\sum_{i=1}^{n}ln\bigl(1 + p_{i}^{-x}\bigr).$

Pour $u \geqslant 0$ on a $0 \leqslant ln(1 + u) \leqslant u$ (concavité de $ln$, ou étude de $u \mapsto u - ln(1 + u)$ dont la dérivée
$\frac{u}{1+u}$ est positive). Donc
$0 \leqslant ln\bigl(1 + p_{i}^{-x}\bigr) \leqslant \frac{1}{p^{x}},$

$i$
et la série $\sum_{i} p_{i}^{-x}$ converge (Q8) : par comparaison de séries à termes positifs, $\sum_{i} ln(1 + p_{i}^{-x})$
converge. Notons $L = \sum_{i=1}^{+\infty} ln(1 + p_{i}^{-x}) \in \mathbb{R}^{+}$. Alors $lna_{n} \rightarrow -L$, et par continuité de
l'exponentielle,
$a_{n} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \ell = e^{-L} > 0 .$

$\square$

**Commentaire du correcteur.** La conclusion « la limite est strictement positive » est le point
noté : elle vient de ce que $lna_{n}$ converge vers un réel fini $-L$, donc que $a_{n}$ ne tend pas vers $0$.
Une suite décroissante de réels $> 0$ peut très bien tendre vers $0$ — la décroissance seule ne prouve
rien. Noter aussi que $(a_{n})$ est décroissante et minorée par $0$ : cela donne la convergence, mais pas
la stricte positivité de la limite.

**Question 10**

**Stratégie.** On minore $\vert S_{n}(s)\vert$ facteur par facteur, en majorant chaque $\vert1 - p_{i}^{-s}\vert$ par l'inégalité
triangulaire, ce qui fait exactement apparaître $a_{n}$. La Q7 permet ensuite de passer à la limite.
**Rédaction.** Soit $n \geqslant 1$. Pour chaque $i$, $\vert p_{i}^{-s}\vert = p_{i}^{-x} < 1$ (Q4, $x > 1$), donc $1 - p_{i}^{-s} /= 0$ et

$-s -s x$
$\vert1 - p_{i} \vert \leqslant 1 + \vert p_{i} \vert = 1 + \frac{1}{p^{x}} = \frac{p_{i} + 1}{p^{x}}.$

$i i$
En passant aux inverses (quantités $> 0$) et en multipliant ces $n$ inégalités :

$\vert S_{n}(s)\vert = \prod_{i=1}^{n} \frac{1}{\vert1 - p^{-s}\vert} \geqslant \prod_{i=1 i}^{n}\frac{p_{i}}{p^{x} + 1} = a_{n}.$
$x$

$i$

D'après la Q7, $S_{n}(s) \rightarrow \zeta(s)$, donc $\vert S_{n}(s)\vert \rightarrow \vert\zeta(s)\vert$ (continuité du module) ; d'après la Q9, $a_{n} \rightarrow$
$\ell > 0$. Le passage à la limite dans l'inégalité large donne

$\vert\zeta(s)\vert \geqslant \ell > 0,$ donc $\zeta(s) /= 0$ pour tout $s$ tel que $Re(s) > 1.$

$\square$

**Commentaire du correcteur.** La démonstration entière repose sur une inégalité triangulaire
prise dans le bon sens : c'est $\vert1 - z\vert \leqslant 1 + \vert z\vert$ qu'il faut, et non $\vert1 - z\vert \geqslant 1 - \vert z\vert$. Il faut aussi
justifier que les facteurs ne s'annulent pas avant de passer aux inverses. Enfin, la stricte positivité de
$\ell$ (Q9) est indispensable : une minoration par une suite tendant vers $0$ ne conclurait rien. C'est ici
la première non-annulation obtenue ; toute la suite du problème cherche à la faire descendre jusqu'à
$Re(s) > \frac{1}{2}$.

**III — Un calcul d'intégrale**

**Question 11**

**Stratégie.** La Q4 ramène tout à une intégrale de Riemann réelle en $0$.
**Rédaction.** Soit $s$ avec $x = Re(s) > \frac{1}{2}$. La fonction $t \mapsto t^{2(s-1)}$ est continue sur $]0,1]$ et, d'après
la Q4 appliquée à l'exposant $2(s - 1)$, dont la partie réelle est $2(x - 1)$ :

$\vert t^{2(s-1)}\vert = t^{2(x-1)}.$

L'intégrale $\int_{0}^{1} t^{2(x-1)}dt$ est une intégrale de Riemann en $0$ d'exposant $\alpha = 2 - 2x$ ; elle converge si
et seulement si $2 - 2x < 1$, c'est-à-dire $x > \frac{1}{2}$, ce qui est notre hypothèse. Donc $t \mapsto t^{2(s-1)}$ est
intégrable sur $]0,1]$.
De plus, toujours par la Q4, $\vert t^{s-1}\vert = t^{x-1}$, donc $\vert t^{s-1}\vert^{2} = t^{2(x-1)}$ et

$s_{-1} 2 2_{x-2} \bigl[ \bigr]^{1}$
$\int_{0}^{1}\vert t \vert dt = \int_{0}^{1} t dt = lim_{+} \frac{t^{2x-1}}{2x - 1} = \frac{1}{2x - 1} ($ car $2x - 1 > 0).$

$\epsilon\rightarrow0$
$\frac{\epsilon}{1}$

$\int_{0} \vert t^{s-1}\vert^{2}dt = \frac{1}{2Re(s) - 1}$

$\square$

**Commentaire du correcteur.** Deux quantités distinctes coexistent dans l'énoncé : $t^{2(s-1)}$
(complexe) et $\vert t^{s-1}\vert^{2}$ (réel positif). Elles ont même module, ce qui est exactement ce qui rend la
question cohérente, mais il faut le dire. Le calcul du seuil $x > \frac{1}{2}$ est l'origine de tout le sujet : c'est
lui qui fait apparaître la droite critique $Re(s) = \frac{1}{2}$.

**IV — Une étude géométrique**

**Question 12**

**Stratégie.** On écrit $s = X + iY$ et on met l'inégalité sous forme canonique en complétant le carré
en $X$ : on reconnaît alors l'extérieur d'un disque.
**Rédaction.** Soit $d \in]0,1[$ et $s = X +iY$ avec $(X,Y ) \in \mathbb{R}^{2}$. Alors $\vert s\vert^{2} = X^{2} +Y^{2}$ et $Re(s) = X$,
donc
$s \in \Delta_{d} \Leftarrow\Rightarrow d^{2}(X^{2} + Y^{2}) \geqslant 2X - 1 \Leftarrow\Rightarrow X^{2} + Y^{2} - \frac{2}{d^{2}}X + \frac{1}{d^{2}} \geqslant 0$

(on a divisé par $d^{2} > 0$). En complétant le carré :

$X - \frac{1}{d^{2}} + Y \geqslant \frac{1}{d^{4}} - \frac{1}{d^{2}} = \frac{1 - d^{2}}{d^{4}}.$
$\Bigl( \Bigr)^{2} 2$

Comme $0 < d < 1$, on a $1 - d^{2} > 0$ ; posons
$\sqrt{1 - d^{2}}$
$O_{d} = \frac{1}{d^{2}} ($ point de l'axe réel$), R_{d} = 2 > 0.$
$d$
La condition s'écrit $O M \geqslant R$ où $M$ est le point d'affixe $s$. Donc
$\frac{d d}{\Bigl\{ \Bigr\}}\sqrt{1-d^{2}}$

$\Delta_{d} = \mathbb{C} \backslash \mathcal{D}_{d}$ où $\mathcal{D}_{d} = s \in \mathbb{C} : \vert s - \frac{1}{d^{2}}\vert < d_{2}$

$\sqrt{1-d^{2}}$
est le disque ouvert de centre $O_{d}$ d'affixe $\frac{1}{d^{2}}$ et de rayon $R_{d} = d_{2}$ . $\square$

**Commentaire du correcteur.** L'inégalité de l'énoncé est large : le cercle $O_{d}M = R_{d}$
appartient à $\Delta_{d}$, donc le disque retiré est ouvert. Confondre disque ouvert et disque fermé ne change
pas la réponse à la Q14 mais constitue une imprécision inutile. Vérifier au passage la positivité de
$1 - d^{2}$, qui exige $d < 1$ : c'est elle qui donne un rayon réel.

**Question 13**

**Stratégie.** On reconnaît $g(d) = O_{d} - R_{d}$, l'abscisse du point le plus à gauche de $\mathcal{D}_{d}$. La quantité
conjuguée simplifie radicalement l'expression, et la monotonie devient lisible sans calcul de dérivée.
**Rédaction.** Pour $d \in]0,1[$,
$\sqrt{1 - d^{2}} \sqrt{1 - d^{2}}\surd$
$g(d) = \frac{1 -}{d^{2}} = \frac{\bigl(1 - 1 - d^{2}\bigr)\bigl(1 + \bigr)}{d^{2}\bigl(1 + \bigr)}\sqrt{1 - d^{2}} = \frac{1 - (1 2}{d^{2}\bigl(1 + \bigr)}\sqrt{1 +}_{\frac{- d )}{1 - d^{2}}}= \surd_{\frac{1}{1 - d^{2}}}.$

$\sqrt{1 - d^{2}} 2 2$
Posons $\varphi(d) =$ . Sur $]0,1[$ : $d \mapsto d$ est strictement croissante, donc $d \mapsto 1 - d$ est
$\surd$
strictement décroissante à valeurs dans $]0,1[$, et étant strictement croissante, $\varphi$ est strictement
décroissante de $]0,1[$ dans $]0,1[$, avec

$lim_{+} \varphi(d) = 1, lim_{-} \varphi(d) = 0.$
$d\rightarrow0 d\rightarrow1$

Donc $g = \frac{1}{1+\varphi}$ est continue et strictement croissante sur $]0,1[$, avec

$lim_{+} g(d) = \frac{1}{2}, lim_{-} g(d) = 1.$
$d\rightarrow0 d\rightarrow1$

Une fonction continue et strictement croissante sur un intervalle réalise une bijection de cet intervalle
sur l'intervalle de ses limites (théorème de la bijection). D'où

$g\bigl(]0,1[\bigr) = \Bigr]\frac{1}{2}, 1\Bigl[ .$

$\sqrt{1-d^{2}} \square$

**Commentaire du correcteur.** La forme brute $\frac{1-}{d^{2}}$ se dérive sans difficulté, mais le calcul
est laid et masque le comportement en $0$, où l'expression est indéterminée ( $\frac{0}{0}$). Multiplier par
la quantité conjuguée est le geste attendu : il lève l'indétermination et donne la monotonie sans
dérivation. L'image est un intervalle ouvert : $\frac{1}{2}$ et $1$ ne sont pas atteints, puisque $0$ et $1$ ne sont pas
dans l'intervalle de départ. Interprétation utile pour la suite : $g(d) = O_{d} -R_{d}$ est l'abscisse du bord
gauche de $\mathcal{D}_{d}$, qui balaie $]\frac{1}{2},1[$ quand $d$ parcourt $]0,1[$.

**Question 14**

**Stratégie.** La condition définissant $\Delta_{d}$ est linéaire en $d^{2}$ : en faisant tendre $d$ vers $0$ on obtient une
condition nécessaire, et la réciproque est immédiate.
**Rédaction.** Notons $\mathcal{H} = \{s \in \mathbb{C} : Re(s) \leqslant \frac{1}{2}\}$.
$\bullet \mathcal{H} \subset \bigcap_{d} \Delta_{d}$. Si $Re(s) \leqslant \frac{1}{2}$, alors $2Re(s) - 1 \leqslant 0 \leqslant d^{2}\vert s\vert^{2}$ pour tout $d \in]0,1[$, donc $s \in \Delta_{d}$
pour tout $d$.
$\bullet \bigcap_{d} \Delta_{d} \subset \mathcal{H}$. Soit $s \in \bigcap_{d\in]0,1[} \Delta_{d}$. Pour tout $d \in]0,1[$, $2Re(s) - 1 \leqslant d^{2}\vert s\vert^{2}$. Le membre de
droite tend vers $0$ lorsque $d \rightarrow 0^{+}$ ( $\vert s\vert$ est fixé), et le membre de gauche est constant : par passage
à la limite dans une inégalité large, $2Re(s) - 1 \leqslant 0$, soit $Re(s) \leqslant \frac{1}{2}$.

Par double inclusion,
$\Bigl\{ \Bigr\}$
$\bigcap_{d\in]0,1[}\Delta_{d} = s \in \mathbb{C} : Re(s) \leqslant \frac{1}{2}$

c'est-à-dire le demi-plan fermé situé à gauche de la droite critique $Re(s) = \frac{1}{2}$. De façon équivalente,
la réunion des disques $\mathcal{D}_{d}$ est le demi-plan ouvert $Re(s) > \frac{1}{2}$. $\square$

$Im(s)$
$d = 0,75$
$\bigcap_{d} \Delta d$
$d = 0,85$

$d = 0,95$

$Re(s)$

$g(d)$

$Od = \frac{1}{d^{2}}$

$Re(s) = \frac{1}{2}$

Figure 1: Les disques $\mathcal{D}_{d}$ (Q12) pour trois valeurs de $d$. Leur bord gauche a pour abscisse $g(d)$, qui
décrit $]\frac{1}{2},1[$ quand $d$ parcourt $]0,1[$ (Q13) ; quand $d \rightarrow 0^{+}$, centre et rayon divergent et les disques
envahissent tout le demi-plan $Re(s) > \frac{1}{2}$. L'intersection des complémentaires $\Delta_{d}$ est le demi-plan
fermé grisé $Re(s) \leqslant \frac{1}{2}$ (Q14).

**Commentaire du correcteur.** L'inclusion facile est celle qu'on oublie : une égalité d'ensembles
se démontre par double inclusion, et le sens « $Re(s) \leqslant \frac{1}{2} \Rightarrow s \in \Delta_{d}$ » tient en une ligne. Pour l'autre
sens, on ne fait pas « $d = 0$ » — $0 \in/ ]0,1[$ — mais on passe à la limite dans une inégalité large, ce
qui préserve le sens large. Le point $s = 0$ n'est pas un cas particulier ( $\vert s\vert = 0$ y donne $-1 \leqslant 0$).
## Partie B — Étude analytique

**I — Transformée de Mellin des fonctions** $f_{k}$

**Question 15**

**Stratégie.** Application directe de la définition ; le seul point à surveiller est le cas $i = k$, où la
seconde partie entière cesse d'être nulle.
**Rédaction.** Soit $k \geqslant 2$ et $i \in \{1,...,k\}$ ; posons $t = \frac{1}{i} \in]0,1]$. Alors $\frac{1}{t} = i$ est entier, donc
$\lfloor\frac{1}{t}\rfloor = i$, et $\frac{1}{kt} = \frac{i}{k}$.
• Si $1 \leqslant i \leqslant k - 1$ : $0 < \frac{i}{k} < 1$ donc $\lfloor\frac{i}{k}\rfloor = 0$ et $f_{k}\bigl(\frac{1}{i}\bigr) = \frac{i}{k}$.
• Si $i = k$ : $\frac{i}{k} = 1$ donc $\lfloor\frac{i}{k}\rfloor = 1$ et $f \bigl(\frac{1}{k}\bigr) = \frac{k}{k} - 1 = 0$.
$\frac{k}{\Bigl( \Bigr) \Bigl( \Bigr)}$
$f_{k} \frac{1}{i} = \frac{i}{k} (1 \leqslant i \leqslant k - 1), f_{k} \frac{1}{k} = 0.$

$\square$

**Commentaire du correcteur.** Le cas $i = k$ est le seul piège, et il est décisif : c'est lui qui
empêchera l'image de $f_{k}$ de contenir $1$ et qui donnera le $0$ de l'ensemble des valeurs en Q17. Traiter
« $i$ entre $1$ et $k$ » d'un seul bloc conduit à la réponse fausse $f_{k}(1/i) = i/k$ pour tout $i$.

**Question 16**

**Stratégie.** On suit l'indication : on part de l'encadrement définissant $\lfloor\frac{1}{kt}\rfloor$, on le multiplie par $k$
pour encadrer $\frac{1}{t}$ par deux entiers, puis on transfère cet encadrement à $\lfloor\frac{1}{t}\rfloor$ en utilisant que la partie

entière est le plus grand entier inférieur ou égal.
**Rédaction.** Soit $t \in]0,1]$ et $m = \bigl\lfloor\frac{1}{kt}\bigr\rfloor \in \mathbb{N}$. Par définition de la partie entière,

$m \leqslant \frac{1}{kt} < m + 1.$

En multipliant par $k > 0$ :
$km \leqslant \frac{1}{t} < k(m + 1) = km + k.$ ( $\ast$)

$\bullet$ **Minoration.** $km$ est un entier vérifiant $km \leqslant \frac{1}{t}$. Si l'on avait $km > \lfloor\frac{1}{t}\rfloor$, alors $km \geqslant \lfloor\frac{1}{t}\rfloor+1 > \frac{1}{t}$
(les deux membres étant entiers), ce qui contredirait $(\ast)$. Donc $km \leqslant \lfloor\frac{1}{t}\rfloor$.
$\bullet$ **Majoration.** $\lfloor\frac{1}{t}\rfloor \leqslant \frac{1}{t} < km + k$ d'après $(\ast)$ ; comme $\lfloor\frac{1}{t}\rfloor$ et $km + k$ sont entiers, l'inégalité
stricte donne $\lfloor\frac{1}{t}\rfloor \leqslant km + k - 1$.
En rassemblant : $0 \leqslant \lfloor\frac{1}{t}\rfloor - km \leqslant k - 1$, puis en divisant par $k > 0$ :

$0 \leqslant \frac{1}{k} \frac{1}{t} - m \leqslant \frac{k - 1}{k},$ soit $0 \leqslant f_{k}(t) \leqslant \frac{k - 1}{k}$ pour tout $t \in]0,1].$
$\Bigl\lfloor \Bigr\rfloor$

$\square$

**Commentaire du correcteur.** Toute la question tient dans l'argument « deux entiers, une
inégalité stricte, donc un écart d'au moins $1$ » : c'est ce passage du réel à l'entier qui fait gagner
le $-1$ de la borne $\frac{k-1}{k}$. Une majoration directe du type $\lfloor u\rfloor \leqslant u$ donnerait $f_{k}(t) \leqslant \frac{1}{kt} - \lfloor\frac{1}{kt}\rfloor < 1$,
donc une borne moins fine, insuffisante pour Q17. À noter : l'encadrement est **uniforme** en $t$, ce qui
servira de domination en Q25 et de bornitude en Q18 et Q37.

**Question 17**

**Stratégie.** La Q16 borne $f_{k}$ ; il reste à observer que $kf_{k}(t)$ est un entier, ce qui discrétise l'ensemble
des valeurs, puis à invoquer la Q15 pour montrer que toutes ces valeurs sont effectivement atteintes.
**Rédaction.** Pour $t \in]0,1]$,
$k f_{k}(t) = \frac{1}{t} - k \frac{1}{kt} \in \mathbb{Z},$
$\Bigl\lfloor \Bigr\rfloor \Bigl\lfloor \Bigr\rfloor$

et la Q16 donne $0 \leqslant kf_{k}(t) \leqslant k - 1$. Donc $kf_{k}(t) \in \{0,1,...,k - 1\}$ :

$f_{k}\bigl(]0,1]\bigr) \subset \Bigl\{\frac{j}{k} : j \in \{0,1,...,k - 1\}\Bigr\}.$

Réciproquement, d'après la Q15, pour $1 \leqslant i \leqslant k - 1$ le réel $\frac{1}{i}$ appartient à $]0,1]$ et $f_{k}(\frac{1}{i}) = \frac{i}{k}$ ; et
$f_{k}(\frac{1}{k}) = 0$. Toutes les valeurs $\frac{j}{k}$, $0 \leqslant j \leqslant k - 1$, sont donc atteintes. Par double inclusion,

$f_{k}\bigl(]0,1]\bigr) = \Bigl\{0, \frac{1}{k}, \frac{2}{k}, ..., \frac{k - 1}{k}\Bigr\}.$

$\square$

**Commentaire du correcteur.** L'ensemble des valeurs est un ensemble : il se détermine par
double inclusion, l'inclusion « toutes ces valeurs sont atteintes » étant celle qu'on oublie. L'argument
d'intégrité ( $kf_{k}(t) \in \mathbb{Z}$) est indispensable : sans lui, la Q16 ne donne qu'un intervalle. Conséquence
à retenir : $f_{k}$ est **bornée** et ne prend qu'un nombre fini de valeurs — c'est une fonction en escalier,
ce qui est le point de départ de la Q18.

**Question 18**

**Stratégie.** On montre que $f_{k}$ est constante sur chaque intervalle $]\frac{1}{m+1}, \frac{1}{m}]$ : c'est une fonction
en escalier sur tout segment $[a,1]$, donc continue par morceaux ; l'intégrabilité découle alors de la
bornitude (Q16) sur un intervalle borné.
**Rédaction.** Lemme des paliers. Soit $m \in \mathbb{N}^{\ast}$. Pour tout $t \in]\frac{1}{m+1}, \frac{1}{m}]$, on a $f_{k}(t) = \frac{m}{k} - \lfloor\frac{m}{k}\rfloor$ ;
en particulier $f_{k}$ est constante sur cet intervalle.
Preuve. $t \in]\frac{1}{m+1}, \frac{1}{m}] \Leftarrow\Rightarrow m \leqslant \frac{1}{t} < m + 1 \Leftarrow\Rightarrow \lfloor\frac{1}{t}\rfloor = m$. Effectuons la division euclidienne
$m = kq + r$ avec $q = \lfloor\frac{m}{k}\rfloor$ et $0 \leqslant r \leqslant k - 1$. De $m \leqslant \frac{1}{t} < m + 1$ on tire $\frac{m}{k} \leqslant \frac{1}{kt} < \frac{m+1}{k}$, donc

$q \leqslant \frac{m}{k} \leqslant \frac{1}{kt}$ et $\frac{1}{kt} < \frac{m + 1}{k} = q + \frac{r + 1}{k} \leqslant q + 1$

(car $r + 1 \leqslant k$). Ainsi $q \leqslant \frac{1}{kt} < q + 1$ avec $q$ entier, donc $\lfloor\frac{1}{kt}\rfloor = q = \lfloor\frac{m}{k}\rfloor$ et $f_{k}(t) = \frac{m}{k} - \lfloor\frac{m}{k}\rfloor$. $\diamond$
Continuité par morceaux. Soit $a \in]0,1]$. Les intervalles $]\frac{1}{m+1}, \frac{1}{m}]$ pour $1 \leqslant m \leqslant \lfloor\frac{1}{a}\rfloor$ recouvrent
$[a,1]$, et ils sont en nombre fini. Sur $[a,1]$, $f_{k}$ est donc une fonction en escalier (constante sur chaque
morceau d'une subdivision finie), en particulier continue par morceaux. Comme cela vaut pour tout
segment $[a,1] \subset]0,1]$, $f_{k}$ est continue par morceaux sur $]0,1]$.
Intégrabilité. D'après la Q16, $\vert f_{k}\vert \leqslant \frac{k-1}{k}$ sur $]0,1]$, et la fonction constante $\frac{k-1}{k}$ est intégrable sur
l'intervalle borné $]0,1]$ (d'intégrale $\frac{k-1}{k}$). Par comparaison, $\int_{0}^{1} \vert f_{k}\vert$ converge :

$f_{k}$ est continue par morceaux et intégrable sur $]0,1],$ avec $\int_{0}^{1} \vert f_{k}\vert \leqslant \frac{k-1}{k} .$

$\square$

**Commentaire du correcteur.** Sur $]0,1]$, « continue par morceaux » signifie « continue par
morceaux sur tout segment inclus dans $]0,1]$ » : $f_{k}$ possède une infinité de points de discontinuité
(les $\frac{1}{m}$), ce qui est licite tant qu'ils ne s'accumulent qu'en $0$, borne exclue. Affirmer qu'une fonction
ayant une infinité de discontinuités n'est pas continue par morceaux est la faute à éviter. Le lemme
des paliers, démontré ici une fois pour toutes, resservira aux Q30, Q31 et Q33 : il vaut la peine
d'être isolé.

$f_{3}(t)$
$23$

$1_{3} \cdot\cdot\cdot$

$1_{5} 1_{4} 1_{3} 1_{2} 1 t$

Figure 2: La fonction $f_{3}$ sur $]0,1]$ : elle est constante sur chaque palier $]\frac{1}{m+1}, \frac{1}{m}]$, de valeur $\frac{m}{3} -\lfloor\frac{m}{3}\rfloor$,
et ne prend que les valeurs $0, \frac{1}{3}, \frac{2}{3}$ (Q17). Les paliers s'accumulent en $0$ ; sur tout segment $[a,1]$ ils
sont en nombre fini (Q18).

**Question 19**

**Stratégie.** La fonction est positive et majorée par $\frac{1}{kt} t^{s-1} = \frac{1}{k}t^{s-2}$, dont l'intégrale converge en $0$
dès que $s > 1$ : c'est une comparaison de fonctions positives.
**Rédaction.** Soit $k \in \mathbb{N}^{\ast}$ et $s > 1$ réel. Posons $\phi(t) = \lfloor\frac{1}{kt}\rfloor t^{s-1}$ sur $]0,1]$.

Continuité par morceaux. Par le lemme des paliers (Q18, sa démonstration s'applique telle quelle
et donne $\lfloor\frac{1}{kt}\rfloor = \lfloor\frac{m}{k}\rfloor$ sur $]\frac{1}{m+1}, \frac{1}{m}]$), la fonction $t \mapsto \lfloor\frac{1}{kt}\rfloor$ est en escalier sur tout segment de $]0,1]$

; multipliée par la fonction continue $t \mapsto t^{s-1}$, elle donne une fonction continue par morceaux sur
$]0,1]$.
**Majoration.** Pour tout $u > 0$, $0 \leqslant \lfloor u\rfloor \leqslant u$. Avec $u = \frac{1}{kt} > 0$ et $t^{s-1} > 0$ :

$0 \leqslant \phi(t) \leqslant \frac{1}{kt} t^{s-1} = \frac{1}{k} t^{s-2}.$

L'intégrale $\int_{0}^{1} t^{s-2}dt$ est une intégrale de Riemann en $0$ d'exposant $2 - s < 1$ : elle converge. Par
comparaison de fonctions positives continues par morceaux,

$\int_{0}^{1} \frac{1}{kt} t dt$ converge (et est positive), pour tout $k \geqslant 1, s > 1.$
$\Bigl\lfloor \Bigr\rfloor s_{-1}$

$\square$

**Commentaire du correcteur.** La seule difficulté est en $0$ (en $1$ la fonction est bornée) ;
l'exposant critique est $s - 2 > -1$, c'est-à-dire exactement $s > 1$ — l'hypothèse de l'énoncé, ce qui
confirme la majoration. Le cas $k = 1$, autorisé ici seulement, est celui qui définit $F(s)$ : la question
sert donc aussi de certificat d'existence pour la Q20.

**Question 20**

**Stratégie.** On découpe $]0,1]$ selon les paliers de $\lfloor\frac{1}{t}\rfloor$ ; comme l'intégrale converge (Q19 avec $k = 1$),
la suite des intégrales partielles converge vers $F(s)$, ce qui identifie la série. Le calcul de la somme
se fait ensuite par une transformation d'Abel sur les sommes partielles.
**Rédaction. (a) Découpage.** Pour $j \geqslant 1$ et $t \in]\frac{1}{j+1}, \frac{1}{j}]$, on a $\lfloor\frac{1}{t}\rfloor = j$. Soit $N \geqslant 1$. Par la relation
de Chasles,
$\int_{1/(N+1)}^{1} \frac{1}{t} t dt = \sum_{j=1 1/(j+1)}^{N}\int^{1/j} j t dt.$
$\Bigl\lfloor \Bigr\rfloor s_{-1} s_{-1}$

D'après la Q19 ( $k = 1$), $\int_{0}^{1}\lfloor\frac{1}{t}\rfloor t^{s-1}dt$ converge, donc le membre de gauche tend vers $F(s)$ quand
$N \rightarrow +\infty$. La série de droite converge donc, de somme $F(s)$ :

$F(s) = \sum_{j=1}^{+\infty}j \int_{1/(j+1)}^{1/j} t^{s-1}dt.$

$s_{-1} \Bigl( \Bigr)$
**(b) Calcul.** Comme $s > 1$, $\int_{1/(j+1)}^{1/j} t dt = \frac{1}{s} \frac{1}{j^{s}} - \frac{1}{(j+1)^{s}}$ . Calculons la somme partielle

$N$
$T_{N} = \sum_{j=1}^{N}j \frac{1}{j^{s}} - \frac{1}{(j + 1)^{s}} = \sum_{j=1}^{1-s}j - \sum_{j=1}^{N} \frac{j}{(j + 1)^{s}} .$
$\Bigl( \Bigr)$

$\{ A\}_{N}\{ \} \{ B\}_{N}\{ \}$

Le changement d'indice $i = j + 1$ donne

$N+1$
$B_{N} = \sum_{i=2}^{N+1} \frac{i - 1}{i^{s}} = \sum_{i=2}^{1-s}i - \sum_{i=2}^{N+1} \frac{1}{i^{s}},$

d'où $N N_{+1}$
$T_{N} = \sum_{j=1}^{1-s}j - \sum_{i=2}^{1-s}i + \sum_{i=2}^{N+1} \frac{1}{i^{s}} = 1 - (N + 1) + \sum_{i=2}^{N+1} \frac{1}{i^{s}}.$
$\Bigl( \Bigr) 1_{-s}$

Comme $s > 1$, $(N + 1)^{1-s} \rightarrow 0$ et $\sum_{i=2}^{N+1} i^{-s} \rightarrow \zeta(s) - 1$. Donc $T_{N} \rightarrow \zeta(s)$ et

$F(s) = \sum_{j=1}^{+\infty}j \int_{1/(j+1)}^{1/j} t^{s-1}dt = \frac{1}{s} \zeta(s) (s > 1).$

$\square$

**Commentaire du correcteur.** Deux justifications sont exigibles et souvent escamotées.
D'abord, l'échange somme-intégrale : ici il n'y a pas d'interversion abstraite à justifier, seulement
une relation de Chasles suivie d'un passage à la limite légitimé par la convergence de l'intégrale
(Q19) — c'est plus court et plus sûr qu'un théorème d'intégration terme à terme. Ensuite, la
somme $\sum j(j^{-s} - (j + 1)^{-s})$ n'est pas télescopique : elle ne le devient qu'après réindexation, et le
terme $1 - (N + 1)^{1-s}$ ne doit pas être perdu. Contrôle de vraisemblance : le résultat $\frac{\zeta(s)}{s}$ diverge
quand $s \rightarrow 1^{+}$, comme il se doit puisque $\lfloor\frac{1}{t}\rfloor \sim \frac{1}{t}$ n'est pas intégrable en $0$.

**Question 21**

**Stratégie.** Par linéarité, il suffit de calculer $\int_{0}^{1}\lfloor\frac{1}{kt}\rfloor t^{s-1}dt$. On refait le découpage de la Q20 : les
paliers de $\lfloor\frac{1}{kt}\rfloor$ sont les $]\frac{1}{k(j+1)}, \frac{1}{kj}]$, et le calcul se ramène au même télescopage, au facteur $k^{-s}$ près.

**Rédaction.** Soit $k \geqslant 2$ et $s > 1$. Les deux intégrales $\int_{0}^{1}\lfloor\frac{1}{t}\rfloor t^{s-1}dt$ et $\int_{0}^{1}\lfloor\frac{1}{kt}\rfloor t^{s-1}dt$ convergent
(Q19 avec $k = 1$ puis avec $k$), donc par linéarité des intégrales généralisées convergentes,

$\int_{0}^{1} f_{k}(t)t dt = \frac{1}{k} \int_{0}^{1} \frac{1}{t} t dt - \int_{0}^{1} \frac{1}{kt} t dt = \frac{1}{k}F(s) - I_{k}(s),$
$s_{-1} \Bigl\lfloor \Bigr\rfloor s_{-1} \Bigl\lfloor \Bigr\rfloor s_{-1}$

où $I_{k}(s) = \int_{0}^{1}\lfloor\frac{1}{kt}\rfloor t^{s-1}dt$.

Calcul de $I_{k}(s)$. Pour $t \in]\frac{1}{k},1]$ on a $0 < \frac{1}{kt} < 1$, donc $\lfloor\frac{1}{kt}\rfloor = 0$ : l'intégrande est nul sur $]\frac{1}{k},1]$.
Pour $j \geqslant 1$,
$\frac{1}{kt} = j \Leftarrow\Rightarrow j \leqslant \frac{1}{kt} < j + 1 \Leftarrow\Rightarrow t \in \frac{1}{k(j + 1)}, \frac{1}{kj} .$
$\Bigl\lfloor \Bigr\rfloor \Bigr] \Bigr]$

Comme en Q20, la convergence de $I_{k}(s)$ (Q19) autorise le passage à la limite sur les intégrales
partielles :

$I_{k}(s) = \sum_{j=1}^{+\infty}j \int_{1/(k(j+1))}^{1/(kj)} t dt = \sum_{j=1}^{+\infty} \frac{j}{s} \frac{1}{(kj)^{s}} - \frac{1}{(k(j + 1))^{s}} = \frac{1}{k^{s}} \cdot \frac{1}{s} \sum_{j=1}^{+\infty}j \frac{1}{j^{s}} - \frac{1}{(j + 1)^{s}} .$
$s_{-1} \Bigl( \Bigr) \Bigl( \Bigr)$

La somme est celle calculée en Q20 et vaut $\zeta(s)$ ; donc $I_{k}(s) = \frac{\zeta(s)}{sk^{s}}$. Avec $F(s) = \frac{\zeta(s)}{s}$ :

$\int_{0}^{1} f_{k}(t)t dt = \frac{1}{k}\cdot\frac{\zeta(s)}{s}-\frac{\zeta(s)}{sk^{s}},$ soit $\int_{0}^{1} f_{k}(t)t dt = \frac{1}{s} \frac{1}{k} - \frac{1}{k^{s}} \zeta(s) (k \geqslant 2, s > 1).$
$s_{-1} s_{-1} \Bigl( \Bigr)$

$\square$

**Commentaire du correcteur.** C'est la formule pivot du problème : elle dit que la transformée
de Mellin de $f_{k}$ contient $\zeta$ en facteur, donc s'annule partout où $\zeta$ s'annule — c'est ce qui, en Q38,
rendra $1$ presque orthogonale à $Vect(f_{2},...,f_{n})$ le long de $t^{s-1}$. Deux précautions : découper les
deux intégrales avant de les soustraire (la linéarité n'a de sens que si chacune converge), et ne pas
oublier que l'intégrande de $I_{k}$ est nul sur $]\frac{1}{k},1]$. Un changement de variable $u = kt$ donne le même
résultat, mais le théorème de changement de variable du programme est énoncé pour des fonctions
continues : le découpage en paliers évite cette discussion. Vérification en $s = 1$ : les deux membres
s'annulent-ils ? Le facteur $\frac{1}{k} - \frac{1}{k^{s}}$ s'annule en $s = 1$ tandis que $\zeta(s)$ y diverge — le produit tend vers
une limite finie, c'est exactement l'objet des Q25 et Q26.

**II — Prolongement de la fonction** $\zeta$

**Question 22**

**Stratégie.** Calcul de dérivée et monotonie immédiate.
**Rédaction.** Soit $s > 0$ et $k \in \mathbb{N}^{\ast}$. Sur $]0,+\infty[$, $h(t) = t^{-s}$ est de classe $\mathcal{C}^{1}$ et $h^{\prime}(t) = -st^{-s-1}$,
donc
$\vert h^{\prime}(t)\vert = \frac{s}{t^{s+1}}.$

Comme $s+1 > 0$, $t \mapsto t^{s+1}$ est strictement croissante sur $[k,k+1]$, donc $t \mapsto \vert h^{\prime}(t)\vert$ y est strictement
décroissante : son maximum est atteint en $t = k$ :

$max \vert h^{\prime}(t)\vert = \frac{s}{k^{s+1}} .$
$t\in[k,k+1]$

$\square$

**Commentaire du correcteur.** Question de contrôle ; la seule erreur possible est de placer le
maximum en $t = k + 1$ (la fonction décroît) ou d'oublier la valeur absolue, qui supprime le signe $-$.
Le résultat annonce déjà le rôle de $\zeta(s + 1)$ dans la question suivante.

**Question 23**

**Stratégie.** Positivité par croissance de $t \mapsto t^{-s}$ ; majoration par l'inégalité des accroissements finis,
avec la borne de la Q22 ; sommation.
**Rédaction.** Soit $s > 0$ et $k \geqslant 1$. Notons $w_{k} = \int_{k}^{k+1}\bigl(\frac{1}{k^{s}} - \frac{1}{t^{s}}\bigr)dt$.

Positivité. Pour $t \in [k,k + 1]$, $t \geqslant k > 0$ donc $t^{s} \geqslant k^{s}$ (la fonction $u \mapsto u^{s}$ est croissante sur $\mathbb{R}^{+\ast}$
car $s > 0$), d'où $\frac{1}{t^{s}} \leqslant \frac{1}{k^{s}}$ : l'intégrande est positif, donc $w_{k} \geqslant 0$.

Majoration. $h : t \mapsto t^{-s}$ est de classe $\mathcal{C}^{1}$ sur $[k,k + 1]$ ; l'inégalité des accroissements finis donne,
pour $t \in [k,k + 1]$,

$\vert\frac{1}{k^{s}} - \frac{1}{t^{s}}\vert = \vert h(k) - h(t)\vert \leqslant max \vert h \vert (t - k) \leqslant \frac{s}{k^{s+1}}$ (Q22, et $t - k \leqslant 1).$
$\Bigl( \prime \Bigr)$
$[k,k+1]$

En intégrant sur un intervalle de longueur $1$ : $0 \leqslant w_{k} \leqslant \frac{s}{k^{s+1}}$.

Conclusion. La série $\sum_{k} \frac{s}{k^{s+1}} = s\zeta(s + 1)$ converge, car $s + 1 > 1$. Par comparaison de séries à
termes positifs, $\sum_{k} w_{k}$ converge, et la sommation des inégalités donne

$0 \leqslant G(s) = \sum_{k=1 k}^{+\infty}\int^{k+1} \frac{1}{k^{s}} - \frac{1}{t^{s}} dt \leqslant s\zeta(s + 1) (s > 0).$
$\Bigl( \Bigr)$

$\square$

$w_{k}$
$\frac{1}{k^{s}}$

$1 k k + 1 k + 2$
$t$

Figure 3: Comparaison série-intégrale de la Q23 : $w_{k}$ est l'aire comprise entre le rectangle de hauteur
$1/k^{s}$ (au-dessus de $[k,k + 1]$) et la courbe $t \mapsto 1/t^{s}$ (région blanche au-dessus de la partie grisée).
L'inégalité des accroissements finis majore cette aire par $s/k^{s+1}$.

**Commentaire du correcteur.** On demande trois choses : la positivité, la convergence et
l'encadrement — les trois doivent être visibles. La majoration doit passer par l'inégalité des
accroissements finis (dont la Q22 fournit la constante) ; majorer grossièrement $\frac{1}{k^{s}} - \frac{1}{t^{s}}$ par $\frac{1}{k^{s}}$
donnerait $\sum^{-s}k$ , qui diverge pour $s \leqslant 1$ : c'est précisément le cas intéressant, celui du prolongement.
Attention enfin à l'hypothèse $s > 0$ seule (et non $s > 1$) : c'est elle qui donne au résultat sa portée.

**Question 24**

**Stratégie.** On calcule la somme partielle de $G$ en reconnaissant une somme partielle de $\zeta$ moins
une intégrale explicite ; le passage à la limite est licite pour $s > 1$. La majoration de la Q23 fournit
ensuite le $O(1)$.
**Rédaction.** Soit $s > 1$ et $N \geqslant 1$. Par la relation de Chasles,

$\sum_{k=1 k}^{N}\int^{k+1} \frac{1}{k^{s}} - \frac{1}{t^{s}} dt = \sum_{k=1}^{N} \frac{1}{k^{s}} - \int_{1}^{N+1} \frac{dt}{t^{s}}.$
$\Bigl( \Bigr)$

Or, $s /= 1$ :

$\bigl[ \bigr]^{N+1}$
$\int_{1}^{N+1} \frac{dt}{t^{s}} = \frac{t^{1-s}}{1 - s} = \frac{1 - (N + 1)^{1-s}}{s - 1} -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \frac{1}{s - 1} ($ car $1 - s < 0).$

$1$
De plus $\sum_{k=1}^{N} k^{-s} \rightarrow \zeta(s)$. En passant à la limite :

$G(s) = \zeta(s) - \frac{1}{s - 1},$ soit $\zeta(s) - G(s) = \frac{1}{s - 1} (s > 1).$

Estimation asymptotique. Pour $s \in]1,2]$, la Q23 donne $0 \leqslant G(s) \leqslant s\zeta\left(s + 1)$. Or $s \leqslant 2$ et,
$u \mapsto \zeta(u)$ étant décroissante sur $]1,+\infty[$ (chaque $u \mapsto k^{-u}$ l'est), $\zeta(s + 1) \leqslant \zeta 2)$ puisque $s + 1 \geqslant 2$.
Donc
$0 \leqslant G(s) \leqslant 2\zeta(2)$ pour tout $s \in]1,2] :$

$G$ est bornée au voisinage de $1^{+}$, c'est-à-dire $G(s) = O(1)$. Par conséquent

$\zeta(s) = \frac{1}{s - 1} + O(1)$ lorsque $s \rightarrow 1^{+}.$

$\square$

**Commentaire du correcteur.** L'égalité s'obtient sur les sommes partielles puis par passage à
la limite : écrire directement $G(s) = \zeta(s) - \int_{1}^{+\infty} t^{-s}dt$ revient à séparer une série et une intégrale

sans dire qu'elles convergent séparément — ce qui est vrai ici pour $s > 1$, mais faux pour $s \leqslant 1$,
et c'est justement là que réside l'intérêt de $G$. Pour le $O(1)$, il faut produire une borne explicite
et valable sur un voisinage à droite de $1$ : $2\zeta(2) = \frac{\pi^{2}}{3}$ convient. Le sens de la formule : $G$, elle,
garde un sens pour $0 < s \leqslant 1$, ce qui permet de définir $\zeta(s) = \frac{1}{s-1} + G(s)$ sur cette zone — c'est le
prolongement annoncé, et $\frac{1}{s-1}$ en isole le pôle.

**III — Intégrale des fonctions** $f_{k}$

**Question 25**

**Stratégie.** Convergence dominée, dans sa version à paramètre réel : la domination est donnée par
la Q16, uniformément en $s$, car $t^{s-1} \leqslant 1$ sur $]0,1]$ dès que $s > 1$.

**Rédaction.** Pour $s > 1$ posons $\Phi_{s}(t) = f_{k}(t)t^{s-1}$ sur $]0,1]$.
• Continuité par morceaux. Chaque $\Phi_{s}$ est continue par morceaux sur $]0,1]$ (produit de $f_{k}$, continue
par morceaux d'après la Q18, par une fonction continue) ; il en va de même de la limite $f_{k}$.
• Convergence simple. Soit $t \in]0,1]$ fixé. Alors $t^{s-1} = e^{(s-1)lnt} \rightarrow e^{0} = 1$ lorsque $s \rightarrow 1^{+}$, donc
$\Phi_{s}(t) \rightarrow f_{k}(t)$.
• Domination. Pour $s > 1$ et $t \in]0,1]$, on a $0 < t^{s-1} \leqslant 1$ (car $s - 1 > 0$ et $t \leqslant 1$), donc, par la Q16,

$\vert\Phi_{s}(t)\vert \leqslant f_{k}(t) \leqslant \frac{k - 1}{k} =: \varphi(t),$

et $\varphi$, constante positive, est intégrable sur l'intervalle borné $]0,1]$. La domination est indépendante
de $s$.
Le théorème de convergence dominée (version à paramètre réel $s \rightarrow 1^{+}$) s'applique :

$\int_{0}^{1} f_{k}(t)t^{s-1}dt ----\rightarrow_{+} \int_{0}^{1} f_{k}(t)dt .$

$s\rightarrow1$

$\square$

**Commentaire du correcteur.** La domination doit être uniforme en $s$ : c'est tout l'intérêt de
la borne constante $\frac{k-1}{k}$ obtenue en Q16. Une domination par $t^{s-1}$ (qui dépend de $s$) ne vaut rien.
Noter que l'intégrale de droite existe bien (Q18). Piège d'énoncé : la limite est prise « par valeurs
réelles strictement supérieures », donc $s - 1 > 0$, ce qui est exactement ce qui rend $t^{s-1} \leqslant 1$ ; pour
$s < 1$ la majoration s'inverserait.

**Question 26**

**Stratégie.** On fait tendre $s$ vers $1^{+}$ dans l'égalité de la Q21. Le membre de gauche tend vers $\int_{0}^{1} f_{k}$
(Q25) ; à droite, le facteur $\frac{1}{k} - \frac{1}{k^{s}}$ s'annule en $s = 1$ et compense exactement le pôle de $\zeta$ mis en
évidence en Q24.
**Rédaction.** Soit $k \geqslant 2$ et $s \in]1,2]$. D'après la Q21 puis la Q24 ( $\zeta(s) = \frac{1}{s-1} + G(s)$) :

$s_{-1} \Bigl( \Bigr) \frac{1}{k} \frac{1}{k^{s}} \Bigl( \Bigr)$
$\int_{0}^{1} f_{k}(t)t dt = \frac{1}{s} \frac{1}{k} - \frac{1}{k^{s}} \zeta(s) = \frac{1}{s} \cdot \frac{-}{s - 1} + \frac{1}{s} \frac{1}{k} - \frac{1}{k^{s}} G(s).$

$\{ \}_{(I}\{_{)} \} \{ (\}_{I}\{_{I)} \}$

Limite de $(I)$. On a $\frac{1}{k} - \frac{1}{k^{s}} = \frac{1}{k}\bigl(1 - e^{-(s-1)lnk}\bigr)$, et $\frac{1-e^{-u}}{u} \rightarrow 1$ quand $u \rightarrow 0$, donc avec
$u = (s - 1)lnk$ (non nul car $k \geqslant 2$ et $s > 1$) :

$\frac{1}{k} \frac{1}{k^{s}}$
$\frac{-}{s - 1} = \frac{lnk}{k} \cdot \frac{1 - e^{-(s-1)lnk}}{(s - 1)lnk} ----\rightarrow_{+} \frac{lnk}{k},$ d'où $(I) ----\rightarrow_{+} \frac{lnk}{k}.$

$s\rightarrow1 s\rightarrow1$

Limite de $(II)$. D'après la Q24, $0 \leqslant G(s) \leqslant 2\zeta(2)$ sur $]1,2]$ : $G$ est bornée. Comme $\frac{1}{k} - \frac{1}{k^{s}} \rightarrow 0$
et $\frac{1}{s} \rightarrow 1$, le produit tend vers $0$.

Donc $\int_{0}^{1} f_{k}(t)t^{s-1}dt \rightarrow \frac{lnk}{k}$ quand $s \rightarrow 1^{+}$. Or la Q25 affirme que cette même quantité tend vers
$\int_{0}^{1} f_{k}(t)dt$. Par unicité de la limite,

$\int_{0}^{1} f_{k}(t)dt = \frac{lnk}{k} (k \geqslant 2).$

$\square$

**Commentaire du correcteur.** C'est une forme indéterminée $0\times\infty$ : il faut la lever proprement,
en séparant le pôle $\frac{1}{s-1}$ (Q24) du reste borné, et non écrire « $\zeta(s) \sim \frac{1}{s-1}$ donc le produit tend vers...
», ce qui n'est légitime qu'après avoir vérifié que le facteur restant a une limite finie non nulle. La
borne de $G$ est indispensable : sans elle, le terme $(II)$ pourrait diverger. Contrôle : pour $k = 2$,
$\int_{0}^{1} f_{2} = \frac{ln2}{2} \approx 0,347$, et $f_{2}$ ne prend que les valeurs $0$ et $\frac{1}{2}$ — la valeur trouvée est bien dans $[0, \frac{1}{2}]$,
comme l'impose la Q16.
## Partie C — Étude algébrique et géométrique

**I — Une forme bilinéaire symétrique positive**

**Question 27**

**Stratégie.** Une affirmation vraie se démontre, une affirmation fausse se réfute par un contre-exemple
explicite, dont on vérifie les deux propriétés (appartenance à l'hypothèse, échec de la conclusion).
Toutes les fonctions considérées sont continues par morceaux sur $]0,1]$.

**Rédaction.**
a) Vraie. Soit $f$ bornée sur $]0,1]$, disons $\vert f\vert \leqslant M$. Alors $f^{2}$ est continue par morceaux, positive,
et $f^{2} \leqslant M^{2}$, fonction constante intégrable sur l'intervalle borné $]0,1]$. Par comparaison de fonctions
positives, $\int_{0}^{1} f(t)^{2}dt$ converge : $f \in L^{2}$. $\square$

b) Fausse. La fonction $f : t \mapsto \frac{1}{t}$ est continue sur $]0,1]$, donc $f \in E$. Mais $f(t)^{2} = \frac{1}{t^{2}}$ et
$\int_{\epsilon}^{1} \frac{dt}{t^{2}} = \frac{1}{\epsilon} - 1 \rightarrow +\infty$ quand $\epsilon \rightarrow 0^{+}$ : l'intégrale $\int_{0}^{1} f^{2}$ diverge, donc $f \in/ L^{2}$. Ainsi $L^{2} \subsetneq E$ : les
deux ensembles ne sont pas égaux. $\square$
c) Fausse. La fonction $f : t \mapsto \surd\frac{1}{t}$ est continue sur $]0,1]$ et intégrable : $\int_{0}^{1} t^{-1/2}dt = 2$ converge

(Riemann, exposant $\frac{1}{2} < 1$). Mais $f(t)^{2} = \frac{1}{t}$ et $\int_{\epsilon}^{1} \frac{dt}{t} = -ln\epsilon \rightarrow +\infty$ : $f \in/ L^{2}$. Une fonction
intégrable n'est donc pas nécessairement de carré intégrable. $\square$

**Remarque.** L'inclusion réciproque de c), elle, est vraie sur $]0,1]$ : si $f \in L^{2}$, alors $\vert f\vert \leqslant \frac{1}{2}(1 + f^{2})$
(cas $g = 1$ de l'inégalité de la Q28), et le majorant est intégrable sur $]0,1]$ ; donc $L^{2} \subset L^{1}$. Cette
inclusion est propre à l'intervalle borné : elle tombe en défaut sur $[1,+\infty[$.

**Commentaire du correcteur.** Le réflexe attendu est de distinguer le comportement en $0$ selon
l'exposant : $t^{-\alpha}$ est intégrable sur $]0,1]$ si et seulement si $\alpha < 1$, et de carré intégrable si et seulement
si $\alpha < \frac{1}{2}$ — d'où les deux contre-exemples, qu'il faut choisir dans la « bande » $\frac{1}{2} \leqslant \alpha < 1$. Le piège
de la question a) est d'oublier que l'intervalle est borné : sur $]0,+\infty[$ l'affirmation serait fausse (la
fonction constante $1$ n'y est pas de carré intégrable).

**Question 28**

**Stratégie.** L'inégalité suggérée transforme $\vert fg\vert$ en une somme de deux fonctions intégrables ;
c'est ensuite la caractérisation usuelle des sous-espaces vectoriels (non vide, stable par combinaison

linéaire) qui conclut, le développement de $(f +\lambda g)^{2}$ faisant apparaître exactement les trois intégrales
déjà contrôlées.
**Rédaction.** (a) L'inégalité. Pour $t \in]0,1]$, $\bigl(\vert f(t)\vert-\vert g(t)\vert\bigr)^{2} \geqslant 0$ donne $f(t)^{2}+g(t)^{2} \geqslant 2\vert f(t)g(t)\vert$,
soit
$\vert f(t)g(t)\vert \leqslant \frac{1}{2}\bigl(f(t)^{2} + g(t)^{2}\bigr).$ ( $\star$)

(b) Convergence absolue. Soient $f,g \in L^{2}$. La fonction $\vert fg\vert$ est continue par morceaux et positive
sur $]0,1]$, et le majorant $\frac{1}{2}(f^{2} + g^{2})$ est intégrable (somme de deux fonctions dont les intégrales
convergent, par définition de $L^{2}$). Par comparaison de fonctions positives, $\int_{0}^{1} \vert f(t)g(t)\vert dt$ converge :
l'intégrale $\int_{0}^{1} f(t)g(t)dt$ converge absolument, donc converge.

(c) Sous-espace vectoriel. $L^{2} \subset E$ par définition. La fonction nulle est dans $L^{2}$, donc $L^{2} /= \emptyset$.
Soient $f,g \in L^{2}$ et $\lambda \in \mathbb{R}$ ; $f + \lambda g \in E$ (car $E$ est un espace vectoriel) et, pour tout $t$,

$\bigl(f(t) + \lambda g(t)\bigr)^{2} = f(t)^{2} + 2\lambda f(t)g(t) + \lambda^{2}g(t)^{2}.$

Les trois intégrales $\int_{0}^{1} f^{2}$, $\int_{0}^{1} fg$ (par (b)) et $\int_{0}^{1} g^{2}$ convergent, donc par linéarité $\int_{0}^{1}(f+\lambda g)^{2}$ converge
: $f + \lambda g \in L^{2}$. Ainsi

$L^{2}$ est un sous-espace vectoriel de $E,$ et $\int_{0}^{1} fg$ converge absolument pour $f,g \in L^{2}.$

$\square$

**Commentaire du correcteur.** L'ordre logique compte : il faut la convergence de $\int fg$
avant de pouvoir écrire la stabilité par combinaison linéaire, car le double produit apparaît dans
le développement. Deux erreurs fréquentes : invoquer Cauchy-Schwarz — qui n'est pas encore
disponible ici, puisqu'on ne sait pas encore que $(\cdot\vert\cdot)$ est bien définie — et vérifier la stabilité par
somme et par produit externe séparément sans signaler l'appartenance à $E$.

**Question 29**

**Stratégie.** Chaque propriété se vérifie dans l'ordre : bonne définition (Q28), bilinéarité (linéarité
de l'intégrale), symétrie, positivité. Pour le caractère non défini, on exhibe une fonction non nulle,
continue par morceaux, dont le carré est d'intégrale nulle : une fonction nulle sauf en un point
convient.
**Rédaction.** Bonne définition. Pour $f,g \in L^{2}$, $\int_{0}^{1} fg$ converge (Q28) : $(f\vert g)$ est un réel bien
défini.
Bilinéarité. Soient $f,g,h \in L^{2}$ et $\lambda \in \mathbb{R}$. Les intégrales $\int_{0}^{1} fh$ et $\int_{0}^{1} gh$ convergent, donc par
linéarité de l'intégrale généralisée

$(f + \lambda g \vert h) = \int_{0}^{1}\bigl(f + \lambda g\bigr)h = \int_{0}^{1} fh + \lambda\int_{0}^{1} gh = (f\vert h) + \lambda(g\vert h).$

La linéarité par rapport à la seconde variable s'en déduit par symétrie.
Symétrie. $fg = gf$, donc $(f\vert g) = (g\vert f)$.
Positivité. $(f\vert f) = \int_{0}^{1} f(t)^{2}dt \geqslant 0$, par positivité de l'intégrale généralisée d'une fonction positive.

Non défini. Soit $u :]0,1] \rightarrow \mathbb{R}$ définie par $u(1) = 1$ et $u(t) = 0$ pour $t < 1$. Elle est continue
par morceaux sur $]0,1]$ (sur tout segment $[a,1]$, elle est continue sur $[a,1[$, de limite finie $0$ en $1^{-}$, et
prend une valeur finie en $1$) et bornée, donc $u \in L^{2}$ (Q27 a)). Elle est non nulle ( $u(1) = 1$), pourtant
$u^{2}$ est nulle sauf en un point, donc $\int_{0}^{1} u^{2} = 0$, c'est-à-dire $(u\vert u) = 0$. Ainsi

$(\cdot\vert\cdot)$ est une forme bilinéaire symétrique positive sur $L^{2},$

mais n'est pas définie : $(u\vert u) = 0$ avec $u /= 0.$

Ce n'est donc pas un produit scalaire sur $L^{2}$. $\square$

**Commentaire du correcteur.** Le contre-exemple doit être continu par morceaux : c'est la
contrainte de l'énoncé et c'est ce qui interdit de prendre l'indicatrice des rationnels. Une fonction
nulle sauf en un nombre fini de points est le choix canonique. Il faut aussi ne pas se tromper d'ordre
logique : c'est la positivité qui est démontrée ici, le caractère défini est ce qui manque. La Q33
montrera que le défaut disparaît sur le sous-espace $F$, où les éléments sont constants par paliers.

**II — Un espace préhilbertien réel**

**Question 30**

**Stratégie.** Sur $]\frac{1}{2},1]$, toutes les fonctions $f_{k}$ ( $k \geqslant 2$) sont constantes égales à $\frac{1}{k}$ : c'est le premier
palier du lemme de la Q18. La relation de liaison y devient une simple équation numérique.
**Rédaction.** Soit $t \in]\frac{1}{2},1]$. Le lemme des paliers (Q18) avec $m = 1$ donne, pour tout $k \geqslant 2$ :

$f_{k}(t) = \frac{1}{k} - \frac{1}{k} = \frac{1}{k}$
$\Bigl\lfloor \Bigr\rfloor$

(car $0 < \frac{1}{k} < 1$ pour $k \geqslant 2$, donc $\lfloor\frac{1}{k}\rfloor = 0$). L'hypothèse $\sum_{k=2}^{n} \lambda_{k}f_{k} = 0$ sur $]0,1]$, évaluée en un tel
$t$ (par exemple $t = 1$), donne alors
$\sum_{k=2}^{n} \frac{\lambda_{k}}{k} = 0.$

$\square$

**Commentaire du correcteur.** L'intérêt de ce premier palier est qu'il est le seul où toutes les
fonctions $f_{k}$ valent quelque chose de simple simultanément. Il faut justifier $\lfloor\frac{1}{kt}\rfloor = 0$, ce qui exige
$kt > 1$ : c'est vrai car $k \geqslant 2$ et $t > \frac{1}{2}$, l'inégalité étant stricte — en $t = \frac{1}{2}$ et $k = 2$ on aurait $\lfloor1\rfloor = 1$
et la relation serait différente. La borne $\frac{1}{2}$ de l'énoncé n'est donc pas décorative.

**Question 31**

**Stratégie.** On généralise la Q30 en évaluant en $t = \frac{1}{\ell}$ : le lemme des paliers donne $f_{k}(\frac{1}{\ell}) = \frac{\ell}{k} -\lfloor\frac{\ell}{k}\rfloor$,
et il ne reste qu'à séparer les indices selon la position de $k$ par rapport à $\ell$.
**Rédaction.** Soit $\ell$ un entier avec $2 \leqslant \ell \leqslant n - 1$, et prenons $t = \frac{1}{\ell} \in]0,1]$. Comme $\frac{1}{t} = \ell$ est
entier, $\lfloor\frac{1}{t}\rfloor = \ell$ et, par le lemme des paliers (Q18, cas $m = \ell$),

$f_{k} \frac{1}{\ell} = \frac{\ell}{k} - \frac{\ell}{k} (k \geqslant 2).$
$\Bigl( \Bigr) \Bigl\lfloor \Bigr\rfloor$

L'hypothèse évaluée en $t = \frac{1}{\ell}$ s'écrit donc

$\sum_{k=2}^{n}\lambda_{k} \frac{\ell}{k} - \frac{\ell}{k} = 0.$
$\Bigl( \Bigl\lfloor \Bigr\rfloor\Bigr)$

Séparons les indices :
• si $k > \ell$ : $0 < \frac{\ell}{k} < 1$ donc $\lfloor\frac{\ell}{k}\rfloor = 0$ et le terme vaut $\lambda_{k}\frac{\ell}{k}$ ;
• si $k = \ell$ : $\frac{\ell}{k} = 1$ et $\lfloor1\rfloor = 1$, le terme est nul ;
• si $2 \leqslant k \leqslant \ell - 1$ : le terme reste $\lambda_{k}\bigl(\frac{\ell}{k} - \lfloor\frac{\ell}{k}\rfloor\bigr)$.

D'où
$\sum_{k=\ell+1}^{n}\lambda_{k}\frac{\ell}{k} + \sum_{k=2}^{\ell-1}\lambda_{k} \frac{\ell}{k} - \frac{\ell}{k} = 0$
$\Bigl( \Bigl\lfloor \Bigr\rfloor\Bigr)$

(la seconde somme étant vide, donc nulle, si $\ell = 2$). $\square$

**Commentaire du correcteur.** Le point qui décide de la question est l'annulation du terme
$k = \ell$ : c'est elle qui rend le système triangulaire et permet l'élimination en cascade de la Q32. On la
rate en écrivant $\lfloor_{\ell}^{\ell}\rfloor = 0$. Le choix $t = \frac{1}{\ell}$ (plutôt qu'un $t$ quelconque du palier) n'est pas obligatoire
— n'importe quel $t \in]\frac{1}{\ell+1}, \frac{1}{\ell}]$ convient — mais il est le plus lisible.

**Question 32**

**Stratégie.** La Q30 et la Q31 pour $\ell = 2$ donnent deux relations qui ne diffèrent que du terme
d'indice $2$ : leur différence isole $\lambda_{2}$. Le même mécanisme se propage : on démontre par récurrence
finie que les $\lambda_{k}$ s'annulent l'un après l'autre.
**Rédaction.** Cas $n = 2$. La Q30 s'écrit $\frac{\lambda2}{2} = 0$, donc $\lambda_{2} = 0$ et il n'y a rien de plus à démontrer.
Supposons désormais $n \geqslant 3$.
Annulation de $\lambda_{2}$. La Q31 avec $\ell = 2$ (licite car $2 \leqslant n-1$) donne, la seconde somme étant vide :

$\sum_{k=3}^{n}\lambda_{k}\frac{2}{k} = 0,$ soit $\sum_{k=3}^{n} \frac{\lambda_{k}}{k} = 0.$

En retranchant cette égalité de celle de la Q30, $\sum_{k=2}^{n} \frac{\lambda_{k}}{k} = 0$, il reste $\frac{\lambda2}{2} = 0$, d'où $\lambda_{2} = 0$.

Récurrence. Pour $2 \leqslant \ell \leqslant n$, considérons la propriété

$(\mathcal{H}_{\ell}) : \lambda_{2} = \cdot\cdot\cdot = \lambda_{\ell-1} = 0$ et $\sum_{k=\ell}^{n} \frac{\lambda_{k}}{k} = 0.$

$(\mathcal{H}_{2})$ est exactement la Q30 (la première condition étant vide).
Soit $\ell$ avec $2 \leqslant \ell \leqslant n - 1$ et supposons $(\mathcal{H}_{\ell})$. Dans l'égalité de la Q31 au rang $\ell$, tous les
$\lambda_{k}$ de la seconde somme sont d'indice $k \leqslant \ell - 1$, donc nuls par hypothèse de récurrence ; il reste
$\ell\sum_{k=\ell+1}^{n} \frac{\lambda_{k}}{k} = 0$, et comme $\ell /= 0$ :
$\sum_{k=\ell+1}^{n} \frac{\lambda_{k}}{k} = 0.$

En retranchant cette relation de celle de $(\mathcal{H}_{\ell})$, on obtient $\frac{\lambda_{\ell}}{\ell} = 0$, donc $\lambda_{\ell} = 0$ ; joint à la relation
ci-dessus, cela établit $(\mathcal{H}_{\ell+1})$.
Par récurrence, $(\mathcal{H}_{n})$ est vraie : $\lambda_{2} = \cdot\cdot\cdot = \lambda_{n-1} = 0$ et $\frac{\lambda n}{n} = 0$, donc $\lambda_{n} = 0$ également. Ainsi
tous les $\lambda_{k}$ sont nuls.
Conclusion. Pour tout $n \geqslant 2$, la seule combinaison linéaire nulle de $f_{2},...,f_{n}$ est la combinaison
triviale : la famille finie $(f_{k})_{2\leqslant k\leqslant n}$ est libre. Comme toute sous-famille finie de $(f_{k})_{k\geqslant2}$ est contenue
dans une telle famille,
la famille $(f_{k})_{k\geqslant2}$ est libre.

$\square$

**Commentaire du correcteur.** La question demande explicitement de nommer la propriété
obtenue : « la famille est libre » (une famille infinie est libre lorsque toutes ses sous-familles finies
le sont). Deux fautes coûteuses : bâcler la récurrence en écrivant « de même pour $\lambda_{3}$, etc. » —
l'énoncé attend le mécanisme général —, et oublier le cas terminal $\ell = n$, qui n'est pas couvert par
la Q31 (qui exige $\ell \leqslant n - 1$) et se déduit de la dernière relation restante. Le cas $n = 2$ mérite aussi
une ligne, puisque la Q31 n'y est pas applicable.

**Question 33**

**Stratégie.** Il ne manque que le caractère défini, la bilinéarité, la symétrie et la positivité étant
héritées de la Q29 par restriction. Or tout élément de $F$ est constant sur chaque palier $]\frac{1}{m+1}, \frac{1}{m}]$
(lemme de la Q18) : une intégrale nulle de son carré force chaque constante à être nulle, donc la
fonction à être nulle partout.
**Rédaction.** $F$ est bien un sous-espace de $L^{2}$. Chaque $f_{k}$ est bornée (Q16) et continue par
morceaux (Q18), donc appartient à $L^{2}$ (Q27 a)) ; de même $1 \in L^{2}$. Donc $F = Vect(1,f_{2},f_{3},...) \subset$
$L^{2}$, et la restriction de $(\cdot\vert\cdot)$ à $F$ est encore une forme bilinéaire symétrique positive (Q29).
Caractère défini. Soit $f \in F$ avec $(f\vert f) = 0$. Par définition de $F$, il existe $n \geqslant 2$, $a \in \mathbb{R}$ et
$\lambda_{2},...,\lambda_{n} \in \mathbb{R}$ tels que $f = a1 + \sum_{k=2}^{n} \lambda_{k}f_{k}$. D'après le lemme des paliers (Q18), chaque $f_{k}$ est
constante sur $]\frac{1}{m+1}, \frac{1}{m}]$, donc $f$ y est constante : notons $c_{m}$ cette valeur. Comme $f^{2} \geqslant 0$ et $\int_{0}^{1} f^{2} = 0$,
la positivité de l'intégrale et la relation de Chasles donnent, pour tout $m \geqslant 1$,

$0 \leqslant \int_{1/(m+1)}^{1/m} f(t)^{2}dt \leqslant \int_{0}^{1} f(t)^{2}dt = 0,$

$2 \Bigl( \Bigr)$
c'est-à-dire $c_{m} \frac{1}{m} - \frac{1}{m+1} = 0$, et donc $c_{m} = 0$ puisque $\frac{1}{m} - \frac{1}{m+1} > 0$. Les intervalles $]\frac{1}{m+1}, \frac{1}{m}]$,
$m \geqslant 1$, recouvrent $]0,1]$ : $f$ est identiquement nulle sur $]0,1]$, soit $f = 0$. Donc

$(\cdot\vert\cdot)$ est un produit scalaire sur $F,$ qui est ainsi un espace préhilbertien réel.

$\square$

**Remarque** (utile en Q38)**.** La famille $(1,f_{2},...,f_{n})$ est libre. En effet, si $a1 + \sum_{k=2}^{n} \lambda_{k}f_{k} = 0$,
prenons $L = ppcm(2,3,...,n)$ et évaluons en $t = \frac{1}{L} \in]0,1]$ : le lemme des paliers donne $f_{k}(\frac{1}{L}) =$
$\frac{L}{k} - \lfloor\frac{L}{k}\rfloor = 0$ pour tout $k \in \{2,...,n\}$, car $k$ divise $L$. Il reste $a = 0$, puis $\lambda_{2} = \cdot\cdot\cdot = \lambda_{n} = 0$ par la
Q32. En particulier $1 \in/ Vect(f_{2},...,f_{n})$.

**Commentaire du correcteur.** La Q29 a montré que le caractère défini tombe en défaut sur
$L^{2}$ ; il faut donc expliquer ce qui change sur $F$, et la réponse tient au fait que les éléments de $F$
sont constants par paliers : ils ne peuvent pas être « nuls sauf en quelques points » sans être nuls
partout. Se contenter d'un « $\int f^{2} = 0$ et $f$ continue par morceaux donc $f = 0$ » est faux : c'est
précisément le contre-exemple de la Q29. Noter aussi qu'il faut d'abord vérifier $F \subset L^{2}$, sans quoi
$(f\vert f)$ n'aurait pas de sens.

**III — Distance d'un vecteur à des sous-espaces**

**Question 34**

**Stratégie.** C'est le procédé d'orthonormalisation de Gram-Schmidt appliqué à la famille libre
$(f_{2},...,f_{n})$ dans l'espace préhilbertien $(F,(\cdot\vert\cdot))$ ; la condition $(e_{p}\vert f_{p}) > 0$ lève l'ambiguïté de signe
et donne l'unicité. On raisonne par récurrence sur $p$, en construisant $e_{p}$ et en montrant simultanément
qu'il n'y a pas d'autre choix.
**Rédaction.** D'après la Q33, $(F,(\cdot\vert\cdot))$ est un espace préhilbertien réel, et d'après la Q32 la famille
$(f_{2},...,f_{n})$ est libre. Notons $V_{p} = Vect(f_{2},...,f_{p})$ pour $2 \leqslant p \leqslant n$ ; $V_{p}$ est de dimension finie $p-1$.
Montrons par récurrence sur $p$ l'existence et l'unicité d'une famille orthonormale $(e_{2},...,e_{p})$ vérifiant
$Vect(e_{2},...,e_{q}) = V_{q}$ et $(e_{q}\vert f_{q}) > 0$ pour tout $q \leqslant p$.
Initialisation ( $p = 2$). La condition $Vect(e_{2}) = Vect(f_{2})$ impose $e_{2} = \mu f_{2}$ avec $\mu \in \mathbb{R}^{\ast}$. Comme
$f_{2} /= 0$ (famille libre) et que $(\cdot\vert\cdot)$ est défini sur $F$, $\Vert f_{2}\Vert > 0$. Alors $\Vert e_{2}\Vert = 1 \Leftarrow\Rightarrow \vert\mu\vert = \frac{1}{\Vert f2\Vert}$, et
$(e_{2}\vert f_{2}) = \mu\Vert f_{2}\Vert^{2} > 0 \Leftarrow\Rightarrow \mu > 0$. Il y a donc un unique choix : $e_{2} = \frac{f2}{\Vert f2\Vert}$.

Hérédité. Soit $3 \leqslant p \leqslant n$ ; supposons $(e_{2},...,e_{p-1})$ construite et unique. Posons

$w = f_{p} - \sum_{j=2}^{p-1}(f_{p}\vert e_{j})e_{j} = f_{p} - \pi_{Vp-1}(f_{p}),$

où $\pi_{Vp-1}$ est la projection orthogonale sur $V_{p-1} = Vect(e_{2},...,e_{p-1})$, sous-espace de dimension finie
muni de la base orthonormée $(e_{2},...,e_{p-1})$. Alors $w \perp V_{p-1}$ et $w /= 0$, car $f_{p} \in/ V_{p-1}$ (la famille
$(f_{2},...,f_{p})$ est libre). Posons $e_{p} = \frac{w}{\Vert w\Vert}$ :
• $\Vert e_{p}\Vert = 1$ et $e_{p} \perp e_{j}$ pour $j \leqslant p - 1$ : la famille $(e_{2},...,e_{p})$ est orthonormale ;
• $Vect(e_{2},...,e_{p}) = V_{p-1} + \mathbb{R}w = V_{p-1} + \mathbb{R}f_{p} = V_{p}$ ;
• $(e_{p}\vert f_{p}) = \frac{1}{\Vert w\Vert}\bigl(w \vert w + \pi_{Vp-1}(f_{p})\bigr) = \frac{\Vert w\Vert^{2}}{\Vert w\Vert} = \Vert w\Vert > 0$, car $w \perp V_{p-1}$.

Unicité. Soit $e_{p}^{\prime}$ convenant. De $Vect(e_{2},...,e_{p-1},e_{p}^{\prime}) = V_{p} = V_{p-1} \oplus \mathbb{R}w$ on tire $e_{p}^{\prime} = u + \alpha w$
avec $u \in V_{p-1}$, $\alpha \in \mathbb{R}$. La condition d'orthogonalité $e_{p}^{\prime} \perp e_{j}$ ( $j \leqslant p - 1$) donne $e_{p}^{\prime} \perp V_{p-1}$, donc
$0 = (e_{p}^{\prime}\vert u) = \Vert u\Vert^{2} + \alpha(w\vert u) = \Vert u\Vert^{2}$, d'où $u = 0$ et $e_{p}^{\prime} = \alpha w$. Puis $\Vert e_{p}^{\prime}\Vert = 1$ donne $\vert\alpha\vert = \frac{1}{\Vert w\Vert}$, et
$(e_{p}^{\prime}\vert f_{p}) = \alpha\Vert w\Vert^{2} > 0$ donne $\alpha > 0$ : $e_{p}^{\prime} = e_{p}$.

Par récurrence, l'existence et l'unicité sont établies :

il existe une unique famille orthonormale $(e_{k})_{2\leqslant k\leqslant n}$ de $F \subset L^{2}$
telle que $Vect(e_{2},...,e_{p}) = Vect(f_{2},...,f_{p})$ et $(e_{p}\vert f_{p}) > 0$ pour $2 \leqslant p \leqslant n.$

$\square$

**Commentaire du correcteur.** L'existence est le procédé de Gram-Schmidt du cours ; c'est
l'unicité qui fait la question, et elle repose entièrement sur deux ingrédients : l'égalité des sousespaces, qui force $e_{p}$ à être colinéaire à $w$, et la condition de signe $(e_{p}\vert f_{p}) > 0$, qui choisit entre $\pm$. Il
faut aussi dire pourquoi $w /= 0$ — c'est la liberté de la famille, donc la Q32 : sans elle la construction
s'arrête. Enfin, la projection orthogonale n'existe ici que parce que $V_{p-1}$ est de dimension finie ; en
dimension infinie l'énoncé du cours ne s'applique pas.

**Question 35**

**Stratégie.** La distance à un sous-espace de dimension finie est réalisée par le projeté orthogonal
; le théorème de Pythagore appliqué à la décomposition $1 = \pi(1) + (1 - \pi(1))$ donne l'identité
demandée, une fois calculée $\Vert1\Vert^{2}$.

**Rédaction.** Notons $G_{n} = Vect(f_{2},...,f_{n}) = Vect(e_{2},...,e_{n})$ (Q34), sous-espace de $F$ de
dimension finie $n - 1$, et $\pi_{n}$ la projection orthogonale sur $G_{n}$. D'après le cours, $\pi_{n}(1)$ est l'unique
élément de $G_{n}$ réalisant la distance de $1$ à $G_{n}$ :

$d_{n} = d(1,G_{n}) = \Vert1 - \pi_{n}(1)\Vert,$

et, $(e_{2},...,e_{n})$ étant une base orthonormée de $G_{n}$,

$\pi_{n}(1) = \sum_{k=2}^{n}(1\vert e_{k})e_{k}.$

Les vecteurs $\pi_{n}(1)$ et $1-\pi_{n}(1)$ sont orthogonaux (le second est dans $G_{n}^{\perp}$, le premier dans $G_{n}$), donc
le théorème de Pythagore donne

$\Vert1\Vert^{2} = \Vert\pi_{n}(1)\Vert^{2} + \Vert1 - \pi_{n}(1)\Vert^{2} = \sum_{k=2}^{n}(1\vert e_{k})^{2} + d_{n}^{2},$

la dernière égalité utilisant à nouveau Pythagore pour la famille orthonormale $(e_{k})$. Enfin

$\Vert1\Vert^{2} = \int_{0}^{1} 1^{2} dt = 1.$

D'où
$d_{n}^{2} = 1 - \sum_{k=2}^{n}(1\vert e_{k})^{2} .$

$\square$

$1$

$Gn = Vect(f2,...,fn) dn = \Vert1 - \pi n(1)\Vert$
$e3$

$\pi n(1) = \sum_{k}(1\vert ek)ek$
$e2$

Figure 4: La distance $d_{n}$ de $1$ au sous-espace $G_{n}$ est la norme de la composante orthogonale ; le
théorème de Pythagore donne $\Vert1\Vert^{2} = \Vert\pi_{n}(1)\Vert^{2} + d_{n}^{2}$ avec $\Vert1\Vert^{2} = 1$ (Q35). Comme $G_{n} \subset G_{n+1}$, la
suite $(d_{n})$ décroît (Q36).

**Commentaire du correcteur.** Trois résultats de cours s'enchaînent et doivent être nommés
: le projeté orthogonal réalise la distance (ce qui exige $G_{n}$ de dimension finie), son expression dans
une base orthonormée, et Pythagore — utilisé deux fois, une fois pour la décomposition et une fois
pour la norme d'une combinaison orthonormale. Le calcul $\Vert1\Vert^{2} = 1$ est trivial mais indispensable :
sans lui, l'identité de l'énoncé n'a pas le bon terme constant.

**Question 36**

**Stratégie.** Les sous-espaces $G_{n}$ croissent pour l'inclusion, donc les distances décroissent ; une suite
décroissante minorée converge.
**Rédaction.** Pour tout $n \geqslant 2$, $G_{n} = Vect(f_{2},...,f_{n}) \subset Vect(f_{2},...,f_{n+1}) = G_{n+1}$. Or

$d_{n+1} =_{g\in}m_{G}in \Vert1 - g\Vert \leqslant gm_{\in G}in \Vert1 - g\Vert = d_{n},$
$n+1 n$

l'inégalité provenant de ce qu'on minimise la même quantité sur un ensemble plus grand (les deux
minimums existent, atteints aux projetés orthogonaux, Q35). La suite $(d_{n})_{n\geqslant2}$ est donc décroissante
; elle est minorée par $0$ car c'est une suite de normes. D'après le théorème de la limite monotone,

$(d_{n})_{n\geqslant2}$ converge, vers un réel $d_{\infty} = in_{n}f d_{n} \geqslant 0.$

$\square$

**Commentaire du correcteur.** La décroissance peut aussi se lire sur la Q35 : la somme
$\sum_{k=2}^{n}(1\vert e_{k})^{2}$ croît avec $n$ et $d_{n}^{2} = 1 - \sum_{k=2}^{n}(1\vert e_{k})^{2}$ ; on obtient au passage l'inégalité de Bessel
$\sum_{k}(1\vert e_{k})^{2} \leqslant 1$. Attention, la question ne demande pas la valeur de la limite, et rien de ce qui
précède ne permet de décider si elle est nulle : c'est précisément l'hypothèse conditionnelle de la
partie D, et prétendre la démontrer serait démontrer l'hypothèse de Riemann.

## Partie D — Synthèse

**Question 37**

**Stratégie.** Il s'agit d'appliquer l'inégalité de Cauchy-Schwarz admise par l'énoncé au couple $\bigl(1 -$
$\sum\lambda_{k}f_{k}, t \mapsto t^{s-1}\bigr)$. Tout le travail consiste à vérifier les hypothèses : continuité par morceaux et
carré intégrable pour chacune des deux fonctions — la seconde est exactement l'objet de la Q11.
**Rédaction.** Posons, pour $t \in]0,1]$,

$u(t) = 1 - \sum_{k=2}^{n}\lambda_{k}f_{k}(t) \in \mathbb{R}, v(t) = t^{s-1} \in \mathbb{C}.$

Hypothèses sur $u$. Chaque $f_{k}$ est continue par morceaux sur $]0,1]$ (Q18), donc $u$ l'est. De plus
$0 \leqslant f_{k} \leqslant 1$ (Q16), donc $u$ est bornée : $\vert u\vert \leqslant 1 + \sum_{k=2}^{n} \vert\lambda_{k}\vert$. Une fonction bornée continue par
morceaux sur $]0,1]$ est de carré intégrable (Q27 a)) : $\int_{0}^{1} u^{2}$ converge.

Hypothèses sur $v$. $v$ est continue sur $]0,1]$, et $\vert v(t)\vert^{2} = \vert t^{s-1}\vert^{2} = t^{2(Re(s)-1)} = \vert t^{2(s-1)}\vert$ (Q4) est
intégrable sur $]0,1]$ car $Re(s) > \frac{1}{2}$ (Q11). Donc $v^{2}$ est intégrable.

L'inégalité de Cauchy-Schwarz admise par l'énoncé s'applique alors au couple $(u,v)$ et donne

$\Bigl( \Bigr)^{2} 2$
$\int_{0}^{1} 1 - \sum_{k=2}^{n}\lambda_{k}f_{k}(t) t dt \leqslant \int_{0}^{1} 1 - \sum_{k=2}^{n}\lambda_{k}f_{k}(t) dt \times \int_{0}^{1}\vert t \vert dt$
$\Bigl( \Bigr) s_{-1} \Bigl( \Bigr) 2_{(s-1)}$

(le membre de gauche désignant le carré du module de l'intégrale, qui est un nombre complexe). $\square$

**Commentaire du correcteur.** Une inégalité admise ne dispense pas de vérifier ses hypothèses
: c'est même tout ce qui est demandé ici. Les deux points à ne pas sauter sont la bornitude de $u$
(qui vient de la Q16, donc de l'encadrement $0 \leqslant f_{k} \leqslant \frac{k-1}{k} \leqslant 1$) et l'intégrabilité de $\vert v\vert^{2}$, qui n'a lieu
que sous l'hypothèse $Re(s) > \frac{1}{2}$ — pour $Re(s) \leqslant \frac{1}{2}$ le second facteur du membre de droite serait
infini et l'inégalité vide de sens. On notera enfin que $\vert t^{s-1}\vert^{2}$ et $\vert t^{2(s-1)}\vert$ sont la même fonction, ce
qui réconcilie la Q11 avec l'écriture de l'énoncé.

**Question 38**

**Stratégie.** Sous l'hypothèse $\zeta(s) = 0$, la Q21 (admise pour $s$ complexe) annule toutes les intégrales
$\int_{0}^{1} f_{k}t^{s-1}dt$ : le membre de gauche de la Q37 se réduit à $\vert\int_{0}^{1} t^{s-1}dt\vert^{2} = \frac{1}{\vert s\vert^{2}}$, quels que soient les

$\lambda_{k}$. En choisissant les $\lambda_{k}$ qui réalisent le projeté orthogonal, le premier facteur du membre de droite
vaut $d_{n}^{2}$, et la Q11 évalue le second. On conclut par passage à la limite.
**Rédaction.** Soit $s \in \mathbb{C}\backslash\{1\}$ tel que $Re(s) > \frac{1}{2}$ et $\zeta(s) = 0$ (raisonnement par l'absurde). Notons
$x = Re(s)$ ; noter que $s /= 0$ puisque $x > \frac{1}{2}$.

(a) L'intégrale de $t^{s-1}$. La fonction $t \mapsto t^{s-1}$ est continue sur $]0,1]$ et $\vert t^{s-1}\vert = t^{x-1}$ est intégrable
sur $]0,1]$ car $x - 1 > -\frac{1}{2} > -1$. Comme $t \mapsto \frac{t^{s}}{s}$ en est une primitive sur $]0,1]$,

$\int_{0}^{1} t^{s-1}dt = lim_{+} \frac{1 - \epsilon^{s}}{s} = \frac{1}{s},$

$\epsilon\rightarrow0$

car $\vert\epsilon^{s}\vert = \epsilon^{x} \rightarrow 0$ ( $x > 0$).

(b) Les intégrales des $f_{k}$ sont nulles. L'énoncé admet que l'égalité de la Q21 reste valable pour
tout $s$ complexe distinct de $1$ et de partie réelle strictement positive :

$\int_{0}^{1} f_{k}(t)t dt = \frac{1}{s} \frac{1}{k} - \frac{1}{k^{s}} \zeta(s) = 0 (k \geqslant 2),$
$s_{-1} \Bigl( \Bigr)$

puisque $\zeta(s) = 0$.
(c) Le membre de gauche de la Q37. Soit $(\lambda_{k})_{2\leqslant k\leqslant n}$ une famille de réels. Chacune des intégrales
en jeu converge absolument : pour $t \in]0,1]$, $\vert f_{k}(t)t^{s-1}\vert \leqslant \frac{k-1}{k}t^{x-1}$ (Q16 et Q4) et $t \mapsto t^{x-1}$ est
intégrable sur $]0,1]$ car $x - 1 > -1$ ; de même pour $t^{s-1}$ (point (a)). Donc, par linéarité,

$\int_{0}^{1} 1 - \sum_{k=2}^{n}\lambda_{k}f_{k}(t) t dt = \int_{0}^{1} t dt - \sum_{k=2}^{n}\lambda_{k} \int_{0}^{1} f_{k}(t)t dt = \frac{1}{s}.$
$\Bigl( \Bigr) s_{-1} s_{-1} s_{-1}$

(d) Inégalité. La Q37 et la Q11 donnent alors

$2$
$\frac{1}{\vert s\vert^{2}} \leqslant \Vert1 - \sum_{k=2}^{n}\lambda_{k}f_{k}\Vert \times \frac{1}{2x - 1},$

où $\Vert \cdot \Vert$ est la norme du produit scalaire de la partie C et où $2x - 1 > 0$. Donc

$2$
$\Vert1 - \sum_{k=2}^{n}\lambda_{k}f_{k}\Vert \geqslant \frac{2Re(s) - 1}{\vert s\vert^{2}}.$

Cette minoration vaut pour toute famille $(\lambda_{k})$, donc pour celle qui réalise le projeté orthogonal
$\pi_{n}(1) \in G_{n} = Vect(f_{2},...,f_{n})$, pour laquelle le membre de gauche vaut $d_{n}^{2}$ (Q35). D'où

$d_{n}^{2} \vert s\vert^{2} \geqslant 2Re(s) - 1$ pour tout $n \geqslant 2.$

(e) Conclusion. Supposons de plus $lim_{n\rightarrow+\infty} d_{n} = 0$. En faisant tendre $n$ vers $+\infty$ dans l'inégalité
large ci-dessus ( $\vert s\vert$ étant fixé), on obtient

$0 \geqslant 2Re(s) - 1,$ c'est-à-dire $Re(s) \leqslant \frac{1}{2},$

ce qui contredit l'hypothèse $Re(s) > \frac{1}{2}$. L'hypothèse $\zeta(s) = 0$ est donc absurde :

si $n_{\rightarrow}lim_{+\infty}d_{n} = 0,$ alors $\zeta$ (prolongée) ne s'annule en aucun $s /= 1$ tel que $Re(s) > \frac{1}{2}.$

$\square$

**Remarque** (lecture géométrique, parties A-IV et D)**.** L'inégalité encadrée en (d) dit exactement
que $s \in \Delta_{dn}$, au sens de la Q12 — autrement dit que $s$ est hors du disque $\mathcal{D}_{dn}$. Or les $d_{n}$ sont bien
dans $]0,1[$ : d'une part $d_{n} > 0$ car $1 \in/ G_{n}$ (remarque de la Q33) ; d'autre part, $f_{2}$ ne prenant que
les valeurs $0$ et $\frac{1}{2}$ (Q17), on a $f_{2}^{2} = \frac{1}{2}f_{2}$, donc $\Vert f_{2}\Vert^{2} = \frac{1}{2} \int_{0}^{1} f_{2} = \frac{ln2}{4}$ et $(1\vert f_{2}) = \int_{0}^{1} f_{2} = \frac{ln2}{2}$ d'après
la Q26 ; la Q35 avec $e_{2} = f_{2}/\Vert f_{2}\Vert$ donne

$2 2 \sqrt{1 - ln2}$
$d_{2} = 1 - \frac{(1\vert f_{2})}{\Vert f_{2}\Vert^{2}} = 1 - ln2 \approx 0,307,$ donc $d_{n} \leqslant d_{2} = \approx 0,55 < 1.$

Comme $\Delta \subset \Delta_{d}\prime$ dès que $d \leqslant d^{\prime}$ et que $d_{n} \rightarrow 0$, le point $s$ appartient à $\Delta_{d}$ pour tout $d \in]0,1[$,
donc à $\bigcap_{d}^{d}\Delta_{d} = \{Re \leqslant \frac{1}{2}\}$ (Q14) : c'est la même conclusion, lue sur la figure de la partie A.

$Im$

$Re \leqslant 1_{2}$

$s$
$\mathcal{D}d$

$Re$

$dn \downarrow 0 =\Rightarrow \mathcal{D}d_{n}$ **envahit** $\{Re > 1_{2}\}$

$Re(s) = 1_{2}$

Figure 5: Synthèse : si $\zeta(s) = 0$ avec $Re(s) > \frac{1}{2}$, la Q38 impose $s \in \Delta_{dn}$, c'est-à-dire $s$ hors du
disque $\mathcal{D}_{dn}$, pour tout $n$. Quand $d_{n} \rightarrow 0$ ces disques recouvrent le demi-plan $Re(s) > \frac{1}{2}$ : le point $s$
finit par y tomber, d'où la contradiction.

**Commentaire du correcteur.** Le mécanisme est simple mais chaque maillon doit être écrit.
Le calcul $\int_{0}^{1} t^{s-1}dt = \frac{1}{s}$ n'est pas une formalité : c'est lui qui introduit le $\vert s\vert^{2}$ de l'inégalité finale,
et il exige de vérifier $\epsilon^{s} \rightarrow 0$, c'est-à-dire $Re(s) > 0$. Il faut ensuite insister sur le fait que la
minoration vaut pour toutes les familles $(\lambda_{k})$ : sans quoi le passage à $d_{n}$, qui est un minimum, n'est
pas légitime — c'est le point de bascule de toute la partie. Enfin, la conclusion est conditionnelle :
on démontre l'implication « $d_{n} \rightarrow 0 \Rightarrow$ non-annulation », et non la non-annulation elle-même. Écrire
que le problème démontre l'hypothèse de Riemann serait un contresens sur l'énoncé, qui annonce
seulement une « condition suffisante ». Signalons que la réciproque est vraie aussi (théorème de
Nyman-Beurling), mais elle est très largement hors programme et le sujet ne la demande pas.
