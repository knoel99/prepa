# Copie — Mathématiques 1

Concours commun CCINP, session 2026 — épreuve spécifique, filière MP (MP1M1)
Bases de données, fonctions génératrices, et formule sommatoire de Poisson

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a été rédigé à partir du seul sujet et des programmes officiels de MPSI
et de MP (millésime 2021, informatique de tronc commun comprise) : c'est une copie IA, pas un
corrigé du jury. Les blocs « Commentaire du correcteur » signalent les pièges intrinsèques de chaque
question et les exigences du programme; ils n'attribuent aucune statistique ni aucune remarque à
un jury.

**Thème et fil directeur.** Le sujet est composé de deux exercices courts et d'un problème. L'exercice
I interroge une base de données à deux relations en SQL (§3.1 du programme d'informatique commune). L'exercice II établit la stabilité de la loi de Poisson par somme de variables indépendantes, au
moyen des fonctions génératrices et d'un produit de Cauchy. Le problème calcule d'abord l'intégrale
$g(x) = \int_{\mathbb{R}} \frac{x}{x^{2}+t^{2}} e^{it} dt$ — c'est-à-dire, à un changement d'échelle près, la transformée de Fourier de
$t \mapsto 1/(1 + t^{2})$ — puis démontre, dans un cas particulier entièrement guidé, la formule sommatoire
de Poisson, pour en déduire la somme de la série $\sum_{n\in\mathbb{Z}} \frac{1}{1+(x+n)^{2}}$ sous forme close.

Le fil directeur du problème est un même geste, répété deux fois : remplacer un objet global et
inaccessible par une contrainte locale que l'on sait résoudre. En partie I, l'intégrale $g$, qu'aucune
primitive élémentaire ne donne, est identifiée parce qu'elle vérifie l'équation différentielle $y^{\prime\prime}-y = 0$;
deux renseignements qualitatifs (elle est bornée, elle tend vers $\pi$ en $0^{+}$) suffisent alors à fixer les
deux constantes. En parties II et III, la somme sur $\mathbb{Z}$ des translatées de $f$, qu'aucun calcul direct ne
donne, est identifiée parce qu'elle a les mêmes coefficients $c_{k}$ qu'une série trigonométrique explicite
— et ces coefficients se calculent, eux, grâce à la partie I.

**Note de lecture (structure et dépendances).** L'énoncé ne fournit ni barème ni indication de
difficulté; les remarques qui suivent portent sur la seule architecture du sujet, telle qu'elle se lit sur
les quatre pages.
— Les deux exercices sont indépendants du problème et l'un de l'autre. Dans l'exercice II, l'enchaînQe7m. ent Q5 $\rightarrow$ Q6 $\rightarrow$ Q7 $\rightarrow$ Q8 est linéaire : la Q8 est une conséquence de deux lignes des Q6 et

— L'énoncé le dit lui-même : les parties I et II du problème sont indépendantes, la partie III les
utilise toutes les deux. Une partie II entièrement traitée reste donc accessible même si la partie
I a résisté.
— Deux résultats sont des pivots : $g(x) = \pi e^{-x}$ (Q14), qui sert à la Q19 et à elle seule; et $c_{k}(F) =$
$\int_{\mathbb{R}} f(t)e^{-2i\pi kt}dt$ (Q17), qui transforme la Q19 en un simple appel de la partie I. La Q14 elle-même
consomme exactement deux acquis : la borne de la Q10 et la limite de la Q11.
— L'énoncé fournit deux résultats admis (la symétrie $c_{-k}(F) = c_{k}(F)$ et l'injectivité $c_{k}(u) =$
$c_{k}(v) \Rightarrow u = v$). Ils sont à utiliser tels quels : les redémontrer coûte du temps et n'ajoute
rien. En revanche leurs hypothèses (continuité et $1$-périodicité) sont à vérifier au point d'emploi,
et c'est précisément l'objet des Q15, Q16 et Q20.

## Exercice I — Interrogation d'une base de données

Le schéma comporte deux relations liées par une association $1 - \ast$ : un élève effectue zéro, un
ou plusieurs paiements; un paiement se rapporte à un et un seul élève. L'attribut `id_eleve` de
`PAIEMENTS` est la clé étrangère qui référence la clé primaire `id` de `ELEVES`.

ELEVES
PAIEMENTS
id : entier (clé primaire)
id : entier (clé primaire)
$\frac{id_eleve = id}{\ast 1}$ id\_eleve : entier (clé étrangère)
nom : chaîne
prenom : chaîne
montant : entier (euros)
email : chaîne
date\_paiement : chaîne
promo : entier

**Figure 1** – Schéma entité–association de la base : une association $1-\ast$ traduite par la clé étrangère
`PAIEMENTS.id_eleve`. Toutes les jointures de l'exercice sont des équi-jointures sur cette égalité.

**Remarque.** Les quatre requêtes ci-dessous n'utilisent que des constructions figurant explicitement
au §3.1 du programme d'informatique de tronc commun : `SELECT`, `WHERE`, `AS`, `DISTINCT`, `ORDER BY`,
`EXCEPT`, jointure interne `JOIN...ON` (conjonction d'égalités), agrégat `SUM` avec `GROUP BY`, et requête
imbriquée. Elles ont toutes été exécutées sur un moteur SQL avec un jeu de données de test comportant des doublons et des élèves sans paiement.
### Q1

**Stratégie.** Une sélection ( `WHERE`) sur `promo`, une projection sur le seul attribut `email`, et le mot-clé
`DISTINCT` pour supprimer les doublons que la projection fait apparaître.

**Rédaction.**

`SELECT DISTINCT email`
`FROM ELEVES`
`WHERE promo <> 2025;`

**Commentaire du correcteur.** Trois points de vigilance. L'opérateur de différence est `<>` (le
programme liste `=, <>, <, <=, >, >=`); `!=` n'y figure pas. `DISTINCT` est explicitement demandé
par l'énoncé (« sans doublons ») : sans lui, deux élèves homonymes partageant une adresse, ou un
doublon de la table (cf. Q3), seraient listés deux fois. Enfin la clause `WHERE` porte sur `promo`, un
entier : pas de guillemets autour de `2025`.
### Q2

**Stratégie.** Le montant total par élève est un agrégat : on joint les deux tables sur l'égalité
`ELEVES.id = PAIEMENTS.id_eleve`, on regroupe par élève, on somme les montants, et on trie par
`nom` puis `prenom`.

**Rédaction.**
```
SELECT E.nom, E.prenom, SUM(P.montant) AS total
FROM ELEVES AS E JOIN PAIEMENTS AS P ON E.id = P.id_eleve
GROUP BY E.id, E.nom, E.prenom
ORDER BY E.nom, E.prenom;
```

**Commentaire du correcteur.** Le regroupement se fait sur `E.id`, la clé primaire, et non sur
le couple $($ `nom`$,$ `prenom`$)$ : deux élèves homonymes sont deux élèves, et les regrouper fusionnerait
leurs paiements. La norme SQL99, à laquelle le programme se réfère pour les agrégats, impose de
faire figurer dans le `GROUP BY` tous les attributs sélectionnés qui ne sont pas agrégés, d'où les trois
colonnes. Le `ORDER BY` est bien en fin de requête, après le regroupement.
Une limite qu'il faut assumer et signaler : la jointure interne est la seule au programme («
jointures internes $T_{1}$ `JOIN` $T_{2}$ ...»), et un élève n'ayant effectué aucun paiement n'apparaît donc pas
dans le résultat. La lecture correcte de la requête est donc « le total payé par chaque élève ayant
payé ». Faire apparaître les autres avec un total nul exigerait une jointure externe, hors programme;
une sous-requête corrélée les ferait apparaître avec la valeur `NULL`, elle aussi hors programme.
### Q3

**Stratégie.** « Deux lignes identiques à l'exception de `id` » se traduit par une autojointure : on
apparie chaque ligne avec une autre ligne qui coïncide sur les quatre attributs restants et qui en
diffère par l'identifiant.

**Rédaction.**
```
SELECT DISTINCT E1.id, E1.email
FROM ELEVES AS E1 JOIN ELEVES AS E2
ON E1.nom = E2.nom AND E1.prenom = E2.prenom
AND E1.email = E2.email AND E1.promo = E2.promo
WHERE E1.id <> E2.id
ORDER BY E1.id;
```
**Commentaire du correcteur.** Trois pièges, tous éliminatoires si on les manque.
— La condition `E1.id <> E2.id` ne peut pas figurer dans le `ON` : le programme limite les jointures
aux équi-jointures, où la condition est une conjonction d'égalités. Elle va donc dans le `WHERE`.
Sans elle, chaque ligne s'apparie avec elle-même et la requête renvoie toute la table.
— `DISTINCT` est indispensable : si une même ligne est présente en trois exemplaires, chacune d'elles
s'apparie avec les deux autres et serait affichée deux fois.
— La comparaison doit porter sur les quatre autres attributs (nom, prénom, email, promo). Se
contenter de l'email répondrait à une autre question que celle posée.
Variante acceptable, avec une requête imbriquée et un filtrage d'agrégat, qui a l'avantage de dire
littéralement « au moins deux lignes » :

`SELECT E.id, E.email`
`FROM ELEVES AS E`
```
JOIN (SELECT nom, prenom, email, promo FROM ELEVES
GROUP BY nom, prenom, email, promo HAVING COUNT(*) >= 2) AS D
ON E.nom = D.nom AND E.prenom = D.prenom
AND E.email = D.email AND E.promo = D.promo
ORDER BY E.id;
```
Les deux requêtes renvoient exactement le même résultat sur un jeu de test contenant un doublon et
un triplon. En revanche, un `GROUP BY` seul, sans jointure, ne permet pas d'afficher `id` : cet attribut
n'est ni agrégé ni constant dans un groupe.

### Q4

**Stratégie.** « N'avoir effectué aucun paiement », c'est appartenir à l'ensemble des identifiants
d'élèves privé de l'ensemble des identifiants apparaissant dans `PAIEMENTS` : c'est une différence ensembliste, et EXCEPT est au programme.

**Rédaction.**

