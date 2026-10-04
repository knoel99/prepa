# Copie — Mathématiques 1

Concours Commun INP, session 2026 — épreuve spécifique, filière MPI
Requêtes SQL, fonctions génératrices, et formule sommatoire de Poisson appliquée à $t \mapsto 1/(1 + t^{2})$

**Avertissement.** Le rapport du jury de la session 2026 n'est pas publié à la date de rédaction
(parution attendue à l'automne 2026). Ce document a été rédigé à partir du seul énoncé et des
programmes officiels de la filière MPI : c'est une copie IA, pas un corrigé du jury. Les blocs «
Commentaire du correcteur » signalent les pièges intrinsèques de chaque question — hypothèses à
vérifier, cas dégénérés, erreurs de calcul classiques — et n'attribuent aucune statistique ni aucune
remarque à un jury.

**Thème et fil directeur.** Le sujet est bâti sur un même objet vu trois fois : une somme discrète que
l'on relie à une intégrale. L'exercice I est un exercice de bases de données isolé (quatre requêtes SQL
sur deux relations liées par une clé étrangère). L'exercice II établit la multiplicativité des fonctions
génératrices par produit de Cauchy et en déduit la stabilité de la loi de Poisson par somme. Le
problème calcule d'abord, par une équation différentielle, l'intégrale $\int_{\mathbb{R}} e^{ixu}/(1 + u^{2})du$ (partie I);
il périodise ensuite $f : t \mapsto 1/(1 + t^{2})$ en $F(x) = \sum_{n\in\mathbb{Z}} f(x + n)$ (partie II); la partie III recolle les
deux : les coefficients $c (F)$ sont exactement les valeurs de l'intégrale de la partie I, ce qui fournit la
somme en forme close $\sum^{k}_{n\in\mathbb{Z}} \frac{1}{1+(x+n)^{2}}$. C'est la formule sommatoire de Poisson, démontrée ici sans

aucune théorie des séries de Fourier : le seul ingrédient extérieur est le résultat d'injectivité admis
en fin d'énoncé.

**Carte du sujet.** Elle décrit la structure de l'énoncé, non un barème (aucun barème n'est connu) et
ne désigne aucune question à « grappiller » : le sujet se traite dans l'ordre.
— **Exercice I (Q1–Q4)** : indépendant de tout le reste. Le programme MPI fixe une liste limitative
de constructions SQL ( `SELECT/WHERE/AS`, `DISTINCT`, `ORDER BY`, `UNION/INTERSECT/EXCEPT`,
`JOIN`/ `LEFT JOIN`, agrégats avec `GROUP BY`, `HAVING`); on s'y tient strictement.
—— m **PExr** é **o** t **e** h **br** o **cl** d **èic** e **me** ( **e** p **I,** r **I** o **p** d **(a** u **Qr** i **t** t **5ie–** d **Q** e **I** C **8()** a **Q** u: **9** cih**–** ny **Q** d)é, **1** pl **4** ae**)** nQd: 8acnhetax.îingCeehsla'euîrnnreéiceli.itnLééaadiubreodréQnve5el $\rightarrow$ oobptQpee6nmu $\rightarrow$ eenQetn7eQ $\rightarrow$ n 1sQ0ér8eiet; ellaantlQiièmr7ei.tiemdpeosQe 1l1a

ne servent qu'à la toute fin (Q14), pour éliminer $e^{x}$ et calibrer la constante; la Q13 est le cœur
technique (harmonicité + double intégration par parties).
— **Problème, partie II (Q15–Q18)** : indépendante de la partie I. La convergence normale sur
$[0,1]$ établie en Q16 est réutilisée telle quelle en Q17 pour intervertir somme et intégrale.
— **Problème, partie III (Q19–Q22)** : c'est le point de jonction. Q19 = Q17 + Q14; Q21 = Q18
+ le résultat admis; Q22 est une somme de deux séries géométriques.
## Exercice I — Requêtes SQL

Les deux relations et leur lien sont rappelés ci-dessous : `PAIEMENTS.id_eleve` est une clé étrangère
référençant `ELEVES.id`. C'est une association $1 - \ast$ : un élève peut avoir zéro, un ou plusieurs
paiements, un paiement appartient à un unique élève. Toutes les requêtes ci-dessous n'emploient que
des constructions de la liste limitative du programme.

**ELEVES**
clé étrangère **PAIEMENTS**
$\frac{id}{no}$ `permmeaniolm` $1 P^{AIEMENTS.id_eleve} -^{\rightarrow} E_{\ast}^{LEVES.id} \frac{id}{id}$ `mo_netlaenvte`

`date_paiement`
`promo`

**Figure 1** – Schéma des deux relations. La clé primaire est soulignée; la flèche porte la clé étrangère
et la cardinalité $1 - \ast$ de l'association « a effectué ».
### Q1.

**Stratégie.** Sélection ( `WHERE`) sur `promo`, projection sur `email`, dédoublonnage par `DISTINCT`. Le
seul point à surveiller est le sens exact de « ne sont pas de la promotion 2025 ».

**Rédaction.**

`SELECT DISTINCT email`
`FROM ELEVES`
`WHERE promo <> 2025;`

**Commentaire du correcteur.** Deux pièges. D'abord `DISTINCT` porte sur la ligne du
résultat : comme on ne projette que sur `email`, il dédoublonne bien les adresses; si l'on
avait écrit `SELECT DISTINCT id, email`, la clé primaire rendrait `DISTINCT` inopérant. Ensuite,
en logique ternaire SQL, la condition `promo <> 2025` vaut `NULL` — donc n'est pas satisfaite
— pour un élève dont la promotion est inconnue. Si l'on veut inclure ces élèves, on écrit
`WHERE promo <> 2025 OR promo IS NULL` ( `IS NULL` est au programme). L'énoncé n'indiquant pas
que `promo` puisse être nulle, la première forme suffit, mais la signaler ne coûte rien.
### Q2.

**Stratégie.** Le montant total par élève est un agrégat : `SUM(montant)` avec un `GROUP BY` sur l'élève.
Pour ne perdre aucun élève, on joint par `LEFT JOIN` plutôt que par une jointure interne. On regroupe
sur `e.id` (clé primaire) et non sur $($ `nom`$,$ `prenom`$)$, sans quoi deux homonymes distincts seraient
fusionnés.

**Rédaction.**
```
SELECT e.nom, e.prenom, SUM(p.montant) AS total
FROM ELEVES AS e LEFT JOIN PAIEMENTS AS p ON p.id_eleve = e.id
GROUP BY e.id, e.nom, e.prenom
ORDER BY e.nom, e.prenom;
```
**Commentaire du correcteur.** Trois points de rigueur. (i) Le regroupement se fait sur la clé
primaire, les colonnes projetées non agrégées ( `nom`, `prenom`) devant figurer dans le `GROUP BY` pour
respecter la norme SQL. (ii) `ORDER BY e.nom, e.prenom` donne bien le tri demandé, nom puis
prénom. (iii) Avec `LEFT JOIN`, un élève sans aucun paiement produit une ligne où `SUM` agrège
l'ensemble vide et vaut donc `NULL`, non $0$; la fonction `COALESCE` qui corrigerait ce point n'appartient
pas à la liste limitative du programme, on se contente donc de le signaler. Si l'on juge que « le
montant total payé pour chaque élève » ne concerne que les élèves ayant payé, la jointure interne

( `ELEVES AS e JOIN PAIEMENTS AS p ON p.id_eleve = e.id`) est la réponse, et elle est tout aussi
défendable.
### Q3.

**Stratégie.** « Avoir au moins deux lignes identiques à l'exception de `id` » signifie : il existe une
autre ligne de `ELEVES`, d'identifiant différent, qui coïncide sur les quatre attributs `nom`, `prenom`, `email`,
`promo`. Une autojointure de `ELEVES` avec elle-même traduit littéralement cette phrase.

**Rédaction.**
```
SELECT DISTINCT e1.id, e1.email
FROM ELEVES AS e1 JOIN ELEVES AS e2
ON e1.id <> e2.id
AND e1.nom = e2.nom
AND e1.prenom = e2.prenom
AND e1.email = e2.email
AND e1.promo = e2.promo
ORDER BY e1.id;
```
Variante équivalente, par agrégation :

`SELECT e.id, e.email`
`FROM ELEVES AS e`
```
JOIN (SELECT nom, prenom, email, promo
FROM ELEVES
GROUP BY nom, prenom, email, promo
HAVING COUNT(*) >= 2) AS d
ON e.nom = d.nom AND e.prenom = d.prenom
AND e.email = d.email AND e.promo = d.promo;
```
**Commentaire du correcteur.** Trois erreurs guettent. (i) Oublier la condition `e1.id <> e2.id` :
chaque ligne se joint alors à elle-même et toutes les lignes sortent. (ii) Ne comparer que `email` :
deux élèves distincts partageant une adresse ne sont pas des doublons au sens demandé, qui exige
l'identité sur tous les attributs sauf `id`. (iii) Omettre `DISTINCT` dans la première forme : si un même
quadruplet apparaît trois fois, chacune de ses lignes est appariée à deux autres et ressort donc deux
fois. On vérifie ces deux requêtes sur une table jouet contenant un doublon simple et un doublon
triple : elles renvoient exactement les cinq lignes concernées, une fois chacune. La condition `HAVING`
`COUNT(*) >= 2` de la variante n'est pas interchangeable avec un `WHERE` : un agrégat ne se filtre que
dans `HAVING`.
### Q4.

**Stratégie.** « Aucun paiement » est une négation d'existence. Deux traductions figurent dans la
liste du programme : la jointure externe à gauche suivie du test `IS NULL` sur la table de droite, ou
la différence ensembliste `EXCEPT`.

**Rédaction.**

`SELECT e.id`
```
FROM ELEVES AS e LEFT JOIN PAIEMENTS AS p ON p.id_eleve = e.id
WHERE p.id IS NULL;
```

Variante, plus directe encore :