`SELECT id FROM ELEVES`
`EXCEPT`
```
SELECT id_eleve FROM PAIEMENTS;
```
**Commentaire du correcteur.** L'erreur naturelle consiste à chercher une jointure : aucune jointure interne ne peut exprimer une non-existence, puisqu'une jointure ne produit que des lignes
appariées. Les deux `SELECT` doivent avoir le même nombre de colonnes et des domaines compatibles,
ce qui est le cas (un entier de chaque côté); `EXCEPT` élimine de surcroît les doublons, ce qui est ici
souhaitable.
## Exercice II — Fonctions génératrices
### Q5

**Stratégie.** La série définissant $G_{X}$ est une série entière dont les coefficients forment une loi de
pdroonbnaeblialitcéon: vilesrgsoennctepaobsistoifluseetsudrels'ionmtemrveal $1$ l.eLfearmdoém, binoartnieosnc $\vert$ o $P$ m $(X$ pri $=$ ses $n$.$)t^{n}\vert \leqslant P(X = n)$ pour $\vert t\vert \leqslant 1$

**R** un **éd** sy **a** s **c** t **t** è **i** m **o** e **n.** comLpalevtardia'ébvléen $X$ emeesnttsà:valeurs dans $\mathbb{N}$, donc la famille d'événements $\bigl((X = n)\bigr)_{n\in\mathbb{N}}$ est

$\sum_{n=0}^{+\infty}P(X = n) = P(\Omega) = 1,$

et en particulier cette série à termes positifs converge.
Soit $t \in [-1,1]$. Pour tout $n \in \mathbb{N}$,

$\vert P(X = n)t^{n}\vert = P(X = n)\vert t\vert^{n} \leqslant P(X = n),$

cApouinnisvsqeiur $G$ gee $\vert t$ a $(\vert t$ b $\leqslant)$ soe $1$ slutemtbei $P$ enn $($ t $X$,ddé $=$ ofinn $n$ cie$)$ c $\geqslant$ pono $0$ uv.errPtgaoeru(tctoo $t$ mu $\in$ tpe $[$ a$-$ rsaé $1$ ri$,$ si $1$ eo$]$ n.abdseosléurmieesnàt tceornmveesrgpeonstietifdse, lraéeslésrieest $\sum$ co $P$ n $($ v $X$ erg $=$ en $n$ t$)$ e $t\square)^{n}$.

$X$

**Commentaire du correcteur.** Le point délicat est le fermé $[-1,1]$. Dire « c'est une série entière,
donc sa somme est définie sur l'intervalle ouvert de convergence » ne donne rien en $t = \pm1$, et le rayon
peut valoir exactement $1$ (c'est le cas de la loi géométrique). C'est la domination par $P(X = n)$,
terme général d'une série convergente, qui couvre les deux bornes — et elle donne au passage la
convergence normale sur $[-1,1]$, donc la continuité de $G_{X}$ sur ce segment. Deux contrôles gratuits
à garder en tête : $G_{X}(1) = 1$ et $\vert G_{X}(t)\vert \leqslant 1$ sur $[-1,1]$.

### Q6

**Stratégie.** Reporter la loi de Poisson dans la définition et reconnaître la série exponentielle, dont
le rayon de convergence est infini.

**Rédaction.** Si $X \hookleftarrow\rightarrow \mathcal{P}(\lambda)$ avec $\lambda > 0$, alors $X(\Omega) = \mathbb{N}$ et $P(X = n) = e^{-\lambda}\frac{\lambda^{n}}{n!}$ pour tout $n \in \mathbb{N}$.

Pour $t \in [-1,1]$ (et même pour tout $t$ réel) :

$+\infty +\infty$
$G_{X}(t) = \sum_{n=0}^{-\lambda}e \frac{\lambda^{n}}{n!} t^{n} = e\sum_{n=0}^{-\lambda} \frac{(\lambda t)^{n}}{n!} = e^{-\lambda} e^{\lambda t},$

la série exponentielle étant de rayon de convergence infini, ce qui légitime le calcul pour tout $t$. D'où

$\forall t \in \mathbb{R}, G_{X}(t) = e^{\lambda(t-1)}$

$\square$

**Commentaire du correcteur.** Le facteur $e^{-\lambda}$ est une constante : il sort de la somme, il ne se
combine pas avec $t$. Contrôles de cohérence : $G_{X}(1) = e^{0} = 1$ (c'est $\sum P(X = n)$), et $G_{X}^{\prime}(1) =$
$\lambda e^{0} = \lambda = E(X)$, ce qui est bien l'espérance d'une loi de Poisson de paramètre $\lambda$. Enfin l'énoncé dit
« rappeler et démontrer » : donner la formule sans le calcul, ou sans citer le développement en série
entière de l'exponentielle, ne répond qu'à la moitié de la question.
### Q7

**Stratégie.** Sur $]-1,1[$, les deux séries entières $\sum P(X = n)t^{n}$ et $\sum P(Y = n)t^{n}$ convergent absolument : le théorème du produit de Cauchy s'applique et donne une série entière dont le coefficient
d'indice $n$ est $\sum_{k=0}^{n} P(X = k)P(Y = n-k)$. Il reste à reconnaître dans ce coefficient $P(X +Y = n)$,
ce qui se fait en deux temps : l'indépendance transforme le produit en probabilité d'une intersection,
puis la décomposition de l'événement $(X + Y = n)$ en réunion disjointe finie permet de sommer.

**Rédaction.** Posons $a_{n} = P(X = n)$ et $b_{n} = P(Y = n)$ pour $n \in \mathbb{N}$. D'après la Q5, les séries
entières $\sum a_{n}t^{n}$ et $\sum b_{n}t^{n}$ ont un rayon de convergence supérieur ou égal à $1$, et elles convergent
absolument pour tout $t$ tel que $\vert t\vert \leqslant 1$. $n n$

Soit $t \in ]-1,1[$. Les deux séries $\sum a_{n}t$ et $\sum b_{n}t$ étant absolument convergentes, le théorème
du produit de Cauchy de deux séries entières s'applique : la série $\sum c_{n}t^{n}$, avec

$c_{n} = \sum_{k=0}^{n}a_{k} b_{n-k},$

converge et $\Bigl( \Bigr)\Bigl( \Bigr)$
$\sum_{n=0}^{+\infty}a_{n}t^{n} \sum_{n=0}^{+\infty}b_{n}t^{n} = \sum_{n=0}^{+\infty}c_{n}t^{n}.$

Identifions $c_{n}$. Soit $n \in \mathbb{N}$ fixé. Pour $0 \leqslant k \leqslant n$, les variables $X$ et $Y$ étant indépendantes,

$a_{k} b_{n-k} = P(X = k)P(Y = n - k) = P\bigl((X = k) \cap (Y = n - k)\bigr).$

De plus, $X$ et $Y$ étant à valeurs dans $\mathbb{N}$, l'événement $(X + Y = n)$ se décompose en la réunion
disjointe et finie
$(X + Y = n) = \bigsqcup_{k=0}^{n}\bigl((X = k) \cap (Y = n - k)\bigr)$

(si $X + Y = n$ alors $X = k$ pour un unique $k \in \{0,...,n\}$, car $X \geqslant 0$ et $Y = n - X \geqslant 0$). Par
additivité de la probabilité sur une réunion disjointe finie,

$c_{n} = \sum_{k=0}^{n}P\bigl((X = k) \cap (Y = n - k)\bigr) = P(X + Y = n).$

Enfin $X + Y$ est à valeurs dans $\mathbb{N}$, donc $\sum_{n} P(X + Y = n)t^{n} = G_{X+Y} (t)$. En conclusion :

$\forall t \in ]-1,1[, G_{X+Y} (t) = G_{X}(t)G_{Y} (t).$

$\square$

**Commentaire du correcteur.** L'indépendance sert une fois et une seule, à la factorisation
$P(X = k)P(Y = n - k) = P(X = k, Y = n - k)$; l'égalité est fausse sans elle, et une copie
qui ne dit pas où l'hypothèse est employée n'a pas répondu. Second point de rigueur : la décomposition de $(X + Y = n)$ est une réunion finie précisément parce que $X$ et $Y$ sont à valeurs dans
$\mathbb{N}$; si elles étaient à valeurs dans $\mathbb{Z}$, la somme sur $k$ serait bilatère et l'argument tomberait. En-
fin, l'énoncé impose la méthode (« en utilisant un produit de Cauchy ») : la formule de transfert
$G_{X+Y} (t) = E(t^{X+Y} ) = E(t^{X}t^{Y} ) = E(t^{X})E(t^{Y} )$ est une preuve alternative correcte, mais elle ne
répond pas à la question posée.
### Q8

**Stratégie.** Multiplier les deux fonctions génératrices obtenues en Q6, reconnaître la fonction génératrice d'une loi de Poisson, et conclure par l'unicité des coefficients d'un développement en série
entière — c'est-à-dire par le fait que $G_{Z}$ détermine la loi de $Z$.

**Rédaction.** $X$ et $Y$ sont indépendantes, à valeurs dans $\mathbb{N}$, de lois $\mathcal{P}(\lambda)$ et $\mathcal{P}(\mu)$ avec $\lambda > 0$ et
$\mu > 0$. La variable $Z = X +Y$ est à valeurs dans $\mathbb{N}$. D'après la Q7 puis la Q6, pour tout $t \in ]-1,1[$ :

$G_{Z}(t) = G_{X}(t)G_{Y} (t) = e^{\lambda(t-1)} e^{\mu(t-1)} = e^{(\lambda+\mu)(t-1)}.$

Développons ce dernier membre en série entière :

$+\infty$
$e^{(\lambda+\mu)(t-1)} = e\sum_{n=0}^{-(\lambda+\mu)} \frac{(\lambda + \mu)^{n}}{n!} t^{n}.$

Ainsi les deux séries entières $\sum P(Z = n)t^{n}$ et $\sum^{-(\lambda+\mu)}e \frac{(\lambda+\mu)^{n}}{n!}t^{n}$ ont la même somme sur $]-1,1[$,
donc sur un voisinage de $0$ : par unicité des coefficients d'un développement en série entière, elles
ont les mêmes coefficients. Donc

$\forall n \in \mathbb{N}, P(Z = n) = e^{-(\lambda+\mu)}\frac{(\lambda + \mu)^{n}}{n!},$ c'est-à-dire $Z = X + Y \hookleftarrow\rightarrow \mathcal{P}(\lambda + \mu).$

$\square$

**Remarque.** Contrôle direct, sans fonction génératrice, par la formule de convolution obtenue au
passage en Q7 : pour $n \in \mathbb{N}$,

$P(Z = n) = \sum_{k=0}^{-\lambda}^{n}e \frac{\lambda^{k}}{k!} e^{-\mu}\frac{\mu^{n-k}}{(n - k)!} = \frac{e^{-(\lambda+\mu)}}{n!} \sum_{k=0}^{n}\bigl(nk\bigr)\lambda^{k}\mu^{n-k} = e^{-(\lambda+\mu)}\frac{(\lambda + \mu)^{n}}{n!}$

par la formule du binôme de Newton. Les deux voies concordent.

**Commentaire du correcteur.** Il ne suffit pas d'écrire $G_{Z}(t) = e^{(\lambda+\mu)(t-1)}$ et de conclure « donc
$Z$ suit une loi de Poisson de paramètre $\lambda + \mu$ » : l'implication repose sur le fait qu'une variable à
valeurs dans $\mathbb{N}$ est caractérisée par sa fonction génératrice, résultat qui figure au programme mais
qu'il faut invoquer explicitement (ou, ce qui revient au même et est plus élémentaire, identifier les
coefficients des deux développements en série entière). Autre vigilance : les paramètres $\lambda$ et $\mu$ sont
strictement positifs, donc $\lambda + \mu > 0$ et la loi $\mathcal{P}(\lambda + \mu)$ est bien définie.

$0.25 XY \hookleftarrow\hookleftarrow\rightarrow\rightarrow \mathcal{P}\mathcal{P}((32))$

$)n 0.2 Z = X + Y \hookleftarrow\rightarrow \mathcal{P}(5)$