`SELECT id FROM ELEVES`
`EXCEPT`
```
SELECT id_eleve FROM PAIEMENTS;
```
**Commentaire du correcteur.** Le test `IS NULL` doit porter sur une colonne de `PAIEMENTS` qui
ne peut jamais être nulle pour une ligne réellement appariée : on choisit `p.id`, clé primaire. Tester
`p.montant IS NULL` serait fragile (un montant nul enregistré fausserait le résultat). Deux fautes
classiques : écrire `JOIN` au lieu de `LEFT JOIN` (la condition devient alors insatisfiable et le résultat
est vide); et déplacer la condition dans le `ON` au lieu du `WHERE`, ce qui ne filtre plus rien. La variante
`EXCEPT` évite au passage le piège bien connu de la construction `NOT IN` face à une valeur nulle dans la
sous-requête. Les quatre requêtes de l'exercice ont été exécutées sur une base de test : elles renvoient
toutes le résultat attendu.
## Exercice II — Fonctions génératrices
### Q5.

**S** $n$ de$)$ **t**$)$ **r** $s_{n}$ **a** $é_{\in}$ **t** $r_{\mathbb{N}}$ **é** ie **g** sé **i** t **e** àa**.** ntterOcmenlelsedpidso'pusonitsiesfsydsc'tuoènnmceelumcto.amjopralettiodn'égvréanteumiteen:ts $\vert$, $t\vert$ sa $\leqslant$ s $1$ érieentcroanînveerg $\vert te^{n}\vert$ et $\leqslant$ va $1$ u. tL $1$ a;falamcilolme p $(P$ ar $($ a $X$ iso $=$ n

$\bigl($ **R** $(X$ **éda** $=$ **ct** $n$ **i**$)$ **o** $\bigr)$ **n.** Pesotsounnss $py_{n}$ stè $=$ me $P$ c $($ o $X$ mp $=$ let $n$ d$)$'épvoéunrem $n$ e $\in$ nts $\mathbb{N}$, .doCnocmme $X$ est à valeurs dans $\mathbb{N}$, la famille

$n\in\mathbb{N}$

$\forall n \in \mathbb{N}, p_{n} \geqslant 0$ et $\sum_{n=0}^{+\infty}p_{n} = 1;$

en particulier la série $\sum p_{n}$ converge. Soit $t \in [-1,1]$. Pour tout $n \in \mathbb{N}$,

$\vert p_{n} t^{n}\vert = p_{n} \vert t\vert^{n} \leqslant p_{n},$

claarsé $\vert$ r $t\vert$ ie $\leqslant\sum1p$ do $tn_{n}$ nceon $\vert t$ v $\vert^{n}$ er $\leqslant$ ge $1$ a.bPsoalrumcoemntp,adraoinsconcodnevesérgriee.sAàintseirm $G$ es $($ p $t)$ oseisttifsd,éfilaniseérpieou $\sum$ r t $\vert$ o $p$ u $n$ t $t^{n}t\vert\in$ co $[$ n$-$ v $1$ e$,$ r $1$ g$]$ e. :

$n X$

$G_{X}$ est bien définie sur $[-1,1]$; le rayon de convergence de la série entière $\sum p_{n}t^{n}$ vérifie
$\square$
$R \geqslant 1$, et $G_{X}(1) = 1$.

**Commentaire du correcteur.** Le point à ne pas escamoter est $\sum p_{n} = 1$ : c'est lui qui fournit
la série majorante, et il vient du système complet d'événements, pas d'une évidence. Attention à ne
pas conclure « $R \geqslant 1$ donc $G_{X}$ est définie sur $[-1,1]$ » sans un mot de plus : la seule inégalité $R \geqslant 1$
ne dit rien du comportement **aux** bornes $t = \pm1$; c'est bien la convergence absolue, valable jusqu'en
s $\vert t$ é $\vert$ r $=$ ie e $1$ n,tqièurier)è.gle la question. Enfin $t = 0$ ne pose aucun problème ( $0^{0} = 1$ par convention dans une
### Q6.

**Stratégie.** On reconnaît, après avoir sorti $e^{-\lambda}$, la série exponentielle en $\lambda t$, de rayon de convergence
infini.

**Rédaction.** Si $X \hookleftarrow\rightarrow \mathcal{P}(\lambda)$ avec $\lambda > 0$, alors $P(X = n) = e^{-\lambda}\frac{\lambda^{n}}{n!}$ pour tout $n \in \mathbb{N}$. Soit $t \in \mathbb{R}$. Le

développement en série entière de l'exponentielle, $e^{z} =\sum_{+\infty}_{n\geqslant0} \frac{z^{n}}{n!}$, valable sur $\mathbb{R}$ tout entier, donne

$G_{X}(t) = \sum_{n=0}^{+\infty -\lambda}e \frac{\lambda^{n}}{n!} t^{n} = e\sum_{n=0}^{-\lambda} \frac{(\lambda t)^{n}}{n!} = e^{-\lambda} e^{\lambda t}.$

$\forall t \in \mathbb{R}, G_{X}(t) = e^{\lambda(t-1)} \square$

**Commentaire du correcteur.** L'énoncé demande de « rappeler et démontrer » : donner la
formule sans la ligne de calcul, ou sans citer le développement en série entière de l'exponentielle, ne
répond qu'à la moitié de la question. Contrôle de cohérence immédiat : $G_{X}(1) = e^{0} = 1$, comme il
se doit pour une fonction génératrice. Noter que la formule vaut sur $\mathbb{R}$ entier ( $R = +\infty$), ce qui est
plus fort que ce qu'assure la Q5.
### Q7.

**Stratégie.** L'énoncé impose la méthode : produit de Cauchy. Le travail se scinde en deux temps
totalement distincts — un temps « analyse » (le théorème du produit de Cauchy de deux séries
entières donne le coefficient $\sum^{n}_{k=0} a_{k}b_{n-k}$), un temps « probabilités » (ce coefficient est exactement
$P(X + Y = n)$, par système complet d'événements puis indépendance).

$j$ (valeur de $Y$ )
$5$

$4$
$\{k + j = n\}$
ici $n = 4$
$3$

$2$

$1$

$0 1 2 3 4 5 k$ (valeur de $X$)

**Figure 2** – Le coefficient d'indice $n$ du produit de Cauchy somme les couples $(k,j)$ de l'antidiagonale
$k + j = n$ : ce sont exactement les couples de valeurs $(X,Y )$ réalisant l'événement $(X + Y = n)$.

**Rédaction.** Posons $a_{n} = P(X = n)$ et $b_{n} = P(Y = n)$ pour $n \in \mathbb{N}$. D'après la Q5, les séries
entières $\sum a_{n}t^{n}$ et $\sum b_{n}t^{n}$ ont un rayon de convergence supérieur ou égal à $1$; elles convergent donc
absolument pour tout $t \in] - 1,1[$.
Produit de Cauchy. Soit $t \in] - 1,1[$. Le théorème du produit de Cauchy de deux séries entières
s'applique à l'intérieur du disque de convergence commun : la série $\sum c_{n}t^{n}$, où

$c_{n} = \sum_{k=0}^{n}a_{k} b_{n-k},$

converge absolument pour $\vert t\vert < 1$ et

$\Bigl(\sum_{n=0}^{+\infty}a_{n}t^{n}\Bigr)\Bigl(\sum_{n=0}^{+\infty}b_{n}t^{n}\Bigr) = \sum_{n=0}^{+\infty}c_{n} t^{n},$ c'est-à-dire $G_{X}(t)G_{Y} (t) = \sum_{n=0}^{+\infty}c_{n} t^{n}.$

Identification de $c_{n}$. Soit $n \in \mathbb{N}$. Comme $X$ et $Y$ sont à valeurs dans $\mathbb{N}$, l'événement $(X +Y = n)$
est la réunion des événements $(X = k) \cap (Y = n - k)$ pour $0 \leqslant k \leqslant n$ : si $X + Y = n$ alors $X \leqslant n$,
donc $X$ prend une valeur $k$ de $\{0,...,n\}$ et $Y$ vaut $n - k$. Ces $n + 1$ événements sont deux à deux
incompatibles (ils imposent des valeurs différentes à $X$). Par additivité finie, puis par indépendance
de $X$ et $Y$ :
$P(X + Y = n) = \sum_{k=0}^{n}P\bigl((X = k) \cap (Y = n - k)\bigr) = \sum_{k=0}^{n}P(X = k)P(Y = n - k) = \sum_{k=0}^{n}a_{k} b_{n-k} = c_{n}.$

Conclusion. La variable $X + Y$ est à valeurs dans $\mathbb{N}$, donc pour $t \in] - 1,1[$, $G_{X+Y} (t) =$
$\sum_{n\geqslant0} P(X + Y = n)t^{n} = \sum_{n\geqslant0} c_{n}t^{n} = G_{X}(t)G_{Y} (t)$.

$\forall t \in] - 1,1[, G_{X+Y} (t) = G_{X}(t)G_{Y} (t) \square$

**C** $k$ qu$)$ **o** e $\cap$ **m** $X($ **m** $Y$ e **e** $=$ t **n** $Y$ **t** $n$ **a**$-$ **i** s **r** o **e** $k$ ie$)$ **d** n $\bigr)$ t **u** eàn **co** vpa **r** r **r** loe **e** du **c** ur **t** is **e** td **u**:a **r** inl**.** sfa $\mathbb{N}$ Lut'ienlsedtédtpioreuentàdaacunesctseiesneesdrsrteonuittnieeplrsé—ecuislec,'efeotsitps,lauasiueqnmuipormbéoaernmntebdu $k$ eleceanvsatsrgeeure $0P$. eL $\bigl($ t $($ e $Xn$ fae $=$ itt

rend la somme finie ; pour des variables à valeurs dans $\mathbb{Z}$, l'antidiagonale de la figure serait infinie
et le produit de Cauchy des séries entières ne s'appliquerait plus. Enfin l'énoncé restreint à $] - 1,1[$
(intervalle ouvert) : c'est exactement le domaine où le théorème du produit de Cauchy est garanti
par la seule minoration $R \geqslant 1$; ne pas revendiquer l'égalité en $t = \pm1$ à ce stade.
### Q8.

**Stratégie.** On calcule $G_{Z}$ par la Q7 et la Q6, on reconnaît la fonction génératrice d'une loi de
Poisson, puis on conclut par unicité des coefficients d'un développement en série entière — c'est
cette dernière étape qui transforme une égalité de fonctions en une égalité de lois.

**Rédaction.** $X$ et $Y$ sont indépendantes, à valeurs dans $\mathbb{N}$, de lois $\mathcal{P}(\lambda)$ et $\mathcal{P}(\mu)$ avec $\lambda > 0$ et
$\mu > 0$. La variable $Z = X + Y$ est à valeurs dans $\mathbb{N}$. Pour $t \in] - 1,1[$, la Q7 puis la Q6 donnent

$G_{Z}(t) = G_{X}(t)G_{Y} (t) = e^{\lambda(t-1)} e^{\mu(t-1)} = e^{(\lambda+\mu)(t-1)}.$
Posons $\nu = \lambda + \mu > 0$ et $q_{n} = e^{-\nu} \frac{\nu^{n}}{n!}$ pour $n \in \mathbb{N}$. D'après la Q6 appliquée au paramètre $\nu$, la série

entière $\sum q_{n}t^{n}$ a un rayon de convergence infini et $\sum_{n\geqslant0} q_{n}t^{n} = e^{\nu(t-1)}$ pour tout $t \in \mathbb{R}$.
Ainsi les deux séries entières $\sum P(Z = n)t^{n}$ (de rayon $\geqslant 1$ d'après la Q5) et $\sum q_{n} t^{n}$ ont la
même somme sur $] - 1,1[$, intervalle ouvert non vide centré en $0$. Par unicité des coefficients du
développement en série entière d'une fonction, leurs coefficients coïncident :
$\forall n \in \mathbb{N}, P(Z = n) = q_{n} = e^{-(\lambda+\mu)}\frac{(\lambda + \mu)^{n}}{n!}.$

$Z = X + Y$ suit la loi de Poisson de paramètre $\lambda + \mu$. $\square$

**Commentaire du correcteur.** L'écueil est de s'arrêter à $G_{Z}(t) = e^{(\lambda+\mu)(t-1)}$ en concluant « donc
$Z$ suit $\mathcal{P}(\lambda + \mu)$ » sans justification : ce pas repose sur un théorème d'unicité qu'il faut nommer
(unicité du développement en série entière, ou de façon équivalente le fait que la fonction génératrice
caractérise la loi d'une variable à valeurs dans $\mathbb{N}$). On peut aussi retrouver le résultat par le calcul
dednuirfiebncitnq,ôuemene $\lambda$ d:é $+$ vlee $\mu$ lro $>$ épspu $0$ al,tnactto $\sum^{n}$ neds $t^{k}$ i $t^{=}$ li $e^{0}$ on $em^{-}$ d $ê^{\lambda}$'m $e^{\frac{\lambda^{k}}{k!}}$ xei $e$, $s^{-}$ te $e^{\mu}$ t $n^{\frac{\mu^{n-k}}{(n-k)!}}$ cceettde'uv $=$ néer $i^{\frac{e^{-(\lambda+\mu)}}{n!}}$ filociadtieonP $\sum^{n}$ oi $n^{k}$ i $s^{=}$ d $s^{0}$ éop $\bigl(n^{n}e^{k}$ dn $\bigr)\lambda$ e $d^{k}$ ac $\mu$ ne $t^{n}$ e $p^{-}a^{k}$ ersaetmtueènntrbeino.vnocqounatnrtôllea. Vfoérrmifiueler

## Problème — Partie I : calcul d'une intégrale

Dans toute cette partie, pour $x > 0$, $g(x) = \int_{-\infty}^{+\infty} \frac{x}{x^{2} + t^{2}} e^{it} dt$.
### Q9.

**Stratégie.** « Bien définie » signifie ici : pour chaque $x > 0$ fixé, la fonction intégrée est continue
par morceaux et intégrable sur $\mathbb{R}$. On majore son module et on compare à une intégrale de Riemann
convergente.

**Rédaction.** Fixons $x > 0$ et posons $\varphi_{x}(t) = \frac{x}{x^{2} + t^{2}} e^{it}$ pour $t \in \mathbb{R}$.

Continuité. Comme $x > 0$, on a $x^{2} + t^{2} \geqslant x^{2} > 0$ pour tout $t$ : le dénominateur ne s'annule pas,
et $\varphi_{x}$ est continue sur $\mathbb{R}$, à valeurs complexes.
Intégrabilité. Pour tout $t \in \mathbb{R}$, $\vert e^{it}\vert = 1$, donc

$\vert\varphi_{x}(t)\vert = \frac{x}{x^{2} + t^{2}} \vert_{t\vert\rightarrow}\sim_{+\infty} \frac{x}{t^{2}}.$

Or $t \mapsto 1/t^{2}$ est intégrable sur $[1,+\infty[$ et sur $] - \infty,-1]$ (intégrale de Riemann d'exposant $2 > 1$),
$\vert$ e $\varphi$ t $\vert\vert\varphi e_{x}$ s $\vert$ teisnttécgornatbinleuesudron $\mathbb{R}$ c. intégrable sur le segment $[-1,1]$. Par comparaison de fonctions positives,
$x$
Donc $\varphi_{x}$ est intégrable sur $\mathbb{R}$ et l'intégrale définissant $g(x)$ converge absolument.

$g$ est bien définie sur $]0,+\infty[$. $\square$

**Commentaire du correcteur.** Le rôle de l'hypothèse $x > 0$ doit être écrit : c'est elle qui empêche
l'annulation du dénominateur en $t = 0$ (pour $x = 0$ l'intégrande vaut $0$ hors de l'origine mais n'est
ppesaatsrsadauénfitsrnepieechretones.e $0$,qeute $g1($, $0$ o$)$ un'la'ouurbailtiepra; sicdie $t$ seesntsrédeal,ndsocnecttleeémcroitduurlee)v. aÉuctueexiladcteermédenatct $1$ ioent:lammajaojroerrat $\vert$ i $eo^{it}$ n $\vert$
### Q10.

**Stratégie.** Le changement de variable $t = xu$ est dicté par la forme homogène de l'intégrande.
Une fois l'intégrale mise sous cette forme, la majoration du module est immédiate et indépendante
de $x$ : c'est tout l'intérêt de l'opération.

$x = 0,3$
$3 x = 1$
$x = 3$

$2$

$1$

$\frac{t}{-6 -4 -2 2 4 6}$

**Figure 3** – Module de l'intégrande, $t \mapsto x/(x^{2} + t^{2})$, pour trois valeurs de $x$. Son intégrale sur $\mathbb{R}$
vaut $\pi$ quelle que soit la valeur de $x > 0$ : la courbe s'aplatit et s'élargit sans que l'aire change.
Quand $x \rightarrow 0^{+}$, la masse se concentre en $t = 0$, où $e^{it} = 1$ — c'est l'origine de la limite $\pi$ de la Q11.

**Rédaction.** Fixons $x > 0$. L'application $u \mapsto xu$ est une bijection de classe $\mathcal{C}^{1}$, strictement
croissante, de $\mathbb{R}$ sur $\mathbb{R}$; l'intégrale étant absolument convergente (Q9), le changement de variable
$t = xu$, $dt = xdu$, est licite :

$g(x) = \int_{-\infty}^{+\infty} \frac{x}{x^{2} + t^{2}} e^{it} dt = \int_{-\infty}^{+\infty} \frac{x}{x^{2} + x^{2}u^{2}} e^{ixu} xdu = \int_{-\infty}^{+\infty} \frac{x^{2}}{x^{2}(1 + u^{2})} e^{ixu} du.$

$\forall x > 0, g(x) = \int_{-\infty}^{+\infty} \frac{e^{ixu}}{1 + u^{2}} du$

Bornitude. Pour tout $x > 0$, en majorant le module de l'intégrale par l'intégrale du module :

$\vert g(x)\vert \leqslant \int_{-\infty}^{+\infty} \frac{e^{ixu}}{1 + u^{2}}\vert \vert du = \int_{-\infty}^{+\infty} \frac{du}{1 + u^{2}} =_{A\rightarrow}lim_{+\infty}\bigl[arctanu\bigr]_{-A}^{A} = \frac{\pi}{2} - \Bigl(-\frac{\pi}{2}\Bigr) = \pi.$

$g$ est bornée sur $]0,+\infty[$, avec $\vert g(x)\vert \leqslant \pi$ pour tout $x > 0$. $\square$

**Commentaire du correcteur.** Le facteur $x$ du numérateur et le $x$ du jacobien se combinent en
$x^{2}$ qui se simplifie exactement avec le $x^{2}$ du dénominateur : une erreur d'un facteur $x$ ici propage une
fausse dépendance en $x$ jusqu'à la Q14. La majoration finale doit faire apparaître explicitement que
la borne $\pi$ ne dépend pas de $x$ — c'est le sens de « bornée sur $]0,+\infty[$ ». Écueil de vocabulaire : « $g$
eestteblloernneéel'»estn'de'satilpleausr«s p $\vert g$ a $\vert$ sa(dlamQet14undomnanxeirmau $\vert g$ m $(x$ »$)\vert$; $=$ on $\pi$ n $e'_{-}a_{x}$ p $<$ as $\pi$ b).esoin ici que la borne soit atteinte,
### Q11.

**Stratégie.** Sous la forme obtenue en Q10, la variable $x$ n'apparaît plus que dans $e^{ixu}$, dont le
module vaut $1$ : la domination par $u \mapsto 1/(1 + u^{2})$ est valable jusqu'en $x = 0$. On applique donc le
théorème de continuité d'une intégrale à paramètre sur $[0,+\infty[$, et la limite cherchée est simplement
la valeur en $0$.

**Rédaction.** Posons, pour $(x,u) \in [0,+\infty[\times\mathbb{R}$, $h(x,u) = \frac{e^{ixu}}{1 + u^{2}}$, et $\Gamma(x) = \int_{-\infty}^{+\infty} h(x,u)du$.

Vérifions les hypothèses du théorème de continuité d'une intégrale à paramètre.
— Pour tout $x \in [0,+\infty[$, $u \mapsto h(x,u)$ est continue sur $\mathbb{R}$.

— Pour tout $u \in \mathbb{R}$, $x \mapsto h(x,u)$ est continue sur $[0,+\infty[$ (composée de $x \mapsto ixu$ et de l'exponentielle
complexe).
— **Domination** : pour tous $x \geqslant 0$ et $u \in \mathbb{R}$, $\vert h(x,u)\vert = \frac{1}{1 + u^{2}} =: \phi(u)$, et $\phi$ est continue, positive

et intégrable sur $\mathbb{R}$ (d'intégrale $\pi$, calculée en Q10). La fonction $\phi$ ne dépend pas de $x$.

Le théorème s'applique : $\Gamma$ est continue sur $[0,+\infty[$. Or, d'après la Q10, $\Gamma$ coïncide avec $g$ sur
$]0,+\infty[$, et
$\Gamma(0) = \int_{-\infty}^{+\infty} \frac{du}{1 + u^{2}} = \pi.$

La continuité de $\Gamma$ en $0$ s'écrit $lim_{x\rightarrow0}+ \Gamma(x) = \Gamma(0)$, c'est-à-dire

$lim_{+} g(x) = \pi \square$
$x\rightarrow0$

**Commentaire du correcteur.** L'erreur de méthode consiste à travailler sur l'expression initiale
$\int$ ld'ion $x$ mt $e$ é $i^{i}$ n $g^{t}/$ ra $($ at $x$ ni $o^{2}$ dne $+$ uyn $t^{2}$ ei$)$ fsot $d$ r $t$ mlaeetfoeànnc« $x$ tionpn'aessnstuedrllieàsp(lpoanouilbirmle $t$ its$/=$ eous $0$ so)u,csectelt'eqinuftoiérdgmroaenl,nepe»uraisqitquu $0$ aena $s$ du $upx$ lie $\rightarrow\vert$ u $x/$ d $0($ e $x^{+}\pi_{2}+$:—l $ta_{2}$ e$)$ l $\vert$ tim $=$ diet $1$ ef$/$ a $x$ siitmeaxpuplcleousndeee.

$t$
C'est le changement de variable de la Q10 qui rend la domination possible : il faut donc partir de
la forme en $u$. Second point de rigueur : le théorème s'applique sur un intervalle, et l'on prend soin
d'inclure $x = 0$ dans cet intervalle, faute de quoi on obtient la continuité sur $]0,+\infty[$ — qui ne dit
rien de la limite en $0^{+}$.
### Q12.

**Stratégie.** Ici, au contraire de la Q11, il faut revenir à l'expression **initiale**. Dériver sous le signe
intégral la forme en $u$ ferait descendre des facteurs $iu$ et produirait $u^{2}/(1 + u^{2})$, qui n'est pas
intégrable : la dérivation doit porter sur la variable $x$ de $\frac{x}{x^{2} + t^{2}}$, où chaque dérivation gagne une

puissance de $(x^{2} + t^{2})$ au dénominateur.

**Rédaction.** Posons $\varphi(x,t) = \frac{x}{x^{2} + t^{2}} e^{it}$ sur $]0,+\infty[\times\mathbb{R}$. Un calcul direct donne, pour $x > 0$ et

$t \in \mathbb{R}$,

$\frac{\partial\varphi}{\partial x}(x,t) = e^{it} \frac{(x^{2} + t^{2}) - x \cdot 2x}{(x^{2} + t^{2})^{2}} = e^{it} \frac{t^{2} - x^{2}}{(x^{2} + t^{2})^{2}}, \frac{\partial^{2}\varphi}{\partial x^{2}}(x,t) = e^{it} \frac{2x(x^{2} - 3t^{2})}{(x^{2} + t^{2})^{3}}$

(le second calcul est détaillé en Q13). Fixons $0 < a \leqslant b$ et vérifions les hypothèses du théorème de
régularité $\mathcal{C}^{2}$ d'une intégrale à paramètre sur le segment $[a,b]$.
— Pour tout $x \in [a,b]$, les fonctions $t \mapsto \varphi(x,t)$ et $t \mapsto \frac{\partial\varphi}{\partial x}(x,t)$ sont continues et intégrables sur $\mathbb{R}$
(voir les dominations ci-dessous); $t \mapsto \frac{\partial^{2}\varphi}{\partial x^{2}}(x,t)$ est continue sur $\mathbb{R}$.
— Pour tout $t \in \mathbb{R}$, $x \mapsto \varphi(x,t)$ est de classe $\mathcal{C}^{2}$ sur $[a,b]$ : c'est une fraction rationnelle en $x$ dont
le dénominateur $x^{2} + t^{2} \geqslant a^{2} > 0$ ne s'annule pas.
— **Dominations sur** $[a,b]$**, indépendantes de** $x$**.** Pour $x \in [a,b]$ et $t \in \mathbb{R}$ :

$\vert\varphi(x,t)\vert = \frac{x}{x^{2} + t^{2}} \leqslant \frac{b}{a^{2} + t^{2}} =: \phi_{0}(t);$

$\vert\frac{\partial\varphi}{\partial x}(x,t)\vert = \frac{\vert t^{2} - x^{2}\vert}{(x^{2} + t^{2})^{2}} \leqslant \frac{t^{2} + x^{2}}{(x^{2} + t^{2})^{2}} = \frac{1}{x^{2} + t^{2}} \leqslant \frac{1}{a^{2} + t^{2}} =: \phi_{1}(t);$

$\vert\frac{\partial^{2}\varphi}{\partial x^{2}}(x,t)\vert = \frac{2x\vert x^{2} - 3t^{2}\vert}{(x^{2} + t^{2})^{3}} \leqslant \frac{2b(x^{2} + 3t^{2})}{(x^{2} + t^{2})^{3}} \leqslant \frac{6b(x^{2} + t^{2})}{(x^{2} + t^{2})^{3}} = \frac{6b}{(x^{2} + t^{2})^{2}} \leqslant \frac{6b}{(a^{2} + t^{2})^{2}} =: \phi_{2}(t),$

où l'on a utilisé $x^{2} + 3t^{2} \leqslant 3(x^{2} + t^{2})$. Les trois fonctions $\phi_{0},\phi_{1},\phi_{2}$ sont continues, positives et
intégrables sur $\mathbb{R}$ (équivalentes en $\pm\infty$ à $b/t^{2}$, $1/t^{2}$ et $6b/t^{4}$ respectivement).

Le théorème s'applique : $g$ est de classe $\mathcal{C}^{2}$ sur $[a,b]$, avec

$g^{\prime}(x) = \int_{-\infty}^{+\infty} \frac{\partial\varphi}{\partial x}(x,t)dt, g^{\prime\prime}(x) = \int_{-\infty}^{+\infty} \frac{\partial^{2}\varphi}{\partial x^{2}}(x,t)dt.$

Comme tout point de $]0,+\infty[$ est intérieur à un tel segment $[a,b]$ (prendre par exemple $a = x_{0}/2$ et
$b = 2x_{0}$) et que la régularité est une propriété locale :

$g$ est de classe $\mathcal{C}^{2}$ sur $]0,+\infty[$, et $g^{\prime\prime}(x) = \int_{-\infty}^{+\infty} \frac{2x(x^{2} - 3t^{2})}{(x^{2} + t^{2})^{3}} e^{it} dt$. $\square$

**Commentaire du correcteur.** Trois exigences se cumulent et sont fréquemment tronquées. (i)
La domination doit être établie sur un segment $[a,b]$ inclus dans $]0,+\infty[$, pas sur $]0,+\infty[$ tout entier :
la borne $\phi_{2}$ contient un facteur $b$ et un $a$ au dénominateur, elle explose si l'on fait tendre $a$ vers
$0$. Il faut ensuite dire explicitement pourquoi le recollement local donne le résultat global. (ii) Le
théorème $\mathcal{C}^{k}$ demande, outre la domination de la dérivée d'ordre $k$, l'intégrabilité des dérivées d'ordre
t $tj_{2}$ r $<$ i$-$ an $kxg_{2}$ u: llcaeoisrmem)paleijsqoturaleetiigonenussttie $\phi$ l $e^{0}$ qmueeitnr $\phi$ te$.^{1}$ ndnelasopnrtempaièsrdeédcoomraitnivaetiso.n(iiimi)mLéedpiaatsesa;gcehe $\vert tr^{2}$ ch$-$ e $xr^{2}$ à $\vert$ d $\leqslant$ is $tc^{2}$ u $+$ te $xr^{2}$ le(isnigégnaelidteé
### Q13.

**Stratégie.** Le calcul demandé révèle que $(x,t) \mapsto x/(x^{2} +t^{2})$ est harmonique : la somme des deux
dérivées secondes est nulle. On peut alors remplacer, sous l'intégrale, la dérivation en $x$ par l'opposé
de la dérivation en $t$, et faire tomber cette dernière sur $e^{it}$ par deux intégrations par parties. Chaque
dérivation de $e^{it}$ produit un facteur $i$, et $(-i)^{2} = -1$ compense le signe.

**Rédaction.** Posons $\psi(x,t) = \frac{x}{x^{2} + t^{2}}$ sur $]0,+\infty[\times\mathbb{R}$.

Dérivées en $x$. On a vu en Q12 que $\frac{\partial\psi}{\partial x} = \frac{t^{2} - x^{2}}{(x^{2} + t^{2})^{2}}$. En dérivant à nouveau (règle du quotient,

avec $\frac{\partial}{\partial x}(x^{2} + t^{2})^{2} = 2(x^{2} + t^{2}) \cdot 2x$) :

$\frac{\partial^{2}\psi}{\partial x^{2}} = \frac{-2x(x^{2} + t^{2})^{2} - (t^{2} - x^{2}) \cdot 4x(x^{2} + t^{2})}{(x^{2} + t^{2})^{4}} = \frac{-2x(x^{2} + t^{2}) - 4x(t^{2} - x^{2})}{(x^{2} + t^{2})^{3}} = \frac{2x(x^{2} - 3t^{2})}{(x^{2} + t^{2})^{3}},$

puisque $-2x^{3} - 2xt^{2} - 4xt^{2} + 4x^{3} = 2x^{3} - 6xt^{2}$.
Dérivées en $t$. De même $\frac{\partial\psi}{\partial t} = \frac{-2xt}{(x^{2} + t^{2})^{2}}$, puis

$\frac{\partial^{2}\psi}{\partial t^{2}} = \frac{-2x(x^{2} + t^{2})^{2} + 2xt \cdot 4t(x^{2} + t^{2})}{(x^{2} + t^{2})^{4}} = \frac{-2x(x^{2} + t^{2}) + 8xt^{2}}{(x^{2} + t^{2})^{3}} = \frac{-2x(x^{2} - 3t^{2})}{(x^{2} + t^{2})^{3}}.$

$\frac{\partial^{2}}{\partial x^{2}}\bigl(\frac{x}{x^{2} + t^{2}}\bigr) + \frac{\partial^{2}}{\partial t^{2}}\bigl(\frac{x}{x^{2} + t^{2}}\bigr) = 0$ pour tout $(x,t) \in]0,+\infty[\times\mathbb{R}.$

Équation différentielle. Fixons $x > 0$ et notons $\psi_{x} : t \mapsto \psi(x,t)$, de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$. D'après la
Q12 puis l'identité ci-dessus,

$g^{\prime\prime}(x) = \int_{-\infty}^{+\infty} \frac{\partial^{2}\psi}{\partial x^{2}}(x,t)e^{it} dt = -\int_{-\infty}^{+\infty} \psi_{x}^{\prime\prime}(t)e^{it} dt.$

Calculons $J = \int_{\mathbb{R}} \psi_{x}^{\prime\prime}(t)e^{it} dt$ par deux intégrations par parties. Les fonctions $\psi_{x}$, $\psi_{x}^{\prime}$ et $\psi_{x}^{\prime\prime}$ sont
continues sur $\mathbb{R}$ et vérifient, quand $\vert t\vert \rightarrow +\infty$,

$\psi_{x}(t) = \frac{x}{x^{2} + t^{2}} \sim \frac{x}{t^{2}}, \psi_{x}^{\prime}(t) = \frac{-2xt}{(x^{2} + t^{2})^{2}} \sim \frac{-2x}{t^{3}}, \psi_{x}^{\prime\prime}(t) = \frac{-2x(x^{2} - 3t^{2})}{(x^{2} + t^{2})^{3}} \sim \frac{6x}{t^{4}};$

$A$ en $>$ pa $0$ r,tliecsulfioenrc $\psi$ t $i_{x}$ o $($ n $t$ s$)$ é $\rightarrow$ tan $0$ tedte $\psi c_{x}^{\prime}$ la $($ s $t)$ se $\rightarrow\mathcal{C}_{1}0$ suern $[\pm-\infty A,$, $A$ e$]$ t:les trois fonctions sont intégrables sur $\mathbb{R}$. Pour

$\int_{-A A}^{A} \psi_{x}^{\prime\prime}(t)e^{it} dt = \Bigl[\psi_{x}^{\prime}(t)e^{it}\Bigr]_{-A}^{A} - i\int_{-A A}^{A} \psi_{x}^{\prime}(t)e^{it} dt,$

$\int_{-A} \psi_{x}^{\prime}(t)e^{it} dt = \Bigl[\psi_{x}(t)e^{it}\Bigr]_{-A}^{A} - i\int_{-A} \psi_{x}(t)e^{it} dt.$

Fmdoaênimscoenspoteunrd $\psi$ r $e_{x}^{\prime}$. $A$ Lvesertsro $+$ is $\infty$ i.ntLéegsraclreoschcoentsvetregnednetnt(invteérgsr $0$ ancdaers $\vert$ i $\psi n^{x}$ té $(\pm$ gr $A$ ab$)e$ l $e^{\pm}s^{i})^{A}$. $\vert$ L $=$ a $\vert$ s $\psi$ e $c^{x}$ o $(\pm$ nd $A$ e$)\vert$ lig $\rightarrow$ ne $0$ deotnndee

$K := \int_{\mathbb{R}} \psi_{x}^{\prime}(t)e^{it} dt = -ig(x),$

puis la première
$J = -iK = -i \times (-ig(x)) = i^{2} g(x) = -g(x).$

Finalement $g^{\prime\prime}(x) = -J = g(x)$, et ceci pour tout $x > 0$.

$g$ est solution sur $]0,+\infty[$ de l'équation différentielle $y^{\prime\prime} - y = 0$. $\square$

**Commentaire du correcteur.** Le calcul de $\partial^{2}\psi/\partial t^{2}$ est celui où l'on perd le plus souvent un
signe : on peut le contrôler en constatant a posteriori que les deux dérivées secondes sont opposées, et
en testant l'identité sur une valeur numérique — par exemple $x = 1$, $t = 1$ donne $\partial_{x}^{2}\psi = 2(1-3)/8 =$
$-1/2$ et $\partial_{t}^{2}\psi = +1/2$. Deux exigences dans la seconde partie : (i) l'intégration par parties se fait sur
un segment $[-A,A]$ puis on passe à la limite — l'écrire directement entre $-\infty$ et $+\infty$ suppose sans le
dire la convergence des trois morceaux; (ii) il faut justifier que les termes de bord s'annulent, ce qui
prreeadproopnseanrestui $+$ ers $g\psi(f^{x}x$ a$,)$ it $\psi—^{\prime x}$ so $\rightarrow$ rct'ei $0$ rs,t$-$-eàt $i$-,dneiortenl $y$ es $u_{\prime\prime}$ pr$-$ rloe $y$ dsu $=$ eiut $0$ l $($ ce$-$ at $i$ r$)$ n $a^{2}$ octn $=$ èr $ye_{\prime}-_{\prime}$ b $+1$ or $y$ cno $=$ émdb $0$ ei.n $eé^{it}$.auPisèiggenede$-$ sigvnenea:ncthdaqeule'hianrtmégornaitciiotné
### Q14.

**Stratégie.** On résout l'équation linéaire d'ordre $2$ à coefficients constants, ce qui laisse deux
constantes complexes; la bornitude (Q10) tue le terme exponentiellement croissant, la limite en
$0^{+}$ (Q11) fixe la constante restante.

**Rédaction.** L'équation $y^{\prime\prime} - y = 0$ est une équation différentielle linéaire homogène d'ordre $2$ à
coefficients constants; son équation caractéristique $r^{2} - 1 = 0$ a pour racines $1$ et $-1$, distinctes.
vCeocmtomrieel $g$ coemstplàexveal $\bigl\{$ e $x$ ur $\mapsto$ s c $A$ om $e_{x}$ p $+$ lex $B$ es $e,_{-x}$ l'e$;$ ns $($ e $A$ m$,B$ bl$)$ e $\in$ de $\mathbb{C}_{2}$ se $\bigr\}$ s. solutions sur l'intervalle $]0,+\infty[$ est le plan

D'après la Q13, il existe donc $(A,B) \in \mathbb{C}^{2}$ tel que

$\forall x > 0, g(x) = Ae^{x} + B e^{-x}.$

Élimination de $A$. D'après la Q10, $g$ est bornée sur $]0,+\infty[$. Or $e^{-x}g(x) = A+Be^{-2x} -_{x}-_{\rightarrow}-_{+}-_{\infty}\rightarrow A$.

Spiou $A$ r $/=$ tou $0$ t, $x$ alo $>$ rs $0$. $\vert g(x)\vert \sim \vert A\vert e^{x} \rightarrow +\infty$, ce qui contredit la bornitude. Donc $A = 0$ et $g(x) = Be^{-x}$

unicDitéétedremlianalitmiointe,de $BB=$. $\pi$ D.'après la Q11, $g(x) \rightarrow \pi$ quand $x \rightarrow 0^{+}$ ; par ailleurs $Be^{-x} \rightarrow B$. Par

$\forall x > 0, g(x) = \int_{-\infty}^{+\infty} \frac{e^{ixu}}{1 + u^{2}} du = \pi e^{-x} \square$

**Remarque.** Contrôle : $g$ est à valeurs réelles positives, ce que confirme la formule. On le voit
directement sur la forme de la Q10, où la partie imaginaire $\int_{\mathbb{R}} sin(xu)/(1 + u^{2})du$ est nulle par
$\pi$ im $e_{-}p_{x}$ ar $\leqslant$ ité $\pi$ daevelc'inlatéQgr1a0n.de. La valeur « limite » $\pi e^{-0} = \pi$ est cohérente avec la Q11, et $\vert g(x)\vert =$

$3 g(x) = \pi e^{-x}$
$y = \pi$ **(borne de la Q10)**

$2$

$1$

$\frac{x}{1 2 3 4}$

**Figure 4** – La fonction $g$. Le point marqué en $x = 0$ est la limite $\pi$ établie en Q11; la droite $y = \pi$
est la borne de la Q10, effectivement jamais atteinte sur $]0,+\infty[$.

**Commentaire du correcteur.** L'énoncé dit « déterminer une expression » : il attend une
forme close, pas une famille de solutions. Deux fautes possibles. (i) Oublier que les constantes
sont complexes : $g$ est a priori à valeurs dans $\mathbb{C}$, et rien n'autorise à supposer $A,B$ réels avant d'avoir
prouvé que $g$ est réelle. Le raisonnement ci-dessus n'en a pas besoin. (ii) Éliminer $A$ « parce que $g$
tend vers $0$ en $+\infty$ » : cette limite n'a pas été établie, seule la bornitude l'a été, et c'est elle qu'il
faut invoquer. Noter enfin que les deux questions préliminaires servent ici et seulement ici : sans la
Q10 on ne peut pas éliminer $A$, sans la Q11 on ne peut pas calculer $B$.
## Problème — Partie II : formule sommatoire de Poisson

Rappel des notations : $f(t) = \frac{1}{1 + t^{2}}$ pour $t \in \mathbb{R}$, et $F(x) = \sum_{n=0}^{+\infty}f(x + n) + \sum_{n=1}^{+\infty}f(x - n)$.

$3$

$2$

$F$ (somme de toutes les bosses)
$1 x \mapsto f(x + n)$, $x \mapsto f(x - n)$

$\frac{x}{-2 -1 1 2}$

**Figure 5** – Périodisation de $f$. Les courbes fines sont les translatées entières de $f$ ; leur somme $F$
(courbe épaisse) est $1$-périodique. L'échelle verticale masque le fait que $F$ n'est pas constante : son
amplitude, calculée en Q22, ne vaut que $0,023$ environ.
### Q15.

**Stratégie.** Deux points indépendants. Pour la bonne définition, on compare à une série de
Riemann. Pour la périodicité, on effectue un décalage d'indice dans chacune des deux sommes : le
terme $n = 0$ de la première « bascule » dans la seconde.

**Rédaction.** Bonne définition. Fixons $x \in \mathbb{R}$. Les termes $f(x+n) = \frac{1}{1 + (x + n)^{2}}$ sont strictement

positifs et
$n^{2}f(x + n) = \frac{n^{2}}{1 + (x + n)^{2}} -_{n}-_{\rightarrow}--_{+}-_{\infty}\rightarrow 1,$ donc $f(x + n)_{n\rightarrow}\sim_{+\infty} \frac{1}{n^{2}}.$

La série $\sum1/n^{2}$ est une série de Riemann convergente ( $\alpha = 2 > 1$); par comparaison de séries
àcontevremrgeesnpceosdietif $\sum$ s, $\sum_{n\geqslant1}^{n}f^{\geqslant}(^{0}xf-(xn)+$. D $n)$ onccon $F$ v $($ e $x$ r$)$ gee.stLbeiemnêdméfienaier,guetmleenstd,eauvxecsér $ni^{2}$ e $f$ s $($ c $x$ on$-$ ve $n$ rg$)$ e $\rightarrow$ nt a $1$ b,sdolounmneenlta.

$1$-périodicité. Soit $x \in \mathbb{R}$. Les deux séries qui définissent $F(x + 1)$ convergent (d'après ce qui
précède, appliqué au réel $x + 1$), et un décalage d'indice dans une série convergente ne change pas
sa somme. Avec $m = n + 1$ dans la première et $p = n - 1$ dans la seconde :
$F(x + 1) = \sum_{n=0}^{+\infty}f(x + 1 + n) + \sum_{n=1}^{+\infty}f(x + 1 - n) = \sum_{m=1}^{+\infty}f(x + m) + \sum_{p=0}^{+\infty}f(x - p).$

En isolant le terme $p = 0$ de la seconde somme, qui vaut $f(x)$ :
$F(x + 1) = \sum_{m=1}^{+\infty}f(x + m) + f(x) + \sum_{p=1}^{+\infty}f(x - p) = \Bigl(f(x) + \sum_{m=1}^{+\infty}f(x + m)\Bigr)+\sum_{p=1}^{+\infty}f(x - p) = F(x).$

$\{ =\sum \}\{_{f(x+n)} \}$
$n\geqslant0$

$F$ est bien définie sur $\mathbb{R}$ et $1$-périodique. $\square$

**Commentaire du correcteur.** La somme $F(x)$ n'est rien d'autre que $\sum_{n\in\mathbb{Z}} f(x + n)$, écrite
en deux morceaux parce que la sommation sur $\mathbb{Z}$ n'est pas au programme sous cette forme; c'est
précisément pour cela que la périodicité demande un décalage soigné et non une phrase du type «
c'est évident par translation ». Le terme $n = 0$ est le point sensible : il figure dans la première somme
et pas dans la seconde, et c'est lui qui se déplace lors du décalage. Écueil de rigueur sur la bonne
définition : un équivalent ne suffit à conclure que pour des séries de signe constant — ici les termes
sont positifs, il faut le dire.

### Q16.

**Stratégie.** Sur le segment $[0,1]$, on majore chaque terme par une constante sommable
indépendante de $x$ : c'est la convergence normale, qui entraîne la convergence uniforme et donc la
continuité de la somme. Le passage de $[0,1]$ à $\mathbb{R}$ se fait par périodicité, avec un recollement soigné
aux entiers.

**Rédaction.** Pour $n \in \mathbb{N}$ posons $u_{n} : x \mapsto f(x+n)$ et, pour $n \geqslant 1$, $v_{n} : x \mapsto f(x-n)$. Ces fonctions
sont continues sur $[0,1]$, comme composées de $f$ (continue sur $\mathbb{R}$) et de translations.

Convergence normale sur $[0,1]$. Soit $x \in [0,1]$.
— Pour $n \geqslant 1$ : $x+n \geqslant n > 0$, donc $(x+n)^{2} \geqslant n^{2}$ et $\vert u_{n}(x)\vert = \frac{1}{1 + (x + n)^{2}} \leqslant \frac{1}{1 + n^{2}} \leqslant \frac{1}{n^{2}}$. Ainsi

$\Vert u_{n}\Vert_{\infty,[0,1]} \leqslant 1/n^{2}$, terme général d'une série de Riemann convergente.
— Pour $n \geqslant 2$ : $x - n \leqslant 1 - n < 0$, donc $\vert x - n\vert = n - x \geqslant n - 1 \geqslant 1$ et $\vert v_{n}(x)\vert = \frac{1}{1 + (x - n)^{2}} \leqslant$

$\frac{1}{1 + (n - 1)^{2}} \leqslant \frac{1}{(n - 1)^{2}}$, terme général d'une série convergente.

Les séries $\sum_{n\geqslant1} u_{n}$ et $\sum_{1}_{n\geqslant2} v_{n}$ convergent donc normalement sur $[0,1]$, donc uniformément. Les
termes restants $u_{0}$ et $v$ sont continus sur $[0,1]$ et n'affectent ni la nature ni la continuité. La somme
d'une série uniformément convergente de fonctions continues sur $[0,1]$ étant continue sur $[0,1]$, on
conclut que $F$ est continue sur $[0,1]$.
Passage à $\mathbb{R}$. La Q15 et une récurrence immédiate donnent $F(y + k) = F(y)$ pour tout $y \in \mathbb{R}$ et
ltaouctom $k$ p $\in$ o $\mathbb{Z}$ sé.eSdoeitla $k$ t $\in$ ra $\mathbb{Z}$ ns:laptoiuonr $x$ co $\in$ nt $[$ i $k$ n$,$ u $k$ e $+x1\mapsto]$ o $x$ n$-$ a $xk -$ et $k$ d $\in$ e $F[0_{\vert[},_{0}1_{,1}]_{]}$,etel $F$ le $($ e $x$ s$)$ t $=$ do $F$ n $($ c $x$ c$-$ on $k$ t$)$ in;uaeinssuir $F[k^{\vert[k},^{,}k^{k+}+^{1]}1$ e$]$ s.t

Soit maintenant $x_{0} \in \mathbb{R}$ et $k = \lfloor x_{0}\rfloor$, de sorte que $x_{0} \in [k,k + 1[$. La fonction $F$ est continue sur
$[k - 1,k]$ et sur $[k,k + 1]$, et ces deux restrictions prennent la même valeur $F(k)$ au point commun
$k$ : par recollement, $F$ est continue sur $[k - 1,k + 1]$. Comme $x_{0} \in]k - 1,k + 1[$, $F$ est continue en
$x_{0}$. Ceci valant pour tout $x_{0}$ :

$F$ est continue sur $[0,1]$, et continue sur $\mathbb{R}$. $\square$

**Commentaire du correcteur.** Le décalage d'indice dans la majoration de $v_{n}$ est le piège
cqfiaunlaicnudtleaittétoeinrrmoene:spdnoéfiuenrcih $x$ ea $\in$—ng $[0$ eil$,$ p $1$ faa$]$ suettla $n$ trna $=$ aitt $1$ eur,r $x$ e $n-$ d $=$'u $n1$ npeàasrpécraoiruet.r,tSc $[$ ue$-$ rq $1$ lu$,$ e $0$ i$]$ peaesttss $\vert$ sa $v$ a $g^{1}$ ne $\vert$ snàc'eo $\mathbb{R}$ snts:épqdauisreemnc«aejo $F$ pruéeispstqaurc'o $1$ un$/$ nt $($ i $n$ nnuo$-$ me $1$ bs$)$ u $r^{2}$ er,

$[0,1]$ et $1$-périodique donc continue sur $\mathbb{R}$ » sans un mot de plus laisse de côté exactement le point
délicat, la continuité aux entiers, où il faut recoller deux morceaux. Enfin, la convergence normale
établie ici est réutilisée telle quelle en Q17 : il est rentable de l'énoncer proprement.
### Q17.

**Stratégie.** On intervertit somme et intégrale sur le segment $[0,1]$, ce qui est légitime par la
convergence uniforme de la Q16. Chaque intégrale sur $[0,1]$ devient, après translation, une intégrale
sur $[n,n + 1]$ ou $[-n,-n + 1]$, et la relation de Chasles recolle tous ces morceaux en une intégrale
sur $\mathbb{R}$.

**Rédaction.** Soit $k \in \mathbb{Z}$. D'après les Q15 et Q16, $F$ est continue sur $\mathbb{R}$ et $1$-périodique, donc
$c_{k}(F) = \int^{1}_{0} F(t)e^{-2i\pi kt} dt$ a un sens.

Interversion. Avec les notations de la Q16, les s $\sum_{-2i\pi kt}$ éries $u$ e $\sum_{-2i\pi kt n}$ t $v_{n}$ convergent normalement
sur $[0,1]$; comme $\vert e^{-2i\pi kt}\vert = 1$, les séries $\sum u_{n}(t)e$ et $\sum^{n}v (t)e$ convergent elles aussi

normalement, donc uniformément, sur le segment $[0,1]$, et leurs termes sont continus. Le théorème
d'intégration terme à terme d'une série de fonctions uniformément convergente sur un segment
s'applique :
$c_{k}(F) = \sum_{n=0 0}^{+\infty}\int^{1} f(t + n)e^{-2i\pi kt} dt + \sum_{n=1 0}^{+\infty}\int^{1} f(t - n)e^{-2i\pi kt} dt.$

Translation. Dans la première famille d'intégrales, le changement de variable affine $s = t + n$
donne, comme $e^{2i\pi kn} = 1$ (car $kn \in \mathbb{Z}$) :

$\int_{0}^{1} f(t + n)e^{-2i\pi kt} dt = \int_{n n+1}^{n+1} f(s)e^{-2i\pi k(s-n)} ds = e\int_{n}^{n+1 2i\pi kn} f(s)e^{-2i\pi ks} ds$

$= \int_{n} f(s)e^{-2i\pi ks} ds.$

De même, avec $s = t - n$ : $\int_{0}^{1} f(t - n)e^{-2i\pi kt}dt = \int_{-n}^{-n+1} f(s)e^{-2i\pi ks} ds$.

det'o $f$ rRd $(s$ er$)$ ceo $\sim N$ lle $1$ md$/$ e $s$ e $n^{2}$ late.npNr $\pm$ eomt $\infty$ oinè)sr,e $\Phi$ dso $($ én $s$ r$)$ cie $=\Phi$ va $f$ eus $($ t $s$ t$)$ i $en^{-}t^{2}é^{i}g^{\pi}r^{k}a^{s}$ b;loensuar $\vert\Phi\mathbb{R}\vert$. $=$ Pa $f$ r,lqaurieelasttioinntédgeraCbhleassluers, $\mathbb{R}$ la(esollme emste cpoanrttiinelulee

$\sum_{n=0 n}^{N}\int^{n+1} \Phi(s)ds = \int_{0}^{N+1} \Phi(s)ds -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{0}^{+\infty} \Phi(s)ds,$

et celle de la seconde $\sum_{n=1 -n}^{N}\int^{-n+1} \Phi(s)ds = \int_{-N}^{0} \Phi(s)ds -_{N}-_{\rightarrow}--_{+}-_{\infty}\rightarrow \int_{-\infty}^{0} \Phi(s)ds$, les deux limites

existant par intégrabilité de $\Phi$. En additionnant (relation de Chasles à nouveau) :

$\forall k \in \mathbb{Z}, c_{k}(F) = \int_{-\infty}^{+\infty} f(t)e^{-2i\pi kt} dt \square$

**Commentaire du correcteur.** L'interversion doit être justifiée par un théorème nommé : ici,
celui d'intégration terme à terme d'une série uniformément convergente sur un segment — c'est la
version la moins coûteuse, puisque la convergence normale est déjà acquise en Q16. La subtilité
$e^{2i\pi kn} = 1$ est le cœur de la question : c'est parce que $k$ et $n$ sont entiers que les translations d'une
unité ne changent pas le facteur exponentiel; sans cela le recollement des intégrales serait faux.
Dernier point souvent bâclé : la série des $\int^{n+1}_{n}$ ne converge pas « par définition » vers $\int^{+\infty}_{0}$ — il
faut passer par les sommes partielles et invoquer la convergence de l'intégrale impropre, qui vient
de l'intégrabilité de $f$.
### Q18.

**Stratégie.** Question de cours déguisée : la primitive de $t \mapsto e^{\alpha t}$ existe dès que $\alpha /= 0$, ce qui impose
de traiter à part le cas $n + k = 0$, où l'intégrande est constant.

**Rédaction.** Soient $k,n \in \mathbb{Z}$ et $I =\int_{0 0}^{1} e^{-2i\pi(n+k)t} dt$. Posons $m = n + k \in \mathbb{Z}$.

Cas $m = 0$. L'intégrande vaut $e = 1$ sur $[0,1]$, donc $I = 1$.
Cas $m /= 0$. Alors $-2i\pi m /= 0$ et $t \mapsto \frac{e^{-2i\pi mt}}{-2i\pi m}$ est une primitive sur $[0,1]$ de l'intégrande. Donc

$I = \bigl[\frac{e^{-2i\pi mt}}{-2i\pi m}\bigr]_{0}^{1} = \frac{e^{-2i\pi m} - 1}{-2i\pi m} = 0,$

car $e^{-2i\pi m} = 1$ pour $m \in \mathbb{Z}$.

$\int_{0}^{1} e_{-2i\pi(n+k)t} dt = \Bigl\{1$ si $n + k = 0, \square$

$0$ si $n + k /= 0.$

**Commentaire du correcteur.** Le cas dégénéré $n+k = 0$ n'est pas une coquetterie : c'est celui qui
porte toute l'information, puisque c'est lui qui sélectionne un unique terme dans les séries de la Q21.
Oublier de le distinguer conduit à diviser par zéro. Le résultat est le symbole de Kronecker $\delta$ ;
il exprime l'orthogonalité des fonctions $t \mapsto e^{2i\pi nt}$ pour le produit scalaire hermitien $\langle u,v\rangle = \int^{n+k,0 1}_{0}uv$,

mais l'énoncé n'a pas besoin de ce vocabulaire.
## Problème — Partie III : applications
### Q19.

**Stratégie.** La Q17 convertit $c_{k}(F)$ en une intégrale sur $\mathbb{R}$; pour $k = 0$ c'est l'intégrale
d'Arctangente, et pour $k > 0$ c'est exactement la fonction $g$ de la partie I, évaluée en $x = 2\pi k$ —
au prix d'un changement de variable $t \mapsto -t$ pour redresser le signe de l'exposant.

**Rédaction.** Calcul de $c_{0}(F)$. La Q17 avec $k = 0$ donne

$c_{0}(F) = \int_{-\infty}^{+\infty} f(t)dt = \int_{-\infty}^{+\infty} \frac{dt}{1 + t^{2}} =_{A\rightarrow}lim_{+\infty}\bigl[arctant\bigr]_{-A}^{A} = \pi.$

Calcul de $c_{k}(F)$ pour $k > 0$. Soit $k$ un entier strictement positif. Toujours par la Q17,

$c_{k}(F) = \int_{-\infty}^{+\infty} \frac{e^{-2i\pi kt}}{1 + t^{2}} dt.$

L( $u$'in $\mapsto$ té$-$ gr $u$ aleesctounnveerbgiejeacbtisoonludmeecnltas(s $\vert$ ein $\mathcal{C}$ t $é_{1}$ gdraen $\mathbb{R}$ des $\vert$ u $=$ r $\mathbb{R}f$), idnotnéngrea,belne)u.tLileisachnatn $1$ g $+$ em $($ e$-$ n $u$ t$)d_{2}$ e $=$ va $1$ r $+$ iab $ul_{2}$ e: $t = -u$

$c_{k}(F) = \int_{-\infty}^{+\infty} \frac{e^{2i\pi ku}}{1 + u^{2}} du.$

On reconnaît la fonction $g$ sous la forme obtenue en Q10, évaluée en $x = 2\pi k$, réel strictement positif
puisque $k \geqslant 1$ : $c_{k}(F) = g(2\pi k)$. La Q14 donne $g(x) = \pi e^{-x}$ pour $x > 0$, d'où

$\mathbb{N}^{\ast} -^{2\pi k}$
$\frac{c_{0}(F) = \pi et \forall k \in , c_{k}(F) = \pi e .}{Comme \pi e^{-2\pi\cdot0} = \pi = c (F), la formule c (F} -_{2\pi k}$

$0 k ) = \pi e$ vaut en fait pour tout entier $k \geqslant 0$;
avec la relation admise $c_{-k}(F) = c_{k}(F)$, on obtient $c_{k}(F) = \pi e^{-2\pi\vert k\vert}$ pour tout $k \in \mathbb{Z}$. $\square$

**Commentaire du correcteur.** Le point à ne pas manquer est le signe de l'exposant : la partie I
calcule $\int e^{+ixu}/(1+u^{2})du$ pour $x > 0$, alors que $c_{k}(F)$ fait apparaître $e^{-2i\pi kt}$. Appliquer directement
la Q14 avec $x = -2\pi k < 0$ serait une faute : la formule $g(x) = \pi e^{-x}$ n'a été établie que pour $x > 0$,
et elle est fausse pour $x < 0$ (elle donnerait une valeur $> \pi$, incompatible avec la borne de la Q10;
lla'exbpoonsnaentfodrmanusleleesbto $\pi$ n $es^{-}e^{\vert}n^{x\vert}$ s)..CLoencthrôalnegedme ecnothédreenvcaeria: b $c$ le $(Ft =)$ d$-$ éc $u$ r,olîitcittreèsgrvâictee à( $el_{-}a_{2\pi}$ pa $\approx$ rit $1$ é$,9$ de $\cdot 1f0,_{-}r_{3}$ e)m, ceet

$k$
qui annonce que $F$ est presque constante, égale à $c_{0}(F) = \pi$ à $10^{-2}$ près.

### Q20.

**Stratégie.** Les coefficients calculés en Q19 décroissent géométriquement : la convergence normale
sur $\mathbb{R}$ est immédiate, et elle donne à la fois l'existence de $G$ et sa continuité. La périodicité se lit
terme à terme.

**Rédaction.** D'après la Q19, $c_{n}(F) = \pi e^{-2\pi n}$ pour $n \geqslant 0$ et, par la relation admise, $c_{-n}(F) =$
$c_{n}(F) = \pi e^{-2\pi n}$ pour $n \geqslant 1$.
Convergence normale sur $\mathbb{R}$. Posons $w_{n} : x \mapsto c_{n}(F)e^{2i\pi nx}$ pour $n \geqslant 0$ et $w_{n} : x \mapsto c_{-n}(F)e^{-2i\pi nx}$
pour $n \geqslant 1$. Ces fonctions sont continues sur $\mathbb{R}$ et, les exponentielles imagin $\widetilde{ai}$ res étant de module $1$,

$\Vert w_{n}\Vert_{\infty,\mathbb{R}} = \pi e^{-2\pi n} = \pi \bigl(e^{-2\pi}\bigr)^{n}, \Vert w\widetilde_{n}\Vert_{\infty,\mathbb{R}} = \pi \bigl(e^{-2\pi}\bigr)^{n}.$

Comme $0 < e^{-2\pi} < 1$, la série géométrique $\sum\pi(e^{-2\pi})^{n}$ converge. Les deux séries $\sum w_{n}$ et $\sum w_{n}$
convergent donc normalement sur $\mathbb{R}$; en particulier $G$ est bien définie sur $\mathbb{R}$. La convergence norm $\widetilde{al}$ e

entraîne la convergence uniforme, et la somme d'une série uniformément convergente de fonctions
continues sur $\mathbb{R}$ est continue sur $\mathbb{R}$ : $G$ est continue sur $\mathbb{R}$.
$1$-périodicité. Pour $n \in \mathbb{N}$ et $x \in \mathbb{R}$, $e^{2i\pi n(x+1)} = e^{2i\pi nx} e^{2i\pi n} = e^{2i\pi nx}$ car $n \in \mathbb{Z}$; de même
$e^{-2i\pi n(x+1)} = e^{-2i\pi nx}$. Chaque terme des deux séries est donc $1$-périodique, et en sommant, $G(x+1) =$
$G(x)$.

$G$ est bien définie et continue sur $\mathbb{R}$, et $1$-périodique. $\square$

**Commentaire du correcteur.** La question ne se traite pas « en général » : elle utilise de
façon décisive la valeur des $c_{n}(F)$ obtenue en Q19. Pour des coefficients quelconques, une série
trigonométrique n'a aucune raison de converger normalement, ni même de converger. Il faut donc
c(deiattnersnol$]$ a $0$ n$,$ Q $1$ l' $[$ a1.d9mexetptlricei)t,emetednto.nDneeruxlarréafliesxoens $ed^{-}e^{2\pi}$ réddaecltaiosnér:iejugstéiofimerét $\Vert$ r $w$ i $q^{n}$ u $\Vert e^{\infty}$ en $=$ v $\vert$ é $cr^{n}$ i $($ fi $F$ an$)\vert$ t pqaur'e $\vert$ l $e$ l $e^{2i\pi}e^{n}s^{x}$ t $\vert$ b $=$ ien $1$
### Q21.

**Stratégie.** Le résultat admis réduit l'égalité $F = G$ à l'égalité de tous les coefficients. On calcule
donc $c_{k}(G)$ en intervertissant (convergence normale de la Q20) et en utilisant la Q18, qui ne laisse
survivre qu'un terme — mais pas le même selon le signe de $k$ : la discussion est obligatoire.

**Rédaction.** $F$ et $G$ sont continues sur $\mathbb{R}$ et $1$-périodiques (Q15, Q16, Q20). D'après le résultat
admis, il suffit de montrer que $c (G) = c_{k}(F)$ pour tout $k \in \mathbb{Z}$.
Soit $k \in \mathbb{Z}$. Les séries $\sum w_{n}$ et $\sum^{k}w_{n}$ de la Q20 convergent normalement sur $\mathbb{R}$, donc sur le segment

$[0,1]$; la multiplication par la foncti $\widetilde{o}$ n continue $t \mapsto e^{-2i\pi kt}$, de module $1$, préserve la convergence

normale. Par intégration terme à terme d'une série uniformément convergente de fonctions continues
sur le segment $[0,1]$ :

$c_{k}(G) = \sum_{n=0}^{+\infty}c_{n}(F)\int_{0}^{1} e^{2i\pi nt}e^{-2i\pi kt} dt+\sum_{n=1}^{+\infty}c_{-n}(F)\int_{0}^{1} e^{-2i\pi nt}e^{-2i\pi kt} dt.$

$\{ =\}_{:}\{_{In} \} \{ =\}_{:J}\{_{n} \}$

Or $I_{n} = \int_{0}^{1} e^{-2i\pi((-n)+k)t} dt$ : c'est la Q18 appliquée au couple $(-n,k)$, donc $I_{n} = 1$ si $-n + k = 0$,

c'est-à-dire $n = k$, et $I_{n} = 0$ sinon. De même $J_{n} = \int_{0}^{1} e^{-2i\pi(n+k)t} dt$ vaut $1$ si $n = -k$ et $0$ sinon.

Cas $k \geqslant 0$. Dans la première somme, l'indice $n$ parcourt $\mathbb{N}$ et la condition $n = k$ est réalisée
exactement une fois : la première somme vaut $c_{k}(F)$. Dans la seconde, $n$ parcourt $\mathbb{N}^{\ast}$ et la condition
$n = -k \leqslant 0$ n'est jamais réalisée : la seconde somme est nulle. Donc $c_{k}(G) = c_{k}(F)$.

Cas $k < 0$. Dans la première somme, $n = k < 0$ n'est jamais réalisé : elle est nulle. Dans
la seconde, $n = -k \geqslant 1$ est réalisé exactement une fois et apporte $c_{-(-k)}(F) = c_{k}(F)$. Donc
$c_{k}(G) = c_{k}(F)$.
Dans les deux cas $c_{k}(G) = c_{k}(F)$. Les fonctions $F$ et $G$ étant continues sur $\mathbb{R}$ et $1$-périodiques,
le résultat admis donne :

$F = G$. $\square$

**Commentaire du correcteur.** La discussion selon le signe de $k$ est le cœur de la question, et
c'est elle qu'on escamote le plus volontiers en écrivant « le seul terme survivant est $n = k$ » : c'est
faux pour $k < 0$, puisque l'indice $n$ ne prend jamais de valeur négative — le terme survivant est
alors dans la seconde somme. Vérifier avant de conclure que les hypothèses du résultat admis sont
réunies pour les deux fonctions : continuité (Q16 pour $F$, Q20 pour $G$) et $1$-périodicité (Q15 et Q20).
Enfin, l'énoncé n'exige pas de démontrer le résultat admis, et il ne faut pas tenter de le faire : c'est
un théorème d'unicité qui, dans le cadre du programme, n'est pas disponible.
### Q22.

**Stratégie.** $F = G$ (Q21) et les coefficients sont explicites (Q19) : il ne reste qu'à sommer deux
séries géométriques de raison de module $e^{-2\pi} < 1$, puis à réduire au même dénominateur. Le conjugué
apparaît naturellement, ce qui fait sortir un cosinus.

**R** $z +$ **éd** $z$ **a** $=$ **cti** $2$ **o** $c$ **n** $o$**.** $s(2$ P $\pi$ o $x$ s$)$ o.ns $q = e^{-2\pi} \in]0,1[$ et, pour $x \in \mathbb{R}$, $z = e^{2i\pi x}$, de sorte que $\vert z\vert = 1$, $z = z^{-1}$ et

D'après les Q19 et Q21, pour tout $x \in \mathbb{R}$,

$F(x) = G(x) = \sum_{n=0}^{+\infty}\pi q^{n}z^{n} + \sum_{n=1}^{+\infty}\pi q^{n}z^{n} = \pi \sum_{n=0}^{+\infty}(qz)^{n} + \pi \sum_{n=1}^{+\infty}(qz)^{n}.$

Comme $\vert qz\vert = \vert qz\vert = q < 1$, les deux séries géométriques convergent et

$\sum_{n=0}^{+\infty}(qz)^{n} = \frac{1}{1 - qz}, \sum_{n=1}^{+\infty}(qz)^{n} = \frac{qz}{1 - qz}.$

D'où $\bigl( \bigr)$
$F(x) = \pi \frac{1}{1 - qz} + \frac{qz}{1 - qz} = \pi \frac{(1 - qz) + qz(1 - qz)}{(1 - qz)(1 - qz)}.$

L $z1)$ e$-+$ n $2$ u $qqm^{2}+z$ é $z$ r $qa_{2}=$ te $=$ u $1$ r $(1-$ va$-2$ u $q$ t $q)c1_{2}o-s>(2q0\pi z$. $x+$ D$)$ o $+q$ n $z$ c $q-^{2}$. $qC^{2}z$ e $z$ d $=$ én $1$ om$-$ i $qn^{2}$ at(ecuarr n $z$ e $z =$ s'a $\vert$ n $z$ n $\vert^{2}$ ul $=$ e j $1$ a)m, eatisle: d $1$ é$-$ no $2$ m $q$ in $co$ a $s$ t $($ e $2$ u $\pi$ r $x1)-+qq(^{2}z +\geqslant$

$F(x) = \frac{\pi (1 - q^{2})}{1 - 2q cos(2\pi x) + q^{2}}, q = e^{-2\pi}.$

En multipliant numérateur et dénominateur par $e^{2\pi}$ et en reconnaissant les fonctions hyperboliques
$sh$ et $ch$ :
$F(x) = \frac{\pi \bigl(e^{2\pi} - e^{-2\pi}\bigr)}{e^{2\pi} + e^{-2\pi} - 2cos(2\pi x)} = \frac{2\pi sh(2\pi)}{2ch(2\pi) - 2cos(2\pi x)}.$

$\forall x \in \mathbb{R}, \sum_{n=0}^{+\infty} \frac{1}{1 + (x + n)^{2}} + \sum_{n=1}^{+\infty} \frac{1}{1 + (x - n)^{2}} = F(x) = \frac{\pi sh(2\pi)}{ch(2\pi) - cos(2\pi x)}. \square$

**Remarque.** Contrôle en $x = 0$. La formule donne $F(0) = \frac{\pi sh(2\pi)}{ch(2\pi) - 1}$. Avec $sh(2\pi) = 2sh(\pi)ch(\pi)$

et $ch(2\pi) - 1 = 2sh^{2}(\pi)$ (formules de duplication, conséquences de $ch^{2} - sh^{2} = 1$), il vient
$F(0) = \pi \frac{ch(\pi)}{sh(\pi)}$. Or $F(0) = 1 + 2\sum_{n\geqslant1} \frac{1}{1+n^{2}}$ d'après la définition : on retrouve la somme classique

$\sum_{n\in\mathbb{Z}} \frac{1}{1+n^{2}} = \pi coth(\pi)$. De même $F(1/2) = \frac{\pi sh(2\pi)}{ch(2\pi) + 1} = \pi \frac{sh(\pi)}{ch(\pi)}$. Comme $ch(\pi)/sh(\pi)$ et

$sh(\pi)/ch(\pi)$ valent $1,0037$ et $0,9963$ à $10^{-4}$ près, $F$ oscille entre $3,1299$ et $3,1533$ : elle est presque
constante, égale à $\pi$ à moins de $0,4\%$ près — ce qu'annonçait déjà la décroissance des $c_{k}(F)$ en
$e^{-2\pi k}$.

$3.15$

$)$
$x($
$F 3.14$

$3.13$

$-1 -0.5 0 0.5 1 1.5 2$
$x$
$F(x) = \pi sh(2\pi)/(ch(2\pi) - cos2\pi x) y = \pi = c_{0}(F)$

**Figure 6** – La fonction $F$ après zoom sur l'axe vertical (amplitude totale $0,023$). Les maxima
$\pi ch\pi/sh\pi \approx 3,1533$ sont atteints aux entiers, les minima $\pi sh\pi/ch\pi \approx 3,1299$ aux demi-entiers; la
moyenne sur une période est exactement $c_{0}(F) = \pi$.

**Commentaire du correcteur.** Trois pièges. (i) La seconde somme commence à $n = 1$, pas à
$n = 0$ : sa somme est $qz/(1 - qz)$ et non $1/(1 - qz)$; l'oublier ajoute un $\pi$ parasite au résultat.
(ii) La mise au même dénominateur produit $zz$, qui vaut $1$ parce que $x$ est réel — c'est ce qui fait
disparaître toute trace de $z$ du numérateur et garantit que $F$ est réelle, comme elle doit l'être. (iii)
Il faut vérifier que le dénominateur ne s'annule pas avant de présenter la formule comme valable sur
$\mathbb{R}$ fontcotuitonesnthieyrp;elrabomliiqnuoersa,tisoonuspalar $($ fo $1$ r$-$ m $q$ e$)^{2}F$ l $($ e $x$ f$)$ a $=$ it e $\pi$ n $(1$ un$-$ e $el_{-}$ i $g_{4}n_{\pi}$ e$)$.$/$ O $\bigl(1$ n$-$ pe $2$ u $e_{-}t_{2}e_{\pi}$ n $c$ fi $o$ n $s($ e $2$ x $\pi$ p $x$ ri$)$ m $+$ er $e_{-}$ l $e_{4\pi}$ ré $\bigr)$ su: llteastdseaunxs

écritures sont équivalentes.

**FIN**