$\cdot= 0.15$
$($
$P 0.1$

$5 \cdot 10^{-2}$

$0$
$0 1 2 3 4 5 6 7 8 9 10 11$
$n$

**Figure 2** – Illustration de la Q8 pour $\lambda = 2$ et $\mu = 3$ : la loi de $Z = X + Y$ (barres noires) est la
convolée des deux premières, et c'est encore une loi de Poisson, de paramètre $\lambda+\mu = 5$. Le mode se
déplace de $1$– $2$ et $2$– $3$ vers $4$– $5$.
## Problème — Partie I : calcul d'une intégrale

Dans toute cette partie on note, pour $x > 0$ et $t \in \mathbb{R}$,

$\varphi(x,t) = \frac{x}{x^{2} + t^{2}},$ de sorte que $g(x) = \int_{-\infty}^{+\infty} \varphi(x,t)e^{it} dt.$
### Q9

**Stratégie.** Il s'agit d'établir l'intégrabilité sur $\mathbb{R}$ de la fonction $t \mapsto \varphi(x,t)e^{it}$, à $x > 0$ fixé :
continuité sur $\mathbb{R}$, puis comparaison en $\pm\infty$ à une intégrale de Riemann convergente.

**Rédaction.** Soit $x > 0$ fixé et $h_{x} : t \mapsto \frac{x}{x^{2} + t^{2}} e^{it}$.

— $h_{x}$ est continue sur $\mathbb{R}$ : le dénominateur $x^{2}+t^{2}$ est minoré par $x^{2} > 0$, donc ne s'annule pas (c'est
ici, et seulement ici, que l'hypothèse $x > 0$ sert), et $t \mapsto e^{it}$ est continue.
— Pour tout $t \in \mathbb{R}$, $\vert h_{x}(t)\vert = \frac{x}{x^{2} + t^{2}}$ car $\vert e^{it}\vert = 1$ ( $t$ réel). Or, quand $\vert t\vert \rightarrow +\infty$,

$\frac{x}{x^{2} + t^{2}} \sim \frac{x}{t^{2}},$

et $t \mapsto 1/t^{2}$ est intégrable sur $[1,+\infty[$ et sur $]-\infty,-1]$ (intégrale de Riemann d'exposant $2 > 1$).
Pcoanrticnoumepsaurrailseosnegdmeefnotnc $[-$ tio $1$ n$,1$ s$]$ p, o $h$ siteivstesi,nt $\vert h$ é $g_{x}$ r $\vert$ aebslteisnutrég $\mathbb{R}$ ra.ble au voisinage de $\pm\infty$; comme $h_{x}$ est
$x$
L'intégrale définissant $g(x)$ est donc absolument convergente : $g$ est bien définie sur $]0,+\infty[$. $\square$

**Commentaire du correcteur.** La fonction est à valeurs complexes : « bien définie » signifie ici
l«ientidéngétnéragolrmeasbinlpeaatr»et,uiercl'lenesset.-sàL'-aednirnrôeulle $\int$ ed $\vert$ j $h$ e $a^{x}$ ml $\vert$'ah $<$ iysp $+$ (op $\infty$ tohuè;sreo $x$ n $x=$ n $>$ e $0$ p $0$,elmu'itnértpiéatgesrapdna'êdrtlereern'sdeoesutcliopgnanvséedr:géeefilnnlecieaesnpsau $t$ rre $=$ crào $0$ il)saseaftnociqseuqedue $x$ es

parcourt un ouvert, ce qui sera indispensable aux Q12 et Q13 pour dériver par rapport à $x$. Enfin
$\vert e^{it}\vert = 1$ n'est vrai que parce que $t$ est réel : c'est l'observation qui sert dans toute la partie.
### Q10

**Stratégie.** Le changement de variable $t = xu$ est licite car, $x > 0$ étant fixé, $u \mapsto xu$ est une
bijection de classe $\mathcal{C}^{1}$ strictement croissante de $\mathbb{R}$ sur $\mathbb{R}$. Il fait disparaître $x$ du dénominateur, et la
majoration de $\vert g\vert$ devient immédiate, avec une borne indépendante de $x$.

**Rédaction.** Soit $x > 0$. La fonction $\phi : u \mapsto xu$ est de classe $\mathcal{C}^{1}$, strictement croissante, et réalise
une bijection de $\mathbb{R}$ sur $\mathbb{R}$; de plus $t \mapsto h_{x}(t)$ est continue et son intégrale converge (Q9). Le théorème
de changement de variable pour les intégrales sur un intervalle donne donc, avec $t = \phi(u) = xu$,
$dt = xdu$ :

$g(x) = \int_{-\infty}^{+\infty} \frac{x}{x^{2} + x^{2}u^{2}} e^{ixu} xdu = \int_{-\infty}^{+\infty} \frac{x^{2}}{x^{2}(1 + u^{2})} e^{ixu} du = \int_{-\infty}^{+\infty} \frac{e^{ixu}}{1 + u^{2}} du.$

(La simplification par $x^{2}$ est licite car $x > 0$.)

On en déduit la bornitude : pour tout $x > 0$,

$\vert g(x)\vert \leqslant \int_{-\infty}^{+\infty} \frac{\vert e^{ixu}\vert}{1 + u^{2}} du = \int_{-\infty}^{+\infty} \frac{du}{1 + u^{2}} = \Bigl[arctanu\Bigr]_{-\infty}^{+\infty} = \frac{\pi}{2} - \Bigl( - \frac{\pi}{2}\Bigr) = \pi,$

epnasudtieli $x$ san: t l'inégalité triangulaire pour les intégrales et $\vert e^{ixu}\vert = 1$ ( $xu$ réel). La borne $\pi$ ne dépend

$\forall x > 0, g(x) = \int_{-\infty}^{+\infty} \frac{e^{ixu}}{1 + u^{2}}du$ et $\vert g(x)\vert \leqslant \pi.$

$\square$

**Commentaire du correcteur.** « $g$ est bornée sur $]0,+\infty[$ » exige une majoration uniforme :
uplenueipsaqmruaa'mejlolèretaretexiop $x$ nlonds'euesettnypp $0$ l $e^{+}$ us. $\vert g$ Cq $($ u $x$'ee$)$ s $\vert$ td $\leqslant$ taonu $\pi$ st$/$ l $x$ l''eixn(qptéuorenêetln'dotneielloaleb,ftoideremndmeraooibdttueelnneu $1$ se'.y:Dapeprureèxnsadlneéttcamhilaasnl)dgeenmeréeddnétamcdtoeionvntarerqiuarbieelnele,,

programme demande : citer la bijection $\mathcal{C}^{1}$ strictement monotone (c'est l'énoncé exact du théorème
de changement de variable pour des intégrales impropres), et ne pas oublier le facteur $dt = xdu$.
### Q11

**Stratégie.** Sur la forme de la Q10, la limite en $0^{+}$ est une interversion limite/intégrale : c'est le
théorème de convergence dominée. Comme celui-ci s'énonce pour des suites de fonctions, on passe
par la caractérisation séquentielle de la limite.

**Rédaction.** Soit $(x_{p})_{p\in\mathbb{N}}$ une suite quelconque d'éléments de $]0,+\infty[$ convergeant vers $0$. Posons,
pour $p \in \mathbb{N}$ et $u \in \mathbb{R}$,
$f_{p}(u) = \frac{e^{ixpu}}{1 + u^{2}}.$

— Continuité : chaque $f_{p}$ est continue sur $\mathbb{R}$, donc continue par morceaux.

— Convergence simple : pour $u \in \mathbb{R}$ fixé, $x_{p}u \rightarrow 0$, donc par continuité de l'exponentielle complexe,
$f_{p}(u) \rightarrow \frac{1}{1 + u^{2}}$, fonction continue sur $\mathbb{R}$.

— Domination : pour tous $p$ et $u$, $\vert f_{p}(u)\vert = \frac{1}{1 + u^{2}} =: \theta(u)$, et $\theta$ est positive, continue et intégrable

sur $\mathbb{R}$ (d'intégrale $\pi$, calculée en Q10). La domination est indépendante de $p$.

Le théorème de convergence dominée s'applique :
$g(x_{p}) = \int_{-\infty}^{+\infty} f_{p}(u)du -_{p}-_{\rightarrow}-_{+}-_{\infty}\rightarrow \int_{-\infty}^{+\infty} \frac{du}{1 + u^{2}} = \pi.$

Ceci vaut pour toute suite $(x_{p})$ de $]0,+\infty[$ tendant vers $0$; par caractérisation séquentielle de la
limite,
$lim_{+} g(x) = \pi.$
$x\rightarrow0$
$\square$

**Commentaire du correcteur.** Deux exigences. D'abord, la domination doit être faite par une
fidnoendccisotpinoevnnesrdagebeln $u$ ec.seEedunolsemu, iiitnneéd,eélpedeupnadpsarsonagtgereadmpuamrpeaurpnaoemrtsèeutristeue:raidrcbeisict'rseausiitrteeimsndm'eeéstdfoipanatcstciaournnse $\vert$, $e^{i}$ c $e^{x}$ o $t^{p}q^{u}$ cu $\vert$'ee $=$ sttt $1$ el,raimecaa:irslaecl'ttééhcrériisoraretèimeosnet

séquentielle qui transfère le résultat à une limite de la variable réelle $x$.
On notera enfin que sur la forme initiale de $g$ la limite serait illisible (l'intégrande tend simplement
vers $0$ pour $t /= 0$ alors que l'intégrale tend vers $\pi$ : la masse se concentre en $t = 0$, aucune domination
n'est possible). Passer par la Q10 n'est donc pas un confort mais une nécessité.
### Q12

**Stratégie.** Régularité d'une intégrale à paramètre. Attention au choix de la forme : il faut travailler
sur la forme initiale, car dériver la forme de la Q10 par rapport à $x$ fait apparaître $ue^{ixu}/(1 + u^{2})$,
qui n'est pas intégrable sur $\mathbb{R}$. On vérifie donc les hypothèses du théorème de classe $\mathcal{C}^{2}$ sur $h(x,t) =$
$\varphi(x,t)e^{it}$, avec une domination sur tout segment de $]0,+\infty[$.

**Rédaction.** Posons $h(x,t) = \frac{x}{x^{2} + t^{2}}e^{it}$ pour $(x,t) \in ]0,+\infty[ \times \mathbb{R}$.

(i) Intégrabilité en $t$ à $x$ fixé. C'est la Q9 : $t \mapsto h(x,t)$ est continue et intégrable sur $\mathbb{R}$ pour tout
$x > 0$.
(ii) Régularité en $x$ à $t$ fixé. Pour $t \in \mathbb{R}$ fixé, $x \mapsto x/(x^{2} + t^{2})$ est une fraction rationnelle en $x$
dont le dénominateur ne s'annule pas sur $]0,+\infty[$ (il vaut au moins $x^{2} > 0$) : elle est de classe $\mathcal{C}^{\infty}$,
donc $\mathcal{C}^{2}$. Un calcul direct donne
$\frac{\partial h}{\partial x}(x,t) = \frac{t^{2} - x^{2}}{(x^{2} + t^{2})^{2}} e^{it}, \frac{\partial^{2}h}{\partial x^{2}}(x,t) = \frac{2x^{3} - 6xt^{2}}{(x^{2} + t^{2})^{3}} e^{it}.$

(iii) Intégrabilité de la dérivée première. Pour $x > 0$ fixé et $t /= 0$,

$\vert\frac{\partial h}{\partial x}(x,t)\vert = \frac{\vert t^{2} - x^{2}\vert}{(x^{2} + t^{2})^{2}} \leqslant \frac{t^{2} + x^{2}}{(x^{2} + t^{2})^{2}} = \frac{1}{x^{2} + t^{2}} \leqslant \frac{1}{t^{2}},$

donc $t \mapsto \partial_{x}h(x,t)$, continue sur $\mathbb{R}$, est intégrable sur $\mathbb{R}$ (même comparaison de Riemann qu'en Q9).
(iv) Domination de la dérivée seconde sur tout segment. Soit $[a,b] \subset ]0,+\infty[$, avec $0 < a \leqslant b$.
Pour $x \in [a,b]$ et $t \in \mathbb{R}$ :

$\vert\frac{\partial^{2}h}{\partial x^{2}}(x,t)\vert = \frac{\vert2x^{3} - 6xt^{2}\vert}{(x^{2} + t^{2})^{3}} \leqslant \frac{2x^{3} + 6xt^{2}}{(x^{2} + t^{2})^{3}} \leqslant \frac{6x(x^{2} + t^{2})}{(x^{2} + t^{2})^{3}} = \frac{6x}{(x^{2} + t^{2})^{2}} \leqslant \frac{6b}{(a^{2} + t^{2})^{2}} =: \Phi_{a,b}(t),$

où l'on a utilisé $2x^{3} \leqslant 6x \cdot x^{2}$ et $6xt^{2} \leqslant 6xt^{2}$. La fonction $\Phi_{a,b}$ est positive, continue sur $\mathbb{R}$ et
intégrable (elle est équivalente à $6b/t^{4}$ en $\pm\infty$), et elle ne dépend pas de $x$.
D'après le théorème de régularité $\mathcal{C}^{k}$ des intégrales à paramètre (appliqué avec $k = 2$, la domination étant vérifiée sur tout segment de $]0,+\infty[$, ce qui suffit puisque être de classe $\mathcal{C}^{2}$ est une
propriété locale), $g$ est de classe $\mathcal{C}^{2}$ sur $]0,+\infty[$ et

$\forall x > 0, g^{\prime\prime}(x) = \int_{-\infty}^{+\infty} \frac{\partial^{2}h}{\partial x^{2}}(x,t)dt = \int_{-\infty}^{+\infty} \frac{\partial^{2}}{\partial x^{2}}\bigl(\frac{x}{x^{2} + t^{2}}\bigr)e^{it} dt.$

$\square$

**Commentaire du correcteur.** La domination est locale et ne peut pas être globale : la majoration
os $\mathcal{C}$ e $b_{2}$ rtaeeisnttudleoa,n $6$ mc $x$ êf$/$ am $($ u $x$ e $x^{2}$, $+$;lale $t^{2}$ rp$)é^{2}$ rgo,ugvlraaaurmittém $6/$ ée $x$ tp $a^{3}$ nreétnvlo $t$ oic $=$ tael $0$ xe.pelticeixtepmloesnetqluaavnédri $x$ fic $\rightarrow$ ati $0o^{+}$ n.sÉucrrtioreut«soengmdoenmti,neetsluarco$]0$ n$,$ c $+$ lu $\infty$ sio $[$ n»

parSreacpopnodrtpàiè $x$ gee,sptl $\int$ us $iu$ co $eû_{ix}t_{u}$ e$/$ u $($ x $1 +$: c $uh_{2}$ o$)$ i $d$ si $u$ r,ldaomntaul'vinatiésegrfaonrdmeeedsted $g$ e. mSuordu $\int$ le $e^{i}\vert^{x}u^{u}\vert//\left(11++ uu_{2}^{2}\right)d\sim u$, $1$ l$/$ a $\vert u$ d $\vert$ é:rinvoéne

intégrable. La forme de la Q10 sert à borner et à passer à la limite (Q10, Q11), la forme initiale sert
à dériver (Q12, Q13) — il faut savoir alterner.
### Q13

**Stratégie.** Le calcul des deux dérivées secondes montre que $\varphi$ est harmonique : leur somme est
nulle. On transfère alors, sous l'intégrale, la dérivation en $x$ en une dérivation en $t$; deux intégrations
par parties (sur un segment, puis passage à la limite) font tomber les dérivées sur $e^{it}$, qui vérifie
$(e^{it})^{\prime\prime} = -e^{it}$. Le double changement de signe redonne $g$.

**Rédaction.** Calcul de la somme des deux dérivées secondes. Soit $(x,t) \in ]0,+\infty[ \times \mathbb{R}$; posons
$D = x^{2} + t^{2} > 0$. $\Bigl( \Bigr)$
$\frac{\partial}{\partial x} \frac{x}{D} = \frac{D - x \cdot 2x}{D^{2}} = \frac{t^{2} - x^{2}}{D^{2}},$

puis $\Bigl( \Bigr)$
$\frac{\partial^{2}}{\partial x^{2}} \frac{x}{D} = \frac{-2xD^{2} - (t^{2} - x^{2}) \cdot 2D \cdot 2x}{D^{4}} = \frac{-2xD - 4x(t^{2} - x^{2})}{D^{3}},$

soit $\bigl( \bigr)$
$\frac{\partial^{2}}{\partial x^{2}} \frac{x}{x^{2} + t^{2}} = \frac{-2x^{3} - 2xt^{2} - 4xt^{2} + 4x^{3}}{(x^{2} + t^{2})^{3}} = \frac{2x^{3} - 6xt^{2}}{(x^{2} + t^{2})^{3}}.$

De même,

$\frac{\partial}{\partial t} \Bigl(\frac{x}{D}\Bigr) = \frac{-2xt}{D^{2}}, \frac{\partial^{2}}{\partial t^{2}} \Bigl(\frac{x}{D}\Bigr) = \frac{-2xD^{2} + 2xt \cdot 2D \cdot 2t}{D^{4}} = \frac{-2xD + 8xt^{2}}{D^{3}} = \frac{-2x^{3} - 2xt^{2} + 8xt^{2}}{(x^{2} + t^{2})^{3}},$

soit $\bigl( \bigr)$
$\frac{\partial^{2}}{\partial t^{2}} \frac{x}{x^{2} + t^{2}} = \frac{6xt^{2} - 2x^{3}}{(x^{2} + t^{2})^{3}}.$

En additionnant :

$\forall(x,t) \in ]0,+\infty[ \times \mathbb{R}, \frac{\partial^{2}}{\partial x^{2}} \bigl(\frac{x}{x^{2} + t^{2}}\bigr) + \frac{\partial^{2}}{\partial t^{2}} \bigl(\frac{x}{x^{2} + t^{2}}\bigr) = 0.$

Conséquence : $g^{\prime\prime} - g = 0$. Fixons $x > 0$ et posons $\psi(t) = \varphi(x,t) = \frac{x}{x^{2} + t^{2}}$, fonction de classe

$\mathcal{C}^{\infty}$ sur $\mathbb{R}$. D'après la Q12 puis l'identité ci-dessus,

$g^{\prime\prime}(x) = \int_{-\infty}^{+\infty} \frac{\partial^{2}\varphi}{\partial x^{2}}(x,t)e^{it}dt = -\int_{-\infty}^{+\infty} \psi^{\prime\prime}(t)e^{it} dt.$

Les trois fonctions $\psi$, $\psi^{\prime}$ et $\psi^{\prime\prime}$ sont continues et intégrables sur $\mathbb{R}$ : d'après les expressions ci-dessus,
t $\psi$ r $($ o $t$ i$)$ s $\sim$ int $x$ ég$/$ r $ta^{2}$ l,e $\psi s^{\prime}$ q $($ u $t)$ i s $\sim$ uiv$-$ e $2$ n $x$ t$/$ c $to^{3}$ nevter $\psi$ g $e^{\prime\prime}$ n $(t$ t$)$ d $\sim$ on $6$ c $x$ a$/$ b $ts^{4}$ olquumanendt. $\vert t\vert \rightarrow +\infty$ (comparaison de Riemann). Les

Soit $A > 0$. Deux intégrations par parties sur le segment $[-A,A]$, licites car tous les facteurs
sont de classe $\mathcal{C}^{1}$ :

$\int_{-A}^{A} \psi^{\prime\prime}(t)e^{it}dt = \Bigl[\psi^{\prime}(t)e^{it}\Bigr]_{-A}^{A} - i\int_{-A}^{A} \psi^{\prime}(t)e^{it}dt, \int_{-A}^{A} \psi^{\prime}(t)e^{it}dt = \Bigl[\psi(t)e^{it}\Bigr]_{-A}^{A} - i\int_{-A}^{A} \psi(t)e^{it}dt.$

En combinant, et puisque $-i \times (-i) = i^{2} = -1$ :

$\int_{-A}^{A} \psi^{\prime\prime}(t)e^{it}dt = \Bigl[\psi^{\prime}(t)e^{it}\Bigr]_{-A}^{A} - i\Bigl[\psi(t)e^{it}\Bigr]_{-A}^{A} - \int_{-A}^{A} \psi(t)e^{it}dt.$

Or $\vert e^{\pm iA}\vert = 1$, $\psi(\pm A) = \frac{x}{x^{2} + A^{2}} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$ et $\psi^{\prime}(\pm A) = \frac{\mp2xA}{(x^{2} + A^{2})^{2}} -_{A}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 0$ : les deux crochets

tendent vers $0$. En faisant tendre $A$ vers $+\infty$ (les intégrales convergent) :

$\int_{-\infty}^{+\infty} \psi^{\prime\prime}(t)e^{it}dt = -\int_{-\infty}^{+\infty} \psi(t)e^{it}dt = -g(x).$

Finalement $g^{\prime\prime}(x) = -\bigl( - g(x)\bigr) = g(x)$, c'est-à-dire

$g^{\prime\prime} - g = 0$ sur $]0,+\infty[.$

$\square$

**Commentaire du correcteur.** L'identité de la première partie de la question n'est pas décorative : elle dit que $(x,t) \mapsto x/(x^{2} + t^{2})$ est harmonique, et c'est elle qui autorise à échanger « dériver
deux fois en $x$ » contre « dériver deux fois en $t$ ». C'est le seul moyen de faire porter les dérivées sur
$e^{it}$, dont on sait qu'elle est solution de $y^{\prime\prime} = -y$.

Deux points de rigueur à ne pas escamoter : on intègre par parties sur un segment puis on passe à
la limite (l'intégration par parties directe sur une intégrale impropre suppose que l'on ait déjà montré
que le crochet a une limite finie); et il faut vérifier séparément que les trois intégrales convergent, ce
qui se lit sur les équivalents en $\pm\infty$. Erreur de signe classique : la deuxième intégration par parties
fait apparaître $(-i)^{2} = -1$, donc un $-\int \psi e^{it}$, et non $+$; le signe final de l'équation différentielle en
dépend entièrement.
### Q14

**Stratégie.** Résoudre l'équation différentielle linéaire homogène du second ordre à coefficients
constants, puis fixer les deux constantes à l'aide des deux renseignements obtenus : $g$ est bornée
(Q10), et $g(x) \rightarrow \pi$ quand $x \rightarrow 0^{+}$ (Q11).

**Rédaction.** L'équation $y^{\prime\prime} - y = 0$ est une équation différentielle linéaire du second ordre, homogène, à coefficients constants, sur l'intervalle $I = ]0,+\infty[$. Son équation caractéristique $r^{2} - 1 = 0$ a
pour racines $1$ et $-1$, réelles et distinctes. L'ensemble de ses solutions à valeurs complexes sur $I$ est
donc le plan vectoriel
$\bigl\{x \mapsto Ae^{x} + B e^{-x} ; (A,B) \in \mathbb{C}^{2}\bigr\}.$

D'après la Q13, il existe $(A,B) \in \mathbb{C}^{2}$ tel que $g(x) = Ae^{x} + Be^{-x}$ pour tout $x > 0$.

Détermination de $A$ par la bornitude (Q10). Supposons $A /= 0$. Pour $x > 0$, l'inégalité triangulaire
donne
$\vert g(x)\vert \geqslant \vert A\vert e^{x} - \vert B\vert e^{-x} \geqslant \vert A\vert e^{x} - \vert B\vert -_{x}-_{\rightarrow}-_{+}-_{\infty}\rightarrow +\infty,$

ce qui contredit $\vert g\vert \leqslant \pi$ sur $]0,+\infty[$ (Q10)$._{+}$ Donc $A = 0_{-}$ e $t_{x}g(x) = B e^{-x}$. $+$

cettDe élitmerimteinvaatuiton $\pi$ dde'a $B$ prèpsarlalaQ1li1m:it $B$ e $=$ en $\pi0$. (Q11). $Be \rightarrow B$ quand $x \rightarrow 0$ par continuité, et

Conclusion :
$\forall x > 0, g(x) = \int_{-\infty}^{+\infty} \frac{x}{x^{2} + t^{2}} e^{it} dt = \pi e^{-x}.$

$\square$

**Remarque.** $g$ est en fait à valeurs réelles : en séparant $e^{it} = cost + isint$, la fonction $t \mapsto$
$\frac{xsint}{x^{2}+t^{2}}$ est impaire et intégrable, donc d'intégrale nulle sur $\mathbb{R}$. On a donc aussi, pour tout $x > 0$,
$\int_{-\infty}^{+\infty} \frac{xcost}{x^{2} + t^{2}}dt = \pi e^{-x}$. Contrôle qualitatif : le second membre $\pi e^{-x}$ tend bien vers $\pi$ en $0^{+}$ (Q11)

et reste bien majoré par $\pi$ (Q10).

**Commentaire du correcteur.** L'architecture de la partie I est ici entièrement visible : les deux
constantes d'intégration sont fixées par les deux questions précédentes, et par elles seules. Une copie
qui aurait sauté la Q10 ne pourrait pas éliminer $Ae^{x}$ ; une copie qui aurait sauté la Q11 ne pourrait
pas nommer $B$. Deux vigilances : l'équation est résolue sur un intervalle (c'est ce qui garantit que
l'espace des solutions est de dimension $2$); et les constantes sont a priori complexes, puisque rien n'a
encore établi que $g$ est réelle — ce qui ne change rien au raisonnement.

$y = \pi$ **(borne, Q10)**
$\pi$

$)$
$x( 2$
$g$
$1 g(x) = \pi e^{-x}$

$0$
$0 0.5 1 1.5 2 2.5 3$
$x$

**Figure 3** – La fonction $g$ de la partie I. La borne $\pi$ de la Q10 (pointillés) et la limite $\pi$ en $0^{+}$ de la
Q11 (cercle ouvert, $0$ étant exclu du domaine) sont exactement les deux données qui fixent les deux
constantes de l'équation $y^{\prime\prime} - y = 0$.

## Partie II — Formule sommatoire de Poisson

Rappelons les notations de l'énoncé : $f(t) = \frac{1}{1 + t^{2}}$ pour $t \in \mathbb{R}$, et

$F(x) = \sum_{n=0}^{+\infty}f(x + n) + \sum_{n=1}^{+\infty}f(x - n)$ (soit, informellement, $\sum_{n\in\mathbb{Z}} f(x + n)$)$.$
### Q15

**Stratégie.** Convergence : comparaison à la série de Riemann $\sum1/n^{2}$, les termes étant positifs. Périodicité : décalage d'indice dans les deux séries, chacune étant convergente; les termes qui débordent
d'une somme se compensent exactement.

**Rédaction. Bonne définition.** Soit $x \in \mathbb{R}$ fixé. Les termes $f(x + n) = \frac{1}{1 + (x + n)^{2}}$ et $f(x - n) =$

$\frac{1}{1 + (x - n)^{2}}$ sont positifs, et

$n^{2}f(x \pm n) = \frac{n^{2}}{1 + (x \pm n)^{2}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1,$ donc $f(x \pm n) n_{\rightarrow}\sim_{+\infty} \frac{1}{n^{2}}.$

deux séries $\sum_{n\geqslant0}^{2} f(x + n)$ et $\sum_{n\geqslant1} f(x - n)$ convergent par équivalence de séries à termes positifs.
Comme $\sum1/n$ converge (série de Riemann d'exposant $2 > 1$) et que les termes sont positifs, les

Donc $F(x)$ est bien définie pour tout $x \in \mathbb{R}$.
$1$**-périodicité.** Soit $x \in \mathbb{R}$. Les deux séries étant convergentes, on peut y opérer un décalage
d'indice :

$\sum_{n=0}^{+\infty}f\bigl((x + 1) + n\bigr) = \sum_{m=1}^{+\infty}f(x + m) = \Bigl(\sum_{m=0}^{+\infty}f(x + m)\Bigr) - f(x) (m = n + 1),$

$\sum_{n=1}^{+\infty}f\bigl((x + 1) - n\bigr) = \sum_{m=0}^{+\infty}f(x - m) = f(x) + \sum_{m=1}^{+\infty}f(x - m) (m = n - 1).$

En additionnant, les deux termes $f(x)$ se compensent :

$F(x + 1) = \sum_{m=0}^{+\infty}f(x + m) + \sum_{m=1}^{+\infty}f(x - m) = F(x).$

Ainsi $F$ est définie sur $\mathbb{R}$ et $1$-périodique. $\square$

**Commentaire du correcteur.** Le décalage d'indice change le **domaine** de sommation : la première série perd son terme $n = 0$, la seconde en gagne un. Les deux modifications se compensent
— c'est tout le contenu de la question, et une copie qui écrit directement « $F(x + 1) = F(x)$ par
translation » ne l'a pas dit. Noter aussi que la $1$-périodicité entraîne, par récurrence immédiate,
$F(x + k) = F(x)$ pour tout $k \in \mathbb{Z}$ (résultat utilisé en Q16).
### Q16

**Stratégie.** Sur le segment $[0,1]$, majorer chaque terme par une constante indépendante de $x$,
terme général d'une série convergente : c'est la convergence normale, donc uniforme, d'une série de
fonctions continues. Puis passer de $[0,1]$ à $\mathbb{R}$ par $1$-périodicité, en recollant les segments $[k,k + 1]$.

**Rédaction.** Continuité sur $[0,1]$. Pour $n \in \mathbb{N}$, posons $u_{n}(x) = f(x + n)$ et, pour $n \geqslant 1$, $v_{n}(x) =$
$f(x - n)$; ces fonctions sont continues sur $[0,1]$ (quotients de fonctions continues à dénominateur
$\geqslant 1$).
— Pour $x \in [0,1]$ et $n \geqslant 1$ : $x + n \geqslant n > 0$ donc $(x + n)^{2} \geqslant n^{2}$ et

$0 \leqslant u_{n}(x) = \frac{1}{1 + (x + n)^{2}} \leqslant \frac{1}{1 + n^{2}},$ d'où $s_{[0}u_{,1}p_{]}\vert u_{n}\vert \leqslant \frac{1}{1 + n^{2}}.$

— Pour $x \in [0,1]$ et $n \geqslant 1$ : $x - n \in [-n,1 - n]$, donc $\vert x - n\vert \geqslant n - 1$ et $(x - n)^{2} \geqslant (n - 1)^{2}$, d'où

$0 \leqslant v_{n}(x) \leqslant \frac{1}{1 + (n - 1)^{2}},$ d'où $s_{[0}u_{,1}p_{]}\vert v_{n}\vert \leqslant \frac{1}{1 + (n - 1)^{2}}.$

Les séries numériques $\sum1/(1 + n )$ e $\sum_{n}$ t $1/(1 + (n - 1)^{2})$ convergent (équivalentes à $\sum1/n^{2}$). Les
deux séries de fonctions $\sum u_{n}$ et $\sum^{2}v$ convergent donc normalement sur $[0,1]$, donc uniformément.

Leurs termes étant continus sur $[0,1]$, leurs sommes le sont; $F$, somme de ces deux sommes (le terme
$u_{0} = f$ étant lui-même continu), est continue sur $[0,1]$.
(Q1C5)o,n $F$ ti $($ n $x$ u$)$ it $=$ é s $F$ u $($ r $x\mathbb{R}-$. $k$ S$)$ o.iLt a $k$ f $\in$ on $\mathbb{Z}$ ct.ioPnou $x$ r $\mapsto x \in F([kx,-k k+)1$ e$]$ s,tocnonati $x$ nu$-$ e $k$ su $\in$ r $\left[k0,,1k]+$ et $1$,$]$ pcaorm $1$ m-peécroiomdpicoistééeitdéerélae

struarncshlaatqiuone s $x$ eg $\mapsto$ me $x$ n$-$ t $[kk$,$,k$ co $+$ nt $1$ in$]$.ue de $[k,k + 1]$ dans $[0,1]$, et de $F_{\vert[0,1]}$, continue. Donc $F$ est continue

Soit alors $x_{0} \in \mathbb{R}$. Si $x_{0} \in/ \mathbb{Z}$, $x_{0}$ est intérieur à un segment $[k,k + 1]$ et $F$ y est continue, donc $F$
est continue en $x_{0}$. Si $x_{0} = k \in \mathbb{Z}$, la continuité de $F$ sur $[k - 1,k]$ donne la continuité à gauche en
$k$, celle sur $[k,k + 1]$ la continuité à droite; les deux limites valent $F(k)$, donc $F$ est continue en $k$.
Ainsi $F$ est continue sur $\mathbb{R}$. $\square$

**Commentaire du correcteur.** La restriction à $[0,1]$ n'est pas un caprice de l'énoncé : sur $\mathbb{R}$ tout
ereétnetlli'leaerr.,gu $su$ m $pe^{x}n^{\in}t^{\mathbb{R}}$ d $\vert u$ i $r^{n}$ e $($ c $x$ t$)$ é $\vert$ c $=$ ho $uu^{n}$ e $($.$-$ C $n$'e$)$ s $=$ t la $1$ ppéoruiordtiocuitté $n$ q,udiornacpalatriseérli'einnfoermcoantvieorngedupassegnmoermntavleemrselnatdsruorit $\mathbb{R}$ e

$n$ m)a;jPolerièadgtéeiocandleafgaceuasldcs'ueulnpdorauanrnsg $x$ laes $=$ mt sa $1$ a.jnoEsranctofiionnns,éldqeeuer $v$ e $n^{n}$ ccoe:llsesuumrreln $[$ a $0$ t$,$ c $1$ oe$]$ nn,v $\vert$ ue $x$ rng$-$ epn $n$ oci $\vert$ en,etsmteanmitsiienérocrrdiéerempa $1$ ar$/$ n $($ d $n1$ e $+-$ le $n1s^{2}$ (d$)$ eestuenxraoidnteumpnaier-

continuités : c'est le seul endroit où l'on pourrait perdre la continuité, et c'est justement là que la
périodicité assure $F(1^{-}) = F(1) = F(0)$.

$F$ (sotrmanmselaptéaerstie $f$ l $($ le $\cdot$,$-\vert nn\vert)\leqslant 6$)

$\pi$

$2$

$1$

$0$
$-2 -1 0 1 2 3$
$x$

**Figure 4** – Périodisation de $f : t \mapsto 1/(1+t^{2})$. Les courbes grises sont les translatées $f(\cdot-n)$; leur
somme (trait épais) est $1$-périodique et, comme le montrera la Q22, presque constante, égale à $\pi$ à
$2e^{-2\pi}$ près en valeur relative.

### Q17

**Stratégie.** Écrire $c_{k}(F)$ comme l'intégrale sur $[0,1]$ de la série, intervertir somme et intégrale grâce
à la convergence normale établie en Q16, puis recoller les intégrales $\int_{n}^{n+1}$ par la relation de Chasles.
Le facteur $e^{2i\pi kn} = 1$ est le point où la $1$-périodicité opère.

**Rédaction.** Soit $k \in \mathbb{Z}$. La fonction $F$ est continue sur $\mathbb{R}$ (Q16) et $1$-périodique (Q15) : la définition
de $c_{k}(F)$ a bien un sens, et

$c_{k}(F) = \int_{0}^{1} F(t)e^{-2i\pi kt} dt = \int_{0}^{1} \Bigl(\sum_{n=0}^{+\infty}f(t + n)e^{-2i\pi kt} + \sum_{n=1}^{+\infty}f(t - n)e^{-2i\pi kt}\Bigr)dt.$

Cqmuoéimmsmeonnett, $\vert e$ c $s^{-}$ o $u^{2}$ n $r^{i}t^{\pi}$ i $l^{k}$ n $e^{t}$ u $\vert$ se $=$ esg $1$ ms,uelrnest $[0$ m $[,01$ a$,]$ j $1$ o:$]$ r.alLetsieodnteshuédxoerèlsaémrQiee1sd6'divneatléfeognnrtactetiinoocnnosrteecropmnovueerràlgeetsnefrtomnnecotrdimo'nuasnlee $t$ m $\mapsto$ seénr $f$ tie, $(t$ dd $\pm$ oen $n$ fco$)e$ n $u^{-}$ c $n^{2}$ t $i^{i}$ i $f^{\pi}$ o $o^{k}$ n $r^{t}$ s-,

uniformément convergente sur un segment s'applique (on peut aussi invoquer le théorème d'intégration terme à terme sur $I = [0,1]$, puisque $\sum_{n} \int_{0}^{1} \vert f(t \pm n)\vert dt \leqslant \sum_{n} \frac{1}{1+(n-1)^{2}} < +\infty$) :

$c_{k}(F) = \sum_{n=0 0}^{+\infty}\int^{1} f(t + n)e^{-2i\pi kt}dt + \sum_{n=1 0}^{+\infty}\int^{1} f(t - n)e^{-2i\pi kt}dt.$

Dans la première intégrale, posons $s = t + n$ (translation, bijection affine de classe $\mathcal{C}^{1}$ strictement
croissante de $[0,1]$ sur $[n,n + 1]$). Comme $kn \in \mathbb{Z}$, $e^{-2i\pi k(s-n)} = e^{-2i\pi ks} e^{2i\pi kn} = e^{-2i\pi ks}$, d'où

$\int_{0}^{1} f(t + n)e^{-2i\pi kt}dt = \int_{n}^{n+1} f(s)e^{-2i\pi ks}ds,$

et de même, avec $s = t - n$,

$\int_{0}^{1} f(t - n)e^{-2i\pi kt}dt = \int_{-n}^{-n+1} f(s)e^{-2i\pi ks}ds.$

Par ailleurs $s \mapsto f(s)e^{-2i\pi ks}$ est continue sur $\mathbb{R}$ et de module $\frac{1}{1 + s^{2}}$, intégrable sur $\mathbb{R}$ : l'inté-

grale $\int_{-\infty}^{+\infty} f(s)e^{-2i\pi ks}ds$ converge absolument. Les sommes partielles se recollent par la relation de
Chasles :
$\sum_{n=0 n}^{N}\int^{n+1} f(s)e^{-2i\pi ks}ds = \int_{0}^{N+1} f(s)e^{-2i\pi ks}ds -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{0}^{+\infty} f(s)e^{-2i\pi ks}ds,$

$\sum_{n=1 -n}^{N}\int^{-n+1} f(s)e^{-2i\pi ks}ds = \int_{-N}^{0} f(s)e^{-2i\pi ks}ds -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{-\infty}^{0} f(s)e^{-2i\pi ks}ds.$

En additionnant (relation de Chasles en $0$) :

$\forall k \in \mathbb{Z}, c_{k}(F) = \int_{-\infty}^{+\infty} f(t)e^{-2i\pi kt} dt.$

$\square$

**Commentaire du correcteur.** C'est le cœur de la formule sommatoire de Poisson : les coefficients
de la périodisée sont les valeurs de la transformée de Fourier de la fonction initiale aux entiers. Trois
justifications ne peuvent être sautées : l'interversion série/intégrale (une somme d'intégrales n'est
pas gratuitement l'intégrale d'une somme), l'égalité $e^{2i\pi kn} = 1$ valable parce que $k$ et $n$ sont entiers,
et la convergence de l'intégrale sur $\mathbb{R}$ — qu'il faut établir avant de la découper par Chasles, sous
peine de manipuler un symbole vide de sens.

### Q18

**Stratégie.** Poser $m = n + k \in \mathbb{Z}$ et séparer le cas $m = 0$ (l'intégrande vaut $1$) du cas $m /= 0$, où
une primitive explicite existe — la division par $m$ interdit de traiter les deux cas ensemble.

**Rédaction.** Soient $k,n \in \mathbb{Z}$ et $m = n + k \in \mathbb{Z}$.
Cas $m = 0$ (c'est-à-dire $n = -k$). L'intégrande vaut $e^{0} = 1$, donc $\int_{0}^{1} e^{-2i\pi mt}dt = \int_{0}^{1} 1dt = 1$.

Cas $m /= 0$. La fonction $t \mapsto \frac{e^{-2i\pi mt}}{-2i\pi m}$ est une primitive de $t \mapsto e^{-2i\pi mt}$ sur $\mathbb{R}$ (dérivation d'une

exponentielle complexe; la division par $-2i\pi m$ est licite car $m /= 0$), donc

$\int_{0}^{1} e^{-2i\pi mt}dt = \bigl[\frac{e^{-2i\pi mt}}{-2i\pi m}\bigr]_{0}^{1} = \frac{e^{-2i\pi m} - 1}{-2i\pi m} = 0,$

puisque $e^{-2i\pi m} = 1$ pour $m \in \mathbb{Z}$. Conclusion :

$\int_{0}^{1} e_{-2i\pi(n+k)t} dt = \Bigl\{1$ si $n + k = 0,$

$0$ si $n + k /= 0.$

$\square$

**Commentaire du correcteur.** Le seul piège est la division par $n + k$ : il faut isoler le cas nul
avant d'écrire la primitive. C'est la relation d'orthogonalité du système trigonométrique $(e^{2i\pi nt})_{n\in\mathbb{Z}}$
sur une période; elle est le moteur de la Q21, où elle sélectionne un unique terme dans chaque série.
## Partie III — Applications
### Q19

**Stratégie.** Pour $c_{0}(F)$, la Q17 avec $k = 0$ ramène au calcul de $\int_{\mathbb{R}} f$, qui est immédiat. Pour
$k > 0$, la Q17 donne une intégrale de la forme $\int_{\mathbb{R}} e^{-2i\pi kt}/(1 + t^{2})dt$ : on la relie à la partie I en
prenant $x = 2\pi k$ dans $g$, un changement de variable homothétique rétablissant exactement la bonne
fréquence.

**Rédaction.** Calcul de $c_{0}(F)$. D'après la Q17 avec $k = 0$ :

$c_{0}(F) = \int_{-\infty}^{+\infty} \frac{dt}{1 + t^{2}} = \Bigl[arctant\Bigr]_{-\infty}^{+\infty} = \pi.$

Calcul de $c_{k}(F)$ pour $k > 0$. Soit $k \in \mathbb{N}^{\ast}$. D'après la Q17,

$c_{k}(F) = \int_{-\infty}^{+\infty} \frac{e^{-2i\pi kt}}{1 + t^{2}} dt.$

La fonction $t \mapsto \frac{sin(2\pi kt)}{1 + t^{2}}$ est impaire, continue et intégrable sur $\mathbb{R}$ (majorée en module par $1/(1 +$

$t^{2})$) : son intégrale sur $\mathbb{R}$ est nulle. En écrivant $e^{-2i\pi kt} = cos(2\pi kt) - isin(2\pi kt)$, il reste

$c_{k}(F) = \int_{-\infty}^{+\infty} \frac{cos(2\pi kt)}{1 + t^{2}} dt.$

Appliquons maintenant la partie I. Posons $x = 2\pi k$, qui est bien $> 0$ car $k \geqslant 1$. D'après la Q14,

$\int_{-\infty}^{+\infty} \frac{x}{x^{2} + t^{2}} e^{it} dt = \pi e^{-x}.$

Dans cette intégrale, effectuons le changement de variable $t = xs$ ( $s \mapsto xs$ est une bijection de classe
$\mathcal{C}^{1}$ strictement croissante de $\mathbb{R}$ sur $\mathbb{R}$ car $x > 0$, et l'intégrale converge absolument); comme en Q10,
$dt = xds$ et $\frac{x}{x^{2} + t^{2}} dt = \frac{ds}{1 + s^{2}}$, donc

$\int_{-\infty}^{+\infty} \frac{e^{ixs}}{1 + s^{2}} ds = \pi e^{-x}$ soit, avec $x = 2\pi k : \int_{-\infty}^{+\infty} \frac{e^{2i\pi ks}}{1 + s^{2}} ds = \pi e^{-2\pi k}.$

En prenant la partie réelle de cette égalité (l'intégrale d'une fonction intégrable a pour partie réelle
l'intégrale de la partie réelle) :

$\int_{-\infty}^{+\infty} \frac{cos(2\pi ks)}{1 + s^{2}} ds = \pi e^{-2\pi k} \bigl(\pi e^{-2\pi k}$ est réel $\bigr).$

Finalement :
$\mathbb{N}^{\ast} -^{2\pi k}$
$\frac{c_{0}(F) = \pi et \forall k \in , c_{k}(F) = \pi e .}{(F) = c (F), on a donc c (F) = \pi e^{-2\pi\vert k\vert} pour to}$

Avec le résultat admis $c_{-k} k k$ ut $k \in \mathbb{Z}$. $\square$

**Commentaire du correcteur.** La difficulté est d'ajuster la fréquence. Dans la partie I, l'exponentielle est $e^{it}$ : la fréquence y est figée à $1$, et c'est le paramètre $x$ qui joue le rôle d'échelle. C'est
donc au changement de variable $t = xs$ de convertir « paramètre $x$ » en « fréquence $x$ », et il faut
alors choisir $x = 2\pi k$. Deux contrôles : $x > 0$ impose $k \geqslant 1$, ce qui explique que l'énoncé restreigne
à $k > 0$ et admette la symétrie pour $k < 0$; et la formule $c_{k}(F) = \pi e^{-2\pi k}$ prolongée par continuité
en $k = 0$ redonne $\pi = c_{0}(F)$, cohérent avec la limite de la Q11.
L'argument de parité évite un changement de variable $s \mapsto -s$ décroissant, qui sortirait de
l'énoncé du théorème de changement de variable tel qu'il figure au programme (bijection strictement
croissante).
### Q20

**Stratégie.** Les coefficients décroissent géométriquement et les exponentielles complexes sont de
module $1$ : la convergence normale sur $\mathbb{R}$ est immédiate, d'où la continuité. La périodicité s'obtient
en passant à la limite dans l'égalité des sommes partielles.

**Rédaction.** D'après la Q19, $c_{n}(F) = c_{-n}(F) = \pi e^{-2\pi n}$ pour tout $n \in \mathbb{N}$. Posons $q = e^{-2\pi}$ ; comme
$2\pi > 0$, on a $0 < q < 1$.
Continuité. Pour $n \in \mathbb{N}$ et $x \in \mathbb{R}$,

$\vert c_{n}(F)e^{2i\pi nx}\vert = \pi e^{-2\pi n} = \pi q^{n}, \vert c_{-n}(F)e^{-2i\pi nx}\vert = \pi q^{n},$

majorations indépendantes de $x$. La série géométrique $\sum\pi q^{n}$ converge car $0 < q < 1$. Les deux séries
de fonctions convergent donc normalement sur $\mathbb{R}$, donc uniformément. Leurs termes sont continus
sur $\mathbb{R}$ (produits d'une constante par une exponentielle complexe) : leurs sommes sont continues sur
$\mathbb{R}$, et $G$, somme des deux, est continue sur $\mathbb{R}$. En particulier $G$ est bien définie sur $\mathbb{R}$.
$1$-périodicité. Pour $n \in \mathbb{Z}$ et $x \in \mathbb{R}$, $e^{2i\pi n(x+1)} = e^{2i\pi nx}e^{2i\pi n} = e^{2i\pi nx}$ car $e^{2i\pi n} = 1$. Chaque
terme des deux séries est donc $1$-périodique; leurs sommes partielles le sont; en passant à la limite
dans l'égalité $S_{N}(x + 1) = S_{N}(x)$ (où $S_{N}$ désigne la somme partielle d'ordre $N$ de $G$), on obtient
$G(x + 1) = G(x)$ pour tout $x \in \mathbb{R}$.
Ainsi $G$ est continue sur $\mathbb{R}$ et $1$-périodique. $\square$

**Commentaire du correcteur.** Contraste utile avec la Q16 : ici la convergence normale a lieu sur
$\mathbb{R}$ tout entier, parce que les coefficients décroissent géométriquement et que les exponentielles sont
de module $1$. C'est ce qui rend $G$ beaucoup plus maniable que $F$ — et c'est pourquoi la stratégie
de l'énoncé consiste à identifier $F$ à $G$ plutôt que l'inverse. Pour la périodicité, on passe à la limite
dans une égalité de sommes partielles : c'est la rédaction correcte, la série n'étant pas une somme
finie. Enfin, il faut avoir vérifié continuité et périodicité, car ce sont exactement les deux hypothèses
du résultat admis utilisé en Q21.
### Q21

**Stratégie.** Le résultat admis ramène l'égalité $F = G$ à l'égalité de tous leurs coefficients. On
calcule donc $c_{k}(G)$ en intégrant terme à terme (convergence normale, Q20) et en appliquant la Q18 :
dans chaque série, au plus un terme survit. Il faut discuter selon le signe de $k$, les deux séries étant
indexées par $\mathbb{N}$ et $\mathbb{N}^{\ast}$.

**Rédaction.** D'après les Q15, Q16 et Q20, $F$ et $G$ sont toutes deux continues sur $\mathbb{R}$ et $1$-périodiques :
les hypothèses du résultat admis sont satisfaites, et il suffit d'établir que $c_{k}(F) = c_{k}(G)$ pour tout
$k \in \mathbb{Z}$.
Soit $k \in \mathbb{Z}$. Les deux séries définissant $G$ convergent normalement sur $\mathbb{R}$ (Q20), donc uniformément sur le segment $[0,1]$; la multiplication par $e^{-2i\pi kt}$, de module $1$, préserve cette convergence
uniforme, et tous les termes sont continus. On peut donc intégrer terme à terme sur $[0,1]$ :

$c_{k}(G) = \int_{0}^{1} G(t)e^{-2i\pi kt}dt = \sum_{n=0}^{+\infty}c_{n}(F)\int_{0}^{1} e^{2i\pi nt}e^{-2i\pi kt}dt + \sum_{n=1}^{+\infty}c_{-n}(F)\int_{0}^{1} e^{-2i\pi nt}e^{-2i\pi kt}dt.$

Les deux intégrales relèvent de la Q18 :
$\int_{0}^{1} e_{2i\pi nt}e_{-2i\pi kt}dt = \int_{0}^{1} e_{-2i\pi((-n)+k)t}dt = \Bigl\{1$ si $n = k, \int_{0}^{1} e_{-2i\pi(n+k)t}dt = \Bigl\{1$ si $n = -k,$

$0$ sinon, $0$ sinon.

Discutons.
— Si $k \geqslant 0$ : dans la première série, l'indice $n = k$ appartient à $\mathbb{N}$ et apparaît exactement une fois;
dans la seconde, il faudrait $n = -k \leqslant 0$, ce qui est exclu puisque $n \geqslant 1$. Donc $c_{k}(G) = c_{k}(F)$.
— Si $k < 0$ : dans la première série il faudrait $n = k < 0$, exclu puisque $n \geqslant 0$; dans la seconde,
$n = -k \geqslant 1$ apparaît exactement une fois et apporte $c_{-n}(F) = c_{k}(F)$. Donc $c_{k}(G) = c_{k}(F)$.
Dans tous les cas, $c_{k}(G) = c_{k}(F)$ pour tout $k \in \mathbb{Z}$. Les deux fonctions étant continues sur $\mathbb{R}$ et
$1$-périodiques, le résultat admis donne
$F = G.$
$\square$

**Commentaire du correcteur.** Le point technique est la discussion sur le signe de $k$ : les deux
séries ne sont pas indexées par le même ensemble ( $\mathbb{N}$ et $\mathbb{N}^{\ast}$), et il faut vérifier que, pour chaque $k$,
exactement un terme survit — ni zéro, ni deux. Écrire « par orthogonalité, $c_{k}(G) = c_{k}(F)$ » sans
cette vérification laisse un trou. Second point : avant d'invoquer le résultat admis, on doit citer les
questions qui en établissent les hypothèses (Q15/Q16 pour $F$, Q20 pour $G$); c'est précisément pour
cela que l'énoncé les a fait démontrer.
### Q22

**Stratégie.** Regrouper dans $G$ les termes conjugués deux à deux pour faire apparaître des cosinus,
puis sommer la série géométrique complexe de raison $e^{-2\pi}e^{2i\pi x}$, de module $< 1$, et prendre la partie
réelle.

**Rédaction.** D'après la Q21 et la Q19, pour tout $x \in \mathbb{R}$ :

$+\infty$
$F(x) = G(x) = \sum_{n=0}^{+\infty}\pi e^{-2\pi n}e^{2i\pi nx} + \sum_{n=1}^{+\infty}\pi e^{-2\pi n}e^{-2i\pi nx} = \pi + \pi \sum_{n=1}^{-2\pi n}e \bigl(e^{2i\pi nx} + e^{-2i\pi nx}\bigr),$

le terme $n = 0$ de la première série valant $\pi$ ; le regroupement des deux séries est licite car elles
convergent toute $s_{-2}d_{\pi}$ eux (Q20). $2_{i\pi x} -_{2\pi n}\bigl( 2_{i\pi nx} -_{2i\pi nx}\bigr)$
$n$ Po $s_{n}$ ons $q = e_{n} \in]0,1[$ et $z = q e$ , de mod $u_{n}$ le $\vert z\vert = q < 1$. Alors $e e + e =$
$z + z = 2Re(z )$, et la série géométrique $\sum_{n\geqslant1} z$ converge, de somme $\frac{z}{1 - z}$. Donc

$F(x) = \pi \bigl(1 + 2Re\bigl(\frac{z}{1 - z}\bigr)\bigr) = \pi Re\bigl(1 + \frac{2z}{1 - z}\bigr) = \pi Re\bigl(\frac{1 + z}{1 - z}\bigr).$

Calculons cette partie réelle en multipliant par la quantité conjuguée ( $1 - z /= 0$ car $\vert z\vert < 1$) :

$\frac{1 + z}{1 - z} = \frac{(1 + z)(1 - z)}{\vert1 - z\vert^{2}} = \frac{1 - \vert z\vert^{2} + (z - z)}{\vert1 - z\vert^{2}},$

et $z - z = 2iIm(z)$ est imaginaire pur, donc

$Re\bigl(\frac{1 + z}{1 - z}\bigr) = \frac{1 - q^{2}}{\vert1 - z\vert^{2}}, \vert1 - z\vert^{2} = 1 - 2Re(z) + \vert z\vert^{2} = 1 - 2q cos(2\pi x) + q^{2}.$

D'où, en revenant à $q = e^{-2\pi}$ :

$\forall x \in \mathbb{R}, F(x) = \sum_{n=0}^{+\infty} \frac{1}{1 + (x + n)^{2}} + \sum_{n=1}^{+\infty} \frac{1}{1 + (x - n)^{2}} = \frac{\pi \bigl(1 - e^{-4\pi}\bigr)}{1 - 2e^{-2\pi} cos(2\pi x) + e^{-4\pi}}$

ou encore, en multipliant numérateur et dénominateur par $e^{2\pi}$ :

$F(x) = \frac{\pi sh(2\pi)}{ch(2\pi) - cos(2\pi x)}.$

$\square$

**Remarque** (Contrôles)**.** Trois vérifications, toutes concluantes.
— Positivité et périodicité. Le dénominateur $ch(2\pi) - cos(2\pi x)$ est minoré par $ch(2\pi) - 1 > 0$ : $F$
est bien définie, strictement positive, et $1$-périodique — conforme aux Q15 et Q16.
— Valeur en $0$. $F(0) = \pi\frac{1 - q^{2}}{(1 - q)^{2}} = \pi\frac{1 + q}{1 - q} = \pi \frac{e^{\pi} + e^{-\pi}}{e^{\pi} - e^{-\pi}}$ (après multiplication par $e^{\pi}$), c'est-à-dire

$F(0) = \pi ch(\pi)/sh(\pi)$. On retrouve la formule classique $1 + 2\sum_{n=1}^{+\infty} \frac{1}{1 + n^{2}} = \frac{\pi ch\pi}{sh\pi}$.

— A $\pi$ pr $\bigl($ mè $1$ sp, $+$ liatv $2$ ue $q$ dce $c$. $o$ u $s$ Cn $(2$ om $\pi$ ma $x$ mx$)$ ie $+$ m $q$ u $O$ m $=(q$ e $e^{2}n^{-})\bigr)^{2}x^{\pi}$: $\in$ e $F$ s $\mathbb{Z}$ tepsetettpuitrne(smdqeuinel'iomcroudnmrsetaednnet $x$ e $2$, $\in\cdot$ é $1$ g $0_{\frac{1}{2}}a^{-}$ l $+e^{3}$, $\mathbb{Z}$ àp. $\pi$ uis $=$ qu $ce_{0}(eF^{2\pi}) >$ à q $e^{6}$ ue $>$ lqu $4$ e $0$ s $0$)m, $F$ ill $($ iè $x$ m$)$ e $=$ s

**Commentaire du correcteur.** Le regroupement en cosinus n'est pas cosmétique : il prépare la
sommation géométrique et garantit que le résultat sera réel, ce qu'il doit être puisque $F$ est une
somme de termes réels positifs. Deux pièges : ne pas oublier que le terme $n = 0$ de la première
shgééyropimeerévbtaoruilqitqu $\pi$ ueees(tcn'enes'staoinpctai sqaucdq'euunsisyemcéacérrtirt $q$ iuq $=$ ruee $ec^{-}$ o $d^{2}$ m $a^{\pi}$ nps $<$ acla $1$ te,sm:eclaaoinfsodlre'ma;regetuavmveéecrni $e$ fi $t_{-}$ e $d_{2}r_{\pi}$ o $\vert$ ie $z$ tt $\vert$ ê $e<t_{-}$ r $e_{4}1_{\pi}$ éacevrsiattn)tt.ouEdtneafisunos,mslimeascefcroenlpacttasibéorlneies,

la seule formule exigible sur $ch$ et $sh$ étant $ch^{2} - sh^{2} = 1$.

$F(x)/\pi$
$1,004 c0(F)/\pi = 1$

$\pi 1,002$
$/)$
$x( 1$
$F$
$0,998$

$0,996$
$-1 -0.5 0 0.5 1 1.5 2$
$x$

**Figure 5** – La fonction $F$ normalisée par $\pi$, d'après la formule close de la Q22 (avec $e^{-2\pi} \simeq$
$1,87 \cdot 10^{-3}$). Elle oscille autour de sa valeur moyenne $c_{0}(F) = \pi$ avec une amplitude relative de
l'ordre de $2e^{-2\pi}$, maximale aux entiers, minimale aux demi-entiers. L'échelle verticale est fortement
dilatée : sur un graphe à l'échelle, la courbe serait indiscernable de la droite $y = \pi$.

FIN
